---
parent: _core/MODELING_FRAMEWORK.md
split_axis: lentes
discriminator: lens-04-behavior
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

> ⚠️  **FRAGMENTO DE CONJUNTO COESO (P19)** — Este arquivo é uma parte do substrato fragmentado `_core/MODELING_FRAMEWORK.md` (eixo `lentes`, discriminador `lens-04-behavior`). Ele NÃO é autossuficiente. Para entender o substrato corretamente, leia o conjunto coeso completo via `/brain-query cohesive MODELING_FRAMEWORK` ou abra o índice em `_core/MODELING_FRAMEWORK.md` e siga os `must_read_together_with[]` listados no frontmatter.
>
> **Conjunto coeso:** índice + preâmbulo + 31 lentes + 2 posfácios = 35 arquivos.

> ⚠️  **DEPRECATED em v1.13.0 — Superseded pelo MODELING_PORTAL.**
>
> Esta lente foi materializada em **dois artefatos canonicos** no Portal:
> - `_core/MODELING_PORTAL/core/lens-04-behavior/taxonomy.md` (termos taxonomicos + filosofia + heuristicas + bibliografia + ferramentas + anti-padroes)
> - `_core/MODELING_PORTAL/core/lens-04-behavior/axis-cross.md` (eixos + 7 arquetipos + regras invalidas R1-RN + heuristicas de calibracao)
>
> Eixos canonicos de decisao consolidados em `_core/DECISION_AXES_BY_LENS.md` (secao desta lente).
>
> Este arquivo e preservado para referencia historica e source-of-truth da narrativa original. Detalhes em `_core/MODELING_FRAMEWORK/DEPRECATED.md`. Sunset planejado para v2.0.0.


---

## 4) Modelagem de Comportamento
Baseada em **Behavior-Driven Development**. Modela regras, ações, estados e transições, máquinas de estado explícitas, permissões, fluxos de decisão, cenários de uso cobrindo happy path, edge cases e failure paths, idempotência de ações, side effects esperados, comportamento em condições normais e degradadas, expressos em linguagem próxima do negócio. Os cenários funcionam como **contratos comportamentais entre domínios e times** em SaaS modulares, evitando que diferentes squads (billing, onboarding, permissions, UI, workers, agentes) desenvolvam interpretações divergentes da mesma regra. Também opera como **documentação viva do produto**, preservando memória funcional ao longo da evolução: responde o que acontece hoje num fluxo, se uma mudança quebra comportamento esperado, se uma exceção é regra oficial ou improviso histórico, e se o comportamento atual ainda reflete a intenção do negócio. Cobre comportamento em cadeias orquestradas (quando o agente pode agir sozinho, quando precisa pedir confirmação, quando deve escalar para humano, quando deve interromper, quando deve reprocessar) e protege contra **regressão semântica** — o sistema que continua compilando e passando em testes unitários mas deixou de se comportar da forma certa para o negócio.

**Eixos de Decisão.** Formato dos cenários (Gherkin Given/When/Then / specifications by example em texto livre / state machines formais / decision tables). Granularidade de máquina de estado (implícita no código / state machine explícita por agregado / state machine sistêmica para fluxos críticos / workflow durável para fluxos longos, ligação com item 13). Posição em idempotência (best-effort / idempotency keys obrigatórias em endpoints de escrita / idempotência verificada em testes contract). Cobertura de cenários (apenas happy path / happy path + principais edge cases / cobertura completa happy + edge + failure / cobertura completa + cenários de degradação). Tratamento de policies (codificadas no domínio / externalizadas em policy engine, ligação com item 9 / mistura controlada). Postura sobre comportamento de agentes IA (sem agentes / agentes com comportamento testado por evals, ligação com item 21 / agentes com cenários BDD por capability). Documentação viva (cenários como artefato separado / cenários executáveis em CI / cenários gerando documentação automaticamente).
