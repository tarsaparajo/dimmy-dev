---
id: slice-spec-st
status: draft
# v1.155.0 — a FRONTEIRA ESTOCASTICA no frontmatter (slice-spec-schema §8-bis).
# O gate 5.1 do /plan bloqueava sobre este bloco desde a v1.5.0 e nenhum schema
# de spec o declarava; os refs de grafo prometidos pelo stochastic-spec-schema
# viviam em blocos de CORPO que nenhum emissor leu, nunca. Esta fixture prova
# os tres despachos do emissor novo.
stochastic_boundary:
  has_stochastic_component: true
  output_contract: "#contrato-de-saida"
  golden_dataset_ref: driftfix-app/evals/datasets/fixture-golden.jsonl
  eval_suite_ref: "ci: evals-fixture"
  guardrails: [schema-validation, cost-limit]
  degradation_plan: "#degradacao"
  risk_refs:
    - modeling/wave-5/lens-06-ui-macro.md
  harness_refs:
    - core/empirico/fixture-decisao.md
    - modeling/wave-2/lens-01-domain.md
  components: [fixture-classifier]
  stochastic_section_ref: "#fronteira-estocastica"
---

# Fatia (fixture da fronteira estocastica, v1.155.0)

## Fronteira Estocastica

Corpo na forma do contrato-de-secao (`stochastic-spec-schema`). Os refs de
grafo NAO vivem aqui — vivem no frontmatter, onde o motor le. `policy_rationale`
e prosa e nao pode virar alvo de aresta.

## Contrato de saida

Fixture.

## Degradacao

Fixture.
