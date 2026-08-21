# Protocolo do Vocabulário de Reabertura — o plugin sabe fechar e não sabe reabrir (v1.123.0+)

**Tipo:** Protocolo canônico do plugin.
**Consumidores:** `/spec-review`, `/wave-review`, `/qa`, `/implement`, `/readiness`, os dois gates, `evolving-router`, `evolving-feature`, `evolving-bugfix`, `brain-map`, as 32 lentes.
**Introduzido em:** v1.123.0.

---

## O enunciado

> **O ciclo do plugin é bom em levar um artefato do nada até `done`.** Ele tem `status`, `verdict`, `blocks_plan`, `blocks_merge`, `seals_obligation`, `closes_findings[]`, `resolved_at` — um vocabulário rico para dizer *"isto acabou"*.
>
> **Não há vocabulário equivalente para dizer "isto era verdade e deixou de ser".**

E o mundo produz esse evento o tempo todo: uma regra muda e torna legado o que era conforme; uma fatia entrega e fecha o item que um gate declarava aberto; uma premissa externa cai e invalida o raciocínio de uma lente inteira. Nos três casos o artefato **continua afirmando com autoridade uma coisa que já não vale**, e nada o sinaliza — porque o plugin mede se o artefato **existe** e se o veredito é **ruim**, nunca se ele ainda é **verdadeiro**.

## O efeito é monotônico

Quanto mais um projeto avança, mais vereditos obsoletos ficam de pé, e mais gates bloqueiam por dívida que já não existe. Medido: um `verdict: BLOCKED` sobreviveu às seis tasks da fatia, ao QA, ao merge da branch, e produziu **o único finding `critical` que bloqueava o go-live do projeto inteiro** — dezesseis dias depois de a remediação ter acontecido, com os cinco achados conferidos um a um contra o disco e todos fechados.

E o custo de segunda ordem é o que mata o gate:

> Um gate que mede dívida inexistente **ensina o operador a usar override por hábito**, e o override por hábito **desativa o gate inclusive para os casos em que ele estaria certo.**

O plugin escreve exatamente essa cadeia causal na doutrina das duas contagens (v1.98.0) — e depois não a aplica a `verdict`.

## O que o plugin já sabia

O diagnóstico está escrito, **em prosa livre, dentro do artefato afetado**:

> *"O campo `verdict` permaneceu `BLOCKED` por três tasks após a remediação, e o executor bateu nele. É defeito de processo que vale registrar: o pipeline não tem passo que RE-EMITA o veredito após a correção — a remediação vive no commit e no plano, e o relatório (que é o que os gates leem) continua dizendo o estado antigo."*

Nenhum schema o consome, nenhum detector o levanta, nenhuma migração o converteu em campo. **Um diagnóstico correto que vive onde nenhum mecanismo o lê é indistinguível de um diagnóstico que ninguém fez.**

---

## 1. O verbo de re-emissão

`/spec-review --reemit <id>` e `/wave-review --reemit <onda>`: exigem **evidência por achado** e escrevem `remediation.detail{}`. A convenção já existe *de facto* nos relatórios; faltava o comando.

**E o passo de fecho no `/implement`:** quando a última task gateada por um achado fecha, o orquestrador **reabre a review que a gateava**. É o inverso exato do `blocks_plan`.

**Enquanto o verbo não tiver rodado em todas as capacidades,** `/readiness` reporta **duas contagens para vereditos**, como já faz para achados:

> *"N bloqueios declarados, dos quais M nunca foram reconferidos desde que a fase-dona executou."*

**Nomear a incerteza é melhor que reportar um número que se sabe errado.**

## 2. Como um achado fechou

```yaml
closure_kind: subject_changed | detector_changed | scope_changed | superseded | premise_ceased
prior_verdicts_invalidated: boolean   # derivado de detector_changed | scope_changed
reconfirm_since: string | null        # a data desde a qual reconferir
```

`detector_changed` é o valor que carrega consequência: **um detector reescrito invalida o histórico dele**, e todo achado que ele declarou ausente naquele período precisa ser reconferido.

Medido, dois achados registrados como fechados e **idênticos no registro**:

| | como fechou | o que significa |
|---|---|---|
| **A** | *"a marca não nomeia a condição"* — **o código mudou** | o defeito acabou |
| **B** | *"a varredura só olha um arquivo"* — **o detector mudou** (passou a olhar cinco) | *o verde anterior não valia nada* |

## 3. Fechado como decisão ≠ fechado como materialização

O plugin modela fases: uma lente **decide**, uma fatia **constrói**. Isso é correto e é a espinha do método. Mas o vocabulário de fechamento é **um só**.

```yaml
closed_as_decision: string | null   # o artefato que DECIDIU
materialized: string | null         # o artefato que CONSTRUIU
```

Medido: um P0 de infraestrutura declarado *"fechado como decisão de modelagem"* — honesto no gênero da lente, que decide e não constrói. **Nada downstream construiu**, e o estado corrente era: decisão tomada, materialização zero, **nenhum gate acusando**. Um leitor razoável conclui que o assunto está resolvido.

Com os dois campos, o `/readiness` passa a emitir **"decidido e não materializado"** — um estado real e até aqui invisível.

## 4. O terceiro estado: extinto

```
[EXTINTO <data> — <razão>]
```

*A pergunta deixou de existir; o checklist nunca foi executado.*

Medido: uma mudança de premissa esvaziou **6 pendências abertas e 1 deferral**. Nenhuma foi respondida por ninguém; os itens de checklist nunca foram executados. O vocabulário disponível era **`[RESOLVIDO]` e nada mais** — um espaço de dois estados.

Marcar os 7 como `RESOLVIDO` afirma que alguém decidiu. Deixá-los `ABERTO` afirma que há trabalho. **As duas são falsas, e a primeira engana para cima:** um gate de go-live que conte "resolvidos" contaria 7 a mais do que houve.

Regras:
- a linha de status agregada conta **três** categorias;
- os contadores `launch_*` **não somam extintos aos resolvidos**;
- o checklist original fica **preservado comentado** — ele frequentemente documenta um achado real, e a premissa pode voltar.

> **A extinção por mudança de premissa é um desfecho normal de pendência, não uma exceção** — e era o único desfecho normal que o plugin não sabia nomear.

## 5. `reason_for_revision` como enum com consequência de auditoria declarada

| valor | significa | o que a auditoria deve fazer |
|---|---|---|
| `premise_removed` | era verdadeira, deixou de valer (evento externo) | registrar o evento; **não** reabrir o método |
| `premise_refuted` | era falsa quando assumida | **auditar o método** — e o que **mais** aquele método produziu |
| `option_superseded` | a premissa vale, apareceu opção melhor | comparar contra as opções originais |
| `constraint_added` | a premissa vale, entrou restrição que exclui a escolha | registrar a restrição e sua fonte |

**A distinção não é cosmética: as duas primeiras se auditam de forma incompatível.** `premise_refuted` significa que o método errou, e um método que erra uma vez erra em série. `premise_removed` significa que o mundo mudou, e o método está intacto.

Sem os dois nomes, **toda revisão parece do primeiro tipo** — o gate que decidiu certo fica registrado indistinguivelmente do que decidiu errado, e um operador que audite o histórico conclui que o processo é ruim quando ele funcionou.

**E há um efeito de segunda ordem, que é o pior:** se toda revisão soa como erro, **revisar passa a ter custo político**, e o operador adia. A decisão obsoleta fica congelada por não haver como dizer *"ela envelheceu"* sem dizer *"ela estava errada"*.

### O terceiro modo de gate: `premise_ceased`

Ao lado de `extend` e `reopen`, severidade `high` (evento sério, **não** erro de julgamento), com `superseded_reason: premise_removed`.

Medido: uma decisão de stack escolheu dois fornecedores **para cumprir uma obrigação legal de uma jurisdição específica**; a entidade mudou de país. A decisão **não estava errada** — a obrigação que a motivava deixou de existir. `extend` é falso (a decisão sai); `reopen` é enganoso (implica que a escolha era ruim). O ADR de revisão ficava registrando uma refutação que não houve.

**E o fluxo de reabertura passa a LER `residual_risks[]` do ADR que está revisando**, em vez de deixá-lo só para o detector. O plugin **tinha** o vocabulário (`verification_state: refuted` descreve exatamente *"uma decisão congelada está de pé sobre uma premissa medida como falsa"*) — em duas peças que não se falavam.

## 6. `supersedes` emitido, não escrito à mão

> **O motor de grafo é mais capaz que as capacidades que o alimentam.** Existem tipos de aresta modelando relações **temporais** entre versões de conhecimento (`supersedes`, `invalidates`, `derived_from`) e o pipeline inteiro só produz relações de **dependência** (`depends_on`, `*_ref`, `covers`). **O grafo sabe representar o tempo; a pipeline só escreve o espaço.**

Medido: `supersedes` e `invalidates` estão no catálogo de EdgeTypes do motor e **nenhuma skill, nenhum agente e nenhum schema os emite** — foram encontrados exclusivamente via `manual_edges[]` escritos à mão. Num projeto: **314 artefatos com banner de drift em prosa e zero arestas `supersedes`**. Depois de escrever 16 à mão, o grafo passou a responder *"esta seção ainda é autoritativa?"* — **uma pergunta que nenhuma quantidade de prosa responde.**

**A regra:** qualquer capacidade que produza artefato **revisando** outro (revisão de ADR por append, delta de Fase 2, revisão de lente, emenda de gate, promoção de branch) **emite `supersedes` contra as seções que substitui**. Sem isso, *"revisão" é um adjetivo no título e não um fato no grafo.*

### `kind: modeling_lens_revision
revises: modeling/wave-{N}/lens-{NN}-{slug}.md   # OBRIGATORIO — o pai da revisao.
                                  # v1.142.0: este campo faltava NESTE exemplo, e
                                  # quem o copiava produzia um artefato SEM ligacao
                                  # ao pai. Ate a v1.141.0 o motor so emitia aresta
                                  # a partir de CADA item de `supersedes[]` — entao
                                  # uma revisao ADITIVA (`supersedes: []`, a forma
                                  # correta quando a lente nao ficou falsa, apenas
                                  # incompleta) saia do grafo com ZERO arestas, e
                                  # "o que revisa a lente X?" devolvia NADA —
                                  # indistinguivel de uma lente nunca revisada.` — o terceiro caminho

Quando uma premissa externa cai, o raciocínio de uma lente inteira pode ficar obsoleto sem que uma linha do projeto tenha mudado. O plugin oferece `/model` para re-rodar a lente, **e mais nada**.

**Re-rodar é destrutivo por construção.** Uma lente madura acumula âncoras entrantes endereçadas a seção. Medido: duas lentes com **90** e **176** arestas entrantes — re-rodar moveria **266 endereços** num grafo em `broken: 0`.

A alternativa que os projetos adotam é **declarar o drift em prosa**. É mais honesto que maquiar e **menos útil que resolver**: o raciocínio continua sendo o do regime antigo, e o grafo não sabe de nada, porque **prosa não responde a query**.

**O terceiro caminho já existe em outra forma.** A Fase 2 é modelada como **arquivo irmão com o mesmo slug base**, e o protocolo de âncoras já trata o delta aditivo como **benigno** (*"a Fase 1 não mudou; apenas o delta foi adicionado"*). Falta **generalizar a forma para revisão de premissa** — que não é concretização de stack, mas tem exatamente a mesma topologia:

```yaml
kind: modeling_lens_revision
reason_for_revision: premise_removed | premise_refuted | option_superseded | constraint_added
supersedes:                       # por SEÇÃO, nunca o arquivo inteiro
  - section: string
    rationale: string
```

Arquivo: `lens-NN-{slug}.revision-{NNN}.md`, irmão do original.

### `sibling_of` na promoção de branch

Ao promover branch → trunk, o padrão preserva as seções do trunk num apêndice (`carried_from_trunk`). **Isso é bom — preserva história.** Mas cria **duas cópias do mesmo conteúdo com slugs diferentes** dentro do mesmo arquivo, e uma revisão que declare `supersedes` só contra a versão da branch **deixa a do trunk parecendo autoritativa** — e a do trunk é a que os consumidores mais antigos citam.

O defeito não é a duplicação (deliberada e correta): é que **nada declara que as duas cópias são a mesma coisa**. `sibling_of` já existe e já é usado para conjuntos coesos.

## Referências

- `_core/ANCHOR_RESOLUTION_PROTOCOL.md` — a topologia do arquivo irmão e o delta aditivo benigno.
- `_core/PRODUCER_BEFORE_CONSUMER_INVARIANT.md` — `supersedes` foi, por muitas versões, catálogo sem produtor.
- `_core/ABSENCE_CLAIM_PROTOCOL.md` — o irmão proposicional: a afirmação que envelhece sozinha.
- `schemas/_graph/edge-schema.md` — o catálogo de EdgeTypes que já sabe representar o tempo.
