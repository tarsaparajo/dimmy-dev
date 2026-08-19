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
  5. `stale_persistent` — a persistencia do stale, medida em **DIAS** e separada
     em CRONICO (>= `STALE_CHRONIC_DAYS`) e recem-persistente (v1.120.0+). Ate a
     v1.119.0 a unidade era `consecutive_stale_runs`, isto e, REBUILDS: dois
     projetos com substrato identico reportavam numeros diferentes conforme a
     cadencia de quem opera, e o que trabalhava mais aparecia pior. Medido: num
     intervalo em que o `stale` total CAIA, o "persistente" subia 897 porque 1057
     arestas cruzaram o limiar por contagem de execucao — 41% do alarme era
     artefato da propria medicao.
  6. `artifact_integrity` — os avisos de severidade ALTA do ultimo rebuild
     (`meta.artifact_integrity_high` + `artifact_integrity_classes`, v1.120.0+):
     slug de secao duplicado, frontmatter ilegivel, artefato nao lido, afirmacao
     de ausencia contraditada. O motor ja os detectava e eles morriam no
     relatorio do rebuild — medido em campo: 722 duplicatas de slug atravessaram
     uma fusao de artefatos, quatro rebuilds e uma cadeia de dez migracoes sem
     uma palavra. **O detector rodava; o canal e que nao existia.**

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
- Output via stdout (opcional): JSON no formato
  `{"hookSpecificOutput": {"hookEventName": "Stop"|"SubagentStop",
    "additionalContext": "..."}}`.
  **`hookEventName` e OBRIGATORIO.** O host trata `hookSpecificOutput` como um
  union DISCRIMINADO POR EVENTO; sem o discriminante a saida INTEIRA e
  rejeitada na validacao de schema e o erro e impresso no chat (o
  `additionalContext` e descartado junto). O JSON fica sintaticamente valido e
  semanticamente invalido — nenhuma protecao do hook dispara, porque ele sai
  com exit 0.
  Eventos que aceitam `hookSpecificOutput`: PreToolUse, UserPromptSubmit,
  PostToolUse, PostToolBatch, Stop, SubagentStop. **SessionEnd NAO aceita.**

Design de robustez:
- Nunca lanca (qualquer excecao vira no-op silencioso — um hook nao deve
  quebrar o fluxo do assistente).
- Debounce por sessao via /tmp, chaveado pelo CONJUNTO DE CLASSES de drift
  ativas (nao pelo texto do alerta): alerta quando o drift aparece, re-alerta
  quando uma classe NOVA surge, e volta a lembrar apos `DEBOUNCE_TTL_SECONDS`
  enquanto o drift persistir. Variacao de contador dentro das mesmas classes
  NAO re-alerta — a sugestao (`/brain-map rebuild`) e identica em qualquer
  magnitude, entao repetir por variacao numerica so produz ruido por turno.
- Usa `sqlite3` stdlib (sempre disponivel). Sem PyYAML — parse minimo do
  metadata via regex.
"""
import json
import os
import re
import sqlite3
import sys
import time

DEBOUNCE_TTL_SECONDS = 3600  # nao repetir o mesmo alerta dentro de 1h/sessao

# v1.120.0 — a fronteira entre stale CRONICO e stale recem-persistente, em DIAS.
# A unidade e tempo e nao rebuild de proposito: rebuild mede a cadencia de quem
# opera, e um alarme que sobe porque o operador trabalhou mais e um alarme que o
# operador aprende a descontar — inclusive quando ele estiver certo.
STALE_CHRONIC_DAYS = 14

# Eventos do claude-code que aceitam `hookSpecificOutput` (union discriminado
# por evento). Espelho do enum do host — SessionEnd/SessionStart NAO constam.
HOOKSPECIFIC_EVENTS = frozenset({
    "PreToolUse", "UserPromptSubmit", "PostToolUse", "PostToolBatch",
    "Stop", "SubagentStop",
})

# Eventos sob os quais ESTE hook e legitimamente invocado (hooks.json registra
# apenas Stop; SubagentStop e o irmao semantico de fim-de-turno).
_OWN_EVENTS = ("Stop", "SubagentStop")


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


def _stale_high_threshold(metadata_path):
    """`quality_thresholds.consecutive_stale_runs.high` do metadata (v1.95.0).

    Canonico 3 (`_core/ANCHOR_RESOLUTION_PROTOCOL.md` §14.7). O bloco e opcional
    e cada subcampo declarado sobrescreve o canonico; ausencia mantem o default.
    """
    try:
        with open(metadata_path, encoding="utf-8") as fh:
            txt = fh.read()
    except OSError:
        return 3
    m = re.search(r"(?ms)^\s*consecutive_stale_runs\s*:\s*\n"
                  r"(?:[ \t]+.*\n)*?[ \t]+high\s*:\s*(\d+)", txt)
    if m:
        try:
            return max(1, int(m.group(1)))
        except ValueError:
            pass
    return 3


def _derive_from_db(db_path, track_type="trunk", branch_slug=None,
                    stale_high_threshold=3):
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
           "stale_persistent": 0, "stale_chronic": 0, "stale_days_max": 0,
           "section_drift": 0, "block_undeclared": 0, "core_drift": 0,
           "integrity_high": 0, "integrity_classes": ""}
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
        # v1.95.0 — `stale` INSTANTANEO nao e sinal: e o produto normal do
        # rebuild. A doutrina de ancoras (v1.89.0) registra que "reconciliar
        # AUMENTA `stale` — e a assinatura esperada do sucesso" (medido: drift
        # de 621 para 22 enquanto `stale` ia de 491 para 706). Alarmar sobre o
        # total instantaneo, e recomendar o comando que o CALCULA, e um laco
        # estavel de ruido: seguir a sugestao devolve o mesmo numero.
        #
        # O sinal e a PERSISTENCIA, e o instrumento ja existia e nao era
        # consultado: `edge_stale_history.consecutive_stale_runs`, parametrizado
        # em `metadata.yaml#quality_thresholds.consecutive_stale_runs`
        # (canonico: high 3, critical 6). Um `.db` pre-migracao sem a tabela faz
        # `count()` devolver None, e o `or 0` degrada gracioso — nunca alerta.
        res["stale_persistent"] = count(
            "SELECT count(*) FROM edge_stale_history h "
            "JOIN edges e ON e.id = h.edge_id "
            "WHERE e.status='stale' AND h.consecutive_stale_runs >= ?",
            (stale_high_threshold,)) or 0
        # v1.120.0 — a unidade era a CADENCIA DO OPERADOR.
        #
        # `consecutive_stale_runs` conta REBUILDS. Dois projetos com substrato
        # identico reportam numeros diferentes conforme a frequencia com que o
        # operador roda o rebuild, e o que roda mais aparece pior: **o contador
        # punia a operacao diligente**. Medido em campo: num intervalo em que o
        # `stale` TOTAL caia (2862 -> 2692), o "persistente" subia 897, porque
        # 1057 arestas cruzaram o limiar por CONTAGEM DE EXECUCAO na mesma
        # sessao — 41% do alarme era artefato da propria medicao.
        #
        # `first_stale_detected_at` ja era gravado desde a v0.13.0 e nunca foi
        # consultado. Tempo nao depende de quem opera.
        res["stale_days_max"] = count(
            "SELECT CAST(MAX(julianday('now') "
            "- julianday(h.first_stale_detected_at)) AS INTEGER) "
            "FROM edge_stale_history h JOIN edges e ON e.id = h.edge_id "
            "WHERE e.status='stale' AND h.first_stale_detected_at IS NOT NULL"
        ) or 0
        # As duas populacoes pedem acoes diferentes e nao podem somar no mesmo
        # numero: a CRONICA (ordens de grandeza acima do limiar) exige releitura
        # da fonte; a recem-persistente reconcilia sozinha quando os artefatos
        # forem tocados.
        res["stale_chronic"] = count(
            "SELECT count(*) FROM edge_stale_history h "
            "JOIN edges e ON e.id = h.edge_id "
            "WHERE e.status='stale' AND h.first_stale_detected_at IS NOT NULL "
            "AND julianday('now') - julianday(h.first_stale_detected_at) >= ?",
            (STALE_CHRONIC_DAYS,)) or 0
        # SECTION-ANCHOR DRIFT (v1.67.0): subconjunto de broken cuja causa e o
        # #slug que nao resolve. count() devolve None num .db pre-migracao (sem
        # a coluna broken_cause) e o `or 0` degrada gracioso.
        res["section_drift"] = count(
            "SELECT count(*) FROM edges WHERE status='broken' "
            "AND broken_cause='section_not_found'") or 0
        # v1.120.0 — a QUARTA causa, e a que tem cura diferente.
        #
        # `target_block_undeclared`: o alvo existe e nao declara bloco nenhum
        # do tipo que a ancora endereca. Estas arestas nao foram escritas por
        # autor nenhum — o motor as SINTETIZA de `spec_anchors` e depois
        # reportava a propria sintese como `section_not_found`, prescrevendo
        # `auto-fix` de um heading renomeado que nunca existiu. Medido: de 108
        # quebras num projeto, 105 eram desta classe. Um aviso que reaparece
        # inalterado depois de o operador seguir a instrucao ensina a ignorar o
        # aviso — e o descredito nao fica contido nele.
        res["block_undeclared"] = count(
            "SELECT count(*) FROM edges WHERE status='broken' "
            "AND broken_cause='target_block_undeclared'") or 0
        # CORE DRIFT (v1.71.0) — a view `v_core_drift` ja entrega o subconjunto
        # DETERMINISTICO version-based dos apontamentos `empirical_anchor`
        # defasados (a track de cada anchor ja foi resolvida no rebuild). Um
        # `SELECT count(*)` barato torna proativo o que so aparecia sob `/radar`
        # ou `/status`. So severidade >= medium (`info` = 1 patch atras: ruido a
        # cada turno). `.db` sem a view (pre-v1.34.0) -> None -> `or 0`.
        res["core_drift"] = count(
            "SELECT count(*) FROM v_core_drift "
            "WHERE drift_severity IN ('medium','high','critical')") or 0
        # INTEGRIDADE DE ARTEFATO (v1.120.0) — a sexta classe.
        #
        # O motor detecta slug duplicado, frontmatter ilegivel, artefato nao
        # lido e afirmacao de ausencia contraditada. Todos morriam no relatorio
        # do rebuild. Aqui eles atravessam para o fim do turno, que e onde o
        # operador ainda pode agir. `.db` pre-v1.120.0 nao tem as chaves: o
        # `or 0` degrada gracioso e o hook nunca alerta falso.
        res["integrity_high"] = count(
            "SELECT CAST(v AS INTEGER) FROM meta "
            "WHERE k='artifact_integrity_high'") or 0
        try:
            cur.execute("SELECT v FROM meta WHERE k='artifact_integrity_classes'")
            _row = cur.fetchone()
            res["integrity_classes"] = (_row[0] or "") if _row else ""
        except Exception:
            res["integrity_classes"] = ""
    finally:
        con.close()
    return res


def _debounce_state_path(session_id):
    return f"/tmp/dimmy-dev-drift-{session_id}.txt"


def _debounced(session_id, classes):
    """True se este alerta deve ser SUPRIMIDO nesta sessao.

    Chaveado pelo CONJUNTO DE CLASSES de drift ativas, nao pelo texto do
    alerta. Ate a v1.71.0 a fingerprint era o payload inteiro: como o payload
    carrega contadores, qualquer variacao numerica furava o debounce e o alerta
    reaparecia a cada turno enquanto o drift persistisse (e drift costuma
    persistir — e por isso que ele foi reportado). A constante
    `DEBOUNCE_TTL_SECONDS` existia desde a v1.34.0 e nunca era lida.

    Regra: suprime enquanto (a) o conjunto de classes for o MESMO e (b) o
    ultimo alerta tiver menos de `DEBOUNCE_TTL_SECONDS`. Classe nova re-alerta
    na hora (informacao nova); TTL vencido re-alerta como lembrete.
    """
    if not session_id:
        return False
    p = _debounce_state_path(session_id)
    now = time.time()
    key = sorted(classes)
    prev = None
    try:
        if os.path.exists(p):
            with open(p, encoding="utf-8") as f:
                raw = f.read()
            try:
                prev = json.loads(raw or "{}")
            except ValueError:
                # Formato legado (texto plano, pre-v1.72.0): tratado como
                # AUSENTE e migrado abaixo. O parse falho nao pode abortar a
                # funcao — se abortasse, o estado nunca seria reescrito e o
                # debounce jamais engataria (o alerta voltaria a cada turno,
                # que e exatamente o defeito que este bloco existe para curar).
                prev = None
        if (isinstance(prev, dict)
                and prev.get("classes") == key
                and (now - float(prev.get("emitted_at") or 0))
                < DEBOUNCE_TTL_SECONDS):
            return True
        with open(p, "w", encoding="utf-8") as f:
            json.dump({"classes": key, "emitted_at": now}, f)
    except (OSError, ValueError, TypeError):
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

    stale_high = _stale_high_threshold(metadata_path)
    derived = _derive_from_db(
        db_path, track_type, branch_slug,
        stale_high_threshold=stale_high)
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
    stale_persistent = derived.get("stale_persistent", 0) or 0
    stale_chronic = derived.get("stale_chronic", 0) or 0
    stale_days_max = derived.get("stale_days_max", 0) or 0
    section_drift = derived.get("section_drift", 0) or 0
    block_undeclared = derived.get("block_undeclared", 0) or 0
    core_drift = derived.get("core_drift", 0) or 0
    integrity_high = derived.get("integrity_high", 0) or 0
    integrity_classes = (derived.get("integrity_classes") or "").strip()

    # v1.95.0 — `stale` INSTANTANEO deixa de ser gatilho.
    #
    # Ele nao se acumula fora do grafo: e CALCULADO pelo rebuild, e a doutrina
    # de ancoras (v1.89.0) registra que reconciliar o AUMENTA — "a assinatura
    # esperada do sucesso". Medido em campo: 709 stale (633 deles
    # `empirical_anchor`) com `broken: 0`, emitidos MINUTOS DEPOIS de um rebuild
    # bem-sucedido; e noutro projeto 1.049, dos quais 73% de uma classe que o
    # rebuild nunca resolve. Seguir a sugestao devolvia o mesmo numero e o mesmo
    # alarme: um laco estavel de ruido que treina o operador a ignorar o hook —
    # e o custo real e a atencao que o alarme VERDADEIRO vai precisar.
    #
    # O gatilho passa a ser a PERSISTENCIA (`consecutive_stale_runs >= high`),
    # que e o que o `edge_stale_history` rastreia desde a v0.13.0 e que o hook
    # lia zero vezes.
    if (not drift_lines and broken == 0 and stale_persistent == 0
            and core_drift == 0 and integrity_high == 0
            and block_undeclared == 0):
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
            f"headings renomeados/removidos (o arquivo existe e DECLARA blocos "
            f"do tipo, o #slug especifico nao). Rode `/brain-map auto-fix` para "
            f"curar com human-gate por correcao.")
    if block_undeclared:
        parts.append(
            f"BLOCO NAO DECLARADO NO ALVO: {block_undeclared} edge(s) apontam "
            f"para um alvo que existe e NAO declara bloco nenhum do tipo "
            f"enderecado. O `auto-fix` nao alcanca esta classe — nao ha heading "
            f"renomeado para onde reapontar; o que falta e o alvo DECLARAR o "
            f"bloco que o indexador le.")
    if stale_persistent:
        _recente = max(stale_persistent - stale_chronic, 0)
        parts.append(
            f"{stale_persistent} edge(s) stale PERSISTENTE — "
            f"{stale_chronic} CRONICO(s) (>= {STALE_CHRONIC_DAYS} dias; o mais "
            f"antigo ha {stale_days_max} dia(s)) e {_recente} recem-"
            f"persistente(s); total stale agora: {stale}. As duas populacoes "
            f"pedem acoes diferentes: o cronico exige releitura da FONTE, o "
            f"recem-persistente reconcilia sozinho quando os artefatos forem "
            f"tocados. Stale isolado e o produto normal do rebuild.")
    if integrity_high:
        _cls = integrity_classes or "(classes nao registradas)"
        parts.append(
            f"INTEGRIDADE DE ARTEFATO: {integrity_high} aviso(s) de severidade "
            f"alta no ultimo rebuild — {_cls}. Sao artefatos que o motor leu e "
            f"nao conseguiu tratar como integros; todo numero medido sobre eles "
            f"herda o defeito.")
    if core_drift:
        parts.append(
            f"core_drift: {core_drift} apontamento(s) empirical_anchor com "
            f"severidade >= medium — o `core/` apontado esta defasado em relacao a "
            f"versao corrente do briefing que o aponta. Rode `/radar` para o detalhe "
            f"(quais artefatos, magnitude e acao sugerida).")
    payload = " | ".join(parts)

    # Classes ATIVAS de drift — a chave do debounce. O texto do alerta carrega
    # contadores e muda a cada rebuild parcial; o CONJUNTO de classes so muda
    # quando ha informacao nova para o operador.
    classes = [name for name, active in (
        ("counter_drift", bool(drift_lines)),
        ("broken", broken > 0),
        ("section_drift", section_drift > 0),
        ("block_undeclared", block_undeclared > 0),
        ("stale_persistent", stale_persistent > 0),
        ("core_drift", core_drift > 0),
        ("artifact_integrity", integrity_high > 0),
    ) if active]

    if _debounced(session_id, classes):
        return  # mesmas classes dentro do TTL -> silencio

    # v1.95.0 — prescricao POR CATEGORIA.
    #
    # Ate a v1.94.0 a saida acionavel era uma so: "rodar `/brain-map rebuild`".
    # A informacao correta ja estava no proprio texto, entre parenteses e depois
    # da sugestao — e a sugestao e o que o operador executa. Para a classe
    # dominante (`empirical_anchor` e sua reversa: 73% do total medido) o
    # rebuild RECOMPUTA o status e nao altera o fato que o produziu.
    #
    # "Um aviso que sugere acao comprovadamente inocua para a maioria dos casos
    # que reporta treina o operador a ignora-lo. Um detector correto com
    # prescricao errada e pior que nenhum detector, porque gasta a atencao que
    # o detector certo vai precisar."
    curas = []
    if drift_lines:
        curas.append("  - counter_drift -> `/brain-map rebuild` (deriva os "
                     "contadores do grafo; e a unica classe que o rebuild "
                     "resolve por si).")
    if broken:
        curas.append("  - broken -> revisar as ancoras. `/brain-map auto-fix` "
                     "cura as quebras mecanicas com human-gate por correcao; "
                     "as demais exigem decidir o alvo.")
    if section_drift:
        curas.append("  - SECTION-ANCHOR DRIFT -> `/brain-map auto-fix` "
                     "(heading renomeado/removido: o arquivo existe e declara "
                     "blocos do tipo, o #slug especifico nao).")
    if block_undeclared:
        curas.append("  - BLOCO NAO DECLARADO -> NAO e caso de `auto-fix`: "
                     "declare no ALVO o bloco que a ancora endereca "
                     "(`acceptance_criteria`/`definition_of_done`/`invariants`/"
                     "`slos`/`bdd_scenarios` no frontmatter da spec). A aresta "
                     "foi sintetizada pelo motor a partir de `spec_anchors` da "
                     "task — nao ha heading renomeado para onde reapontar.")
    if stale_persistent:
        curas.append("  - stale CRONICO -> reconciliar a FONTE, nunca re-rodar "
                     "o rebuild: `empirical_anchor` reconcilia por "
                     "`/canonize {tema}` (ou `--restamp` quando o delta nao "
                     "toca a ancora); `sibling_of` de conjunto coeso e estado "
                     "normal; as demais exigem reler a ancora. O recem-"
                     "persistente NAO pede acao propria — ele sai quando o "
                     "artefato for tocado no fluxo normal.")
    if integrity_high:
        curas.append("  - INTEGRIDADE DE ARTEFATO -> `/brain-map check` para o "
                     "detalhe por arquivo. `duplicate_section_slug` exige "
                     "desambiguar o heading no DESTINO (nunca escolher qual "
                     "ocorrencia se quis apontar); `frontmatter_parse_warning` "
                     "e `read_error` exigem abrir o arquivo — enquanto durarem, "
                     "o header nao existe para o motor; "
                     "`absence_claim_contradicted` exige RE-MEDIR a afirmacao "
                     "de ausencia, nao reescreve-la.")
    if core_drift:
        curas.append("  - core_drift -> `/radar` para o detalhe. NAO e "
                     "resolvido por rebuild: exige decidir entre atualizar o "
                     "`core/` ou absorver a mudanca no briefing.")
    if not curas:
        curas.append("  - nenhuma acao necessaria.")

    msg = (
        "[dimmy-dev hook | drift-check] Estado do grafo do Brain com divergencia detectada:\n"
        + payload
        + "\n\nCura por categoria (este check e read-only e nao alterou nada):\n"
        + "\n".join(curas)
    )

    # `hookEventName` e OBRIGATORIO — o host discrimina o union por ele e
    # rejeita a saida inteira sem o campo. Ecoamos o evento recebido apenas
    # quando ele e um dos que ESTE hook serve; qualquer outro valor cairia fora
    # do enum do host e reproduziria exatamente a rejeicao que o campo existe
    # para evitar.
    evt = data.get("hook_event_name")
    out = {"hookSpecificOutput": {
        "hookEventName": evt if evt in _OWN_EVENTS else "Stop",
        "additionalContext": msg,
    }}
    sys.stdout.write(json.dumps(out))


# ---------------------------------------------------------------------------
# Self-test (--self-test) — contrato de ENVELOPE + debounce por classes.
#
# Existe porque a violacao do contrato de envelope e SILENCIOSA do lado do hook
# (ele sai com exit 0 mesmo emitindo JSON invalido); a rejeicao so acontece no
# validador do host. Um hook sem este assert nao tem como saber que quebrou.
# ---------------------------------------------------------------------------

def _assert_envelope(raw_stdout, expected_event, ctx):
    """Valida a saida de um hook contra o contrato de envelope do host.

    stdout vazio e saida LEGAL (no-op). Havendo JSON com `hookSpecificOutput`:
    `hookEventName` presente, dentro de `HOOKSPECIFIC_EVENTS`, e igual ao
    evento esperado.
    """
    if not (raw_stdout or "").strip():
        return
    obj = json.loads(raw_stdout)
    hso = obj.get("hookSpecificOutput")
    assert isinstance(hso, dict), f"{ctx}: hookSpecificOutput ausente/invalido"
    evt = hso.get("hookEventName")
    assert evt, (f"{ctx}: hookEventName AUSENTE — o host rejeita a saida "
                 f"INTEIRA e descarta o additionalContext")
    assert evt in HOOKSPECIFIC_EVENTS, \
        f"{ctx}: hookEventName={evt!r} fora do enum de eventos do host"
    assert evt == expected_event, \
        f"{ctx}: hookEventName={evt!r}, esperado {expected_event!r}"


def _self_test():
    import shutil
    import subprocess
    import tempfile

    root = tempfile.mkdtemp(prefix="dimmy-drift-selftest-")
    sessions = []
    failures = []

    def run(proj_dir, payload):
        if payload.get("session_id"):
            sessions.append(payload["session_id"])
        p = subprocess.run(
            [sys.executable, os.path.abspath(__file__)],
            input=json.dumps(payload), capture_output=True, text=True,
            cwd=proj_dir)
        return p.stdout

    def check(name, fn):
        try:
            fn()
            print(f"  ok   {name}")
        except AssertionError as e:
            failures.append(f"{name}: {e}")
            print(f"  FAIL {name}: {e}")

    try:
        # Projeto sintetico COM drift: metadata declara 2 slice-specs, o grafo
        # tem 0 (counter_drift) e ha 1 edge broken.
        proj = os.path.join(root, "proj")
        brain = os.path.join(proj, "x-brain")
        os.makedirs(os.path.join(brain, "_graph"))
        with open(os.path.join(brain, "metadata.yaml"), "w",
                  encoding="utf-8") as f:
            f.write("project_slug: x\n"
                    "active_track:\n"
                    "  type: trunk\n"
                    "  branch_slug: null\n"
                    "tracks:\n"
                    "  trunk:\n"
                    "    sdd_progress:\n"
                    "      deliveries_spec: 2\n"
                    "      deliveries_planned: 0\n")
        db = os.path.join(brain, "_graph", "brain.db")
        con = sqlite3.connect(db)
        con.executescript(
            "CREATE TABLE nodes (node_id TEXT, track TEXT, branch_slug TEXT);"
            "CREATE TABLE edges (id TEXT PRIMARY KEY, status TEXT, broken_cause TEXT);"
            "CREATE TABLE edge_stale_history (edge_id TEXT PRIMARY KEY, "
            "consecutive_stale_runs INTEGER DEFAULT 0, "
            "first_stale_detected_at TEXT);"
            "CREATE TABLE meta (k TEXT PRIMARY KEY, v TEXT);"
            "INSERT INTO edges VALUES ('e1','broken','artifact_not_found');")
        con.commit()
        con.close()

        # Projeto sintetico SEM .db -> no-op silencioso.
        proj_nodb = os.path.join(root, "proj-nodb")
        brain_nodb = os.path.join(proj_nodb, "y-brain")
        os.makedirs(brain_nodb)
        with open(os.path.join(brain_nodb, "metadata.yaml"), "w",
                  encoding="utf-8") as f:
            f.write("project_slug: y\n")

        sid = f"selftest-{os.path.basename(root)}"

        # (a) evento Stop -> envelope com hookEventName "Stop"
        def a():
            out = run(proj, {"session_id": sid + "-a",
                             "hook_event_name": "Stop", "cwd": proj})
            assert out.strip(), "(a) esperava alerta de drift, veio vazio"
            _assert_envelope(out, "Stop", "(a)")
        check("(a) Stop emite envelope com hookEventName", a)

        # (b) SubagentStop -> eco do evento irmao
        def b():
            out = run(proj, {"session_id": sid + "-b",
                             "hook_event_name": "SubagentStop", "cwd": proj})
            assert out.strip(), "(b) esperava alerta"
            _assert_envelope(out, "SubagentStop", "(b)")
        check("(b) SubagentStop ecoa o evento recebido", b)

        # (c) sem hook_event_name -> fallback "Stop" (nunca ausente)
        def c():
            out = run(proj, {"session_id": sid + "-c", "cwd": proj})
            assert out.strip(), "(c) esperava alerta"
            _assert_envelope(out, "Stop", "(c)")
        check("(c) evento ausente cai no fallback Stop", c)

        # (d) 2a chamada, mesma sessao e mesmas classes -> silencio (debounce)
        def d():
            out = run(proj, {"session_id": sid + "-a",
                             "hook_event_name": "Stop", "cwd": proj})
            assert not out.strip(), \
                "(d) esperava silencio por debounce, veio alerta"
        check("(d) mesmas classes dentro do TTL sao suprimidas", d)

        # (e) v1.95.0 — stale ISOLADO nao e classe: CONTRAPROVA primeiro.
        #
        # Ate a v1.94.0 este sub-teste inseria um `stale` qualquer e exigia
        # re-alerta — isto e, ele ENCODIFICAVA o defeito: alarmar sobre o
        # produto normal do rebuild. Agora a mesma insercao tem de ficar
        # SILENCIOSA, e o re-alerta so vem com stale PERSISTENTE.
        def e_contraprova():
            con2 = sqlite3.connect(db)
            con2.execute("INSERT INTO edges VALUES ('e2','stale',NULL);")
            con2.commit()
            con2.close()
            out = run(proj, {"session_id": sid + "-a",
                             "hook_event_name": "Stop", "cwd": proj})
            assert not out.strip(), (
                "(e) CONTRAPROVA: stale ISOLADO re-alertou. Ele e o produto "
                "normal do rebuild (a doutrina v1.89.0 registra que "
                "reconciliar o AUMENTA) e alarmar sobre ele devolve o mesmo "
                "numero a cada execucao — o laco de ruido que a v1.95.0 fecha.")
        check("(e) CONTRAPROVA: stale isolado NAO alarma", e_contraprova)

        # (e-bis) stale PERSISTENTE (>= high rebuilds consecutivos) -> classe
        # nova, re-alerta na hora. O instrumento (`edge_stale_history`) existia
        # desde a v0.13.0 e o hook o lia zero vezes.
        def e_bis():
            con2 = sqlite3.connect(db)
            # 40 dias atras -> CRONICO (>= STALE_CHRONIC_DAYS)
            con2.execute(
                "INSERT INTO edge_stale_history VALUES "
                "('e2', 4, datetime('now','-40 days'));")
            con2.commit()
            con2.close()
            out = run(proj, {"session_id": sid + "-a",
                             "hook_event_name": "Stop", "cwd": proj})
            assert out.strip(), "(e-bis) stale PERSISTENTE deveria re-alertar"
            assert "PERSISTENTE" in out, \
                "(e-bis) a mensagem nao nomeia a persistencia: " + out[:200]
            assert "rebuild` para reconciliar" not in out, (
                "(e-bis) a mensagem ainda prescreve rebuild como cura unica — "
                "a prescricao passou a ser POR CATEGORIA.")
            _assert_envelope(out, "Stop", "(e-bis)")
        check("(e-bis) stale PERSISTENTE re-alerta, com cura por categoria",
              e_bis)

        # (e-ter) v1.120.0 — a UNIDADE e tempo, e as duas populacoes saem
        # separadas. Um contador cuja unidade e "rebuild" mede a cadencia de
        # quem opera: dois projetos identicos reportam numeros diferentes, e o
        # que roda mais aparece pior. O alarme que sobe sozinho e o alarme que
        # o operador aprende a descontar.
        def e_ter():
            out = run(proj, {"session_id": sid + "-eter",
                             "hook_event_name": "Stop", "cwd": proj})
            assert out.strip(), "(e-ter) esperava alerta"
            assert "rebuild(s) consecutivo" not in out, (
                "(e-ter) a mensagem ainda mede a persistencia em REBUILDS — a "
                "unidade tem de ser tempo, que nao depende de quem opera.")
            assert "CRONICO" in out and "recem-persistente" in out, (
                "(e-ter) as duas populacoes nao saem separadas; elas pedem "
                "acoes diferentes e nao podem somar no mesmo numero: "
                + out[:300])
            assert "1 CRONICO" in out, (
                "(e-ter) a aresta de 40 dias deveria contar como cronica: "
                + out[:300])
        check("(e-ter) a persistencia e medida em DIAS, com cronico e "
              "recem-persistente separados", e_ter)

        # (i) v1.120.0 — INTEGRIDADE DE ARTEFATO e a sexta classe.
        #
        # O motor ja detectava slug duplicado, frontmatter ilegivel e artefato
        # nao lido — e o resultado morria no relatorio do rebuild. Medido em
        # campo: 722 duplicatas de slug atravessaram quatro rebuilds e o
        # `check` do proprio hook sem uma palavra. O detector rodava; o CANAL
        # nao existia.
        def i_():
            con2 = sqlite3.connect(db)
            con2.execute("INSERT OR REPLACE INTO meta VALUES "
                         "('artifact_integrity_high','3');")
            con2.execute("INSERT OR REPLACE INTO meta VALUES "
                         "('artifact_integrity_classes',"
                         "'duplicate_section_slug,frontmatter_parse_warning');")
            con2.commit()
            con2.close()
            out = run(proj, {"session_id": sid + "-i",
                             "hook_event_name": "Stop", "cwd": proj})
            assert out.strip(), "(i) esperava alerta de integridade"
            assert "INTEGRIDADE DE ARTEFATO" in out, \
                "(i) a classe nao chega ao operador: " + out[:300]
            assert "duplicate_section_slug" in out, (
                "(i) o ROSTER de classes nao viaja — 'N avisos' nao diz o que "
                "fazer, o nome da classe diz: " + out[:300])
            _assert_envelope(out, "Stop", "(i)")
        check("(i) integridade de artefato chega ao fim do turno, com roster",
              i_)

        # (i-bis) CONTRAPROVA: sem aviso de severidade alta, silencio.
        def i_bis():
            con2 = sqlite3.connect(db)
            con2.execute("UPDATE meta SET v='0' "
                         "WHERE k='artifact_integrity_high';")
            con2.commit()
            con2.close()
            out = run(proj, {"session_id": sid + "-ibis",
                             "hook_event_name": "Stop", "cwd": proj})
            assert "INTEGRIDADE DE ARTEFATO" not in out, (
                "(i-bis) CONTRAPROVA: a classe alarmou com zero avisos — o "
                "detector foi ligado sem gatilho")
        check("(i-bis) CONTRAPROVA: zero avisos altos nao alarma", i_bis)

        # (f) TTL vencido -> re-alerta como lembrete
        def f_():
            p = _debounce_state_path(sid + "-a")
            with open(p, encoding="utf-8") as fh:
                st = json.load(fh)
            st["emitted_at"] = time.time() - (DEBOUNCE_TTL_SECONDS + 1)
            with open(p, "w", encoding="utf-8") as fh:
                json.dump(st, fh)
            out = run(proj, {"session_id": sid + "-a",
                             "hook_event_name": "Stop", "cwd": proj})
            assert out.strip(), "(f) TTL vencido deveria re-alertar"
            _assert_envelope(out, "Stop", "(f)")
        check("(f) TTL vencido re-alerta como lembrete", f_)

        # (g) formato legado (texto plano) e tratado como ausente, sem crash
        def g():
            p = _debounce_state_path(sid + "-g")
            with open(p, "w", encoding="utf-8") as fh:
                fh.write("legado:texto-plano-pre-v1.72.0")
            out = run(proj, {"session_id": sid + "-g",
                             "hook_event_name": "Stop", "cwd": proj})
            assert out.strip(), "(g) estado legado deveria re-emitir 1x"
            _assert_envelope(out, "Stop", "(g)")
            with open(p, encoding="utf-8") as fh:
                json.load(fh)  # migrou para JSON
        check("(g) estado legado migra sem quebrar", g)

        # (h) projeto sem brain.db -> no-op silencioso
        def h():
            out = run(proj_nodb, {"session_id": sid + "-h",
                                  "hook_event_name": "Stop", "cwd": proj_nodb})
            assert not out.strip(), "(h) sem .db deveria ser no-op"
        check("(h) projeto sem brain.db e no-op", h)

    finally:
        shutil.rmtree(root, ignore_errors=True)
        for s in set(sessions):
            try:
                os.remove(_debounce_state_path(s))
            except OSError:
                pass

    if failures:
        print(f"\nself-test: {len(failures)} FALHA(S)")
        return 1
    print("\nself-test: OK")
    return 0


if __name__ == "__main__":
    if "--self-test" in sys.argv:
        sys.exit(_self_test())
    try:
        main()
    except Exception:
        # Um hook nunca deve quebrar o fluxo — falha silenciosa.
        pass
