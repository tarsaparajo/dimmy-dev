# Schema: Saida Generica de Lente

**Tipo:** Schema de saida estruturada (base para todos os 31 schemas per-lens)
**Consumidores:** Todos os agentes de lente (wave-0 a wave-8)
**Fase:** Modeling
**Catalogo canonico de EdgeType:** `schemas/_graph/edge-schema.md` (Secao "Catalogo de Tipos") — fonte unica para todos os valores aceitos em `manual_edges[].type`. Inventar tipo fora do catalogo e rejeitado pelo brain-map (`unknown_edge_type`).

---

## Estrutura Base (comum a todas as lentes)

```yaml
---
id: "lens-{NN}-{nome}"
lens_number: integer              # 1 a 31
lens_name: string                 # nome da lente em ingles
wave: integer                     # 0 a 8
phase: 1 | 2                     # fase 1 (agnostica) ou fase 2 (pos-Stack Gate)
schema_version: "1.0"
project_slug: "{project-slug}"
bounded_contexts_touched: string[]  # BCs tocados por esta modelagem
last_updated: "{ISO-8601}"

# Fragmentacao coesa (P17 + P19) — declaracao de status do substrato
substrate_status: full | cohesive_index | cohesive_fragment
# - full: substrato monolitico em arquivo unico (lente cabe em <20k tokens, sem particao P18)
# - cohesive_index: arquivo-indice de conjunto coeso (declara split_axis + parts[])
# - cohesive_fragment: parte de conjunto coeso (declara parent + must_read_together_with[])

# Quando substrate_status: cohesive_index
split_axis: clients | applications | phases | parts | null
parts:                            # null quando substrate_status != cohesive_index
  - discriminator: string         # ex.: backend, frontend, web, mobile, phase-1, phase-2
    path: string                  # path relativo ao root do Brain
total_parts: integer              # null quando substrate_status != cohesive_index

# Quando substrate_status: cohesive_fragment
parent: string                    # null quando substrate_status != cohesive_fragment
discriminator: string             # null quando substrate_status != cohesive_fragment
must_read_together_with:          # null quando substrate_status != cohesive_fragment
  - string                        # paths das partes irmas (NAO inclui o parent)
reading_contract: fragment_of_cohesive_set  # literal fixo quando cohesive_fragment
cohesive_set_id: string           # opcional, computado pelo brain-map

sources:                          # alimenta edges do tipo derived_from no grafo
  - path: string                  # path relativo ao Brain root (formato ancora)
    type: briefing | lens | gate_adr | constraint | dag
    description: string           # o que foi extraido desta fonte

consumers:                        # back-filled pelo brain-map — nao preencher manualmente
  - path: string                  # path relativo ao Brain root
    type: lens | gate | sdd | spec
    description: string           # como este artefato alimenta o consumidor

manual_edges: []                  # edges declaradas explicitamente fora de sources/cross_references
# Cada manual_edge:
#   - to: string                  # path relativo ao Brain root (com #section opcional)
#     type: <EdgeType do catalogo canonico — schemas/_graph/edge-schema.md, Secao "Catalogo de Tipos">
#     rationale: string
#     target_section: string | null

# Evidence (P16 — graph-first universal, v1.2.0+)
# Materializa o run_id do snapshot do grafo consultado durante a producao desta lente.
# Permite ao revisor auditar leitura parcial (P19) e detectar producao sobre snapshot stale.
evidence:
  graph_snapshot:
    run_id: string                # run_id de _graph/index.yaml consultado (ULID|UUID)
    consulted_at: string          # ISO-8601 do momento da consulta
    stale_at_read: boolean        # true se /brain-map check reportou diff e usuario optou prosseguir
---
```

> **Nota sobre o grafo.** Esta lente alimenta o `_graph/edges.yaml` (catalogo canonico em `schemas/_graph/edge-schema.md`) via:
> - `sources[]` → edges tipo **`source`** (e seu reverso natural **`consumer`** back-fillado no artefato-alvo). Briefing, ondas anteriores, gates, DAG sao casos comuns.
> - `cross_references.feeds_into[]` → edges tipo **`source`** do alvo apontando para esta lente (alvo recebe back-fill em `consumers`). Equivalente semantico de "esta lente alimenta o alvo".
> - `cross_references.depends_on[]` → edges tipo **`depends_on`** (semantico, 1-via, sem reverso).
> - `cross_references.tensions_with[]` → edges tipo **`depends_on`** com `metadata.notes` registrando a tensao e a resolucao (campos `relationship_kind`/`tension_resolution` nao fazem parte do schema de edge — usar `metadata.notes`).
> - `manual_edges[]` → relacoes nao derivaveis das anteriores (`invalidates`, `supersedes`, `derived_from`, `covers`, `tested_by`, `domain_ref`, `behavior_ref`, etc.). Tipos validos seguem o catalogo canonico (`schemas/_graph/edge-schema.md` — Catalogo de Tipos). Tipo fora do catalogo e rejeitado pelo brain-map (`unknown_edge_type`).
> - `consumers[]` e back-filled pelo `brain-map` — nunca preencher manualmente.

## Corpo da Modelagem

### 1. Resumo Executivo

```yaml
executive_summary:
  pertinence_assessment: string   # por que esta lente e pertinente ao projeto
  activated_axes: string[]        # eixos de decisao ativados (subset dos eixos da lente)
  skipped_axes: string[]          # eixos nao pertinentes ao projeto + justificativa
  key_decisions: string[]         # decisoes principais tomadas nesta lente
```

### 2. Eixos de Decisao (dinamico por lente)

```yaml
decision_axes:
  - axis_id: string               # identificador do eixo
    axis_name: string             # nome do eixo (conforme _core/DECISION_AXES_BY_LENS.md — v1.13.0+ sincronizado com _core/MODELING_PORTAL/core/lens-NN-{slug}/axis-cross.md; legado MODELING_FRAMEWORK.md deprecated em v1.13.0)
    pertinent: boolean            # se e pertinente ao projeto
    pertinence_rationale: string | null  # por que sim ou por que nao
    chosen_option: string | null  # opcao escolhida (quando pertinente)
    options_considered:
      - option: string            # nome da opcao
        description: string       # descricao breve
        trade_offs: string        # trade-offs
        rejected_reason: string | null  # por que foi rejeitada (se foi)
    rationale: string | null      # racional da escolha
    dependencies: string[]        # dependencias com outros eixos/lentes
    constraints_applied: string[] # restricoes que influenciaram
```

### 3. Modelagem Detalhada (livre por lente)

```yaml
detailed_modeling:
  # Secao livre — cada schema per-lens define os campos especificos
  # O conteudo aqui e o nucleo da modelagem: entidades, comportamentos,
  # componentes, fluxos, decisoes, etc. conforme a lente
  sections: []
```

### 4. Referencia Cruzada com Outras Lentes

```yaml
cross_references:
  feeds_into:
    - lens: string                # lens-NN-nome
      what: string                # o que esta lente fornece para aquela
  depends_on:
    - lens: string                # lens-NN-nome
      what: string                # o que esta lente precisa daquela
  tensions_with:
    - lens: string                # lens-NN-nome
      tension: string             # descricao da tensao
      resolution: string          # como resolver
```

### 5. Lacunas Detectadas

```yaml
detected_gaps:
  - gap_id: string                # identificador
    target_wave: integer          # onda competente para resolver
    target_lens: string           # lente competente
    description: string           # o que falta
    severity: blocking | important | minor
    recommendation: string        # recomendacao de resolucao
```

### 6. Fluxo de Dados (atributo transversal)

```yaml
data_flow_at_this_level:
  description: string             # como fluxo de dados e tratado nesta lente
  granularity: systemic | infrastructure | application | component | event | configuration | analytical | cross_surface | privacy | code_propagation
  flows:
    - flow_name: string           # nome do fluxo
      source: string              # origem
      destination: string         # destino
      data_description: string    # o que trafega
      notes: string | null        # observacoes
```

### 7. Fase 2 Delta (apenas quando phase: 2)

> **Mudanca canonica em v1.2.0 (P17 + P19):** Fase 2 vive em arquivo separado, NAO em secao do mesmo arquivo de Fase 1. A lente vira conjunto coeso por eixo `phases` (ou fragmentacao recursiva quando ja particionada por P18). O conteudo abaixo e o **corpo do arquivo `phase-2.md`**, que tem `phase: 2` no proprio frontmatter, `discriminator: phase-2`, `parent` apontando para o indice da lente, e `must_read_together_with: [phase-1.md]`. Anti-padrao: gravar `phase_2_delta` como secao do arquivo de Fase 1.

```yaml
phase_2_delta:                    # corpo do arquivo phase-2.md (NAO secao do arquivo de Fase 1)
  stack_decisions_applied:
    - decision: string            # decisao do Stack Gate aplicada
      adr_ref: string             # referencia ao ADR
      impact: string              # como impacta esta lente
  concrete_choices:
    - aspect: string              # aspecto que ganhou escolha concreta
      agnostic_version: string    # como era na fase 1
      concrete_version: string    # como ficou com stack
      rationale: string           # por que esta escolha
  migration_from_phase_1: string | null  # notas sobre transicao fase 1 -> fase 2
```

---

## Regras de Validacao

1. Todo campo `sources[]` deve referenciar artefatos existentes no Brain. Referencia a artefato inexistente e condicao de bloqueio.
2. Todo campo `consumers[]` deve ser atualizado quando novos artefatos consumirem esta lente.
3. O `executive_summary.pertinence_assessment` nunca pode estar vazio.
4. Eixos de decisao marcados como `pertinent: true` devem ter `chosen_option` e `rationale` preenchidos.
5. Lacunas com `severity: blocking` impedem o avanco para a proxima onda.
6. Na fase 2, `phase_2_delta` e obrigatorio e deve referenciar ao menos um ADR do Stack Gate.
7. O `data_flow_at_this_level` respeita o nivel de granularidade da lente — nao duplica o de outra lente.
8. Hash de integridade conceitual: todas as referencias em `sources[]` e `consumers[]` devem apontar para artefatos com IDs estaveis.
9. **DAG obrigatorio em `sources[]` para ondas 1-8 e Phase 2 (v0.8.2+).** Quando `wave >= 1` (e portanto a onda passou por DAG), o `sources[]` da lente DEVE conter uma entrada com `type: dag` apontando para `modeling/wave-{N}/_dag.md` (ou para o caminho equivalente da pista paralela quando `active_track.type=branch`). Lente sem essa entrada e bloqueada pelo wave-reviewer (categoria `dag_drift`, severidade `critical`). Excecao: Onda 0 (Enquadramento) nao passa por DAG e fica isenta. Cada `chosen_option` em `decision_axes[]` deve ser rastreavel a uma `option_label` registrada no `_dag.md` daquela onda — descasamento e reportado pelo wave-reviewer como `dag_drift`. Em Phase 2, a entrada DAG aponta para o `_dag.md` da onda de Fase 1 da mesma lente (heranca, Princípio 12).
10. **Fragmentacao coesa (P17 + P19, v1.2.0+).** Quando `substrate_status: cohesive_index`, os campos `split_axis`, `parts[]` e `total_parts` sao obrigatorios; `parent`, `discriminator`, `must_read_together_with[]` ficam null. Quando `substrate_status: cohesive_fragment`, os campos `parent`, `split_axis`, `discriminator`, `must_read_together_with[]` e `reading_contract` sao obrigatorios; `parts[]` e `total_parts` ficam null. Quando `substrate_status: full`, todos os campos de fragmentacao ficam null. Toda parte (cohesive_fragment) abre com banner visivel P19 antes de qualquer outro conteudo — formato canonico em `_core/COHESIVE_FRAGMENTATION_PROTOCOL.md`.
11. **Phase 2 em arquivo separado (P17 + P19, v1.2.0+).** Quando uma lente recebe Fase 2, ela vira conjunto coeso por eixo `phases`. O arquivo `lens-NN-{nome}.md` torna-se `cohesive_index`; o conteudo de Fase 1 migra para `lens-NN-{nome}/phases/phase-1.md`; o delta de Fase 2 vai para `lens-NN-{nome}/phases/phase-2.md`. Nunca gravar `phase_2_delta` como secao do mesmo arquivo de Fase 1 — capacidades que produzem este formato sao bloqueadas como bug operacional.
12. **Limite de tamanho operacional (P17, v1.2.0+).** Nenhuma parte de modelagem (arquivo individual, seja `cohesive_fragment` ou `full`) ultrapassa 20k tokens. Quando aproxima do limite, a parte e fragmentada por eixo canonico declarado no schema correspondente. Substrato monolitico que estoura limite e bug — bloqueia revisores via finding `partial_substrate_read`.
13. **Evidence graph_snapshot obrigatorio (P16, v1.2.0+).** Toda lente gravada DEVE declarar `evidence.graph_snapshot.run_id` apontando para o `run_id` de `_graph/index.yaml` consultado pela skill produtora antes do write. `consulted_at` deve refletir o momento da consulta (anterior a `last_updated`). `stale_at_read: true` quando o usuario optou prosseguir apos `/brain-map check` reportar diff. Lente sem `evidence.graph_snapshot.run_id` e bloqueada pelo wave-reviewer (categoria `graph_evidence_missing`, severidade `critical`); lente com `stale_at_read: true` recebe finding `produced_against_stale_snapshot` (severidade `high`, nao bloqueante — auditavel).
