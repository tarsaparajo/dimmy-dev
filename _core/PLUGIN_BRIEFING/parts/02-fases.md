---
parent: _core/PLUGIN_BRIEFING.md
split_axis: parts
discriminator: 02-fases
cohesive_set_id: cs-plugin-briefing
must_read_together_with:
  - _core/PLUGIN_BRIEFING.md
  - _core/PLUGIN_BRIEFING/parts/01-fundacao.md
  - _core/PLUGIN_BRIEFING/parts/02-fases.md
  - _core/PLUGIN_BRIEFING/parts/03-qualidade-e-tracks.md
  - _core/PLUGIN_BRIEFING/parts/04-grafo-e-formato.md
  - _core/PLUGIN_BRIEFING/parts/05-operacao-e-meta.md
reading_contract: fragment_of_cohesive_set
---

> **AVISO — Este arquivo e fragmento.** Este e o fragmento `02-fases` do conjunto coeso `cs-plugin-briefing`. Lido isolado, ele e narrativa parcial. O conjunto coeso completo cobre: identidade e visao geral (`01-fundacao.md`), fases da pipeline (este arquivo), qualidade e tracks (`03-qualidade-e-tracks.md`), grafo de documentacao e formato (`04-grafo-e-formato.md`), operacao e meta (`05-operacao-e-meta.md`). Para auto-melhoria, plugin-coherence-check ou contexto de sistema, ler o conjunto coeso completo via `/brain-query cohesive PLUGIN_BRIEFING`. Indice em `_core/PLUGIN_BRIEFING.md`.

# Fases do Plugin

A pipeline opera em fases sequenciais com **fluxo bidirecional** — cada fase pode devolver a anterior ao detectar lacuna. As fases sao: **Briefing → Modelagem (9 ondas + 2 gates + Fase 2) → Especificacao Executavel → Implementacao → Evolucao**.

## Fase de Briefing

Captura iterativa do produto em linguagem natural. O usuario descreve em texto livre o que quer construir. O plugin estrutura essa entrada em um **documento narrativo emergente**: a topologia de titulos e subtitulos do briefing **emerge do conteudo dito pelo usuario**, nao de um esqueleto fixo. A capacidade de captura decompoe a fala do usuario em **eixos semanticos** (dominio, atores, jornadas, modelos de receita, restricoes, oportunidades, posicionamento, riscos, compliance, integracoes, qualquer outro eixo emergente) e roteia cada fragmento para um titulo `##` ou subtitulo `###` existente — ou cria um novo titulo descritivo quando o eixo e novo. Cada projeto cresce com topologia propria. Nao ha esqueleto de "secao 1, secao 2"; ha titulos descritivos que refletem o que o produto e.

O briefing e **prosa narrativa em portugues, agnostica de stack**: paragrafos densos que descrevem o produto, suas pessoas, seus fluxos, suas regras e suas amarras. Tres formas sao **proibidas no corpo do briefing**: blocos de codigo de qualquer linguagem (mesmo trechos curtos de SQL, JSON, Python, YAML — codigo so existe na fase de modelagem); listas com marcadores como forma primaria de exposicao (listas pontuais sao admissiveis para enumerar atores ou superficies, nunca como espinha de uma secao); numeracao posicional em titulos (`## 1. Visao`, `## Secao 2`). Quando o usuario injeta codigo na fala, a capacidade de captura **transforma esse codigo em prosa descritiva** — o que aquele trecho de SQL define vira paragrafo que descreve a entidade, suas relacoes e suas regras de negocio.

Capacidades dedicadas:

- **Captura.** Recebe input do usuario, decompoe em eixos semanticos, identifica titulos existentes que comportam cada fragmento ou cria novos titulos descritivos quando o eixo e novo, expande o briefing existente sem destruir conteudo anterior, transforma codigo em prosa quando aplicavel. **Opera em Glossary-Driven Development (v1.14.0+):** reconhece, aplica e reusa vocabulario canonico (glossario taxonomico + taxonomia de abstracao) como ubiquitous language emergente em negrito, consistentemente entre iteracoes.
- **Foresight.** Sugere expansoes do briefing — perguntas que o usuario provavelmente nao pensou, areas pouco cobertas, oportunidades adjacentes. Sugestoes aceitas passam pela capacidade de captura para roteamento semantico, nao sao escritas diretamente. **Opera em Glossary-Driven Development + apresenta em forma Schema-First Multi-Lente Compacta (v1.14.0+):** cada sugestao e cartao denso schema-first com 2-4 angulos contextuais ao briefing (dominio, ator, fluxo, superficie, risco, oportunidade adjacente, restricao, vocabulario emergente) — baixa verbosidade, forma emergente sob medida.
- **Aprofundamento (v1.48.0+).** Briefing Depth Auditor (`/deepen`) — irma do Foresight e da Cobertura, complementar a ambos. Enquanto o Foresight adiciona o que NAO existe (expansao horizontal/vertical), o Aprofundamento **detalha o que JA existe mas esta opaco/sub-detalhado**: jornadas mencionadas mas nao narradas, regras de dominio vagas, pipelines sem estagios, atores sem fronteira, edge cases silenciosos dentro de fluxos ja declarados e — sobretudo — **decisoes de produto implicitamente abertas** ("vai ser X ou Y?") mais baratas de decidir agora (human-gate) do que descobrir abertas na modelagem. Audita o briefing (+ substratos `core/` canonizados) por **10 Opacity Classes**, produz um mapa de opacidade + decision cards com hard human-gate nos P0 de produto, escreve o detalhamento via a capacidade de captura, e **defere eixos de modelagem ao DAG** (`deferred_axes[]`) sem pre-emptar a lente. Modos `scan` (mapa read-only) e `resolve` (default: mapa -> decisao -> detalhamento -> ingest). Momento canonico: apos a familia transversal (`/security`), antes de `/readiness` (contexto maximo); uma passada `scan` cedo (pos-product-vision) tambem e legitima. Emite finding soft `briefing_depth_gaps_open` (medium, nao-bloqueante) via readiness/radar.
- **Cobertura.** Mapeia o briefing contra as **32 lentes** do **Portal de Modelagem** (fonte canonica v1.13.0+ em `_core/MODELING_PORTAL/core/lens-NN-{slug}/{taxonomy,axis-cross}.md`, estendido em v1.23.0+ com Lente 32 Static Code Quality) e identifica lacunas semanticas — onde o briefing nao tem material para alimentar uma lente especifica. Detecta tambem violacoes do contrato narrativo (codigo embutido, listas dominantes, numeracao posicional, secoes vazias).
- **Resolucao.** Detecta ambiguidades e contradicoes no briefing; oferece resolucao por consulta ao usuario, respeitando a topologia emergente (resolucao nao reorganiza secoes, nao impoe esqueleto, opera sobre o conteudo dos titulos existentes).

A iteracao do briefing fecha quando o usuario sente que tem material suficiente para iniciar a modelagem — geralmente apos varias rodadas. Nao ha quantidade fixa de iteracoes; ha cobertura suficiente avaliada pela capacidade de cobertura.

### Capacidades transversais opt-in no briefing

Além da captura, o plugin oferece **capacidades transversais opcionais** que expandem e endurecem o briefing em camadas antes da modelagem, cada uma materializando um substrato próprio em `core/{tema}/` (verdade empírica complementar, ver Princípio 16). Todas param na materialização e alimentam o briefing por destilação; nenhuma congela decisão — o congelamento é sempre dos gates. São elas: **visão de produto e visão de arquitetura** (documentos narrativos ponta a ponta escritos a partir de um briefing bruto); **decupagem técnica** de uma feature/algoritmo (viabilidade → arquitetura da solução → algoritmo → spec, per-feature) e da **saga cross-componente** de um processo ponta a ponta (componentes, ordem de execução, contratos por fronteira, guards/retry/erro, máquina de estado); a família de postura — **harness cognitivo, planes de integração, dados & analytics, entrega/plataforma e segurança**; o **grupo de Design** (defesa do produto e léxico multilíngue, identidade de marca, wireframes, direção de arte, ativos de imagem); os **loops de crítica e completude** (tribunais de produto e de arquitetura, auditoria de completude); e a **deliberação sob medida** (Council — projeta um conselho de personas-lente para responder a uma solicitação, materializando **rodadas datadas e imutáveis** em `core/council/`). Vários desses substratos, marcados `non_binding_upstream`, são **consumidos pelas lentes da modelagem após canonização** (a defesa e o grupo de Design alimentam as lentes de experiência, UI e conteúdo; a decupagem técnica e a orquestração alimentam as lentes de comportamento, estrutural e orquestração) — a modelagem os **fatia e lapida**, não os obedece cegamente.

Quando o briefing cresce e o arquivo narrativo cruza o limite operacional de leitura coesa, a fragmentacao coesa do briefing entra em cena — descrita em "Fragmentacao Coesa Aplicada ao Briefing" (parte 5).

## Fase de Modelagem

A modelagem ocorre em **9 ondas mais 2 decision gates intermediarios e uma Fase 2 pos-Stack Gate**, totalizando **32 lentes** consolidadas (v1.23.0+). Cada lente cobre uma dimensao do produto (dominio, comportamento, eventos, dados, sistemas, acoplamento, times, integracoes, variabilidade, estrutural, experiencia, superficies, UI macro, componentes, conteudo, orquestracao, harness IA, observabilidade, plataforma, release, custo, testes, evolucao, analytics, suporte, **static code quality**, posicionamento, requisitos, oportunidades, governanca, privacy, riscos).

**Fonte canonica de cada lente (v1.13.0+):** o **Portal de Modelagem** em `_core/MODELING_PORTAL/core/lens-NN-{slug}/`. Cada lente tem dois artefatos canonicos consultaveis: `taxonomy.md` (termos canonicos em ingles + filosofia + heuristicas + bibliografia + ferramentas + anti-padroes + conexoes com outras lentes) e `axis-cross.md` (eixos de decisao + 7 arquetipos canonicos A-G + regras de combinacao invalida R1-RN + heuristicas de calibracao). O substrato legado `_core/MODELING_FRAMEWORK.md` foi deprecated em v1.13.0 (sunset em v2.0.0) — preservado apenas para referencia historica. Os eixos de decisao sao sincronizados bidirecionalmente entre `axis-cross.md` de cada lente e o catalogo consolidado `_core/DECISION_AXES_BY_LENS.md`, seguindo o `_core/PROTOCOLO_SINCRONIA_BIDIRECIONAL_PORTAL_DAG.md`.

**Normalizacao estrutural (v1.13.0+ commit follow-up, estendido v1.23.0):** todas as **32 lentes** do Portal seguem o **Padrao A canonico** com duas tabelas explicitas em cada `axis-cross.md`. Lente 32 Static Code Quality (v1.23.0+) nasce ja em Padrao A canonico com 13 eixos novos espelhados perfeitamente entre Portal e DAG no momento da introducao.

**Refinamento per-plataforma (modo agentico v1.13.0+).** Quando a lente toca superficies especificas (mobile-native, browser-extension, desktop-native, etc.), o agente da lente **gera deltas per-plataforma on-demand no Brain do projeto** (em `{slug}-brain/modeling/wave-N/lens-NN-{slug}/platforms/{plataforma}/{taxonomy,axis-cross}.md`), usando os moldes em `_core/MODELING_PORTAL/platforms/_templates/` como estrutura + heranca canonica explicita do core. Densidade-alvo dos deltas: **15-20kB** (enxutos e densos, sem duplicar conteudo do core universal). O plugin **nao mantem** arquivos pre-feitos em `MODELING_PORTAL/platforms/{plataforma}/lens-NN/` — apenas os 2 templates moldes.

A organizacao em ondas garante que **dependencias entre lentes sejam respeitadas** — uma lente so pode ser modelada apos suas predecessoras estarem fechadas. As ondas sao:

| Onda | Foco | Lentes |
|------|------|--------|
| 0 | Enquadramento estrategico — proposito, requisitos macro, oportunidades | Posicionamento, Requisitos, Oportunidades |
| 1 | Restricoes externas — governanca, privacidade, riscos | Governanca, Privacy, Riscos |
| **Architecture Decision Gate** | **Congelamento de forma** — estilo arquitetural, topologia, superficies, tenancy, AI architecture, organizacao de codigo |
| 2 | Nucleo semantico do produto | Dominio, Comportamento, Eventos |
| 3 | Estrutura sistemica | Sistemas, Acoplamento, Dados, Times |
| 4 | Abstracoes e fronteiras | Estrutural, Integracoes, Variabilidade |
| 5 | Experiencia e UI | Experiencia, Superficies, UI macro, Componentes, Conteudo |
| 6 | Execucao | Orquestracao, Harness IA, Observabilidade |
| 7 | Plataforma e economia | Plataforma, Release, Custo |
| **Stack Decision Gate** | **Congelamento de materia** — tecnologias concretas para 14 camadas |
| 8 | Validacao e continuidade | Testes, Evolucao, Analytics, Suporte, **Static Code Quality (v1.23.0+)** |
| **Fase 2** | **Reprocessamento pos-Stack Gate** — **15 lentes (v1.26.0+)** recebem delta com tecnologia concreta materializada (anteriormente 14; Lens 32 Static Code Quality adicionada em v1.26.0 — escolhe ferramenta concreta SonarQube/CodeClimate/Qodana/CodeScene + plugins linguagem-especificos + gates CI/CD per provider) |

### Eixos de Decisao por Onda (Decision Axes Gate)

Antes de cada onda iniciar, uma capacidade dedicada apresenta os **eixos de decisao das lentes daquela onda agrupados por lente**. Para cada eixo, propoe recomendacao com racional baseado em briefing + ondas anteriores + gates fechados, captura escolha humana (aceitar recomendacao, escolher alternativa, pular eixo) e produz um artefato estruturado consumido pelas lentes da onda como input. As lentes nao reabrem eixos — operam dentro do escopo escolhido.

A Fase 2 pos-Stack Gate **herda** o gate de eixos da Fase 1 e so reabre eixo se o Stack Gate concretizar tecnologia que invalida a escolha original.

### Architecture Decision Gate

Entre Onda 1 e Onda 2, o plugin propoe **decisoes arquiteturais estrategicas** estruturadas em 14 camadas: estilo arquitetural, organizacao de servicos, granularidade, comunicacao entre servicos, gerenciamento de estado, fronteiras de transacao, tenancy, organizacao de codigo, superficies suportadas, modelo agentico (quando aplicavel), modelo de dados, modelo de seguranca, modelo de release, modelo de observabilidade. Cada camada tem catalogo proprio de opcoes. O plugin propoe escolha por camada com racional, captura aprovacao humana, e cada decisao vira ADR (Architectural Decision Record) versionada e referenciada pelas ondas seguintes.

### Stack Decision Gate

Entre Onda 7 e Onda 8, o plugin propoe **stack tecnologica concreta** estruturada em 14 lentes (linguagem, framework backend, framework frontend, banco de dados, message broker, cache, observabilidade, autenticacao, infraestrutura, CI/CD, container, IaC, monitoramento, ferramentas auxiliares). Mesma logica do Architecture Gate: catalogo, proposta, aprovacao, ADR.

A escolha da stack alimenta a **Fase 2 da modelagem**: **15 lentes (v1.26.0+)** (Plataforma, Sistemas, Dados, Integracoes, Comportamento, Orquestracao, Harness IA, Observabilidade, Release, Custo, Testes, Evolucao, Analytics, Suporte, **Static Code Quality**) recebem delta com a stack concreta materializada — refinam decisoes que dependiam de tecnologia (configuracao especifica de banco, padroes de tracing, schemas de fila, custos reais, ferramenta de analise estatica + plugins linguagem-especificos + gates CI/CD per provider, etc.). Anteriormente 14 lentes; em v1.26.0+ Lens 32 Static Code Quality entrou na Fase 2 obrigatoria pois `static_analysis_tool` tem opcoes concretas pos-Stack Gate (SonarQube vs CodeClimate vs Qodana vs CodeScene vs Codacy vs DeepSource vs hybrid).

### Pre-condicao dos gates: revisao da onda anterior fechada

Os dois gates so iniciam apos a revisao pos-onda da onda imediatamente anterior estar concluida — o Architecture Decision Gate exige revisao de Onda 1 fechada, o Stack Decision Gate exige revisao de Onda 7 fechada. "Fechada" significa: relatorio de revisao existe e seus achados de severidade `critica` estao resolvidos ou cobertos por sobrescrita ativa dentro do prazo de validade. A logica e direta: lentes da onda anterior com lacunas, incoerencias ou drift de eixos pendentes em criticidade contaminariam todas as decisoes do gate — no caso de forma, contaminariam as 14 ADRs arquiteturais; no caso de stack, contaminariam toda a Fase 2 de reprocessamento (**15 lentes em v1.26.0+**). A pre-condicao garante que congelamentos arquiteturais sempre repousam sobre modelagem revisada.

## Fase de Especificacao Executavel (Spec-Driven Development)

Apos a modelagem completa, a pipeline entra em ciclo de **especificacao executavel**. Aqui o plugin transforma a modelagem em artefatos diretamente consumidos pela implementacao:

- **Substrato consolidado.** Mapa de subsistemas e contratos transversais consolidando referencias entre lentes (visao tecnica horizontal sobre toda a modelagem).
- **Recortes de entrega.** O usuario define escopo a entregar. O plugin produz um recorte de entrega: lista de fatias de produto (slices) que compoem aquele escopo, com ancoragem explicita as lentes da modelagem.
- **Especificacao de fatia.** Para cada fatia, especificacao executavel com cenarios, invariantes, fronteiras estocastico-deterministico (quando ha IA), criterios de aceitacao e testes derivaveis.
- **Decisoes locais.** Decisoes pontuais que cabem dentro do escopo da fatia mas nao alteram modelagem nem stack.
- **Plano de implementacao.** Sequencia de tarefas para entregar a fatia, com ancoragem a especificacao.
- **Decomposicao em tarefas.** Cada plano vira lista de tarefas auto-contidas.
- **Testes antes do codigo.** Cada tarefa especifica os testes que devem passar antes de o codigo ser escrito.
- **Boundary IA.** Quando ha IA na fatia, especificacao explicita da fronteira — onde estocastico, onde deterministico, golden datasets, evals, guardrails.

## Fase de Implementacao

A implementacao opera por **task-by-task**, ancorada na especificacao da fatia. Capacidade de orquestracao coordena execucao; capacidades de enriquecimento de contexto (frontend e backend) preparam contexto especifico antes de o executor escrever codigo. O executor escreve **testes primeiro, codigo depois**. Capacidade revisora compara implementacao contra especificacao apos cada tarefa.

### Storybook quando ha frontend

Quando a stack contempla Storybook, a implementacao de frontend produz **primeiro o Storybook** (componentes primitivos, compostos, templates documentados) e **depois as paginas** que os compoem. O Storybook e a primeira projecao executavel do design system modelado.

Quando uma alteracao no Storybook (ou no codigo) e aprovada e impacta a geometria dos componentes modelados no Brain, **a alteracao e propagada de volta ao Brain** por revisao explicita. O Brain e o codigo permanecem **pareados**. O mesmo principio se aplica a fixes de bugs e a correcoes estruturais: alteracoes relevantes voltam ao Brain.

## Fase de Evolucao

A evolucao cobre **novas features, refinamento de funcionalidades existentes, fixes de bugs e ajustes estrategicos**. Cada item e roteado para a fase apropriada da pipeline por uma capacidade dedicada de roteamento, que avalia o impacto real independente do desejo do usuario.

Cada item de evolucao **reentra na pipeline na fase apropriada**:

| Rota | Quando | Comportamento |
|------|--------|---------------|
| Briefing | Altera visao global do produto, adiciona dominio, muda atores, altera jornadas fundamentais. | Cria branch de evolucao com briefing escopado. |
| Modelagem | Cabe sob decisoes arquiteturais existentes mas altera decisoes de modelagem em lentes especificas. | Cria branch e modela apenas lentes afetadas. |
| Gate | Exige nova decisao estrategica. | Opera em modo extensao (adiciona decisoes sem invalidar) ou reabertura (invalida decisoes existentes — evento excepcional). |
| Especificacao | Cabe sob modelagem existente mas altera especificacoes, fatias ou planos. | Atualiza especificacao sem reabrir modelagem. |
| Fix direto | Fix isolado que nao propaga para alem do codigo. | Sem branch — alteracao direta no codigo, com registro em log. |
| Re-execucao transversal | Re-roda uma capacidade transversal (visao de produto/arquitetura, harness, planes, dados, entrega, conformidade regulatoria, seguranca, grupo de Design) sobre um substrato `core/` ja canonizado, para refinar a postura upstream com contexto novo. | Refino re-destilado ao briefing; carimba o substrato canonizado com **refresh pendente** e propaga (ripple) as camadas a jusante. Opera em branch quando o refino altera modelagem; reconcilia no merge (confirma o refino no trunk) ou no abandono (reverte o carimbo). |

### Branches de evolucao

O briefing global e o **trunk**. Quando uma demanda de evolucao exige modelagem (rotas Briefing, Modelagem ou Gate), a capacidade de roteamento cria uma **branch de evolucao** — uma pasta isolada com briefing escopado e manifesto de tracking.

Uma feature pode envolver muitas iteracoes de construcao do briefing. Alterar o trunk a cada iteracao parcial colocaria modelagens existentes em risco. A branch isola a construcao incremental e so propaga ao consolidado quando estiver completa e validada.

O trunk congela quando a pipeline avanca para a modelagem. Apos o congelamento, o trunk e imutavel — apenas correcoes factuais com aprovacao humana sao permitidas. Toda evolucao posterior opera via branches.

Um **briefing consolidado** mantem a visao acumulada que funde trunk + todas as branches que fizeram merge. Branches leem o consolidado como contexto macro (nao o trunk). Propagacao acontece sempre ao consolidado, nunca ao trunk congelado.

A propagacao ao consolidado e controlada por aprovacao humana por secao, com tres estrategias: **adicionar** (informacao nova sem contradizer existente), **estender** (expansao sem alterar semantica) ou **substituir** (alteracao semantica — evento serio com aprovacao humana enfatica).

As decisoes arquiteturais e de stack originais sao imutaveis apos a pipeline horizontal ter passado. Branches produzem suas proprias decisoes em pasta dedicada de gates por branch. Branches que precisam de decisoes de gate operam em **modo extensao** (preferido — adiciona novas decisoes sem invalidar existentes, com aprovacao humana normal) ou **modo reabertura** (excepcional — invalida decisoes existentes, severidade critica, aprovacao humana em duas etapas com analise de impacto e justificativa formal registrada). Cenarios validos para reabertura: bug critico intratavel na stack atual com alternativas esgotadas, mudanca regulatoria imperativa, pivo estrategico com aprovacao de stakeholder. Anti-padroes: preferencia pessoal, performance em cenario nao-modelado, vulnerabilidade resoluvel por atualizacao, feature que "funcionaria melhor" em outra stack.

Cada branch carrega um **manifesto** que declara sua intencao (proposito, escopo declarado, itens fora-de-escopo), suas modelagens afetadas, suas decisoes locais e — quando opera em modo reabertura — quais decisoes canonicas invalida e qual a cascata de invalidacao. O manifesto e contrato consumido pelos revisores.

Bugs detectados, fixes aplicados, ajustes implementados e decisoes de evolucao sao **registrados em log estruturado dentro do Brain**, em local mapeado e referenciado pelo mapa de arquitetura. O plugin consulta esses logs sempre que precisa entender o historico do projeto, e o grafo de referencias mantem a rastreabilidade.

### Evolucao transversal e contexto holistico

Uma demanda de evolucao pode não tocar uma lente de modelagem específica e sim **re-executar uma capacidade transversal** — revisar a visão de arquitetura, a postura de harness, os planes de integração, a postura de dados, a postura regulatória ou a de segurança, o grupo de Design — sobre um substrato `core/` já canonizado, com contexto novo. O roteamento reconhece essa rota (re-execução transversal) e opera com **contexto holístico**: lê o Brain e o código pelo caminho de leitura persistido no grafo (nunca varrendo a aplicação crua), de modo que o refino da capacidade transversal enxergue tanto a verdade documental quanto a projeção já implementada.

O refino não fica represado no substrato transversal: ele **propaga bidirecionalmente** (ripple). Ao re-materializar um substrato `core/` canonizado dentro de uma branch, o substrato é carimbado com **refresh pendente** apontando para a branch responsável, e a mudança cascateia para as camadas a jusante que dependiam dele (briefing destilado, lentes ancoradas, specs). A reconciliação é obrigatória e simétrica: o **merge** da branch confirma o refino no trunk e limpa o carimbo; o **abandono** da branch reverte o refino. Carimbo que sobrevive a um merge/abandono sem reconciliação é drift detectável pela revisão de coerência.

### Adiamento como disposicao de primeira classe (DEFER)

Nem todo item roteado é executado agora. O roteamento pode **adiar** um item explicitamente — continuar o que é urgente e registrar o resto como trabalho diferido no **roadmap do projeto** (`roadmap/roadmap.md`), com o motivo do adiamento e a fronteira do que ficou de fora. O adiamento é uma decisão registrada, não um esquecimento: o roadmap é substrato vivo, escrito pela capacidade de roteamento e **lido pela capacidade de status**, de modo que o trabalho diferido permaneça visível e recuperável em vez de se perder entre iterações.
