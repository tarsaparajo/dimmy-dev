---
parent: skills/security-production-protocol/SKILL.md
split_axis: parts
discriminator: 03-abuso-input-e-sandboxing
must_read_together_with:
  - skills/security-production-protocol/SKILL.md
  - skills/security-production-protocol/parts/01-identidade-authn-e-sessao.md
  - skills/security-production-protocol/parts/02-superficie-web-e-headers.md
  - skills/security-production-protocol/parts/04-segredos-e-supply-chain.md
  - skills/security-production-protocol/parts/05-observabilidade-de-seguranca-e-resposta.md
reading_contract: fragment_of_cohesive_set
---

> **FRAGMENTO do conjunto coeso `cs-security-production-protocol`.** Parte 03 de 5. Ler o indice + as 5 partes. Leitura parcial = `partial_substrate_read`.

# Parte 03 — Abuso, Input e Sandboxing

Instancia os dominios **(6) Abuse, Rate-Limit, Fraud & Resource-DoS**, **(9) Untrusted-Input & Code-Execution** e **(8) Agentic & LLM Security**.

## 1. Rate-limit e quotas

- **Rate-limit na borda** (por IP/tenant/usuario/chave) com algoritmo apropriado (token bucket / sliding window — literal via Context7). **Rate-limit tambem no proprio agente** (anti-padrao canonico: limitar o usuario na borda mas o agente interno dispara operacoes caras sem teto).
- **Cost-cap como controle de seguranca** — teto de gasto como tripwire de abuso/Denial-of-Wallet, nao so FinOps (cruza dominio 12 e devops cost guardrails).
- **Protecao de valor economico** — mecanismos com valor (cupom, credito, indicacao, reembolso, payout, limite) protegidos contra loop/colusao/self-referral (cruza dominio 7 payments).

## 2. Validacao de input

- **Validacao de schema** na fronteira (tipo, tamanho, formato, range); rejeitar por default o que nao casa (deny-by-default). Server-authoritative — nunca confiar em validacao so no cliente.
- **SSRF** — allowlist de destinos de saida; bloquear metadata endpoints internos; validar URLs de webhook/fetch.
- **Injection** (SQL/NoSQL/command/template) — queries parametrizadas, ORM seguro, escaping contextual; nunca concatenar input em query/comando.

## 3. Untrusted-input e code-execution (dominio 9)

- **Sandbox-before-guardrail invertido** (anti-padrao) — NUNCA executar codigo/conteudo gerado/raspado/3rd-party ANTES do check determinista. AST/deny-list/sandbox ANTES da execucao.
- **Sandbox de execucao** (processo/container/microvm isolado, sem rede/fs por default) para code-execution nao-confiavel; deserializacao segura (nunca desserializar formato inseguro de fonte nao-confiavel).
- **Parsing de input externo** (scraping, upload, documento de terceiro) tratado como hostil: limites de tamanho/profundidade, timeouts, quarentena.

## 4. Agentic & LLM security (dominio 8, condicional)

- **Prompt injection simetrica** (anti-padrao: sanitizar input do usuario mas confiar em conteudo raspado/RAG/documento) — TODO texto nao-confiavel tratado simetricamente como hostil, venha de onde vier.
- **Lethal trifecta quebrada** — dado sensivel + saida externa + execucao nao-auditada NUNCA coincidem sem gate (cruza harness Permission/Control + planes Action/HITL).
- **Tool use com permission no ponto de invocacao** — a acao proposta pelo agente e validada contra contrato + politica de permissao antes de executar (cruza plane Action via Protocols); acao irreversivel exige human-gate.

**Foresight (por dominio):** qual a operacao MAIS CARA que um ator nao-autenticado/gratuito pode disparar? Onde texto nao-confiavel chega a um LLM/eval/exec/query? Qual acao irreversivel um agente/usuario pode tomar sem human-gate? Coexistem dado sensivel + saida externa + execucao nao-auditada em algum caminho?

> Para detalhamento na modelagem (Lente 16 — Risks + Lente 21 — Harness): os controles viram threats + guardrails; a stack de sandbox/rate-limit concreta resolvida pos-Stack Gate.
