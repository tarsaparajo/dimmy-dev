---
parent: skills/system-planes-production-protocol/SKILL.md
split_axis: parts
discriminator: 01-trabalho-duravel
cohesive_set_id: cs-system-planes-production-protocol
must_read_together_with:
  - skills/system-planes-production-protocol/SKILL.md
  - skills/system-planes-production-protocol/parts/01-trabalho-duravel.md
  - skills/system-planes-production-protocol/parts/02-eventos-e-contratos.md
  - skills/system-planes-production-protocol/parts/03-estado-cache-e-tenancy.md
  - skills/system-planes-production-protocol/parts/04-borda-e-entrega.md
  - skills/system-planes-production-protocol/parts/05-operacao-deploy-e-observabilidade.md
reading_contract: fragment_of_cohesive_set
---

> **AVISO — Este arquivo e fragmento.** Fragmento `01-trabalho-duravel` do conjunto coeso `cs-system-planes-production-protocol`. Lido isolado, e doutrina parcial. O conjunto cobre: trabalho duravel (este arquivo), eventos e contratos (`02`), estado/cache/tenancy (`03`), borda e entrega (`04`), operacao/deploy/observabilidade (`05`). Indice em `skills/system-planes-production-protocol/SKILL.md`. **Lembrete de nivel:** agnostico de framework — nomes concretos de broker/biblioteca resolvidos em runtime via Context7.

# Parte 01 — Trabalho Duravel

> Instancia os planes **③ Durable Workflow** (o trabalho que nao cabe num request sincrono) e **⑪ Outbound & Delivery** (a entrega confiavel de resultado ao mundo). Cruza a dimensao **Control** do harness e a Camada Transversal **T.4 Failure & Resilience**.

## 1. Por que trabalho duravel existe

Um agente pode levar segundos ou minutos para decidir e agir — chamadas de LLM, tools que batem em sistemas externos, aprovacoes humanas que levam dias. Amarrar isso a um request HTTP sincrono e fragil: o cliente desconecta, o timeout estoura, o processo cai e o trabalho se perde. O **plane de trabalho duravel** existe para desacoplar *aceitar o trabalho* de *executar o trabalho*: a borda aceita, valida e enfileira; um **worker** consome a fila e executa com garantias de reentrega. O contrato de fronteira do plane e o **envelope de trabalho** — um objeto tipado que carrega o que fazer, para quem (tenant), com que idempotency key e com que proveniencia.

**Regra de desenho:** toda operacao que pode demorar mais que o orcamento de um request sincrono, ou que precisa sobreviver a uma queda de processo, atravessa uma **fila duravel** — nunca roda "solta" numa thread de request.

## 2. Anatomia de uma fila duravel

Uma fila de producao tem contrato minimo explicito:

| Elemento | Recomendacao |
|----------|-------------|
| **Durabilidade** | A mensagem sobrevive a queda do broker (persistida em disco/replicada). Fila so em memoria perde trabalho na primeira queda — inaceitavel para escrita. |
| **Semantica de entrega** | *At-least-once* e o default pragmatico: a mensagem pode ser entregue mais de uma vez, entao o consumidor **precisa ser idempotente** (secao 4). *Exactly-once* e caro e frequentemente ilusorio na borda — prefira at-least-once + idempotencia. |
| **Visibility timeout / lease** | Ao pegar uma mensagem, o worker a "reserva" por um tempo; se nao confirmar (ACK) nesse prazo, a mensagem volta para a fila (o worker morreu). Dimensione o timeout acima do tempo real de processamento. |
| **ACK explicito** | O worker so confirma a mensagem **depois** de concluir o efeito e persistir o resultado — nunca ao receber. ACK cedo = trabalho perdido se o worker cair no meio. |
| **Ordering** | Ordem estrita e cara e limita paralelismo. Exija ordering apenas onde o dominio pede (por chave de particao, ex.: por tenant ou por agregado); caso contrario, aceite reordenacao e projete o consumidor para toler-la. |

## 3. Workers: consumo, concorrencia e poison messages

O **worker** e o consumidor da fila. Decisoes de producao:

- **Concorrencia dimensionada pela dependencia mais fraca.** Um worker que chama um LLM ou um banco tem seu teto de concorrencia limitado pelo pool de conexoes e pelo rate limit desses recursos (cruza com Parte 03, pool de conexoes, e Parte 04, rate limiting). Concorrencia alta demais nao acelera — enfileira na dependencia e estoura timeouts.
- **Poison message.** Uma mensagem que sempre falha (payload malformado, tenant deletado) trava a fila se for reentregue infinitamente. Conte as tentativas e, ao ultrapassar o teto, mova a mensagem para uma **dead-letter queue** (DLQ) em vez de reentregar para sempre.
- **Heartbeat de processamento longo.** Trabalho que excede o visibility timeout precisa estender o lease periodicamente, ou sera reentregue enquanto ainda roda (duplicando o efeito).

## 4. Idempotencia de infraestrutura

Como a entrega e at-least-once, **todo consumidor de fila que causa efeito e idempotente** — a mesma disciplina de idempotencia de escrita do `harness-production-protocol`, agora na fronteira da fila. O envelope de trabalho carrega uma **idempotency key** estavel (hash de tenant + tipo de operacao + parametros relevantes); antes de causar o efeito, o worker checa se aquela chave ja foi processada e, em caso afirmativo, devolve o resultado registrado sem reexecutar. Sem isso, uma reentrega vira cobranca dupla, notificacao duplicada, registro duplicado.

## 5. Sagas e trabalho de multiplos passos

Quando uma unidade de trabalho abrange varios efeitos que nao cabem numa transacao unica (cobrar, reservar estoque, notificar), o padrao e a **saga**: cada passo tem uma **acao compensatoria** que desfaz seu efeito se um passo posterior falhar. O plane de trabalho duravel orquestra a saga passo a passo, persistindo o progresso a cada etapa (cruza com Parte 05, checkpointing de estado), de modo que uma queda no meio retoma do ultimo passo confirmado, e uma falha irrecuperavel dispara as compensacoes em ordem reversa. Regra: **nunca uma saga sem compensacao definida por passo** — meio-caminho sem desfazer e estado corrompido.

## 6. DLQ e backpressure — os dois freios

- **Dead-letter queue (DLQ).** Fila separada para onde vao mensagens que esgotaram as tentativas. A DLQ nao e um cemiterio silencioso: ela e **monitorada** (alarme quando cresce), **inspecionavel** (para diagnosticar a causa) e **reprocessavel** (para reenviar apos corrigir a causa). DLQ crescendo = sinal de falha sistemica, nao ruido.
- **Backpressure.** Quando a producao de trabalho excede a capacidade de consumo, a fila cresce sem limite e a latencia explode. Backpressure e o mecanismo que **empurra a pressao de volta**: a borda (Parte 04) rejeita ou enfileira com limite quando a fila passa de um limiar, degradando graciosamente em vez de acumular trabalho que nunca sera consumido a tempo. Uma fila sem teto e sem backpressure e uma bomba de latencia.

## 7. Outbound & Delivery confiavel (plane ⑪)

A entrega do resultado ao mundo (notificar o usuario, chamar um webhook do cliente, publicar um evento externo) e ela mesma trabalho duravel, com a garantia invertida: aqui o risco nao e perder o trabalho, e sim **entregar a mais** ou **entregar fora de ordem**. Praticas:

- **Outbox pattern.** Para garantir que um efeito no banco e a mensagem outbound correspondente aconteçam atomicamente, escreva a mensagem numa tabela *outbox* na mesma transacao do efeito; um processo separado le a outbox e publica. Isso elimina o cenario "efeito persistido mas mensagem perdida" (ou o inverso).
- **Retry com backoff na entrega.** A entrega outbound reusa a disciplina de retry com backoff exponencial + jitter do `harness-production-protocol` (Parte 03), com DLQ para destinos permanentemente inalcancaveis.
- **Deduplicacao no destino.** Como a entrega e at-least-once, o destino (ou um dedup na saida) precisa tolerar recebimento duplicado — carregue um id de entrega estavel para o consumidor deduplicar.

> **Contrato de fronteira do plane (in/out):** entra o *envelope de trabalho* (o que fazer, tenant, idempotency key, proveniencia); sai o *recibo de execucao* (resultado, status, side-effects registrados) + eventos para Observability (Parte 05) e entradas de auditoria para Persistence (Parte 03). Failure modes canonicos deste plane: fila entupida (backpressure), poison message (DLQ), worker morto no meio (visibility timeout + retomada), efeito duplicado (idempotency key), saga meio-feita (compensacao).
