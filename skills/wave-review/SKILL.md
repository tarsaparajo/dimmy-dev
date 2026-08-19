---
description: "Revisao semantica de uma onda de modelagem — compara conteudo da onda com briefing, ondas anteriores, DAG e trunk canonico. Reporta gaps, incoerencias, drift e divergencias."
argument-hint: "[<wave-number>] [--reemit]"
non_user_invocable: false
protocol_skill_role: public_invocable
allowed-tools: [Read, Glob, Grep, Bash, Write, Edit]
---

# /wave-review — Revisao Semantica de Onda

## Contexto

O usuario quer revisar semanticamente uma onda de modelagem ja completa. Diferente do `/radar` (cobertura do briefing) e do gap-radar (estrutural), aqui o foco e coerencia interna da onda, drift de DAG e divergencia em relacao ao trunk canonico (quando track e branch).

## Argumentos

- Sem argumento: detectar a ultima onda completa na track ativa e revisar.
- `<wave-number>` (0..8): forcar onda especifica.

## Modo `phase-2` (v1.101.0+)

`/wave-review phase-2` revisa o **delta de Fase 2** em vez de uma onda.

**O defeito que ele fecha:** toda onda tinha porta de revisao e a Fase 2 **nao tinha nenhuma** — apesar de produzir delta em 15 lentes, no ponto em que a decisao de stack encosta na modelagem. A causa era de forma: `wave: integer` e obrigatorio no schema, e a Fase 2 **nao pertence a onda nenhuma** (ela toca lentes de sete ondas). *O relatorio nao podia ser escrito, entao nao era.*

**O que muda na invocacao:** o relatorio sai com `review_scope: phase_2`, `wave: null` e **`waves_touched[]`** — as ondas cujas lentes receberam delta. Nenhum relatorio de onda existente e afetado (`review_scope: wave` e o default).

**O que esta revisao compara** (diferente da de onda, e a diferenca e o ponto):

1. **delta x ADR de stack** — campo novo sem ADR que o autorize e escolha de stack feita **pela lente**, fora do gate;
2. **delta x Fase 1 da mesma lente** — contradicao tem duas saidas legitimas (devolucao a Fase 1, ou `reopen` do gate), e as duas sao registraveis; silencio nao e;
3. **cobertura 12 + 3** com `phase_2_progress` como fonte — declarando o **total** ao lado dos cobertos (`_core/EMPTY_EXTRACTION_INVARIANT.md`);
4. **achados devolvidos em aberto** cujo alvo esta entre as 15 — a Fase 2 e com frequencia o momento em que eles **podem** fechar, porque a decisao que faltava acabou de ser tomada.

## Instrucoes

1. Resolver contexto do projeto lendo `metadata.yaml`.
2. **Active track resolution:** ler `metadata.yaml#active_track`. Se ausente, alertar e parar — revisao read-only nao deve auto-migrar (apontar inconsistencia explicitamente).
3. Reportar a track ativa para o usuario antes de prosseguir.
4. Determinar onda alvo:
   - Sem argumento: identificar ultima onda na track ativa com todas as lentes modeladas + `_dag.md` completo. Se nao houver, informar e parar.
   - Com argumento: validar pre-requisitos da onda alvo.
5. Verificar pre-requisitos:
   - Lentes da onda modeladas na track ativa.
   - `_dag.md` da onda completo na track ativa.
   - Se algum falta: bloquear e listar lacunas.
6. **Snapshot freshness gate** (consumir grafo materializado): invocar `/brain-map check` para garantir que `{slug}-brain/_graph/edges.yaml` esta fresh antes da revisao. Se o `check` reportar diff vazio: snapshot fresh, prosseguir. Se reportar diff: avisar usuario que ha mudancas no Brain nao refletidas no snapshot e oferecer opcoes:
   - Rodar `/brain-map rebuild` agora para atualizar snapshot, depois prosseguir com review.
   - Prosseguir com snapshot defasado (registrar no relatorio como warning, nao bloqueia).
   Se o `check` reportar ancoras `broken` introduzidas pela onda (v1.1.1+): **nao bloqueia** o review. Cada ancora quebrada e registrada como finding `critical` na categoria `broken_anchors_detected_in_freshness_gate` do relatorio com path da ancora, artefato origem, EdgeType e ultima verificacao. Usuario decide via fluxo padrao do reviewer (override com justificativa registrada ou correcao). Razao: review e o lugar onde broken anchors sao descobertas — bloquear cria chicken-and-egg em projetos com multiplas branches paralelas. Princípio P1: humano decide.
7. Acionar agente `wave-reviewer` passando `wave: N`.
8. O agente:
   - Carrega briefing + ondas anteriores + DAG + ADRs aplicaveis.
   - Le `_graph/edges.yaml` para queries estruturais (sem reabrir todos os artefatos): consumers de cada lente, edges quebrados, divergencias canonicas branch x trunk.
   - Se track e branch: tambem carrega ondas correspondentes do trunk.
   - Executa scans por categoria (coverage_gaps, internal_incoherences, canonical_divergences, dag_drift, ubiquitous_language_drift, `stack_adr_consistency_check` — v1.54.0+, roda em trunk E branch: onda (re-)executada apos o Stack Gate fechar que declara tecnologia de categoria ja decidida divergente do ADR congelado, sem revision/extend registrado; `critical`, roteia ao fluxo formal de reabertura sem alterar ADR nem modelagem).
   - Apresenta relatorio com severidades.
   - Para `critical`: oferece override com justificativa.
   - Grava `_review.md` no path resolvido.
9. Apos relatorio: sugerir proximo passo conforme onda revisada:
   - **Onda 0..7 sem critical pendente:** sugerir `/dag <N+1>` (proxima onda). Se a onda revisada e a 1: lembrar que o proximo gate apos a Onda 1 e o Architecture Gate (`/gate-arch`). Se a onda revisada e a 7: lembrar que o proximo gate apos a Onda 7 e o Stack Gate (`/gate-stack`).
   - **Onda 5 (v1.1.0+):** se o Stack Gate ja inclui Storybook na stack, sugerir tambem `/storybook` (gera storybook agnostico baseado na modelagem agnostica). Se a stack ainda nao contempla Storybook (ex.: Stack Gate nao executado ou stack sem Storybook), nao sugerir.
   - **Onda 8 (next-step canonico — v1.1.0+):** Wave 8 e a ultima onda agnostica. Sugerir explicitamente:
     ```
     Wave 8 revisada com sucesso. Proximo passo canonico:
       /phase2 all      # reprocessa as 15 lentes elegiveis com stack concreta
                        # (Lentes 3, 7, 8, 10, 11, 12, 13, 17, 21, 22, 23, 25, 26, 31)
     Pular Phase 2 deixa SDD operando contra modelagem agnostica e gera anchors stale
     em fatias planejadas antes do reprocessamento. Ver _core/MODELING_AND_STACK_PIPELINE.md.
     ```
   - **Corrigir achados** (qualquer onda): aplicar correcoes nas lentes/DAG/gates apontados, rodar `/wave-review` novamente para append-log.

## Pre-requisitos

- Onda alvo modelada (todas as lentes) na track ativa.
- `_dag.md` da onda alvo com `status=completed`.

## Override de Critical

Quando o relatorio contem achado com severidade `critical`, o agente bloqueia avanco e apresenta:

```
BLOQUEIO — achado critical: <categoria> / <titulo>
Para prosseguir com override, responda:
  OVERRIDE: <justificativa explicita de por que o risco e aceitavel aqui>
O override sera registrado no relatorio (nao apaga o achado).
```

O usuario deve digitar `OVERRIDE: <justificativa>` explicitamente. Resposta vaga ou ausente mantem o bloqueio. Justificativa e gravada em `override_log[]` no relatorio.

## Notas

- Bloqueia avanco se ha `critical` sem override.
- Override requer resposta explicita `OVERRIDE: <justificativa>` — registrado no relatorio, nao apaga o achado.
- Re-revisoes sao append-log no mesmo arquivo de relatorio.
- Complementar (nao substituto) ao `gap-radar` (estrutural).

## Modo `--reemit` (v1.123.0+) — o ato inverso que faltava

`/wave-review --reemit <wave-number>` **re-emite o veredito** de um relatorio ja gravado, depois que a causa foi removida.

**Por que ele nao existia, e por que a ausencia custava.** O plugin tinha **quatro atos que escrevem veredito e nenhum que o reescreva**: `verdict`, `blocks_plan`, `blocks_merge` e `finding_state` sao escritos uma vez, por quem emite, no momento em que emite. A remediacao acontece no ciclo **seguinte** — por desenho, porque e isso que a devolucao de achado significa —, e o artefato que os gates leem fica congelado no momento da emissao.

O efeito e **monotonico**: quanto mais o projeto avanca, mais vereditos obsoletos ficam de pe, e mais gates bloqueiam por divida que ja nao existe. Medido em campo: um `verdict: BLOCKED` sobreviveu **as seis tasks da fatia, ao QA e ao merge da branch**, e produziu **o unico finding `critical` que bloqueava o go-live do projeto inteiro** — dezesseis dias depois de a remediacao ter acontecido, com os cinco achados conferidos um a um contra o disco e todos fechados.

E o custo de segunda ordem e o que mata o gate: *um gate que mede divida inexistente **ensina o operador a usar override por habito**, e o override por habito desativa o gate inclusive para os casos em que ele estaria certo.* O plugin escreve essa exata cadeia causal na doutrina das duas contagens (v1.98.0) — e nao a aplicava a `verdict`.

**O contrato do modo:**

1. **Evidencia POR ACHADO, nunca global.** Cada `critical`/`high` do veredito anterior exige `reemission_evidence[]` com `finding_ref`, `closed_by` (o commit, a task, o ADR ou a secao que fechou) e `verified_against` (o que foi CONFERIDO — o disco, o teste, a rota). *"Foi tudo remediado"* nao e evidencia; e a afirmacao que o modo existe para substituir.
2. **Append, nunca edicao.** A re-emissao entra como nova entrada de `pass_history[]` com `reemission: true`. O veredito anterior permanece — a imutabilidade e preservada por append, como nos ADRs.
3. **`closure_kind` obrigatorio por achado fechado.** `detector_changed` e `scope_changed` derivam `prior_verdicts_invalidated: true` e exigem `reconfirm_since`: **um detector reescrito invalida o historico dele**, e todo achado que ele declarou ausente naquele periodo precisa ser reconferido.
4. **Autoria separada.** `verdict_written_by` da re-emissao nao pode ser quem remediou — o mesmo contrato de segunda passada que ja vale desde a v1.76.0.

**Enquanto o modo nao tiver rodado em todas as capacidades,** o `/readiness` reporta **duas contagens para vereditos**, como ja faz para achados: *"N bloqueios declarados, dos quais M nunca foram reconferidos desde que a fase-dona executou."* **Nomear a incerteza e melhor que reportar um numero que se sabe errado.**

Contrato canonico: `_core/REOPENING_VOCABULARY_PROTOCOL.md`.
