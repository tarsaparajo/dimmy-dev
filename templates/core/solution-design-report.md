---
core_artifact_id: solution-design-{capability}-{run_id}-report-{nanoid}
canonical_topic: "solution_design"
type: core_artifact
core_kind: freeform
file_kind: solution_design_report
design_run_id: "{run_id}"
design_target:
  capability_slug: "{capability}"
  feature_statement: "{feature em uma frase}"
  source_anchor: "{core/product-vision/...#feature | briefing/parts/...#feature}"
feasibility_verdict: "{go | no_go | go_with_conditions}"
decupage:
  - stage_id: "S2.1"
    name: "{nome do stage}"
    io_contract: "in: {...} -> out: {...}"
    preserved_invariants: ["{invariante}"]
    approach_ref: "#s3-{slug}"
open_decisions: []
deferred_axes: [{lens-NN#eixo}]
non_binding_upstream: true
immutable_run: true
created_at: "{timestamp}"
last_updated_at: "{timestamp}"
briefing_version_at_creation: "{briefing_version}"
briefing_version_at_last_update: "{briefing_version}"
pointed_from_briefing: false
pointed_from_anchors: []
---

# Solution Design — {feature} ({capability})

> **Decupagem tecnica CONSTRUTIVA de UMA feature** — viabilidade -> arquitetura da solucao -> algoritmo -> spec tecnica. Cego a stack (tecnicas nomeadas no corpo; bibliotecas/produtos em `_stack-signals.md`). Nao-vinculante: os gates congelam a forma/materia; esta decupagem ALIMENTA a modelagem. Alvo: `{source_anchor}`.

## Panorama

- **Feature:** {feature_statement}.
- **Veredito de viabilidade (S1):** **{go | no_go | go_with_conditions}** — {racional curto}.
- **Stages da decupagem (S2):** {N}.
- **Decisoes abertas (P0):** {X} — ver cards.
- **Deferido ao DAG (modelagem):** {K} — ver `deferred_axes`.

## S1 — Estudo de Viabilidade

- **Espaco de tecnicas** (por sub-problema): {as abordagens consolidadas do mercado por sub-problema — nomes de tecnica, nao de produto}.
- **Restricoes duras:** {compute/latencia/dados/licenca + sub-problemas notoriamente dificeis, ex: cintilacao temporal, preservacao de tom de pele}.
- **Riscos:** {o que pode inviabilizar ou degradar; mitigacoes}.
- **Veredito:** **{go | no_go | go_with_conditions}**. {Se `go_with_conditions`: as condicoes. Se `no_go`: por que.}

> **Gate de viabilidade (P1 — human-gate):** o operador confirma o veredito antes de S2-S4. `no_go`/`go_with_conditions` param aqui para decisao.

## S2 — Arquitetura da Solucao (a decupagem)

A feature decomposta em stages nomeados. Cada stage: contrato de I/O de fronteira + a invariante que preserva. Cego a stack.

### S2.1 — {nome do stage}

- **I/O:** in: {...} -> out: {...}.
- **Invariante preservada:** {o que nao pode quebrar deste stage para o proximo}.
- **Build-vs-buy:** {construir vs biblioteca/servico — sinal, decisao final no Stack Gate}.
- **Algoritmo:** ver S3.1.

### S2.2 — {...}

{... mesmo formato; a sequencia completa de stages ...}

## S3 — Desenho de Algoritmo

Por stage com substancia algoritmica: tecnica escolhida + alternativas + trade-offs + estruturas de dados + parametros + mecanismos de qualidade/consistencia, em densidade de pseudocodigo.

### S3.1 — {nome do stage}

- **Tecnica escolhida:** {tecnica} — porque {racional}.
- **Alternativas + trade-offs:** {tecnica B} ({trade-off}); {tecnica C} ({trade-off}).
- **Mecanismos de qualidade:** {ex: estrategia de coerencia temporal; restricao de tom de pele}.
- **Pseudocodigo:**

```
{pseudocodigo denso o suficiente para um senior implementar — dentro do .md, P15}
```

## S4 — Especificacao Tecnica Detalhada

O "DoD tecnico" da feature — o input qualificado que as lentes consomem.

| Stage | Acceptance criteria | Metrica de qualidade + threshold | Budget de performance |
|-------|---------------------|----------------------------------|-----------------------|
| S2.1 {nome} | {...} | {metrica >= threshold} | {latencia/memoria budget} |

- **Metodo de avaliacao:** {como medir a qualidade do output — golden/eval/inspecao}.
- **Edge cases:** {os casos de borda por stage}.

{Para decisoes P0 abertas, incluir o card:}

> **Decisao aberta (P0):** {a pergunta tecnica/produto}.
> **Opcoes:** (a) {...} (b) {...}.
> **Recomendacao:** ({opcao}) — {racional}.
> **Custo de deixar aberto:** {o que a modelagem/implementacao propaga errado}.

## Deferido ao DAG (nao decidido aqui — a modelagem decide)

| Stage / decisao | Eixo de DAG | Lente |
|-----------------|-------------|-------|
| {stage} | {eixo} | {lens-NN} |

## Aplicacao (decisao do operador)

- **Canonizar:** `/canonize core/solution-design/{capability}/{run_id}/...` — as lentes consumidoras (L4/L10/L13 primarias; L1/L21/L8/L2 secundarias) leem a decupagem como input nao-vinculante.
- **Absorver no briefing:** `/ingest` do que valer.
- **Descartar:** a rodada fica como historico.
