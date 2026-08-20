---
description: "Avanca modelagem de lente especifica ou onda inteira. Aciona o agente da lente correspondente seguindo a pipeline de ondas e respeitando predecessoras + DAG da onda."
argument-hint: "[numero da lente (ex: 1) ou numero da onda (ex: onda 0) ou 'next' para proxima]"
non_user_invocable: false
protocol_skill_role: public_invocable
allowed-tools: [Read, Write, Edit, Glob, Grep, Bash]
---

# /model — Modelagem de Lente ou Onda

## Contexto

O usuario quer avancar a modelagem do projeto, seja uma lente especifica ou uma onda inteira. Cada onda tem um Decision Axes Gate (DAG) como pre-requisito: `_dag.md` deve existir com `status=completed` antes que as lentes da onda sejam modeladas.

## Instrucoes

1. Resolver o contexto do projeto lendo `metadata.yaml`.
2. **Active track resolution:** ler `metadata.yaml#active_track`. Se ausente: auto-migrar para `{ type: trunk, set_at: <agora>, set_by: model-skill, prior_track: null }` e avisar. Reportar a track ativa antes de prosseguir.
3. Verificar readiness do briefing (se primeira modelagem).
4. Interpretar o argumento:
   - **Numero de lente (ex: `1`, `24`):** Modelar a lente especifica.
   - **Numero de onda (ex: `onda 0`, `wave 2`):** Modelar todas as lentes da onda em sequencia.
   - **`next`:** Identificar a proxima lente ou onda pendente e modelar.
   - **Sem argumento:** Mostrar status da pipeline e perguntar o que modelar.
5. Verificar predecessoras: se a lente tem predecessoras nao concluidas, alertar.
6. **Verificar DAG da onda:** identificar a onda da lente alvo. Resolver path do `_dag.md` na track ativa:
   - `type=trunk`: `{brain}/modeling/wave-{N}/_dag.md`
   - `type=branch`: `{brain}/modeling/branches/{slug}/wave-{N}/_dag.md`
   - Se `_dag.md` ausente ou `status != completed`: bloquear e sugerir `/dag {N}` antes de prosseguir.
6.1. **Architecture Gate gate (v1.5.0+) — bloqueia Onda 2+:** se onda alvo `>= 2`, verificar que Architecture Gate esta fechado:
   - Resolver path canonico: `{brain}/gates/architecture/`. Em branch com gate em modo `extend`/`reopen`, considerar tambem `{brain}/gates/branches/{slug}/architecture/` (precedencia branch sobre trunk).
   - Esperado: pelo menos um `adr-NNN-*.md` com `status: accepted` cobrindo as 6 dimensoes canonicas (estilo, topologia, superficies, tenancy, AI, organizacao de codigo). Verificacao read-only via `/brain-query` (ou Glob como fallback). Em branch, `_mode.md` deve declarar `mode` valido (`extend` ou `reopen`).
   - Se ausente ou incompleto: bloquear com mensagem:
     ```
     BLOQUEIO — Architecture Gate nao fechado.
       Onda {N} exige Architecture Gate fechado (forma congelada antes de modelar nucleo semantico).
       Ondas dependentes: 2-7 + Phase 2 + Onda 8.
       Acao: rodar `/gate-arch` apos Onda 1 completa (lens-20, lens-28, lens-16) e wave-review aprovado.
     ```
   - Override: usuario pode forcar com confirmacao explicita registrada em `metadata.yaml#tracks[<active>].overrides[]` (categoria `gate_arch_bypass`, severidade `critical`, justificativa obrigatoria, TTL 14 dias). Nao default.
6.2. **Stack Gate gate (v1.5.0+) — bloqueia Phase 2 e Onda 8:** se onda alvo e `phase-2` ou `8`, verificar que Stack Gate esta fechado:
   - Resolver path canonico: `{brain}/gates/stack/`. Em branch com gate em modo `extend`/`reopen`, considerar tambem `{brain}/gates/branches/{slug}/stack/`.
   - Esperado: pelo menos um `adr-NNN-*.md` com `status: accepted` declarando stack concreto (linguagens, frameworks, infra, IaC, ferramentas). Em branch, `_mode.md` valido.
   - Se ausente ou incompleto: bloquear com mensagem:
     ```
     BLOQUEIO — Stack Gate nao fechado.
       {Phase 2 | Onda 8} exige Stack Gate fechado (materia congelada antes de validar e implementar).
       Ondas dependentes: Phase 2 (reprocessamento de 15 lentes com stack concreta) + Onda 8 (tests, evolution, analytics, support).
       Acao: rodar `/gate-stack` apos Onda 7 completa (lens-23, lens-25, lens-19) e wave-review aprovado.
     ```
   - Override: mesma politica do Architecture Gate (`gate_stack_bypass`, severidade `critical`, justificativa obrigatoria, TTL 14 dias).
7. Acionar o agente da lente correspondente (ex: `lens-24` para Lente 24). O agente le `_dag.md` como input estruturado e modela dentro do escopo das decisoes ja tomadas — nao reabre eixos.
7.1. **Combinacao anti-padrao ou invalida — o portao e AQUI (v1.88.0+).** Quando o agente da lente devolve, no output, uma combinacao de eixos marcada `anti-padrao` ou `invalida` pelo `axis-cross` do portal, **o ORQUESTRADOR** apresenta ao operador e captura a decisao: (a) revisar o DAG e ajustar uma das opcoes (recomendado), (b) aceitar com override forte, registrando racional detalhado em `decisions[]` — o override gera finding `high` no `wave-reviewer` —, ou (c) cancelar a lente. So entao a lente e re-invocada com a decisao como entrada.

   **Por que estava no lugar errado.** Ate a v1.87.0 os trinta e dois agentes de lente traziam a instrucao *"PAUSAR e apresentar ao operador"* dentro do proprio fluxo. **Um subagente nao suspende para entrada humana** — ele executa e retorna texto. O resultado nao era uma pausa que falhava ruidosamente: era o agente **seguindo e gravando**, com a combinacao anti-padrao ja materializada no substrato, e nada sinalizando que um portao fora pulado. Ver `_core/AGENT_INVOCATION_BOUNDARY.md`.

8. **Snapshot freshness gate (P16, ANTES do write):** invocar `/brain-map check`. Se reportar diff (`stale=true`), pausar e oferecer ao usuario: (a) rodar `/brain-map rebuild` antes de prosseguir (recomendado), ou (b) prosseguir registrando `evidence.graph_snapshot.stale_at_read: true` no output (auditavel). Capturar `run_id` corrente de `_graph/index.yaml` e `consulted_at` ISO-8601. O agente da lente DEVE incluir este `evidence.graph_snapshot.run_id` no frontmatter do output.
9. O agente produz output estruturado conforme schema da lente, com `evidence.graph_snapshot` preenchido (P16, v1.2.0+).
9.1. **Se o agente NAO produziu — o DISCO e a autoridade (v1.81.0+).** O passo 9 afirma que o agente produz o output; nao havia ramo para "nao produziu" ou "produziu parcialmente". Apos falha, timeout ou relatorio truncado de um agente de lente: **medir o disco** (`Glob` no path resolvido pela track + ler o frontmatter do que existir) **antes** de re-despachar, refazer ou reportar progresso ao operador. Um agente pode morrer anunciando pouquissimo progresso com a lente **completa** no disco — e refazer por cima destroi trabalho bom. Vale o mesmo criterio do passo 9.5: **medir, nunca estimar**; ali o instrumento e `wc -c`, aqui e `Glob` + frontmatter.

9.4. **Parada como desfecho de PRIMEIRA CLASSE (v1.79.0+).** Quando um bloqueio canonico dispara (`BLOQUEIO —`), registrar `summary.halted: {at_gate, reason, at}` **no artefato que ABRIU o trabalho** — o `_dag.md` da onda corrente, ou o bloco da track em `metadata.yaml` — e nao apenas na mensagem ao operador. Uma parada que vive so na mensagem some do registro: quem consultar o estado depois nao distingue "nunca comecou" de "comecou e parou no gate". **O estado corrente de um item vive no artefato que o FECHOU; a parada, no que o ABRIU.**

   > **Vocabulario canonico unico:** `BLOQUEIO —` e a forma de parada em skills **e** em agentes. Ate a v1.78.0 as skills usavam `BLOQUEIO —` e o `decision-axes-gate` — que e quem efetivamente grava — usava `ABORT:`, uma forma que nenhuma skill emitia. Duas gramaticas para o mesmo desfecho tornam a parada nao-greppavel.

9.5. **Gate de fragmentacao PRE-WRITE (P17+P19, v1.74.0+).** Antes de gravar, **medir** o conteudo com `wc -c` (esta skill tem `Bash`) — nunca estimar por leitura. Se o resultado atinge o gatilho canonico de **50 kB** (`_core/COHESIVE_FRAGMENTATION_PROTOCOL.md`), fragmentar pelo eixo canonico declarado no schema da lente **ANTES** de gravar (indice + partes com frontmatter contratual), e so entao seguir para o passo 10. **Nunca gravar monolito acima do gatilho.** Razao: o gatilho e automatico e o remedio e do produtor — uma capacidade que mede o estouro DEPOIS de gravar entrega um monolito mais um aviso, e a fragmentacao passa a custar uma reescrita. O hook `PostToolUse` continua medindo e devolvendo o numero no pos-write como rede de seguranca, mas a rede nao substitui o gate: quando ela dispara, o monolito ja existe.
10. Gravar output no path resolvido pela track ativa:
   - `type=trunk`: `{brain}/modeling/wave-{N}/lens-{NN}-{slug}.md`
   - `type=branch`: `{brain}/modeling/branches/{branch-slug}/wave-{N}/lens-{NN}-{slug}.md`
11. Atualizar progresso da track ativa em `metadata.yaml#tracks` (v0.12.0+):
    - `tracks[<active>].current_phase: modeling`, `tracks[<active>].current_wave: <N>`. Atualizar `last_activity_at`.
    - Quando a ULTIMA lente de uma onda fecha (ex.: lens-15 fechando Onda 0): adicionar `<N>` em `tracks[<active>].waves_completed[]` (sem duplicar).
    - Se `tracks` ausente em metadata legado: auto-migrar conforme regra 7 do schema antes de escrever.
12. **Back-link reverso automatico** (conforme `_core/ANCHOR_RESOLUTION_PROTOCOL.md` Secao 13): apos cada lente gravar com novos `sources[]`/`manual_edges[]`, invocar `/brain-map reverse-link-only` para back-fillar `consumers[]` nos artefatos-alvo (ondas anteriores, gates, DAG). Quando modelar onda inteira, invocar uma unica vez ao final da onda para amortizar custo. Operacao idempotente, sem human-gate.
13. Acionar `/brain-map` (rebuild) para atualizar o mapa do Brain + snapshot do grafo.
14. **Apos onda completa** (todas as lentes da onda modeladas): sugerir `/wave-review {N}` para revisao semantica antes de avancar para proxima onda.

## Destilacao da onda como pre-passo (v1.133.0+)

Antes de `/dag N`, a onda pode (e deve, em briefing grande) passar por `/wave-distill N`:

```
/wave-distill N  ->  [gate de recorte]  ->  substrate  ->  verdict
   ->  [/abstraction-foresight N]  ->  /dag N  ->  /model N  ->  /wave-review N
```

O que isso muda **aqui**: cada agente de lente ganha, no passo **4-bis**, o conjunto de alvos que declaram aquela lente, e passa a devolver `distillation_coverage` no output. O `/model` **nao muda de forma** — continua invocando uma lente por invocacao, em sequencia.

**O que o `/model` passa a conferir no passo 9 (output):**

- Ha inventario e a lente devolveu `distillation_coverage: null` -> avisar: a lente ignorou o universo declarado.
- Ha alvo do universo em `targets_not_addressed[]` **sem razao** -> avisar. *Um alvo nao enderecado sem razao e indistinguivel de um alvo esquecido* — e e essa diferenca que o `coverage_gaps` do `/wave-review` vai medir depois.

**Sem inventario nada disso roda**, e o `/model` opera como sempre operou. A ausencia e informada **uma vez, no inicio da onda**, e nao se repete a cada lente — aviso repetido por lente treina o operador a ignora-lo.

## Pipeline de Ondas

```
Onda 0: DAG → lens-24 → lens-02 → lens-15 → /wave-review 0
Onda 1: DAG → lens-20 → lens-28 → lens-16 → /wave-review 1
  ═══ ARCHITECTURE GATE ═══
Onda 2: DAG → lens-01 → lens-04 → lens-11 → /wave-review 2
Onda 3: DAG → lens-22 → lens-14 → lens-03 → lens-27 → /wave-review 3
Onda 4: DAG → lens-10 → lens-12 → lens-09 → /wave-review 4
Onda 5: DAG → lens-05 → lens-31 → lens-06 → lens-07 → lens-29 → /wave-review 5
Onda 6: DAG → lens-13 → lens-21 → lens-17 → /wave-review 6
Onda 7: DAG → lens-23 → lens-25 → lens-19 → /wave-review 7
  ═══ STACK GATE ═══
Fase 2 + Onda 8: DAG → lens-08 → lens-18 → lens-26 → lens-30 → /wave-review 8
```

## Pre-requisitos

- Projeto Dimmy iniciado (`metadata.yaml` presente).
- Briefing global existente.
- `active_track` resolvida.
- `_dag.md` da onda alvo existente com `status=completed`.
- **Architecture Gate fechado** quando onda alvo `>= 2` (v1.5.0+).
- **Stack Gate fechado** quando onda alvo e `phase-2` ou `8` (v1.5.0+).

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

- Se a lente tenta reabrir eixo decidido no DAG: bloquear com referencia ao append-log do `_dag.md`.
- Em branch: leitura comparativa pode usar trunk como canonico, mas escrita sempre na track ativa.
- DAG ausente → `/dag {N}` antes de modelar.
- Onda completa sem `/wave-review` → recomendado, nao obrigatorio (mas wave-reviewer pode bloquear `/dag` da proxima onda se tiver `critical` sem override).
