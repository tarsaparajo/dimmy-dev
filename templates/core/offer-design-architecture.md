---
core_artifact_id: "offer-design-{offer-id}-architecture-{nanoid}"
canonical_topic: "offer_design"
offer_doc_kind: "architecture"
offer_id: "{offer-id}"
run_id: "{run_id}"
enrichment_status: "{status}"
ethics_verdict: "{passed | passed_with_notes | blocked}"
price_decision_owner: "operator"
degraded_without_defense: false
created_at: "{timestamp}"
last_updated_at: "{timestamp}"
briefing_version_at_creation: "{briefing_version}"
briefing_version_at_last_update: "{briefing_version}"
pointed_from_briefing: false
pointed_from_anchors: []
silence_canonization_alert: false
canonization_alert_extended_until: null
related_lenses: ["lens-24-positioning", "lens-09-variability", "lens-19-cost"]
canonical_description: "A arquitetura da oferta {offer-id}: value stack com prova, estrutura de preco sem o numero, reversao de risco com custo"
---

# Offer — {Nome da oferta}

> **Rodada DATADA IMUTAVEL.** Revisar e desenhar outra rodada, nunca editar esta.
> Em divergencia com `core/product-defense/`, o defeito e da oferta.

## Trabalho a ser feito

{O que o comprador contrata este produto para fazer, e o CUSTO DE NAO FAZER — a ancora
 legitima de valor.}

## Value stack

{Cada componente com o valor que carrega e o PILAR DE PROVA que o sustenta.
 Componente sem pilar e promessa, e promessa no stack corroi a credibilidade.}

| Componente | Valor que carrega | Pilar de prova |
|---|---|---|
| {…} | {…} | `core/product-defense/01-defense-core.md#{pilar}` |

## Frameworks aplicados

| Framework | Sinal do R0 que o pede | Validado na web |
|---|---|---|
| {slug} | {o sinal} | {nao / source_url + observed_at} |

## Estrutura de preco

{Ancoragem (sobre preco PRATICADO ou custo do problema, nunca ficcao), eixo UNICO de
 escalonamento, os degraus e a logica de valor por degrau.}

> **O numero e decisao do operador.** O plugin desenha a estrutura e a logica, e para.

## Reversao de risco

| Campo | Valor |
|---|---|
| Instrumento | {garantia / periodo de teste / prova / pagamento por resultado} |
| O que a marca assume | {…} |
| **Custo operacional** | {OBRIGATORIO — garantia sem custo produz oferta que a operacao nao sustenta} |

## Bonus e escassez

{Bonus genuinos. Escassez SO com CAUSA declarada (capacidade, lote, janela de coorte) —
 escassez fabricada reprova o teste etico.}

## Objecoes e respostas

| Objecao | Resposta | Pilar de prova |
|---|---|---|
| {…} | {…} | {…} |

## Naming

{Como a oferta se chama, na voz de `core/brand/04-brand-voice.md`.}

## Teste etico — o veredito por decisao

> *Esta decisao continuaria correta para o comprador se ele soubesse tudo o que nos sabemos?*

| Decisao | Veredito | Razao | Cross-ref compliance |
|---|---|---|---|
| {…} | {passed / blocked} | {…} | {null ou `core/compliance/…`} |

## Rastreabilidade

| Decisao | Ancora | Trecho literal da substancia |
|---|---|---|
| {…} | {…} | {product-defense / benchmark / briefing — NUNCA um framework} |
