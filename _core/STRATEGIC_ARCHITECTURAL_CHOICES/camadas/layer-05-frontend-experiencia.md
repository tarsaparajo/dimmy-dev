---
parent: _core/STRATEGIC_ARCHITECTURAL_CHOICES.md
split_axis: camadas
discriminator: layer-05-frontend-experiencia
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

> ⚠️  **FRAGMENTO DE CONJUNTO COESO (P19)** — Este arquivo é uma parte do substrato fragmentado `_core/STRATEGIC_ARCHITECTURAL_CHOICES.md` (eixo `camadas`, discriminador `layer-05-frontend-experiencia`). Ele NÃO é autossuficiente. As 14 camadas são lidas em conjunto pelo `architecture-gate` para congelar a forma do sistema. Para entender a verdade arquitetural completa, leia o conjunto coeso via `/brain-query cohesive STRATEGIC_ARCHITECTURAL_CHOICES` ou abra o índice em `_core/STRATEGIC_ARCHITECTURAL_CHOICES.md`.
>
> **Conjunto coeso:** índice + 14 camadas + 1 síntese horizontal/casos canônicos = 16 arquivos.


---

## 5. Frontend e Experiência

> **Diagnóstico:** como a interface é construída, renderizada e entregue ao usuário?

| Escolha                           | Recomendação de quando usar                                          | Atenção                                  |
| --------------------------------- | ---------------------------------------------------- | ---------------------------------------- |
| **SPA**                           | Aplicações ricas e interativas, dashboards           | SEO e first paint exigem cuidado         |
| **SSR**                           | SEO, performance inicial, páginas dinâmicas          | Mais complexidade no servidor            |
| **SSG**                           | Sites rápidos, conteúdo estável                      | Menos flexível para dados dinâmicos      |
| **ISR**                           | Conteúdo quase estático com revalidação incremental  | Padrão moderno (Next.js)                 |
| **RSC — React Server Components** | Mover lógica de dados para o servidor por componente | Modelo mental novo; ainda em maturação   |
| **JAMstack**                      | Sites rápidos com frontend desacoplado               | Hoje em parte absorvido por SSR/ISR; menos central que em 2019 |
| **Design System-Driven UI**       | Produto com consistência visual e escala             | Exige governança de componentes e tokens |
| **Component-Driven Development**  | Construção baseada em componentes isolados (Storybook) | Bom para times com squads               |
| **Microfrontends**                | Times grandes e independentes em frontends extensos  | Alta complexidade operacional; raramente justifica |
| **Schema-Driven UI / Dynamic UI** | Interface gerada por schemas/configurações           | Excelente para produtos altamente configuráveis e formulários por tenant |

**Decisão no Architecture Gate.** Esta camada agora é vista por superfície: SPA/SSR/SSG/ISR/RSC se aplicam tipicamente à superfície web; mobile nativo e híbrido têm modelos próprios de renderização tratados na camada 11; extensão de browser tem restrições próprias (CSP, MV3); desktop tem modelos próprios (Electron renderiza web, Tauri renderiza web em webview nativa, nativo renderiza nativo); plugin WordPress pode renderizar via PHP server-side ou JS no admin via Gutenberg. A decisão de **Design System-Driven** ganha peso especial em produto multi-superfície porque é o que dá coerência visual entre runtimes heterogêneos. Microfrontends raramente justifica e fica condicionado a múltiplos times com superfícies web independentes.

---
