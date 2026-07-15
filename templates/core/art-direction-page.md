---
core_artifact_id: "art-direction-page-{page_id}-{nanoid}"
canonical_topic: "art_direction"
art_doc_kind: "page"
page_id: "{page_id}"
client: "{client_id}"
expression_level: "{restrained | balanced | authorial | null}"
layer_progress: "{L0 | L1 | L2 | L3 | L4 | complete}"
image_mode: "{generated | placeholder}"
enrichment_status: "{status}"
created_at: "{timestamp}"
last_updated_at: "2026-07-14T05:02:20+00:00"
briefing_version_at_creation: "{briefing_version}"
briefing_version_at_last_update: "0.3.0"
pointed_from_briefing: false
pointed_from_anchors: []
silence_canonization_alert: false
canonization_alert_extended_until: null
related_lenses: ["lens-06-ui-macro", "lens-07-components", "lens-05-experience", "lens-31-surfaces"]
canonical_description: "{1-2 linhas: a direcao de arte desta pagina}"
---

# Art Direction — {Nome da pagina} ({page_id})

> **Superficie:** {marketing | interface}. **Paradigma/shell:** {herdado do 00-paradigm-map}. **Modo de imagem:** {generated | placeholder}.
> {se interface:} **Brand presence:** {quiet | subtle | expressive}.
> {se marketing:} **Expression level:** {restrained | balanced | authorial}.
> **CEGA A STACK** — nenhuma lib/framework/propriedade de plataforma. Element keys, nunca tags HTML.
> **Marketing:** decupa por secao narrativa. **Interface:** decupa por regiao de shell (`sidebar`/`canvas`/`table`/...) + estados (empty/loading/error) como cidadaos.

## Arco da pagina (L1)

{Densidade, espaco negativo, drama de escala tipografica, arco de contraste entre secoes.
 Prosa de diretor de arte. "A pagina respira: hero colossal -> prova densa -> CTA quieto."}

## Secoes

### {secao} — namespace `{secao}`

**Direcao (L2):**
{Narrativa milimetrica de composicao, hierarquia do olho, relacao figura/fundo. Cada
 elemento nomeado por element key (`{secao}.{elemento}`, regex canonica). Descricao de
 imagem por slot (alimenta image-prompt-craft OU vira spec de placeholder fiel).}

```yaml
# tokens da secao (L2) — referenciam semantic/reference de 03-brand-decisions; SEM hex solto
tokens:
  {secao}.{elemento}:
    color: {semantic-token}
    type: {semantic-token}
    space: {semantic-token}
```

```yaml
# spec de asset por slot de imagem (L2, v1.49.0+) — so em image_mode: generated.
# A narrativa acima diz o que a imagem MOSTRA; este bloco diz o que o ARQUIVO e.
# O que o gerador nao cumprir integralmente (video, compositing, transparencia recusada)
# vira entrada obrigatoria em assets/_asset-treatments.md.
asset_spec:
  element_key: "{secao}.{slot}"
  format: {webp | png | mp4}
  transparency_required: {true | false}
  target_dimensions: "{ex: 1536x1024 | aspect 16:9}"
  video_intent: {none | still_to_video}
```

**Texto final (por element key textual):**
{O texto do wireframe (linguagem primaria) adaptado a direcao de arte — o que o implementador usa.
 Mensagem fiel ao phrasebook; forma do diretor. Ex.: `{secao}.headline` -> "Texto final".}

**Motion (L3):**
{Marketing: reveals com easing personality, split-text, stagger, pinned scenes narradas —
 respeita o expression_level da pagina (authorial = repertorio pleno; balanced = reveals +
 UM momento-assinatura; restrained = reveals + micro-interacoes apenas). Motion fora do dial e drift.
 Interface: micro-feedback (hover/press/focus, toasts) + panel-state-transitions (skeleton,
 expansao/colapso), calmo e assinado sutilmente. Vocabulario capability-level, SEM lib.
 Degradacao prefers-reduced-motion: {o que vira estatico}.}

**Mobile (L4):**
{O que colapsa/reordena/substitui no touch. Deltas de token mobile. Interacoes touch.}

**Baseline de acessibilidade (v1.47.0+, inegociavel):**
{Contraste AA garantido pela paleta desta secao (texto 4.5:1, UI/grafico 3:1 — apontar pares de token que precisam de atencao); ordem de leitura/foco logica; alvos interativos alcancaveis por teclado com foco visivel; alt/label para midia e controles significativos; a degradacao prefers-reduced-motion acima cobre o eixo de movimento. Este baseline e parte do resultado inegociavel — o impl-reviewer verifica via `frontend_nfr_fidelity_gap`.}

**Resultado inegociavel:** {uma frase — o contrato de fidelidade (estetico + de acessibilidade) que o implementador persegue.}

---

{...repetir por secao...}

## Rastreabilidade

| Decisao | Ancora de projecao | Trecho literal (wireframe / brand-decisions / brand-universe) |
|---|---|---|
| ... | ... | ... (NUNCA a lente ou a referencia de inspiracao) |
