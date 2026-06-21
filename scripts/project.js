'use strict';
// Driver: projeta o dimmy-dev-multiprovider para opencode + codex usando o engine
// global-plugins v0.5.x. Reusa buildProjectionPlan + applyPlan (frontmatter.adapt
// automatico por target). Saida no proprio pluginRoot (.opencode/ e .codex/).

const path = require('path');
const ENG = '/Users/parajo/.claude/plugins/cache/global-plugins/global-plugins/0.5.0/engine';
const { buildProjectionPlan, generators } = require(path.join(ENG, 'builder'));
const { applyPlan } = require(path.join(ENG, 'executor'));
const buildOpencode = require(path.join(ENG, 'build-opencode'));

const PLUGIN = '/Users/parajo/Downloads/dimmy-dev-multiprovider';

function main() {
  // Build OpenCode dist FIRST — planForTarget('opencode') eagerly validates that
  // .opencode/dist/ exists before returning the plan. The build writes empty
  // requireable barrels; the real TS plugin lives in providers/opencode/plugin/.
  console.log('--- build-opencode (pre-plan) ---');
  const b0 = buildOpencode.build(PLUGIN);
  console.log('dist built: ' + JSON.stringify(b0.artefacts));

  const request = {
    targets: ['opencode', 'codex'],
    projectRoot: PLUGIN,
    homeDir: PLUGIN,
  };
  let built;
  try {
    built = buildProjectionPlan(PLUGIN, request);
  } catch (e) {
    console.log('PLAN_ERROR: ' + e.message);
    process.exit(2);
  }
  console.log('targets resolved: ' + JSON.stringify(built.targets));
  console.log('modules resolved: ' + built.modules.map(m => m.id).join(', '));

  for (const plan of built.plans) {
    const tgt = plan.adapter ? plan.adapter.target : '?';
    const opCount = (plan.operations || []).length;
    console.log(`\n--- applying plan: ${tgt} (${opCount} ops) ---`);
    const res = applyPlan(plan, { repoRoot: PLUGIN, generators });
    if (!res.ok) {
      console.log(`APPLY_ERROR [${tgt}]: ${res.error}`);
      process.exit(3);
    }
    console.log(`applied ${res.results.length} ops for ${tgt}`);
  }

  // Place each provider adapter into the CORRECT dotfolder (foreign-path:
  // providers/opencode/* -> .opencode/ ; providers/codex/* -> .codex/).
  // provider-adapters module has targets:[] so it is NOT copied generically.
  const fs = require('fs');
  const path = require('path');
  function copyTree(src, dst) {
    if (!fs.existsSync(src)) return 0;
    let n = 0;
    for (const e of fs.readdirSync(src, { withFileTypes: true })) {
      const s = path.join(src, e.name), d = path.join(dst, e.name);
      if (e.isDirectory()) { fs.mkdirSync(d, { recursive: true }); n += copyTree(s, d); }
      else { fs.mkdirSync(path.dirname(d), { recursive: true }); fs.copyFileSync(s, d); n++; }
    }
    return n;
  }
  console.log('\n--- placing provider adapters (foreign-path correct) ---');
  const nOc = copyTree(path.join(PLUGIN, 'providers', 'opencode'), path.join(PLUGIN, '.opencode'));
  const nCx = copyTree(path.join(PLUGIN, 'providers', 'codex'), path.join(PLUGIN, '.codex'));
  console.log(`opencode adapter files -> .opencode/: ${nOc}`);
  console.log(`codex adapter files -> .codex/: ${nCx}`);

  // Post-process: quotar 'color: #RRGGBB' nos agentes OpenCode. O engine emite o
  // hex SEM aspas, o que o YAML interpreta como comentario (color vira null).
  // Quotar preserva a cor real. (Idempotente.)
  console.log('\n--- quoting OpenCode hex colors ---');
  let quoted = 0;
  function quoteColors(dir) {
    if (!fs.existsSync(dir)) return;
    for (const e of fs.readdirSync(dir, { withFileTypes: true })) {
      const p = path.join(dir, e.name);
      if (e.isDirectory()) quoteColors(p);
      else if (e.name.endsWith('.md')) {
        const t = fs.readFileSync(p, 'utf8');
        const n = t.replace(/^(color:)\s+(#[0-9a-fA-F]{6})\s*$/m, '$1 "$2"');
        if (n !== t) { fs.writeFileSync(p, n); quoted++; }
      }
    }
  }
  quoteColors(path.join(PLUGIN, '.opencode', 'agents'));
  console.log(`colors quoted: ${quoted}`);

  // Build OpenCode payload (.opencode/dist/)
  console.log('\n--- build-opencode ---');
  const b = buildOpencode.build(PLUGIN);
  console.log('build ok: ' + JSON.stringify(b.artefacts));
}

main();
