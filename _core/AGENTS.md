# _core/ — Indice Canonico de Artefatos do Plugin (v1.10.0+)

> Este arquivo e o **indice canonico** dos artefatos de `_core/` consumidos pelo grafo materializado dos projetos. Quando uma lente de modelagem declara edge `consults_canonical` apontando para `_core/{arquivo}.md`, o `brain-map` resolve o node alvo a partir deste indice (passo 3.6 do agente `brain-map`).

## Propósito

`_core/` carrega a **verdade canonica doutrinaria** do plugin dimmy-dev — protocolos, taxonomias, glossarios, framework de modelagem, playbook arquitetural. Diferente de `core/` (que vive no repo-root do projeto e carrega verdade empirica especifica do produto), `_core/` vive **no plugin instalado** (`{plugin_root}/_core/`) — referencia externa estavel compartilhada entre todos os projetos materializados pelo plugin.

Projetos materializados consomem `_core/` em runtime via leitura direta pelos agentes. O grafo do projeto so registra consulta a `_core/` quando uma lente declara `consults_canonical` apos human-gate (P1 — decisao humana como autoridade final).

## Catalogo de artefatos `_core/`

### Taxonomias e glossarios

| Arquivo | node_kind | Consumers conhecidos | Versionamento |
|---|---|---|---|
| `PRODUCT_TAXONOMY_GLOSSARY.md` | `canonical_glossary` | `briefing-ingest`, `briefing-foresight`, `briefing-radar`, `briefing-resolver` (fonte primaria da postura **Glossary-Driven Development (GDD)** v1.14.0+) | v1.7.0+ — bloco 7 em v1.10.0+ — postura GDD nomeada em v1.14.0+ |
| `ABSTRACTION/core/TAXONOMY.md` | `canonical_taxonomy` | `briefing-ingest`, `briefing-foresight`, lentes `lens-01-domain`, `lens-12-integrations`, `lens-14-coupling`, `lens-15-opportunities` (consulta condicionada + human-gate) | v1.10.0+ |
| `ABSTRACTION/core/AXES_CATALOG.md` | `canonical_taxonomy` | `briefing-foresight` (uso primario), `briefing-ingest` (uso secundario), `lens-15-opportunities` (consulta condicionada) | v1.10.0+ |
| `DECISION_AXES_BY_LENS.md` | `canonical_decision_axes` | `decision-axes-gate`, todas as **32 lentes** v1.23.0+ (input de DAG) | v1.0+; **v1.35.0+ artefato DERIVADO** dos `axis-cross.md` do Portal (gerado por `/derive-dag`, nunca editado a mao — ver `DAG_DERIVATION_CONTRACT.md`) |
| `DECISION_AXES_INDEX.md` | `canonical_decision_axes_index` | `decision-axes-gate`, `wave-reviewer`, capacidades com `deferred_axes[]` (completeness-audit, solution-design, component-orchestration) | **(v1.94.0+)** indice plano `{axis_id, lens, label, source}` — **segunda saida** de `/derive-dag`, tambem 100% DERIVADA. Existe porque `axis_id` (canonico desde a v1.78.0) vivia **so dentro da prosa** e `deferred_axes[]` apontava eixos sem que nada pudesse conferir se o eixo **existe**. Emite `axis_id_collision` quando a chave deixa de identificar. |

### Protocolos canonicos

| Arquivo | node_kind | Consumers conhecidos |
|---|---|---|
| `ACTIVE_TRACK_RESOLUTION.md` | `canonical_protocol` | Todos os agentes write-enabled |
| `ANCHOR_RESOLUTION_PROTOCOL.md` | `canonical_protocol` | `brain-map`, spec-reviewer, wave-reviewer |
| `EMPTY_EXTRACTION_INVARIANT.md` | `canonical_protocol` | **(v1.98.0+)** todo detector, filtro, varredura e contagem — do motor, dos agentes e das skills. "Toda extracao cujo resultado vazio e semanticamente valido DEVE ter um total declarado INDEPENDENTEMENTE contra o qual conferir": sem o segundo numero, o detector nao distingue "nada a reportar" de "eu quebrei", e a segunda hipotese e sempre a mais provavel. Promove a instrucao local do passo 8.5 do `/dag` (v1.78.0) a regra do plugin. |
| `RECONNAISSANCE_PROTOCOL.md` | `canonical_protocol` | **(v1.128.0+)** toda capacidade GENERATIVA cujo alvo e um substrato grande — `/solution-design`, `/component-orchestration` e as capacidades de estrategia; `/readiness`; os revisores. *O plugin exigia universo declarado de quem MEDE e nao exigia de quem PRODUZ.* Uma passada unica sobre substrato grande **resume, pula ou aprofunda desigualmente**, e o modo de falha e o pior possivel: **a saida PARECE completa** — um relatorio que cobriu tres de onze nao tem aparencia diferente do que cobriu as onze. O registro `_recon.md` declara `universe_size` (o denominador) e um alvo por unidade, com a **checklist livre por alvo** (`kind` e semente, nao gaiola), `expands_into` para a linha cujo produto sao mais linhas (resolvida numa 2a passada, nunca na execucao), e `waived`/`extinct` com razao obrigatoria. Execucao: **um alvo por rodada, em turnos separados** — a separacao e o mecanismo, porque o que degrada a qualidade e o orcamento de atencao dividido por N alvos. Generaliza o `_image-demand.md` do `/art-direction`, ja provado. |
| `ONTOLOGY_PROTOCOL.md` | `canonical_protocol` | **(v1.127.0+)** `product-vision-writer`, `briefing-ingest`, `briefing-foresight`, `briefing-deepen`, as 32 lentes (Lente 1 como lar de modelagem), `sdd-slice`, `impl-reviewer`, `spec-reviewer`, `wave-reviewer`, e toda transversal que nomeia coisa. *O plugin tem TAXONOMIA e nao tinha ONTOLOGIA:* o `PRODUCT_TAXONOMY_GLOSSARY` diz o que **Engine/Subsystem/Module** significam em QUALQUER projeto; este diz o que **`cliente` significa NESTE** — e sobretudo **o que ele NAO significa**. Tres artefatos em `core/ontology/`: registro de termos (com **`is_not[]`**, a definicao negativa que e o campo load-bearing — duas definicoes positivas podem ser ambas verdadeiras e nao desambiguam), registro de **palavra nua proibida** (*a palavra nua e o que um leitor resolve sozinho; a forma qualificada e o que ele nao consegue resolver errado*) e contrato de chaves por entidade. **MULTI-ESCRITOR por desenho** — os produtores escrevem no ato de nomear, porque um registro cujo unico escritor e um comando opt-in e um registro vazio. Da referente **upstream** ao `ubiquitous_language_drift`, que so tinha a Lente 1 — onze etapas adiante. |
| `SECTION_EXTENSION_INVARIANT.md` | `canonical_protocol` | **(v1.126.0+)** toda capacidade que move, copia, absorve, fragmenta, promove ou remove secao — P17/P19, `evolving-router` §8.1bis, absorcao, `auto-fix`, `brain-map`, os revisores. *O plugin definia o ENDERECO de uma secao e nao definia a SECAO.* O bloco de um heading de nivel N vai ate o proximo heading de nivel <= N; **uma secao CONTEM as suas subsecoes**, e toda operacao opera sobre o BLOCO. Medido: 722 duplicatas em 38 artefatos numa unica absorcao, com zero duplicatas previas dos dois lados. Junto: `fragment_axis` + `cohesive_unit` (o gatilho e tamanho, o corte e estrutura), `carried_from` (o `append` no nivel em que o trabalho acontece — *uma secao movida sem proveniencia e indistinguivel de uma secao escrita ali*) e a ancora validada **na ESCRITA** (35 de 108 quebras eram slug derivado de NEGRITO — a ancora nasceu quebrada, e o autor que documentou o achado caiu nele duas vezes no mesmo arquivo). |
| `CODE_AS_SUBSTRATE_PROTOCOL.md` | `canonical_protocol` | **(v1.125.0+)** `/implement`, `/review`, `/qa`, os agentes de impl, `qa-executor`, `sdd-planner`, `evolving-bugfix`, `/devops`. *O plugin trata o substrato como contrato e o codigo como resultado — mas o codigo TAMBEM e um substrato, com invariantes, contratos entre pacotes e fixtures que sao afirmacoes.* Dez secoes: gate de BASELINE antes da primeira mutacao (com a clausula `skipped`, que e a que importa); `assertion_ratifies_output` (erro de 100x em dinheiro, verde, com dois testes cobrindo); corrigido x afrouxado (tres consertos, um certo, o plugin aceitava os tres); o teste que forja o construtor como diagnostico de graca; typecheck que exclui testes (6 sitios, zero erros); constante duplicada entre pacotes que nao se falam; `behavioral_claims[]` (tres comentarios verdadeiros sobre codigo que nao os implementava, um deles vindo de um BDD que passou pelo QA); `liveness_beyond_process` (19 horas de pe, 17 sem fazer nada); medir antes de teorizar; e o plano que e prosa contra a fronteira que e mecanica. |
| `INSTRUMENT_CONTRACT.md` | `canonical_protocol` | **(v1.124.0+)** `/task`, `/implement`, `/qa`, `/review`, `impl-executor`, `impl-reviewer`, `qa-executor`, `sdd-planner`, `/readiness`. Estende o `VERIFICATION_CONTRACT`: *um instrumento e uma medicao com JANELA, UNIVERSO, SUPERFICIE e CAPACIDADE DE ERRAR* — o schema o modelava como atemporal, universal e infalivel, e cada uma das tres produziu medicao em campo. Oito secoes: janela (`reproducible`/`range_from`), `instrument_as_run`, tres estados de saida (0 achou / 1 nao achou / >=2 ERRO), universo e superficie (`scope_declared` x `scope_measured`), o **contra-teste do discriminador** (100% reportado contra 88% real), reconciliacao de caminho (19% de cobertura real medida), `executions[]` liberado de `differential` (4 estruturas inventadas medidas num unico conjunto), e o CI como instrumento (`continue-on-error` colapsa 'aceitamos a falha' com 'ninguem olhou nunca'). **Um verde que nao pode virar vermelho nao e evidencia; e um literal.** |
| `REOPENING_VOCABULARY_PROTOCOL.md` | `canonical_protocol` | **(v1.123.0+)** `/spec-review`, `/wave-review`, `/qa`, `/implement`, `/readiness`, os dois gates, `evolving-*`, `brain-map`, as 32 lentes. *O ciclo do plugin e bom em levar um artefato do nada ate `done` e nao tem vocabulario para dizer **isto era verdade e deixou de ser**.* Seis pecas: o verbo `--reemit` (com evidencia POR ACHADO); `closure_kind` (`detector_changed` invalida o historico do detector); `closed_as_decision` x `materialized` (decidir nao e construir); o terceiro estado `extinct` (que NAO soma aos resolvidos); `reason_for_revision` como enum com consequencia de auditoria declarada + o modo de gate `premise_ceased`; e `supersedes` EMITIDO por secao, com `kind: modeling_lens_revision` como terceiro caminho entre re-rodar a lente (destrutivo: 266 enderecos medidos) e nao fazer nada. **O grafo sabe representar o tempo; a pipeline so escrevia o espaco.** |
| `ABSENCE_CLAIM_PROTOCOL.md` | `canonical_protocol` | **(v1.122.0+)** os seis catalogos transversais, as 32 lentes, os revisores, `/readiness` — toda afirmacao de ausencia num substrato canonico carrega **o comando que a produziu, a data e o universo**, para que a proxima leitura possa RE-EXECUTAR em vez de acreditar. Uma afirmacao de ausencia nao e um veredito que alguem decidiu: e uma proposicao sobre o mundo, e ela **envelhece sozinha**. Regra do `refresh`: re-executar as afirmacoes da rodada anterior ANTES de acrescentar novas. Medido: de 6 gaps P0 abertos para 1 aberto + 1 parcial, sem uma linha de codigo novo. |
| `DERIVED_COUNTER_INVARIANT.md` | `canonical_protocol` | **(v1.122.0+)** todo artefato que declare contagem; `brain-map`; `/plugin-coherence-check`; os revisores. *Manter N copias de um numero sincronizadas a mao e uma tarefa que falha por desenho* — e o plugin institui o padrao, porque os templates PEDEM a tabela de sintese sem oferecer derivacao. Marca `<!-- derived:from=... -->` + `synthesis_count_drift` (`medium`). Estende ao registro a decisao que a v1.34.0 tomou para `sdd_progress`. Corolario: **se a contagem sobe depois de um trabalho de remocao bem-feito, a metrica esta errada, nao o trabalho.** |
| `PRODUCER_BEFORE_CONSUMER_INVARIANT.md` | `canonical_protocol` | **(v1.121.0+)** todo schema que declara campo estruturado; todo detector/dimensao de gate/revisor que le um; `self-improve`; `/plugin-coherence-check` (Categoria AG, `--orphan-fields`). *Um campo declarado no schema, lido por um detector e escrito por ninguem nao e um contrato — e um zero permanente, e um zero de detector e indistinguivel de um zero de saude.* Tres exigencias: papeis cruzados e auditados (declarado/lido/escrito/backfilled); universo ELEGIVEL declarado, com `detector_operates_on_empty_set` quando elegiveis > 0 e populados == 0; e o IRMAO DE AUSENCIA em toda dimensao condicionada a existencia de artefato — sem ele, **a postura mais fraca possivel e a unica que atravessa em silencio**, e o incentivo premia nao declarar. Corpus legado: date-gate + backfill mecanico. |
| `SELF_VERIFICATION_INVARIANT.md` | `canonical_protocol` | **(v1.120.0+)** o motor (`hooks/*.py`), `self-improve`, `/plugin-coherence-check`, `/migrate-project`, `/brain-map` — o par reflexivo do `VERIFICATION_CONTRACT`: ele governa o que os agentes medem sobre o PROJETO, este governa o que o plugin afirma sobre SI MESMO. Cinco regras: indice derivavel nao se mantem a mao (a fonte e o arquivo, o indice e contra-cheque); gate que bloqueia por ausencia nasce com a varredura que elimina a ausencia (date-gate + backfill); projecao enxuta declara o que omite (`omitted_fields[]`); gerador re-parseia o proprio produto com parser estrito; lastro com N escritores tem pelo menos um leitor de integridade. Corolario: toda promessa de automacao precisa de detector de descumprimento. |
| `AGENT_INVOCATION_BOUNDARY.md` | `canonical_protocol` | **(v1.88.0+)** toda skill que aciona agente; todo agente com fluxo declarado; `self-improve`; `plugin-coherence-check` — o que um SUBAGENTE nao pode fazer (suspender para humano, invocar outro subagente, resolver slash command) e onde cada instrucao vive. Contrato de duas invocacoes para portao humano. |
| `BRAIN_ROOT_RESOLUTION.md` | `canonical_protocol` | Todos os agentes |
| `BRANCH_FOLDER_NAMING.md` | `canonical_protocol` | `evolving-router`, agentes write-enabled em branch |
| `COHESIVE_FRAGMENTATION_PROTOCOL.md` | `canonical_protocol` | Todos os agentes que escrevem substrato fragmentavel |
| `CORE_FOLDER_PROTOCOL.md` | `canonical_protocol` | `briefing-ingest --from-core`, `brain-map`, `/canonize` (v1.13.0+) |
| `EMPIRICAL_PROTOCOL.md` | `canonical_protocol` | **(v1.13.0+, renomeado em v1.15.0; anteriormente `EMPIRICO_PROTOCOL.md`)** `/empirical`, `/canonize`, `empirical-bootstrap` agente — estende `CORE_FOLDER_PROTOCOL.md` com camada de facilitacao cognitiva (13 arquetipos A-M, vocabulario canonico, renomeacao on-canonization, estado pre-canonical). Aliases em portugues `/empirico` e `/canonizar` removidos em v1.18.0. |
| `STRATEGIC_MAPPING_PROTOCOL.md` | `canonical_protocol` | **(v1.17.0+ / v1.20.0+)** `/strategic-map`, `/strategic-def`, `strategic-mapper` agente, `strategic-definer` agente, skills doutrinarias internas (`strategic-abstraction`, `strategic-mapping-folder-structure`, `strategic-abstraction-audit`) — **paralelo a `EMPIRICAL_PROTOCOL.md` em camada distinta do repo root**. Estende parcialmente `CORE_FOLDER_PROTOCOL.md` (header canonico + canonizacao opcional), mas SM e camada paralela transversal sem contrato pre-canonical -> canonical obrigatorio. SM vive em `{repo-root}/_strategic/{slug-mapping}/` (v1.20.0+, sibling de `core/`; em v1.19.0 vivia em `core/_strategic/{slug-mapping}/`; em v1.17.0-v1.18.0 vivia em `core/{slug-mapping}/` direto). Pasta agregadora `_strategic/` materializada lazy no primeiro `/strategic-map`. Anatomia tripartite obrigatoria (README + subpastas tematicas + `_definitions/` reservada). 4 invariantes da abstracao estrategica. Heuristica de densidade canonica <8/8-20/>20kB. Coexistencia com Empirical Canonical via `canonical_topic` no header — Empirical em `core/{tema}/`, SM em `_strategic/{slug-mapping}/` sibling. |
| `PROTOCOLO_SINCRONIA_BIDIRECIONAL_PORTAL_DAG.md` | `canonical_protocol` | **(v1.13.0+; reescrito para derivacao em v1.35.0)** `decision-axes-gate`, 32 agentes de lente, `self-improve`, `dag-derive`, `plugin-coherence-check` — **v1.35.0+ protocolo de DERIVACAO** (nao mais sincronia bidirecional): o DAG canonico (`DECISION_AXES_BY_LENS.md`) e um artefato **100% DERIVADO** dos `axis-cross.md` do MODELING_PORTAL (principio "no reverse writes"), gerado por `/derive-dag` (`hooks/derive_dag.py`) — nunca editado a mao. Mecanica em `DAG_DERIVATION_CONTRACT.md`. Categoria O do `plugin-coherence-check` = verificacao unica `dag_not_derived` (`DAG == generate(Portal)`). |
| `DAG_DERIVATION_CONTRACT.md` | `canonical_protocol` | **(v1.35.0+)** `dag-derive` agente + `/derive-dag` skill, `self-improve`, `plugin-coherence-check` (categoria O), `decision-axes-gate` (consumo). Contrato canonico da derivacao Portal → DAG: regra de parse (tabela cujo header 1a-coluna e `Eixo`), col1 verbatim, coluna `Nota` opcional, frame template (preambulo + ordem/nomes de onda + gates + blockquotes + trailers), human-gated three-way diff (`dag_corrected_from_portal`). Fonte da verdade = 32 `axis-cross.md`; DAG = projecao read-only. Precedente: `schemas/_graph/sqlite-schema.md` (grafo SQLite v1.34.0, mesma doutrina). |
| `SESSION_HEARTBEAT_PROTOCOL.md` | `canonical_protocol` | Hook PostToolUse + todos os agentes |
| `NAMESPACING_EXCEPTION_PROTOCOL.md` | `canonical_protocol` | **(v1.31.0+)** `scripts/project-dimmy.mjs` (placement do bundle), `self-improve`, `plugin-coherence-check` (auditoria de conformidade vs global-plugins — tratam os underscores semanticos como excecao documentada, nunca pedem rename), `migrate-project`. Declara a fronteira entre underscore SEMANTICO (`_core/`/`_graph/`/`_strategic/`/`_dag.md`/... — doutrina funcional, NUNCA renomeada) e underscore de NAMESPACING (so o bundle `_dimmy-dev/`); formaliza por que o dimmy-dev e excecao a "clean bundle-member names" do global-plugins 2.0.0 (engine 0.8.1 frozen sem reescritor G5; Claude whole-repo le doutrina de `skills/`). |
| `BUMP_PROTOCOL.md` | `canonical_protocol` | **(v1.31.0+)** `self-improve`, `plugin-coherence-check` (Categoria R `--version-marker-audit`), `scripts/render-hero.mjs`, `scripts/project-dimmy.mjs` — catalogo UNICO e exaustivo dos bump-targets A-E (fontes de versao / superficies visuais incl. hero / docs narrativas incl. GUIDE / cadeia de migracao / reprojecao); fonte unica, referenciada por §10 e `AGENTS.md` §Versionamento (ambos so apontam, nao duplicam). |
| `SUBSTRATE_FILENAME_PROTOCOL.md` (reforco v1.31.0) | `canonical_protocol` | Geradores + todo agente write-enabled. v1.31.0+ canoniza o **Principio do Output Unico — AGENTS.md** (todo output gerado e `AGENTS.md` real + `CLAUDE.md` symlink; nomear `CLAUDE.md` como output e anti-padrao), endurece INV-2 (lista nao-exaustiva — binda TODO agente write-enabled), INV-3 (ensure-symlink como rotina unica) e INV-6 (marker canonico de copy-mode); auditado pelos guards `substrate_filename_violation` + `substrate_filename_doc_drift` do `/plugin-coherence-check`. |
| `TIMESTAMP_PROTOCOL.md` | `canonical_protocol` | Todos os agentes que escrevem com timestamp |
| `CODE_QUALITY_PRINCIPLES_CATALOG.md` | `canonical_catalog` | **(v1.22.0+)** `claude-md-generator` (passo 4.5 — principios condicionais resolvidos por stack/superficie via DAG), `lens-32-static-code-quality`, `plugin-coherence-check` (finding `code_quality_principle_drift`). Catalogo canonico de principios de qualidade de codigo aplicados condicionalmente, nunca em bloco. |
| `ABSTRACTION_FORESIGHT_PROTOCOL.md` | `canonical_protocol` | `abstraction-foresight` (gate ondular), `decision-axes-gate` (le `abstraction-decisions.md` como input), lentes 01/12/14/15 (passo 4.5) — v1.11.0+ |

### Frameworks

| Arquivo | node_kind | Consumers conhecidos |
|---|---|---|
| `ARCHITECTURAL_PLAYBOOK.md` (+ pasta) | `canonical_framework` | Indice fundamental do plugin — consumido transversalmente |
| `MODELING_FRAMEWORK.md` (+ pasta) | `canonical_framework_deprecated` | **DEPRECATED em v1.13.0** — preservado para referencia historica. Sunset em v2.0.0. Substituido pelo MODELING_PORTAL abaixo. Detalhes em `_core/MODELING_FRAMEWORK/DEPRECATED.md`. |
| `MODELING_PORTAL/` (**64 arquivos**: **32 lentes** × {taxonomy.md, axis-cross.md}, v1.23.0+) | `canonical_framework` | **Fonte canonica v1.13.0+ de modelagem por lente, estendido em v1.23.0 com Lente 32 Static Code Quality.** Consumido por **32 agentes de lente** (consulta canonica), `decision-axes-gate` (cross-reference), `self-improve`, `plugin-coherence-check`. **v1.35.0+:** `DECISION_AXES_BY_LENS.md` (o DAG plano) e DERIVADO deste Portal via `/derive-dag` (fonte da verdade = `axis-cross.md`; o DAG e projecao read-only, nunca editado a mao — ver `DAG_DERIVATION_CONTRACT.md`). |
| `MODELING_AND_STACK_PIPELINE.md` | `canonical_framework` | `decision-axes-gate`, `architecture-gate`, `stack-gate`, `phase-2-orchestrator` |
| `SDD_PIPELINE.md` | `canonical_framework` | Agentes SDD (substrate, slice, planner, stochastic) |
| `STRATEGIC_ARCHITECTURAL_CHOICES.md` (+ pasta) | `canonical_framework` | `architecture-gate`, `stack-gate` |
| `PLUGIN_BRIEFING.md` (+ pasta) | `canonical_framework` | Briefing-mestre do plugin — consumido como contexto de sistema |
| `DESIGN_PORTAL/` (README + core/ + 6 familias de arquetipos-lente incl. interface-archetypes, v1.41.0+/v1.42.0+) | `canonical_framework` | **Grupo transversal de Design (Brand & Front-end).** Consumido pelos 5 agentes do grupo (`product-defense-writer`, `brand-designer`, `wireframe-extractor`, `art-director`, `brand-asset-producer`) via as skills de metodo, e por lens-06/07/05/24 + impl-frontend quando os substratos sao canonizados. Descriptor-index por familia (leitura seletiva). Namespace de grafo `plugin_core:design-portal-*`. |

### Portal de Abstracao Multi-Plataforma (v1.12.0+)

Documentos canonicos sobre abstracao em produto vivendo em `_core/ABSTRACTION/`. Organizacao em **dois niveis**:

- **`core/`** — vocabulario, camadas, padroes e heuristicas universais. `TAXONOMY.md` (11 camadas + 15 padroes + 20 componentes do painel + 14 heuristicas) e `AXES_CATALOG.md` (18 eixos transversais genericos). Sempre consultado.
- **`{platform}/`** — refinamentos especificos por superficie, consumidos **condicionalmente** quando briefing detecta aquela plataforma. Plataformas iniciais: `backend-saas`, `mobile`, `browser-extension`, `desktop-native`, `cli-tool`, `embedded-iot`.

**Consumers:** `abstraction-foresight` (gate ondular), `briefing-ingest`, `briefing-foresight`, lentes `lens-01-domain`, `lens-12-integrations`, `lens-14-coupling`, `lens-15-opportunities` (passo 4.5).

**Roteamento condicional:** detectado via `metadata.yaml#client_surfaces[]` + `applications` + gatilhos no briefing. Produtos multi-superficie consultam multiplos `{platform}/` simultaneamente; agente identifica conflitos de cross-platform consistency.

**Edges no grafo:** `consults_canonical` com `consultation_kind` e novo metadata field `platform: core | backend-saas | mobile | browser-extension | desktop-native | cli-tool | embedded-iot` (v1.12.0+, additive).

**Namespace no grafo:**
- `_core/ABSTRACTION/core/TAXONOMY.md` -> `plugin_core:abstraction-core-taxonomy`
- `_core/ABSTRACTION/core/AXES_CATALOG.md` -> `plugin_core:abstraction-core-axes-catalog`
- `_core/ABSTRACTION/{platform}/TAXONOMY.md` -> `plugin_core:abstraction-{platform}-taxonomy`
- `_core/ABSTRACTION/{platform}/AXES_CATALOG.md` -> `plugin_core:abstraction-{platform}-axes-catalog`

**Detalhes operacionais:** `_core/ABSTRACTION/README.md` (protocolo + indice + matriz de roteamento) + `_core/ABSTRACTION/_templates/` (platform-taxonomy + platform-axes-catalog templates para futuras plataformas).

### Portais de Lente (v1.11.0+)

Documentos canonicos por lente vivendo em `_core/MODELING_PORTAL/core/lens-{NN}-{slug}/`. Cada lente tem **2 documentos** (`taxonomy.md` + `axis-cross.md`). Consumidor primario: agente da lente correspondente (passo 4.6). Consumidores secundarios: `phase-2-orchestrator`, `evolving-feature`, `evolving-bugfix`, `wave-reviewer` (categoria `lens_portal_compliance`), `portal-reviewer` (skill `/portal-review` — Lote 4).

**Materializacao:** Fase A (v1.11.0) entrega apenas infraestrutura (README + 2 templates) + refactor dos 31 agentes pre-existentes com **fallback transitional**. Conteudo das 31 lentes materializa onda por onda em v1.11.1..v1.11.9 (uma onda por release). **Lente 32 (v1.23.0+)** nasce ja com Portal completo (sem fallback transitional) em `_core/MODELING_PORTAL/core/lens-32-static-code-quality/`.

**Namespace no grafo:** edges `consults_canonical` apontando para portais usam `to_node_id` no formato `plugin_core:modeling-portal-lens-{NN}-{slug}-taxonomy` e `plugin_core:modeling-portal-lens-{NN}-{slug}-axis-cross`.

**Refinamentos por STACK (v1.33.0+):** alem de `core/` e `platforms/`, o MODELING_PORTAL ganhou o tree `stack-refinements/{stack-slug}/lens-{NN}-{slug}/{taxonomy,axis-cross}.md` — refinamentos condicionais roteados por **ADR de Stack Gate** (distinto de `platforms/`, roteado por `client_surfaces`). Tree generico reutilizavel (`_templates/`); nenhum refinamento de stack materializado atualmente. Quando um ADR de Stack Gate nomeia um framework com refinamento materializado, e consumido por `lens-21-harness` e `phase-2-orchestrator`. Edges usam `consultation_kind: lens_stack_refinement_taxonomy | lens_stack_refinement_axis_cross` + metadata `stack:`. Namespace: `plugin_core:modeling-portal-stack-refinements-{stack-slug}-lens-{NN}-{slug}-{taxonomy|axis-cross}`. Os refinamentos sao agnosticos de API-literal; os termos concretos sao resolvidos em runtime via Context7 pelos agentes consumidores.

**Versionamento independente (F5):** cada portal carrega `portal_version` proprio em SemVer no frontmatter. Edges carregam `portal_version_at_consultation` para auditoria longitudinal.

**Detalhes operacionais:** `_core/MODELING_PORTAL/README.md` (protocolo) + `_core/MODELING_PORTAL/_templates/` (taxonomy.template.md + axis-cross.template.md).

### Templates

| Arquivo | node_kind |
|---|---|
| `APP_GLOBAL_INSTRUCTIONS_TEMPLATE.md` | `canonical_template` |
| `MODELING_PORTAL/_templates/taxonomy.template.md` | `canonical_template` (v1.11.0+) |
| `MODELING_PORTAL/_templates/axis-cross.template.md` | `canonical_template` (v1.11.0+) |

## Namespace do grafo

Quando o `brain-map` materializa nodes a partir de edges `consults_canonical` apontando para `_core/`, usa o namespace `plugin_core:` no `node_id`:

- `_core/ABSTRACTION/core/TAXONOMY.md` -> `plugin_core:abstraction-taxonomy`
- `_core/ABSTRACTION/core/AXES_CATALOG.md` -> `plugin_core:abstraction-axes-catalog`
- `_core/PRODUCT_TAXONOMY_GLOSSARY.md` -> `plugin_core:product-taxonomy-glossary`
- `_core/MODELING_FRAMEWORK.md` -> `plugin_core:modeling-framework`
- (etc.)

Slug do node_id e derivado do nome do arquivo: lowercase + substituir `_` e `.md` por `-` + remover extensao final.

## Regras de consumo

1. **Read-only externo.** Projetos NUNCA editam `_core/` do plugin. Para modificar, usar `/self-improve` no plugin com bump SemVer.
2. **Reference-by-version.** Edges `consults_canonical` carregam `metadata.plugin_version_at_consultation` para auditoria longitudinal (decisao tomada sob taxonomia que pode ter evoluido).
3. **Bumps preservam compatibilidade.** Bumps MINOR e PATCH preservam validade das consultas anteriores; bumps MAJOR podem requerer reavaliacao manual das consultas (e ai gera migration explicita).
4. **Sem reverse edges.** `_core/` nao guarda back-link de quem consulta — e referencia externa estavel. Reverse_index do projeto lista lentes consumidoras via query, mas o arquivo do plugin nao tem `pointed_from_*`.

## Cross-references

- Edge schema (`consults_canonical`): `schemas/_graph/edge-schema.md#consults_canonical`
- Agente que materializa: `agents/transversal/brain-map.md` (passo 3.6)
- Protocolo de consulta: `skills/abstraction-protocol/SKILL.md`
- Meta-schema da saida schema-first: `schemas/briefing/abstraction-output-schema.md`
