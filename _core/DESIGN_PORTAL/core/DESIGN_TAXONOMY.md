---
portal_version: "1.0.0"
role: shared_vocabulary
consumed_by: [product-defense-method, brand-method, wireframe-method, art-direction-method, image-prompt-craft]
---

# DESIGN_TAXONOMY — Vocabulario Compartilhado do Grupo de Design

Vocabulario canonico consumido por TODAS as capabilities do grupo transversal de Design (Brand & Front-end). Termos taxonomicos em ingles (Principio 4 — convencoes consolidadas de mercado); prosa operacional em portugues com acentuacao completa (UTF-8, v1.61.0+). Este arquivo NAO decide nada — ele da nome ao que as capabilities decidem.

---

## 1. Principio estruturante: conceito precede selecao

Toda decisao de design neste grupo opera em duas fases distintas e ordenadas:

1. **Fase conceitual (criatividade livre).** Define-se o CARATER — o que a tipografia precisa dizer, que temperatura o mundo de cor carrega, qual a fisica do movimento. Sem nomes de fonte, sem hex, sem curvas. Nesta fase nada limita o conceito ao que existe pronto.
2. **Fase de concretizacao (busca dirigida).** Procura-se a materializacao que SUPRE o conceito aprovado: a fonte que tem aquele carater, o hex que realiza aquela temperatura, a curva que produz aquela fisica. A busca serve o conceito. Inverter a ordem (escolher a fonte primeiro e justificar depois) e anti-padrao — produz design de disponibilidade, nao de intencao.

Consequencia operacional: os estagios/camadas de cada capability declaram explicitamente em qual fase estao. Documento conceitual com hex/nome-de-fonte e finding; documento de concretizacao sem ancoragem no conceito aprovado tambem.

## 2. Espectro de expressividade de marca

Eixo continuo em que toda direcao de marca se posiciona (a posicao-alvo e decidida no brand-brief e constrange tudo downstream):

```
restrained <──────────────────────────────────────────> maximal
contencao engenheirada                          excesso deliberado
```

Dimensoes que calibram a posicao (cada uma pode divergir do centro do espectro):

- **Densidade grafica** — espaco negativo dominante vs saturacao de elementos.
- **Drama tipografico** — escala uniforme vs colisao de escalas (colossal vs minusculo).
- **Presenca de cor** — chrome quase ausente + cor pontual/explosiva vs cor em tudo.
- **Textura** — superficies planas absolutas vs grain/materia/imperfeicao.
- **Motion** — quietude com micro-gestos vs coreografia continua.
- **Voz verbal** — assertividade seca vs exuberancia verbal.

Regra de coerencia: a posicao no espectro e UMA por marca, mas as dimensoes podem contrastar deliberadamente (ex.: chrome contido + ilustracao explosiva) — o contraste declarado e assinatura; o contraste acidental e ruido.

## 3. Vocabulario de branding (nivel estrategico)

Termos canonicos usados pelo brand-method (mercado consolidado; nunca reinventar):

- **Brand strategy** — a posicao competitiva + promessa + prova que a identidade visual/verbal materializa.
- **Brand architecture** — relacao entre marca-mae e sub-marcas/produtos (monolithic / endorsed / freestanding).
- **Big idea** — a ideia organizadora unica que amarra estrategia, nome, tagline, visual e comportamento.
- **Brand archetype (persona)** — o padrao de personalidade que a marca performa (sabio, explorador, criador, fora-da-lei, cuidador, etc.). Distinto dos arquetipos VISUAIS deste portal: persona informa tom; a lente visual informa forma.
- **Naming** — familia do nome (descritivo / sugestivo / abstrato / composto / proprio) + criterios (distintividade, pronuncia nos locales suportados, disponibilidade).
- **Tagline** — a frase-bandeira; registra-se a familia (imperativa / descritiva / provocativa / superlativa) e o vinculo com a big idea.
- **Voice & tone** — atributos de voz (3-5 adjetivos operacionalizaveis) + variacoes de tom por contexto + vocabulario preferido/proibido. Amarrado ao phrasebook do product-defense.
- **Brand assets** — os ativos identificadores: logo, paleta, tipografia, imagery, motion, som (quando aplicavel). Governanca de uso e parte da entrega de marca, nao um extra.

## 4. Espectro de marcas visuais (logo)

Familia canonica de tipos de marca (as lentes de `logo-archetypes/` detalham gramatica e falha de cada um):

```
wordmark — lettermark/monogram — pictorial mark — abstract mark — emblem/crest — combination — dynamic/responsive
(a palavra)   (as iniciais)      (figura)         (forma pura)     (moldura)      (sistema)      (variavel)
```

A decisao de tipo e capturada no logo-brief (estagio proprio do brand pipeline, com gate humano) ANTES de qualquer execucao — preferencia do operador + adequacao ao uso (favicon, app icon, assinatura em video, impressao) pesam na escolha.

## 5. Paradigma de pagina (a fisica do site)

Eixo decidido em L0 da art-direction, por site e com excecoes por pagina:

```
editorial-long-scroll — corporate-restrained — full-screen-snap-panels — cinematic-scrubbed-scenes — spa-page-transitions
(leitura continua)      (sobriedade premium)   (paginacao por painel)     (scroll dirige timeline)     (rotas coreografadas)
```

O paradigma NAO e estetica — e a fisica de navegacao que constrange todas as camadas seguintes (uma secao pinada so existe em paradigmas que suportam scrubbing; um marquee pesa diferente em long-scroll vs snap). Detalhe por lente em `page-paradigms/`.

## 5b. Duas superficies do mesmo produto: marketing e interface

Um produto tem, quase sempre, **duas superficies de um mesmo todo** — e a direcao de arte trata cada uma com uma gramatica distinta, mas com a MESMA marca:

- **Superficie de marketing** (landing, pricing, about, features, home publica): performa. Seu papel e persuadir, encantar, converter. Aceita drama, escala colossal, motion espetacular. Casa com `page-paradigms/` (a fisica do site). E onde a marca fala alto.
- **Superficie de interface** (dashboard, app-screens, telas logadas): serve. Seu papel e sustentar a tarefa do usuario com clareza e calma. E mais sobria, mais densa em funcao, mais previsivel — mas NAO generica: a personalidade da marca transparece nela, de forma sutil e trabalhada. Casa com `interface-archetypes/` (a fisica do shell). E onde a marca trabalha em silencio.

O ritmo entre as duas e diferente; a **identidade nao**. A tipografia, o accent, o temperamento de motion, o mundo de cor — tudo vem da mesma marca (`03-brand-decisions.md`). O que muda e o VOLUME com que a marca se manifesta e a fisica de navegacao. Um dashboard bonito e um dashboard onde a marca esta presente sem gritar; um dashboard generico e um que poderia pertencer a qualquer produto.

A **pagina de login/auth e o limiar** entre as duas superficies. Ela carrega mais marca que o dashboard (ainda esta perto do momento de marketing, do primeiro encanto) e mais calma que o site (ja e a porta de entrada para o trabalho). E dirigida pela lente `login-threshold`, que pertence as duas gramaticas.

O tipo de superficie de cada pagina (`surface_kind: marketing | interface`) e decidido no L0 da art-direction, derivado do `page_kind` do wireframe (landing/pricing/about... -> marketing; dashboard/app-screen/auth -> interface).

## 5c. Espectro de presenca de marca na interface (brand presence)

Eixo continuo decidido no L0 de interface (gate humano), que calibra o quanto da personalidade da marca transparece nas superficies de interface:

```
quiet <──────────── subtle ────────────> expressive
(marca quase        (marca no accent,     (marca visivel na
 invisivel;          na tipografia, nos    estrutura, na cor,
 pura funcao)        micro-gestos)         no gesto — sem drama)
```

- **`quiet`** — a interface e quase neutra; a marca aparece so no minimo indispensavel (uma cor de acao, a fonte). Serve produtos operacionais densos, ambientes de trabalho serios onde o usuario passa horas e o cromo deve desaparecer.
- **`subtle`** (o caso comum) — a marca esta presente onde nao atrapalha: no accent das acoes, no carater tipografico, no temperamento dos micro-gestos, num detalhe de forma. O usuario sente a marca sem que ela dispute com a tarefa.
- **`expressive`** — a marca transparece na propria estrutura e cor da interface, com personalidade forte — mas ainda calma, ainda funcional; nunca o drama do marketing. Serve produtos cujo diferencial e a experiencia, onde o dashboard e parte do encanto.

O brand presence e **projetado da substancia** (o posicionamento da marca, o tipo de uso do produto, a densidade da tarefa) — nunca um default. Uma ferramenta de monitoramento denso tende a `quiet`; um produto de criacao/lifestyle tende a `expressive`; a maioria vive em `subtle`. Registrado por pagina de interface no `00-paradigm-map.md`.

## 5d. Espectro de expressao por pagina de marketing (expression level) (v1.49.0+)

Eixo continuo decidido no L0 de marketing (gate humano, junto com o paradigma de pagina), que calibra o quanto de expressao e de animacao cada pagina de marketing carrega. Vale SO para `surface_kind: marketing` — a superficie de interface tem o seu proprio dial, o brand presence da secao 5c.

```
restrained <──────────── balanced ────────────> authorial
(sobriedade;             (reveals + UM          (repertorio pleno;
 reveals e micro-         momento-assinatura)     a pagina e a peca)
 interacoes apenas)
```

A razao de existir: um mesmo projeto quase sempre tem paginas de marketing com temperaturas diferentes. A home performa alto e pode ser cinematografica; as paginas legais, de status ou de changelog servem a leitura e pedem sobriedade — e ambas sao marketing, ambas sao da mesma marca. Sem um dial por pagina, o repertorio de motion do L3 vaza uniformemente para tudo (a pagina de termos com preloader e scrubbing) ou empobrece tudo (a home reduzida a fades). O `expression_level` e o eixo que resolve isso **por pagina**, sem tocar a fisica de navegacao (que e o paradigma).

- **`restrained`** — a pagina serve a leitura e a informacao. Reveals discretos e micro-interacoes, nada mais. Serve paginas legais, de politica, de status, de documentacao e de changelog, onde motion espetacular e ruido contra o conteudo.
- **`balanced`** (o caso comum) — reveals com a easing personality da marca mais **UM momento-assinatura** por pagina: uma cena, um gesto, uma entrada que carrega o carater e nao se repete. A pagina encanta sem virar demonstracao. Serve pricing, about, features, contact.
- **`authorial`** — o repertorio pleno de motion archetypes esta disponivel: pinned/scrubbed scenes, webgl/shader, preloader e page transitions coreografadas. A pagina e a peca; a marca fala alto. Serve a home e as landings de campanha de marcas cujo diferencial e a expressao.

O default e **derivado da posicao da marca no espectro de expressividade (secao 2)** — uma marca em `restrained` propoe `restrained`/`balanced`; uma marca em `maximal` propoe `authorial` na home. Mas essa derivacao e **PROPOSTA apresentada no gate L0, NUNCA gravada silenciosamente**: como o brand presence, o expression level e projetado, nunca default. O agente chega ao gate com a proposta e o racional ancorado na marca; a decisao e humana e fica registrada por pagina.

O dial governa o **orcamento expressivo do L3**: motion fora do dial e drift — tanto para cima (uma pinned scene numa pagina `restrained`) quanto para baixo (uma home `authorial` entregue so com fades). Registrado por pagina de marketing no `00-paradigm-map.md` e no header de cada page doc (`expression_level`).

## 6. Disciplina de tokens (antecipacao DTCG em 3 camadas)

A art-direction NARRA tokens; a modelagem (lens-06/lens-07, Onda 5) os FORMALIZA. Para que a narrativa anteceda a formalizacao sem retrabalho, os blocos de tokens por secao seguem a arquitetura de 3 camadas do padrao de design tokens (DTCG):

1. **Reference (primitivos)** — valores brutos nomeados pela marca: `color.ink`, `color.paper`, `color.accent`, `font.display`, `font.text`, `space.unit`. Nascem no `03-brand-decisions.md` (concretizacao da marca).
2. **Semantic (papel)** — papel funcional que aponta para reference: `surface.page`, `text.heading`, `action.primary`. Nascem na art-direction (blocos por secao).
3. **Component (aplicacao)** — aplicacao especifica que aponta para semantic: `pricing.card.border`, `hero.manifesto.size`. Nascem na art-direction por element key e sao formalizados pela lens-07.

Regra: um bloco de tokens de secao referencia SEMPRE nomes das camadas 1-2 definidos na marca — nunca hex solto (hex solto em art-direction = decisao de marca contrabandeada; finding).

**Consolidacao downstream (v1.52.0+).** As 3 camadas vivem deliberadamente dispersas (reference no `03-brand-decisions.md`, semantic/component por secao na art-direction) — essa divisao **permanece a verdade de trabalho**. O `/design consolidate` deriva, apos a canonizacao, uma projecao portavel em `core/design-system/` que REUNE as 3 camadas num unico bloco DTCG — para servir de referencia fora do desenvolvimento deste app (outros ecossistemas que consomem a identidade). A consolidacao e DERIVADA (`no reverse writes`, nunca canonizavel): nao substitui a divisao, projeta-a. Ver `schemas/core/design-system-artifact-schema.md`.

## 7. Gramatica de element keys (linguagem ubiqua de interface)

Elementos de interface nomeados na art-direction usam **element keys** — identificadores ubiquos, stack-agnosticos, que atravessam wireframe -> art-direction -> modelagem -> implementacao:

- **Regex canonica:** `^[a-z][a-z0-9-]*(\.[a-z][a-z0-9-]*)*$` — segmentos kebab-case separados por ponto, do geral ao especifico.
- **Estrutura:** `{secao}.{elemento}[.{sub-elemento}]` — ex.: `hero.manifesto`, `hero.backdrop`, `pricing.card`, `pricing.card.accent`, `testimonials.marquee.item`.
- **O nome carrega intencao, nao marcacao:** `hero.manifesto` (o que o elemento E na narrativa) — NUNCA tags/jargao de marcacao (`div`, `span`, `h1`, `section`, `container`, `wrapper` sao PROIBIDOS como segmento). A stack nao foi decidida nesta fase; o key sobrevive a qualquer stack.
- **Unicidade e costura:** todo key e declarado uma unica vez no inventario (`_element-keys.md` do tema) e reusado byte-identico em toda ocorrencia (narrativa, tokens, motion, mobile). Divergencia de grafia e finding de costura.
- O namespace da secao nasce no WIREFRAME (nome da secao); a art-direction herda e aprofunda.
- **Regioes de shell (superficies de interface):** telas de dashboard/app usam namespaces de REGIAO do shell como raiz, no lugar de secoes narrativas: `sidebar` (navegacao lateral), `topbar` (barra superior), `canvas` (area de conteudo principal), `table` (grades de dados), `card` (widgets), `modal` (dialogos), `drawer` (paineis deslizantes), `toast` (notificacoes), `empty-state` (estado vazio), `skeleton` (estado de carregamento). Ex.: `sidebar.nav-item.active`, `canvas.toolbar`, `table.row.selected`, `empty-state.illustration`. A regra de intencao-nao-marcacao vale igual — a regiao e o que ela E funcionalmente, nunca a tag.

## 8. Vocabulario capability-level de motion

Nos catalogos e substratos narrativos, motion e descrito por CAPACIDADE — nunca por marca de biblioteca:

| Termo canonico | O que nomeia |
|---|---|
| **smooth-scroll engine** | motor de rolagem com inercia (a rolagem nativa e substituida/interpolada) |
| **scroll-driven timeline** | linha do tempo de animacao cujo progresso e a posicao de scroll (scrubbing) |
| **pinned scene** | secao fixada no viewport enquanto a timeline interna progride |
| **text-splitting** | quebra de texto em chars/palavras/linhas para revelar com stagger |
| **stagger** | defasagem incremental entre elementos de um mesmo reveal |
| **reveal** | transicao de entrada disparada por visibilidade/scroll (fade, translate, blur->sharp, clip-wipe) |
| **marquee band** | banda de conteudo em loop horizontal infinito |
| **carousel/slider** | trilho horizontal paginavel (com ou sem autoplay) |
| **page transition** | coreografia entre rotas (cortina, mascara, morph de elemento compartilhado) |
| **shared-element morph** | elemento que persiste e se transforma entre dois estados/rotas |
| **preloader** | evento de abertura que cobre o carregamento e entrega a primeira cena |
| **shader effect** | efeito em GPU (distorcao de imagem, campo de particulas, ruido) |
| **canvas texture** | pos-processamento 2D (halftone, grain) que da carater analogico |
| **easing personality** | a personalidade da curva de aceleracao (seca/expo, elastica, linear-para-scrub) |
| **micro-interaction** | resposta local a hover/press/focus de um element key |

**`prefers-reduced-motion` e cidadao de primeira classe:** toda narrativa de motion declara sua degradacao (o que vira estatico, o que permanece). A regra tecnica vive no protocolo de implementacao; a INTENCAO de degradacao nasce na art-direction.

## 8b. Vocabulario capability-level de adaptacao responsiva (v1.51.0+)

Assim como o motion (secao 8), a **adaptacao responsiva** e descrita por CAPACIDADE — nunca por breakpoint numerico de CSS nem por lib de layout. A metafora do operador e o auto-layout do Figma: as mesmas secoes narradas no desktop se readequam conforme a tela encolhe, e essa readequacao e PROJETO do diretor de arte, nao afterthought do implementador. A narrativa acontece na camada L4 da art-direction (secao 8b deste vocabulario); a lente 06 (UI Macro) e a lente 07 (Componentes) formalizam a estrutura; o implementador traduz para flexbox/grid/container-queries via os protocolos de implementacao.

**Tiers de adaptacao (capability-level, nao pixels):**

| Tier canonico | O que nomeia |
|---|---|
| **wide** | a composicao plena, ancora da narrativa (o que o L2 descreveu como padrao) |
| **medium** | a tela intermediaria (o "tablet" conceitual) — onde a grade comeca a ceder mas a hierarquia se mantem |
| **compact** | a tela estreita (o "handset" conceitual) — onde a narrativa se reorganiza em fluxo unico e o toque governa |

**Gramatica adaptativa (os verbos que o diretor usa por secao/regiao):**

| Verbo canonico | O que nomeia |
|---|---|
| **colapsar** | multiplas colunas/trilhos viram uma coluna/fluxo unico (uma grade de 3 vira pilha vertical) |
| **reordenar** | a ordem visual muda entre tiers (o aside que vinha a direita desce para depois do conteudo) |
| **substituir** | um elemento e trocado por um equivalente adequado ao tier (uma pinned scene vira stack estatico; um trilho horizontal vira lista vertical) |
| **escalar** | o mesmo elemento muda de dose (tipografia fluida, respiro comprimido, densidade ajustada) sem mudar de forma |
| **ocultar-e-revelar** | conteudo secundario recolhe atras de um gesto no tier compacto (o que aparece so sob toque/expansao) |
| **transformar-navegacao** | a navegacao muda de forma entre tiers — nav persistente vira menu recolhido (hamburger), abas viram bottom-bar, breadcrumb vira voltar. E a decisao adaptativa mais estrutural e sempre explicita |

**A adaptacao herda mas nao repete.** Cada tier tem seu proprio arco — o que e verdade no `wide` e ponto de partida, nao contrato imutavel, para `medium` e `compact`. Deltas de token por tier (respiro, escala tipografica, densidade) sao nomeados aqui, nunca inferidos. **Adaptacao fora da narrativa e drift** — tanto por falta (uma grade de 4 colunas que nunca colapsa e vaza no compact) quanto por excesso (uma navegacao que vira hamburger onde cabia persistente). O par com o `prefers-reduced-motion` da secao 8: a intencao de adaptacao nasce na art-direction; a regra tecnica (flexbox, grid, container queries) vive no protocolo de implementacao.

## 9. Fronteiras com o resto do plugin

- **Wireframe e cego a ESTETICA, nao a ESTRUTURA** — **(v1.49.0+)** intencao estrutural (`intencao-estrutural`, enum whitelisted fechado: modal, retratil, tooltip, tabs, stepper, wizard, drawer, accordion, disclosure, lista, tabela, formulario, paginacao, busca-filtro, breadcrumb, toast-area, inline-edit; **v1.52.0+** + kanban, arrastar-soltar, canvas-de-nos, grade-de-dados, editor-rico, paleta-de-comandos, lista-virtualizada, grafico-area, calendario, upload-arquivos — recursos de interacao ricos que a Lente 7 tria e o Stack Gate materializa via `experience-stack-protocol`) e componentizacao (`primitivo`/`composto`) sao **declaraveis como hints NAO-VINCULANTES** por secao; a lente formaliza, valida ou substitui com justificativa (triagem registrada em `decisions[].structural_intent_triage` — Lente 6 para os padroes de estrutura, Lente 7 para primitivo vs composto). **Vocabulario dos itens 2-8 continua PROIBIDO** no substrato de wireframes (varredura mecanica slot-scoped no wireframe-method: valida os slots contra o whitelist primeiro, depois grepa o restante do doc — `accordion` contem `cor`). Carousel/slider/marquee/scroll/hover ficam de fora do enum: sao motion (item 8), nao estrutura.
- **Art-direction e cega a stack** — libs, frameworks e propriedades de CSS/plataforma sao PROIBIDOS nos substratos de art-direction; a ponte tecnica e feita em implementacao pelos protocolos `animation-implementation-protocol` e `shader-implementation-protocol`.
- **Modelagem formaliza, nao re-decide** — lens-06/07/05/31 consomem os substratos canonizados como pre-decisao de direcao (analogo ao que `product_locales` faz com i18n): formalizam tokens/componentes DENTRO da direcao aprovada; reabrir a direcao exige voltar a capability com o operador.
