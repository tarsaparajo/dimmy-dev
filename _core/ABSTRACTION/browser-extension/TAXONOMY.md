# ABSTRACTION/browser-extension/TAXONOMY — Refinamentos de Abstracao para Browser Extensions

**Tipo:** Documento canonico — taxonomia de abstracao especifica para extensions de browser (Chrome / Firefox / Safari / Edge).
**Consumidor primario:** `abstraction-foresight` quando briefing detecta superficie browser extension.
**Companheiro:** `_core/ABSTRACTION/browser-extension/AXES_CATALOG.md`.
**Heranca canonica:** complementa `_core/ABSTRACTION/core/TAXONOMY.md`.

---

## Filosofia

Browser extensions sao **plataforma propria** com modelo de execucao radicalmente diferente:

1. **Multiplos contextos isolados executam simultaneamente.** Content Script (em pagina web do usuario), Background / Service Worker (gerenciado pelo browser, com lifecycle proprio), Popup (efemero — destruido ao fechar), Options page, DevTools page, Sidebar. Cada um e ambiente JS distinto que se comunica via message passing.
2. **Sandbox pesado.** Extension nao tem acesso direto ao DOM da pagina (Content Script tem acesso isolado), nem ao filesystem, nem a network sem permissions. Cross-origin restrito.
3. **Manifest V3 (Chrome) mudou tudo.** Background pages persistentes mortas → Service Worker com lifecycle de eventos. Remote code execution proibida. WebRequest API restrita. CSP rigida.
4. **Distribuicao via Store gatekeeping.** Chrome Web Store / Firefox Add-ons / Safari Extension Gallery / Edge Add-ons. Review process com restricoes pesadas (Manifest V3 compliance, declarado permissions, no remote code, content limits).
5. **Permissions runtime obrigatorias.** Usuario precisa aprovar cada permission. Permissions exageradas = rejection na review.
6. **Storage quotas pequenas.** chrome.storage.sync: 100KB total / 8KB por item. chrome.storage.local: 10MB. IndexedDB maior mas com cota.

---

## Camadas refinadas (sob lente extension)

### Provider (Strategy) — extension

Em extension, "Provider" tipicamente:
- **Backend proprio** (extension chama API via fetch from background script).
- **Auth provider** que suporta extension flow (Clerk Extension Auth, Firebase Auth com chrome.identity, custom OAuth via chrome.identity.launchWebAuthFlow).
- **Storage providers locais** (chrome.storage, IndexedDB, localStorage no content script com scope da pagina).

### External System — extension

Sistemas externos extension:
- API do backend proprio.
- Browser APIs (chrome.* / browser.* / WebExtensions API): tabs, bookmarks, history, downloads, contextMenus, alarms, notifications, identity, runtime.
- DOM da pagina visitada (via Content Script, com sandboxing).
- Native messaging (comunicacao com app nativo no host via NativeMessagingHost).

### Camadas novas (especificas extension)

#### Camada nova ext-1 — Execution Context

Extension tem **multiplos contextos** que rodam simultaneamente, cada um com regras proprias:

- **Background / Service Worker**: lifecycle gerenciado pelo browser (Chrome MV3: morre quando idle, acorda em events). Sem DOM, sem window, sem alert. Tem acesso a chrome.* APIs.
- **Content Script**: injetado em paginas web. Isolated world JS (nao polui escopo da pagina). Tem acesso ao DOM da pagina. Limitado em chrome.* APIs (so subset).
- **Popup**: efemero. HTML/JS proprio que vive enquanto popup aberto. Comunica com background via message passing.
- **Options page**: HTML/JS persistente quando aberto, igual a Popup mas em aba propria.
- **DevTools page**: rodando dentro do DevTools, tem acesso a inspectedWindow API.
- **Sidebar / Side Panel**: superficie persistente lateral (Chrome MV3).
- **Offscreen Document** (Chrome MV3 only): contexto invisivel para tarefas que exigem DOM (audio, video, parsing, clipboard) que SW nao pode fazer.

#### Camada nova ext-2 — Message Passing Layer

Contextos se comunicam via mensagens estruturadas:
- `chrome.runtime.sendMessage` / `onMessage` para extension-internal.
- `chrome.tabs.sendMessage` para content scripts especificos.
- `port = chrome.runtime.connect()` para canais persistentes.
- Native Messaging para apps nativos.

#### Camada nova ext-3 — Permissions Layer

Permissions declaradas em manifest + runtime grants. Subdivididas em:
- **Host permissions**: acesso a quais URLs (`<all_urls>`, `https://*.exemplo.com/*`).
- **API permissions**: quais chrome.* APIs (`tabs`, `bookmarks`, `storage`, `identity`).
- **Optional permissions**: pedidas em runtime (chrome.permissions.request).

#### Camada nova ext-4 — Storage Quota Layer

Storage com cotas explicitas:
- `chrome.storage.sync`: 100KB / 8KB por item, sincronizado entre devices via Google account.
- `chrome.storage.local`: 10MB.
- `chrome.storage.session`: 10MB, volatil (limpa ao fechar browser).
- IndexedDB: ate cota do origin.

---

## Padroes de composicao especificos de extension

| # | Padrao | Pergunta que responde | Exemplo |
|---|--------|------------------------|---------|
| e1 | **Bridge Pattern (Content ↔ Background)** | Como Content Script delega para background? | postMessage da pagina ↔ Content Script ↔ chrome.runtime.sendMessage ↔ Background |
| e2 | **Persistent Connection Port** | Como manter canal aberto entre contextos? | `port = chrome.runtime.connect({name: "x"})` + port.onMessage listeners |
| e3 | **Event-Driven Service Worker** | Como SW reage a eventos sem ficar always-on? | `chrome.runtime.onInstalled`, `chrome.alarms`, `chrome.tabs.onUpdated`, `chrome.storage.onChanged` listeners |
| e4 | **Content Script Injection Strategy** | Quando e como injetar content script? | `chrome.scripting.executeScript` programatic vs `content_scripts` declarativo (run_at: document_start / document_end / document_idle) |
| e5 | **Offscreen Document Bridge (MV3)** | Como SW executa tarefas DOM-dependent? | Offscreen Document de uso curto + close when done |
| e6 | **Native Messaging Host** | Como extension comunica com app nativo no OS? | `chrome.runtime.connectNative` + manifest JSON registrado no OS |
| e7 | **Cross-Browser Compatibility Shim** | Como suportar Chrome + Firefox + Safari + Edge com uma codebase? | `webextension-polyfill` OR codigo browser-detection-aware |

---

## Painel administrativo — componentes para extension

> Igual a mobile, painel admin de extension **vive no backend**. Extension consume via API.

| Componente | Manifestacao extension |
|------------|------------------------|
| Feature Flags | Remote Config via backend (chrome.storage.sync para cache local) |
| Auth | chrome.identity OR custom OAuth flow |
| Observability | Sentry/Bugsnag SDK para extension + reportar errors do SW + content script + popup |
| Versioning | Manifest version + auto-update controlado pela store |
| Sandbox/Test Mode | Unpacked extension (dev) vs Store-listed (prod) |
| Audit Logs | Eventos enviados para backend |

---

## Heuristicas especificas de extension

- **Service Worker NAO e singleton.** Esquecer disto e bug certo. SW morre quando idle, acorda em events. Nao usar variaveis globais para state — usar chrome.storage. Reinicio nao pode quebrar funcionalidade.

- **Content Script polui escopo da pagina se nao for isolado.** Manifest V3 isolated world por default. Variaveis globais em content script NAO vazam pra pagina — boa coisa. Mas DOM manipulado nao volta.

- **Permissions excessivas = rejection.** Pedir `<all_urls>` quando so precisa de `https://exemplo.com/*` = rejection. Optional permissions runtime e melhor que upfront em manifest.

- **`Manifest V3` proibe remote code.** `eval`, dynamic `<script src=...>`, JS remoto = rejection. CSP rigida. Codigo todo bundled no .crx.

- **chrome.tabs.query e expensive.** Filtrar especifico ao em vez de pegar all tabs.

- **Cross-origin requests so do background.** Content script nao pode fetch para outro origin sem CORS. Delegar para background via message passing.

- **Storage sync quota e pequena.** 100KB total. Para dados maiores, usar chrome.storage.local OR IndexedDB.

- **Popup destruido ao fechar.** State em popup nao persiste. Salvar em storage antes do close.

- **Long-running tasks no SW = OS pode matar.** Quebrar em chunks com `chrome.alarms` para retomar.

- **Native messaging exige host manifest no OS.** Configuracao do usuario nao-trivial (registry no Windows, file no macOS/Linux). Suportar instalacao guiada.

- **Update automatico via store muda comportamento.** Usuario nao decide. Migrations de schema local obrigatorias.

- **Web store review demora 1-7 dias.** Hotfix nao e instantaneo. Remote Config kill switch via backend ajuda.

- **Cross-browser exige WebExtensions API.** Chrome usa `chrome.*`, Firefox/Edge usam `browser.*` (promises native). Polyfill OR shim.

---

## Arquetipos de produto extension

### Arquetipo Ext-A — Productivity Standalone

**Contexto:** extension faz algo util sozinha (note-taking, password manager, ad blocker, color picker). Backend leve OU ausente.

**Combinacao base:**
- Storage local em chrome.storage.local + IndexedDB para dados maiores.
- Sync entre devices via chrome.storage.sync (limites pequenos) OR backend proprio.
- Auth opcional (sem login = dados so locais).
- Popup como main UI.

### Arquetipo Ext-B — DevTools Companion

**Contexto:** extension expande DevTools do browser (React DevTools, Vue DevTools, Redux DevTools).

**Combinacao base:**
- DevTools page como UI principal.
- `chrome.devtools.inspectedWindow.eval` para introspeccionar pagina.
- Background como mediador.
- Sem backend tipicamente.

### Arquetipo Ext-C — Browser Augmentation

**Contexto:** extension modifica paginas web visitadas (Grammarly, Honey, Pocket clip, screenshot tools).

**Combinacao base:**
- Content Script pesado.
- Background como API gateway.
- Backend proprio com sync.
- Permissions amplas (`<all_urls>` OR site-specific).

### Arquetipo Ext-D — Enterprise / Corporate

**Contexto:** extension distribuida via Enterprise Policy (GPO Windows, MDM macOS). Auth corporativa.

**Combinacao base:**
- Force-installed via Enterprise Policy.
- Auth SSO via chrome.identity OR custom enterprise flow.
- Configuracao gerenciada via Storage Managed (chrome.storage.managed — read-only, vem de policy).
- Sem store review (policy override).

### Arquetipo Ext-E — Replacement UI / Companion App

**Contexto:** extension e UI alternativa para web app maior (Asana clipper, Notion Web Clipper, Slack reminder).

**Combinacao base:**
- Backend = backend do produto principal.
- Auth = mesmo do produto principal.
- Popup como mini-app.
- Native messaging opcional para integrar com OS.

---

## Gatilhos de deteccao

### Modalidade explicita

- Termos: "browser extension", "Chrome extension", "Firefox add-on", "Safari Web Extension", "Edge add-on", "Manifest V3", "MV3".

### Modalidade implicita

- Briefing menciona "augmentar pagina web do usuario" -> Content Script.
- Briefing menciona "atalho de teclado global" -> Commands API.
- Briefing menciona "menu de contexto direito" -> contextMenus API.
- Briefing menciona "capturar texto / screenshot" -> tabs / scripting APIs.

---

## Anti-padroes especificos extension

- **Variavel global no Service Worker.** SW morre/renasce. State em variavel se perde. Usar chrome.storage.
- **Polling em vez de events.** SW vivo polling = bateria + matado em idle. Listener de event correto.
- **Permissions `<all_urls>` quando so precisa de subset.** Rejection.
- **eval / dynamic script.** Proibido em MV3.
- **Sync XMLHttpRequest no content script.** Bloqueia pagina + deprecated.
- **DOM modification massiva no document_idle.** Layout shift, jank na pagina. Usar IntersectionObserver, requestIdleCallback.
- **Esquecer cleanup ao desativar extension.** Listeners ativos no chrome.runtime.onSuspend.
- **Bundle do popup com 10MB.** Cold start lento. Code splitting + lazy load.

---

## Conexao com core e outras plataformas

### Heranca do core

11 camadas, 15 padroes, 14 heuristicas: aplicaveis com refinamentos.

### Refinamentos sobre o core

- 4 camadas novas (Execution Context, Message Passing, Permissions, Storage Quota).
- 7 padroes especificos.
- 13 heuristicas especificas.

### Cross-platform consistency (com backend)

- Auth: extension consome OAuth do backend. chrome.identity.launchWebAuthFlow.
- Feature Flag: extension consume Remote Config via backend (cache em chrome.storage).
- Cookies cross-origin: extension pode interceptar (com permissions) — uso responsavel.

### Cross-platform consistency (com mobile)

- Auth: tipicamente compartilha provider (Clerk, Auth0).
- State: cada surface tem storage proprio (chrome.storage vs SQLite mobile). Backend sync.

---

## Limites

- Decisao de **se** ter extension -> Architecture Gate / lens-31-surfaces.
- Decisao de **target browsers** (Chrome only vs cross-browser) -> Stack Gate.

---

## Referencias cruzadas

- **Core:** `_core/ABSTRACTION/core/TAXONOMY.md`
- **Axes:** `_core/ABSTRACTION/browser-extension/AXES_CATALOG.md`
- **Backend:** `_core/ABSTRACTION/backend-saas/`

## Historico de versoes

| Versao | Data | Mudancas |
|--------|------|----------|
| 1.0.0 | 2026-05-27 | v1.12.0 inicial. 4 camadas + 7 padroes + 13 heuristicas + 5 arquetipos + 8 anti-padroes. |
