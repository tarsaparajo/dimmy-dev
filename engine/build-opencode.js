'use strict';

// DEPRECATED (v1.29.2+). OpenCode has no compiled-dist model: it loads plugins
// directly from .opencode/plugins/ (TS/JS) and runs `bun install` for the deps
// declared in .opencode/package.json at startup. The previous build wrote empty
// CommonJS barrels under .opencode/dist/ that OpenCode never read — they only
// existed so a now-removed validate() contract would pass.
//
// Kept as an inert shim so that any external caller or stale doc step that still
// runs `node engine/build-opencode.js` gets a clear message and a no-op, instead
// of recreating a misleading dist/. The projection driver no longer invokes it.

function build() {
  return { ok: true, deprecated: true, artefacts: [] };
}

if (require.main === module) {
  process.stdout.write(`${JSON.stringify({
    ok: true,
    deprecated: true,
    message: 'build-opencode is a no-op since v1.29.2. OpenCode loads plugins/ '
      + 'directly and bun-installs package.json deps; there is no dist/. '
      + 'Re-project with: node scripts/project-dimmy.mjs --apply',
  })}\n`);
}

module.exports = { build };
