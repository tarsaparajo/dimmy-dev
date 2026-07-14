---
parent: skills/devops-production-protocol/SKILL.md
split_axis: parts
discriminator: 03-pipelines-ci
must_read_together_with:
  - skills/devops-production-protocol/SKILL.md
  - skills/devops-production-protocol/parts/01-plataforma-e-ambientes.md
  - skills/devops-production-protocol/parts/02-iac-e-provisionamento.md
  - skills/devops-production-protocol/parts/04-cd-gitops-e-release.md
  - skills/devops-production-protocol/parts/05-operacao-continua-dx-e-custo.md
reading_contract: fragment_of_cohesive_set
---

> **FRAGMENTO do conjunto coeso `cs-devops-production-protocol`.** Este e o Parte 03 de 5. Ler o indice + as 5 partes. Leitura parcial = `partial_substrate_read`.

# Parte 03 — Pipelines de CI

Instancia os dominios **(2) Source Control & Delivery Workflow**, **(3) Build, Artifacts & Registry**, **(4) CI & Quality Gates** e a mecanica de **(8) Config, Secrets & Supply Chain**.

## 1. Source control workflow (dominio 2)

- **Trunk-based como default para CD.** Branches curtas + integracao continua em main; feature flags (parte 04 §5) desacoplam deploy de release. Compativel com postura D3 continuous deployment/delivery.
- **Branch protection.** Main protegida: required status checks (os gates §3), revisao obrigatoria, sem push direto.
- **CODEOWNERS** roteia revisao por area em repos multi-time.
- **Conventional commits** quando o release automatizado deriva versao/changelog do historico.
- **Merge queue** serializa merges em repos de alto trafego, mantendo main sempre verde.
- **Anti-padrao — branches longevas em CD trunk-based:** integracao adiada, merge hell. Mitigacao: feature flags + branches curtas.

## 2. Build reproduzivel e build-once (dominio 3)

- **Build-once-promote-many (invariante #1).** O artefato e construido UMA vez no CI e o MESMO digest e promovido por todos os ambientes. Nunca rebuild por ambiente (anti-padrao: divergencia entre staging e prod).
- **Reproducibilidade.** Lockfiles commitados, versoes pinadas, build hermetico quando possivel — mesma entrada, mesmo artefato.
- **Imagens por digest, nao tag mutavel.** Container referenciado por digest imutavel; `latest` e anti-padrao (rollback impossivel, deploy nao-deterministico).
- **Registry versionado** com retencao e imutabilidade; o artefato da versao anterior existe para rollback (parte 04 §2).
- **Rastreio ao commit.** Versao do artefato derivada do commit — dado o que esta em prod, aponta-se o commit exato.
- **SBOM/proveniencia** gerados no build (cruza dominio 8 e security supply-chain).

## 3. Gates de qualidade (dominio 4)

O CI e a fronteira de admissao do codigo. Integra os artefatos de verificacao de outras disciplinas num unico gate de merge:

- **Disparo:** PR + push em main. Nenhuma mudanca sem verificacao.
- **Gates canonicos:** teste (unit/integration/e2e do `impl-executor`), lint/format, type-check, analise estatica (Lente 32 — thresholds de complexity/duplication), gate de seguranca (secret/dependency/SAST scanning — mecanica aqui, requisitos em security).
- **Gate de eval — integracao com `impl-eval-executor`.** Quando ha componente estocastico, o CI **integra** `{slug}-app/ci/eval_workflow.yaml` (materializado pelo `impl-eval-executor`) **sem reescreve-lo** — o `impl-devops` referencia/orquestra esse workflow no pipeline de CI, respeitando os thresholds ja definidos la (regression_rate, cost_per_eval, p95, adversarial_pass_rate). A fronteira e clara: eval workflow e do `impl-eval-executor`; o pipeline de CI que o invoca e do `impl-devops`.
- **Required checks bloqueantes.** Gate que reprova bloqueia merge — nunca advisory. Anti-padrao: check falha mas merge acontece.
- **Caching** de dependencias/build/layers — CI rapido; dev nao pula o CI por lentidao.
- **Flakiness management:** deteccao + quarentena de testes instaveis; nunca mascaramento com retry infinito.
- **Matrix builds** para multi-versao/multi-plataforma quando aplicavel.

## 4. Shape de pipeline (GitHub Actions como referencia concreta)

O protocolo PERMITE citar shapes (Invariante 2). GitHub Actions e a referencia canonica (a escolha concreta e do Stack Gate; sintaxe via Context7):

- **Estrutura:** workflow por gatilho (PR / push main / release); jobs paralelos por dimensao (test, lint, build, security-scan); dependencia entre jobs (`needs`); matrix quando aplicavel.
- **Reusable workflows / composite actions** para DRY entre repos/pipelines.
- **Caching** nativo de deps e build.
- **Concurrency control** para cancelar runs obsoletos do mesmo PR.
- Equivalentes em outros providers (GitLab CI, CircleCI, Buildkite) seguem o mesmo shape logico — o `impl-devops` resolve a sintaxe do provider decidido via Context7.

## 5. OIDC federation e secrets no pipeline (mecanica do dominio 8)

- **OIDC federation > long-lived keys (invariante #3).** O pipeline autentica na nuvem via OIDC (token efemero por run), NUNCA com access keys estaticas armazenadas como secret do CI. Chave estatica vazada = acesso permanente; token OIDC expira. Em AWS, o `impl-devops` consulta o AWS IAM MCP para o trust policy do OIDC provider.
- **Secrets como referencia, nunca valor.** Segredos vivem em secret manager / secret store do CI; o workflow referencia, nunca contem o valor literal. Anti-padrao catastrofico: secret em repo ou log de CI.
- **Secret scanning gate** roda no CI (mecanica); o **requisito** (o que e considerado secret, severidade) vem de security.
- **Config por ambiente injetada em runtime** — o artefato build-once nao carrega config de ambiente; a config e injetada no deploy (parte 04) a partir de config-as-code (parte 02 §4).
- **Least-privilege da role de deploy** — mecanica: a role assumida via OIDC tem escopo minimo. O requisito de least-privilege vem de `security-domains` (authorization-privilege / secrets-key-management).

> **Fronteira com Security (v1.45.0+):** esta parte possui a MECANICA (como o OIDC federa, como o scan roda, onde a config e injetada). Os REQUISITOS de hardening (o que o scan deve exigir, o escopo minimo da role, postura SLSA) vivem em `security-production-protocol` parte 04. Cross-referenciados; nenhum duplica o outro.

> **Fronteira com Parte 04:** o que acontece DEPOIS do gate verde (promotion, CD, rollback) esta na Parte 04. Esta parte cobre o que gateia a mudanca ANTES do merge/deploy.
