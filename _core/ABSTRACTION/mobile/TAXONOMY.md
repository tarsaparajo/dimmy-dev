# ABSTRACTION/mobile/TAXONOMY — Refinamentos de Abstracao para Mobile (iOS / Android)

**Tipo:** Documento canonico — taxonomia de abstracao especifica para apps mobile nativos e hibridos.
**Consumidor primario:** `abstraction-foresight` quando briefing detecta superficie mobile (iOS / Android / Flutter / React Native / Compose Multiplatform).
**Companheiro:** `_core/ABSTRACTION/mobile/AXES_CATALOG.md`.
**Heranca canonica:** complementa `_core/ABSTRACTION/core/TAXONOMY.md`.

---

## Filosofia

Mobile e fundamentalmente diferente de backend SaaS em **cinco** dimensoes que mudam quase tudo sobre abstracao:

1. **Lifecycle gerenciado pelo OS, nao por orquestrador.** Apps mobile sao **mortos a qualquer momento** pelo iOS / Android quando memoria escassa ou usuario manda em background. Code roda em foreground, em background limitado, ou nao roda. Nao ha "process supervisor restarting" — ha "OS killing and possibly relaunching with state recovery".
2. **Recursos escassos e variaveis.** Bateria, thermal state, network instavel, memoria limitada, disco limitado. Backend ignora; mobile **otimiza por isso primeiro**.
3. **Distribuicao via gatekeeper.** App Store + Play Store sao **gatekeepers** com policies (privacy nutrition labels, target API levels, content restrictions). Update so via build + review. Sem hotfix backend-style.
4. **UI thread sagrado.** UI block = ANR (Android Not Responding) OR jank (iOS). Toda I/O fora da main thread, sempre.
5. **Offline-first nao e otimizacao — e requisito.** Usuario perde sinal no metro / aviao / parking lot. App tem que continuar funcionando OR explicitamente declarar "preciso de internet".

---

## Camadas refinadas (sob lente mobile)

### Provider (Strategy) — mobile

Em mobile, "Provider" tipicamente significa:
- **SDK do vendor** embutido no app (Firebase, Amplitude, Mixpanel, Segment, RevenueCat, OneSignal).
- **Remote Config provider** (Firebase Remote Config, LaunchDarkly Mobile, Statsig Mobile, AWS AppConfig).
- **Auth provider** (Firebase Auth, Auth0 Native SDK, Clerk, Apple Sign In, Google Sign In).
- **Push notification provider** (APNs, FCM, OneSignal, Braze).
- **In-App Purchase provider** (Apple IAP, Google Play Billing, RevenueCat como wrapper).
- **Crash reporting** (Crashlytics, Sentry, Bugsnag).

Vocabulario mobile tipico: "swap SDK exige release", "Remote Config kill switch para feature", "lazy SDK init para reduzir cold start".

### Adapter — mobile

Mobile Adapter tipicamente vive em camada de Repository OR Service. Adapter mobile lida com:
- **Threading concerns:** chamada SDK acontece em background dispatcher (Coroutines / Combine / GCD); resultado entregue em main para UI.
- **Lifecycle awareness:** Adapter respeita lifecycle do componente que o consome (Activity, ViewController) — cancela operacoes pendentes em destroy/dealloc.
- **Resource hints:** Adapter sinaliza ao OS prioridade da operacao (background fetch, expedited job, foreground service).

### Driver / SDK / HTTP Client — mobile

Camada quase sempre presente — vendor expoe SDK nativo (Firebase Native SDK, Stripe SDK Mobile, etc.). HTTP direto e raro (apenas para APIs do proprio backend, via Retrofit / Alamofire / URLSession / Ktor / OkHttp).

### External System — mobile

Sistemas externos mobile: backend proprio (API), vendors SaaS via SDK, APIs do OS (Camera, Location, Bluetooth, NFC, Health Kit, Speech), peripherals (BLE devices, NFC tags, USB), outros apps (deep links, app-to-app communication).

### Camadas novas (especificas mobile)

#### Camada nova mobile-1 — Lifecycle Phase

App mobile passa por estados (Cold start, Warm start, Foreground, Background, Suspended, Terminated). **Cada camada do dominio precisa estar consciente do lifecycle phase atual** OR delegar a um Lifecycle Coordinator.

Vocabulario: `onCreate / onResume / viewDidAppear / sceneWillEnterForeground`.

#### Camada nova mobile-2 — Thread / Dispatcher Context

Iguais a "execution context" backend, mas com **constraint duro de main thread**. Toda camada declara em qual thread/dispatcher executa.

Vocabulario: `Main / IO / Default Dispatchers` (Kotlin), `MainActor / Task.detached` (Swift Concurrency), `DispatchQueue.main / .global(qos:)` (GCD).

#### Camada nova mobile-3 — Persistence Layer Local

Mobile tem **persistencia local** como camada primaria (nao cache do servidor). Room (Android), Core Data / SwiftData (iOS), Realm, SQLDelight, GRDB.

#### Camada nova mobile-4 — Sync / Reconciliation Layer

Camada que reconcilia state local com backend. Conflict resolution policies (last-write-wins, CRDT, server-wins), background sync workers, sync conflict UI.

---

## Padroes de composicao especificos de mobile

Alem dos 15 do core:

| # | Padrao | Pergunta que responde | Exemplo |
|---|--------|------------------------|---------|
| m1 | **Repository Pattern** | Onde mora a logica de cache + remoto? | `UserRepository` agrega Room + Retrofit, com policy de cache |
| m2 | **MVVM / MVI / MVU** | Como separar UI state de logica? | Compose + ViewModel + StateFlow (Android); SwiftUI + ObservableObject (iOS); TCA / The Composable Architecture |
| m3 | **Use Case / Interactor** | Onde mora a logica de aplicacao? | `LoginUseCase` orquestra `AuthRepository` + `AnalyticsRepository` + `SessionRepository` |
| m4 | **Lifecycle-Aware Component** | Como componentes respondem a Activity / Fragment lifecycle? | LifecycleObserver, LifecycleScope (Android); UIViewController hooks (iOS) |
| m5 | **WorkManager / BGTaskScheduler** | Como agendar trabalho que sobrevive ao app fechar? | WorkManager periodic / one-time (Android); BGAppRefreshTask / BGProcessingTask (iOS) |
| m6 | **Deep Link Router** | Como app responde a URL externa? | NavController com nav graph + deep links (Android); URL routing + Universal Links (iOS) |
| m7 | **Background Sync Coordinator** | Como sincronizar dados em background respeitando bateria / network? | Worker com constraints (Wi-Fi only, charging, idle) |
| m8 | **Offline Queue** | Como armazenar acoes do usuario para sync quando network voltar? | Pending actions table + background worker que drena |

---

## Painel administrativo — componentes para mobile

> Diferente de backend, mobile NAO tem painel admin nativo. **Painel admin de mobile vive no backend** + **mobile consume via SDK**.

| Componente | Manifestacao mobile |
|------------|---------------------|
| Capability Catalog | Lista declarada em strings/resources OR em config remoto |
| Feature Flags | Remote Config (Firebase / LaunchDarkly / Statsig Mobile) consumido em runtime |
| Provider Resolver | Tipicamente decidido pelo backend (mobile consome o que backend escolheu) |
| Routing Rules | Deep link routing + nav graph |
| Observability | Crashlytics + Performance Monitoring + Analytics (Firebase / Sentry / Datadog Mobile RUM) |
| Cost Controls | Em LLM mobile: caps em SDK; tipicamente backend gerencia |
| Audit Logs | Eventos de UX em Analytics; acoes sensitivas refletidas em backend audit log |
| Versioning | App version + minimum supported version + force update prompt |
| Sandbox / Test Mode | Build flavor (debug / release / staging / production) + TestFlight / Play Internal |
| Deprecation | Force update prompt quando app version < minimum supported |

---

## Heuristicas especificas de mobile

- **Offline-first sem retry queue e decorativo.** Mostrar "Erro de conexao" quando usuario tentou enviar mensagem = pessimo UX. Salvar localmente + sync depois = bom UX. Retry queue obrigatorio para acoes destrutivas do usuario.

- **Cold start abaixo de 2s e meta-canonica.** Cold start > 2s = usuario abandona. Toda inicializacao pesada (analytics SDK init, font loading, RemoteConfig fetch) deve ser lazy / off-main-thread / postergada.

- **Bateria e SLA implicito.** App que drena 5% bateria em 30min de uso e percebido como "broken". Background tasks, location tracking, BLE scanning, WebSocket sempre-aberto = consumo. Audit periodico de battery profile.

- **Memory pressure mata mais que crashes obvios.** OS termina apps em memory pressure silenciosamente. App-killed-by-OS aparece como "crash" mas raiz e uso de memoria. Memory profiling > crash reporting em mobile.

- **Network instavel e o caso normal.** Wi-Fi metro intermitente, 3G ruim, transition entre cell tower. Toda chamada de rede deve ter timeout curto (10-30s, nao 5min), retry com backoff, e fallback para cache local.

- **App Store review nao e bug fix express.** Hotfix em mobile demora 24-72h para entrar nas lojas. Sistema de Remote Kill Switch + Feature Flag remote eh **obrigatorio** para desligar features problematicas sem release.

- **In-App Purchase nao e Stripe.** Apple/Google IAP tem regras proprias: subscription state vive no Apple/Google, NOT no backend. Webhook de "subscription cancelled" vem da loja, nao do user. RevenueCat OR codigo proprio para reconciliar.

- **Migration de schema local exige planejamento.** Drop column em Room/Core Data quebra app de usuarios em version antiga. Migrations versionadas, testadas, com rollback path.

- **Background execution tem orcamento.** iOS BGTask: ~30s. Android WorkManager: respeitando Doze + App Standby. Excedeu orcamento = OS termina. Nao confiar em "loop infinito em background" como em backend.

- **Privacy Nutrition Labels mudam o que pode ser coletado.** Apple obriga declaracao de dados coletados; permissions runtime obrigatorias. Adicionar SDK = revisar privacy manifest. SDK que coleta dados sem declarar = app rejeitado.

- **Theme + Dark Mode + Dynamic Type sao requisitos, nao adendos.** Usuarios esperam tema do sistema respeitado. Hardcode de cores = bug de acessibilidade.

- **Touch target minimo 44pt iOS / 48dp Android.** Botao menor = inacessivel + rejected by review.

- **App Store metadata e parte do produto.** Screenshots, descricao, keywords definem conversion. Mudancas em UI exigem screenshots novos = parte do release process.

---

## Arquetipos de produto mobile

### Arquetipo Mobile-A — Consumer Freemium

**Contexto tipico:** app B2C com base gratuita + premium subscription via IAP. Foco em ASO (App Store Optimization) + retention via push.

**Combinacao base:**
- Backend leve (auth + sync + analytics aggregation).
- Local-first storage (SQLite via Room/Core Data).
- Push notifications via FCM/APNs.
- IAP via RevenueCat (abstrai Apple/Google).
- Crash + analytics: Sentry + Amplitude OR Firebase suite.
- Feature flags via Firebase Remote Config OR Statsig Mobile.
- Single locale inicial, i18n preparado.

### Arquetipo Mobile-B — Consumer Premium

**Contexto tipico:** app pago upfront OR subscription cara, foco em qualidade percebida.

**Combinacao base:**
- Igual ao A mas com mais investimento em UX (animations, haptics, custom navigation).
- Analytics restritivo (privacy-first).
- Sem ads.
- Custom design system com tokens.

### Arquetipo Mobile-C — Enterprise / MDM-managed

**Contexto tipico:** app B2B para enterprise, distribuido via MDM (Mobile Device Management) OR enterprise app store. Politicas restritivas.

**Combinacao base:**
- Auth via SSO corporativo (Azure AD, Okta).
- Compliance heavy (data at rest encryption, certificate pinning, jailbreak/root detection).
- Configurable via MDM (AppConfig.org standard).
- Sem analytics / minimo, sem trackers de terceiros.
- Possible: backend on-premise OR private cloud.

### Arquetipo Mobile-D — Hybrid Web-Mobile (Companion App)

**Contexto tipico:** mobile e companion de produto web principal. Replicar parte do produto, nao todo.

**Combinacao base:**
- Tipicamente WebView pesado OR React Native / Flutter para shared codebase.
- Backend = mesma API do produto web.
- Feature parity declarada — algumas features so na web (admin, complex flows).
- Push notifications como ponte de engajamento.

### Arquetipo Mobile-E — AI-Native Mobile

**Contexto tipico:** app onde IA core (chat, voice assistant, image generation, on-device inference).

**Combinacao base:**
- On-device inference (Core ML, ML Kit, TensorFlow Lite, MediaPipe) para low-latency / privacy.
- LLM API calls via backend (mobile NAO chama OpenAI direto — backend proxy + caps).
- Streaming via SSE / WebSocket.
- Voice input/output (Speech framework iOS, SpeechRecognizer Android).
- Cost Controls via backend caps + Remote Config kill switch.

---

## Gatilhos de deteccao (briefing -> consultar mobile)

### Modalidade explicita

- Termos: "iOS", "Android", "mobile app", "app nativo", "app hibrido", "React Native", "Flutter", "Kotlin Multiplatform", "Swift", "Compose", "SwiftUI", "App Store", "Play Store", "TestFlight".

### Modalidade implicita

- Briefing menciona "usuario sempre com app aberto" -> requisitos de bateria / background.
- Briefing menciona "offline" / "sem internet" -> Offline-first / Sync Layer.
- Briefing menciona "notificacao push" -> APNs/FCM + Push Provider.
- Briefing menciona "compra dentro do app" / "assinatura" -> IAP + StoreKit/Play Billing.
- Briefing menciona "camera", "GPS", "Bluetooth", "biometria" -> permissions + sensor abstraction.
- Briefing menciona "deep link", "open from URL" -> Deep Link Router.

---

## Anti-padroes especificos mobile

- **Bloqueio na main thread.** I/O sincrona em UI thread = ANR Android / jank iOS. Async sempre.

- **Singleton de Activity / ViewController.** Activity vive ate OS terminar; manter referencia forte vaza memoria + crash em config change.

- **Lifecycle observer sem cleanup.** Observer registrado em onCreate mas nao removido em onDestroy = memory leak + acesso a contexto morto.

- **SDK init em main thread.** Firebase + Analytics + Crashlytics + RemoteConfig todos em onCreate = cold start de 5s+. Lazy init obrigatorio.

- **Background work sem WorkManager / BGTask.** Service que tenta rodar sempre = Android Doze mata; iOS suspende. Usar APIs corretas.

- **Network call sem timeout / retry / fallback.** Usuario no metro = app trava na splash.

- **Sem skeleton loaders / shimmer.** Loading spinner branco = percepcao de lentidao.

- **IAP gerenciado por backend.** Apple/Google IAP NAO permite — receipts viajam Apple → mobile → backend para verify. Backend nao pode iniciar IAP.

- **Permissions todas em onboarding.** Pedir Camera + Location + Notifications + Photos no startup = usuario nega tudo. Pedir contextualmente (just-in-time).

- **Dark mode hardcoded.** UIColor.black em toda UI = ignora preferencia do sistema. Semantic colors / dynamic colors / asset catalog dark variants.

- **Theme + dynamic type ignorados.** Acessibilidade quebrada em iOS.

- **Touch target 32x32.** Botoes muito pequenos = rejected by review + bad UX para fingers normais.

---

## Conexao com core e com outras plataformas

### Heranca do core

- 11 camadas: respeitadas com vocabulario mobile.
- 15 padroes: aplicaveis (Module = framework / module Gradle / SPM target; Service = use case; Provider = SDK; etc.).
- Painel: existe mas vive no backend; mobile **consome** via SDK.
- 14 heuristicas universais: aplicaveis com refinamentos mobile.

### Refinamentos sobre o core

- Adiciona 4 camadas mobile (Lifecycle Phase, Thread Context, Persistence Local, Sync Layer).
- Adiciona 8 padroes mobile (Repository, MVVM/MVI, Use Case, Lifecycle-Aware, WorkManager, Deep Link Router, Background Sync, Offline Queue).
- Adiciona 13 heuristicas mobile (Offline, Cold Start, Bateria, Memory, Network instavel, App Store, IAP, Migration local, Background budget, Privacy Labels, Theme, Touch target, App Store metadata).

### Cross-platform consistency (com backend)

| Eixo | Regra mobile ↔ backend |
|------|--------------------------|
| Feature Flag | Mesma flag em backend + mobile via Remote Config provider unificado (LaunchDarkly cross-platform, Statsig). |
| Tenant Abstraction | Mobile declara tenant em JWT/header de cada request; backend valida. |
| Auth | Mobile usa SDK do auth provider (Auth0, Clerk, Firebase) que troca codigo por token; backend valida token. |
| Push Notifications | Backend dispara via provider (FCM/APNs/OneSignal); mobile recebe + handle. |
| IAP | Mobile inicia IAP; receipt sobe pro backend; backend valida com Apple/Google + atualiza tenant entitlements. |
| Sync | Mobile sync via API REST/GraphQL OR WebSocket OR sync engine (Replicache, Watermelon, Powersync). |
| Analytics | Mobile envia eventos via SDK do analytics provider; backend NAO duplica eventos UX (audit log apenas para mutations). |

### Cross-platform consistency (com extension / desktop)

- Auth: tipicamente compartilha provider (Auth0, Clerk) — usuario faz login em qualquer surface, token e portavel.
- Feature Flag: mesma flag, mas tooling pode ser diferente (Firebase Remote Config nao funciona em extension; LaunchDarkly funciona em todas).
- Sync: dificil — cada surface tem storage local. Backend e source of truth.

---

## Limites

- Decisao de **se** ter mobile companion -> Architecture Gate / lens-31-surfaces.
- Decisao de **stack** mobile (Swift vs Flutter vs React Native vs KMP) -> Stack Gate.
- Modelagem de UX especifica -> lens-05-experience, lens-06-ui-macro.

---

## Referencias cruzadas

- **Core:** `_core/ABSTRACTION/core/TAXONOMY.md`
- **Axes mobile:** `_core/ABSTRACTION/mobile/AXES_CATALOG.md`
- **Backend (sincronia):** `_core/ABSTRACTION/backend-saas/`
- **Indice:** `_core/ABSTRACTION/README.md`

## Historico de versoes

| Versao | Data | Mudancas |
|--------|------|----------|
| 1.0.0 | 2026-05-27 | Versao inicial materializada em v1.12.0. 4 camadas mobile novas + 8 padroes especificos + 13 heuristicas especificas + 5 arquetipos (Consumer Freemium, Consumer Premium, Enterprise/MDM, Hybrid Web-Mobile, AI-Native) + 11 anti-padroes + regras de cross-platform consistency. |
