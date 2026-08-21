---
core_artifact_id: ad-fixture-landing
type: core_artifact
core_kind: freeform
archetype: L
created_at: "2026-05-20T10:00:00+00:00"
last_updated_at: "2026-05-20T10:00:00+00:00"
briefing_version_at_creation: "0.11.0"
briefing_version_at_last_update: "0.11.0"
pointed_from_briefing: false
pointed_from_anchors: []
canonical_topic: art-direction
---

# Landing (fixture de art-direction)

Alvo da aresta que o `frontend_profile.anchor_to[]` **nunca produziu** ate a
v1.143.0.

`frontend_profile` tinha **zero ocorrencias em `hooks/`**: o campo existia no
schema desde a v1.51.0, o `spec-reviewer` §5.11 cobrava a fidelidade contra a
art-direction canonizada, e o motor nao lia o bloco. E o mesmo **R1** ja curado
em `transversal_bindings` (medido 5->0 e 12->0), sobrevivendo intacto no campo
vizinho.

Sem esta aresta, a pergunta *"que fatias reivindicaram esta pagina?"* nao tem
rota no grafo — e e a pergunta de que o `surface_coverage` precisa para ter
denominador. Um contador sem ela reportaria **zero em qualquer projeto, para
sempre**, e um zero de instrumento e indistinguivel de um zero de saude.
