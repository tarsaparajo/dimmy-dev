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

## Referencias Cruzadas Esperadas

Alimenta: Lente 21 (harness — RAG content). Alimentada por: Lente 5 (experiencia), Lente 24 (posicionamento).

---

## Regras de Validacao

1. Herda todas as regras de `lens-output-schema.md`.
2. Eixos de decisao consumidos do DAG devem ser registrados em `decision_axes[]` (schema base) com `chosen_option` espelhando a escolha do `_dag.md` da onda. Reabertura local de eixo nao e permitida.
3. Referencias cruzadas esperadas devem ser verificadas quando as lentes referenciadas existirem.
