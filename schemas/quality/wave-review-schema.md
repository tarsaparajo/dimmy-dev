# Schema: Wave Review (Revisao Semantica de Onda)

**Tipo:** Schema de saida estruturada
**Consumidores:** wave-reviewer agent, skill /wave-review
**Fase:** Modeling (apos cada onda completa)
**Catalogo canonico de EdgeType:** `schemas/_graph/edge-schema.md` (Secao "Catalogo de Tipos") — fonte unica para todos os valores aceitos em `manual_edges[].type`.

> **Convencao canonica de paths de branch (v1.7.0+):** todos os paths `branches/{slug}/`, `branches/{branch-slug}/` ou `branches/{branch_slug}/` referenciados neste schema devem ser interpretados como `branches/{NNN}-{slug}/` no filesystem real (NNN = indice cronologico zero-padded). O `branch_slug` canonico (sem prefixo) e a identidade. Path resolution via `metadata.yaml#tracks.branches[{slug}].index` ou glob `branches/*-{slug}/`. Ver `_core/BRANCH_FOLDER_NAMING.md`.

---

## Posicao no fluxo

O `wave-reviewer` e acionado apos uma onda ter sido modelada. Diferente do `gap-radar` (que e estrutural — completude de campos, ancoras, refs), o `wave-reviewer` e **semantico**: compara o conteudo da onda com:

- Briefing da track ativa.
- Briefing consolidado (quando track e branch).
- Ondas anteriores na track ativa.
- Ondas correspondentes do trunk canonico (quando track e branch).
- `_dag.md` da onda corrente.
- ADRs do Architecture Gate (e Stack Gate quando aplicavel).

Produz relatorio com **achados classificados por categoria e severidade**. Operador consultivo: bloqueia somente quando ha `critical`, com opcao de override registrado.

---

## Estrutura (YAML)

```yaml
---
id: "wave-review-{wave-number}-{ISO-8601-timestamp}"  # ou "wave-review-phase-2-{ISO-8601-timestamp}"
type: wave-review
review_scope: wave | phase_2        # v1.101.0+ — default `wave` (retrocompativel)
wave: integer | null                # 0..8 quando `review_scope: wave`; NULL em `phase_2`
waves_touched: [integer] | null     # v1.101.0+ — obrigatorio quando `review_scope: phase_2`:
                                    #   as ondas cujas lentes receberam delta (a Fase 2 e
                                    #   TRANSVERSAL — nao pertence a onda nenhuma)
status: completed
created_at: "{ISO-8601}"
project_slug: "{project-slug}"
active_track:
  type: trunk | branch
  branch_slug: string | null

# Frontmatter Padrao do Grafo (referenciar schemas/_graph/edge-schema.md + schemas/_graph/graph-snapshot-schema.md)
sources:                            # ondas + briefing + DAG + gates revisados
  - path: string
    type: lens | dag | gate_adr | briefing | other
    description: string
consumers: []                       # back-filled — geralmente vazio (review e folha)
manual_edges: []

# --- Canal de ENTRADA de achado (v1.77.0+) ---------------------------------
# Devolucoes deste relatorio para os artefatos COMPETENTES para absorve-las.
# O motor materializa cada entrada como edge `finding_returned_to` + linha em
# `edge_finding_meta`. Ate a v1.76.1 o EdgeType era inerte (sem extrator) e o
# CHECK da tabela o recusava.
findings_returned:
  - to: string                  # artefato-alvo; `path.md#secao` e uma devolucao
                                #   DISTINTA de `path.md` (a secao compoe a
                                #   identidade do edge desde a v1.77.0)
    finding_ref: string         # o finding deste relatorio que esta sendo devolvido
    finding_state: aberto | parcial | absorvido | recusado
                                #   v1.98.0+ — DERIVADO das `action_state[]` do
                                #   finding correspondente, nao escrito a mao.
                                #   `parcial` e o quarto valor que faltava: sem
                                #   ele, um achado com 2 de 3 acoes feitas so
                                #   tinha saidas que mentem em direcoes opostas.
    refusal_rationale: string | null   # OBRIGATORIO quando `recusado` — sem ele o
                                #   motor NORMALIZA para `aberto` (recusa sem
                                #   racional e omissao com aparencia de decisao)
    open_rationale: string | null      # v1.114.0+ — OBRIGATORIO quando `aberto` ha
                                #   mais de um ciclo. `refusal_without_rationale`
                                #   (`medium`) quando falta.
                                #
                                #   A doutrina exige TRES saidas — absorver,
                                #   recusar com racional, ou manter aberto
                                #   DECLARANDO por que — e o schema tinha campo
                                #   para duas. A terceira caia no default, que e
                                #   `aberto` sem nada: indistinguivel de esquecido.
                                #
                                #   Medido: o unico `recusado` do inventario CONTA
                                #   COMO ABERTO desde que foi escrito, porque a
                                #   normalizacao acima o rebaixou — e nada registra
                                #   que a decisao existiu. Um achado aberto por
                                #   decisao e um aberto por omissao pedem acoes
                                #   opostas e sao indistinguiveis no artefato.
    emitted_at: string          # ISO-8601                    # edges declaradas explicitamente
    owner_phase: briefing | modeling | gate | dag | sdd | impl | operator | external | null
                                #   v1.121.0+ — a FASE que deve absorver o achado, no bloco que
                                #   VIRA ARESTA. O campo ja existia em `suggested_actions[]`, que
                                #   NAO vira aresta — entao a capacidade "premissas expiradas"
                                #   (v1.93.0), construida para responder *"a fase-dona ja executou
                                #   desde a devolucao?"*, nao tinha como computar a resposta:
                                #   3 leitores, 2 declaracoes de schema, ZERO emissores no motor,
                                #   e 0 ocorrencias num projeto 21 versoes depois da introducao.
                                #   Agora e projetado em `edges.yaml#metadata.owner_phase`.
                                #
                                #   `operator` e `external` NAO sao fases da pipeline: sao donos
                                #   que NENHUMA lente e NENHUMA fatia pode executar (assinar um
                                #   contrato, designar representante legal, definir regime
                                #   tributario). Somar as duas pilhas num gate de producao ensina
                                #   o operador a usar override por habito — e o habito desativa o
                                #   gate para os achados que a pipeline realmente deveria fechar.
    # v1.123.0+ — COMO o achado fechou. O estado (`finding_state`) diz QUE
    # fechou; nada dizia COMO, e a diferenca muda o valor da informacao.
    #
    # Medido: dois achados registrados como fechados e IDENTICOS no registro.
    # O primeiro fechou porque **o codigo mudou** (a marca passou a carregar o
    # nome da condicao). O segundo fechou porque **o detector mudou** (a
    # varredura passou a olhar cinco arquivos em vez de um) — e isso significa
    # que *o verde anterior nao valia nada*, e que todo achado que aquele
    # detector declarou ausente naquele periodo precisa ser reconferido.
    #
    # `prior_verdicts_invalidated` e DERIVADO (`detector_changed` ou
    # `scope_changed`), nao digitado; `reconfirm_since` marca desde quando.
    closure_kind: subject_changed | detector_changed | scope_changed | superseded | premise_ceased | null
    prior_verdicts_invalidated: boolean | null
    reconfirm_since: string | null

# --- Autoria do veredito e historico de passadas (v1.76.0+) ----------------
#
# `verdict`/`blocks_*` sao campos que qualquer agente com escrita pode flipar, e
# a separacao de papeis existia so na doutrina. Duas vezes, o que impediu a
# auto-aprovacao foi conduta de agente, nao mecanismo — e onde a cultura falhar,
# o defeito passa.
verdict_written_by: string          # identificador de QUEM escreveu o veredito corrente
                                    #   (skill/agente/humano). Quem REMEDIOU um achado nao
                                    #   pode ser quem o aprova: o gate a jusante confere
                                    #   este campo contra o autor da remediacao.
second_pass_required: boolean       # true enquanto houver `critical` remediado sem nova
                                    #   passada limpa. Remediacao NAO e ato terminal: as
                                    #   segundas passadas independentes acharam achados
                                    #   NOVOS plantados pela propria remediacao.
pass_history:                       # o veredito corrente vive no frontmatter; o historico,
                                    #   aqui. Ate a v1.75.0 o padrao de re-revisao era
                                    #   append-log no CORPO e o plugin nao dizia o que fazer
                                    #   com o frontmatter — que e exatamente o que os gates
                                    #   leem. Veredito em dois lugares dessincronizaveis.
  - pass_number: integer
    ran_at: string                  # ISO-8601
    verdict: string
    written_by: string
    critical_count: integer
    remediation_between_passes: boolean   # houve escrita corretiva entre esta passada e a anterior
    # v1.123.0+ — a passada de RE-EMISSAO.
    #
    # O plugin tinha quatro atos que ESCREVEM veredito e nenhum que o
    # REESCREVA. `verdict`, `blocks_plan`, `blocks_merge` e `finding_state` sao
    # escritos uma vez, por quem emite, no momento em que emite; a remediacao
    # acontece no ciclo SEGUINTE — por desenho, porque e isso que a devolucao
    # de achado significa —, e o artefato que os gates leem fica congelado no
    # momento da emissao.
    #
    # O efeito e monotonico: quanto mais o projeto avanca, mais vereditos
    # obsoletos ficam de pe. Medido: um `verdict: BLOCKED` sobreviveu as seis
    # tasks da fatia, ao QA, ao merge da branch, e produziu **o unico finding
    # `critical` que bloqueava o go-live do projeto inteiro** — dezesseis dias
    # depois de a remediacao ter acontecido, com os cinco achados conferidos um
    # a um contra o disco e todos fechados.
    #
    # E o custo de segunda ordem e o que mata o gate: *um gate que mede divida
    # inexistente ensina o operador a usar override por HABITO, e o habito
    # desativa o gate inclusive para os casos em que ele estaria certo.*
    reemission: boolean | null            # esta passada RE-EMITE um veredito anterior
    reemission_evidence:                  # OBRIGATORIO quando `reemission: true` —
                                          #   evidencia POR ACHADO, nunca uma afirmacao
                                          #   global de que "foi remediado"
      - finding_ref: string
        closed_by: string                 # commit, task, ADR ou secao que fechou
        verified_against: string          # o que foi CONFERIDO (o disco, o teste, a rota)
---
```

> **Nota sobre o grafo.** Reviews sao folhas — apontam para muitos artefatos mas nao sao consumidos por outros artefatos do Brain. `inputs_consulted` (corpo) e o equivalente detalhado de `sources`; o `brain-map` materializa edges para cada item, marcados com metadata.kind=review.

```yaml
inputs_consulted:
  briefing_path: string
  briefing_consolidated_path: string | null  # apenas se track e branch
  prior_waves_in_track:
    - wave: integer
      path: string
  trunk_reference_waves:                      # apenas se track e branch
    - wave: integer
      path: string
  dag_path: string                            # _dag.md da onda corrente
  gates:
    architecture: string[]                    # ADR paths
    stack: string[]                           # ADR paths (se aplicavel)
  current_wave_modeling:
    wave: integer
    lenses:
      - lens_number: integer
        path: string

# v1.81.0+ — verificacoes que NAO produziram achado sao EVIDENCIA, e se perdiam.
# Um relatorio que so lista o que achou nao distingue "verifiquei e esta limpo" de
# "nao verifiquei" — e as duas leituras levam a decisoes opostas.
negative_checks:
  - what: string                # o que foi verificado
    how: string                 # padrao/comando/consulta usada
    scanned_set: string         # sobre que conjunto
    result: clean | not_evaluable
    not_evaluable_cause: cardinality | phase | instrument | null
                                # `instrument` e o caso silencioso: um teste ausente e visivel,
                                # um TERMOMETRO ausente nao. Declarar a causa impede que
                                # "nao consegui medir" seja lido como "medi e esta limpo".

findings:
  - id: string                                # finding-{seq}
    category: coverage_gaps | internal_incoherences | canonical_divergences | dag_drift | dag_drift_from_canonical | dag_branch_pioneers_wave | ubiquitous_language_drift | canonical_adr_invalidation_check | gate_consolidation_unsynced | stack_adr_consistency_check | branch_intent_drift | partial_substrate_read | application_scope_drift | partition_violation | tdd_edd_duplication | tdd_static_duplication | cross_lens_invariant_violation | canonical_core_consumption | cohesive_set_drift | fragmentation_drift | lens_portal_not_consulted | deferred_with_extant_portal | coherence_verdict_over_unconsulted | finding_unabsorbed | additive_remediation_suspect | transversal_layer_gap | legacy_dag_format | frontmatter_zero_extraction | duplicate_frontmatter_key | leaked_toolcall_markup | leaked_prompt_fragment | reasoning_posture_gap
    severity: critical | high | medium | low | info
    blocking: boolean                         # default true se severity=critical
    summary: string                           # uma frase
    detail: string                            # explicacao
    affected_lenses: integer[]                # numeros de lente afetados
    affected_anchors: string[]                # paths + secoes do Brain
    evidence:
      - source: string                        # path de onde a evidencia foi extraida
        excerpt: string                       # trecho relevante
        # v1.81.0+ — achado de AUSENCIA e falseavel ou nao e achado.
        # `source` e `excerpt` pressupoem que algo foi ENCONTRADO; a maioria dos
        # findings deste relatorio afirma o CONTRARIO ("X nao existe"), e nao havia
        # onde registrar o que foi varrido. Zero acertos e indistinguivel de padrao
        # mal-escolhido — o unico jeito de um revisor auditar o achado e ver o padrao.
        pattern: string | null        # OBRIGATORIO em achado de ausencia: o padrao varrido
        scanned_set: string | null    # OBRIGATORIO em achado de ausencia: sobre QUE conjunto
                                      #   (quantos arquivos, que glob) — conjunto vazio invalida o achado
        counter_check: string | null  # OBRIGATORIO em achado de ausencia: a enumeracao pelo lado
                                      #   do ALVO, que refutaria o achado se ele fosse falso
    suggested_actions:
      - action: string                        # acao sugerida
        owner_phase: briefing | modeling | gate | dag | impl
                                              # v1.98.0+ — DERIVADO de `ref_lens`/do
                                              #   alvo da devolucao, nao campo
                                              #   independente. Ver a nota abaixo.
        ref_lens: integer | null
        # --- v1.98.0: o estado vive na ACAO, nao no achado -------------------
        action_state: aberto | absorvido | recusado
        closed_by: string | null              # a ANCORA do artefato que fechou ESTA acao
                                              #   (obrigatorio quando `absorvido`)
        refusal_rationale: string | null      # obrigatorio quando `recusado`

> **Uma FASE nao e um endereco (v1.98.0+).**
>
> `owner_phase` carrega valores como `wave-8`, `sdd`, `gate-stack`. **Uma fase nao tem frontmatter, nao recebe aresta, e nao pode registrar que absorveu nada.** A aresta `finding_returned_to` acertou ao apontar para um **artefato**, e as duas coordenadas conviviam sem se falarem: `owner_phase` diz **quando**, a aresta diz **onde**, e nenhuma dizia **onde registrar que fechou**.
>
> A taxa nao e coincidencia: dos tres rerroteamentos de um achado medido, os **dois** que apontavam para LENTES aconteceram, e o **unico** que apontava para um EVENTO ("a revisao de Fase 2") **nao** — quando o momento passou, o item nao tinha onde chegar, e **nao havia o que detectasse a ausencia**. *Um endereco que nao e um arquivo nao recebe nada.*
>
> `owner_phase` passa a ser **derivado** ("a fase que produz o artefato-alvo") em vez de campo independente. Isso elimina a possibilidade de os dois discordarem, que nada impedia.
>
> **E o alvo precisa ser REPROCESSAVEL, nao so existente.** Um achado pode ser roteado corretamente para uma lente que **ja rodou**, ficou `status: completed` e **nao tem veiculo canonico para reprocessar nada** — o endereco certo, e fechado. Medido: um achado de fronteira arquitetural foi para a lente que possui a fronteira de pacote (a 14), e a 14 **nao esta** na lista de lentes com Fase 2. Duas regras mecanicamente verificaveis: **(a)** o alvo resolve para um **caminho de arquivo** (nomear um evento e erro de roteamento, detectavel na forma); **(b)** se a lente-dona ja rodou e nao tem Fase 2, isso e dito **no momento do roteamento** — `finding_returned_to_terminal_target` (`medium`) —, e nao seis ondas depois.

> **O estado e da ACAO, e `finding_state` passa a ser DERIVADO (v1.98.0+).**
>
> Um achado com tres acoes tem **tres donos** e tinha **um so estado**. Nada no registro dizia **qual metade falta**, entao quem pegasse o achado teria de refazer a investigacao inteira.
>
> Medido: um achado real com a acao 1 (`owner_phase: dag`) **feita e verificavel** — o DAG da onda seguinte declara a absorcao — e a acao 2 (`owner_phase: modeling`) **sem evidencia nenhuma**. E um caso mais agudo: um achado cujas **duas** acoes fecharam em fases diferentes (a lente modelou o caminho, o ADR o materializou em mecanismo). *Nenhuma das duas sozinha o fecharia, e e por isso que ele atravessou tres ondas: o roteamento aponta para UMA fase, e o fechamento precisava de DUAS.*
>
> As duas saidas disponiveis mentiam em direcoes opostas: `absorvido` apaga o terco que ninguem fez; `aberto` faz parecer que nada aconteceu, esconde que dois tercos do trabalho ja existem, e **convida alguem a refaze-los**. O projeto medido escolheu `aberto` nos dois casos — a escolha conservadora e correta — e e exatamente ela que **infla a divida medida**. *A conservadoria da ferramenta produzia o vies.*
>
> **Derivacao:** `absorvido` quando **todas** as acoes fecham; `parcial` quando **algumas**; `aberto` quando **nenhuma**. `finding_state` deixa de ser um campo que alguem escreve e vira um campo que o motor **computa** — o mesmo principio `no reverse writes` que o plugin ja aplica ao grafo e ao DAG.
    user_override: null | object              # preenchido se usuario aceitar bloqueio com justificativa
      # at: ISO-8601
      # rationale: string
      # accepted_blocker: boolean
      # expires_at: ISO-8601                  # v0.15.0+ — override expira automaticamente em 14 dias
      # status: active | expired              # v0.15.0+ — derivado de expires_at vs agora

summary:
  totals:
    critical: integer
    high: integer
    medium: integer
    low: integer
    info: integer
  blocking_count: integer                     # quantos achados bloqueantes ainda nao overrided
  overall_assessment: string                  # texto curto: "wave passa", "wave passa com ressalvas", "wave bloqueada"
  recommended_next_step: string

categories_explained:
  coverage_gaps: "Conceitos do briefing/contexto nao endereçados pela modelagem da onda."
  internal_incoherences: "Posicoes conflitantes entre lentes da mesma onda."
  canonical_divergences: "Branch propos algo que altera o trunk canonico — alerta para revisao consciente."
  dag_drift: "Lente saiu do escopo definido em _dag.md (escolheu opcao nao decidida no DAG)."
  dag_drift_from_canonical: "DAG da branch reabriu eixo decidido no DAG do trunk silenciosamente (sem registrar em canonical_divergences.dag_axis_reopened[])."
  dag_branch_pioneers_wave: "Branch criou _dag.md para onda que trunk ainda nao alcancou — nao ha canonico para divergir; quando trunk chegar a essa onda, decidir se canoniza decisao da branch ou diverge (potencial reopen)."
  ubiquitous_language_drift: "Termos divergindo entre lentes ou entre track e trunk."
  canonical_adr_invalidation_check: "Branch invalidou ADR(s) do trunk via reopen mas nao remodelou as lentes que dependem dos ADRs invalidados."
  gate_consolidation_unsynced: "v1.65.0+ (contexto de branch consolidada). Enforcement da validacao pos-consolidacao delegada pelo evolving-router (§8.1): apos consolidar os gates de uma branch, os ADRs de revisao consolidados nao estao referenciados por _mode.md#merge_resolution.consolidated_adrs[].consolidated_into, OU os ADRs canonicos invalidados nao tem superseded_by apontando para a revisao da branch (consolidacao marcada mas gates trunk<->branch nao sincronizados no merge). Severidade critical, blocking. Acao: re-rodar a consolidacao idempotente do evolving-router §8.1 + /brain-map rebuild; o detector nao edita ADR nem _mode.md (roteia ao fluxo formal). Complementar a canonical_adr_invalidation_check (que cobra a remodelagem das lentes consumidoras apos o reopen; este cobra a integridade da consolidacao em si). Ver wave-reviewer secao 5.15."
  stack_adr_consistency_check: "v1.54.0+ (roda em trunk E branch — diferente das categorias branch-only). Onda (re-)executada APOS o Stack Gate da track fechar declara tecnologia de categoria JA decidida divergente do ADR congelado em gates/stack/, sem revision-ADR (reopen) nem extend registrado. Severidade critical — a stack e decisao do operador no gate (P1); divergencia silenciosa na modelagem contamina a implementacao downstream. Acao: rotear ao fluxo formal — em branch, stack-gate em modo reopen (human-gate em duas etapas + adr-NNN-revision-*.md + cascata lenses_to_remodel[]); em trunk, o fluxo de reabertura explicita (human-gate enfatico + revision-ADR por append). O detector nao altera ADR nem modelagem — detecta e roteia; o trunk permanece imutavel. Nao confundir com canonical_adr_invalidation_check (branch-only, opera via edges invalidates e cobra remodelagem DEPOIS do reopen; este cobra a divergencia que nunca passou pelo gate). Ver wave-reviewer secao 5.14."
  branch_intent_drift: "Modelagem da onda na branch viola branch-manifest.md#intent — toca out_of_scope, contradiz scope_statement, ou contradiz purpose declarado. Detectado na camada de modelagem (camada anterior ao spec-reviewer)."
  broken_anchors_detected_in_freshness_gate: "Ancoras `broken` detectadas pelo `/brain-map check` ao iniciar review. v1.1.1+: nao bloqueia o review (era bloqueio em v1.1.0); cada ancora vira finding `critical` no relatorio. Razao: review e o lugar onde broken anchors sao descobertas — bloquear cria chicken-and-egg em projetos com multiplas branches paralelas. Princípio P1: humano decide via override ou correcao."
  partial_substrate_read: "v1.2.0+ (P19). Capacidade que produziu lente da onda leu fragmento de conjunto coeso (P19) sem ler conjunto completo. Detectado comparando paths consumidos contra index.yaml#cohesive_sets. Severidade critical, bloqueante. Override possivel com justificativa explicita."
  application_scope_drift: "v1.2.0+ (P18, apenas se track e branch). Lente da onda na branch toca aplicacao fora de branch-manifest.md#intent.applications_in_scope. Subtipo de branch_intent_drift mas categoria propria por especificidade. Severidade critical, bloqueante."
  partition_violation: "v1.2.0+ (P18). Lente de Grupo B/C com mistura de eixos de fragmentacao no mesmo nivel, ou lente de Grupo A particionada por applications/. Severidade critical, bloqueante. Acao: reverter particao para o eixo correto da lente."
  tdd_edd_duplication: "v1.25.0+. Duplicacao TDD+EDD detectada entre Lente 8 (Tests) e Lente 21 (Harness). Lente 8 declarou eixos canonicos de Lente 21 (eval_strategy, golden_dataset_lifecycle, judge_strategy, llm_evaluation_dimensions, user_simulator_strategy) OU Lente 21 declarou eixos canonicos de Lente 8 (mocks_strategy_for_stochastic, coverage_minimum, contract_testing). Severidade high. Acao: remover sobreposicao — apenas a lente canonicamente responsavel deve declarar o eixo. Ver cross_lens_invariants em schemas/modeling/per-lens/lens-08-schema.md + lens-21-schema.md."
  tdd_static_duplication: "v1.25.0+. Duplicacao TDD vs Static Quality detectada entre Lente 8 (Tests — metricas dinamicas) e Lente 32 (Static Code Quality — metricas estaticas). Tentativa de modelar metrica estatica em Lente 8 OU metrica dinamica em Lente 32. Severidade medium. Acao: realocar para lente correta. Ver cross_lens_invariants em schemas/modeling/per-lens/lens-08-schema.md + lens-32-schema.md."
  cross_lens_invariant_violation: "v1.25.0+. Violacao generica de invariante declarada em cross_lens_invariants[] de algum schema per-lens. Wave-reviewer le cross_lens_invariants[] de todas as lentes da onda + lentes irmas e detecta `forbidden_axes_overlap` materializado. Severidade conforme declarado no invariant. Acao: realocar para lente correta segundo invariant."
  canonical_core_consumption: "v1.28.0+ (estendido v1.44.0+/v1.46.0+/v1.49.0+/v1.50.0+/v1.60.0+/v1.62.0+/v1.64.0+/v1.68.0+/v1.147.0+/v1.148.0+/v1.149.0+). Lente que deveria consumir pasta core/ canonizada transversal nao declarou edges references para ela. Mapeamento (primarias | secundarias): core/harness/ (harness_design) -> Lente 21 (primaria); core/system-planes/ (system_planes) -> Lente 22 (primaria) | 12/13/17/23/28; core/architecture-vision/ (architecture_vision, v1.50.0+) -> Lentes 22/13/21 (primarias) | 1/12/10/14/17; core/security/ (security) -> Lente 16 (primaria) | 28/20/17/12/14/23/21; core/devops/ (devops_architecture) -> Lentes 23/25 (primarias) | 17/19/13/22/32; core/compliance/ (compliance, v1.68.0+) -> Lente 20 (primaria — o lar de modelagem da conformidade) | 28/16/3/26/29; core/data-vision/ (data_vision) -> Lentes 3/26 (primarias) | 11/19/21/28/31/9/12; core/wireframes/ (wireframes) -> Lentes 6/7 (primarias) | 5/29/31 (v1.49.0+); core/art-direction/ (art_direction) -> Lentes 6/7 (primarias) | 5/29 (v1.49.0+); core/product-defense/ (product_defense) -> Lente 24 (primária) | 29/5/16-claims (v1.64.0+); core/solution-design/{capability}/ (solution_design, v1.60.0+, per-feature) -> Lentes 4/10/13 (primarias) | 1/21/8/2; core/component-orchestration/{process}/ (component_orchestration, v1.62.0+, whole-substrate) -> Lente 13 (primaria whole-substrate) | 11/4/1/22. Findings subtipo: harness_canonical_not_consulted, system_planes_canonical_not_consulted, architecture_vision_canonical_not_consulted (v1.50.0+), security_canonical_not_consulted, devops_canonical_not_consulted, compliance_canonical_not_consulted (v1.68.0+), data_vision_canonical_not_consulted, wireframes_canonical_not_consulted, art_direction_canonical_not_consulted, product_defense_canonical_not_consulted, solution_design_canonical_not_consulted, component_orchestration_canonical_not_consulted, offer_design_canonical_not_consulted (v1.147.0+), interaction_inventory_canonical_not_consulted (v1.148.0+), content_corpus_canonical_not_consulted (v1.149.0+), ontology_canonical_not_consulted (v1.127.0+; ausente deste enum ate v1.158.0 — o revisor emitia subtipo que o schema nao admitia), benchmark_canonical_not_consulted (v1.129.0+; idem), completeness_audit_canonical_not_consulted (v1.158.0+ — prometido pela tabela do /canonize desde v1.90.0 com passo na Lente 02 e emissor em lugar nenhum). CONTENT CORPUS (v1.149.0+): core/content/ (content_corpus) -> Lente 29 (primaria) | 20/28 (secundarias gated, o corpus legal); severidade high; dispara sobretudo por REDESCOBERTA — montar o content_surface_inventory do zero com o corpus canonizado disponivel descarta um universo que ja passou pelo gate do operador. High e nao critical porque o corpus DECLARA e a lente MODELA: acrescentar, reagrupar e reduzir com racional e legitimo, e o inventario 360 e mais largo (inclui F2/F3, que o corpus deliberadamente nao cobre). INTERACTION INVENTORY (v1.148.0+): core/interaction-inventory/ (interaction_inventory) -> Lente 5 (primaria) | 29/6 (secundarias gated); severidade high; dispara tambem por REDUCAO SILENCIOSA — a Lente 5 que modela menos estados do que o inventario declara sem racional registrado. High e nao critical porque o inventario DECLARA e nao decide: reduzir com racional e legitimo, reduzir em silencio e como o E5 se perdeu no corpus medido (16 de 19 fatias que construiram tela nao ancoraram lente de superficie; 80% dos arquivos de tela vieram delas). EXCLUSAO DECLARADA: core/ui-libraries/ (ui_libraries, v1.148.0+) NAO tem finding de consumo — ele e non_binding_upstream e o consumidor e o stack-gate como ENTRADA DE EVIDENCIA; cobrar o consumo de um dossie que a autoridade pode legitimamente contradizer inverteria a relacao, e o que E cobravel (toda lib escolhida mapeia a um recurso do inventario) ja tem dono no experience-stack-protocol. OFFER DESIGN (v1.147.0+): core/offer-design/ (offer_design) -> Lente 24 (primaria) | 9/19/2 (secundarias gated); severidade medium em vez de critical/high, porque a oferta e non_binding_upstream como o mapa de lancamento — a modelagem pode divergir do recorte com racional, o que ela nao pode e divergir EM SILENCIO; e gated por canonizacao com razao de aplicabilidade real: nem todo produto e vendido (ferramenta interna, sistema de operador unico e back-office nao tem oferta), e cobrar consumo de substrato que legitimamente nao existe seria ruido em toda onda. SEVERIDADE POR PAPEL (v1.50.0+): lente primaria = critical (owna o territorio que o substrato decidiu); lente secundaria = high (consulta o dominio do seu escopo quando aplicavel; exige ack, nao bloqueia por si so). Lente cujo territorio o substrato nao toca nao emite finding. Ate v1.49.0 toda lente do mapeamento era critical — falso-positivo estrutural contra secundaria sem passo de consumo instruido no agente. architecture_vision e camada nao-vinculante upstream (non_binding_upstream: true): o finding cobra a consulta, nunca a obediencia — ADR de gate que diverge prevalece. Opt-in — so dispara quando a pasta existe e foi canonizada (pointed_from_briefing: true). Ver wave-reviewer secao 5.12. Acao: lente le a pasta canonizada + declara references no output."
  security_domain_gap: "v1.70.0+ (familia {topic}_domain_gap — sub-finding de canonical_core_consumption). Substrato de postura canonizado core/security/ lista na tabela de aplicabilidade do README.md um dominio cujas condicoes de aplicabilidade demonstravelmente valem para este projeto (evidencia no briefing/core/modelagem da onda), mas nao existe o {domain}.md correspondente — dominio aplicavel-mas-ausente. Severidade medium. Dominio declarado not_applicable COM justificativa na tabela NAO emite finding (foi avaliado e descartado conscientemente); ausencia silenciosa emite. Opt-in — so dispara quando core/security/ existe e foi canonizado (pointed_from_briefing: true). Promessa protocolar de skills/security-domains/SKILL.md §9.3, sem emissor ate v1.70.0. Acao: rodar /security --domain=<id> para materializar o dominio, OU registrar a justificativa de nao-aplicabilidade na tabela do README.md. Ver wave-reviewer secao 5.12."
  devops_domain_gap: "v1.70.0+ (familia {topic}_domain_gap — sub-finding de canonical_core_consumption). Mesma mecanica de security_domain_gap aplicada a core/devops/ canonizado: dominio dos 12 DevOps Delivery Domains cujas condicoes de aplicabilidade valem para este projeto e que nao tem {domain}.md. Severidade medium. Promessa protocolar de skills/devops-delivery-domains/SKILL.md. Acao: /devops --domain=<id> OU justificativa de nao-aplicabilidade na tabela do README.md. Ver wave-reviewer secao 5.12."
  data_vision_domain_gap: "v1.70.0+ (familia {topic}_domain_gap — sub-finding de canonical_core_consumption). Mesma mecanica aplicada a core/data-vision/ canonizado: dominio dos 11 Data Domains aplicavel-mas-ausente. Severidade medium. Promessa protocolar de skills/data-vision-domains/SKILL.md. Acao: /data-vision --domain=<id> OU justificativa de nao-aplicabilidade na tabela do README.md. Ver wave-reviewer secao 5.12."
  compliance_domain_gap: "v1.70.0+ (familia {topic}_domain_gap — sub-finding de canonical_core_consumption). Mesma mecanica aplicada a core/compliance/ canonizado: dominio dos 12 Compliance Domains cujo gatilho regulatorio demonstravelmente ocorre neste produto (jurisdicao, venda ao consumidor, dado de saude, decisao automatizada, emissao fiscal, exigencia de atestado) e que nao tem {domain}.md. Severidade medium — dominio regulatorio ausente sem justificativa e obrigacao invisivel, nao obrigacao inexistente. Promessa protocolar de skills/compliance-domains/SKILL.md §9.3. Acao: /compliance --domain=<id> OU registrar a justificativa de nao-aplicabilidade na tabela do README.md. Ver wave-reviewer secao 5.12."
  foresight_gap_silenced: "v1.70.0+ (sub-finding de canonical_core_consumption). Gap foresight de prioridade P0 que constava da secao 'Foresight-gaps abertos (P0)' de um substrato de postura canonizado (core/security/, core/devops/, core/data-vision/, core/compliance/) desapareceu SEM fechamento correspondente na modelagem (nenhuma lente consumidora enderecou o gap) e SEM silenciamento legitimo registrado (silence_canonization_alert / silence_canonization_reason no header do artefato). Severidade high. Doutrina foresight-gap-nao-silenciado: canonizar NAO fecha gap — re-stamp que apaga P0 aberto e perda de rastreabilidade, nao resolucao. Definido nos schemas de artefato desde a criacao de cada substrato de postura, sem emissor ate v1.70.0. Acao: restaurar o gap no substrato, OU fecha-lo na lente consumidora (Lente 20/28/16/3/23/25 conforme o substrato) com edge references declarado, OU registrar o silenciamento com justificativa no header. Ver wave-reviewer secao 5.12."
  deferred_with_extant_portal: "v1.73.0+ (sub-finding 5.11.6 de lens_portal_compliance). Lente declarou `outcome: deferred` numa consulta de portal e o artefato EXISTE no path — ou declarou `deferred` SEM `failed_absolute_path`, tornando a afirmacao nao-falseavel. Severidade `critical`. Unico sub-finding de 5.11 que mede o disco (um `Glob` por entrada deferred) em vez de ler a declaracao: `portal nao materializado` e uma afirmacao sobre o estado do PLUGIN, verificavel por `Glob`, que atravessava o pipeline sem nunca ser verificada. Causa tipica: resolucao de path relativa ao `cwd` (o Brain) em vez de absoluta a partir do plugin-root — ver `_core/BRAIN_ROOT_RESOLUTION.md` §6.5."
  coherence_verdict_over_unconsulted: "v1.73.0+ (sub-finding 5.11.7 de lens_portal_compliance). `decisions[].axis_combination_coherence` carrega veredito (`coherent`/`acceptable`/`antipattern`/`invalid_override`) enquanto ao menos uma das duas consultas de portal esta `deferred` ou ausente — o unico valor admissivel ali e `not_evaluated` (regra 14 do lens-output-schema). Severidade `critical`. Nenhum artefato de revisao cruzava estes dois campos ate a v1.72.0, e um verde emitido sobre uma checagem que a propria lente declarou nao ter feito e indistinguivel de um verde legitimo em qualquer rollup a jusante. Grandfathering: so se aplica a lentes com `last_updated` posterior a migracao v1.73.0."
  frontmatter_zero_extraction: "v1.74.0+ (EMISSOR: motor — run report do `/brain-map rebuild`, campo `gate.frontmatter_warnings[]`. O reviewer RE-EMITE, nunca reconta). Chave conhecida do frontmatter tem CORPO e produziu ZERO entradas extraidas — tipicamente YAML de fluxo ou indentacao fora do dialeto que o extrator le. O parser aceita, o extrator devolve vazio, e as ancoras declaradas NAO viraram edges: nada no artefato distingue ancorado de PARECE ancorado. Bloqueia o gate do rebuild independentemente do diff (artefato mal-formado, nao divergencia entre rodadas)."
  duplicate_frontmatter_key: "v1.74.0+ (EMISSOR: motor). Chave de topo repetida no frontmatter. YAML mal-formado: parsers permissivos aplicam last-wins em silencio e parsers estritos ERRAM — um artefato que so funciona sob o parser mais permissivo da cadeia nao e valido. Quando os dois blocos divergem, metade dos leitores enxerga uma verdade e metade enxerga outra. Bloqueia o gate."
  leaked_toolcall_markup: "v1.74.0+ (EMISSOR: motor, warning informativo). Markup de invocacao de ferramenta vazado do contexto do agente para dentro do artefato canonico. Quando vaza, vaza EM LOTE — uma execucao contamina toda a pasta que escreveu. Invisivel para o pipeline de qualidade inteiro porque nenhum revisor le o artefato procurando por isso, e o detector e uma regex."
  leaked_prompt_fragment: "v1.74.0+ (EMISSOR: motor, warning informativo). Linha com path de home de OUTRA maquina + verbo imperativo dirigido a um leitor, dentro de artefato canonico. E a forma exata de prompt-injection: instrucao embutida em dado, num substrato que agentes posteriores leem como verdade. Tratar como dado e a conduta correta — e nao e garantida por construcao, que e a razao do detector."
  finding_unabsorbed: "v1.76.0+ (passo 5.16). Achado devolvido a um artefato desta onda via edge `finding_returned_to` continua com `finding_state: aberto`. Severidade `medium` na primeira revisao, `high` a partir da segunda (reincidencia: o achado voltou, foi ignorado, e voltou de novo). Fecha o defeito cronico do canal de ENTRADA — ate a v1.75.0 o revisor emitia para `reviews/**`, nenhuma lente consumia `reviews/**`, e o pipeline detectava os proprios defeitos sem ter por onde devolve-los. `recusado` sem racional registrado conta como `aberto`. Snapshot sem a chave no indice: no-op DECLARADO no relatorio, nunca silencioso."
  additive_remediation_suspect: "v1.76.1+ (emitido pela Doutrina de remediacao dos dois revisores). A correcao de um achado de classe ESTRUTURAL so ACRESCENTA — nenhuma subtracao foi avaliada. Severidade `medium`, nao bloqueante. Existe porque o vocabulario de remediacao e todo aditivo ('acrescentar campo', 'adicionar checagem') e nao ha passo que pergunte se a peca deve ENCOLHER: ciclos puramente aditivos plantam defeitos novos a cada rodada, e a natureza deles migra de dentro da peca nova para ENTRE pecas de remediacoes diferentes — o custo e composto. O finding era emitido pela doutrina desde a v1.76.0 e nao constava de nenhum enum: declarado numa ponta, nao cabeado na outra."
  transversal_layer_gap: "v1.76.1+ (emitido por wave-reviewer sobre a Lente 21). Uma das 10 Camadas Transversais do harness aplicavel ao projeto nao foi enderecada pela modelagem. Severidade `medium`. A definicao canonica da categoria vive em `schemas/modeling/per-lens/lens-21-schema.md` — o finding era emitido desde antes e nunca constou DESTE enum, entao um consumidor que lesse apenas o contrato de wave-review nao sabia que ele existia."
  legacy_dag_format: "v1.78.0+ (sub-finding de dag_drift). O `_dag.md` da onda esta no formato anterior a v1.78.0 — eixos so em prosa, sem bloco `axis_id`. Severidade `low`, INFORMATIVO: o revisor parseia a prosa e prossegue. **Legado nao e drift** — reportar como drift puniria o projeto por uma mudanca de contrato do plugin. O que permanece drift e a lente decidir fora do que o DAG registrou, em qualquer formato."
  wireframe_structural_intent_untriaged: "v1.49.0+. Lente 6 (UI Macro) ou Lente 7 (Components) consumiu core/wireframes/ canonizado que declara intencao-estrutural e/ou componentizacao em ao menos uma secao, mas o output nao registra decisions[].structural_intent_triage[] ({page_id, secao, declared, outcome, justification}) — ou registra outcome: substituted sem justification. Doutrina: o wireframe declara intencao estrutural (hint NAO-VINCULANTE); a lente formaliza, valida ou substitui com justificativa. Lente 6 tria os padroes de estrutura (Modal/Accordion/Stepper/Wizard/Disclosure e demais valores do enum whitelisted); Lente 7 tria primitivo vs composto. Substituir sem justificativa e drift. Severidade high. Opt-in — so dispara em Onda 5, quando core/wireframes/ existe, foi canonizado (pointed_from_briefing: true) e carrega intencao declarada. Ver wave-reviewer secao 5.12 + schemas/core/wireframe-artifact-schema.md invariante 7. Acao: lente registra a triagem por secao com outcome validated | substituted + justificativa quando substituted."
```

---

## Categorias de Achados

### `coverage_gaps`
Conceitos presentes no briefing (ou em ondas anteriores) que nao foram tocados pelas lentes da onda corrente. Ex: briefing menciona compliance HIPAA mas nenhuma lente da Onda 1 modelou isso.

### `internal_incoherences`
Lente A diz uma coisa que conflita com lente B na mesma onda. Ex: Lente 1 (Dominio) declara DDD integral; Lente 11 (Eventos) modela como CRUD-simples sem eventos de dominio.

### `canonical_divergences`
Aplicavel apenas quando track e branch. A modelagem da branch propoe algo que **altera** o trunk canonico. Pode ser intencional (branch de evolucao) mas exige consciencia. O reviewer alerta.

### `dag_drift`
Lente da onda escolheu opcao que nao consta em `_dag.md` da onda. Indicio de que a lente reabriu eixo silenciosamente. Bloqueante por default — exige correcao na lente OU mudanca no `_dag.md` via append-log com justificativa.

### `ubiquitous_language_drift`
Termos do glossario do dominio (Lente 1) usados de forma divergente em outras lentes. Ou divergencia de termos entre track e trunk.

### `branch_intent_drift` (apenas se track e branch)
Modelagem da onda na branch viola o contrato declarado em `branch-manifest.md#intent`:
- **out_of_scope violado:** lente toca topico explicitamente listado em `intent.out_of_scope[]`. `critical`.
- **scope_statement contradito:** modelagem amplia escopo sem atualizar manifesto. **`critical` por default (v1.5.0+)** — alinhado ao spec-reviewer. Excecao explicita: rebaixar para `high` apenas quando ampliacao for incremental aditiva e nao tocar `out_of_scope[]` nem romper `purpose`, com justificativa registrada apontando a regra.
- **purpose contradito:** branch declarou `extend` mas modelagem altera/replace canonico (cruza com `canonical_divergences`). `critical`.

Severidade default a partir de v1.5.0+: **`critical`**. Em duvida, assumir `critical`. Override: justificativa registrada OU atualizar `branch-manifest.md#intent` para refletir nova realidade. Categoria complementar a `branch_intent_drift` do `spec-reviewer` — wave-reviewer detecta na camada de modelagem, antes das specs.

### `broken_anchors_detected_in_freshness_gate` (v1.1.1+)
Ao iniciar o review, `/brain-map check` reportou ancoras `broken` introduzidas pela onda. **Nao bloqueia** o review (em v1.1.0 bloqueava — fix M-2 da auditoria pos-1.1.0): cada ancora quebrada vira finding `critical` no relatorio. Estrutura do finding:
- `category: broken_anchors_detected_in_freshness_gate`
- `severity: critical` (sempre)
- `evidence.anchor_path: <path-ancora>`
- `evidence.from_artifact: <artefato-origem>`
- `evidence.edge_type: <EdgeType derivado>`
- `evidence.last_verified_at: <timestamp do snapshot>`
- `recommendation: "Corrigir ancora (consertar path, recriar destino, ou remover referencia obsoleta) ou aceitar override com justificativa"`

Override segue fluxo padrao do reviewer: `OVERRIDE: <justificativa>`. Razao do redesign: review e o lugar canonico onde broken anchors sao descobertas; bloquear forcava usuario a consertar a mao ou rodar `/brain-map rebuild` que pode mascarar evidencia ao re-classificar status (chicken-and-egg em projetos com multiplas branches paralelas). Princípio P1: humano decide.

### `partial_substrate_read` (v1.2.0+, P19)

Capacidade que produziu lente da onda leu fragmento de conjunto coeso (P19) sem ler o conjunto completo. Detectado comparando paths consumidos pela lente (via `consumer` edges) contra `index.yaml#cohesive_sets`: se um path consumido pertence a um conjunto coeso e os irmaos nao foram consumidos, leitura parcial.

- `severity: critical` (default), `blocking: true`.
- `evidence.fragment_read: <path-fragmento>`.
- `evidence.cohesive_set_id: <id>`.
- `evidence.parts_missing: [<paths>]`.
- `recommendation: "Reler conjunto coeso completo via /brain-query cohesive {nome-base} e revalidar a modelagem."`

Override possivel com justificativa explicita. Sem justificativa, bloqueia avanco para a proxima onda.

### `application_scope_drift` (v1.2.0+, P18, apenas se track e branch)

Lente da onda na branch toca aplicacao fora das declaradas em `branch-manifest.md#intent.applications_in_scope`. Detectado comparando o `discriminator` das partes da lente (frontmatter de cada `cohesive_fragment`) contra `applications_in_scope`.

- `severity: critical` (default), `blocking: true`.
- `evidence.application_touched: <discriminador>`.
- `evidence.applications_in_scope: [<lista>]`.
- `evidence.lens_id: <id>`.
- `recommendation: "Remover modelagem fora do escopo OU expandir applications_in_scope no branch-manifest com justificativa explicita."`

Subtipo de `branch_intent_drift` mas categoria propria por especificidade — facilita filtragem.

### `partition_violation` (v1.2.0+, P18)

Lente de Grupo B (per-aplicacao) ou Grupo C (per-aplicacao + per-cliente) tem mistura de eixos de fragmentacao no mesmo conjunto coeso (ex.: simultaneamente `applications/` e `clients/` no nivel raiz, sem fragmentacao recursiva), ou lente de Grupo A foi fragmentada por `applications/` (lentes cross-aplicacao nao devem particionar).

- `severity: critical` (default), `blocking: true`.
- `evidence.lens_id: <id>`.
- `evidence.partition_group: A | B | C`.
- `evidence.violation_kind: cross_axis_mixing | grupo_a_partitioned | wrong_axis_for_group`.
- `recommendation: "Reverter particao para o eixo correto da lente (Grupo A: arquivo unico; Grupo B: applications/; Grupo C: applications/{app}/clients/)."`

---

## Severidades

- `critical`: bloqueia avanco da pipeline. Ex: dag_drift, gap de cobertura sobre requisito regulatorio mandatorio, divergencia canonica nao reconhecida.
- `high`: nao bloqueia automaticamente mas exige acao consciente.
- `medium`: deve ser endereçado antes de proxima onda.
- `low`: anotacao de qualidade, pode ser deferred.
- `info`: observacao sem acao requerida.

---

## Override de Bloqueio

Achados `critical` (com `blocking=true`) bloqueiam avanco. Usuario pode override caso a caso:
- O agente apresenta o bloqueio.
- Usuario justifica em texto livre.
- Reviewer registra `user_override.at`, `rationale`, `accepted_blocker=true`.
- Achado fica preservado no relatorio mas nao bloqueia a proxima onda.

Override e **registrado** no relatorio — nao apaga nem reescreve o achado.

### TTL de Override (v0.15.0+)

Toda entrada `user_override` recebe `expires_at = at + 14 dias` por default. Apos `expires_at`, o override e considerado **expirado**: o reviewer (ou skill `/sync` em modo `--all-tracks`) re-emite o finding com `status: re-emerged_post_override_expiry`. Severidade original preservada.

**Por que existe:** overrides eternos viram dividas tecnicas invisiveis — usuario aceita bloqueador hoje "vou resolver depois" e esquece. TTL de 14 dias forca revisita: ou o usuario resolve o gap, ou re-justifica por mais 14 dias com `extends_override`. 

**Operacao:**
1. Override expirado nao bloqueia automaticamente — apenas re-aparece no proximo `/wave-review` ou `/sync` da mesma onda/track como finding ativo.
2. Renovar override: usuario pode declarar `extends_override: true` na nova justificativa — `expires_at` reseta para `<agora> + 14 dias`. Limite: maximo 3 renovacoes consecutivas para a mesma justificativa (depois disso, finding deve ser resolvido).
3. **Lista de overrides pendentes:** `metadata.yaml#pending_overrides[]` agrega todos os overrides ativos para visibilidade transversal:
   ```yaml
   pending_overrides:
     - finding_id: string
       review_path: string                 # reviews/.../_review.md
       category: string
       severity: critical | high
       overridden_at: "{ISO-8601}"
       expires_at: "{ISO-8601}"
       renewals_count: integer             # quantas vezes ja foi renovado
       rationale_summary: string           # primeiros 200 chars da rationale
   ```
4. Skill `/status` ou `/sync` exibe contagem de overrides expirando em <3 dias para alertar antes da expiracao.

---

## Path de Gravacao

Reviewer grava o relatorio em path resolvido pela `active_track`:
- `type=trunk`: `{brain}/reviews/wave-{N}/_review.md`
- `type=branch`: `{brain}/reviews/branches/{slug}/wave-{N}/_review.md`

Quando ha re-revisoes, o arquivo recebe append-log com timestamp; nunca sobrescreve historico.

---

## `findings_forwarded[]` — devolver para quem ainda nao existe (v1.98.0+)

`finding_state: aberto | parcial | absorvido | recusado` pressupoe **alvo existente**. Declarar devolucao para uma lente que **ainda nao rodou** produziria aresta quebrada — entao nao se declara, e o canal cobre apenas o caso **minoritario**.

Medido: **15 das 44 acoes roteadas** apontavam para lentes das Ondas 7 e 8, que ainda nao tinham rodado; so 14 das 29 com `ref_lens` eram declaraveis. E esse **e o padrao normal de uma pipeline com ordem de dependencia**: *a Onda 2 descobre que quatro gaps sao da Lente 13, que roda na Onda 6 — quatro ondas adiante. Quem descobre nao e quem resolve, e quem resolve ainda nao existe.*

```yaml
findings_forwarded:              # devolucao para alvo FUTURO — sem aresta, por ora
  - finding_ref: string
    target_lens: integer         # a lente-dona (o roster diz em que onda ela roda)
    target_wave: integer
    reason: string
```

**Sem aresta, por escolha.** O bloco e lido como **entrada obrigatoria pelo `/dag` da onda-alvo** — fechando o laco pelo lado do DAG em vez do grafo. Quando o alvo nasce, a devolucao vira `findings_returned[]` normal.

## `finding_route_undeclared` — a metade estruturada fica vazia (v1.98.0+)

`suggested_actions[].owner_phase`/`ref_lens` nomeia o destinatario competente; `findings_returned[]` e o que **vira aresta** e volta para a modelagem. Os dois vivem **no mesmo frontmatter**, e o schema nao declarava relacao entre eles.

Medido: **44 `suggested_actions` escritas ao longo de sete ondas**, todas com `owner_phase` e `ref_lens` preenchidos, e `findings_returned[]` **vazio ou ausente nos mesmos sete relatorios** — **zero arestas durante seis ondas consecutivas**, com o passo 5.16 rodando em cada revisao sobre conjunto vazio.

**Nenhum mecanismo notou**, e cada um por uma razao correta: o `wave-reviewer` cobra `finding_state: aberto` em arestas **que existem**; o motor valida o **declarado**, e um bloco vazio e valido. *Um relatorio com 44 acoes roteadas e zero devolucoes passa por todos os portoes parecendo completo.*

**O sintoma e caracteristico: a informacao redundante degrada na direcao do campo em PROSA**, porque e o que o autor preenche naturalmente ao narrar o achado.

**Detector** (`medium`): o relatorio declara `suggested_actions[]` com `ref_lens` apontando artefato **existente** e nao ha entrada correspondente em `findings_returned[]`. Acao: declarar a devolucao, **ou** justificar por que a acao nao e devolvivel. Custo: **uma comparacao de conjuntos sobre dois campos do mesmo frontmatter** — a mesma forma da regra 16 do DAG, que e cross-check aritmetico nao-removivel entre duas identidades que devem bater.

## `review_scope: phase_2` — a unica producao de modelagem sem porta de revisao (v1.101.0+)

Toda onda tem `/wave-review`. **A Fase 2 nao tinha nenhuma** — e ela produz delta em **15 lentes**, o mais consequente do pipeline: e onde a decisao de stack encosta na modelagem. O motivo era de **forma, nao de escopo**: `wave: integer` e obrigatorio, e a Fase 2 **nao pertence a onda nenhuma** — ela toca lentes de sete ondas diferentes. *O relatorio nao podia ser escrito, entao nao era.*

Isso e diferente de uma revisao esquecida. O produto mais caro do pipeline nao tinha **onde** ser revisado; o `wave-reviewer` nao tinha como ser invocado sobre ele sem escrever um id invalido.

**A correcao e um campo, e ela nao move nada de lugar:**

- `review_scope: wave` (default) — tudo como antes; `wave` obrigatorio, `waves_touched` nulo. **Nenhum relatorio existente muda.**
- `review_scope: phase_2` — `wave: null`, e **`waves_touched[]` obrigatorio** com as ondas cujas lentes receberam delta. A revisao passa a ter a coordenada certa: nao *"a onda 6"*, e sim *"as lentes 21, 17 e 13, que vivem na onda 6, mais as das ondas 2, 3, 5, 7 e 8"*.

**O que a revisao de Fase 2 compara** (e por que a lista e diferente da de onda):

1. **Delta x ADR de stack** — cada campo novo cita o ADR que o autoriza. Fase 2 sem ADR e escolha de stack feita pela lente, fora do gate.
2. **Delta x Fase 1 da mesma lente** — a Fase 2 **especializa**; onde ela *contradiz* a Fase 1, ou a Fase 1 estava errada (e a correcao e devolucao) ou o gate decidiu contra a modelagem (e isso e `reopen`), e as duas saidas sao registraveis.
3. **Cobertura das 12 + 3** — quais lentes receberam delta e quais **nao**, com `phase_2_progress` como fonte. A assinatura de vazio-valido (`_core/EMPTY_EXTRACTION_INVARIANT.md`) vale integralmente: sem o total declarado, *"nenhuma lente pendente"* e indistinguivel de *"a varredura nao viu nenhuma lente"*.
4. **Achados devolvidos em aberto** cujo alvo e uma das 15 — a Fase 2 e frequentemente **o momento em que eles podem ser fechados**, porque a decisao que faltava acabou de ser tomada.

## Diferencas em relacao ao gap-radar

| Aspecto | gap-radar | wave-reviewer |
|---|---|---|
| Natureza | Estrutural (completude de schema, ancoras, refs) | Semantica (coerencia, cobertura, drift de DAG, divergencia canonica) |
| Quando | A qualquer momento como sondagem | Apos onda completa, antes de proxima |
| Output | Lacunas estruturais por artefato | Achados classificados por categoria semantica |
| Bloqueio | Nao bloqueia (info) | Bloqueia em `critical` com override registrado |
| Inputs | Schemas + paths + ancoras | Briefing + ondas + DAG + gates + trunk canonico |
| Track-aware | Sim | Sim — usa active_track como pista corrente, trunk como canonico |
