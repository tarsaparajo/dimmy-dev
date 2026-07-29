---
core_artifact_id: cd-partner-payments-log
type: core_artifact
core_kind: decisions_log
created_at: "2026-06-10T08:00:00+00:00"
last_updated_at: "2026-07-05T08:00:00+00:00"
briefing_version_at_creation: "0.15.0"
briefing_version_at_last_update: "0.19.0"
pointed_from_briefing: true
pointed_from_anchors:
  - briefing/parts/03-payments.md#partner-payments-engine
  - btrack-brain/briefing/parts/03-payments.md#partner-payments-engine
  - briefing/branches/001-checkout/branch-briefing.md#apontamento-canonico
canonical_topic: partner-payments
---

# Partner Payments — Decisions Log (fixture)

Artefato empirico CANONIZADO com anchors **MISTOS** — o caso normal de um
substrato ja canonizado no trunk que uma branch reaponta (§4.8.1 item 3).

Tres coisas de proposito neste header:

1. **Rollup trunk-dominante.** Anchors de trunk + de branch coexistindo ->
   `track: trunk`, `branch_slug: null` no node e no `core_index[]`. O artefato e
   compartilhado; carimba-lo de `branch` esconderia o lado do trunk.
2. **Derivacao POR-ANCHOR no edge.** O edge do anchor de trunk compara contra
   `0.20.0` (1 minor a frente de `0.19.0` -> `medium`); o do anchor de branch
   compara contra `0.5.0` do branch-briefing (atras de `0.19.0` -> SEM drift).
   O rollup do node e mais grosseiro que o edge, e e assim que deve ser.
3. **Dois anchors, um edge.** O 1o e o 2o anchor sao a MESMA ancora em duas
   convencoes aceitas (com e sem o prefixo `{slug}-brain/`, normalizadas por
   `normalize_path_anchor`): colapsam num unico edge `empirical_anchor`. Por
   isso `incoming_anchors_count` e **2** (edges materializados pos-dedup) e nao
   3 (entradas declaradas no header) — ate v1.70.0 o contador vinha do `len()`
   cru e excedia o grafo.
