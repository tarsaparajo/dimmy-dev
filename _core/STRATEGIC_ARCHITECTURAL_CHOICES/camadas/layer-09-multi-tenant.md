---
parent: _core/STRATEGIC_ARCHITECTURAL_CHOICES.md
split_axis: camadas
discriminator: layer-09-multi-tenant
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

> ⚠️  **FRAGMENTO DE CONJUNTO COESO (P19)** — Este arquivo é uma parte do substrato fragmentado `_core/STRATEGIC_ARCHITECTURAL_CHOICES.md` (eixo `camadas`, discriminador `layer-09-multi-tenant`). Ele NÃO é autossuficiente. As 14 camadas são lidas em conjunto pelo `architecture-gate` para congelar a forma do sistema. Para entender a verdade arquitetural completa, leia o conjunto coeso via `/brain-query cohesive STRATEGIC_ARCHITECTURAL_CHOICES` ou abra o índice em `_core/STRATEGIC_ARCHITECTURAL_CHOICES.md`.
>
> **Conjunto coeso:** índice + 14 camadas + 1 síntese horizontal/casos canônicos = 16 arquivos.


---

## 9. Multi-Tenant e Produto SaaS

> **Diagnóstico:** como múltiplos clientes convivem no mesmo produto sem comprometer isolamento, custo e personalização?

| Escolha                          | Recomendação de quando usar                                  | Atenção                                |
| -------------------------------- | -------------------------------------------- | -------------------------------------- |
| **Single-Tenant**                | Clientes enterprise, isolamento máximo, compliance forte | Custo operacional por cliente alto |
| **Multi-Tenant Shared DB**       | SaaS comum, muitos clientes, custo baixo     | Exige RLS e isolamento lógico rigoroso |
| **Multi-Tenant Separate Schema** | Meio-termo entre isolamento e custo          | Migrações ficam mais complexas         |
| **Multi-Tenant Separate DB**     | Enterprise, compliance, isolamento físico    | Operação mais pesada; cobrança premium |
| **Plan-Based Architecture**      | Recursos ativados por plano comercial        | Exige feature flags e entitlements integrados |
| **Feature Flag Architecture**    | Controle dinâmico de recursos (LaunchDarkly, Unleash) | Precisa governança para não virar caos |
| **Entitlement System**           | Controle formal do que cada tenant pode usar | Essencial para SaaS B2B sério          |
| **Usage-Based Architecture**     | Cobrança e limites baseados em uso real      | Exige medição precisa, audit e billing reconciliação |

**Decisão prática:** muitos SaaS começam com Shared DB + RLS + feature flags. A migração para Separate Schema/DB tipicamente acontece quando entra o primeiro cliente enterprise com exigência contratual de isolamento.

**Decisão no Architecture Gate.** Esta camada é decidida integralmente no Gate, com forte input de Posicionamento (B2B enterprise vs SMB vs consumer), Governança (compliance setorial obrigando isolamento físico), e Custo (Onda 7, embora o Gate ocorra antes). Esta camada também cobre a **decisão de tier híbrido**: produto pode ter shared DB para tier free/SMB e separate DB para tier enterprise simultaneamente, com modelo de provisionamento que permite migrar tenants entre tiers. Isso é decisão estratégica de Gate.

---
