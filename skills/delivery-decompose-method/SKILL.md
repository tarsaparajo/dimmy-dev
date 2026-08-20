---
name: delivery-decompose-method
description: "Skill protocolar canonica (v1.138.0+) da metodologia da Decomposicao de Entrega — o momento que a v1.119.0 NOMEOU e nunca construiu. Os quatro estagios que passam a rodar ANTES de qualquer /spec (D0 inventario das unidades entregaveis varrendo briefing + toda a modelagem + os substratos core/, G gate de recorte que produz o mapa F1..Fn, D1 substrato NAO-DECISORIO por unidade, D2 veredito com revisao adversarial de contexto fresco), o litmus da unidade entregavel, a enumeracao DETERMINISTICA a partir dos ids que as lentes ja declaram, os cinco criterios de fronteira entre fatias e os anti-padroes. Consumida internamente por delivery-distiller. NAO invocavel diretamente. Instancia o DISTILLATION_PROTOCOL (D1-D6), da PRODUTOR ao delivery_map[]/task_flag_matrix[]/slice_id_convention orfaos desde a v1.119.0, e reusa o sdd-substrate (a consolidacao nao-decisoria) e o wave-distill-method (o molde) como BIBLIOTECA."
non_user_invocable: true
protocol_skill_role: internal_canonical_reference
---

# Skill Protocolar — Delivery Decomposition Method

**Tipo:** Skill protocolar interna, nao invocavel diretamente.
**Consumidor primario:** `delivery-distiller`.
**Doutrina que instancia:** `_core/DISTILLATION_PROTOCOL.md` (D1-D6).
**Biblioteca reusada (nao forkada):** `agents/sdd/sdd-substrate.md` (a consolidacao **nao-decisoria** e o insumo), `skills/wave-distill-method/SKILL.md` (o **molde**, um andar acima), `_core/RECONNAISSANCE_PROTOCOL.md`, `_core/LENS_RELATION_MATRIX.md`.

---

## 1. Filosofia canonica — o momento que foi nomeado e nunca construido

A v1.119.0 escreveu, em `schemas/sdd/delivery-cut-schema.md`, a frase que define esta capacidade:

> *"A entrada no SDD e **a unica transicao do pipeline sem um passo que decide a FORMA da fase seguinte**. Modelagem tem o DAG; arquitetura tem o Architecture Gate; stack tem o Stack Gate. A decomposicao em fatias acontecia **dentro do `sdd-slice`**, sem portao — e as quatro decisoes abaixo eram tomadas como efeito colateral de escrever a primeira spec."*

Ela declarou `delivery_map[]`, `task_flag_matrix[]`, `subsystem[]` e `slice_id_convention: "F{n}"`. **E parou ai.** Medido antes desta release:

| Verificacao | Resultado |
|---|---|
| Produtores de `delivery_map[]` | **0** |
| Citacoes do gate em `agents/sdd/sdd-slice.md` | **0** |
| Citacoes do gate em `skills/spec/SKILL.md` | **0** |
| Onde a doutrina do gate estava documentada | **`skills/task/SKILL.md`** — duas fases depois, por fatia |

> **O agente que cria o recorte e a skill que o invoca nunca ouviram falar do gate que governa o recorte.** E o momento que decide a forma de toda a fase seguinte foi documentado na skill que so existe **depois** que a forma ja foi decidida.

Na pratica, ate a v1.137.0: `/spec <nome da fatia>` criava **um recorte por vez**, com o escopo vindo do prompt do operador em linguagem natural. O passo §1 do `sdd-slice` era uma frase — *"montar documento com ancoras tipadas"*.

**E a consequencia estava em producao.** O `/status` sugere go-live quando `deliveries_implemented >= deliveries_planned` — e `deliveries_planned` conta **os planos que existem**, nunca os que a modelagem exige. *Um projeto que recortou 3 fatias de uma modelagem que implicava 18 recebia "todas as entregas planejadas implementadas".*

---

## 2. O litmus da unidade entregavel

A **unidade entregavel** e o menor pedaco da modelagem que pode ser entregue e verificado sozinho.

**Entra** o que a modelagem **declara com id proprio** e que produz efeito observavel: um cenario BDD (Lente 4), um invariante de dominio (Lente 1), uma transicao de estado (Lente 11), uma superficie (Lente 31), um contrato da matriz do substrato, um NFR com SLO (Lente 2/17).

**Nao entra** o que e **estrutura sem entrega**: um bounded context (e onde a unidade vive, nao a unidade), uma escolha de stack (e materia, decidida no gate), um principio de arquitetura (e forma).

> *Se ninguem consegue dizer o que muda no produto quando aquilo existe, nao e unidade entregavel — e contexto.*

**Uma unidade pertence a exatamente uma fatia.** A sobreposicao e o defeito que o `boundary` do mapa existe para impedir: duas fatias que reivindicam a mesma unidade produzem trabalho duplicado ou — pior — trabalho que **as duas acham que a outra fez**.

---

## 3. Os quatro estagios

### D0 — `distill`: o inventario das unidades entregaveis

Varre **o briefing, todas as ondas de modelagem e os substratos `core/` canonizados**, mais o `sdd/substrate.md` quando existe.

**A enumeracao aqui e majoritariamente `deterministic`, e isso e a boa noticia desta capacidade.** Diferente do briefing em prosa (que obrigou o `/wave-distill` a `model_proposed` com duas passadas), **as lentes ja declaram ids fechados**: cenarios, invariantes, transicoes, superficies e contratos tem identificador estavel. O `enumeration_command` e re-executavel, e o denominador **nao depende de julgamento**.

Onde a lente nao estrutura (prosa de requisito, NFR narrado), `model_proposed` com **contra-cheque por outro eixo**: por lente numa passada, por bounded context na outra.

Por unidade: classificacao fechada (`nature` do enum de unidade, `coupling`, `disposition`), `depends_on[]` + `precedence_rule`, `read_in_full`, `source_anchor` e `already_covered_by` quando aplicavel.

**`already_covered` aqui cobre um caso concreto e frequente:** a unidade ja entregue por uma fatia anterior, num projeto que ja rodou SDD. Sem o valor, *"esta decomposicao nao cobriu"* e *"ja foi entregue"* saem iguais — e o primeiro e lacuna, o segundo e saude.

### G — `gate`: o recorte em `F1..Fn`, e o mapa

**Aqui nasce o `delivery_map[]`** — o campo orfao desde a v1.119.0 finalmente ganha produtor.

O agente **propoe** o recorte; o operador **decide**. Suspensao real com retomada por comando (`_core/DISTILLATION_PROTOCOL.md`, o teste do gate).

**Os cinco criterios de fronteira** — cada fatia declara qual deles a justifica, em `rationale`:

| Criterio | A fronteira cai onde… |
|---|---|
| `contract_boundary` | um contrato versionado separa as duas partes |
| `subsystem_boundary` | as unidades vivem em subsistemas diferentes do `substrate.md` |
| `journey_completeness` | a fatia entrega uma jornada inteira, ponta a ponta |
| `dependency_cut` | tudo que a fatia precisa ja existe quando ela comeca |
| `risk_isolation` | a fatia isola uma aposta (estocastico, integracao instavel) para falhar barato |

> **`rationale` responde *"por que ESTA fronteira e nao a vizinha"*** — a pergunta que o schema da v1.119.0 fez e nao tinha quem respondesse. Um recorte sem racional e indefensavel, e e o primeiro que a execucao vai querer violar quando o prazo apertar.

Junto no gate: `task_flag_matrix[]` **por unidade**, nunca por escalar global. *Medido na v1.119.0: `evaluation_required` era verdadeiro para **1 de 13** unidades sob um flag global — um flag global que vale para 1/13 nao e um default, e uma afirmacao errada sobre 12 unidades.*

E `slice_id_convention: "F{n}"`, conferido contra a tabela de prefixos ocupados (`S` do `/security`, `D` do `/devops`, `V` do `/data-vision`, `C` do `/compliance`).

### D1 — `substrate`: um substrato por fatia, nao-decisorio

Molde: `sdd-substrate`. **Reune, nao decide.**

Por fatia `Fn`: as unidades que ela contem, as ancoras que cada unidade traz, o que a fatia **pressupoe** das fatias anteriores (com ancora), e os subsistemas que ela toca (conferidos contra `substrate.subsystem_map`).

**Lacuna nao e preenchida:** vira `open_question` ou, quando for eixo de modelagem, **volta para a onda** — nao e resolvida aqui. *Preencher no substrato seria a decomposicao modelando, e a modelagem ja aconteceu.*

### D2 — `verdict`: o veredito adversarial

Contexto fresco (D6). Confronta **inventario x mapa**: toda unidade `core` esta em exatamente uma fatia? Toda fatia tem racional de fronteira? Ha unidade em duas fatias? Ha fatia vazia?

**Reprovacao devolve o mapa inteiro**, nunca uma fatia — mover uma unidade de fatia muda a fronteira das duas vizinhas, e um mapa remendado nunca foi revisado como mapa.

---

## 4. O que a decomposicao NAO faz

- **Nao escreve spec.** Ela produz o **mapa**; o `/spec Fn` escreve a spec da fatia.
- **Nao decide stack nem forma.** Os gates ja congelaram.
- **Nao reabre modelagem.** Unidade que revela lacuna de modelagem **volta para a onda** com `reopening_reason` — nao vira decisao aqui.
- **Nao ordena o trabalho por prazo.** `order` e **dependencia**, nunca cronograma.

---

## 5. Anti-padroes

- **Inventariar bounded contexts em vez de unidades entregaveis.** O contexto e **onde** a unidade vive, nao a unidade. Um inventario de contextos tem 8 itens onde o de unidades tem 200 — e recortar 8 itens em fatias e recortar o mapa, nao o territorio.
- **Fatia sem racional de fronteira.** Indefensavel, e a primeira a ser violada.
- **Unidade em duas fatias.** Produz trabalho duplicado ou — pior — trabalho que **as duas acham que a outra fez**.
- **Flag global no `task_flag_matrix`.** Medido: verdadeiro para 1 de 13.
- **`order` como cronograma.** E dependencia. Data em ordem de fatia e ficcao com aparencia de compromisso.
- **Decidir no substrato.** D1 e nao-decisorio.
- **Veredito por quem produziu o mapa.** Autoavaliacao com nome de revisao.
- **Renomear ids de fatias existentes.** A propria v1.119.0 proibe: *"um id renomeado quebra toda ancora que aponta para ele"*. Projeto legado declara a convencao **como ela e de fato**.
- **Tratar o mapa como imutavel.** Ele e **estavel e versionado**: fatia nova entra por revisao com `supersedes`, sob human-gate.

## 6. Referencias cruzadas canonicas

- `_core/DISTILLATION_PROTOCOL.md` — D1-D6, o teste do gate, os criterios de aceite.
- `schemas/sdd/delivery-cut-schema.md` — o gate que esta capacidade finalmente executa.
- `agents/sdd/sdd-substrate.md` — o precedente nao-decisorio e o insumo.
- `skills/wave-distill-method/SKILL.md` — o molde, um andar acima.
- `_core/REOPENING_VOCABULARY_PROTOCOL.md` — a unidade que volta para a onda.
