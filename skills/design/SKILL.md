---
name: design
description: Design Group Orchestrator (v1.41.0+) — orquestrador guarda-chuva do grupo transversal de Design (Brand & Front-end). Le o grafo + core/ e mostra o estado da etapa (quais substratos existem, gates pendentes), recomenda o proximo comando, ou percorre a sequencia completa parando em cada human-gate. Roteia para /product-defense, /brand, /wireframes, /art-direction, /brand-assets — nunca duplica logica, sempre delega.
argument-hint: "[status | next | run]"
non_user_invocable: false
protocol_skill_role: public_invocable
allowed-tools: [Read, Glob, Grep, Bash]
---

# /design — Design Group Orchestrator

## Contexto

O operador quer orquestrar o **grupo transversal de Design** (Brand & Front-end) — a sequencia de capacidades que produz, do briefing, a defesa do produto, a identidade de marca, os wireframes e a direcao de arte de front-end, com ativos de imagem opcionais. Esta skill e um **router fino**: ela le o estado e roteia para as skills das capabilities, nunca duplica a logica delas.

A sequencia canonica (recomendada, nao bloqueio duro):

```
briefing (+ core/product-vision/)
  -> /product-defense -> core/product-defense/
  -> /brand           -> core/brand/            (consome product-defense)
  -> /wireframes      -> core/wireframes/       (consome product-vision + product-defense)
  -> /art-direction   -> core/art-direction/    (consome wireframes x brand — pre-condicao HARD)
        ↳ /brand-assets (sub-capacidade: imagens do brand book + slots do site)
```

## Instrucoes

Interpretar o argumento:

- **`status`** (default, sem args): ler `{brain}/_graph/index.yaml` + `core/` e mostrar o estado de cada substrato do grupo:
  - **product-defense / brand / wireframes / art-direction / assets** — cada um: ausente | em progresso (com o estagio/camada corrente lido do `stage_progress`/`layer_progress` no README do tema) | completo pre-canonical | canonizado (`pointed_from_briefing: true`).
  - Gates pendentes por capability.
  - **Recomendar o proximo comando** com racional (ex.: "product-defense completo, brand ausente -> rode `/brand`").
- **`next`**: resolver o proximo passo da sequencia e disparar a skill da capability correspondente (delega — nunca reimplementa). Se a sequencia esta completa, informar.
- **`run`**: percorrer a sequencia completa capability a capability, disparando cada skill em ordem, **parando em CADA human-gate**. Os gates internos de estagio/camada de cada capability continuam valendo (o run nao os pula); entre capabilities ha um gate de continuacao ("product-defense pronto — seguir para /brand?").

Regras:

- **Delega, nunca duplica.** `/design` nunca materializa substrato — ele chama `/product-defense`, `/brand`, `/wireframes`, `/art-direction`, `/brand-assets`.
- **Composicao soft.** A sequencia canonica e recomendacao. O operador pode rodar as capabilities fora de ordem; `/design status` mostra o que falta.
- **Pre-condicoes respeitadas.** `/design next`/`run` respeita as pre-condicoes de cada capability (a art-direction so dispara com wireframes + brand-decisions presentes; senao, recomenda rodar os que faltam primeiro).

## Comandos de exemplo

```
/design status    # estado da etapa + proximo comando recomendado
/design next      # dispara o proximo passo da sequencia
/design run       # percorre tudo, parando em cada human-gate
```

## Pre-condicoes

- Briefing existe e foi minimamente populado.
- `metadata.yaml#active_track` resolvivel.

## Pos-condicoes

- Nenhuma escrita propria (read-only + delegacao). O estado dos substratos e mudado pelas skills das capabilities.

## Estado e reentrada

Cada capability grava seu progresso no `README.md` do seu tema (`stage_progress` para brand, `layer_progress` para art-direction) — e o que `/design status` le. A reentrada de cada capability e por suas proprias flags (`--stage=`, `--page=`, `--layer=`).

## Referencias

- Skills roteadas: `/product-defense`, `/brand`, `/wireframes`, `/art-direction`, `/brand-assets`.
- Skill de status global do projeto: `/status` (que inclui uma linha resumo do Design Group na fase briefing).
- Skill de canonizacao: `skills/canonize/SKILL.md`.

ARGUMENTS: $ARGUMENTS
