# Schema: Mapa de Arquitetura do Brain

**Tipo:** Schema de saida estruturada
**Consumidores:** brain-map agent, todos os agentes (indice geral)
**Fase:** Transversal
**Localizacao:** {project-slug}-brain/AGENTS.md (canonical; CLAUDE.md e symlink, v1.29.0+)
**Schemas relacionados (grafo):** schemas/_graph/edge-schema.md, schemas/_graph/graph-snapshot-schema.md

---

## Estrutura

```yaml
---
id: brain-map
schema_version: "1.0"
project_slug: "{project-slug}"
last_updated: "{ISO-8601}"
total_artifacts: integer          # numero total de artefatos no Brain
graph_snapshot:                   # ponteiro para o snapshot do grafo materializado
  edges_path: "_graph/edges.yaml"
  index_path: "_graph/index.yaml"
  generator_run_id: "{ulid-or-uuid}"
  generated_at: "{ISO-8601}"
  edges_total: integer
  edges_by_status:
    valid: integer
    stale: integer
    broken: integer
---
```

## Corpo do Mapa

```markdown
# {project-slug}-brain

Mapa de arquitetura do Brain — indice geral de artefatos documentais e ponteiro para o grafo materializado.

## Status do Grafo

- Snapshot: `_graph/edges.yaml` (gerado em {generated_at} por brain-map run {generator_run_id})
- Edges totais: {edges_total}
- Edges por status: valid={N}, stale={N}, broken={N}
- Indice reverso: `_graph/index.yaml#reverse_index`
- Quebras: `_graph/index.yaml#brokenness_index` (consultar antes de avancar fases)

## Como navegar (para agentes)

- "Quem consome lens-04?" -> `_graph/index.yaml#reverse_index["modeling/wave-2/lens-04-behavior.md"]`.
- "O que esta spec ancora?" -> `_graph/index.yaml#forward_index[<spec-path>]`.
- "Quais ancoras estao quebradas?" -> `_graph/index.yaml#brokenness_index.broken[]`.
- "Quais artefatos sao orfaos?" -> `_graph/index.yaml#orphan_artifacts[]`.

## Arvore

{tree-completa-do-brain}

## Descricoes

### briefing/
- `briefing.md` — {descricao}

### modeling/
#### wave-0/
- `lens-24-positioning.md` — {descricao}
- `lens-02-requirements.md` — {descricao}
- `lens-15-opportunities.md` — {descricao}
{...para cada onda e lente existente}

### gates/
#### architecture/
- `adr-001.md` — {descricao}
{...para cada ADR}

### sdd/
- `substrate.md` — {descricao}
#### deliveries/{delivery-id}/
- `delivery-cut.md` — {descricao}
- `slice-spec.md` — {descricao}
{...}

### specs/
{...}

### evolution/
{...}

### operational/
{...}
```

---

## Regras de Validacao

1. Atualizado dinamicamente pelo brain-map agent a cada novo artefato.
2. Todo arquivo listado deve existir fisicamente — o mapa e verificavel.
3. Descricoes devem ser concisas (1 linha) e informativas.
4. A arvore reflete a estrutura real de pastas — sem entradas fantasma.
5. **graph_snapshot no frontmatter e obrigatorio** quando o Brain ja foi indexado pelo menos uma vez. Reflete o ultimo run do brain-map.
6. **A secao "Status do Grafo" e a porta de entrada de navegacao para agentes.** Toda alteracao no algoritmo do brain-map deve preservar essa contrato.
