'use strict';

// Google Antigravity (home scope). Antigravity's REAL native model (verified
// against antigravity.google/docs + the Antigravity CLI plugin-bundle format,
// 2026; the docs site is JS-rendered so the projection also follows the
// established `.antigravity/` shape from the sibling global-plugins plugin) is a
// NAMESPACED plugin bundle: a plugin installs into
// `~/.gemini/antigravity-cli/plugins/<name>/` and is a directory bundle of a
// required `plugin.json` plus optional `skills/`, `agents/`, `rules/`,
// `mcp_config.json` and `hooks.json`. A skill is `skills/<name>/SKILL.md` whose
// frontmatter is `name` + `description` (the same open Skills standard Claude and
// Codex use); an agent is `agents/<...>.md` with `name` + `description`; a rule
// is `rules/<name>.md`. Because a plugin lives under its OWN `plugins/<slug>/`
// directory, Antigravity namespaces plugins NATIVELY — so, unlike Codex/OpenCode,
// we do NOT owner-prefix capability names or descriptions here (this mirrors how
// Claude namespaces as `/plugin:cmd` and Antigravity by bundle path).
//
// This module targets the **Antigravity CLI (AGY CLI)**, not the IDE: the CLI has
// a real packaged plugin bundle with parity to Claude Code (plugin.json + skills/
// + agents/ + hooks.json), whereas the IDE only exposes loose `.agent/`
// customization files. Modeling AGY CLI preserves 100% of the canonical
// capability surface without loss.
//
// dimmy-dev conventions (differ from the global-plugins reference): dimmy has NO
// `commands/`, `rules/` or `mcp/` canonical dirs (all invocation is via
// `skills/<name>/SKILL.md`); its agents are NESTED (agents/<phase>/<agent>.md, up
// to two levels) carrying `identifier:` frontmatter. So the projection is the
// SIMPLE codex-style shape: skills + agents copy as native sibling files
// (defaultCopy preserves the nested subpath), the frontmatter adapter reduces
// each to Antigravity's name+description (identifier -> name, no owner-prefix),
// and a deterministic plugin.json manifest is scaffolded. The Prompt Defense
// Baseline rides inside each model-facing markdown (skills/agents via defaultCopy)
// exactly as on Claude. The private bundle `_dimmy-dev/` (doctrine, schemas,
// knowledge, hooks, provenance) is materialized by the driver post-steps
// (scripts/project-dimmy.mjs), NOT here — dimmy's frozen 0.8.1 engine has no
// payloadCopy/namespacePrivateFolders, so namespacing is the driver's job.

const path = require('path');
const { planFromModules, defaultCopy, opScaffold } = require('./_base');

function planOperations(planInput, adapter) {
  const targetRoot = adapter.resolveRoot(planInput);
  const ops = planFromModules(planInput, adapter, {
    // Skills and agents copy as native sibling files; Antigravity reads
    // skills/<name>/SKILL.md and agents/<...>.md at the plugin-bundle root.
    // defaultCopy preserves dimmy's nested agent subpaths (agents/<phase>/<a>.md)
    // and tags the ops with the antigravity frontmatter target so the executor
    // reduces each file to name+description (see engine/frontmatter.js).
    agents: defaultCopy,
    skills: defaultCopy,
    // dimmy ships no commands/rules/mcp dirs; the empty handlers are defensive so
    // a stray dir is skipped rather than verbatim-copied.
    commands: () => [],
    rules: () => [],
    mcp: () => [],
    hooks: () => [],
  });

  // Scaffold the required plugin.json bundle manifest (name/version/description +
  // skills[]/agents[] arrays derived from the canonical capabilities). The Prompt
  // Defense Baseline is NOT carried here (plugin.json is pure metadata, not a .md)
  // — it rides inside each model-facing markdown (skills/agents) via defaultCopy,
  // exactly as on Claude.
  ops.push(opScaffold({
    moduleId: '__antigravity__',
    sourceRelativePath: null,
    destinationPath: path.join(targetRoot, 'plugin.json'),
    generator: 'antigravity:plugin-json',
  }));

  return ops;
}

module.exports = { planOperations };
