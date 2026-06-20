---
description: "Cria/atualiza definicao em _strategic/{slug-mapping}/_definitions/{termo}.md sibling de core/ no repo root (v1.20.0+) — agente strategic-definer consulta glossario canonico do plugin, taxonomia de abstracao, briefing do projeto e outras definicoes do mapping, propoe definicao densa (1-3 paragrafos) com referencia bibliografica quando aplicavel. Human-gate leve. Atualiza secao 'Definicoes ancoradas' do README do mapping automaticamente. Idempotente — se termo ja existe, oferece update ou skip."
argument-hint: "<slug-mapping> <termo> [--source '<referencia>'] [--aliases '<a1>,<a2>']"
non_user_invocable: false
protocol_skill_role: public_invocable
allowed-tools:
  - Read
  - Write
  - Edit
  - Glob
  - Grep
---

# /strategic-def — Definicao em `_strategic/{slug-mapping}/_definitions/` (sibling de `core/`)

## Contexto

Strategic Mapping (criado via `/strategic-map`) invoca termos nao-triviais que precisam de ancoragem auditavel. Esta skill cria/atualiza arquivos atomicos em `_definitions/` — mini-glossario interno do mapping.

**Por que ancorar?** Termos como "Total Addressable Market", "Strangler Fig", "Headless Compound Component", "Bounded Context" tem semantica precisa no mercado. Mapping que usa sem definicao gera drift epistemologico — operador re-explica em cada arquivo, divergencias acumulam.

**Por que arquivos atomicos?** Cada definicao com arquivo proprio permite:
- Cross-reference no mapping (`[Total Addressable Market](_definitions/total-addressable-market.md)`).
- Edicao isolada sem tocar conteudo analitico.
- Auditoria fluida (lista alfabetica no README).
- Reaproveitamento em outros mappings via copy (com atribuicao).

## Argumentos

### Forma 1 — Criacao basica

```bash
/strategic-def <slug-mapping> <termo>
```

Exemplos:

```bash
/strategic-def competitive-landscape "Total Addressable Market"
/strategic-def stack-options "Strangler Fig Pattern"
/strategic-def segmentation-matrix "Jobs-To-Be-Done"
/strategic-def compliance-map "GDPR Article 6"
```

Agente:
1. Slug-ifica o termo (`Total Addressable Market` -> `total-addressable-market`).
2. Consulta glossario canonico do plugin, taxonomia de abstracao, briefing e outras definicoes ja capturadas no mapping.
3. Detecta dominio heuristico (`strategy`, `architecture`, `data`, `ux`, `process`, `market`, `compliance`, `project_local`).
4. Propoe definicao densa (1-3 paragrafos) com fonte detectada ou explicita.

### Forma 2 — Com fonte explicita

```bash
/strategic-def <slug-mapping> <termo> --source "<referencia>"
```

Exemplos:

```bash
/strategic-def competitive-landscape "Total Addressable Market" --source "Christensen, The Innovator's Solution (2003)"
/strategic-def stack-options "Strangler Fig Pattern" --source "Martin Fowler — martinfowler.com/bliki/StranglerFigApplication.html"
```

Override prioritario — usa referencia explicita do operador como `source` no frontmatter.

### Forma 3 — Com aliases

```bash
/strategic-def <slug-mapping> <termo> --aliases "<a1>,<a2>"
```

Exemplos:

```bash
/strategic-def competitive-landscape "Total Addressable Market" --aliases "TAM,Mercado Total Enderecavel"
/strategic-def stack-options "Strangler Fig Pattern" --aliases "Strangler Application,Encapsulamento Gradual"
```

Aliases listados no frontmatter — utilizados para busca + cross-reference fuzzy.

### Forma 4 — Combinacao

```bash
/strategic-def competitive-landscape "TAM" --source "Wikipedia: Total Addressable Market" --aliases "Total Addressable Market,Total Available Market"
```

## Comportamento

1. **Validacao do mapping alvo** (`_strategic/<slug-mapping>/` existe?). v1.20.0+ valida no path canonico `_strategic/<slug-mapping>/` (sibling de `core/`); SM em path legado `core/_strategic/<slug-mapping>/` (v1.19.0) ou `core/<slug-mapping>/` (pre-v1.19.0) emite warning + sugere `/migrate-project`.
2. **Brain Root Resolution** + **Active Track Gating** (somente trunk).
3. **Slug-ificacao do termo** (regras canonicas: lowercase + ASCII + hifens).
4. **Idempotencia:** verifica se `_strategic/<slug-mapping>/_definitions/<termo-slug>.md` ja existe. Se sim, oferece `update` ou `skip`.
5. **Consulta a fontes canonicas:**
   - Glossario canonico do plugin (`_core/PRODUCT_TAXONOMY_GLOSSARY.md`).
   - Taxonomia de abstracao (`_core/ABSTRACTION/core/TAXONOMY.md`).
   - Briefing do projeto (`{slug}-brain/briefing/briefing.md` ou cs).
   - Outras definicoes ja capturadas no mapping.
   - `--source` operador (override prioritario).
6. **Geracao da proposta** (termo + slug + aliases + dominio + fonte + 1-3 paragrafos densos + cross-references).
7. **Human-gate explicito** com formato compacto.
8. **Criacao do arquivo** via `Write` (hook injeta header canonico).
9. **Atualizacao do README** do mapping (secao "Definicoes ancoradas", lista em ordem alfabetica).
10. **Confirmacao + proximos passos.**

## Estrutura do arquivo criado

```markdown
---
core_artifact_id: <auto>
canonical_topic: strategic_mapping
term: <termo>
term_slug: <termo-slug>
aliases: [<alias-1>, <alias-2>]
domain: <strategy | architecture | data | ux | process | market | compliance | project_local>
source: <fonte-canonica-ou-flag-ou-project_local>
created_at: <auto>
last_updated_at: <auto>
---

# <termo>

> **Aliases:** <alias-1>, <alias-2>
> **Dominio:** <dominio>
> **Fonte:** <fonte>

<paragrafo-1: definicao formal densa>

<paragrafo-2 (opcional): contexto/limites de aplicacao>

<paragrafo-3 (opcional): relacao com outros termos do mapping>

## Cross-references

- [<outra-definicao>](<outra-definicao-slug>.md)
- ../<tema-do-mapping>/<arquivo>.md (uso no mapping)
```

## Cross-references automaticas

Agente detecta outros termos ja definidos em `_definitions/` que aparecem na nova definicao e cria cross-references reciprocas:

- Nova definicao referencia `Bounded Context` -> link automatico para `_definitions/bounded-context.md`.
- Edicao da definicao existente `Bounded Context` -> adicionar referencia reversa em "Cross-references" se ainda nao existe.

## Atualizacao do README do mapping

Apos criar/atualizar arquivo em `_definitions/`, skill edita `_strategic/<slug-mapping>/README.md`:

```markdown
## Definicoes ancoradas

- [Bounded Context](_definitions/bounded-context.md) — architecture
- [Jobs-To-Be-Done](_definitions/jobs-to-be-done.md) — strategy
- [Total Addressable Market](_definitions/total-addressable-market.md) — market
```

Lista em ordem alfabetica. Mantem o README como mapa navegavel do vocabulario controlado do mapping.

## Idempotencia detalhada

Se `_strategic/<slug-mapping>/_definitions/<termo-slug>.md` ja existe:

```
Definicao ja existe: <termo>

Conteudo atual:
  <paragrafo-1>
  <paragrafo-2>

Acoes:
  - update: re-propor definicao mantendo conteudo atual como base
  - skip: nao tocar

Acao? [update/skip]
```

- `update`: agente le definicao atual + consulta fontes canonicas + propoe nova versao (operador compara via diff visual + aprova).
- `skip`: nao toca. Skill termina.

## Dominio heuristico

Agente detecta dominio do termo a partir de:

| Sinal | Dominio inferido |
|---|---|
| Termos taxonomicos DDD/CQRS/Event Sourcing | `architecture` |
| Termos market/competition/positioning | `market` |
| Termos UX/UI/IA/Component Pattern | `ux` |
| Termos Data/ETL/Pipeline/Schema | `data` |
| Termos Compliance/Regulation/GDPR | `compliance` |
| Termos Process/Workflow/Methodology | `process` |
| Termos Product Strategy/JTBD/Three Horizons | `strategy` |
| Termos cunhados ad-hoc do projeto | `project_local` |

Operador pode override no human-gate.

## Quando NAO usar

- Para definir termo trivialmente conhecido (ex.: "JSON", "HTTP", "Markdown") — operador presume conhecimento basico.
- Para definir termo que nao aparece em nenhum arquivo do mapping — definicao orfa nao serve a ninguem.
- Para definir glossario do projeto inteiro — isso emerge organicamente no briefing via GDD.

## Quando usar

- Termo do mapping com semantica precisa que operador quer ancorar (ex.: "Headless Compound Component", "Strangler Fig", "Three Horizons").
- Termo cunhado ad-hoc do projeto que precisa de declaracao explicita para evitar drift.
- Termo com aliases comuns que precisam de resolucao canonica (ex.: "TAM" como alias de "Total Addressable Market").

## Referencias

- Protocolo canonico: `_core/STRATEGIC_MAPPING_PROTOCOL.md` (secao 6.2)
- Agente: `agents/transversal/strategic-definer.md`
- Skill criadora do mapping: `skills/strategic-map/SKILL.md` (`/strategic-map`)
- Schema da definicao: `schemas/strategic-mapping/strategic-definition-schema.md`
- Template: `templates/strategic-definition.md`
- Glossario canonico do plugin: `_core/PRODUCT_TAXONOMY_GLOSSARY.md`

## Versionamento

| Versao | Data | Mudancas |
|---|---|---|
| 1.2.0 | 2026-06-02 | Mudanca canonica em v1.20.0 do plugin: definicoes vivem em `_strategic/<slug-mapping>/_definitions/` sibling de `core/` no repo root. Separacao semantica de `core/` (que carrega contrato pre-canonical -> canonical de Empirical) — SM e camada paralela transversal. Descricao do frontmatter, titulo H1, validacao do mapping alvo, idempotencia e atualizacao README atualizados. Validacao detecta path legado v1.19.0 (`core/_strategic/<slug-mapping>/`) e pre-v1.19.0 (`core/<slug-mapping>/`); ambos emitem warning + sugerem `/migrate-project`. |
| 1.1.0 | 2026-05-31 | Mudanca canonica em v1.19.0 do plugin: definicoes vivem em `core/_strategic/<slug-mapping>/_definitions/` em vez de `core/<slug-mapping>/_definitions/` (historico — em v1.20.0 a pasta agregadora foi realocada para `_strategic/` sibling de `core/`). Validacao do mapping alvo atualiza para path canonico v1.19.0+; SM em path legado emite warning. README atualizado no path canonico. |
| 1.0.0 | 2026-05-29 | Skill introduzida em v1.17.0 do plugin. Cria/atualiza definicao em `_definitions/` com slug-ificacao canonica, consulta a 4 fontes (glossario plugin, taxonomia abstracao, briefing, outras definicoes), human-gate leve, atualizacao automatica do README do mapping. Cross-references automaticas. Idempotente. |
