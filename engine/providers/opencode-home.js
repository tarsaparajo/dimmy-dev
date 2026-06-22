'use strict';

// OpenCode (home scope). OpenCode's REAL native discovery model (verified against
// opencode.ai/docs, June 2026) is directory + config driven:
//   - instructions/rules: AGENTS.md (read natively; CLAUDE.md is a fallback). The
//     plugin's full operating doctrine is the canonical root AGENTS.md — OpenCode
//     gets it VERBATIM (no truncation; substrate is byte-identical to what Claude
//     reads, MI-1). A sibling CLAUDE.md -> AGENTS.md symlink is created too.
//   - agents: markdown files under agents/ (filename => agent name). Copied as-is.
//   - commands: markdown files under commands/ (filename => /command, body =>
//     prompt). The canonical source ships skills/, so each INVOCABLE skill is
//     re-expressed as a FLAT command file commands/<label>-<name>.md here — that
//     is what populates OpenCode's `/` palette. Non-invocable skills (the dimmy
//     driver moves them to skills/_knowledge) are NOT turned into commands.
//   - plugin: a TS/JS file under plugins/ (PLURAL) exporting a Plugin function.
//     OpenCode loads it directly and runs `bun install` for any package.json deps;
//     there is no compiled dist/ in OpenCode's model. The thin TS adapter source
//     lives at providers/opencode/plugin/ and is routed to .opencode/plugins/ by
//     the dimmy driver post-step (with a package.json declaring @opencode-ai/plugin).
//   - hooks/_core/schemas/templates: copied verbatim so the plugin is
//     self-contained (agents read _core/ doctrine + schemas at runtime).
//
// Historic bug (pre v1.29.2): this handler mirrored the Claude/Codex layout —
// it never emitted AGENTS.md, projected commands as skills/, and a placeholder
// build wrote an empty .opencode/dist/. OpenCode therefore discovered nothing.

const path = require('path');
const { planFromModules, defaultCopy } = require('./_base');
const {
  pluginLabel,
  opScaffold,
  opSymlink,
  opCopyPath,
  listRelativeFiles,
} = require('../helpers');
const fs = require('fs');

// OpenCode has no compiled-dist contract; the only real requirement is that the
// instructions file exists at the output root. Planning is the contract and the
// dimmy driver verification checks disk, so this is a no-op here.
function validate() {
  return [];
}

// Read a skill's `non_user_invocable` flag from its SKILL.md frontmatter. A true
// value means the skill is shared doctrine, not an invocable command — it must
// NOT become an OpenCode slash command (it ends up under skills/_knowledge).
function isInvocableSkill(absSkillMd) {
  let text = '';
  try {
    text = fs.readFileSync(absSkillMd, 'utf8');
  } catch {
    return true;
  }
  return !/^non_user_invocable:\s*true\s*$/m.test(text);
}

// Re-express the canonical skills/ dir as OpenCode commands/. Each invocable
// skill (skills/<name>/SKILL.md) becomes a FLAT, owner-prefixed command file
// (commands/<label>-<name>.md). OpenCode derives the command name from the
// filename and uses the markdown body as the prompt; the SKILL.md frontmatter
// (description/argument-hint) is carried and adapted by the executor. _knowledge
// reference docs and non-invocable skills are skipped (no command emitted).
function skillsToCommands({ repoRoot, targetRoot, module, sourceRelativePath, adapter }, label) {
  const absSource = path.join(repoRoot, sourceRelativePath);
  const marker = label ? `${label}-` : '';
  const ops = [];
  for (const rel of listRelativeFiles(absSource)) {
    const parts = rel.split('/');
    if (parts[0] === '_knowledge') {
      continue; // shared doctrine, not a command
    }
    if (path.posix.basename(rel) !== 'SKILL.md') {
      continue; // only the primary skill file becomes a command
    }
    const skillName = parts[0];
    if (!isInvocableSkill(path.join(absSource, rel))) {
      continue; // non_user_invocable -> never a command
    }
    const prefixed = marker && !skillName.startsWith(marker) ? `${marker}${skillName}` : skillName;
    ops.push(opCopyPath({
      moduleId: module.id,
      sourceRelativePath: path.posix.join(sourceRelativePath, rel),
      destinationPath: path.join(targetRoot, 'commands', `${prefixed}.md`),
      // commands are model-facing markdown: adapt frontmatter to OpenCode + carry
      // the owner label. nameOverride keeps any `name:` field aligned to the file.
      frontmatterTarget: adapter.target,
      nameOverride: prefixed,
    }));
  }
  return ops;
}

// Owner-prefix agent FILES so OpenCode shows them with the plugin identity, the
// SAME way skills->commands are prefixed (commands/<label>-<name>.md). Without
// this, `@` (agents) listed bare names while `/` (commands) listed `<label>-…` —
// an inconsistency. dimmy-dev agents are NESTED (agents/<phase>/<agent>.md, up to
// two levels), so we prefix the FILE BASENAME and PRESERVE the subpath:
//   agents/modeling/wave-8/lens-32.md -> agents/modeling/wave-8/<label>-lens-32.md
// nameOverride carries the prefixed name to the executor, which writes the agent's
// `name:` field (remapping `identifier:` -> `name:` for OpenCode; see
// engine/frontmatter.js). Idempotent: an already-prefixed basename is left alone.
function agentsToPrefixed({ repoRoot, targetRoot, module, sourceRelativePath, adapter }, label) {
  if (!label) {
    return defaultCopy({ repoRoot, targetRoot, module, sourceRelativePath, adapter });
  }
  const absSource = path.join(repoRoot, sourceRelativePath);
  const marker = `${label}-`;
  const ops = [];
  for (const rel of listRelativeFiles(absSource)) {
    if (path.posix.basename(rel) === 'README.md') {
      // Non-capability doc — copy verbatim, no prefix, no frontmatter rewrite.
      ops.push(opCopyPath({
        moduleId: module.id,
        sourceRelativePath: path.posix.join(sourceRelativePath, rel),
        destinationPath: path.join(targetRoot, sourceRelativePath, rel),
      }));
      continue;
    }
    const dir = path.posix.dirname(rel); // '' for a flat agent, else the subpath
    const file = path.posix.basename(rel);
    const ext = path.posix.extname(file);
    const base = file.slice(0, file.length - ext.length);
    const prefixedBase = base.startsWith(marker) ? base : `${marker}${base}`;
    const destRel = dir === '.' || dir === '' ? `${prefixedBase}${ext}` : path.posix.join(dir, `${prefixedBase}${ext}`);
    ops.push(opCopyPath({
      moduleId: module.id,
      sourceRelativePath: path.posix.join(sourceRelativePath, rel),
      destinationPath: path.join(targetRoot, sourceRelativePath, destRel),
      // model-facing markdown: adapt frontmatter to OpenCode + carry the owner
      // label; nameOverride rewrites the agent name field (identifier/name).
      frontmatterTarget: adapter.target,
      nameOverride: prefixedBase,
    }));
  }
  return ops;
}

function planOperations(planInput, adapter) {
  const label = pluginLabel(planInput.repoRoot);
  const targetRoot = adapter.resolveRoot(planInput);

  const ops = planFromModules(planInput, adapter, {
    // Agents are owner-prefixed (file basename + `name:` field) so OpenCode's `@`
    // listing shows the plugin identity, consistent with skills->commands.
    agents: ctx => agentsToPrefixed(ctx, label),
    // skills/ canonical dir is re-expressed as OpenCode commands/.
    skills: ctx => skillsToCommands(ctx, label),
    commands: defaultCopy,
    hooks: defaultCopy,
    rules: defaultCopy,
    mcp: defaultCopy,
  });

  // AGENTS.md: OpenCode's native instructions file. Emit the canonical root
  // AGENTS.md VERBATIM (full doctrine, byte-identical to what Claude reads), then
  // link CLAUDE.md -> AGENTS.md (INV-1/INV-3 of SUBSTRATE_FILENAME_PROTOCOL).
  ops.push(opScaffold({
    moduleId: '__opencode__',
    sourceRelativePath: 'AGENTS.md',
    destinationPath: path.join(targetRoot, 'AGENTS.md'),
    generator: 'opencode:agents-md',
    carriesPromptDefense: true,
  }));
  ops.push(opSymlink({
    moduleId: '__opencode__',
    destinationPath: path.join(targetRoot, 'CLAUDE.md'),
    linkTarget: 'AGENTS.md',
  }));

  // package.json: lets OpenCode's startup `bun install` resolve the plugin's
  // @opencode-ai/plugin import. Emitted as a scaffold (deterministic content).
  ops.push(opScaffold({
    moduleId: '__opencode__',
    sourceRelativePath: null,
    destinationPath: path.join(targetRoot, 'package.json'),
    generator: 'opencode:package-json',
  }));

  return ops;
}

module.exports = { planOperations, validate, skillsToCommands, agentsToPrefixed, isInvocableSkill };
