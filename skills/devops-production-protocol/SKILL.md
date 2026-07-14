---
name: devops-production-protocol
description: "Skill protocolar canonica (v1.44.0+) — protocolo de engenharia para materializar em producao a postura de entrega de um projeto: plataforma e ambientes (arquetipos cloud primitives vs PaaS vs container platform, promotion, parity, ephemeral), IaC e provisionamento (modulos, state, drift, plan gates, policy-as-code, zero ClickOps), pipelines de CI (shapes de workflow, OIDC federation, gates de qualidade e eval, build-once), CD e GitOps e release (controllers, promotion, rollback automatizado, feature flags, progressive delivery) e operacao continua e DX e custo (runbooks, on-call, loop DORA, golden paths, guardrails de custo). Diferente dos protocolos irmaos harness/system-planes (agnosticos de framework), este e a PONTE DE LITERAIS CONCRETOS — nomes de plataforma/ferramenta permitidos no nivel de padrao (GitHub Actions shapes, Terraform/OpenTofu, OIDC, ArgoCD/Flux, arquetipos AWS vs PaaS), com sintaxe exata resolvida em runtime via Context7 + AWS MCPs condicionais. Consumida primariamente por briefing-devops (enrich) e impl-devops (materializacao), secundariamente por lens-23-platform, lens-25-release e impl-reviewer. NAO invocavel diretamente. Referencia (nao duplica) system-planes-production-protocol parte 05 para a semantica de deploy/observabilidade runtime; fronteira mecanica x hardening com security-production-protocol."
non_user_invocable: true
protocol_skill_role: internal_canonical_reference
substrate_status: cohesive_index
cohesive_set_id: cs-devops-production-protocol
split_axis: parts
parts:
  - skills/devops-production-protocol/parts/01-plataforma-e-ambientes.md
  - skills/devops-production-protocol/parts/02-iac-e-provisionamento.md
  - skills/devops-production-protocol/parts/03-pipelines-ci.md
  - skills/devops-production-protocol/parts/04-cd-gitops-e-release.md
  - skills/devops-production-protocol/parts/05-operacao-continua-dx-e-custo.md
reading_contract: cohesive_index_of_set
---

# Skill Protocolar — DevOps & Delivery em Producao

**Tipo:** Skill protocolar interna, nao invocavel diretamente. Indice de conjunto coeso fragmentado por P19.
**Introduzida em:** v1.44.0.
**Consumidor primario:** `briefing-devops` (desenha a postura de entrega ponta a ponta no briefing — consome este protocolo para descrever com fidelidade de producao como o sistema e provisionado, construido, promovido, entregue e operado: IaC e ambientes, pipeline de CI, CD/GitOps, operacao) e `impl-devops` (materializa IaC/workflows/config/runbooks em `{slug}-app/` na fase de implementacao — consome este protocolo como repertorio de praticas concretas).
**Consumidores secundarios:** `lens-23-platform` + `lens-25-release` + `lens-17-observability` (modelagem — refinam a entrega com estas praticas), `impl-reviewer` (verifica que a implementacao materializa as praticas canonizadas — divergencia = `devops_fidelity_gap`).
**Companheiras:** `skills/devops-delivery-domains/SKILL.md` (os 12 DevOps Delivery Domains canonicos que este protocolo instancia em codigo de producao), `skills/system-planes-production-protocol/SKILL.md` (protocolo irmao — parte 05 cobre a semantica de deploy/observabilidade runtime, REFERENCIADA aqui, nunca duplicada), `skills/security-production-protocol/SKILL.md` (v1.45.0+ — fronteira mecanica x hardening: este protocolo possui a mecanica do pipeline, aquele possui os requisitos de hardening).

> **Este arquivo e o INDICE de um conjunto coeso fragmentado por P19.** O conteudo vive em 5 fragmentos sob `skills/devops-production-protocol/parts/`. Para consumir o protocolo completo, **ler o conjunto coeso inteiro** — leitura parcial e detectada como `partial_substrate_read` (severidade critica) pelos revisores. Cada parte abre com banner de fragmento.

---

## 1. Filosofia canonica

A entrega de um sistema a producao e um **produto de engenharia** — nao um passo final improvisado. Entre o codigo que o `impl-executor` escreve e o usuario que o consome existe um tecido de infraestrutura, automacao e operacao que decide se a mudanca chega com seguranca e se volta quando quebra. Este protocolo cobre esse tecido: como a plataforma e provisionada (IaC), como o artefato e construido uma vez e promovido, como o pipeline gateia a mudanca, como o deploy sobe de forma progressiva e reversivel, e como o sistema se observa e se opera em producao.

**A tese central que organiza este protocolo:** *a confiabilidade da entrega mora na automacao reproduzivel e reversivel, nao no heroismo do deploy manual.* Um sistema perfeito atras de um deploy sem rollback, um ambiente snowflake ou um segredo que atravessa o CI em claro e um sistema fragil na fronteira que mais importa — a que o coloca em producao.

**Diferenca dos protocolos irmaos (INVARIANTE DEFINIDORA).** `harness-production-protocol` e `system-planes-production-protocol` sao **agnosticos de framework** — descrevem praticas pelo nome estavel e nunca cravam produto. Este protocolo e diferente por construcao: e a **ponte de literais concretos**, no modelo de `animation-implementation-protocol` do grupo de Design. Ele PERMITE nomes de plataforma/ferramenta **no nivel de padrao** (shapes de GitHub Actions workflow, layout de modulo Terraform/OpenTofu, OIDC federation, controllers ArgoCD/Flux, arquetipos AWS vs PaaS) porque a postura de entrega e inseparavel das ferramentas que a materializam. A **sintaxe exata** (nomes de action, chaves de config, argumentos de recurso) e resolvida em runtime via Context7 (+ AWS MCPs quando stack AWS) no ponto de uso — o protocolo descreve o padrao, o agente resolve o literal atual.

Este protocolo e, por construcao, uma **LENTE DE RECOMENDACAO — nunca de imposicao**. Melhores praticas sao recomendacoes calibradas por trade-off; o operador, a modelagem e os ADRs de stack decidem o que aplicar dado o contexto concreto.

---

## 2. Invariantes deste protocolo

1. **Autocontido.** Doutrina propria e autossuficiente; nao referencia fonte externa de origem.
2. **Ponte de literais concretos (INVARIANTE CENTRAL).** Ao contrario dos protocolos irmaos, PERMITE nomes de plataforma/ferramenta no nivel de padrao. Conceitos duradouros pelo nome estavel (build-once-promote-many, OIDC federation, drift detection, canary, GitOps reconciliation); shapes de ferramenta permitidos (workflow YAML, modulo IaC); **sintaxe literal exata resolvida em runtime via Context7 + AWS MCPs** — nunca cravada aqui como verdade congelada.
3. **Sem codigo executavel completo.** A pratica em prosa, tabelas e shapes esqueleticos — nunca um arquivo de workflow/IaC pronto para copiar. O `impl-devops` materializa o codigo real resolvendo literais em runtime.
4. **Recomendacoes calibradas por custo do erro.** Escolhas (rolling vs canary, silo vs pool de state, monorepo vs multi-repo, IaC completo vs config-as-code de PaaS) sao decisoes de engenharia com trade-off explicito — o protocolo explicita o trade-off e recomenda o default.
5. **Enriquecimento aditivo.** Evolucoes acrescentam, nunca truncam praticas ja canonizadas.
6. **NUNCA `apply`/deploy em infra real.** Este protocolo e os agentes que o consomem PARAM no `plan`/`dry-run`/`validate`. O `apply` contra infraestrutura real e sempre human-gated, fora do agente.
7. **Vocabulario canonico dos dominios preservado.** Os 12 DevOps Delivery Domains mantem os nomes canonicos de `devops-delivery-domains`. Este protocolo os INSTANCIA em codigo de producao, nao os renomeia.

---

## 3. Doutrina Context7 + AWS MCPs (resolucao de literais em runtime)

Consequencia da Invariante 2: **os nomes concretos de action, recurso de IaC, chave de config e comando de plataforma sao resolvidos pelos agentes consumidores no ponto de uso**, nunca cravados aqui.

- **`briefing-devops`** cita o padrao (`pipeline de CI com gates de teste/lint/eval`, `IaC modularizado com plan gate`, `deploy canary com metricas gateando`) e, quando a plataforma foi declarada nos sinais, consulta Context7 para nomear a ferramenta atual. Nunca crava sintaxe.
- **`impl-devops`** resolve os literais concretos via Context7 (docs de GitHub Actions, Terraform/OpenTofu, ArgoCD, etc.) no momento da escrita do artefato. **Quando a stack e AWS** (declarada nos ADRs do Stack Gate), consulta os MCPs AWS condicionais: **AWS Knowledge** (Well-Architected, docs), **AWS IaC** (CloudFormation/CDK/CFN Lint), **AWS IAM** (policies/roles/OIDC trust), **AWS Pricing** (custo).
- **`lens-23-platform`** / **`lens-25-release`**, ao instanciar para a stack decidida, consultam Context7 (fallback web) para os nomes atuais.

> **Regra pratica:** escopo restrito por consulta (uma capacidade por query — ex.: "como configurar OIDC federation entre GitHub Actions e AWS", "como definir uma dead-letter para um job de deploy", "sintaxe de canary no controller de progressive delivery"). Registrar a consulta na evidencia do artefato materializado.

---

## 4. Estrutura do conjunto coeso

| Parte | Arquivo | Conteudo | Dominios que instancia |
|-------|---------|----------|------------------------|
| 01 | `parts/01-plataforma-e-ambientes.md` | Arquetipos de plataforma (cloud primitives / PaaS / hibrido / container platform), criterios de escolha, topologia de ambientes, promotion, parity, ephemeral/preview | (1) Environment Topology, (7) Runtime Platform |
| 02 | `parts/02-iac-e-provisionamento.md` | IaC (layout de modulos, state, workspaces, drift detection, plan gates, policy-as-code), zero ClickOps, IaC em PaaS (config-as-code) | (6) IaC & Provisioning |
| 03 | `parts/03-pipelines-ci.md` | Shapes de pipeline de CI (GitHub Actions como referencia), OIDC federation, gates de qualidade (teste/lint/SAST/eval — integra `ci/eval_workflow.yaml`), artefatos build-once | (2) Source Control, (3) Build & Artifacts, (4) CI & Quality Gates, (8) Config/Secrets/Supply Chain |
| 04 | `parts/04-cd-gitops-e-release.md` | GitOps controllers, promotion entre ambientes, release orchestration, rollback automatizado, feature-flag wiring; REFERENCIA system-planes part 05 para semantica blue-green/canary/expand-contract/golden signals | (5) CD/GitOps/Progressive Delivery |
| 05 | `parts/05-operacao-continua-dx-e-custo.md` | Runbooks, on-call minimo viavel (postura D5), loop DORA, golden paths/scaffolding/dev bootstrap, guardrails de custo (tagging, budget, right-sizing) + crosswalk praticas x 12 dominios | (9) Release Observability, (10) DX & Golden Paths, (11) Data Lifecycle, (12) Cost/FinOps |

---

## 5. Como e consumido (por agente)

### 5.1 Por `briefing-devops` (desenho no briefing)
Le este protocolo integralmente (conjunto coeso — segue `parts[]`). No enrich, usa estas praticas para descrever, no nivel de padrao (com literal resolvido via Context7 quando a plataforma foi declarada), como cada dominio aplicavel se materializa: onde ha IaC e como o state e gerenciado, como o pipeline de CI gateia, como o CD sobe progressivo, como a operacao observa e responde. Preenche a secao "Stack bindings" de cada `{domain}.md` quando a plataforma foi declarada nos sinais.

### 5.2 Por `impl-devops` (materializacao na implementacao)
Le este protocolo integralmente. Resolve os nomes concretos via Context7 (+ AWS MCPs condicionais a stack AWS). Materializa os artefatos reais em `{slug}-app/` (IaC em `infra/`, workflows em `.github/workflows/` ou equivalente, config por ambiente, runbooks em `ops/runbooks/`) conforme os dominios canonizados em `core/devops/` + os ADRs do Stack Gate. **Valida via ladder** (fmt/lint -> validate -> plan/dry-run -> policy) e NUNCA aplica em infra real.

### 5.3 Por `lens-23-platform`, `lens-25-release` e `impl-reviewer`
As lentes refinam a entrega na modelagem com ferramenta concreta (Fase 2 pos-Stack Gate). `impl-reviewer` verifica que a implementacao materializa as praticas canonizadas (build-once, OIDC sem long-lived key, rollback path, ambientes conforme o pre-gate, gates wired, zero ClickOps) — divergencia sem ADR local = finding `devops_fidelity_gap`.

---

## 6. Edges materializados

- **`derived_from`** — cada parte -> este indice (5 edges).
- **`sibling_of`** — cada parte <-> cada outra parte do mesmo split.
- **`cohesive_sets[cs-devops-production-protocol]`** — entrada no indice de conjuntos coesos.
- **`consults_canonical`** (declarado pelos consumidores) — `briefing-devops` / `impl-devops` / `lens-23-platform` / `lens-25-release` / `impl-reviewer` -> esta skill (`consultation_kind: protocol_skill`).

Re-fragmentacao futura (adicionar parte) exige atualizar `must_read_together_with[]` em TODAS as parts + neste indice + tabela §4.

---

## 7. Referencias cruzadas

- **Skill companheira (taxonomia dos 12 dominios):** `skills/devops-delivery-domains/SKILL.md`.
- **Protocolo irmao (semantica de deploy/observabilidade runtime — REFERENCIADA, nao duplicada):** `skills/system-planes-production-protocol/SKILL.md` (parte 05).
- **Protocolo irmao (producao do interior do agente):** `skills/harness-production-protocol/SKILL.md`.
- **Fronteira mecanica x hardening (v1.45.0+):** `skills/security-production-protocol/SKILL.md`.
- **Agentes consumidores:** `agents/briefing/briefing-devops.md`, `agents/implementing/impl-devops.md`, `agents/modeling/wave-7/lens-23-platform.md`, `agents/modeling/wave-7/lens-25-release.md`, `agents/implementing/impl-reviewer.md`.
- **Doutrina MCP/Context7:** `_core/ARCHITECTURAL_PLAYBOOK/secoes/secao-09-mcps-fallbacks.md` §9.
