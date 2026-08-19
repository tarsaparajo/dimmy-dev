---
name: launch-strategy-method
description: "Skill protocolar canonica (v1.131.0+) da metodologia do Launch & Evolution Strategy — a pipeline de tres fases (R0 capacidades candidatas a recorte, execucao por capacidade, sintese com 2-3 propostas e human-gate), o catalogo de 8 dimensoes de investigacao, a TAXONOMIA DO SEAM (adapter | extension_point | schema_slot | event_contract | flag | boundary) com beneficiario nomeado obrigatorio, a forma do _launch-map.md (increments[] + seams[] + deferred_capabilities[]), o contrato de consumo nao-vinculante-com-dentes (deferred_capability_without_seam) e os anti-padroes. Consumida internamente por launch-strategy-writer. NAO invocavel diretamente. Reusa o RECONNAISSANCE_PROTOCOL, o stack-strategy-method (seams de materia) e a doutrina do Deepen (P0/P1/P2, card, deferral ao DAG) como BIBLIOTECA."
non_user_invocable: true
protocol_skill_role: internal_canonical_reference
---

# Skill Protocolar — Launch Strategy Method

**Tipo:** Skill protocolar interna, nao invocavel diretamente.
**Consumidor primario:** `launch-strategy-writer`.
**Biblioteca reusada (nao forkada):** `_core/RECONNAISSANCE_PROTOCOL.md`, `skills/stack-strategy-method/SKILL.md` §5 (seams de **materia**), `skills/deepen-opacity-classes/SKILL.md` (o card), `_core/NEGATIVE_SCOPE_PROTOCOL.md` (o que o produto decidiu NAO ser — distinto do que foi **adiado**).
**Consumidores do produto:** as 32 lentes e os dois gates apos `/canonize`; `sdd-slice` (o recorte de entrega herda o incremento).

---

## 1. Filosofia canonica

A pipeline sabia modelar o produto **inteiro** e sabia cortar **fatias de entrega** (SDD, muito depois dos gates). **Entre os dois nao havia nada** — nenhum lugar onde se decide o que entra no primeiro lancamento, o que fica para depois, e sobretudo **o que o primeiro lancamento precisa construir para o depois entrar limpo**.

> **Uma capacidade adiada sem o seam que a receba nao foi adiada: foi cortada.** E ninguem descobre isso no momento do corte — descobre-se meses depois, reescrevendo, quando o custo ja e irreversivel e a decisao original ja foi esquecida.

**A fronteira, que evita quatro confusoes:**

| Nao confundir com | Diferenca |
|---|---|
| **Roadmap** | nao ha data, nao ha estimativa. `increments[]` e **ordem com dependencia**, nao calendario |
| **Escopo negativo** (`NEGATIVE_SCOPE_PROTOCOL`) | aquilo o produto decidiu **NAO ser**; isto o produto decidiu fazer **depois**. Confundir os dois faz uma capacidade adiada desaparecer do registro |
| **Delivery cut do SDD** | aquele recorta **entrega** dentro de um escopo ja congelado, depois dos gates; este recorta **escopo de lancamento**, antes deles |
| **MVP** | MVP e um vocabulario de aposta (*"o minimo para aprender"*); isto e um vocabulario de **sequencia com seam** (*"o minimo agora, e o que ele constroi para o resto"*) |

---

## 2. O seam (o coracao da capacidade)

O termo e de Michael Feathers: **o ponto onde se pode alterar o comportamento do sistema sem editar naquele ponto**. Aqui, o compromisso concreto que o incremento 0 assume em nome dos incrementos futuros.

| `kind` | O que e | Exemplo de custo se ausente |
|---|---|---|
| `adapter` | a fronteira atras da qual o fornecedor/implementacao pode trocar | trocar de provedor vira reescrita de dominio |
| `extension_point` | o ponto declarado onde comportamento novo se pluga | o comportamento novo vira `if` espalhado |
| `schema_slot` | o campo, tabela ou namespace reservado desde ja | migracao de dados com downtime sobre base populada |
| `event_contract` | o evento emitido hoje que o consumidor de amanha vai ouvir | reprocessar historico que nunca foi emitido |
| `flag` | a chave que liga a capacidade quando ela chegar | deploy acoplado a release de negocio |
| `boundary` | a fronteira de modulo que impede o acoplamento que hoje seria mais rapido | o modulo futuro nasce dentro do modulo errado |

**Todo seam declara beneficiario.** `required_by_increment` nomeia **qual** incremento futuro depende dele.

> *Um seam sem beneficiario nomeado e over-engineering com vocabulario melhor* — e a capacidade nao existe para autorizar abstracao especulativa, existe para **pagar a conta de uma adiamento especifico**.

E declara `stack_implication` (o que exige do Stack Gate) e `cost_if_absent` (o que custa nao te-lo). **`cost_if_absent` e o que sustenta o seam num gate**: sem ele, o seam e uma preferencia arquitetural, e preferencias perdem para prazo.

---

## 3. As tres fases

### R0 — as capacidades candidatas (`recon`)

Litmus: entra a capacidade que **poderia plausivelmente ficar para depois** — tem fronteira reconhecivel, o produto serve alguem sem ela, e adiar muda a conta. *O que nao pode ficar para depois nao e candidato a recorte: e fundacao, e fundacao entra no incremento 0 sem discussao.*

Catalogo de `kind` (**semente, nao gaiola**): `coupling_probe`, `data_dependency`, `seam_candidate`, `user_value_probe`, `regulatory_precondition`, `stack_implication`, `deferral_cost`, `sequence_risk`.

**`deferral_cost` pergunta os dois lados.** O que custa adiar **e o que custa nao adiar** — porque a pressao natural do exercicio empurra tudo para o incremento 0, e um recorte que nao adia nada nao e um recorte.

### Execucao — uma capacidade por rodada (`run`)

Responde as linhas e **propoe os seams** que aquela capacidade exigiria se fosse adiada. Os seams sao propostos **por capacidade adiavel**, nao pelo mapa inteiro — e por isso que a rodada por capacidade importa: *o seam nasce da dependencia concreta, e a dependencia concreta so aparece quando alguem olha para aquela capacidade sozinha*.

### Sintese — as propostas (`synthesize`)

**2-3 opcoes de recorte**, cada uma com trade-offs explicitos — **nunca uma**.

> *Apresentar um recorte unico transforma uma decisao de produto em fato consumado.* O recorte e a decisao mais estrategica do ciclo, e ela e do operador (P1).

Cada opcao declara: os incrementos, o que fica em cada um, os seams que o incremento 0 assume, e **o que a opcao aposta** (a premissa — mesma disciplina do `stack-strategy-method` §4). Human-gate; so depois o `_launch-map.md` final e materializado.

---

## 4. A forma do `_launch-map.md`

```yaml
increments:
  - increment_id: "LAUNCH"            # LAUNCH = incremento 0; depois EVOLUTION-1..n
    capabilities: [string]            # termos do core/ontology/
    rationale: string
    depends_on: [string]              # increment_id — ordem com DEPENDENCIA, nunca data
seams:
  - seam_id: string
    kind: adapter | extension_point | schema_slot | event_contract | flag | boundary
    built_in_increment: string        # quem CONSTROI (normalmente LAUNCH)
    required_by_increment: string     # quem DEPENDE — beneficiario nomeado, obrigatorio
    stack_implication: string
    cost_if_absent: string
    stack_seam_ref: string | null     # seam_id de core/stack-strategy/ quando e de MATERIA
deferred_capabilities:
  - capability: string
    increment: string
    seams: [string]                   # os seam_id que a sustentam
    no_seam_reason: string | null     # obrigatorio quando `seams` e vazio
    preconditions: [string]           # o que precisa ser verdade antes de ela entrar
```

**`no_seam_reason` e o campo que impede o silencio.** Ha capacidades adiadas que genuinamente nao precisam de seam — uma tela nova sobre dados que ja existem, por exemplo. Mas *"nao precisa"* precisa ser **escrito**, porque a alternativa e indistinguivel de *"ninguem pensou nisso"*.

---

## 5. O contrato de consumo — nao-vinculante, com dentes

O mapa **nao** escreve escopo no `metadata.yaml` nem no grafo. Quem congela continua sendo o Architecture Gate e o Stack Gate — o invariante da camada upstream permanece intacto.

Mas quando **canonizado**, ele e entrada obrigatoria, e nasce:

**`deferred_capability_without_seam` (`high`)** — uma lente modela capacidade de incremento diferido **sem declarar o seam** que a sustenta.

> *E assim que o mapa governa sem quebrar o invariante:* ele nao decide o escopo, ele **cobra a coerencia de quem decide**. A lente continua livre para modelar o que quiser; o que ela nao pode e modelar o depois **como se o agora nao tivesse consequencia**.

Complementos:
- **`seam_unbuilt_in_launch`** (`high`) — o incremento LAUNCH foi modelado e um seam `built_in_increment: LAUNCH` nao aparece em lente nenhuma. *O seam que ninguem construiu e o seam que nao existe.*
- **`launch_map_absent_with_deferral`** (`low`) — o briefing fala em fases/etapas de lancamento e nao ha mapa (irmao de ausencia).

---

## 6. Materializacao

- `core/launch-strategy/` + `README.md` + `_recon.md` (estaveis).
- Por capacidade: `core/launch-strategy/{capability-id}/launch-strategy-{run-id}/_analysis.md` (imutavel).
- `core/launch-strategy/_proposals-{run-id}/_proposals.md` (as 2-3 opcoes, imutavel).
- **`core/launch-strategy/_launch-map.md`** — o mapa escolhido. **Estavel e versionado por `map_revision`**, nao rodada datada: e o unico artefato desta capacidade que o downstream cita continuamente, e uma ancora que muda de endereco a cada revisao quebra todo mundo que a cita. Revisao substitui sob human-gate, com `supersedes` e diff apresentado.
- Run-id fs-safe; P19 a 50 kB.

---

## 7. Verificacao + anti-padroes

**Verificacao (antes de fechar o mapa):**
- Todo seam tem `required_by_increment` **e** `cost_if_absent`.
- Toda `deferred_capability` tem `seams` nao-vazio **ou** `no_seam_reason`.
- Todo `increment` tem `depends_on` resolvivel (sem ciclo, sem referencia orfa).
- Toda capacidade nomeada com termo de `core/ontology/`.
- A sintese apresentou **2 ou mais** opcoes.

**Anti-padroes:**

- **Adiar sem seam.** O defeito de origem: *uma capacidade adiada sem o seam que a receba nao foi adiada, foi cortada.*
- **Seam sem beneficiario.** Over-engineering com vocabulario melhor.
- **Seam sem `cost_if_absent`.** Preferencia arquitetural, e preferencia perde para prazo.
- **Recorte unico na sintese.** Transforma decisao de produto em fato consumado.
- **Nao adiar nada.** A pressao natural empurra tudo para o incremento 0. **Um recorte que nao adia nada nao e um recorte** — e um briefing com secoes numeradas.
- **Confundir adiado com recusado.** O escopo negativo e outra coisa (`NEGATIVE_SCOPE_PROTOCOL`); confundir faz a capacidade adiada **desaparecer do registro**.
- **Data no mapa.** Ordem com dependencia, nunca calendario. Data em plano de fase e ficcao com aparencia de compromisso.
- **Congelar escopo.** Os gates congelam. O mapa cobra coerencia.
- **Mapa como rodada datada.** O `_launch-map.md` e citado continuamente; endereco movel quebra quem cita.

---

## 8. Referencias cruzadas canonicas

- `_core/RECONNAISSANCE_PROTOCOL.md`; `_core/NEGATIVE_SCOPE_PROTOCOL.md`; `_core/REOPENING_VOCABULARY_PROTOCOL.md`.
- `skills/stack-strategy-method/SKILL.md` §5 — os seams de **materia** (aqui sao de **capacidade**).
- `skills/benchmark-method/SKILL.md` §3 — o veredito `table_stakes`, que informa o que **nao** pode ser adiado.
- `_core/SDD_PIPELINE.md` — o delivery cut, que vem **depois** dos gates e herda o incremento.
