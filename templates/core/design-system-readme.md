---
core_artifact_id: "design-system-readme"
canonical_topic: "design_system"
ds_doc_kind: "readme"
binding_status: "derived_consolidation"
pointed_from_briefing: false
derived_from:
  - source: "core/brand/03-brand-decisions.md"
    version: "{version-ou-hash}"
  - source: "core/art-direction/"
    version: "{version-ou-hash}"
  - source: "core/wireframes/"
    version: "{version-ou-hash}"
graph_run_id: "{run_id}"
generated_at: "{ISO-8601}"
regenerable: true
---

# Design System — {Nome do Projeto}

> **Artefato DERIVADO (v1.52.0+).** Esta pasta e uma **consolidacao** das fontes de design ja canonizadas — `core/brand/`, `core/art-direction/`, `core/wireframes/`. Serve como **referencia portavel** do design system para fora do desenvolvimento deste app (outros ecossistemas/ferramentas que consomem a identidade). NAO e fonte da verdade: a divisao brand -> art-direction -> lens-07 permanece a verdade de trabalho; isto e projecao regeneravel. Nunca editar a mao — editar a fonte e re-derivar via `/design consolidate`.

## Proveniencia

Consolidado das fontes abaixo (versoes no frontmatter `derived_from`):

- **`core/brand/03-brand-decisions.md`** — camada reference dos tokens (primitivos: cores, tipografia, espaco).
- **`core/art-direction/`** — camadas semantic/component dos tokens (por secao), element keys, linguagem de motion, paradigmas de pagina.
- **`core/wireframes/`** — inventario de paginas/telas.
- **`gates/stack/adr-{id}.md`** (so apos `--refresh` pos-Stack-Gate) — a ferramenta concreta de DTCG/tokens decidida na Lente 7 Fase 2.

## Conteudo

| Doc | O que consolida |
|---|---|
| `tokens.md` | As 3 camadas DTCG (reference + semantic + component) reunidas como bloco JSON |
| `element-inventory.md` | Todo element key de `_element-keys.md` |
| `motion-summary.md` | Sintese da linguagem de motion de `_motion-language.md` |
| `shells-paradigms.md` | Shells de interface + paradigmas de pagina por rota |
| `asset-inventory.md` | Ativos de imagem + proveniencia |
| `lexicon-pointers.md` | Ponteiros ao lexico canonico multilingue de `core/product-defense/` |

## Como regenerar

Rodar `/design consolidate` (deriva das fontes canonizadas correntes) ou `/design consolidate --refresh` (re-deriva pos-Stack-Gate, nomeando a ferramenta concreta de tokens). Staleness (fonte mudou apos a ultima consolidacao) e esperada ate a proxima consolidacao — o artefato e projecao, nao contrato vivo.
