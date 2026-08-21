# Schema: Lente 06 — UI-Macro

**Tipo:** Schema de saida estruturada per-lens
**Base:** schemas/modeling/lens-output-schema.md
**Onda:** 5
**Agente:** agents/modeling/wave-5/lens-06-ui_macro.md

---

## Heranca

Este schema herda TODOS os campos de `lens-output-schema.md`. Os campos abaixo sao ADICIONAIS e especificos desta lente.

## Eixos de Decisao Recebidos do DAG

> Estes eixos pertencem ao DAG da onda (`modeling/wave-{N}/_dag.md`). A lente os **consome** como input read-only — nao decide valor aqui (Principio 12). O catalogo abaixo serve como referencia rapida; valores escolhidos vivem no `_dag.md` da onda.

```yaml
axes_consumed_from_dag:
  - axis_id: rendering_model
    options_catalog: "spa | ssr | ssg | isr | rsc | streaming_ssr | islands"
  - axis_id: headless_posture
    options_catalog: "coupled | single_head | multi_head"
  - axis_id: routing_model
    options_catalog: "client_side | server_side | hybrid_selective"
  - axis_id: bundling
    options_catalog: "single | route_split | component_split | module_federation"
  - axis_id: app_state
    options_catalog: "redux_centralized | atomic | reactive | server_state | rsc_implicit"
  - axis_id: client_cache
    options_catalog: "none | http_standard | service_worker_pwa | custom_query_cache"
  - axis_id: pwa
    options_catalog: "none | installable_basic | complete_offline"
  - axis_id: deep_linking
    options_catalog: "no_url_state | url_reflects_filters | url_source_of_truth"
  - axis_id: microfrontends
    options_catalog: "none | per_route | per_feature | module_federation"
  - axis_id: sub_design_systems_per_client
    options_catalog: "single_ds | dual_ds_public_routes_and_interface | hybrid_ds"
    note: "Decidido por client. v0.14.0+. Materializado em sub_design_systems[]."
```

## Campos Adicionais

```yaml
# v0.14.0+: Sub-design-systems por client.
# Operacional para todos os clients declarados na Lente 31 (web, mobile, extension, desktop).
# Cada client ganha um bloco proprio. Quando o eixo `sub_design_systems_per_client` do DAG
# escolhe `single_ds` para um client, o array `sub_design_systems[]` daquele client tem
# apenas uma entrada com nature: "single". Quando escolhe `dual_ds_public_routes_and_interface`,
# tem duas entradas com natures `public-routes-ds` e `interface-ds`. Quando escolhe `hybrid_ds`,
# tem uma entrada com nature `hybrid-ds`.
sub_design_systems_by_client:
  - client: "web | mobile | extension | desktop"
    chosen_pattern: "single_ds | dual_ds_public_routes_and_interface | hybrid_ds"
    sub_design_systems:
      - id: "{ds-slug}"           # Ex.: "web-public-routes-ds", "web-interface-ds", "mobile-hybrid-ds"
        nature: "public-routes-ds | interface-ds | hybrid-ds | single"
        scope_statement: "{descricao-do-escopo}"  # Ex.: "Landing, marketing, auth, recovery"
        rationale: "{motivo-da-escolha-com-base-no-briefing-e-DAG}"
        shared_tokens_path: "{client}/shared-tokens"           # Path canonico relativo ao app
        specific_tokens_path: "{client}/{ds-id}/tokens"        # Tokens especificos do sub-DS
        components_hierarchy:
          primitives: "shared"                # Sempre compartilhados na raiz do client
          composites: "per_sub_ds"            # Por sub-DS
          templates: "per_sub_ds"             # Por sub-DS
          pages: "per_sub_ds"                 # Por sub-DS
        storybook_strategy: "shared_with_toolbar | isolated_per_sub_ds"  # Default v0.14.0: shared_with_toolbar
```

A lente:
1. Le do DAG o eixo `sub_design_systems_per_client` (uma escolha por client).
2. Materializa `sub_design_systems_by_client[]` com um bloco por client.
3. Para cada sub-DS, declara `id`, `nature`, `scope_statement`, `rationale`, paths de tokens e estrategia de Storybook.
4. Default: 1 Storybook por client com toolbar globals para alternar entre sub-DS (`storybook_strategy: shared_with_toolbar`). Pode ser invertido para `isolated_per_sub_ds` quando justificado (ex.: branding totalmente distinto entre `public-routes-ds` e `interface-ds`).
5. Lente 7 (componentes) consome este bloco para hierarquizar primitivos compartilhados → compostos/templates/paginas por sub-DS.

Para cada eixo, a lente:
1. Le `chosen.option_label` do `_dag.md` daquela onda.
2. Registra a escolha em `decision_axes[]` (campo do schema base) com `chosen_option` igual a escolha do DAG.
3. Modela dentro do escopo da escolha — nao reabre eixo.
4. Reabertura silenciosa de eixo decidido no DAG e detectada pelo `wave-reviewer` como `dag_drift`.


## Modelagem Detalhada

UI Macro Fase 1: wireframes, rotas, renderizacao, layouts, estado de aplicacao, deep linking, code splitting, headless.

## Referencias Cruzadas Esperadas

Alimenta: Lente 7 (componentes). Alimentada por: Lente 5 (experiencia), Lente 31 (superficies), Architecture Gate.

> **Bloco autoritativo + espelho em prosa.** O bloco YAML abaixo e a **fonte da verdade**
> das relacoes desta lente; a linha em prosa acima e espelho legivel. A matriz
> `_core/LENS_RELATION_MATRIX.md` e DERIVADA destes blocos por
> `hooks/derive_lens_matrix.py` — nunca escrita a mao.

```yaml
lens_relations:
  lens: 6
  feeds:
    - endpoint: "lens-07"
      note: "componentes"
      provenance: "both_sides"
  fed_by:
    - endpoint: "gate-architecture"
      provenance: "external_endpoint"
    - endpoint: "lens-05"
      note: "experiencia"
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
  lens: 6
  strategic: false
  classes:
    - class: user_surface
      role: primary
      rationale: >-
        rota, shell e estrategia de renderizacao sao decisoes sobre o
        artefato de tela
```

---

## Regras de Validacao

1. Herda todas as regras de `lens-output-schema.md`.
2. Eixos de decisao consumidos do DAG devem ser registrados em `decision_axes[]` (schema base) com `chosen_option` espelhando a escolha do `_dag.md` da onda. Reabertura local de eixo nao e permitida.
3. Referencias cruzadas esperadas devem ser verificadas quando as lentes referenciadas existirem.
