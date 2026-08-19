# Schema: core/launch-strategy/ — Launch & Evolution Map

**Tipo:** Schema canonico para artefatos materializados pelo agente `launch-strategy-writer` em `core/launch-strategy/`.
**Introduzido em:** v1.131.0
**Consumidor primario:** `launch-strategy-writer` (escritor); `/canonize`; apos canonizacao — **as 32 lentes** (entrada obrigatoria, finding `deferred_capability_without_seam`), `architecture-gate` e `stack-gate` (os `stack_implication` dos seams), `sdd-slice` (o delivery cut **herda** o incremento).
**Skill de metodologia:** `skills/launch-strategy-method/SKILL.md`.

---

## Natureza (o que distingue este artefato)

A pipeline sabia modelar o produto **inteiro** e sabia cortar **fatias de entrega** (SDD, depois dos gates). **Entre os dois nao havia nada** — nenhum lugar onde se decide o que entra no primeiro lancamento, o que fica para depois, e sobretudo **o que o primeiro lancamento precisa construir para o depois entrar limpo**.

> **Uma capacidade adiada sem o seam que a receba nao foi adiada: foi cortada.** E ninguem descobre isso no momento do corte — descobre-se meses depois, reescrevendo.

**As quatro fronteiras:**

| Nao confundir com | Diferenca |
|---|---|
| **Roadmap** | sem data, sem estimativa. `increments[]` e **ordem com dependencia** |
| **Escopo negativo** (`_core/NEGATIVE_SCOPE_PROTOCOL.md`) | aquilo o produto decidiu **NAO ser**; isto ele decidiu fazer **depois**. Confundir faz a capacidade adiada **desaparecer do registro** |
| **Delivery cut** (SDD) | aquele recorta entrega dentro de escopo ja congelado, **depois** dos gates; este recorta escopo de lancamento, **antes** |
| **MVP** | aquele e vocabulario de aposta; este e de **sequencia com seam** |

---

## Anatomia da pasta

```
core/launch-strategy/
├── README.md                                          # launch_strategy_readme
├── _recon.md                                          # launch_strategy_recon    (estavel)
├── _launch-map.md                                     # launch_map               (ESTAVEL + versionado)
├── {capability-id}/
│   └── launch-strategy-{run-id}/
│       └── _analysis.md                               # launch_capability_analysis (imutavel)
└── _proposals-{run-id}/
    └── _proposals.md                                  # launch_proposals           (imutavel)
```

**O `_launch-map.md` e estavel, nao rodada datada** — e o unico artefato desta capacidade que o downstream cita continuamente, e *uma ancora que muda de endereco a cada revisao quebra todo mundo que a cita*. Versionado por `map_revision`; revisao substitui sob human-gate com `supersedes` e diff (primeiro o que sai).

---

## Header canonico

```yaml
---
core_artifact_id: "launch-strategy-{capability-id|map|proposals}-{run-id}-{file_kind}-{nanoid-curto}"
canonical_topic: "launch_strategy"                      # remap launch-strategy -> launch_strategy
file_kind: "launch_strategy_readme | launch_strategy_recon | launch_capability_analysis | launch_proposals | launch_map"
strategy_run_id: "2026-08-19T14-32-09Z"
universe_source: []
non_binding_upstream: true                              # os GATES congelam; este mapa cobra coerencia
immutable_run: true                                     # analises e propostas; o mapa e o _recon sao estaveis
superseded_items: []
# --- so em launch_map ---
map_revision: 1                                         # o mapa e VERSIONADO, nao datado
supersedes: null                                        # a revisao anterior, quando houver
chosen_proposal: "_proposals-{run-id}/_proposals.md#opcao-b"   # a opcao que o operador escolheu
increments: []
seams: []
deferred_capabilities: []
# --- so em launch_capability_analysis ---
capability:
  capability_id: "recurring-billing"
  title: "..."
  source_anchor: "briefing/parts/...#secao"
  deferability: deferable | foundation                  # `foundation` entra no incremento 0 sem discussao
  foundation_reason: string | null                      # obrigatorio quando `foundation`
proposed_seams: []
open_decisions: []
deferred_axes: []
# --- so em launch_proposals ---
proposals: []                                           # 2 ou MAIS — nunca uma
capabilities_enumerated: 0                              # derived:from=_recon.md#targets
capabilities_analyzed: 0                                # derived — as DUAS contagens
---
```

---

## O registro — `_recon.md`

Segue `_core/RECONNAISSANCE_PROTOCOL.md`. Catalogo de `kind` (**semente, nao gaiola**): `coupling_probe`, `data_dependency`, `seam_candidate`, `user_value_probe`, `regulatory_precondition`, `stack_implication`, `deferral_cost`, `sequence_risk`.

**Litmus da candidata:** **poderia plausivelmente ficar para depois**. *O que nao pode nao e candidato: e fundacao* — e entra no registro como `deferability: foundation` com razao, **para que a ausencia dela na lista de candidatas nao pareca esquecimento**.

**`deferral_cost` pergunta os dois lados** — o que custa adiar **e o que custa nao adiar. A pressao natural do exercicio empurra tudo para o incremento 0, e um recorte que nao adia nada nao e um recorte: e um briefing com secoes numeradas.**

---

## O mapa — `increments[]`, `seams[]`, `deferred_capabilities[]`

```yaml
increments:
  - increment_id: "LAUNCH"              # incremento 0; depois EVOLUTION-1..n
    capabilities: [string]              # termos do core/ontology/
    rationale: string
    depends_on: [string]                # increment_id — ordem com DEPENDENCIA, nunca calendario

seams:
  - seam_id: string
    kind: adapter | extension_point | schema_slot | event_contract | flag | boundary
    built_in_increment: string          # quem CONSTROI (normalmente LAUNCH)
    required_by_increment: string       # quem DEPENDE — beneficiario NOMEADO, obrigatorio
    stack_implication: string           # o que exige do Stack Gate
    cost_if_absent: string              # o que custa nao te-lo
    stack_seam_ref: string | null       # seam_id de core/stack-strategy/ quando e de MATERIA

deferred_capabilities:
  - capability: string
    increment: string
    seams: [string]                     # os seam_id que a sustentam
    no_seam_reason: string | null       # OBRIGATORIO quando `seams` e vazio
    preconditions: [string]
```

**A taxonomia do seam** (Feathers: *o ponto onde se pode alterar o comportamento sem editar naquele ponto*):

| `kind` | Custo tipico se ausente |
|---|---|
| `adapter` | trocar de provedor vira reescrita de dominio |
| `extension_point` | o comportamento novo vira `if` espalhado |
| `schema_slot` | migracao de dados com downtime sobre base populada |
| `event_contract` | reprocessar historico que nunca foi emitido |
| `flag` | deploy acoplado a release de negocio |
| `boundary` | o modulo futuro nasce dentro do modulo errado |

**`required_by_increment` e obrigatorio.** *Um seam sem beneficiario nomeado e over-engineering com vocabulario melhor* — a capacidade nao autoriza abstracao especulativa, ela **paga a conta de um adiamento especifico**.

**`cost_if_absent` e o que sustenta o seam num gate.** Sem ele, o seam e preferencia arquitetural, **e preferencia perde para prazo**.

**`no_seam_reason` impede o silencio.** Ha capacidades adiadas que genuinamente nao precisam de seam — uma tela nova sobre dados que ja existem. Mas *"nao precisa"* precisa ser **escrito**: a alternativa e indistinguivel de *"ninguem pensou nisso"*.

---

## O contrato de consumo — nao-vinculante, com dentes

O mapa **nao** escreve escopo no `metadata.yaml` nem no grafo. Quem congela continua sendo o Architecture Gate e o Stack Gate.

Canonizado, ele e entrada obrigatoria e emite:

**`deferred_capability_without_seam` (`high`)** — uma lente modela capacidade de incremento diferido **sem declarar o seam** que a sustenta.

> *E assim que o mapa governa sem quebrar o invariante:* ele nao decide o escopo, ele **cobra a coerencia de quem decide**. A lente continua livre para modelar o que quiser; o que ela nao pode e modelar o depois **como se o agora nao tivesse consequencia**.

---

## Regras de validacao

1. **Todo seam tem `required_by_increment` E `cost_if_absent`.** Sem -> `seam_unbeneficiaried` / `seam_uncosted` (`high`).
2. **Toda `deferred_capability` tem `seams` nao-vazio OU `no_seam_reason`.** Sem -> `deferral_seam_silent` (`high`).
3. **`increments[].depends_on` resolve** sem ciclo e sem referencia orfa. Violacao -> `increment_dependency_broken` (`high`).
4. **Nenhuma data no mapa.** Data encontrada -> `launch_map_dated` (`medium`) — *data em plano de fase e ficcao com aparencia de compromisso*.
5. **A sintese apresentou 2 ou mais propostas.** Uma so -> `launch_proposal_singular` (`medium`).
6. **Capacidade `foundation` tem `foundation_reason`.**
7. **Seam de materia referencia `stack_seam_ref`** em vez de duplicar. Duplicacao -> `seam_duplicated_from_stack` (`medium`).
8. **Adiado nao e recusado.** Capacidade que na verdade e escopo negativo vai para o registro do `NEGATIVE_SCOPE_PROTOCOL`, nao para `deferred_capabilities[]`. Violacao -> `deferral_conflates_refusal` (`medium`).
9. **`_launch-map.md` e estavel e versionado** (`map_revision` + `supersedes`), nunca rodada datada.
10. **As duas contagens derivadas** com `derived:from=`.
11. **Capacidades nomeadas com termos de `core/ontology/`.**
12. **P15 / P17 / P19.**

---

## Findings emitidos

| Finding | Severidade | Quando |
|---|---|---|
| `deferred_capability_without_seam` | `high` | lente modela capacidade diferida sem o seam que a sustenta |
| `seam_unbuilt_in_launch` | `high` | seam com `built_in_increment: LAUNCH` nao aparece em lente nenhuma — *o seam que ninguem construiu e o seam que nao existe* |
| `deferral_seam_silent` | `high` | capacidade adiada sem seam e sem `no_seam_reason` |
| `seam_unbeneficiaried` / `seam_uncosted` | `high` | seam sem beneficiario nomeado / sem custo de ausencia |
| `increment_dependency_broken` | `high` | `depends_on` com ciclo ou referencia orfa |
| `launch_map_dated` | `medium` | data no mapa |
| `launch_proposal_singular` | `medium` | sintese com uma unica proposta |
| `seam_duplicated_from_stack` | `medium` | seam de materia duplicado em vez de referenciado |
| `deferral_conflates_refusal` | `medium` | escopo negativo tratado como adiamento |
| `launch_map_absent_with_deferral` | `low` | briefing fala em fases e nao ha mapa (irmao de ausencia) |

---

## Contraprova obrigatoria

O estado correto sai **calado**. Seam com beneficiario e custo nao emite nada; capacidade adiada com `no_seam_reason` escrito nao emite `deferral_seam_silent`; lente que declarou o seam nao emite `deferred_capability_without_seam`.

## Referencias

- `skills/launch-strategy-method/SKILL.md`; `_core/RECONNAISSANCE_PROTOCOL.md`; `_core/NEGATIVE_SCOPE_PROTOCOL.md`; `_core/REOPENING_VOCABULARY_PROTOCOL.md`; `_core/DERIVED_COUNTER_INVARIANT.md`; `schemas/core/stack-strategy-artifact-schema.md` (os seams de materia); `_core/SDD_PIPELINE.md` (o delivery cut que herda o incremento).
