---
parent: _core/MODELING_FRAMEWORK.md
split_axis: lentes
discriminator: lens-02-requirements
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

> ⚠️  **FRAGMENTO DE CONJUNTO COESO (P19)** — Este arquivo é uma parte do substrato fragmentado `_core/MODELING_FRAMEWORK.md` (eixo `lentes`, discriminador `lens-02-requirements`). Ele NÃO é autossuficiente. Para entender o substrato corretamente, leia o conjunto coeso completo via `/brain-query cohesive MODELING_FRAMEWORK` ou abra o índice em `_core/MODELING_FRAMEWORK.md` e siga os `must_read_together_with[]` listados no frontmatter.
>
> **Conjunto coeso:** índice + preâmbulo + 31 lentes + 2 posfácios = 35 arquivos.

> ⚠️  **DEPRECATED em v1.13.0 — Superseded pelo MODELING_PORTAL.**
>
> Esta lente foi materializada em **dois artefatos canonicos** no Portal:
> - `_core/MODELING_PORTAL/core/lens-02-requirements/taxonomy.md` (termos taxonomicos + filosofia + heuristicas + bibliografia + ferramentas + anti-padroes)
> - `_core/MODELING_PORTAL/core/lens-02-requirements/axis-cross.md` (eixos + 7 arquetipos + regras invalidas R1-RN + heuristicas de calibracao)
>
> Eixos canonicos de decisao consolidados em `_core/DECISION_AXES_BY_LENS.md` (secao desta lente).
>
> Este arquivo e preservado para referencia historica e source-of-truth da narrativa original. Detalhes em `_core/MODELING_FRAMEWORK/DEPRECATED.md`. Sunset planejado para v2.0.0.


---

## 2) Modelagem de Requisitos
Baseada em **Requirements-Driven**. Modela necessidades funcionais e não funcionais (performance, segurança, disponibilidade, escalabilidade, usabilidade, manutenibilidade), restrições técnicas, de negócio e regulatórias, premissas explícitas, stakeholders e suas prioridades, critérios de aceite, dependências, escopo, fora-de-escopo explícito (negative scope), trade-offs assumidos conscientemente e métricas de sucesso por requisito antes da implementação. Classifica a **natureza do requisito** (core transversal, específico de segmento, contratual de cliente, temporário, regulatório, preferência operacional que não deveria virar requisito de sistema) para decidir se vira feature do core, configuração, add-on, processo ou rejeição explícita. Aplica heurísticas consagradas de qualidade e priorização de requisitos: **INVEST** (cada story deve ser Independente, Negociável, Valiosa, Estimável, Small, Testável — um filtro para verificar se a unidade de requisito está bem formulada antes de entrar em execução); **MoSCoW** (classificação em Must-have, Should-have, Could-have e Won't-have-this-time para governar escopo de release e explicitar o que ficou de fora sem ambiguidade); **Kano** (classificação por tipo de expectativa do usuário — básicos/obrigatórios cuja ausência gera insatisfação mas cuja presença não encanta; performance/lineares em que mais é sempre melhor; atrativos/delighters que geram encantamento desproporcional; indiferentes; e reversos que irritam parte do público — para orientar investimento diferenciado entre o que sustenta o produto e o que diferencia). Estabelece **rastreabilidade ponta a ponta** ligando cada requisito a decisões de arquitetura, stories, artefatos de design, implementação, testes, evidências de validação e mudanças posteriores, permitindo **análise de impacto de mudança** (quais fluxos, contratos, automações, políticas, testes, runbooks e integrações são afetados quando um requisito muda). Em produtos regulados ou mission-critical, a rastreabilidade também responde por que cada funcionalidade existe, quem aprovou desvios e o que precisa ser revisado quando o requisito evolui.

**Eixos de Decisão.** Formato predominante de requisito (user stories com critérios de aceite / use cases formais / job stories / specifications by example / requisitos formais com IDs e rastreabilidade). Técnica de priorização principal (MoSCoW / Kano / RICE / WSJF / cost of delay). Tratamento de NFRs (parte da story ou story dedicada / fitness functions automatizadas no CI / SLOs explícitos com error budget, ligação com item 17). Profundidade de rastreabilidade (mínima — story → commit / média — story → testes → release / completa — story → arquitetura → implementação → testes → evidência → mudança posterior, exigida em domínios regulados). Tratamento de negative scope (implícito / declarado em cada release / catálogo permanente do que o produto não faz). Origem dos requisitos (top-down de produto / discovery contínuo / feedback de cliente / regulatório / técnico — débito ou plataforma).
