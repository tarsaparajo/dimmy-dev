# Pipeline de Modelagens, Gate de Arquitetura e Stack Decision Gate

## A lógica por trás da ordem

Três princípios guiam a sequência:

**1. Dependência de conteúdo, não de eixo temporal.** O framework organiza em design-time/build-time/run-time, mas isso é *taxonomia*, não ordem de modelagem. Para modelar você segue dependências de conteúdo: o que alimenta o quê. Uma lente de run-time como Observabilidade precisa ser modelada cedo porque ela define SLOs que moldam arquitetura, mesmo que a instrumentação real aconteça depois.

**2. Restrições descem, instâncias sobem.** Primeiro as lentes que *restringem o espaço de solução* (Requisitos, Riscos, Governança, Privacy), depois as que *preenchem o espaço* (Domínio, Dados, Eventos), depois as que *materializam* (Componentes, Plataforma). Modelar Componentes antes de Domínio é fazer engenharia reversa; modelar Domínio antes de Requisitos é arquitetura sem contrato.

**3. Estrutura antes de projeção.** Lentes verticais concretas (Domínio, Dados) vêm antes de suas projeções (UI Macro é projeção do domínio para o front; Integrações é projeção do domínio para fora; Analytics é projeção do comportamento do usuário sobre o domínio). Modelar a projeção antes da estrutura produz incoerência que só aparece em runtime.

Um quarto princípio justifica o Architecture Decision Gate:

**4. Forma antes de conteúdo, mas depois de moldura.** Decisões arquiteturais estratégicas — monolito vs microsserviços, multi-tenant vs single-tenant, headless vs acoplado, mapa de superfícies — não podem ser feitas a partir do briefing puro porque ele não tem informação suficiente; mas também não podem ser deixadas para depois da modelagem semântica porque elas restringem o que é modelável. Existe uma janela específica em que essas decisões têm informação suficiente sem ter custo retroativo: depois do enquadramento estratégico (Onda 0) e da moldura de risco (Onda 1), antes do núcleo semântico (Onda 2). O Architecture Decision Gate ocupa exatamente essa janela.

## O fluxo em nove ondas com dois gates

A estrutura geral fica assim:

```
Onda 0 → Onda 1 → [ARCHITECTURE DECISION GATE] → Onda 2 → Onda 3 → Onda 4 → Onda 5 → Onda 6 → Onda 7 → [STACK DECISION GATE] → Onda 8
```

> **Convenção de contagem.** A pipeline tem **nove ondas** — `wave-0`..`wave-8` (nove pastas no Brain; a Onda 0 é o enquadramento estratégico). A fonte operacional é sempre a numeração 0-8.

Cada onda e antecedida por um **Decision Axes Gate (DAG)** e seguida por um **Wave Review** consultivo:

```
[DAG da Onda N] → modelagem das lentes da Onda N → [Wave Review da Onda N] → [DAG da Onda N+1] → ...
```

- **DAG:** trava decisoes dos eixos de cada lente da onda como input estruturado. Lentes leem `_dag.md` e modelam dentro do escopo decidido — nao reabrem eixos. Detalhamento na proxima secao.
- **Wave Review:** revisa semanticamente a onda (cobertura, coerencia, drift de DAG, divergencias canonicas em branches). Bloqueia avanco se ha `critical` sem override registrado. Complementar (nao substituto) ao gap-radar estrutural.

Segue o detalhamento de cada onda.

## Decision Axes Gate (DAG) por onda

**Posicao.** Antes de cada onda de modelagem (Ondas 0 a 8). Pre-requisito da onda — sem `_dag.md` completo, as lentes nao podem ser modeladas.

**Por que existe.** O framework lista para cada lente um bloco de **Eixos de Decisao** — opcoes que delimitam o escopo da modelagem da lente (ex: para Dominio, "DDD integral vs DDD-light vs CRUD-simples"; para Componentes, "Headless components puros vs Compound components vs Tradicional"). Sem um momento estruturado para essas escolhas, o agente da lente acabava decidindo silenciosamente — o que mistura *delimitar escopo* com *modelar dentro do escopo* e tira do usuario a escolha estrategica.

O DAG separa esses dois atos cognitivos. Antes de cada onda:
1. Para cada lente da onda, para cada eixo, o agente apresenta as opcoes (extraidas literalmente do framework), recomenda uma com base em briefing + ondas anteriores + gates fechados, e expoe risco e trade-offs.
2. O usuario decide eixo por eixo. Pode aceitar a recomendacao (default), escolher outra opcao com racional, ou pedir mais detalhe.
3. O agente grava `_dag.md` na onda corrente da track ativa.
4. As lentes da onda leem `_dag.md` como input estruturado e modelam **dentro** do escopo decidido. NAO reabrem eixos.

**O que NAO e decidido no DAG.** Eixos transversais decididos pelo Architecture Gate (estilo arquitetural, tenancy, mapa de superficies, postura AI, organizacao de codigo) e pelo Stack Gate (tecnologias concretas) ficam read-only no DAG. O DAG so decide eixos **internos** das lentes daquela onda.

**Phase 2 herda DAG da Fase 1.** Phase 2 pos-Stack Gate nao reabre eixos — confirma a heranca da onda original e adiciona somente eixos que so existem com stack concreta (decididos no Stack Gate, nao aqui).

**Append-log para mudancas.** Mudanca em eixo ja decidido nao reescreve a entrada anterior — vira append em `## Append-log de mudancas` no `_dag.md` com timestamp e justificativa.

**Catalogo de eixos.** `_core/DECISION_AXES_BY_LENS.md` (DAG canonico — **v1.35.0+ artefato DERIVADO** dos `_core/MODELING_PORTAL/core/lens-NN-{slug}/axis-cross.md` via `/derive-dag`, nunca editado a mao; ver `_core/DAG_DERIVATION_CONTRACT.md`. Substrato `MODELING_FRAMEWORK.md` foi deprecated em v1.13.0). Schema de saida: `schemas/gates/decision-axes-gate-schema.md`. Template: `templates/brain/decision-axes.md`. Agente: `agents/modeling/decision-axes-gate.md`. Skill: `/dag`.

## Wave Review por onda

**Posicao.** Apos cada onda de modelagem completa, antes do DAG da proxima onda.

**Funcao.** Revisao **semantica** da onda. Diferente do `gap-radar` (estrutural — completude de campos, ancoras, refs), o wave-reviewer compara o **conteudo** da onda com:
- Briefing da track ativa.
- Briefing consolidado (quando track e branch).
- Ondas anteriores na track ativa.
- Ondas correspondentes do trunk canonico (quando track e branch).
- `_dag.md` da onda corrente.
- ADRs do Architecture Gate (e Stack Gate quando aplicavel).

**Categorias de achados.**
- `coverage_gaps`: conceitos do briefing nao endereçados pelas lentes da onda.
- `internal_incoherences`: posicoes conflitantes entre lentes da mesma onda.
- `canonical_divergences` (apenas em branch): branch propos algo que altera o trunk canonico.
- `dag_drift`: lente saiu do escopo definido em `_dag.md` (escolheu opcao nao decidida).
- `ubiquitous_language_drift`: termos divergindo entre lentes da mesma onda ou entre track e trunk.

**Severidades.** `critical` (bloqueia avanco), `high`, `medium`, `low`, `info`. `critical` pode ser overrided com justificativa registrada — o achado original permanece no relatorio.

**Output.** `_review.md` na onda corrente da track ativa. Re-revisoes sao append-log no mesmo arquivo (preserva historico).

**Schema:** `schemas/quality/wave-review-schema.md`. Agente: `agents/quality/wave-reviewer.md`. Skill: `/wave-review`.

**Pre-condicao canonica para gates de arquitetura/stack (v1.6.1+).** Architecture Gate e Stack Gate so iniciam se o `_review.md` da onda anterior (Onda 1 e Onda 7 respectivamente) existe e seus findings `critical` estao `resolved` ou cobertos por override ativo (TTL canonico de 14 dias). Pre-condicao bloqueia gate sobre lentes com `coverage_gap` / `internal_incoherence` / `dag_drift` criticos pendentes — propagacao para 14 ADRs (Architecture) ou para Fase 2 inteira (Stack). Antes de v1.6.1 a verificacao era apenas narrativa em `/dag` e `/model`; agora e enforcement bloqueante no proprio agente do gate.

## Detalhamento de cada onda

### Onda 0 — Enquadramento (tudo vem do briefing + posicionamento)

**24) Posicionamento e Narrativa de Produto** → **2) Requisitos** → **15) Oportunidades**

Começa por Posicionamento porque ele responde "que produto é esse, para quem, contra quem, defendendo qual promessa" — é o vértice que disciplina tudo que vem depois. Requisitos traduz a promessa em compromissos verificáveis. Oportunidades delimita o espaço de futuro que a arquitetura precisa preservar. Essas três formam a moldura estratégica que restringe todas as decisões técnicas seguintes.

Esta onda é o input fundamental do Architecture Decision Gate. Sem Posicionamento, escolhas como "consumer-facing vs B2B enterprise" (que mudam multi-tenancy, SLAs, modelo de cobrança) ficam no escuro. Sem Requisitos, escolhas como "real-time vs eventual consistency" (que mudam estilo arquitetural) ficam no escuro. Sem Oportunidades, escolhas como "monolito vs microsserviços" ficam míopes para futuro próximo.

### Onda 1 — Moldura de risco e restrições externas

**20) Governança e Compliance** → **28) Privacy Engineering** → **16) Riscos e Guardrails**

Essas três precisam vir antes de modelar domínio e dados porque restringem o que é modelável. LGPD/GDPR/setoriais moldam retenção, residência e consent antes de existir schema. Threat modeling STRIDE aplicado ao mapa de ameaças genérico (ainda sem stack) elimina caminhos arquiteturais inteiros. Privacy by Design é restrição de coleta — decide o que *não* pode ser dado do sistema antes de modelar dados.

Esta onda também é input fundamental do Architecture Decision Gate. Decisões de residência de dados moldam a escolha de multi-região vs single-região. Setores regulados (saúde, financeiro) podem forçar isolamento dedicado por tenant, o que muda a escolha de tenancy. Threat models específicos de superfícies (extensão de browser em sandbox, plugin WordPress em ambiente PHP que você não controla) podem eliminar caminhos arquiteturais inteiros antes de modelar componentes.

### Architecture Decision Gate
**Posição.** Entre o final da Onda 1 e o início da Onda 2.

**Por que aqui.** Aqui está o ponto em que há informação suficiente para decidir forma sem ter custo retroativo. Você sabe a promessa do produto (Posicionamento), os compromissos verificáveis (Requisitos), o espaço de futuro a preservar (Oportunidades), as restrições legais e de privacidade (Governança, Privacy), e o mapa de ameaças genérico (Riscos). Você ainda não modelou domínio, dados, eventos, sistemas, componentes — então as decisões arquiteturais ainda têm autoridade de moldar como tudo isso será modelado.

**Por que não antes.** Decidir estilo arquitetural a partir do briefing puro é o erro clássico de "vamos usar microsserviços porque é moderno". Sem Requisitos com SLOs e cargas estimadas, sem Riscos com superfícies de ataque mapeadas, sem Privacy com restrições de residência, a decisão é estética, não engenharia.

**Por que não depois.** Decidir estilo arquitetural depois de modelar domínio (Onda 2), sistemas (Onda 3), e estrutura (Onda 4) é tarde — você já modelou bounded contexts assumindo um certo nível de granularidade, já desenhou fronteiras assumindo um certo modelo de comunicação, já decidiu padrões de dados assumindo um certo modelo de consistência. Reverter exige refazer modelagens inteiras.

**O que é decidido.** A lista completa está no documento `STRATEGIC_ARCHITECTURAL_CHOICES.md`. Em síntese, o Gate cobre as seguintes camadas de decisão:

A camada de **Produto e Tenancy** (single-tenant, multi-tenant compartilhado, multi-tenant com isolamento por schema, multi-tenant com isolamento dedicado, modelo híbrido por tier; residência de dados; modelo de cobrança).

A camada de **Estilo Arquitetural de Backend** (monolito clássico, monolito modular, microsserviços, event-driven, CQRS, hexagonal/ports-and-adapters, clean architecture, decomposição por domínio com bounded contexts; sincronia vs assincronia predominante; orquestração vs coreografia).

A camada de **Topologia de Front-end** (SPA, MPA, SSR, SSG, ISR; headless vs acoplado; composable; micro-frontends; BFF; islands architecture).

A camada de **Mapa de Superfícies de Cliente** (quais superfícies o produto terá: web, mobile nativo, mobile híbrido, extensão de browser, desktop em variantes, plugin WordPress, webhook receivers; relação entre elas; estratégia de reuso de código; estratégia de autenticação unificada; política de versionamento multi-superfície; estratégia de fragmentação aceita).

A camada de **Integração e Contratos** (REST, GraphQL, gRPC, tRPC, webhooks, eventos; síncrono vs assíncrono; pull vs push; contract-first vs code-first).

A camada de **Dados e Estado** (relacional, documento, key-value, vector, graph, time-series, columnar; consistência forte vs eventual; event sourcing sim/não; CQRS sim/não; CRDT para sync; estratégia de cache).

A camada de **Execução e Orquestração** (request-response síncrono, fila assíncrona, workflow durável, batch, streaming; sagas; human-in-the-loop como nó).

A camada de **AI e Agentic** (RAG sim/não; fine-tuning sim/não; tool use; multiagent; orquestração com Master Agent; MCP; estratégia de evals; provedor agnóstico vs lock-in).

A camada de **Organização de Código** (monorepo, polyrepo, monorepo por domínio, workspaces; estrutura de pastas; gestão de pacotes compartilhados).

**O que NÃO é decidido aqui.** Todas as escolhas de tecnologia concreta — provedor de cloud, framework de UI, banco específico, broker específico, ferramenta de CI específica. Essas ficam para o Stack Decision Gate, entre a Onda 7 e a Onda 8.

**Artefato de saída.** Um conjunto de ADRs (Architecture Decision Records) que será incorporado posteriormente no item 18 (Evolução). Cada decisão tem enunciado, opções consideradas, decisão tomada, racional ancorado nas modelagens da Onda 0 e Onda 1, dependências com outras decisões do gate, e premissas que, se mudarem, justificam revisão.

**Relação com revisões posteriores.** O gate produz decisões com autoridade, mas não inviolabilidade. Modelar domínio (Onda 2) pode revelar que um bounded context é tão crítico e tão desacoplado que justifica ser microsserviço mesmo se o gate decidiu monolito modular — caso em que se abre uma exceção pontual, registrada em ADR. O que o gate evita é o oposto: começar microsserviços e descobrir na Onda 7 que a operação não comporta.

### Onda 2 — Núcleo semântico do produto

**1) Domínio** → **4) Comportamento** → **11) Eventos e Causalidade**

O coração do framework. Event Storming colaborativo (item 1) produz simultaneamente os bounded contexts, as políticas (alimenta Comportamento), os eventos de domínio (alimenta Eventos) e a linguagem ubíqua. Na prática essas três são *quase* uma onda única porque Event Storming entrega output para as três. Em pipeline sequencial pura, Domínio primeiro (estabelece contextos e linguagem), depois Comportamento (cenários BDD sobre os contextos), depois Eventos (schemas e causalidade sobre o comportamento).

A modelagem de domínio agora ocorre com as escolhas arquiteturais estratégicas já travadas. Se o Architecture Gate decidiu monolito modular com bounded contexts, a Onda 2 modela bounded contexts sabendo que serão módulos do mesmo deployment. Se decidiu microsserviços, modela sabendo que serão deployables independentes. Se decidiu event-driven, a Lente 11 (Eventos) tem peso ampliado porque eventos são o tecido conjuntivo do sistema, não apenas notificações de mudança. Essa coerência entre forma decidida no Gate e modelagem semântica é justamente o que o Gate existe para garantir.

### Onda 3 — Estrutura do sistema e dos dados

**22) Sistemas (Arquitetura de Referência)** → **14) Acoplamento** → **3) Dados** → **27) Times e Topologia Organizacional**

Sistemas desenha fronteiras usando os bounded contexts como subsistemas. Acoplamento explicita tipos de dependência e anti-patterns (shared database, distributed monolith) que vão influenciar Dados. Dados materializa persistência, consistência, lineage e CDC *ainda de forma agnóstica* — decide que há um OLTP, que existe warehouse, que existe vector store, sem escolher tecnologia. Times vem aqui porque Lei de Conway é restrição bidirecional: a topologia organizacional precisa ser coerente com a decomposição do sistema, e é mais barato ajustar agora que depois.

Algumas pessoas colocam Times na Onda 0. Minha preferência é aqui: posicionamento estratégico antes, topologia de times depois que a decomposição do sistema está esboçada, para evitar que times sejam formados em torno de uma decomposição que vai mudar.

Sistemas e Dados agora são modelados sob a restrição do estilo arquitetural travado no Gate. Modelagem de Sistemas em monolito modular vs microsserviços produz topologias diferentes, e o Gate diz qual. Modelagem de Dados sob consistência forte vs eventual produz schemas diferentes — em consistência forte, transações distribuídas são caras e você prefere agregados pequenos com IDs de referência; em eventual, você abraça duplicação controlada e CDC para sincronizar. O Gate dá o eixo, a Onda 3 modela em cima.

### Onda 4 — Abstrações estruturais e fronteiras externas

**10) Estrutural e Semântica (MDA)** → **12) Integrações** → **9) Variabilidade e Configuração**

MDA formaliza o PIM (ainda sem PSM, porque stack não foi escolhida) e define transformações M2M/M2T/T2M como contratos de geração. Integrações modela contratos externos (OpenAPI, AsyncAPI, GraphQL schema) em nível agnóstico — que integrações existem, quais são os contratos, quais são os estilos (webhook vs polling vs streaming), sem ainda escolher gateway ou broker. Variabilidade modela entitlements, feature flags, policies e tiering em nível lógico — que dimensões de variação existem, hierarquia de precedência, sem escolher LaunchDarkly ou OPA.

A modelagem de Integrações agora se estende explicitamente para considerar **integrações entre superfícies do próprio produto** (web ↔ backend, mobile ↔ backend, extensão ↔ backend, plugin WordPress ↔ backend, webhook receivers ↔ produtores externos), não apenas integrações com sistemas terceiros. O contrato de API que serve uma extensão de browser é diferente do que serve um app mobile — não na superfície (ambos consomem JSON), mas em política de versionamento, autenticação, rate limit, e sensibilidade a breaking changes. Isso é modelado aqui em nível agnóstico, sob as restrições que o Gate impôs (estilo de contrato, política de versionamento multi-superfície).

### Onda 5 — Experiência e projeção para o usuário

**Ordem:** 5 → **31** → 6 → 7 → 29.

A Lente 31 — Superfícies de Cliente, Distribuição e Ciclo de Vida — é inserida entre Experiência e UI Macro. A justificativa estrutural é simples: UI Macro é projeção do domínio para superfícies, mas você não pode projetar para superfícies sem ter o mapa explícito de quais superfícies existem, qual a relação entre elas, e quais decisões transversais elas exigem (autenticação unificada, versionamento de API multi-superfície, estratégia de offline e sync, telemetria por superfície).

Experiência primeiro porque define personas operacionais, jornadas e tempo até valor. **Lente 31** modela então o catálogo de superfícies do produto (mobile nativo, mobile híbrido, extensão de browser, desktop em variantes, plugin WordPress, webhook receivers, e qualquer outra prevista), suas idiossincrasias de distribuição e ciclo de vida, e as decisões transversais que afetam todas. UI Macro projeta a experiência em arquitetura visual/navegacional **por superfície**, com decisão macro de Headless ou não (já travada no Gate, mas materializada aqui), reuso de design system entre superfícies, deep linking e navegação cross-superfície. Componentes modela a árvore de composição, padrões (headless components, compound, controlled/uncontrolled) e design tokens em nível conceitual, considerando que componentes podem precisar coexistir em **múltiplos runtimes** (web, React Native, Flutter, extensão de browser com CSP rígida, Electron, plugin WordPress que renderiza em PHP server-side ou em JS no admin). Conteúdo fecha a onda porque o content modeling (artigo, FAQ, tutorial) é projeção editorial do domínio e precisa ter a linguagem ubíqua resolvida — e agora também precisa considerar entrega multi-superfície (mesma FAQ servida para web, in-app help mobile, popup de extensão).

**sobre a relação Lente 31 ↔ Gate.** O Gate decidiu **quais** superfícies o produto terá e o **estilo** de relação entre elas. A Lente 31 modela **como** cada superfície funciona internamente, **quais** decisões transversais existem entre elas, e **quais** artefatos de saída a modelagem produz (matriz de superfícies, contrato de identidade unificada, política de versionamento, estratégia de release coordenado). A Lente 31 é o local onde o mapa de superfícies do Gate ganha profundidade arquitetural.

### Onda 6 — Execução, orquestração e harness

**13) Orquestração** → **21) Harness Engineering (AI/Agentic)** → **17) Observabilidade**

Orquestração modela workers, workflows durables, sagas, human-in-the-loop como nós de primeira classe — em nível lógico, sem escolher Temporal vs Step Functions. Harness modela system prompts, RAG, tool use, memória, context engineering, evals — como disciplina e subsistema, sem escolher provedor de LLM. Observabilidade modela SLIs/SLOs, pilares (logs/métricas/traces), observabilidade de IA, error budgets — com OpenTelemetry como padrão conceitual (e não como escolha de ferramenta).

Orquestração e Harness são especialmente sensíveis ao que o Gate decidiu na camada de AI e Agentic. Se o Gate decidiu multiagent com orquestração via Master Agent, Harness é modelado como sistema de agentes com responsabilidades distintas, com Master Agent mediando contextos e a Orquestração materializando os fluxos de delegação como workflows duráveis. Se o Gate decidiu RAG simples sem agentes, Harness é mais leve e Orquestração foca em workflows de negócio convencionais. Observabilidade nesse caso ganha pilar adicional: observabilidade de IA (tracing de prompts, custos por chamada, qualidade de respostas via evals), que é diferente em escala e natureza da observabilidade de software tradicional.

### Onda 7 — Plataforma, entrega e economia

**23) Plataforma e Infraestrutura de Execução** → **25) Release Engineering e Entrega Contínua** → **19) Custo e Unit Economics**

Plataforma modela topologia de rede, IaC como disciplina, multi-região, primitivas — *agnóstica em escolha de provedor mas explícita em decisões estruturais* (este é o ponto mais sutil do framework). Release Engineering modela branching, cadência, progressive delivery, DORA metrics — sem escolher GitHub Actions vs GitLab CI. Custo modela unit economics, FinOps, custo por 1000 requests de LLM — com ranges estimados por ordem de grandeza, sem preço final de provedor.

Release Engineering também **compõe a política de gates de deploy** do projeto (`deployment_gate_policy`, v1.59.0+): quais gates guardam a promoção a produção, applicability-gated por dimensão (determinística — testes, cobertura, qualidade estática, contrato, SAST, build; estocástica — regressão de eval, latência, adversarial, guardrail; cross — DoD, P0 de segurança, canary burn-rate, rollback), referenciando os thresholds das lentes donas (Lente 8, 32, 12, 16/security, 21/EDD) sem re-decidi-los. É *ponte não portão* — só entra o gate cuja dimensão o projeto efetivamente tem. O `impl-devops` materializa esse contrato como required-check que bloqueia a promoção a produção (o `apply` real segue human-gated); o `/readiness launch` é o preview consultivo. Contrato: `schemas/modeling/deployment-gate-policy-schema.md`.

Release Engineering ganha complexidade adicional pela presença de múltiplas superfícies, cada uma com seu ciclo de release próprio. Web atualiza no F5; mobile depende de aprovação de loja; extensão depende de review da Chrome Web Store ou Firefox Add-ons; desktop pode ter auto-update próprio mas exige assinatura de código e notarização (Apple notarization, Windows code signing); plugin WordPress depende de aprovação no diretório oficial WordPress.org se for distribuído lá, ou tem distribuição própria; webhook receivers atualizam com seu serviço. A Onda 7 modela essa coreografia de releases ainda em nível agnóstico — qual é a estratégia de release coordenado entre superfícies, qual o tempo aceitável de fragmentação de versão em produção, qual a política de breaking change da API que serve N superfícies — sem escolher ferramenta concreta. Custo também muda: cada superfície tem economia diferente (mobile com IAP tem comissão de 15-30% da loja; extensão pode ter limite de uso de quotas do browser; plugin WordPress pode ter modelo de licença anual; web tem custo de banda e CDN; webhook receivers têm custo de garantia de entrega).

### Stack Decision Gate

**Posição.** Entre o final da Onda 7 e o início da Onda 8.

**Por que aqui.** A Onda 7 termina com Plataforma modelada em termos de "containers orquestrados vs serverless", "banco relacional vs documento vs vector", "broker vs fila vs streams" — decisões estruturais agnósticas. Nesse momento você tem informação suficiente para escolher stack com racional, não com preferência: o domínio pede consistência forte ou eventual? O tier enterprise exige isolamento dedicado? O custo por 1000 tokens empurra para modelo menor ou maior? As métricas DORA alvo exigem trunk-based com progressive delivery sofisticado ou release semanal basta?

Congelar stack **antes** da Onda 7 é o erro clássico: escolher Kubernetes porque "todo mundo usa" sem ter modelado tiering de tenant ou unit economics. Congelar stack **depois** da Onda 8 é tarde: testes e release engineering ficam genéricos demais sem saber se é Node ou Go, se é GitHub Actions ou Buildkite.

Na prática, recomendo um marco explícito: **Stack Decision Gate** entre Onda 7 e Onda 8, materializado como um ADR (que vira artefato do item 18) consolidando todas as escolhas de tecnologia com racional amarrado nas modelagens anteriores.

O Stack Decision Gate agora opera em sinergia com o Architecture Decision Gate. As escolhas arquiteturais já estão travadas; o Stack Gate apenas materializa em tecnologias concretas o que a arquitetura já definiu como forma. Se o Architecture Gate decidiu microsserviços event-driven, o Stack Gate escolhe broker específico (Kafka, NATS, RabbitMQ, etc.) e plataforma de orquestração (Kubernetes, ECS, Cloud Run, etc.). Se o Architecture Gate decidiu monolito modular com Postgres, o Stack Gate escolhe gerenciado vs self-hosted, qual ORM, qual versão. **Importante para o caso de superfícies multi-runtime**: o Stack Gate é o lugar em que cada superfície ganha sua tecnologia concreta — React Native vs Flutter vs nativo para mobile; Electron vs Tauri vs PWA instalável para desktop; Manifest V3 cross-browser vs Chrome-only para extensão; arquitetura de plugin WordPress (React no admin via Gutenberg vs PHP puro vs híbrido). Essas são decisões por superfície, e podem divergir tecnologicamente desde que respeitem as decisões transversais que o Architecture Gate travou (autenticação unificada, versionamento, design tokens compartilhados).

### Onda 8 — Validação, evolução e operação humana

**8) Testes e Validação** → **18) Evolução** → **26) Dados de Produto e Experimentação** → **30) Suporte, Operação Humana e Success** → **32) Static Code Quality** (v1.23.0+)

Testes modela pirâmide, gates de CI, mocks como especificação, mesmo sem stack escolhida (TDD é linguagem de contrato). Evolução modela ADRs, deprecation policy, estratégias de mudança. Analytics modela taxonomia de eventos de produto, north star metric, framework de experimentação. Suporte modela ferramentas internas, handoffs, human-in-the-loop operacional. **Static Code Quality (v1.23.0+)** modela métricas estáticas de qualidade de código que existem independente de testes dinâmicos — cyclomatic complexity (McCabe 1976), cognitive complexity (SonarSource 2018), module/function size em LOC, nesting depth, maintainability index (Microsoft 1994), code duplication — com thresholds canônicos por métrica, threshold strategy (global/per_layer/per_subsystem cross Lens 22), new code period policy, hotspot detection (churn × complexity), static quality owner, trend dashboard. Distinção canônica: Lente 32 cobre métricas **estáticas** (medidas no source sem rodar); Lente 8 cobre métricas **dinâmicas** (coverage, mutation testing — exigem execução). Mutation testing e coverage permanecem na Lente 8. Essas cinco fecham o ciclo porque são sobre *como o produto continua existindo* — e fazem sentido depois que o produto tem forma.

Testes agora se ramifica por superfície: testes de mobile envolvem device farms (físicos ou em nuvem), testes de extensão envolvem múltiplos browsers, testes de desktop envolvem múltiplos OSs com suas idiossincrasias, testes de plugin WordPress envolvem matriz de versões PHP × versões WordPress × outros plugins ativos. A pirâmide se mantém conceitualmente, mas tem várias instâncias dela em paralelo, com pontos de integração (testes contract entre backend e cada superfície) que precisam ser explícitos. Evolução também muda: deprecation policy de uma API que serve mobile precisa considerar usuários em versões antigas há meses; deprecation policy de extensão precisa considerar tempo de review de loja; deprecation policy de plugin WordPress precisa considerar que o admin pode não atualizar nunca. Os ADRs do Architecture Gate e do Stack Gate viram input desta lente. **Static Code Quality** ganha Fase 2 obrigatória (v1.26.0+) — `static_analysis_tool` escolhe ferramenta concreta (SonarQube Community self-hosted vs SonarCloud SaaS vs Qodana Ultimate vs CodeClimate vs CodeScene vs Codacy vs DeepSource), plugins linguagem-específicos, integração CI/CD concreta (GitHub Actions vs GitLab CI vs Azure DevOps), gates pré-merge concretos (status check obrigatório, branch protection rules).

## Resumo visual da pipeline atualizada

Cada onda e cercada por DAG (antes) e Wave Review (depois), na pista da `active_track`:

```
Onda 0 (Enquadramento):          DAG → 24 → 2 → 15 → Wave Review
Onda 1 (Restrições externas):    DAG → 20 → 28 → 16 → Wave Review

═══ ARCHITECTURE DECISION GATE ═══

Onda 2 (Núcleo semântico):       DAG → 1 → 4 → 11 → Wave Review
Onda 3 (Estrutura):              DAG → 22 → 14 → 3 → 27 → Wave Review
Onda 4 (Abstrações e fronteiras): DAG → 10 → 12 → 9 → Wave Review
Onda 5 (Experiência):            DAG → 5 → 31 → 6 → 7 → 29 → Wave Review
Onda 6 (Execução):               DAG → 13 → 21 → 17 → Wave Review
Onda 7 (Plataforma e economia):  DAG → 23 → 25 → 19 → Wave Review

═══ STACK DECISION GATE ═══

Onda 8 (Validação e continuidade): DAG → 8 → 18 → 26 → 30 → 32 → Wave Review
```

## Os dois pontos de congelamento, lado a lado

A pipeline tem agora dois pontos de congelamento. É útil contrastá-los para entender o que cada um faz e por quê.

**Architecture Decision Gate (Onda 1 → Onda 2).** Congela a **forma** do sistema. Decide estilo arquitetural de backend, topologia de front-end, mapa de superfícies, modelo de tenancy, padrão de integração predominante, modelo de consistência, postura de AI/agentic, organização de código. Trabalha em vocabulário **agnóstico de tecnologia**, mas **explícito em estrutura**. Output: conjunto de ADRs estruturais. Input: Posicionamento, Requisitos, Oportunidades, Governança, Privacy, Riscos.

**Stack Decision Gate (Onda 7 → Onda 8).** Congela a **matéria** do sistema. Decide provedor de cloud, framework por superfície, banco específico, broker específico, ferramentas de CI/CD, observabilidade, feature flags, vector store, provedor de LLM. Trabalha em vocabulário **explícito de tecnologia**, **dentro das restrições da arquitetura**. Output: conjunto de ADRs tecnológicos amarrados aos estruturais. Input: tudo das ondas 0-7.

Decidir matéria antes de forma é tentar escolher tijolo antes de saber se você está construindo casa, prédio ou ponte. Decidir forma sem moldura (sem Onda 0 e Onda 1) é arquitetura de cartolina. Decidir forma sem ainda modelar conteúdo (Ondas 2-7) é o trabalho do Architecture Gate. Decidir matéria depois de modelar conteúdo é o trabalho do Stack Gate. A pipeline com dois gates respeita essa cadeia.

## Lentes que imprescindivelmente passam por fase 2 após Stack Gate
A fase 2 é onde o modelo agnóstico ganha linguagem ubíqua da stack. Nem toda lente precisa — lentes estratégicas (Posicionamento, Requisitos, Oportunidades) permanecem agnósticas para sempre. Lentes semânticas (Domínio, Comportamento) também, porque sua linguagem é ubíqua do *negócio*, não da stack.

As lentes que **imprescindivelmente** precisam de fase 2 são as que materializam a arquitetura em tecnologia concreta. A lista:

**3) Dados** — fase 2 escolhe Postgres/MySQL/MongoDB/DynamoDB, define schema real, escreve migrações, escolhe vector store (pgvector vs Pinecone vs Weaviate), define ferramenta de CDC (Debezium, Fivetran).

**7) Componentes** — fase 2 escolhe framework (React vs Vue vs Svelte), biblioteca de componentes, sistema de design tokens concreto (Style Dictionary, Tailwind config), ferramenta de storybook, estratégia de bundling. quando há múltiplas superfícies, fase 2 também resolve estratégia de reuso entre runtimes — pacote compartilhado de design tokens (Style Dictionary gerando outputs por superfície), componentes nativos vs componentes web reutilizados via WebView, biblioteca compartilhada de hooks e utilitários, e separação clara entre o que é compartilhado e o que é específico de cada superfície.

**10) Estrutural e Semântica** — fase 2 materializa o PIM em PSMs concretos: escolhe OpenAPI generator, Protobuf, ferramentas de T2M, geradores de código específicos da stack.

**11) Eventos e Causalidade** — fase 2 escolhe broker (Kafka vs RabbitMQ vs SQS+SNS vs NATS vs Kinesis), define formato de serialização (Avro vs Protobuf vs JSON Schema), ferramenta de schema registry, implementação de outbox.

**12) Integrações** — fase 2 escolhe API gateway, ferramenta de mock server, framework de contract testing (Pact), biblioteca de HTTP client com retries.

**13) Orquestração** — fase 2 escolhe workflow engine (Temporal vs Cadence vs Step Functions vs Airflow), biblioteca de filas, configuração concreta de retry policies.

**17) Observabilidade** — fase 2 escolhe stack concreta (Datadog vs Grafana Cloud vs New Relic vs Honeycomb vs self-hosted Prometheus+Grafana+Tempo+Loki), configura OpenTelemetry collector, define dashboards reais.

**21) Harness Engineering** — fase 2 escolhe provedor de LLM (Anthropic vs OpenAI vs Bedrock), framework de evals (Braintrust, LangSmith, Phoenix), ferramenta de observabilidade de IA, plataforma de vector store concreta.

**22) Sistemas** — fase 2 materializa a topologia abstrata em serviços concretos com nomes, repositórios, tecnologias.

**23) Plataforma** — fase 2 é onde a decisão é mais radical: AWS vs GCP vs Azure vs Cloudflare vs Vercel, Terraform vs Pulumi vs CDK, Kubernetes vs ECS vs Lambda vs Cloud Run.

**25) Release Engineering** — fase 2 escolhe CI provider (GitHub Actions, GitLab CI, Buildkite, CircleCI), registry, ferramenta de feature flag concreta (LaunchDarkly, Unleash, Flagsmith), estratégia real de canary (Argo Rollouts, Flagger). em produto multi-superfície, fase 2 também define pipelines distintos por superfície (Fastlane para iOS/Android, web-ext para extensão, electron-builder ou Tauri para desktop, distribuição WordPress.org ou própria), com coordenação de release entre eles e gates específicos (TestFlight, internal testing, Chrome Web Store review, notarização Apple, code signing Windows).

**8) Testes e Validação** — fase 2 escolhe framework por camada (Jest/Vitest, Playwright/Cypress, k6/Locust), ferramenta SAST específica da stack (Brakeman, Bandit, Semgrep), cobertura mínima configurada. em produto multi-superfície, fase 2 também escolhe ferramentas específicas por superfície (Detox/Maestro/XCUITest/Espresso para mobile, Playwright com extension support para extensão, Spectron/Playwright para Electron/Tauri, ferramentas de WordPress para plugin), e device farm (BrowserStack, Sauce Labs, Firebase Test Lab, AWS Device Farm).

**26) Dados de Produto e Experimentação** — fase 2 escolhe ferramenta de analytics (Amplitude, Mixpanel, Rudderstack, PostHog), warehouse (BigQuery, Snowflake, Databricks), semantic layer (dbt, Cube), ferramenta de experimentação (Statsig, GrowthBook).

**31) Superfícies de Cliente, Distribuição e Ciclo de Vida** — fase 2 é particularmente densa porque cada superfície tem seu próprio ecossistema tecnológico. Para mobile, escolhe entre nativo (Swift/Kotlin), híbrido (React Native, Flutter, Capacitor, Ionic, Kotlin Multiplatform, .NET MAUI), ou PWA instalável; escolhe ferramentas de push (APNs, FCM, OneSignal); escolhe ferramentas de crash reporting (Crashlytics, Sentry mobile, Bugsnag); escolhe estratégia de code push (Microsoft App Center CodePush, EAS Update). Para extensão de browser, escolhe Manifest V3 cross-browser via WebExtension API ou Chrome-only; escolhe bundler com suporte a extensão (Vite com plugin, webpack com webextension-polyfill, Plasmo, WXT); escolhe estratégia de testes (Playwright com extension support, Puppeteer). Para desktop, escolhe entre Electron (web-based, mais pesado, ecossistema maduro), Tauri (Rust+web, mais leve, mais novo), nativo (Swift/SwiftUI, .NET MAUI/WPF, Qt), ou PWA instalável; escolhe auto-updater (Squirrel, Sparkle, Tauri updater, próprio); escolhe ferramentas de assinatura e distribuição (Apple Developer Program para notarização, Microsoft Store ou code signing certificate, repositórios Linux). Para plugin WordPress, escolhe entre PHP puro com hooks tradicionais, React no admin via Gutenberg blocks, ou híbrido; escolhe ferramentas de build (npm scripts, @wordpress/scripts, webpack); escolhe estratégia de distribuição (WordPress.org official directory com review, distribuição própria com licenciamento, marketplaces de terceiros como CodeCanyon). Para webhook receivers, escolhe estratégia de hospedagem (mesmo backend ou serviço dedicado), ferramenta de assinatura e verificação, política de retry, ferramenta de visualização de payloads (Hookdeck, ngrok para dev, próprio dashboard).

**32) Static Code Quality (v1.26.0+)** — fase 2 escolhe ferramenta concreta de analise estatica (`static_analysis_tool`): SonarQube Community self-hosted vs SonarCloud SaaS vs Qodana Ultimate JetBrains vs CodeClimate vs CodeScene (hotspots churn × complexity) vs Codacy vs DeepSource vs Better Code Hub vs hybrid (linters language-specific + plataforma). Para cada linguagem do stack escolhido no Stack Gate, materializa plugins linguagem-especificos (SonarQube Python plugin + Pylint vs Ruff; SonarQube JS plugin + ESLint; SonarQube Java plugin + SpotBugs vs PMD; etc.). Integracao CI/CD concreta materializada por provider escolhido no Lens 25 (GitHub Actions com SonarQube Scanner action vs GitLab CI com SAST template vs Azure DevOps com SonarCloud extension vs Buildkite com custom plugin vs CircleCI orb). Gates pre-merge concretos (status check obrigatorio em branch protection rules; Quality Gate falha → PR bloqueado; new_code_period configurado para SonarQube/SonarCloud — 30 dias / per_release / strict_baseline). Trend dashboard concreto (SonarQube history nativo / Grafana custom com export Prometheus / Wily Python dashboard / LinkedIn Developer Dashboard). Hotspot detection concreto quando declarado (CodeScene SaaS para churn × complexity / Wily Python local / custom Git analysis com scripts). Static Quality Owner formalizado em metadata.yaml (tech_lead / per_subsystem_owner cross Lens 22 / quality_chapter / SRE).

**São 15 lentes que imprescindivelmente ganham fase 2 (v1.26.0+ — Lens 32 adicionada).**

As outras 16 lentes permanecem agnósticas porque:

- **1, 2, 4, 15, 20, 24, 27, 28**: são sobre negócio, pessoas, promessa, compliance — não dependem de stack.
- **5, 6, 29, 30**: Experiência, UI Macro, Conteúdo e Suporte têm decisões que *informam* escolha de stack (Headless, CMS escolhido, tooling de suporte), mas o modelo é sobre humano, não sobre tecnologia.
- **9**: Variabilidade pode precisar de fase 2 se a escolha de plataforma de feature flag for decisão crítica, mas o modelo lógico de entitlements, policies e tiering sobrevive intacto.
- **14, 16, 18, 19**: Acoplamento, Riscos, Evolução e Custo ficam na fronteira — podem ganhar fase 2 leve (threat model específico da stack, unit economics com números reais do provedor) mas o modelo conceitual permanece.

## Fluxograma textual completo, da entrada à saída

Para fechar, segue um passo-a-passo da pipeline, do briefing à entrega:

**Entrada:** briefing em linguagem natural, técnico, taxonomicamente cuidadoso, agnóstico de stack e de arquitetura. Inclui descrição de produto, audiência, problema, ambição, ecossistema, e — crucialmente — quais superfícies de cliente o produto terá.

**Etapa 1 (Onda 0):** modelar Posicionamento, Requisitos, Oportunidades. Output: moldura estratégica.

**Etapa 2 (Onda 1):** modelar Governança, Privacy, Riscos. Output: moldura de risco e compliance.

**Etapa 3 (Architecture Decision Gate):** consolidar inputs das Ondas 0 e 1. Decidir camadas de Produto e Tenancy, Estilo Arquitetural de Backend, Topologia de Front-end, Mapa de Superfícies, Integração e Contratos, Dados e Estado, Execução e Orquestração, AI e Agentic, Organização de Código. Output: conjunto de ADRs estruturais.

**Etapa 4 (Onda 2):** modelar Domínio, Comportamento, Eventos sob as decisões arquiteturais travadas. Output: núcleo semântico.

**Etapa 5 (Onda 3):** modelar Sistemas, Acoplamento, Dados, Times. Output: estrutura.

**Etapa 6 (Onda 4):** modelar Estrutural e Semântica (MDA), Integrações, Variabilidade. Output: abstrações e fronteiras.

**Etapa 7 (Onda 5):** modelar Experiência, **Superfícies de Cliente (Lente 31)**, UI Macro, Componentes, Conteúdo. Output: projeção do produto para humanos e superfícies.

**Etapa 8 (Onda 6):** modelar Orquestração, Harness, Observabilidade. Output: execução e telemetria.

**Etapa 9 (Onda 7):** modelar Plataforma, Release Engineering, Custo. Output: infraestrutura agnóstica e economia.

**Etapa 10 (Stack Decision Gate):** consolidar inputs das Ondas 0-7. Decidir tecnologias concretas para cada lente que precisa de fase 2 (**15 lentes em v1.26.0+** — antes 14, Lens 32 Static Code Quality adicionada). Output: conjunto de ADRs tecnológicos amarrados aos arquiteturais.

**Etapa 11 (Onda 8):** modelar Testes, Evolução, Analytics, Suporte, **Static Code Quality (v1.23.0+)**, agora com tecnologias concretas (Fase 2 da Lens 32 obrigatória desde v1.26.0+). Output: validação, evolução, operação humana e qualidade estática.

**Saída:** sistema modelado em duas camadas (agnóstica + concreta) com dois conjuntos de ADRs (arquiteturais + tecnológicos) e modelagens completas de **32 lentes (v1.23.0+)**, estruturadas em 9 ondas, com gates explícitos protegendo as transições mais sensíveis.

## Uma observação honesta sobre a pipeline

Essa ordem é **ideal para um briefing 100% completo e coerente**, que é sua premissa. Na prática, briefings têm lacunas que só aparecem durante a modelagem, e o fluxo real é iterativo — modelar Eventos (onda 2) costuma expor ambiguidades em Domínio (mesma onda) que forçam retornar; modelar Plataforma (onda 7) costuma expor decisões em Sistemas (onda 3) que precisam ser revisadas.

A pipeline serve como ordem preferencial e como disciplina contra o erro clássico de pular para UI ou stack antes de ter domínio e requisitos sólidos. Mas trate cada onda como *rascunho estabilizável*, não como selo definitivo — a onda seguinte tem autoridade para empurrar uma correção na anterior, e isso é saudável. O que *não* é saudável é modelar Componentes antes de Domínio ou escolher stack antes de Custo. Essa pipeline protege contra isso.

**Sobre os dois gates.** Os dois gates introduzem rigidez deliberada em dois pontos da pipeline. Isso é uma escolha consciente: não toda decisão pode ser adiada para sempre, e algumas decisões precisam de marco explícito porque sua reversão é cara. O Architecture Gate trava forma; o Stack Gate trava matéria. Entre os dois, tudo é modelado sob essas restrições, e isso é o que dá coerência ao resultado. Se um gate precisa ser reaberto, isso é evento sério, registrado em ADR de revisão, com análise de impacto retroativa nas ondas afetadas. A reabertura não é proibida, mas é cara — e é dessa cárestia que vem a disciplina que os gates pretendem instalar.

A pipeline é uma disciplina, não um dogma. Mas é uma disciplina que, quando seguida, produz sistemas modelados com coerência entre estratégia, risco, forma, conteúdo e matéria — que é, no fim, o objetivo de toda essa estrutura.
