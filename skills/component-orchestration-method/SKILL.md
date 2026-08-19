---
name: component-orchestration-method
description: "Skill protocolar canônica (v1.62.0+) da metodologia do Component Orchestration — o mapeador da saga de negócio cross-componente de UM processo ponta-a-ponta. Destrincha o processo em cinco stages (O1 decomposição de componentes, O2 grafo de orquestração, O3 contratos de dados por edge, O4 camada de controle [guards/retry/erro/HITL], O5 modelo de estado do processo [saga + compensações]), cego a stack, non_binding_upstream, materializando uma rodada datada per-processo em core/component-orchestration/{process}/. Consumida internamente por component-orchestration-writer. NÃO invocável diretamente. Reusa a disciplina de decupagem S2 do solution-design-method (io_contract + invariantes), o card P0/P1/P2 + deferral do Deepen, e foresight-presentation como BIBLIOTECA. Distinto do solution-design (per-feature, algoritmo dentro de UM componente) e do architecture-vision (topologia macro estática)."
non_user_invocable: true
protocol_skill_role: internal_canonical_reference
---

# Skill Protocolar — Component Orchestration Method

**Tipo:** Skill protocolar interna, não invocável diretamente.
**Consumidor primário:** `component-orchestration-writer` (agente transversal de briefing).
**Bibliotecas reusadas (não forkadas):** `skills/solution-design-method/SKILL.md` (disciplina de decupagem S2: `io_contract` + invariantes preservadas), `skills/deepen-opacity-classes/SKILL.md` (card P0/P1/P2 + deferral ao DAG), `skills/foresight-presentation/SKILL.md` (invariantes schema-first).
**Skills irmãs (fronteira declarada):** `solution-design-method` (per-feature, algoritmo dentro de UM componente), `architecture-vision-narrative` (topologia macro estática), `harness-9-dimensions` + `harness-integration-planes` (ambiente cognitivo / fronteiras de integração).

---

## 1. Filosofia canônica

O **Component Orchestration** olha UM processo de negócio ponta-a-ponta e pergunta: **"quais componentes participam, em que ordem, com que dados entre eles, e como o processo lida com erro, condição e estado?"**. Ele **mapeia a saga** — do inventário de componentes até a máquina de estado — produzindo o input qualificado que a modelagem consome, para que a Lente 13 (Orquestração) receba o produto já decomposto em componentes + fluxo, não uma frase que ela tenha que adivinhar. É **product-wide** (a saga cross-componente, através de várias features), **cego a stack** (nomeia padrões de orquestração, não brokers/engines), e **non_binding_upstream** (os gates congelam; o mapa alimenta as lentes, que MODELAM).

O exemplo canônico: o briefing diz "o usuário compra online". Isso é uma frase — mas o processo explode em: validar o pedido → verificar/reservar estoque → processar o pagamento → gerar a nota fiscal → organizar a entrega → confirmar ao cliente. Com um **guard condicional** (a entrega só inicia após o pagamento aprovado), **retries** (o gateway de pagamento pode falhar — 3x backoff idempotente), **compensações** (se a nota falhar, estornar o pagamento), e um **estado de processo** (`pending → paid → invoiced → shipping → confirmed`, com ramos `payment_failed`/`cancelled`). O Component Orchestration **mapeia** isso em componentes contratados, ordena o fluxo, especifica os guards/retries e desenha a máquina de estado — sem decidir o broker (isso é o Stack Gate) nem modelar a orquestração (isso é a Lente 13).

**Distinção canônica (a fronteira que evita duplicar).**

| Eixo | **Component Orchestration** | **solution-design** | **architecture-vision** |
|---|---|---|---|
| **Verbo** | **mapeia** a saga ENTRE componentes | **decupa** o algoritmo DENTRO de um componente | **desenha** o macro estático |
| **Escopo** | UM processo (product-wide) | UMA feature/algoritmo | o produto inteiro (system-wide) |
| **Altitude** | processo de negócio cross-componente | per-feature (abaixo de arch-vision) | macro (9 dims × 14 planes) |
| **Output** | mapa O1-O5 datado per-processo | decupagem S1-S4 datada per-feature | visão arquitetural narrativa |
| **Eixo temporal** | dinâmico (a saga no tempo) | construtivo (como a feature é feita) | estático (a topologia) |

Um produto tem **UMA** architecture-vision, **MUITAS** solution-designs (uma por feature) e **VÁRIOS** component-orchestrations (um por processo ponta-a-ponta). O Component Orchestration **não** substitui a modelagem: um eixo cujo "como" é um eixo de DAG (o modelo de coordenação, a granularidade de máquina de estado) é **deferido** (Seção 6), não decidido.

**Fronteira com harness/system-planes.** Quando um passo da saga é **agêntico** (usa LLM/agente/RAG), a especificidade cognitiva é entregue ao **harness** — o mapa só declara "este passo é agêntico, ver harness". Quando um passo **cruza uma fronteira de integração** (canal, fila, tenancy, persistência), referencia o **plane** — não redesenha os 14 Integration Planes.

**Fronteira com architecture-vision.** O inventário de componentes (O1) é **1:1 aos bounded contexts** já desenhados na architecture-vision (ou nos candidatos do briefing/Lente 1). O mapa **consulta** a arch-vision para os bounded contexts — **não redesenha** a topologia.

---

## 2. Alvo + namespace per-processo

- **Alvo:** UM processo de negócio ponta-a-ponta (compra, onboarding, refund, provisionamento), nomeado pelo operador ou lido como o processo dominante do briefing/`core/product-vision/`.
- **Litmus de escopo:** mapeia **um** processo. Mapear o produto inteiro é architecture-vision (finding `component_orchestration_scope_creep`). O sinal: se são vários processos independentes (compra E onboarding E refund), são várias rodadas (uma por `{process}`), não uma só.
- **Namespace per-processo:** `core/component-orchestration/{process}/component-orchestration-{run-id}/`. O `{process}` é o slug do processo; cada processo acumula rodadas datadas sob a sua subpasta.
- **Insumos upstream (consulta, quando canonizados):** `core/architecture-vision/` (os bounded contexts que os componentes espelham — não contradizer), `core/harness/` (passo agêntico), `core/system-planes/` (passo que cruza fronteira), `core/solution-design/` (quando uma feature dentro de um componente já foi decupada). Consulta via grafo (P16), nunca redesenha.

---

## 3. Os cinco stages (a mini-pipeline de mapeamento)

O agente roda os stages **em passadas** (uma passada de escrita por stage), preservando qualidade num artefato denso. Cada stage tem um output definido.

### O1 — Decomposição de Componentes
**Output:** o inventário dos componentes que o processo atravessa — cada um com `id`, `bounded_context_ref` (o bounded context 1:1 da architecture-vision/Lente 1 que o componente representa), `responsibility` (o que ele faz no processo) e `io_contract` (a fronteira in→out do componente). Consulta `core/architecture-vision/` para os bounded contexts; **não redesenha** a topologia. Este é o "elenco" do processo.

### O2 — Grafo de Orquestração
**Output:** a **espinha da saga** — a ordem/DAG de execução dos passos (`from → to`), o fluxo que liga os componentes. Declara a **postura de coordenação** (`coordination_lean`: orquestrada-central vs coreografada-por-eventos vs mista) como um **lean NÃO-vinculante** — a decisão real é da Lente 13/11 (deferida ao DAG). Reusa a disciplina de decupagem S2 do `solution-design-method`: cada passo é um edge contratado, não prosa solta.

> **[HUMAN-GATE — decomposição do processo]** (bloqueante, ANTES de O3-O5). Apresenta o conjunto de componentes (O1) + a espinha da saga (O2) e pede confirmação de que o processo **é** esses componentes nessa ordem. Isso é uma decisão de produto (quais componentes existem, qual a sequência) — o análogo do gate de viabilidade do solution-design. `[prosseguir / ajustar componentes ou ordem / cancelar]`.

### O3 — Contratos de Dados por Edge
**Output:** por edge (`from → to`) — o **dado que trafega** de um componente para o próximo (`data`), e como o payload da saga evolui ao longo do fluxo (o que cada passo adiciona/consome do envelope da saga). É o análogo do `io_contract` do solution-design, mas na fronteira ENTRE componentes, não dentro de um.

### O4 — Camada de Controle
**Output:** por passo/edge, quando aplicável:
- `guard` — o **guard condicional** que gateia o passo (ex.: "entrega só após `payment.status == approved`"). Branch condicional sem guard = finding.
- `retry_policy` — a política de **retry automático** (quantas tentativas, backoff, chave de idempotência).
- `on_error` — o **tratamento de erro** (o que fazer quando o passo falha: compensar, escalar, degradar).
- `hitl_points` — os **pontos de intervenção humana** (`at_step` + `authority_class` + `condition`) quando o processo exige aprovação/revisão humana.

### O5 — Modelo de Estado do Processo
**Output:** a **máquina de estado da saga** — `states[]` (os estados do processo), `transitions[]` (as transições `{from, to, on}`) e `compensations[]` (o rollback: o que desfazer quando um passo falha, ex.: estornar o pagamento se a nota fiscal falhar). **Este é o diferencial load-bearing** vs um mero fluxograma e vs a topologia estática da architecture-vision — o processo tem estado, e o estado tem compensações. Campo obrigatório/validado.

### `_stack-signals.md`
Broker/workflow-engine candidatos (Temporal, Kafka, Step Functions, outbox pattern, RabbitMQ) citados durante O2-O5 vivem aqui, fora do corpo do mapa — sinal **não-vinculante** ao Stack Gate.

---

---

## 3.0 — R0: Reconhecimento (a etapa que precede a decupagem) — v1.128.0+

**O problema que ela fecha.** A capacidade recebia **um** processo nomeado e mapeava. Quando o operador queria cobrir o produto, ele nomeava uma por vez — e **as que ele nao lembrou nao existiam**. Num briefing maduro ou numa visao de produto de vinte mil palavras, *nada enumerava que processos deveriam ter sido mapeados*, entao a cobertura era uma afirmacao e nunca uma medida.

**R0 varre o substrato e materializa o registro de alvos** — `core/component-orchestration/_recon.md`, com `universe_source`, `universe_size` (o **denominador**) e um `target` por processo de negocio cross-componente ponta-a-ponta. Contrato canonico: `_core/RECONNAISSANCE_PROTOCOL.md`.

### O litmus de alvo (o que entra no registro)

Entra o **processo que atravessa mais de um componente e tem estado** — compra, onboarding, cancelamento, reembolso, provisionamento, renovacao. **Nao entra** a operacao que vive inteira dentro de um componente, nem a leitura sem efeito: mapear saga onde nao ha saga produz um fluxograma, e um fluxograma nao tem compensacao.

O sinal: *se nao ha passo que precise ser DESFEITO quando um passo posterior falha, nao e saga.*

### A checklist por alvo — livre, semeada por catalogo

Cada alvo carrega as **linhas de investigacao** que **aquele** alvo pede. O catalogo abaixo e **semente, nao gaiola**:

| `kind` | O que a linha pergunta |
|---|---|
| `component_scan` | que componentes/bounded contexts o processo atravessa |
| `ordering_probe` | o que e sequencial de verdade e o que so parece |
| `guard_probe` | que passo e **gateado** por condicao de um passo anterior |
| `failure_probe` | que passo pode falhar depois de outro ja ter efeito no mundo |
| `compensation_probe` | o que precisa ser **DESFEITO** quando isso acontece |
| `hitl_probe` | onde o processo para e espera decisao humana |
| `idempotency_probe` | que passo pode ser reexecutado sem duplicar efeito |
| `web_research` | o que exige consulta externa (estado da arte, benchmark de tecnica) |
| `cross_reference` | que outro substrato (`core/harness/`, `core/system-planes/`) decide parte disto |
| `substrate_read` | que secao do briefing/visao precisa ser lida inteira antes de decupar |

**Um formulario identico para todos os alvos produz a mesma passada rasa que o R0 existe para evitar** — so que agora com aparencia de metodo. O agente le a natureza do alvo e escreve as linhas dele.

### Human-gate do registro

Apresentar `universe_size` + a lista de alvos com prioridade e **parar**. O operador confirma o recorte, ajusta prioridade e **dispensa** o que nao quer (`waived` + `waive_reason` — *um alvo descartado sem razao registrada e indistinguivel de um alvo esquecido*). E decisao de produto, e o R0 nao a toma.

### As tres entradas

| Invocacao | Comportamento |
|---|---|
| `/component-orchestration` (sem argumento) | roda **R0**, materializa o registro e **para** |
| `/component-orchestration run` | percorre o registro — **um alvo por rodada, em turnos separados** — executando O1-O5 |
| `/component-orchestration <capability>` | comportamento de sempre: mapeia o processo nomeado, **e o registra como `delivered`** |

**A separacao em turnos e o mecanismo, nao cerimonia.** O que degrada a qualidade nao e falta de instrucao: e o orcamento de atencao de uma passada dividido por onze alvos. Uma rodada por alvo devolve a cada um o orcamento inteiro — e o registro e o que torna a separacao **retomavel**, porque `state` diz onde parou e a proxima invocacao nao reconstroi contexto de memoria.

### Cobertura em duas contagens

*"N alvos enumerados, M mapeados, K dispensados com razao."* `recon_target_uncovered` (`medium`) quando um `P0` continua `pending` e o substrato ja avancou de fase.

---

## 4. Cego a stack (lei dura suavizada)

- **PERMITIDO no corpo:** nomes de **padrão de orquestração** consolidados de mercado (P4) — ex.: "saga orquestrada", "saga coreografada", "outbox pattern", "circuit breaker", "compensating transaction", "idempotency key". Isso é vocabulário, não stack.
- **PROIBIDO no corpo → vai para `_stack-signals.md`:** nomes de **broker/engine/produto** — ex.: Temporal, Apache Kafka, AWS Step Functions, RabbitMQ, Camunda. São candidatos não-vinculantes; o **Stack Gate decide**.
- Produto no corpo do mapa = finding `component_orchestration_stack_leakage`.

---

---

## 4-bis. Escrita ubiqua — o alvo e os stages tem NOME registrado (v1.128.0+)

A decupagem nomeia coisas: componentes, passos, edges, estados. **Nomear e o ponto em que o vocabulario diverge**, e ate aqui cada rodada nomeava por conta propria.

**Regra.** Consultar `core/ontology/` (quando existe) **antes** de cunhar nome:

1. **Termo que ja existe no registro e reusado literalmente.** Cunhar sinonimo para conceito registrado e `ubiquitous_language_drift` nascendo no upstream.
2. **Termo novo que a decupagem precisa criar e REGISTRADO** — com `kind`, `definition` e **`is_not[]`** —, `declared_by` apontando esta capacidade. *Um nome que so existe dentro de uma rodada datada e um nome que a modelagem nao herda.*
3. **Palavra declarada `forbidden` em `_disambiguation.md` nao aparece nua.** O contrato de edge que carrega "cliente" nao diz `cliente` — diz a forma qualificada.

**E o contrato de dados por edge declara CHAVES, nao prosa.** *"Recebe os dados do usuario"* nao e contrato; `{usuario_id, locale, consentimento_em}` e. Um envelope de saga sem nome de campo e uma frase que o implementador vai ter de adivinhar — e adivinhar na fronteira e onde os defeitos de integracao nascem. As chaves entram em `core/ontology/_key-contracts.md` quando a entidade atravessa modulos.

Sem `core/ontology/`, nada muda: a regra e **aditiva** e so vale quando o registro existe.

---

## 5. Régua de prioridade + human-gate (reuso do Deepen)

- **Gate de decomposição do processo (O2):** o conjunto de componentes + a espinha da saga é o human-gate primário (decisão de produto — quais componentes, qual ordem). Bloqueia antes de O3-O5.
- **Cards P0** — decisões técnicas/de-produto abertas dentro do mapa (ex.: "o processo tolera entrega parcial se um item sair de estoque, ou aborta a saga inteira?") reusam o card do Deepen (`skills/deepen-opacity-classes/SKILL.md` Seção 3): `Onde` / `Decisão aberta` / `Opções` / `Recomendação` / `Custo de deixar aberto`. Batchable.
- **P1/P2** — decisões com leitura defensável clara são propostas como default (P1 destacado; P2 registrado), o operador confirma.

---

## 6. Deferral ao DAG (não invadir a modelagem — P3)

Reusa a regra de deferral do Deepen (`skills/deepen-opacity-classes/SKILL.md` Seção 5): cada decisão do mapa é cruzada contra `_core/DECISION_AXES_BY_LENS.md`. **Se o "como" casa com um eixo de DAG de alguma lente** — é um **eixo de MODELAGEM**: registrar em `deferred_axes[]` (`lens-NN#eixo`), **não decidir**. **Litmus:** se a lente daquela onda EXISTE para tomar a decisão, defira. Especificamente:
- **Modelo de coordenação** (orquestrada vs coreografada), **saga orchestration**, **política de retry/compensação como contrato de runtime** → eixos da **Lente 13** (Orchestration). Declare o `coordination_lean` como não-vinculante; **defira** a decisão.
- **Padrão de evento/outbox/CQRS** → eixos da **Lente 11** (Events). Defira.
- **Granularidade e semântica da máquina de estado** → eixos da **Lente 4** (Behavior). Mapeie os estados observados no processo; **defira** a modelagem formal da máquina.

O Component Orchestration **entrega a decomposição do processo** (componentes + fluxo + dados + guards + estado observado) e **defere a decisão de modelagem** que as lentes possuem. Decidir um eixo de modelagem = finding `component_orchestration_modeling_overreach`.

---

## 7. Materialização (rodadas datadas per-processo; para na materialização)

- Cria `core/component-orchestration/` na primeira invocação + o `README.md` do topic + a subpasta `{process}/`.
- A cada chamada, uma pasta nova `core/component-orchestration/{process}/component-orchestration-{run-id}/` (run-id fs-safe via `python3 hooks/get_timestamp.py --fs-safe` (v1.91.0+ — o helper EMITE a forma; ate a v1.90.0 seis capacidades derivavam a mesma cirurgia de string a partir de prosa, sem validador, e o erro e PERMANENTE porque rodada e imutavel)).
- Dentro: o **mapa** (`_component-orchestration.md`, file_kind `component_orchestration_map`) — O1-O5 + `deferred_axes[]` + cards P0; e `_stack-signals.md` (file_kind `component_orchestration_stack_signals`) quando há sinais de broker/engine. Se o mapa cruzar 50kB, fragmenta por **P19** (índice + `parts/` 01-components/02-orchestration-graph/03-control-and-state/04-spec).
- **Para na materialização:** `pointed_from_briefing: false`; **não** escreve no briefing automaticamente; sugere `/canonize`. O operador decide.
- **Sem `AGENTS.md`/`CLAUDE.md` nas pastas** — o `_component-orchestration.md` (ou o índice) é o substrato; o `README.md` do topic lista os processos e rodadas.

---

## 8. Verificação + anti-padrões

**Verificação mecânica (antes de fechar):**
- `process_target` presente (process_slug + statement).
- `components[]` não-vazio, cada um com **`bounded_context_ref`** (1:1 aos bounded contexts).
- `orchestration[]` não-vazio, cada step com **`from`/`to`** (o mapa é a ORDEM).
- Cada edge com **`data`** (contrato de dados).
- Branch condicional com **`guard`**.
- **`process_state`** presente (estados + transições + compensações).
- Nenhum **broker/engine no corpo** (só padrões; produtos em `_stack-signals.md`).
- Todo eixo de modelagem em **`deferred_axes[]`** (não decidido).
- **Um** processo por rodada (litmus de escopo).

**Anti-padrões:**
- **Vazar stack** — nomear Temporal/Kafka no corpo. Mitigação: `_stack-signals.md` (Seção 4).
- **Invadir a modelagem** — decidir o modelo de coordenação (Lente 13) ou a granularidade da máquina de estado (Lente 4). Mitigação: deferral ao DAG (Seção 6).
- **Mapear o produto inteiro** — vários processos numa rodada. Mitigação: litmus de escopo (Seção 2).
- **Redesenhar bounded contexts** — inventar componentes que não espelham a architecture-vision. Mitigação: `bounded_context_ref` obrigatório (O1).
- **Fluxograma sem estado** — ordenar passos sem a máquina de estado/compensações. Mitigação: O5 obrigatório (o saga-state é a razão-de-ser).
- **Duplicar solution-design** — decupar o algoritmo interno de um componente. Mitigação: este mapa é ENTRE componentes; a decupagem intra-componente é solution-design.
- **Escrever no briefing automaticamente** — Mitigação: para na materialização (Seção 7).

---

## 9. Referências cruzadas canônicas

- **Agente consumidor:** `agents/briefing/component-orchestration-writer.md`.
- **Skill pública:** `skills/component-orchestration/SKILL.md`.
- **Bibliotecas reusadas:** `skills/solution-design-method/SKILL.md` (decupagem S2), `skills/deepen-opacity-classes/SKILL.md` (card + P0/P1/P2 + deferral), `skills/foresight-presentation/SKILL.md`.
- **Insumos upstream:** `agents/briefing/architecture-vision-writer.md` (bounded contexts), `skills/harness-9-dimensions/SKILL.md`, `skills/harness-integration-planes/SKILL.md`.
- **Fronteira de modelagem:** `_core/DECISION_AXES_BY_LENS.md` (deferral); lentes consumidoras `lens-13-orchestration` (primária, whole-substrate), `lens-11-events`, `lens-04-behavior`, `lens-01-domain`, `lens-22-systems` (secundárias).
- **Schema:** `schemas/core/component-orchestration-artifact-schema.md`.
- **Templates:** `templates/core/component-orchestration-readme.md`, `templates/core/component-orchestration-map.md`, `templates/core/component-orchestration-stack-signals.md`.
- **Protocolos:** `_core/CORE_FOLDER_PROTOCOL.md`, `_core/COHESIVE_FRAGMENTATION_PROTOCOL.md`, `_core/TIMESTAMP_PROTOCOL.md`, `_core/EMPIRICAL_PROTOCOL.md`.
- **Canonização:** `skills/canonize/SKILL.md`.
