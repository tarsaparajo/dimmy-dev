---
parent: _core/STRATEGIC_ARCHITECTURAL_CHOICES.md
split_axis: camadas
discriminator: layer-10-seguranca-governanca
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

> ⚠️  **FRAGMENTO DE CONJUNTO COESO (P19)** — Este arquivo é uma parte do substrato fragmentado `_core/STRATEGIC_ARCHITECTURAL_CHOICES.md` (eixo `camadas`, discriminador `layer-10-seguranca-governanca`). Ele NÃO é autossuficiente. As 14 camadas são lidas em conjunto pelo `architecture-gate` para congelar a forma do sistema. Para entender a verdade arquitetural completa, leia o conjunto coeso via `/brain-query cohesive STRATEGIC_ARCHITECTURAL_CHOICES` ou abra o índice em `_core/STRATEGIC_ARCHITECTURAL_CHOICES.md`.
>
> **Conjunto coeso:** índice + 14 camadas + 1 síntese horizontal/casos canônicos = 16 arquivos.


---

## 10. Segurança, Governança e Confiabilidade

> **Diagnóstico:** como o sistema é protegido, auditado e mantido confiável sob falhas e ataques?

| Escolha                               | Recomendação de quando usar                                    | Atenção                              |
| ------------------------------------- | ---------------------------------------------- | ------------------------------------ |
| **Zero Trust Architecture**           | Sistemas distribuídos, redes não-confiáveis    | "Never trust, always verify"         |
| **RBAC**                              | Permissões por papel                           | Simples e amplamente compreendido    |
| **ABAC**                              | Permissões por atributos/contexto              | Mais flexível, mais complexo         |
| **Policy-Based Access Control**       | Regras complexas declarativas                  | OPA, Cedar, Casbin                   |
| **RLS — Row Level Security**          | Multi-tenant em banco relacional               | Excelente com Postgres/Supabase      |
| **Audit-First Architecture**          | Sistemas críticos, compliance, ações sensíveis | Logs estruturados, imutáveis, com correlation IDs |
| **Observability-Driven Architecture** | Sistemas distribuídos e agentes                | Logs + métricas + traces (OpenTelemetry) |
| **Resilience Engineering**            | Alta disponibilidade e tolerância a falhas     | Retries, circuit breakers, bulkheads, fallback |
| **Compliance-Ready Architecture**     | Saúde, finanças, dados sensíveis               | LGPD, GDPR, HIPAA, SOC 2             |

**Decisão no Architecture Gate.** Modelo de autorização (RBAC vs ABAC vs PBAC) é decisão de Gate, com input de Privacy (Onda 1) e Posicionamento (segmento). Audit-First é decisão de Gate quando há qualquer dimensão regulada (saúde, financeiro, dados sensíveis). Zero Trust é decisão estrutural de Gate quando há múltiplas superfícies (camada 11) e múltiplos serviços (camada 1 = Microservices), porque a fronteira de confiança não pode ser a rede. Observability-Driven é categoria estrutural decidida no Gate; ferramentas concretas ficam para Stack Gate.

---

# Parte II — Camadas adicionais

Quatro camadas adicionais usam o mesmo formato das originais (tabela de escolhas + recomendações + atenções + anotações de Gate), com a diferença de que cada camada traz também os **eixos de decisão estruturais** explícitos antes da tabela, alinhados ao princípio "catálogo por eixos, não por produtos" estabelecido na pipeline.
