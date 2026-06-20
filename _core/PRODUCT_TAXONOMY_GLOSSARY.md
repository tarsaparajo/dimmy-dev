# PRODUCT_TAXONOMY_GLOSSARY — Glossario Taxonomico Canonico (v1.7.0+)

**Tipo:** Glossario canonico (fonte unica de verdade do plugin)
**Consumidores primarios:** `briefing-ingest`, `briefing-foresight`, `briefing-radar`, `briefing-resolver`
**Escopo:** vocabulario macro para narrativa do briefing — **antes** das modelagens detalharem.

---

## Filosofia

Este glossario e o **eixo principal**, nao o eixo limitante. Cada termo define
uma peca **macro** do quebra-cabeca do produto que precisa estar no briefing
para que a modelagem subsequente tenha base para destrinchar com granularidade.

**O glossario nao restringe** — projetos podem introduzir termos macro proprios
quando uma realidade especifica do produto pedir. Mas e proibido descer para
granularidade que pertence as 32 lentes da modelagem (v1.23.0+, ex.: componentes,
endpoints especificos, schemas de banco). Briefing e narrativa macro;
modelagem e onde mora a granularidade.

**O `briefing-ingest` aplica este glossario** quando o operador fala
narrativamente sem dominio dos termos canonicos:

1. Identifica os blocos taxonomicos implicitos na fala do operador.
2. Aplica os termos canonicos **em negrito** na prosa do briefing.
3. Reusa consistentemente o vocabulario emergente (ubiquitous language).

---

## Bloco 1 — Intent (descoberta do porque)

Captura a razao de existir do produto antes de qualquer empacotamento.

| Termo                  | Definicao                                                                       |
|------------------------|---------------------------------------------------------------------------------|
| **Problem**            | Dor ou lacuna concreta observada no mundo real.                                 |
| **Persona**            | Arquetipo de usuario com contexto, restricoes e objetivos.                      |
| **Job To Be Done**     | Progresso que a persona quer alcancar em uma situacao.                          |
| **Value Proposition**  | Promessa de valor entregue a persona em troca de algo.                          |
| **Business Model**     | Logica de captura de valor (monetizacao, distribuicao, custo).                  |
| **Success Metric**     | Sinal mensuravel de que o valor foi entregue.                                   |

**Aplicacao no briefing:** prosa narrativa macro. Modelagens especificas
detalham (Lente 24/Positioning, Lente 15/Opportunities, Lente 26/Analytics).

---

## Bloco 2 — Commercial (empacotamento do valor)

Captura como o valor descoberto e empacotado e levado ao mercado.

| Termo               | Definicao                                                                       |
|---------------------|---------------------------------------------------------------------------------|
| **Feature**         | Funcionalidade especifica entregue ao usuario.                                  |
| **Product**         | Oferta nomeada e monetizavel dirigida a um publico-alvo.                        |
| **Product Line**    | Conjunto de produtos relacionados sob mesma estrategia.                         |
| **Portfolio**       | Totalidade das ofertas da organizacao.                                          |
| **Pricing Model**   | Estrutura de cobranca (assinatura, uso, tier, licenca).                         |
| **Go-to-Market**    | Estrategia de entrada, canal e posicionamento.                                  |

**Aplicacao no briefing:** prosa narrativa macro — relevante quando o briefing
discute estrategia comercial. Detalhes finos (catalogo de SKUs, calculo de
margem por tenant) vao para Lente 19/Cost e Lente 24/Positioning.

---

## Bloco 3 — Tenancy (transversal — atravessa Domain, Scope e Execution)

**Tenancy e bloco transversal** — atravessa praticamente todas as outras
camadas. Briefing identifica a estrutura hierarquica e o modelo de isolamento
arquitetural em prosa macro.

### Estrutura hierarquica

| Termo            | Definicao                                                                                  |
|------------------|--------------------------------------------------------------------------------------------|
| **Tenant**       | Unidade raiz de isolamento (dados, config, identidade, billing).                           |
| **Organization** | Entidade legal/comercial que possui o tenant (frequentemente 1:1 com tenant).              |
| **Workspace**    | Subdivisao colaborativa dentro de um tenant.                                               |
| **Project**      | Recorte de trabalho dentro de um workspace, com escopo finito.                             |
| **Resource**     | Artefato pertencente a algum nivel da hierarquia (dado, arquivo, agente, config).          |

### Identidade e acesso

| Termo          | Definicao                                                                                   |
|----------------|---------------------------------------------------------------------------------------------|
| **User**       | Identidade global (humano ou agente), independente de tenant.                               |
| **Member**     | User vinculado a um tenant com papel definido.                                              |
| **Role**       | Conjunto nomeado de permissions.                                                            |
| **Permission** | Direito atomico sobre um resource ou acao.                                                  |

> **Nota:** Policy aparece no bloco Execution — aqui ela atua aplicando
> permissions em contexto.

### Isolamento arquitetural

| Termo                  | Definicao                                                                            |
|------------------------|--------------------------------------------------------------------------------------|
| **Tenancy Model**      | Estrategia de isolamento (silo, pool, bridge — ou single vs multi-tenant).           |
| **Tenant Context**     | Portador da identidade do tenant em runtime atraves das camadas.                     |
| **Data Partitioning**  | Estrategia fisica de segregacao (database, schema, row-level).                       |

### Vinculo comercial (ancora no tenant — ja existe em Commercial)

| Termo            | Definicao                                                                                  |
|------------------|--------------------------------------------------------------------------------------------|
| **Account**      | Contraparte faturavel do tenant.                                                           |
| **Subscription** | Compromisso ativo a um Plan.                                                               |
| **Seat**         | Unidade de capacidade alocada (tipicamente per-Member).                                    |

**Aplicacao no briefing:** quando o produto tem Tenancy nao-trivial, o briefing
identifica explicitamente o modelo (single-tenant, multi-tenant silo/pool/bridge),
a hierarquia que sustenta o negocio (Organization → Workspace → Project? ou
simplesmente Tenant → User?) e a estrategia de isolamento.

---

## Bloco 4 — Domain (territorios de conhecimento — formatacao do briefing)

Domain e o bloco que **mais informa a formatacao** do briefing (titulos `##` e
subtitulos `###` emergem por dominio/bounded context) — alem de explicitar
nomes de termos.

| Termo                   | Definicao                                                                          |
|-------------------------|------------------------------------------------------------------------------------|
| **Domain**              | Area de negocio/conhecimento que o software modela.                                |
| **Subdomain**           | Recorte do domain, classificado como core, supporting ou generic.                  |
| **Bounded Context**     | Fronteira semantica onde um modelo e internamente consistente.                     |
| **Ubiquitous Language** | Vocabulario compartilhado e valido dentro de um bounded context.                   |
| **Context Map**         | Relacao entre bounded contexts (upstream/downstream, ACL, shared kernel).          |
| **Aggregate**           | Cluster de entidades tratado como unidade transacional.                            |

**Aplicacao no briefing:** o `briefing-ingest` ja organiza o briefing por
dominio (titulo `##`), bounded context (subtitulo `###`) e ubiquitous language
(termos em negrito reusados consistentemente). Este bloco **reforca** o
vocabulario emergente — quando o operador descreve um novo contexto sem
nome-lo, o agente sugere nome ubiquo e aplica nas iteracoes seguintes.

---

## Bloco 5 — Scope (arquitetura fisica)

Pecas grandes do quebra-cabeca arquitetural. Cada uma carrega uma **Dimensao
Transversal** — se o termo tem ou nao "pontas" de exposicao em superficies e
atores, e o briefing deve declarar essa transversalidade quando aplicavel.

| Termo          | Definicao                                                                  | Dimensao Transversal                                                                                                                            |
|----------------|----------------------------------------------------------------------------|--------------------------------------------------------------------------------------------------------------------------------------------------|
| **Module**     | Unidade de dominio coesa com responsabilidade propria.                     | **Sim.** Briefing declara em quais superficies aparece (UI, admin, **users**, notificacao, webhook, API externa) quando relevante para o macro.  |
| **Service**    | Capacidade transacional consumida.                                         | **Sim.** Briefing declara quem consome (UI, admin, **users**, outro service, agente externo).                                                    |
| **Engine**     | Transforma input em output via pipeline interno.                           | **Sim (caso canonico).** Briefing declara disparador (UI/admin/**users**/evento) e consumidor (UI/notificacao/storage/admin/**users**).          |
| **Subsystem**  | Composicao maior, com multiplos engines/services.                          | **Sim.** Tipicamente cruza multiplas superficies — Subsystem de pagamento toca checkout/UI + admin/refund + webhook/back + notificacao/**users**. |
| **System**     | Conjunto operacional completo que entrega um proposito fim-a-fim.          | **Implicita, nao obrigatoria.** System *e* o todo — transversalidade tautologica. Briefing nao precisa forcar.                                   |
| **Platform**   | Infraestrutura horizontal que sustenta outros sistemas.                    | **Diferente — para baixo.** Briefing declara **quem se apoia nela** (que systems/services consomem), nao em quais superficies aparece.           |
| **Ecosystem**  | Rede interligada de plataformas, produtos e atores externos.               | **Nao no sentido UI/admin/users.** Transversalidade e entre atores externos, nao entre superficies internas.                                     |

**Regra de aplicacao no briefing:**
- Para **Module / Service / Engine / Subsystem**: quando identificados, a prosa
  do briefing declara as pontas/superficies onde aparecem (UI, admin, **users**,
  notificacao, webhook, API externa) quando relevante para o macro do produto.
- Para **Platform**: declarar quem se apoia nela (que systems/services consomem).
- Para **System / Ecosystem**: transversalidade implicita — nao forcar.

**Termos deliberadamente ausentes:** Component, Endpoint, Schema, Table.
Granularidade demais — pertencem as lentes da modelagem (Lente 7/Components,
Lente 12/Integrations, Lente 3/Data).

---

## Bloco 6 — Execution (orquestracao e comportamento em runtime)

Como as pecas do Scope se compoem em runtime.

| Termo            | Definicao                                                                              |
|------------------|----------------------------------------------------------------------------------------|
| **Layer**        | Camada arquitetural (apresentacao, aplicacao, dominio, infra).                         |
| **Pipeline**     | Sequencia deterministica de etapas que transforma dados/estado.                        |
| **Workflow**     | Orquestracao com estado, ramificacao e regras de negocio.                              |
| **Agent**        | Entidade autonoma com objetivo, memoria e capacidade de acao/decisao.                  |
| **Orchestrator** | Coordenador que compoe agents/services em torno de um fluxo.                           |
| **Event**        | Fato ocorrido no sistema que outras partes podem reagir.                               |
| **Policy**       | Regra declarativa que governa decisao ou comportamento em runtime.                     |

**Aplicacao no briefing:** quando o operador descreve comportamento em runtime
narrativamente ("o sistema pega o dado, valida, gera o e-book e manda por
e-mail"), o `briefing-ingest` reconhece a sequencia como **Pipeline** ou
**Workflow** (conforme presenca de ramificacao/estado) e aplica o termo
canonico em negrito na prosa. Modelagens especificas detalham (Lente
11/Events, Lente 13/Orchestration).

---

## Bloco 7 — Abstracao (referencia externa, v1.10.0+)

Abstracao em plataformas tem extensao e profundidade proprias — taxonomia de
camadas (Domain -> Capability -> Module -> Application Service -> Domain Service
-> Port / Contract -> Provider -> Adapter -> ACL -> Driver -> External System),
padroes de composicao (Module, Service, Provider, Adapter, Gateway, ACL,
Registry, Resolver, Policy, Feature Flag, Orchestrator, Broker, Middleware,
Decorator, Facade), componentes do painel administrativo (Capability Catalog,
Provider Registry, Resolver, Policies, Feature Flags, Routing Rules,
Orchestrations, Fallbacks, Circuit Breakers, Cost Controls, Quotas, Audit Logs,
Secrets, Versioning, Health Checks, Sandbox, Deprecation) e 14 heuristicas de
quando NAO abstrair.

**Estes termos NAO estao listados aqui.** Vivem em documento canonico dedicado:

- **Taxonomia detalhada:** `_core/ABSTRACTION/core/TAXONOMY.md`
- **Catalogo de 18 eixos transversais:** `_core/ABSTRACTION/core/AXES_CATALOG.md`
- **Protocolo de consulta:** `skills/abstraction-protocol/SKILL.md`
- **Meta-schema da saida schema-first:** `schemas/briefing/abstraction-output-schema.md`

**Quem consulta:**

- `briefing-ingest` (narrativa em negrito quando operador toca abstracao).
- `briefing-foresight` (saida schema-first sob medida quando operador pede sugestoes).
- Lentes de modelagem com gatilho condicionado: `lens-01-domain`, `lens-12-integrations`, `lens-14-coupling`, `lens-15-opportunities`. **Estas lentes consultam apenas quando o briefing menciona ou implica abstracao tocando o escopo da lente** — abstracao e decisao de produto, sujeita a human-gate explicito antes da modelagem (P1).

**Por que separado deste glossario:** este glossario carrega vocabulario **macro** do briefing (Intent, Commercial, Tenancy, Domain, Scope, Execution) — pecas grandes do quebra-cabeca de produto. A taxonomia de abstracao carrega vocabulario **estrutural detalhado** de como capacidades se materializam em sistema — escopo, profundidade e consumidores distintos justificam documento proprio.

---

## Extensibilidade — termos macro especificos do projeto

Cada projeto pode trazer termos macro proprios quando uma realidade especifica
pedir (ex.: marketplaces tem **Buyer/Seller**; SaaS B2B tem **Workspace
Admin/Member**; jogos tem **Match/Lobby**). Estes termos:

1. Entram no briefing como vocabulario ubiquo (em negrito na primeira ocorrencia).
2. **Nao sao adicionados** a este glossario canonico — vivem na prosa do
   briefing especifico.
3. Devem ser **macro** — nada de granularidade que pertence a modelagem.

---

## Anti-padroes

| Anti-padrao                                                                 | Por que e ruim                                                                  |
|-----------------------------------------------------------------------------|----------------------------------------------------------------------------------|
| Mencionar `Component` ou nome de componente especifico no briefing.         | Lente 7 detalha. Briefing fica engessado prematuramente.                         |
| Listar endpoints HTTP no briefing.                                          | Lente 12. Briefing e agnostico de stack.                                         |
| Definir schema SQL ou JSON Schema literal no briefing.                      | Lente 3. Briefing nao contem codigo (Principio 15).                              |
| Inventar termo do Bloco 5/6 quando o operador descreve generico ("modulo"). | Aplicar termo canonico corretamente — distinguir Module/Service/Engine/Subsystem. |
| Forcar transversalidade UI/admin/users em System/Ecosystem.                 | Tautologico ou irrelevante — briefing fica artificialmente verboso.              |

---

## Referencias cruzadas

- Briefing schema: `schemas/briefing/briefing-schema.md`
- Modelagem (**32 lentes** v1.23.0+): `_core/MODELING_PORTAL/core/lens-NN-{slug}/{taxonomy,axis-cross}.md` (v1.13.0+ — fonte canonica). Substrato legado `_core/MODELING_FRAMEWORK.md` deprecated em v1.13.0.
- Particao por aplicacao (P18): `_core/ARCHITECTURAL_PLAYBOOK/secoes/secao-12-principios-invioloaveis.md` Principio 18
- Fragmentacao coesa (P19): `_core/COHESIVE_FRAGMENTATION_PROTOCOL.md`
