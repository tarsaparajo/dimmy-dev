---
name: offer-design-method
description: Metodologia canonica do desenho de oferta — o catalogo de frameworks (equacao de valor, PAS, AIDA, 4U, StoryBrand, JTBD-offers, reversao de risco, ancoragem/decoy/tiering, escada de compromisso), o metodo de selecao justificada, a arquitetura da oferta e as fundacoes de copy, mais o guardrail etico obrigatorio (o teste da informacao completa) com cross-ref a compliance. Consumida internamente pelo agente offer-designer. Preserva a fronteira com product-defense (a tese honesta prevalece) e a regra de que o preco e sempre decisao do operador.
non_user_invocable: true
protocol_skill_role: internal_canonical_reference
---

# Offer Design Method — A Arquitetura da Proposta

## O que esta skill produz

A **oferta** de um produto, materializada em `core/offer-design/` — a arquitetura da proposta comercial que faz a decisao de adquirir ser obvia para quem o produto de fato serve.

Nao e copy (a copy materializa isto), nao e preco (o numero e do operador) e nao e posicionamento (isso e o product-defense). E a **estrutura**: o que compoe a entrega, como o valor se acumula, quem assume o risco, como as opcoes se relacionam, e o que a proposta pede em troca.

**A fronteira que impede esta skill de invadir tres territorios:** ela consome `/product-defense` (o que o produto e, com prova), `/benchmark` (o que o mercado entrega, com fonte datada) e `/launch-strategy` (quando cada capacidade chega). Nao os reabre. **Em divergencia, o product-defense prevalece** — se a oferta precisa afirmar algo que a tese honesta nao sustenta, o defeito e da oferta.

---

## O guardrail etico (vem antes de tudo, e nao e negociavel)

Uma oferta bem desenhada e persuasiva; uma mal desenhada e manipuladora. A distancia e curta, e o metodo carrega **um teste por decisao**:

> **O teste da informacao completa:** esta decisao continuaria correta para o comprador se ele soubesse tudo o que nos sabemos?

Reprova quem:

| Pratica | Por que reprova |
|---|---|
| Escassez fabricada | "restam 3 vagas" sem que restem 3 vagas. A escassez legitima tem **causa** (capacidade de atendimento, lote de producao, janela de coorte) e a causa e declaravel. |
| Contagem regressiva que reinicia | o prazo nao e prazo; e um gatilho disfarcado de fato. |
| Ancoragem sobre preco inexistente | "de R$ X por R$ Y" quando X nunca foi praticado. |
| Consentimento por cansaco | tornar a recusa mais dificil que a aceitacao (o cancelamento escondido, o opt-out em varios passos). |
| Confirmshaming | a recusa redigida para envergonhar. |
| Custo revelado tarde | taxa, renovacao automatica ou limite que so aparece depois da decisao. |

Cada decisao da oferta registra o **veredito do teste** com a razao. As praticas acima sao `critical`; quando o regime do setor as regula (defesa do consumidor, publicidade, saude, financeiro), a decisao carrega **cross-ref a `core/compliance/`** — nunca duplicando o dono da obrigacao, apenas apontando.

**O que o guardrail NAO proibe:** urgencia verdadeira, escassez real com causa, ancoragem sobre preco praticado, bonus genuinos, garantia forte. Persuasao honesta e o objetivo desta skill — o teste separa persuasao de manipulacao, nao persuasao de timidez.

---

## Contrato de invocacao

O agente `offer-designer` chega com: `core/product-defense/` (tese honesta, pilares de prova, mapa de objecoes, hierarquia de messaging, **espaco negativo**), `core/brand/04-brand-voice.md` (quando existe), `core/benchmark/` (quando existe — preco e pacote dos concorrentes, datados e com fonte), `core/launch-strategy/` (quando existe — o que ja existe e o que e promessa), e o briefing.

---

## Fase R0 — Destilar (o universo declarado)

Antes de desenhar oferta nenhuma, **enumerar**. Escreva `_recon.md`:

- **O que e vendavel.** Nem todo produto tem uma oferta; alguns tem tres (produto principal, plano de entrada, servico). Enumere as unidades comerciais **a partir do que o produto de fato entrega**, nunca por simetria de mercado.
- **Para quem.** As audiencias do briefing, com o trabalho que cada uma contrata o produto para fazer.
- **Contra que objecoes.** Do mapa do product-defense, filtrado pelo que e objecao **comercial** (preco, risco, esforco de troca, momento) em vez de objecao de produto.
- **Com que prova.** Os pilares que sustentam cada afirmacao de valor. **Afirmacao de valor sem pilar nao entra na oferta** — ela violaria o espaco negativo.
- **O universo:** `universe_size` (quantas ofertas) e `universe_source` (de onde saiu a lista).

**Gate R0:** o operador aprova o universo. O agente **para** aqui.

---

## Fase 2 — Selecionar frameworks (com justificativa)

Cada oferta seleciona **2 a 4** frameworks do catalogo abaixo. A selecao e **justificada** — qual sinal do R0 pede aquele framework. Framework aplicado sem sinal e enfeite, e enfeite comercial le como manipulacao.

### Catalogo canonico

**Estruturas de valor**

| Framework | Serve quando | O que ele estrutura |
|---|---|---|
| **Equacao de valor** | o produto promete um resultado mensuravel | valor = (resultado desejado x probabilidade percebida) / (tempo ate o resultado x esforco). Desenhar a oferta e mover os quatro termos: aumentar prova, encurtar tempo, remover esforco. |
| **JTBD-offers** | o comprador contrata o produto para um progresso, nao por features | a oferta se organiza pelo **progresso**, e o preco ancora no custo de nao fazer |
| **Value stack** | a entrega tem partes separaveis | cada componente com valor proprio e prova propria; a soma torna o preco pequeno em comparacao |
| **Escada de compromisso** | o risco percebido e alto ou o ciclo e longo | a oferta e uma sequencia (gratuito -> baixo -> principal), cada degrau entregando valor real |

**Estruturas de argumento**

| Framework | Serve quando | O que ele estrutura |
|---|---|---|
| **PAS** (problema, agitacao, solucao) | a dor e conhecida e subestimada | a sequencia do argumento; a agitacao e **explicitar consequencia real**, nunca fabricar medo |
| **AIDA** | trafego frio, primeira exposicao | atencao, interesse, desejo, acao como arco da peca |
| **StoryBrand** | a marca precisa sair do centro | o comprador e o heroi; a marca e o guia com plano |
| **4U** (util, urgente, unico, ultra-especifico) | headline e assunto de e-mail | o filtro de qualidade de uma linha |

**Estruturas de preco e risco**

| Framework | Serve quando | O que ele estrutura |
|---|---|---|
| **Ancoragem** | ha referencia legitima de valor | o primeiro numero visto calibra os demais — **sobre preco praticado ou custo do problema, nunca sobre ficcao** |
| **Tiering** | ha segmentos com necessidades distintas | 3 opcoes com eixo de escalonamento **unico e legivel** (nao uma matriz de features arbitrarias) |
| **Decoy** | duas opcoes competem e a melhor nao vence | uma terceira opcao que torna a intencionada obviamente melhor. **Reprova o teste etico se a decoy for absurda** — decoy legitima e uma opcao que alguem de fato compraria |
| **Reversao de risco** | o risco percebido trava a decisao | garantia, prova, periodo de teste — **a marca assume o risco no lugar do comprador**. E o instrumento mais forte e o mais subutilizado |

**Validacao web (sob demanda):** quando ha duvida de **aplicabilidade** de um framework ao dominio, ou quando a pratica de preco do setor precisa ser conferida, pesquisar e registrar `source_url` + `observed_at`. Nunca por default — a maioria das ofertas se desenha com o que o R0 ja destilou.

---

## Fase 3 — A arquitetura da oferta

Para cada oferta, escreva `{offer-id}/00-architecture.md` com os blocos declarados na skill publica. Tres deles merecem regra propria:

**O value stack prova, nao lista.** Cada componente carrega o **pilar de prova** do product-defense que o sustenta. Componente sem pilar e promessa, e promessa no stack e o que corroi a credibilidade que a oferta existe para construir.

**A estrutura de preco e do agente; o numero e do operador.** O agente desenha a ancoragem, o eixo de escalonamento do tiering, a relacao entre as opcoes e a logica de valor por degrau — e **para**. O numero e decisao de negocio, e o plugin fornece substrato, nunca a decisao. Mesma postura da doutrina de `tax_inputs`.

**A reversao de risco e desenhada com o custo.** Uma garantia forte tem custo operacional (reembolso, suporte, fraude). Declarar a garantia sem declarar o custo produz uma oferta que a operacao nao sustenta — e a oferta que nao se sustenta e retirada, o que custa mais credibilidade do que nunca te-la oferecido.

---

## Fase 4 — Fundacoes de copy da oferta

O que a landing, o pricing e os e-mails de campanha **materializam**. Nao e a copy final (essa nasce no `/content` e nos wireframes) — sao os **blocos argumentativos** na voz da marca:

- A **promessa** em uma linha (filtrada pelo 4U).
- A **agitacao** do problema, com consequencia real ancorada em prova.
- O **stack** narrado (nao tabelado — a tabela vem depois, no pricing).
- A **prova**: os pilares na ordem que vence as objecoes do R0.
- A **reversao de risco** dita como o comprador a ouve.
- A **chamada**, com o proximo passo concreto.
- O **espaco negativo da oferta**: o que ela nunca promete.

Consumidores: `/content` (e-mails de campanha, F1), `wireframe-extractor` (as secoes de pricing e landing), `art-director` (o texto final).

---

## Fase 5 — Sintese

`_synthesis.md`: a arquitetura comercial completa — como as ofertas se relacionam, o que canibaliza o que, a escada entre elas, e o veredito etico consolidado. Mais o que vai para cada consumidor downstream.

---

## Verificacao

- **Toda afirmacao de valor tem pilar de prova** do product-defense.
- **Nenhuma afirmacao viola o espaco negativo.**
- **Todo framework aplicado tem sinal do R0** que o justifica.
- **Todo bloco com decisao persuasiva tem veredito do teste etico** com razao.
- **Nenhuma pratica da tabela de reprovacao presente.**
- **Preco:** estrutura e logica escritas; **numero ausente ou marcado como decisao do operador**.
- **Garantia com custo declarado.**
- **Afirmacao vinda da web com `source_url` + `observed_at`.**
- **Voz:** as fundacoes de copy respeitam `04-brand-voice.md`.
- **Meta-discurso:** grep de `recomendo`/`sugiro`/`poderia`/`talvez` = zero.

---

## Anti-padroes

- **A oferta que promete o que a tese nao sustenta.** O defeito e da oferta, sempre.
- **O framework de enfeite.** Aplicar PAS porque PAS existe, sem que a dor seja subestimada.
- **A escassez fabricada.** O modo de falha mais comum e o mais caro — ele funciona uma vez.
- **O numero cravado pelo agente.** Preco e decisao de negocio.
- **A garantia sem custo.** Oferta que a operacao nao sustenta.
- **O tiering sem eixo.** Tres colunas com features arbitrarias; o comprador nao consegue comparar e nao decide.
- **A decoy absurda.** Opcao que ninguem compraria — reprova o teste etico e insulta quem le.
- **O stack sem prova.** Lista de componentes com valores atribuidos e sem lastro.

---

## Entrega

Os artefatos ficam em `core/offer-design/` conforme `schemas/core/offer-design-artifact-schema.md`: `_recon.md` (estavel), `{offer-id}/00-architecture.md` + `{offer-id}/01-copy-foundations.md` (rodadas datadas), `_synthesis.md`. Ao fim, o agente atualiza o `README.md` do tema, roda `/brain-map rebuild` e SUGERE `/canonize core/offer-design/`. O relatorio destaca as ofertas desenhadas, os frameworks aplicados com justificativa, e o veredito etico consolidado.
