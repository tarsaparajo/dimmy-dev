---
name: security
description: Security Posture Designer (v1.27.0+; 360 em v1.45.0+) — analise de cybersecurity foresight senior que le TODO briefing/ + TODO core/ (incluindo core/harness/, core/system-planes/, core/architecture-vision/ e core/devops/ como insumos) e mapeia o maximo de medidas de seguranca (fundamental -> foresight) do projeto, materializando core/security/. Faz pre-gate leve de postura S1-S3 (nao-bloqueante) + stack bindings + consome security-production-protocol para densidade acionavel. Passada adversarial final da familia transversal. Aciona briefing-security com modos list ou enrich. Suporta --domain=<id> para enriquecimento seletivo, refresh para re-leitura idempotente, e sugere /canonize core/security/ quando estabilizado.
argument-hint: "<list | enrich | enrich --domain=<id> | refresh> + observacoes inline opcionais"
non_user_invocable: false
protocol_skill_role: public_invocable
---

# /security — Security Posture Designer

## Contexto

O operador quer materializar, listar ou enriquecer a **postura de seguranca transversal** do projeto — uma analise de **cybersecurity foresight senior** que mapeia o maximo de medidas de seguranca (do fundamental ao foresight) que atravessam o sistema inteiro. Materializacao vai para `core/security/` no repo root, separado do briefing. Quando estabilizado, pode ser canonizado via `/canonize core/security/` ganhando sincronia bilateral com o briefing.

Visao **complementar** aos demais membros da familia transversal (`/harness`, `/system-planes`, `/data-vision`, `/devops`): `/security` cobre a **POSTURA DE SEGURANCA ACIONAVEL TRANSVERSAL** que atravessa todos + a app web. Roda **por ultimo** na cadeia `/harness -> /system-planes -> /data-vision -> /devops -> /security` (passada adversarial final). Por design, `/security` le `core/harness/` (Permission/Control), `core/system-planes/` (Edge/Identity/Action/HITL/Cross-Cutting) e `core/devops/` (desenho de entrega) como **insumos** — destila a postura de seguranca a partir das fronteiras e dimensoes ja materializadas, sem duplica-las.

## Instrucoes

1. Acionar o agente `briefing-security`.
2. Interpretar argumentos:
   - **`list`** (sem argumentos extras): materializa apenas o que o briefing efetivamente descreve sobre seguranca — sem foresight, sem anti-padroes. Dominios nao-tocados pelo briefing sao flagged com justificativa.
   - **`enrich`**: materializa **estrutura completa** com:
     - Dominios aplicaveis avaliados (ativos + nao-aplicaveis com justificativa).
     - **Threat model** do projeto (assets, actors, attack surface, trust boundaries).
     - **Invariantes transversais** de seguranca que atravessam harness + planes + app.
     - **Cobertura OWASP** (Top 10 web + LLM Top 10 + API Top 10 conforme aplicavel).
     - **Medidas densas** por dominio, cada uma marcada `[declarado|foresight, P0/P1/P2]`.
     - **Anti-padroes** de seguranca possiveis neste projeto.
     - **Foresight cirurgico** — gaps fundamentais nao-cravados no briefing, nunca silenciados.
   - **`enrich --domain=<id>`**: enriquecimento seletivo apenas de um dominio (data-protection-access-control, identity-auth-session, authorization-privilege, secrets-key-management, application-transport-surface, abuse-rate-limit-fraud-dos, payments-financial-integrity, agentic-llm-security, untrusted-input-code-execution, infrastructure-network-resilience, privacy-compliance, observability-audit-incident).
   - **`refresh`**: re-leitura do briefing + core/ + diff com `core/security/` existente. Atualiza apenas o que mudou, com human-gate em duas etapas. Nunca destroi customizacoes humanas.
3. O agente sempre:
   - Faz **Sistematizacao Preview** ao operador antes de gravar (human-gate bloqueante).
   - Aplica **densidade tecnica + verbosidade minima** — cada medida em 1-3 linhas contextualizada ao projeto.
   - Le `skills/security-domains/SKILL.md` (protocolar) como fonte da verdade taxonomica.
   - Le **TODO `core/`** (incluindo `core/harness/` e `core/system-planes/` como insumos) + **TODO `briefing/`** para compreender o projeto.
   - Marca cada medida `[declarado|foresight, P0/P1/P2]` — distingue o que o briefing cravou do que e foresight do agente.
   - **NAO silencia gaps de foresight P0** nao-cravados no briefing — eles sao a entrega de maior valor.
4. Apos materializacao:
   - Aciona `/brain-map rebuild`.
   - **NAO** canoniza automaticamente. Sugere `/canonize core/security/`.

## Comandos de exemplo

```
/security list                                    # listar apenas o que o briefing descreve sobre seguranca
/security enrich                                  # threat model + invariantes + OWASP + medidas densas + anti-padroes + foresight
/security enrich --domain=secrets-key-management  # enriquecer apenas o dominio de secrets/key management
/security refresh                                 # re-leitura idempotente com diff + human-gate
```

## Pre-condicoes

- Briefing existe e foi minimamente populado.
- **Recomendado rodar APOS `/harness`, `/system-planes`, `/data-vision` e `/devops`** — `/security` os consome como insumos (Permission/Control do harness; Edge/Identity/Action/HITL/Cross-Cutting dos planes; classes de dado do data-vision; postura de entrega do devops — a passada adversarial cobre o desenho de entrega). Roda **por ultimo** na familia transversal (`/harness -> /system-planes -> /data-vision -> /devops -> /security`).
- Recomendado rodar **ANTES de `/readiness`/modelagem**.
- `metadata.yaml#active_track` resolvivel.
- Em modo `refresh`: `core/security/` deve existir previamente.

## Pos-condicoes

- Pasta `{repo-root}/core/security/` materializada com estrutura canonica **FLAT** (sem subpastas, exceto subpasta opcional `domains/{id}/` quando dominio muito denso):
  - `README.md` (visao geral + dominios aplicaveis + arquetipo de postura).
  - 3 docs globais (+ 1 opcional em enrich):
    - `_posture-decisions.md` (v1.45.0+, so em enrich — registro do pre-gate leve S1-S3: jurisdicoes/regimes, authn, apetite de risco).
    - `_threat-model.md` (assets, actors, attack surface, trust boundaries).
    - `_transversal-invariants.md` (invariantes de seguranca que atravessam harness + planes + app).
    - `_owasp-coverage.md` (Top 10 web + LLM + API conforme aplicavel).
  - 1 doc tematico por dominio aplicavel: `{domain}.md` (medidas densas marcadas `[declarado|foresight, P0/P1/P2]`).
  - Subpasta opcional `domains/{id}/` apenas quando um dominio for muito denso.
- Grafo materializado atualizado via `/brain-map rebuild`.
- `metadata.yaml` last_activity_at atualizado.

## Distincao canonica vs /harness e /system-planes

| Aspecto | `/harness` | `/system-planes` | `/security` |
|---------|-----------|------------------|-------------|
| Foco | Dimensoes internas de UM agente | Fronteiras externas do SISTEMA | Postura de seguranca ACIONAVEL TRANSVERSAL |
| Catalogo canonico | 9 Harness Dimensions | 14 Integration Planes | 12 Security Domains |
| Unidade de materializacao | `core/harness/agents/{id}/` | `core/system-planes/planes/{id}/` | `core/security/{domain}.md` |
| Skill protocolar | `harness-9-dimensions` | `harness-integration-planes` | `security-domains` |
| Consome | — | — | `core/harness/` + `core/system-planes/` como insumos |
| Lente 1a consumidora | 21 (Harness) | 22+ (Systems) | 16 (Risks) |
| Posicao no pipeline | pos-briefing | pos-briefing | pos-harness+system-planes pre-readiness |

## Posicao no pipeline

```
… /harness -> /system-planes -> /data-vision -> /devops -> /security -> /readiness -> modelagem
```

Posicao **soft** (recomendado, **nao-bloqueante**). `/readiness` emite o finding `security_posture_not_materialized` com severidade **medium** quando `core/security/` esta ausente — sinaliza, mas nao trava a transicao.

## Referencias

- Agente acionado: `agents/briefing/briefing-security.md`.
- Skill protocolar canonica (fonte da verdade taxonomica): `skills/security-domains/SKILL.md`.
- Skill protocolar de producao (v1.45.0+, repertorio de controles concretos): `skills/security-production-protocol/SKILL.md`.
- Skills irmas (familia transversal): `skills/harness/SKILL.md` + `skills/system-planes/SKILL.md` + `skills/devops/SKILL.md`.
- Skill irma (canonizacao): `skills/canonize/SKILL.md`.
- Lente consumidora primaria: Lente 16 (Risks). Tambem consumida por Lentes 28 (Privacy), 20, 17 (Observability), 12 (Integrations), 14 (Coupling), 23 (Platform), 21 (Harness).

ARGUMENTS: $ARGUMENTS
