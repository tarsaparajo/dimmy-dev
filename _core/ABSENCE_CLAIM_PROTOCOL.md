# Protocolo da Afirmação de Ausência — o comando, a data e o universo (v1.122.0+)

**Tipo:** Protocolo canônico do plugin.
**Consumidores:** os seis catálogos transversais (`/security`, `/compliance`, `/devops`, `/data-vision`, `/system-planes`, `/harness`), as 32 lentes, os revisores (`wave-reviewer`, `spec-reviewer`, `impl-reviewer`), `/readiness`, e todo artefato que publique uma proposição do tipo *"não existe X"*.
**Introduzido em:** v1.122.0, generalizando o modo `verify` (v1.102.0) para toda afirmação de ausência do substrato.

---

## O enunciado

> **Uma afirmação de ausência é uma proposição sobre o mundo, e ela envelhece sozinha.**
>
> Toda afirmação de ausência num substrato canônico carrega, ao lado, **o comando que a produziu, a data e o tamanho do universo** — não para ser re-executado automaticamente, mas para que **a próxima leitura possa re-executar em vez de acreditar**.

## Por que ela é diferente de um veredito

Um **veredito** (`verdict`, `blocks_plan`, `finding_state`) é algo que alguém *decidiu*: ele fica obsoleto quando a decisão é revista. Uma **afirmação de ausência** é algo que alguém *observou*: ela fica falsa quando o mundo muda, **sem que ninguém a toque**.

E o custo da segunda é assimétrico:

> Uma afirmação de ausência falsa **vira gap canônico**, e a modelagem trabalha para fechar o que já estava fechado. As demais classes produzem trabalho a mais; **esta produz o artefato errado.**

É por isso que `absence_claim_contradicted` é `high` e as classes vizinhas não são.

## A forma canônica

```yaml
absence_claim: string             # a proposição, como o substrato a escreve
absence_command: string           # o comando literal que a produziu
absence_measured_at: string       # ISO-8601 da medição
absence_universe_size: integer    # o denominador, de fonte INDEPENDENTE da varredura
absence_checked_against: string   # o corpus contra o qual foi conferida (v1.102.0)
```

Os três primeiros são o núcleo. Sem `absence_command`, a próxima leitura só pode **acreditar**; sem `absence_measured_at`, ela não sabe se vale a pena reconferir; sem `absence_universe_size`, um zero de varredura quebrada é indistinguível de um zero de conformidade (`_core/EMPTY_EXTRACTION_INVARIANT.md`).

## A regra do `refresh`

> **Em modo `refresh`, o produtor RE-EXECUTA as afirmações de ausência da rodada anterior ANTES de acrescentar novas.**

Hoje ele acrescenta sem reconferir, e o efeito composto foi medido: um documento de ameaças declarava seis gaps P0 abertos; **quatro tinham sido fechados por fatias entregues depois**, e o documento nunca foi reaberto. Os seis entraram no `/readiness launch` como `critical` e **bloquearam go-live** — um gate de produção travando por ameaças que o código já havia eliminado.

O saldo da re-execução, na mesma medição: **de 6 gaps P0 abertos para 1 aberto + 1 parcial, sem uma linha de código novo.**

## O que ela cobra de quem escreve

1. **Termo-prova específico, nunca genérico.** Falso negativo manda conferir à mão e custa pouco; falso positivo produz **cobertura fantasma** — a busca acende, ninguém confere, e a ausência é declarada sobre uma verificação que não verificou nada.
2. **Varredura completa, nunca amostral.** Medido no mesmo corpus: amostragem por suspeita deu **67%** de falsos, varredura completa deu **29%**. *Quem amostra por suspeita amostra exatamente onde suspeita* — a taxa da amostra não é a taxa do conjunto, e a projeção está errada por construção.
3. **O total ao lado das parcelas.** *"N medidas, N verificadas, M refutadas"*. Sem o total, *"nenhuma refutada"* sobre uma varredura que não rodou é **o mesmo texto** de um catálogo impecável.
4. **Contra-teste do discriminador.** Junto com o denominador, um item que **sabidamente NÃO tem** a propriedade e que a varredura precisa recusar. *Quando o discriminador é mais amplo que a propriedade medida, a varredura confirma a si mesma* — e falha para o lado do verde, que é o lado em que ninguém audita. Medido: cobertura reportada 100%, real 88%; repetido no eixo seguinte, 43 falsos positivos.

## Fronteira — o que este protocolo NÃO exige

- **Não exige re-execução automática.** O plugin não roda comandos de projeto por conta própria; ele exige que o comando **esteja escrito** para que a re-execução seja possível.
- **Não transforma toda frase negativa em afirmação de ausência.** O alvo é a proposição que **vira gap, requisito ou bloqueio** — não a prosa descritiva.
- **Não proíbe a afirmação sem provenência em rascunho.** Proíbe que ela chegue a um substrato **canonizado** sem os três campos, porque a partir dali ela é lida como fato.

## Superfícies

- Os seis catálogos transversais — em `list`, `enrich` e sobretudo `refresh`.
- As lentes que publicam gaps (`lens-16-risks`, `lens-20-governance`, `lens-28-privacy`, `lens-08-tests`).
- Os revisores, ao declarar *"não há X no corpus"* como finding.
- `/readiness`, ao ler gaps P0 — que passa a distinguir *afirmação re-medida* de *afirmação acreditada*.

## Referências

- `_core/EMPTY_EXTRACTION_INVARIANT.md` — o zero precisa de um segundo número.
- `_core/VERIFICATION_CONTRACT.md` §5 e §8 — `universe_source`/`universe_size` e a superfície da varredura.
- `_core/PRODUCER_BEFORE_CONSUMER_INVARIANT.md` — `absence_checked_against` foi, por duas versões, leitor sem escritor.
- `_core/DERIVED_COUNTER_INVARIANT.md` — o irmão numérico: contador declarado e nunca derivado.
