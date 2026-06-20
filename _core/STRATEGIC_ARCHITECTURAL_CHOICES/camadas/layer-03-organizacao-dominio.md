---
parent: _core/STRATEGIC_ARCHITECTURAL_CHOICES.md
split_axis: camadas
discriminator: layer-03-organizacao-dominio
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

> ⚠️  **FRAGMENTO DE CONJUNTO COESO (P19)** — Este arquivo é uma parte do substrato fragmentado `_core/STRATEGIC_ARCHITECTURAL_CHOICES.md` (eixo `camadas`, discriminador `layer-03-organizacao-dominio`). Ele NÃO é autossuficiente. As 14 camadas são lidas em conjunto pelo `architecture-gate` para congelar a forma do sistema. Para entender a verdade arquitetural completa, leia o conjunto coeso via `/brain-query cohesive STRATEGIC_ARCHITECTURAL_CHOICES` ou abra o índice em `_core/STRATEGIC_ARCHITECTURAL_CHOICES.md`.
>
> **Conjunto coeso:** índice + 14 camadas + 1 síntese horizontal/casos canônicos = 16 arquivos.


---

## 3. Organização de Domínio

> **Diagnóstico:** como o negócio vira estrutura técnica dentro do código?

| Escolha                          | Recomendação de quando usar                                            | Atenção                                       |
| -------------------------------- | ------------------------------------------------------ | --------------------------------------------- |
| **DDD — Domain-Driven Design**   | Domínio complexo, múltiplas regras, vocabulário rico   | Excessivo para CRUD simples                   |
| **Bounded Contexts**             | Separar áreas do negócio com modelos próprios          | Exige clareza conceitual e mapas de contexto  |
| **Domain-Centric Architecture**  | Código organizado por domínio, não por camada técnica  | Ótimo para sistemas complexos                 |
| **Feature-Based Architecture**   | Código organizado por funcionalidade                   | Boa para produtos com squads/features         |
| **Layered Architecture**         | Separação por controller, service, repository          | Pode gerar arquitetura anêmica                |
| **Clean Architecture**           | Regras de negócio independentes de frameworks (Uncle Bob) | Boilerplate; foco em dependency rule         |
| **Hexagonal (Ports & Adapters)** | Núcleo isolado com adapters para banco, API, fila      | Excelente para testabilidade; foco em fronteiras de I/O |
| **Onion Architecture**           | Variante de Clean com camadas concêntricas             | Mesma família; escolha de notação             |
| **Vertical Slice Architecture**  | Cada feature contém suas próprias camadas internas     | Boa para velocidade e autonomia entre squads  |

**Nota:** Clean, Hexagonal e Onion são da mesma família — todas separam o domínio de detalhes externos. A escolha entre elas é mais de estilo/notação que de substância. Vertical Slice é ortogonal e pode coexistir.

**Decisão no Architecture Gate.** Esta camada é decidida no Gate em duas partes. A primeira é **DDD vs sem DDD**, decidida no Gate com base em complexidade do domínio (Posicionamento, Requisitos da Onda 0). A segunda é **estilo de organização interna** (Clean/Hexagonal/Onion vs Layered vs Vertical Slice), que pode ser decidida no Gate ou pode ser deixada para a Onda 2 (Domínio) onde Event Storming pode revelar que estilos diferentes servem partes diferentes do sistema. A decisão de Bounded Contexts é sempre conjunta entre Gate (decisão de **ter** bounded contexts) e Onda 2 (modelagem de **quais** bounded contexts existem).

---
