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
- stdout (hookSpecificOutput.additionalContext) e repassado verbatim — assume-se
  que o Antigravity consome additionalContext nativamente, como Claude/Codex; se
  nao consumir, o repasse e inofensivo (degrada para no-op visivel).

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


def _run_hook(hook_path: Path | None, payload: dict) -> str:
    """Roda um hook canonico com o payload e retorna o additionalContext (ou '')."""
    if hook_path is None or not hook_path.is_file():
        return ""
    try:
        result = subprocess.run(
            ["python3", str(hook_path)],
            input=json.dumps(payload),
            capture_output=True,
            text=True,
            timeout=25,
        )
    except (subprocess.TimeoutExpired, OSError):
        return ""
    stdout = (result.stdout or "").strip()
    if not stdout:
        return ""
    try:
        d = json.loads(stdout)
        return (d.get("hookSpecificOutput", {}) or {}).get("additionalContext", "") or ""
    except (json.JSONDecodeError, AttributeError):
        return ""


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
        rl_payload = dict(payload)
        rl_payload["hook_event_name"] = "SessionEnd"
        contexts.append(_run_hook(_find_canonical_hook("brain_reverse_link_hook.py"), rl_payload))
        # (b) drift-check (read-only).
        contexts.append(_run_hook(_find_canonical_hook("brain_drift_check_hook.py"), payload))
    else:
        # Demais eventos (PostToolUse): so o reverse-link (default do .py).
        contexts.append(_run_hook(_find_canonical_hook("brain_reverse_link_hook.py"), payload))

    merged = "\n\n".join(c for c in contexts if c)
    if merged:
        sys.stdout.write(json.dumps({"hookSpecificOutput": {"additionalContext": merged}}))
    return 0


if __name__ == "__main__":
    sys.exit(main())
