# Schema: core/content/ — Content Corpus Artifact

**Tipo:** Schema canonico para artefatos materializados pelo agente `content-writer` em `core/content/`.
**Introduzido em:** v1.149.0
**Consumidor primario:** `lens-29-content` (primaria — o inventario **semeia** o `content_surface_inventory`); `lens-20-governance` e `lens-28-privacy` (o corpus legal); `sdd-slice` (a derivacao do `content_profile`); `impl-executor`/`impl-backend`/`impl-frontend` via `content-writing-protocol` (**rota-0** — materializam em vez de autorar); `impl-reviewer` (`content_fidelity_gap`); `wave-reviewer`.
**Skill protocolar:** `skills/content-method/SKILL.md` + `skills/content-writing-protocol/SKILL.md` (a taxonomia F1-F6, **nao reinventada aqui**).
**Templates:** `templates/core/content-{readme,inventory,piece,legal}.md`.

---

## Natureza — o corpus e FONTE; o codigo e materializacao

O texto nasce aqui, antes da modelagem, e o codigo o **materializa** (adapta para a plataforma, externaliza em chave de i18n). Quando os dois divergem, **quem se ajusta e o `core/`** — e o ajuste e feito, nao adiado.

> **A razao de a regra ser dura:** um corpus que diverge do produto por tres releases deixa de ser consultado, e **um corpus nao consultado e pior que nenhum, porque parece cobertura**.

**Natureza incremental, sem rodada datada.** O corpus cresce e e reconciliado; ele nao e uma observacao datada de um momento. Precedente: `core/ontology/`.

---

## Header canonico (frontmatter obrigatorio)

```yaml
---
core_artifact_id: "content-{doc-slug}"
canonical_topic: "content_corpus"                 # fixo (v1.149.0+); remap `content` -> `content_corpus`
content_doc_kind: "readme | inventory | piece"
content_family: "F1 | F4 | F5 | F6 | null"        # F1 transacional/UX, F4 legal, F5 suporte, F6 projeto-especifico.
                                                  # F2 (model-facing) e F3 (schema-como-conteudo) NAO existem
                                                  # neste corpus — sao da implementacao (ver nota abaixo).
content_group: "notifications | emails_transactional | emails_marketing | products
                | legal | seo | help | onboarding | project_specific | null"
sensitivity: "normal | legal_requires_human_gate"
human_gate_at: "ISO-8601 | null"                  # OBRIGATORIO quando sensitivity: legal_requires_human_gate
legal_disclaimer_present: false                   # OBRIGATORIO true em toda peca F4
pre_modeling_draft: false                         # true quando escrito ANTES das Lentes 20/28
reconciled_after_lenses_at: "ISO-8601 | null"     # a reconciliacao obrigatoria pos-modelagem
voice_ref: "core/brand/04-brand-voice.md"
degraded_without_voice: false                     # true quando escreveu so do phrasebook
locale: "{bcp47}"                                 # o locale primario (Nivel 3)
i18n_key_prefix: "string | null"                  # quando o produto e multi-locale ou planeja se-lo
enrichment_status: "listed_only | fully_enriched | canonized"
created_at: "ISO-8601"
last_updated_at: "ISO-8601"
briefing_version_at_creation: "X.Y.Z"
briefing_version_at_last_update: "X.Y.Z"
pointed_from_briefing: false
pointed_from_anchors: []
silence_canonization_alert: false
canonization_alert_extended_until: null
related_lenses: ["lens-29-content", "lens-20-governance", "lens-28-privacy", "lens-30-support"]
canonical_description: "{1-2 linhas: que peca de conteudo este doc materializa}"
---
```

> **Por que F2 e F3 nao existem aqui, declarado e nao inferido.** Prompt de sistema, descricao de tool, prompt de guardrail, rubrica de judge, item de golden e descricao de campo de schema sao **model-facing**: nao carregam voz de marca (precisao semantica governa) e dependem de decisoes que **so existem no impl-time** — as tools, os guardrails, a postura de raciocinio, o contrato. Escreve-las aqui seria escrever contra um contrato que ainda nao existe. Elas permanecem com o `content-writing-protocol` F2/F3 e com `impl-backend`/`impl-eval-executor`.

## Estrutura canonica da pasta

```
core/content/
├── README.md                        # inventario + estado (content_doc_kind: readme)
├── 00-inventory.md                  # O UNIVERSO DECLARADO — toda peca com superficie, familia,
│                                    #   fonte de substancia, dono e sensibilidade. Sob GATE.
│                                    #   SEMEIA o `content_surface_inventory` da Lente 29.
├── notifications/{journey}.md       # F1 — push e in-app; uma acao clara, nunca duas
├── emails/
│   ├── transactional/{journey}.md   # F1 — o assunto e a promessa; o corpo a cumpre
│   └── marketing/{campaign}.md      # F1 — consome core/offer-design/01-copy-foundations.md
│                                    #   e herda o guardrail etico da oferta
├── products/{slug}/                 # F6 — ebook, manual, guia: outline (gate) + capitulos
├── legal/                           # F4 — human-gate + disclaimer SEMPRE, nas duas passadas
│   ├── terms-of-use.md
│   ├── privacy-policy.md
│   └── cookie-policy.md
├── seo/{page}.md                    # F6 — titulo, descricao e cartao social por pagina
├── help/                            # F5 — gated pela Lente 30
├── onboarding/{flow}.md             # F1 — a jornada de primeira sessao sem page doc
└── {slug}/                          # F6 — projeto-especifico: o caso normal, nao a excecao
```

## Blocos obrigatorios de `00-inventory.md`

```yaml
pieces:
  - piece_id: string
    surface: string
    family: "F1 | F4 | F5 | F6"
    group: string
    substance_source: [string]        # graph-first; NUNCA vazio — sem fonte, a peca nao se escreve
    authoring_owner: "content-writer" # neste corpus e sempre ele; F2/F3 ficam com a implementacao
    sensitivity: "normal | legal_requires_human_gate"
    source_excerpt: string            # OBRIGATORIO — o trecho que originou a peca.
                                      # Inventar demanda por simetria enche o corpus de conteudo
                                      # que ninguem pediu, e cada linha inventada vira texto escrito.
    status: "pending | written | waived"
    waive_reason: string | null       # OBRIGATORIO quando status: waived

universe_size: integer
universe_source: string
gate_approved_at: "ISO-8601"          # OBRIGATORIO — nenhuma escrita comeca antes
```

## Invariantes verificadas (pelo `content-method`)

1. **Gate antes da escrita:** `gate_approved_at` preenchido no inventario; nenhuma peca `written` sem ele.
2. **Peca com trecho:** todo `source_excerpt` rastreavel ao briefing, a uma lente ou a um `core/` canonizado.
3. **Fecho nos DOIS sentidos:** nenhuma peca escrita fora do inventario; nenhuma peca do inventario sem `written` ou sem `waived` **com razao**.
4. **Substancia nunca inventada:** `substance_source[]` nao-vazio e resolvivel.
5. **Espaco negativo inviolado:** nenhuma peca afirma o que o product-defense declara que o produto nunca afirma.
6. **F4 com gate E disclaimer:** `human_gate_at` e `legal_disclaimer_present: true` em **toda** peca legal. Ausencia = `content_fidelity_gap / legal_gate_missing` (`critical` — P1). *O plugin rascunha, nunca publica.*
7. **`pre_modeling_draft` declarado** em peca legal escrita antes das Lentes 20/28; e `reconciled_after_lenses_at` preenchido depois que elas fecham.
8. **Obrigacao nao duplicada:** obrigacao cujo dono downstream e outro protocolo entra como cross-reference.
9. **Nivel 3 no locale primario**, **sem travessao** (o caractere longo) e **sem emoji** por padrao — override so com sancao declarada de marca.
10. **Chave de i18n:** quando o produto e multi-locale ou planeja se-lo, `i18n_key_prefix` preenchido e o conteudo nasce externalizado.
11. **F2/F3 ausentes:** nenhum doc com `content_family: F2` ou `F3` — sao da implementacao.
12. **Voz respeitada**, com `degraded_without_voice: true` quando escreveu so do phrasebook.

## Finding de consumo

`content_corpus_canonical_not_consulted` (`high`, gated por canonizacao) — emitido pelo `wave-reviewer` quando `core/content/` esta canonizado e a **Lente 29 (Content)** monta o `content_surface_inventory` **do zero**, ignorando o inventario ja aprovado.

**`high` e nao `critical`:** a Lente 29 pode legitimamente acrescentar, reagrupar ou reduzir com racional — o corpus **declara**, ela **modela**. O que ela nao pode e **redescobrir** um universo que ja passou por gate, porque a redescoberta perde o que o operador aprovou.

**Secundarias gated:** Lentes 20 e 28 (o corpus legal e o rascunho que elas reconciliam).
