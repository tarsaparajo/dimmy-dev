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
anchor_refs:
  harness_refs:
    - path: modeling/wave-2/lens-01-domain.md#partner-discovery-engine
      what: "fixture — a familia harness_refs, que ate a v1.114.0 nao existia"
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
