# ABSTRACTION/mobile/AXES_CATALOG — Eixos de Abstracao Especificos para Mobile

**Tipo:** Documento canonico — catalogo de eixos transversais de abstracao especificos para mobile.
**Consumidor primario:** `abstraction-foresight` quando briefing detecta superficie mobile.
**Companheiro:** `_core/ABSTRACTION/mobile/TAXONOMY.md`.
**Heranca canonica:** complementa `_core/ABSTRACTION/core/AXES_CATALOG.md`.

---

## Filosofia

Mobile tem eixos proprios que nao existem em backend, e refinamentos especificos de varios eixos genericos. Os 10 eixos especificos abaixo capturam as decisoes que tipicamente apenas mobile demanda.

---

## Refinamentos dos 18 eixos genericos sob lente mobile

### Refinamento do Eixo 1 — Provider Abstraction em mobile

**Manifestacao mobile:** Provider = SDK embutido no app. Trocar provider = nova release + review (24-72h em iOS, 1-24h em Android). Provider Resolver vive **no backend** que mobile consume via Remote Config.

### Refinamento do Eixo 2 — Environment Abstraction em mobile

**Manifestacao mobile:** "environment" = build flavor + scheme. iOS schemes (Debug / Staging / Beta / Production), Android product flavors. Endpoints / API keys / Firebase projects diferentes por flavor.

**Diferenca vs backend:** mobile nao tem "container env vars" — config envelopada no build. Mudar env exige recompilar.

### Refinamento do Eixo 4 — Feature Abstraction em mobile

**Manifestacao mobile:** Remote Config como **kill switch obrigatorio**. Sem ele, feature problematica fica viva ate proxima release.

### Refinamento do Eixo 10 — Resource Abstraction em mobile

**Manifestacao mobile:** recursos sao **CPU, memoria, bateria, disco, network, sensors**. Bateria e thermal sao **recursos primarios** que nao existem em backend.

### Refinamento do Eixo 11 — Pricing Abstraction em mobile

**Manifestacao mobile:** **Apple IAP / Google Play Billing** sao gatekeepers obrigatorios para subscriptions digitais. Stripe / Adyen / outros NAO podem ser usados (proibido por App Store policy). RevenueCat OR codigo proprio para reconciliar receipts.

### Refinamento do Eixo 12 — Identity Abstraction em mobile

**Manifestacao mobile:** Sign In with Apple obrigatorio se tiver outros social logins (regra Apple). Biometria (Face ID, Touch ID, fingerprint) como segundo fator. Keychain / Keystore para token storage.

### Refinamento do Eixo 14 — Execution Abstraction em mobile

**Manifestacao mobile:** **Constraint duro de main thread + lifecycle do app**. Modos: main thread (UI), background dispatcher (I/O), WorkManager / BGTask (background gerenciado pelo OS), Foreground Service (Android, tarefas longas com notificacao), Push Notification (wake-up via FCM/APNs).

### Refinamento do Eixo 15 — Experience Abstraction em mobile

**Manifestacao mobile:** Material Design (Android), Human Interface Guidelines (iOS) — design systems do OS sao **default**. Custom design system precisa respeitar gestos / safe area / dynamic type / dark mode.

### Refinamento do Eixo 16 — Localization Abstraction em mobile

**Manifestacao mobile:** strings em `.strings` (iOS) / `strings.xml` (Android). Pluralizacao via Stringsdict / `quantity strings`. Dynamic type + RTL handling. App Store metadata localized por mercado.

### Refinamento do Eixo 17 — Event Abstraction em mobile

**Manifestacao mobile:** Push Notifications como event externa principal. Local Notifications (scheduled by app). NotificationCenter (iOS) / LocalBroadcastManager / SharedFlow (Android) para events internos.

### Refinamento do Eixo 18 — State Abstraction em mobile

**Manifestacao mobile:** State da UI gerenciado via MVVM / MVI / TCA. State persistente local (Room / Core Data / SwiftData). State sync com backend via Repository.

---

## Eixos novos especificos de mobile

### Eixo mobile-1 — Battery Abstraction — "quanto custa em energia"

**Pergunta que responde:** "como o app consume bateria — operacoes locais, network, background tasks, sensors?".

**Decisao impacta:**
- Percepcao do usuario sobre o app ("drena bateria" = abandono).
- Disponibilidade em background (Doze Mode Android, App Nap iOS quando bateria baixa).

**Padroes tipicos:**
- Defer expensive work to charging + Wi-Fi (WorkManager constraints).
- Batch network calls.
- Throttle GPS / BLE scanning.
- Lazy load assets.

### Eixo mobile-2 — Offline / Connectivity Abstraction — "como funciona sem internet"

**Pergunta que responde:** "como o app se comporta quando network ausente / instavel — fail completamente, degraded mode, offline-first com sync depois?".

**Decisao impacta:**
- Percepcao de robustez ("metro / aviao / mall = app inutil" = bad).
- Custo de implementacao (offline-first = sync layer obrigatoria).

**Padroes tipicos:**
- Cache de leitura via Repository.
- Offline Queue para escritas.
- Background Sync Worker.
- Conflict resolution policy.

### Eixo mobile-3 — Background Execution Abstraction — "como rodar quando app nao esta aberto"

**Pergunta que responde:** "que primitiva usar para work em background — WorkManager / BGTask / Foreground Service / Push wake-up / silent push?".

**Decisao impacta:**
- Confiabilidade (Doze, App Standby, low memory kill).
- Bateria.

### Eixo mobile-4 — App Distribution Abstraction — "como chegar no device do usuario"

**Pergunta que responde:** "App Store + Play Store, OR Enterprise MDM, OR sideload (Android), OR TestFlight / Play Internal Testing, OR alternative stores (F-Droid, Aurora, Amazon, Huawei)?".

**Decisao impacta:**
- Audiencia possivel.
- Custo de review.
- Compliance especifico per store.

### Eixo mobile-5 — Platform Coverage Abstraction — "iOS, Android, ou ambos, e em que paridade"

**Pergunta que responde:** "iOS-only, Android-only, ou ambos? Se ambos, paridade total OR features platform-specific? Native shared OR cross-platform (Flutter, RN, KMP, Compose Multiplatform)?".

**Decisao impacta:**
- Time / custo de manutencao.
- Velocidade de release.
- Capacidade de usar APIs nativas avancadas.

### Eixo mobile-6 — Permissions Abstraction — "que permissoes pedir, quando, e como degradar quando negadas"

**Pergunta que responde:** "Camera, Location (always vs when-in-use vs precise vs approximate), Photos, Notifications, Contacts, Calendar, Microphone, BLE, Health, Tracking — quais e quando?".

**Decisao impacta:**
- Privacy nutrition labels.
- Onboarding flow (pedir tudo no inicio vs just-in-time).
- Feature degradation quando negado.

### Eixo mobile-7 — Local Persistence Abstraction — "como persistir dados no device"

**Pergunta que responde:** "SQLite (Room, GRDB, SQLDelight), Core Data, SwiftData, Realm, IndexedDB-equivalent, file system, Keychain, EncryptedSharedPreferences?".

**Decisao impacta:**
- Performance.
- Migration complexity.
- Encryption-at-rest.

### Eixo mobile-8 — Sync Strategy Abstraction — "como sincronizar local com remoto"

**Pergunta que responde:** "Polling, WebSocket, SSE, Push-based, Sync Engine (Replicache, PowerSync, WatermelonDB, RxDB), CRDT?".

**Decisao impacta:**
- Real-time vs eventual consistency.
- Bateria + network usage.
- Conflict resolution complexity.

### Eixo mobile-9 — In-App Purchase / Subscription Abstraction — "como cobrar dentro do app"

**Pergunta que responde:** "Apple IAP direto, Google Play Billing direto, RevenueCat / Adapty / Glassfy como wrapper, OR side-loaded payment (Stripe — proibido em consumer apps)?".

**Decisao impacta:**
- Taxa Apple/Google (15-30%).
- Complexity de subscription state management.
- Cross-platform subscription portability.

### Eixo mobile-10 — Update Strategy Abstraction — "como push updates para usuarios"

**Pergunta que responde:** "App Store update OR CodePush (React Native, deprecated) OR Expo Updates OR JSBox/Hermes JS updates OR Remote Config feature flags OR Force update prompt?".

**Decisao impacta:**
- Speed de hotfix (App Store: 24-72h vs Remote Config: minutos).
- Compliance (Apple proibe certos tipos de OTA update para JS / native code).

---

## Visao geral — composicao multi-superficie

Mobile **raramente** existe sozinho — quase sempre acompanha backend. Eixos mobile tem cross-platform consistency forte com backend (ver tabela em `TAXONOMY.md`).

---

## Contrato de uso pelo `abstraction-foresight`

Quando briefing detecta superficie mobile:

1. Carrega `core/AXES_CATALOG.md`.
2. Carrega este (`mobile/AXES_CATALOG.md`).
3. Para cada eixo do core, considera refinamento mobile.
4. Adiciona 10 eixos especificos.
5. Cross-checa com backend (se existir) para identificar gaps de cross-platform consistency.

---

## Referencias cruzadas

- **Core:** `_core/ABSTRACTION/core/AXES_CATALOG.md`
- **Taxonomy mobile:** `_core/ABSTRACTION/mobile/TAXONOMY.md`
- **Backend (sincronia):** `_core/ABSTRACTION/backend-saas/`

## Historico de versoes

| Versao | Data | Mudancas |
|--------|------|----------|
| 1.0.0 | 2026-05-27 | Versao inicial v1.12.0. 11 refinamentos sobre eixos genericos + 10 eixos especificos mobile (Battery, Offline, Background Execution, App Distribution, Platform Coverage, Permissions, Local Persistence, Sync Strategy, IAP, Update Strategy). |
