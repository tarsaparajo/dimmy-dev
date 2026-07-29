---
parent: skills/data-vision-production-protocol/SKILL.md
split_axis: parts
discriminator: 01-contratos-e-evolucao-de-schema
must_read_together_with:
  - skills/data-vision-production-protocol/SKILL.md
  - skills/data-vision-production-protocol/parts/02-pipelines-e-quality-gates.md
  - skills/data-vision-production-protocol/parts/03-instrumentacao-e-taxonomia-de-eventos.md
  - skills/data-vision-production-protocol/parts/04-retencao-tiering-e-lineage-operacional.md
  - skills/data-vision-production-protocol/parts/05-experimentacao-e-activation-loops.md
reading_contract: fragment_of_cohesive_set
---

> **FRAGMENTO do conjunto coeso `cs-data-vision-production-protocol`.** Parte 01 de 5. Ler o índice + as 5 partes. Leitura parcial = `partial_substrate_read`.

# Parte 01 — Contratos e Evolução de Schema

Instancia os domínios **(4) `data-contract-posture`** e **(3) `data-product-catalog`**.

## 1. O data contract como artefato executável

- Um data contract é **arquivo versionado no repositório do produtor**, não um acordo em documento. Shape canônico: identidade do dataset/evento, **owner nomeado**, schema tipado campo a campo, **semântica** de cada campo (o que significa, unidade, cardinalidade, nulidade permitida), SLA de frescura e disponibilidade, classificação de sensibilidade e consumidores conhecidos.
- **A semântica é parte do contrato, não comentário.** `status` sem enumeração declarada e sem significado por valor é um contrato que não protege ninguém — o consumidor continua adivinhando.
- **Um contrato por fronteira, não por tabela.** Contratam-se os fluxos que atravessam dono (evento analítico, export para terceiro, feed entre times, dataset consumido por outro produto), não toda tabela interna. Contrato em tudo vira ritual; contrato em nada vira quebra silenciosa.
- **Fronteira:** o *schema físico* (tipo de coluna, índice, partição, formato de tabela) é da **Lente 3**. Aqui o contrato é a **face pública** do dado — o que o consumidor pode depender.

## 2. Validação do contrato em CI — o gate de breaking change

- **O produtor que quebra o consumidor tem build vermelho, não incidente às 3h.** O gate compara o schema proposto no PR contra o contrato publicado e classifica a mudança: **compatível** (passa), **breaking** (falha, ou exige bump de versão declarado + janela).
- Regras típicas de compatibilidade: adicionar campo opcional é compatível; remover campo, renomear, estreitar tipo, tornar obrigatório o que era opcional, ou mudar a semântica de um valor **são breaking** — inclusive a mudança semântica silenciosa, que passa em qualquer validador estrutural e por isso precisa de revisão humana obrigatória no owner.
- **O gate roda no CI do produtor.** A **mecânica do step** (runner, cache, matriz, permissão) é do `devops-production-protocol` parte 03; o **requisito de existir gate bloqueante e o que ele exige** é daqui.
- Falha do gate produz mensagem acionável: qual campo, qual consumidor registrado quebra, qual a rota (bump + janela, ou reverter).

## 3. Evolução compatível — expand-contract para dado

- **Expand-contract** aplicado a schema de dado e de evento: (a) *expand* — adiciona o novo campo/versão e escreve nos dois formatos; (b) *migrate* — consumidores migram dentro da janela declarada; (c) *contract* — o campo antigo é removido **depois** que a telemetria de consumo mostra zero leitura.
- **Backfill do campo novo** é decisão explícita: histórico preenchido, `null` semanticamente definido, ou versão nova sem histórico. Ambiguidade aqui produz relatório errado sem erro.
- **Nunca reaproveitar nome de campo com outro significado.** Renomear semanticamente reutilizando o nome é o breaking change mais caro, porque não quebra — mente.

## 4. Versionamento de evento e deprecação

- Evento carrega **versão explícita no envelope**; consumidor declara a versão que entende. Coexistência de versões é o estado normal, não a exceção.
- **Deprecação com janela declarada**: data de sunset no contrato, aviso emitido aos consumidores registrados, e métrica de uso residual como critério de desligamento — desliga-se por evidência de não-uso, não por calendário otimista.
- **Fronteira:** o *transporte* do evento (outbox, CQRS, saga, ordenação, entrega) é da **Lente 11** + `system-planes-production-protocol`. Aqui é o **contrato do payload** e sua evolução.

## 5. Schema registry (nível de padrão)

- Registry como fonte única do schema publicado: produtor registra, consumidor resolve, o CI valida contra o registrado. Modo de compatibilidade (backward, forward, full) é **decisão declarada por fluxo**, não default herdado.
- Sem registry, o equivalente mínimo é o contrato versionado no repositório + gate — o padrão vale, a ferramenta é resolvida via Context7 no ponto de uso.

## 6. Owner e SLA — o data product de primeira classe

- Um dataset promovido a **data product** tem: owner nomeado (pessoa/time, não "a plataforma"), contrato publicado, discoverability (aparece num catálogo consultável) e SLA de frescura/disponibilidade com alerta roteado ao owner (o alerta é operado na Parte 02).
- **Sem owner não há contrato.** O primeiro campo do contrato é quem atende o telefone; o resto só faz sentido depois dele.
- Promoção a data product é decisão de postura vinda de `core/data-vision/` — aqui é o mecanismo que a torna real no repositório.

**Foresight (por domínio):** qual mudança de schema hoje passa direto para produção sem nenhum gate entre o PR do produtor e o dashboard do consumidor? Qual campo tem semântica que só existe na cabeça de uma pessoa? Existe export/feed para terceiro cujo formato ninguém versiona — e o que acontece com ele no próximo refactor?

> Para detalhamento na modelagem (Lente 3 — Data + Lente 26 — Analytics): a spec concreta do contrato (ODCS ou equivalente), o schema físico e o formato de tabela são da Lente 3; o dicionário de eventos e a taxonomia concreta são da Lente 26; a fronteira com contratos de API síncronos é de `api-contract-protocol`.
