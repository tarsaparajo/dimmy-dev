# ABSTRACTION/browser-extension/AXES_CATALOG — Eixos de Abstracao para Browser Extensions

**Tipo:** Documento canonico — eixos transversais especificos para extensions.
**Companheiro:** `_core/ABSTRACTION/browser-extension/TAXONOMY.md`.

---

## Filosofia

Extensions tem eixos proprios derivados do modelo de execucao: contextos isolados, permissions runtime, manifest version, store gatekeeping, cross-browser portability.

---

## Refinamentos dos 18 eixos genericos sob lente extension

### Eixo 1 — Provider Abstraction em extension

Provider = backend proprio principalmente. Cross-origin restrito = sempre do background.

### Eixo 4 — Feature Abstraction em extension

Remote Config via backend; cache em chrome.storage. Store update demora 1-7 dias.

### Eixo 10 — Resource Abstraction em extension

Recursos: storage quota, message passing throughput, host permissions, CPU/memory do browser tab/process.

### Eixo 12 — Identity Abstraction em extension

chrome.identity API OR custom OAuth flow OR session compartilhada via cookie (com permissions).

### Eixo 14 — Execution Abstraction em extension

Modos: SW event-driven, Content Script injected, Popup ephemeral, Options persistent, DevTools, Offscreen Document.

### Eixo 17 — Event Abstraction em extension

Events nativos: chrome.tabs.onUpdated, chrome.runtime.onInstalled, chrome.storage.onChanged, chrome.alarms.onAlarm.

---

## Eixos novos especificos de extension

### Eixo ext-1 — Manifest Version Abstraction — "MV2 ou MV3"

Chrome deprecou MV2 em junho 2024. MV3 obrigatorio para Chrome. Firefox aceita MV2 e MV3. Decisao impacta APIs disponiveis.

### Eixo ext-2 — Browser Coverage Abstraction — "Chrome, Firefox, Safari, Edge"

Cross-browser exige WebExtensions API portavel + tooling especifico per store (Safari = XCode + Apple review).

### Eixo ext-3 — Distribution Channel Abstraction — "store publica vs enterprise policy vs unpacked dev"

Cada um tem regras + audiencia + speed de update diferentes.

### Eixo ext-4 — Host Permissions Scope Abstraction — "que sites pode tocar"

`<all_urls>` vs site-specific vs activeTab (so quando user clica) vs optional permissions runtime.

### Eixo ext-5 — Context Injection Strategy — "quando e como injetar content script"

Declarativo via manifest (run_at: start/end/idle) vs programatic via chrome.scripting.executeScript. World: isolated vs main.

### Eixo ext-6 — Storage Strategy Abstraction — "que API de storage usar"

chrome.storage.sync (cross-device, pequeno) vs local (10MB) vs session (volatil) vs IndexedDB (grande) vs cookies vs Web Storage no content script.

### Eixo ext-7 — Cross-Context Messaging Abstraction — "como contextos se falam"

sendMessage one-shot vs connect persistente vs port-based pub/sub vs externally_connectable.

### Eixo ext-8 — Native Messaging Abstraction — "comunicar com app nativo no OS"

NativeMessagingHost com host manifest registrado no OS. Instalacao guiada vs side-by-side com app principal.

### Eixo ext-9 — Update Strategy Abstraction — "como push updates"

Auto-update via store (default, demora dias para review + rollout) vs Remote Config kill switch (backend, instantaneo) vs enterprise force-push.

---

## Cross-platform consistency

| Eixo extension | Regra com backend |
|----------------|---------------------|
| Auth | chrome.identity ↔ OAuth backend. Token storage em chrome.storage.local com encryption. |
| Feature Flag | Remote Config backend ↔ chrome.storage local cache + onChanged listener. |
| Sync | Backend e source of truth. Extension sync via API REST/GraphQL. |
| Webhook receivers | Backend recebe webhooks; extension nao pode ser webhook target (sem URL publica). |

---

## Referencias cruzadas

- **Core:** `_core/ABSTRACTION/core/AXES_CATALOG.md`
- **Taxonomy:** `_core/ABSTRACTION/browser-extension/TAXONOMY.md`

## Historico de versoes

| Versao | Data | Mudancas |
|--------|------|----------|
| 1.0.0 | 2026-05-27 | v1.12.0 inicial. 6 refinamentos + 9 eixos novos especificos extension. |
