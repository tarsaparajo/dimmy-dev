---
parent: skills/security-production-protocol/SKILL.md
split_axis: parts
discriminator: 02-superficie-web-e-headers
must_read_together_with:
  - skills/security-production-protocol/SKILL.md
  - skills/security-production-protocol/parts/01-identidade-authn-e-sessao.md
  - skills/security-production-protocol/parts/03-abuso-input-e-sandboxing.md
  - skills/security-production-protocol/parts/04-segredos-e-supply-chain.md
  - skills/security-production-protocol/parts/05-observabilidade-de-seguranca-e-resposta.md
reading_contract: fragment_of_cohesive_set
---

> **FRAGMENTO do conjunto coeso `cs-security-production-protocol`.** Parte 02 de 5. Ler o indice + as 5 partes. Leitura parcial = `partial_substrate_read`.

# Parte 02 — Superficie Web e Headers

Instancia o dominio **(5) Application & Transport Surface**.

## 1. Security headers

- **Content-Security-Policy (CSP)** — restritiva por padrao; preferir nonce/hash a `unsafe-inline`; `report-only` primeiro para calibrar, depois enforce. A directiva exata via Context7 conforme o framework.
- **Strict-Transport-Security (HSTS)** — com `includeSubDomains` + preload quando aplicavel.
- **X-Content-Type-Options: nosniff**, **X-Frame-Options / frame-ancestors** (anti-clickjacking), **Referrer-Policy**, **Permissions-Policy**.

## 2. CORS

- Allowlist explicita de origens (nunca `*` com credenciais); metodos e headers minimos; `Access-Control-Allow-Credentials` so quando necessario e nunca com origem curinga.

## 3. CSRF

- Token anti-CSRF (double-submit ou synchronizer) para operacoes que mutam estado via cookie de sessao; SameSite como defesa complementar, nao unica.

## 4. Cookies

- **SameSite** (Lax/Strict conforme o fluxo), **HttpOnly** (fora do alcance de JS), **Secure** (so HTTPS), escopo de path/domain minimo, prefixos `__Host-`/`__Secure-` quando aplicavel.

## 5. TLS posture

- TLS 1.2+ ponta a ponta; redirect HTTP->HTTPS; mTLS interno quando o modelo pede (cruza dominio 1/10). Certificados gerenciados/rotacionados (a MECANICA de provisionamento via IaC esta no `devops-production-protocol` parte 02; o REQUISITO de TLS e daqui).

## 6. XSS defenses

- Output encoding contextual; evitar `dangerouslySetInnerHTML`/`v-html` sem sanitizacao; sanitizar HTML de terceiros com allowlist; CSP como defesa em profundidade (nao substitui encoding).

## 7. Server/client boundary (frameworks modernos)

- **Fronteira server/client tratada como fronteira de seguranca** — logica sensivel e segredos vivem so no lado server (server actions / RSC / API routes / middleware); nunca no bundle do cliente (anti-padrao canonico: secrets-in-client-bundle). Auditoria de bundle para detectar vazamento de segredo/logica.
- Server actions validam autorizacao no servidor (nunca confiam no que o cliente enviou); o `owner_id` deriva do token, nunca do corpo (cruza Parte 04, dominio 1).

**Foresight (por dominio):** qual regra de negocio sensivel ou validacao critica vive APENAS no frontend/cliente? Qual segredo poderia acabar no bundle do cliente por algum caminho (env exposta, import errado)? A CSP permite algum vetor de injecao (inline, eval, origem ampla)?

> Para detalhamento na modelagem (Lente 16 — Risks + Lente 12 — Integrations): os controles de superficie viram threats; a stack web concreta (framework, header middleware) resolvida pos-Stack Gate.
