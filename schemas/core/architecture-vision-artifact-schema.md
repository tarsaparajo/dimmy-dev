# Schema: core/architecture-vision/ — Architecture Vision Artifact

**Tipo:** Schema canonico para artefatos materializados pelo agente `architecture-vision-writer` em `core/architecture-vision/`.
**Introduzido em:** v1.43.0
**Consumidor primario:** `architecture-vision-writer` (escritor); `briefing-ingest --from-core` (destila no briefing via `/canonize`); `briefing-harness` + `briefing-system-planes` (leem como insumo upstream); `gate-stack` (le `_stack-signals.md` como sinal nao-vinculante); `lens-22-systems` + `lens-13-orchestration` + `lens-21-harness` + `lens-01-domain` (leitores quando canonizado); `wave-reviewer` + `spec-reviewer`.
**Skill de metodologia:** `skills/architecture-vision-narrative/SKILL.md` (fonte da verdade do estilo).
**Skills protocolares consumidas pelo escritor:** `harness-9-dimensions`, `harness-integration-planes`, `harness-production-protocol`, `system-planes-production-protocol` + glossario `_core/PRODUCT_TAXONOMY_GLOSSARY.md` (Blocos 4/5/6).

---

## Header canonico (frontmatter obrigatorio)

Todo arquivo em `core/architecture-vision/*.md` declara header canonico. O header base de `core_artifact` (10 campos) e injetado automaticamente pelo hook `brain_reverse_link_hook.py` (que reconhece a pasta via `CANONICAL_TOPIC_REMAP["architecture-vision"] = "architecture_vision"`); os campos especificos abaixo sao escritos pelo template/agente.

```yaml
---
core_artifact_id: "architecture-vision-{discriminator}-{nanoid-curto}"
canonical_topic: "architecture_vision"          # canonical_topic v1.43.0+
file_kind: "architecture_vision_root | architecture_vision_part | architecture_vision_stack_signals"
non_binding_upstream: true                       # invariante — nao congela decisao (gates congelam)
product_vision_ref:                              # o product-vision que originou esta visao
  path: "core/product-vision/"
  version: "X.Y.Z"                               # briefing.version no momento da leitura
pre_gate_decisions:                              # as 5 decisoes estruturais do pre-gate
  - question_id: "Q1_orchestration_topology"
    choice: "..."
    decided_by: "operator | writer"
    rationale: "..."
  # Q2_execution_spine, Q3_authority_hitl, Q4_reasoning_posture, Q5_inter_session_memory
coverage:                                         # preenchido pelo escritor, auditado na verificacao
  bounded_contexts: []                            # nomes dos bounded contexts cobertos
  agents: []                                      # nomes dos agentes da forca de trabalho
  active_planes: []                               # ids dos 14 planes ativos (subconjunto)
  inactive_planes: []                             # planes nao-aplicaveis + justificativa curta
stack_signals_count: 0                            # numero de sinais no anexo _stack-signals.md
enrichment_status: "drafted | verified | canonized"
# --- campos base de core_artifact (injetados pelo hook) ---
type: core_artifact
core_kind: freeform
created_at: "ISO-8601"
last_updated_at: "ISO-8601"
briefing_version_at_creation: "X.Y.Z"
briefing_version_at_last_update: "X.Y.Z"
pointed_from_briefing: false                      # vira true apos /canonize core/architecture-vision/
pointed_from_anchors: []
---
```

**Header especifico de `_stack-signals.md`** (anexo nao-vinculante):

```yaml
---
core_artifact_id: "architecture-vision-stack-signals-{nanoid-curto}"
canonical_topic: "architecture_vision"
file_kind: "architecture_vision_stack_signals"
binding_status: "non_binding_signal"             # nunca vira decisao — so sinal
feeds: "stack_gate"                              # consumido pelo Stack Gate (Onda 7-8)
non_binding_upstream: true
# ... campos base de core_artifact ...
---
```

## Estrutura canonica de pasta `core/architecture-vision/`

```
core/architecture-vision/
├── {slug}-architecture-vision.md     # raiz-indice (file_kind: architecture_vision_root)
├── 01-tese-e-topologia.md            # (file_kind: architecture_vision_part)
├── 02-territorios.md
├── 03-forca-de-trabalho-agentica.md
├── 04-planes-de-integracao.md
├── 05-fisiologia-transversal.md
├── 06-operacao-e-falhas.md
└── _stack-signals.md                 # anexo (file_kind: architecture_vision_stack_signals)
```

Forma flat narrativa (mesma do `core/product-vision/`): raiz-indice + partes numeradas no mesmo diretorio, secoes numeradas continuas atraves das partes, H1 + H2 apenas, prosa densa, um diagrama-mestre ASCII unico. Gatilho P17 de 50kB por parte; se uma parte estourar, fragmenta por P19 (eixo `parts` recursivo).

## Regras de validacao

1. **Header canonico obrigatorio** em todos os arquivos.
2. **`non_binding_upstream: true` invariante** — a visao arquitetural NUNCA congela decisao; os gates (Architecture, Stack) sao os pontos canonicos de congelamento. Header com `non_binding_upstream: false` = bug bloqueante.
3. **`product_vision_ref` obrigatorio** — a visao arquitetural COBRE um product-vision; sem referencia ao product-vision de origem, e orfa. Ausencia = finding `architecture_vision_without_product_vision` severidade `high`.
4. **`_stack-signals.md` com `binding_status: non_binding_signal`.** O corpo (partes 01-06) nunca cita stack; os sinais vivem so no anexo. Nome de stack no corpo = finding `stack_leakage_in_architecture_vision` severidade `critical` (regra da lei 5 da metodologia).
5. **`coverage.agents[]` e `coverage.bounded_contexts[]` nao-vazios** quando o product-vision descreve agentes/contextos — a auditoria de cobertura 1:1 cobra correspondencia.
6. **`pre_gate_decisions[]` com as 5 questoes** (Q1-Q5), cada uma com `decided_by` e `rationale`.
7. **`pointed_from_briefing: true` so apos `/canonize core/architecture-vision/`.**

## Edges materializados pelo grafo

Quando `architecture-vision-writer` aciona `/brain-map rebuild`:

- `core_artifact` node para cada arquivo em `core/architecture-vision/`.
- `derived_from` edges entre `0N-*.md` -> `{slug}-architecture-vision.md`.
- `sibling_of` edges entre partes que se encadeiam no arco narrativo.
- `cohesive_sets[cs-architecture-vision]` se fragmentacao P19 ativa numa parte.
- `references` de `core/architecture-vision/` -> `core/product-vision/` (a visao arquitetural referencia a visao de produto que cobre).

Quando `/canonize core/architecture-vision/` executa:

- `empirical_anchor` edges (forward) de `briefing/parts/{file}.md#secao -> core/architecture-vision/{doc}.md`.
- `empirical_anchor_reverse` edges.
- `references` edges das lentes consumidoras (22, 13, 21, 1) -> as partes correspondentes.
- O `_stack-signals.md` canonizado torna-se sinal consultavel pelo `gate-stack`.

## Compatibilidade com schemas existentes

Este schema **especializa** `schemas/core/core-artifact-schema.md`:
- Herda todos os campos base.
- Adiciona campos especificos: `file_kind`, `non_binding_upstream`, `product_vision_ref`, `pre_gate_decisions`, `coverage`, `stack_signals_count`, `enrichment_status`, `binding_status`, `feeds`.
- Especializa `canonical_topic` para `architecture_vision`.
- Compativel com hook `brain_reverse_link_hook.py` via `CANONICAL_TOPIC_REMAP`.

## Referencias cruzadas

- **Schema pai:** `schemas/core/core-artifact-schema.md`.
- **Skill de metodologia:** `skills/architecture-vision-narrative/SKILL.md`.
- **Skills protocolares consumidas:** `skills/harness-9-dimensions/SKILL.md`, `skills/harness-integration-planes/SKILL.md`, `skills/harness-production-protocol/SKILL.md`, `skills/system-planes-production-protocol/SKILL.md`.
- **Agente escritor:** `agents/briefing/architecture-vision-writer.md`.
- **Templates:** `templates/core/architecture-vision-root.md`, `templates/core/architecture-vision-part.md`, `templates/core/architecture-vision-stack-signals.md`.
- **Empirical Protocol:** `_core/EMPIRICAL_PROTOCOL.md`.
- **Canonization:** `skills/canonize/SKILL.md`.
