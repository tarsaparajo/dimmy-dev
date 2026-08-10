---
name: harness-integration-planes
description: "Skill protocolar canonica (v1.21.0+) dos 14 Integration Planes — fronteiras funcionais do sistema onde o Cognitive Harness se conecta ao mundo. Consumida internamente por briefing-system-planes, lens-22-systems, lens-12-integrations, lens-13-orchestration. NAO invocavel diretamente. Preserva taxonomia canonica: 14 planes, matriz Plane x Harness Dimension, failure modes, eixos de decisao, stack bindings por plane, anti-padroes."
non_user_invocable: true
protocol_skill_role: internal_canonical_reference
---

# Skill Protocolar — 14 Harness Integration Planes

**Tipo:** Skill protocolar interna, nao invocavel diretamente.
**Consumidores primarios:** `briefing-system-planes` (agente de briefing), `lens-22-systems`, `lens-12-integrations`, `lens-13-orchestration`, `lens-17-observability` (lentes de modelagem).
**Consumidores secundarios:** `wave-reviewer`, `spec-reviewer`, `impl-orchestrator`, `briefing-foresight` (quando toca system planes).
**Companheira:** `skills/harness-9-dimensions/SKILL.md` (dimensoes internas do Cognitive Harness), `skills/agent-evaluation-protocol/SKILL.md`.

---

## 1. Filosofia canonica

Um **Cognitive Harness** nao opera isolado — esta embutido em um **sistema** que recebe trabalho do mundo, transforma esse trabalho em algo cognitivamente tratavel, deixa o harness raciocinar e agir, e devolve o resultado de volta ao mundo com garantias de entrega, governanca e observabilidade.

Esse sistema converge, em producao, para uma decomposicao em **planes funcionais** com fronteiras explicitas:

- **Plane** e distinto de **layer** (layer e vertical e estatica; plane e funcional e atravessada por fluxos).
- **Plane** e distinto de **Harness Dimension** (Harness Dimension e responsabilidade interna do harness; plane e volume fisico do sistema).
- **Plane** e distinto de **microservice** (microservice e unidade de deploy; plane e unidade de design).

A escolha do termo **plane** segue a taxonomia canonica de systems engineering e cloud-native architecture (control plane, data plane, management plane em Kubernetes, service mesh, redes); captura precisamente uma fatia funcional ortogonal que atravessa o sistema, distinta de stack vertical.

Um plane bem desenhado cumpre **quatro propriedades canonicas**:

1. Tem **fronteira de contrato explicita** com planes adjacentes.
2. Materializa um **subconjunto identificavel de Harness Dimensions**.
3. Carrega um **conjunto enumeravel de decisoes de integracao**.
4. Endereca uma **familia reconhecivel de failure modes**.

Sistemas mal decompostos misturam planes, e o sintoma caracteristico e *"nao sei onde esse bug mora"*.

### Por que tratar planes como camada a parte (framing canonico)

Os planes existem como **camada transversal propria** — nao sao "so" um agrupamento de dimensoes — por tres razoes que se reforcam:

- **Uma mesma Harness Dimension se manifesta de forma diferente em cada plane.** Permission no plane de Identity & Tenancy (autz de tenant) nao e a Permission do plane de Action via Protocols (autz de tool com side-effect). Projetar Permission/Observability "em geral", sem instancia-la em cada fronteira concreta, e anti-padrao (`dimensao sem plane`).
- **Failure modes sao especificos do plane.** Um plane de eventos falha por reordenacao/duplicacao/perda; um plane de dados falha por inconsistencia/lock; um plane de retrieval falha por recuperacao obsoleta/envenenada. Um plane sem failure mode mapeado e surpresa garantida em producao (anti-padrao `failure-mode orfao`).
- **Decisoes de stack sao ancoradas no plane** (qual fila, qual gateway, qual store) — o binding de tecnologia so faz sentido no nivel do plane, nao no nivel da dimensao.

### Sinal de maturidade (por plane)

Um plane esta maduro quando tem, simultaneamente: **contrato de fronteira declarado** (input/output/side-outputs), **failure modes catalogados** com mitigacao, **binding de stack decidido** (quando a stack ja foi congelada), e **uma linha explicita na matriz Plane x Dimension** (§5). Ter essa matriz **explicita** — saber, por exemplo, como Observability (09) se materializa no Event Plane vs no Tool Execution Plane — e o que separa um sistema "que integra" de um sistema "que sabe onde cada bug mora". Anti-padroes canonicos da imaturidade: **plane implicito** (integracao que existe mas nao foi nomeada como plane — ninguem conhece seus contratos nem failure modes) e **failure-mode orfao** (plane sem modo de falha mapeado).

---

## Gramatica dos glifos ①–⑭ (v1.94.0+)

Os glifos circulados **①–⑭ sao reservados aos 14 Integration Planes** — nao sao ornamento, e nao sao reusaveis para numerar outra coisa. Reusa-los noutra escala produz um documento onde `③` significa duas coisas conforme a tabela em que aparece.

**A regra que resolve a ambiguidade que sobra:** numa celula de habitacao — a tabela que diz *quais planes um componente habita* —, **o glifo AFIRMA e nunca nega**.

- **Glifo presente** = *"este componente habita este plane"*. Afirmacao positiva, conferivel.
- **Celula vazia** = *"nao afirmado aqui"*, e **nao** *"nao habita"*. A ausencia pode ser desconhecimento, pode ser irrelevancia, pode ser omissao — e as tres sao indistinguiveis.

Ler a celula vazia como negacao e o erro que a regra existe para impedir, porque ele transforma **falta de informacao em informacao**. Quando a negacao for de fato o que se quer dizer, ela e **escrita** (`—` com nota, ou uma linha de exclusao explicita), nunca deixada por conta do branco.

### Autoridade tabela vs bullets — declarada no proprio artefato

Um mesmo fato costuma aparecer **duas vezes** no documento: na tabela (compacto, mecanicamente contavel) e na prosa em bullets (com o porque). Elas divergem com o tempo, e quando divergem **nada diz qual manda**.

O caso medido e instrutivo: uma recontagem **mecanica** sobre a tabela deu um numero **cinco unidades** menor que a prosa — e a **tabela estava certa**. A prosa carregava itens que haviam saido do escopo e ninguem removeu, porque remover prosa e mais trabalhoso que remover uma linha, e nada obrigava.

**Todo artefato que carrega as duas formas declara qual e a autoridade**, no proprio corpo, junto da tabela:

> **Autoridade:** a tabela. Divergencia entre tabela e prosa e defeito da prosa.

Sem essa declaracao, quem recontar mecanicamente vai achar que **errou** — e vai "corrigir" o metodo certo para reproduzir o numero errado.

## 2. Legenda canonica

### 2.1 Harness Dimension tags

| Tag | Dimensao | Responsabilidade |
|---|---|---|
| `Id` | Identity | Quem o agente e — principios, persona, valores, system prompt, escopo de autoridade |
| `Cx` | Context | O que o agente sabe agora — retrieval, janela ativa, grounding, provenance, freshness |
| `M` | Memory | Estado persistente entre invocacoes — tiers, retention, conflict resolution |
| `S` | Skills | Capacidades reutilizaveis — specs, discovery, staged loading, composition, versioning |
| `P` | Protocols | Interfaces deterministicas com sistemas externos — schemas, error semantics, circuit breaking |
| `Cm` | Communication | Conversa com humanos e com outros agentes — clarificacao, handoff, progress, refusal |
| `Pe` | Permission | O que o agente pode fazer — sandboxing, isolation, HITL gates, scoping, audit trail |
| `C` | Control | Limites operacionais — recursion bounds, cost ceilings, timeout, rate limit, backpressure |
| `O` | Observability | Visibilidade — structured logging, traces, evals, replay, drift, cost attribution, alerting |

### 2.2 Convencao de contrato de fronteira

Todo plane declara um **contrato de entrada** (o que recebe do plane anterior) e um **contrato de saida** (o que entrega para o proximo). Contratos sao **tipados, versionados e auditaveis**. Atravessar fronteira sem contrato e a forma mais comum de bug invisivel em sistemas com harness.

---

## 3. Mapa dos 14 Planes canonicos

```mermaid
flowchart TB
    EXT["ATORES EXTERNOS (cross-cutting)<br/>Usuario humano · Sistemas terceiros · Operador<br/>Provedor de modelo · Auditores · Tempo"]

    P1["① CHANNEL<br/>Surface + Provider abstr.<br/>[P+Pe+Id]"]
    P2["② EDGE & ADMISSION<br/>Validation + Webhook check<br/>[P+Pe+C]"]
    P3["③ DURABLE WORKFLOW<br/>Queue + Worker + Saga<br/>[C+P+O]"]
    P4["④ PRE-PROCESSING<br/>Normalizacao + STT/OCR/VLM<br/>[Cx+P+S]"]
    P5["⑤ IDENTITY & TENANCY<br/>IdP + Policy + Agent identity<br/>[Id+Pe+Cx]"]
    P6["⑥ CONTEXT ASSEMBLY<br/>Multi-memory retrieve + RAG<br/>[Cx+M+C]"]
    P7["⑦ REASONING & PLANNING<br/>Planner + Skill router + Subagent<br/>[S+Cx+C+Id]"]
    P8["⑧ ACTION via PROTOCOLS<br/>MCP/A2A + Schema + Policy<br/>[P+Pe+C+S]"]
    P9["⑨ HUMAN OVERSIGHT<br/>Approval gate + HITL<br/>[Cm+Pe+C]"]
    P10["⑩ OBSERVABILITY & FEEDBACK<br/>Trace + Evals + Drift<br/>[O+Cm]"]
    P11["⑪ OUTBOUND & DELIVERY<br/>Send + retry + DLQ<br/>[P+C+O+Cm]"]
    P12["⑫ OPERATIONS & ADMIN<br/>Admin console + Runbook<br/>[O+Cm+Pe+C]"]
    P13["⑬ STATEFUL PERSISTENCE<br/>Conv state + Memory tiers + Audit log<br/>[M+O+Pe+Id]"]
    P14["⑭ CROSS-CUTTING<br/>Vault + Flags + Telemetry + Schema reg.<br/>[All dimensions]"]

    EXT --> P1
    P1 --> P2 --> P3 --> P4 --> P5 --> P6 --> P7 --> P8 --> P9 --> P10 --> P11 --> P12

    P13 -.-> P1
    P13 -.-> P5
    P13 -.-> P7
    P13 -.-> P10
    P14 -.-> P1
    P14 -.-> P7
    P14 -.-> P8
    P14 -.-> P10
```

Trabalho entra pelo channel (①), atravessa edge (②), entra em fila duravel (③), e normalizado (④), recebe identidade e tenancy (⑤), tem contexto montado (⑥), e raciocinado pelo harness (⑦), gera acoes via protocols (⑧), passa por gates humanos quando necessario (⑨), e observado em runtime (⑩), responde de volta ao mundo (⑪), e tudo isso e visivel ao operador via console (⑫). Dois planes transversais (⑬ e ⑭) cortam o fluxo verticalmente.

---

## 4. Catalogo canonico dos 14 Planes

### Plane ① — CHANNEL (Surface + Provider Abstraction)

**Harness Dimensions materializadas:** `[P+Pe+Id]`

**Funcao:** Receber e enviar trabalho atraves das superficies pelas quais o usuario ou sistema externo toca o harness — web, mobile, voz, messaging, API publica, IDE, embedded UI, headless. Cada superficie carrega protocolo proprio e restricoes proprias.

**Por que e plane separado:** O channel e o ponto onde o protocolo do mundo externo encontra o protocolo do sistema. Sua restricao e estrutural (ACK timeout do provedor, sync vs async nativo, fidelidade de modalidade, presenca/ausencia de thread nativa) e nao pode ser delegada para outros planes. Isolar o Channel Plane preserva swappability de provedor e permite que o restante do sistema seja channel-agnostico.

**Componentes recorrentes:** Surface protocol handler, Provider adapter, Capability advertiser, Modality classifier inicial, Identity carrier.

**Eixos de decisao canonicos:**
1. Single-channel vs multi-channel.
2. Sincrono vs assincrono nativo.
3. Provider oficial vs gateway intermediario.
4. Modalidade unificada vs separada por canal.
5. Capability advertisement explicito vs implicito.

**Stack bindings comuns:**
- HTTP/REST ingress: Nginx, Envoy, Kong, Cloudflare, AWS API Gateway, Cloud Run.
- WebSocket/streaming: Socket.IO, native WS, SSE, gRPC streaming.
- Voice/telephony: Twilio Voice, Vonage, LiveKit, Daily, Pipecat.
- Messaging: Meta Cloud API, Twilio, MessageBird, providers regionais.
- IDE/agent surfaces: LSP, MCP transport, A2UI, AG-UI.
- API publishing: OpenAPI gateway, GraphQL, gRPC.

**Anti-padroes canonicos:**
- **Provider lock-in implicito** — planes posteriores conhecem detalhes do envelope do provedor. Sintoma: troca de provedor exige refactor cascata. Mitigacao: adapter contract estrito desde dia 1.
- **ACK timeout do provedor** — provedor exige resposta em ~5s, processamento demora mais. Sintoma: provedor reentrega ou marca como falha. Mitigacao: ACK rapido + delegacao imediata para Durable Workflow.
- **Provider spoofing** — atacante falsifica origem do canal. Sintoma: acoes em nome de usuario ilegitimo. Mitigacao: signature verification no Edge Plane.
- **Modalidade nao suportada chega silenciosamente** — video em canal so de texto descartado. Sintoma: usuario acha que enviou algo que nunca foi processado. Mitigacao: rejeicao explicita com mensagem.

**Contratos de fronteira:**
- **Input:** payload nativo do canal (vendor-specific envelope + payload).
- **Output:** `CanonicalInboundMessage { source, sender_credential, modality, payload, timestamp, channel_metadata }` para Edge Plane.
- **Reverse:** `CanonicalOutboundMessage` recebida do Outbound Plane traduzida para envelope do canal.

---

### Plane ② — EDGE & ADMISSION

**Harness Dimensions materializadas:** `[P+Pe+C]`

**Funcao:** Decidir, na borda externa do sistema, se uma mensagem entrante merece consumir recursos cognitivos. Valida payload, verifica assinatura, aplica rate limit grosseiro, detecta duplicatas, debounce e normaliza antes de qualquer cognicao.

**Por que e plane separado:** Toda decisao tomada aqui evita custo a jusante. Misturar admissao com pre-processamento tira a possibilidade de rejeicao barata; misturar com workflow consome slots de fila com lixo. O Edge Plane e o filtro de eficiencia do sistema e o ponto onde defesas contra abuso, replay e bot-vs-bot precisam morar.

**Componentes recorrentes:** Schema validator, Signature/auth verifier, Replay protection, Rate limiter externo, Idempotency key handler, Debouncer/batcher, Normalizer estrutural.

**Eixos de decisao canonicos:**
1. Fail-closed vs fail-open na validacao.
2. Rate limit por sender vs sessao vs tenant.
3. Debounce no Edge vs no Workflow.
4. Sincrono vs assincrono na admissao.
5. Idempotency key obrigatoria vs opcional.

**Stack bindings comuns:**
- Schema validation: JSON Schema, Zod, Ajv, Protobuf, Pydantic, Cerberus.
- Rate limiting: Redis token bucket, Envoy rate limit, Cloudflare, Kong.
- Webhook signature: HMAC nativo, Svix, Stripe SDK pattern.
- Replay protection: Redis nonce cache, DynamoDB TTL.
- Idempotency: Stripe-style keys, message_id no banco, ETag header.
- Debounce/batch: In-memory window, Redis sorted set, Kafka batching.

**Anti-padroes canonicos:**
- **Bot-vs-bot cost loop** — dois agentes se respondendo ate esgotar orcamento. Mitigacao: rate limit por sender + deteccao de eco semantico.
- **Replay attack** — atacante reenvia webhook capturado. Mitigacao: nonce + janela temporal + assinatura.
- **Duplicate delivery silenciosa** — provedor entrega duas vezes. Mitigacao: idempotency key obrigatoria.
- **Schema drift sem alerta** — provedor muda formato, trafego cai a zero invisivel. Mitigacao: alerta sobre reject rate.

**Contratos de fronteira:**
- **Input:** `CanonicalInboundMessage` do Channel Plane.
- **Output:** `AdmittedMessage { canonical_message, admission_metadata { signature_verified, rate_limit_state, idempotency_key, debounce_group_id, admission_timestamp } }` para Durable Workflow.
- **Side outputs:** rejection events para Observability; metrics para Operations.

---

### Plane ③ — DURABLE WORKFLOW

**Harness Dimensions materializadas:** `[C+P+O]`

**Funcao:** Garantir que trabalho admitido jamais desaparece. Persiste cada unidade em fila duravel, distribui para workers com lease, permite retry com backoff, encaminha falhas para dead-letter, coordena execucao de multiplos passos como saga quando o fluxo exige.

**Por que e plane separado:** Cognicao cara (LLM) e estocastica e lenta; sistemas reais precisam tolerar quedas de processo, deploy, picos de trafego. Sem plane duravel, qualquer falha em fluxo cognitivo e perda de trabalho. Misturar fila com pre-processamento mistura escalabilidade com transformacao.

**Componentes recorrentes:** Durable queue, Worker pool, Lease manager, Retry policy engine, Dead-letter handler, Saga orchestrator, Checkpointer.

**Eixos de decisao canonicos:**
1. Postgres-as-queue vs broker dedicado.
2. At-least-once vs exactly-once.
3. Workflow framework vs codigo puro.
4. Ordering global vs por particao vs sem ordering.
5. Saga orquestrada vs coreografada.

**Stack bindings comuns:**
- Postgres-as-queue: PGMQ (Supabase), Restate, custom SKIP LOCKED, river.
- Broker: Kafka, Pulsar, RabbitMQ, Redis Streams, NATS JetStream, SQS.
- Workflow/durable execution: Temporal, Restate, Kestra, Inngest, AWS Step Functions.
- Worker frameworks: Celery, RQ, Sidekiq, BullMQ, Hatchet.
- Lease/locking: Redis Redlock, Postgres advisory locks, ZooKeeper.

**Anti-padroes canonicos:**
- **Duplicate processing** — race em claim atomico. Mitigacao: claim atomico com lock + idempotencia no handler.
- **Lost work em crash** — worker morre sem ack/requeue. Mitigacao: lease com timeout.
- **Retry storm** — falha downstream causa todos retentando. Mitigacao: backoff exponencial com jitter + circuit breaker.
- **Dead-letter silenciosa** — DLQ enche sem alerta. Mitigacao: alerta proativo + admin console inspecionavel.
- **Saga inconsistente** — passo intermediario falha apos efeitos parciais. Mitigacao: compensacao explicita por passo + invariantes pos-saga.

**Contratos de fronteira:**
- **Input:** `AdmittedMessage` do Edge.
- **Output:** `ProcessableWorkItem { admitted_message, attempt_number, lease_id, saga_state? }`.
- **Failure output:** `DeadLetterRecord` para inspecao humana.

---

### Plane ④ — PRE-PROCESSING

**Harness Dimensions materializadas:** `[Cx+P+S]`

**Funcao:** Garantir que tudo que chega no plane cognitivo ja e representacao semanticamente tratavel pelo modelo. Transcodifica modalidades (audio->texto via STT, imagem->descricao via vision/OCR), classifica intencao grosseira, normaliza vocabulario e formato, dispara fallback automatico quando entrada esta fora do envelope cognitivo.

**Por que e plane separado:** Cognicao feita pelo harness e cara; transcodificacao e barata e tem semantica deterministica. Isolar pre-processamento permite trocar modelos de STT/vision sem mexer no agente.

**Componentes recorrentes:** Modality classifier, STT engine, OCR engine, Vision-language captioner, Structured data parser, PII detector/redactor, Language detector, Coarse intent classifier, Quality gate.

**Eixos de decisao canonicos:**
1. STT no plane vs no canal vs no modelo multimodal.
2. Cloud STT vs local STT.
3. PII redaction obrigatoria vs opcional.
4. Intent classification antes vs durante o agente.
5. Fallback automatico vs sempre ao humano.

**Stack bindings comuns:**
- STT cloud: OpenAI Whisper API, AssemblyAI, Deepgram, Google Speech, Azure Speech.
- STT local: Whisper, Vosk, faster-whisper, Wav2Vec2.
- OCR: Tesseract, AWS Textract, Google Vision OCR, Azure Form Recognizer, PaddleOCR.
- Vision captioning: GPT-4V, Claude vision, Gemini vision, LLaVA.
- PII detection: Presidio, AWS Comprehend, custom regex+ML.
- Intent classification: scikit-learn, Cohere classify, OpenAI classification.

**Anti-padroes canonicos:**
- **Transcricao silenciosamente errada** — STT troca palavras crucial sem flagar baixa confianca. Mitigacao: thresholds de confidence + reconfirmacao.
- **PII vaza para modelo externo** — redactor falha. Mitigacao: defense in depth + segundo passe + audit log.
- **Modalidade nao suportada vira ruido** — video cai em pipeline de imagem. Mitigacao: classifier explicito + rejeicao com mensagem.
- **Idioma errado roteia para skills erradas** — language detect erra variante. Mitigacao: fallback explicito + override por configuracao do tenant.

**Contratos de fronteira:**
- **Input:** `ProcessableWorkItem` do Durable Workflow.
- **Output:** `NormalizedCognitiveInput { sender_id, canonical_text, modality_metadata, language, pii_redactions_applied, coarse_intent?, source_provenance }`.

---

### Plane ⑤ — IDENTITY & TENANCY

**Harness Dimensions materializadas:** `[Id+Pe+Cx]`

**Funcao:** Resolver, antes que qualquer cognicao ou retrieval ocorra, tres perguntas: quem e o usuario, em qual tenant ele opera, qual e a identidade do agente que vai atende-lo. Daqui em diante, todo acesso a dado, skill ou ferramenta carrega esses tres identificadores como dimensao obrigatoria.

**Por que e plane separado:** Identidade do usuario e identidade do agente sao ortogonais e ambas precisam estar definidas antes do retrieval. Misturar tenant resolution com retrieval gera bugs em que dado de outro tenant escapa porque o filtro foi aplicado depois da query.

**Componentes recorrentes:** User identity resolver, Tenant resolver, Policy engine, Agent identity binder, Capability entitlement loader, Geographic/regulatory scope tagger.

**Eixos de decisao canonicos:**
1. IdP corporativo vs sistema proprio.
2. Tenant resolution antes vs durante o retrieval.
3. Multi-tenant por namespace logico vs deploy separado.
4. Policy hardcoded vs declarativo.
5. Agent identity unica vs por tenant.

**Stack bindings comuns:**
- IdP: Auth0, Okta, Entra ID, Cognito, Keycloak, FusionAuth.
- Federation: SAML 2.0, OIDC, SCIM.
- Policy engine: OPA, Cedar, Casbin, Oso, custom Python.
- Tenant mapping: Postgres, Redis cache.
- System prompt versioning: Git + CI, prompt management tools, Postgres versioned.
- Entitlements: Stripe Entitlements, Feature flag platform.

**Anti-padroes canonicos:**
- **Cross-tenant leak** — query passa por filtro errado. Mitigacao: tenant_id como dimensao obrigatoria, fail-closed.
- **Identidade do agente inconsistente** — persona diferente em deploys distintos. Mitigacao: system prompt versionado + teste regressao.
- **Policy desatualizada** — regra obsoleta concede acesso indevido. Mitigacao: versionamento + revisao periodica + deny-by-default.
- **Default fallback inseguro** — sender nao mapeado cai em tenant padrao. Mitigacao: default = rejeitar, excecao explicita.

**Contratos de fronteira:**
- **Input:** `NormalizedCognitiveInput` do Pre-Processing.
- **Output:** `ScopedCognitiveContext { user_id, tenant_id, agent_identity_ref, capability_entitlements, jurisdictional_scope, policy_decision_trace, normalized_input }`.

---

### Plane ⑥ — CONTEXT ASSEMBLY

**Harness Dimensions materializadas:** `[Cx+M+C]`

**Funcao:** Montar o contexto que o harness vai usar para raciocinar sobre este turno. Combina recuperacao de memoria persistente (semantica, episodica, personalizada), contexto da sessao corrente, fatos do mundo (RAG), provenance de cada fragmento e budget management para que tudo caiba na janela.

**Por que e plane separado:** Contexto e o recurso mais escasso da execucao; sua montagem precisa ser orcamentada, hierarquizada e auditada. Misturar com reasoning tira a possibilidade de medir o que entrou no prompt vs o que foi gerado pelo modelo.

**Componentes recorrentes:** Episodic memory retriever, Semantic memory retriever, Personalized memory retriever, Working context loader, Live RAG bridge, Provenance + freshness annotator, Context budget manager, Compressor/summarizer.

**Eixos de decisao canonicos:**
1. Vector store unico vs multiplos.
2. Retrieval flat vs GraphRAG vs hierarchical.
3. Compressao dentro do plane vs no modelo.
4. Provenance obrigatorio vs opcional.
5. Live RAG ativo vs passivo.

**Stack bindings comuns:**
- Vector store: Pinecone, Weaviate, Qdrant, Milvus, Chroma, pgvector, LanceDB, FAISS, Vespa.
- Graph store: Neo4j, Memgraph, ArangoDB, Neptune, NebulaGraph.
- RAG frameworks: LlamaIndex, LangChain, Haystack, GraphRAG (Microsoft), R2R.
- Reranker: Cohere Rerank, BGE rerankers, ColBERT, Voyage Rerank.
- Embedding models: OpenAI text-embedding-3, Cohere, Voyage, Jina, BGE, E5.
- Working context: Postgres/SQLite checkpointer, Redis session.
- Live RAG: Brave Search API, You.com, Tavily, Exa, ChatGPT search.

**Anti-padroes canonicos:**
- **Retrieval error sobre contexto certo** — modelo raciocina corretamente sobre contexto errado. Mitigacao: reranker + thresholds + eval continuo de retrieval.
- **Lost in the middle** — janela longa, conteudo critico no meio, modelo ignora. Mitigacao: priorizacao explicita + compressao agressiva.
- **Provenance perdido** — fragmento sem fonte. Mitigacao: provenance obrigatorio.
- **Context staleness** — memoria antiga injetada como atual. Mitigacao: timestamp visivel + freshness policy.

**Contratos de fronteira:**
- **Input:** `ScopedCognitiveContext` do Identity.
- **Output:** `AssembledContext { working_context, retrieved_fragments[], live_rag_results[], provenance_map, budget_state, compression_applied[] }`.

---

### Plane ⑦ — REASONING & PLANNING

**Harness Dimensions materializadas:** `[S+Cx+C+Id]`

**Funcao:** Receber contexto montado, executar o ciclo de raciocinio do harness (planejamento, decomposicao, escolha de skill apropriada, eventual delegacao a subagentes), produzir um plano de acoes ou uma resposta direta. E o plane onde a cognicao estocastica acontece, sob limites de control explicitos.

**Por que e plane separado:** Reasoning e o plane estocastico do sistema. Isola-lo permite: substituir modelo sem mexer no resto, aplicar control rigoroso sobre recursao e custo, instrumentar trace especifico do raciocinio, tratar planejamento como artefato inspecionavel e versionavel.

**Componentes recorrentes:** Planner node, Skill router, Skill registry client, Subgraph executor, Subagent dispatcher, Recursion guard, Action proposal emitter.

**Eixos de decisao canonicos:**
1. Planner separado vs ReAct integrado.
2. Skill router deterministico vs LLM-as-router.
3. Subagent vs sub-skill.
4. Modelo grande sempre vs hierarquia (router barato -> executor caro).
5. Plano materializado como artefato vs ephemeral.

**Stack bindings comuns:**
- Agent framework: LangGraph, LangChain, LlamaIndex Agents, AutoGen, CrewAI, MetaGPT, Pydantic AI, Mastra.
- State machine substrate: LangGraph StateGraph, XState, Temporal workflow.
- Skill specs: SKILL.md (Anthropic), AGENTS.md, OpenAI Assistants instructions.
- Skill registry: Git + CI, Postgres, marketplace dedicado.
- Subagent dispatch: LangGraph Send, OpenAI Swarm, AutoGen GroupChat.
- Cost/recursion control: Tokens + USD ceiling middleware, recursion_limit do framework.

**Anti-padroes canonicos:**
- **Runaway recursion** — subagente chama subagente. Mitigacao: recursion_limit duro + cost ceiling + alerta.
- **Skill bloat saturando contexto** — todas skills carregadas. Mitigacao: staged loading.
- **Procedural guidance error** — skill seguida fielmente mas errada. Mitigacao: failure-driven revision + eval continuo.
- **Plano implicito** — agente raciocina sem produzir plano explicito. Mitigacao: planner como no separado com output materializado.
- **Drift de persona** — em sessoes longas, modelo perde tom/escopo. Mitigacao: reinjecao periodica do system prompt versionado.

**Contratos de fronteira:**
- **Input:** `AssembledContext` + `agent_identity_ref`.
- **Output:** `ActionProposal { target_protocol, args, rationale, reversibility_hint, estimated_cost, requires_approval_hint }`.
- **Alternative output:** `DirectResponse` (sem acao externa, vai direto para Outbound).

---

### Plane ⑧ — ACTION via PROTOCOLS

**Harness Dimensions materializadas:** `[P+Pe+C+S]`

**Funcao:** Receber proposta de acao do reasoning, validar contra contratos de protocolo, aplicar policy de permission no ponto de invocacao, invocar o sistema externo de forma deterministica, capturar resultado e retornar ao fluxo. Materializa o ponto onde intencao estocastica vira chamada tipada.

**Por que e plane separado:** Reasoning e estocastico; sistemas externos sao deterministicos. Sem plane dedicado, intencao do modelo bate direto contra schemas externos e quebra silenciosamente. Este plane e a fronteira de seguranca onde **lethal trifecta defense** (dados sensiveis + saida externa + execucao nao auditada) e interceptada antes da invocacao.

**Componentes recorrentes:** Protocol gateway multiplexer, MCP client/server fleet, A2A dispatcher, Schema validator, Policy enforcer in-flight, Credential broker, Invocation executor, Response normalizer.

**Eixos de decisao canonicos:**
1. MCP nativo vs OpenAPI tradicional.
2. Policy enforcement inline vs sidecar.
3. Credential broker dedicado vs env vars.
4. Circuit breaker por destino vs global.
5. Resposta normalizada vs raw passthrough.

**Stack bindings comuns:**
- Agent-Tool protocol: MCP (Anthropic) + servers, ToolUniverse, OpenAPI gateways, JSON-RPC custom.
- Agent-Agent rich: A2A (Google) + agent cards, MetaGPT messaging, AutoGen.
- Agent-Agent light: ACP (IBM) sobre REST.
- Agent-Agent federated: ANP, DID-based custom.
- Vertical protocols: UCP commerce, AP2 payments (Mandates).
- Policy engine: OPA, Cedar, Casbin, custom Python middleware.
- Credential broker: HashiCorp Vault, AWS Secrets Manager, Doppler, 1Password Connect, Infisical.
- Circuit breaker: Resilience4j, Polly, Hystrix legacy, Envoy.

**Anti-padroes canonicos:**
- **Lethal trifecta** — dado sensivel + saida externa + execucao nao auditada coincidem. Mitigacao: defense in depth.
- **Action-schema error** — intent correta mas output viola contrato. Mitigacao: schema validation fail-fast.
- **Protocol spoofing** — endpoint falsificado entra no fleet. Mitigacao: signature verification + capability provenance.
- **Credential leak via prompt** — secret aparece em prompt e vaza em log. Mitigacao: credential broker injeta out-of-band.
- **Cascading external failure** — vendor cai, agente retenta, satura. Mitigacao: circuit breaker per destination.

**Contratos de fronteira:**
- **Input:** `ActionProposal` do Reasoning.
- **Output:** `ActionResult { success, payload, error?, latency, cost, audit_trail }`.

---

### Plane ⑨ — HUMAN OVERSIGHT & APPROVAL

**Harness Dimensions materializadas:** `[Cm+Pe+C]`

**Funcao:** Interromper o fluxo do agente em pontos pre-definidos para que um humano inspecione, aprove, edite ou rejeite a acao proposta antes de execucao. Materializa human-in-the-loop como plane de primeira classe.

**Por que e plane separado:** HITL nao e detalhe de Permission; e um plane temporal que mantem estado persistido enquanto espera intervencao humana, frequentemente por minutos ou dias. Este plane e o unico lugar onde o tempo do humano e o tempo da maquina conversam.

**Componentes recorrentes:** Approval policy classifier, Interrupt mechanism, Approval UI, Notification dispatcher, Timeout policy, Decision auditor, Hook chain integrator.

**Eixos de decisao canonicos:**
1. Approval sincrono vs assincrono.
2. Sempre approval vs approval seletivo.
3. Inbox compartilhado vs por usuario.
4. Edicao permitida vs apenas aprovar/rejeitar.
5. Timeout para rejeicao vs para aprovacao default.

**Stack bindings comuns:**
- Interrupt mechanism: LangGraph interrupt(), Temporal signal, custom durable wait, Inngest events.
- Approval UI: Custom dashboard, Retool, Tooljet, Slack interactive messages, Linear/Jira integration.
- Notification: Push (FCM/APNS), Twilio SMS, SendGrid email, Slack/Teams webhook, PagerDuty.
- Hooks: LangGraph hook system, Claude Code PreToolUse/PostToolUse, custom middleware.
- Decision audit: Append-only Postgres, event store, immutable log.

**Anti-padroes canonicos:**
- **Approval bottleneck** — fila cresce mais rapido que humano revisa. Mitigacao: classifier agressivo + auto-approve para reversiveis.
- **Rubber-stamping (approval fatigue)** — humano aprova tudo sem olhar. Mitigacao: rotacao de revisores + diff visivel + amostragem de auditoria.
- **Estado perdido no resume** — checkpoint incompleto. Mitigacao: checkpoint completo + teste de resume.
- **Notificacao ignorada** — humano nao ve a tempo. Mitigacao: escalonamento progressivo + multi-canal.

**Contratos de fronteira:**
- **Input:** `ActionProposal` ou `ActionResult` com `requires_approval = true`.
- **Output:** `ApprovalDecision { approved, edited_args?, decided_by, decided_at, rationale, latency_in_queue }`.

---

### Plane ⑩ — OBSERVABILITY & FEEDBACK

**Harness Dimensions materializadas:** `[O+Cm]`

**Funcao:** Capturar, agregar e analisar o que o sistema fez em runtime, e fechar o ciclo de feedback que retroalimenta memory, skills e configuracao. Distinta de logs operacionais simples — este plane e a fonte de verdade da historia do sistema e o substrato sobre o qual evals, drift detection e melhoria incremental se ancoram.

**Por que e plane separado:** Logs e metricas sao frequentemente tratados como subproduto; em sistemas com harness, eles sao o produto principal de auditabilidade. Sem plane dedicado, observability vira instrumentacao ad hoc em cada plane, dificultando agregacao cross-plane, replay fiel e deteccao de drift.

**Componentes recorrentes:** Telemetry collector, Trace store, Metrics aggregator, Eval runner, Drift detector, Feedback loop processor, Alerting engine, Replay harness.

**Eixos de decisao canonicos:**
1. Trace por componente vs trace cross-plane.
2. Eval em runtime vs apenas pre-deploy.
3. Dashboards self-hosted vs SaaS.
4. Drift detection automatica vs alertas humanos.
5. Logs full payload vs sampled.

**Stack bindings comuns:**
- Trace platform: LangSmith, Langfuse, Helicone, Phoenix (Arize), Datadog APM, Honeycomb, custom OTel.
- OTel collector: OpenTelemetry Collector, Vector, Fluent Bit.
- Metrics store: Prometheus, VictoriaMetrics, Datadog, Grafana Cloud, Influx.
- Logs store: Elastic, Loki, Splunk, Datadog Logs, CloudWatch.
- Eval framework: agentevals (LangChain), Braintrust, Promptfoo, RAGAS, custom rubrics.
- LLM-as-judge: Claude/GPT como judge, especializados (Prometheus-Eval), self-hosted.
- Drift detection: Evidently, WhyLabs, custom statistical tests, Arize.
- Alerting: PagerDuty, Opsgenie, Grafana Alerts, Prometheus Alertmanager.

**Anti-padroes canonicos:**
- **Cego ao raciocinio** — so logging de saida. Mitigacao: capturar reasoning trace explicitamente.
- **Drift silencioso** — qualidade degrada sem alerta. Mitigacao: drift detection automatica + eval continuo.
- **Replay impossivel** — input/state/seed nao capturados. Mitigacao: replay-fidelity como requisito.
- **Cost attribution opaca** — gasto total visivel, por skill nao. Mitigacao: attribution por span.
- **SLO sem dono** — metricas sem responsavel. Mitigacao: SLO ownership formal.

**Contratos de fronteira:**
- **Input:** stream de eventos estruturados de todos os outros planes.
- **Output:** traces persistidos, metricas agregadas, eval scores, drift signals, alertas.

---

### Plane ⑪ — OUTBOUND & DELIVERY

**Harness Dimensions materializadas:** `[P+C+O+Cm]`

**Funcao:** Receber a resposta final do harness e entrega-la de volta ao mundo externo atraves do canal apropriado, com retry, ACK validation, dead-letter e marcacao de done. Materializa o ponto onde o sistema fecha o ciclo da mensagem recebida.

**Por que e plane separado:** Entrega nao e trivial: provedores caem, ACKs falham, retries precisam ser idempotentes, dead-letter precisa ser inspecionavel. Misturar com Channel confunde envio com recebimento; misturar com Action trata entrega ao usuario como apenas mais um tool call.

**Componentes recorrentes:** Response shaper, Channel router, Outbound sender, ACK validator, Failure handler, State updater, TTS engine, Streaming controller.

**Eixos de decisao canonicos:**
1. Streaming vs whole response.
2. Same channel vs multi-channel.
3. Citations sempre vs opcionais.
4. Retry agressivo vs conservador.
5. Mark done sync vs async.

**Stack bindings comuns:**
- TTS: OpenAI TTS, ElevenLabs, Cartesia, Google TTS, Azure Neural.
- Streaming: SSE, gRPC streaming, WebSocket, AG-UI typed events.
- Outbound retry: Tenacity, Polly, lib do framework.
- Delivery tracking: Provider webhook callbacks, custom polling, message_id tracking.
- Cross-channel: OneSignal, Firebase, SendGrid/Postmark, Slack/Teams.
- Localization: i18n libs (react-intl, next-intl), gettext.

**Anti-padroes canonicos:**
- **Silent delivery failure** — provedor retorna OK mas mensagem nunca chega. Mitigacao: read receipt + heartbeat + reconciliation.
- **Duplicate delivery** — retry sem idempotencia. Mitigacao: idempotency key por delivery.
- **Retry storm em vendor down** — Mitigacao: circuit breaker + backoff agressivo.
- **DLQ silencioso** — entrega falha sem alerta. Mitigacao: alerta + revisao obrigatoria.
- **Tom inadequado por locale** — Mitigacao: locale explicitamente carried.

**Contratos de fronteira:**
- **Input:** `FinalResponse { content, format_hints, target_channel?, citations, locale, persona_ref }`.
- **Output:** chamada ao provedor de saida (volta ao Channel).

---

### Plane ⑫ — OPERATIONS & ADMIN

**Harness Dimensions materializadas:** `[O+Cm+Pe+C]`

**Funcao:** Dar ao operador humano os instrumentos para observar, intervir e ajustar o sistema em runtime sem mudanca de codigo. Nao e dashboard analitico — e admin console com poderes mediados, runbooks vivos e intervencao cirurgica.

**Por que e plane separado:** Observability produz dados; Operations consome em interfaces feitas para humanos tomarem decisao. Admin console precisa de modelo de permissoes proprio, runbooks ligados a alertas, instrumentos de intervencao (kill switch, retry manual, edicao de configs).

**Componentes recorrentes:** Live queue view, Conversation inspector, Intervention console, Config editor, Runbook engine, Post-mortem template, User/tenant administration, Operator audit log.

**Eixos de decisao canonicos:**
1. Console custom vs ferramenta off-the-shelf.
2. Live update vs polling.
3. Intervencoes simples vs gated.
4. Runbooks como markdown vs executaveis.
5. Console compartilhado entre tenants vs por tenant.

**Stack bindings comuns:**
- Admin UI: Retool, Tooljet, Forest Admin, Internal, AdminJS, custom React/Vue.
- Dashboards: Grafana, Metabase, Lightdash, Superset.
- Runbook engine: Rundeck, custom Markdown + GitOps, Slack ChatOps.
- Operator auth: Auth0 dashboard, Okta, custom RBAC.
- Audit log UI: Custom Postgres view, Grafana Loki, Datadog Logs.
- Notification ops: PagerDuty, Opsgenie.
- Incident management: FireHydrant, incident.io, Rootly.

**Anti-padroes canonicos:**
- **Console sem acao** — dashboards bonitos, nenhum botao. Mitigacao: acoes como first-class.
- **Sem audit de operador** — accountability perdida. Mitigacao: operator audit log obrigatorio.
- **Runbook desatualizado** — operador segue passos quebrados. Mitigacao: runbook vinculado a versao + revisao periodica.
- **Privilegio excessivo de operador** — todos podem tudo. Mitigacao: RBAC granular + dual approval.
- **Ausencia de kill switch** — incidente continua escalando. Mitigacao: kill switch evidente, testado periodicamente.

**Contratos de fronteira:**
- **Input:** telemetry + traces + alertas do Observability; state via APIs read-only.
- **Output:** acoes de intervencao que atravessam planes (pause workers, edit config, replay session); cada acao carrega operator_id + justificativa.

---

### Plane ⑬ — STATEFUL PERSISTENCE (transversal)

**Harness Dimensions materializadas:** `[M+O+Pe+Id]`

**Funcao:** Manter o estado persistente do sistema entre invocacoes: conversation state, memory tiers (working/episodic/semantic/personalized), audit log imutavel, operational history. Distinto de planes de leitura (Context Assembly faz so leitura) — este plane orquestra escrita, retencao, conflict resolution, lineage e provenance.

**Por que e plane separado:** Persistence atravessa todos os outros planes (todos precisam ler ou escrever estado), mas suas decisoes de design (tier, retention, schema, ACL) sao proprias e nao cabem em nenhum.

**Componentes recorrentes:** Conversation state store, Episodic memory store, Semantic memory store, Personalized memory store, Audit log append-only, Operational history, Write governance layer, Retention enforcer, Schema migrator.

**Eixos de decisao canonicos:**
1. Tier separado por store vs schema unico.
2. Audit log no banco principal vs dedicado.
3. Retention manual vs automatica.
4. Provenance opcional vs obrigatorio.
5. Eventually consistent vs strongly consistent (por tier).

**Stack bindings comuns:**
- Relational store: Postgres, MySQL, CockroachDB, Aurora.
- Vector store: Pinecone, Weaviate, Qdrant, pgvector, Milvus, Chroma.
- Graph store: Neo4j, Memgraph, Neptune, ArangoDB.
- Audit log: Append-only Postgres + signed entries, AWS QLDB, immutable S3 (object lock).
- Memory frameworks: MemGPT/Letta, Mem0, MemoryOS, MemOS, MIRIX, A-MEM.
- Retention enforcement: Custom cron, Airflow, Temporal, K8s CronJob.
- Schema migration: Alembic, Flyway, Liquibase.
- PII redaction at write: Presidio, custom regex+ML, Skyflow.

**Anti-padroes canonicos:**
- **Cross-tenant leakage** — escrita sem tenant_id. Mitigacao: namespace obrigatorio, fail-closed.
- **Memory poisoning** — escrita adversarial corrompe future reasoning. Mitigacao: write-time validation + provenance.
- **Schema drift silencioso** — Mitigacao: schema versioning + migration consciente.
- **Retention violation** — Mitigacao: enforcement automatico + audit periodico.
- **Audit log gap** — eventos criticos nao persistidos. Mitigacao: write-then-act pattern + alerta sobre falha.

**Contratos de fronteira:**
- **Input:** writes de varios planes, cada um com `WriteRequest { target_tier, payload, tenant_id, provenance, schema_version, optional_retention_override }`.
- **Output:** reads atendidos via API canonica por tier; replay-friendly entries para Observability.

---

### Plane ⑭ — CROSS-CUTTING CONCERNS (transversal universal)

**Harness Dimensions materializadas:** `[Pe+C+O+Id+Cx+S+P+Cm+M]` (todas)

**Funcao:** Hospedar os substratos institucionais que atravessam todos os planes: secrets vault, feature flag platform, telemetry pipeline, schema registry, configuration management, CI/CD para artefatos do harness (skills, prompts, agent identity), policy as code institucional.

**Por que e plane separado:** Sem plane dedicado, secrets sao duplicados em cada plane; feature flags viram if statements espalhados; telemetry e fragmentada; schemas vivem como codigo em cada caller; CI/CD trata config e codigo igual. Nomear este plane explicitamente forca que cada substrato transversal tenha dono, lifecycle e contrato de acesso explicitos.

**Componentes recorrentes:** Secrets vault, Feature flag platform, Telemetry pipeline, Schema registry, Config service, Institutional policy-as-code, CI/CD for harness artifacts, Artifact registry.

**Eixos de decisao canonicos:**
1. Substratos managed vs self-hosted.
2. Substrato unico vs especializado por concern.
3. Bundles de policy distribuidos vs avaliacao central.
4. Schema registry obrigatorio vs opcional.
5. CI/CD de skills igual ao de codigo vs separado.

**Stack bindings comuns:**
- Secrets vault: HashiCorp Vault, AWS Secrets Manager, Azure Key Vault, Doppler, Infisical, 1Password Secrets Automation.
- Feature flags: LaunchDarkly, Statsig, GrowthBook, Unleash, ConfigCat.
- Telemetry collector: OpenTelemetry Collector, Vector, Fluent Bit.
- Schema registry: Confluent Schema Registry, Apicurio, Buf, AsyncAPI registry.
- Config service: Spring Cloud Config, Consul, AWS AppConfig, K8s ConfigMaps.
- Policy-as-code: OPA + bundles, Cedar, Styra.
- CI/CD: GitHub Actions, GitLab CI, ArgoCD, Tekton.
- Artifact registry: OCI registries (Harbor, GHCR), npm/PyPI.

**Anti-padroes canonicos:**
- **Substrato responsavel por nada** — secrets espalhados em env vars. Mitigacao: vault obrigatorio.
- **Feature flag entropy** — flags acumulam, ninguem limpa. Mitigacao: flag lifecycle com TTL + revisao obrigatoria.
- **Schema drift cross-plane** — Mitigacao: schema registry com compatibility check obrigatorio.
- **Telemetry gap em pico** — collector cai em pico. Mitigacao: buffering local + sampled fallback.
- **Policy drift** — policy distribuida desincronizada. Mitigacao: signed bundles + version stamp.

**Contratos de fronteira:**
- Este plane nao tem fluxo nominal; oferece APIs read/write para todos os outros.
- **APIs oferecidas:** `secrets.get(scope, ttl)`, `flags.evaluate(key, context)`, `telemetry.emit(span)`, `schemas.validate(payload, version)`, `config.get(scope)`, `policy.evaluate(input)`, `artifacts.fetch(ref)`.

---

## 5. Matriz canonica Plane x Harness Dimension

Notacao: `●` forte, `◐` parcial, espaco em branco quando nao-aplicavel.

| Plane | `Id` | `Cx` | `M` | `S` | `P` | `Cm` | `Pe` | `C` | `O` |
|---|:---:|:---:|:---:|:---:|:---:|:---:|:---:|:---:|:---:|
| ① Channel | ◐ | | | | ● | | ◐ | | |
| ② Edge & Admission | | | | | ● | | ● | ● | |
| ③ Durable Workflow | | | | | ◐ | | | ● | ● |
| ④ Pre-Processing | | ◐ | | ◐ | ● | | | | |
| ⑤ Identity & Tenancy | ● | ◐ | | | | | ● | | |
| ⑥ Context Assembly | | ● | ● | | | | | ● | |
| ⑦ Reasoning & Planning | ◐ | ◐ | | ● | | | | ● | |
| ⑧ Action via Protocols | | | | ◐ | ● | | ● | ● | |
| ⑨ Human Oversight | | | | | | ● | ● | ● | |
| ⑩ Observability & Feedback | | | | | | ◐ | | | ● |
| ⑪ Outbound & Delivery | | | | | ● | ● | | ● | ◐ |
| ⑫ Operations & Admin | | | | | | ● | ● | ● | ● |
| ⑬ Stateful Persistence | ● | | ● | | | | ● | | ◐ |
| ⑭ Cross-Cutting | ● | ● | ● | ● | ● | ● | ● | ● | ● |

**Leitura:** o plane ⑭ e o unico que toca todas as 9 dimensoes; os planes nominais especializam-se em 2-4 dimensoes; persistence (⑬) toca quatro dimensoes que sao transversais a fluxo (M+O+Pe+Id).

---

## 6. Decisoes cross-plane canonicas

Decisoes que atravessam multiplos planes simultaneamente e que devem ser modeladas como invariantes do sistema, nao decisoes por-plane:

1. **Idempotency cross-plane** — chave canonica viaja desde Channel ate Stateful Persistence; cada plane respeita.
2. **Tenant_id obrigatorio em todo escrita** — invariante cross-plane.
3. **Provenance carregado em todo fragmento** — desde Channel ate o prompt no Reasoning.
4. **Schema versioning cross-plane** — schemas declarados em Cross-Cutting, consumidos em Channel/Edge/Action/Outbound/Persistence.
5. **Observability cross-plane** — todo plane emite spans para Observability sem instrumentacao por plane.
6. **Human-gate como flag cross-plane** — `requires_approval` decidido em Reasoning, executado em HITL, registrado em Persistence.

---

## 7. Padroes de composicao arquetipicos

Tres padroes canonicos que combinam planes de forma reconhecivel:

### 7.1 Conversational AI assistant (B2C)

Planes ativos: Channel (web/mobile) + Edge + Durable Workflow (curto) + Pre-Processing (texto + voz opcional) + Identity & Tenancy + Context Assembly (memory + RAG leve) + Reasoning + Action (tools leves) + Outbound (streaming) + Observability + Persistence.

Planes opcionais: HITL ausente ou minimo, Operations simples.

### 7.2 Agentic workflow automation (B2B)

Planes ativos: TODOS os 14. HITL obrigatorio para acoes irreversiveis. Operations crucial. Persistence rica (audit log compliance).

Caracteristica: alto blast radius, governance pesada.

### 7.3 Agentic developer tool (claude-code-like)

Planes ativos: Channel (IDE/CLI) + Pre-Processing (parsing) + Identity (local) + Context Assembly (filesystem + history) + Reasoning + Action (heavy tool use) + Observability local + Persistence local.

Planes minimizados: Edge (local), Durable Workflow (sync), Outbound (terminal), Operations (logs).

---

## 8. Anti-padroes transversais a multiplos planes

Anti-padroes que cruzam planes — mais perigosos porque a deteccao exige correlacao cross-plane:

1. **Plane misturado** — sintoma classico: "nao sei onde esse bug mora". Mitigacao: refatoracao por plane com contratos de fronteira.
2. **Contrato implicito entre planes** — sem schema versionado, evolucao em um plane quebra outro. Mitigacao: Schema Registry no Cross-Cutting.
3. **Observabilidade fragmentada por plane** — impossivel correlacionar trace end-to-end. Mitigacao: OTel collector unico no Cross-Cutting.
4. **Permission distribuida sem politica central** — cada plane decide auth proprio. Mitigacao: Policy engine central no Identity + Cross-Cutting.
5. **Tenant_id perdido em algum plane** — vazamento entre tenants. Mitigacao: invariante cross-plane com fail-closed em qualquer plane sem tenant_id.
6. **Retencao desalinhada por plane** — Channel guarda 30d, Persistence guarda 7y. Mitigacao: retention policy declarada em Cross-Cutting + Persistence enforcement.
7. **Plane implicito** — uma integracao que existe mas nunca foi nomeada como plane; ninguem conhece seus contratos nem seus failure modes ate quebrar. Mitigacao: nomear toda fronteira funcional como plane + linha na matriz Plane x Dimension.
8. **Dimensao sem plane** — projetar Permission/Observability "em geral", sem instancia-la em cada fronteira concreta. Mitigacao: para cada dimensao critica, declarar como ela se materializa em CADA plane que a toca (a matriz §5 forca isso).
9. **Failure-mode orfao** — um plane sem modo de falha mapeado -> surpresa em producao. Mitigacao: `failure-modes.md` obrigatorio por plane materializado; plane sem failure mode e finding de imaturidade.

---

## 9. Como esta skill e consumida pelos agentes

### 9.1 Pelo `briefing-system-planes`

1. Le esta skill integralmente.
2. Detecta mencoes a planes no briefing (palavras-chave: "canal", "webhook", "workers", "fila", "retrieval", "RAG", "tools", "MCP", "approval", "dashboard", "memoria", "secrets", "feature flag", etc.).
3. Identifica quais dos 14 planes o projeto efetivamente toca.
4. Para cada plane identificado, cria `core/system-planes/planes/{plane-id}/` com:
   - `README.md` — funcao no projeto, contratos de fronteira.
   - `_diagram.md` — diagrama Mermaid do plane.
   - `components.md` — componentes recorrentes presentes neste projeto.
   - `decisions.md` — eixos de decisao escolhidos + racional.
   - `failure-modes.md` — failure modes aplicaveis + mitigacoes.
   - `stack-bindings.md` — quando stack mencionada no briefing, bindings; senao agnostico.
5. Adiciona bloco **anti-padroes possiveis** com recombinacao cirurgica dos canonicos com contexto do projeto.
6. Materializa `core/system-planes/README.md` com diagrama macro dos planes ativos + planes ausentes (flagged).
7. Materializa `_plane-dimension-matrix.md` com matriz aplicada ao projeto.
8. Materializa `_cross-plane-decisions.md` com invariantes identificadas.

### 9.2 Pela `lens-22-systems` (Systems)

1. Quando `core/system-planes/` canonizado, le como input empirico prioritario.
2. Modela arquitetura de referencia ancorada em planes (cada plane vira subsistema).
3. Topologia consome `_plane-dimension-matrix.md` para validar cobertura.

### 9.3 Pela `lens-12-integrations`

1. Plane ⑧ (Action) e Plane ① (Channel) sao consumidores primarios desta lente.
2. Cada plane carrega contratos de integracao tipados.

### 9.4 Pela `lens-13-orchestration`

1. Plane ③ (Durable Workflow) e ⑨ (HITL) e ⑦ (Reasoning) sao consumidores primarios.
2. Saga orchestration vive no Plane ③.

### 9.5 Pela `lens-17-observability`

1. Plane ⑩ e o plane canonico de Observability.
2. Sub-itens da dimensao Observability sao detalhados na Lente 17.

### 9.6 Pelo `wave-reviewer` / `spec-reviewer`

1. Plane ausente sem justificativa em projeto que claramente o toca = finding `system_plane_gap` severidade `medium`.
2. Anti-padrao cross-plane sem mitigacao = finding `unmitigated_cross_plane_antipattern` severidade `high`.

---

## 10. Invariantes desta skill (versionamento)

- **14 planes preservados na integra.** Adicao/remocao de plane exige bump major + migracao.
- **Ordem canonica do fluxo nominal e fixa.** ①->②->③->④->⑤->⑥->⑦->⑧->⑨->⑩->⑪->⑫ + ⑬⑭ transversais.
- **Stack bindings sao extensiveis.** Cada projeto pode adicionar bindings de stack proprios em `stack-bindings.md`, mas o catalogo base e invariante.
- **Planes podem estar ausentes em projeto.** Marcar como `not_applicable` com justificativa, nao remover do catalogo.
- **Matriz Plane x Dimension e invariante por design.** Variacoes locais sao desvios documentados.

---

## 11. Referencias cruzadas canonicas

- **Skill irma:** `skills/harness-9-dimensions/SKILL.md` (dimensoes internas que os planes materializam).
- **Skill irma:** `skills/agent-evaluation-protocol/SKILL.md` (detalha disciplina EDD que vive no Plane ⑩).
- **Lente consumidora primaria:** Lente 22 (Systems) — arquitetura de referencia.
- **Lente consumidora:** Lente 12 (Integrations), Lente 13 (Orchestration), Lente 17 (Observability), Lente 23 (Platform), Lente 28 (Privacy — para Plane ⑬).
- **Empirical Canonical:** `core/system-planes/` (apontado pelo briefing via `/canonize`).
