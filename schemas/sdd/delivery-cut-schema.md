# Schema: Recorte de Entrega

**Tipo:** Schema de saida estruturada
**Consumidores:** sdd-slice agent, skill /spec
**Fase:** SDD (secao 2 do Pipeline SDD)
**Referencia canonica:** _core/SDD_PIPELINE.md
**Resolucao de ancoras:** `_core/ANCHOR_RESOLUTION_PROTOCOL.md` (formato de path-ancora, fallback esparso branch->trunk, status valid/stale/broken, EdgeType derivado de cada familia `*_refs[]`)
**Catalogo canonico de EdgeType:** `schemas/_graph/edge-schema.md` (Secao "Catalogo de Tipos") — fonte unica para todos os valores aceitos em `manual_edges[].type`.

---

## Estrutura

```yaml
---
id: "delivery-{sequential-id}"
schema_version: "1.0"
project_slug: "{project-slug}"
subsystem: string                 # subsistema alvo
date: "{ISO-8601}"
status: draft | approved | in_progress | delivered

# Active Track (canon: _core/ACTIVE_TRACK_RESOLUTION.md)
active_track:
  type: trunk | branch
  branch_slug: string | null      # preenchido quando type=branch

branch_ref: null | string         # DEPRECATED em favor de active_track acima; mantido para retrocompat.
                                  # Quando active_track.type=branch, branch_ref espelha active_track.branch_slug.

# Particao P18 (v1.2.0+) — escopo de aplicacao do recorte
applications_in_scope:              # OBRIGATORIO em v1.2.0+. Em modo trunk: herda de metadata.applications. Em modo branch: herda estritamente de branch-manifest.intent.applications_in_scope. Slice-specs derivadas devem ser SUBCONJUNTO deste escopo.
  backend: []                       # service-ids que este recorte toca em backend
  frontend: []                      # client-ids que este recorte toca em frontend
  services: []                      # worker-ids que este recorte toca em services

# 4 propriedades obrigatorias do recorte (canon: _core/SDD_PIPELINE.md secao 2)
mandatory_properties:
  executable: true                # recorte gera fatias verificaveis (cada slice-spec descendente e executavel)
  complete: true                  # subsystem_ref + bounded_contexts + non_goals cobrem o recorte sem ambiguidade
  decoupled: true                 # anchor_refs tipados — recorte nao depende de detalhes de implementacao
  stable: true                    # quality_metrics.anchor_stability >= 0.9 e quality_metrics.anchor_completeness >= 0.8

quality_metrics:
  anchor_completeness: float      # 0.0 a 1.0 — existe referencia para cada decisao?
  anchor_stability: float         # 0.0 a 1.0 — IDs de ancora ainda validos?

# Frontmatter Padrao do Grafo (referenciar schemas/_graph/edge-schema.md + schemas/_graph/graph-snapshot-schema.md)
sources:                          # artefatos do Brain consultados para definir o recorte (alimenta edges derived_from)
  - path: string                  # path relativo ao Brain root
    type: substrate | lens | adr | briefing | other
    description: string
consumers: []                     # back-filled pelo brain-map — quem consome este recorte (slice-spec, impl-plan, tasks)
manual_edges: []                  # edges declaradas explicitamente fora de sources/anchor_refs
# Cada manual_edge:
#   - to: string
#     type: <EdgeType do catalogo canonico — schemas/_graph/edge-schema.md, Secao "Catalogo de Tipos">
#     rationale: string
#     target_section: string | null

# Evidence (P16 — graph-first universal, v1.2.0+)
# Materializa o run_id do snapshot do grafo consultado durante a producao deste recorte.
# Permite ao spec-reviewer auditar leitura parcial (P19) e detectar producao sobre snapshot stale.
evidence:
  graph_snapshot:
    run_id: string                # run_id de _graph/index.yaml consultado (ULID|UUID)
    consulted_at: string          # ISO-8601 do momento da consulta
    stale_at_read: boolean        # true se /brain-map check reportou diff e usuario optou prosseguir
---
```

> **Nota sobre o grafo.** Entradas de `anchor_refs` (Secao "Corpo do Recorte" abaixo) sao convertidas pelo `brain-map` em edges tipados. `sources` alimenta `derived_from`. `manual_edges` cobre relacoes nao derivaveis. `consumers` e back-filled — nao preencher manualmente.

## Corpo do Recorte

```yaml
delivery_cut:
  name: string                    # nome da entrega
  description: string             # descricao do que e entregue
  scope_statement: string         # o que esta dentro do escopo
  non_goals: string[]             # o que NAO esta no escopo (explicito)
  subsystem_ref: string           # referencia ao subsistema no substrato
  bounded_contexts_involved: string[]  # BCs envolvidos

  dependencies:
    upstream_deliveries: string[]  # delivery-{id} que devem estar entregues antes
    external_dependencies: string[]  # dependencias externas
```

### Anchor Refs Tipados

> **`anchor_refs` e chave de PRIMEIRO NIVEL, nunca aninhada sob `delivery_cut:`.** Identica, na forma e na indentacao, a `schemas/sdd/slice-spec-schema.md` (Secao 2) — os dois schemas irmaos escrevem a mesma estrutura no mesmo lugar. Todas as 10 familias canonicas mapeiam 1:1 a um EdgeType do catalogo (`schemas/_graph/edge-schema.md` — Secao "Catalogo de Tipos"). Familias nao usadas ficam vazias, nao omitidas. Paths sao **relativos ao Brain root** (sem prefixo `{slug}-brain/`).

```yaml
anchor_refs:
  domain_refs:                    # -> EdgeType domain_ref
    - path: string                # ex: modeling/wave-2/lens-01-domain.md#secao
      what: string                # o que e referenciado
  behavior_refs:                  # -> EdgeType behavior_ref
    - path: string                # ex: modeling/wave-2/lens-04-behavior.md#cenario
      what: string
  event_refs:                     # -> EdgeType event_ref
    - path: string                # ex: modeling/wave-2/lens-11-events.md#evento
      what: string
  data_refs:                      # -> EdgeType data_ref
    - path: string                # ex: modeling/wave-3/lens-03-data.md#entidade
      what: string
  nfr_refs:                       # -> EdgeType nfr_ref
    - path: string                # ex: modeling/wave-0/lens-02-requirements.md#nfr
      what: string
  contract_refs:                  # -> EdgeType contract_ref
    - path: string                # ex: sdd/contracts/{id}.md
      what: string
  adr_refs:                       # -> EdgeType adr_ref
    - path: string                # ex: gates/architecture/adr-{id}.md
      what: string
  component_refs:                 # -> EdgeType component_ref
    - path: string                # ex: modeling/wave-5/lens-07-components.md#componente
      what: string
  privacy_refs:                   # -> EdgeType privacy_ref
    - path: string | null         # ex: modeling/wave-1/lens-28-privacy.md#secao
      what: string | null
  threat_refs:                    # -> EdgeType threat_ref
    - path: string | null         # ex: modeling/wave-1/lens-16-risks.md#threat
      what: string | null
  invariant_refs:                 # -> EdgeType invariant_ref (v0.10.0+)
    - path: string                # ex: sdd/specs/{outra-spec}.md#invariant-{id} ou modeling/wave-2/lens-01-domain.md#invariante-{id}
      what: string                # invariante consumida por este recorte (cross-delivery ou de modelagem)
  slo_refs:                       # -> EdgeType slo_ref (v0.10.0+)
    - path: string                # ex: sdd/specs/{outra-spec}.md#slo-{id} ou modeling/wave-0/lens-02-requirements.md#slo-{id}
      what: string                # SLO consumido por este recorte (cross-delivery ou de modelagem)
```

> **Por que esta secao existe separada (v1.110.0).** Ate a v1.109.0 este bloco vivia **dentro** de `delivery_cut:`, com dois niveis de indentacao a mais. O motor le `anchor_refs` na indentacao ZERO (`_nested_list_of_maps(fm_text, "anchor_refs", familia)` em `hooks/brain_rebuild.py`): aninhado sob `delivery_cut:`, ele **nao existe**. Medido em fixture identica variando so a indentacao: **topo -> 2 arestas; aninhado -> 0 arestas.** Num recorte real de 18 ancoras, eram **18 de 18 perdidas, sem um unico aviso** — o recorte passava em toda validacao, declarava `decoupled: true` porque os `anchor_refs` estavam la, e o grafo nunca via nenhum. O schema irmao (`slice-spec`) sempre esteve certo; a divergencia entre os dois nunca foi conferida por nada, porque **nenhum verificador compara dois schemas irmaos entre si**.

---

## Regras de Validacao

1. **As 4 propriedades obrigatorias canon** (`_core/SDD_PIPELINE.md` secao 2) devem estar `true` em `mandatory_properties`. Qualquer `false` ou ausente bloqueia aprovacao do recorte.
2. Toda referencia em `anchor_refs` deve apontar para artefato existente — referencia a artefato inexistente e condicao de bloqueio.
3. `quality_metrics.anchor_completeness` >= 0.8 para aprovacao (decorrencia de `complete`).
4. `quality_metrics.anchor_stability` >= 0.9 para aprovacao (decorrencia de `stable` — IDs nao quebraram).
5. `non_goals` nunca pode estar vazio — toda entrega tem limites explicitos (decorrencia de `complete`).
6. O `subsystem_ref` deve existir no `substrate.subsystem_map`.
7. Fatias que tocam PII devem ter `privacy_refs` preenchido.
8. Fatias que tocam seguranca devem ter `threat_refs` preenchido.
9. **Evidence graph_snapshot obrigatorio (P16, v1.2.0+).** Todo recorte gravado DEVE declarar `evidence.graph_snapshot.run_id` apontando para o `run_id` de `_graph/index.yaml` consultado pela skill produtora antes do write. `consulted_at` deve refletir o momento da consulta. `stale_at_read: true` quando o usuario optou prosseguir apos `/brain-map check` reportar diff. Recorte sem `evidence.graph_snapshot.run_id` e bloqueado pelo spec-reviewer (categoria `graph_evidence_missing`, severidade `critical`); com `stale_at_read: true` recebe finding `produced_against_stale_snapshot` (severidade `high`, nao bloqueante — auditavel).
