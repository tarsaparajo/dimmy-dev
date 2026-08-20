# Schema: Metadados do Projeto

**Tipo:** Schema de saida estruturada
**Consumidores:** project-init, git-ops, todos os agentes (contexto), track-skill, decision-axes-gate, wave-reviewer, status-skill, gate-arch-skill, gate-stack-skill, model-skill, briefing-ingest, evolving-router, gap-radar (le `quality_thresholds`), spec-reviewer (le `quality_thresholds`), brain-trend (le `quality_thresholds`)
**Fase:** Transversal

---

## Estrutura (YAML)

```yaml
# {project-slug}-brain/metadata.yaml

project_slug: string              # slug canonico do projeto (kebab-case)

sibling_folders:
  app: string                     # path relativo: "{project-slug}-app"
  brain: string                   # path relativo: "{project-slug}-brain"

repositories:
  project: string | null          # v1.9.0+ — URL do repositorio remoto unico do projeto (cobrindo {repo-root} inteiro: brain + app + core/). Single-repo canonico v1.9.0+ substitui o esquema anterior de 2 repos separados (app + brain).

git_author:
  name: string                    # nome de autoria humana exclusiva
  email: string                   # email de autoria humana exclusiva

created_at: "{ISO-8601}"          # data de criacao
plugin_version: string            # versao do plugin atualmente registrada (atualizada por /migrate-project)

# Modelo de nome do substrato de instrucao gerado (v1.29.0+ — opcional).
# Governa COMO o plugin materializa AGENTS.md + CLAUDE.md nas locations geradas (repo-root, brain-root, app-subfolders).
# Ausente = default `symlink`. Ver _core/SUBSTRATE_FILENAME_PROTOCOL.md (INV-1..6).
substrate_filename_mode: symlink | copy   # opcional v1.29.0+ — symlink (default): AGENTS.md real + CLAUDE.md symlink relativo. copy: CLAUDE.md arquivo REAL re-sincronizado de AGENTS.md a cada run (fallback INV-6 para FS sem suporte a symlink; auto-downgrade quando a sondagem do project-init falha).

# Providers multi-provider habilitados para este projeto (v1.29.0+ — opcional).
# Declara quais CLIs leem o mesmo substrato AGENTS.md nativamente.
multiprovider_enabled: array[string]      # opcional v1.29.0+ — ex.: ["claude", "opencode", "codex"]. Ausente OR vazio = apenas claude (comportamento legado).

# Historico de versoes do plugin (v1.3.3+) — append-only, rastreabilidade da cadeia de migracoes.
# Inicializado por project-init com action: "init". Atualizado por /migrate-project a cada migracao.
plugin_version_history:           # bloco obrigatorio em v1.3.3+ (auto-inicializa para metadados legados — ver regra 22)
  - version: string               # versao do plugin nesse ponto da historia
    detected_at: "{ISO-8601}"     # quando foi registrado
    action: string                # "init" | "migration_to_{X.Y.Z}" | "rollback_from_{X.Y.Z}" | "manual_edit"

# Ultima migracao concluida com sucesso (v1.3.3+) — null se projeto nunca migrado.
last_successful_migration:        # null para projetos nascidos em apenas 1 versao
  from_version: string            # versao de partida da ultima migracao
  to_version: string               # versao de chegada (deve igualar plugin_version)
  completed_at: "{ISO-8601}"
  migration_doc: string            # path do .md da migracao em migrations/

# Idioma do produto entregue ao usuario final (v1.0.0+ — configuracao de primeira classe).
# Capturado no project-init. Ausencia BLOQUEIA avanco do briefing para a Onda 0.
product_locales:                    # bloco obrigatorio em v1.0.0+ (auto-migracao para metadados legados — ver regra 20)
  primary: string                   # codigo BCP-47 (ex.: "pt-BR", "en-US")
  supported: string[]               # locales suportados na rodada inicial; DEVE incluir primary
  expansion_strategy: i18n_via_branches | i18n_in_trunk

# Catalogo de aplicacoes do projeto (v1.2.0+ — P18, particao por aplicacao e cliente).
# Capturado no project-init e expandido conforme a modelagem evolui.
# Consumido por: lentes do Grupo B/C (P18) para estruturar particao; branch-manifest.intent.applications_in_scope; spec-reviewer + wave-reviewer para detectar application_scope_drift.
applications:                       # bloco obrigatorio em v1.2.0+
  backend:                          # nome canonico da camada server-side
    services:                       # lista de servicos backend; pode ser ["monolith"] em projetos sem split de servicos
      - id: string                  # identificador kebab-case (ex.: "api-core", "payments-service", "monolith")
        name: string                # nome humano-legivel
        responsibilities: string[]  # responsabilidades de alto nivel
  frontend:                         # camada client-facing
    clients:                        # lista de clientes frontend
      - id: string                  # identificador kebab-case (ex.: "web", "mobile", "extension", "desktop", "admin")
        name: string
        platforms: string[]         # ex.: ["browser"], ["ios", "android"], ["chromium", "firefox"]
        responsibilities: string[]
  services:                         # camada de servicos auxiliares (workers, schedulers, integradores)
    workers:                        # opcional — preencher se houver
      - id: string                  # ex.: "event-processor", "scheduled-jobs"
        name: string
        responsibilities: string[]

# Thresholds de drift Brain x core/ (v1.8.0+ — opcional, customiza defaults canonicos).
# Bloco INTEIRO ausente = usa defaults declarados em _core/CORE_FOLDER_PROTOCOL.md#thresholds-de-drift-defaults-canonicos.
# Consumido por: brain-map (passo 11.6.5, computa core_drift_index[]), briefing-radar (finding core_drift),
# gap-radar (core_drift_gaps). Severidade final = max(severidade_versao, severidade_tempo).
# Cada threshold tem dois sub-criterios alternativos (semver atras OU dias sem update); satisfazer um e suficiente.
core_drift_thresholds:                # opcional v1.8.0+ — bloco inteiro ausente = defaults
  info:                                # alerta baixo — log mas nao destaca no radar default
    semver_max_patches_behind: 1       # default canonico: 1 patch
    days_max_without_update: null      # tempo nao dispara info por default
  medium:
    semver_max_minor_behind: 1         # default canonico: 1 minor
    days_max_without_update: 7         # default canonico: 7 dias
  high:
    semver_min_minor_behind: 2         # default canonico: 2+ minor
    days_min_without_update: 30        # default canonico: 30+ dias
  critical:
    semver_min_major_behind: 1         # default canonico: 1+ major

# Thresholds de aviso de canonizacao (v1.13.0+ — bloco opcional, defaults em _core/EMPIRICAL_PROTOCOL.md)
# Governa quando /empirical --status emite aviso para artefatos em estado pre-canonical.
# Bloco INTEIRO ausente = usa defaults declarados em _core/EMPIRICAL_PROTOCOL.md#estado-pre-canonical-com-aviso-de-tempo.
# Consumido por: agente empirical-bootstrap (modo --status), project-structure-curator (coluna Estado da tabela Pasta core/).
# Override por artefato individual via campos no header: silence_canonization_alert: true OR canonization_alert_extended_until: "{ISO-8601}".
canonization_alert_thresholds:           # opcional v1.13.0+ — bloco inteiro ausente = defaults
  warning_days: 14                       # default canonico: aviso apos 14 dias em pre-canonical
  elevated_days: 30                      # default canonico: aviso elevado apos 30 dias
  disable_all_alerts: false              # opt-out global do projeto (default false). True silencia avisos em todos artefatos

# Catalogo customizado de arquetipos do empirical (v1.13.0+ — opcional; renomeado de empirico em v1.15.0)
# Permite ao operador adicionar arquetipos proprios alem dos 13 canonicos A-M.
# Arquetipos customizados sao detectados ANTES dos canonicos pelo agente empirical-bootstrap — operador pode sobrescrever comportamento padrao.
# Schema canonico de cada entrada: schemas/core/empirical-archetype-schema.md.
# Consumido por: agente empirical-bootstrap (passo 4.1 — carrega catalogo).
# Renomeacao canonica em v1.15.0+: campo era empirico_custom_archetypes em v1.13.0–v1.14.0. Em projetos materializados, /migrate-project renomeia automaticamente.
empirical_custom_archetypes:             # opcional v1.13.0+ — lista vazia OR ausente = apenas canonicos A-M (alias preservado: empirico_custom_archetypes)
  - code: string                         # codigo unico (recomendado X1, X2, ... para nao colidir com A-M)
    name: string                         # nome humano descritivo do arquetipo
    triggers: array[string]              # lista de termos/frases que disparam reconhecimento
    suggested_structure:                 # estrutura sugerida em core/{tema}/ para este arquetipo
      base: array[string]                # arquivos canonicos sempre criados (ex: ["README.md", "_decisions-log.md"])
      subdirs: array[string]             # subpastas canonicas (ex: ["custom-dir/"])
    conventions: array[string] | null    # convencoes recomendadas livres (opcional)
    example_reference: string | null     # referencia a projeto onde se aplica (opcional)

# Lastro ativo de track (Princípio 11 — Active Track Gating)
# Toda escrita no Brain respeita active_track. Toda leitura comparativa
# (revisão, gap-radar) usa active_track como pista corrente e o trunk como canônico.
active_track:
  type: trunk | branch            # trunk: opera sobre {brain}/<phase>/. branch: opera sobre {brain}/<phase>/branches/{branch_slug}/ em todas as fases (briefing, modeling, gates, reviews, sdd, specs) — pista paralela esparsa com fallback para o trunk canonico
  branch_slug: string | null      # preenchido somente se type=branch; deve constar em briefing.active_branches[]
  set_at: "{ISO-8601}"            # timestamp da ativacao da track corrente
  set_by: project-init | user | router | track-skill
  prior_track: object | null      # snapshot da track anterior para auditoria
    # type: trunk | branch
    # branch_slug: string | null
    # deactivated_at: "{ISO-8601}"

# Progresso da pipeline POR TRACK (v0.12.0+ — Princípio 11 estendido)
# Cada track (trunk + cada branch ativa) carrega seu proprio progresso.
# Trocar `active_track` muda automaticamente a leitura de progresso —
# agentes leem `tracks.trunk` ou `tracks.branches[<active_track.branch_slug>]`.
tracks:
  trunk:
    current_phase: briefing | modeling | sdd | implementing | evolving
    current_wave: null | integer  # onda atual (0-8, null se nao em modeling)
    waves_completed: integer[]    # lista de ondas concluidas (ex.: [0, 1, 2])
    dag_completed: integer[]      # lista de ondas com _dag.md status=completed
    gates_completed:
      architecture: passed | null # passed quando ADR canonico fechado; null caso contrario
      stack: passed | null        # passed quando ADR canonico fechado; null caso contrario
    phase_2_completed: boolean    # Fase 2 das 15 lentes concluida?
                                  # v1.101.0+ — o contrato era ESTRUTURALMENTE falso no
                                  #   ponto em que era avaliado. Ver a nota abaixo.
    phase_2_progress:             # v1.101.0+ — as duas metades, porque elas nao sao
                                  #   alcancaveis ao mesmo tempo
      post_gate_lenses: integer   # das 12 que ja existem quando o Stack Gate fecha
      wave_8_lenses: integer      # das 3 que so nascem na Onda 8 (8, 18, 32)
    sdd_progress:
      deliveries_expected: integer | null  # (v1.138.0+) o DENOMINADOR — len(delivery_map) de
                                  #   sdd/_decomposition/_map.md. `null` = sem mapa (legado).
                                  #   DERIVADO pelo brain-map, como os tres abaixo.
      deliveries_spec: integer    # quantos delivery-cuts ja foram spec'd
      deliveries_planned: integer # quantos tem impl-plan
      deliveries_implemented: integer # quantos foram implementados completamente
    last_activity_at: "{ISO-8601}"
    overrides:                    # v1.79.0+ — overrides de GATE registrados nesta track.
                                  #   Campo escrito por /dag, /model e /phase2 desde a v1.4.2
                                  #   e NUNCA declarado aqui — contrato orfao: tres skills
                                  #   escreviam num campo que o schema nao conhecia.
      - category: gate_arch_bypass | gate_stack_bypass | other
        severity: critical | high | medium
        justification: string     # obrigatorio — override sem justificativa e so um bypass
        granted_at: "{ISO-8601}"
        expires_at: "{ISO-8601}"  # TTL (default 14 dias). Expirado != inexistente:
                                  #   o /status o lista como `expired` e ele deixa de cobrir.
        granted_by: string
  branches:                        # mapa por slug — esparso (so contem branches registradas)
    "<branch-slug>":               # exemplo: "feat-checkout-pix"
      index: integer               # v1.7.0+ — indice cronologico (auto-atribuido pela /track); usado pelo filesystem como {NNN}-{slug}. Ver _core/BRANCH_FOLDER_NAMING.md.
      created_at: "{ISO-8601}"
      base_track: trunk            # de qual track esta branch derivou (sempre trunk em v0.12.0)
      base_at_run: string | null   # run_id do snapshot do grafo no momento da derivacao (null se grafo ausente)
      current_phase: briefing | modeling | sdd | implementing | evolving
      current_wave: null | integer
      waves_completed: integer[]   # ondas concluidas dentro da branch
      dag_completed: integer[]     # ondas com _dag.md na branch
      gates_completed:
        # Estados ricos vs trunk (que so tem passed|null):
        # - inherited: branch nao tocou no gate; aplica ADR canonico do trunk
        # - extend: branch decidiu sobre slot novo (sem invalidar canonico)
        # - reopen: branch invalidou ADR canonico (severidade critical no manifest)
        # - null: branch ainda nao chegou nesse gate
        architecture: inherited | extend | reopen | null
        stack: inherited | extend | reopen | null
      phase_2_completed: inherited | true | false
      sdd_progress:
        deliveries_expected: integer | null   # (v1.138.0+) o denominador; ver trunk
        deliveries_spec: integer
        deliveries_planned: integer
        deliveries_implemented: integer
      last_activity_at: "{ISO-8601}"
      # Flags de ciclo de vida da branch (v1.3.3+) — consumidas por /track-cleanup
      merged: boolean | null         # true quando branch foi mergeada de volta no trunk; null antes do merge
      merged_at: "{ISO-8601}" | null # timestamp do merge (escrito junto com merged: true)
      archived: boolean | null       # true quando branch foi abandonada/arquivada sem merge; null caso contrario
      archived_at: "{ISO-8601}" | null # timestamp do arquivamento (escrito junto com archived: true)

# Thresholds de qualidade do grafo (v0.13.0+ — opcional, override do canonico).
# Ausente: agentes usam canonico de _core/ANCHOR_RESOLUTION_PROTOCOL.md Secao 14.7.
quality_thresholds:                 # opcional
  consecutive_stale_runs:
    high: integer                   # default canonico: 3
    critical: integer               # default canonico: 6
  total_stale_episodes:
    high: integer                   # default canonico: 5
  consecutive_broken_runs:
    critical: integer               # default canonico: 2
  deploy_gate:                      # opcional v1.59.0+ — thresholds estocasticos do deployment_gate_policy (Lente 25)
    regression_rate_max: number     # ex: 0.05 — regression rate maxima do eval para promover a producao
    p95_latency_max_ms: integer     # ex: 2000 — p95 de latencia maxima do componente estocastico
    adversarial_pass_rate_min: number  # ex: 0.90 — taxa minima de aprovacao no golden adversarial
    guardrail_score_min: number     # ex: 0.80 — score minimo do guardrail estocastico (quando aplicavel)
```

---

## Regras de Validacao

1. `project_slug` deve ser kebab-case, sem caracteres especiais.
2. `sibling_folders` deve apontar para pastas existentes.
3. `git_author.name` e `git_author.email` sao obrigatorios — autoria humana exclusiva.
4. **Quando `repositories.project` e `null`, operacoes que exigem remoto sao bloqueadas (v1.9.0+).** Versoes anteriores tinham `repositories.app` + `repositories.brain` separados — v1.9.0+ consolida em um unico campo `project` representando o repo do `{repo-root}/` (raiz do projeto cobrindo brain + app + core/). Migracao automatica via `/migrate-project` (ver `migrations/v1.8.1-to-v1.9.0.md`).
5. `tracks.trunk.current_phase` e o substituto de qualquer campo legado `pipeline_status.current_phase` ou `current_phase` no root — escrita por skills de progresso (gate-arch, gate-stack, model, status, briefing-ingest) e por agentes de pipeline.
6. **`active_track` e bloco obrigatorio.** Se ausente em metadata existente, agentes write-enabled devem auto-migrar para `{ type: trunk, set_at: <now>, set_by: <agent_id>, prior_track: null }` e avisar o usuario. Agentes read-only NAO auto-migram.
7. **`tracks` e bloco obrigatorio em v0.12.0+.** Se ausente em metadata legado (pre-0.12.0), agentes write-enabled devem auto-migrar:
   - Mover qualquer campo de progresso pre-existente (`current_phase`, `current_wave`, `gates_completed`, `phase_2_completed`, `pipeline_status.*`) para `tracks.trunk.<campo correspondente>`.
   - Inicializar `tracks.branches: {}` (vazio).
   - Avisar o usuario explicitamente: "tracks ausente em metadata legado. Auto-migrei progresso para tracks.trunk."
   - Agentes read-only NAO auto-migram; apontam ausencia como pre-requisito faltante.
8. Quando `active_track.type == branch`, `active_track.branch_slug` deve existir em `briefing.active_branches[]` (frontmatter do briefing global). Quebra de invariante bloqueia escrita.
9. Quando `active_track.type == branch`, `tracks.branches[<branch_slug>]` deve existir. Se ausente: skill `/track` ou `evolving-router` (os unicos com permissao de mutar `active_track`) devem inicializar o registro com `current_phase` derivado do filesystem da branch (ou `briefing` por default), `gates_completed: { architecture: inherited, stack: inherited }`, `phase_2_completed: inherited`. Demais agentes que detectam essa ausencia devem ABORTAR e instruir o usuario a rodar `/track <slug>` para registrar a track.
10. Mudanca de `active_track` so e permitida via skill `/track` ou via `evolving-router` quando cria nova branch. Outros agentes nao alteram `active_track`.
11. Toda mudanca de `active_track` move o estado anterior para `prior_track` antes de sobrescrever.
12. **Atualizacao de progresso por track:** todo agente write-enabled que avanca a pipeline (lentes, gates, sdd-slice, sdd-planner, etc.) atualiza `tracks[<active_track resolvida>]` ao terminar seu passo:
   - `tracks.trunk.<campo>` quando `active_track.type == trunk`.
   - `tracks.branches[<branch_slug>].<campo>` quando `active_track.type == branch`.
   - Atualizar `last_activity_at` com `<now>`.
13. **Trunk congelado:** quando `tracks.trunk.gates_completed.architecture == passed` E `tracks.trunk.gates_completed.stack == passed`, o trunk e considerado congelado para briefing — `briefing-ingest` em modo trunk RECUSA ingestao e orienta usar branch.
14. **Estados ricos de gate por branch:** valores validos para `tracks.branches[<slug>].gates_completed.{architecture|stack}`:
    - `inherited`: branch nao tocou no gate; aplica ADR canonico do trunk via fallback (default ao criar branch).
    - `extend`: branch decidiu sobre slot novo via `_mode.md = extend`. ADR `adr-NNN-extend-*.md` registrado.
    - `reopen`: branch invalidou ADR canonico via `_mode.md = reopen`. ADR `adr-NNN-revision-*.md` registrado. Severidade `critical` em `branch-manifest.md#canonical_divergences.adr_invalidations[]`.
    - `null`: branch ainda nao chegou nesse gate.
15. **`base_track` sempre `trunk` em v0.12.0.** Suporte a branches derivadas de branches fica no roadmap.
16. **`base_at_run`** e o `run_id` do snapshot do grafo no momento em que a branch foi criada. Permite que `wave-reviewer` saiba contra qual snapshot do trunk comparar. `null` quando branch criada antes do primeiro `/brain-map rebuild`.

16.1. **Flags de ciclo de vida `merged|merged_at|archived|archived_at` (v1.3.3+).** Em `tracks.branches[<slug>]`, declaram o estado terminal da branch — consumidos por `/track-cleanup` para identificar branches compactaveis. Regras:
    - **Mutuamente exclusivos:** uma branch nao pode estar simultaneamente `merged: true` E `archived: true`. Quebra: severidade `error_init` com mensagem "branch '<slug>' tem merged e archived ambos true — estados sao mutuamente exclusivos".
    - **Co-obrigatoriedade temporal:** quando `merged: true`, `merged_at` deve estar presente em ISO-8601 valido. Idem para `archived: true` e `archived_at`. Quebra: severidade `error_init`.
    - **Imutabilidade pos-set:** uma vez `merged: true | archived: true` setado, nao pode ser revertido para `null` ou para `false` por agentes — apenas operacao manual com human-gate explicito do operador. Razao: branch ja teve seu codigo de aplicacao mergeado/abandonado; reverter o flag nao desfaz o efeito.
    - **Nao bloqueante para `active_track`:** uma branch `merged: true` ainda pode ser a `active_track` corrente (cenario raro de re-revisao pos-merge). `/track-cleanup` apenas oferece compactacao opcional.
    - **Quem escreve:** `evolving-router` (quando confirma merge da branch — Rota de evolucao); skill `/track --mark-merged <slug>` ou `/track --mark-archived <slug>` (operacao manual do operador). Demais agentes: read-only.
    - **Default:** branches recem-criadas tem ambos os flags como `null` (nao `false`) — distincao entre "ainda viva" e "explicitamente arquivada".
17. **`quality_thresholds` (v0.13.0+) e opcional.** Quando ausente, agentes consumidores (`wave-reviewer`, `gap-radar`, `spec-reviewer`, `brain-trend`) usam thresholds canonicos definidos em `_core/ANCHOR_RESOLUTION_PROTOCOL.md` Secao 14.7. Quando presente, **cada subcampo** declarado sobrescreve o canonico; subcampos ausentes mantem default. Ex.: declarar apenas `consecutive_stale_runs.high: 5` mantem `consecutive_stale_runs.critical: 6` (canonico). Caso de uso: projeto com cadencia diferente do default (sprint quinzenal vs daily) — eleva `high` para 5 e `critical` para 10 para nao gerar criticals espurios.

18. **Invariante de monotonicidade de `quality_thresholds` (v0.15.0+ — validacao forte).** Para cada par (`high`, `critical`) declarado em `quality_thresholds`, a relacao `0 < high < critical` deve ser **estritamente** satisfeita. Subcampos `total_stale_episodes.high` e `consecutive_broken_runs.critical` (singletons sem par no canonico) devem ser inteiros positivos. O sub-bloco `deploy_gate` (v1.59.0+) **NAO participa** desta invariante — seus campos sao thresholds absolutos de metrica (maximos/minimos), nao pares `high`/`critical`; cada um deve ser um numero positivo (taxas em `[0,1]`, latencia em ms `> 0`). **Toda agente consumidor (`wave-reviewer`, `spec-reviewer`, `gap-radar`, `brain-trend`) DEVE validar esta invariante como pre-requisito de init**, antes de qualquer scan ou leitura do snapshot. Casos de quebra que abortam operacao com mensagem clara e instrucao de correcao:
    - `high >= critical` em qualquer par: ex. `consecutive_stale_runs: { high: 6, critical: 6 }` ou `{ high: 7, critical: 6 }`. Severidade: `error_init`. Razao: descaracteriza escalada — findings nao podem ser ao mesmo tempo `high` e nao-`critical`.
    - `high <= 0` ou `critical <= 0`: severidade `error_init`. Razao: thresholds nao-positivos invertem a logica de contagem de runs consecutivos.
    - `critical: 0` (mascara desabilitada): severidade `error_init`. Razao: zerar `critical` desabilita silenciosamente a deteccao de drift cronico — agentes passariam a aceitar findings criticos como triviais (cenario de bypass do principio "fonte da verdade"). Para desabilitar threshold, **remover o subcampo** ao inves de zera-lo (ausencia → fallback canonico).
    - `high: 99` ou inteiro irreal acima de 50 runs consecutivos: severidade `warning_init`. Razao: provavel erro de digitacao ou tentativa de mascarar drift cronico. Operacao prossegue, mas warning explicito alerta o usuario.
    - Mensagem canonica de erro:
      ```
      quality_thresholds invalido em {brain_root}/metadata.yaml:
        {subcampo}: high={H}, critical={C}
      Invariante exigida: 0 < high < critical (estritamente).
      Acao: corrigir o valor ou remover o subcampo (ausencia restaura default canonico).
      Default canonico: {valor_canonico_da_secao_14.7}.
      ```

19. **`last_external_edit_detected_at` (v0.15.0+ — opcional, foresight contra hook miss).** Campo no root do `metadata.yaml`. Atualizado pelo `brain-map` durante `rebuild` quando detecta artefato com `mtime` posterior ao `generated_at` do snapshot anterior MAS sem entrada correspondente em `stale_transitions[]`/`broken_transitions[]` recentes (sinal de edicao feita fora de Claude Code que nao disparou o hook). 
    ```yaml
    last_external_edit_detected_at: "{ISO-8601}"        # quando brain-map detectou pela ultima vez edicao externa
    last_external_edit_artifacts: ["path1.md", ...]     # artefatos com mtime suspeito (cap 10)
    ```
    Skills `/sync`, `/wave-review`, `/spec-review`, `/plan`, `/implement` leem este campo no init. Se `last_external_edit_detected_at` esta dentro das ultimas 24h E o agente vai consumir snapshot, emitir warning **uma vez por sessao**:
    ```
    Edicao externa detectada no Brain em {timestamp}. Snapshot pode estar defasado.
    Artefatos suspeitos: {lista}
    Recomendacao: rodar /brain-map rebuild antes de prosseguir.
    ```
    Warning nao bloqueia operacao (usuario pode estar ciente). Apos `/brain-map rebuild` bem-sucedido, brain-map limpa os campos.

20. **`product_locales` (v1.0.0+) — bloco obrigatorio com bloqueio de avanco para Onda 0.**
    - **Quando ausente em metadata novo (criado por `project-init` v1.0.0+):** o `project-init` sempre captura o bloco no fluxo de inicializacao. Usuario pode adiar a captura, mas o `briefing-radar` **bloqueia liberacao de readiness para a Onda 0** ate o bloco estar preenchido. Mensagem canonica do briefing-radar:
      ```
      Bloqueio de readiness: metadata.yaml#product_locales ausente.
      Idioma do produto e configuracao obrigatoria antes de iniciar a modelagem.
      Acao: rodar /init para capturar product_locales, ou editar metadata.yaml manualmente.
      ```
    - **Quando ausente em metadata legado (pre-1.0.0):** agentes write-enabled NAO auto-migram com valores fabricados. Em vez disso, ao detectarem ausencia, **abortam a operacao corrente** e instruem o usuario:
      ```
      product_locales ausente em metadata.yaml (projeto criado pre-v1.0.0).
      Bloco e obrigatorio em v1.0.0+ para liberar avanco do briefing.
      Acao: rodar /migrate-project para capturar idioma do produto.
      ```
    - **Validacao de campos:**
      - `primary`: codigo BCP-47 nao-vazio (ex.: "pt-BR"). Validacao por regex `^[a-z]{2,3}(-[A-Z]{2})?$` permissiva — nao valida lista exaustiva, mas bloqueia obviamente invalido (ex.: "portugues", "br_pt").
      - `supported`: array nao-vazio de codigos BCP-47; DEVE incluir `primary`. Quebra: severidade `error_init`, mensagem "primary nao consta em supported[]".
      - `expansion_strategy`: enum `i18n_via_branches` ou `i18n_in_trunk`. Quebra: severidade `error_init`.
    - **Quem pode atualizar `product_locales`:**
      - `project-init` na inicializacao (escrita inicial).
      - Skill `/migrate-project` para metadados legados.
      - `evolving-router` ao **mergear** uma branch `i18n-*`: propaga `intent.i18n_targets[]` para `supported[]` (apenas adiciona; nao remove). Mudanca em `primary` requer branch com `purpose: replace` e human-gate enfatico em duas etapas.
    - **Imutabilidade de `primary`:** `primary` nao muda fora de branch com `purpose: replace`. Tentativa de alteracao silenciosa: severidade `critical` no `wave-reviewer`.

21. **`applications` (v1.2.0+) — bloco obrigatorio com bloqueio de modelagem das lentes do Grupo B/C.**
    - **Quando ausente em metadata novo (criado por `project-init` v1.2.0+):** o `project-init` sempre captura o bloco no fluxo de inicializacao. Operador pode adiar a captura, mas as lentes do **Grupo B** (per-aplicacao: 22, 12, 13, 17, 23, 25, 19, 8, 21, 3) e **Grupo C** (per-aplicacao + per-cliente: 5, 6, 7, 29, 31) **bloqueiam** a primeira modelagem ate o bloco estar preenchido. Mensagem canonica do agente de lente:
      ```
      Bloqueio de modelagem: metadata.yaml#applications ausente.
      Lente do Grupo B/C exige catalogo de aplicacoes para estruturar particao
      `applications/{backend|frontend|services}/{services|clients}/{discriminador}.md`
      conforme Princípio 18.
      Acao: rodar /migrate-project para capturar applications, ou editar metadata.yaml manualmente.
      ```
    - **Quando ausente em metadata legado (pre-1.2.0):** agentes write-enabled NAO auto-migram com valores fabricados. Em vez disso, ao detectarem ausencia em fluxo que toca lente de Grupo B/C, **abortam a operacao corrente** e instruem o operador:
      ```
      applications ausente em metadata.yaml (projeto criado pre-v1.2.0).
      Bloco e obrigatorio em v1.2.0+ para lentes per-aplicacao e per-cliente.
      Acao: rodar /migrate-project para capturar topologia de aplicacoes.
      ```
    - **Validacao de campos:**
      - `backend.services[]` e array nao-vazio. Cada item deve ter `id` (kebab-case, regex `^[a-z][a-z0-9-]*$`), `name`, `responsibilities[]` (≥1 item). Severidade `error_init` em quebra.
      - `frontend.clients[]` pode ser vazio em projeto puramente backend (raro). Quando presente, cada item deve ter `id` (kebab-case unico), `name`, `platforms[]` (≥1), `responsibilities[]` (≥1).
      - `services.workers[]` opcional; pode ser vazio. Quando presente, cada item deve ter `id` (kebab-case unico em sua camada), `name`, `responsibilities[]` (≥1).
      - **Unicidade de `id`:** `id` deve ser unico dentro de sua camada (`backend.services[]`, `frontend.clients[]`, `services.workers[]`). Colisao: severidade `error_init`.
    - **Quem pode atualizar `applications`:**
      - `project-init` na inicializacao (escrita inicial).
      - Skill `/migrate-project` para metadados legados ou para adicionar/atualizar aplicacoes.
      - `evolving-router` ao mergear branch que adiciona `id` novo: append em `applications.<camada>.<lista>[]` (apenas adiciona; nao remove). Remocao de aplicacao requer branch com `purpose: replace` e human-gate enfatico em duas etapas.
      - Demais agentes: read-only sobre `applications`. Lentes do Grupo B/C consomem o catalogo para resolver discriminadores de particao.
    - **Imutabilidade de `id` apos primeiro uso:** uma vez que uma aplicacao `id` foi referenciada por `branch-manifest.md#intent.applications_in_scope[]` ou por path de modelagem materializado (`modeling/.../applications/{camada}/{lista}/{id}.md`), seu `id` torna-se imutavel. Renomear um `id` exige uma branch com `purpose: replace` + human-gate enfatico em duas etapas + propagacao por `gap-radar` (raro). (Distinto do **rebrand de identidade de marca** — re-run de `/brand` via Rota F do `evolving-router`, v1.66.0+ — que reprojeta `core/brand/` e nao renomeia `id` de aplicacao.)

22. **`plugin_version_history[]` e `last_successful_migration` (v1.3.3+) — registro canonico da cadeia de migracoes aplicadas.**
    - **Estrutura no metadata:**
      ```yaml
      plugin_version_history:                  # append-only, ordem cronologica
        - version: "{X.Y.Z}"                   # versao do plugin nesse ponto da historia
          detected_at: "{ISO-8601}"            # quando o agente registrou (project-init, /migrate-project ou rollback)
          action: string                       # enum: "init" | "migration_to_{X.Y.Z}" | "rollback_from_{X.Y.Z}" | "manual_edit"
        - version: "1.3.3"
          detected_at: "2026-04-30T12:00:00Z"
          action: "migration_to_1.3.3"
      last_successful_migration:               # null se projeto nunca migrado (apenas init)
        from_version: "{X.Y.Z}"                # versao de partida da ultima migracao concluida
        to_version: "{X.Y.Z}"                  # versao de chegada
        completed_at: "{ISO-8601}"
        migration_doc: "migrations/v{X.Y.Z}-to-v{X.Y.Z}.md"
      ```
    - **Quando ausente em metadata legado (pre-1.3.3):** agentes write-enabled NAO bloqueiam — auto-inicializam com `plugin_version_history: [{ version: <plugin_version atual>, detected_at: <agora>, action: "manual_edit" }]` e `last_successful_migration: null`. Aviso unico: "Inicializei plugin_version_history retroativamente porque o campo estava ausente. Migracoes futuras ja serao rastreadas."
    - **Imutabilidade de `plugin_version_history[]`:** entradas existentes nao podem ser editadas ou removidas — o array e append-only. Tentativa de edicao destrutiva: severidade `critical` no `wave-reviewer` e `gap-radar`.
    - **Rotacao do historico (v1.91.0+) — o mesmo eixo do log de iteracoes.** `plugin_version_history[]` e append-only e vive no `metadata.yaml`, que **nao e `.md`** e por isso escapa do teto do P19 — mas e lido por **praticamente todo agente write-enabled** para resolver a track ativa. Um lastro que so cresce e pago em **toda** invocacao: um caso medido chegou a **343 kB**, e cada leitura de `active_track` carregava a historia inteira junto.
      - **Faixa de aviso:** o `brain_rebuild.py` emite `substrate_ceiling_approaching` para o `metadata.yaml` a partir de 80% do teto de 50.000 bytes. Report-only — nao fecha portao.
      - **A cura NAO e truncar.** As entradas antigas continuam sendo verdade auditavel; o que muda e onde elas moram. **O indice fica, a historia vai para artefato proprio:** o `metadata.yaml` preserva a **entrada corrente** (a versao em vigor) e `last_successful_migration`; o restante e movido, na ordem, para `{brain}/operational/logs/plugin-version-history.md` com `growth: append_only` no header. A imutabilidade do array e preservada — mover nao e editar, e o destino tambem e append-only.
      - **Preventivo, nunca na travessia.** Como no `## Historico de Iteracoes` do briefing, a rotacao acontece **antes** da colisao, e nao no meio da operacao que a provoca.
    - **Coerencia com `plugin_version`:** o ultimo elemento de `plugin_version_history[]` deve ter `version == plugin_version` (root). Quebra: severidade `error_init` na proxima leitura por agente write-enabled, com mensagem instruindo `/migrate-project` para reconciliar.
    - **Coerencia com `last_successful_migration`:** quando `last_successful_migration != null`, `last_successful_migration.to_version` deve ser igual a `plugin_version`. Quebra: severidade `error_init`.
    - **Quem escreve:**
      - `project-init` na inicializacao: cria `plugin_version_history: [{ version: <plugin_version>, detected_at: <agora>, action: "init" }]` e `last_successful_migration: null`.
      - `/migrate-project` (e agente `migrate-project`) ao concluir cada migracao individual: append em `plugin_version_history[]` com `action: "migration_to_{to}"` e atualiza `last_successful_migration` integralmente.
      - `/migrate-project` em rollback: append com `action: "rollback_from_{X}"` e ajusta `last_successful_migration` para a entrada anterior na cadeia (ou `null`).
      - Demais agentes: read-only.

23. **`core_drift_thresholds` (v1.8.0+) — bloco opcional para customizar deteccao de drift Brain x core/.**
    - **Defaults canonicos:** declarados em `_core/CORE_FOLDER_PROTOCOL.md#thresholds-de-drift-defaults-canonicos`. Bloco inteiro ausente = usa defaults — comportamento normal e recomendado para a maioria dos projetos.
    - **Quando customizar:** projeto com cadencia de release muito diferente da default (ex.: produto com releases semanais quer thresholds mais apertados; produto com releases trimestrais quer thresholds mais relaxados).
    - **Estrutura canonica:**
      ```yaml
      core_drift_thresholds:                   # opcional v1.8.0+
        info:
          semver_max_patches_behind: 1
          days_max_without_update: null        # null = nao dispara info por tempo
        medium:
          semver_max_minor_behind: 1
          days_max_without_update: 7
        high:
          semver_min_minor_behind: 2
          days_min_without_update: 30
        critical:
          semver_min_major_behind: 1
      ```
    - **Semantica do calculo:** severidade final = `max(severidade_versao, severidade_tempo)`. Cada threshold tem dois sub-criterios alternativos (semver atras OU dias sem update); satisfazer um e suficiente para acionar aquela severidade. Customizacao parcial e suportada — operador pode redefinir apenas um nivel (ex.: so `medium`), demais herdam defaults.
    - **Quem pode escrever:** apenas o operador via edicao manual. Plugin nao auto-popula este bloco.
    - **Quem le:** `brain-map` (passo 11.6.5 ao computar `core_drift_index[]`), `briefing-radar` (passo 4.5 ao emitir finding `core_drift`), `gap-radar` (passo 7 ao emitir `core_drift_gaps`).
    - **NAO bloqueante:** drift detectado NUNCA forca `readiness_score = 0.0`. Findings `core_drift` sao alertas, nao bloqueios. Detalhe em `_core/CORE_FOLDER_PROTOCOL.md`.

24. **`canonization_alert_thresholds` (v1.13.0+) — bloco opcional para customizar avisos de canonizacao no Empirical.**
    - **Defaults canonicos:** declarados em `_core/EMPIRICAL_PROTOCOL.md#estado-pre-canonical-com-aviso-de-tempo`. Bloco inteiro ausente = usa defaults (warning_days: 14, elevated_days: 30, disable_all_alerts: false).
    - **Quando customizar:** projeto com cadencia de validacao empirica muito diferente da default (ex.: projeto de pesquisa exploratoria quer thresholds relaxados; projeto de delivery rapido quer thresholds apertados).
    - **Estrutura canonica:**
      ```yaml
      canonization_alert_thresholds:           # opcional v1.13.0+
        warning_days: 14                       # aviso apos N dias em pre-canonical
        elevated_days: 30                      # aviso elevado apos N dias
        disable_all_alerts: false              # opt-out global do projeto
      ```
    - **Override por artefato:** mesmo com thresholds do projeto definidos, operador pode silenciar artefato individual via `silence_canonization_alert: true` no header OR estender prazo via `canonization_alert_extended_until: "{ISO-8601}"` no header.
    - **Quem pode escrever:** apenas o operador via edicao manual. Plugin nao auto-popula este bloco.
    - **Quem le:** `empirical-bootstrap` (modo `--status`), `project-structure-curator` (coluna Estado da tabela "Pasta core/" no AGENTS.md raiz — CLAUDE.md symlink, v1.29.0+).
    - **NAO bloqueante:** avisos NUNCA forcam bloqueio operacional. Sao apenas alertas de cadencia. Detalhe em `_core/EMPIRICAL_PROTOCOL.md`.

25. **`empirical_custom_archetypes` (v1.13.0+, renomeado em v1.15.0; alias preservado: `empirico_custom_archetypes`) — catalogo customizado de arquetipos do Empirical.**
    - **Defaults canonicos:** lista vazia OR ausente = apenas os 13 canonicos A-M (definidos em `_core/EMPIRICAL_PROTOCOL.md#catalogo-de-arquetipos-canonicos-a-m`).
    - **Quando customizar:** projeto com tipo de prova empirica recorrente que NAO se encaixa em nenhum dos 13 canonicos (ex.: hardware embarcado especifico, dominio extremamente especializado, padroes proprios da empresa).
    - **Estrutura canonica:** ver bloco YAML no schema acima. Cada entrada e dict com `code`, `name`, `triggers[]`, `suggested_structure{base, subdirs}`, `conventions?`, `example_reference?`.
    - **Convencao de codigo:** recomendado prefixo `X1`, `X2`, `X3`... para nao colidir com os canonicos A-M.
    - **Precedencia:** arquetipos customizados sao detectados ANTES dos canonicos pelo agente `empirical-bootstrap`. Permite override de comportamento padrao (ex.: redefinir o que dispara arquetipo F=AI/LLM).
    - **Quem pode escrever:** apenas o operador via edicao manual. Plugin nao auto-popula este bloco.
    - **Quem le:** `empirical-bootstrap` (passo 4.1 — carrega catalogo ao iniciar deteccao).
    - **Validacao formal:** schema em `schemas/core/empirical-archetype-schema.md` — `plugin-coherence-check` categoria P pode validar conformidade.
    - **Compatibilidade reversa:** projetos materializados v1.13.0–v1.14.0 podem ter o campo legado `empirico_custom_archetypes`. `empirical-bootstrap` aceita ambos os nomes (le primeiro `empirical_custom_archetypes`, fallback para `empirico_custom_archetypes` legado). `/migrate-project` renomeia automaticamente.

26. **`substrate_filename_mode` (v1.29.0+) — bloco opcional, enum estrito.**
    - **Valores validos:** `symlink` (default) ou `copy`. Qualquer outro valor: severidade `error_init`, mensagem "substrate_filename_mode invalido — valores aceitos: symlink | copy".
    - **Ausente = default `symlink`:** AGENTS.md e o arquivo fisico real; CLAUDE.md e symlink relativo no mesmo diretorio. Comportamento canonico v1.29.0+.
    - **`copy` (fallback INV-6):** para filesystems sem suporte a symlink (alguns Windows/CI, `git core.symlinks=false`, extracao de zip). CLAUDE.md vira arquivo REAL re-sincronizado de AGENTS.md a cada run. `project-init` faz auto-downgrade para `copy` quando a sondagem de symlink falha; override manual permitido.
    - **Quem escreve:** `project-init` na inicializacao (escrita inicial, default `symlink` ou auto-downgrade `copy`); `/migrate-project` ao migrar projeto legado (`v1.28.0-to-v1.29.0`). Demais agentes: read-only.
    - **Detalhe canonico:** `_core/SUBSTRATE_FILENAME_PROTOCOL.md`.

27. **`multiprovider_enabled[]` (v1.29.0+) — bloco opcional, lista de providers.**
    - **Estrutura:** array de strings com codigos de provider (ex.: `["claude", "opencode", "codex"]`). Ausente OR vazio = apenas `claude` (comportamento legado pre-v1.29.0).
    - **Semantica:** declara quais CLIs leem o mesmo substrato AGENTS.md nativamente. OpenCode e Codex leem AGENTS.md nativo; Claude Code le CLAUDE.md (symlink -> AGENTS.md).
    - **Quem escreve:** `project-init` na inicializacao; `/migrate-project` (`v1.28.0-to-v1.29.0`). Demais agentes: read-only.

---

## Limitacoes Operacionais Conhecidas

### Sem concorrencia multi-sessao (Foresight — v0.12.1+)

Este schema e projetado para operacao **single-session**: um unico terminal de Claude Code por projeto por vez. `metadata.yaml` e editado por agentes e skills via Edit cirurgico (sem lock de arquivo). Dois terminais de Claude Code operando simultaneamente sobre o mesmo `metadata.yaml` (mesmo que em `active_track` diferentes) podem produzir corrupao de YAML por escrita concorrente — um terminal sobrescreve a escrita do outro.

**Sintoma:** `metadata.yaml` fica com indentacao quebrada ou campos duplicados apos operacao simultanea.

**Resolucao:** se ocorrer, restaurar `metadata.yaml` a partir do git (`git checkout {slug}-brain/metadata.yaml`) e repetir o progresso manualmente (ou via `/track` para re-derivar do filesystem).

**Recomendacao:** trabalhar branches em paralelo de forma sequencial — concluir o trabalho em uma branch, trocar para outra via `/track`, trabalhar, voltar. Nunca dois terminais concorrentes no mesmo projeto.

---

## Compatibilidade com versoes anteriores

- **Pre-0.4.0:** `active_track` ausente → auto-migrar para trunk (regra 6).
- **0.4.0 a 0.11.x:** progresso flat no root (`current_phase`, `current_wave`, etc.) ou nested em `pipeline_status.*` → auto-migrar para `tracks.trunk.*` (regra 7). Branches que existiam apenas no filesystem (sem registro no metadata) sao detectadas pela skill `/track <slug>` quando o usuario muda para elas — registro inicializado on-demand (regra 9).
- **0.12.0+:** schema canonico desta versao. `tracks` obrigatorio.

---

## `pending_overrides[]` — agregado de overrides de REVIEW (v1.79.0+ no schema)

```yaml
pending_overrides:                # AGREGADO — escritor unico: /sync (§7.1). Leitor: /status (7.0.1).
  - finding_ref: string           # o finding de wave-review/spec-review coberto
    source_report: string         # ancora do relatorio que registrou o override
    severity: critical | high | medium | low
    justification: string
    granted_at: "{ISO-8601}"
    expires_at: "{ISO-8601}"
    status: active | expiring_soon | expired   # derivado do TTL na leitura
```

> **Por que este bloco existe (v1.79.0).** `/sync` escrevia `pending_overrides[]` e `/status` o lia desde a v1.4.2, e **o schema nao o declarava** — um campo com escritor, leitor e nenhum contrato. Somado a `tracks[].overrides[]` (escrito por `/dag`, `/model` e `/phase2`), eram **dois campos orfaos e cinco skills** operando sobre estrutura nao especificada. A classe e a mesma que o plugin vem fechando desde a v1.64.0: **declarado numa ponta, nao cabeado na outra** — aqui, cabeado nas duas pontas e declarado em nenhuma.
>
> **Distincao canonica:** `tracks[].overrides[]` cobre **gate** (arquitetura/stack — a decisao de avancar sem o gate fechado); `pending_overrides[]` cobre **finding de review**. Os dois tem TTL e os dois expiram; nenhum dos dois se apaga ao expirar — expirado e um **estado**, e o `/status` o exibe como tal.

## Mapa de quem escreve em `tracks`

| Agente / Skill | Atualiza |
|---|---|
| `project-init` | Inicializa `tracks.trunk` com `current_phase: briefing`, `waves_completed: []`, gates `null`, sdd_progress zerados. |
| `briefing-ingest` (modo trunk) | Atualiza `tracks.trunk.last_activity_at`. |
| `briefing-ingest` (modo branch) | Atualiza `tracks.branches[<slug>].last_activity_at`. |
| `decision-axes-gate` | Adiciona onda corrente em `tracks[<active>].dag_completed[]`. |
| Lente (lens-XX) | Quando ultima lente de uma onda fecha, adiciona onda em `tracks[<active>].waves_completed[]`. |
| `architecture-gate` | Trunk: `tracks.trunk.gates_completed.architecture: passed`. Branch: `tracks.branches[<slug>].gates_completed.architecture: extend|reopen` conforme `_mode.md`. |
| `stack-gate` | Trunk: `tracks.trunk.gates_completed.stack: passed`. Branch: `tracks.branches[<slug>].gates_completed.stack: extend|reopen` conforme `_mode.md`. |
| `phase-2-orchestrator` (via `/phase2`) | Trunk: `tracks.trunk.phase_2_completed: true` ao concluir as **12 pos-gate + as 3 da Onda 8** (v1.101.0+ — nunca antes de a Onda 8 existir). Branch: `tracks.branches[<slug>].phase_2_completed: true` (completo) ou `false` (em andamento) — transita de `inherited` para `false` ao primeiro delta, e para `true` ao concluir. Nunca volta para `inherited`. |
> **(v1.138.0+) `deliveries_expected` — o denominador que faltava.** Os tres contadores de `sdd_progress` sao derivados desde a v1.34.0, e corretos: eles contam **o que existe**. Nenhum deles dizia **de quantos** — `deliveries_spec: 12` de quantas?
>
> A consequencia estava em producao: o `/status` sugere go-live quando `deliveries_implemented >= deliveries_planned`, **um denominador que e o proprio numerador**. Um projeto que recortou 3 fatias de uma modelagem que implicava 18 recebia *"todas as entregas planejadas implementadas"*.
>
> `deliveries_expected` e derivado de `len(delivery_map)` no `sdd/_decomposition/_map.md`. **`null` quando nao ha mapa** — e `null` e informacao: significa Rota B declarada, nao zero.

| `sdd-slice` (via `/spec`) | **NAO incrementa `deliveries_spec` a mao (v1.34.0+):** o contador e DERIVADO pelo `brain-map` (conta nodes `sdd:slice-spec-*` da track ativa). Atualiza apenas `current_phase: sdd` e `last_activity_at`. |
| `sdd-planner` (via `/plan`) | **NAO incrementa `deliveries_planned` a mao (v1.34.0+):** DERIVADO pelo `brain-map` (nodes `sdd:impl-plan-*` da track ativa). Atualiza apenas `current_phase: sdd` e `last_activity_at`. |
| `impl-orchestrator` (via `/implement`) | **NAO incrementa `deliveries_implemented` a mao (v1.34.0+):** DERIVADO pelo `brain-map` (deliveries cujas tasks estao todas `done`, escopado a track ativa em v1.58.0+). Marca a task como `done` (task-schema regra 17), atualiza `current_phase: implementing` e `last_activity_at`. |
| `evolving-router` (criar branch) | Insere `tracks.branches[<novo-slug>]` com `index: <max_index + 1>` (v1.7.0+ — proximo indice cronologico monotonico), `current_phase: briefing`, gates `inherited`, `phase_2_completed: inherited`, `base_track: trunk`, `base_at_run: <ultimo run_id ou null>`, `merged: null`, `archived: null`. Materializa pasta filesystem como `{NNN}-{slug}` na fase correspondente. |
| `evolving-router` (apos confirmar merge da branch — v1.3.3+) | Define `tracks.branches[<slug>].merged: true` e `merged_at: <ISO-8601>`. Idempotente: ja merged → no-op com aviso. Removido tambem de `briefing.active_branches[]` (ja existente). |
| `/track <slug>` | Se `tracks.branches[<slug>]` ausente mas slug consta em `briefing.active_branches[]`: inicializa registro derivando `current_phase` do filesystem (passos avaliados via glob `*/branches/*-<slug>/` em cada fase, na ordem: tem `specs/branches/*-<slug>/`? `sdd/branches/*-<slug>/`? `gates/branches/*-<slug>/stack/`? `gates/branches/*-<slug>/architecture/`? `modeling/branches/*-<slug>/wave-N/`? caso contrario: `briefing`). Tambem auto-atribui `index` se ausente — proximo `max_index + 1`. |
| `/track --mark-merged <slug>` (v1.3.3+) | Operacao manual do operador. Define `merged: true` + `merged_at: <now>` quando `evolving-router` nao chegou a registrar (ex.: merge feito fora do plugin). Aborta se branch ja `archived: true`. |
| `/track --mark-archived <slug>` (v1.3.3+) | Operacao manual. Define `archived: true` + `archived_at: <now>` para branches abandonadas sem merge. Aborta se branch ja `merged: true`. |
| `/track-cleanup` | Read-only sobre os flags. Filtra branches com `merged == true OR archived == true` para oferecer compactacao. Nao escreve em `tracks` — apenas reorganiza pastas no filesystem com aprovacao do operador. |
| `/status` | Read-only — le `tracks[<active>]` e reporta progresso da track corrente. Flag `--all-tracks` reporta tudo. |

---

## Mapa de quem escreve em `applications` (v1.2.0+)

| Agente / Skill | Atualiza |
|---|---|
| `project-init` | Cria bloco `applications` na inicializacao via captura humana (backend.services[], frontend.clients[], services.workers[]). Apenas escrita inicial. |
| `/migrate-project` | Para projetos legados (pre-1.2.0) sem o bloco, ou para adicionar nova aplicacao manualmente: captura humana e grava/atualiza o bloco. Nao sobrescreve sem confirmacao. |
| `evolving-router` (ao mergear branch que adiciona aplicacao nova) | Append em `applications.<camada>.<lista>[]` quando `branch-manifest.md#intent` declara nova aplicacao em escopo. Apenas adiciona; nao remove. |
| Demais agentes | Read-only sobre `applications`. Lentes do Grupo B/C leem para resolver discriminadores de particao. Spec-reviewer e wave-reviewer leem para detectar `application_scope_drift`. |

---

## Mapa de quem escreve em `product_locales` (v1.0.0+)

| Agente / Skill | Atualiza |
|---|---|
| `project-init` | Cria bloco `product_locales` na inicializacao do projeto via captura humana (primary BCP-47, supported, expansion_strategy). Apenas escrita inicial. |
| `/migrate-project` | Para projetos legados (pre-1.0.0) sem o bloco: captura humana e grava o bloco. Nao sobrescreve se ja presente. |
| `evolving-router` (ao mergear branch `i18n-*`) | Adiciona locales declarados em `branch-manifest.md#intent.i18n_targets[]` ao `product_locales.supported[]` (apenas append; nao remove). Nunca toca em `primary`. Nunca toca em `expansion_strategy`. |
| `evolving-router` (ao mergear branch com `purpose: replace` afetando idioma) | Pode atualizar `primary` (evento serio com human-gate enfatico em duas etapas, justificativa registrada em `canonical_divergences`). |
| Demais agentes | Read-only sobre `product_locales`. Nao auto-migram nem reescrevem. Quando ausente: abortam com mensagem instruindo `/migrate-project`. |

---

## `phase_2_completed`: 12 + 3, e nao 15 de uma vez (v1.101.0+)

O Stack Decision Gate fecha **entre a Onda 7 e a Onda 8**. Das 15 lentes que recebem delta de Fase 2, **tres — 8 (Testes), 18 (Evolucao) e 32 (Static Code Quality) — pertencem a Onda 8** e, no instante em que o gate fecha, **ainda nao existem**. O contrato exigia as 15 para `phase_2_completed: true`, o que o tornava **estruturalmente false no unico ponto do fluxo em que ele e avaliado**.

O desfecho nao e teorico: o campo governa a transicao para o SDD. Um booleano que **nao pode** ser verdadeiro no momento em que e consultado nao bloqueia nada — ele treina o operador a passar por cima, e um portao que se aprende a ignorar deixou de ser portao.

**O contrato passa a ter duas metades, porque a realidade tem duas:**

```
phase_2_progress.post_gate_lenses  # as 12 alcancaveis logo apos o Stack Gate
phase_2_progress.wave_8_lenses     # as 3 que dependem de a Onda 8 ter rodado
phase_2_completed = (post_gate_lenses == 12 and wave_8_lenses == 3)
```

- **`post_gate_lenses == 12`** e a condicao que libera o trabalho pos-gate. E o que o fluxo realmente queria checar.
- **`wave_8_lenses == 3`** so e avaliavel depois da Onda 8, e nao ha nada a corrigir nisso: e a ordem correta do pipeline.
- `phase_2_completed` continua existindo e continua significando *"as 15"* — mas agora e **derivado**, e o consumidor que precisa da metade pos-gate consulta a metade pos-gate.

**A regra transferivel:** *um campo agregado cujas parcelas se tornam verdadeiras em momentos diferentes do pipeline precisa expor as parcelas.* Agregar sem expor produz um campo que e falso durante toda a janela em que alguem precisa dele — que e a definicao de inutil, com o agravante de parecer rigoroso.

## Exemplo: projeto com duas branches paralelas

```yaml
# meu-saas-brain/metadata.yaml
project_slug: meu-saas
sibling_folders: { app: meu-saas-app, brain: meu-saas-brain }
repositories: { project: "git@github.com:org/meu-saas.git" }   # v1.9.0+ single-repo
git_author: { name: "Maria Souza", email: "maria@example.com" }
created_at: "2026-01-15T10:00:00Z"
plugin_version: "1.0.0"

product_locales:
  primary: "pt-BR"
  supported: ["pt-BR", "en-US"]      # rodada inicial em PT/EN
  expansion_strategy: i18n_via_branches

active_track:
  type: branch
  branch_slug: feat-pix
  set_at: "2026-04-28T14:00:00Z"
  set_by: track-skill
  prior_track:
    type: branch
    branch_slug: feat-mobile
    deactivated_at: "2026-04-28T14:00:00Z"

tracks:
  trunk:
    current_phase: evolving
    current_wave: null
    waves_completed: [0, 1, 2, 3, 4, 5, 6, 7, 8]
    dag_completed: [0, 1, 2, 3, 4, 5, 6, 7, 8]
    gates_completed: { architecture: passed, stack: passed }
    phase_2_completed: true
    sdd_progress: { deliveries_spec: 12, deliveries_planned: 10, deliveries_implemented: 8 }
    last_activity_at: "2026-04-20T11:30:00Z"
  branches:
    feat-pix:
      created_at: "2026-04-22T09:00:00Z"
      base_track: trunk
      base_at_run: "run-2026-04-22-A1B2"
      current_phase: sdd
      current_wave: null
      waves_completed: [3]            # branch so reprocessou Lente 14 (Coupling) — fechou Onda 3 esparsa
      dag_completed: [3]
      gates_completed: { architecture: extend, stack: extend }
      phase_2_completed: inherited
      sdd_progress: { deliveries_spec: 2, deliveries_planned: 1, deliveries_implemented: 0 }
      last_activity_at: "2026-04-28T13:45:00Z"
    feat-mobile:
      created_at: "2026-03-10T15:00:00Z"
      base_track: trunk
      base_at_run: "run-2026-03-10-X9Y8"
      current_phase: modeling
      current_wave: 4
      waves_completed: [3]
      dag_completed: [3, 4]
      gates_completed: { architecture: extend, stack: null }
      phase_2_completed: false
      sdd_progress: null
      last_activity_at: "2026-04-25T16:00:00Z"
```

Nesse exemplo: usuario alternou de `feat-mobile` para `feat-pix`. Cada branch carrega seu proprio progresso. `/status` reporta `feat-pix` (track ativa) por default.
