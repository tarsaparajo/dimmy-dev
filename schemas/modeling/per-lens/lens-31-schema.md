# Schema: Lente 31 — Surfaces

**Tipo:** Schema de saida estruturada per-lens
**Base:** schemas/modeling/lens-output-schema.md
**Onda:** 5
**Agente:** agents/modeling/wave-5/lens-31-surfaces.md

---

## Heranca

Este schema herda TODOS os campos de `lens-output-schema.md`. Os campos abaixo sao ADICIONAIS e especificos desta lente.

## Eixos de Decisao Recebidos do DAG

> Estes eixos pertencem ao DAG da onda (`modeling/wave-{N}/_dag.md`). A lente os **consome** como input read-only — nao decide valor aqui (Principio 12). O catalogo abaixo serve como referencia rapida; valores escolhidos vivem no `_dag.md` da onda.

```yaml
axes_consumed_from_dag:
  - axis_id: surface_count
    options_catalog: "single | two_three | four_plus"
  - axis_id: surface_types
    options_catalog: "string[]  # web_spa, web_ssr, mobile_native, mobile_hybrid, desktop, browser_extension, cli, api_public, chatbot, plugin, webhook_receiver"
  - axis_id: auth_strategy
    options_catalog: "per_surface | unified_cross_surface"
  - axis_id: design_tokens
    options_catalog: "per_surface | shared_core_plus_specific"
  - axis_id: deep_linking
    options_catalog: "none | per_surface | cross_surface"
  - axis_id: code_reuse
    options_catalog: "none | tokens_only | tokens_plus_logic | full_shared_components"
  - axis_id: release_coordination
    options_catalog: "independent | coordinated_window | synchronized"
  - axis_id: data_sync
    options_catalog: "none | eventual | real_time | offline_first_with_sync"
  - axis_id: identity_consistency
    options_catalog: "independent | consistent_core | fully_unified"
```

Para cada eixo, a lente:
1. Le `chosen.option_label` do `_dag.md` daquela onda.
2. Registra a escolha em `decision_axes[]` (campo do schema base) com `chosen_option` igual a escolha do DAG.
3. Modela dentro do escopo da escolha — nao reabre eixo.
4. Reabertura silenciosa de eixo decidido no DAG e detectada pelo `wave-reviewer` como `dag_drift`.


## Modelagem Detalhada

Superficies de cliente: mapa de superficies, decisoes transversais, catalogo por superficie (web, mobile, extension, desktop, plugin, API, chatbot, webhook).

## Sub-Design-Systems (v0.14.0+)

A Lente 31 declara os clients (web, mobile, extension, desktop). Cada client recebe na Lente 6 a decisao de **sub-design-systems** (`single_ds | dual_ds_public_routes_and_interface | hybrid_ds`). A Lente 31 nao decide o pattern (vive na Lente 6 via DAG), mas registra explicitamente, no catalogo `surfaces_catalog[]`, qual sub-DS sera consumido pelas rotas/superficies daquele client. Isso fecha a triangulacao Lente 31 (mapa de superficies) → Lente 6 (sub-DS por client) → Lente 7 (componentes por sub-DS).

Campo adicional para registro:

```yaml
surfaces_catalog:
  - client: "web | mobile | extension | desktop | ..."
    routes_to_sub_ds:
      - route_pattern: "{glob ou descricao}"   # Ex.: "/", "/login", "/marketing/**"
        sub_ds_id: "{ds-id-da-lente-6}"        # Ex.: "web-public-routes-ds"
        rationale: "{motivo-do-mapeamento}"
```

## Referencias Cruzadas Esperadas

Alimenta: Lente 6 (UI macro — clients alimentam decisao de sub-DS), Lente 7 (componentes — hierarquia por sub-DS), Lente 25 (release). Alimentada por: briefing, Lente 5 (experiencia), Architecture Gate.

> **Bloco autoritativo + espelho em prosa.** O bloco YAML abaixo e a **fonte da verdade**
> das relacoes desta lente; a linha em prosa acima e espelho legivel. A matriz
> `_core/LENS_RELATION_MATRIX.md` e DERIVADA destes blocos por
> `hooks/derive_lens_matrix.py` — nunca escrita a mao.

```yaml
lens_relations:
  lens: 31
  feeds:
    - endpoint: "lens-06"
      note: "UI macro — clients alimentam decisao de sub-DS"
      provenance: "both_sides"
    - endpoint: "lens-07"
      note: "componentes — hierarquia por sub-DS"
      provenance: "both_sides"
    - endpoint: "lens-25"
      note: "release"
      provenance: "both_sides"
  fed_by:
    - endpoint: "briefing"
      provenance: "external_endpoint"
    - endpoint: "gate-architecture"
      provenance: "external_endpoint"
    - endpoint: "lens-05"
      note: "experiencia"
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
  lens: 31
  strategic: false
  classes:
    - class: user_surface
      role: primary
      rationale: >-
        a superficie (web, mobile, extensao, CLI) e o artefato, e cada uma
        tem ciclo proprio
```


## Fase 2 (pos-Stack Gate)

Esta lente requer fase 2 apos Stack Decision Gate. Na fase 2, o campo `phase_2_delta` do schema base e obrigatorio, com `stack_decisions_applied` e `concrete_choices` preenchidos referenciando ADRs do Stack Gate.

---

## Regras de Validacao

1. Herda todas as regras de `lens-output-schema.md`.
2. Eixos de decisao consumidos do DAG devem ser registrados em `decision_axes[]` (schema base) com `chosen_option` espelhando a escolha do `_dag.md` da onda. Reabertura local de eixo nao e permitida.
3. Referencias cruzadas esperadas devem ser verificadas quando as lentes referenciadas existirem.

## Regras de Completude do Template (v0.15.0+)

Validacoes especificas que `wave-reviewer` aplica ao output desta lente. Quebra de qualquer regra abaixo emite finding `coverage_gaps` severidade `critical` (bloqueante).

4. **`surfaces_catalog[]` nao-vazio.** Toda Lente 31 deve declarar pelo menos um client. Catalogo vazio = lente incompleta.

5. **Cobertura de clients vs Architecture Gate Layer 1 (surface map).** Para cada client declarado em `gates/architecture/adr-NNN-layer-01-*.md#surface_map[]`, `surfaces_catalog[]` desta lente DEVE ter entrada correspondente. Clients faltantes = `coverage_gaps`.

6. **`routes_to_sub_ds[]` obrigatorio quando client tem mais de uma rota relevante.** Se o briefing ou a Lente 31 declara mais de uma rota/jornada para um client, `routes_to_sub_ds[]` daquele client nao pode ser vazio. Excecao: `single_ds` implicito (legado pre-v0.14.0) — registrar `chosen_pattern: single_ds_implicit` na entrada do client.

7. **`sub_ds_id` referencia valida.** Cada `sub_ds_id` em `routes_to_sub_ds[]` deve existir em `lens-06.md#sub_design_systems_by_client[].sub_design_systems[]` para o mesmo client. Referencia broken = `canonical_divergences` (Lente 31 promete sub-DS que Lente 6 nao declarou).

8. **`route_pattern` nao-conflitante.** Dois `route_pattern` no mesmo client nao podem mapear para `sub_ds_id` diferentes com sobreposicao de glob (ex.: `/admin/**` → `interface-ds` E `/admin/login` → `public-routes-ds` cria ambiguidade). `wave-reviewer` aplica matcher de glob para detectar overlap; conflito = `internal_incoherences`.

9. **`rationale` minimo de 20 caracteres.** Justificativa "default" ou vazia ou single word nao passa. Razao: o mapeamento rota → sub-DS e decisao com impacto na implementacao frontend; rationale curto sugere decisao nao-pensada.

10. **Coerencia com Lente 6 `chosen_pattern`.** 
    - Se Lente 6 declarou `chosen_pattern: single_ds` para o client: `routes_to_sub_ds[]` daquele client tem **exatamente um** `sub_ds_id` distinto. Multiplos = incoerencia.
    - Se Lente 6 declarou `chosen_pattern: dual_ds_public_routes_and_interface`: `routes_to_sub_ds[]` deve ter **pelo menos dois** `sub_ds_id` distintos (cobrindo os dois sub-DS declarados na Lente 6).
    - Se Lente 6 declarou `chosen_pattern: hybrid_ds`: comportamento como `single_ds`, com `sub_ds_id` correspondendo ao sub-DS hibrido unico declarado.

11. **Auth strategy materializado em rotas.** Se DAG decidiu `auth_strategy: per_surface`, cada client tem authentication route (ex.: `/login`) mapeada — em projetos `dual_ds`, essa rota mapeia para `public-routes-ds`. Auth route ausente = `coverage_gaps`.

**Por que existe:** sem regras explicitas de completude, Lente 31 frequentemente saia com `surfaces_catalog[]` parcial — sem rotas, sem sub-DS, sem rationale — e o impl-frontend chegava em task com Lente 31 inutil. Bloqueio na fonte (Lente 31) e mais barato que cascata para spec-reviewer e implementacao.
