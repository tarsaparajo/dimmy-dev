# Active Track Resolution Protocol

**Tipo:** Protocolo canonico transversal (verdade fundamental)
**Localizacao canonica:** `_core/ACTIVE_TRACK_RESOLUTION.md`
**Consumidores:** todos os agentes que leem ou gravam no Brain
**Schema relacionado:** `schemas/project/metadata-schema.md`
**Principio do plugin que materializa:** Principio 11 — Active Track Gating

> **Convencao canonica de paths de branch (v1.7.0+):** todo path `branches/{slug}/`, `branches/{branch-slug}/` ou `branches/{branch_slug}/` mencionado neste protocolo (e em qualquer agente que o referencie) deve ser interpretado como `branches/{NNN}-{slug}/` no filesystem real, onde `NNN` e o indice cronologico zero-padded da branch (3 digitos). O `branch_slug` canonico (sem prefixo) continua sendo a identidade em manifestos, anchors, grafo e identidades. Ver `_core/BRANCH_FOLDER_NAMING.md`. Path resolution canonica: consultar `metadata.yaml#tracks.branches[{slug}].index` para construir `{NNN:03d}-{slug}`, ou fallback via glob `branches/*-{slug}/`.

> **Protocolo canonico de timestamp (v1.7.0+) — precondicao implicita de toda operacao write-enabled:** todo agente que aplica este protocolo de Active Track Resolution e que vai gravar campos timestampados canonicos (`last_updated`, `set_at`, `last_activity_at`, `ran_at`, `created_at`, `merged_at`, `archived_at`, `superseded_at`, entradas de `iteration_log[]`, `plugin_version_history[]`, etc.) DEVE capturar o timestamp via `hooks/get_timestamp.py` **uma unica vez no inicio da invocacao da skill** e reutilizar o valor para toda a rodada. Ver `_core/TIMESTAMP_PROTOCOL.md` (lista canonica de agentes write-enabled abrangidos). Esta regra e normativa default — agentes nao precisam citar o protocolo explicitamente para que ele se aplique.

---

## 0. Pre-condicao — Brain Root Resolution

Antes deste protocolo, todo agente DEVE resolver o brain root via `_core/BRAIN_ROOT_RESOLUTION.md` (caminho rapido `{slug}-brain/` + ancestor walk via `metadata.yaml#project_slug` ate 6 niveis). Sem brain root resolvido, nao existe `metadata.yaml` para ler, e portanto nao existe `active_track` para resolver.

Ordem canonica: **brain root -> active track -> anchors**.

---

## 1. Por que existe este protocolo

O plugin opera com **branches em todas as fases** (briefing, modeling, gates, reviews, sdd, specs). Em qualquer instante existe **uma e apenas uma track ativa** — declarada em `metadata.yaml#active_track`. Esta verdade unica e o lastro que:

- Direciona toda **escrita** no Brain para o path correto (trunk ou branch).
- Determina toda **leitura comparativa** (revisao, gap-radar, wave-reviewer, spec-reviewer): branch primeiro, trunk como fallback canonico.
- Permite **branches esparsas**: pasta de branch so contem o que a branch tocou; o que nao foi tocado e lido por fallback do trunk.
- Garante que agentes nao misturem trunk com branches por engano.

Sem resolucao consistente de track, agentes escreveriam no lugar errado, leituras divergiriam, e o grafo de informacao do Brain perderia coerencia entre track ativa e canonico.

---

## 2. Estrutura de `active_track` e `tracks`

```yaml
# {brain}/metadata.yaml

# Lastro do ponteiro de track corrente.
active_track:
  type: trunk | branch
  branch_slug: string | null     # preenchido somente quando type=branch
  set_at: "{ISO-8601}"
  set_by: project-init | user | track-skill | evolving-router
  prior_track:                   # snapshot da track anterior (auditoria)
    type: trunk | branch
    branch_slug: string | null
    deactivated_at: "{ISO-8601}"

# Progresso por track (v0.12.0+).
# Cada track carrega seu proprio progresso de pipeline.
# Trocar `active_track` muda automaticamente a leitura de progresso —
# agentes leem `tracks.trunk` ou `tracks.branches[<active_track.branch_slug>]`.
tracks:
  trunk:
    current_phase: briefing | modeling | sdd | implementing | evolving
    current_wave: null | integer
    waves_completed: integer[]
    dag_completed: integer[]
    gates_completed: { architecture: passed | null, stack: passed | null }
    phase_2_completed: boolean
    sdd_progress: { deliveries_spec, deliveries_planned, deliveries_implemented }
    last_activity_at: "{ISO-8601}"
  branches:
    "<slug>":
      created_at: "{ISO-8601}"
      base_track: trunk
      base_at_run: string | null
      current_phase: ...
      current_wave: ...
      waves_completed: ...
      dag_completed: ...
      gates_completed: { architecture: inherited | extend | reopen | null, stack: inherited | extend | reopen | null }
      phase_2_completed: inherited | true | false
      sdd_progress: ...
      last_activity_at: "{ISO-8601}"
```

**Invariantes (do schema `metadata-schema.md`):**
- `active_track` e bloco obrigatorio em `metadata.yaml`.
- `tracks` e bloco obrigatorio em v0.12.0+.
- Quando `active_track.type=branch`, `branch_slug` deve existir em `briefing.active_branches[]` E em `tracks.branches[<slug>]`.
- Mudanca de `active_track` so e permitida via `/track` ou via `evolving-router` ao criar branch.
- Toda mudanca de `active_track` move o estado anterior para `prior_track` antes de sobrescrever.
- Atualizacao de progresso em `tracks` e responsabilidade de cada agente write-enabled que avanca a pipeline (lentes, gates, sdd, etc.) — alvo e `tracks[<active_track resolvida>]`.

---

## 3. Algoritmo canonico de resolucao (passos comuns)

Todo agente que opera no Brain segue **estes passos antes de qualquer leitura ou escrita**:

```
1. Abrir {brain}/metadata.yaml
2. Localizar bloco active_track
3. Se ausente:
   a. Se agente e WRITE-ENABLED (escreve no Brain): auto-migrar para
      { type: trunk, set_at: <now>, set_by: <agent_id>, prior_track: null }
      gravar metadata.yaml e AVISAR o usuario.
   b. Se agente e READ-ONLY (gap-radar, wave-reviewer, spec-reviewer):
      NAO auto-migrar. Apontar como pre-requisito faltante e pedir
      ao usuario rodar `/track` ou `/init` antes de revisar.
4. Validar invariantes:
   a. Se type=branch e branch_slug vazio -> ERRO de invariante.
   b. Se type=branch e branch_slug nao consta em briefing.active_branches
      -> ERRO de invariante (track aponta para branch nao reconhecida).
5. Resolver paths conforme tipo (Secao 4).
6. Prosseguir com a operacao.
```

---

## 4. Resolucao de paths por fase

A pista paralela existe em **todas as fases** (v0.4.0+). Cada fase tem regra propria.

> **v1.7.0+:** pastas de branch usam prefixo numerico cronologico `{NNN}-{slug}` no filesystem (ex: `001-add-pix/`, `002-refund-flow/`). O **`branch_slug` canonico** (sem prefixo) e o que aparece em manifestos, anchors, grafo e identidades. O prefixo `NNN` e convencao de filesystem para ordem visual instantanea — ver `_core/BRANCH_FOLDER_NAMING.md`. Path resolvers fazem lookup via glob `branches/*-{slug}/` quando precisam descobrir a pasta a partir do slug canonico.

### 4.1 Briefing
- `type=trunk`: `{brain}/briefing/briefing.md`. (v1.7.0+ — `briefing-consolidated.md` descontinuado.)
- `type=branch`: `{brain}/briefing/branches/{NNN}-{slug}/branch-briefing.md` + `branch-manifest.md`.

### 4.2 Modeling
- `type=trunk`: `{brain}/modeling/wave-{N}/lens-{NN}-*.md` + `_dag.md`.
- `type=branch`: `{brain}/modeling/branches/{NNN}-{slug}/wave-{N}/lens-{NN}-*.md` + `_dag.md`.

### 4.3 Gates (architecture, stack)
- `type=trunk`: `{brain}/gates/{architecture|stack}/adr-NNN-*.md`.
- `type=branch`: `{brain}/gates/branches/{NNN}-{slug}/{architecture|stack}/adr-NNN-extend|revision-*.md` + `_mode.md`.

### 4.4 Reviews
- `type=trunk`: `{brain}/reviews/wave-{N}/_review.md` + `{brain}/reviews/spec-review/{spec_id}.md`.
- `type=branch`: `{brain}/reviews/branches/{NNN}-{slug}/wave-{N}/_review.md` + `{brain}/reviews/branches/{NNN}-{slug}/spec-review/{spec_id}.md`.

### 4.5 SDD
- `type=trunk`: `{brain}/sdd/deliveries/`, `{brain}/sdd/plans/`, `{brain}/sdd/tasks/`.
- `type=branch`: `{brain}/sdd/branches/{NNN}-{slug}/deliveries/`, `.../plans/`, `.../tasks/`.

### 4.6 Specs
- `type=trunk`: `{brain}/specs/{spec_id}.md`.
- `type=branch`: `{brain}/specs/branches/{NNN}-{slug}/{spec_id}.md`.

### 4.7 Substrate, evolution, roadmap, operational
- Sempre no trunk. Branches nao tem pista propria para esses (operam sobre snapshot do trunk).

### 4.8 core/ (Empirical Canonical + substratos transversais) — GLOBAL, com reconciliacao de re-run em branch (v1.66.0+, Evolving 360)
- `{repo-root}/core/` e **sibling do Brain**, nao vive dentro de `{slug}-brain/` e **NAO e track-scoped** — ha uma unica copia global de cada `core/{tema}/`, comum a trunk e a todas as branches (mesma doutrina de `/canonize`: "artefatos core/ nao sao versionados por branch"). Uma branch **nao** ganha overlay esparso de `core/`.
- Quando uma capacidade transversal/da fase de briefing **re-roda dentro de uma branch** (Evolving 360 — Rota F do `evolving-router`), o efeito no `core/` global e reconciliavel, nao um overwrite silencioso do trunk:
  1. **Substratos de rodada datada** (`mode: dated_round` — tribunais, council, solution-design, completeness-audit, component-orchestration): cada re-run materializa uma **nova rodada datada imutavel** em `core/{cap}/{run}/`, com `track_origin: {branch_slug}` no header. Append-only — rodadas coexistem, reconciliacao e natural (nada e sobrescrito).
  2. **Substratos de refresh in-place** (`mode: overwrite_refresh` — posture designers: security/harness/system-planes/data-vision/devops/architecture-vision/brand/product-defense/wireframes/art-direction): o re-run atualiza o `core/{cap}/` **global** mas **carimba o header** com `refreshed_by_branch: {branch_slug}` + `refresh_pending_merge: true`, e **registra o re-run em `branch-manifest.md#impact.transversal_reruns[]`** (com `track_origin`). O estado pre-branch e recuperavel via git.
- **Reconciliacao no ciclo de vida da branch** (executada pelo `evolving-router` / `evolving-feature`):
  - **Merge:** cada `transversal_reruns[]` com `refresh_pending_merge: true` e **confirmado** — a postura da branch vira canonica no trunk (limpa o carimbo). Rodadas datadas ja sao canonicas por construcao.
  - **Abandono:** os refreshes `refresh_pending_merge: true` sao **revertidos** ao estado pre-branch (git restore do `core/{cap}/` afetado). Rodadas datadas de branch abandonada permanecem (imutaveis, marcadas por `track_origin` — auditaveis, nao consumidas como canonicas se a branch nao mergeou).
- **Guard:** um `core/{cap}/` com `refresh_pending_merge: true` cujo `refreshed_by_branch` aponta para branch `merged`/`abandoned` sem reconciliacao e drift — detectavel pelo `/plugin-coherence-check` (analogo a `archived_abandoned_desync`).

#### 4.8.1 Canonizacao track-aware (v1.69.0+, Canonize 360)

> A v1.66.0 tornou o **artefato** re-materializavel dentro de uma branch, mas parou antes do **apontamento**: `/canonize` seguia declarando "track ativa = trunk" como pre-condicao, enquanto o `evolving-feature` ja instruia "re-canonizar quando estabilizado". A v1.69.0 fecha essa contradicao. A distincao que a resolve e simples e e a espinha desta secao: **o ARTEFATO permanece global; o APONTAMENTO passa a ser track-aware.**

1. **O artefato nao muda de natureza.** `{repo-root}/core/` continua **GLOBAL e nao track-scoped** — uma unica copia por tema, comum a trunk e a todas as branches. Uma branch continua **sem** overlay esparso de `core/`. Tudo em §4.8 permanece valido.

2. **O apontamento resolve pela track ativa.** `/canonize` (e o `briefing-ingest --from-core` que ele reusa) grava o bloco **"Apontamento Canonico"** no briefing da **track ativa**:
   - `type=trunk` -> `{brain}/briefing/parts/<part>.md` (comportamento historico, inalterado).
   - `type=branch` -> `{brain}/briefing/branches/{NNN}-{slug}/branch-briefing.md` (ou suas `parts/` quando fragmentado por P19).
   O bump de versao acompanha o alvo: canonizar em branch bumpa a versao do **proprio `branch-briefing.md`**, **nunca** a do trunk.

3. **`pointed_from_anchors[]` passa a admitir anchors de branch.** Uma entrada com prefixo `briefing/branches/{NNN}-{slug}/` e um **anchor de branch**; sem esse prefixo, e anchor de trunk. O campo permanece uma lista plana de paths — a dimensao de track e **derivada do path**, nao um campo novo. Um mesmo `core/{tema}/` pode carregar anchors de trunk e de branch simultaneamente (o caso normal de um substrato ja canonizado no trunk que uma branch reaponta).

4. **Registro no manifesto da branch.** Canonizar em branch registra o efeito em `branch-manifest.md#impact.transversal_reruns[]`: `canonized_in_branch: true`, `canonical_anchors[]` (os paths gravados) e `canonization_promotion: pending`. E o que torna a reconciliacao no fecho da branch verificavel em vez de implicita.

5. **Reconciliacao no ciclo de vida da branch** (executada pelo `evolving-router`, na mesma ordem canonica de fecho do §8):
   - **Merge — promocao ao trunk (human-gated).** Para cada rerun com `canonized_in_branch: true`, o router apresenta o bloco "Apontamento Canonico" da branch lado a lado com a secao correspondente do trunk e, sob aprovacao explicita, **atualiza ou cria cirurgicamente** esse bloco no `briefing/parts/<part>.md` do trunk, troca os anchors de branch por anchors de trunk nos headers de `core/`, marca `canonization_promotion: promoted` e registra a promocao no `iteration_log` do trunk. Em recusa: `reverted` + remocao dos anchors de branch.
   - **Abandono — reversao.** Os anchors `briefing/branches/{NNN}-{slug}/` sao removidos dos `pointed_from_anchors[]` dos `core/` afetados, junto do git-restore ja previsto para os refreshes `refresh_pending_merge: true`; `canonization_promotion: reverted`; `/brain-map rebuild` ao final.

6. **Segunda escrita autorizada no trunk pos-congelamento.** A promocao do passo 5 e, ao lado do append ao `iteration_log` na consolidacao de merge, **a unica outra escrita autorizada no briefing trunk apos o congelamento** — e e igualmente restrita: escrita cirurgica limitada ao bloco "Apontamento Canonico", human-gated, exclusiva do fluxo de merge do `evolving-router`. O corpo narrativo do trunk permanece intocado. Qualquer outra escrita no trunk pos-congelamento continua exigindo reabertura explicita.

7. **Efeito no grafo.** Os `core:` nodes deixam de ser carimbados `track: trunk` incondicionalmente: `track`/`branch_slug` sao **derivados dos `pointed_from_anchors[]`** do proprio artefato. A deteccao de drift acompanha — um artefato ancorado em branch compara sua `briefing_version_at_last_update` contra a versao do **branch-briefing**, nao contra a do trunk.

8. **Guard:** branch `merged`/`abandoned` cujos `core/` ainda carregam anchors daquela branch, ou cujo `transversal_reruns[].canonization_promotion` permanece `pending`, e drift — finding `branch_canonization_desync` do `/plugin-coherence-check` (irmao de `core_refresh_pending_merge_desync`).

9. **Fora de escopo — permanecem trunk-only.** O **bootstrap** de artefato empirico (`/empirical`) e o **Strategic Mapping** (`/strategic-map`, `/strategic-def`) continuam operando somente no trunk. O que se tornou track-aware e a **canonizacao** de substratos `core/`, nao a criacao deles. O `AGENTS.md` raiz do repo tambem permanece trunk-only (branches nao geram mapa raiz proprio).

### 4.9 Read-path de realidade de codigo para re-run transversal em evolving (v1.66.0+, Evolving 360)
- Toda capacidade transversal / da fase de briefing, quando acionada com `context: evolving` (`track: branch`), monta contexto holistico **das duas pontas** antes de re-materializar:
  1. **Upstream do Brain (grafo-first):** briefing do trunk + overlay da branch ativa (fallback trunk) + gates + modelagens ancoradas + `core/` global + snapshot do grafo (`_graph/index.yaml`).
  2. **Realidade do codigo (read-path PERSISTIDO — nunca leitura crua de `{slug}-app/`):** o retrato Brain↔codigo materializado — `task.implementation_record.files_touched[]` + `wiring_materialized[]` das tasks + `brain_code_alignment`/`drift_detected[]` do `gap-radar`. E como a capacidade "ve a codebase" na altitude cega-a-stack, atraves do grafo, sem varrer arquivos de codigo. Indexar codigo como no do grafo permanece **anti-padrao** — a ponte canonica ao codigo e `task.implementation_record` + fidelity gaps + gap-radar.
- **Saida:** a capacidade declara `required_changes[]` (o ripple Brain→codigo) que o `evolving-router`/`evolving-feature` materializa. Branches anteriores ja mergeadas estao consolidadas no trunk por construcao (§8.1); colisao com branches irmas em voo resolve-se via `node_index` (§4.2), nao lendo overlays alheios.
- Referencia normativa unica — os agentes transversais apontam para esta secao em vez de reimplementar o contrato.

---

## 5. Pista paralela esparsa (regra de fallback)

Branches sao **esparsas**: pasta `branches/{slug}/` em qualquer fase so contem o que a branch tocou.

**Regra de leitura quando track e branch:**
1. Tentar ler artefato em `branches/{slug}/<phase>/<relative-path>`.
2. Se ausente: fallback para `<phase>/<relative-path>` (trunk canonico).
3. Marcar leitura com `provenance: branch | trunk_fallback` em estruturas de comparacao.

**Regra de escrita quando track e branch:**
1. Sempre escrever em `branches/{slug}/<phase>/<relative-path>`.
2. Nunca escrever no trunk a partir de uma branch.
3. Mudanca semantica em artefato cujo trunk existe declara o efeito explicitamente:
   - Modeling: `wave-reviewer` detecta divergencia canonica → `branch-manifest.md#canonical_divergences.modeling_semantic_shifts[]`.
   - Gate: ADR de revisao em `gates/branches/{slug}/{gate}/` com `_mode.md = reopen` → `branch-manifest.md#canonical_divergences.adr_invalidations[]`.
   - DAG: eixo reaberto registrado em `branch-manifest.md#canonical_divergences.dag_axis_reopened[]`.

---

## 6. Auto-migracao de metadata legado

Dois cenarios de auto-migracao convivem (independentes):

### 6.1 `active_track` ausente (legado pre-0.4.0)

| Tipo de agente | Acao |
|---|---|
| Write-enabled (escreve no Brain) | Auto-migrar para `{type: trunk, set_at: <now>, set_by: <agent_id>, prior_track: null}`. Gravar `metadata.yaml`. Avisar usuario com mensagem clara. |
| Read-only (gap-radar, wave-reviewer, spec-reviewer) | NAO auto-migrar. Apontar ausencia como pre-requisito faltante. Instruir usuario a rodar `/track` ou `/init` antes de revisar. |
| Skills `/track`, `/init` | Acao primaria: criar/atualizar `active_track`. |

### 6.2 `tracks` ausente (legado pre-0.12.0)

Cenario: projeto criado em versao 0.4.0–0.11.x tem `active_track` mas progresso vive em campos flat no root (`current_phase`, `current_wave`, `gates_completed`, `phase_2_completed`) ou nested em `pipeline_status.*` (formato escrito incorretamente por `project-init` ate v0.11.x).

| Tipo de agente | Acao |
|---|---|
| Write-enabled (escreve no Brain ou em `tracks`) | Auto-migrar: criar `tracks.trunk` copiando todos os campos de progresso pre-existentes. Inicializar `tracks.branches: {}` vazio. `tracks.trunk.last_activity_at = <now>`. Avisar usuario: "tracks ausente em metadata legado. Auto-migrei progresso para tracks.trunk." |
| Read-only (gap-radar, wave-reviewer, spec-reviewer) | NAO auto-migrar. Apontar ausencia como pre-requisito faltante. Instruir usuario a rodar `/track` ou `/status` (que auto-migram defensivamente) antes de revisar. |
| Skills `/track`, `/status` | Acao primaria/defensiva: auto-migram no passo 2. |

**Mapeamento de campos legados para `tracks.trunk`:**

| Campo legado (root ou em `pipeline_status`) | Vai para |
|---|---|
| `current_phase` | `tracks.trunk.current_phase` |
| `current_wave` | `tracks.trunk.current_wave` |
| `pipeline_status.waves_completed` ou `waves_completed` | `tracks.trunk.waves_completed` |
| `pipeline_status.gates_passed` (lista) | `tracks.trunk.gates_completed` (objeto: `{architecture: passed if "architecture" in lista else null, stack: passed if "stack" in lista else null}`) |
| `gates_completed.architecture` (boolean) | `tracks.trunk.gates_completed.architecture` (`passed` se `true`, `null` se `false`) |
| `gates_completed.stack` (boolean) | `tracks.trunk.gates_completed.stack` (analogo) |
| `phase_2_completed` (boolean) | `tracks.trunk.phase_2_completed` (boolean — sem traducao) |

**Branches existentes no filesystem mas nao registradas em `tracks.branches`:** apos auto-migracao 6.2, `tracks.branches` fica vazio. Branches que existem em `briefing.active_branches[]` so serao registradas em `tracks.branches[<slug>]` quando o usuario rodar `/track <slug>` (que tem o passo 4.1.1 dedicado a inicializar registro derivando estado do filesystem). Isso e intencional — evita inferir progresso de branches sem conhecer historico.

### 6.3 Layout legado de gates em branches (pre-0.4.0)

`evolving-router` detecta layout pre-0.4.0 (`briefing/branches/{slug}/gate-adrs/`) e migra para layout 0.4.0+ (`gates/branches/{slug}/{architecture|stack}/`). Documentado em `evolving-router.md`. Nao depende de `tracks`.

### 6.4 Strings canonicas de mensagens de auto-migracao (v1.1.0+)

Para coerencia entre agentes write-enabled, todas as mensagens de aviso de auto-migracao seguem strings canonicas — substituir `<agent_id>` pelo identifier do agente acionador. **Nao parafrasear.**

**6.4.a — `active_track` ausente (cenario 6.1):**

```
[<agent_id>] active_track ausente em metadata.yaml — auto-migrei para { type: trunk, set_at: <ISO-8601>, set_by: <agent_id>, prior_track: null }. Para mudar de pista, rode /track <branch-slug>. Documentado em _core/ACTIVE_TRACK_RESOLUTION.md secao 6.1.
```

**6.4.b — `tracks` ausente (cenario 6.2):**

```
[<agent_id>] tracks ausente em metadata legado (pre-0.12.0) — auto-migrei progresso pre-existente para tracks.trunk. tracks.branches inicializado vazio. Branches existentes serao registradas ao rodar /track <slug>. Documentado em _core/ACTIVE_TRACK_RESOLUTION.md secao 6.2.
```

**6.4.c — Layout legado de gates em branches (cenario 6.3):**

```
[evolving-router] Detectei layout legado de gates em branches (briefing/branches/<slug>/gate-adrs/). Migrei para layout canonico (gates/branches/<slug>/{architecture|stack}/). Documentado em _core/ACTIVE_TRACK_RESOLUTION.md secao 6.3.
```

**Por que canonizar:** mensagens parafraseadas por agente fragmentam a experiencia do usuario (mesma migracao com 6 textos diferentes), confundem grep/log search, e mascaram que sao todas o mesmo evento canonico. Strings unicas tornam a auto-migracao auditavel e o protocolo testavel.

---

## 7. Mudanca de track

**So duas operacoes podem alterar `active_track`:**
1. Skill `/track` invocada pelo usuario.
2. `evolving-router` ao criar nova branch (efeito documentado, com human-gate).

Nenhum outro agente altera `active_track`. Tentativa de alteracao por outro agente e bug.

**Procedimento de mudanca:**
```
1. Ler active_track atual.
2. Mover para prior_track:
   { type: <atual.type>, branch_slug: <atual.branch_slug>,
     deactivated_at: <now> }
3. Sobrescrever active_track com novo:
   { type: <novo.type>, branch_slug: <novo.branch_slug | null>,
     set_at: <now>, set_by: <track-skill | evolving-router>,
     prior_track: <prior_track preenchido em 2> }
4. Gravar metadata.yaml.
5. Avisar usuario do switch.
```

---

## 8. Invariantes de seguranca

1. **Nunca escrever no trunk a partir de uma branch ativa.** Operacao deve falhar com erro claro.
2. **Nunca cruzar branches.** Quando track e branch X, agente nao deve ler ou escrever em branch Y.
3. **`active_track.branch_slug` nunca pode apontar para branch com status `merged` ou `abandoned`.** Quebra de invariante bloqueia escrita.
4. **Mudanca de track preserva snapshot anterior em `prior_track`.** Sem isso, perdemos auditoria.
5. **Read-only agents nao mascaram ausencia de `active_track`.** Apontar e instruir, nao auto-migrar.

---

## 9. Como cada agente deve referenciar este protocolo

Todo agente que opera no Brain inclui em sua secao de operacao:

```markdown
## Active Track Resolution (obrigatorio)

Conforme `_core/ACTIVE_TRACK_RESOLUTION.md` (protocolo canonico). Resumo aplicavel a este agente:
- Tipo de agente: <write-enabled | read-only>
- Auto-migra se metadata legado: <sim | nao>
- Paths resolvidos para esta fase: <ver Secao 4 do protocolo>
- Comportamento de leitura comparativa: <branch primeiro, trunk fallback | so trunk | so branch>

Em caso de conflito entre este resumo e `_core/ACTIVE_TRACK_RESOLUTION.md`, **o protocolo canonico prevalece**.
```

A intencao e: cada agente repete apenas o que e especifico ao seu papel, e delega o resto ao protocolo. Toda mudanca de regra acontece num lugar so.

---

## 10. Mapa de quem usa este protocolo

| Categoria | Agentes/Skills | Tipo |
|---|---|---|
| Briefing | briefing-ingest, briefing-foresight, briefing-radar, briefing-resolver | write-enabled (radar e read-only) |
| Modeling — lentes | 32 agentes de lente (wave-0 a wave-8) | write-enabled |
| Modeling — gates | architecture-gate, stack-gate, decision-axes-gate, phase-2-orchestrator | write-enabled |
| SDD | sdd-substrate, sdd-slice, sdd-planner, sdd-stochastic | write-enabled |
| Implementing | impl-orchestrator, impl-frontend, impl-backend, impl-executor, impl-reviewer | mixed (executor escreve no App; reviewer read-only no Brain) |
| Evolving | evolving-router, evolving-feature, evolving-bugfix | write-enabled |
| Quality | wave-reviewer, spec-reviewer, qa-orchestrator, qa-executor, gap-radar | read-only no Brain (escrevem so seus proprios relatorios) |
| Transversal | brain-map, claude-md-generator, project-init, git-ops, self-improve | mixed (brain-map write; outros conforme) |
| Skills | /track (canonical mutator), /init (cria), todas as outras consultam | conforme agente subjacente |

---

## 11. Casos de erro padronizados

| Cenario | Mensagem padrao |
|---|---|
| `active_track` ausente, agente write-enabled | "metadata.yaml nao tinha active_track. Auto-migrei para `{ type: trunk }`. Para abrir/ativar uma branch, rode `/track`." |
| `active_track` ausente, agente read-only | "`metadata.yaml#active_track` esta ausente. Nao posso revisar sem saber qual track e a corrente. Rode `/track` ou `/init` para registrar a track ativa." |
| `active_track.branch_slug` aponta para branch ausente em `briefing.active_branches` | "Track ativa aponta para branch `{slug}` que nao consta em `briefing.active_branches[]`. Inconsistencia de invariante. Rode `/track` para reativar uma branch valida ou voltar ao trunk." |
| Tentativa de escrita no trunk a partir de branch | "Operacao bloqueada: track ativa e branch `{slug}` mas a escrita pretende tocar trunk. Use `/track trunk` para mudar a track ou ajuste o caminho da escrita para a pista da branch." |
| Tentativa de mudanca de `active_track` por agente nao autorizado | "Apenas skills `/track` e `evolving-router` podem alterar active_track. Operacao bloqueada." |

---

## 12. Resumo executivo

- **Uma track ativa por vez**, declarada em `metadata.yaml#active_track`.
- **Progresso por track (v0.12.0+)**: cada track (trunk + cada branch) carrega seu proprio `current_phase`, `current_wave`, `waves_completed`, `gates_completed`, `phase_2_completed`, `sdd_progress` em `metadata.yaml#tracks[<id>]`. Trocar `active_track` muda automaticamente a leitura de progresso.
- **Toda leitura comparativa** usa branch como pista corrente e trunk como canonico.
- **Toda escrita de artefato** resolve path por track antes de tocar disco.
- **Toda escrita de progresso** atualiza `tracks[<active_track resolvida>]`.
- **Branches sao esparsas**: leitura faz fallback do trunk quando ausente na branch.
- **Mudanca de `active_track` so via `/track` ou `evolving-router`**.
- **Inicializacao de `tracks.branches[<slug>]`** so via `evolving-router` (na criacao da branch) ou `/track <slug>` (derivando do filesystem se branch ja existia).
- **Auto-migracao** so para agentes write-enabled; read-only apontam ausencia.

Quem opera no Brain deve referenciar este protocolo, nao reimplementa-lo.
