---
core_artifact_id: "harness-agent-{agent_id}-langchain-langgraph-{nanoid}"
canonical_topic: "harness_design"
harness_agent_id: "{agent_id}"
harness_agent_name: "{agent_name}"
harness_completeness_status: "{status}"
archetype_identified: "{archetype}"
created_at: "{timestamp}"
last_updated_at: "{timestamp}"
briefing_version_at_creation: "{briefing_version}"
briefing_version_at_last_update: "{briefing_version}"
pointed_from_briefing: false
pointed_from_anchors: []
silence_canonization_alert: false
canonization_alert_extended_until: null
related_lenses: ["lens-21-harness", "lens-16-risks", "lens-17-observability"]
file_kind: "harness_langchain_langgraph_overlay"
stack_lens: "langchain_langgraph"
stack_lens_status: "active"
---

# Overlay LangChain+LangGraph — Agente {agent_name}

> **Projecao PARALELA, nao substitutiva.** Este overlay REFERENCIA as 9 dimensoes do harness
> agnostico (`_harness.md`) e adiciona as **recomendacoes** do ecossistema LangChain+LangGraph.
> Nunca reescreve o harness agnostico. Fonte da verdade taxonomica: `skills/langchain-langgraph-practices/SKILL.md`.
>
> **Nivel — agnostico de API-literal.** Este overlay carrega conceitos; os **termos concretos e atuais**
> da API do ecossistema foram resolvidos via **Context7** no momento da materializacao (registrados na evidencia).

**Stack declarada:** LangChain + LangGraph (confirmada pelo operador no gate de stack-lens).
**Briefing fonte:** v{briefing_version}. **Arquetipo:** {archetype}.

## Resumo do overlay

{2-3 paragrafos: como este agente especifico se beneficia das melhores praticas do ecossistema;
quais dimensoes sao mais criticas otimizar sob a stack; anti-padroes do ecossistema mais ameacadores
para este agente.}

## Crosswalk das 9 dimensoes (recomendacoes do ecossistema)

{Para cada dimensao, a recomendacao conceitual do ecossistema contextualizada a este agente —
renderizada a partir da Parte 06 da skill. Recomendacoes, nunca prescricoes. Referencia a dimensao
agnostica do `_harness.md`, nao a reescreve.}

- **Identity** — {recomendacao: prompt versionado + COT explicito em nos nomeados; identidade desacoplada do modelo}.
- **Context** — {retrieval como tool; contexto dividido entre nos; provenance/trust anti-injection}.
- **Memory** — {state do grafo + checkpoint/persistencia por thread}.
- **Skills** — {tools com contrato tipado + descricao-como-contexto; subgrafos como composicao}.
- **Protocols** — {structured output forcado; tratamento de erro na tool; ACL deterministica}.
- **Communication** — {HITL como no do grafo; modalidades aprovar/editar/rejeitar/responder}.
- **Permission** — {read/write split; autorizacao em codigo duro; banco read-only; gate HITL}.
- **Control** — {loop com limite; custo previsivel por no; rate limit + idempotencia}.
- **Observability** — {trace = historia da execucao; golden signals; eval + LLM-as-judge; lock de modelo}.

## Camadas transversais sob a stack

{As 10 Camadas Transversais T.0-T.9 instanciadas no ecossistema — ver Parte 06 §3 da skill.
Apenas as aplicaveis a este agente, cada uma com a instanciacao conceitual + a lente-lar.}

## Regras invalidas stack-specific a observar

{Ex.: HITL sem persistencia; write irreversivel sem gate; tool de conteudo externo sem guard de saida;
modelo nao-lockado; loop sem limite. Cada uma com 1 linha.}

> **Para detalhamento na modelagem (Lente 21, camada stack-refinement `langchain-langgraph`):** os termos
> concretos de API e o desenho final entram na modelagem via Context7. Este overlay fixa as **recomendacoes
> conceituais**; a modelagem fixa a **forma concreta**.

---

<!--
GLOBAL OVERLAY SKELETON — para core/harness/_langchain-langgraph-lens.md
(mesmo header, mas harness_agent_id: null, harness_agent_name: null)

# Overlay LangChain+LangGraph — Projeto

## Agentes que rodam sob LangChain+LangGraph
{tabela: agente x dimensoes criticas otimizadas}

## Postura de guardrails 3 camadas (projeto)
## Postura de eval + observabilidade + lock (projeto)
## Postura de custo/latencia (projeto)
## Regras invalidas stack-specific ativas no projeto
-->
