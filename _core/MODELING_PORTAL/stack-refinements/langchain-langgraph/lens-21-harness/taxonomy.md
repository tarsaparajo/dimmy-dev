---
type: lens_portal_stack_refinement_taxonomy
lens_number: 21
lens_slug: "harness"
stack_slug: "langchain-langgraph"
portal_version: "1.0.0"
last_updated_at: "2026-07-06T08:26:57+00:00"
plugin_introduced_at: "1.33.0"
---

# Portal Taxonomico — Lente 21: Harness Engineering (refinamento sob stack LangChain+LangGraph)

**Tipo:** Documento canonico de refinamento de lente para a stack LangChain+LangGraph (roteado por ADR de Stack Gate).
**Consumidor primario:** `lens-21-harness` quando o Stack Gate decidiu LangChain+LangGraph (verificado lendo `{slug}-brain/gates/stack/` — `stack_adr.category: framework` cujo `stack_adr.decision` nomeia LangChain + LangGraph, ou o eixo `Agent framework` escolheu ambos).
**Consumidores secundarios:** `phase-2-orchestrator` (re-consulta obrigatoria pos-Stack-Gate), `evolving-feature`, `wave-reviewer` (categoria `lens_portal_compliance`).
**Heranca canonica:** este documento **complementa** `_core/MODELING_PORTAL/core/lens-21-harness/taxonomy.md`. NAO duplica; refina. Refina, nao substitui.
**Companheiro:** `_core/MODELING_PORTAL/stack-refinements/langchain-langgraph/lens-21-harness/axis-cross.md`.

> **Distincao vs. `platforms/`:** este tree roteia por **decisao de stack** (ADR do Stack Gate), tipicamente ativado em **Fase 2** pos-Stack-Gate. O tree `platforms/` roteia por **superficie** (`client_surfaces`), no Architecture Gate.

> **Nivel — agnostico de API-literal:** este refinamento fica no nivel arquitetural/conceitual. Os **termos concretos e atuais da API** de LangChain/LangGraph sao resolvidos em runtime pela lente via **Context7** (fallback web), nunca cravados aqui — a API muda e cravar nomes datados desatualiza o portal.

---

## Filosofia

Quando a stack agentic e LangChain + LangGraph, a modelagem de Harness Engineering (Lente 21) deve
nascer ja otimizada com o que o ecossistema faz de melhor: **tools** como capacidades de primeira
classe, **workflow com estado** (grafo que ramifica, volta e faz loop com controle), **human-in-the-loop**
e **persistencia/checkpoint** embutidos, e os quatro pilares de confiabilidade (observabilidade,
eval, guardrails, ciclo de melhoria). O refinamento trava as melhores praticas do ecossistema como
repertorio — **recomendacoes, nunca imposicao** — para que nao haja gap quando a stack e essa, sem
rigidificar projetos com contexto proprio.

O repertorio conceitual completo vive na skill protocolar `skills/langchain-langgraph-practices/SKILL.md`
(lida integralmente pela lente). Este documento e a face-modelagem desse repertorio: como ele refina os
eixos e a modelagem da Lente 21.

---

## Refinamentos sobre o core

### Vocabulario conceitual adicional sob LangChain+LangGraph

Conceitos duradouros que o output da Lente 21 deve considerar (sem nomes literais de API):

- **Tool com contrato minimo** — nome claro, entrada/saida tipadas, descricao-como-contexto, tratamento de erro, escopo/limite.
- **Read tool vs write tool** — politicas distintas; escrita sensivel com aprovacao humana; banco read-only.
- **Anti-Corruption Layer (ACL)** — camada deterministica (traduz/valida/limita/registra) entre agente e sistema.
- **Workflow com estado / grafo** — estado explicito, ramificacao, loop com limite, nos de verificacao.
- **Subgrafo** — decomposicao controlada; multi-agente como ultimo recurso.
- **Human-in-the-loop** — humano como tool; aprovar/editar/rejeitar/responder; pausa e retomada.
- **Checkpoint/persistencia** — estado persistido por thread; dev vs producao; replay/time-travel.
- **Guardrails 3 camadas** — input/tool/agent; injection direto e indireto; excessive agency.
- **Structured output** — formato forcado como guardrail (nos de roteamento).
- **Tool registry (MCP)** — governado, proprio; nunca terceiro nao-auditado.
- **Golden dataset (~50)**, **LLM-as-judge**, **lock de modelo** + regressao, **golden signals**, **trace como historia da execucao**.
- **COT explicito em nos nomeados do grafo** — cada passo de raciocinio como ponto de controle (COT-first).

### Praticas adicionais (recomendacoes) sob LangChain+LangGraph

- Modelar cada tool com contrato tipado e ACL; separar read de write; banco read-only por padrao.
- Modelar o fluxo deterministico como grafo com estado explicito; limites de loop; nos de verificacao no lugar de retry dirigido pelo agente.
- Modelar gates HITL como nos explicitos com persistencia por tras (pausa/retomada real).
- Modelar os guardrails nas 3 camadas, com guard de saida em tools que trazem conteudo externo.
- Modelar observabilidade (trace + golden signals), eval (golden dataset + LLM-as-judge — cross `agent-evaluation-protocol`) e lock de modelo com regressao.
- Modelar reasoning como COT explicito em nos nomeados (COT-first); reasoning nativo so com rationale.

### Anti-padroes adicionais sob LangChain+LangGraph

- Agente com conexao crua/escrita ao banco; tool generica (transfere risco ao agente).
- Regra de negocio/permissao no prompt em vez de codigo duro.
- Grafo sem limite de loop; multi-agente como primeira escolha.
- HITL declarado sem persistencia (nao pausa/retoma de fato — ver regra invalida no axis-cross).
- Guardrail so no prompt; tool de conteudo externo sem guard de saida; registry de terceiro nao-auditado.
- "Latest" de modelo em producao; ausencia de eval/trace.
- Termos literais de API cravados na modelagem (devem vir de Context7 em runtime).

### Gatilhos de deteccao (ADR de Stack Gate)

- `stack_adr.category: framework` com `stack_adr.decision` nomeando **LangChain** e **LangGraph**; OU
- eixo `Agent framework` (core axis-cross da Lente 21 / `DECISION_AXES_BY_LENS.md`) com ambos escolhidos.
- Verificacao lendo `{slug}-brain/gates/stack/` (identico a ativacao condicional de MCP por stack — `_core/ARCHITECTURAL_PLAYBOOK` §9.2).

### Heuristicas adicionais sob LangChain+LangGraph

- Problema fechado -> priorizar workflow com estado; problema aberto multi-turno -> agente com tools; multi-agente so quando um agente unico estoura contexto.
- POC de recuperabilidade antes de comprometer RAG.
- Custo previsivel por no (workflow) vs custo que escapa (multi-agente) — pesar no eixo de custo.

---

## Skill protocolar de referencia

`skills/langchain-langgraph-practices/SKILL.md` — conjunto coeso `cs-langchain-langgraph-practices`
(indice + 6 partes), lido **integralmente** pela lente. Carrega o repertorio conceitual completo do
ecossistema mapeado sobre as 9 Harness Dimensions + 10 Camadas Transversais + COT-first.

---

## Referencias cruzadas

- **Core desta lente:** `_core/MODELING_PORTAL/core/lens-21-harness/taxonomy.md`
- **Axis-cross do refinamento:** `_core/MODELING_PORTAL/stack-refinements/langchain-langgraph/lens-21-harness/axis-cross.md`
- **Skill protocolar:** `skills/langchain-langgraph-practices/SKILL.md`
- **Overlay de briefing (insumo empirico quando canonizado):** `core/harness/agents/{id}/langchain-langgraph.md`
- **Doutrina de ativacao condicional por stack + Context7:** `_core/ARCHITECTURAL_PLAYBOOK/secoes/secao-09-mcps-fallbacks.md`
- **Indice:** `_core/MODELING_PORTAL/README.md`

## Historico de versoes

| Versao | Data | Mudancas |
|--------|------|----------|
| 1.0.0 | 2026-07-06T08:26:57+00:00 | Versao inicial (v1.33.0). |
