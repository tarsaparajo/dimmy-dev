---
core_artifact_id: "brand-voice-{nanoid}"
canonical_topic: "brand_identity"
brand_doc_kind: "brand_voice"
stage_progress: "B7"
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
related_lenses: ["lens-29-content", "lens-05-experience", "lens-24-positioning"]
canonical_description: "A voz operacional da marca: quatro eixos com posicao e razao, modulacao por canal, lexico e pares certo/errado"
---

# Brand Voice (B7)

> **A fonte que TODO texto downstream consome.** O `01-brand-universe.md` declara voice & tone
> em nivel conceitual; este documento o OPERACIONALIZA para autores diferentes em momentos
> diferentes da pipeline. Em divergencia com `core/product-defense/`, o product-defense prevalece:
> ele governa **o que se afirma**; este governa **como se diz**.

## Os quatro eixos

{Cada eixo com POSICAO e RAZAO, projetada da substancia (persona do B0, restricoes de tom do
 product-defense, publico do briefing). Adjetivo nao dirige; eixo com posicao dirige.}

| Eixo | Posicao | Razao |
|---|---|---|
| Formalidade (cerimoniosa ... coloquial) | {posicao} | {razao ancorada na substancia} |
| Calor (reservada ... calorosa) | {posicao} | {razao} |
| Densidade (economica ... expansiva) | {posicao} | {razao} |
| Autoridade (consultiva ... assertiva) | {posicao} | {razao} |

## Modulacao por canal

{O que se desloca em cada canal, e o invariante que nao se desloca.}

| Canal | O que se desloca | Invariante |
|---|---|---|
| Microcopia de interface | {…} | {…} |
| Mensagem de erro e estado vazio | {…} | nunca culpa o usuario; nunca expoe erro tecnico cru |
| E-mail transacional | {…} | {…} |
| E-mail e conteudo de campanha | {…} | o espaco negativo do product-defense e inviolavel |
| Notificacao | {…} | uma acao clara; nunca duas |
| Texto legal e institucional | formalidade ao maximo | precisao acima de personalidade — a voz cede |

> **Fronteira declarada — texto model-facing NAO carrega voz de marca.** System prompt, descricao
> de campo, rubrica de judge e item de golden respondem a precisao semantica, nao a carater.
> Ver `skills/content-writing-protocol/SKILL.md` F2/F3.

## Lexico de voz

{Complementa — nunca duplica — o lexico canonico multilingue do product-defense, que governa
 TRADUCAO. Este governa ESCOLHA.}

**Prefere:** {termo — no lugar de {alternativa}}
**Evita:** {termo — porque {razao}}
**Construcoes proibidas:** {jargao, superlativo vazio, hedge que enfraquece}

## Pares certo/errado

{Minimo de OITO, cobrindo ao menos QUATRO canais. Cada um diz qual EIXO o errado violou.
 E a secao que mais ensina, porque e a unica verificavel por leitura direta.}

| Errado | Certo | Eixo violado |
|---|---|---|
| {…} | {…} | {…} |

## Rastreabilidade

| Decisao | Ancora | Trecho literal da substancia |
|---|---|---|
| {posicao do eixo} | {briefing / product-defense / brand-brief} | {citacao} |
