'use strict';

// Codex (home scope). Codex's REAL native model (verified against
// developers.openai.com/codex, June 2026) is NOT "one .toml per agent renamed
// from markdown". Custom agents are `[agents.<name>]` tables in config.toml
// (config_file / description / nickname_candidates); skills are
// `skills/<name>/SKILL.md` whose frontmatter is `name` + `description` ONLY;
// instructions live in AGENTS.md. There is no per-agent markdown body, no
// per-agent `color`/`tools`/`model` frontmatter, and no agents/<name>.toml file.
//
// So we re-express canonical agents NATIVELY: each becomes an `[agents.<name>]`
// entry folded into config.toml by the codex:config-toml generator, and is named
// in the AGENTS.md capability index. We do NOT flatten agents into .toml files.
// Skills keep their real bodies as sibling files under skills/<name>/SKILL.md AND
// each INVOCABLE skill also emits an invocable prompt prompts/<name>.md — the
// surface Codex scans for the `/` menu (skills/ is a separate surface). Their
// frontmatter is reduced to name+description by the frontmatter adapter (the
// executor applies it via the frontmatterTarget tag set in _base.defaultCopy).
// The Prompt Defense Baseline rides in config.toml as a TOML string field.

const fs = require('fs');
const path = require('path');
const { planFromModules, defaultCopy, opScaffold } = require('./_base');
const { listRelativeFiles, opCopyPath } = require('../helpers');

// Codex slash commands sao custom prompts em prompts/<name>.md — a superficie que
// o Codex varre para o menu `/` (skills/ e superficie SEPARADA). O dimmy-dev nao
// tem commands/ — toda invocacao e uma skill (skills/<name>/SKILL.md). Para as
// skills INVOCAVEIS aparecerem no menu `/`, mantemos a copia real da skill como
// corpo model-visible em .codex/skills/<name>/SKILL.md (defaultCopy) E emitimos o
// prompt invocavel .codex/prompts/<name>.md (basename da PASTA da skill; um prompt
// e um arquivo unico, nao uma pasta). Pula as skills non_user_invocable (doutrina
// protocolar, nunca comando) — mesma deteccao do driver (regex no texto do SKILL.md).
function skillsAsSkillsAndPrompts({ repoRoot, targetRoot, module, sourceRelativePath, adapter }) {
  const ops = defaultCopy({ repoRoot, targetRoot, module, sourceRelativePath, adapter });
  const absSource = path.join(repoRoot, sourceRelativePath);
  for (const rel of listRelativeFiles(absSource)) {
    // So o SKILL.md primario vira prompt; _knowledge/README/outros arquivos sao pulados.
    if (path.posix.basename(rel) !== 'SKILL.md') {
      continue;
    }
    const skillName = rel.split('/')[0]; // skills/<name>/SKILL.md -> <name>
    let text = '';
    try {
      text = fs.readFileSync(path.join(absSource, rel), 'utf8');
    } catch {
      text = '';
    }
    if (/^non_user_invocable:\s*true\s*$/m.test(text)) {
      continue; // doutrina protocolar — nao e comando invocavel.
    }
    ops.push(opCopyPath({
      moduleId: module.id,
      sourceRelativePath: path.posix.join(sourceRelativePath, rel),
      destinationPath: path.join(targetRoot, 'prompts', `${skillName}.md`),
      frontmatterTarget: adapter.target, // 'codex' -> reduz a name+description + prompt-defense
    }));
  }
  return ops;
}

function planOperations(planInput, adapter) {
  const targetRoot = adapter.resolveRoot(planInput);
  const ops = planFromModules(planInput, adapter, {
    // Agents are NOT emitted as files — they are re-expressed as [agents.<name>]
    // tables in config.toml and indexed from AGENTS.md (see the generators).
    agents: () => [],
    skills: skillsAsSkillsAndPrompts,
    commands: defaultCopy,
    rules: () => [],
    hooks: () => [],
    mcp: () => [],
  });

  ops.push(opScaffold({
    moduleId: '__codex__',
    sourceRelativePath: 'AGENTS.md',
    destinationPath: path.join(targetRoot, 'AGENTS.md'),
    generator: 'codex:agents-md',
  }));
  ops.push(opScaffold({
    moduleId: '__codex__',
    sourceRelativePath: null,
    destinationPath: path.join(targetRoot, 'config.toml'),
    generator: 'codex:config-toml',
    carriesPromptDefense: true,
  }));

  return ops;
}

module.exports = { planOperations };
