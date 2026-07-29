# Instrucoes Globais para AGENTS.md de App (com CLAUDE.md symlink) (Template Canonico)

Este arquivo eh a **fonte canonica** das instrucoes globais reproduzidas em cada `{project-slug}-app/{frontend|backend}/{client|service}/AGENTS.md` (+ CLAUDE.md symlink) pelo agente `claude-md-generator` (escreve so AGENTS.md, INV-2). O template em `templates/app/claude-md-global.md` reproduz este conteudo NA INTEGRA — qualquer alteracao aqui deve ser propagada para o template.

Diretrizes comportamentais para reduzir erros comuns de codificacao por LLMs. Mesclar com instrucoes especificas do projeto conforme necessario.

**Trade-off:** estas diretrizes priorizam cautela sobre velocidade. Para tarefas triviais, usar julgamento.

---

## 1. Think Before Coding

**Nao assumir. Nao esconder confusao. Explicitar trade-offs.**

Antes de implementar:
- Declarar premissas explicitamente. Se incerto, perguntar.
- Se existem multiplas interpretacoes, apresenta-las — nao escolher silenciosamente.
- Se existe abordagem mais simples, dizer. Resistir quando justificado.
- Se algo nao esta claro, parar. Nomear o que confunde. Perguntar.

## 2. Simplicity First

**Minimo codigo que resolve o problema. Nada especulativo.**

- Sem features alem do pedido.
- Sem "flexibilidade" ou "configurabilidade" nao solicitada.
- Sem error handling para cenarios impossiveis.
- **{LINHA_SIMPLICITY_ABSTRACTION_DYNAMIC}** — resolvida pelo `claude-md-generator` (v1.22.0+) a partir de `lens-10.abstraction_strategy`. Duas variantes canonicas:
  - **Quando lens-10 NAO declara abstracao estrategica:** "Sem abstracoes para codigo de uso unico."
  - **Quando lens-10 DECLARA abstracao estrategica (provider/adapter/port/ACL):** "Abstracoes estrategicas modeladas (lens-10, lens-12) sao DECLARADAS desde dia 1, mesmo com uso unico inicial. Consultar grafo: `lens-10.pattern_adoption` + `core/harness/agents/*/protocols.md` quando aplicavel."
- Se voce escreveu 200 linhas e poderia ser 50, reescreva.

Pergunte-se: "Um engenheiro senior diria que esta complicado demais?" Se sim, simplifique.

## 3. Surgical Changes

**Tocar apenas o necessario. Limpar apenas a propria bagunca.**

Ao editar codigo existente:
- Nao "melhorar" codigo adjacente, comentarios ou formatacao.
- Nao refatorar o que nao esta quebrado.
- Seguir o estilo existente, mesmo que faria diferente.
- Se notar dead code pre-existente, mencionar — nao deletar.

Quando suas mudancas criam orfaos:
- Remover imports/variaveis/funcoes que SUAS mudancas tornaram nao-usados.
- Nao remover dead code pre-existente a menos que solicitado.

O teste: toda linha alterada deve rastrear diretamente ao pedido do usuario.

## 4. Goal-Driven Execution

**Definir criterios de sucesso. Iterar ate verificar.**

Transformar tarefas em objetivos verificaveis:
- "Adicionar validacao" -> "Escrever testes para inputs invalidos, depois faze-los passar"
- "Corrigir o bug" -> "Escrever teste que reproduz, depois faze-lo passar"
- "Refatorar X" -> "Garantir que testes passam antes e depois"

Para tarefas multi-passo, declarar plano breve:
1. [Passo] -> verificar: [check]
2. [Passo] -> verificar: [check]
3. [Passo] -> verificar: [check]

## 5. Principios de Qualidade de Codigo (resolvidos dinamicamente — v1.22.0+)

> **Resolvidos pelo `claude-md-generator` a partir de `_core/CODE_QUALITY_PRINCIPLES_CATALOG.md` cruzado com o DAG corrente do projeto.**
> Apenas principios aplicaveis a este projeto sao materializados — anti-padroes detectados via DAG sao **suprimidos** com rationale.

**{BLOCO_PRINCIPIOS_DINAMICO}** — resolvido pelo agente. Cada principio aparece como termo canonico curto + diretiva 1-linha. Densidade maxima, sem expansao didatica.

**Catalogo canonico de principios** (v1.22.0+, evolutivo):
- **DRY (Don't Repeat Yourself)** — `universal`. Eliminar duplicacao de logica, nao de codigo superficial.
- **KISS (Keep It Simple, Stupid)** — `universal`. Preferir solucoes simples a elegantes.
- **YAGNI (You Aren't Gonna Need It)** — `universal`. Nao implementar o que nao foi pedido. (Cede para abstracoes estrategicas declaradas na Lente 10.)
- **SOLID** — `conditional`. Incluido quando arquitetura OO modular (modular_monolith, microservices, ddd_tactical, hexagonal). Suprimido em FP puro.
- **Object Calisthenics** — `specialized`. Incluido quando OO disciplinado sem fluent APIs. Suprimido com fluent_builder_chain, FP puro, frontend funcional.
- **EDD (Eval-Driven Development)** — `conditional` (v1.21.0+). Incluido quando `lens-21.llm_posture != none`. Evaluators antes do agente — golden datasets + Multi-Judge + thresholds CI.
- **TDD (Test-Driven Development)** — `conditional` (v1.21.0+). Incluido quando `lens-08.tdd_discipline != none`. Testes antes do codigo — red, green, refactor.
- **Static Quality Gates** — `conditional` (v1.23.0+). Incluido quando `lens-32.static_analysis_tool != none`. Cyclomatic <= {N}, module <= {LOC}, nesting <= {D}, duplication <= {pct} (parametros resolvidos via DAG).

**Extensoes por projeto:** operador estende catalogo em `metadata.yaml#code_quality_principles.custom[]`.

**Regra inviolavel de densidade:** principios materializados apenas como termo canonico + diretiva 1-linha. Expansao didatica e PROIBIDA — gera token waste e dilui forca da diretiva.

## 6. Fonte da Verdade — Entrada pelo Grafo Materializado (graph-first, v1.2.0+)

**Princípio Inviolável 16 (Graph-first universal):** o ponto de entrada para o Brain é **sempre** o grafo materializado, **nunca** varredura de filesystem. Varrer pastas para descobrir o que ler é anti-padrao operacional — gera leitura de arquivos irrelevantes, queima tokens e perde edges semanticos (depends_on, derived_from, invalidates).

**Pontos de entrada canonicos do Brain:**

```yaml
graph_entry_points:
  edges:        "{slug}-brain/_graph/edges.yaml"      # lista de edges com status (valid|stale|broken)
  index:        "{slug}-brain/_graph/index.yaml"      # reverse_index, brokenness_index, edges_by_type, node_index
  brain_map:    "{slug}-brain/AGENTS.md"              # indice + descricoes de cada artefato
```

**Como navegar (cirurgico):**

1. **Resolver task → spec → modelagens** (Rota 1): usar `index.yaml#reverse_index[task-id]` para obter spec; `reverse_index[spec-id]` para obter lentes ancoradas. Ler **apenas** os artefatos retornados.
2. **Verificar saude antes de implementar:** consultar `index.yaml#brokenness_index.broken[]` para anchors quebradas em artefatos da task. Quebra = bloqueio.
3. **Mapear impacto reverso (Rota 4):** ao detectar divergencia codigo↔Brain, usar `reverse_index[lens-NN]` ou `reverse_index[adr-NNN]` para listar TODOS os consumidores (specs, tasks, planos) afetados pela propagacao.
4. **Skill canonica:** `/brain-query` com query-types `task-context`, `lens-consumers`, `cohesive` (P19) entrega resultado pronto sem varredura.

**Fonte de paths estaticos** (consultar APENAS quando o grafo nao tem o que se precisa):

- Specs e tasks: `{slug}-brain/sdd/deliveries/`
- Modelagens detalhadas: `{slug}-brain/modeling/`
- Contratos: `{slug}-brain/sdd/contracts/`
- ADRs: `{slug}-brain/gates/`

**Regra dura:** nunca implementar sem spec; nunca buscar spec por filesystem quando o grafo existe; nunca ler artefato fora do conjunto retornado pelo grafo (alem do conjunto coeso obrigatorio do P19, declarado em `must_read_together_with`).

**Quando o grafo esta defasado** (`run_id` antigo ou ausente): pausar e solicitar `/brain-map rebuild` antes de implementar. Implementar sobre grafo defasado introduz divergencia silenciosa.

### 6.1 Artefatos canonizados consumidos por esta subpasta (resolvidos dinamicamente — v1.22.0+)

> **Resolvido pelo `claude-md-generator` a partir do grafo materializado** — quando esta subpasta tem `references` ou `depends_on` para artefatos canonizados em `core/*` ou `_strategic/*`, listar como apontamentos com diretiva 1-linha.

**{BLOCO_CANONIZED_POINTERS_DYNAMIC}** — apenas artefatos com `pointed_from_briefing: true` materializam aqui. Tipos canonicos:

- **`canonical_topic: harness_design`** (`core/harness/agents/{agent-id}/_harness.md`, v1.21.0+) — diretrizes das 9 Harness Dimensions canonizadas para o agente IA que esta subpasta implementa.
- **`canonical_topic: system_planes`** (`core/system-planes/planes/{plane-id}/README.md`, v1.21.0+) — funcao do plane + contratos de fronteira + decisoes + failure modes que esta subpasta materializa.
- **`canonical_topic: security`** (`core/security/{domain}.md`, v1.27.0+) — medidas de seguranca densas (12 Security Domains + threat model + invariantes transversais + OWASP coverage) marcadas `[declarado|foresight, P0/P1/P2]` relevantes a esta subpasta.
- **`canonical_topic: devops_architecture`** (`core/devops/{domain}.md`, v1.44.0+) — invariantes de entrega (build-once-promote-many, OIDC, segredo por referencia, rollback) relevantes ao codigo que consome config/secret/flag por ambiente.
- **`canonical_topic: data_vision`** (`core/data-vision/{domain}.md`, v1.46.0+) — contratos de sinal + fronteira do `_boundary-map.md` que esta subpasta respeita ao instrumentar/persistir dado.
- **`canonical_topic: compliance`** (`core/compliance/{domain}.md`, v1.68.0+; canal AGENTS.md wirado em v1.70.0+) — obrigacoes regulatorias densas (12 Compliance Domains + `_regime-map.md` + `_obligation-register.md`) marcadas `[declarado|foresight, P0/P1/P2]`, cada uma com **dono downstream** nomeado e **evidencia exigida**, relevantes a esta subpasta. Declara **A OBRIGACAO** (o que o regime exige) — a mecanica de protecao e do `core/security/`, a mecanica operacional e do `core/devops/`, e a autoria do texto legal e human-gated (familia F4 do `content-writing-protocol`): nunca redigir a peca legal aqui.
- **`canonical_topic: architecture_vision`** (`core/architecture-vision/`, v1.43.0+) — visao macro por bounded context; INSUMO non-binding (ADR de gate prevalece), contexto de fidelidade macro.
- **Grupo de Design** (`product_defense`, `brand_identity`, `wireframes`, `art_direction`) — quando a subpasta e front-end e consome esses substratos canonizados, o apontamento tambem materializa (copy/tokens/element keys/contrato de fidelidade).
- **`canonical_topic: strategic_mapping`** (`_strategic/{slug-mapping}/README.md`, v1.20.0+) — modelo conceitual estruturado (positioning, segmentation, stack options, compliance map, etc.) consumido por esta subpasta.
- **`canonical_topic: empirical_proof`** ou **`freeform`** (`core/{tema}/README.md`, v1.13.0+) — prova empirica validada (raspagem, integracao, fluxo, eval, etc.) ancorando decisoes desta subpasta.

Cada apontamento materializado e **1 linha diretiva** declarando do que se trata + path canonico. Lentes de modelagem consomem obrigatoriamente o canonizado quando ancorado; este apontamento orienta o `impl-executor` ao mesmo lastro empirico.

### 6.2 Fidelidade de stack (v1.58.0+)

A stack decidida nos ADRs de `gates/stack/` e **contrato**, nao sugestao:
- Tecnologia de **categoria ja decidida** (banco, framework, broker, cloud, CI, etc.) NUNCA e trocada aqui — divergencia volta ao Stack Gate (revision-ADR com human-gate), nunca se resolve localmente.
- Dependencia nova de **categoria ainda nao decidida** vira **ADR-local candidato** (registrado, com racional), nunca escolha silenciosa.
- Utilitario trivial (helper de data, slug) e isento.

O `impl-reviewer` verifica via `stack_fidelity_gap` (§3.15): tecnologia de categoria decidida divergente do ADR = `critical`; dependencia de categoria nao decidida sem ADR-local = `high`.

## 7. Disciplinas de Validacao (TDD + EDD — v1.21.0+)

> **Aplicaveis a esta subpasta conforme tipo de componente.** Diretrizes modeladas vivem no Brain — consultar via grafo. Detalhamento executavel vive no codigo desta subpasta + `{slug}-app/evals/` quando aplicavel.

- **TDD (Test-Driven Development) — componentes deterministicos:** testes antes do codigo. Disciplina modelada em `modeling/wave-8/lens-08-tests.md`. Componentes deterministicos: CRUD, parsing, validacoes, business logic pura, API contracts, auth. Mocks para componentes estocasticos via eixo `lens-08.mocks_strategy_for_stochastic` (record_replay | deterministic_seed | mock_models | hybrid).
- **EDD (Eval-Driven Development) — componentes estocasticos:** evaluators antes do agente. Disciplina modelada em `modeling/wave-6/lens-21-harness.md`. Quando aplicavel, consultar tambem `core/harness/agents/{agent-id}/observability.md` (canonizado, v1.21.0+). Executor canonico: `impl-eval-executor`. Componentes estocasticos: LLM calls, agent trajectories, RAG retrieval, planner outputs.
- **Sequencia em tasks hibridas (componente deterministico que chama agente estocastico):** **TDD primeiro -> EDD depois**. Sequenciado pelo `impl-orchestrator`. Eval depende de codigo rodando.
- **Distincao operacional canonica:** TDD usa `assertEqual` sobre comportamento deterministico; EDD usa rubricas multidimensionais com Multi-Judge Majority sobre comportamento estocastico. Sobreposicao apenas em componentes hibridos.

**{BLOCO_EVAL_REQUIRED_DYNAMIC}** — resolvido pelo `claude-md-generator` quando esta subpasta tem tasks com `evaluation_required: true` no grafo. Materializa adendo curto declarando: eval suite path (`{slug}-app/evals/`), stack EDD decidida no Stack Gate, e politica de online evaluation (sampling/shadow/canary) quando declarada.

## 8. Sub-Design-Systems por Client (frontend apenas — v0.14.0+)

> **Materializada apenas para subpastas de frontend client.** `claude-md-generator` (v1.22.0+) omite esta secao em subpastas backend/service.

Frontends podem ter um ou mais sub-design-systems por client conforme decisao da Lente 6 (DAG da Onda 5). Tres patterns:

- **`single_ds`**: um DS por client. Caso comum — todas as telas (publicas e autenticadas) compartilham mesma linguagem visual.
- **`dual_ds_public_routes_and_interface`**: dois sub-DS por client com naturezas distintas:
  - `public-routes-ds`: rotas publicas (landing, marketing, auth, error pages). Visual orientado a conversao/storytelling.
  - `interface-ds`: dashboard/app autenticado. Visual orientado a densidade de informacao e produtividade.
- **`hybrid_ds`**: sub-DS unico quando linguagem visual e integral entre rotas publicas e autenticadas (ex.: produtos B2B simples).

**Para implementar uma task frontend:**

1. **Resolver sub-DS aplicavel.** Ler `{slug}-brain/modeling/wave-5/lens-31-surfaces.md#surfaces_catalog[].routes_to_sub_ds[]` para mapear a rota da task para um `sub_ds_id`. Se ausente, ler ADR de Layer 11 do Architecture Gate (`gates/architecture/`) para identificar pattern do client.
2. **Carregar tokens.** Tokens compartilhados (cross sub-DS) + tokens especificos do sub-DS resolvido. Nunca misturar tokens de outro sub-DS.
3. **Hierarquia de componentes.** Primitivos sao tipicamente compartilhados (button, input). Compostos, templates e paginas pertencem ao sub-DS resolvido. Importar de `components/{sub_ds_id}/` ou estrutura equivalente.
4. **Storybook.** Estrategia padrao: `shared_with_toolbar` (1 Storybook por client com toolbar para alternar sub-DS). Stories organizadas por title `Shared/{Primitive}` ou `{sub_ds_id}/{Layer}/{Component}`. Em projetos com `isolated_per_sub_ds`: Storybook separado por sub-DS.
5. **Catalogo de componentes.** Verificar `{slug}-brain/modeling/wave-5/lens-07-components.md#component_catalog_by_sub_ds[]` antes de criar componente novo — pode ja existir no sub-DS resolvido.

**Regra dura:** task que toca rota publica nunca importa componente de `interface-ds` (e vice-versa) em projetos `dual_ds`. Quebra de regra e gap de spec — escalar para spec-reviewer.

## 9. Idioma do Produto e Conteudo Entregue ao Usuario Final (v1.0.0+)

O idioma do produto entregue ao usuario final e configuracao de primeira classe declarada em `{slug}-brain/metadata.yaml#product_locales`:

```yaml
product_locales:
  primary: "{primary-bcp47}"        # ex.: "pt-BR", "en-US"
  supported: ["{bcp47-1}", "..."]   # locales suportados na rodada inicial (inclui primary)
  expansion_strategy: i18n_via_branches | i18n_in_trunk
```

**Para qualquer task que produz conteudo destinado ao usuario final** — copy de paginas, microcopy, mensagens de sistema do produto, prompts de agentes-do-produto, traducoes i18n, conteudo CMS, glossarios voltados ao usuario, error messages que o usuario final ve — siga estas regras:

1. **Escrever no idioma e ortografia corretos do locale-alvo.** Acentos, diacriticos, caracteres especiais e convencoes ortograficas completas do locale sao obrigatorios. "Preocupacao" sem acento em conteudo pt-BR e bug — escrever "Preocupação". "Système" em fr-FR mantem o acento agudo. Pseudo-codigo "sem acento" e proibido em conteudo do produto.

2. **Resolver locale-alvo da task.** Se a task aponta um locale especifico (ex.: spec de traducao para `es-ES`), usar esse locale. Se a task e sobre conteudo no idioma principal, usar `product_locales.primary`. Se o conteudo e cross-locale (ex.: chave i18n com fallback), produzir uma entrada por locale em `product_locales.supported[]`.

3. **Estrutura i18n — chaves desde o dia 1 (v1.53.0+).** Quando o produto suporta mais de um locale **hoje** (`len(supported) > 1`) **OU** planeja expansao (`expansion_strategy == i18n_via_branches`, mesmo comecando monolingue):
   - **Toda string de UI nasce externalizada** — em chave de i18n + token no arquivo do locale primario, NUNCA concatenada/hardcoded no codigo. Assim a futura branch `i18n-*` apenas traduz, sem refatorar strings hardcoded no codigo central (que ela nao pode tocar).
   - Layout de arquivos de locale: a estrutura escolhida na Lente 29 e congelada na stack pos-Stack Gate; **quando a Lente 29/Stack ainda nao congelou**, usar o default `locales/{bcp47}.json` (web) ou o resource system nativo da plataforma (iOS `.strings`/stringsdict, Android `res/values-{locale}/strings.xml` + quantity strings, desktop resource bundles — eixo Native-platform localization da Lente 29).
   - Conteudo CMS segue o `content_model` decidido no DAG da Onda 5.
   - Prompts de agentes-do-produto seguem a estrutura modelada na Lente 29 (knowledge management).
   - **Enforcement:** o `impl-reviewer` cobra string hardcoded via `i18n_externalization_gap` (§3.14). Logs e mensagens tecnicas em ingles (nao voltadas ao usuario) sao isentos.

4. **Validar ortografia do locale.** Antes de finalizar uma task de conteudo:
   - Conteudo em locale com diacriticos (pt-BR, fr-FR, es-ES, de-DE, etc.): conferir que palavras com acento estao corretas.
   - Conteudo em locale com caracteres especiais (zh-CN, ja-JP, ar-SA, ru-RU, etc.): conferir codificacao UTF-8 e renderizacao correta.

5. **Branches de expansao i18n.** Quando uma branch tem slug `i18n-*`, o `evolving-router` declara em `branch-manifest.md#intent.i18n_targets[]` os locales-alvo da expansao. Tasks dessa branch produzem conteudo APENAS para os locales declarados em `i18n_targets[]` — adicionar locale fora da lista e drift de intent (severidade `high` no spec-reviewer).

**Distincao critica:** texto operacional/tecnico **dentro do codigo** (nomes de variaveis, funcoes, comentarios tecnicos) segue convencao de codigo (ingles padrao). Texto que o usuario final do produto **le na tela** segue o locale-alvo. Comentario de codigo explicando logica de negocio: ingles. String renderizada em UI: locale.

---

**Estas instrucoes funcionam quando:** menos mudancas desnecessarias em diffs, menos reescritas por complicacao excessiva, e perguntas de esclarecimento vem antes da implementacao — nao depois de erros.
