# Protocolo da Decisão Transversal — a decisão que vale para um TIPO (v1.140.0+)

**Tipo:** Protocolo canônico do plugin.
**Consumidores:** as 32 lentes de modelagem (produtoras), `sdd-slice` §4.3 (o lift), `spec-reviewer` §5.12 (a cobrança), `brain-map` (a aresta), `/status` (a contagem).
**Introduzido em:** v1.140.0.

---

## O enunciado

> **Uma decisão que vale para TODO artefato de um tipo não pode viajar por âncora de seção — porque âncora de seção é local por construção.**
>
> Ela precisa ser declarada como **obrigação tipada**, com identidade própria, e ser **liftada** pela fatia cuja superfície casa com o tipo.

## O defeito, e por que ele é invisível

O plugin tem **dois canais** para uma decisão de modelagem chegar ao código. Um funciona; o outro não existe.

| Canal | Percurso | Identidade |
|---|---|---|
| **ADR** | gate → `anchor_refs.adr_refs[]` → EdgeType `adr_ref` → spec → task | **carrega o id em todo hop** |
| **Eixo de DAG** | `_dag.md#{axis_id}` → `lens.decision_axes[].axis_id` → **para** | morre no hop lente → spec |

Medido em v1.139.0: **`axis_id` tem zero ocorrências** em `schemas/sdd/`, `agents/sdd/`, `agents/implementing/` e `skills/spec|task|implement`. Não havia família `dag_refs` entre as de `anchor_refs`. As três categorias de DAG do plugin (`dag_drift`, `dag_drift_from_canonical`, `canonical_adr_invalidation_check`) são **wave-review only**, e a assimetria está declarada em tabela no próprio `spec-review-schema`.

**A spec ancora uma SEÇÃO da lente. A seção não carrega o `axis_id`.** É aí que a identidade morre.

E a consequência é seletiva de um jeito que engana: a decisão **consolidada** chega, porque o Princípio 7 do `decision-axes-gate` manda todo eixo transversal para os gates, e o gate produz **ADR** — que tem família. A decisão que é transversal e **não foi reconhecida como tal no gate** fica numa seção de lente, e não tem estrada.

> **A decisão de melhor qualidade do sistema pode ser a que menos chega ao código.** Não por ser fraca — por não ter por onde descer.

## Por que âncora de seção não serve, e não é questão de rigor

Uma âncora de seção **funciona exatamente como especificada**: ela entrega a seção pedida. O problema não é a âncora — é a natureza do que se quer transportar.

Uma decisão local (*"o agregado Pedido tem esta invariante"*) **é** uma seção: quem precisa dela ancora nela. Uma decisão de tipo (*"toda tela tem os seis estados"*) **não é** uma seção de ninguém em particular — ela vale para dezenas de fatias que não têm razão nenhuma para ancorar a seção onde ela por acaso foi escrita.

> *Uma decisão que vale para toda fatia de um tipo só viaja se alguma fatia acertar de ancorar a seção exata onde ela mora* — e acertar não é mecanismo, é sorte.

## O canal transversal existia, e enxergava metade das fontes

O `sdd-slice` §4.3 (v1.52.0+) faz **exatamente a coisa certa** para verdade que vale para várias fatias: quando a fatia toca uma superfície transversal, ele **lifta** medidas para critérios de aceite, invariantes e DoD. Há até finding para a ausência — `transversal_binding_gap` (`high`).

**Todas as seis fontes da tabela eram `core/`. Nenhuma era lente.**

A pista de que a exclusão foi **assumida e não decidida** está no próprio bloco: `transversal_bindings.empirical[].lens_refs[]` era a única menção a lente, e com `resolved_via: lens_provenance` — *"a lente ancorada já roteou a verdade"*. A lente servia de **roteador** para achar um nó `core/`; o conteúdo continuava vindo do `core/`. Nenhum campo aceitava conteúdo **originado** numa lente.

## O precedente que a cura reproduz

Não é invenção nova. A **v1.115.0** criou a família `harness_refs` porque a Lente 21 *"é PRIMÁRIA de toda fatia estocástica e não tinha família: as fatias a ancoravam em `nfr_refs` **por aproximação**"*.

**O plugin já resolveu "lente sem canal para o SDD" uma vez — criando uma família de âncora.** Este protocolo generaliza o movimento: em vez de uma família por lente, uma família para a **classe** de decisão que precisa atravessar.

---

## O artefato: `transversal_decisions[]` na saída da lente

```yaml
transversal_decisions:
  - axis_id: string            # lens-{NN}.{axis-slug} — a IDENTIDADE que morria no hop
    statement: string          # a decisão, em uma frase normativa
    applies_to:
      surface: string          # do vocabulário de superfície (abaixo)
      condition: string | null # refinamento — "somente quando houver upload", etc.
    obligation: string         # o que a fatia PRECISA fazer
    verifiable_as: acceptance_criterion | invariant | dod_item
    source_anchor: string      # path#secao onde a decisão mora na lente
    waived_for: []             # [{slice_id, reason}] — a fatia a que ela NÃO se aplica
```

### `applies_to.surface` — o vocabulário

Reusa **o mesmo vocabulário de superfície que a fatia já detecta** no §4.3, para que o lift seja mecânico e não dependa de palavra-chave nova:

| `surface` | A fatia toca… |
|---|---|
| `sensitive` | auth, secrets, input externo, pagamentos, multi-tenant, upload |
| `regulated` | consent, DSR/RTBF, retenção legal, transferência internacional, texto legal |
| `plane_crossing` | fronteira de subsistema ou plane |
| `data` | instrumentação, contrato de dados, dataset, corpus |
| `agentic` | LLM, agente, RAG |
| `delivery` | IaC, pipeline, config de ambiente, container, runbook |
| **`user_surface`** | **tela, view, fluxo de usuário** — *a superfície que faltava* |
| `any` | vale para toda fatia, sem condição de superfície |

> **`user_surface` é o acréscimo, e a ausência dela foi medida.** A UI tinha canal — `frontend_profile`, derivado de `core/art-direction/` e `core/wireframes/` — e ele também era **`core/`-only**. Uma decisão de experiência tomada no DAG e registrada numa lente não tinha por onde descer, e o resultado medido foi uma tela nascer sem tratamento de erro num produto cuja modelagem exigia seis estados de UI.

> **`any` é deliberadamente estreito.** Uma decisão que vale para tudo raramente é decisão — costuma ser princípio, e princípio já tem lugar. Usar `any` para escapar de escolher a superfície transforma o lift em ruído em toda fatia, que é a receita de o operador aprender a ignorá-lo.

### `verifiable_as` — o campo que impede a decisão de virar prosa

A obrigação desce como **critério de aceite**, **invariante** ou **item de DoD** — as três formas que a fatia já sabe verificar, e que o `slice-spec-schema` já mapeia 1:1.

> *Uma obrigação que não diz como se verifica volta a ser uma seção, só que noutro arquivo.*

### `waived_for[]` — a dispensa registrada

Nem toda decisão de tipo vale para toda instância do tipo. A fatia a que ela não se aplica entra aqui **com razão** — porque *uma dispensa sem razão registrada é indistinguível de um lift esquecido*, e as duas têm curas opostas.

---

## O contrato de viagem: identidade em todo hop

É o que o canal ADR faz e o canal de lente não fazia:

1. **Na lente** — `transversal_decisions[].axis_id` preserva o id do eixo que originou a decisão.
2. **No grafo** — EdgeType **`decision_ref`**, e a família `decision_refs[]` em `anchor_refs`. *Não reusar `empirical_anchor`: o destino canônico dele é `core/`, e apontar uma lente sob ele seria uma aresta certa com afirmação falsa.*
3. **Na fatia** — `transversal_bindings.lens_decisions`, **mapa nomeado**. *Não lista:* o motor materializa arestas a partir de um conjunto fixo de chaves nomeadas, e a única sub-estrutura em forma de lista do bloco produzia **zero arestas em silêncio** apesar de a documentação prometê-las.
4. **Na task** — a obrigação já chegou como AC / invariante / DoD, que a task cobre por `spec_anchors[]`.

## O irmão estrutural: o caso em que ninguém declarou nada (v1.144.0+)

Este protocolo tem uma **dependência de bootstrap**, e ela é o limite honesto dele: o finding do §5.12.2 só existe sobre decisão que **alguma lente declarou** transversal. Num projeto onde ninguém declarou nada — que é o estado de todo projeto até alguém adotar o bloco —, ele fica calado. E o caso zero não é raro: é o caso comum.

**Medido, num corpus de 26 fatias entregues:**

| medida | resultado |
|---|---|
| fatias que construíram tela sem ancorar lente de superfície | **16 de 19** |
| arquivos de tela de produção vindos dessas fatias | **119 de 147 (80%)** |
| fatias que ancoraram a lente de experiência | **1 de 26** — a única que **não** constrói tela |

A inversão completa: **a lente foi consultada por quem não desenhava, e quem desenhava não a consultou.** E o mecanismo não é falta de cuidado. Duas fatias do mesmo autor, no mesmo dia: a de auth **liftou** `core/security` — porque o §4.3 tem linha de segurança —, e a mesma fatia **não** liftou os estados obrigatórios de UI, porque a superfície de tela não tinha linha nenhuma. *A diferença foi ter ou não ter estrada.*

**A cura é uma pergunta que não depende de ninguém ter declarado nada:** `frontend_required: true` e zero âncoras em lens-05/06/07/29/31 = `surface_lens_unanchored` (`high`). O antecedente é um booleano que **toda** spec declara — e por isso ele dispara num projeto onde nada foi canonizado e nenhuma lente declarou obrigação alguma.

**Os dois são complementares, e é o par que fecha a classe:**

| | dispara quando | fica calado quando |
|---|---|---|
| `transversal_decision_uncited` (§5.12.2) | uma lente **declarou** e a fatia não liftou | ninguém declarou — o default é vazio |
| `surface_lens_unanchored` (§5.11.2) | a fatia constrói tela e **não abriu a lente** | a fatia não constrói tela |

E as curas são diferentes, que é por que os nomes são diferentes (`ONTOLOGY_PROTOCOL`): o primeiro se conserta **preenchendo o bloco de binding**; o segundo, **lendo a lente**.

> **A lição generalizável, que não é sobre UI.** Um canal declarativo só cobra o que foi declarado — e por isso **todo canal declarativo precisa de um irmão estrutural**, que pergunte a partir de um campo que já é obrigatório. Sem ele, a adoção do canal vira pré-requisito da detecção do defeito que o canal existe para detectar, e o projeto que mais precisa é exatamente o que menos dispara.

## Fronteira — o que este protocolo NÃO faz

- **Não substitui o ADR.** Decisão que muda a **forma** ou a **matéria** continua indo para o gate. Este canal é para a decisão que a modelagem tomou e que atravessa fatias **sem** ser decisão de gate.
- **Não torna toda decisão transversal.** A lente **declara** quais são; o default é local. *Declarar tudo como transversal é a mesma coisa que não declarar nada.*
- **Não reabre modelagem no SDD.** O lift é **derivado, não decisório** — formaliza a exigência que a lente já decidiu. Em divergência, a lente prevalece.
- **Não cobra o que não foi declarado.** O finding só existe sobre decisão que uma lente declarou transversal — não sobre o catálogo de eixos inteiro. *Um detector que dispara sobre 1.546 eixos ensina a ser ignorado, e é o defeito que este plugin já mediu em outra classe.* **(v1.144.0+)** O caso em que ninguém declarou nada é coberto pelo **irmão estrutural** acima, não por este canal — e a separação é deliberada: alargar este canal para o caso zero seria exatamente reintroduzir o detector de 1.546 eixos.

## Referências

- `_core/RECONNAISSANCE_PROTOCOL.md` — a forma das duas contagens.
- `_core/DAG_DERIVATION_CONTRACT.md` — a origem do `axis_id`.
- `agents/modeling/decision-axes-gate.md` Princípio 7 — o eixo transversal que vai para o gate; este protocolo cobre o que **não** foi para lá.
- `agents/sdd/sdd-slice.md` §4.3 — o canal que ganha a sétima fonte.
- `schemas/_graph/edge-schema.md` — `harness_ref` (v1.115.0), o precedente literal.
- `schemas/sdd/slice-spec-schema.md` regras 11/15/22 — a flag `frontend_required`, a terceira rota do `frontend_profile` e a exigência de âncora de superfície (v1.144.0).
- `agents/quality/spec-reviewer.md` §5.11.1 e §5.11.2 — os dois findings do irmão estrutural.
- `schemas/_graph/graph-snapshot-schema.md#surface_coverage_index` — a medição de corpus, com denominador declarado e `universe_source: null` em vez de zero falso.
