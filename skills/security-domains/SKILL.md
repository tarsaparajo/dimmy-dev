---
name: security-domains
description: "Skill protocolar canonica dos 12 Security Domains + 3 frameworks transversais que estruturam a postura de seguranca de um projeto. Consumida por briefing-security, lens-16-risks, lens-28-privacy, lens-20-governance, wave/spec-reviewers. NAO invocavel diretamente. Preserva: 12 dominios applicability-gated, escalas P0/P1/P2 + status declarado/foresight, anti-padroes, foresight prompts, doutrina foresight-gap-nao-silenciado. v1.68.0+ carrega a fronteira canonica com /compliance (a obrigacao) — o Domain 11 e re-escopado para a mecanica de protecao e consome core/compliance/ quando existe."
non_user_invocable: true
protocol_skill_role: internal_canonical_reference
---

# Skill Protocolar — 12 Security Domains

**Tipo:** Skill protocolar interna, nao invocavel diretamente.
**Consumidores primarios:** `briefing-security` (agente de briefing da feature `/security`), `lens-16-risks` (lente de modelagem — Onda 1).
**Consumidores secundarios:** `lens-28-privacy`, `lens-20-governance`, `lens-17-observability`, `lens-12-integrations`, `lens-14-coupling`, `lens-23-platform`, `lens-21-harness`, `wave-reviewer`, `spec-reviewer`, `briefing-foresight` (quando foresight toca seguranca).
**Companheira:** `skills/harness-9-dimensions/SKILL.md` (Permission/Control internos do harness), `skills/harness-integration-planes/SKILL.md` (fronteiras externas Edge/Identity/Action/HITL/Cross-Cutting), `skills/agent-evaluation-protocol/SKILL.md`.

---

## 1. Filosofia canonica

A **postura de seguranca** de um projeto nao e mais uma lente isolada nem um checklist de compliance — e a **sintese acionavel transversal** sobre tres territorios que ja sao endereçados parcialmente em outras skills protocolares, mas que sem um centro de gravidade proprio ficam orfaos:

1. **A seguranca interna dos agentes** — `Permission` e `Control` do Cognitive Harness (`skills/harness-9-dimensions/SKILL.md`): sandboxing, least-privilege, HITL gates, cost ceilings, kill switches, recursion bounds.
2. **As fronteiras externas do sistema** — os planes onde o sistema toca o mundo (`skills/harness-integration-planes/SKILL.md`): Edge & Admission (②), Identity & Tenancy (⑤), Action via Protocols (⑧), Human Oversight (⑨), Cross-Cutting (⑭).
3. **A superficie da aplicacao web** — o territorio classico de AppSec que nenhuma das duas skills acima cobre por completo: CORS, CSP, security headers, XSS/CSRF/SSRF, o **server/client boundary** de frameworks modernos (Next.js/RSC/server actions), supply-chain do bundle.

A postura canonica do agente que consome esta skill e a de um **senior cybersecurity foresight analyst**: nao um auditor que carimba conformidade, mas um analista que pensa como atacante, mapeia o blast-radius de cada ativo, e — crucialmente — **descobre brechas especificas do projeto que nenhum catalogo generico preve**.

Por isso esta skill e, por construcao, uma **LENTE NAO-LIMITANTE**. Ela tem duas metades inseparaveis:

- **Catalogo-ancora** (Secoes 2-5): 12 Security Domains + 3 frameworks transversais + escalas + anti-padroes. Vocabulario canonico, fundamental, exaustivo no que cobre — mas explicitamente incompleto por design.
- **Foresight prompts** (Secao 7 + por-dominio): perguntas que **forcam o agente a sair do catalogo** e procurar a brecha que e propria daquele projeto, daquela combinacao de superficies, daquele modelo de negocio.

Um catalogo sem foresight prompts vira cargo cult (carimbar 12 dominios sem entender o atacante). Foresight prompts sem catalogo viram paranoia desfocada. A skill cobre **do fundamental ao foresight** porque seguranca real vive exatamente nessa tensao: o que todo mundo sabe que precisa proteger, e o que so este projeto especifico expoe.

**Fronteira canonica com `/compliance` (v1.68.0+) — a obrigacao e a mecanica sao territorios distintos.** A v1.45.0 registrou uma doutrina de **folding** segundo a qual nao existiria capacidade `/compliance`, porque uma quarta transversal "materializaria as mesmas medidas num terceiro lugar do pipeline". **A v1.68.0 reverteu formalmente essa doutrina**: a premissa *sao as mesmas medidas* estava errada. Um dominio de seguranca responde *como proteger*; ele nunca responde *qual regime incide, que dever ele cria, qual o prazo legal, que evidencia o auditor vai pedir*. Dobrado aqui, o escopo regulatorio herdava as heuristicas de aplicabilidade de seguranca — e regimes inteiros ficavam sem lar (acessibilidade legal, protecao do consumidor, obrigacao fiscal, regimes setoriais de saude e financeiro, governanca de IA). O folding sobrevive como **fronteira**, nao como negacao:

1. **`/compliance` (v1.68.0+, capacidade transversal propria)** — **A OBRIGACAO**: o QUE cada regime exige deste produto, narrado e registrado com dono downstream e evidencia exigida, na altitude do briefing. Materializa `core/compliance/` (12 Compliance Domains + `_regime-map.md` + `_obligation-register.md`). Roda **antes** de `/security` na cadeia `/harness -> /system-planes -> /data-vision -> /devops -> /compliance -> /security`. Taxonomia em `skills/compliance-domains/SKILL.md`.
2. **Domain (11) desta skill (`privacy-compliance`), re-escopado em v1.68.0** — **A MECANICA DE PROTECAO**: o COMO de proteger o dado pessoal (enforcement tecnico de consent, sanitizacao, isolamento, propagacao de apagamento, tamper-evidence). Quando `core/compliance/` existe, este dominio **consome** `_regime-map.md` e `_obligation-register.md` em vez de re-derivar regimes.
3. **Lente 20 (Governance, Onda 1)** — o **lar de modelagem** da conformidade: mapeia controles contra frameworks (LGPD/GDPR/CCPA/HIPAA/PCI-DSS/SOC2/ISO-27001), define RACI, cadencia de auditoria e como *provar* conformidade auditavelmente. Consome `core/compliance/` como fonte **primaria** e este dominio como **secundaria**.
4. **`/strategic-map` "compliance map"** — camada estrategica agnostica ao projeto (mapa de regulacoes por jurisdicao reusavel entre verticais). Preservado da doutrina original.

**Reciprocidade operacional:** o `/security` roda **depois** do `/compliance`. Quando `core/compliance/` existe, o pre-gate **S1** (jurisdicoes e regimes) e minerado de `_posture-decisions.md` (C1) + `_regime-map.md` — nao se pergunta duas vezes. Racional completo da reversao em `skills/compliance-domains/SKILL.md` §1.1.

---

## 2. Os 12 Security Domains canonicos (applicability-gated)

Cada dominio carrega: **Funcao**, **Por que e dominio separado**, **Categorias de medidas canonicas** (controles fundamentais, denso e exaustivo), **Applicability heuristic** (quando aplica, por arquetipo/superficie detectada), **Anti-padroes canonicos**, **Foresight prompts** (perguntas que forcam descoberta de brechas proprias).

Convencao de aplicabilidade: dominios `(1)`-`(6)` e `(10)`-`(12)` sao **quase universais** (raramente `not_applicable`); dominios `(7)`-`(9)` sao explicitamente **CONDICIONAIS** — so aplicam quando a superficie correspondente esta presente.

**IDs canonicos dos 12 dominios** (vocabulario compartilhado por `/security enrich --domain=<id>`, pelo campo `domain_id` do `schemas/core/security-artifact-schema.md`, e como nome de arquivo `core/security/{id}.md`):

| # | Dominio | `domain_id` canonico |
|---|---------|----------------------|
| 1 | Data Protection & Access Control | `data-protection-access-control` |
| 2 | Identity, AuthN & Session | `identity-auth-session` |
| 3 | Authorization & Privilege | `authorization-privilege` |
| 4 | Secrets & Key Management | `secrets-key-management` |
| 5 | Application & Transport Surface | `application-transport-surface` |
| 6 | Abuse, Rate-Limit, Fraud & Resource-DoS | `abuse-rate-limit-fraud-dos` |
| 7 | Payments & Financial Integrity [CONDICIONAL] | `payments-financial-integrity` |
| 8 | Agentic & LLM Security [CONDICIONAL] | `agentic-llm-security` |
| 9 | Untrusted-Input & Code-Execution [CONDICIONAL] | `untrusted-input-code-execution` |
| 10 | Infrastructure, Network & Resilience | `infrastructure-network-resilience` |
| 11 | Privacy & Data-Protection Mechanics | `privacy-compliance` |
| 12 | Observability, Audit & Incident Response | `observability-audit-incident` |

> Estes IDs sao **canonicos e nao-renomeaveis localmente** — renomear e drift. Projetos PODEM adicionar dominios proprios (catalogo non-limiting) com IDs novos, mas os 12 acima sao preservados.

---

### 2.1 Domain (1) — Data Protection & Access Control

**Funcao:** Garantir que cada dado so e lido, escrito ou apagado por quem tem direito sobre aquele registro especifico, em repouso e em transito.

**Por que e dominio separado:** Authorization (3) decide *o que um papel pode fazer*; este dominio decide *de quais linhas/objetos esse papel e dono*. O vetor mais comum de vazamento nao e privilege escalation — e o registro certo sendo servido ao dono errado porque um filtro de propriedade falhou.

**Categorias de medidas canonicas:**
- **Row-Level Security (RLS)** no banco — politicas no proprio engine, nao so no app.
- **Tenant isolation / owner isolation** — `tenant_id`/`owner_id` como dimensao obrigatoria em toda query e toda escrita.
- **IDOR / BOLA prevention** — nunca confiar em id vindo do cliente sem checar propriedade (Broken Object Level Authorization).
- **Least-privilege no DB** — roles de conexao com o minimo de grants; app nunca conecta como superuser.
- **Encryption at-rest** (volumes, backups, campos sensiveis com envelope encryption) e **in-transit** (TLS 1.2+ ponta a ponta, mTLS interno quando aplicavel).
- **Data classification** — taxonomia (publico / interno / confidencial / restrito / PII / segredo) que governa controles diferenciados.
- **Right To Be Forgotten (RTBF)** — apagamento real, com propagacao a backups/caches/replicas/indices de busca.
- **Field-level access** — mascaramento/projecao por campo conforme o solicitante.

**Applicability heuristic:** aplica a **qualquer** projeto com persistencia de dados de mais de um usuario/tenant. `not_applicable` so para ferramentas single-user local sem dados de terceiros.

**Anti-padroes canonicos:**
- **Filtro de propriedade so no app** — RLS ausente; um endpoint esquecido vaza tudo. Mitigacao: defense in depth (RLS no banco + check no app).
- **owner_id confiado do payload** — cliente envia o id e o servidor nao revalida. Mitigacao: derivar owner do token, nunca do corpo.
- **RTBF cosmetico** — soft-delete que deixa PII em backups/indices. Mitigacao: pipeline de apagamento com cobertura de todas as copias.

**Foresight prompts:**
- Qual recurso pode ser acessado pelo owner errado se UM filtro de propriedade falhar em UM caminho?
- Existe algum caminho de leitura (export, relatorio, cache, webhook reverso, search index) que NAO passa pelo mesmo filtro de tenancy do CRUD principal?
- Apos um RTBF, em quantos lugares fisicos o dado ainda existe (backup, replica, CDN, log, vector store)?

---

### 2.2 Domain (2) — Identity, AuthN & Session

**Funcao:** Provar quem o ator e, com forca proporcional ao risco, e manter essa prova ao longo de uma sessao sem que ela seja roubada, fixada ou reusada apos revogacao.

**Por que e dominio separado:** Authentication (quem voce e) e ortogonal a Authorization (o que voce pode). Confundir os dois e fonte recorrente de vulnerabilidade — um ator autenticado nao e um ator autorizado.

**Categorias de medidas canonicas:**
- **Authentication** — password hashing forte (argon2/bcrypt), passwordless/magic-link, OAuth/OIDC, WebAuthn/passkeys.
- **MFA / step-up auth** — segundo fator, elevacao de fator para operacoes sensiveis.
- **Session management** — rotacao de token na elevacao de privilegio, protecao contra **session fixation**, **revogacao** efetiva (logout/server-side invalidation), expiracao e idle timeout.
- **Account recovery** — fluxo de reset sem virar backdoor (token de uso unico, expiracao, anti-enumeracao).
- **Anti-brute-force** — rate-limit de login, lockout progressivo, CAPTCHA adaptativo.
- **Anti-enumeration** — respostas/timings uniformes para "usuario existe" vs "nao existe".
- **Federation / SSO** — SAML/OIDC/SCIM, com validacao de assertion e mapeamento de claims.

**Applicability heuristic:** aplica a qualquer projeto com conceito de usuario/conta. `not_applicable` apenas para sistemas totalmente anonimos sem estado de identidade.

**Anti-padroes canonicos:**
- **Session sem rotacao na elevacao** — token de pre-login continua valido pos-login. Mitigacao: regenerar id de sessao na mudanca de nivel.
- **Reset que vaza existencia de conta** — mensagem diferente para email conhecido/desconhecido. Mitigacao: resposta uniforme.
- **MFA bypassavel no recovery** — recuperacao de senha pula o segundo fator. Mitigacao: recovery preserva forca de MFA.

**Foresight prompts:**
- Qual fluxo de recuperacao/convite/impersonation poderia servir como backdoor de autenticacao?
- Apos um logout ou troca de senha, qual token/sessao ainda continua valido em algum caminho (mobile, API key, refresh token)?
- Onde a resposta do sistema revela se uma conta existe (mensagem, status code, timing)?

---

### 2.3 Domain (3) — Authorization & Privilege

**Funcao:** Decidir, para um ator ja autenticado, se a acao requisitada esta dentro do mandato concedido — por papel, por atributo, por contexto.

**Por que e dominio separado:** Data Protection (1) cobre propriedade do dado; este cobre a *operacao* permitida. BFLA (Broken Function Level Authorization) e uma classe inteira distinta de BOLA: o ator acessa uma *funcao* que nao deveria, mesmo sem tocar dado de terceiro.

**Categorias de medidas canonicas:**
- **RBAC / ABAC** — modelo de papeis e/ou atributos, com matriz de permissoes versionada.
- **Deny-by-default** — nada e permitido a menos que explicitamente concedido.
- **Privilege escalation prevention** — horizontal (mesmo nivel, outro usuario) e vertical (nivel acima).
- **BFLA prevention** — toda rota administrativa/privilegiada checa autorizacao no servidor, nao por ocultacao de UI.
- **Multi-role union** — quando um ator acumula papeis, a uniao de permissoes nao pode abrir caminho inesperado.
- **Authorization no ponto de invocacao** — checada onde a acao acontece (server action, handler, tool de agente), nao so na entrada.

**Applicability heuristic:** aplica a qualquer projeto com mais de um nivel de acesso (usuario vs admin, free vs paid, etc.). `not_applicable` apenas para sistema com um unico papel global.

**Anti-padroes canonicos:**
- **Authorization por ocultacao de UI** — botao escondido, rota aberta. Mitigacao: autorizacao server-side sempre.
- **Allow-by-default** — endpoint novo nasce publico. Mitigacao: deny-by-default + cobertura de teste por rota.
- **Uniao de papeis nao analisada** — combinacao de dois papeis legitimos concede algo proibido. Mitigacao: modelar a uniao explicitamente.

**Foresight prompts:**
- Qual rota administrativa ou privilegiada poderia ser chamada diretamente por um usuario comum, sem passar pela UI?
- Existe alguma acao cujo controle de acesso vive APENAS no frontend?
- Que combinacao de papeis legitimos concede, por uniao, um privilegio que nenhum papel isolado tem?

---

### 2.4 Domain (4) — Secrets & Key Management

**Funcao:** Garantir que chaves, tokens e credenciais existam apenas onde precisam, pelo tempo que precisam, e nunca onde um atacante possa le-las.

**Por que e dominio separado:** Um unico segredo vazado tipicamente colapsa varios outros dominios de uma vez (acesso a dados, identidade, infraestrutura). O blast-radius de um secret e desproporcional, o que justifica dominio proprio com escalas P0.

**Categorias de medidas canonicas:**
- **Vault write-only para a aplicacao** — segredos injetados just-in-time, app nao os imprime nem os reexporta.
- **NAO-exposicao** em client bundle, logs, mensagens de erro, telemetria, traces ou git history.
- **Rotacao** periodica e sob incidente (rotacao de emergencia testada).
- **Scoping** — cada segredo com o menor escopo e menor TTL possivel.
- **Out-of-band broker** — credencial injetada no momento da invocacao da ferramenta/protocolo, fora do prompt/payload (cross harness Action plane ⑧).
- **Secret-scanning em CI** — bloqueio de commit/PR que introduz segredo; rotacao automatica quando detectado.

**Applicability heuristic:** aplica a **todo** projeto que integra qualquer serviço externo, banco, ou provedor de modelo. Praticamente nunca `not_applicable`.

**Anti-padroes canonicos:**
- **Secret no client bundle** — `NEXT_PUBLIC_*` carregando chave de servidor; secret em build do frontend. Mitigacao: secrets server-only, auditoria do bundle.
- **Secret em log/trace** — credencial aparece em erro ou span. Mitigacao: redaction no pipeline de observabilidade + broker out-of-band.
- **Sem rotacao** — chave perpetua; vazamento sem horizonte. Mitigacao: rotacao agendada + procedimento de emergencia testado.

**Foresight prompts:**
- Qual chave/segredo seria CATASTROFICO se exposto no bundle do cliente ou em um log?
- Algum segredo passa pelo prompt de um LLM, por um payload de webhook, ou por uma URL (query string)?
- Se um segredo vazar agora, ele e rotacionavel em minutos ou exige redeploy/reconfiguracao manual?

---

### 2.5 Domain (5) — Application & Transport Surface

**Funcao:** Endurecer a superficie web propriamente dita — o navegador, o protocolo HTTP, e a fronteira server/client do framework — contra a familia classica de ataques de aplicacao.

**Por que e dominio separado:** E o territorio que nem o harness nem os planes externos cobrem por completo. A fronteira **server/client** de frameworks modernos (Next.js/RSC) e uma superficie nova e densa onde segredos e logica vazam para o bundle de forma silenciosa.

**Categorias de medidas canonicas:**
- **CORS** — allowlist estrita de origens; nunca `*` com credenciais.
- **CSP (Content-Security-Policy)** — bloqueio de inline/eval, allowlist de fontes, nonce/hash.
- **Security headers** — HSTS, X-Content-Type-Options, X-Frame-Options/`frame-ancestors`, Referrer-Policy, Permissions-Policy.
- **XSS** (stored/reflected/DOM) — escaping/sanitizacao de output, framework auto-escaping respeitado.
- **CSRF** — tokens anti-CSRF, SameSite cookies, double-submit.
- **Clickjacking** — `frame-ancestors`/X-Frame-Options.
- **SSRF** — validacao de URLs server-side, allowlist de egress, bloqueio de IPs internos/metadata endpoint.
- **Server/client boundary** (critico): `.env` server-only; **secrets/logica nunca no client bundle**; nenhum `NEXT_PUBLIC_` carregando segredo; middleware aplicando autorizacao; API routes / server actions / RSC validando no servidor; component "use client" jamais como fronteira de seguranca; data fetching sensivel em RSC/server, nao em client component.
- **Cookies** — `HttpOnly`, `Secure`, `SameSite`, scoping de path/domain.
- **Supply-chain** — lockfile, SCA, integridade de dependencias, subresource integrity.
- **Mass-assignment** — allowlist de campos no bind de input; nunca atribuir o objeto inteiro do request.

**Applicability heuristic:** aplica a **qualquer** projeto com superficie web/HTTP (browser, API publica, webhook receiver). `not_applicable` apenas para binarios offline sem rede.

**Anti-padroes canonicos:**
- **Secret/logica no client bundle** — server action virando wrapper de chamada com secret embutido no client. Mitigacao: fronteira server/client tratada como fronteira de seguranca.
- **CORS permissivo com credenciais** — `Access-Control-Allow-Origin: *` + cookies. Mitigacao: allowlist explicita.
- **CSP ausente ou so report-only eterno** — XSS sem segunda barreira. Mitigacao: CSP enforce com nonce.
- **Mass-assignment** — `update(req.body)` cru. Mitigacao: allowlist de campos.

**Foresight prompts:**
- Qual segredo ou regra de negocio sensivel poderia acabar no bundle do cliente por estar do lado errado da fronteira server/client?
- Qual endpoint aceita uma URL/host do cliente e a busca server-side (vetor de SSRF)?
- Onde um campo de input nao-esperado poderia ser persistido por mass-assignment (ex: `role`, `is_admin`, `balance`)?

---

### 2.6 Domain (6) — Abuse, Rate-Limit, Fraud & Resource-DoS

**Funcao:** Impedir que um ator (humano, bot ou agente) consuma recursos, dispare operacoes caras, ou explore a logica de negocio de forma economicamente lesiva — mesmo sem "invadir" nada.

**Por que e dominio separado:** O dano aqui nao e violacao de confidencialidade nem integridade — e **disponibilidade e dinheiro**. Em sistemas com LLM/agentes/operacoes pagas, o **Denial-of-Wallet** e tao critico quanto um DoS classico, e por isso o cost-cap deixa de ser FinOps e vira **controle de seguranca de primeira classe**.

**Categorias de medidas canonicas:**
- **Bot detection** — challenge adaptativo, deteccao de automacao, proof-of-work.
- **Rate-limit por superficie** — por IP, por sender, por sessao, por tenant, por endpoint — **com tratamento de bypass** (proxy, rotacao de IP, multi-conta).
- **Denial-of-Wallet / cost-cap-as-security** — teto de gasto por ator/janela em operacoes caras (chamadas a LLM, scraping, render, third-party pago); um bot disparando a operacao mais cara repetidamente e vetor de seguranca, nao so de custo.
- **Business-logic fraud** — coupon stacking, refund abuse, payout manipulation, **self-referral** (indicar a si mesmo), inventory/limit bypass.
- **Resource-DoS** — protecao contra payloads gigantes, expansoes algoritmicas (ReDoS, zip-bomb), exaustao de conexao.

**Applicability heuristic:** aplica a **qualquer** projeto com endpoint publico, operacao paga, ou logica de negocio com valor economico (creditos, cupons, indicacoes). Praticamente universal em produto SaaS/consumer.

**Anti-padroes canonicos:**
- **Rate-limit so por IP** — trivialmente burlado por rotacao. Mitigacao: limites por identidade + custo, nao so por IP.
- **Cost-cap-as-FinOps-only** — teto de gasto tratado como otimizacao, nao como controle de abuso. Mitigacao: cost-cap como tripwire de seguranca com alerta.
- **Self-referral nao detectado** — usuario lucra indicando a si mesmo. Mitigacao: deteccao de colusao/identidade compartilhada.

**Foresight prompts:**
- Qual e a operacao MAIS CARA que um ator NAO-autenticado (ou recem-cadastrado, gratuito) pode disparar — e quantas vezes por minuto?
- Que regra de negocio com valor economico (cupom, credito, reembolso, payout, indicacao) pode ser explorada repetidamente ou em loop?
- O rate-limit considera identidade/custo, ou e contornavel rotacionando IP / criando contas?

---

### 2.7 Domain (7) — Payments & Financial Integrity [CONDICIONAL]

**Funcao:** Garantir que o fluxo de dinheiro seja autoritativo no servidor, idempotente, conciliavel e resistente a manipulacao.

**Por que e dominio separado:** Integridade financeira tem invariantes proprias (idempotencia de cobranca, autoridade de preco) que nao cabem em authorization nem em abuse. Erro aqui e perda direta e irreversivel.

**Por que CONDICIONAL:** so aplica quando o projeto processa pagamentos, assinaturas, payouts ou creditos com valor monetario real. `not_applicable` (com justificativa) em produtos sem dinheiro.

**Categorias de medidas canonicas:**
- **Webhook HMAC + idempotency** — validar assinatura do provedor (Stripe etc.) e processar cada evento exatamente uma vez.
- **Server-authoritative pricing** — preco/total calculado e validado no servidor; nunca confiar no valor vindo do cliente.
- **PCI minimo** — nunca tocar PAN cru; tokenizacao via provedor; escopo PCI reduzido.
- **Reconciliation** — conciliacao periodica entre estado interno e o provedor; deteccao de divergencia.
- **Refund/payout controls** — limites, aprovacao, anti-duplicidade.

**Applicability heuristic:** ON quando ha checkout, assinatura, payout, creditos monetizados, marketplace. OFF caso contrario.

**Anti-padroes canonicos:**
- **Preco confiado do cliente** — total vindo do payload. Mitigacao: pricing server-authoritative.
- **Webhook sem idempotency** — evento duplicado cobra/credita duas vezes. Mitigacao: idempotency key por evento.
- **Webhook sem verificacao de assinatura** — qualquer um forja um pagamento. Mitigacao: HMAC obrigatorio (cross Edge plane ②).

**Foresight prompts:**
- O preco/total de qualquer transacao pode ser influenciado por um valor vindo do cliente?
- Um webhook de pagamento reentregue ou forjado causaria cobranca/credito/payout duplicado?
- Existe conciliacao que detectaria uma divergencia entre o que o sistema acredita e o que o provedor registrou?

---

### 2.8 Domain (8) — Agentic & LLM Security [CONDICIONAL]

**Funcao:** Proteger o sistema contra os vetores especificos de componentes baseados em LLM/agentes — onde a fronteira entre dado e instrucao colapsa.

**Por que e dominio separado:** A superficie de ataque de um LLM (prompt injection, excessive agency) e estruturalmente diferente de AppSec classico: o "input" pode reprogramar o "programa". Mapeado a OWASP LLM Top 10.

**Por que CONDICIONAL:** so aplica quando ha componente IA/agentic (LLM no fluxo, tool use, agente autonomo). `not_applicable` em sistemas deterministicos sem IA.

**Categorias de medidas canonicas:**
- **Prompt injection defense** (direta e indireta) — texto nao-confiavel que chega ao prompt e tratado como hostil; isolamento de instrucao vs dado.
- **Lethal trifecta broken** — impedir coincidencia simultanea de (dado sensivel + capacidade de exfiltracao externa + execucao nao auditada) sem gate.
- **Tool sandboxing / whitelist** — agente so invoca ferramentas explicitamente permitidas, em sandbox (cross Permission + Action plane ⑧).
- **Excessive agency control** — limitar autonomia, escopo de acoes, e exigir human-gate para irreversiveis.
- **Output handling** — saida do LLM tratada como nao-confiavel antes de render/exec/query (evita XSS/SQLi via output do modelo).
- **System-prompt leakage** — protecao contra exfiltracao do system prompt e de instrucoes/segredos nele embutidos.

**Applicability heuristic:** ON quando o briefing menciona agente, LLM, chatbot, RAG, tool use, geracao de conteudo por modelo. Cruza diretamente `skills/harness-9-dimensions/SKILL.md`.

**Anti-padroes canonicos:**
- **Lethal trifecta** — as tres pontas coincidem. Mitigacao: defense in depth, quebrar a coincidencia.
- **Output do LLM confiado** — render/exec sem sanitizacao. Mitigacao: tratar output como input nao-confiavel.
- **Tool whitelist ausente** — agente pode chamar qualquer ferramenta. Mitigacao: allowlist + sandbox + HITL para irreversiveis.

**Foresight prompts:**
- Onde texto/dado NAO-confiavel (input do usuario, conteudo raspado, documento de terceiro) chega a um LLM, a um eval, a um exec ou a uma query?
- Coexistem, em algum caminho, dado sensivel + capacidade de saida externa + execucao nao auditada (lethal trifecta)?
- Qual ferramenta um agente pode invocar, e qual a pior acao possivel se um prompt injection a redirecionar?

---

### 2.9 Domain (9) — Untrusted-Input & Code-Execution [CONDICIONAL]

**Funcao:** Garantir que dado/codigo de origem nao-confiavel nunca seja interpretado, deserializado ou executado sem barreira determinista anterior.

**Por que e dominio separado:** E o dominio do RCE e das injection classicas — distinto de AppSec de superficie (5) porque foca em *execucao*, e distinto de LLM security (8) porque o vetor pode ser puramente deterministico (deserializacao, eval de codigo raspado).

**Por que CONDICIONAL:** so aplica quando o projeto executa/interpreta codigo gerado, de terceiros ou raspado, deserializa input, processa upload, ou monta queries dinamicas. `not_applicable` quando nao ha nenhuma dessas superficies.

**Categorias de medidas canonicas:**
- **Injection prevention** — SQL/NoSQL/command/LDAP/template injection: parametrizacao, nunca concatenacao.
- **Deserialization safety** — nunca deserializar formato inseguro de fonte nao-confiavel; allowlist de tipos.
- **Sandbox + AST/deny-list ANTES de executar** — codigo gerado por LLM, baixado de terceiro ou raspado passa por analise estatica (AST + deny-list de operacoes perigosas) e roda em sandbox isolado **antes** de qualquer execucao.
- **File upload security** — validacao de tipo real (magic bytes), limites de tamanho, storage fora do webroot, scan antivirus.
- **TOCTOU** — eliminar janela entre check e use (time-of-check-time-of-use) em validacoes de arquivo/recurso.

**Applicability heuristic:** ON quando ha execucao de codigo (agente que roda scripts, scraping com scripts versionados, plugins de terceiros), upload de arquivo, ou deserializacao. Cruza fortemente com Chart Acquisition / scraping engines.

**Anti-padroes canonicos:**
- **Sandbox-before-guardrail invertido** — executar o codigo e *depois* checar. Mitigacao: AST/deny-list determinista ANTES de executar.
- **eval de codigo raspado/gerado** — confiar em string como codigo. Mitigacao: sandbox + analise estatica + allowlist.
- **Upload por extensao** — confiar no nome do arquivo. Mitigacao: validacao por magic bytes + storage isolado.

**Foresight prompts:**
- Onde codigo gerado, baixado ou raspado e executado — e o que roda ANTES dele (sandbox? AST? deny-list?) ou roda DEPOIS (tarde demais)?
- Algum input nao-confiavel e concatenado em query, comando de shell, template ou caminho de arquivo?
- Um upload pode ser servido de volta como conteudo executavel (HTML/SVG/JS) ou escapar do diretorio previsto?

---

### 2.10 Domain (10) — Infrastructure, Network & Resilience

**Funcao:** Endurecer o substrato onde tudo roda — rede, containers, filas, pipeline de build — e garantir que o sistema sobreviva a falha e a ataque de disponibilidade.

**Por que e dominio separado:** As outras camadas assumem que a infra e confiavel; este dominio torna essa premissa explicita e a defende. Tambem e onde a recuperacao (DR/backup) e a integridade da supply-chain de build vivem.

**Categorias de medidas canonicas:**
- **Egress allowlist** — saida de rede restrita a destinos conhecidos (cross Permission/network restrictions + Cross-Cutting plane ⑭).
- **DDoS / WAF** — protecao de borda, regras de WAF, absorcao de pico.
- **Container hardening** — imagens minimas, non-root, read-only fs, capabilities reduzidas, secrets fora da imagem.
- **Queue/DLQ poisoning** — protecao contra mensagem maliciosa que envenena worker; quarentena de DLQ.
- **Kill-switches** — capacidade de parar componentes imediatamente (cross Control).
- **Backup / DR** — backups testados, RTO/RPO definidos, restore ensaiado.
- **CI/CD / SBOM / SCA** — pipeline assinado, SBOM gerado, SCA bloqueando dependencia vulneravel, protecao contra build poisoning.

**Applicability heuristic:** aplica a qualquer projeto deployado (servidor, container, serverless). `not_applicable` apenas para artefato puramente local sem deploy.

**Anti-padroes canonicos:**
- **Egress irrestrito** — container fala com qualquer destino (canal de exfiltracao). Mitigacao: egress allowlist.
- **Container root** — escape vira comprometimento do host. Mitigacao: non-root + read-only + capabilities minimas.
- **Backup nunca testado** — restore falha no incidente. Mitigacao: restore drill periodico.

**Foresight prompts:**
- Se um componente for comprometido, para quais destinos externos ele consegue exfiltrar dado (o egress esta restrito)?
- Qual dependencia da supply-chain, se comprometida, entraria direto no build de producao sem barreira?
- O backup foi restaurado de verdade alguma vez, ou so existe em teoria?

---

### 2.11 Domain (11) — Privacy & Data-Protection Mechanics

**Funcao:** Garantir que a **mecanica de protecao** do dado pessoal materialize tecnicamente o que os regimes aplicaveis exigem — consentimento efetivamente aplicado, PII minimizada e sanitizada, residencia imposta no armazenamento, apagamento propagado, evidencia produzida.

**Por que e dominio separado:** Os demais dominios protegem o dado contra um **atacante**; este o protege contra o **proprio sistema** — contra processar sem base, reter alem do devido, expor PII em telemetria ou deixar um apagamento pela metade. E o ponto onde o requisito externo vira controle tecnico.

**Fronteira (v1.68.0+):** este dominio carrega **o COMO de proteger**. **O QUE cada regime exige** (jurisdicoes, bases legais, prazos de direito do titular, salvaguardas de transferencia, regimes setoriais, deveres de evidencia) e da capacidade `/compliance` — `core/compliance/_regime-map.md` + `_obligation-register.md`. Quando `core/compliance/` existe, este dominio **consome** esses artefatos como fonte da obrigacao, em vez de re-derivar regimes; quando nao existe, mantem o mapeamento minimo abaixo para nao ficar cego. Ver §1 (fronteira canonica).

**Categorias de medidas canonicas:**
- **Regimes incidentes (insumo, nao derivacao)** — leis gerais de dados (LGPD, GDPR, CCPA/CPRA, PDPL, APPI, PIPL) e regimes setoriais (HIPAA, PCI-DSS, SOC 2, ISO-27001, GLBA/FERPA/COPPA) conforme `core/compliance/_regime-map.md` quando existe; caso contrario, minerados de `product_locales` + pre-gate S1. **Aqui eles entram como restricao a instanciar, nao como catalogo a montar.**
- **Consent enforcement** — consentimento granular, registrado, revogavel, e *tecnicamente aplicado* (o sistema deixa de processar quando nao ha consentimento). O dever de consentir e declarado pelo `/compliance`; o **enforcement** e daqui.
- **Sanitizacao / anonimizacao** de PII — minimizacao, pseudonimizacao, anonimizacao irreversivel onde possivel, redaction em logs/analytics.
- **Data residency** — dado armazenado/processado na regiao exigida pela jurisdicao.
- **DSAR / RTBF (DSR flows)** — atendimento a Data Subject Access Requests (acesso/portabilidade/correcao) e direito ao esquecimento dentro do prazo legal, operacionalizados com trilha de auditoria.
- **Sensitive-data classes** — tratamento reforçado para categorias especiais (saude, biometria, orientacao, dados de criancas).
- **Evidencia auditavel de conformidade** — audit-trail tamper-evident dos eventos regulados (consentimento, DSR atendido, acesso a dado sensivel), suficiente para provar conformidade a um auditor. A *mecanica* da evidencia (encadeamento, imutabilidade, redaction) e daqui; **quais eventos exigem registro e por quanto tempo** e do `/compliance` (Domain `records-evidence-audit-trail`); a *modelagem da conformidade contra o framework* (controle -> requisito ISO/SOC2, RACI, cadencia de auditoria) e da Lente 20 (Governance).

**Applicability heuristic:** aplica a **qualquer** projeto que colete dado pessoal de qualquer usuario. Em produto multi-locale (como qualquer produto com `product_locales` amplo), aplica em multiplas jurisdicoes simultaneamente. Regimes setoriais aplicam so quando o dominio os invoca (declarado em `core/compliance/_regime-map.md`, ou em S1 quando o `/compliance` nao rodou).

**Consumo canonico (v1.68.0+):** a **Lente 20 (Governance)** e o **lar de modelagem** da conformidade e consome `core/compliance/` como fonte **primaria** (a obrigacao) e `core/security/privacy-compliance.md` + `_posture-decisions.md` (S1) como fonte **secundaria** (a mecanica que a instancia). Na direcao inversa, este dominio consome `core/compliance/_obligation-register.md` para saber **quais deveres** precisa materializar em controle — cada obrigacao cujo `dono downstream` aponta para `security` vira medida aqui. Ver §1 (fronteira canonica com `/compliance`).

**Anti-padroes canonicos:**
- **Consentimento cosmetico** — registrado mas nao aplicado (processa mesmo sem consentir). Mitigacao: enforcement tecnico do consentimento.
- **PII em log/analytics** — dado pessoal cru em telemetria. Mitigacao: sanitizacao/redaction no pipeline.
- **Residency ignorada** — dado de UE em regiao proibida. Mitigacao: data residency por jurisdicao.

**Foresight prompts:**
- Que dado pessoal e especialmente sensivel neste produto (saude/biometria/HD chart/menores), e ele recebe tratamento reforçado em TODOS os caminhos?
- O consentimento e apenas registrado, ou e tecnicamente aplicado (o sistema deixa de processar se nao houver consentimento)?
- Em quantas jurisdicoes este produto opera de fato — e os direitos do titular (DSAR/RTBF) sao atendiveis no prazo em cada uma?

---

### 2.12 Domain (12) — Observability, Audit & Incident Response

**Funcao:** Tornar o comportamento de seguranca do sistema visivel, auditavel e respondivel — detectar abuso/anomalia, preservar trilha imutavel, e ter runbooks para o dia do incidente.

**Por que e dominio separado:** Sem visibilidade dedicada a seguranca, todos os outros dominios sao declarativos — nao ha como saber se foram violados. Audit aqui e a *fonte de verdade forense*, distinta de logging operacional.

**Categorias de medidas canonicas:**
- **Audit imutavel hash-chain** — trilha append-only encadeada por hash, a prova de adulteracao, **sem segredo nem PII em claro**.
- **Anomaly / abuse detection** — deteccao de padroes anomalos (acesso, gasto, taxa).
- **Security alerting + DoW tripwire** — alertas ativos em eventos de seguranca; tripwire de Denial-of-Wallet quando custo por ator extrapola.
- **Runbooks** — procedimentos de resposta a incidente vivos e ligados a alertas.
- **Forense / replay** — capacidade de reconstruir uma sessao/incidente com fidelidade.
- **PII-redaction em logs** — logs e traces sanitizados (cross Domain 11).

**Applicability heuristic:** aplica a **qualquer** projeto em producao. Praticamente nunca `not_applicable`.

**Anti-padroes canonicos:**
- **Audit com segredo/PII** — trilha de auditoria vaza o que deveria proteger. Mitigacao: redaction + hash, nunca dado cru sensivel.
- **Alerta sem dono / sem tripwire** — evento de seguranca/gasto sem alguem responsavel. Mitigacao: ownership formal + DoW tripwire.
- **Audit mutavel** — trilha editavel apaga rastro do atacante. Mitigacao: append-only hash-chain.

**Foresight prompts:**
- Se um incidente acontecer agora, a trilha de auditoria permite reconstruir QUEM fez O QUE — e ela e a prova de adulteracao?
- Existe um tripwire que dispara quando o GASTO por ator (DoW) ou a TAXA de uma operacao sensivel extrapola o normal?
- Algum log/trace/audit carrega segredo ou PII em claro que nao deveria estar la?

---

## 3. Frameworks transversais globais (sempre)

Tres frameworks que **sempre** estruturam a postura, independentemente de quais dominios estao ativos. Materializados como artefatos `_`-prefixados em `core/security/`.

### 3.1 `_threat-model`

Modelo de ameaca do projeto. Composicao canonica:
- **Perfis de atacante x ativos x vetores** — quem ataca (externo anonimo, usuario autenticado malicioso, insider, agente comprometido, supply-chain), o que protege (ativos rankeados), por onde (vetores).
- **STRIDE-per-element / DFD trust boundaries** — Data Flow Diagram com fronteiras de confianca explicitas; STRIDE aplicado por elemento (Spoofing, Tampering, Repudiation, Information disclosure, Denial of service, Elevation of privilege).
- **Ranking de blast-radius** — cada ativo/ameaca ordenado pelo dano se comprometido; foca o esforço nos P0.

### 3.2 `_transversal-invariants`

Invariantes inviolaveis que cruzam todos os dominios (~12). Cada um e uma regra que NENHUM caminho do sistema pode violar:
1. **Fail-closed** — na duvida, recusar e mais seguro que continuar.
2. **Least-privilege** — comecar sem permissao, conceder explicitamente.
3. **Secrets-never-client** — segredo jamais no bundle/log/cliente.
4. **Owner/tenant isolation obrigatoria** — `tenant_id`/`owner_id` em toda query e escrita.
5. **Lethal-trifecta-broken** — as tres pontas nunca coincidem sem gate.
6. **Cost-cap-as-security** — teto de gasto como controle de abuso, nao so FinOps.
7. **Idempotency / replay-safe** — operacao repetida tem mesmo efeito.
8. **Audit-imutavel-sem-segredo** — trilha a prova de adulteracao, sem dado sensivel em claro.
9. **Human-gate-para-irreversivel** — acao irreversivel exige aprovacao humana.
10. **Deny-by-default** — nada permitido sem concessao explicita.
11. **Defense-in-depth** — multiplas camadas independentes.
12. **Server-authoritative** — servidor e a fonte de verdade; cliente nunca confiado.

### 3.3 `_owasp-coverage`

Cobertura mapeada contra os catalogos OWASP, **applicability-gated**:
- **OWASP Web Top 10 (2021)** — sempre que ha superficie web.
- **OWASP API Top 10 (2023)** — sempre que ha API publica/privada (BOLA, BFLA, etc.).
- **OWASP LLM Top 10 (2025)** — apenas quando Domain (8) ativo.

Cada item do catalogo aplicavel e mapeado a um ou mais dos 12 dominios, com status de cobertura. Itens nao-aplicaveis sao marcados com justificativa, nao omitidos.

### 3.4 `_posture-decisions` (v1.45.0+)

Registro do **pre-gate leve S1-S3** de postura de seguranca (nao-bloqueante), capturado pelo `briefing-security` antes do enrich (template `templates/core/security-posture-decisions.md`):
- **S1 — jurisdicoes e regimes:** locales/leis gerais + regimes setoriais (HIPAA/PCI-DSS/SOC2/ISO-27001/nenhum). **Quando `core/compliance/` existe (v1.68.0+), S1 e MINERADO de `core/compliance/_posture-decisions.md` (C1) + `_regime-map.md` como fonte primaria — nao se pergunta duas vezes; apresenta-se como default ja resolvido.** Sem `/compliance`, minera de `product_locales` + briefing. Alimenta Domain (11) e a intensidade dos dominios.
- **S2 — postura de authn:** own-auth | managed IdP | platform auth. Informa Domains (2)(3) + os stack bindings.
- **S3 — apetite de risco:** minima | media | alta. Calibra a profundidade do foresight (ate que P) e do threat model.

"Captura, nao pergunta" (defaults + recomendacao); o que o operador nao decidir, o agente decide e destaca. Consumido por Lente 20 (Governance) + Lente 16 (Risks) + Lente 28 (Privacy) apos `/canonize`.

---

## 4. Escalas canonicas

Toda brecha/medida carrega **prioridade** e **status**.

### 4.1 Prioridade

- **P0 — catastrofico.** Exposicao de chave/segredo; fraude ou Denial-of-Wallet com perda financeira direta; RCE / code-execution; auth bypass; cross-tenant / cross-owner leak. Bloqueante: nao avanca modelagem/release com P0 aberto.
- **P1 — alto.** Vulnerabilidade seria mas sem catastrofe imediata (escalada de privilegio contida, XSS autenticado, falha de rate-limit explorvel). Resolver antes de produção.
- **P2 — medio / hardening.** Robustez e defesa em profundidade (header faltante, hardening incremental, melhoria de observabilidade).

### 4.2 Status

- **declarado** — a medida/risco esta cravada no briefing ou no `core/security/` canonizado. Conhecida e endereçada.
- **foresight** — lacuna fundamental que NAO esta declarada; descoberta pelo analista via foresight prompts. Um P0 com status `foresight` e o achado mais valioso desta skill — e tambem o que dispara a doutrina da Secao 6.

---

## 5. Anti-padroes transversais canonicos

Anti-padroes que cruzam multiplos dominios — os mais perigosos porque a deteccao exige correlacao:

1. **Lethal trifecta** — dado sensivel + saida externa + execucao nao auditada coincidem. Mitigacao: quebrar a coincidencia, defense in depth nas tres pontas.
2. **Sandbox-before-guardrail** — executar codigo (gerado/raspado/3rd-party) ANTES do check determinista. Mitigacao: AST/deny-list/sandbox ANTES da execucao.
3. **Secrets-in-client-bundle** — segredo ou logica sensivel do lado errado da fronteira server/client. Mitigacao: fronteira tratada como fronteira de seguranca + auditoria de bundle.
4. **Fail-open** — em erro/duvida, o sistema permite. Mitigacao: fail-closed por padrao.
5. **Tenant/owner-id perdido em algum caminho** — um caminho de leitura/escrita esquece o filtro de propriedade. Mitigacao: invariante com fail-closed em qualquer caminho sem o id.
6. **Cost-cap-as-FinOps-only** — teto de gasto tratado so como otimizacao de custo, nao como controle de abuso/DoW. Mitigacao: cost-cap como tripwire de seguranca.
7. **Prompt-injection-sanitization-assimetrica** — sanitiza o input do usuario mas confia em conteudo raspado/RAG/documento de terceiro. Mitigacao: TODO texto nao-confiavel tratado simetricamente como hostil.
8. **Rubber-stamp approval** — human-gate existe mas o humano aprova tudo sem olhar (approval fatigue). Mitigacao: diff visivel + amostragem de auditoria + rotacao de revisores.
9. **Audit-com-segredo/PII** — a trilha que deveria proteger vaza o que protege. Mitigacao: redaction + hash, nunca dado cru.
10. **Rate-limit-no-proprio-agente-ausente** — limita o usuario na borda mas o agente interno pode disparar operacoes caras/externas sem teto proprio. Mitigacao: rate-limit e cost-cap tambem no agente.

---

## 6. Doutrina foresight-gap-nao-silenciado

Esta e a doutrina central que diferencia esta skill de um checklist de conformidade. Analoga a memoria de **drift deliberado** do `core/partner-discovery/`.

Quando o analista descobre, via foresight prompts, um gap **P0 com status `foresight`** — uma brecha fundamental que NAO esta cravada no briefing — esse gap **NAO pode ser marcado como resolvido** por uma simples `/canonize core/security/`. Canonizar o artefato empirico **nao fecha** a lacuna: o briefing continua sem a contramedida narrativa.

O ciclo canonico de fechamento de um foresight-gap P0 e:

```
descoberta (foresight prompt) ->
  modelagem (Lente 16 Risks / Lente 21 Harness / Lente 28 Privacy) ->
    propagacao ao briefing (a contramedida vira narrativa canonica) ->
      SO ENTAO re-stamp do core/security/ (briefing_version_at_last_update atualizado)
```

Enquanto o gap nao esta coberto pela modelagem + propagado ao briefing, o artefato `core/security/` mantem:

```yaml
silence_canonization_alert: false   # ate o gap ser coberto pela modelagem
```

Ou seja: `/canonize` re-stampa versao **sem** silenciar o alerta de gap P0-foresight. O alerta so e silenciado quando a Lente 16/21/28 efetivamente modelou a contramedida e a propagou ao briefing. Isso impede o anti-padrao de "carimbar seguranca" — re-stampar a versao e fingir que o gap foi resolvido quando ele apenas foi *documentado*.

---

## 7. Foresight prompts canonicos (a parte NAO-limitante)

Alem dos foresight prompts por-dominio (Secao 2), o analista aplica este conjunto de **perguntas universais** a TODO projeto, para achar a brecha que e propria daquele sistema e que nenhum dominio do catalogo nomeia diretamente:

1. **Operacao mais cara nao-autenticada:** Qual a operacao MAIS CARA (LLM, scraping, render, third-party pago) que um ator NAO-autenticado ou gratuito pode disparar — e com que frequencia?
2. **Confluencia de texto nao-confiavel:** Onde texto/dado NAO-confiavel (input, conteudo raspado, documento de terceiro, output de outro modelo) chega a um LLM, a um eval, a um exec, ou a uma query?
3. **Segredo catastrofico:** Qual chave/segredo seria CATASTROFICO se exposto no bundle do cliente ou em um log — e ele pode acabar la por algum caminho?
4. **Filtro de propriedade fragil:** Qual recurso pode ser acessado pelo owner/tenant ERRADO se UM filtro de propriedade falhar em UM caminho (export, cache, webhook, search index, relatorio)?
5. **Acao irreversivel sem gate:** Qual acao IRREVERSIVEL (apagar, enviar externamente, gastar, mover producao, payout) um agente ou usuario pode tomar SEM human-gate?
6. **Lethal trifecta latente:** Coexistem, em algum caminho, dado sensivel + capacidade de saida externa + execucao nao auditada?
7. **Logica no cliente:** Qual regra de negocio sensivel ou validacao critica vive APENAS no frontend/cliente?
8. **Valor economico exploravel:** Que mecanismo com valor economico (cupom, credito, indicacao, reembolso, payout, limite) pode ser explorado em loop ou por colusao/self-referral?

Estas perguntas sao o coracao NAO-limitante: o catalogo diz *o que normalmente existe*; os foresight prompts forcam o agente a descobrir *o que existe so aqui*.

---

## 8. Matriz Domain x Lente consumidora
### `related_lenses[]` e DERIVADO da matriz — nunca preenchido com o minimo (v1.94.0+)

O schema de cada catalogo declara um **minimo** de `related_lenses[]` (as consumidoras primarias), e o minimo virou, na pratica, **o valor**: preenche-se as duas lentes exigidas e pronto.

**O problema e que o proprio catalogo ja diz outra coisa.** A secao *"Matriz Domain x Lente consumidora"* deste documento lista, por dominio, **todas** as lentes que o consomem — e frequentemente sao cinco, seis, sete. Cumprir o minimo, portanto, **afirma um consumo que a propria taxonomia nega**: o artefato declara que duas lentes o consomem enquanto a matriz, no mesmo repositorio, lista sete.

A consequencia e a que o campo existia para evitar: `briefing-ingest` le `related_lenses[]` para dizer **quais lentes sao afetadas** por uma canonizacao, e passa a listar duas onde deveria listar sete. **As cinco restantes nao sao avisadas de que ha substrato novo** — e nenhuma delas sabe que perdeu alguma coisa.

**A regra:** `related_lenses[]` de um doc de dominio e a **linha daquele dominio na matriz** — todas as lentes com marca de consumo (`●` primaria ou `◐` parcial). O minimo do schema continua sendo minimo: **piso, nunca alvo**.

### O executor: derivar no ATO da materializacao (v1.100.0+)

A regra da v1.94.0 e normativa e o verificador existe — **e nada no caminho automatico o executa**. A Categoria AD vive no `plugin-coherence-check`, que e **skill**, nao hook: ela roda quando um humano a invoca, e **nenhuma capacidade transversal a invoca ao encerrar**.

Medido: **12 artefatos escritos sob a v1.94.0 sairam TODOS com o minimo do schema** (3 lentes), enquanto as linhas corretas da matriz vao de **4 a 8** — um dominio manda 8, outro 7, outro 5, outro 4. **Nada avisou**: rebuild limpo, `broken: 0`, gate de frontmatter mudo, agente escritor sem passo que conferisse. **Teriam sido canonizados assim.**

**Duas metades, e as duas usam dado que ja esta no repositorio:**

1. **No agente escritor** — passo de materializacao que deriva `related_lenses[]` da **linha da matriz**, que esta **no mesmo documento que o agente ja le integralmente**.
2. **No motor** — para artefato com `domain_id`, comparar com a linha da matriz e emitir **`related_lenses_below_matrix`** quando divergir sem `related_lenses_exceptions`.


**Excecao declarada, nunca silenciosa.** Quando o autor conscientemente omite uma lente que a matriz marca, a omissao entra no proprio artefato:

```yaml
related_lenses_exceptions:
  - lens: "lens-NN-{slug}"
    reason: string        # POR QUE esta lente nao e avisada, apesar da matriz
```

Sem a excecao explicita, a divergencia entre `related_lenses[]` e a matriz e **erro**, e nao escolha — e e assim que o `plugin-coherence-check` a trata.


**Lente 16 (Risks)** e a consumidora **PRIMARIA** — consome **todos os 12 dominios** + os 3 frameworks. As demais consomem subconjuntos.

| Domain | 16 Risks | 28 Privacy | 20 Gov | 17 Obs | 12 Integ | 14 Coupling | 23 Platform | 21 Harness |
|---|:---:|:---:|:---:|:---:|:---:|:---:|:---:|:---:|:---:|
| (1) Data Protection & Access Control | ● | ● | ◐ | | | ◐ | | | |
| (2) Identity, AuthN & Session | ● | ◐ | ◐ | | ◐ | | | | |
| (3) Authorization & Privilege | ● | | ● | | | ◐ | | | |
| (4) Secrets & Key Management | ● | | | ◐ | ● | | ● | ◐ | |
| (5) Application & Transport Surface | ● | | | | ◐ | ● | ● | | |
| (6) Abuse, Rate-Limit, Fraud & DoS | ● | | ◐ | ◐ | | | | ◐ | ● |
| (7) Payments & Financial Integrity | ● | | ◐ | | ◐ | | | | ● |
| (8) Agentic & LLM Security | ● | | | | ◐ | | | ● | |
| (9) Untrusted-Input & Code-Execution | ● | | | | ◐ | ● | | ◐ | |
| (10) Infrastructure, Network & Resilience | ● | | ◐ | ◐ | | | ● | | |
| (11) Privacy & Data-Protection Mechanics | ● | ● | ● | | | | | | |
| (12) Observability, Audit & Incident Response | ● | ◐ | ● | ● | | | | ◐ | |

Notacao: `●` consumidor forte, `◐` consumidor parcial/contextual.

> **A coluna `05b` foi REMOVIDA (v1.100.0).** Ela marcava uma **sub-lente que nao existe**: o roster tem 32 lentes numeradas 01-32, **sem sub-lentes**, e `lens-05b` nao aparece em `agents/modeling/`, nem no DAG canonico, nem em lugar nenhum.
>
> **Era erro de documentacao ate a v1.94.0 e virou defeito com ela.** A regra nova declara que `related_lenses[]` **e** a linha da matriz — transformando a matriz de documentacao em **fonte normativa**. Depois disso, quem derivasse fielmente escreveria um slug **sem consumidor** em dois artefatos, e omitir e o que a regra classifica como erro: **as duas saidas passaram a estar erradas**, e a unica correta era declarar uma `related_lenses_exceptions` explicando que a matriz aponta para lente inexistente — que e remendo.
>
> Os dominios que a coluna marcava sao cobertos pela **Lente 16 (Risks)**, ja consumidora primaria de todos os 12 dominios, e pela **Lente 05 (Experience)** no que toca a superficie.
>
> **E a licao transversal:** **as colunas de toda matriz Domain x Lente passam a ser validadas contra o roster de lentes** — uma comparacao de dois conjuntos que o plugin ja tem em disco.

**Leitura:** Lente 16 e a unica que toca todos os 12 dominios (e o destino canonico desta skill na modelagem). Lente 28 especializa-se em (1)(11) com toques em (2)(12). Lente 20 (Governance) consome os dominios de accountability ((3)(11)(12)).

---

## 9. Como esta skill e consumida

### 9.1 Pelo `briefing-security` (feature `/security`)

1. Le esta skill **integralmente**.
2. Detecta quais dos 12 dominios sao **aplicaveis** ao projeto, aplicando as `applicability heuristics` contra as superficies declaradas no briefing (web? agente/LLM? pagamentos? upload/exec? multi-tenant? multi-locale?).
3. Para cada dominio aplicavel, materializa **um doc por dominio** na estrutura **FLAT** de `core/security/` — `core/security/{domain-id}.md` (nao subpasta), contendo: funcao no projeto, medidas canonicas mapeadas (declarado vs foresight, marcadas `[declarado|foresight, P0/P1/P2]`), anti-padroes recombinados com o contexto, e respostas aos foresight prompts do dominio. Subpasta `domains/{domain-id}/` (com README/measures/anti-patterns/foresight separados) e opcional e reservada **apenas** quando um dominio for muito denso para caber num unico doc.
4. Marca dominios CONDICIONAIS nao-aplicaveis como `not_applicable` **com justificativa** no `README.md` — nunca os remove do catalogo.
5. Materializa os 4 docs globais: `core/security/_posture-decisions.md` (S1-S3, so em enrich), `_threat-model.md`, `_transversal-invariants.md`, `_owasp-coverage.md`.
6. Aplica os foresight prompts universais (Secao 7) — cada achado com prioridade P0/P1/P2 + status declarado/foresight vive no `{domain-id}.md` do dominio a que pertence (ou no `_threat-model.md` quando transversal), respeitando a doutrina da Secao 6 para gaps P0-foresight.
7. Apresenta sistematizacao preview ao operador antes de gravar (human-gate). Sugere `/canonize core/security/` quando estabilizado — respeitando a doutrina da Secao 6 para gaps P0-foresight.

### 9.2 Pela `lens-16-risks` (Risks — Onda 1)

1. No passo de Consulta ao Portal, consulta tambem esta skill protocolar.
2. Quando `core/security/` esta canonizado no briefing, le **integralmente** como input empirico prioritario.
3. Modela os 12 dominios aplicaveis como threats declarados, cada anti-padrao virando risk com mitigacao.
4. Os foresight-findings P0 viram risks de primeira classe; a doutrina da Secao 6 governa o fechamento.
5. **Finding `security_canonical_not_consulted` severidade `critical`** quando `core/security/` esta canonizado mas a Lente 16 nao o consultou (ignorar a verdade empirica de seguranca e falha bloqueante).

### 9.3 Pelas lentes secundarias e reviewers

- `lens-28-privacy` consome dominios (1)(11)(12); `lens-20-governance` consome (3)(11)(12) — **v1.68.0+:** a Lente 20 e o lar de modelagem da conformidade e consome `core/compliance/` como fonte **primaria** (a obrigacao) e `privacy-compliance.md` + `_posture-decisions.md` (S1) como **secundaria** (a mecanica de protecao que a instancia). Mapeia contra frameworks, RACI e prova auditavel.
- `wave-reviewer`/`spec-reviewer`: dominio aplicavel ausente sem justificativa = finding `security_domain_gap` severidade `medium`; anti-padrao declarado que reaparece sem mitigacao = `unmitigated_security_antipattern` severidade `high`; gap P0-foresight silenciado indevidamente por `/canonize` = `foresight_gap_silenced` severidade `critical`.

### 9.4 Pela camada de implementacao (v1.45.0+)

- `impl-backend` (enricher): quando a task toca superficie sensivel com `core/security/` canonizado, inclui os `{domain}.md` aplicaveis (medidas P0/P1) + `_transversal-invariants.md` no contexto; referencia `security-production-protocol` para o repertorio de controle.
- `impl-executor` (rota empirica, passo 1.5): materializa os controles na superficie sensivel, resolvendo os nomes concretos via Context7.
- `impl-reviewer` (§3.7): verifica fidelidade aos controles P0/P1 canonizados — divergencia sem ADR local = finding `security_fidelity_gap` (severidade `high`); segredo literal hardcoded ou cross-tenant leak = **bloqueio**.
- `impl-orchestrator`: roteia a rota empirica de seguranca por topico canonizado + superficie tocada (sem flag de task nova — seguranca e transversal).

---

## 10. Invariantes desta skill (versionamento)

- **12 dominios + 3 frameworks preservados na integra.** Vocabulario canonico do plugin — nao renomeaveis localmente. Renomeacao exige bump major + migracao.
- **Dominios sao EXTENSIVEIS por projeto (NON-LIMITING).** Esta e a propriedade definidora: um projeto PODE adicionar dominios proprios em `core/security/domains/` quando seu modelo de ameaca expoe uma superficie que o catalogo nao nomeia. O catalogo e ancora, nao teto.
- **Dominios podem ser `not_applicable` com justificativa — nunca removidos.** Especialmente os CONDICIONAIS (7)(8)(9). Marcar com racional, manter no catalogo.
- **Escalas P0/P1/P2 + status declarado/foresight sao fixos.** Reclassificacao de severidade exige bump.
- **Doutrina foresight-gap-nao-silenciado e invariante.** `/canonize` jamais silencia um gap P0-foresight; so a modelagem + propagacao ao briefing o fazem.
- **Anti-padroes sao extensiveis** (projeto adiciona os seus), mas o catalogo base e invariante.

---

## 11. Referencias cruzadas canonicas

- **Skill irma:** `skills/harness-9-dimensions/SKILL.md` — `Permission`/`Control` internos do harness sao a seguranca interna dos agentes que esta skill sintetiza (Domains (4)(8)(9)(12)).
- **Skill irma:** `skills/harness-integration-planes/SKILL.md` — Edge & Admission (②), Identity & Tenancy (⑤), Action via Protocols (⑧), Human Oversight (⑨), Cross-Cutting (⑭) sao as fronteiras externas onde os dominios (2)(3)(4)(5)(10) se materializam.
- **Skill irma:** `skills/agent-evaluation-protocol/SKILL.md` — eval adversarial cruza Domain (8) (red-teaming de prompt injection).
- **Skill irma (a obrigacao regulatoria, v1.68.0+):** `skills/compliance-domains/SKILL.md` — os 12 Compliance Domains declaram **o QUE** cada regime exige; este catalogo carrega **o COMO** de proteger. `/compliance` roda antes de `/security` na cadeia e alimenta o pre-gate S1 + o Domain (11). Racional da reversao do folding em `compliance-domains` §1.1.
- **Lente consumidora primaria:** Lente 16 (Risks) — Onda 1 — destino canonico dos 12 dominios.
- **Lente consumidora:** Lente 28 (Privacy) — Domains (1)(11)(12).
- **Lente consumidora:** Lente 20 (Governance) — Domains (3)(11)(12).
- **Empirical Canonical:** `core/security/` — apontado pelo briefing via `/canonize` quando aprovado; header dos artefatos declara `canonical_topic: security` (fixo — a pasta `security/` mapeia para o canonico `security`, conforme `schemas/core/security-artifact-schema.md` + `hooks/brain_reverse_link_hook.py`).
