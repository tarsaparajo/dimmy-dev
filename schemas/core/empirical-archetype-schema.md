# Schema: Empirical Archetype Catalog

**Tipo:** Schema de catalogo declarativo
**Consumidores:** `agents/transversal/empirical-bootstrap.md`, `skills/empirical/SKILL.md`
**Fase:** Transversal (pre-modelagem — bootstrap de `core/{tema}/`)
**Localizacao do catalogo:** `_core/EMPIRICAL_PROTOCOL.md#catalogo-de-arquetipos-canonicos-a-m`
**Versao:** 1.1.0 (introduzido em v1.13.0 como `empirico-archetype-schema`; renomeado em v1.15.0 para `empirical-archetype-schema` conforme Convencao de Idioma do Plugin Nivel 1)

---

## Proposito

Este schema declara o **catalogo canonico de 13 arquetipos** que o agente `empirical-bootstrap` usa para identificar o tipo de prova empirica a partir da descricao narrativa do operador no comando `/empirical {descricao}`.

Cada arquetipo carrega:

1. **Codigo canonico** (A-M)
2. **Nome humano** do arquetipo
3. **Gatilhos canonicos** (lista de termos/frases que disparam reconhecimento)
4. **Estrutura sugerida** (arvore de pastas + arquivos que o agente propoe ao operador)
5. **Convencoes recomendadas** (regras de nomenclatura, organizacao, integracao)
6. **Exemplos reais** (referencias a projetos onde o arquetipo se aplica, quando aplicavel)

## Estrutura canonica do catalogo

```yaml
archetypes:
  - code: A
    name: "Raspagem/Scraping de dados"
    triggers:
      - "raspagem"
      - "scraping"
      - "extrair de"
      - "data extraction"
      - "captar leads"
      - "extracao web"
    suggested_structure:
      base:
        - "README.md"
        - "_decisions-log.md"
        - "_engine-adjustment-proposal.md"
      subdirs:
        - "shared/"
        - "0{N}-{plataforma}/"
    conventions:
      - "Numerar sub-topicos cronologicamente (01-blog/, 02-youtube/, ...)"
      - "Manter shared/ para parsers genericos reutilizaveis"
      - "_decisions-log.md no nivel do tema (nao no nivel do sub-topico)"
    example_reference: "core/partner-discovery/ num projeto materializado real"

  - code: B
    name: "Automacao Browser/Playwright"
    triggers:
      - "playwright"
      - "browser automation"
      - "navegador automatico"
      - "MCP playwright"
      - "puppeteer"
      - "selenium"
      - "automacao de UI"
      - "robot de navegacao"
    suggested_structure:
      base:
        - "README.md"
        - "_decisions-log.md"
        - "selectors.md"
      subdirs:
        - "flows/"
        - "data-samples/"
        - "screenshots/"

  - code: C
    name: "Integracao API/MCP"
    triggers:
      - "MCP"
      - "integracao API"
      - "OAuth flow"
      - "endpoint"
      - "consumir API"
      - "vou testar webhook"
    suggested_structure:
      base:
        - "README.md"
        - "_decisions-log.md"
        - "endpoints.md"
        - "auth-flow.md"
        - "error-handling.md"
      subdirs:
        - "payloads/"

  - code: D
    name: "Processamento de dados"
    triggers:
      - "processar dados"
      - "PDF parsing"
      - "OCR"
      - "ETL"
      - "transformacao de dados"
      - "extracao de PDF"
      - "parsing de"
      - "conversao de formato"
    suggested_structure:
      base:
        - "README.md"
        - "_decisions-log.md"
        - "pipeline.md"
      subdirs:
        - "input-samples/"
        - "output-samples/"
        - "parsers/"

  - code: E
    name: "Validacao de fluxo UX"
    triggers:
      - "validar fluxo"
      - "comprovar UX"
      - "e2e test"
      - "happy path"
      - "fluxo de usuario"
      - "jornada do usuario"
    suggested_structure:
      base:
        - "README.md"
        - "_decisions-log.md"
        - "scenarios.md"
        - "personas.md"
        - "findings.md"
      subdirs:
        - "screenshots/"

  - code: F
    name: "AI/LLM (prompt engineering, RAG, eval)"
    triggers:
      - "testar prompt"
      - "validar RAG"
      - "eval de modelo"
      - "fine-tuning"
      - "embedding"
      - "prompt engineering"
      - "chain of thought"
      - "agente IA"
      - "tool calling"
      - "function calling"
    suggested_structure:
      base:
        - "README.md"
        - "_decisions-log.md"
        - "benchmarks.md"
        - "cost-analysis.md"
      subdirs:
        - "prompts/"
        - "eval-datasets/"
        - "outputs/"

  - code: G
    name: "Infra/Cloud (deploy, IaC, network)"
    triggers:
      - "validar deploy"
      - "testar Terraform"
      - "configurar K8s"
      - "VPC peering"
      - "infra como codigo"
      - "IaC"
      - "CloudFormation"
      - "Pulumi"
      - "configurar rede"
      - "DNS"
      - "load balancer"
    suggested_structure:
      base:
        - "README.md"
        - "_decisions-log.md"
        - "network-topology.md"
      subdirs:
        - "iac/"
        - "manifests/"
        - "deploy-logs/"

  - code: H
    name: "Pagamentos/Billing (Stripe, PIX, webhooks)"
    triggers:
      - "testar Stripe"
      - "validar webhook pagamento"
      - "fluxo de billing"
      - "subscription"
      - "checkout"
      - "PIX"
      - "boleto"
      - "PayPal"
      - "Adyen"
      - "MercadoPago"
    suggested_structure:
      base:
        - "README.md"
        - "_decisions-log.md"
        - "endpoints.md"
        - "retry-strategy.md"
        - "reconciliation.md"
      subdirs:
        - "payloads/"
        - "webhook-events/"

  - code: I
    name: "Mensageria/Notificacoes (email, push, SMS, WhatsApp)"
    triggers:
      - "testar email"
      - "validar push"
      - "Twilio"
      - "SendGrid"
      - "WhatsApp API"
      - "WhatsApp Business"
      - "Mailgun"
      - "Resend"
      - "Postmark"
      - "OneSignal"
      - "Firebase Cloud Messaging"
      - "FCM"
      - "notificacao"
      - "transactional email"
    suggested_structure:
      base:
        - "README.md"
        - "_decisions-log.md"
        - "provider-tests.md"
        - "deliverability.md"
      subdirs:
        - "templates/"
        - "delivery-logs/"

  - code: J
    name: "Auth/Identidade (SSO, OIDC, JWT, magic link)"
    triggers:
      - "fluxo de auth"
      - "OIDC"
      - "OAuth"
      - "JWT"
      - "magic link"
      - "SSO"
      - "social login"
      - "passwordless"
      - "Supabase Auth"
      - "Auth0"
      - "Clerk"
      - "Keycloak"
      - "WorkOS"
      - "Firebase Auth"
      - "MFA"
      - "2FA"
      - "TOTP"
      - "passkey"
      - "WebAuthn"
    suggested_structure:
      base:
        - "README.md"
        - "_decisions-log.md"
        - "provider-config.md"
      subdirs:
        - "flows/"
        - "tokens/"
        - "callback-tests/"

  - code: K
    name: "Realtime/Streaming (WebSocket, SSE, pub/sub)"
    triggers:
      - "WebSocket"
      - "Server-Sent Events"
      - "SSE"
      - "pub/sub"
      - "realtime"
      - "live update"
      - "Pusher"
      - "Ably"
      - "Supabase Realtime"
      - "Soketi"
      - "Kafka"
      - "Redis Streams"
      - "NATS"
      - "RabbitMQ"
      - "presence"
      - "channel"
      - "broadcast"
    suggested_structure:
      base:
        - "README.md"
        - "_decisions-log.md"
        - "reconnection-strategy.md"
        - "presence-model.md"
        - "throughput-tests.md"
      subdirs:
        - "connection-flows/"
        - "event-samples/"

  - code: L
    name: "Geracao/Publicacao de conteudo (PDF, video, audio, imagem)"
    triggers:
      - "gerar PDF"
      - "renderizar template"
      - "gerar imagem"
      - "TTS"
      - "text-to-speech"
      - "voice synthesis"
      - "video rendering"
      - "image generation"
      - "Puppeteer PDF"
      - "ReportLab"
      - "WeasyPrint"
      - "Playwright PDF"
      - "FFmpeg"
      - "DALL-E"
      - "Stable Diffusion"
      - "Midjourney"
      - "ElevenLabs"
      - "Whisper"
      - "Sora"
      - "Runway"
    suggested_structure:
      base:
        - "README.md"
        - "_decisions-log.md"
        - "rendering-pipeline.md"
        - "quality-checks.md"
      subdirs:
        - "templates/"
        - "samples-input/"
        - "samples-output/"

  - code: M
    name: "Freeform (generico)"
    triggers: []
    fallback: true
    suggested_structure:
      base:
        - "README.md"
        - "_decisions-log.md"
      subdirs: []
    notes: "Operador define resto da estrutura conforme necessidade. Sem sugestao adicional."
```

## Algoritmo de deteccao do arquetipo

Quando o operador roda `/empirical {descricao}`, o agente `empirical-bootstrap` executa:

```
1. Tokenizar a descricao narrativa do operador (lowercase, normalizar acentos)

2. Para cada arquetipo no catalogo (A-L, excluindo M fallback):
   - Para cada trigger do arquetipo:
     - Se trigger aparece na descricao tokenizada:
       - Incrementar score do arquetipo

3. Selecionar arquetipo com maior score
   - Se score > 0: arquetipo detectado
   - Se score == 0: aplicar arquetipo M (Freeform fallback)
   - Se empate: apresentar opcoes ao operador escolher

4. Detectar sub-topico (heuristica adicional):
   - Procurar substantivos especificos na descricao (linkedin, youtube, stripe, etc)
   - Se encontrado: usar como nome de sub-pasta (ex: 07-linkedin/)

5. Verificar engine canonica no briefing:
   - Ler briefing.md procurando "Engine" + nome canonical
   - Se encontrado: propor usar como nome do {tema}

6. Apresentar proposta ao operador (human-gate)
```

## Override pelo operador

Operador pode forcar um arquetipo especifico ao chamar o comando:

```bash
/empirical --archetype=F vou testar prompt do nosso chatbot
```

Util quando a descricao narrativa nao tem gatilhos canonicos claros mas o operador sabe o arquetipo correto.

## Extensibilidade futura

Operador pode adicionar arquetipos customizados em `{slug}-brain/metadata.yaml`:

```yaml
empirical_custom_archetypes:
  - code: X1
    name: "Meu arquetipo customizado"
    triggers:
      - "termo proprio 1"
      - "termo proprio 2"
    suggested_structure:
      base:
        - "custom-file.md"
      subdirs:
        - "custom-dir/"
```

Arquetipos customizados sao detectados ANTES dos canonicos (A-L) — operador pode sobrescrever comportamento padrao.

## Validacao

### Findings que `plugin-coherence-check` pode detectar

- `empirical_archetype_drift`: catalogo no schema diverge do `_core/EMPIRICAL_PROTOCOL.md`
- `empirical_archetype_missing_code`: codigo de arquetipo no header de um `core/{tema}/` nao existe no catalogo
- `empirical_archetype_inconsistent_structure`: estrutura real do `core/{tema}/` diverge significativamente da sugerida pelo arquetipo declarado

## Referencias

- `_core/EMPIRICAL_PROTOCOL.md` — protocolo formal
- `schemas/core/core-artifact-schema.md` — schema do header canonico (com campo `archetype`)
- `skills/empirical/SKILL.md` — comando `/empirical`
- `agents/transversal/empirical-bootstrap.md` — agente bootstrap

## Historico

| Versao | Data | Mudancas |
|--------|------|----------|
| 1.0.0 | 2026-05-28 | Schema introduzido em v1.13.0 (commit adicional). 13 arquetipos canonicos A-M. Algoritmo de deteccao via score-based trigger matching. Override `--archetype=` + customizacao por projeto via `metadata.yaml#empirico_custom_archetypes` (renomeado em v1.15.0 para `empirical_custom_archetypes`). |
| 1.1.0 | 2026-05-29 | Renomeacao canonica em v1.15.0: schema `empirico-archetype-schema` → `empirical-archetype-schema`. Campo `metadata.yaml#empirico_custom_archetypes` → `empirical_custom_archetypes`. Findings `empirico_*` → `empirical_*`. Aliases em portugues `/empirico` e `/canonizar` introduzidos em v1.15.0 como stubs de transicao. Identidade canonica em ingles conforme Convencao de Idioma do Plugin Nivel 1. |
| 1.2.0 | 2026-05-29 | v1.18.0: aliases em portugues `/empirico` e `/canonizar` removidos definitivamente. Comandos canonicos exclusivos: `/empirical` e `/canonize`. |
