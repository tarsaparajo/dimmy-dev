# Brain — {project-slug}

**Mapa de navegacao do Brain.** Indice de artefatos documentais canonicos do projeto `{project-slug}`. Mantido pelo agente `brain-map` a cada `/brain-map rebuild`. Nao editar a mao — este arquivo e projecao do grafo materializado (`_graph/brain.db` -> `_graph/index.yaml`).

> `CLAUDE.md` neste diretorio e um symlink -> `AGENTS.md` (v1.29.0+ — substrate_filename_mode: symlink).

---

## Estado

| Campo | Valor |
|-------|-------|
| Slug | `{project-slug}` |
| Plugin | dimmy-dev v{plugin-version} |
| Fase atual | briefing |
| Track ativa | `trunk` |
| Briefing | v0.1.0 (vazio — aguardando `/ingest`) |
| Idioma primario | `{primary-bcp47}` |

---

## Entrada Canonica (Principio 16 — graph-first)

```yaml
graph_entry_points:
  edges:     "{project-slug}-brain/_graph/edges.yaml"
  index:     "{project-slug}-brain/_graph/index.yaml"
  db:        "{project-slug}-brain/_graph/brain.db"
  brain_map: "{project-slug}-brain/AGENTS.md"
```

---

## Estrutura do Brain

```
{project-slug}-brain/
├── metadata.yaml            # Lastro canonico: slug, repo, autor, active_track, product_locales
├── AGENTS.md                # Este arquivo — mapa de navegacao (CLAUDE.md symlink -> AGENTS.md)
├── briefing/
│   └── briefing.md          # Briefing trunk (vazio — aguardando /ingest)
├── modeling/                # 32 lentes em 9 ondas + phase-2 (vazio)
├── gates/                   # ADRs dos gates Architecture + Stack (vazio)
├── sdd/                     # Deliveries, plans, tasks (vazio)
├── specs/                   # Specs executaveis (vazio)
├── reviews/                 # wave-review + spec-review (vazio)
├── evolution/
│   └── bug-log.md           # Log de bugs (vazio)
├── roadmap/                 # Roadmap do projeto (vazio)
├── operational/logs/        # Logs operacionais (vazio)
└── _graph/                  # Grafo materializado (brain.db + edges.yaml + index.yaml)
```

> Esta arvore cresce conforme os agentes materializam artefatos. Pastas com `branches/.gitkeep` sao a pista paralela esparsa (Principio 11) — materializam pastas de branch numeradas (padrao NNN-slug, conforme `_core/BRANCH_FOLDER_NAMING.md`) quando o `evolving-router` ou `/track` cria a primeira branch.

---

## Proximos Passos

O Brain nasceu vazio. O caminho canonico:

1. `/ingest "{descricao do produto}"` — comeca a construir o briefing.
2. `/readiness` — verifica prontidao para a modelagem (Onda 0).
3. `/model` — avanca as ondas de modelagem.

Estado detalhado da pipeline: `/status`.
