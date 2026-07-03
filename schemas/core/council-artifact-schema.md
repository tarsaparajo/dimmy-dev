# Schema: Council Artifact (`core/{request-slug}/**` — overlay)

**Tipo:** Schema de overlay opcional sobre `core-artifact-schema.md` (NAO e canonical_topic dedicado)
**Skill protocolar:** `skills/council-archetypes/SKILL.md` (taxonomia canonica do Council)
**Consumidores:** `briefing-council` (materializador), `brain-map` (edges), `/canonize` (folder livre)
**Fase:** Transversal (principalmente briefing)
**Localizacao:** `{repo-root}/core/{request-slug}/**` (folder LIVRE por solicitacao, fora do Brain)
**Versao:** 1.0.0 (introduzido em v1.32.0 do plugin)

---

## Proposito e natureza (LEIA PRIMEIRO)

O Council **NAO e um canonical_topic dedicado** (como `harness_design`/`system_planes`/`security`). Ele materializa em **folders LIVRES** `core/{request-slug}/`, um por solicitacao, com **slug descritivo que NUNCA contem 'council'**. Cada arquivo `.md` sob a pasta e governado pelo **`schemas/core/core-artifact-schema.md` base** — o hook `brain_reverse_link_hook.py` injeta o header canonico de 9 campos automaticamente, com `canonical_topic` = o proprio slug da pasta (ex.: `product-copy`), **sem remap, sem edicao no hook**.

Este schema e apenas um **overlay documental** que declara as **convencoes internas** que o `briefing-council` aplica dentro dessas pastas livres — os `file_kind` esperados, a anatomia (entrega na raiz + `heuristics/`), e os campos opcionais de rastreio. E consumido pelo agente e por revisores; **nao muda o header canonico base** nem exige tratamento especial no hook ou no `/canonize`.

> **Consequencia:** um artefato do Council e canonizavel via `/canonize core/{request-slug}/` exatamente como qualquer tema livre de `core/`, sem tratamento especial de topic.

---

## Anatomia canonica da pasta

```
core/{request-slug}/                     # slug descritivo, SEM 'council'
├── AGENTS.md (+ CLAUDE.md -> AGENTS.md)  # SUBSTRATE_FILENAME_PROTOCOL — relacao raiz<->heuristics + regra bidirecional
├── {entrega}.md                          # A ENTREGA (1+ arquivos, na RAIZ)   -> file_kind: council_deliverable
└── heuristics/                           # nome PADRAO em ingles — a METODOLOGIA
    ├── AGENTS.md (+ CLAUDE.md -> AGENTS.md)
    ├── _council-archetype.md             # o arquetipo projetado             -> file_kind: council_archetype
    ├── persona-01-{nome}.md               # resposta pela lente da persona    -> file_kind: council_persona_lens
    ├── persona-02-{nome}.md
    ├── ...
    └── _panorama.md                       # panorama geral (visao integrada)  -> file_kind: council_panorama
```

- **Entrega na raiz; metodologia em `heuristics/`.** Invariante estrutural. A entrega e o que responde a solicitacao; a `heuristics/` e so a metodologia com que foi produzida.
- **`AGENTS.md` + `CLAUDE.md` symlink** em cada nivel (raiz + heuristics), conforme `_core/SUBSTRATE_FILENAME_PROTOCOL.md` (arquivo real `AGENTS.md`, symlink relativo `CLAUDE.md`, rotina `ensure-symlink` INV-3). O hook os trata como indice (skip da injecao de header core).

---

## Header canonico (herda o base, com `file_kind` de overlay)

O header e o **base de 9 campos** (`schemas/core/core-artifact-schema.md`). Este overlay adiciona **campos opcionais** de rastreio do Council:

```yaml
---
# ... 9 campos base (core_artifact_id, type: core_artifact, core_kind, created_at, last_updated_at,
#     briefing_version_at_creation, briefing_version_at_last_update, pointed_from_briefing,
#     pointed_from_anchors, canonical_topic = {request-slug}) ...

# Campos opcionais de overlay do Council (v1.32.0+):
file_kind: enum | null          # council_deliverable | council_archetype | council_persona_lens | council_panorama
council_entrypoint: enum | null # council | council_idea (fixo Good-Idea)
persona_name: string | null     # apenas em file_kind=council_persona_lens
persona_index: integer | null   # ordem da persona no arquetipo
persona_count: integer | null   # total de personas do arquetipo (declarado no _council-archetype.md)
delivery_refs: array[string] | null   # (no _panorama/archetype) paths dos arquivos de entrega na raiz
archetype_ref: string | null    # (nas personas/panorama) path para heuristics/_council-archetype.md
---
```

> `file_kind` e o discriminador de overlay; `core_kind` base continua sendo inferido pelo hook (tipicamente `freeform`). Os dois coexistem sem conflito.

### Catalogo de `file_kind`

| Valor | Onde vive | Semantica |
|-------|-----------|-----------|
| `council_deliverable` | raiz do request | a entrega efetiva (copy, decisao, veredito, naming, fluxo) |
| `council_archetype` | `heuristics/_council-archetype.md` | o motor: personas + metodologia + universo taxonomico + frameworks |
| `council_persona_lens` | `heuristics/persona-NN-{nome}.md` | a solicitacao vista pela lente de uma persona |
| `council_panorama` | `heuristics/_panorama.md` | a visao integrada adicional (convergencias/tensoes/ponto cego coletivo) |

---

## Regras de validacao (aplicaveis por revisores quando a pasta e canonizada)

| Regra | Severidade | Finding |
|-------|------------|---------|
| Pasta do request contem 'council' no nome | high | `council_slug_leaks_mechanism` |
| Entrega gravada dentro de `heuristics/` em vez da raiz | high | `council_deliverable_in_heuristics` |
| `heuristics/` ausente | high | `council_heuristics_missing` |
| `_council-archetype.md` ausente | critical | `council_archetype_missing` |
| `_panorama.md` ausente | medium | `council_panorama_missing` |
| Persona sem taxonomia canonica / frameworks ancora | medium | `council_persona_generic` |
| Arquetipo sem angulo adversarial | medium | `council_no_adversary` |
| `AGENTS.md` real ausente ou `CLAUDE.md` nao-symlink (fora de copy-mode) | high | `substrate_filename_violation` (Categoria V) |

---

## Edges materializados pelo grafo (`/brain-map rebuild`)

- `core_artifact` node por arquivo (namespace `core:`).
- `derived_from`: persona -> arquetipo; panorama -> personas; entrega -> panorama.
- `sibling_of`: entre personas do mesmo arquetipo.
- `empirical_anchor` (forward + reverse): apenas **apos** `/canonize core/{request-slug}/`.

---

## Referencias

- `schemas/core/core-artifact-schema.md` — schema base (header canonico de 9 campos).
- `skills/council-archetypes/SKILL.md` — taxonomia canonica do Council.
- `agents/briefing/briefing-council.md` — agente materializador.
- `templates/core/council-readme.md` + `templates/core/council-heuristics-readme.md` + `templates/core/council-persona.md` — templates.
- `_core/CORE_FOLDER_PROTOCOL.md` — folder livre + lifecycle.
- `_core/SUBSTRATE_FILENAME_PROTOCOL.md` — AGENTS.md real + CLAUDE.md symlink.
- `skills/canonize/SKILL.md` — canonizacao (folder livre, sem tratamento especial).
