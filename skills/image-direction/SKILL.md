---
name: image-direction
description: Image Direction (v1.147.0+) — a direcao de imagem operacional da marca: sujeitos e assuntos, enquadramento e angulos, luz, textura e grao, atmosfera e emocao, tratamento de pessoas, vies do mundo de cor, espaco negativo planejado para tipografia, e grading. Escrita nos nove eixos que o image-prompt-craft consome, mais as variacoes por colecao. E o que faz toda imagem gerada pertencer ao mesmo universo, em vez de cada geracao inventar o seu. Materializa core/brand/image-direction.md. Aciona brand-art-director.
argument-hint: "[enrich | --collection=<slug> | refresh]"
non_user_invocable: false
protocol_skill_role: public_invocable
allowed-tools: [Read, Write, Edit, Glob, Grep, Bash]
---

# /image-direction — Image Direction

## Contexto

O operador quer a **direcao de imagem** da marca — o documento que descreve como sao as imagens deste universo: os assuntos, os angulos, a luz, a textura, a atmosfera, o que aparece e o que nunca aparece. Materializacao vai para `core/brand/image-direction.md`.

O `01-brand-universe.md` (B2) ja declara um **conceito imagetico** — o mundo de imagem que a marca habita, em nivel conceitual. Este documento o **operacionaliza**: ele e escrito nos mesmos nove eixos que o `image-prompt-craft` usa para redigir prompts, de modo que a distancia entre "o que a marca decidiu" e "o que o prompt diz" seja **zero**.

> **Por que isso importa mais do que parece.** Sem este documento, cada geracao de imagem reconstroi a direcao a partir do conceito, e reconstrucoes divergem. O resultado medido dessa divergencia e uma colecao em que cada peca esta certa e o conjunto esta errado — imagens que nao se reconhecem como parentes. A passada de harmonia do `brand-asset-producer` detecta isso **depois** de gerar (e de pagar); este documento o previne **antes**.

## Instrucoes

1. Acionar o agente `brand-art-director` em modo direcao de imagem.
2. Interpretar argumentos:
   - **`enrich`** (default): os nove eixos + as variacoes por colecao.
   - **`--collection=<slug>`**: acrescenta ou revisa a variacao de uma colecao especifica (institucional, editorial, produto, retrato, textura de fundo).
   - **`refresh`**: re-le e diffa idempotentemente.
3. O agente le `image-direction-method` + a lente imagetica **ja casada no B2** (aprofunda, nunca re-casa) + `01-brand-universe.md` + `03-brand-decisions.md` (o mundo de cor travado).
4. **Escrever nos nove eixos do `image-prompt-craft`** — composicao e enquadramento, luz, textura e materia, geografia da imagem, mood e atmosfera, mundo de cor, tratamento, diretivas negativas, clausulas de consistencia de serie. A correspondencia e literal e deliberada.
5. **Espaco negativo planejado.** Todo eixo de composicao declara **onde a imagem deixa area de baixa complexidade para receber tipografia** — e a decisao que faz a composicao institucional funcionar sem caixa opaca por cima.
6. Apos materializacao: aciona `/brain-map rebuild`; sugere `/brand-assets --for=institutional`.

## Comandos de exemplo

```
/image-direction enrich                    # os nove eixos + variacoes por colecao
/image-direction --collection=editorial    # so a variacao editorial
/image-direction refresh                   # re-leitura idempotente com diff
```

## Pre-condicoes

- `core/brand/01-brand-universe.md` existe (o conceito imagetico e o tratamento fotografico sao a substancia).
- `core/brand/03-brand-decisions.md` com a **paleta travada** (o vies do mundo de cor deriva dela).
- **Recomendado:** `core/brand/direction/00-brand-art-direction.md` — o eixo 5 (imagem-tipografia) informa onde o espaco negativo precisa estar.

## Pos-condicoes

- `core/brand/image-direction.md` materializado (`brand_doc_kind: image_direction`).
- Grafo atualizado via `/brain-map rebuild`.

## Os nove eixos (correspondencia literal com o `image-prompt-craft`)

| # | Eixo | O que a direcao declara |
|---|---|---|
| 1 | Composicao e enquadramento | angulos preferidos, cortes, profundidade de campo, **onde fica o espaco negativo para tipo** |
| 2 | Luz | qualidade (dura/suave), direcao, temperatura, comportamento das sombras |
| 3 | Textura e materia | superficie, grao, o carater (digital limpo vs analogico) |
| 4 | Geografia da imagem | espaco, escala, ambiente, a relacao entre elementos |
| 5 | Mood e atmosfera | o sentimento que a imagem carrega |
| 6 | Mundo de cor | o vies cromatico, derivado da paleta travada |
| 7 | Tratamento | grading, acabamento, coerencia com o conceito imagetico |
| 8 | Diretivas negativas | o que **nunca** aparece (assunto, estetica, cliche) |
| 9 | Consistencia de serie | o que faz duas imagens deste universo se reconhecerem como parentes |

Mais: **tratamento de pessoas** (quando o produto as mostra — enquadramento, direcao de olhar, diversidade como decisao declarada, o que evita o cliche de banco de imagem) e as **variacoes por colecao**.

## Referencias

- Agente acionado: `agents/briefing/brand-art-director.md` (modo direcao de imagem).
- Skill de metodo: `skills/image-direction-method/SKILL.md`.
- Consumidor primario: `skills/image-prompt-craft/SKILL.md` (a substancia dos prompts) via `brand-asset-producer`.
- Portal: `_core/DESIGN_PORTAL/imagery-archetypes/` (a lente ja casada no B2).
- Schema: `schemas/core/brand-artifact-schema.md`. Template: `templates/core/brand-image-direction.md`.

ARGUMENTS: $ARGUMENTS
