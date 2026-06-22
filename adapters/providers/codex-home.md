# Provider Contract — codex-home

- **Target:** `codex`
- **Scope (kind):** `home` — CLI global config (`~/.codex/`); installation merges the projected `.codex/.` contents into `~/.codex/` (`mkdir -p ~/.codex && cp -R .codex/. ~/.codex/` — the trailing `/.` avoids nesting a `.codex` inside an existing `~/.codex/`).
- **Root:** `.codex`
- **Build step:** none

## Transforms

| Canonical | Destination | Rule |
|-----------|-------------|------|
| `agents/**` | `.codex/config.toml` `[agents.<name>]` + `.codex/AGENTS.md` | re-expressed as native agent tables (carry `description` only) and named in the capability index; no per-agent `.toml` file emitted |
| `skills`/`commands` (invocable) | `.codex/**` | bodies kept as sibling files; SKILL.md frontmatter reduced to `name`+`description`. `non_user_invocable` skills go to the bundle as `knowledge/` (below), not root |
| (consolidated) | `.codex/AGENTS.md` | scaffolded agent index |
| (consolidated) | `.codex/config.toml` | scaffolded runtime config; carries Prompt Defense Baseline as a `[prompt_defense]` table (`baseline = "…"`) |
| `hooks.json` | `.codex/hooks.json` (ROOT) | dimmy-dev ships a real Codex hook (not folded): Codex auto-scans `~/.codex/hooks.json` at a FIXED path, so it stays at root. Its `command` is ABSOLUTE → `$HOME/.codex/_dimmy-dev/hooks/codex_hook_adapter.py` |
| `hooks` (scripts) | `.codex/_dimmy-dev/hooks/` | `codex_hook_adapter.py` + canonical hook + `get_timestamp.py` in the private bundle (v1.30.0+) |
| `_core`/`schemas`/`templates`/`migrations` + `plugin.json` + `knowledge/` (v1.31.0+, clean name at bundle root) | `.codex/_dimmy-dev/**` | private bundle (v1.30.0+) — Codex does not read these natively (it scans only `config.toml`/`AGENTS.md`/`skills/`/`commands/`/`prompts/`/`rules/`); kept out of the root so a second plugin in `~/.codex/` can't collide. The doctrine `knowledge/` is a clean bundle-root member (never a `skills/` subdir inside the bundle) |
| `rules`/`mcp` | folded | merged into the consolidated context model |

## Notes

- **Namespacing — private bundle `_dimmy-dev/` (v1.30.0+).** Anything Codex does NOT read natively (`_core/`, `schemas/`, `templates/`, `migrations/`, hook scripts, the non-invocable doctrine `knowledge/` — clean name at the bundle root, v1.31.0+, never a `skills/` subdir inside the bundle, `plugin.json`) is projected into `_dimmy-dev/` at the `.codex/` root, never loose — Codex ignores the unknown `_dimmy-dev/` top-level dir, and a second plugin in the same `~/.codex/` can't overwrite this plugin's doctrine. STANDARD/root-read surfaces stay at root: `config.toml`, `AGENTS.md`, `skills/`, `commands/`. **`hooks.json` is the deliberate exception** — it stays at the `.codex/` ROOT because Codex auto-scans `~/.codex/hooks.json` at a FIXED conventional path (no config key points at a subdir; moving it silently breaks hook discovery). It carries an ABSOLUTE `command` into the bundle (`$HOME/.codex/_dimmy-dev/hooks/codex_hook_adapter.py`). The frozen 0.8.1 engine has no `privateBundleDir`; placement is materialized by `scripts/project-dimmy.mjs`. After upgrade the Codex hook must be re-trusted via `/hooks` (trust binds to the command hash, which changed).
- The Prompt Defense Baseline is carried inside `config.toml` under a dedicated `[prompt_defense]` table (`baseline = "…"`, a single escaped basic string), not as a markdown section. A dedicated table — rather than a bare root key — is **append-safe**: when this config is merged after an existing `~/.codex/config.toml` that ends in tables (e.g. `[desktop]`), a trailing root key would be parsed as a member of that last table; a table header re-scopes everything after it, so the baseline always resolves at `prompt_defense.baseline` regardless of merge position.
- Agents are not files: each canonical agent becomes an `[agents.<name>]` table in `config.toml` (carrying only `description`, Codex's real agent-table field) and is named in the `AGENTS.md` capability index.
- SKILL.md frontmatter is reduced to Codex's `name` + `description`. Claude-only fields (`color`/`tools`/`model`/`argument-hint`) have no Codex frontmatter slot and are dropped; where a native equivalent exists they are re-expressed (a skill's `agents/openai.yaml` — `color` → `interface.brand_color` hex, `tools` → `dependencies.tools`).
- Frontmatter adaptation is deterministic (`engine/frontmatter.js`, keep/rewrite/drop) for the in-markdown fields; the non-frontmatter re-expression into `openai.yaml` is handled agentically by the projector.
- **Owner identity (Codex has no native namespacing).** Every `description` is prefixed `[<plugin>] …` — in SKILL.md/command frontmatter, in the `[agents.<name>]` table descriptions in `config.toml`, and in the `AGENTS.md` capability index. The `AGENTS.md` index is additionally **grouped** under a `### <plugin>` heading (per-type sections demote to `####`) so capabilities are attributable to their owner when several plugins are installed. The slug `<plugin>` comes from `.claude-plugin/plugin.json` (fallback `package.json`) `name`; the prefix is idempotent and is stripped on adapt (reverse).
