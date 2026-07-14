---
parent: skills/security-production-protocol/SKILL.md
split_axis: parts
discriminator: 04-segredos-e-supply-chain
must_read_together_with:
  - skills/security-production-protocol/SKILL.md
  - skills/security-production-protocol/parts/01-identidade-authn-e-sessao.md
  - skills/security-production-protocol/parts/02-superficie-web-e-headers.md
  - skills/security-production-protocol/parts/03-abuso-input-e-sandboxing.md
  - skills/security-production-protocol/parts/05-observabilidade-de-seguranca-e-resposta.md
reading_contract: fragment_of_cohesive_set
---

> **FRAGMENTO do conjunto coeso `cs-security-production-protocol`.** Parte 04 de 5. Ler o indice + as 5 partes. Leitura parcial = `partial_substrate_read`.

# Parte 04 — Segredos e Supply Chain

Instancia os dominios **(4) Secrets & Key Management** e **(1) Data Protection & Access Control**. **Fronteira central mecanica x hardening com `devops-production-protocol`.**

## 1. Secret management (REQUISITOS de hardening)

- Segredos vivem em **secret manager / vault**; NUNCA em repo, log de CI, bundle ou artefato — sempre por referencia. (O anti-padrao "secret em claro no pipeline" e catastrofico.)
- **Rotacao** possivel e exercitada; escopo minimo por segredo; envelope encryption para segredos em repouso.
- **Fronteira:** o REQUISITO (onde o segredo pode existir, escopo, rotacao) e daqui; a MECANICA (como o secret manager e wired no pipeline, como a config e injetada em runtime) esta no `devops-production-protocol` parte 03 (`config-secrets-supply-chain`). Este protocolo declara "o segredo NUNCA atravessa o CI em claro"; o devops implementa a injecao por referencia.

## 2. OIDC > chaves long-lived (REQUISITO)

- O acesso da app/pipeline a nuvem usa **credencial efemera (OIDC federation)**, NUNCA long-lived access keys. O REQUISITO de nao-existencia de chave long-lived e daqui; a MECANICA da federacao OIDC no pipeline esta no `devops-production-protocol` parte 03.

## 3. Supply-chain hardening (REQUISITOS de CI)

- **Dependency scanning** — o que o scan deve exigir/bloquear (severidade, CVE conhecida, licenca proibida) e REQUISITO daqui; a MECANICA de rodar o scan como step de CI esta no `devops-production-protocol` parte 03.
- **Secret scanning** — o gate de secret scanning e obrigatorio (REQUISITO); bloqueia merge/push com segredo detectado.
- **SAST** — analise estatica de seguranca como requisito de gate.
- **SLSA posture** — nivel de proveniencia/build integrity como controle (build hermetico, SBOM assinado); REQUISITO daqui, mecanica de build no devops parte 03.
- **Branch protection como controle de integridade** — required reviews + required checks + no direct push em main sao **controles de seguranca** (impedem introducao nao-revisada de codigo), nao so higiene de workflow; REQUISITO daqui, mecanica de configuracao no devops parte 03 (`source-control-delivery-workflow`).

## 4. Data protection & access control (dominio 1)

- **Row-Level Security (RLS)** no proprio engine de dados (nao so no app) — defense in depth.
- **Tenant/owner isolation** — `tenant_id`/`owner_id` como dimensao obrigatoria em toda query e escrita; derivado do token, nunca do payload (anti-padrao: `owner_id` confiado do corpo).
- **IDOR/BOLA prevention** — nunca confiar em id vindo do cliente sem checar propriedade.
- **Least-privilege no DB** — role de conexao com o minimo de grants; app nunca conecta como superuser.
- **Encryption at-rest e in-transit** (TLS ponta a ponta — cruza Parte 02; campos sensiveis com envelope encryption).
- **Right To Be Forgotten (RTBF)** — apagamento real com propagacao a backups/caches/replicas/indices/vector stores (anti-padrao: soft-delete cosmetico que deixa PII).

**Foresight (por dominio):** qual chave/segredo seria catastrofico se exposto no bundle/log — e ele pode acabar la por algum caminho? O CI usa long-lived keys ou OIDC efemero? Qual recurso pode ser acessado pelo owner/tenant errado se UM filtro de propriedade falhar em UM caminho (export, cache, webhook, search index, relatorio)? Apos um RTBF, em quantos lugares fisicos o dado ainda existe?

> Para detalhamento na modelagem (Lente 16 — Risks + Lente 20 — Governance + Lente 23 — Platform): os controles viram threats/mitigacoes; a mecanica de pipeline correspondente e modelada na Lente 25 (Release) via `core/devops/`.
