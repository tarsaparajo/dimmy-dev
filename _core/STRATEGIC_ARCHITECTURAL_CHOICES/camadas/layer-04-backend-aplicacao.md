---
parent: _core/STRATEGIC_ARCHITECTURAL_CHOICES.md
split_axis: camadas
discriminator: layer-04-backend-aplicacao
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

> ⚠️  **FRAGMENTO DE CONJUNTO COESO (P19)** — Este arquivo é uma parte do substrato fragmentado `_core/STRATEGIC_ARCHITECTURAL_CHOICES.md` (eixo `camadas`, discriminador `layer-04-backend-aplicacao`). Ele NÃO é autossuficiente. As 14 camadas são lidas em conjunto pelo `architecture-gate` para congelar a forma do sistema. Para entender a verdade arquitetural completa, leia o conjunto coeso via `/brain-query cohesive STRATEGIC_ARCHITECTURAL_CHOICES` ou abra o índice em `_core/STRATEGIC_ARCHITECTURAL_CHOICES.md`.
>
> **Conjunto coeso:** índice + 14 camadas + 1 síntese horizontal/casos canônicos = 16 arquivos.


---

## 4. Backend e Aplicação

> **Diagnóstico:** como a lógica do produto é exposta, executada e coordenada?

| Escolha                        | Recomendação de quando usar                                              | Atenção                                              |
| ------------------------------ | -------------------------------------------------------- | ---------------------------------------------------- |
| **BFF — Backend for Frontend** | Cada frontend (web, mobile, admin) precisa de API adaptada | Evita frontend inchado; pode duplicar lógica         |
| **API Gateway**                | Entrada única para auth, rate limit, roteamento, cache   | Pode virar gargalo ou ponto único de falha           |
| **REST API**                   | Contratos simples, amplamente conhecidos, cacheável      | Over/underfetching; versionamento manual             |
| **GraphQL API**                | Frontends precisam consultar dados flexivelmente         | Cache, autorização e N+1 são desafios reais          |
| **gRPC**                       | Comunicação inter-serviço de alta performance, contratos fortes (Protobuf) | Não é nativo de browser; precisa proxy ou gRPC-Web |
| **tRPC**                       | Type-safety end-to-end em apps fullstack TypeScript      | Não ideal para APIs públicas ou clientes não-TS      |
| **CQRS**                       | Modelos de leitura e escrita divergem significativamente | Overkill para CRUD; brilha em domínios complexos     |
| **Event Sourcing**             | Estado é derivado de um log imutável de eventos          | Excelente para auditoria, time-travel, debug; complexidade alta |
| **Workflow-Oriented Backend**  | Processos longos, multi-passo, com retry e estado durável | Bom para automações, agentes e pipelines (Temporal, Inngest) |

**Sobre CQRS (correção):** não é simplesmente "ler e escrever em lugares diferentes". É a separação **arquitetural** do modelo de comando (escrita, intent, validação de invariantes) do modelo de consulta (leitura otimizada para apresentação). Eles podem inclusive estar em bancos diferentes.

**CQRS + Event Sourcing** é uma combinação clássica: comandos geram eventos, eventos alimentam projeções de leitura. Poderoso para domínios que exigem auditoria forte (saúde, finanças).

**Decisão no Architecture Gate.** BFF é decisão fortemente acoplada ao mapa de superfícies (camada 11): com múltiplas superfícies, BFF passa a ser fortemente recomendado para evitar que cada cliente lide com a mesma fragmentação de chamadas. Estilo de API (REST, GraphQL, gRPC, tRPC) é decisão de Gate, mas pode coexistir — REST para integrações públicas, gRPC para inter-serviço, tRPC para fullstack interno. CQRS e Event Sourcing são decisões de Gate quando há requisitos claros de auditoria (saúde, financeiro), e podem ser localizadas a um bounded context específico em vez de aplicadas sistemicamente.

---
