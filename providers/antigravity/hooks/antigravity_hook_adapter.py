#!/usr/bin/env python3
"""dimmy-dev — Antigravity (AGY CLI) hook adapter (v1.36.0+).

Casca FINA. Nao reimplementa logica: normaliza o payload do Antigravity para o
contrato do hook canonico (hooks/brain_reverse_link_hook.py) e delega. Preserva o
substrato byte-a-byte entre Claude/OpenCode/Codex/Antigravity (MI-1).

Best-effort (degradacao graciosa): o suporte a command-hooks em bundle da AGY CLI
e a superficie MENOS documentada dos quatro providers (a doc oficial em
antigravity.google/docs e JS-rendered; a forma de bundle segue o padrao validado
`.antigravity/` do plugin irmao global-plugins). Se a AGY CLI NAO disparar este
adapter, nenhuma capacidade se perde — o hook so mantem reverse-link/drift do
grafo; o heartbeat/staleness cobre o flush de fim-de-sessao perdido. A diferenca e
latencia de freshness, nunca correcao. Os nomes de evento assumidos aqui
(`Stop`/`SessionEnd` no estilo Claude/Codex + variantes provaveis do Antigravity)
sao PROVISORIOS ate um install real da AGY CLI confirmar o schema.

Normalizacoes:
- Evento de fim-de-turno/sessao (`Stop`, `SessionEnd`, `session.end`, `turn.end`,
  `session.idle`) -> roda DOIS hooks canonicos:
    (a) brain_reverse_link_hook.py com hook_event_name='SessionEnd' (flush
        consolidado do reverse-link), E
    (b) brain_drift_check_hook.py (check read-only de drift do grafo).
  Demais eventos (pos-edicao) -> so o reverse-link (default do .py).
- stdout: os additionalContext dos filhos sao MESCLADOS e re-envelopados sob um
  evento LEGAL do host — assume-se que o Antigravity consome additionalContext
  nativamente, como Claude/Codex; se nao consumir, o repasse e inofensivo
  (degrada para no-op visivel). O envelope carrega `hookEventName`
  OBRIGATORIAMENTE: `hookSpecificOutput` e um union discriminado por evento e
  sem o discriminante a saida INTEIRA e rejeitada. Eventos legais: PreToolUse,
  UserPromptSubmit, PostToolUse, PostToolBatch, Stop, SubagentStop — os nomes
  dotted do Antigravity (`session.end`, `turn.end`) NAO sao discriminantes
  validos e sao mapeados para `Stop`. Ate v1.71.0 o adapter descartava o
  `hookEventName` que o hook canonico ja emitia corretamente.

Resolucao de raiz do plugin (PLUGIN_ROOT_RESOLUTION): este adapter vive em
providers/antigravity/hooks/ na fonte; na instalacao namespaceada, em
~/.gemini/antigravity-cli/plugins/dimmy-dev/_dimmy-dev/hooks/. Em ambas, o hook
canonico brain_reverse_link_hook.py e copiado para o MESMO hooks/ deste adapter
(irmao direto) — o caso comum 1 (sibling) resolve qualquer layout; o tree-walk UP
cobre profundidades inesperadas.
"""

from __future__ import annotations

import json
import subprocess
import sys
from pathlib import Path

# Eventos do Antigravity tratados como fim-de-turno/sessao (best-effort — nomes
# provisorios cobrindo o estilo Claude/Codex e variantes provaveis do Antigravity).
_SESSION_END_EVENTS = frozenset({
    "Stop", "SessionEnd", "session.end", "session.ended", "session.idle",
    "turn.end", "agent.stop",
})

# Eventos que aceitam `hookSpecificOutput` (union discriminado por evento).
# Espelho do enum do host — SessionEnd/SessionStart NAO constam, nem os nomes
# dotted provisorios do Antigravity.
_LEGAL_EVENTS = frozenset({
    "PreToolUse", "UserPromptSubmit", "PostToolUse", "PostToolBatch",
    "Stop", "SubagentStop",
})


# Resolucao agnostica de instalacao (PLUGIN_ROOT_RESOLUTION):
# este adapter pode viver em MULTIPLAS locations:
#   1. source canonico:         providers/antigravity/hooks/antigravity_hook_adapter.py
#   2. instalacao namespaceada: ~/.gemini/antigravity-cli/plugins/dimmy-dev/_dimmy-dev/hooks/antigravity_hook_adapter.py
# Em TODAS, o hook canonico brain_reverse_link_hook.py e copiado para o MESMO
# hooks/ deste adapter (irmao direto) — entao o caso comum 1 (sibling) resolve
# qualquer layout. O tree-walk UP cobre profundidades inesperadas.
def _find_canonical_hook(name: str) -> Path | None:
    """Resolve um hook canonico por nome de arquivo."""
    here = Path(__file__).resolve()
    # Caso comum 1: irmao direto (hooks/<name>).
    sibling = here.parent / name
    if sibling.is_file():
        return sibling
    # Caso comum 2 + fallback: subir ate 6 niveis procurando hooks/<name>.
    for parent in here.parents:
        candidate = parent / "hooks" / name
        if candidate.is_file():
            return candidate
    return None


def _run_hook(hook_path: Path | None, payload: dict) -> tuple[str, str | None]:
    """Roda um hook canonico e devolve (additionalContext, hookEventName).

    O `hookEventName` do filho e PRESERVADO (v1.72.0+); descarta-lo era o que
    fazia o envelope do adapter nascer sem discriminante.
    """
    if hook_path is None or not hook_path.is_file():
        return ("", None)
    try:
        result = subprocess.run(
            ["python3", str(hook_path)],
            input=json.dumps(payload),
            capture_output=True,
            text=True,
            timeout=25,
        )
    except (subprocess.TimeoutExpired, OSError):
        return ("", None)
    stdout = (result.stdout or "").strip()
    if not stdout:
        return ("", None)
    try:
        d = json.loads(stdout)
        hso = d.get("hookSpecificOutput", {}) or {}
        return (hso.get("additionalContext", "") or "", hso.get("hookEventName"))
    except (json.JSONDecodeError, AttributeError):
        return ("", None)


def main() -> int:
    raw = sys.stdin.read()
    try:
        payload = json.loads(raw) if raw.strip() else {}
    except json.JSONDecodeError:
        # Hook detectivo, nao bloqueante: entrada invalida = no-op.
        return 0

    event = payload.get("hook_event_name") or payload.get("event") or ""
    contexts = []

    if event in _SESSION_END_EVENTS:
        # Fim-de-turno/sessao serve de encerramento.
        # (a) reverse-link como SessionEnd (flush consolidado).
        #     `adapter_reemit` (v1.72.0+) autoriza o hook canonico a emitir sob
        #     SessionEnd, que NAO e evento legal do host: este stdout e
        #     wire-format interno adapter<->hook e nunca chega ao validador —
        #     o re-envelopamento abaixo o converte para um evento legal.
        rl_payload = dict(payload)
        rl_payload["hook_event_name"] = "SessionEnd"
        rl_payload["adapter_reemit"] = True
        contexts.append(_run_hook(_find_canonical_hook("brain_reverse_link_hook.py"), rl_payload))
        # (b) drift-check (read-only).
        contexts.append(_run_hook(_find_canonical_hook("brain_drift_check_hook.py"), payload))
        # Nomes dotted (`session.end`, `turn.end`) nao sao discriminantes
        # validos: `Stop` e o valor legal mais proximo de fim-de-turno.
        out_event = "Stop"
    else:
        # Demais eventos (PostToolUse): so o reverse-link (default do .py).
        contexts.append(_run_hook(_find_canonical_hook("brain_reverse_link_hook.py"), payload))
        child_event = next((e for _, e in contexts if e), None)
        out_event = (event if event in _LEGAL_EVENTS
                     else child_event if child_event in _LEGAL_EVENTS
                     else "PostToolUse")

    merged = "\n\n".join(c for c, _ in contexts if c)
    if merged:
        sys.stdout.write(json.dumps({"hookSpecificOutput": {
            "hookEventName": out_event,
            "additionalContext": merged,
        }}))
    return 0


# ---------------------------------------------------------------------------
# Self-test (--self-test) — contrato de ENVELOPE da re-emissao do adapter.
# ---------------------------------------------------------------------------

def _assert_envelope(raw_stdout: str, expected_event: str, ctx: str) -> None:
    if not (raw_stdout or "").strip():
        return
    obj = json.loads(raw_stdout)
    hso = obj.get("hookSpecificOutput")
    assert isinstance(hso, dict), f"{ctx}: hookSpecificOutput ausente/invalido"
    evt = hso.get("hookEventName")
    assert evt, (f"{ctx}: hookEventName AUSENTE — o host rejeita a saida "
                 f"INTEIRA e descarta o additionalContext")
    assert evt in _LEGAL_EVENTS, \
        f"{ctx}: hookEventName={evt!r} fora do enum de eventos do host"
    assert evt == expected_event, \
        f"{ctx}: hookEventName={evt!r}, esperado {expected_event!r}"


def _self_test() -> int:
    import os
    import shutil
    import sqlite3
    import tempfile

    root = tempfile.mkdtemp(prefix="dimmy-agy-selftest-")
    failures: list[str] = []
    state_files: list[Path] = []

    def run(cwd: str, payload: dict) -> str:
        p = subprocess.run(
            [sys.executable, str(Path(__file__).resolve())],
            input=json.dumps(payload), capture_output=True, text=True, cwd=cwd)
        return p.stdout

    def check(name: str, fn) -> None:
        try:
            fn()
            print(f"  ok   {name}")
        except AssertionError as e:
            failures.append(f"{name}: {e}")
            print(f"  FAIL {name}: {e}")

    try:
        proj = os.path.join(root, "proj")
        brain = os.path.join(proj, "x-brain")
        os.makedirs(os.path.join(brain, "_graph"))
        os.makedirs(os.path.join(brain, "modeling", "wave-2"))
        with open(os.path.join(brain, "metadata.yaml"), "w",
                  encoding="utf-8") as f:
            f.write("project_slug: x\n"
                    "active_track:\n  type: trunk\n  branch_slug: null\n"
                    "tracks:\n  trunk:\n    sdd_progress:\n"
                    "      deliveries_spec: 2\n      deliveries_planned: 0\n")
        con = sqlite3.connect(os.path.join(brain, "_graph", "brain.db"))
        con.executescript(
            "CREATE TABLE nodes (node_id TEXT, track TEXT, branch_slug TEXT);"
            "CREATE TABLE edges (edge_id TEXT, status TEXT, broken_cause TEXT);"
            "INSERT INTO edges VALUES ('e1','broken','artifact_not_found');")
        con.commit()
        con.close()
        artifact = os.path.join(brain, "modeling", "wave-2", "lens-01-domain.md")
        with open(artifact, "w", encoding="utf-8") as f:
            f.write("---\nid: lens-01-domain\n---\n\n# Lente 01\n")

        sid = f"selftest-agy-{os.path.basename(root)}"
        for suffix in ("", "-b"):
            state_files.append(
                Path(tempfile.gettempdir())
                / f"dimmy-dev-hook-{sid}{suffix}.json")
            state_files.append(Path(f"/tmp/dimmy-dev-drift-{sid}{suffix}.txt"))

        # (a) nome dotted de fim-de-turno -> mapeado para o evento legal `Stop`
        def a():
            out = run(proj, {"session_id": sid, "hook_event_name": "session.end",
                             "cwd": proj})
            assert out.strip(), "(a) esperava alerta de drift mesclado"
            _assert_envelope(out, "Stop", "(a)")
        check("(a) evento dotted vira Stop no envelope", a)

        # (b) PostToolUse -> evento do host preservado
        def b():
            out = run(proj, {"session_id": sid + "-b",
                             "hook_event_name": "PostToolUse",
                             "cwd": proj,
                             "tool_input": {"file_path": artifact}})
            assert out.strip(), "(b) esperava instrucao de reverse-link"
            _assert_envelope(out, "PostToolUse", "(b)")
        check("(b) PostToolUse preserva o evento do host", b)

    finally:
        shutil.rmtree(root, ignore_errors=True)
        for p in state_files:
            try:
                p.unlink()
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
    sys.exit(main())
