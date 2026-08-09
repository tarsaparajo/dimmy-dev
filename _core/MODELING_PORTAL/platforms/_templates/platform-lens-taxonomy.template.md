---
type: lens_portal_platform_taxonomy
lens_number: {NN}                                  # 01..32
lens_slug: "{slug-da-lente}"
platform_slug: "{backend-saas | mobile | browser-extension | desktop-native | cli-tool | embedded-iot}"
portal_version: "1.0.0"
last_updated_at: "{ISO-8601}"
plugin_introduced_at: "1.13.0"
---

# Portal Taxonomico — Lente {NN}: {Nome da Lente} (sob lente {Plataforma})

**Tipo:** Documento canonico de refinamento de lente para uma plataforma especifica.
**Consumidor primario:** agente da lente quando produto detectado tem superficie {plataforma}.
**Consumidores secundarios:** phase-2-orchestrator, evolving-feature, evolving-bugfix, wave-reviewer (categoria `lens_portal_compliance`).
**Heranca canonica:** este documento **complementa** `_core/MODELING_PORTAL/core/lens-{NN}-{slug}/taxonomy.md`. NAO duplicar conteudo do core.
**Companheiro:** `_core/MODELING_PORTAL/platforms/{plataforma}/lens-{NN}/axis-cross.md`.

---

## Filosofia

[Por que esta lente tem nuances especificas em {plataforma}. Exemplos: lens-12-integrations em browser-extension tem Manifest V3 + permissions; lens-05-experience em mobile tem dark mode + dynamic type + safe area; lens-23-platform em embedded-iot tem RTOS + power budgets.]

---

## Refinamentos sobre o core

### Vocabulario canonico adicional / sobrescrito em {plataforma}

[Termos especificos da plataforma que o output da lente deve usar quando produto tem esta superficie. Sobrescritos = quando termo do core ganha sentido diferente nesta plataforma.]

### Praticas adicionais especificas de {plataforma}

[Praticas que so fazem sentido quando lente toca esta superficie.]

### Anti-padroes adicionais especificos de {plataforma}

[Anti-padroes que so aparecem quando lente toca esta superficie.]

### Gatilhos de deteccao adicionais

[Sinais no briefing que indicam lente + plataforma se combinando.]

### Heuristicas adicionais especificas de {plataforma}

[Heuristicas que so se aplicam neste cruzamento de lente + plataforma.]

---

## Cross-platform consistency

[Quando produto tem multiplas superficies, regras de consistencia entre {plataforma} e outras superficies para esta lente especificamente.]

---

## Referencias cruzadas

- **Core desta lente:** `_core/MODELING_PORTAL/core/lens-{NN}-{slug}/taxonomy.md`
- **Axis-cross plataforma:** `_core/MODELING_PORTAL/platforms/{plataforma}/lens-{NN}/axis-cross.md`
- **Portal de abstracao da plataforma:** `_core/ABSTRACTION/{plataforma}/`
- **Indice:** `_core/MODELING_PORTAL/README.md`

## Historico de versoes

| Versao | Data | Mudancas |
|--------|------|----------|
| 1.0.0 | {ISO-8601} | Versao inicial. |
