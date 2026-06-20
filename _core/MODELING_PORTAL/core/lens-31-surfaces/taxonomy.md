---
type: lens_portal_taxonomy
substrate_status: monolith
lens_number: 31
lens_slug: "surfaces"
lens_name: "Modelagem de Superficies de Cliente, Distribuicao e Ciclo de Vida"
wave: 5
portal_version: "1.1.0"
last_updated_at: "2026-05-28"
plugin_introduced_at: "1.13.0"
plugin_compatible_since: "1.13.0"
---

# Portal Taxonomico — Lente 31: Modelagem de Superficies de Cliente, Distribuicao e Ciclo de Vida

**Tipo:** Documento canonico de lente.
**Consumidor primario:** agente `lens-31-surfaces`.
**Consumidores secundarios:** `phase-2-orchestrator`, `evolving-feature`, `evolving-bugfix`, `wave-reviewer`, `spec-reviewer`, `portal-reviewer`.
**Companheiro:** `_core/MODELING_PORTAL/core/lens-31-surfaces/axis-cross.md`.

---

## Filosofia

Esta lente modela **superficies de cliente, distribuicao e ciclo de vida** como cidadaos de primeira classe — reconhecendo que mobile, extensao de browser, desktop e plugins de plataformas hospedeiras (WordPress) tem **idiossincrasias arquiteturais proprias** (distribuicao via review humano, sandboxing, ciclos de release fora do controle do produto, monetizacao especifica) que **nao cabem implicitly em lens-6 (UI Macro) ou lens-7 (Components)**.

**Inclui webhook receivers como superficie de SAIDA do produto** (endpoints que terceiros registram para receber notificacoes), nao apenas integration interna.

**Sinergia com Architecture Decision Gate.** O Gate decide quais superficies + relacao entre elas + postura nas decisoes transversais. Esta lente modela **COMO cada superficie funciona, QUAIS decisoes transversais existem, QUAIS artefatos a modelagem produz**.

**Posicionamento canonical:** Onda 5, entre **lens-5 (Experience define personas + jornadas)** e **lens-6 (UI Macro projeta experiencia em arquitetura visual por superficie)**. lens-31 define o **mapa de superficies** que jornadas atravessam.

**3 Artefatos canonicos:**

1. **Mapa de Superficies do Produto.** Cada superficie listada com:
   - Descricao
   - Papel no produto (primaria / complementar / opcional)
   - Publico-alvo dentro daquela superficie
   - Relacao com outras superficies

2. **Conjunto de Decisoes Transversais.** 7 decisoes que afetam todas as superficies simultaneamente:
   - Auth unificada
   - Versionamento API multi-superficie
   - Fragmentacao de versao aceita
   - Reuso de codigo entre superficies
   - Offline e sync
   - Telemetria por superficie
   - Release coordenado

3. **Modelagem Detalhada por Superficie.** Cada uma com:
   - Eixos de decisao internos
   - Restricoes e idiossincrasias
   - Interacao com decisoes transversais
   - Artefatos de saida

**6 Superficies em profundidade + Template para futuras:**

- **Web** (parcial em lens-6 + atualizacao instantanea + sem review loja + SEO + Web Push limitado)
- **Mobile Nativo (iOS + Android)** (review humano + IAP 15-30% + APNs/FCM + deep linking + ATT iOS + fragmentacao 12-24 meses)
- **Mobile Hibrido (React Native, Flutter, Capacitor, Ionic, KMP, MAUI)** (code push CodePush/EAS Update + ponte JS-nativo)
- **Extensao Browser (Chrome MV3, Firefox, Safari, Edge)** (manifest review + service worker terminavel + CSP rigida + contexts)
- **Desktop (Electron, Tauri, Nativo, PWA Instalavel)** (assinatura codigo + notarization Apple obrigatoria 2020 + auto-update Squirrel/Sparkle)
- **Plugin WordPress** (WordPress.org review + GPL + matriz PHP × WP + hooks fragile)
- **Webhook Receivers (saida)** (HMAC signature + retry exponential backoff + payload contrato publico)

**Posicao na Pipeline:**
- **Onda:** 5 (Surfaces + Interaction)
- **Predecessoras:** Lente 5 (Experience — personas + jornadas), Lente 9 (Variability — entitlements per surface)
- **Sucessoras:** Lente 6 (UI Macro — projeta arquitetura por superficie), Lente 7 (Components — cross-runtime), Lente 17 (Observability — telemetria multi-surface), Lente 25 (Release Engineering — coordenacao multi-surface), Lente 12 (Integrations — webhook receivers como output)
- **Fase 2 pos-Stack Gate:** Sim — Mobile framework + Desktop framework + Push provider + IAP provider sao stack-specific.

---

## Metodos e frameworks aplicaveis

### Authentication patterns per surface

- **OAuth 2.0 (RFC 6749) + OAuth 2.1 (draft).** Foundational.
- **PKCE (Proof Key for Code Exchange, RFC 7636).** Mobile + extension + desktop.
- **Authorization Code Flow.** Web standard.
- **Device Authorization Flow (RFC 8628).** Devices without browser.
- **Sign in with Apple.** iOS / macOS / web.
- **Sign in with Google.** Android + cross-platform.
- **WebAuthn / Passkeys.** Phishing-resistant.
- **chrome.identity API.** Browser extension OAuth.
- **App-attached auth tokens.**

### Token Storage per Surface

- **iOS Keychain.** Secure storage.
- **Android EncryptedSharedPreferences.** Secure storage.
- **chrome.storage.local / sync / session.** Browser extension.
- **Electron safeStorage.** Desktop encrypted storage.
- **localStorage / sessionStorage / IndexedDB (web).**
- **Tauri secure-storage plugin.**

### API Versioning per Surface

- **Semver per API.**
- **Sunset HTTP header (RFC 8594).** Deprecation signal.
- **Deprecation HTTP header (RFC 9745 draft).** Alongside Sunset.
- **Path versioning (/v1, /v2).**
- **Header versioning (Accept-Version).**
- **Content negotiation.**
- **Stripe-style date-based versioning.**
- **Minimum supported version per surface.**

### Mobile Architectures

- **MVVM (Model-View-ViewModel).** Microsoft pattern.
- **MVI (Model-View-Intent).** Unidirectional.
- **TCA (The Composable Architecture, PointFree).** Swift modern.
- **Coordinator Pattern.** Navigation abstraction.
- **VIPER.** View-Interactor-Presenter-Entity-Router.
- **Clean Architecture (Uncle Bob).** Mobile adapted.
- **Redux for Mobile.** Re-Swift, MobX-State-Tree.

### Mobile State Management

- **Combine (iOS / Swift).** Apple's reactive.
- **Flow (Kotlin).** Kotlin reactive.
- **RxSwift / RxKotlin.** Reactive Extensions.
- **Riverpod (Flutter).**
- **Provider (Flutter).**
- **GetX (Flutter).**
- **Bloc (Flutter).**
- **MobX (RN).**
- **Zustand for RN.**

### Mobile Persistence

- **Core Data (iOS).**
- **SwiftData (iOS 17+).**
- **Realm.** Cross-platform.
- **SQLite + native wrappers.**
- **Room (Android Jetpack).**
- **GRDB (iOS SQLite wrapper).**
- **WatermelonDB (RN).**
- **MMKV (Tencent).** Key-value fast.
- **AsyncStorage (RN legacy).**

### Push Notifications

- **APNs (Apple Push Notification service).**
- **FCM (Firebase Cloud Messaging).**
- **Web Push Protocol (RFC 8030).**
- **Capacitor Push.**
- **Expo Push.**
- **OneSignal.** Cross-platform service.
- **Pusher Beams.**
- **Airship.**
- **Notifee (RN).** Local + remote.

### Deep Linking

- **Universal Links (iOS).** Domain-verified.
- **App Links (Android).** Digital Asset Links.
- **Custom URL Schemes.** Legacy.
- **Deferred Deep Linking.** Branch, AppsFlyer.
- **Web → App handoff.**
- **Smart Banners.** App promotion banners.

### In-App Purchase (IAP)

- **Apple StoreKit / StoreKit 2.**
- **Google Play Billing Library v6+.**
- **RevenueCat.** Subscription management cross-platform.
- **Adapty.** Subscription management cross-platform.
- **Subscription Patterns.**
- **Restoring Purchases.**
- **Family Sharing (Apple).**
- **In-App Purchase commission** 15-30% (small business 15%, standard 30%).

### Mobile Permissions

- **iOS permissions runtime.** Camera, Location, Notifications, Photos, Contacts, Microphone, FaceID/TouchID.
- **Android permissions.** Install-time + Runtime (since 6.0 Marshmallow).
- **App Tracking Transparency (ATT) iOS 14.5+.** Mandatory consent.
- **Privacy Manifests (Apple).** Required since Spring 2024.
- **Data Safety Section (Google Play).** Required since 2022.

### Biometric Auth

- **Face ID / Touch ID (Apple).**
- **BiometricPrompt (Android).**
- **WebAuthn / Passkeys.** Phishing-resistant.
- **Local Authentication framework (iOS).**

### Browser Extension APIs

- **Manifest V3 (Chrome canonical 2024+).**
- **Manifest V2 (deprecated June 2024 Chrome).**
- **chrome.storage.local / chrome.storage.sync / chrome.storage.session.**
- **chrome.runtime / chrome.tabs / chrome.scripting.**
- **chrome.declarativeNetRequest (MV3 alternative to webRequest).**
- **chrome.alarms (MV3 service worker).**
- **chrome.identity API (OAuth).**
- **Content Scripts / Background (service worker MV3) / Popup / Options / Side Panel API / DevTools.**
- **Native Messaging Host.**
- **chrome.sidePanel API.**
- **Offscreen Documents API.**

### Extension Cross-Browser

- **WebExtension polyfill (Mozilla).**
- **Browser compat tables MDN.**
- **Plasmo Framework.** Modern extension framework.
- **WXT.** Modern extension framework.
- **Vite Plugin Web Extension.**
- **CRXJS Vite Plugin.**
- **Chrome Web Store / Firefox AMO / Safari App Extensions / Edge Add-ons.**

### Desktop Frameworks

- **Electron.** Chromium embedded (~150-300MB).
- **Tauri 2.0.** Rust + system webview (~50MB).
- **Wails (Go).** Go + webview.
- **Neutralino.** JS + system webview lightweight.
- **NW.js (Node-Webkit).** Predecessor of Electron.
- **.NET MAUI.** Microsoft cross-platform.
- **Avalonia.** .NET cross-platform.
- **Flutter Desktop.**
- **Qt.** C++ cross-platform.
- **GTK + GNOME.** Linux.
- **WebView2 (Microsoft).** Modern Windows embedding.
- **WKWebView (Apple).**

### Desktop Auto-Update

- **Squirrel.Windows / Squirrel.Mac.** Electron pattern.
- **Sparkle (macOS).** Apple-focused.
- **Tauri updater.** Built-in.
- **WinSparkle.** Sparkle for Windows.
- **Electron-builder + electron-updater.** Modern Electron.

### Desktop Distribution

- **Direct download.** Self-hosted.
- **MSI (Microsoft Installer).**
- **MSIX (modern Windows package).**
- **DMG (macOS Disk Image).**
- **PKG (macOS installer).**
- **AppImage (Linux universal).**
- **Snap (Canonical).**
- **Flatpak (Linux universal).**
- **DEB / RPM packages.**
- **Mac App Store + Microsoft Store + Snap Store + Flathub.**

### Code Signing

- **Apple Notarization (mandatory since 2020 for macOS).**
- **Apple Developer ID Application Certificate.**
- **Windows Code Signing (Authenticode).**
- **Windows EV (Extended Validation) certificates.** Reduce SmartScreen alerts.
- **Linux signature (GPG).**

### WordPress Plugin Development

- **WordPress.org Plugin Directory.** Review process (semanas).
- **GPL License mandatory (WordPress.org).**
- **Plugin licensing models.** Free / Freemium / Premium / SaaS.
- **Gutenberg Block Editor.** Modern React-based.
- **Classic Editor / TinyMCE.** Legacy.
- **WP REST API.**
- **WP-CLI.** Command-line.
- **Action Hooks + Filter Hooks.** WordPress extensibility.
- **PHP version compatibility.** 7.4 EOL Nov 2022, 8.0+ recommended, 8.2+ modern.
- **WordPress version compatibility.** 5.x legacy, 6.x current.
- **Plugin update systems.** WP.org auto-update / EDD Software Licensing / Freemius / WPMU DEV.
- **License management.** Lemon Squeezy / Paddle / EDD / Freemius.

### WordPress Plugin Integration

- **WooCommerce hooks.**
- **Elementor extensions.**
- **Yoast SEO integration.**
- **WPML / Polylang i18n.**
- **Multisite compatibility.**

### Webhook Producer Infrastructure

- **Svix.** Webhook delivery service.
- **Hookdeck.** Webhook engineering platform.
- **Convoy.** Open source webhook gateway.
- **Inngest.** Event-driven workflow.
- **Standard Webhooks spec.** Industry standard.
- **CloudEvents spec.** CNCF event standard.

### Webhook Signature Standards

- **HMAC-SHA256.** Standard.
- **Stripe-style signature.** timestamp + signature header.
- **HTTP Signatures RFC 9421.**
- **WebSub / PubSubHubbub.** RSS/Atom push (RFC 5023, RFC 7012).

### Sync Libraries (Offline + Sync)

- **Yjs.** CRDT library.
- **Automerge.** CRDT library.
- **WatermelonDB.** Offline-first DB.
- **RxDB.** Reactive DB.
- **PowerSync.** Sync layer.
- **Replicache.** Local-first sync.
- **ElectricSQL.** Postgres sync.
- **TinyBase.** Local data store.
- **CouchDB + PouchDB.** Sync replication.
- **CRDT vs OT (Operational Transformation).** Tradeoffs.

### Surface Analytics + Crash Reporting

- **Sentry.** Cross-surface error tracking + RUM.
- **Crashlytics (Firebase).** Mobile-focused.
- **Bugsnag.** Cross-platform.
- **AppCenter (Microsoft).** Now sunset Mar 2025.
- **Datadog Mobile RUM.** Enterprise.
- **New Relic Mobile.**
- **Embrace.** Mobile observability.
- **Instabug.** Mobile feedback + bugs.

### Cross-Surface State Sync

- **Continuity-style (Apple).** Handoff + Universal Clipboard + AirDrop.
- **Account-based state sync.** Server-side as source of truth.
- **iCloud Sync (Apple).** Native CloudKit.
- **Firebase Realtime DB / Firestore.** Cross-platform sync.

### Surface Lifecycle Stages

- **Pre-Launch.** TestFlight, Internal testing.
- **Soft Launch.** Geo-limited / closed beta.
- **Launch.** Public release.
- **Maintenance.** Bug fixes + features.
- **Sunset / Deprecation.** EOL communication.

### Web-specific (additional to lens-6)

- **PWA Installability.** Manifest + Service Worker.
- **Web Push (Web Push Protocol RFC 8030).**
- **Background Sync API.**
- **Web Share API.**
- **File System Access API.**
- **Web Bluetooth API.**
- **Web USB API.**
- **Web NFC API.**

### Additional Surfaces patterns

- **CLI (Command-Line Interface).** oclif, Commander.js, Cobra (Go), Click (Python).
- **SDK as Product.** Library distribution patterns.
- **Smart TV.** Apple TV (tvOS) / Android TV / LG webOS / Samsung Tizen / Roku.
- **watchOS / Wear OS.** Wearables.
- **Slack App.** Bot + Workflow Builder.
- **Salesforce AppExchange.** Apex / LWC.
- **Figma Plugin.** Plugin API.
- **VS Code Extension.** TypeScript + Webview.
- **Shopify App.** Embedded admin + Polaris UI.
- **Microsoft Teams Apps.** Bots + Tabs.
- **Zoom Apps.** SDK + OAuth.
- **Discord Bots.** Discord.js / Discord.py.
- **Chrome OS / ChromeOS Apps.**
- **Wear OS / Tizen / KaiOS.** Watch surfaces.

---

## Vocabulario canonico

### Posicionamento

- **Mapa de Superficies / Decisoes Transversais / Modelagem Detalhada por Superficie.**
- **Architecture Decision Gate.**

### Decisoes Transversais (7)

- **Auth unificada / Versionamento API multi-superficie / Fragmentacao de versao aceita / Reuso de codigo / Offline+Sync / Telemetria / Release coordenado.**

### Auth

- **OAuth 2.0 / 2.1 / PKCE RFC 7636 / Device Flow RFC 8628.**
- **Sign in with Apple / Sign in with Google / WebAuthn Passkeys.**
- **iOS Keychain / Android EncryptedSharedPreferences / chrome.storage / Electron safeStorage.**

### Mobile Native

- **Swift+SwiftUI / Kotlin+Jetpack Compose / MVVM / MVI / TCA / Coordinator / VIPER / Clean Architecture.**
- **Combine / Flow / RxSwift / RxKotlin.**
- **Core Data / SwiftData / Realm / Room / SQLite / GRDB / WatermelonDB / MMKV.**

### Mobile Hybrid

- **React Native + Expo / Flutter / Capacitor / Ionic / KMP / MAUI / Cordova (legacy).**
- **CodePush / EAS Update / Capacitor Live Updates.**

### Push

- **APNs / FCM / Web Push Protocol / OneSignal / Pusher Beams / Airship / Notifee.**

### Deep Linking

- **Universal Links (iOS) / App Links (Android) / Custom URL Schemes / Branch / AppsFlyer.**

### IAP

- **StoreKit 2 / Google Play Billing Library / RevenueCat / Adapty / 15-30% commission.**

### Permissions

- **iOS runtime permissions / Android runtime+install-time / App Tracking Transparency (ATT) iOS 14.5+ / Privacy Manifests / Data Safety Section.**

### Biometric

- **Face ID / Touch ID / BiometricPrompt / WebAuthn / Passkeys.**

### Browser Extension

- **Manifest V3 / V2 deprecated.**
- **chrome.storage / chrome.runtime / chrome.tabs / chrome.scripting / chrome.declarativeNetRequest / chrome.alarms / chrome.identity / chrome.sidePanel / Offscreen Documents API.**
- **Content Scripts / Background (service worker) / Popup / Options / Side Panel / DevTools.**
- **Native Messaging Host.**
- **Plasmo / WXT / Vite Plugin Web Extension / CRXJS.**

### Desktop

- **Electron / Tauri 2.0 / Wails (Go) / Neutralino / NW.js (legacy).**
- **.NET MAUI / Avalonia / Flutter Desktop / Qt / GTK.**
- **WebView2 / WKWebView.**

### Desktop Auto-Update

- **Squirrel.Windows / Squirrel.Mac / Sparkle / Tauri updater / WinSparkle / electron-updater.**

### Desktop Distribution

- **MSI / MSIX / DMG / PKG / AppImage / Snap / Flatpak / DEB / RPM.**
- **Mac App Store / Microsoft Store / Snap Store / Flathub.**

### Code Signing

- **Apple Notarization (mandatory 2020+) / Developer ID / Windows Authenticode / EV certificates.**

### WordPress

- **WordPress.org Plugin Directory review / GPL mandatory.**
- **Gutenberg Block Editor / WP REST API / WP-CLI / Action Hooks / Filter Hooks.**
- **PHP 7.4 EOL / 8.0+ / 8.2+ / WP 5.x / 6.x compatibility matrix.**
- **WP.org auto-update / EDD Software Licensing / Freemius / WPMU DEV / Lemon Squeezy / Paddle.**

### Webhook Producer

- **Svix / Hookdeck / Convoy / Inngest.**
- **Standard Webhooks spec / CloudEvents spec.**
- **HMAC-SHA256 / Stripe-style signature / HTTP Signatures RFC 9421 / WebSub.**

### Sync Libraries

- **Yjs / Automerge / WatermelonDB / RxDB / PowerSync / Replicache / ElectricSQL / TinyBase / CouchDB+PouchDB.**
- **CRDT vs OT (Operational Transformation).**

### Surface Analytics

- **Sentry / Crashlytics / Bugsnag / AppCenter (sunset Mar 2025) / Datadog Mobile RUM / New Relic Mobile / Embrace / Instabug.**

### Cross-Surface State Sync

- **Continuity (Apple Handoff + Universal Clipboard) / Account-based / iCloud Sync (CloudKit) / Firebase Realtime DB+Firestore.**

### Surface Lifecycle

- **Pre-Launch / Soft Launch / Launch / Maintenance / Sunset / Deprecation.**

### Web (additional)

- **PWA Installability / Web Push Protocol / Background Sync / Web Share API / File System Access API / Web Bluetooth / Web USB / Web NFC.**

### Additional Surfaces

- **CLI (oclif / Commander.js / Cobra / Click) / SDK / Smart TV (tvOS/Android TV/webOS/Tizen/Roku) / watchOS / Wear OS / Slack App / Salesforce AppExchange / Figma Plugin / VS Code Extension / Shopify App / Teams Apps / Zoom Apps / Discord Bots.**

### Anti-padroes nomeados

- **Tratar mobile como sub-caso de web.** Idiossincrasias proprias.
- **Webhook receivers como integration only (nao surface).**
- **Decisoes transversais ad-hoc per surface.** Drift.
- **Reuso de codigo ad-hoc.** Maintenance caro.
- **Fragmentacao indefinida sem matriz.** Versionamento caos.
- **Telemetria fragmentada sem taxonomia compartilhada.** Cross-surface correlation impossivel.
- **Release multi-surface sem coordenacao.** Breaking changes producao.

---

## Praticas recomendadas

### Mapa de superficies

- **Mapa explicito + papel (primaria/complementar/opcional).**
- **Relacoes entre superficies documentadas.**

### Auth Unificada

- **OAuth 2.0 + PKCE em mobile/extension/desktop default.**
- **Sign in with Apple/Google em mobile native.**
- **Passkeys em WebAuthn-supporting surfaces.**
- **Token storage encryption per surface (Keychain / EncryptedSharedPreferences / chrome.storage / safeStorage).**

### Versionamento Multi-Surface

- **Semver per API + Sunset Header RFC 8594.**
- **Deprecation policy diferente por surface (mobile/plugin = 12-24 meses; web = 30-90 dias).**

### Fragmentacao

- **Matriz "surface × versao × tempo maximo" documentada.**
- **Kill switch para versoes antigas inseguras.**

### Reuso de Codigo

- **Pacote shared de types + validation (Zod / Pydantic) baseline.**
- **KMP / MAUI / Rust+WASM em codigo cross-platform real.**

### Offline + Sync

- **Mobile native: offline-first quase mandatory.**
- **Extension + Plugin WordPress: offline trivial.**
- **CRDT (Yjs / Automerge) em collaborative apps.**
- **WatermelonDB / PowerSync / ElectricSQL em modern sync.**

### Telemetria

- **Sentry stack unificada baseline.**
- **Taxonomia de eventos compartilhada cross-surface.**

### Release Coordenado

- **Backend primeiro com retrocompatibilidade default.**
- **Feature flags coordenadas em coordenated releases.**
- **TestFlight + Chrome Web Store + WordPress.org review timelines accounted.**

### Mobile Native

- **Swift+SwiftUI (iOS) + Kotlin+Jetpack Compose (Android) default modern.**
- **MVVM ou MVI standard.**
- **TCA em Swift production-mature.**
- **iOS Privacy Manifests + Android Data Safety mandatory.**

### Mobile Hybrid

- **React Native + Expo em multi-platform.**
- **Flutter em consistent UI cross-platform.**
- **Capacitor em web-first com mobile envelope.**

### Browser Extension

- **Manifest V3 mandatory (Chrome 2024+).**
- **WebExtension polyfill cross-browser.**
- **Plasmo / WXT framework moderno.**

### Desktop

- **Tauri em new projects (Rust + native webview).**
- **Electron em ecosystem-heavy.**
- **Apple Notarization mandatory.**

### WordPress Plugin

- **PHP 8.0+ baseline.**
- **Gutenberg blocks em modern UI.**
- **WordPress.org com GPL OR distribuicao propria com licenciamento.**

### Webhook Receivers

- **HMAC-SHA256 signature mandatory.**
- **Standard Webhooks spec adoption.**
- **Svix / Hookdeck em production scale.**

---

## Anti-padroes

### Mapping mismatch

- **Tratar mobile como sub-caso de web.** Idiossincrasias missed.
- **Webhook receivers como integration only.** Nao surface.
- **Sem mapa de superficies explicit.** Drift.

### Auth mismatch

- **Session em mobile native.** Refresh tokens better.
- **OAuth Implicit Flow (deprecated).** Use PKCE.
- **Tokens em UserDefaults (iOS) ou SharedPreferences plain.** Use Keychain / EncryptedSharedPreferences.

### Versioning mismatch

- **API versioning igual entre web e mobile.** Mobile precisa more lenient.
- **Sem Sunset Header.** Silent breaking changes.

### Fragmentation mismatch

- **Sem matriz de versoes toleradas.** Caos.
- **Sem kill switch.** Insecure versions em production.

### Reuse mismatch

- **Replicar tudo per surface.** Maintenance hell.
- **Tentar compartilhar UI entre nativo + web sem framework.** Inconsistencia.

### Offline mismatch

- **Mobile native sem offline em flow critico.** Bad UX.
- **CRDT em scenario simples.** Overkill.

### Telemetria mismatch

- **Stacks fragmentadas sem taxonomia.** Cross-correlation impossivel.

### Release mismatch

- **Release multi-surface sem coordenacao.** Breaking em prod.
- **Backend mudou + mobile review pendente.** Window break.

### Mobile mismatch

- **iOS Privacy Manifests ausente.** App Store rejection 2024+.
- **Android Data Safety ausente.** Play Store rejection.
- **Sem ATT iOS 14.5+.** App Store rejection.
- **Sem code push em hybrid.** Slow iterations.

### Extension mismatch

- **Manifest V2 em new projects.** Deprecated Chrome.
- **eval() em content script.** CSP violation.
- **Background persistent em MV3.** Service workers terminate.

### Desktop mismatch

- **Electron em low-RAM target.** 150-300MB.
- **Sem Apple Notarization.** Wont run em macOS.
- **Sem Windows EV certificate.** SmartScreen warnings.

### WordPress mismatch

- **PHP 7.x em new plugin.** EOL.
- **Sem GPL em WordPress.org.** Rejection.
- **Hooks sem documentation.** Plugin conflicts.

### Webhook mismatch

- **Sem HMAC signature.** Forgery.
- **Sem retry policy.** Lost events.
- **Sem deprecation policy em payload.** Breaking consumers.

---

## Gatilhos de deteccao

### Explicita

- **Auth:** "OAuth 2.0", "PKCE", "Sign in with Apple", "Sign in with Google", "WebAuthn", "Passkeys".
- **Token Storage:** "Keychain", "EncryptedSharedPreferences", "chrome.storage", "safeStorage".
- **Mobile Native:** "Swift", "SwiftUI", "Kotlin", "Jetpack Compose", "MVVM", "MVI", "TCA", "Coordinator", "VIPER".
- **Mobile State:** "Combine", "Flow", "RxSwift", "RxKotlin", "Riverpod", "Provider", "GetX", "Bloc".
- **Mobile Persistence:** "Core Data", "SwiftData", "Realm", "Room", "GRDB", "WatermelonDB", "MMKV".
- **Mobile Hybrid:** "React Native", "Expo", "Flutter", "Capacitor", "Ionic", "KMP", "MAUI", "CodePush", "EAS Update".
- **Push:** "APNs", "FCM", "Web Push", "OneSignal", "Pusher Beams", "Airship".
- **Deep Linking:** "Universal Links", "App Links", "Branch", "AppsFlyer".
- **IAP:** "StoreKit", "Google Play Billing", "RevenueCat", "Adapty".
- **Permissions:** "ATT", "App Tracking Transparency", "Privacy Manifests", "Data Safety Section".
- **Biometric:** "Face ID", "Touch ID", "BiometricPrompt", "Passkeys".
- **Extension:** "Manifest V3", "MV3", "chrome.storage", "Plasmo", "WXT", "WebExtension polyfill", "declarativeNetRequest", "Side Panel API".
- **Desktop:** "Electron", "Tauri", "Wails", "Neutralino", ".NET MAUI", "Avalonia", "Flutter Desktop".
- **Desktop Update:** "Squirrel", "Sparkle", "Tauri updater", "electron-updater".
- **Code Signing:** "Apple Notarization", "Authenticode", "EV certificate".
- **WordPress:** "WordPress.org", "GPL", "Gutenberg", "WP REST API", "WP-CLI", "Action Hooks", "Filter Hooks", "WooCommerce", "Elementor", "Yoast", "WPML".
- **WordPress Licensing:** "EDD Software Licensing", "Freemius", "Lemon Squeezy", "Paddle".
- **Webhook:** "Svix", "Hookdeck", "Convoy", "Inngest", "Standard Webhooks", "CloudEvents", "HMAC-SHA256", "Stripe-style signature".
- **Sync:** "Yjs", "Automerge", "WatermelonDB", "RxDB", "PowerSync", "Replicache", "ElectricSQL", "TinyBase", "CouchDB+PouchDB".
- **CRDT vs OT:** "CRDT", "Operational Transformation".
- **Analytics:** "Sentry", "Crashlytics", "Bugsnag", "Embrace", "Instabug".
- **Cross-Surface Sync:** "Continuity", "Handoff", "Universal Clipboard", "iCloud Sync", "CloudKit".
- **Web Additional:** "PWA Installability", "Web Push Protocol", "Background Sync", "Web Share API", "File System Access API", "Web Bluetooth", "Web USB".
- **Additional Surfaces:** "CLI", "oclif", "Commander.js", "Cobra", "Click", "tvOS", "Android TV", "webOS", "Tizen", "watchOS", "Wear OS", "Slack App", "Salesforce AppExchange", "Figma Plugin", "VS Code Extension", "Shopify App", "Teams Apps", "Zoom Apps".

### Implicita

- **Briefing menciona "mobile":** Mobile native vs hybrid + IAP + push + permissions.
- **Briefing menciona "extensao":** Manifest V3 + cross-browser.
- **Briefing menciona "desktop":** Electron vs Tauri + auto-update + code signing.
- **Briefing menciona "WordPress":** Plugin distribution + PHP compat + GPL.
- **Briefing menciona "webhooks":** Producer side + Svix + HMAC.
- **Briefing menciona "multi-device":** Cross-surface sync + Continuity.
- **Briefing menciona "offline":** CRDT + sync libraries.

---

## Heuristicas finais

### Mapeamento

- **Mapa de superficies explicit baseline.**

### Auth

- **OAuth + PKCE em mobile/extension/desktop.**
- **Token storage encrypted per surface.**

### Versionamento

- **Sunset Header RFC 8594.**
- **Janela mobile/plugin = 12-24 meses.**

### Reuso

- **Shared types + validation (Zod/Pydantic) baseline.**

### Offline

- **Mobile native = offline-first.**
- **CRDT em collaborative.**

### Mobile Native

- **Swift+SwiftUI + Kotlin+Jetpack Compose.**
- **Privacy Manifests + Data Safety mandatory.**

### Extension

- **Manifest V3 mandatory.**
- **Plasmo/WXT framework moderno.**

### Desktop

- **Tauri em new projects.**
- **Apple Notarization mandatory.**

### WordPress

- **PHP 8.0+ baseline.**
- **WordPress.org com GPL OR distribuicao propria.**

### Webhook

- **HMAC signature mandatory.**
- **Standard Webhooks spec.**

---

## Conexao com lentes irmas

### Upstream

- **Lente 5 — Experience.** Personas + jornadas. **Termos:** Persona, Customer Journey.
- **Lente 9 — Variability.** Entitlements per surface. **Termos:** Tier, Entitlement.

### Downstream

- **Lente 6 — UI Macro.** Projeta arquitetura por superficie. **Termos:** Surface, UI Architecture.
- **Lente 7 — Components.** Cross-runtime components. **Termos:** Component, Universal.
- **Lente 17 — Observability.** Telemetria multi-surface. **Termos:** Surface Analytics, Cross-correlation.
- **Lente 25 — Release Engineering.** Coordenacao multi-surface release. **Termos:** Release Coordination.
- **Lente 12 — Integrations.** Webhook receivers como output. **Termos:** Webhook, HMAC signature.
- **Lente 19 — Cost.** Custo per surface (IAP commission, etc).

### Irmas Onda 5

- **Lente 5 — Experience** (`lens-05-experience`)
- **Lente 6 — UI Macro** (`lens-06-ui-macro`)
- **Lente 7 — Components** (`lens-07-components`)
- **Lente 29 — Content** (`lens-29-content`)

### Vocabulario compartilhado

- **Surface / Multi-surface** — lens-31 (canonical), lens-6 (UI), lens-25 (release). Convencao: canonical aqui.
- **Auth (OAuth 2.0 / PKCE / Sign in with Apple/Google / Passkeys)** — lens-12 (integration), lens-31 (per surface). Convencao: per surface aqui.
- **Push Notifications (APNs / FCM)** — lens-31 (canonical). Convencao: canonical aqui.
- **Deep Linking (Universal Links / App Links)** — lens-31 (canonical). Convencao: canonical aqui.
- **IAP (StoreKit / Play Billing / RevenueCat)** — lens-31 (canonical), lens-19 (cost). Convencao: canonical aqui.
- **Code Signing / Notarization** — lens-31 (canonical), lens-25 (release). Convencao: canonical aqui.
- **Webhook Producer** — lens-31 (output surface), lens-12 (integration). Convencao: producer aqui.
- **Offline + Sync (CRDT / Yjs / Automerge)** — lens-31 (canonical), lens-3 (data layer). Convencao: canonical aqui.
- **Manifest V3** — lens-31 (canonical browser extension). Convencao: canonical aqui.
- **Cross-Surface State Sync (Continuity / Handoff)** — lens-31 (canonical). Convencao: canonical aqui.

### Anti-padroes de fronteira

- **Modelar UX patterns aqui.** Pertence a lens-5.
- **Modelar UI architecture aqui.** Pertence a lens-6.
- **Modelar component impl aqui.** Pertence a lens-7.
- **Modelar release CI/CD aqui.** Pertence a lens-25.

---

## Limites

- **UX patterns** — lens-5.
- **UI architecture per surface** — lens-6.
- **Component impl** — lens-7.
- **Release CI/CD** — lens-25.
- **Observability impl** — lens-17.
- **Cost analysis** — lens-19.
- **Stack mobile framework choice** — Stack Gate.
- **Stack desktop framework choice** — Stack Gate.

---

## Referencias cruzadas

- **Axis-cross:** `_core/MODELING_PORTAL/core/lens-31-surfaces/axis-cross.md`
- **Eixos canonicos:** `_core/DECISION_AXES_BY_LENS.md` (secao Lente 31)
- **Refinamentos por plataforma (v1.14+):** `_core/MODELING_PORTAL/platforms/{plataforma}/lens-31/`
- **Agente da lente:** `agents/modeling/wave-5/lens-31-surfaces.md`

## Historico

| Versao | Data | Mudancas |
|--------|------|----------|
| 1.0.0 | 2026-05-27 | Versao inicial (template generico). |
| 1.1.0 | 2026-05-28 | Materializacao completa partindo do framework canonical (taxonomy 32kB+). Termos taxonomicos canonicos em ingles. ~150 termos + 80 metodos/frameworks (3 artefatos canonicos Mapa+Transversais+Detalhada + 7 decisoes transversais Auth/Versionamento/Fragmentacao/Reuso/Offline+Sync/Telemetria/Release + 6 superficies em profundidade Web/Mobile Nativo iOS+Android/Mobile Hibrido RN+Flutter+Capacitor+KMP+MAUI/Extensao Chrome MV3+Firefox+Safari+Edge/Desktop Electron+Tauri+Nativo+PWA/Plugin WordPress/Webhook Receivers + Template para futuras CLI/SDK/Smart TV/watchOS/Slack/Salesforce/Figma/VS Code/Shopify/Teams/Zoom, OAuth 2.0+2.1+PKCE RFC 7636+Authorization Code+Device Flow RFC 8628+Sign in with Apple+Google+WebAuthn Passkeys+chrome.identity, Token Storage Keychain iOS+EncryptedSharedPreferences Android+chrome.storage local/sync/session+Electron safeStorage+Tauri secure-storage, Versionamento Sunset RFC 8594+Deprecation RFC 9745 draft+path/header/content negotiation+Stripe date-based, Mobile architectures MVVM+MVI+TCA Composable Architecture PointFree+Coordinator+VIPER+Clean Architecture Uncle Bob+Redux for Mobile Re-Swift+MobX-State-Tree, Mobile state Combine iOS+Flow Kotlin+RxSwift+RxKotlin+Riverpod+Provider+GetX+Bloc Flutter+MobX RN+Zustand RN, Mobile persistence Core Data+SwiftData iOS 17+Realm+SQLite+Room Android+GRDB+WatermelonDB RN+MMKV Tencent+AsyncStorage RN legacy, Push APNs+FCM+Web Push RFC 8030+Capacitor+Expo+OneSignal+Pusher Beams+Airship+Notifee, Deep Linking Universal Links iOS+App Links Android Digital Asset Links+Custom URL Schemes+Branch+AppsFlyer+Smart Banners, IAP StoreKit+StoreKit 2+Google Play Billing v6+RevenueCat+Adapty+15-30% commission, Permissions iOS runtime+Android runtime+install-time+ATT iOS 14.5+ mandatory+Privacy Manifests Apple Spring 2024+Data Safety Google Play 2022, Biometric Face ID+Touch ID+BiometricPrompt+WebAuthn+Passkeys+Local Authentication framework, Browser Extension Manifest V3+MV2 deprecated June 2024+chrome.storage+runtime+tabs+scripting+declarativeNetRequest+alarms MV3 service worker+identity+sidePanel API+Offscreen Documents API+Native Messaging Host+Content Scripts+Background service worker+Popup+Options+DevTools+WebExtension polyfill Mozilla+Plasmo+WXT+Vite Plugin Web Extension+CRXJS, Desktop Frameworks Electron Chromium 150-300MB+Tauri 2.0 Rust system webview 50MB+Wails Go+Neutralino lightweight+NW.js predecessor+.NET MAUI+Avalonia+Flutter Desktop+Qt C++ cross+GTK Linux+WebView2 Microsoft+WKWebView Apple, Desktop Auto-Update Squirrel Windows+Mac+Sparkle macOS+Tauri updater built-in+WinSparkle+electron-updater modern, Desktop Distribution Direct download+MSI+MSIX+DMG+PKG+AppImage+Snap Canonical+Flatpak+DEB+RPM+Mac App Store+Microsoft Store+Snap Store+Flathub, Code Signing Apple Notarization mandatory 2020+Developer ID+Windows Authenticode+EV certificates SmartScreen+Linux GPG, WordPress.org Plugin Directory review+GPL mandatory+Plugin licensing free/freemium/premium/SaaS+Gutenberg Block Editor React+Classic Editor TinyMCE legacy+WP REST API+WP-CLI+Action Hooks+Filter Hooks+PHP 7.4 EOL Nov 2022+8.0+ recommended+8.2+ modern+WP 5.x+6.x+EDD Software Licensing+Freemius+WPMU DEV+Lemon Squeezy+Paddle+WooCommerce+Elementor+Yoast+WPML+Polylang+Multisite, Webhook Producer Svix+Hookdeck+Convoy+Inngest+Standard Webhooks spec+CloudEvents spec CNCF, Webhook Signature HMAC-SHA256+Stripe-style timestamp+HTTP Signatures RFC 9421+WebSub PubSubHubbub, Sync Libraries Yjs CRDT+Automerge CRDT+WatermelonDB offline-first+RxDB reactive+PowerSync+Replicache local-first+ElectricSQL Postgres+TinyBase+CouchDB+PouchDB+CRDT vs OT Operational Transformation, Surface Analytics Sentry cross+Crashlytics Firebase+Bugsnag+AppCenter sunset Mar 2025+Datadog Mobile RUM+New Relic Mobile+Embrace+Instabug, Cross-Surface Sync Continuity Apple Handoff+Universal Clipboard+AirDrop+account-based+iCloud Sync CloudKit+Firebase Realtime DB+Firestore, Surface Lifecycle Pre-Launch TestFlight+Soft Launch geo-limited+Launch+Maintenance+Sunset+Deprecation, Web specific PWA Installability+Web Push Protocol RFC 8030+Background Sync API+Web Share API+File System Access API+Web Bluetooth+Web USB+Web NFC, Additional Surfaces CLI oclif+Commander.js+Cobra Go+Click Python+SDK as Product+Smart TV tvOS+Android TV+webOS+Tizen+Roku+watchOS+Wear OS+Slack App+Salesforce AppExchange+Figma Plugin+VS Code Extension+Shopify App+Teams Apps+Zoom Apps+Discord Bots+ChromeOS Apps+KaiOS). 18 praticas + 19 anti-padroes + 9 categorias heuristicas + 7 lentes downstream + 10 termos compartilhados + 4 anti-padroes de fronteira + 8 limites. |
