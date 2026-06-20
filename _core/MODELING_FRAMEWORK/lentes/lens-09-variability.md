---
parent: _core/MODELING_FRAMEWORK.md
split_axis: lentes
discriminator: lens-09-variability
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

> ⚠️  **FRAGMENTO DE CONJUNTO COESO (P19)** — Este arquivo é uma parte do substrato fragmentado `_core/MODELING_FRAMEWORK.md` (eixo `lentes`, discriminador `lens-09-variability`). Ele NÃO é autossuficiente. Para entender o substrato corretamente, leia o conjunto coeso completo via `/brain-query cohesive MODELING_FRAMEWORK` ou abra o índice em `_core/MODELING_FRAMEWORK.md` e siga os `must_read_together_with[]` listados no frontmatter.
>
> **Conjunto coeso:** índice + preâmbulo + 31 lentes + 2 posfácios = 35 arquivos.

> ⚠️  **DEPRECATED em v1.13.0 — Superseded pelo MODELING_PORTAL.**
>
> Esta lente foi materializada em **dois artefatos canonicos** no Portal:
> - `_core/MODELING_PORTAL/core/lens-09-variability/taxonomy.md` (termos taxonomicos + filosofia + heuristicas + bibliografia + ferramentas + anti-padroes)
> - `_core/MODELING_PORTAL/core/lens-09-variability/axis-cross.md` (eixos + 7 arquetipos + regras invalidas R1-RN + heuristicas de calibracao)
>
> Eixos canonicos de decisao consolidados em `_core/DECISION_AXES_BY_LENS.md` (secao desta lente).
>
> Este arquivo e preservado para referencia historica e source-of-truth da narrativa original. Detalhes em `_core/MODELING_FRAMEWORK/DEPRECATED.md`. Sunset planejado para v2.0.0.


---

## 9) Modelagem de Variabilidade e Configuração
Baseada em **Data-Driven Configuration**. Modela o que pode mudar por plano, tenant, usuário, contexto, ambiente, feature flag, experimento (A/B), regra comercial ou decisão operacional, com hierarquia de precedência entre níveis (global → tenant → usuário), resolução de conflitos, latência de propagação e governança sobre quem altera cada nível, sem alterar código diretamente. Distingue **entitlements** (o que cada cliente comprou e pode usar — features ligadas a produtos, add-ons, limites quantitativos, grace periods, efeitos de billing status) de **feature flags** (rollout progressivo, segmentação por tier, kill switches, experimentos) de **policies** (regras de autorização, compliance e decisão contextual multi-fator). Trata **policy-as-data** como camada desacoplada da lógica de negócio, permitindo que regras de "quem pode aprovar, que dados pode ver, que automações pode executar, que combinações de risco exigem revisão humana" sejam governadas por dados externos à aplicação e reutilizadas entre API, UI, workers, pipelines e agentes. Modela **tiering de tenants** como configuração que dirige não só features de UI mas topologia operacional — nível de isolamento, região permitida, política de retenção, perfil de escalabilidade, SLO aplicável, fila/pool de workers atribuído, modo de backup, nível de auditoria. Inclui **runtime control** de produto (percentual de rollout, thresholds operacionais, fallback provider, timeouts por integração, limites de retry, circuit breaker policy, comportamento de degradação, flags de emergência por tenant) com validadores de configuração e rollback automático associado a alarmes. Cobre também **produto schema-driven**, em que UI (form schema, UI schema), workflows (workflow schema) e comportamento de agentes (agent prompt profile, model selection policy, tool access policy, guardrail profile, output contract) são dirigidos por metamodelo configurável por tenant — e **AI runtime configuration**, em que prompts, seleção de modelo, temperatura, guardrails e fallbacks são gerenciados fora do código, com rollout gradual, segmentação por audiência, aprovações para mudanças em targeting e comparação de variações por custo, latência e métricas de satisfação. Cobre **Metadata-Driven**.

**Eixos de Decisão.** Separação entre entitlements / feature flags / policies (sem distinção — tudo via flags / distinção lógica mas mesma ferramenta / distinção física com ferramentas diferentes por tipo). Hierarquia de precedência (única — global / global → tenant / global → tenant → usuário → contexto). Política de propagação (eager — push para todos os clientes / lazy — pull no próximo request / híbrido com cache TTL). Modelo de policy engine (policies no código / OPA externo / Cedar / Casbin / próprio). Postura schema-driven (não / parcial em formulários dinâmicos por tenant / completa — UI, workflows e agentes dirigidos por schema). Tiering de tenants (sem tiers / tiers só de features / tiers de features + topologia operacional, ligação com item 23). AI runtime config (não — prompts hard-coded / prompts versionados em arquivo / prompts gerenciados externamente como artefato de primeira classe, ligação com item 21). Validação de mudança de configuração (sem validação / validação de schema / validação de schema + dry-run em staging / validação + dry-run + rollback automático por alarme).
