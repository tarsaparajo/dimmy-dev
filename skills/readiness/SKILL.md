---
description: "Avalia prontidao para qualquer transicao de fase: briefing->modeling, onda->onda, modeling->architecture-gate, modeling->stack-gate, modeling->phase2, sdd->impl. v1.47.0+: escopo 'launch' — gate consultivo de go-live que agrega DoD, seguranca P0, (v1.70.0+, graph-gated) conformidade P0, DevOps ladder, eval thresholds, QA smoke, reviews, bug-log e (v1.53.0+, condicional) custo/pricing. Combina radar de cobertura com avaliacao de readiness das dimensoes criticas."
argument-hint: "[<escopo> | distill <escopo> | run <escopo> [<dimension-id>] | verdict <escopo> | status] — escopos: 'briefing' (default), 'wave-N', 'gate-arch', 'gate-stack', 'phase2', 'sdd', 'launch', 'next'"
non_user_invocable: false
protocol_skill_role: public_invocable
allowed-tools: [Read, Glob, Grep, Bash]
---

# /readiness — Avaliacao de Prontidao para Transicao

## Contexto

O usuario quer saber se o estado atual esta completo o suficiente para uma transicao de fase. Pre-requisito a operacoes que abrem nova fase (model, dag, gate, phase2, spec, plan, implement).

## Contrato de Verificacao (obrigatorio — `_core/VERIFICATION_CONTRACT.md`, v1.111.0+)

**Toda varredura desta capacidade declara `universe_source` e `universe_size` ANTES de varrer**, e o total esperado vem de **fonte independente** da propria varredura. *Contar os itens de um diretorio e declarar cobertura sobre eles e contar o proprio conjunto* — o denominador tem de vir de outro lugar, ou a cobertura e sempre 100% e nunca informa nada.

- `found == 0` com `universe_size > 0` -> **`sweep_zero_without_crosscheck`** (`high`): nao e "nada a reportar", e "eu nao rodei".
- `found > universe_size` -> **tambem e falha**. O `EMPTY_EXTRACTION_INVARIANT` cobre o vazio; **o excesso parece cobertura**, e ninguem audita um numero que subiu.
- Varredura sobre **codigo-fonte** declara `proof_kind` e le a **AST**; quando so ha texto, o resultado sai como `candidate`, nunca como `finding`.

**Medicao que originou a exigencia:** **9 varredura(s)** desta capacidade, entre as **120 varreduras** do plugin, e **zero** declaravam total esperado. O `EMPTY_EXTRACTION_INVARIANT` era citado em 34 arquivos e em **nenhum** dos seis consumidores que mais varrem.

## Argumentos

- **Sem argumento ou `briefing`** (default historico): readiness para iniciar Onda 0 (briefing -> modeling).
- **`wave-N`** (ex.: `wave-2`, `wave-7`): readiness para iniciar a onda N (todas as predecessoras + DAG aplicaveis).
- **`gate-arch`**: readiness para Architecture Gate (Onda 1 completa, lentes 20+28+16, wave-review aprovado).
- **`gate-stack`**: readiness para Stack Gate (Onda 7 completa, lentes 23+25+19, wave-review aprovado).
- **`phase2`**: readiness para Fase 2 (Stack Gate fechado, todas as 15 lentes elegiveis disponiveis).
- **`sdd`**: readiness para iniciar pipeline SDD (Onda 8 completa, wave-review aprovado, substrato derivavel).
- **`launch`** (v1.47.0+): **gate consultivo de go-live** — a prontidao para colocar em producao o que ja foi implementado. Agrega DoD, seguranca (P0), conformidade (P0 regulatorio — v1.70.0+, graph-gated em `core/compliance/` canonizado), entrega (DevOps ladder), eval (EDD), QA smoke, reviews, bug-log e (v1.53.0+, condicional) custo/pricing via grafo + metadata + artefatos. Findings `critical` bloqueiam por default com override registrado. Ver secao dedicada.
- **`next`**: detectar automaticamente a proxima transicao pendente na track ativa via `metadata.yaml#tracks` e avaliar.

## Instrucoes

1. Resolver o contexto do projeto lendo `metadata.yaml`.
2. Ler `metadata.yaml#active_track`. Resolver leitura via track ativa (trunk: `{brain}/<phase>/...`; branch: `{brain}/<phase>/branches/{slug}/...` com fallback para trunk). Se ausente: nao auto-migrar (este skill e read-only) — instruir o usuario a rodar `/track` ou `/init`.
3. Resolver escopo do argumento. Se `next`: inspecionar `tracks[<active>].current_phase`, `current_wave`, `waves_completed[]`, `phase_2_completed`, `dag_completed[]` para inferir transicao pendente.
4. Acionar `briefing-radar` em modo readiness para o escopo correspondente.
5. Avaliar completude das dimensoes criticas conforme o escopo:

### Escopo `briefing` (Onda 0)
- Posicionamento (Lente 24): Visao geral, proposta de valor, publico-alvo, diferenciacao.
- Requisitos (Lente 2): NFRs, restricoes, premissas, escopo.
- Oportunidades (Lente 15): Contexto competitivo, direcoes de expansao.
- **Visao arquitetural (v1.43.0+, recomendacao soft):** se o projeto tem superficie de sistema ou componente agentico (agentes IA, orquestracao, arquitetura distribuida, multi-tenant) e `core/product-vision/` existe mas `core/architecture-vision/` nao foi materializado via `/architecture-vision`, emitir finding `architecture_vision_not_materialized` severidade `medium` (recomendacao, **nao bloqueante**) — sugerir rodar `/architecture-vision` (depois de `/product-vision`, antes da familia transversal) para que o briefing e a familia transversal partam de uma visao arquitetural macro ja desenhada. Projeto sem topologia relevante nao emite o finding.
- **Desenho de solucao de feature (v1.60.0+, recomendacao soft, per-feature):** se o briefing/visao nomeia uma **feature ou algoritmo de substancia tecnica nao-trivial** (pipeline algoritmico, engine, transformacao complexa) e `core/solution-design/{capability}/` para aquela feature nao foi materializado via `/solution-design`, emitir finding `solution_design_not_materialized` severidade `medium` (recomendacao, **nao bloqueante**, **opt-in per-feature** — NAO e postura da familia transversal, entao nao entra na cadeia `/harness -> ... -> /security`) — sugerir rodar `/solution-design {feature}` (depois de `/architecture-vision`, para a decupagem viver dentro do macro) para destrinchar viabilidade -> arquitetura -> algoritmo -> spec tecnica, e a modelagem nao deixar a brecha de uma feature sub-especificada. Projeto sem feature de substancia tecnica nao-trivial nao emite o finding.
- **Orquestracao de componentes (v1.62.0+, recomendacao soft, per-processo):** se o briefing/visao descreve um **processo de negocio multi-passo cross-componente** (varios componentes/bounded contexts que participam de um fluxo com ordem, dados entre eles, condicoes e estado — ex.: compra online, onboarding, refund) E `core/architecture-vision/` existe (com bounded contexts) mas `core/component-orchestration/{process}/` para aquele processo nao foi materializado via `/component-orchestration`, emitir finding `component_orchestration_not_materialized` severidade `medium` (recomendacao, **nao bloqueante**, **opt-in per-processo** — NAO e postura da familia transversal, entao nao entra na cadeia `/harness -> ... -> /security`) — sugerir rodar `/component-orchestration {processo}` (depois de `/architecture-vision`, contra o briefing ja com bounded contexts) para mapear componentes -> ordem -> dados -> guards/retry -> estado, e a modelagem (Lente 13) nao receber um processo com gaps entre componentes. Projeto sem processo de negocio cross-componente nao emite o finding.
- **Cognitive harness (v1.50.0+, recomendacao soft):** se o projeto tem componente agentico (agentes IA, LLM, RAG, evals, orquestracao cognitiva) e `core/harness/` nao foi materializado via `/harness`, emitir finding `harness_not_materialized` severidade `medium` (recomendacao, **nao bloqueante**) — sugerir rodar `/harness enrich` (primeiro da cadeia, antes de `/system-planes`) para desenhar as 9 Harness Dimensions + mecanismos transversais antes da modelagem. Projeto sem componente agentico nao emite o finding.
- **Planos de integracao (v1.50.0+, recomendacao soft):** se o projeto tem superficie de integracao/topologia nao-trivial (fronteiras funcionais: canais, workflows duraveis, identity/tenancy, persistencia, outbound, operacoes) e `core/system-planes/` nao foi materializado via `/system-planes`, emitir finding `system_planes_not_materialized` severidade `medium` (recomendacao, **nao bloqueante**) — sugerir rodar `/system-planes enrich` (apos `/harness`, antes de `/data-vision`) para desenhar os 14 Integration Planes + matriz Plane x Dimension antes da modelagem. Projeto sem superficie de integracao relevante nao emite o finding.
- **Postura de dados & analytics (v1.46.0+, recomendacao soft):** se o projeto tem superficie de dados nao-trivial (analytics de produto, experimentacao, multi-fonte de dados, warehouse/relatorios, IA com corpora de dados de produto) e `core/data-vision/` nao foi materializado via `/data-vision`, emitir finding `data_vision_not_materialized` severidade `medium` (recomendacao, **nao bloqueante**) — sugerir rodar `/data-vision enrich` (apos `/harness` + `/system-planes`, antes de `/devops`) para desenhar a arquitetura de dados/analytics antes da modelagem. Projeto sem superficie de dados relevante nao emite o finding.
- **Postura de entrega (v1.44.0+, recomendacao soft):** se o projeto tem superficie de deploy nao-trivial (qualquer produto destinado a operar em producao — app web, API, servico, agentes, jobs) e `core/devops/` nao foi materializado via `/devops`, emitir finding `devops_architecture_not_materialized` severidade `medium` (recomendacao, **nao bloqueante**) — sugerir rodar `/devops enrich` (apos `/harness` + `/system-planes` + `/data-vision`, antes de `/compliance`) para desenhar infra/CI-CD/ambientes/GitOps antes da modelagem. Projeto sem superficie de deploy relevante (biblioteca pura, script descartavel) nao emite o finding.
- **Postura regulatoria (v1.68.0+, recomendacao soft):** se o projeto tem superficie regulatoria nao-trivial (dado pessoal em multiplas jurisdicoes, setor regulado — saude/financeiro, IA com decisao automatizada, e-commerce/relacao de consumo, acessibilidade exigida por lei, receita tributavel) e `core/compliance/` nao foi materializado via `/compliance`, emitir finding `compliance_posture_not_materialized` severidade `medium` (recomendacao, **nao bloqueante**) — sugerir rodar `/compliance enrich` (apos `/harness` + `/system-planes` + `/data-vision` + `/devops`, antes de `/security`) para mapear regimes, deveres e evidencia antes da modelagem, e para que a passada de seguranca herde as jurisdicoes ja capturadas. Projeto sem superficie regulatoria relevante nao emite o finding.
- **Postura de seguranca (v1.27.0+, recomendacao soft):** se o projeto tem superficie de risco nao-trivial (app web, agentes IA, pagamentos, dados sensiveis, code-execution) e `core/security/` nao foi materializado via `/security`, emitir finding `security_posture_not_materialized` severidade `medium` (recomendacao, **nao bloqueante**) — sugerir rodar `/security enrich` (por ultimo na familia transversal, apos `/harness` + `/system-planes` + `/data-vision` + `/devops` + `/compliance`) antes de iniciar a modelagem. Projeto sem superficie de risco relevante nao emite o finding.

- **Direcao de design (v1.41.0+, recomendacao soft-info):** se o projeto tem superficie de front-end (app web, landing, site, cliente com UI) e o grupo de Design nao foi materializado (ausencia de `core/brand/` + `core/art-direction/`), emitir finding `design_direction_not_materialized` severidade `info` (recomendacao, **nao bloqueante**, mais suave que a de seguranca — estetica e opt-in) — sugerir a sequencia `/product-defense` -> `/brand` -> `/wireframes` -> `/art-direction` (ou `/design run`) para que a modelagem de UI (Lentes 5/6/7/31) e a implementacao de front-end tenham direcao de marca e de arte canonizada. Projeto puramente backend nao emite o finding.

  **(v1.150.0+) O reporte passa a ser por SUITE, contra o roster de cada uma.** `/design status` agrega as tres (`/branding`, `/uiux`, `/content`), e cada uma reporta *N elegiveis, M materializadas, K `not_applicable` com razao* — o contrato do `_core/DESIGN_SUITE_PROTOCOL.md`. O finding permanece **`info` e nao-bloqueante**, e a razao nao mudou: estetica e conteudo sao opt-in, e um projeto pode legitimamente nao os querer. **O que muda e a legibilidade**: em vez de *"o grupo de Design nao foi materializado"*, o operador ve **qual suite** falta e **quanto** falta dela. E `not_applicable` **exige razao**: uma suite pulada sem razao registrada e indistinguivel de uma esquecida.

- **Pre-gate de plataforma nao resolvido (v1.88.0+, finding `medium`):** se `core/devops/` existe com `enrichment_status: fully_enriched | canonized` e o header declara **`platform_archetype_declared: null`**, emitir finding `devops_pregate_unresolved` severidade `medium`. O pre-gate D1 declara-se **bloqueante** desde a v1.44.0, e ate a v1.87.0 a declaracao era **prosa sem mecanismo**: o portao estava escrito dentro do fluxo de um subagente, que nao suspende — o agente seguia e gravava, e nada distinguia o artefato materializado **sob decisao** do materializado **sem ela**. Ver `_core/AGENT_INVOCATION_BOUNDARY.md`.

- **Inventario de superficies de cliente (v1.87.0+, finding `low`):** se o grupo de Design ja materializou (`core/wireframes/` existe) e `metadata.yaml#applications` **nao esta declarado**, emitir finding `client_inventory_undeclared` severidade `low` (**nao bloqueante**). O `render_init.py` remove o bloco `applications:` inteiro quando o operador adia a captura no `/init`, e o `wireframe-method` deriva dele a particao por cliente: sem o bloco, os wireframes caem em cliente unico — comportamento correto e declarado (v1.87.0+), mas que num produto com clientes genuinamente assimetricos produz um substrato **silenciosamente incompleto**. O finding existe para que a queda seja visivel antes da modelagem de UI. Projeto de cliente unico de fato: o operador reconhece e segue.

- **Profundidade do briefing (v1.48.0+, recomendacao soft):** se o briefing tem complexidade relevante (>= 2 jornadas/dominios/pipelines declarados) e a profundidade nao foi auditada via `/deepen` (`depth_audit` ausente no frontmatter do briefing) OU ha decisao de produto P0 aberta (`depth_audit.open_p0 > 0`), emitir finding `briefing_depth_gaps_open` severidade `medium` (recomendacao, **nao bloqueante**) — sugerir rodar `/deepen` (apos a familia transversal, antes da modelagem) para auditar profundidade: jornadas nao narradas, regras vagas, e sobretudo decisoes de produto implicitamente abertas que a modelagem propagaria como suposicao. Diferente das recomendacoes acima (que keyam em "`core/X/` ausente"), esta keya em "briefing raso / decisao aberta" — mede PROFUNDIDADE, complementar a cobertura. Briefing trivial de superficie unica nao emite o finding.

### Escopo `wave-N` (qualquer onda)
- Briefing readiness (acima).
- Todas as ondas anteriores `0..N-1` em `tracks[<active>].waves_completed[]`.
- DAG da onda N existe e tem `status: completed` (`{brain}/modeling/wave-{N}/_dag.md` ou em branch).
- Wave-review da onda N-1 existente em `reviews/wave-{N-1}/_review.md` sem `critical` pendente.
- Para `N >= 2`: Architecture Gate fechado (`gates/architecture/adr-NNN-*.md` com `status: accepted`).
- Para `N == 8` ou `phase-2`: Stack Gate fechado.

### Escopo `gate-arch`
- Onda 1 completa em `tracks[<active>].waves_completed[]` (inclui 1).
- Lentes 20 (governance), 28 (privacy), 16 (risks) modeladas com `status: completed`.
- Wave-review da Onda 1 sem `critical` pendente.
- Snapshot do grafo fresh (`/brain-map check` retorna `stale: false`).

### Escopo `gate-stack`
- Onda 7 completa em `tracks[<active>].waves_completed[]` (inclui 7).
- Lentes 23 (platform), 25 (release), 19 (cost) modeladas com `status: completed`.
- Wave-review da Onda 7 sem `critical` pendente.
- Architecture Gate previamente fechado.

### Escopo `phase2`
- Stack Gate fechado (`gates/stack/adr-NNN-*.md` com `status: accepted`).
- 15 lentes elegiveis (3, 7, 8, 10, 11, 12, 13, 17, 21, 22, 23, 25, 26, 31, 32) modeladas em Fase 1.
- Snapshot do grafo fresh.

### Escopo `sdd`
- Onda 8 completa.
- Wave-review da Onda 8 aprovado.
- Phase 2 conforme readiness — quando `tracks[<active>].phase_2_completed: false` ou `inherited` invalido (ver `/spec` Phase 2 gate v1.4.2+): warning.
- 12 pre-requisitos do `sdd-substrate` atendidos (verificar via `/brain-query` — node existence das lentes 24, 2, 1, 4, 11, 22, 12, 31, 27, 8, 25, 17 + ADRs dos gates).
- Substrato pode estar ausente (sera consolidado por `/spec`); presente nao e obrigatorio para readiness.

### Escopo `launch` (v1.47.0+) — Gate de Go-Live

**Proposito.** Diferente dos outros escopos (que gateiam transicoes de fase *para dentro* da pipeline), `launch` e o **gate consultivo de go-live**: agrega, via grafo materializado + `metadata.yaml` + artefatos ja existentes, se o que foi implementado esta pronto para producao. Nao produz artefato novo de verdade — **le e cruza** o que as fases anteriores ja geraram. Read-only, como todos os escopos de `/readiness`. **Escopo de deliveries:** por default, todas as deliveries com pelo menos uma task; opcionalmente restrito por `launch <delivery-id>` inline.

Avaliar as **9 dimensoes de prontidao de producao** (a 3a e graph-gated, v1.70.0+; a 9a e condicional, v1.53.0+; cada uma emite finding nomeado quando falha):

1. **DoD agregado.** Todas as tasks das deliveries em escopo com `status: done` (query no grafo + `tracks[<active>].sdd_progress.deliveries_implemented`). Task pendente/em-progresso numa delivery declarada pronta = finding **`launch_dod_incomplete`** (`critical`).
2. **Seguranca — zero P0 aberto.** Cruzar `core/security/` canonizado (foresight-gaps P0 nao-fechados: medidas `[foresight, P0]` sem `silence_canonization_alert`/sem edge de fechamento na modelagem) + bug-log (`evolution/bug-log.md`) sem bug de seguranca `critical`/`high` aberto. Qualquer P0 de seguranca aberto = finding **`launch_security_p0_open`** (`critical`).
3. **Conformidade — zero P0 regulatorio aberto (v1.70.0+).** Dimensao **graph-gated**: so avalia quando `core/compliance/` esta canonizado (`pointed_from_briefing: true` no grafo) — a irma de restricao externa da dimensao anterior. Cruzar `core/compliance/` canonizado (foresight-gaps **P0** listados no `README.md` e no `_obligation-register.md` que nao foram fechados pela modelagem — Lente 20 (Governance) primaria, Lente 28 (Privacy) secundaria — e nao foram legitimamente silenciados via `silence_canonization_alert`) + o `_obligation-register.md` (obrigacao com `prioridade: P0` e `status: declarado|foresight` sem fechamento downstream). Qualquer P0 regulatorio aberto = finding **`launch_compliance_p0_open`** (`critical`, bloqueante como o irmao de seguranca). Alem disso, toda obrigacao **P0** do `_obligation-register.md` sem `Dono downstream` nomeado (campo OBRIGATORIO do registro) = finding **`launch_compliance_obligation_unowned`** (`critical`) — obrigacao P0 sem dono e obrigacao que ninguem cumpre. **Quando `core/compliance/` esta ausente** mas ha superficie regulatoria, NAO duplicar aqui: o finding soft `compliance_posture_not_materialized` do escopo `briefing` (acima) ja cobre esse caso — apenas apontar para ele. Sem `core/compliance/` canonizado e sem superficie regulatoria: `not_applicable`, sem finding.
4. **Entrega (DevOps).** Quando ha superficie de deploy: tasks `devops_required: true` com validation-ladder verde (registrado no review/task) + `rollback_note` presente; `core/devops/` materializado. Ladder incompleto ou rollback ausente = finding **`launch_devops_ladder_pending`** (`high`). **Deploy-gate (v1.59.0+):** quando a Lente 25 modelou um `deployment_gate_policy`, verificar que cada gate `blocking: hard` aplicavel esta materializado (`materialization.materialized: true` + `check_binding` wired no CD pelo `impl-devops`). Gate `hard` aplicavel sem materializacao = finding **`launch_deploy_gate_unmaterialized`** (`critical`). Este preview consultivo do readiness e o **gemeo pre-voo** do gate enforçado no CD — gate modelado mas nao materializado deixa a porta de producao aberta. **(v1.121.0+) O irmao de AUSENCIA:** quando **ha superficie de deploy** e `deployment_gate_policy` tem zero ocorrencias no substrato, emitir **`deployment_gate_policy_not_modelled`** (`medium`, consultivo). O gatilho da verificacao era *"quando a Lente 25 modelou"* — entao **quem nao modelou politica nenhuma passava verde**, e quem modelou e nao materializou levava `critical`. *A postura mais fraca possivel era a unica que atravessava em silencio.* Ver `_core/PRODUCER_BEFORE_CONSUMER_INVARIANT.md` §3.
5. **Eval (EDD).** Quando ha componente estocastico (`evaluation_required: true` em qualquer task): o **ultimo eval-report da track (`reviews/evals/{run-id}.md`, v1.58.0+)** com `verdict: passed` e `metrics` dentro dos thresholds declarados (regression_rate / p95 / adversarial). Threshold estourado ou eval-report ausente = finding **`launch_eval_threshold_breach`** (`critical` se estourado; `high` se ausente).
6. **QA smoke.** `/qa smoke` executado e verde (relatorio em `reviews/qa/`). Ausente = finding **`launch_smoke_missing`** (`high`).
7. **Reviews.** Wave-review + spec-review + **impl-review (v1.58.0+, `reviews/impl/{task-id}.md`)** das deliveries em escopo sem `critical` aberto (ou override ativo dentro do TTL). Critical aberto, OU impl-review cujo ultimo veredito e `requer_correcao`/`requer_atualizacao_spec`, = finding **`launch_reviews_open`** (`critical`). **(v1.121.0+) O irmao de AUSENCIA:** delivery com tasks `done` e **zero** relatorios em `reviews/impl/` (ou tasks `done` sem `impl_review_ref`) emite **`impl_review_absent`** (`medium`), distinto do finding de veredito ruim — sao **dois estados diferentes** que ate aqui colapsavam num so. A condicao antiga disparava em veredito ruim e **nunca em arquivo ausente**, o que criava um incentivo ativo: um agente diligente que note a lacuna pode gerar os N arquivos; eles ficam sintaticamente validos, o gate fica verde, e **a unica informacao que o artefato transmite — que houve revisao — e falsa**. O gate nao tem como distinguir N revisoes reais de N arquivos gerados porque nao olha para ausencia nem para autoria; olha so para veredito.
8. **Bug-log.** `evolution/bug-log.md` sem bug `critical`/`high` aberto (nao-resolvido). Presente = finding **`launch_bugs_open`** (`critical` para critical; `high` para high).
9. **Custo/Pricing (condicional, v1.53.0+).** Quando o produto **cobra por uso/creditos** OU a stack inclui **AWS**: verificar que o substrato de fase 2 leve da Lente 19 (`modeling/wave-7/lens-19-cost.phase-2.md`) existe e nao esta **stale** vs a stack congelada — comparar o `computed_at` das linhas da `unit_economics_table` com o timestamp dos ADRs do Stack Gate (se a stack mudou depois do calculo, o custo modelado pode nao valer mais). Ausente ou stale = finding **`launch_pricing_unverified`** (`medium`, **consultivo — nunca bloqueia**). Quando o produto nao cobra por uso e nao roda em AWS: `not_applicable`.

**Obrigacoes P0: DUAS pilhas, e so uma bloqueia (v1.126.0+).** Ao ler o `_obligation-register.md`, separar por `owner_class`: **`modeling`/`slice`** (o pipeline fecha) de **`operator`/`external`** (ato juridico, comercial ou contabil que nenhuma lente e nenhuma fatia pode executar). `launch_compliance_p0_open` bloqueia **apenas pela primeira pilha**; a segunda sai como **pre-condicao de negocio declarada**, que e o que ela e. Medido num registro que cumpria o proprio invariante com rigor — **0 de 104 obrigacoes sem dono** —, das **40 P0**: **21** fechaveis pelo pipeline e **19** com dono `humano`/`operador`/`contador` (assinar um DPA, designar representante legal, nomear DPO, definir regime tributario). *Um gate que bloqueia go-live por dever juridico ensina o operador a usar override por habito — e o habito desativa o gate para as 21 que o pipeline realmente deveria fechar.*

**`evidence_exists_off_canonical_path` (v1.125.0+, `medium`, nao bloqueante).** Nao havia vocabulario para *"a evidencia existe, no lugar errado"*, e a ausencia produz **remediacao errada**: o gate emite *"ausente"* e a instrucao implicita e **executar o que ja foi executado**. Medido duas vezes — *"eval-report ausente"* (`high`) sobre um projeto com 16 tasks estocasticas, ADRs de EDD, goldens, multi-judge e QA ratificando por injecao, com a evidencia **dentro dos relatorios de QA**; e *"`scope: smoke` = 0 de 27"* sobre um projeto onde suites de smoke **rodaram dentro de runs `scope: feature`**, com numeros registrados e **uma falha conhecida** que a leitura literal ignorava. O enum de `verdict` do `eval-report` **tem** os estados honestos (`inconclusive`, `not_runnable`) e o gate **nao tinha o inverso**: o operador ou inventa o artefato para calar o gate, ou re-executa trabalho ja feito — **nenhuma das duas e correta, e o gate nao oferecia a terceira**. A acao certa era **consolidar evidencia dispersa**, que custa uma fracao e nao gasta chave de LLM.

**Jobs nao-bloqueantes cujo resultado ninguem leu (v1.124.0+, consultivo).** Reportar *"N jobs `continue-on-error` cujo ultimo resultado conhecido e anterior a X"* e — mais forte — *"N que **nunca** tiveram resultado lido"*. `continue-on-error` **colapsa dois estados no mesmo relatorio de sucesso**: *"rodou e falhou, e aceitamos"* e *"rodou, falhou, e ninguem olhou nunca"*. Medido: um job de acessibilidade com a flag **desde a criacao**, executado pela primeira vez numa auditoria, devolveu duas violacoes de nivel AA com impacto `serious` — contra um documento de decisao que declarava *"AA sistemico verificado em CI como gate bloqueante"*. *O plugin tem doutrina forte contra o gate que nao detecta e nenhuma contra o gate que detecta e cujo resultado ninguem le.* Ver `_core/INSTRUMENT_CONTRACT.md` §8.

**Decidido e nao materializado (v1.123.0+, consultivo).** O plugin modela fases — a lente **decide**, a fatia **constroi** — e o vocabulario de fechamento era **um so**. Medido: um P0 de infraestrutura declarado *"fechado como decisao de modelagem"* (honesto no genero da lente) com **materializacao zero e nenhum gate acusando** — um leitor razoavel conclui que o assunto esta resolvido. O escopo `launch` passa a reportar `decided_not_materialized_count` do grafo, por tema: *"N medidas decididas, das quais M sem artefato que as construa"*. **Nunca bloqueia** — decidir e um desfecho legitimo; o que nao pode e ser **indistinguivel** de construir.

**`extinct` NAO soma aos resolvidos (v1.123.0+).** Uma mudanca de premissa esvazia pendencias sem que ninguem as responda, e o vocabulario disponivel era `[RESOLVIDO]` e nada mais — um espaco de **dois** estados. Medido: 6 pendencias + 1 deferral esvaziados por mudanca de premissa externa, com os itens de checklist **nunca executados**. Marcar como resolvido afirma que alguem decidiu; deixar aberto afirma que ha trabalho — **as duas sao falsas, e a primeira engana para cima**: um gate que contasse "resolvidos" contaria 7 a mais do que houve. A linha agregada passa a contar **tres** categorias, e os contadores `launch_*` tratam `extinct` como categoria propria. *A extincao por mudanca de premissa e um desfecho NORMAL de pendencia* — era o unico desfecho normal que o plugin nao sabia nomear.

**Vereditos: DUAS contagens, como ja se faz para achados (v1.123.0+).** Enquanto o verbo `--reemit` (v1.123.0) nao tiver rodado em todas as capacidades, reportar *"N bloqueios declarados, dos quais M nunca foram reconferidos desde que a fase-dona executou"*. Medido: um `verdict: BLOCKED` sobreviveu as seis tasks da fatia, ao QA e ao merge, e produziu **o unico `critical` que bloqueava o go-live do projeto inteiro**, dezesseis dias depois da remediacao. *Um gate que mede divida inexistente ensina o override por habito, e o habito desativa o gate para os casos em que ele estaria certo.* **Nomear a incerteza e melhor que reportar um numero que se sabe errado.**

**Regra de bloqueio.** Findings `critical` bloqueiam o go-live por default; o operador pode **override com justificativa registrada** (mesmo contrato dos demais escopos — este skill e read-only, entao o override e uma decisao consciente do operador, nao uma escrita). Dimensao **nao-aplicavel** (ex.: sem componente estocastico -> EDD n/a; sem superficie de deploy -> DevOps n/a; sem `core/compliance/` canonizado -> Conformidade n/a, v1.70.0+) e marcada `not_applicable` com justificativa, nao emite finding, nao penaliza score.

**Score de launch.** Media ponderada das dimensoes aplicaveis; qualquer `critical` sem override forca veredicto **nao-pronto** independente do score numerico. A dimensao 9 (Custo/Pricing) e `medium`/consultiva — nunca bloqueia por si so, apenas sinaliza.

6. Calcular score:
   - Score >= 0.85: **prontidao alta** — recomendar prosseguir.
   - Score 0.7-0.84: **prontidao adequada** — prosseguir com ressalvas listadas.
   - Score 0.5-0.69: **prontidao parcial** — recomendar complementar lacunas antes de avancar.
   - Score < 0.5: **nao pronto** — bloqueio de avanco recomendado.

7. Apresentar relatorio com:
   - Veredicto (pronto / pronto-com-ressalvas / nao-pronto).
   - Score numerico.
   - Lacunas listadas com severidade (`critical` / `high` / `medium`).
   - Comando sugerido proxima acao (`/model wave-N`, `/dag N`, `/gate-arch`, etc.).

8. Skill e read-only — nao modifica `metadata.yaml`. Apenas reporta. Decisao de prosseguir e do operador.

## Premissas expiradas (consultivo, v1.93.0+)

Um achado devolvido a uma fase upstream carrega `suggested_actions[].owner_phase`: a fase que deveria absorve-lo. **Ninguem lia esse campo de volta.**

Quando a fase-dona **executa** depois da devolucao — a onda foi remodelada, o gate reabriu, o briefing bumpou —, o achado passa a estar num de dois estados, e **nada os distingue**: ou foi absorvido em silencio (e continua marcado como aberto, inflando a divida), ou **atravessou** a execucao da propria fase que deveria resolve-lo (e a devolucao falhou, sem que nada avisasse).

Exibir, **consultivo e nunca bloqueante**: *"N achados devolvidos cuja fase-dona ja executou desde a devolucao"*, com o achado, a fase e a data de execucao. **A pergunta e ao operador, nao ao mecanismo** — so ele sabe qual dos dois estados e o caso.

Compoe com `finding_unabsorbed` (v1.81.0), que cobre o lado **estatico** (o achado continua aberto no relatorio); este cobre o lado **temporal** (a janela de absorcao ja passou). Um achado pode estar em ambos, e ai a leitura muda: nao e *"ainda nao absorveram"*, e *"ja tiveram a chance"*.

## Riscos residuais nao verificados (dimensao do escopo `launch`, v1.98.0+)

Toda decisao congelada declara **riscos residuais**: premissas sobre o mundo que a decisao pressupoe, com o que cai junto se elas forem falsas. Elas sao escritas no momento em que o ADR fecha — e **ninguem as le de volta**.

Medido: **quatro pre-condicoes load-bearing, dois meses, zero medicoes** ate alguem pedir. As quatro eram consulta a documentacao de fornecedor; **nenhuma exigia uma linha de codigo**. Uma delas governava diferenca de custo de quase **10x** no item mais caro da operacao.

**Listar, como dimensao propria, todo `residual_risks[]` com `verification_state: unverified`** — com a premissa, o que ela sustenta, e ha quanto tempo esta assim.

*Um risco que ninguem leu de volta e uma premissa disfarcada de ressalva, e o gate de go-live e o ultimo lugar onde ainda da para le-la.*

**`refuted` e mais grave que `unverified`**, e tem detector proprio (`residual_risk_refuted`, `high`): uma decisao congelada esta de pe sobre uma premissa **medida como falsa**, e o proprio ADR ja escreveu o que fazer.

**(v1.121.0+) A dimensao declara o UNIVERSO ELEGIVEL.** Ate a v1.120.0 ela procurava `verification_state: unverified` e, nao achando, reportava verde — em **qualquer** projeto, para sempre, porque **nenhuma capacidade escrevia o campo**. Medido, com universo de fonte independente: 2 ADRs de gate + 145 local-ADRs + 26 slice-specs = **173 artefatos de decisao congelada, 0 declaracoes**. *Um zero de detector e indistinguivel de um zero de saude.*

A dimensao passa a reportar **as duas contagens** — `N artefatos elegiveis, M declaram o bloco` — e a emitir **`detector_operates_on_empty_set`** (`medium`) quando `elegiveis > 0` e `populados == 0`. E o `EMPTY_EXTRACTION_INVARIANT` apontado para dentro: o proprio detector e uma extracao cujo vazio e semanticamente valido, e portanto precisa do segundo numero.

**Date-gate.** So sao COBRADOS os artefatos criados a partir da v1.121.0 (o `date` do frontmatter). Artefato anterior sem o bloco entra na contagem de elegiveis como **divida legada**, nomeada e nao bloqueante. E ha uma razao para nao remediar retroativamente: *risco residual escrito depois do desfecho tende a ser aquele que ja se sabe que nao se materializou* — o campo populado com itens por construcao inofensivos faz o gate reportar verde sobre um conjunto que **parece examinado e foi encenado**, que e pior que o vazio, porque o vazio ao menos se le como vazio.

## Achados abertos: DUAS contagens, nunca uma (v1.98.0+)

O inventario de achados abertos e **sistematicamente inflado**, e o vies e sempre na direcao que **trava a entrega**.

Medido: **6 de 32** achados marcados `aberto` ja haviam sido fechados por trabalho posterior — e **4 deles eram `high`**. Isso nao e acaso: *o trabalho posterior prioriza `high`, entao a classe com maior probabilidade de estar falsamente aberta e exatamente a que mais pesa em qualquer gate.* Num projeto de nove ondas, **19%**; num de vinte, mais.

**O ponto onde deixa de ser cosmetico:** o `/readiness launch` bloqueia go-live por achado `critical` aberto. Um gate de producao medindo divida que **ja nao existe** ensina o operador a fazer override **por habito** — e o override por habito desativa o gate inteiro, inclusive para os achados reais.

**Reportar sempre dois numeros:**

> *"N achados marcados abertos, dos quais M nunca foram reconferidos desde que a fase-dona executou."*

**Nomear a incerteza e melhor que reportar um numero que se sabe errado.** Enquanto o passo de fechamento (v1.98.0) nao tiver rodado em todas as capacidades, o segundo numero e a leitura honesta do primeiro.

## Plano EM ONDAS — a saida deixa de ser uma lista (v1.106.0+)

**O que mudou de pergunta.** Ate aqui o `/readiness` respondia *"o que falta existir?"* e devolvia uma lista. Uma lista nao diz **o que fazer primeiro**, e o operador que a recebe descobre a ordem por tentativa — tipicamente na ordem errada, porque **os itens mais visiveis raramente sao os que destravam os outros**.

O relatorio passa a sair como **plano em ondas**, e as ondas nao sao categorias: sao **camadas de dependencia**.

| Onda | O que fecha | Por que vem antes da seguinte |
|---|---|---|
| **0 — Integridade** | ancoras quebradas, contagens que nao batem, substrato ilegivel | **todo o resto e medido sobre o substrato**; medir sobre substrato quebrado produz numeros que parecem informativos e nao sao |
| **1 — Completude** | o que deveria existir e nao existe | so faz sentido depois que se pode confiar no que ja existe |
| **2 — Profundidade** | o que existe e esta raso | aprofundar o incompleto e aprofundar a coisa errada |
| **3 — Processos** | passos do fluxo que nunca rodaram | processos operam **sobre** conteudo; sem conteudo, nao ha o que processar |
| **4 — Algoritmos** | decisoes tecnicas nao decupadas | dependem do que as ondas 1-2 estabeleceram |
| **5 — Reconciliacao** | carimbos, versoes, indices defasados | e a **ultima** de proposito: reconciliar antes de estabilizar o conteudo e refazer o mesmo trabalho duas vezes |

**Ondas vazias colapsam.** Um plano com seis cabecalhos e itens em dois deles treina o leitor a rolar a pagina; um plano com dois cabecalhos e o plano.

**O paralelismo e declarado, nao inferido.** Dentro de uma onda, os itens que nao dependem entre si saem marcados como paralelizaveis — porque o operador que le uma lista sequencial assume sequencia, e a suposicao custa tempo real.

## A metade que faltava: RE-EXECUCAO (v1.106.0+)

O `/readiness` media **o que falta existir** e nunca **o que existe e envelheceu**. E envelhecer nao e uma coisa so — sao **tres formas distintas**, com curas distintas:

| Forma | O que aconteceu | Como se detecta |
|---|---|---|
| **por versao** | o artefato foi produzido sob uma versao anterior do plugin, e a capacidade mudou | `plugin_version` no carimbo vs a corrente |
| **por escopo** | o objeto cresceu; a rodada cobriu o que existia entao | objetos no substrato **sem** rodada que os alcance |
| **por insumo** | a fonte que a rodada leu mudou depois dela | `briefing_version_at_last_update` vs a corrente + as ancoras |

**As duas semanticas nao se misturam, e isso e a coisa toda.** Um substrato **reconciliavel** (`refresh` in-place) envelhecido pede **reconciliacao**. Uma **rodada datada** envelhecida **nao pode ser reconciliada** — ela e imutavel; a operacao correta e **rodar de novo**, e a rodada nova e outro artefato, ligado a anterior por `supersedes_run` (v1.103.0). Tratar as duas com o mesmo verbo produz, num caso, uma instrucao impossivel; no outro, a perda do historico.

## Os detectores (v1.106.0+)

**Dezesseis dos dezoito leem o que JA esta no disco** — nenhuma varredura nova, nenhum campo novo. Essa e a razao de eles caberem numa versao so.

| Detector | Severidade | O que ele pega |
|---|---|---|
| `completeness_audit_not_run` | `medium` | o substrato cresceu e nenhuma auditoria de completude jamais rodou sobre ele |
| `round_scope_uncovered` | `medium` | **objeto novo sem rodada** — a rodada cobriu o que existia **naquela data**, e o que nasceu depois nao esta em lugar nenhum |
| `absence_claim_contradicted` | `high` | uma afirmacao de ausencia **contraditada pelo corpus atual** (o corpo de `absence_checked_against`, v1.102.0) |
| `substrate_count_mismatch` | `medium` | qualquer contagem declarada que nao bate com o disco — **absorve** o caso de contagem em prosa |
| `stale_by_version` / `stale_by_scope` / `stale_by_input` | `medium` | as tres formas de envelhecer, nomeadas separadamente porque as curas diferem |
| `dated_run_needs_rerun` | `medium` | rodada datada envelhecida — **`rodar de novo`, nunca `reconciliar`** |
| `finding_debt_open` | `high` | dividas do canal de achados que o escopo consulta e nunca consultava (ver abaixo) |
| + 9 detectores de integridade | varia | ancoras quebradas por classe, fragmento invisivel, indice defasado, carimbo ausente |

**`absence_claim_contradicted` e `high` e os outros nao, e a razao e assimetrica:** uma afirmacao de ausencia falsa **vira gap canonico** e a modelagem trabalha para fechar o que ja estava fechado. As demais produzem trabalho a mais; esta produz **o artefato errado**.


---

## O registro de dimensões — o denominador declarado (v1.134.0+)

A seção "Fórmula por escopo" já nomeava o defeito: **fórmula declarada em 1 de 7 escopos**, e *"quem calcula escolhe o divisor, o que faz do número uma opinião com aparência de medida"*. Ela nomeava e não materializava — as dimensões viviam como **bullets em prosa**, e uma lista em prosa não é um denominador: é o que o avaliador lembra de avaliar.

> **O `/readiness` verificava o que a lista lembrava de listar.** E como ele é `read-only` e não deixa artefato, nem a *próxima* execução podia saber o que a anterior tinha coberto.

Este registro **é** o denominador. Ele vive aqui, no `SKILL.md`, e não num `core/` materializado, porque o universo de dimensões é do **plugin**, não do projeto — e um denominador que cada projeto pudesse reescrever não é denominador.

**Contrato de leitura.** Toda execução declara, por escopo: *"N dimensões elegíveis, M avaliadas, K `not_applicable` com justificativa"*. `not_applicable` **exige razão** (`_core/APPLICABILITY_VOCABULARY.md`) — *uma dimensão pulada sem razão registrada é indistinguível de uma dimensão esquecida*.

### Escopo `briefing`

| `dimension_id` | Peso | Fonte | Elegível quando |
|---|---|---|---|
| `positioning` | 3 | briefing + Lente 24 | sempre |
| `requirements` | 3 | briefing + Lente 2 | sempre |
| `opportunities` | 1 | briefing + Lente 15 | sempre |
| `architecture_vision` | 2 | `core/architecture-vision/` | há superfície de sistema ou componente agêntico |
| `solution_design` | 2 | `core/solution-design/{cap}/` | há feature de substância técnica não-trivial |
| `component_orchestration` | 2 | `core/component-orchestration/{proc}/` | há processo multi-passo cross-componente |
| `harness` | 2 | `core/harness/` | há componente agêntico |
| `system_planes` | 2 | `core/system-planes/` | há superfície de integração não-trivial |
| `data_vision` | 2 | `core/data-vision/` | há superfície de dados não-trivial |
| `devops` | 2 | `core/devops/` | há superfície de deploy |
| `compliance` | 2 | `core/compliance/` | há superfície regulatória |
| `security` | 3 | `core/security/` | há superfície de risco não-trivial |
| `design_direction` | 1 | `core/brand/` + `core/art-direction/` | há superfície de front-end |
| `ontology` | 1 | `core/ontology/` | há visão de produto ou briefing populado |
| `benchmark` | 1 | `core/benchmark/` | o substrato afirma coisas sobre o mercado |
| `briefing_depth` | 2 | `briefing#depth_audit` | ≥ 2 jornadas/domínios/pipelines |
| `client_inventory` | 1 | `metadata.yaml#applications` | `core/wireframes/` existe |
| `devops_pregate` | 2 | `core/devops/#platform_archetype_declared` | `core/devops/` `fully_enriched` ou `canonized` |

### Escopo `wave-N`

| `dimension_id` | Peso | Fonte | Elegível quando |
|---|---|---|---|
| `briefing_readiness` | 3 | o escopo `briefing` inteiro | sempre |
| `predecessor_waves` | 3 | `tracks[<active>].waves_completed[]` | sempre |
| `dag_completed` | 3 | `modeling/wave-{N}/_dag.md#status` | sempre |
| `prior_wave_review` | 2 | `reviews/wave-{N-1}/_review.md` | `N > 0` |
| `architecture_gate_closed` | 3 | `gates/architecture/adr-*#status` | `N >= 2` |
| `stack_gate_closed` | 3 | `gates/stack/adr-*#status` | `N == 8` ou `phase-2` |
| `wave_distillation` | 2 | `modeling/wave-{N}/_distillation/_inventory.md` | briefing com ≥ 1 alvo na esfera da onda |

### Escopo `gate-arch`

| `dimension_id` | Peso | Fonte | Elegível quando |
|---|---|---|---|
| `wave_1_complete` | 3 | `tracks[<active>].waves_completed[]` | sempre |
| `lenses_20_28_16` | 3 | `modeling/wave-1/lens-*.md#status` | sempre |
| `wave_1_review_clean` | 2 | `reviews/wave-1/_review.md` | sempre |
| `graph_fresh` | 2 | `/brain-map check` | sempre |
| `stack_strategy_dossier` | 1 | `core/stack-strategy/` | há slot de decisão de matéria com mais de um caminho |

### Escopo `gate-stack`

| `dimension_id` | Peso | Fonte | Elegível quando |
|---|---|---|---|
| `wave_7_complete` | 3 | `tracks[<active>].waves_completed[]` | sempre |
| `lenses_23_25_19` | 3 | `modeling/wave-7/lens-*.md#status` | sempre |
| `wave_7_review_clean` | 2 | `reviews/wave-7/_review.md` | sempre |
| `architecture_gate_closed` | 3 | `gates/architecture/adr-*#status` | sempre |
| `stack_strategy_dossier` | 2 | `core/stack-strategy/` | sempre (v1.130.0+) |

### Escopo `phase2`

| `dimension_id` | Peso | Fonte | Elegível quando |
|---|---|---|---|
| `stack_gate_closed` | 3 | `gates/stack/adr-*#status` | sempre |
| `eligible_lenses_phase1` | 3 | as 15 lentes elegíveis em Fase 1 | sempre |
| `graph_fresh` | 2 | `/brain-map check` | sempre |

### Escopo `sdd`

| `dimension_id` | Peso | Fonte | Elegível quando |
|---|---|---|---|
| `wave_8_complete` | 3 | `tracks[<active>].waves_completed[]` | sempre |
| `wave_8_review_clean` | 3 | `reviews/wave-8/_review.md` | sempre |
| `phase_2_status` | 2 | `tracks[<active>].phase_2_completed` | há lente elegível a Fase 2 |
| `substrate_prereqs_12` | 3 | `/brain-query` — node existence das 12 lentes + ADRs | sempre |
| `open_finding_debt` | 2 | `reviews/**` + `findings_returned[]` | sempre |
| `delivery_decomposition` | 2 | `sdd/_decomposition/_map.md` | a modelagem fechou (Onda 8 completa) |
| `surface_coverage` | 2 | `_graph/index.yaml#surface_coverage_index` | `universe_source != null` (v1.144.0+) |
| `lens_territory_coverage` | 2 | `_graph/index.yaml#lens_coverage_index` | `governs_source != null` **e** `slices_with_touches > 0` (v1.153.0+) |

> **`surface_coverage` (v1.144.0+) — a dimensao que pergunta pelo denominador de TELAS.** *"O inventario tem N paginas, M foram reivindicadas por alguma fatia, K nao tem dono."* Ela e **elegivel so quando ha denominador declarado** — `core/wireframes/` canonizado (rota 1) ou `lens-31#surfaces_catalog[]` (rota 2). Sem nenhum dos dois: **`not_applicable` com a razao `denominador de superficie nao declarado`** — nunca verde, e nunca `0 de 0`. E o irmao de ausencia que o `PRODUCER_BEFORE_CONSUMER_INVARIANT` exige de toda dimensao condicionada a existencia de artefato: sem ele, *a postura mais fraca possivel e a unica que atravessa em silencio, e o incentivo premia nao declarar*. Quando `universe_source` for `lens_31_surfaces`, `claimed` vem `null` — reportar o denominador e declarar o numerador nao-mensuravel por essa rota, em vez de assumir zero. Peso 2, consultiva: o gate por fatia e o `surface_lens_unanchored` (`high`, spec-reviewer §5.11.2).

> **`lens_territory_coverage` (v1.153.0+) — a dimensao que generaliza a anterior de UM eixo para os 32.** *"As fatias tocaram N classes de artefato; para cada lente que as governa, quantas fatias a abriram?"* Reporta **por lente**, com as de `anchored_by: 0` e `slices_touching > 0` **nomeadas** — sao exatamente as que o `lens_territory_gap` vai cobrar. **Elegivel so quando ha denominador:** `governs_source != null` (o mapa do plugin foi lido) **e** `slices_with_touches > 0` (alguma fatia declarou `touches[]`). Sem os dois: **`not_applicable` com a razao `territorio de fatia nao declarado`** — nunca verde, nunca `0 de 0`. **`slices_touching: 0` e `null` sao coisas diferentes e nao podem ser exibidos igual:** `0` significa *medi e nenhuma fatia toca a classe desta lente*; `null` significa *nao medi*, e colapsar os dois apaga a unica informacao que o zero carrega. Peso 2, consultiva — o gate por fatia e o `lens_territory_gap` (spec-reviewer §5.11.3).
>
> **A medicao que a originou:** 26 fatias, **165 pares (fatia, lente)** lidos das arestas tipadas — sete lentes com **uma fatia cada (3%)**, com a onda 7 inteira nesse patamar. E a nota de metodo que vale para toda medicao deste tipo: a primeira passada buscou `lens-NN` no **texto** das fatias e achou 18% de ausencia; refeita contra o grafo, **84%**. *Mencao em prosa nao e ancora no grafo.*

### Escopo `launch`

As 9 dimensões já declaradas na seção dedicada (`launch_dod_incomplete`, `launch_security_p0_open`, `launch_compliance_p0_open`, `launch_devops_ladder_pending`, `launch_eval_threshold_breach`, `launch_smoke_missing`, `launch_reviews_open`, `launch_bugs_open`, `launch_pricing_unverified`) — **este escopo já era o modelo**, e é por isso que a omissão nos outros seis era um caso de *doutrina que existia e não foi propagada*.

---

## Entrada pelo grafo (v1.134.0+)

O `/readiness` passa a entrar pelo **grafo materializado** antes de qualquer varredura (P16), e não por `Glob`/`Grep` sobre o filesystem:

| Consulta | O que resolve |
|---|---|
| `_graph/index.yaml#node_index` | quais artefatos **existem** — substitui `Glob` por diretório |
| `_graph/index.yaml#reverse_index` | quem **consome** cada fonte — a cobertura real, não a presença de arquivo |
| `_graph/index.yaml#brokenness_index` | âncoras `broken` / `stale` — dimensão de integridade sem varredura própria |
| `_graph/index.yaml#core_drift_index` | substrato `core/` defasado do briefing corrente |
| `_graph/index.yaml#cohesive_sets` | conjunto coeso completo (P19) — evita `partial_substrate_read` |

> **A diferença não é de desempenho, é de semântica.** `Glob` responde *"o arquivo existe?"*; o `reverse_index` responde *"alguém o consome?"*. Uma dimensão avaliada por presença de arquivo dá verde para um artefato que ninguém lê — e é exatamente esse verde que o `{topic}_canonical_not_consulted` existe para pegar, uma fase adiante.

**Snapshot defasado:** reportar `stale_run_id` e **declarar** que a leitura é informativa; nunca silenciar.

---

## Os três modos (v1.134.0+)

O relatório continua **read-only**. O que passa a ser materializado é o **plano de ataque**, que é outra coisa.

- **`<escopo>`** (default, comportamento histórico) — avalia e imprime. Passa a reportar as **três contagens** por escopo.
- **`distill <escopo>`** — materializa `core/readiness/_recon.md`: o registro de dimensões **instanciado para este projeto**, com `eligible`/`not_applicable` resolvidos e razão em cada exclusão. Declara `universe_source` (este `SKILL.md`) e `universe_size`. **Para** no human-gate.
- **`run <escopo> [<dimension-id>]`** — percorre o registro, uma dimensão por rodada, materializando a evidência em `core/readiness/readiness-{run-id}/`.
- **`verdict <escopo>`** — o veredito com revisão de **contexto fresco** (`_core/DISTILLATION_PROTOCOL.md` D6), reportando as três contagens e a fórmula aplicada.

**Por que `distill` materializa e o relatório não.** O relatório é uma **medição datada** e read-only por contrato. O plano de ataque é **inventário**, e inventário que não persiste obriga a próxima execução a reconstruí-lo — que é como o `/readiness` operava, e a razão de nenhuma execução saber o que a anterior cobriu.


## Formula por escopo — quem calcula escolhia o divisor (v1.106.0+)

Havia **quatro limiares de score** e **formula declarada em 1 de 7 escopos**. Um score sem formula nao e comparavel entre execucoes nem entre escopos — e, pior, **quem calcula escolhe o divisor**, o que faz do numero uma opiniao com aparencia de medida.

Cada escopo declara suas **dimensoes com peso**, e o escopo `launch` e o modelo (ele ja o fazia, no mesmo arquivo, o que torna a omissao nos outros seis um caso de **doutrina que existia e nao foi propagada**).

## Dividas abertas entram no escopo `sdd` (v1.106.0+)

**Medido: prontidao ALTA com 32 achados abertos, dos quais 11 `high`.** Duas causas somadas:

1. O escopo lia **so a ultima onda** — e a divida se acumula ao longo de todas;
2. **A consulta pronta nunca era feita.** `edges_by_type.finding_returned_to` + `finding_state` (projetado desde a v1.98.0) responde a pergunta inteira, e nenhum escopo a consultava.
  - **(v1.159.0) E o retorno da pergunta:** cruzar com `edges_by_type[finding_closed_by]` — um achado devolvido cujo fechamento JA foi declarado por um produtor nao e pendencia; um sem `finding_closed_by` e o backlog real. O tipo existia desde v1.98.0 sem ninguem que perguntasse.

O escopo `sdd` ganha a **dimensao de divida**, lendo **todas** as revisoes. E ela usa as **duas contagens** (v1.98.0): *"N abertos, dos quais M nunca reconferidos desde que a fase-dona executou"* — porque bloquear por divida que nao existe mais treina o operador a usar o override **por habito**, e um override por habito desativa o portao para os casos em que ele estaria certo.

## Notas

- `/readiness` nao executa transicao — apenas avalia. Bloqueios canonicos (`gate-arch`, `gate-stack`) permanecem nas skills `/model`, `/dag`, `/phase2`.
- Em modo branch: avaliacao usa pista da branch + fallback ao trunk para artefatos nao tocados.
- Pre-requisito tipico antes de `/dag`, `/gate-arch`, `/gate-stack`, `/phase2`, `/spec`.
- **(v1.127.0+) `ontology_absent_with_surface`** (`medium`, **nao bloqueante**): o projeto tem `core/product-vision/` materializado **ou** briefing populado, e `core/ontology/` **nao existe**. E o irmao de ausencia (`_core/PRODUCER_BEFORE_CONSUMER_INVARIANT.md` §3) do registro de vocabulario — sem ele, o `ubiquitous_language_drift` so tem referente na **Lente 1**, que vive na Onda 2, **depois do Architecture Gate**: todo o upstream nomeia coisas e o drift entre eles so aparece depois de ja ter atravessado meia duzia de substratos. Cura: rodar `/product-vision` (que materializa o registro no fecho) ou `/ontology refresh`. **Consultivo** — projeto pequeno, com vocabulario de uma dezena de termos sem homonimo, nao precisa do registro, e o finding nao o obriga.
- **(v1.129.0+) `benchmark_absent_with_surface`** (`low`, **nao bloqueante**): o substrato declara **superficie competitiva** — concorrente nomeado, categoria de mercado assumida, modelo de cobranca proposto, afirmacao de diferencial — e `core/benchmark/` **nao existe**. E o irmao de ausencia (`_core/PRODUCER_BEFORE_CONSUMER_INVARIANT.md` §3) da investigacao de mercado. O que ele mede nao e a falta do benchmark: e a **assimetria** entre afirmar coisas sobre o mercado e nunca ter olhado para ele. *A afirmacao de diferencial e a mais barata de escrever e a mais cara de estar errada.* Cura: `/benchmark recon`. **`low` por desenho** — produto interno, ferramenta sem categoria, ou projeto cujo operador ja conhece o mercado de cor nao precisa da rodada, e promover a `medium` produziria ruido que treina o operador a ignorar.
- **(v1.130.0+) `stack_strategy_absent_before_gate`** (`low`, **nao bloqueante**): as Ondas 0-7 estao modeladas, o Stack Gate esta ao alcance, e `core/stack-strategy/` **nao existe**. O irmao de ausencia do dossie de decisao. O que ele nomeia nao e a falta de um documento: e o gate prestes a **pesquisar enquanto decide** — quinze lentes de materia numa passada so, no ponto de nao retorno. Cura: `/stack-strategy recon`. **`low` por desenho** — o gate sempre funcionou assim e continua funcionando; o finding informa o custo, nao o proibe.
- **(v1.131.0+) `launch_map_absent_with_deferral`** (`low`, **nao bloqueante**): o briefing fala em **fases, etapas ou versoes** de lancamento — *"na primeira versao"*, *"numa fase seguinte"*, *"depois a gente adiciona"* — e `core/launch-strategy/` **nao existe**. O irmao de ausencia do mapa de lancamento. O que ele nomeia nao e a falta do documento: e que **o adiamento ja foi decidido na prosa e o seam que o sustenta nao foi decidido em lugar nenhum**. *Uma capacidade adiada sem o seam que a receba nao foi adiada: foi cortada* — e a frase que a cortou ja esta escrita no briefing. Cura: `/launch-strategy recon`. **`low`** — a decisao de recorte e legitima e frequentemente correta; o finding cobra o seam, nao o recorte.
- **(v1.140.0+) `transversal_decision_channel_unused`** (`low`, **nao bloqueante**): a modelagem fechou, ha lentes canonizadas, e **nenhuma** declarou `transversal_decisions[]`. Nao e defeito por si — a maioria das decisoes de lente **e** local, e o default do bloco e vazio por desenho. O que ele nomeia e a hipotese mais provavel quando o numero e zero em 32 lentes: *o passo 6-bis nao foi exercido*, e as decisoes que valem para um tipo continuam viajando por sorte de ancoragem. **`low`** porque projeto pequeno legitimamente nao produz nenhuma.
- **(v1.138.0+) `delivery_decomposition_absent`** (`medium`, **nao bloqueante**): o escopo e `sdd` (ou `next` resolveu para ele), a modelagem fechou, e `sdd/_decomposition/_map.md` **nao existe**. O irmao de ausencia do mapa de entrega. O que ele nomeia nao e a falta de um arquivo: e que **o conjunto de fatias vai emergir do prompt, uma por vez**, e que `sdd_progress` vai contar o proprio numerador — inclusive na condicao que sugere go-live. Cura: `/decompose distill`. **`medium`** porque a Rota B e legitima e declarada; o que o finding cobra e que a escolha seja **consciente**.
- **(v1.133.0+) `wave_distillation_absent`** (`medium`, **nao bloqueante**): o escopo e `wave-N` (ou `next` resolveu para uma onda), o briefing e grande, e `modeling/wave-N/_distillation/_inventory.md` **nao existe**. O irmao de ausencia do inventario de onda. O que ele nomeia nao e a falta de um arquivo: e que **a onda vai medir a propria cobertura contra um universo que ela mesma vai construir enquanto varre** — e o `coverage_gaps` do `/wave-review` vai cair na Rota B, reportando ausencia de denominador em vez de cobertura. Cura: `/wave-distill N`. **`medium` e nao `high`** porque a Rota B e legitima e declarada; o que o finding cobra e que a escolha seja **consciente**.
- **(v1.27.0+, estendido v1.44.0+/v1.46.0+/v1.50.0+/v1.68.0+) Recomendacoes soft da familia transversal:** `/readiness briefing` cobre a cadeia inteira `/harness` -> `/system-planes` -> `/data-vision` -> `/devops` -> `/compliance` -> `/security`, cada elo com finding proprio (`medium`, **nao bloqueante**), emitido apenas quando a superficie correspondente e relevante e o `core/{tema}/` esta ausente: `/harness` quando ha componente agentico — finding `harness_not_materialized`; `/system-planes` quando ha superficie de integracao/topologia — finding `system_planes_not_materialized`; `/data-vision` quando ha superficie de dados — finding `data_vision_not_materialized`; `/devops` quando ha superficie de deploy — finding `devops_architecture_not_materialized`; `/compliance` quando ha superficie regulatoria — finding `compliance_posture_not_materialized`; e `/security` quando ha superficie de risco — finding `security_posture_not_materialized`. (v1.50.0+ fechou os dois primeiros elos da cadeia, que antes passavam em silencio; v1.68.0+ acrescentou o elo regulatorio.)
