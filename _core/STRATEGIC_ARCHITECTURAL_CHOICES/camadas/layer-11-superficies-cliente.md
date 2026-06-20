---
parent: _core/STRATEGIC_ARCHITECTURAL_CHOICES.md
split_axis: camadas
discriminator: layer-11-superficies-cliente
reading_contract: fragment_of_cohesive_set
cohesive_set_id: cs-strategic-architectural-choices
must_read_together_with:
  - _core/STRATEGIC_ARCHITECTURAL_CHOICES/camadas/layer-01-estilo-macro.md
  - _core/STRATEGIC_ARCHITECTURAL_CHOICES/camadas/layer-02-composicao-produto.md
  - _core/STRATEGIC_ARCHITECTURAL_CHOICES/camadas/layer-03-organizacao-dominio.md
  - _core/STRATEGIC_ARCHITECTURAL_CHOICES/camadas/layer-04-backend-aplicacao.md
  - _core/STRATEGIC_ARCHITECTURAL_CHOICES/camadas/layer-05-frontend-experiencia.md
  - _core/STRATEGIC_ARCHITECTURAL_CHOICES/camadas/layer-06-dados-persistencia.md
  - _core/STRATEGIC_ARCHITECTURAL_CHOICES/camadas/layer-07-eventos-mensagens.md
  - _core/STRATEGIC_ARCHITECTURAL_CHOICES/camadas/layer-08-infra-deploy.md
  - _core/STRATEGIC_ARCHITECTURAL_CHOICES/camadas/layer-09-multi-tenant.md
  - _core/STRATEGIC_ARCHITECTURAL_CHOICES/camadas/layer-10-seguranca-governanca.md
  - _core/STRATEGIC_ARCHITECTURAL_CHOICES/camadas/layer-11-superficies-cliente.md
  - _core/STRATEGIC_ARCHITECTURAL_CHOICES/camadas/layer-12-ai-agentic.md
  - _core/STRATEGIC_ARCHITECTURAL_CHOICES/camadas/layer-13-organizacao-codigo.md
  - _core/STRATEGIC_ARCHITECTURAL_CHOICES/camadas/layer-14-decisoes-transversais.md
  - _core/STRATEGIC_ARCHITECTURAL_CHOICES/sintese-horizontal-e-casos.md
---

> ⚠️  **FRAGMENTO DE CONJUNTO COESO (P19)** — Este arquivo é uma parte do substrato fragmentado `_core/STRATEGIC_ARCHITECTURAL_CHOICES.md` (eixo `camadas`, discriminador `layer-11-superficies-cliente`). Ele NÃO é autossuficiente. As 14 camadas são lidas em conjunto pelo `architecture-gate` para congelar a forma do sistema. Para entender a verdade arquitetural completa, leia o conjunto coeso via `/brain-query cohesive STRATEGIC_ARCHITECTURAL_CHOICES` ou abra o índice em `_core/STRATEGIC_ARCHITECTURAL_CHOICES.md`.
>
> **Conjunto coeso:** índice + 14 camadas + 1 síntese horizontal/casos canônicos = 16 arquivos.


---

## 11. Superfícies de Cliente, Distribuição e Ciclo de Vida
> **Diagnóstico:** quais superfícies de cliente o produto tem, como elas se relacionam, e quais decisões transversais conectam todas?

Esta camada é o mapa completo das superfícies que consomem (e às vezes alimentam) o backend do produto. Ela é decidida no Architecture Decision Gate com base no briefing (que já lista as superfícies pretendidas) e na Onda 0 (Posicionamento informa a estratégia de superfícies — produto-led growth pode justificar extensão como vetor de aquisição; SMB pode dispensar mobile; enterprise pode exigir desktop offline). É também a camada que mais alimenta a Lente 31 do Framework de Modelagem.

### Eixos de decisão estruturais (transversais a todas as superfícies)

Antes de listar as superfícies em si, há decisões transversais que valem para qualquer combinação de superfícies. Essas decisões têm autoridade sobre as decisões internas de cada superfície:

**Eixo 1 — Estratégia de autenticação unificada.** Como um usuário autenticado em uma superfície é reconhecido nas outras? Opções estruturais: SSO via OAuth/OIDC com refresh token strategy específica por superfície (PKCE para mobile/extensão/desktop, sessão para web, API key+escopo para plugin/SDK); identidade federada via provedor único; tokens de longa duração com revogação centralizada; tokens de curta duração com refresh frequente.

**Eixo 2 — Política de versionamento de API multi-superfície.** Como o backend versiona suas APIs sabendo que clientes (especialmente mobile e plugin) podem ficar muito tempo em versões antigas? Opções estruturais: versionamento por path (/v1/, /v2/), por header, por content negotiation; deprecation policy com janela mínima garantida; campos opcionais com retrocompatibilidade indefinida; breaking changes coordenadas com release de superfícies.

**Eixo 3 — Estratégia de fragmentação de versão aceita.** Quanto tempo o backend tolera múltiplas versões simultâneas em produção? Opções estruturais: força atualização (kill switch para versões antigas); janela limitada (ex: suporte por 12 meses); janela indefinida (compatibilidade eterna). Quanto mais permissiva, maior o custo de manutenção do backend.

**Eixo 4 — Estratégia de reuso de código entre superfícies.** Quanto da lógica de domínio vive em pacote compartilhado? Opções estruturais: tudo replicado (cada superfície implementa do zero); pacote compartilhado de tipos/contratos apenas (TypeScript types, Protobuf); pacote compartilhado de tipos + lógica de validação (Zod, Pydantic shared); pacote compartilhado de domínio inteiro (Rust core via WASM, Kotlin Multiplatform, .NET MAUI shared); estratégia híbrida com camadas claras do que é compartilhado e o que é específico.

**Eixo 5 — Estratégia de offline e sync.** Quais superfícies precisam funcionar offline e como sincronizar quando voltam online? Opções estruturais: sem offline (online sempre); offline com queue de ações (replay quando online); offline com cache de leitura (read offline, write online); offline-first com CRDTs (estado convergente); offline-first com last-write-wins; offline-first com server-authoritative (cliente propõe, servidor decide).

**Eixo 6 — Estratégia de telemetria e observabilidade por superfície.** Como cada superfície reporta crashes, métricas e eventos de produto, mantendo coerência cross-superfície? Opções estruturais: stack unificada (mesmo SDK em todas as superfícies); stacks especializadas por superfície com taxonomia compartilhada; mistura controlada (crash reporting nativo + analytics unificados).

**Eixo 7 — Estratégia de release coordenado.** Quando uma feature exige mudança coordenada entre backend e múltiplas superfícies, como é orquestrada? Opções estruturais: backend sempre primeiro com retrocompatibilidade (clientes velhos continuam funcionando); feature flags coordenadas (backend ativa quando todas as superfícies estiverem prontas); release simultâneo coordenado (raro, frágil); modo de duas fases (deploy com flag off, ativação posterior).

**Eixo 8 — Postura de sub-design-systems por client (v0.15.0+).** Cada client (web, mobile, extension, desktop) pode adotar um de tres patterns para organizar seu(s) design-system(s). A decisao e tomada AQUI no Architecture Gate (forma macro) e refinada na Lente 6 (Onda 5) com tokens, hierarquia e Storybook strategy concretos. Opcoes estruturais por client:

- **`single_ds`** — um unico DS para todo o client. Default conservador.
- **`dual_ds_public_routes_and_interface`** — dois sub-DS por client com naturezas distintas: `public-routes-ds` (rotas publicas: landing, marketing, auth, recovery — tom expressivo, conversao, SEO) + `interface-ds` (interface autenticada: dashboard, app interno — densidade informacional, produtividade).
- **`hybrid_ds`** — um unico sub-DS quando publica e interface ja compartilham linguagem visual integral mas o time quer nomenclatura explicita de "sub-DS" para futuro.

Esta postura e **obrigatoriamente decidida por client antes da Onda 5**. Client sem postura declarada bloqueia DAG da Onda 5. A Lente 6 materializa `sub_design_systems_by_client[]` (catalogo concreto + tokens compartilhados/especificos + Storybook strategy). A Lente 7 popula `component_catalog_by_sub_ds[]`. Mudar postura depois e reabertura desta camada com revision-ADR + remodelagem das Lentes 6 e 7. Branch que adiciona client novo via Architecture Gate em modo `extend` deve declarar a postura sub-DS daquele client no mesmo ADR.

### Catálogo de superfícies — formato padrão

Cada superfície abaixo segue o mesmo padrão: **descrição** (o que é); **eixos de decisão internos** (escolhas dentro daquela superfície); **restrições e idiossincrasias** (o que essa superfície impõe que outras não impõem); **interação com decisões transversais** (como ela afeta os sete eixos transversais acima); **artefatos de saída na modelagem** (o que precisa ser produzido como output).

### 11.1 Web

**Descrição.** Aplicação acessada via browser, distribuída via servidor próprio ou CDN. Superfície primária da maioria dos produtos SaaS.

**Eixos de decisão internos.** Modelo de renderização (SPA/SSR/SSG/ISR/RSC, já tratado na camada 5); modelo de roteamento (client-side, server-side, híbrido); estratégia de bundling (single bundle, code splitting, route-based splitting); modelo de estado (Redux-style, Atomic, Reactive, Server Components); estratégia de cache (HTTP cache, service worker, edge cache); PWA sim/não.

**Restrições e idiossincrasias.** Atualização instantânea (F5 ou navegação); vasto ecossistema; SEO importa; primeira pintura crítica; CSP recomendada; sem acesso direto a sistema de arquivos sem permissão explícita; sem push nativo na maioria dos browsers (Web Push limitado).

**Interação com transversais.** Autenticação tipicamente por sessão server-side ou OAuth com refresh; versionamento permissivo (cliente sempre atualizado); fragmentação de versão é mínima; reuso de código tipicamente alto se o monorepo compartilha types; offline opcional via service worker; telemetria via Sentry ou equivalente; release simples (deploy = rollout).

**Artefatos de saída.** Site map, route map, modelo de renderização declarado, estratégia de bundling, política de cache, política de CSP.

### 11.2 Mobile Nativo (iOS, Android)

**Descrição.** App distribuído via App Store (iOS) e Play Store (Android), construído com SDK nativo (Swift/SwiftUI para iOS, Kotlin/Jetpack Compose para Android).

**Eixos de decisão internos.** Suporte a versões mínimas de OS (iOS 15+? Android API 26+?); arquitetura (MVVM, MVI, TCA para iOS; MVVM, MVI para Android); modelo de navegação (NavigationStack, Jetpack Navigation); estratégia de persistência local (Core Data, SwiftData, Realm; Room, DataStore); estratégia de networking (URLSession, Alamofire; Retrofit, Ktor); modelo de injeção de dependência; estratégia de modularização (modules nativos, frameworks).

**Restrições e idiossincrasias.** Distribuição com review humano (App Store review pode demorar dias e rejeitar; Play Store é mais permissivo mas tem revisão também); ciclo de release atrelado a aprovação; permissões granulares declaradas e solicitadas em runtime; deep linking universal (Universal Links iOS, App Links Android); push nativo (APNs, FCM); IAP com comissão de loja (15-30%); restrições da App Store (sem sideload em iOS; Play Store permite); biometria (Face ID, Touch ID, Android BiometricPrompt); restrições ATT (App Tracking Transparency) no iOS.

**Interação com transversais.** Autenticação via OAuth com PKCE armazenando tokens em Keychain/EncryptedSharedPreferences; versionamento estrito porque usuários ficam meses em versão antiga; fragmentação de versão é problema sério (precisa suportar versões antigas por 12-24 meses); reuso de código limitado entre iOS e Android se nativo, pode ser alto se híbrido; offline-first quase obrigatório para boa UX; telemetria via Crashlytics, Sentry mobile, Firebase Analytics; release coordenado com janela de aprovação.

**Artefatos de saída.** Versão mínima de OS suportada; matriz de devices testados; política de IAP se houver; estratégia de push; mapa de deep links; política de permissões.

### 11.3 Mobile Híbrido (React Native, Flutter, Capacitor, Ionic, Kotlin Multiplatform, .NET MAUI)

**Descrição.** App mobile distribuído pelas mesmas lojas que nativo, mas construído com framework que abstrai diferenças entre iOS e Android, permitindo reuso de código.

**Eixos de decisão internos.** Framework (React Native: maior ecossistema JS, ponte JS-nativo; Flutter: rendering próprio, dart, performance previsível; Capacitor/Ionic: web em webview com ponte nativa; KMP: Kotlin compilado para iOS e Android; MAUI: .NET cross-platform); estratégia de plugins nativos (quando o framework não cobre); estratégia de code push para atualização sem review (CodePush, EAS Update); estratégia de performance em listas grandes; estratégia de animação.

**Restrições e idiossincrasias.** Tudo do nativo, mais: trade-off de ficar refém do ritmo de atualização do framework; performance em listas grandes pode exigir otimizações específicas; ponte JS-nativo (em RN) tem overhead; Flutter renderiza tudo próprio, então widgets podem parecer levemente diferentes do nativo; code push muda regras de conformidade da App Store (não pode mudar funcionalidade significativa).

**Interação com transversais.** Tudo do mobile nativo, mais: reuso de código alto entre iOS e Android (60-95%) e potencialmente com web (em RN com React Native Web); CodePush permite atualizar lógica sem release de loja, alterando estratégia de versionamento.

**Artefatos de saída.** Tudo do nativo, mais: framework escolhido, política de plugins nativos, estratégia de code push se houver.

### 11.4 Extensão de Browser (Chrome MV3, Firefox, Safari, Edge)

**Descrição.** Extensão instalada em browser, distribuída via Chrome Web Store, Firefox Add-ons, Safari Extensions Gallery, Edge Add-ons. Roda como combinação de service worker, content scripts e popup/options pages.

**Eixos de decisão internos.** Manifest version (V2 está sendo descontinuada; V3 é o padrão atual mas tem limitações de service worker); cross-browser ou Chrome-only (cross-browser exige WebExtension polyfill e teste em múltiplos browsers); estratégia de comunicação entre contexts (background, content scripts, popup, options); estratégia de storage (chrome.storage.local, chrome.storage.sync, IndexedDB); estratégia de injeção (CSS injection, DOM manipulation via content script, iframe injection); estratégia de UI (popup, sidebar, full page, content script overlay).

**Restrições e idiossincrasias.** Manifest review (especialmente Chrome MV3 que mudou regras de service worker — sem persistent background, alarms para tarefas periódicas); permissões declaradas no manifest com solicitação em instalação ou em runtime; CSP rígida (sem eval, sem inline scripts; mais restritiva que web normal); atualização automática controlada pela loja (cliente não precisa atualizar manualmente); compatibilidade cross-browser nunca é perfeita (APIs divergem em detalhes); content scripts isolados de página hospedeira; storage local é restrito em tamanho; service worker pode ser terminado e reiniciado a qualquer momento.

**Interação com transversais.** Autenticação tipicamente OAuth com PKCE armazenando token em chrome.storage; versionamento permissivo (loja atualiza automaticamente, mas pode haver gap); fragmentação mínima (loja força atualização); reuso de código pode ser alto com web se houver pacote compartilhado; offline trivial (extension funciona local com cache); telemetria precisa cuidar de PII em content scripts; release com tempo de review da loja (pode demorar dias).

**Artefatos de saída.** Manifest version e permissões declaradas; mapa de contexts (background, content scripts, popup); estratégia de comunicação inter-context; lista de browsers suportados; política de CSP.

### 11.5 Desktop Apps (Electron, Tauri, Nativo, PWA Instalável)

**Descrição.** Aplicação desktop distribuída para Windows, macOS, Linux. Pode ser distribuída via lojas (Mac App Store, Microsoft Store) ou via download direto com auto-update próprio.

**Eixos de decisão internos.** Tecnologia base (Electron: web em Chromium embutido, mais pesado, ecossistema maduro; Tauri: web em webview do sistema operacional, mais leve, Rust no backend, mais recente; nativo: Swift/SwiftUI para macOS, .NET MAUI/WPF/WinUI para Windows, Qt/GTK para Linux; PWA instalável: web normal com manifest e service worker, instalável); estratégia de auto-update (Squirrel para Electron, Sparkle para macOS, Tauri updater, próprio); modelo de assinatura de código (Apple notarization, Windows code signing certificate); modelo de distribuição (download direto, MSI, DMG, AppImage, Snap, Flatpak, lojas oficiais); integração com SO (tray icon, atalhos globais, protocolos custom, file association).

**Restrições e idiossincrasias.** Distribuição própria exige hospedar binários assinados; Apple notarização é obrigatória para macOS desde 2020 (exige conta de developer paga); Windows code signing reduz alertas de SmartScreen; Mac App Store e Microsoft Store têm review e regras próprias; auto-update precisa lidar com permissões de escrita no diretório de instalação; Electron consome RAM significativa (~150-300MB base); Tauri consome muito menos mas depende de webview do sistema (Edge no Windows, WebKit no macOS) com inconsistências; nativo dá experiência mais polida mas exige time multi-plataforma.

**Interação com transversais.** Autenticação via OAuth com PKCE em browser do sistema (preferido) ou janela embutida; versionamento depende de auto-update (mais permissivo) ou de loja (mais lento); fragmentação possível (usuário pode atrasar atualização); reuso de código alto se Electron/Tauri compartilham com web; offline geralmente possível (apps desktop tendem a ter armazenamento local); telemetria via Sentry desktop ou equivalente; release com etapas de assinatura/notarização que podem demorar.

**Artefatos de saída.** Tecnologia base escolhida; OSs suportados; estratégia de distribuição; estratégia de auto-update; política de assinatura/notarização; integrações com SO necessárias.

### 11.6 Plugin de WordPress

**Descrição.** Plugin distribuído via WordPress.org official directory ou via canais próprios, instalado em sites WordPress de terceiros. Roda no contexto PHP do WordPress, com possibilidade de UI no admin via JavaScript.

**Eixos de decisão internos.** Arquitetura interna (PHP puro com hooks tradicionais — actions e filters; React no admin via Gutenberg blocks; híbrido — PHP backend com React no admin); estratégia de build (npm scripts, @wordpress/scripts, webpack); estratégia de comunicação com backend próprio se houver (REST API do plugin chama backend SaaS externo); modelo de licenciamento (gratuito, freemium com chave de licença, premium pago); estratégia de distribuição (WordPress.org com review oficial, distribuição própria com licenciamento, marketplaces como CodeCanyon); compatibilidade com versões PHP (PHP 7.4? 8.0+? 8.2+?); compatibilidade com versões WordPress (WP 5.x? 6.x?); compatibilidade com outros plugins populares (WooCommerce, Elementor, Yoast).

**Restrições e idiossincrasias.** Distribuição via WordPress.org oficial tem review (pode levar semanas, regras estritas, GPL obrigatório, sem SaaS externo sem opt-in claro); distribuição própria evita review mas exige sistema de licenciamento e atualização próprio; site WordPress hospedado em ambiente do cliente que você não controla (versão PHP, outros plugins ativos, permissões de filesystem); admin pode não atualizar plugin nunca; namespace global de PHP causa conflitos se mal estruturado; hooks (actions e filters) são API frágil; cron do WordPress não é confiável (depende de visitas); ambiente pode estar em PHP antigo.

**Interação com transversais.** Autenticação tipicamente API key gerada no plugin e validada pelo backend SaaS; versionamento extremamente permissivo (admin pode estar em versão antiga há anos); fragmentação severa (matriz PHP × WP × outros plugins); reuso de código limitado (código PHP-específico difícil de reusar); offline é o estado normal (plugin roda local no servidor do cliente); telemetria opt-in apenas (privacidade do site cliente); release com janela de review de WordPress.org se distribuído lá.

**Artefatos de saída.** Estratégia de distribuição; matriz de versões PHP × WP suportadas; modelo de licenciamento; estratégia de comunicação com backend SaaS se houver; política de hooks expostos para outros plugins.

### 11.7 Webhook Receivers (saída do produto para terceiros)

**Descrição.** Endpoints HTTP que **terceiros** (sistemas integradores, automações, outros SaaS) registram para receber notificações do produto quando eventos de domínio acontecem. Diferente de webhook **consumido** (produto recebe de terceiros) — aqui o produto é **produtor** e terceiros são **consumidores**.

**Eixos de decisão internos.** Estratégia de assinatura (HMAC com chave secreta por receiver; mTLS; JWT signed); política de retry (exponential backoff, número máximo de tentativas, dead letter); modelo de garantia de entrega (at-least-once com idempotency key fornecido; exactly-once é caro); modelo de payload (full payload, delta, ou apenas referência com URL para fetch); modelo de gerenciamento (UI para cliente registrar URLs; CLI; só via API); modelo de events expostos (todos vs subset selecionável); estratégia de pause/resume; estratégia de visualização de payloads para debug.

**Restrições e idiossincrasias.** O produto é responsável por garantir entrega mas não pode controlar disponibilidade do receiver (terceiro pode estar fora do ar); ordem não garantida em geral (e sistema receptor precisa lidar com isso); tempo de retry pode somar horas; payload é contrato público (mudar é breaking change); receiver pode ser malicioso ou apenas mal escrito (validação e rate limiting do lado do produto); URLs públicos podem ser abusadas se não houver assinatura.

**Interação com transversais.** Autenticação via assinatura HMAC ou similar (não OAuth); versionamento via campo de versão no payload e/ou múltiplos endpoints; fragmentação aceita por longo período (terceiros raramente atualizam); reuso de código irrelevante (são endpoints, não app); offline irrelevante; telemetria robusta para debug de cliente (entrega, status code do receiver, tempo de resposta); release coordenado quando muda payload (deprecation policy explícita, janela longa).

**Artefatos de saída.** Lista de eventos expostos como webhooks; schema de payload por evento; política de retry; estratégia de assinatura; UI/API de gerenciamento de webhooks; política de deprecation de payloads.

### Template — Como adicionar uma nova superfície ao catálogo

Quando aparecer uma superfície nova não prevista neste catálogo (CLI, SDK, smart TV, watchOS, Slack app, Salesforce AppExchange, Figma plugin, VS Code extension, Shopify app, etc.), use o template abaixo. Ele garante que a nova superfície seja modelada com a mesma profundidade das listadas.

```
### 11.X [Nome da Superfície]

**Descrição.** [O que é, onde roda, como é distribuída, qual o modelo de relacionamento com o backend.]

**Eixos de decisão internos.** [Quais escolhas internas existem dentro dessa superfície. Tipicamente:
- Tecnologia base (qual framework/runtime)
- Modelo de empacotamento e distribuição (loja, marketplace, repositório, próprio)
- Modelo de UI (se aplicável)
- Modelo de armazenamento local (se aplicável)
- Modelo de comunicação com backend
- Modelo de autenticação interna (token, API key, OAuth, etc.)
- Modelo de atualização (review de loja, auto-update, manual)
- Suporte a versões (qual a matriz mínima)
- Modelo de monetização (se aplicável)
- Restrições do host (se for plugin/extensão de plataforma de terceiros)
]

**Restrições e idiossincrasias.** [O que essa superfície impõe que outras não impõem. Tipicamente:
- Distribuição (review, marketplaces, regras)
- Sandboxing e permissões
- Atualização (controle do cliente vs do produto)
- Fragmentação de versões em produção
- Acesso a recursos do host (filesystem, rede, hardware)
- Limites de runtime (memória, CPU, tempo de execução)
- Política de privacidade do host
- Comissões e pagamentos
- SLA e disponibilidade
]

**Interação com decisões transversais.** [Para cada um dos sete eixos transversais (autenticação unificada, versionamento de API, fragmentação aceita, reuso de código, offline e sync, telemetria, release coordenado), descrever como essa superfície se posiciona.]

**Artefatos de saída na modelagem.** [O que a modelagem dessa superfície na Lente 31 produz como output. Tipicamente:
- Tecnologia base escolhida
- Matriz de compatibilidade (OSs, versões, hosts)
- Estratégia de distribuição
- Estratégia de atualização
- Política de assinatura/identidade
- Mapa de integração com backend
- Política de telemetria
- Política de versionamento e deprecation
]
```

### Decisão no Architecture Gate

Esta camada inteira é decidida no Architecture Decision Gate, com input direto do briefing (que lista as superfícies pretendidas) e da Onda 0 (Posicionamento informa estratégia de superfícies). O Gate decide:

(a) **Mapa de superfícies** do produto — quais existem, quais são primárias, quais são complementares, quais são opcionais para o lançamento inicial.

(b) **Política transversal** dos sete eixos (autenticação unificada, versionamento de API, fragmentação aceita, reuso de código, offline e sync, telemetria, release coordenado).

(c) **Decisões internas estruturais por superfície** (mobile nativo vs híbrido vs PWA; extensão cross-browser vs Chrome-only; desktop Electron vs Tauri vs nativo vs PWA instalável; plugin WordPress PHP vs Gutenberg vs híbrido; webhook receivers no mesmo backend ou serviço dedicado).

A escolha de tecnologias concretas (qual framework de mobile híbrido, qual runtime de desktop, etc.) fica para o Stack Decision Gate. O Architecture Gate decide a **categoria estrutural**; o Stack Gate decide o **produto específico**.

---
