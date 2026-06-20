---
parent: _core/MODELING_FRAMEWORK.md
split_axis: lentes
discriminator: lens-12-integrations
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

> ⚠️  **FRAGMENTO DE CONJUNTO COESO (P19)** — Este arquivo é uma parte do substrato fragmentado `_core/MODELING_FRAMEWORK.md` (eixo `lentes`, discriminador `lens-12-integrations`). Ele NÃO é autossuficiente. Para entender o substrato corretamente, leia o conjunto coeso completo via `/brain-query cohesive MODELING_FRAMEWORK` ou abra o índice em `_core/MODELING_FRAMEWORK.md` e siga os `must_read_together_with[]` listados no frontmatter.
>
> **Conjunto coeso:** índice + preâmbulo + 31 lentes + 2 posfácios = 35 arquivos.

> ⚠️  **DEPRECATED em v1.13.0 — Superseded pelo MODELING_PORTAL.**
>
> Esta lente foi materializada em **dois artefatos canonicos** no Portal:
> - `_core/MODELING_PORTAL/core/lens-12-integrations/taxonomy.md` (termos taxonomicos + filosofia + heuristicas + bibliografia + ferramentas + anti-padroes)
> - `_core/MODELING_PORTAL/core/lens-12-integrations/axis-cross.md` (eixos + 7 arquetipos + regras invalidas R1-RN + heuristicas de calibracao)
>
> Eixos canonicos de decisao consolidados em `_core/DECISION_AXES_BY_LENS.md` (secao desta lente).
>
> Este arquivo e preservado para referencia historica e source-of-truth da narrativa original. Detalhes em `_core/MODELING_FRAMEWORK/DEPRECATED.md`. Sunset planejado para v2.0.0.


---

## 12) Modelagem de Integrações
Modela APIs externas, webhooks, conectores, autenticação (OAuth, API keys, mTLS, JWT), sincronização, retries com backoff, circuit breakers, fallbacks, timeouts, idempotency keys, rate limits, contratos entre sistemas, separação sandbox vs produção, SLAs do parceiro vs SLAs próprios, custos por chamada e comunicação com ferramentas terceiras. Adota **contract-first** como disciplina: **OpenAPI** para REST, **AsyncAPI** para integrações assíncronas e eventos, **GraphQL schema** para APIs GraphQL, **gRPC/Protobuf IDL** para RPC binário, **JSON Schema** para payloads — o contrato é artefato versionado que precede a implementação e é consumido por geração de clients, validadores, mocks, testes de contrato (consumer-driven) e documentação (ligação com item 10). Distingue os estilos de integração por direção e iniciativa: **síncrono request/response**, **webhooks recebidos** (com verificação de assinatura, idempotency por event ID, dead letter próprio e replay do parceiro), **polling** (quando o parceiro não oferece push), **streaming** (Server-Sent Events, WebSocket, gRPC streaming) e **event-driven via broker compartilhado**. Modela **versionamento de contratos externos** (path versioning, header versioning, deprecation policy, sunset headers) e a estratégia de lidar com parceiros que quebram compatibilidade sem aviso. Inclui **sandbox parity** como requisito explícito (o quanto o sandbox reproduz produção em termos de latência, casos de erro, rate limits, formatos de resposta) e estratégias para cobrir lacunas (mocks próprios, contract tests contra especificação do parceiro). Trata **observabilidade de parceiro** como extensão do item 17: taxa de erro por endpoint externo, latência p95/p99 do parceiro, mudanças de comportamento não anunciadas, custo acumulado por chamada, budget de chamadas por feature. Considera também **cost per integration call** como input direto do item 19 (Unit Economics).

**Eixos de Decisão.** Disciplina contract-first (não — código primeiro / contract-first parcial em integrações públicas / contract-first sistêmico). Estilo predominante de API exposta (REST / GraphQL / gRPC / tRPC / múltiplos por consumidor — REST público + gRPC interno + tRPC fullstack). Estilo de integração externa (síncrono request/response / webhooks / polling / streaming / event-driven via broker compartilhado / mistura por parceiro). Modelo de versionamento (path versioning / header versioning / content negotiation / sem versionamento — sempre breaking se necessário). Política de deprecation (sem janela / janela mínima de 30 dias / janela longa de 90+ dias com Sunset headers / janela negociada por contrato com parceiros). Sandbox parity (sem sandbox / sandbox simples / sandbox com paridade de erros / sandbox com paridade de latência e rate limits). Postura BFF (sem BFF / BFF único compartilhado / BFF por superfície, ligação com item 31). Resilience patterns (sem disciplina / retries com backoff / retries + circuit breakers / retries + circuit breakers + bulkheads + fallbacks). modelagem explícita de webhook receivers como superfície de saída (ligação com item 31 — produto produzindo webhooks para terceiros é classe própria de integração).

**Cruzada com Lente 31.** Em produto multi-superfície, esta lente trata também das integrações **internas** entre superfícies e backend (cada superfície consumindo a API de forma específica), e webhook receivers (saída) é tratado como superfície de cliente na Lente 31, com seus próprios contratos públicos.
