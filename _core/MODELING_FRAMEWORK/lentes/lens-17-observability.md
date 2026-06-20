---
parent: _core/MODELING_FRAMEWORK.md
split_axis: lentes
discriminator: lens-17-observability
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

> ⚠️  **FRAGMENTO DE CONJUNTO COESO (P19)** — Este arquivo é uma parte do substrato fragmentado `_core/MODELING_FRAMEWORK.md` (eixo `lentes`, discriminador `lens-17-observability`). Ele NÃO é autossuficiente. Para entender o substrato corretamente, leia o conjunto coeso completo via `/brain-query cohesive MODELING_FRAMEWORK` ou abra o índice em `_core/MODELING_FRAMEWORK.md` e siga os `must_read_together_with[]` listados no frontmatter.
>
> **Conjunto coeso:** índice + preâmbulo + 31 lentes + 2 posfácios = 35 arquivos.

> ⚠️  **DEPRECATED em v1.13.0 — Superseded pelo MODELING_PORTAL.**
>
> Esta lente foi materializada em **dois artefatos canonicos** no Portal:
> - `_core/MODELING_PORTAL/core/lens-17-observability/taxonomy.md` (termos taxonomicos + filosofia + heuristicas + bibliografia + ferramentas + anti-padroes)
> - `_core/MODELING_PORTAL/core/lens-17-observability/axis-cross.md` (eixos + 7 arquetipos + regras invalidas R1-RN + heuristicas de calibracao)
>
> Eixos canonicos de decisao consolidados em `_core/DECISION_AXES_BY_LENS.md` (secao desta lente).
>
> Este arquivo e preservado para referencia historica e source-of-truth da narrativa original. Detalhes em `_core/MODELING_FRAMEWORK/DEPRECATED.md`. Sunset planejado para v2.0.0.


---

## 17) Modelagem de Observabilidade
Modela logs estruturados, métricas, traces distribuídos e profiles (os pilares da observabilidade moderna), eventos analíticos, auditoria, correlation IDs cruzando sistemas, SLIs, SLOs e SLAs, alertas com políticas anti-ruído (noise budget), dashboards separando observabilidade técnica de observabilidade de negócio, debugging operacional e visibilidade do sistema em produção. Adota **OpenTelemetry** como padrão de instrumentação vendor-neutral (traces, métricas, logs correlacionados por trace/span ID, semantic conventions compartilhadas), reduzindo lock-in a provedores específicos de observabilidade e alinhando com o item 23 (Plataforma). Distingue **telemetria sintética** (probes que executam jornadas críticas continuamente de localizações diversas, expondo degradação antes que usuário real sofra) de **Real User Monitoring (RUM)** (captura de métricas reais do navegador e do dispositivo do usuário — Core Web Vitals, errors, performance, geografia) — as duas são complementares e respondem perguntas diferentes. Formaliza **SLIs, SLOs e error budgets**: cada SLO consome um orçamento de erro num período (99,9% ao mês = ~43 minutos de degradação aceita), e esgotar o orçamento bloqueia deploys de risco em favor de estabilização, criando tensão saudável entre velocidade e confiabilidade. Cobre **observabilidade específica de IA** como classe própria: consumo de tokens (input/output) por request, por feature, por tenant; latência do modelo vs latência da aplicação; taxa de erro do modelo (timeouts, rate limits, content filters); traces da cadeia de ferramentas (qual tool foi chamada, com quais argumentos, em que ordem, com que resultado); taxa de alucinação medida contra ground truth quando disponível; taxa de recusa/abstenção; cost per conversation e cost per successful outcome; drift do modelo ao longo do tempo. Separa **observabilidade técnica** (latência, erro, saturação, saúde de dependências — o que o SRE precisa ver) de **observabilidade de negócio** (conversão, receita, ativação, engajamento, saúde por tenant — o que produto e operação precisam ver), reconhecendo que são audiências distintas com dashboards próprios apesar de compartilharem a mesma infra. Alimenta auditoria e forense (item 20 — Governança) e é consumida pela cultura de incident response do time.

**Eixos de Decisão.** Pilares cobertos (apenas logs / logs + métricas / logs + métricas + traces / completo — logs + métricas + traces + profiles + events). Padrão de instrumentação (próprio / OpenTelemetry / vendor-specific — Datadog, New Relic agents). Estratégia de coleta (push agents / OpenTelemetry Collector / mistura). SLIs/SLOs (não / SLOs internos / SLOs por jornada crítica com error budgets / SLOs por tenant para SaaS). Telemetria sintética (não / probes em jornadas críticas / probes em todas as jornadas + comparação com RUM). RUM (não / web apenas / web + mobile + extensão). Observabilidade de IA (não — sem IA / tokens e latência / completa — tokens + latência + cadeia de tools + alucinação + drift, ligação com item 21). Separação técnica vs negócio (mesmo dashboard / dashboards separados por audiência / + dashboards por tenant para SaaS). Política anti-ruído (sem disciplina / noise budget formal / on-call rotation com SLO de alerta-para-ação). correlation cross-superfície (correlation IDs propagados entre web, mobile, extensão, desktop, plugin para rastrear jornada do usuário independente da superfície de origem; ligação com item 31).
