---
description: "Decompoem fatia em tasks de implementacao. Gera tasks individuais com ancoras para specs, schemas, e artefatos do Brain."
argument-hint: "[nome ou id da fatia, ou 'next' para proxima task pendente]"
non_user_invocable: false
protocol_skill_role: public_invocable
allowed-tools: [Read, Write, Edit, Glob, Grep, Bash]
---

# /task — Decomposicao em Tasks

## Contexto

O usuario quer decompor uma fatia em tasks de implementacao ou visualizar/avancar tasks existentes.

## Instrucoes

1. Resolver o contexto do projeto lendo `metadata.yaml`.
2. **Active track resolution:** ler `metadata.yaml#active_track` para resolver paths.
3. Interpretar o argumento:
   - **Nome/id da fatia:** Decompor esta fatia em tasks.
   - **`next`:** Mostrar a proxima task pendente para implementacao.
   - **Sem argumento:** Listar tasks pendentes de todas as fatias.
4. **Spec-review blocking gate (apenas em modo decomposicao):** verificar se existe relatorio de spec-review para a fatia em `reviews/spec-review/{spec_id}.md` (trunk) ou `reviews/branches/{slug}/spec-review/{spec_id}.md` (branch).
   - Se nao existe: **BLOQUEAR** e instruir `/spec-review {spec_id}` (v1.76.0+). Ate a v1.75.0 este gate dizia "recomendado, nao obrigatorio" aqui enquanto o `impl-executor` §0.1 ja **bloqueava** com `spec_review_missing` severidade `critical` — duas metades do mesmo pipeline com contratos opostos, e a mais permissiva era a que o operador lia primeiro. O review mais barato do ciclo era opcional exatamente na fase em que corrigir ainda custa pouco. **Valvula:** override registrado (`OVERRIDE: {justificativa}`, TTL 14 dias, mesma gramatica dos gates) — quem pula, pula por escrito.
   - Se existe e tem `critical` sem override: bloquear decomposicao e listar achados.
   - Se existe e passou: prosseguir.
5. **Anchor status gate (apenas em modo decomposicao):** consultar `{slug}-brain/_graph/edges.yaml` para validar `status` de cada `anchor_refs[].path` da spec. Se snapshot ausente ou defasado, invocar `/brain-map check` antes (rebuild se diff). Se algum `anchor_ref` tem `status: broken`: bloquear decomposicao — task nao pode herdar ancora quebrada conforme `_core/ANCHOR_RESOLUTION_PROTOCOL.md` Secao 4.
6. Se decompondo:
   - Acionar `sdd-planner` em modo task-decomposition.
   - Cada task inclui: descricao, ancoras (spec, schema, artefatos do Brain), dependencias, DoD.
   - Ancoras usam typed anchor_refs: domain, behavior, event, data, nfr, contract, adr, privacy, threat.
   - Gravar tasks em `{slug}-brain/sdd/deliveries/{delivery-id}/tasks/` (trunk) ou `{slug}-brain/sdd/branches/{slug}/deliveries/{delivery-id}/tasks/` (branch).
   - **Back-link reverso automatico** (conforme `_core/ANCHOR_RESOLUTION_PROTOCOL.md` Secao 13): apos gerar todas as tasks, invocar `/brain-map reverse-link-only` uma vez para back-fillar `consumers[]` nos artefatos-alvo (spec, plano, lentes, ADRs, contratos). Idempotente.
7. Se listando/avancando:
   - Ler tasks existentes e mostrar status.
8. **Atualizar progresso da track ativa em `metadata.yaml#tracks` (apenas em modo decomposicao — v0.12.0+):**
   - `tracks[<active>].current_phase: sdd` (se nao estava).
   - `tracks[<active>].last_activity_at = <agora>`.
   - Se `tracks` ausente em metadata legado: auto-migrar conforme regra 7 do `schemas/project/metadata-schema.md` antes de escrever. **Nao escrever** em campos globais removidos em v0.12.0.
