# Schema: QA Report (Relatorio de Ciclo de QA)

**Tipo:** Schema de saida estruturada
**Consumidores:** skill `/qa`, agentes `qa-orchestrator` e `qa-executor`, agente `evolving-bugfix` (le QA findings para registrar bugs), `self-improve` (analise agregada de padroes de falha)
**Fase:** Quality (post-implementing)
**Catalogo canonico de EdgeType:** `schemas/_graph/edge-schema.md`

> **Convencao canonica de paths de branch (v1.7.0+):** todos os paths `branches/{slug}/`, `branches/{branch-slug}/` ou `branches/{branch_slug}/` referenciados neste schema devem ser interpretados como `branches/{NNN}-{slug}/` no filesystem real (NNN = indice cronologico zero-padded). O `branch_slug` canonico (sem prefixo) e a identidade. Path resolution via `metadata.yaml#tracks.branches[{slug}].index` ou glob `branches/*-{slug}/`. Ver `_core/BRANCH_FOLDER_NAMING.md`.

---

## `brain_staleness` — o numero que a spec afirma e o disco contradiz (v1.92.0+)

O QA verifica se o **codigo** cumpre o que a spec diz. Ninguem verificava se **os numeros que a spec diz** ainda sao verdade.

Desde a v1.75.0 toda afirmacao quantitativa carrega o **instrumento** que a produziu (`measured_claims[].instrument`) — precisamente para poder ser re-executada. **Nada a re-executava.** Os numeros envelheciam dentro do proprio ciclo, muitas vezes por tasks da mesma fatia, e seguiam sendo lidos com autoridade de fato canonico.

```yaml
brain_staleness:                   # LEITOR: /qa (passo 6.5), /readiness launch, gap-radar
  - claim: string                  # a afirmacao, como a spec a escreve
    source: string                 # ancora da spec/task/`covers.closes` que a carrega
    instrument: string             # o comando re-executado
    declared_value: string         # o que o artefato afirma
    measured_value: string         # o que o instrumento devolveu agora
    ran_at: string                 # ISO-8601
    severity: high | medium | low  # `high` quando o numero sustenta `covers.closes` ou
                                   #   criterio de aceitacao — ali ele nao e informativo,
                                   #   e PREMISSA DE FECHAMENTO
                                   # v1.114.0+ — `low` = **conferido e SEM divergencia**.
                                   #   Ate aqui, um numero reconferido e correto simplesmente
                                   #   NAO APARECIA — e a ausencia da linha e indistinguivel
                                   #   de "ninguem conferiu". O trabalho de verificacao que
                                   #   confirma nao deixava rastro nenhum, entao a proxima
                                   #   rodada o refazia inteiro. Registrar a confirmacao e o
                                   #   que transforma reconferencia em conhecimento acumulado.
    expected_drift: true | false   # `expires_when` ja satisfeito: o achado e esperado e o
                                   #   desfecho e RE-CARIMBAR, nao investigar
    expected_drift_reason: string | null
                                   # v1.117.0+ — OBRIGATORIO quando `expected_drift: true`.
                                   # Ate aqui a flag era **um selo que desligava a
                                   # investigacao sem lastro**: marca-la custava um
                                   # caractere e comprava silencio permanente. Com razao
                                   # escrita, a proxima leitura pode discordar dela.
    samples: integer | null        # v1.117.0+ — quantas execucoes sustentam `measured_value`
    # v1.117.0+ — A SEVERIDADE E DERIVADA, nao escolhida.
    #
    # Medido: **5 ciclos, 5 faixas erradas, 4 alvos intactos** — uma metrica
    # errando **nas duas direcoes** sem que uma linha de codigo mudasse. A
    # regra abaixo separa "o contrato foi violado" de "a faixa e estreita e a
    # amostra e pequena", que sao fatos de gravidade oposta:
    #
    #   target_violated                        -> high
    #   range_violated  E  samples < 10        -> info    ("faixa estreita, esperado")
    #   range_violated  E  samples >= 10       -> medium
    #   conferido sem divergencia              -> low     (v1.114.0)
    #
    # A v1.108.0 ja fez exatamente esta jogada no drift do grafo — derivar a
    # severidade da MAGNITUDE em vez de copiar o MAX observado — e **nao a
    # generalizou** para as medicoes de produto.
    violation_kind: target_violated | range_violated | null
    # v1.117.0+ — o achado que so apareceu porque o INSTRUMENTO apareceu.
    #
    # Sem estes campos, *um achado que so surgiu porque a ferramenta passou a
    # existir vira, no registro, um achado que sempre esteve la* — e a serie
    # historica passa a mostrar uma degradacao que nunca houve.
    platform_changed_since: string | null      # o que mudou na plataforma/toolchain
    capabilities_gained: [string]              # os instrumentos que passaram a existir
    findings_attributable_to_capability_change: [string]
    not_runnable_reason: string | null   # instrumento indisponivel neste ambiente — sai da
                                   #   lista COM CAUSA (regra do capability_probe, v1.83.0).
                                   #   Indisponibilidade nunca entra como verde nem como divergencia.
```

**Fronteira.** Numero afirmado **sem** instrumento e `measured_claim_without_instrument` (v1.75.0), do `impl-reviewer` — aqui apenas se registra que o numero **nao pode ser conferido**. `brain_staleness` cobre o caso oposto e mais perigoso: o instrumento **existe**, e ninguem o rodou.

---

## Posicao no fluxo

`/qa` produz relatorio no path resolvido pela track ativa:

- Trunk: `{brain}/reviews/qa/<run-id>.md`.
- Branch: `{brain}/reviews/branches/{slug}/qa/<run-id>.md`.

`run-id` segue formato `<iso-timestamp-utc>-<short-sha>` (ex.: `2026-04-28T14-32-09Z-a3f7c12`).

Diferente de `wave-review` e `spec-review` (que bloqueiam fases anteriores), `qa-report` **nao bloqueia pipeline por default** — e evidencia auditavel pos-DoD. Falhas `critical` registram bug em `evolution/bug-log.md` mas nao impedem commit/release a menos que o usuario configure gate explicito.

Operadores consumidores:

- **Usuario humano:** le para decidir proximo passo (rodar `/fix` em bugs criticos, aceitar drift com override, prosseguir para release).
- **`evolving-bugfix`:** le `failures[]` para gerar entradas em `bug-log.md`.
- **`self-improve`:** le agregado de relatorios para detectar padroes recorrentes (ex.: certa fatia falha sempre o mesmo cenario BDD).

---

## Estrutura (YAML + Markdown)

Cabecalho YAML obrigatorio:

```yaml
---
id: "qa-run-{run_id}"
type: qa-report
schema_version: derivado   # v1.105.0+ — era o LITERAL "1.0" com conteudo de
                           #   v1.93.0, e isso ja PRODUZIU um achado falso: um
                           #   agente leu "1.0", concluiu que o schema era
                           #   antigo, e reportou como ausente um campo que
                           #   estava na linha 84. Um numero de versao que nao
                           #   acompanha o conteudo nao e neutro — ele e uma
                           #   afirmacao errada sobre o proprio documento.
                           #   Deriva da versao do plugin no ato da escrita.
generated_at: "<iso-timestamp-utc>"
generated_by: "/qa"

active_track:
  type: trunk | branch
  branch_slug: <string ou null>

scope: feature | regression | smoke | task
scope_target: <delivery-id | task-id | area | "all-critical">

snapshot:
  run_id: "<id do _graph/edges.yaml usado>"
  generated_against_stale_snapshot: false   # true quando usuario optou por prosseguir com snapshot defasado

test_plan:
  derived_from:
    - kind: scenario | invariant | slo | dod | acceptance_criterion | gate_test | sweep
      # v1.105.0+ — `gate_test` e `sweep` sao a categoria DOMINANTE do
      # instrumento, e ela nao tinha nome.
      #
      # Medido num ciclo real: **38 gates com 751 assercoes** contra **45 casos
      # de cenario**. A forma majoritaria do que o QA de fato executa — um gate
      # que roda um conjunto de assercoes, e uma varredura que percorre o corpus
      # inteiro — entrava no relatorio disfarcada de `scenario`, que e a
      # categoria que menos a descreve.
      #
      # E a consequencia nao e taxonomica: **13 de 26 injecoes de controle
      # ficaram sem campo onde morar**, porque uma injecao pertence ao gate que
      # ela testa, nao a um cenario.
      #
      # Esta e a **terceira** extensao deste enum pela mesma razao — o
      # instrumento evolui mais rapido que o vocabulario que o descreve. Quando
      # a categoria dominante da execucao nao tem nome, o relatorio descreve
      # outra coisa.
      ref: "<path-ancora>"   # ex.: "sdd/deliveries/checkout/slice-spec.md#scenario-bdd-03"; kind=dod -> "...slice-spec.md#dod-{id}";
                             #      kind=acceptance_criterion -> "...slice-spec.md#ac-{id}"
      # v1.93.0 — `acceptance_criterion` era a origem de test case que o schema
      # NAO sabia nomear. Medido: **33% dos casos de um ciclo** derivavam de um
      # criterio de aceitacao, e todos entravam como `scenario` ou `dod` — a
      # origem mais proxima que o enum admitia. A consequencia nao e de rotulo:
      # o criterio de aceitacao e a UNICA fonte que a spec declara como condicao
      # de ENTREGA, e a falha dele era **inexprimivel** — reportada como falha de
      # cenario, ela some do computo de aceitacao e aparece no de comportamento.
  total_test_cases: integer
  automated: integer
  manual: integer

results:
  total: integer
  passed: integer
  failed: integer
  blocked: integer        # test cases nao executados por dependencia ou ancora broken
  skipped: integer        # test cases marcados skip explicitamente
  inconclusive: integer   # v1.114.0+ — EXECUTADO, e o resultado NAO decide.
                          #   Instrumento ausente (`capability_absent_silently`),
                          #   ambiente divergente (`environment_drift`), dependencia
                          #   externa fora do ar, saida que o predicado nao classifica.
                          #
                          # Ate a v1.113.0 **a soma nao fechava**: um caso executado
                          # cujo resultado nao decide nao e `passed` (nao passou), nao
                          # e `failed` (nao reprovou), nao e `blocked` (rodou) e nao e
                          # `skipped` (nao foi pulado). Ele era distribuido a mao entre
                          # as quatro caixas erradas — e a caixa escolhida na pratica
                          # era `passed`, porque e a unica que nao pede explicacao.
                          #
                          # INVARIANTE: total == passed + failed + blocked + skipped
                          #                     + inconclusive
  inconclusive_reason: [string]   # obrigatorio quando inconclusive > 0 — uma razao por caso.
                                  #   Sem razao, `inconclusive` vira o novo `passed`: o balde
                                  #   onde se poe o que nao se quer explicar.

# v1.114.0+ — os itens de DoD que vencem DEPOIS deste ciclo de QA.
#
# Um item com `verifiable_at: release` ou `attestation` nao e decidivel aqui, e
# ate a v1.113.0 ele saia do QA sem dono: o `/qa` nao o cobre (corretamente), e
# o `/readiness launch` nao sabia que existia um item pendente com prazo. Ele
# nao estava aberto nem fechado — estava **fora de toda lista**.
#
# `launch_deferred_dod_open` (`high`) e emitido pelo `/readiness launch` quando
# um item aqui listado continua `open` no momento do lancamento.
deferred_dod:
  - dod_ref: string               # ancora `#dod-{id}` do item
    verifiable_at: release | attestation
    owner: string                 # quem decide. Sem dono, o adiamento e perda.
    trigger: string               # o evento que torna o item decidivel

coverage:
  bdd_scenarios_covered: integer
  bdd_scenarios_total: integer
  invariants_covered: integer
  invariants_total: integer
  slos_covered: integer
  slos_total: integer
  dod_items_covered: integer     # (v1.57.0+) itens de DoD qa_verifiable cobertos por test case
  dod_items_total: integer       # (v1.57.0+) itens de DoD qa_verifiable no test_plan
  acceptance_criteria_covered: integer   # (v1.93.0+) criterios de aceitacao cobertos por test case
  acceptance_criteria_total: integer     # (v1.93.0+) criterios `qa_verifiable` da(s) spec(s) em escopo
                                 #   Sem estes dois, o relatorio afirmava cobertura de comportamento
                                 #   e ficava MUDO sobre a cobertura da condicao de entrega.

# --- Determinismo do lado deterministico (v1.93.0+) ------------------------
# O plugin cobra determinismo do lado ESTOCASTICO com rigor (goldens, judges,
# limiares) e assumia o lado deterministico como resolvido. Nao e: a suite
# deterministica falha de forma nao-deterministica por isolamento incompleto,
# fixture compartilhado e ordem de execucao — e o resultado agregado nao
# distingue "passou" de "passou nesta ordem".
#
# Medido na MESMA arvore, sem uma linha de codigo diferente: **510/510 verdes**
# numa execucao e **509 verdes + 1 vermelho** noutra. A variavel era a
# concorrencia, e nada no relatorio permitia sequer formular a pergunta.
execution:
  order_independent: true | false | unknown
                                 # a suite foi provada independente de ordem? `unknown` e
                                 #   resposta honesta e informativa; `true` sem prova e a
                                 #   afirmacao que este campo existe para impedir
  order_independence_evidence: string | null
                                 # como foi provado (semente de ordem aleatoria, duas ordens
                                 #   distintas com o mesmo resultado, flag do runner)
  exclusive: true | false        # (v1.93.0+) esta rodada exigiu execucao EXCLUSIVA?
                                 #   Injecao de defeito e concorrencia sao **incompativeis por
                                 #   construcao**: enquanto uma mutacao esta aplicada, qualquer
                                 #   outro processo que leia a arvore ve o estado mutado. Uma
                                 #   rodada com injecao que nao declara exclusividade produz
                                 #   vermelhos que ninguem consegue reproduzir.
  concurrency: string | null     # o nivel usado, literal (ex.: "4 workers", "serial")
  platform: string | null        # (v1.93.0+) a plataforma onde a rodada correu, LITERAL
                                 #   (ex.: "darwin/BSD userland", "linux/GNU coreutils").
                                 #   Ferramentas homonimas divergem: `grep -P` existe no GNU e
                                 #   NAO no BSD; `sed -i` toma argumento diferente. Um comando
                                 #   que "nao encontrou nada" por incompatibilidade de userland
                                 #   e indistinguivel de um que nao encontrou nada porque nao ha.

# --- Casos aprovados persistidos (v1.93.0+) --------------------------------
# `regressions[].previous_run_id` existia desde a v1.58.0 e era **incomputavel**:
# nada guardava QUAIS casos passaram em cada rodada. Para preenche-lo, o agente
# tinha de FABRICAR historico — declarar que uma rodada anterior cobria um caso
# sem nenhum registro que o sustentasse. Um campo cuja unica forma de
# preenchimento e a invencao e pior que um campo ausente.
test_cases:                      # TODOS os casos da rodada, nao so as falhas
  - id: "tc-<seq>"
    derived_from: "scenario-<id> | invariant-<id> | slo-<id> | dod-<id> | ac-<id>"
    outcome: passed | failed | blocked | skipped | inconclusive
    # v1.105.0+ — `inconclusive` faltava, e a instrucao mais rigorosa do plugin
    # era INEXEQUIVEL por causa disso.
    #
    # A v1.93.0 manda registrar como inconclusivo o caso em que o teste rodou e
    # NAO decidiu (o ambiente nao permitiu concluir, o oraculo nao respondeu, a
    # medicao ficou dentro da margem). O enum tinha quatro valores e nenhum era
    # esse: `blocked` diz que o teste **nao rodou**; `skipped`, que ele **nao
    # foi tentado**; `failed` afirma um defeito **que ninguem observou**.
    #
    # E a acomodacao medida foi a pior das quatro: **`passed`**. Diante de uma
    # instrucao que nao cabia no vocabulario, a saida escolhida foi a que nao
    # gera trabalho — e o resultado e um relatorio que **conta como coberto o
    # que ninguem decidiu**.
    #
    # `inconclusive` conta como NAO-COBERTO no `coverage`, e essa e a metade
    # que importa: um valor novo que somasse como aprovado apenas renomearia o
    # problema.
    skipped_reason: string | null  # skip sem razao e verde disfarcado (mesma regra da v1.75.0)

failures:
  - test_case_id: "tc-<seq>"
    type: e2e | integration | contract | visual | accessibility | performance | manual
        | gate_test | sweep
                                 # v1.118.0+ — os dois valores que existiam em
                                 #   `sources[].kind` e `test_plan.derived_from` e NAO
                                 #   aqui. TERCEIRA rodada consecutiva do mesmo achado.
                                 #   Volume medido: **53 gate tests / 988 assercoes**
                                 #   contra **46 cenarios** — a maior massa de
                                 #   verificacao da fatia nao tinha como ser reportada
                                 #   na propria categoria, e era registrada como
                                 #   `integration` ou `manual`.
                                 #   *Meio ciclo e pior que nenhum: o artefato PARECE
                                 #   completo e perde exatamente a informacao que o
                                 #   valor novo existia para carregar.*
    derived_from: "scenario-<id> | invariant-<id> | slo-<id> | dod-<id> | ac-<id> | gate-<id> | sweep-<id>"
                                 # `ac-<id>` (v1.93.0+) — sem ele, a falha de um criterio
                                 #   de ACEITACAO tinha de ser reportada como falha de
                                 #   cenario, e sumia do computo que decide a entrega.
    severity: critical | high | medium | low
    summary: <string curto>
    reproduction_steps: <string ou path>
    evidence_paths:                # screenshots, logs, outputs capturados
      - "<path relativo ao Brain root ou App root>"
    bug_id: <id em evolution/bug-log.md ou null>   # null se severidade nao exige registro
    spec_anchor: "<path-ancora ferida>"

bugs_registered:                   # ids gravados em evolution/bug-log.md neste run
  - "<bug-id>"

regressions:                       # (v1.58.0+) cenarios/invariantes de features JA entregues que voltaram a falhar
  - affected_spec_id: string       # spec da feature previamente entregue que regrediu
    previous_run_id: string | null # run de qa anterior que passava (quando disponivel)
    bug_ref: string | null         # nova entrada em bug-log.md com related.regression_of preenchido (R5 eleva severidade)
    derived_from: "scenario-<id> | invariant-<id>"

override_log:                      # populado se usuario forcou prosseguir com falhas critical
  - reason: <string explicita>
    overridden_at: <iso-timestamp>
    overridden_by: <git author do metadata.yaml>

next_steps:                        # sugeridos pelo skill para o usuario
  - <string>

consumers: []                      # back-link reverso pelo /brain-map (nao escrever a mao)
sources:                           # back-link forward (specs/cenarios cobertos por este run)
  - kind: scenario | invariant | slo | dod | acceptance_criterion | gate_test | sweep
    path: "<path-ancora>"
---
```

## Corpo Markdown

Apos o YAML, corpo livre com:

1. **Resumo executivo** — 2 a 3 paragrafos com escopo, resultado geral, decisao recomendada.
2. **Falhas detalhadas** — uma subsecao por failure com reproducao, evidencia, hipotese de causa.
3. **Cobertura nao alcancada** — cenarios/invariantes/SLOs que ficaram sem test case (justificativa: ancora broken, automatizacao impossivel, etc.).
4. **Bugs registrados** — tabela com `bug_id`, severidade, link para entrada em `bug-log.md`.
5. **Override (se aplicavel)** — justificativa explicita.
6. **Proximos passos** — lista numerada.

---

## Regras

1. **Path resolution:** sempre via `active_track`. Trunk usa `reviews/qa/`; branch usa `reviews/branches/{slug}/qa/`.
2. **Anchor canonico:** todos os paths em `failures[].spec_anchor`, `sources[].path`, `test_plan.derived_from[].ref` sao **relativos ao Brain root** (sem prefixo `{slug}-brain/`).
3. **Snapshot freshness:** `snapshot.run_id` e obrigatorio. `generated_against_stale_snapshot=true` exige que o relatorio seja consumido com cautela (warning visivel em qualquer pagina que cite este run).
4. **Sem mutacao de spec:** o relatorio nao altera spec. Bugs viram entrada em `bug-log.md` (consumido por `/fix`).
5. **EdgeType derivado:** quando `failure.derived_from` aponta `scenario-<id>`, edge gerado e do tipo `tested_by` reverso (a spec passa a ter este `qa-report` como `consumer`).
6. **Reverse link:** apos gravar, skill `/qa` invoca `/brain-map reverse-link-only --target reviews/qa/<run-id>.md` (e `--target reviews/branches/{slug}/qa/<run-id>.md` em branch).

7. **`acceptance_criterion` e origem de primeira classe (v1.93.0+).** O enum de `derived_from` cobria cenario, invariante, SLO e item de DoD — **e nao cobria o criterio de aceitacao**, que e a **unica** fonte que a spec declara como **condicao de entrega**. Medido: **33% dos casos de um ciclo** derivavam de um criterio de aceitacao, e todos entravam como `scenario` ou `dod` (a origem mais proxima que o enum admitia). O dano nao e de rotulo: **a falha de um criterio de aceitacao era inexprimivel** — reportada como falha de cenario, ela some do computo que decide a entrega e aparece no de comportamento, e o relatorio fica afirmando cobertura de comportamento enquanto silencia sobre a condicao de entrega. Entram `ac-<id>` no `derived_from` de `failures[]` e o par `acceptance_criteria_covered`/`_total` no `coverage`; o `qa-orchestrator` espelha o mesmo vocabulario ao planejar.

8. **`test_cases[]` — o historico que `previous_run_id` exigia e ninguem guardava (v1.93.0+).** `regressions[].previous_run_id` existe desde a v1.58.0 e era **incomputavel**: o relatorio persistia **so as falhas**, entao nada registrava quais casos **passaram** em cada rodada. Para preencher o campo, o agente tinha de **fabricar historico** — afirmar que uma rodada anterior cobria determinado caso sem nenhum registro que o sustentasse. **Um campo cuja unica forma de preenchimento e a invencao e pior que um campo ausente**, porque parece lastro. Persistir **todos** os casos com o desfecho de cada um torna `previous_run_id` derivavel por consulta, e torna a regressao um **fato conferivel** em vez de uma alegacao.

9. **Determinismo do lado DETERMINISTICO (v1.93.0+).** O plugin cobra determinismo do lado estocastico com rigor — goldens, judges, limiares — e assumia o deterministico como resolvido. **Nao e.** Medido na **mesma arvore**, sem uma linha de codigo diferente: **510/510 verdes** numa execucao e **509 verdes + 1 vermelho** noutra; a variavel era a concorrencia, e **nada no relatorio permitia sequer formular a pergunta**. `execution.order_independent` admite `unknown` como resposta **honesta e informativa** — o que o campo existe para impedir e o `true` sem prova. E `execution.exclusive` nomeia uma incompatibilidade **de construcao**: enquanto uma mutacao de injecao esta aplicada, qualquer processo concorrente que leia a arvore ve o estado mutado — uma rodada com injecao que nao declara exclusividade produz **vermelhos que ninguem consegue reproduzir**.

10. **A plataforma entra no relatorio (v1.93.0+).** `execution.platform` e literal (`darwin/BSD userland`, `linux/GNU coreutils`) porque **ferramentas homonimas divergem**: `grep -P` existe no GNU e **nao** no BSD, `sed -i` toma argumento diferente, e um comando que "nao encontrou nada" por incompatibilidade de userland e **indistinguivel** de um que nao encontrou nada porque de fato nao ha. Sem a plataforma declarada, o zero mais tranquilizador do relatorio pode ser o mais vazio.


---

## `not_measured[]` e `claims_refuted[]` — as duas secoes que DOIS QAs inventaram (v1.105.0+)

**A evidencia mais forte de que faltavam:** dois ciclos de QA independentes, sem combinar, **inventaram as mesmas duas secoes** no fim do relatorio. Quando dois autores criam a mesma estrutura por iniciativa propria, a estrutura nao e preferencia — e uma exigencia do trabalho que o formato nao acomodava.

```yaml
not_measured:                    # o que este ciclo NAO mediu, e por que
  - item: string
    reason: string               # ambiente, dependencia, escopo, custo
    would_require: string | null # o que tornaria a medicao possivel

claims_refuted:                  # afirmacoes de OUTRO artefato que este ciclo derrubou
  - claim: string
    source: string               # onde a afirmacao vive (spec, ADR, lente)
    evidence: string             # o que a mediu como falsa
```

**Por que `not_measured[]` importa mais do que parece.** Um relatorio de QA sem ele diz, implicitamente, *"medimos o que havia para medir"* — e essa afirmacao e quase sempre falsa. Declarar o nao-medido transforma uma **omissao invisivel** numa **lacuna nomeada**, que e a diferenca entre uma divida que alguem pode pagar e uma que ninguem sabe que existe.

**`claims_refuted[]` e o caminho de volta que o QA nao tinha.** O QA e a superficie que mais **encontra afirmacoes falsas** em artefatos upstream — um SLO que a medicao contradiz, um limite de ADR que a realidade nao respeita. Sem lugar para registrar, a refutacao vira uma frase no corpo do relatorio, que ninguem a jusante le. Com o campo, ela e **um achado com endereco**, e o canal de devolucao (v1.98.0) o transporta.

> **Podem ser vazios; o que nao podem e nao existir.** Uma secao vazia declarada afirma *"olhamos e nao havia"*; uma secao ausente nao afirma nada — e o leitor preenche a lacuna com a leitura mais otimista. Vale aqui, integralmente, o `_core/EMPTY_EXTRACTION_INVARIANT.md`.

> **Extensao (v1.118.0) — a regra passa a valer nas QUATRO secoes, e nao em duas.** Ate a v1.117.0 o invariante era cobrado em `not_measured[]` e `claims_refuted[]`, e **nao** em `regressions[]` e `override_log[]` — que sao, precisamente, **as duas que registram o que NAO aconteceu**. Uma `regressions[]` ausente afirma, na leitura de quem herda o relatorio, *"nada regrediu"*; e um `override_log[]` ausente afirma *"ninguem forcou nada"*. **Sao as duas afirmacoes mais consequentes do documento, e eram as unicas duas que ninguem precisava fazer.** As quatro passam a exigir presenca explicita, com `[]` valendo como declaracao de que se olhou.

## Exemplo minimo

```yaml
---
id: "qa-run-2026-04-28T14-32-09Z-a3f7c12"
type: qa-report
schema_version: derivado              # v1.118.0+ — o exemplo minimo ainda escrevia o
                                      #   LITERAL. Um exemplo e copiado; o literal
                                      #   sobrevive a doutrina que o proibe, porque
                                      #   ninguem le a regra quando ha um modelo a copiar.
generated_at: "2026-04-28T14:32:09Z"
generated_by: "/qa"
active_track: { type: trunk, branch_slug: null }
scope: feature
scope_target: "checkout-v2"
snapshot:
  run_id: "snap-2026-04-28T14-30-00Z-b9e1d44"
  generated_against_stale_snapshot: false
test_plan:
  derived_from:
    - kind: scenario
      ref: "sdd/deliveries/checkout-v2/slice-spec.md#scenario-bdd-01"
    - kind: invariant
      ref: "sdd/deliveries/checkout-v2/slice-spec.md#invariant-inv-04"
  total_test_cases: 12
  automated: 10
  manual: 2
results: { total: 12, passed: 11, failed: 1, blocked: 0, skipped: 0, inconclusive: 0 }
coverage:
  bdd_scenarios_covered: 8
  bdd_scenarios_total: 8
  invariants_covered: 3
  invariants_total: 3
  slos_covered: 2
  slos_total: 2
failures:
  - test_case_id: "tc-007"
    type: e2e
    derived_from: "scenario-bdd-04"
    severity: high
    summary: "Cupom percentual nao acumula com frete gratis para CEP elegivel."
    reproduction_steps: "Adicionar produto, aplicar cupom 'PERC10', informar CEP 01001-000, conferir total."
    evidence_paths:
      - "operational/qa-evidence/2026-04-28T14-32-09Z-a3f7c12/tc-007-screenshot.png"
    bug_id: "bug-2026-04-28-001"
    spec_anchor: "sdd/deliveries/checkout-v2/slice-spec.md#scenario-bdd-04"
bugs_registered:
  - "bug-2026-04-28-001"
override_log: []
next_steps:
  - "/fix bug-2026-04-28-001 antes de release v2.3."
sources:
  - kind: scenario
    path: "sdd/deliveries/checkout-v2/slice-spec.md#scenario-bdd-01"
---
```
