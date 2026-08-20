---
description: "Gera spec de fatia no pipeline SDD. Aciona os agentes SDD para produzir spec de comportamento, decisoes locais, e contrato de fatia."
argument-hint: "[<slice-id do mapa, ex. F3> | nome da fatia (legado)] [--stochastic]"
non_user_invocable: false
protocol_skill_role: public_invocable
allowed-tools: [Read, Write, Edit, Glob, Grep, Bash]
---

# /spec — Geracao de Spec de Fatia

## Contexto

O usuario quer gerar a spec de uma fatia no pipeline SDD.

## Fecho: os slugs que a spec PROMETE existem? (v1.97.0+)

As ancoras `covers` resolvem por **slug de heading** quando a spec nao declara ids de bloco. Existe convencao canonica (`scenario-{id}`, `invariant-{id}`, `slo-{id}`, `ac-{id}`, `dod-{id}`), o escritor de `covers` a sintetiza incondicionalmente, e **nada a declarava ao autor da spec nem a verificava no momento em que a spec e escrita**.

**O erro nasce aqui e so e observavel duas fases adiante.** Medido: o `/task` gerou 8 tasks e o `check` acusou **16 arestas broken** — as tasks estavam certas, o **alvo** e que nao emitia os slugs. Uma spec com headings bare produz 12 slugs; a irma, com heading narrativo em crase e dez invariantes numa **tabela**, produz **zero**. E o `/spec` roda `brain-map check`, que **passa** — porque as tasks que referenciarao os slugs ainda nao existem. O defeito atravessa um `/spec-review` completo e um `/plan` inteiro sem poder ser visto.

**O custo cresce com a qualidade da escrita:** e o autor que capricha no titulo que se afasta da forma bare.

**Antes de encerrar**, para cada `id` que a spec declara (BDD, invariante, SLO, criterio de aceitacao, item de DoD), verificar que o slug canonico **existe** — como heading emitido **ou** como id de bloco no frontmatter, que o motor indexa desde a v1.93.0/v1.97.0. Faltando, **nomear a forma exata que falta** (`### Scenario F23-BDD-3` produz `#scenario-f23-bdd-3`), nunca so "a ancora nao resolve".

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

## Fecho: cada id declarado existe como SLUG emitido (v1.104.0+)

**O defeito, e a distancia entre onde ele nasce e onde aparece:** o escritor de `covers` no `/task` **sintetiza** o slug da ancora a partir do id declarado na spec (`AC-3` -> `#ac-ac-3`, `INV-2` -> `#inv-2`). Nada obriga a spec a **emitir** aquele slug como heading real. Medido: **16 ancoras quebradas** cuja culpa era do **alvo**, nao de quem ancorou — e o erro nasce no `/spec` e so e observavel no `/task`, tipicamente dias depois, quando ele ja se multiplicou por todas as tasks da fatia.

**O fecho e uma comparacao de conjuntos, sobre um arquivo que acabou de ser escrito:**

```
declarados = ids de acceptance_criteria[], definition_of_done[], invariants[], slos[], bdd_scenarios[]
emitidos   = slugs de heading efetivamente presentes no corpo
declarados - emitidos  ->  BLOQUEIA o fecho da spec
```

**Por que bloqueia e nao avisa.** Um id declarado sem slug emitido **nao e uma spec incompleta — e uma spec que produz ancoras quebradas em todas as tasks que a consumirem**. O custo de corrigir agora e uma linha de heading; o custo de corrigir depois e reabrir N tasks e o grafo.

E a regra composta com o `anchor_id_for()` do motor (v1.97.0): **uma regra, dois consumidores** — quem emite e quem indexa derivam o slug pela mesma funcao, entao o fecho confere exatamente o que o indexador vai procurar.

## Delivery Decomposition Gate — a fatia vem do mapa (v1.138.0+)

**Antes de acionar o `sdd-slice`, resolver a fatia contra `sdd/_decomposition/_map.md`** (track ativa, fallback trunk).

| Estado | Comportamento |
|---|---|
| **Mapa existe e a fatia esta nele** | segue; o `sdd-slice` recebe as unidades da fatia como escopo |
| **Mapa existe e a fatia NAO esta** | **BLOQUEIA** com `slice_outside_map` (`medium`) e oferece `/decompose add <slice-id>` |
| **Mapa nao existe** (legado) | **avisa e segue**, exatamente como antes; emite `delivery_decomposition_absent` (`medium`) uma vez |

**Por que bloqueia, e por que o caminho rapido REGISTRA em vez de contornar.** Um mapa que se contorna sem registro deixa de ser denominador com o tempo — e um denominador que envelhece sem avisar e pior que nenhum, porque induz confianca. O `/decompose add` acrescenta a fatia ao mapa **com racional de fronteira**, o que a torna parte do universo em vez de excecao a ele.

> **A cura e sempre acrescentar ao mapa, nunca desligar o mapa.** Fatia que aparece depois e legitima — produtos mudam. O que nao pode e ela existir **fora** da contagem que decide se o produto esta pronto.

**Sem mapa, nada disso roda.** Projeto anterior a v1.138.0 opera como sempre operou, e o aviso sai **uma vez** — aviso repetido por invocacao treina o operador a ignora-lo.

### As unidades da fatia sao o universo da spec (v1.139.0+)

Resolvida a fatia no mapa, **as `units[]` que o mapa lhe atribuiu sao o universo da spec** — e o `sdd-slice` passa a declarar a cobertura contra elas:

```yaml
slice_unit_coverage:
  universe_source: "sdd/_decomposition/_map.md#F{n}.units"
  universe_size: {N}              # unidades atribuidas a esta fatia
  addressed: [string]             # unit_id efetivamente endereçados por anchor_refs/non_goals
  unaddressed: [{unit_id, reason}]  # razao OBRIGATORIA
```

**Esta e a pergunta que o momento seguinte nao responde.** O denominador do `/plan` sao os **ids que a spec declarou** — ele mede se as tasks cobrem a spec. Este mede se **a spec cobre a fatia**. *Uma spec que esqueceu uma unidade tem cobertura perfeita das tasks sobre o que ela lembrou* — e e exatamente a lacuna que atravessa os dois momentos se so um existir.

- **`slice_unit_unaddressed`** (`high`): unidade `disposition: core` atribuida a esta fatia, ausente de `anchor_refs` e de `non_goals`, **sem razao**. `high` porque a unidade foi **decidida no gate** como pertencente a esta fatia — ignorá-la em silêncio desfaz uma decisão humana.
- **Sem mapa**: `slice_unit_coverage: null`, e a spec opera como antes.


## Instrucoes

1. Resolver o contexto do projeto lendo `metadata.yaml`.
2. Verificar pre-requisitos: modelagem completa (ou ao menos as ondas relevantes) e substrato consolidado.
3. **Phase 2 gate (v1.1.0+, inherited handling refinado em v1.4.2+):** se o Stack Gate da track ativa esta fechado (`gates/stack/` populado) e a fatia consome qualquer das 15 lentes elegiveis a Phase 2 (Lentes 3, 7, 8, 10, 11, 12, 13, 17, 21, 22, 23, 25, 26, 31, 32), verificar `metadata.yaml#tracks[<active>].phase_2_completed`:
   - **`phase_2_completed: true`** → prosseguir.
   - **`phase_2_completed: inherited`** (apenas em branches): verificar `tracks.trunk.phase_2_completed`:
     - Trunk tem `phase_2_completed: true`: prosseguir (branch herda Phase 2 completo do trunk legitimamente — v1.4.2+ fechamento contratual; antes da v1.4.2 esse caso bloqueava incorretamente).
     - Trunk tem `false` ou ausente: bloquear (branch nao pode herdar de trunk que nao completou Phase 2).
   - **`phase_2_completed: false`** ou ausente em trunk → bloquear com:
     ```
     BLOQUEIO — Phase 2 nao executada na track ativa.
       Stack Gate fechado em <data>, mas as 15 lentes elegiveis ainda estao em versao agnostica.
       Esta fatia consome <lista das lentes elegiveis tocadas pela fatia>.
       Acao recomendada antes de /spec:
         /phase2 all      # reprocessa todas as 15 lentes com stack concreta.
       Pular Phase 2 produz spec sobre modelagem agnostica — anchors podem virar stale
       quando Phase 2 rodar depois (ver _core/ANCHOR_RESOLUTION_PROTOCOL.md status
       'stale_by_phase2_reprocessing').
     Override possivel respondendo:
       OVERRIDE-PHASE2: <justificativa explicita>
     Override fica registrado no header da spec (campo override_log[]).
     ```
   - Se Stack Gate ainda nao foi executado: nao bloquear (a fatia e legitimamente agnostica nesta etapa). Apenas registrar warning leve.
4. Se substrato nao existe, acionar `sdd-substrate` primeiro para consolidar.
5. **Snapshot freshness gate (P16, ANTES do write):** invocar `/brain-map check`. Se reportar diff (`stale=true`), pausar e oferecer ao usuario: (a) `/brain-map rebuild` antes de prosseguir (recomendado), ou (b) prosseguir registrando `evidence.graph_snapshot.stale_at_read: true` (auditavel). Capturar `run_id` corrente de `_graph/index.yaml` e `consulted_at` ISO-8601 — `sdd-slice` DEVE incluir `evidence.graph_snapshot.run_id` no frontmatter de delivery-cut e slice-spec gerados.
6. Acionar `sdd-slice` para definir o recorte da fatia. **(v1.52.0+)** o `sdd-slice` §4.3 consolida os **contratos transversais canonizados** que a fatia toca (`core/security/`, `core/system-planes/`, `core/data-vision/`, `core/harness/` quando canonizados), liftando as medidas empiricas (P0 de seguranca, failure modes de plane, contratos de sinal, contratos de harness) para dentro dos criterios de aceite/invariantes/DoD — a verdade transversal entra no tempo de spec, nao so no review de codigo. Graph-first e opt-in.
7. O agente produz:
   - Spec de Comportamento (cenarios BDD, pre/pos-condicoes).
   - Decisoes Locais (decisoes de implementacao dentro da fatia).
   - Contrato da fatia (interface, dependencias, invariantes).
8. **Detecao de fronteira estocastica (v1.5.0+) — disparo automatico de `sdd-stochastic`:** apos `sdd-slice` produzir o recorte, verificar se a fatia toca componente estocastico (LLMs, agentes, embeddings, classificadores aprendidos, modelos de ML). Sinais de detecao (qualquer um dispara):
   - `slice-spec.stochastic_boundary.has_stochastic_component: true` declarado pelo `sdd-slice`.
   - Anchor em Lente 21 (Harness AI) — `anchor_refs.nfr_refs[]` ou `manual_edges[]` apontando para `modeling/wave-6/lens-21-*.md`.
   - Anchor em ADR de Stack Gate sobre LLM/vector store/modelo (busca via grafo `edges_by_type[depends_on]` filtrado por sources em `gates/stack/`).
   - Termo explicito da spec: `LLM`, `agent`, `embedding`, `RAG`, `classifier`, `model inference` no `name` ou `description` do delivery-cut/slice-spec.

   Em deteccao: acionar `sdd-stochastic` na sequencia, passando `slice-spec` como contexto. Output: `stochastic_boundary` populado dentro da slice-spec com 5 artefatos obrigatorios (contrato de saida, golden dataset, evals, guardrails, plano de degradacao). Quando NENHUM sinal: registrar `stochastic_boundary.has_stochastic_component: false` explicitamente — ausencia silenciosa do campo bloqueia `/plan` posteriormente.

   Sem deteccao automatica + deteccao manual pelo operador: usuario pode forcar `sdd-stochastic` via flag `--stochastic` no argumento da skill (ex.: `/spec pagamentos --stochastic`).
9. Gravar em `{slug}-brain/sdd/deliveries/` (resolvendo path via `metadata.yaml#active_track` — trunk ou branch — conforme `_core/ACTIVE_TRACK_RESOLUTION.md`), com `evidence.graph_snapshot` preenchido em delivery-cut e slice-spec (P16, v1.2.0+).
10. **Back-link reverso automatico** (conforme `_core/ANCHOR_RESOLUTION_PROTOCOL.md` Secao 13): apos `sdd-slice` gravar a spec com novos `sources[]` e `anchor_refs.{kind}_refs[]`, invocar `/brain-map reverse-link-only` para back-fillar `consumers[]` nos artefatos-alvo (lentes, ADRs, contratos referenciados). Operacao idempotente, sem human-gate.
11. Acionar `/brain-map check` para verificar `status` das ancoras criadas — `broken` bloqueia entrega da spec; `stale` exige reabrir destino.
12. **Atualizar progresso da track ativa em `metadata.yaml#tracks` (v0.12.0+):**
    - **`sdd_progress.deliveries_spec` NAO e incrementado a mao (v1.34.0+).** O contador e DERIVADO do grafo pelo `brain-map` (conta os nodes `sdd:slice-spec-*`) no proximo `rebuild` — NAO fazer `+= 1` aqui. Elimina o drift de contadores (ver `agents/sdd/sdd-slice.md` passo 5 + `schemas/_graph/sqlite-schema.md`).
    - `tracks[<active>].current_phase: sdd` (se nao estava).
    - `tracks[<active>].last_activity_at = <agora>`.
    - Se `tracks` ausente em metadata legado: auto-migrar conforme regra 7 do `schemas/project/metadata-schema.md` antes de escrever. **Nao escrever** em campos globais removidos em v0.12.0.
13. Apos pipeline completo, sugerir ao usuario rodar `/spec-review` antes de `/plan` ou `/task`.
