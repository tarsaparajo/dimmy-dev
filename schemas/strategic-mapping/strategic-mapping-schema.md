# Schema: Strategic Mapping

**Tipo:** Schema estrutural de saida + frontmatter canonico do README raiz
**Consumidores:** `strategic-mapper` agente (escreve README + subpastas tematicas + `_definitions/`), `strategic-abstraction-audit` skill (audita conformidade), `/plugin-coherence-check --full` (categoria `strategic_mapping_*` + Categoria Q `strategic_mapping_in_legacy_path` v1.19.0+ + Categoria Q `strategic_mapping_in_core_aggregator_path` v1.20.0+)
**Fase:** Plugin (capacidade canonica opt-in para `_strategic/{tema}/` sibling de `core/` no repo root)
**Versao do schema:** 1.2 (atualizado em v1.20.0 — pasta agregadora canonica realocada de `core/_strategic/` para `_strategic/` sibling de `core/`)

---

## Proposito

Define estrutura canonica de **Strategic Mapping (SM)** materializado em `_strategic/{slug-mapping}/` (v1.20.0+, sibling de `core/` no repo root). A partir de v1.20.0, todos os SMs vivem dentro da pasta agregadora canonica `_strategic/` (materializada lazy na primeira invocacao de `/strategic-map` ou `/strategic-def`), separada semanticamente de `core/`. SM e camada paralela transversal — nao herda contrato pre-canonical -> canonical de `core/`. Diferente do `core-artifact-schema.md` (que governa header canonico de qualquer artefato em `core/`), este schema governa:

1. **Estrutura tripartite obrigatoria:** README.md + subpastas tematicas + `_definitions/`.
2. **Frontmatter expandido do README.md raiz** (alem dos 9 campos canonicos do header — adiciona campos especificos de SM).
3. **Contrato de README de subpasta tematica.**
4. **Contrato de `_definitions/`** (estrutura reservada).

Princípio P1 (aprovacao humana) e honrado: criacao via `/strategic-map` com human-gate; auditoria via `strategic-abstraction-audit` reporta findings, nao corrige automaticamente.

---

## Estrutura canonica

### Camada 1 — Pasta raiz `{repo-root}/_strategic/{slug-mapping}/` (sibling de `core/`)

```
_strategic/<slug-mapping>/
├── README.md                       # Mapping raiz (obrigatorio)
├── <tema-1>/
│   ├── README.md                   # Sumario do tema (obrigatorio quando subpasta existe)
│   └── <sub-tema>.md               # Arquivos atomicos do tema (opcional)
├── <tema-2>/
│   ...
└── _definitions/                   # Pasta reservada (obrigatoria)
    ├── .gitkeep                    # Preserva pasta quando vazia
    └── <termo-slug>.md             # Arquivos atomicos de definicao (crescem via /strategic-def)
```

**Regras de validacao da estrutura:**

1. `_strategic/<slug-mapping>/README.md` **DEVE existir** (mapping sem README e bug).
2. `_strategic/<slug-mapping>/_definitions/` **DEVE existir** (mesmo vazia, com `.gitkeep`).
3. Subpastas tematicas sao **opcionais** (mapping trivial <8kB vive em README unico).
4. Cada subpasta tematica DEVE ter seu proprio `README.md` (sumario do tema).
5. Slug da subpasta tematica NUNCA pode ser `_definitions` (nome reservado).
6. Slug do mapping NUNCA pode ser `_strategic` (nome da pasta agregadora reservado em v1.20.0+).
7. Slug da subpasta tematica em kebab-case, max 50 chars.
8. **SM DEVE viver em `{repo-root}/_strategic/<slug>/` sibling de `core/` (path canonico v1.20.0+).** Esquemas legados detectados como drift:
   - SM em `{repo-root}/core/<slug>/` (raiz, esquema pre-v1.19.0): finding `strategic_mapping_in_legacy_path` severidade `high`. Acao: aplicar cadeia `migrations/v1.18.0-to-v1.19.0.md` + `migrations/v1.19.0-to-v1.20.0.md`.
   - SM em `{repo-root}/core/_strategic/<slug>/` (esquema v1.19.0): finding `strategic_mapping_in_core_aggregator_path` severidade `high`. Acao: aplicar `migrations/v1.19.0-to-v1.20.0.md`.
   Categorias Q do `/plugin-coherence-check`.

---

### Camada 2 — Frontmatter canonico do `README.md` raiz

Alem dos 9 campos do `core-artifact-schema.md` (injetados pelo hook PostToolUse), `README.md` raiz carrega campos especificos de SM:

```yaml
---
# Campos do core-artifact-schema.md (9 canonicos injetados pelo hook)
core_artifact_id: <auto-gerado>
core_kind: README
created_at: <ISO-8601>
last_updated_at: <ISO-8601>
briefing_version_at_creation: <v0.X.Y>
briefing_version_at_last_update: <v0.X.Y>
pointed_from_briefing: false   # default pre-canonical; true apos /canonize
pointed_from_anchors: []       # crescem apos canonizacao
canonical_topic: strategic_mapping   # DISTINGUE SM de empirical_proof / freeform

# Campos especificos do strategic-mapping-schema (NOVOS em v1.17.0)
sm_slug: <slug-mapping>
sm_estimated_density: trivial | medium | high
sm_themes:
  - slug: <tema-1>
    rationale: <por que este eixo>
    file_count: <integer>
  - slug: <tema-2>
    rationale: <...>
    file_count: <integer>
sm_definitions_count: <integer>   # contagem atual de arquivos em _definitions/
sm_audit_status: clean | minor_drift | structural_drift | critical_violation
sm_audit_last_run_at: <ISO-8601> | null
sm_audit_overridden: false       # true apos human-gate de override
sm_canonization_state: pre_canonical | canonical
sm_canonization_at: <ISO-8601> | null
---
```

**Regras de validacao do frontmatter:**

1. `canonical_topic: strategic_mapping` e **obrigatorio** — distingue de Empirical Canonical e freeform.
2. `sm_slug` DEVE bater com nome da pasta `_strategic/<slug>/`.
3. `sm_estimated_density` DEVE ser uma das 3 faixas canonicas (`trivial`, `medium`, `high`).
4. `sm_themes[]` DEVE listar todas as subpastas tematicas existentes (excluindo `_definitions/`).
5. Se mapping e trivial (sem subpastas), `sm_themes[]` pode ser vazio.
6. `sm_definitions_count` DEVE bater com contagem real de `.md` files em `_definitions/` (excluindo `.gitkeep`).
7. `sm_canonization_state: canonical` implica `pointed_from_briefing: true` e `pointed_from_anchors[]` nao-vazio.

---

### Camada 3 — Corpo canonico do `README.md` raiz

Apos frontmatter, README contem secoes canonicas em ordem:

```markdown
# Strategic Mapping — <Titulo Descritivo do Mapping>

> **Slug:** <slug-mapping>
> **Densidade:** <trivial | medium | high>
> **Estado:** <pre-canonical | canonical>

## Sumario executivo

<1-3 paragrafos densos: o que e o mapping, por que existe, decisao(oes) que sustenta>

## Estrutura do mapping

| Tema | Responsabilidade | Arquivos |
|---|---|---|
| [<tema-1>](<tema-1>/) | <responsabilidade> | <N arquivos> |
| [<tema-2>](<tema-2>/) | <responsabilidade> | <N arquivos> |
...

## Definicoes ancoradas

<lista alfabetica de definicoes em _definitions/>

- [<Termo Principal>](_definitions/<termo-slug>.md) — <dominio>
- [<Outro Termo>](_definitions/<outro-termo-slug>.md) — <dominio>
...

## Status atual

- **Estado de canonizacao:** <pre-canonical | canonical>
- **Ultima auditoria:** <ISO-8601 | nunca>
- **Resultado da auditoria:** <clean | minor_drift | structural_drift | critical_violation>
- **Drift conhecido:** <descricao livre ou "nenhum">

## Cross-references

- **Briefing apontador:** <path do briefing quando canonical | null>
- **Outras pastas core/ relacionadas:** <lista>
- **ADRs relacionados:** <lista>
- **Modelagens de lente relacionadas:** <lista>

## Decisoes sustentadas pelo mapping

<paragrafo descritivo: quais decisoes do projeto este mapping informa>
```

**Regras de validacao do corpo:**

1. Secoes na ordem listada (operador pode pular secoes nao aplicaveis em estado pre-canonical).
2. Sumario executivo em **paragrafos densos**, NAO bullets soltos (invariante 2).
3. Tabela "Estrutura do mapping" DEVE listar todas as subpastas tematicas (mapping trivial sem subpastas pode pular a tabela ou colocar nota explicita).
4. "Definicoes ancoradas" em ordem alfabetica.
5. "Cross-references" obrigatoria em estado canonical; opcional em pre-canonical.

---

### Camada 4 — README de subpasta tematica

`_strategic/<slug>/<tema>/README.md` segue contrato similar mas escopado:

```yaml
---
core_artifact_id: <auto>
core_kind: README
created_at: <ISO-8601>
last_updated_at: <ISO-8601>
briefing_version_at_creation: <v0.X.Y>
briefing_version_at_last_update: <v0.X.Y>
pointed_from_briefing: false
pointed_from_anchors: []
canonical_topic: strategic_mapping

sm_theme_slug: <tema-slug>
sm_theme_parent: _strategic/<slug-mapping>/
sm_theme_files:
  - <sub-tema-1>.md
  - <sub-tema-2>.md
sm_theme_density_kb: <integer>
---

# <Titulo Descritivo do Tema>

> **Parte do mapping:** [<slug-mapping>](..)

## Sumario do tema

<1-2 paragrafos densos descrevendo o eixo de decomposicao>

## Conteudo

<seja analise principal direta (mapping medium com 1 arquivo) seja indice dos sub-arquivos (mapping high)>
```

**Regras:**

1. `sm_theme_parent` DEVE apontar para a pasta raiz do mapping.
2. Em mapping medium (1-2 arquivos por subpasta), README pode ja conter analise principal.
3. Em mapping high (3+ arquivos por subpasta), README e indice navegacional.

---

### Camada 5 — `_definitions/` (estrutura reservada)

```
_definitions/
├── .gitkeep                # Sempre presente (preserva pasta vazia em git)
├── <termo-slug>.md         # 0 ou mais arquivos atomicos
```

Conteudo dos arquivos `.md` governado por **schema separado** `schemas/strategic-mapping/strategic-definition-schema.md`.

**Regras de validacao da pasta:**

1. `.gitkeep` SEMPRE presente (mesmo com arquivos `.md` ja criados — preserva contrato canonico).
2. Subpastas dentro de `_definitions/` NAO sao permitidas em v1.17.0 (estrutura flat).
3. Arquivos com nome reservado `.gitkeep` nao contam para `sm_definitions_count`.
4. Nome de arquivo em kebab-case + `.md` — bater com `term_slug` no frontmatter (invariante de identidade).

---

## Validacoes de schema (consumidas por `/plugin-coherence-check --full` futura)

### Categoria proposta — `strategic_mapping_*`

1. **`strategic_mapping_missing_readme`** (severidade `critical`): `_strategic/<slug>/` existe sem `README.md`.
2. **`strategic_mapping_missing_definitions`** (severidade `high`): `_strategic/<slug>/` existe sem `_definitions/` (mesmo `.gitkeep`).
3. **`strategic_mapping_reserved_slug_used`** (severidade `critical`): subpasta tematica com nome `_definitions`, OU slug do mapping igual a `_strategic` (v1.20.0+ — pasta agregadora sibling de `core/` no repo root).
4. **`strategic_mapping_frontmatter_drift`** (severidade `medium`): campos `sm_*` do frontmatter divergentes da estrutura real (ex.: `sm_themes[]` lista tema que nao existe na pasta).
5. **`strategic_mapping_canonical_topic_missing`** (severidade `high`): README raiz sem `canonical_topic: strategic_mapping`.
6. **`strategic_mapping_definitions_count_mismatch`** (severidade `low`): `sm_definitions_count` divergente da contagem real.
7. **`strategic_mapping_pre_canonical_in_briefing`** (severidade `medium`): mapping com `pointed_from_briefing: false` mas referenciado em briefing canonico (inconsistencia).
8. **`strategic_mapping_in_legacy_path`** (severidade `high`, v1.19.0+): SM detectado em `core/<slug>/` (raiz, esquema pre-v1.19.0) em vez do path canonico atual `_strategic/<slug>/`. Acao: aplicar cadeia `migrations/v1.18.0-to-v1.19.0.md` + `migrations/v1.19.0-to-v1.20.0.md`. Categoria Q do `/plugin-coherence-check`.
9. **`strategic_mapping_in_core_aggregator_path`** (severidade `high`, v1.20.0+): SM detectado em `core/_strategic/<slug>/` (esquema v1.19.0) em vez do path canonico atual `_strategic/<slug>/` sibling de `core/`. Acao: aplicar `migrations/v1.19.0-to-v1.20.0.md`. Categoria Q do `/plugin-coherence-check`.

(Categoria parcial — `strategic_mapping_in_legacy_path` e `strategic_mapping_in_core_aggregator_path` ja implementados; demais reservados para release futura.)

---

## Relacao com schemas vizinhos

| Schema | Relacao |
|---|---|
| `schemas/core/core-artifact-schema.md` | Base — define os 9 campos canonicos do header injetados pelo hook. SM expande com campos `sm_*`. |
| `schemas/core/empirical-archetype-schema.md` | Paralelo — Empirical Canonical usa 6 campos opcionais (`archetype`, `silence_canonization_alert`, etc.) distintos dos `sm_*`. Coexistencia via `canonical_topic`. |
| `schemas/strategic-mapping/strategic-definition-schema.md` | Filho — governa arquivos em `_definitions/{termo}.md`. |
| `schemas/strategic-mapping/strategic-abstraction-audit-schema.md` | Auditoria — define output da skill `strategic-abstraction-audit`. |

---

## Exemplo canonico (mapping medium)

```
_strategic/competitive-landscape/
├── README.md                                  # Mapping raiz (sm_estimated_density: medium)
├── direct/
│   └── README.md                              # Sumario + analise dos 4 concorrentes diretos
├── adjacent/
│   └── README.md                              # Sumario + 2 concorrentes adjacentes
├── substitutes/
│   └── README.md                              # Sumario + 3 substitutos
├── non-consumption/
│   └── README.md                              # Sumario + analise de mercado nao-consumidor
└── _definitions/
    ├── .gitkeep
    ├── total-addressable-market.md
    ├── beachhead-market.md
    ├── crossing-the-chasm.md
    ├── jobs-to-be-done.md
    └── three-horizons.md
```

Frontmatter do README raiz:

```yaml
---
core_artifact_id: 01J8...
core_kind: README
created_at: "2026-05-29T14:32:11Z"
last_updated_at: "2026-05-29T14:32:11Z"
briefing_version_at_creation: "0.12.0"
briefing_version_at_last_update: "0.12.0"
pointed_from_briefing: false
pointed_from_anchors: []
canonical_topic: strategic_mapping

sm_slug: competitive-landscape
sm_estimated_density: medium
sm_themes:
  - slug: direct
    rationale: concorrentes B2B com proposta de valor sobreposta
    file_count: 1
  - slug: adjacent
    rationale: concorrentes adjacentes com proposta complementar
    file_count: 1
  - slug: substitutes
    rationale: substitutos funcionais (DIY, consultoria)
    file_count: 1
  - slug: non-consumption
    rationale: mercado nao-consumidor a converter
    file_count: 1
sm_definitions_count: 5
sm_audit_status: clean
sm_audit_last_run_at: "2026-05-29T14:32:15Z"
sm_audit_overridden: false
sm_canonization_state: pre_canonical
sm_canonization_at: null
---
```

---

## Versionamento

| Versao | Data | Mudancas |
|---|---|---|
| 1.2 | 2026-06-02 | Schema atualizado em v1.20.0 do plugin. Camada 1 realocada de `core/_strategic/<slug-mapping>/` (esquema v1.19.0) para `{repo-root}/_strategic/<slug-mapping>/` sibling de `core/`. Separacao semantica completa de Empirical Canonical — SM nao herda contrato pre-canonical -> canonical de `core/`. Camada 4 (`sm_theme_parent`) atualizada para path canonico v1.20.0+. Regra 8 reescrita para cobrir dois esquemas legados (pre-v1.19.0 + v1.19.0). Finding `strategic_mapping_in_core_aggregator_path` NOVO (severidade high) para SMs em `core/_strategic/<slug>/`. Exemplo canonico atualizado. |
| 1.1 | 2026-05-31 | Schema atualizado em v1.19.0 do plugin. Camada 1 movida para `core/_strategic/<slug-mapping>/` (historico — em v1.20.0 a pasta agregadora foi realocada para `_strategic/` sibling). Camada 4 atualizada. Camada 5 preservada intacta. Regra de validacao 8 (SM DEVE viver em `core/_strategic/<slug>/`). Slug `_strategic` adicionado a slugs reservados. Finding `strategic_mapping_in_legacy_path` declarado. |
| 1.0 | 2026-05-29 | Schema introduzido em v1.17.0 do plugin. Estrutura tripartite obrigatoria (README + subpastas tematicas + `_definitions/`). Frontmatter expandido com campos `sm_*`. Contrato de README de subpasta tematica. Validacoes para futura categoria `/plugin-coherence-check --full`. |
