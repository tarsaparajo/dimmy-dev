---
parent: skills/devops-production-protocol/SKILL.md
split_axis: parts
discriminator: 05-operacao-continua-dx-e-custo
must_read_together_with:
  - skills/devops-production-protocol/SKILL.md
  - skills/devops-production-protocol/parts/01-plataforma-e-ambientes.md
  - skills/devops-production-protocol/parts/02-iac-e-provisionamento.md
  - skills/devops-production-protocol/parts/03-pipelines-ci.md
  - skills/devops-production-protocol/parts/04-cd-gitops-e-release.md
reading_contract: fragment_of_cohesive_set
---

> **FRAGMENTO do conjunto coeso `cs-devops-production-protocol`.** Este e o Parte 05 de 5. Ler o indice + as 5 partes. Leitura parcial = `partial_substrate_read`.

# Parte 05 — Operacao Continua, DX e Custo

Instancia os dominios **(9) Release Observability & Incident**, **(10) Developer Experience & Golden Paths**, **(11) Data Lifecycle Operations** e **(12) Cost Guardrails & FinOps**.

## 1. Observabilidade de release + DORA (dominio 9)

- **Golden signals wired por release.** Latencia, trafego, erro, saturacao instrumentados e correlacionados ao deploy (a semantica de golden signals vive em `system-planes-production-protocol` parte 05, referenciada; aqui e o wiring por release).
- **Deploy markers.** Cada deploy marca a observabilidade — correlacao release <-> regressao. Base do rollback automatico (parte 04 §6) e do change failure rate.
- **Metricas DORA medidas e visiveis:** deployment frequency, lead time for changes, change failure rate, MTTR. Sao o instrumento canonico de saude da entrega — distintas da observabilidade de runtime da aplicacao (Lente 17).
- **Error budget gating** — orcamento de erro (cruza SLO da Lente 17) que bloqueia deploy arriscado quando esgotado.

## 2. Resposta a incidente + on-call (dominio 9, calibrado por D5)

- **Runbook por classe de incidente.** Incidente nao vira improviso as 3h — cada classe tem runbook versionado (docs-as-code, §3). Anti-padrao: on-call sem runbook.
- **On-call dimensionado pela postura D5:**
  - **D5 time dedicado/on-call:** rotacao formal, escalonamento, paging.
  - **D5 solo/dev-operado:** automacao maxima + alertas acionaveis + runbooks self-service; a superficie operacional e minimizada por design (rollback automatico, self-healing) porque nao ha plantao 24/7.
  - **D5 managed/terceirizado:** SLA do provedor + runbook de escalacao ao terceiro.
- **Postmortem** sem culpa; incidente vira caso de regressao (cruza `impl-eval-executor` regression golden) e melhoria de runbook.

## 3. Developer Experience e golden paths (dominio 10)

- **Bootstrap local em um comando.** `make dev` / devcontainer / task runner sobe o ambiente; sem "funciona na minha maquina". Anti-padrao mitigado por ambiente local reproduzivel.
- **Golden paths documentados** — caminho pavimentado para tarefas comuns (criar servico, adicionar endpoint, subir feature) — mata conhecimento tribal.
- **Scaffolding/templates** — geradores produzem estrutura padronizada; padronizacao por construcao, nao por revisao manual.
- **Docs-as-code** — runbooks, ADRs, golden paths versionados junto ao codigo.
- **Tooling definitions** — ferramentas de dev padronizadas e versionadas (devcontainer, Makefile, task runner, pre-commit hooks).

## 4. Data lifecycle operations (dominio 11)

- **Migracao expand-contract** (semantica em system-planes parte 05, referenciada): mudanca de schema em fases compativeis (expand -> migrate -> contract), nunca breaking em um passo — garante que rollback de codigo (parte 04 §2) nao quebra em schema.
- **Migracao acoplada ao deploy**, ordenada em relacao ao deploy de codigo, rodando no pipeline.
- **Backup automatizado + restore testado.** Backup com retencao; **restore exercitado periodicamente** (backup nunca restaurado nao existe). RPO/RTO **medidos**, nao presumidos.
- **Disaster recovery** com RPO/RTO por criticidade.
- **Seeding entre ambientes** sem vazar PII de prod (cruza dominio 1 e privacy).

## 5. Cost guardrails e FinOps (dominio 12)

- **Budgets + alertas** por ambiente/projeto, alertando antes do estouro.
- **Tagging/atribuicao** — todo recurso taggeado (via policy-as-code, parte 02 §7); custo atribuivel a time/ambiente/feature (showback/chargeback).
- **Right-sizing por ambiente** — nao-prod nao paga como prod; scale-to-zero em ambientes ociosos; cleanup de efemeros orfaos (parte 01 §4).
- **Cost gates no pipeline** — estimativa de custo de mudanca de infra no `plan` (ex.: analise de custo do IaC no PR; em AWS, AWS Pricing MCP).
- **Anti-padrao — custo sem guardrail:** autoscaling sem teto vira Denial-of-Wallet acidental (cruza dominio 7 §5 e security abuse/DoS). Mitigacao: budget + limite de scale + cost-cap como tripwire.

## 6. Crosswalk praticas x 12 dominios

| Dominio | Praticas-chave (partes) |
|---------|-------------------------|
| (1) Environment Topology | ambientes nomeados, parity, promotion, ephemeral (P01 §2-4) |
| (2) Source Control Workflow | trunk-based, branch protection, CODEOWNERS, merge queue (P03 §1) |
| (3) Build & Artifacts | build-once, digest imutavel, registry, rastreio ao commit (P03 §2) |
| (4) CI & Quality Gates | gates bloqueantes, eval workflow integrado, caching, flakiness (P03 §3) |
| (5) CD/GitOps/Progressive | rollback-first, GitOps, canary, feature flags (P04) |
| (6) IaC/Provisioning/Drift | IaC fonte da verdade, state, drift, plan gates, policy-as-code (P02) |
| (7) Runtime Platform/Scaling | arquetipo, placement, autoscaling, HA (P01 §1,5) |
| (8) Config/Secrets/Supply Chain | OIDC, secrets como referencia, config em runtime (P03 §5) |
| (9) Release Observability/Incident | golden signals, DORA, deploy markers, runbooks, on-call (§1-2) |
| (10) DX/Golden Paths | bootstrap, golden paths, scaffolding, docs-as-code (§3) |
| (11) Data Lifecycle | expand-contract, backup/restore testado, DR (§4) |
| (12) Cost/FinOps | budgets, tagging, right-sizing, cost gates (§5) |

> **Fronteiras recapituladas:** semantica de deploy/golden-signals/expand-contract -> `system-planes-production-protocol` parte 05 (referenciada). Requisitos de hardening -> `security-production-protocol`. Eval workflow -> `impl-eval-executor` (`ci/eval_workflow.yaml`, integrado em P03 §3). LLMOps CI -> `harness-production-protocol`. Este protocolo possui a automacao de entrega que orquestra tudo isso.
