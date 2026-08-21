# Dimmy Dev — Plugin multi-provider (Claude Code + OpenCode + Codex CLI + Antigravity)

**Versao:** 1.155.0
**Natureza:** Sistema operacional de documentacao, evolucao arquitetural e implementacao de codigo — agente schema-driven e spec-driven, **MULTI-PROVIDER** (Claude Code + OpenCode + Codex CLI + Antigravity). Substrato universal `AGENTS.md` (arquivo fisico real) + `CLAUDE.md` (symlink relativo), lido nativamente por qualquer provider (`_core/SUBSTRATE_FILENAME_PROTOCOL.md`); hook canonico provider-agnostico (`hooks/brain_reverse_link_hook.py`) com casca fina de I/O por provider; infra nao-padrao isolada no bundle privado `_dimmy-dev/` por provider home. Pipeline: briefing -> modelagem em ondas (32 lentes) -> Architecture Gate + Stack Gate -> SDD -> implementacao (TDD/EDD), com o grafo do Brain materializado em `_graph/` (indice SQLite derivado dos `.md`). Capacidades transversais opt-in: Product Vision (`/product-vision` — narrativa de visao de produto pre-briefing, materializada em `core/product-vision/`), Harness Engineering (9 Harness Dimensions + 14 Integration Planes + Camadas Transversais), Static Code Quality (Lente 32), Strategic Mapping (camada agnostica ao projeto), Security Posture 360 (`/security` — 12 Security Domains + threat model + pre-gate S1-S3 + stack bindings + protocolo de producao, materializada em `core/security/` + consumo pelos impl agents com `security_fidelity_gap`), DevOps & Delivery (`/devops` — postura de entrega: infra, CI/CD, ambientes, GitOps, materializada em `core/devops/` + executor de implementacao `impl-devops`), Data Vision (`/data-vision` — postura de dados & analytics na altitude do briefing: 11 Data Domains + pre-gate V1-V3 + `_boundary-map.md` + protocolo de producao proprio, materializada em `core/data-vision/` + consumo pelas Lentes 3/26 e impl agents com `data_vision_fidelity_gap`), Regulatory & Compliance Posture (`/compliance` — a postura **regulatoria** na altitude do briefing: varre TODO o briefing + TODO o `core/` e materializa 12 Compliance Domains applicability-gated + `_regime-map` + `_obligation-register` com **dono downstream obrigatorio** e evidencia exigida + pre-gate C1-C3 + protocolo de producao, em `core/compliance/`; descreve **a OBRIGACAO** — o QUE cada regime exige — enquanto o `/security` Domain 11 carrega **a MECANICA de protecao** e a Lente 20 (Governance) permanece o **lar de modelagem** da conformidade, consumindo `core/compliance/` como primaria; a autoria do texto legal e da familia F4 do `content-writing-protocol` com human-gate; consumo pelos impl agents com `compliance_fidelity_gap`), Council (`/council`), Product Tribunal (`/product-tribunal` — critica adversarial de um conselho canonico fixo de 7 autoridades senioras de produto & negocio, a autarquia, sobre um substrato upstream ja materializado, ex. `core/product-vision/`; materializa rodadas datadas e imutaveis em `core/product-tribunal/`, para na materializacao e sugere `/canonize`), Architecture Tribunal (`/architecture-tribunal` — o par tecnico: autarquia tecnica de 5 autoridades que critica adversarialmente o design agentico e de sistema implicado por `core/architecture-vision/`; ambos os tribunais reusam o motor compartilhado `tribunal-protocol` com um strategic-intent gate que captura a intencao estrategica do operador antes de criticar) Completeness Audit (`/completeness-audit` — auditor single-agent que detecta o essencial-mas-ausente num substrato e elicita os requisitos latentes, materializado em rodadas datadas em `core/completeness-audit/`) Solution Design (`/solution-design` — decupagem tecnica construtiva de UMA feature/algoritmo: viabilidade -> arquitetura da solucao -> algoritmo -> spec tecnica, uma altitude abaixo de architecture-vision (per-feature), materializada em rodadas datadas per-feature em `core/solution-design/{capability}/` + consumo pelas Lentes 4/10/13 primarias apos `/canonize`) e Component Orchestration (`/component-orchestration` — mapeamento da saga de negocio cross-componente de UM processo ponta-a-ponta: componentes 1:1 aos bounded contexts + ordem/DAG de execucao + contratos de dados por edge + guards/retry/erro + maquina de estado do processo (saga + compensacoes), materializado product-wide per-processo em `core/component-orchestration/{process}/` + consumo pela Lente 13 primaria whole-substrate + Lentes 11/4/1/22 apos `/canonize`), Ontology (`/ontology` — o registro do vocabulario controlado DESTE produto em `core/ontology/`: o que cada termo e, **o que ele NAO e**, as palavras nuas proibidas por ambiguidade e o contrato de chaves por entidade; registro MULTI-ESCRITOR escrito pelos produtores no ato de nomear) e Competitive Benchmarking (`/benchmark` — a investigacao datada e com fonte do MERCADO em quatro fases nos turnos separados `recon -> expand -> run -> synthesize`, com **pesquisa web imprescindivel** (a primeira capacidade a declarar `WebSearch`/`WebFetch`), concorrentes nomeados **na segunda passada e por alvo**, toda afirmacao com `source_url` + `observed_at` + `confidence` porque preco e capacidade envelhecem, e o veredito `table_stakes | differentiator | parity_sufficient | trap | whitespace`, materializada em rodadas datadas per-alvo em `core/benchmark/`) e Stack & Infrastructure Strategy (`/stack-strategy` — o **dossie de evidencia que os gates decidem SOBRE**: varre o briefing e todo o `core/` e enumera **slots de decisao** ancorados na exigencia que os justifica, investiga cada um numa rodada propria com pesquisa web, e entrega a recomendacao **com a premissa nomeada** e o falsificador dela mais a **postura de migracao com os `seams_required`** que a fase 1 precisa ter; consumida como entrada primaria pelo Architecture Gate e pelo Stack Gate, que continuam sendo os unicos pontos de congelamento) e Launch & Evolution Strategy (`/launch-strategy` — o recorte do briefing em **incrementos de lancamento** com os **seams** que o incremento 0 assume em nome dos futuros: `increments[]` como ordem com dependencia (nunca calendario), `seams[]` em seis `kind` com beneficiario nomeado e custo de ausencia, e `deferred_capabilities[]` com pre-condicoes; a sintese entrega **2-3 propostas** e para no human-gate, porque o recorte e decisao do operador; `non_binding_upstream` **com contrato de consumo forte** — nao congela escopo, mas cobra a coerencia de quem congela via `deferred_capability_without_seam` e `seam_unbuilt_in_launch`). Na fase de MODELAGEM, cada onda ganha (v1.133.0+) a **Destilacao de Onda** (`/wave-distill` — o inventario dos alvos do briefing que aquela onda reivindica, com **duas passadas de eixos diferentes** e classificacao fechada; o gate de recorte com suspensao real; um substrato **nao-decisorio** por alvo que resolve as relacoes intra-onda contra a `LENS_RELATION_MATRIX` e declara o contrato de **chaves** entre lentes; e o veredito adversarial de **contexto fresco**), cujo inventario passa a ser o `universe_source` do `_dag.md`, dos 32 agentes de lente e do `coverage_gaps` do `/wave-review` — que ate a v1.132.0 construia o universo no ato de varrer. E na entrada da fase SDD nasce (v1.138.0+) a **Decomposicao de Entrega** (`/decompose` — o momento que decide a **forma** da fase seguinte, como o DAG faz pela modelagem e os gates pela arquitetura e pela stack: inventaria as **unidades entregaveis** varrendo o briefing, as nove ondas e os substratos `core/` com enumeracao **deterministica** — as lentes ja declaram ids fechados —, recorta em `F1..Fn` sob human-gate com **racional de fronteira por fatia**, e produz o `delivery_map[]` que a v1.119.0 declarou e ninguem escrevia; o mapa vira o `universe_source` do `/spec`, do `coverage_gaps` do `/spec-review` e do `sdd_progress`, que ate entao contava o proprio numerador).

> **Versao e changelog:** a **versao corrente e o arquivo `VERSION`** (espelhado em `.claude-plugin/plugin.json#version` e no campo `**Versao:**` acima). O historico completo vive em `CHANGELOG.md` e `EVOLUTION.md`. Esta secao **`**Natureza:**` descreve o plugin de forma atemporal** — NAO e changelog e NAO deve acumular marcadores `vX.Y.Z` (evita a defasagem que fazia agentes inferirem a versao errada da prosa).

---

## Identidade

Este plugin conduz um produto desde a captura do briefing em linguagem natural, passando por modelagem multi-lente (**32 lentes** em 9 ondas com 2 decision gates), decisoes arquiteturais estrategicas, congelamento de stack, especificacao executavel (SDD) e implementacao, ate a evolucao incremental — mantendo coerencia entre estrategia, forma, materia e execucao. v1.23.0+ adiciona Lente 32 Static Code Quality (cyclomatic + cognitive complexity + module size + nesting + duplication).

Opera como harness completo: feedforward (cada fase alimenta a seguinte com artefatos estaveis), feedback (cada fase pode devolver a anterior ao detectar lacuna), separacao de papeis (capacidades de captura, modelagem, decisao, especificacao e implementacao distintas), e autorregulacao (ondas, gates e pipeline SDD se auto-verificam).

---

## Principios Inviolaveis

1. **Aprovacao humana como autoridade final.** Toda decisao de produto exige aprovacao humana explicita. O plugin propoe, analisa, detecta lacunas e sugere alternativas com trade-offs, mas a palavra final e do usuario.
2. **Fonte da verdade documental antes do codigo.** O Brain e a autoridade conceitual. Codigo e projecao da verdade modelada. Divergencia tratada por propagacao bidirecional explicita.
3. **Nao preencher lacunas de modelagem na execucao.** Lacunas sao devolvidas a fase competente, nunca resolvidas localmente.
4. **Nao reinventar nomenclatura.** Toda taxonomia segue convencoes consolidadas do mercado.
5. **Schema-driving.** Toda saida segue schema proprio com saida estruturada.
6. **Spec-driving.** Implementacao obedece specs ancoradas em modelagens.
7. **Isolamento por projeto.** Pasta corrente determina escopo. Nunca cruza projetos.
8. **Fluxo bidirecional.** Cada fase pode devolver a anterior. Nunca preenche lacuna alheia.
9. **Operacoes Git sensiveis com human-gate.** Aprovacao explicita e didaticamente explicada.
10. **Autoria humana exclusiva em commits.** Sem Co-Authored-By de IA.
11. **Active track gating.** Em qualquer instante existe uma e apenas uma track ativa (trunk ou branch), declarada em `metadata.yaml#active_track`. Toda escrita no Brain resolve seu path via active_track antes de tocar disco. Toda leitura comparativa (revisao, gap-radar, wave-reviewer, spec-reviewer) usa active_track como pista corrente e o trunk como canonico. **Branches sao pistas paralelas em todas as fases** — `briefing/branches/{NNN}-{slug}/`, `modeling/branches/{NNN}-{slug}/`, `gates/branches/{NNN}-{slug}/`, `reviews/branches/{NNN}-{slug}/`, `sdd/branches/{NNN}-{slug}/`, `specs/branches/{NNN}-{slug}/`. (v1.7.0+ — `NNN` e o indice cronologico zero-padded da branch; `branch_slug` canonico permanece sem prefixo em manifestos/anchors/grafo. Ver `_core/BRANCH_FOLDER_NAMING.md`.) Cada pasta de branch e **esparsa** (so contem o que a branch tocou); leitura de artefato nao tocado faz fallback para o trunk canonico. Mudanca de track e operacao explicita do usuario via skill `/track`, ou efeito documentado da criacao de branch pelo `evolving-router`. Nenhum outro agente altera active_track. Quando active_track esta ausente em metadata legado, agentes que **escrevem** no Brain auto-migram para `{ type: trunk }` e avisam o usuario; agentes **read-only** (gap-radar, wave-reviewer, spec-reviewer) nao auto-migram — apontam a ausencia como pre-requisito faltante e instruem o usuario a rodar `/track` ou `/init` para registrar a track ativa antes de revisar. **Adendo v1.69.0+ (Canonize 360):** a **canonizacao** de substratos `core/` tambem resolve pela track ativa. O artefato `core/` permanece **global** (nao track-scoped); o **apontamento canonico** e gravado no briefing da track ativa — trunk ou `branch-briefing.md` —, e quando gravado numa branch e promovido ao trunk no merge sob human-gate (`evolving-router` §8.1bis), a **segunda escrita autorizada no briefing do trunk apos o congelamento**, ao lado do append ao `iteration_log`. Contrato normativo em `_core/ACTIVE_TRACK_RESOLUTION.md` §4.8.1. Permanecem trunk-only: o bootstrap `/empirical`, o Strategic Mapping e o `AGENTS.md` raiz do repo.

> **Convencao canonica de paths de branch (v1.7.0+):** todas as ocorrencias subsequentes de `branches/{slug}/`, `branches/{branch-slug}/` ou `branches/{branch_slug}/` neste arquivo devem ser interpretadas como `branches/{NNN}-{slug}/` no filesystem real. Path resolution canonica via `metadata.yaml#tracks.branches[{slug}].index` ou glob `branches/*-{slug}/`. Ver `_core/BRANCH_FOLDER_NAMING.md`.
12. **Eixos de decisao por onda como gate proprio.** Antes de modelar qualquer onda, o `decision-axes-gate` apresenta os eixos de decisao das lentes daquela onda agrupados por lente, propoe recomendacao com racional baseado em briefing + ondas anteriores + gates fechados, e captura escolha humana. Lentes recebem `_dag.md` da onda como input — nao reabrem eixos.
13. **Gates em branches operam em modo extend ou reopen.** Architecture Gate, Stack Gate e DAG suportam branches via dois modos. `extend` (preferencial): branch decide sobre slot novo sem invalidar ADR canonico — sem human-gate enfatico. `reopen` (excecional): branch invalida ADR canonico e cria revision-ADR — exige human-gate em **duas etapas** com justificativa registrada e severidade `critical` em `branch-manifest.md#canonical_divergences`. Para DAG, eixo reaberto silenciosamente (sem registro em `canonical_divergences.dag_axis_reopened[]`) e detectado como `dag_drift_from_canonical` pelo `wave-reviewer`. Mudanca de macro decisao do trunk dentro de uma branch sempre exige declaracao explicita.
14. **Intent declarado da branch como contrato.** Toda branch declara em `branch-manifest.md#intent` seu `purpose` (extend | adjust | replace | correct_propagated), `scope_statement` e `out_of_scope`. Esse contrato e consumido pelo `spec-reviewer` (categoria `branch_intent_drift`) para detectar specs que tocam fora do escopo declarado, contradizem o purpose, ou rompem nao-objetivos. Branch sem intent preenchido bloqueia operacao do spec-reviewer.
15. **Substratos do Brain sao Markdown.** Toda modelagem, esquema, ADR, spec, plano, task, log e mapa do Brain do projeto vive em arquivo `.md`. Esquemas naturalmente estruturados (OpenAPI, JSON Schema, payloads, esquemas de banco, configuracoes de pipeline) entram como **bloco de codigo dentro do Markdown modelador**, nunca como arquivo separado. Excecoes explicitas e restritas: `metadata.yaml`, `mcp.json`, `hooks.json`, `plugin.json`, `settings.json` (configuracao operacional) e arquivos de configuracao da aplicacao (gerenciadores de pacote, build, deploy). Capacidades que produzem artefato em formato divergente sao corrigidas como anti-padrao operacional.
16. **Graph-first universal (v1.2.0+).** Todo agente — Brain (briefing, modelagem, gates, SDD, quality, evolving, transversal) e App (impl-orchestrator, impl-frontend, impl-backend, impl-executor, impl-reviewer) — entra pelo **grafo materializado** (`{slug}-brain/_graph/edges.yaml` + `{slug}-brain/_graph/index.yaml`) antes de qualquer varredura de filesystem. O grafo entrega: lentes consumidoras de uma fonte (`reverse_index`), ancoras quebradas (`brokenness_index`), edges por tipo (`edges_by_type`), nodes existentes (`node_index`), conjuntos coesos por fragmentacao (P19). Varrer pastas para descobrir o que ler e anti-padrao operacional — gera leitura de arquivos irrelevantes, queima tokens, perde edges semanticos. Snapshot defasado = pausar + `/brain-map rebuild`. Cada artefato gravado declara `evidence.graph_snapshot.run_id` para auditoria. Pontos de entrada do plugin (P16 reflexivo): `_core/PLUGIN_BRIEFING.md` + `_core/ARCHITECTURAL_PLAYBOOK.md` + indice de agentes/skills/schemas funcionam como grafo conceitual do proprio plugin. **Adendo v1.8.0+:** verdade empirica complementar ao Brain vive em `{repo-root}/core/{tema}/*.md` (fora do Brain, irma de `{slug}-brain/` e `{slug}-app/`). Quando apontada pelo briefing via `/canonize` (v1.13.0+, renomeado em v1.15.0; alias historico: `/ingest --from-core`), materializa edges `empirical_anchor` (forward) + `empirical_anchor_reverse` (back-link via `pointed_from_anchors[]` no header do `core/`) no grafo, com nodes no namespace `core:{core_artifact_id}` do `node_index`. Radar (`/radar`) detecta drift entre `briefing.version` corrente e `core_artifact.briefing_version_at_last_update` via `_graph/index.yaml#core_drift_index[]`. **v1.69.0+:** os anchors podem viver em `briefing/branches/{NNN}-{slug}/` — os `core:` nodes derivam `track`/`branch_slug` do prefixo do path (sem campo novo), e um artefato ancorado em branch compara drift contra a versao do **branch-briefing**, nao do trunk. Doutrina canonica de divergencia (modelagem): artefatos do `core/` sao fonte da verdade empirica — briefing carrega narrativa, `core/` carrega lastro operacional validado. Detalhes em `_core/CORE_FOLDER_PROTOCOL.md`. **Adendo v1.13.0+ (renomeado em v1.15.0; aliases pt removidos em v1.18.0) — Empirical canonico:** comandos `/empirical` + `/canonize` sistematizam criacao e apontamento de artefatos `core/` via 13 arquetipos canonicos A-M (Raspagem, Browser, API/MCP, Processamento, UX, AI/LLM, Infra, Pagamentos, Mensageria, Auth, Realtime, Geracao de conteudo, Freeform). Estado pre-canonical sem pressao de tempo (aviso > 14 dias opcional, silenciavel via `silence_canonization_alert: true` no header OR extensivel via `canonization_alert_extended_until` no header). Renomeacao on-canonization quando engine canonical declarada no briefing diverge do nome atual do tema. Detalhes em `_core/EMPIRICAL_PROTOCOL.md` + `schemas/core/empirical-archetype-schema.md`.
17. **Substrato divisivel ≤ 20k tokens (v1.2.0+).** Nenhum substrato do Brain pode estourar o limite de 25k tokens da ferramenta de leitura — limite duro operacional de **20k tokens** (margem de seguranca). Quando aproxima, o substrato e **dividido pelos eixos canonicos** declarados no schema correspondente: `clients/` (eixo cliente), `applications/` (eixo aplicacao — P18), `phases/` (eixo Fase 1 / Fase 2), `parts/` (eixo livre quando os anteriores nao se aplicam). Phase 2 das lentes vive em arquivo separado `lens-NN-{nome}.phase-2.md`, NAO em secao do mesmo arquivo. Aplicacao reflexiva: arquivos de `_core/` que estouram o limite sao divididos seguindo o mesmo principio. Substrato monolitico que estoura limite e bug — bloqueia revisores via finding `partial_substrate_read` (P19).
18. **Particao cirurgica por aplicacao e cliente, em trunk e branches (v1.2.0+).** Lentes do **Grupo B** (per-aplicacao: 22, 12, 13, 17, 23, 25, 19, 8, 21, 3) e **Grupo C** (per-aplicacao + per-cliente: 5, 6, 7, 29, 31) seguem eixo hierarquico fixo `applications/{backend|frontend|services}/{services|clients}/{discriminador}.md`, em trunk e em branches. Lentes do **Grupo A** (cross-app: 1, 4, 11, 14, 24, 2, 15, 20, 28, 16, 27, 10, 9, 18, 26, 30) permanecem em arquivo unico. Branches escrevem APENAS nas aplicacoes declaradas em `branch-manifest.md#intent.applications_in_scope`; toque fora = `application_scope_drift` (subtipo de `branch_intent_drift`). Branch e UNA — `branches/{slug}/` cobre toda a evolucao, particionada internamente por aplicacao na modelagem e SDD, amarrada por um unico `branch-briefing.md` + `branch-manifest.md` + uma unica branch git em `{slug}-app/`. Mistura de eixos = `partition_violation` severidade `critical`. Razao: preserva narrativa unica de demanda sem perder cirurgia de execucao; permite branch cobrir evolucao mista (backend+frontend+i18n) com rastreabilidade total.
19. **Gramatica de fragmentacao coesa (v1.2.0+).** Todo substrato dividido (P17 ou P18) obedece gramatica estrita: arquivo-indice `{nome-base}.md` + partes em `{nome-base}/{eixo}/{discriminador}.md`. Cada parte tem cabecalho frontmatter contratual: `parent` (path do indice), `split_axis`, `discriminator`, `must_read_together_with[]` (lista de paths do conjunto coeso obrigatorio), `reading_contract: fragment_of_cohesive_set`. Cada parte abre com banner visivel em texto livre alertando que e fragmento e listando o conjunto coeso. Edges materializados pelo brain-map: `derived_from` (parte → indice), `sibling_of` (parte ↔ parte do mesmo split). Skill canonica `/brain-query cohesive {nome-base}` retorna conjunto coeso completo. Finding `partial_substrate_read` (severidade `critical`, bloqueante) em revisores quando agente le fragmento sem ler conjunto coeso.

---

## Arquitetura do Plugin

### Estrutura de pastas

```
dimmy-dev/
├── _core/                     # Verdade fundamental (NUNCA mover para fora)
│   └── DESIGN_PORTAL/         # v1.41.0+ — doutrina das suites de Design: 48 arquetipos-lente em 7 familias + DESIGN_TAXONOMY + ART_DIRECTION_CANON (v1.147.0+) + MOTION_VOCABULARY + INTERFACE_CRAFT_CANON (v1.148.0+) + LENS_APPLICATION_PROTOCOL
├── agents/                    # Definicoes de agentes (.md com frontmatter) — TOTAL: 100 agentes
│   ├── briefing/              # 29 agentes: ingest, foresight, deepen (v1.48.0+), radar, resolver, harness, system-planes, security, devops (v1.44.0+), data-vision (v1.46.0+), compliance (v1.68.0+), council, product-vision-writer, architecture-vision-writer (v1.43.0+), product-defense-writer, brand-designer, wireframe-extractor, art-director, brand-asset-producer, product-tribunal (v1.55.0+), architecture-tribunal (v1.56.0+), completeness-audit (v1.56.0+), solution-design-writer (v1.60.0+), component-orchestration-writer (v1.62.0+), benchmark-writer (v1.129.0+), stack-strategy-writer (v1.130.0+), launch-strategy-writer (v1.131.0+)
│   ├── modeling/wave-8/       # 5 agentes (v1.23.0+): lens-08-tests, lens-18-evolution, lens-26-analytics, lens-30-support, lens-32-static-code-quality
│   ├── modeling/              # 32 agentes de lente (v1.23.0+) + 2 gates + phase-2-orchestrator + decision-axes-gate + abstraction-foresight + wave-distiller (v1.133.0+)
│   │   ├── wave-0/ a wave-8/  # Agentes por onda
│   │   ├── gate-architecture/ # Architecture Decision Gate
│   │   ├── gate-stack/        # Stack Decision Gate
│   │   ├── phase-2/           # Orquestrador de fase 2
│   │   ├── abstraction-foresight.md # Abstraction Foresight Gate (pre-DAG)
│   │   └── decision-axes-gate.md # Decision Axes Gate (DAG) por onda
│   ├── sdd/                   # 5 agentes (v1.138.0+): substrate, slice, planner, stochastic, delivery-distiller
│   ├── implementing/          # 7 agentes (v1.44.0+): orchestrator, frontend, backend, executor, reviewer, eval-executor, devops
│   ├── evolving/              # 3 agentes: router, feature, bugfix
│   ├── transversal/           # 12 agentes (v1.35.0+): brain-map, claude-md-generator, git-ops, gap-radar, self-improve, project-init, migrate-project, project-structure-curator, empirical-bootstrap (renomeado de empirico-bootstrap em v1.15.0), strategic-mapper (v1.17.0+), strategic-definer (v1.17.0+), dag-derive (v1.35.0+)
│   └── quality/               # 6 agentes (v1.134.0+): qa-orchestrator, qa-executor, wave-reviewer, spec-reviewer, portal-reviewer, readiness-distiller
├── skills/                    # Skills invocaveis pelo usuario (flat: skills/<name>/SKILL.md)
│   # NOTA (v1.24.0+): briefing-resolver e agente delegado por briefing-ingest quando contradicao detectada, NAO tem skill invocavel direta (sem /resolve-briefing). Operador nao precisa invoca-lo manualmente — fluxo emerge naturalmente do /ingest.
│   ├── ingest/SKILL.md        # /ingest — ingere conteudo no briefing (postura GDD v1.14.0+)
│   ├── foresight/SKILL.md     # /foresight — sugestoes de expansao (postura GDD + Schema-First Multi-Lente v1.14.0+)
│   ├── foresight-presentation/SKILL.md  # (v1.14.0+) referencia interna — 4 invariantes + 3 cartoes arquetipicos consumidos pelo briefing-foresight
│   ├── deepen/SKILL.md        # /deepen — Briefing Depth Auditor (v1.48.0+; modos scan/resolve; aprofunda o existente + captura decisao de produto aberta)
│   ├── deepen-opacity-classes/SKILL.md  # (v1.48.0+) referencia interna — 10 Opacity Classes + decision cards + boundary map + regra de deferral ao DAG
│   ├── harness/SKILL.md       # /harness — Cognitive Harness Designer (v1.21.0+; modos list/enrich/--agent=/refresh)
│   ├── system-planes/SKILL.md # /system-planes — System Integration Planes Designer (v1.21.0+; modos list/enrich/--plane=/refresh)
│   ├── security/SKILL.md      # /security — Security Posture Designer (v1.27.0+; modos list/enrich/--domain=/refresh)
│   ├── council/SKILL.md       # /council — Council Designer dinamico (v1.32.0+; topic dedicado datado core/council/ em v1.62.0+; projeta conselho de personas-lente sob medida)
│   ├── council-archetypes/SKILL.md  # (v1.32.0+) skill protocolar canonica — projecao dinamica de personas + pipeline + foresight prompts + anti-padroes + anatomia da rodada datada
│   ├── component-orchestration/SKILL.md  # /component-orchestration — Component Orchestration (v1.62.0+; casca): mapeia a saga cross-componente de UM processo; aciona component-orchestration-writer
│   ├── component-orchestration-method/SKILL.md  # (v1.62.0+) skill protocolar canonica — os 5 stages O1-O5 + deferral ao DAG + verificacao (reusa solution-design-method + deepen-opacity-classes)
│   ├── product-vision/SKILL.md  # /product-vision — Product Vision Writer (casca): aciona product-vision-writer, materializa core/product-vision/, sugere /canonize
│   ├── product-vision-narrative/SKILL.md  # skill protocolar canonica (non_user_invocable) — metodologia da narrativa de visao de produto (5 fases + 8 leis + 20 dimensoes)
│   ├── product-tribunal/SKILL.md  # /product-tribunal — Product Tribunal (casca, v1.55.0+): conselho canonico fixo de 7 autoridades senioras de produto & negocio que criticam um substrato materializado (default core/product-vision/); rodadas datadas imutaveis em core/product-tribunal/
│   ├── product-tribunal-board/SKILL.md  # (v1.55.0+) skill protocolar canonica — roster fixo das 7 autoridades + disciplina critica (ancoragem + 3 selos severidade/horizonte/trade-off + frameworks + veredito de prontidao) + gramatica da rodada datada imutavel + anti-padroes
│   ├── product-strategy-authority/SKILL.md  # (v1.55.0+) skill de disciplina — Authority 01 Product Strategy (Cagan 4 riscos, product strategy stack, opportunity solution tree)
│   ├── business-model-authority/SKILL.md  # (v1.55.0+) skill de disciplina — Authority 02 Business Model & Unit Economics (Business Model Canvas, CAC/LTV/payback, margem)
│   ├── market-positioning-authority/SKILL.md  # (v1.55.0+) skill de disciplina — Authority 03 Market & Positioning (7 Powers Helmer, Porter, April Dunford, Moore)
│   ├── gtm-growth-authority/SKILL.md  # (v1.55.0+) skill de disciplina — Authority 04 GTM & Growth (AARRR, growth loops vs funnels, cold-start)
│   ├── jtbd-customer-authority/SKILL.md  # (v1.55.0+) skill de disciplina — Authority 05 Customer & JTBD (forces of progress, switching costs, hair-on-fire)
│   ├── risk-governance-authority/SKILL.md  # (v1.55.0+) skill de disciplina — Authority 06 Risk & Governance (risco por horizonte, dependencia/concentracao, horizon scanning regulatorio)
│   ├── adversary-premortem-authority/SKILL.md  # (v1.55.0+) skill de disciplina — Authority 07 The Adversary MANDATORIO (pre-mortem Klein, inversion Munger, reference-class forecasting)
│   ├── tribunal-protocol/SKILL.md  # (v1.56.0+) skill protocolar canonica — MOTOR compartilhado dos tribunais: disciplina critica + rodada datada imutavel + STRATEGIC-INTENT GATE + veredito + verificacao (consumido por product-tribunal-board e architecture-tribunal-board)
│   ├── architecture-tribunal/SKILL.md  # /architecture-tribunal — Architecture Tribunal (casca, v1.56.0+): autarquia tecnica de 5 autoridades que critica o design agentico/sistema implicado (default core/architecture-vision/)
│   ├── architecture-tribunal-board/SKILL.md  # (v1.56.0+) skill protocolar canonica — roster tecnico de 5 autoridades + identidade + resolucao de alvo; consome tribunal-protocol
│   ├── harness-architecture-authority/SKILL.md  # (v1.56.0+) skill de disciplina — Authority 01 Harness/Agentic-Architecture (9 dimensions, escada de right-sizing, COT-first, EDD)
│   ├── system-integration-authority/SKILL.md  # (v1.56.0+) skill de disciplina — Authority 02 System/Integration (14 Integration Planes, invariantes cross-plane)
│   ├── reliability-failure-authority/SKILL.md  # (v1.56.0+) skill de disciplina — Authority 03 Reliability/Failure (T.4/T.1 loop engineering, stop conditions, Control)
│   ├── cost-unit-economics-authority/SKILL.md  # (v1.56.0+) skill de disciplina — Authority 04 Cost/Unit-Economics (T.5, cost ceilings, tiering por no)
│   ├── adversary-architecture-authority/SKILL.md  # (v1.56.0+) skill de disciplina — Authority 05 The Adversary MANDATORIO (pre-mortem tecnico, falha combinada)
│   ├── completeness-audit/SKILL.md  # /completeness-audit — Completeness Audit (casca, v1.56.0+): auditor single-agent do essencial-mas-ausente + elicitacao de requisitos sobre um substrato (default core/product-vision/)
│   ├── completeness-audit-method/SKILL.md  # (v1.56.0+) skill protocolar canonica — metodologia: classes de gap + elicitacao + regua P0/P1/P2 + deferral ao DAG + adaptacao de registro (reusa deepen-opacity-classes como biblioteca)
│   ├── solution-design/SKILL.md  # /solution-design — Solution Design (casca, v1.60.0+): decupador tecnico construtivo de UMA feature/algoritmo (S1 viabilidade -> S2 arquitetura -> S3 algoritmo -> S4 spec), per-feature em core/solution-design/{capability}/
│   ├── launch-strategy/SKILL.md  # /launch-strategy — Launch & Evolution Strategy (casca, v1.131.0+): recorta o briefing em incrementos de lancamento com os SEAMS que o incremento 0 assume pelos futuros (recon -> run -> synthesize com 2-3 propostas e human-gate)
│   ├── launch-strategy-method/SKILL.md  # (v1.131.0+) skill protocolar canonica — 8 dimensoes + taxonomia do seam (adapter|extension_point|schema_slot|event_contract|flag|boundary) com beneficiario nomeado + a forma do _launch-map.md + o contrato de consumo nao-vinculante-com-dentes + anti-padroes
│   ├── stack-strategy/SKILL.md  # /stack-strategy — Stack & Infrastructure Strategy (casca, v1.130.0+): monta o DOSSIE DE EVIDENCIA que os gates decidem SOBRE (recon -> run por slot -> synthesize), com WebSearch/WebFetch
│   ├── stack-strategy-method/SKILL.md  # (v1.130.0+) skill protocolar canonica — 12 dimensoes de investigacao + litmus do slot + a PREMISSA NOMEADA (premise + premise_falsifier) + a postura de migracao com seams_required + anti-padroes
│   ├── benchmark/SKILL.md  # /benchmark — Competitive Benchmarking (casca, v1.129.0+): confronta o produto com o MERCADO em 4 fases (recon -> expand -> run -> synthesize); PRIMEIRA skill a declarar WebSearch/WebFetch
│   ├── benchmark-method/SKILL.md  # (v1.129.0+) skill protocolar canonica — catalogo de 12 dimensoes de investigacao + disciplina de fonte (source_url + observed_at + confidence) + vocabulario de veredito (table_stakes|differentiator|parity_sufficient|trap|whitespace) + anti-padroes
│   ├── solution-design-method/SKILL.md  # (v1.60.0+) skill protocolar canonica — as 4 stages S1-S4 + boundary map + deferral ao DAG + verificacao (reusa deepen-opacity-classes + foresight-presentation; distinta de completeness-audit [auditor] e architecture-vision [macro])
│   ├── harness-9-dimensions/SKILL.md     # (v1.21.0+; enriquecida v1.32.0) skill protocolar canonica — 9 Harness Dimensions + 70 sub-itens (com sinais de maturidade) + 11 mecanismos transversais + 10 Camadas Transversais + diretriz COT-first
│   ├── harness-integration-planes/SKILL.md  # (v1.21.0+) skill protocolar canonica — 14 Integration Planes + matriz + stack bindings + anti-padroes
│   ├── agent-evaluation-protocol/SKILL.md   # (v1.21.0+) skill protocolar canonica — EDD com 4 dimensoes + Multi-Judge + golden lifecycle
│   ├── security-domains/SKILL.md  # (v1.27.0+) skill protocolar canonica — 12 Security Domains + threat model + invariantes transversais + OWASP coverage + anti-padroes
│   ├── security-production-protocol/SKILL.md  # (v1.45.0+) skill protocolar de producao (conjunto coeso) — controles concretos: authn/sessao, headers/CSP, rate-limit/sandbox, secrets/supply-chain, audit; fronteira mecanica x hardening com devops
│   ├── devops/SKILL.md        # /devops — DevOps & Delivery Architect (v1.44.0+; pre-gate D1-D5, modos list/enrich/--domain=/refresh)
│   ├── devops-delivery-domains/SKILL.md  # (v1.44.0+) skill protocolar canonica — 12 DevOps Delivery Domains + invariantes de entrega + anti-padroes + foresight prompts
│   ├── devops-production-protocol/SKILL.md  # (v1.44.0+) skill protocolar de producao (conjunto coeso, ponte de literais concretos) — plataforma/IaC/CI/CD-GitOps/operacao
│   ├── data-vision/SKILL.md   # /data-vision — Data & Analytics Vision Designer (v1.46.0+; pre-gate V1-V3, modos list/enrich/--domain=/refresh)
│   ├── data-vision-domains/SKILL.md  # (v1.46.0+) skill protocolar canonica — 11 Data Domains applicability-gated + _boundary-map + escalas + anti-padroes + matriz Domain x Lente
│   ├── data-vision-production-protocol/SKILL.md  # (v1.68.0+) skill protocolar de producao (conjunto coeso, 5 partes) — contratos e evolucao de schema, pipelines e quality gates, instrumentacao e taxonomia de eventos, retencao/tiering/lineage operacional, experimentacao e activation loops
│   ├── compliance/SKILL.md    # /compliance — Regulatory & Compliance Posture Designer (v1.68.0+; pre-gate C1-C3, modos list/enrich/--domain=/refresh)
│   ├── compliance-domains/SKILL.md  # (v1.68.0+) skill protocolar canonica — 12 Compliance Domains applicability-gated + _regime-map + _obligation-register (dono downstream obrigatorio) + escalas + anti-padroes + matriz Domain x Lente + reversao formal da doutrina de folding de compliance (§1.1)
│   ├── compliance-production-protocol/SKILL.md  # (v1.68.0+) skill protocolar de producao (conjunto coeso, 5 partes) — consent e bases legais, DSR/RTBF, evidencia auditavel e records, residency e transferencia internacional, terceiros/DPA
│   ├── quality/SKILL.md       # /quality — Static Code Quality Report (v1.23.0+; modos padrao, --scope, --baseline, --ci-gate)
│   ├── claude-md/SKILL.md     # /claude-md estendida (v1.22.0+): --check e --refresh-canonized
│   ├── empirical/SKILL.md     # /empirical — bootstrap de prova empirica em core/ (v1.13.0+, renomeado em v1.15.0; alias pt /empirico removido em v1.18.0)
│   ├── canonize/SKILL.md      # /canonize — canoniza artefato core/ no briefing (v1.13.0+, renomeado em v1.15.0; alias pt /canonizar removido em v1.18.0)
│   ├── strategic-map/SKILL.md # /strategic-map — cria Strategic Mapping em _strategic/{slug}/ sibling de core/ (v1.17.0+; path atualizado v1.19.0+ e v1.20.0+)
│   ├── strategic-def/SKILL.md # /strategic-def — cria/atualiza definicao em _definitions/ dentro de _strategic/{slug}/ (v1.17.0+; path atualizado v1.19.0+ e v1.20.0+)
│   ├── strategic-abstraction/SKILL.md  # (v1.17.0+) skill doutrinaria interna — 4 invariantes consumida internamente
│   ├── strategic-mapping-folder-structure/SKILL.md  # (v1.17.0+) skill doutrinaria interna — heuristica densidade <8/8-20/>20kB
│   ├── strategic-abstraction-audit/SKILL.md  # (v1.17.0+) skill doutrinaria interna — auditor agnostico com 7 findings em 2 modos
│   ├── radar/SKILL.md         # /radar — cobertura do briefing vs lentes
│   ├── readiness/SKILL.md     # /readiness — prontidao para modelagem
│   ├── model/SKILL.md         # /model — avanca modelagem
│   ├── wave-distill/SKILL.md  # /wave-distill — Wave Distillation (v1.133.0+): os tres estagios ANTES do DAG de cada onda (distill/gate/substrate/verdict); o inventario vira o universe_source do _dag.md, dos 32 agentes de lente e do coverage_gaps
│   ├── wave-distill-method/SKILL.md  # (v1.133.0+) skill protocolar canonica — litmus de esfera tematica + as duas passadas de eixos diferentes + o substrato nao-decisorio + o veredito de contexto fresco + anti-padroes
│   ├── dag/SKILL.md           # /dag — Decision Axes Gate da proxima onda
│   ├── wave-review/SKILL.md   # /wave-review — revisa onda completa
│   ├── spec-review/SKILL.md   # /spec-review — revisa spec SDD (delivery-cut/slice-spec)
│   ├── track/SKILL.md         # /track — exibe ou muda track ativa
│   ├── gate-arch/SKILL.md     # /gate-arch — Architecture Decision Gate
│   ├── gate-stack/SKILL.md    # /gate-stack — Stack Decision Gate
│   ├── phase2/SKILL.md        # /phase2 — fase 2 pos-Stack Gate
│   ├── delivery-decompose/SKILL.md  # /decompose — Delivery Decomposition (v1.138.0+): o momento que decide a FORMA da fase SDD; inventaria as unidades entregaveis, recorta em F1..Fn e produz o delivery_map[] orfao desde a v1.119.0
│   ├── delivery-decompose-method/SKILL.md  # (v1.138.0+) skill protocolar canonica — litmus da unidade entregavel + os 5 criterios de fronteira + task_flag_matrix por unidade + anti-padroes
│   ├── spec/SKILL.md          # /spec — gera spec de fatia
│   ├── plan/SKILL.md          # /plan — gera plano de implementacao
│   ├── task/SKILL.md          # /task — decompoem fatia em tasks
│   ├── implement/SKILL.md     # /implement — executa task
│   ├── review/SKILL.md        # /review — revisa implementacao
│   ├── qa/SKILL.md            # /qa — ciclo de QA estruturado (feature/regression/smoke/task)
│   ├── storybook/SKILL.md     # /storybook — gera storybook
│   ├── feature/SKILL.md       # /feature — nova feature
│   ├── fix/SKILL.md           # /fix — fix com propagacao
│   ├── evolve-briefing/SKILL.md # /evolve-briefing — nova iteracao
│   ├── init/SKILL.md          # /init — inicializa projeto
│   ├── status/SKILL.md        # /status — status do projeto
│   ├── sync/SKILL.md          # /sync — sincroniza Brain <> App
│   ├── commit/SKILL.md        # /commit — commit com human-gate
│   ├── push/SKILL.md          # /push — push com human-gate
│   ├── pr/SKILL.md            # /pr — cria PR com human-gate
│   ├── abstraction-foresight/SKILL.md # /abstraction-foresight — Abstraction Foresight Gate pre-DAG (v1.11.0+)
│   ├── abstraction-protocol/SKILL.md  # (interno) taxonomia + axes da abstracao estrategica (v1.10.0+)
│   ├── deprecate/SKILL.md     # /deprecate — lifecycle terminal de artefato do Brain (v1.25.0+)
│   ├── lens-evidence-audit/SKILL.md # /lens-evidence-audit — audita evidencia canonica de lentes (v1.25.0+)
│   ├── portal-review/SKILL.md # /portal-review — auditoria dos portais de lente (v1.11.0+)
│   ├── brain-map/SKILL.md     # /brain-map — regenera mapa do Brain + grafo materializado (modos: rebuild, check, reverse-link-only)
│   ├── brain-query/SKILL.md   # /brain-query — consulta estruturada ao grafo (read-only, 15 query-types canonicos)
│   ├── brain-graph-export/SKILL.md # /brain-graph-export — exporta grafo para Graphviz DOT ou Mermaid (read-only)
│   ├── brain-trend/SKILL.md   # /brain-trend — analise temporal de tendencia do grafo (read-only)
│   ├── migrate-project/SKILL.md # /migrate-project — aplica cadeia de migracoes (v1.3.0+) com human-gate em duas etapas
│   ├── track-cleanup/SKILL.md # /track-cleanup — compacta tracks.branches mergeadas/arquivadas
│   ├── repo-config/SKILL.md   # /repo-config — configura repositories.project em metadata.yaml (v1.9.0+ single-repo)
│   ├── quality-thresholds/SKILL.md # /quality-thresholds — configura quality_thresholds (high/critical) por subcampo
│   ├── self-improve/SKILL.md  # /self-improve — auto-melhoria (v1.3.0: etapa 2.5 gera migrations/ quando materialized_impact.migration_required)
│   ├── plugin-coherence-check/SKILL.md # /plugin-coherence-check — diff _core/ vs PLUGIN_BRIEFING.md (read-only) + auditoria estrutural (--structural, --full)
│   ├── plugin-status/SKILL.md # /plugin-status — versao do plugin
│   # Grupo transversal de Design (Brand & Front-end) — v1.41.0+
│   ├── product-defense/SKILL.md    # /product-defense — Product Defense (defesa verbal + lexico multilingue)
│   ├── product-defense-method/SKILL.md  # (interno) metodologia da defesa
│   ├── branding/SKILL.md           # /branding — (v1.147.0+) orquestrador da SUITE DE BRANDING (a marca FORA do produto), com roster declarado
│   ├── brand/SKILL.md              # /brand — Brand Identity (mini-pipeline B0-B7; B4 em tres locks desde v1.147.0)
│   ├── brand-method/SKILL.md       # (interno) a mini-pipeline de marca
│   ├── brand-voice/SKILL.md        # /brand-voice — (v1.147.0+) a VOZ operacional: 4 eixos com posicao e razao, modulacao por canal, pares certo/errado
│   ├── brand-direction/SKILL.md    # /brand-direction — (v1.147.0+) a direcao de arte INSTITUCIONAL (7 eixos, 7 camadas do ART_DIRECTION_CANON)
│   ├── brand-direction-method/SKILL.md      # (interno) metodologia da direcao institucional
│   ├── brand-composition/SKILL.md  # /brand-composition — (v1.147.0+) o sistema de composicao: gramatica + um doc auto-suficiente por caso, escala POR FORMATO
│   ├── brand-composition-method/SKILL.md    # (interno) metodologia da composicao
│   ├── image-direction/SKILL.md    # /image-direction — (v1.147.0+) a direcao de imagem nos 9 eixos que o image-prompt-craft consome
│   ├── image-direction-method/SKILL.md      # (interno) metodologia da direcao de imagem
│   ├── brandbook/SKILL.md          # /brandbook — (v1.147.0+) o brand book IMAGETICO em duas fases (plano sob gate -> laminas geradas)
│   ├── brandbook-method/SKILL.md   # (interno) metodologia das laminas
│   ├── offer-design/SKILL.md       # /offer-design — (v1.147.0+) a arquitetura da OFERTA, com guardrail etico e preco como decisao do operador
│   ├── offer-design-method/SKILL.md         # (interno) catalogo de frameworks + guardrail
│   ├── uiux/SKILL.md               # /uiux — (v1.148.0+) orquestrador da SUITE DE UI/UX (a marca DENTRO do produto), com roster declarado
│   ├── ui-libraries/SKILL.md       # /ui-libraries — (v1.148.0+) descoberta de bibliotecas de interacao com pesquisa web; non_binding (o ADR e do Stack Gate)
│   ├── ui-libraries-method/SKILL.md         # (interno) metodologia da descoberta
│   ├── interaction-inventory/SKILL.md       # /interaction-inventory — (v1.148.0+) o UNIVERSO declarado de toasts, erros, dicas, estados e confirmacoes
│   ├── interaction-inventory-method/SKILL.md # (interno) metodologia do inventario
│   ├── wireframes/SKILL.md         # /wireframes — Wireframe Extraction (esqueleto, cego a estetica)
│   ├── wireframe-method/SKILL.md   # (interno) metodologia dos wireframes
│   ├── art-direction/SKILL.md      # /art-direction — Front-end Art Direction (camadas L0-bis..L4; L0-bis v1.148.0+ = direcao de experiencia + craft)
│   ├── art-direction-method/SKILL.md  # (interno) a micro-pipeline de direcao de arte
│   ├── brand-assets/SKILL.md       # /brand-assets — geracao de imagem E VIDEO via OpenRouter (chave em conversa; defaults: imagem `openai/gpt-image-2` v1.86.0+, video `kwaivgi/kling-v3.0-pro` v1.96.0+ — image-to-video a partir da still APROVADA, assincrono com job id)
│   ├── image-prompt-craft/SKILL.md # (interno) prompt de direcao de arte + QA com vision
│   ├── design/SKILL.md             # /design — orquestrador guarda-chuva de Design (v1.147.0+: `/branding` e a suite da marca fora do produto)
│   ├── animation-implementation-protocol/SKILL.md  # (interno) motion narrativo -> codigo (stack-aware)
│   ├── shader-implementation-protocol/SKILL.md     # (interno) GPU/canvas -> codigo (stack-aware)
│   ├── api-contract-protocol/SKILL.md              # (interno, v1.47.0+) contrato de API modelado -> codigo testado/versionado (CDC, mock-from-spec, expand-contract; finding contract_fidelity_gap)
│   ├── experience-stack-protocol/SKILL.md          # (interno, v1.52.0+) curadoria de bibliotecas de interacao UI/UX (drag-drop, node-canvas, data-grid, editor rico, toasts) -> ADR no Stack Gate
│   ├── content/SKILL.md            # /content — (v1.149.0+) o CORPUS de conteudo escrito ANTES da modelagem, na voz da marca; rota-0 para a implementacao
│   ├── content-method/SKILL.md     # (interno, v1.149.0+) metodologia do corpus: inventario sob gate + escrita por sub-familia + reconciliacao
│   └── content-writing-protocol/SKILL.md           # (interno, v1.53.0+; taxonomia aberta v1.54.0+) autoria 360 de conteudo escrito em impl — qualquer artefato cujo valor primario e o texto (human-facing ou model-facing) em 6 familias: F1 transacional/UX (emails, notificacoes, mensagens de erro, onboarding), F2 model-facing (system prompts transcritos, tool descriptions, prompts de guardrail estocastico, rubricas de judge, itens de golden, prompts de simulador), F3 schema-como-conteudo (descricoes de campo de structured output/OpenAPI, textos de erro de API), F4 legal/institucional (termos, privacidade, consent — human-gate obrigatorio), F5 suporte/ajuda (macros, help center, release notes), F6 projeto-especifico (catch-all) + DECUPAGEM (como enumerar as pecas de um escopo); findings content_fidelity_gap (+ subtipos coverage/legal_gate_missing) + i18n_externalization_gap
├── schemas/                   # Schemas de saida estruturada
│   ├── briefing/              # Schema do briefing
│   ├── modeling/              # Schema generico + 32 schemas por lente (v1.23.0+)
│   │   └── per-lens/          # lens-01-schema.md a lens-32-schema.md
│   ├── gates/                 # Schemas dos gates (architecture + stack + decision-axes)
│   ├── quality/               # Schemas de qualidade (wave-review + spec-review)
│   ├── sdd/                   # Schemas de substrate, delivery-cut, slice-spec, stochastic-spec, impl-plan, task
│   ├── project/               # Schemas de metadata, brain-map, claude-md, bug-log, operational-log, branch-manifest
│   ├── _graph/                # Schemas do grafo materializado (edge-schema, graph-snapshot-schema)
│   └── plugin/                # Schema de changelog + migration-impact-schema (v1.3.0)
├── templates/                 # Templates de documentos
│   ├── brain/                 # metadata.yaml, briefing.md, branch-briefing.md, branch-manifest.md, branch-gate-mode.md, decision-axes.md, lens-output.md, adr.md, local-adr.md, spec.md, task.md, bug-log.md, roadmap.md
│   └── app/                   # claude-md-global.md, claude-md-specific.md, readme.md
├── hooks/                     # PostToolUse: reverse-link automatico do Brain (hooks.json + brain_reverse_link_hook.py) + geradores de ativo (generate_image.py, generate_video.py v1.96.0+)
│                              #   Stop: brain_drift_check_hook.py — SEIS classes (v1.120.0+): counter_drift,
│                              #   broken, section_drift, block_undeclared, stale_persistent (medido em DIAS,
│                              #   com cronico e recem-persistente separados) e artifact_integrity
├── migrations/                # Cadeia versionada de migracoes pos-upgrade (v1.3.0+) — README.md + v{X.Y.Z}-to-v{X.Y.Z}.md
├── .claude-plugin/
│   └── plugin.json            # Manifesto
├── CLAUDE.md                  # ESTE ARQUIVO
├── README.md                  # Documentacao publica
├── CHANGELOG.md               # Historico de versoes
└── GUIDE.md                   # Guia de uso
```

> **Nota canonica (v1.25.0+) — ausencia de `commands/`:** o dimmy-dev NAO usa pasta `commands/`. Toda invocacao de slash command resolve via skill em `skills/<nome>/SKILL.md` — cada SKILL.md tem frontmatter `description` + `argument-hint` + `allowed-tools` que o Claude Code consome diretamente como definicao de comando. Tentar materializar capability via `commands/` por convencao implicita gera estrutura paralela orfa. Para criar comando novo: criar skill em `skills/<nome-em-kebab>/SKILL.md` com frontmatter completo.

### Fases e fluxo macro

```
BRIEFING -> MODELING (9 ondas + 2 gates) -> SDD -> IMPLEMENTING -> EVOLVING
                 |                               |
    Architecture Decision Gate          Stack Decision Gate
    (entre Onda 1 e Onda 2)            (entre Onda 7 e Onda 8)
```

### Ondas de modelagem

| Onda | Lentes | Foco |
|------|--------|------|
| 0 | 24, 2, 15 | Enquadramento (posicionamento, requisitos, oportunidades) |
| 1 | 20, 28, 16 | Restricoes externas (governance, privacy, risks) |
| **GATE** | Architecture | Congela forma: estilo, topologia, superficies, tenancy, AI, org codigo |
| 2 | 1, 4, 11 | Nucleo semantico (domain, behavior, events) |
| 3 | 22, 14, 3, 27 | Estrutura (systems, coupling, data, teams) |
| 4 | 10, 12, 9 | Abstracoes e fronteiras (structural, integrations, variability) |
| 5 | 5, 31, 6, 7, 29 | Experiencia (experience, surfaces, UI macro, components, content) |
| 6 | 13, 21, 17 | Execucao (orchestration, harness, observability) |
| 7 | 23, 25, 19 | Plataforma e economia (platform, release, cost) |
| **GATE** | Stack | Congela materia: tecnologias concretas |
| 8 | 8, 18, 26, 30, 32 | Validacao e continuidade (tests, evolution, analytics, support, **static code quality** v1.23.0+) |
| Phase 2 | **15 lentes (v1.26.0+)** | Reprocessamento pos-Stack Gate com stack concreta — adiciona Lens 32 (ferramenta concreta de analise estatica: SonarQube/CodeClimate/Qodana/CodeScene/Codacy/DeepSource + plugins linguagem-especificos + gates CI/CD per provider) |

---

## Estrutura de Projeto (criada pelo plugin)

```
{project-slug}/
├── CLAUDE.md                                # v1.8.0+: mapa raiz do projeto (gerado por /init a partir de templates/project-root-claude-md.md)
├── {project-slug}-app/                      # Codigo executavel
│   ├── frontend/{client}/                   # web, mobile, extension, desktop
│   └── backend/{service}/                   # Servicos de backend
├── {project-slug}-brain/                    # Fonte da verdade documental canonica (Brain)
│   ├── metadata.yaml                        # Lastro: slugs, repos, git author, active_track, product_locales, applications, core_drift_thresholds (v1.8.0+ opcional)
│   ├── CLAUDE.md                            # Mapa de arquitetura do Brain
│   ├── briefing/                            # Briefing estruturado
│   │   ├── briefing.md                      # trunk (imutavel apos congelamento). v1.7.0+: briefing-consolidated.md descontinuado.
│   │   └── branches/{NNN}-{slug}/           # v1.7.0+ pasta numerada — branch-briefing.md + branch-manifest.md
│   ├── modeling/                            # 9 ondas + phase-2 (cada onda com _dag.md)
│   │   ├── wave-N/                          # trunk
│   │   └── branches/{NNN}-{slug}/           # v0.4.0+ — modelagem da branch (esparsa). v1.7.0+ pasta numerada.
│   │       └── wave-N/                      # so para ondas tocadas pela branch
│   │           ├── _dag.md                  # DAG da branch para esta onda
│   │           └── lens-NN-*.md
│   ├── gates/                               # ADRs dos gates
│   │   ├── architecture/                    # trunk (imutavel apos pipeline)
│   │   ├── stack/                           # trunk (imutavel apos pipeline)
│   │   └── branches/{NNN}-{slug}/           # v0.4.0+ — gates da branch. v1.7.0+ pasta numerada.
│   │       ├── architecture/                # _mode.md + adr-NNN-extend|revision-*.md
│   │       └── stack/                       # _mode.md + adr-NNN-extend|revision-*.md
│   ├── reviews/                             # Relatorios de wave-review e spec-review
│   │   ├── wave-N/_review.md                # trunk
│   │   └── branches/{NNN}-{slug}/           # v0.4.0+. v1.7.0+ pasta numerada.
│   │       ├── wave-N/_review.md
│   │       ├── spec-review/{spec_id}.md
│   │       ├── impl/{task-id}.md            # v1.58.0+ — impl-review persistido (veredito + correction_items)
│   │       └── evals/{run-id}.md            # v1.58.0+ — eval-report ancorado (EDD; run bruto no App)
│   ├── sdd/                                 # Substrate, deliveries, contracts (golden datasets vivem no App: {slug}-app/evals/datasets/, P15)
│   │   ├── deliveries/, plans/, tasks/      # trunk
│   │   ├── model-playbook.md                # v1.59.0+: playbook de selecao de modelo (EDD) — rankings/benchmarks por task_fingerprint (append-only)
│   │   └── branches/{NNN}-{slug}/           # v0.4.0+. v1.7.0+ pasta numerada.
│   ├── specs/                               # Specs executaveis
│   │   └── branches/{NNN}-{slug}/           # v0.4.0+. v1.7.0+ pasta numerada.
│   ├── evolution/                           # ADR revisions + bug log
│   ├── roadmap/                             # Roadmap do projeto
│   ├── operational/logs/                    # Logs operacionais estruturados
│   └── _graph/                              # Grafo materializado (edges.yaml + index.yaml + history/)
├── core/                                    # v1.8.0+: Verdade empirica complementar (mockups, relatorios tecnicos, decision logs, JSONs validados)
│   ├── README.md                            # Convencao da pasta (gerado por /init a partir de templates/core-folder-readme.md)
│   └── {tema-empirico}/                     # Empirical Canonical (canonical_topic: empirical_proof | freeform)
│       └── *.md                             # Cada arquivo ganha header canonico injetado pelo hook brain_reverse_link_hook
│                                            #   (ver schemas/core/core-artifact-schema.md + _core/CORE_FOLDER_PROTOCOL.md)
└── _strategic/                              # v1.20.0+: pasta agregadora canonica de Strategic Mappings sibling de core/ (lazy)
    └── {slug-mapping}/                      # Strategic Mappings em estrutura tripartite (canonical_topic: strategic_mapping)
        ├── README.md                        # Mapping raiz
        ├── {tema}/                          # Subpastas tematicas
        └── _definitions/                    # Pasta reservada (cresce via /strategic-def)
```

**v1.20.0+: Strategic Mapping em `_strategic/` sibling de `core/`.** A partir de v1.20.0, todos os Strategic Mappings (SMs) vivem em `{repo-root}/_strategic/<slug-mapping>/` (materializada lazy na primeira invocacao de `/strategic-map` ou `/strategic-def`), **sibling de `core/` no repo root** — separacao semantica completa de Empirical Canonical (que vive em `core/<slug>/`). SM e camada paralela transversal sem contrato pre-canonical -> canonical obrigatorio — removivel a qualquer momento sem afetar o substrato canonico em `{slug}-brain/`. Slug `_strategic` reservado (bloqueado em `/strategic-map`). Trajetoria historica: v1.17.0-v1.18.0 SM em `core/<slug>/` direto; v1.19.0 em subpasta `core/_strategic/<slug>/`; v1.20.0+ sibling de `core/` no repo root. Projetos materializados em versoes anteriores precisam rodar `/migrate-project` (cadeia v1.18->v1.19->v1.20 automatica) — aplica `migrations/v1.19.0-to-v1.20.0.md` para mover SMs.

**Princípio de pista paralela esparsa:** Pasta `branches/{NNN}-{slug}/` em qualquer fase só contém o que a branch tocou. O que não foi tocado é lido por **fallback do trunk** (canônico). Resolução comparativa: branch primeiro, trunk se ausente. (v1.7.0+: prefixo `NNN` zero-padded preserva ordem cronológica de criação no filesystem — `branch_slug` canônico permanece sem prefixo em manifestos/anchors/grafo. Ver `_core/BRANCH_FOLDER_NAMING.md`.)

---

## Convencoes

### Idioma

A convenção de idioma opera em **três níveis distintos**. Cada nível tem regra própria — confundir níveis é anti-padrão.

**Nível 1 — Arquivos do plugin (operacional, técnico).** `_core/`, `agents/`, `skills/`, `schemas/`, `templates/`, `hooks/`, `CLAUDE.md`, `README.md`, `GUIDE.md`, `CHANGELOG.md`, `plugin.json`. Prosa operacional em **português brasileiro com ortografia completa — acentos e diacríticos preservados** (UTF-8 é a convenção canônica do plugin desde v1.61.0); termos técnicos em inglês (nomes de pastas, fases, agentes, skills, lentes, gates, schemas, identificadores, taxonomia de padrões). Camada estável — não muda por idioma do projeto.

**Nível 2 — Artefatos do Brain do projeto.** Briefing, modelagens das lentes, ADRs, specs, planos, tarefas, logs, mapas. Prosa operacional em **português brasileiro (ou o idioma do operador) com acentuação completa**, como no Nível 1; termos técnicos em inglês permanecem. Quando o operador opera em outro idioma, o conteúdo do Brain segue o idioma e a ortografia corretos dele. Os agentes de modelagem produzem aqui — preservam acentuação e diacríticos.

**Nível 3 — Conteúdo destinado ao produto final.** Copy de páginas, microcopy, mensagens de sistema do produto, prompts de agentes-do-produto (quando o projeto é um produto agêntico), traduções i18n, conteúdo CMS, glossários voltados ao usuário final. Texto produzido **no idioma e ortografia corretos do locale-alvo**, com acentos, diacríticos, caracteres especiais e convenções ortográficas completas do locale. Pseudo-código "sem acento" é proibido aqui — a precisão ortográfica é contrato com o usuário final do produto.

**Sem travessão em conteúdo product-facing (v1.63.0+).** O travessão (em-dash, caractere `—`, U+2014) não é usado em nenhum conteúdo Nível 3 gerado: copy, microcopy, mensagens de sistema, e-mails transacionais, notificações, mensagens de erro, prompts expostos ao usuário, i18n e CMS. É um marcador estilístico associado a texto gerado por IA; no lugar dele, usar vírgula, parênteses, dois-pontos, ponto final, ou reescrever a frase. Não confundir com o hífen (`-`) de palavras compostas nem com a meia-risca de intervalos, que permanecem válidos. A regra vale para a saída Nível 3 independentemente da cadeia autora (content-writing-protocol OU a cadeia on-page phrasebook -> wireframe -> art-direction -> impl-frontend).

**Sem emoji em conteúdo product-facing por padrão (v1.64.0+).** Conteúdo Nível 3 gerado não usa emoji por padrão: copy, microcopy, mensagens de sistema, e-mails transacionais, notificações, mensagens de erro, prompts expostos ao usuário, i18n e CMS. Como o travessão, emoji é um marcador frequente de texto gerado por IA e informal demais para a maioria dos contextos transacionais e institucionais. **Exceção sobreponível pela marca:** quando `core/product-defense/` (voz e léxico) ou o brand book sancionam explicitamente emoji como escolha deliberada de voz, o uso é permitido dentro do escopo sancionado — a autoridade da voz é do product-defense, não uma regra cega. Diferente do travessão (proibição absoluta, com substituto de pontuação), o emoji é **default-off com override de marca**.

**Reforço (v1.61.0+).** A prosa legada sem acentos que ainda exista nos arquivos do plugin é **resíduo histórico** (a antiga "compatibilidade ASCII") e **não governa a saída dos agentes**: todo texto novo — do plugin ou de projeto — é UTF-8 com a ortografia correta do idioma/locale-alvo. Reescrever o legado em massa não é exigido nem viável. A **única** exceção ASCII é a **higiene de identificadores**: slugs, âncoras de seção, nomes de arquivo/pasta e **literais de eixo do DAG** permanecem ASCII sem acento — são identificadores que alimentam os hashes de edge do grafo (`hooks/brain_rebuild.py`; `_core/ANCHOR_RESOLUTION_PROTOCOL.md`; `_core/DAG_DERIVATION_CONTRACT.md`; slug de termo do Strategic Mapping). Nunca confundir "identificador ASCII" com "prosa sem acento".

**Configuração canônica.** Idioma principal e locales suportados ficam em `metadata.yaml#product_locales` — capturados na inicialização do projeto, propagados como pré-decididos para os eixos de DAG das Lentes 5 (Experience) e 29 (Content), e consumidos pelos geradores de CLAUDE.md de cada cliente/serviço (que incluem instrução explícita de idioma na pasta correspondente).

### Formato de arquivos (Principio Inviolavel 15)

- **Markdown (.md) — substrato unico do Brain.** Toda modelagem, schema, ADR, spec, plano, task, log e mapa do Brain do projeto vive em arquivo `.md`.
- **Esquemas estruturados como bloco de codigo dentro do `.md`.** Quando uma modelagem precisa expressar OpenAPI, JSON Schema, payload de evento, esquema de banco, configuracao de pipeline ou outro conteudo naturalmente estruturado, ele entra como ` ```yaml `, ` ```json `, ` ```sql ` (etc.) **dentro do `.md` da lente ou ADR que o modela**. Nunca arquivo separado.
- **Excecoes explicitas e restritas:** `metadata.yaml`, `mcp.json`, `hooks.json`, `plugin.json`, `settings.json` (configuracao operacional do plugin/projeto) e arquivos de configuracao da aplicacao (gerenciadores de pacote, build, deploy) na pasta `{slug}-app`.

**Exemplo canonico — esquema OpenAPI modelado dentro da lente de Integracoes.**

`````markdown
# Lente 12 — Integracao com Servico de Pagamento (Stripe)

## Contrato OpenAPI

```yaml
openapi: 3.0.3
info: { title: Payments API, version: 1.0.0 }
paths:
  /charges:
    post:
      requestBody:
        content:
          application/json:
            schema:
              type: object
              required: [amount, currency, customer_id]
              properties:
                amount: { type: integer }
                currency: { type: string, enum: [BRL, USD] }
                customer_id: { type: string }
```

## Eventos Emitidos

```json
{ "event": "charge.created", "version": "1.0", "payload": { "charge_id": "string", "amount": "integer" } }
```
`````

A lente acima vive em `lens-12-integrations.md` (ou subpasta dedicada). O OpenAPI e o evento sao **conteudo do `.md`**, nao arquivos separados.

### Identificadores dinamicos
- Variaveis em templates usam `{delimitadores-por-chaves}`: `{project-slug}`, `{client}`, `{service}`, `{bounded-context}`.

### Formato de ancora (anchor format)
- Toda referencia entre artefatos do Brain: path relativo ao root do Brain + secao opcional com `#`.
- Exemplo: `{slug}-brain/modeling/wave-2/lens-01-domain.md#bounded-context-pedidos`

### Versionamento
- **Plugin:** SemVer (MAJOR.MINOR.PATCH) obrigatorio. NUNCA usar `[Unreleased]` no CHANGELOG. **Checklist canonico de bump (todos os bump-targets A-E, na mesma release):** `_core/BUMP_PROTOCOL.md` — auditado por `/plugin-coherence-check --version-marker-audit` + `node scripts/render-hero.mjs --check`. Esquecer a hero (B7), `providers/codex/plugin.json` (A3), `VERSION` (A2) ou `GUIDE.md` (C10) e bump incompleto.
- **Projeto:** SemVer gerenciado pelo plugin. Conventional Commits. Autoria humana exclusiva.

### Convencao de cores nos agentes (frontmatter `color:`) (v1.5.0+)

Cores no frontmatter dos agentes seguem mapeamento por **fase + papel canonico**, nao por preferencia estetica. Servem como pista visual rapida em listagens (`/agents`, logs, telemetria) e devem ser respeitadas em novos agentes.

| Fase / categoria                   | Cor padrao | Excecoes documentadas                                                |
|------------------------------------|------------|----------------------------------------------------------------------|
| Modeling — Wave 0 (enquadramento)  | `blue`     | —                                                                    |
| Modeling — Wave 1 (restricoes)     | `red`      | Restricoes externas sao "alerta arquitetural"                        |
| Modeling — Wave 2 (nucleo)         | `green`    | Nucleo semantico e fundacao "viva"                                   |
| Modeling — Wave 3 (estrutura)      | `yellow`   | Estrutura organiza — cor neutra                                      |
| Modeling — Wave 4 (abstracoes)     | `cyan`     | Fronteiras e variabilidade — cor "boundary"                          |
| Modeling — Wave 5 (experiencia)    | `magenta`  | Experiencia/UX — cor "criativa"                                      |
| Modeling — Wave 6 (execucao)       | `blue`     | Operacoes em runtime — observabilidade/orquestracao                  |
| Modeling — Wave 7 (plataforma)     | `yellow`   | Plataforma e custo — categoria estrutural                            |
| Modeling — Wave 8 (validacao)      | `green`    | Fechamento + continuidade — verde como Wave 2 (ciclo se repete)      |
| Gates (architecture, stack)        | `red`      | Decisoes "ponto de nao retorno" — alerta consciente                  |
| Decision Axes Gate (DAG)           | `purple`   | Gate transversal a ondas — cor unica                                 |
| Modeling — wave-distiller          | `purple`   | Wave Distiller (v1.133.0+) — destilacao da onda antes do DAG; gate transversal a ondas, como o proprio DAG: nao pertence a nenhuma onda e roda em todas |
| SDD — delivery-distiller           | `purple`   | Delivery Distiller (v1.138.0+) — decomposicao da modelagem em fatias antes do SDD; gate transversal a fases, como o DAG e o wave-distiller: nao pertence a nenhuma fatia e decide a forma de todas |
| Phase 2 orchestrator               | `cyan`     | Reprocessamento + variabilidade pos-stack                            |
| Briefing — ingest                  | `blue`     | Captura inicial — cor "entrada"                                      |
| Briefing — foresight               | `green`    | Sugestoes generativas — cor "criativa"                               |
| Briefing — deepen                  | `orange`   | Briefing Depth Auditor (v1.48.0+) — captura de decisao aberta + transicao briefing->modelagem; cor "transicao" (espelha evolving-router) |
| Briefing — radar                   | `yellow`   | Cobertura/diagnostico — cor "estrutural"                             |
| Briefing — resolver                | `red`      | Resolucao de bloqueio — cor "alerta"                                 |
| Briefing — harness                 | `green`    | Cognitive Harness Designer (v1.21.0+) — sugestoes generativas        |
| Briefing — system-planes           | `blue`     | System Integration Planes Designer (v1.21.0+) — entrada/topologia    |
| Briefing — security                | `red`      | Security Posture Designer (v1.27.0+) — alerta de seguranca           |
| Briefing — devops                  | `yellow`   | DevOps & Delivery Architect (v1.44.0+) — plataforma/entrega; cor estrutural (como Wave 7 Platform e git-ops) |
| Briefing — data-vision             | `cyan`     | Data & Analytics Vision Designer (v1.46.0+) — dados como fronteira semantica; cor "boundary" (espelha Wave 4 e impl-backend) |
| Briefing — compliance              | `red`      | Regulatory & Compliance Posture Designer (v1.68.0+) — obrigacao regulatoria como restricao externa imposta ao produto; cor de restricao (espelha Wave 1, a Lente 20 Governance que e seu lar de modelagem, e o briefing-security que e seu par mecanico). Divergencia justificada: compliance e security compartilham a semantica de restricao com recortes ortogonais (a obrigacao x a mecanica de protecao) |
| Briefing — council                 | `purple`   | Council Designer (v1.32.0+; topic dedicado datado v1.62.0+) — deliberacao multi-perspectiva transversal |
| Briefing — product-vision          | `orange`   | Product Vision Writer — capacidade transversal pre-briefing; cor de transicao/fluxo (compartilhada com briefing-deepen, v1.48.0+ — ambos operam na transicao para a modelagem) |
| Briefing — architecture-vision     | `orange`   | Architecture Vision Writer (v1.43.0+) — visao arquitetural ponta a ponta pre-briefing; cor de transicao/fluxo (familia visao upstream, como product-vision/solution-design) |
| Briefing — product-tribunal        | `purple`   | Product Tribunal (v1.55.0+) — critica adversarial multi-autoridade sobre substrato materializado; familia council (deliberacao/critica multi-perspectiva transversal), como briefing-council; o Adversary e uma de sete autoridades, nao a identidade do board |
| Briefing — architecture-tribunal   | `purple`   | Architecture Tribunal (v1.56.0+) — par tecnico do Product Tribunal; critica adversarial do design agentico/sistema; mesmo motor `tribunal-protocol`; familia council/tribunal |
| Briefing — completeness-audit      | `orange`   | Completeness Audit (v1.56.0+) — auditor single-agent de completude (essencial-mas-ausente + elicitacao de requisitos); familia deepen (transicao visao->modelagem), como briefing-deepen |
| Briefing — solution-design         | `orange`   | Solution Design Writer (v1.60.0+) — decupador tecnico construtivo per-feature (viabilidade->arquitetura->algoritmo->spec); familia visao upstream (uma altitude abaixo de architecture-vision); cor de transicao/fluxo (como product-vision/architecture-vision) |
| Briefing — component-orchestration | `orange`   | Component Orchestration Writer (v1.62.0+) — mapeador da saga cross-componente de um processo (product-wide, per-processo); familia visao upstream (decomposicao, como solution-design); cor de transicao/fluxo |
| Briefing — benchmark               | `cyan`     | Benchmark Writer (v1.129.0+) — investigacao do MERCADO; cor "boundary" (como data-vision, impl-backend e empirical-bootstrap): a capacidade olha para FORA da fronteira do produto. Divergencia justificada da familia visao upstream (`orange`) — aquelas PROJETAM o produto; esta investiga terceiros e nao produz postura |
| Briefing — stack-strategy          | `yellow`   | Stack Strategy Writer (v1.130.0+) — dossie de decisao de stack/infra; cor estrutural de plataforma (espelha Briefing — devops, Wave 7 Platform e impl-devops). A capacidade instrui os gates sobre MATERIA, e a materia e a familia amarela |
| Briefing — launch-strategy         | `orange`   | Launch Strategy Writer (v1.131.0+) — recorte de lancamento e evolucao; cor de transicao/fluxo (familia visao upstream, como product-vision, solution-design e component-orchestration): a capacidade vive na transicao do briefing para a modelagem e recorta o que ela vai modelar primeiro |
| Briefing — product-defense          | `cyan`     | Product Defense Writer (v1.41.0+) — defesa verbal + lexico; grupo de Design |
| Briefing — brand-designer           | `magenta`  | Brand Designer (v1.41.0+) — identidade de marca; cor criativa |
| Briefing — brand-art-director       | `magenta`  | Brand Art Director (v1.147.0+) — a direcao de arte INSTITUCIONAL, o sistema de composicao e a direcao de imagem; cor criativa |
| Briefing — offer-designer           | `cyan`     | Offer Designer (v1.147.0+) — a arquitetura da oferta, com guardrail etico e pesquisa web; cor de investigacao |
| Briefing — ui-librarian             | `cyan`     | UI Librarian (v1.148.0+) — descoberta de bibliotecas de interacao com pesquisa web real; cor de investigacao |
| Briefing — interaction-designer     | `magenta`  | Interaction Designer (v1.148.0+) — o universo declarado de toasts, erros, dicas, estados e confirmacoes; cor criativa |
| Briefing — content-writer           | `cyan`     | Content Writer (v1.149.0+) — o corpus de conteudo escrito antes da modelagem, com human-gate e disclaimer no corpus legal; cor de investigacao |
| Briefing — wireframe-extractor      | `yellow`   | Wireframe Extractor (v1.41.0+) — esqueleto estrutural; cor estrutural |
| Briefing — art-director             | `magenta`  | Art Director (v1.41.0+) — direcao de arte de front-end; cor criativa |
| Briefing — brand-asset-producer     | `green`    | Brand Asset Producer (v1.41.0+) — geracao de imagem; cor viva |
| SDD — substrate                    | `blue`     | Consolidacao base                                                    |
| SDD — slice                        | `green`    | Geracao de spec — cor "criativa"                                     |
| SDD — planner                      | `yellow`   | Decomposicao em tasks — estrutural                                   |
| SDD — stochastic                   | `magenta`  | Componentes estocasticos (LLM, agentes) — cor "criativa estendida"   |
| Implementing — orchestrator        | `blue`     | Coordenacao                                                          |
| Implementing — frontend            | `magenta`  | UI/cliente — cor de experiencia                                      |
| Implementing — backend             | `cyan`     | Servico/fronteira                                                    |
| Implementing — executor            | `green`    | Execucao real — cor "viva"                                           |
| Implementing — reviewer            | `red`      | Revisao critica — cor "alerta"                                       |
| Implementing — devops              | `yellow`   | DevOps Engineer (v1.44.0+) — materializacao de entrega (IaC/CI-CD/config). Diverge da familia Implementing por semantica de plataforma (espelha Briefing — devops e Wave 7) |
| Evolving — router                  | `orange`   | Decisao de rota (route/branch) — cor "transicao"                     |
| Evolving — feature                 | `green`    | Adicao de capacidade                                                 |
| Evolving — bugfix                  | `red`      | Correcao de defeito                                                  |
| Quality — qa-orchestrator          | `yellow`   | Coordenacao de QA                                                    |
| Quality — qa-executor              | `green`    | Execucao de testes                                                   |
| Quality — wave-reviewer            | `yellow`   | Revisao estrutural                                                   |
| Quality — spec-reviewer            | `yellow`   | Revisao estrutural                                                   |
| Quality — readiness-distiller      | `yellow`   | Readiness Distiller (v1.134.0+) — destilacao do plano de ataque da prontidao; revisao estrutural, como wave-reviewer e spec-reviewer |
| Transversal — brain-map            | `blue`     | Indexacao/grafo                                                      |
| Transversal — claude-md-generator  | `purple`   | Geracao de instrucoes — cor "transversal"                            |
| Transversal — gap-radar            | `red`      | Diagnostico de lacunas — alerta                                      |
| Transversal — git-ops              | `yellow`   | Operacoes de git                                                     |
| Transversal — migrate-project      | `orange`   | Transicao versionada — cor "transicao"                               |
| Transversal — project-init         | `green`    | Bootstrap                                                            |
| Transversal — self-improve         | `orange`   | Auto-evolucao — cor "transicao"                                      |
| Transversal — strategic-mapper     | `magenta`  | Materializa conhecimento estrategico estruturado (v1.17.0+)         |
| Transversal — strategic-definer    | `cyan`     | Define vocabulario controlado interno ao mapping (v1.17.0+)         |
| Transversal — empirical-bootstrap  | `cyan`     | Bootstrap de prova empirica em core/ — fronteira/entrada (v1.15.0+) |
| Transversal — project-structure-curator | `blue` | Indexacao/mapa — sub-passo do /brain-map rebuild (v1.9.0+)          |
| Transversal — dag-derive           | `blue`     | Derivacao do DAG a partir do Portal — indexacao/grafo (v1.35.0+)    |

**Cores aceitas pelo Claude Code:** `red`, `green`, `yellow`, `blue`, `magenta`, `cyan`, `purple`, `orange`. Outras cores nao sao reconhecidas. Novos agentes devem seguir o mapeamento acima — divergencia exige justificativa em PR ou changelog.

### Decision Axes Gate (DAG) por onda
- Antes de cada onda de modelagem, o `decision-axes-gate` apresenta os eixos de decisao das lentes daquela onda agrupados por lente.
- Output: `{brain-root}/modeling/wave-N/_dag.md` na track ativa.
- Lentes da onda recebem o `_dag.md` como input estruturado e modelam dentro do escopo escolhido.
- Fonte de eixos: `_core/DECISION_AXES_BY_LENS.md` (DAG canonico — v1.13.0+ sincronizado bidirecionalmente com `_core/MODELING_PORTAL/core/lens-NN-{slug}/axis-cross.md`. Substrato `_core/MODELING_FRAMEWORK.md` foi deprecated em v1.13.0). Protocolo formal de sincronia em `_core/PROTOCOLO_SINCRONIA_BIDIRECIONAL_PORTAL_DAG.md`. **Em v1.16.0** a divida tecnica de drift residual fechada: 1.492 eixos sincronizados perfeitamente nas 31 lentes pre-existentes, drift global zero. **Em v1.23.0** Lente 32 Static Code Quality adicionada com 13 eixos novos espelhados perfeitamente entre Portal e DAG no momento da introducao. Padrao canonico consolidado: os literais de eixo do DAG sao identificadores ASCII (ver `DAG_DERIVATION_CONTRACT.md`); a prosa segue a convencao UTF-8 do plugin (v1.61.0+); termos taxonomicos em ingles.
- Fase 2 pos-Stack Gate **herda** o DAG da Fase 1 — so reabre eixo se o Stack Gate exigir.

### Wave Review pos-onda
- Apos cada onda, o `wave-reviewer` compara modelagem da onda contra: briefing da track, briefing consolidado, ondas anteriores na track, ondas correspondentes do trunk (canonico), gates fechados, DAG da onda.
- Categorias de finding: coverage_gaps, internal_incoherences, canonical_divergences, dag_drift, dag_drift_from_canonical, ubiquitous_language_drift, canonical_adr_invalidation_check.
- Severidade `critical` bloqueia avanco por default; usuario pode override com justificativa registrada.
- Path do relatorio na track: `reviews/wave-N/_review.md` (trunk) ou `reviews/branches/{slug}/wave-N/_review.md` (branch).

### Spec Review pos-spec SDD (NOVO em v0.4.0)
- Apos `delivery-cut` e/ou `slice-spec` gerados, antes de `/plan`, `/task` ou `/implement` da fatia, o `spec-reviewer` revisa semanticamente a spec.
- Compara spec contra: briefing da track, briefing consolidado, modelagens ancoradas em `anchor_refs`, ADRs aplicaveis, trunk canonico (quando branch), e — sobretudo — `branch-manifest.md#intent` (quando branch).
- Categorias: coverage_gaps, internal_incoherences, canonical_divergences, modeling_drift, branch_intent_drift, ubiquitous_language_drift, substrate_staleness, dod_completeness_gap, design_canonical_divergence, transversal_binding_gap, content_profile_gap, empirical_binding_gap (v1.57.0+), finding_unabsorbed (v1.81.0+).
- `branch_intent_drift` e categoria propria — detecta spec da branch que toca `out_of_scope`, contradiz `purpose` ou desvia de `scope_statement`.
- Severidade `critical` bloqueia `/plan`, `/task` e `/implement` da fatia revisada; usuario pode override com justificativa registrada.
- Path do relatorio: `reviews/spec-review/{spec_id}.md` (trunk) ou `reviews/branches/{slug}/spec-review/{spec_id}.md` (branch).

### Gates em branches (NOVO em v0.4.0)
- Architecture Gate, Stack Gate e Decision Axes Gate suportam branches via `gates/branches/{slug}/{gate}/`.
- Cada gate da branch tem `_mode.md` declarando `extend` ou `reopen`.
  - `extend`: branch decide sobre slot novo. Sem invalidacao de ADR canonico. Human-gate normal.
  - `reopen`: branch invalida ADR canonico do trunk. Cria `adr-NNN-revision-*.md`. Human-gate enfatico em **duas etapas** com justificativa registrada. Severidade `critical` em `branch-manifest.md#canonical_divergences.adr_invalidations[]`.
- DAG da branch detecta eixos reabertos vs trunk e classifica em `inherited` / `reopened` / `independent`. Reabertura silenciosa = drift critico detectado pelo `wave-reviewer`.

### Branch Intent (NOVO em v0.4.0)
- Toda branch declara em `branch-manifest.md#intent`:
  - `purpose`: extend | adjust | replace | correct_propagated.
  - `scope_statement`: o que a branch declara fazer.
  - `out_of_scope[]`: o que a branch declara nao fazer.
- Intent e contrato consumido pelos revisores (`spec-reviewer`, `wave-reviewer`).
- Branch sem intent preenchido bloqueia operacao do `spec-reviewer`.

### Active Track Gating
- `metadata.yaml#active_track` declara em qualquer instante UMA track corrente: trunk ou branch.
- Toda escrita no Brain resolve path via active_track. **Em v0.4.0, a resolucao opera em todas as fases**:
  - `type=trunk`: `{brain}/<phase>/<relative-path>` (ex.: `modeling/wave-2/lens-01.md`)
  - `type=branch`: `{brain}/<phase>/branches/{branch_slug}/<relative-path>` (ex.: `modeling/branches/mobile-app/wave-2/lens-01.md`)
  - Fases com pista paralela: `briefing/`, `modeling/`, `gates/`, `reviews/`, `sdd/`, `specs/`.
- **Pista paralela esparsa:** branches só contem o que tocaram. Leitura comparativa lê branch primeiro; ausencia → fallback para trunk.
- Mudanca de track **somente** via skill `/track` ou efeito documentado de `evolving-router` ao criar branch.
- Auto-migracao quando metadata legado nao tem `active_track`: agente assume `{ type: trunk }` e avisa.
- Auto-migracao de layout legado de gates: `briefing/branches/{slug}/gate-adrs/` (pre-0.4.0) → `gates/branches/{slug}/{architecture|stack}/` (0.4.0+). Executada pelo `evolving-router` ao detectar.

### Documentacao do plugin (regra operacional)
Toda alteracao no plugin que muda comportamento, componentes, estrutura ou fluxos DEVE ser refletida nos arquivos de documentacao do plugin:
- **CHANGELOG.md** — Historico com SemVer (obrigatorio em toda mudanca).
- **README.md** — Visao geral, componentes, estrutura, principios (atualizar quando afetados).
- **GUIDE.md** — Guia de uso, conceitos, fluxos, dicas (atualizar quando afetados).
- **CLAUDE.md** — Instrucoes operacionais, estrutura de pastas, convencoes, MCPs (atualizar quando afetados).
- **_core/** — ARCHITECTURAL_PLAYBOOK + arquivos fundamentais (atualizar quando a verdade arquitetural muda).

Mudanca sem atualizacao destes arquivos e incompleta.

**Propagacao `_core/` ↔ `PLUGIN_BRIEFING.md` (regra operacional):** toda alteracao em qualquer arquivo de `_core/` (incluindo `ARCHITECTURAL_PLAYBOOK.md`, `DECISION_AXES_BY_LENS.md`, `MODELING_PORTAL/README.md` e arquivos em `MODELING_PORTAL/core/*` — v1.13.0+, `MODELING_AND_STACK_PIPELINE.md`, `SDD_PIPELINE.md`, `STRATEGIC_ARCHITECTURAL_CHOICES.md`, `APP_GLOBAL_INSTRUCTIONS_TEMPLATE.md`, `ACTIVE_TRACK_RESOLUTION.md`, `ANCHOR_RESOLUTION_PROTOCOL.md`) que mude conceito, fluxo, principio ou contrato canonico **deve ser iterada tambem em `_core/PLUGIN_BRIEFING.md`** na mesma versao. O `PLUGIN_BRIEFING.md` e o briefing-mestre do plugin: serve de contexto de sistema para todos os agentes e deve refletir a verdade canonica de `_core/`. Alterar `_core/` sem atualizar `PLUGIN_BRIEFING.md` produz dissonancia entre discurso (briefing) e codigo (agentes/skills/schemas) e e tratado como mudanca incompleta. **Observacao v1.13.0:** `_core/MODELING_FRAMEWORK.md` foi DEPRECATED (sunset em v2.0.0) — alteracoes em modelagem de lente agora vivem no MODELING_PORTAL + DAG, nao no Framework legado.

**Propagacao bidirecional `_core/` ↔ `CLAUDE.md` (v1.5.3+, M1+M3):** este `CLAUDE.md` e **espelho operacional** do `_core/` para consumo do agente de implementacao do plugin durante operacao rotineira — nao fonte canonica autonoma. A fonte canonica para conteudo conceitual (principios invioloaveis, arquitetura, convencoes, fases, gates) e `_core/` (Playbook + briefing-mestre). Regras operacionais:

1. **Direcao dominante (`_core/` → `CLAUDE.md`):** mudanca em `_core/` exige sincronizacao em `CLAUDE.md` na mesma versao. Sem isso, agente opera sobre verdade desatualizada.
2. **Direcao subordinada (`CLAUDE.md` → `_core/`):** mudanca feita primeiro em `CLAUDE.md` (caso tipico: edicao rapida adicionando convencao ou principio) **deve ser elevada a `_core/`** antes do release. `self-improve` e `plugin-coherence-check --full` detectam e exigem promocao.
3. **Resolucao de conflito:** se conteudo divergiu, fonte canonica e `_core/`. Operador justifica explicitamente em changelog se sincronizacao exige inverter.
4. **Validacao:** `plugin-coherence-check --full` audita divergencias entre `CLAUDE.md` e `_core/` em "Convencoes", "Principios Invioloaveis", "Estrutura de pastas", "MCPs", "Fases" — drift substantivo gera finding `core_claude_md_drift` severidade `medium`.

Detalhamento operacional canonico em `_core/ARCHITECTURAL_PLAYBOOK/secoes/secao-11-auto-melhoria.md` §11.3.

---

## MCPs e Fallbacks

| MCP | Prioridade | Proposito | Fallback |
|-----|-----------|-----------|----------|
| Context7 | Alta | Docs oficiais de frameworks/SDKs/bibliotecas | web_fetch + web_search |
| Playwright MCP | Media | Testes QA, validacao funcional, visual, e2e | Testes manuais escritos pela IA |
| AWS Knowledge | Condicional (stack AWS) | Docs AWS, Well-Architected | Context7 |
| AWS IaC | Condicional (stack AWS) | CloudFormation, CDK, CFN Lint | Context7 |
| AWS IAM | Condicional (stack AWS) | Policies, Roles, Simulation | Context7 |
| AWS Pricing | Condicional (stack AWS) | Calculos de custo | web_fetch + web_search |
| shadcn MCP | Condicional (stack shadcn/ui) | Componentes shadcn | Context7 |

**Estrategia geral:** Antes de escrever codigo com biblioteca externa, consultar Context7 com escopo restrito a funcionalidade especifica.

**Operacoes Git sem MCP.** Branches, commits, push, PR e merge sao executados via `git` e `gh` CLIs. **v1.9.0+ — single-repo:** o agente `git-ops` resolve o remoto unico lendo `{brain}/metadata.yaml#repositories.project` (cobre `{repo-root}/` inteiro: brain + app + core/). Quando `null`, operacoes que exigem remoto bloqueiam com mensagem de configuracao via `/repo-config --project <url>`. **Committer canonico v1.9.0+:** antes de cada commit, `git-ops` sincroniza `git config user.name` e `user.email` do `.git/` local com `metadata.yaml#git_author` (substitui heranca de `git config global`).

**Ativacao condicional:** MCPs condicionais so ativam quando a stack do projeto (Stack Gate ADRs) inclui a tecnologia. Stack AWS → ativa MCPs AWS. Stack shadcn/ui → ativa shadcn MCP.

**Eficiencia de tokens (Context7):** Uma query por biblioteca por task. Escopo restrito a API/metodo necessario. Nao consultar docs inteiras. Priorizar framework principal > bibliotecas de estado > utilitarios.

**MCPs em Modeling:** AWS Pricing usado pela Lente 19 (Cost) para calculos reais de infraestrutura quando stack inclui AWS. Quando nao inclui, usar web_search para estimativas.

**Orquestracao completa:** Ver `_core/ARCHITECTURAL_PLAYBOOK.md` secao 9 para mapeamento detalhado por fase e por agente.

---

## Referencia cruzada _core/ <-> Plugin

| Arquivo em _core/ | Quem consome | Para que |
|--------------------|-------------|---------|
| PLUGIN_BRIEFING.md (indice) + PLUGIN_BRIEFING/parts/ (5 partes) | Todos os agentes (contexto do sistema), self-improve, plugin-coherence-check | **Fragmentado por P19 em v1.2.3** — conjunto coeso `cs-plugin-briefing`: 5 partes (01-fundacao, 02-fases, 03-qualidade-e-tracks, 04-grafo-e-formato, 05-operacao-e-meta). **v1.91.0+:** a narrativa de releases e **apendice EXTERNALIZADO** em `_core/PLUGIN_BRIEFING/release-narrative/` (faixas `growth: append_only`) e **nao** e parte do conjunto — `total_parts` continua 5, e `/brain-query cohesive` nao a retorna. Auto-melhoria e coherence-check leem via `/brain-query cohesive PLUGIN_BRIEFING`. Leitura parcial dispara finding `partial_substrate_read` |
| MODELING_PORTAL/README.md + MODELING_PORTAL/core/lens-NN-{slug}/{taxonomy,axis-cross}.md (**64 arquivos** — **32 lentes** x 2 artefatos, v1.23.0+) | **32 agentes de lente** (consulta canonica — taxonomy para termos+filosofia+heuristicas+anti-padroes; axis-cross para arquetipos+regras invalidas+heuristicas calibracao), self-improve, plugin-coherence-check, decision-axes-gate (cross-reference) | **Fonte canonica v1.13.0+ da modelagem por lente.** Cada lente tem 2 artefatos: `taxonomy.md` (~46-50kB) + `axis-cross.md` (~24-25kB). Sincronizado bidirecionalmente com `DECISION_AXES_BY_LENS.md`. **Padrao A canonico (v1.13.0+):** todas as 32 lentes seguem `## Eixos de decisao (cross-reference)` + `## Eixos novos v1.13.0+` como duas tabelas explicitas no `axis-cross.md`. **Lente 32 Static Code Quality (v1.23.0+)** nasce ja em Padrao A canonico. |
| PROTOCOLO_SINCRONIA_BIDIRECIONAL_PORTAL_DAG.md | decision-axes-gate, **32 agentes de lente** (v1.23.0+), self-improve, plugin-coherence-check | **(v1.13.0+)** Formaliza sincronia bidirecional entre `axis-cross.md` das lentes do Portal e o DAG canonico. Workflow: Portal → DAG (default) + DAG → Portal (hotfix com sufixo `[PORTAL_SYNC_PENDING]` ate sincronizar). |
| EMPIRICAL_PROTOCOL.md | `/empirical`, `/canonize`, `empirical-bootstrap` agente | **(v1.13.0+, renomeado em v1.15.0; anteriormente EMPIRICO_PROTOCOL.md; aliases pt removidos em v1.18.0)** Estende `CORE_FOLDER_PROTOCOL.md` com camada de facilitacao cognitiva. 13 arquetipos canonicos A-M (Raspagem, Browser/Playwright, API/MCP, Processamento, UX, AI/LLM, Infra/Cloud, Pagamentos, Mensageria, Auth, Realtime, Geracao de conteudo, Freeform). Renomeacao on-canonization. Estado pre-canonical com aviso > 14 dias opcional (silenciavel via `silence_canonization_alert` ou extensivel via `canonization_alert_extended_until` no header). 6 campos opcionais novos no schema core-artifact: `archetype`, `silence_canonization_alert`, `silence_canonization_reason`, `canonization_alert_extended_until`, `canonization_extension_reason`, `previous_artifact_ids[]` |
| MODELING_FRAMEWORK.md (indice) + MODELING_FRAMEWORK/ (preambulo + 31 lentes pre-existentes + posfacios) | **DEPRECATED em v1.13.0 — preservado para referencia historica** | **Anteriormente fragmentado por P19 em v1.2.2** — conjunto coeso `cs-modeling-framework`. Substituido pelo MODELING_PORTAL acima. Detalhes em `_core/MODELING_FRAMEWORK/DEPRECATED.md`. Sunset planejado para v2.0.0. Lente 32 (v1.23.0+) NAO existe neste substrato deprecated — nasceu direto no Portal. |
| DECISION_AXES_BY_LENS.md | decision-axes-gate, agentes de lente (referencia), MODELING_PORTAL (sincronia bidirecional) | Catalogo de eixos por lente — fonte do DAG. Sincronizado com `MODELING_PORTAL/core/lens-NN-{slug}/axis-cross.md` em v1.13.0+. |
| MODELING_AND_STACK_PIPELINE.md | Agentes de gate, phase-2-orchestrator, gap-radar, decision-axes-gate, wave-reviewer | Sequenciamento, autorregulacao, fase 2, DAG por onda, review pos-onda |
| SDD_PIPELINE.md | 4 agentes de SDD + spec-reviewer | Logica de specs, fatias, tasks, contratos; spec-reviewer le este arquivo para entender estrutura de delivery-cut e slice-spec |
| STRATEGIC_ARCHITECTURAL_CHOICES.md (indice) + STRATEGIC_ARCHITECTURAL_CHOICES/ (15 fragmentos) | architecture-gate.md, self-improve | **Fragmentado por P19 em v1.2.2** — conjunto coeso `cs-strategic-architectural-choices`: 14 camadas + sintese horizontal. **v1.48.0+: architecture-gate le o conjunto coeso em RUNTIME** via `/brain-query cohesive STRATEGIC_ARCHITECTURAL_CHOICES` (antes embutia NA INTEGRA — o embed de 80KB foi removido, dedup do substrato + conformidade P17 do proprio agente); auto-melhoria le pela mesma rota |
| APP_GLOBAL_INSTRUCTIONS_TEMPLATE.md | claude-md-generator.md | Template de instrucoes globais NA INTEGRA |
| ARCHITECTURAL_PLAYBOOK.md (indice) + ARCHITECTURAL_PLAYBOOK/ (15 fragmentos) | self-improve.md, plugin-coherence-check, todos os agentes (mapa) | **Fragmentado por P19 em v1.2.2** — conjunto coeso `cs-architectural-playbook`: 15 secoes (§0–§14). Auto-melhoria le via `/brain-query cohesive ARCHITECTURAL_PLAYBOOK`; agentes consumidores em runtime referenciam secoes individuais |
| COHESIVE_FRAGMENTATION_PROTOCOL.md (v1.2.0+) | Todos os agentes/skills write-enabled e revisores | Protocolo canonico de P19 — gramatica de fragmentacao coesa: indice + parts + frontmatter contratual + banner + edges `derived_from`/`sibling_of` + `cohesive_sets` em graph snapshot + finding `partial_substrate_read` |
| RECONNAISSANCE_PROTOCOL.md (v1.128.0+) | Toda capacidade generativa sobre substrato grande (`/solution-design`, `/component-orchestration`, as de estrategia); `/readiness`; revisores | O universo declarado ANTES do trabalho. `_recon.md` com `universe_size`, alvos e checklist livre por alvo; `expands_into` para a linha que gera linhas; execucao de um alvo por rodada em turnos separados. O plugin exigia denominador de quem mede e nao de quem produz |
| DISTILLATION_PROTOCOL.md (v1.132.0+) | as ondas (`/wave-distill`), `/readiness`, `/completeness-audit`, `/harness`, e quem ja usa R0 | Estende o R0: o denominador nao pode vir do mesmo julgamento que produz a cobertura. D1 metodo de enumeracao declarado (`deterministic`/`model_proposed` com contra-cheque por outro eixo); D2 leitura integral sem inferencia por rotulo; D3 classificacao fechada ORTOGONAL a checklist aberta (`already_covered` separa 'nao fizemos' de 'ja estava feito'); D4 ordem por DEPENDENCIA com 5 principios de precedencia e racional escrito; D5 auditoria por amostragem + **adjudicacao por calibracao** (auditoria que perde a maioria e invalidada, e a cura e reescrever o contrato do trabalhador); D6 verificacao adversarial com contexto fresco. Mais o teste do gate e os criterios de aceite mecanicos |
| DESIGN_SUITE_PROTOCOL.md (v1.150.0+) | `/design`, `/branding`, `/uiux`, `/content`, os agentes das tres suites, `/status`, `/readiness` | Uma capacidade de design pertence a suite cujo **OBJETO** ela governa — nao a fase em que roda, nem ao arquivo que escreve. Ate a v1.146.0 havia UM guarda-chuva misturando tres objetos: o quadro parado, a superficie que responde, e o texto. Duas perguntas resolvem a fronteira: *o usuario pode interagir com isto?* e *o valor primario esta no texto?* Traz os tres rosters como **denominadores declarados**, o DAG com seis dependencias duras, o vocabulario de travamento, e a tabela que resolve duplicacao — *quem precisa do que outra suite decide, consome; nunca redecide* |
| TRANSVERSAL_DECISION_PROTOCOL.md (v1.140.0+) | as 32 lentes, `sdd-slice` §4.3, `spec-reviewer` §5.12, `brain-map` | Havia dois canais e so um funcionava: o ADR carrega id em todo hop; o eixo de DAG parava na lente, porque a spec ancora uma SECAO e a secao nao carrega o `axis_id` (medido: zero ocorrencias em toda a camada SDD). `transversal_decisions[]` da identidade, superficie de incidencia e forma verificavel a decisao que vale para um TIPO; familia `decision_refs` + EdgeType `decision_ref`, no precedente literal do `harness_ref` da v1.115.0; `user_surface` e a superficie que faltava. Default vazio — *declarar tudo como transversal e a mesma coisa que nao declarar nada*. **(v1.144.0+)** O canal so cobra o que foi DECLARADO, e por isso ganhou o **irmao estrutural**: `frontend_required: true` + zero ancoras de superficie = `surface_lens_unanchored` (`high`), com antecedente num booleano que toda spec declara. Medido: 16 de 19 fatias que construiram tela nao abriram lente de superficie, e 80% das telas de producao vieram delas. *Todo canal declarativo precisa de um irmao estrutural* |
| LENS_RELATION_MATRIX.md (v1.132.0+) | `wave-distiller`, os 32 agentes de lente, `decision-axes-gate`, `wave-reviewer` | A segunda projecao read-only do plugin, derivada dos blocos `lens_relations:` dos 32 schemas por `/derive-dag matrix`. Declara aresta + nota + proveniencia + o recorte intra-onda. Nasceu medindo **43 das 75 arestas (57%) divergentes** entre as duas prosas independentes; reciprocidade e tautologia, logo o check bloqueia |
| LENS_TERRITORY_PROTOCOL.md + LENS_TERRITORY_MAP.md (v1.152.0+) | as 32 lentes, `sdd-substrate`, `sdd-slice`, `spec-reviewer`, `brain-map`, `/status`, `/readiness` | Uma lente viaja quando tem ESTRADA. Medido em 26 fatias e 165 pares lidos do grafo: sete lentes com UMA fatia cada (3%), a onda 7 inteira entre elas, sem padrao de quem lembrou. O canal `core/` nao substitui a lente — ele a CONTORNA. A cura inverte o gatilho: de *'toca superficie transversal canonizada?'* para *'toca um ARTEFATO que alguma lente governa?'*. A classe e universal (bloco `governs:` nos 32 schemas, falha dura na ausencia, projetado em `LENS_TERRITORY_MAP.md`); o glob e do projeto (`sdd/substrate.md#territory_map`, human-gated). 15 classes, 28 governantes, 4 estrategicas com exclusao declarada |
| ONTOLOGY_PROTOCOL.md (v1.127.0+) | product-vision-writer, briefing-ingest, as 32 lentes (Lente 1 como lar de modelagem), sdd-slice, impl-reviewer, spec-reviewer, wave-reviewer, transversais | A taxonomia e do PLUGIN; a ontologia e do PROJETO. `core/ontology/` registra termo + **`is_not[]`** + palavra nua proibida + contrato de chaves. Multi-escritor: os produtores escrevem no ato de nomear. Da referente upstream ao `ubiquitous_language_drift`, que so tinha a Lente 1 |
| SECTION_EXTENSION_INVARIANT.md (v1.126.0+) | Toda capacidade que move, absorve, fragmenta ou promove secao; P17/P19; `evolving-router`; `auto-fix`; brain-map; revisores | O plugin definia o endereco e nao definia a secao. O bloco vai ate o proximo heading de nivel <= N e CONTEM as subsecoes; `fragment_axis` + `cohesive_unit`; `carried_from`; ancora validada na ESCRITA |
| CODE_AS_SUBSTRATE_PROTOCOL.md (v1.125.0+) | `/implement`, `/review`, `/qa`, agentes de impl, qa-executor, sdd-planner, evolving-bugfix, `/devops` | O codigo tambem e substrato. Gate de baseline antes da primeira mutacao (com `skipped` no DoD); teste que ratifica output x verifica a regra; corrigido x afrouxado; forja de construtor como diagnostico; typecheck que exclui testes; constante duplicada entre pacotes; `behavioral_claims[]`; `liveness_beyond_process`; medir antes de teorizar |
| INSTRUMENT_CONTRACT.md (v1.124.0+) | `/task`, `/implement`, `/qa`, `/review`, impl-executor, impl-reviewer, qa-executor, sdd-planner, `/readiness` | Um instrumento e uma medicao com janela, universo, superficie e capacidade de errar. `reproducible`/`range_from`, `instrument_as_run`, tres estados de saida, `scope_declared` x `scope_measured`, contra-teste do discriminador, `executions[]` sob qualquer `attestation_kind`, e o CI como instrumento. Um verde que nao pode virar vermelho e um literal |
| REOPENING_VOCABULARY_PROTOCOL.md (v1.123.0+) | Os reviews, `/qa`, `/implement`, `/readiness`, os dois gates, evolving-*, brain-map, as lentes | O plugin sabe FECHAR e nao sabia REABRIR. `--reemit` com evidencia por achado; `closure_kind`; decidido x materializado; o estado `extinct` (nao soma aos resolvidos); `reason_for_revision` como enum + modo de gate `premise_ceased`; `supersedes` emitido por secao e `modeling_lens_revision` como arquivo irmao |
| ABSENCE_CLAIM_PROTOCOL.md (v1.122.0+) | Os seis catalogos transversais, as lentes, os revisores, `/readiness` | Toda afirmacao de ausencia carrega o comando, a data e o universo — para que a proxima leitura RE-EXECUTE em vez de acreditar. Ela nao e veredito: e proposicao sobre o mundo, e envelhece sozinha. O `refresh` re-executa as anteriores antes de acrescentar novas |
| DERIVED_COUNTER_INVARIANT.md (v1.122.0+) | Todo artefato com contagem declarada; brain-map; coherence-check | Todo contador e derivado ou e drift. Marca `derived:from=` + `synthesis_count_drift`. Estende ao registro a decisao que a v1.34.0 tomou para `sdd_progress` |
| PRODUCER_BEFORE_CONSUMER_INVARIANT.md (v1.121.0+) | Todo schema com campo estruturado; todo detector/gate/revisor que le um; self-improve; `/plugin-coherence-check` (Categoria AG) | Campo com leitor e sem escritor e um zero permanente, e um zero de detector e indistinguivel de um zero de saude. Papeis cruzados (declarado/lido/escrito/backfilled); universo ELEGIVEL declarado; irmao de ausencia em toda dimensao condicionada — sem ele a postura mais fraca e a unica que atravessa em silencio |
| SELF_VERIFICATION_INVARIANT.md (v1.120.0+) | O motor (`hooks/*.py`), self-improve, `/plugin-coherence-check`, `/migrate-project`, `/brain-map` | O par REFLEXIVO do `VERIFICATION_CONTRACT`: ele governa o que os agentes medem sobre o PROJETO; este, o que o plugin afirma sobre SI MESMO. Indice derivavel nao se mantem a mao; gate que bloqueia por ausencia nasce com a varredura que a elimina; projecao enxuta declara o que omite; gerador re-parseia o proprio produto; lastro com N escritores tem leitor de integridade. Corolario: toda promessa de automacao precisa de detector de descumprimento |
| EMPTY_EXTRACTION_INVARIANT.md (v1.98.0+) | Todo detector cuja extracao pode sair vazia; revisores; `/readiness` | Toda extracao cujo resultado vazio e semanticamente valido DEVE declarar o TOTAL independentemente — sem ele, "nada encontrado" e indistinguivel de "a varredura nao rodou", e o leitor preenche com a leitura mais otimista |
| APPLICABILITY_VOCABULARY.md (v1.100.0+) | Os 6 catalogos transversais applicability-gated | Definicao UNICA dos tres estados de aplicabilidade. Extraido porque a v1.94.0 implementou o vocabulario por COPIA em quatro arquivos: um vocabulario replicado em N arquivos e N vocabularios que hoje coincidem |
| NEGATIVE_SCOPE_PROTOCOL.md (v1.102.0+) | `/foresight`, `/completeness-audit`, `/deepen`, os dois tribunais | O escopo NEGATIVO — o que o produto decidiu NAO ser. Uma recusa nao produz texto: ela produz a AUSENCIA de texto, que e o sinal que toda capacidade de expansao le como lacuna a preencher |
| SCHEMA_FIXTURE_INVARIANT.md (v1.109.0+) | self-improve, `/plugin-coherence-check` (Categoria AF), todo autor de detector | O fixture deriva do SCHEMA, nao do codigo. Todo campo `\| null` com leitor nomeado tem fixture com o valor nulo; quando o schema admite mais de uma FORMA, o fixture cobre todas. Um fixture escrito a partir do codigo testa o codigo contra si mesmo |
| DETECTOR_COMPARISON_INVARIANT.md (v1.109.0+) | Todo autor de detector; self-improve; `/plugin-coherence-check` | Um detector compara duas coisas ESTRUTURADAS. Prosa contra numero, string contra caminho, atraso contra densidade — as tres produzem o mesmo resultado. O plugin provou os DOIS lados em versoes vizinhas: `root_agents_md_stale` foi de 74% de falso a zero ao comparar diretorio em vez de string, e `theme_count_mismatch` nasceu com 87% ao fazer o contrario |
| ACTIVE_TRACK_RESOLUTION.md | Todos os agentes que leem/escrevem no Brain (write-enabled, read-only, canonical mutator, canonical setter) | Protocolo canonico — comportamento por tipo de agente, auto-migracao, rules de escrita por fase |
| AGENT_INVOCATION_BOUNDARY.md (v1.88.0+) | Toda skill que aciona agente, todo agente com fluxo declarado, self-improve, plugin-coherence-check | Fronteira de invocacao — subagente nao suspende para humano, nao invoca subagente, nao resolve slash command. Portao humano vive na SKILL; contrato de DUAS invocacoes (agente devolve preview sem gravar -> orquestrador apresenta -> re-invoca com aprovacao). Toda promessa de automacao precisa de detector de descumprimento. |
| ANCHOR_RESOLUTION_PROTOCOL.md | spec-reviewer, wave-reviewer, gap-radar, impl-executor, impl-reviewer, brain-map, sdd-slice + schemas slice/delivery/edge | Protocolo canonico — formato path-ancora, fallback esparso branch->trunk, status valid/stale/broken, EdgeType derivado, normalizacao para hash, casos de borda |
| BRAIN_ROOT_RESOLUTION.md (v0.15.0+) | Todos os agentes e skills que leem/escrevem no Brain | Protocolo canonico — caminho rapido `{slug}-brain/` + ancestor walk via `metadata.yaml#project_slug` (ate 6 niveis). Tolerancia sistemica a custom Brain layouts. Ordem: brain root -> active track -> anchors. |
| SESSION_HEARTBEAT_PROTOCOL.md (v1.3.0+) | Todos os agentes write-enabled + extensao recomendada do hook PostToolUse | Protocolo canonico de deteccao de sessao concorrente — arquivo `{brain}/_graph/.session-heartbeat.yaml` (gitignored). Staleness <5min = sessao concorrente ativa (warning critico); >=5min = timeout (toma lock). Detectivo, nao bloqueante. |
| BUMP_PROTOCOL.md (v1.31.0+) | self-improve, plugin-coherence-check (Categoria R `--version-marker-audit`), render-hero.mjs, project-dimmy.mjs | Catalogo UNICO e exaustivo de bump-targets A-E (fontes de versao / superficies visuais incl. hero / docs narrativas incl. GUIDE / cadeia de migracao / reprojecao). §10 do Playbook e `AGENTS.md` §Versionamento so apontam — sem duplicar. |
| CORE_FOLDER_PROTOCOL.md (v1.8.0+) | Todos os agentes de briefing/transversal que escrevem em `core/`, `/canonize`, `empirical-bootstrap`, briefing-ingest, wave/spec-reviewer | Protocolo base do lifecycle da pasta `core/` (verdade empirica): header canonico, hook automatico, drift detection, pastas canonicas de nome fixo + flag `non_binding_upstream`. Estendido por `EMPIRICAL_PROTOCOL.md`. |
| SUBSTRATE_FILENAME_PROTOCOL.md (v1.29.0+) | project-init, brain-map, claude-md-generator, project-structure-curator, `brain_reverse_link_hook.py` (skip-list), migrate-project, metadata-schema (`substrate_filename_mode`), plugin-coherence-check (Categoria V) | Principio do Output Unico — AGENTS.md real + CLAUDE.md symlink; substrato universal multi-provider byte-a-byte identico (Claude Code / OpenCode / Codex / Antigravity). |
| TIMESTAMP_PROTOCOL.md (v1.7.0+) | Todos os agentes write-enabled + `hooks/get_timestamp.py`, plugin-coherence-check (Categoria N) | Protocolo de timestamp auditavel — captura via helper, nunca inferido; aborta escrita sem timestamp confiavel. |
| BRANCH_FOLDER_NAMING.md (v1.7.0+) | `/track`, evolving-router, evolving-feature, evolving-bugfix, brain-map, spec-reviewer, wave-reviewer, migrate-project + metadata-schema (`tracks.branches[{slug}].index`) | Nomeacao canonica `branches/{NNN}-{slug}/` (indice cronologico) vs `branch_slug` canonico sem prefixo em manifestos/anchors/grafo. |
| DAG_DERIVATION_CONTRACT.md | dag-derive, `hooks/derive_dag.py`, decision-axes-gate, plugin-coherence-check (Categoria O), self-improve | Contrato de derivacao mecanica `DECISION_AXES_BY_LENS.md == generate(Portal)` (no reverse writes) — eixos/opcoes/notas do Portal viram bullets do DAG. |
| ABSTRACTION_FORESIGHT_PROTOCOL.md (v1.11.0+) | abstraction-foresight (agente + skill), decision-axes-gate (le `abstraction-decisions.md`), lentes 01/12/14/15 (passo 4.5) | Gate ondular de decisao de produto sobre abstracao estrategica antes do DAG da onda. |
| ABSTRACTION/ (indice + core/ + platforms) (v1.12.0+) | briefing-ingest, briefing-foresight, lentes 01/12/14/15 (consulta a taxonomia), abstraction-foresight | Portal canonico de abstracao em produto — taxonomia + catalogo de eixos, agnostico e refinado por plataforma. |
| DESIGN_PORTAL/ (indice + core/ + archetypes) (v1.41.0+; **7 familias** e `ART_DIRECTION_CANON` desde v1.147.0+) | brand-designer, **brand-art-director**, art-director, wireframe-extractor, brand-asset-producer, product-defense-writer | Portal canonico de Brand & Front-end Design — arquetipos de marca/logo/imagery/interface/motion + paradigmas de pagina. |
| CODE_QUALITY_PRINCIPLES_CATALOG.md (v1.22.0+) | claude-md-generator (passo 4.5 — principios condicionais via DAG), plugin-coherence-check (`code_quality_principle_drift`), lens-32-static-code-quality | Catalogo canonico de principios de qualidade de codigo resolvidos condicionalmente por stack/superficie. |
| PRODUCT_TAXONOMY_GLOSSARY.md (v1.7.0+) | briefing-ingest, briefing-foresight, briefing-radar, briefing-resolver | Glossario taxonomico canonico — vocabulario macro para narrativa do briefing antes das modelagens. |
| STRATEGIC_MAPPING_PROTOCOL.md (v1.17.0+) | strategic-mapper, strategic-definer, `/strategic-map`, `/strategic-def`, plugin-coherence-check (Categoria Q) | Protocolo de Strategic Mapping em `_strategic/{slug}/` sibling de `core/` — camada paralela transversal agnostica ao projeto (NUNCA canonizada/mapeada no grafo). |
| NAMESPACING_EXCEPTION_PROTOCOL.md (v1.31.0+) | `project-dimmy.mjs`, self-improve, plugin-coherence-check, migrate-project | Fronteira underscore semantico vs underscore de namespacing — formaliza a excecao do dimmy-dev a convencao "clean bundle-member names" do global-plugins. |

---

## Rotas de Navegacao no Brain

### Rota 1: Task -> Spec -> Schemas -> Modelagens (impl-executor)
Task -> spec_ref -> slice-spec -> anchor_refs[] (domain, behavior, data, contract, adr, component) -> artefatos do Brain

### Rota 2: Task frontend -> Design System -> Tokens -> Componentes (impl-frontend + impl-executor)
Task frontend -> sub-design-system ativo -> tokens compartilhados + especificos -> hierarquia primitivos -> compostos -> templates -> paginas

### Rota 3: Reviewer -> Spec + Contratos + ADRs (impl-reviewer)
Implementacao -> task -> spec -> cenarios BDD + invariantes + SLOs -> contratos -> ADRs -> validacao

### Rota 4: Propagacao reversa Code -> Brain (bidirecional)
Divergencia detectada -> proposta de atualizacao -> human-gate -> atualizacao Brain -> brain-map -> gap-radar cascata

### Rota 5: Agente de lente -> DAG da onda + Briefing + Ondas anteriores + Gates (modelagem)
Lente -> `_dag.md` da onda (axes_decided) -> briefing -> ondas anteriores -> gates -> schema de saida -> gravacao no Brain (resolvendo path via active_track)

### Rota 6: Decision Axes Gate -> Eixos -> Briefing + Ondas anteriores + Gates -> _dag.md
DAG -> `_core/DECISION_AXES_BY_LENS.md` (filtro por onda) -> briefing -> ondas anteriores -> gates fechados -> human-gate por lente -> `_dag.md` na track ativa

### Rota 7: Wave Reviewer -> Modelagem da onda + Briefing track + Briefing consolidado + Trunk
Wave Review -> onda corrente da track -> briefing track + consolidado -> ondas anteriores track + ondas correspondentes trunk -> gates -> DAG -> relatorio com severidade

### Rota 8: Active Track Resolution (precondicao de toda escrita no Brain)
Agente que escreve -> ler metadata.yaml#active_track -> resolver path (trunk ou branch) -> auto-migrar se ausente -> escrever

### Rota 9: Spec Reviewer -> Spec + Briefing + Modelagens ancoradas + Branch-manifest.intent + Trunk (NOVO em v0.4.0)
Spec Review -> spec corrente (delivery-cut/slice-spec) -> briefing track + consolidado -> lentes ancoradas em anchor_refs -> ADRs aplicaveis -> trunk canonico (se branch) -> branch-manifest.md#intent (se branch) -> relatorio com severidade

### Rota 10: Gate em branch -> Modo extend ou reopen -> ADR + _mode.md + canonical_divergences (NOVO em v0.4.0)
Gate (architecture/stack/dag) em modo branch -> avaliar mode (extend novo slot vs reopen invalida) -> human-gate (uma etapa para extend, duas para reopen) -> gravar adr-NNN-extend|revision-*.md em gates/branches/{slug}/{gate}/ + _mode.md -> atualizar branch-manifest.md#canonical_divergences[]

### Rota 11: Graph-first universal — entrada pelo grafo materializado antes de varredura (NOVO em v1.2.0)
Qualquer agente (Brain ou App) -> ler `{brain}/_graph/edges.yaml` + `{brain}/_graph/index.yaml` (cachear `run_id`) -> queries primarias por tipo de agente:
- **Consumidores de fonte:** `reverse_index[{anchor-path}]` lista lentes/specs/tasks que ancoram a fonte. Substitui varredura `Glob '**/*.md'` + `Grep '<termo>'`.
- **Edges por tipo:** `edges_by_type[<EdgeType>]` lista edges por tipo (source, derived_from, sibling_of, depends_on, consumer, etc.). Substitui scan recursivo.
- **Brokenness:** `brokenness_index.broken[]` = ancoras quebradas. Bloqueia merge/aprovacao. Stale = warning.
- **Conjunto coeso (P19):** `cohesive[{nome-base}]` retorna fragmento-indice + parts (`derived_from` + `sibling_of`). Garante leitura total quando substrato dividido.
- **Nodes existentes:** `node_index` lista entidades catalogadas (lentes, ADRs, specs, tasks). Filtragem por tipo evita "esta lente ja existe?" via Glob.

Regra: snapshot defasado = pausar e rodar `/brain-map rebuild` (ou aceitar leitura informativa marcando `stale_run_id`). Cada artefato gravado declara `evidence.graph_snapshot.run_id` para auditoria. Varrer pastas para descobrir o que ler quando o grafo existe = anti-padrao.

**P16 reflexivo no plugin:** `_core/PLUGIN_BRIEFING.md` + `_core/ARCHITECTURAL_PLAYBOOK.md` + indice de agentes/skills/schemas funcionam como grafo conceitual do plugin. self-improve, plugin-coherence-check e qualquer agente que evolui o plugin entram por esses pontos antes de varrer `agents/`, `skills/`, `schemas/`.

---

## Verdade Arquitetural

A verdade arquitetural e estrategica completa deste plugin esta em `_core/ARCHITECTURAL_PLAYBOOK.md`. Toda construcao do plugin parte desse arquivo. Toda alteracao no plugin deve ser refletida nele.
