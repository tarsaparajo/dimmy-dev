# Schema: core/system-planes/planes/{plane-id}/ — System Integration Plane Artifact

**Tipo:** Schema canonico para artefatos materializados pelo agente `briefing-system-planes` em `core/system-planes/planes/{plane-id}/`.
**Introduzido em:** v1.21.0
**Consumidor primario:** `briefing-system-planes` (escritor), `lens-22-systems` + `lens-12-integrations` + `lens-13-orchestration` + `lens-17-observability` + `lens-23-platform` (leitores quando canonizado), `wave-reviewer` + `spec-reviewer`.
**Skill protocolar:** `skills/harness-integration-planes/SKILL.md` (taxonomia canonica de 14 planes).

---

## Aplicabilidade (v1.100.0+)

```yaml
applicability_status: "active | partially_applicable | not_applicable"
inapplicable_areas:               # obrigatorio quando partially_applicable
  - area: string
    reason: string
    revisit_when: string | null
```

> **Vocabulario de aplicabilidade: `_core/APPLICABILITY_VOCABULARY.md` (v1.100.0+).** Os tres estados (`active | partially_applicable | not_applicable`), o bloco `inapplicable_areas[]` e a obrigatoriedade de `revisit_when` sao definidos **uma vez**, la. Ate a v1.99.0 a doutrina vivia **replicada por copia literal** em quatro arquivos — e dois catalogos (`system-planes`, `harness`) ficaram para tras, exatamente o modo de falha que a copia produz. *Um vocabulario compartilhado replicado em N arquivos nao e um vocabulario compartilhado: e N vocabularios que hoje coincidem.*

## Header canonico (frontmatter obrigatorio)

Todo arquivo em `core/system-planes/planes/{plane-id}/*.md` declara header canonico:

```yaml
---
core_artifact_id: "system-plane-{plane-id}-{nanoid-curto}"
canonical_topic: "system_planes"          # canonical_topic v1.21.0+
plane_id: "channel | edge | durable_workflow | pre_processing | identity_tenancy | context_assembly | reasoning | action | hitl | observability | outbound | operations | persistence | cross_cutting"
plane_number: 1                            # 1 a 14
plane_name: "{Channel & Provider Abstraction | Edge & Admission | ...}"
harness_dimensions_materialized: ["Id", "P", "Pe"]  # tags da skill harness-9-dimensions
enrichment_status: "listed_only | partial_enriched | fully_enriched | canonized"
archetype_identified: "Conversational AI assistant B2C | Agentic workflow automation B2B | Agentic developer tool | null"
stack_bindings_declared: true | false      # true quando briefing menciona stack
stack_bindings_declared_in_briefing: []    # lista de tecnologias mapeadas (Kestra, LangChain, etc.)
created_at: "ISO-8601"
last_updated_at: "ISO-8601"
briefing_version_at_creation: "X.Y.Z"
briefing_version_at_last_update: "X.Y.Z"
pointed_from_briefing: false               # vira true apos /canonize core/system-planes/
pointed_from_anchors: []
silence_canonization_alert: false
canonization_alert_extended_until: null
related_lenses: ["lens-22-systems", "lens-12-integrations", "..."]  # lentes que consomem
file_kind: "plane_readme | plane_diagram | plane_components | plane_decisions | plane_failure_modes | plane_stack_bindings"
---
```

## Estrutura canonica de pasta `core/system-planes/planes/{plane-id}/`

```
core/system-planes/planes/{plane-id}/
├── README.md             # Visao geral do plane no projeto (file_kind: plane_readme)
├── _diagram.md           # Diagrama Mermaid do plane (file_kind: plane_diagram)
├── components.md         # Componentes recorrentes recomendados (file_kind: plane_components)
├── decisions.md          # Eixos de decisao escolhidos + racional (file_kind: plane_decisions)
├── failure-modes.md      # Failure modes aplicaveis (file_kind: plane_failure_modes)
└── stack-bindings.md     # Stack bindings (file_kind: plane_stack_bindings, opcional)
```

## Estrutura canonica de `README.md` por plane

```markdown
# Plane {numero} — {Nome canonico}

**Harness Dimensions materializadas:** `[{tags}]`
**Arquetipo neste projeto:** {nome do arquetipo}.
**Status de enriquecimento:** {listed_only | partial_enriched | fully_enriched | canonized}.

## Funcao no projeto

{2-4 paragrafos densos sobre como este plane se manifesta no projeto especifico.
Tecnico, denso, sem verbosidade desnecessaria.}

## Contratos de fronteira

### Input contract
{Schema do que recebe do plane anterior.}

### Output contract
{Schema do que entrega para o proximo plane.}

### Side outputs (quando aplicavel)
{Eventos para Observability, audit entries para Persistence, etc.}

## Componentes recorrentes presentes neste projeto

{Lista de componentes recomendados pelo catalogo canonico + componentes
especificos do projeto. Cada um com 1-2 linhas tecnicas.}

## Eixos de decisao escolhidos

{Para cada eixo de decisao canonico do plane:
- Opcao escolhida.
- Racional (2-3 linhas baseado em briefing + arquetipo).
- Trade-offs.
- Stack binding (se aplicavel).
- Notas para modelagem da Lente {N} correspondente.}

## Failure modes aplicaveis

{Linhas gerais sobre failure modes do catalogo aplicaveis ao projeto.
Mitigacoes em linhas gerais.}

## Anti-padroes possiveis neste plane neste projeto

{Recombinacao cirurgica do catalogo da skill `harness-integration-planes`
com contexto do projeto.}

## Stack bindings (quando aplicavel)

{Quando briefing declarou stack: mapeamento canonico para este plane.
Quando agnostico: vocabulario canonico do plane mantido.}

## Cross-references com outras lentes

- **Lente {N1}:** {ponto de cruzamento}.
- **Lente {N2}:** {ponto de cruzamento}.

> Para detalhamento na modelagem (Lente {N}): {pontos a destrinchar}.
```

## Regras de validacao

1. **Header canonico obrigatorio.**
2. **`plane_id` e `plane_number` consistentes com catalogo canonico (1-14).** Renomeacao = bug bloqueante.
3. **`harness_dimensions_materialized[]` consistente com matriz Plane x Dimension da skill.** Divergencia = finding `plane_dimension_matrix_drift` severidade `medium`.
4. **`stack_bindings_declared: true` exige `stack-bindings.md` materializado.** Senao bug.
5. **`pointed_from_briefing: true` so apos `/canonize core/system-planes/`.**
6. **`related_lenses[]` minimo conforme matriz:**
   - Plane Channel: lens-12-integrations, lens-31-surfaces.
   - Plane Edge: lens-16-risks, lens-12-integrations.
   - Plane Durable Workflow: lens-13-orchestration.
   - Plane Pre-Processing: lens-04-behavior, lens-09-variability.
   - Plane Identity & Tenancy: lens-20-governance, lens-28-privacy.
   - Plane Context Assembly: lens-21-harness, lens-03-data.
   - Plane Reasoning: lens-21-harness.
   - Plane Action: lens-12-integrations, lens-21-harness.
   - Plane HITL: lens-05-experience, lens-13-orchestration.
   - Plane Observability: lens-17-observability, lens-26-analytics.
   - Plane Outbound: lens-12-integrations, lens-31-surfaces.
   - Plane Operations: lens-30-support, lens-17-observability.
   - Plane Persistence: lens-03-data, lens-21-harness.
   - Plane Cross-Cutting: lens-22-systems, lens-23-platform.

## Edges materializados pelo grafo

Quando `briefing-system-planes` aciona `/brain-map rebuild`:

- `core_artifact` node para cada arquivo em `core/system-planes/`.
- `derived_from` edges entre `planes/{id}/{file}.md` -> `planes/{id}/README.md`.
- `sibling_of` edges entre planes que se encadeiam no fluxo nominal.
- `cohesive_sets[cs-system-planes]` se fragmentacao P19 ativa.

Quando `/canonize core/system-planes/` executa:

- `empirical_anchor` edges (forward) de briefing/parts/{file}.md#secao -> core/system-planes/planes/{plane-id}/.
- `empirical_anchor_reverse` edges.
- `references` edges das lentes consumidoras para os planes.

## Compatibilidade com schemas existentes

Este schema **especializa** `schemas/core/core-artifact-schema.md`:
- Herda todos os campos base.
- Adiciona campos especificos: `plane_id`, `plane_number`, `plane_name`, `harness_dimensions_materialized`, `enrichment_status`, `archetype_identified`, `stack_bindings_declared`, `stack_bindings_declared_in_briefing`, `file_kind`.
- Especializa `canonical_topic` para `system_planes`.
- Compativel com hook `brain_reverse_link_hook.py`.


---

## Estado de execucao por plane (v1.136.0+)

O denominador de **catalogo** desta capacidade sempre esteve certo: 14 planes, o agente se pronuncia sobre todos, e o `_planes-map.md` presta contas. **Isso nao muda.**

O que faltava era o denominador de **trabalho**. `enrichment_status` existia **por arquivo** — um status agregado, nao uma fila —, entao uma sessao interrompida no meio de um `enrich` de 14 planes nao tinha como dizer onde parou.

No `_planes-map.md`, por plane:

```yaml
planes:
  - plane_id: string
    applicability_status: active | partially_applicable | not_applicable
    inapplicable_areas: []               # obrigatorio quando `partially_applicable`
    state: pending | in_progress | delivered | waived
    delivered_by: string | null          # a invocacao que o enriqueceu
```

E no header do tema, as **tres contagens derivadas**:

```yaml
catalog_size: 14                          # derived:from=harness-integration-planes
planes_active: 0                          # derived
planes_delivered: 0                       # derived
planes_not_applicable: 0                  # derived — com razao
```

> **Isto e deliberadamente menos que o R0 do `/harness`.** La o universo e descoberto e faltava o denominador inteiro; aqui o universo e catalogo fechado e falta so o estado. *Aplicar R0 completo a um catalogo fixo seria cerimonia sobre um problema que nao existe* — e cerimonia sem problema e o jeito mais rapido de treinar o operador a ignorar o metodo.

### Findings

| Finding | Severidade | Quando |
|---|---|---|
| `catalog_domains_unaccounted` | `medium` | `catalog_size != delivered + not_applicable-com-razao + areas declaradas` (ver `_core/APPLICABILITY_VOCABULARY.md`) |
| `plane_active_undelivered` | `low` | plane `active` que segue `pending` com o briefing ja congelado |

**Contraprova:** tema com 14 no catalogo, 8 entregues e 6 `not_applicable` com razao sai **calado**.

## Referencias cruzadas

- **Schema pai:** `schemas/core/core-artifact-schema.md`.
- **Skill protocolar canonica:** `skills/harness-integration-planes/SKILL.md`.
- **Agente escritor:** `agents/briefing/briefing-system-planes.md`.
- **Lentes consumidoras primarias:** Lente 22 (Systems), Lente 12 (Integrations), Lente 13 (Orchestration), Lente 17 (Observability), Lente 23 (Platform), Lente 28 (Privacy).
- **Templates:** `templates/core/system-planes-readme.md` + `templates/core/system-plane.md`.
- **Empirical Protocol:** `_core/EMPIRICAL_PROTOCOL.md`.
- **Canonization:** `skills/canonize/SKILL.md`.
