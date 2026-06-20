---
parent: _core/MODELING_FRAMEWORK.md
split_axis: lentes
discriminator: lens-13-orchestration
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

> ⚠️  **FRAGMENTO DE CONJUNTO COESO (P19)** — Este arquivo é uma parte do substrato fragmentado `_core/MODELING_FRAMEWORK.md` (eixo `lentes`, discriminador `lens-13-orchestration`). Ele NÃO é autossuficiente. Para entender o substrato corretamente, leia o conjunto coeso completo via `/brain-query cohesive MODELING_FRAMEWORK` ou abra o índice em `_core/MODELING_FRAMEWORK.md` e siga os `must_read_together_with[]` listados no frontmatter.
>
> **Conjunto coeso:** índice + preâmbulo + 31 lentes + 2 posfácios = 35 arquivos.

> ⚠️  **DEPRECATED em v1.13.0 — Superseded pelo MODELING_PORTAL.**
>
> Esta lente foi materializada em **dois artefatos canonicos** no Portal:
> - `_core/MODELING_PORTAL/core/lens-13-orchestration/taxonomy.md` (termos taxonomicos + filosofia + heuristicas + bibliografia + ferramentas + anti-padroes)
> - `_core/MODELING_PORTAL/core/lens-13-orchestration/axis-cross.md` (eixos + 7 arquetipos + regras invalidas R1-RN + heuristicas de calibracao)
>
> Eixos canonicos de decisao consolidados em `_core/DECISION_AXES_BY_LENS.md` (secao desta lente).
>
> Este arquivo e preservado para referencia historica e source-of-truth da narrativa original. Detalhes em `_core/MODELING_FRAMEWORK/DEPRECATED.md`. Sunset planejado para v2.0.0.


---

## 13) Modelagem de Orquestração
Modela workers, agentes, filas, pipelines, schedulers, DAGs, sagas e compensações, execuções longas, distinção entre orquestração e coreografia, retry e idempotência em cada passo, dead jobs, priorização e SLAs de execução, coordenação entre processos e automações multi-etapas com rastreabilidade de execução ponto a ponto. Distingue **short-lived jobs** (processamento assíncrono em segundos, tolerante a perda e reprocessável) de **long-running workflows** (execuções que duram horas, dias, meses — cobrança recorrente, onboarding em etapas, processos com SLA contratual, fluxos regulatórios), que exigem **durabilidade de execução** (o estado do workflow sobrevive a crashes, deploys e reinícios do worker, tipicamente via workflow engines como Temporal, Cadence, AWS Step Functions, Azure Durable Functions ou implementações próprias baseadas em event sourcing). Modela padrões de coordenação: **signal/wait** (o workflow pausa aguardando sinal externo — aprovação humana, callback de parceiro, evento de negócio), **child workflows** (decomposição hierárquica), **timers e deadlines durables**, **cancelation propagation**, **versioning de workflow** para lidar com instâncias em voo quando a definição muda. Distingue **máquinas de estado explícitas** (quando o espaço de estados é pequeno e fechado) de **workflow engines** (quando o fluxo é longo, ramificado e versionado) de **pipeline DAGs** (quando o foco é processamento de dados batch ou streaming). Trata **human-in-the-loop como nó de primeira classe** na orquestração — não como exceção ao fluxo automatizado — com timeout, reassinatura, escalonamento por ausência, trilha de decisão e reversibilidade. Define **política de retry por natureza do erro** (transiente vs permanente vs ambíguo), backoff exponencial com jitter, circuit breakers no nível de passo, e dead letter com triagem para decidir entre reprocessamento automático, revisão humana ou descarte auditado. Em sistemas com agentes de IA, trata o agente como um participante orquestrado — com contrato de entrada/saída, limites de iteração, caps de custo, guardrails de ação (ligação com item 16) e observabilidade de cadeia de raciocínio (ligação com item 17 e 21).

**Eixos de Decisão.** Categoria de execução (apenas síncrono request/response / + filas para jobs assíncronos / + workflow engine para long-running / + DAG engine para batch e streaming). Modelo de coordenação (orchestration central / choreography por eventos / híbrido — orchestration interna em contextos, choreography entre contextos). Engine de workflow (sem engine / próprio sobre fila / Temporal/Cadence / AWS Step Functions ou similar / Inngest/Hatchet / Airflow para batch). Política de retry (sem retry / fixed retry / exponential backoff com jitter / per-error-type strategy). Human-in-the-loop (não / como exceção via email/notificação / como nó de primeira classe com SLA). Postura sobre cancelation (não suportado / cancelation por sinal / cancelation com compensação cascata). Versioning de workflow (sem versão — instâncias em voo quebram com mudança / versionamento explícito com instâncias antigas terminando em definição antiga). Postura sobre agentes IA orquestrados (sem agentes / agentes como passos opacos / agentes como participantes de primeira classe com contrato e observabilidade, ligação com item 21).
