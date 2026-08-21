---
name: art-direction-method
description: Metodologia canonica da micro-pipeline de direcao de arte de front-end — as camadas L0-L4 que vestem os wireframes com a personalidade da marca, secao por secao, no nivel de um diretor de arte descrevendo milimetricamente cada elemento. Consumida internamente pelo agente art-director. Preserva o vocabulario capability-level, o contrato de fidelidade e a garantia anti-template e anti-copia.
non_user_invocable: true
protocol_skill_role: internal_canonical_reference
---

# Art Direction Method — A Micro-Pipeline em Camadas

## O que esta skill produz

A **direcao de arte de front-end** de um projeto, materializada em `core/art-direction/`, construida em camadas sobre os wireframes cruzados com o universo de marca. Nao e uma passada unica — e uma sequencia de camadas que decidem primeiro a fisica da pagina, depois o arco, depois a direcao milimetrica de cada secao, depois o motion, depois a adaptacao responsiva multi-tier. Cada pagina espelha 1:1 o wireframe correspondente.

Esta e a etapa mais importante do grupo de Design e a de maior minucia. A barra de qualidade e a mesma do documento de visao de produto: cada secao e narrada como se um diretor de arte estivesse ao lado do implementador dizendo exatamente como cada elemento se ve, se move e degrada. O resultado precisa ser fiel — o implementador persegue o que esta descrito, nao uma versao simplificada.

Duas fronteiras governam tudo. **Cega a stack:** nenhuma lib, framework ou propriedade de plataforma aparece aqui — motion e descrito em vocabulario capability-level (`_core/DESIGN_PORTAL/core/DESIGN_TAXONOMY.md` secao 8), e a ponte tecnica e feita em implementacao pelos protocolos `animation-implementation-protocol` e `shader-implementation-protocol`. **Arquetipo e lente, nunca estencil:** os paradigmas, motions e imagery archetypes do portal sao gramaticas projetadas da marca, nunca templates carimbados — o metodo e as garantias estao em `_core/DESIGN_PORTAL/core/LENS_APPLICATION_PROTOCOL.md`, lido na integra antes de projetar.

O trabalho tem **seis** camadas: **direcao de experiencia (L0-bis, v1.148.0+) -> paradigma (L0) -> arco (L1) -> direcao milimetrica + tokens (L2) -> motion (L3) -> adaptacao responsiva multi-tier (L4)**. As camadas sao progressivas e cada uma tem gate (L1 pode ser aprovada em lote com L0 via `--batch-gates`).

A **L0-bis** roda **uma vez por projeto**, antes de tudo, e materializa dois documentos transversais. Ela existe porque uma classe inteira de decisao — a postura de foco, a gramatica de formulario, a estrategia de responsividade, a doutrina de estados — vale para **o produto inteiro** e nao muda de pagina para pagina. Escreve-la por pagina produz repeticao que diverge; nao escreve-la produz o que o plugin tinha antes: **cada page doc inventando a sua**.

---

## Contrato de invocacao

O agente `art-director` chega com: `core/wireframes/` (o esqueleto a vestir); `core/brand/01-brand-universe.md` + `core/brand/03-brand-decisions.md` (o universo e as decisoes nomeadas); `core/product-defense/` (o phrasebook, quando existe); e a camada-alvo (fluxo L0->L4 completo, ou reentrada `--page=` / `--layer=`).

**Pre-condicao HARD (bloqueante):** `core/wireframes/` e `core/brand/03-brand-decisions.md` DEVEM existir. Sem wireframe nao ha o que dirigir; sem decisoes de marca nao ha com o que dirigir. Se faltarem, o agente para com erro legivel apontando o comando faltante (`/wireframes` e/ou `/brand`). Isto NAO e pre-condicao suave — e requisito.

**Gate de modo de imagem (no inicio):** antes de qualquer camada, o operador decide o modo — "site com imagens geradas" (default; os slots de imagem viram ativos reais via `/brand-assets` apos o L2) ou "placeholders" (os slots viram spec de placeholder fiel que o implementador materializa). Registrado no `README.md` do tema e no header de cada page doc.

---

## Camada L0-bis — Direcao de experiencia e craft (v1.148.0+)

Roda **uma vez por projeto**, antes do L0. Materializa dois documentos na raiz de `core/art-direction/`.

**Leitura obrigatoria antes de escrever:** `_core/DESIGN_PORTAL/core/ART_DIRECTION_CANON.md` (as sete camadas do §3 + os **doze eixos** do §5) e `INTERFACE_CRAFT_CANON.md` (a baseline a especializar).

### `_experience-direction.md` — os doze eixos

A direcao geral de UI/UX deste produto, nas sete camadas do canon. Os doze eixos do §5 sao **secoes proprias**; eixo inaplicavel declara a razao — nunca omite.

| # | Eixo | O que decide |
|---|---|---|
| 1 | Hierarquia e composicao de tela | o que o olho encontra primeiro; como a importancia se codifica; densidade-alvo por tipo de superficie; chrome vs conteudo |
| 2 | Disciplina tipografica em interface | as relacoes do §4.2, mais o que so existe em tela: escala que responde a preferencia do usuario, coluna estreita, numerais tabulares, comprimento de linha |
| 3 | Materiais, profundidade e superficie | como as camadas se distinguem e o que cada meio significa; nunca duas translucidas empilhadas; como a superficie **chega** |
| 4 | **Doutrina de estados** | os seis estados por regiao com dado — a **intencao** de cada um. O texto e do corpus de conteudo; a implementacao entrega os dois |
| 5 | **Estrategia de responsividade** | o que **colapsa**, **reordena**, se **substitui**, **escala**, se **oculta-e-revela**, e como a **navegacao se transforma** — capability-level (DESIGN_TAXONOMY §8b). A politica; o delta por secao fica no L4 |
| 6 | Iconografia | peso do traco, terminacoes, arredondamento, nivel de detalhe, a grade; quando o icone acompanha rotulo e quando existe sozinho |
| 7 | Postura de tema | inversao ou reformulacao; o que a cor de acao faz em cada tema; como a profundidade se expressa quando a sombra deixa de funcionar; o comportamento na troca |
| 8 | **Gramatica de formularios** | posicao e comportamento do rotulo; o que substitui o placeholder; densidade e agrupamento; **o momento da validacao** (inline no borrao, nunca so no envio); como o erro se apresenta sem deslocar o layout; o botao durante o envio |
| 9 | Visualizacao de dados (**gated**) | postura de cor em series; eixo e escala (e a proibicao de eixo truncado sem marca); densidade; dado demais e dado de menos |
| 10 | Postura de acessibilidade | contraste como decisao (**par que reprova muda o token**); foco visivel especificado e nunca removido; ordem de leitura; alvos alcancaveis; degradacao sob movimento e transparencia reduzidos |
| 11 | Feedback e wayfinding | as quatro classes de feedback; e as quatro perguntas que toda tela responde — *onde estou, para onde posso ir, o que ha la, como saio* |
| 12 | Som e haptica (**opcional**) | causalidade, harmonia (no mesmo instante) e utilidade — feedback demais treina a ignorar todo ele |

Mais as camadas transversais do canon: **principios** (3 a 7, nomeados, cada um resolvendo uma tensao), **espaco negativo** (minimo de cinco proibicoes com razao), **degradacao**, **modos de falha**, **resultado inegociavel**, e a **tabela de rastreabilidade**.

### `_craft-standards.md` — a baseline especializada

O `INTERFACE_CRAFT_CANON` diz o que vale para **qualquer** produto bem-feito. Este documento diz **o que este produto faz** em cada item — e a **razao quando diverge**.

Cobre: resposta na pressao e continua durante o gesto; manipulacao direta com respeito ao ponto de agarre e resistencia nas bordas; **origem no gatilho** (com modais como excecao declarada); nada entra do zero absoluto; foco especificado e nunca removido; alinhamento **optico**; proximidade como informacao; cascata que nao bloqueia; tempo assimetrico onde o usuario delibera; consistencia (o que parece igual faz igual); e a disciplina de revisao (camera lenta, quadro a quadro, aparelho real, olhos frescos no dia seguinte).

> **Divergir e legitimo; divergir em silencio nao e.** Um produto pode ter razao para nao dar resposta de pressao num contexto especifico — e essa razao fica escrita.

Consumido por `impl-frontend`, `/storybook` e `impl-reviewer` (`frontend_nfr_fidelity_gap`).

**Gate L0-bis:** o operador aprova os principios e os doze eixos. **Este gate constrange todas as camadas seguintes** — o L2 herda a doutrina de estados e a gramatica de formularios em vez de inventa-las por pagina.

**Idempotencia:** `--layer=L0-bis` reentra; `refresh` diffa. Um projeto que ja tem page docs escritos ganha a L0-bis sem que eles sejam reescritos (date-gate: a coerencia e cobrada do que for produzido a partir daqui).

## Camada L0 — Paradigma de pagina

Decida a fisica de navegacao **por superficie**. Um produto tem duas superficies do mesmo todo (DESIGN_TAXONOMY secao 5b): **marketing** (landing/pricing/about/features/contact/legal — performa, encanta) e **interface** (dashboard/app-screen/auth — serve, sustenta a tarefa). Cada pagina do wireframe declara um `surface_kind` derivado do seu `page_kind`.

- **Paginas de marketing** casam `page-paradigms/_index.md` — a fisica do site (long-scroll, snap, scrubbed, spa, corporate). Contra a substancia (temperamento de motion do brand-decisions + conteudo dos wireframes + restricoes de performance/acessibilidade).
- **Telas de interface** casam `interface-archetypes/_index.md` — a fisica do shell (sidebar/top-nav/focus/data-dense/card-canvas). E, alem do shell, decidem o **brand presence** (DESIGN_TAXONOMY secao 5c): `quiet | subtle | expressive` — o quanto da personalidade da marca transparece na interface. Projetado da substancia (posicionamento + densidade da tarefa), nunca default; o caso comum e `subtle`.
- **Login/auth** e o **limiar** entre as duas — casa a lente `login-threshold` (carrega mais marca que o dashboard, mais calma que o site).

**Paginas de marketing decidem o `expression_level` no MESMO gate (v1.49.0+).** Alem do paradigma, cada pagina de marketing recebe uma posicao no espectro de expressao (DESIGN_TAXONOMY secao 5d): `restrained | balanced | authorial` — o quanto de expressao e de animacao aquela pagina carrega. E o eixo que deixa a home ser cinematografica enquanto as paginas legais permanecem sobrias, no mesmo projeto e com a mesma marca. A **proposta default e derivada da posicao da marca no espectro de expressividade** (secao 2) — mas e proposta apresentada no gate, NUNCA gravada silenciosamente: como o brand presence, o expression level e projetado da substancia, e a decisao e humana (no gate L0, ou em lote via `--batch-gates`). Registrado por pagina no `00-paradigm-map.md` e no header de cada page doc.

### Inventario de superficies — DECLARADO, nunca presumido (v1.87.0+)

**Antes de casar paradigma nenhum, declarar quais superficies este produto TEM.** A bifurcacao acima assume, como estrutura e nao como caso comum, que existem as duas. Ha uma classe grande e legitima de produto **sem superficie de marketing nenhuma**: ferramenta interna, sistema de operador unico, back-office, painel administrativo, produto vendido por contrato sem site. Para todos eles, a familia inteira de `page-paradigms/` (cinco arquetipos de fisica de navegacao) e **um dos dois dials do L0** — o `expression_level`, declarado explicitamente como dial **so de marketing** — ficam sem objeto.

```yaml
# no header do 00-paradigm-map.md
marketing_surface: present | absent
marketing_surface_rationale: "{obrigatorio quando absent}"
```

Quando `absent`, declarar **explicitamente** no corpo que `page-paradigms` e `expression_level` sao **inaplicaveis por razao registrada** — e nao nulos por omissao. Sem isso, o agente escreve `expression_level: null` em toda pagina e **nada no plugin distingue "nulo porque nao se aplica" de "nulo porque o gate nao rodou"**.

O contraste com as capacidades irmas era direto e desfavoravel: `/devops` e `/data-vision` tem **applicability gating de primeira classe** — dominios sao avaliados e declarados `not_applicable` **com justificativa registrada**, e isso vira achado em vez de silencio. O `/art-direction` nao tinha o equivalente **para uma classe de superficie inteira**.

Escreva `00-paradigm-map.md`: o inventario de superficies (com a razao quando alguma esta ausente), e por pagina o `surface_kind`, o paradigma/shell casado com racional ancorado na marca, (para interface) o brand presence decidido, e (para marketing) o expression level decidido.

Este e o gate mais estrutural — o paradigma/shell constrange todas as camadas seguintes (uma cena pinada so existe em paradigmas de marketing que suportam scrubbing; um shell de interface organiza por regioes, nao por secoes narrativas).

**Gate L0 (bifurcante):** o operador aprova o mapa de paradigmas.

**Referencias de inspiracao do operador (opcional).** Se o operador forneceu um print ou link como inspiracao, e AQUI que ele entra — e sempre em nivel de arquetipo, nunca de copia. Ver a secao "Referencias de inspiracao" abaixo. O destilado da referencia (qual paradigma OU qual arquetipo de shell de interface, quais motions, qual imagery ela exemplifica) e registrado em `00-paradigm-map.md` como "referencia interpretada", e a direcao segue original, projetada da marca. Referencias de **dashboard** (print ou pagina HTML de interface) entram pelo mesmo funil: destiladas em arquetipo de shell + presenca de marca (a diagramacao, a densidade, o sentimento) — as cores e o conteudo do resultado vem SEMPRE da marca do projeto, nunca da referencia (anti-copia bloqueante).

---

## Camada L1 — Arco da pagina

Para cada pagina, escreva a secao "Arco da pagina" no `pages/{page}.md`: densidade, espaco negativo, drama de escala tipografica, e o arco de contraste entre secoes. Este e o ritmo macro — "a pagina respira: hero colossal -> prova densa -> CTA quieto". O arco projeta a hierarquia de conteudo do wireframe atraves do temperamento da marca.

**Gate L1** (batchable com L0 via `--batch-gates` quando o operador confia no fluxo).

---

## Camada L2 — Direcao milimetrica e tokens

O coracao da skill. Para cada secao de cada pagina, escreva a direcao de arte no nivel de um diretor descrevendo cada elemento. Tres pecas por secao:

**Element keys.** Nomeie cada elemento com uma **element key** — identificador ubiquo, stack-agnostico, do geral ao especifico (`hero.manifesto`, `hero.backdrop`, `pricing.card`, `pricing.card.accent`). Regex canonica `^[a-z][a-z0-9-]*(\.[a-z][a-z0-9-]*)*$`. O nome carrega intencao, NUNCA marcacao — `div`, `span`, `section`, `h1`, `container`, `wrapper` sao proibidos como segmento. O namespace da secao nasce no wireframe (nome da secao); a art-direction herda e aprofunda. Todo key e declarado uma vez no `_element-keys.md` e reusado byte-identico. **(v1.86.0+)** cada entrada do inventario declara `key_kind: text | image | container` — sem ele, a lista dos slots de IMAGEM so existia espalhada pelos blocos `asset_spec` das paginas, e quem a quisesse tinha de varrer pagina a pagina.

**Narrativa de composicao.** A prosa milimetrica: o que o olho encontra primeiro, a hierarquia visual, a relacao figura-fundo, o peso de cada elemento, o enquadramento das imagens. Presente do indicativo, decisao narrada. Para cada slot de imagem, a descricao do que a imagem mostra e do sentimento que carrega (isso alimenta o `image-prompt-craft` no modo generated, ou vira spec de placeholder no modo placeholder).

**Spec de asset por slot de imagem (v1.49.0+, modo `generated`).** A narrativa diz o que a imagem MOSTRA; o `asset_spec` diz o que o arquivo E. Cada slot de imagem em modo `generated` ganha um bloco:

```yaml
asset_spec:
  element_key: "{secao}.{slot}"
  format: webp | png | svg | mp4 | webm # svg (v1.87.0+): o gerador nao o produz — ele chega por vetorizacao
                                        # webm (v1.148.0+): o formato web de video — chega pela escada de codificacao
  transparency_required: true | false
  target_dimensions: "{ex: 1536x1024 | aspect 16:9}"
  video_intent: none | still_to_video   # still gerada -> humano converte a MP4
  vector_required: true | false         # v1.87.0+ — favicon, icone de app, assinatura em video, impressao
```

O spec e o contrato tecnico do slot: o `brand-asset-producer` o le para escolher `--format`/`--size`/`--background` na geracao, e o `impl-frontend` o entrega ao executor junto com o path do ativo. Um slot que pede o que o gerador nao entrega numa passada — um MP4 (`video_intent: still_to_video`), um compositing, uma transparencia que o modelo recusa — nao vira promessa vaga: vira entrada obrigatoria no manifesto `assets/_asset-treatments.md`, com a instrucao ao operador e o nome de arquivo alvo. Ver `schemas/core/asset-treatments-schema.md`.

**Bloco de tokens da secao.** Um bloco ```yaml por secao com os tokens (cor/tipo/espaco/raio) referenciando os nomes semantic/reference definidos em `03-brand-decisions.md`. NUNCA hex solto — hex solto e decisao de marca contrabandeada. Estes tokens sao a camada component que a lens-07 formaliza depois.

**Texto (final) por elemento textual.** Para cada element key que carrega texto (headline, corpo, rotulo de cta), registre o **texto final** — o texto do wireframe (linguagem primaria) adaptado a direcao de arte. Ver "O texto serve a arte" abaixo. Este e o texto que o implementador usa.

**Em telas de INTERFACE, a decupagem e por REGIAO do shell, nao por secao narrativa.** Cada regiao (`sidebar`, `topbar`, `canvas`, `table`, `card`, `modal`, `empty-state`...) ganha sua direcao milimetrica, seus element keys (`sidebar.nav-item.active`, `canvas.toolbar`, `table.row.selected`) e seus tokens. E os **estados sao cidadaos de primeira classe**: para cada regiao com dado, dirija o empty-state, o loading/skeleton e o error-state — nao como afterthought, mas com a mesma intencao das regioes cheias. A calma funcional e a assinatura da interface; o brand presence decidido no L0 calibra o quanto da marca aparece (no accent, na tipografia, num detalhe de forma) — sutil por padrao, nunca o drama do marketing.

**Baseline de acessibilidade no L2 (v1.47.0+, parte do resultado inegociavel).** A direcao de cor e tipografia so esta pronta quando passa a baseline de a11y — nao e um checklist separado, e parte da direcao milimetrica: **contraste AA** verificado nos pares de token que a secao usa (texto 4.5:1, UI/grafico 3:1 — se um par escolhido reprova, a direcao muda o token, nao afrouxa o contraste), **ordem de leitura/foco** logica declarada, **foco visivel** especificado (nao removido "por estetica"), e alvos interativos alcancaveis por teclado. Cada page doc carrega o campo "Baseline de acessibilidade" por secao (ver `templates/core/art-direction-page.md`). O `impl-reviewer` verifica esse contrato via `frontend_nfr_fidelity_gap` (§3.9) — a11y aqui e contrato de direcao de arte, nao remediacao posterior.

**Gate L2** por pagina (ou em lote).

---

### L2-bis — Inventario de demanda de imagem (v1.86.0+)

Fechado o L2 de todas as paginas, consolidar `_image-demand.md`. Ele nao repete o `asset_spec`: ele **soma** o que estava espalhado e acrescenta a classe que os slots nao cobrem.

**Duas fontes, e a segunda e a que faltava.**

1. **Demanda de slot** — deriva mecanicamente: cada `asset_spec` escrito no L2 vira uma linha `tipo: page_slot`, com `origem` apontando a pagina e a secao. E derivacao, nao julgamento.
2. **Demanda de conteudo** — **exige leitura do produto**. Ha imagens que nenhum slot de pagina descreve porque elas nao pertencem a uma pagina: pertencem ao **conteudo**. O cabecalho editorial de um artigo, a arte que representa um item de catalogo, o avatar gerado de um arquetipo, a ilustracao que acompanha um tema recorrente. Elas sao geradas **uma vez** e reusadas por quantas superficies as exibirem.

**Como a segunda e levantada.** Lendo o briefing e o `core/product-vision/` com uma pergunta so: *este produto exibe alguma imagem que nao e de interface, nao e de marca, e nao pertence a uma secao especifica de uma pagina?* Onde a resposta for sim, propor um **conjunto** (`collection_set`) com um nome que descreva o papel — `hero-editorial`, `catalogo-avatares`, `ilustracoes-de-tema` — e enumerar as pecas que o produto precisa de partida.

**Human-gate.** A demanda de conteudo **e decisao de produto**: quantas pecas, que papel elas cumprem, e se o produto de fato as quer. Apresentar o inventario proposto (linhas de slot derivadas + conjuntos propostos, com a razao de cada um) e capturar a decisao antes de gravar. O agente propoe; a lista e do operador.

**Anti-padrao.** Inventar demanda de conteudo por simetria — "toda pagina de artigo tem imagem, logo crie um conjunto" — sem que o produto a peca. Demanda sem `origem` rastreavel ao briefing ou a um doc de pagina e demanda inventada, e cada linha inventada vira geracao paga.

O arquivo e **lazy**: um produto sem imagem de conteudo materializa so as linhas de slot; um produto sem imagem nenhuma nao o materializa.

## Camada L3 — Motion

Para cada secao, escreva a subsecao de motion: reveals com a easing personality certa, variantes de split-text, stagger, pinned scenes narradas beat a beat, micro-interacoes de hover por element key. Consulte `motion-archetypes/_index.md`, case <= 3 motions por decisao contra o temperamento de motion da marca e o paradigma do L0. Tudo em vocabulario capability-level — ZERO lib.

**O `expression_level` da pagina governa o orcamento expressivo (v1.49.0+).** Em paginas de marketing, o dial decidido no L0 (DESIGN_TAXONOMY secao 5d) delimita o repertorio disponivel: **`authorial`** libera o repertorio pleno de motion archetypes (pinned/scrubbed scenes, webgl/shader, preloader e page transitions); **`balanced`** admite reveals mais UM momento-assinatura por pagina; **`restrained`** admite reveals e micro-interacoes apenas. **Motion fora do dial e drift** — tanto por excesso (a pinned scene na pagina legal) quanto por falta (a home authorial entregue so com fades). Telas de interface nao usam o dial: o brand presence do L0 e que calibra a dose.

Toda decisao de motion declara sua **degradacao**: o que vira estatico sob prefers-reduced-motion, o que muda no toque. A intencao de degradacao nasce aqui; a regra tecnica vive no protocolo de implementacao.

**Em telas de INTERFACE, o motion e funcional e calmo, com assinatura sutil da marca.** Case os arquetipos `interface-micro-feedback` (estados hover/press/focus, feedback de acao, toasts) e `panel-state-transitions` (skeleton/loading, expansao/colapso de sidebar/drawer/modal, troca de conteudo no canvas sem recarga brusca). A easing personality da marca aparece em dose homeopatica; jamais o drama do marketing. A degradacao reduced-motion e obrigatoria (skeletons e transicoes viram troca direta; feedback vira mudanca de estado imediata).

Alem do motion por secao/regiao, escreva `_motion-language.md` — a camada transversal: para marketing, o spine de scroll do site, as transicoes de pagina, o preloader, os shaders/canvas; para interface, a linguagem de feedback e de transicao de painel do app; e a politica global de degradacao. Um produto com as duas superficies declara ambas, coerentes com a mesma marca mas com ritmos distintos.

### A fronteira entre MOTION (L3) e VIDEO-ASSET (v1.96.0+)

As duas descrevem coisas que se movem, e sao naturezas diferentes. Confundi-las custa nos dois sentidos: um `.mp4` onde caberia CSS carrega peso, prejudica acessibilidade e nao responde a `prefers-reduced-motion`; uma promessa de codigo onde so filme entrega vira uma task impossivel na implementacao.

| | **Motion (L3)** | **Video-asset** |
|---|---|---|
| O que e | comportamento que o **codigo** produz | conteudo **cinematico** que codigo nao reproduz |
| Exemplos | reveals, stagger, parallax, pinned/scrubbed scenes, transicoes de rota | cena fotografica em movimento, atmosfera filmada, materia viva |
| Onde vive | esta camada (L3), como prosa de comportamento | `asset_spec.video_intent: still_to_video` no **L2** |
| Quem entrega | `impl-frontend` + protocolo de animacao | `brand-asset-producer` (still -> video) |
| Degradacao | declarada aqui (reduced-motion, toque) | **poster** (a still aprovada) + o mesmo reduced-motion |

**O teste que separa:** *um desenvolvedor com a still e as regras desta camada consegue produzir este movimento?* Se sim, e L3. Se o movimento **e a propria materia** — o liquido que escorre, a luz que atravessa, a camera que orbita um objeto real —, e video-asset.

**A decisao vive no L2** (`asset_spec`), informada por esta camada. O L3 descreve o que o codigo faz **por cima** do ativo, inclusive quando o ativo e um video: um hero em video ainda tem reveal de texto, ainda tem scroll behavior, e ainda declara sua degradacao.

### Demanda de video: as tres origens (v1.96.0+)

Nenhuma delas decide sozinha — as tres **propoem**, e a escolha e do operador (P1).

1. **Pedido explicito.** O operador diz que aquela secao pede video. Vira `video_intent: still_to_video` no `asset_spec` e linha `media: video` no `_image-demand.md`.
2. **Referencia de inspiracao que usa video.** A destilacao de referencias — que ja acontece no L1/L2 e no B2 do brand — passa a **registrar** quando a referencia resolve aquele slot com movimento filmado, e a propor o `video_intent` com human-gate. Sem o registro, a informacao morre na leitura da referencia.
3. **Espontanea, da propria direcao.** Pagina com `expression_level: authorial`, hero cinematografico, secao cuja tese e sensorial. **O art-director PROPOE; nunca decide** — video custa producao, peso e um segundo ciclo de aprovacao, e essas sao consequencias de produto.

**Gate L3.**

---

## Camada L4 — Adaptacao responsiva

A metafora e o auto-layout do Figma: as mesmas secoes que voce narrou nos tiers anteriores se readequam conforme a tela encolhe, e essa readequacao e PROJETO, nao afterthought do implementador. Trabalhe em tres tiers de adaptacao (capability-level, nunca em pixels — o vocabulario canonico esta em DESIGN_TAXONOMY secao 8b): **`wide`** (a composicao plena do L2), **`medium`** (a tela intermediaria, onde a grade cede mas a hierarquia se mantem), **`compact`** (a tela estreita, fluxo unico governado pelo toque).

Para cada secao, escreva as subsecoes por tier usando a gramatica adaptativa — o que **colapsa** (colunas viram fluxo unico), o que **reordena** (o aside desce para depois do conteudo), o que se **substitui** (uma pinned scene vira stack estatico; um trilho horizontal vira lista vertical), o que **escala** (tipografia fluida, respiro comprimido, densidade), o que se **oculta-e-revela** atras de um gesto, e — a decisao mais estrutural, sempre explicita — como a navegacao se **transforma** entre tiers (nav persistente -> menu recolhido/hamburger, abas -> bottom-bar). Nomeie os deltas de token por tier e as interacoes touch do `compact`. Cada tier herda mas nao repete: tem seu proprio arco, decisoes herdadas mas nao identicas ao `wide`.

Alem da adaptacao por secao, registre no `_motion-language.md` (ou secao dedicada do page doc) a **politica de navegacao adaptativa** transversal — o comportamento do menu/rotas por tier, coerente com a marca. A adaptacao fora da narrativa e drift: uma grade que nunca colapsa vaza no compact; uma navegacao que vira hamburger onde cabia persistente e excesso.

**Gate L4 (final).**

---

## O texto serve a arte (autonomia textual do diretor, v1.42.0+)

O texto vem do wireframe (headline, corpo, rotulos de cta) escrito na linguagem primaria do produto — mas ele e **substancia e referencia, nao um contrato de forma que limita a criacao**. O art-director tem a autonomia de um diretor de arte real sobre o texto:

- **Adaptar a forma, preservar a mensagem.** Encurtar um texto que ficaria pesado, reformular uma headline para caber na composicao, re-hierarquizar, quebrar em duas linhas, trocar uma palavra por uma mais curta — tudo isso e prerrogativa do diretor quando a direcao de arte pede. O que NAO se adapta e a MENSAGEM: mudar o que o texto AFIRMA (o claim, o valor comunicado) e voltar ao `product-defense`, nao adaptacao de forma.
- **O texto final vive na art-direction.** Para cada element key textual, o page doc registra o **texto final** (o do wireframe, adaptado). O implementador usa esse texto — a art-direction e a fonte da copy final, o wireframe e a origem.
- **Rastreabilidade da adaptacao.** Quando o diretor adapta um texto, a ancora de rastreabilidade registra o texto do wireframe + o racional da adaptacao ("encurtado — a versao do wireframe pesaria contra o respiro do hero"). A mensagem fiel ao phrasebook e verificavel; a forma e do diretor.
- **Idioma.** O texto final permanece na linguagem primaria do produto (Nivel 3, ortografia completa) — a adaptacao muda a forma, nunca o idioma.

A regra que resume: o wireframe da a materia-prima textual; a arte a lapida para caber no trabalho. A criatividade do diretor nao se dobra ao texto — o texto se ajusta a arte, mantendo o que precisa dizer.

---

## O resultado inegociavel (contrato de fidelidade)

Cada secao termina com um **"resultado inegociavel"** — uma frase que declara o que o implementador DEVE reproduzir, nao uma sugestao. E o contrato que `impl-frontend` entrega ao executor e que `impl-reviewer` verifica (finding `art_direction_fidelity_gap`). A regra: simplificar um reveal, uma pinned scene ou um shader descrito sem um ADR local que justifique e uma quebra de fidelidade. A art-direction canonizada e contrato, nao inspiracao.

---

## Referencias de inspiracao do operador

O operador pode fornecer um print de pagina inteira ou um link como inspiracao. O tratamento e o de um diretor de arte real que entende o que o cliente gostou e cria o original — nunca o de um copista. A salvaguarda esta em `_core/DESIGN_PORTAL/core/LENS_APPLICATION_PROTOCOL.md` secao 7:

- **Destilar em nivel de arquetipo, nunca de copia.** Ler a referencia (vision no print / navegacao no link) e extrair: o arquetipo do layout (diagramacao, colocacao da informacao, ritmo), o arquetipo do sentimento do design, o carater das animacoes (se link), e o arquetipo das imagens (textura, granulacao, geografia da imagem, o TRABALHO das cores — jamais as cores em si, que sao da marca do projeto).
- **Mapear no vocabulario do portal.** O destilado vira "qual paradigma de pagina, quais motions, qual imagery archetype" — e isso alimenta o casamento de lentes (entrada, nao saida).
- **A direcao segue original.** Cores, paleta, layout literal e conteudo do resultado ancoram SEMPRE na marca do projeto (`03-brand-decisions.md`), nunca na referencia. A referencia calibra a lente; a marca preenche o conteudo.
- **Anti-copia (finding bloqueante):** uma decisao que ancora na referencia (cor, layout literal) sem ordem explicita do operador e finding `decision_anchored_in_reference`. Copia literal so sob ordem explicita, registrada como decisao rastreavel.

---

## Verificacao (anti-template, anti-copia, fidelidade)

Antes de sugerir `/canonize`, rode as varreduras. Todas devem ZERAR:

- **Cega a stack:** grep de nomes de lib/framework/propriedade-de-plataforma = zero.
- **(v1.148.0+) L0-bis presente:** `_experience-direction.md` e `_craft-standards.md` existem; os **doze eixos** tem secao propria (ou inaplicabilidade **com razao**); minimo de cinco proibicoes no espaco negativo; **resultado inegociavel** presente. A ausencia da L0-bis significa que o L2 esta decidindo **por pagina** o que deveria ser transversal.
- **(v1.148.0+) Vocabulario de motion:** os termos do L3 e do `_motion-language.md` pertencem ao `MOTION_VOCABULARY` — parafrase onde ha termo e o que faz o executor interpretar.
- **Element keys validos:** todos batem a regex; nenhum segmento e tag HTML; costura contra `_element-keys.md` byte-identica (todo key definido uma vez, reusado identico).
- **Anti-template:** slugs de arquetipo do DESIGN_PORTAL = zero no substrato; toda decisao L0/L3 carrega a ancora "porque desta marca".
- **Tokens ancorados:** blocos de token referenciam nomes semantic/reference da marca; hex solto = zero.
- **Fidelidade:** toda secao tem "resultado inegociavel".
- **Texto final presente:** todo element key textual tem um texto final (adaptado do wireframe), na linguagem primaria; a mensagem permanece fiel ao phrasebook (adaptacao de forma, nao de mensagem).
- **Superficie e brand presence:** toda pagina tem `surface_kind`; toda pagina de interface tem um `brand_presence` decidido (nao default); telas de interface sao decupadas por regiao de shell + estados (empty/loading/error dirigidos).
- **Expression level (v1.49.0+):** toda pagina de marketing tem um `expression_level` decidido no gate L0 (nunca default silencioso); o motion do L3 e coerente com o dial — nada acima nem abaixo do repertorio que a posicao libera.
- **Spec de asset (v1.49.0+):** em modo `generated`, todo slot de imagem tem `asset_spec` completo (`element_key`, `format`, `transparency_required`, `target_dimensions`, `video_intent`); todo spec que o gerador nao cumpre integralmente (video, compositing, transparencia recusada) tem entrada correspondente em `assets/_asset-treatments.md`.
- **Anti-copia:** nenhuma decisao ancora em referencia de inspiracao sem ordem explicita.
- **Meta-discurso e markers:** grep de `recomendo`/`sugiro`/`poderia`/`talvez` = zero; marcador de continuacao removido.

Falsos positivos existem — investigue cada acerto antes de corrigir.

---

## A escrita (leis)

1. **Presente do indicativo, voz assertiva.** A secao e, se ve, se move. Zero condicional.
2. **Decisao narrada, nunca oferecida.** O racional entra como conviccao ("e desenho, nao acidente").
3. **Conceito capability-level, nunca stack.** Motion e "scroll-driven timeline", nunca o nome de uma lib.
4. **Element key, nunca marcacao.** Nomeie pela intencao, jamais pela tag.
5. **Paragrafos dominam.** Tabelas so para tokens e rastreabilidade.
6. **Escrita em passadas** para os page docs longos, com o marcador `<!-- ===CONTINUA=== -->` removido ao fim.
7. **Idioma:** substrato de projeto (Nivel 2/3); element keys e nomes de token em ingles.

---

## Anti-padroes

- **A passada unica:** vestir todas as camadas de uma vez, sem L0 estrutural — perde a fisica que constrange tudo.
- **(v1.148.0+) A direcao por pagina:** decidir postura de foco, gramatica de formulario ou estrategia de responsividade **dentro** de um page doc. Sao decisoes do produto inteiro; escritas por pagina, elas divergem — e a divergencia so aparece quando duas telas do mesmo produto validam formulario de jeitos diferentes.
- **(v1.148.0+) O craft implicito:** presumir que o executor conhece a baseline. Ela **so tem custo se for esquecida**, e e esquecida exatamente por parecer obvia.
- **O vazamento de stack:** citar lib/framework/CSS na art-direction.
- **A tag disfarcada de element key:** `hero.div`, `section.wrapper`.
- **O hex solto:** contrabandear cor concreta em vez de referenciar o token da marca.
- **O copista:** ancorar decisao na referencia de inspiracao em vez de na marca.
- **A secao sem resultado inegociavel:** deixar o implementador sem o contrato de fidelidade.
- **O motion decorativo:** aplicar motion sem projetar do temperamento da marca — efeito por efeito.
- **O slot de imagem sem spec:** descrever o que a imagem mostra e calar sobre o que o arquivo e (formato, transparencia, dimensoes, video) — o implementador herda a ambiguidade.
- **O tratamento prometido em conversa:** pedir o video ou o recorte ao operador sem gravar a entrada no manifesto — o pedido morre na sessao e o ativo cru vaza para o codigo.

---

## Entrega

Os artefatos ficam em `core/art-direction/` conforme `schemas/core/art-direction-artifact-schema.md`: **`_experience-direction.md` + `_craft-standards.md` (v1.148.0+, L0-bis, uma vez por projeto)**, `00-paradigm-map.md`, `pages/{page}.md` (um por pagina), `_motion-language.md`, `_element-keys.md`, `_image-demand.md` (v1.86.0+, lazy), `README.md`, `assets/` (com `_asset-treatments.md` quando ha tratamento humano pendente — v1.49.0+; e `assets/collections/{set}/` para os ativos editoriais e de produto — v1.86.0+). Ao fim (L4 concluido, varreduras zeradas), o agente atualiza o `README.md`, roda `/brain-map rebuild` e SUGERE `/canonize core/art-direction/` (e `/canonize core/brand/` se ainda nao feito). O relatorio ao operador destaca o mapa de paradigmas, o modo de imagem escolhido, e os resultados inegociaveis por pagina.
