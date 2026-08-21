---
name: ui-libraries
description: UI Library Discovery (v1.148.0+) — destila as necessidades de interacao do projeto (intents dos wireframes + entrelinhas do briefing/product-vision) e pesquisa candidatas reais na web, produzindo por alvo uma shortlist com trade-offs, maturidade verificada, postura de acessibilidade e peso. Materializa core/ui-libraries/ com _stack-signals.md NAO-VINCULANTE — o Stack Gate consome via experience-stack-protocol e o ADR continua sendo dele. Doutrina anti-bloat: built-in do component library primeiro; lib dedicada so com necessidade de experiencia declarada. Aciona ui-librarian (WebSearch/WebFetch).
argument-hint: "[recon | run | --feature=<slug> | refresh]"
non_user_invocable: false
protocol_skill_role: public_invocable
allowed-tools: [Read, Write, Edit, Glob, Grep, Bash]
---

# /ui-libraries — UI Library Discovery

## Contexto

O operador quer descobrir **quais bibliotecas de interacao** o produto exige — o arrastar-soltar, o canvas de nos, a grade densa, o editor rico, a paleta de comandos, a virtualizacao, os graficos, o calendario, o upload, os avisos temporarios. Materializacao vai para `core/ui-libraries/`.

> **Por que isso existe como capacidade propria, e nao dentro do Stack Gate.** O `experience-stack-protocol` (v1.52.0) ja define o inventario de recursos de interacao e a doutrina anti-bloat, e o Stack Gate ja congela a escolha como ADR. O que faltava era a **pesquisa**: o gate decidia com o repertorio que o agente tinha na cabeca, no meio de uma sessao de decisao, sobre um mercado que muda mais rapido que qualquer treino. Esta capacidade separa **investigar** de **decidir** — o mesmo movimento que o `/stack-strategy` fez para a stack e o `/benchmark` para o mercado.

**O artefato e `non_binding_upstream` e isso e estrutural.** Ele produz `_stack-signals.md`: uma shortlist com evidencia datada. O **ADR continua sendo do Stack Gate**. Um dossie que congelasse a decisao roubaria do gate a autoridade que e dele.

## Instrucoes

1. Acionar o agente `ui-librarian`.
2. Interpretar argumentos:
   - **`recon`**: destila as necessidades de interacao — cruza os `intencao-estrutural` declarados nos wireframes com as entrelinhas do briefing e do `core/product-vision/`, usando o inventario do `experience-stack-protocol` como moldura — e **para** no gate com o universo declarado.
   - **`run`**: investiga um recurso por rodada, com pesquisa web real, produzindo a shortlist com trade-offs.
   - **`--feature=<slug>`**: investiga apenas um recurso.
   - **`refresh`**: re-le e diffa; **re-verifica a maturidade** das candidatas ja listadas (manutencao envelhece).
3. O agente le `ui-libraries-method` + `experience-stack-protocol` (o inventario canonico de recursos e a doutrina anti-bloat) na integra.
4. **Pesquisa web e imprescindivel, e a ausencia dela e declaravel.** Toda afirmacao sobre uma biblioteca carrega `source_url` + `observed_at` — porque **manutencao, peso e postura de acessibilidade envelhecem**. Um dossie sem fonte nao e um dossie ruim: e um dossie que nao existe.
5. **Built-in primeiro (doutrina anti-bloat, herdada).** O default de todo recurso e o que o component library escolhido ja entrega. Biblioteca dedicada so quando o inventario declara uma **necessidade de experiencia** que o built-in nao cobre — e a necessidade e citada.
6. Apos materializacao: aciona `/brain-map rebuild`; sugere `/canonize core/ui-libraries/` quando estabilizado.

## Comandos de exemplo

```
/ui-libraries recon              # destila as necessidades e declara o universo
/ui-libraries run                # investiga um recurso por rodada, com pesquisa real
/ui-libraries --feature=data-grid
/ui-libraries refresh            # re-verifica maturidade das candidatas ja listadas
```

## Pre-condicoes

- **Recomendado:** `core/wireframes/` materializado — os `intencao-estrutural` sao o sinal mais direto. Sem eles, o agente destila so das entrelinhas do briefing e avisa que o sinal e mais fraco.
- **Roda ANTES do Stack Gate.** Depois dele, a decisao ja esta congelada e o dossie vira auditoria em vez de insumo.
- `metadata.yaml#active_track` resolvivel.

## Pos-condicoes

- `core/ui-libraries/_recon.md` (o universo declarado, estavel) + `{feature}/` por recurso (rodada datada) + `_stack-signals.md` (a consolidacao **nao-vinculante**).
- Grafo atualizado via `/brain-map rebuild`.

## O que cada dossie de recurso carrega

| Bloco | Conteudo |
|---|---|
| A necessidade | qual sinal do projeto exige este recurso — o `intencao-estrutural` ou o trecho do briefing |
| Built-in cobre? | o que o component library candidato ja entrega, e **por que nao basta** (quando nao basta) |
| Candidatas | 2 a 3, cada uma com fonte datada |
| Maturidade | ultima release, cadencia, tamanho da comunidade, sinais de manutencao ativa |
| Acessibilidade | postura declarada pela biblioteca e o que ela de fato entrega (navegacao por teclado, semantica, foco) |
| Peso | ordem de grandeza do impacto no pacote, e se ha carga sob demanda |
| Trade-off | capacidade vs peso vs curva de aprendizado vs aprisionamento |
| Combinacao | quando a experiencia exige duas juntas (grade densa + virtualizacao), e por que |
| Recomendacao | uma, com o racional — nunca um menu |

## Fronteira

| Capacidade | Responde |
|---|---|
| **`/ui-libraries`** | **quais bibliotecas existem, quao maduras sao, e qual serve** |
| `experience-stack-protocol` | o inventario canonico de recursos + a doutrina anti-bloat (a **moldura** que esta skill usa) |
| Stack Gate (Lente 7, Fase 2) | **congela** a escolha como ADR |
| `impl-frontend` | le o ADR e resolve os literais de API em runtime |

## Referencias

- Agente acionado: `agents/briefing/ui-librarian.md`.
- Skill de metodo: `skills/ui-libraries-method/SKILL.md`.
- Moldura canonica: `skills/experience-stack-protocol/SKILL.md` (o inventario de recursos + anti-bloat).
- Consumidor primario: `agents/modeling/gate-stack/stack-gate.md` (Fase 2 da Lente 7).
- Schema: `schemas/core/ui-libraries-artifact-schema.md`. Templates: `templates/core/ui-libraries-*.md`.

ARGUMENTS: $ARGUMENTS
