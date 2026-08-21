---
name: brandbook
description: Brandbook (v1.147.0+) — o brand book IMAGETICO em duas fases. Fase 1 escreve o plano completo (estrategia + TODAS as laminas por escrito: conteudo, asset referenciado, caso de composicao, tratamento tipografico) sob human-gate. Fase 2 gera cada lamina como IMAGEM, compondo o conteudo da lamina com a direcao de arte institucional, o sistema de composicao, a tipografia e a paleta travadas, usando o asset aprovado como input-reference. QA com vision por lamina e gate do operador. Substitui o B6 textual por uma pipeline de producao. Aciona brand-asset-producer em modo brandbook.
argument-hint: "[plan | render | --plate=<NN> | refresh]"
non_user_invocable: false
protocol_skill_role: public_invocable
allowed-tools: [Read, Write, Edit, Glob, Grep, Bash]
---

# /brandbook — Brandbook

## Contexto

O operador quer o **brand book** — a apresentacao da marca. Materializacao vai para `core/brand/brand-book/`.

Ate a v1.146.0 o B6 do `brand-method` produzia **capitulos em markdown** referenciando os ativos. Isso e um indice, nao um brand book: um brand book e um artefato **visual**, cuja qualidade e a prova de que a marca funciona. Um brand book em markdown prova o contrario.

Esta capacidade o produz como **sequencia de laminas imageticas**, em duas fases com um gate estruturante entre elas.

> **Por que duas fases, e por que o gate entre elas e o que faz a capacidade funcionar.** Gerar laminas uma a uma, decidindo o conteudo na hora, produz um livro sem arco — cada lamina certa, a sequencia sem argumento. E cada correcao de rumo custa uma geracao paga. A Fase 1 escreve **o livro inteiro por escrito** e o submete ao operador; a Fase 2 apenas executa o que foi aprovado.

## Instrucoes

1. Acionar o agente `brand-asset-producer` em **modo brandbook**.
2. Interpretar argumentos:
   - **`plan`**: Fase 1 — escreve `00-plan.md` (estrategia + todas as laminas por escrito) e **para** no gate.
   - **`render`**: Fase 2 — gera as laminas do plano aprovado, uma a uma, com QA e gate.
   - **`--plate=<NN>`**: regera uma lamina especifica (passa a versao atual como `--input-references`).
   - **`refresh`**: re-le as fontes e diffa o plano; nunca destroi customizacao humana.
   - Sem argumento: `plan` se nao ha plano; `render` se ha plano aprovado.
3. **Fase 1 — o plano.** Para cada lamina: numero e papel na sequencia, **conteudo textual** (na voz da marca), **asset referenciado** (o slug de `assets/institutional/`, quando a lamina usa imagem), **caso de composicao** (o slug de `composition/cases/`), **tratamento tipografico**, e o **resultado inegociavel**. Mais o **arco do livro** — o que cada bloco de laminas prova.
4. **Gate de plano (bloqueante):** o operador aprova o plano inteiro antes de qualquer geracao. `render` recusa rodar sem plano aprovado.
5. **Fase 2 — as laminas.** Por lamina: montar o prompt de composicao (conteudo × direcao institucional × caso de composicao × tipografia travada × paleta travada), passar o **asset aprovado como `--input-references`** quando a lamina o usa, invocar `hooks/generate_image.py`, avaliar com **vision** contra o resultado inegociavel da lamina (max 3 tentativas), e capturar a **aprovacao do operador**.
6. **Passada de harmonia final:** lidas todas as laminas juntas, o conjunto se reconhece como um livro so? Outliers voltam ao loop.
7. Apos materializacao: aciona `/brain-map rebuild`.

## Comandos de exemplo

```
/brandbook plan             # escreve o livro inteiro por escrito e para no gate
/brandbook render           # gera as laminas do plano aprovado
/brandbook --plate=03       # regera a lamina 3 usando a atual como referencia
```

## Pre-condicoes (HARD para `render`)

- `core/brand/03-brand-decisions.md` com tipografia e paleta travadas.
- `core/brand/direction/00-brand-art-direction.md` (a direcao institucional).
- `core/brand/composition/` (a gramatica + os casos que as laminas invocam).
- Para laminas com imagem: os ativos correspondentes **aprovados** em `core/brand/assets/institutional/` (ver `/brand-assets --for=institutional`).
- **Plano aprovado** (`00-plan.md` com `plan_approved: true`).
- Chave rotacionavel do OpenRouter fornecida **em conversa** (ambiente ou `--key-file` 0600), nunca persistida.

## Pos-condicoes

- `core/brand/brand-book/00-plan.md` (o plano, `brand_doc_kind: brandbook_plan`).
- `core/brand/brand-book/plates/plate-NN.md` (a spec de cada lamina) + `plates/plate-NN.{webp|png}` (a lamina).
- Sidecar de proveniencia por lamina (prompt verbatim, modelo, params, veredito de QA, `plate_ref`).
- Grafo atualizado via `/brain-map rebuild`.

## A sequencia canonica de um brand book (ponto de partida, nao camisa de forca)

| Bloco | Laminas tipicas |
|---|---|
| Abertura | capa; a big idea em uma frase |
| A marca | o que ela e; a quem serve; a postura |
| Identidade | a assinatura e suas variantes; area de protecao; escala minima; usos proibidos |
| Sistema | paleta com papeis; tipografia com a escala; o grid |
| Universo | direcao de imagem; o mundo imagetico em pecas |
| Voz | como a marca fala; pares certo/errado |
| Aplicacoes | uma lamina por caso de composicao relevante |
| Fecho | contato; a marca em uma imagem final |

O plano ajusta esta sequencia ao projeto — um produto sem superficie institucional nao carrega laminas de panfleto.

## Referencias

- Agente acionado: `agents/briefing/brand-asset-producer.md` (**modo brandbook**).
- Skill de metodo: `skills/brandbook-method/SKILL.md`; prompt-craft: `skills/image-prompt-craft/SKILL.md` (secao de **prompt de composicao de lamina**).
- Script gerador: `hooks/generate_image.py`.
- Fontes obrigatorias: `/brand-direction`, `/brand-composition`, `/brand` (B4a/B4b), `/brand-voice`, `/brand-assets --for=institutional`.
- Schema: `schemas/core/brand-artifact-schema.md`. Templates: `templates/core/brandbook-{plan,plate}.md`.

ARGUMENTS: $ARGUMENTS
