---
name: langchain-langgraph-practices
description: "Skill protocolar canonica (v1.33.0+) das melhores praticas de LangChain + LangGraph mapeadas sobre as 9 Harness Dimensions + 10 Camadas Transversais + COT-first. Consumida CONDICIONALMENTE (so quando a stack e LangChain+LangGraph) por briefing-harness (overlay paralelo em core/harness/) e por lens-21-harness + phase-2-orchestrator (camada de refinamento de stack pos-Stack Gate). NAO invocavel diretamente. Nivel arquitetural amplo, agnostico de termos exatos de API — os termos concretos e atuais sao resolvidos em runtime pelos agentes consumidores via Context7 (fallback web). Preserva vocabulario conceitual estavel do ecossistema em ingles."
non_user_invocable: true
protocol_skill_role: internal_canonical_reference
substrate_status: cohesive_index
cohesive_set_id: cs-langchain-langgraph-practices
split_axis: parts
parts:
  - skills/langchain-langgraph-practices/parts/01-tools-e-orquestracao.md
  - skills/langchain-langgraph-practices/parts/02-workflow-estado-e-grafo.md
  - skills/langchain-langgraph-practices/parts/03-human-in-the-loop-e-persistencia.md
  - skills/langchain-langgraph-practices/parts/04-confiabilidade-e-guardrails.md
  - skills/langchain-langgraph-practices/parts/05-eval-observabilidade-e-lock.md
  - skills/langchain-langgraph-practices/parts/06-crosswalk-9-dimensoes.md
reading_contract: cohesive_index_of_set
---

# Skill Protocolar — Melhores Praticas LangChain + LangGraph

**Tipo:** Skill protocolar interna, nao invocavel diretamente. Indice de conjunto coeso fragmentado por P19.
**Introduzida em:** v1.33.0.
**Consumidores primarios:** `briefing-harness` (overlay LangChain+LangGraph em `core/harness/`, quando o operador confirma a stack), `lens-21-harness` (camada de refinamento de stack na modelagem, quando o Stack Gate decidiu LangChain+LangGraph), `phase-2-orchestrator` (re-consulta obrigatoria da Lente 21 em Fase 2).
**Consumidores secundarios:** `wave-reviewer`, `spec-reviewer` (auditoria de aderencia quando o overlay/refinamento existe), `briefing-foresight` (quando foresight toca stack agentic).
**Companheiras:** `skills/harness-9-dimensions/SKILL.md` (as 9 dimensoes + 70 sub-itens + 10 Camadas Transversais que esta skill instancia), `skills/agent-evaluation-protocol/SKILL.md` (disciplina EDD — referenciada, nao duplicada), `skills/harness-integration-planes/SKILL.md` (planes externos).

> **Este arquivo e o INDICE de um conjunto coeso fragmentado por P19.** O conteudo vive em 6 fragmentos sob `skills/langchain-langgraph-practices/parts/`. Para consumir a doutrina completa (overlay de harness, refinamento de modelagem, auditoria), **ler o conjunto coeso inteiro** — leitura parcial e detectada como `partial_substrate_read` (severidade critica) pelos revisores. Cada parte abre com banner de fragmento.

---

## 1. Filosofia canonica

O ecossistema **LangChain + LangGraph** e uma das stacks mais adotadas para construir agentes e workflows com LLM em producao. Esta skill NAO e um tutorial de framework — e a **projecao das melhores praticas do ecossistema sobre a arquitetura canonica do Cognitive Harness** do plugin. Quando (e SOMENTE quando) um projeto declara essa stack, a modelagem de harness — no briefing e na modelagem — deve nascer ja otimizada com o que o ecossistema faz de melhor, sem que isso engesse projetos com outro contexto.

A tese central que organiza toda esta skill: **o valor de um agente nao esta no modelo, esta nas ferramentas (tools) que ele orquestra e nos mecanismos de confiabilidade em volta dele.** Um modelo excelente sem tools boas so responde com o que tem no treinamento — insuficiente para solucoes comerciais. Um modelo modesto com tools bem desenhadas, guardrails, observabilidade e eval opera de forma confiavel. O ecossistema LangChain+LangGraph e o veiculo de implementacao dessa tese: LangChain da a anatomia de **tools** e a composicao; LangGraph da o **workflow com estado**, o **human-in-the-loop** e a **persistencia** que tornam a orquestracao auditavel e controlada.

Esta skill e, por construcao, uma **LENTE DE RECOMENDACAO — nunca de imposicao**. Melhores praticas sao recomendacoes: o operador e a modelagem decidem o que aplicar, dado o contexto concreto do projeto. A skill trava as melhores praticas como repertorio para nao haver gap quando a stack e LangChain+LangGraph — nao para rigidificar.

### 1.1 Projecao paralela, nunca substitutiva

A harness agnostica permanece a fonte canonica. Esta camada e **paralela e aditiva**: no briefing, materializa um overlay separado (nunca reescreve o `_harness.md` agnostico); na modelagem, refina o portal da Lente 21 EM ADICAO ao core (nunca substitui). O harness agnostico continua valido; o overlay o especializa para quem escolheu a stack.

---

## 2. Invariantes desta skill

Espelham as invariantes de `harness-9-dimensions` §10 e `security-domains`. Violacao = anti-padrao operacional detectavel.

1. **Autocontida.** Este documento e as suas partes NAO referenciam nenhuma fonte externa de origem (material, curso, autor, transcricao). Todo o conhecimento e apresentado como doutrina propria e autossuficiente.
2. **Agnostica de termos EXATOS de API (INVARIANTE CENTRAL).** O nivel e **arquitetural amplo**, conceitual — como uma discussao de arquitetura de sistemas, nao um tutorial. O vocabulario do ecossistema so aparece quando **estrutural e estavel**: o termo generico **`tool`**, mais conceitos duradouros (`human-in-the-loop`, `workflow com estado`, `subgrafo`, `checkpoint/persistencia`, `structured output`, `conditional routing`, `state como memoria`, `tool registry`). **NAO** se cravam nomes literais de API, assinaturas de funcao, nomes de decorators, nomes de classes de checkpointer ou metodos — porque a API muda com o tempo e cravar nomes datados desatualiza a skill. Nomes concretos e atuais sao **responsabilidade dos agentes consumidores em runtime** (§4).
3. **Recomendacoes, nunca prescricoes hardcoded.** A skill e repertorio; o operador/a modelagem decidem. Nenhuma pratica e imposta como obrigatoria fora do human-gate.
4. **Enriquecimento aditivo.** Evolucoes desta skill acrescentam, nunca truncam praticas ja canonizadas.
5. **Vocabulario canonico do harness preservado.** As 9 dimensoes, os 70 sub-itens e as 10 Camadas Transversais mantem os nomes canonicos de `harness-9-dimensions`. Esta skill os INSTANCIA no ecossistema, nao os renomeia.

---

## 3. Applicability heuristic — quando a lente esta ON

**A lente LangChain+LangGraph esta ON quando a stack agentic do projeto e LangChain + LangGraph.** Fora disso, comportamento agnostico normal (nenhum overlay produzido, nenhum refinamento consultado).

| Lado | Sinal de ativacao (ON) |
|------|------------------------|
| **Briefing (`/harness enrich`)** | O operador confirma, no gate de stack-lens, que a stack e LangChain+LangGraph (ou passa `--stack-lens=langchain-langgraph`). Sem confirmacao = agnostico. |
| **Modelagem (Lente 21)** | Existe ADR de Stack Gate em `{slug}-brain/gates/stack/` com `stack_adr.category: framework` cujo `stack_adr.decision` nomeia LangChain + LangGraph (ou o eixo `Agent framework` escolheu ambos). Verificacao identica a ativacao condicional de MCP por stack (`_core/ARCHITECTURAL_PLAYBOOK` §9.2). |

Quando OFF: a skill nao e lida, nenhum artefato paralelo e gerado. Quando ON mas o operador declina uma pratica especifica: a pratica fica registrada como recomendacao nao-adotada, nunca imposta.

---

## 4. Doutrina Context7 (resolucao de termos de API em runtime)

Consequencia direta da Invariante 2: **os termos concretos e atuais da API do ecossistema sao resolvidos pelos agentes consumidores no ponto de uso**, nunca cravados aqui.

- **`briefing-harness`**, ao materializar o overlay em `core/harness/`, DEVE consultar **Context7** (prioridade alta; fallback `web_fetch` + `web_search`, conforme `_core/ARCHITECTURAL_PLAYBOOK` §9) para os nomes atuais das primitivas de LangChain/LangGraph que instanciam cada recomendacao conceitual — e conferir se surgiu termo/capacidade novo.
- **`lens-21-harness`** e **`phase-2-orchestrator`**, ao modelar/validar a Lente 21 com a stack decidida, DEVEM fazer a mesma consulta Context7 (fallback web) antes de gravar — os termos concretos entram na modelagem naquele momento, atualizados.
- Esta skill carrega apenas os **conceitos duradouros**; o MCP carrega os **nomes atuais**. Assim a doutrina fica estavel e os termos nunca desatualizam.

> **Regra pratica:** escopo restrito por consulta (uma capacidade por query — ex.: "como pausar e retomar um workflow para aprovacao humana", "como persistir o estado de um workflow entre execucoes"). Nao consultar a doc inteira. Registrar a consulta na evidencia do artefato materializado.

---

## 5. Estrutura do conjunto coeso

| Parte | Arquivo | Conteudo | Dimensoes/camadas que instancia |
|-------|---------|----------|--------------------------------|
| 01 | `parts/01-tools-e-orquestracao.md` | Agente como orquestrador; anatomia de uma boa **tool**; read vs write tools; Anti-Corruption Layer; regra de negocio no sistema (nao no prompt); autorizacao em codigo duro | Skills, Protocols, Permission |
| 02 | `parts/02-workflow-estado-e-grafo.md` | Workflow com estado vs stateless; no/grafo que ramifica e volta; loops com limite; subgrafos; nos de verificacao; state como memoria | Memory, Control, Protocols, Context |
| 03 | `parts/03-human-in-the-loop-e-persistencia.md` | Human-in-the-loop (humano como tool; aprovar/rejeitar/editar); pausa e retomada; checkpoint/persistencia (dev vs producao, escopo por thread, replay) | Communication, Permission, Memory, Observability + T.0 Human Oversight |
| 04 | `parts/04-confiabilidade-e-guardrails.md` | Guardrails 3 camadas (input/tool/agent); prompt injection direto + indireto; MCP como tool registry governado; custo/latencia | Permission, Control, Protocols + T.2 Trust, T.9 Security |
| 05 | `parts/05-eval-observabilidade-e-lock.md` | Golden datasets (~50 casos); LLM-as-judge; versionamento + lock de prompt/modelo/tool; observabilidade / golden signals; trace como historia da execucao | Observability + T.3 Determinism, T.6 Evaluation, T.8 Evolution, T.5 Cost |
| 06 | `parts/06-crosswalk-9-dimensoes.md` | **Sustentacao:** tabela cruzando as 9 dimensoes + as 10 Camadas Transversais x padrao conceitual do ecossistema x anti-padrao; mapeamento COT-first | TODAS |

---

## 6. Como e consumida (por agente)

Espelha `harness-9-dimensions` §9.

### 6.1 Por `briefing-harness` (overlay no briefing)

Quando o operador confirma a stack (modo `enrich`, gate de stack-lens), `briefing-harness`:
1. Le esta skill **integralmente** (conjunto coeso — segue `parts[]`).
2. Consulta Context7 para os termos atuais da API (§4).
3. Materializa, EM PARALELO ao harness agnostico, o overlay: global `core/harness/_langchain-langgraph-lens.md` + por-agente `core/harness/agents/{agent-id}/langchain-langgraph.md`. Nunca edita o `_harness.md` agnostico.
4. Renderiza a Parte 06 (crosswalk) contra o conteudo agnostico de cada agente, como recomendacoes.
5. Marca cada artefato overlay com `stack_lens: langchain_langgraph` + `stack_lens_status: active` (schema `harness-agent-schema`).

### 6.2 Por `lens-21-harness` e `phase-2-orchestrator` (refinamento na modelagem)

Quando o Stack Gate decidiu LangChain+LangGraph, a Lente 21 (tipicamente na Fase 2 pos-Stack-Gate):
1. Detecta o ADR de framework (§3) e le a camada de refinamento de stack `_core/MODELING_PORTAL/stack-refinements/langchain-langgraph/lens-21-harness/{taxonomy,axis-cross}.md` **em adicao** ao portal core (refina, nao substitui).
2. Le esta skill integralmente.
3. Consulta Context7 para os termos atuais (§4).
4. Aplica as recomendacoes stack-specific ao delta de modelagem; registra `stack_refinements_consulted: [langchain-langgraph]` e os edges `consults_canonical`.
5. Consome os overlays de `core/harness/agents/{id}/langchain-langgraph.md` como verdade empirica quando existirem (`/harness` + `/canonize`).

---

## 7. Edges materializados

- **`derived_from`** — cada parte -> este indice (6 edges).
- **`sibling_of`** — cada parte <-> cada outra parte do mesmo split.
- **`cohesive_sets[cs-langchain-langgraph-practices]`** — entrada no indice de conjuntos coesos.
- **`consults_canonical`** (declarado pelos consumidores) — `briefing-harness`/`lens-21-harness` -> esta skill (`consultation_kind: protocol_skill`).

Re-fragmentacao futura (adicionar parte) exige atualizar `must_read_together_with[]` em TODAS as parts + neste indice + tabela §5.

---

## 8. Referencias cruzadas

- **Skill companheira (taxonomia das 9 dimensoes):** `skills/harness-9-dimensions/SKILL.md`.
- **Skill companheira (EDD — referenciada em eval, nao duplicada):** `skills/agent-evaluation-protocol/SKILL.md`.
- **Agentes consumidores:** `agents/briefing/briefing-harness.md`, `agents/modeling/wave-6/lens-21-harness.md`, `agents/modeling/phase-2/phase-2-orchestrator.md`.
- **Camada de refinamento de modelagem:** `_core/MODELING_PORTAL/stack-refinements/langchain-langgraph/lens-21-harness/`.
- **Schema do overlay:** `schemas/core/harness-agent-schema.md` (`file_kind: harness_langchain_langgraph_overlay`).
- **Template do overlay:** `templates/core/harness-langchain-langgraph.md`.
- **Doutrina MCP/Context7 + ativacao condicional por stack:** `_core/ARCHITECTURAL_PLAYBOOK/secoes/secao-09-mcps-fallbacks.md` §9.
