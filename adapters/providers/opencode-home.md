# Provider Contract — opencode-home

- **Target:** `opencode`
- **Scope (kind):** `home` — CLI global config. The repo folder is `.opencode/`, but opencode reads its global config from `~/.config/opencode/` (XDG), so installation copies `.opencode/.` into `~/.config/opencode/`.
- **Root:** `.opencode` (repo folder / projection source)
- **Build step:** NONE (v1.29.2+). OpenCode loads plugins directly from `plugins/` (TS/JS) and runs `bun install` for `package.json` deps at startup — there is no compiled `dist/` in OpenCode's model.

## Transforms (v1.29.2+ — aligned to OpenCode's real directory/config discovery)

| Canonical | Destination | Rule |
|-----------|-------------|------|
| `AGENTS.md` (root) | `.opencode/AGENTS.md` | full canonical doctrine VERBATIM (byte-identical to what Claude reads, MI-1); `CLAUDE.md` → `AGENTS.md` symlink alongside |
| `agents` | `.opencode/agents/` | copy bodies; frontmatter rewritten for OpenCode (see Notes). Agent files keep canonical names (OpenCode discovers agents by filename; they are not `/` commands) |
| `skills` (invocable) | `.opencode/commands/<plugin>-<name>.md` | each user-invocable skill is RE-EXPRESSED as a FLAT command file (filename → `/<plugin>-<name>`, body → prompt). This is what populates OpenCode's `/` palette |
| `skills` (`non_user_invocable`) | `.opencode/skills/_knowledge/<name>/` | shared doctrine read by agents — NOT a command |
| `commands` | `.opencode/commands/` | copy bodies; owner-prefixed |
| `hooks`/`rules`/`mcp` | `.opencode/**` | copy verbatim (not invocable capabilities — no owner prefix) |
| `_core`/`schemas`/`templates`/`migrations` | `.opencode/**` | copied verbatim (45+ skills read `_core/`+`schemas/` at runtime — the dotfolder is intentionally self-contained) |
| (plugin) | `.opencode/plugins/dimmy-dev.ts` | thin TS adapter from `providers/opencode/plugin/`, placed under `plugins/` (PLURAL — the dir OpenCode scans) |
| (deps) | `.opencode/package.json` | declares `@opencode-ai/plugin` so OpenCode's startup `bun install` resolves the adapter's import |

## Notes

- **Historic bug (pre v1.29.2).** This handler previously mirrored the Claude/Codex layout: it never emitted `AGENTS.md`, projected commands as `skills/`, placed the TS plugin in `plugin/` (singular), and a placeholder build wrote an empty `.opencode/dist/`. OpenCode scans `agents/`, `commands/`, `plugins/` (plural) and reads `AGENTS.md` natively — so the old layout discovered nothing (the cloned/copied repo "installed nothing"). The v1.29.2 fix aligns every output to OpenCode's real discovery model.
- **Instructions.** OpenCode reads `AGENTS.md` natively as rules (and `CLAUDE.md` as a fallback). `opencode.json#instructions` lists `["AGENTS.md"]`; a project's Brain `AGENTS.md` is picked up by OpenCode's upward file-walk from the cwd (no need to list a non-resolving `{slug}-brain/AGENTS.md` placeholder in the global config).
- **`opencode.json` is STRICT (v1.29.3+).** OpenCode validates `opencode.json` with Zod `.strict()` — any unrecognized top-level key fails the WHOLE config to load (`Unrecognized key: <k>`). **Never** put a `"//"` comment key (or `$comment`) in the emitted file (a v1.29.2 regression did exactly this → `Unrecognized key: //`). JSON has no comments; if a comment is ever truly needed, OpenCode reads `opencode.jsonc` with real `//` lines (not adopted here — annotation lives in this contract). Only emit declared keys: `$schema`, `instructions` (string[]), `permission` (keys `edit`/`bash`/`webfetch`/… → `allow`|`ask`|`deny`).
- On projection, the frontmatter of model-facing `.md` files (agents/skills/commands) is rewritten for OpenCode by `engine/frontmatter.js` (applied via the executor): `tools` array → object (`{ name: true }`), `color` named Claude color → **YAML-quoted** hex `"#RRGGBB"` (an already-hex value or a valid theme token is kept; an unrecognized name is dropped), `model` dropped (never preset — the user chooses the model in the CLI), `argument-hint` dropped, and the Claude/dimmy-only fields `allowed-tools` / `non_user_invocable` / `protocol_skill_role` dropped (no OpenCode slot). The body is untouched. **Quoting the hex is required**: a bare `#` after `: ` starts a YAML comment, so `color: #06B6D4` parses empty and OpenCode rejects the agent.
- **Owner identity (OpenCode has no native namespacing like Claude's `/plugin:cmd`).** The `description` is prefixed `[<plugin>] …` (shown in the `/` palette) and the invocable NAME of a command is prefixed `<plugin>-<name>` (the command filename → `/<plugin>-<name>`). The slug `<plugin>` comes from `.claude-plugin/plugin.json` (fallback `package.json`) `name`. Idempotent (never double-prefixes). On adapt (reverse), the marker is stripped so the canonical source stays clean.
