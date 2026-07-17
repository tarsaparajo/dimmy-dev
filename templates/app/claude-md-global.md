# Template: Instrucoes Globais para AGENTS.md de App
# Localização: reproduzido NA INTEGRA em cada {project-slug}-app/{frontend|backend}/{client|service}/AGENTS.md (CLAUDE.md e symlink irmao -> AGENTS.md, v1.29.0+)
# Schema: schemas/project/claude-md-schema.md
# Fonte canonica: _core/APP_GLOBAL_INSTRUCTIONS_TEMPLATE.md (PT-BR — espelho exato deste template)

# AGENTS.md (App) — Instrucoes Globais

Diretrizes comportamentais para reduzir erros comuns de codificacao por LLMs. Mesclar com instrucoes especificas do projeto conforme necessario.

**Trade-off:** estas diretrizes priorizam cautela sobre velocidade. Para tarefas triviais, usar julgamento.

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
{LINHA_SIMPLICITY_ABSTRACTION_DYNAMIC — resolvida pelo claude-md-generator (v1.22.0+) a partir de lens-10.abstraction_strategy}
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

## 5. Principios de Qualidade de Codigo

> **Resolvidos dinamicamente pelo `claude-md-generator` (v1.22.0+) a partir de `_core/CODE_QUALITY_PRINCIPLES_CATALOG.md` cruzado com o DAG corrente do projeto.**
> Apenas principios aplicaveis a este projeto sao materializados — anti-padroes detectados via DAG sao **suprimidos** com rationale.

{BLOCO_PRINCIPIOS_DINAMICO — resolvido pelo claude-md-generator}

<!-- Exemplo de materializacao apos resolucao:

- **DRY (Don't Repeat Yourself)** — Eliminar duplicacao de logica, nao de codigo superficial.
- **KISS (Keep It Simple, Stupid)** — Preferir solucoes simples a elegantes.
- **YAGNI (You Aren't Gonna Need It)** — Nao implementar o que nao foi pedido. **Adendo:** YAGNI cede para abstracoes estrategicas declaradas na Lente 10.
- **SOLID** — SRP + OCP + LSP + ISP + DIP — base do design OO modular.
- ~~Object Calisthenics~~ — **SUPRIMIDO** (anti-padrao detectado: lens-12.sdk_pattern = fluent_builder_chain).
- **EDD (Eval-Driven Development)** — Evaluators antes do agente — golden datasets + Multi-Judge + thresholds CI. (v1.21.0+)
- **TDD (Test-Driven Development)** — Testes antes do codigo — red, green, refactor.
- **Static Quality Gates** — Cyclomatic <= 10, module <= 300 LOC, nesting <= 4, duplication <= 3pct. (v1.23.0+)

Cada projeto materializa apenas o subconjunto aplicavel ao DAG corrente. -->

## 6. Fonte da Verdade — Entrada pelo Grafo Materializado (graph-first, v1.2.0+)

**Princípio Inviolável 16 (Graph-first universal):** o ponto de entrada para o Brain é **sempre** o grafo materializado, **nunca** varredura de filesystem.

**Pontos de entrada canonicos do Brain:**

```yaml
graph_entry_points:
  edges:        "{slug}-brain/_graph/edges.yaml"      # lista de edges com status
  index:        "{slug}-brain/_graph/index.yaml"      # reverse_index, brokenness_index, edges_by_type
  brain_map:    "{slug}-brain/AGENTS.md"              # indice + descricoes (CLAUDE.md symlink -> AGENTS.md, v1.29.0+)
```

**Como navegar:**

1. **Task → spec → modelagens** (Rota 1): `index.yaml#reverse_index[task-id]` → spec; `reverse_index[spec-id]` → lentes ancoradas. Ler apenas o retornado.
2. **Saude antes de implementar:** `index.yaml#brokenness_index.broken[]` para anchors quebradas. Quebra = bloqueio.
3. **Impacto reverso (Rota 4):** `reverse_index[lens-NN]` ou `reverse_index[adr-NNN]` para listar consumidores afetados.
4. **Skill canonica:** `/brain-query` com query-types `task-context`, `lens-consumers`, `cohesive` (P19) entrega resultado sem varredura.

**Fonte de paths estaticos** (apenas quando grafo nao cobre):
- Specs e tasks: `{slug}-brain/sdd/deliveries/`
- Modelagens: `{slug}-brain/modeling/`
- Contratos: `{slug}-brain/sdd/contracts/`
- ADRs: `{slug}-brain/gates/`

**Regra dura:** nunca implementar sem spec; nunca buscar por filesystem quando o grafo existe; nunca ler artefato fora do conjunto retornado pelo grafo (alem do conjunto coeso obrigatorio do P19 em `must_read_together_with`). Grafo defasado = pausar + `/brain-map rebuild`.

{BLOCO_CANONIZED_POINTERS_DYNAMIC — resolvido pelo claude-md-generator (v1.22.0+) quando subpasta consome artefatos canonizados via grafo}

<!-- Exemplo de materializacao:

### Artefatos canonizados consumidos por esta subpasta

- **Cognitive Harness deste agente** (`core/harness/agents/mirror-protocol/_harness.md`) — diretrizes das 9 Harness Dimensions canonizadas (v1.21.0+).
- **System Plane consumido** (`core/system-planes/planes/reasoning/README.md`) — funcao + contratos de fronteira + decisoes do plane.
- **Strategic Mapping consumido** (`_strategic/positioning-landscape/README.md`) — modelo conceitual estruturado.
- **Empirical Canonical** (`core/partner-discovery/README.md`) — prova empirica validada.

Apenas apontamentos canonizados materializam aqui (`pointed_from_briefing: true`). Apontamentos resolvidos via `reverse_index` filtrado por path desta subpasta. -->

## 7. Disciplinas de Validacao (TDD + EDD)

> **Aplicaveis a esta subpasta conforme tipo de componente.** Diretrizes modeladas vivem no Brain — consultar via grafo. Detalhamento executavel vive no codigo desta subpasta + `{slug}-app/evals/` quando aplicavel.

- **TDD (componentes deterministicos):** testes antes do codigo. Diretrizes em `modeling/wave-8/lens-08-tests.md`. Mocks para componentes estocasticos via `lens-08.mocks_strategy_for_stochastic` (v1.21.0+).
- **EDD (componentes estocasticos):** evaluators antes do agente. Diretrizes em `modeling/wave-6/lens-21-harness.md` + `core/harness/agents/{agent-id}/observability.md` quando canonizado. Executor: `impl-eval-executor`. (v1.21.0+)
- **Sequencia em tasks hibridas:** TDD primeiro -> EDD depois (`impl-orchestrator` sequencia).

{BLOCO_EVAL_REQUIRED_DYNAMIC — resolvido pelo claude-md-generator quando subpasta tem tasks com evaluation_required: true}

<!-- Exemplo de materializacao quando aplicavel:

> Esta subpasta tem componentes agenticos. Eval suite vive em `{slug}-app/evals/`. Tasks com `evaluation_required: true` sao acionadas via `impl-eval-executor`. Stack EDD decidida no Stack Gate: ver `{slug}-brain/gates/stack/`. -->

## 8. Sub-Design-Systems por Client (frontend apenas — v0.14.0+)

> Materializada apenas para subpastas de **frontend client**. `claude-md-generator` omite esta secao em subpastas backend/service.

Frontends podem ter um ou mais sub-design-systems por client conforme decisao da Lente 6 (DAG da Onda 5). Tres patterns:

- **`single_ds`**: um DS por client.
- **`dual_ds_public_routes_and_interface`**: dois sub-DS por client — `public-routes-ds` (landing, marketing, auth) + `interface-ds` (dashboard/app autenticado).
- **`hybrid_ds`**: sub-DS unico quando linguagem visual e integral entre rotas publicas e autenticadas.

**Para implementar uma task frontend:**

1. **Resolver sub-DS aplicavel** lendo `{slug}-brain/modeling/wave-5/lens-31-surfaces.md#surfaces_catalog[].routes_to_sub_ds[]` para mapear rota → `sub_ds_id`.
2. **Carregar tokens compartilhados + especificos do sub-DS resolvido.** Nunca misturar tokens de sub-DS distintos.
3. **Hierarquia:** primitivos compartilhados; compostos/templates/paginas por sub-DS — importar de `components/{sub_ds_id}/` ou estrutura equivalente.
4. **Storybook:** padrao `shared_with_toolbar` (1 Storybook por client, toolbar alterna sub-DS); stories `Shared/{Primitive}` ou `{sub_ds_id}/{Layer}/{Component}`. Alternativa: `isolated_per_sub_ds`.
5. **Catalogo:** verificar `lens-07-components.md#component_catalog_by_sub_ds[]` antes de criar componente novo.

**Regra dura:** em projetos `dual_ds`, task que toca rota publica nunca importa componente de `interface-ds` (e vice-versa). Quebra de regra escala para spec-reviewer.

## 9. Idioma do Produto e Conteudo para o Usuario Final (v1.0.0+)

Idioma do produto e configuracao canonica em `{slug}-brain/metadata.yaml#product_locales`:

```yaml
product_locales:
  primary: "{primary-bcp47}"        # ex.: "pt-BR", "en-US"
  supported: ["{bcp47-1}", "..."]   # locales suportados (inclui primary)
  expansion_strategy: i18n_via_branches | i18n_in_trunk
```

**Para tasks que produzem conteudo destinado ao usuario final** (copy, microcopy, mensagens de sistema do produto, prompts de agentes-do-produto, traducoes i18n, conteudo CMS):

1. **Escrever no idioma e ortografia corretos do locale-alvo.** Acentos, diacriticos, caracteres especiais e convencoes ortograficas completas do locale sao **obrigatorios**. Pseudo-codigo "sem acento" e proibido em conteudo do produto. "Preocupacao" sem acento em pt-BR e bug — escrever "Preocupação".
2. **Resolver locale-alvo da task.** Task aponta locale especifico → usar; task no idioma principal → usar `product_locales.primary`; cross-locale → produzir entrada por locale em `supported[]`.
3. **Estrutura i18n — chaves desde o dia 1 (v1.53.0+).** Em produto multi-locale hoje (`len(supported) > 1`) **OU** com expansao planejada (`expansion_strategy == i18n_via_branches`, mesmo monolingue): **toda string de UI nasce externalizada** — chave de i18n + token no locale primario, nunca hardcoded (a futura branch `i18n-*` so traduz, nao refatora codigo central). Layout: estrutura da Lente 29 congelada na stack; quando ainda nao congelada, default `locales/{bcp47}.json` (web) ou resource system nativo (iOS `.strings`/stringsdict, Android `res/values-{locale}` + quantity strings, desktop bundles). Conteudo CMS conforme `content_model` da Lente 29; prompts de agentes-do-produto conforme estrutura da Lente 29. Enforcement: `i18n_externalization_gap` (impl-reviewer §3.14); logs/mensagens tecnicas em ingles isentos.
4. **Validar ortografia do locale** antes de finalizar a task: locales com diacriticos (pt-BR, fr-FR, es-ES, de-DE) → conferir acentos; locales com caracteres especiais (zh-CN, ja-JP, ar-SA) → conferir UTF-8 e renderizacao.
5. **Branches `i18n-*`.** O `evolving-router` declara `branch-manifest.md#intent.i18n_targets[]` — tasks da branch produzem conteudo APENAS para esses locales. Adicionar locale fora da lista = drift de intent (severidade `high`).

**Distincao critica:** comentarios de codigo, nomes de variaveis e logica de negocio = ingles padrao. Texto que o usuario final ve na tela = locale-alvo.

**Estas instrucoes funcionam quando:** menos mudancas desnecessarias em diffs, menos reescritas por complicacao excessiva, e perguntas de esclarecimento vem antes da implementacao — nao depois de erros.
