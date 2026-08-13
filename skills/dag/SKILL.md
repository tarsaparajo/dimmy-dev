---
description: "Executa o Decision Axes Gate (DAG) de uma onda — trava as decisoes dos eixos das lentes daquela onda como input estruturado, antes da modelagem comecar."
argument-hint: "[<wave-number>]"
non_user_invocable: false
protocol_skill_role: public_invocable
allowed-tools: [Read, Write, Edit, Glob, Grep, Bash]
---

# /dag — Decision Axes Gate por Onda

## Contexto

O usuario quer travar as decisoes dos eixos das lentes da onda corrente (ou de uma onda especifica) antes de modelar. O DAG e pre-requisito de cada onda — as lentes leem `_dag.md` como input.

## Argumentos

- Sem argumento: detectar a proxima onda pendente na track ativa (com base em `current_wave` e existencia de `_dag.md`).
- `<wave-number>` (0..8): forcar onda especifica.

## Instrucoes

1. Resolver contexto do projeto lendo `metadata.yaml`.
2. **Active track resolution:** ler `metadata.yaml#active_track`. Se ausente: auto-migrar para trunk e avisar. Reportar a track ativa antes de prosseguir.
3. Determinar onda alvo:
   - Sem argumento: identificar proxima onda sem `_dag.md` completo na track ativa. Se todas tem DAG, informar e parar.
   - Com argumento: validar que onda existe e esta na pipeline.
4. Verificar pre-requisitos (v1.5.0+ — bloqueios canonicos):
   - Para `wave > 0`: ondas anteriores devem ter `_dag.md` completo + lentes modeladas (na track ativa, com fallback para trunk em branches).
   - Para `wave >= 2`: **Architecture Gate fechado** — pelo menos um `adr-NNN-*.md` com `status: accepted` em `{brain}/gates/architecture/` (em branch: precedencia `{brain}/gates/branches/{slug}/architecture/` com `_mode.md` valido sobre o trunk). Se ausente: bloquear com mensagem canonica:
     ```
     BLOQUEIO — Architecture Gate nao fechado.
       /dag {N} (N>=2) exige Architecture Gate fechado (forma congelada antes de modelar nucleo semantico).
       Acao: rodar `/gate-arch` apos Onda 1 completa e wave-review aprovado.
     ```
     Override: `metadata.yaml#tracks[<active>].overrides[]` categoria `gate_arch_bypass`, severidade `critical`, justificativa obrigatoria, TTL 14 dias.
   - Para `wave == 8` ou Phase 2: **Stack Gate fechado** — pelo menos um `adr-NNN-*.md` com `status: accepted` em `{brain}/gates/stack/` (em branch: precedencia `{brain}/gates/branches/{slug}/stack/` com `_mode.md` valido). Se ausente: bloquear com mensagem canonica:
     ```
     BLOQUEIO — Stack Gate nao fechado.
       /dag {Phase 2 | 8} exige Stack Gate fechado (materia congelada antes de validar e implementar).
       Acao: rodar `/gate-stack` apos Onda 7 completa e wave-review aprovado.
     ```
     Override: `gate_stack_bypass`, severidade `critical`, justificativa obrigatoria, TTL 14 dias.
   - Se falta algo: bloquear e listar lacunas. Sugerir acoes corretivas (ex: completar onda anterior, rodar gate).
5. Verificar idempotencia: se `_dag.md` da onda alvo ja existe com `status=completed`, oferecer:
   - Revisar (mostrar e perguntar se quer alterar via append-log).
   - Criar nova versao (append-log).
   - Cancelar.
6. Acionar o agente `decision-axes-gate` passando `wave: N`.
7. **Snapshot freshness gate (P16, ANTES do write):** invocar `/brain-map check`. Se reportar diff (`stale=true`), pausar e oferecer ao usuario: (a) `/brain-map rebuild` antes de prosseguir (recomendado), ou (b) prosseguir registrando `evidence.graph_snapshot.stale_at_read: true` (auditavel). Capturar `run_id` corrente e `consulted_at` ISO-8601.
8. O agente:
   - Carrega briefing + ondas anteriores + gates aplicaveis.
   - Carrega `_core/DECISION_AXES_BY_LENS.md` filtrando lentes da onda N.
   - Apresenta lente por lente, eixo por eixo, com recomendacao + risco + trade-offs.
   - Captura escolha humana por eixo.
   - Grava `_dag.md` no path resolvido pela track ativa, com `evidence.graph_snapshot.run_id` preenchido (P16, v1.2.0+).
8.5. **Verificacao pos-gravacao — a extracao vazia e ERRO, nunca resultado (v1.78.0+).** Reler o `_dag.md` **que acabou de ser gravado** (Bash/Grep, nao o que o agente acha que escreveu) e conferir:

   - `grep -c '^axis_id:' {path}` — contar os blocos de eixo efetivamente materializados.
   - Comparar com `summary.total_axes` declarado no proprio arquivo.
   - **`0` extraidos sobre `total_axes > 0` e ERRO de gravacao. NAO prosseguir para as lentes** — reportar e parar.
   - Divergencia diferente de zero (ex.: 12 extraidos, 15 declarados) tambem para: o agregado esta mentindo sobre as partes.

   > **Por que este passo existe.** Um extrator escrito contra a forma A, aplicado a forma B, devolve **zero linhas** — e zero e exatamente o que uma onda legitimamente sem eixos devolveria. **Sucesso e fracasso tem a mesma assinatura**, e um relatorio que diga "0/0 OK" e verde, vazio e formalmente correto sobre o conjunto vazio. A unica defesa e o cross-check contra um total **declarado independentemente**. Mesma disciplina que o `derive_dag.py` aplica ao catalogo desde a v1.74.0 (`axis_extraction_zero`).
   >
   > **Formato legado.** `_dag.md` anterior a v1.78.0 nao tem blocos `axis_id:` — o gate detecta a ausencia TOTAL de `axis_id` junto de blocos `#### Eixo:` presentes e trata como **formato legado**, com warning `legacy_dag_format`, sem bloquear. Legado nao e erro; ausencia de eixos num arquivo que se declara ter eixos, sim.

9. **Back-link reverso automatico** (conforme `_core/ANCHOR_RESOLUTION_PROTOCOL.md` Secao 13): apos `decision-axes-gate` gravar o `_dag.md` com `sources[]` (briefing + ondas anteriores + gates), invocar `/brain-map reverse-link-only` para back-fillar `consumers[]` nos artefatos referenciados. Operacao idempotente, sem human-gate.
10. Atualizar progresso da track ativa em `metadata.yaml#tracks` (v0.12.0+):
    - `tracks[<active>].current_phase: modeling` (se nao estava). `tracks[<active>].current_wave: <N>` (a onda do DAG).
    - Adicionar `<N>` em `tracks[<active>].dag_completed[]` se ainda nao consta (sem duplicar).
    - Atualizar `tracks[<active>].last_activity_at = <agora>`.
    - Se `tracks` ausente em metadata legado: auto-migrar conforme regra 7 do `schemas/project/metadata-schema.md` (mover qualquer progresso pre-existente para `tracks.trunk`, inicializar `tracks.branches: {}`, avisar usuario) antes de escrever. **Nao escrever** em `metadata.yaml#current_wave` global — esse campo foi removido em v0.12.0.
11. Apos conclusao:
    - Sugerir `/model` para iniciar a primeira lente da onda.
    - Sugerir `/wave-review N` apos onda completa.

## Pre-requisitos

- Projeto Dimmy iniciado (`metadata.yaml` presente).
- Briefing global existente.
- `active_track` resolvida.

## Achados devolvidos: entrada e fechamento (v1.98.0+)

O canal de devolucao (v1.76.0) foi desenhado **com o remetente e o vigia, e sem o destinatario**. Quem escreve `finding_state` e o revisor que **acabou de descobrir** o achado — e ele, por definicao, so pode escrever `aberto`. Quem **resolve** e uma onda posterior, um gate ou o SDD: invocacao diferente, agente diferente, **sem instrucao de voltar**. O enum tinha tres valores e **um unico alcancavel**.

Medido: **6 de 32** achados marcados `aberto` ja haviam sido fechados por trabalho posterior — **4 deles `high`**. E isso nao e acaso: *o trabalho posterior prioriza `high`, entao a classe com maior probabilidade de estar falsamente aberta e exatamente a que mais pesa em qualquer gate*. **O vies do erro e sempre na direcao que TRAVA a entrega.**

### Passo de ABERTURA (entrada obrigatoria)

Antes de comecar, consultar as arestas `finding_returned_to` cujos alvos estao no escopo desta execucao e **apresenta-las como entrada**. O snapshot as entrega — nao varrer.

O cross-check e obrigatorio (`_core/EMPTY_EXTRACTION_INVARIANT.md`): reportar **quantas devolucoes existem no escopo** ao lado de **quantas casaram o filtro**. Zero casadas com N existentes e **erro de leitura**, nunca ausencia de divida.

### Passo de FECHAMENTO (tres saidas, obrigatorio escolher uma)

Ao terminar, para **cada acao** de cada achado apresentado na abertura, declarar:

- **`absorvido`** — com o artefato/secao que a absorveu (`closes_findings[]` no proprio artefato produtor);
- **`recusado`** — com racional registrado (sem ele o motor **normaliza para `aberto`**: recusa sem racional e omissao com aparencia de decisao);
- **`aberto`** — **com a razao de nao ter dado**. Esta terceira saida e a que impede o passo de virar teatro: nao dar conta e legitimo; **nao dizer nada nao e**.

**O estado e da ACAO, nao do achado.** Um achado com tres acoes tem tres donos, e `finding_state` e **derivado**: `absorvido` quando todas fecham, `parcial` quando algumas, `aberto` quando nenhuma.

## Notas

- DAG nao decide eixos transversais (Architecture Gate / Stack Gate). Esses ficam read-only no DAG.
- Phase 2 herda DAG da Fase 1 — usar `/dag` em modo Phase 2 nao reabre eixos, apenas confirma a heranca.
- Mudancas em eixos ja decididos viram append-log em `_dag.md`, com timestamp e justificativa.
- Em branch: cada eixo do `_dag.md` recebe `mode: inherited | reopened | independent`. `extend` = eixo novo nao presente no trunk (independent) ou herdado sem alteracao (inherited) — 1 etapa human-gate. `reopen` = eixo do trunk reaberto (reopened) — 2 etapas human-gate; severidade `critical` em `branch-manifest.md#canonical_divergences.dag_axis_reopened[]`. Reabertura silenciosa (sem registro) e detectada pelo `wave-reviewer` como `dag_drift_from_canonical`.
