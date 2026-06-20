---
parent: _core/STRATEGIC_ARCHITECTURAL_CHOICES.md
split_axis: camadas
discriminator: layer-08-infra-deploy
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

> ⚠️  **FRAGMENTO DE CONJUNTO COESO (P19)** — Este arquivo é uma parte do substrato fragmentado `_core/STRATEGIC_ARCHITECTURAL_CHOICES.md` (eixo `camadas`, discriminador `layer-08-infra-deploy`). Ele NÃO é autossuficiente. As 14 camadas são lidas em conjunto pelo `architecture-gate` para congelar a forma do sistema. Para entender a verdade arquitetural completa, leia o conjunto coeso via `/brain-query cohesive STRATEGIC_ARCHITECTURAL_CHOICES` ou abra o índice em `_core/STRATEGIC_ARCHITECTURAL_CHOICES.md`.
>
> **Conjunto coeso:** índice + 14 camadas + 1 síntese horizontal/casos canônicos = 16 arquivos.


---

## 8. Infraestrutura e Deploy

> **Diagnóstico:** como o sistema roda, escala e é operado em produção?

| Escolha                          | Recomendação de quando usar                                          | Atenção                              |
| -------------------------------- | ---------------------------------------------------- | ------------------------------------ |
| **Cloud-Native**                 | Produto escalável e resiliente em cloud              | Exige maturidade operacional         |
| **Container-Based Architecture** | Portabilidade, deploy padronizado                    | Docker como unidade de empacotamento |
| **Kubernetes**                   | Alta escala, plataforma interna, múltiplos serviços  | Frequentemente overkill para SaaS pequeno/médio |
| **Serverless Deploy**            | Funções, workloads eventuais, APIs leves             | Lambda, Cloud Functions; cold start  |
| **PaaS**                         | Velocidade de entrega (Render, Fly.io, Railway, Vercel) | Menos controle infra; ótimo default inicial |
| **IaaS**                         | Controle total sobre servidores e rede               | Mais responsabilidade operacional    |
| **Service Mesh**                 | Comunicação inter-serviço (mTLS, retries, tracing) em microservices | Istio, Linkerd; só justifica em escala |
| **Sidecar Pattern**              | Capacidades transversais anexadas ao serviço         | Auth, logs, proxy; usado por meshes  |
| **Edge Computing**               | Baixa latência, distribuição global                  | Cloudflare Workers, Vercel Edge; nem toda lógica vai para edge |
| **Hybrid Cloud**                 | Parte cloud, parte on-premise                        | Comum em enterprise e setor público  |
| **Multi-Cloud**                  | Evitar lock-in ou exigências regulatórias            | Alta complexidade; raramente vale a pena por puro lock-in |

**Decisão de Architecture Gate (parcial) e Stack Gate (final).** No Architecture Gate decide-se a **categoria estrutural**: containers vs serverless vs PaaS, edge sim/não, hybrid sim/não. No Stack Gate decide-se a **plataforma concreta**: AWS vs GCP vs Azure vs Cloudflare vs Vercel, Kubernetes vs ECS vs Lambda vs Cloud Run, Terraform vs Pulumi vs CDK. Service Mesh só faz sentido se a camada 1 decidiu Microservices.

---
