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
//   2. Converte hero.svg -> hero.png pelo padrao SEM-DEPENDENCIAS do global-plugins:
//      um fallback escalonado que NAO baixa nada e NUNCA falha duro — tenta, em
//      ordem, o primeiro que funcionar:
//        a. `sharp`            (require guardado em try/catch — so se ja instalado)
//        b. `@resvg/resvg-js`  (require guardado em try/catch — so se ja instalado)
//        c. browser headless ja presente na maquina (Chrome / Chromium / Edge) via
//           `--headless=new --screenshot` sobre um HTML temporario que embute o SVG
//        d. senao, imprime o passo manual e sai com sucesso (exit 0) — o hero.svg
//           segue valido e versionado; o PNG e best-effort.
//      Nenhum `require` e dependencia dura (ambos guardados); o caminho do browser
//      usa apenas o que ja existe. Sem librsvg/cairosvg/inkscape/imagemagick.
//
// Uso:
//   node scripts/render-hero.mjs            # sincroniza versao + gera PNG
//   node scripts/render-hero.mjs --check    # so reporta drift de versao (read-only, exit!=0 se drift)
//   node scripts/render-hero.mjs --svg-only # so sincroniza a versao no SVG, nao gera PNG

import { readFileSync, writeFileSync, existsSync, mkdtempSync } from 'node:fs';
import { execFileSync } from 'node:child_process';
import { createRequire } from 'node:module';
import { tmpdir } from 'node:os';
import { join, dirname, resolve } from 'node:path';
import { fileURLToPath } from 'node:url';

const require = createRequire(import.meta.url);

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

// 2. converte SVG -> PNG pelo padrao SEM-DEPENDENCIAS (global-plugins):
//    sharp -> @resvg/resvg-js -> browser headless -> passo manual. Best-effort,
//    nunca falha duro. O hero ja foi sincronizado no disco; o PNG e a saida final.
const svgBuf = readFileSync(SVG);

// a. sharp (require guardado — dependencia NAO declarada)
try {
  const sharp = require('sharp');
  await sharp(svgBuf).resize(WIDTH, HEIGHT).png().toFile(PNG);
  log(`PNG gerado: ${PNG} (sharp)`);
  process.exit(0);
} catch { /* sharp ausente — proximo */ }

// b. @resvg/resvg-js (require guardado — dependencia NAO declarada)
try {
  const { Resvg } = require('@resvg/resvg-js');
  const png = new Resvg(svgBuf.toString('utf8'), { fitTo: { mode: 'width', value: WIDTH } }).render().asPng();
  writeFileSync(PNG, png);
  log(`PNG gerado: ${PNG} (@resvg/resvg-js)`);
  process.exit(0);
} catch { /* resvg-js ausente — proximo */ }

// c. browser headless ja presente na maquina (Chrome / Chromium / Edge).
//    Embute o SVG como <img> num HTML temporario e tira um screenshot do
//    viewport ${WIDTH}x${HEIGHT} — fundo transparente, sem GPU, escala 1:1.
try {
  const tmp = mkdtempSync(join(tmpdir(), 'dimmy-hero-'));
  const htmlPath = join(tmp, 'p.html');
  writeFileSync(join(tmp, 'hero.svg'), svgBuf);
  writeFileSync(
    htmlPath,
    `<!doctype html><meta charset="utf-8"><style>html,body{margin:0;padding:0;background:transparent}` +
    `img{display:block;width:${WIDTH}px;height:${HEIGHT}px}</style><img src="hero.svg">`
  );
  const candidates = [
    '/Applications/Google Chrome.app/Contents/MacOS/Google Chrome',
    '/Applications/Chromium.app/Contents/MacOS/Chromium',
    '/Applications/Microsoft Edge.app/Contents/MacOS/Microsoft Edge',
    'google-chrome', 'chromium', 'chromium-browser', 'msedge',
  ];
  for (const bin of candidates) {
    try {
      execFileSync(bin, [
        '--headless=new', '--disable-gpu', '--hide-scrollbars',
        '--force-device-scale-factor=1', '--default-background-color=00000000',
        `--window-size=${WIDTH},${HEIGHT}`, `--screenshot=${PNG}`, `file://${htmlPath}`,
      ], { stdio: 'ignore' });
      if (existsSync(PNG)) { log(`PNG gerado: ${PNG} (chrome headless: ${bin})`); process.exit(0); }
    } catch { /* tenta o proximo browser */ }
  }
} catch { /* nenhum browser disponivel */ }

// d. nenhum rasterizador disponivel — imprime o passo manual e SAI COM SUCESSO.
//    O hero.svg ja esta valido e versionado; o PNG e best-effort.
log(`hero.svg pronto e versionado; nenhum rasterizador encontrado (sharp / @resvg/resvg-js / Chrome headless).`);
log(
  `Para produzir o ${PNG}: instale UM rasterizador opcional (npm i -D sharp) e rode de novo, ` +
  `ou abra o hero.svg num browser/editor vetorial e exporte hero.png em ${WIDTH}x${HEIGHT}.`
);
process.exit(0);
