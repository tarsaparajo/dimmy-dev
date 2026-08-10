---
type: canonical_protocol
substrate_status: monolith
protocol_id: EMPIRICAL_PROTOCOL
introduced_in: "1.13.0"
renamed_in: "1.15.0"
last_updated_at: "2026-05-29"
extends: _core/CORE_FOLDER_PROTOCOL.md
consumers:
  - skills/empirical/SKILL.md
  - skills/canonize/SKILL.md
  - skills/empirical/SKILL.md (alias preservado)
  - skills/canonize/SKILL.md (alias preservado)
  - agents/transversal/empirical-bootstrap.md
  - agents/briefing/briefing-ingest.md (modo --from-core e alias /canonize)
  - hooks/brain_reverse_link_hook.py (sem mudanca operacional)
---

# Protocolo Canonico de Empirical (Empirico)

> **Versao:** 1.2.0 — protocolo canonico introduzido em v1.13.0 do plugin como `EMPIRICO_PROTOCOL`. Renomeado para `EMPIRICAL_PROTOCOL` em v1.15.0 para conformar com a Convencao de Idioma do Plugin (Nivel 1 — identificadores em ingles). Aliases em portugues `/empirico` e `/canonizar` preservados em v1.15.0 como stubs **removidos definitivamente em v1.18.0** — comandos canonicos sao `/empirical` e `/canonize` apenas. Estende `_core/CORE_FOLDER_PROTOCOL.md` (v1.8.0+) com camada de facilitacao cognitiva.

## Proposito

O `CORE_FOLDER_PROTOCOL.md` (v1.8.0+) ja governa o lifecycle de artefatos `core/{tema}/` (criacao, iteracao, apontamento, drift). Mas o protocolo era **operacionalmente livre** — operador conversava com chat sem vocabulario canonico, criava arquivos sem estrutura sugerida, esquecia de canonizar.

Este protocolo **NAO substitui** o `CORE_FOLDER_PROTOCOL.md`. Adiciona:

1. **Vocabulario canonico** que o chat reconhece (`/empirical`, `/canonize` — aliases preservados: `/empirical`, `/canonize`)
2. **13 arquetipos canonicos** de prova empirica com estrutura sugerida
3. **Renomeacao on-canonization** (rename pasta automatico quando engine vira canonical no briefing)
4. **Estado pre-canonical** com aviso de tempo (configuravel)
5. **Reducao de carga cognitiva** (operador descreve narrativamente o que quer, protocolo organiza)

## Comandos canonicos

### `/empirical {descricao narrativa}` (alias preservado: `/empirical`)

Iniciar sessao de prova empirica. Chat reconhece arquetipo via heuristica, propoe estrutura, cria pasta + arquivos com headers canonicos.

**Sintaxe:**

```bash
/empirical {descricao livre em portugues}
```

**Exemplos:**

```bash
/empirical vou testar raspagem de email do linkedin com playwright
/empirical precisamos validar essa integracao MCP do google calendar
/empirical vou testar processamento de PDF com OCR
/empirical quero validar fluxo de pagamento Stripe + webhook
/empirical vou validar prompt template + RAG no Claude
/empirical testar deploy Terraform da nova VPC peering
```

**Comportamento:**

1. Agente `empirical-bootstrap` interpreta a descricao narrativa
2. **Detecta arquetipo** (A-M) via gatilhos canonicos (ver Catalogo abaixo)
3. **Detecta candidato a engine** lendo briefing — se nome canonical ja existe no briefing, usa esse nome para o `{tema}`; se nao, propoe nome generico tematico
4. **Apresenta proposta de estrutura** ao operador antes de criar (human-gate baixo — uma confirmacao):

   ```markdown
   Detectei arquetipo: **A — Raspagem/Scraping de dados**
   Sub-topico detectado: **linkedin**
   Engine canonica no briefing: **Partner Discovery Engine** ← usar como nome do tema?

   Vou criar:
   - core/partner-discovery/07-linkedin/pipeline.md      (mockup vazio)
   - core/partner-discovery/07-linkedin/_decisions-log.md (vazio, pronto para D1+)
   - core/partner-discovery/shared/serp-navigator.md      (se ainda nao existir)

   Confirma? (y/n)
   ```
5. Se operador aprovar: cria arquivos via `Write`, hook PostToolUse injeta header canonico automaticamente (codigo ja existente em `brain_reverse_link_hook.py`)
6. **Estado inicial:** `pointed_from_briefing: false`. Operador pode iterar livremente — sem pressao de canonizar imediatamente
7. **Confirma operacao:** explicita ao operador que para canonizar depois, basta rodar `/canonize {tema}`

### `/canonize {tema}` ou `/canonize {tema}/{artefato.md}`

Canonizar artefato(s) `core/` no briefing. **Substitui semanticamente** o `/ingest --from-core` com nome mais intuitivo (preserva `/ingest --from-core` como alias funcional).

> **Track-aware desde v1.69.0 (Canonize 360).** O **artefato** `core/` permanece global; o **apontamento** e gravado no briefing da track ativa — trunk (`briefing/parts/<part>.md`) ou branch (`briefing/branches/{NNN}-{slug}/branch-briefing.md`), com bump da versao do proprio alvo. Anchors de branch carregam o prefixo `briefing/branches/{NNN}-{slug}/`, de onde o grafo deriva `track`/`branch_slug`. No merge, o apontamento e promovido ao trunk sob human-gate (`evolving-router` §8.1bis); no abandono, revertido. O **bootstrap** (`/empirical`, abaixo) permanece trunk-only — o que se tornou track-aware e a canonizacao de substratos, nao a criacao deles. Contrato normativo em `_core/ACTIVE_TRACK_RESOLUTION.md` §4.8.1.

**Sintaxe:**

```bash
/canonize {tema}                       # canoniza todo o tema (varre pasta)
/canonize {tema}/{artefato.md}         # canoniza apenas um artefato especifico
```

**Comportamento:**

1. Reusa 100% do fluxo do `briefing-ingest --from-core` ja existente
2. Apos canonizacao, marca `pointed_from_briefing: true` no header dos artefatos
3. Atualiza `pointed_from_anchors[]` com paths das secoes do briefing que apontam
4. Materializa edges `empirical_anchor` via `/brain-map rebuild` (forward + reverse)
5. **Renomeacao on-canonization** (se aplicavel — ver secao abaixo)

### `/empirical --status`

Comando read-only que mostra estado de todos artefatos `core/`.

**Output:**

```bash
=== Artefatos em core/ ===

core/partner-discovery/        ← canonizado em briefing v0.12.0 (drift: none)        ✅
core/discovery-engine/         ← canonizado em briefing v0.13.0
                                  (renomeado de partner-discovery em 2026-05-28)     ✅
core/auth-flows/               ← pre-canonical (15 arquivos, 23 dias sem canonizar)  ⚠️
core/pricing-experiments/      ← pre-canonical (2 arquivos, 3 dias)                  ✅
core/ml-experiments/           ← pre-canonical (5 arquivos, 45 dias sem canonizar,
                                  silence_canonization_alert: true)                   🔕

1 tema em estado pre-canonical ha > 14 dias com aviso ativo: auth-flows
Sugestao: rodar `/canonize auth-flows` quando estiver pronto.

(Para silenciar aviso de tempo, definir silence_canonization_alert: true
 no header de cada artefato OR usar canonization_alert_extended_until: {data})
```

## Decisao arquitetural — modo agentico sem templates fisicos

**Os 13 arquetipos (A-M) NAO possuem templates fisicos em `templates/`.** A estrutura sugerida por arquetipo vive declarativamente neste protocolo + em `schemas/core/empirical-archetype-schema.md`. O agente `empirical-bootstrap` cria os arquivos ad-hoc via `Write` aplicando a estrutura declarada.

**Justificativa:**

- **Consistencia com decisao do MODELING_PORTAL/platforms (v1.13.0+):** o plugin adotou abordagem agentica para refinamentos per-plataforma (deltas gerados on-demand no Brain dos projetos sem materializar 372 templates pre-feitos). Aplicar mesma logica aqui evita 13 templates pre-feitos quando o agente pode gerar conteudo sob demanda.
- **Flexibilidade contextual:** estrutura sugerida por arquetipo e moldavel ao contexto narrativo do operador (sub-topico detectado, engine canonical no briefing, integracoes com `_decisions-log.md` ja existente). Template estatico forcaria rigidez.
- **Densidade-alvo dos arquivos iniciais e baixa:** README + `_decisions-log.md` iniciam praticamente vazios (placeholders descritivos minimos). Nao justifica template fisico.
- **Schema declarativo + agente operacional** = pattern canonico do plugin. Mesma logica aplica-se a `decision-axes-gate` (schema declara estrutura, agente preenche).

**Implementacao:**

- **Schema declarativo:** `schemas/core/empirical-archetype-schema.md` (catalogo completo dos 13 arquetipos com gatilhos + estrutura sugerida + convencoes).
- **Agente operacional:** `agents/transversal/empirical-bootstrap.md` (interpreta pedido, detecta arquetipo via score-based trigger matching, propoe estrutura, cria arquivos via `Write` com conteudo descritivo minimo).
- **Templates dos arquivos individuais:** o conteudo inicial de `README.md`, `_decisions-log.md` e demais arquivos do arquetipo e descrito em prosa no proprio `empirical-bootstrap.md` (passo 8 — Criar arquivos via Write). Nao ha arquivo fisico em `templates/`.

**Extensibilidade futura:** se demanda real surgir (operador frequente pede ajustes complexos ao conteudo inicial de algum arquetipo), considerar materializar template fisico para esse arquetipo especifico em `templates/empirical/{arquetipo-code}/`. Nao e necessario fazer preventivamente — wait for the second occurrence (consistente com heuristica de abstracao do plugin).

---

## Catalogo de Arquetipos Canonicos (A-M)

### Arquetipo A — Raspagem/Scraping de dados

**Gatilhos canonicos no pedido narrativo:**
- "raspagem", "extrair de", "scraping", "data extraction"
- "extracao web", "vou pegar dados de"
- "captar leads de", "raspagem de X"

**Estrutura sugerida:**

```
core/{tema}/
├── README.md                       # proposito + lente alvo provavel
├── _decisions-log.md               # D1, D2, ... — decisoes canonicas acumuladas
├── _engine-adjustment-proposal.md  # placeholder para futura proposta de absorcao
├── shared/                         # artefatos compartilhados entre sub-topicos
│   ├── serp-navigator.md
│   └── parsers.md
├── 01-{plataforma}/                # sub-topico numerado por plataforma
│   ├── pipeline.md                 # mockup do pipeline de raspagem
│   └── samples/                    # JSONs reais de output
└── 02-{plataforma}/
    └── pipeline.md
```

**Convencoes recomendadas:**
- Numerar sub-topicos cronologicamente (`01-blog/`, `02-youtube/`, `03-instagram/`)
- Manter `shared/` para parsers genericos reutilizaveis
- `_decisions-log.md` no nivel do tema (nao no nivel do sub-topico)

**Exemplo real do plugin (referencia):** `core/partner-discovery/` num projeto materializado real

### Arquetipo B — Automacao Browser/Playwright

**Gatilhos canonicos:**
- "playwright", "browser automation", "navegador automatico"
- "MCP playwright", "puppeteer", "selenium"
- "automacao de UI", "robot de navegacao"

**Estrutura sugerida:**

```
core/{tema}/
├── README.md
├── _decisions-log.md
├── flows/
│   ├── flow-01-{nome}.md          # passo-a-passo do fluxo de automacao
│   └── flow-02-{nome}.md
├── selectors.md                    # mapa de selectors CSS/XPath
├── data-samples/                   # JSONs extraidos
└── screenshots/                    # evidencias visuais (opcional)
```

### Arquetipo C — Integracao API/MCP

**Gatilhos canonicos:**
- "MCP", "integracao API", "OAuth flow"
- "endpoint", "vou consumir API de"
- "vou testar webhook de", "integrar com API"

**Estrutura sugerida:**

```
core/{tema}/
├── README.md
├── _decisions-log.md
├── endpoints.md                    # catalogo de endpoints com payloads exemplo
├── auth-flow.md                    # fluxo OAuth/OIDC/JWT documentado
├── payloads/
│   ├── request-{operacao}.json     # request samples
│   └── response-{operacao}.json    # response samples
└── error-handling.md               # casos de erro mapeados
```

### Arquetipo D — Processamento de dados

**Gatilhos canonicos:**
- "processar dados", "PDF parsing", "OCR"
- "ETL", "transformacao de dados"
- "extracao de PDF", "parsing de", "conversao de formato"

**Estrutura sugerida:**

```
core/{tema}/
├── README.md
├── _decisions-log.md
├── pipeline.md                     # pipeline ETL/transformacao documentado
├── input-samples/                  # arquivos de entrada (PDF, CSV, XML, ...)
├── output-samples/                 # arquivos de saida (JSON, MD, ...)
└── parsers/                        # codigo dos parsers (mockup nao executavel)
```

### Arquetipo E — Validacao de fluxo UX

**Gatilhos canonicos:**
- "validar fluxo", "comprovar UX"
- "e2e test", "happy path"
- "fluxo de usuario", "jornada do usuario"

**Estrutura sugerida:**

```
core/{tema}/
├── README.md
├── _decisions-log.md
├── scenarios.md                    # cenarios BDD-style (Given/When/Then)
├── screenshots/                    # evidencias visuais por passo
├── personas.md                     # personas usadas nos cenarios
└── findings.md                     # achados de UX consolidados
```

### Arquetipo F — AI/LLM (prompt engineering, RAG, eval)

**Gatilhos canonicos:**
- "testar prompt", "validar RAG"
- "eval de modelo", "fine-tuning"
- "embedding", "prompt engineering", "chain of thought"
- "agente IA", "tool calling", "function calling"

**Estrutura sugerida:**

```
core/{tema}/
├── README.md
├── _decisions-log.md
├── prompts/                        # versoes do system prompt + user prompts
│   ├── v1-system.md
│   └── v2-system.md
├── eval-datasets/                  # ground truth para avaliacao
│   └── golden-set.jsonl
├── outputs/                        # outputs reais dos modelos testados
│   ├── claude-opus-4.json
│   └── gpt-4o.json
├── benchmarks.md                   # comparacao multi-modelo
└── cost-analysis.md                # custo por modelo / token / request
```

### Arquetipo G — Infra/Cloud (deploy, IaC, network)

**Gatilhos canonicos:**
- "validar deploy", "testar Terraform"
- "configurar K8s", "VPC peering"
- "infra como codigo", "IaC", "CloudFormation", "Pulumi"
- "configurar rede", "DNS", "load balancer"

**Estrutura sugerida:**

```
core/{tema}/
├── README.md
├── _decisions-log.md
├── iac/                            # snippets IaC nao executaveis
│   ├── terraform-{recurso}.tf.md
│   └── pulumi-{recurso}.py.md
├── manifests/                      # K8s manifests, helm values, etc
├── deploy-logs/                    # logs/saidas reais de deploy
└── network-topology.md             # diagrama + decisoes de rede
```

### Arquetipo H — Pagamentos/Billing (Stripe, PIX, webhooks)

**Gatilhos canonicos:**
- "testar Stripe", "validar webhook pagamento"
- "fluxo de billing", "subscription", "checkout"
- "PIX", "boleto", "PayPal", "Adyen", "MercadoPago"

**Estrutura sugerida:**

```
core/{tema}/
├── README.md
├── _decisions-log.md
├── endpoints.md                    # APIs de cobranca + webhooks recebidos
├── payloads/
│   ├── checkout-{evento}.json
│   └── refund-{evento}.json
├── webhook-events/                 # eventos reais de webhook capturados
│   ├── invoice.paid.json
│   └── customer.subscription.deleted.json
├── retry-strategy.md               # idempotencia, retry, dead-letter
└── reconciliation.md               # conciliacao bancaria documentada
```

### Arquetipo I — Mensageria/Notificacoes (email, push, SMS, WhatsApp)

**Gatilhos canonicos:**
- "testar email", "validar push", "Twilio", "SendGrid"
- "WhatsApp API", "WhatsApp Business"
- "Mailgun", "Resend", "Postmark", "OneSignal", "Firebase Cloud Messaging"
- "notificacao", "transactional email"

**Estrutura sugerida:**

```
core/{tema}/
├── README.md
├── _decisions-log.md
├── templates/                      # templates de mensagem (email/push/SMS)
│   ├── welcome.md
│   └── transaction-receipt.md
├── delivery-logs/                  # logs reais de envio
│   ├── sendgrid-{date}.log
│   └── twilio-{date}.log
├── provider-tests.md               # comparacao entre providers
└── deliverability.md               # SPF, DKIM, DMARC, bounce rates
```

### Arquetipo J — Auth/Identidade (SSO, OIDC, JWT, magic link)

**Gatilhos canonicos:**
- "fluxo de auth", "OIDC", "OAuth", "JWT", "magic link"
- "SSO", "social login", "passwordless"
- "Supabase Auth", "Auth0", "Clerk", "Keycloak", "WorkOS", "Firebase Auth"
- "MFA", "2FA", "TOTP", "passkey", "WebAuthn"

**Estrutura sugerida:**

```
core/{tema}/
├── README.md
├── _decisions-log.md
├── flows/                          # diagramas + steps de cada fluxo de auth
│   ├── flow-social-google.md
│   ├── flow-magic-link.md
│   └── flow-mfa-totp.md
├── tokens/                         # estrutura de JWT/refresh tokens
│   ├── access-token-claims.md
│   └── refresh-rotation.md
├── callback-tests/                 # validacao de redirect URIs + state
│   └── callback-scenarios.md
└── provider-config.md              # config dos providers (sem secrets)
```

### Arquetipo K — Realtime/Streaming (WebSocket, SSE, pub/sub)

**Gatilhos canonicos:**
- "WebSocket", "Server-Sent Events", "SSE"
- "pub/sub", "realtime", "live update"
- "Pusher", "Ably", "Supabase Realtime", "Soketi"
- "Kafka", "Redis Streams", "NATS", "RabbitMQ"
- "presence", "channel", "broadcast"

**Estrutura sugerida:**

```
core/{tema}/
├── README.md
├── _decisions-log.md
├── connection-flows/               # handshake + auth + subscribe
│   ├── ws-handshake.md
│   └── sse-fallback.md
├── event-samples/                  # eventos reais capturados
│   ├── event-{tipo-1}.json
│   └── event-{tipo-2}.json
├── reconnection-strategy.md        # backoff, dead-letter, recovery
├── presence-model.md               # se aplica
└── throughput-tests.md             # medicoes de latencia + msg/s
```

### Arquetipo L — Geracao/Publicacao de conteudo (PDF, video, audio, imagem)

**Gatilhos canonicos:**
- "gerar PDF", "renderizar template", "gerar imagem"
- "TTS", "text-to-speech", "voice synthesis"
- "video rendering", "image generation"
- "Puppeteer PDF", "ReportLab", "WeasyPrint", "Playwright PDF"
- "FFmpeg", "DALL-E", "Stable Diffusion", "Midjourney"
- "ElevenLabs", "Whisper", "Sora", "Runway"

**Estrutura sugerida:**

```
core/{tema}/
├── README.md
├── _decisions-log.md
├── templates/                      # templates fonte (HTML, MJML, prompt, etc)
│   ├── template-v1.html
│   └── template-v2.html
├── samples-input/                  # inputs reais (JSON data, prompt, audio source)
│   ├── data-{caso-1}.json
│   └── prompt-{caso-2}.md
├── samples-output/                 # outputs renderizados (PDFs, MP4s, PNGs)
│   ├── output-{caso-1}.pdf
│   └── output-{caso-2}.mp4
├── rendering-pipeline.md           # passos do pipeline + dependencias
└── quality-checks.md               # critérios de qualidade + edge cases
```

### Arquetipo M — Freeform (generico)

**Gatilhos canonicos:**
- (nenhum gatilho especifico — fallback quando nenhum outro arquetipo detectado)
- "vou testar X", "vou validar Y" sem identificacao clara de categoria

**Estrutura sugerida:**

```
core/{tema}/
├── README.md                       # proposito + lente alvo
└── _decisions-log.md               # log de decisoes
```

(Operador define o resto da estrutura conforme necessidade. Sem sugestao adicional.)

## Canonical Topics dedicados (v1.21.0+)

Alem dos arquetipos A-M (que cobrem temas empiricos genericos), v1.21.0 introduziu dois **canonical_topics dedicados** (estendidos para **tres** em v1.27.0+ com `security`) materializados por agentes proprios e seguindo schemas canonicos:

### canonical_topic: `harness_design`

**Pasta canonica:** `core/harness/` (estrutura fixa: README + diagramas auxiliares + `agents/{agent-id}/_harness.md` por agente IA do projeto).

**Agente materializador:** `briefing-harness` (acionado via skill `/harness`).

**Skill protocolar:** `harness-9-dimensions` (taxonomia canonica de 9 Harness Dimensions + 70 sub-itens + 11 mecanismos transversais + 10 Camadas Transversais + anti-padroes).

**Schema:** `schemas/core/harness-agent-schema.md`.

**Templates:** `templates/core/harness-readme.md` + `templates/core/harness-agent.md`.

**Lentes consumidoras primarias:** Lente 21 (Harness Engineering AI/Agentic) — Onda 6.

**Canonization:** `/canonize core/harness/` ou `/canonize core/harness/agents/{agent-id}/`.

**Quando usar:** sempre que o projeto tem ≥1 agente IA descrito no briefing. Pode rodar `/harness list` para listagem inicial sem enriquecimento, ou `/harness enrich` para foresight cirurgico das 9 dimensoes + anti-padroes possiveis.

### canonical_topic: `system_planes`

**Pasta canonica:** `core/system-planes/` (estrutura fixa: README + diagramas auxiliares + `planes/{plane-id}/` por plane ativo).

**Agente materializador:** `briefing-system-planes` (acionado via skill `/system-planes`).

**Skill protocolar:** `harness-integration-planes` (taxonomia canonica de 14 Integration Planes + matriz Plane x Dimension + failure modes + stack bindings + anti-padroes cross-plane).

**Schema:** `schemas/core/system-plane-schema.md`.

**Templates:** `templates/core/system-planes-readme.md` + `templates/core/system-plane.md`.

**Lentes consumidoras primarias:** Lente 22 (Systems), Lente 12 (Integrations), Lente 13 (Orchestration), Lente 17 (Observability), Lente 23 (Platform), Lente 28 (Privacy).

**Canonization:** `/canonize core/system-planes/` ou `/canonize core/system-planes/planes/{plane-id}/`.

**Quando usar:** sempre que o projeto tem fronteiras explicitas com o mundo externo (canais, edges, workers, retrieval, identidade, action, HITL, observabilidade, persistencia). Stack-aware: quando briefing menciona tecnologias (Kestra, LangChain, Postgres, etc.), agente mapeia automaticamente para os planes correspondentes.

### canonical_topic: `security` (v1.27.0+)

**Pasta canonica:** `core/security/` (estrutura flat: README + 3 frameworks transversais globais `_threat-model` / `_transversal-invariants` / `_owasp-coverage` + um `{domain}.md` por Security Domain aplicavel).

**Agente materializador:** `briefing-security` (acionado via skill `/security`).

**Skill protocolar:** `security-domains` (taxonomia canonica de 12 Security Domains applicability-gated + 3 frameworks transversais + escalas P0/P1/P2 + anti-padroes + foresight prompts + doutrina foresight-gap-nao-silenciado).

**Schema:** `schemas/core/security-artifact-schema.md`.

**Templates:** `templates/core/security-readme.md` + `templates/core/security-domain.md`.

**Lentes consumidoras primarias:** Lente 16 (Risks) — Onda 1. Secundarias: Lentes 28 (Privacy), 20 (Governance), 17 (Observability), 12 (Integrations), 14 (Coupling), 23 (Platform), 21 (Harness).

**Canonization:** `/canonize core/security/` ou `/canonize core/security/{domain}.md`. **Doutrina foresight-gap-nao-silenciado:** a canonizacao NAO marca como resolvidos os gaps P0 de foresight ainda nao cravados no briefing — fecham via modelagem (Lente 16/21/28) -> propagacao ao briefing -> so entao re-stamp.

**Quando usar:** **por ultimo na familia transversal** — apos `/harness` + `/system-planes` + `/data-vision` + `/devops` + `/compliance`, antes de `/readiness` (cadeia `/harness -> /system-planes -> /data-vision -> /devops -> /compliance -> /security`). A partir da v1.68.0 o pre-gate S1 (jurisdicoes e regimes) e minerado de `core/compliance/_posture-decisions.md` (C1) + `_regime-map.md` quando existem. Aplica-se a **qualquer arquetipo de projeto** (nao so agentico) — postura senior cybersecurity foresight. `/security list` lista o declarado; `/security enrich` faz foresight cirurgico do fundamental ao foresight.

### canonical_topic: `compliance` (v1.68.0+)

**Pasta canonica:** `core/compliance/` (forma FLAT: `README.md` + globais `_posture-decisions.md` / `_regime-map.md` / `_obligation-register.md` + 1 doc por dominio aplicavel `{domain}.md`). Pasta == `canonical_topic`, **sem remap** no hook (como `security/` e `council/`).

**Agente materializador:** `briefing-compliance` (acionado via skill `/compliance`).

**Skill protocolar:** `compliance-domains` (taxonomia canonica de 12 Compliance Domains applicability-gated + 3 frameworks globais + escalas P0/P1/P2 + anti-padroes + foresight prompts + doutrina foresight-gap-nao-silenciado + a **reversao formal da doutrina de folding de compliance** da v1.45.0, em §1.1). **Skill protocolar de producao:** `compliance-production-protocol` (conjunto coeso P19 de 5 partes: consent e bases legais, DSR e RTBF, evidencia auditavel e records, residency e transferencia internacional, terceiros/DPA/vendor compliance).

**Schema:** `schemas/core/compliance-artifact-schema.md`.

**Templates:** `templates/core/compliance-readme.md` + `-domain.md` + `-posture-decisions.md` + `-regime-map.md` + `-obligation-register.md`.

**Lentes consumidoras primarias:** Lente 20 (Governance) — Onda 1, o **lar de modelagem** da conformidade. Secundarias: Lentes 28 (Privacy), 16 (Risks), 3 (Data), 26 (Analytics), 29 (Content).

**Canonization:** `/canonize core/compliance/` ou `/canonize core/compliance/{domain}.md`. **Doutrina foresight-gap-nao-silenciado:** a canonizacao NAO marca como resolvidos os gaps P0 de foresight regulatorio ainda nao cravados no briefing (tipicamente um regime setorial inteiro recem-descoberto) — fecham via modelagem (Lente 20/28/16) -> propagacao ao briefing -> so entao re-stamp. **Guard adicional:** obrigacao sem `dono downstream` no `_obligation-register.md` dispara `unowned_compliance_obligation` (severidade `high`; `critical` quando a obrigacao e P0) antes de canonizar.

**Fronteira canonica.** `/compliance` descreve **A OBRIGACAO** (o QUE cada regime exige deste produto, com dono downstream e evidencia exigida); o Domain 11 do `/security`, re-escopado em v1.68.0, carrega **A MECANICA DE PROTECAO** (o COMO); a Lente 20 **MODELA** a conformidade contra os frameworks (controle -> requisito, RACI, cadencia de auditoria, prova); a **autoria** do texto legal exigido e da familia F4 do `content-writing-protocol` (human-gate obrigatorio); e o `/strategic-map` "compliance map" segue como camada agnostica ao projeto. O `_obligation-register.md` e o contrato anti-duplicacao — obrigacao sem dono e lacuna, nao registro.

**Quando usar:** **apos `/devops`, antes de `/security`** (cadeia `/harness -> /system-planes -> /data-vision -> /devops -> /compliance -> /security`), antes de `/readiness`. Aplica-se a **qualquer produto com superficie regulatoria** — dado pessoal, setor regulado, decisao automatizada, relacao de consumo, acessibilidade legal, receita tributavel. `/compliance list` lista o declarado; `/compliance enrich` faz a varredura completa de `core/` + briefing com foresight cirurgico. **Nao e aconselhamento juridico** — produz o mapa de deveres na altitude de engenharia de produto para validacao juridica humana.

### canonical_topic: `architecture_vision` (v1.43.0+)

**Pasta canonica:** `core/architecture-vision/` (forma flat narrativa: raiz-indice `{slug}-architecture-vision.md` + 6 partes numeradas `0N-*.md` com secoes §-numeradas continuas + anexo `_stack-signals.md`).

**Agente materializador:** `architecture-vision-writer` (acionado via skill `/architecture-vision`).

**Skill de metodologia:** `architecture-vision-narrative` (5 fases + 6 portais + 10 leis + 10 vinhetas + verificacao mecanica — a fonte da verdade do estilo). **Skills protocolares consumidas pelo escritor:** `harness-9-dimensions` + `harness-integration-planes` (taxonomia, referenciada nao duplicada) + `harness-production-protocol` + `system-planes-production-protocol` (praticas de producao) + `_core/PRODUCT_TAXONOMY_GLOSSARY.md` Blocos 4/5/6 (linguagem ubiqua).

**Schema:** `schemas/core/architecture-vision-artifact-schema.md`.

**Templates:** `templates/core/architecture-vision-root.md` + `-part.md` + `-stack-signals.md`.

**Lentes consumidoras primarias:** Lente 22 (Systems), 13 (Orchestration), 21 (Harness). Secundarias: Lentes 1 (Domain), 12 (Integrations), 10 (Structural), 14 (Coupling), 17 (Observability).

**Canonization:** `/canonize core/architecture-vision/`. **Doutrina non_binding_upstream:** a visao arquitetural e verdade empirica **macro nao-vinculante** (`non_binding_upstream: true`) — narra a arquitetura com conviccao mas NUNCA congela decisao; os pontos canonicos de congelamento sao o Architecture Gate (forma) e o Stack Gate (materia). O anexo `_stack-signals.md` (`binding_status: non_binding_signal`) alimenta o Stack Gate como sinal. Nao-rivalidade: `/harness` e `/system-planes` leem a visao como insumo upstream e cortam fino por cima (drift-flag no preview, nunca sobrescrita silenciosa).

**Quando usar:** **depois de `/product-vision`, antes de `/harness` + `/system-planes`**. Cobre a visao de produto cruzando as 9 Harness Dimensions com os 14 Integration Planes por bounded context, no nivel de papel ubiquo (sem congelar stack). Aplica-se a projetos com superficie de sistema ou componente agentico. Os dois substratos (product-vision + architecture-vision) sao destilados juntos no briefing.

### canonical_topic: `solution_design` (v1.60.0+)

**Pasta canonica:** `core/solution-design/{capability}/` (namespace per-feature; cada feature decupada tem subpasta `{capability}/` com rodadas datadas imutaveis `solution-design-{run-id}/`: `_solution-design.md` indice S1-S4 + anexo `_stack-signals.md` + `parts/` se P19).

**Agente materializador:** `solution-design-writer` (acionado via skill `/solution-design`).

**Skill de metodologia:** `solution-design-method` (`non_user_invocable`, as 4 stages S1 viabilidade / S2 arquitetura da solucao / S3 desenho de algoritmo / S4 spec tecnica + boundary map + deferral ao DAG + verificacao). **Bibliotecas reusadas:** `deepen-opacity-classes` (card P0/P1/P2 + deferral), `foresight-presentation` (invariantes schema-first).

**Schema:** `schemas/core/solution-design-artifact-schema.md`.

**Templates:** `templates/core/solution-design-readme.md` + `-report.md` + `-stack-signals.md`.

**Lentes consumidoras primarias:** Lente 4 (Behavior), 10 (Structural), 13 (Orchestration). Secundarias (gated): Lente 1 (Domain), 21 (Harness), 8 (Tests), 2 (Requirements).

**Canonization:** `/canonize core/solution-design/{capability}/` (per-feature). **Doutrina non_binding_upstream:** a decupagem e verdade tecnica **per-feature nao-vinculante** (`non_binding_upstream: true`) — constroi o "como" de uma feature mas NUNCA congela decisao; os pontos de congelamento sao o Architecture Gate (forma) e o Stack Gate (materia). Cega a stack (tecnicas no corpo; o anexo `_stack-signals.md` com `binding_status: non_binding_signal` alimenta o Stack Gate como sinal). Um stage cujo "como" e um eixo de DAG e **deferido** (`deferred_axes[]`), nao decidido (P3). Nao-rivalidade: consulta `core/architecture-vision/` (macro), `core/harness/` (stage agentico) e `core/system-planes/` (stage que cruza fronteira) como insumos — entrega a especificidade cognitiva/de-fronteira a eles, nao redesenha.

**Quando usar:** **depois de `/architecture-vision`** (a decupagem vive dentro do macro), quando o briefing/visao nomeia uma feature/algoritmo de substancia tecnica nao-trivial. **NAO entra na cadeia linear** `/harness -> /system-planes -> /data-vision -> /devops -> /compliance -> /security` (e per-feature, nao postura transversal). Distinto do `completeness-audit` (auditor, defere o "como") e do `architecture-vision` (macro, o produto inteiro). Um produto tem UMA architecture-vision e MUITAS solution-designs.

### canonical_topic: `component_orchestration` (v1.62.0+)

**Pasta canonica:** `core/component-orchestration/{process}/` (namespace per-processo; cada processo ponta-a-ponta tem subpasta `{process}/` com rodadas datadas imutaveis `component-orchestration-{run-id}/`: `_component-orchestration.md` (o mapa O1-O5) + anexo `_stack-signals.md` + `parts/` se P19). O `canonical_topic` da pasta `component-orchestration/` e remapeado para `component_orchestration`.

**Agente materializador:** `component-orchestration-writer` (acionado via skill `/component-orchestration`).

**Skill de metodologia:** `component-orchestration-method` (`non_user_invocable`, os 5 stages O1 decomposicao de componentes / O2 grafo de orquestracao / O3 contratos de dados por edge / O4 camada de controle (guards + retry + erro + HITL) / O5 modelo de estado do processo (saga + compensacoes) + `_stack-signals.md` + deferral ao DAG + verificacao). **Bibliotecas reusadas:** `solution-design-method` (disciplina de decupagem S2: io_contract + invariantes), `deepen-opacity-classes` (card P0/P1/P2 + deferral), `foresight-presentation` (invariantes schema-first).

**Schema:** `schemas/core/component-orchestration-artifact-schema.md`.

**Templates:** `templates/core/component-orchestration-readme.md` + `-map.md` + `-stack-signals.md`.

**Lentes consumidoras:** **primaria** Lente 13 (Orchestration) — consumo **whole-substrate** (todos os mapas de processo canonizados sao territorio de orquestracao), como architecture-vision. **Secundarias (quando aplicavel):** Lente 11 (Events — saga coreografada/outbox), Lente 4 (Behavior — maquina de estado do processo), Lente 1 (Domain — componentes = bounded contexts), Lente 22 (Systems — fluxos E2E/resiliencia). Finding de consumo `component_orchestration_canonical_not_consulted` no `wave-reviewer §5.12`.

**Canonization:** `/canonize core/component-orchestration/{process}/`. **Doutrina non_binding_upstream:** o mapa e verdade de decomposicao **product-wide nao-vinculante** (`non_binding_upstream: true`) — pre-monta a saga cross-componente mas NUNCA congela decisao nem modela a orquestracao (isso e a Lente 13). Um eixo de coordenacao/saga/granularidade-de-maquina-de-estado e **deferido** (`deferred_axes[]`), nao decidido (P3). Cego a stack (broker/engine no anexo `_stack-signals.md`). Nao-rivalidade: consulta `core/architecture-vision/` para os bounded contexts (nao redesenha a topologia); referencia planes/harness quando um passo cruza fronteira/e agentico.

**Quando usar:** **depois de `/architecture-vision`** (contra o briefing, que ja tem bounded contexts), quando o produto tem um processo de negocio multi-passo cross-componente (ex.: compra online = validar pedido -> verificar estoque -> processar pagamento -> gerar nota -> organizar entrega -> confirmar, com a entrega gated pelo pagamento aprovado). **NAO entra na cadeia linear** `/harness -> ... -> /security` (e decomposicao product-wide, nao postura transversal). Distinto do `solution-design` (per-feature, algoritmo dentro de UM componente) e do `architecture-vision` (topologia macro estatica) — este mapeia a **saga dinamica** ENTRE componentes.

### canonical_topic: `council` (v1.62.0+)

**Pasta canonica:** `core/council/` — topic dedicado datado (elevado de folder livre em v1.62.0). Rodada `{assunto-slug}-{run-id}/` (assunto-slug descritivo, SEM 'council'): indice `_council.md` (file_kind `council_index`) + subpasta `heuristics/` (a metodologia, **estavel na rodada**: `_council-archetype.md` + `persona-NN-{nome}.md` + `_panorama.md`) + uma pasta `delivery-{run-id}/` por entrega (**append-only**; a mesma `heuristics/` pode gerar varias entregas datadas). **Sem remap** — pasta `council/` == canonico (como `security`); o hook deriva `canonical_topic = "council"` direto.

**Agente materializador:** `briefing-council` (acionado via skill `/council`; ponto de partida unico dinamico — o Good-Idea Council fixo `/council-idea` foi descontinuado em v1.62.0, redundante depois dos tribunais).

**Skill de metodologia:** `council-archetypes` (`non_user_invocable`, filosofia + projecao dinamica de personas cirurgicas ortogonais com angulo adversarial + foresight prompts + anti-padroes + gramatica da mini-pipeline + anatomia da rodada datada).

**Schema:** `schemas/core/council-artifact-schema.md`.

**Templates:** `templates/core/council-readme.md` (README do topic) + `council-heuristics-readme.md` (indice `_council.md` da rodada) + `council-persona.md`.

**Lentes consumidoras:** nenhuma mandatoria. Council e **ancora empirica generica** — deliberacao sob demanda, nao uma postura que as lentes precisem ler; **sem** finding de consumo no `wave-reviewer §5.12` (divergencia deliberada dos tribunais/solution-design).

**Canonization:** `/canonize core/council/{assunto-slug}-{run-id}/...` (uma entrega ou a rodada). **Doutrina:** `non_binding_upstream: true` + `immutable_run: true`; rodadas datadas imutaveis; disciplina append-only (nova entrega ⇒ nova pasta `delivery-{run-id}/`; nova metodologia ⇒ nova rodada). Indice `_council.md` em vez de `AGENTS.md` (evita `substrate_filename_violation`).

**Quando usar:** capacidade **transversal opt-in**, principalmente em briefing (mas a qualquer momento). Projeta um conselho de personas-lente sob medida para **produzir** uma entrega (copy, naming, pricing, fluxo, julgamento de ideia). Distinto dos tribunais (roster fixo que **critica** um substrato) e da familia transversal (posture designers de catalogo fixo).

### canonical_topic: `devops_architecture` (v1.44.0+)

**Pasta canonica:** `core/devops/` (forma flat: `README.md` + 5 globais `_decisions-pre-gate.md` / `_platform-signals.md` / `_delivery-invariants.md` / `_pipeline-map.md` + 1 doc por dominio aplicavel `{domain}.md`; subpasta `domains/{id}/` opcional quando denso).

**Agente materializador:** `briefing-devops` (acionado via skill `/devops`).

**Skill de metodologia:** `devops-delivery-domains` (12 DevOps Delivery Domains + invariantes de entrega + escalas P0/P1/P2 + anti-padroes + foresight prompts — taxonomia). **Skill protocolar de producao consumida:** `devops-production-protocol` (conjunto coeso — a ponte de literais concretos: plataforma/IaC/CI/CD-GitOps/operacao; referencia `system-planes-production-protocol` parte 05 para a semantica de deploy runtime, nunca duplica).

**Schema:** `schemas/core/devops-artifact-schema.md`.

**Templates:** `templates/core/devops-readme.md` + `-domain.md` + `-platform-signals.md` + `-pre-gate.md`.

**Lentes consumidoras primarias:** Lente 23 (Platform), 25 (Release). Secundarias: Lentes 17 (Observability), 19 (Cost), 13 (Orchestration), 22 (Systems), 32 (Static Code Quality).

**Canonization:** `/canonize core/devops/`. **Doutrina de nao-vinculacao:** o pre-gate D1-D5 e o anexo `_platform-signals.md` (`binding_status: non_binding_signal`) alimentam o Stack Gate como sinal — `signal_class: operator_selected` vira sugestao primaria do gate, `mentioned` e entrada ponderada. O Stack Gate e o unico ponto de congelamento; `/devops refresh` reconcilia divergencia pos-gate (ADRs prevalecem). Fronteira com Security: `core/devops/` possui a MECANICA da entrega, `core/security/` possui os REQUISITOS de hardening.

**Quando usar:** **depois de `/harness` + `/system-planes` + `/data-vision`, antes de `/compliance` e `/security`** (cadeia `/harness -> /system-planes -> /data-vision -> /devops -> /compliance -> /security`). Embrulha a forma macro (architecture-vision) + as fronteiras (system-planes) + o interior dos agentes (harness) + a intencao de retencao de dados (data-vision) numa postura de entrega acionavel. D1 (arquetipo de plataforma) e obrigatorio no pre-gate — sem ele, o enrich bloqueia. Aplica-se a qualquer produto destinado a operar em producao.

### canonical_topic: `data_vision` (v1.46.0+)

**Pasta canonica:** `core/data-vision/` (forma flat: `README.md` + 3 globais `_posture-decisions.md` / `_boundary-map.md` / `_data-flow-map.md` + 1 doc por Data Domain aplicavel `{domain}.md`).

**Agente materializador:** `briefing-data-vision` (acionado via skill `/data-vision`).

**Skill de metodologia:** `data-vision-domains` (`non_user_invocable`, taxonomia: os **11 Data Domains** applicability-gated — data-plane-topology, product-signal-strategy, data-product-catalog, data-contract-posture, data-quality-doctrine, lineage-provenance-scope, experimentation-readiness, analytical-activation-loop, data-retention-tiering-intent, ai-data-provenance, cross-surface-data-consistency — + frameworks globais + escalas P0/P1/P2 + anti-padroes + foresight prompts + doutrina foresight-gap-nao-silenciado + matriz Domain x Lente). **Com production-protocol proprio desde v1.68.0** — `data-vision-production-protocol` (conjunto coeso P19 de 5 partes: contratos e evolucao de schema, pipelines e quality gates, instrumentacao e taxonomia de eventos, retencao/tiering/lineage operacional, experimentacao e activation loops). A fronteira permanece: a Lente 3 owna o substrato fisico de persistencia e a Lente 26 o tracking plan concreto + o metodo estatistico; o protocolo cobre o repertorio de **producao** no impl-time, que nenhuma das duas carregava. O impl-side usa `data_vision_fidelity_gap`.

**Schema:** `schemas/core/data-vision-artifact-schema.md`.

**Templates:** `templates/core/data-vision-readme.md` + `-domain.md` + `-posture-decisions.md` (V1-V3) + `-boundary-map.md`.

**Lentes consumidoras primarias:** Lente 3 (Data) — Onda 3 (substrato fisico) e Lente 26 (Analytics) — Onda 8 (disciplina analitica). A `data-vision` complementa (nunca duplica) ambas: modela a postura de dados de PRODUTO na altitude do briefing, e as duas lentes cortam fundo depois.

**Canonization:** `/canonize core/data-vision/` ou `/canonize core/data-vision/{domain}.md`. **Doutrina foresight-gap-nao-silenciado:** a canonizacao NAO marca como resolvidos os gaps P0 de foresight ainda nao cravados no briefing — fecham via modelagem (Lente 3/26) -> propagacao ao briefing -> so entao re-stamp. O `_boundary-map.md` (mapa de donos) e obrigatorio no modo enrich — e o contrato de fronteira que impede sobreposicao com lens-03/26/11, harness Memory, planes ⑥/⑬, devops D11, security D1/D11 e lens-19/21/28.

**Quando usar:** **depois de `/system-planes`, antes de `/devops`** (pipeline `/harness -> /system-planes -> /data-vision -> /devops -> /compliance -> /security`). Postura senior data & analytics architect, altitude do briefing. Aplica-se a qualquer produto com superficie de dados (analytics, eventos, experimentacao, warehouse, IA com corpora). O pre-gate V1-V3 (postura analitica, separacao OLTP/OLAP, ambicao data-as-product) e **nao-bloqueante**. `/data-vision list` lista o declarado; `/data-vision enrich` faz foresight cirurgico dos 11 dominios aplicaveis.

### canonical_topics do grupo de Design (Brand & Front-end) (v1.41.0+)

Quatro `canonical_topic` dedicados formam o **grupo transversal de Design** — um pipeline pos-briefing/pre-modelagem que produz a defesa do produto, a identidade de marca, os wireframes e a direcao de arte de front-end. Todos com pasta de nome fixo, schema proprio e agente materializador dedicado.

| canonical_topic | Pasta | Agente materializador (skill) | Skill de metodo | Schema | Lentes consumidoras primarias |
|---|---|---|---|---|---|
| `product_defense` | `core/product-defense/` | `product-defense-writer` (`/product-defense`) | `product-defense-method` | `product-defense-artifact-schema` | 24 (Positioning) |
| `brand_identity` | `core/brand/` | `brand-designer` (`/brand`) | `brand-method` | `brand-artifact-schema` | 24, 6, 29, 5 |
| `wireframes` | `core/wireframes/` | `wireframe-extractor` (`/wireframes`) | `wireframe-method` | `wireframe-artifact-schema` | 6, 31, 5 |
| `art_direction` | `core/art-direction/` | `art-director` (`/art-direction`) | `art-direction-method` | `art-direction-artifact-schema` | 6, 7, 5, 31 |

**Doutrina compartilhada:** `_core/DESIGN_PORTAL/` (arquetipos-lente + LENS_APPLICATION_PROTOCOL + DESIGN_TAXONOMY). **Sub-capacidade:** `/brand-assets` (agente `brand-asset-producer`, skill `image-prompt-craft`) gera ativos de imagem para o brand book e o site, com sidecar de proveniencia (schema `brand-asset-sidecar-schema`). **Pipeline:** `/product-defense` -> `/brand` -> `/wireframes` -> `/art-direction`, orquestrado por `/design`. **Consumo em implementacao:** apos `/canonize`, os substratos sao surfaced via a Secao 6.1 do `AGENTS.md` de subpasta do app e resolvidos por `impl-frontend`; o `art_direction` carrega o **contrato de fidelidade** verificado por `impl-reviewer` (`art_direction_fidelity_gap`). O hook remapeia as pastas `product-defense/`/`brand/`/`art-direction/` para os canonical_topics `product_defense`/`brand_identity`/`art_direction` (a pasta `wireframes/` == canonico).

### Distincao canonica: arquetipos A-M vs canonical_topics dedicados

| Aspecto | Arquetipos A-M | Canonical Topics dedicados (v1.21.0+) |
|---------|---------------|---------------------------------------|
| Pasta | `core/{tema-livre}/` | Pastas de nome FIXO — o registro canonico e `_core/CORE_FOLDER_PROTOCOL.md` (secao "Pastas canonicas de nome fixo"), nao esta tabela: enumerar aqui produz drift a cada capacidade nova |
| Estrutura interna | Operador define | Fixa por schema canonico |
| Agente materializador | `briefing-ingest --from-core` ou criacao manual | Agente dedicado por topico — declarado na subsecao do topico neste mesmo protocolo (secao "Canonical Topics dedicados") |
| Skill protocolar | Nenhuma (arquetipo e guia) | Skill protocolar dedicada por topico (taxonomia + protocolo de producao quando existe) — declarada na subsecao do topico |
| Lentes consumidoras | Variavel por tema | Lentes especificas declaradas no schema |
| Anti-padroes catalogados | Nao | Sim (recombinacao cirurgica do catalogo canonico) |
| Foresight integrada | Nao (proximo de raw empirico) | Sim (sugestoes cirurgicas para fechar lacunas) |

Ambos coexistem — projeto pode ter `core/harness/` + `core/system-planes/` + `core/partner-discovery/` + `core/chart-acquisition/` (estes ultimos seguindo arquetipos A-M).

### canonical_topic: `strategic_mapping` (v1.20.0+)

Strategic Mappings vivem em `_strategic/{slug}/` (sibling de `core/`, nao em `core/`). canonical_topic `strategic_mapping` e separado dos demais. Ver `_core/STRATEGIC_MAPPING_PROTOCOL.md`.

## Renomeacao on-canonization

Quando `/canonize {tema}` detecta no briefing que **nome canonico de engine** foi definido E e diferente do `{tema}` atual:

### Fluxo

1. `/canonize partner-discovery` le briefing
2. Detecta secao canonica do tema → encontra "Discovery Engine" como nome canonical
3. **Pergunta ao operador:**

   ```markdown
   Detectei que esse tema agora tem engine canonical "Discovery Engine" no briefing.

   Quer renomear:
   - core/partner-discovery/        →  core/discovery-engine/

   Isso vai:
   1. Rodar `git mv core/partner-discovery/ core/discovery-engine/`
   2. Atualizar `canonical_topic` em todos os headers
   3. Atualizar apontamentos no briefing parts/
   4. Re-materializar grafo via `/brain-map rebuild`
   5. Adicionar `previous_artifact_ids[]` em cada header (genealogia preservada)

   Confirma? (y/n/postpone)
   ```

4. **Se `y`:** executa renomeacao com human-gate em duas etapas (preview + confirmacao final)
5. **Se `n`:** mantem nome atual, registra decisao em `_decisions-log.md` do tema
6. **Se `postpone`:** mantem nome atual, agenda lembrete na proxima `/canonize` ou `/empirical --status`

### Garantias

- **Historia preservada:** `git mv` mantem blame intacto
- **Genealogia rastreavel:** cada header ganha `previous_artifact_ids[]` com IDs antigos
- **Grafo consistente:** edges bidirecionais re-materializadas

## Estado pre-canonical: maturidade do CORPO (v1.81.0+)

O gatilho desta secao e **temporal** — mede ha quanto tempo o artefato existe sem apontamento, e nao o que ele **afirma**. `core_kind` (`mockup`/`empirical_report`/`decisions_log`/`data_sample`/`freeform`) e o **tipo** do artefato, nunca o **grau de confianca** da afirmacao: nada no vocabulario distingue **hipotese** de **validado** de **refutado**.

A consequencia aparece na canonizacao: um artefato cujo corpo diz "hipotese a validar" recebe `pointed_from_briefing: true` e vira **fonte da verdade empirica** para as lentes, com o corpo ainda se declarando provisorio. **O estado vive no header** (`_core/CORE_FOLDER_PROTOCOL.md`) — por isso o `/canonize` passo 5-bis reconcilia o corpo **na mesma operacao**, sob o preview que o operador ja aprova. Mudar o que um artefato empirico afirma e decisao de produto, nunca automacao.

## Estado pre-canonical com aviso de tempo

Artefatos `core/` com `pointed_from_briefing: false` ficam em estado **pre-canonical**. Sao livres de pressao temporal por padrao, mas apos um threshold operacional o `/empirical --status` emite aviso.

### Defaults canonicos

| Idade do artefato | Estado |
|-------------------|--------|
| 0-13 dias em pre-canonical | sem aviso |
| 14+ dias em pre-canonical | aviso em `/empirical --status` |
| 30+ dias em pre-canonical | aviso elevado |

### Como silenciar aviso

Operador tem duas formas de silenciar:

**Opcao 1 — Silenciar permanente (no header do artefato):**

```yaml
---
# ... outros campos canonicos ...
silence_canonization_alert: true
silence_canonization_reason: "explicacao opcional do porque silenciar"
---
```

Use case: artefatos que NUNCA vao virar canonical (testes exploratorios descartaveis, references-only).

**Opcao 2 — Estender prazo (extensao temporal):**

```yaml
---
# ... outros campos canonicos ...
canonization_alert_extended_until: "2026-07-15"
canonization_extension_reason: "aguardando aprovacao de Q3 OKR antes de canonizar"
---
```

Use case: pause temporal por motivo conhecido (aguardar deadline, dependencia externa).

### Override por projeto

Thresholds configuraveis em `{slug}-brain/metadata.yaml`:

```yaml
canonization_alert_thresholds:
  warning_days: 14         # default 14
  elevated_days: 30        # default 30
  disable_all_alerts: false   # opt-out global do projeto
```

## Escrita por shell nao carimba (v1.85.0+)

O header de um artefato `core/` e escrito pelo hook `PostToolUse`, que dispara em `Edit`/`Write`/`MultiEdit` e **so neles**. Uma substituicao em massa por script — o caminho natural quando ha dezenas de edicoes — reescreve o arquivo **sem** atualizar `last_updated_at` nem `briefing_version_at_last_update`, que sao exatamente os campos que o `core_drift_index` le como verdade.

Regra, deteccao (`stamp_desync`) e a excecao dos substratos sem campo temporal vivem em `_core/CORE_FOLDER_PROTOCOL.md#escrita-por-shell-e-nao-canonica-nesta-pasta-v1850`. Aqui basta o corolario para quem opera `/empirical`: **o artefato que voce escreveu por script continua afirmando a data em que voce nao o escreveu.**

## Integracao com infra existente

Este protocolo **NAO modifica** os componentes ja existentes do v1.8.0+. Apenas adiciona camada de orquestracao.

| Componente existente | Mudanca | Status |
|----------------------|---------|--------|
| `_core/CORE_FOLDER_PROTOCOL.md` | Adicionar secao "Comandos canonicos" referenciando este protocolo | mod |
| `schemas/core/core-artifact-schema.md` | Adicionar 4 campos opcionais novos no schema | mod |
| `hooks/brain_reverse_link_hook.py` | Sem mudanca operacional — hook continua reagindo a Edit/Write | unchanged |
| `agents/briefing/briefing-ingest.md` | Adicionar suporte ao alias `/canonize` (alem de `/ingest --from-core`) | mod |
| `agents/transversal/project-structure-curator.md` | Reconhecer estado pre-canonical na tabela viva | mod |
| `agents/transversal/brain-map.md` | Sem mudanca | unchanged |

## Campos novos opcionais no schema core-artifact

```yaml
---
# ... 9 campos canonicos do v1.8.0 ...
# ... 5 campos opcionais do v1.8.0 ...

# Novos campos v1.13.0+ (introduzidos por EMPIRICAL_PROTOCOL — anteriormente EMPIRICO_PROTOCOL):
archetype: enum | null                          # A | B | C | D | E | F | G | H | I | J | K | L | M (auto-detectado por /empirical)
silence_canonization_alert: bool | null         # default false; true silencia aviso de pre-canonical
silence_canonization_reason: string | null      # justificativa textual
canonization_alert_extended_until: "{ISO-8601}" | null   # data ate quando aviso fica silenciado
canonization_extension_reason: string | null    # justificativa textual da extensao
previous_artifact_ids: array[string] | null     # IDs antigos preservados em renomeacao on-canonization
---
```

## Workflow tipico end-to-end

```
1. Operador: "/empirical vou testar raspagem de email do linkedin com playwright"

2. Agente empirical-bootstrap:
   - Detecta arquetipo A (Raspagem) — gatilho "raspagem"
   - Sub-topico detectado: "linkedin"
   - Le briefing — encontra "Partner Discovery Engine" canonizado
   - Propoe: core/partner-discovery/07-linkedin/

3. Operador: "y"

4. Agente cria:
   core/partner-discovery/07-linkedin/pipeline.md
   core/partner-discovery/07-linkedin/_decisions-log.md
   core/partner-discovery/shared/parsers.md (se ainda nao existir)

5. Hook PostToolUse injeta header canonico em cada arquivo:
   ---
   core_artifact_id: cd-partner-discovery-07-linkedin-pipeline
   type: core_artifact
   core_kind: mockup
   archetype: A
   created_at: 2026-05-28T...
   pointed_from_briefing: false
   canonical_topic: partner-discovery
   ---

6. Operador itera empiricamente — edita arquivos, adiciona D1, D2, ...
   Hook atualiza last_updated_at + briefing_version_at_last_update automaticamente.

7. Apos 5 dias de iteracao, operador valida resultado.

8. Operador: "/canonize 07-linkedin"

9. Agente briefing-ingest --from-core:
   - Le artefatos em core/partner-discovery/07-linkedin/
   - Sistematiza preview da narrativa para o briefing
   - Apresenta para operador aprovar
   - Apos aprovacao: grava no briefing + bloco "Apontamento Canonico"
   - Marca pointed_from_briefing: true nos headers

10. /brain-map rebuild materializa edges empirical_anchor:
    - forward: briefing/parts/04-monetization.md -> core/partner-discovery/07-linkedin/pipeline.md
    - reverse: core/partner-discovery/07-linkedin/pipeline.md -> briefing/parts/04-monetization.md

11. project-structure-curator atualiza:
    - {repo-root}/AGENTS.md secao "Pasta core/" (curator updates real AGENTS.md, INV-2; CLAUDE.md symlink) (status: canonizado)
    - briefing/parts/04-monetization.md secao "Apontamento Canonico" (tabela atualizada)
```

## Referencias

- `_core/CORE_FOLDER_PROTOCOL.md` — protocolo base v1.8.0 que este estende
- `schemas/core/core-artifact-schema.md` — schema do header canonico (com 4 campos novos v1.13.0+)
- `skills/empirical/SKILL.md` — comando `/empirical`
- `skills/canonize/SKILL.md` — comando `/canonize`
- `agents/transversal/empirical-bootstrap.md` — agente bootstrap
- `agents/briefing/briefing-ingest.md` — modo `--from-core` (reusa para `/canonize`)
- `hooks/brain_reverse_link_hook.py` — injecao automatica de header (sem mudanca)

## Historico

| Versao | Data | Mudancas |
|--------|------|----------|
| 1.0.0 | 2026-05-28 | Protocolo introduzido em v1.13.0 (commit adicional). 13 arquetipos canonicos A-M (Raspagem, Browser, API/MCP, Processamento, UX, AI/LLM, Infra, Pagamentos, Mensageria, Auth, Realtime, Geracao de conteudo, Freeform). Comandos `/empirical` + `/canonize`. Renomeacao on-canonization com human-gate. Estado pre-canonical com aviso > 14 dias + silenciamento opcional. 4 campos novos opcionais no schema core-artifact. |
