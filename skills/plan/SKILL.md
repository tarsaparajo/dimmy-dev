---
description: "Gera plano de implementacao para fatia. Aciona sdd-planner para produzir sequencia de tasks, dependencias, e estrategia de implementacao."
argument-hint: "[nome ou id da fatia]"
non_user_invocable: false
protocol_skill_role: public_invocable
allowed-tools: [Read, Write, Edit, Glob, Grep, Bash]
---

# /plan — Plano de Implementacao

## Contexto

O usuario quer gerar o plano de implementacao de uma fatia do pipeline SDD.

## O `/plan` NAO decompoe em tasks, e a escrita e incremental (v1.104.0+)

**Medido: plano + ADRs + tasks numa unica invocacao produziu 64 mil tokens de saida e ZERO artefatos em disco.** Nao foi uma perda parcial — foi **total**: o orcamento de saida se esgotou antes da primeira gravacao, e o trabalho inteiro se perdeu. E o tamanho nao e excepcional: planos reais medem **136 kB** e **96 kB**.

**A fronteira, declarada:** o `/plan` produz o **plano** (fatias, ADRs locais, ordem, riscos). A decomposicao em tasks e do `/task`, e essa separacao **nao e organizacional — e de orcamento**.

**E a escrita e incremental, secao a secao, ao disco.** Um plano escrito inteiro em memoria e depois gravado tem o mesmo modo de falha: qualquer interrupcao antes da gravacao final custa **tudo**. Escrevendo por secao, a interrupcao custa **a secao corrente**, e o que ja esta em disco continua util — inclusive para retomar.

> *Um artefato que so existe quando o ultimo byte e escrito e um artefato que nao existe durante todo o tempo em que ele esta sendo feito.*

## Instrucoes

1. Resolver o contexto do projeto lendo `metadata.yaml`.
2. **Active track resolution:** ler `metadata.yaml#active_track` para resolver paths.
3. Verificar pre-requisito: spec da fatia deve existir.
4. **Spec-review blocking gate:** verificar se existe relatorio de spec-review para a fatia em `reviews/spec-review/{spec_id}.md` (trunk) ou `reviews/branches/{slug}/spec-review/{spec_id}.md` (branch).
   - Se nao existe: **BLOQUEAR** e instruir `/spec-review {spec_id}` (v1.76.0+). Ate a v1.75.0 este gate dizia "recomendado, nao obrigatorio" aqui enquanto o `impl-executor` §0.1 ja **bloqueava** com `spec_review_missing` severidade `critical` — duas metades do mesmo pipeline com contratos opostos, e a mais permissiva era a que o operador lia primeiro. O review mais barato do ciclo era opcional exatamente na fase em que corrigir ainda custa pouco. **Valvula:** override registrado (`OVERRIDE: {justificativa}`, TTL 14 dias, mesma gramatica dos gates) — quem pula, pula por escrito.
   - Se existe e tem `critical` sem override: bloquear e listar achados bloqueantes. Sugerir corrigir spec ou rodar `/spec-review` novamente apos correcao para registrar override.
   - Se existe e passou (com ou sem ressalvas): prosseguir.
5. **Anchor status gate** (consumir grafo materializado): consultar `{slug}-brain/_graph/edges.yaml` para validar `status` de cada `anchor_refs[].path` da spec da fatia. Se snapshot ausente ou defasado, invocar `/brain-map check` antes (rebuild se diff). Se algum anchor_ref tem `status: broken`: bloquear `/plan` e listar evidencias — implementacao nao pode partir de spec com ancora quebrada conforme `_core/ANCHOR_RESOLUTION_PROTOCOL.md` Secao 4. Se ha `stale`: avisar usuario que pode haver `modeling_drift` e sugerir abrir destinos antes de planejar.
5.1. **Stochastic boundary declarado obrigatorio (v1.5.0+):** verificar que a slice-spec tem `stochastic_boundary.has_stochastic_component` declarado explicitamente (true ou false — nao ausente). Se ausente: bloquear com:
    ```
    BLOQUEIO — slice-spec sem stochastic_boundary declarado.
      `/plan` exige declaracao explicita de fronteira estocastica em slice-spec.stochastic_boundary.has_stochastic_component.
      Acao: rodar `/spec` novamente — fluxo v1.5.0+ executa deteccao automatica via `sdd-slice` + `sdd-stochastic`.
            Para forcar fatia estocastica nao detectada: `/spec {slice} --stochastic`.
    ```
    Se declarado `true`: validar que os 5 artefatos obrigatorios estao presentes (`stochastic_boundary.output_contract`, `golden_dataset_ref`, `eval_suite_ref`, `guardrails[]`, `degradation_plan`). Em quebra: bloquear apontando os artefatos faltantes e sugerir reabrir `/spec --stochastic`.
6. Acionar `sdd-planner` com a spec da fatia.
7. O agente produz:
   - Sequencia de tasks com dependencias.
   - Estrategia de implementacao (test-first, storybook-first quando aplicavel).
   - Estimativa de complexidade por task.
   - Politica de fluxo declarada (contract-first sequential, contract-first parallel with mock, expand-contract coordinated).
8. Gravar plano em `{slug}-brain/sdd/deliveries/{delivery-id}/impl-plan.md` (trunk) ou `{slug}-brain/sdd/branches/{slug}/deliveries/{delivery-id}/impl-plan.md` (branch).
9. **Back-link reverso automatico** (conforme `_core/ANCHOR_RESOLUTION_PROTOCOL.md` Secao 13): apos `sdd-planner` gravar o plano com novos `sources[]`/`manual_edges[]`, invocar `/brain-map reverse-link-only` para back-fillar `consumers[]` na spec e ADRs referenciados. Operacao idempotente, sem human-gate.
10. **Atualizar progresso da track ativa em `metadata.yaml#tracks` (v0.12.0+):**
    - `tracks[<active>].sdd_progress.deliveries_planned += 1` (incrementar pelo numero de planos gerados nesta execucao).
    - `tracks[<active>].current_phase: sdd` (se nao estava).
    - `tracks[<active>].last_activity_at = <agora>`.
    - Se `tracks` ausente em metadata legado: auto-migrar conforme regra 7 do `schemas/project/metadata-schema.md` antes de escrever. **Nao escrever** em campos globais removidos em v0.12.0.
11. Acionar `/brain-map` (rebuild) para atualizar o mapa.
