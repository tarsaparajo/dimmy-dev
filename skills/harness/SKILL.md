---
name: harness
description: Cognitive Harness Designer (v1.21.0+) — detecta agentes IA mencionados no briefing, materializa core/harness/ com 9 Harness Dimensions + 11 mecanismos transversais + anti-padroes possiveis. Aciona briefing-harness com modos list (apenas listar o descrito) ou enrich (foresight cirurgico para fechar lacunas). Suporta --agent=<id> para enriquecimento seletivo, --refresh para re-leitura idempotente, e sugere /canonize core/harness/ quando estabilizado.
non_user_invocable: false
protocol_skill_role: public_invocable
---

# /harness — Cognitive Harness Designer

## Contexto

O operador quer materializar, listar ou enriquecer a estrutura de **harness em torno dos agentes IA do projeto** seguindo as 9 Harness Dimensions canonicas. Materializacao vai para `core/harness/` no repo root, separado do briefing. Quando estabilizado, pode ser canonizado via `/canonize core/harness/` ganhando sincronia bilateral com o briefing.

## Instrucoes

1. Acionar o agente `briefing-harness`.
2. Interpretar argumentos:
   - **`list`** (sem argumentos extras): materializa apenas o que ja existe descrito no briefing sobre agentes — listagem + diagrama Mermaid de relacoes + 9 dimensoes preenchidas apenas com o que o briefing diz, `Nao descrito.` no resto. Sem sugestoes, sem foresight, sem anti-padroes.
   - **`enrich`**: materializa **listagem + diagrama + sistematizacao com foresight cirurgico para fechar lacunas das 9 dimensoes**. Inclui:
     - **Gate de stack-lens (v1.33.0+):** o agente pergunta ao operador se a stack agentic e **LangChain + LangGraph**. Se **sim** (ou se o operador passou `--stack-lens=langchain-langgraph`), o agente materializa, EM PARALELO ao harness agnostico, um **overlay LangChain+LangGraph** otimizado com as melhores praticas do ecossistema nas 9 dimensoes — SEM sobrescrever o harness agnostico (fonte canonica). Se nao mencionado/nao: permanece agnostico (comportamento atual). O harness base **NUNCA decide stack** — o overlay e projecao paralela opcional declarada pelo operador. Os termos concretos de API sao resolvidos em runtime via Context7.
     - Sugestoes cirurgicas para cada dimensao ausente baseadas em arquetipo detectado (com **sinais de maturidade** por sub-item).
     - Diretriz **COT-first** com hierarquia estrita (reasoning nativo = ultimo recurso): `cot_explicit_native_off` (DEFAULT — CoT explicito no harness, nativo OFF) > `direct_no_cot_native_off` (tarefa simples, nativo OFF) > `native_reasoning_on` (excecao rara, `reasoning_native_rationale` obrigatorio). Anti-caixa-preta, ancorado em Identity + Observability (9.6) + Determinism Boundary + Loop Engineering. PAUSA se `native_reasoning_on` sem rationale em agente auditavel/compliance.
     - Anti-padroes possiveis para cada agente neste projeto (linhas gerais).
     - Mecanismos transversais aplicaveis ao projeto.
     - **Camadas Transversais** (Loop, System Planes, Security, Trust & Provenance, Determinism Boundary, Failure & Resilience, Cost, Evaluation & QA, Governance, Evolution) apontadas por agente para nao escaparem da modelagem.
     - Lacunas adjacentes detectadas (sugere acionar `briefing-foresight` quando extrapola harness).
   - **`enrich --agent=<id>`**: enriquecimento seletivo apenas do agente especificado.
   - **`enrich --stack-lens=langchain-langgraph`** (v1.33.0+): pre-responde o gate de stack-lens (equivale a responder "sim") — materializa direto o overlay LangChain+LangGraph paralelo, sem a pergunta interativa.
   - **`refresh`**: re-leitura do briefing + diff com `core/harness/` existente. Atualiza apenas o que mudou, com human-gate em duas etapas. Nunca destroi customizacoes humanas (incl. o overlay LangChain+LangGraph quando existir).
3. O agente sempre:
   - Faz **Sistematizacao Preview** ao operador antes de gravar (human-gate bloqueante).
   - Aplica **densidade tecnica + verbosidade minima** — sub-itens das 9 dimensoes como cabecalho denso com 2-4 linhas tecnicas.
   - **NUNCA escreve system prompts na integra** — apenas diretrizes ricas.
   - Adiciona notas `> Para detalhamento na modelagem (Lente 21): ...` em cada sub-item complexo.
   - Le `skills/harness-9-dimensions/SKILL.md` (protocolar) como fonte da verdade taxonomica.
4. Apos materializacao, agente:
   - Aciona `/brain-map rebuild` para materializar nodes + edges no grafo.
   - **NAO** canoniza automaticamente. Sugere ao operador rodar `/canonize core/harness/` quando estiver pronto.
5. **Apontamento canonico no briefing acontece via `/canonize`** — esta skill apenas materializa em `core/harness/`. Canonizacao + sincronia bilateral sao da skill `/canonize`.

## Comandos de exemplo

```
/harness list                          # listar apenas o descrito no briefing
/harness enrich                        # foresight cirurgico completo + 9 dimensoes + anti-padroes
/harness enrich --agent=mirror-protocol  # enriquecer apenas Mirror Protocol
/harness enrich --stack-lens=langchain-langgraph  # pre-responde "sim" ao gate de stack-lens + gera overlay LangChain+LangGraph paralelo
/harness refresh                       # re-leitura idempotente com diff + human-gate
```

## Pre-condicoes

- Briefing existe e foi minimamente populado (pelo menos agentes mencionados).
- `metadata.yaml#active_track` resolvivel.
- Em modo `refresh`: `core/harness/` deve existir previamente.

## Pos-condicoes

- Pasta `{repo-root}/core/harness/` materializada com estrutura canonica:
  - `README.md` (visao geral + diagrama macro).
  - `_agents-graph.md` (Mermaid).
  - `_agents-inventory.md` (tabela).
  - `_9-dimensions-coverage.md` (matriz).
  - Em modo `enrich`: `_cross-cutting-mechanisms.md` + `_meta-analysis.md`.
  - `agents/{agent-id}/_harness.md` por agente detectado.
  - Quando dimensao densa: `agents/{agent-id}/{dimension}.md` separado.
  - **Overlay LangChain+LangGraph (v1.33.0+, so quando stack-lens ON):** `_langchain-langgraph-lens.md` (global) + `agents/{agent-id}/langchain-langgraph.md` (por agente). Paralelos ao agnostico, `stack_lens_status: active`, nunca sobrescrevem o `_harness.md`.
- Grafo materializado atualizado via `/brain-map rebuild`.
- `metadata.yaml#tracks[<active>].last_activity_at` atualizado.

## Referencias

- Agente acionado: `agents/briefing/briefing-harness.md`.
- Skill protocolar canonica (fonte da verdade taxonomica): `skills/harness-9-dimensions/SKILL.md`.
- Skill protocolar do overlay LangChain+LangGraph (v1.33.0+): `skills/langchain-langgraph-practices/SKILL.md`.
- Skill irma (planes externos): `skills/system-planes/SKILL.md` + `skills/harness-integration-planes/SKILL.md`.
- Skill irma (canonizacao): `skills/canonize/SKILL.md`.
- Lente consumidora primaria: Lente 21 (Harness Engineering AI/Agentic) — Onda 6.

ARGUMENTS: $ARGUMENTS
