---
parent: _core/MODELING_FRAMEWORK.md
split_axis: parts
discriminator: posfacio-gates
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

> ⚠️  **FRAGMENTO DE CONJUNTO COESO (P19)** — Este arquivo é uma parte do substrato fragmentado `_core/MODELING_FRAMEWORK.md` (eixo `parts`, discriminador `posfacio-gates`). Ele NÃO é autossuficiente. Para entender o substrato corretamente, leia o conjunto coeso completo via `/brain-query cohesive MODELING_FRAMEWORK` ou abra o índice em `_core/MODELING_FRAMEWORK.md` e siga os `must_read_together_with[]` listados no frontmatter.
>
> **Conjunto coeso:** índice + preâmbulo + 31 lentes + 2 posfácios = 35 arquivos.

> ⚠️  **DEPRECATED em v1.13.0 — Superseded pelo MODELING_PORTAL.**
>
> O substrato MODELING_FRAMEWORK foi deprecated em v1.13.0. Consulte `_core/MODELING_PORTAL/README.md` para a substituicao canonica. Este arquivo e preservado para referencia historica. Detalhes em `_core/MODELING_FRAMEWORK/DEPRECATED.md`.


---

## Os dois gates da pipeline como disciplina sobre o framework

A pipeline (documento `MODELING_AND_STACK_PIPELINE.md`) introduz dois pontos de congelamento que operam sobre este framework como mecanismos de disciplina:

O **Architecture Decision Gate** (entre Onda 1 e Onda 2 da pipeline) congela as **decisões arquiteturais estratégicas** que dão forma ao espaço de solução — estilo arquitetural, decomposição, topologia de front-end, mapa de superfícies, modelo de tenancy, postura de AI, organização de código, decisões transversais entre superfícies. Essas decisões são feitas com input das Ondas 0 e 1 (Posicionamento, Requisitos, Oportunidades, Governança, Privacy, Riscos) e produzem ADRs que se tornam artefatos de primeira classe da Lente 18 (Evolução). As decisões do Gate são as que aparecem nos eixos de decisão de cada lente do framework — o Gate é o **momento** em que essas decisões são travadas; o framework é o **vocabulário** em que elas são expressas.

O **Stack Decision Gate** (entre Onda 7 e Onda 8 da pipeline) congela as **escolhas de tecnologia concreta** — provedor de cloud, framework por superfície, banco específico, broker, ferramentas de CI/CD, observabilidade, vector store, provedor de LLM. Essas decisões são feitas com input de todas as ondas anteriores e produzem ADRs tecnológicos amarrados aos arquiteturais. As lentes que imprescindivelmente passam por fase 2 pós-Stack Gate estão listadas na pipeline (14 lentes, incluindo a Lente 31).

Os dois gates não substituem o framework — eles disciplinam **quando** as decisões catalogadas pelo framework são tomadas e **com que autoridade**. Sem os gates, o framework tende a ser usado como checklist em ordem arbitrária; com os gates, ele opera como um **fluxo dirigido** em que cada lente é modelada na sua janela de informação ótima, com decisões anteriores travadas e decisões posteriores ainda em aberto.

A disciplina dos gates pressupõe que a **revisão pós-onda da onda imediatamente anterior** esteja fechada — Onda 1 revisada antes de `gate-arch`, Onda 7 revisada antes de `gate-stack`. Lentes da onda anterior com `coverage_gap`, `internal_incoherence` ou `dag_drift` críticos pendentes contaminariam todas as decisões do gate. A verificação reaproveita o contrato canônico de override TTL (14 dias, renovável até 3 vezes) descrito em `_core/PLUGIN_BRIEFING/parts/03-qualidade-e-tracks.md`.
