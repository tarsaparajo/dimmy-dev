# Schema: Impl Review Report (Relatorio de Revisao de Implementacao)

**Tipo:** Schema de saida estruturada
**Consumidores:** skill `/review`, agente `impl-reviewer` (produtor), agente `impl-orchestrator` (le o veredito para o loop de correcao), skills `/readiness launch` (dimensao Reviews) e `/status` (ultimo veredito por delivery), `self-improve` (analise agregada de padroes de fidelity gap), `gap-radar` (v1.61.0+ — le `drift_detected[]` como fonte persistida de `brain_code_alignment`)
**Fase:** Implementing (post-executor, pre-QA)
**Catalogo canonico de EdgeType:** `schemas/_graph/edge-schema.md`

> **Convencao canonica de paths de branch (v1.7.0+):** todos os paths `branches/{slug}/`, `branches/{branch-slug}/` ou `branches/{branch_slug}/` referenciados neste schema devem ser interpretados como `branches/{NNN}-{slug}/` no filesystem real (NNN = indice cronologico zero-padded). O `branch_slug` canonico (sem prefixo) e a identidade. Path resolution via `metadata.yaml#tracks.branches[{slug}].index` ou glob `branches/*-{slug}/`. Ver `_core/BRANCH_FOLDER_NAMING.md`.

---

## Posicao no fluxo

O `impl-reviewer` (via `/review`) produz o relatorio no path resolvido pela track ativa:

- Trunk: `{brain}/reviews/impl/{task-id}.md`.
- Branch: `{brain}/reviews/branches/{slug}/impl/{task-id}.md`.

Um arquivo **por task**; **re-revisoes sao append-log** no mesmo arquivo (como o `spec-review`), preservando o historico do ciclo de correcao. O `impl-reviewer` e **read-only sobre codigo do app** — escreve apenas este relatorio e o `status`/pointer no task file, nunca codigo.

Ate v1.57.0 o veredito do impl-reviewer era **so conversacional** (o unico reviewer da pipeline sem artefato persistido, ao contrario de `spec-review`/`wave-review`/`qa-report`): ficava fora do `/readiness launch` e o veredito `requer_correcao` nao tinha loop com dono. Este schema fecha o gap.

Diferente do `qa-report` (nao-bloqueante por default), o veredito `requer_correcao`/`requer_atualizacao_spec` **devolve a task ao ciclo**: o `impl-orchestrator` re-despacha (correcao dentro do escopo da spec) ou aciona a Rota 4 (divergencia de spec).

Operadores consumidores:
- **impl-orchestrator:** le o ultimo veredito; `requer_correcao` → task volta a `in_progress` com os `correction_items[]` como checklist; `aprovado` → task vira `done`.
- **/readiness launch (dimensao Reviews):** agrega impl-reviews com `critical`/veredito `!= aprovado` aberto.
- **/status:** ultimo veredito por delivery.
- **Usuario humano / self-improve:** decisao de proximo passo / padroes recorrentes de fidelity gap.

---

## Estrutura (YAML + Markdown)

Cabecalho YAML obrigatorio:

```yaml
---
id: "impl-review-{task-id}"
type: impl-review-report
schema_version: derivado   # v1.105.0+ — era o LITERAL "1.0" com conteudo muito
                           #   posterior. Um numero de versao que nao acompanha
                           #   o conteudo e uma afirmacao ERRADA sobre o proprio
                           #   documento, e ela ja produziu um achado falso: um
                           #   agente leu "1.0", concluiu que o schema era
                           #   antigo, e reportou como ausente um campo
                           #   presente. Deriva da versao do plugin na escrita.
generated_at: "<iso-timestamp-utc>"
generated_by: "/review"

active_track:
  type: trunk | branch
  branch_slug: string | null

snapshot:
  run_id: "<id do _graph/index.yaml usado>"
  generated_against_stale_snapshot: false

task_ref: "task-{id}"                 # task revisada
spec_ref: "slice-spec-{delivery-id}"  # spec ancorada
delivery_ref: "delivery-{id}"

# Historico de revisoes (append-log — cada /review da task adiciona uma entrada)
reviews:
  - run: "<iso-timestamp-utc>-<short-sha>"
    verdict: aprovado | requer_correcao | requer_atualizacao_spec | premise_refuted
    findings:                         # fidelity gaps + checks (catalogo do impl-reviewer)
      - id: "finding-{seq}"
        category: string              # ex: art_direction_fidelity_gap, harness_fidelity_gap, system_planes_fidelity_gap,
                                      #     architecture_vision_fidelity_gap, devops_fidelity_gap, security_fidelity_gap,
                                      #     data_vision_fidelity_gap, frontend_nfr_fidelity_gap, contract_fidelity_gap,
                                      #     storybook_coverage_gap, storybook_catalog_bypass, responsive_fidelity_gap,
                                      #     content_fidelity_gap, i18n_externalization_gap, stack_fidelity_gap,
                                      #     validation_evidence_missing, blocked_without_reason, acceptance_criteria_unmapped,
                                      #     over_engineering, under_implementation, code_shape_fidelity_gap (v1.60.0),
                                      #     data_fidelity_gap (v1.60.0), architecture_gate_fidelity_gap (v1.61.0),
                                      #     deployment_gate_fidelity_gap (v1.59.0), compliance_fidelity_gap (v1.68.0),
                                      #     deferred_without_registration (v1.64.0),
                                      #     measured_claim_without_instrument (v1.75.0), skip_counted_as_pass (v1.75.0),
                                      #     dod_attestation_missing (v1.75.0), dod_item_unverifiable (v1.75.0),
                                      #     red_never_seen_failing (v1.75.0),
                                      #     --- v1.145.0 (canon: _core/INSTRUMENT_CONTRACT.md §6-bis) ---
                                      #     gate_needs_soft_job (critical) — um job com
                                      #       `continue-on-error: true` no `needs:` de um job de
                                      #       GATE (required context). Mais forte que o §6: ali
                                      #       "ninguem olhou nunca"; aqui ALGUEM olha, o relatorio
                                      #       e verde, e o verde autoriza o merge. No caso medido,
                                      #       o job soft testava um controle de seguranca P0.
                                      #     workflow_without_aggregator (medium) — workflow cujos
                                      #       jobs produzem evidencia e nao declara agregador nem
                                      #       se declara informativo. Sem agregador ele nao pode
                                      #       avermelhar nada: "informativo" e "quebrado" tem o
                                      #       mesmo relatorio.
                                      #     --- v1.145.0 (canon: _core/PRODUCER_BEFORE_CONSUMER_INVARIANT.md) ---
                                      #     adapter_not_composed (high) — o adapter existe e
                                      #       `runtime_reachability.injected_at` continua `null`: a
                                      #       cadeia para no PRIMEIRO elo.
                                      #     port_method_never_invoked (high) — composto, e
                                      #       `reachable_from[]` vazio SEM `not_reachable_reason`: a
                                      #       cadeia para no segundo. *Um port SEM adapter falha alto;
                                      #       um port COM adapter que ninguem injeta nao falha em
                                      #       lugar nenhum, e a suite fica verde porque exercita o
                                      #       adapter diretamente.*
                                      #     reachability_unmeasured (medium) — os campos existem e
                                      #       `reachability_command` nao. Uma lista de alcancabilidade
                                      #       sem o comando que a produziu e uma afirmacao sobre o
                                      #       mundo que ninguem pode re-executar.
                                      #     --- v1.111.0 (canon: _core/VERIFICATION_CONTRACT.md) ---
                                      #     gate_without_exit_contract (high) — portao sem `predicate`
                                      #       escrito, ou com `piped: true` sem `set -o pipefail`.
                                      #       O portao amarra o check pelo NOME e PRESUME o contrato.
                                      #       Cobre tambem o fallback proibido `<cmd> || echo '<literal>'`:
                                      #       nao existe caso legitimo em que o fallback de ERRO emita a
                                      #       palavra de APROVACAO.
                                      #     sweep_zero_without_crosscheck (high) — varredura que devolve
                                      #       0 (ou EXCEDE o esperado) sem `universe_source`/`universe_size`
                                      #       de fonte INDEPENDENTE. Contar os itens de um diretorio e
                                      #       declarar cobertura sobre eles e contar o proprio conjunto.
                                      #       Medido: 120 varreduras no plugin, ZERO com total declarado.
                                      #     --- v1.119.0 (territorio e reconciliacao) ---
                                      #     scope_violation_was_reconciliation (medium) — toque
                                      #       fora de `writes_to[]` que era RECONCILIACAO legitima.
                                      #       Medido: a ausencia do campo PAROU uma task, com commit
                                      #       de parada, sobre 66 testes em 8 arquivos.
                                      #     writes_to_unreachable (high) — path de `writes_to[]` que
                                      #       nenhum runner alcanca, ou cujo diretorio pai nao existe.
                                      #       3 das 7 falhas medidas eram mecanicamente detectaveis.
                                      #     exclusive_resource_unenforced (high) — recurso exclusivo
                                      #       declarado e nenhum mecanismo o impoe. A declaracao
                                      #       precedeu a imposicao por 3 fatias e cobrou 26 testes em
                                      #       3 pacotes, com o sintoma sempre longe da causa.
                                      #     slice_id_prefix_collision (high) — prefixo de fatia que
                                      #       colide com S/D/V/C (pre-gates de security/devops/
                                      #       data-vision/compliance). Medido: 24 identificadores com
                                      #       prefixo S atravessaram os TRES portoes — fecho 24/24,
                                      #       /spec-review approved, drift limpo — e foram apanhados
                                      #       por leitura humana.
                                      #     slice_id_convention_undeclared (medium)
                                      #     mutation_survivor_unexplained (medium) — sobrevivente de
                                      #       mutante sem `explanation`. Ver skills/mutation-harness/.
                                      #     --- v1.117.0 (a medicao no tempo) ---
                                      #     target_from_single_sample (high) — `target` sem
                                      #       `samples`/`measured_range`. Medido: alvo de 641 ns
                                      #       de AMOSTRA UNICA com cache quente; 6 amostras deram
                                      #       1.280-1.481 ns. `target` sozinho e indistinguivel de
                                      #       uma media, de um p99 e de um RECORDE — os tres viajam
                                      #       com a mesma autoridade e pedem decisoes opostas.
                                      #     threshold_without_derivation (high) — limiar sem
                                      #       `derivation`. Medido: 3 limiares, 0 com derivacao, e
                                      #       os 3 desfechos corretos DIFERENTES. Errar um alvo de
                                      #       desempenho produz um sistema mais lento; errar um
                                      #       limiar de recusa produz DADO DESCARTADO QUE NAO VOLTA.
                                      #     expected_drift_unjustified (medium) — `expected_drift:
                                      #       true` sem razao. A flag era um selo que desligava a
                                      #       investigacao sem lastro: custava um caractere e
                                      #       comprava silencio permanente.
                                      #     budget_without_bottleneck (medium) — `composed_budgets`
                                      #       sem `bottleneck`. Medido: a peca que PARECE complexa
                                      #       custa 2%; a que PARECE trivial custa 98%.
                                      #     measurement_scope_undeclared (medium) — numero sem
                                      #       `scope`. Medicao feita no CI lida como feita na arvore
                                      #       fez agir sobre o escopo errado.
                                      #     floor_compared_across_rederivation (medium) — piso
                                      #       comparado entre datas de derivacao diferentes. Medido:
                                      #       4 re-derivacoes numa fatia (62 -> 67 -> 84 -> 96) —
                                      #       quem compara conclui que o sistema piorou, quando o
                                      #       que mudou foi o denominador.
                                      #     --- v1.116.0 (a direcao lateral) ---
                                      #     frozen_contract_insufficient (critical) — a fatia
                                      #       precisa de um contrato ja CONGELADO numa irma, numa
                                      #       forma que nao comporta a demanda. Medido dois ciclos
                                      #       seguidos: specs integras em toda checagem e
                                      #       MATERIALMENTE IMPOSSIVEIS. A razao e geometrica, nao
                                      #       descuido — e a resposta negativa e informacao de
                                      #       planejamento, nao defeito.
                                      #     contract_produced_never_consumed (high) — 4 fatias
                                      #       produziram, 0 consumiram. Verificar o produtor nao
                                      #       verifica que alguem o usa.
                                      #     contract_not_on_hot_path (high) — o contrato existe e o
                                      #       caminho quente nao passa por ele. Medido: 5 mecanismos
                                      #       verdes com 2 de 3 instrumentos de tempo morrendo em
                                      #       memoria — perda IRREVERSIVEL. Estar implementado e
                                      #       estar no caminho sao fatos diferentes.
                                      #     junction_unverified (high) — entrega com mais de uma
                                      #       fatia sem `junction_verification[]`. A junta nao e a
                                      #       assinatura entre duas fatias: e o ARTEFATO que a
                                      #       travessia produz.
                                      #     destructive_op_unauthorized (critical) — operacao
                                      #       destrutiva sobre `external_resources[]` por quem nao
                                      #       esta em `destructive_ops_allowed_by[]`. Medido: dois
                                      #       adapters que nao se conhecem no mesmo schema, um com
                                      #       DROP SCHEMA CASCADE — nenhum errado sozinho.
                                      #     task_depends_on_refuted_decision (high) — task planejada
                                      #       sobre ADR que outra task ja refutou. A dependencia real
                                      #       nao e de sequencia nem de arquivo: e de PREMISSA.
                                      #     upstream_correction_pending (medium) — `canonical_tensions`
                                      #       resolvida na fatia com a fonte canonica ainda dizendo a
                                      #       coisa incompleta. Resolver so na fatia e pagar o mesmo
                                      #       custo em todas as seguintes, uma por uma.
                                      #     --- v1.114.0 (o terceiro estado) ---
                                      #     refusal_without_rationale (medium) — achado `aberto`
                                      #       ha mais de um ciclo sem `open_rationale`. Aberto por
                                      #       DECISAO e aberto por OMISSAO pedem acoes opostas e
                                      #       eram indistinguiveis no artefato.
                                      #     slos_deferred_with_destination (medium) — SLO com
                                      #       `deferred: true` sem `deferred_until` E `deferred_owner`.
                                      #       Um SLO adiado sem destino nao esta coberto nem
                                      #       descoberto: nenhuma varredura o acha de nenhum lado.
                                      #     launch_deferred_dod_open (high) — item de `deferred_dod`
                                      #       ainda `open` no lancamento. Emitido pelo /readiness launch.
                                      #     measured_on_double_without_declaration (high) — numero
                                      #       medido sobre dublê sem `substrate` declarado. E o mais
                                      #       perigoso dos tres substratos porque e ESTAVEL: repete-se
                                      #       identico, o que se parece com confiabilidade.
                                      #     --- v1.113.0 (o verde sem vermelho possivel) ---
                                      #     criterion_born_green (high) — o teste mapeado ao criterio
                                      #       JA PASSAVA no momento do mapeamento, e nada declara
                                      #       `red_required_before`. Medido: 3 criterios assim, com o
                                      #       RED existindo (reprovou 3x em 3 expansoes) e nao guardado.
                                      #     criterion_without_falsifier (high) — criterio sem resposta a
                                      #       "existe um estado defeituoso em que ele ainda passa?".
                                      #       Medido: 1 criterio com 2 assercoes verdes durante 4 fatias
                                      #       gravando o byte errado — as duas verificavam que a escrita
                                      #       ACONTECEU, nenhuma verificava O QUE foi escrito.
                                      #     failure_shape_diverged (medium) — `expected_failure_shape` e
                                      #       `failure_output` discordam. Um verde inesperado deixa de ser
                                      #       indistinguivel de um verde merecido.
                                      #     shuffle_failure_unclassified (medium) — falha sob embaralhamento
                                      #       sem `classified_as`. Medido: 3 causas possiveis, 2 NAO sao
                                      #       dependencia de ordem, as 3 no mesmo ciclo; o diagnostico
                                      #       errado custou 1 hora.
                                      #     --- v1.112.0 (a maquina, nao o codigo) ---
                                      #     capability_absent_silently (critical) — item dado como
                                      #       coberto por instrumento que NAO estava disponivel.
                                      #       Medido: 1 fatia inteira (43 testes, 7 portoes, 1 QA,
                                      #       1 revisao) entregue com o detector de corrida desligado
                                      #       por falta de compilador C; ligado na fatia seguinte, a
                                      #       PRIMEIRA coisa achada foi uma corrida real no nucleo.
                                      #       Um detector que nao roda nao reprova, e a ausencia nao
                                      #       deixa rastro.
                                      #     environment_drift (high) — duas execucoes do MESMO item com
                                      #       `environment_fingerprint` diferentes. Nao e instabilidade:
                                      #       sao dois experimentos distintos, e compara-los e erro de
                                      #       leitura. Medido: exit 1 + SIGSEGV + censo 138/136 virou
                                      #       exit 0 + 217/215 no mesmo disco, por variavel de caminho
                                      #       herdada do shell.
                                      #     verification_roster_unreconciled (high) — pacote com teste
                                      #       proprio no disco FORA do roteiro de verificacao. O sintoma
                                      #       e a AUSENCIA de uma linha, e por isso nenhuma leitura o
                                      #       encontra: a arvore ja tinha a disciplina certa noutro
                                      #       lugar e ninguem a aplicou ao script.
                                      #     test_depends_on_foreign_state (high) — teste que le estado
                                      #       que outro pacote popula, sem `state_preparation`. Passa na
                                      #       suite, falha isolado, e a diferenca nao esta no codigo que
                                      #       ele cobre.
                                      #     gate_hostile_to_addition (medium) — portao que aprova por
                                      #       arvore limpa sem declarar `expected_new_paths`: reprova
                                      #       toda fatia que acrescenta arquivo, que e a operacao que a
                                      #       maioria das fatias existe para fazer.
                                      #     test_mapping_dangling (medium) — nas DUAS direcoes: teste
                                      #       declarado que nao existe, E teste que cobre criterio sem
                                      #       estar declarado (cobertura invisivel: existe, protege, e
                                      #       some de todo inventario).
                                      #     wireframe_fidelity_gap (v1.70.0+), brand_token_fidelity_gap (v1.70.0+),
                                      #     application_scope_drift, branch_application_scope_drift (v1.65.1 — code toca aplicacao fora de applications_in_scope / branch-manifest.intent)
                                      #     --- v1.92.0 ---
                                      #     harness_collateral_gap — a mudanca desta task deixou VERMELHO
                                      #       um teste de fatia ANTERIOR. Cada regressao e classificada:
                                      #       `bug` (a task quebrou), `precondition_now_valid` (a fatia
                                      #       nova tornou verdadeira uma pre-condicao que o teste antigo
                                      #       assumia falsa) ou `obsolete_test`. Sem a classe, as tres
                                      #       viram "conserta o teste", e a segunda e a terceira apagam
                                      #       informacao de modelagem em vez de registra-la.
                                      #     superseded_without_pointer — `status: superseded` sem
                                      #       `superseded_by`: a task some da contagem levando junto a
                                      #       razao de ter existido.
                                      #     unblocked_without_evidence — transicao para fora de `blocked`
                                      #       sem `unblocked_by[]`. Retomar e o ato que mais precisa de
                                      #       justificativa.
                                      #     injection_never_landed — injecao medida sem prova de que
                                      #       ATERRISSOU. "0 failed" de patch nao aplicado e
                                      #       indistinguivel de suite que detecta.
                                      #     environment_undeclared — verificacao que exige ambiente nao
                                      #       declarado em `environment_required[]` nem coberto por skip
                                      #       versionado com razao.
                                      #     verification_environment_unproven — `both` declarado com
                                      #       evidencia de um lado so.
                                      #     verification_command_unrun — comando de verificacao declarado
                                      #       pela spec/task e NAO executado pelo revisor (ver regra 8).
                                      #     verification_result_mismatch — o revisor EXECUTOU e o
                                      #       resultado diverge do declarado.
                                      #     content_fidelity_gap subtipo `monolingual_guard_in_multilocale_scope`
                                      #       (v1.93.0) — guarda que ITERA sobre todos os locales e
                                      #       aplica dentro do laco um criterio de UMA lingua. O laco
                                      #       aparenta cobertura total; o criterio cobre um. Medido:
                                      #       laco sobre 13 locales com regex numa lingua = 12
                                      #       desguardados VESTIDOS DE COBERTOS — e a contagem de
                                      #       verificacoes executadas esta CERTA, o que impede que
                                      #       qualquer numero revele o problema.
                                      #     locale_parity_gap (v1.93.0) — chave presente no `primary` e
                                      #       ausente num `supported[]`: nao e traducao pendente, e
                                      #       string ausente em runtime para aquele usuario.
                                      #     --- v1.93.0 ---
                                      #     test_fidelity_gap — o teste passa e NAO verifica a
                                      #       proposicao do proprio titulo. Tres heuristicas:
                                      #       (1) asserção mais ESTREITA que o titulo;
                                      #       (2) a variavel sob teste != o objeto da proposicao;
                                      #       (3) asserção sobre valor que o PROPRIO teste construiu.
                                      #       E a categoria que protege as outras vinte: todas elas
                                      #       assumem que "o teste esta verde" significa alguma coisa.
                                      #     unfalsifiable_assertion — asserção que NAO PODE falhar
                                      #       (`expect(true)`, `typeof x === 'string'` sobre literal,
                                      #       `toBeDefined()` sobre valor recem-construido). Agravante:
                                      #       costuma vir sob comentario que AFIRMA ser a guarda.
                                      #     attestation_obligation_unowned — `human_ack` que SELA
                                      #       obrigacao (`seals_obligation: true`) sem `obligation.owner`.
                                      #     local_adr_unverified — ADR local com `verification_command`
                                      #       cujo `verification_last_run` esta vazio ou obsoleto.
        severity: critical | high | medium | low | info
        blocking: boolean             # default true se severity=critical
        summary: string
        detail: string
        affected: string              # arquivo/componente/anchor tocado
        remediation: string           # acao sugerida (ou "devolver ao gate" para stack_fidelity_gap decidido)
    acceptance_criteria_coverage:
      total: integer
      mapped: integer                 # criterios com test_mapping declarado
      verified: integer               # mapeamento existe e passa (teste verde / eval acima do limiar)
      manual_verified: integer        # automatable:false verificados a mao com evidencia anotada
      unmapped: string[]              # criterion ids sem mapeamento ou vermelhos
    validation_evidence_read:         # o que o reviewer LEU como prova de "passa" (nao roda — le; sem Bash)
      tdd: passed | failed | absent   # de task#validation_evidence.result (task-schema regra 18)
      edd: passed | failed | absent | not_applicable  # de reviews/evals/{run}.md (eval-report)
    correction_items:                 # preenchido quando verdict=requer_correcao — vira checklist no re-despacho
      - item: string
        anchor: string                # spec/task/ADR de referencia
    override_log:                     # v1.4.2+ contrato de TTL — igual spec-review/qa
      - at: "<iso-timestamp>"
        rationale: string
        finding_ref: "finding-{seq}"
        expires_at: "<iso-timestamp>" # at + 14 dias
        status: active | expired
    drift_detected:                   # v1.61.0+ — home persistido do drift codigo<->Brain (Rota 4); antes so vivia no turno da revisao
      - brain_artifact: string        # anchor da lente/spec/ADR que divergiu (relativo ao Brain root)
        code_ref: string              # arquivo/simbolo do app que divergiu
        drift_kind: code_ahead_of_spec | spec_ahead_of_code | lens_level_divergence
        proposed_route: route_4 | evolving_router   # route_4 = atualizar spec dentro da lente; evolving_router = divergencia a nivel de lente (P3)
        rota4_proposal_ref: string | null           # link a proposta de atualizacao quando levantada

# v1.118.0+ — `verdict` DECLARADO no schema, com o enum na raiz.
#
# A trava anti-auto-aprovacao da v1.76.0 foi ancorada neste campo — e **o
# schema nunca o declarou na raiz**: ele so aparecia dentro de `reviews[]`.
# A trava mais importante do revisor dependia de um campo que, formalmente,
# nao existia no documento onde ela e verificada. Um leitor estrito que
# validasse o artefato contra o schema **removeria a trava sem saber**.
verdict: aprovado | requer_correcao | requer_atualizacao_spec | premise_refuted   # espelho do veredito da ULTIMA entrada de reviews[]

consumers: []                         # back-filled pelo /brain-map
sources:                              # forward — task + spec revisadas
  - kind: task | slice_spec
    path: "<path-ancora>"
---
```

## Corpo Markdown

Apos o YAML, corpo livre com:

1. **Veredito** — uma frase + racional (o que aprovou / o que devolve a task).
2. **Findings por categoria** — uma subsecao por finding com evidencia e remediacao.
3. **Cobertura de criterios de aceite** — mapeados / verificados / pendentes.
4. **Itens de correcao** (quando `requer_correcao`) — checklist acionavel para o re-despacho.
5. **Override (se aplicavel)** — justificativa explicita.
6. **Proximo passo** — `aprovado` → `/qa` + `/commit`; `requer_correcao` → re-`/implement`; `requer_atualizacao_spec` → Rota 4.

---

## Regras

1. **Path resolution:** sempre via `active_track`. Trunk usa `reviews/impl/`; branch usa `reviews/branches/{slug}/impl/`. Um arquivo por task; re-revisoes append no mesmo arquivo (nova entrada em `reviews[]`).
2. **Anchor canonico:** todos os paths em `sources[].path` e `correction_items[].anchor` sao **relativos ao Brain root** (sem prefixo `{slug}-brain/`).
3. **Snapshot freshness:** `snapshot.run_id` obrigatorio; `generated_against_stale_snapshot=true` exige cautela (warning visivel em quem cita este run).
4. **Read-only sobre codigo (P2/P3):** o relatorio nunca altera codigo do app nem spec — divergencia de spec segue a Rota 4 (`requer_atualizacao_spec`); divergencia em nivel de LENTE escala ao `evolving-router` (nunca preenche lacuna de modelagem na revisao); correcao dentro do escopo da spec devolve a task ao `impl-orchestrator` (`requer_correcao`).
5. **Veredito → ciclo:** `requer_correcao` exige `correction_items[]` nao-vazio; `aprovado` exige `acceptance_criteria_coverage.unmapped` vazio **E** `validation_evidence_read.tdd != failed` (quando a task tem `tests_required`).
6. **Reverse link:** apos gravar, `/review` invoca `/brain-map reverse-link-only --target reviews/impl/{task-id}.md` (e `--target reviews/branches/{slug}/impl/{task-id}.md` em branch).
7. **Consumo no go-live:** `/readiness launch` (dimensao Reviews) agrega este relatorio quando o ultimo `verdict != aprovado` OU ha finding `critical` sem override ativo dentro do TTL.
8. **`drift_detected[]` (v1.61.0+):** quando o reviewer detecta divergencia codigo<->Brain (Rota 4), registra em `drift_detected[]` da entrada de review — `route_4` (correcao dentro da lente ja modelada) ou `evolving_router` (divergencia a nivel de lente, P3, nunca preenchida no review). E o **home persistido** do drift que antes so vivia no turno; o `gap-radar` (`brain_code_alignment`) le esta lista em vez de re-derivar por Glob a cada scan.
10. **Familia de PROVA (v1.75.0+)** — cinco findings que cobrem a classe "verificacao que reporta verde sem medir a condicao que diz medir". Contrato dos campos em `schemas/sdd/task-schema.md` regras 21-23.
    - **`measured_claim_without_instrument`** (severidade `high`): a task afirma um numero sem `measured_claims[]` correspondente, ou com `measured_at` anterior ao run corrente (numero copiado de run anterior/artefato irmao). Um numero sem o comando que o produziu viaja com autoridade de fato canonico enquanto o instrumento fica para tras — e numeros envelhecem **dentro do proprio ciclo**. Sub-caso: numero sem `unit` declarada, quando a task compara ou soma grandezas (colunas de unidades diferentes na mesma tabela sao o achado, nao um detalhe).
    - **`skip_counted_as_pass`** (severidade `high`): `validation_evidence` sem as tres colunas, ou com tier declarado obrigatorio em 100% `skipped` e a task ainda assim fechada. Um teste que nao rodou nao e um teste que passou; na maioria dos runners skip e pass compartilham exit code, o que permite a um tier inteiro nunca executar enquanto o agregado soma verde.
    - **`dod_attestation_missing`** (severidade `high`): item de DoD sem entrada correspondente em `dod_evidence[]`, ou artefato que a task **declara entregar** sem atestacao `mechanical_existence`. Fechar por julgamento omite a medicao que teria encontrado a omissao.
    - **`dod_item_unverifiable`** (severidade `medium`): item de DoD cujo comando nao admite `predicate` decidivel. Nao e defeito de execucao — e sinal de que o item foi escrito de forma nao verificavel e precisa ser decomposto ou reescrito. Escrever o predicate e o teste que revela isso.
    - **`red_never_seen_failing`** (severidade `high`, quando `tests_required`): `red_proven.failure_output` ausente. Exigir que o RED **exista** e diferente de exigir que ele **prove**: um teste nunca visto falhar e indistinguivel de um que **nao pode** falhar. Quando o produto da fatia **e** a verificacao, a modalidade correta e `pipeline_rejection` — e vale a regra: nenhum criterio e satisfeito pelo mecanismo que a propria fatia constroi.

9. **`deferred_without_registration` (v1.64.0+):** finding que fecha o gap do DEFER silencioso. Uma implementacao **incompleta vs a slice** — um hook-up, edge-case ou integracao que a task deixou de fora — que **NAO** esta coberta por nenhum `*_fidelity_gap` (nao era `contract_pinned`) **NEM** declarada em `task.implementation_record.deferred_work[]` = um adiamento que passou batido. Severidade `high` (**requer ack**): o desfecho legitimo e ou (a) o item virar `deferred_work[]` explicito — o `impl-orchestrator` o propaga ao roadmap (Decisoes Pendentes / Horizonte Curto) no fecho da task —, ou (b) se algum contrato modelado (slice-spec/ADR/lente) o exigia, virar o `*_fidelity_gap` correspondente. Distingue-se de `under_implementation` (que julga a completude bruta vs a spec) por cobrar o **registro do adiamento**: o gap nao e "faltou fazer", e "adiou sem registrar" (nem como `deferred_work[]`, nem como fidelity gap). Contrato do campo `deferred_work[]` em `schemas/sdd/task-schema.md` regra 20. O texto do agente `impl-reviewer` que enumera este finding e mantido separadamente pelo dono do agente.
10. **Categorias emitidas pelos agentes e agora DEFINIDAS aqui (v1.70.0+).** Ate v1.69.0 quatro categorias eram emitidas na implementacao sem constar do enum acima — emitido-mas-nao-definido. Definidas:
    - **`compliance_fidelity_gap` (v1.68.0):** cumprimento da **obrigacao** regulatoria declarada em `core/compliance/{domain}.md` + `_obligation-register.md` (`impl-reviewer` §3.8.1). Severidade `high` (exige ack). **Hard-block:** processamento de dado pessoal **sem base legal** onde a obrigacao **P0** exige consentimento e **bloqueio, nunca ack-avel** — mesma classe do segredo literal em superficie sensivel. Fronteira sem duplicacao: a **mecanica de protecao** e `security_fidelity_gap`; a **mecanica operacional** (regiao, backup/restore, job agendado de retencao, zero ClickOps) e `devops_fidelity_gap`; a **autoria do texto legal** e `content_fidelity_gap / legal_gate_missing` (familia F4, human-gate obrigatorio); a **modelagem** permanece na Lente 20.
    - **`deployment_gate_fidelity_gap` (v1.59.0):** gate de promocao modelado pela Lente 25 (`deployment_gate_policy`) com `blocking: hard` + `applicable: true` sem `check_binding` wired no CD / sem `materialization.materialized: true`, ou dimensao aplicavel do projeto sem gate correspondente no policy (`impl-reviewer` §3.6). Severidade e contrato do gate permanecem governados pelo **proprio `schemas/modeling/deployment-gate-policy-schema.md`** (regras 4 e 6) — este schema apenas registra a categoria; hoje o `impl-reviewer` §3.6 a emite como `high` (nao bloqueia DoD por si so, exige ack do operador: a porta de producao ficaria sem o gate que a modelagem desenhou). O `apply`/deploy real permanece human-gated — o gate cobre a **promocao**, nao o deploy.
    - **`wireframe_fidelity_gap` (v1.70.0+):** secao declarada em `frontend_profile.structural_skeleton.sections[]` (slice-spec §12) que **nao materializa** na pagina implementada **nem** esta declarada em `non_goals` da task (`impl-reviewer` §3.1). Severidade `high` (exige ack). Simetria canonica: a cobertura em **tempo de spec** e do `spec-reviewer` §5.11 (diff mecanico de secoes); este fecha o **tempo de implementacao** — perda silenciosa de secao entre a spec e a pagina.
    - **`brand_token_fidelity_gap` (v1.70.0+):** cor/tipografia **hardcoded** divergindo de `core/brand/03-brand-decisions.md` sem ADR local, no estado em que `core/brand/` esta canonizado e `core/art-direction/` **NAO** (`impl-reviewer` §3.2). Severidade `medium`. Razao: a aderencia a token so era verificada dentro do `art_direction_fidelity_gap` — sem art-direction canonizada a marca ficava inverificavel. Com art-direction presente, o finding canonico volta a ser `art_direction_fidelity_gap` (nao duplicar).

11. **`premise_refuted` — o quarto veredito (v1.92.0+).** Os tres vereditos existentes cobrem *"esta certo"*, *"o codigo esta errado"* e *"a spec esta desatualizada"*. Falta o caso em que **a premissa do DoD e falsa** — o item de DoD pede algo que nao pode ser satisfeito porque o mundo que ele pressupoe nao existe (o servico nao expoe o campo, o formato nao suporta a operacao, o dado nao chega naquele ponto). Isso **nao** e spec desatualizada (a spec descreve corretamente uma intencao que se revelou impossivel) nem codigo errado. Sem o veredito, **a saida facil e o verde vazio**: marca-se o item como atendido de um jeito que tecnicamente passa e nao significa nada — e essa e a saida que o incentivo empurra, porque as outras tres exigem admitir erro de alguem. `premise_refuted` exige **a medicao que refuta**: qual comando, qual saida, qual afirmacao do DoD ela contradiz. Devolve a fatia a fase competente (P3 — lacuna nao se preenche na execucao) em vez de fabricar conformidade.

12. **`harness_collateral_gap` — a regressao que a task nao causou, mas revelou (v1.92.0+).** Uma mudanca pode deixar **vermelho um teste de fatia anterior**, e o reflexo e "conserta o teste". As tres causas possiveis pedem acoes **opostas**, e apaga-las numa so destroi informacao de modelagem:
    - **`bug`** — a task quebrou algo que funcionava. A acao e no codigo desta task.
    - **`precondition_now_valid`** — o teste antigo assumia falsa uma pre-condicao que a fatia nova **tornou verdadeira**. O teste esta obsoleto **porque o produto evoluiu**, e isso e um fato de modelagem que precisa subir, nao um teste chato para calar.
    - **`obsolete_test`** — o teste verificava algo que deixou de existir.
    Cada regressao entra **classificada**; regressao registrada sem classe e o mesmo que nao registrar.

13. **Re-execucao dos comandos de verificacao — e QUEM a executa (v1.92.0+).** Ate aqui a revisao **lia** `validation_evidence` e os comandos declarados e comparava **documento com documento**. Um comando declarado com resultado esperado `# ZERO` que na execucao devolve `3` atravessava a revisao inteira sem nada toca-lo — e este e **o item de melhor relacao custo/beneficio do catalogo**, porque o comando ja esta escrito, o resultado declarado ja esta escrito, e rodar custa segundos.

    **Quem roda NAO e o `impl-reviewer`.** Ele e read-only por desenho (sem `Bash`), e instruir um agente a fazer o que ele nao pode fazer e a classe de defeito que a v1.88.0 fechou: a instrucao **falha em silencio** e o passo simplesmente nao acontece. A divisao correta e a mesma do contrato de duas invocacoes (`_core/AGENT_INVOCATION_BOUNDARY.md`):

    - **o ORQUESTRADOR (`/review`, passo proprio)** executa os comandos declarados pela task/spec e pelos ADRs locais em escopo, e entrega os resultados **medidos** como entrada da revisao;
    - **o `impl-reviewer`** compara declarado vs medido e emite o finding.

    Findings:
    - o orquestrador **nao rodou** um comando declarado: `verification_command_unrun` — o finding acusa a **lacuna de medicao**, nao o codigo;
    - rodou e o resultado **diverge** do declarado: `verification_result_mismatch` (severidade `high`), com **o numero medido dentro do finding**, nunca a adjetivacao dele;
    - **nao executavel** no ambiente: sai da lista **com causa declarada**, exatamente como o `capability_probe` (v1.83.0) trata indisponibilidade — indisponibilidade nunca entra como verde.

14. **ADR local que se auto-falsifica (v1.92.0+).** `local-adr` ganha `verification_command` + `verification_last_run`. Uma decisao local afirma algo sobre o sistema (*"o servico X nao suporta Y"*, *"o limite e N"*), e essas afirmacoes **apodrecem** — a de maior consequencia observada apodreceu em **oito horas**. O **orquestrador** roda o comando (mesma divisao da regra 13) e o revisor emite `local_adr_unverified` quando o carimbo esta vazio ou mais velho que a mudanca que o ADR governa. Um ADR que carrega o proprio falsificador e a diferenca entre uma decisao registrada e uma decisao **viva**.

15. **Alcancabilidade do adapter (v1.145.0+).** Quando a task declara `dod.conditional.port_adapter_materialized: true`, o `impl-reviewer` §3.25 confronta o bloco `runtime_reachability` (task-schema regra 35) **contra o codigo**, nao contra a propria declaracao: `injected_at` apontando um modulo que nao referencia o adapter e `adapter_not_composed` mesmo com o campo preenchido — *a declaracao e a hipotese, o codigo e a prova*. Tres findings: `adapter_not_composed` (`high`), `port_method_never_invoked` (`high`) e `reachability_unmeasured` (`medium`). **Por que este scan e diferente dos outros:** os demais procuram algo errado no codigo; este procura algo que **nao esta em lugar nenhum**. Um port sem adapter falha alto; um port com adapter que ninguem injeta **nao falha em lugar nenhum**, e a suite fica verde porque exercita o adapter diretamente. Nos tres casos medidos, o codigo declarava a lacuna num comentario honesto e o comentario nunca virou sinal. **Contraprova:** adapter composto e alcancavel de ao menos um entrypoint sai calado; `reachable_from: []` **com** `not_reachable_reason` escrita tambem sai calado; e task com o flag `false` nao e varrida. Canon: `_core/PRODUCER_BEFORE_CONSUMER_INVARIANT.md`.

16. **O gate obrigatorio nao afirma mais do que mediu (v1.145.0+).** Quando a task materializou `ci_workflow` ou o deployment-gate do `impl-devops` §7.5, o `impl-reviewer` §3.26 le o YAML e aplica as duas asserções do `_core/INSTRUMENT_CONTRACT.md` §6-bis: `gate_needs_soft_job` (`critical` — job `continue-on-error: true` dentro do `needs:` de um gate) e `workflow_without_aggregator` (`medium` — workflow que produz evidencia sem agregador nem declaracao de informativo). **`critical` porque e mais forte que o §6:** ali o job soft isolado colapsa "aceitamos a falha" e "ninguem olhou nunca" num relatorio verde; aqui **alguem olha, o relatorio e verde, e o verde e um required context que autoriza o merge** — no caso medido, o job soft executava o teste de um controle de seguranca P0, e o proprio workflow advertia sobre isso **num comentario**, que nao e controle. **Contraprova:** agregador com `needs` todos duros sai calado; workflow declarado informativo sai calado; job soft FORA do `needs:` do agregador, com `last_known_result` + data (§6), sai calado — *o job soft e legitimo; o que ele nao pode e ser insumo de gate*.


---

## `dod_item_status: unsatisfiable_as_written` (v1.104.0+)

Falta um valor no nivel do **ITEM**: *"este item do DoD estava errado quando foi escrito"*.

`premise_refuted` (v1.92.0) existe como **veredito de relatorio** — e o revisor que o emitiria **nunca rodava** (regra 17; corrigido nesta mesma versao). No nivel do item, as alternativas eram todas falsas: marcar `nao atendido` culpa a implementacao por nao satisfazer algo insatisfazivel; marcar `atendido` mente; omitir tira o item do inventario.

```yaml
dod_item_status: satisfied | unsatisfied | unsatisfiable_as_written
               | satisfied_with_refuting_result
unsatisfiable_evidence: string   # obrigatorio no terceiro valor
```

**A evidencia e obrigatoria pela mesma razao de sempre:** sem ela, o terceiro valor vira o escape de quem nao quer fechar o item — e um escape sem lastro e pior que a ausencia do valor, porque parece rigor.

## `verification_command` obrigatorio sob literal numerico (v1.104.0+)

**Medido: quatro casos de literal numerico errado em ADR.** Um declarava uma banda de **28-40** onde a fixture media **17**; outro fixava um piso de **4** que **contradizia a prosa do proprio ADR**, duas linhas acima.

A v1.92.0 deu `verification_command` ao ADR local — e ele ficou **`null` em todos**. Um campo opcional que sustenta a unica propriedade auto-falsificavel do artefato e, na pratica, um campo que nao existe.

**A regra:** um ADR que carrega **literal numerico** (limiar, banda, piso, teto, contagem) **exige** `verification_command`, e o comando **deriva o numero do disco** em vez de reafirma-lo. A distincao e a coisa toda: um comando que confere `28 == 28` contra o proprio texto passa sempre; um que **conta** e compara e o que pega o erro.

Finding: `adr_numeric_literal_unverified` (`medium`).

## Ancora UNICA em ledger, e aritmetica verificavel (v1.104.0+)

**Medido:** uma edicao de *"primeira ocorrencia de X"* num ledger append-only substituiu uma entrada de **oito fatias atras**. O resultado nao acusa: o numero final e **plausivel**, o arquivo continua bem formado, e nada no fluxo compara o antes com o depois.

Duas exigencias, e as duas sao baratas:

1. **Ancora unica obrigatoria por entrada** (id explicito, nunca "a primeira ocorrencia de"). Localizar por conteudo num arquivo append-only e localizar por algo que **se repete por construcao**.
2. **Aritmetica verificavel no proprio ledger** — o total declarado, conferido contra a soma das entradas. Sem ela, uma substituicao cega e indetectavel; com ela, ela e **uma subtracao**.

> A forma e a mesma da regra 16 do DAG e do invariante de extracao vazia: **um agregado que ninguem confronta com as parcelas e uma afirmacao, nao uma medida.**

## Exemplo minimo

```yaml
---
id: "impl-review-task-042"
type: impl-review-report
schema_version: derivado
generated_at: "2026-07-18T10:14:00Z"
generated_by: "/review"
active_track: { type: trunk, branch_slug: null }
snapshot: { run_id: "snap-2026-07-18T10-10-00Z-c4a1", generated_against_stale_snapshot: false }
task_ref: "task-042"
spec_ref: "slice-spec-checkout-v2"
delivery_ref: "delivery-checkout-v2"
reviews:
  - run: "2026-07-18T10-14-00Z-c4a1b90"
    verdict: requer_correcao
    findings:
      - id: "finding-01"
        category: security_fidelity_gap
        severity: high
        blocking: false
        summary: "Rate-limit ausente no endpoint de cupom (medida P1 de core/security/abuse-rate-limit)."
        detail: "core/security/ canonizado exige rate-limit por IP+conta; o handler nao aplica."
        affected: "backend/checkout-api/coupon_handler.ts"
        remediation: "Aplicar o rate-limit declarado no dominio abuse-rate-limit-fraud-dos."
    acceptance_criteria_coverage: { total: 5, mapped: 5, verified: 4, manual_verified: 0, unmapped: ["ac-03"] }
    validation_evidence_read: { tdd: passed, edd: not_applicable }
    correction_items:
      - item: "Aplicar rate-limit no coupon_handler e cobrir com teste."
        anchor: "core/security/abuse-rate-limit-fraud-dos.md"
      - item: "Mapear e verificar ac-03 (total com cupom + frete gratis)."
        anchor: "slice-spec-checkout-v2#ac-03"
    override_log: []
verdict: requer_correcao
consumers: []
sources:
  - kind: task
    path: "sdd/deliveries/checkout-v2/tasks/task-042.md"
  - kind: slice_spec
    path: "sdd/deliveries/checkout-v2/slice-spec.md"
---
```
