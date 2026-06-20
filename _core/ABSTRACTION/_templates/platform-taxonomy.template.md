# ABSTRACTION/{platform}/TAXONOMY — Refinamentos de Abstracao para {Plataforma}

**Tipo:** Documento canonico — taxonomia de abstracao especifica para {Plataforma}.
**Consumidor primario:** `abstraction-foresight` (gate ondular, quando briefing detecta superficie {plataforma}); `briefing-ingest` / `briefing-foresight` (consultam quando narrativa toca {plataforma}); lentes `lens-01-domain`, `lens-12-integrations`, `lens-14-coupling`, `lens-15-opportunities` (passo 4.5).
**Companheiro:** `_core/ABSTRACTION/{platform}/AXES_CATALOG.md`.
**Heranca canonica:** este documento **adiciona / refina / sobrescreve** sobre `_core/ABSTRACTION/core/TAXONOMY.md`. NAO duplicar conteudo do core.

---

## Filosofia

[Paragrafo curto: por que abstracao em {plataforma} e diferente de abstracao backend SaaS. Tipicamente: lifecycle especifico, recursos diferentes (bateria, network instavel, sandboxing pesado), modelos de distribuicao distintos (app store gatekeeping, manifest validation), patterns idiomatic (MVVM em mobile, Service Worker em extension, etc.)]

---

## Camadas refinadas

[Sobre as 11 camadas do `core/TAXONOMY.md`, quais ganham nuance especifica em {plataforma}.]

### Camada X (refinada para {plataforma})

[Como a camada se materializa em {plataforma}. Vocabulario especifico. Exemplos canonicos.]

### Camadas novas (especificas de {plataforma})

[Camadas que existem apenas em {plataforma} — ex.: "Lifecycle Phase" em mobile, "Execution Context" em extension, "OS Integration Layer" em desktop.]

---

## Padroes de composicao especificos

[Padroes idiomatic da plataforma alem dos 15 do core. Ex.: "Repository Pattern" em mobile, "Bridge Pattern" entre content script e background em extension, "Service Layer + IPC" em desktop, "Command + Subcommand + Flag" em CLI.]

---

## Painel de abstracao — componentes administrativos especificos

[Componentes do admin / dashboard / config especificos da plataforma. Ex.: backend tem "Provider Registry" + "Routing Rules"; mobile tem "Remote Config" + "In-App Update Channel"; extension tem "Permissions Manifest" + "Storage Quota Monitor"; desktop tem "Auto-Update Channel" + "Code Signing Certificate"; CLI tem "Plugin Registry" + "Shell Completion Distribution".]

---

## Heuristicas especificas de {plataforma}

[Heuristicas que so fazem sentido em {plataforma}. Mesma forma das 14 heuristicas do core. Ex.:]

- **Heuristica 1.** Declaracao curta. Racional. Quando override e legitimo.
- **Heuristica 2.** ...

---

## Arquetipos de produto especificos de {plataforma}

[Arquetipos canonicos da plataforma — combinacoes tipicas que produtos reais adotam.]

### Arquetipo A — {Nome canonico}

**Contexto tipico:** ...
**Combinacao base:** ...
**Trade-offs:** ...
**Praticas recomendadas:** ...

### Arquetipo B — {Nome}

...

---

## Gatilhos de deteccao (briefing -> roteamento para este documento)

[Palavras-chave e padroes que disparam consulta a este documento.]

### Modalidade explicita

- Termos diretos: "iOS", "Android", "mobile app", "browser extension", "Chrome extension", etc.

### Modalidade implicita

- Padroes que implicam a plataforma sem nomea-la diretamente.

---

## Anti-padroes especificos de {plataforma}

[Anti-padroes que so aparecem em {plataforma}. Ex.: "Singleton de longa vida em service worker MV3", "Carga sincrona de Bridge em UI thread", "Storage sync em main thread".]

---

## Conexao com core e com outras plataformas

### Heranca do core

[Lista de camadas / padroes / heuristicas do core que esta plataforma **respeita integralmente**.]

### Refinamentos sobre o core

[Lista de camadas / padroes / heuristicas que esta plataforma **modifica ou refina**.]

### Cross-platform consistency

[Quando produto tem multiplas superficies, regras de consistencia inter-plataforma. Ex.: "se backend tem Feature Flag X, mobile precisa de Remote Config equivalente; sem isso, drift entre clients e servidor."]

---

## Limites

[O que NAO pertence a esta plataforma — coisas que parecem mobile mas pertencem ao backend, etc.]

---

## Referencias cruzadas

- Core: `_core/ABSTRACTION/core/TAXONOMY.md`
- Axes especifico: `_core/ABSTRACTION/{platform}/AXES_CATALOG.md`
- Protocolo do gate: `_core/ABSTRACTION_FORESIGHT_PROTOCOL.md`
- Indice: `_core/ABSTRACTION/README.md`

## Historico de versoes

| Versao | Data | Mudancas |
|--------|------|----------|
| 1.0.0 | 2026-05-27 | Versao inicial materializada em v1.12.0. |
