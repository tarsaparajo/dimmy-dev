---
parent: _core/MODELING_FRAMEWORK.md
split_axis: lentes
discriminator: lens-30-support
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

> ⚠️  **FRAGMENTO DE CONJUNTO COESO (P19)** — Este arquivo é uma parte do substrato fragmentado `_core/MODELING_FRAMEWORK.md` (eixo `lentes`, discriminador `lens-30-support`). Ele NÃO é autossuficiente. Para entender o substrato corretamente, leia o conjunto coeso completo via `/brain-query cohesive MODELING_FRAMEWORK` ou abra o índice em `_core/MODELING_FRAMEWORK.md` e siga os `must_read_together_with[]` listados no frontmatter.
>
> **Conjunto coeso:** índice + preâmbulo + 31 lentes + 2 posfácios = 35 arquivos.

> ⚠️  **DEPRECATED em v1.13.0 — Superseded pelo MODELING_PORTAL.**
>
> Esta lente foi materializada em **dois artefatos canonicos** no Portal:
> - `_core/MODELING_PORTAL/core/lens-30-support/taxonomy.md` (termos taxonomicos + filosofia + heuristicas + bibliografia + ferramentas + anti-padroes)
> - `_core/MODELING_PORTAL/core/lens-30-support/axis-cross.md` (eixos + 7 arquetipos + regras invalidas R1-RN + heuristicas de calibracao)
>
> Eixos canonicos de decisao consolidados em `_core/DECISION_AXES_BY_LENS.md` (secao desta lente).
>
> Este arquivo e preservado para referencia historica e source-of-truth da narrativa original. Detalhes em `_core/MODELING_FRAMEWORK/DEPRECATED.md`. Sunset planejado para v2.0.0.


---

## 30) Modelagem de Suporte, Operação Humana e Success
Modela a camada humana que atravessa a operação do produto em produção: suporte ao cliente, customer success, onboarding assistido, implementação enterprise, account management, escalonamento de incidente com cliente, moderação, revisão humana em workflows de IA, operações internas de negócio. Distingue **reactive support** (cliente iniciou contato por problema ou dúvida, com triagem por severidade, SLA contratual por plano, routing para especialista, escalonamento quando necessário) de **proactive success** (intervenção antes que o problema apareça — detecção de queda de engajamento, sinalização de risco de churn, outreach por milestones, health score por conta) de **implementation e onboarding assistido** (o produto entra em operação no cliente com ajuda humana, diferente de self-service) de **operação interna de negócio** (time que opera o produto por dentro — aprovação de conteúdo, revisão de KYC, moderação, triagem de casos ambíguos que agentes de IA escalaram). Modela **ferramentas internas como produto próprio**: console de admin, visão 360 da conta, ferramenta de impersonation auditada (operador ver a experiência do cliente com rastreabilidade de quem fez, quando, por quê, com que consentimento), macros de resposta versionadas, templates de comunicação por tipo de incidente, workflows de ticket com SLA instrumentado, base de conhecimento interno (ligação com item 29). Define **handoff entre estágios** com contrato explícito: vendas → implementação (o que foi prometido, quais integrações, quais customizações, quais riscos), implementação → success (estado de adoção, riscos ativos, expansões planejadas), success → renovação, qualquer estágio → suporte quando há incidente. Modela **human-in-the-loop operacional** como prática estruturada quando agentes de IA escalam casos — fila de revisão, SLA de resposta humana, trilha de decisão, loop de feedback para melhorar o agente a partir das decisões humanas (alimenta item 21). Trata **incidentes com impacto em cliente** como ritual com papéis definidos: quem é incident commander, quem comunica com cliente, quem atualiza status page, política de postmortem compartilhado com cliente quando exigido, registro de crédito contratual se SLA foi violado. Modela **métricas operacionais** próprias: CSAT, NPS, tempo de primeira resposta, tempo de resolução, taxa de escalonamento, NRR e GRR (net e gross revenue retention), health score, tickets por 1000 usuários ativos, first contact resolution, e as liga a Observabilidade de negócio (item 17) e a Custo (item 19, porque suporte é custo real por conta). Reconhece que **suporte e success moldam o produto**: fricções repetidas em tickets são roadmap implícito, e tooling insuficiente vira trava organizacional. Alimenta Experiência (item 5, com evidência qualitativa de fricção), Produto Analytics (item 26, com dados de churn e health), Custo (item 19, com custo de servir por segmento) e é alimentada por Conteúdo (item 29) e Times (item 27, com topologia específica de success/suporte).

**Eixos de Decisão.** Modelo de suporte (apenas reactive / reactive + proactive success em tier alto / + implementation enterprise dedicado / + operação interna de negócio para casos ambíguos). Ferramentas internas (ad hoc / console básico / + visão 360 / + impersonation auditada / + macros versionadas + workflows de ticket). Handoffs entre estágios (informais / contratos por estágio / + checklist + linkado a artefatos). HITL operacional (não / fila simples para escalation / + SLA de resposta humana / + loop de feedback para item 21). Política de incidente (informal / runbook / + papéis definidos — IC, comunicador, status page / + postmortem público quando exigido). Métricas (CSAT/NPS apenas / + tempo de resposta e resolução / + NRR/GRR / + health score com automação / + custo de servir por segmento). Postura sobre fricções repetidas (não monitoradas / monitoradas em retros / + roadmap formal alimentado por suporte). suporte por superfície (mesmo cliente abrindo ticket por web, mobile, plugin, ou via webhook receivers; canal de bug report por superfície; ligação com item 31).

**Cruzada com Lente 31.** Em produto multi-superfície, esta lente lida com bug reports, suporte e telemetria de uso vindos de superfícies distintas, exigindo correlação cross-superfície (mesmo usuário em mobile e web), coleta de contexto específico por superfície (versão do app, OS, browser, host de plugin), e taxonomia unificada de incidentes.

---
