---
description: "Executa ciclo de QA estruturado para uma fatia, feature, set de fatias ou release inteiro. Aciona qa-orchestrator (planejamento derivado da spec) e qa-executor (execucao com captura de evidencias). Resultados consolidados em reviews/qa/, bugs registrados em bug-log.md."
argument-hint: "<scope>  | examples: feature <delivery-id> | regression <delivery-id-or-area> | smoke | task <task-id>"
non_user_invocable: false
protocol_skill_role: public_invocable
allowed-tools: [Read, Write, Edit, Glob, Grep, Bash]
---

# /qa — Ciclo de QA Estruturado

## Contexto

O usuario quer rodar QA de forma estruturada: plano derivado da spec, execucao com evidencias, resultados consolidados, bugs registrados em `bug-log.md`. Esta skill aciona `qa-orchestrator` (planejamento) e `qa-executor` (execucao) e fecha o loop bidirecional Brain ↔ App via back-link reverso no grafo.

Diferente do TDD interno feito por `impl-executor` durante `/implement` (que cobre o loop verde de uma task individual), `/qa` opera em escopo mais amplo (fatia inteira, regressao cross-feature, smoke pre-release) e produz artefato auditavel no Brain.

## Contrato de Verificacao (obrigatorio — `_core/VERIFICATION_CONTRACT.md`, v1.111.0+)

**Toda varredura desta capacidade declara `universe_source` e `universe_size` ANTES de varrer**, e o total esperado vem de **fonte independente** da propria varredura. *Contar os itens de um diretorio e declarar cobertura sobre eles e contar o proprio conjunto* — o denominador tem de vir de outro lugar, ou a cobertura e sempre 100% e nunca informa nada.

- `found == 0` com `universe_size > 0` -> **`sweep_zero_without_crosscheck`** (`high`): nao e "nada a reportar", e "eu nao rodei".
- `found > universe_size` -> **tambem e falha**. O `EMPTY_EXTRACTION_INVARIANT` cobre o vazio; **o excesso parece cobertura**, e ninguem audita um numero que subiu.
- Varredura sobre **codigo-fonte** declara `proof_kind` e le a **AST**; quando so ha texto, o resultado sai como `candidate`, nunca como `finding`.

**Medicao que originou a exigencia:** **5 varredura(s)** desta capacidade, entre as **120 varreduras** do plugin, e **zero** declaravam total esperado. O `EMPTY_EXTRACTION_INVARIANT` era citado em 34 arquivos e em **nenhum** dos seis consumidores que mais varrem.

## Argumentos

Sintaxe: `/qa <scope> [params]`

| Scope | Params | O que executa |
|---|---|---|
| `feature` | `<delivery-id>` | Plano de teste derivado dos criterios de aceitacao da fatia. Cobre cenarios BDD, invariantes, SLOs. |
| `regression` | `<delivery-id-or-area>` | Plano de teste cobrindo cenarios BDD de fatias previas marcadas afetadas pela mudanca. Util pos-fix. |
| `smoke` | (nenhum) | Golden path de todas as features `critical` ja entregues. Pre-release. |
| `task` | `<task-id>` | Validacao pontual de uma task — escopo reduzido, util para QA durante `/implement`. |

Sem argumento: listar fatias com tasks concluidas mas sem QA report registrado e perguntar.

## Pre-requisitos

- `metadata.yaml` existe com `project_slug`.
- `active_track` resolvido (auto-migra para trunk se ausente).
- Para `feature` e `task`: spec da fatia existe e tem ancoras `valid`. Se `broken`: bloquear conforme `_core/ANCHOR_RESOLUTION_PROTOCOL.md`.
- Snapshot do grafo fresh (invocar `/brain-map check`; se diff: oferecer rebuild antes).

## Instrucoes

### 1. Resolver contexto

- Ler `metadata.yaml`, capturar `project_slug` e `active_track` (auto-migrar se ausente).
- Reportar track ativa.

### 2. Snapshot freshness gate

Invocar `/brain-map check`. Se diff nao-vazio, oferecer:

```
Snapshot do grafo desatualizado. Opcoes:
  [r] /brain-map rebuild antes de prosseguir (recomendado).
  [w] Prosseguir com warning (registrar generated_against_stale_snapshot: true no relatorio).
  [n] Cancelar.
```

**Excecao (v1.85.0+) — quando o report do `check` traz `schema_version_downgrade`, NAO oferecer `[r]` cru.** O snapshot em disco foi gerado por um plugin **mais novo** que o corrente, e um `rebuild --apply` ali reescreveria o snapshot na versao antiga, perdendo os campos que a mais nova materializa. O caminho de escrita ja aborta sozinho desde a v1.85.0; a skill deixa de convidar para ele:

```
Snapshot gerado por um plugin MAIS NOVO ({prev} > {corrente}). Opcoes:
  [u] Restaurar a versao correta do plugin e repetir (recomendado).
  [d] /brain-map rebuild --apply --allow-schema-downgrade
      (reescreve o snapshot na versao corrente e PERDE os campos posteriores).
  [n] Cancelar.
```

**Excecao (v1.85.0+) — `cohesive_set_malformed` no report NAO se cura com `[r]`.** Um conjunto coeso quebrado (parte fora de `parts[]`, `must_read_together_with` divergente, banner discordando do frontmatter) e substrato mal-formado, nao divergencia entre rodadas: re-rodar o rebuild devolve o mesmo achado. A cura e aplicar `gate.cohesive_set_autofix` ou editar os fragmentos. Oferecer isso, nunca o laco.

Se ancoras `broken` em spec referenciada pelo escopo: bloquear e escalar para `/spec-review`.

### 3. Determinar escopo e localizar artefatos

- `feature <delivery-id>`: localizar `sdd/deliveries/<delivery-id>/slice-spec.md` (com fallback esparso branch->trunk se branch).
- `regression <delivery-id-or-area>`: localizar fatias previas afetadas via `/brain-query consumers` na area mudada.
- `smoke`: listar todas as fatias com `priority: critical` em `tracks[<active>].sdd_progress.deliveries_implemented`.
- `task <task-id>`: localizar `sdd/tasks/<task-id>.md` e remontar contexto da spec via `spec_id`.

### 4. Acionar qa-orchestrator

Passar escopo, lista de specs/cenarios alvo e snapshot run_id. O agente:
- Le criterios de aceitacao, cenarios BDD, invariantes, SLOs das specs alvo.
- Resolve ancoras via grafo (status `valid` obrigatorio).
- Emite `test_plan` estruturado (ver `agents/quality/qa-orchestrator.md` Secao 2).
- Apresenta plano para aprovacao humana antes de executar.

### 5. Acionar qa-executor

Apos aprovacao do plano, executar test cases:
- Automatizados via framework do projeto (Playwright, Vitest, pytest, etc. — declarado no Stack Gate).
- Manuais quando automatizacao nao e possivel — passos explicitos para o operador.
- Capturar evidencias (screenshots, logs, outputs) em pasta temporaria do run.

### 5.5. Declarar EXCLUSIVIDADE e independencia de ordem (v1.93.0+)

O plugin cobra determinismo do lado **estocastico** com rigor — goldens, judges, limiares — e assumia o lado **deterministico** como resolvido. Nao e.

**Medido na mesma arvore, sem uma linha de codigo diferente: 510/510 verdes numa execucao e 509 verdes + 1 vermelho noutra.** A variavel era a concorrencia, e **nada no relatorio permitia sequer formular a pergunta**.

Registrar em `execution` do `qa-report`:

- **`order_independent`** — a suite foi provada independente de ordem? **`unknown` e resposta honesta e informativa**; o que o campo existe para impedir e o `true` sem prova. Quando `true`, `order_independence_evidence` diz como (duas ordens distintas com o mesmo resultado, semente aleatoria, flag do runner).
- **`exclusive`** — esta rodada exige execucao exclusiva? **Injecao de defeito e concorrencia sao incompativeis por construcao:** enquanto uma mutacao esta aplicada, qualquer outro processo que leia a arvore ve o estado mutado. Uma rodada com injecao que **nao** declara exclusividade produz **vermelhos que ninguem consegue reproduzir** — e o tempo gasto perseguindo-os e o custo real.
- **`concurrency`** e **`platform`**, literais.

### 6. Consolidar relatorio

Saida estruturada conforme `schemas/quality/qa-report-schema.md` (schema canonico — catalogo completo de findings, severidades, evidencias, edges, regras de validacao). Gravar em:

- `{brain}/reviews/qa/<run-id>.md` (trunk).
- `{brain}/reviews/branches/{slug}/qa/<run-id>.md` (branch).

Estrutura (resumo — schema canonico tem detalhe completo):

```yaml
qa_run:
  run_id: <iso-timestamp-+-shortsha>
  scope: feature | regression | smoke | task
  scope_target: <delivery-id | task-id | area | "all-critical">
  active_track: { type: trunk | branch, branch_slug?: string }
  snapshot_run_id: <id>
  generated_against_stale_snapshot: boolean
  test_plan_ref: <inline ou path>
  results:
    total: integer
    passed: integer
    failed: integer
    blocked: integer
    coverage:
      bdd_scenarios_covered: integer
      invariants_covered: integer
      slos_covered: integer
  failures:
    - test_case_id: string
      derived_from: <scenario-id | invariant-id | slo-id>
      severity: critical | high | medium | low
      bug_id: <id criado em bug-log.md>
      reproduction_steps: string
      evidence_paths: string[]
  test_cases:                 # (v1.93.0+) TODOS os casos, nao so as falhas
    - id: string
      derived_from: <scenario-id | invariant-id | slo-id | dod-id | ac-id>
      outcome: passed | failed | blocked | skipped
      skipped_reason: string | null
  execution:                  # (v1.93.0+) determinismo do lado deterministico
    order_independent: true | false | unknown
    exclusive: boolean
    concurrency: string | null
    platform: string | null   # literal: "darwin/BSD userland", "linux/GNU coreutils"
  bugs_registered: string[]   # ids gravados em evolution/bug-log.md
  next_steps: string[]        # ex.: "Corrigir bug-042 via /fix antes de release"
```

> **Por que persistir os casos APROVADOS (v1.93.0+).** `regressions[].previous_run_id` existe desde a v1.58.0 e era **incomputavel**: o relatorio guardava **so as falhas**, entao nada registrava quais casos **passaram** em cada rodada. Para preencher o campo, o agente tinha de **fabricar historico** — afirmar que uma rodada anterior cobria determinado caso sem nenhum registro que o sustentasse. **Um campo cuja unica forma de preenchimento e a invencao e pior que um campo ausente**, porque parece lastro. Com `test_cases[]`, `previous_run_id` vira **consulta**, e a regressao vira **fato conferivel** em vez de alegacao.

### 6.5. Conferir os NUMEROS que o Brain afirma (`brain_staleness`, v1.92.0+)

O QA verifica se **o codigo** cumpre o que a spec diz. Ninguem verificava se **os numeros que a spec diz** ainda sao verdade.

Specs e `covers.closes` carregam afirmacoes quantitativas — *"41 relacoes"*, *"cobertura de 90%"*, *"0 ocorrencias"*, *"12 endpoints"* — e desde a v1.75.0 cada uma delas carrega junto o **instrumento que a produziu** (`measured_claims[].instrument`). Esse instrumento existia para ser re-executado, **e nada o re-executava**: os numeros envelheciam dentro do proprio ciclo, frequentemente por tasks da mesma fatia, e continuavam sendo lidos com autoridade de fato canonico.

O `/qa` **ja tem `Bash`** e ja esta rodando comandos — este passo custa o tempo dos comandos e nada mais:

1. coletar `measured_claims[]` das specs e tasks em escopo (o grafo os entrega; nao varrer);
2. re-executar cada `instrument`;
3. comparar com `value`.

Divergencia = finding **`brain_staleness`** no relatorio, com **os dois numeros** (afirmado e medido) e o comando que os separa. Severidade `high` quando o numero afirmado sustenta um `covers.closes` ou um criterio de aceitacao — ali ele nao e informativo, e **premissa de fechamento**.

- `expires_when` ja satisfeito → o achado e **esperado**, e o desfecho e re-carimbar, nao investigar.
- instrumento **nao executavel** neste ambiente → sai da lista **com causa declarada** (mesma regra do `capability_probe`, v1.83.0). Indisponibilidade nunca entra como verde nem como divergencia.
- `measured_claims[]` **ausente** num numero afirmado em prosa → isso e `measured_claim_without_instrument` (v1.75.0), do `impl-reviewer`; aqui apenas se registra que o numero **nao pode ser conferido**.

### 7. Registrar bugs em bug-log.md

Para cada falha com severidade `critical`/`high`, criar entrada em `{brain}/evolution/bug-log.md` com referencia ao QA run, spec ferida, e evidencia.

### 8. Back-link reverso

Apos gravar relatorio, invocar:

```
/brain-map reverse-link-only --target reviews/qa/<run-id>.md --track <resolvido do metadata.yaml#active_track>
```

**`--track` e OBRIGATORIO (v1.88.0+).** Sem ele o comando resolve o **trunk**, e numa sessao de branch o caminho nao existe — alvo inexistente nao tem aresta a percorrer, entao **nao ha erro, nao ha aviso, nao ha saida**: o passo "roda" e nao faz nada. Medido: **14 de 14** specs do trunk com o relatorio em `consumers[]` contra **0 de 5** na branch, com cinco relatorios ja em disco. O passo descreve-se como o que "fecha o loop bidirecional Brain <-> App" — **em branch esse loop nunca fechou, em nenhum projeto, desde que branches existem**. O hook do proprio plugin ja emitia a forma correta; eram as skills que o contradiziam.

Para que o relatorio QA apareca como `consumer` das specs/cenarios cobertos no grafo.

### 9. Confirmar ao usuario

```
QA run concluido: <run-id>
  Escopo: <scope> <target>
  Resultados: <passed>/<total> ( <failed> falharam, <blocked> bloqueados )
  Bugs registrados: <N>
  Relatorio: reviews/qa/<run-id>.md
  Track: <ativa>

Proximo passo sugerido:
  - Sem falhas: prosseguir com /commit ou release.
  - Falhas critical/high: rodar /fix <bug-id> para cada bug antes de prosseguir.
  - Falhas medium/low: registrar em backlog ou aceitar com override (justificativa).
```

## Override de Critical

Se o run tem falhas `critical` e o usuario insiste em prosseguir sem corrigir, exigir:

```
OVERRIDE: <justificativa explicita>
```

Override e gravado em `qa_run.override_log[]` no relatorio. Nao apaga falha.

## Cuidados

- **Nao modificar app durante QA.** qa-executor le e executa, nunca altera codigo. Bugs viram entrada em bug-log.md, corrigidos via `/fix`.
- **Anchors broken bloqueiam.** Antes de planejar, validar todas as ancoras da spec. broken -> escalar para `/spec-review` ou re-modelagem.
- **Snapshot stale gera warning.** Run prossegue com `generated_against_stale_snapshot: true` registrado para auditoria.
- **Bidirecionalidade Brain ↔ App.** Bug encontrado pelo QA que revela divergencia spec-codigo dispara propagacao reversa (`/fix` ou `/feature` rota Modelagem) — Brain e codigo permanecem pareados.
- **Sem MCP de Git.** Operacoes Git decorrentes (commit do bug-log, PR de fix) seguem via `git-ops` agent (CLI nativo, remotos resolvidos em `metadata.yaml#repositories`).

## O CI tambem e instrumento (v1.124.0+)

**`continue-on-error` nao esconde falha** — e escolha legitima para job pesado fora do caminho critico. O defeito e que ele **colapsa dois estados distintos no mesmo relatorio de sucesso**:

- *"rodou e falhou, e nos aceitamos"* — informativo, util;
- *"rodou, falhou, e ninguem olhou nunca"* — o caso medido, **por meses**.

Medido: um job de acessibilidade com `continue-on-error: true` **desde a criacao**, executado pela primeira vez numa auditoria — `2 failed / 9 passed`, duas violacoes de contraste com impacto `serious`, numa regra de nivel AA. O projeto carregava, em documento de decisao, o rebaixamento da alegacao de AAA para *"AA sistemico verificado em CI como gate bloqueante"*, com a pre-condicao escrita: *"medir primeiro, flipar depois"*. **A medicao mostrou que a alegacao ja rebaixada tambem nao se sustentava.**

> O plugin tem doutrina forte contra o gate **que nao detecta** (`red_proven`, injecao obrigatoria, piso sobre a soma). **Nao tinha nenhuma contra o gate que detecta e cujo resultado ninguem le.**

**Regra.** Todo job `continue-on-error` declara `last_known_result` + a data, e o ciclo de QA reporta — como as duas contagens da v1.98.0 — *"N jobs nao-bloqueantes cujo ultimo resultado conhecido e anterior a X"*, ou, mais forte, *"N jobs nao-bloqueantes que **nunca** tiveram resultado lido"*. Todo projeto tem jobs pesados fora do caminho critico, e **todo `continue-on-error` e, por construcao, uma promessa de que alguem vai ler o log** — promessa que nenhum mecanismo cobrava.

**O irmao mais barato: um script declarado sem specs sai verde.** Medido: um app declarava `test:smoke` no `package.json` e tinha **zero** arquivos de spec; o runner sem specs **nao falha**. `0 specs` nunca e `passou` — e a dimensao de smoke conta relatorios com `scope: smoke`, nao **cobertura por superficie**. E a mesma familia de `sweep_zero_without_crosscheck` que o `_core/VERIFICATION_CONTRACT.md` ja nomeia (*"`found == 0` com `universe_size > 0` nao e 'nada a reportar', e 'eu nao rodei'"*), aplicada a runner de teste em vez de varredura de texto: **o contrato existia e o escopo dele nao alcancava o CI.**

Contrato canonico: `_core/INSTRUMENT_CONTRACT.md` §8.

## Medir antes de teorizar (v1.125.0+)

**Antes de formar hipotese sobre comportamento observavel, produza a observacao.**

O pipeline e rico em leitura — substrato canonico, ADRs, invariantes, ancoras. Um agente com esse material produz hipoteses **muito boas**, e o custo delas e baixo, **o que as torna a primeira coisa a fazer**. Medido, duas vezes na mesma sessao:

| Caminho | Custo | Resultado |
|---|---|---|
| ler substrato e formar hipotese | ~4 leituras de arquivo | **errada** |
| imprimir o que a fronteira externa entrega | **1 teste de 30 s** | causa exata, em 3 linhas |

**A medicao nao era mais cara. Ela simplesmente nao estava no roteiro.**

E o agravante que torna a hipotese perigosa: *uma hipotese boa e mais convincente que uma ruim, e portanto **mais capaz de encerrar a investigacao antes da medicao***. No caso medido, ela estava ancorada no ADR certo — e foi derrubada por trinta segundos de instrumentacao.

**Registrar em `known_facts[]` (o que foi MEDIDO, com `measured_by`) antes de escrever qualquer `hypotheses[]` (com `status: untested | confirmed | REFUTED`).** Ate aqui os dois viviam no mesmo bloco, com a mesma tipografia, e quem lesse depois — **inclusive quem escreveu** — lia a hipotese como diagnostico.

> *Uma hipotese bem fundamentada e uma medicao de trinta segundos nao sao substitutos uma da outra — e quando discordam, e a medicao que decide.*

**E ao fechar:** o instrumento que resolveu o bug frequentemente **nasce descartavel** e merece ser **promovido a portao**, com assercoes. *Um instrumento que encontrou um defeito desta classe uma vez vai encontra-lo de novo quando a fronteira externa mudar.* Propor a promocao e passo canonico do fecho.

Contrato: `_core/CODE_AS_SUBSTRATE_PROTOCOL.md` §9.

## Os itens `verifiable_at: merge` sao PENDENCIAS NOMEADAS, nunca omissao (v1.125.0+)

`implementation` tem executor — este ciclo. **`merge` nao tinha nenhum.**

Medido em duas fatias: seis itens de DoD por fatia, **tres com `verifiable_at: merge`** em cada. Eles foram executados porque **o operador pediu explicitamente "ponta a ponta"**. Sem esse pedido, o ciclo teria fechado a fatia reportando os itens de `implementation`, e os de `merge` ficariam abertos com `status: open` **e ninguem sendo cobrado**. *Nao e hipotese:* os itens de `merge` da fatia anterior da mesma entrega ficaram abertos por **tres dias**, e so fecharam porque a fatia seguinte os arrastou.

**Regra:** o ciclo **reporta os itens de `merge` como pendencias nomeadas**, com o `merge_gate_ref` (o comando que os verifica) e a lista do que falta rodar — em vez de trata-los como fora do escopo. Tratar como fora do escopo e **tecnicamente correto e operacionalmente equivalente a esquece-los**.

> *Um item que so e verificado quando alguem lembra e um item cujo estado real e desconhecido.*

## A evidencia existe, no lugar errado (v1.125.0+)

Nao havia vocabulario para *"a evidencia existe, fora do path canonico"* — e a ausencia produz **remediacao errada**: o operador e instruido a **executar o que ja foi executado**.

Medido, duas vezes: a dimensao de Eval emitiu *"eval-report ausente"* (`high`) sobre um projeto com **16 tasks estocasticas, ADRs de EDD, goldens, multi-judge, ratchet e um QA ratificando por injecao** — a evidencia existia, **dentro dos relatorios de QA**. E a dimensao de smoke emitiu *"`scope: smoke` = 0 de 27"* sobre um projeto onde **suites de smoke rodaram dentro de runs `scope: feature`**, com numeros registrados, **inclusive uma com falha conhecida** que a leitura literal do gate ignorava.

**O agravante estrutural:** o enum de `verdict` do `eval-report-schema` **tem** os valores que descrevem estados honestos (`inconclusive`, `not_runnable`) e o gate **nao tinha o inverso** — nao existia finding que dissesse *"a evidencia existe fora do path canonico"*. O resultado e que o operador ou **(a)** inventa o artefato para calar o gate, ou **(b)** re-executa trabalho ja feito. **Nenhuma das duas e a acao correta, e o gate nao oferecia a terceira.**

**Cura:** finding proprio `evidence_exists_off_canonical_path` (`medium`, **nao bloqueante**), emitido quando a dimensao encontra a evidencia **em outro artefato do proprio Brain**; e, no `eval-report-schema`, um `scope: consolidation_of_existing_evidence` que declara que aquele artefato **nao executou** e apenas indexa.
