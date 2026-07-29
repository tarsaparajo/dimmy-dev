#!/usr/bin/env python3
"""Dimmy Dev — Stop hook: alerta de drift do grafo (read-only, barato).

Roda no evento **Stop** (fim de um turno do assistente). Faz um check LEVE e
READ-ONLY do estado do grafo materializado e, se detectar drift, emite um
`additionalContext` sugerindo `/brain-map rebuild` ao operador. **NUNCA** executa
`/brain-map` nem rebuild — apenas detecta e alerta (a correcao continua sendo
uma decisao deliberada do operador; um rebuild automatico "pegaria o cache da
sessao", que e exatamente o que queremos evitar — ver relatorio de desync).

O que ele checa (tudo via SQL no `brain.db`, sem reabrir artefatos do Brain):
  1. `counter_drift`  — `metadata.yaml#sdd_progress` vs contadores derivados do grafo,
     ambos os lados ESCOPADOS A TRACK ATIVA (v1.71.0+ — ver nota abaixo).
  2. `broken`/`stale` — edges quebrados/defasados ja conhecidos no `.db`.
  3. `section_drift`  — subconjunto de broken por SECTION-ANCHOR DRIFT (v1.67.0+):
     o arquivo existe mas o `#slug` nao resolve (heading renomeado/fragmentado);
     sugere `/brain-map auto-fix`. Degrada gracioso em .db pre-migracao.
  4. `core_drift`     — apontamentos `empirical_anchor` cujo `core/` esta defasado
     em relacao a versao corrente do briefing da track do anchor (v1.71.0+, view
     `v_core_drift`, so severidade >= medium). Ate v1.70.0 tudo que a v1.69.0
     construiu so aparecia se o operador rodasse `/radar` ou `/status` a mao — este
     hook e a UNICA superficie proativa de drift do plugin.

Escopo de track (v1.71.0+): ate v1.70.0 este hook contava nodes `sdd:*` SEM filtro
de track enquanto o motor (`brain_rebuild.py#derive_counters`) conta por track ativa
desde a v1.58.0, e lia o metadata com `re.search` file-wide (primeiro match em
qualquer lugar do arquivo). Num projeto multi-track os dois lados comparavam coisas
diferentes: `counter_drift` disparava a CADA turno, inclusive logo apos um
`/brain-map rebuild` limpo — e o remedio sugerido nao tinha como resolver.

Se o `.db` nao existe (projeto pre-v1.34.0 ainda nao migrado, ou sem grafo),
o hook e no-op silencioso.

Contrato dos eventos (claude-code):
- Input via stdin: JSON com `session_id`, `hook_event_name`, `cwd` (opcional).
- Output via stdout: JSON com `hookSpecificOutput.additionalContext` (opcional).

Design de robustez:
- Nunca lanca (qualquer excecao vira no-op silencioso — um hook nao deve
  quebrar o fluxo do assistente).
- Debounce por sessao via /tmp para nao repetir o mesmo alerta a cada Stop
  dentro da mesma sessao (so alerta 1x por sessao, ou quando o drift muda).
- Usa `sqlite3` stdlib (sempre disponivel). Sem PyYAML — parse minimo do
  metadata via regex.
"""
import json
import os
import re
import sqlite3
import sys

DEBOUNCE_TTL_SECONDS = 3600  # nao repetir o mesmo alerta dentro de 1h/sessao


def _read_stdin_json():
    try:
        raw = sys.stdin.read()
        return json.loads(raw) if raw.strip() else {}
    except Exception:
        return {}


def _find_brain_root(start_dir):
    """Resolve {slug}-brain/ subindo ate 6 niveis (Brain Root Resolution).

    v1.43.3+: se encontrar `.claude-plugin/plugin.json` (ou `marketplace.json`)
    subindo, faz no-op — estamos DENTRO de um plugin dimmy-dev (ex.: cwd na arvore
    do plugin, que mora sob o `core/` de um projeto com Brain sibling). Nao e um
    projeto de trabalho; ler o brain.db do projeto-hospedeiro produz alerta
    cross-project ruidoso a cada Stop."""
    d = os.path.abspath(start_dir or os.getcwd())
    for _ in range(7):
        # Guard de plugin: parar a subida se este dir e raiz de um plugin.
        marker = os.path.join(d, ".claude-plugin")
        if os.path.isfile(os.path.join(marker, "plugin.json")) \
                or os.path.isfile(os.path.join(marker, "marketplace.json")):
            return None
        try:
            for name in os.listdir(d):
                full = os.path.join(d, name)
                if name.endswith("-brain") and os.path.isdir(full) \
                        and os.path.exists(os.path.join(full, "metadata.yaml")):
                    return full
        except OSError:
            pass
        parent = os.path.dirname(d)
        if parent == d:
            break
        d = parent
    return None


def _parse_active_track(metadata_path):
    """(track_type, branch_slug) de metadata.yaml#active_track (v1.71.0+).

    Espelha `brain_reverse_link_hook.resolve_active_track` sem importa-lo (hooks
    sao self-contained por convencao). Default seguro `("trunk", None)`: metadata
    ausente/ilegivel/legado pre-0.4.0 se comporta como antes (projeto trunk-only).
    """
    try:
        with open(metadata_path, encoding="utf-8") as f:
            text = f.read()
    except OSError:
        return ("trunk", None)
    m = re.search(
        r"(?m)^active_track\s*:\s*\n(?:[ \t]+.*\n)*?[ \t]+type\s*:\s*([a-zA-Z]+)",
        text)
    if not m or m.group(1).strip().lower() != "branch":
        return ("trunk", None)
    s = re.search(
        r"(?m)^active_track\s*:\s*\n(?:[ \t]+.*\n)*?[ \t]+branch_slug\s*:\s*([^\s\n#]+)",
        text)
    if not s:
        return ("trunk", None)
    slug = s.group(1).strip().strip('"').strip("'")
    if not slug or slug.lower() in ("null", "~"):
        return ("trunk", None)
    return ("branch", slug)


def _active_track_sdd_span(text, track_type, branch_slug):
    """(start, end) do bloco `sdd_progress:` DA TRACK ATIVA em metadata.yaml, ou
    None (v1.71.0+). Espelha `brain_rebuild.py#_active_track_sdd_span` — mesmo
    contrato, mesmo fallback legado; os dois arquivos nao se importam.

    Localiza o header da track (`trunk:` ou o `{slug}:` sob `branches:`) e, dentro
    do bloco dele (por indentacao), o `sdd_progress:` e seu corpo. Fallback legado:
    track trunk sem bloco `trunk:` (metadata pre-0.12.0, sdd_progress em nivel
    unico) usa o primeiro `sdd_progress:` do arquivo — seguro porque so ha um.
    Branch sem bloco proprio devolve None (nao inventa contador).
    """
    lines = text.splitlines(keepends=True)
    offs, o = [], 0
    for ln in lines:
        offs.append(o)
        o += len(ln)
    n = len(lines)

    def indent_of(s):
        return len(s) - len(s.lstrip(" "))

    def body_span(sp_idx):
        sp_indent = indent_of(lines[sp_idx])
        end_idx = n
        for j in range(sp_idx + 1, n):
            l2 = lines[j]
            if not l2.strip():
                continue
            if indent_of(l2) <= sp_indent:
                end_idx = j
                break
        return (offs[sp_idx], offs[end_idx] if end_idx < n else len(text))

    if track_type == "branch" and branch_slug:
        hdr_re = re.compile(rf"^(\s*){re.escape(branch_slug)}\s*:\s*$")
    else:
        hdr_re = re.compile(r"^\s*trunk\s*:\s*$")

    hdr_idx = hdr_indent = None
    for i, ln in enumerate(lines):
        if hdr_re.match(ln.rstrip("\n")):
            hdr_idx, hdr_indent = i, indent_of(ln)
            break

    if hdr_idx is None:
        if track_type == "branch" and branch_slug:
            return None
        for i, ln in enumerate(lines):   # fallback legado (trunk unico)
            if re.match(r"^\s*sdd_progress\s*:\s*$", ln):
                return body_span(i)
        return None

    for i in range(hdr_idx + 1, n):      # sdd_progress: dentro do bloco da track
        ln = lines[i]
        if not ln.strip():
            continue
        if indent_of(ln) <= hdr_indent:
            break  # saiu do bloco da track sem achar sdd_progress
        if re.match(r"^\s*sdd_progress\s*:\s*$", ln):
            return body_span(i)
    return None


def _parse_sdd_progress(metadata_path, track_type="trunk", branch_slug=None):
    """Le sdd_progress.{deliveries_spec,planned,implemented} da TRACK ATIVA.

    Suporta o layout tracks[<active>].sdd_progress (v0.12.0+) e o legado top-level.
    Retorna dict com as 3 chaves (ausentes viram None).

    v1.71.0+: a leitura e SPAN-AWARE. Ate v1.70.0 era `re.search(key)` file-wide —
    o PRIMEIRO match em qualquer lugar do arquivo. Num metadata com
    `tracks.trunk.sdd_progress` E `tracks.branches.<slug>.sdd_progress` isso lia o
    bloco errado (tipicamente o do trunk, estando a sessao numa branch) e produzia
    `counter_drift` fantasma a cada turno. Agora so casa dentro do span do bloco da
    track ativa. Span ausente (branch sem bloco proprio) -> as 3 chaves ficam None,
    e o caller nao reporta drift (nao ha com o que comparar).
    """
    out = {"deliveries_spec": None, "deliveries_planned": None, "deliveries_implemented": None}
    try:
        with open(metadata_path, encoding="utf-8") as f:
            text = f.read()
    except OSError:
        return out
    span = _active_track_sdd_span(text, track_type, branch_slug)
    if span is None:
        return out
    block = text[span[0]:span[1]]
    for key in out:
        m = re.search(rf"{key}\s*:\s*(\d+)", block)
        if m:
            out[key] = int(m.group(1))
    return out


def _derive_from_db(db_path, track_type="trunk", branch_slug=None):
    """Deriva os contadores + conta broken/stale + core_drift do brain.db (read-only).

    v1.71.0+: os contadores sao ESCOPADOS A TRACK ATIVA, espelhando o filtro de
    `brain_rebuild.py#derive_counters` (v1.58.0+): branch -> `AND track='branch'
    AND branch_slug=?`; trunk -> `AND track='trunk'`. Sem esse filtro o hook
    comparava contagem global contra um metadata por-track — drift estrutural,
    irreparavel por rebuild. Um `.db` sem as colunas `track`/`branch_slug`
    (pre-migracao) faz `count()` devolver None e o caller simplesmente nao reporta
    counter_drift (degradacao graciosa, nunca alerta falso).
    """
    res = {"deliveries_spec": None, "deliveries_planned": None,
           "deliveries_implemented": None, "broken": 0, "stale": 0,
           "section_drift": 0, "core_drift": 0}
    try:
        # read-only: abre com URI mode=ro para nao criar/mutar nada
        con = sqlite3.connect(f"file:{db_path}?mode=ro", uri=True, timeout=2.0)
    except Exception:
        return None
    try:
        cur = con.cursor()

        def count(sql, args=()):
            try:
                cur.execute(sql, args)
                r = cur.fetchone()
                return int(r[0]) if r and r[0] is not None else 0
            except Exception:
                return None

        # deliveries derivados dos nodes materializados (namespace sdd:), com o
        # MESMO filtro de track do motor (brain_rebuild.py#derive_counters).
        if track_type == "branch" and branch_slug:
            track_sql = " AND track='branch' AND branch_slug=?"
            track_args = (branch_slug,)
        else:
            track_sql = " AND track='trunk'"
            track_args = ()

        def count_like(pattern):
            return count(
                "SELECT count(*) FROM nodes WHERE node_id LIKE ?" + track_sql,
                (pattern,) + track_args)

        res["deliveries_spec"] = count_like("sdd:slice-spec-%")
        # mesmo fallback do motor: projetos cujos nodes de plano nascem como
        # `sdd:plan-*` em vez de `sdd:impl-plan-*`.
        res["deliveries_planned"] = (count_like("sdd:impl-plan-%")
                                     or count_like("sdd:plan-%"))
        # implemented: heuristica leve — deliveries com node impl-plan cuja fase esta done.
        # Sem um marcador universal de "done" no .db, deixamos None (o /brain-map rebuild
        # e a autoridade; o hook so alerta counter_drift quando consegue derivar com certeza).
        res["deliveries_implemented"] = None
        res["broken"] = count("SELECT count(*) FROM edges WHERE status='broken'") or 0
        res["stale"] = count("SELECT count(*) FROM edges WHERE status='stale'") or 0
        # SECTION-ANCHOR DRIFT (v1.67.0): subconjunto de broken cuja causa e o
        # #slug que nao resolve. count() devolve None num .db pre-migracao (sem
        # a coluna broken_cause) e o `or 0` degrada gracioso.
        res["section_drift"] = count(
            "SELECT count(*) FROM edges WHERE status='broken' "
            "AND broken_cause='section_not_found'") or 0
        # CORE DRIFT (v1.71.0) — a view `v_core_drift` ja entrega o subconjunto
        # DETERMINISTICO version-based dos apontamentos `empirical_anchor`
        # defasados (a track de cada anchor ja foi resolvida no rebuild). Um
        # `SELECT count(*)` barato torna proativo o que so aparecia sob `/radar`
        # ou `/status`. So severidade >= medium (`info` = 1 patch atras: ruido a
        # cada turno). `.db` sem a view (pre-v1.34.0) -> None -> `or 0`.
        res["core_drift"] = count(
            "SELECT count(*) FROM v_core_drift "
            "WHERE drift_severity IN ('medium','high','critical')") or 0
    finally:
        con.close()
    return res


def _debounce_key(session_id, payload):
    """Fingerprint do alerta — so re-emite se mudar dentro da sessao."""
    return f"{session_id}:{payload}"


def _debounced(session_id, payload):
    """True se este alerta ja foi emitido para esta sessao (mesmo conteudo)."""
    if not session_id:
        return False
    p = f"/tmp/dimmy-dev-drift-{session_id}.txt"
    key = _debounce_key(session_id, payload)
    try:
        if os.path.exists(p):
            with open(p, encoding="utf-8") as f:
                if f.read().strip() == key:
                    return True
        with open(p, "w", encoding="utf-8") as f:
            f.write(key)
    except OSError:
        return False
    return False


def main():
    data = _read_stdin_json()
    session_id = data.get("session_id") or str(os.getppid())
    cwd = data.get("cwd") or os.getcwd()

    brain = _find_brain_root(cwd)
    if not brain:
        return  # sem Brain -> no-op

    db_path = os.path.join(brain, "_graph", "brain.db")
    if not os.path.exists(db_path):
        return  # sem .db (pre-v1.34.0 ou sem grafo) -> no-op silencioso

    # v1.71.0: resolver a track ativa ANTES de qualquer contagem — os dois lados
    # da comparacao (metadata e grafo) tem que falar da MESMA track (P11).
    metadata_path = os.path.join(brain, "metadata.yaml")
    track_type, branch_slug = _parse_active_track(metadata_path)

    derived = _derive_from_db(db_path, track_type, branch_slug)
    if derived is None:
        return  # .db ilegivel -> no-op

    metadata_counts = _parse_sdd_progress(metadata_path, track_type, branch_slug)

    # Detectar counter_drift (so quando derivavel com certeza)
    drift_lines = []
    for key in ("deliveries_spec", "deliveries_planned"):
        d = derived.get(key)
        m = metadata_counts.get(key)
        if d is not None and m is not None and d != m:
            drift_lines.append(f"  - {key}: metadata={m} vs grafo={d}")

    broken = derived.get("broken", 0)
    stale = derived.get("stale", 0)
    section_drift = derived.get("section_drift", 0) or 0
    core_drift = derived.get("core_drift", 0) or 0

    if not drift_lines and broken == 0 and stale == 0 and core_drift == 0:
        return  # tudo consistente -> silencioso

    track_label = (f"branch `{branch_slug}`" if track_type == "branch" and branch_slug
                   else "trunk")
    parts = []
    if drift_lines:
        parts.append(f"counter_drift na track ativa ({track_label}) — contadores do "
                     "metadata divergem do grafo:\n" + "\n".join(drift_lines))
    if broken:
        parts.append(f"{broken} edge(s) broken no grafo.")
    if section_drift:
        parts.append(
            f"SECTION-ANCHOR DRIFT: {section_drift} edge(s) apontam para "
            f"headings renomeados/removidos (o arquivo existe, o #slug nao). "
            f"Rode `/brain-map auto-fix` para curar com human-gate por correcao.")
    if stale:
        parts.append(f"{stale} edge(s) stale no grafo.")
    if core_drift:
        parts.append(
            f"core_drift: {core_drift} apontamento(s) empirical_anchor com "
            f"severidade >= medium — o `core/` apontado esta defasado em relacao a "
            f"versao corrente do briefing que o aponta. Rode `/radar` para o detalhe "
            f"(quais artefatos, magnitude e acao sugerida).")
    payload = " | ".join(parts)

    if _debounced(session_id, payload):
        return  # ja alertado nesta sessao com o mesmo conteudo

    msg = (
        "[dimmy-dev hook | drift-check] Estado do grafo do Brain com divergencia detectada:\n"
        + payload
        + "\n\nSugestao: rodar `/brain-map rebuild` para reconciliar (deriva os contadores "
          "e recomputa status). Este check e read-only e nao alterou nada. "
          "(counter_drift e resolvido derivando os contadores no rebuild; "
          "broken/stale exigem revisao das ancoras; core_drift NAO e resolvido por "
          "rebuild — exige decidir entre atualizar o `core/` ou absorver a mudanca "
          "no briefing, via `/radar`.)"
    )

    out = {"hookSpecificOutput": {"additionalContext": msg}}
    sys.stdout.write(json.dumps(out))


if __name__ == "__main__":
    try:
        main()
    except Exception:
        # Um hook nunca deve quebrar o fluxo — falha silenciosa.
        pass
