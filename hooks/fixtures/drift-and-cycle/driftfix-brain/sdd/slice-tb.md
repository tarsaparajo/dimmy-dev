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
  # v1.154.0 — `empirical[]`, a rota de lift GENERICO que passou 96 releases
  # morta: a "cura" da v1.142.0 lia `item.get("anchor_to")` e `anchor_to`
  # estava fora do vocabulario do `_list_of_maps` — o parser descartava a
  # sub-chave, fragmentava a lista aninhada em itens-fantasma, e o laco
  # iterava sobre string vazia. As DUAS formas canonicas entram na fixture
  # porque cada uma quebrava por um caminho diferente.
  empirical:
    - topic: partner-discovery
      resolved_via: canonized
      anchor_to:
        - core/empirico/fixture-decisao.md
    - topic: wireframes
      anchor_to: [core/wireframes/fixture-checkout.md]
frontend_required: true
# v1.153.0 — o TERRITORIO da fatia. `user_surface` casou pelo territory_map;
# `persistence_schema` foi declarada a mao. As duas juntas provam que o
# denominador conta as DUAS rotas de evidence.
touches:
  - class: user_surface
    evidence: derived_from_territory_map
    paths:
      - driftfix-app/frontend/web/login/page.tsx
  - class: persistence_schema
    evidence: declared_by_author
    paths: []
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
# v1.154.0 — os blocos-irmaos do frontend_profile que NUNCA emitiram aresta
# (v1.21.0/v1.44.0/v1.54.0), todos cobrados por regra de schema com finding
# `high`. Cada `anchor_to` mistura path de `core/` (vira aresta) e slug nu de
# lente (exclusao declarada — canal proprio em `anchor_refs`). O
# `mock_outline` carrega SO o slug: e a contraprova de que a exclusao
# discrimina, e nao um emissor guloso transformando tudo em alvo.
evaluation_outline:
  eval_dimensions: [correctness]
  anchor_to:
    - lens-21-harness
    - core/wireframes/fixture-landing.md
mock_outline:
  strategy: deterministic_seed
  anchor_to:
    - lens-08-tests
devops_outline:
  rollback_note: "reverter a tag do fixture"
  anchor_to:
    - lens-25-release
    - core/devops/fixture-cd.md
content_profile:
  inventory_ref: null
  anchor_to: [lens-29-content, core/content/fixture-welcome.md]
sources:
  # v1.151.0 — o DESPACHO por `kind`, nas duas pontas.
  #
  # `kind: code` -> `implements`; o alvo nao e `.md`, cai em `exists_unindexed`
  # e por isso a aresta e valida sem mtime comparavel (nunca stale).
  - path: driftfix-app/backend/auth/session.go
    kind: code
    description: "fixture — o modulo que materializa os invariantes da fatia"
  # CONTRAPROVA na propria fixture: qualquer outro `kind` segue em `source`.
  # Sem esta linha, um despacho que devolvesse `implements` para TUDO passaria.
  # Alvo DELIBERADAMENTE nao usado por nenhuma outra ancora desta fatia: se
  # ele colidisse, o par (from,to) traria a aresta do outro tipo e a
  # contraprova mediria a rota errada — que foi o que aconteceu na primeira
  # tentativa, com `lens-01-domain.md` ja ancorado como `decision_ref`.
  - path: modeling/wave-5/lens-06-ui-macro.md
    kind: doc
    description: "fixture — a fonte documental continua produzindo `source`"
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
