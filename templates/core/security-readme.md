# Security — {project_name}

> **Materializado por:** `briefing-security` ({list_only_mode | enrich_mode}).
> **Skill protocolar canonica fonte:** `security-domains`.
> **Briefing fonte:** v{briefing_version}.
> **Estado:** pre-canonical (`pointed_from_briefing: false`).
> **Data:** {timestamp}.

## Proposito

Esta pasta consolida a **postura de seguranca transversal** do projeto sob a otica de um **senior cybersecurity foresight** — destila do fundamental ao foresight: dos controles que o briefing ja declara (`declared`) ate as ameacas que um arquiteto de seguranca senior anteciparia mesmo sem mencao explicita (`foresight`).

O objetivo nao e produzir um checklist generico, mas mapear a superficie de ataque **deste projeto especifico**: o que ele expoe, contra quem se defende, e quais controles fecham a lacuna entre o estado descrito no briefing e o estado defensavel. Lacunas de foresight **nunca sao silenciadas** — sao materializadas como medidas `foresight` com prioridade explicita (P0/P1/P2) para que a modelagem decida conscientemente absorver ou diferir.

## Arquetipo de ameaca

**Arquetipo:** {archetype}.

Os **2 maiores riscos** deste projeto, derivados do arquetipo:

1. **{top_risk_1}** — {1-2 linhas de contexto}.
2. **{top_risk_2}** — {1-2 linhas de contexto}.

## Indice

### Globais (sempre presentes)

| Doc | Tema |
|-----|------|
| `_threat-model.md` | Modelo de ameaca do projeto — atores, superficies, trust boundaries, fluxos sensiveis |
| `_transversal-invariants.md` | Invariantes de seguranca que atravessam todos os dominios (least privilege, defense in depth, fail-closed, secrets nunca em claro, tenant isolation) |
| `_owasp-coverage.md` | Cobertura OWASP aplicavel (Top 10 web / API / LLM, conforme arquetipo) mapeada aos dominios |

### Dominios tematicos aplicaveis

| Doc | Dominio | Status |
|-----|---------|--------|
| `{domain_id_1}.md` | {domain_name_1} | {status_1} |
| `{domain_id_2}.md` | {domain_name_2} | {status_2} |
| ... | ... | ... |

## Dominios aplicaveis / nao-aplicaveis

| Dominio | Status | Justificativa |
|---------|--------|---------------|
| {domain_name_1} | aplicavel | {justificativa} |
| {domain_name_x} | nao-aplicavel | {justificativa} |

## Lentes consumidoras

| Lente | Papel |
|-------|-------|
| **Lente 16 (Security)** | **consumidora primaria** — absorve esta pasta integralmente quando canonizada |
| Lente 28 (Privacy) | dados pessoais, retencao, minimizacao, fronteiras de PII |
| Lente 20 (Auth) | autenticacao, autorizacao, sessao, gestao de identidade |
| Lente 17 (Observability) | trilha de auditoria, deteccao, alertas de seguranca |
| Lente 12 (Integrations) | superficie de terceiros, segredos de integracao, fronteiras de confianca externas |
| Lente 14 (Coupling) | blast radius, isolamento de falha, propagacao de comprometimento |
| Lente 23 (Platform) | hardening de infra, rede, politica de plataforma |
| Lente 21 (Harness) | seguranca de componentes agenticos — lethal trifecta, prompt injection, tool permission |
| Lente 05b (Data) | classificacao de dados, criptografia at-rest/in-transit, fronteiras de armazenamento |

## Relacao com core/harness/ e core/system-planes/

Esta pasta consome como **insumos**:

- **`core/harness/`** — quando o projeto tem componentes agenticos, as 9 Harness Dimensions definem superficies de ataque IA-especificas (prompt injection, tool abuse, lethal trifecta) que esta pasta materializa como dominio `agentic-security`.
- **`core/system-planes/`** — os 14 Integration Planes definem fronteiras funcionais; cada trust boundary entre planes vira superficie analisada aqui. Failure modes cross-plane que tem vetor de seguranca sao referenciados pelos dominios aplicaveis.

A seguranca **nao duplica** esses artefatos — referencia-os e adiciona a camada adversarial de foresight sobre as fronteiras que eles ja descrevem.

## Canonizacao

Esta pasta nasce **pre-canonical** (`pointed_from_briefing: false`). Para canonizar: rodar `/canonize core/security/` quando os dominios estiverem estabilizados — a partir dai a **Lente 16 (Security)** a consome como verdade empirica para a modelagem.

**Doutrina foresight-gap-nao-silenciado:** medidas marcadas `foresight` representam lacunas que o briefing nao cobre mas que um cybersec senior anteciparia. Elas **permanecem visiveis** ate que a modelagem (Lente 16) decida explicitamente absorve-las ou diferi-las — nunca sao apagadas silenciosamente por estarem fora do escopo declarado.
