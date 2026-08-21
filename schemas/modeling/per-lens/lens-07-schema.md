# Schema: Lente 07 — Components

**Tipo:** Schema de saida estruturada per-lens
**Base:** schemas/modeling/lens-output-schema.md
**Onda:** 5
**Agente:** agents/modeling/wave-5/lens-07-components.md

---

## Heranca

Este schema herda TODOS os campos de `lens-output-schema.md`. Os campos abaixo sao ADICIONAIS e especificos desta lente.

## Eixos de Decisao Recebidos do DAG

> Estes eixos pertencem ao DAG da onda (`modeling/wave-{N}/_dag.md`). A lente os **consome** como input read-only — nao decide valor aqui (Principio 12). O catalogo abaixo serve como referencia rapida; valores escolhidos vivem no `_dag.md` da onda.

```yaml
axes_consumed_from_dag:
  - axis_id: composition_hierarchy
    options_catalog: "atomic_design | no_formal | custom_adapted"
  - axis_id: composition_patterns
    options_catalog: "props_drilling | compound_components | headless_components | hooks | render_props"
  - axis_id: design_tokens
    options_catalog: "none_hardcoded | css_variables | style_dictionary | semantic_layered"
  - axis_id: theme_model
    options_catalog: "single | dual_light_dark | multi_brand_tenant"
  - axis_id: variant_strategy
    options_catalog: "none | per_prop | cva | cva_equivalent"
  - axis_id: component_accessibility
    options_catalog: "best_effort | role_aria_min | wcag_aa_ci | aaa_critical"
  - axis_id: storybook
    options_catalog: "none | undisciplined | snapshots | interaction_visual_regression"
  - axis_id: library_versioning
    options_catalog: "same_as_app | semver_own | semver_breaking_policy"
  - axis_id: cross_runtime
    options_catalog: "web_only | web_mobile_react_native | layered_tokens_shared | truly_shared_kmp_maui"
  - axis_id: description
    options_catalog: "string"
  - axis_id: tone
    options_catalog: "string"
  - axis_id: shared_tokens
    options_catalog: "string[]"
  - axis_id: specific_tokens
    options_catalog: "string[]"
  - axis_id: component_catalog
    options_catalog: "string[]"
  - axis_id: storybook_section
    options_catalog: "string"
```

Para cada eixo, a lente:
1. Le `chosen.option_label` do `_dag.md` daquela onda.
2. Registra a escolha em `decision_axes[]` (campo do schema base) com `chosen_option` igual a escolha do DAG.
3. Modela dentro do escopo da escolha — nao reabre eixo.
4. Reabertura silenciosa de eixo decidido no DAG e detectada pelo `wave-reviewer` como `dag_drift`.


## Modelagem Detalhada

Componentes — Componentizacao Extrema: primitivos, compostos, templates, paginas, design tokens, Storybook, sub-design-systems.

## Sub-Design-Systems (v0.14.0+)

A lente 7 consome `sub_design_systems_by_client[]` da Lente 6 e organiza componentes hierarquicamente por sub-DS. Para cada client e cada sub-DS daquele client, o catalogo de componentes (`component_catalog`) e organizado em quatro nivel:

- **primitives** (compartilhados na raiz do client) — atomos reutilizados por todos os sub-DS daquele client (botoes base, inputs base, tipografia, icones).
- **composites** (por sub-DS) — componentes compostos especificos do sub-DS (cards de marketing em `public-routes-ds`, widgets de dashboard em `interface-ds`).
- **templates** (por sub-DS) — layouts e wrappers de pagina especificos do sub-DS.
- **pages** (por sub-DS) — paginas concretas mapeadas a rotas do sub-DS.

Campo adicional para mapeamento explicito:

```yaml
component_catalog_by_sub_ds:
  - client: "web | mobile | extension | desktop"
    sub_ds_id: "{ds-id-da-lente-6}"
    primitives_ref: "shared"  # Sempre aponta para primitivos compartilhados do client
    composites: ["{component-id}", ...]
    templates: ["{template-id}", ...]
    pages: ["{page-id}", ...]
```

### Indice de lookup por (client, sub_ds_id) (v0.15.0+)

Para acelerar consulta do `impl-frontend` ao resolver tarefa frontend, a Lente 7 materializa um indice secundario chaveado por `(client, sub_ds_id)`. Cada entrada e um snapshot dos quatro niveis daquela combinacao para lookup O(1):

```yaml
component_catalog_index:
  "{client}::{sub_ds_id}":              # ex.: "web::public-routes-ds"
    primitives: ["button-base", "input-base", ...]   # primitivos compartilhados (ref absoluto, nao alias)
    composites: ["hero-cta", "marketing-card", ...]
    templates: ["public-page-template", "auth-wrapper-template", ...]
    pages: ["landing", "login", "signup", ...]
    storybook_strategy: "shared_with_toolbar | isolated_per_sub_ds"
    shared_tokens_path: "{relative-path}"
    specific_tokens_path: "{relative-path}"
    rationale: "{copia do rationale do sub-DS na Lente 6}"
```

**Regras de manutencao:**

1. `component_catalog_index` e **derivado** de `component_catalog_by_sub_ds[]` + `lens-06.md#sub_design_systems_by_client[]`. Lente 7 regenera o indice ao ser re-modelada.
2. Chave canonica: `{client}::{sub_ds_id}` (delimitador `::`). Permite parsing trivial.
3. `impl-frontend` ao resolver task le diretamente `component_catalog_index["{client}::{sub_ds_id}"]` sem precisar iterar `component_catalog_by_sub_ds[]`.
4. Indice **inconsistente** (ex.: indice tem entrada que nao consta em `component_catalog_by_sub_ds[]`) e finding `internal_incoherences` severidade `high` — quase certamente sinal de regeneracao parcial.

**Por que existe:** sem indice, cada task frontend exigia `impl-frontend` iterar `component_catalog_by_sub_ds[]` (lista nao-chaveada) para encontrar a entrada do (client, sub_ds_id) da rota. Em projetos com 4 clients × 2 sub-DS = 8 entradas, custo trivial; em projetos grandes (mobile native + mobile hybrid + web SPA + web SSR + extension + desktop = 6 clients) com `dual_ds` cada = 12 entradas, lookup linear vira gargalo perceptivel.

## Referencias Cruzadas Esperadas

Alimenta: SDD (componentes), impl-executor (hierarquia). Alimentada por: Lente 6 (UI macro — `sub_design_systems_by_client[]`), Lente 5 (experiencia), Lente 31 (superficies).

> **Bloco autoritativo + espelho em prosa.** O bloco YAML abaixo e a **fonte da verdade**
> das relacoes desta lente; a linha em prosa acima e espelho legivel. A matriz
> `_core/LENS_RELATION_MATRIX.md` e DERIVADA destes blocos por
> `hooks/derive_lens_matrix.py` — nunca escrita a mao.

```yaml
lens_relations:
  lens: 7
  feeds:
    - endpoint: "impl-executor-hierarquia"
      note: "hierarquia"
      provenance: "external_endpoint"
    - endpoint: "sdd"
      note: "componentes"
      provenance: "external_endpoint"
  fed_by:
    - endpoint: "lens-05"
      note: "experiencia"
      provenance: "both_sides"
    - endpoint: "lens-06"
      note: "UI macro — `sub_design_systems_by_client[]`"
      provenance: "both_sides"
    - endpoint: "lens-31"
      note: "superficies"
      provenance: "both_sides"
```

## Territorio Governado (v1.152.0+)

> **Bloco autoritativo.** O bloco YAML abaixo e a **fonte da verdade** do
> territorio desta lente. O mapa `_core/LENS_TERRITORY_MAP.md` e DERIVADO
> destes blocos por `hooks/derive_lens_territory.py` — nunca escrito a mao.
> Ausencia do bloco **derruba o derivador**: e o que garante 32/32 e impede
> uma lente de sumir do denominador em silencio.
>
> **A classe e universal; o glob e do projeto.** Um Next+Drizzle e um
> Django+Postgres realizam `persistence_schema` com caminhos diferentes — a
> traducao classe -> caminho vive em `sdd/substrate.md#territory_map`, sob
> human-gate.

```yaml
governs:
  lens: 7
  strategic: false
  classes:
    - class: user_surface
      role: primary
      rationale: >-
        o componente e a unidade fisica da superficie
```


## Fase 2 (pos-Stack Gate)

Esta lente requer fase 2 apos Stack Decision Gate. Na fase 2, o campo `phase_2_delta` do schema base e obrigatorio, com `stack_decisions_applied` e `concrete_choices` preenchidos referenciando ADRs do Stack Gate.

---

## Regras de Validacao

1. Herda todas as regras de `lens-output-schema.md`.
2. Eixos de decisao consumidos do DAG devem ser registrados em `decision_axes[]` (schema base) com `chosen_option` espelhando a escolha do `_dag.md` da onda. Reabertura local de eixo nao e permitida.
3. Referencias cruzadas esperadas devem ser verificadas quando as lentes referenciadas existirem.
