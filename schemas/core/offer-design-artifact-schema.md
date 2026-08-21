# Schema: core/offer-design/ — Offer Design Artifact

**Tipo:** Schema canonico para artefatos materializados pelo agente `offer-designer` em `core/offer-design/`.
**Introduzido em:** v1.147.0
**Consumidor primario:** `offer-designer` (escritor); `lens-24-positioning` (leitor primario quando canonizado); `lens-09-variability` (tiering e entitlements), `lens-19-cost` (unit economics), `lens-02-requirements` — secundarias; `/content` (e-mails de campanha), `wireframe-extractor` (secoes de pricing e landing), `wave-reviewer`.
**Skill protocolar:** `skills/offer-design-method/SKILL.md` (catalogo de frameworks + metodo + guardrail etico).
**Templates:** `templates/core/offer-design-{readme,recon,architecture,copy-foundations,synthesis}.md`.

---

## Natureza — forma mista, com uma parte estavel e o resto datado imutavel

| Artefato | Natureza | Por que |
|---|---|---|
| `_recon.md` | **estavel**, versionado por `recon_revision` | e o universo declarado; downstream o cita continuamente, e uma ancora que muda de endereco quebra quem a cita |
| `{offer-id}/` | **rodada DATADA IMUTAVEL** | uma oferta e uma decisao comercial num momento; revisa-la e desenhar outra, nao editar a anterior |
| `_synthesis.md` | **estavel**, versionado por `synthesis_revision` | e o mapa consolidado que os consumidores leem |

Precedente direto: `core/launch-strategy/` (v1.131.0), cuja forma mista existe pela mesma razao.

---

## Header canonico (frontmatter obrigatorio)

```yaml
---
core_artifact_id: "offer-design-{doc-slug}"      # ex: offer-design-readme, offer-design-recon, offer-design-pro-annual-architecture
canonical_topic: "offer_design"                   # fixo (v1.147.0+); remap de pasta `offer-design` -> `offer_design`
offer_doc_kind: "readme | recon | architecture | copy_foundations | synthesis"
offer_id: "{slug}"                                # null no readme/recon/synthesis
run_id: "{YYYY-MM-DDTHH-MM-SSZ}"                  # obrigatorio nos docs de rodada datada; null nos estaveis
recon_revision: 1                                 # so no _recon.md
synthesis_revision: 1                             # so no _synthesis.md
enrichment_status: "listed_only | fully_enriched | canonized"
ethics_verdict: "passed | passed_with_notes | blocked"   # o veredito consolidado do teste da informacao completa
price_decision_owner: "operator"                  # FIXO — o plugin desenha a estrutura, nunca crava o numero
degraded_without_defense: false                   # true quando rodou com --force sem core/product-defense/
created_at: "ISO-8601"
last_updated_at: "ISO-8601"
briefing_version_at_creation: "X.Y.Z"
briefing_version_at_last_update: "X.Y.Z"
pointed_from_briefing: false                      # vira true apos /canonize core/offer-design/
pointed_from_anchors: []
silence_canonization_alert: false
canonization_alert_extended_until: null
related_lenses: ["lens-24-positioning", "lens-09-variability", "lens-19-cost", "lens-02-requirements"]
canonical_description: "{1-2 linhas densas: o que esta oferta estrutura}"
---
```

> **NOTE:** especializa `schemas/core/core-artifact-schema.md`. `canonical_topic` fixo em `offer_design`. O campo `price_decision_owner` e **fixo em `operator`** e existe para que a fronteira seja estrutural em vez de textual: preco e decisao de negocio, e o plugin fornece substrato, nunca a decisao — mesma postura da doutrina de `tax_inputs` (v1.53.0).

## Estrutura canonica da pasta `core/offer-design/`

```
core/offer-design/
├── README.md                       # inventario + estado das rodadas (offer_doc_kind: readme)
├── _recon.md                       # ESTAVEL — o universo declarado: o que e vendavel, para quem,
│                                   #   contra que objecoes comerciais, com que pilar de prova.
│                                   #   Carrega universe_size + universe_source. (offer_doc_kind: recon)
├── {offer-id}/                     # RODADA DATADA IMUTAVEL, uma por oferta
│   ├── 00-architecture.md          #   a arquitetura (offer_doc_kind: architecture)
│   └── 01-copy-foundations.md      #   os blocos argumentativos na voz (offer_doc_kind: copy_foundations)
└── _synthesis.md                   # ESTAVEL — como as ofertas se relacionam, o que canibaliza o que,
                                    #   a escada entre elas, o veredito etico consolidado
                                    #   (offer_doc_kind: synthesis)
```

## Blocos obrigatorios de `00-architecture.md`

```yaml
jobs_to_be_done:                    # o que o comprador contrata este produto para fazer
  - job: string
    cost_of_not_doing: string       # o custo de NAO fazer — a ancora legitima de valor

value_stack:                        # os componentes da entrega
  - component: string
    value_carried: string
    proof_pillar_ref: string        # OBRIGATORIO — ancora em core/product-defense/01-defense-core.md
                                    # Componente sem pilar e PROMESSA, e promessa no stack corroi
                                    # a credibilidade que a oferta existe para construir.

frameworks_applied:
  - framework: string               # slug do catalogo canonico (offer-design-method §Catalogo)
    signal_from_recon: string       # OBRIGATORIO — o sinal do R0 que pede este framework.
                                    # Framework sem sinal e enfeite, e enfeite comercial le como manipulacao.
    web_validated: false            # true quando houve pesquisa; entao source_url + observed_at obrigatorios
    source_url: string | null
    observed_at: string | null

price_structure:
  anchoring: string                 # sobre o que ancora — preco PRATICADO ou custo do problema, nunca ficcao
  tiering_axis: string | null       # o eixo UNICO e legivel de escalonamento (nao matriz arbitraria de features)
  tiers: [string]                   # os nomes/papeis dos degraus
  value_logic_per_tier: [string]
  amount: null                      # SEMPRE null no artefato do plugin — o numero e do operador

risk_reversal:
  instrument: string                # garantia, periodo de teste, prova, pagamento por resultado
  what_the_brand_assumes: string
  operational_cost: string          # OBRIGATORIO — garantia sem custo declarado produz oferta que a
                                    # operacao nao sustenta, e oferta retirada custa mais credibilidade
                                    # do que nunca te-la oferecido.

bonuses:
  - bonus: string
    is_genuine: true                # bonus que so existe no discurso reprova o teste etico
scarcity:
  present: false
  cause: string | null              # OBRIGATORIO quando present: true. Escassez legitima tem CAUSA
                                    # declaravel (capacidade de atendimento, lote, janela de coorte).

objection_map:                      # do mapa do product-defense, na estrutura da oferta
  - objection: string
    answer: string
    proof_pillar_ref: string

naming:
  offer_name: string
  voice_ref: string                 # core/brand/04-brand-voice.md quando existe

ethics_test:                        # UM veredito por decisao persuasiva
  - decision: string
    verdict: "passed | blocked"
    reason: string                  # OBRIGATORIO
    compliance_xref: string | null  # core/compliance/ quando o regime regula — CROSS-REF, nunca duplicacao
```

## Estrutura canonica de um doc de oferta

```markdown
# Offer — {Nome da oferta}

**Rodada:** {run_id}. **Briefing:** v{X.Y.Z}. **Veredito etico:** {passed | passed_with_notes | blocked}.

## {secoes narrativas densas conforme os blocos acima}

{Prosa de estrategista comercial senior. Presente do indicativo, decisao narrada
nunca oferecida. Cada afirmacao de valor ancorada num pilar de prova.}

## Rastreabilidade

| Decisao | Ancora | Trecho literal da substancia |
|---|---|---|
| ... | ... | ... (product-defense / benchmark / briefing — NUNCA um framework) |
```

## Invariantes verificadas (pelo `offer-design-method`)

1. **Pilar por componente:** toda entrada de `value_stack[]` tem `proof_pillar_ref` resolvivel em `core/product-defense/`.
2. **Espaco negativo inviolado:** nenhuma afirmacao da oferta contradiz o que o product-defense declara que o produto **nunca** afirma.
3. **Framework com sinal:** toda entrada de `frameworks_applied[]` tem `signal_from_recon`.
4. **Preco sem numero:** `price_structure.amount` e `null`; a estrutura e a logica estao escritas.
5. **Garantia com custo:** `risk_reversal.operational_cost` nao-vazio quando ha instrumento.
6. **Escassez com causa:** `scarcity.cause` obrigatorio quando `present: true`.
7. **Veredito por decisao:** toda decisao persuasiva tem entrada em `ethics_test[]` com `reason`. Nenhuma pratica da tabela de reprovacao do metodo presente.
8. **Fonte datada:** toda afirmacao vinda da web carrega `source_url` + `observed_at`.
9. **Voz respeitada:** `01-copy-foundations.md` segue `core/brand/04-brand-voice.md` quando existe, e e **Nivel 3** no locale primario.
10. **Rodada imutavel:** um `{offer-id}/` fechado nao e reescrito — revisar e desenhar outra rodada.
11. **Degradacao declarada:** rodou sem `core/product-defense/`? `degraded_without_defense: true`, e a degradacao aparece no corpo.
12. **Rastreabilidade ancora na substancia, nunca no framework.** Uma decisao ancorada em "o framework manda" e a versao comercial do `decision_anchored_in_lens`.

## Finding de consumo

`offer_design_canonical_not_consulted` (`medium`, **gated**) — emitido pelo `wave-reviewer` quando `core/offer-design/` esta **canonizado** e a Lente 24 (Positioning) modela posicionamento comercial sem consultar a arquitetura da oferta. **Gated por canonizacao:** sem `pointed_from_briefing: true`, nao dispara — nem todo produto e vendido, e ferramenta interna nao tem oferta.
