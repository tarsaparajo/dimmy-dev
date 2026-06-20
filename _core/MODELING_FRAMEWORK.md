---
substrate_status: deprecated
deprecated_in: "1.13.0"
sunset_in: "2.0.0"
superseded_by:
  - _core/MODELING_PORTAL/core/lens-NN-{slug}/taxonomy.md
  - _core/MODELING_PORTAL/core/lens-NN-{slug}/axis-cross.md
  - _core/DECISION_AXES_BY_LENS.md
legacy_cohesive_set_id: cs-modeling-framework
cohesive_set_id: cs-modeling-framework
split_axis: lentes
parts:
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
total_parts: 34
reading_contract: cohesive_index_of_set
---

# Framework de Modelagem — Índice

> ⚠️ **DEPRECATED em v1.13.0 — Superseded pelo MODELING_PORTAL.**
>
> Este substrato foi **deprecated** em favor do **MODELING_PORTAL** materializado. Cada lente agora tem 2 artefatos canonicos consultaveis (`taxonomy.md` + `axis-cross.md`) em `_core/MODELING_PORTAL/core/lens-NN-{slug}/`, sincronizados com o DAG canonico (`_core/DECISION_AXES_BY_LENS.md`). Os 34 fragmentos abaixo continuam acessiveis para referencia historica e como source-of-truth da narrativa original, mas **NAO sao mais a fonte de consulta primaria** das lentes de modelagem. Detalhes em `_core/MODELING_FRAMEWORK/DEPRECATED.md`. Sunset planejado para v2.0.0.
>
> **Migracao:** Consultas que liam `_core/MODELING_FRAMEWORK/lentes/lens-NN-{slug}.md` devem agora ler `_core/MODELING_PORTAL/core/lens-NN-{slug}/taxonomy.md` + `axis-cross.md`. Eixos de decisao sao consultados via `_core/DECISION_AXES_BY_LENS.md`.

**Versão:** 1.2.2 (deprecated em 1.13.0)
**Tipo:** Substrato fragmentado por P19 (Cohesive Fragmentation Protocol)
**Eixos de split:** `parts` (preâmbulo + posfácio) + `lentes` (31 lentes)
**Cohesive set ID:** `cs-modeling-framework`
**Status:** DEPRECATED (preservado para referencia historica)

---

> ℹ️  **Este é um ÍNDICE de conjunto coeso (P19).** O conteúdo do framework está nos 34 fragmentos abaixo. Capacidades que precisam do framework completo devem ler **TODOS** os fragmentos listados em `must_read_together_with[]` (ver `/brain-query cohesive MODELING_FRAMEWORK`). Substrato monolítico foi dividido em v1.2.2 para respeitar P17 (limite operacional de 20k tokens por substrato).

---

## Como ler este substrato

1. **Caminho rápido (capacidade que precisa de uma lente específica):** abra diretamente `_core/MODELING_FRAMEWORK/lentes/lens-NN-{nome}.md`. Cada lente é autocontida em conteúdo, mas declara o conjunto coeso para auditoria.
2. **Leitura completa (auto-melhoria, geração de novos agentes, plugin-coherence-check):** invoque `/brain-query cohesive MODELING_FRAMEWORK` e leia índice + preâmbulo + 31 lentes + 2 posfácios.
3. **Detecção de leitura parcial:** revisores comparam paths consumidos contra `cohesive_sets[cs-modeling-framework]` no `_graph/index.yaml`. Leitura de uma lente sem ler o preâmbulo (que define classificação de grupo P18) é finding `partial_substrate_read` severidade `critical`, exceto quando a capacidade declara escopo restrito.

---

## Preâmbulo

- [Fluxo de dados e classificação P18 das 31 lentes](_core/MODELING_FRAMEWORK/preambulo/fluxo-de-dados-e-particao.md) — onde mora "fluxo de dados", classificação A/B/C, partição por aplicação/cliente, referências canônicas.

## 31 Lentes

| # | Lente | Arquivo |
|---|-------|---------|
| 1 | Modelagem de Domínio | [`lentes/lens-01-domain.md`](MODELING_FRAMEWORK/lentes/lens-01-domain.md) |
| 2 | Modelagem de Requisitos | [`lentes/lens-02-requirements.md`](MODELING_FRAMEWORK/lentes/lens-02-requirements.md) |
| 3 | Modelagem de Dados | [`lentes/lens-03-data.md`](MODELING_FRAMEWORK/lentes/lens-03-data.md) |
| 4 | Modelagem de Comportamento | [`lentes/lens-04-behavior.md`](MODELING_FRAMEWORK/lentes/lens-04-behavior.md) |
| 5 | Modelagem de Experiência | [`lentes/lens-05-experience.md`](MODELING_FRAMEWORK/lentes/lens-05-experience.md) |
| 6 | Modelagem de UI Macro | [`lentes/lens-06-ui-macro.md`](MODELING_FRAMEWORK/lentes/lens-06-ui-macro.md) |
| 7 | Modelagem de Componentes | [`lentes/lens-07-components.md`](MODELING_FRAMEWORK/lentes/lens-07-components.md) |
| 8 | Modelagem de Testes | [`lentes/lens-08-tests.md`](MODELING_FRAMEWORK/lentes/lens-08-tests.md) |
| 9 | Modelagem de Variabilidade | [`lentes/lens-09-variability.md`](MODELING_FRAMEWORK/lentes/lens-09-variability.md) |
| 10 | Modelagem Estrutural e Semântica | [`lentes/lens-10-structural.md`](MODELING_FRAMEWORK/lentes/lens-10-structural.md) |
| 11 | Modelagem de Eventos e Causalidade | [`lentes/lens-11-events.md`](MODELING_FRAMEWORK/lentes/lens-11-events.md) |
| 12 | Modelagem de Integrações | [`lentes/lens-12-integrations.md`](MODELING_FRAMEWORK/lentes/lens-12-integrations.md) |
| 13 | Modelagem de Orquestração | [`lentes/lens-13-orchestration.md`](MODELING_FRAMEWORK/lentes/lens-13-orchestration.md) |
| 14 | Modelagem de Acoplamento | [`lentes/lens-14-coupling.md`](MODELING_FRAMEWORK/lentes/lens-14-coupling.md) |
| 15 | Modelagem de Oportunidades | [`lentes/lens-15-opportunities.md`](MODELING_FRAMEWORK/lentes/lens-15-opportunities.md) |
| 16 | Modelagem de Riscos e Guardrails | [`lentes/lens-16-risks.md`](MODELING_FRAMEWORK/lentes/lens-16-risks.md) |
| 17 | Modelagem de Observabilidade | [`lentes/lens-17-observability.md`](MODELING_FRAMEWORK/lentes/lens-17-observability.md) |
| 18 | Modelagem de Evolução | [`lentes/lens-18-evolution.md`](MODELING_FRAMEWORK/lentes/lens-18-evolution.md) |
| 19 | Modelagem de Custo e Unit Economics | [`lentes/lens-19-cost.md`](MODELING_FRAMEWORK/lentes/lens-19-cost.md) |
| 20 | Modelagem de Governança e Compliance | [`lentes/lens-20-governance.md`](MODELING_FRAMEWORK/lentes/lens-20-governance.md) |
| 21 | Modelagem de Harness Engineering (AI/Agentic) | [`lentes/lens-21-harness.md`](MODELING_FRAMEWORK/lentes/lens-21-harness.md) |
| 22 | Modelagem de Sistemas | [`lentes/lens-22-systems.md`](MODELING_FRAMEWORK/lentes/lens-22-systems.md) |
| 23 | Modelagem de Plataforma e Infraestrutura | [`lentes/lens-23-platform.md`](MODELING_FRAMEWORK/lentes/lens-23-platform.md) |
| 24 | Modelagem de Posicionamento | [`lentes/lens-24-positioning.md`](MODELING_FRAMEWORK/lentes/lens-24-positioning.md) |
| 25 | Modelagem de Release Engineering | [`lentes/lens-25-release.md`](MODELING_FRAMEWORK/lentes/lens-25-release.md) |
| 26 | Modelagem de Dados de Produto e Experimentação | [`lentes/lens-26-analytics.md`](MODELING_FRAMEWORK/lentes/lens-26-analytics.md) |
| 27 | Modelagem de Times e Topologia | [`lentes/lens-27-teams.md`](MODELING_FRAMEWORK/lentes/lens-27-teams.md) |
| 28 | Modelagem de Privacy Engineering | [`lentes/lens-28-privacy.md`](MODELING_FRAMEWORK/lentes/lens-28-privacy.md) |
| 29 | Modelagem de Conteúdo (Knowledge Management) | [`lentes/lens-29-content.md`](MODELING_FRAMEWORK/lentes/lens-29-content.md) |
| 30 | Modelagem de Suporte e Operação Humana | [`lentes/lens-30-support.md`](MODELING_FRAMEWORK/lentes/lens-30-support.md) |
| 31 | Modelagem de Superfícies de Cliente | [`lentes/lens-31-surfaces.md`](MODELING_FRAMEWORK/lentes/lens-31-surfaces.md) |

## Posfácio

- [Camada Meta — As Lentes e Como Se Relacionam](_core/MODELING_FRAMEWORK/posfacio-camada-meta.md)
- [Os dois gates da pipeline como disciplina sobre o framework](_core/MODELING_FRAMEWORK/posfacio-gates.md)

---

## Conjunto coeso (cs-modeling-framework)

Total de fragmentos: **34** (preâmbulo + 31 lentes + 2 posfácios). Índice (este arquivo) referencia mas não conta como fragmento de leitura obrigatória — ele é navegação.

---

## Migração (v1.2.2 — P17 reflexivo)

- **Antes (v1.2.1 e anteriores):** arquivo monolítico de ~38k tokens em `_core/MODELING_FRAMEWORK.md`, violava P17.
- **Depois (v1.2.2+):** este índice + 34 fragmentos cohesivos. Conteúdo preservado integralmente. Capacidades existentes que liam o monolítico devem ser atualizadas para ler via `/brain-query cohesive` ou diretamente os fragmentos por lente.
- **Capacidades afetadas:** 31 agentes de lente (já liam fragmentos virtuais via "lente N do framework"), `architecture-gate` (complementar — usa `STRATEGIC_ARCHITECTURAL_CHOICES.md`), `decision-axes-gate` (consome via `DECISION_AXES_BY_LENS.md` que já é fragmento separado), `self-improve` (precisa do conjunto completo — agora opera via brain-query).

---

## Referências canônicas

- `_core/COHESIVE_FRAGMENTATION_PROTOCOL.md` — protocolo P19 completo.
- `CLAUDE.md` raiz — Princípio Inviolável 17, 18, 19.
- `schemas/_graph/graph-snapshot-schema.md` — bloco `cohesive_sets`.
