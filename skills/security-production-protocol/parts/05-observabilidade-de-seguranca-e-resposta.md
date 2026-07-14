---
parent: skills/security-production-protocol/SKILL.md
split_axis: parts
discriminator: 05-observabilidade-de-seguranca-e-resposta
must_read_together_with:
  - skills/security-production-protocol/SKILL.md
  - skills/security-production-protocol/parts/01-identidade-authn-e-sessao.md
  - skills/security-production-protocol/parts/02-superficie-web-e-headers.md
  - skills/security-production-protocol/parts/03-abuso-input-e-sandboxing.md
  - skills/security-production-protocol/parts/04-segredos-e-supply-chain.md
reading_contract: fragment_of_cohesive_set
---

> **FRAGMENTO do conjunto coeso `cs-security-production-protocol`.** Parte 05 de 5. Ler o indice + as 5 partes. Leitura parcial = `partial_substrate_read`.

# Parte 05 — Observabilidade de Seguranca e Resposta a Incidente

Instancia os dominios **(12) Observability, Audit & Incident Response** e parte de **(11) Privacy & Regulatory Compliance**.

## 1. Audit logging tamper-evident

- **Trilha de auditoria imutavel** e a prova de adulteracao (append-only, hash chain quando o risco pede) para eventos sensiveis (authn, autorizacao negada, mudanca de privilegio, acesso a dado restrito, operacao financeira, acao de agente irreversivel).
- **Sem segredo/PII em claro na trilha** (anti-padrao canonico: audit-com-segredo/PII) — redaction + hash, nunca dado cru. A trilha que protege nao pode vazar o que protege.

## 2. Deteccao de anomalia

- Sinais de abuso/fraude/intrusao (rate anomalo, geo impossivel, padrao de credential stuffing, spike de custo) alimentam alerta acionavel.
- Sampling aumentado para assinaturas adversariais (cruza harness observability + planes observability).

## 3. Incident response

- **Runbook por classe de incidente de seguranca** (vazamento de credencial, cross-tenant leak, RCE, DoW, comprometimento de dependencia) com passos de conteccao, erradicacao, recuperacao.
- **Rotacao de emergencia** de segredos/chaves como passo de runbook (cruza Parte 04).
- Postmortem sem culpa; incidente vira caso de regressao (golden de seguranca) e endurecimento de controle.

## 4. Forensics + retencao

- Retencao de logs suficiente para investigacao, respeitando limites de privacidade (Parte relacionada ao dominio 11 — retencao minima de PII).
- Integridade da evidencia (tamper-evidence) para permitir analise pos-incidente confiavel.

## 5. Privacy operations (dominio 11 — fronteira com compliance)

- **DSR flows** (Data Subject Requests — acesso/portabilidade/apagamento) operacionalizados com trilha de auditoria.
- **Consent enforcement** verificavel; **data residency** respeitada por jurisdicao; **minimizacao** de PII.
- **Fronteira com Governance:** o *como operar* privacy (DSR flow, redaction, retencao) e daqui; a *conformidade auditavel contra frameworks* (LGPD/GDPR/HIPAA/PCI-DSS/SOC2/ISO-27001) e modelada pela Lente 20 (Governance), que consome `core/security/privacy-compliance.md` + `_posture-decisions.md` (folding de compliance — v1.45.0+).

## 6. Rubber-stamp approval (anti-padrao transversal)

- Human-gate que existe mas o humano aprova tudo sem olhar (approval fatigue) e falso controle. Mitigacao: diff visivel + amostragem de auditoria + rotacao de revisores (cruza plane HITL + harness Control).

**Foresight (por dominio):** quando um incidente de seguranca acontece, quanto tempo ate detectar e ate conter? Existe evento sensivel (privilege change, payout, acesso a dado restrito) que NAO deixa trilha? A trilha de auditoria vaza PII/segredo em algum campo? Um DSR de apagamento realmente propaga a todas as copias?

> Para detalhamento na modelagem (Lente 17 — Observability + Lente 20 — Governance + Lente 12 — Integrations): os controles viram SLIs/alertas + evidencia de compliance; a stack de observabilidade de seguranca concreta resolvida pos-Stack Gate.
