# Schema: Branch Gate Mode

**Tipo:** Schema de saida estruturada
**Consumidores:** architecture-gate agent (modo branch), stack-gate agent (modo branch), decision-axes-gate agent (modo branch), evolving-router (criacao de branch), spec-reviewer (validacao de canonical_divergences), wave-reviewer (deteccao de drift)
**Fase:** Modeling (gates em modo branch — qualquer onda)
**Fonte canonica:** _core/PLUGIN_BRIEFING.md (P13 — Gates em branches operam em modo extend ou reopen) + templates/brain/branch-gate-mode.md
**Catalogo canonico de EdgeType:** `schemas/_graph/edge-schema.md` (Secao "Catalogo de Tipos")

> **Convencao canonica de paths de branch (v1.7.0+):** todos os paths `branches/{slug}/`, `branches/{branch-slug}/` ou `branches/{branch_slug}/` referenciados neste schema devem ser interpretados como `branches/{NNN}-{slug}/` no filesystem real (NNN = indice cronologico zero-padded). O `branch_slug` canonico (sem prefixo) e a identidade. Path resolution via `metadata.yaml#tracks.branches[{slug}].index` ou glob `branches/*-{slug}/`. Ver `_core/BRANCH_FOLDER_NAMING.md`.

---

## Proposito

Toda branch que toca um gate (Architecture Gate, Stack Gate ou Decision Axes Gate de uma onda) materializa um arquivo `_mode.md` em `gates/branches/{slug}/{architecture|stack}/_mode.md` (ou `modeling/branches/{slug}/wave-{N}/_dag-mode.md` para DAG) declarando explicitamente seu **modo de operacao** sobre o gate canonico do trunk. Este schema padroniza o frontmatter e secoes obrigatorias desse arquivo, e e a fonte canonica consumida pelos revisores para auditar `canonical_divergences` declaradas em `branch-manifest.md`.

Branch sem `_mode.md` quando toca gate = bug operacional. `evolving-router` materializa o arquivo no momento de criacao da branch (modo derivado de `branch-manifest.md#intent.purpose` + interacao explicita com operador).

---

## Estrutura de Frontmatter (obrigatoria)

```yaml
---
id: string                            # "gate-{architecture|stack|dag-wave-N}-mode-{branch-slug}"
gate: architecture | stack | dag      # gate ao qual este modo se refere
wave: integer | null                  # obrigatorio quando gate=dag (numero da onda 0..8 ou "phase-2")
mode: extend | reopen | premise_ceased  # modo de operacao da branch sobre o gate canonico
                                      # v1.123.0+ — `premise_ceased` e o TERCEIRO modo, e ele
                                      # existia so como buraco entre os outros dois.
                                      #
                                      # Medido: uma decisao de stack escolheu dois fornecedores
                                      # PARA CUMPRIR UMA OBRIGACAO LEGAL de uma jurisdicao
                                      # especifica; a entidade juridica mudou de pais. A decisao
                                      # NAO estava errada — a obrigacao que a motivava deixou de
                                      # existir. `extend` e falso (a decisao SAI); `reopen` e
                                      # enganoso (implica que a escolha era ruim, e ela nao era),
                                      # e o ADR de revisao fica registrando uma refutacao que
                                      # nao houve.
                                      #
                                      # Severidade `high`, nao `critical`: e evento serio e NAO
                                      # e erro de julgamento. Exige `reason_for_revision:
                                      # premise_removed` e human-gate de UMA etapa (o `reopen`
                                      # continua exigindo duas).
                                      #
                                      # O efeito de segunda ordem e o que justifica o modo: se
                                      # TODA revisao soa como erro, revisar passa a ter custo
                                      # politico e o operador ADIA — a decisao obsoleta fica
                                      # congelada por nao haver como dizer "ela envelheceu" sem
                                      # dizer "ela estava errada".
reason_for_revision: premise_removed | premise_refuted | option_superseded | constraint_added | null
                                      # v1.123.0+ — enum FECHADO, com a consequencia de
                                      # AUDITORIA declarada em cada valor:
                                      #   premise_removed   -> registrar o evento; NAO reabrir o metodo
                                      #   premise_refuted   -> AUDITAR o metodo e o que MAIS ele produziu
                                      #   option_superseded -> comparar contra as opcoes originais
                                      #   constraint_added  -> registrar a restricao e sua fonte
                                      # Ate a v1.122.0 o campo era texto livre e os exemplos no
                                      # corpo das instrucoes eram TODOS descobertas sobre o
                                      # proprio sistema — nao havia nomenclatura para o caso em
                                      # que a decisao estava CERTA e o mundo mudou. Sem os dois
                                      # nomes, o gate que decidiu certo fica registrado
                                      # indistinguivelmente do que decidiu errado.
branch_ref: string                    # "branch-{branch-slug}"
created_at: string                    # ISO-8601
created_by: string                    # agente criador (architecture-gate | stack-gate | decision-axes-gate | evolving-router)
schema_version: "1.0"                 # versao do schema (gating de migracoes futuras)

# Active Track (canon: _core/ACTIVE_TRACK_RESOLUTION.md)
# Sempre type=branch — _mode.md so existe em pista de branch.
active_track:
  type: branch
  branch_slug: string                 # mesmo slug do branch_ref

# Frontmatter padrao do grafo (referenciar schemas/_graph/edge-schema.md)
sources:                              # manifest da branch + ADRs canonicos do trunk afetados
  - path: string                      # ex: briefing/branches/{slug}/branch-manifest.md
    type: manifest | trunk_adr | other
    description: string
consumers: []                         # back-filled pelo brain-map (ADRs da branch criados sob este modo)
manual_edges: []                      # em mode=reopen, declarar invalidates explicitos (sincronizado com adrs_invalidated[])
# Cada manual_edge:
#   - to: string
#     type: <EdgeType do catalogo canonico — ver schemas/_graph/edge-schema.md>
#     rationale: string
#     target_section: string | null

# Evidence (P16 — graph-first universal, v1.2.0+)
evidence:
  graph_snapshot:
    run_id: string                    # run_id de _graph/index.yaml consultado pelo agente
    consulted_at: string              # ISO-8601
    stale_at_read: boolean            # true se /brain-map check reportou diff e operador optou prosseguir
---
```

---

## Corpo (secoes obrigatorias)

### 1. `## Modo`

Texto livre declarando o modo (`extend` ou `reopen`).

### 2. `## Razao (declaracao da branch)`

Texto livre ancorado no `briefing/branches/{slug}/branch-briefing.md` e em `branch-manifest.md#intent`.

### 3. `## Branch Intent`

```yaml
purpose: extend | adjust | replace | correct_propagated   # do branch-manifest.md#intent.purpose
scope_statement: string                                   # cope declarado da branch
out_of_scope: string[]                                    # nao-objetivos
```

Este bloco e copia exata do `branch-manifest.md#intent` no momento da criacao do `_mode.md` — divergencia entre os dois e detectada como `branch_intent_drift` pelo spec-reviewer.

### 4. `## Slots tocados`

```yaml
slots_touched:
  - slot: string                      # nome da camada/categoria do gate (ex: "Estilo Macro" para Architecture)
    type: new_slot | existing_slot    # new_slot exigido para mode=extend
    rationale: string                 # por que esta branch toca este slot
```

**Regra dura para `mode=extend`:** todo slot tocado deve ter `type: new_slot`. Branch que tenta `extend` sobre slot existente do trunk e bug — deveria ter sido `mode=reopen`. Validado pelo agente do gate antes de gravar.

**Regra dura para `mode=reopen`:** ao menos um slot deve ter `type: existing_slot` referenciando ADR canonico do trunk em `adrs_invalidated[]`.

### 5. `## ADRs invalidados` (apenas `mode=reopen`)

```yaml
adrs_invalidated:
  - trunk_adr_ref: string             # path canonico no trunk: gates/{architecture|stack}/adr-NNN-*.md
    branch_revision_adr_ref: string   # ADR de revisao criado na branch: gates/branches/{slug}/{gate}/adr-NNN-revision-*.md
    reason: string                    # razao da invalidacao
```

Em `mode=extend` este campo e omitido (ou lista vazia).

### 6. `## Justificativa do usuario` (apenas `mode=reopen`)

Texto livre + bloco YAML estruturado:

```yaml
human_gate:
  etapa_1_at: string                  # ISO-8601 — primeira confirmacao
  etapa_1_alternatives_considered: string[]   # alternativas que o agente apresentou
  etapa_2_at: string                  # ISO-8601 — segunda confirmacao (apos cooling-off)
  etapa_2_user_confirmation: string   # texto-livre de confirmacao final do operador
```

`mode=reopen` exige human-gate em **duas etapas** com timestamps distintos. Mesma sessao = warning critico (P13).

### 7. `## Cascata de invalidacao` (apenas `mode=reopen`)

```yaml
invalidation_cascade:
  lenses_affected:
    - lens: integer                   # numero da lente (1..32)
      wave: integer                   # onda (0..8)
      reason: string                  # como este ADR invalidado afeta a lente
      remodel_status: pending | in_progress | complete
  specs_affected:
    - spec_ref: string                # path da spec impactada
      reason: string
```

`mode=extend` nao invalida nada — campo omitido.

### 8. `## Consolidacao no merge`

Preenchido apenas quando a branch faz merge para trunk:

```yaml
merge_resolution:
  merged_at: string | null            # ISO-8601 ou null se ainda nao mergeado
  consolidated_adrs:
    - adr_ref: string                 # ADR criado na branch
      consolidated_into: string       # path no trunk apos consolidacao
  trunk_adrs_superseded:              # apenas mode=reopen
    - trunk_adr_ref: string
      superseded_by: string           # branch revision ADR que substitui
      flag_added: boolean             # se a flag `superseded_by` foi adicionada ao ADR canonico
```

---

## Regras de Validacao

1. **`gate` e `wave` consistentes.** `gate=dag` exige `wave` preenchido (0..8 ou "phase-2"). `gate=architecture` ou `gate=stack` exige `wave: null`.
2. **`mode=extend` exige todos `slots_touched[].type: new_slot`.** Caso contrario, agente do gate bloqueia gravacao com finding `extend_over_existing_slot` (severidade `critical`).
3. **`mode=reopen` exige `adrs_invalidated[]` populado** + `human_gate` com duas etapas distintas (timestamps separados, confirmacao explicita do operador). Caso contrario, agente bloqueia com `reopen_without_invalidation` ou `reopen_without_two_step_human_gate` (severidade `critical`).
4. **`mode=reopen` exige sincronizacao com `branch-manifest.md#canonical_divergences`.** Cada entrada em `adrs_invalidated[]` deve ter contrapartida em `branch-manifest.md#canonical_divergences.adr_invalidations[]` (para gates) ou `canonical_divergences.dag_axis_reopened[]` (para DAG). Em quebra: bloquear com `manifest_divergence_unsynced`.
5. **`Branch Intent` copiado fielmente do manifest.** Divergencia entre `_mode.md#branch_intent` e `branch-manifest.md#intent` e bug — operacoes posteriores tratam manifest como fonte primaria, mas a divergencia gera finding informativo `_mode_intent_stale` (severidade `high`) no proximo wave-reviewer.
6. **`evidence.graph_snapshot.run_id` obrigatorio (P16, v1.2.0+).** `_mode.md` sem run_id = bloqueio do agente do gate.
7. **`schema_version` obrigatorio.** Gating de migracoes futuras — `migrate-project` decide aplicabilidade pela versao declarada.
8. **`merge_resolution.merged_at` so pode ser preenchido pelo `git-ops` em modo merge** (canonical setter). Outros agentes que tentam preencher = anti-padrao.

---

## Edges Materializados pelo brain-map

| Edge | Source | Target | Tipo | Observacao |
|------|--------|--------|------|------------|
| derived_from | `_mode.md` | `branch-manifest.md` | `derived_from` | manifest e fonte do intent |
| invalidates | `_mode.md` (mode=reopen) | cada `adrs_invalidated[].trunk_adr_ref` | `invalidates` | edge tipado para quebra de canonico |
| supersedes | cada `adrs_invalidated[].branch_revision_adr_ref` | `adrs_invalidated[].trunk_adr_ref` | `supersedes` | revisao supera canonico |
| affects | `_mode.md` (mode=reopen) | cada `lenses_affected[].lens` | `affects` | cascata de invalidacao |

---

## Localizacao Canonica

| Gate | Path do `_mode.md` |
|------|--------------------|
| Architecture | `{brain}/gates/branches/{slug}/architecture/_mode.md` |
| Stack | `{brain}/gates/branches/{slug}/stack/_mode.md` |
| DAG | `{brain}/modeling/branches/{slug}/wave-{N}/_dag-mode.md` |

Path resolvido pelo agente do gate no momento de criacao. Branches que NAO tocam gate algum nao tem `_mode.md`.

---

## Referencia Cruzada

| Consumidor | Uso |
|------------|-----|
| architecture-gate (modo branch) | Cria/le `_mode.md` de architecture quando branch toca o gate |
| stack-gate (modo branch) | Cria/le `_mode.md` de stack |
| decision-axes-gate (modo branch) | Cria/le `_dag-mode.md` por onda quando branch reabre eixos |
| evolving-router | Materializa `_mode.md` na criacao de branch que ja sabe que tocara gate |
| spec-reviewer | Le `_mode.md` para validar coerencia entre `branch-manifest.md#canonical_divergences` e ADRs criados na branch |
| wave-reviewer | Le `_mode.md` para detectar `dag_drift_from_canonical` (eixo reaberto sem `_mode.md`) e `gate_drift_from_canonical` (ADR de revisao sem invalidacao declarada) |
| brain-map | Materializa edges do `_mode.md` (`invalidates`, `supersedes`, `affects`, `derived_from`) |
| migrate-project | Le `schema_version` para decidir aplicabilidade de migracao |

---

## Template de Referencia

`templates/brain/branch-gate-mode.md` — template canonico copiado pelo agente do gate ao materializar `_mode.md`. Schema definido neste arquivo e fonte normativa; template e instancia preenchivel.
