---
type: lens_portal_platform_axis_cross
lens_number: {NN}                                  # 01..32
lens_slug: "{slug-da-lente}"
platform_slug: "{backend-saas | mobile | browser-extension | desktop-native | cli-tool | embedded-iot}"
portal_version: "1.0.0"
last_updated_at: "{ISO-8601}"
plugin_introduced_at: "1.13.0"
---

# Portal Axis-Cross — Lente {NN}: {Nome da Lente} (sob lente {Plataforma})

**Tipo:** Documento canonico — refinamento de combinacoes de eixos da lente para uma plataforma especifica.
**Consumidor primario:** agente da lente quando produto detectado tem superficie {plataforma}.
**Heranca canonica:** complementa `_core/MODELING_PORTAL/core/lens-{NN}-{slug}/axis-cross.md`.
**Companheiro:** `_core/MODELING_PORTAL/platforms/{plataforma}/lens-{NN}/taxonomy.md`.

---

## Filosofia

[Por que os eixos desta lente combinam de forma diferente em {plataforma}. Exemplos: lens-09-variability em mobile prioriza Remote Config sobre Policy Engine; lens-17-observability em browser-extension prioriza Sentry Browser + chrome.storage logs sobre OpenTelemetry.]

---

## Refinamentos sobre o axis-cross core

### Arquetipos especificos da plataforma {plataforma}

[Arquetipos canonicos do produto **quando a lente toca esta plataforma especificamente**. Tipicamente sao adaptacoes dos arquetipos universais (A=Early, B=Mature, C=Regulado, D=AI-Native) para o contexto da plataforma + lente.]

### Combinacoes de alto risco especificas (anti-padroes cruzados)

[Combinacoes que so emergem quando lente toca esta plataforma.]

### Premature detection adicional

[Sinais de prematuridade que aparecem especificamente neste cruzamento lente + plataforma.]

### Regras de combinacao invalida adicionais

[Combinacoes formalmente impossiveis especificas desta combinacao.]

---

## Cross-platform consistency adicional

[Regras de consistencia inter-plataforma especificas para esta lente.]

---

## Referencias cruzadas

- **Core desta lente:** `_core/MODELING_PORTAL/core/lens-{NN}-{slug}/axis-cross.md`
- **Taxonomy plataforma:** `_core/MODELING_PORTAL/platforms/{plataforma}/lens-{NN}/taxonomy.md`
- **Indice:** `_core/MODELING_PORTAL/README.md`

## Historico de versoes

| Versao | Data | Mudancas |
|--------|------|----------|
| 1.0.0 | {ISO-8601} | Versao inicial. |
