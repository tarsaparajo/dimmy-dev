---
parent: _core/STRATEGIC_ARCHITECTURAL_CHOICES.md
split_axis: camadas
discriminator: layer-02-composicao-produto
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

> ⚠️  **FRAGMENTO DE CONJUNTO COESO (P19)** — Este arquivo é uma parte do substrato fragmentado `_core/STRATEGIC_ARCHITECTURAL_CHOICES.md` (eixo `camadas`, discriminador `layer-02-composicao-produto`). Ele NÃO é autossuficiente. As 14 camadas são lidas em conjunto pelo `architecture-gate` para congelar a forma do sistema. Para entender a verdade arquitetural completa, leia o conjunto coeso via `/brain-query cohesive STRATEGIC_ARCHITECTURAL_CHOICES` ou abra o índice em `_core/STRATEGIC_ARCHITECTURAL_CHOICES.md`.
>
> **Conjunto coeso:** índice + 14 camadas + 1 síntese horizontal/casos canônicos = 16 arquivos.


---

## 2. Modelo de Composição de Produto

> **Diagnóstico:** como o produto é montado, plugado, configurado e evoluído por partes?

| Escolha                          | Recomendação de quando usar                                                      | Atenção                                              |
| -------------------------------- | ---------------------------------------------------------------- | ---------------------------------------------------- |
| **Headless**                     | Separar backend/conteúdo/comércio da experiência visual          | Exige boa camada de API e governança de contratos    |
| **Composable Architecture**      | Produto formado por blocos independentes e substituíveis         | Pode gerar excesso de ferramentas e custo de integração |
| **MACH Architecture**            | **M**icroservices + **A**PI-first + **C**loud-native SaaS + **H**eadless | Abordagem enterprise para commerce e SaaS modular   |
| **API-First**                    | APIs são produto, contrato ou ponto central de integração        | Precisa governança forte de versão e backward compat |
| **Plugin-Based Architecture**    | Produto extensível por plugins, skills, módulos de terceiros     | Exige contratos estáveis, sandboxing e isolamento    |
| **Modular Architecture**         | Separação interna por módulos/domínios                           | Depende de fronteiras com regras de import explícitas |
| **Config-Driven Product**        | Produto controlado por configurações, planos, flags              | Risco de excesso de abstração ("everything is config") |
| **Schema-Driven Architecture**   | **Forma/estrutura** do produto guiada por schemas formais (JSON Schema, Zod, Pydantic, Protobuf) | Ótimo para agentes, validação, geração de UI e código |
| **Metadata-Driven Architecture** | **Comportamento** do produto controlado por metadados de runtime | Excelente para SaaS multi-tenant com customização por cliente |

**Distinção prática (frequentemente confundida):**
- **Schema-Driven** define *o que existe* — a forma das entidades, contratos, validações.
- **Metadata-Driven** define *como se comporta* — qual fluxo executar, qual UI mostrar, qual regra aplicar para este tenant agora.

Os dois se combinam: schemas garantem integridade; metadados garantem flexibilidade.

**Decisão no Architecture Gate.** Headless e API-First são decisões que dependem do mapa de superfícies (camada 11): se o produto tem múltiplas superfícies de cliente que consomem o mesmo backend, Headless deixa de ser opção e vira praticamente compulsório. Composable e MACH são decisões mais radicais que dependem fortemente de Estilo Macro (camada 1) — MACH presume Microservices. Plugin-Based exige contratos estáveis que só são travados depois da Onda 4 (Estrutural e Semântica), então se a decisão for Plugin-Based, a Onda 4 ganha peso especial.

---
