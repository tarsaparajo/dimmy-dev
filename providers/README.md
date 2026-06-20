# providers/ — Adapters por provider (v1.29.0+)

Esta pasta contem os **adapters finos por provider** que permitem ao dimmy-dev operar nativamente em Claude Code, OpenCode e Codex CLI **sem mudar o substrato gerado** (Brain/App/core/_strategic permanecem identicos byte-a-byte — `AGENTS.md` real + `CLAUDE.md` symlink, ver `_core/SUBSTRATE_FILENAME_PROTOCOL.md`).

Principio: o **hook canonico** (`hooks/brain_reverse_link_hook.py`) e o **modulo CORE provider-agnostico** — faz TODAS as escritas de disco. Cada provider tem so uma **casca fina de I/O** que normaliza o evento e delega ao mesmo `.py`. Logo o substrato e identico em qualquer ordem de transito entre providers (MI-1).

## Estrutura

```
providers/
├── opencode/
│   ├── opencode.json          # config OpenCode (instructions AGENTS.md, permissions)
│   └── plugin/dimmy-dev.ts     # plugin TS: tool.execute.after + event:session.idle -> wrap do .py via Bun $
└── codex/
    ├── plugin.json            # manifesto Codex (skills, hooks, interface.brandColor)
    ├── hooks.json             # PostToolUse + Stop (schema identico ao Claude; path relativo)
    └── hooks/codex_hook_adapter.py  # casca: normaliza Codex 'Stop' -> 'SessionEnd' e delega ao .py canonico
```

(Claude Code usa diretamente `hooks/hooks.json` na raiz — `PostToolUse` + `SessionEnd` com `${CLAUDE_PLUGIN_ROOT}`. Nao precisa de adapter.)

## Mapeamento de eventos (paridade de hook)

| Comportamento | Claude Code | OpenCode | Codex CLI |
|---|---|---|---|
| Pos-edicao | `PostToolUse(Edit\|Write\|MultiEdit)` | `tool.execute.after` (TS) | `PostToolUse(Edit\|Write\|MultiEdit\|apply_patch)` |
| Fim de sessao | `SessionEnd` | `event:session.idle\|ended` | `Stop` (normalizado p/ SessionEnd) |
| Roda o mesmo `.py` | direto | via Bun `$` | via `codex_hook_adapter.py` |
| `additionalContext` | nativo | toast/log (degrada) | nativo |
| Var de plugin-root | `${CLAUDE_PLUGIN_ROOT}` | `import.meta.url` | path relativo a `__file__` |

Codex e Claude tem hook live completo (co-primarios); OpenCode e first-class com degradacao graciosa documentada (`tool.execute.after` pode faltar `SessionEnd` exato -> heartbeat-teardown via staleness). Nenhuma capacidade se perde — a diferenca e latencia de freshness, nao correcao.

## Transformacao de frontmatter

Frontmatter de agente/skill NAO e portavel as-is entre providers (schemas divergem). Ver `manifests/frontmatter-transforms.json` para a tabela canonica por-campo x por-provider e a regra de projecao seletiva (skills `non_user_invocable` -> referencia, nao command). "Adaptar nao e copiar" — validacao nativa do provider e obrigatoria pos-projecao.
