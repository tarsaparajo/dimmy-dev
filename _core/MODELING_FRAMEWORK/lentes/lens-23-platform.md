---
parent: _core/MODELING_FRAMEWORK.md
split_axis: lentes
discriminator: lens-23-platform
reading_contract: fragment_of_cohesive_set
cohesive_set_id: cs-modeling-framework
must_read_together_with:
  - _core/MODELING_FRAMEWORK/preambulo/fluxo-de-dados-e-particao.md
  - _core/MODELING_FRAMEWORK/lentes/lens-01-domain.md
  - _core/MODELING_FRAMEWORK/lentes/lens-02-requirements.md
  - _core/MODELING_FRAMEWORK/lentes/lens-03-data.md
  - _core/MODELING_FRAMEWORK/lentes/lens-04-behavior.md
  - _core/MODELING_FRAMEWORK/lentes/lens-05-experience.md
  - _core/MODELING_FRAMEWORK/lentes/lens-06-ui-macro.md
  - _core/MODELING_FRAMEWORK/lentes/lens-07-components.md
  - _core/MODELING_FRAMEWORK/lentes/lens-08-tests.md
  - _core/MODELING_FRAMEWORK/lentes/lens-09-variability.md
  - _core/MODELING_FRAMEWORK/lentes/lens-10-structural.md
  - _core/MODELING_FRAMEWORK/lentes/lens-11-events.md
  - _core/MODELING_FRAMEWORK/lentes/lens-12-integrations.md
  - _core/MODELING_FRAMEWORK/lentes/lens-13-orchestration.md
  - _core/MODELING_FRAMEWORK/lentes/lens-14-coupling.md
  - _core/MODELING_FRAMEWORK/lentes/lens-15-opportunities.md
  - _core/MODELING_FRAMEWORK/lentes/lens-16-risks.md
  - _core/MODELING_FRAMEWORK/lentes/lens-17-observability.md
  - _core/MODELING_FRAMEWORK/lentes/lens-18-evolution.md
  - _core/MODELING_FRAMEWORK/lentes/lens-19-cost.md
  - _core/MODELING_FRAMEWORK/lentes/lens-20-governance.md
  - _core/MODELING_FRAMEWORK/lentes/lens-21-harness.md
  - _core/MODELING_FRAMEWORK/lentes/lens-22-systems.md
  - _core/MODELING_FRAMEWORK/lentes/lens-23-platform.md
  - _core/MODELING_FRAMEWORK/lentes/lens-24-positioning.md
  - _core/MODELING_FRAMEWORK/lentes/lens-25-release.md
  - _core/MODELING_FRAMEWORK/lentes/lens-26-analytics.md
  - _core/MODELING_FRAMEWORK/lentes/lens-27-teams.md
  - _core/MODELING_FRAMEWORK/lentes/lens-28-privacy.md
  - _core/MODELING_FRAMEWORK/lentes/lens-29-content.md
  - _core/MODELING_FRAMEWORK/lentes/lens-30-support.md
  - _core/MODELING_FRAMEWORK/lentes/lens-31-surfaces.md
  - _core/MODELING_FRAMEWORK/posfacio-camada-meta.md
  - _core/MODELING_FRAMEWORK/posfacio-gates.md
---

> ⚠️  **FRAGMENTO DE CONJUNTO COESO (P19)** — Este arquivo é uma parte do substrato fragmentado `_core/MODELING_FRAMEWORK.md` (eixo `lentes`, discriminador `lens-23-platform`). Ele NÃO é autossuficiente. Para entender o substrato corretamente, leia o conjunto coeso completo via `/brain-query cohesive MODELING_FRAMEWORK` ou abra o índice em `_core/MODELING_FRAMEWORK.md` e siga os `must_read_together_with[]` listados no frontmatter.
>
> **Conjunto coeso:** índice + preâmbulo + 31 lentes + 2 posfácios = 35 arquivos.

> ⚠️  **DEPRECATED em v1.13.0 — Superseded pelo MODELING_PORTAL.**
>
> Esta lente foi materializada em **dois artefatos canonicos** no Portal:
> - `_core/MODELING_PORTAL/core/lens-23-platform/taxonomy.md` (termos taxonomicos + filosofia + heuristicas + bibliografia + ferramentas + anti-padroes)
> - `_core/MODELING_PORTAL/core/lens-23-platform/axis-cross.md` (eixos + 7 arquetipos + regras invalidas R1-RN + heuristicas de calibracao)
>
> Eixos canonicos de decisao consolidados em `_core/DECISION_AXES_BY_LENS.md` (secao desta lente).
>
> Este arquivo e preservado para referencia historica e source-of-truth da narrativa original. Detalhes em `_core/MODELING_FRAMEWORK/DEPRECATED.md`. Sunset planejado para v2.0.0.


---

## 23) Modelagem de Plataforma e Infraestrutura de Execução
Modela a camada concreta onde o sistema roda, de forma agnóstica de provedor mas explícita em decisões estruturais: escolha de provedor(es) de cloud, edge ou on-premise e racional da escolha, modelo organizacional de contas/projetos/assinaturas e sua hierarquia (separação prod, staging, dev, sandbox, cliente-específico), topologia de rede (regiões, zonas de disponibilidade, VPCs e equivalentes, subnets públicas e privadas, peering, conectividade híbrida, endpoints privados para serviços gerenciados), estratégia multi-região e multi-conta (ativo-ativo, ativo-passivo, isolamento por tenant, failover regional, replicação de dados entre regiões, latência geográfica por público-alvo), escolha entre primitivas equivalentes do provedor (contêineres orquestrados vs serverless vs VMs; bancos relacionais gerenciados vs NoSQL vs serverless; filas vs streams vs pub/sub), Infrastructure as Code como fonte da verdade (ferramenta escolhida, estrutura de módulos, versionamento, revisão, drift detection, pipelines de aplicação de mudança), segurança de plataforma (identidade e acesso com least privilege no nível de infra, gestão de segredos, criptografia em repouso e em trânsito, gestão de certificados, WAF, proteção DDoS, hardening de imagens base), primitivas de observabilidade do provedor e como se integram à modelagem de observabilidade do produto (item 17), estratégia de custo no nível de plataforma (reservas, savings plans, spot, rightsizing, tagging para atribuição), fronteira explícita entre o que é responsabilidade da plataforma (compartilhada entre produtos) e o que é responsabilidade de cada produto, modelo de sandbox e ambientes efêmeros para desenvolvimento, e o acoplamento consciente a serviços proprietários do provedor vs estratégia de portabilidade.

**Eixos de Decisão.** Categoria de execução (containers em Kubernetes / containers em PaaS — ECS, Cloud Run / serverless functions / VMs / PaaS gerenciado — Render, Fly.io, Railway, Vercel / mistura — serverless para APIs leves + containers para core). Modelo de provedor (single-cloud / multi-cloud deliberado / hybrid cloud / on-premise + cloud). IaC (sem IaC — provisioning manual / IaC parcial em staging / IaC completo via Terraform/Pulumi/CDK / IaC + drift detection + GitOps). Topologia de rede (public-facing flat / public + private subnets / + VPC peering entre contas / + service mesh / + zero-trust networking). Estratégia multi-região (single-região / multi-região ativo-passivo / ativo-ativo / + isolamento por tenant em região específica). Postura edge (não / CDN apenas / edge functions para lógica simples / edge para parte significativa do compute). Postura sobre lock-in (lock-in deliberado em troca de produtividade / abstrações para portabilidade — wrapper interno / multi-cloud verdadeiro). Sandbox e ambientes efêmeros (apenas dev/staging/prod / + branches review apps / + ambientes per-PR / + ambientes per-feature persistentes).
