# Protocolo de Território das Lentes — a estrada que faltava (v1.152.0+)

**Tipo:** protocolo canônico do plugin.
**Consumidores:** as 32 lentes (produtoras do bloco `governs:`), `sdd-substrate` (o `territory_map` do projeto), `sdd-slice` (`touches[]`), `spec-reviewer` (`lens_territory_gap`), `brain-map` (o `lens_coverage_index`), `/status`, `/readiness`, `self-improve` (ao criar lente ou classe).
**Projeção derivada:** `_core/LENS_TERRITORY_MAP.md`, gerado por `hooks/derive_lens_territory.py`.

---

## 1. O enunciado

> **Uma lente viaja quando tem estrada.** Se o artefato não compila sem ela, ela chega sozinha. Se não, alguém precisa lembrar — e lembrar não é mecanismo.

---

## 2. O que foi medido

Um corpus de **26 fatias** e **165 pares (fatia, lente) distintos**, lido do grafo materializado — não de prosa, porque *menção em prosa não é âncora no grafo*: a primeira medição, feita por busca textual de `lens-NN` no texto das fatias, achou 18% de ausência; refeita contra as arestas tipadas, achou **84%**.

| lentes | fatias que as ancoram |
|---|---|
| domínio 80% · privacidade 65% · riscos 57% · comportamento 46% | as que **viajam** |
| eventos 38% · observabilidade 34% · testes 30% · dados 26% | as que viajam **às vezes** |
| **custo, plataforma, release, conteúdo, estrutural, times, experiência** | **uma fatia cada (3%)** |
| requisitos, oportunidades, evolução, posicionamento | 0 — estratégicas, defensável |

**A onda 7 inteira** — plataforma, release, custo — está em 3%. E não há padrão de quem lembrou: uma fatia olhou custo porque mexia em dinheiro; outra olhou plataforma porque mexia em chave de criptografia.

> **Nenhuma olhou porque o processo mandou.**

---

## 3. O mecanismo: as duas estradas que existiam

Uma lente chegava à fatia por um de dois caminhos, e as sete de 3% não tinham nenhum:

1. **Necessidade de compilar.** Domínio, comportamento e eventos chegam porque a fatia não existe sem eles. É a estrada mais forte que há, e ela não precisa de gate.
2. **O canal `core/`** do `sdd-slice` §4.3 — o *lift* de substrato transversal canonizado.

**E aqui está a observação que muda o desenho:**

> **O canal `core/` não substitui a lente — ele a CONTORNA.**

Fatias que liftaram `core/devops` (a postura de entrega) seguem **sem ancorar `lens-25` (release, 3%) nem `lens-23` (plataforma, 3%)**. O substrato empírico chegou; a modelagem que o governa, não. São coisas diferentes e a diferença não é sutil:

| | `core/{tema}/` | a lente |
|---|---|---|
| responde | *o que foi decidido em campo* | *como isso é governado no produto* |
| natureza | verdade empírica, validada na prática | modelagem, com eixos de DAG e trade-off declarado |
| quando nasce | pré-modelagem, opt-in | na onda, sob gate |

**Regra que decorre, e ela é normativa:** preencher `transversal_bindings` **não satisfaz** a cobrança de âncora de lente. Um binding declarado e uma lente ancorada respondem a perguntas diferentes, e tratar um como substituto do outro é a razão de sete lentes estarem em 3% num corpus onde o `core/` foi usado.

---

## 4. A cura: inverter o gatilho

Hoje o §4.3 pergunta:

> *"a fatia toca uma superfície transversal com substrato canonizado?"*

Essa pergunta tem **antecedente opt-in**: ela só dispara onde alguém já canonizou. O projeto que mais precisa é o que menos dispara — a mesma dependência de bootstrap que a v1.144.0 diagnosticou no `transversal_decisions[]` e curou com um irmão estrutural.

A pergunta que cobre o caso é:

> **"a fatia toca um ARTEFATO que alguma lente governa?"**

E ela é **derivável do que a fatia escreve** — não depende de lembrança, não depende de adoção prévia, e transforma a cobrança num gate com **denominador real**.

---

## 5. As duas camadas, e por que são duas

| camada | o quê | onde | quem escreve |
|---|---|---|---|
| **universal** | a **classe** de artefato que cada lente governa | `governs:` nos 32 schemas → `_core/LENS_TERRITORY_MAP.md` | o plugin, à mão, sob falha dura |
| **por projeto** | o **glob** que realiza cada classe | `sdd/substrate.md#territory_map` | `sdd-substrate` propõe; o operador aprova |

**Por que não uma só.** Um Next+Drizzle realiza `persistence_schema` em `drizzle/**` e `**/*.sql`; um Django+Postgres o realiza em `*/migrations/*.py`. Cravar caminhos no plugin seria cravar a stack de um projeto na doutrina de todos — o erro que o Stack Gate existe para não cometer. Cravar só o glob, sem a classe, deixaria cada projeto reinventando o vocabulário, e um vocabulário reinventado por projeto não é vocabulário.

> **A classe é universal; o glob é do projeto.**

---

## 6. O enum é fechado, e as 15 classes

`analytics_surface` · `delivery_pipeline` · `domain_model` · `entitlement_surface` · `event_contract` · `external_contract` · `human_operation` · `model_invocation` · `observability_surface` · `package_boundary` · `persistence_schema` · `security_surface` · `systems_topology` · `test_harness` · `user_surface`

**Fechado por desenho.** Uma classe que qualquer lente pudesse inventar não é vocabulário compartilhado: o `territory_map` do projeto traduz **deste** enum para globs, e uma classe fora dele não teria tradução. Acrescentar classe é mudança de plugin, com bump e migração — não decisão de lente.

---

## 7. `primary` vs `secondary` — o gate conta primary

- **`primary`**: esta lente **responde** pelo artefato. É ela que o gate cobra.
- **`secondary`**: esta lente **consulta** o artefato. É conselho endereçado a quem escreve a fatia, e **nunca satisfaz sozinha** a cobrança.

*Uma fatia que toca `user_surface` e ancora só a lente de privacidade não olhou para a superfície* — ela olhou para o consentimento que aparece nela. As duas coisas são legítimas e diferentes.

---

## 8. As quatro lentes estratégicas — exclusão DECLARADA

`lens-02-requirements`, `lens-15-opportunities`, `lens-18-evolution` e `lens-24-positioning` não governam classe nenhuma, e **isso está escrito no schema de cada uma, com razão**.

O padrão comum: elas incidem sobre o artefato **de outra lente** (o NFR é sobre a plataforma alheia), sobre o artefato **que ainda não existe** (a oportunidade), sobre o **tempo** de um artefato qualquer (a evolução), ou sobre **nada no repositório** (o posicionamento).

> *Uma lente ausente do denominador sem razão é indistinguível de uma lente esquecida* — e as duas têm curas opostas. Por isso a exclusão é um campo, não um silêncio, e o derivador **bloqueia** quando a razão é rasa.

---

## 9. Os três invariantes que bloqueiam

O `hooks/derive_lens_territory.py --check` falha (exit 1) em qualquer um:

1. **Denominador fechado, auditado nos dois sentidos.** Toda lente ou governa ≥1 classe como `primary`, ou se declara `strategic` com razão substantiva. Ausência do bloco `governs:` **derruba o derivador** — é o que garante 32/32, e a razão de a falha ser dura: *um derivador que pulasse a lente sem bloco produziria um mapa menor e igualmente bem-formado, e a lente sumiria do denominador sem que nada avisasse.*
2. **Toda classe do enum tem ≥1 lente `primary`.** Classe sem dono é uma linha do gate que nunca pode disparar.
3. **Nada fora do vocabulário fechado** — nem classe, nem `role`, nem razão vazia.

Mais o byte-a-byte: o mapa em disco tem de ser idêntico a `generate(schemas)`, ou `lens_territory_not_derived`.

---

## 10. Por que este formato, e não uma tabela à mão

O plugin tem os dois experimentos rodados, e o resultado é conhecido:

| precedente | resultado |
|---|---|
| `lens_relations:` nos 32 schemas + `derive_lens_matrix.py` (v1.132.0) | **funciona** — e nasceu medindo que, quando a relação era prosa nos dois lados, **57% das arestas divergiam** |
| a tabela de eixos do `experience-stack-protocol` | forma certa, **zero enforcement**: nenhum hook a lê, nenhuma categoria a audita, e a coluna que aponta a Lente 7 casa **por coincidência textual** |

A diferença entre os dois não é o conteúdo — é que um tem derivador com falha dura e o outro é um documento. *Uma tabela que ninguém executa envelhece na velocidade em que o projeto muda, e não avisa quando envelheceu.*

---

## 11. Referências

- `_core/LENS_TERRITORY_MAP.md` — a projeção derivada.
- `hooks/derive_lens_territory.py` — o derivador (`--check`, `--self-test`).
- `_core/TRANSVERSAL_DECISION_PROTOCOL.md` — o canal declarativo e o seu irmão estrutural (v1.144.0); este protocolo generaliza a mesma lição de um território para quinze.
- `_core/LENS_RELATION_MATRIX.md` + `hooks/derive_lens_matrix.py` — o molde literal.
- `_core/DAG_DERIVATION_CONTRACT.md` — a doutrina *no reverse writes*.
- `schemas/sdd/substrate-schema.md` §`territory_map` — a camada por projeto.
