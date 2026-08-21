---
description: "Gera plano de implementacao para fatia. Aciona sdd-planner para produzir sequencia de tasks, dependencias, e estrategia de implementacao."
argument-hint: "[nome ou id da fatia]"
non_user_invocable: false
protocol_skill_role: public_invocable
allowed-tools: [Read, Write, Edit, Glob, Grep, Bash]
---

# /plan — Plano de Implementacao

## A fatia IRMA — leitura obrigatoria antes de planejar (v1.116.0+)

Canon: `schemas/sdd/delivery-cut-schema.md` (secao "A Direcao Lateral").

**Todas as checagens do plugin olham para tras e para cima.** A spec contra a modelagem, a task contra a spec, o codigo contra a task. **A fatia irma esta para o LADO**, e e la que mora o artefato executavel que esta fatia vai precisar consumir.

Antes de planejar, ler das entregas IRMAS (mesma `delivery`, e as ja entregues do mesmo subsistema):

1. **`binds_siblings[]`** — as obrigacoes que as irmas impoem a esta fatia. *O projeto medido inventou este campo por conta propria, e nada o lia.*
2. **`contract_impact[]` com `frozen_by`** — os contratos ja **congelados**. A pergunta e *"cabe no que ja foi materializado?"*, e a resposta negativa e **informacao de planejamento, nao defeito**: `frozen_contract_insufficient` (`critical`) medido **dois ciclos seguidos**, com specs integras em toda checagem e **materialmente impossiveis**.
3. **`external_resources[]`** — quem mais escreve nos recursos que esta fatia toca, e quem pode destrui-los. Medido: **dois adapters que nao se conhecem** no mesmo schema, um deles com `DROP SCHEMA ... CASCADE`. **Nenhum dos dois estava errado sozinho.**
4. **`dependencies.decisions[]`** — os ADRs que esta fatia PRESSUPOE. Um ADR `refuted` por outra task **bloqueia**: a dependencia real nao e de sequencia nem de territorio, e de **premissa**.

**Com `slices > 1`, `junction_verification[]` e obrigatorio.** *A junta nao e a assinatura entre duas fatias: e o **artefato** que a travessia produz* — verificar as duas pontas separadamente e verificar dois lados de uma ponte sem nunca atravessa-la.

## Contexto

O usuario quer gerar o plano de implementacao de uma fatia do pipeline SDD.

## O `/plan` NAO decompoe em tasks, e a escrita e incremental (v1.104.0+)

**Medido: plano + ADRs + tasks numa unica invocacao produziu 64 mil tokens de saida e ZERO artefatos em disco.** Nao foi uma perda parcial — foi **total**: o orcamento de saida se esgotou antes da primeira gravacao, e o trabalho inteiro se perdeu. E o tamanho nao e excepcional: planos reais medem **136 kB** e **96 kB**.

**A fronteira, declarada:** o `/plan` produz o **plano** (fatias, ADRs locais, ordem, riscos). A decomposicao em tasks e do `/task`, e essa separacao **nao e organizacional — e de orcamento**.

**E a escrita e incremental, secao a secao, ao disco.** Um plano escrito inteiro em memoria e depois gravado tem o mesmo modo de falha: qualquer interrupcao antes da gravacao final custa **tudo**. Escrevendo por secao, a interrupcao custa **a secao corrente**, e o que ja esta em disco continua util — inclusive para retomar.

> *Um artefato que so existe quando o ultimo byte e escrito e um artefato que nao existe durante todo o tempo em que ele esta sendo feito.*

## Cobertura da fatia pelas tasks — o denominador mecanico (v1.139.0+)

**Antes de planejar, contar o que a fatia declara.** Este e o denominador mais barato do plugin inteiro, e ninguem o usava.

A `slice-spec` enumera, com **ids fechados**: `scenario_id`, `invariant_id`, `slo_id`, `criterion_id` e os ids de `definition_of_done[]`. E o `task-schema` ja tem `spec_anchors[]` — as cinco familias que declaram **o que cada task cobre** — que o `brain-map` materializa como arestas `covers`/`tested_by`, consultaveis por `/brain-query tested-by`.

> **O denominador ja existia no disco, em ids, e o grafo ja carregava as arestas.** Faltava a conta. E `enumeration_method` aqui e **`deterministic`**: os ids sao fechados, o comando e re-executavel, e o total **nao depende de julgamento**.

O `/plan` passa a declarar, antes de decompor:

```yaml
slice_coverage:
  universe_source: "specs/{slice-id}.md#scenarios+invariants+slos+acceptance_criteria+definition_of_done"
  universe_size: {N}              # ids declarados pela spec
  covered_by_tasks: {M}           # ids com aresta `tested_by`
  uncovered: [string]             # os K restantes, NOMEADOS
```

**Medido, e e o que torna isto urgente:** em tres grafos reais de **7.099 / 3.952 / 4.138 arestas**, havia **zero** arestas `#ac-*` e `#dod-*`. As duas familias mais novas de `spec_anchors` existiam no schema e **nunca foram emitidas** — *a aresta nao nascia `valid` nem `broken`: ela **sumia**, que e a unica das possibilidades que nenhum detector alcanca.*

- **`slice_coverage_incomplete`** (`medium`, **nao bloqueante**): ha id da spec sem task que o cubra, e **sem razao registrada**. Nao bloqueia porque o item pode ser legitimamente coberto por outra fatia ou dispensado — o que nao pode e o silencio. `uncovered` **nomeia** os ids, nunca so conta.
- **`slice_coverage_unmeasured`** (`low`): o plano fechou sem declarar `slice_coverage`. E o estado anterior, agora nomeado.

**Isto NAO e uma pipeline de destilacao por fatia.** E uma **medicao com denominador que ja existe** — uma conta, no fecho de um passo que ja roda. *Uma fatia bem recortada e pequena por definicao, e empilhar quatro estagios sobre os cinco gates que o ciclo por fatia ja tem seria cerimonia.*

## A fronteira de arquitetura — o passo que a v1.125.0 prometeu (v1.151.0+)

Canon: `_core/CODE_AS_SUBSTRATE_PROTOCOL.md` §"o plano que e prosa contra a fronteira que e mecanica" + `schemas/sdd/impl-plan-schema.md` §2.

**O plano e prosa; a fronteira e mecanica.** Quando os dois discordam, quem esta errado e sempre o plano — e dizer isso na hora de escreve-lo custa uma leitura de arquivo. Descobri-lo na primeira compilacao custa o plano inteiro, ja revisado.

> **A v1.125.0 escreveu a doutrina e nao construiu o passo.** Ela declarou `scope_verified_against` + `scope_conflict` no `impl-plan-schema` e prometeu, textualmente, *"um passo no `/plan`"*. Medido na v1.151.0: **zero ocorrencias** aqui e em `agents/sdd/sdd-planner.md`; os dois campos estavam **indentados fora do item de lista** (chaves do mapa, nunca da fatia interna); e o comentario descrevia um campo `scope` que **nao existia**. O conflito, dizia ela, viraria finding no `spec-review` — que **nao le `impl-plan`** e roda **antes** do `/plan`. *Quatro pecas escritas, nenhuma ligada a outra.*

**O que o passo faz**, para cada fatia interna do plano:

1. **Declarar `writes_to[]`** — os caminhos que a fatia interna vai escrever (glob permitido), com `kind`. `[]` e declaracao valida (analise, documentacao); **ausente nao e**.
2. **Resolver o arquivo de regra de fronteira do projeto**, se houver: a configuracao do linter de arquitetura (dependency-cruiser, import-linter, ArchUnit, `eslint-plugin-boundaries`, o `module` de um `go.work`, o que o projeto usar), tipicamente nomeada nos ADRs do Stack Gate ou em `core/devops/`. Gravar o caminho consultado em `scope_verified_against`.
3. **Confrontar** cada `writes_to[].path` com as regras. Divergencia vai para `scope_conflict`, **nomeando a regra violada e o caminho** — nunca "ha conflito".
4. **Nao resolver o conflito aqui.** O `/plan` registra; quem decide e o operador, e quem recusa avancar e o `/task`.

**Quando o projeto nao declara arquivo de fronteira**, `scope_verified_against: null` e `scope_conflict: null` — e isso e uma afirmacao de ausencia, nao um silencio. *Uma verificacao que nao rodou e uma verificacao que passou tem de ser distinguiveis* (`_core/ABSENCE_CLAIM_PROTOCOL.md`).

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
5.2. **Fronteira de arquitetura (v1.151.0+):** resolver o arquivo de regra de fronteira do projeto (ADRs do Stack Gate, `core/devops/`, config do linter de arquitetura no App). Ele e o insumo do passo 7.1 abaixo. Se o projeto nao declara nenhum, registrar isso — `scope_verified_against: null` e a afirmacao de que **nao ha regra a consultar**, distinta do campo ausente, que e a afirmacao de que **ninguem olhou**.
6. Acionar `sdd-planner` com a spec da fatia.
7. O agente produz:
   - Sequencia de tasks com dependencias.
   - Estrategia de implementacao (test-first, storybook-first quando aplicavel).
   - Estimativa de complexidade por task.
   - Politica de fluxo declarada (contract-first sequential, contract-first parallel with mock, expand-contract coordinated).
7.1. **Confronto de fronteira, por fatia interna (v1.151.0+):** para cada `internal_slices[]`, o agente declara `writes_to[]` e cruza cada caminho com as regras do arquivo resolvido em 5.2, gravando `scope_verified_against` e `scope_conflict`. **O `/plan` nao bloqueia por conflito** — ele registra com o caminho e a regra nomeados. O bloqueio e do `/task`, que e quem consome o plano; registrar aqui e recusar la mantem o custo no lugar certo: barato de escrever, caro de ignorar.
8. Gravar plano em `{slug}-brain/sdd/deliveries/{delivery-id}/impl-plan.md` (trunk) ou `{slug}-brain/sdd/branches/{slug}/deliveries/{delivery-id}/impl-plan.md` (branch).
9. **Back-link reverso automatico** (conforme `_core/ANCHOR_RESOLUTION_PROTOCOL.md` Secao 13): apos `sdd-planner` gravar o plano com novos `sources[]`/`manual_edges[]`, invocar `/brain-map reverse-link-only` para back-fillar `consumers[]` na spec e ADRs referenciados. Operacao idempotente, sem human-gate.
10. **Atualizar progresso da track ativa em `metadata.yaml#tracks` (v0.12.0+):**
    - **`sdd_progress.deliveries_planned` NAO e incrementado a mao (corrigido em v1.139.0).** Ele e **DERIVADO** pelo `brain-map` (conta nodes `sdd:impl-plan-*` da track ativa) desde a v1.34.0 — e esta skill continuou mandando `+= 1` por cinco anos de versoes, **contradizendo o agente que ela mesma aciona**: o `agents/sdd/sdd-planner.md` diz, textualmente, *"NAO fazer `+= 1` aqui"*. O `/implement` foi corrigido na v1.34.0; o `/plan` nao. *Duas instrucoes opostas sobre o mesmo campo, uma na skill e outra no agente que ela invoca, e o tipo de drift que o `_core/DERIVED_COUNTER_INVARIANT.md` existe para impedir — e que passou despercebido justamente porque o contador estava certo no fim: o `rebuild` seguinte sobrescrevia o incremento.*
    - `tracks[<active>].current_phase: sdd` (se nao estava).
    - `tracks[<active>].last_activity_at = <agora>`.
    - Se `tracks` ausente em metadata legado: auto-migrar conforme regra 7 do `schemas/project/metadata-schema.md` antes de escrever. **Nao escrever** em campos globais removidos em v0.12.0.
11. Acionar `/brain-map` (rebuild) para atualizar o mapa.
