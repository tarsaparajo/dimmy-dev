# Schema: core/product-defense/ — Product Defense Artifact

**Tipo:** Schema canonico para artefatos materializados pelo agente `product-defense-writer` em `core/product-defense/`.
**Introduzido em:** v1.41.0
**Consumidor primario:** `product-defense-writer` (escritor); `lens-24-positioning` (leitor primario quando canonizado) + `lens-29-content` + `lens-05-experience` + `lens-16-risks` (claims-compliance); `brand-designer` (consome a defesa como substancia do B0); `wireframe-extractor` (headlines apontam para o phrasebook); `wave-reviewer` + `spec-reviewer`.
**Skill protocolar:** `skills/product-defense-method/SKILL.md`.
**Templates:** `templates/core/product-defense-{readme,core,lexicon-locale}.md`.

---

## Header canonico (frontmatter obrigatorio)

Todo arquivo em `core/product-defense/**/*.md` declara header canonico:

```yaml
---
core_artifact_id: "product-defense-{doc-slug}"  # ex: product-defense-readme, product-defense-core, product-defense-lexicon-pt-br
canonical_topic: "product_defense"               # fixo (v1.41.0+)
defense_doc_kind: "readme | defense_core | copy_foundations | lexicon_index | lexicon_locale"
locale: "{bcp-47} | null"                        # so quando defense_doc_kind: lexicon_locale
enrichment_status: "listed_only | fully_enriched | canonized"
created_at: "ISO-8601"
last_updated_at: "ISO-8601"
briefing_version_at_creation: "X.Y.Z"
briefing_version_at_last_update: "X.Y.Z"
pointed_from_briefing: false                     # vira true apos /canonize core/product-defense/
pointed_from_anchors: []
silence_canonization_alert: false
canonization_alert_extended_until: null
related_lenses: ["lens-24-positioning", "lens-29-content", "lens-05-experience"]
canonical_description: "{1-2 linhas densas: o que este doc de defesa estabelece}"
---
```

> **NOTE:** especializa `schemas/core/core-artifact-schema.md`. `canonical_topic` fixo em `product_defense`. Os arquivos `lexicon/{locale}.md` sao **conteudo Nivel 3** (ortografia do locale-alvo COM acentos/diacriticos completos — a regra ASCII do Nivel 1 NAO se aplica; sao termos entregues ao usuario final).

## Estrutura canonica da pasta `core/product-defense/`

```
core/product-defense/
├── README.md                # Visao geral + inventario + mapa de consumo (defense_doc_kind: readme)
├── 01-defense-core.md       # A defesa: tese, pilares de prova, mapa objecao->contra-argumento, hierarquia de
│                            #   messaging (one-liner -> elevator -> por-audiencia), restricoes de tom, espaco
│                            #   negativo "o que o produto NUNCA afirma" (defense_doc_kind: defense_core)
├── 02-copy-foundations.md   # Phrasebook canonico: one-liners, value props por persona, vocabulario de CTA,
│                            #   claims/palavras proibidas (defense_doc_kind: copy_foundations)
└── lexicon/
    ├── _index.md            # Registro de termos: termo | classe | dono | nota (defense_doc_kind: lexicon_index)
    └── {locale}.md          # 1 por locale suportado — traducoes canonicas + regras de adaptacao
                             #   (defense_doc_kind: lexicon_locale; CONTEUDO NIVEL 3, com acentos)
```

## Classe de termo no lexicon (`lexicon/_index.md`)

Cada termo do produto e classificado quanto a traducao (governanca de marca por locale):

| Classe | Semantica |
|---|---|
| `brandable_never_translate` | Termo de marca — permanece identico em todos os locales (nome de produto, feature branded, big-idea word) |
| `translate_canonical` | Traduz, mas ha UMA traducao canonica por locale (nao livre) — registrada em `lexicon/{locale}.md` |
| `adapt_per_locale` | Adapta culturalmente por mercado (nao traducao literal — o conceito e re-expresso no locale) |

Registro: `| termo | classe | dono | nota |`. A lista de `brandable_never_translate` e decisao de PRODUTO — sempre human-gated (G2 do product-defense-method).

## Invariantes verificadas (pelo product-defense-method)

1. **Espaco negativo presente:** `01-defense-core.md` declara o que o produto NUNCA afirma.
2. **Hierarquia de messaging completa:** one-liner + elevator + por-audiencia, sem truncar.
3. **Lexicon coerente com `product_locales`:** um `lexicon/{locale}.md` por locale suportado do metadata; classes consistentes no `_index`.
4. **Nivel 3 do idioma:** `02-copy-foundations.md` (phrasebook = copy candidata) esta na linguagem primaria do produto (Nivel 3, ortografia completa); os `lexicon/{locale}.md` respeitam a ortografia completa do locale-alvo. `01-defense-core.md` (argumentacao interna) e Nivel 2.
5. **Sem claims sem lastro:** claims em `02-copy-foundations.md` ancoram em prova do `01-defense-core.md` (a lens-16 audita compliance de claim quando canonizado).
