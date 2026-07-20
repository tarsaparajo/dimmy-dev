#!/usr/bin/env node
// project-dimmy.mjs — re-baseline da projecao dimmy-dev na engine bundlada (0.8.1).
// Reusa a engine (resolve -> planAll -> applyPlan) com TODOS os fixes 0.6-0.8.1
// nativos (config.toml [prompt_defense] table, SKILL.md colon-quoting, color
// quoting, model-drop, owner-identity, skip de dirs nao-tratados), e adiciona
// post-steps que preservam o que a engine nao cobre (decisoes do operador).
//
// v1.30.0+ NAMESPACING (per-plugin private bundle `_dimmy-dev/`): toda infra
// NAO-PADRAO (que o provider NAO descobre nativamente) vai para o bundle privado
// `_dimmy-dev/` em cada provider home, em vez de solta na raiz do dotfolder.
// Razao: a engine 0.8.1 e frozen pre-1.0.0 (sem privateBundleDir/payloadBasePath),
// entao o driver materializa o namespacing manualmente. Sem isso, instalar dois
// plugins no mesmo ~/.config/opencode ou ~/.codex faz a doutrina/schemas/hooks de
// um colidir com a do outro. Classificacao SHARED vs PRIVATE (namespacing 1.0.0):
//   STANDARD/SHARED (fica na RAIZ — provider le nativamente ou e compartilhado):
//     OpenCode: agents/ commands/ skills/ plugins/ AGENTS.md CLAUDE.md
//               opencode.json package.json
//     Codex:    skills/ AGENTS.md config.toml  + hooks.json (Codex auto-varre
//               ~/.codex/hooks.json em path FIXO — NAO pode ir pro bundle, senao
//               a descoberta de hook quebra silenciosamente; ver memoria
//               codex-hooksjson-fixed-path)
//   PRIVATE (vai para `_dimmy-dev/` — provider NAO descobre, e so do dimmy-dev):
//     _core/ schemas/ templates/ migrations/ hooks/ (scripts) knowledge/
//     + Codex plugin.json (metadata lida so pela tooling dimmy/global-plugins).
//
// Post-steps:
//   A. doutrina (_core/schemas/templates/migrations) -> {dot}/_dimmy-dev/
//   B. filtro non_user_invocable — 8 skills protocolares viram _dimmy-dev/knowledge/
//      (nome LIMPO na RAIZ do bundle, como o global-plugins 2.0.0 projeta `_<slug>/knowledge/`;
//       NUNCA um `skills/` dentro do bundle — skills/ e superficie padrao da RAIZ do home)
//   C. adapters de hook + config dos providers:
//      - OpenCode: opencode.json -> raiz ; plugin TS -> plugins/ (raiz, discovery) ;
//        hooks/ (scripts) -> _dimmy-dev/hooks/ (o plugins/dimmy-dev.ts resolve o
//        hook canonico via tree-walk + candidato ../_dimmy-dev/hooks/).
//      - Codex: hooks.json -> RAIZ (path fixo do Codex), apontando para
//        $HOME/.codex/_dimmy-dev/hooks/codex_hook_adapter.py ; hooks/ (scripts) +
//        plugin.json -> _dimmy-dev/. config.toml + AGENTS.md vem da engine.
//   D. limpeza de layout legado: dirs soltos pre-v1.30.0 (_core/schemas/templates/
//      migrations/hooks na RAIZ) + pre-v1.29.2 (.opencode/plugin singular, dist, skills).
//   E. (v1.31.0+) provenance stamp — install-state.json no bundle privado de cada
//      provider (_dimmy-dev/install-state.json) com schemaVersion + generatedWith
//      (convencao global-plugins 2.0.0). schemaVersion = chave de gating de migracao;
//      generatedWith = dimmy-dev@<versao> (release que autorou o install). Lido de
//      VERSION (fallback .claude-plugin/plugin.json#version). Aditivo, idempotente.
//
// Excecao a "clean bundle-member names" do global-plugins 2.0.0: os underscores
// SEMANTICOS do dimmy-dev (_core/_graph/_strategic/_dag.md/...) NAO sao renomeados —
// ver _core/NAMESPACING_EXCEPTION_PROTOCOL.md. So o bundle _dimmy-dev/ e namespacing.
//
// Uso: node scripts/project-dimmy.mjs [--dry-run|--apply]

import { readFileSync, writeFileSync, existsSync, readdirSync, mkdirSync, copyFileSync, rmSync, renameSync, statSync, lstatSync, symlinkSync, readlinkSync } from 'node:fs';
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
// Per-plugin private bundle dir (namespacing 1.0.0): `_${slug}`. Toda infra
// nao-padrao do dimmy-dev vive aqui, dentro de cada provider home.
const BUNDLE = `_${LABEL}`; // '_dimmy-dev'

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
    if (e.isSymbolicLink()) {
      // Preserva o symlink (ex.: _core/CLAUDE.md -> AGENTS.md) em vez de
      // dereferencia-lo numa copia regular. Principio do Output Unico —
      // AGENTS.md real + CLAUDE.md symlink (_core/SUBSTRATE_FILENAME_PROTOCOL.md).
      mkdirSync(dirname(d), { recursive: true });
      try { rmSync(d, { force: true }); } catch {}
      symlinkSync(readlinkSync(s), d); n++;
    }
    else if (e.isDirectory()) { mkdirSync(d, { recursive: true }); n += copyTree(s, d, { skipPyc }); }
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

// Versao do plugin (provenance stamp v1.31.0+): VERSION e a fonte; fallback
// .claude-plugin/plugin.json#version. Usada como schemaVersion (chave de gating
// de migracao) e em generatedWith (dimmy-dev@<versao>).
function pluginVersion() {
  const vf = join(ROOT, 'VERSION');
  if (existsSync(vf)) {
    const v = readFileSync(vf, 'utf8').trim();
    if (v) return v;
  }
  try {
    const j = JSON.parse(readFileSync(join(ROOT, '.claude-plugin', 'plugin.json'), 'utf8'));
    if (j && typeof j.version === 'string') return j.version;
  } catch { /* fall through */ }
  return '0.0.0';
}

// ---- main ----
// (v1.29.2+) Sem passo de build OpenCode: o OpenCode carrega plugins TS/JS
// direto de plugins/ e roda `bun install` para deps do package.json — nao ha
// dist/ no modelo do OpenCode (o build placeholder anterior so gerava barris
// vazios que o OpenCode nem lia).

const { modules } = resolve(ROOT, { targets: ['all'] });
// dimmy-dev: Claude usa a arvore canonica direto; projetar opencode + codex + antigravity.
const targets = ['opencode', 'codex', 'antigravity'];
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
for (const dot of ['.opencode', '.codex', '.antigravity']) {
  // Componentes que a engine projeta via merge file-a-file (precisam wipe).
  // agents/commands em todos; skills so onde a engine projeta skills como ARQUIVOS
  // (.codex + .antigravity — no .opencode as skills viram commands/, ja limpo acima).
  // .codex passa a receber prompts/ (skills invocaveis viram .codex/prompts/<name>.md;
  // superficie do menu / do Codex). Incluir prompts no wipe evita prompts orfaos de
  // skills renomeadas/removidas ou que viraram non_user_invocable. .opencode/.antigravity
  // nao geram prompts.
  const mergeComps = (dot === '.opencode')
    ? ['agents', 'commands']
    : (dot === '.codex')
      ? ['agents', 'commands', 'skills', 'prompts']
      : ['agents', 'commands', 'skills'];
  for (const comp of mergeComps) {
    const dir = join(ROOT, dot, comp);
    if (existsSync(dir) || isLink(dir)) { rmSync(dir, { recursive: true, force: true }); preCleaned++; }
  }
  // v1.30.0+: wipe do bundle privado inteiro (idempotencia da projecao namespaceada).
  const bundleDir = join(ROOT, dot, BUNDLE);
  if (existsSync(bundleDir) || isLink(bundleDir)) { rmSync(bundleDir, { recursive: true, force: true }); preCleaned++; }
  // v1.30.0+: limpeza do layout LEGADO solto na raiz (doutrina + hooks scripts que
  // pre-v1.30.0 ficavam em {dot}/_core, {dot}/schemas, etc.). Em .codex/, hooks.json
  // NAO entra aqui — ele permanece na raiz (path fixo do Codex).
  for (const stale of ['_core', 'schemas', 'templates', 'migrations', 'hooks']) {
    const dir = join(ROOT, dot, stale);
    if (existsSync(dir) || isLink(dir)) { rmSync(dir, { recursive: true, force: true }); preCleaned++; }
  }
}

// Passo engine: aplicar planos (fixes 0.6-0.8.1 nativos).
const results = [];
for (const plan of plans) {
  results.push({ target: plan.adapter.target, ...executor.applyPlan(plan, { repoRoot: ROOT, generators }) });
}

// Post-step D (limpeza): remover layout legado e dirs que a engine projeta na
// RAIZ mas que sob namespacing v1.30.0+ devem viver no bundle privado.
//   - pre v1.29.2: .opencode/plugin (singular -> plugins/), .opencode/dist, .opencode/skills.
//   - v1.30.0+: a engine projeta os modulos core-doctrine/schemas/templates/
//     migrations/hooks-canonical (paths) para a RAIZ de .opencode/ + .codex/. Sob
//     namespacing esses sao PRIVATE -> removemos da raiz; o Post-step A/C re-coloca
//     no bundle (_dimmy-dev/). A applicability (provider PRECISA da doutrina) fica
//     no manifesto (targets); a PLACEMENT (onde, no home) e responsabilidade aqui.
//     Idempotente. (.codex/hooks.json NAO entra — fica na raiz, path fixo do Codex.)
let cleaned = 0;
const ENGINE_ROOT_PRIVATE = ['_core', 'schemas', 'templates', 'migrations', 'hooks'];
const staleTargets = [
  join(ROOT, '.opencode', 'plugin'),
  join(ROOT, '.opencode', 'dist'),
  join(ROOT, '.opencode', 'skills'),
  // v1.30.0+: plugin.json do Codex agora vive no bundle (metadata nao lida pelo
  // Codex). Remover a copia stale na raiz de projecoes pre-v1.30.0.
  join(ROOT, '.codex', 'plugin.json'),
];
for (const dot of ['.opencode', '.codex', '.antigravity']) {
  for (const comp of ENGINE_ROOT_PRIVATE) staleTargets.push(join(ROOT, dot, comp));
}
for (const stale of staleTargets) {
  if (existsSync(stale) || isLink(stale)) { rmSync(stale, { recursive: true, force: true }); cleaned++; }
}

// Post-step A: doutrina -> BUNDLE PRIVADO `_dimmy-dev/` (v1.30.0+). Os agentes
// leem _core/ + schemas/ em runtime relativo ao plugin_root (= local de instalacao,
// que inclui o bundle), entao um segmento de path a mais nao quebra nada. Nenhum
// provider descobre _core/schemas/templates/migrations nativamente -> PRIVATE.
const DOCTRINE = ['_core', 'schemas', 'templates', 'migrations'];
let placedDoctrine = 0;
for (const dot of ['.opencode', '.codex', '.antigravity']) {
  for (const d of DOCTRINE) {
    placedDoctrine += copyTree(join(ROOT, d), join(ROOT, dot, BUNDLE, d));
  }
}

// Post-step B: skills non_user_invocable sao DOUTRINA (lidas por agentes), nunca
// comandos. Vao para `_dimmy-dev/knowledge/` (nome LIMPO, na RAIZ do bundle, sibling
// de _core/schemas/templates/migrations/hooks) em ambos os providers — exatamente
// como o global-plugins 2.0.0 projeta sua doutrina em `_<slug>/knowledge/`. NUNCA um
// `skills/` dentro do bundle: `skills/` e superficie PADRAO (reserved) que o provider
// descobre na RAIZ do home — coloca-la no bundle e anti-padrao. A doutrina knowledge/
// e referencia consultavel, infra privada; nenhum agente a referencia por esse path
// (agentes leem `skills/<nome>/SKILL.md`, lido pelo Claude whole-repo direto de skills/).
const protocolar = nonInvocableSkills();
let relocated = 0;
for (const dot of ['.opencode', '.codex', '.antigravity']) {
  const knowledge = join(ROOT, dot, BUNDLE, 'knowledge');
  for (const name of protocolar) {
    const from = join(ROOT, 'skills', name);
    if (existsSync(from) && statSync(from).isDirectory()) {
      relocated += copyTree(from, join(knowledge, name));
    }
  }
}
// Codex + Antigravity: a engine projeta TODAS as skills (incl. as non_user_invocable)
// para {dot}/skills/<name> na raiz. Remover as protocolares da raiz — elas vivem so no
// bundle agora. (No OpenCode a engine nao projeta skills/ p/ raiz — viram commands/.)
// No Antigravity nao ha owner-prefix (namespacing nativo por bundle), entao so o nome
// canonico existe na raiz; no Codex o candidato prefixado tambem e checado.
for (const [dot, prefixed] of [['.codex', true], ['.antigravity', false]]) {
  const skillsRoot = join(ROOT, dot, 'skills');
  if (!existsSync(skillsRoot)) { continue; }
  for (const name of protocolar) {
    const cands = prefixed ? [name, `${LABEL}-${name}`] : [name];
    for (const cand of cands) {
      const stale = join(skillsRoot, cand);
      if (existsSync(stale)) { rmSync(stale, { recursive: true, force: true }); }
    }
  }
  // Limpar um _knowledge/ legado solto na RAIZ do skills (pre-v1.30.0) — local
  // DIFERENTE do bundle. O bundle inteiro (incl. um skills/_knowledge/ legado de projecoes
  // pre-v1.31.0) ja e destruido pelo wipe pre-apply de `_dimmy-dev/` acima.
  const staleKnowledge = join(skillsRoot, '_knowledge');
  if (existsSync(staleKnowledge)) { rmSync(staleKnowledge, { recursive: true, force: true }); }
}

// Post-step C: config + adapters de hook dos providers (a engine nao os gera).
// OpenCode: opencode.json -> RAIZ (provider config) ; plugin TS -> plugins/ (RAIZ,
// dir de discovery do OpenCode) ; hooks/ (scripts) -> BUNDLE _dimmy-dev/hooks/
// (o plugins/dimmy-dev.ts resolve o hook via ../_dimmy-dev/hooks/).
mkdirSync(join(ROOT, '.opencode', 'plugins'), { recursive: true });
copyFileSync(join(ROOT, 'providers', 'opencode', 'opencode.json'), join(ROOT, '.opencode', 'opencode.json'));
let nOc = 1 + copyTree(join(ROOT, 'providers', 'opencode', 'plugin'), join(ROOT, '.opencode', 'plugins'));
// OpenCode hooks scripts (brain_reverse_link_hook.py + get_timestamp.py) -> bundle.
nOc += copyTree(join(ROOT, 'hooks'), join(ROOT, '.opencode', BUNDLE, 'hooks'));
// Codex: hooks.json -> RAIZ (path FIXO que o Codex auto-varre — NAO pode ir pro
// bundle, ou a descoberta de hook quebra silenciosamente). Ele aponta para
// $HOME/.codex/_dimmy-dev/hooks/codex_hook_adapter.py. Os scripts de hook
// (adapter + brain hook + get_timestamp) e o plugin.json -> bundle privado.
copyFileSync(join(ROOT, 'providers', 'codex', 'hooks.json'), join(ROOT, '.codex', 'hooks.json'));
let nCx = 1;
nCx += copyTree(join(ROOT, 'providers', 'codex', 'hooks'), join(ROOT, '.codex', BUNDLE, 'hooks'));
// Co-instalar o hook canonico + get_timestamp junto do adapter no bundle (sibling).
nCx += copyTree(join(ROOT, 'hooks'), join(ROOT, '.codex', BUNDLE, 'hooks'));
if (existsSync(join(ROOT, 'providers', 'codex', 'plugin.json'))) {
  mkdirSync(join(ROOT, '.codex', BUNDLE), { recursive: true });
  copyFileSync(join(ROOT, 'providers', 'codex', 'plugin.json'), join(ROOT, '.codex', BUNDLE, 'plugin.json'));
  nCx += 1;
}
// Antigravity (v1.36.0+): DIFERENTE do Codex, o hooks.json vive DENTRO do bundle da
// AGY CLI — a RAIZ do dotfolder .antigravity/ E a raiz do bundle instalado em
// ~/.gemini/antigravity-cli/plugins/dimmy-dev/. Entao hooks.json -> .antigravity/hooks.json
// (raiz do bundle); seu command aponta para
// $HOME/.gemini/antigravity-cli/plugins/dimmy-dev/_dimmy-dev/hooks/antigravity_hook_adapter.py.
// Os scripts de hook (adapter + hook canonico + get_timestamp) -> _dimmy-dev/hooks/
// (infra privada dentro do bundle). O plugin.json e gerado pela engine (opScaffold),
// nao ha config extra a copiar. Best-effort: se a AGY CLI nao disparar command-hooks
// em bundle, degrada para latencia de freshness (heartbeat/staleness), nunca correcao.
let nAg = 0;
if (existsSync(join(ROOT, 'providers', 'antigravity', 'hooks.json'))) {
  copyFileSync(join(ROOT, 'providers', 'antigravity', 'hooks.json'), join(ROOT, '.antigravity', 'hooks.json'));
  nAg += 1;
}
nAg += copyTree(join(ROOT, 'providers', 'antigravity', 'hooks'), join(ROOT, '.antigravity', BUNDLE, 'hooks'));
// Co-instalar o hook canonico + get_timestamp junto do adapter no bundle (sibling).
nAg += copyTree(join(ROOT, 'hooks'), join(ROOT, '.antigravity', BUNDLE, 'hooks'));

// Post-step E (v1.31.0+): provenance stamp — install-state.json no bundle privado
// de cada provider (convencao global-plugins 2.0.0). schemaVersion = versao deste
// install (chave de gating de migracao); generatedWith = release que autorou o
// install. Aditivo, idempotente (re-emite byte-identico). NAO toca os underscores
// semanticos (ver _core/NAMESPACING_EXCEPTION_PROTOCOL.md).
const VERSION = pluginVersion();
let stamps = 0;
const stampTargets = [['.opencode', 'opencode'], ['.codex', 'codex'], ['.antigravity', 'antigravity']];
for (const [dot, provider] of stampTargets) {
  const bundleDir = join(ROOT, dot, BUNDLE);
  mkdirSync(bundleDir, { recursive: true });
  const stamp = {
    plugin: LABEL,
    schemaVersion: VERSION,
    generatedWith: `${LABEL}@${VERSION}`,
    provider,
  };
  writeFileSync(join(bundleDir, 'install-state.json'), `${JSON.stringify(stamp, null, 2)}\n`);
  stamps++;
}

const ok = results.every((r) => r.ok);
process.stdout.write(`${JSON.stringify({
  mode: 'apply', ok, label: LABEL, bundle: BUNDLE, version: VERSION,
  engine_applied: results.map(r => ({ target: r.target, ops: (r.results || []).length, ok: r.ok })),
  merge_target_dirs_pre_wiped: preCleaned,
  legacy_layout_cleaned: cleaned,
  doctrine_files_placed_in_bundle: placedDoctrine,
  non_invocable_skills_files_placed_in_bundle: relocated,
  non_invocable_skills: protocolar,
  hook_adapters: { opencode: nOc, codex: nCx, antigravity: nAg },
  provenance_stamps_written: stamps,
}, null, 2)}\n`);
process.exit(ok ? 0 : 1);
