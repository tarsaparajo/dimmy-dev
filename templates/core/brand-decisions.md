---
core_artifact_id: "brand-decisions-{nanoid}"
canonical_topic: "brand_identity"
brand_doc_kind: "brand_decisions"
stage_progress: "B4"
concept_phase: "concretization"
enrichment_status: "{status}"
expressiveness_target: "{target}"
created_at: "{timestamp}"
last_updated_at: "{timestamp}"
briefing_version_at_creation: "{briefing_version}"
briefing_version_at_last_update: "{briefing_version}"
pointed_from_briefing: false
pointed_from_anchors: []
silence_canonization_alert: false
canonization_alert_extended_until: null
related_lenses: ["lens-06-ui-macro", "lens-07-components", "lens-24-positioning"]
canonical_description: "Concretizacao NOMEADA da marca: paleta com hex, tipografia nomeada, tokens reference/semantic"
---

# Brand Decisions (B4)

> **Fase:** concretization — o UNICO doc de marca que carrega hex e nome de fonte.
> A selecao SUPRE o conceito aprovado em `01-brand-universe.md` (conceito precede selecao).

## Paleta

{Cada cor: papel (primary/accent/neutral/support), hex, e a regra de uso. A cor
 REALIZA a temperatura/relacao do mundo de cor conceitual do B2 — nao inventa.}

| Papel | Token (reference) | Valor | Regra |
|---|---|---|---|
| ... | `color.{nome}` | `#......` | ... |

## Tipografia

{Fontes NOMEADAS (a busca que supre o carater tipografico do B2) + fallbacks + escala
 e drama. Cada fonte: papel (display/text/mono), nome, fallback stack conceitual.}

## Direcao de logo

{A spec concreta de execucao da logomarca decidida no B3 — variantes, area de protecao,
 tamanho minimo, comportamento em cor.}

## Regras operacionais de imagem

{Como as imagens do universo se materializam: contraste, grain, grading, tratamento —
 as regras que o image-prompt-craft e o implementador respeitam.}

## Temperamento de motion (preview para art-direction)

{A fisica de movimento da marca em uma frase — seca/expo, elastica, calma. A art-direction
 (L0/L3) herda isto como pre-decisao de temperamento.}

## Tokens (reference -> semantic)

```yaml
# Camada reference (primitivos nomeados pela marca)
reference:
  color:
    ink: "#......"
    paper: "#......"
    accent: "#......"
  font:
    display: "{nome}"
    text: "{nome}"
  space:
    unit: "{base}"
# Camada semantic (papel -> aponta reference); a art-direction estende para component
semantic:
  surface.page: color.paper
  text.heading: color.ink
  action.primary: color.accent
```

## Rastreabilidade

| Decisao | Ancora de projecao | Trecho literal (universo B2 / brief) |
|---|---|---|
| ... | ... | ... (a selecao ancora no CONCEITO aprovado, nunca em disponibilidade) |
