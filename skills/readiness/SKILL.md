---
description: "Avalia prontidao para qualquer transicao de fase: briefing->modeling, onda->onda, modeling->architecture-gate, modeling->stack-gate, modeling->phase2, sdd->impl. Combina radar de cobertura com avaliacao de readiness das dimensoes criticas."
argument-hint: "[escopo: 'briefing' (default), 'wave-N', 'gate-arch', 'gate-stack', 'phase2', 'sdd', ou 'next' para detectar automaticamente]"
non_user_invocable: false
protocol_skill_role: public_invocable
allowed-tools: [Read, Glob, Grep]
---

# /readiness — Avaliacao de Prontidao para Transicao

## Contexto

O usuario quer saber se o estado atual esta completo o suficiente para uma transicao de fase. Pre-requisito a operacoes que abrem nova fase (model, dag, gate, phase2, spec, plan, implement).

## Argumentos

- **Sem argumento ou `briefing`** (default historico): readiness para iniciar Onda 0 (briefing -> modeling).
- **`wave-N`** (ex.: `wave-2`, `wave-7`): readiness para iniciar a onda N (todas as predecessoras + DAG aplicaveis).
- **`gate-arch`**: readiness para Architecture Gate (Onda 1 completa, lentes 20+28+16, wave-review aprovado).
- **`gate-stack`**: readiness para Stack Gate (Onda 7 completa, lentes 23+25+19, wave-review aprovado).
- **`phase2`**: readiness para Fase 2 (Stack Gate fechado, todas as 14 lentes elegiveis disponiveis).
- **`sdd`**: readiness para iniciar pipeline SDD (Onda 8 completa, wave-review aprovado, substrato derivavel).
- **`next`**: detectar automaticamente a proxima transicao pendente na track ativa via `metadata.yaml#tracks` e avaliar.

## Instrucoes

1. Resolver o contexto do projeto lendo `metadata.yaml`.
2. Ler `metadata.yaml#active_track`. Resolver leitura via track ativa (trunk: `{brain}/<phase>/...`; branch: `{brain}/<phase>/branches/{slug}/...` com fallback para trunk). Se ausente: nao auto-migrar (este skill e read-only) — instruir o usuario a rodar `/track` ou `/init`.
3. Resolver escopo do argumento. Se `next`: inspecionar `tracks[<active>].current_phase`, `current_wave`, `waves_completed[]`, `phase_2_completed`, `dag_completed[]` para inferir transicao pendente.
4. Acionar `briefing-radar` em modo readiness para o escopo correspondente.
5. Avaliar completude das dimensoes criticas conforme o escopo:

### Escopo `briefing` (Onda 0)
- Posicionamento (Lente 24): Visao geral, proposta de valor, publico-alvo, diferenciacao.
- Requisitos (Lente 2): NFRs, restricoes, premissas, escopo.
- Oportunidades (Lente 15): Contexto competitivo, direcoes de expansao.
- **Visao arquitetural (v1.43.0+, recomendacao soft):** se o projeto tem superficie de sistema ou componente agentico (agentes IA, orquestracao, arquitetura distribuida, multi-tenant) e `core/product-vision/` existe mas `core/architecture-vision/` nao foi materializado via `/architecture-vision`, emitir finding `architecture_vision_not_materialized` severidade `medium` (recomendacao, **nao bloqueante**) — sugerir rodar `/architecture-vision` (depois de `/product-vision`, antes de `/harness` + `/system-planes`) para que o briefing e a trinca transversal partam de uma visao arquitetural macro ja desenhada. Projeto sem topologia relevante nao emite o finding.
- **Postura de dados & analytics (v1.46.0+, recomendacao soft):** se o projeto tem superficie de dados nao-trivial (analytics de produto, experimentacao, multi-fonte de dados, warehouse/relatorios, IA com corpora de dados de produto) e `core/data-vision/` nao foi materializado via `/data-vision`, emitir finding `data_vision_not_materialized` severidade `medium` (recomendacao, **nao bloqueante**) — sugerir rodar `/data-vision enrich` (apos `/harness` + `/system-planes`, antes de `/devops`) para desenhar a arquitetura de dados/analytics antes da modelagem. Projeto sem superficie de dados relevante nao emite o finding.
- **Postura de entrega (v1.44.0+, recomendacao soft):** se o projeto tem superficie de deploy nao-trivial (qualquer produto destinado a operar em producao — app web, API, servico, agentes, jobs) e `core/devops/` nao foi materializado via `/devops`, emitir finding `devops_architecture_not_materialized` severidade `medium` (recomendacao, **nao bloqueante**) — sugerir rodar `/devops enrich` (apos `/harness` + `/system-planes` + `/data-vision`, antes de `/security`) para desenhar infra/CI-CD/ambientes/GitOps antes da modelagem. Projeto sem superficie de deploy relevante (biblioteca pura, script descartavel) nao emite o finding.
- **Postura de seguranca (v1.27.0+, recomendacao soft):** se o projeto tem superficie de risco nao-trivial (app web, agentes IA, pagamentos, dados sensiveis, code-execution) e `core/security/` nao foi materializado via `/security`, emitir finding `security_posture_not_materialized` severidade `medium` (recomendacao, **nao bloqueante**) — sugerir rodar `/security enrich` (apos `/harness` + `/system-planes` + `/devops`) antes de iniciar a modelagem. Projeto sem superficie de risco relevante nao emite o finding.

- **Direcao de design (v1.41.0+, recomendacao soft-info):** se o projeto tem superficie de front-end (app web, landing, site, cliente com UI) e o grupo de Design nao foi materializado (ausencia de `core/brand/` + `core/art-direction/`), emitir finding `design_direction_not_materialized` severidade `info` (recomendacao, **nao bloqueante**, mais suave que a de seguranca — estetica e opt-in) — sugerir a sequencia `/product-defense` -> `/brand` -> `/wireframes` -> `/art-direction` (ou `/design run`) para que a modelagem de UI (Lentes 5/6/7/31) e a implementacao de front-end tenham direcao de marca e de arte canonizada. Projeto puramente backend nao emite o finding.

### Escopo `wave-N` (qualquer onda)
- Briefing readiness (acima).
- Todas as ondas anteriores `0..N-1` em `tracks[<active>].waves_completed[]`.
- DAG da onda N existe e tem `status: completed` (`{brain}/modeling/wave-{N}/_dag.md` ou em branch).
- Wave-review da onda N-1 existente em `reviews/wave-{N-1}/_review.md` sem `critical` pendente.
- Para `N >= 2`: Architecture Gate fechado (`gates/architecture/adr-NNN-*.md` com `status: approved`).
- Para `N == 8` ou `phase-2`: Stack Gate fechado.

### Escopo `gate-arch`
- Onda 1 completa em `tracks[<active>].waves_completed[]` (inclui 1).
- Lentes 20 (governance), 28 (privacy), 16 (risks) modeladas com `status: completed`.
- Wave-review da Onda 1 sem `critical` pendente.
- Snapshot do grafo fresh (`/brain-map check` retorna `stale: false`).

### Escopo `gate-stack`
- Onda 7 completa em `tracks[<active>].waves_completed[]` (inclui 7).
- Lentes 23 (platform), 25 (release), 19 (cost) modeladas com `status: completed`.
- Wave-review da Onda 7 sem `critical` pendente.
- Architecture Gate previamente fechado.

### Escopo `phase2`
- Stack Gate fechado (`gates/stack/adr-NNN-*.md` com `status: approved`).
- 14 lentes elegiveis (3, 7, 8, 10, 11, 12, 13, 17, 21, 22, 23, 25, 26, 31) modeladas em Fase 1.
- Snapshot do grafo fresh.

### Escopo `sdd`
- Onda 8 completa.
- Wave-review da Onda 8 aprovado.
- Phase 2 conforme readiness — quando `tracks[<active>].phase_2_completed: false` ou `inherited` invalido (ver `/spec` Phase 2 gate v1.4.2+): warning.
- 12 pre-requisitos do `sdd-substrate` atendidos (verificar via `/brain-query` — node existence das lentes 24, 2, 1, 4, 11, 22, 12, 31, 27, 8, 25, 17 + ADRs dos gates).
- Substrato pode estar ausente (sera consolidado por `/spec`); presente nao e obrigatorio para readiness.

6. Calcular score:
   - Score >= 0.85: **prontidao alta** — recomendar prosseguir.
   - Score 0.7-0.84: **prontidao adequada** — prosseguir com ressalvas listadas.
   - Score 0.5-0.69: **prontidao parcial** — recomendar complementar lacunas antes de avancar.
   - Score < 0.5: **nao pronto** — bloqueio de avanco recomendado.

7. Apresentar relatorio com:
   - Veredicto (pronto / pronto-com-ressalvas / nao-pronto).
   - Score numerico.
   - Lacunas listadas com severidade (`critical` / `high` / `medium`).
   - Comando sugerido proxima acao (`/model wave-N`, `/dag N`, `/gate-arch`, etc.).

8. Skill e read-only — nao modifica `metadata.yaml`. Apenas reporta. Decisao de prosseguir e do operador.

## Notas

- `/readiness` nao executa transicao — apenas avalia. Bloqueios canonicos (`gate-arch`, `gate-stack`) permanecem nas skills `/model`, `/dag`, `/phase2`.
- Em modo branch: avaliacao usa pista da branch + fallback ao trunk para artefatos nao tocados.
- Pre-requisito tipico antes de `/dag`, `/gate-arch`, `/gate-stack`, `/phase2`, `/spec`.
- **(v1.27.0+, estendido v1.44.0+/v1.46.0+) Recomendacoes soft de dados, entrega e seguranca:** `/readiness briefing` sugere `/data-vision` quando ha superficie de dados e `core/data-vision/` esta ausente — finding `data_vision_not_materialized` (`medium`, **nao bloqueante**); `/devops` quando ha superficie de deploy e `core/devops/` esta ausente — finding `devops_architecture_not_materialized` (`medium`); e `/security` quando ha superficie de risco e `core/security/` esta ausente — finding `security_posture_not_materialized` (`medium`). A familia transversal recomendada antes da modelagem e `/harness` -> `/system-planes` -> `/data-vision` -> `/devops` -> `/security`.
