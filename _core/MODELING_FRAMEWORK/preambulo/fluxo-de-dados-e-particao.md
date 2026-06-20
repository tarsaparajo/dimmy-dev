---
parent: _core/MODELING_FRAMEWORK.md
split_axis: parts
discriminator: preambulo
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

> ⚠️  **FRAGMENTO DE CONJUNTO COESO (P19)** — Este arquivo é uma parte do substrato fragmentado `_core/MODELING_FRAMEWORK.md` (eixo `parts`, discriminador `preambulo`). Ele NÃO é autossuficiente. Para entender o substrato corretamente, leia o conjunto coeso completo via `/brain-query cohesive MODELING_FRAMEWORK` ou abra o índice em `_core/MODELING_FRAMEWORK.md` e siga os `must_read_together_with[]` listados no frontmatter.
>
> **Conjunto coeso:** índice + preâmbulo + 31 lentes + 2 posfácios = 35 arquivos.

> ⚠️  **DEPRECATED em v1.13.0 — Superseded pelo MODELING_PORTAL.**
>
> O substrato MODELING_FRAMEWORK foi deprecated em v1.13.0. Consulte `_core/MODELING_PORTAL/README.md` para a substituicao canonica. Este arquivo e preservado para referencia historica. Detalhes em `_core/MODELING_FRAMEWORK/DEPRECATED.md`.


---

# Framework de Modelagem

---

## Onde mora "fluxo de dados"?

Você tem candidatos possíveis para abrigar fluxo de dados: **UI Macro**, **Componentes**, **Sistemas**, **Plataforma**, **Eventos**, **Variabilidade**, ou um item próprio. Minha leitura:

**Fluxo de dados não é uma dimensão única — é uma escala.** Existem pelo menos sete níveis:

1. **Fluxo de dados sistêmico** (como dados atravessam bounded contexts, serviços, filas em nível lógico; fluxos críticos end-to-end que atravessam múltiplos domínios; data lineage rastreável do ponto de criação ao ponto de consumo analítico ou regulatório) → mora em **Modelagem de Sistemas** (item 22), com a genealogia do dado apoiada por **Modelagem de Dados** (item 3).
2. **Fluxo de dados de infraestrutura** (como dados atravessam regiões, VPCs, contas, provedores; replicação cross-region, egress, data residency física, latência geográfica) → mora em **Modelagem de Plataforma e Infraestrutura de Execução** (item 23).
3. **Fluxo de dados de aplicação** (rotas, auth, sessão, cache cliente, state global, server state vs client state, redirecionamentos, guards, estado em URL para deep linking) → mora em **UI Macro** (item 6).
4. **Fluxo de dados de componente** (props, eventos emitidos, estado local, derivação, side effects, estado elevado vs global, controlled vs uncontrolled) → mora em **Componentes** (item 7).
5. **Fluxo de dados de evento/causalidade** (eventos de domínio, eventos de integração, eventos de ecossistema externo, propagação assíncrona, projeções CQRS alimentadas por eventos, sagas com compensação, Change Data Capture como fonte de eventos) → mora em **Eventos e Causalidade** (item 11).
6. **Fluxo de dados de configuração** (como entitlements, policies, schemas, UI schemas, prompts e parâmetros de runtime atravessam o sistema, hierarquia de precedência e latência de propagação entre níveis global → tenant → usuário → contexto) → mora em **Variabilidade e Configuração** (item 9).
7. **Fluxo de dados analíticos e de experimentação** (eventos de produto, pipeline de ingestão, warehouse, semantic layer, dashboards e alocação de experimento — o caminho pelo qual comportamento observado vira evidência quantitativa) → mora em **Modelagem de Dados de Produto e Experimentação** (item 26).

Dois atributos ortogonais ao fluxo de dados também merecem registro: o **fluxo de dados pessoais** (o subconjunto dos fluxos acima que carrega PII, atravessado por consentimento, propósito, minimização, anonimização e direitos do titular) é tratado como dimensão própria em **Privacy Engineering** (item 28), sobreposta aos sete níveis; e o **fluxo de versões de código** (commit → build → artefato → ambiente → usuário, com gates, progressive delivery e rollback) é tratado em **Release Engineering e Entrega Contínua** (item 25), não como dado semântico mas como propagação governada de artefatos executáveis.

**Conclusão:** não crie item único separado para "fluxo de dados". Fluxo de dados é um *atributo transversal* que cada dimensão trata no seu nível de granularidade — do lógico-sistêmico ao físico-de-plataforma, passando pelo aplicacional, componente, causal, configuracional e analítico —, com recortes ortogonais por natureza sensível (pessoal) e por tipo de carga (código vs dado).

**fluxo de dados entre superfícies.** Existe um oitavo nível: o **fluxo de dados entre superfícies** (como dados atravessam web, mobile, extensão, desktop, plugin, webhook receivers — sincronização cross-superfície, propagação de estado de sessão, replay de ações offline, resolução de conflito quando duas superfícies modificam o mesmo dado simultaneamente). Este fluxo mora na **Lente 31 — Superfícies de Cliente, Distribuição e Ciclo de Vida**, e se sobrepõe especialmente aos níveis 3 (aplicação), 4 (componente), e 5 (evento/causalidade), porque sincronizar superfícies tipicamente exige decisões de cache cliente, estado de UI, e propagação eventual.

---

# Framework de Modelagem — 31 Dimensões

---

## Classificação das 31 Lentes por Grupo de Partição (P18 — v1.2.0+)

O Princípio Inviolável 18 — **Partição por aplicação e cliente, em trunk e branches** — exige que cada lente declare seu **grupo de partição** para definir como o substrato é fragmentado quando há múltiplas aplicações/clientes no projeto.

| Grupo | Critério | Eixo de partição obrigatório | Lentes |
|-------|----------|------------------------------|--------|
| **A — Cross-app (sem partição obrigatória)** | A lente modela conceitos transversais ao produto inteiro. Substrato fica em arquivo único do trunk; só fragmenta por P17 (tamanho > 20k tokens) ou por phases (Fase 1 / Fase 2). | nenhum (ou `phases`) | 1, 2, 4, 9, 10, 11, 14, 15, 16, 18, 20, 24, 26, 27, 28, 30 |
| **B — Per-aplicação** | A lente modela algo que se manifesta diferente em cada aplicação/serviço (ex.: arquitetura de cada serviço, contratos de integração, custo por aplicação). Quando o projeto tem >1 aplicação tocada pela lente, fragmenta por `applications`. | `applications` | 3, 8, 12, 13, 17, 19, 21, 22, 23, 25 |
| **C — Per-aplicação + per-cliente** | A lente modela experiência ou superfície que varia tanto por aplicação (backend/frontend/services) quanto por cliente específico (web vs mobile vs extension etc.). Fragmenta primeiro por `applications`, depois recursivamente por `clients` quando aplicação é frontend com múltiplos clientes. | `applications` → `clients` | 5, 6, 7, 29, 31 |

### Detalhamento por lente

**Grupo A (16 lentes — cross-app):**
- 1 (Domínio), 2 (Requisitos), 4 (Comportamento), 9 (Variabilidade), 10 (Estrutural/Semântica), 11 (Eventos), 14 (Acoplamento), 15 (Oportunidades), 16 (Riscos), 18 (Evolução), 20 (Governança), 24 (Posicionamento), 26 (Analytics), 27 (Times), 28 (Privacy), 30 (Suporte).
- Estas lentes modelam o produto como um todo. Não há ganho conceitual em fragmentar por aplicação — o domínio é compartilhado, os requisitos são do produto, comportamento é regra de negócio universal, etc.
- **Exceção:** P17 ainda se aplica — se o substrato cresce >20k tokens, fragmenta por sub-eixo apropriado (ex.: bounded contexts em Lente 1, áreas funcionais em Lente 2).

**Grupo B (10 lentes — per-aplicação):**
- 3 (Dados), 8 (Testes), 12 (Integrações), 13 (Orquestração), 17 (Observabilidade), 19 (Custo), 21 (Harness), 22 (Sistemas), 23 (Plataforma), 25 (Release).
- Estas lentes têm conteúdo que varia substancialmente por aplicação:
  - Cada serviço backend tem sua própria arquitetura interna (Lente 22).
  - Cada aplicação tem seu próprio contrato de integração com o exterior (Lente 12).
  - Custo, observabilidade, plataforma de execução e pipeline de release são por aplicação.
- **Estrutura:** índice em `lens-NN-*.md` + parts em `lens-NN-*/applications/{app-id}.md`.

**Grupo C (5 lentes — per-aplicação + per-cliente):**
- 5 (Experiência), 6 (UI Macro), 7 (Componentes), 29 (Conteúdo), 31 (Superfícies).
- Estas lentes têm dupla variação:
  - Por aplicação (frontend vs backend — backend pode não ter conteúdo aqui).
  - Por cliente dentro de frontend (web tem UI Macro diferente de mobile).
- **Estrutura:** índice em `lens-NN-*.md` + parts em `lens-NN-*/applications/frontend.md` (índice de frontend) + `lens-NN-*/applications/frontend/clients/{client-id}.md` (cada cliente).
- **Cruzada com Lente 31:** Lente 31 decide o mapa de superfícies/clientes que outras lentes Grupo C consomem.

### Quando aplicar a partição

A partição P18 só é **obrigatória** quando o projeto declara múltiplas aplicações/clientes em `metadata.yaml#applications`:
- Se `applications.backend.services` tem >1 entrada → lentes Grupo B/C que tocam backend devem fragmentar.
- Se `applications.frontend.clients` tem >1 entrada → lentes Grupo C devem fragmentar por cliente.
- Projeto com aplicação única (monolito sem clientes múltiplos) **não fragmenta** por P18 — segue P17 (só por tamanho).

### Branches respeitam partição

Em branches, `intent.applications_in_scope` declara quais aplicações/clientes a branch toca. Lentes Grupo B/C remodeladas em branch só produzem parts para as aplicações declaradas em `applications_in_scope` — nunca para aplicações fora do escopo.

- `spec-reviewer` aplica `application_scope_drift`: spec da branch que toca aplicação fora de `applications_in_scope` é finding `high`.
- `wave-reviewer` aplica `partition_violation`: lente Grupo B/C remodelada em branch sem fragmentar por aplicação (quando deveria) é finding `high`.

### Referências canônicas

- Protocolo de fragmentação coesa: `_core/COHESIVE_FRAGMENTATION_PROTOCOL.md` (P19).
- Schema do substrato: `schemas/modeling/lens-output-schema.md` (frontmatter `split_axis`, `parts[]`, `must_read_together_with[]`).
- Schema da branch: `schemas/project/branch-manifest-schema.md` (`intent.applications_in_scope`).
- Schema do projeto: `schemas/project/metadata-schema.md` (`applications` block).

---
