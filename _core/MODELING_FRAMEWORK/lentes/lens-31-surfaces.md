---
parent: _core/MODELING_FRAMEWORK.md
split_axis: lentes
discriminator: lens-31-surfaces
reading_contract: fragment_of_cohesive_set
cohesive_set_id: cs-modeling-framework
must_read_together_with:
  - _core/MODELING_FRAMEWORK/preambulo/fluxo-de-dados-e-particao.md
  - _core/MODELING_FRAMEWORK/lentes/lens-01-domain.md
  - _core/MODELING_FRAMEWORK/lentes/lens-02-requirements.md
  - _core/MODELING_FRAMEWORK/lentes/lens-03-data.md
  - _core/MODELING_FRAMEWORK/lentes/lens-04-behavior.md
  - _core/MODELING_FRAMEWORK/lentes/lens-05-experience.md
  - _core/MODELING_FRAMEWORK/lentes/lens-06-ui-macro.md
  - _core/MODELING_FRAMEWORK/lentes/lens-07-components.md
  - _core/MODELING_FRAMEWORK/lentes/lens-08-tests.md
  - _core/MODELING_FRAMEWORK/lentes/lens-09-variability.md
  - _core/MODELING_FRAMEWORK/lentes/lens-10-structural.md
  - _core/MODELING_FRAMEWORK/lentes/lens-11-events.md
  - _core/MODELING_FRAMEWORK/lentes/lens-12-integrations.md
  - _core/MODELING_FRAMEWORK/lentes/lens-13-orchestration.md
  - _core/MODELING_FRAMEWORK/lentes/lens-14-coupling.md
  - _core/MODELING_FRAMEWORK/lentes/lens-15-opportunities.md
  - _core/MODELING_FRAMEWORK/lentes/lens-16-risks.md
  - _core/MODELING_FRAMEWORK/lentes/lens-17-observability.md
  - _core/MODELING_FRAMEWORK/lentes/lens-18-evolution.md
  - _core/MODELING_FRAMEWORK/lentes/lens-19-cost.md
  - _core/MODELING_FRAMEWORK/lentes/lens-20-governance.md
  - _core/MODELING_FRAMEWORK/lentes/lens-21-harness.md
  - _core/MODELING_FRAMEWORK/lentes/lens-22-systems.md
  - _core/MODELING_FRAMEWORK/lentes/lens-23-platform.md
  - _core/MODELING_FRAMEWORK/lentes/lens-24-positioning.md
  - _core/MODELING_FRAMEWORK/lentes/lens-25-release.md
  - _core/MODELING_FRAMEWORK/lentes/lens-26-analytics.md
  - _core/MODELING_FRAMEWORK/lentes/lens-27-teams.md
  - _core/MODELING_FRAMEWORK/lentes/lens-28-privacy.md
  - _core/MODELING_FRAMEWORK/lentes/lens-29-content.md
  - _core/MODELING_FRAMEWORK/lentes/lens-30-support.md
  - _core/MODELING_FRAMEWORK/lentes/lens-31-surfaces.md
  - _core/MODELING_FRAMEWORK/posfacio-camada-meta.md
  - _core/MODELING_FRAMEWORK/posfacio-gates.md
---

> ⚠️  **FRAGMENTO DE CONJUNTO COESO (P19)** — Este arquivo é uma parte do substrato fragmentado `_core/MODELING_FRAMEWORK.md` (eixo `lentes`, discriminador `lens-31-surfaces`). Ele NÃO é autossuficiente. Para entender o substrato corretamente, leia o conjunto coeso completo via `/brain-query cohesive MODELING_FRAMEWORK` ou abra o índice em `_core/MODELING_FRAMEWORK.md` e siga os `must_read_together_with[]` listados no frontmatter.
>
> **Conjunto coeso:** índice + preâmbulo + 31 lentes + 2 posfácios = 35 arquivos.

> ⚠️  **DEPRECATED em v1.13.0 — Superseded pelo MODELING_PORTAL.**
>
> Esta lente foi materializada em **dois artefatos canonicos** no Portal:
> - `_core/MODELING_PORTAL/core/lens-31-surfaces/taxonomy.md` (termos taxonomicos + filosofia + heuristicas + bibliografia + ferramentas + anti-padroes)
> - `_core/MODELING_PORTAL/core/lens-31-surfaces/axis-cross.md` (eixos + 7 arquetipos + regras invalidas R1-RN + heuristicas de calibracao)
>
> Eixos canonicos de decisao consolidados em `_core/DECISION_AXES_BY_LENS.md` (secao desta lente).
>
> Este arquivo e preservado para referencia historica e source-of-truth da narrativa original. Detalhes em `_core/MODELING_FRAMEWORK/DEPRECATED.md`. Sunset planejado para v2.0.0.


---

## 31) Modelagem de Superfícies de Cliente, Distribuição e Ciclo de Vida
### Posicionamento na pipeline e justificativa estrutural

Esta lente resulta de duas constatações: a primeira é que mobile, extensão de browser, desktop e plugins de plataformas hospedeiras (WordPress, etc.) eram tratados implicitamente dentro de UI Macro (item 6) ou Componentes (item 7), o que era insuficiente quando essas superfícies têm idiossincrasias arquiteturais próprias (distribuição via review humano, sandboxing, ciclos de release fora do controle do produto, modelos de monetização específicos); a segunda é que webhook receivers — endpoints que terceiros registram para receber notificações do produto — são uma superfície de **saída** do produto e não apenas integração interna. Tratar todas elas como cidadãos de primeira classe exige uma lente própria, com o mesmo nível de profundidade das demais 30.

A Lente 31 é posicionada na **Onda 5** da pipeline, **entre Experiência (item 5) e UI Macro (item 6)**. A justificativa: Experiência define personas operacionais e jornadas (insumo); a Lente 31 define o **mapa de superfícies** que essas jornadas atravessam (estrutura); UI Macro projeta a experiência em arquitetura visual e navegacional **por superfície**; Componentes materializa a árvore de composição considerando que componentes podem coexistir em **múltiplos runtimes**.

Esta lente trabalha em sinergia direta com a **camada 11 do documento de Escolhas Arquiteturais Estratégicas** (também nova, e do mesmo nome), que é decidida no Architecture Decision Gate. O Gate decide quais superfícies o produto terá, qual a relação entre elas, e qual a postura nas decisões transversais; a Lente 31 modela **como** cada superfície funciona, **quais** decisões transversais existem, e **quais** artefatos a modelagem produz como output.

### Estrutura da modelagem

A modelagem da Lente 31 produz três artefatos principais:

O primeiro é o **mapa de superfícies do produto**, listando cada superfície (web, mobile nativo, mobile híbrido, extensão de browser, desktop em variantes, plugin WordPress, webhook receivers, mais quaisquer outras adicionadas via template), com sua descrição, papel no produto (primária, complementar, opcional), público-alvo dentro daquela superfície, e relação com as outras superfícies.

O segundo é o **conjunto de decisões transversais** que afetam todas as superfícies simultaneamente: estratégia de autenticação unificada, política de versionamento de API multi-superfície, estratégia de fragmentação de versão aceita, estratégia de reuso de código entre superfícies, estratégia de offline e sync, estratégia de telemetria por superfície, estratégia de release coordenado.

O terceiro é a **modelagem detalhada por superfície**, cada uma com seus eixos de decisão internos, restrições e idiossincrasias, interação com as decisões transversais, e artefatos de saída próprios.

### Decisões transversais

As decisões transversais são tomadas no Architecture Decision Gate e modeladas em detalhe nesta lente. Elas têm autoridade sobre as decisões internas de cada superfície.

**Autenticação unificada.** Como um usuário autenticado em uma superfície é reconhecido nas outras? As posições estruturais possíveis são: SSO via OAuth/OIDC com refresh token strategy específica por superfície (PKCE para mobile/extensão/desktop, sessão para web, API key+escopo para plugin/SDK); identidade federada via provedor único; tokens de longa duração com revogação centralizada; tokens de curta duração com refresh frequente. A modelagem produz um documento de "Identity Architecture" especificando provedor, tipo de token por superfície, refresh strategy, revogação centralizada, e fluxos de login/logout/silent refresh por superfície.

**Versionamento de API multi-superfície.** Como o backend versiona APIs sabendo que clientes (especialmente mobile e plugin) podem ficar muito tempo em versões antigas? Posições estruturais: versionamento por path (/v1/, /v2/), por header, por content negotiation; deprecation policy com janela mínima garantida diferente por superfície (mais longa para mobile/plugin, mais curta para web); campos opcionais com retrocompatibilidade indefinida; breaking changes coordenadas com release de superfícies. A modelagem produz a política formal de versionamento e deprecation, incluindo janela mínima por tipo de consumidor.

**Estratégia de fragmentação de versão aceita.** Quanto tempo o backend tolera múltiplas versões simultâneas em produção? Posições estruturais: força atualização (kill switch para versões antigas); janela limitada (ex: suporte por 12 meses); janela indefinida (compatibilidade eterna). A modelagem produz uma matriz "superfície × versão tolerada simultaneamente em produção × tempo máximo".

**Estratégia de reuso de código entre superfícies.** Quanto da lógica vive em pacote compartilhado? Posições estruturais: tudo replicado (cada superfície implementa do zero); pacote compartilhado de tipos/contratos apenas (TypeScript types, Protobuf); pacote compartilhado de tipos + lógica de validação (Zod, Pydantic shared); pacote compartilhado de domínio inteiro (Rust core via WASM, KMP, MAUI shared); estratégia híbrida com camadas claras. A modelagem produz a lista de pacotes compartilhados planejados com fronteiras claras do que é compartilhado.

**Estratégia de offline e sync.** Quais superfícies precisam funcionar offline e como sincronizar quando voltam online? Posições estruturais: sem offline (online sempre); offline com queue de ações (replay quando online); offline com cache de leitura; offline-first com CRDTs; offline-first com last-write-wins; offline-first com server-authoritative. A modelagem produz uma matriz "superfície × postura offline × tecnologia de sync".

**Estratégia de telemetria e observabilidade por superfície.** Como cada superfície reporta crashes, métricas e eventos de produto, mantendo coerência cross-superfície? Posições estruturais: stack unificada (mesmo SDK em todas); stacks especializadas por superfície com taxonomia compartilhada; mistura controlada (crash reporting nativo + analytics unificados). A modelagem produz a taxonomia de eventos compartilhada (ligação com item 26) e o modelo de correlação cross-superfície (ligação com item 17).

**Estratégia de release coordenado.** Quando uma feature exige mudança coordenada entre backend e múltiplas superfícies, como é orquestrada? Posições estruturais: backend sempre primeiro com retrocompatibilidade; feature flags coordenadas; release simultâneo; modo de duas fases (deploy com flag off, ativação posterior). A modelagem produz a política de release coordenado, com gates específicos por superfície (TestFlight, Chrome Web Store review, notarização Apple, WordPress.org review, etc.).

### Catálogo de superfícies — modelagem detalhada

Esta lente cobre seis superfícies em profundidade (web, mobile nativo, mobile híbrido, extensão de browser, desktop em variantes, plugin WordPress, webhook receivers), mais um template para superfícies futuras.

Web é tratada parcialmente em UI Macro (item 6) com seus modelos de renderização (SPA, SSR, SSG, ISR, RSC); a Lente 31 acrescenta tratamento das idiossincrasias específicas como superfície (atualização instantânea, ausência de review de loja, SEO importa, primeira pintura crítica, Web Push limitado, sem acesso direto a sistema de arquivos sem permissão).

**Mobile Nativo (iOS, Android).** Modelado em profundidade. Eixos de decisão internos: suporte a versões mínimas de OS, arquitetura interna (MVVM, MVI, TCA, etc.), modelo de navegação, persistência local, networking, injeção de dependência, modularização. Restrições e idiossincrasias: review humano de App Store/Play Store, ciclo de release atrelado a aprovação, permissões granulares em runtime, deep linking universal, push nativo (APNs/FCM), IAP com comissão de 15-30%, sem sideload em iOS, biometria, restrições ATT no iOS. Interação com transversais: OAuth com PKCE, tokens em Keychain/EncryptedSharedPreferences; versionamento estrito; fragmentação severa (12-24 meses); reuso entre iOS e Android limitado se nativo; offline-first quase obrigatório; Crashlytics/Sentry mobile; release com janela de aprovação. Artefatos de saída: versão mínima de OS, matriz de devices testados, política de IAP, estratégia de push, mapa de deep links, política de permissões.

**Mobile Híbrido (React Native, Flutter, Capacitor, Ionic, KMP, MAUI).** Eixos de decisão internos: framework escolhido, plugins nativos quando o framework não cobre, code push para atualização sem review (CodePush, EAS Update), performance em listas grandes, animação. Restrições adicionais: trade-off de ficar refém do ritmo de atualização do framework; ponte JS-nativo com overhead em RN; Flutter renderiza próprio com diferenças sutis; code push com restrições de conformidade. Interação com transversais: tudo do nativo, com reuso entre iOS e Android alto (60-95%) e potencialmente com web (RN Web); CodePush altera estratégia de versionamento. Artefatos de saída: tudo do nativo + framework escolhido + política de plugins nativos + estratégia de code push.

**Extensão de Browser (Chrome MV3, Firefox, Safari, Edge).** Eixos de decisão internos: manifest version (V3 padrão), cross-browser ou Chrome-only, comunicação entre contexts (background, content scripts, popup, options), storage (chrome.storage.local/sync, IndexedDB), estratégia de injeção (CSS, DOM via content script, iframe), modelo de UI (popup, sidebar, full page, content script overlay). Restrições e idiossincrasias: manifest review do Chrome MV3 com regras específicas de service worker (sem persistent background, alarms para tarefas periódicas), permissões declaradas com solicitação em instalação ou runtime, CSP rígida (sem eval, sem inline scripts), atualização automática controlada pela loja, compatibilidade cross-browser nunca perfeita, content scripts isolados de página hospedeira, storage local restrito, service worker terminável. Interação com transversais: OAuth com PKCE, token em chrome.storage; versionamento permissivo; fragmentação mínima (loja força atualização); reuso alto com web se houver pacote compartilhado; offline trivial; telemetria com cuidado de PII em content scripts; release com tempo de review da loja. Artefatos de saída: manifest version, permissões declaradas, mapa de contexts, estratégia de comunicação inter-context, lista de browsers suportados, política de CSP.

**Desktop Apps (Electron, Tauri, Nativo, PWA Instalável).** Eixos de decisão internos: tecnologia base (Electron — web em Chromium embutido, ~150-300MB; Tauri — web em webview do SO, mais leve, Rust no backend; nativo — Swift/SwiftUI, .NET MAUI/WPF/WinUI, Qt/GTK; PWA instalável); estratégia de auto-update (Squirrel, Sparkle, Tauri updater, próprio); modelo de assinatura de código (Apple notarization obrigatória desde 2020, Windows code signing); modelo de distribuição (download direto, MSI, DMG, AppImage, Snap, Flatpak, lojas oficiais); integração com SO (tray icon, atalhos globais, protocolos custom, file association). Restrições e idiossincrasias: distribuição própria exige hospedar binários assinados; notarização Apple paga; Windows code signing reduz alertas SmartScreen; Mac App Store e Microsoft Store têm regras próprias; auto-update precisa lidar com permissões de escrita; Electron consome RAM significativa; Tauri depende de webview do SO com inconsistências; nativo polido mas exige time multi-plataforma. Interação com transversais: OAuth com PKCE em browser do sistema (preferido); versionamento depende de auto-update; fragmentação possível; reuso alto se Electron/Tauri com web; offline geralmente possível; Sentry desktop; release com etapas de assinatura/notarização. Artefatos de saída: tecnologia base, OSs suportados, estratégia de distribuição, estratégia de auto-update, política de assinatura/notarização, integrações com SO necessárias.

**Plugin de WordPress.** Eixos de decisão internos: arquitetura interna (PHP puro com hooks tradicionais — actions e filters; React no admin via Gutenberg blocks; híbrido); estratégia de build (npm scripts, @wordpress/scripts, webpack); estratégia de comunicação com backend próprio se houver (REST API do plugin chama backend SaaS externo); modelo de licenciamento (gratuito, freemium com chave, premium pago); estratégia de distribuição (WordPress.org com review oficial, distribuição própria com licenciamento, marketplaces como CodeCanyon); compatibilidade com versões PHP (7.4? 8.0+? 8.2+?); compatibilidade com versões WordPress (5.x? 6.x?); compatibilidade com outros plugins (WooCommerce, Elementor, Yoast). Restrições e idiossincrasias: WordPress.org review demora semanas com regras estritas, GPL obrigatório, sem SaaS externo sem opt-in claro; distribuição própria evita review mas exige licenciamento e atualização próprios; site WordPress hospedado em ambiente do cliente que você não controla; admin pode não atualizar nunca; namespace global de PHP causa conflitos; hooks são API frágil; cron do WordPress não é confiável; ambiente pode estar em PHP antigo. Interação com transversais: API key gerada no plugin e validada pelo backend SaaS; versionamento extremamente permissivo; fragmentação severa (matriz PHP × WP × outros plugins); reuso limitado (PHP-específico); offline é o estado normal (plugin roda local); telemetria opt-in apenas; release com janela de review WordPress.org se aplicável. Artefatos de saída: estratégia de distribuição, matriz de versões PHP × WP suportadas, modelo de licenciamento, estratégia de comunicação com backend SaaS, política de hooks expostos para outros plugins.

**Webhook Receivers (saída do produto para terceiros).** Eixos de decisão internos: estratégia de assinatura (HMAC com chave secreta por receiver; mTLS; JWT signed); política de retry (exponential backoff, número máximo de tentativas, dead letter); modelo de garantia de entrega (at-least-once com idempotency key fornecido; exactly-once é caro); modelo de payload (full payload, delta, ou apenas referência com URL para fetch); modelo de gerenciamento (UI para cliente registrar URLs; CLI; só via API); modelo de events expostos (todos vs subset selecionável); estratégia de pause/resume; estratégia de visualização de payloads para debug. Restrições e idiossincrasias: produto é responsável pela entrega mas não controla disponibilidade do receiver; ordem não garantida; tempo de retry pode somar horas; payload é contrato público (mudar é breaking change); receiver pode ser malicioso ou mal escrito; URLs públicos podem ser abusados sem assinatura. Interação com transversais: assinatura HMAC ou similar (não OAuth); versionamento via campo de versão no payload e/ou múltiplos endpoints; fragmentação aceita por longo período; reuso irrelevante (são endpoints, não app); offline irrelevante; telemetria robusta para debug de cliente (entrega, status code, tempo de resposta); release coordenado com deprecation policy explícita e janela longa. Artefatos de saída: lista de eventos expostos como webhooks, schema de payload por evento, política de retry, estratégia de assinatura, UI/API de gerenciamento, política de deprecation de payloads.

### Template — Como adicionar uma superfície nova

Quando aparecer uma superfície não prevista neste catálogo (CLI, SDK como produto, smart TV, watchOS, Slack app, Salesforce AppExchange, Figma plugin, VS Code extension, Shopify app, etc.), use o template abaixo na sua modelagem. Ele garante o mesmo nível de profundidade das superfícies já catalogadas.

```
### 31.X [Nome da Superfície]

**Descrição.** [O que é, onde roda, como é distribuída, qual o modelo de relacionamento com o backend.]

**Eixos de decisão internos.** Tecnologia base. Modelo de empacotamento e distribuição. Modelo de UI (se aplicável). Modelo de armazenamento local (se aplicável). Modelo de comunicação com backend. Modelo de autenticação interna. Modelo de atualização. Suporte a versões (matriz mínima). Modelo de monetização (se aplicável). Restrições do host (se for plugin/extensão de plataforma de terceiros).

**Restrições e idiossincrasias.** Distribuição (review, marketplaces, regras). Sandboxing e permissões. Atualização (controle do cliente vs do produto). Fragmentação de versões em produção. Acesso a recursos do host (filesystem, rede, hardware). Limites de runtime (memória, CPU, tempo de execução). Política de privacidade do host. Comissões e pagamentos. SLA e disponibilidade.

**Interação com decisões transversais.** Para cada um dos sete eixos transversais (autenticação unificada, versionamento de API, fragmentação aceita, reuso de código, offline e sync, telemetria, release coordenado), descrever como essa superfície se posiciona.

**Artefatos de saída na modelagem.** Tecnologia base escolhida. Matriz de compatibilidade (OSs, versões, hosts). Estratégia de distribuição. Estratégia de atualização. Política de assinatura/identidade. Mapa de integração com backend. Política de telemetria. Política de versionamento e deprecation.
```

### Eixos de Decisão da Lente 31 (síntese)

Os eixos de decisão desta lente, em síntese, são:

**Mapa de superfícies do produto.** Quais existem (web, mobile nativo, mobile híbrido, extensão de browser, desktop em variantes, plugin WordPress, webhook receivers, outras via template). Quais são primárias, complementares, opcionais. Sequenciamento de lançamento (todas juntas, web primeiro, etc.).

**Política transversal.** Os sete eixos: autenticação unificada, versionamento de API multi-superfície, fragmentação aceita, reuso de código, offline e sync, telemetria, release coordenado.

**Decisões internas estruturais por superfície.** Mobile nativo vs híbrido vs PWA. Extensão cross-browser vs Chrome-only. Desktop Electron vs Tauri vs nativo vs PWA instalável. Plugin WordPress PHP puro vs Gutenberg vs híbrido. Webhook receivers no mesmo backend ou serviço dedicado.

**Estratégia de extensão futura.** Como o catálogo de superfícies cresce ao longo da vida do produto. Quem decide adicionar superfície nova. Critérios para considerar superfície nova viável. Template de modelagem de superfície nova como ferramenta interna.

### Alimentação e cruzamentos com outras lentes

A Lente 31 alimenta diretamente:

- **UI Macro (item 6)**, fornecendo o mapa de superfícies que será projetado em arquitetura visual e navegacional por superfície.
- **Componentes (item 7)**, decidindo o que é compartilhado entre runtimes e o que é específico.
- **Integrações (item 12)**, definindo contratos entre backend e cada superfície e contratos públicos de webhook receivers.
- **Release Engineering (item 25)**, que herda a política de release coordenado e os pipelines distintos por superfície.
- **Observabilidade (item 17)**, que herda a taxonomia de telemetria cross-superfície e o modelo de correlation IDs.
- **Custo (item 19)**, que herda a economia diferenciada por superfície (comissões de loja, modelos de licença, custo de garantia de entrega).
- **Suporte (item 30)**, que herda canais de bug report por superfície e contexto específico por superfície.

A Lente 31 é alimentada por:

- **Posicionamento (item 24)**, que informa estratégia de superfícies (produto-led growth pode justificar extensão como vetor de aquisição; SMB pode dispensar mobile; enterprise pode exigir desktop offline).
- **Experiência (item 5)**, que define personas operacionais e jornadas que atravessam superfícies.
- **Requisitos (item 2)**, que pode tornar certas superfícies obrigatórias (ex: requisito de uso offline em campo torna mobile com offline-first compulsório).
- **Riscos (item 16)**, com threat models específicos por superfície.
- **Privacy Engineering (item 28)**, com restrições específicas por superfície (extensão tem CSP rígida, plugin WordPress respeita privacidade do site cliente).

---
