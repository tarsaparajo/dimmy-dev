---
parent: _core/MODELING_FRAMEWORK.md
split_axis: lentes
discriminator: lens-21-harness
reading_contract: fragment_of_cohesive_set
cohesive_set_id: cs-modeling-framework
must_read_together_with:
  - _core/MODELING_FRAMEWORK/preambulo/fluxo-de-dados-e-particao.md
  - _core/MODELING_FRAMEWORK/lentes/lens-01-domain.md
  - _core/MODELING_FRAMEWORK/lentes/lens-02-requirements.md
  - _core/MODELING_FRAMEWORK/lentes/lens-03-data.md
  - _core/MODELING_FRAMEWORK/lentes/lens-04-behavior.md
  - _core/MODELING_FRAMEWORK/lentes/lens-05-experience.md
  - _core/MODELING_FRAMEWORK/lentes/lens-06-ui-macro.md
  - _core/MODELING_FRAMEWORK/lentes/lens-07-components.md
  - _core/MODELING_FRAMEWORK/lentes/lens-08-tests.md
  - _core/MODELING_FRAMEWORK/lentes/lens-09-variability.md
  - _core/MODELING_FRAMEWORK/lentes/lens-10-structural.md
  - _core/MODELING_FRAMEWORK/lentes/lens-11-events.md
  - _core/MODELING_FRAMEWORK/lentes/lens-12-integrations.md
  - _core/MODELING_FRAMEWORK/lentes/lens-13-orchestration.md
  - _core/MODELING_FRAMEWORK/lentes/lens-14-coupling.md
  - _core/MODELING_FRAMEWORK/lentes/lens-15-opportunities.md
  - _core/MODELING_FRAMEWORK/lentes/lens-16-risks.md
  - _core/MODELING_FRAMEWORK/lentes/lens-17-observability.md
  - _core/MODELING_FRAMEWORK/lentes/lens-18-evolution.md
  - _core/MODELING_FRAMEWORK/lentes/lens-19-cost.md
  - _core/MODELING_FRAMEWORK/lentes/lens-20-governance.md
  - _core/MODELING_FRAMEWORK/lentes/lens-21-harness.md
  - _core/MODELING_FRAMEWORK/lentes/lens-22-systems.md
  - _core/MODELING_FRAMEWORK/lentes/lens-23-platform.md
  - _core/MODELING_FRAMEWORK/lentes/lens-24-positioning.md
  - _core/MODELING_FRAMEWORK/lentes/lens-25-release.md
  - _core/MODELING_FRAMEWORK/lentes/lens-26-analytics.md
  - _core/MODELING_FRAMEWORK/lentes/lens-27-teams.md
  - _core/MODELING_FRAMEWORK/lentes/lens-28-privacy.md
  - _core/MODELING_FRAMEWORK/lentes/lens-29-content.md
  - _core/MODELING_FRAMEWORK/lentes/lens-30-support.md
  - _core/MODELING_FRAMEWORK/lentes/lens-31-surfaces.md
  - _core/MODELING_FRAMEWORK/posfacio-camada-meta.md
  - _core/MODELING_FRAMEWORK/posfacio-gates.md
---

> ⚠️  **FRAGMENTO DE CONJUNTO COESO (P19)** — Este arquivo é uma parte do substrato fragmentado `_core/MODELING_FRAMEWORK.md` (eixo `lentes`, discriminador `lens-21-harness`). Ele NÃO é autossuficiente. Para entender o substrato corretamente, leia o conjunto coeso completo via `/brain-query cohesive MODELING_FRAMEWORK` ou abra o índice em `_core/MODELING_FRAMEWORK.md` e siga os `must_read_together_with[]` listados no frontmatter.
>
> **Conjunto coeso:** índice + preâmbulo + 31 lentes + 2 posfácios = 35 arquivos.

> ⚠️  **DEPRECATED em v1.13.0 — Superseded pelo MODELING_PORTAL.**
>
> Esta lente foi materializada em **dois artefatos canonicos** no Portal:
> - `_core/MODELING_PORTAL/core/lens-21-harness/taxonomy.md` (termos taxonomicos + filosofia + heuristicas + bibliografia + ferramentas + anti-padroes)
> - `_core/MODELING_PORTAL/core/lens-21-harness/axis-cross.md` (eixos + 7 arquetipos + regras invalidas R1-RN + heuristicas de calibracao)
>
> Eixos canonicos de decisao consolidados em `_core/DECISION_AXES_BY_LENS.md` (secao desta lente).
>
> Este arquivo e preservado para referencia historica e source-of-truth da narrativa original. Detalhes em `_core/MODELING_FRAMEWORK/DEPRECATED.md`. Sunset planejado para v2.0.0.


---

## 21) Modelagem de Harness Engineering (AI/Agentic)
Baseada em **Harness-Driven Engineering** aplicada a sistemas de IA e agentes. Modela toda a infraestrutura de apoio que sustenta desenvolvimento, avaliação, entrega e operação de produtos com LLMs e agentes, sem fazer parte do produto final. Inclui ambientes de desenvolvimento para prompts e agentes (playgrounds, shadow runs, dry-runs), pipelines de CI/CD com gates específicos de IA (regressão de qualidade, toxicidade, custo, latência), suites de avaliação (evals) offline e online, benchmarks de referência, datasets de avaliação curados e sintéticos, replay de conversas e traces de agentes, observabilidade de cadeia de raciocínio (tool calls, tokens, loops, backtracking), guardrails automatizados em pré e pós-processamento, sandboxes isoladas para execução de ferramentas por agentes, fault injection em respostas de modelo e ferramentas, versionamento conjunto de prompts + modelos + ferramentas + políticas, fixtures e mocks de modelos para teste determinístico, scaffolding de novos agentes (templates de capability, memória, ferramentas, políticas), tooling interno de inspeção (dashboards de custo por execução, heatmaps de falha, comparação A/B entre versões de agente), developer experience específica para prompt engineering e agent engineering, red-teaming automatizado, detecção de drift do modelo, ciclo de feedback humano (HITL) como parte do harness, e todo o arcabouço que permite iterar em IA com previsibilidade, segurança e velocidade apesar da natureza não determinística dos modelos. Trata **system prompt como artefato de primeira classe**, com as mesmas exigências de um módulo de código: versionamento, revisão por pares, testes contra suíte de evals, documentação de intenção, changelog, rollout gradual, rollback, ownership explícito e separação clara entre camadas (system prompt da plataforma, system prompt do agente específico, injeções dinâmicas de contexto, input do usuário) — com ordem de precedência definida e ataques de prompt injection tratados como ameaça de segurança (ligação com item 16). Modela **RAG (Retrieval-Augmented Generation)** como subsistema próprio com decisões explícitas: estratégia de **chunking** (tamanho, overlap, respeito a fronteiras semânticas, metadata por chunk), **modelo de embedding** (dimensão, custo, qualidade semântica, multilíngue, versionamento com reindexação planejada), **vector store** (ligação com item 3 — tipo de índice, métrica de similaridade, filtros por metadata, escalabilidade), **estratégia de recuperação** (top-k simples, hybrid search combinando semântico e keyword, re-ranking com cross-encoder, query rewriting, HyDE, multi-query), **contexto no prompt** (janela, priorização, compressão, citação de fonte), **guardrails contra prompt injection via documento recuperado**, **medição de qualidade** (recall, precision, groundedness, citation accuracy, answer relevance) e **loop de melhoria** a partir de falhas de recuperação observadas. Cobre também **tool use / function calling** como superfície crítica — schema das ferramentas expostas ao modelo, descrições como prompt implícito, validação de argumentos, sandboxing da execução, observabilidade por tool call, caps de iteração e custo, e tratamento de erro de tool como sinal para o modelo em vez de crash silencioso. Inclui **memória de agente** em suas variantes (short-term conversacional, long-term episódica, semântica compartilhada, working memory de tarefa) com política de escrita, leitura, expiração, compactação e privacidade. Modela **context engineering** como disciplina irmã do prompt engineering: montar dinamicamente o contexto ótimo para cada request (system prompt + instruções + exemplos few-shot + documentos RAG + histórico relevante + estado de ferramenta + metadata do usuário) dentro de orçamento de tokens e latência, com trade-offs explícitos entre custo, qualidade e determinismo.

**Eixos de Decisão.** Postura de LLM (sem LLM / LLM como auxiliar de UI / LLM como pipeline de processamento / LLM como agente / LLM como orquestrador — Master Agent). Estratégia de fundamentação (prompt-only / RAG / fine-tuning / RAG + fine-tuning / tool use sem RAG / agente com memória + RAG + tool use). Modelo de agentes (single agent / multiagent colaborativo / multiagent hierárquico com Master Agent / multiagent com mediação por contratos schema-driven / enxame). Postura de provedor (lock-in deliberado / abstração com adapter / modelo aberto self-hosted / híbrido — modelos diferentes por tarefa). Estratégia de evals (sem evals / manuais ad hoc / automatizados em CI / contínuos em produção / + ground truth dataset mantido). Postura MCP (sem MCP / consumer / server / ambos). Estratégia de contexto e memória (sem memória / curto prazo apenas / curto + longo via vector / estruturada via banco / híbrida — estruturada para fatos + semântica para contexto). Modelo de orquestração de agentes (síncrono / workflow durável / event-driven / Saga com compensação para cross-domain). System prompt como artefato (hard-coded / arquivo versionado / artefato com testes contra evals / + revisão por pares + rollout gradual + ownership). RAG (não / RAG simples / RAG com hybrid search e re-ranking / RAG com query rewriting + HyDE + multi-query). Tool use (não / tools básicas / tools com schema validation + sandboxing + observabilidade / + caps de iteração e custo).
