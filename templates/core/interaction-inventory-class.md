---
core_artifact_id: "interaction-inventory-{class}-{nanoid}"
canonical_topic: "interaction_inventory"
inventory_doc_kind: "class_inventory"
interaction_class: "{toast | error | tooltip | state | confirm}"
enrichment_status: "{status}"
voice_ref: "core/brand/04-brand-voice.md"
degraded_without_voice: false
gate_approved_at: "{timestamp}"
created_at: "{timestamp}"
last_updated_at: "{timestamp}"
briefing_version_at_creation: "{briefing_version}"
briefing_version_at_last_update: "{briefing_version}"
pointed_from_briefing: false
pointed_from_anchors: []
silence_canonization_alert: false
canonization_alert_extended_until: null
related_lenses: ["lens-05-experience", "lens-29-content", "lens-06-ui-macro"]
canonical_description: "Inventario declarado da classe {class}, com o texto rascunhado na voz da marca"
---

# Interaction Inventory — {classe}

> **DECLARA e RASCUNHA; nunca DECIDE.** A Lente 5 modela os seis estados, a Lente 29 o conteudo,
> a fatia o comportamento. Este e a ENTRADA deles.

## Entradas

{Cada uma com os oito campos. `source` e OBRIGATORIO: entrada sem fonte e entrada inventada,
 e entrada inventada vira componente construido que ninguem pediu.}

```yaml
entries:
  - surface: "{pagina/tela/regiao}"
    trigger: "{o que a dispara, em termos observaveis}"
    class: "{classe}"
    draft_text: |
      {o texto rascunhado NA VOZ, Nivel 3 no locale primario, sem travessao, sem emoji}
    severity: "{info|low|medium|high|critical}"
    recoverable: {true|false}
    next_step: "{OBRIGATORIO em erro — sempre ha um proximo passo}"
    downstream_owner: "{lens-05|lens-29|slice|implementation}"
    source: "{o trecho do briefing ou do wireframe}"
```

## Notas da classe

{Para ERRO: enumerado POR CAUSA, nunca por tela. Rede indisponivel e servidor inalcancavel sao
 entradas DISTINTAS — a fusao das duas foi o defeito medido em producao.
 Para DICA: cada entrada declara por que o rotulo nao resolve.
 Para ESTADO: os seis por regiao com dado, com inaplicabilidade declarada POR ESTADO.
 Para CONFIRMACAO: nomeia o que sera destruido — "tem certeza?" nao e guarda.}
