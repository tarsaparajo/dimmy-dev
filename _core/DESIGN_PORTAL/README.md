# DESIGN_PORTAL — Portal Canonico de Brand & Front-end Design (v1.41.0+; suites v1.147.0+)

**Tipo:** Indice canonico da pasta `_core/DESIGN_PORTAL/`.
> **(v1.150.0+) O portal e das TRES suites, e nao pertence a nenhuma.** Ele e **repertorio**, nao capacidade: as familias de arquetipos e os cinco documentos de `core/` sao consultados por quem precisa. A regra de pertencimento de uma CAPACIDADE vive em `_core/DESIGN_SUITE_PROTOCOL.md` — *pelo objeto que ela governa, nunca pela fase em que roda*.

**Consumidores primarios:** `brand-designer`, **`brand-art-director` (v1.147.0+)**, `art-director`, `wireframe-extractor`, `product-defense-writer`, `brand-asset-producer` (agentes das suites de Design), via as skills de metodo (`brand-method`, **`brand-direction-method`**, **`brand-composition-method`**, **`image-direction-method`**, `art-direction-method`, `wireframe-method`, `product-defense-method`, `image-prompt-craft`).
**Consumidores secundarios:** `lens-06-ui-macro`, `lens-07-components`, `lens-05-experience`, `lens-24-positioning` (quando substratos de design canonizados existem), `impl-frontend` (via protocolos tecnicos de implementacao), `impl-executor` + `/storybook` (story co-produzida e backfill do catalogo — v1.49.0+), `portal-reviewer` (auditoria opcional).

---

## Filosofia

Um brand incrivel e um front-end com personalidade forte nao nascem de uma geracao unica — nascem de uma **sistematica em camadas**: primeiro o conceito, depois a bifurcacao de direcao, depois o refinamento progressivo atraves de lentes, e so no fim a concretizacao nomeada (cores com hex, fontes com nome, easings com curva). Este portal e o **repertorio** dessa sistematica: catalogos narrativos de arquetipos que servem de LENTE para projetar a identidade unica de cada projeto — nunca de estencil para carimbar resultados parecidos.

Dois principios regem tudo aqui:

1. **Conceito precede selecao.** A definicao conceitual (o carater tipografico, o mundo de cor, o temperamento de motion) vem ANTES da selecao concreta (a fonte nomeada, o hex, a curva de easing). A selecao e uma BUSCA que supre o conceito ja aprovado — nunca o inverso. Isso protege a criatividade livre: o conceito nao fica limitado ao que e facil de encontrar.
2. **Arquetipo e lente, nunca stencil.** Cada arquivo de arquetipo descreve uma gramatica expressiva — quando ela serve, como ela opera, onde ela falha. O agente projeta a identidade DO BRIEFING atraves da lente escolhida. Dois projetos que passam pela mesma lente DEVEM divergir, porque a substancia projetada e diferente. As garantias mecanicas dessa divergencia estao em `core/LENS_APPLICATION_PROTOCOL.md`.

---

## Estrutura

```
_core/DESIGN_PORTAL/
├── README.md                          # este arquivo — protocolo + indice + roteamento
├── core/
│   ├── DESIGN_TAXONOMY.md             # vocabulario compartilhado: espectros, tokens, element keys, motion capability-level
│   ├── LENS_APPLICATION_PROTOCOL.md   # arquetipo-como-lente: metodo de projecao + garantias anti-template + anatomia dos arquivos
│   ├── ART_DIRECTION_CANON.md         # (v1.147.0+) anatomia e barra de qualidade de um DOCUMENTO de direcao (7 camadas + eixos por audiencia)
│   ├── MOTION_VOCABULARY.md           # (v1.148.0+) glossario de motion + gramatica de decisao (capability-level)
│   └── INTERFACE_CRAFT_CANON.md       # (v1.148.0+) baseline de craft de interface (estados, pressao, origem, foco, stagger)
├── brand-archetypes/                  # lentes de universo de marca (expressividade visual/verbal)
│   ├── _index.md                      # descritores semanticos (1 linha por arquetipo) — leia PRIMEIRO
│   ├── swiss-restrained.md            # contencao engenheirada, grid rigido, tipografia monumental
│   ├── editorial-humanist.md          # calor editorial, serif de leitura, ritmo de revista
│   ├── maximal-expressive.md          # excesso deliberado, colisao de escalas, energia grafica
│   ├── chrome-noir-monochrome.md      # monocromo escuro, luz pontual, precisao noturna
│   ├── chromatic-explosion.md         # cor como protagonista, chrome quase ausente
│   ├── organic-analog.md              # textura de mundo fisico, grain, imperfeicao intencional
│   ├── techno-precision.md            # frieza tecnica, mono, dados como estetica
│   └── luxury-quiet.md                # luxo silencioso, espaco negativo como afirmacao
├── logo-archetypes/                   # lentes de logomarca (espectro de marcas)
│   ├── _index.md
│   ├── wordmark.md                    # a palavra e a marca (tipografia proprietaria)
│   ├── lettermark-monogram.md         # iniciais condensadas em simbolo
│   ├── abstract-mark.md               # forma nao-representacional
│   ├── pictorial-mark.md              # figura reconhecivel estilizada
│   ├── emblem-crest.md                # marca contida em moldura/selo
│   ├── combination-mark.md            # simbolo + wordmark em sistema
│   └── dynamic-responsive-mark.md     # marca que varia por contexto/superficie
├── page-paradigms/                    # paradigmas de pagina (a fisica do site)
│   ├── _index.md
│   ├── editorial-long-scroll.md       # rolagem continua, ritmo de leitura editorial
│   ├── full-screen-snap-panels.md     # paineis tela-cheia, scroll vira paginacao
│   ├── cinematic-scrubbed-scenes.md   # scroll dirige timeline (cenas pinadas, scrubbing)
│   ├── spa-page-transitions.md        # transicoes orquestradas entre rotas (morphs, cortinas)
│   └── corporate-restrained.md        # sobriedade premium, motion sutil, credibilidade
├── interface-archetypes/              # v1.42.0+ — arquetipos de shell de interface logada (dashboard/app/auth)
│   ├── _index.md
│   ├── sidebar-shell.md               # coluna lateral persistente + canvas
│   ├── top-nav-shell.md               # navegacao superior + canvas largo
│   ├── focus-shell.md                 # uma tarefa por tela, chrome minimo
│   ├── data-dense-console.md          # console operacional denso (tabelas/monitores)
│   ├── card-canvas.md                 # grid modular de cards/widgets
│   └── login-threshold.md             # o limiar auth entre marketing e interface
├── motion-archetypes/                 # repertorio de motion (capability-level, sem libs)
│   ├── _index.md
│   ├── smooth-scroll-spine.md         # inercia de rolagem como substrato premium
│   ├── split-text-reveals.md          # reveals por char/linha/palavra; blur->sharp; wipes
│   ├── hero-manifesto-typography.md   # display colossal condensado como evento de abertura
│   ├── pinned-scrubbed-scenes.md      # secao pinada, scroll dirige a timeline
│   ├── webgl-hero-object.md           # objeto 3D interativo como centro de gravidade
│   ├── webgl-particle-distortion.md   # campo de particulas / distorcao de imagem em GPU
│   ├── canvas-texture-overlays.md     # halftone/grain/textura por canvas (carater analogico)
│   ├── horizontal-sliders-marquees.md # sliders horizontais + bandas marquee infinitas
│   └── preloader-transitions-morphs.md# preloader de abertura + transicoes mascaradas + morphs
├── composition-archetypes/            # (v1.147.0+) gramaticas de composicao INSTITUCIONAL (o quadro parado)
│   ├── _index.md
│   ├── full-bleed-type-over-image.md  # imagem sangra, tipografia por cima; legibilidade conquistada NA imagem
│   ├── framed-object.md               # objeto emoldurado por vazio generoso; o respiro e a materia
│   ├── split-band.md                  # faixas de peso desigual, cada uma com papel; nunca dividir ao meio
│   ├── typographic-poster.md          # a tipografia E a imagem; sem fotografia
│   ├── grid-collage.md                # grade explicita, amplitude como assunto; uma quebra so
│   └── sequential-carousel.md         # sequencia lida em ordem; o fio de continuidade e a decisao
└── imagery-archetypes/                # lentes de conceito imagetico (alimenta prompt-craft)
    ├── _index.md
    ├── documentary-natural.md         # luz natural, flagrante, verdade documental
    ├── staged-cinematic.md            # encenacao com luz de cinema, grading autoral
    ├── abstract-macro-texture.md      # macro, materia, textura como assunto
    ├── illustration-led.md            # ilustracao como linguagem primaria
    └── product-hero-studio.md         # objeto-heroi em estudio, controle total
```

---

## Mecanismo descriptor-index (leitura seletiva OBRIGATORIA)

Cada familia tem um `_index.md` com uma tabela de **descritores semanticos**: uma linha por arquetipo com os sinais de adequacao (que tipo de produto/briefing/sentimento casa com aquela lente) e o path do arquivo.

**Protocolo de consumo:**

1. O agente le o `_index.md` da familia relevante (arquivo pequeno, ~1-2kB).
2. Casa os descritores contra a substancia do projeto (briefing, brand-brief, direcao ja aprovada) e seleciona **no maximo 3** arquetipos candidatos.
3. Carrega APENAS os arquivos dos arquetipos casados, na integra.
4. Projeta a substancia do projeto atraves da(s) lente(s) — conforme `core/LENS_APPLICATION_PROTOCOL.md`.

**Anti-padrao operacional:** ler uma familia inteira de arquetipos (ou mais de 3 arquivos por familia numa mesma decisao). Queima tokens, dilui a projecao e induz media-de-tudo — o oposto de personalidade. O descriptor-index existe exatamente para casar por descricao ANTES de carregar corpo.

**Referencia de inspiracao do operador:** quando o operador fornece um print/link como inspiracao (protocolo em `art-direction-method`), o destilado da referencia e mapeado NESTE vocabulario (qual paradigma de pagina? quais arquetipos de motion? qual arquetipo imagetico?) — e a selecao de lentes parte desse mapeamento.

---

## Regras de consumo por capability

| Capability | Familias consultadas | Momento |
|---|---|---|
| `/product-defense` | (nenhuma — consome so DESIGN_TAXONOMY para vocabulario) | fase unica |
| `/brand` | brand-archetypes (B1-B2), logo-archetypes (B3), imagery-archetypes (B2) | por estagio |
| `/brand-voice` (v1.147.0+) | (nenhuma — consome DESIGN_TAXONOMY §3 para o vocabulario de voice & tone) | fase unica |
| `/brand-direction` (v1.147.0+) | **ART_DIRECTION_CANON §3+§4** (a anatomia), brand-archetypes (a gramatica ja escolhida no B1 — reusada, nunca re-casada), composition-archetypes (o eixo 4.4 declara quais casos existem) | por eixo |
| `/brand-composition` (v1.147.0+) | **composition-archetypes** (<= 3 por caso de aplicacao) | por caso |
| `/image-direction` (v1.147.0+) | imagery-archetypes (a lente ja casada no B2 — aprofundada, nunca re-casada) | fase unica |
| `/brandbook` (v1.147.0+) | (nenhuma — consome a direcao + a composicao + as decisoes ja materializadas) | por lamina |
| `/offer-design` (v1.147.0+) | (nenhuma — capacidade verbal/estrategica; consome DESIGN_TAXONOMY §3 so para o vocabulario de voz) | por fase |
| `/wireframes` | (nenhuma — wireframe e deliberadamente cego a estetica) | — |
| `/art-direction` | **ART_DIRECTION_CANON §3+§5 + INTERFACE_CRAFT_CANON + MOTION_VOCABULARY (L0-bis, v1.148.0+)**, page-paradigms **ou** interface-archetypes (L0, por superficie marketing/interface), motion-archetypes (L3, incl. os 2 de interface), imagery-archetypes (L2, slots de imagem) | por camada |
| `/ui-libraries` (v1.148.0+) | (nenhuma — camada de stack-signal; nomes de lib sao permitidos LA, nunca aqui) | fase unica |
| `/interaction-inventory` (v1.148.0+) | motion-archetypes `interface-micro-feedback` (o carater do feedback), INTERFACE_CRAFT_CANON | fase unica |
| `/content` (v1.149.0+) | (nenhuma — capacidade textual; consome a voz da marca ja materializada) | por familia |
| `/brand-assets` | imagery-archetypes (via `image-prompt-craft`) | por geracao |
| `/storybook` (backfill/auditoria) + `impl-executor` (story co-produzida, v1.49.0+) | (nenhuma familia — consome `core/art-direction/` canonizada: element keys, tokens por secao, estados L3 de motion) | por componente |

**Sempre consultar antes de qualquer familia:** `core/DESIGN_TAXONOMY.md` (vocabulario) + `core/LENS_APPLICATION_PROTOCOL.md` (metodo de projecao). As skills de metodo de cada capability ja embutem essa ordem. **(v1.147.0+)** toda capacidade que produz um **documento de direcao** le tambem `core/ART_DIRECTION_CANON.md` na integra — ele nao e uma familia de arquetipos, e a **anatomia** que o documento resultante precisa ter.

---

## Vocabulario e fronteiras

- **Libs concretas sao PROIBIDAS nos catalogos deste portal.** Os arquetipos narram capacidade ("motor de rolagem suave", "timeline dirigida por scroll", "quebra de texto por caractere"), nunca marca de biblioteca. A resolucao tecnica concreta acontece EM IMPLEMENTACAO, via `skills/animation-implementation-protocol` e `skills/shader-implementation-protocol` (que podem nomear classes de lib e resolvem literais de API em runtime via MCP de docs).
- **Cores/fontes nomeadas nao vivem aqui.** Os arquetipos descrevem temperamento e relacao ("mundo de cor quase ausente no chrome e explosivo na ilustracao"), nunca paletas prontas — paleta pronta em catalogo e stencil, e stencil e anti-padrao.
- **Nomes de arquivo e slugs deste portal NUNCA aparecem em substrato materializado de projeto** (`core/brand/`, `core/art-direction/` etc.). A varredura anti-template de cada metodo verifica isso mecanicamente (ver `LENS_APPLICATION_PROTOCOL.md`).

---

## Manutencao

- Novos arquetipos: criar o arquivo na familia seguindo a **anatomia fixa** declarada em `core/LENS_APPLICATION_PROTOCOL.md` e adicionar a linha no `_index.md` da familia (descritor de 1 linha; a tabela e a superficie de descoberta).
- Nova familia: espelhar a estrutura (`_index.md` + arquivos), registrar neste README (arvore + tabela de consumo) e no `_core/CLAUDE.md`.
- Todo arquivo carrega frontmatter `portal_version` — bump quando a gramatica interna do arquivo muda de forma incompativel com decisoes ja materializadas por projetos.
