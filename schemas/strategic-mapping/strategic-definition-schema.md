# Schema: Strategic Definition

**Tipo:** Schema de arquivo atomico de definicao em `_definitions/{termo}.md`
**Consumidores:** `strategic-definer` agente (escreve arquivo), `strategic-mapper` agente (le definicoes para cross-reference no README), `strategic-abstraction-audit` skill (audita conformidade dos arquivos de definicao)
**Fase:** Plugin (capacidade canonica opt-in de Strategic Mapping)
**Versao do schema:** 1.2 (atualizado em v1.20.0 — pasta agregadora canonica realocada para `_strategic/` sibling de `core/` no repo root)

---

## Proposito

Define estrutura canonica de **arquivo atomico de definicao** em `_strategic/{slug-mapping}/_definitions/{termo-slug}.md` (v1.20.0+, sibling de `core/` no repo root). A partir de v1.20.0, todos os SMs (e suas pastas `_definitions/`) vivem dentro da pasta agregadora `_strategic/` sibling de `core/`, separada semanticamente de Empirical Canonical. Cada arquivo define UM termo com aliases, dominio, fonte bibliografica e definicao densa (1-3 paragrafos).

**Filosofia:** vocabulario controlado interno ao mapping cresce sob demanda. Operador chama `/strategic-def {slug-mapping} {termo}` quando termo nao-trivial aparece e precisa de ancoragem.

---

## Frontmatter canonico

```yaml
---
# Campos do core-artifact-schema.md (9 canonicos injetados pelo hook PostToolUse)
core_artifact_id: <auto-gerado>
core_kind: definition
created_at: <ISO-8601>
last_updated_at: <ISO-8601>
briefing_version_at_creation: <v0.X.Y>
briefing_version_at_last_update: <v0.X.Y>
pointed_from_briefing: false   # default pre-canonical
pointed_from_anchors: []
canonical_topic: strategic_mapping

# Campos especificos do strategic-definition-schema (NOVOS em v1.17.0)
term: <termo>                    # forma canonica (ex.: "Total Addressable Market")
term_slug: <termo-slug>          # slug-ificado (ex.: "total-addressable-market")
aliases:                         # opcional, lista de aliases (ex.: ["TAM", "Total Available Market"])
  - <alias-1>
  - <alias-2>
domain: <dominio-canonico>       # strategy | architecture | data | ux | process | market | compliance | project_local
source: <fonte-bibliografica>    # texto livre OU "project_local" quando cunhado ad-hoc
mapping_parent: _strategic/<slug-mapping>/   # path do mapping ao qual pertence (v1.20.0+ — v1.19.0 era core/_strategic/<slug-mapping>/, pre-v1.19.0 era core/<slug-mapping>/)
cross_references:                # opcional, lista de outras definicoes referenciadas
  - _definitions/<outro-termo>.md
---
```

**Regras de validacao do frontmatter:**

1. `core_kind: definition` e **obrigatorio** — distingue arquivos de definicao de outros artefatos `core/`.
2. `canonical_topic: strategic_mapping` e **obrigatorio**.
3. `term` deve corresponder a forma canonica nomeada no titulo do arquivo.
4. `term_slug` DEVE bater com nome do arquivo (sem `.md`).
5. `domain` DEVE ser um dos 8 dominios canonicos listados.
6. `source` obrigatorio — texto livre quando referencia externa, `"project_local"` quando termo cunhado ad-hoc do projeto.
7. `mapping_parent` DEVE apontar para a pasta raiz do mapping.
8. `aliases[]` opcional; quando presente, cada alias e termo curto reconhecivel (max 50 chars).

---

## Corpo canonico

Apos frontmatter, arquivo contem secoes canonicas em ordem:

```markdown
# <Termo>

> **Aliases:** <alias-1>, <alias-2>
> **Dominio:** <dominio>
> **Fonte:** <fonte>

<paragrafo-1: definicao formal densa — o que e o termo, qual semantica precisa carrega>

<paragrafo-2 (opcional): contexto/limites de aplicacao — onde usar, onde NAO usar>

<paragrafo-3 (opcional): relacao com outros termos do mapping — como se conecta com vocabulario adjacente>

## Cross-references

- [<outra-definicao>](<outra-termo-slug>.md)
- ../<tema-do-mapping>/<arquivo>.md (uso no mapping)
```

**Regras de validacao do corpo:**

1. Titulo `# <Termo>` DEVE bater com `term` do frontmatter.
2. Bloco de citacao opcional com aliases, dominio, fonte — para legibilidade humana.
3. **Maximo 5 paragrafos** de definicao (limite canonico de densidade — invariante 4 da abstracao). Mais paragrafos = provavel mistura de definicao com analise (extrair para mapping).
4. Secao "Cross-references" obrigatoria quando ha referencias para outras definicoes ou para arquivos do mapping.

---

## Dominios canonicos

| Dominio | Termos tipicos |
|---|---|
| `strategy` | Three Horizons, JTBD, TAM/SAM/SOM, Crossing the Chasm, Wedge, Beachhead Market |
| `architecture` | DDD, Bounded Context, Aggregate Root, Strangler Fig, Hexagonal, CQRS, Event Sourcing, Saga, Outbox |
| `data` | ETL/ELT, CDC, Materialized View, Lambda/Kappa, Star/Snowflake Schema, Lineage |
| `ux` | Headless Compound, Atomic Design, Design Tokens, Compound Slot, A11y |
| `process` | Five Whys, JTBD Interview, MoSCoW, RICE, Three-Point Estimation |
| `market` | Net Revenue Retention, CAC, LTV, Payback Period, Viral Coefficient, K-Factor |
| `compliance` | GDPR Article 6, CCPA, LGPD, SOC 2, HIPAA, PCI DSS |
| `project_local` | Termo cunhado ad-hoc do projeto sem analogo canonico no mercado |

---

## Slug-ificacao canonica do termo

Regras de transformacao de `term` para `term_slug`:

```
"Total Addressable Market" -> "total-addressable-market"
"Strangler Fig Pattern" -> "strangler-fig-pattern"
"OAuth 2.0" -> "oauth-2-0"
"DDD light" -> "ddd-light"
"Jobs-To-Be-Done" -> "jobs-to-be-done"
"GDPR Article 6" -> "gdpr-article-6"
```

Algoritmo canonico:

1. Lowercase + ASCII (remover acentos via NFKD normalization).
2. Substituir espacos, `.`, `_`, `/` por hifen.
3. Remover caracteres especiais nao-alfanumericos (preservar hifens).
4. Colapsar hifens consecutivos em hifen unico.
5. Remover hifen inicial e final.
6. Validar resultado: regex `^[a-z0-9]([a-z0-9-]*[a-z0-9])?$`.

---

## Validacoes de schema (consumidas por `strategic-abstraction-audit`)

### Findings detectados

1. **`strategic_definition_title_mismatch`** (severidade `medium`): titulo `# <Termo>` nao bate com `term` do frontmatter.
2. **`strategic_definition_slug_mismatch`** (severidade `high`): nome do arquivo nao bate com `term_slug` do frontmatter.
3. **`strategic_definition_too_long`** (severidade `medium`): definicao excede 5 paragrafos.
4. **`strategic_definition_too_short`** (severidade `low`): definicao tem 0 paragrafos de conteudo (so frontmatter + titulo).
5. **`strategic_definition_missing_source`** (severidade `high`): campo `source` ausente ou vazio.
6. **`strategic_definition_invalid_domain`** (severidade `high`): `domain` nao e um dos 8 dominios canonicos.
7. **`strategic_definition_orphan`** (severidade `low`): definicao existe mas nao e referenciada em nenhum arquivo do mapping (audit cruzado com mapping).
8. **`strategic_definition_alias_collision`** (severidade `medium`): alias listado e identico a alias de outra definicao no mesmo mapping (ambiguidade).

---

## Relacao com schemas vizinhos

| Schema | Relacao |
|---|---|
| `schemas/core/core-artifact-schema.md` | Base — 9 campos canonicos do header. Definicao expande com campos `term`, `term_slug`, `aliases`, `domain`, `source`, `mapping_parent`, `cross_references`. |
| `schemas/strategic-mapping/strategic-mapping-schema.md` | Pai — define a estrutura do mapping que contem `_definitions/`. |
| `schemas/strategic-mapping/strategic-abstraction-audit-schema.md` | Auditoria — define output das auditorias que detectam findings de definicao. |

---

## Exemplo canonico

Arquivo: `_strategic/competitive-landscape/_definitions/total-addressable-market.md`

```markdown
---
core_artifact_id: 01J8X4N2Z9A3B7C
core_kind: definition
created_at: "2026-05-29T14:35:22Z"
last_updated_at: "2026-05-29T14:35:22Z"
briefing_version_at_creation: "0.12.0"
briefing_version_at_last_update: "0.12.0"
pointed_from_briefing: false
pointed_from_anchors: []
canonical_topic: strategic_mapping

term: "Total Addressable Market"
term_slug: total-addressable-market
aliases:
  - TAM
  - Total Available Market
  - Mercado Total Enderecavel
domain: market
source: "Christensen, The Innovator's Solution (2003) + Wikipedia: Total Addressable Market"
mapping_parent: _strategic/competitive-landscape/
cross_references:
  - _definitions/beachhead-market.md
  - _definitions/crossing-the-chasm.md
---

# Total Addressable Market

> **Aliases:** TAM, Total Available Market, Mercado Total Enderecavel
> **Dominio:** market
> **Fonte:** Christensen, The Innovator's Solution (2003) + Wikipedia: Total Addressable Market

Total Addressable Market (TAM) e a receita anual maxima alcancavel se um produto capturasse
100% do mercado em todas as geografias e segmentos onde a categoria do produto e legitima.
Mede o **teto teorico de oportunidade** de uma categoria de mercado — nao a oportunidade
realisticamente capturavel por uma empresa especifica.

TAM se decompoe hierarquicamente em SAM (Serviceable Addressable Market — porcao do TAM
que o produto especifico pode atender dado seu modelo de negocio e canais) e SOM
(Serviceable Obtainable Market — porcao do SAM realisticamente capturavel em horizonte
de 3-5 anos, dado competicao e execucao). Confundir TAM com SOM gera projecoes infladas
em pitch decks.

Em decisao estrategica, TAM serve para validar **se a categoria suporta amplitude de
ambicao** — categoria com TAM <$1B raramente sustenta empresa publica; TAM >$10B sustenta
multiplos vencedores. Mapeamento de TAM combina com [Beachhead Market](beachhead-market.md)
(onde focar primeiro) e [Crossing the Chasm](crossing-the-chasm.md) (como expandir).

## Cross-references

- [Beachhead Market](beachhead-market.md)
- [Crossing the Chasm](crossing-the-chasm.md)
- ../direct/README.md (analise dos concorrentes diretos com TAM compartilhado)
```

---

## Idempotencia

Quando operador roda `/strategic-def` para termo ja existente:

1. Agente le frontmatter atual + corpo.
2. Re-consulta fontes canonicas com base no contexto atual do briefing.
3. Propoe nova versao mantendo conteudo atual como base (diff visual).
4. Operador aprova update ou skip.
5. Em caso de update, `last_updated_at` e atualizado; `briefing_version_at_last_update` reflete versao atual.

Definicoes raramente mudam radicalmente — updates tipicos sao refinamento de aliases, atualizacao de fonte bibliografica, adicao de cross-references.

---

## Versionamento

| Versao | Data | Mudancas |
|---|---|---|
| 1.2 | 2026-06-02 | Schema atualizado em v1.20.0 do plugin. Pasta agregadora canonica realocada de `core/_strategic/` para `_strategic/` sibling de `core/` no repo root. Campo `mapping_parent` aponta para `_strategic/<slug-mapping>/`. Proposito atualizado. Path do exemplo canonico atualizado. Compatibilidade com v1.19.0 (`core/_strategic/`) e pre-v1.19.0 (`core/`) documentada na descricao do campo. |
| 1.1 | 2026-05-31 | Schema atualizado em v1.19.0 do plugin. Campo `mapping_parent` aponta para path canonico `core/_strategic/<slug-mapping>/` (historico — realocado para `_strategic/` em v1.20.0). Path do exemplo canonico atualizado. Compatibilidade com pre-v1.19.0 documentada na descricao do campo. |
| 1.0 | 2026-05-29 | Schema introduzido em v1.17.0 do plugin. Frontmatter canonico com campos `term`, `term_slug`, `aliases`, `domain`, `source`, `mapping_parent`, `cross_references`. 8 dominios canonicos. Algoritmo de slug-ificacao. Findings de validacao consumidos por `strategic-abstraction-audit`. |
