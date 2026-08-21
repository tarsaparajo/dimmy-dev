---
description: "Status do projeto na pipeline. Mostra fase atual, ondas concluidas, gates passados, specs e tasks pendentes, lacunas criticas."
argument-hint: ""
non_user_invocable: false
protocol_skill_role: public_invocable
allowed-tools: [Read, Glob, Grep]
---

# /status — Status do Projeto na Pipeline

## Contexto

O usuario quer ver o estado atual do projeto na pipeline do Dimmy Dev.

## Argumentos

- Sem argumento: status da **track ativa** (default).
- `--all-tracks`: status de todas as tracks (trunk + cada branch registrada em `metadata.tracks.branches`).

## Instrucoes

1. Resolver o contexto do projeto lendo `metadata.yaml`.
1.1. **Deteccao de Edicao Externa (v1.4.1+).** Apos ler `metadata.yaml`, verificar `last_external_edit_detected_at`:
   - Se ausente ou `null`: prosseguir.
   - Se presente e `(now - timestamp) < 24h`: emitir warning canonico exatamente como `_core/BRAIN_ROOT_RESOLUTION.md` §4.4 prescreve:
     ```
     [!] Edicao externa detectada no Brain em {timestamp}.

     O grafo materializado pode estar defasado em relacao a edges semanticas
     introduzidas/removidas externamente. Findings de revisao podem ser stale.

     Recomendacao: rodar `/brain-map rebuild` antes de prosseguir, ou aceitar
     leitura informativa marcando o report com `stale_run_id: true` no relatorio.

     Prosseguir? (s/N)
     ```
   - Se presente e `(now - timestamp) >= 24h`: tratar como expirada (informativo, sem warning bloqueante).
   - Cachear `external_edit_warned: true` na sessao para evitar repetir o warning na mesma execucao.
2. Ler `active_track` do metadata. Se ausente: auto-migrar para `{ type: trunk, set_at: <agora>, set_by: status-skill, prior_track: null }` e avisar:
   > "active_track ausente em metadata legado. Auto-migrei para trunk."
3. Ler `tracks` do metadata (v0.12.0+). Se ausente: auto-migrar — copiar campos de progresso pre-existentes (qualquer combinacao de `pipeline_status.*`, `current_phase`, `current_wave`, `gates_completed`, `phase_2_completed` no root) para `tracks.trunk.<campo>`. Inicializar `tracks.branches: {}` vazio. Inicializar `tracks.trunk.last_activity_at` com `<agora>`. Avisar:
   > "tracks ausente em metadata legado. Auto-migrei progresso para tracks.trunk."
4. Ler frontmatter do briefing global (`briefing/briefing.md`) para `active_branches[]`. (v1.7.0+ — `briefing-consolidated.md` descontinuado; fonte unica e o trunk.)
5. Resolver track-alvo do relatorio:
   - Sem argumento: `tracks[<active_track resolvida>]` (default).
   - `--all-tracks`: iterar sobre `tracks.trunk` + cada entrada em `tracks.branches`.
6. Para cada track-alvo, coletar:
   - **Identificacao:** trunk ou branch (slug). Se branch: `base_track`, `base_at_run`, `created_at`.
   - **Fase atual:** valor de `tracks[<id>].current_phase`.
   - **Ondas concluidas:** `tracks[<id>].waves_completed[]`.
   - **DAGs concluidos:** `tracks[<id>].dag_completed[]`.
   - **Gates passados:** `tracks[<id>].gates_completed`. Trunk: `passed | null`. Branch: `inherited | extend | reopen | null`.
   - **Fase 2:** `tracks[<id>].phase_2_completed`. Trunk: `boolean`. Branch: `inherited | true | false`.
   - **SDD:** `tracks[<id>].sdd_progress` (deliveries spec/planned/implemented).
   - **(v1.141.0+) Decisoes transversais:** `_graph/index.yaml#transversal_decision_index` — *"N decisoes transversais declaradas, M citadas por alguma fatia, K dispensadas com razao"*, mais os `uncited` **nomeados**. **Nao bloqueia e nao entra no score:** o corpus que originou a medicao mostrou que **ID ausente nao e decisao perdida** — de 12 casos amostrados, 6 tinham a substancia presente e so o identificador ausente. O numero informa onde olhar; ele nao afirma perda.
   - **(v1.144.0+) Cobertura de superficie:** `_graph/index.yaml#surface_coverage_index` — *"o inventario tem N paginas, M foram reivindicadas por alguma fatia, K nao tem dono"*, com as `unclaimed` **nomeadas**, mais as fatias em `slices_surface_unanchored` (declararam `frontend_required: true` e nao abriram nenhuma das cinco lentes de superficie). **Nao bloqueia e nao entra no score** — o gate por fatia e o `surface_lens_unanchored` (`high`, spec-reviewer §5.11.2); aqui e a visao de corpus. **Quando `universe_source` vier `null`, exibir literalmente "nao medido — sem inventario de paginas canonizado nem catalogo de superficies na Lente 31", NUNCA `0 de 0`**: um zero de instrumento e indistinguivel de um zero de saude, e o relatorio que os confunde e pior que o silencio. Quando `universe_source` for `lens_31_surfaces`, o denominador esta em ROTAS e `claimed` vem `null` — exibir o denominador e dizer que o numerador nao e mensuravel por esta rota.
   - **(v1.153.0+) Cobertura por lente:** `_graph/index.yaml#lens_coverage_index` — *"as fatias tocaram N classes; para cada lente que as governa como `primary`, quantas fatias a abriram?"*. Exibir as lentes com `anchored_by: 0` e `slices_touching > 0` **NOMEADAS**, com a classe que as convoca: sao exatamente as que o `lens_territory_gap` vai cobrar. **Nao bloqueia e nao entra no score** — aqui e a visao de corpus; o gate por fatia e o `lens_territory_gap` (spec-reviewer §5.11.3). **Tres regras de exibicao, e as tres separam medir de nao medir:** (1) `governs_source: null` -> exibir literalmente *"nao medido — mapa de territorio do plugin nao lido"*, nunca `0 de 32`; (2) `slices_with_touches: 0` -> *"nao medido — nenhuma fatia declarou `touches[]`"*, sugerindo aprovar o `territory_map` do projeto; (3) **`slices_touching: 0` NAO e `null`** — zero significa *medi e nenhuma fatia toca a classe desta lente*, e exibi-lo como "nao medido" apagaria a unica informacao que ele carrega. O `corpus_size` acompanha sempre, como o total independente contra o qual conferir se a varredura rodou.
   - **`implements` (v1.159.0):** a resposta de *"que codigo materializa cada fatia?"* — contar `edges_by_type[implements]` por spec e exibir `N fatias com fonte de codigo declarada / M fatias done`. Zero com fatias done e sinal de produtor nao rodado (o passo 7 do impl-executor), nunca de saude.
   - **Nudge do mapa desligado (v1.158.0+):** quando ha fatias em `sdd/` e `governs_source` esta presente mas o `territory_map` nunca foi aprovado (`gate_approved_at: null` ou bloco ausente no substrato), exibir uma linha `info`: *"o lens_coverage_index esta com denominador desligado — a proposta do mapa vive no sdd-substrate §2.1 e a aprovacao e sua; aprovar liga a medicao e o gate de territorio"*. A guarda mais recente do plugin nao roda em projeto nenhum ate alguem aprovar um mapa, e um instrumento desligado sem aviso e indistinguivel de um que nao existe.
   - **Last activity:** `tracks[<id>].last_activity_at`.
7. Coletar metricas auxiliares (read do filesystem, nao da metadata):
   - Bugs abertos por severidade (de `evolution/bug-log.md`).
   - Reviews pendentes (ondas completas sem `_review.md` na track).
   - **(v1.58.0+)** Ultimo veredito de impl-review por delivery (de `reviews/impl/{task-id}.md`): deliveries com veredito `requer_correcao`/`requer_atualizacao_spec` aberto.
   - **(v1.58.0+)** Ultimo eval-report por delivery estocastica (de `reviews/evals/`): `verdict` + se dentro dos thresholds.
   - **(v1.58.0+)** Roadmap (`roadmap/roadmap.md`): itens do Horizonte Curto + Decisoes Pendentes abertas. **(v1.64.0+)** Estas secoes agora carregam tambem **deferrals de origem de implementacao** — itens de `task.implementation_record.deferred_work[]` (incl. `wiring_deferred` do impl-devops) que o `impl-orchestrator` propaga no fecho da task, nao so o roteamento de evolucao. Exibir esses itens para que wiring/edge-cases/integracoes conscientemente adiados durante a execucao fiquem visiveis (com a task/slice de origem quando anotada).
7.0.1. **Pending overrides com TTL (v1.4.2+, fechamento contratual de Override TTL).** Ler `metadata.yaml#pending_overrides[]` se existir (campo agregado por `/sync`):
   - Se ausente ou vazio: campo `pending_overrides: []` no relatorio.
   - Para cada override:
     - Calcular `days_until_expiry = (expires_at - now) / 86400`.
     - Se `days_until_expiry < 0`: status `expired` (sera re-emergido na proxima review).
     - Se `0 <= days_until_expiry < 3`: status `expiring_soon` (alerta visivel).
     - Caso contrario: status `active`.
   - Exibir contagem por status no relatorio.
   - **Alerta enfatico para `expiring_soon`:** para cada override expirando em <3 dias, emitir linha:
     ```
     [!] Override expira em {days_until_expiry}d ({expires_at}):
         finding_id: {finding_id}
         categoria: {category} ({severity})
         path: {review_path}
         justificativa original: {rationale_summary}

     Acoes:
       - Resolver o gap original e remover o override.
       - Re-justificar via /wave-review ou /spec-review com OVERRIDE: <nova justificativa> (extends_override).
         Limite: 3 renovacoes consecutivas.
     ```
   - **Alerta para `expired`:** lembrar usuario que finding sera re-emergido no proximo review:
     ```
     [!] Override expirado em {expires_at}: finding {finding_id} sera re-emergido no proximo /{wave-review|spec-review}.
     ```

7.2. **`outstanding_obligations` — o agregador que cobra (v1.79.0+).** O passo 7.0.1 agrega **so overrides de review**. Tudo o mais que fica em aberto vive espalhado e **nenhuma superficie o soma** — divida em aberto que ninguem conta e divida que cresce. Agregar, numa secao unica do relatorio:

   - **`implementation_record.deferred_work[]` sem fecho no roadmap** — item adiado cujo `suggested_trigger` ja passou, ou que nao aparece em `{brain}/roadmap/roadmap.md`. **A divida diferida CRESCE enquanto esta diferida** (fatias posteriores acrescentam itens ao mesmo dono) e atualizar a contagem nao e tarefa de ninguem.
   - **Overrides expirados** — de `tracks[].overrides[]` (gate) e de `pending_overrides[]` (review). **Expirado nao e inexistente:** o override deixou de cobrir e o finding voltou a valer, mas nada avisa.
   - **`finding_unabsorbed`** (v1.76.0) em aberto nos relatorios de wave-review.
   - **`wave_counter_drift`** (v1.84.0) no aviso do ultimo `/brain-map rebuild` — onda declarada em `tracks.trunk.waves_completed[]` **sem nenhuma lente no disco**. O unico escritor documentado daquela lista **adiciona**; nenhum caminho de reabertura de onda a decrementa, entao uma onda remodelada continua declarada como concluida. **Warning-only no motor** (nao bloqueia rebuild nem `/dag`): quem cobra e este agregador. Reportar a onda e sugerir conferir o disco antes de confiar no numero.
   - **Atestacoes que SELAM obrigacao (v1.92.0+)** — `dod_evidence[]` com `attestation_kind: human_ack` **e** `seals_obligation: true` cujo `settled_by` continua `null`. Um `human_ack` tem dois usos que pareciam um so: o item **inerentemente** de julgamento humano (nada e devido) e o item que **seria mecanizavel** e cujo verificador ainda nao existe — este segundo e uma **promessa**, e promessas nao registradas evaporam. A task fecha `done`, a atestacao fica no artefato, e o item volta a ser atestado a mao na fatia seguinte, **indistinguivel do caso legitimo**. Exibir com o **payload** (`what`/`owner`/`trigger`), porque uma obrigacao sem o que ela exige nao e cobravel.
   - **Gaps P0-foresight abertos** em substratos `core/` canonizados.
   - **Dono inexistente:** item cujo dono declarado (`origin`, `owner_phase`, "lens-NN — Onda X, DIFERIDA") aponta para artefato/onda que **nao existe no disco** — detectavel por `Glob`, e sinal de que a divida foi atribuida a um endereco vazio.

   Exibir contagem + os **mais antigos** primeiro. Um item que envelhece sem dono e o caso que o agregador existe para tornar visivel.

7.3. **Premissas expiradas — consultivo (v1.93.0+).** Um achado devolvido a uma fase upstream carrega `suggested_actions[].owner_phase`: a fase que deveria absorve-lo. **Ninguem lia esse campo de volta.** Quando a fase-dona **executa** depois da devolucao — a onda foi remodelada, o gate reabriu, o briefing bumpou —, o achado passa a estar num de dois estados, e **nada os distingue**: ou ele foi absorvido em silencio (e continua marcado como aberto, inflando a divida), ou ele **atravessou** a execucao da propria fase que deveria resolve-lo (e a devolucao falhou, sem que nada avisasse).

    Exibir, **consultivo e nunca bloqueante**: *"N achados devolvidos cuja fase-dona ja executou desde a devolucao"*, com o achado, a fase e a data de execucao. **A pergunta que o item faz e ao operador, nao ao mecanismo** — so ele sabe qual dos dois estados e o caso.

    Compoe com `finding_unabsorbed` (v1.81.0), que cobre o lado **estatico** (o achado continua aberto no relatorio); este cobre o lado **temporal** (a janela de absorcao ja passou). Um achado pode estar em ambos, e ai a leitura muda: nao e "ainda nao absorveram", e "ja tiveram a chance".

7.0.5. **Estado v1.9.0+ do projeto (single-repo + committer canonico + AGENTS.md vivo; CLAUDE.md e symlink) — v1.9.1+:**

Coletar e exibir:

- **`metadata.yaml#plugin_version`** vs versao corrente do plugin (`.claude-plugin/plugin.json#version`):
  - Match: ok
  - Defasado: emitir alerta orientando `/migrate-project`
- **`metadata.yaml#repositories.project`** configurado (nao null)?
  - Configurado: comparar com `cd {repo-root} && git remote get-url origin` (se existir). Se divergem: warn nao-bloqueante.
  - Null: alertar que operacoes Git que exigem remoto (push/PR) bloqueiam ate `/repo-config --project <url>`.
  - **Caso legado v1.8.x:** se metadata ainda tem `repositories.app` ou `repositories.brain`, alertar enfaticamente: "Layout legado detectado — projeto precisa migrar para v1.9.0+ via `/migrate-project`."
- **Committer canonico (v1.9.0+)** — comparar `metadata.yaml#git_author.{name,email}` com `cd {repo-root} && git config user.{name,email}`:
  - Match: ok
  - Divergem: alertar (nao bloquear) que proximo `/commit` ou `/push` ira auto-corrigir local config.
- **`{repo-root}/AGENTS.md` (v1.9.0+ vivo; substrato real, CLAUDE.md e symlink)** — verificar existencia:
  - Presente: extrair `**Plugin:** vX.Y.Z` e `**Briefing atual:** vX.Y.Z` do header. Comparar com `metadata.yaml#plugin_version` e `briefing.version` reais.
    - Match: ok (AGENTS.md sincronizado pelo curator; CLAUDE.md symlink)
    - Divergem: alertar e sugerir `/brain-map rebuild` para re-invocar curator.
  - Ausente: alertar que `{repo-root}/AGENTS.md` (com CLAUDE.md symlink) deveria existir em projetos v1.8.0+ — sugerir regerar a partir do template.
- **Familia transversal do briefing (v1.47.0+)** — para cada capacidade transversal, derivar o estado a partir do grafo (`node_index` por `canonical_topic` + `pointed_from_briefing`) e da existencia da pasta `core/{tema}/`: **ausente** (nao materializada) | **materializado** (pasta existe, modo list) | **enriquecido** (modo enrich, foresight aplicado) | **canonizado** (apontado no briefing via `/canonize`, `pointed_from_briefing: true`). Exibir uma linha por capacidade, espelhando a linha do grupo de Design:
    ```
    Familia transversal (briefing):
      /product-vision       {ausente|materializado|enriquecido|canonizado}  (core/product-vision/, topic product_vision)
      /architecture-vision  {ausente|materializado|enriquecido|canonizado}  (core/architecture-vision/, topic architecture_vision)
      /harness              {ausente|materializado|enriquecido|canonizado}  (core/harness/, topic harness_design)
      /system-planes        {ausente|materializado|enriquecido|canonizado}  (core/system-planes/, topic system_planes)
      /data-vision          {ausente|materializado|enriquecido|canonizado}  (core/data-vision/, topic data_vision) (v1.46.0+)
      /devops               {ausente|materializado|enriquecido|canonizado}  (core/devops/, topic devops_architecture)
      /compliance           {ausente|materializado|enriquecido|canonizado}  (core/compliance/, topic compliance) (v1.68.0+)
      /security             {ausente|materializado|enriquecido|canonizado}  (core/security/, topic security)
    Ordem canonica: /product-vision -> /architecture-vision -> /harness -> /system-planes -> /data-vision -> /devops -> /compliance -> /security
    ```
  Capacidade nao-aplicavel ao arquetipo do projeto (ex.: /harness sem componente agentico) e marcada `n/a` em vez de `ausente` (nao e lacuna). Este bloco e informativo — nao bloqueia nem penaliza; as recomendacoes soft vivem em `/readiness briefing`.
- **Profundidade do briefing (v1.48.0+)** — ler o frontmatter `depth_audit` do briefing da track ativa:
  - Ausente: `Profundidade (/deepen): nao-auditada` (informativo — nao e lacuna se o briefing e trivial).
  - Presente: exibir `Profundidade (/deepen): auditada em {last_run_at} | P0 aberto: {open_p0} | total aberto: {open_total} | eixos deferidos ao DAG: {len(deferred_axes)}`. Se `open_p0 > 0`, marcar enfatico — ha decisao de produto aberta que a modelagem propagaria como suposicao (sugerir `/deepen resolve`).
- **Drift `core_drift_index` ativo (v1.8.0+)** — ler `{slug}-brain/_graph/index.yaml#core_drift_index[]`:
   - **`core_drift_summary` (v1.159.0):** o rollup POR TEMA (pior severidade + magnitude lider) em UMA linha por tema atrasado — o bloco existia desde a v1.103.0 com 129 linhas de motor e ZERO leitores (a unica instrucao de leitura vivia numa migracao, dirigida a um humano com grep).
  - Vazio: ok (zero drift)
  - Nao-vazio: contar por severidade **e por track** (v1.71.0+ — cada entrada carrega `track`/`branch_slug` derivados por-anchor desde v1.69.0; um mesmo `core/{tema}/` pode aparecer duas vezes, uma por pista, com versoes correntes diferentes) e exibir resumo:
    ```
    Drift Brain x core/: {N total} entradas ({N} trunk, {N} branch)
    Design (3 suites, v1.150.0+): {resumo de /design status, uma linha por suite, cada uma contra o SEU roster}
      /branding : {N elegiveis, M materializadas, K not_applicable com razao}  — a marca FORA do produto
      /uiux     : {N elegiveis, M materializadas, K not_applicable com razao}  — a marca DENTRO do produto
      /content  : {N pecas no inventario, M escritas, K waived com razao}      — tudo que e escrito
    (Reportar SEMPRE contra o roster declarado, nunca so o que existe: um status que lista os
     artefatos encontrados mede o proprio conjunto, da 100% em qualquer estado, e nao informa nada.
     `not_applicable` exige RAZAO — pulada sem razao e indistinguivel de esquecida.)
      critical: {N}  high: {N}  medium: {N}  info: {N}
      por branch: {slug}: {N}  ...        # so quando ha entradas com track: branch
    Acao sugerida: rodar /radar para detalhes ou /canonize para absorver delta.
    ```
  - A severidade e **puramente version-based** (v1.71.0+): o campo emitido e `drift_magnitude` (unico, textual — ex.: `"1 minor + 2 patches behind"`); **nao ha** `drift_magnitude_days` nem escalada por tempo. Nao exibir idade em dias como se viesse do snapshot.

7.1. **Estado de heartbeat de sessao (v1.4.1+, fechamento contratual de SESSION_HEARTBEAT_PROTOCOL §8).** Ler `{brain}/_graph/.session-heartbeat.yaml` se existir:
   - Se ausente: campo `heartbeat: null` no relatorio (nao ha sessao registrada — primeiro uso do projeto ou pre-v1.3.1).
   - Se presente: extrair `current_session.session_id`, `current_session.last_heartbeat_at`, `current_session.last_agent` via regex (padrao em `hooks/brain_reverse_link_hook.py` linhas 107-118):
     - `^session_id:\s*(.+)$`
     - `^last_heartbeat_at:\s*(.+)$`
     - `^last_agent:\s*(.+)$`
   - Calcular idade: `now - last_heartbeat_at`.
   - Decisao:
     - Se `idade < 5 min` E `session_id != session_id_atual`: emitir warning critico de **concorrencia ativa**:
       ```
       [!] Sessao concorrente ativa detectada
           session_id: {hb.session_id}
           last_agent: {hb.last_agent}
           idade do heartbeat: {idade_em_segundos}s

       Outra sessao do plugin Dimmy Dev esta operando neste Brain.
       Operacoes simultaneas no mesmo projeto podem produzir conflitos de
       merge no grafo materializado e em modelagens.

       Recomendacao: aguardar a sessao concorrente terminar, ou coordenar
       explicitamente as edicoes.
       ```
     - Se `idade >= 5 min` E `idade < 30 min`: tratar como **sessao anterior expirada** (informativo).
     - Se `idade >= 30 min`: timeout — registrar como `expired` no relatorio (sem warning).
8. Apresentar resumo visual da track ativa por default:
   ```
   Projeto: {project_slug}

   Track ativa: {type} {(branch_slug se branch)}
     Ativada em: {active_track.set_at}
     Anterior: {active_track.prior_track resumido ou "nenhum"}
     {se branch} Base: {base_track} no run {base_at_run}
     {se branch} Criada em: {created_at}
   Branches disponiveis (em metadata.tracks.branches): trunk (canonico), {slug-1}, {slug-2}, ...
   Para mudar track: /track <branch-slug>  ou  /track trunk
   Para ver todas as tracks: /status --all-tracks

   Fase atual ({tracks[<active>].current_phase}):

   Pipeline de Modelagem na track:
   [x] Onda 0 (3/3 lentes) — DAG: ok
   [x] Onda 1 (3/3 lentes) — DAG: ok
   [x] Architecture Gate ({tracks[<active>].gates_completed.architecture})
   [ ] Onda 2 — DAG: pendente (rode /dag 2)
   ...
   [tracks[<active>].gates_completed.stack] Stack Gate
   [tracks[<active>].phase_2_completed] Fase 2

   SDD:
   Esperadas: {sdd_progress.deliveries_expected ou "nao declarado (sem mapa)"} | Spec'd: {sdd_progress.deliveries_spec} | Planned: {sdd_progress.deliveries_planned} | Implemented: {sdd_progress.deliveries_implemented}
     (derivado no rebuild {run_id} de {data} — "passou quando escrito")
     Validacao mais antiga entre as tasks done: {validation_evidence.ran_at mais antigo}
     Tasks exibidas como blocked_upstream (derivado): {N}

   Bugs abertos: X (Y critical)
   Last activity: {tracks[<active>].last_activity_at}

   Heartbeat de sessao:
   {se heartbeat ausente:} (nenhum heartbeat registrado)
   {se heartbeat ativo da sessao atual:} ativo (last_heartbeat: {idade}s atras)
   {se heartbeat de outra sessao < 5min:} [!] CONCORRENCIA ATIVA — sessao {sid} ({idade}s atras)
   {se heartbeat expirado >= 5min:} sessao anterior expirada ({idade_minutos}min atras)

   Overrides pendentes (TTL 14 dias):
   {se nenhum:} (nenhum override ativo)
   {se >0:} ativos: {N} | expirando em <3 dias: {M} | expirados (sera re-emergido): {K}
   {para cada expiring_soon, listar linha enfatica conforme passo 7.0.1}
   ```
9. Se `--all-tracks`, apresentar uma secao por track no mesmo formato condensado (uma linha por progresso).
10. Se lacunas criticas existem, sinalizar.
11. Se onda corrente nao tem `_dag.md`, sugerir `/dag N`.
12. Se onda completa nao foi revisada, sugerir `/wave-review N`.
13. **(v1.47.0+) Sugestao de go-live.** **(v1.138.0+ — a condicao ganhou denominador.)** Quando a implementacao se aproxima do fim — `sdd_progress.deliveries_implemented >= sdd_progress.deliveries_planned` e `deliveries_planned > 0` **E `deliveries_expected` satisfeito**: com mapa, `deliveries_implemented >= deliveries_expected`; sem mapa (`deliveries_expected: null`), a sugestao sai **com a ressalva explicita** de que o total esperado nao foi declarado. *Ate a v1.137.0 a condicao comparava o numerador com ele mesmo — `deliveries_planned` conta os planos que EXISTEM, nunca os que a modelagem exige, e um projeto que recortou 3 fatias de uma modelagem que implicava 18 recebia "todas as deliveries planejadas implementadas"* —, OU `current_phase: implementing` com nenhuma task pendente nas deliveries em escopo — sugerir `/readiness launch` como next-step canonico: o gate consultivo de go-live que agrega DoD, seguranca P0, DevOps ladder, eval thresholds, QA smoke, reviews e bug-log antes de colocar em producao. Recomendado, nao bloqueante.

## Achados abertos: DUAS contagens, nunca uma (v1.98.0+)

O inventario de achados abertos e **sistematicamente inflado**, e o vies e sempre na direcao que **trava a entrega**.

Medido: **6 de 32** achados marcados `aberto` ja haviam sido fechados por trabalho posterior — e **4 deles eram `high`**. Isso nao e acaso: *o trabalho posterior prioriza `high`, entao a classe com maior probabilidade de estar falsamente aberta e exatamente a que mais pesa em qualquer gate.* Num projeto de nove ondas, **19%**; num de vinte, mais.

**O ponto onde deixa de ser cosmetico:** o `/readiness launch` bloqueia go-live por achado `critical` aberto. Um gate de producao medindo divida que **ja nao existe** ensina o operador a fazer override **por habito** — e o override por habito desativa o gate inteiro, inclusive para os achados reais.

**Reportar sempre dois numeros:**

> *"N achados marcados abertos, dos quais M nunca foram reconferidos desde que a fase-dona executou."*

**Nomear a incerteza e melhor que reportar um numero que se sabe errado.** Enquanto o passo de fechamento (v1.98.0) nao tiver rodado em todas as capacidades, o segundo numero e a leitura honesta do primeiro.

## Notas

- **Read-only sobre `tracks`.** Esta skill NAO atualiza `tracks` — apenas le. A unica excecao e a auto-migracao de metadata legado no passo 3 (write defensivo, com aviso).
- **Branch nao registrada em `tracks.branches`:** se `active_track.branch_slug` aponta para branch que esta em `briefing.active_branches[]` mas nao consta em `tracks.branches`, reportar inconsistencia e instruir o usuario a rodar `/track <slug>` para registrar.
