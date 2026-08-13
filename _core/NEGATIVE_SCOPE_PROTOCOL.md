---
id: negative-scope-protocol
type: core-protocol
version: "1.102.0"
---

# Escopo Negativo — o que o produto decidiu NAO ser

> **Uma frase:** *escopo positivo tem o briefing inteiro; escopo negativo nao tinha uma linha — e as quatro capacidades que mais precisam dele sao, todas, GERADORAS.*

## O problema, medido

O `/foresight` propos **11 itens**, dos quais **6 ja estavam recusados** pelo operador, com data e motivo registrados **em conversa**. O `/completeness-audit` fabricou um **gap P0** sobre um item **deliberadamente excluido** — e um gap P0 fabricado nao e ruido: ele entra no inventario, e priorizado por ser P0, e a modelagem **trabalha para fecha-lo**.

Nenhuma das duas capacidades errou. **Elas nao tinham como saber.** A informacao existia, e existia so na memoria do operador e no historico de uma conversa que nao e substrato.

## Por que o escopo negativo e estruturalmente diferente do positivo

O escopo positivo se declara **construindo**: cada secao do briefing que descreve o produto o afirma. O escopo negativo se declara **recusando**, e uma recusa nao produz texto — ela produz **a ausencia de texto**, que e exatamente o sinal que toda capacidade de expansao le como *lacuna a preencher*.

> **A ausencia de um assunto e ambigua entre "ninguem pensou nisso" e "foi decidido que fica fora", e as duas exigem acoes opostas.** Sem um lugar para a segunda, toda ausencia e lida como a primeira — e a maquinaria de expansao do plugin e boa exatamente em preencher ausencias.

## A forma

`declared_exclusions[]` no frontmatter do briefing (`schemas/briefing/briefing-schema.md`), com **`reason` obrigatorio**: uma exclusao sem razao e indistinguivel de um esquecimento, e o leitor a jusante nao tem como decidir se a respeita.

**E com gatilho de revisita.** `until` e `revisit_when` sao o que separa exclusao de decisao **permanente**: *"isto esta fora"* e uma afirmacao sobre o produto **hoje**, e sem gatilho ela vira sobre o produto **para sempre**. A forma mais cara de erro de escopo nao e incluir o que devia ficar fora — e **manter fora, por inercia, o que a razao original ja nao sustenta**.

## Os quatro leitores, e o que cada um faz de diferente

| Capacidade | O que muda |
|---|---|
| `/foresight` | passada de filtro antes de propor + bloco *"N suprimidas por colidirem com exclusao declarada"* |
| `/completeness-audit` | item excluido **nao vira gap**; vira linha na secao de escopo negativo do relatorio |
| `/deepen` | nao aprofunda o que esta fora — aprofundar o excluido produz detalhe que ninguem vai usar |
| tribunais | criticam **a exclusao** (ela e uma decisao, e decisoes sao criticaveis), nunca a ausencia dela |

## A regra que nao pode ser afrouxada

**Exclusao com prazo ou razao aritmetica nao se responde com supressao — se responde com uma pergunta.** Quando a razao registrada e *"nao vale a pena abaixo de N usuarios"* e o produto passou de N, a proposta certa **nao** e propor o item de novo como se nada tivesse sido decidido, e **nao** e suprimi-la em silencio: e **reperguntar o numero**. Suprimir seria tratar uma decisao datada como eterna; propor de novo seria ignorar que ela existiu.

## Fronteira com `inapplicable_areas` (v1.94.0)

`inapplicable_areas` vive nos catalogos transversais e diz *"este DOMINIO nao se aplica a este produto"* — uma **constatacao** sobre a natureza do produto. `declared_exclusions` vive no briefing e diz *"isto esta fora do escopo"* — uma **decisao** do dono do produto. A primeira e derivavel do arquetipo; a segunda so pode ser dita por quem decide. Ver `_core/APPLICABILITY_VOCABULARY.md`.
