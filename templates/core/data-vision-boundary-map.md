---
core_artifact_id: "data-vision-boundary-map"
canonical_topic: "data_vision"
data_vision_doc_kind: "boundary_map"
domain_id: null
enrichment_status: "{fully_enriched | canonized}"
created_at: "{ISO-8601}"
last_updated_at: "2026-07-14T04:26:59+00:00"
briefing_version_at_creation: "{X.Y.Z}"
briefing_version_at_last_update: "0.3.0"
pointed_from_briefing: false
pointed_from_anchors: []
related_lenses: ["lens-03-data", "lens-26-analytics"]
canonical_description: "Contrato de fronteira: qual preocupacao de dados pertence a qual dono downstream — o antidoto anti-duplicacao."
---

# Mapa de Fronteiras de Dados (contrato anti-duplicacao)

> **Este e o contrato canonico** que impede `/data-vision` de re-materializar territorio de dono downstream. Cada preocupacao de dados tem UM dono; a data-vision decide a **postura/intencao**, o dono **materializa**. Consumido pelas lentes (para saber o que consumir) e pelos reviewers (para detectar sobreposicao).

## Quem owna o que

| Preocupacao de dados | Dono canonico | O que data-vision faz |
|----------------------|---------------|-----------------------|
| Substrato fisico (paradigma de banco, sharding, schema fisico, indexes, vector store fisico) | **Lente 3 (Data)** | Decide se ha plano analitico separado, retention/tiering intent, quais datasets sao produtos |
| Disciplina analitica concreta (tracking plan exato, metodo estatistico, plataforma, metric tree) | **Lente 26 (Analytics)** | Decide se ha tracking plan formal, North Star candidata, se ha experimentacao |
| Transporte de evento (outbox, CQRS, sagas, broker, delivery semantics) | **Lente 11 (Events) + system-planes** | Referencia (o stream analitico reusa o backbone); nao desenha transporte |
| Memoria de agente + RAG retrieval assembly | **harness Memory (dim.) + planes ⑥/⑬** | Referencia; owna so o dado de PRODUTO, nao a memoria cognitiva |
| Mecanica operacional de dados (migracao expand-contract, backup, restore, DR, seeding) | **devops D11 (data-lifecycle-operations)** | Decide a intencao de retencao/tiering; devops opera |
| Protecao/privacidade (RLS, tenant isolation, encryption, RTBF, residency, DSR, consent) | **security D1/D11 + Lente 28** | Referencia (PII-free por design nos eventos/corpora); nao owna os controles |
| Custo de storage / FinOps de dados | **Lente 19 (Cost)** | Sinaliza implicacao de custo (tiering, warehouse); nao modela unit economics |
| RAG mechanics (chunking, embedding refresh, golden-sets, eval) | **Lente 21 (Harness) + harness-production-protocol** | Owna so o angulo de proveniencia do dado de produto que alimenta o corpus |
| Base legal de retencao/tratamento | **Lente 28 (Privacy)** | Registra a intencao; a base legal e la |

## Regras do contrato

1. **Postura vs materializacao:** data-vision produz a *decisao/intencao*; o dono produz o *artefato*. Cada `{domain}.md` aponta seu(s) dono(s) downstream.
2. **Referencia, nunca re-owna:** um dominio de data-vision que toca protecao/privacidade/custo/RAG-mechanics/transporte APONTA o dono e registra so a consequencia de arquitetura de dados.
3. **Deteccao de sobreposicao:** reviewer que encontrar data-vision materializando territorio de dono downstream sinaliza (drift). O `_boundary-map.md` e a referencia.
