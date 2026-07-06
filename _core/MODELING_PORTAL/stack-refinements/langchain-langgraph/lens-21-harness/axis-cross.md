---
type: lens_portal_stack_refinement_axis_cross
lens_number: 21
lens_slug: "harness"
stack_slug: "langchain-langgraph"
portal_version: "1.0.0"
last_updated_at: "2026-07-06T08:26:57+00:00"
plugin_introduced_at: "1.33.0"
---

# Portal Axis-Cross — Lente 21: Harness Engineering (refinamento sob stack LangChain+LangGraph)

**Tipo:** Documento canonico de refinamento de eixos de decisao para a stack LangChain+LangGraph.
**Heranca canonica:** complementa `_core/MODELING_PORTAL/core/lens-21-harness/axis-cross.md`. NAO duplica; refina os eixos ja existentes com bindings conceituais do ecossistema.
**Companheiro:** `_core/MODELING_PORTAL/stack-refinements/langchain-langgraph/lens-21-harness/taxonomy.md`.

> **Ativacao:** apenas quando o Stack Gate decidiu LangChain+LangGraph (eixo `Agent framework` com ambos, ou `stack_adr.category: framework` nomeando ambos). Tipicamente em Fase 2.

> **Nivel — agnostico de API-literal:** bindings conceituais, nunca nomes literais de API (resolvidos via Context7 em runtime pela lente).

---

## Bindings conceituais sobre os eixos da Lente 21

Quando a stack e LangChain+LangGraph, os eixos de decisao do core ganham binding conceitual com o
repertorio do ecossistema. Recomendacoes — nunca imposicao. Os termos concretos de API vem de Context7.

| Eixo da lente (core) | Binding conceitual sob LangChain+LangGraph | Observacao |
|----------------------|-------------------------------------------|------------|
| **Agent framework** | LangChain (anatomia de tools + composicao) + LangGraph (workflow com estado) — a stack desta camada | pre-decidido no Stack Gate |
| **System prompt artefato** | Prompt versionado em artefato proprio, injetado no grafo de forma controlada (COT explicito) | recomendacao |
| **Estrategia de contexto e memoria** | State do grafo como memoria de fluxo; persistencia/checkpoint por thread para memoria cross-session | recomendacao |
| **Estrategia evals** | Golden dataset (~50) + LLM-as-judge + regressao a cada mudanca; trace alimentando eval (cross `agent-evaluation-protocol`) | recomendacao |
| **Eval framework** | Plataforma de tracing/eval do ecossistema (nome atual via Context7) | pre-decidido/afim ao Stack Gate |
| **Context engineering** | Contexto dividido entre nos do grafo (modelo "descartavel" por no); poda + budget de tokens | recomendacao |
| **Reasoning control (COT-first, v1.32.0+)** | COT explicito como **nos de raciocinio nomeados no grafo** — cada passo = ponto de controle; reasoning nativo OFF por default | recomendacao forte; PAUSA se `native_reasoning_on` sem rationale em produto auditavel (R31) |
| **Orquestracao / loop** | Grafo com estado; loops com limite; nos de verificacao no lugar de retry dirigido pelo agente | recomendacao |
| **HITL / human oversight** | Gate HITL como no explicito do grafo (humano como tool; aprovar/editar/rejeitar/responder) com pausa/retomada | recomendacao |
| **Permission / control** | Tool com ACL + read/write split; autorizacao em codigo duro; banco read-only; limites de custo/loop | recomendacao |
| **Guardrails / seguranca** | 3 camadas (input/tool/agent); guard de saida em tools de conteudo externo; structured output em nos de roteamento | recomendacao; cross Lente 16 |

---

## Regras invalidas stack-specific

Extensao das regras invalidas do core (R1..R31). Sob esta stack, estas combinacoes disparam PAUSA/AVISAR na modelagem.

| Regra | Combinacao | Acao |
|-------|-----------|------|
| **R-LCG-1** | HITL declarado (gate humano no fluxo) **sem** persistencia/checkpoint definida | **PAUSAR** — nao ha como pausar e retomar de fato; a persistencia e pre-requisito do HITL real |
| **R-LCG-2** | Write tool com efeito irreversivel **sem** gate HITL nem aprovacao | **PAUSAR** — efeito irreversivel exige humano no loop (Parte 03 da skill) |
| **R-LCG-3** | Tool que traz conteudo externo (web/email/documento) **sem** guard de saida | **AVISAR** — porta para prompt injection indireto |
| **R-LCG-4** | Modelo em "latest"/nao-lockado em producao | **AVISAR** — toda troca de modelo exige re-eval (lock + regressao) |
| **R-LCG-5** | Loop no grafo **sem** limite explicito | **AVISAR** — custo/latencia descontrolados |

> As regras stack-specific sao **extensao** das regras do core (R1..R31), nao substituicao. A lente aplica ambas.

---

## Referencias cruzadas

- **Axis-cross core desta lente:** `_core/MODELING_PORTAL/core/lens-21-harness/axis-cross.md`
- **Taxonomy do refinamento:** `_core/MODELING_PORTAL/stack-refinements/langchain-langgraph/lens-21-harness/taxonomy.md`
- **Skill protocolar:** `skills/langchain-langgraph-practices/SKILL.md`
- **Indice:** `_core/MODELING_PORTAL/README.md`

## Historico de versoes

| Versao | Data | Mudancas |
|--------|------|----------|
| 1.0.0 | 2026-07-06T08:26:57+00:00 | Versao inicial (v1.33.0). |
