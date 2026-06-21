#!/usr/bin/env node
// render-hero.mjs — motor de render do hero do README.
//
// Fonte da verdade: assets/hero.svg (texto, version-bumpavel, diffavel).
// Saida: assets/hero.png (referenciado pelo README.md).
//
// O que faz, em ordem:
//   1. Le a versao canonica de .claude-plugin/plugin.json e sincroniza a chip
//      "vX.Y.Z" dentro do hero.svg — assim um bump de versao reflete no hero
//      sem edicao manual. (--check apenas reporta drift, nao escreve.)
//   2. Converte hero.svg -> hero.png usando o primeiro conversor disponivel no
//      ambiente (sem dependencia npm obrigatoria): rsvg-convert, resvg, inkscape,
//      magick/convert, ou sharp via `npx --no-install`. Se nenhum existir, falha
//      com instrucoes claras (o SVG continua valido e versionado de qualquer forma).
//
// Uso:
//   node scripts/render-hero.mjs            # sincroniza versao + gera PNG
//   node scripts/render-hero.mjs --check    # so reporta drift de versao (read-only, exit!=0 se drift)
//   node scripts/render-hero.mjs --svg-only # so sincroniza a versao no SVG, nao gera PNG

import { readFileSync, writeFileSync, existsSync } from 'node:fs';
import { spawnSync } from 'node:child_process';
import { join, dirname, resolve } from 'node:path';
import { fileURLToPath } from 'node:url';

const ROOT = resolve(dirname(fileURLToPath(import.meta.url)), '..');
const SVG = join(ROOT, 'assets', 'hero.svg');
const PNG = join(ROOT, 'assets', 'hero.png');
const MANIFEST = join(ROOT, '.claude-plugin', 'plugin.json');
const WIDTH = 1280;
// HEIGHT e DERIVADO do aspect ratio do viewBox do SVG (calculado abaixo, apos
// ler o SVG) — NUNCA hardcoded. Forcar uma altura fixa que nao bate com a razao
// do viewBox ACHATA/distorce o hero (ex.: 1280x360 sobre um SVG 2400x1350 16:9).

const args = new Set(process.argv.slice(2));
const CHECK = args.has('--check');
const SVG_ONLY = args.has('--svg-only');

function fail(msg) { console.error(`render-hero: ${msg}`); process.exit(1); }
function log(msg) { console.log(`render-hero: ${msg}`); }

if (!existsSync(SVG)) fail(`fonte ausente: ${SVG}`);
if (!existsSync(MANIFEST)) fail(`manifesto ausente: ${MANIFEST}`);

// 1. sincroniza a versao da chip no SVG com plugin.json
const version = JSON.parse(readFileSync(MANIFEST, 'utf8')).version;
if (!version) fail('plugin.json sem campo "version"');

let svg = readFileSync(SVG, 'utf8');

// Deriva a altura do aspect ratio do viewBox para nao achatar o hero. Usa o
// viewBox (ou width/height do <svg>) como fonte da proporcao; HEIGHT = WIDTH / ratio.
const vb = (svg.match(/viewBox="0 0 (\d+(?:\.\d+)?) (\d+(?:\.\d+)?)"/)
  || svg.match(/width="(\d+(?:\.\d+)?)"\s+height="(\d+(?:\.\d+)?)"/));
const ratio = vb ? Number(vb[1]) / Number(vb[2]) : (1280 / 360);
const HEIGHT = Math.round(WIDTH / ratio);

// A chip e ">vX.Y.Z<" com um sufixo OPCIONAL " · ..." antes do "<" (ex.:
// ">v1.30.1 · Jun 2026<"). Capturamos a versao (g1) e o sufixo (g2) para
// preservar o sufixo na substituicao — so o numero da versao muda.
const chipRe = />v(\d+\.\d+\.\d+)(\s·[^<]*)?</;
const m = svg.match(chipRe);
const current = m ? m[1] : undefined;
const suffix = m && m[2] ? m[2] : '';

if (current !== version) {
  if (CHECK) fail(`drift de versao no hero: SVG tem v${current ?? '?'}, plugin.json tem v${version}. Rode: node scripts/render-hero.mjs`);
  if (!m) fail('chip de versao nao encontrada no hero.svg (esperado ">vX.Y.Z<")');
  svg = svg.replace(chipRe, `>v${version}${suffix}<`);
  writeFileSync(SVG, svg);
  log(`versao sincronizada no hero.svg: v${current ?? '?'} -> v${version}`);
} else {
  log(`versao ja em dia: v${version}`);
}

if (CHECK) { log('check ok — sem drift de versao'); process.exit(0); }
if (SVG_ONLY) { log('--svg-only: PNG nao gerado'); process.exit(0); }

// 2. converte SVG -> PNG com o primeiro conversor disponivel
function has(bin) { return spawnSync(bin, ['--version'], { stdio: 'ignore' }).status === 0; }
function run(bin, argv) {
  const r = spawnSync(bin, argv, { stdio: ['ignore', 'inherit', 'inherit'] });
  return r.status === 0;
}

const converters = [
  { bin: 'rsvg-convert', argv: ['-w', String(WIDTH), '-h', String(HEIGHT), '-o', PNG, SVG] },
  { bin: 'resvg', argv: ['-w', String(WIDTH), SVG, PNG] },
  { bin: 'inkscape', argv: [SVG, '--export-type=png', `--export-filename=${PNG}`, `--export-width=${WIDTH}`] },
  { bin: 'magick', argv: ['-background', 'none', '-density', '144', SVG, '-resize', `${WIDTH}x${HEIGHT}`, PNG] },
  { bin: 'convert', argv: ['-background', 'none', '-density', '144', SVG, '-resize', `${WIDTH}x${HEIGHT}`, PNG] },
];

for (const c of converters) {
  if (has(c.bin)) {
    log(`convertendo com ${c.bin}...`);
    if (run(c.bin, c.argv)) { log(`PNG gerado: ${PNG}`); process.exit(0); }
    fail(`${c.bin} falhou na conversao`);
  }
}

// fallback: sharp via npx, sem instalar nada permanentemente
const sharpProbe = spawnSync('npx', ['--no-install', 'sharp', '--version'], { stdio: 'ignore' });
if (sharpProbe.status === 0) {
  log('convertendo com sharp (npx)...');
  const code = `import sharp from 'sharp';await sharp('${SVG}').resize(${WIDTH},${HEIGHT}).png().toFile('${PNG}');`;
  if (run('npx', ['--no-install', 'node', '-e', code])) { log(`PNG gerado: ${PNG}`); process.exit(0); }
}

// fallback: cairosvg (Python)
for (const py of ['python3', 'python']) {
  if (spawnSync(py, ['-c', 'import cairosvg'], { stdio: 'ignore' }).status === 0) {
    log(`convertendo com cairosvg (${py})...`);
    const code = `import cairosvg;cairosvg.svg2png(url=r'${SVG}',write_to=r'${PNG}',output_width=${WIDTH},output_height=${HEIGHT})`;
    if (run(py, ['-c', code])) { log(`PNG gerado: ${PNG}`); process.exit(0); }
  }
}

fail(
  'nenhum conversor SVG->PNG encontrado. Instale UM destes e rode de novo:\n' +
  '  - rsvg-convert   (brew install librsvg / apt install librsvg2-bin)\n' +
  '  - resvg          (cargo install resvg)\n' +
  '  - inkscape       (brew install inkscape)\n' +
  '  - imagemagick    (brew install imagemagick — fornece magick/convert)\n' +
  '  - sharp          (npm i -g sharp)\n' +
  '  - cairosvg       (pip install cairosvg)\n' +
  'O hero.svg permanece valido e versionado — o README pode apontar para o SVG enquanto isso.'
);
