---
name: brand-composition
description: Composition System (v1.147.0+) — o sistema de composicao institucional da marca: a gramatica (grid, margens, escala tipografica por formato, colocacao da assinatura, regras imagem+tipo) mais um documento POR CASO de aplicacao (story, post, carrossel, cartaz, panfleto, lamina, capa, banner, cabecalho de e-mail). O proposito e operacional e declarado — direction + composition + tipografia + paleta entregues juntos produzem qualquer peca diagramada no universo da marca, inclusive por um modelo externo. Consome composition-archetypes. Materializa core/brand/composition/. Aciona brand-art-director.
argument-hint: "[enrich | --case=<slug> | refresh]"
non_user_invocable: false
protocol_skill_role: public_invocable
allowed-tools: [Read, Write, Edit, Glob, Grep, Bash]
---

# /brand-composition — Composition System

## Contexto

O operador quer o **sistema de composicao institucional** — a gramatica que, aplicada sobre a direcao de arte, produz cada peca concreta. Materializacao vai para `core/brand/composition/`.

**O proposito e operacional, e ele governa a forma do artefato.** A entrega existe para que este conjunto de documentos — a **direcao de arte institucional**, este **sistema de composicao**, a **tipografia travada** e a **paleta travada** — seja entregue de uma vez, junto com um texto e (quando houver) uma imagem aprovada, a um designer **ou a um modelo**, e o resultado saia diagramado no universo da marca. Isso impoe duas exigencias que um manual comum nao tem:

1. **Auto-suficiencia por caso.** Cada caso de aplicacao e um documento que se le sozinho. Quem vai produzir um story nao deveria ter de reconstruir o sistema a partir de sete arquivos.
2. **Especificidade executavel.** Grid em colunas e calha declarados, margens em unidade do sistema, escala tipografica **por formato** (a mesma marca em 9:16 e em 16:9 nao usa a mesma escala), posicao da assinatura, e o comportamento quando o texto e mais longo que o previsto.

> **Fronteira com o `/brand-direction`.** A direcao declara **quais** casos existem e **por que** (eixo 4). Esta capacidade detalha **como** cada um se compoe. A direcao da os principios; a composicao da a geometria.

## Instrucoes

1. Acionar o agente `brand-art-director` em modo composicao.
2. Interpretar argumentos:
   - **`enrich`** (default): escreve a gramatica (`00-grammar.md`) e depois um doc por caso declarado no eixo 4 da direcao, com gate por caso.
   - **`--case=<slug>`**: opera apenas um caso (`story`, `post-square`, `carousel`, `poster`, `flyer`, `slide`, `cover`, `banner`, `email-header`, ou um slug proprio do projeto).
   - **`refresh`**: re-le e diffa idempotentemente.
3. O agente le `brand-composition-method` + `composition-archetypes/_index.md` (casa **<= 3 por caso**, carrega so os casados) + `LENS_APPLICATION_PROTOCOL.md`.
4. **Os casos vem do eixo 4 da direcao, nunca de uma lista generica.** Um caso que a direcao nao declarou nao e escrito aqui — caso inventado por simetria e caso que ninguem usa e que envelhece sem ninguem notar.
5. **A escala tipografica e por formato.** A mesma marca num story vertical e numa lamina 16:9 nao usa os mesmos tamanhos; declarar uma escala unica e a falha mais comum e a que mais rapidamente entrega pecas erradas.
6. Apos materializacao: aciona `/brain-map rebuild`; sugere seguir para `/image-direction` (se ainda nao feita) ou `/brand-assets --for=institutional`.

## Comandos de exemplo

```
/brand-composition enrich          # gramatica + todos os casos declarados
/brand-composition --case=story    # so o caso de story vertical
/brand-composition refresh         # re-leitura idempotente com diff
```

## Pre-condicoes (HARD)

- `core/brand/direction/00-brand-art-direction.md` DEVE existir, com o **eixo 4 (casos de aplicacao)** preenchido — ele e a lista de casos a detalhar.
- `core/brand/03-brand-decisions.md` com tipografia e paleta travadas.
- Sem eles, o agente para com erro legivel apontando `/brand-direction`.

## Pos-condicoes

- `core/brand/composition/00-grammar.md` (a gramatica transversal) + `composition/cases/{case}.md` por caso declarado.
- Grafo atualizado via `/brain-map rebuild`.

## O que cada documento de caso carrega

| Bloco | Conteudo |
|---|---|
| Proporcao e area segura | o formato, e a margem que nenhum elemento cruza (incluindo as areas que a plataforma cobre) |
| Grid | colunas, calha, e a unidade de ritmo vertical — em fracao do formato, nunca em pixels |
| Escala tipografica **deste formato** | os tamanhos e pesos, derivados da familia travada, **especificos deste caso** |
| Colocacao da assinatura | posicao fixa, escala, variante, area de protecao |
| Gramatica casada | qual(is) arquetipo(s) de composicao governa(m) este caso, e a dominante |
| Comportamento do texto | o que acontece quando o texto e mais curto/longo que o previsto |
| Comportamento da imagem | recorte, ponto focal, tratamento para receber tipo |
| Degradacao | monocromatico, baixa resolucao, sem imagem disponivel |
| Resultado inegociavel | a frase que declara o que quem executa DEVE reproduzir |
| Exemplo descrito | uma peca concreta narrada elemento a elemento (nao um mockup — uma descricao executavel) |

## Referencias

- Agente acionado: `agents/briefing/brand-art-director.md` (modo composicao).
- Skill de metodo: `skills/brand-composition-method/SKILL.md`.
- Portal: `_core/DESIGN_PORTAL/composition-archetypes/` (6 lentes) + `core/ART_DIRECTION_CANON.md`.
- Capacidade anterior: `/brand-direction` (declara os casos). Seguinte: `/image-direction`, `/brand-assets --for=institutional`, `/brandbook`.
- Schema: `schemas/core/brand-artifact-schema.md`. Templates: `templates/core/brand-composition-{grammar,case}.md`.

ARGUMENTS: $ARGUMENTS
