# Schema: core/component-orchestration/ — Component Orchestration Artifact

**Tipo:** Schema canônico para artefatos materializados pelo agente `component-orchestration-writer` em `core/component-orchestration/{process}/`.
**Introduzido em:** v1.62.0
**Consumidor primário:** `component-orchestration-writer` (escritor); `briefing-ingest --from-core` / `/canonize` (quando o operador canoniza um mapa); as lentes consumidoras após canonização — **primária** `lens-13-orchestration` (whole-substrate); **secundárias (quando aplicável)** `lens-11-events`, `lens-04-behavior`, `lens-01-domain`, `lens-22-systems`.
**Skill de metodologia:** `skills/component-orchestration-method/SKILL.md` (fonte da verdade: os 5 stages O1-O5, outputs, deferral ao DAG, boundary map, verificação).
> **`deferred_axes[]` passa a ser CONFERIVEL (v1.94.0+).** O campo aponta eixos de DAG desde que existe, e **nada podia dizer se o eixo apontado existe**: um deferral para um `axis_id` inexistente — por erro de digitacao, por rotulo reescrito, por eixo que saiu do Portal — era **indistinguivel** de um deferral legitimo. O campo prometia fechar um laco (*"isto vai ser decidido na modelagem"*) e nao tinha com o que fecha-lo.
>
> O indice derivado `_core/DECISION_AXES_INDEX.md` (gerado por `/derive-dag` junto com o DAG) e o registro consultavel. Todo `axis_id` de `deferred_axes[]` resolve nele; o que nao resolver e **`deferred_axis_unresolvable`** — e a cura depende do caso: id errado se corrige, eixo removido do Portal significa que **o deferral perdeu o destino** e precisa de outro dono.
>
> **`source` no indice e o que torna a reescrita de rotulo legivel.** O `axis_id` deriva do par (lente, rotulo), entao reescrever o rotulo **muda o id**. Com a fonte ao lado, o diff do indice mostra `id_velho -> id_novo` **na mesma fonte** — a reescrita para de parecer *"um eixo sumiu e outro nasceu"*, que e como ela aparecia antes.


---

## Natureza (o que distingue este artefato)

Component Orchestration é o **mapa da saga de negócio cross-componente de UM processo ponta-a-ponta**: decompõe o produto nos componentes que o processo atravessa (1:1 aos bounded contexts), desenha a ordem de execução, os dados que trafegam entre componentes, os guards condicionais, o tratamento de erro/retry por passo, os pontos HITL e a **máquina de estado do processo** (a saga + compensações). Vive na altitude do briefing/pré-modelagem, é **product-wide** (a saga cross-componente de um processo, não a decupagem de uma feature), e existe para que "a modelagem não deixe a brecha" — o produto chega à Lente 13 já decomposto em componentes + fluxo, não como uma frase de briefing que a modelagem tem que adivinhar.

O exemplo canônico: uma compra online = validar pedido → verificar estoque → processar pagamento → gerar nota fiscal → organizar entrega → enviar confirmação, com a **entrega gated pelo pagamento aprovado**. Isso é uma frase no briefing — mas explode numa saga de 6 componentes com ordem, dados entre eles, um guard condicional (entrega só após pagamento), retries (o gateway de pagamento pode falhar), compensações (estornar se a nota falhar) e estado (`pending → paid → invoiced → shipping → confirmed`).

- **vs `solution-design`:** aquele decupa o **algoritmo de UMA feature** DENTRO de um componente (per-feature, hard-guarded por `solution_design_scope_creep`); este mapeia a saga **ENTRE componentes** (product-wide, através de várias features). O solution-design responde "como esta feature é construída?"; este responde "quais componentes participam deste processo e em que ordem/fluxo?".
- **vs `architecture-vision`:** aquele é topologia macro **estática** (9 dims × 14 planes, força de trabalho agêntica); este é a saga de negócio **dinâmica**. Consulta a architecture-vision para os bounded contexts — **não redesenha** a topologia.
- **vs a Lente 13 (P3):** a Lente 13 (Orquestração) é a **dona downstream** da modelagem de orquestração. Este mapa a **ALIMENTA** (`non_binding_upstream`) e **defere** a ela os eixos de modelagem (modelo de coordenação, saga-orchestration, granularidade de máquina de estado) — NUNCA os decide. A modelagem MODELA a orquestração; o mapa só a pré-monta.
- **vs `harness`/`system-planes`:** passo agêntico entrega a especificidade cognitiva ao harness (não duplica as 9 dimensões); passo que cruza fronteira referencia um plane (não redesenha os 14).

---

## Header canônico (frontmatter obrigatório)

Todo arquivo em `core/component-orchestration/**/*.md` declara header especializado. O header base de `core_artifact` é reconhecido pelo hook `brain_reverse_link_hook.py` (que remapeia via `CANONICAL_TOPIC_REMAP["component-orchestration"] = "component_orchestration"`) e **não é re-injetado** (o header já declara `canonical_topic`/`core_artifact_id`; o hook só atualiza `last_updated_at`). O segmento extra `{process}` no path é tratado nativamente pelo hook (`canonical_topic = parts[0]` após `core/`).

```yaml
---
core_artifact_id: "component-orchestration-{process}-{run-id}-{file_kind}-{nanoid-curto}"
canonical_topic: "component_orchestration"        # remap component-orchestration -> component_orchestration (v1.62.0+)
file_kind: "component_orchestration_readme | component_orchestration_recon | component_orchestration_map | component_orchestration_stack_signals"
orchestration_run_id: "2026-07-19T14-32-09Z"      # fs-safe: get_timestamp.py, +00:00 -> Z, ':' -> '-'
process_target:                                    # o PROCESSO mapeado (ponta-a-ponta, não um substrato inteiro)
  process_slug: "order-checkout"                   # o namespace {process} da pasta
  process_statement: "..."                         # o processo em uma frase
  source_anchor: "briefing/parts/...#processo | core/product-vision/...#processo"
non_binding_upstream: true                         # invariante — os gates congelam, não este mapa
immutable_run: true                                # invariante — rodadas datadas não sofrem refresh in-place
superseded_items: []                            # v1.90.0+ — a UNICA excecao admitida a imutabilidade,
                                                #   porque NAO altera o conteudo: aponta para fora dele.
                                                #   [{item_ref, superseded_by: "_errata.md#{ancora}"}]
                                                #   Sem ela, quem abre a rodada DIRETAMENTE (o caso natural,
                                                #   ja que e ela que as arestas citam) le o item errado e nao
                                                #   tem como saber que existe correcao.
                                                #   Ver `_core/CORE_FOLDER_PROTOCOL.md#errata-de-rodada-imutavel-v1900`.
# --- campos só em component_orchestration_map ---
components:                                         # O1: os componentes que o processo atravessa (1:1 aos bounded contexts)
  - id: "payment"
    bounded_context_ref: "core/architecture-vision/...#pagamentos | lens-01-domain#pagamentos"
    responsibility: "processar a cobrança e confirmar/negar"
    io_contract: "in: {order_id, amount, method} -> out: {payment_id, status}"
orchestration:                                      # O2/O3/O4: a espinha da saga — os passos ordenados com dados, guard, retry, erro
  - step_id: "S3"
    from: "order"
    to: "payment"
    data: "{order_id, amount, method}"             # O3: o contrato de dados do edge
    guard: "order.status == validated && stock.reserved"   # O4: o guard condicional (null se incondicional)
    retry_policy: "3x backoff exponencial; idempotency-key por order_id"   # O4: retry automático
    on_error: "compensar: liberar reserva de estoque; estado -> payment_failed"   # O4: tratamento de erro
process_state:                                      # O5: a máquina de estado da saga (a razão-de-ser vs um fluxograma)
  states: ["pending", "paid", "invoiced", "shipping", "confirmed", "payment_failed", "cancelled"]
  transitions:
    - { from: "pending", to: "paid", on: "payment.approved" }
  compensations:                                    # rollback: o que desfazer quando um passo falha
    - { on_failure_of: "invoice", action: "estornar pagamento; estado -> cancelled" }
hitl_points: []                                     # pontos de intervenção humana: [{at_step, authority_class, condition}]
open_decisions: []                                  # P0 técnico/produto -> card (reusa deepen-opacity-classes)
deferred_axes: []                                   # eixo de DAG de lente (coordenação/saga/estado) -> deferido (lens-NN#eixo), NÃO decidido
coordination_lean: "orchestrated | choreographed | mixed"   # lean NÃO-vinculante (deferido à Lente 13/11)
# --- campos base de core_artifact (reconhecidos pelo hook; não re-injetados) ---
type: core_artifact
core_kind: freeform
created_at: "ISO-8601"
last_updated_at: "ISO-8601"
briefing_version_at_creation: "X.Y.Z"
briefing_version_at_last_update: "X.Y.Z"
pointed_from_briefing: false                        # PARA na materialização; vira true só após /canonize
pointed_from_anchors: []
---
```

## Campos obrigatorios por `file_kind` (v1.91.0+)

O header acima e **um so**, mas os arquivos que ele governa **nao sao da mesma especie**. O `README.md` do topico e um **indice vivo** — ele existe antes da primeira rodada, sobrevive a todas e e reescrito a cada nova; a rodada e um **artefato datado e imutavel**. Cobrar do README os campos da rodada obriga o agente a **inventar** um `{run_id}` para um arquivo que nao pertence a rodada nenhuma, e a declarar `immutable_run: true` num arquivo que e reescrito por contrato — duas afirmacoes falsas gravadas por obediencia ao schema.

O inverso e pior: como nada declarava a obrigatoriedade **por especie**, um arquivo de rodada podia omitir o campo que o torna auditavel e passar, porque o schema tratava tudo como opcional na pratica.

A regra: **`obrigatorio` significa obrigatorio para aquele `file_kind`, e `n/a` significa que o campo NAO deve ser declarado** — nao que possa ficar vazio. Campo declarado vazio e ruido que o proximo leitor interpreta como lacuna.

| Campo | `component_orchestration_readme` | `component_orchestration_map` | `component_orchestration_stack_signals` |
|---|---|---|---|
| `orchestration_run_id` | **n/a** (o README precede as rodadas) | obrigatorio | obrigatorio |
| `process_target` | n/a | obrigatorio | obrigatorio |
| `immutable_run` | **`false`** (o indice e reescrito a cada rodada) | `true` | `true` |
| `components` / `orchestration` | n/a | **obrigatorio** (a saga e o produto da rodada) | n/a |
| `process_state` | n/a | obrigatorio | n/a |
| `hitl_points` / `coordination_lean` | n/a | obrigatorio (podem ser `[]`) | n/a |
| `open_decisions` / `deferred_axes` | n/a | obrigatorio (podem ser `[]`) | n/a |
| `non_binding_upstream` | obrigatorio | obrigatorio | obrigatorio |

**Campos base de `core_artifact`** (`type`, `core_kind`, `created_at`, `last_updated_at`, `briefing_version_at_*`, `pointed_from_*`) sao obrigatorios em **todos** os `file_kind` — sao do artefato, nao da rodada.

**`superseded_items[]`** e sempre **opcional** e so aparece quando ha errata: e a unica excecao admitida a imutabilidade, porque aponta para fora do conteudo em vez de altera-lo.

---

## Estrutura canônica de pasta `core/component-orchestration/`

```
core/component-orchestration/                               # topic canônico FIXO
├── README.md                                               # file_kind: component_orchestration_readme (índice de processos + histórico)
└── {process}/                                              # per-processo namespace (ex: order-checkout, user-onboarding, refund)
    └── component-orchestration-{run-id}/                    # UMA por invocação; datada e imutável
        ├── _component-orchestration.md                     # file_kind: component_orchestration_map (O1-O5)
        ├── _component-orchestration/parts/                 # SÓ se o mapa cruzar 50kB (P19)
        │   ├── 01-components.md
        │   ├── 02-orchestration-graph.md
        │   ├── 03-control-and-state.md
        │   └── 04-spec.md
        └── _stack-signals.md                               # file_kind: component_orchestration_stack_signals (broker/engine citados; não-vinculante)
```

- **Rodadas datadas e imutáveis** — cada invocação cria `component-orchestration-{run-id}/` sob `{process}/`; nunca refresh in-place. O `README.md` do topic lista os processos e rodadas.
- **Namespace per-processo `{process}`** — cada processo ponta-a-ponta tem sua subpasta; o mesmo produto acumula múltiplos processos (compra, onboarding, refund).
- **Sem `AGENTS.md`/`CLAUDE.md` nas pastas** — o `_component-orchestration.md` (ou o índice, se fragmentado por P19) é o substrato.
- **Gatilho P17 de 50kB** — se o mapa estourar, fragmenta por P19 (eixo `parts`, discriminadores 01-components/02-orchestration-graph/03-control-and-state/04-spec) na mesma rodada.

## Regras de validação

1. **Header especializado obrigatório** (declarando `canonical_topic: component_orchestration`).
2. **`non_binding_upstream: true` e `immutable_run: true` invariantes** — o writer mapeia, não decide a orquestração final, e não sobrescreve rodada. Header divergente = bug bloqueante.
3. **`process_target.process_slug` + `process_statement` obrigatórios** — sem alvo de processo, não há mapa. Ausência = finding `component_orchestration_target_missing` severidade `high`.
4. **`components[]` não-vazio + cada componente com `bounded_context_ref`** — o inventário é 1:1 aos bounded contexts (consulta arch-vision, não redesenha). Componente sem âncora de bounded context = finding `component_orchestration_component_unbounded` severidade `medium`.
5. **`orchestration[]` não-vazio + cada step com `from`/`to`** — o mapa é a ORDEM/fluxo, não um inventário de componentes. Ausência de fluxo = finding `component_orchestration_flow_missing` severidade `high`.
6. **Todo edge com contrato de dados (`data`)** — edge sem o dado que trafega = finding `component_orchestration_edge_uncontracted` severidade `medium`.
7. **`process_state` presente** — o saga-state (estados + transições + compensações) é a razão-de-ser vs um fluxograma. Ausência = finding `component_orchestration_state_missing` severidade `medium`.
8. **Branch condicional exige `guard`** — passo que só ocorre sob condição (ex.: entrega só após pagamento aprovado) sem guard declarado = finding `component_orchestration_guard_missing` severidade `medium`.
9. **Deferral ao DAG (P3)** — decisão que é um eixo de DAG de lente (modelo de coordenação [L13], saga-orchestration [L11], granularidade de máquina de estado [L4]) é registrada em `deferred_axes[]`, não decidida. Decidir um eixo de modelagem = finding `component_orchestration_modeling_overreach` severidade `medium`.
10. **Lei dura suavizada.** O corpo PODE nomear **padrões de orquestração** consolidados de mercado (P4 — ex.: "saga orquestrada", "outbox", "coreografia por eventos", "circuit breaker"). **Nomes de broker/engine/produto** (Temporal, Kafka, Step Functions, RabbitMQ) vão para `_stack-signals.md` (não-vinculante). Produto no corpo do mapa = finding `component_orchestration_stack_leakage` severidade `medium`.
11. **Litmus de escopo** — a rodada mapeia **UM** processo ponta-a-ponta (não o produto inteiro; processos distintos são rodadas distintas). Mapear mais de um processo = finding `component_orchestration_scope_creep` severidade `medium`.
12. **`pointed_from_briefing: true` só após `/canonize`** — edição manual = finding crítico `unauthorized_canonization`.

## Edges materializados pelo grafo

`references` de `core/component-orchestration/{process}/{run-id}/` -> `process_target.source_anchor` + os `components[].bounded_context_ref` (o mapa referencia os bounded contexts que atravessa); `cohesive_sets` se P19. Após `/canonize`: `empirical_anchor` (+reverse) para a Lente 13 (primária, **whole-substrate** — consome todos os mapas de processo canonizados) e para as secundárias L11/L4/L1/L22 cujo território o mapa toca.

## Compatibilidade

Este schema **especializa** `schemas/core/core-artifact-schema.md`: herda os campos base, adiciona os campos de mapa (`file_kind`, `orchestration_run_id`, `process_target`, `non_binding_upstream`, `immutable_run`, `components`, `orchestration`, `process_state`, `hitl_points`, `open_decisions`, `deferred_axes`, `coordination_lean`), especializa `canonical_topic` para `component_orchestration`, e é compatível com o hook via `CANONICAL_TOPIC_REMAP` (incluindo o segmento extra `{process}`).

## Referências cruzadas

- **Schema pai:** `schemas/core/core-artifact-schema.md`.
- **Skill de metodologia:** `skills/component-orchestration-method/SKILL.md`.
- **Bibliotecas reusadas:** `skills/solution-design-method/SKILL.md` (disciplina de decupagem S2: `io_contract` + invariantes), `skills/deepen-opacity-classes/SKILL.md` (régua P0/P1/P2 + decision card + deferral), `skills/foresight-presentation/SKILL.md` (invariantes schema-first).
- **Agente escritor:** `agents/briefing/component-orchestration-writer.md`.
- **Consumidoras (após canonização):** `agents/modeling/wave-6/lens-13-orchestration.md` (primária, whole-substrate); `agents/modeling/wave-2/lens-11-events.md`, `agents/modeling/wave-2/lens-04-behavior.md`, `agents/modeling/wave-2/lens-01-domain.md`, `agents/modeling/wave-3/lens-22-systems.md` (secundárias). Verificação de consumo: `agents/quality/wave-reviewer.md §5.12` (finding `component_orchestration_canonical_not_consulted`, whole-substrate).
- **Templates:** `templates/core/component-orchestration-readme.md`, `templates/core/component-orchestration-map.md`, `templates/core/component-orchestration-stack-signals.md`.
- **Protocolos:** `_core/CORE_FOLDER_PROTOCOL.md`, `_core/COHESIVE_FRAGMENTATION_PROTOCOL.md`, `_core/TIMESTAMP_PROTOCOL.md`, `_core/EMPIRICAL_PROTOCOL.md`.
- **Canonização:** `skills/canonize/SKILL.md` (subseção específica de `core/component-orchestration/`, whole-substrate).

## Linhagem entre rodadas (v1.103.0+)

Uma rodada datada e **imutavel**, e isso e o formato — nao um limite. O que faltava nao era poder reescrever: era **vocabulario para a relacao entre duas rodadas**.

Medido: uma segunda rodada abriu declarando *"14 de 15 gaps da rodada anterior fechados"* — uma afirmacao substancial, verificavel, e **sem nenhum campo onde morar**. Ela ficou em prosa, invisivel para o grafo, para o rollup e para qualquer consulta. E uma superacao **parcial** (uma rodada nova cobrindo 3 dos 16 estagios da anterior) era **ilegivel**: nada distinguia *"esta rodada substitui aquela"* de *"esta rodada cobre um pedaco daquela e o resto continua valendo"*.

```yaml
previous_run: string | null      # a rodada anterior do MESMO tema (linhagem simples)
supersedes_run: string | null    # a rodada que esta substitui
supersedes_scope: total | partial | null   # obrigatorio quando `supersedes_run`
superseded_areas: [string]       # obrigatorio quando `supersedes_scope: partial`
                                 #   — as areas efetivamente cobertas
reconfirmed_findings: integer | null   # quantos achados da anterior esta rodada
                                 #   RECONFERIU (nao "fechou" — ver abaixo)
```

**`supersedes_scope: partial` e o campo que se paga.** Sem ele, a unica leitura possivel de `supersedes_run` e total — e uma rodada que cobriu 3 de 16 estagios seria lida como tendo aposentado os outros 13, que continuam sendo a melhor informacao disponivel. **A superacao parcial e o caso comum**, nao o excepcional: rodadas novas nascem de um recorte que ficou urgente, quase nunca de uma varredura completa.

**`reconfirmed_findings` conta RECONFERENCIA, nunca fechamento.** A distincao e a mesma que a v1.98.0 estabeleceu para o canal de achados: *"a rodada nova olhou e o achado continua valendo"* e informacao; *"o achado foi fechado"* e uma afirmacao sobre trabalho feito, e ela pertence a `closes_findings[]` no artefato que o fechou. Conflar as duas produz o viés otimista que a medicao de campo ja pegou uma vez — **33% de falso-fechado** quando a reconciliacao foi por vocabulario em vez de por citacao nominal.

> **Fronteira com `superseded_items[]` (v1.90.0).** Aquele campo e **errata dentro de UMA rodada** — o item X desta rodada corrige o item Y desta mesma rodada. Este bloco e a relacao **entre** rodadas. Sao relacoes diferentes com nomes parecidos, e conflalas faz a errata parecer superacao.

> **`supersedes_run` aceita run-id E caminho (v1.108.0+).** O campo se chama `_run`, este schema o descreve como *"a rodada que esta substitui"*, e ate a v1.107.0 o motor o resolvia **exclusivamente como caminho de arquivo** — entao um valor legitimo como `solution-design-2026-08-03T21-30-12Z` (o nome do diretorio da rodada) quebrava.
>
> O self-test nao pegava porque **o fixture escreveu um caminho**: ele exercitou a forma que o motor aceita em vez da forma que este schema documenta (`_core/SCHEMA_FIXTURE_INVARIANT.md`).
>
> A resolucao agora aceita as duas: valor com `/` ou `.md` e tratado como caminho; caso contrario e resolvido como **run-id irmao** (`{diretorio-da-rodada-corrente}/{run-id}.md`). **O nome do campo e a documentacao que o operador le primeiro** — e ele diz "rodada".

**Aresta derivada:** `supersedes_run` materializa `supersedes` (tipo ja canonico) da rodada nova para a anterior — o que torna a linhagem consultavel pelo grafo em vez de legivel apenas por quem abrir os dois arquivos.

---

## O registro de reconhecimento — `_recon.md` (v1.128.0+)

**Arquivo unico por topico**, na raiz do tema (nao dentro de rodada datada — ele **atravessa** as rodadas):

```
core/component-orchestration/
├── README.md
├── _recon.md                <- file_kind: component_orchestration_recon   (v1.128.0+)
└── {process}/
    └── component-orchestration-{run-id}/    <- as rodadas datadas imutaveis
```

Ele **nao e rodada datada e nao e imutavel**: e um registro **vivo** que acumula estado por alvo. `survey_run_id` datado registra **quando a varredura rodou**; `survey_pass` distingue a varredura inicial das passadas de expansao.

```yaml
recon:
  universe_source: string          # briefing | core/product-vision/ | ambos
  universe_size: integer           # alvos enumerados — o DENOMINADOR
  survey_run_id: string            # fs-safe (hooks/get_timestamp.py --fs-safe)
  survey_pass: integer             # 1 = varredura inicial; 2+ = expansao
  targets:
    - target_id: string            # slug estavel — e o ENDERECO do alvo
      title: string
      source_anchor: string        # path#secao onde ele foi lido
      rationale: string
      priority: P0 | P1 | P2
      state: pending | in_progress | delivered | waived | extinct
      delivered_by: string | null  # a rodada datada que o cobriu
      waive_reason: string | null  # OBRIGATORIO quando `waived`
      extinct_reason: string | null
      inquiries:
        - inquiry_id: string
          question: string
          kind: string             # catalogo da capacidade — SEMENTE, nao gaiola
          sources: [string]
          expands_into: boolean
          state: open | answered | not_applicable
          answer_anchor: string | null
```

### Regras de validacao do registro

1. **`universe_size` == `len(targets)`.** Contador derivado, nunca escrito a mao (`_core/DERIVED_COUNTER_INVARIANT.md`).
2. **`waived` exige `waive_reason`; `extinct` exige `extinct_reason`.** *Um alvo descartado sem razao registrada e indistinguivel de um alvo esquecido.*
3. **`delivered` exige `delivered_by`** apontando uma rodada que existe em disco. Estado sem lastro e afirmacao sem prova.
4. **Toda `inquiry` tem `kind` e `question`.** O catalogo e semente; `kind` fora dele e legitimo **desde que a `question` o justifique** — *um formulario identico para todos os alvos produz a mesma passada rasa que o registro existe para evitar*.
5. **`expands_into: true` so e resolvido em `survey_pass >= 2`.** Resolver na rodada de execucao e o que trunca.
6. **`extinct` NAO soma aos entregues** em nenhum contador.

### Findings

| Finding | Severidade | Condicao |
|---|---|---|
| `recon_target_uncovered` | `medium` | alvo `P0` ainda `pending` com o substrato ja em fase adiante |
| `recon_universe_undeclared` | `medium` | ha rodadas datadas e nao ha `_recon.md` — o estado anterior do plugin, agora nomeado |
| `recon_inquiry_unanswered` | `low` (consultivo) | a rodada de um alvo fechou com linhas `open` |

Protocolo: `_core/RECONNAISSANCE_PROTOCOL.md`.

---
