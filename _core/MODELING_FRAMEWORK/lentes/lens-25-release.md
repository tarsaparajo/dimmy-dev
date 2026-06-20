---
parent: _core/MODELING_FRAMEWORK.md
split_axis: lentes
discriminator: lens-25-release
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

> ⚠️  **FRAGMENTO DE CONJUNTO COESO (P19)** — Este arquivo é uma parte do substrato fragmentado `_core/MODELING_FRAMEWORK.md` (eixo `lentes`, discriminador `lens-25-release`). Ele NÃO é autossuficiente. Para entender o substrato corretamente, leia o conjunto coeso completo via `/brain-query cohesive MODELING_FRAMEWORK` ou abra o índice em `_core/MODELING_FRAMEWORK.md` e siga os `must_read_together_with[]` listados no frontmatter.
>
> **Conjunto coeso:** índice + preâmbulo + 31 lentes + 2 posfácios = 35 arquivos.

> ⚠️  **DEPRECATED em v1.13.0 — Superseded pelo MODELING_PORTAL.**
>
> Esta lente foi materializada em **dois artefatos canonicos** no Portal:
> - `_core/MODELING_PORTAL/core/lens-25-release/taxonomy.md` (termos taxonomicos + filosofia + heuristicas + bibliografia + ferramentas + anti-padroes)
> - `_core/MODELING_PORTAL/core/lens-25-release/axis-cross.md` (eixos + 7 arquetipos + regras invalidas R1-RN + heuristicas de calibracao)
>
> Eixos canonicos de decisao consolidados em `_core/DECISION_AXES_BY_LENS.md` (secao desta lente).
>
> Este arquivo e preservado para referencia historica e source-of-truth da narrativa original. Detalhes em `_core/MODELING_FRAMEWORK/DEPRECATED.md`. Sunset planejado para v2.0.0.


---

## 25) Modelagem de Release Engineering e Entrega Contínua
Modela o caminho entre "código aceito na branch principal" e "usuário usando a mudança", que nenhum CI resolve sozinho. Define **branching strategy** (trunk-based development com branches curtas vs GitFlow com release branches longas vs GitHub Flow) e suas implicações para velocidade, complexidade de merge, estabilidade e cultura de feature flag. Estabelece **cadência de release** explícita (continuous deployment a cada commit, deploy diário, release semanal, release train mensal) coerente com apetite de risco, maturidade de observabilidade e tolerância do mercado. Trata **artifact management** como disciplina — imagens de container versionadas, registry com política de retenção, SBOM (Software Bill of Materials) por build para rastreabilidade de supply chain, assinatura de artefatos, promoção do mesmo artefato entre ambientes (dev → staging → prod) em vez de rebuild por ambiente, garantindo que o que foi testado é o que vai para produção. Formaliza **progressive delivery** como prática padrão, não exceção: **canary releases** (rollout para 1% → 5% → 25% → 100% com métricas de saúde por etapa), **blue-green** (dois ambientes idênticos com switch de tráfego), **shadow traffic** (produção recebe tráfego real mas a resposta é descartada, apenas para medir), **feature flags coordenados com release** (deploy do código separado da ativação da feature, ligação com item 9), **ring deployments** (internal → beta → public por anel de confiança). Modela **release orchestration multi-serviço** quando uma mudança atravessa serviços que precisam ser deployados em ordem ou em janela coordenada, com dependência de schema, compatibilidade de contrato e janela de rollback conjunta. Define **rollback playbook explícito** — não apenas "como reverter o deploy" mas "em que condições revertemos, quem decide, qual é o critério de saída do rollback, o que fazer com dados escritos pela versão revertida, como comunicar". Trata **hotfix process** como caminho separado do release normal, com gates mínimos suficientes para não comprometer qualidade mas rápidos o bastante para incidente real. Modela **deployment frequency, lead time for changes, change failure rate e MTTR** (as quatro métricas DORA) como KPIs do sistema de entrega, não como vaidade — e reconhece que essas métricas são sintoma de maturidade de quase todas as outras lentes (testes, acoplamento, observabilidade, organização). Alimenta e é alimentada por Testes (item 8, cujos gates abrem a porta), Observabilidade (item 17, que detecta regressão em canário), Evolução (item 18, que define o que pode quebrar compatibilidade), Plataforma (item 23, que provisiona os ambientes) e Variabilidade (item 9, que separa release de ativação).

**Eixos de Decisão.** Branching strategy (trunk-based / GitHub Flow / GitFlow / release-branch model). Cadência (continuous deployment / múltiplas deploys por dia / diário / semanal / mensal / release train). Progressive delivery (sem progressive — all-or-nothing / canary manual / canary automático com métricas / + blue-green / + shadow traffic / + ring deployments). Artifact management (rebuild por ambiente — anti-pattern / promoção de artefato / + SBOM / + assinatura / + supply chain attestation). Feature flags como disciplina (não / parcial / sistemica — separação de deploy e ativação, ligação com item 9). Release orchestration multi-serviço (não — cada serviço com seu deploy / coordenação manual via runbook / orquestração automática com dependency graph). Rollback (sem playbook / playbook documentado / + automatizado por alarme / + rollback de schema com migration reversa). Métricas DORA (não medidas / medidas / medidas + targets / + comparação com benchmark de mercado). pipeline de release por superfície (web — deploy contínuo / mobile — TestFlight + internal testing + store review / extensão — Chrome Web Store review / desktop — code signing + notarização + auto-update / plugin WordPress — WordPress.org review se aplicável; ligação com item 31 e Stack Decision Gate).

**Cruzada com Lente 31.** Em produto multi-superfície, esta lente lida com pipelines distintos por superfície e com a coreografia entre eles (release coordenado, política de fragmentação aceita, deprecation policy diferente por superfície). A política transversal de release é decidida na Lente 31 (eixo 7 — estratégia de release coordenado).
