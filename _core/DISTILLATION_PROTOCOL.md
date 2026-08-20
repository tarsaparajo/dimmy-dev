# Protocolo da Destilação — o inventário antes do julgamento (v1.132.0+)

**Tipo:** Protocolo canônico do plugin.
**Estende:** `_core/RECONNAISSANCE_PROTOCOL.md` (v1.128.0). **Não o substitui** — o R0 continua valendo integralmente; este acrescenta o que faltava para que o registro seja *conferível* e não apenas *declarado*.
**Consumidores:** as ondas de modelagem (`/wave-distill`), `/readiness`, `/completeness-audit`, `/harness`, e toda capacidade que já usa R0 (`/solution-design`, `/component-orchestration`, `/benchmark`, `/stack-strategy`, `/launch-strategy`).
**Introduzido em:** v1.132.0.

---

## Por que ele existe

O `RECONNAISSANCE_PROTOCOL` fechou o defeito de **não declarar o universo**. Ele não fechou os defeitos de **como o universo é produzido, lido, classificado, ordenado e verificado** — e cada um deles devolve, por outro caminho, o mesmo modo de falha: uma saída que parece completa.

O caso mais agudo é o primeiro:

> **O R0 pedia um denominador e aceitava que o denominador viesse do mesmo julgamento que produz a cobertura.**
>
> É o defeito que o `_core/VERIFICATION_CONTRACT.md` §5 proíbe em detectores — *"contar os itens de um diretório e declarar cobertura sobre eles é contar o próprio conjunto"* — cometido **um andar acima**, na enumeração. Um agente que enumera onze alvos e depois cobre onze alvos reporta 100% de cobertura sobre um universo que ele mesmo desenhou para caber no que ia fazer. **Nada nessa medição pode dar errado, e é por isso que ela não informa nada.**

## Os seis acréscimos

### D1 — Enumeração com método declarado

```yaml
recon:
  enumeration_method: deterministic | model_proposed
  enumeration_command: string | null    # obrigatório quando `deterministic`
  enumeration_crosscheck: string | null # obrigatório quando `model_proposed`
```

- **`deterministic`** — a lista veio de comando, listagem, catálogo fechado ou índice derivado. O comando é registrado e **re-executável**. Nenhum julgamento participa da contagem.
- **`model_proposed`** — o universo não é mecanicamente enumerável (as capacidades de um briefing em prosa, por exemplo). Legítimo, e **exige contra-cheque**: uma segunda passada, com critério diferente do da primeira, cuja divergência é registrada em vez de reconciliada em silêncio.

> **O contra-cheque não é uma segunda opinião: é um segundo instrumento.** Reenumerar com o mesmo critério confirma o critério, não o universo. O contra-cheque útil varre por outro eixo — por seção quando a primeira varreu por conceito, por ator quando a primeira varreu por capacidade — porque *o que uma varredura não vê é justamente o que a repetição dela também não vê*.

**Finding `enumeration_method_undeclared`** (`high`): registro sem `enumeration_method`. É o estado anterior do plugin, agora nomeado.

### D2 — Leitura integral, sem inferência por rótulo

```yaml
    - target_id: string
      read_in_full: boolean
      read_evidence: string | null      # a âncora efetivamente lida
```

Decidir a natureza ou o valor de um alvo pelo **nome**, pelo **caminho** ou pelo **tamanho** é falha de processo, não atalho — e falha **sistematicamente nos casos que mais importam**, porque o alvo cujo nome descreve mal o conteúdo é exatamente o que ninguém modelou direito.

**Finding `target_not_read_in_full`** (`medium`): alvo `delivered` com `read_in_full: false`.

### D3 — Classificação fechada, ortogonal à checklist aberta

O `inquiry.kind` do R0 é **semente, não gaiola**, e continua sendo — é a checklist livre, e a liberdade dela é o que impede o formulário raso. Mas liberdade não se verifica mecanicamente. Por isso o alvo ganha, **em paralelo**, três eixos de **enum fechado**:

```yaml
      classification:
        nature: string                  # o tipo funcional — enum declarado pela capacidade
        coupling: none | low | medium | high | total
        disposition: core | translate | concept | discard | already_covered
```

- **`nature`** — o que o alvo *é* dentro do corpus. O enum é **da capacidade**, não universal (uma onda de modelagem classifica por natureza de alvo de briefing; um benchmark, por natureza de superfície).
- **`coupling`** — o quanto ele está preso ao contexto de origem que **não** atravessa.
- **`disposition`** — o destino. Os cinco valores são universais, e o quinto é o que costuma faltar: **`already_covered`**, a capacidade que já existe rio abaixo e não precisa ser reconstruída. Sem ele, *"não fizemos"* e *"já estava feito"* colapsam no mesmo silêncio.

**Os dois eixos não competem.** A checklist aberta diz **o que investigar**; a classificação fechada diz **o que o alvo é e para onde vai**. Trocar uma pela outra perde uma das duas: um formulário fechado produz a passada rasa; uma classificação aberta não se confere.

### D4 — Ordenação por dependência, com racional escrito

O R0 ordena por `priority: P0 | P1 | P2` — que é **importância, não dependência**. As duas se confundem com frequência e não são a mesma coisa: um alvo P2 pode ser pré-condição de um P0.

```yaml
      depends_on: [string]              # target_id — a ordem REAL
      precedence_rule: string           # qual dos cinco princípios justifica a posição
```

Os cinco princípios de precedência:

1. **Contrato antes de instâncias** — o que define a forma comum vem antes de tudo que a implementa.
2. **Fundação antes de superfície** — o que muitos dependem vem antes do que depende de muitos.
3. **Núcleo antes de extensões** — o mecanismo antes dos pontos que o expandem.
4. **Casca depois do miolo** — invólucros, interfaces e distribuição depois do que eles servem.
5. **Fechamento por último** — verificação e aceite cobrem o que foi produzido, logo vêm depois.

> **Ordem sem racional é ordem indefensável — e é a primeira coisa que a execução vai querer violar.** Quando a sequência aperta, o executor pula o que não sabe por que estava ali.

**Finding `distillation_order_unrationalized`** (`medium`): alvos com `depends_on` e sem `precedence_rule`.

### D5 — Controle de qualidade sobre quem inventaria

Quando o inventário é produzido por mais de um trabalhador (fan-out por lote), duas verificações são **obrigatórias**:

- **Validação mecânica por lote** — `contagem de registros == contagem de unidades no manifesto`. Divergência: o lote é **refeito por inteiro**, não remendado.
- **Auditoria por amostragem** — o orquestrador relê uma fração (5% é a referência) e confere a classificação contra a taxonomia.

E o mecanismo que sustenta os dois:

> **Adjudicação por calibração.** A auditoria pode estar errada. Quando auditor e inventário divergem **sistematicamente**, a divergência **não é resolvida por autoridade do auditor**: abre-se uma terceira leitura que aplica a taxonomia **literalmente** e emite veredito por item, contando acertos de cada lado. Se a auditoria perde a maioria, ela é **invalidada por calibração** — e a cura não é reauditar, é **reescrever o contrato do trabalhador com a ambiguidade removida**.

O contrato do trabalhador é **versionado** (`v1`, `v2`, …) e cada rodada de auditoria e cada adjudicação ficam arquivadas. É caro, e é o que impede que uma rodada de auditoria mal calibrada corrompa o inventário inteiro — *um auditor com um critério ligeiramente diferente reprova tudo, e "tudo reprovado" é indistinguível de "tudo errado"*.

**Finding `audit_uncalibrated`** (`high`): auditoria com taxa de divergência acima do limiar declarado e sem adjudicação registrada.

### D6 — Verificação adversarial com contexto fresco

Cobertura conferida por quem produziu é autoavaliação. O veredito de uma destilação é emitido por um **revisor independente**, e a independência é dada por **contexto fresco** — um subagente novo, **sem histórico de autoria** —, não necessariamente por modelo distinto.

O revisor compara **inventário × produção**, alvo a alvo, e emite `aprovado` ou `refazer` com a evidência. E vale a regra dura: **reprovação em qualquer parte devolve o conjunto**, não a parte. Remendar o reprovado e costurar com os aprovados, sem nova revisão do todo, produz um conjunto que nunca foi revisado como conjunto.

O plugin já tem o idioma — os tribunais, a autoridade Adversary, o `impl-reviewer`. O que faltava era exigi-lo de quem **enumera**.

---

## O teste do gate

Herdado do `_core/AGENT_INVOCATION_BOUNDARY.md` e enunciado aqui na forma que se aplica ao registro:

> **Se o executor pode continuar sem que um humano tenha agido, não é um gate.**

Um gate é **suspensão real com retomada por comando**. Ele materializa a lista, grava `awaiting_gate: {id}`, **para**, e encerra com um bloco de retomada que diz onde está a lista, qual o vocabulário de resposta e quantos itens faltam. Só com **100% dos itens decididos** o registro avança.

E o gate compra uma economia concreta, que é a razão de ele vir **antes** da produção e não depois: **alvo dispensado no gate não é relido**.

**A exceção conceitual é obrigatória.** Todo gate de descarte carrega a cláusula: se o alvo, inservível na forma atual, contiver mecanismo cujo **valor pode ser reconstruído**, ele não é descartado — é **convertido**, com `disposition: concept` e destino nomeado. *A forma sai, o conceito fica*, e quem decide isso é o gate, não a conveniência.

---

## Critérios de aceite mecânicos

Uma destilação fecha contra critérios **verificáveis por evidência** — cada um com um comando, um contador ou um relatório. Os arquétipos:

| Arquétipo | Forma |
|---|---|
| **Cobertura** | todo alvo não-dispensado tem produção correspondente, e toda exceção tem decisão registrada |
| **Estrutural** | o produto tem exatamente as partes especificadas |
| **Fidelidade** | 100% dos itens do índice condicional em estado terminal |
| **Resiliência** | execução interrompida retoma do estado gravado — **demonstrado, não afirmado** |
| **Conformidade** | varredura com **zero** ocorrências, relatório arquivado |
| **Progresso** | 100% dos alvos `delivered`, `waived` com razão ou `extinct` |

> *Critério sem evidência é opinião com formatação.*

---

## Fronteira — o que este protocolo NÃO exige

- **Não exige fan-out.** D5 vale quando há mais de um trabalhador. Uma destilação de um alvo, feita numa passada, não precisa de auditoria por amostragem — precisa de D1 a D4 e D6.
- **Não exige classificação fechada de substrato pequeno.** A regra vale onde a verificação mecânica importa; a capacidade decide pela contagem, não por decreto.
- **Não fecha a checklist.** D3 acrescenta um eixo; **não** transforma `inquiry.kind` em enum.
- **Não decide nada sobre o produto.** O inventário é inventário. Eixo de DAG continua **deferido**, nunca resolvido aqui.
- **Não substitui o human-gate.** Ele o **endurece**, com o teste do §"O teste do gate".

## Referências

- `_core/RECONNAISSANCE_PROTOCOL.md` — o registro que este protocolo endurece.
- `_core/VERIFICATION_CONTRACT.md` §5 — o denominador que vem de fora; D1 o aplica à própria enumeração.
- `_core/EMPTY_EXTRACTION_INVARIANT.md` — o zero precisa de um segundo número.
- `_core/INSTRUMENT_CONTRACT.md` §5 — o contra-teste do discriminador, de que D1 é parente direto.
- `_core/AGENT_INVOCATION_BOUNDARY.md` — de onde vem o teste do gate.
- `_core/REOPENING_VOCABULARY_PROTOCOL.md` — `waived` / `extinct`.
- `agents/sdd/sdd-substrate.md` — o precedente interno da consolidação **não-decisória**.
