# assets/

Imagens usadas pelo `README.md` da raiz.

- **`hero.svg`** — fonte da verdade do banner (texto, version-bumpável, diffável).
  `viewBox` `0 0 2400 1350` (proporção **16:9**). É o que se edita à mão.
- **`hero.png`** — versão rasterizada **1280×720** (16:9), gerada a partir do
  `hero.svg` por `scripts/render-hero.mjs` (**não editar à mão**). É o que o
  `README.md` da raiz referencia.

## Regenerar o hero

```bash
node scripts/render-hero.mjs            # sincroniza a versão no SVG + gera o PNG
node scripts/render-hero.mjs --check    # só reporta drift de versão (read-only, exit≠0 se drift)
node scripts/render-hero.mjs --svg-only # só sincroniza a versão no SVG, não gera PNG
```

A versão exibida na chip do hero (`>vX.Y.Z · Mês Ano<`) é lida de
`.claude-plugin/plugin.json` — um bump de versão é refletido no hero ao rodar o
script. O sufixo opcional `· Mês Ano` é **preservado** na sincronização.

## Conversão SVG → PNG (padrão **sem dependências**)

A conversão segue o padrão sem-dependências do `global-plugins`: **não baixa
nada** e **nunca falha duro**. O `hero.svg` é a fonte da verdade; o `hero.png` é
best-effort. O motor de render é apenas o conversor — o **design do SVG não muda**.

### Dimensões (preservar o aspect ratio — não achatar)

A altura do PNG é **derivada do `viewBox`** do SVG, nunca hardcoded: `HEIGHT =
WIDTH / ratio`, com `WIDTH = 1280` e `ratio = 2400/1350 = 1.778`, resultando em
**1280×720**. Forçar uma altura fixa que não bate com a razão do `viewBox` (ex.:
`1280×360` sobre um SVG 16:9) **achata/distorce** o hero. Se o `viewBox` do
`hero.svg` mudar, a altura recalcula sozinha.

### Cadeia de rasterização (fallback escalonado, zero-instalação)

O script tenta, **em ordem**, o primeiro que funcionar — sem instalar nada:

| Ordem | Rasterizador | Como é usado | Instalação |
|-------|--------------|--------------|------------|
| 1 | `sharp` | `require('sharp')` guardado em `try/catch` | opcional (`npm i -D sharp`); só se já presente |
| 2 | `@resvg/resvg-js` | `require('@resvg/resvg-js')` guardado em `try/catch` | opcional; só se já presente |
| 3 | **browser headless** (Chrome / Chromium / Edge) | `--headless=new --screenshot` sobre um HTML temporário que embute o SVG como `<img>` | **nenhuma** — usa o browser que já existe na máquina |
| 4 | passo manual | imprime instrução e **sai com sucesso** (`exit 0`) | — |

Os dois `require` (`sharp`, `@resvg/resvg-js`) são **guardados** — o projeto
**não declara dependência dura** de nenhum deles. O caminho do browser usa só o
que já está instalado (Chrome/Chromium/Edge são quase sempre presentes em máquina
de dev). Se nada existir, o script imprime o passo manual e **sai com sucesso** —
o `hero.svg` permanece válido e versionado (o README pode apontar para o SVG
enquanto isso). **Não há mais** dependência de `librsvg`/`cairosvg`/`inkscape`/
`imagemagick`/Python.

### Produção manual do PNG (passo 4)

Se nenhum rasterizador for encontrado, abra o `assets/hero.svg` num browser ou
editor vetorial e exporte `assets/hero.png` em **1280×720** — ou instale um
rasterizador opcional e rode de novo:

```bash
npm i -D sharp && node scripts/render-hero.mjs
```

> O `hero.png` canônico (1280×720) é gerado pelo primeiro rasterizador disponível
> na cadeia acima; em macOS com Google Chrome instalado, o caminho do **browser
> headless** já resolve sem nenhuma instalação adicional.
