# Schema: Task de Implementacao

**Tipo:** Schema de saida estruturada
**Consumidores:** sdd-planner agent, impl-executor, impl-reviewer, skills /task, /implement, /review
**Fase:** SDD (secao 8 do Pipeline SDD)
**Referencia canonica:** _core/SDD_PIPELINE.md
**Catalogo canonico de EdgeType:** `schemas/_graph/edge-schema.md` (Secao "Catalogo de Tipos") — fonte unica para todos os valores aceitos em `manual_edges[].type`.

---

## Estrutura

```yaml
---
id: "task-{sequential-id}"
schema_version: "1.0"
project_slug: "{project-slug}"
delivery_ref: "delivery-{id}"
slice_ref: "slice-{id}"           # fatia interna do plano
spec_ref: "slice-spec-{delivery-id}"  # referencia a spec de comportamento
                                  # v1.126.0+ — ACEITA O NODE-ID NU. O resolvedor aplica o
                                  # sufixo `@{branch_slug}` pela track DERIVADA DO CAMINHO,
                                  # que e a informacao que ele ja tem.
                                  #
                                  # A v1.71.0 passou a derivar a track do caminho e a sufixar
                                  # o `node_id` de artefato de branch; o `spec_ref` continuou
                                  # sendo escrito **a mao, por node_id nu**. Efeito medido: as
                                  # referencias nasceram `artifact_not_found` ao cortar a fatia
                                  # dentro da branch (corrigidas acrescentando o sufixo) e
                                  # voltariam a quebrar ao promover — **460 ocorrencias do
                                  # sufixo tiveram de ser removidas no merge**.
                                  #
                                  # *Enquanto o autor tiver de escrever a mao um identificador
                                  # DERIVADO, toda branch paga este pedagio duas vezes — uma ao
                                  # cortar, outra ao promover.*
impl_plan_ref: "impl-plan-{delivery-id}"  # referencia ao plano de implementacao
# v1.121.0+ — o PONTEIRO para o veredito que fechou esta task.
#
# A regra 17 condiciona `done` ao veredito `aprovado` do impl-reviewer, e o
# `/review` (passo 8, v1.58.0+) persiste o relatorio. **Faltava o ponteiro** — e
# a assimetria era com o proprio irmao: `spec_review_ref` existe no
# `branch-manifest` e o gate de `/plan`/`/task` o consome; a spec-review E
# rastreada, a impl-review nao era. Nao havia decisao declarada em lugar
# nenhum — era assimetria.
#
# Sem o ponteiro, um projeto que rodou o review 255 vezes e um que nunca o
# rodou sao **indistinguiveis no disco**, e a dimensao 7 do `/readiness launch`
# nasceu lendo um artefato que nada obrigava a existir.
impl_review_ref: string | null    # path-ancora do relatorio (`reviews/impl/{task-id}.md`
                                  #   no trunk; `reviews/branches/{NNN}-{slug}/impl/...`
                                  #   em branch). Escrito pelo impl-orchestrator no MESMO
                                  #   ato em que grava `status: done` — um ato, dois
                                  #   efeitos, exatamente como o `spec_review_ref`.
                                  #   `null` legitimo enquanto a task nao fechou.
date: "{ISO-8601}"
status: pending | in_progress | review | approved | blocked | superseded | done
# status: done e o terminal operacional (v1.58.0+) — DoD atendido + veredito de impl-review aprovado.
# review/approved sao intermediarios opcionais; blocked exige blocked_reason preenchido.
#
# v1.92.0 — `superseded` e o SEGUNDO terminal. Uma task pode terminar porque o
# trabalho dela DEIXOU DE SER NECESSARIO: a fatia mudou, uma irma a absorveu, a
# premissa caiu. Sem terminal para isso, ela ficava `blocked` para sempre — e
# `blocked` significa "parou e precisa de acao", que e o oposto exato do que
# aconteceu. A consequencia nao era so semantica: a delivery inteira ficava
# eternamente nao-implementada por causa de uma task que ninguem deveria
# retomar, e o contador `deliveries_implemented` mentia para baixo sem que nada
# apontasse a causa.
#
# `superseded` NAO e `done` disfarcado: `done` afirma que o trabalho foi feito,
# `superseded` afirma que ele nao deve ser feito. Confundi-los apaga a diferenca
# entre entrega e cancelamento na leitura longitudinal. **Ambos fecham a
# delivery** — o motor (`hooks/brain_rebuild.py#TERMINAL_TASK_STATUS`) trata os
# dois como terminais na MESMA release em que o enum os admite. Enum sem leitor
# e o defeito que este trem fecha; a metade que faltaria aqui seria a do motor.
blocked_reason: eval_failed | devops_validation_failed | stack_undecided | lens_level_divergence | bug_critical_subsystem | other | null  # (v1.58.0+) so quando status: blocked
blocked_note: string | null      # (v1.58.0+) detalhe humano do bloqueio (qual bug/subsistema, qual eixo de lente, etc.)

# --- Superseção (v1.92.0+) — obrigatorios quando status: superseded ---------
superseded_by: string | null      # a task/fatia/decisao que tornou esta desnecessaria (node-id ou ancora).
                                  #   Sem o ponteiro, `superseded` vira lixeira: some da contagem e leva
                                  #   junto a razao de ter existido.
superseded_reason: absorbed_by_sibling | slice_rescoped | premise_refuted | duplicate | obsolete_by_decision | other | null
superseded_note: string | null    # detalhe humano — qual decisao, qual fatia, qual premissa caiu
# LEITOR: impl-orchestrator (fecho), impl-reviewer (finding `superseded_without_pointer`,
#   severidade high, quando `status: superseded` sem `superseded_by`), brain_rebuild
#   (contagem de delivery), `/status` (exibe a task como encerrada, nao como pendente).

# --- Desbloqueio (v1.92.0+) — a metade que faltava do bloqueio -------------
# O bloqueio exigia `blocked_reason` desde a v1.58.0; a SAIDA dele nao exigia
# nada. Uma task voltava de `blocked` para `in_progress` e o registro ficava
# idêntico ao de uma task que nunca bloqueou — apagando o episodio inteiro.
# **Retomar e o ato que MAIS precisa de justificativa**, porque alguem julgou
# que a causa da parada deixou de valer, e esse julgamento e o que a proxima
# pessoa precisa auditar quando o mesmo bloqueio voltar.
unblocked_at: string | null       # ISO-8601 do desbloqueio (helper canonico; nunca inferido)
unblocked_by:                     # o que resolveu — lista porque bloqueio composto tem resolucao composta
  - resolution: dependency_landed | decision_taken | environment_fixed | scope_reduced | reclassified_as_deviation | other
    evidence: string              # ancora/commit/run que SUSTENTA a resolucao — nao a afirmacao dela
    note: string | null
# LEITOR: impl-reviewer (finding `unblocked_without_evidence`, severidade high, quando
#   uma transicao para fora de `blocked` aparece no `history[]` sem `unblocked_by[]`),
#   `/status` (§7.2), gap-radar.

# --- history[] (v1.92.0+) — o episodio sobrevive a transicao ---------------
# A regra 17 fixa `status` como campo UNICO com escritor UNICO, e esta certa: dois
# campos para o mesmo fato e a origem do drift. Mas ela produzia um efeito colateral
# nao intencionado — ao sair de `blocked`, o escritor precisa limpar `blocked_reason`
# (senao o par status/razao mente), e **a limpeza apaga o episodio**. Tres ponteiros
# ficavam pendurados no nada: por que parou, quanto tempo ficou parada, o que
# resolveu. `history[]` preserva os tres SEM criar segunda fonte para o status
# corrente: ele e append-only e **nunca e lido para decidir o estado atual** — o
# estado atual continua sendo, e so, o campo `status`.
history:                          # append-only; escritor unico: impl-orchestrator
  - at: string                    # ISO-8601 da transicao (helper canonico)
    from_status: string
    to_status: string
    reason: string | null         # o `blocked_reason` vigente na entrada em `blocked`, preservado aqui
    note: string | null
    by: string | null             # capacidade/operador que transicionou
# LEITOR: impl-reviewer (correlaciona com `unblocked_by[]`), `/status`, gap-radar,
#   e a leitura longitudinal de "quantas vezes esta fatia parou pelo mesmo motivo" —
#   a pergunta que nenhum registro conseguia responder.
executor_type: human | ai_agent  # quem executa

# Active Track (canon: _core/ACTIVE_TRACK_RESOLUTION.md) — herdado do impl-plan
active_track:
  type: trunk | branch
  branch_slug: string | null      # preenchido quando type=branch

# Frontmatter Padrao do Grafo (referenciar schemas/_graph/edge-schema.md + schemas/_graph/graph-snapshot-schema.md)
sources:                          # spec + plano que originam a task — alimenta edges derived_from
  - path: string                  # ex: sdd/specs/{spec_id}.md
    type: slice_spec | impl_plan | other
    description: string
consumers: []                     # back-filled pelo brain-map — geralmente vazio (task e folha)
manual_edges: []                  # edges declaradas explicitamente fora de sources/brain_refs
# Cada manual_edge:
#   - to: string
#     type: <EdgeType do catalogo canonico — schemas/_graph/edge-schema.md, Secao "Catalogo de Tipos">
#     rationale: string
#     target_section: string | null

# Evidence (P16 — graph-first universal, v1.2.0+)
# Materializa o run_id do snapshot do grafo consultado durante a producao desta task.
# Permite ao impl-reviewer auditar leitura parcial (P19) e detectar producao sobre snapshot stale.
evidence:
  graph_snapshot:
    run_id: string                # run_id de _graph/index.yaml consultado (ULID|UUID)
    consulted_at: string          # ISO-8601 do momento da consulta
    stale_at_read: boolean        # true se /brain-map check reportou diff e usuario optou prosseguir

# Evidencia de validacao (v1.58.0+) — preenchida pelo impl-executor no passo 5 (verificacao local)
validation_evidence:              # null ate a task ser executada
  command: string | null          # comando efetivamente rodado (ai_agent_contract.validation_command ou fallback da stack via ADR)
  ran_at: string | null           # ISO-8601 da execucao
  result: passed | failed | inconclusive | null  # resultado da ultima tentativa
  # v1.104.0+ — `result_attribution`: o enum nao dizia DE QUEM e o vermelho.
  #
  # Uma task cujas proprias assercoes passam, num comando que tambem executa um
  # vermelho **pre-existente e alheio**, nao tinha saida honesta: `passed`
  # ignora que o comando saiu com exit != 0, e `failed` atribui a esta task um
  # defeito que ela nao introduziu — e e essa a leitura que chega ao revisor, ao
  # `/status` e a qualquer rollup.
  #
  # Medido: o executor inventou `passed_with_blocking_precondition`, que nao
  # existe no enum, e a acomodacao seguinte foi `failed`. Uma task correta
  # entrou no registro como falha.
  result_attribution:
    own: passed | failed | inconclusive | null   # o veredito das assercoes DESTA task
    inherited: [string]           # os vermelhos pre-existentes que o mesmo
                                  #   comando executa e que esta task NAO tocou
    baseline_ran_at: string | null  # quando o baseline foi medido
  # A regra que resolve o caso sem campo novo, quando o baseline existe:
  # **`passed` e correto quando o delta contra o baseline e zero.** O comando
  # continua vermelho, e a task nao piorou nada — que e exatamente o que
  # `validation_evidence` existe para registrar.
  attempts: integer | null        # tentativas ate passar (limite: ai_agent_contract.max_attempts)
  summary: string | null          # resumo curto (ex: "42 testes, 0 falhas"; "lint 3 erros")
  # v1.75.0+ — TRES colunas, nunca duas. `skipped` existe porque skip e pass
  # compartilhavam o mesmo exit code na maioria dos runners: um tier inteiro
  # podia nunca executar e o agregado somava verde. Um teste que nao rodou nao
  # e um teste que passou.
  passed: integer | null
  failed: integer | null
  skipped: integer | null
  skipped_detail: string | null   # QUAIS foram pulados e por que (lista vazia != null)
  # v1.80.0+ — de QUEM e a falha, e contra QUE linha de base ela foi julgada.
  failure_classification: environment | code_violation | pre_existing | harness | null
  # v1.114.0+ — `harness`: o defeito esta no APARATO de verificacao, nao no
  # produto nem no ambiente. A classe existia na task desde a v1.80.0 sem o
  # valor que a fecha: um teste com assercao errada, um mock desatualizado, um
  # runner que reordena mal. Sem ela, o defeito do aparato e imputado ao codigo
  # (`code_violation`, e o retry queima tentativas contra um produto correto)
  # ou ao ambiente (`environment`, e a investigacao vai para a maquina errada).
  harness_defects:
    - what: string              # o que no aparato esta errado
      affects: [string]         # os testes/criterios cujo resultado ele contamina
      product_verdict_unknown: boolean
                                # true quando, corrigido o aparato, o produto ainda
                                #   NAO foi avaliado. E o campo que impede o desfecho
                                #   pior: consertar o teste, ver verde, e concluir que
                                #   o produto estava certo o tempo todo.
                                  # `environment`: ferramenta ausente/incompativel. **Exit 127 NUNCA e
                                  #   violacao de codigo** — sem esta classe, falta de setup se disfarca
                                  #   de impossibilidade e vira "nao pude verificar".
                                  # `pre_existing`: o erro ja existia antes desta task (ver baseline).
                                  # `code_violation`: a task causou.
  baseline_measured_at: string | null
  # v1.125.0 — o baseline sai de ATRIBUICAO DE CULPA e vira GATE, capturado
  # ANTES da primeira mutacao.
  #
  # O `/implement` tinha gate de spec-review, de ancora e de fronteira
  # estocastica. **Nao tinha gate de estado-anterior.** E o efeito e
  # assimetrico, por isso passa despercebido: *quando a suite fica verde,
  # ninguem sente falta do baseline* — ele so e necessario no momento em que
  # algo falha, que e exatamente o momento em que nao da mais para colhe-lo.
  #
  # Medido em 13 tasks: usado quatro vezes, e em DUAS foi o que impediu uma
  # conclusao errada (duas falhas de eval classificadas como instaveis e nao
  # como regressao; cinco erros de lint atribuidos corretamente ao autor apos
  # comparacao regra a regra contra o commit-base). *Sem a comparacao, o
  # candidato natural teria sido "isso ja estava aqui" — e teria sido falso.*
  baseline:
    captured_at: string | null    # ISO-8601 — ANTES da primeira mutacao
    passed: integer | null
    failed: integer | null
    skipped: integer | null       # A CLAUSULA QUE IMPORTA: uma suite fica verde
                                  #   marcando testes como skip, e um DoD que so
                                  #   olha `failed` aceita isso em silencio.
    typecheck_ok: boolean | null
    lint_by_rule: string | null   # resumo por regra, para atribuicao de culpa
  # O DoD compara, nunca afirma estado absoluto:
  #   `failed == baseline.failed` E `skipped <= baseline.skipped`
                                  # ISO-8601 da medicao do ANTES, para comandos de repo inteiro.
                                  #   Sem ela, erro pre-existente e imputado a fatia nova porque nada
                                  #   exige rodar o comando ANTES da mudanca.

  # v1.92.0+ — INJECOES. O ciclo injeta defeito para provar que a verificacao
  # DETECTA (o unico jeito de distinguir "passou" de "nao olhou"), e nada disso
  # era registrado: medidas 15-20 injecoes por ciclo, todas invisiveis no
  # artefato. E as ASSIMETRIAS sao o argumento mais forte que a task tem —
  # "a mutacao M1 ficou VERMELHA e a M2 ficou VERDE" prova que a suite
  # discrimina, e prova QUAL parte dela nao discrimina.
  injections:                     # LEITOR: impl-reviewer (`red_then_green`), qa-orchestrator
    - what: string                # a mutacao aplicada, literal
      applied_to: string          # arquivo:linha ou identificador do alvo
      landed: true | false        # v1.92.0 — a INJECAO ATERRISSOU? (ver guarda abaixo)
      landed_evidence: string | null   # o diff/checksum/saida que PROVA que o patch entrou
      expected: string            # o que deveria acontecer ("suite fica vermelha em X")
      observed: string            # o que aconteceu, como o instrumento imprimiu
      verdict: detected | not_detected | inconclusive
      restored_by: string         # como o estado original foi restaurado (comando/commit)
      restored_verified: true | false  # a restauracao foi CONFERIDA, nao apenas executada
  # **Guarda de aterrissagem (v1.92.0+).** Uma injecao que NAO foi aplicada produz
  # "0 failed" — indistinguivel de uma suite que detectaria o defeito. E o modo de
  # falha e comum e silencioso: patch que nao aplica, arquivo errado, cache, build
  # nao refeito. **`landed: true` exige `landed_evidence`**, e `landed: false`
  # torna o resultado INVALIDO, nunca "detectado". Medir antes de provar que a
  # injecao entrou e medir o nada: `injection_never_landed` (severidade high) no
  # impl-reviewer.

  # v1.92.0+ — DESVIOS. Medidos 17 por ciclo, e nenhum tinha lugar. Um desvio NAO
  # e `deferred_work[]`: aquele e FUTURO com gatilho ("fica para depois, quando X");
  # este e PRESENTE com medicao ("foi feito diferente do especificado, eis o
  # numero"). Sem a distincao, o desvio ou virava deferral (e sumia do escopo
  # corrente) ou virava nada.
  deviations:                     # LEITOR: impl-reviewer, spec-reviewer, `/status` §7.2
    - what: string                # o que foi feito diferente do que a spec/ADR pedia
      why: string                 # a razao, no momento em que foi tomada
      measured_at: string         # ISO-8601 — o desvio e um FATO datado, nao uma intencao
      evidence: string            # ancora/saida que sustenta o "eis o numero"
      contract_pinned: true | false   # mesma regua do deferred_work: se algum contrato
                                  #   modelado EXIGIA o comportamento, o desvio nao e
                                  #   desvio legitimo — e o `*_fidelity_gap` correspondente
      accepted_by: string | null  # quem aceitou (null = ainda nao levado a decisao)

# --- Ambiente de verificacao (v1.92.0+) ------------------------------------
# Um teste que nao encontra o ambiente que ele exige **passa**, e o verde e
# indistinguivel de merito. O skip por ausencia de dependencia e a forma mais
# barata de verde falso que existe, e ela nao deixa rastro nenhum no artefato.
environment_required: []          # nomes das dependencias de ambiente que a verificacao EXIGE
                                  #   (servico, binario, variavel, credencial de sandbox).
                                  #   Lista vazia e uma AFIRMACAO ("nao exige nada"), nao um default.
# LEITOR: impl-reviewer — assere que cada item esta declarado no orquestrador de build
#   OU que o skip correspondente e VERSIONADO com razao; caso contrario,
#   `environment_undeclared` (severidade high).

verification_environment: local | ci | both | null
                                  # v1.92.0 — ONDE o verde vale. `both` exige evidencia
                                  #   DOS DOIS: verde de laptop que o CI contradiz e o caso
                                  #   que motivou o campo, e ele so e detectavel se o
                                  #   artefato disser onde a medicao foi feita.
# LEITOR: impl-reviewer (finding `verification_environment_unproven` quando `both`
#   sem as duas evidencias), `/qa`, `/readiness launch`.

# --- Vocabulario de PROVA (v1.75.0+) ---------------------------------------
#
# O ciclo registrava QUE validou. Nao registrava COM QUE INSTRUMENTO, o que o
# verde significa, nem se o verde ainda vale. Os blocos abaixo sao null-ate-
# executar (mesmo padrao de implementation_record) e cada um tem LEITOR nomeado:
# campo sem leitor nao entra (a mesma regra que impede contrato declarado numa
# ponta e nao cabeado na outra).

behavioral_claims:                # LEITOR: impl-reviewer (v1.125.0+)
  # O plugin promove — com razao — que o codigo carregue o PORQUE em prosa
  # densa. A pratica funciona: ela preserva decisoes que sobreviveriam mal em
  # nomes de funcao. **Mas a prosa AFIRMA, e nada confere.**
  #
  # Medidos numa investigacao de servico parado, tres defeitos — e **os tres
  # eram comentarios VERDADEIROS sobre codigo que nao os implementava**:
  #   - "a sessao caiu: o fluxo e rebaixado e a proxima volta reidrata"
  #        -> encerrava o iterador; NAO havia proxima volta
  #   - "quando o corpo termina, o contexto cancela e o laco devolve nil"
  #        -> o contexto NAO cancelava; a espera era eterna
  #   - "a saude do fluxo e publicada continuamente"
  #        -> publicada DENTRO do processo; nada saia
  #
  # Os tres eram, tecnicamente, **afirmacoes sobre comportamento** — o tipo de
  # frase que um teste pode verificar. Nenhum tinha teste. O terceiro veio de
  # um cenario BDD da spec e **passou pelo QA**, porque o criterio conferia o
  # estado na memoria do processo: *a frase era verdadeira e inutil*.
  #
  # NAO bloqueia. Precisa ser VISIVEL — hoje a unica forma de descobrir e a
  # producao.
  - claim: string                 # a afirmacao, como o comentario a escreve
    location: string              # arquivo:linha
    verified_by: string | null    # o teste que a cobre. NULO e permitido e VISIVEL.

measured_claims:                  # LEITOR: impl-orchestrator (fecho), impl-reviewer
  # Todo numero que a task AFIRMA carrega o instrumento que o produziu. Sem
  # isso, o numero viaja com autoridade de fato canonico e o instrumento fica
  # para tras — e numeros envelhecem DENTRO do proprio ciclo, muitas vezes por
  # tasks da mesma fatia. O executor RE-EXECUTA o instrumento no fechamento;
  # nunca copia numero de run anterior.
  - claim: string                 # a afirmacao ("cobertura de 90%", "41 relacoes")
    # v1.114.0+ — SOBRE O QUE o numero foi medido.
    #
    # `real`: dado/servico de producao ou equivalente.
    # `double`: dublê (mock, stub, fake, sandbox do fornecedor).
    # `synthetic`: dado gerado para a medicao.
    #
    # Sem o campo, os tres viajam com a mesma autoridade — e o numero medido
    # sobre dublê e o mais perigoso dos tres, porque ele e ESTAVEL: repete-se
    # identico em toda execucao, o que se parece exatamente com confiabilidade.
    # Uma latencia medida contra mock nao e uma latencia otimista: **e uma
    # medida de outra coisa**, e nenhuma margem de seguranca a corrige.
    substrate: real | double | synthetic
    # v1.117.0+ — o ESCOPO em que a medicao foi feita.
    #
    # Medido: uma medicao feita **no CI** foi lida como feita na arvore de
    # trabalho, e agiu-se sobre o escopo errado. O campo tinha **0 ocorrencias
    # no plugin inteiro** — ele nao existia em lugar nenhum.
    scope: working_tree | ci | release | null
    # v1.117.0+ — o ORCAMENTO COMPOSTO, e onde ele de fato e gasto.
  #
  # Medido: a peca que **parece complexa** custa **2%**; a que **parece
  # trivial** custa **98%** — e o numero nao existia em artefato nenhum, entao
  # toda otimizacao era decidida por aparencia. `bottleneck` obriga a nomear
  # a parcela dominante, que e a unica informacao acionavel do bloco.
  #
  # (O campo vive ao lado de `measured_claims[]` porque cada parcela e, ela
  # propria, uma afirmacao medida — e herda `instrument`/`substrate`/`scope`.)
  composed_budgets:
    - budget_of: string           # o que o orcamento governa (latencia da rota, custo por request)
      total: string
      parts:
        - part: string
          value: string
          share_pct: number
      bottleneck: string          # OBRIGATORIO — a parcela dominante, nomeada.
                                  #   Sem ela o bloco vira uma tabela que ninguem le,
                                  #   e a otimizacao continua sendo decidida por aparencia.
    # v1.117.0+ — quando o PISO foi re-derivado pela ultima vez.
    #
    # Medido: **4 re-derivacoes numa unica fatia** — 62 -> 67 -> 84 -> 96.
    # *Cada commit muda o conteudo varrido*, e um piso sem data de derivacao e
    # lido como constante: quem o compara com o valor de hoje conclui que o
    # sistema piorou, quando o que mudou foi o denominador.
    floor_rederived_at: string | null
    instrument: string            # o comando literal que produz o numero
    value: string                 # o valor medido, como o instrumento o imprimiu
    unit: string                  # a unidade (arquivos? testes? relacoes? %?) — colunas de unidades diferentes na mesma tabela sao o achado
    measured_at: string           # ISO-8601 da medicao
    expires_when: string | null   # a condicao que invalida o numero (null = nao expira)
    derived_from: string | null   # ancora do artefato de origem quando o numero foi DERIVADO em vez de medido aqui

dod_evidence:                     # LEITOR: impl-orchestrator (bloqueia `done`), impl-reviewer
  # Cada item de DoD carrega COMO foi atestado. `[local_executable]` sem
  # evidencia de execucao e uma distincao decorativa: nada avalia a condicao.
  - dod_item: string              # o item literal da DoD
    instrument: string | null     # o comando rodado (null quando attestation_kind = human_ack)
    predicate: string | null      # a condicao DECIDIVEL sobre a saida ("exit 0", "0 ocorrencias", "arquivo existe")
                                  #   Escrever o predicate REVELA comando indecidivel: se nao existe predicate
                                  #   que torne o comando decidivel, o comando nao serve como verificacao.
    exit_code: integer | null     # OBRIGATORIO (nao-null) quando attestation_kind: command_result — v1.111.0+
    output_tail: string | null    # as ultimas linhas da saida (evidencia, nao resumo)
                                  #   OBRIGATORIO (nao-null) quando attestation_kind: command_result — v1.111.0+
    # v1.111.0 — os dois campos deixam de ser opcionais sob `command_result`, e
    # o `predicate` passa a ter de CITAR A SAIDA, nunca so o codigo de retorno.
    #
    # Medido: **0 de 100** itens preencheram os dois, e **um item fechou com um
    # comando que saiu 2**. O exit code sozinho nao distingue "a suite passou"
    # de "a suite nao rodou e o runner saiu limpo" — as duas sao `0` em
    # ferramentas comuns quando nenhum teste e selecionado. `output_tail` nao e
    # log: e a evidencia de que o comando produziu o que o predicate afirma.
    #
    # PROIBIDO SINTATICAMENTE (`_core/VERIFICATION_CONTRACT.md` §3):
    #     <cmd> || echo '<literal-que-o-predicate-procura>'
    # Nao existe caso legitimo em que o fallback de ERRO emita a palavra de
    # APROVACAO. Quando a intencao e nao derrubar o pipeline, o certo e
    # `<cmd> || true` com o predicate lendo `output_tail`.
    #
    # `piped: true` exige `set -o pipefail` no comando: num pipe sem ele o
    # status e o do ULTIMO comando, e `falha | tee log` sai **0**. Medido:
    # `pipefail` tinha **zero ocorrencias no plugin inteiro** ate a v1.111.0.
    piped: boolean                # default false; true exige `set -o pipefail` no instrument
    # ======================================================================
    # v1.124.0 — O INSTRUMENTO E UMA MEDICAO COM JANELA, UNIVERSO, SUPERFICIE
    # E CAPACIDADE DE ERRAR (`_core/INSTRUMENT_CONTRACT.md`).
    #
    # Ate aqui o schema modelava o instrumento como se ele fosse ATEMPORAL,
    # UNIVERSAL e INFALIVEL. Nenhuma das tres e verdade, e cada uma produziu
    # medicao em campo.
    # ======================================================================
    #
    # --- JANELA: um instrumento so decidivel dentro da propria execucao ---
    #
    # `git diff --unified=0 | rg '<padrao>'` varre, durante a task, exatamente
    # o alvo. **Depois do commit, o working tree esta limpo e o comando varre o
    # conjunto vazio** — devolvendo o mesmo resultado do sucesso, por uma razao
    # completamente diferente. Medido: dois instrumentos de uma fatia fechada,
    # re-executados hoje, devolvem vazio; re-executados contra a JANELA REAL,
    # um deles devolve um acerto (o falso-positivo que a task registrara).
    #
    # `reproducible: false` marca o instrumento **de momento** — para que a
    # auditoria futura saiba que aquela atestacao **nao tem como ser
    # reconferida**, em vez de tentar e concluir errado.
    reproducible: boolean | null      # o instrumento pode ser re-executado depois?
    range_from: string | null         # OBRIGATORIO quando o `instrument` contem
                                      #   `git diff` sem range explicito. O commit/ref
                                      #   que delimita a janela. *Um instrumento cuja
                                      #   resposta depende do relogio precisa declarar
                                      #   o relogio.*
    #
    # --- O COMANDO QUE DE FATO RODOU ---
    #
    # Nada LIGAVA o campo `instrument` ao resultado registrado. Quando o
    # executor descobre, durante a task, que o comando precisa de um ajuste, o
    # padrao observado e: ajustar na execucao, registrar o resultado, e
    # **deixar o `instrument` original intacto**. O artefato fica com
    # `instrument` dizendo o comando A e o resultado sendo do comando B, e
    # **nada declara que sao diferentes** — o campo que qualquer ferramenta
    # automatizada leria e o que NAO foi executado.
    #
    # A divergencia e legitima; o silencio nao.
    instrument_as_run: string | null  # o comando efetivamente executado, quando difere
    #
    # --- TRES ESTADOS, NUNCA DOIS ---
    #
    # Ferramentas de busca modernas distinguem **0 = achou · 1 = nao achou ·
    # >=2 = erro**. O plugin tratava a saida como binaria, e nenhum exemplo
    # distinguia 1 de 2. Demonstrado em campo: um instrumento usava look-ahead
    # numa ferramenta cujo motor de regex nao o suporta — **o padrao nunca
    # compilou, a busca nunca rodou** —, e combinado com um fallback que emite
    # a palavra de aprovacao, o erro virou aprovacao e o item fechou verde.
    #
    # **E o resultado estava certo por acidente.** A varredura corrigida devolve
    # o mesmo veredito; nada downstream ficou errado. *O defeito nao e o
    # resultado: e o instrumento nao ter tido capacidade de errar. Um verde que
    # nao pode virar vermelho nao e evidencia; e um literal.*
    exit_code_semantics: string | null  # como o predicate LE cada um dos tres estados
                                        #   ex.: "0=achou (REPROVA) · 1=nao achou (aprova)
                                        #   · >=2=erro de execucao (INCONCLUSIVO, nunca aprova)"
    #
    # --- UNIVERSO E SUPERFICIE DA VARREDURA ---
    #
    # `scope_declared` x `scope_measured`: **um detector que declara "o pacote"
    # e mede "1 arquivo" mente sobre a propria cobertura**, e a divergencia e
    # mecanica de detectar. Medido: um detector escrito olhando o arquivo onde
    # o problema poderia estar — que e o arquivo onde o autor ACABOU de tomar
    # cuidado — cobria 1 arquivo e 9 funcoes; o escopo correto eram 5 arquivos
    # e 47 funcoes. *Um detector que olha onde o defeito ja esta so pega o
    # defeito que ja foi corrigido.*
    scope_declared: string | null     # o escopo que o instrumento AFIRMA cobrir
    scope_measured: string | null     # o que ele mediu — PREENCHIDO NA EXECUCAO
    scan_surface: executable | raw_text | null   # `raw_text` exige justificativa
    unit_of_measure: assertion | occurrence | null
    excludes_self: boolean | null     # a varredura exclui o corpus que descreve a
                                      #   propria proibicao? Sem isso ela **encontra a
                                      #   si mesma, sempre** — medido: 3 de 5
                                      #   re-execucoes deram acerto, e os 3 acertos
                                      #   eram o proprio substrato documentando a regra.
    empty_extraction_guard: boolean | null  # o instrumento REPROVA quando extrai zero?
                                      #   (`_core/EMPTY_EXTRACTION_INVARIANT.md`)
    #
    # --- O CONTRA-TESTE DO DISCRIMINADOR ---
    #
    # O contrato de verificacao exige `universe_source` e `universe_size` e
    # **nao exige nada sobre a especificidade do DISCRIMINADOR** — e e ai que o
    # erro nasce. Medido: uma varredura verificava se cada artefato com
    # vocabulario obsoleto de um eixo tinha declaracao de revisao; o regex de
    # declaracao incluia marcadores genericos (uma data, um nome de campo), e
    # artefatos com declaracao de OUTRO eixo casavam. Cobertura reportada
    # **100%**; real, **88%**. Repetido no eixo seguinte: **43 falsos
    # positivos**.
    #
    # *Quando o discriminador de uma varredura e mais amplo que a propriedade
    # que ela mede, a varredura confirma a si mesma* — e falha para o lado do
    # verde, que e o lado em que ninguem audita.
    #
    # E a mesma disciplina de injecao de defeito que o plugin ja exige para
    # testes, estendida as VARREDURAS de substrato.
    discriminator_counter_test: string | null   # um item que SABIDAMENTE nao tem a
                                      #   propriedade e que a varredura precisa RECUSAR
    # v1.111.0 — a competencia do INSTRUMENTO, declarada onde custa menos.
    # Um instrumento que prova a coisa errada e verde e mudo. Varredura sobre
    # codigo-fonte com `source_text` sai como `candidate`, nunca `finding`
    # (3 falsos positivos medidos por prosa em comentario).
    proof_kind: dependency_edge | source_text | runtime_surface | substrate | null
    # v1.112.0 — A MAQUINA em que isto rodou, carimbada junto com o resultado.
    #
    # Medido: um QA reportou `exit 1` com `SIGSEGV` e censo **138/136**.
    # Reexecutado minutos depois, **no mesmo disco**: `exit 0`, **217/215**. A
    # causa foi uma **variavel de caminho herdada do shell** — nada no artefato
    # registrava em que maquina cada numero tinha sido produzido, entao a
    # divergencia entre as duas execucoes so podia ser lida como
    # "instabilidade", que e o diagnostico que nao leva a lugar nenhum.
    #
    # Duas execucoes com fingerprints diferentes NAO sao um teste instavel:
    # sao **dois experimentos distintos**, e compara-los e erro de leitura.
    environment_fingerprint:
      interpreter: string | null  # ex: "python 3.13.2", "node 22.11.0", "go 1.23.4"
      path_vars: [string]         # so as variaveis de caminho que o comando DE FATO consulta
      os_release: string | null
      captured_at: string | null
    # v1.112.0 — o estado que OUTRO pacote popula.
    #
    # Um teste que le estado preparado por outro pacote **nao e um teste — e
    # uma observacao sobre a maquina de quem o rodou**. Ele passa na suite
    # completa, falha isolado, e a diferenca nao esta no codigo que ele cobre.
    # Declarar a preparacao e o que torna o resultado reproduzivel; sem ela,
    # `test_depends_on_foreign_state` (`high`).
    state_preparation: string | null   # o que precisa existir ANTES, e quem o cria
    ran_at: string | null
    attestation_kind: mechanical_existence | command_result | human_ack | differential
    # v1.105.0+ — `differential`: os tres primeiros sao **tiro unico sobre
    # estado** ("o arquivo existe", "o comando saiu zero", "um humano viu").
    #
    # Uma classe inteira de afirmacao nao cabe em nenhum deles: **"a mudanca
    # teve efeito"**. Essa prova NAO e um estado — ela e a **DIFERENCA entre
    # duas execucoes**: uma vermelha ANTES, uma verde DEPOIS, com o
    # procedimento restaurado identicamente entre elas.
    #
    # Sem o tipo, o gate que governa esse registro **nasce verde por vacuidade**:
    # ele confere que existe uma execucao verde, e uma execucao verde sozinha
    # e compativel com "o defeito nunca existiu", com "a correcao funcionou" e
    # com "o teste nao exercita nada".
    # v1.124.0 — `executions[]` sai de baixo de `differential` e passa a valer
    # sob QUALQUER `attestation_kind`.
    #
    # Quando uma regra do plugin muda e torna legado um instrumento de fatia
    # **fechada**, existiam exatamente duas saidas ruins: reescrever o
    # instrumento — o que **apaga o registro do que de fato foi executado**,
    # que e o valor de uma task fechada — ou nao fazer nada, deixando o defeito
    # no lugar. O slot certo existia (`differential_evidence.executions[]`,
    # append-only, validado com minimo de duas execucoes) e vivia **atras de
    # uma porta que a situacao proibia abrir**: mudar o `attestation_kind` de
    # um item fechado *e tocar o item*.
    #
    # O que os projetos fazem no lugar: **inventam**. Foram observadas, num
    # unico conjunto de artefatos, **QUATRO estruturas append-only distintas
    # para o mesmo proposito**, tres delas declaradas como campos inventados —
    # cada uma com nome e formato proprios, todas fora do schema, **nenhuma
    # legivel por ferramenta**.
    #
    # *Uma re-execucao e uma re-execucao, independentemente de como o item
    # fechou originalmente.*
    executions:                       # v1.124.0+ — valido sob qualquer attestation_kind.
      - ran_at: string                #   Append-only. Registrar uma re-execucao NAO
        verdict: red | green          #   reescreve o instrumento nem muda o veredito
        witness: string               #   original — ela acrescenta uma observacao datada.
        instrument_as_run: string | null
        reason: string | null         # POR QUE foi re-executado (regra do plugin mudou,
                                      #   auditoria, suspeita de janela vazia)
    differential_evidence:            # obrigatorio quando `attestation_kind: differential`
      procedure: string               # o procedimento, restaurado IDENTICO entre execucoes
      executions:                     # >= 2, APPEND-ONLY, datadas (o caso ESPECIALIZADO:
                                      #   aqui o gate fecha na DIFERENCA, e o minimo de 2
                                      #   e regra propria deste `attestation_kind`)
        - ran_at: string              # ISO-8601
          verdict: red | green
          witness: string             # o que foi observado (saida, contagem, erro)
          not_measured: [string]      # o que esta execucao NAO decidiu
      closes_on: difference           # o gate fecha na DIFERENCA, nunca numa execucao
      difference_statement: string    # a frase que a diferenca sustenta
    # Validacao: `closes_on: difference` com **menos de 2 execucoes** e ERRO —
    # nao aviso. Uma diferenca sobre um ponto nao e uma diferenca.
    #
    # E o `qa-report` cita **AS DUAS**: so a verde e `test_fidelity_gap`.
    # Doutrina, junto do `red_proven` (v1.92.0): **a execucao vermelha e a
    # metade PORTADORA da prova, nunca a divida.** O impulso de apagar o
    # vermelho depois que ele cumpriu o papel destroi exatamente o que tornava
    # o verde informativo.
    #
    # Generalizacao do `red_proven`: aquele prova por INJECAO num arquivo
    # (mutar, ver falhar, restaurar); este prova por SUBSTRATO NO TEMPO — o
    # mesmo argumento, quando o objeto nao e um arquivo que se possa mutar.
                                  #   mechanical_existence: `test -e`/`ls` sobre artefato que a task declara entregar
                                  #   command_result: predicate avaliado sobre a saida de um comando
                                  #   human_ack: julgamento humano registrado (o unico que nao e falseavel por maquina)
    # v1.92.0+ — o `human_ack` tem DOIS usos que pareciam um so, e o segundo
    # deixava divida invisivel:
    #   (i)  o item e INERENTEMENTE de julgamento humano ("a copy soa como a
    #        marca") — a atestacao e o instrumento definitivo, e nada e devido;
    #   (ii) o item SERIA mecanizavel, e o verificador ainda nao existe. Aqui a
    #        atestacao e um SUBSTITUTO TEMPORARIO, e alguem contraiu a obrigacao
    #        de construir o mecanismo. Hoje essa promessa evapora: a task fecha
    #        `done`, a atestacao fica registrada, e nada lembra que o verificador
    #        continua faltando. O item volta a ser atestado a mao na proxima
    #        fatia, e na seguinte, indistinguivel do caso (i).
    seals_obligation: true | false | null
    obligation:                   # obrigatorio quando seals_obligation: true
      what: string                # o mecanismo devido ("o check que decide isto sem humano")
      owner: string               # QUEM constroi — nao "a equipe". Endereco vazio e divida
                                  #   sem dono com aparencia de divida atribuida (regra 28).
      trigger: string             # o que torna a divida cobravel (fatia, data, evento)
      settled_by: string | null   # ancora do mecanismo quando ele existir; null = em aberto
# LEITOR: impl-orchestrator (propaga ao roadmap no fecho, mesma ponte do `deferred_work[]`),
#   `/status` §7.2 `outstanding_obligations` (lista ate a quitacao, com o payload),
#   impl-reviewer (`attestation_obligation_unowned` quando `seals_obligation: true` sem
#   `obligation.owner`).

red_proven:                       # LEITOR: impl-reviewer (finding red_never_seen_failing)
  # TDD tem tres passos e o registro guardava dois. Um teste NUNCA VISTO FALHAR
  # e indistinguivel de um teste que NAO PODE falhar — e o RED vacuo e mais
  # facil de escrever, porque nao exige entender o mecanismo.
  failure_output: string | null   # a saida LITERAL do teste falhando (o "visto falhar")
  observed_at: string | null
  # v1.126.0 — O CAMPO ERA SINGULAR, E AS TASKS REAIS TEM DOIS REDs DE
  # NATUREZAS DIFERENTES.
  #
  # **RED de compilacao** (`undefined: TipoQueAindaNaoExiste`): prova que o
  # teste precede a implementacao. **Valor informativo: baixo** — e sempre
  # igual e sempre esperado.
  #
  # **RED de comportamento**: o teste compila, roda, e **falha por um motivo
  # que ENSINA**. Nas nove tasks medidas foi aqui que a informacao estava — um
  # tipo redeclarado que revelou que dois tipos para a mesma coisa ja existiam
  # no pacote (e a correcao foi **reusar**, nao renomear); uma media `1,000`
  # que revelou que o teste media o instante A contra ele mesmo; uma media
  # `0,000` que revelou que a janela media outro fenomeno.
  #
  # Com **um** `failure_output`, o autor escolhe entre o de compilacao (trivial
  # e sempre igual) e o de comportamento (informativo e especifico) — **e a
  # maioria guarda o primeiro, porque e o primeiro que acontece**.
  #
  # `what_it_taught` e o campo que importa: ele separa *"o teste precede o
  # codigo"* — que todo RED de compilacao prova — de *"o RED mudou o desenho"*,
  # que so alguns provam e que sao exatamente os que valem ser lidos numa
  # auditoria futura. **Vazio e legitimo para o de compilacao.**
  #
  # Registro da medicao: **os tres achados mais valiosos das nove tasks vieram
  # de REDs de comportamento**, e o schema nao tinha onde guarda-los de forma
  # distinguivel do RED trivial que sempre acontece.
  reds:                           # v1.126.0+ — LISTA. `failure_output`/`observed_at`
                                  #   singulares permanecem validos (equivalem ao 1o item)
    - modality: compile_failure | assertion_failure | panic | timeout
      failure_output: string
      observed_at: string
      what_it_taught: string | null
  red_modality: assertion_failure | pipeline_rejection | not_applicable_with_reason
              | mutation | module_absent | null
                                  #   pipeline_rejection: quando o produto da fatia E a verificacao, o RED e o
                                  #   proprio mecanismo REPROVANDO. Nenhum criterio e satisfeito pelo mecanismo
                                  #   que a fatia constroi.
                                  # v1.113.0+ — as duas modalidades que faltavam:
                                  #   `mutation`: o RED foi provado MATANDO UM MUTANTE. E a unica
                                  #     modalidade que prova que o teste discrimina, e nao apenas
                                  #     que ele reprova alguma coisa.
                                  #   `module_absent`: o RED veio de o alvo NAO EXISTIR ainda
                                  #     (import quebrado, arquivo ausente). E um RED legitimo e o
                                  #     mais fraco de todos — ele prova que o teste roda, nao que
                                  #     ele DISCRIMINA. Um RED por modulo ausente e um RED por
                                  #     assercao violada provam coisas diferentes, e ate a v1.112.0
                                  #     tinham o mesmo nome.
  # v1.113.0+ — o teste que ja passava quando foi mapeado ao criterio.
  #
  # Medido: **3 criterios nasceram verdes**. O RED existia — reprovou 3x em 3
  # expansoes anteriores — e **nao foi guardado**. `early_green_means` existe
  # na TASK e nao no PLANO, que e onde o reuso de um teste existente e
  # decidido: quando o plano mapeia um criterio a um teste que ja passa, a
  # decisao de reusar ja foi tomada, e a task so registra o efeito.
  #
  # `criterion_born_green` (`high`) quando o teste ja passa no momento do
  # mapeamento e nada declara o que o torna falsificavel.
  red_required_before: string | null   # o estado do codigo em que este teste DEVE reprovar
                                       #   (commit, flag desligada, fixture mutada). Vazio com
                                       #   teste ja verde = criterio nascido verde.
  not_applicable_reason: string | null
  # v1.113.0+ — a falha sob EMBARALHAMENTO, classificada por ocorrencia.
  #
  # Medido: 3 causas possiveis para o mesmo sintoma, **2 delas nao sao
  # dependencia de ordem**, e **as 3 apareceram no mesmo ciclo**. O
  # diagnostico errado custou **1 hora** perseguindo ordem quando o defeito
  # era de fixture compartilhada.
  #
  # Sem classificacao por ocorrencia, "o shuffle quebrou" e um sintoma com
  # tres tratamentos opostos: isolar o teste, isolar a FIXTURE, ou consertar
  # o produto. Escolher errado nao e so perder tempo — e **concluir que o
  # produto esta certo** quando ele nao esta.
  shuffle_failures:
    - test_ref: string
      classified_as: order_dependency | shared_fixture | real_defect | harness
      evidence: string            # o que sustenta a classificacao (nao a impressao)

precommitment:                    # LEITOR: impl-executor (passo 5.0), impl-reviewer
  # O UNICO mecanismo que se provou eficaz contra o impulso de prosseguir. Vale
  # quando escrito ANTES da medicao; escrito depois, e racionalizacao do que ja
  # se decidiu. Custa uma duzia de linhas.
  written_before_measurement: boolean
  expected_result_meaning: string | null    # o que o resultado esperado significaria
  early_green_means: string | null          # o que um verde PRECOCE significaria — e que isso e resultado INVALIDO,
                                            #   nunca sucesso: a acao correta e PARAR, jamais ajustar a assercao
  # v1.104.0+ — `proposition_kind`: o gate que afirma "o defeito existe" vira
  # FALSO pela cura.
  #
  # Medido: **tres fases de gate** dependiam de o defeito continuar existindo, e
  # uma delas assertava que um arquivo estava **INALTERADO** — ela ficou
  # vermelha no commit que aplicou a correcao, isto e, **no exato momento em que
  # o trabalho deu certo**. Um gate que o sucesso derruba nao mede qualidade:
  # ele mede que ninguem consertou nada ainda.
  #
  # A doutrina que sai disso vale mais que o campo: **prefira afirmar que o
  # MECANISMO DETECTA, nao que o defeito existe.** "O detector acusa a condicao
  # X quando ela ocorre" continua verdadeiro depois da cura; "a condicao X
  # ocorre no arquivo Y" e uma foto do estado, e fotos envelhecem.
  proposition_kind: product_property | phase_state | null
  invalidated_by: string | null   # obrigatorio quando `phase_state` — o que
                                  #   torna esta proposicao legitimamente falsa
                                  #   (tipicamente: a task que a cura)
                                  # v1.114.0+ — OBRIGATORIO tambem quando
                                  #   `product_property`. A restricao a
                                  #   `phase_state` presumia que uma propriedade
                                  #   de produto nao pode ser derrubada — e ela
                                  #   pode, por MEDICAO. Ate aqui, um
                                  #   `product_property` falsificado por medicao
                                  #   **nao tinha onde ser registrado**: o campo
                                  #   existia e nao se aplicava, entao a
                                  #   falsificacao ficava em prosa ou se perdia.
                                  #   Para `product_property`, o valor descreve a
                                  #   OBSERVACAO que a derruba, nao a task.
  # Finding: `gate_asserts_phase_state_without_invalidation` (`medium`) — gate
  # com `proposition_kind: phase_state` e `invalidated_by: null`. Sem o segundo
  # campo, o primeiro so documenta a fragilidade em vez de resolve-la.
  anticipated_workaround: string | null     # a saida que alguem razoavel vai propor para nao parar
  why_workaround_is_the_defect: string | null  # por que essa saida e o defeito, e nao a solucao

# Registro de implementacao (v1.61.0+) — IRMAO de validation_evidence; null ate a task executar.
# Homes duraveis de: DIFF (o que a task materializou), WIRING (o que o impl-devops materializou), DEFER (o que foi conscientemente adiado, v1.64.0+) e RUN/OVERRIDE (log auditavel).
# Cada sub-campo tem escritor proprio (nenhum conflito); leitura no-op quando ausente. Resumo ancorado no Brain (P15); dado bruto do devops fica no App.
# v1.104.0+ — `target_files[].governed_by`: a task prescrevia edicao que o
# CHECKER do arquivo proibia.
#
# Medido: uma task instruia alterar um arquivo cujo proprio guardiao — um lint,
# um teste de arquitetura, um hook — recusa aquela forma de mudanca. O executor
# se recusou **por julgamento**, nao por mecanismo: ele leu os dois documentos e
# concluiu corretamente. Um executor menos atento teria (a) feito a edicao e
# quebrado o gate, ou (b) **ajustado o governo** para deixar a edicao passar —
# que e a saida pior, porque afrouxa a regra para caber a excecao.
#
# `governed_by` e preenchido por DESCOBERTA no tempo de spec: para cada arquivo
# alvo, qual mecanismo o governa (path do checker, nome da regra de lint, id do
# teste). Nao e uma lista a manter: e uma pergunta a fazer.
#
# Doutrina: **PARE E REPORTE, nunca ajuste o governo.** Quando a edicao
# prescrita contradiz o governo declarado, a saida e devolver ao spec — porque
# uma das duas coisas esta errada, e decidir qual **nao e da implementacao**.
#
# Finding: `target_file_edit_contradicts_its_governor` (`high`).

implementation_record:
  files_touched:                  # DIFF — escrito por impl-executor (passo 5); manifesto do que a task produziu/tocou
    - path: string                # relativo ao app
      change: created | modified | deleted
      kind: code | test | config | story | migration | other
  wiring_materialized:            # WIRING de producao — escrito por impl-devops (passo 11); subset DURAVEL do devops_execution_result transitorio
    - path: string                # {slug}-app/infra|.github/workflows|ops/...
      kind: iac_module | ci_workflow | cd_config | environment_config | container_build | runbook | dev_tooling
      gates_passed: string[]      # subset de [fmt, lint, validate, plan, policy_check, capability_probe]
                                  # (v1.83.0+) 6 itens x 5 degraus do ladder: o 10.1 funde fmt e lint.
                                  # `capability_probe` = 10.5, exercita a CAPACIDADE em ambiente efemero
                                  # (container sobe e responde healthcheck; `uses:` resolve contra a API do
                                  # provedor; bootstrap roda em diretorio limpo). NUNCA toca infra real.
                                  # Ambiente efemero indisponivel = ausente da lista com causa no evidence,
                                  # jamais presente por presuncao.
      secrets_referenced: string[] # NOMES apenas, NUNCA valores
      rollback_note: string | null
      runs_persisted_at: string | null  # {slug}-app/ops/validation-runs/{ts}/ (dado bruto no App, P15)
  deferred_work:                  # DEFER — trabalho conscientemente adiado durante wiring/execucao (v1.64.0+); IRMAO de wiring_materialized.
                                  # Escrito por impl-executor (hook-up/edge-case/integracao nao-critica) e por impl-devops (wiring de producao, subtipo wiring_deferred).
                                  # DEFER != blocked: a task NAO para — segue e fecha (pode ficar done/approved) carregando o adiamento EXPLICITO. O deferral e um registro, nao um status.
    - what: string                # o que foi adiado (o hook-up/edge-case/integracao/wiring nao-critico deixado para depois)
      why: string                 # racional do adiamento (por que era seguro adiar agora)
      suggested_trigger: string   # horizonte/condicao para retomar (ex: "proxima delivery", "quando volume > X", "ao ativar tenant Y")
      origin: string              # task/slice de origem do item (task-{id} | slice-{id}) — PROCEDENCIA
      owner: string               # v1.80.0+ — QUEM retoma. `origin` diz de ONDE veio, nunca QUEM leva
                                  #   adiante: o item aterrissava no roadmap sem responsavel. Formato:
                                  #   `lens-NN` | `delivery-{id}` | `gate:{arch|stack}` | `operador`.
                                  #   O `/status` §7.2 ja cobra DONO INEXISTENTE (detectavel por Glob) —
                                  #   divida atribuida a endereco vazio e divida sem dono, com aparencia
                                  #   de divida atribuida.
      contract_pinned: boolean    # true se algum contrato modelado (slice-spec / ADR / lente) exigia o item.
                                  #   Se true: NAO e elegivel a DEFER silencioso — a omissao vira o *_fidelity_gap correspondente (nunca deferred_work legitimo).
                                  #   Se false: DEFER legitimo — o impl-orchestrator propaga ao roadmap (Decisoes Pendentes / Horizonte Curto) no fecho da task.
  run_context:                    # o log operacional AUDITAVEL do run da task
    external_edit_warned: boolean # true se o executor/orchestrator detectou edicao externa concorrente durante o run
    overrides_operated_under:     # registro auditavel de operar sob override ativo (o finding de spec-review coberto)
      - finding_ref: string       # o finding cujo override cobriu a execucao
        expires_at: string        # o TTL do override no momento da execucao
        operated_at: string       # ISO-8601 de quando o executor rodou sob ele
---
```

> **Nota sobre o grafo.** Entradas de `brain_refs` (Secao "Corpo da Task" abaixo) sao convertidas pelo `brain-map` em edges tipados. `sources` registra spec e plano. `manual_edges` cobre relacoes nao derivaveis. `consumers` e back-filled.
>
> **`spec_anchors` -> covers/tested_by (v0.10.0+; +`acceptance_criteria`/`definition_of_done` em v1.97.0+).** Cada id em `spec_anchors.bdd_scenarios[]`, `spec_anchors.invariants[]`, `spec_anchors.slos[]`, `spec_anchors.acceptance_criteria[]` e `spec_anchors.definition_of_done[]` e materializado pelo brain-map como edge `covers` (task -> `slice-spec#{kind}-{id}`) com reverso `tested_by` (slice-spec -> task). Isso alimenta `index.yaml#edges_by_type.tested_by` para queries do tipo "qual task cobre esta invariante/SLO/cenario?". Ver `agents/transversal/brain-map.md#421-taskspec_anchorsinvariants-e-spec_anchorsslos-v0100`.

## Corpo da Task

```yaml
task:
  name: string                    # nome da task (imperativo: "Implementar...", "Criar...", "Testar...")
  description: string             # descricao do que fazer
  type: test | implementation | contract | spike | documentation | config
  scope: string                   # escopo (componente, servico, entidade, etc.)

  acceptance_criteria:
    - criterion: string           # criterio de aceitacao local
      test_mapping: string | null # teste que valida este criterio
      automatable: boolean        # se e automatizavel
      # v1.76.1+ — o campo que a regra 23 (v1.75.0) exige e que nunca existiu.
      # `tests_required` e booleano e nao distingue assercao de PRESENCA de assercao
      # de AUSENCIA, cuja forma degenerada — varrer um conjunto vazio — e verde por
      # construcao. Quando `absence`, `absence_guard` declara o que garante que HAVIA
      # algo a procurar (o alvo da varredura tem o mesmo tamanho da frase que ela
      # prova; varredura mais larga que a proposicao produz falso vermelho
      # probabilistico ou falso verde silencioso).
      assertion_kind: presence | absence | non_vacuity
      absence_guard: string | null  # obrigatorio quando assertion_kind: absence

  # (v1.139.0+) As cinco familias abaixo passam a ter LEITOR: o `slice_coverage`
  # do impl-plan conta `universe_size` (ids da spec) contra `covered_by_tasks`
  # (ids com aresta). Ate a v1.138.0 elas eram escritas e ninguem as somava —
  # e o resultado medido foi ZERO arestas `#ac-*` e `#dod-*` em tres grafos
  # reais de 7.099 / 3.952 / 4.138 arestas.
  spec_anchors:                   # ancoras para a spec (o que desta spec a task cobre)
    bdd_scenarios: string[]       # scenario_ids da slice-spec
    invariants: string[]          # invariant_ids da slice-spec
    slos: string[]                # slo_ids da slice-spec
    acceptance_criteria: string[] # v1.97.0+ — criterion_ids da slice-spec
    definition_of_done: string[]  # v1.97.0+ — ids de `definition_of_done[]` (v1.93.0)
    # As duas familias novas fecham o laco que a v1.93.0 abriu pela metade: ela
    # ensinou o ALVO a emitir `#ac-*`/`#dod-*` e nao deu ao PRODUTOR como
    # declarar que os cobre. Sem elas a aresta nao nascia `valid` nem `broken`:
    # ela SUMIA — a unica das possibilidades que nenhum detector alcanca — e o
    # contador `acceptance_criteria_covered` do `qa-report` media uma populacao
    # que o grafo nao conseguia representar (medido: 0 arestas `#ac-*` e
    # `#dod-*` em TRES grafos reais, de 7.099, 3.952 e 4.138 arestas).

  brain_refs:                     # referencias diretas ao Brain (para leitura aprofundada)
    - path: string                # path ancora para artefato do Brain
      what: string                # o que consultar

  # v1.80.0+ — TERRITORIO de escrita, declarado ANTES de escrever.
  # `implementation_record.files_touched[]` e o manifesto POS-FATO; estes sao a
  # INTENCAO. `depends_on` modela ORDEM, nao territorio: duas tasks independentes
  # na ordem podem colidir no mesmo substrato quando uma move responsabilidade do
  # teste para a producao. Interseccao de `writes_to[]` entre tasks marcadas como
  # paralelizaveis e aviso, nao erro — mas precisa ser VISIVEL.
  writes_to:                      # [] quando a task nao escreve (analise/documentacao)
    - path: string                # relativo ao app; glob permitido
      kind: production | test | config | infra
  # v1.119.0+ — MODALIDADE, e nao so o nome do recurso.
  #
  # A declaracao existia e **o mecanismo que a impunha nao**: ela precedeu a
  # imposicao por **3 fatias** e cobrou **26 testes em 3 pacotes**, com o
  # sintoma sempre longe da causa (um teste falhando num pacote por causa de
  # outro que rodou em paralelo).
  #
  # `uses` e `destroys` pedem serializacoes diferentes: dois `uses` podem
  # coexistir se o recurso for reentrante; um `destroys` **nunca** coexiste
  # com nada. Tratar os dois como um so ou serializa demais (e o ciclo fica
  # lento sem motivo) ou de menos (e o defeito volta, longe da causa).
  #
  # A imposicao vale CROSS-FATIA e **dentro do runner** — o caso medido
  # atravessava as duas fronteiras. `exclusive_resource_unenforced` (`high`)
  # quando a declaracao existe e nenhum mecanismo a impoe.
  exclusive_resources:            # v1.126.0+ — lista de MAPAS (a forma `string[]` legada
                                  #   continua valida e equivale a `{resource, mode: read_write}`)
    - resource: string            # porta, banco de fixture, arvore compartilhada de plantio
      mode: read | read_write
      # v1.126.0 — O RECURSO ERA EXCLUSIVO E O ESTADO DELE NAO ERA.
      #
      # A declaracao serializa a execucao — o que funciona e resolveu um
      # defeito real (execucao paralela derrubando o schema alheio). **O que
      # ela nao declarava e o ESTADO em que o recurso precisa estar**, e isso
      # produz uma classe de acoplamento invisivel entre tasks.
      #
      # Medido: um teste gravou num agregado particionado **sem provisionar a
      # particao daquele periodo**. A linha caiu na particao padrao —
      # comportamento correto e declarado. **A partir dai, nenhuma outra task
      # consegue provisionar aquele periodo**, porque o SGBD recusa criar a
      # particao enquanto houver linha que a violaria. O erro apareceu numa
      # task **tres tasks depois**, escrita por outro contexto, que nao tinha
      # como saber.
      #
      # *Duas tasks que nunca rodam ao mesmo tempo ainda assim se acoplam
      # atraves do que uma deixa para tras.*
      #
      # Com `leaves_state` preenchido, o `/task` AVISA quando a task B declara
      # `requires_state` incompativel com o `leaves_state` da task A — que e
      # exatamente o caso medido, e ele e **detectavel por comparacao de
      # strings**.
      requires_state: string | null   # o estado que o recurso precisa ter ANTES
      leaves_state: string | null     # o estado em que esta task o DEIXA
      cleanup: none | truncate | drop_schema | custom | null
                                  #   Sem isto, o harness planta fixtures na arvore compartilhada e depois
                                  #   afirma que a arvore esta limpa, e o plano promete um paralelismo que
                                  #   a execucao nao suporta — sem que nada declare a serialidade.

  # v1.119.0+ — o territorio que esta task RECONCILIA, e nao possui.
  #
  # Medido: a ausencia deste campo **PAROU uma task**, com commit de parada
  # registrado — **66 testes em 8 arquivos** fora do `writes_to[]`. A task
  # estava certa: ela reconciliava um contrato que atravessava oito modulos, e
  # tocar os oito era exatamente o trabalho. Sem o campo, **toda reconciliacao
  # legitima parece violacao de escopo**, e o unico jeito de prosseguir e
  # inflar o `writes_to[]` — que apaga a distincao que ele existe para fazer.
  #
  # `writes_to[]` e territorio PROPRIO (a task decide o conteudo);
  # `reconciles[]` e territorio ALHEIO tocado para manter coerencia (a task
  # segue uma decisao tomada noutro lugar). Serializacao vale para os dois;
  # revisao de escopo, so para o primeiro.
  reconciles:
    - path: string
      because: string             # a decisao/contrato que obriga o toque
      owner_task: string | null   # a task dona daquele territorio, quando existe

  dependencies:
    upstream_tasks: string[]      # task-{id} que devem estar prontas antes
    contracts_needed: string[]    # contratos que devem existir antes
    external: string[]            # dependencias externas
    # v1.116.0+ — a DECISAO de que esta task depende.
    #
    # `dependencies` conhecia task e artefato, e nao conhecia **decisao**.
    # Medido: uma task foi planejada sobre um ADR local que **outra task ja
    # havia refutado** — e nada avisou, porque as duas eram independentes na
    # ordem e nao compartilhavam territorio. A dependencia real nao era de
    # sequencia nem de arquivo: era de **premissa**.
    #
    # LEITOR: `impl-orchestrator` (antes do despacho) e `impl-reviewer`
    # (`task_depends_on_refuted_decision`, `high`). Um ADR com
    # `status: refuted` aqui listado **bloqueia**, e o desbloqueio e humano:
    # ou a task muda de premissa, ou a refutacao e revista.
    decisions: string[]           # ancoras de ADR (global ou local) que esta task PRESSUPOE

  ai_agent_contract:              # preenchido quando executor_type: ai_agent
    environment: string | null    # ambiente reproduzivel
    max_attempts: integer | null  # tentativas maximas antes de escalar
    degradation_policy: string | null  # o que fazer se o agente nao conseguir
    validation_command: string | null  # comando para validar resultado

  design_system:                  # preenchido quando task toca frontend
    sub_system: marketing | interface | mobile | null
    tokens_ref: string | null     # referencia aos tokens
    component_hierarchy_level: primitive | composed | template | page | null
    storybook_first: boolean      # se deve criar storybook antes

  stochastic_boundary:            # preenchido quando task toca IA/LLM
    has_stochastic_component: boolean
    stochastic_spec_ref: string | null  # v1.155.0+: ANCORA da secao "Fronteira Estocastica"
                                        #   da slice-spec (forma canonica: contrato-de-secao);
                                        #   path de artefato autonomo so no caso P17 (fronteira
                                        #   fragmentada como conjunto coeso)
    eval_suite_ref: string | null # referencia a suite de evals
    golden_dataset_ref: string | null  # referencia ao golden dataset
    guardrails: string[]          # guardrails de runtime
    degradation_plan: string | null  # plano de degradacao

  # Flags TDD + EDD (v1.21.0+) — herdados de slice-spec, propagados pelo sdd-planner
  tests_required: true | false    # default herdado: true se ha codigo deterministico
  evaluation_required: true | false  # default herdado: true se task toca componente estocastico

  # Quando evaluation_required: true — campos derivados do evaluation_outline da spec
  eval_task_details:              # null quando evaluation_required: false
    eval_dimensions:              # subset de [trajectory, tool_call, final_output, operational]
      - string
    golden_categories:            # subset de [happy_path, edge_cases, adversarial, regression, multi_turn]
      - string
    judge_strategy: single_judge | multi_judge_majority | calibrated_against_humans
    candidate_models:             # opcional v1.59.0+ — modelos-candidatos p/ Model benchmark sweep (impl-eval-executor §12.6). Fornecidos pelo OPERADOR (P1).
      - { model: string, provider: string }   # ex: { model: claude-fable-5, provider: anthropic }
    pass_thresholds:
      regression_rate_max: float
      cost_per_eval_max_usd: float
      p95_latency_max_ms: integer
      adversarial_pass_rate_min: float
    eval_budget_per_run_usd: float | null  # lido de metadata.yaml#quality_thresholds.eval_budget
    architectural_pattern: react | plan_and_execute | self_refine | reflexion | multi_agent | tool_heavy | null

  # Quando tests_required: true E task chama componente estocastico — herdado do mock_outline
  mock_task_details:              # null quando nao aplicavel
    strategy: record_replay | deterministic_seed | mock_models | hybrid
    components_to_mock:
      - component_id: string
        what: string
    coverage_min: float

  # Flag DevOps (v1.44.0+) — herdado de slice-spec (devops_outline), propagado pelo sdd-planner
  devops_required: true | false   # default: false. true quando a task materializa artefato de entrega
                                  # (IaC, pipeline, config de ambiente, runbook) — roteia para impl-devops

  # Quando devops_required: true — campos derivados do devops_outline da spec
  devops_task_details:            # null quando devops_required: false
    target_domains:               # subset dos 12 DevOps Delivery Domains (domain_id canonicos)
      - string
    artifact_kinds:               # subset de [iac_module, ci_workflow, cd_config, environment_config, container_build, runbook, dev_tooling, falsification_harness]
      - string
    platform_archetype: cloud_primitives | managed_paas | hybrid | container_platform
    environments_in_scope:        # subset de [dev, staging, prod, ephemeral]
      - string
    verification_gates:           # subset de [fmt, lint, validate, plan, dry_run, policy_check] — o ladder nao-destrutivo
      - string
    rollback_note: string         # como reverter o que esta task materializa (obrigatorio)

  # Frontend Profile (v1.51.0+) — derivado de slice-spec#frontend_profile, propagado pelo sdd-planner
  frontend_task_details:          # null quando a task nao toca superficie frontend com motion/graphics/responsividade
    motion_class: none | micro | narrative | immersive
    graphics_class: dom_css | canvas_2d | webgl_shader | scene_3d
    smooth_scroll: true | false | null
    tiers_in_scope:               # subset de [wide, medium, compact] tocados por esta task
      - string
    protocol_refs:                # protocolos de implementacao a carregar (derivado das classes acima)
      - string                    # ex: animation-implementation-protocol, shader-implementation-protocol
    stack_adr_ref: string | null  # ADR de Stack Gate que congelou a rendering-tech/motion lib (lens-07 Fase 2)

  # Content Profile (v1.54.0+) — derivado de slice-spec#content_profile, propagado pelo sdd-planner
  content_task_details:           # null quando a task nao materializa conteudo escrito
    pieces_in_scope:              # subset de content_profile.pieces[].piece_id tocados por esta task
      - string
    families:                     # subset de [transactional_ux, model_facing, schema_as_content, legal_institutional, support_help, project_specific]
      - string
    substance_sources:            # ancoras da substancia que a autoria consome (graph-first)
      - string                    # ex: core/product-defense/02-copy-foundations.md, core/harness/agents/{id}/_harness.md
    protocol_ref: string          # sempre content-writing-protocol (o protocolo de autoria)
    human_gate_required: boolean  # true quando alguma peca e legal_institutional — texto legal exige aprovacao humana + disclaimer
```

## Definition of Done Derivado

```yaml
dod:
  universal:                      # toda task
    - "Testes derivados da spec passam"
    - "Spec atualizada se algo mudou"
    - "ADRs locais escritos e linkados aos globais"
    - "Telemetria conforme Lente 17 com SLOs da Lente 2"
    - "Plano de rollback conforme Lente 25"
    - "Rastreabilidade de cenarios BDD da Lente 4"
  conditional:                    # ativados por contexto
    pii_touched: boolean          # ativa Lente 28
    non_instant_release: boolean  # ativa janela de coexistencia Lente 25
    stochastic_component: boolean # exige evals, golden dataset, guardrails, degradacao
    cross_subsystem_change: boolean  # exige politica de fluxo e testes de contrato
    # v1.21.0+ DoD itens condicionais
    evaluation_required: boolean  # exige passagem da eval suite (regression_rate < threshold, cost < ceiling, p95 < SLO, adversarial_pass_rate >= seguranca)
    tests_required: boolean       # exige testes TDD passando (cobertura + assertions)
    hybrid_component: boolean     # exige TDD primeiro, EDD depois (sequencial via impl-orchestrator)
    # v1.44.0+ DoD item condicional
    devops_required: boolean      # exige validation-gate ladder verde (fmt/lint -> validate -> plan/dry-run -> policy) + zero segredo literal + rollback_note presente; NUNCA apply em infra real
    # v1.145.0+ — o item condicional de ALCANCABILIDADE.
    port_adapter_materialized: boolean  # a task materializa adapter atras de port -> exige o bloco `runtime_reachability` abaixo

# v1.145.0+ — o irmao de RUNTIME do PRODUCER_BEFORE_CONSUMER.
#
# Obrigatorio (nao-null) quando `dod.conditional.port_adapter_materialized: true`.
#
# Um port SEM adapter falha alto: a composicao quebra, o container reclama.
# Um port COM adapter que ninguem injeta **nao falha em lugar nenhum** — ele
# nunca e chamado, e a suite fica VERDE porque exercita o adapter diretamente.
# E o DoD nao perguntava: `launch_dod_incomplete` conta tasks `done` e nao conta
# composicao. Nos tres casos medidos, o proprio codigo declarava a lacuna num
# comentario honesto, e em nenhum o comentario virou sinal.
#
# **O sinal correto e ALCANCABILIDADE a partir de raiz de execucao**, e nao
# composicao nem contagem de chamadores: uma cura que olhasse so composicao
# pegaria um caso e deixaria o outro passar; uma que contasse so chamadores
# faria o inverso.
runtime_reachability:             # null quando port_adapter_materialized: false
  injected_at: string | null      # onde o adapter e composto (modulo, container, factory)
  reachable_from: [string]        # os entrypoints REAIS de onde ele e atingivel (controller, cron, consumidor de fila, handler)
  reachability_command: string    # o comando que produziu a lista — RE-EXECUTAVEL
  not_reachable_reason: string | null
                                  # obrigatorio quando `reachable_from` e [] — a diferenca entre
                                  # "ainda nao ligado" (atras de flag desligada, por desenho) e
                                  # "esquecido" e a razao, e ela precisa estar ESCRITA
```

---

## Regras de Validacao

1. `spec_ref` e obrigatorio — task sem ancora na spec nao existe.
2. `spec_anchors` deve referenciar ao menos um cenario BDD ou invariante.

   > **`covers[].heading_on_disk` e DERIVADO, nunca transcrito (v1.97.0+).** O campo transcreve o heading do alvo para poupar quem le de reabri-lo — e ele envelhece **sem sinal**: o slug continua batendo (a ancora fica `valid`), entao nada acende, mesmo com a transcricao errada e marcada `verified: true`. Medido: 3 instancias numa unica fatia, a mais clara transcrevendo um titulo que o disco nao tem. **Quem confia nele e exatamente quem nao vai perceber.** Ou se deriva o valor na leitura, ou se compara no `check` — e uma comparacao de string sobre dois dados que o rebuild ja tem em memoria.

   > **O prefixo e derivado do CAMPO, e aplicado uma vez so (v1.97.0+).** Um id dentro de `slos[]` e um SLO, tenha ele o prefixo que tiver: `LD-6` e `SLO-LD-6` produzem a MESMA ancora (`#slo-ld-6`). Ate a v1.96.0 as duas metades discordavam — o escritor prefixava incondicionalmente e o indexador exigia que o id se auto-identificasse —, e a divergencia custou **9 das 24 ancoras quebradas** de um projeto medido: os SLOs existiam, estavam declarados e eram consumidos; o que nao existia era a aresta. Pior, o plugin **punia a convencao mais limpa**, porque escrever `id: "SLO-LD-6"` dentro de um bloco `slos[]` e redundante. A derivacao agora vive num lugar so (`anchor_id_for`), o que impede as duas metades de voltarem a divergir.
3. Tasks sem `acceptance_criteria` sao condicao de bloqueio.
4. Tasks do tipo `spike` terminam em ADR, nunca em codigo mergeado.
5. Quando `executor_type: ai_agent`, campos `ai_agent_contract` sao obrigatorios.
6. Quando `stochastic_boundary.has_stochastic_component: true`, evals e golden dataset sao obrigatorios.
7. Quando `design_system.storybook_first: true`, storybook deve ser criado antes do componente de pagina. **(v1.49.0+)** Quando o ADR de design tooling do Stack Gate registra `storybook: adopted`, a story e **co-produzida com cada componente** pelo `impl-executor` (story-per-component, §2.5) — `storybook_first` governa a **ordenacao** (componente antes de pagina), nao a existencia da story. Sem campo novo: o roteamento e dirigido pelo ADR + superficie tocada (mesmo padrao de security/data-vision).
8. Tasks devem ser pequenas o suficiente para falhar barato.
9. **Evidence graph_snapshot obrigatorio (P16, v1.2.0+).** Toda task gravada DEVE declarar `evidence.graph_snapshot.run_id` apontando para o `run_id` de `_graph/index.yaml` consultado pela skill produtora antes do write. `consulted_at` deve refletir o momento da consulta. `stale_at_read: true` quando o usuario optou prosseguir apos `/brain-map check` reportar diff. Task sem `evidence.graph_snapshot.run_id` e bloqueada pelo impl-reviewer (categoria `graph_evidence_missing`, severidade `critical`); com `stale_at_read: true` recebe finding `produced_against_stale_snapshot` (severidade `high`, nao bloqueante — auditavel).
10. **Flags de estrategia de validacao obrigatorios (v1.21.0+, estendido v1.44.0+ e v1.51.0+).** Toda task declara `tests_required`, `evaluation_required` e (v1.44.0+) `devops_required` (bool). Devem ser **subset** dos flags da slice-spec ancorada — task nao pode declarar um flag `true` se a spec declarou `false` (e vice-versa). Os **tres** `false` simultaneamente e bloqueio (`task_without_validation_strategy`, severidade `critical`) excecao apenas para tasks `type: documentation` ou `type: config`. Uma task com `devops_required: true` e `verification_gates[]` nao-vazio conta como estrategia de validacao valida (o validation-gate ladder e o analogo do TDD para artefatos de entrega). **Excecao paralela (v1.51.0+): uma task com `frontend_task_details` presente cujos criterios de aceite ancoram fidelidade de art-direction/responsividade conta como estrategia de validacao valida** — o contrato de fidelidade (`art_direction_fidelity_gap`, `responsive_fidelity_gap`, `frontend_nfr_fidelity_gap` verificados pelo `impl-reviewer`) e o analogo do TDD para superficie visual. Mesma redacao da excecao da regra 11 da slice-spec.
11. **`eval_task_details` obrigatorio quando `evaluation_required: true` (v1.21.0+).** Campos derivados de `slice-spec#evaluation_outline`. Ausencia = bloqueio. `impl-orchestrator` aciona `impl-eval-executor` apenas quando este campo esta preenchido. **`candidate_models[]` (v1.59.0+) e opcional** — quando o operador declara candidatos, o `impl-eval-executor` roda o Model benchmark sweep (§12.6) e anexa a decisao ao `model-playbook` (`schemas/quality/model-selection-playbook-schema.md`); candidatos sao do operador (P1), nunca inventados. Ausencia = sem sweep (comportamento default).
12. **Sequencia TDD -> EDD em tasks hibridas (v1.21.0+).** Quando ambos `tests_required: true` e `evaluation_required: true`, `impl-orchestrator` aciona `impl-executor` (TDD) primeiro, depois `impl-eval-executor` (EDD). Inversao silenciosa = finding `tdd_edd_sequence_violation` (severidade `high`).
13. **`devops_task_details` obrigatorio quando `devops_required: true` (v1.44.0+).** Campos derivados de `slice-spec#devops_outline` (`target_domains`, `artifact_kinds`, `platform_archetype`, `environments_in_scope`, `verification_gates`, `rollback_note`). Ausencia = bloqueio. `impl-orchestrator` aciona `impl-devops` apenas quando este campo esta preenchido. `rollback_note` vazio = bloqueio (todo artefato de entrega tem caminho de volta declarado).
14. **Sequencia TDD -> EDD -> DevOps em tasks multi-estrategia (v1.44.0+).** Quando `devops_required: true` coexiste com `tests_required` e/ou `evaluation_required`, `impl-orchestrator` aciona **DevOps por ultimo** (`impl-executor` TDD -> `impl-eval-executor` EDD -> `impl-devops`), pois o pipeline materializado wire os testes/evals que precisam existir antes. Inversao silenciosa = finding `delivery_sequence_violation` (severidade `high`).
15. **`frontend_task_details` obrigatorio quando o perfil frontend se aplica (v1.51.0+).** Quando a slice-spec ancorada declara `frontend_profile` nao-null e a task toca a superficie frontend correspondente, `frontend_task_details` deve estar preenchido (derivado do perfil da spec). Ausencia = finding `frontend_task_details_missing` (severidade `high`). Quando `motion_class` in `[narrative, immersive]` OU `graphics_class` in `[canvas_2d, webgl_shader, scene_3d]`, `protocol_refs[]` deve incluir `animation-implementation-protocol` (motion) e/ou `shader-implementation-protocol` (graphics) — o `impl-orchestrator` roteia o `impl-frontend`/`impl-executor` a carregar esses protocolos, resolvendo a lib congelada no `stack_adr_ref` via Context7. Perfil sem `protocol_refs` quando as classes exigem = finding `frontend_protocol_ref_missing` (severidade `medium`).
16. **`content_task_details` obrigatorio quando a task materializa conteudo escrito (v1.54.0+).** Quando a slice-spec ancorada declara `content_profile` nao-null e a task materializa peca de conteudo correspondente, `content_task_details` deve estar preenchido (derivado do profile da spec). Ausencia = finding `content_task_details_missing` (severidade `high`). Quando declarado: `pieces_in_scope[]` nao-vazio e subset de `content_profile.pieces[].piece_id`; `families[]` espelha as familias dessas pecas; `protocol_ref: content-writing-protocol`. Quando `human_gate_required: true` (alguma peca `legal_institutional`), o DoD da task carrega aprovacao humana explicita do texto legal + disclaimer de que nao e aconselhamento juridico — ausencia = bloqueio (P1). Pecas de familia `model_facing` que o `impl-eval-executor` materializa (goldens, rubricas, simuladores) permanecem sob `eval_task_details` para estrutura/execucao — `content_task_details` cobre a autoria do texto delas, nao as re-decide.
17. **Ciclo de vida canonico do status (v1.58.0+).** A task transita `pending -> in_progress -> done`, com escritor canonico unico: o `impl-orchestrator`. Ao despachar a task, grava `status: in_progress`; ao concluir com DoD atendido **e** veredito de impl-review `aprovado`, grava `status: done` (o terminal que o `brain-map` conta em `deliveries_implemented`). `review`/`approved` sao rotulos intermediarios opcionais (nao obrigatorios no fluxo automatico). Qualquer parada nao-terminal grava `status: blocked` **com `blocked_reason` preenchido e persistido no task file** — os estados antes efemeros (`eval_failed`, `devops_validation_failed`, `stack_undecided`, `lens_level_divergence`, `bug_critical_subsystem`) sao agora valores de `blocked_reason`, nunca strings soltas de report. Task `blocked` sem `blocked_reason` = finding `blocked_without_reason` (severidade `high`) no impl-reviewer.
18. **Evidencia de validacao para tasks deterministicas (v1.58.0+).** Quando `tests_required: true`, uma task so vira `done` com `validation_evidence.result: passed` preenchido pelo `impl-executor` (passo 5): o executor roda o `ai_agent_contract.validation_command` (fallback: o comando de teste/build da stack conforme ADR), captura o resultado, e persiste `command`/`ran_at`/`result`/`attempts`/`summary`. Falha repetida ate `ai_agent_contract.max_attempts` aciona a `degradation_policy` (rollback -> `status: blocked` + `blocked_reason`; ou parada com human-gate). Ate v1.57.0 o TDD nao registrava resultado em lugar nenhum (o EDD ja persistia `evals/runs/`); esta evidencia e a fonte canonica que o `impl-reviewer` le no nivel "Contra Spec de Comportamento" (antes documental, sem fonte). Task `done` com `tests_required: true` e sem `validation_evidence.result: passed` = finding `validation_evidence_missing` (severidade `high`).
19. **`implementation_record` (v1.61.0+) — registro por task de diff/wiring/run (aditivo/opcional).** Cada sub-campo tem escritor proprio, sem conflito: o `impl-executor` (passo 5) grava `files_touched[]` (o manifesto do que a task materializou) + `run_context` (`external_edit_warned` quando detecta edicao concorrente; `overrides_operated_under[]` quando roda sob override ativo — o registro **auditavel** que a doutrina do executor prometia sem lastro ate v1.60.0); o `impl-devops` (passo 11) grava `wiring_materialized[]` (o subset **duravel** do `devops_execution_result` transitorio — o que foi wirado em producao, com `gates_passed`/`secrets_referenced`-nomes/`rollback_note`). **(v1.83.0+)** `gates_passed` admite `capability_probe` (degrau 10.5): existir bem-formado nao e funcionar — um container que passa em `--check` pode nao subir, e um `uses:` sintaticamente valido pode apontar para o que nao existe. O degrau roda **so** em ambiente efemero/local; indisponibilidade do ambiente sai da lista **com causa declarada**, nunca entra como verde. Campos null-ate-executar; leitura no-op quando ausente. `secrets_referenced` carrega NOMES, nunca valores (segredo literal = bloqueio, mesma regra do impl-devops). Resumo ancorado no Brain (P15) — o dado bruto do devops fica no App (`ops/validation-runs/`). Consumido por `gap-radar` (`brain_code_alignment`), `/readiness launch` e `/status`.
20. **`implementation_record.deferred_work[]` (v1.64.0+) — DEFER como conceito rastreado, sem novo status.** Um item conscientemente adiado durante o wiring/execucao (hook-up/edge-case/integracao/wiring de producao **nao-critico**) e registrado aqui pelo `impl-executor` (passo 5) e/ou `impl-devops` (subtipo `wiring_deferred`, passo 11) — **irmao de `wiring_materialized[]`**. Contrato do DEFER: (a) o `status` da task permanece **inalterado** — NAO existe `status: deferred`; a task pode ficar `done`/`approved` **carregando** `deferred_work[]`, porque o adiamento e um registro explicito, nao um estado (distinto de `blocked`, que PARA a task com `blocked_reason`); (b) so trabalho **`contract_pinned: false`** e elegivel — item que algum contrato modelado (slice-spec/ADR/lente) exigia NAO e DEFER legitimo, a omissao vira o `*_fidelity_gap` correspondente; (c) no fecho da task o `impl-orchestrator` propaga cada `deferred_work[]` legitimo ao `{brain}/roadmap/roadmap.md` (Decisoes Pendentes / Horizonte Curto) com `origin` (task/slice) — ponte impl->roadmap, espelhando o `continue_and_defer` do `evolving-router`. Deixar um item incompleto vs a slice **sem** cobri-lo por `*_fidelity_gap` **nem** declara-lo em `deferred_work[]` = DEFER silencioso, detectado pelo `impl-reviewer` como `deferred_without_registration` (severidade `high`, requer ack — `schemas/quality/impl-review-report-schema.md`).
21. **Vocabulario de prova (v1.75.0+) — o instrumento viaja com o numero.** Quatro blocos aditivos, todos `null`-ate-executar, cada um com **leitor nomeado** (campo sem leitor nao entra no schema — a mesma regra que impede contrato declarado numa ponta e nao cabeado na outra):
    - **`measured_claims[]`** (leitor: `impl-orchestrator` no fecho, `impl-reviewer`). Todo numero que a task **afirma** carrega `instrument` (o comando literal), `value`, `unit`, `measured_at` e, quando aplicavel, `expires_when`/`derived_from`. Sem o instrumento, o numero viaja com autoridade de fato canonico e o comando que o produziu fica para tras — e numeros **envelhecem dentro do proprio ciclo**, frequentemente por tasks da mesma fatia. O executor **re-executa** o instrumento no fechamento (uma vez por task); copiar numero de run anterior e o defeito. Numero sem unidade declarada e ambiguidade silenciosa: quando uma tabela mistura colunas de unidades diferentes, **isso e o achado**. Finding: `measured_claim_without_instrument`.
    - **`dod_evidence[]`** (leitor: `impl-orchestrator`, que **bloqueia `done`** sem ela; `impl-reviewer`). **v1.124.0+ — o `_core/INSTRUMENT_CONTRACT.md` passa a governar o item.** A **proibicao sintatica** de `<cmd> || echo '<literal-do-predicate>'` sai de aviso e vira **recusa no ato da escrita**, com o mesmo peso do `red_proven` — a cura anterior era uma varredura de migracao, **retroativa por desenho**, e o padrao continuava aceito no momento em que era criado. Medido: 7 instrumentos reais, **6 numa unica fatia**, e **6 de 6 ecoando exatamente a palavra que o proprio `predicate` procurava** — nao e um instrumento defeituoso, *e a forma como uma fatia inteira escreveu os seus negativos*, com o bug-log registrando **um**. Junto vem `reproducible`, `range_from` (obrigatorio sob `git diff` sem range), `instrument_as_run`, `exit_code_semantics` (tres estados: achou / nao achou / **erro**), `scope_declared`/`scope_measured`, `scan_surface`, `unit_of_measure`, `excludes_self`, `empty_extraction_guard`, `discriminator_counter_test` e `executions[]` **liberado de `differential`**. Findings: `instrument_without_window` (`high`), `instrument_as_run_divergent` (`medium`), `scope_declared_exceeds_measured` (`high`), `discriminator_counter_test_missing` (`medium`). Cada item de DoD declara `attestation_kind` e, quando mecanico, o `predicate` — **a condicao decidivel sobre a saida**. Escrever o predicate e o teste: se nao existe predicate que torne o comando decidivel, o comando nao serve como verificacao, e tentar escreve-lo revela isso. Para todo artefato que a task declara entregar, a atestacao minima e `mechanical_existence` (`test -e`) — fechar por julgamento omite nao so o artefato, mas **a medicao que teria encontrado a omissao**. Findings: `dod_attestation_missing`, `dod_item_unverifiable`.
    - **`red_proven`** (leitor: `impl-reviewer`). O ciclo TDD tem tres passos e o registro guardava dois: exigia-se que o RED **existisse**, nunca que ele **provasse**. Um teste nunca visto falhar e indistinguivel de um teste que **nao pode** falhar, e o RED vacuo e mais facil de escrever porque nao exige entender o mecanismo. `failure_output` guarda a saida **literal** do teste falhando. `red_modality: pipeline_rejection` cobre a fatia cujo produto **e** a verificacao — ali o RED e o proprio mecanismo reprovando, e vale a regra: **nenhum criterio de aceite e satisfeito pelo mecanismo que a propria fatia constroi**. Finding: `red_never_seen_failing`.
    - **`precommitment`** (leitor: `impl-executor` no sub-passo 5.0; `impl-reviewer`). Escrito **antes** da medicao, nomeia (a) o que o resultado esperado significaria, (b) o que um verde **precoce** significaria — que e resultado **invalido**, nunca sucesso, e que a acao correta e **parar**, jamais ajustar a assercao —, (c) a saida que alguem razoavel vai propor para nao parar, e (d) por que essa saida e o defeito. Escrito depois da medicao, vale como racionalizacao do que ja se decidiu; escrito antes, e o unico mecanismo que se provou eficaz contra o impulso de prosseguir. Obrigatorio quando o instrumento da task **pode nascer verde**.
22. **`skipped` nunca conta como verde (v1.75.0+).** `validation_evidence` passa a carregar **tres** colunas (`passed`/`failed`/`skipped`) e `skipped_detail`. Um teste que nao rodou nao e um teste que passou — e na maioria dos runners skip e pass compartilham o mesmo exit code, o que permite a um tier inteiro **nunca executar** enquanto o agregado soma verde. Regra: tier declarado obrigatorio com **100% skip** conta como `failed` para efeito de DoD. Finding: `skip_counted_as_pass`.
23. **`assertion_kind` em criterio de aceite (v1.75.0+).** `tests_required` e booleano e nao distingue **asserção de presenca** de **asserção de ausencia**, cuja forma degenerada — varrer um conjunto vazio — e verde por construcao. Cada criterio de aceite declara `assertion_kind: presence | absence | non_vacuity`; quando `absence`, declara tambem **o que garante que havia algo a procurar** (o alvo da varredura tem o mesmo tamanho da frase que ela prova; varredura mais larga que a proposicao produz falso vermelho probabilistico ou falso verde silencioso).
24. **Status derivado por fecho transitivo — EXIBIDO, nunca gravado (v1.79.0+).** `status` e local a task e a regra 17 fixa o `impl-orchestrator` como **escritor unico**. Mas `dependencies.upstream_tasks[]` existe desde sempre e **nenhuma regra o consultava**: uma task `pending` cujo upstream esta `blocked` exibe-se como se estivesse pronta para despacho — afirma prontidao falsa exatamente quando a verdade importa (na hora de escolher a proxima task).

    **Regra.** Toda superficie que EXIBE status (`/status`, `impl-orchestrator` ao listar candidatas, relatorios) computa o fecho transitivo de `upstream_tasks[]` e apresenta **`blocked_upstream (derivado)`** quando alguma ancestral esta `blocked`. **O campo `status` no arquivo NAO muda** — gravar o derivado quebraria o escritor unico da regra 17 e criaria duas fontes para o mesmo fato, que e o defeito que a regra 17 existe para impedir.

    Distincao que a exibicao preserva: `blocked` e uma parada **desta** task, com `blocked_reason` proprio; `blocked_upstream` e consequencia de outra. Confundi-las esconde onde o problema esta.
25. **Higiene de retomada — o disco e a autoridade (v1.79.0+).** Nao existe estado entre `in_progress` e `done`, e `validation_evidence`/`implementation_record` sao gravados **so no fim** do fluxo do executor. Uma task interrompida entre a escrita do codigo e o registro da evidencia fica `in_progress` com **arquivos do app ja modificados e zero rastro no Brain**.

    **Regra.** Ao abrir uma task que ja esta `in_progress`, o executor **mede o disco antes de decidir** — `implementation_record.files_touched[]` declarado (se houver) confrontado com o working tree — e registra `implementation_record.partial_state` com o que encontrou, **antes** de continuar ou refazer. Relatorio de agente nao e fonte confiavel de progresso: apos falha, o disco e a autoridade. Refazer sobre trabalho existente sem medir pode **sobrescrever trabalho bom**.
26. **Territorio de escrita declarado ANTES de escrever (v1.80.0+).** `writes_to[]` e a INTENCAO; `implementation_record.files_touched[]` e o manifesto POS-FATO. `dependencies` modela **ordem**, nunca **territorio**: duas tasks independentes na ordem colidem no mesmo substrato quando uma move responsabilidade do teste para a producao. O `impl-orchestrator` **serializa** tasks paralelizaveis cujo `writes_to[]` se intersecta ou que compartilhem `exclusive_resources[]` — o harness que planta fixture em arvore compartilhada e depois afirma que a arvore esta limpa e o caso canonico. **(v1.157.0+) Os dois lados sao enfim COMPARADOS:** o motor emite `files_touched_outside_writes_to` (aritmetica, arquivo nomeado, prefixo de App normalizado), `writes_to_untouched` (info) e `territory_realized_gap` (contra o `territory_map` aprovado — o gate da v1.153.0 media intencao; este mede realizacao); o `impl-reviewer` §3.28 faz o julgamento (os tres findings do enum, indispraveis ate aqui por populacao vazia). Populacao: tasks com AMBOS os lados declarados — legado sem manifesto e divida listada.
27. **Falha classificada, e culpa medida contra baseline (v1.80.0+).** `validation_evidence.failure_classification` distingue `environment` de `pre_existing` de `code_violation`, e **exit 127 nunca e violacao de codigo**: sem a classe, falta de setup se disfarca de impossibilidade e o retry contratado queima tentativas contra um problema que nenhuma tentativa resolve. `baseline_measured_at` e obrigatorio para comando de repo inteiro — imputar a esta fatia um erro que ja existia e falso positivo caro, e nada exigia medir o ANTES.
28. **`deferred_work[].owner` obrigatorio (v1.80.0+).** `origin` e PROCEDENCIA (de onde veio); `owner` e QUEM retoma. Ate a v1.79.0 o item aterrissava no roadmap **sem responsavel** — o mesmo defeito que a v1.70.0 fechou nas obrigacoes de compliance com dono downstream obrigatorio. O `/status` §7.2 ja cobra dono **inexistente** (detectavel por `Glob`): divida atribuida a endereco vazio e divida sem dono com aparencia de divida atribuida.

29. **Dois terminais, nao um (v1.92.0+).** `done` afirma que o trabalho foi feito; **`superseded` afirma que ele nao deve ser feito**. Antes existia so o primeiro, e a task cujo trabalho deixou de ser necessario — fatia rescoped, irma que a absorveu, premissa que caiu — nao tinha para onde ir: ficava `blocked` indefinidamente, e `blocked` significa *"parou e precisa de acao"*, o oposto exato do que aconteceu. **A consequencia nao era so semantica:** a delivery inteira ficava eternamente nao-implementada por causa de uma task que ninguem deveria retomar, e `deliveries_implemented` mentia para baixo sem que nada apontasse a causa. `superseded` exige `superseded_by` (o ponteiro para o que a tornou desnecessaria) — sem ele o status vira lixeira: a task some da contagem e leva junto a razao de ter existido. Task `superseded` sem `superseded_by` = finding `superseded_without_pointer` (severidade `high`). **As duas metades sao da mesma release:** o enum aqui e `TERMINAL_TASK_STATUS` em `hooks/brain_rebuild.py` — enum admitido num lado e ignorado no outro e o defeito que a disciplina deste trem existe para impedir.

30. **A saida do bloqueio exige tanto quanto a entrada (v1.92.0+).** A entrada em `blocked` exige `blocked_reason` desde a v1.58.0; **a saida nao exigia nada**. Uma task voltava a `in_progress` e o registro ficava idêntico ao de uma task que nunca bloqueou. **Retomar e o ato que mais precisa de justificativa**, porque alguem julgou que a causa da parada deixou de valer — e e esse julgamento que a proxima pessoa precisa auditar quando o mesmo bloqueio voltar. `unblocked_at` + `unblocked_by[]` registram QUANDO e O QUE resolveu, com `evidence` que **sustenta** a resolucao em vez de afirma-la. Transicao para fora de `blocked` sem `unblocked_by[]` = `unblocked_without_evidence` (severidade `high`).

31. **`history[]` preserva o episodio sem criar segunda fonte (v1.92.0+).** A regra 17 fixa `status` como campo unico com escritor unico, e esta certa. Mas ela produzia um efeito colateral nao intencionado: ao sair de `blocked`, o escritor **precisa** limpar `blocked_reason` (senao o par status/razao mente), e **a limpeza apaga o episodio** — ficavam tres ponteiros pendurados no nada: por que parou, quanto tempo ficou parada, o que resolveu. `history[]` e **append-only** e **nunca e lido para decidir o estado atual**: o estado atual continua sendo, e so, o campo `status`. E o que torna respondivel a pergunta que nenhum registro respondia — *"quantas vezes esta fatia parou pelo mesmo motivo?"*.

32. **Injecao registrada, e provada que ATERRISSOU (v1.92.0+).** Injetar defeito e o unico jeito de distinguir *"a verificacao passou"* de *"a verificacao nao olhou"*, e o ciclo fazia isso — medidas **15 a 20 injecoes por ciclo**, **todas invisiveis** no artefato. Pior: **as assimetrias sao o argumento mais forte que a task tem** (*"a mutacao M1 ficou vermelha e a M2 ficou verde"* prova que a suite discrimina **e** prova qual parte dela nao discrimina), e eram exatamente o que se perdia. `validation_evidence.injections[]` registra cada uma. **E a guarda de aterrissagem e o item que protege todos os outros:** uma injecao que nao foi aplicada produz `0 failed`, **indistinguivel** de uma suite que detectaria o defeito — e o modo de falha e comum e silencioso (patch que nao aplica, arquivo errado, cache, build nao refeito). `landed: true` exige `landed_evidence`; `landed: false` torna o resultado **invalido**, nunca "detectado". `injection_never_landed` (severidade `high`).

33. **Desvio e presente com medicao; deferral e futuro com gatilho (v1.92.0+).** Medidos **17 desvios por ciclo**, e nenhum tinha lugar no artefato: ou viravam `deferred_work[]` — e sumiam do escopo corrente, porque deferral e promessa de depois — ou viravam nada. `deviations[]` registra *"foi feito diferente do especificado, eis o numero"*, com `measured_at` (o desvio e **fato datado**, nao intencao) e a mesma regua de `contract_pinned` do deferral: se algum contrato modelado **exigia** o comportamento, nao e desvio legitimo — e o `*_fidelity_gap` correspondente.

34. **Ambiente declarado, e onde o verde vale (v1.92.0+).** Um teste que nao encontra o ambiente que exige **passa** — o skip por dependencia ausente e a forma mais barata de verde falso que existe, e nao deixa rastro nenhum. `environment_required[]` e uma **afirmacao** mesmo quando vazia (*"nao exige nada"*), nunca um default silencioso; o `impl-reviewer` assere que cada item esta declarado no orquestrador de build **ou** que o skip correspondente e **versionado com razao** (`environment_undeclared`, severidade `high`). E `verification_environment` diz **onde** o verde vale: `both` exige evidencia dos dois, porque **verde de laptop que o CI contradiz** so e detectavel se o artefato disser onde a medicao foi feita.

35. **O adapter e ALCANCAVEL, nao so construido (v1.145.0+).** Quando `dod.conditional.port_adapter_materialized: true`, o bloco `runtime_reachability` e obrigatorio (nao-null) com `injected_at`, `reachable_from[]` e `reachability_command` preenchidos. **Um port SEM adapter falha alto; um port COM adapter que ninguem injeta nao falha em lugar nenhum** — ele nunca e chamado, e a suite fica VERDE porque exercita o adapter diretamente. Nos tres casos medidos, o proprio codigo declarava a lacuna num comentario honesto, e em nenhum o comentario virou sinal. **O sinal correto e alcancabilidade a partir de raiz de execucao**: uma cura que olhasse so composicao pegaria um caso e deixaria o outro passar; uma que contasse so chamadores faria o inverso. Findings no `impl-reviewer` §3.12: `adapter_not_composed` (`high` — `injected_at` null, a cadeia para no primeiro elo), `port_method_never_invoked` (`high` — composto e `reachable_from[]` vazio SEM `not_reachable_reason`, a cadeia para no segundo) e `reachability_unmeasured` (`medium` — os campos existem e `reachability_command` nao; *uma lista de alcancabilidade sem o comando que a produziu e uma afirmacao sobre o mundo que ninguem pode re-executar*, `ABSENCE_CLAIM_PROTOCOL`). **Contraprova:** adapter composto e alcancavel de ao menos um entrypoint sai **calado**; e `reachable_from: []` **com razao escrita** — um adapter deliberadamente atras de flag desligada — tambem sai calado. Ver `_core/PRODUCER_BEFORE_CONSUMER_INVARIANT.md`.


