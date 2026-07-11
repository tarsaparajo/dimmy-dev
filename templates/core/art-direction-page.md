---
core_artifact_id: "art-direction-page-{page_id}-{nanoid}"
canonical_topic: "art_direction"
art_doc_kind: "page"
page_id: "{page_id}"
client: "{client_id}"
layer_progress: "{L0 | L1 | L2 | L3 | L4 | complete}"
image_mode: "{generated | placeholder}"
enrichment_status: "{status}"
created_at: "{timestamp}"
last_updated_at: "{timestamp}"
briefing_version_at_creation: "{briefing_version}"
briefing_version_at_last_update: "{briefing_version}"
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

**Texto final (por element key textual):**
{O texto do wireframe (linguagem primaria) adaptado a direcao de arte — o que o implementador usa.
 Mensagem fiel ao phrasebook; forma do diretor. Ex.: `{secao}.headline` -> "Texto final".}

**Motion (L3):**
{Marketing: reveals com easing personality, split-text, stagger, pinned scenes narradas.
 Interface: micro-feedback (hover/press/focus, toasts) + panel-state-transitions (skeleton,
 expansao/colapso), calmo e assinado sutilmente. Vocabulario capability-level, SEM lib.
 Degradacao prefers-reduced-motion: {o que vira estatico}.}

**Mobile (L4):**
{O que colapsa/reordena/substitui no touch. Deltas de token mobile. Interacoes touch.}

**Resultado inegociavel:** {uma frase — o contrato de fidelidade que o implementador persegue.}

---

{...repetir por secao...}

## Rastreabilidade

| Decisao | Ancora de projecao | Trecho literal (wireframe / brand-decisions / brand-universe) |
|---|---|---|
| ... | ... | ... (NUNCA a lente ou a referencia de inspiracao) |
