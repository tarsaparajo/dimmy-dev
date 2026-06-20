---
parent: _core/MODELING_FRAMEWORK.md
split_axis: lentes
discriminator: lens-26-analytics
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

> ⚠️  **FRAGMENTO DE CONJUNTO COESO (P19)** — Este arquivo é uma parte do substrato fragmentado `_core/MODELING_FRAMEWORK.md` (eixo `lentes`, discriminador `lens-26-analytics`). Ele NÃO é autossuficiente. Para entender o substrato corretamente, leia o conjunto coeso completo via `/brain-query cohesive MODELING_FRAMEWORK` ou abra o índice em `_core/MODELING_FRAMEWORK.md` e siga os `must_read_together_with[]` listados no frontmatter.
>
> **Conjunto coeso:** índice + preâmbulo + 31 lentes + 2 posfácios = 35 arquivos.

> ⚠️  **DEPRECATED em v1.13.0 — Superseded pelo MODELING_PORTAL.**
>
> Esta lente foi materializada em **dois artefatos canonicos** no Portal:
> - `_core/MODELING_PORTAL/core/lens-26-analytics/taxonomy.md` (termos taxonomicos + filosofia + heuristicas + bibliografia + ferramentas + anti-padroes)
> - `_core/MODELING_PORTAL/core/lens-26-analytics/axis-cross.md` (eixos + 7 arquetipos + regras invalidas R1-RN + heuristicas de calibracao)
>
> Eixos canonicos de decisao consolidados em `_core/DECISION_AXES_BY_LENS.md` (secao desta lente).
>
> Este arquivo e preservado para referencia historica e source-of-truth da narrativa original. Detalhes em `_core/MODELING_FRAMEWORK/DEPRECATED.md`. Sunset planejado para v2.0.0.


---

## 26) Modelagem de Dados de Produto e Experimentação
Modela a disciplina pela qual comportamento de usuário vira evidência quantitativa que governa decisões de produto — distinta de Observabilidade (item 17, que é saúde operacional) e de Dados transacionais (item 3, que é persistência de negócio). Define **taxonomia de eventos de produto** (nomenclatura consistente, propriedades padronizadas, schema por evento, versionamento, governança de quem pode adicionar/alterar eventos) para evitar o caos clássico em que o mesmo ato do usuário é rastreado de três formas diferentes por três times. Modela **pipeline de ingestão** (SDK no cliente, coleta server-side, enriquecimento com contexto de tenant/plano/feature flag, validação de schema, deduplicação, idempotência por event ID) desembocando em **data warehouse ou lakehouse** (Snowflake, BigQuery, Databricks, Redshift) como fonte única de verdade analítica. Trata **modelagem dimensional** (fatos, dimensões, star schema) e **ferramentas de transformação** (dbt, SQL modular versionado, testes de dados, documentação por tabela) como artefatos versionados no mesmo nível de rigor que código de produção. Adota **semantic layer** (Cube, dbt semantic layer, MetricFlow) como camada que define métricas canônicas uma única vez — "usuário ativo", "revenue", "activation rate" — e expõe a dashboards, notebooks, reverse ETL e IA, evitando que cada consumidor calcule a mesma métrica de forma ligeiramente diferente. Formaliza **métricas de produto** em camadas: **north star metric** única que reflete valor entregue; **input metrics** que o time pode influenciar diretamente; **counter metrics** que protegem contra otimização local destrutiva; **guardrail metrics** que não podem degradar mesmo quando o foco é outro; **funis de ativação, retenção, engajamento e monetização** como molduras de análise. Modela **framework de experimentação controlada** (A/B) com rigor estatístico: alocação consistente por unidade (usuário, tenant, device), stratification, **peeking** (olhar resultado antes do tempo) como problema conhecido com mitigação via sequential testing ou alpha spending, cálculo de sample size e MDE (minimum detectable effect), análise de heterogeneidade por segmento (CUPED, variance reduction), detecção de Sample Ratio Mismatch (SRM) como sinal de alocação quebrada, e registro de experimentos em catálogo para evitar colisão entre testes concorrentes. Distingue **A/B clássico** (hipótese binária, tráfego estável, decisão discreta) de **multi-armed bandit** (otimização contínua quando o custo de exploração é alto) de **switchback experiments** (para efeitos de rede ou marketplaces em que alocação por usuário contamina) de **holdouts geográficos** quando randomização fina não é possível. Modela **reverse ETL** como caminho de volta (métricas do warehouse alimentando produto, marketing, suporte, CRM, até operação de agentes), fechando o loop analítico-operacional. Alimenta Experiência (item 5, com evidência sobre uso real), Oportunidades (item 15, com sinais quantitativos), Custo (item 19, com margem por segmento) e é alimentada por Observabilidade (item 17, que compartilha parte da infra de coleta) e Governança (item 20, que regula o que pode ser coletado).

**Eixos de Decisão.** Taxonomia de eventos (informal / convenção documentada / schema por evento + governança / + versionamento e deprecation). Coleta (apenas client-side SDK / + server-side / + CDP — Customer Data Platform / + reverse ETL para fechar loop). Warehouse (sem warehouse — análise direta no OLTP / warehouse como sink / + transformação dbt / + semantic layer). North star metric (não definida / definida / + input metrics / + counter metrics / + guardrail metrics). Framework de experimentação (não / A/B ad hoc / A/B com rigor estatístico / + multi-armed bandit / + switchback / + holdouts geográficos). Postura sobre peeking (sem disciplina / proibido por convenção / mitigado via sequential testing). Catálogo de experimentos (não / sim em planilha / sim em ferramenta dedicada / + governança de colisão entre testes). taxonomia consistente cross-superfície (mesmo evento "user_signed_up" tem o mesmo nome e propriedades em web, mobile, extensão; ligação com item 31 e item 17).
