---
parent: _core/MODELING_FRAMEWORK.md
split_axis: lentes
discriminator: lens-11-events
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

> ⚠️  **FRAGMENTO DE CONJUNTO COESO (P19)** — Este arquivo é uma parte do substrato fragmentado `_core/MODELING_FRAMEWORK.md` (eixo `lentes`, discriminador `lens-11-events`). Ele NÃO é autossuficiente. Para entender o substrato corretamente, leia o conjunto coeso completo via `/brain-query cohesive MODELING_FRAMEWORK` ou abra o índice em `_core/MODELING_FRAMEWORK.md` e siga os `must_read_together_with[]` listados no frontmatter.
>
> **Conjunto coeso:** índice + preâmbulo + 31 lentes + 2 posfácios = 35 arquivos.

> ⚠️  **DEPRECATED em v1.13.0 — Superseded pelo MODELING_PORTAL.**
>
> Esta lente foi materializada em **dois artefatos canonicos** no Portal:
> - `_core/MODELING_PORTAL/core/lens-11-events/taxonomy.md` (termos taxonomicos + filosofia + heuristicas + bibliografia + ferramentas + anti-padroes)
> - `_core/MODELING_PORTAL/core/lens-11-events/axis-cross.md` (eixos + 7 arquetipos + regras invalidas R1-RN + heuristicas de calibracao)
>
> Eixos canonicos de decisao consolidados em `_core/DECISION_AXES_BY_LENS.md` (secao desta lente).
>
> Este arquivo e preservado para referencia historica e source-of-truth da narrativa original. Detalhes em `_core/MODELING_FRAMEWORK/DEPRECATED.md`. Sunset planejado para v2.0.0.


---

## 11) Modelagem de Eventos e Causalidade
Baseada em **Event-Driven Architecture**. Modela acontecimentos relevantes, distinguindo **eventos de domínio** (fatos internos do bounded context), **eventos de integração** (propagados entre contextos ou serviços próprios) e **eventos de ecossistema externo** (consumidos de ou emitidos para plataformas parceiras — pagamento, CRM, identity, suporte, observabilidade, infraestrutura). Define schemas de eventos e seu versionamento, garantias de entrega (at-least-once, exactly-once), ordenação, idempotência no consumo, distinção entre event notification e event sourcing, reações, workflows assíncronos, side effects, filas, dead letter queues, replay, workers e propagação de efeitos no sistema. Suporta padrões avançados de coordenação: **Sagas com compensação** para consistência distribuída em fluxos que atravessam billing, provisionamento, permissões e comunicação (progressão por eventos positivos e recuperação por eventos compensatórios quando algo falha no meio); **CQRS com projeções dirigidas por eventos** alimentando visões otimizadas para leitura (dashboards em tempo real, timelines, scores, visões consolidadas por tenant) sem sobrecarregar os serviços transacionais; **Transactional Outbox** para publicação confiável, gravando estado e evento na mesma unidade transacional e retransmitindo ao broker por processo separado, evitando a inconsistência clássica entre banco e broker que pode quebrar billing, ativação de direitos, permissões, auditoria ou integrações com terceiros. Modela o produto como **nó reativo em ecossistema orientado a eventos**, consumindo e emitindo eventos externos para abrir workflows internos, ajustar limites, disparar remediação, enriquecer dados e sincronizar estados, reduzindo dependência de polling e integrações ponto a ponto rígidas.

**Eixos de Decisão.** Postura event-driven (não — síncrono predominante / event-driven seletivo em fronteiras / event-driven sistêmico). Tipos de evento explicitamente distinguidos (apenas domínio / domínio + integração / domínio + integração + ecossistema externo). Garantia de entrega (at-most-once / at-least-once com idempotência / exactly-once via outbox + idempotency). Ordenação (sem garantia / por partição / global). Padrão de publicação confiável (dual-write — anti-pattern aceito conscientemente / Transactional Outbox / Event Sourcing como fonte de verdade). Postura sobre Sagas (sem sagas — transações distribuídas evitadas / sagas em fluxos cross-domain / sagas como padrão sistêmico). CQRS via projeções (não / apenas em contextos com leituras complexas / sistêmico). Schema registry (não / arquivo no repo / schema registry dedicado com governança). Estratégia de versionamento de evento (apenas aditiva — campos opcionais / aditiva + janela de convivência para schema evolution / múltiplas versões em paralelo). Replay (não / replay sob demanda / replay como mecanismo padrão de recuperação).
