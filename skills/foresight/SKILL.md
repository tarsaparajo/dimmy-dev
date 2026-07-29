---
description: "Sugestoes cirurgicas de expansao do briefing. Analisa o briefing existente e sugere oportunidades de expansao horizontal e vertical baseadas no que o usuario ja disse. v1.21.0+: detecta mencao de componente IA/agentic e dispara `briefing-harness` (Cognitive Harness Designer) em paralelo para foresight de Cognitive Harness — 9 Harness Dimensions + 11 mecanismos transversais. v1.46.0+: detecta superficie de dados/analytics e propoe composicao com `/data-vision` (Data & Analytics Vision Designer) apos `/system-planes`. v1.44.0+: detecta superficie de deploy/producao e propoe composicao com `/devops` (DevOps & Delivery Architect) apos `/data-vision`. v1.68.0+: detecta superficie regulatoria (dado pessoal multi-jurisdicao, setor regulado, decisao automatizada, comercio/consumidor, acessibilidade legal, receita tributavel) e propoe composicao com `/compliance` (Regulatory & Compliance Posture Designer) apos `/devops`, antes de `/security`. v1.27.0+: detecta superficie de risco (app web, agentes, pagamentos, dados sensiveis, code-execution) e propoe composicao com `/security` (Security Posture Designer) por ultimo, apos `/harness` + `/system-planes` + `/data-vision` + `/devops` + `/compliance`."
argument-hint: "[area especifica para explorar, ou vazio para analise geral]"
non_user_invocable: false
protocol_skill_role: public_invocable
allowed-tools: [Read, Glob, Grep]
---

# /foresight — Foresight Cirurgico

## Contexto

O usuario quer explorar possibilidades de expansao do briefing ou o sistema detectou um momento estrategico para sugestoes proativas.

## Instrucoes

1. Resolver o contexto do projeto lendo `metadata.yaml`.
2. Ler `metadata.yaml#active_track`. Resolver leitura via track ativa (trunk: `{brain}/briefing/briefing.md`; branch: `{brain}/briefing/branches/{slug}/branch-briefing.md` com fallback para trunk). Se ausente: auto-migrar para `{ type: trunk }` e avisar.
3. Acionar o agente `briefing-foresight`.
4. O agente analisa o briefing completo e identifica oportunidades de expansao:
   - **Horizontal:** Novos dominios, atores, integracoes, superficies.
   - **Vertical:** Aprofundamento de dominios existentes, cenarios nao cobertos, edge cases.
5. Cada sugestao inclui: oportunidade, racional, vantagens, riscos, trade-offs, dependencias, prioridade.
6. Apresentar sugestoes ao usuario. O usuario decide quais incorporar.
7. Se o usuario aceitar alguma sugestao, acionar `/ingest` para incorporar.

## Momentos Estrategicos para Uso Proativo

- Apos primeira ingestao substancial.
- Apos adicao de novo dominio ou bounded context.
- Quando o usuario parece ter esgotado o que queria dizer.
- Antes da avaliacao de readiness para modelagem.

## Composicao com a Familia Transversal (v1.21.0+, estendida em v1.27.0+/v1.44.0+/v1.46.0+/v1.50.0+)

Quando o briefing menciona componentes **IA/agentic** (agentes, LLMs, RAG, embeddings, judges, evaluators, autonomia) OU declara **arquitetura distribuida** (multi-superficie, multi-aplicacao, integracao com servicos externos), `briefing-foresight` aciona em paralelo:

- **`briefing-harness`** (`/harness`) — Cognitive Harness Designer. Materializa em `core/harness/` foresight de 9 Harness Dimensions (memoria, contexto, ferramental, observabilidade, evaluation, governanca, custodia humana, custo, modelo) + 11 mecanismos transversais (caching, fallback, retries, batching, idempotencia, etc).
- **`briefing-system-planes`** (`/system-planes`) — System Integration Planes Designer. Materializa em `core/system-planes/` foresight de 14 Integration Planes + matriz Plane x Dimension + failure modes + anti-padroes + stack bindings (quando stack declarada).

Adicionalmente (v1.43.0+), quando ha os mesmos gatilhos de sistema/agentico E ja existe `core/product-vision/` materializado mas ainda **nao** existe `core/architecture-vision/`, `briefing-foresight` propoe **antes** da familia transversal a camada arquitetural upstream:

- **`architecture-vision-writer`** (`/architecture-vision`) — Architecture Vision Writer. Materializa em `core/architecture-vision/` a visao arquitetural macro **nao-vinculante** que cobre a visao de produto, cruzando as 9 Harness Dimensions com os 14 Integration Planes por bounded context, no nivel de papel ubiquo (sem congelar stack). Roda **depois** de `/product-vision` e **antes** da familia transversal `/harness` -> `/system-planes` -> `/data-vision` -> `/devops` -> `/compliance` -> `/security` — que consome a visao arquitetural como insumo e corta fino por cima. Sem product-vision materializado, o foresight nao a propoe (a visao arquitetural cobre uma visao de produto).

Adicionalmente (v1.60.0+), quando o briefing/visao nomeia uma **feature ou algoritmo de substancia tecnica nao-trivial** (pipeline algoritmico, engine, transformacao complexa — ex.: transferir a paleta de um frame para um video inteiro com coerencia temporal e preservacao de tons de pele) E ja existe `core/architecture-vision/` materializado, `briefing-foresight` propoe, **per-feature** (opt-in, fora da cadeia linear):

- **`solution-design-writer`** (`/solution-design`) — Solution Design Writer. Decupa a feature em quatro stages (S1 viabilidade -> S2 arquitetura da solucao -> S3 desenho de algoritmo -> S4 spec tecnica), cego a stack (tecnicas no corpo; produtos em `_stack-signals.md`), `non_binding_upstream`, materializando `core/solution-design/{capability}/` em rodadas datadas. Roda **depois** de `/architecture-vision` (a decupagem vive dentro do macro) e **NAO entra** na cadeia `/harness -> /system-planes -> /data-vision -> /devops -> /compliance -> /security` (e per-feature, nao postura transversal). Alimenta as lentes L4/L10/L13 (primarias) + L1/L21/L8/L2 (secundarias) apos `/canonize`, para a modelagem nao deixar a brecha de uma feature sub-especificada.

Adicionalmente (v1.62.0+), quando o briefing/visao descreve um **processo de negocio multi-passo cross-componente** (varios componentes que participam de um fluxo com ordem, dados entre eles, condicoes, retries e estado — ex.: uma compra online = validar pedido -> verificar estoque -> processar pagamento -> gerar nota -> organizar entrega -> confirmar, com a entrega gated pelo pagamento aprovado) E ja existe `core/architecture-vision/` materializado, `briefing-foresight` propoe, **per-processo** (opt-in, fora da cadeia linear):

- **`component-orchestration-writer`** (`/component-orchestration`) — Component Orchestration Writer. Mapeia a saga cross-componente em cinco stages (O1 componentes 1:1 aos bounded contexts -> O2 grafo de orquestracao -> O3 contratos de dados por edge -> O4 guards/retry/erro/HITL -> O5 maquina de estado + compensacoes), cego a stack (padroes no corpo; brokers/engines em `_stack-signals.md`), `non_binding_upstream`, materializando `core/component-orchestration/{process}/` em rodadas datadas. Roda **depois** de `/architecture-vision` (contra o briefing ja com bounded contexts) e **NAO entra** na cadeia `/harness -> /system-planes -> /data-vision -> /devops -> /compliance -> /security` (e decomposicao product-wide, nao postura transversal). Alimenta a Lente 13 (primaria, whole-substrate) + L11/L4/L1/L22 (secundarias) apos `/canonize`, para a modelagem nao receber um processo com gaps entre componentes.

Adicionalmente (v1.46.0+), quando o briefing indica **superficie de dados** — analytics de produto, metricas/eventos de uso, experimentacao, warehouse/relatorios, multi-fonte de dados, ou IA que consome corpora de dados de produto — `briefing-foresight` propoe a composicao com:

- **`briefing-data-vision`** (`/data-vision`) — Data & Analytics Vision Designer. Postura **senior data & analytics architect**. Materializa em `core/data-vision/` os 11 Data Domains applicability-gated + mapa de fronteiras + mapa de fluxo de dados. Faz o pre-gate leve V1-V3 (nao-bloqueante). Consome `core/architecture-vision/` + `core/system-planes/` (planes ⑥/⑬) + `core/harness/` (Memory) como fronteiras — roda **apos** system-planes, **antes** de `/devops`. Fronteira rigida: decide a arquitetura de dados de PRODUTO; o substrato fisico e da Lente 3, a disciplina analitica da Lente 26 (o `_boundary-map.md` fixa o contrato).

Adicionalmente (v1.44.0+), quando o briefing indica que o produto **se destina a operar em producao** — qualquer app web / API / servico / agente / job com deploy, infra, ambientes, CI/CD (gatilho **amplo**, praticamente universal para produtos entregaveis) — `briefing-foresight` propoe a composicao com:

- **`briefing-devops`** (`/devops`) — DevOps & Delivery Architect. Postura **senior platform & delivery engineer**. Materializa em `core/devops/` os 12 DevOps Delivery Domains applicability-gated + invariantes de entrega + mapa de pipeline + platform signals nao-vinculantes. Faz o pre-gate D1-D5 de postura de plataforma (D1 arquetipo obrigatorio). Consome `core/architecture-vision/` + `core/harness/` + `core/system-planes/` + `core/data-vision/` (retention-intent) como insumos — roda **apos** data-vision, **antes** de `/compliance`.

Adicionalmente (v1.68.0+), quando o briefing apresenta **superficie regulatoria nao-trivial** — dado pessoal em multiplas jurisdicoes, setor regulado (saude, financeiro), IA com decisao automatizada, e-commerce / relacao de consumo, acessibilidade exigida por lei, receita tributavel — `briefing-foresight` propoe a composicao com:

- **`briefing-compliance`** (`/compliance`) — Regulatory & Compliance Posture Designer. Postura **senior regulatory & compliance strategist**. Materializa em `core/compliance/` os 12 Compliance Domains applicability-gated + `_regime-map.md` + `_obligation-register.md`. Faz o pre-gate leve C1-C3 (nao-bloqueante: jurisdicoes e mercados-alvo; postura de regime; ambicao de evidencia/auditabilidade). Consome todo o `core/` ja desenhado como insumo — roda **apos** devops, **antes** de `/security`. Fronteira rigida: descreve **a OBRIGACAO** (o QUE cada regime exige do produto); a **mecanica de protecao** que a cumpre e do `/security` (Dominio 11), e a **modelagem** e da Lente 20.

Adicionalmente (v1.27.0+), quando o briefing apresenta **superficie de risco nao-trivial** — app web / API publica, agentes IA, pagamentos, dados pessoais/sensiveis, execucao de codigo gerado/raspado, upload de arquivos, multi-locale com compliance (gatilho **mais amplo** que o agentico) — `briefing-foresight` propoe a composicao com:

- **`briefing-security`** (`/security`) — Security Posture Designer. Postura **senior cybersecurity foresight analyst**. Materializa em `core/security/` os 12 Security Domains applicability-gated + threat model (STRIDE) + invariantes transversais + cobertura OWASP Web/API/LLM. Consome `core/harness/` + `core/system-planes/` + `core/devops/` + `core/compliance/` como insumos — roda **por ultimo** (passada adversarial sobre tudo, inclusive o desenho de entrega), **antes** de `/readiness`. De `core/compliance/` herda as jurisdicoes e regimes ja capturados (o pre-gate S1 e minerado dali) e converte a obrigacao em mecanica de protecao nos Dominios 1/11. Aplica-se a **qualquer arquetipo de projeto**.

Operador nao precisa invocar `/harness`, `/system-planes`, `/data-vision`, `/devops`, `/compliance` ou `/security` manualmente — `/foresight` detecta o gatilho e propoe a composicao. A escolha de aceitar continua humana (Principio 1). A familia transversal recomendada antes da modelagem e `/harness` -> `/system-planes` -> `/data-vision` -> `/devops` -> `/compliance` -> `/security`.

Adicionalmente (v1.41.0+), quando o briefing apresenta **superficie de front-end** — app web, landing page, site institucional, cliente com UI, produto cuja percepcao visual/de marca importa — `briefing-foresight` propoe a composicao com o **grupo transversal de Design (Brand & Front-end)**:

- **`/product-defense`** — a defesa do produto (tese, messaging, lexico canonico por locale). Primeiro substrato.
- **`/brand`** — a identidade de marca em camadas (conceito antes de selecao, arquetipos-lente).
- **`/wireframes`** — o esqueleto de conteudo das paginas (cego a estetica).
- **`/art-direction`** — a personalidade visual e de movimento de cada pagina (contrato de fidelidade para o implementador).

Orquestrado por `/design` (`/design status` mostra o estado; `/design run` percorre a sequencia com gates). A composicao e sugerida, nao imposta — a escolha continua humana. Para projetos que valorizam branding e front-end de alto nivel, a sequencia recomendada antes da modelagem de UI (Lentes 5/6/7/31) e `/product-defense` -> `/brand` -> `/wireframes` -> `/art-direction`.
