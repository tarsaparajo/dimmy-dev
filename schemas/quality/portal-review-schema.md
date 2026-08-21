# Schema: Portal Review (Relatorio de Auditoria dos Portais de Lente)

**Tipo:** Schema de saida estruturada
**Consumidores:** agente `portal-reviewer`, skill `/portal-review`, `self-improve` (le agregado para decidir enriquecimento de portal), operador humano
**Fase:** Transversal (auditoria de doutrina do proprio plugin)
**Catalogo canonico de EdgeType:** `schemas/_graph/edge-schema.md`

> **Por que este schema existe (v1.82.0+).** Era o unico dos sete relatorios de qualidade **sem schema declarado** — as categorias viviam so na secao 4 do agente. A consequencia foi concreta: `portal_fallback_drift` ficou registrado como **finding orfao** pela varredura de coerencia (a Categoria X procura todo identificador de finding em algum schema e nao achava nenhum), e a skill `/portal-review` descrevia "4 familias" enquanto o agente ja emitia sete categorias. Enquanto a lista existir em dois lugares, ela **diverge** — este schema passa a ser a fonte unica, e agente e skill apontam para ele.

---

## Posicao no fluxo

`/portal-review` audita os portais de lente (`_core/MODELING_PORTAL/`) contra tres fontes: a doutrina ainda hardcoded nos agentes, os `_review-notes.md` do operador, e — com `--scan-projects` — as declaracoes de projetos materializados.

**Read-only e nao-bloqueante.** Como o `sync-report` (o gemeo de anatomia), este relatorio **nao bloqueia** fase alguma da pipeline: nao existe gate que consulte um portal-review, e nenhuma severidade daqui impede `/model`, `/dag` ou `/spec`. E diagnostico de **evolucao de doutrina do plugin**, nao de conformidade de projeto. Diferente do `wave-review` e do `spec-review`, o alvo auditado nao e o Brain de um projeto — e o proprio `_core/`.

Operadores consumidores:
- **Usuario humano:** le o relatorio para decidir o que enriquecer no portal e quais bumps de `portal_version` fazer.
- **`self-improve`:** le o agregado para detectar padroes (portal sempre em drift, arquetipo nunca usado).

---

## Path de gravacao

`{repo-root}/.portal-review-report.md` — **fora do grafo do Brain**, e deliberadamente.

O alvo auditado e `_core/` do **plugin**, nao um substrato de projeto: gravar dentro de `{slug}-brain/` criaria nodes de grafo para um relatorio que fala do plugin, e todo consumidor graph-first passaria a ve-lo como artefato do projeto. Sem reverse-link, sem `consumers[]`, sem edges. O arquivo tem prefixo de ponto porque e artefato de ferramenta, nao de produto.

Por default o relatorio e **apresentado inline** e so gravado quando o operador pede.

---

## Estrutura (YAML + Markdown)

Cabecalho YAML obrigatorio:

```yaml
---
id: "portal-review-{run_id}"
type: portal-review
status: completed
generated_at: "{ISO-8601}"                # via hooks/get_timestamp.py (TIMESTAMP_PROTOCOL)
plugin_version: string                    # versao do plugin no momento da auditoria
active_track:                             # a track e informativa aqui — o alvo e o plugin
  type: trunk | branch
  branch_slug: string | null

run:
  mode: full | single | scoped            # todos os portais | um portal | --portal=<scope>
  portal_scope: modeling | design | abstraction | stack-refinements | platforms
  scanned_projects: boolean               # true quando rodado com --scan-projects
  portals_audited: integer
  portals_skipped: integer                # com a causa em `skips[]` — nunca silencioso

snapshot:                                 # P16: quando --scan-projects usa o grafo de um projeto
  run_id: string | null
  consulted_at: "{ISO-8601}" | null
  stale_at_read: boolean

# Frontmatter de grafo — portal-review e FOLHA e vive fora do grafo
sources:
  - path: string
    type: portal | lens_agent | review_notes | project_graph
    description: string
consumers: []                             # vazio por design (relatorio de ferramenta)
manual_edges: []                          # sempre vazio

findings:
  - id: string
    category: portal_fallback_drift | portal_gap_from_project | portal_archetype_unused | portal_antipattern_never_triggered | portal_orphan | portal_version_lag | portal_template_residuals | solo_archetype_missing | upstream_section_missing | decision_anchored_in_lens
    # v1.145.0 — `decision_anchored_in_lens` (`high`, BLOQUEANTE): uma linha da
    #   tabela de rastreabilidade (§4 do LENS_APPLICATION_PROTOCOL) cuja coluna
    #   "Trecho literal da substancia" cita a LENTE — o arquivo de arquetipo —
    #   em vez da substancia do projeto (briefing, brand-brief, product-defense).
    #   A decisao foi herdada do ESTENCIL, nao projetada da substancia.
    #
    #   A regra existia no protocolo desde a v1.87.0 e a varredura §5.6 a
    #   descrevia — e o identificador nao estava em enum nenhum. Uma regra
    #   declarada BLOQUEANTE cujo finding nenhum schema admite nao bloqueia:
    #   e prosa com aparencia de controle (`finding_promised_not_defined`).
    severity: low | medium | high
    portal: string                        # lens-NN-{slug} ou o identificador do portal auditado
    evidence:
      source: string | null               # path#secao — quando o achado aponta algo que EXISTE
      excerpt: string | null
      pattern: string | null              # o que foi buscado — OBRIGATORIO em achado de ausencia
      scanned_set: string | null          # onde foi buscado, e quantos — OBRIGATORIO em achado de ausencia
      counter_check: string | null        # o que refutaria este achado — OBRIGATORIO em achado de ausencia
    recommendation: string
    suggested_portal_bump: null | patch | minor | major   # a escada F5 do README do Portal

negative_checks:                          # o que foi verificado e NAO produziu achado
  - what: string
    scanned_set: string
    result: no_violation | not_evaluable
    cause: null | cardinalidade | fase | instrumento

skips:                                    # portal nao auditado, com a causa declarada
  - portal: string
    cause: string

summary:
  totals: { high: integer, medium: integer, low: integer }
  portals_recommended_for_bump: [string]
---
```

Corpo: ver `agents/quality/portal-reviewer.md` secao 5 (estrutura do relatorio em Markdown).

---

## Categorias de Findings

Fonte **unica**. Agente e skill referenciam esta tabela; nenhum dos dois mantem lista propria.

| Categoria | Desde | Severidade | O que detecta |
|---|---|---|---|
| `portal_fallback_drift` | v1.11.0 | `medium` | doutrina hardcoded no agente da lente diverge semanticamente do portal |
| `portal_gap_from_project` | v1.11.0 | `high` | projeto materializado declarou pratica que o portal nao cataloga |
| `portal_archetype_unused` | v1.11.0 | `low` | arquetipo catalogado nunca identificado em projeto real |
| `portal_antipattern_never_triggered` | v1.11.0 | `low` | anti-padrao catalogado nunca detectado em projeto real |
| `portal_orphan` | v1.11.0 | `medium` | portal nunca consultado em projeto materializado conhecido |
| `portal_version_lag` | v1.11.0 | `low` | `portal_version` defasado em relacao as notas acumuladas |
| `portal_template_residuals` | v1.11.0 | `low`→`medium` | sentinelas de template (`[A materializar...]`) nao preenchidas |
| **`solo_archetype_missing`** | **v1.82.0** | `medium` | o **menor** arquetipo do conjunto ja pressupoe time |
| **`upstream_section_missing`** | **v1.82.0** | `medium` | portal sem `## Upstream / Downstream` na forma canonica |

### `solo_archetype_missing` (v1.82.0+)

O conjunto de arquetipos do `axis-cross.md` nao contem nenhum cuja `Escala assumida` seja `solo` ou `duo`.

**Por que e achado e nao preferencia:** um espaco de arquetipos que comeca em time e **cego** ao porte em que a maioria dos produtos comeca. O operador solo nao recebe um erro — ele recebe o arquetipo mais proximo, que pede papeis que ele nao tem (revisor, segregacao de deveres, cerimonia de time), e nao tem como saber que o arquetipo nao foi escrito para ele.

**Contraprova obrigatoria** (`counter_check`): enumerar, pelo lado do portal, os arquetipos com `Escala assumida` declarada. Se **nenhum** arquetipo declara escala, o achado correto e `portal_template_residuals` — o campo nao existe ainda, e afirmar que o piso esta ausente seria confundir "nao declarado" com "declarado alto".

**Excecao legitima:** quando a lente genuinamente nao se aplica abaixo de certo porte, isso se registra como **sinal de premature detection (F4)** com o porte declarado. Um F4 correspondente presente **suprime** este achado — a ausencia do piso deixa de ser omissao e passa a ser posicao declarada.

### `upstream_section_missing` (v1.82.0+)

O portal nao tem `## Upstream / Downstream` (axis-cross) ou `### Upstream` / `### Downstream` (taxonomy) na forma canonica.

**Duas variantes, severidades diferentes:**
- **Secao ausente** — `medium`. A ausencia e **indistinguivel de "esta lente nao depende de ninguem"**, e as duas leituras levam a decisoes opostas de agendamento. Por isso `nenhum` e valor explicito e legitimo, e a omissao nao e.
- **Secao presente em forma nao-canonica** (ex.: "Lentes que alimentam esta (upstream)") — `low`. Os titulos sao **slugificados como ancora**: variacoes produzem `#upstream` num portal e `#lentes-que-alimentam-esta-upstream` noutro, e uma referencia escrita contra uma delas quebra nos demais. Nao ha perda de conteudo — o remedio e o proximo bump do proprio portal (F5 MINOR), nunca uma varredura em massa.

---

## Severidades — efeito operacional

| Severidade | Efeito |
|---|---|
| `high` | incompletude comprovada por uso real (`portal_gap_from_project`). Recomenda enriquecer o portal na proxima release. **Nao bloqueia nada.** |
| `medium` | drift ou lacuna estrutural. Entra na fila de bump de portal. |
| `low` | informativo. Pode ser raridade legitima, nunca acao automatica. |

**Nenhuma severidade deste relatorio bloqueia fase alguma.** Um portal-review com `high` nao impede `/model`: o dono do achado e a evolucao do plugin (`self-improve`), nao a modelagem do projeto corrente.

---

## Regra de achado de ausencia

Vale aqui a mesma disciplina dos outros revisores (v1.81.0+, `agents/quality/wave-reviewer.md` e `spec-reviewer.md`), e ela morde com forca especial neste relatorio porque **a maioria destas categorias afirma que algo nao existe** — arquetipo nunca usado, anti-padrao nunca disparado, portal nunca consultado, piso ausente, secao ausente:

1. `pattern` + `scanned_set` + `counter_check` sao **obrigatorios** em achado de ausencia.
2. **Conjunto varrido vazio invalida o achado.** `portal_orphan` sem nenhum projeto escaneado nao e "portal orfao" — e `not_evaluable(causa: instrumento)`. Sem `--scan-projects` as quatro categorias que dependem de projeto real **nao sao avaliaveis**, e declarar isso e obrigatorio.
3. **A contagem exclui o proprio relatorio** e os `_review-notes.md` que registram achados anteriores.
4. **Portal pulado entra em `skips[]` com a causa.** Um portal que nao pode ser lido e diferente de um portal sem achados, e os dois se parecem no sumario.

---

## Diferencas em relacao a `wave-review` / `spec-review` / `sync-report`

| | wave-review | spec-review | sync-report | **portal-review** |
|---|---|---|---|---|
| Alvo | modelagem de uma onda | uma spec SDD | Brain ↔ App | **`_core/` do PLUGIN** |
| Bloqueia | sim (`critical`) | sim (`critical`) | nao | **nao** |
| Vive no grafo | sim | sim | nao | **nao** |
| Path | `reviews/wave-N/_review.md` | `reviews/spec-review/{id}.md` | `operational/reports/sync-*.md` | **`{repo-root}/.portal-review-report.md`** |
| Dono do achado | a onda | a fatia | o operador | **a evolucao do plugin (`self-improve`)** |

---

## Referencias cruzadas

- Agente: `agents/quality/portal-reviewer.md`
- Skill: `skills/portal-review/SKILL.md`
- Portal e escada de versionamento (F5): `_core/MODELING_PORTAL/README.md`
- Templates: `_core/MODELING_PORTAL/_templates/`
- Gemeo de anatomia (read-only nao-bloqueante): `schemas/quality/sync-report-schema.md`
