---
description: "Inicia sessao de prova empirica em core/{tema}/ — detecta arquetipo (A-M) a partir da descricao narrativa, propoe estrutura recomendada, cria arquivos com headers canonicos. Modo --status mostra estado de todos artefatos core/ (pre-canonical + canonized). Subcomando opcional --archetype= para forcar arquetipo. Reduz carga cognitiva para o operador organizar provas empiricas validadas antes de canonizar no briefing via /canonize."
argument-hint: "<descricao narrativa> | --status | --archetype=<code> <descricao> | --dry-run <descricao>"
non_user_invocable: false
protocol_skill_role: public_invocable
allowed-tools: [Read, Write, Edit, Glob, Grep, Bash]
---

# /empirical — Bootstrap de Prova Empirica em core/

> **Historico de renomeacao:** este comando se chamava `/empirico` em v1.13.0–v1.14.0. Foi renomeado para `/empirical` em v1.15.0 para conformar com a Convencao de Idioma do Plugin (Nivel 1 — identificadores tecnicos em ingles, declarada em `_core/PLUGIN_BRIEFING/parts/01-fundacao.md`). O nome `/empirico` foi mantido como stub de transicao em v1.15.0 e **removido definitivamente em v1.18.0**. Use apenas `/empirical`.

## Contexto

Operador quer iniciar uma sessao de prova empirica organizada em `{repo-root}/core/{tema}/`. Hoje (v1.8.0+) operador pode criar artefatos `core/` conversando livremente com o chat, mas falta:

1. **Vocabulario canonico** que o chat reconhece imediatamente
2. **Sugestao de estrutura** por arquetipo de prova
3. **Reducao de carga cognitiva** (operador descreve narrativamente, plugin organiza)

Este comando preenche o gap. **NAO substitui** a criacao livre — apenas oferece caminho sistematizado quando o operador quer organizacao.

## Argumentos

### Forma 1 — Bootstrap normal

```bash
/empirical {descricao narrativa em portugues}
```

Exemplos:

```bash
/empirical vou testar raspagem de email do linkedin com playwright
/empirical precisamos validar essa integracao MCP do google calendar
/empirical vou testar processamento de PDF com OCR
/empirical quero validar fluxo de pagamento Stripe + webhook
/empirical vou validar prompt template + RAG no Claude
/empirical testar deploy Terraform da nova VPC peering
/empirical testar fluxo de magic link com Supabase Auth
/empirical validar conexao WebSocket realtime do chat
/empirical testar geracao de PDF com Puppeteer
```

### Forma 2 — Status

```bash
/empirical --status
```

Mostra tabela com estado de todos artefatos `core/`:

- Canonized (com drift se aplicavel)
- Pre-canonical (com idade + alertas se > 14 dias)
- Silenciados (`silence_canonization_alert: true`)
- Com prazo estendido (`canonization_alert_extended_until: {data}`)

### Forma 3 — Forcar arquetipo

```bash
/empirical --archetype=F vou testar o nosso chatbot
```

Util quando descricao narrativa nao tem gatilhos canonicos claros mas operador sabe o arquetipo correto. Codigos disponiveis: A, B, C, D, E, F, G, H, I, J, K, L, M (ver catalogo em `_core/EMPIRICAL_PROTOCOL.md#catalogo-de-arquetipos-canonicos-a-m`).

### Forma 4 — Dry-run

```bash
/empirical --dry-run vou testar raspagem
```

Mostra proposta sem criar arquivos. Util para preview.

## Comportamento

1. **Detecta arquetipo** (A-M) via score-based trigger matching contra o catalogo de 13 arquetipos
2. **Detecta sub-topico** (linkedin, stripe, supabase, etc) via heuristica de substantivos especificos
3. **Verifica engine canonica no briefing** — se ja existe engine canonical relevante, propoe usar esse nome para `{tema}`
4. **Apresenta proposta de estrutura ao operador** (human-gate explicito):
   - Arquetipo detectado + nome
   - Sub-topico detectado
   - Engine canonical no briefing (se encontrado)
   - Nome do tema proposto
   - Arvore de arquivos/pastas a criar
   - Convencoes recomendadas
5. **Apos confirmacao do operador**, cria arquivos via `Write` (hook PostToolUse injeta header canonico automaticamente)
6. **Confirma e indica proximos passos** — destaca que para canonizar depois basta rodar `/canonize {tema}`

## Catalogo de arquetipos canonicos (13)

| Codigo | Nome | Exemplos de gatilho |
|--------|------|---------------------|
| A | Raspagem/Scraping | "raspagem", "scraping", "extrair de" |
| B | Browser/Playwright | "playwright", "puppeteer", "browser automation" |
| C | API/MCP | "MCP", "integracao API", "OAuth" |
| D | Processamento de dados | "PDF parsing", "OCR", "ETL" |
| E | Validacao UX | "validar fluxo", "e2e", "jornada do usuario" |
| F | AI/LLM | "testar prompt", "RAG", "eval de modelo" |
| G | Infra/Cloud | "Terraform", "K8s", "VPC peering" |
| H | Pagamentos | "Stripe", "PIX", "webhook pagamento" |
| I | Mensageria | "email", "Twilio", "WhatsApp", "push notification" |
| J | Auth/Identidade | "OIDC", "JWT", "magic link", "Auth0", "Clerk" |
| K | Realtime/Streaming | "WebSocket", "SSE", "pub/sub", "Kafka" |
| L | Geracao de conteudo | "gerar PDF", "TTS", "DALL-E", "FFmpeg" |
| M | Freeform | (fallback — nenhum gatilho especifico) |

Detalhes completos em `_core/EMPIRICAL_PROTOCOL.md`.

## Estado pre-canonical

Apos `/empirical`, artefatos ficam com `pointed_from_briefing: false` (pre-canonical). Operador pode:

- **Iterar livremente** — editar arquivos durante validacao empirica. Hook atualiza `last_updated_at` automaticamente.
- **Canonizar quando quiser** — rodar `/canonize {tema}` (ou `/canonize {tema}/{artefato.md}`) para apontar no briefing.
- **NAO ha pressao de tempo** — operador canoniza no ritmo que quiser.

**Defaults canonicos de aviso de tempo:**

| Idade | Estado |
|-------|--------|
| 0-13 dias | sem aviso |
| 14+ dias | aviso em `/empirical --status` |
| 30+ dias | aviso elevado |

**Como silenciar aviso:**

```yaml
# No header do artefato:
silence_canonization_alert: true        # permanente
silence_canonization_reason: "..."      # justificativa
```

OU

```yaml
# No header do artefato:
canonization_alert_extended_until: "2026-07-15"   # temporal
canonization_extension_reason: "..."              # justificativa
```

## Instrucoes

1. **Acionar agente `empirical-bootstrap`** com:
   - Argumento integral capturado do `/empirical {args}`
   - Flag `--status` se presente
   - Flag `--archetype={code}` se presente
   - Flag `--dry-run` se presente

2. **Agente executa fluxo completo**: brain root resolution + interpretacao + deteccao de arquetipo + proposta + human-gate + criacao de arquivos.

3. **Retornar saida estruturada do agente** ao operador, incluindo proximos passos.

## Pre-condicoes

- Projeto inicializado (`/init` rodado)
- `{slug}-brain/briefing/briefing.md` existe (mesmo que vazio)
- `metadata.yaml` resolvivel
- Track ativa = trunk (artefatos `core/` nao sao versionados por branch)

> **Nota (v1.69.0+, Canonize 360).** A v1.69.0 tornou track-aware a **canonizacao** de substratos `core/` — o `/canonize` grava o bloco "Apontamento Canonico" no briefing da track ativa (ver `skills/canonize/SKILL.md` + `_core/ACTIVE_TRACK_RESOLUTION.md` §4.8.1). O **bootstrap** coberto por este arquivo permanece **trunk-only**: a pre-condicao acima esta inalterada. O que se tornou track-aware foi o apontamento dos substratos, nao a criacao deles.

## Comando canonico unico (v1.18.0+)

`/empirical` e o **unico** comando canonico. Alias em portugues `/empirico` foi introduzido em v1.15.0 como stub de transicao e **removido definitivamente em v1.18.0** — invocacoes a `/empirico` retornam comando desconhecido.

```bash
# Forma canonica unica:
/empirical vou testar raspagem
```

## Referencias

- `_core/EMPIRICAL_PROTOCOL.md` — protocolo formal
- `_core/CORE_FOLDER_PROTOCOL.md` — protocolo base v1.8.0
- `agents/transversal/empirical-bootstrap.md` — agente executor
- `schemas/core/empirical-archetype-schema.md` — catalogo de arquetipos
- `schemas/core/core-artifact-schema.md` — schema do header canonico
- `skills/canonize/SKILL.md` — comando complementar para canonizar
- `hooks/brain_reverse_link_hook.py` — injecao automatica de header
