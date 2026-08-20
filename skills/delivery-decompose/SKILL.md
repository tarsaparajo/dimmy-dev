---
name: delivery-decompose
description: Delivery Decomposition (v1.138.0+) — o momento que decide a FORMA da fase SDD, e que a v1.119.0 nomeou sem construir. Antes de qualquer /spec, quatro estagios em turnos separados: D0 `distill` inventaria as UNIDADES ENTREGAVEIS varrendo o briefing, todas as ondas de modelagem e os substratos core/ (enumeracao majoritariamente DETERMINISTICA, porque as lentes ja declaram ids fechados — diferente do briefing em prosa); G `gate` recorta as unidades em F1..Fn e produz o delivery_map[], com racional de fronteira por fatia e task_flag_matrix POR UNIDADE; D1 `substrate` consolida um substrato NAO-DECISORIO por fatia; D2 `verdict` fecha com revisao adversarial de contexto fresco. O mapa vira o universe_source do /spec (que passa a bloquear fatia fora dele, com caminho rapido que a REGISTRA), do coverage_gaps do spec-reviewer (hoje sem denominador e sem declarar que nao tem) e do sdd_progress (que hoje conta o proprio numerador — e e sobre ele que o /status sugere go-live). Da produtor aos campos orfaos delivery_map[], task_flag_matrix[] e slice_id_convention.
argument-hint: "[distill | gate | substrate | substrate <slice-id> | verdict | status | add <slice-id>]"
non_user_invocable: false
protocol_skill_role: public_invocable
allowed-tools: [Read, Write, Edit, Glob, Grep, Bash]
---

# /decompose — Delivery Decomposition

## Contexto

É o momento em que a modelagem inteira vira **N fatias de entrega** (`F1..Fn`), **antes** de qualquer spec. Materialização em `{brain}/sdd/_decomposition/`, resolvida pela track ativa.

**Ele foi nomeado na v1.119.0 e nunca construído.** O schema do recorte diz, com todas as letras:

> *"A entrada no SDD é **a única transição do pipeline sem um passo que decide a FORMA da fase seguinte**. Modelagem tem o DAG; arquitetura tem o Architecture Gate; stack tem o Stack Gate. A decomposição em fatias acontecia **dentro do `sdd-slice`**, sem portão."*

Ele declarou `delivery_map[]`, `task_flag_matrix[]` e `slice_id_convention: "F{n}"` — e **nenhum agente jamais os escreveu**. A doutrina do gate ficou parada no `/task`, que roda duas fases depois, por fatia. *O momento que decide a forma de toda a fase seguinte estava documentado na skill que só existe depois que a forma já foi decidida.*

**E a consequência estava em produção:** o `/status` sugere go-live quando `deliveries_implemented >= deliveries_planned` — e `deliveries_planned` conta **os planos que existem**, nunca os que a modelagem exige. Um projeto que recortou 3 fatias de uma modelagem que implicava 18 recebia *"todas as entregas planejadas implementadas"*.

## Os quatro estágios (turnos separados)

### D0 — `distill`: as unidades entregáveis

Varre o briefing, **todas as ondas de modelagem** e os substratos `core/` canonizados, mais o `sdd/substrate.md`.

**A unidade entregável** é o menor pedaço da modelagem que pode ser entregue e verificado sozinho: um cenário BDD, um invariante, uma transição de estado, uma superfície, um contrato, um NFR com SLO. *Se ninguém consegue dizer o que muda no produto quando aquilo existe, não é unidade entregável — é contexto.*

**A enumeração aqui é majoritariamente `deterministic`**, e essa é a boa notícia: diferente do briefing em prosa, **as lentes já declaram ids fechados**. O `enumeration_command` é re-executável e o denominador **não depende de julgamento**.

**Termina no human-gate**, com `universe_size`.

### G — `gate`: o recorte em `F1..Fn`

**Aqui nasce o `delivery_map[]`.** O agente propõe; o operador decide, com suspensão real.

Cada fatia declara `boundary`, `order` (dependência, **nunca cronograma**) e `rationale` — que responde *"por que ESTA fronteira e não a vizinha"*, com um dos cinco critérios: `contract_boundary`, `subsystem_boundary`, `journey_completeness`, `dependency_cut`, `risk_isolation`.

Junto: `task_flag_matrix[]` **por unidade**. *Medido: `evaluation_required` era verdadeiro para 1 de 13 unidades sob um flag global — um flag global que vale para 1/13 não é um default, é uma afirmação errada sobre 12 unidades.*

### D1 — `substrate`: um substrato por fatia, não-decisório

Molde do `sdd-substrate`: reúne o que a modelagem já disse sobre as unidades da fatia, o que ela pressupõe das anteriores, e os subsistemas que toca. Lacuna vira `open_question` ou **volta para a onda** — nunca é resolvida aqui.

### D2 — `verdict`: o veredito adversarial

Contexto fresco. Toda unidade `core` está em exatamente uma fatia? Toda fatia tem racional? Há unidade em duas fatias? **Reprovação devolve o mapa inteiro** — mover uma unidade muda a fronteira das duas vizinhas.

## O que muda no `/spec`

```
/decompose distill → [gate] → substrate → verdict → o mapa F1..Fn
   → /spec F3 → /plan → /task → /implement
```

- **Com mapa:** `/spec F3` roda. `/spec fatia-que-não-existe` **bloqueia**, e oferece `/decompose add` — que a **acrescenta ao mapa** com racional, em vez de contorná-lo. *Um mapa que se contorna sem registro deixa de ser denominador com o tempo.*
- **Sem mapa** (projeto legado): `/spec` avisa e segue, exatamente como antes.

## Regras

- **Não escreve spec.** Produz o mapa; o `/spec` escreve a spec.
- **Não reabre modelagem.** Unidade que revela lacuna **volta para a onda**, com razão registrada.
- **`order` é dependência, nunca cronograma.**
- **O mapa é estável e versionado**, não rodada datada — o downstream o cita continuamente. Fatia nova entra por revisão com `supersedes`, sob human-gate.
- **Não renomeia id de fatia existente.** *Um id renomeado quebra toda âncora que aponta para ele* (v1.119.0).
- **Escrita ubíqua.** Unidades e fatias nomeadas com termos de `core/ontology/`.

## Comandos de exemplo

```
/decompose distill        # inventaria as unidades entregaveis; para no gate
/decompose gate           # recorta em F1..Fn, com racional de fronteira
/decompose substrate      # um substrato nao-decisorio por fatia
/decompose verdict        # revisao adversarial de contexto fresco
/decompose status         # as duas contagens
/decompose add F19        # acrescenta uma fatia ao mapa, com racional
```

## Pré-condições

- Onda 8 modelada e `wave-review` da Onda 8 sem `critical` pendente (é a modelagem inteira que está sendo recortada).
- `sdd/substrate.md` recomendado — o mapa de subsistemas ancora o critério `subsystem_boundary`.

## Referências

- `skills/delivery-decompose-method/SKILL.md` — o método.
- `schemas/sdd/delivery-decomposition-schema.md` — a forma dos artefatos.
- `schemas/sdd/delivery-cut-schema.md` — o gate que esta capacidade executa.
- `_core/DISTILLATION_PROTOCOL.md` — D1-D6 e o teste do gate.
