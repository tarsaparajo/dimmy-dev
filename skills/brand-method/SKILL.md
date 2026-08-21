---
name: brand-method
description: Metodologia canonica da mini-pipeline de construcao de marca (Brand Identity) — a sequencia em camadas B0-B7 que projeta a identidade unica de um projeto atraves de arquetipos-lente, conceito antes de selecao, cada camada com human-gate. v1.147.0+ desmembra o B4 em locks explicitos (B4a tipografia, B4b paleta, B4c demais decisoes) e acrescenta o B7 (voz da marca), a fonte que todo texto downstream consome. Consumida internamente pelo agente brand-designer. Preserva a taxonomia canonica de branding e o contrato anti-template.
non_user_invocable: true
protocol_skill_role: internal_canonical_reference
---

# Brand Method — A Mini-Pipeline de Marca

## O que esta skill produz

A **identidade de marca** de um projeto, materializada em `core/brand/`, construida em camadas: substancia estrategica, bifurcacao de direcao, universo conceitual, briefing de logomarca, concretizacao nomeada, verificacao anti-template e (opcional) brand book. Nao e uma geracao unica — e uma sequencia de decisoes bifurcantes, cada uma aprovada pelo operador antes da proxima.

A barra de qualidade tem dois nomes. O primeiro e **conceito precede selecao**: o carater vem antes da materia; a fonte e o hex sao BUSCADOS para suprir um conceito ja aprovado, nunca escolhidos primeiro. O segundo e **arquetipo e lente, nunca estencil**: a lente da a gramatica, a substancia do briefing da o conteudo — dois projetos na mesma lente divergem. Toda esta skill existe para que a marca resultante seja original, intencional e coerente, mesmo quando o modelo que a opera e modesto.

O trabalho tem oito estagios: **minerar (B0) -> bifurcar (B1) -> universo (B2) -> logo-brief (B3) -> concretizar (B4: B4a tipografia, B4b paleta, B4c o resto) -> ativos (B4.5) -> verificar (B5) -> brand book (B6, opcional) -> voz (B7)**. Os estagios sao sequenciais e cada transicao passa por um gate humano. Pular a bifurcacao (B1) e o erro numero um — sem ela, a marca vira a media de tudo que o arquetipo sugere, em vez de uma direcao escolhida.

> **Onde esta mini-pipeline termina e as outras comecam (v1.147.0+).** O `/brand` entrega a **identidade**: a substancia, a direcao, o universo, a logomarca, as decisoes nomeadas e a voz. A **direcao de arte institucional** (como a marca se comunica visualmente fora do produto), o **sistema de composicao**, a **direcao de imagem** e o **brand book imagetico** sao capacidades irmas da suite `/branding`, com metodos proprios — elas CONSOMEM o que este metodo entrega e nunca o reabrem. A fronteira e limpa: aqui se decide **o que a marca e**; la se decide **como ela se apresenta**.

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

## Estagio B4 — Concretizar (tres locks, v1.147.0+)

Agora, e so agora, a marca ganha materia. Escreva `03-brand-decisions.md` — o unico documento `concretization`, o unico que carrega hex e nome de fonte. A regra de ouro: cada decisao concreta SUPRE um conceito ja aprovado no B2. A busca serve o conceito.

**Ate a v1.146.0 o B4 era um gate unico** — tipografia, paleta, logo, imagem, motion e tokens aprovados numa tacada. Na pratica isso forcava o operador a julgar duas decisoes de natureza muito diferente ao mesmo tempo, e a que perdia era sempre a mesma: **a tipografia, que e a mais dificil de avaliar em abstrato e a mais cara de trocar depois**, porque tudo downstream a herda. O B4 passa a ter tres sub-estagios com locks proprios.

### B4a — Typography Lock

Proponha **2 a 3 familias tipograficas nomeadas** que supram o carater tipografico aprovado no B2. Cada proposta declara: a familia (display e texto — podem ser a mesma com pesos diferentes, e essa e uma decisao), **por que ela supre este carater** (nao "e bonita" — qual atributo do carater ela realiza), a cobertura de pesos e estilos que o projeto exige, o suporte aos locales de `metadata.yaml#product_locales` (uma familia sem os diacriticos do locale primario e uma familia impossivel, e isso se verifica antes de propor), a licenca e o modo de distribuicao, e o comportamento em corpo pequeno.

Cada proposta vem com uma **amostra escrita**: a mesma frase do phrasebook composta nas tres, descrita em prosa (o que muda no ritmo, na cor de mancha, na personalidade).

**Gate G5a (lock):** o operador **trava** a familia. A partir daqui ela nao se reabre sem voltar explicitamente ao B4a — e todo doc downstream a nomeia.

### B4b — Palette Lock

Proponha **2 a 3 realizacoes concretas** do mundo de cor aprovado no B2. Uma realizacao nao e "uma paleta bonita": e um conjunto de cores com papeis (`primary`, `accent`, `neutral` em escala, `support`, mais os semanticos de sucesso/aviso/erro/info quando o produto os exige), cada cor com hex, **e a prova de que ela realiza a relacao conceitual** — se o universo diz "chrome quase ausente e acento explosivo", a realizacao precisa mostrar isso na proporcao de uso, nao so nos valores.

Cada realizacao declara **o contraste dos pares que a marca de fato usa** (texto sobre fundo, acao sobre fundo, texto sobre acao), com o resultado. **Par que reprova o contraste minimo nao entra na proposta** — a direcao muda o token, nunca afrouxa o criterio. E declara o comportamento em tema escuro quando o produto o tera (inversao ou reformulacao — a postura, nao a paleta inteira).

**Gate G5b (lock):** o operador **trava** a paleta.

### B4c — As demais decisoes

Com tipografia e paleta travadas, escreva o resto do `03-brand-decisions.md`: **escala e drama tipografico** (a escala construida sobre a familia travada), **direcao de logo** (a spec concreta decidida no B3), **regras de imagem** (contraste, grain, grading), **temperamento de motion** (a fisica de movimento em uma frase — preview que a art-direction e a direcao institucional herdam), e o **bloco de tokens** reference -> semantic (a base DTCG que a lens-07 formaliza depois).

**Gate G5:** o operador crava o conjunto.

> **Compatibilidade:** `/brand --stage=B4` continua valido e entra no B4a. O documento produzido e o mesmo `03-brand-decisions.md` — os locks sao sub-gates do metodo, nao arquivos novos.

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

## Estagio B7 — A voz da marca (v1.147.0+)

O B2 declarou **voice & tone** como um capitulo do universo conceitual — atributos de voz e variacoes por contexto, em nivel conceitual. Isso bastava enquanto a copy do produto era escrita por uma cadeia so (phrasebook -> wireframe -> art-direction). **Nao basta mais.** Hoje o plugin escreve texto em dezenas de lugares — notificacoes, e-mails transacionais, e-mails de campanha, mensagens de erro, estados vazios, macros de suporte, texto legal, prompts de agentes do produto, descricoes de campo — e cada um deles precisa da mesma voz, escrita por um autor diferente, em momentos diferentes da pipeline.

Um capitulo conceitual dentro de um doc de universo nao sustenta isso. O B7 materializa `04-brand-voice.md`: **o documento operacional que todo autor de texto downstream consome**.

### Os quatro eixos de voz

A voz e declarada em **eixos com posicao**, nao em adjetivos soltos. Adjetivo ("amigavel", "profissional") nao dirige — dois autores o interpretam diferente e ambos acham que acertaram. Eixo com posicao dirige, porque a posicao e comparavel e a extremidade oposta esta nomeada.

| Eixo | Extremos | O que a posicao governa |
|---|---|---|
| **Formalidade** | cerimoniosa ... coloquial | tratamento, contracoes, giria, estrutura da frase |
| **Calor** | reservada ... calorosa | empatia explicita, primeira pessoa, exclamacao, humor |
| **Densidade** | econonima ... expansiva | comprimento da frase, uso de qualificadores, quanta explicacao acompanha uma instrucao |
| **Autoridade** | consultiva ... assertiva | imperativo vs sugestao, hedges, quem carrega a decisao |

Cada eixo recebe uma posicao **e a razao dela**, projetada da substancia (persona de marca do B0, restricoes de tom do product-defense, publico do briefing). Uma posicao sem razao e preferencia; com razao, e decisao.

### Modulacao por canal

A mesma voz muda de **tom** conforme o canal, e o documento declara essa modulacao explicitamente — porque o autor de uma mensagem de erro e o autor de uma campanha nunca sao a mesma pessoa nem o mesmo agente:

| Canal | O que se desloca | Invariante |
|---|---|---|
| Microcopia de interface (rotulo, botao, dica) | densidade ao minimo; autoridade ao imperativo curto | a voz nunca vira generica ("Enviar" pode ser da marca) |
| Mensagem de erro e estado vazio | calor sobe; autoridade vira orientacao; **nunca culpa o usuario, nunca expoe o erro tecnico cru** | diz o que aconteceu, o que fazer agora, e nada mais |
| E-mail transacional | formalidade sobe um passo; densidade media | o assunto e a promessa; o corpo a cumpre |
| E-mail e conteudo de campanha | calor e densidade sobem; autoridade permanece | o espaco negativo do product-defense e inviolavel |
| Notificacao | densidade ao minimo absoluto | uma acao clara; nunca duas |
| Texto legal e institucional | formalidade ao maximo; calor ao minimo | precisao acima de personalidade — **a voz cede** |
| Texto model-facing (prompt, descricao de campo, rubrica) | **a voz nao se aplica** | precisao semantica governa; ver `content-writing-protocol` F2/F3 |

A ultima linha e uma fronteira, nao uma modulacao: **texto lido por um modelo nao carrega voz de marca**. Confundir os dois produz prompts floreados e ambiguos, que e o oposto do que um prompt precisa ser.

### Lexico de voz

Tres listas curtas e operacionais: **palavras que a marca prefere** (com a alternativa que elas substituem), **palavras que a marca evita** (com a razao), e **construcoes proibidas** (o jargao, o superlativo vazio, o hedge que enfraquece). Elas complementam — nunca duplicam — o lexico canonico multilingue do product-defense, que governa **traducao**; este governa **escolha**.

### Pares certo/errado

Minimo de **oito pares**, cobrindo pelo menos quatro canais distintos: a mesma mensagem escrita errado e escrito certo, com uma linha dizendo **qual eixo** o errado violou. E a secao que mais ensina, porque ela e a unica verificavel por leitura direta: um autor novo compara o que escreveu com os pares e se corrige sozinho.

### Fronteira com o product-defense

O `01-defense-core.md` declara **restricoes de tom** e o **espaco negativo** (o que o produto nunca afirma). Este documento **nao os reabre** — ele os operacionaliza. Em divergencia, o product-defense prevalece: ele governa **o que se afirma**; a voz governa **como se diz**.

**Gate G7:** o operador aprova os eixos e a modulacao. **Este gate importa mais do que parece** — a partir dele, toda peca de texto do projeto e escrita ou verificada contra este documento.

### Quem consome

`/content` (todas as familias human-facing), `/interaction-inventory` (o texto rascunhado de toasts, erros e estados), `/offer-design` (as fundacoes de copy da oferta), `wireframe-extractor` e `art-director` (o texto real e o texto final), `impl-executor`/`impl-backend`/`impl-frontend` via `content-writing-protocol`, e `impl-reviewer` (`content_fidelity_gap`).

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
- **O lock adiado (v1.147.0+):** aprovar tipografia e paleta na mesma tacada com o resto do B4. A tipografia e a decisao mais cara de reverter — tudo downstream a herda — e a mais dificil de julgar quando vem embrulhada com outras cinco.
- **A voz em adjetivos (v1.147.0+):** declarar a voz como lista de adjetivos ('amigavel, profissional, claro') em vez de eixos com posicao e razao. Adjetivo nao dirige: dois autores o interpretam diferente e os dois acham que acertaram.
- **A voz aplicada ao model-facing (v1.147.0+):** floreiar um system prompt ou uma descricao de campo com a personalidade da marca. Texto lido por modelo pede precisao, nao carater.

---

## Entrega

Os artefatos ficam em `core/brand/` conforme `schemas/core/brand-artifact-schema.md`. Ao fim (B5 sem findings bloqueantes), o agente atualiza o `README.md` do tema (estado da pipeline), roda `/brain-map rebuild` e SUGERE (nunca auto-roda) `/canonize core/brand/`. **(v1.147.0+)** o B7 materializa `04-brand-voice.md` e pode ser rodado isoladamente via `/brand-voice`; a suite `/branding` orquestra os estagios e as capacidades irmas. O relatorio ao operador destaca: a direcao escolhida no B1 e por que; as decisoes de dono tomadas em cada gate; e o que foi elevado alem do briefing.
