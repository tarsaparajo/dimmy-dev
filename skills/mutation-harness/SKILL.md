---
name: mutation-harness
description: Harness de mutation testing — muta o codigo sob teste, confere que a suite MATA cada mutante, e devolve os sobreviventes com explicacao obrigatoria. NUNCA reprova a entrega; exige suite verde antes de comecar; restaura o codigo em try/finally.
argument-hint: "[--scope <path>] [--max-mutants N] [--report-only]"
allowed-tools: Read, Write, Edit, Glob, Grep, Bash
non_user_invocable: false
---

# `/mutation-harness` — o teste que prova que o teste discrimina

> **Uma frase:** *uma suite verde prova que o codigo passa nos testes; um mutante que sobrevive prova que os testes nao veem o codigo.*

## Por que esta skill existe

A v1.113.0 acrescentou `red_modality: mutation` ao registro de TDD e o descreveu como **a unica modalidade que prova que o teste DISCRIMINA** — as outras provam que ele reprova alguma coisa, que e menos do que parece. Faltava o aparato que a produz.

E o proprio plugin ja operava assim, a mao: **cada detector deste trem foi entregue com fixture, contraprova e mutation test**, e em **tres ocasioes o mutante sobreviveu e estava certo** — `M-110-B` (a contraprova era mascarada pela exigencia de fechamento), `M-111-B` (o carimbo tinha teste e o efeito dele nao) e `M-115-C` (a contraprova existia e **nao era alcancavel**). Nos tres casos, *o teste que faltava era invisivel para a suite verde*.

## As tres invariantes do harness

### 1. NUNCA reprova a entrega

O relatorio e **informativo, sempre**. Um sobrevivente e um convite a olhar, nao um bloqueio — e a razao e pratica: **mutation score e uma metrica que se otimiza sozinha**, escrevendo assercoes triviais que matam mutantes sem cobrir comportamento. Transformar o numero em portao produz **testes piores e um numero melhor**.

### 2. Exige suite VERDE antes de comecar

Rodar mutacao sobre uma suite vermelha e computar ruido caro: todo mutante "morre", porque a suite ja falhava. O harness **aborta com `not_runnable`** e diz qual teste esta vermelho.

### 3. Restaura em `try/finally`, sempre

O harness **modifica o codigo-fonte**. A restauracao vive num `finally` que roda em qualquer saida — inclusive interrupcao. Antes de comecar, o harness confere que a arvore esta limpa (`git status --porcelain -uall`) e **aborta se nao estiver**: nao ha como distinguir a mutacao dele de uma edicao sua.

## Fluxo

1. **Pre-condicoes.** Arvore limpa · suite verde · `toolchain_capabilities` do plano declara o runner (v1.112.0).
2. **Selecao de alvos.** Por padrao, o `writes_to[]` da task corrente. Mutar o repositorio inteiro produz um numero grande e sem dono.
3. **Geracao.** Operadores canonicos: fronteira condicional (`>` -> `>=`), inversao booleana, remocao de chamada, troca de constante, retorno vazio.
4. **Execucao.** Um mutante por vez, com o subconjunto de testes que cobre o arquivo mutado. **Cada mutante restaurado antes do proximo.**
5. **Relatorio** (`mutation_report`, abaixo).

## `mutation_report`

```yaml
mutation_report:
  suite_green_before: true        # invariante 2 — sem isso o relatorio nao vale
  tree_clean_before: true         # invariante 3
  scope: [string]                 # os paths mutados
  universe_size: integer          # quantos mutantes foram GERADOS (v1.111.0 —
                                  #   `_core/VERIFICATION_CONTRACT.md` §5: sem o total,
                                  #   "0 sobreviventes" nao se distingue de "0 rodaram")
  killed: integer
  survivors:
    - mutant: string              # o operador e o local
      explanation: string         # OBRIGATORIO — ver abaixo
      classification: missing_assertion | equivalent_mutant | out_of_contract
  obsolete_explanations: [string] # explicacoes que nao correspondem mais a nenhum mutante
```

**`explanation` e obrigatoria, e as tres classificacoes pedem acoes diferentes:**

- **`missing_assertion`** — o teste nao ve o comportamento. **E o achado.**
- **`equivalent_mutant`** — o mutante nao muda o comportamento observavel. Registrar **como tal**, com o argumento. *O plugin ja praticou isto: os mutantes `M105`/`M108` foram documentados como equivalentes — "um valor citado chega ali AINDA COM AS ASPAS, que nao casa nenhum literal — as aspas ja protegem sozinhas" — em vez de contornados com um teste forjado.*
- **`out_of_contract`** — o comportamento mutado esta fora do que a fatia promete. Legitimo, e **suspeito quando frequente**: pode significar que o `writes_to[]` esta largo demais.

**`obsolete_explanations[]` fecha o ciclo.** Uma explicacao escrita para um mutante que o codigo atual nao gera mais **e uma justificativa que sobreviveu ao seu proprio objeto** — e ela e lida como se ainda valesse.

## Fronteira — o que este harness NAO faz

- **Nao substitui o RED do TDD.** `red_modality: mutation` e uma modalidade **a mais**, e a mais forte; nao dispensa ver o teste falhar pela primeira vez.
- **Nao mede qualidade de suite por numero.** O relatorio nao emite score agregado de proposito — ver a invariante 1.
- **Nao roda em CI por padrao.** E caro e nao-bloqueante; o lugar natural e a fatia que **cria ou altera um mecanismo de verificacao**.

## Referencias

- `_core/VERIFICATION_CONTRACT.md` — `universe_size` e o predicado de saida.
- `schemas/sdd/task-schema.md` — `red_modality: mutation` (v1.113.0).
- `schemas/sdd/impl-plan-schema.md` — `toolchain_capabilities[]` (v1.112.0): sem runner declarado, o harness sai `not_runnable`, nunca verde.
