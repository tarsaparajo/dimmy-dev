---
name: security-production-protocol
description: "Skill protocolar canonica (v1.45.0+) — protocolo de engenharia para materializar em producao a postura de seguranca de um projeto: identidade/authn/sessao (hashing, MFA, OIDC/passkeys, rotacao de sessao, account recovery seguro), superficie web e headers (CSP, CORS, CSRF, cookies, TLS, XSS), abuso/input/sandboxing (rate-limit, validacao, SSRF/injection, sandbox de input nao-confiavel e code-execution), segredos e supply-chain (secret manager, OIDC>chaves long-lived como REQUISITO, dependency/secret/SAST scanning, SLSA, branch protection como controle), e observabilidade de seguranca e resposta a incidente (audit logging, tamper-evidence, deteccao, resposta). Diferente dos protocolos irmaos harness/system-planes (agnosticos de framework), este PERMITE literais de padrao (headers, CSP directives, algoritmos de rate-limit, OIDC) com sintaxe exata resolvida em runtime via Context7. Consumida primariamente por briefing-security (enrich) e impl-backend/impl-executor (implementacao), secundariamente por impl-reviewer (fidelidade). NAO invocavel diretamente. Fronteira canonica com devops-production-protocol: security possui os REQUISITOS de hardening, devops possui a MECANICA do pipeline."
non_user_invocable: true
protocol_skill_role: internal_canonical_reference
substrate_status: cohesive_index
cohesive_set_id: cs-security-production-protocol
split_axis: parts
parts:
  - skills/security-production-protocol/parts/01-identidade-authn-e-sessao.md
  - skills/security-production-protocol/parts/02-superficie-web-e-headers.md
  - skills/security-production-protocol/parts/03-abuso-input-e-sandboxing.md
  - skills/security-production-protocol/parts/04-segredos-e-supply-chain.md
  - skills/security-production-protocol/parts/05-observabilidade-de-seguranca-e-resposta.md
reading_contract: cohesive_index_of_set
---

# Skill Protocolar — Security em Producao

**Tipo:** Skill protocolar interna, nao invocavel diretamente. Indice de conjunto coeso fragmentado por P19.
**Introduzida em:** v1.45.0.
**Consumidor primario:** `briefing-security` (no enrich — consome este protocolo para formular medidas P0/P1 acionaveis com repertorio de controle concreto por dominio) e `impl-backend` / `impl-executor` (implementacao — materializam os controles nas superficies sensiveis).
**Consumidores secundarios:** `impl-reviewer` (verifica que a implementacao materializa os controles canonizados — divergencia = `security_fidelity_gap`), `lens-16-risks` (modelagem — refina os controles como threats/mitigacoes).
**Companheiras:** `skills/security-domains/SKILL.md` (os 12 Security Domains canonicos que este protocolo instancia em controles concretos), `skills/harness-9-dimensions/SKILL.md` (Permission/Control internos), `skills/harness-integration-planes/SKILL.md` (fronteiras externas), `skills/devops-production-protocol/SKILL.md` (fronteira mecanica x hardening — ver §2).

> **Este arquivo e o INDICE de um conjunto coeso fragmentado por P19.** O conteudo vive em 5 fragmentos sob `skills/security-production-protocol/parts/`. Para consumir o protocolo completo, **ler o conjunto coeso inteiro** — leitura parcial e detectada como `partial_substrate_read` (severidade critica) pelos revisores. Cada parte abre com banner de fragmento.

---

## 1. Filosofia canonica

A **postura de seguranca** declarada em `core/security/` (os 12 Security Domains + threat model + invariantes + OWASP coverage) e a intencao; este protocolo e a **ponte para os controles concretos** que a materializam em producao. Entre a medida "prevenir prompt injection" e o codigo que a implementa ha um repertorio de tecnica — como sanitizar simetricamente todo texto nao-confiavel, onde por o guardrail antes do exec, qual header/CSP directive fecha a superficie — e esse repertorio vive aqui.

**A tese central:** *seguranca em producao e defesa em profundidade materializada, nao um checklist carimbado.* Um threat model perfeito atras de um header ausente, um segredo em log de CI, ou um filtro de propriedade esquecido num caminho de export e um sistema exposto. Este protocolo cobre o *como* de cada controle: authn/sessao, superficie web, abuso/input/sandbox, segredos/supply-chain, observabilidade de seguranca.

**Diferenca dos protocolos irmaos.** Como `devops-production-protocol` (e diferente de `harness`/`system-planes-production-protocol`, agnosticos de framework), este protocolo **PERMITE literais de padrao** — nomes de header (`Content-Security-Policy`, `Strict-Transport-Security`), diretivas de CSP, algoritmos de rate-limit (token bucket, sliding window), esquemas de authn (OIDC, WebAuthn/passkeys, argon2) — porque o controle de seguranca e inseparavel da tecnica que o implementa. A **sintaxe exata** (nome de metodo, chave de config, argumento) e resolvida em runtime via Context7 no ponto de uso.

Este protocolo e, por construcao, uma **LENTE DE RECOMENDACAO — nunca de imposicao**. Controles sao recomendacoes calibradas por custo do erro; o operador, a modelagem (Lente 16) e a superficie real decidem o que aplicar.

---

## 2. Invariantes deste protocolo

1. **Autocontido.** Doutrina propria e autossuficiente.
2. **Ponte de literais concretos (INVARIANTE CENTRAL).** PERMITE nomes de controle no nivel de padrao (headers, CSP, algoritmos, esquemas de authn). Conceitos duradouros pelo nome estavel; **sintaxe literal exata resolvida em runtime via Context7** — nunca cravada como verdade congelada.
3. **Sem codigo executavel completo.** A pratica em prosa, tabelas e shapes esqueleticos — nunca um arquivo pronto para copiar. O implementador resolve o literal em runtime.
4. **Recomendacoes calibradas por custo do erro.** Escolhas (session cookie vs token, CSP strict vs report-only, sandbox de processo vs de container) sao decisoes de engenharia com trade-off explicito.
5. **Enriquecimento aditivo.** Evolucoes acrescentam, nunca truncam.
6. **Vocabulario canonico dos dominios preservado.** Os 12 Security Domains mantem os nomes canonicos de `security-domains`. Este protocolo os INSTANCIA em controles de producao, nao os renomeia.
7. **Fronteira mecanica x hardening com devops (INVARIANTE DEFINIDORA).** `devops-production-protocol` possui a **MECANICA** da entrega (como o pipeline injeta config, como o OIDC federa, como o scan roda no CI, como a branch protection e configurada). Este protocolo possui os **REQUISITOS de hardening** — o que deve ser verdade: least-privilege da role de deploy, o que o dependency/secret/SAST scan deve exigir e bloquear, postura SLSA como controle, branch protection como controle de integridade. Os dois se referenciam; nenhum duplica o outro. Quando um controle de hardening tem mecanica de pipeline, este protocolo declara o REQUISITO e referencia a mecanica no `devops-production-protocol` parte 03/02.

---

## 3. Doutrina Context7 (resolucao de literais de controle em runtime)

Consequencia da Invariante 2: **os nomes concretos de header, biblioteca de authn, algoritmo de rate-limit e API de sanitizacao sao resolvidos pelos agentes consumidores no ponto de uso**, nunca cravados aqui.

- **`briefing-security`** cita o controle pelo padrao (`CSP restritiva`, `rate-limit por token bucket na borda`, `argon2 para password hashing`, `OIDC com PKCE`) e, quando a stack foi declarada, consulta Context7 para nomear a biblioteca/API atual.
- **`impl-backend`** e **`impl-executor`** resolvem os nomes concretos via Context7 no momento da escrita do codigo (a lib de authn decidida no Stack Gate, a sintaxe do header no framework escolhido).

> **Regra pratica:** escopo restrito por consulta (uma capacidade por query — ex.: "como configurar CSP restritiva com nonce no framework X", "como validar assinatura de webhook", "como configurar argon2id com parametros recomendados"). Registrar a consulta na evidencia do artefato.

---

## 4. Estrutura do conjunto coeso

| Parte | Arquivo | Conteudo | Dominios que instancia |
|-------|---------|----------|------------------------|
| 01 | `parts/01-identidade-authn-e-sessao.md` | Password hashing, MFA/step-up, OIDC/passkeys, ciclo de sessao (rotacao/revogacao/fixation), account recovery seguro, anti-brute-force/enumeration, federation | (2) Identity/AuthN/Session, (3) Authorization/Privilege |
| 02 | `parts/02-superficie-web-e-headers.md` | Security headers (CSP/HSTS), CORS, CSRF, cookies (SameSite/HttpOnly/Secure), TLS posture, XSS defenses, server/client boundary (RSC/server actions) | (5) Application/Transport Surface |
| 03 | `parts/03-abuso-input-e-sandboxing.md` | Rate-limit/quotas, validacao de input, SSRF/injection, sandbox de input nao-confiavel e code-execution, sandbox-before-guardrail, prompt injection simetrica | (6) Abuse/Rate-Limit/DoS, (9) Untrusted-Input/Code-Execution, (8) Agentic/LLM Security |
| 04 | `parts/04-segredos-e-supply-chain.md` | Secret management, OIDC>long-lived (REQUISITO), dependency/secret/SAST scanning como requisitos de CI, SLSA posture, branch protection como controle, tenancy/owner-isolation, RLS | (4) Secrets/Key Management, (1) Data Protection/Access Control |
| 05 | `parts/05-observabilidade-de-seguranca-e-resposta.md` | Audit logging tamper-evident, deteccao de anomalia, incident response, forensics, redaction (sem PII/segredo em log) | (12) Observability/Audit/Incident, (11) Privacy/Compliance |

---

## 5. Como e consumido (por agente)

### 5.1 Por `briefing-security` (enrich no briefing)
Le este protocolo integralmente (conjunto coeso — segue `parts[]`). Ao formular cada medida P0/P1 de um dominio aplicavel, usa o repertorio de controle deste protocolo para dar a medida densidade acionavel (o *como* concreto), consultando Context7 para os nomes atuais quando a stack foi declarada. Nao crava produto no `core/security/` — cita o controle pelo padrao + binding quando a stack esta declarada.

### 5.2 Por `impl-backend` e `impl-executor` (implementacao)
Quando a task toca superficie sensivel (auth, parsing de input externo, secrets, pagamentos, chamadas externas, upload) com `core/security/` canonizado, `impl-backend` inclui os `{domain}.md` aplicaveis + `_transversal-invariants.md` no contexto e referencia este protocolo para o repertorio de controle; `impl-executor` resolve os nomes concretos via Context7 e materializa os controles. A stack decidida no Stack Gate nunca e contradita.

### 5.3 Por `impl-reviewer` (fidelidade)
Verifica que a implementacao materializa os controles canonizados (headers presentes, rate-limit wired, segredos nao hardcoded, tenant_id propagado, input validado, audit spans) — divergencia sem ADR local = finding `security_fidelity_gap` (severidade `high`, exige ack).

---

## 6. Edges materializados

- **`derived_from`** — cada parte -> este indice (5 edges).
- **`sibling_of`** — cada parte <-> cada outra parte do mesmo split.
- **`cohesive_sets[cs-security-production-protocol]`** — entrada no indice de conjuntos coesos.
- **`consults_canonical`** (declarado pelos consumidores) — `briefing-security` / `impl-backend` / `impl-executor` / `impl-reviewer` -> esta skill (`consultation_kind: protocol_skill`).

Re-fragmentacao futura (adicionar parte) exige atualizar `must_read_together_with[]` em TODAS as parts + neste indice + tabela §4.

---

## 7. Referencias cruzadas

- **Skill companheira (taxonomia dos 12 dominios):** `skills/security-domains/SKILL.md`.
- **Fronteira mecanica x hardening:** `skills/devops-production-protocol/SKILL.md` (mecanica de pipeline/CI/secrets — este protocolo declara os requisitos, aquele a mecanica).
- **Skills companheiras (harness interno + planes externos):** `skills/harness-9-dimensions/SKILL.md`, `skills/harness-integration-planes/SKILL.md`.
- **Agentes consumidores:** `agents/briefing/briefing-security.md`, `agents/implementing/impl-backend.md`, `agents/implementing/impl-executor.md`, `agents/implementing/impl-reviewer.md`.
- **Lente consumidora:** `agents/modeling/wave-1/lens-16-risks.md`.
- **Doutrina MCP/Context7:** `_core/ARCHITECTURAL_PLAYBOOK/secoes/secao-09-mcps-fallbacks.md` §9.
