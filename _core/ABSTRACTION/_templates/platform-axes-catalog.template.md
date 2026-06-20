# ABSTRACTION/{platform}/AXES_CATALOG — Eixos de Abstracao Especificos para {Plataforma}

**Tipo:** Documento canonico — catalogo de eixos transversais de abstracao especificos para {Plataforma}.
**Consumidor primario:** `abstraction-foresight` (cruza eixos especificos com eixos genericos do core quando briefing detecta {plataforma}); `briefing-foresight` (saida schema-first sob demanda).
**Companheiro:** `_core/ABSTRACTION/{platform}/TAXONOMY.md`.
**Heranca canonica:** este catalogo **adiciona / refina** sobre `_core/ABSTRACTION/core/AXES_CATALOG.md` (18 eixos genericos). NAO duplica eixos genericos — apenas declara novos eixos especificos OU refinamentos de eixos genericos com vocabulario {plataforma}.

---

## Filosofia

[Paragrafo curto: por que {plataforma} tem eixos proprios alem dos 18 genericos. Tipicamente: recursos especificos (bateria, network, sandboxing), modelos operacionais distintos (background vs foreground, content script vs popup, daemon vs interactive), distribuicao restrita (app store gatekeeping, manifest validation, code signing).]

---

## Refinamentos dos eixos genericos sob lente {plataforma}

[Para cada eixo do `core/AXES_CATALOG.md` que se materializa de forma diferente em {plataforma}, declarar refinamento.]

### Refinamento do Eixo X — {Nome generico do eixo} sob lente {plataforma}

**Como o eixo se manifesta em {plataforma}:**
[Vocabulario especifico, gatilhos especificos.]

**Diferenca em relacao a outras plataformas:**
[O que e unico em {plataforma}.]

---

## Eixos novos especificos de {plataforma}

[Eixos que existem **apenas** em {plataforma} ou em familia de plataformas similares.]

### Eixo X — {Nome do eixo especifico}

**Pergunta que responde:** "{...}".

[Descricao curta + exemplos canonicos da plataforma + relacao com outros eixos do core.]

### Eixo Y — {Nome}

...

---

## Visao geral — composicao multi-plataforma

[Como eixos especificos desta plataforma compoem com eixos do core e de outras plataformas em produtos multi-superficie.]

---

## Contrato de uso pelo `abstraction-foresight`

[Como o agente do gate ondular consume este documento quando briefing detecta superficie {plataforma}.]

---

## Cross-platform consistency

[Regras de consistencia inter-plataforma para produtos multi-superficie. Ex.: "backend tem Tenant Abstraction; mobile precisa de Tenant Context Sync; se mobile nao sincroniza, drift de isolamento detectado."]

---

## Referencias cruzadas

- Core: `_core/ABSTRACTION/core/AXES_CATALOG.md`
- Taxonomy especifico: `_core/ABSTRACTION/{platform}/TAXONOMY.md`
- Protocolo do gate: `_core/ABSTRACTION_FORESIGHT_PROTOCOL.md`
- Indice: `_core/ABSTRACTION/README.md`

## Historico de versoes

| Versao | Data | Mudancas |
|--------|------|----------|
| 1.0.0 | 2026-05-27 | Versao inicial materializada em v1.12.0. |
