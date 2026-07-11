'use strict';

// Builder: assembles the projection plan for a whole plugin by resolving the
// manifests (resolver) and planning each target (projector). Also hosts the
// scaffold generators the executor calls for non-1:1 outputs (the codex
// AGENTS.md capability index and config.toml).

const fs = require('fs');
const path = require('path');
const { resolve } = require('./resolver');
const { planAll } = require('./projector');
const { collectComponents } = require('./providers/_base');
const { pluginLabel, prefixDescription, listRelativeFiles } = require('./helpers');

// Escape a value for a TOML basic string (double-quoted). Newlines are folded to
// spaces; backslashes and quotes are escaped. Codex agent descriptions are short
// single-line strings, so this stays simple and deterministic.
function tomlString(value) {
  return `"${String(value).replace(/\\/g, '\\\\').replace(/"/g, '\\"').replace(/\s*\n\s*/g, ' ').trim()}"`;
}

// Re-express canonical agents as Codex `[agents.<name>]` config.toml tables. Each
// canonical agent contributes its name + description (the only fields Codex's
// native agent-table schema carries: config_file / description /
// nickname_candidates). Other frontmatter (a tools array, a named color) has NO
// Codex slot and is intentionally NOT emitted here — it is dropped from
// frontmatter and, where a real equivalent exists, re-expressed by the agentic
// projector (color -> openai.yaml interface.brand_color, etc.). `model` is never
// preset on any provider (a CLI/runtime choice), so it never reaches here.
function codexAgentTables(repoRoot) {
  const agents = collectComponents(repoRoot, 'agents');
  if (!agents.length) {
    return '';
  }
  const label = pluginLabel(repoRoot);
  const out = ['', '# Custom agents (native Codex [agents.<name>] tables).',
    '# Re-expressed from canonical agents; their guidance is indexed in AGENTS.md.'];
  for (const a of agents) {
    out.push('', `[agents.${a.name}]`);
    if (a.description) {
      // Prefix the owner label BEFORE TOML-escaping so it rides inside the string.
      out.push(`description = ${tomlString(prefixDescription(a.description, label))}`);
    }
  }
  return `${out.join('\n')}\n`;
}

// Build a deterministic capability index (markdown) describing the agents,
// skills, and commands a plugin ships, derived from the canonical source. Each
// single-file provider embeds this index so the model is aware of every
// capability and where its body lives, rather than receiving an empty file.
function capabilityIndex(repoRoot, { bodyDir } = {}) {
  const groups = [
    // Codex agents are re-expressed as config.toml [agents.<name>] tables, not
    // files under .codex/agents/ — so the agents group points at config.toml.
    { dir: 'agents', label: 'Agents', noun: 'agent', whereOverride: 'config.toml `[agents.<name>]`' },
    { dir: 'skills', label: 'Skills', noun: 'skill' },
    { dir: 'commands', label: 'Commands', noun: 'command' },
  ];
  const ownerLabel = pluginLabel(repoRoot);
  const lines = ['## Capability Index', ''];
  // Group the whole index under the owning plugin so, with several plugins
  // installed, every capability is clearly attributable to its owner (Codex has
  // no native namespacing). Per-type sections demote to #### under it.
  const typeHeading = ownerLabel ? '#### ' : '### ';
  if (ownerLabel) {
    lines.push(`### ${ownerLabel}`, '');
  }
  for (const g of groups) {
    const items = collectComponents(repoRoot, g.dir);
    if (!items.length) {
      continue;
    }
    lines.push(`${typeHeading}${g.label}`, '');
    for (const it of items) {
      let where = '';
      if (g.whereOverride) {
        where = ` — ${g.whereOverride}`;
      } else if (bodyDir) {
        where = ` — \`${bodyDir}/${g.dir}/\``;
      }
      const desc = it.description ? ` — ${prefixDescription(it.description, ownerLabel)}` : '';
      lines.push(`- **${it.name}**${desc}${where}`);
    }
    lines.push('');
  }
  return lines.join('\n');
}

// Fold any canonical rules/*.md bodies into a "Conventions / Rules" section.
// Codex and OpenCode read instruction rules from their single AGENTS.md, so a
// plugin that ships a rules/ layer has it folded here. Empty (no section) when
// there is no rules/ dir — so plugins without rules are unaffected.
function foldedRules(repoRoot) {
  const fs = require('fs');
  const path = require('path');
  const dir = path.join(repoRoot, 'rules');
  let files = [];
  try {
    files = fs.readdirSync(dir).filter(f => f.endsWith('.md') && f.toLowerCase() !== 'readme.md').sort();
  } catch {
    return '';
  }
  if (!files.length) {
    return '';
  }
  const out = ['## Conventions / Rules', ''];
  for (const f of files) {
    let body = fs.readFileSync(path.join(dir, f), 'utf8');
    body = body.replace(/^---\n[\s\S]*?\n---\n?/, '').trim();
    out.push(body, '');
  }
  return out.join('\n');
}

// Scaffold Antigravity's required plugin.json bundle manifest. A plugin bundle's
// only required file: name/version/description (identity from the canonical
// `.claude-plugin/plugin.json`, fallback package.json) plus arrays naming the
// skills and agents the bundle ships. The arrays are DERIVED from the projected
// capabilities so the manifest always matches what was emitted; deterministic
// (sorted, no timestamps) so the drift guard can byte-compare.
//
// dimmy specifics (why this does NOT reuse collectComponents for agents): dimmy's
// agents are NESTED (agents/<phase>/<agent>.md) and carry `identifier:`, not
// `name:`. collectComponents would flatten each to its basename and emit a WRONG
// path (agents/lens-05.md instead of agents/modeling/wave-5/lens-05.md). So
// agents[] is built from the REAL relative paths under agents/. skills[] excludes
// the non_user_invocable protocol skills (they are shared doctrine moved to the
// private bundle's knowledge/ by the driver, never invocable capabilities).
function antigravityPluginJson(repoRoot) {
  let identity = {};
  for (const rel of [path.join('.claude-plugin', 'plugin.json'), 'package.json']) {
    try {
      identity = JSON.parse(fs.readFileSync(path.join(repoRoot, rel), 'utf8'));
      if (identity && typeof identity.name === 'string' && identity.name.trim()) {
        break;
      }
    } catch {
      identity = {};
    }
  }
  const name = (identity.name || pluginLabel(repoRoot) || '').trim();

  // agents[] — FLAT paths agents/<name>.md (basename only). The AGY CLI reads only
  // top-level agent files and silently drops nested ones, so the Antigravity
  // projection flattens dimmy's nested agents (agents/<phase>/<name>.md) to
  // agents/<name>.md (see engine/providers/antigravity-home.js agentsFlat). The
  // manifest must list the SAME flat paths the projection emits. Basenames are
  // unique across dimmy's agents (a collision is caught by the compliance guard).
  const agents = listRelativeFiles(path.join(repoRoot, 'agents'))
    .filter(rel => rel.endsWith('.md') && path.posix.basename(rel).toLowerCase() !== 'readme.md')
    .map(rel => `agents/${path.posix.basename(rel)}`)
    .sort();

  // skills[] — canonical skills/<name>/SKILL.md, EXCLUDING non_user_invocable
  // protocol skills (they become bundle knowledge/, not invocable capabilities).
  const skills = [];
  for (const rel of listRelativeFiles(path.join(repoRoot, 'skills'))) {
    if (path.posix.basename(rel) !== 'SKILL.md') {
      continue;
    }
    let text = '';
    try {
      text = fs.readFileSync(path.join(repoRoot, 'skills', rel), 'utf8');
    } catch {
      text = '';
    }
    if (/^non_user_invocable:\s*true\s*$/m.test(text)) {
      continue; // shared doctrine, not an invocable capability
    }
    skills.push(`skills/${rel.split('/')[0]}/SKILL.md`);
  }
  skills.sort();

  const manifest = {
    name,
    version: (identity.version || '0.0.0'),
    description: (identity.description || ''),
  };
  if (skills.length) manifest.skills = skills;
  if (agents.length) manifest.agents = agents;
  return `${JSON.stringify(manifest, null, 2)}\n`;
}

// Build the full multi-target projection plan for a plugin.
function buildProjectionPlan(pluginRoot, request = {}) {
  const { modules, targets, manifests } = resolve(pluginRoot, request);
  const plans = planAll(targets, {
    repoRoot: pluginRoot,
    projectRoot: request.projectRoot || pluginRoot,
    homeDir: request.homeDir,
    modules,
  });
  return { manifests, modules, targets, plans };
}

// Scaffold generators: generator-name -> function(op, ctx) => string content.
// These produce deterministic content for non-copy operations.
const generators = {
  'codex:config-toml'(op, ctx) {
    const defense = require('./prompt-defense').baselineBlock();
    const agentTables = codexAgentTables(ctx.repoRoot);
    // The baseline is carried as `[prompt_defense] baseline = "…"` — a DEDICATED
    // TOML table, NOT a bare root key. A bare root key is position-dependent: when
    // this generated config is appended/merged into an existing ~/.codex/config.toml
    // that already ends in tables (e.g. [desktop]), a trailing root key falls under
    // the LAST table and Codex reads it as desktop.prompt_defense_baseline. A table
    // header re-scopes everything after it, so `[prompt_defense]` is append-safe at
    // any position. The value is one escaped basic string via tomlString() (folds
    // newlines, escapes \\ and "), which also avoids the brittle triple-quoted form
    // (a `"""` inside the baseline would terminate it early).
    return [
      '#:schema https://developers.openai.com/codex/config-schema.json',
      '',
      'approval_policy = "on-request"',
      'sandbox_mode = "workspace-write"',
      '',
      '[prompt_defense]',
      `baseline = ${tomlString(defense)}`,
      agentTables,
    ].join('\n');
  },
  'codex:agents-md'(op, ctx) {
    const rules = foldedRules(ctx.repoRoot);
    return [
      '# Agents',
      '',
      'This plugin re-expresses its agents as native Codex `[agents.<name>]`',
      'tables in `config.toml`; their roles are named in the index below. Skills',
      'and commands are installed as skills plus invocable prompts under `.codex/` (skill',
      'frontmatter reduced to Codex\'s `name` + `description`). Provider-specific',
      'agent metadata that has no Codex frontmatter slot (named color, a tools',
      'array) is intentionally not carried here; `model` is never preset on any',
      'provider (a CLI/runtime choice).',
      '',
      capabilityIndex(ctx.repoRoot, { bodyDir: '.codex' }),
      ...(rules ? ['', rules] : []),
    ].join('\n');
  },
  // OpenCode reads AGENTS.md natively as the plugin's full instruction substrate
  // (unlike Codex, OpenCode does NOT re-express agents into config tables — it
  // reads agent .md files from agents/ AND the full AGENTS.md as rules). So this
  // generator emits the canonical root AGENTS.md VERBATIM — byte-identical to
  // what Claude reads (MI-1). The executor injects the Prompt Defense Baseline
  // (op.carriesPromptDefense) idempotently. Falls back to a thin capability
  // index only if the plugin ships no root AGENTS.md.
  'opencode:agents-md'(op, ctx) {
    const fs = require('fs');
    const path = require('path');
    const canonical = path.join(ctx.repoRoot, 'AGENTS.md');
    try {
      return fs.readFileSync(canonical, 'utf8');
    } catch {
      const rules = foldedRules(ctx.repoRoot);
      return [
        '# Agents',
        '',
        capabilityIndex(ctx.repoRoot, { bodyDir: '.opencode' }),
        ...(rules ? ['', rules] : []),
      ].join('\n');
    }
  },
  // Minimal package.json so OpenCode's startup `bun install` resolves the plugin
  // TS adapter's `@opencode-ai/plugin` import. OpenCode loads plugins directly
  // from plugins/ (TS/JS), so there is no build/dist — only the dependency.
  'opencode:package-json'(op, ctx) {
    const label = pluginLabel(ctx.repoRoot) || 'plugin';
    const pkg = {
      name: `${label}-opencode`,
      private: true,
      description: `OpenCode projection of the ${label} plugin (provides the plugins/ TS adapter dependency).`,
      type: 'module',
      dependencies: {
        '@opencode-ai/plugin': 'latest',
      },
    };
    return `${JSON.stringify(pkg, null, 2)}\n`;
  },
  // Antigravity's required plugin.json bundle manifest (name/version/description +
  // skills[]/agents[] derived from the canonical capabilities). Pure metadata — no
  // Prompt Defense Baseline here (it rides in each model-facing .md via defaultCopy).
  'antigravity:plugin-json'(op, ctx) {
    return antigravityPluginJson(ctx.repoRoot);
  },
};

module.exports = { buildProjectionPlan, generators };
