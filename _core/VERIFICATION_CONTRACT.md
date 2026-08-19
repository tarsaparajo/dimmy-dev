---
id: verification-contract
type: core-protocol
version: "1.122.0"
---

# Contrato de Verificação — o que uma afirmação verificada precisa carregar

> **Uma frase:** *um verde só vale se o vermelho era possível — e quase toda verificação do plugin declara o resultado sem declarar o que teria produzido o resultado oposto.*

## O que já existe, e o que este contrato acrescenta

Este arquivo **não substitui** nenhum dos mecanismos abaixo. Ele os cita, assume-os válidos, e cobre o que nenhum deles cobre.

| Já existe | Pergunta que ele responde |
|---|---|
| `_core/EMPTY_EXTRACTION_INVARIANT.md` | *"Vazio significa nada-a-reportar ou eu-quebrei?"* |
| `_core/DETECTOR_COMPARISON_INVARIANT.md` | *"Os dois lados da comparação são estruturados?"* |
| `absence_guard` | *"Esta afirmação de ausência foi conferida contra o corpus?"* |
| `capability_probe` / `not_runnable_reason` | *"O instrumento estava disponível?"* |
| Controle positivo | *"O instrumento sabe acusar quando há o que acusar?"* |
| `_core/ABSENCE_CLAIM_PROTOCOL.md` (v1.122.0+) | *"Esta afirmação de ausência ainda é verdade, ou apenas foi verdade?"* |
| `_core/DERIVED_COUNTER_INVARIANT.md` (v1.122.0+) | *"Este número é derivado, ou é uma cópia que hoje coincide?"* |

**O que falta nos cinco:** todos tratam do *instrumento*. Nenhum trata da **forma da afirmação que o instrumento produz** — e é aí que a verificação do plugin vaza.

---

## 1. Predicado de saída obrigatório

**Todo portão declara `predicate`** — a condição, escrita, sob a qual a saída conta como aprovação. Sem ele, o portão amarra um comando pelo nome e **presume** o contrato dele.

```yaml
gate:
  command: "npm run test:contract"
  predicate: "exit_code == 0 E a saída contém 'contracts: 0 failing'"
  piped: false                    # true exige `set -o pipefail` no comando
```

- **`piped: true` exige `set -o pipefail`.** Num pipe sem `pipefail`, o status é o do **último** comando: `falha | tee log` sai **0**. Medido: **`pipefail` tem ZERO ocorrências no plugin inteiro**, e portões com pipe existem.
- **Finding `gate_without_exit_contract`** (`high`) — portão sem `predicate`, ou com `piped: true` sem `pipefail` no comando.

## 2. `exit_code` e `output_tail` são obrigatórios sob `attestation_kind: command_result`

E **o predicado tem de citar a saída**, nunca só o código de retorno.

Medido: **0 de 100** itens de atestação preencheram os dois campos, e **um item fechou com um comando que saiu 2**. O código de retorno sozinho não distingue *"a suíte passou"* de *"a suíte não rodou e o runner saiu limpo"* — as duas são `0` em ferramentas comuns quando não há teste selecionado.

`output_tail` guarda as últimas linhas reais. Não é log: é **a evidência de que o comando produziu o que o predicado afirma que produziu**.

## 3. Proibição sintática: o fallback que emite a palavra de aprovação

```bash
# PROIBIDO, sem exceção
<cmd> || echo 'ok'
<cmd> || echo 'contracts: 0 failing'
```

**Não existe caso legítimo em que o fallback de erro emita o literal que o predicado procura.** A construção transforma falha em aprovação e é indistinguível de sucesso em toda leitura posterior — inclusive na sua. Quando o objetivo real é *"não derrubar o pipeline"*, o certo é `<cmd> || true` **com o predicado lendo `output_tail`**, nunca fabricar a palavra.

## 4. O comando precisa existir — confrontado antes de gravar

Antes de gravar um `command`, confrontá-lo com uma fonte que o declare: `package.json#scripts`, `ci/**`, `Makefile`, ou o `PATH`. **Medido: 23 itens declaravam comandos que não existiam** — cada um teria sido apanhado na origem por essa confrontação, que custa uma leitura.

Um comando inexistente não falha silenciosamente: ele falha **ruidosamente e no lugar errado**, horas depois, para quem não o escreveu.

## 5. `universe_source` e `universe_size` — o total esperado vem de fora

Toda varredura declara, **antes de varrer**, quantos itens espera encontrar e **por qual fonte independente**.

```yaml
sweep:
  universe_source: "metadata.yaml#applications + branch-manifest.intent"
  universe_size: 13
  found: 13
```

> **Contar as specs de um diretório e declarar cobertura sobre elas é contar o próprio conjunto.** O denominador tem de vir de outro lugar que não a varredura — senão a cobertura é sempre 100% e nunca informa nada.

- **Finding `sweep_zero_without_crosscheck`** (`high`).
- **Medido: 120 varreduras no plugin, ZERO declaram total esperado** — `spec-reviewer` 33, `gap-radar` 31, `wave-reviewer` 25, `impl-reviewer` 17, `/readiness` 9, `/qa` 5. O `EMPTY_EXTRACTION_INVARIANT` é citado em **34 arquivos** e em **nenhum desses seis**.

## 6. Sem limite superior também é falha

O `EMPTY_EXTRACTION_INVARIANT` diz que **vazio é falha**. Ele não diz que **excesso é falha**, e essa metade importa mais do que parece:

> Uma extração que devolve **de menos** produz um silêncio que alguém pode estranhar. Uma que devolve **demais** produz uma lista grande — e **o excesso parece cobertura**. Ninguém audita um número que subiu.

`universe_size` fecha os dois lados: `found > universe_size` é tão falho quanto `found == 0`.

## 7. `proof_kind` — a competência do instrumento, declarada no `/plan`

```yaml
proof_kind: dependency_edge | source_text | runtime_surface | substrate
```

Um instrumento que prova a coisa errada é **verde e mudo**. Declarar a natureza da prova **no `/plan`**, e não no QA, é onde custa menos: mudar de instrumento antes de escrever o teste custa uma linha; depois de a fatia inteira ter sido construída sobre ele, custa a fatia.

- `dependency_edge` — prova por relação declarada no grafo.
- `source_text` — prova por leitura do texto-fonte. **Ver o item 8.**
- `runtime_surface` — prova por observação em execução.
- `substrate` — prova por confrontação com artefato materializado.

## 8. Varredura sobre código lê a AST, nunca o texto

Grep sobre código-fonte encontra o identificador **no comentário, na string, no código morto e no import não usado**. Medido: **3 falsos positivos** por prosa em comentário — e os três eram do tipo mais convincente, porque o comentário descrevia exatamente o que o detector procurava.

Quando não há parser disponível, `proof_kind: source_text` é declarado **e o achado sai como `candidate`, nunca como `finding`** — a mesma fronteira do `DETECTOR_COMPARISON_INVARIANT`.

## 9. `test_mapping_dangling` — nas duas direções

- **Direção conhecida:** teste declarado por nome que **não existe**. Já é finding.
- **Direção que faltava:** teste que **cobre um critério e não está declarado**. É **cobertura invisível** — existe, protege, e some de todo inventário. Quando alguém remexe no código que ela protege, ninguém sabe que ela estava lá; e quando alguém audita a cobertura, ela não conta.

---

## 10. Varredura de remoção mede AFIRMAÇÃO, não ocorrência (v1.122.0+)

A unidade é a **frase** (ou a linha lógica), nunca a ocorrência do termo. Uma ocorrência acompanhada de marca de revogação ou de histórico **no mesmo escopo sintático** não conta como afirmação viva.

```yaml
sweep:
  unit_of_measure: assertion | occurrence   # obrigatório no resultado
```

**Por que a contagem por ocorrência falha na direção que engana.** Remover uma declaração obsoleta de forma auditável exige **escrever sobre ela** — *"[REVOGADO] — antes dizia X, e saiu porque Y"* —, e esse texto **contém X**. Quanto melhor o registro da revogação, mais alta a contagem.

Medido: após reescrever cinco arquivos, a contagem por ocorrência deu **26 · 13 · 25 · 22** nos arquivos tocados; a medição por afirmação deu **0** afirmações vivas nos cinco. O mesmo erro apareceu duas vezes mais no mesmo grupo de trabalho — uma varredura em que **13 de 20** achados eram a prosa que documentava o defeito, e uma contagem de linhas que incluiu **as linhas da própria nota** que estava sendo escrita.

> **O corolário que salva quem mede:** *se a contagem sobe depois de um trabalho de remoção bem-feito, a métrica está errada, não o trabalho.*

## 11. Varredura sobre fonte declara a SUPERFÍCIE (v1.122.0+)

```yaml
sweep:
  scan_surface: executable | raw_text       # `raw_text` exige justificativa
  excludes_self: boolean                    # o corpus que descreve a proibição conta?
```

**Guard estático sobre código-fonte normaliza antes de varrer** — remove comentários, preservando literais e blocos citados. Medido: um guard de expand-contract rejeitou uma migração por casar dentro do **comentário em que ela explicava a alternativa que recusou**. *Quanto melhor a migração documenta suas opções rejeitadas, maior a chance de ela falhar* — o guard pune exatamente o comportamento que se quer incentivar.

A família tem três instâncias medidas no mesmo arco, e as três têm a mesma forma:

| # | varredura | o que contou | o que se queria contar |
|---|---|---|---|
| 1 | vocabulário obsoleto no substrato | ocorrências, **incluindo a prosa que documenta a revogação** | afirmações vivas |
| 2 | wiring de fornecedor por `grep` de prefixo | 11 — a maioria **strings de mensagem de erro** | leituras reais de ambiente (eram **3**) |
| 3 | `ADD COLUMN NOT NULL` numa migração | 1 — dentro de **comentário** | statements executáveis |

**E `excludes_self` fecha o caso reflexivo.** Uma varredura que proíbe um literal e roda sobre o corpus que descreve a proibição **encontra a si mesma, sempre**. Medido: três de cinco re-execuções deram acerto, e **os três acertos eram o próprio substrato documentando a proibição**.

---

## A doutrina que atravessa os itens

> **A medição encontra o que o teste não encontra.**

O teste confere **o que alguém previu**. A medição confronta **o artefato produzido**. As duas são necessárias, e a segunda não é uma versão mais cara da primeira.

A prova está nas tríades SPEC / IMPLEMENTAÇÃO / QA de uma mesma fatia: **as quatro verificações estáticas passaram** — tipos, contratos, assinaturas, imports — e **só decodificar o artefato gravado falhou**. Nenhuma das quatro estava errada; nenhuma delas olhava para o byte que saiu.

Disso decorre a regra prática: **toda fatia que produz um artefato binário, serializado ou persistido declara pelo menos uma verificação que o LÊ DE VOLTA.** Verificar o escritor não verifica o formato.

---

## Como este contrato é cobrado

Os **seis consumidores das 120 varreduras** passam a citá-lo, e a citação não é ornamental — cada um declara `universe_source`/`universe_size` nas suas varreduras:

`/qa` · `/readiness` · `impl-reviewer` · `gap-radar` · `spec-reviewer` · `wave-reviewer`

## Fronteira — o que este contrato NÃO exige

- **Não exige predicado onde não há portão.** Uma leitura exploratória não é verificação e não carrega nada disto.
- **Não exige `universe_size` para varredura cujo universo é genuinamente aberto** (*"procure qualquer ocorrência de X em qualquer lugar"*). Exige que essa condição seja **declarada**, e não presumida — porque a maioria das varreduras que parecem abertas tem universo conhecido.
- **Não proíbe `source_text`.** Proíbe **decidir** por `source_text` sem declará-lo, e proíbe emitir `finding` (em vez de `candidate`) a partir dele.
- **Não transforma desfecho negativo em bloqueio.** Um predicado que falha é informação; o que este contrato impede é o predicado **que não existe**, porque aí não há nem informação nem falha — há só um verde.

## Referências

- `_core/EMPTY_EXTRACTION_INVARIANT.md` — vazio válido exige total declarado.
- `_core/DETECTOR_COMPARISON_INVARIANT.md` — os dois lados da comparação são estruturados; e a errata da v1.110.0, que mostra o que acontece quando o número de falso positivo vem de uma fixture que não reproduz o produto.
- `_core/SCHEMA_FIXTURE_INVARIANT.md` — o fixture deriva do schema, não do código.
- `_core/ABSENCE_CLAIM_PROTOCOL.md` — o comando, a data e o universo de toda afirmação de ausência.
- `_core/DERIVED_COUNTER_INVARIANT.md` — todo contador é derivado ou é drift.
- `_core/SELF_VERIFICATION_INVARIANT.md` — o que o plugin afirma sobre si mesmo.
- `_core/PRODUCER_BEFORE_CONSUMER_INVARIANT.md` — o campo com leitor nasce com escritor.
- `_core/AGENT_INVOCATION_BOUNDARY.md` — o portão humano vive na skill; a escrita vive no agente.
