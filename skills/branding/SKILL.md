---
name: branding
description: Branding Suite Orchestrator (v1.147.0+) — orquestrador guarda-chuva da suite de Branding, a marca FORA do produto. Le o grafo + core/ e mostra o estado de cada capacidade contra um roster DECLARADO (o denominador), recomenda o proximo comando, ou percorre o DAG parando em cada human-gate. Roteia para /product-defense, /brand, /brand-voice, /brand-direction, /brand-composition, /image-direction, /brand-assets --for=institutional, /brandbook e /offer-design — nunca duplica logica, sempre delega.
argument-hint: "[status | next | run]"
non_user_invocable: false
protocol_skill_role: public_invocable
allowed-tools: [Read, Glob, Grep, Bash]
---

# /branding — Branding Suite Orchestrator

## Contexto

O operador quer orquestrar a **suite de Branding** — a marca **fora** do produto: a identidade e a comunicacao institucional. Esta skill e um **router fino**: le o estado e roteia para as skills das capacidades, nunca duplica a logica delas.

> **A fronteira das tres suites.** `/branding` = a marca fora do produto (story, post, cartaz, brand book). `/uiux` = a marca dentro do produto (paginas, telas, componentes). `/content` = tudo que e escrito. `/design` continua existindo e passa a agregar as tres.

## O roster (o denominador declarado)

Esta e a lista contra a qual o `status` reporta. Ela vive aqui, no `SKILL.md`, e nao num `core/` materializado, porque **o universo de capacidades e do plugin, nao do projeto** — e um denominador que cada projeto pudesse reescrever nao e denominador.

| # | Capacidade | Comando | Artefato | Elegivel quando |
|---|---|---|---|---|
| 1 | Product Defense | `/product-defense` | `core/product-defense/` | sempre |
| 2 | Brand Identity | `/brand` (B0-B4, B4.5, B5) | `core/brand/00..03` + `_verification.md` | sempre |
| 3 | Brand Voice | `/brand-voice` | `core/brand/04-brand-voice.md` | sempre |
| 4 | Brand Art Direction | `/brand-direction` | `core/brand/direction/` | ha comunicacao institucional (o normal) |
| 5 | Composition System | `/brand-composition` | `core/brand/composition/` | a direcao declarou casos de aplicacao |
| 6 | Image Direction | `/image-direction` | `core/brand/image-direction.md` | o projeto usa imagem (gerada ou nao) |
| 7 | Institutional Assets | `/brand-assets --for=institutional` | `core/brand/assets/institutional/` | ha direcao de imagem + demanda declarada |
| 8 | Brandbook | `/brandbook` | `core/brand/brand-book/` | opt-in do operador |
| 9 | Offer Design | `/offer-design` | `core/offer-design/` | o produto e vendido (nem todo e — ferramenta interna nao tem oferta) |

**Contrato de leitura do `status`:** *"N capacidades elegiveis, M materializadas, K `not_applicable` com razao registrada."* `not_applicable` **exige razao** — uma capacidade pulada sem razao e indistinguivel de uma esquecida.

## A ordem (um DAG, nao uma fila)

```
/product-defense
  └─> /brand  (B0 minerar -> B1 bifurcar -> B2 universo -> B3 logo-brief
               -> B4a TYPOGRAPHY LOCK -> B4b PALETTE LOCK -> B4c -> B4.5 ativos -> B5 verificar)
        ├─> /brand-voice ──────────────┐
        │                              ├─> /offer-design        (paralelo a cadeia visual)
        └─> /brand-direction           │
              └─> /brand-composition   │
              └─> /image-direction ────┘
                    └─> /brand-assets --for=institutional
                          └─> /brandbook
```

**As dependencias que sao HARD** (as demais sao recomendacao):
- `/brand-direction` exige `03-brand-decisions.md` com **tipografia e paleta travadas** — sem materia nomeada nao ha direcao, so descricao de sentimento.
- `/brand-composition` exige o **eixo 4** da direcao (a lista de casos).
- `/brandbook render` exige **plano aprovado** + os ativos que as laminas referenciam **aprovados**.

## Instrucoes

Interpretar o argumento:

- **`status`** (default): ler `{brain}/_graph/index.yaml` + `core/` e reportar, por capacidade do roster: ausente | em progresso (com o estagio corrente lido do `stage_progress` do README do tema) | completo pre-canonical | canonizado (`pointed_from_briefing: true`) | `not_applicable` com razao. Mais os **gates pendentes** e o **proximo comando recomendado** com racional. Para `assets`, ler o estado do `_asset-plan.md` (contagem por estado, `approved` como unico pronto); para `brandbook`, o `plan_approved` + a contagem de laminas fixadas.
- **`next`**: resolver o proximo passo do DAG e disparar a skill correspondente (delega — nunca reimplementa). Se completo, informar.
- **`run`**: percorrer o DAG, disparando cada skill em ordem, **parando em CADA human-gate**. Os gates internos de cada capacidade continuam valendo; entre capacidades ha um gate de continuacao. As capacidades paralelas (`/offer-design`) sao oferecidas no ponto em que suas pre-condicoes fecham.

Regras:

- **Delega, nunca duplica.** `/branding` nunca materializa substrato por conta propria.
- **Composicao soft, dependencias HARD respeitadas.** O operador pode rodar fora de ordem; `next`/`run` respeitam as tres dependencias duras acima e recomendam o que falta.
- **Denominador sempre declarado.** O `status` nunca reporta so o que existe: reporta contra o roster.

## Comandos de exemplo

```
/branding status    # estado das 9 capacidades contra o roster + proximo comando
/branding next      # dispara o proximo passo do DAG
/branding run       # percorre tudo, parando em cada human-gate
```

## Pre-condicoes

- Briefing existe e foi minimamente populado.
- `metadata.yaml#active_track` resolvivel.

## Pos-condicoes

- Nenhuma escrita propria (read-only + delegacao).

## Referencias

- **Protocolo canonico das tres suites: `_core/DESIGN_SUITE_PROTOCOL.md`** — a regra de pertencimento por **objeto** (nao por fase, nao por arquivo), os rosters como denominadores declarados, o DAG com as dependencias duras, e a tabela que resolve duplicacao entre suites.
- Skills roteadas: `/product-defense`, `/brand`, `/brand-voice`, `/brand-direction`, `/brand-composition`, `/image-direction`, `/brand-assets`, `/brandbook`, `/offer-design`.
- Suites irmas: `/uiux` (a marca dentro do produto), `/content` (o que e escrito).
- Meta-orquestrador: `/design` (agrega as tres suites).
- Portal: `_core/DESIGN_PORTAL/` (`ART_DIRECTION_CANON`, `composition-archetypes`, `brand-archetypes`, `logo-archetypes`, `imagery-archetypes`).

ARGUMENTS: $ARGUMENTS
