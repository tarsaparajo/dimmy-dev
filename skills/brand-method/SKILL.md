---
name: brand-method
description: Metodologia canonica da mini-pipeline de construcao de marca (Brand Identity) — a sequencia em camadas B0-B6 que projeta a identidade unica de um projeto atraves de arquetipos-lente, conceito antes de selecao, cada camada com human-gate. Consumida internamente pelo agente brand-designer. Preserva a taxonomia canonica de branding e o contrato anti-template.
non_user_invocable: true
protocol_skill_role: internal_canonical_reference
---

# Brand Method — A Mini-Pipeline de Marca

## O que esta skill produz

A **identidade de marca** de um projeto, materializada em `core/brand/`, construida em camadas: substancia estrategica, bifurcacao de direcao, universo conceitual, briefing de logomarca, concretizacao nomeada, verificacao anti-template e (opcional) brand book. Nao e uma geracao unica — e uma sequencia de decisoes bifurcantes, cada uma aprovada pelo operador antes da proxima.

A barra de qualidade tem dois nomes. O primeiro e **conceito precede selecao**: o carater vem antes da materia; a fonte e o hex sao BUSCADOS para suprir um conceito ja aprovado, nunca escolhidos primeiro. O segundo e **arquetipo e lente, nunca estencil**: a lente da a gramatica, a substancia do briefing da o conteudo — dois projetos na mesma lente divergem. Toda esta skill existe para que a marca resultante seja original, intencional e coerente, mesmo quando o modelo que a opera e modesto.

O trabalho tem sete estagios: **minerar (B0) -> bifurcar (B1) -> universo (B2) -> logo-brief (B3) -> concretizar (B4) -> verificar (B5) -> brand book (B6, opcional)**. Os estagios sao sequenciais e cada transicao passa por um gate humano. Pular a bifurcacao (B1) e o erro numero um — sem ela, a marca vira a media de tudo que o arquetipo sugere, em vez de uma direcao escolhida.

O portal de arquetipos e `_core/DESIGN_PORTAL/` — consultado sempre via o mecanismo descriptor-index (ler o `_index.md` da familia, casar <= 3 arquetipos, carregar so os casados). O metodo de projecao e a garantia anti-template vivem em `_core/DESIGN_PORTAL/core/LENS_APPLICATION_PROTOCOL.md`, lido na integra antes de projetar. O vocabulario e `_core/DESIGN_PORTAL/core/DESIGN_TAXONOMY.md`.

---

## Contrato de invocacao

O agente `brand-designer` chega com: o briefing do projeto; `core/product-defense/` (quando existe — a substancia argumentativa e o phrasebook); `core/product-vision/` (quando existe); `metadata.yaml#product_locales`; e o estagio-alvo (fluxo completo B0->B6, ou reentrada `--stage=BN`). As decisoes de dono de cada gate sao resolvidas COM o operador antes de a camada seguinte comecar — nenhuma decisao de marca fica em aberto no substrato.

Pre-condicao suave: se `core/product-defense/` esta ausente, avise que a marca ficara sem o lastro argumentativo/verbal e recomende `/product-defense` antes; prossiga com `--force` usando so o briefing.

---

## Estagio B0 — Minerar a marca

Destile do briefing (+ product-defense + product-vision) a **substancia estrategica** da marca. Tres camadas, todas obrigatorias, escritas em `00-brand-brief.md`:

**Valores, publico, postura.** Quem a marca serve, contra quem compete, que postura assume (desafiante, lider, especialista, insurgente). Cada afirmacao ancora num trecho literal do briefing.

**Arquetipo de marca (persona).** O padrao de personalidade que a marca performa — o sabio, o explorador, o criador, o cuidador, o fora-da-lei, o mago, o heroi. Este e o arquetipo de PERSONALIDADE (informa tom e comportamento), distinto das lentes VISUAIS do portal (que informam forma). A persona sai da substancia, nao de preferencia estetica.

**Big idea e posicao no espectro.** A ideia organizadora unica que amarrara nome, visual, voz e comportamento — uma ou mais candidatas. E a posicao-alvo no espectro de expressividade (restrained ... maximal), com as dimensoes que contrastam deliberadamente declaradas.

**Gate G1:** o operador crava a substancia — arquetipo de persona, big idea, posicao no espectro. Esta e a fundacao; tudo downstream a herda.

---

## Estagio B1 — Bifurcar a direcao

Aqui a marca ganha alma, e aqui mora o erro mais comum (pular direto para o universo). Consulte `brand-archetypes/_index.md`, case 2 a 3 lentes contra a substancia do B0, carregue so as casadas. Projete cada lente casada em um **direction card** nomeado — um mundo de marca distinto, com um nome proprio, um temperamento de cor, um carater tipografico, um temperamento imagetico e uma expressividade.

A regra que separa este estagio de um leque covarde: os direction cards sao **mundos distintos, nunca opcoes A/B do mesmo mundo**. Dois cards que diferem so no tom de uma cor sao um card so mal fatiado. Cada card projeta a MESMA substancia por uma gramatica diferente — e por isso soam como marcas diferentes que poderiam servir ao mesmo projeto.

**Gate G2 (bifurcante):** o operador escolhe UMA direcao (ou um hibrido com dominante declarada), com racional registrado. A direcao vencedora e o unico caminho daqui pra frente; as outras sao arquivadas no raciocinio, nao no substrato.

---

## Estagio B2 — Universo conceitual da marca

Com a direcao escolhida, carregue o(s) arquivo(s) de arquetipo casado(s) na integra e escreva `01-brand-universe.md` — o universo conceitual, ainda SEM hex e SEM nome de fonte. Escrito em passadas (Fase de escrita, abaixo). Capitulos:

**Conceito imagetico e tratamento fotografico** — que mundo de imagem a marca habita, que verdade as imagens contam, como a luz e a textura se comportam. Consulte `imagery-archetypes/_index.md` para casar a lente imagetica. Este capitulo alimenta o image-prompt-craft e a art-direction.

**Conceito de logo** — a direcao da logomarca em nivel conceitual (que tipo no espectro de marcas, que sentimento). O detalhe operacional vai para o B3.

**Mundo de cor** — relacoes, temperatura e papeis das cores, SEM hex. "Chrome quase ausente; cor pontual e explosiva na ilustracao." A concretizacao (hex) e o B4.

**Carater tipografico** — voz, contraste, ritmo, drama de escala, SEM nome de fonte. "Display condensado e monumental; texto de leitura calmo." As fontes nomeadas sao o B4.

**Voice & tone** — atributos de voz operacionalizaveis, variacoes por contexto, amarrados ao phrasebook do product-defense.

**Gate G3:** o operador aprova o universo conceitual. Se pedir ajuste, ajuste dentro da direcao escolhida (nao reabra a bifurcacao sem voltar ao B1 explicitamente).

---

## Estagio B3 — Briefing de logomarca

A logomarca merece atencao propria e um gate no meio do processo — porque e a decisao de identidade mais permanente e a que mais depende de preferencia humana. Consulte `logo-archetypes/_index.md`, case a lente pelo universo do B2 e escreva `02-logo-brief.md`.

Este estagio tem um **gate interativo** distinto: antes de fixar o brief, capture as preferencias do operador — o tipo de marca no espectro (wordmark ... dinamica), os sentimentos que ele quer/evita, referencias de gosto (destiladas em arquetipo, nunca copia literal), os contextos de uso que importam (favicon, app icon, assinatura em video, impressao, escala minima), e o que a marca NAO pode ser. O brief resultante fica pronto para execucao (por um designer ou por geracao).

**Gate G4 (interativo):** preferencias capturadas + brief aprovado. Este e o unico estagio cujo gate CAPTURA input do operador no meio (nao so aprova) — a logomarca e decisao demais para inferir.

---

## Estagio B4 — Concretizar

Agora, e so agora, a marca ganha materia. Escreva `03-brand-decisions.md` — o unico documento `concretization`, o unico que carrega hex e nome de fonte. A regra de ouro: cada decisao concreta SUPRE um conceito ja aprovado no B2. A busca serve o conceito.

**Paleta** — cada cor com papel (primary/accent/neutral/support), hex e regra de uso; a cor REALIZA a temperatura e a relacao do mundo de cor conceitual. **Tipografia** — fontes nomeadas (a busca que supre o carater tipografico) + fallbacks + escala e drama. **Direcao de logo** — a spec concreta decidida no B3. **Regras de imagem** — contraste, grain, grading. **Temperamento de motion** — a fisica de movimento em uma frase (preview que a art-direction herda). E o **bloco de tokens** reference -> semantic (a base DTCG que a lens-07 formaliza depois).

**Gate G5:** o operador crava as decisoes nomeadas.

---

## Estagio B4.5 — Producao de ativos (v1.87.0+)

O B4 decide a marca; o B6 monta o brand book. **Entre os dois falta o estagio que produz o ativo utilizavel** — e sem ele todo projeto que roda `/brand` ate o fim descobre no `impl-frontend` que a marca nao tem arquivo que sirva.

Sete passos. Eles valem para **todo projeto cuja marca tem icone**.

1. **Separar o icone da assinatura como ativos distintos.** O simbolo isolado e o que vive no favicon, no icone de aplicativo e no selo de notificacao — contextos em que a palavra **nao cabe**. Um lockup do qual nunca se extraiu o simbolo deixa esses tres contextos sem ativo.
2. **Reisolar A PARTIR da geracao escolhida**, passando-a como `--input-references` — nunca regerar do prompt. Sem referencia, o "icone isolado" e um **redesenho**, e a geometria diverge da marca aprovada. (E o passo que so passou a existir na v1.86.0, quando a flag entrou.)
3. **Recortar na caixa da tinta antes de tracar.** O vetorizador herda a **moldura do raster**, nao a extensao da marca. Um SVG com margem arbitraria embutida nao compoe: nao da para alinhar simbolo e palavra por altura, nem calcular area de protecao. Recortado, o `viewBox` **e** a marca, e a composicao vira aritmetica.
4. **Tracar.** Para arte bilevel plana — que e o que uma logomarca e — um tracador de bitmap resolve com qualidade de producao. Ordem de grandeza medida: um PNG de centenas de kB vira um SVG de **~1 kB com um unico path**, com contadores e cantos preservados.
5. **Compor os lockups em espaco vetorial**, a partir do simbolo e da palavra, com as proporcoes declaradas **em unidades de altura de simbolo**. Tracar um lockup ja rasterizado herda irregularidade de canto e impede ajustar o respiro depois.
6. **Emitir com `fill="currentColor"`**, para que positivo e negativo sejam **o mesmo arquivo** — o que a doutrina de marca ja pede e o formato raster torna impossivel.
7. **Declarar o caminho de volta.** O tratamento acontece fora da maquina: entrada `vectorization` no `_asset-treatments.md`, e no retorno o agente re-verifica com as duas pernas (metadata *mais* leitura visual) e **troca o ativo de registro** — o SVG passa a ser a verdade, o PNG vira proveniencia.

**Gate G5.5:** o operador aprova os ativos produzidos (simbolo, assinatura, lockups) antes do brand book.

**Escopo.** O estagio e **condicional**: marca sem icone (so tipografica) pula os passos 1-3 e 5. O que nao e condicional e a pergunta — *este ativo precisa de curva?* —, respondida no `vector_required` do `asset_spec`.

---

## Estagio B5 — Verificar (anti-template)

Rode `_core/DESIGN_PORTAL/core/LENS_APPLICATION_PROTOCOL.md` secao 5 e escreva `_verification.md`. Mecanica primeiro, editorial depois. Todas as varreduras devem ZERAR:

- **Vazamento de slug de arquetipo:** grep dos slugs/rotulos de arquetipo do DESIGN_PORTAL no substrato de `core/brand/` = zero. O usuario ve a marca projetada, nunca a mecanica da lente.
- **Meta-discurso:** grep de `recomendo`, `sugiro`, `poderia`, `talvez`, `uma opcao`, `depende de` = zero. Decisao narrada, nunca oferecida. (Cuidado com falsos positivos — investigue cada acerto.) **(v1.87.0+)** o proprio `_verification.md` esta **fora do escopo** desta varredura: ele existe para relata-la, e relatar exige nomear os termos. A exclusao e declarada numa linha dentro do proprio documento — ver `LENS_APPLICATION_PROTOCOL` §5.
- **Conceito precede selecao:** os docs `conceptual` (00-02) nao carregam hex nem nome de fonte; o `03` esta ancorado no universo `01`.
- **Costura:** nomes conceituais de cor + enums identicos em todas as ocorrencias.
- **Markers orfaos:** o marcador de continuacao nao sobrou.

E as auditorias:

- **Rastreabilidade:** cada decisao maior de cada doc aponta para a ancora literal da substancia (briefing / product-defense / brand-brief) — nunca para a lente. Decisao ancorada na lente e finding bloqueante.
- **Briefing:** todo pedido explicito do briefing sobre marca/identidade foi elevado.
- **Teste dos dois projetos:** a tabela de rastreabilidade prova que este resultado nasceu DESTA substancia — se fosse intercambiavel com outro projeto na mesma lente, a projecao falhou.

Findings bloqueantes impedem a sugestao de `/canonize`.

---

## Estagio B6 — Brand book (opcional)

Quando o operador quer o brand book, componha `brand-book/` — capitulos .md que apresentam a marca (universo, logo, cor, tipografia, imagem, voz, aplicacoes) referenciando os ativos gerados em `assets/`. As imagens do brand book sao geradas via `/brand-assets` (sub-passo `brand-asset-producer` + `image-prompt-craft` + loop de QA com vision). Gate G6 (opt-in).

---

## A escrita (leis)

As decisoes de marca sao escritas com as leis da narrativa de produto, adaptadas:

1. **Presente do indicativo, voz assertiva.** A marca e, fala, sente. Zero condicional.
2. **Decisao narrada, nunca oferecida.** Nenhuma alternativa em aberto no substrato; o racional entra como conviccao ("e desenho, nao acidente"), nao como comparacao.
3. **Conceito antes de selecao.** Ate o B3, zero hex e zero nome de fonte — so carater e relacao.
4. **Paragrafos dominam.** Tabelas so para conjuntos fechados (paleta, tokens) e para a rastreabilidade.
5. **Espaco negativo.** Declare o que a marca NUNCA e (no logo-brief e no universo) — as proibicoes dao carater.
6. **Escrita em passadas** para os docs longos (universo, decisoes): primeiro `Write`, depois `Edit`, com o marcador unico de continuacao `<!-- ===CONTINUA=== -->` removido ao fim.
7. **Idioma:** o substrato de marca e conteudo de projeto (Nivel 2/3 — com acentos no idioma do operador/locale); nomes tecnicos de token permanecem em ingles.

---

## Anti-padroes

- **A geracao unica:** despejar marca inteira num passo, sem bifurcacao, sem gates — vira a media do arquetipo, nao uma direcao.
- **O leque covarde (B1 mal feito):** direction cards que sao o mesmo mundo com cores trocadas.
- **A selecao antes do conceito:** escolher a fonte porque e bonita/disponivel e justificar depois — design de disponibilidade.
- **O estencil:** aplicar o arquetipo como template; resultado intercambiavel entre projetos.
- **O hex conceitual:** contrabandear cor/fonte concreta para um doc conceitual (B0-B3).
- **A logomarca inferida:** fixar o logo sem capturar a preferencia do operador no B3.
- **A rastreabilidade decorativa:** tabela de rastreabilidade que ancora na lente, nao na substancia.

---

## Entrega

Os artefatos ficam em `core/brand/` conforme `schemas/core/brand-artifact-schema.md`. Ao fim (B5 sem findings bloqueantes), o agente atualiza o `README.md` do tema (estado da pipeline), roda `/brain-map rebuild` e SUGERE (nunca auto-roda) `/canonize core/brand/`. O relatorio ao operador destaca: a direcao escolhida no B1 e por que; as decisoes de dono tomadas em cada gate; e o que foi elevado alem do briefing.
