# Schema: Lente 29 — Content

**Tipo:** Schema de saida estruturada per-lens
**Base:** schemas/modeling/lens-output-schema.md
**Onda:** 5
**Agente:** agents/modeling/wave-5/lens-29-content.md

---

## Heranca

Este schema herda TODOS os campos de `lens-output-schema.md`. Os campos abaixo sao ADICIONAIS e especificos desta lente.

## Eixos de Decisao Recebidos do DAG

> Estes eixos pertencem ao DAG da onda (`modeling/wave-{N}/_dag.md`). A lente os **consome** como input read-only — nao decide valor aqui (Principio 12). O catalogo abaixo serve como referencia rapida; valores escolhidos vivem no `_dag.md` da onda.

```yaml
axes_consumed_from_dag:
  - axis_id: content_model
    options_catalog: "unstructured | structured_cms | headless_cms | custom_content_api"
  - axis_id: taxonomy
    options_catalog: "flat | hierarchical | faceted | ontology"
  - axis_id: content_source
    options_catalog: "manual | cms | generated_ai | hybrid"
  - axis_id: rag_content
    options_catalog: "none | static_docs | dynamic_content | hybrid"
  - axis_id: i18n_content
    options_catalog: "single_locale | multi_locale | per_market"
  - axis_id: content_governance
    options_catalog: "none | editorial_workflow | approval_chain"
```

Para cada eixo, a lente:
1. Le `chosen.option_label` do `_dag.md` daquela onda.
2. Registra a escolha em `decision_axes[]` (campo do schema base) com `chosen_option` igual a escolha do DAG.
3. Modela dentro do escopo da escolha — nao reabre eixo.
4. Reabertura silenciosa de eixo decidido no DAG e detectada pelo `wave-reviewer` como `dag_drift`.


## Modelagem Detalhada

Knowledge Management e Conteudo: content modeling, CMS, taxonomia, RAG content, fontes de conteudo.

## Content Surface Inventory 360 (v1.54.0+, opcional)

> Presente quando o eixo **Content surface inventory 360** do `_dag.md` da onda decidir inventariar. O inventario **enumera** as superficies de conteudo escrito que o produto demanda (por familia canonica do `skills/content-writing-protocol/SKILL.md`) — nao escreve conteudo nenhum. A autoria acontece na implementacao. Espelha o inventario de paginas do `wireframe-method`: a lista passa por gate do operador antes de qualquer consumo downstream, e a reentrada reconcilia em vez de duplicar. Consumido pelo `sdd-slice` ao derivar `content_profile` (§14 da slice-spec).

```yaml
content_surface_inventory:              # opcional — ausente quando o eixo decidir nao inventariar
  approved_by_operator: boolean         # gate na lista (espelha o inventario de paginas do wireframe-method)
  surfaces:
    - surface_id: string                # slug estavel e ubiquo (ex: email-confirmacao-cadastro, prompt-guardrail-toxicidade, pagina-termos-de-uso)
      family: transactional_ux | model_facing | schema_as_content | legal_institutional | support_help | project_specific
      description: string               # o que e a peca, em uma frase
      substance_source:                 # ancoras da substancia (graph-first) — de onde o texto tira o que afirma
        - string                        # ex: core/product-defense/02-copy-foundations.md, core/harness/agents/{id}/_harness.md,
                                        #     modeling/wave-1/lens-20-governance.md, modeling/wave-1/lens-28-privacy.md,
                                        #     modeling/wave-8/lens-30-support.md
      authoring_owner: impl-executor | impl-backend | impl-frontend | impl-eval-executor
      sensitivity: normal | legal_requires_human_gate
```

## Referencias Cruzadas Esperadas

Alimenta: Lente 21 (harness — RAG content). Alimentada por: Lente 5 (experiencia), Lente 24 (posicionamento).

> **Bloco autoritativo + espelho em prosa.** O bloco YAML abaixo e a **fonte da verdade**
> das relacoes desta lente; a linha em prosa acima e espelho legivel. A matriz
> `_core/LENS_RELATION_MATRIX.md` e DERIVADA destes blocos por
> `hooks/derive_lens_matrix.py` — nunca escrita a mao.

```yaml
lens_relations:
  lens: 29
  feeds:
    - endpoint: "lens-21"
      note: "harness — RAG content"
      provenance: "both_sides"
  fed_by:
    - endpoint: "lens-05"
      note: "experiencia"
      provenance: "both_sides"
    - endpoint: "lens-24"
      note: "posicionamento"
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
  lens: 29
  strategic: false
  classes:
    - class: user_surface
      role: primary
      rationale: >-
        o texto na tela e conteudo, e o CMS e i18n decidem como ele chega
        la
```

---

## Regras de Validacao

1. Herda todas as regras de `lens-output-schema.md`.
2. Eixos de decisao consumidos do DAG devem ser registrados em `decision_axes[]` (schema base) com `chosen_option` espelhando a escolha do `_dag.md` da onda. Reabertura local de eixo nao e permitida.
3. Referencias cruzadas esperadas devem ser verificadas quando as lentes referenciadas existirem.
4. **Coerencia do `content_surface_inventory` (v1.54.0+).** Quando presente: `approved_by_operator: true` e pre-condicao para qualquer consumo downstream — o `sdd-slice` so lifta inventario aprovado (P1: a lista e decisao do operador, nao do plugin). Cada entrada exige `family`, `substance_source[]` nao-vazio e `authoring_owner`. Entrada de familia `legal_institutional` sem `sensitivity: legal_requires_human_gate` e invalida — todo texto legal carrega human-gate obrigatorio e disclaimer de que o rascunho nao e aconselhamento juridico. O inventario **enumera, nunca escreve**: conteudo materializado aqui e anti-padrao (a autoria e da implementacao, regida pelo `content-writing-protocol`).
