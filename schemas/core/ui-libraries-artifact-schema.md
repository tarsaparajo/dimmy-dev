# Schema: core/ui-libraries/ — UI Library Discovery Artifact

**Tipo:** Schema canonico para artefatos materializados pelo agente `ui-librarian` em `core/ui-libraries/`.
**Introduzido em:** v1.148.0
**Consumidor primario:** `agents/modeling/gate-stack/stack-gate.md` (Fase 2 da Lente 7 — **entrada de evidencia**, nunca decisao); `impl-frontend` (indiretamente, via o ADR que o gate produz).
**Skill protocolar:** `skills/ui-libraries-method/SKILL.md` + `skills/experience-stack-protocol/SKILL.md` (o inventario canonico de recursos + a doutrina anti-bloat).
**Templates:** `templates/core/ui-libraries-{readme,recon,dossier,stack-signals}.md`.

---

## Natureza — `non_binding_upstream`, e a razao e de autoridade

O artefato entrega **evidencia datada**; o **ADR continua sendo do Stack Gate**, que tem o contexto de custo, equipe e prazo que o dossie nao tem. Congelar a decisao aqui roubaria do gate a autoridade que e dele.

Forma mista, mesmo precedente do `stack_strategy` e do `offer_design`:

| Artefato | Natureza | Por que |
|---|---|---|
| `_recon.md` | **estavel**, versionado por `recon_revision` | e o universo declarado; os dossies o citam |
| `{feature}/` | **rodada DATADA IMUTAVEL** | uma observacao de mercado envelhece; revisar e observar de novo |
| `_stack-signals.md` | **estavel**, versionado por `signals_revision` | e o que o Stack Gate le |

---

## Header canonico (frontmatter obrigatorio)

```yaml
---
core_artifact_id: "ui-libraries-{doc-slug}"
canonical_topic: "ui_libraries"                   # fixo (v1.148.0+); remap `ui-libraries` -> `ui_libraries`
uilib_doc_kind: "readme | recon | dossier | stack_signals"
feature_id: "{slug}"                              # do inventario canonico; null nos estaveis
run_id: "{YYYY-MM-DDTHH-MM-SSZ}"                  # obrigatorio no dossier; null nos estaveis
recon_revision: 1                                 # so no _recon.md
signals_revision: 1                               # so no _stack-signals.md
binding_status: "non_binding_upstream"            # FIXO — o ADR e do Stack Gate
enrichment_status: "listed_only | fully_enriched | canonized"
researched_at: "ISO-8601"                         # quando a pesquisa web rodou — MATURIDADE ENVELHECE
stale_after_stack_gate: false                     # true quando o Stack Gate ja fechou (o dossie vira auditoria)
created_at: "ISO-8601"
last_updated_at: "ISO-8601"
briefing_version_at_creation: "X.Y.Z"
briefing_version_at_last_update: "X.Y.Z"
pointed_from_briefing: false
pointed_from_anchors: []
silence_canonization_alert: false
canonization_alert_extended_until: null
related_lenses: ["lens-07-components", "lens-06-ui-macro", "lens-05-experience"]
canonical_description: "{1-2 linhas: que recurso de interacao este dossie investiga}"
---
```

> **NOTE:** especializa `schemas/core/core-artifact-schema.md`. `binding_status` e **fixo em `non_binding_upstream`** para que a fronteira seja estrutural em vez de textual. O campo `researched_at` existe porque **manutencao, peso e postura de acessibilidade envelhecem** — um dossie sem data e uma afirmacao sobre um mundo que ja mudou.

## Estrutura canonica da pasta

```
core/ui-libraries/
├── README.md              # inventario + estado das rodadas (uilib_doc_kind: readme)
├── _recon.md              # ESTAVEL — o universo declarado: que recursos o produto exige,
│                          #   cada um com o TRECHO (intencao-estrutural ou briefing) que o originou
├── {feature}/             # RODADA DATADA IMUTAVEL, uma por recurso
│   └── 00-dossier.md      #   built-in primeiro; 2-3 candidatas nos cinco eixos; UMA recomendacao
└── _stack-signals.md      # ESTAVEL — a consolidacao NAO-VINCULANTE que o Stack Gate le
```

## Blocos obrigatorios de `00-dossier.md`

```yaml
need:
  feature: string                    # do inventario canonico do experience-stack-protocol
  source_excerpt: string             # OBRIGATORIO — o `intencao-estrutural` ou o trecho do briefing.
                                     # Sem trecho rastreavel, a linha nao existe: recurso inventado
                                     # vira biblioteca instalada.

builtin_check:
  component_library: string          # a fundacao candidata
  what_it_delivers: string
  is_enough: true | false
  why_not: string | null             # OBRIGATORIO quando is_enough: false — a NECESSIDADE DE
                                     # EXPERIENCIA declarada. "uma tabela" nao e necessidade;
                                     # "grade com edicao em linha e virtualizacao" e.

candidates:
  - name: string
    source_url: string               # OBRIGATORIO
    observed_at: string              # OBRIGATORIO
    maturity: string                 # ultima release, cadencia, comunidade, issues
    accessibility: string            # o que ENTREGA, nao o que declara
    weight: string                   # ordem de grandeza + carga sob demanda
    lock_in: string
    learning_curve: string
    trade_off: string

recommendation:
  choice: string                     # UMA, ou "built-in do component library"
  rationale: string
  combined_with: [string]            # quando a experiencia exige (grade + virtualizacao)
  tie_break_criterion: string | null # quando duas empatam: o que o OPERADOR precisa decidir
```

## Invariantes verificadas (pelo `ui-libraries-method`)

1. **Necessidade com trecho:** todo `need.source_excerpt` rastreavel ao wireframe ou ao briefing. **Sem trecho, sem linha.**
2. **Built-in antes das candidatas:** `builtin_check` preenchido; `why_not` obrigatorio quando `is_enough: false`.
3. **Fonte datada:** toda candidata com `source_url` + `observed_at`.
4. **Cinco eixos preenchidos** por candidata; eixo nao verificavel declara a razao.
5. **Uma recomendacao:** `recommendation.choice` unico. Empate real preenche `tie_break_criterion` — nunca devolve um menu.
6. **Acessibilidade verificada, nao presumida:** o campo descreve o que a biblioteca **entrega**.
7. **`binding_status: non_binding_upstream`** no cabecalho de todo doc.
8. **Combinacao com razao.**
9. **Nenhuma lib duplicada** para o mesmo recurso (anti-bloat herdado).
10. **Rodada imutavel:** `{feature}/` fechado nao e reescrito; `refresh` **re-verifica maturidade** e abre rodada nova quando ha mudanca.

## Finding de consumo

**Nenhum — exclusao DECLARADA.**

`core/ui-libraries/` **nao** emite `ui_libraries_canonical_not_consulted`, e a razao e a mesma que exclui `core/architecture-vision/` e `core/solution-design/` do lift empirico: ele e **`non_binding_upstream`**. O Stack Gate e a autoridade da decisao, e cobrar dele o *consumo* de um dossie que ele pode legitimamente contradizer inverteria a relacao.

O que **e** cobravel vive do outro lado: o `experience-stack-protocol` ja exige que **toda biblioteca escolhida mapeie a um recurso do inventario** — biblioteca sem recurso e bloat. Essa cobranca permanece com o dono dela.

*A exclusao esta escrita, e nao inferida do silencio, porque um `canonical_topic` sem finding declarado e indistinguivel de um esquecimento.*
