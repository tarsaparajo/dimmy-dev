---
parent: _core/STRATEGIC_ARCHITECTURAL_CHOICES.md
split_axis: camadas
discriminator: layer-07-eventos-mensagens
reading_contract: fragment_of_cohesive_set
cohesive_set_id: cs-strategic-architectural-choices
must_read_together_with:
  - _core/STRATEGIC_ARCHITECTURAL_CHOICES/camadas/layer-01-estilo-macro.md
  - _core/STRATEGIC_ARCHITECTURAL_CHOICES/camadas/layer-02-composicao-produto.md
  - _core/STRATEGIC_ARCHITECTURAL_CHOICES/camadas/layer-03-organizacao-dominio.md
  - _core/STRATEGIC_ARCHITECTURAL_CHOICES/camadas/layer-04-backend-aplicacao.md
  - _core/STRATEGIC_ARCHITECTURAL_CHOICES/camadas/layer-05-frontend-experiencia.md
  - _core/STRATEGIC_ARCHITECTURAL_CHOICES/camadas/layer-06-dados-persistencia.md
  - _core/STRATEGIC_ARCHITECTURAL_CHOICES/camadas/layer-07-eventos-mensagens.md
  - _core/STRATEGIC_ARCHITECTURAL_CHOICES/camadas/layer-08-infra-deploy.md
  - _core/STRATEGIC_ARCHITECTURAL_CHOICES/camadas/layer-09-multi-tenant.md
  - _core/STRATEGIC_ARCHITECTURAL_CHOICES/camadas/layer-10-seguranca-governanca.md
  - _core/STRATEGIC_ARCHITECTURAL_CHOICES/camadas/layer-11-superficies-cliente.md
  - _core/STRATEGIC_ARCHITECTURAL_CHOICES/camadas/layer-12-ai-agentic.md
  - _core/STRATEGIC_ARCHITECTURAL_CHOICES/camadas/layer-13-organizacao-codigo.md
  - _core/STRATEGIC_ARCHITECTURAL_CHOICES/camadas/layer-14-decisoes-transversais.md
  - _core/STRATEGIC_ARCHITECTURAL_CHOICES/sintese-horizontal-e-casos.md
---

> ⚠️  **FRAGMENTO DE CONJUNTO COESO (P19)** — Este arquivo é uma parte do substrato fragmentado `_core/STRATEGIC_ARCHITECTURAL_CHOICES.md` (eixo `camadas`, discriminador `layer-07-eventos-mensagens`). Ele NÃO é autossuficiente. As 14 camadas são lidas em conjunto pelo `architecture-gate` para congelar a forma do sistema. Para entender a verdade arquitetural completa, leia o conjunto coeso via `/brain-query cohesive STRATEGIC_ARCHITECTURAL_CHOICES` ou abra o índice em `_core/STRATEGIC_ARCHITECTURAL_CHOICES.md`.
>
> **Conjunto coeso:** índice + 14 camadas + 1 síntese horizontal/casos canônicos = 16 arquivos.


---

## 7. Eventos, Mensagens e Integrações

> **Diagnóstico:** como sistemas, serviços e domínios se comunicam de forma assíncrona ou orquestrada?

| Escolha                             | Recomendação de quando usar                                    | Atenção                                      |
| ----------------------------------- | ---------------------------------------------- | -------------------------------------------- |
| **Event-Driven Architecture**       | Processos assíncronos, desacoplamento, escala  | Exige observabilidade e tracing distribuídos |
| **Message Queue**                   | Processamento assíncrono e resiliente (jobs)   | Bom para retries, picos, processamento em background |
| **Pub/Sub**                         | Múltiplos consumidores para o mesmo evento     | Fan-out de eventos de domínio                |
| **Streaming Architecture**          | Dados contínuos em tempo real                  | Kafka, Redpanda, Pulsar; complexidade operacional alta |
| **Webhook-Based Integration**       | Integração simples entre SaaS                  | Idempotência e retries são obrigatórios      |
| **ETL/ELT Pipelines**               | Mover dados para analytics/BI                  | dbt, Airbyte; controle de qualidade e lineage |
| **iPaaS**                           | Integrações low-code entre SaaS (n8n, Zapier, Make) | Limitado para lógica complexa ou volume alto |
| **Workflow Orchestration**          | Workflows controlando múltiplos passos com estado | Temporal, Kestra, Airflow, Inngest, n8n     |
| **Choreography vs Orchestration**   | Choreography: cada serviço reage a eventos. Orchestration: um coordenador central | Choreography acopla menos mas é mais difícil de seguir |

**Padrões críticos para event-driven (frequentemente esquecidos):**

- **Outbox Pattern:** quando um serviço precisa atualizar o banco **e** publicar um evento, escreve o evento numa tabela "outbox" na mesma transação do banco; um relay lê a tabela e publica. Garante consistência sem 2PC.
- **Saga Pattern:** transações distribuídas longas como sequência de passos compensáveis. Cada passo tem um "undo" que é executado se um passo posterior falhar.
- **Idempotência:** todo consumer de evento ou webhook precisa tolerar entrega duplicada. Use idempotency keys.
- **Dead Letter Queue:** mensagens que falharam várias vezes vão para uma fila separada, para inspeção manual em vez de loop infinito.

**Decisão no Architecture Gate.** A decisão "event-driven sim/não" é decisão de Gate, com forte dependência de Estilo Macro (camada 1) e modelo de consistência (camada 6). Quando há multi-tenant SaaS com auditoria forte, event-driven com outbox tende a ser quase compulsório. Quando o sistema é monolito modular sem requisitos de auditoria forte, pode ser deixado para evolução posterior. Webhook-Based Integration agora ganha visibilidade explícita como **superfície de cliente** (camada 11), porque webhook receivers que o produto **publica** para terceiros são uma superfície de saída do produto, não apenas integração interna.

---
