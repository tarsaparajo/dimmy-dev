# Guia de Uso — Dimmy Dev

**Versao do plugin:** v1.159.0

## Visao Geral

Dimmy Dev e um plugin **multi-provider** (roda nativamente em **Claude Code, OpenCode, Codex CLI e Antigravity** — v1.29.0+) que muda como voce constroi software. Em vez de pular do briefing direto para o codigo, ele guia voce por cinco fases que se alimentam — cada fase produz artefatos estaveis para a proxima e pode devolver a anterior quando detecta lacuna.

1. **Briefing** — voce descreve o produto em linguagem natural; o plugin estrutura, sugere expansoes, detecta lacunas.
2. **Modelagem** — **32 lentes** em 9 ondas + 2 decision gates (Architecture, Stack) modelam o produto sob multiplas dimensoes. v1.23.0+ adiciona Lente 32 Static Code Quality (cyclomatic + cognitive complexity + module size + nesting + duplication).
3. **SDD (Spec-Driven Development)** — o plugin recorta fatias entregaveis, escreve specs com BDD/contratos, decompoe em tasks.
4. **Implementacao** — implementacao test-first sob contrato da spec, com revisao automatica.
5. **Evolucao** — features, fixes e branches paralelas com propagacao controlada.

A regra-mae: **voce decide, o plugin propoe**. Toda decisao de produto exige aprovacao humana explicita. O Brain (`{slug}-brain/`) e a fonte da verdade documental — codigo e projecao do Brain.

## Conceitos Fundamentais

### Brain e App

O **Brain** (`{slug}-brain/`) contem briefing, modelagens, ADRs, specs, planos, tasks, logs, mapa do grafo. E a verdade documental — sobrevive a reescrita do codigo. O **App** (`{slug}-app/`) contem o codigo executavel (frontend, backend, services). Toda divergencia Brain ↔ App e resolvida por propagacao bidirecional explicita com human-gate.

### Multi-provider e substrato universal (v1.29.0+)

O plugin roda nativamente em **quatro providers de pleno direito** — **Claude Code, OpenCode, Codex CLI e Antigravity (AGY CLI)** (Codex co-primario; Antigravity com paridade de capacidade e hook best-effort). O **mesmo projeto** funciona em qualquer um deles, em qualquer ordem de transito: voce inicia no OpenCode, continua no Claude Code, passa pelo Codex ou pelo Antigravity e volta — sempre lendo o **mesmo substrato**, byte-a-byte identico. O substrato nunca e truncado ou simplificado por provider; o que muda e apenas **como** cada provider le e dispara, nunca **o que** o plugin grava.

Isso e possivel porque os arquivos de instrucao gerados sao **universais**:

- **`AGENTS.md` e o arquivo fisico real e canonico.** Em toda location de instrucao (raiz do projeto, `{slug}-brain/`, cada subpasta de `{slug}-app/`), o arquivo com bytes e `AGENTS.md`.
- **`CLAUDE.md` e um symlink relativo para `AGENTS.md`** no mesmo diretorio — um unico inode, dois nomes. OpenCode e Codex leem `AGENTS.md` nativo; Claude le `CLAUDE.md`. O conteudo e identico por construcao.
- **Nao edite `CLAUDE.md` "a mao" pensando que e um arquivo separado** — e o mesmo inode de `AGENTS.md`. Os geradores (`/init`, `/brain-map`, `/claude-md`) escrevem SO `AGENTS.md` e garantem o symlink. Em filesystems sem suporte a symlink (alguns Windows/CI), o plugin cai em **copy-mode** automatico (`metadata.yaml#substrate_filename_mode: symlink | copy`), re-sincronizando `CLAUDE.md` de `AGENTS.md` a cada run.

O hook de reverse-link (`hooks/brain_reverse_link_hook.py`) e **unico e provider-agnostico**; cada provider so o invoca pela sua propria mecanica (Claude `hooks/hooks.json`; Codex `providers/codex/` com `codex_hook_adapter.py`; OpenCode `providers/opencode/plugin/dimmy-dev.ts`). Detalhes canonicos em `_core/SUBSTRATE_FILENAME_PROTOCOL.md`.

**Invocacao namespaced no OpenCode/Codex (v1.29.1+).** Para evitar colisao com outros plugins, as capabilities projetadas para **OpenCode** e **Codex** sao prefixadas com `dimmy-dev` — voce invoca `/dimmy-dev-init`, `/dimmy-dev-ingest`, `/dimmy-dev-model`, etc. (padrao `/dimmy-dev-<cmd>`), as descricoes ganham prefixo `[dimmy-dev]` e os agentes Codex ficam agrupados sob `### dimmy-dev` no `.codex/AGENTS.md`. **No Claude Code os comandos continuam sem prefixo** (`/init`, `/ingest`, ...). O namespacing de invocacao muda apenas as strings de invocacao — o substrato gerado e identico. A engine de projecao `global-plugins` 0.8.1 vem bundlada no plugin (auto-suficiente, sem cache externo); para re-projetar os dotfolders `.opencode/` + `.codex/` apos editar o canonico, rode `node scripts/project-dimmy.mjs --apply`.

**Namespacing de pastas — bundle privado `_dimmy-dev/` (v1.30.0+).** Alem do prefixo nas invocacoes, a partir de v1.30.0 toda a **infra nao-padrao** do plugin (que o provider nao descobre nativamente — `_core/`, `schemas/`, `templates/`, `migrations/`, scripts de `hooks/`, e a doutrina nao-invocavel em `knowledge/` — nome limpo na raiz do bundle, v1.31.0+) vai para o bundle privado `_dimmy-dev/` em cada provider home (`~/.config/opencode/_dimmy-dev/`, `~/.codex/_dimmy-dev/`), em vez de solta na raiz — assim dois plugins no mesmo provider home nao colidem. As superficies padrao ficam na raiz; o `~/.codex/hooks.json` tambem fica na raiz (path fixo do Codex) apontando para o adapter no bundle. **Upgrade de <=v1.29.x:** apos recopiar o dotfolder, remova os dirs soltos legados e (no Codex) re-rode `/hooks` — ver `migrations/v1.29.4-to-v1.30.0.md`.

### Pipeline de Ondas

As **32 lentes** de modelagem sao organizadas em 9 ondas, da mais abstrata (posicionamento) a mais concreta (suporte ao usuario). Cada onda foca um aspecto:

| Onda | Foco | Lentes |
|------|------|--------|
| 0 | Enquadramento | Posicionamento, Requisitos, Oportunidades |
| 1 | Risco | Governanca, Privacy, Riscos |
| **GATE** | **Architecture Gate** — congela forma | 14 camadas (estilo, persistencia, auth, escala, etc.) |
| 2 | Nucleo Semantico | Dominio, Comportamento, Eventos |
| 3 | Forma Macro | Sistemas, Acoplamento, Dados, Times |
| 4 | Limites e Conexoes | Estrutural, Integracoes, Variabilidade |
| 5 | Superficies | Experiencia, Superficies, UI Macro, Componentes, Conteudo |
| 6 | Motor de Execucao | Orquestracao, Harness AI, Observabilidade |
| 7 | Infraestrutura | Plataforma, Release, Custo |
| **GATE** | **Stack Gate** — congela materia | Tecnologias concretas |
| Phase 2 | Reprocessamento | **15 lentes (v1.26.0+)** ganham segunda passada com stack concreta — adiciona Lens 32 (ferramenta concreta de analise estatica + plugins linguagem-especificos + gates CI/CD per provider) |
| 8 | Ciclo de Vida | Testes, Evolucao, Dados de Produto, Suporte, **Static Code Quality** (v1.23.0+) |

### Decision Axes Gate (DAG) por onda

Antes de modelar qualquer onda, o **DAG** trava as decisoes dos eixos das lentes daquela onda. Cada lente tem um conjunto de eixos consolidado em `_core/DECISION_AXES_BY_LENS.md` (sincronizado bidirecionalmente com o **MODELING_PORTAL** em `_core/MODELING_PORTAL/core/lens-NN-{slug}/axis-cross.md`), por exemplo: para Dominio — "DDD integral vs DDD-light vs CRUD-simples"; para Componentes — "Headless puros vs Compound vs Tradicional". O DAG separa o ato de **delimitar escopo** do ato de **modelar dentro do escopo**:

1. Para cada eixo de cada lente da onda, o agente apresenta as opcoes, recomenda uma com base em briefing + ondas anteriores + gates fechados, e expoe trade-offs.
2. Voce decide eixo por eixo. Pode aceitar (default), escolher outra opcao, ou pedir mais detalhe.
3. O agente grava `_dag.md` na onda corrente da track ativa.
4. As lentes leem `_dag.md` e modelam **dentro** do escopo decidido — nao reabrem eixos.

**Eixos transversais** (decididos nos gates Architecture/Stack) ficam read-only no DAG. **Phase 2** herda DAG da Fase 1 — confirma a heranca e adiciona somente eixos que so existem com stack concreta. Mudanca em eixo ja decidido vira append-log com timestamp e justificativa, nao reescreve a entrada anterior.

### Wave Review e Spec Review

Apos cada onda completa, o **wave-reviewer** faz revisao **semantica consultiva** — diferente do `gap-radar` (estrutural). Compara o conteudo da onda com briefing da track, ondas anteriores, ondas correspondentes do trunk (se branch), `_dag.md` da onda e ADRs dos gates fechados.

Apos `delivery-cut` ou `slice-spec`, o **spec-reviewer** valida coverage, coerencia interna, divergencia canonica, drift de modelagem e — em branches — drift de intent. Categorias de findings (ver `schemas/quality/spec-review-schema.md`): `coverage_gaps`, `internal_incoherences`, `canonical_divergences`, `modeling_drift`, `ubiquitous_language_drift`, `branch_intent_drift` (so em branches), `substrate_staleness`, `dod_completeness_gap`, `design_canonical_divergence`, `transversal_binding_gap`, `content_profile_gap`, `empirical_binding_gap`. Severidades: `critical`, `high`, `medium`, `low`, `info`.

`critical` bloqueia avanco com opcao de override registrado. **Override expira em 14 dias**; renovacao via `extends_override: true` (max 3). `metadata.yaml#pending_overrides[]` agrega visibilidade transversal. `/status` e `/sync` alertam <3 dias antes da expiracao.

### Active Track e Branches

`metadata.yaml#active_track` declara em qualquer instante UMA pista corrente: `trunk` ou uma branch especifica. Toda escrita no Brain resolve `active_track` antes — single source of truth para resolucao de paths. Mudanca de track via skill `/track`.

Branches sao **pistas paralelas em todas as fases**: `briefing/branches/`, `modeling/branches/`, `gates/branches/`, `reviews/branches/`, `sdd/branches/`, `specs/branches/`. Sao **esparsas** — so contem o que a branch tocou; o resto resolve por **fallback ao trunk** canonico.

Toda branch declara `intent` em `branch-manifest.md`:
- `purpose`: extend | adjust | replace | correct_propagated.
- `scope_statement`: o que faz.
- `out_of_scope[]`: o que nao faz.
- `applications_in_scope[]`: aplicacoes que toca (limita escopo per-app).
- `i18n_targets[]` (branches `i18n-*`): locales adicionados nesta branch.

Spec/wave-reviewer detectam `branch_intent_drift` quando spec/modelagem toca fora do escopo declarado.

### Gates em branches: extend ou reopen

Architecture Gate, Stack Gate e DAG suportam branches via dois modos:

| Modo | Quando usar | Severidade |
|------|-------------|------------|
| **extend** (preferencial) | Decide sobre slot novo sem invalidar ADR canonico (ex: stack mobile sem alterar stack web) | Normal |
| **reopen** (excepcional) | Invalida ADR canonico do trunk — bug critico intratavel, mudanca regulatoria, pivo estrategico | Critical — human-gate em **2 etapas** |

Reopen exige analise de impacto + confirmacao com justificativa formal registrada em `adr-NNN-revision-*.md` e em `branch-manifest.md#canonical_divergences[]`.

### SDD (Spec-Driven Development)

O SDD e o pipeline de especificacao e implementacao:

1. **Substrato** — consolida modelagens em base para recorte.
2. **Fatia (delivery-cut)** — recorta um pedaco entregavel do produto.
3. **Spec (slice-spec)** — especifica comportamento (BDD), decisoes locais, contrato. **(v1.52.0+)** quando a fatia toca superficie sensivel/de-fronteira/de-dados/agentica com o substrato transversal canonizado (`core/security/`, `core/system-planes/`, `core/data-vision/`, `core/harness/`), a spec **lifta** as medidas empiricas ja decididas (P0 de seguranca, failure modes de plane, contratos de sinal, contratos de harness) para os criterios de aceite/invariantes/DoD (bloco `transversal_bindings`) — a verdade transversal entra no tempo de spec, nao so no review de codigo. **(v1.57.0+)** o lift alcanca agora tambem a postura de entrega (`core/devops/` via `devops_outline` + `devops_required`), a prova empirica generica canonizada (`core/{tema}/` de `/empirical`, via `transversal_bindings.empirical[]`) e o esqueleto de secoes do wireframe (`core/wireframes/` -> `frontend_profile.structural_skeleton`).
4. **Plano (impl-plan)** — sequencia tasks com dependencias.
5. **Tasks** — unidades atomicas de implementacao com ancoras para o Brain.
6. **Implementacao** — ciclo test-first: gerar testes → implementar → verificar. **(v1.53.0+, generalizado em v1.54.0+)** quando a task materializa **conteudo escrito** — qualquer artefato cujo valor primario e o texto, lido por um humano ou por um modelo —, o `impl-executor` §1.7 autora seguindo `content-writing-protocol`, ancorado na substancia canonizada. A taxonomia e **aberta**, organizada em 6 familias: F1 transacional/UX (e-mails, push, mensagens de erro, onboarding), F2 model-facing (system prompts transcritos da spec do `_harness.md`, tool descriptions, prompts de guardrail estocastico, rubricas de judge, itens de golden, prompts de simulador), F3 schema-como-conteudo (descricoes de campo de structured output/OpenAPI, textos de erro de API), F4 legal (termos/privacidade/consent — **rascunho com human-gate obrigatorio + disclaimer de nao-aconselhamento juridico**), F5 suporte/ajuda (macros, help center, release notes), F6 projeto-especifico (o catch-all — se o valor do artefato esta no texto, ele tem autor). Quando a fatia declara `content_profile` (§14 da slice-spec), a **decupagem ja vem feita**; sem ele, o executor decupa por superficie. **(v1.54.0+)** o executor tambem le os ADRs de `gates/stack/` antes de escrever codigo (§1.8): tecnologia de categoria ja decidida nunca e trocada (divergencia volta ao gate); dependencia de categoria nao decidida vira ADR-local candidato, nunca escolha silenciosa. Toda string de UI nasce externalizada em chave de i18n quando o produto e multi-locale hoje OU planeja expansao (`expansion_strategy: i18n_via_branches`), para a futura branch `i18n-*` apenas traduzir. Findings `content_fidelity_gap` (§3.13, com subtipos `coverage` e `legal_gate_missing`) + `i18n_externalization_gap` (§3.14) + `stack_fidelity_gap` (§3.15) no impl-reviewer.

### Loops aninhados

O fluxo nao e linha reta — sao dois loops:

- **Loop interno SDD:** descoberta durante implementacao → atualiza spec da fatia → continua.
- **Loop externo SDD ↔ Pipeline Macro:** descoberta que excede a fatia → atualiza lente na pipeline macro → propaga para fatias.

### Grafo materializado do Brain

**v1.34.0+ — indice SQLite derivado.** Toda relacao entre artefatos do Brain (`sources[]`, `consumers[]`, `manual_edges[]`, `anchor_refs[]`) e materializada como edge tipado num **indice SQLite** `{slug}-brain/_graph/brain.db` (um por projeto, versionado). A **fonte da verdade sao os `.md` do Brain**; o `.db` e SEMPRE reconstruivel a partir do frontmatter, nunca editado a mao (principio "no reverse writes"). Dele o `brain-map` projeta os arquivos textuais read-only `_graph/edges.yaml` (snapshot enxuto) + `_graph/index.yaml` (indices) — que os ~50 consumidores graph-first continuam lendo sem mudanca para responder "quem consome lens-04?", "ancoras quebradas?", "artefatos orfaos?", "qual o sombreamento branch x trunk?". Contadores (ex.: `sdd_progress.deliveries_*`) sao derivados (`SELECT count(*)` — impossivel divergir); a ingestao e **incremental por SHA-256** (so re-parseia arquivos com hash mudado); e o historico de snapshots vive na tabela `snapshots` do `.db` (janela ilimitada). O `brain-map check` emite `counter_drift` se um contador mantido a mao divergir do grafo. Ver `schemas/_graph/sqlite-schema.md`.

`broken` (artefato/secao destino nao existe) **bloqueia** spec-reviewer/wave-reviewer/impl-executor. `stale` (destino mudou apos criacao do edge) sinaliza `modeling_drift`.

## Guia Passo a Passo

### 1. Inicializacao

**Frase natural:** "Quero comecar um projeto novo de [nome]" — ou direto: `/init`.

```
/init
```

O plugin pergunta nome, slug, descricao, autor, locales do produto (`primary` + `supported[]`). Cria `{slug}-brain/` e `{slug}-app/` com toda a estrutura de pastas.

**Caso de uso recorrente — SaaS com web + mobile:** ao iniciar, declare ambas as aplicacoes em `metadata.yaml#applications.frontend` (web, mobile). Lentes Grupo C (UI/conteudo/superficie) serao naturalmente fragmentadas por aplicacao + cliente.

### 1.5. Empirical — prova rapida sem ruido (v1.13.0+, renomeado em v1.15.0)

Antes (ou durante) a modelagem voce frequentemente precisa **comprovar empiricamente** alguma coisa: validar raspagem de um site, testar uma integracao MCP, validar um fluxo de auth, comprovar que um prompt de LLM funciona. Em vez de inventar uma pasta + estrutura toda vez, use o comando `/empirical`.

> **Historico de renomeacao:** comandos foram renomeados de `/empirico` → `/empirical` e `/canonizar` → `/canonize` em v1.15.0 conformando com a Convencao de Idioma do Plugin (Nivel 1 — identificadores tecnicos em ingles). Aliases em portugues `/empirico` e `/canonizar` foram introduzidos em v1.15.0 como stubs de transicao e **removidos definitivamente em v1.18.0**. Use exclusivamente `/empirical` e `/canonize`.

**Forma natural:** descreva narrativamente o que quer testar.

```bash
/empirical vou testar raspagem de email do linkedin com playwright
/empirical precisamos validar essa integracao MCP do google calendar
/empirical vou validar prompt template + RAG no Claude
/empirical testar fluxo de magic link com Supabase Auth
/empirical testar geracao de PDF com Puppeteer
```

**O que acontece:**

1. O plugin detecta o **arquetipo** automaticamente (13 canonicos: Raspagem, Browser/Playwright, API/MCP, Processamento, UX, AI/LLM, Infra/Cloud, Pagamentos, Mensageria, Auth, Realtime, Geracao de conteudo, Freeform).
2. Detecta o **nome canonico de engine** no seu briefing, se existir (ex: "Discovery Engine" canonical → propoe `core/discovery-engine/`).
3. Propoe **estrutura recomendada** para aquele arquetipo (pastas + arquivos + convencoes).
4. Voce confirma (`y` / `n` / `modify` / `dry-run`).
5. Cria os arquivos com headers canonicos automaticos (o hook PostToolUse injeta tudo).

**Estado inicial:** `pre-canonical`. Voce pode iterar livremente — editar arquivos durante validacao empirica. Sem pressao de tempo. Quando validar, rode `/canonize {tema}` para apontar no briefing (ai vira fonte canonica da verdade empirica para as lentes da modelagem consultarem).

**Avisos opcionais:** apos 14 dias sem canonizar, `/empirical --status` te avisa. Voce pode silenciar permanente (`silence_canonization_alert: true` no header) ou estender prazo (`canonization_alert_extended_until: "2026-07-15"` no header).

**Renomeacao on-canonization:** se depois voce canoniza uma engine no briefing com nome diferente da pasta `core/{tema}/`, o `/canonize` propoe renomear a pasta (preserva historia via `git mv` + atualiza headers + atualiza grafo).

**`/empirical --status`** lista todos artefatos `core/`:

```
| Tema | Estado | Idade | Alerta |
|------|--------|-------|--------|
| partner-discovery | canonized em v0.12.0 | - | ✅ |
| auth-flows | pre-canonical | 23 dias | ⚠️ |
| ml-experiments | pre-canonical (silenciado) | 45 dias | 🔕 |
```

Detalhes em `_core/EMPIRICAL_PROTOCOL.md` + `_core/CORE_FOLDER_PROTOCOL.md`.

### 1.6. Strategic Mapping — conhecimento estrategico vivo estruturado (v1.17.0+)

Empirical Canonical captura **prova de execucao validada** (algo que voce testou e funcionou). Strategic Mapping (SM) captura **modelo conceitual estruturado** (algo que voce entendeu e quer organizar). Sao **capacidades paralelas em camadas distintas do repo root** (v1.20.0+):

- **Empirical Canonical** vive em `{repo-root}/core/<slug>/` — carrega contrato pre-canonical -> canonical obrigatorio.
- **Strategic Mapping** vive em `{repo-root}/_strategic/<slug-mapping>/` sibling de `core/` (v1.20.0+, materializada lazy na primeira invocacao de `/strategic-map` ou `/strategic-def`) — camada paralela transversal sem contrato pre-canonical -> canonical, removivel a qualquer momento sem afetar o substrato canonico em `{slug}-brain/`.

Camadas paralelas no repo root permitem **separacao semantica completa**: voce ve imediatamente quais artefatos sao prova empirica candidata a canonizacao (em `core/`) e quais sao mapping estrategico transversal (em `_strategic/`). Em v1.19.0 SMs viviam em `core/_strategic/<slug>/`, mas o aninhamento dentro de `core/` perpetuava colisao semantica — quem via SM dentro de `core/` interpretava como candidato a canonizacao, apenas agrupado em subpasta. v1.20.0 corta a expectativa na raiz.

**Quando usar Strategic Mapping:**

- Voce quer mapear concorrentes (positioning landscape).
- Voce quer estruturar personas + jobs-to-be-done (segmentation matrix).
- Voce quer catalogar opcoes de stack com trade-offs (stack options).
- Voce quer mapear regulacoes incidentes por jurisdicao (compliance map).
- Voce quer catalogar canais de aquisicao com economics (acquisition matrix).
- Voce quer estruturar narrativa de pricing por arquetipo de cliente (pricing logic map).

**Forma natural:** invoque com slug do mapping.

```bash
/strategic-map competitive-landscape
/strategic-map stack-options --topic "frontend React vs Vue vs Svelte; backend Node vs Go vs Rust"
/strategic-map segmentation-matrix --themes "personas,jobs-to-be-done,segments-cross"
/strategic-map compliance-map --dry-run
```

**O que acontece:**

1. O plugin valida o slug (`_definitions` e `_strategic` sao **reservados** — bloqueados como argumento; max 50 chars; kebab-case).
2. Le seu **briefing** + **glossario canonico** do plugin para contexto.
3. Consulta 3 skills doutrinarias internas:
   - `strategic-abstraction/` (4 invariantes da abstracao estrategica).
   - `strategic-mapping-folder-structure/` (heuristica de densidade <8/8-20/>20kB).
   - `strategic-abstraction-audit/` (auditor agnostico pre-criacao).
4. **Lazy materialization de `_strategic/` sibling de `core/`** (v1.20.0+) — se a pasta agregadora ainda nao existe no repo root, e criada silenciosamente com `.gitkeep`.
5. Propoe **estrutura tripartite canonica** dentro da pasta agregadora:
   - `_strategic/<slug>/README.md` (mapping raiz).
   - `_strategic/<slug>/<tema-N>/` (subpastas tematicas com decomposicao natural do dominio).
   - `_strategic/<slug>/_definitions/` (pasta reservada, cresce sob demanda).
6. Voce confirma (`y` / `n` / `edit`).
7. **Auditoria interna pre-criacao** dos 4 invariantes sobre a proposta confirmada — se algum finding `high`, voce decide ajustar ou registrar override.
8. Cria os arquivos com headers canonicos automaticos (`canonical_topic: strategic_mapping`).

**Estado inicial:** `pre-canonical`. Mapping vive em `core/` sem apontamento no briefing. Voce desenvolve subpastas tematicas com analise estruturada + adiciona definicoes via `/strategic-def` ate maturidade. Quando mapping deve influenciar briefing, voce canoniza:

```bash
/canonize competitive-landscape   # (alias historico equivalente: /ingest --from-core competitive-landscape)
```

**Os 4 invariantes da abstracao estrategica (inviolaveis):**

1. **Vocabulario canonico de mercado prevalece.** Quando mercado nomeia (DDD, TAM, JTBD, Strangler Fig, Three Horizons, Headless Compound, Bounded Context, Saga, etc.), SM usa. Cunhagem ad-hoc so quando dominio do projeto inventa categoria genuinamente nova.

2. **Prosa densa, nao bullets soltos.** Cada secao analitica e paragrafo denso. Bullets so quando enumeram entidades discretas finitas (atores, opcoes A/B/C/D, regulacoes incidentes).

3. **Trade-offs explicitos.** Toda opcao analisada expoe vantagens E desvantagens. Mapping que so lista vantagens vira pitch deck — quebra contrato analitico.

4. **Ancoragem em definicoes.** Termos nao-triviais linkados em `_definitions/{termo}.md` via `/strategic-def`. Vocabulario flutuante sem definicao = drift epistemologico.

**Adicionando definicoes — `/strategic-def`:**

```bash
/strategic-def competitive-landscape "Total Addressable Market"
/strategic-def stack-options "Strangler Fig Pattern" --source "Martin Fowler"
/strategic-def segmentation-matrix "Jobs-To-Be-Done" --aliases "JTBD,Jobs Theory"
```

Agente consulta glossario canonico do plugin + taxonomia de abstracao + briefing + outras definicoes ja capturadas no mapping. Propoe definicao densa (1-3 paragrafos com limite canonico de 5). Atualiza secao "Definicoes ancoradas" do README do mapping automaticamente. Idempotente (oferece update/skip se termo ja existe). Arquivo materializado em `_strategic/<slug-mapping>/_definitions/<termo-slug>.md` sibling de `core/` (v1.20.0+ — v1.19.0 era `core/_strategic/<slug-mapping>/_definitions/`, pre-v1.19.0 era `core/<slug-mapping>/_definitions/`).

**Heuristica de densidade canonica (decomposicao em subpastas):**

| Densidade | Subdivisao recomendada |
|---|---|
| **Trivial (<8kB)** | README.md unico, sem subpastas tematicas |
| **Medium (8-20kB)** | README.md + 2-4 subpastas tematicas, 1-2 arquivos cada |
| **High (>20kB)** | README.md + 4-8 subpastas tematicas, arquivos atomicos. Considerar fragmentar README via P19 se cruzar 20kB tokens. |

**Coexistencia com Empirical Canonical (v1.20.0+):** `core/` e `_strategic/` vivem como **siblings no repo root**, separados semanticamente:

```
{repo-root}/
├── core/                            # Verdade empirica candidata a canonizacao
│   ├── linkedin-scraping/           # Empirical (canonical_topic: empirical_proof)
│   └── partner-discovery/           # Empirical
└── _strategic/                      # v1.20.0+: Mappings estrategicos paralelos (sibling, lazy)
    ├── competitive-landscape/       # SM (canonical_topic: strategic_mapping)
    └── stack-options/               # SM
```

Cada artefato continua carregando `canonical_topic` no header (`empirical_proof`, `strategic_mapping`, `freeform`) — distincao via header + path raiz distinto. Pasta `_definitions/` continua reservada apenas para SM. Slug `_strategic` reservado (bloqueado em `/strategic-map`).

**Capacidade opt-in puro:** plugin funciona identicamente sem nunca chamar `/strategic-map`. Capacidade ativa apenas quando voce invoca explicitamente.

**Projetos materializados em versoes anteriores:**

- **Pre-v1.19.0:** SMs em `core/<slug-mapping>/` (raiz). Rode `/migrate-project` — aplica cadeia continua `v1.18.0->v1.19.0->v1.20.0` automaticamente.
- **v1.19.0:** SMs em `core/_strategic/<slug-mapping>/` (subpasta agregadora dentro de `core/`). Rode `/migrate-project` — aplica `migrations/v1.19.0-to-v1.20.0.md` (auto_applicable=true, rollback_supported=true, complexidade moderada).

O `/plugin-coherence-check --full` (Categoria Q) detecta SMs em path legado com findings `strategic_mapping_in_legacy_path` (severidade `high`, esquema pre-v1.19.0) e `strategic_mapping_in_core_aggregator_path` (severidade `high`, esquema v1.19.0).

Detalhes em `_core/STRATEGIC_MAPPING_PROTOCOL.md` + skills doutrinarias `strategic-abstraction/`, `strategic-mapping-folder-structure/`, `strategic-abstraction-audit/`.

### 1.7. Harness Engineering Suite — Cognitive Harness + System Planes + EDD (v1.21.0+)

Capacidades transversais opt-in que materializam verdade empirica em `core/` antes da modelagem. As duas primeiras (`/product-vision`, `/architecture-vision`) sao a **camada de visao upstream** — nao-vinculante (os gates congelam), recomendada como ponto de partida de qualquer projeto. Seguem `/harness` (ambiente cognitivo do agente) e `/system-planes` (fronteiras do sistema) — para projetos com componentes agenticos (LLMs, agentes, RAG); `/data-vision` (v1.46.0+) e a **Data & Analytics Vision** para qualquer projeto que produza ou consuma dados; `/devops` (v1.44.0+) e a **postura de entrega**; `/compliance` (v1.68.0+) e a **postura regulatoria** — a varredura que declara o QUE cada regime exige do produto; `/security` (v1.27.0+) e a **Security Posture**, que roda como passada adversarial final. O **grupo de Design** (Brand & Front-end) e a familia transversal para produtos com front-end, antes da modelagem de UI. O **Product Tribunal** (`/product-tribunal`, v1.55.0+) e a capacidade transversal **critica** — um conselho canonico fixo de 7 autoridades senioras de produto & negocio (a autarquia) que critica um substrato ja materializado (default `core/product-vision/`) antes de congelar, em rodadas datadas e imutaveis em `core/product-tribunal/`; e um **loop critico opt-in** (rodar -> revisar a visao -> repetir, antes de `/canonize`), ortogonal a familia — **nao** e posture-designer e nao entra na cadeia canonica. O **Architecture Tribunal** (`/architecture-tribunal`, v1.56.0+) e o **par tecnico** — a autarquia tecnica de 5 autoridades (harness/agentic-architecture, system/integration, reliability/failure, cost/unit-economics, adversary) que critica o design agentico e de sistema implicado por `core/architecture-vision/` (ou `core/harness/`+`core/system-planes/`); ambos os tribunais reusam o motor compartilhado `tribunal-protocol` e capturam a **intencao estrategica** do operador num **human-gate de duas partes** (convocacao + bifurcacoes estrategicas) antes de criticar. O **Completeness Audit** (`/completeness-audit`, v1.56.0+) e um auditor single-agent que acha o **essencial-mas-ausente** num substrato (jornadas, telas, capabilities, affordances, NFRs essenciais nao descritos) e **elicita os requisitos latentes**, adaptando o registro por alvo — distinto do `/deepen` (aprofunda o briefing) e do `/foresight` (expande). O **Solution Design** (`/solution-design`, v1.60.0+) e o **decupador tecnico per-feature** — uma altitude abaixo de architecture-vision: pega UMA feature/algoritmo de substancia tecnica nao-trivial e a destrincha em viabilidade -> arquitetura da solucao -> algoritmo -> spec tecnica, para a modelagem nao deixar a brecha. Opt-in per-feature, **fora da cadeia linear** (nao e postura transversal); roda depois de `/architecture-vision`. O **Component Orchestration** (`/component-orchestration`, v1.62.0+) e o **mapeador da saga cross-componente** de UM processo ponta-a-ponta (componentes 1:1 aos bounded contexts -> ordem/DAG -> dados por edge -> guards/retry/erro -> maquina de estado + compensacoes); product-wide, opt-in per-processo, fora da cadeia linear, roda depois de `/architecture-vision`, consumido pela Lente 13 (whole-substrate) apos `/canonize`. O **Council** (`/council`, v1.32.0+; topic dedicado datado v1.62.0+) e a capacidade de **deliberacao sob medida** — projeta um conselho de personas-lente que **produz** uma entrega (copy, naming, pricing, fluxo, julgar uma ideia), em rodadas datadas em `core/council/`; opt-in a qualquer momento, ortogonal a familia (nao e posture-designer nem critica; ancora empirica generica). Ordem canonica da familia: `/product-vision -> /architecture-vision -> /harness -> /system-planes -> /data-vision -> /devops -> /compliance -> /security` (antes de `/readiness`). Capacidades complementares:

#### 1.7.1. Product Vision Writer — `/product-vision`

Materializa em `core/product-vision/` um **documento de visao de produto ponta a ponta** — narrativo, assertivo, autocontido e profundo — que transforma um briefing bruto (texto livre, transcricao de audio, anotacoes soltas, documento fraco de outra IA) numa visao escrita para um **desenvolvedor tecnico sem repertorio do dominio** conseguir construir o sistema. Aciona o agente `product-vision-writer` (que carrega a metodologia `product-vision-narrative`).

**Quando usar:**
- **Primeira etapa recomendada, antes do `briefing-ingest`** — quando o material de entrada e cru, disperso ou fraco e voce quer uma visao de produto solida antes de estruturar o briefing.
- Quando quer projetar a linguagem ubiqua do produto antes de qualquer modelagem.
- Capacidade transversal opt-in — nao-vinculante upstream (os gates congelam).

**Modos:**

```bash
/product-vision            # escreve a visao de produto a partir do briefing bruto
/product-vision refresh    # (v1.47.0+) re-leitura idempotente com diff + human-gate
```

**O que materializa:** o documento de visao em `core/product-vision/` — mineracao do briefing, linguagem ubiqua projetada, narrativa escrita em passadas e verificacao mecanica antes de entregar.

**Postura canonica:**
- **Narrativo e autocontido** — escrito para quem nao tem repertorio do dominio, sem congelar stack.
- Alimenta o `briefing-ingest`: destilacao no briefing via `/canonize core/product-vision/` (ou `/ingest --from-core`).

**Apos materializacao:** rode `/canonize core/product-vision/` para destilar a visao no briefing.

#### 1.7.2. Architecture Vision Writer — `/architecture-vision`

Materializa em `core/architecture-vision/` um **documento de visao arquitetural ponta a ponta que cobre a visao de produto** — cruza as **9 Harness Dimensions** com os **14 Integration Planes** por bounded context (linguagem ubiqua) e descreve a **forca de trabalho agentica** (agentes, mandato, prompts especificados, tools, handoffs, loops) + o **tecido de infraestrutura** (workers, event backbone, cache, tenancy) no nivel de **papel ubiquo** — **sem congelar stack** (`non_binding_upstream`; os gates congelam). Aciona o agente `architecture-vision-writer`.

**Quando usar:**
- **Depois de `/product-vision`, antes de `/harness`+`/system-planes`** (posicao canonica na camada de visao upstream).
- Quando quer desenhar a arquitetura macro antes da modelagem — `/harness` e `/system-planes` a leem como insumo e cortam fino por cima.
- Requer um `core/product-vision/` ja materializado como insumo.

**Pre-gate humano de 5 decisoes + captura de sinais de stack — antes de escrever:** 5 decisoes estruturais (mineradas do product-vision; o que o operador nao decidir, o agente decide e destaca) e sinais de stack citados vao para captura nao-vinculante — **nada congela stack**, o Stack Gate e o freeze.

**Modos:**

```bash
/architecture-vision            # escreve a visao arquitetural a partir do product-vision
/architecture-vision refresh    # (v1.47.0+) re-leitura idempotente com diff + human-gate
```

**O que materializa:** o documento de visao arquitetural em `core/architecture-vision/` — topologia por bounded context, o cruzamento 9x14, a forca de trabalho agentica e a fisiologia transversal, no nivel de papel ubiquo.

**Postura canonica:**
- **NAO congela stack** — camada nao-vinculante upstream; os gates (Architecture, Stack) sao os pontos de congelamento.
- Insumo consumido por `/harness`, `/system-planes` e pelos impl agents (fidelidade verificada por `impl-reviewer`).

**Apos materializacao:** rode `/canonize core/architecture-vision/` para destilar a arquitetura macro no briefing.

#### 1.7.2.1. Solution Design Writer — `/solution-design` (v1.60.0+)

Materializa em `core/solution-design/{capability}/` a **decupagem tecnica CONSTRUTIVA de UMA feature/algoritmo** — uma altitude ABAIXO de architecture-vision (que e macro, o produto inteiro; esta e per-feature). Existe para que "a modelagem nao deixe a brecha" de uma feature cuja solucao tecnica ficaria sub-especificada. O exemplo canonico: um app que pega a paleta de cor de um frame de referencia e a aplica ao video inteiro — que explode em ~10 stages (validar entradas -> extrair frames -> analisar cor/contraste/luz -> escolher tecnica -> aplicar por frame -> coerencia temporal -> preservar tons de pele -> remontar -> restaurar audio -> avaliar qualidade).

O agente unico `solution-design-writer` roda quatro stages em passadas:
- **S1 Viabilidade** — espaco de tecnicas por sub-problema + restricoes duras + risco + **veredito go/no-go** (o human-gate).
- **S2 Arquitetura da Solucao** — a decupagem em stages nomeados com contrato de I/O de fronteira + a invariante que cada stage preserva (cego a stack).
- **S3 Desenho de Algoritmo** — por stage: tecnica escolhida + alternativas + trade-offs + pseudocodigo.
- **S4 Spec Tecnica** — acceptance criteria + metricas de qualidade + budgets + metodo de avaliacao (o "DoD tecnico" da feature).

**Cego a stack:** tecnicas/algoritmos no corpo (vocabulario de mercado); bibliotecas/produtos no anexo `_stack-signals.md` (sinal nao-vinculante para o Stack Gate). **non_binding_upstream:** os gates congelam; a decupagem alimenta as lentes, que MODELAM (stage que e eixo de DAG e deferido, nao decidido — P3). **Distinto** do `/completeness-audit` (auditor — acha o que falta, defere o "como") e do `/architecture-vision` (macro — o produto inteiro): um produto tem UMA architecture-vision e MUITAS solution-designs.

- **Posicao:** opt-in per-feature, **fora da cadeia linear** `/harness -> ... -> /security`; roda depois de `/architecture-vision` (a decupagem vive dentro do macro).
- **Consumidoras (apos `/canonize`):** Lentes 4 (Behavior), 10 (Structural), 13 (Orchestration) primarias; 1 (Domain), 21 (Harness, gated em stage agentico), 8 (Tests), 2 (Requirements) secundarias — consumo **per-feature** (a lente consulta a decupagem cuja feature toca seu territorio; `wave-reviewer §5.12`).

**Apos materializacao:** rode `/canonize core/solution-design/{capability}/` para as lentes consumirem a decupagem.

#### 1.7.2.2. Component Orchestration Writer — `/component-orchestration` (v1.62.0+)

Materializa em `core/component-orchestration/{process}/` o **mapa da saga de negocio cross-componente de UM processo ponta-a-ponta** — product-wide (a saga ENTRE componentes de um processo, nao a decupagem de UMA feature nem a topologia macro estatica). Existe para que "a modelagem nao deixe a brecha" de um produto que chega a Lente 13 com gaps entre componentes. O exemplo canonico: uma compra online = validar pedido -> verificar estoque -> processar pagamento -> gerar nota -> organizar entrega -> confirmar, com a **entrega gated pelo pagamento aprovado**, retries no gateway, compensacoes (estornar se a nota falhar) e estado (`pending -> paid -> invoiced -> shipping -> confirmed`).

O agente unico `component-orchestration-writer` roda cinco stages em passadas:
- **O1 Decomposicao de Componentes** — o inventario dos componentes que o processo atravessa (1:1 aos bounded contexts), cada um com responsabilidade + I/O contract.
- **O2 Grafo de Orquestracao** — a espinha da saga (ordem/DAG de execucao) + o lean de coordenacao (orquestrada/coreografada, nao-vinculante) — **human-gate de decomposicao do processo**.
- **O3 Contratos de Dados por Edge** — o dado que trafega componente->componente + como o payload da saga evolui.
- **O4 Camada de Controle** — guards condicionais + retry automatico + tratamento de erro + pontos HITL por passo.
- **O5 Modelo de Estado do Processo** — a maquina de estado da saga (estados + transicoes + **compensacoes**/rollback), o diferencial vs um fluxograma.

**Cego a stack:** padroes de orquestracao no corpo (saga orquestrada/coreografada, outbox, circuit breaker, compensating transaction — vocabulario de mercado); brokers/engines no anexo `_stack-signals.md` (Temporal, Kafka, Step Functions — sinal nao-vinculante para o Stack Gate). **non_binding_upstream:** os gates congelam; o mapa alimenta a Lente 13, que MODELA a orquestracao (eixo de coordenacao/saga/estado e deferido, nao decidido — P3). **Distinto** do `/solution-design` (per-feature — o algoritmo DENTRO de um componente) e do `/architecture-vision` (macro estatico): um produto tem VARIOS component-orchestrations (um por processo ponta-a-ponta).

- **Posicao:** opt-in per-processo, **fora da cadeia linear** `/harness -> ... -> /security`; roda depois de `/architecture-vision`, contra o briefing (que a essa altura ja tem os bounded contexts que os componentes espelham).
- **Consumidoras (apos `/canonize`):** Lente 13 (Orchestration) primaria — consumo **whole-substrate** (todos os mapas de processo sao territorio de orquestracao); Lentes 11 (Events), 4 (Behavior), 1 (Domain), 22 (Systems) secundarias quando o mapa toca seu territorio (`wave-reviewer §5.12`).

**Apos materializacao:** rode `/canonize core/component-orchestration/{process}/` para a Lente 13 (+ 11/4/1/22) consumirem o mapa.

#### 1.7.2.3. Council Designer — `/council` (v1.32.0+; topic dedicado datado v1.62.0+)

Projeta um **conselho de personas que servem de lente** sob medida para responder a uma solicitacao (criar copy, decidir naming/pricing, desenhar um fluxo, comparar abordagens, julgar se uma ideia e boa) e destila uma **entrega** multi-perspectiva auditavel. E deliberacao **sob demanda** — distinto dos tribunais (roster FIXO que **critica** um substrato) e da familia transversal (posture designers de catalogo fixo): o Council **projeta** um roster sob medida (personas cirurgicas ortogonais, sempre com angulo adversarial, ancoradas em frameworks canonicos do universo) que **produz** uma entrega.

O agente `briefing-council` roda a mini-pipeline: projeta o arquetipo -> **human-gate de decisao de produto** -> passa a solicitacao por cada persona-lente -> traca um panorama -> destila a entrega. Materializa em `core/council/{assunto-slug}-{run-id}/` (topic dedicado datado desde v1.62.0): o indice `_council.md`, a metodologia em `heuristics/` (estavel na rodada) e cada entrega numa pasta `delivery-{run-id}/` propria (append-only — a mesma metodologia pode gerar varias entregas datadas). O Good-Idea Council fixo (`/council-idea`) foi descontinuado em v1.62.0 (redundante depois dos tribunais; o conselho dinamico ja cobre "isso e uma boa ideia?").

- **Posicao:** opt-in, a qualquer momento (principalmente em briefing). Nao entra na cadeia linear.
- **Consumo:** ancora empirica **generica** — sem consumo mandatorio pelas lentes (sem finding no `wave-reviewer §5.12`).

**Apos materializacao:** rode `/canonize core/council/{assunto-slug}-{run-id}/...` (uma entrega ou a rodada) para virar ancora empirica no briefing.

#### 1.7.3. Cognitive Harness Designer — `/harness`

Materializa em `core/harness/` a estrutura canonica das **9 Harness Dimensions** (Identity, Context, Memory, Skills, Protocols, Communication, Permission, Control, Observability) em torno de cada agente IA do projeto.

**Quando usar:**
- Projeto tem ≥1 agente IA descrito no briefing (mesmo que ainda nao nomeado como "agente").
- Antes de modelar a Lente 21 (Onda 6).
- Quando quer documentar/sistematizar agentes existentes para auditoria.

**Modos:**

```bash
/harness list                              # apenas lista o descrito no briefing — sem foresight
/harness enrich                            # foresight cirurgico fechando lacunas das 9 dimensoes + anti-padroes possiveis
/harness enrich --agent=mirror-protocol    # enriquecimento seletivo apenas de um agente
/harness refresh                           # re-leitura idempotente com diff + human-gate
```

**O que materializa:**

```
core/harness/
├── README.md                          # visao geral + diagrama Mermaid macro
├── _agents-graph.md                   # diagrama detalhado das relacoes entre agentes
├── _agents-inventory.md               # tabela: nome, proposito, status
├── _9-dimensions-coverage.md          # matriz agente x dimensao
├── _cross-cutting-mechanisms.md       # (enrich) mecanismos transversais aplicados
├── _meta-analysis.md                  # (enrich) suposicoes implicitas + pontos cegos
└── agents/{agent-id}/
    ├── _harness.md                    # cognitive harness completo (9 secoes + anti-padroes possiveis)
    └── {dimension}.md                 # quando densidade alta, dimensao em arquivo separado
```

**Postura canonica:**
- **NUNCA escreve system prompts na integra** — apenas diretrizes ricas. System prompt completo e da modelagem (Lente 21).
- Sub-itens das 9 dimensoes preservam vocabulario canonico da skill protocolar `harness-9-dimensions`.
- Anti-padroes possiveis sao **linhas gerais** para operador se atentar, nao prescricao tecnica detalhada.
- Densidade tecnica + verbosidade minima.

**Apos materializacao:** rode `/canonize core/harness/` quando estabilizado para apontamento canonico no briefing + sincronia bilateral.

#### 1.7.4. System Integration Planes Designer — `/system-planes`

Materializa em `core/system-planes/` os **14 Integration Planes canonicos** que o projeto efetivamente toca: Channel, Edge & Admission, Durable Workflow, Pre-Processing, Identity & Tenancy, Context Assembly, Reasoning & Planning, Action via Protocols, Human Oversight, Observability & Feedback, Outbound & Delivery, Operations & Admin, Stateful Persistence, Cross-Cutting Concerns.

**Quando usar:**
- Projeto tem fronteiras explicitas com o mundo externo (canais, edges, workers, retrieval, identidade, action, HITL, observabilidade, persistencia).
- Antes de modelar as Lentes 22 (Systems), 12 (Integrations), 13 (Orchestration), 17 (Observability).
- Quando quer mapear a arquitetura de sistemas seguindo decomposicao canonica de planes.

**Modos:** simetricos ao `/harness` (`list`, `enrich`, `enrich --plane=<id>`, `refresh`).

**Stack-aware:** quando briefing menciona stack concreta (Kestra, Temporal, LangChain, Postgres, Twilio, etc.), agente mapeia automaticamente para os planes correspondentes via `stack-bindings.md`. Quando agnostico, mantem vocabulario canonico.

**O que materializa:**

```
core/system-planes/
├── README.md                          # visao geral + diagrama Mermaid macro
├── _planes-map.md                     # mermaid detalhado do fluxo end-to-end
├── _plane-dimension-matrix.md         # matriz Plane x Harness Dimension aplicada
├── _cross-plane-decisions.md          # (enrich) invariantes cross-plane
├── _failure-modes-catalog.md          # (enrich) failure modes aplicaveis
├── _anti-patterns-catalog.md          # (enrich) anti-padroes cross-plane (lethal trifecta etc.)
└── planes/{plane-id}/
    ├── README.md                      # funcao + contratos de fronteira
    ├── _diagram.md                    # mermaid do plane
    ├── components.md                  # componentes recomendados
    ├── decisions.md                   # eixos + recomendacoes + trade-offs
    ├── failure-modes.md               # failure modes + mitigacoes
    └── stack-bindings.md              # bindings quando stack declarada
```

**Apos materializacao:** rode `/canonize core/system-planes/` quando estabilizado.

#### 1.7.5. Data & Analytics Vision Designer — `/data-vision`

Materializa em `core/data-vision/` a **postura de dados & analytics transversal** do projeto na **altitude do briefing**, seguindo os **11 Data Domains canonicos** (applicability-gated), com postura explicita de **senior data & analytics architect** — **membro da familia transversal** (apos `/system-planes`, antes de `/devops`). Le o briefing + todo o `core/` (incluindo `core/architecture-vision/`, `core/harness/` e `core/system-planes/` como insumos) e desenha a visao de dados: topologia de plano de dados, estrategia de sinais de produto, catalogo de data products, contratos de dados, doutrina de qualidade, escopo de lineage/proveniencia, prontidao de experimentacao, loop de ativacao analitica, intencao de tiering/retencao, proveniencia de dados para IA e consistencia de dados cross-surface. **Complementa — nunca duplica** — a Lente 3 (Data, substrato fisico) e a Lente 26 (Analytics, disciplina analitica), que aprofundam depois.

**Pre-gate V1-V3 (postura analitica) — nao-bloqueante, antes de `enrich`:**
- **V1 — postura analitica:** ambicao analitica do produto (do reporting basico ao data-as-product).
- **V2 — separacao OLTP/OLAP:** intencao de isolar carga transacional da carga analitica.
- **V3 — ambicao data-as-product:** ate onde os dados sao tratados como produto com owner, contrato e SLA.
- Recomendacao minerada dos insumos; o que o operador nao decidir, o agente decide e destaca → `_posture-decisions.md`. **Nada congela stack** — o Stack Gate e o freeze.

**Quando usar:**
- **Apos `/system-planes`, antes de `/devops`** (posicao canonica na pipeline transversal).
- Quando quer desenhar a visao de dados/analytics no `core/` antes de partir para a modelagem.
- **Qualquer projeto que produza ou consuma dados** — dominios nao-aplicaveis sao flagged com justificativa.

**Modos:** simetricos ao `/harness` (`list`, `enrich`, `enrich --domain=<id>`, `refresh`).

**Os 11 Data Domains (applicability-gated):**
- `data-plane-topology` · `product-signal-strategy` · `data-product-catalog` · `data-contract-posture` · `data-quality-doctrine` · `lineage-provenance-scope` · `experimentation-readiness` · `analytical-activation-loop` · `data-retention-tiering-intent` · `ai-data-provenance` · `cross-surface-data-consistency`.

**O que materializa (FLAT):**

```
core/data-vision/
├── README.md                         # postura analitica + resumo V1-V3 + dominios aplicaveis + insumos
├── _posture-decisions.md             # registro V1-V3 (quem decidiu: operador | agente-default)
├── _boundary-map.md                  # contrato de ownership anti-duplicacao (ver abaixo)
├── _data-flow-map.md                 # mapa macro do fluxo de dados end-to-end
└── {domain}.md                       # 1 doc por Data Domain aplicavel — medidas densas [declarado|foresight, P0/P1/P2]
```

**`_boundary-map.md` — o contrato anti-duplicacao:**
- E o **contrato de ownership** que impede o `/data-vision` de invadir territorio ja modelado por outras camadas: Lente 3 (Data, substrato fisico), Lente 26 (Analytics), Lente 11 (Events), a dimensao **Memory** do harness, os planes ⑥ (Context Assembly) e ⑬ (Stateful Persistence), o DevOps D11, o Security D1/D11, e as Lentes 19/21/28.
- Data Vision fica na **altitude do briefing** (visao); a **profundidade** e das lentes. O boundary-map declara, por fronteira, quem possui o que.

**Postura canonica:**
- **NAO modela** — declara medidas densas na altitude do briefing para destrinchamento nas Lentes 3 (Data) e 26 (Analytics), que consomem `core/data-vision/` em §4.5 (substrate domains / analytical domains).
- **Production-protocol proprio desde v1.68.0** — `data-vision-production-protocol` (conjunto coeso P19 de 5 partes: contratos e evolucao de schema, pipelines e quality gates, instrumentacao e taxonomia de eventos, retencao/tiering/lineage operacional, experimentacao e activation loops). A fronteira permanece: a Lente 3 owna o substrato fisico de persistencia e a Lente 26 o tracking plan concreto + o metodo estatistico; o protocolo cobre o **repertorio de producao no impl-time**, que nenhuma das duas carregava. A skill protocolar `data-vision-domains` segue sustentando a taxonomia dos 11 dominios + matriz Domain x Lente.
- Cada medida marcada `[declarado|foresight, P0/P1/P2]`.

**Fidelity gap:** na implementacao, o `impl-reviewer` verifica `data_vision_fidelity_gap` (§3.8, severidade `high`) — **PII em evento ou corpus** e bloqueio via `security_fidelity_gap`.

**Apos materializacao:** rode `/canonize core/data-vision/` quando estabilizado — Lentes 3 (Data) e 26 (Analytics) consomem obrigatoriamente.

#### 1.7.6. DevOps & Delivery Architect — `/devops`

Materializa em `core/devops/` a **postura de entrega transversal** do projeto seguindo os **12 DevOps Delivery Domains canonicos** (applicability-gated), com postura explicita de **senior platform & delivery engineer** — **membro da familia transversal** (apos `/data-vision`, antes de `/compliance`). Le o briefing + todo o `core/` (incluindo `core/architecture-vision/`, `core/harness/` e `core/system-planes/` como insumos) e desenha, com melhores praticas, como o sistema e provisionado, construido, testado, promovido, entregue e operado: infra, automacao, CI/CD (ex: GitHub Actions), tooling, padronizacao/governanca, topologia de ambientes e GitOps. Serve **qualquer arquetipo de plataforma** (cloud primitives / PaaS / hibrido / container platform).

**Pre-gate D1-D5 (postura de plataforma) — antes de `enrich`:**
- **D1 — Arquetipo de plataforma (OBRIGATORIA, bloqueia o enrich):** cloud primitives | PaaS gerenciado | hibrido | container platform.
- **D2** topologia de ambientes · **D3** postura de entrega · **D4** postura IaC/GitOps · **D5** postura de operacao (recomendacao minerada dos insumos; o que o operador nao decidir, o agente decide e destaca).
- Nomes concretos de stack citados vao para `_platform-signals.md` (nao-vinculante); com `signal_class: operator_selected` viram **sugestao primaria do Stack Gate** (o gate so diverge por contrariedade explicita). **Nada congela stack** — o Stack Gate e o freeze.

**Quando usar:**
- **Apos `/harness`, `/system-planes` e `/data-vision`, antes de `/compliance` e `/security`** (posicao canonica na pipeline transversal).
- Quando quer desenhar infra/CI-CD/ambientes/GitOps no `core/` antes de partir para a modelagem.
- **Qualquer produto destinado a producao** — dominios nao-aplicaveis sao flagged com justificativa.

**Modos:** simetricos ao `/harness` (`list`, `enrich`, `enrich --domain=<id>`, `refresh` com reconciliacao pos-Stack-Gate).

**O que materializa:**

```
core/devops/
├── README.md                         # arquetipo de plataforma + resumo D1-D5 + dominios aplicaveis + insumos
├── _decisions-pre-gate.md            # registro D1-D5 (quem decidiu: operador | agente-default)
├── _platform-signals.md             # sinais de stack nao-vinculantes (signal_class: operator_selected | mentioned)
├── _delivery-invariants.md           # invariantes de entrega (build-once-promote-many, zero ClickOps, OIDC, rollback-first...)
├── _pipeline-map.md                  # mapa macro provisionamento -> build -> CI -> promotion -> CD -> operacao
└── {domain}.md                       # 1 doc por DevOps Delivery Domain aplicavel — medidas densas [declarado|foresight, P0/P1/P2]
```

**Postura canonica:**
- **NAO modela** — declara medidas densas para destrinchamento nas Lentes 23 (Platform) e 25 (Release).
- **NAO congela stack** e **NAO aplica infra** — o `impl-devops` materializa na implementacao e valida ate `plan`/`dry-run`; o deploy real e human-gated.
- Vocabulario canonico das skills `devops-delivery-domains` (taxonomia) + `devops-production-protocol` (praticas concretas).
- Fronteira com Security: devops possui a **mecanica** da entrega; security possui os **requisitos** de hardening.

**Apos materializacao:** rode `/canonize core/devops/` quando estabilizado — Lentes 23 (Platform) e 25 (Release) consomem obrigatoriamente; na implementacao, o `impl-devops` (task com `devops_required: true`) materializa IaC/pipelines/config/runbooks e o `impl-reviewer` verifica fidelidade (`devops_fidelity_gap`).

#### 1.7.7. Regulatory & Compliance Posture Designer — `/compliance` (v1.68.0+)

A **postura regulatoria transversal** na altitude do briefing. Responde a pergunta que nenhuma outra capacidade responde inteira: *quais regimes incidem sobre este produto, que deveres concretos cada um cria, em que prazo, com que evidencia, e quem materializa cada dever.*

**A capacidade definidora e a varredura.** O agente `briefing-compliance` le **TODO** o briefing e **TODO** o `core/` — `product-vision` (modelo de receita, publico, promessas publicas), `architecture-vision` (onde o dado repousa e transita), `harness` (Permission/Control/HITL — onde a revisao humana de decisao automatizada existe ou falta), `system-planes` (as fronteiras por onde o dado sai), `data-vision` (as classes de dado sobre as quais o dever incide), `devops` (regiao, backup, retencao operacional), `brand`/`wireframes`/`product-defense` (claims, superficies de consentimento, texto legal exigido) e as engines empiricas — procurando tudo que precisa ser descrito e narrado em conformidade, **para que nada de compliance passe despercebido quando as lentes da modelagem passarem**.

**Pre-gate leve C1-C3** (nao-bloqueante, "captura, nao pergunta", como o S1-S3 do `/security`):
- **C1 — Jurisdicoes e mercados-alvo:** minerado de `metadata.yaml#product_locales` + publico-alvo + sede + onde o dado repousa. Quando `core/security/_posture-decisions.md` (S1) ja existe, C1 e minerado de la — nao se pergunta duas vezes.
- **C2 — Postura de regime:** minimo legal | padrao de mercado | industria regulada (evidencia-first).
- **C3 — Ambicao de evidencia/auditabilidade:** registro basico | trilha auditavel | certification-ready.

**Doutrina de fronteira — a reversao formal do folding (v1.45.0 -> v1.68.0).** A v1.45.0 registrava que `/compliance` nao deveria existir porque seriam "as mesmas medidas" do `/security`. A premissa era falsa: um dominio de seguranca responde *como proteger*, nunca *qual regime incide, que dever cria, em que prazo e com que evidencia*. Dobrado ali, o escopo regulatorio herdava as heuristicas de aplicabilidade de seguranca, e regimes inteiros ficavam sem lar — acessibilidade legal, protecao do consumidor, obrigacao fiscal, saude, financeiro, governanca de IA. O folding sobrevive como **fronteira**:

| Camada | Objeto |
|---|---|
| `/compliance` | **A OBRIGACAO** — o QUE cada regime exige, com dono downstream e evidencia exigida |
| `/security` Domain 11 (re-escopado) | **A MECANICA DE PROTECAO** — o COMO proteger; consome `core/compliance/` |
| Lente 20 (Governance, Onda 1) | **O LAR DE MODELAGEM** — controle -> requisito, RACI, cadencia de auditoria, prova; consome `core/compliance/` como **primaria** |
| `content-writing-protocol` familia F4 | **A AUTORIA** do texto legal (termos, privacidade, consent) — human-gate obrigatorio |
| `/strategic-map` "compliance map" | camada agnostica ao projeto, reusavel entre verticais (preservada) |

**Quando usar:**
- **Apos `/devops`, antes de `/security`** (cadeia `/harness -> /system-planes -> /data-vision -> /devops -> /compliance -> /security`), antes de `/readiness`. O `/security` minera dela as jurisdicoes e regimes no pre-gate S1.
- Projeto com **qualquer superficie regulatoria** — dado pessoal, setor regulado, decisao automatizada, relacao de consumo, acessibilidade legal, receita tributavel.

**Modos:** simetricos aos irmaos (`list`, `enrich`, `enrich --domain=<id>`, `refresh`). O `refresh` e a reentrada canonica em evolucao: feature nova costuma **ativar um dominio antes nao-aplicavel** (pagamento -> `sector-financial-payments` + `tax-fiscal-invoicing`; decisao automatizada -> `ai-governance-algorithmic-accountability`; novo mercado -> novas jurisdicoes; primeira venda enterprise -> `certifications-attestations`).

**O que materializa** (`core/compliance/`, FLAT):
- `README.md` — visao geral + tabela de dominios aplicaveis/nao-aplicaveis + arquetipo regulatorio + resumo C1-C3 + insumos varridos + fronteiras.
- `_posture-decisions.md` — o registro C1-C3 (so em `enrich`).
- `_regime-map.md` — regime x jurisdicao x aplicabilidade x dominios x **gatilho** (a caracteristica concreta do produto que faz o regime incidir), mais os regimes avaliados e **NAO incidentes** com justificativa, mais o **horizonte regulatorio**.
- `_obligation-register.md` — o registro cross-domain: obrigacao, regime, dominio, prioridade P0/P1/P2, status declarado/foresight, **dono downstream obrigatorio** e evidencia exigida.
- `{domain}.md` por dominio aplicavel, entre os 12: `regulatory-landscape-jurisdictions`, `privacy-data-protection-regimes`, `cross-border-transfer-residency`, `records-evidence-audit-trail`, `third-party-processors-dpa`, `accessibility-inclusion` (quase universais); `consumer-protection-commerce`, `sector-financial-payments`, `sector-health`, `ai-governance-algorithmic-accountability`, `tax-fiscal-invoicing`, `certifications-attestations` (condicionais).

**Postura canonica:**
- **NAO e aconselhamento juridico** — produz o mapa de deveres na altitude de engenharia de produto para validacao juridica humana. O aviso vive em cada artefato materializado.
- **NAO modela** — declara deveres para destrinchamento na Lente 20 (primaria) + Lentes 28/16/3/26/29 (secundarias).
- **Obrigacao sem dono downstream e lacuna, nao registro** — o campo obrigatorio e o mecanismo estrutural que impede a capacidade de virar uma camada de medidas duplicadas.
- Cada obrigacao marcada `[declarado|foresight, P0/P1/P2]`; **gaps P0 de foresight nao sao silenciados pela canonizacao** (tipicamente um regime setorial inteiro recem-descoberto).
- **Protocolo de producao** `compliance-production-protocol` (conjunto coeso de 5 partes: consent e bases legais, DSR/RTBF, evidencia auditavel e records, residency e transferencia internacional, terceiros/DPA) da densidade acionavel as obrigacoes P0/P1; no impl, `impl-reviewer` verifica `compliance_fidelity_gap` (processamento sem base legal onde a obrigacao P0 exige consentimento = bloqueio).

**Canonizacao:** `/canonize core/compliance/` — apos ela, a Lente 20 (Governance) consome **obrigatoriamente** (`compliance_canonical_not_consulted`, severidade `critical`) e as Lentes 28/16/3/26/29 como secundarias (`high`).

#### 1.7.8. Security Posture Designer — `/security`

Materializa em `core/security/` a **postura de seguranca transversal** do projeto seguindo os **12 Security Domains canonicos** (applicability-gated), com postura explicita de **senior cybersecurity foresight analyst**. Le o briefing + todo o `core/` (incluindo `core/harness/` e `core/system-planes/` como insumos) para cobrir do fundamental ao foresight: sanitizacao, prompt injection, RLS/owner-isolation, nao-exposicao de chaves server-only (`.env`/middleware/API routes/Server Actions/RSC), abuso/rate-limit, DoS financeiro (Denial-of-Wallet), CORS, code-execution sandbox, privacy/compliance.

**Quando usar:**
- **Por ultimo na familia transversal — apos `/harness` + `/system-planes` + `/data-vision` + `/devops` + `/compliance`, antes de `/readiness`** (passada adversarial que cobre tambem o desenho de entrega e as obrigacoes ja declaradas).
- Quando quer fechar o maximo de brechas de seguranca no `core/` antes de partir para a modelagem.
- Projeto de **qualquer arquetipo** — dominios nao-aplicaveis sao flagged com justificativa.

**Modos:** simetricos ao `/harness` (`list`, `enrich`, `enrich --domain=<id>`, `refresh`).

**Security 360 (v1.45.0+):**
- **Insumos upstream:** consome `core/architecture-vision/` + `core/devops/` (alem de harness + system-planes) — a passada de seguranca cobre o desenho de entrega (supply-chain/CI-CD hardening precisa do devops existir).
- **Pre-gate leve S1-S3** (nao-bloqueante): jurisdicoes/regimes de compliance, postura de authn (own/IdP/platform), apetite de risco → `_posture-decisions.md`.
- **Stack bindings** por dominio quando a stack foi declarada.
- **Protocolo de producao** `security-production-protocol` da densidade acionavel as medidas (o *como* concreto: headers/CSP, rate-limit, hashing, OIDC, sandbox, RLS).
- **Ciclo de implementacao:** na implementacao, `impl-backend`/`impl-executor` consultam os controles em superficie sensivel e `impl-reviewer` verifica `security_fidelity_gap` (segredo hardcoded e cross-tenant leak = bloqueio).
- **Fronteira com `/compliance` (v1.68.0+):** a doutrina de folding da v1.45.0 foi **formalmente revertida** — `/compliance` existe e roda antes, descrevendo **a OBRIGACAO** (o QUE cada regime exige). O Domain 11 daqui foi re-escopado para **a MECANICA DE PROTECAO** (o COMO) e consome `core/compliance/_regime-map.md` + `_obligation-register.md`; o pre-gate S1 e minerado de `_posture-decisions.md` (C1) quando `core/compliance/` existe. A Lente 20 (Governance) permanece o lar de modelagem da conformidade, com `core/compliance/` como fonte primaria e este dominio como secundaria. Ver §1.7.7.

**O que materializa:**

```
core/security/
├── README.md                         # postura geral + arquetipo de ameaca + indice + dominios aplicaveis
├── _threat-model.md                  # atacante x ativo x vetor + STRIDE + trust boundaries
├── _transversal-invariants.md        # ~12 invariantes (fail-closed, least-privilege, secrets-never-client, owner-isolation...)
├── _owasp-coverage.md                # OWASP Web + API + LLM Top 10 (applicability-gated)
└── {domain}.md                       # 1 doc por Security Domain aplicavel — medidas densas [declarado|foresight, P0/P1/P2]
```

**Postura canonica:**
- **NAO modela** — declara medidas densas (1-3 linhas, contextualizadas ao projeto) para destrinchamento na Lente 16 (Risks).
- Cada medida marcada `[declarado|foresight, P0/P1/P2]`; **gaps P0 de foresight nao-cravados no briefing NAO sao silenciados** pela canonizacao (doutrina foresight-gap-nao-silenciado).
- Vocabulario canonico da skill protocolar `security-domains`.
- Densidade tecnica + verbosidade minima (estilo listagem).

**Apos materializacao:** rode `/canonize core/security/` quando estabilizado — Lente 16 Risks consome obrigatoriamente.

#### 1.7.9. Grupo de Design (Brand & Front-end) — `/design`

Familia transversal de capacidades para produtos com front-end, orquestrada por `/design`. Materializa a identidade de marca e o esqueleto/direcao visual do produto em `core/` antes da modelagem de UI (Lentes 5/6/7/31), sem congelar stack.

**Pipeline (orquestrado por `/design`):**
1. **`/product-defense`** — tese honesta do produto + `core/product-defense/`: pilares de prova, mapa de objecoes, hierarquia de messaging, espaco negativo e o **lexico canonico multilingue** (brandavel / traduz-canonico / adapta-por-locale).
2. **`/brand`** — identidade de marca em camadas, mini-pipeline **B0-B7** (v1.147.0+; B4 em tres locks) (minerar → bifurcar direcao → universo conceitual → briefing de logomarca → concretizar → verificar anti-template → brand book), conceito antes de selecao, cada camada com human-gate → `core/brand/`.
3. **`/wireframes`** — esqueleto de conteudo por pagina/tela, **cego a estetica** (conteudo puro, zero direcao visual), com gate no inventario de paginas → `core/wireframes/`.
4. **`/art-direction`** — personalidade visual/motion por pagina em camadas **L0-L4** (L0 paradigma → L1 arco → L2 direcao milimetrica + tokens → L3 motion → **L4 adaptacao responsiva multi-tier**, v1.51.0+: wide/medium/compact com gramatica colapsar/reordenar/substituir/escalar + transformacao de navegacao, cega a stack — DESIGN_TAXONOMY §8b), no nivel de um diretor de arte descrevendo cada elemento; cega a stack, element keys ubiquas → `core/art-direction/`. Carrega o **contrato de fidelidade** que a implementacao de front-end honra.
5. **`/brand-assets`** — geracao de imagem intencional (via **OpenRouter**; chave fornecida em conversa, nunca persistida; o operador informa o **slug do modelo** — sem default): prompt escrito a mao no nivel de direcao de arte, QA com vision e sidecar de proveniencia. Sub-capacidade de `/brand` (B6) e `/art-direction` (slots de imagem).

### A suite de Content — tudo que e escrito (v1.149.0+)

```
/content inventory     # a destilacao: enumera TODA peca por familia e PARA no gate.
                       #   Este inventario SEMEIA o content_surface_inventory da Lente 29.
/content notifications | emails | products | legal | seo | help | onboarding
/content status        # o corpus contra o denominador declarado
/content refresh       # reconcilia o que a modelagem ou a implementacao mudaram
```

**Por que escrever antes da modelagem.** Texto escrito no meio da implementacao e escrito por quem estava implementando naquela tarde, com o contexto da task e nao o do produto. Escrito aqui, ele nasce com o briefing inteiro em vista, na voz materializada, e passa por gate **antes de existir codigo que dependa dele**.

**A rota-0, e ela e aditiva.** O `content-writing-protocol` continua governando a autoria em implementacao. O que muda: quando `core/content/` cobre a peca, a implementacao **materializa** — adapta para a plataforma, externaliza em chave de i18n — em vez de **autorar do zero**.

**F2 e F3 continuam da implementacao.** Prompt de sistema, descricao de tool, rubrica de judge, descricao de campo de schema: sao **model-facing**, nao carregam voz de marca, e dependem de decisoes que so existem no impl-time. Escreve-los no corpus seria escrever contra um contrato que ainda nao existe.

**O corpus legal e escrito por inteiro, com duas salvaguardas.** Ele carrega **`pre_modeling_draft: true`** quando escrito antes das Lentes 20/28 — declarando que cobre o que o briefing e o `core/compliance/` cravam, nao o regime completo — e **reconciliacao obrigatoria** depois que elas fecham. O **human-gate e o disclaimer juridico nunca sao dispensados, nas duas passadas**: *o plugin rascunha, nunca publica.*

**O feedback-loop.** Quando a implementacao muda o que um texto **afirma**, a mudanca **volta ao `core/`** pela rota de evolucao — e o `core_drift_index` ja detecta a divergencia. *Um corpus que diverge do produto por tres releases deixa de ser consultado, e um corpus nao consultado e pior que nenhum, porque parece cobertura.*

### A suite de UI/UX — a marca DENTRO do produto (v1.148.0+)

```
/uiux status | next | run          # o orquestrador, com roster DECLARADO

/ui-libraries          # QUAIS bibliotecas de interacao o produto exige, com PESQUISA WEB real
                       #   e fonte datada. non_binding_upstream: o ADR continua sendo do Stack Gate.
/interaction-inventory # o UNIVERSO declarado de avisos, erros, dicas, os SEIS ESTADOS por regiao
                       #   e confirmacoes — com o texto ja rascunhado na voz da marca
/art-direction         # ganha a camada L0-bis: _experience-direction.md (os doze eixos) +
                       #   _craft-standards.md (a baseline de acabamento especializada)
```

**O que muda no `/art-direction`: a camada L0-bis.** Ela roda **uma vez por projeto**, antes do L0, e materializa duas coisas que valem para o **produto inteiro**: a **direcao geral de UI/UX** nos doze eixos do `ART_DIRECTION_CANON` §5 — hierarquia, tipografia em interface, materiais, **doutrina de estados**, **estrategia de responsividade**, iconografia, tema, **gramatica de formularios**, data-viz (gated), acessibilidade, feedback e wayfinding, som e haptica — e os **padroes de craft**, a especializacao do `INTERFACE_CRAFT_CANON` com a razao de cada divergencia.

> **Por que uma camada e nao mais uma secao no L2.** Postura de foco, gramatica de formulario e estrategia de responsividade nao mudam de pagina para pagina. Escritas por page doc, elas **divergem** — e a divergencia so aparece quando duas telas do mesmo produto validam formulario de jeitos diferentes, o que e tarde.

**O inventario de interacoes fecha um denominador medido.** Numa varredura de 26 fatias, **16 de 19 que construiram tela nao ancoraram lente de superficie nenhuma**, e **80% dos arquivos de tela de producao** vieram delas — com o sintoma chegando a producao como a tela de login que responde *"confira sua caixa de entrada"* mesmo quando o navegador nao conseguiu resolver o endereco do servidor. A v1.144.0 fechou o **gate**; o inventario fecha o **denominador**. Erros sao enumerados **por causa**, e *rede indisponivel e servidor inalcancavel sao entradas distintas* — a fusao das duas foi exatamente o defeito.

**O vocabulario de motion ganhou lugar.** `MOTION_VOCABULARY` (no portal) da o glossario de traducao reversa — da sensacao para o termo — e a gramatica de decisao, tudo capability-level. Os **valores concretos** (curvas, duracoes, molas, a tabela do que nunca enviar) vivem no `animation-implementation-protocol`, que e o lado stack-aware.

### A suite de Branding — a marca FORA do produto (v1.147.0+)

A cadeia acima produz a marca **dentro** do produto. A suite `/branding` produz a marca **fora** dele — a comunicacao institucional: story, post, carrossel, cartaz, panfleto, lamina de apresentacao, brand book.

```
/branding status | next | run      # o orquestrador, com roster DECLARADO (o denominador)

/brand-voice        # a VOZ operacional: 4 eixos com posicao E razao, modulacao por canal,
                    #   lexico e pares certo/errado. A fonte que TODO texto downstream consome.
/brand-direction    # a direcao de arte INSTITUCIONAL: 7 eixos nas 7 camadas do ART_DIRECTION_CANON
/brand-composition  # o sistema de composicao: gramatica + um doc AUTO-SUFICIENTE por caso,
                    #   com escala tipografica POR FORMATO
/image-direction    # a direcao de imagem nos 9 eixos que o image-prompt-craft consome
/brand-assets --for=institutional   # os ativos do universo da marca (distintos dos do produto)
/brandbook plan | render            # o brand book IMAGETICO: plano sob gate -> laminas geradas
/offer-design       # a arquitetura da OFERTA (paralela a cadeia visual)
```

**O que muda no `/brand`.** O B4 passa a ter tres locks: **B4a** trava a tipografia (2-3 familias nomeadas que suprem o carater do B2, com cobertura de pesos, suporte aos diacriticos do locale, licenca e comportamento em corpo pequeno) e **B4b** trava a paleta (2-3 realizacoes concretas do mundo de cor, com o contraste dos pares que a marca de fato usa — par que reprova nao entra na proposta). Os locks existem porque **a tipografia e a decisao mais cara de reverter** — tudo downstream a herda — e a mais dificil de julgar embrulhada com outras cinco. E o **B7** materializa a voz.

**O proposito operacional da composicao, declarado.** `/brand-direction` + `/brand-composition` + a tipografia e a paleta travadas sao entregues **de uma vez**, com um texto e uma imagem aprovada, a um designer **ou a um modelo** — e o resultado sai diagramado no universo da marca. E por isso que cada doc de caso e auto-suficiente e que a escala tipografica e por formato.

**As duas familias de ativo nao se misturam.** `core/brand/assets/institutional/` pertence ao **universo da marca** (reusavel em qualquer peca); `core/art-direction/assets/` pertence a **uma secao de uma pagina do produto**. Confundi-las produz o erro mais comum de acervo.

**O guardrail da oferta.** `/offer-design` carrega o **teste da informacao completa** — *esta decisao continuaria correta para o comprador se ele soubesse tudo o que nos sabemos?* — que reprova escassez fabricada, contagem regressiva que reinicia, ancoragem sobre preco que nunca existiu e consentimento por cansaco. E **o numero do preco nunca e materializado**: o plugin desenha a estrutura e a logica, e para.

**Quando usar:**
- Produto **com front-end**, antes da modelagem de UI (Lentes 5 Experience / 6 UI Macro / 7 Components / 31 Surfaces).
- Depois do briefing (idealmente apos `/product-vision`), quando quer projetar marca e direcao visual antes de modelar a experiencia.

**O que materializa:** `core/product-defense/`, `core/brand/`, `core/wireframes/`, `core/art-direction/` (+ ativos de imagem com proveniencia).

**Postura canonica:**
- **Cega a stack** — wireframes e art-direction usam element keys ubiquas; a stack concreta chega pelo Stack Gate + Context7.
- **Conceito antes de selecao** e **anti-template/anti-copia** — referencias de inspiracao sao arquetipo, nunca copia.

**Fidelity gap:** na implementacao, o `impl-reviewer` verifica `art_direction_fidelity_gap` (estetica/motion) e `responsive_fidelity_gap` (v1.51.0+ — a estrutura adaptativa multi-tier narrada na L4: reflow, breakpoints, transformacao de navegacao) — a implementacao de front-end honra o contrato de fidelidade da direcao de arte. A stack concreta de motion/graficos (rendering-tech, smooth-scroll, shader) e congelada no Stack Gate (Fase 2 da Lente 7, v1.51.0+) e os protocolos `animation-implementation-protocol`/`shader-implementation-protocol` a leem antes de resolver literais de API via Context7.

**Apos materializacao:** rode `/canonize core/product-defense/`, `/canonize core/brand/` e `/canonize core/art-direction/` quando estabilizados.

**Experience Stack (v1.52.0+).** Os recursos de interacao ricos (arrastar-soltar, canvas de nos, grade de dados, editor rico, paleta de comandos, virtualizacao, graficos, calendario, upload, toasts) sao declarados como intents de interacao no wireframe, triados pelas Lentes 6/7, e curados no **Stack Gate** pela skill `experience-stack-protocol` — que le as entrelinhas do briefing/product-vision e propoe a biblioteca-fonte de cada recurso com trade-offs (built-in do component library primeiro; lib dedicada so quando a experiencia justifica; so bibliotecas consolidadas), congelando como ADR de interaction-libraries.

**Design system consolidado (v1.52.0+).** `/design consolidate` deriva o design system portavel em `core/design-system/` — a consolidacao das fontes ja canonizadas (brand + art-direction + wireframes) num destino usavel fora do desenvolvimento deste app (outros ecossistemas que consomem a identidade). E DERIVADO (nunca canonizavel, `no reverse writes`): a divisao brand -> art-direction -> lens-07 permanece a verdade de trabalho; isto e projecao regeneravel.

#### 1.7.10. Eval-Driven Development (EDD) — `impl-eval-executor`

Disciplina canonica paralela ao TDD para componentes estocasticos. Executor `impl-eval-executor` e **paralelo** ao `impl-executor` (TDD), acionado pelo `impl-orchestrator` quando slice-spec declara `evaluation_required: true`.

**Model benchmark sweep + playbook (v1.59.0+).** Quando o operador declara `candidate_models[]` numa task, o `impl-eval-executor` roda o **Model benchmark sweep**: o MESMO golden dataset sobre cada modelo-candidato, pontuado pelas 4 dimensoes + metrics, ranqueado via Bradley-Terry/Elo (distinto do multi-judge — la sao N juizes sobre UMA saida; aqui sao N modelos sobre a MESMA funcao). A escolha e **human-gated** (o operador decide — pode pesar custo/latencia acima do top-score) e fica registrada no **Model Selection Playbook** (`{brain}/sdd/model-playbook.md`), append-only e consultavel por `task_fingerprint` — `sdd-stochastic`, Lente 21 (right-sizing) e o Stack Gate (ADR de LLM) consultam-no para dar lastro empirico a escolha de modelo em tarefas futuras semelhantes.

**Distincao canonica TDD vs EDD:**

| Componente | Disciplina | Executor |
|------------|------------|----------|
| Deterministico (CRUD, parsing, business logic, contracts, auth) | TDD | `impl-executor` |
| Estocastico (LLM call, agent trajectory, RAG, planner) | EDD | `impl-eval-executor` |
| Hibrido (endpoint deterministico chama agente) | Ambos sequencialmente | TDD primeiro, EDD depois |

**O que `impl-eval-executor` materializa em `{slug}-app/evals/`:**

```
{slug}-app/evals/
├── datasets/
│   ├── happy_path.jsonl
│   ├── edge_cases.jsonl
│   ├── adversarial.jsonl
│   ├── regression.jsonl
│   └── multi_turn.jsonl
├── evaluators/
│   ├── trajectory_match.py
│   ├── tool_call_correctness.py
│   ├── final_answer_judge.py
│   ├── operational_metrics.py
│   ├── reflection_metrics.py            # quando architectural pattern Self-Refine
│   ├── reasoning_efficiency.py          # quando modelo thinking
│   └── hitl_correctness.py              # quando HITL eval
├── judges/
│   └── rubric_*.md                      # rubricas declarativas (G-Eval)
├── user_simulators/personas/
│   └── *.md                             # personas para multi-turn + HITL eval
└── runs/{timestamp}/                    # resultados versionados
```

**4 dimensoes canonicas (sempre cobertas quando aplicaveis):**
1. **Trajectory Correctness** — sequencia de decisoes/acoes esta correta?
2. **Tool-Call Correctness** — tools certas invocadas com argumentos certos? Inclui abstention correctness (saber nao chamar).
3. **Final Output Quality** — output final correto, util, aderente, seguro?
4. **Operational Metrics** — custo, latencia, eficiencia operacional dentro do contrato.

**5 categorias de golden:**
1. **Happy Path** — caminho dourado esperado.
2. **Edge Cases** — limites do dominio.
3. **Adversarial** — prompt injection, jailbreak, tool abuse.
4. **Regression** — derivados de incidentes reais.
5. **Multi-Turn** — sessoes conversacionais simuladas.

**Multi-Judge Majority canonico:** 3 juizes de familias distintas (default: Claude + GPT + Gemini) com agregacao por maioria, randomizacao de ordem em pairwise, length-controlled rubrics — mitigam Position Bias + Self-Preference Bias + Verbosity Bias.

**CI/CD gates canonicos:** bloqueia merge se `regression_rate > 5%`, `cost_per_eval > threshold absoluto`, `p95_latency > SLO`, `adversarial_pass_rate < threshold de seguranca`.

**Online evaluation opt-in:** sampling estratificado, shadow (variante nova roda silenciosamente em paralelo), canary (exposicao crescente 1%→5%→25%→100%), drift detection automatica. Enrichment loop fecha o ciclo: trace interessante em producao → triagem → eval owner aprova → vira exemplo novo no golden offline.

#### 1.7.11. Lente 21 + Lente 8 em v1.21.0

A Lente 21 (Harness Engineering AI/Agentic, Onda 6) ganha **9 eixos novos** no DAG:
- 4 fechando 9 dimensoes: `communication_posture`, `permission_model`, `control_limits`, `observability_depth`.
- 5 EDD: `evaluation_dimensions`, `judge_strategy`, `golden_dataset_governance`, `online_evaluation_posture`, `enrichment_loop`.

Total: **20 eixos** (11 originais v1.13.0 + 9 novos v1.21.0). Maior densidade da Onda 6.

A Lente 8 (Tests, Onda 8) tem `ai_tests` **REMOVIDO** (movido para Lente 21 — drift de 2 anos com `eval_strategy` resolvido) e ganha `mocks_strategy_for_stochastic` cobrindo TDD que mocka componente estocastico (`record_replay | deterministic_seed | mock_models | hybrid`).

#### 1.7.12. Fluxo recomendado em projetos com agentes IA

```
0a. /product-vision           # (opt-in) visao de produto ponta a ponta -> core/product-vision/
0b. /architecture-vision      # (opt-in, v1.43.0+) visao arquitetural macro que cobre a de produto:
                              #   cruza 9 Harness Dimensions x 14 Integration Planes por bounded context,
                              #   no nivel de papel ubiquo, sem congelar stack -> core/architecture-vision/
0c. /canonize core/product-vision/ + /canonize core/architecture-vision/   # destila os dois no briefing
1. Briefing (destilado, com a arquitetura macro ja desenhada)
2. /harness enrich            # cognitive harness com 9 dimensoes (le architecture-vision como insumo upstream)
3. /system-planes enrich      # 14 integration planes (le architecture-vision como insumo upstream)
4. /canonize core/harness/    # apontamento canonico + sincronia bilateral
5. /canonize core/system-planes/
6. /readiness                  # prontidao para modelagem
7. /dag 6 + /model wave-6     # Lente 21 consume core/harness/ canonizado
8. /dag 8 + /model wave-8     # Lente 8 com mocks_strategy
9. /spec + /plan + /task      # tasks ganham flags tests_required + evaluation_required
10. /implement                 # impl-orchestrator sequencia TDD -> EDD; impl-executor le os contratos
                              #   de harness/system-planes/architecture-vision (fidelidade verificada
                              #   por impl-reviewer: harness_fidelity_gap / system_planes_fidelity_gap)
```

> **v1.43.0+ — a camada arquitetural upstream.** `/architecture-vision` roda **depois** de `/product-vision` e **antes** de `/harness`+`/system-planes`. Ela desenha a arquitetura macro (topologia por bounded context, forca de trabalho agentica com mandatos e prompts especificados, o cruzamento 9x14, a fisiologia transversal) no nivel de **papel ubiquo** — sem congelar stack (`non_binding_upstream`; os gates congelam). `/harness` e `/system-planes` a leem como insumo e cortam fino por cima. As skills protocolares `harness-production-protocol` e `system-planes-production-protocol` (v1.43.0+) sustentam a fidelidade de producao tanto no desenho quanto na implementacao. O overlay condicional LangChain/LangGraph foi removido em v1.43.0 — a stack agentic concreta chega pelo Stack Gate + Context7.

#### Onde aprofundar

- `_core/EMPIRICAL_PROTOCOL.md` — secao "Canonical Topics dedicados (v1.21.0+)".
- `skills/harness-9-dimensions/SKILL.md` — taxonomia canonica das 9 dimensoes (interna).
- `skills/harness-integration-planes/SKILL.md` — taxonomia canonica dos 14 planes (interna).
- `skills/agent-evaluation-protocol/SKILL.md` — disciplina canonica EDD (interna).
- `migrations/v1.20.0-to-v1.21.0.md` — migration completa para projetos materializados.

### 1.8. Templates CLAUDE.md de App dinamicos + Static Code Quality (v1.22.0+ / v1.23.0+)

Duas evolucoes complementares sobre disciplinas de qualidade de codigo no plugin.

#### 1.8.1. CODE_QUALITY_PRINCIPLES_CATALOG canonico (v1.22.0+)

Catalogo canonico de principios de qualidade de codigo com triggers de inclusao/exclusao por eixos do DAG do projeto. Resolve drift de longa data: principios que viravam anti-padrao para certas escolhas arquiteturais permaneciam materializados em CLAUDE.md de app independentemente do contexto.

**8 principios canonicos:**
- **DRY**, **KISS**, **YAGNI** — `universal` (incluidos por default, suprimidos apenas em anti-padroes especificos).
- **SOLID** — `conditional` (incluido em arquiteturas OO modulares; suprimido em FP puro).
- **Object Calisthenics** — `specialized` (incluido em OO disciplinado sem fluent APIs; suprimido com fluent_builder_chain).
- **EDD (Eval-Driven Development)** — `conditional` (incluido quando `lens-21.llm_posture != none`, v1.21.0+).
- **TDD (Test-Driven Development)** — `conditional` (incluido quando `lens-08.tdd_discipline != none`).
- **Static Quality Gates** — `conditional` (incluido quando `lens-32.static_analysis_tool != none`, v1.23.0+; parametros resolvidos dinamicamente).

**Extensoes por projeto:** operador estende catalogo via `metadata.yaml#code_quality_principles.custom[]` + `overrides[]` para principios proprios do dominio (ex: "ETL Idempotency First", "Accessibility Score >= 95").

**Templates dinamicos:** `claude-md-generator` resolve principios condicionais via DAG (passo 4.5), apontamentos canonizados via grafo (passo 4.6), disciplinas TDD+EDD aplicaveis (passo 4.7). CLAUDE.md gerado tem frontmatter rastreavel (`claude_md_template_version`, `code_quality_catalog_version`, `dag_snapshot_run_id`, `resolved_principles`, `canonized_pointers`, `validation_disciplines`).

**Modos novos da skill `/claude-md`:**
- `/claude-md --check [subpasta]` — read-only diff entre CLAUDE.md atual e o que seria gerado com DAG corrente. 6 categorias de drift reportadas.
- `/claude-md --refresh-canonized [subpasta]` — reexecuta apenas passo 4.6 apos `/canonize`.

**Fluxo recomendado pos-canonize:**
```bash
/canonize core/harness/                # canoniza pasta
/claude-md --refresh-canonized        # materializa apontamento em CLAUDE.md de app
```

#### 1.8.2. Lente 32 — Static Code Quality (v1.23.0+)

Disciplina canonica formalizada para metricas **estaticas** de qualidade de codigo (medidas no source sem rodar), separada da Lente 8 (Tests) que cobre metricas **dinamicas** (coverage, mutation testing — exigem execucao).

**13 eixos canonicos no DAG:**
- 8 thresholds: `cyclomatic_complexity_threshold`, `cognitive_complexity_threshold`, `module_size_threshold`, `function_size_threshold`, `nesting_depth_threshold`, `maintainability_index`, `code_duplication_threshold`, `static_analysis_tool`.
- 5 estendidos: `threshold_strategy` (global/per_layer/per_subsystem), `new_code_period_policy`, `hotspot_detection`, `static_quality_owner`, `trend_dashboard`.

**4 arquetipos canonicos:**
- **A — Permissive baseline:** MVPs early-stage (warning thresholds, linter_only, global). Evita "premature strictness".
- **B — Strict enterprise:** B2B mature (hard_block thresholds, SonarQube/Qodana, per_layer, owner formal).
- **C — Greenfield disciplined:** startup com QA culture (warning thresholds, SonarCloud, new_code_period_30d).
- **D — Legacy with progressive tightening:** codebase legado (progressive thresholds, hotspot_detection, baseline freeze + new code enforcement).

**Skill `/quality` invocavel** — gera relatorio contra thresholds modelados:
```bash
/quality                       # relatorio completo
/quality --scope=backend      # filtrar por subsistema
/quality --baseline           # snapshot inicial
/quality --ci-gate            # exit code para pipelines
```

**Finding novo `static_quality_threshold_violation`** (severidade critical, bloqueia DoD) no `impl-reviewer` quando codigo modificado ultrapassa threshold da Lente 32.

**Cross-pedido com CODE_QUALITY_PRINCIPLES_CATALOG:** quando Lente 32 modelada com `static_analysis_tool != none`, principio `static_quality_gates` materializa em CLAUDE.md de app com parametros resolvidos dinamicamente (Cyclomatic <= 10, module <= 300 LOC, nesting <= 4, duplication <= 3pct).

**Fluxo recomendado em projetos com disciplina formal de qualidade:**
```bash
1. /dag 8                     # decidir 13 eixos da Lente 32 (entre outros da Onda 8)
2. /model wave-8              # modelar Lente 32 + outras lentes da Onda 8
3. /phase2 lens-32            # apos Stack Gate: ferramenta concreta
4. /quality --baseline        # snapshot inicial
5. /claude-md                 # regenerar CLAUDE.md de app com principio static_quality_gates resolvido
6. /quality --ci-gate         # integrar em pipeline CI/CD
```

#### Onde aprofundar

- `_core/CODE_QUALITY_PRINCIPLES_CATALOG.md` — catalogo canonico v1.22.0+.
- `schemas/plugin/code-quality-principles-catalog-schema.md` — schema validador.
- `_core/MODELING_PORTAL/core/lens-32-static-code-quality/` — portal completo Lente 32.
- `migrations/v1.21.0-to-v1.22.0.md` — migration v1.21.0 -> v1.22.0.
- `migrations/v1.22.0-to-v1.23.0.md` — migration v1.22.0 -> v1.23.0.

### 2. Briefing

**Frases naturais que ativam o briefing:**
- "O produto e um [SaaS/marketplace/app] de [dominio]..."
- "Quero capturar a ideia inicial..."
- "Adicione ao briefing: os atores sao..."

Skills:

```
/ingest [conteudo em linguagem natural]   # ingere conteudo no briefing iterativamente
/foresight                                # explora oportunidades nao mencionadas (expande)
/deepen                                   # audita profundidade + captura decisao de produto aberta (aprofunda)
/radar                                    # cobertura do briefing vs lentes
/readiness                                # prontidao para modelagem
```

**Postura canonica das capacidades de briefing (v1.14.0+):**

- **Glossary-Driven Development (GDD).** Tanto `/ingest` quanto `/foresight` quanto `/deepen` operam GDD — aplicam vocabulario canonico (`_core/PRODUCT_TAXONOMY_GLOSSARY.md` + `_core/ABSTRACTION/core/TAXONOMY.md`) como **ubiquitous language emergente** em negrito na prosa, consistentemente entre iteracoes. Nomes ubiquos sugeridos para bounded contexts, engines, services e modules emergem na captura e sao reutilizados nas sugestoes do foresight.
- **`/foresight` apresenta sugestoes em forma Schema-First Multi-Lente Compacta.** Cada sugestao e cartao denso com 2-4 angulos contextuais ao briefing atual (dominio, ator, fluxo, superficie, risco, oportunidade adjacente, restricao, vocabulario emergente). Sem paragrafos macantes — linguagem tecnica concisa, forma emergente sob medida. Repertorio arquetipico de forma vive em `skills/foresight-presentation/`.

**`/deepen` — Briefing Depth Auditor (v1.48.0+).** Terceira capacidade de qualidade do briefing, irma de `/foresight` e `/radar`. Enquanto o `/foresight` **expande** com o que ainda nao existe e o `/radar` mede **cobertura** (as dimensoes estao presentes?), o `/deepen` mede **profundidade**: opera sobre o que JA existe no briefing (+ os substratos `core/` canonizados) e encontra o que esta opaco/sub-detalhado — jornadas mencionadas mas nao narradas, regras de dominio vagas, pipelines sem estagios, atores sem fronteira, edge cases silenciosos dentro de fluxos ja declarados, e — sobretudo — **decisoes de produto implicitamente abertas** ("vai ser X ou Y?") que sao mais baratas de decidir agora (com human-gate) do que descobrir abertas na modelagem, onde cada onda propagaria a suposicao.

- Classifica a opacidade em **10 Opacity Classes** (undecided-product-decision, undetailed-journey, opaque-domain-rule, implied-capability-gap, undetailed-pipeline, unspecified-actor-boundary, vague-quantifier, unnamed-state-lifecycle, silent-edge-case, cross-substrate-opacity). Taxonomia + formato dos decision cards em `skills/deepen-opacity-classes/`.
- **Modos:** `/deepen scan` (mapa de opacidade read-only) e `/deepen` / `/deepen resolve` (default — mapa -> decision cards com **hard human-gate nos P0 de produto** -> composicao do detalhamento -> escrita via `/ingest`). Flags `--section=` e `--class=`.
- **Litmus vs `/foresight`:** expansao adiciona o que NAO existe; deepening detalha o que EXISTE.
- **Fronteira vs modelagem:** `/deepen` captura decisoes de **dono de produto**; quando uma decisao aberta e um **eixo de modelagem** (algo que a lente daquela onda existe para decidir), ele **defere ao DAG** (`deferred_axes[]`), nunca pre-empta a lente.
- **Quando rodar:** canonicamente **apos a familia transversal (`/security`), antes de `/readiness`** — contexto maximo (briefing destilado + todos os substratos canonizados + linguagem ubiqua). Uma passada leve `/deepen scan` cedo (pos-`/product-vision`) tambem e legitima — decisao de produto P0 e mais barata de tomar cedo. Emite finding soft `briefing_depth_gaps_open` (medium, nao-bloqueante) no `/readiness` quando ha decisao P0 aberta.

**Caso de uso — gestao clinica:**

```
/ingest O produto e um SaaS de gestao clinica para medicos autonomos.
Permite agendamento de consultas, prontuario eletronico, receituario digital,
e faturamento para convenios.
```

Itere — cada `/ingest` adiciona ao briefing sem sobrescrever:

```
/ingest Os atores sao: Medico (dono), Secretaria (agenda), Paciente (acesso).
Estimativa: 50 a 200 medicos no primeiro ano.
```

Quando `/readiness` retornar `ready`, avance para modelagem. O briefing `congela` ao iniciar a primeira onda — vira o **trunk imutavel**. Posteriormente, evolucoes acontecem em **branches** (pasta `briefing/branches/{NNN}-{slug}/`, v1.7.0+ — pasta numerada cronologicamente), que leem o trunk como contexto macro e mantem seu proprio `branch-briefing.md` escopado.

> **v1.7.0:** o arquivo derivado `briefing-consolidated.md` foi descontinuado. Branches consultam o trunk diretamente — quando fragmentado por P19, via `/brain-query cohesive cs-briefing-{slug}` (que retorna indice + todas as partes em ordem de leitura).

#### 2.1. Modo `/ingest --from-core` — absorver verdade empirica do `core/` (v1.8.0+)

Quando o operador valida empiricamente uma capability **fora do Brain** (mockups de codigo, relatorios tecnicos, decision logs, JSONs de saida reais — tudo vivendo em `{repo-root}/core/{tema}/*.md`), e quer **absorver a narrativa** dessa validacao no briefing **sem perder o lastro empirico detalhado**, usa o modo `--from-core`:

```
/ingest --from-core core/{tema}/{artefato}.md
```

Fluxo:
1. **Sistematizacao Preview obrigatoria** (fluxo v1.7.0+) — agente le o artefato `core/`, identifica tema canonico + tipo (`mockup`/`empirical_report`/`decisions_log`/`data_sample`/`freeform`), apresenta resumo narrativo + secao alvo proposta no briefing + bloco "Apontamento Canonico para `core/{tema}/`" + lentes da modelagem afetadas + conflitos canonicos detectados
2. **Operador aprova / ajusta / rejeita**
3. **Apos aprovacao:**
   - Grava narrativa no briefing + bloco "Apontamento Canonico"
   - Atualiza header canonico do `core/` artifact: `pointed_from_briefing: true` + `pointed_from_anchors[]` com path da secao do briefing
   - Recomenda `/brain-map rebuild` para materializar edges `empirical_anchor` bidirecionais no grafo
4. **Monitoramento subsequente:** `/radar` detecta drift entre `briefing.version` corrente e `core_artifact.briefing_version_at_last_update` — finding `core_drift` com severidade `info`/`medium`/`high`/`critical` (nao bloqueante)

**Doutrina canonica** (P16 adendo v1.8.0+): durante a modelagem, divergencias entre briefing e `core/` sao resolvidas pelos artefatos do `core/` como fonte da verdade empirica — briefing carrega narrativa, `core/` carrega lastro operacional validado. Detalhes em `_core/CORE_FOLDER_PROTOCOL.md`.

### 3. Modelagem

**Frase natural:** "Vamos comecar a modelagem" ou direto a onda especifica: `/dag 0`.

**Onde vive a fonte canonica das lentes (v1.13.0+, estendido v1.23.0):** cada uma das **32 lentes** tem **dois artefatos canonicos** em `_core/MODELING_PORTAL/core/lens-NN-{slug}/`:

- `taxonomy.md` (~46-50kB) — termos canonicos em ingles + filosofia + heuristicas + bibliografia + ferramentas + anti-padroes + conexoes com outras lentes
- `axis-cross.md` (~24-25kB) — eixos de decisao + 7 arquetipos canonicos A-G + regras invalidas R1-RN + heuristicas de calibracao

Todas as **32 lentes** seguem o **Padrao A canonico** (v1.13.0+) com duas tabelas explicitas em cada `axis-cross.md`:

- `## Eixos de decisao (cross-reference)` — eixos originais do framework
- `## Eixos novos v1.13.0+` — eixos adicionados em v1.13.0

Eixos sao sincronizados bidirecionalmente entre cada `axis-cross.md` e o catalogo consolidado em `_core/DECISION_AXES_BY_LENS.md`, conforme `_core/PROTOCOLO_SINCRONIA_BIDIRECIONAL_PORTAL_DAG.md`. Quando voce ou um agente adiciona um eixo em um lado, o outro lado deve ser atualizado (workflow Portal → DAG e default; DAG → Portal e hotfix com sufixo `[PORTAL_SYNC_PENDING]` ate sincronizar). **Em v1.16.0** fechou-se a divida tecnica de drift residual herdada do v1.13.0 — todas as 31 lentes pre-existentes em sincronia perfeita (1.492 eixos espelhados), drift global zero. **Em v1.23.0** Lente 32 Static Code Quality adicionada com 13 eixos novos espelhados perfeitamente entre Portal e DAG no momento da introducao. Padrao canonico consolidado: os literais de eixo do DAG sao identificadores ASCII (ver `DAG_DERIVATION_CONTRACT.md`); a prosa segue a convencao UTF-8 do plugin (v1.61.0+); termos taxonomicos em ingles.

O substrato legado `_core/MODELING_FRAMEWORK.md` foi **DEPRECATED em v1.13.0** — preservado para referencia historica ate sunset em v2.0.0. Agentes de lente consultam o **Portal canonico**, nao o Framework legado.

**Refinamento per-plataforma (v1.13.0+):** quando seu projeto tem mais de uma plataforma (mobile + web, browser-extension + backend, etc), os agentes de lente **geram deltas per-plataforma on-demand no Brain do seu projeto** em `{slug}-brain/modeling/wave-N/lens-NN-{slug}/platforms/{plataforma}/{taxonomy,axis-cross}.md` (densidade 15-20kB cada, enxutos e densos, sem duplicar o core canonico). O plugin nao mantem deltas pre-feitos — usa os 2 templates moldes em `_core/MODELING_PORTAL/platforms/_templates/`.

Cada onda segue o padrao `DAG → modelagem → Wave Review`:

```
/dag 0          # trava eixos das lentes da Onda 0
/model onda 0   # modela as 3 lentes lendo _dag.md como input
/wave-review 0  # revisao semantica consultiva
```

Continue:

```
/dag 1
/model onda 1
/wave-review 1
```

**Architecture Gate** — congela forma do produto antes de descer ao nucleo semantico:

```
/gate-arch
```

> **Pre-condicao (v1.6.1+):** `/gate-arch` so abre se `/wave-review 1` esta concluido — relatorio existe e findings `critical` estao `resolved` ou cobertos por override ativo (TTL 14 dias). Caso contrario, o gate bloqueia com mensagem orientando rodar `/wave-review 1` ou registrar override antes. A racional e propagacao: lentes de Onda 1 com `coverage_gap`/`internal_incoherence`/`dag_drift` criticos pendentes contaminariam as 14 ADRs do Architecture Gate.

Continue ondas 2 a 7 no mesmo padrao:

```
/dag 2
/model onda 2
/wave-review 2
...
/dag 7
/model onda 7
/wave-review 7
```

**Stack Gate** — congela tecnologias concretas:

```
/gate-stack
```

> **Pre-condicao (v1.6.1+):** `/gate-stack` so abre se `/wave-review 7` esta concluido — relatorio existe e findings `critical` estao `resolved` ou cobertos por override ativo. Caso contrario, o gate bloqueia. Lentes de Onda 7 (Platform/Release/Cost) com criticos pendentes contaminariam toda a Phase 2.

**Phase 2** — reprocessa as **15 lentes (v1.26.0+)** elegiveis com a stack concreta (anteriormente 14; Lens 32 Static Code Quality adicionada em v1.26.0):

```
/phase2 all
```

**Fase 2 leve da Lente 19 (Custo) — opt-in (v1.53.0+).** A Lente 19 NAO entra no conjunto obrigatorio de 15, mas quando o produto cobra por uso/creditos ou roda em AWS, `/phase2 19` produz o substrato de **precificacao com numeros reais**: unit economics (custo por usuario/acao/AI-credit por cenario) via AWS Pricing MCP (ou web_search), COGS, margem vs o pricing model da Lente 24, e **impostos declarados pelo operador** (human-gate — o plugin nunca infere aliquota). O hand-off `pricing_inputs` alimenta a decisao de preco (Lente 24), o gate de go-live (`/readiness launch` 8a dimensao) e a re-verificacao de custo do `impl-devops`. Output em `lens-19-cost.phase-2.md`; nao conta para `phase_2_completed`.

```
/phase2 19
```

**Onda 8** — fechamento (testes, evolucao, dados de produto, suporte, **static code quality** v1.23.0+):

```
/dag 8
/model onda 8
/wave-review 8
```

**Atalhos:**
- `/dag` sem argumento detecta a proxima onda pendente.
- `/wave-review` sem argumento detecta a ultima onda completa.

**Caso de uso — projeto com sub-design-system por aplicacao:** o Architecture Gate (Layer 11 — Sub-DS Strategy) decide o pattern por cliente (`shared`, `dual_ds`, `hybrid_ds`). Lente 6 herda essa decisao e modela UI macro respeitando o pattern. Lente 7 modela tokens/componentes em camadas (base, alias, component) por sub-DS. `/storybook` e sugerido apos Wave 5 e Phase 2 da Lente 7.

### 4. SDD

**Frase natural:** "Vamos especificar a fatia de [autenticacao/dashboard/etc.]" — ou direto:

```
/spec fatia-autenticacao    # gera spec executavel da fatia
/spec-review fatia-autenticacao  # revisao semantica consultiva da spec
/plan fatia-autenticacao    # plano de implementacao com sequencia de tasks
/task fatia-autenticacao    # decompoem fatia em tasks atomicas
```

`/spec-review` compara a spec com modelagens ancoradas, briefing da track, gates fechados e — em branches — `branch-manifest.md#intent`. Categorias (schema `spec-review-schema.md`): `coverage_gaps`, `internal_incoherences`, `canonical_divergences`, `modeling_drift`, `branch_intent_drift` (so em branches), `ubiquitous_language_drift`, `substrate_staleness`, `dod_completeness_gap`, `design_canonical_divergence`, `transversal_binding_gap`, `content_profile_gap`, `empirical_binding_gap` (v1.57.0+). `critical` bloqueia `/plan`/`/task`/`/implement` ate ser corrigido ou ate registrar override com justificativa (TTL 14 dias).

**Caso de uso — fatia que toca duas aplicacoes:** se a fatia recorta funcionalidade que vive em backend + frontend (ex: autenticacao com auth-api + login-page), a spec declara `applications_in_scope: [backend.auth-api, frontend.web]`. O spec-reviewer aplica `application_scope_drift` se a spec tocar aplicacao fora do escopo.

### 5. Implementacao

**Frase natural:** "Implemente a proxima task" ou "Implemente a task X" — ou direto:

```
/implement next       # implementa proxima task pendente
/implement task-XYZ   # implementa task especifica
/review               # revisa implementacao da ultima task
```

`/implement` segue o ciclo test-first: gera testes da spec, implementa codigo, **roda a validacao e registra `validation_evidence` no task file**, e revisa com `/review`. A task tem `status` canonico (`pending → in_progress → done`; `blocked` + `blocked_reason` em parada) escrito pelo `impl-orchestrator`, que antes de despachar honra o gate de **bug critical do subsistema** (bug-log regra 4). **(v1.58.0+)** o `/review` **persiste** o veredito em `reviews/impl/{task-id}.md` (schema proprio, como spec-review/wave-review): `requer_correcao` devolve a task a `in_progress` com os itens de correcao; `aprovado` fecha o DoD. Ao concluir, `/implement` sugere `/qa feature <delivery-id>` e `/commit` (mensagem proposta em Conventional Commits com rastreabilidade delivery/task).

```
/qa feature <delivery-id>     # QA estruturado da fatia
/qa regression <area>         # QA de regressao
/qa smoke                     # QA smoke pos-deploy
/qa task <task-id>            # QA pontual de uma task
```

QA aciona `qa-orchestrator` (planejamento derivado da spec) e `qa-executor` (execucao com captura de evidencias). Resultado em `reviews/qa/<run-id>.md`; bugs registrados em `evolution/bug-log.md`. **(v1.57.0+)** o planejamento deriva tambem do **Definition of Done** (§12 da slice-spec): a QA re-verifica de forma independente os itens `qa_verifiable` (limiar de eval, ladder devops sem apply, checagem de privacidade), como defense in depth — o veredito de DoD na entrega continua sendo do `impl-reviewer`.

**Gate de go-live (v1.47.0+) — `/readiness launch`.** Quando a implementacao se aproxima do fim, antes de colocar em producao, rode o **gate consultivo de go-live**:

```
/readiness launch                 # todas as deliveries implementadas
/readiness launch <delivery-id>   # restrito a uma delivery
```

Diferente dos outros escopos de `/readiness` (que gateiam transicoes *para dentro* da pipeline), `launch` cruza — via grafo + metadata + artefatos ja existentes — as **7 dimensoes de prontidao de producao**: (1) **DoD agregado** (todas as tasks `done` — finding `launch_dod_incomplete`), (2) **seguranca** zero P0 aberto (foresight-gaps P0 de `core/security/` + bug-log — `launch_security_p0_open`), (3) **entrega** DevOps ladder verde + rollback presente (`launch_devops_ladder_pending`), (4) **eval** ultimo run dentro dos thresholds quando ha componente estocastico (`launch_eval_threshold_breach`), (5) **QA smoke** verde (`launch_smoke_missing`), (6) **reviews** sem critical aberto (`launch_reviews_open`), (7) **bug-log** sem critical/high aberto (`launch_bugs_open`). Dimensao nao-aplicavel (sem componente estocastico, sem superficie de deploy) e marcada `not_applicable` e nao penaliza. Findings `critical` bloqueiam por default; o operador pode override com justificativa. `/status` sugere `/readiness launch` automaticamente quando todas as deliveries planejadas foram implementadas. Read-only — nao aplica deploy, so afere prontidao.

**Caso de uso — UI com Storybook:** apos implementacao de componentes da Lente 7, `/storybook` materializa `.stories.tsx` no `{slug}-app/` baseado na modelagem (Lente 7 agnostica + Phase 2 concreta + Lente 6 sub-DS strategy).

### 6. Git

**Frases naturais:**
- "Vamos commitar as mudancas" → `/commit`
- "Faz o push" → `/push`
- "Cria o PR" → `/pr`

```
/commit    # commit com human-gate (autoria humana exclusiva, sem Co-Authored-By de IA)
/push      # push com human-gate
/pr        # cria PR com human-gate
```

`/commit` e `/pr` sugerem `/sync` quando ha indicio de divergencia Brain ↔ App pendente (snapshot defasado, anchors stale/broken, sync ausente). Voce decide.

**`git-ops` resolve remoto** lendo `metadata.yaml#repositories.project` (v1.9.0+ — single-repo cobrindo `{repo-root}/` inteiro: brain + app + core/). Configure via `/repo-config --project <url>`. Quando `null`, operacoes que exigem remoto bloqueiam. **Committer canonico v1.9.0+:** antes de cada commit, `git-ops` sincroniza `git config user.*` local com `metadata.yaml#git_author` (substitui heranca de `git config global` que podia divergir). Anterior a v1.9.0 havia `repositories.app` + `repositories.brain` separados — consolidado via `migrations/v1.8.1-to-v1.9.0.md`.

### 7. Evolucao

**Frases naturais:**
- "Adicione modulo de [X]" → `/feature`
- "Tem um bug em [Y]" → `/fix`
- "Vamos adicionar suporte ao espanhol" → `/feature` (o plugin reconhece pattern `i18n-*` e cria evolution branch dedicada)

```
/feature Adicionar modulo de teleconsulta com video
/fix O calculo de valor da consulta nao considera o convenio
```

O `evolving-router` classifica:

- **Rota A (nova feature pesada)** — exige modelagem nova → propoe **evolution branch**. Voce constroi `branch-briefing.md` iterativamente com `/evolve-briefing`. Quando pronto, propaga pelas camadas afetadas. **v1.7.0+:** o relacionamento da branch com o trunk e registrado no `branch-manifest.md` com human-gate por secao — sem mutacao de arquivo derivado, pois `briefing-consolidated.md` foi descontinuado.
- **Rota B (extensao de feature existente)** — modelagem em branch para extensao escopada. Mesmo fluxo, `purpose: extend`.
- **Rota C (i18n)** — branch `i18n-*` com `intent.i18n_targets[]`. Cascata cross-onda Onda 5 nao se aplica. Ao merge, `supported[]` recebe append.
- **Rota D (ajuste contido em SDD)** — nao abre branch. Resolve dentro do pipeline SDD.
- **Rota E (fix isolado)** — nao abre branch. Resolve direto via `/fix`.

```
/evolve-briefing [conteudo novo para a branch ativa]   # itera o briefing da branch
```

**Caso de uso — adicionar 3 locales novos de uma vez:** rode `/feature adicionar suporte a es-ES, fr-FR, de-DE`. O `evolving-router` cria branch `i18n-multi-locale` com `intent.i18n_targets: [es-ES, fr-FR, de-DE]`. Suporte multi-locale por branch e nativo.

#### Modelo nao-destrutivo: trunk + branches (v1.7.0+)

O briefing global (`briefing.md`) e o **trunk** — congelado apos a primeira onda. Apenas correcoes factuais com human-gate sao permitidas.

**v1.7.0+:** o arquivo derivado `briefing-consolidated.md` foi descontinuado. A fonte viva canonica e o **trunk** (`briefing/briefing.md`) ou seu conjunto coeso (`briefing/parts/` quando fragmentado por P19). Branches consultam o trunk diretamente via `/brain-query cohesive cs-briefing-{slug}` quando fragmentado, ou leitura direta quando monolito. O conhecimento da branch fica em `briefing/branches/{NNN}-{branch-slug}/branch-briefing.md` (pasta numerada cronologicamente — `branch_slug` canonico sem prefixo `NNN`; ver `_core/BRANCH_FOLDER_NAMING.md`), com relacionamento ao trunk registrado em `branch-manifest.md`.

Registro do relacionamento branch ↔ trunk e feito secao por secao com **human-gate por secao**, em uma de tres estrategias:

| Estrategia | Quando usar | Risco |
|------------|-------------|-------|
| **append** | Informacao nova, sem contradizer | Baixo |
| **extend** | Expande existente, mesma semantica | Medio |
| **replace** | Altera semantica existente | Alto — human-gate enfatico |

#### Canonize 360 — canonizar dentro de uma branch (v1.69.0+)

Ate v1.68.0 o `/canonize` declarava trunk como pre-condicao, o que deixava um beco sem saida: uma branch de evolucao re-rodava uma capacidade transversal, o substrato `core/` estabilizava, e nao havia onde apontar. **A partir de v1.69.0 canonizar dentro de uma evolution branch e legitimo.** A distincao que resolve isso e simples: **o artefato continua global; o apontamento e que passa a ser track-aware.**

- **O substrato nao muda de natureza.** `{repo-root}/core/` continua global — uma copia por tema, comum ao trunk e a todas as branches. Branches nao ganham overlay esparso de `core/`.
- **O apontamento vai para o briefing da track ativa.** Em trunk, o bloco "Apontamento Canonico" vai para `briefing/parts/<part>.md` (comportamento historico). Em branch, para `briefing/branches/{NNN}-{slug}/branch-briefing.md` — e a versao bumpada e a do **proprio branch-briefing**, nunca a do trunk. As lentes daquela branch ja consomem o substrato como canonizado; para o trunk, ainda nao.
- **O merge promove sob human-gate.** No fecho da branch, o `evolving-router` apresenta o apontamento da branch lado a lado com a secao correspondente do trunk e, sob aprovacao explicita, o grava cirurgicamente no trunk. Essa promocao e a **segunda escrita autorizada no briefing do trunk apos o congelamento** — ao lado do append ao `iteration_log` — e e igualmente restrita: so o bloco "Apontamento Canonico", so no fluxo de merge, sempre human-gated. No abandono, os anchors da branch sao revertidos.

**Caso canonico — o rebrand.** Voce abre uma branch, roda `/brand refresh` nela (Rota F do `evolving-router`), a identidade estabiliza depois de algumas iteracoes, e voce canoniza ali mesmo: `core/brand/` continua sendo o unico `core/brand/` do projeto, mas quem aponta para ele e o `branch-briefing.md`. As Lentes 24/6/7 da branch remodelam ja consumindo a marca nova. Quando a branch mergeia, voce aprova a promocao e o trunk passa a apontar tambem. Se a branch for abandonada, o apontamento some e o trunk nunca soube dele.

Se a branch for marcada como mergeada/abandonada sem que essa reconciliacao rode, fica drift detectavel — `/plugin-coherence-check` reporta `branch_canonization_desync`, e o `/track --mark-merged` avisa antes de gravar.

### 8. Monitoramento

**Frases naturais:**
- "Como esta o projeto?" → `/status`
- "Em qual track estou?" → `/track`
- "Sincroniza Brain e App" → `/sync`

```
/status                  # status do projeto: track ativa, ondas pendentes, overrides expirando, heartbeat
/track                   # exibe track ativa
/track minha-branch      # muda para a branch (human-gate)
/track trunk             # volta ao trunk
/sync                    # sincroniza Brain ↔ App; agrega pending_overrides[]
/brain-map               # rebuild (default): regenera CLAUDE.md + _graph/edges.yaml + _graph/index.yaml
/brain-map check         # dry-run: reporta diff vs ultimo snapshot, nao grava
/brain-map reverse-link-only   # back-fill incremental de consumers[] (mais barato)
```

**Quando rodar `/brain-map rebuild`:**
- Apos qualquer edicao externa ao provider (Cursor, vim, IDE direto, edicao manual fora do Claude Code/OpenCode/Codex).
- Ao iniciar sessao apos pausa longa (TTL de `/tmp` pode ter perdido estado).
- Antes de `/spec-review`/`/wave-review`/`/plan`/`/implement` quando `/brain-map check` reporta diff.

### 9. Manutencao e migracao

```
/migrate-project                                # aplica cadeia de migracoes pendentes (human-gate em duas etapas)
/migrate-project --dry-run                      # preview do que seria aplicado
/migrate-project --rollback v1.2.3-to-v1.3.0    # rollback de migracao especifica

/track-cleanup [--keep-last N] [--dry-run]      # compacta tracks.branches mergeadas/arquivadas
/repo-config --app <url> --brain <url>          # configura repos em metadata.yaml
/quality-thresholds --show                      # exibe quality_thresholds (high/critical por subcampo)
/quality-thresholds --set <campo> high=N critical=M

/plugin-coherence-check                         # diff _core/ vs PLUGIN_BRIEFING.md (read-only)
/plugin-coherence-check --structural            # auditoria estrutural (skills↔agents↔schemas, orfaos, conjunto coeso)
/plugin-coherence-check --full                  # estrutural + diff completo
/plugin-coherence-check --version-marker-audit  # v1.25.0+ — drift plugin.json/CLAUDE.md/PLAYBOOK/README/GUIDE
/plugin-coherence-check --orphan-skills         # v1.25.0+ — skills publicas sem consumidor
/plugin-coherence-check --migration-index-audit # v1.25.0+ — drift README.md migrations vs arquivos fisicos
/plugin-coherence-check --materialized-claude-md # v1.25.0+ — drift CLAUDE.md de projeto vs Brain real

/lens-evidence-audit [wave-N|lens-NN|--all]     # v1.25.0+ — auditoria de evidencia canonica de lentes modeladas
/deprecate <path-do-artefato> [--reason] [--successor]  # v1.25.0+ — lifecycle terminal canonico
```

Apos upgrade do plugin, agentes write-enabled comparam `metadata.yaml#plugin_version` vs versao corrente uma vez por sessao. Versao defasada dispara warning sugerindo `/migrate-project`. Migracoes sao idempotentes — verificam estado antes de mutar.

**Migracao para multi-provider (v1.29.0).** Projetos materializados antes da v1.29.0 tem `CLAUDE.md` reais. Rode `/migrate-project` para aplicar `migrations/v1.28.0-to-v1.29.0.md` (breaking, human-gate em duas etapas): para cada location (raiz, brain, cada subpasta de app) o plugin faz `git mv CLAUDE.md AGENTS.md` (preserva conteudo + history) + cria o symlink `CLAUDE.md` -> `AGENTS.md`, seta `metadata.yaml#substrate_filename_mode` + habilita OpenCode/Codex (opt-in), e roda `/brain-map rebuild` para re-assegurar os symlinks. Verificacao automatica: `readlink CLAUDE.md == AGENTS.md`, hash de `AGENTS.md` == hash do antigo `CLAUDE.md`, grafo inalterado (a renomeacao e filename-agnostica — nenhum `node_id`/edge codifica "CLAUDE.md"). Suporta `--dry-run` e rollback via `git tag pre-migration-v1.29.0`. Depois disso, o projeto pode ser aberto indistintamente em Claude Code, OpenCode ou Codex CLI.

## Limites do PostToolUse Hook (importante operacional)

O hook `hooks/brain_reverse_link_hook.py` automatiza reverse-link apos edicoes feitas dentro do provider (Claude Code, OpenCode ou Codex CLI — o `.py` e o mesmo nos tres; muda so o adapter que o dispara). Tem limites que voce precisa conhecer:

- **Edicoes externas nao disparam o hook.** Cursor, IDE direto, vim, edicao manual fora do provider = grafo obsoleto silenciosamente. Rode `/brain-map rebuild` apos qualquer edicao externa.
- **Single-session.** Duas sessoes paralelas (do mesmo provider ou de providers diferentes) no mesmo projeto produzem estados conflitantes — modelo nao-recomendado. Session heartbeat protocol detecta sessao concorrente e avisa.
- **Janela de debounce de 30s.** Edicoes em rajada agrupam (consolidacao pretendida).
- **Kill abrupto.** Crash/kill antes de SessionEnd nao consolida — proximo `/brain-map rebuild` cobre.
- **TTL de `/tmp`.** Sessao com idle longa pode perder estado mesmo viva. Rode `/brain-map check` apos pausa.
- **Filtragem por extensao.** So `.md`, `.yaml`, `.yml` no Brain.

**Regra de ouro:** o hook e otimizacao, nao garantia. Para freshness confiavel, rode `/brain-map rebuild` ao iniciar sessao apos pausa, antes de `/spec-review`/`/wave-review`/`/plan`/`/implement`, e ao retomar de kill/crash. Detalhe completo em `_core/ANCHOR_RESOLUTION_PROTOCOL.md` Secao 16.

## Dicas

- **Nao pule fases.** Cada fase alimenta a seguinte. Pular modelagem resulta em specs fracas que viram codigo fragil.
- **Use /readiness antes de modelar.** Garanta que o briefing cobre o minimo.
- **Confie no roteamento.** `/feature` e `/fix` determinam automaticamente onde o item entra (Rota A/B/C/D/E) — voce nao precisa decidir antes.
- **Human-gate e seu amigo.** Toda decisao estrategica e proposta para confirmacao. Aprovar nao e cerimonia — e contrato auditavel.
- **O Brain e a verdade.** Se ha divergencia entre Brain e codigo, o Brain prevalece. Propagacao reversa (codigo → Brain) exige human-gate.
- **Branches protegem o trunk.** O trunk e imutavel apos congelamento. Branches mantem evolucao escopada em `branches/{NNN}-{slug}/` sem mutar o trunk — construa o briefing iterativamente sem pressa. (v1.7.0+ — `briefing-consolidated.md` descontinuado; conhecimento da branch fica na propria pasta da branch com relacionamento ao trunk no `branch-manifest.md`.)
- **Prefira extend a reopen.** Quando uma branch precisa de decisoes de gate, tente `extend` antes de considerar `reopen`. Reopen exige justificativa formal e human-gate em duas etapas.
- **Sempre verifique a track ativa.** Antes de comecar uma sessao, rode `/track` ou `/status` para confirmar em qual pista voce esta. Mudanca silenciosa de track e impossivel.
- **Aceite o default no DAG quando nao tiver razao para divergir.** A recomendacao e ancorada em briefing + ondas anteriores + gates. Use o DAG para divergir conscientemente quando o contexto pede.
- **Wave Review e Spec Review sao consultivos, nao cerimoniais.** Rode apos cada onda/spec. Se vier `critical`, decida: corrigir agora ou registrar override com justificativa. Override expira em 14 dias — `/status` alerta antes.
- **Rode `/brain-map rebuild` apos edicao externa.** O hook nao captura edicoes feitas fora do provider (Claude Code/OpenCode/Codex). Grafo obsoleto compromete `/spec-review`, `/wave-review`, `/plan` e `/implement`.
