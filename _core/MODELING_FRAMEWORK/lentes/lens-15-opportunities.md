---
parent: _core/MODELING_FRAMEWORK.md
split_axis: lentes
discriminator: lens-15-opportunities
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

> ⚠️  **FRAGMENTO DE CONJUNTO COESO (P19)** — Este arquivo é uma parte do substrato fragmentado `_core/MODELING_FRAMEWORK.md` (eixo `lentes`, discriminador `lens-15-opportunities`). Ele NÃO é autossuficiente. Para entender o substrato corretamente, leia o conjunto coeso completo via `/brain-query cohesive MODELING_FRAMEWORK` ou abra o índice em `_core/MODELING_FRAMEWORK.md` e siga os `must_read_together_with[]` listados no frontmatter.
>
> **Conjunto coeso:** índice + preâmbulo + 31 lentes + 2 posfácios = 35 arquivos.

> ⚠️  **DEPRECATED em v1.13.0 — Superseded pelo MODELING_PORTAL.**
>
> Esta lente foi materializada em **dois artefatos canonicos** no Portal:
> - `_core/MODELING_PORTAL/core/lens-15-opportunities/taxonomy.md` (termos taxonomicos + filosofia + heuristicas + bibliografia + ferramentas + anti-padroes)
> - `_core/MODELING_PORTAL/core/lens-15-opportunities/axis-cross.md` (eixos + 7 arquetipos + regras invalidas R1-RN + heuristicas de calibracao)
>
> Eixos canonicos de decisao consolidados em `_core/DECISION_AXES_BY_LENS.md` (secao desta lente).
>
> Este arquivo e preservado para referencia historica e source-of-truth da narrativa original. Detalhes em `_core/MODELING_FRAMEWORK/DEPRECATED.md`. Sunset planejado para v2.0.0.


---

## 15) Modelagem de Oportunidades
Modela onde o sistema pode expandir: novos produtos, planos, automações futuras, módulos plugáveis, extensões, novos nichos e pontos de monetização, com horizonte temporal (curto, médio, longo), dependências habilitadoras (o que precisa existir antes), sinais que disparam a ativação da oportunidade e custo de manter a opção aberta vs custo de construção. Trata **optionality real** como ativo estratégico — decisões arquiteturais tomadas hoje que preservam (ou destroem) a capacidade de mover o produto em direções futuras sem reescrita, reconhecendo que algumas opções têm custo de manutenção não trivial e devem ser descartadas conscientemente. Em arquiteturas Composable, **optionality real** se manifesta como capacidade de substituir um PBC por outro best-of-breed quando o mercado evolui — trocar motor de busca, trocar provedor de checkout, trocar CMS — sem reescrever o produto. O custo de manter a opção aberta é o custo da disciplina de contratos e anti-corruption layers; produtos que economizam nessa disciplina perdem a optionality na prática mesmo quando a arquitetura parece compostável no diagrama. Distingue **feature plays** (oportunidades incrementais dentro do produto atual, servindo o mesmo público) de **platform plays** (oportunidades que transformam o produto em infraestrutura para outros — APIs públicas, marketplace, integrações white-label, SDK, developer ecosystem) e **adjacent possibles** (nichos vizinhos que se tornam alcançáveis quando uma capability específica amadurece — por exemplo, um motor de scoring maduro habilita entrar em um novo segmento sem refazer o core). Modela **sinais quantitativos e qualitativos** de que uma oportunidade está pronta para ativação (uso orgânico de um hack, pedidos repetidos de clientes enterprise, saturação do mercado atual, maturidade de tecnologia habilitadora, mudança regulatória que abre espaço). Alimenta e é alimentada por Posicionamento (item 24 — onde expandir depende de como o produto se posiciona e vice-versa) e por Modelagem de Custo (item 19 — unit economics diferente pode abrir ou fechar oportunidades antes inviáveis).

**Eixos de Decisão.** Horizonte modelado (apenas curto — próximas 1-2 releases / curto + médio / curto + médio + longo com cenários). Tipos de oportunidade explicitamente catalogados (feature plays apenas / + platform plays / + adjacent possibles / + ecosystem plays — produto vira plataforma para terceiros construírem). Postura sobre optionality (não preservada — escolhas otimizam para curto prazo / preservada com custo declarado / preservada por design — arquiteturas Composable e API-first). Sinais para ativação (qualitativos apenas — pedidos de cliente / quantitativos via Analytics, ligação com item 26 / mistura — sinais ponderados). Disciplina de descarte (oportunidades viram backlog eterno / lista revisada periodicamente com descarte explícito / kill criteria por oportunidade). mapa de oportunidades por superfície (mesma oportunidade pode ser viável em uma superfície e inviável em outra — ligação com item 31).
