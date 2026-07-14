---
parent: skills/security-production-protocol/SKILL.md
split_axis: parts
discriminator: 01-identidade-authn-e-sessao
must_read_together_with:
  - skills/security-production-protocol/SKILL.md
  - skills/security-production-protocol/parts/02-superficie-web-e-headers.md
  - skills/security-production-protocol/parts/03-abuso-input-e-sandboxing.md
  - skills/security-production-protocol/parts/04-segredos-e-supply-chain.md
  - skills/security-production-protocol/parts/05-observabilidade-de-seguranca-e-resposta.md
reading_contract: fragment_of_cohesive_set
---

> **FRAGMENTO do conjunto coeso `cs-security-production-protocol`.** Parte 01 de 5. Ler o indice + as 5 partes. Leitura parcial = `partial_substrate_read`.

# Parte 01 — Identidade, AuthN e Sessao

Instancia os dominios **(2) Identity, AuthN & Session** e parte de **(3) Authorization & Privilege**.

## 1. Authentication

- **Password hashing forte** — argon2id (default recomendado) ou bcrypt com cost calibrado; nunca hash rapido (MD5/SHA sem KDF). Parametros resolvidos via Context7 conforme a lib.
- **Passwordless / magic-link** — token de uso unico, expiracao curta, ligado ao device/sessao quando possivel.
- **OAuth / OIDC** — fluxo com PKCE para clientes publicos; validacao de `state`/`nonce`; verificacao de assertion/claims.
- **WebAuthn / passkeys** — quando a superficie e o apetite pedem authn resistente a phishing.
- **Fronteira com plataforma:** authn gerenciado (managed IdP, RLS-style do PaaS) vs own-auth e uma decisao de postura (S2 do pre-gate) — este protocolo cobre os controles independente de onde o authn roda.

## 2. MFA e step-up

- **Segundo fator** proporcional ao risco; **step-up auth** para operacoes sensiveis (mudanca de credencial, payout, acesso a dado restrito).
- **MFA nao-bypassavel no recovery** — a recuperacao de conta preserva a forca do MFA (anti-padrao canonico: recovery que pula o segundo fator).

## 3. Session management

- **Rotacao de token na elevacao de privilegio** — regenerar id de sessao na mudanca de nivel (anti-fixation).
- **Revogacao efetiva** — logout/server-side invalidation que realmente invalida (incluindo refresh tokens e sessoes mobile/API); apos troca de senha, nenhum token antigo continua valido em nenhum caminho.
- **Expiracao + idle timeout** calibrados por risco.
- **Cookies de sessao** — atributos de seguranca cobertos na Parte 02 (SameSite/HttpOnly/Secure).

## 4. Account recovery seguro

- Fluxo de reset com **token de uso unico + expiracao + anti-enumeracao** (resposta/timing uniformes para conta existente vs inexistente).
- Recovery nunca vira backdoor de autenticacao (anti-padrao: fluxo de convite/impersonation que autentica sem os controles do login).

## 5. Anti-brute-force e anti-enumeration

- **Rate-limit de login** + lockout progressivo + CAPTCHA adaptativo (cruza Parte 03 abuse/rate-limit).
- **Respostas e timings uniformes** para nao revelar existencia de conta (mensagem, status code, timing).

## 6. Federation / SSO

- SAML/OIDC/SCIM com validacao de assertion e mapeamento de claims; provisioning/deprovisioning consistente.

## 7. Requisitos de hardening (fronteira com devops)

- A **role de deploy / service account** que a app usa segue least-privilege (dominio 3) — o REQUISITO e daqui; a MECANICA de como o pipeline assume a role (OIDC federation) esta no `devops-production-protocol` parte 03. Cross-referenciado.

**Foresight (por dominio):** qual fluxo de recovery/convite/impersonation poderia autenticar sem os controles do login? Apos logout/troca de senha, qual token/sessao ainda continua valido em algum caminho (mobile, API key, refresh)? Onde a resposta do sistema revela se uma conta existe?

> Para detalhamento na modelagem (Lente 16 — Risks + Lente 28 — Privacy): os controles viram threats declarados com mitigacao; a stack de authn concreta e resolvida pos-Stack Gate.
