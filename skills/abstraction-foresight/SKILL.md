---
description: "Executa o Abstraction Foresight Gate de uma onda — decide quais abstracoes estrategicas serao materializadas antes do DAG da mesma onda travar os eixos das lentes. Output (abstraction-decisions.md) e input do DAG. Roda tipicamente antes de Onda 0, 2, 3, 4, 6, 7 (v1.11.0+)."
argument-hint: "[<wave-number>]"
non_user_invocable: false
protocol_skill_role: public_invocable
allowed-tools:
  - Read
  - Write
  - Edit
  - Glob
  - Grep
  - Bash
---

# /abstraction-foresight — Abstraction Foresight Gate por Onda

## Contexto

O usuario quer decidir, antes do DAG da onda, quais abstracoes estrategicas serao materializadas. Abstracao e decisao de produto que **muda quais eixos viram para o DAG** — por isso precede o DAG.

Exemplo: decidir "Provider Abstraction em pagamento" antes do DAG da Onda 2 abre eixo novo na lens-12-integrations e na lens-14-coupling — sem essa decisao previa, o DAG teria apenas eixos canonicos genericos.

## Argumentos

- **Sem argumento:** detectar a proxima onda relevante para abstracao (Onda 0, 2, 3, 4, 6, 7) sem `abstraction-decisions.md` na track ativa. Se todas as relevantes tem artefato, informar e parar.
- **`<wave-number>`** (0..8): forcar onda especifica. Permite rodar para qualquer onda (incluindo 1, 5, 8) se operador julgar pertinente.

## Quando rodar

Tipicamente antes do DAG das ondas que **materializam abstracao**:

| Onda | Foco do gate |
|------|--------------|
| 0 | Capability Catalog estrategico, Provider macro, Tenant inicial, Pricing |
| 2 | Domain / Module / Bounded Context / ACL como decisao de fronteira |
| 3 | Sistemas externos como providers trocaveis, Tenant explicita, Data Schema |
| 4 | Feature Flag, Policy, Variability, MDA, Schema-Driven |
| 6 | Orchestrator, Broker, Event como cidadaos primarios |
| 7 | Environment, Resource, Pricing operacional |

Ondas 1, 5, 8 herdam decisoes de abstracao das ondas anteriores — gate proprio nao e necessario por default.

Detalhamento completo em `_core/ABSTRACTION_FORESIGHT_PROTOCOL.md`.

## Instrucoes

1. Resolver contexto do projeto lendo `metadata.yaml`.
2. **Active track resolution:** ler `metadata.yaml#active_track`. Se ausente: auto-migrar para trunk e avisar. Reportar a track ativa antes de prosseguir.
3. Determinar onda alvo:
   - Sem argumento: identificar proxima onda relevante (0, 2, 3, 4, 6, 7) sem `abstraction-decisions.md` na track ativa. Se todas tem, informar e parar.
   - Com argumento: validar que onda existe (0..8).
4. Validar pre-requisitos da onda:
   - Briefing existe e nao esta vazio.
   - Ondas anteriores com modelagem completa (ou pelo menos iniciada).
   - Architecture Gate fechado se onda >= 2.
   - Stack Gate fechado se onda >= 8 ou se re-avaliacao pos-stack.
5. Detectar re-execucao: se `abstraction-decisions-wave-{N}.md` ja existe, modo re-execucao (preservar `decision_history[]`).
6. **Acionar o agente `abstraction-foresight`** passando:
   - `wave_number`: N
   - `mode`: initial | re_run
   - `active_track`: {trunk | branch + slug}
7. Apos conclusao, validar coerencia:
   - Artefato gravado no path correto.
   - Schema respeitado (`schemas/modeling/abstraction-decisions-schema.md`).
   - Edges `consults_canonical` declarados.
8. Avisar ao operador:
   - Resumo (X modeled, Y deferred, Z discarded).
   - Eixos novos sugeridos para o DAG.
   - Proximo passo: rodar `/dag {N}` que vai consumir este artefato como input.

## Cuidados

- **Operador nao e obrigado a rodar.** Onda pode prosseguir sem `abstraction-decisions.md` — DAG opera apenas com eixos canonicos.
- **Decisoes anteriores read-only.** Gate de Onda N nao re-discute decisao de Onda M<N.
- **Re-execucao preserva historico.** `decision_history[]` append-only.
- **Edges automaticos.** Brain-map materializa `consults_canonical` apontando para `ABSTRACTION/core/TAXONOMY.md` + `ABSTRACTION/core/AXES_CATALOG.md`.

## Referencias cruzadas

- Protocolo: `_core/ABSTRACTION_FORESIGHT_PROTOCOL.md`
- Agente: `agents/modeling/abstraction-foresight.md`
- Schema do artefato: `schemas/modeling/abstraction-decisions-schema.md`
- Template: `templates/brain/abstraction-decisions.md`
- Taxonomia: `_core/ABSTRACTION/core/TAXONOMY.md`
- Catalogo de eixos: `_core/ABSTRACTION/core/AXES_CATALOG.md`
- DAG integrado: `agents/modeling/decision-axes-gate.md`
