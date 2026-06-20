---
parent: _core/MODELING_FRAMEWORK.md
split_axis: lentes
discriminator: lens-18-evolution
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

> ⚠️  **FRAGMENTO DE CONJUNTO COESO (P19)** — Este arquivo é uma parte do substrato fragmentado `_core/MODELING_FRAMEWORK.md` (eixo `lentes`, discriminador `lens-18-evolution`). Ele NÃO é autossuficiente. Para entender o substrato corretamente, leia o conjunto coeso completo via `/brain-query cohesive MODELING_FRAMEWORK` ou abra o índice em `_core/MODELING_FRAMEWORK.md` e siga os `must_read_together_with[]` listados no frontmatter.
>
> **Conjunto coeso:** índice + preâmbulo + 31 lentes + 2 posfácios = 35 arquivos.

> ⚠️  **DEPRECATED em v1.13.0 — Superseded pelo MODELING_PORTAL.**
>
> Esta lente foi materializada em **dois artefatos canonicos** no Portal:
> - `_core/MODELING_PORTAL/core/lens-18-evolution/taxonomy.md` (termos taxonomicos + filosofia + heuristicas + bibliografia + ferramentas + anti-padroes)
> - `_core/MODELING_PORTAL/core/lens-18-evolution/axis-cross.md` (eixos + 7 arquetipos + regras invalidas R1-RN + heuristicas de calibracao)
>
> Eixos canonicos de decisao consolidados em `_core/DECISION_AXES_BY_LENS.md` (secao desta lente).
>
> Este arquivo e preservado para referencia historica e source-of-truth da narrativa original. Detalhes em `_core/MODELING_FRAMEWORK/DEPRECATED.md`. Sunset planejado para v2.0.0.


---

## 18) Modelagem de Evolução
Modela versionamento, migrações, compatibilidade backward e forward, refatorações, estratégias de mudança em sistemas vivos (strangler fig, expand/contract, dual-write, blue-green, canary, shadow traffic), ciclo de vida de features (beta, GA, legacy, depreciação, remoção), janelas de depreciação comunicadas e evolução controlada do produto. Trata **ADRs (Architecture Decision Records)** como artefato de primeira classe — cada decisão arquitetural relevante é registrada com contexto, alternativas consideradas, decisão, consequências aceitas e data, tornando o histórico navegável quando o time muda ou quando a decisão precisa ser reavaliada. Modela **deprecation policy explícita**: anúncio com antecedência definida em contrato (30/60/90 dias ou mais para APIs públicas; headers `Sunset` e `Deprecation` em RFC 8594), métricas de uso residual antes de remoção, plano de migração documentado, suporte paralelo durante a janela de compatibilidade, e comunicação segmentada por tipo de consumidor. Aplica **sunset telemetria-driven**: features antigas só são removidas com confirmação de uso residual aceitável, medido via observabilidade (item 17), em vez de remoção cega que quebra integrações silenciosas. Distingue **evolução aditiva** (adicionar sem quebrar — expand), **evolução migratória** (migrar sob estrangulamento, com dupla gravação ou dupla leitura temporárias — expand/contract), **evolução substitutiva** (substituir atrás de feature flag, medindo em shadow traffic antes de virar default) e **evolução catastrófica consentida** (breaking change anunciado, usada com parcimônia e com migração assistida). Reconhece que **código legado é ativo**, não passivo, quando ainda serve valor — e que a decisão de reescrever vs refatorar vs encapsular precisa passar por análise de risco, custo, dependências organizacionais e optionality perdida (ligação com item 15).

**Eixos de Decisão.** ADRs como prática (não / ADRs informais em wiki / ADRs versionados no repo / ADRs versionados + revisão obrigatória + linkados a stories e código). Política de deprecation (sem janela formal / janela de 30 dias / janela de 90 dias com Sunset/Deprecation headers / janela negociada por tipo de consumidor — público vs interno vs parceiro). Estratégia padrão de mudança (big-bang com janela de manutenção / strangler fig / expand-contract / canary com shadow traffic / mistura por contexto). Sunset telemetria-driven (não — remoção cega / sim — só remove com confirmação de uso residual via observabilidade). Política sobre breaking change (proibida em APIs públicas / permitida com janela longa / permitida apenas em major version). Tratamento de código legado (refatoração contínua / strangler fig / encapsulamento via anti-corruption layer / reescrita com flag). evolução por superfície (cada superfície tem ciclo de vida e janela de deprecation diferente — mobile precisa janela maior porque clientes ficam em versão antiga, plugin WordPress precisa janela ainda maior porque admins não atualizam; ligação com item 31). os ADRs do Architecture Decision Gate e do Stack Decision Gate (definidos na pipeline) tornam-se artefatos de primeira classe desta lente.
