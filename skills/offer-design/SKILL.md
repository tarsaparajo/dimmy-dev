---
name: offer-design
description: Offer Design (v1.147.0+) — desenha a OFERTA do produto em quatro fases datadas: R0 destilacao (o que e vendavel, para quem, contra que objecoes, com que prova — do product-defense), selecao de frameworks (do catalogo canonico, com validacao web quando ha duvida de aplicabilidade), arquitetura da oferta (value stack, ancoragem e tiering, garantia e reversao de risco, bonus, naming) e fundacoes de copy da oferta (o que a landing, o pricing e os e-mails de campanha materializam). Guardrail etico anti-dark-pattern com cross-ref a compliance. Materializa core/offer-design/. Aciona offer-designer (WebSearch/WebFetch).
argument-hint: "[recon | run | synthesize | --framework=<slug> | refresh]"
non_user_invocable: false
protocol_skill_role: public_invocable
allowed-tools: [Read, Write, Edit, Glob, Grep, Bash]
---

# /offer-design — Offer Design

## Contexto

O operador quer desenhar a **oferta** — nao a copy da landing, e nao o preco: a **arquitetura da proposta comercial** que faz alguem concluir que nao adquirir seria irracional. Materializacao vai para `core/offer-design/`.

> **A fronteira com as capacidades vizinhas, que e o que impede esta de invadir tres territorios.**
>
> | Capacidade | Responde |
> |---|---|
> | `/product-defense` | **o que o produto E** e por que a afirmacao se sustenta (a tese honesta, os pilares de prova, o espaco negativo) |
> | `/benchmark` | **o que o mercado entrega** e a que preco (evidencia datada com fonte) |
> | `/launch-strategy` | **quando** cada capacidade chega |
> | **`/offer-design`** | **como a proposta se estrutura** para que a decisao de adquirir seja obvia |
>
> A oferta **consome** os tres e nao os reabre. Em divergencia, o `product-defense` prevalece — se a oferta precisa afirmar algo que a tese honesta nao sustenta, o problema e a oferta.

**O guardrail nao e opcional e vem antes de tudo.** Uma oferta bem desenhada e persuasiva; uma oferta mal desenhada e manipuladora, e a distancia entre as duas e mais curta do que parece. O metodo carrega um teste explicito por decisao: *a decisao continuaria correta para o comprador se ele soubesse tudo o que nos sabemos?* Escassez fabricada, contagem regressiva que reinicia, ancoragem sobre preco que nunca existiu e consentimento por cansaco reprovam nesse teste — e sao `critical`, com cross-ref a `core/compliance/` quando o regime as regula.

## Instrucoes

1. Acionar o agente `offer-designer`.
2. Interpretar argumentos:
   - **`recon`**: R0 — destila do product-defense (+ benchmark, + briefing) o que e vendavel, para quem, contra que objecoes, com que prova; declara o **universo** de ofertas a desenhar e **para** no gate.
   - **`run`**: desenha uma oferta por rodada (seleciona frameworks, monta a arquitetura, escreve as fundacoes de copy).
   - **`synthesize`**: consolida as ofertas em `_synthesis.md` — a arquitetura comercial completa, a relacao entre as ofertas, e o que vai para pricing/landing/campanha.
   - **`--framework=<slug>`**: forca um framework do catalogo (o default e a selecao justificada pelo agente).
   - **`refresh`**: re-le as fontes e diffa idempotentemente.
3. O agente le `offer-design-method` (o catalogo de frameworks + o metodo + o guardrail) na integra.
4. **Pesquisa web sob demanda, nunca por default.** `WebSearch`/`WebFetch` sao declarados e usados quando ha **duvida de aplicabilidade** de um framework ao dominio, ou quando o regime de preco do setor precisa ser conferido. Toda afirmacao vinda da web carrega `source_url` + `observed_at`.
5. **Human-gate por fase.** O universo (R0), a arquitetura de cada oferta, e o preco. **Preco e sempre decisao do operador** — o agente propoe a estrutura e a logica, nunca crava o numero.
6. Apos materializacao: aciona `/brain-map rebuild`; sugere `/canonize core/offer-design/` quando estabilizado.

## Comandos de exemplo

```
/offer-design recon                      # destila e declara o universo de ofertas
/offer-design run                        # desenha uma oferta por rodada
/offer-design synthesize                 # consolida a arquitetura comercial
/offer-design --framework=value-equation # forca um framework do catalogo
```

## Pre-condicoes

- `core/product-defense/` materializado — a tese honesta, os pilares de prova, o mapa de objecoes e o espaco negativo sao a substancia. **Sem ele, o agente avisa e recomenda `/product-defense`;** prossegue com `--force` usando so o briefing, declarando a degradacao.
- **Recomendado:** `core/brand/04-brand-voice.md` (as fundacoes de copy herdam a voz) e `core/benchmark/` (o preco e o pacote dos concorrentes como evidencia datada).
- `metadata.yaml#active_track` resolvivel.

## Pos-condicoes

- `core/offer-design/_recon.md` (o universo declarado, estavel) + `{offer-id}/` por oferta (rodada datada) + `_synthesis.md`.
- Grafo atualizado via `/brain-map rebuild`.

## O que cada oferta carrega

| Bloco | Conteudo |
|---|---|
| Trabalho a ser feito | o que o comprador contrata este produto para fazer, e o custo de nao fazer |
| Value stack | os componentes da entrega, cada um com o valor que carrega e a prova que o sustenta |
| Frameworks aplicados | quais do catalogo, e **por que estes** para esta oferta |
| Estrutura de preco | ancoragem, tiering, o eixo de escalonamento — **a estrutura e a logica; o numero e do operador** |
| Reversao de risco | garantia, periodo de prova, o que a marca assume para que o comprador nao assuma |
| Bonus e escassez | quando existem, **por que sao verdadeiros** (escassez real tem causa; escassez fabricada reprova o guardrail) |
| Objecoes e respostas | do mapa do product-defense, na estrutura da oferta |
| Naming | como a oferta se chama, na voz da marca |
| Fundacoes de copy | os blocos que a landing, o pricing e os e-mails de campanha materializam |
| Teste etico | o veredito por decisao, com a razao |

## Referencias

- Agente acionado: `agents/briefing/offer-designer.md`.
- Skill de metodo (catalogo de frameworks + guardrail): `skills/offer-design-method/SKILL.md`.
- Substancia: `/product-defense` (primaria), `/brand-voice`, `/benchmark`, `/launch-strategy`.
- Fronteira etica: `core/compliance/` (quando o regime regula pratica comercial) — cross-ref, nunca duplicacao de dono.
- Consumidores: `/content` (e-mails de campanha), `wireframe-extractor` (pricing e landing), `lens-24-positioning`, `lens-09-variability` (tiering e entitlements), `lens-19-cost` (unit economics).
- Schema: `schemas/core/offer-design-artifact-schema.md`. Templates: `templates/core/offer-design-*.md`.

ARGUMENTS: $ARGUMENTS
