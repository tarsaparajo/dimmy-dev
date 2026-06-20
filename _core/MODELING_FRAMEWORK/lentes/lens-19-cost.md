---
parent: _core/MODELING_FRAMEWORK.md
split_axis: lentes
discriminator: lens-19-cost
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

> ⚠️  **FRAGMENTO DE CONJUNTO COESO (P19)** — Este arquivo é uma parte do substrato fragmentado `_core/MODELING_FRAMEWORK.md` (eixo `lentes`, discriminador `lens-19-cost`). Ele NÃO é autossuficiente. Para entender o substrato corretamente, leia o conjunto coeso completo via `/brain-query cohesive MODELING_FRAMEWORK` ou abra o índice em `_core/MODELING_FRAMEWORK.md` e siga os `must_read_together_with[]` listados no frontmatter.
>
> **Conjunto coeso:** índice + preâmbulo + 31 lentes + 2 posfácios = 35 arquivos.

> ⚠️  **DEPRECATED em v1.13.0 — Superseded pelo MODELING_PORTAL.**
>
> Esta lente foi materializada em **dois artefatos canonicos** no Portal:
> - `_core/MODELING_PORTAL/core/lens-19-cost/taxonomy.md` (termos taxonomicos + filosofia + heuristicas + bibliografia + ferramentas + anti-padroes)
> - `_core/MODELING_PORTAL/core/lens-19-cost/axis-cross.md` (eixos + 7 arquetipos + regras invalidas R1-RN + heuristicas de calibracao)
>
> Eixos canonicos de decisao consolidados em `_core/DECISION_AXES_BY_LENS.md` (secao desta lente).
>
> Este arquivo e preservado para referencia historica e source-of-truth da narrativa original. Detalhes em `_core/MODELING_FRAMEWORK/DEPRECATED.md`. Sunset planejado para v2.0.0.


---

## 19) Modelagem de Custo e Unit Economics
Modela a economia técnica e operacional do sistema: custo por request, por usuário ativo, por tenant, por transação, por execução de workflow ou por inferência de modelo; custos de infraestrutura (compute, storage, egress, cache), de terceiros (APIs pagas, LLMs, provedores), de suporte e de operação humana; margem por plano e por cliente, break-even por feature, custo marginal de escala, atribuição de custo a bounded contexts, orçamentos com alertas e trade-offs entre custo, performance e experiência. Adota **FinOps como disciplina contínua** — colaboração sistemática entre engenharia, produto e finanças para tornar consumo de nuvem uma variável observada, atribuída, orçada e otimizada, com ciclos de **inform → optimize → operate**. Distingue **showback** (exposição de custo por time/contexto/produto para criar consciência sem implicação orçamentária direta) de **chargeback** (custo é efetivamente alocado contra o orçamento do time), escolhendo o modelo coerente com a maturidade organizacional. Separa **custo fixo** (reservas, licenças, baseline de infraestrutura) de **custo marginal** (o que cresce por unidade de uso — request, usuário, token) e modela a **curva de custo por escala** (onde a economia se degrada, onde aparecem ganhos de escala, onde há cliffs por mudança de tier de provedor). Trata **custo por 1000 requests de LLM** (ou por 1M de tokens de input/output por modelo) como unidade econômica crítica em sistemas com IA, com decomposição entre prompt fixo (system prompt + contexto RAG), input do usuário e output gerado — e com sensibilidade a escolha de modelo, cache de prompt, compressão de contexto, batching e fallback para modelos menores em casos que não exigem o modelo maior. Modela **margem por tenant** como visão operacional (cliente X consome Y de infra + Z de APIs pagas, recebe receita W, margem bruta = W - Y - Z), identificando tenants deficitários que podem exigir mudança de plano, limite de uso ou renegociação. Reconhece que **decisões de UX têm custo** (exibir um gráfico em tempo real vs atualizar a cada 5s muda consumo de compute e banda em ordens de grandeza) e que o trade-off custo × performance × experiência é uma conversa de produto, não só de infra. Alimenta e é alimentada por Plataforma (item 23), Oportunidades (item 15 — unit economics ruim mata mercados que pareciam atrativos) e Posicionamento (item 24 — o preço tem que fazer sentido dada a estrutura de custo).

**Eixos de Decisão.** Granularidade de unit economics (custo total apenas / custo por request / custo por tenant / custo por feature / custo por jornada de usuário). Postura FinOps (sem disciplina / showback informal / showback formal / chargeback). Tagging para atribuição (sem tags / tags por ambiente / tags por bounded context / tags por bounded context + feature + tenant). Postura sobre custo de IA (não tratado / monitorado em agregado / monitorado por tenant + feature / monitorado + caps automáticos por categoria, ligação com item 16). Política de orçamento (sem budgets / budgets por mês / budgets com alertas em 50/80/100% / budgets com kill switches automáticos). Modelagem de margem (não / por plano / por tenant / por tenant + feature). Trade-off UX × custo (não considerado / considerado em decisões grandes / instrumentado por feature). custo por superfície (cada superfície tem economia diferente — mobile tem comissão de loja em IAP, plugin WordPress pode ter modelo de licença anual, webhook receivers têm custo de garantia de entrega; ligação com item 31).
