---
description: "Lastro ativo: exibe ou muda a track ativa do Brain (trunk ou branch). Toda escrita no Brain respeita active_track. Mudanca explicita com confirmacao humana."
argument-hint: "[trunk | <branch-slug>]"
non_user_invocable: false
protocol_skill_role: public_invocable
allowed-tools: [Read, Edit, Glob, Grep]
---

# /track — Lastro Ativo de Track

## Contexto

O usuario quer saber em qual track esta operando (trunk ou branch) ou quer mudar a track ativa antes de continuar trabalhando. Track ativa controla onde escrita no Brain incide. Em **v0.4.0+**, a resolucao e **multi-fase** (pista paralela esparsa em todas as fases):
- `type=trunk`: opera diretamente sobre `{brain}/<phase>/<relative-path>` (ex.: `briefing/briefing.md`, `modeling/wave-2/lens-01.md`, `gates/architecture/adr-001.md`, `sdd/deliveries/...`, `specs/...`).
- `type=branch` (v1.7.0+): opera sobre `{brain}/<phase>/branches/{NNN}-{branch_slug}/<relative-path>` em cada fase, onde `NNN` e o indice cronologico zero-padded da branch (ex.: `briefing/branches/001-add-pix/branch-briefing.md`). O `branch_slug` canonico (sem prefixo) e a identidade — o prefixo `NNN` e apenas convencao de filesystem. Ver `_core/BRANCH_FOLDER_NAMING.md`. Pista de branch e **esparsa**: so contem o que a branch tocou; leitura de artefato nao tocado faz fallback ao trunk.

> **Nota (v1.69.0+, Canonize 360).** Mudar a track ativa muda tambem **em qual briefing o `/canonize` grava o apontamento**: em trunk, o bloco "Apontamento Canonico" vai para `briefing/parts/<part>.md`; em branch, para `briefing/branches/{NNN}-{slug}/branch-briefing.md` (ou suas `parts/`). O **artefato** `core/{tema}/` e global nos dois casos — nao ha copia por branch, e branches nao ganham overlay esparso de `core/`. Canonizar em branch bumpa a versao do proprio `branch-briefing.md`, nunca a do trunk; a chegada ao trunk acontece so na promocao human-gated do merge (`evolving-router` §8.1bis). Contrato: `_core/ACTIVE_TRACK_RESOLUTION.md` §4.8.1.

## Convencao de paths (v1.7.0+)

Em toda referencia a `branches/{slug}/` ou `branches/{branch_slug}/` neste arquivo, interpretar como `branches/{NNN}-{slug}/` no filesystem real. Path resolution canonica: consultar `metadata.yaml#tracks.branches[{slug}].index` para construir `{NNN:03d}-{slug}`, ou fallback via glob `branches/*-{slug}/`.

Esta skill e o **unico** caminho de mudanca explicita. O `evolving-router` tambem altera `active_track` quando cria branch nova, mas isso e efeito automatico de criacao, nao mudanca avulsa.

## Argumentos

- Sem argumento: exibe o estado atual de `active_track` e a lista de branches disponiveis em `briefing.active_branches[]`.
- `trunk`: muda para trunk.
- `<branch-slug>`: muda para a branch correspondente. Slug deve existir em `briefing.active_branches[]`.
- `--mark-merged <branch-slug>` (v1.3.3+): marca a branch como mergeada. Define `tracks.branches[<slug>].merged: true` e `merged_at: <agora>`. Operacao manual usada quando merge foi feito fora do plugin (ex.: `git merge` direto pelo operador) e o `evolving-router` nao chegou a registrar. Aborta se branch ja `archived: true` ou se slug nao consta em `tracks.branches`.
- `--mark-archived <branch-slug>` (v1.3.3+): marca branch como abandonada/arquivada (sem merge). Define `archived: true` e `archived_at: <agora>`. Aborta se branch ja `merged: true`.

## Instrucoes

### 1. Resolver o contexto do projeto

Localizar `metadata.yaml` na pasta corrente do projeto (Brain). Se nao existir, informar que nao ha projeto Dimmy ativo nesta pasta e parar.

### 2. Carregar estado atual

Ler `metadata.yaml#active_track`. Se ausente: auto-migrar — definir `active_track: { type: trunk, set_at: <ISO-8601 agora>, set_by: track-skill, prior_track: null }` e avisar o usuario:
> "active_track ausente em metadata legado. Auto-migrei para trunk. Estado anterior nao registrado."

Ler `metadata.yaml#tracks` (v0.12.0+). Se ausente: auto-migrar conforme regra 7 do `schemas/project/metadata-schema.md` — mover qualquer campo de progresso pre-existente (`pipeline_status.*`, `current_phase`, `current_wave`, `gates_completed`, `phase_2_completed` no root) para `tracks.trunk.<campo>`. Inicializar `tracks.branches: {}` vazio. `tracks.trunk.last_activity_at = <agora>`. Avisar:
> "tracks ausente em metadata legado. Auto-migrei progresso para tracks.trunk."

Ler frontmatter do briefing global (`briefing/briefing.md`) para obter `active_branches[]`. (v1.7.0+ — `briefing-consolidated.md` descontinuado; fonte unica e o trunk.)

### 3. Modo exibicao (sem argumento)

Apresentar bloco:
```
Track ativa: {type} {(branch_slug se branch)}
Ativada em: {set_at}
Ativada por: {set_by}
Estado anterior: {prior_track resumido ou "nenhum"}

Progresso da track ativa (de metadata.tracks.<active>):
  Fase: {current_phase}
  Onda: {current_wave ou "—"}
  Ondas concluidas: {waves_completed}
  Gates: arch={gates_completed.architecture}, stack={gates_completed.stack}
  Fase 2: {phase_2_completed}
  SDD: spec={sdd_progress.deliveries_spec or 0} | planned={...} | impl={...}
  Last activity: {last_activity_at}

Branches disponiveis (em briefing.active_branches[]):
- trunk (canonico)
- <branch-slug-1> [type, status, registrada em tracks: yes|no]
- <branch-slug-2> [type, status, registrada em tracks: yes|no]
...

Para mudar: /track <branch-slug>  ou  /track trunk
Para ver progresso de todas: /status --all-tracks
```

### 3.bis Modo marcacao de ciclo de vida (`--mark-merged` ou `--mark-archived`) (v1.3.3+)

Estes modos NAO mudam `active_track` — apenas registram o estado terminal de uma branch existente em `tracks.branches[<slug>]`. Operam de forma idempotente sobre `metadata.yaml` e nao tocam no filesystem.

#### 3.bis.1 Validar argumento

- Slug obrigatorio. Sem slug: bloquear com mensagem "Slug obrigatorio. Uso: `/track --mark-merged <branch-slug>` ou `/track --mark-archived <branch-slug>`."
- Slug deve existir em `tracks.branches[<slug>]`. Se ausente: bloquear com mensagem listando branches registradas. Sugerir `/track <slug>` antes para registrar a branch.

#### 3.bis.2 Validar exclusividade dos flags

Carregar `tracks.branches[<slug>]`:
- Se `--mark-merged` e branch ja tem `archived: true`: bloquear com mensagem "Branch `<slug>` ja foi marcada como `archived` em `<archived_at>`. Estados merged e archived sao mutuamente exclusivos. Para corrigir, edite `metadata.yaml` manualmente."
- Se `--mark-archived` e branch ja tem `merged: true`: bloquear analogamente.
- Se `--mark-merged` e branch ja tem `merged: true`: idempotente — confirmar e parar com mensagem "Branch `<slug>` ja estava marcada como merged em `<merged_at>`. Nada a fazer."
- Se `--mark-archived` e branch ja tem `archived: true`: idempotente analogamente.

**Reconciliacoes detectivas antes de escrever `merged: true`** (avisam, nao bloqueiam): consolidacao de gates (v1.51.0+) e promocao da canonizacao (v1.69.0+). Ver "Politica de Cleanup de Branches" item 2.

#### 3.bis.3 Confirmar com human-gate

Apresentar:
```
Marcar branch como {merged|archived}:
  Slug: {slug}
  Acao: definir tracks.branches.{slug}.{merged|archived}: true
        e {merged_at|archived_at}: {ISO-8601 agora}

Implicacoes:
  - Branch sera filtrada por /track-cleanup como compactavel.
  - Branch nao sera removida de briefing.active_branches[] (operador faz manualmente se quiser).
  - Filesystem da branch nao e tocado — apenas o flag em metadata.

Confirmar? (s/N)
```

Se `N` ou vazio: parar sem alterar nada.

#### 3.bis.4 Persistir via Edit

Edit cirurgico em `tracks.branches[<slug>]`:
- `--mark-merged`: adicionar `merged: true` e `merged_at: <ISO-8601 agora>`. Manter outros campos intactos.
- `--mark-archived`: adicionar `archived: true` e `archived_at: <ISO-8601 agora>`.

Confirmar ao usuario:
```
Branch `<slug>` marcada como {merged|archived} em {timestamp}.
Compactacao opcional disponivel via /track-cleanup.
```

### 4. Modo mudanca (`trunk` ou `<branch-slug>`)

#### 4.1 Validar destino

- Se argumento e `trunk`: sempre valido.
- Se argumento e `<branch-slug>`: validar que slug consta em `active_branches[]` do briefing. Se nao consta: bloquear com mensagem listando branches disponiveis. Sugerir uso do `evolving-router` para criar branch nova.

Se destino e identico a track atual, informar e parar:
> "Ja estamos em <track>. Nada a fazer."

#### 4.1.1 Validar/inicializar registro de progresso da track-destino (v0.12.0+)

Verificar que `metadata.tracks[<destino>]` existe:
- Destino `trunk`: `tracks.trunk` deve existir (sempre existe apos auto-migracao do passo 2).
- Destino `<branch-slug>`: `tracks.branches[<branch-slug>]` deve existir.

**Se `tracks.branches[<branch-slug>]` ausente** (caso comum: branch criada em versao pre-0.12.0 ou criada por fluxo que nao registrou em `tracks.branches`):
1. Avisar o usuario: "Branch `<slug>` nao tem registro de progresso em `metadata.tracks.branches`. Inicializando agora a partir do filesystem."
2. **Auto-atribuir `index` (v1.7.0+):** `index = max_index + 1`, onde `max_index` e o maior `index` ja atribuido em `tracks.branches[]` (ou 0 se vazio). Garante monotonicidade cronologica. Ver `_core/BRANCH_FOLDER_NAMING.md`.
3. Derivar `current_phase` inspecionando o filesystem da branch (na ordem — primeiro match vence; path resolution via glob `branches/*-<slug>/` em cada fase):
   - `specs/branches/*-<slug>/` existe e nao vazio: `implementing` ou `sdd` (preferir `implementing` se `sdd/branches/*-<slug>/tasks/` tem tasks marcadas como concluidas; caso contrario `sdd`).
   - `sdd/branches/*-<slug>/deliveries/` existe e nao vazio: `sdd`.
   - `gates/branches/*-<slug>/stack/` existe e nao vazio: `modeling` (na fase pos-stack-gate).
   - `gates/branches/*-<slug>/architecture/` existe e nao vazio: `modeling`.
   - `modeling/branches/*-<slug>/wave-N/` existe e nao vazio: `modeling`. Maior `N` define `current_wave`.
   - Caso contrario (so existe `briefing/branches/*-<slug>/`): `briefing`.
3. Derivar `gates_completed` inspecionando `gates/branches/<slug>/`:
   - `architecture/_mode.md` declara `mode: extend` -> `extend`. `mode: reopen` -> `reopen`. Pasta vazia -> `inherited`.
   - `stack/_mode.md` analogamente.
   - Pasta `gates/branches/<slug>/{architecture|stack}/` ausente: `inherited` (branch nao tocou — herda canonico).
4. Derivar `waves_completed` inspecionando `modeling/branches/<slug>/wave-N/`: onda completa quando todas as lentes esperadas foram modeladas (ou listar como `dag_completed` se so `_dag.md` existe).
5. Derivar `sdd_progress` contando arquivos em `sdd/branches/<slug>/deliveries/`, `sdd/branches/<slug>/plans/`, e tasks concluidas em `sdd/branches/<slug>/tasks/`.
6. Inserir registro em `metadata.tracks.branches[<slug>]`:
   ```yaml
   tracks:
     branches:
       <slug>:
         index: <auto-atribuido>          # v1.7.0+ — proximo max_index + 1
         created_at: <ler de briefing/branches/*-<slug>/branch-manifest.md ou usar agora se ausente>
         base_track: trunk
         base_at_run: <null>             # nao recuperavel a posteriori — manter null
         current_phase: <derivado>
         current_wave: <derivado ou null>
         waves_completed: [<derivado>]
         dag_completed: [<derivado>]
         gates_completed: { architecture: <derivado>, stack: <derivado> }
         phase_2_completed: <true se phase-2 detectado, inherited caso contrario>
         sdd_progress: <derivado ou null>
         last_activity_at: <agora>
   ```
7. Avisar usuario do registro inicializado e do `current_phase` derivado.

**Se `tracks.branches[<branch-slug>]` ja existe:** prosseguir sem alteracoes.

#### 4.1.2 Warning detectivo de trabalho em curso (v0.12.4+)

Antes de apresentar o human-gate, varrer indicadores de trabalho **em curso** na track atual. O plugin opera single-session e nao tem lock — trocar de track no meio de uma task ou de uma onda nao revisada deixa ancoras potencialmente `stale` silenciosamente. O warning e **detectivo, nao bloqueante**: registra o risco, recomenda acao corretiva, e prossegue se o usuario confirmar.

Indicadores a coletar (todos via Glob/Grep, sem ler conteudo completo):

1. **Tasks `in_progress`** na track atual:
   - Trunk: glob `sdd/tasks/**/*.md` -> grep frontmatter `status: in_progress`.
   - Branch: glob `sdd/branches/<atual.branch_slug>/tasks/**/*.md` -> grep `status: in_progress` (esparsa: ausente conta como zero).
2. **Wave-review pendente** na track atual:
   - Trunk: para cada `N` em `tracks.trunk.waves_completed[]`, verificar existencia de `reviews/wave-N/_review.md`. Onda concluida sem review pareado = pendente.
   - Branch: idem em `reviews/branches/<slug>/wave-N/_review.md`, considerando apenas ondas em `tracks.branches[<slug>].waves_completed[]`.
3. **Spec-review pendente** na track atual (v0.12.4+):
   - Glob de specs em `sdd/deliveries/` ou `sdd/branches/<slug>/deliveries/` cujo `spec_id` nao tem `reviews/spec-review/<spec_id>.md` (ou contraparte branch). So contar quando ha task `in_progress` referenciando aquele spec.

Se algum indicador disparar, apresentar bloco antes do human-gate normal:

```
[!] Trabalho em curso detectado na track atual ({atual.type} {atual.branch_slug}):
  - Tasks in_progress: {N1} {[lista de paths se N1 <= 3]}
  - Ondas concluidas sem wave-review: {N2} {[lista de waves]}
  - Specs com tasks ativas sem spec-review: {N3} {[lista de spec_ids]}

Trocar de track agora deixara essas pendencias na track {atual} e mudara o
contexto de escrita para {novo}. Riscos:
  - Tasks in_progress podem virar ancora stale na proxima rodada da track {atual}.
  - Wave-reviews/spec-reviews pendentes podem ser esquecidos.
  - O hook PostToolUse continuara apontando back-links para a track {atual} ate o flush
    de fim de sessao (single-session); operacoes na track {novo} terao back-link
    correto a partir da proxima edicao.

Recomendacao: concluir o trabalho em curso (ou marcar tasks como `paused`/`abandoned`)
e rodar `/wave-review` / `/spec-review` antes de trocar.

Deseja prosseguir mesmo assim? (s/N)
```

Aguardar resposta. Se `N` ou vazio: parar sem alterar nada. Se `s`: registrar o warning em `tracks[<atual>].pending_at_switch_out` (campo informativo, sem efeito operacional) e prosseguir para 4.2.

Se nenhum indicador disparar: pular esta secao e ir direto para 4.2.

#### 4.2 Confirmar com human-gate

Apresentar:
```
Mudanca de track:
  Atual:  {type atual} {branch_slug atual}
  Nova:   {type novo}  {branch_slug novo}

Implicacoes:
  - Operacoes subsequentes que escrevem no Brain incidirao sobre <pista nova>.
  - Operacoes de leitura comparativa (gap-radar, wave-review) usarao <nova> como pista corrente; trunk como canonico.
  - Estado anterior sera registrado em prior_track para auditoria.

Confirmar mudanca? (s/N)
```

Aguardar resposta. Se nao confirmar: parar sem alterar nada.

#### 4.3 Atualizar metadata

Mover `active_track` corrente para `prior_track`:
```yaml
prior_track:
  type: <atual.type>
  branch_slug: <atual.branch_slug>
  deactivated_at: <ISO-8601 agora>
```

Sobrescrever `active_track`:
```yaml
active_track:
  type: <novo.type>
  branch_slug: <novo.branch_slug ou null>
  set_at: <ISO-8601 agora>
  set_by: track-skill
  prior_track: <bloco prior_track acima>
```

Persistir via Edit no `metadata.yaml`.

#### 4.4 Confirmar ao usuario

```
Track ativa agora: {type novo} {branch_slug novo}
Anterior: {anterior}

Proximas escritas no Brain incidirao sobre <pista>.
Lembre-se de revisar com /status quando quiser conferir.
```

## Cuidados

- **Nao tocar em outros campos** de `metadata.yaml`. Edit cirurgico em `active_track` e `prior_track`.
- **Nao validar consistencia profunda** (e.g., se a branch tem briefing pronto): isso e responsabilidade do `evolving-router`. Esta skill apenas troca o ponteiro.
- **Nao invocar agentes**: skill operacional simples; nenhuma modelagem aqui.
- **Idempotencia**: chamar /track no mesmo destino duas vezes — segunda chamada nao registra prior_track novo se nao houve mudanca real.
- **Princípio 11 reforcado**: agentes que escreverem depois desta skill **devem** ler `active_track` no inicio do fluxo.

## Politica de Cleanup de Branches (Foresight — v0.12.1+)

`tracks.branches` e um mapa esparso que cresce conforme branches sao criadas. Branches mergeadas ou descartadas nao sao removidas automaticamente — sem rotina de cleanup, o mapa pode acumular dezenas de entradas tornando `metadata.yaml` pesado e `/status --all-tracks` ruidoso.

### Criterios para marcar branch como merged/archived

Os flags `merged|archived` em `tracks.branches[<slug>]` sao escritos por dois caminhos canonicos (v1.3.3+):

1. **Automatico (preferido):** `evolving-router` define `merged: true` + `merged_at: <agora>` ao confirmar merge da branch via Rota de evolucao — **apos §8.1 (gates) E §8.2 (codigo git aterrissado ou declinado-registrado)** (v1.51.0+). Sem intervencao manual.
2. **Manual (fallback):** quando merge foi feito fora do plugin (ex.: `git merge` direto pelo operador), usar `/track --mark-merged <slug>` para registrar o estado. **Reconciliacao (v1.51.0+, G7):** antes de escrever `merged: true`, o skill verifica que a consolidacao de gates rodou (`_mode.md#merge_resolution.merged_at` preenchido para os gates da branch). Se nao rodou, avisa `gate_consolidation_pending_on_manual_merge` e instrui a rodar o fluxo orquestrado do `evolving-router` (§8.1) primeiro — evita branch marcada merged com ADRs de trunk ainda nao superseded. **Reconciliacao da canonizacao (v1.69.0+, Canonize 360):** na mesma passada, antes de escrever `merged: true`, o skill le `branch-manifest.md#impact.transversal_reruns[]` da branch; se qualquer entrada carrega `canonization_promotion: pending`, avisa — no mesmo registro e na mesma severidade do aviso de gates — que a **promocao da canonizacao (§8.1bis do `evolving-router`) nao rodou**: o briefing do trunk ainda nao aponta para os substratos `core/` que a branch canonizou, e os `pointed_from_anchors[]` desses artefatos seguem carregando anchors `briefing/branches/{NNN}-{slug}/`. Mesmo remedio: rodar o fluxo orquestrado do `evolving-router` (§8.1bis) primeiro, que apresenta o apontamento da branch lado a lado com o do trunk sob human-gate. Marcar merged assim mesmo deixa a branch em drift detectavel — finding `branch_canonization_desync` do `/plugin-coherence-check`.
3. **Abandono (v1.51.0+, G5):** branches descartadas usam `/track --mark-archived <slug>`, que agora escreve **atomicamente** os dois representantes do estado terminal: `metadata.yaml#tracks.branches[<slug>].archived: true` + `archived_at`, E `branch-manifest.md#status: abandoned` + `abandoned_at`. Escrever so um dos dois e drift detectavel (o `manifest.status: abandoned` deixava de ser escrito por qualquer agente ate v1.50.0). Human-gate: confirma o descarte apresentando o que a branch tocou.

Estrutura resultante em `metadata.yaml`:
```yaml
tracks:
  branches:
    feat-checkout-pix:
      merged: true
      merged_at: "{ISO-8601}"
      # ... demais campos permanecem para auditoria
```

Estados `merged: true` e `archived: true` sao **mutuamente exclusivos** (ver schema regra 16.1). Tentativa de marcar branch ja em estado oposto bloqueia com mensagem instrutiva.

### Rotina de cleanup recomendada

1. `/status --all-tracks` lista branches com `merged: true` como `[MERGED]` em vez de mostrar progresso detalhado.
2. Quando `tracks.branches` acumular mais de **10 entradas merged/archived**, a skill `/track` (em modo exibicao sem argumento) emite aviso:
   ```
   AVISO: {N} branches mergeadas/arquivadas em tracks.branches.
   Considere rodar `/track-cleanup` para compactar entradas obsoletas.
   ```
3. `/track-cleanup` (skill canonica dedicada — v1.0.0+): lista todas as branches com `merged: true` ou `archived: true`, confirma com human-gate, e reorganiza pastas no filesystem. Detalhes em `skills/track-cleanup/SKILL.md`.

### Limite de retencao sugerido

Manter as ultimas 5 branches merged para auditoria recente. Remover o restante em cleanup. Sem limite rigido — e politica operacional, nao validacao do schema.

### Limitacao operacional (documentar ao usuario)

Este plugin assume operacao **single-session**: um unico terminal de Claude Code por projeto por vez. Dois terminais operando simultaneamente em branches diferentes o mesmo `metadata.yaml` podem produzir corrupao de YAML por escrita concorrente. Nao ha mecanismo de lock. Se o usuario precisar trabalhar em branches paralelas simultaneamente, deve fazer isso em sessoes sequenciais — terminar uma sessao, gravar, e iniciar outra.
