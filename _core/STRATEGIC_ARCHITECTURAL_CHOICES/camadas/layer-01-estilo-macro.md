---
parent: _core/STRATEGIC_ARCHITECTURAL_CHOICES.md
split_axis: camadas
discriminator: layer-01-estilo-macro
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

> ⚠️  **FRAGMENTO DE CONJUNTO COESO (P19)** — Este arquivo é uma parte do substrato fragmentado `_core/STRATEGIC_ARCHITECTURAL_CHOICES.md` (eixo `camadas`, discriminador `layer-01-estilo-macro`). Ele NÃO é autossuficiente. As 14 camadas são lidas em conjunto pelo `architecture-gate` para congelar a forma do sistema. Para entender a verdade arquitetural completa, leia o conjunto coeso via `/brain-query cohesive STRATEGIC_ARCHITECTURAL_CHOICES` ou abra o índice em `_core/STRATEGIC_ARCHITECTURAL_CHOICES.md`.
>
> **Conjunto coeso:** índice + 14 camadas + 1 síntese horizontal/casos canônicos = 16 arquivos.


---

## 1. Estilo Macro de Arquitetura

> **Diagnóstico:** como o sistema é dividido fisicamente e operado em produção?

| Escolha                        | Recomendação de quando usar                                                   | Atenção                                                    |
| ------------------------------ | ------------------------------------------------------------- | ---------------------------------------------------------- |
| **Monolítico**                 | Produto inicial, time pequeno, domínio ainda instável         | Pode virar "big ball of mud" sem modularização disciplinada |
| **Monolito Modular**           | Melhor default para SaaS em crescimento controlado            | Exige fronteiras internas tratadas como contratos          |
| **Service-Based Architecture** | Meio-termo: poucos serviços coarse-grained, banco compartilhado ou particionado | Bom passo intermediário antes de microservices            |
| **Microservices**              | Escala alta, times independentes, domínios bem isolados       | Custo real de deploy, observabilidade, dados distribuídos  |
| **SOA**                        | Empresas grandes, integrações corporativas, ESB, legados      | Pode ficar pesado e burocrático                            |
| **Serverless Architecture**    | Workloads eventuais, automações, APIs leves, pipelines        | Vendor lock-in, cold start, limites de execução            |

**Anti-pattern a evitar — Distributed Monolith:** parece microservices (vários serviços, vários repos), mas mantém acoplamento de dados, deploy coordenado e mudanças em cascata. Combina o pior dos dois mundos.

**Padrão de evolução — Strangler Fig:** estratégia de migrar um monolito para outra arquitetura substituindo funcionalidades aos poucos, com um proxy/gateway roteando entre o velho e o novo. Mais seguro que reescrita big-bang.

**Decisão no Architecture Gate.** Esta camada é decidida integralmente no Architecture Decision Gate, com input direto da Onda 0 (Posicionamento, Requisitos, Oportunidades) e da Onda 1 (Riscos). A decisão depende fortemente de: tamanho atual e projetado do time (Lei de Conway, modelada na Onda 3), volume e cargas estimadas (Requisitos), modelo de tenancy (camada 9), e horizonte de evolução (Oportunidades). Decidir microservices antes do Gate é o erro clássico que justifica a existência do Gate. Reabertura desta decisão depois do Gate é evento sério, registrado em ADR de revisão.

---
