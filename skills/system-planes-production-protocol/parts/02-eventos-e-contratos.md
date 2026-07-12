---
parent: skills/system-planes-production-protocol/SKILL.md
split_axis: parts
discriminator: 02-eventos-e-contratos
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

> **AVISO — Este arquivo e fragmento.** Fragmento `02-eventos-e-contratos` do conjunto coeso `cs-system-planes-production-protocol`. Lido isolado, e doutrina parcial. O conjunto cobre: trabalho duravel (`01`), eventos e contratos (este arquivo), estado/cache/tenancy (`03`), borda e entrega (`04`), operacao/deploy/observabilidade (`05`). Indice em `skills/system-planes-production-protocol/SKILL.md`. **Lembrete de nivel:** agnostico de framework — nomes concretos de broker/biblioteca resolvidos em runtime via Context7.

# Parte 02 — Eventos e Contratos

> Instancia o plane **③ Durable Workflow** (na sua face event-driven) e o plane **⑭ Cross-Cutting Concerns** (o schema registry e o versionamento de contrato sao infraestrutura compartilhada por todos os planes). Cruza a dimensao **Protocols** do harness.

## 1. Evento vs. comando — a distincao que organiza tudo

Um **comando** e uma ordem dirigida a um destinatario conhecido ("cobre este cliente") — quem manda sabe quem executa. Um **evento** e um fato que ja aconteceu, anunciado ao mundo sem saber quem vai reagir ("a cobranca foi confirmada"). O plane event-driven vive de eventos: o produtor emite o fato e segue em frente; consumidores independentes reagem no seu proprio ritmo. Isso **desacopla** produtores de consumidores — adicionar um novo consumidor (ex.: um novo relatorio, um novo agente que reage) nao toca o produtor.

**Regra de nomeacao:** eventos sao nomeados no **passado** e descrevem fato, nunca intencao (`cobranca-confirmada`, nao `confirmar-cobranca`). Um "evento" no imperativo e um comando disfarcado e trai o desacoplamento.

## 2. As tres patologias do event backbone

Um **event backbone** (o barramento pub/sub durável) entrega mensagens entre produtores e consumidores, e traz consigo tres patologias que todo desenho de producao enfrenta:

| Patologia | O que e | Mitigacao canonica |
|-----------|---------|--------------------|
| **Duplicacao** | O mesmo evento chega mais de uma vez (entrega at-least-once). | Consumidor **idempotente** por id de evento — deduplica antes de causar efeito (mesma disciplina da Parte 01). |
| **Reordenacao** | Eventos chegam fora da ordem em que foram emitidos. | Ordering **por chave de particao** apenas onde o dominio exige (por agregado/tenant); consumidores tolerantes a ordem fora do resto. Numero de sequencia por chave permite detectar buraco. |
| **Perda** | Um evento emitido nunca chega. | Durabilidade + ACK + **outbox pattern** (Parte 01) no lado do produtor, garantindo que "fato persistido" e "evento publicado" sao atomicos. |

Projetar consumidores assumindo entrega exactly-once e em-ordem e o erro classico — o backbone raramente garante isso de fato, e quando garante, cobra caro em latencia e throughput.

## 3. Schema contracts — o contrato entre produtor e consumidor

Um evento e um **contrato**: o produtor promete uma forma, o consumidor depende dela. Sem contrato explicito, cada mudanca no produtor e uma roleta-russa nos consumidores. Praticas:

- **Schema explicito e tipado por evento.** Cada tipo de evento tem um schema declarado (campos, tipos, obrigatoriedade) — o mesmo rigor de um contrato de API. O schema e a **lei da fronteira** entre os planes.
- **Schema registry.** Um registro central versiona os schemas e permite que produtores e consumidores validem contra a versao correta em runtime. E infraestrutura do plane Cross-Cutting — compartilhada por todo o sistema.
- **Validacao na borda de producao e consumo.** O produtor valida o evento contra o schema antes de publicar (nao emite lixo); o consumidor valida ao receber (nao confia cegamente). Evento que nao valida vai para a DLQ, nao para o processamento.

## 4. Versionamento de contrato — evoluir sem quebrar

Contratos evoluem. A disciplina que impede que uma evolucao quebre consumidores existentes:

- **Compatibilidade para tras (backward).** Uma nova versao do schema nao remove nem renomeia campos dos quais consumidores antigos dependem, nem torna obrigatorio um campo que antes nao existia. Adicionar campo opcional e seguro; remover/renomear campo e mudanca **breaking**.
- **Mudanca breaking = novo tipo/versao de evento, coexistindo.** Quando a mudanca e inevitavelmente breaking, publica-se uma nova versao do evento **em paralelo** a antiga; consumidores migram no seu ritmo; a versao antiga so e aposentada quando o registro/observabilidade confirma que ninguem mais a consome. Nunca se troca o contrato "no lugar" e se torce para que os consumidores acompanhem.
- **Versionamento explicito no envelope.** Todo evento carrega a versao do seu schema, para que o consumidor saiba contra qual schema validar e o registry saiba o que rastrear.

## 5. Change Data Capture (CDC) — quando o estado vira evento

Nem todo evento nasce de uma decisao explicita de codigo; as vezes o fato relevante e "uma linha mudou no banco". **CDC** captura mudancas no sistema de registro (Parte 03) e as transforma em eventos no backbone, sem que o codigo de escrita precise emitir o evento manualmente. Isso e util para alimentar projecoes (ex.: um indice de busca, um cache, um data warehouse) a partir da fonte de verdade sem duplicar a logica de escrita.

**Cuidado de producao:** CDC herda a ordem e a granularidade do log de transacoes do banco — projetar o consumidor CDC exige as mesmas defesas de duplicacao/reordenacao da secao 2, mais atencao a mudancas de schema do banco que se propagam como mudancas de contrato do evento (secao 4).

## 6. Observabilidade de eventos (cruza com Parte 05)

Um fluxo event-driven e opaco por natureza — o produtor nao sabe quem consumiu, o consumidor nao sabe de onde veio. Para nao perder rastreabilidade: **propague o identificador de trace** dentro do envelope do evento (nao so nas chamadas sincronas), de modo que o trace (Parte 05) atravesse a fronteira assincrona e voce consiga reconstruir "este efeito veio daquela requisicao, tres eventos atras". Sem isso, o event backbone vira um buraco negro no diagnostico.

> **Contrato de fronteira do plane (in/out):** entra o *fato* (evento tipado e versionado, com id, chave de particao, versao de schema, trace id); saem *reacoes* independentes dos consumidores (cada um idempotente e tolerante a ordem). Failure modes canonicos: evento duplicado (dedup por id), evento reordenado (ordering por chave onde exigido), evento perdido (outbox), contrato quebrado (schema registry + versionamento), consumidor lento (backpressure, cruza com Parte 01).
