#!/usr/bin/env python3
"""dimmy-dev — Codex hook adapter (v1.29.0+).

Casca FINA. Nao reimplementa logica: normaliza o payload do Codex para o contrato
do hook canonico (hooks/brain_reverse_link_hook.py) e delega. Preserva o substrato
byte-a-byte entre Claude/OpenCode/Codex (MI-1).

Normalizacoes:
- Codex 'Stop'  ->  hook_event_name = 'SessionEnd' (o .py canonico ramifica nesse
  valor para o flush consolidado). Demais eventos -> PostToolUse (default do .py).
- session_id, tool_input.file_path: o contrato stdin do Codex ja casa com o do
  Claude (mesmos campos), entao o repasse e quase-identidade.
- stdout (hookSpecificOutput.additionalContext) e repassado verbatim — Codex
  consome additionalContext nativamente, como o Claude.

Resolucao de raiz do plugin (PLUGIN_ROOT_RESOLUTION): este adapter vive em
providers/codex/hooks/; o hook canonico em hooks/. Resolve por path relativo a si.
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
def _find_canonical_hook() -> Path | None:
    here = Path(__file__).resolve()
    # Caso comum 1: irmao direto (.codex/hooks/brain_reverse_link_hook.py).
    sibling = here.parent / "brain_reverse_link_hook.py"
    if sibling.is_file():
        return sibling
    # Caso comum 2 + fallback: subir ate 6 niveis procurando hooks/<hook>.
    for parent in here.parents:
        candidate = parent / "hooks" / "brain_reverse_link_hook.py"
        if candidate.is_file():
            return candidate
    return None


CANONICAL_HOOK = _find_canonical_hook()


def main() -> int:
    raw = sys.stdin.read()
    try:
        payload = json.loads(raw) if raw.strip() else {}
    except json.JSONDecodeError:
        # Hook detectivo, nao bloqueante: entrada invalida = no-op.
        return 0

    # Normalizar evento Codex 'Stop' -> 'SessionEnd' do contrato canonico.
    event = payload.get("hook_event_name") or ""
    if event == "Stop":
        payload["hook_event_name"] = "SessionEnd"

    if CANONICAL_HOOK is None or not CANONICAL_HOOK.is_file():
        return 0

    try:
        result = subprocess.run(
            ["python3", str(CANONICAL_HOOK)],
            input=json.dumps(payload),
            capture_output=True,
            text=True,
            timeout=25,
        )
    except (subprocess.TimeoutExpired, OSError):
        return 0

    # Repassar stdout do hook canonico (additionalContext) verbatim ao Codex.
    out = (result.stdout or "").strip()
    if out:
        sys.stdout.write(out)
    return 0


if __name__ == "__main__":
    sys.exit(main())
