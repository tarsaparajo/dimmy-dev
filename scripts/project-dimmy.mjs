#!/usr/bin/env node
// project-dimmy.mjs — re-baseline da projecao dimmy-dev na engine bundlada (0.8.1).
// Reusa a engine (resolve -> planAll -> applyPlan) com TODOS os fixes 0.6-0.8.1
// nativos (config.toml [prompt_defense] table, SKILL.md colon-quoting, color
// quoting, model-drop, owner-identity, skip de dirs nao-tratados), e adiciona 3
// post-steps que preservam o que a engine nao cobre (decisoes do operador):
//   A. re-colocar doutrina (_core/schemas/templates/migrations) — senao quebra
//   B. filtro non_user_invocable — 8 skills protocolares viram _knowledge
//   C. re-colocar adapters de hook (providers/opencode|codex)
//
// Uso: node scripts/project-dimmy.mjs [--dry-run|--apply]

import { readFileSync, existsSync, readdirSync, mkdirSync, copyFileSync, rmSync, renameSync, statSync } from 'node:fs';
import { join, dirname } from 'node:path';
import { createRequire } from 'node:module';

const require = createRequire(import.meta.url);
const ROOT = process.cwd();
const apply = process.argv.includes('--apply');

const enginePath = join(ROOT, 'engine');
if (!existsSync(enginePath)) {
  process.stderr.write('[project-dimmy] engine/ bundlada nao encontrada.\n');
  process.exit(1);
}
const { resolve } = require(join(enginePath, 'resolver.js'));
const projector = require(join(enginePath, 'projector.js'));
const executor = require(join(enginePath, 'executor.js'));
const { generators } = require(join(enginePath, 'builder.js'));
const buildOpencode = require(join(enginePath, 'build-opencode.js'));
const helpers = require(join(enginePath, 'helpers.js'));

const LABEL = helpers.pluginLabel(ROOT); // 'dimmy-dev'

// ---- helpers de filesystem ----
function copyTree(src, dst, { skipPyc = true } = {}) {
  if (!existsSync(src)) return 0;
  let n = 0;
  for (const e of readdirSync(src, { withFileTypes: true })) {
    if (skipPyc && (e.name === '__pycache__' || e.name.endsWith('.pyc'))) continue;
    const s = join(src, e.name), d = join(dst, e.name);
    if (e.isDirectory()) { mkdirSync(d, { recursive: true }); n += copyTree(s, d, { skipPyc }); }
    else { mkdirSync(dirname(d), { recursive: true }); copyFileSync(s, d); n++; }
  }
  return n;
}

// Skills canonicas com non_user_invocable: true (fonte da verdade = canonico).
function nonInvocableSkills() {
  const out = [];
  const skillsDir = join(ROOT, 'skills');
  for (const e of readdirSync(skillsDir, { withFileTypes: true })) {
    if (!e.isDirectory()) continue;
    const f = join(skillsDir, e.name, 'SKILL.md');
    if (!existsSync(f)) continue;
    const txt = readFileSync(f, 'utf8');
    if (/^non_user_invocable:\s*true\s*$/m.test(txt)) out.push(e.name);
  }
  return out;
}

// ---- main ----
// Passo 0: build OpenCode dist ANTES de planAll — o adapter OpenCode valida
// dist/ ja na fase de planejamento (planScaffold), nao so no apply.
buildOpencode.build(ROOT);

const { modules } = resolve(ROOT, { targets: ['all'] });
// dimmy-dev: Claude usa a arvore canonica direto; projetar so opencode + codex.
const targets = ['opencode', 'codex'];
const plans = projector.planAll(targets, { repoRoot: ROOT, projectRoot: ROOT, homeDir: ROOT, modules });

if (!apply) {
  const rows = projector.renderPropagationPlan(plans);
  process.stdout.write(`${JSON.stringify({ mode: 'dry-run', targets, rows }, null, 2)}\n`);
  process.exit(0);
}

// Passo engine: aplicar planos (fixes 0.6-0.8.1 nativos).
const results = [];
for (const plan of plans) {
  results.push({ target: plan.adapter.target, ...executor.applyPlan(plan, { repoRoot: ROOT, generators }) });
}

// Post-step A: re-colocar doutrina (preserva funcionamento — operador).
const DOCTRINE = ['_core', 'schemas', 'templates', 'migrations'];
let placedDoctrine = 0;
for (const dot of ['.opencode', '.codex']) {
  for (const d of DOCTRINE) {
    placedDoctrine += copyTree(join(ROOT, d), join(ROOT, dot, d));
  }
}

// Post-step B: filtro non_user_invocable -> mover para skills/_knowledge/.
const protocolar = nonInvocableSkills();
let relocated = 0;
for (const dot of ['.opencode', '.codex']) {
  const skillsRoot = join(ROOT, dot, 'skills');
  if (!existsSync(skillsRoot)) continue;
  for (const name of protocolar) {
    // a projecao pode ter aplicado owner-prefix (dimmy-dev-<name>) no OpenCode.
    for (const cand of [name, `${LABEL}-${name}`]) {
      const from = join(skillsRoot, cand);
      if (existsSync(from) && statSync(from).isDirectory()) {
        const knowledgeDir = join(skillsRoot, '_knowledge');
        mkdirSync(knowledgeDir, { recursive: true });
        const to = join(knowledgeDir, name);
        rmSync(to, { recursive: true, force: true });
        renameSync(from, to);
        relocated++;
      }
    }
  }
}

// Post-step C: re-colocar adapters de hook (a engine nao os gera).
const nOc = copyTree(join(ROOT, 'providers', 'opencode'), join(ROOT, '.opencode'));
const nCx = copyTree(join(ROOT, 'providers', 'codex'), join(ROOT, '.codex'));

const ok = results.every((r) => r.ok);
process.stdout.write(`${JSON.stringify({
  mode: 'apply', ok, label: LABEL,
  engine_applied: results.map(r => ({ target: r.target, ops: (r.results || []).length, ok: r.ok })),
  doctrine_files_placed: placedDoctrine,
  non_invocable_skills_relocated: relocated,
  non_invocable_skills: protocolar,
  hook_adapters: { opencode: nOc, codex: nCx },
}, null, 2)}\n`);
process.exit(ok ? 0 : 1);
