# assets/

Imagens usadas pelo `README.md` da raiz.

- **`hero.svg`** — fonte da verdade do banner (texto, version-bumpável, diffável).
  O README aponta para ele por padrão.
- **`hero.png`** — versão rasterizada, gerada a partir do `hero.svg` por
  `scripts/render-hero.mjs` (não editar à mão).

## Regenerar o hero

```bash
node scripts/render-hero.mjs           # sincroniza a versão no SVG + gera o PNG
node scripts/render-hero.mjs --check   # só reporta drift de versão (read-only)
node scripts/render-hero.mjs --svg-only # só sincroniza a versão no SVG
```

A versão exibida no hero é lida de `.claude-plugin/plugin.json` — um bump de
versão é refletido no hero ao rodar o script. A conversão SVG→PNG usa o primeiro
conversor disponível no ambiente (`rsvg-convert`, `resvg`, `inkscape`,
`magick`/`convert` ou `sharp`); sem nenhum instalado, o script avisa como obter
um e o `hero.svg` segue válido (o README pode apontar para o SVG).
