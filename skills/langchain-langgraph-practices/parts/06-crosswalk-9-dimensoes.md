---
parent: skills/langchain-langgraph-practices/SKILL.md
split_axis: parts
discriminator: 06-crosswalk-9-dimensoes
cohesive_set_id: cs-langchain-langgraph-practices
must_read_together_with:
  - skills/langchain-langgraph-practices/SKILL.md
  - skills/langchain-langgraph-practices/parts/01-tools-e-orquestracao.md
  - skills/langchain-langgraph-practices/parts/02-workflow-estado-e-grafo.md
  - skills/langchain-langgraph-practices/parts/03-human-in-the-loop-e-persistencia.md
  - skills/langchain-langgraph-practices/parts/04-confiabilidade-e-guardrails.md
  - skills/langchain-langgraph-practices/parts/05-eval-observabilidade-e-lock.md
  - skills/langchain-langgraph-practices/parts/06-crosswalk-9-dimensoes.md
reading_contract: fragment_of_cohesive_set
---

> **AVISO — Este arquivo e fragmento.** Fragmento `06-crosswalk-9-dimensoes` do conjunto coeso `cs-langchain-langgraph-practices`. Lido isolado, e doutrina parcial. Indice em `skills/langchain-langgraph-practices/SKILL.md`. **Lembrete de nivel:** agnostico de termos exatos de API — nomes concretos resolvidos em runtime via Context7.

# Parte 06 — Crosswalk: as 9 Harness Dimensions e as 10 Camadas Transversais no ecossistema

> **Parte de sustentacao.** E aqui que o overlay do briefing e o refinamento da modelagem renderizam: para cada dimensao e cada camada transversal, o **padrao conceitual** LangChain/LangGraph que a instancia e o **anti-padrao** a evitar. Tudo em nivel arquitetural — os nomes concretos das primitivas entram em runtime via Context7. Vocabulario canonico das dimensoes preservado de `skills/harness-9-dimensions/SKILL.md`.

## 1. Como usar este crosswalk

- **`briefing-harness` (overlay):** para cada agente detectado, renderiza a coluna "padrao no ecossistema" como **recomendacao** por dimensao, contextualizada ao agente. Nunca reescreve a dimensao agnostica; adiciona a leitura otimizada.
- **`lens-21-harness` (modelagem):** consome a mesma tabela como refinamento por stack, cruzando com os eixos de decisao da Lente 21 e resolvendo os termos concretos via Context7.

## 2. Crosswalk das 9 Harness Dimensions

### D1 — Identity
| Sub-item canonico | Padrao no ecossistema | Anti-padrao |
|---|---|---|
| System prompt | Prompt versionado em artefato proprio, separado do codigo; injetado no grafo de forma controlada. | Prompt como dump ad hoc sem versionamento. |
| Persona/voice, values, scope, loyalty, model card | Definidos no system prompt versionado; escopo do agente mapeado contra as tools que ele pode chamar. | Persona/escopo diluidos em instrucoes soltas. |
| Continuity / distinguibilidade | Identidade desacoplada da versao do modelo (o modelo e trocavel; a identidade persiste — cross lock de modelo, Parte 05). | Identidade colada a um modelo especifico. |
| **Reasoning control (COT-first)** | Ver §4 — raciocinio explicito em nos nomeados do grafo. | Delegar tudo ao raciocinio nativo opaco. |

### D2 — Context
| Sub-item | Padrao no ecossistema | Anti-padrao |
|---|---|---|
| Retrieval/RAG | RAG como tool; o agente decide quando buscar; busca hibrida + rerank; POC de recuperabilidade antes (Parte 02 §5.1). | RAG como etapa fixa mascarando retrieval ruim. |
| Context window management | Contexto dividido entre nos do grafo; modelo "descartavel" por no; poda entre passos. | Contexto crescendo sem poda (degradacao silenciosa). |
| Grounding / provenance / trust level | Dado untrusted (retrieval, tool output) nunca vira instrucao — base anti-injection (cross T.2). | Tratar conteudo externo como instrucao confiavel. |
| Context freshness / compression | Estado do grafo com marca temporal; compressao preservando invariantes. | Cache stale sem TTL. |
| Cross-model / active discovery | State portavel entre nos/modelos; no de verificacao busca contexto faltante. | Handoff que perde contexto entre modelos. |

### D3 — Memory
| Sub-item | Padrao no ecossistema | Anti-padrao |
|---|---|---|
| State persistence / cross-session | Checkpoint/persistencia do estado do grafo, escopado por thread (Parte 03 §4). | Estado so em memoria em producao. |
| Failure recording / hierarchy / conflict | Estado do grafo como fonte unica de verdade do progresso; falhas registradas no trace. | Estado espalhado sem fonte unica. |
| Provenance | Cada fragmento de estado com origem rastreavel. | Memoria sem proveniencia. |

### D4 — Skills
| Sub-item | Padrao no ecossistema | Anti-padrao |
|---|---|---|
| Reusable routines / composition | Tools como capacidades reutilizaveis; subgrafos como composicao (Parte 02 §4.3). | Tool generica que faz tudo. |
| Staged loading / discovery | So as tools relevantes anexadas ao agente por contexto. | Todas as tools sempre no contexto. |
| Failure-driven revision / versioning / provenance | Tool versionada (descricao + parametros); descricao como contexto (Parte 01 §2). | Tool sem versionamento; efeito cascata invisivel. |

### D5 — Protocols
| Sub-item | Padrao no ecossistema | Anti-padrao |
|---|---|---|
| Deterministic interfaces / structured invocation | Contrato tipado de tool (entrada/saida); arestas deterministicas do grafo. | Interface ambigua; SQL cru na mao do agente. |
| Schema contracts / error semantics | Structured output forcado (Parte 04 §4); tratamento de erro na tool. | "Responda em JSON" so no prompt. |
| Circuit breaking / degradation / sandbox parity | Fallback quando a tool falha; ACL como camada deterministica (Parte 01 §6). | Sem fallback quando a tool falha. |

### D6 — Communication
| Sub-item | Padrao no ecossistema | Anti-padrao |
|---|---|---|
| Clarification / human escalation | HITL como no do grafo (humano como tool); modalidades aprovar/editar/rejeitar/responder (Parte 03 §2). | Aprovacao humana embutida no prompt. |
| Multi-agent messaging / progress / confirmation | Coordenacao por planejador central + workflow rigido (Parte 02 §4.3); progresso no estado. | Enxame de agentes sem coordenacao. |
| Refusal / tone | Recusa honesta ancorada no model card; tom no system prompt versionado. | Tom derivando em sessoes longas. |

### D7 — Permission
| Sub-item | Padrao no ecossistema | Anti-padrao |
|---|---|---|
| Sandboxing / isolation / network restrictions | Permissao de banco read-only; escrita por tool especifica e restrita (Parte 01 §3). | Conexao crua com delete para o agente. |
| HITL gates | Gate HITL antes de acao sensivel/irreversivel (Parte 03). | Efeito irreversivel sem gate. |
| Capability scoping / authz / audit / least privilege | Autorizacao em codigo duro, nunca no prompt; quem/quando/campos/limite (Parte 01 §4). | Regra critica escondida no prompt; permissao infinita. |

### D8 — Control
| Sub-item | Padrao no ecossistema | Anti-padrao |
|---|---|---|
| Recursion bounds / timeout / kill switch | Loop com limite explicito; no de verificacao (Parte 02 §4). | Loop sem teto (custo/latencia descontrolados). |
| Cost ceilings / rate limiting / concurrency | Custo previsivel por no do workflow; rate limit e idempotencia como guardrails (Parte 04 §6-7). | Multi-agente com custo que escapa. |
| Backpressure / graceful degradation | Fallback e degradacao desenhados nos nos. | Sem plano de degradacao. |

### D9 — Observability
| Sub-item | Padrao no ecossistema | Anti-padrao |
|---|---|---|
| Structured logging / execution traces | Trace = historia da execucao (entrada->decisao->tool->args->resultado); timestamp sempre (Parte 05 §2). | Guardar so a resposta final. |
| Metrics / evals | Golden signals (latencia, erro, tool call correta, saturacao); eval com golden dataset (~50); LLM-as-judge (Parte 05). | "Eu achei bom" (feeling). |
| Replay/debug / decision tracing (9.6 CoT visibility) | Replay/time-travel via estado persistido; CoT visivel nos nos (§4). | Caixa-preta sem replay. |
| Drift / cost attribution / alerting | Lock de modelo + regressao a cada mudanca; custo por execucao no trace. | "Latest" em producao; drift silencioso. |

## 3. Crosswalk das 10 Camadas Transversais (T.0–T.9)

| Camada | Instanciacao no ecossistema | Lente-lar (ancora, nao duplica) |
|--------|-----------------------------|--------------------------------|
| **T.0 System Planes / Human Oversight** | HITL como no explicito do grafo; ponto de pausa/retomada. | `/system-planes` + `harness-integration-planes` |
| **T.1 Loop Engineering** | Loops do grafo com limite; nos de verificacao; retomada. | Lente 13 (Orchestration) |
| **T.2 Trust & Provenance Spine** | Dado untrusted (tool output/retrieval) nunca vira instrucao; guard de saida da tool. | Lente 16 (Risks) + Lente 28 (Privacy) |
| **T.3 Determinism Boundary** | Structured output forcado; ACL deterministica; **COT explicito** (§4); lock de modelo. | Lente 10 + `sdd-stochastic` |
| **T.4 Failure & Resilience** | Tratamento de erro na tool; fallback; no de verificacao; plano fragil mitigado. | Lentes 22 + 14 + 12 |
| **T.5 Cost & Unit Economics** | Custo previsivel por no do workflow; multi-agente como ultimo recurso. | Lente 19 (Cost) |
| **T.6 Evaluation & QA** | Golden datasets (~50); LLM-as-judge; regressao; trace alimentando eval. | `agent-evaluation-protocol` + Lentes 08 + 17 |
| **T.7 Governance & Compliance** | Audit log via ACL (registrar); permissao em codigo duro. | Lentes 20 + 28 |
| **T.8 Evolution & Lifecycle** | Versionamento de prompt/tool; lock + re-eval a cada troca de modelo. | Lentes 18 + 25 |
| **T.9 Security & Threat Modeling** | Guardrails 3 camadas; prompt injection direto/indireto; excessive agency; menor privilegio. | `/security` + `security-domains` + Lente 16 |

## 4. COT-first no ecossistema (mapeamento canonico)

A diretriz **COT-first** do harness (raciocinio explicito construido no harness, reasoning nativo opaco como ultimo recurso) tem uma expressao natural no ecossistema de grafo: **nos de raciocinio nomeados no grafo** — cada passo de raciocinio vira um **no explicito**, e cada no e um **ponto de controle** observavel e determinizavel (cross Control 08 + Loop Engineering + Observability 9.6 + Determinism Boundary).

Hierarquia canonica (reasoning nativo e sempre o ultimo recurso):
1. **`cot_explicit_native_off` (DEFAULT forte)** — encadeamento de pensamento construido como nos/passos nomeados do grafo; reasoning nativo do modelo desligado. Cada passo e artefato rastreavel e ponto de controle.
2. **`direct_no_cot_native_off`** — tarefa simples, execucao direta, nativo ainda OFF.
3. **`native_reasoning_on` (EXCECAO rara)** — so com `reasoning_native_rationale` registrado.

**Mecanismo AVISAR vs. PAUSAR:** postura proposta por recomendacao forte; PAUSA (human-gate) quando alguem escolhe `native_reasoning_on` sem rationale num produto que exige auditabilidade/determinismo/compliance. Na modelagem, a Lente 21 modela isto como o eixo `reasoning_control` (regra invalida R31).

## 5. Regra invalida stack-specific (para a camada de modelagem)

- **HITL declarado sem persistencia/checkpoint** — nao ha como pausar e retomar de fato. Na modelagem (Lente 21, camada stack-refinement), essa combinacao PAUSA (human-gate) ate a persistencia ser definida.

> **Para detalhamento na modelagem (Lente 21, camada stack-refinement):** este crosswalk e a espinha do refinamento por stack. Os nomes concretos das primitivas que instanciam cada linha entram via Context7. A tabela fixa o mapeamento **conceitual** dimensao <-> ecossistema; a modelagem fixa a **forma concreta** por agente e por eixo.
