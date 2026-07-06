#!/usr/bin/env python3
"""dimmy-dev — Codex hook adapter (v1.29.0+).

Casca FINA. Nao reimplementa logica: normaliza o payload do Codex para o contrato
do hook canonico (hooks/brain_reverse_link_hook.py) e delega. Preserva o substrato
byte-a-byte entre Claude/OpenCode/Codex (MI-1).

Normalizacoes:
- Codex 'Stop'  ->  roda DOIS hooks canonicos (v1.34.0):
    (a) brain_reverse_link_hook.py com hook_event_name='SessionEnd' (flush
        consolidado do reverse-link — comportamento historico), E
    (b) brain_drift_check_hook.py (check read-only de drift do grafo — o hook
        Stop de v1.34.0). O Codex tem um unico evento 'Stop'; rodamos ambos e
        concatenamos os additionalContext. Demais eventos -> so o reverse-link.
- session_id, tool_input.file_path: o contrato stdin do Codex ja casa com o do
  Claude (mesmos campos), entao o repasse e quase-identidade.
- stdout (hookSpecificOutput.additionalContext) e repassado verbatim — Codex
  consome additionalContext nativamente, como o Claude.

Resolucao de raiz do plugin (PLUGIN_ROOT_RESOLUTION): este adapter vive em
providers/codex/hooks/; os hooks canonicos em hooks/. Resolve por path relativo a si.
"""

from __future__ import annotations

import json
import subprocess
import sys
from pathlib import Path

# Resolucao agnostica de instalacao (PLUGIN_ROOT_RESOLUTION):
# este adapter pode viver em TRES locations:
#   1. source canonico:        providers/codex/hooks/codex_hook_adapter.py
#   2. instalacao legada:      ~/.codex/hooks/codex_hook_adapter.py        (<=v1.29.x)
#   3. instalacao namespaceada: ~/.codex/_dimmy-dev/hooks/codex_hook_adapter.py (v1.30.0+)
# Em TODAS, o hook canonico brain_reverse_link_hook.py e copiado para o MESMO
# hooks/ deste adapter (irmao direto) — entao o caso comum 1 (sibling) resolve
# qualquer layout. O tree-walk UP cobre profundidades inesperadas. O bundle
# privado _dimmy-dev/ (namespacing 1.0.0) nao muda a relacao irma adapter<->hook.
def _find_canonical_hook(name: str) -> Path | None:
    """Resolve um hook canonico por nome de arquivo (v1.34.0: parametrizado)."""
    here = Path(__file__).resolve()
    # Caso comum 1: irmao direto (.codex/hooks/<name>).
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

    event = payload.get("hook_event_name") or ""
    contexts = []

    if event == "Stop":
        # v1.34.0: o Stop do Codex serve de fim-de-turno E encerramento.
        # (a) reverse-link como SessionEnd (flush consolidado — historico).
        rl_payload = dict(payload)
        rl_payload["hook_event_name"] = "SessionEnd"
        contexts.append(_run_hook(_find_canonical_hook("brain_reverse_link_hook.py"), rl_payload))
        # (b) drift-check (read-only — o hook Stop de v1.34.0).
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
