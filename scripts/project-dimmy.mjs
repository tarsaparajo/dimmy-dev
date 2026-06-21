#!/usr/bin/env node
// project-dimmy.mjs — re-baseline da projecao dimmy-dev na engine bundlada (0.8.1).
// Reusa a engine (resolve -> planAll -> applyPlan) com TODOS os fixes 0.6-0.8.1
// nativos (config.toml [prompt_defense] table, SKILL.md colon-quoting, color
// quoting, model-drop, owner-identity, skip de dirs nao-tratados), e adiciona
// post-steps que preservam o que a engine nao cobre (decisoes do operador):
//   A. re-colocar doutrina (_core/schemas/templates/migrations) — agentes leem
//      _core/ + schemas/ em runtime, entao a projecao e self-contained
//   B. filtro non_user_invocable — 8 skills protocolares viram _knowledge
//   C. re-colocar adapters de hook + config dos providers
//      - OpenCode: opencode.json -> .opencode/ ; plugin TS -> .opencode/plugins/
//        (PLURAL — pasta que o OpenCode varre). package.json + AGENTS.md +
//        commands/ ja sao emitidos pela engine (opencode-home + generators).
//      - Codex: providers/codex/* -> .codex/ (hooks.json + adapter). O registro
//        do hook em config.toml + AGENTS.md vem da engine (codex:config-toml).
//   D. limpeza de layout legado (pre v1.29.2): .opencode/plugin (singular),
//      .opencode/dist, .opencode/skills (skills viraram commands).
//
// Uso: node scripts/project-dimmy.mjs [--dry-run|--apply]

import { readFileSync, existsSync, readdirSync, mkdirSync, copyFileSync, rmSync, renameSync, statSync, lstatSync } from 'node:fs';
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
const helpers = require(join(enginePath, 'helpers.js'));

const LABEL = helpers.pluginLabel(ROOT); // 'dimmy-dev'

// ---- helpers de filesystem ----
function isLink(p) {
  try { return lstatSync(p).isSymbolicLink(); } catch { return false; }
}
// OS junk that must never reach a projected dotfolder (macOS Finder metadata +
// AppleDouble resource forks + Windows thumbnails). Skipped alongside __pycache__.
function isJunk(name) {
  return name === '.DS_Store' || name.startsWith('._') || name === 'Thumbs.db';
}
function copyTree(src, dst, { skipPyc = true } = {}) {
  if (!existsSync(src)) return 0;
  let n = 0;
  for (const e of readdirSync(src, { withFileTypes: true })) {
    if (skipPyc && (e.name === '__pycache__' || e.name.endsWith('.pyc'))) continue;
    if (isJunk(e.name)) continue;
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
// (v1.29.2+) Sem passo de build OpenCode: o OpenCode carrega plugins TS/JS
// direto de plugins/ e roda `bun install` para deps do package.json — nao ha
// dist/ no modelo do OpenCode (o build placeholder anterior so gerava barris
// vazios que o OpenCode nem lia).

const { modules } = resolve(ROOT, { targets: ['all'] });
// dimmy-dev: Claude usa a arvore canonica direto; projetar so opencode + codex.
const targets = ['opencode', 'codex'];
const plans = projector.planAll(targets, { repoRoot: ROOT, projectRoot: ROOT, homeDir: ROOT, modules });

if (!apply) {
  const rows = projector.renderPropagationPlan(plans);
  process.stdout.write(`${JSON.stringify({ mode: 'dry-run', targets, rows }, null, 2)}\n`);
  process.exit(0);
}

// Pre-apply (v1.29.4+): WIPE os dirs de componente que a engine projeta via
// merge file-a-file (defaultCopy NAO substitui o destino — so mapeia source->op).
// Sem isso, renomeacoes de layout entre versoes deixam lixo: a v1.29.2 trocou
// agents de owner-prefixed (dimmy-dev-briefing/) para canonico (briefing/), mas
// os dirs antigos nunca eram removidos -> 146 agentes (73 x 2), projecao nao
// idempotente. Limpar ANTES do applyPlan garante mirror exato do canonico.
// (plugin/dist/skills sao limpos no post-step D pos-apply pois sao relocacoes.)
let preCleaned = 0;
for (const dot of ['.opencode', '.codex']) {
  for (const comp of ['agents', 'commands']) {
    const dir = join(ROOT, dot, comp);
    if (existsSync(dir) || isLink(dir)) { rmSync(dir, { recursive: true, force: true }); preCleaned++; }
  }
}

// Passo engine: aplicar planos (fixes 0.6-0.8.1 nativos).
const results = [];
for (const plan of plans) {
  results.push({ target: plan.adapter.target, ...executor.applyPlan(plan, { repoRoot: ROOT, generators }) });
}

// Post-step D (limpeza): remover layout legado antes de re-colocar (pre v1.29.2).
// .opencode/plugin (singular -> agora plugins/), .opencode/dist (sem build),
// .opencode/skills (skills viraram commands/ no OpenCode). Idempotente.
let cleaned = 0;
for (const stale of [
  join(ROOT, '.opencode', 'plugin'),
  join(ROOT, '.opencode', 'dist'),
  join(ROOT, '.opencode', 'skills'),
]) {
  if (existsSync(stale) || isLink(stale)) { rmSync(stale, { recursive: true, force: true }); cleaned++; }
}

// Post-step A: re-colocar doutrina (agentes leem _core/ + schemas/ em runtime —
// a projecao precisa ser self-contained em ambos os providers).
const DOCTRINE = ['_core', 'schemas', 'templates', 'migrations'];
let placedDoctrine = 0;
for (const dot of ['.opencode', '.codex']) {
  for (const d of DOCTRINE) {
    placedDoctrine += copyTree(join(ROOT, d), join(ROOT, dot, d));
  }
}

// Post-step B: skills non_user_invocable sao DOUTRINA (lidas por agentes), nunca
// comandos. No OpenCode a engine ja as exclui de commands/ — copiar para
// .opencode/skills/_knowledge/ para ficarem disponiveis a leitura. No Codex elas
// sao copiadas como skills/<name> pela engine; movem-se para skills/_knowledge/.
const protocolar = nonInvocableSkills();
let relocated = 0;
// OpenCode: copiar (nao mover — a engine nao as projetou) para skills/_knowledge.
const ocKnowledge = join(ROOT, '.opencode', 'skills', '_knowledge');
for (const name of protocolar) {
  const from = join(ROOT, 'skills', name);
  if (existsSync(from) && statSync(from).isDirectory()) {
    relocated += copyTree(from, join(ocKnowledge, name));
  }
}
// Codex: mover skills/<name> (ou owner-prefixado) para skills/_knowledge/.
const cxSkillsRoot = join(ROOT, '.codex', 'skills');
if (existsSync(cxSkillsRoot)) {
  for (const name of protocolar) {
    for (const cand of [name, `${LABEL}-${name}`]) {
      const from = join(cxSkillsRoot, cand);
      if (existsSync(from) && statSync(from).isDirectory()) {
        const knowledgeDir = join(cxSkillsRoot, '_knowledge');
        mkdirSync(knowledgeDir, { recursive: true });
        const to = join(knowledgeDir, name);
        rmSync(to, { recursive: true, force: true });
        renameSync(from, to);
      }
    }
  }
}

// Post-step C: re-colocar config + adapters de hook dos providers (a engine nao
// os gera). OpenCode: opencode.json -> raiz ; plugin TS -> plugins/ (PLURAL).
mkdirSync(join(ROOT, '.opencode', 'plugins'), { recursive: true });
copyFileSync(join(ROOT, 'providers', 'opencode', 'opencode.json'), join(ROOT, '.opencode', 'opencode.json'));
const nOc = 1 + copyTree(join(ROOT, 'providers', 'opencode', 'plugin'), join(ROOT, '.opencode', 'plugins'));
// Codex: hooks.json + adapter + plugin.json -> .codex/ (config.toml + AGENTS.md
// vem da engine via codex:config-toml / codex:agents-md).
const nCx = copyTree(join(ROOT, 'providers', 'codex'), join(ROOT, '.codex'));

const ok = results.every((r) => r.ok);
process.stdout.write(`${JSON.stringify({
  mode: 'apply', ok, label: LABEL,
  engine_applied: results.map(r => ({ target: r.target, ops: (r.results || []).length, ok: r.ok })),
  merge_target_dirs_pre_wiped: preCleaned,
  legacy_layout_cleaned: cleaned,
  doctrine_files_placed: placedDoctrine,
  non_invocable_skills_files_placed: relocated,
  non_invocable_skills: protocolar,
  hook_adapters: { opencode: nOc, codex: nCx },
}, null, 2)}\n`);
process.exit(ok ? 0 : 1);
