#!/usr/bin/env python3
"""Dimmy Dev — Stop hook: alerta de drift do grafo (read-only, barato).

Roda no evento **Stop** (fim de um turno do assistente). Faz um check LEVE e
READ-ONLY do estado do grafo materializado e, se detectar drift, emite um
`additionalContext` sugerindo `/brain-map rebuild` ao operador. **NUNCA** executa
`/brain-map` nem rebuild — apenas detecta e alerta (a correcao continua sendo
uma decisao deliberada do operador; um rebuild automatico "pegaria o cache da
sessao", que e exatamente o que queremos evitar — ver relatorio de desync).

O que ele checa (tudo via SQL no `brain.db`, sem reabrir artefatos do Brain):
  1. `counter_drift`  — `metadata.yaml#sdd_progress` vs contadores derivados do grafo.
  2. `broken`/`stale` — edges quebrados/defasados ja conhecidos no `.db`.
  3. `section_drift`  — subconjunto de broken por SECTION-ANCHOR DRIFT (v1.67.0+):
     o arquivo existe mas o `#slug` nao resolve (heading renomeado/fragmentado);
     sugere `/brain-map auto-fix`. Degrada gracioso em .db pre-migracao.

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


def _parse_sdd_progress(metadata_path):
    """Le sdd_progress.{deliveries_spec,planned,implemented} do metadata via regex.

    Suporta o layout tracks[<active>].sdd_progress (v0.12.0+) e o legado top-level.
    Retorna dict com as 3 chaves (ausentes viram None).
    """
    out = {"deliveries_spec": None, "deliveries_planned": None, "deliveries_implemented": None}
    try:
        with open(metadata_path, encoding="utf-8") as f:
            text = f.read()
    except OSError:
        return out
    for key in out:
        m = re.search(rf"{key}\s*:\s*(\d+)", text)
        if m:
            out[key] = int(m.group(1))
    return out


def _derive_from_db(db_path):
    """Deriva os contadores + conta broken/stale do brain.db (read-only)."""
    res = {"deliveries_spec": None, "deliveries_planned": None,
           "deliveries_implemented": None, "broken": 0, "stale": 0,
           "section_drift": 0}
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

        # deliveries derivados dos nodes materializados (namespace sdd:)
        res["deliveries_spec"] = count(
            "SELECT count(*) FROM nodes WHERE node_id LIKE 'sdd:slice-spec-%'")
        res["deliveries_planned"] = count(
            "SELECT count(*) FROM nodes WHERE node_id LIKE 'sdd:impl-plan-%'")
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

    derived = _derive_from_db(db_path)
    if derived is None:
        return  # .db ilegivel -> no-op

    metadata_counts = _parse_sdd_progress(os.path.join(brain, "metadata.yaml"))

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

    if not drift_lines and broken == 0 and stale == 0:
        return  # tudo consistente -> silencioso

    parts = []
    if drift_lines:
        parts.append("counter_drift (contadores do metadata divergem do grafo):\n"
                     + "\n".join(drift_lines))
    if broken:
        parts.append(f"{broken} edge(s) broken no grafo.")
    if section_drift:
        parts.append(
            f"SECTION-ANCHOR DRIFT: {section_drift} edge(s) apontam para "
            f"headings renomeados/removidos (o arquivo existe, o #slug nao). "
            f"Rode `/brain-map auto-fix` para curar com human-gate por correcao.")
    if stale:
        parts.append(f"{stale} edge(s) stale no grafo.")
    payload = " | ".join(parts)

    if _debounced(session_id, payload):
        return  # ja alertado nesta sessao com o mesmo conteudo

    msg = (
        "[dimmy-dev hook | drift-check] Estado do grafo do Brain com divergencia detectada:\n"
        + payload
        + "\n\nSugestao: rodar `/brain-map rebuild` para reconciliar (deriva os contadores "
          "e recomputa status). Este check e read-only e nao alterou nada. "
          "(counter_drift e resolvido derivando os contadores no rebuild; "
          "broken/stale exigem revisao das ancoras.)"
    )

    out = {"hookSpecificOutput": {"additionalContext": msg}}
    sys.stdout.write(json.dumps(out))


if __name__ == "__main__":
    try:
        main()
    except Exception:
        # Um hook nunca deve quebrar o fluxo — falha silenciosa.
        pass
