# Core Folder Protocol

> **Versao:** 1.3.0 — protocolo base canonico introduzido em v1.8.0 do plugin. Em v1.13.0 estendido pelo **`_core/EMPIRICAL_PROTOCOL.md`** (introduzido como `EMPIRICO_PROTOCOL.md`, renomeado em v1.15.0) com camada de facilitacao cognitiva via comandos `/empirical` + `/canonize` + 13 arquetipos canonicos. Aliases em portugues `/empirico` e `/canonizar` removidos definitivamente em v1.18.0. Este protocolo (`CORE_FOLDER_PROTOCOL.md`) continua governando lifecycle, schema do header, hook automatico, drift detection. O protocolo Empirical NAO substitui — adiciona vocabulario canonico do operador para reduzir carga cognitiva.

## Proposito

A pasta `core/` materializa **verdade empirica complementar** ao Brain — mockups de codigo, relatorios tecnicos, decision logs, JSONs de saida validados — produzidos pelo operador em conversa livre com o chat **antes** de virarem narrativa canonica no briefing.

O briefing carrega a **narrativa canonica**; o `core/` carrega o **lastro operacional validado**. Quando uma capability tem detalhamento implementacional alem do narrativo (snippets executaveis, schemas validados, fluxos de codigo), ela vive em `core/{tema}/` e e **apontada pelo briefing** para que as lentes da modelagem (Ondas 0-8) consultem como fonte da verdade empirica.

## Posicao no monorepo

```
{repo-root}/                              # raiz do projeto (acima do Brain e App)
├── AGENTS.md                             # mapa raiz (gerado por /init, real)
├── CLAUDE.md -> AGENTS.md                # symlink
├── {slug}-brain/                         # Brain — verdade documental canonica
├── {slug}-app/                           # codigo executavel
└── core/                                 # verdade empirica complementar (v1.8.0+)
    ├── {tema-1}/                         # subpasta por tema (criada livremente pelo operador)
    │   ├── README.md                     # gerado opcionalmente — qual lentes consultam
    │   ├── _decisions-log.md             # se aplicavel
    │   ├── {topico-a}/                   # sub-sub-pasta livre
    │   │   └── *.md
    │   ├── shared/                       # se aplicavel
    │   └── *.json                        # data samples se aplicavel
    └── {tema-2}/
```

**Estrutura livre por tema.** O operador define a hierarquia que fizer sentido para cada tema. Convencoes recomendadas (sem ser regra):
- `_decisions-log.md` para log canonico de decisoes acumuladas (D1, D2, ...)
- `_engine-adjustment-proposal.md` para proposta de absorcao no briefing
- `shared/` para artefatos compartilhados entre sub-topicos
- `0{1-N}-{nome}/` para sub-topicos numerados com ordem cronologica

> **Pastas canonicas de nome fixo (v1.21.0+; o registro de extensoes vive no corpo desta secao).** Um conjunto de temas tem pasta de nome FIXO + estrutura definida por schema + agente materializador proprio (NAO sao "tema livre"): `core/harness/` (Cognitive Harness — skill `/harness`, schema `harness-agent-schema`), `core/system-planes/` (Integration Planes — skill `/system-planes`, schema `system-plane-schema`) e `core/security/` (Security Posture — skill `/security`, schema `security-artifact-schema`, v1.27.0+). Materializadas via skills dedicadas, consumidas por lentes especificas apos `/canonize`. O hook reconhece seus headers especializados (`canonical_topic` sem `type: core_artifact`) e NAO injeta header duplicado (v1.28.0+); o `canonical_topic` da pasta `harness/`/`system-planes/` e remapeado para `harness_design`/`system_planes`. **Estendido em v1.41.0+** com o grupo transversal de Design (Brand & Front-end): `core/product-defense/` (schema `product-defense-artifact-schema`), `core/brand/` (schema `brand-artifact-schema`), `core/wireframes/` (schema `wireframe-artifact-schema`) e `core/art-direction/` (schema `art-direction-artifact-schema`) — materializados por `/product-defense`, `/brand`, `/wireframes`, `/art-direction`; os assets de imagem (`core/*/assets/`) carregam sidecars `.md` de proveniencia (schema `brand-asset-sidecar-schema`) e binarios versionados no git. **Estendido em v1.43.0+** com `core/architecture-vision/` (schema `architecture-vision-artifact-schema`, `canonical_topic` remapeado de `architecture-vision` -> `architecture_vision`) — materializado por `/architecture-vision` (agente `architecture-vision-writer`), a camada arquitetural narrativa **nao-vinculante upstream** (`non_binding_upstream: true`) que cobre `core/product-vision/` cruzando as 9 Harness Dimensions com os 14 Integration Planes por bounded context; consumida como insumo por `/harness` e `/system-planes` (que cortam fino por cima) e pelas Lentes 22/13/21/1 apos `/canonize`; o anexo `_stack-signals.md` alimenta o Stack Gate como sinal nao-vinculante. **Estendido em v1.44.0+** com `core/devops/` (schema `devops-artifact-schema`, `canonical_topic` remapeado de `devops` -> `devops_architecture`) — materializado por `/devops` (agente `briefing-devops`), a postura de entrega transversal (infra, CI/CD, ambientes, GitOps, tooling, governanca) com pre-gate D1-D5 de plataforma; consumida como insumo por `/security` e pelas Lentes 23/25/17/19/13/22/32 apos `/canonize`; o anexo `_platform-signals.md` alimenta o Stack Gate como sinal nao-vinculante (coluna `signal_class`: `operator_selected` = sugestao primaria, `mentioned` = entrada ponderada). **Estendido em v1.46.0+** com `core/data-vision/` (schema `data-vision-artifact-schema`, `canonical_topic` remapeado de `data-vision` -> `data_vision`) — materializado por `/data-vision` (agente `briefing-data-vision`), a postura transversal de dados & analytics na altitude do briefing (11 Data Domains applicability-gated) com pre-gate V1-V3 **nao-bloqueante**; forma FLAT (`README.md` + globais `_posture-decisions.md` / `_boundary-map.md` / `_data-flow-map.md` + 1 doc por dominio aplicavel `{domain}.md`); complementa (nunca duplica) lens-03-data (substrato fisico) e lens-26-analytics (disciplina analitica), consumida por ambas apos `/canonize`; **com production-protocol proprio desde v1.68.0** (`skills/data-vision-production-protocol/`, conjunto coeso P19 de 5 partes — contratos/qualidade/instrumentacao/retencao/ativacao; a fronteira permanece: Lente 3 owna o substrato fisico e Lente 26 o tracking plan concreto + metodo estatistico, o protocolo cobre o repertorio de producao no impl-time; o impl-side usa `data_vision_fidelity_gap`); o `_boundary-map.md` e o mapa de donos que impede sobreposicao com harness Memory, planes ⑥/⑬, devops D11 e security D1/D11. **Estendido em v1.68.0+** com `core/compliance/` (schema `compliance-artifact-schema`; pasta == `canonical_topic` **sem remap** — como `security/` e `council/`) — materializado por `/compliance` (agente `briefing-compliance`), a postura **regulatoria** transversal na altitude do briefing (12 Compliance Domains applicability-gated) com pre-gate C1-C3 **nao-bloqueante** (jurisdicoes/mercados-alvo, postura de regime, ambicao de evidencia); forma FLAT (`README.md` + globais `_posture-decisions.md` / `_regime-map.md` / `_obligation-register.md` + 1 doc por dominio aplicavel `{domain}.md`). Carrega a **reversao formal da doutrina de folding de compliance** da v1.45.0: `/compliance` descreve **A OBRIGACAO** (o QUE cada regime exige, com **dono downstream obrigatorio** e evidencia exigida), enquanto o Domain 11 do `/security` — re-escopado na mesma release — carrega **A MECANICA DE PROTECAO** (o COMO) e a Lente 20 (Governance) permanece o **lar de MODELAGEM** da conformidade, agora consumindo `core/compliance/` como fonte **primaria** e `core/security/` como **secundaria**; a **autoria** do texto legal exigido e da familia F4 do `content-writing-protocol` (human-gate obrigatorio). Roda **apos `/devops` e antes de `/security`** (cadeia `/harness -> /system-planes -> /data-vision -> /devops -> /compliance -> /security`), e o `/security` minera dela as jurisdicoes e regimes no pre-gate S1. O `_obligation-register.md` e o contrato anti-duplicacao: obrigacao sem dono downstream e lacuna, nao registro. **Estendido em v1.52.0+** com `core/design-system/` (schema `design-system-artifact-schema`, `canonical_topic` remapeado de `design-system` -> `design_system`) — mas com natureza DISTINTA das demais: e um artefato **DERIVADO** (`binding_status: derived_consolidation`, `pointed_from_briefing: false` PERMANENTE, **nunca canonizavel**), materializado por `/design consolidate` (agente `art-director` em modo consolidacao) como a consolidacao portavel das fontes de design ja canonizadas (brand + art-direction + wireframes) — para servir de referencia fora do desenvolvimento deste app. NAO e fonte que a modelagem consulte (sem finding de consumo); a divisao brand -> art-direction -> lens-07 permanece a verdade de trabalho, e isto e projecao regeneravel (`no reverse writes`). **Estendido em v1.55.0+** com `core/product-tribunal/` (schema `product-tribunal-artifact-schema`, `canonical_topic` remapeado de `product-tribunal` -> `product_tribunal`) — tambem com natureza DISTINTA das demais em dois eixos: (1) e uma capacidade **critica** (nao produz postura; critica um substrato upstream JA materializado — default `core/product-vision/`, parametrizavel para o briefing ou outro `core/`), materializada por `/product-tribunal` (agente `product-tribunal`, o conselho canonico fixo de 7 autoridades senioras de produto & negocio — a autarquia — cada uma ancorada na sua propria skill de disciplina `{authority}-authority`); (2) materializa **rodadas datadas e IMUTAVEIS** em `core/product-tribunal/product-tribunal-{run-id}/` (cada invocacao cria uma rodada nova, run-id fs-safe via `hooks/get_timestamp.py`; **nunca refresh in-place** — divergencia intencional das oito capacidades transversais irmas, para permitir comparacao no tempo). Cada rodada tem `_roster.md` (a convocacao; **e o indice da rodada** — NAO ha `AGENTS.md` nas pastas do Tribunal) + `authority-NN-*.md` (uma critica adversarial por autoridade, com achados ancorados no alvo, cada um com severidade + horizonte + trade-off) + `_verdict.md` (o veredito de prontidao `advance`/`iterate`). `non_binding_upstream: true` e `pointed_from_briefing: false` (**para na materializacao** — o operador canoniza seletivamente depois, ou nao). O `README.md` do topic carrega header especializado e lista as rodadas. **Estendido em v1.56.0+** com mais dois topics fixos de rodadas datadas imutaveis, que herdam do Product Tribunal a divergencia (rodadas datadas + para-na-materializacao) e reusam o motor compartilhado `skills/tribunal-protocol/SKILL.md`: (1) `core/architecture-tribunal/` (schema `architecture-tribunal-artifact-schema`, `canonical_topic` remapeado de `architecture-tribunal` -> `architecture_tribunal`) — o **par tecnico** do Product Tribunal, materializado por `/architecture-tribunal` (agente `architecture-tribunal`, autarquia tecnica de 5 autoridades), que critica adversarialmente o design agentico e de sistema **implicado** por `core/architecture-vision/` (fallback `core/harness/`+`core/system-planes/`; fallback `core/product-vision/`); (2) `core/completeness-audit/` (schema `completeness-audit-artifact-schema`, `canonical_topic` remapeado de `completeness-audit` -> `completeness_audit`) — auditor **single-agent** (nao-tribunal) de completude, materializado por `/completeness-audit` (agente `completeness-audit`), que detecta o **essencial-mas-ausente** num substrato (default `core/product-vision/`; parametrizavel para o briefing), **elicita os requisitos latentes** e adapta o registro por alvo, materializando um relatorio em rodadas datadas + P19, tambem parando na materializacao. **Estendido em v1.60.0+** com `core/solution-design/` (schema `solution-design-artifact-schema`, `canonical_topic` remapeado de `solution-design` -> `solution_design`) — o decupador tecnico **construtivo** de UMA feature/algoritmo (viabilidade -> arquitetura da solucao -> algoritmo -> spec tecnica), materializado por `/solution-design` (agente `solution-design-writer`), uma altitude ABAIXO de architecture-vision (macro system; esta e per-feature). Namespace per-feature `core/solution-design/{capability}/solution-design-{run-id}/` (rodadas datadas imutaveis); `non_binding_upstream: true` + `pointed_from_briefing: false` (para na materializacao). Cego a stack (tecnicas no corpo; bibliotecas/produtos no anexo `_stack-signals.md` que alimenta o Stack Gate como sinal). Consumido apos `/canonize` pelas Lentes 4/10/13 (primarias) + 1/21/8/2 (secundarias gated). **Estendido em v1.62.0+** com `core/component-orchestration/` (schema `component-orchestration-artifact-schema`, `canonical_topic` remapeado de `component-orchestration` -> `component_orchestration`) — o mapeador da **saga de negocio cross-componente** de UM processo ponta-a-ponta (compra, onboarding, refund): decompoe o produto em componentes (1:1 aos bounded contexts), desenha a ordem de execucao/DAG, os contratos de dados por edge, guards condicionais, retry/erro por passo, pontos HITL e a maquina de estado do processo (saga + compensacoes). Materializado por `/component-orchestration` (agente `component-orchestration-writer`), **product-wide, per-processo** `core/component-orchestration/{process}/component-orchestration-{run-id}/` (rodadas datadas imutaveis); `non_binding_upstream: true` + `pointed_from_briefing: false` (para na materializacao). Cego a stack (broker/engine no anexo `_stack-signals.md`). Consumido apos `/canonize` pela Lente 13 (primaria, whole-substrate) + Lentes 11/4/1/22 (secundarias). **Council elevado a topic dedicado datado em v1.62.0+:** `core/council/` deixa de ser folder livre — pasta `{assunto-slug}-{run-id}/` com indice `_council.md`, `heuristics/` estavel e `delivery-{run-id}/` append-only; folder `council/` == canonico (sem remap, como security); deliberacao sob demanda (ancora empirica generica, sem consumo mandatorio). **Estendido em v1.127.0+** com `core/ontology/` (schema `ontology-artifact-schema`; pasta == `canonical_topic` **sem remap** — como `security/`, `compliance/` e `council/`) — o **registro de ontologia do projeto**: o vocabulario controlado DESTE produto, com o que cada termo e, **o que ele NAO e** (`is_not[]`), as **palavras nuas proibidas por ambiguidade** e o contrato de chaves por entidade. Forma FLAT de quatro arquivos (`README.md` + `_term-register.md` + `_disambiguation.md` + `_key-contracts.md`). **Natureza DISTINTA das demais: MULTI-ESCRITOR e INCREMENTAL** — nao ha rodada datada nem `refresh` que reescreve tudo; quem escreve sao o `product-vision-writer` (Fase 1, ao projetar o vocabulario) e o `briefing-ingest` (ao destilar e **elevar**), **no ato de nomear**. A skill `/ontology` (`list | verify | refresh`) inspeciona e reconcilia, e **nao e a unica porta de escrita** — *um registro cujo unico escritor e um comando opt-in e um registro vazio*, e os findings que o leem rodariam sobre conjunto vazio reportando verde para sempre. Consumido pela **Lente 1 (Domain)** como primaria apos `/canonize` (finding `ontology_canonical_not_consulted`), e pelos revisores como fonte **primaria** do `ubiquitous_language_drift` (a Lente 1 permanece fonte quando o registro nao existe). A fronteira: aqui e **vocabulario**, disponivel desde a primeira palavra escrita; a Lente 1 e o **lar de modelagem** do dominio, onze etapas adiante. Distinto tambem do `PRODUCT_TAXONOMY_GLOSSARY` (que e do PLUGIN e vale para todo projeto) e do Strategic Mapping (camada paralela agnostica, nunca canonizada). Protocolo: `_core/ONTOLOGY_PROTOCOL.md`. Detalhes de ambos em `_core/EMPIRICAL_PROTOCOL.md#canonical-topics-dedicados`. **Estendido em v1.129.0+** com `core/benchmark/` (schema `benchmark-artifact-schema`; pasta == `canonical_topic` **sem remap**) — o **Competitive Benchmarking**: a investigacao datada e com fonte do MERCADO, confrontada com o produto. Materializado por `/benchmark` (agente `benchmark-writer`), a **primeira capacidade do plugin a declarar `WebSearch`/`WebFetch`** — a pesquisa web e imprescindivel, e a ausencia dela e **declaravel** (`not_runnable_reason` impede `delivered`: *um dossie sem fonte nao e um dossie ruim, e um dossie que nao existe*). Pipeline de **quatro fases em turnos separados**: R0 reconhecimento (enumera os alvos e declara, por alvo, o que investigar), R0.5 **expansao** (resolve as linhas `expands_into` — e **ai, e so ai**, que os concorrentes sao nomeados, **por alvo e diferentes entre alvos**, porque *concorrente e resposta e nao pergunta*, e um roster unico para o produto inteiro e uma abstracao falsa que empobrece todos os alvos ao mesmo tempo), execucao (um alvo por rodada, com pesquisa real) e sintese (o grafo de correlacoes dos `relates_to[]` + o veredito `table_stakes | differentiator | parity_sufficient | trap | whitespace`). Forma mista: `_recon.md` + `README.md` **estaveis** (o registro evolui de estado), dossies e sintese em **rodadas datadas imutaveis** (`{target-id}/benchmark-{run-id}/`, `_synthesis-{run-id}/`). Cego a stack (`_stack-signals.md`). `non_binding_upstream: true` + `pointed_from_briefing: false` — a sintese entrega veredito **com evidencia**; recortar e do operador. **Disciplina de fonte obrigatoria:** toda afirmacao sobre concorrente carrega `source_url` + `observed_at` + `confidence`, porque *preco e capacidade ENVELHECEM e folclore com aparencia de pesquisa e pior que pesquisa nenhuma, porque decide*; toda afirmacao de **ausencia** (*"nenhum concorrente faz X"* — a frase que vira diferencial no pitch e a que envelhece sem avisar) carrega `absence_command` + `absence_universe_size` + o **contra-teste** do discriminador. Distinto da `market-positioning-authority` (que **critica** com o que sabe; este **vai olhar**) e do `/product-defense` (que **argumenta a favor**). Protocolos: `_core/RECONNAISSANCE_PROTOCOL.md` + `_core/ABSENCE_CLAIM_PROTOCOL.md`. **Estendido em v1.130.0+** com `core/stack-strategy/` (schema `stack-strategy-artifact-schema`, `canonical_topic` remapeado de `stack-strategy` -> `stack_strategy`) — o **Stack Decision Dossier**: o dossie de evidencia que os gates decidem **sobre**. Materializado por `/stack-strategy` (agente `stack-strategy-writer`, com `WebSearch`/`WebFetch`), varre o briefing e **todo o `core/`** e enumera **slots de decisao** (litmus: *uma escolha de materia precisa ser feita e ha mais de um caminho defensavel* — se so existe um caminho, **nao e slot, e consequencia**), cada um **ancorado na exigencia que o justifica**, porque *um slot sem exigencia e uma tecnologia procurando um problema*. Tres fases em turnos separados (`recon` -> `run` por slot -> `synthesize`). **O defeito que fecha:** ate a v1.129.0 o Stack Gate fazia a **propria pesquisa inline, no meio da decisao** — o modo de falha de passada unica sobre substrato grande, agora **no ponto de nao retorno**; *pesquisar e decidir sao atos diferentes, e misturá-los e o que faz uma escolha de stack parecer inevitavel*. **Duas invencoes proprias:** (1) a **premissa nomeada** — toda recomendacao carrega `premise` + `premise_falsifier` + `runner_up_premise` + `reversal_cost`, porque *uma recomendacao sem a premissa que a sustenta e um palpite com formatacao melhor* e, pior, e **irreabrivel**; com ela, `reason_for_revision: premise_ceased` reabre **exatamente** o slot cuja premissa caiu; (2) a **postura de migracao com `seams_required`** — *uma postura de migracao sem os seams declarados nao e um plano, e uma intencao, e intencao nao sobrevive ao primeiro prazo; o custo de migrar depois e decidido hoje, quando ainda nao parece caro decidir errado*. Forma mista (`_recon.md` + `README.md` estaveis; dossies per-slot e sintese em rodadas datadas imutaveis). `non_binding_upstream: true` — os gates continuam sendo os unicos pontos de congelamento, e o ADR **transcreve a premissa** ao adotar. Consumido como **entrada primaria** pelo `architecture-gate` (restricao de forma: `reversal_cost: irreversible`, lock-in e `form_slots_observed[]`) e pelo `stack-gate` (a materia), com finding `stack_strategy_canonical_not_consulted` **`high`** — mais severo que o irmao do benchmark porque **este gate congela**, e decisao tomada sem o dossie ao lado e decisao desfeita a custo de migracao. Distinto do `/devops` (que descreve a **postura de entrega**) e do `/benchmark` (que investiga o mercado do **produto**; este, o mercado de **tecnologia** — compartilham a disciplina de fonte, nao o alvo). **Estendido em v1.131.0+** com `core/launch-strategy/` (schema `launch-strategy-artifact-schema`, `canonical_topic` remapeado de `launch-strategy` -> `launch_strategy`) — o **Launch & Evolution Map**: o recorte de um briefing maduro em **incrementos de lancamento** sem que o que ficou para depois vire retrabalho. Materializado por `/launch-strategy` (agente `launch-strategy-writer`) em tres fases (`recon` -> `run` por capacidade -> `synthesize` com **2-3 propostas** e human-gate). **O buraco que fecha:** a pipeline sabia modelar o produto **inteiro** e sabia cortar **fatias de entrega** (SDD, depois dos gates), e **entre os dois nao havia nada** — nenhum lugar onde se decide o que entra no primeiro lancamento e, sobretudo, **o que o primeiro lancamento precisa construir para o depois entrar limpo**. *Uma capacidade adiada sem o seam que a receba nao foi adiada: foi cortada — e ninguem descobre no momento do corte, descobre meses depois reescrevendo.* **O `seam`** (Feathers: o ponto onde se altera comportamento sem editar naquele ponto) tem seis `kind` (`adapter`, `extension_point`, `schema_slot`, `event_contract`, `flag`, `boundary`) e dois campos load-bearing: `required_by_increment` (*um seam sem beneficiario nomeado e over-engineering com vocabulario melhor* — a capacidade nao autoriza abstracao especulativa, ela **paga a conta de um adiamento especifico**) e `cost_if_absent` (*sem ele o seam e preferencia arquitetural, e preferencia perde para prazo*). **Forma mista e peculiar:** `_recon.md` estavel, analises e propostas em rodadas datadas imutaveis, e o **`_launch-map.md` ESTAVEL e versionado por `map_revision`** — o unico artefato citado continuamente pelo downstream, e *uma ancora que muda de endereco a cada revisao quebra todo mundo que a cita*. `non_binding_upstream: true` **COM CONTRATO DE CONSUMO FORTE**: nao escreve escopo no `metadata.yaml` nem no grafo (o Architecture Gate e o Stack Gate continuam sendo os unicos pontos de congelamento), mas canonizado emite `deferred_capability_without_seam` (`high`) e `seam_unbuilt_in_launch` (`high`) — *e assim que o mapa governa sem quebrar o invariante: ele nao decide o escopo, ele cobra a coerencia de quem decide; a lente continua livre para modelar o que quiser, o que ela nao pode e modelar o depois como se o agora nao tivesse consequencia*. Distinto do roadmap (**sem data** — *data em plano de fase e ficcao com aparencia de compromisso*), do **escopo negativo** (`_core/NEGATIVE_SCOPE_PROTOCOL.md` — adiado **nao e** recusado, e confundir faz a capacidade adiada desaparecer do registro), do **delivery cut** do SDD (que vem **depois** dos gates e **herda** o incremento) e do MVP (vocabulario de aposta; este e de sequencia com seam). Os seams de **materia** sao do `/stack-strategy` e entram aqui por `stack_seam_ref`, nunca duplicados. **Estendido em v1.134.0+** com `core/readiness/` (schema `readiness-artifact-schema`; pasta == `canonical_topic` **sem remap**) — o **plano de ataque** da avaliacao de prontidao e a evidencia que ele produz. Materializado por `/readiness distill | run | verdict` (agente `readiness-distiller`). **Natureza DISTINTA de todos os outros temas de `core/`:** ele carrega verdade sobre o **estado do processo**, nao sobre o produto, e por isso e o segundo tema com `pointed_from_briefing: false` **PERMANENTE** (o primeiro foi `core/design-system/`) — **nunca canonizavel**. *O relatorio do `/readiness` continua read-only e continua sem ser materializado*, porque ele e uma **medicao datada** e medicao se refaz; o que passa a viver em disco e o **inventario** de dimensoes e a **evidencia** por dimensao. **O defeito que fecha:** ate a v1.133.0 o `/readiness` avaliava numa passada unica sem artefato — ele *verificava o que a lista em prosa lembrava de listar*, com **formula declarada em 1 de 7 escopos**, e a propria skill ja nomeava o problema (*"quem calcula escolhe o divisor, o que faz do numero uma opiniao com aparencia de medida"*) sem materializar o registro; e como nao deixava rastro, **nem a proxima execucao sabia o que a anterior tinha coberto**. O registro de dimensoes agora e **declarado no proprio `SKILL.md`**, com peso, fonte e condicao de elegibilidade por escopo — ele vive no **plugin**, nao no projeto, porque *um denominador que cada projeto pudesse reescrever nao e denominador*; o projeto **instancia**. Tres contagens sempre (*"N no registro, M elegiveis, K nao-aplicaveis com razao"*), `not_applicable` com `reason` + `revisit_when` obrigatorios, e a **regra do divisor**: `not_applicable` sai dele, mas **dimensao elegivel e nao avaliada FICA e conta como zero** — *tirar do divisor o que nao foi avaliado e a forma mais silenciosa de inflar um score*. Entrada **graph-first** (P16): `reverse_index` responde *"alguem consome?"*, que e outra pergunta que *"o arquivo existe?"* — e uma dimensao avaliada por presenca de arquivo da verde para um artefato que ninguem le.

## Lifecycle canonico

```
1. Criacao livre (sem agente dedicado)
   Operador conversa com chat -> chat cria arquivo em core/{tema}/*.md
                              -> hook PostToolUse detecta novo arquivo
                              -> hook injeta header canonico (timestamps + briefing.version + core_kind heuristico)
                              -> arquivo fica em core/ com pointed_from_briefing: false

2. Iteracao (livre, multiplas rodadas)
   Operador edita arquivo durante validacao empirica
                              -> hook PostToolUse atualiza last_updated_at + briefing_version_at_last_update

3. Apontamento (entrada no Brain via /ingest --from-core)
   Operador roda /ingest --from-core core/{tema}/{artefato}.md
                              -> briefing-ingest sistematiza preview (v1.7.0 fluxo)
                              -> operador aprova narrativa do briefing
                              -> briefing-ingest grava no briefing + bloco "Apontamento Canonico para core/"
                              -> hook atualiza header do core: pointed_from_briefing: true
                                                                pointed_from_anchors: [paths das secoes]
                              -> /brain-map rebuild materializa edge empirical_anchor (forward + reverse)

4. Monitoramento de drift (via /radar)
   Briefing evolui (v0.12.0 -> v0.13.0) -> briefing_version_at_last_update do core fica para tras
                                        -> /radar detecta finding core_drift via edge empirical_anchor
                                        -> severidade baseada em magnitude (info/medium/high/critical)
                                        -> operador decide: atualizar core OU atualizar briefing OU ignorar
```

## core/ em contexto de branch (v1.66.0+, Evolving 360)

`core/` e **global e nao track-scoped** — uma unica copia por tema, comum a trunk e a todas as branches (uma branch nao ganha overlay esparso de `core/`). Quando uma capacidade transversal **re-roda dentro de uma branch de evolucao** (Rota F do `evolving-router`), o efeito no `core/` global e **reconciliavel, nao um overwrite silencioso do trunk**: substratos de rodada datada acumulam nova rodada imutavel (`track_origin` no header, append-only); substratos de refresh in-place carimbam `refreshed_by_branch` + `refresh_pending_merge: true` e registram o re-run em `branch-manifest.md#impact.transversal_reruns[]`. O merge confirma; o abandono reverte (git). Contrato completo em **`_core/ACTIVE_TRACK_RESOLUTION.md#48-core`**. O guard de desync (refresh pendente cujo branch ja mergeou/abandonou sem reconciliacao) e detectado pelo `/plugin-coherence-check`.

**Canonizacao track-aware (v1.69.0+, Canonize 360).** A v1.66.0 tornou o **artefato** re-materializavel dentro de uma branch, mas o **apontamento** seguia trunk-only — uma contradicao viva, ja que o `evolving-feature` instruia re-canonizar apos um re-run em branch. A v1.69.0 fecha o ciclo sem mexer na natureza do artefato: **`core/` continua global; o apontamento e que resolve pela track ativa.** Em branch, `/canonize` grava o bloco "Apontamento Canonico" no `branch-briefing.md` (ou suas `parts/`), bumpa a versao do proprio branch-briefing, e escreve em `pointed_from_anchors[]` paths prefixados por `briefing/branches/{NNN}-{slug}/` — e desse prefixo que o grafo deriva `track`/`branch_slug` do node (o campo permanece uma lista plana de paths; anchors de trunk e de branch coexistem). O re-run e registrado em `branch-manifest.md#impact.transversal_reruns[]` (`canonized_in_branch`, `canonical_anchors[]`, `canonization_promotion`). No **merge**, o `evolving-router` (§8.1bis) promove o apontamento ao trunk sob human-gate — a **segunda escrita autorizada no trunk pos-congelamento**, ao lado do append ao `iteration_log`, e igualmente restrita (cirurgica, limitada ao bloco); no **abandono**, os anchors de branch sao revertidos. Guard: `branch_canonization_desync`. Contrato normativo em **`_core/ACTIVE_TRACK_RESOLUTION.md#481-canonizacao-track-aware-v1690-canonize-360`**. Permanecem trunk-only: o **bootstrap** de artefato empirico (`/empirical`), o Strategic Mapping e o `AGENTS.md` raiz.

## Liberdades operacionais (politica explicita)

A criacao de artefatos `core/` e **deliberadamente livre**:
- **Sem agente dedicado obrigatorio.** Operador conversa com chat normalmente; chat cria os arquivos sob demanda. Em v1.13.0+, operador pode **opcionalmente** usar `/empirical` para criacao sistematizada por arquetipo (ver `_core/EMPIRICAL_PROTOCOL.md`) — mas continua podendo conversar livremente sem o comando.
- **Sem template rigido.** Operador define estrutura interna do arquivo livremente. Arquetipos do `/empirical` sao **sugestoes**, nao obrigacoes.
- **Sem schema de conteudo.** Apenas o **header canonico** (9 campos minimos + campos opcionais — ver `schemas/core/core-artifact-schema.md`) e regulado.
- **Sem regra de tamanho fixa.** P19 (Cohesive Fragmentation Protocol) **continua aplicavel** se um artefato `core/` cruzar 50kB — operador fragmenta livremente em sub-arquivos.

O que o plugin **adiciona automaticamente** sem fricao operacional:
1. Header canonico via hook PostToolUse (mesmo quando criado por conversa livre OU por `/empirical`)
2. Materializacao do edge `empirical_anchor` apos `/canonize` (alias historico equivalente: `/ingest --from-core`)
3. Deteccao de drift via `/radar`
4. **(v1.13.0+, renomeado em v1.15.0+, aliases pt removidos em v1.18.0):** Vocabulario canonico do operador (`/empirical`, `/canonize`) + deteccao de arquetipo + estrutura sugerida por arquetipo + estado pre-canonical com aviso de tempo opcional — detalhes em `_core/EMPIRICAL_PROTOCOL.md`

## Doutrina canonica: briefing vs core na fase de modelagem

Durante a modelagem (Ondas 0-8), as lentes podem encontrar divergencias entre briefing (narrativa) e `core/` (empirica). **Politica:**

> **Divergencias entre briefing e `core/` sao resolvidas pelos artefatos do `core/` como fonte da verdade empirica.** O briefing carrega a narrativa canonica, mas o `core/` carrega o lastro operacional validado. Quando uma lente precisa de detalhamento implementacional, ela vai ate o `core/`.

Esta doutrina **NAO** invalida o briefing — invalida apenas a narrativa quando ela divergiu do empirico (sinal de drift). O caminho de correcao depende de qual lado esta correto:
- Se `core/` reflete realidade mais recente do que o briefing: rodar `/ingest --from-core` para absorver o delta no briefing
- Se briefing reflete decisao mais recente que o `core/` precisa adotar: editar `core/` para conformar (hook atualiza timestamp automaticamente)

## `.coreignore` — o que NAO e artefato do projeto (v1.90.0+)

O roster varria **todo** `core/**/*.md` sem mecanismo de exclusao, e `metadata.yaml` nao tinha campo para isso. Vendorizar dependencia de terceiro dentro de `core/` e pratica legitima e contemplada — o protocolo preve temas `freeform`, e uma biblioteca vendorizada e insumo natural de um tema. Quando isso acontece, o dano tem tres camadas, e a terceira e de outra ordem:

1. **Todo `.md` da dependencia entra no roster** com os campos nulos (nao tem header canonico). Um pacote de porte medio injeta dezenas ou centenas de linhas nulas.
2. As contagens de *"N artefatos"* que o plugin propaga por toda parte passam a **contar arquivo de terceiro**.
3. **O hook injeta cabecalho canonico** em qualquer `.md` sob `core/` que passe por `Write`/`Edit`. Se alguem — o operador, um agente, uma correcao de rotina — editar um arquivo da dependencia, o hook **corrompe em silencio** um artefato que pode ter checksum publicado, golden test ou assinatura. O plugin nao tem como saber que aquele arquivo e imutavel.

`{repo-root}/core/.coreignore` (sintaxe de `.gitignore`; template em `templates/core.coreignore`) e lido por **dois** consumidores:

- `glob_all_core_artifacts` — mantem o roster limpo (**cosmetico**);
- a guarda de caminho de `brain_reverse_link_hook.py` — **o hook nunca escreve dentro de um caminho excluido** (**integridade**).

**A segunda metade e a que importa.** Roster sujo e ruido; artefato de terceiro corrompido e dano.

Opt-in: a ausencia do arquivo e o caso normal e nao muda comportamento nenhum.

## Verificacao de manifesto de integridade — o CWD e parte do comando (v1.91.0+)

Uma dependencia vendorizada costuma trazer manifesto de integridade (`SHA256SUMS`, `checksums.txt`, `MANIFEST` — o nome varia) com **caminhos relativos**. Relativos **a que**, o manifesto quase nunca diz: a convencao de fato e "a pasta onde o manifesto esta", mas ela e tacita.

**O modo de falha nao e o erro barulhento.** Rodar a verificacao do diretorio errado quase sempre da `No such file or directory` — irritante e obvio. O caso caro e o outro: quando existe, no diretorio errado, um arquivo com o **mesmo nome relativo** e conteudo diferente, a verificacao roda ate o fim e reporta **digest divergente**. E digest divergente tem uma leitura estabelecida — **adulteracao**. O operador investiga uma violacao de integridade que nunca houve, e a conclusao errada e a mais alarmante das duas.

**A convencao canonica:** todo manifesto de integridade sob `core/` declara, **no proprio arquivo**, o diretorio a partir do qual seus caminhos resolvem, e o comando de verificacao e citado **junto com o `cd`** — nunca sozinho.

```
# core/{tema}/vendor/{pacote}/SHA256SUMS
# verify-from: core/{tema}/vendor/{pacote}      <- relativo ao repo-root
# verify-with: cd "$(git rev-parse --show-toplevel)/core/{tema}/vendor/{pacote}" && sha256sum -c SHA256SUMS
```

Tres regras:

1. **`verify-from` e relativo ao repo-root**, nunca ao CWD de quem le. O repo-root e a unica referencia estavel entre um agente, um operador e um runner de CI, que raramente partem do mesmo lugar.
2. **O comando publicado carrega o `cd`.** Um comando de verificacao sem diretorio de partida esta incompleto do mesmo jeito que uma medida sem unidade. Copiar-colar precisa ser suficiente.
3. **Divergencia so e reportavel como adulteracao depois de confirmar o CWD.** Antes disso, o achado correto e *"verificacao rodada de diretorio nao declarado — inconclusiva"*. Registrar um alarme de integridade com base num `cd` errado gasta a credibilidade do alarme para a proxima vez, que pode ser a real.

O caminho vendorizado normalmente esta em `.coreignore` (secao acima) — o hook nao escreve nele, e a verificacao passa a ser a prova de que ele continua intacto. As duas metades trabalham juntas: **uma protege, a outra comprova**.

## Errata de rodada imutavel (v1.90.0+)

Tres capacidades produzem **rodadas datadas com `immutable_run: true`** — auditoria de completude, decupagem de solucao, mapa de orquestracao —, e as tres sao canonizaveis. A invariante esta correta: uma rodada e registro historico, e reescreve-la destruiria a leitura longitudinal que justifica o formato.

**O que faltava era onde colocar uma correcao.** Nao havia `_errata.md`, nao havia campo de superseção no header, nao havia convencao de anotacao — e o protocolo silenciava sobre o caso.

**A consequencia observada inverte a direcao da verdade que este protocolo inteiro estabelece.** Sem lugar na rodada, a errata acaba indo para o **bloco de apontamento canonico dentro do briefing** — porque e o unico lugar onde ela pode viver e ser lida por quem le a rodada. Mas `core/` e a verdade empirica; o briefing carrega a narrativa; e a politica declarada e que, em divergencia, **`core/` prevalece**. Com a errata no briefing, **o briefing passa a corrigir o `core/`** — o inverso exato.

Pior: a errata fica num documento que a rodada **nao referencia**. Quem abrir a rodada diretamente — o caso natural, ja que ela e o artefato citado pelas arestas — le o item errado e nao tem como saber que existe correcao. Ela so e encontravel por quem ja estava lendo o briefing, que e justamente quem menos precisa dela.

E o problema **cresce com o uso**: rodadas se acumulam por desenho, e cada uma e uma superficie nova onde um erro pode ficar presto.

### A forma canonica

**1. `_errata.md` no NIVEL DO TOPICO** — fora das rodadas e, portanto, mutavel:

```
core/completeness-audit/
├── _errata.md                          # mutavel; uma entrada por correcao
├── completeness-audit-{run-id}/        # imutavel
└── completeness-audit-{run-id-2}/      # imutavel
```

Uma entrada por correcao: `run_id` corrigido, identificador do item, **o que dizia**, **o que vale**, e a data. A entrada nunca apaga o registro do erro — ela o **supera**.

**2. `superseded_items[]` no header da rodada** — a **unica** excecao admitida a imutabilidade, porque ela **nao altera o conteudo: aponta para fora dele**. Sem esse campo, quem abre a rodada diretamente nao descobre a errata.

```yaml
immutable_run: true
superseded_items:
  - item_ref: "REQ-014"
    superseded_by: "_errata.md#req-014"
```

**3. A errata PREVALECE sobre a rodada.** `/canonize` a le junto com as rodadas, e as capacidades consumidoras tambem. Assim `core/` volta a ser a fonte que **se corrige a si mesma**, em vez de ser corrigida pelo consumidor.

### Verificacao de entidade — a montante da errata (v1.90.0+)

A errata repara; esta regra **evita**. Toda capacidade que **elicita** — que produz enunciados normativos sobre o alvo, em vez de apenas descreve-lo — pode inventar entidades. Um requisito elicitado pode nomear uma tela, um stage ou um componente que **nao existe no alvo**, e passar por todas as regras de forma do schema: tem enunciado imperativo, tem tipo, tem ancora valida. **A ancora estava certa; a entidade era inventada.**

A combinacao **"enunciado normativo + validacao apenas formal + rodada imutavel + canonizavel"** e uma linha reta entre uma alucinacao de nome e uma decisao de modelagem. E o operador nao tem defesa razoavel: conferir cada substantivo de trinta requisitos contra um substrato de quinze partes e exatamente o tipo de conferencia que humanos fazem mal.

**Regra.** Toda entidade nomeada **em negrito** num enunciado — tela, stage, componente, evento, papel — e extraida e conferida por **busca literal** contra o alvo. Nao encontrada, o item e marcado `unverified_entity` e o preview o destaca. **Nao exige NLP**: e grep sobre substantivos que o proprio registro ja obriga a marcar.

## Arbitragem `core/` x `core/` (v1.81.0+)

A doutrina acima arbitra **briefing x core**. Ela nao dizia nada sobre **dois artefatos de `core/` que se contradizem** — e a contradicao acontece: os temas transversais sao materializados em **momentos diferentes** por capacidades diferentes (`/harness` -> `/system-planes` -> `/data-vision` -> `/devops` -> `/compliance` -> `/security`), e um tema escrito depois pode absorver como **entregue** o que o anterior registrou como **exigido**. Nenhuma regra arbitrava, e nenhuma lente sabia qual dos dois consumir.

**Regra de precedencia:**

1. **Relacao adversarial** (um tema existe para criticar/verificar o outro — por exemplo, uma passada de seguranca sobre um desenho ja materializado): prevalece o **mais recente** por `last_updated_at`. A passada adversarial existe justamente para corrigir.
2. **Empate ou relacao nao-adversarial:** prevalece **o que declara o PIOR estado**. Entre "controle construido" e "controle violado", vale o segundo ate prova em contrario — o custo de agir sobre um problema inexistente e menor que o de ignorar um real.
3. **Toda arbitragem e REGISTRADA** na lente consumidora como decisao, com o estado afirmado e a evidencia que o sustenta. Arbitrar em silencio produz uma escolha invisivel que a proxima leitura desfaz.
4. **Verbo de confirmacao nao e confirmacao.** Uma medida cujo enunciado e "confirmar X" e uma medida **NAO confirmada** — ela descreve o que falta fazer, nao o que foi feito. Ler enunciado de intencao como estado alcancado e a forma mais comum desta contradicao nascer.
5. **P1 desempata.** Quando a arbitragem muda uma decisao de produto, a lente **para** e pergunta.

## Doutrina: o estado vive no header (v1.81.0+)

O `pointed_from_briefing` do frontmatter e o **gatilho do dever de consumo** das lentes. Portanto:

> **O corpo do artefato NUNCA re-afirma estado que o frontmatter carrega.** Um artefato canonizado cujo corpo ainda diz "hipotese a validar" afirma duas coisas incompativeis — e so o campo estruturado governa, entao a prosa engana o leitor humano sem efeito nenhum sobre a maquina.

Estado (canonizado/pre-canonical, validado/hipotese) vive em **um lugar por artefato**; o corpo o **cita**, nunca o duplica. A canonizacao reconcilia os dois na mesma operacao (`/canonize` passo 5-bis) — nao existe janela em que header e corpo discordem.


## Apontamento canonico do briefing para o `core/`

Quando o briefing aponta para um tema do `core/`, deve usar o **bloco canonico** ao final da secao correspondente:

```markdown
### Apontamento Canonico para `core/{tema}/` — Verdade Empirica para Modelagem

Esta secao do briefing apresenta {tema} de forma narrativa e organizada (canonica). A verdade empirica detalhada vive em `core/{tema}/` no monorepo do projeto.

**Instrucao canonica para as lentes da modelagem (Ondas 0-8):** ao modelar qualquer aspecto de {tema}, consultar obrigatoriamente os artefatos em `core/{tema}/`.

| Lente afetada | Artefato canonico em `core/{tema}/` | O que olhar |
|---|---|---|
| Lente X Domain | `_decisions-log.md` | vocabulario ubiquo, decisoes canonicas |
| Lente Y Data | `prospects.json` | schemas validados empiricamente |
| ... | ... | ... |

**Politica:** divergencias entre briefing e `core/{tema}/` sao resolvidas pelos artefatos do `core/` como fonte da verdade empirica.

**Estrutura do `core/{tema}/`:**

`{listar estrutura especifica do tema}`
```

## AGENTS.md raiz do projeto (com CLAUDE.md symlink)

O `{repo-root}/AGENTS.md` (gerado por `/init`, com CLAUDE.md symlink) declara `core/` na "Estrutura do Projeto" + tem secao "Pasta `core/` — Conteudo Atual" enxuta com tabela de temas registrados.

Template canonico em `templates/project-root-claude-md.md`.

## Hooks

`hooks/brain_reverse_link_hook.py` (v1.8.0+) detecta edicoes em `{repo-root}/core/**/*.md`:

| Evento | Acao |
|--------|------|
| Arquivo novo sem header | Injeta header canonico via `hooks/get_timestamp.py` + leitura de `{slug}-brain/briefing/briefing.md#version` |
| Arquivo editado com header | Atualiza `last_updated_at` + `briefing_version_at_last_update` (preserva `created_at`, `briefing_version_at_creation`, `core_artifact_id`, `core_kind`, `pointed_from_*`) |

### Escrita por shell e NAO-CANONICA nesta pasta (v1.85.0+)

O hook dispara em `Edit`/`Write`/`MultiEdit` e **so neles**. Qualquer outro caminho de escrita — `python3 - <<EOF`, `cat >`, `sed -i`, `tee`, um script que o agente gera e executa — **nao carimba**. E esses caminhos nao sao patologicos: sao o natural quando a operacao e uma substituicao em massa.

A consequencia e que o **`core_drift_index` mede a ferramenta, nao o mundo**. Os dois campos que o hook escreve (`last_updated_at` e `briefing_version_at_last_update`) sao a **unica** entrada do indice. Um artefato pode ser reescrito por completo e continuar carimbado com a versao antiga — aparecendo como em-dia enquanto divergiu — ou o inverso, se um `Edit` cosmetico carimbar um arquivo cujo conteudo nao acompanhou.

**Regra.** Escrita por shell dentro de `core/` exige **recarimbo explicito** do header na mesma operacao. Quem prefere nao recarimbar a mao usa o editor (o hook faz o resto).

**Deteccao (v1.85.0+).** O `/brain-map rebuild` emite **`stamp_desync`** quando o conteudo de um artefato canonizado mudou desde a rodada anterior **e** o carimbo ficou mais de 48h atras do mtime (configuravel em `metadata.yaml#core_drift_thresholds.stamp_desync_hours`). Sao **dois sinais** de proposito: so o mtime produziria falso positivo estrutural em clone ou checkout fresco, onde o git seta mtime=agora em todos os arquivos e o `core/` inteiro dispararia.

**Excecao legitima.** Fragmentos de briefing e outros substratos **sem campo temporal no frontmatter** nao precisam de recarimbo — nao ha carimbo a dessincronizar. A distincao e derivavel do proprio frontmatter do alvo: se ele carrega `last_updated_at`, a escrita precisa carimbar.

## Validacao via brain-map

`/brain-map rebuild` (v1.8.0+) varre `{repo-root}/core/**/*.md` **apenas quando referenciado** por path-anchor de algum artefato do Brain. Materializa:
- Node `core:{core_artifact_id}` no `index.yaml#node_index`
- Edges `empirical_anchor` forward + `empirical_anchor_reverse` em `edges.yaml`
- `core_drift_index[]` em `index.yaml` com edges em drift detectado

Artefatos `core/` **nao referenciados** pelo Brain ficam fora do grafo — apenas o operador conhece (caminho normal pre-`/ingest --from-core`).

## Thresholds de drift (defaults canonicos)

| Severidade | Condicao |
|------------|----------|
| `info` | 1 patch atras (v0.12.0 vs v0.12.1) |
| `medium` | 1 minor atras OU 7+ dias sem update |
| `high` | 2+ minor atras OU 30+ dias sem update |
| `critical` | 1 major atras |

**Piso de conteudo (v1.89.0+) — a tabela acima e o TETO, nao o veredito.** A severidade e rebaixada a `info` quando a secao do briefing que o artefato ancora **nao mudou** desde o carimbo, por mais minors que a versao tenha andado. O sinal nao custa campo novo: a aresta `empirical_anchor_reverse` aponta do artefato para a secao ancorada, e desde a v1.84.0 o status dela distingue `semantic_drift` (a fatia ancorada mudou) de `content_changed` (o arquivo mudou fora dela) de `valid`. A pergunta que a severidade passa a responder e a certa: **o briefing mudou ONDE este artefato aponta?**

A `drift_magnitude` **nao** e apagada — a distancia de versao continua reportada, e e ela que diz quanto o carimbo envelheceu. O que deixa de mentir e a severidade.

**Degradacao declarada:** sem a aresta reversa, ou sem linha de base de conteudo (primeira rodada apos um upgrade que recriou o `.db`), a severidade de versao prevalece intocada — o piso exige evidencia, e ausencia de evidencia nao e evidencia de ausencia.

Override por projeto via `{slug}-brain/metadata.yaml#core_drift_thresholds` (opcional — chave inteira ausente = defaults).

**`stamp_desync_hours` (v1.85.0+)** vive no mesmo bloco e **nao e eixo de versao**: e a distancia admitida entre o carimbo do header e o mtime do arquivo antes de suspeitar de escrita fora do hook (default 48). Carimbo ilegivel nao dispara nada — nao-medido nao e dessincronizado.

## `deferred_descent[]` — o refresh rele o que a rodada anterior deixou em aberto (v1.103.0+)

O `refresh` compara o substrato com o briefing corrente. Ele **nunca reliaa o que a reconciliacao ANTERIOR declarou em aberto** — e uma reconciliacao honesta produz exatamente isso: itens que ela decidiu **nao** resolver agora, com o motivo e a condicao de destravamento.

```yaml
deferred_descent:
  - item: string
    reason: string          # por que NAO foi resolvido nesta rodada
    unlocks_when: string    # a condicao que o destrava
    deferred_at: string     # ISO-8601
```

**Passo pre-diff (antes de comparar qualquer coisa com o briefing):** para cada item, reavaliar `unlocks_when` contra o estado atual.

- **destravado** -> o item vira **proposta desta rodada**, no topo, com a nota de que ele estava esperando por isto;
- **reafirmado** -> permanece, e o `deferred_at` **nao** e atualizado — a idade do adiamento e informacao, e zera-la a cada rodada apagaria o unico sinal de que algo esta parado ha muito tempo.

**Por que isto nao e conveniencia.** Um item adiado com condicao registrada e **uma previsao correta que ninguem vai ler**: quando a condicao dispara, quem a registrou nao esta necessariamente presente, e nada no fluxo rele a rodada anterior. O padrao ja foi medido em outra superficie do plugin — trabalho adiado com dono e gatilho, cujo gatilho disparou na task seguinte, e a task seguinte **nao leu**. E a mesma classe de defeito: *o registro estava certo, e faltava o carteiro.*

## Referencias

- `schemas/core/core-artifact-schema.md` — schema do header canonico (com 4 campos novos v1.13.0+ do EMPIRICAL_PROTOCOL)
- `schemas/_graph/edge-schema.md` — tipo `empirical_anchor` + namespace `core:`
- `_core/ANCHOR_RESOLUTION_PROTOCOL.md` — resolucao de path
- `_core/TIMESTAMP_PROTOCOL.md` — geracao de timestamps canonicos
- `_core/COHESIVE_FRAGMENTATION_PROTOCOL.md` — P19 continua aplicavel a artefatos `core/` grandes
- `_core/EMPIRICAL_PROTOCOL.md` — **(v1.13.0+, renomeado em v1.15.0)** Protocolo Empirical com vocabulario canonico, 13 arquetipos, renomeacao on-canonization, estado pre-canonical
- `schemas/core/empirical-archetype-schema.md` — **(v1.13.0+)** Catalogo declarativo dos 13 arquetipos
- `skills/empirical/SKILL.md` — **(v1.13.0+)** Comando `/empirical` para bootstrap sistematizado
- `skills/canonize/SKILL.md` — **(v1.13.0+)** Comando `/canonize` (alias intuitivo de `/ingest --from-core`)
- `agents/transversal/empirical-bootstrap.md` — **(v1.13.0+)** Agente executor do `/empirical`
- `agents/briefing/briefing-ingest.md` — modo `--from-core` (reusado por `/canonize`)
- `agents/transversal/brain-map.md` — varredura de `core/`
- `agents/briefing/briefing-radar.md` + `agents/transversal/gap-radar.md` — deteccao de drift
- `hooks/brain_reverse_link_hook.py` — injecao automatica de header + atualizacao de timestamps
- `templates/project-root-claude-md.md` — template do CLAUDE.md raiz
