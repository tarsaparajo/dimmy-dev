---
name: wave-distill-method
description: "Skill protocolar canonica (v1.133.0+) da metodologia da Destilacao de Onda — os tres estagios que passam a rodar ANTES do DAG de cada onda (W0 inventario dos alvos do briefing que caem na esfera desta onda, G gate de recorte, W1 substrato NAO-DECISORIO por alvo com as relacoes intra-onda resolvidas, W2 veredito com revisao adversarial de contexto fresco), a taxonomia fechada de alvo por onda, o litmus de esfera tematica, o contra-cheque de enumeracao, e os anti-padroes. Consumida internamente por wave-distiller. NAO invocavel diretamente. Instancia o DISTILLATION_PROTOCOL (D1-D6) e reusa o LENS_RELATION_MATRIX, o RECONNAISSANCE_PROTOCOL e o sdd-substrate (a consolidacao nao-decisoria) como BIBLIOTECA."
non_user_invocable: true
protocol_skill_role: internal_canonical_reference
---

# Skill Protocolar — Wave Distillation Method

**Tipo:** Skill protocolar interna, nao invocavel diretamente.
**Consumidor primario:** `wave-distiller`.
**Doutrina que instancia:** `_core/DISTILLATION_PROTOCOL.md` (D1-D6).
**Biblioteca reusada (nao forkada):** `_core/RECONNAISSANCE_PROTOCOL.md` (o registro), `_core/LENS_RELATION_MATRIX.md` (as arestas intra-onda), `_core/MODELING_PORTAL/waves/wave-N/intake-profile.md` (a doutrina POR ONDA), `agents/sdd/sdd-substrate.md` (o precedente da consolidacao nao-decisoria).

---

## 1. Filosofia canonica

**O plugin consolida substrato antes de ESPECIFICAR e nao consolidava antes de MODELAR.**

O `sdd-substrate` abre com a frase exata: *"A primeira etapa do SDD e **nao-decisoria**. Ela reune, num unico documento operacional, decisoes que ja foram tomadas distribuidamente entre lentes... Nenhuma decisao nova e feita aqui."* Essa etapa existe entre a modelagem e a spec — e **nao existia** entre o briefing e a modelagem.

O que havia no lugar dela, ate a v1.132.0:

- O passo 4 dos 32 agentes de lente e literalmente ***"Ler o briefing completo"***. Sem `universe_source`, sem lista, sem checklist. O `VERIFICATION_CONTRACT` **nao e citado em nenhum dos 32**.
- O `_dag.md` menciona o briefing **uma vez, como um path**. O cross-check aritmetico dele fecha contra o catalogo de eixos — **jamais contra o briefing**.
- E o `coverage_gaps` do `wave-reviewer` — o scan cuja funcao e dizer o que ficou de fora — enuncia o universo como *"cada conceito relevante na esfera tematica desta onda"*, **construindo o universo no ato de varrer**. Sessenta linhas acima, no mesmo arquivo, o Contrato de Verificacao dele proibe exatamente isso.

> **O revisor cuja funcao e dizer o que ficou de fora construia o universo no ato de varrer.** E o defeito mais caro do conjunto, porque ele nao produz um erro: produz um **verde permanente**.

A destilacao de onda fecha isso com um inventario declarado **antes** do DAG, e faz dele o `universe_source` de todo mundo rio abaixo.

---

## 2. O litmus da esfera tematica

Entra no inventario da Onda N o alvo do briefing que **alguma lente desta onda precisa modelar**.

- **Nao e "todo conceito do briefing"** — cada onda tem esfera propria, declarada no `intake-profile.md` daquela onda.
- **Nao e "o que a lente vai produzir"** — isso e saida, e a saida e da lente. O alvo e a **materia** que entra.
- **Um alvo pode cair em mais de uma onda**, e isso e informacao: `also_in_waves[]` declara onde mais ele aparece, para que a Onda 5 saiba que a Onda 2 ja o tratou por outro angulo.

> *Se nenhuma lente desta onda o toca, ele nao e alvo desta onda — e alvo de outra, ou de nenhuma.* E **"de nenhuma" e um achado**, nao um silencio: vai para `unclaimed_targets[]` e vira `briefing_target_unclaimed`, porque um conceito do briefing que nenhuma onda reivindica e um conceito que a modelagem inteira vai ignorar sem que nada avise.

---

## 3. Os tres estagios

### W0 — `distill`: o inventario

Instancia **D1** e **D2** do `DISTILLATION_PROTOCOL`.

**Enumeracao.** O briefing em prosa nao e mecanicamente enumeravel, entao o metodo aqui e `model_proposed` — **e por isso o contra-cheque e obrigatorio**. As duas passadas usam **eixos diferentes**:

| Passada | Eixo |
|---|---|
| 1 | por **secao** do briefing — percorre a estrutura, extrai o que a esfera desta onda reivindica |
| 2 | por **gatilho do perfil da onda** — percorre o catalogo de gatilhos do `intake-profile.md` e procura ocorrencia no briefing inteiro |

**A divergencia entre as duas e registrada, nunca reconciliada em silencio.** Um alvo que a passada 1 achou e a 2 nao (ou o inverso) entra com `crosscheck: pass1_only | pass2_only | both` — *e `pass1_only` em massa significa que os gatilhos do perfil estao desatualizados, o que e um achado sobre o plugin, nao sobre o projeto.*

**Classificacao fechada (D3)**, por alvo:

```yaml
      classification:
        nature: string           # enum DA ONDA, declarado no intake-profile
        coupling: none | low | medium | high | total
        disposition: core | translate | concept | discard | already_covered
```

`already_covered` e o valor que mais trabalha aqui: o alvo ja tratado por uma onda anterior, por um substrato `core/` canonizado, ou por uma capacidade upstream. Sem ele, *"esta onda nao modelou"* e *"outra ja modelou"* saem iguais.

**Ordenacao por dependencia (D4)** — `depends_on[]` entre alvos + `precedence_rule` com um dos cinco principios.

### G — `gate`: o recorte

Instancia o **teste do gate**: materializa a lista, grava `awaiting_gate`, **para**, e encerra com bloco de retomada. Vocabulario fechado: `aprovar | manter-e-traduzir | discutir`.

**A excecao conceitual e obrigatoria.** Alvo que sai da onda mas cujo **valor** precisa sobreviver nao e `discard`: e `concept`, com destino nomeado (outra onda, um `core/` transversal, um card de decisao). *A forma sai, o conceito fica.*

**E a economia e real:** alvo dispensado no gate **nao e relido** por lente nenhuma da onda.

### W1 — `substrate`: um substrato por alvo, nao-decisorio

O molde e o `sdd-substrate`: **reune, nao decide**. Por alvo, consolida o que o briefing e os substratos ja canonizados dizem sobre ele, e resolve as **relacoes intra-onda** contra o `_core/LENS_RELATION_MATRIX.md`:

- quais lentes desta onda tocam este alvo;
- em que **ordem**, pelas arestas intra-onda;
- que **contrato** cada uma entrega para a seguinte (chaves, nao prosa — `_core/ONTOLOGY_PROTOCOL.md`);
- o que este alvo **pressupoe** de ondas anteriores, com a ancora.

**Nenhuma decisao nova.** Lacuna encontrada nao e preenchida: vira `open_question` e, quando for eixo de modelagem, **defere ao DAG** (`deferred_axes[]`). *Preencher aqui seria a destilacao modelando — e a modelagem e da lente.*

**Contrato de consumo do launch-strategy.** Quando `core/launch-strategy/` esta canonizado, o substrato cruza cada alvo contra `deferred_capabilities[]` e emite `deferred_capability_without_seam` **aqui** — antes de a lente modelar, nao depois. *Cobrar o seam depois da modelagem e cobrar a reescrita, nao o desenho.*

### W2 — `verdict`: o veredito com revisao adversarial

Instancia **D6**. O revisor e um **subagente novo, sem historico de autoria** — a independencia vem de **contexto fresco**, nao de modelo distinto. Ele compara **inventario × substratos**, alvo a alvo, e emite `aprovado` ou `refazer` com evidencia.

**Reprovacao em qualquer alvo devolve o conjunto**, nao o alvo. *Remendar o reprovado e costurar com os aprovados produz um conjunto que nunca foi revisado como conjunto.*

Criterios de aceite mecanicos da onda: cobertura (todo alvo `delivered`/`waived` com razao/`extinct`), reciprocidade das relacoes intra-onda, `unclaimed_targets[]` vazio ou justificado, e `read_in_full` em 100% dos entregues.

---

## 4. O perfil por onda

Cada onda tem `_core/MODELING_PORTAL/waves/wave-N/intake-profile.md`, com:

1. **A esfera tematica** — o que esta onda reivindica do briefing, em prosa curta.
2. **O enum de `nature`** — fechado, especifico daquela onda.
3. **Os gatilhos de varredura** — o eixo da segunda passada do contra-cheque.
4. **As lentes da onda e as arestas intra-onda** — referencia a matriz, nunca copia.
5. **O que esta onda NAO reivindica** — a fronteira negativa, com o destino de cada exclusao.

> **O item 5 e o que impede a onda de inchar.** Sem fronteira negativa declarada, toda onda tende a reivindicar todo conceito que a toca de longe — e o inventario deixa de discriminar.

**O perfil e doutrina, nao codigo.** Ele vive no Portal pela mesma razao que a taxonomia das lentes vive: *um agente que hardcoda doutrina e um agente que precisa ser reescrito quando a doutrina muda.*

---

## 5. Anti-padroes

- **Inventariar o que a onda vai produzir.** O alvo e a **materia que entra**, nao a saida. Confundir os dois faz o inventario ser a lista do que ja se decidiu fazer — e cobertura sobre isso e sempre 100%.
- **Contra-cheque pelo mesmo eixo.** Reenumerar por secao depois de enumerar por secao confirma o criterio, nao o universo.
- **Decidir no substrato.** W1 e nao-decisorio. Lacuna vira `open_question` ou `deferred_axes[]`.
- **Descartar por conveniencia.** Sem a excecao conceitual, o gate vira poda.
- **Veredito por quem produziu.** Autoavaliacao com nome de revisao.
- **Remendar o reprovado.** Devolve o conjunto.
- **Onda sem fronteira negativa.** O inventario incha ate nao discriminar nada.
- **Reconciliar divergencia de contra-cheque em silencio.** A divergencia e o dado mais informativo das duas passadas.
- **Tratar `unclaimed_targets` como vazio normal.** Conceito que nenhuma onda reivindica e conceito que a modelagem inteira vai ignorar.

## 6. Referencias cruzadas canonicas

- `_core/DISTILLATION_PROTOCOL.md` — D1-D6, o teste do gate, os criterios de aceite.
- `_core/RECONNAISSANCE_PROTOCOL.md` — o registro e as duas contagens.
- `_core/LENS_RELATION_MATRIX.md` — as arestas intra-onda.
- `agents/sdd/sdd-substrate.md` — o precedente da consolidacao nao-decisoria.
- `_core/ONTOLOGY_PROTOCOL.md` — o contrato entre lentes declara chaves, nao prosa.
