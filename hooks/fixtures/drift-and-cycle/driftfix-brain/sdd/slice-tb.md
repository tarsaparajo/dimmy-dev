---
id: slice-spec-tb
status: draft
transversal_bindings:
  security:
    domains: [identity-auth-session]
    p0_measures_lifted:
      - "sessao expira em 15min"
    anchor_to:
      - core/security/identity-auth-session.md
  data_vision:
    domains: [data-contract-posture]
    signal_contracts:
      - "evento de login carrega tenant_id"
    anchor_to:
      - core/pricing-experiments/notes.md
  lens_decisions:
    axis_ids: [lens-01.fixture-decisao-transversal]
    obligations_lifted:
      - "toda superficie declara os estados obrigatorios"
    anchor_to:
      - modeling/wave-2/lens-01-domain.md#obrigacao-liftada-por-fatia
frontend_required: true
frontend_profile:
  motion_class: micro
  graphics_class: dom_css
  responsive_tiers:
    - tier: wide
      adaptive_grammar: [colapsar]
  navigation_transformation: "persistente -> hamburger no compact"
  anchor_to:
    - core/art-direction/pages/fixture-landing.md
    - lens-06-ui-macro
anchor_refs:
  harness_refs:
    - path: modeling/wave-2/lens-01-domain.md#partner-discovery-engine
      what: "fixture — a familia harness_refs, que ate a v1.114.0 nao existia"
  decision_refs:
    - path: modeling/wave-2/lens-01-domain.md#decisao-transversal
      what: "fixture — a familia decision_refs (v1.140.0), a estrada da decisao de lente"
---

# Fatia (fixture de transversal_bindings + harness_refs)

Fixture de **R1** — o achado que reincidiu por tres rodadas consecutivas.

`transversal_bindings[].anchor_to[]` existe no schema desde a v1.52.0, o
`spec-reviewer` o cobra com severidade `high`, e o motor tinha **zero
ocorrencias** dele: as ancoras declaradas aqui **nunca viravam aresta**.
Medido em duas rodadas: **5 -> 0** e **12 -> 0**.

O agravante fecha o circulo: o §5.12 do `spec-reviewer` manda *"nunca varrer
`core/` a mao — use o grafo"*. Sem estas arestas, o grafo nao tem a informacao,
e a instrucao fica **inexecutavel**.

`harness_refs` cobre a Lente 21, primaria de toda fatia estocastica, que era
ancorada em `nfr_refs` **por aproximacao**.

`lens_decisions` + `decision_refs` cobrem a v1.140.0: o canal que faltava para a
decisao TRANSVERSAL de lente. O ADR carregava id em todo hop; o eixo de DAG
parava na lente, porque a spec ancora uma **secao** e a secao nao carrega o
`axis_id`. Medido em v1.139.0: `axis_id` com **zero** ocorrencias em toda a
camada SDD.

O sub-bloco e MAPA NOMEADO por desenho — a unica sub-estrutura em forma de lista
(`empirical[]`) nunca produziu aresta, apesar de a documentacao prometer.

`frontend_profile` cobre a v1.144.0: o `anchor_to[]` dele nunca virou aresta.
O bloco carrega os DOIS formatos que a convencao historica admite — um **path**
(`core/art-direction/pages/fixture-landing.md`, que vira aresta) e um **slug nu**
de lente (`lens-06-ui-macro`, que **nao** vira, por exclusao declarada: slug nu
nao e enderecavel e emitiria `broken` por construcao; a lente tem canal proprio e
tipado em `anchor_refs.{family}[]`). E `navigation_transformation` e PROSA no
mesmo bloco: um leitor guloso a transformaria em alvo, e a contraprova protege
contra isso, como ja se faz em `p0_measures_lifted` e `obligations_lifted`.
