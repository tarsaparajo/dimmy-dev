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

## Conversão SVG → PNG

### Dimensões (preservar o aspect ratio — não achatar)

A altura do PNG é **derivada do `viewBox`** do SVG, nunca hardcoded: `HEIGHT =
WIDTH / ratio`, com `WIDTH = 1280` e `ratio = 2400/1350 = 1.778`, resultando em
**1280×720**. Forçar uma altura fixa que não bate com a razão do `viewBox` (ex.:
`1280×360` sobre um SVG 16:9) **achata/distorce** o hero. Se o `viewBox` do
`hero.svg` mudar, a altura recalcula sozinha.

### Cadeia de conversores (fallback automático)

O script não embute conversor — procura o **primeiro disponível** no ambiente,
nesta ordem, e usa-o:

| Ordem | Conversor | Instalação |
|-------|-----------|------------|
| 1 | `rsvg-convert` (librsvg) | `brew install librsvg` · `apt install librsvg2-bin` |
| 2 | `resvg` | `cargo install resvg` |
| 3 | `inkscape` | `brew install inkscape` |
| 4 | `magick` (ImageMagick) | `brew install imagemagick` |
| 5 | `convert` (ImageMagick legado) | idem |
| 6 | `sharp` (via `npx --no-install`) | só se já estiver no cache npm |
| 7 | `cairosvg` (Python) | ver nota abaixo |

Se **nenhum** existir, o script falha com instruções de instalação e o `hero.svg`
segue válido e versionado (o README pode apontar para o SVG enquanto isso).

### cairosvg (conversor #7) — nota de ambiente

`cairosvg` é um módulo Python. Em sistemas com Python gerenciado pelo Homebrew
(macOS) o `pip install` global é bloqueado por [PEP 668](https://peps.python.org/pep-0668/)
(`externally-managed-environment`), e `--user` não basta. Use um **virtualenv**
isolado — sem tocar no Python do sistema:

```bash
python3 -m venv /tmp/cairosvg-venv
/tmp/cairosvg-venv/bin/pip install cairosvg
# gerar respeitando o aspect ratio (1280×720):
/tmp/cairosvg-venv/bin/python -c "import cairosvg; cairosvg.svg2png(\
url='assets/hero.svg', write_to='assets/hero.png', output_width=1280, output_height=720)"
```

Para o script detectar o `cairosvg` do venv automaticamente, ative-o
(`source /tmp/cairosvg-venv/bin/activate`) antes de rodar `node scripts/render-hero.mjs`,
ou instale `cairosvg` num Python que esteja no `PATH` como `python3`/`python`.

> Referência fiel para SVG: `rsvg-convert` e `cairosvg` produzem rasterização de
> alta qualidade (Cairo). O `hero.png` canônico atual (~135 KB, 1280×720) foi
> gerado por `cairosvg`.
