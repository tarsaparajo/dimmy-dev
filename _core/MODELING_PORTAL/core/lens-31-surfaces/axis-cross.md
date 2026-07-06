---
type: lens_portal_axis_cross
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

# Portal Axis-Cross — Lente 31: Modelagem de Superficies

**Companheiro:** `_core/MODELING_PORTAL/core/lens-31-surfaces/taxonomy.md`.

## Filosofia

Eixos canonicos em `_core/DECISION_AXES_BY_LENS.md` (secao Lente 31). Arquetipos representam combinacoes coerentes. Decisoes sobre **Mapa de Superficies + 7 Decisoes Transversais + Modelagem por superficie** produzem invariantes que esta lente cataloga.

**Nota importante:** Esta lente tem decisoes **transversais** travadas no Architecture Decision Gate. O DAG da Onda 5 captura apenas os **eixos internos por superficie** — os transversais ja vem do Gate.

## Eixos de decisao (cross-reference)

### Decisoes Transversais (Architecture Decision Gate)

| Eixo | Opcoes principais |
|------|-------------------|
| **Mapa de superficies** | web / mobile nativo / mobile hibrido / extensao / desktop em variantes / plugin WordPress / webhook receivers / outras via template |
| **Autenticacao unificada** | OAuth+OIDC com PKCE per surface / federacao identidade / tokens longa duracao / tokens curtos+refresh |
| **Versionamento API multi-superficie** | path / header / content negotiation + janela deprecation diferenciada |
| **Fragmentacao de versao** | kill switch / janela 12 meses / indefinida |
| **Reuso de codigo** | tudo replicado / tipos shared / + validacao / + dominio inteiro Rust+WASM/KMP/MAUI / hibrido |
| **Offline + sync** | sem offline / queue acoes / cache leitura / CRDTs / LWW / server-authoritative |
| **Telemetria por superficie** | stack unificada / especializadas com taxonomia compartilhada / mista |
| **Release coordenado** | backend primeiro + retrocompat / feature flags / simultaneo / duas fases |
| **Decisoes internas por superficie** | mobile nativo vs hibrido vs PWA / extensao cross-browser vs Chrome-only / desktop Electron vs Tauri vs nativo vs PWA / plugin WordPress PHP puro vs Gutenberg vs hibrido / webhook receivers no mesmo backend ou servico dedicado |
| **Estrategia de extensao futura** | como o catalogo cresce, quem decide adicionar superficie nova, criterios para considerar viavel |

### Eixos novos v1.13.0+ (per surface)

| Eixo | Opcoes principais |
|------|-------------------|
| **OAuth flow per surface (v1.13.0+)** | Authorization Code Flow web / PKCE mobile+extension+desktop / Device Flow RFC 8628 / Sign in with Apple iOS+macOS / Sign in with Google Android+cross / WebAuthn Passkeys / Device Authorization Flow RFC 8628 / WebAuthn Passkeys cross-surface |
| **Token storage per surface (v1.13.0+)** | localStorage web / Keychain iOS / EncryptedSharedPreferences Android / chrome.storage.local extension / Electron safeStorage / Tauri secure-storage / iOS Keychain / Android EncryptedSharedPreferences |
| **Sunset HTTP header RFC 8594 (v1.13.0+)** | nao / opt-in / sistemic / sistemic em deprecation |
| **Deprecation HTTP header RFC 9745 draft (v1.13.0+)** | nao / opt-in / sistemic |
| **Mobile architecture pattern (v1.13.0+)** | nao / MVVM Microsoft / MVI unidirectional / TCA Composable Architecture PointFree Swift / Coordinator Pattern navigation / VIPER / Clean Architecture Uncle Bob |
| **Mobile state mgmt iOS (v1.13.0+)** | nao / Combine Apple reactive / RxSwift / TCA / TCA observable state |
| **Mobile state mgmt Android (v1.13.0+)** | nao / Flow Kotlin / RxKotlin / Compose State / Flow Kotlin reactive / Jetpack Compose State |
| **Mobile state mgmt Flutter (v1.13.0+)** | nao / Riverpod / Provider / GetX / Bloc |
| **Mobile state mgmt RN (v1.13.0+)** | nao / Redux / Zustand for RN / MobX |
| **Mobile persistence iOS (v1.13.0+)** | nao / Core Data / SwiftData iOS 17+ / Realm / GRDB SQLite wrapper / MMKV Tencent / Realm cross-platform / MMKV Tencent key-value |
| **Mobile persistence Android (v1.13.0+)** | nao / Room Jetpack / SQLite native / Realm / MMKV |
| **Mobile persistence cross-platform (v1.13.0+)** | nao / WatermelonDB RN / Realm / MMKV / Realm cross |
| **Push provider (v1.13.0+)** | nao / APNs Apple / FCM Firebase / Web Push Protocol RFC 8030 / OneSignal cross-platform / Pusher Beams / Airship / Notifee RN |
| **Deep linking strategy (v1.13.0+)** | nao / Universal Links iOS domain-verified / App Links Android Digital Asset Links / Custom URL Schemes legacy / Branch / AppsFlyer (deferred deep linking) / Universal Links iOS (domain-verified) / App Links Android (Digital Asset Links) / Branch deferred / AppsFlyer deferred / Smart Banners (app promotion) |
| **IAP provider (v1.13.0+)** | nao / Apple StoreKit + StoreKit 2 / Google Play Billing Library v6 / RevenueCat subscription mgmt cross-platform / Adapty subscription mgmt |
| **IAP commission awareness (v1.13.0+)** | nao / 15-30% commission accepted / small business 15% / standard 30% |
| **Mobile permissions (v1.13.0+)** | basico / + ATT App Tracking Transparency iOS 14.5+ / + Privacy Manifests Apple Spring 2024 / + Data Safety Section Google Play 2022 |
| **Biometric auth (v1.13.0+)** | nao / Face ID + Touch ID Apple / BiometricPrompt Android / WebAuthn Passkeys / Local Authentication framework iOS |
| **Mobile hybrid framework (v1.13.0+)** | nao / React Native + Expo / Flutter / Capacitor (Ionic) / KMP Kotlin Multiplatform / .NET MAUI / Cordova legacy |
| **Code push (v1.13.0+)** | nao / CodePush Microsoft / EAS Update Expo / Capacitor Live Updates |
| **Browser Extension Manifest version (v1.13.0+)** | V3 mandatory Chrome 2024+ / V2 deprecated June 2024 |
| **Extension Framework (v1.13.0+)** | nao / Plasmo (modern) / WXT (modern) / Vite Plugin Web Extension / CRXJS Vite Plugin / vanilla / Plasmo modern / WXT modern |
| **Cross-Browser polyfill (v1.13.0+)** | nao / WebExtension polyfill Mozilla / Chrome-only |
| **Extension Side Panel API (v1.13.0+)** | nao / opt-in / sistemic em modern extensions |
| **Extension Offscreen Documents API (v1.13.0+)** | nao / opt-in / sistemic em MV3 |
| **Desktop Framework (v1.13.0+)** | nao / Electron Chromium 150-300MB / Tauri 2.0 Rust system webview 50MB / Wails Go + webview / Neutralino lightweight / .NET MAUI / Avalonia / Flutter Desktop / Qt C++ / Electron Chromium embedded (150-300MB) / NW.js predecessor / .NET MAUI Microsoft / GTK Linux / WebView2 Microsoft / WKWebView Apple |
| **Desktop Auto-Update (v1.13.0+)** | nao / Squirrel.Windows / Squirrel.Mac / Sparkle macOS / Tauri updater / WinSparkle / electron-updater modern |
| **Desktop Distribution channels (v1.13.0+)** | Direct download apenas / + MSI / + DMG / + PKG / + AppImage / + Snap / + Flatpak / + Mac App Store / + Microsoft Store / + Snap Store / + Flathub / + MSIX modern Windows / + DMG macOS / + PKG macOS installer / + AppImage Linux universal / + Snap Canonical / + DEB / + RPM |
| **Apple Notarization (v1.13.0+)** | mandatory since 2020 / opt-in pre-2020 (rejected modern) / Developer ID Application Certificate |
| **Windows Code Signing (v1.13.0+)** | nao / standard Authenticode certificate / EV (Extended Validation) certificate (reduces SmartScreen) |
| **WordPress plugin licensing (v1.13.0+)** | nao / free WP.org / freemium / premium / SaaS-bridged / free WordPress.org / freemium with key / premium pago |
| **WordPress build (v1.13.0+)** | npm scripts / @wordpress/scripts / webpack / Vite |
| **WordPress PHP compatibility (v1.13.0+)** | 7.4 EOL Nov 2022 / 8.0+ recommended / 8.2+ modern |
| **WordPress version compatibility (v1.13.0+)** | 5.x legacy / 6.x current |
| **WordPress integration scope (v1.13.0+)** | nenhum / + WooCommerce / + Elementor / + Yoast / + WPML i18n / + Polylang / + Multisite / + WooCommerce hooks / + Elementor extensions / + Yoast SEO / + Multisite compatibility |
| **WordPress License management (v1.13.0+)** | nao / EDD Software Licensing / Freemius / WPMU DEV / Lemon Squeezy / Paddle |
| **Webhook Producer infra (v1.13.0+)** | custom / Svix / Hookdeck / Convoy (open source) / Inngest event-driven |
| **Standard Webhooks spec adoption (v1.13.0+)** | nao / opt-in / sistemic |
| **CloudEvents spec adoption (v1.13.0+)** | nao / opt-in / sistemic (CNCF event standard) |
| **Webhook Signature (v1.13.0+)** | nao / HMAC-SHA256 standard / Stripe-style timestamp+signature / HTTP Signatures RFC 9421 / WebSub PubSubHubbub |
| **Sync library (v1.13.0+)** | nao / Yjs (CRDT) / Automerge (CRDT) / WatermelonDB offline-first / RxDB reactive / PowerSync sync layer / Replicache local-first / ElectricSQL Postgres / TinyBase local store / CouchDB+PouchDB sync replication / CouchDB + PouchDB |
| **CRDT vs OT choice (v1.13.0+)** | nao / CRDT (Conflict-Free Replicated Data Types) / OT (Operational Transformation) legacy / CRDT (Conflict-Free Replicated Data Types) modern / OT (Operational Transformation) legacy Google Docs |
| **Cross-Surface state sync (v1.13.0+)** | nao / Continuity-style Apple (Handoff + Universal Clipboard + AirDrop) / account-based server-authoritative / iCloud Sync (CloudKit) / Firebase Realtime DB+Firestore |
| **Surface Analytics (v1.13.0+)** | nao / Sentry (cross-surface error tracking + RUM) / Crashlytics Firebase mobile-focused / Bugsnag cross-platform / AppCenter (sunset Mar 2025) / Datadog Mobile RUM enterprise / New Relic Mobile / Embrace mobile observability / Instabug mobile feedback+bugs |
| **Surface Lifecycle stage (v1.13.0+)** | Pre-Launch (TestFlight) / Soft Launch (geo-limited) / Launch / Maintenance / Sunset / Deprecation |
| **PWA Installability (v1.13.0+)** | nao / Manifest + Service Worker basic / + Web Push Protocol + Background Sync + Web Share API + File System Access API |
| **Web Push Protocol RFC 8030 (v1.13.0+)** | nao / opt-in / sistemic |
| **Background Sync API (v1.13.0+)** | nao / opt-in / sistemic / sistemic em offline-capable |
| **Web Share API (v1.13.0+)** | nao / opt-in / sistemic |
| **File System Access API (v1.13.0+)** | nao / opt-in / sistemic / sistemic em file-heavy |
| **Web Bluetooth API (v1.13.0+)** | nao / opt-in para hardware integration |
| **Web USB API (v1.13.0+)** | nao / opt-in para hardware integration |
| **Web NFC API (v1.13.0+)** | nao / opt-in para NFC integration |
| **Additional Surfaces support (v1.13.0+)** | nenhum / CLI (oclif/Commander.js/Cobra/Click) / SDK as Product / Smart TV (tvOS/Android TV/webOS/Tizen/Roku) / watchOS / Wear OS / Slack App / Salesforce AppExchange / Figma Plugin / VS Code Extension / Shopify App / Microsoft Teams Apps / Zoom Apps / Discord Bots / ChromeOS Apps / KaiOS / CLI (oclif / Commander.js / Cobra Go / Click Python) / Smart TV (tvOS / Android TV / LG webOS / Samsung Tizen / Roku) / LWC) |
| **Mobile state management React Native (v1.13.0+)** | nao / Redux / Zustand for RN / MobX / Jotai |
| **Push notification provider (v1.13.0+)** | nao / APNs Apple Push Notification service / FCM Firebase Cloud Messaging / Web Push Protocol RFC 8030 / Capacitor Push / Expo Push / OneSignal cross-platform / Pusher Beams / Airship / Notifee RN |
| **In-App Purchase (IAP) provider (v1.13.0+)** | nao / Apple StoreKit + StoreKit 2 / Google Play Billing Library v6+ / RevenueCat subscription management cross-platform / Adapty subscription management |
| **Restoring purchases (v1.13.0+)** | nao / opt-in / sistemic + Family Sharing Apple |
| **Mobile permissions strategy (v1.13.0+)** | basico / + ATT App Tracking Transparency iOS 14.5+ mandatory / + Privacy Manifests Apple Spring 2024 mandatory / + Data Safety Section Google Play 2022 mandatory |
| **Biometric authentication (v1.13.0+)** | nao / Face ID + Touch ID Apple / BiometricPrompt Android / WebAuthn + Passkeys phishing-resistant / Local Authentication framework iOS |
| **Code push strategy (v1.13.0+)** | nao / CodePush Microsoft / EAS Update Expo / Capacitor Live Updates |
| **Extension Native Messaging Host (v1.13.0+)** | nao / opt-in / sistemic em desktop-integrated extensions |
| **Extension stores supported (v1.13.0+)** | Chrome Web Store only / + Firefox AMO / + Safari App Extensions / + Edge Add-ons |
| **Desktop Auto-Update mechanism (v1.13.0+)** | nao / Squirrel.Windows / Squirrel.Mac (Electron pattern) / Sparkle macOS / Tauri updater built-in / WinSparkle (Sparkle for Windows) / electron-updater modern |
| **Linux signature (v1.13.0+)** | nao / GPG signed |
| **WordPress plugin build (v1.13.0+)** | npm scripts / @wordpress/scripts / webpack / Vite |
| **WordPress distribution (v1.13.0+)** | WordPress.org Plugin Directory (review weeks + GPL mandatory) / distribuicao propria com licenciamento / marketplaces como CodeCanyon |
| **Webhook Producer infrastructure (v1.13.0+)** | custom / Svix webhook delivery service / Hookdeck webhook engineering platform / Convoy open source gateway / Inngest event-driven workflow |
| **Webhook Signature standard (v1.13.0+)** | nao / HMAC-SHA256 standard / Stripe-style timestamp + signature / HTTP Signatures RFC 9421 / WebSub PubSubHubbub (RSS/Atom push) |
| **Webhook retry policy (v1.13.0+)** | nao / exponential backoff + max retries / + Dead Letter Queue (DLQ) / + manual replay |
| **Webhook payload versioning (v1.13.0+)** | nao / version field em payload / + multiple endpoints versioned |
| **Webhook management UI/API (v1.13.0+)** | nao / API-only / + UI for customer to register URLs / + CLI |
| **Surface Analytics + Crash Reporting (v1.13.0+)** | nao / Sentry (cross-surface error tracking + RUM) / Crashlytics Firebase (mobile-focused) / Bugsnag cross-platform / AppCenter (sunset Mar 2025) / Datadog Mobile RUM enterprise / New Relic Mobile / Embrace mobile observability / Instabug mobile feedback+bugs |
| **Web Bluetooth / Web USB / Web NFC API (v1.13.0+)** | nao / opt-in para hardware integration |

**Atualizacao (v1.35.0+):** este axis-cross e a FONTE da verdade dos eixos; o DAG (`_core/DECISION_AXES_BY_LENS.md`) e DERIVADO dele via `/derive-dag` (nunca editado a mao). Editar um eixo/opcao/nota AQUI e rodar `/derive-dag rebuild`. Ver `_core/DAG_DERIVATION_CONTRACT.md` + `_core/PROTOCOLO_SINCRONIA_BIDIRECIONAL_PORTAL_DAG.md` (protocolo de derivacao).

## Arquetipos canonicos

### Arquetipo A — Web-Only SaaS

**Combinacao:**
- Mapa: web (primaria) + webhook receivers (complementar)
- Auth unificada: OAuth+OIDC web flow
- Versionamento API: path /v1 + Sunset Header
- Fragmentacao: janela curta 30-90 dias
- Reuso de codigo: shared types TypeScript
- Offline: cache leitura (PWA basic)
- Telemetria: stack unificada Sentry
- Release: backend primeiro retrocompat
- PWA Installability: opt-in
- Webhook signature: HMAC-SHA256
- Webhook producer infra: Svix OR custom
- Surface Analytics: Sentry

**Quando aplica:**
- B2B SaaS web-only
- MVP / early stage
- Single team

**Tradeoffs:**
- Simplicity maxima.
- Iteracao rapida.
- Sem mobile surface.

---

### Arquetipo B — Web+Mobile React Native Universal

**Combinacao:**
- Mapa: web + mobile RN+Expo + webhook receivers
- Auth unificada: PKCE em RN, session em web
- Token storage: Keychain iOS, EncryptedSharedPreferences Android, localStorage web
- Versionamento API: path + Sunset Header + janela 6 meses mobile
- Fragmentacao: janela 12 meses
- Reuso de codigo: tipos shared + validation Zod + Tamagui components universal
- Offline: cache leitura + queue acoes
- Telemetria: Sentry cross-platform unificada
- Release: backend primeiro + feature flags
- Mobile hybrid framework: React Native + Expo
- Code push: EAS Update
- Mobile state RN: Zustand
- Mobile persistence RN: WatermelonDB
- Push provider: FCM + APNs via Expo
- Deep linking: Universal Links + App Links
- IAP: RevenueCat
- Mobile permissions: + ATT + Privacy Manifests + Data Safety
- Biometric: Face ID + BiometricPrompt
- Surface Analytics: Sentry cross
- PWA Installability: basic

**Quando aplica:**
- B2B SaaS web+mobile
- React Native expertise
- Multi-platform mid-size

**Tradeoffs:**
- Reuso de codigo alto via RN.
- IAP commission consideration.
- Stack Expo conhecido.

---

### Arquetipo C — Multi-Surface Enterprise (Web+iOS+Android+Desktop+Extension)

**Combinacao:**
- Mapa: web + mobile nativo iOS+Android + desktop Tauri + extensao Chrome+Firefox+Edge + webhook receivers
- Auth unificada: PKCE per surface + SSO federado + WebAuthn opt-in
- Token storage: per-surface encrypted (Keychain / EncryptedSharedPreferences / chrome.storage / Tauri secure-storage)
- Versionamento API: header versioning + Sunset + Deprecation HTTP + janela 12-24 meses mobile/extension
- Fragmentacao: matriz documentada + kill switch versoes inseguras
- Reuso de codigo: + dominio shared via Rust+WASM + tipos shared via Protobuf
- Offline: + CRDTs (Yjs) em collaborative features + sync via PowerSync
- Telemetria: Sentry + Crashlytics + Datadog Mobile RUM enterprise
- Release: feature flags coordenadas + TestFlight + Chrome Web Store + Microsoft Store review timelines
- Mobile architecture pattern: TCA iOS + MVI Android
- Mobile state iOS: Combine
- Mobile state Android: Flow Kotlin
- Mobile persistence iOS: SwiftData
- Mobile persistence Android: Room Jetpack
- Push provider: APNs + FCM
- Deep linking: Universal Links + App Links + Branch (deferred)
- IAP: StoreKit 2 + Google Play Billing v6 + RevenueCat
- Mobile permissions: + ATT + Privacy Manifests + Data Safety completo
- Biometric: Face ID + BiometricPrompt + Passkeys
- Browser Extension Manifest: V3 mandatory + Plasmo Framework + WebExtension polyfill
- Side Panel API: sistemic
- Desktop Framework: Tauri 2.0
- Desktop Auto-Update: Tauri updater
- Desktop Distribution: Direct + MSIX + DMG + Mac App Store + Microsoft Store
- Apple Notarization: sistemic
- Windows Code Signing: EV certificate
- Webhook producer infra: Svix enterprise
- Standard Webhooks spec: sistemic
- CloudEvents spec: opt-in
- Webhook signature: Stripe-style timestamp+signature
- Sync library: Yjs + PowerSync hybrid
- Cross-Surface state sync: account-based + Continuity Apple opt-in
- Surface Analytics: Sentry + Datadog Mobile RUM dual
- PWA Installability: + Web Push Protocol + Background Sync + Web Share API

**Quando aplica:**
- Enterprise multi-surface
- Multi-team multi-platform
- Compliance heavy

**Tradeoffs:**
- Capability maxima.
- Operational complexity alta.
- Onboarding longo.

---

### Arquetipo D — Mobile-First Native (iOS+Android Swift+Kotlin)

**Combinacao:**
- Mapa: mobile nativo iOS + Android primarios + web complementar + webhook receivers
- Auth unificada: PKCE em mobile + Sign in with Apple iOS + Sign in with Google Android
- Token storage: Keychain iOS + EncryptedSharedPreferences Android
- Versionamento API: path + Sunset Header + janela 18 meses
- Fragmentacao: janela 18 meses + kill switch
- Reuso de codigo: tipos shared via Protobuf + KMP em logic critico
- Offline: offline-first mandatory (Realm + sync)
- Telemetria: Sentry + Crashlytics Firebase
- Release: TestFlight + Play Internal testing
- Mobile architecture pattern: TCA iOS + MVVM Android
- Mobile state iOS: Combine
- Mobile state Android: Flow Kotlin
- Mobile persistence: Realm cross-platform
- Push provider: APNs + FCM
- Deep linking: Universal Links + App Links
- IAP: StoreKit 2 + Google Play Billing v6 (custom)
- IAP commission: 15-30% accepted
- Mobile permissions: + ATT + Privacy Manifests + Data Safety
- Biometric: Face ID + BiometricPrompt + Passkeys
- Surface Lifecycle: Pre-Launch TestFlight + Soft Launch geo-limited

**Quando aplica:**
- Mobile-first consumer apps
- Native UI mandatory
- Time iOS+Android dedicado

**Tradeoffs:**
- Native UX maxima.
- Duplo development cost.
- Independencia de framework.

---

### Arquetipo E — Extension-Heavy Productivity (Chrome+Firefox+Safari+Edge)

**Combinacao:**
- Mapa: extension Chrome+Firefox+Safari+Edge primarios + web app complementar
- Auth unificada: PKCE via chrome.identity API + cross-browser
- Token storage: chrome.storage.local + WebExtension polyfill
- Versionamento API: path + Sunset Header curto (extension auto-update)
- Fragmentacao: minima (loja forca atualizacao)
- Reuso de codigo: pacote shared web+extension
- Offline: trivial (extension local)
- Telemetria: Sentry + cuidado PII em content scripts
- Release: tempo de Chrome Web Store review + Firefox AMO review
- Browser Extension Manifest: V3 mandatory
- Extension Framework: Plasmo OR WXT
- Cross-Browser polyfill: WebExtension polyfill Mozilla
- Side Panel API: sistemic
- Offscreen Documents API: opt-in
- Stores: Chrome Web Store + Firefox AMO + Safari App Extensions + Edge Add-ons
- Surface Analytics: Sentry

**Quando aplica:**
- Productivity tools
- Browser-native workflows
- Cross-browser support

**Tradeoffs:**
- Auto-update via loja = atualizacao garantida.
- CSP rigida + service worker terminavel constraints.
- Cross-browser compat overhead.

---

### Arquetipo F — WordPress Plugin SaaS-Bridged

**Combinacao:**
- Mapa: WordPress plugin primaria + web SaaS backend + webhook receivers
- Auth unificada: API key gerada no plugin + validada pelo SaaS backend
- Versionamento API: extremamente permissivo + janela 24+ meses
- Fragmentacao: severa (matriz PHP × WP × outros plugins)
- Reuso de codigo: limitado (PHP-especifico no plugin)
- Offline: estado normal (plugin local)
- Telemetria: opt-in apenas (PII concerns)
- Release: janela review WordPress.org se aplicavel
- WordPress plugin licensing: freemium OR premium SaaS-bridged
- WordPress build: @wordpress/scripts + webpack
- WordPress PHP compatibility: 8.0+ baseline
- WordPress version: 6.x current
- WordPress integration scope: + WooCommerce + Elementor + Yoast + WPML opt-in
- WordPress License management: Freemius OR Lemon Squeezy
- Webhook producer: Svix em SaaS backend
- Webhook signature: HMAC-SHA256
- Surface Analytics: Sentry em SaaS + plugin opt-in

**Quando aplica:**
- SaaS com WordPress integration
- E-commerce WooCommerce add-ons
- Marketing/SEO tools

**Tradeoffs:**
- WordPress reach gigante.
- PHP + WP compat matrix overhead.
- WordPress.org review timing.

---

### Arquetipo G — Webhook-First Platform

**Combinacao:**
- Mapa: web (admin dashboard) + webhook receivers PRIMARY + SDK distribution
- Auth unificada: API keys per customer + OAuth para web admin
- Versionamento API: payload versioning + multiple endpoints + janela 36+ meses
- Fragmentacao: aceita por longo periodo
- Reuso de codigo: irrelevante (endpoints, nao app)
- Offline: irrelevante (server-side)
- Telemetria: robusta para debug de cliente (delivery, status code, response time)
- Release: deprecation policy explicit + janela longa
- Webhook producer infra: Svix OR Hookdeck enterprise
- Standard Webhooks spec: sistemic
- CloudEvents spec: opt-in
- Webhook signature: Stripe-style timestamp+signature
- HTTP Signatures RFC 9421: opt-in
- Additional Surfaces: SDK as Product (multiple languages)
- Surface Lifecycle: Maintenance focused

**Quando aplica:**
- Platform products (Stripe-like, SendGrid-like, Twilio-like)
- Developer-first API products
- Webhook delivery as core product

**Tradeoffs:**
- Webhook reliability core differentiator.
- Developer experience first.
- Deprecation policy long-term commitment.

---

## Anti-padroes cruzados

### Mapping mismatch

- **Tratar mobile como sub-caso de web.** Idiossincrasias missed.
- **Webhook receivers como integration only.** Nao surface.
- **Sem mapa de superficies explicit.** Drift.

### Auth mismatch

- **Session em mobile native.** Refresh tokens better.
- **OAuth Implicit Flow.** Deprecated. Use PKCE.
- **Tokens em UserDefaults / SharedPreferences plain.** Use Keychain / EncryptedSharedPreferences.

### Versioning mismatch

- **API versioning igual entre web e mobile.** Mobile precisa more lenient.
- **Sem Sunset Header.** Silent breaking.

### Fragmentation mismatch

- **Sem matriz de versoes toleradas.** Caos.
- **Sem kill switch.** Insecure versions em production.

### Mobile mismatch

- **iOS Privacy Manifests ausente.** App Store rejection 2024+.
- **Android Data Safety ausente.** Play Store rejection.
- **ATT iOS 14.5+ ausente.** App Store rejection.
- **Sem code push em hybrid.** Slow iterations.

### Extension mismatch

- **Manifest V2 em new projects.** Deprecated.
- **Background persistent em MV3.** Service workers terminate.
- **Sem WebExtension polyfill em cross-browser claim.** Inconsistencia.

### Desktop mismatch

- **Electron em low-RAM target.** 150-300MB consumption.
- **Sem Apple Notarization.** Wont run macOS.
- **Sem Windows EV cert.** SmartScreen warnings.

### WordPress mismatch

- **PHP 7.x em new plugin.** EOL.
- **Sem GPL em WordPress.org.** Rejection.
- **Hooks sem documentation.** Plugin conflicts.

### Webhook mismatch

- **Sem HMAC signature.** Forgery.
- **Sem retry policy.** Lost events.
- **Sem deprecation policy.** Breaking consumers.

---

## Heuristicas de calibracao

### Mapeamento

- **Mapa de superficies explicit baseline.**

### Auth

- **OAuth + PKCE em mobile/extension/desktop.**
- **Token storage encrypted per surface.**

### Versionamento

- **Sunset Header RFC 8594.**
- **Janela mobile/plugin = 12-24 meses.**

### Reuso

- **Shared types + validation baseline.**

### Offline

- **Mobile native = offline-first.**

### Mobile Native

- **Swift+SwiftUI + Kotlin+Jetpack Compose.**
- **Privacy Manifests + Data Safety mandatory.**

### Extension

- **Manifest V3 mandatory.**

### Desktop

- **Tauri em new projects.**
- **Apple Notarization mandatory.**

### WordPress

- **PHP 8.0+ baseline.**

### Webhook

- **HMAC signature mandatory.**

---

## Regras de combinacao invalida (R1-R20)

### R1 — iOS Privacy Manifests ausente
- **Padrao:** `ios_app == true AND privacy_manifests == "nao"`
- **Acao:** PAUSAR. App Store rejection 2024+.

### R2 — Android Data Safety ausente
- **Padrao:** `android_app == true AND data_safety_section == "nao"`
- **Acao:** PAUSAR. Play Store rejection.

### R3 — ATT iOS 14.5+ ausente
- **Padrao:** `ios_app == true AND tracks_user == true AND att == "nao"`
- **Acao:** PAUSAR. App Store rejection.

### R4 — Tokens em UserDefaults/SharedPreferences plain
- **Padrao:** `mobile_native == true AND token_storage == "plain"`
- **Acao:** PAUSAR. Security risk.

### R5 — Manifest V2 em new extension
- **Padrao:** `extension_new == true AND manifest_version == "v2"`
- **Acao:** PAUSAR. Deprecated.

### R6 — Sem WebExtension polyfill em cross-browser claim
- **Padrao:** `cross_browser_claim == true AND webext_polyfill == "nao"`
- **Acao:** AVISAR. Inconsistencia.

### R7 — Electron em low-RAM target
- **Padrao:** `target_devices_low_ram == true AND desktop_framework == "electron"`
- **Acao:** AVISAR. 150-300MB consumption. Consider Tauri.

### R8 — Sem Apple Notarization em macOS distribution
- **Padrao:** `macos_distribution == true AND apple_notarization == "nao"`
- **Acao:** PAUSAR. Wont run on macOS.

### R9 — PHP 7.x em new WordPress plugin
- **Padrao:** `wordpress_plugin_new == true AND php_version == "7.x"`
- **Acao:** AVISAR. EOL Nov 2022.

### R10 — Sem GPL em WordPress.org submission
- **Padrao:** `wordpress_org_submission == true AND gpl == "nao"`
- **Acao:** PAUSAR. Rejection.

### R11 — Sem HMAC signature em webhook producer
- **Padrao:** `webhook_producer == true AND hmac_signature == "nao"`
- **Acao:** PAUSAR. Forgery.

### R12 — Sem retry policy em webhook producer
- **Padrao:** `webhook_producer == true AND retry_policy == "nao"`
- **Acao:** PAUSAR. Lost events.

### R13 — API versioning igual entre web e mobile
- **Padrao:** `multi_surface_web_mobile == true AND api_versioning_window_uniform == true`
- **Acao:** AVISAR. Mobile precisa more lenient.

### R14 — Sem mapa de superficies em multi-surface claim
- **Padrao:** `multi_surface_claim == true AND surface_map == "nao"`
- **Acao:** AVISAR. Drift.

### R15 — Mobile native sem offline em flow critico
- **Padrao:** `mobile_native == true AND critical_flow_offline == "nao"`
- **Acao:** AVISAR. Bad UX.

### R16 — Sem code push em mobile hybrid
- **Padrao:** `mobile_hybrid == true AND code_push == "nao"`
- **Acao:** AVISAR. Slow iterations.

### R17 — Background persistent em MV3
- **Padrao:** `manifest_v3 == true AND background_persistent == true`
- **Acao:** PAUSAR. Service workers terminate.

### R18 — Sem Windows EV cert em scale
- **Padrao:** `windows_distribution_scale == true AND code_signing == "standard"`
- **Acao:** AVISAR. SmartScreen warnings.

### R19 — Webhook payload sem versioning
- **Padrao:** `webhook_producer == true AND payload_versioning == "nao"`
- **Acao:** AVISAR. Breaking consumers.

### R20 — IAP commission ignorada em mobile pricing
- **Padrao:** `mobile_native_iap == true AND commission_accounted == "nao"`
- **Acao:** AVISAR. 15-30% margin loss.

---

## Referencias cruzadas

- **Taxonomy:** `_core/MODELING_PORTAL/core/lens-31-surfaces/taxonomy.md`
- **Eixos canonicos:** `_core/DECISION_AXES_BY_LENS.md` (secao Lente 31)
- **Refinamentos por plataforma (v1.14+):** `_core/MODELING_PORTAL/platforms/{plataforma}/lens-31/`
- **Agente da lente:** `agents/modeling/wave-5/lens-31-surfaces.md`

## Historico

| Versao | Data | Mudancas |
|--------|------|----------|
| 1.0.0 | 2026-05-27 | Versao inicial (template generico). |
| 1.1.0 | 2026-05-28 | Materializacao completa (axis-cross 22kB+). Termos taxonomicos canonicos em ingles. 7 arquetipos (A=Web-Only SaaS, B=Web+Mobile React Native Universal, C=Multi-Surface Enterprise Web+iOS+Android+Desktop+Extension, D=Mobile-First Native iOS+Android Swift+Kotlin, E=Extension-Heavy Productivity Chrome+Firefox+Safari+Edge, F=WordPress Plugin SaaS-Bridged, G=Webhook-First Platform). 9 categorias anti-padroes cruzados. 9 categorias heuristicas. 20 regras invalidas R1-R20. |
