# Schema: Spec Review (Revisao Semantica de Spec SDD)

**Tipo:** Schema de saida estruturada
**Consumidores:** spec-reviewer agent, skill /spec-review
**Fase:** SDD (apos `delivery-cut` e/ou `slice-spec` gerados, antes de `/plan` ou `/task`)
**Catalogo canonico de EdgeType:** `schemas/_graph/edge-schema.md` (Secao "Catalogo de Tipos") — fonte unica para todos os valores aceitos em `manual_edges[].type`.

> **Convencao canonica de paths de branch (v1.7.0+):** todos os paths `branches/{slug}/`, `branches/{branch-slug}/` ou `branches/{branch_slug}/` referenciados neste schema devem ser interpretados como `branches/{NNN}-{slug}/` no filesystem real (NNN = indice cronologico zero-padded). O `branch_slug` canonico (sem prefixo) e a identidade. Path resolution via `metadata.yaml#tracks.branches[{slug}].index` ou glob `branches/*-{slug}/`. Ver `_core/BRANCH_FOLDER_NAMING.md`.

---

## Posicao no fluxo

O `spec-reviewer` e acionado depois que uma spec SDD foi gerada (recorte de entrega + spec de comportamento da fatia). Diferente do `wave-reviewer` (que revisa onda de modelagem), o `spec-reviewer` opera sobre a fase SDD e responde:

- A spec **cobre** os elementos do briefing/modelagem que ela se propoe a materializar?
- A spec esta **internamente coerente** entre suas partes (cenarios BDD vs invariantes vs SLOs vs criterios de aceitacao)?
- Quando track e branch: a spec **diverge** de algo no trunk canonico de forma nao reconhecida?
- A spec **drifta** das modelagens (lentes) que ela referencia (ex: cenario BDD aponta para Lente 4 que mudou)?
- Quando track e branch: a spec **cumpre o intent** declarado em `branch-manifest.md#intent` (purpose, scope_statement, out_of_scope)?
- A spec respeita a **linguagem ubiqua** do projeto?

Produz relatorio com **achados classificados por categoria e severidade**. Operador consultivo: bloqueia somente quando ha `critical`, com opcao de override registrado. Bloqueio incide sobre `/plan`, `/task`, `/implement` da fatia revisada.

---

## Estrutura (YAML)

```yaml
---
id: "spec-review-{spec-id}-{ISO-8601-timestamp}"
type: spec-review
spec_id: string                     # delivery-{id} ou slice-spec-{delivery-id}
spec_kind: delivery_cut | slice_spec
status: completed
created_at: "{ISO-8601}"
project_slug: "{project-slug}"
active_track:
  type: trunk | branch
  branch_slug: string | null

# Frontmatter Padrao do Grafo (referenciar schemas/_graph/edge-schema.md + schemas/_graph/graph-snapshot-schema.md)
sources:                            # spec revisada + briefing + branch-manifest + lentes ancoradas
  - path: string
    type: slice_spec | delivery_cut | briefing | branch_manifest | lens | gate_adr | other
    description: string
consumers: []                       # back-filled — geralmente vazio (review e folha)
manual_edges: []

# --- Canal de ENTRADA de achado (v1.81.0+ neste schema; v1.77.0 no wave-review) --
# O motor ja materializa `findings_returned[]` de QUALQUER artefato como edge
# `finding_returned_to` — faltava o CONTRATO deste relatorio. E por aqui que a
# `lens_divergences[]` da slice-spec (v1.80.0 §16) volta a lente competente: o dono
# de uma divergencia de modelagem e a fase de modelagem (P3/P8), nunca a spec.
findings_returned:
  - to: string                  # artefato-alvo; `path.md#secao` e devolucao DISTINTA de `path.md`
    finding_ref: string
    finding_state: aberto | parcial | absorvido | recusado  # v1.98.0+ — DERIVADO das action_state[]
    refusal_rationale: string | null   # OBRIGATORIO quando `recusado` — sem ele o motor
                                #   NORMALIZA para `aberto` (recusa sem racional e omissao
                                #   com aparencia de decisao)
    emitted_at: string                    # edges declaradas explicitamente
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

> **Nota sobre o grafo.** Reviews sao folhas no grafo. `inputs_consulted` (corpo) detalha o equivalente de `sources` por categoria. O `brain-map` materializa edges, marcando metadata.kind=spec-review.

```yaml
inputs_consulted:
  spec_path: string                          # path do delivery-cut ou slice-spec sob revisao
  briefing_path: string
  briefing_consolidated_path: string | null  # apenas se track e branch
  branch_manifest_path: string | null        # apenas se track e branch
  branch_intent: object | null               # snapshot de branch-manifest.md#intent (purpose, scope_statement, out_of_scope)
  modeling_anchors:                          # lentes referenciadas pela spec
    - lens_number: integer
      path: string
      anchor_section: string                 # secao especifica usada como ancora
  trunk_modeling_reference:                  # apenas se track e branch — modelagem trunk usada como canonica
    - lens_number: integer
      path: string
  gates:
    architecture: string[]                   # ADR paths usados como ancora
    stack: string[]                          # ADR paths (se aplicavel)
  related_specs:                             # outras specs relevantes para nao-objetivos cruzados
    - spec_id: string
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
  - id: string                               # finding-{seq}
    category: coverage_gaps | internal_incoherences | canonical_divergences | modeling_drift | branch_intent_drift | ubiquitous_language_drift | partial_substrate_read | application_scope_drift | partition_violation | substrate_staleness | dod_completeness_gap | design_canonical_divergence | transversal_binding_gap | unowned_compliance_obligation | content_profile_gap | empirical_binding_gap | cohesive_set_drift | cross_application_anchor_mismatch | additive_remediation_suspect | finding_unabsorbed | acceptance_criterion_is_transcribed_number | transversal_decision_uncited | frontend_required_undeclared | surface_lens_unanchored | lens_territory_gap | slice_territory_undeclared | territory_map_unapproved | stochastic_spec_orphan | stochastic_boundary_missing | territory_map_incomplete | slice_unit_unaddressed | target_from_single_sample | slo_target_vacuous | slo_derivation_stale | slos_deferred_with_destination | threshold_without_derivation | phase2_delta_unconsumed
  # v1.141.0 — `transversal_decision_uncited` (`medium`): decisao declarada
  #   transversal por lente, com superficie casando a fatia, nao citada e nao
  #   dispensada. NAO bloqueia: ID ausente != decisao perdida (medido — 6 de 12
  #   amostrados tinham a substancia e so o id faltando).
  #   **(v1.144.0) Corrigido aqui:** ate a v1.143.0 este identificador existia
  #   SO neste comentario e nao no enum acima — o `spec-reviewer` §5.12.2 o
  #   emitia e o schema nao o admitia (`finding_emitted_not_defined`). O
  #   comentario descrevia o valor com precisao e por isso passava por leitura
  #   humana; nenhum verificador le comentario.
  #
  # v1.144.0 — `frontend_required_undeclared` (`medium`) e
  #   `surface_lens_unanchored` (`high`): a fatia que constroi tela. Ver §5.11.1
  #   e §5.11.2 do `spec-reviewer` e as regras 11/15/22 do `slice-spec-schema`.
    severity: critical | high | medium | low | info
    blocking: boolean                        # default true se severity=critical
    # v1.114.0+ — o DESFECHO do achado, que nao tinha campo.
    #
    # Medido: **5 achados, 3 corrigidos na spec ANTES do `/plan`** — que e o
    # desfecho mais desejavel possivel — e **nenhum campo dizia que eles
    # deixaram de existir**. O relatorio e append-log; sem `status`, os tres
    # continuam sendo lidos como abertos por toda leitura posterior.
    #
    # Agrava: o `/readiness launch` (dimensao 7) le *"sem `critical` ABERTO"*.
    # **Sem `status`, "aberto" nao e computavel** — o portao decide sobre uma
    # propriedade que nenhum campo carrega, e a leitura conservadora (tudo
    # aberto) bloqueia entregas por achados ja resolvidos.
    status: open | corrected_in_spec | accepted_risk | superseded
    status_evidence: string | null           # obrigatorio quando status != open —
                                             #   a ancora da correcao ou o racional do aceite
    # v1.116.0+ — para ONDE o achado foi, quando ele nao e desta fatia.
    routed_to_slice: string | null           # a fatia IRMA que o absorve
    closed_by:
      severity_at_closure: critical | high | medium | low | info | null
      severity_changed_because: string | null
      # A severidade no FECHO nao e a mesma da abertura, e a diferenca e
      # informacao. Um achado que abre `medium` e fecha `critical` diz que a
      # investigacao encontrou mais do que o relato inicial; o inverso diz que
      # o relato inicial superestimou. Sem os dois numeros, o historico so
      # guarda o segundo, e **a calibragem de quem abre nunca melhora**.
      #
      # Caso pratico: `scope_larger_than_read` e acionavel justamente aqui —
      # quem o ve com frequencia **esta revisando por lista quando deveria
      # estar varrendo**, e so a serie de severidades revela isso.
    summary: string                          # uma frase
    detail: string                           # explicacao
    affected_elements:                       # elementos da spec afetados
      - kind: anchor_ref | bdd_scenario | invariant | slo | non_goal | acceptance_criterion
        id: string                           # id ou nome do elemento na spec
    affected_anchors: string[]               # paths + secoes do Brain
    evidence:
      - source: string                       # path de onde a evidencia foi extraida
        excerpt: string                      # trecho relevante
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
      - action: string                       # acao sugerida
        owner_phase: briefing | modeling | gate | dag | sdd | impl
        ref_lens: integer | null
    user_override: null | object             # preenchido se usuario aceitar bloqueio com justificativa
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
  blocking_count: integer                    # quantos achados bloqueantes ainda nao overrided
  overall_assessment: string                 # texto curto: "spec passa", "spec passa com ressalvas", "spec bloqueada"
  recommended_next_step: string

categories_explained:
  additive_remediation_suspect: "v1.76.1+ (emitido pela Doutrina de remediacao dos dois revisores). A correcao de um achado de classe ESTRUTURAL so ACRESCENTA — nenhuma subtracao foi avaliada. Severidade `medium`, nao bloqueante. Existe porque o vocabulario de remediacao e todo aditivo ('acrescentar campo', 'adicionar checagem') e nao ha passo que pergunte se a peca deve ENCOLHER: ciclos puramente aditivos plantam defeitos novos a cada rodada, e a natureza deles migra de dentro da peca nova para ENTRE pecas de remediacoes diferentes — o custo e composto. O finding era emitido pela doutrina desde a v1.76.0 e nao constava de nenhum enum: declarado numa ponta, nao cabeado na outra."
  coverage_gaps: "Elementos do briefing/modelagem dentro do escopo declarado da spec que nao foram referenciados nem em anchor_refs nem em non_goals."
  internal_incoherences: "Inconsistencias internas a spec — cenario BDD que viola invariante; SLO sem NFR ancorado; criterio de aceitacao sem teste mapeado; non_goal que entra em conflito com escopo."
  canonical_divergences: "Spec na branch propoe algo que altera trunk canonico (ADR invalidado, cenario BDD reescrito, contrato com versao incompativel) — alerta consciente."
  modeling_drift: "Anchor_ref aponta para artefato de modelagem cuja secao mudou apos a spec ter sido gerada (ID instavel) ou para artefato inexistente."
  branch_intent_drift: "Spec da branch contradiz seu proprio intent declarado em branch-manifest.md (toca algo listado em out_of_scope; fica fora de scope_statement; muda purpose declarado)."
  ubiquitous_language_drift: "Termos da Lente 1 (glossario ubiquo) usados de forma divergente na spec — variantes/traducoes silenciosas."
  substrate_staleness: "(v1.51.0+) A spec consome subsistemas/contratos consolidados em sdd/substrate.md, mas o substrate esta mais velho que uma ou mais lentes que ele consolida (edge derived_from stale via _graph), OU a spec referencia um subsistema/contrato que nao consta na matriz do substrate. O substrate e o contrato-de-transferencia macro->SDD; spec que o ignora ou que corre sobre substrate defasado carrega risco silencioso."
  dod_completeness_gap: "(v1.51.0+) O Definition of Done derivado (§12 da slice-spec) nao cobre todas as ativacoes condicionais aplicaveis a fatia (ex: fatia toca componente estocastico mas o DoD nao exige eval; fatia materializa entrega mas o DoD nao exige o ladder devops; fatia toca superficie frontend mas o DoD nao exige fidelidade de art-direction/responsividade). O DoD e derivado pelo sdd-slice mas nunca era re-verificado por completude contra as lentes ativadas."
  design_canonical_divergence: "(v1.51.0+) A spec cobre superficie de UI (ancora lens-05/06/07/31) mas ignora ou contradiz o substrato de design canonizado (core/art-direction/, core/wireframes/, core/brand/) que cobre aquela superficie — ex: spec sem frontend_profile onde ha art-direction canonizada; criterio de aceite que contraria o resultado inegociavel de uma secao. Analogo a como o wave-reviewer emite art_direction_canonical_not_consulted na fase de modelagem, agora no nivel da spec."
  content_profile_gap: "(v1.54.0+) A spec toca superficie de conteudo escrito — qualquer artefato cujo valor primario e o TEXTO lido por humano ou por modelo (familias F1-F6 do content-writing-protocol) — mas nao declara content_profile (§14), deixando a fatia chegar a implementacao sem saber que pecas de texto ela demanda. Tambem dispara quando o content_surface_inventory aprovado da Lente 29 enumera peca cuja superficie a fatia toca e o profile omite. Severidade high; critical quando peca legal_institutional nao carrega human-gate no DoD (P1). Nunca cobra inventario nao-aprovado nem superficie que a fatia nao toca."
  transversal_binding_gap: "(v1.52.0+; devops v1.57.0+; compliance v1.70.0+) A spec toca uma superficie transversal (sensivel de seguranca, cruzamento de plane, superficie de dados, componente agentico, materializacao de entrega/devops, ou superficie regulada) com o substrato correspondente canonizado (core/security/, core/compliance/, core/system-planes/, core/data-vision/, core/harness/, core/devops/), mas nao declara o binding correspondente nem lifta as medidas empiricas (P0 de seguranca, obrigacoes regulatorias P0/P1 com a evidencia exigida, failure modes de plane, contratos de sinal, limites de harness, invariantes de entrega) para acceptance_criteria/invariantes/DoD. Para compliance so e cobrada a obrigacao do _obligation-register.md cujo dono downstream e o territorio da fatia — obrigacao com dono em outro protocolo (security dominio N, devops, data-vision, Lente N, familia F4 do content-writing-protocol, processo humano) e cross-ref, nunca duplicada; a autoria do texto legal permanece cobrada em content_profile_gap (familia F4, human-gate). Para devops o binding materializa via devops_outline (§11) + devops_required: a fatia produz artefato de entrega (iac_module/ci_workflow/cd_config/environment_config/container_build/runbook/dev_tooling) com core/devops/ canonizado mas devops_required omitido/false ou devops_outline sem os invariantes de entrega liftados. Sem isso a spec e aprovada cega a verdade empirica que o impl-reviewer vai cobrar depois (fidelity gaps). Analogo ao design_canonical_divergence, estendido as superficies transversais nao-design."
  territory_map_incomplete: "(v1.156.0+; nomeado pela v1.153.0 no substrate-schema e no sdd-substrate SEM emissor — a release que generalizava a classe declarado-sem-fiacao a instanciou no ato) territory_map com gate_approved_at preenchido e len(classes)+len(classes_absent) != 15: classe sem adjudicacao — nem governada, nem ausente-com-razao. Severidade medium. Nao dispara sem gate aprovado. Emissor: spec-reviewer §5.11.3-bis."
  slice_unit_unaddressed: "(v1.156.0+; nomeado pelo sdd-slice passo 5 desde v1.139.0 sem enum nem emissor) Unidade `core` do mapa de decomposicao em unaddressed[] SEM razao — ela foi decidida no gate como pertencente a fatia; ignora-la em silencio desfaz decisao humana. Severidade high. Emissor: spec-reviewer §5.1 (leitor do slice_unit_coverage, canonizado no schema em v1.156.0)."
  target_from_single_sample: "(v1.156.0+; nomeado nos comentarios do slice-spec §5 desde v1.117.0 sem emissor) Alvo numerico com samples: 1 ou sem samples/measured_range — 641 ns de amostra unica virou 1.280-1.481 ns em 6. Severidade medium. Date-gate v1.156.0. Emissor: spec-reviewer §5.18."
  slo_target_vacuous: "(v1.156.0+) Alvo satisfeito por construcao (headroom absurdo; mecanismo parado — SLO de >=60% satisfeito com 100% porque o mecanismo parara). Severidade medium. Date-gate v1.156.0. Emissor: spec-reviewer §5.18."
  slo_derivation_stale: "(v1.156.0+) derived_from[] apontando medida re-derivada depois — piso comparado entre datas de derivacao diferentes conclui piora onde mudou o denominador. Severidade medium. Date-gate v1.156.0. Emissor: spec-reviewer §5.18."
  slos_deferred_with_destination: "(v1.156.0+) SLO adiado sem destino declarado — adiar com destino e planejamento; sem destino e esquecer com recibo. Severidade medium. Date-gate v1.156.0. Emissor: spec-reviewer §5.18."
  threshold_without_derivation: "(v1.156.0+; a mais cara do cluster) thresholds[] sem derivation — errar limiar de RECUSA produz dado descartado que nao volta. Severidade high. Date-gate v1.156.0. Emissor: spec-reviewer §5.18."
  phase2_delta_unconsumed: "(v1.157.0+) A spec ancora lente cujo node e cohesive_index com parte phase-2 presente e nada evidencia o consumo do delta — a Fase 2 chegava ao SDD como um booleano por track e uma fatia podia ancorar a versao agnostica de lente reprocessada sem que nada acusasse. Severidade medium. Date-gate v1.157.0; nao dispara sem parte phase-2. Emissor: spec-reviewer §5.19."
  stochastic_spec_orphan: "(v1.155.0+; prometido pelo stochastic-spec-schema desde v1.25.0, sem emissor ate aqui) Fronteira estocastica declarada (has_stochastic_component: true ou secao presente) numa fatia em que nenhum gatilho do sdd-stochastic e verdadeiro — Lente 21 sem llm_posture/eval_strategy/agentic_workflows ativos para a fatia, briefing sem componente IA no escopo, nada sustentando. Severidade medium. Fronteira morta e custo puro: evals contra componente que nao existe. Date-gate v1.155.0. Emissor: spec-reviewer §5.17. Acao: remover a fronteira OU nomear o gatilho real."
  stochastic_boundary_missing: "(v1.155.0+) O inverso do orphan, e o mais caro: algum gatilho do sdd-stochastic e verdadeiro (fatia ancora Lente 21 com postura ativa; evaluation_required: true com componente nomeado) e has_stochastic_component esta false/ausente — a fatia toca IA e declara que nao toca; o /plan passa, o EDD nunca roda, e contrato/golden/guardrails/degradacao nao existem para um componente que existe. Severidade high. Date-gate v1.155.0. Emissor: spec-reviewer §5.17. Acao: rodar /spec --stochastic para materializar a fronteira."
  empirical_binding_gap: "(v1.57.0+) A spec toca o territorio de uma pasta core/ GENERICA canonizada (canonical_topic empirical_proof|freeform — prova empirica de /empirical: seletores validados, payloads de API, limites, fluxos provados) conectada ao escopo da fatia via provenance de lente ancorada (a lente roteou a verdade) OU via edge empirical_anchor de secao de briefing em escopo, mas a spec nao reflete essa verdade em transversal_bindings.empirical nem lifta as restricoes objetivas para acceptance_criteria/invariantes/DoD. Severidade high quando o artefato declara restricao objetiva que a spec contradiz/omite; medium quando so nao referenciada. Exclui por design architecture_vision (non_binding), component_orchestration (v1.70.0+ — non_binding_upstream per-processo, chega a spec so pela Lente 13, sua consumidora primaria whole-substrate), design_system, tribunais, product_vision e _strategic/. Quando so a rota briefing_anchor acha o node (a lente nao roteou), e sinal de possivel gap de modelagem — warning, nunca resolucao local (P3/P8)."
  acceptance_criterion_is_transcribed_number: "(v1.92.0+) Criterio de aceitacao cuja UNICA afirmacao e um delta numerico ('a suite passa de 508 para 512 testes'). Severidade high. Ele parece preciso e e o oposto: nao afirma propriedade nenhuma do produto — transcreve um numero de uma execucao passada, e quatro testes que nao verificam nada o satisfazem tao bem quanto quatro que verificam tudo. E quebra por motivo CERTO: uma fatia irma que acrescenta um teste o derruba sem que nada esteja errado, e o desfecho e sempre atualizar o numero — manter o criterio vivo e o mesmo ato que o esvazia. Cura: reescrever, nunca remover — a propriedade invariante vai para `property_asserted`, e o numero, quando informativo, vira `expected_delta` (contexto derivado, nunca a afirmacao)."
  finding_unabsorbed: "(v1.81.0+, passo 5.15) Achado devolvido A SPEC sob revisao via edge `finding_returned_to` continua com `finding_state: aberto`. Severidade medium na primeira revisao em que aparece, high a partir da segunda (reincidencia: o achado voltou, foi ignorado, e voltou de novo). Mesma regua do wave-reviewer 5.16 — este cobra o OUTRO lado do mesmo canal: la o alvo e um artefato de modelagem, aqui e a spec. `recusado` sem racional registrado conta como `aberto` (o motor normaliza). Snapshot sem a chave no indice: no-op DECLARADO no relatorio, nunca silencioso."
  unowned_compliance_obligation: "(v1.70.0+) Uma obrigacao de core/compliance/_obligation-register.md que a spec liftou — ou que cobre o territorio da fatia — nao carrega Dono downstream nomeado (campo vazio, ausente, ou preenchido com placeholder do tipo 'a definir'/'TBD'). Obrigacao sem dono e lacuna, nao registro: e o campo que impede a conformidade de sumir entre briefing e implementacao, e sem ele a spec nao tem a quem liftar. Severidade high; critical quando a obrigacao e P0. Dono da correcao e a fase de briefing (/compliance + /canonize), nunca a spec (P3/P8) — nomear o dono no _obligation-register.md e recanonizar. Ja emitido pelo /canonize como guard de canonizacao e declarado em compliance-artifact-schema.md; a partir de v1.70.0 o spec-reviewer tambem o emite (contrato de skills/compliance-domains/SKILL.md §9.3). Opt-in — nunca cobra core/compliance/ nao-canonizado nem obrigacao cujo dominio a fatia nao toca. NAO e aconselhamento juridico."
  broken_anchors_detected_in_freshness_gate: "Ancoras `broken` em anchor_refs[] da spec detectadas pelo `/brain-map check` ao iniciar review. v1.1.1+: nao bloqueia o review (era bloqueio em v1.1.0); cada ancora vira finding `critical` no relatorio. Razao: review e o lugar onde broken anchors sao descobertas — bloquear cria chicken-and-egg em projetos com multiplas branches paralelas. Princípio P1: humano decide via override ou correcao."
  transversal_decision_uncited: "(v1.141.0+) Uma decisao que uma lente da track declarou transversal em `transversal_decisions[]`, cuja `applies_to.surface` casa a superficie da fatia, nao e citada por spec nenhuma e nao tem razao de nao-aplicabilidade registrada. Severidade `medium`, NAO bloqueante: ID ausente nao e o mesmo que decisao perdida — medido, 6 de 12 amostrados tinham a substancia presente e so o identificador faltando, e misturar as duas populacoes num bloqueio unico cura a errada. Denominador e o conjunto DECLARADO transversal pela lente, nunca o catalogo de eixos inteiro."
  frontend_required_undeclared: "(v1.144.0+) A spec omite o campo `frontend_required` (nem true nem false). Severidade `medium`. Enquanto o campo nao existe, a fatia que constroi tela e a fatia que nao constroi sao indistinguiveis para todo scan a jusante: nao ha afirmacao para contradizer. E a flag que converte 'nao detectei' em 'declarei que nao' (ABSENCE_CLAIM_PROTOCOL), na mesma exigencia de `false` explicito que a v1.57.0 ja faz ao devops_required. Date-gate: cobrada em spec produzida a partir da v1.144.0."
  surface_lens_unanchored: "(v1.144.0+) A spec declara `frontend_required: true` e nao ancora nenhuma das cinco lentes de superficie (lens-05-experience, lens-06-ui-macro, lens-07-components, lens-29-content, lens-31-surfaces) em anchor_refs[]. Severidade `high`. Scan ESTRUTURAL: nao depende de substrato core/ canonizado (como o design_canonical_divergence) nem de declaracao previa de lente (como o transversal_decision_uncited) — o antecedente e um booleano que toda spec declara, e por isso ele dispara num projeto onde ninguem canonizou nem declarou nada. Medido num corpus de 26 fatias: 16 de 19 fatias que construiram tela nao ancoraram lente de superficie nenhuma, 80% dos arquivos de tela de producao vieram delas, e a lente de experiencia foi ancorada por uma unica fatia — a unica que nao constroi tela. O mecanismo e de canal e nao de disciplina: os eixos que atravessam ou sao necessarios para compilar ou tem linha de lift no sdd-slice §4.3, e a superficie de tela nao tinha nenhum dos dois. Cura: ler e ancorar a lente de superficie competente, nao preencher um bloco. Date-gate: cobrada em spec produzida a partir da v1.144.0; spec anterior e divida registrada, nunca bloqueada."
  lens_territory_gap: "(v1.153.0+) A spec declara uma `class` em `touches[]` e nao ancora nenhuma lente que governe aquela classe como `primary` em `_core/LENS_TERRITORY_MAP.md`. GENERALIZA o `surface_lens_unanchored` de UM territorio para os quinze — e a regra 22 permanece, como o caso particular de `user_surface` com antecedente proprio. Escada de severidade por classe: `high` para delivery_pipeline, persistence_schema, security_surface e user_surface (as quatro cujo esquecimento ja custou em producao no corpus medido); `medium` para as onze restantes. Medido em 26 fatias e 165 pares (fatia, lente) lidos das arestas tipadas: sete lentes ancoradas por UMA fatia cada (3%) — custo, plataforma, release, conteudo, estrutural, times, experiencia —, com a onda 7 inteira nesse patamar e sem padrao de quem lembrou. Nota de metodo: a primeira passada buscou lens-NN no TEXTO das fatias e achou 18% de ausencia; refeita contra o grafo, achou 84% — mencao em prosa nao e ancora no grafo. `transversal_bindings` preenchido NAO satisfaz este finding: o canal core/ nao substitui a lente, ele a CONTORNA (fatias que liftaram core/devops seguem sem ancorar lens-25 nem lens-23). `secondary` tambem nao satisfaz. Duas pre-condicoes: `territory_map.gate_approved_at != null` e `touches[]` presente. Date-gate: cobrada a partir da v1.153.0."
  slice_territory_undeclared: "(v1.153.0+) A spec nao declara `touches[]`. Severidade `low`, NUNCA bloqueante — e a divida das specs anteriores a v1.153.0. `touches: []` e afirmacao legitima (fatia que so escreve documentacao) e sai calado; ausente e omissao, e a diferenca entre as duas tem curas opostas (EMPTY_EXTRACTION_INVARIANT)."
  territory_map_unapproved: "(v1.153.0+) O projeto tem `sdd/substrate.md#territory_map` com `gate_approved_at: null`, ou nao tem o bloco. Severidade `info`. O `lens_territory_gap` NAO roda enquanto isso valer — um mapa proposto por agente e nunca conferido cobraria fatias contra globs que ninguem validou, e o primeiro falso-positivo de um gate novo e o que faz o operador desliga-lo. Cura: rodar `/spec substrate --territory` e aprovar o mapa proposto."
```

---

## Categorias de Achados

### `coverage_gaps`
A spec declara escopo (delivery-cut.scope_statement, slice-spec elements), e o briefing/modelagem listam elementos relevantes para esse escopo que nao aparecem nem como `anchor_refs` nem como `non_goals`. Ex: spec de checkout tem cenarios BDD para `pagamento_aprovado` e `pagamento_recusado`, mas o briefing menciona `pagamento_pendente_revisao` e a spec nao trata.

Severidade: `critical` se o elemento e requisito regulatorio/contratual; `high` se e explicito no briefing/lente; `medium` caso contrario.

### `internal_incoherences`
Cruzar partes da propria spec:
- Cenario BDD (`when/then`) viola um invariante listado em `invariants[]`.
- SLO declarado nao tem `nfr_ref` apontando para Lente 2.
- Criterio de aceitacao do tipo `deterministic` sem `test_mapping`; ou `stochastic` mapeando para teste deterministico.
- `non_goal` cuja descricao se sobrepoe ao `scope_statement`.
- Cenario BDD com `behavior_ref` apontando para lente que nao consta em `anchor_refs`.

Severidade: `high` por default; `critical` se invalida criterio de aceitacao.

### `canonical_divergences` (apenas se track e branch)
Spec na branch propoe algo que altera trunk canonico:
- `adr_refs[]` apontam para ADR invalidado pela branch (consistente com `branch-manifest.md#canonical_divergences.adr_invalidations[]`).
- Cenario BDD foi reescrito vs trunk e a divergencia nao consta em `canonical_divergences.modeling_semantic_shifts[]`.
- Versao de contrato em `contract_refs[]` e incompativel com a versao usada em specs do trunk.

Severidade: `high` se a divergencia e o **proposito** da branch (esperada e declarada); `critical` se nao e justificada pelo briefing da branch ou nao consta em `canonical_divergences`.

### `modeling_drift`
- Anchor_ref aponta para path inexistente ou secao removida.
- Anchor_ref aponta para secao que mudou semanticamente apos a spec ter sido escrita (detectavel via comparacao de timestamps + drift textual da secao).

Severidade: `critical` se a ancora quebrou (artefato/secao nao existe mais); `medium` se a secao mudou mas a referencia ainda e parcialmente valida.

### `branch_intent_drift` (apenas se track e branch)
Apenas aplicavel quando `active_track.type=branch` e `branch-manifest.md#intent` esta preenchido:
- Spec toca artefato listado em `out_of_scope[]`.
- Spec define escopo que nao se enquadra em `scope_statement`.
- Spec executa acao incompativel com `purpose` declarado (ex: purpose `extend` mas spec invalida ADR canonico — isso pertence a purpose `correct_propagated`).

Severidade: **`critical` por default (v1.5.0+)** — qualquer drift do intent declarado da branch e bloqueante. Razao: `branch-manifest.md#intent` e contrato (P14); spec que viola contrato declarado introduz divergencia silenciosa entre o que a branch promete e o que entrega, comprometendo rastreabilidade canonica e revisao downstream. Override exige justificativa textual explicita do operador (registrada em `reviews/branches/{slug}/spec-review/{spec_id}.md#overrides`).

Excecoes documentadas que rebaixam para `high` (justificativa registrada no finding, evidence apontando a regra):
- `scope_statement` divergente apenas por **expansao incremental aditiva** que nao toca `out_of_scope[]` nem rompe `purpose` — usuario pode ter omitido detalhe verificado em runtime. Recomendacao: expandir `scope_statement` no manifest e re-rodar review.
- Drift em **branch i18n-*** sub-tipo `i18n_intent_drift` permanece com a graduacao propria (high/medium) declarada na proxima secao — i18n e categoria com regras especificas e severidades pre-modeladas no protocolo.

Quando aplicar `critical` vs `high` em duvida: assumir `critical`. Excecoes sao explicitas e enumeradas.

#### Sub-tipo `i18n_intent_drift` (v1.0.0+) — branches `i18n-*`
Aplicavel quando `id` da branch casa com pattern `^branch-i18n-.*` e `intent.i18n_targets[]` esta populado. Detecta specs que rompem o contrato i18n da branch:

- **Spec toca dominio, gates ou contratos centrais (nao-conteudo).** Branch `i18n-*` declara expansao de locale como `purpose: extend` e tem como escopo natural traducao/conteudo. Se a spec toca:
  - Modelagem de dominio (Lente 1, 4, 11) — alteracao de bounded context, entidade ou evento.
  - Decisoes arquiteturais (gates) — extensao ou reabertura.
  - Contratos de integracao (Lente 12) — alteracao de superficie de API.
  - Estrutura de dados (Lente 22) — alteracao de schema persistente.
  
  Severidade: **`high`**. Mensagem canonica: "Branch i18n-* nao deve alterar {dominio|gates|contratos|dados} centrais — escopo declarado e expansao de locale. Considere abrir branch separada com purpose adequado".

- **Spec adiciona/altera locale fora de `intent.i18n_targets[]`.** Spec da branch produz traducao/conteudo para locale `X` mas `X` nao consta em `i18n_targets[]`. Severidade: **`high`**. Mensagem canonica: "Locale `{X}` nao declarado em branch-manifest.md#intent.i18n_targets — adicionar a lista ou remover da spec".

- **Spec toca locale ja em `metadata.product_locales.supported[]` sem alterar conteudo.** Spec retoca locale ja suportado sem agregar valor (refactor de traducao existente). Severidade: `medium`. Recomendacao: "Mover para fix direto ou branch com purpose: adjust".

Acao corretiva: revisar escopo da spec ou expandir `intent.i18n_targets[]` no `branch-manifest.md` com justificativa.

#### Sub-tipo `malformed_intent` (v0.12.5+)
Validacao de coerencia interna do proprio `intent` declarado em `branch-manifest.md`. Detecta intent semanticamente vazio ou incoerente que passa pelo gate de "intent preenchido" mas nao serve como contrato real:

- **`purpose: replace` com `out_of_scope: []` vazio.** Replace e a operacao mais agressiva (substitui canonico do trunk); declarar zero nao-objetivos significa que a branch substitui *tudo* — se for de fato a intencao, deve ser registrado como tal com justificativa explicita; caso contrario, e intent malformado.
- **`purpose: correct_propagated` sem ADR canonico em `canonical_divergences.adr_invalidations[]`.** Correct_propagated implica invalidacao declarada de algum ADR; sem invalidacao registrada, o purpose esta incoerente com o estado da branch.
- **`scope_statement` curto demais.** Menor que 30 caracteres ou texto generico (ex: "various changes", "ajustes", "etc."). Intent que nao consegue declarar escopo de forma minimamente verificavel nao e contrato.
- **`out_of_scope` listando elementos que estao em `scope_statement`.** Contradicao textual interna — branch nao pode declarar fazer e nao fazer a mesma coisa.
- **`purpose: adjust` com `adr_invalidations[]` populado.** Adjust pressupoe ajuste sem invalidar canonico; com invalidacoes presentes, o purpose deveria ser `replace` ou `correct_propagated`.

Severidade: sempre `critical` — intent malformado e bloqueante porque o `spec-reviewer` nao consegue avaliar `branch_intent_drift` semanticamente sobre intent vazio. Override exige justificativa textual explicita do usuario.

Acao corretiva: corrigir `branch-manifest.md#intent` e re-rodar `/spec-review`.

### `ubiquitous_language_drift`
Termos do glossario do dominio (Lente 1) usados na spec de forma divergente:
- Sinonimos silenciosos (`pedido` vs `order` vs `compra`).
- Traducoes nao acordadas (`pagamento` vs `payment` vs `transacao`).
- Termo presente na spec mas ausente do glossario.

### `substrate_staleness` (v1.51.0+)
O substrate (`sdd/substrate.md`) e o contrato-de-transferencia entre a pipeline macro (modelagem) e o SDD (`sdd-substrate` principio 6). O spec-reviewer valida a spec contra ele:
- **Substrate defasado.** Alguma lente que o substrate consolida mudou apos o substrate ter sido gerado (edge `derived_from` com `status: stale` via `_graph`). A spec corre sobre um mapa de subsistemas/contratos potencialmente desatualizado.
- **Referencia fora do substrate.** A spec referencia um subsistema, contrato ou ownership que nao consta na matriz do substrate. Sinal de que o substrate precisa ser regenerado ou de que a spec extrapola o recorte consolidado.

Severidade: `high` por default (auditavel, o operador decide regenerar substrate ou prosseguir); `critical` quando a divergencia afeta um contrato de fronteira (Lente 12) ainda nao refletido no substrate.

### `dod_completeness_gap` (v1.51.0+)
O Definition of Done (§12 da slice-spec) e derivado das lentes ativadas pela fatia, mas ate v1.50.0 nunca era re-verificado por completude. O spec-reviewer confere que o DoD cobre as ativacoes condicionais aplicaveis:
- Fatia toca componente estocastico (ancora Lente 21 / `evaluation_required: true`) mas o DoD nao exige passagem de eval.
- Fatia materializa artefato de entrega (`devops_required: true`) mas o DoD nao exige o ladder de verificacao devops.
- Fatia toca superficie frontend (`frontend_profile` presente) mas o DoD nao exige fidelidade de art-direction/responsividade.

Severidade: `high` — um DoD incompleto deixa a fatia "pronta" sem cobrir sua verdadeira estrategia de validacao.

### `design_canonical_divergence` (v1.51.0+)
A spec cobre superficie de UI (ancora lens-05/06/07/31) mas ignora ou contradiz o substrato de design canonizado que cobre aquela superficie — o analogo, no nivel de spec, do `art_direction_canonical_not_consulted`/`wireframes_canonical_not_consulted` que o `wave-reviewer` emite na fase de modelagem:
- Spec cobre pagina com `core/art-direction/pages/{page}.md` canonizada mas nao declara `frontend_profile` nem ancora a art-direction.
- Criterio de aceite que contraria o "resultado inegociavel" de uma secao da art-direction.
- Wireframe canonizado (`core/wireframes/`) define secoes que a spec silenciosamente omite.

O spec-reviewer resolve a camada de design via grafo (`node_index` + `pointed_from_briefing`), nunca varrendo `core/` a mao. Severidade: `high` (a direcao de arte canonizada e contrato de fidelidade, nao inspiracao).

### `frontend_required_undeclared` (v1.144.0+)
A spec omite o campo `frontend_required` — nem `true`, nem `false`. Severidade `medium`, nao bloqueante.

Enquanto o campo nao existe, a fatia que constroi tela e a fatia que nao constroi sao **indistinguiveis para todo scan a jusante**: nao ha afirmacao para contradizer. As tres flags irmas (`tests_required`, `evaluation_required`, `devops_required`) ja exigem valor explicito; esta e a quarta, e e a unica cujo `false` carrega informacao sobre a **superficie do produto** e nao sobre a estrategia de teste.

**Date-gate:** cobrada em spec produzida a partir da v1.144.0.

### `lens_territory_gap` (v1.153.0+)
A spec declara uma `class` em `touches[]` e **nao ancora nenhuma** lente que governe aquela classe como **`primary`** em `_core/LENS_TERRITORY_MAP.md`.

**Generaliza o `surface_lens_unanchored` de um territorio para os quinze**, e a regra 22 **permanece**: ela e o caso particular de `user_surface`, com antecedente proprio (`frontend_required`) que nao depende do `territory_map` estar aprovado — e por isso continua sendo o unico dos dois que funciona num projeto que ainda nao aprovou mapa nenhum.

| severidade | classes | razao |
|---|---|---|
| `high` | `delivery_pipeline`, `persistence_schema`, `security_surface`, `user_surface` | o esquecimento **ja custou em producao** no corpus medido |
| `medium` | as onze restantes | consultivo, com classe e lentes **nomeadas** |

**A medicao.** 26 fatias, **165 pares (fatia, lente) distintos**, lidos das arestas tipadas do grafo:

| lentes | fatias que as ancoram |
|---|---|
| dominio 80% · privacidade 65% · riscos 57% · comportamento 46% | as que **viajam** |
| **custo, plataforma, release, conteudo, estrutural, times, experiencia** | **uma fatia cada (3%)** |

**A onda 7 inteira** em 3%, e **sem padrao de quem lembrou**. *Nenhuma olhou porque o processo mandou.*

> **Nota de metodo.** A primeira passada buscou `lens-NN` no **texto** das fatias e achou 18% de ausencia; refeita contra o grafo, **84%**. *Mencao em prosa nao e ancora no grafo.*

**Nem `transversal_bindings` nem `secondary` satisfazem.** O canal `core/` **contorna** a lente em vez de substitui-la: fatias que liftaram `core/devops` seguem sem ancorar `lens-25` nem `lens-23`. E ancorar uma lente `secondary` e olhar para outra coisa que acontece no mesmo artefato.

**Pre-condicoes:** `territory_map.gate_approved_at != null` (senao `territory_map_unapproved`, `info`) e `touches[]` presente (senao `slice_territory_undeclared`, `low`).

**Date-gate:** cobrada em spec produzida a partir da v1.153.0.

### `surface_lens_unanchored` (v1.144.0+)
A spec declara `frontend_required: true` e **nao ancora nenhuma** lente de superficie em `anchor_refs[]`: nem `lens-05-experience`, nem `lens-06-ui-macro`, nem `lens-07-components`, nem `lens-29-content`, nem `lens-31-surfaces`. Severidade `high`.

**O que distingue este scan dos dois vizinhos:**

| Scan | Antecedente | Fica calado quando |
|---|---|---|
| `design_canonical_divergence` (§5.11) | superficie de UI **+** `core/art-direction`/`core/wireframes` canonizado | ninguem canonizou substrato de design |
| `transversal_decision_uncited` (§5.12.2) | alguma lente declarou `transversal_decisions[]` | ninguem declarou nada — o default e vazio |
| **`surface_lens_unanchored` (§5.11.2)** | **`frontend_required: true`** — um booleano que toda spec declara | a fatia nao constroi tela |
| **`lens_territory_gap` (§5.11.3)** | **`touches[]` + `territory_map` aprovado** — o territorio derivado do que a fatia escreve | a fatia nao toca artefato governado, **ou** o mapa do projeto ainda nao passou pelo gate humano |

Os dois primeiros tem dependencia de bootstrap: num projeto novo, onde nada foi canonizado e nenhuma lente declarou obrigacao transversal, **os dois ficam calados e a fatia de tela passa**. Este nao tem: o antecedente e estrutural.

**A medicao que o originou.** Corpus de 26 fatias entregues:

| medida | resultado |
|---|---|
| fatias que construiram tela sem ancorar lente de superficie | **16 de 19** |
| arquivos de tela de producao vindos dessas fatias | **119 de 147 (80%)** |
| fatias que ancoraram `lens-05-experience` | **1 de 26** — e e a unica que **nao** constroi tela |

**O mecanismo e de canal, nao de disciplina.** Os eixos que atravessam a pipeline tem um dos dois: ou nao se compila sem eles (dominio, comportamento, eventos — 1606 ancoras, 28 das 32 lentes consumidas), ou o `sdd-slice` §4.3 os **lifta automaticamente** de `core/` (seguranca, compliance, planes, dados, harness, entrega). A superficie de tela nao tinha nenhum dos dois. A prova em duas fatias do mesmo autor no mesmo dia: a fatia de auth **liftou** `core/security`, e **nao** liftou os estados obrigatorios de UI. A diferenca nao foi cuidado — foi ter ou nao ter estrada.

**Cura:** ler a lente de superficie competente e ancora-la. E por isso que o finding e proprio e nao um bullet do `transversal_binding_gap`: aquele se conserta **preenchendo um bloco de binding**, este se conserta **abrindo a lente**. Causa distinta, conserto distinto, nome distinto (`ONTOLOGY_PROTOCOL`).

**Date-gate (doutrina v1.121.0):** cobrada em spec produzida a partir da v1.144.0; spec anterior e **divida registrada, nunca bloqueada**.

### `transversal_binding_gap` (v1.52.0+)
A spec toca uma superficie transversal com o substrato correspondente canonizado, mas nao lifta a verdade empirica ja decidida para o tempo de spec — deixando-a para o `impl-reviewer` cobrar depois do codigo. Estende o `design_canonical_divergence` as superficies transversais nao-design:
- **Seguranca:** spec toca superficie sensivel (auth, secrets, input externo, pagamentos, multi-tenant, upload) com `core/security/` canonizado mas nao declara `transversal_bindings.security` nem lifta as medidas P0/P1 dos dominios tocados (headers/CSP, rate-limit, secrets-por-referencia, tenant-do-token, validacao de input, spans de audit) para acceptance_criteria/DoD.
- **Compliance (v1.70.0+):** spec toca superficie regulada (consent, DSR/RTBF, retencao legal, transferencia internacional, texto legal, decisao automatizada, documento fiscal, acessibilidade de fluxo critico) com `core/compliance/` canonizado mas nao declara `transversal_bindings.compliance` nem lifta as obrigacoes P0/P1 dos dominios tocados — com regime, prioridade e a evidencia exigida como item de DoD — para acceptance_criteria/DoD. So e cobrada a obrigacao cujo **dono downstream** (campo obrigatorio do `_obligation-register.md`) e o territorio da fatia; obrigacao com dono em outro protocolo entra como cross-referencia, nunca duplicada — a mesma fronteira do `impl-reviewer` §3.8.1. Ate v1.69.0 a obrigacao so reaparecia no `compliance_fidelity_gap`, depois do codigo. A autoria do texto legal permanece cobrada em `content_profile_gap` (familia F4, human-gate obrigatorio) e a mecanica de protecao no bullet de seguranca. **NAO e aconselhamento juridico.**
- **System-planes:** spec cruza fronteira de subsistema/plane com `core/system-planes/` canonizado mas nao lifta os failure modes catalogados (dedup por id, DLQ, tenant isolation, timeout em cascata) para invariantes/AC.
- **Data-vision:** spec toca superficie de dados com `core/data-vision/` canonizado mas nao lifta os contratos de sinal (product-signal-strategy, data-contract-posture) para AC.
- **Harness:** spec de fatia agentica com `core/harness/` canonizado mas nao lifta os contratos do agente (guardrails, recursion/cost limits, HITL points, postura de raciocinio) para invariantes/AC — alem do `evaluation_outline` que ja aponta a intencao de eval.

O spec-reviewer resolve os substratos via grafo (`node_index` + `pointed_from_briefing`), nunca varrendo `core/` a mao, e **nunca cobra substrato nao-canonizado** (opt-in). `core/architecture-vision/` NAO e cobrado aqui (non_binding_upstream). Severidade: `high` (a verdade empirica canonizada e contrato; a spec deve carrega-la, nao ignora-la ate o review de codigo).

### `unowned_compliance_obligation` (v1.70.0+)
Com `core/compliance/` canonizado, uma obrigacao do `_obligation-register.md` que a spec liftou — ou que cobre o territorio da fatia — nao carrega **Dono downstream** nomeado. O campo e obrigatorio no registro justamente porque e o mecanismo estrutural anti-duplicacao e anti-esquecimento: cada dever aponta para quem ja o materializa (`security` dominio N, `devops`, `data-vision`, Lente N, familia F4 do `content-writing-protocol`, processo humano). **Obrigacao sem dono e lacuna, nao registro** — e sem dono a spec nao tem a quem liftar.

Duas rotas de deteccao:
- Item de `transversal_bindings.compliance.obligations_lifted[]` (ou obrigacao citada em `acceptance_criteria`/invariantes/DoD) cuja entrada no `_obligation-register.md` tem dono vazio, ausente ou placeholder ("a definir", "TBD", "time").
- Entrada do `_obligation-register.md` cujo dominio/superficie a fatia toca e que nao carrega dono nomeado, ainda que a spec nao a tenha liftado.

Severidade: `high`; **`critical`** quando a obrigacao e **P0** — sem dono, uma obrigacao P0 nao chega a nenhuma camada de materializacao. O dono da correcao e a fase de briefing (`/compliance` + `/canonize`), nunca a spec (P3/P8): `suggested_actions[].owner_phase: briefing`. O finding ja era emitido pelo guard de canonizacao do `/canonize` e declarado em `schemas/core/compliance-artifact-schema.md`; a partir de v1.70.0 o `spec-reviewer` (§5.12.1) tambem o emite, cumprindo o contrato de `skills/compliance-domains/SKILL.md` §9.3. Opt-in — nunca cobra `core/compliance/` nao-canonizado nem obrigacao cujo dominio a fatia nao toca. **NAO e aconselhamento juridico.**

### `content_profile_gap` (v1.54.0+)
A fatia materializa conteudo escrito — qualquer artefato cujo valor primario e o TEXTO, lido por um humano ou por um modelo — mas a spec nao declara `content_profile` (§14), deixando a decupagem para a deteccao ad-hoc do executor. Superficies que disparam (familias F1-F6 do `content-writing-protocol`):
- **F1 transacional/UX:** e-mails transacionais, push/notificacoes, texto de mensagens de erro/empty states, onboarding sem page doc.
- **F2 model-facing:** system prompt de agente-do-produto, tool descriptions, prompt de guardrail estocastico/classificador, rubrica de judge, itens de golden dataset, prompt de user simulator.
- **F3 schema-como-conteudo:** descricoes de campo de structured output/JSON Schema/OpenAPI, textos de codigo de erro de API.
- **F4 legal/institucional:** termos de uso, politica de privacidade, consent copy.
- **F5 suporte/ajuda:** macros de resposta, help center/FAQ, release notes.
- **F6 projeto-especifico:** conteudo escrito que o produto demanda e nao cabe nas familias anteriores.

Tambem dispara quando a Lente 29 da track declara `content_surface_inventory` **aprovado** (`approved_by_operator: true`) e o profile omite peca cuja superficie a fatia toca. Severidade `high`; **`critical`** quando ha peca `legal_institutional` sem item de DoD com human-gate + disclaimer de nao-aconselhamento juridico (P1 — texto legal nunca entra no produto sem aprovacao humana). O spec-reviewer resolve inventario e substancia via grafo, nunca varrendo `core/` a mao; **nunca cobra inventario nao-aprovado** nem superficie que a fatia nao toca (opt-in). Fronteira: a copy on-page (element keys "texto final") continua no `design_canonical_divergence` — este cobre o conteudo escrito que a cadeia de art-direction nao alcanca.

### `broken_anchors_detected_in_freshness_gate` (v1.1.1+)
Ao iniciar o review, `/brain-map check` reportou ancoras `broken` em `anchor_refs[]` da spec alvo. **Nao bloqueia** o review (em v1.1.0 bloqueava — fix M-2 da auditoria pos-1.1.0): cada ancora quebrada vira finding `critical` no relatorio. Estrutura do finding:
- `category: broken_anchors_detected_in_freshness_gate`
- `severity: critical` (sempre)
- `evidence.anchor_path: <path-ancora>`
- `evidence.anchor_ref_consumer: <campo da spec que cita>`
- `evidence.edge_type: <EdgeType derivado>`
- `evidence.last_verified_at: <timestamp do snapshot>`
- `recommendation: "Corrigir ancora (consertar path, recriar destino, ou remover referencia obsoleta) ou aceitar override com justificativa"`

Override segue fluxo padrao do reviewer: `OVERRIDE: <justificativa>`. Razao do redesign: review e o lugar canonico onde broken anchors sao descobertas; bloquear forcava usuario a consertar a mao ou rodar `/brain-map rebuild` que pode mascarar evidencia ao re-classificar status (chicken-and-egg em projetos com multiplas branches paralelas). Princípio P1: humano decide.

Severidade: `medium` por default; `high` se termo aparece em contrato externo (Lente 12).

### `partial_substrate_read` (v1.2.0+, P19)

Capacidade que produziu a spec leu fragmento de conjunto coeso (P19) sem ler o conjunto completo. Detectado comparando paths consumidos pela spec (via `consumer` edges) contra `index.yaml#cohesive_sets`: se um path consumido pertence a um conjunto coeso e os irmaos nao foram consumidos, leitura parcial.

- `severity: critical` (default), `blocking: true`.
- `evidence.fragment_read: <path-fragmento>`.
- `evidence.cohesive_set_id: <id>`.
- `evidence.parts_missing: [<paths>]`.
- `recommendation: "Reler o conjunto coeso completo via /brain-query cohesive {nome-base} e revalidar a decisao."`

Override possivel com justificativa explicita (ex.: leitura proposital de uma unica parte para auditoria pontual). Sem justificativa, bloqueia `/plan`, `/task`, `/implement`.

### `application_scope_drift` (v1.2.0+, P18, apenas se track e branch)

Spec da branch toca aplicacao **fora** das declaradas em `branch-manifest.md#intent.applications_in_scope`. Detectado comparando paths das modelagens ancoradas em `anchor_refs` (que carregam `discriminator` no frontmatter quando lentes de Grupo B/C) contra `applications_in_scope`.

- `severity: critical` (default), `blocking: true`.
- `evidence.application_touched: <discriminador>`.
- `evidence.applications_in_scope: [<lista>]`.
- `evidence.affected_anchors: [<paths>]`.
- `recommendation: "Remover ancoras fora do escopo OU expandir applications_in_scope no branch-manifest com justificativa explicita (efeito: re-revisao da branch)."`

Subtipo de `branch_intent_drift` mas categoria propria por especificidade — facilita filtragem em relatorios.

### `partition_violation` (v1.2.0+, P18)

Lente de Grupo B (per-aplicacao) ou Grupo C (per-aplicacao + per-cliente) tem mistura de eixos de fragmentacao no mesmo conjunto coeso (ex.: simultaneamente `applications/` e `clients/` no nivel raiz, sem fragmentacao recursiva), ou lente de Grupo A foi fragmentada por `applications/` (lentes cross-aplicacao nao devem particionar).

- `severity: critical` (default), `blocking: true`.
- `evidence.lens_id: <id>`.
- `evidence.partition_group: A | B | C`.
- `evidence.violation_kind: cross_axis_mixing | grupo_a_partitioned | wrong_axis_for_group`.
- `recommendation: "Reverter particao para o eixo correto da lente (Grupo A: arquivo unico; Grupo B: applications/; Grupo C: applications/{app}/clients/)."`

---

## Severidades

- `critical`: bloqueia avanco para `/plan`, `/task`, `/implement` da fatia. Ex: ancora quebrada, branch_intent_drift critico, canonical_divergence nao declarada.
- `high`: nao bloqueia automaticamente mas exige acao consciente.
- `medium`: deve ser endereçado antes de implementar.
- `low`: anotacao de qualidade, pode ser deferred.
- `info`: observacao sem acao requerida.

---

## Override de Bloqueio

Achados `critical` (com `blocking=true`) bloqueiam avanco. Usuario pode override caso a caso:
- O agente apresenta o bloqueio.
- Usuario justifica em texto livre.
- Reviewer registra `user_override.at`, `rationale`, `accepted_blocker=true`.
- Achado fica preservado no relatorio mas nao bloqueia `/plan`/`/task`/`/implement`.

Override e **registrado** no relatorio — nao apaga nem reescreve o achado.

### TTL de Override (v0.15.0+)

Toda entrada `user_override` recebe `expires_at = at + 14 dias` por default. Apos `expires_at`, o override e considerado **expirado**: o reviewer (ou skill `/sync` em modo `--all-tracks`) re-emite o finding com `status: re-emerged_post_override_expiry`. Severidade original preservada.

**Por que existe:** overrides eternos viram dividas tecnicas invisiveis — usuario aceita bloqueador hoje "vou resolver depois" e esquece. TTL de 14 dias forca revisita: ou o usuario resolve o gap, ou re-justifica por mais 14 dias com `extends_override`.

**Operacao:**
1. Override expirado nao bloqueia automaticamente — apenas re-aparece no proximo `/spec-review` ou `/sync` da mesma spec/track como finding ativo, e bloqueia `/plan`/`/task`/`/implement` daquela fatia novamente.
2. Renovar override: usuario pode declarar `extends_override: true` na nova justificativa — `expires_at` reseta para `<agora> + 14 dias`. Limite: maximo 3 renovacoes consecutivas para a mesma justificativa (depois disso, finding deve ser resolvido).
3. **Lista de overrides pendentes:** agregada em `metadata.yaml#pending_overrides[]` (compartilhada com wave-review). Cada entrada inclui `finding_id`, `review_path`, `category`, `severity`, `overridden_at`, `expires_at`, `renewals_count`, `rationale_summary`.
4. Skill `/status` ou `/sync` exibe contagem de overrides expirando em <3 dias para alertar antes da expiracao.

---

## Path de Gravacao

Reviewer grava o relatorio em path resolvido pela `active_track`:
- `type=trunk`: `{brain}/reviews/spec-review/{spec_id}.md`
- `type=branch`: `{brain}/reviews/branches/{slug}/spec-review/{spec_id}.md`

Quando ha re-revisoes, o arquivo recebe append-log com timestamp; nunca sobrescreve historico.

Quando track e branch, o relatorio e referenciado em `branch-manifest.md#branch_specs[].spec_review_ref`.

---

## Diferencas em relacao ao wave-reviewer

| Aspecto | wave-reviewer | spec-reviewer |
|---|---|---|
| Fase | Modeling (apos onda) | SDD (apos delivery-cut/slice-spec) |
| Unidade revisada | Onda inteira (multiplas lentes) | Spec individual (delivery-cut ou slice-spec) |
| Categorias proprias | dag_drift, dag_drift_from_canonical, canonical_adr_invalidation_check | modeling_drift, branch_intent_drift |
| Bloqueio | Bloqueia avanco da pipeline (proxima onda) | Bloqueia `/plan`/`/task`/`/implement` da fatia |
| Inputs principais | Briefing + ondas + DAG + gates + trunk canonico | Spec + modelagens referenciadas + branch-manifest (intent) + trunk canonico |
| Track-aware | Sim | Sim — mais sensivel a intent da branch |

---

## Diferencas em relacao ao gap-radar

| Aspecto | gap-radar | spec-reviewer |
|---|---|---|
| Natureza | Estrutural (completude de schema, ancoras presentes/ausentes) | Semantica (cobertura, coerencia, drift, intent) |
| Quando | A qualquer momento como sondagem | Apos spec gerada, antes de avancar para `/plan` |
| Output | Lacunas estruturais por artefato | Achados classificados por categoria semantica |
| Bloqueio | Nao bloqueia (info) | Bloqueia em `critical` com override registrado |
