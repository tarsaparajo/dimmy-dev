---
parent: skills/system-planes-production-protocol/SKILL.md
split_axis: parts
discriminator: 04-borda-e-entrega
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

> **AVISO — Este arquivo e fragmento.** Fragmento `04-borda-e-entrega` do conjunto coeso `cs-system-planes-production-protocol`. Lido isolado, e doutrina parcial. O conjunto cobre: trabalho duravel (`01`), eventos e contratos (`02`), estado/cache/tenancy (`03`), borda e entrega (este arquivo), operacao/deploy/observabilidade (`05`). Indice em `skills/system-planes-production-protocol/SKILL.md`. **Lembrete de nivel:** agnostico de framework — nomes concretos de gateway/biblioteca resolvidos em runtime via Context7.

# Parte 04 — Borda e Entrega

> Instancia os planes **① Channel & Provider Abstraction** (as superficies por onde o mundo entra), **② Edge & Admission** (a defesa da fronteira) e **⑪ Outbound & Delivery** (a saida confiavel). Cruza as dimensoes **Protocols**, **Permission** e **Control** do harness.

## 1. Channel — abstracao de superficie e provedor

O sistema recebe o mundo por multiplas superficies (web, mobile, voz, API, mensageria, webhook de terceiro). O plane de Channel **abstrai a superficie e o provedor** para que o nucleo nao dependa do canal concreto: um *provider adapter* por canal traduz o formato especifico (o payload do provedor de mensageria, o corpo do webhook) para o **envelope de entrada canonico** que o resto do sistema entende. Trocar de provedor de um canal (ou adicionar um canal novo) toca apenas o adapter, nunca o nucleo.

**Regra:** o nucleo nunca fala o dialeto de um provedor especifico. Se a logica de negocio conhece o formato cru de um provedor, a abstracao vazou.

## 2. Edge & Admission — a defesa da fronteira

Antes de o trabalho entrar no sistema, a borda o admite ou rejeita. E a primeira linha de defesa e o lugar barato de dizer nao. Responsabilidades canonicas:

- **Autenticacao e resolucao de tenant.** A borda resolve quem esta chamando e injeta o **tenant context** (Parte 03) — que dali atravessa todos os planes.
- **Validacao de admissao.** Payload malformado, campos obrigatorios ausentes, tamanho excessivo: rejeitados na borda, com erro deterministico, antes de consumir qualquer recurso caro.
- **Verificacao de assinatura de webhook.** Webhooks de terceiros sao entrada nao confiavel — a borda **verifica a assinatura** (HMAC ou equivalente) antes de aceitar, senao qualquer um forja eventos. Webhook sem verificacao de assinatura e uma porta aberta.
- **Idempotencia de admissao.** A borda reconhece requisicoes repetidas (via idempotency key do cliente) e nao as processa duas vezes — a primeira camada de idempotencia, antes mesmo da fila (Parte 01).

## 3. Rate limiting e quotas

A borda protege o sistema de sobrecarga e abuso — o lado "sua aplicacao" do rate limiting (complementar ao 429 do provedor tratado no harness-production-protocol):

- **Limites por tenant/usuario.** Requisicoes por janela de tempo e orcamento de recursos por tenant, para que um ator nao drene a cota compartilhada. Um agente em loop consome muito por turno — o teto por tenant e o freio.
- **Quotas de negocio.** Alem do rate tecnico, quotas por plano/tier (ex.: numero de execucoes por mes) sao aplicadas na borda, nunca no prompt.
- **Degradacao graciosa sob pico.** Quando o limite e atingido, a resposta correta e enfileirar com backpressure (Parte 01) ou degradar para um caminho mais barato — nao devolver erro cru se der para degradar. Responde-se `429` ao cliente apenas quando nem enfileirar nem degradar e possivel.

## 4. Timeouts em cascata

Uma requisicao atravessa varios planes, cada um com sua propria latencia. Sem disciplina de timeout, uma dependencia lenta no fundo da cadeia trava recursos em toda a cadeia acima. Praticas:

- **Orcamento de latencia decrescente.** A borda define o orcamento total (ex.: o quanto o cliente espera); cada plane subsequente recebe um orcamento **menor** que o restante, de modo que a soma nunca excede o total. Um plane que estoura seu orcamento e cortado, e o caminho degrada em vez de pendurar.
- **Timeout em toda chamada externa.** Nenhuma chamada a um sistema externo (LLM, banco, tool, provedor) roda sem timeout — chamada sem timeout e um recurso preso indefinidamente quando o outro lado nao responde.
- **Circuit breaker.** Quando uma dependencia falha repetidamente, o circuito "abre" e as chamadas seguintes falham rapido (sem esperar o timeout) por um periodo, dando tempo a dependencia se recuperar e evitando que a cadeia inteira fique presa esperando algo que ja se sabe indisponivel.

## 5. Entrega outbound (plane ⑪ — face de borda)

A saida do sistema ao mundo (responder ao usuario, chamar o webhook do cliente, enviar notificacao) e a face de entrega da borda, e reusa a disciplina de trabalho duravel (Parte 01):

- **Entrega assincrona e confiavel** via fila outbound + outbox pattern (Parte 01), com retry/backoff e DLQ para destinos permanentemente inalcancaveis.
- **Assinatura na saida.** Quando o sistema chama o webhook de um cliente, ele **assina** a requisicao (o espelho da secao 2) para que o cliente possa verificar a autenticidade — o sistema exige de si a mesma disciplina que exige dos terceiros.
- **ACK e reentrega.** A entrega so e considerada concluida com ACK do destino; sem ACK dentro do prazo, reentrega com backoff — carregando um id de entrega estavel para o destino deduplicar (Parte 01).

> **Contrato de fronteira dos planes (in/out):** na entrada, entra o *payload cru do canal* e sai o *envelope de entrada canonico* (autenticado, com tenant context, validado, admitido); na saida, entra o *recibo de execucao* e sai a *entrega confiavel assinada* (com ACK e reentrega). Failure modes canonicos: abuso/sobrecarga (rate limit + quotas + backpressure), webhook forjado (verificacao de assinatura), dependencia lenta travando a cadeia (timeout em cascata + circuit breaker), entrega perdida ou duplicada (outbox + ACK + dedup).
