---
name: solution-design-method
description: "Skill protocolar canonica (v1.60.0+) da metodologia do Solution Design — o decupador tecnico CONSTRUTIVO que pega UMA feature/algoritmo de substancia tecnica nao-trivial e a destrincha em quatro stages (S1 viabilidade, S2 arquitetura da solucao, S3 desenho de algoritmo, S4 spec tecnica), cego a stack, non_binding_upstream, materializando uma rodada datada per-feature em core/solution-design/{capability}/. Consumida internamente por solution-design-writer. NAO invocavel diretamente. Reusa a doutrina do Deepen (card P0/P1/P2, deferral ao DAG) e foresight-presentation (invariantes schema-first) como BIBLIOTECA. Distinto do completeness-audit (auditor, defere o como) e do architecture-vision (macro system, o produto inteiro)."
non_user_invocable: true
protocol_skill_role: internal_canonical_reference
---

# Skill Protocolar — Solution Design Method

**Tipo:** Skill protocolar interna, nao invocavel diretamente.
**Consumidor primario:** `solution-design-writer` (agente transversal de briefing).
**Biblioteca reusada (nao forkada):** `skills/deepen-opacity-classes/SKILL.md` (card P0/P1/P2, deferral ao DAG), `skills/foresight-presentation/SKILL.md` (invariantes schema-first).
**Skills irmas (fronteira declarada):** `architecture-vision-narrative` (macro system), `completeness-audit-method` (auditor de completude), `harness-9-dimensions` + `harness-integration-planes` (ambiente cognitivo / fronteiras de integracao).

---

## 1. Filosofia canonica

O **Solution Design** olha UMA feature/algoritmo e pergunta: **"como isto e construido, tecnicamente?"**. Ele **decupa** — do estudo de viabilidade ate a spec tecnica — produzindo o input qualificado que a modelagem consome, para que a modelagem nao deixe a brecha de uma feature sub-especificada. E **construtivo** (produz o "como"), **cego a stack** (nomeia tecnicas, nao produtos), **per-feature** (uma altitude abaixo de architecture-vision), e **non_binding_upstream** (os gates congelam; a decupagem alimenta as lentes, que MODELAM).

O exemplo canonico: a visao descreve um app que pega a paleta de cor de um frame de referencia e a aplica ao video inteiro. Isso e uma frase na visao — mas tecnicamente explode em: validar video+imagem -> extrair frames -> analisar cor/contraste/iluminacao/estilo do frame de referencia -> escolher tecnica de transferencia de cor -> aplicar a transformacao por frame -> manter consistencia temporal (evitar cintilacao) -> preservar tons de pele e regioes importantes -> remontar os frames -> restaurar o audio -> avaliar qualidade e performance. O Solution Design **decupa** isso em stages contratados, escolhe as tecnicas com trade-offs, e specifica os criterios de qualidade — sem decidir a biblioteca (isso e o Stack Gate) nem modelar as lentes (isso e a modelagem).

**Distincao canonica (a fronteira que evita duplicar).**

| Eixo | **Solution Design** | **completeness-audit** | **architecture-vision** |
|---|---|---|---|
| **Verbo** | **constroi** o "como" | **audita** (acha o essencial-ausente) | **desenha** o macro |
| **Escopo** | UMA feature/algoritmo | um substrato inteiro | o produto inteiro (system-wide) |
| **Altitude** | per-feature (abaixo de arch-vision) | sobre um substrato | macro (9 dims x 14 planes) |
| **Output** | decupagem S1-S4 datada per-feature | relatorio de gaps datado | visao arquitetural narrativa |

Um produto tem **UMA** architecture-vision e **MUITAS** solution-designs. O Solution Design **nao** substitui a modelagem: um stage cujo "como" e um eixo de DAG e **deferido** (Secao 6), nao decidido.

**Fronteira com harness/system-planes.** Quando um stage da decupagem e **agentico** (usa LLM/agente/RAG), a especificidade cognitiva (raciocinio, memoria, guardrails, evals) e entregue ao **harness** — o Solution Design so declara "este stage e agentico, ver harness", nao duplica as 9 dimensoes. Quando um stage **cruza uma fronteira de integracao** (canal, fila, tenancy, persistencia), referencia o **plane** — nao redesenha os 14 Integration Planes.

---

## 2. Alvo + namespace per-feature

- **Alvo:** UMA feature/capability de substancia tecnica nao-trivial, nomeada pelo operador ou lida como a feature dominante do `core/product-vision/`/briefing.
- **Litmus de escopo:** decupa **uma** feature. Decupar o produto inteiro e architecture-vision (finding `solution_design_scope_creep`). O sinal: se sao varias features independentes, sao varias rodadas (uma por `{capability}`), nao uma so.
- **Namespace per-feature:** `core/solution-design/{capability}/solution-design-{run-id}/`. O `{capability}` e o slug da feature; cada feature acumula rodadas datadas sob a sua subpasta.
- **Insumos upstream (consulta, quando canonizados):** `core/architecture-vision/` (a feature vive dentro do macro — nao contradizer), `core/harness/` (stage agentico), `core/system-planes/` (stage que cruza fronteira). Consulta via grafo (P16), nunca redesenha.

---

## 3. As quatro stages (a mini-pipeline construtiva)

O agente roda as stages **em passadas** (uma passada de escrita por stage), preservando qualidade num artefato denso. Cada stage tem um output definido.

### S1 — Estudo de Viabilidade
**Output:** o espaco de tecnicas por sub-problema (as abordagens consolidadas do mercado — nomes de tecnica) + o register de restricoes duras (compute/latencia/dados/licenca + sub-problemas notoriamente dificeis, ex.: cintilacao temporal, preservacao de tom de pele) + o register de risco + o **veredito** `go | no_go | go_with_conditions`. O veredito e o **human-gate natural** — `no_go`/`go_with_conditions` param para o operador decidir antes de S2-S4.

### S2 — Arquitetura da Solucao (a decupagem)
**Output:** a feature decomposta em **stages/componentes nomeados**, cada um com:
- `io_contract` — a fronteira in->out (que dado entra, que dado sai);
- `preserved_invariants` — a invariante que o stage preserva (o que nao pode quebrar deste stage para o proximo);
- sinal **build-vs-buy** (construir vs biblioteca/servico — insumo, decisao no Stack Gate).
Cego a stack. Esta e a **decupagem propriamente dita** — a lista contratada de stages.

### S3 — Desenho de Algoritmo
**Output:** por stage com substancia algoritmica — a **tecnica escolhida + alternativas + trade-offs**, as estruturas de dados, os parametros, e os **mecanismos de qualidade/consistencia** (ex.: a estrategia de coerencia temporal; a restricao de preservacao de tom de pele), em densidade de **pseudocodigo** que um senior implementa (dentro do `.md`, como bloco de codigo — P15). Nenhuma dimensao isolada decide; a matriz tecnica e lida inteira.

### S4 — Especificacao Tecnica Detalhada
**Output:** o "DoD tecnico" da feature — por stage: **acceptance criteria** + **metrica de qualidade com threshold** + **budget de performance** + **metodo de avaliacao** + **edge cases**. E o input qualificado que as lentes consomem (S4 alimenta Lente 08 tests e Lente 02 requirements; a decupagem S2/S3 alimenta L4/L10/L13).

---

---

## 3.0 — R0: Reconhecimento (a etapa que precede a decupagem) — v1.128.0+

**O problema que ela fecha.** A capacidade recebia **uma** feature nomeada e decupava. Quando o operador queria cobrir o produto, ele nomeava uma por vez — e **as que ele nao lembrou nao existiam**. Num briefing maduro ou numa visao de produto de vinte mil palavras, *nada enumerava o que deveria ter sido decupado*, entao a cobertura era uma afirmacao e nunca uma medida.

**R0 varre o substrato e materializa o registro de alvos** — `core/solution-design/_recon.md`, com `universe_source`, `universe_size` (o **denominador**) e um `target` por feature/algoritmo de substancia tecnica nao-trivial. Contrato canonico: `_core/RECONNAISSANCE_PROTOCOL.md`.

### O litmus de alvo (o que entra no registro)

Entra a feature cuja **solucao tecnica nao e obvia** a partir do enunciado — a que explodiria em stages, tecnicas com trade-off e criterios de qualidade se alguem tentasse construi-la. **Nao entra** o CRUD, a tela de listagem, a integracao com contrato publicado e estavel: decupar o trivial gasta o orcamento que o nao-trivial precisa, e enche o registro de alvos que ninguem vai rodar.

O sinal: *se um senior le a frase e sabe como faria, nao e alvo.*

### A checklist por alvo — livre, semeada por catalogo

Cada alvo carrega as **linhas de investigacao** que **aquele** alvo pede. O catalogo abaixo e **semente, nao gaiola**:

| `kind` | O que a linha pergunta |
|---|---|
| `technique_survey` | que abordagens consolidadas existem para este sub-problema |
| `hard_constraint` | que restricao dura (compute, latencia, dado, licenca) limita o espaco |
| `risk_probe` | que sub-problema e **notoriamente dificil** nesta classe (cintilacao temporal, deriva, cold start) |
| `invariant_check` | que invariante nao pode quebrar de um stage para o proximo |
| `io_boundary` | qual e a fronteira de entrada/saida do alvo |
| `quality_metric` | como se mede que ficou bom — e qual o limiar |
| `web_research` | o que exige consulta externa (estado da arte, benchmark de tecnica) |
| `cross_reference` | que outro substrato (`core/harness/`, `core/system-planes/`) decide parte disto |
| `substrate_read` | que secao do briefing/visao precisa ser lida inteira antes de decupar |

**Um formulario identico para todos os alvos produz a mesma passada rasa que o R0 existe para evitar** — so que agora com aparencia de metodo. O agente le a natureza do alvo e escreve as linhas dele.

### Human-gate do registro

Apresentar `universe_size` + a lista de alvos com prioridade e **parar**. O operador confirma o recorte, ajusta prioridade e **dispensa** o que nao quer (`waived` + `waive_reason` — *um alvo descartado sem razao registrada e indistinguivel de um alvo esquecido*). E decisao de produto, e o R0 nao a toma.

### As tres entradas

| Invocacao | Comportamento |
|---|---|
| `/solution-design` (sem argumento) | roda **R0**, materializa o registro e **para** |
| `/solution-design run` | percorre o registro — **um alvo por rodada, em turnos separados** — executando S1-S4 |
| `/solution-design <capability>` | comportamento de sempre: decupa o alvo nomeado, **e o registra como `delivered`** |

**A separacao em turnos e o mecanismo, nao cerimonia.** O que degrada a qualidade nao e falta de instrucao: e o orcamento de atencao de uma passada dividido por onze alvos. Uma rodada por alvo devolve a cada um o orcamento inteiro — e o registro e o que torna a separacao **retomavel**, porque `state` diz onde parou e a proxima invocacao nao reconstroi contexto de memoria.

### Cobertura em duas contagens

*"N alvos enumerados, M decupados, K dispensados com razao."* `recon_target_uncovered` (`medium`) quando um `P0` continua `pending` e o substrato ja avancou de fase.

---

## 4. Cego a stack (lei dura suavizada — divergencia deliberada de architecture-vision)

O architecture-vision proibe **todo** nome de produto porque e macro. O Solution Design **relaxa** isto porque o desenho de algoritmo (S3) exige vocabulario de tecnica:
- **PERMITIDO no corpo:** nomes de **tecnica/algoritmo** consolidados de mercado (P4) — ex.: "histogram matching", "Reinhard color transfer", "optical flow para coerencia temporal", "segmentacao de pele por espaco de cor". Isso e vocabulario, nao stack.
- **PROIBIDO no corpo -> vai para `_stack-signals.md`:** nomes de **biblioteca/framework/produto** — ex.: OpenCV, FFmpeg, PyTorch, um servico gerenciado. Sao candidatos nao-vinculantes; o **Stack Gate decide**.
- Produto no corpo do report = finding `solution_design_stack_leakage`.

---

---

## 4-bis. Escrita ubiqua — o alvo e os stages tem NOME registrado (v1.128.0+)

A decupagem nomeia coisas: stages, componentes, contratos. **Nomear e o ponto em que o vocabulario diverge**, e ate aqui cada rodada nomeava por conta propria.

**Regra.** Consultar `core/ontology/` (quando existe) **antes** de cunhar nome:

1. **Termo que ja existe no registro e reusado literalmente.** Cunhar sinonimo para conceito registrado e `ubiquitous_language_drift` nascendo no upstream.
2. **Termo novo que a decupagem precisa criar e REGISTRADO** — com `kind`, `definition` e **`is_not[]`** —, `declared_by` apontando esta capacidade. *Um nome que so existe dentro de uma rodada datada e um nome que a modelagem nao herda.*
3. **Palavra declarada `forbidden` em `_disambiguation.md` nao aparece nua.** O `io_contract` de um stage que recebe "cliente" nao diz `cliente` — diz a forma qualificada.

**E o `io_contract` declara CHAVES, nao prosa.** *"Recebe os dados do usuario"* nao e contrato; `{usuario_id, locale, consentimento_em}` e. Um contrato de fronteira sem nome de campo e uma frase que o implementador vai ter de adivinhar — e adivinhar na fronteira e onde os defeitos de integracao nascem. As chaves entram em `core/ontology/_key-contracts.md` quando a entidade atravessa modulos.

Sem `core/ontology/`, nada muda: a regra e **aditiva** e so vale quando o registro existe.

---

## 5. Regua de prioridade + human-gate (reuso do Deepen)

- **Gate de viabilidade (S1):** o veredito `go/no_go/go_with_conditions` e o human-gate primario. `no_go`/`go_with_conditions` param para decisao.
- **Cards P0** — decisoes tecnicas/de-produto abertas dentro da decupagem (ex.: "aceitamos degradacao de qualidade para caber no budget de latencia, ou exigimos o budget maior?") reusam o card do Deepen (`skills/deepen-opacity-classes/SKILL.md` Secao 3): `Onde` / `Decisao aberta` / `Opcoes` / `Recomendacao` / `Custo de deixar aberto`. Batchable.
- **P1/P2** — decisoes com leitura defensavel clara sao propostas como default (P1 destacado; P2 registrado), o operador confirma.

---

## 6. Deferral ao DAG (nao invadir a modelagem — P3)

Reusa a regra de deferral do Deepen (`skills/deepen-opacity-classes/SKILL.md` Secao 5): cada decisao da decupagem e cruzada contra `_core/DECISION_AXES_BY_LENS.md`. **Se o "como" de um stage casa com um eixo de DAG de alguma lente** — e um **eixo de MODELAGEM**: registrar em `deferred_axes[]` (`lens-NN#eixo`), **nao decidir**. **Litmus:** se a lente daquela onda EXISTE para tomar a decisao (ex.: a estrategia de particao de modulo e eixo da Lente 10; a fronteira de acoplamento e eixo da Lente 14), defira. Se e substancia algoritmica que a modelagem nao cobre (a escolha da tecnica de transferencia de cor, o mecanismo de coerencia temporal), decupa. O Solution Design **entrega a substancia tecnica** e **defere a decisao arquitetural** que as lentes possuem.

---

## 7. Materializacao (rodadas datadas per-feature; para na materializacao)

- Cria `core/solution-design/` na primeira invocacao + o `README.md` do topic + a subpasta `{capability}/`.
- A cada chamada, uma pasta nova `core/solution-design/{capability}/solution-design-{run-id}/` (run-id fs-safe via `python3 hooks/get_timestamp.py --fs-safe` (v1.91.0+ — o helper EMITE a forma; ate a v1.90.0 seis capacidades derivavam a mesma cirurgia de string a partir de prosa, sem validador, e o erro e PERMANENTE porque rodada e imutavel)).
- Dentro: o **report** (`_solution-design.md`, file_kind `solution_design_report`) — S1-S4 + `deferred_axes[]` + cards P0; e `_stack-signals.md` (file_kind `solution_design_stack_signals`) quando ha sinais de biblioteca/produto. Se o report cruzar 50kB, fragmenta por **P19** (indice + `parts/` 01-feasibility/02-architecture/03-algorithm/04-spec).
- **Para na materializacao:** `pointed_from_briefing: false`; **nao** escreve no alvo/briefing automaticamente; sugere `/canonize`. O operador decide.
- **Sem `AGENTS.md`/`CLAUDE.md` nas pastas** — o `_solution-design.md` (ou o indice) e o substrato; o `README.md` do topic lista as capabilities e rodadas.

---

## 8. Verificacao + anti-padroes

**Verificacao mecanica (antes de fechar):**
- S1 tem **veredito** (`feasibility_verdict`).
- Todo stage de S2 tem **`io_contract` + `preserved_invariants`**.
- Nenhum **produto/biblioteca no corpo** (so tecnicas; produtos em `_stack-signals.md`).
- Todo stage que e eixo de modelagem esta em **`deferred_axes[]`** (nao decidido).
- **Uma** feature por rodada (litmus de escopo).

**Anti-padroes:**
- **Vazar stack** — nomear OpenCV/PyTorch no corpo. Mitigacao: `_stack-signals.md` (Secao 4).
- **Invadir a modelagem** — decidir a particao de modulo (Lente 10) ou a direcao de acoplamento (Lente 14). Mitigacao: deferral ao DAG (Secao 6).
- **Desenhar o macro** — decupar o produto inteiro em vez de uma feature. Mitigacao: litmus de escopo (Secao 2).
- **Duplicar harness/system-planes** — redesenhar o ambiente cognitivo ou os planes. Mitigacao: a fronteira da Secao 1 (entrega ao harness/plane, nao redesenha).
- **Pular a viabilidade** — decupar sem veredito. Mitigacao: S1 obrigatorio + gate.
- **Escrever no alvo/briefing automaticamente** — Mitigacao: para na materializacao (Secao 7).

---

## 9. Referencias cruzadas canonicas

- **Agente consumidor:** `agents/briefing/solution-design-writer.md`.
- **Skill publica:** `skills/solution-design/SKILL.md`.
- **Biblioteca reusada:** `skills/deepen-opacity-classes/SKILL.md` (card + P0/P1/P2 + deferral), `skills/foresight-presentation/SKILL.md`.
- **Insumos upstream:** `agents/briefing/architecture-vision-writer.md`, `skills/harness-9-dimensions/SKILL.md`, `skills/harness-integration-planes/SKILL.md`.
- **Fronteira de modelagem:** `_core/DECISION_AXES_BY_LENS.md` (deferral); lentes consumidoras `lens-04-behavior`, `lens-10-structural`, `lens-13-orchestration` (primarias), `lens-01-domain`, `lens-21-harness`, `lens-08-tests`, `lens-02-requirements` (secundarias).
- **Schema:** `schemas/core/solution-design-artifact-schema.md`.
- **Templates:** `templates/core/solution-design-readme.md`, `templates/core/solution-design-report.md`, `templates/core/solution-design-stack-signals.md`.
- **Protocolos:** `_core/CORE_FOLDER_PROTOCOL.md`, `_core/COHESIVE_FRAGMENTATION_PROTOCOL.md`, `_core/TIMESTAMP_PROTOCOL.md`, `_core/EMPIRICAL_PROTOCOL.md`.
- **Canonizacao:** `skills/canonize/SKILL.md`.
