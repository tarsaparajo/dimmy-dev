---
parent: skills/devops-production-protocol/SKILL.md
split_axis: parts
discriminator: 04-cd-gitops-e-release
must_read_together_with:
  - skills/devops-production-protocol/SKILL.md
  - skills/devops-production-protocol/parts/01-plataforma-e-ambientes.md
  - skills/devops-production-protocol/parts/02-iac-e-provisionamento.md
  - skills/devops-production-protocol/parts/03-pipelines-ci.md
  - skills/devops-production-protocol/parts/05-operacao-continua-dx-e-custo.md
reading_contract: fragment_of_cohesive_set
---

> **FRAGMENTO do conjunto coeso `cs-devops-production-protocol`.** Este e o Parte 04 de 5. Ler o indice + as 5 partes. Leitura parcial = `partial_substrate_read`.

# Parte 04 — CD, GitOps e Release

Instancia o dominio **(5) CD, GitOps & Progressive Delivery**.

## 1. Fronteira com `system-planes-production-protocol` parte 05 (REFERENCIA, nao duplica)

A **semantica** das estrategias de deploy (blue-green, canary, rolling, shadow), da migracao de schema expand-contract e dos golden signals ja vive em `skills/system-planes-production-protocol/parts/05-operacao-deploy-e-observabilidade.md` — protocolo irmao, no nivel agnostico de framework. Esta parte **nao reescreve** essa semantica; ela cobre a **automacao que a executa**: como o pipeline sobe o deploy progressivo, como o GitOps reconcilia, como o rollback e disparado, como as feature flags separam deploy de release. Quando precisar da semantica (o que e canary, como expand-contract funciona), o agente le a parte 05 do protocolo irmao.

## 2. Rollback-first (invariante #4)

- **Todo deploy tem caminho de volta testado ANTES de subir.** Rollback nao e improviso de incidente — e um caminho projetado e exercitado.
- **Artefato anterior imutavel e disponivel** (parte 03 §2 registry) — rollback e re-promover o digest anterior, nao rebuild.
- **Rollback de schema pensado** — migracao expand-contract (dominio 11, parte 05) garante que o schema da versao anterior ainda serve; rollback de codigo nao quebra em schema novo.
- **Anti-padrao — pipeline sem rollback:** deploy quebra, nao ha volta rapida. Bloqueante P0.

## 3. GitOps posture

- **Estado desejado declarado em git, reconciliado por controller.** O ambiente e uma projecao do que esta no git; um controller (padrao: ArgoCD / Flux — literal via Context7) reconcilia o real ao declarado continuamente.
- **Mudanca so via git.** Nenhuma alteracao manual no cluster/ambiente fora do git. **Anti-padrao — GitOps bypass:** mudanca manual que o controller reconcilia de volta (perdida) ou entra em conflito. Mitigacao: mudanca so por commit + drift detection (parte 02 §6).
- **Quando aplica:** arquetipo container platform (parte 01 §1.4) e o caso canonico; cloud primitives podem usar GitOps para config de aplicacao. PaaS gerenciado geralmente absorve isso na plataforma.

## 4. Release orchestration + progressive delivery

- **Ordem de deploy entre servicos.** Dependencias respeitadas (banco/migracao antes do servico que a usa); health checks entre etapas.
- **Progressive rollout.** Trafego crescente (canary: 1% -> 10% -> 50% -> 100%) com **metricas de saude gateando a progressao** — se o golden signal degrada, para e reverte automaticamente (cruza dominio 9, parte 05). Semantica em system-planes parte 05; a automacao (controller de rollout, ex.: Argo Rollouts/Flagger) aqui.
- **Estrategia por risco:** rolling simples para servicos de baixo risco; canary/blue-green para servicos criticos; big-bang nunca em servico critico (anti-padrao).

## 5. Feature flag wiring (deploy != release)

- **Separacao canonica:** *deploy* poe o codigo em prod (dark); *release* liga a feature para o usuario. Feature flags desacoplam os dois.
- **Consequencia:** trunk-based deployment fica seguro (codigo incompleto sobe atras de flag off); rollout por flag (por %, por tenant, por cohort) sem redeploy; kill-switch instantaneo sem rollback de codigo.
- **Anti-padrao — deploy=release acoplados:** nao da para subir codigo sem expor a feature; toda mudanca vira evento de risco. Mitigacao: feature flags.
- **Fronteira:** o flag como **controle de abuso/custo** (cost-cap, kill-switch de operacao cara) cruza security e dominio 12; aqui e o wiring de entrega.

## 6. Rollback automatico por metrica

- **Trigger de rollback no progressive delivery.** Metricas de saude (erro, latencia p95, saturacao) definem thresholds que, ultrapassados durante o rollout, disparam rollback automatico sem intervencao humana.
- **Deploy marker** (parte 05, dominio 9) correlaciona cada deploy ao seu efeito nas metricas — a base do rollback automatico e da analise de change failure rate (DORA).

> **Fronteira:** a observabilidade que alimenta o rollback automatico, o loop DORA e a resposta a incidente estao na Parte 05. Esta parte cobre COMO o deploy sobe e volta; a Parte 05 cobre como se mede e se opera depois que subiu.
