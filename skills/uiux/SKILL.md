---
name: uiux
description: UIUX Suite Orchestrator (v1.148.0+) — orquestrador guarda-chuva da suite de UI/UX, a marca DENTRO do produto. Le o grafo + core/ e mostra o estado de cada capacidade contra um roster DECLARADO (o denominador), recomenda o proximo comando, ou percorre o DAG parando em cada human-gate. Roteia para /ui-libraries, /wireframes, /interaction-inventory, /art-direction (com a camada L0-bis de direcao de experiencia e craft), /design consolidate e /brand-assets — nunca duplica logica, sempre delega.
argument-hint: "[status | next | run]"
non_user_invocable: false
protocol_skill_role: public_invocable
allowed-tools: [Read, Glob, Grep, Bash]
---

# /uiux — UIUX Suite Orchestrator

## Contexto

O operador quer orquestrar a **suite de UI/UX** — a marca **dentro** do produto: as superficies que respondem ao usuario. Esta skill e um **router fino**: le o estado e roteia, nunca duplica a logica das capacidades.

> **A fronteira das tres suites.** `/branding` = a marca fora do produto (peca estatica). `/uiux` = a marca dentro dele (superficie que responde: navegacao, estado, tempo, toque). `/content` = tudo que e escrito. `/design` agrega as tres.

## O roster (o denominador declarado)

| # | Capacidade | Comando | Artefato | Elegivel quando |
|---|---|---|---|---|
| 1 | UI Library Discovery | `/ui-libraries` | `core/ui-libraries/` | ha superficie de front-end **e** o Stack Gate ainda nao fechou |
| 2 | Wireframes | `/wireframes` | `core/wireframes/` | sempre (produto com front-end) |
| 3 | Interaction Inventory | `/interaction-inventory` | `core/interaction-inventory/` | sempre (produto com front-end) |
| 4 | Experience Direction | `/art-direction` (L0-bis + L0..L4) | `core/art-direction/` | ha wireframes + marca decidida |
| 5 | Motion Direction | `/art-direction --layer=L3` | `_motion-language.md` | idem |
| 6 | UI Design System | `/design consolidate` | `core/design-system/` (derivado) | art-direction fechada (L4) |
| 7 | UI Assets | `/brand-assets --for=<page>\|collection` | `core/art-direction/assets/` | `image_mode: generated` + demanda declarada |

**Contrato de leitura do `status`:** *"N capacidades elegiveis, M materializadas, K `not_applicable` com razao registrada."* `not_applicable` **exige razao**.

## A ordem

```
/ui-libraries        (qualquer momento ANTES do Stack Gate — depois vira auditoria)
        │
/wireframes ─────────┬──> /interaction-inventory
                     │             │
                     └──> /art-direction
                            L0-bis  _experience-direction.md + _craft-standards.md   (uma vez por projeto)
                            L0      paradigma/shell por pagina + os dois dials
                            L1      arco   L2 direcao milimetrica + tokens
                            L3      motion (consome MOTION_VOCABULARY)
                            L4      adaptacao responsiva multi-tier
                                     └──> /brand-assets --for=<page>
                                     └──> /design consolidate
```

**As dependencias HARD** (herdadas, nao inventadas aqui): `/art-direction` exige `core/wireframes/` **e** `core/brand/03-brand-decisions.md`. O `/interaction-inventory` roda **antes da modelagem** — o valor esta em entregar o denominador a Lente 5, nao em auditar depois.

## A camada L0-bis (v1.148.0+) — o que muda no `/art-direction`

Antes do L0 (que decide paradigma **por pagina**), o `/art-direction` passa a materializar **uma vez por projeto** dois documentos transversais:

- **`_experience-direction.md`** — a direcao geral de UI/UX escrita nos **doze eixos** do `ART_DIRECTION_CANON` §5: hierarquia e composicao de tela, disciplina tipografica em interface, materiais e profundidade, **doutrina de estados**, **estrategia de responsividade**, iconografia, postura de tema, **gramatica de formularios**, direcao de visualizacao de dados (gated), postura de acessibilidade, feedback e wayfinding, e intencao de som e haptica (opcional).
- **`_craft-standards.md`** — a especializacao do `INTERFACE_CRAFT_CANON` para este produto: o que ele faz em cada item da baseline, e a **razao quando diverge**. *Divergir e legitimo; divergir em silencio nao e.*

> **Por que uma camada nova em vez de mais uma secao no L2.** As decisoes acima valem para **o produto inteiro** e nao mudam de pagina para pagina — a postura de foco, a gramatica de formulario, a estrategia de responsividade. Escreve-las por pagina produziria repeticao que diverge; nao escreve-las produzia o que o plugin tinha antes: cada page doc inventando a sua.

## Instrucoes

Interpretar o argumento:

- **`status`** (default): ler `{brain}/_graph/index.yaml` + `core/` e reportar, por capacidade do roster: ausente | em progresso (com a camada corrente do `layer_progress`) | completo pre-canonical | canonizado | `not_applicable` com razao. Mais os gates pendentes e o **proximo comando recomendado**. Para `assets`, ler o `_image-demand.md` (contagem por estado; `approved` e o unico pronto; imagem e video contados **separadamente**, porque video carrega duas aprovacoes). Para `art-direction`, reportar **se a L0-bis existe** — sem ela, o L2 esta decidindo por pagina o que deveria ser transversal.
- **`next`**: resolver o proximo passo do DAG e disparar a skill correspondente.
- **`run`**: percorrer o DAG parando em CADA human-gate. `/ui-libraries` e oferecido cedo, com o aviso de que ele perde valor depois do Stack Gate.

Regras:

- **Delega, nunca duplica.**
- **Denominador sempre declarado.** O `status` reporta contra o roster, nunca so o que existe.
- **Dependencias HARD respeitadas.**

## Comandos de exemplo

```
/uiux status    # estado das 7 capacidades contra o roster + proximo comando
/uiux next      # dispara o proximo passo do DAG
/uiux run       # percorre tudo, parando em cada human-gate
```

## Pre-condicoes

- Briefing existe; produto tem superficie de front-end.
- `metadata.yaml#active_track` resolvivel.

## Pos-condicoes

- Nenhuma escrita propria (read-only + delegacao).

## Referencias

- **Protocolo canonico das tres suites: `_core/DESIGN_SUITE_PROTOCOL.md`** — a regra de pertencimento por **objeto** (nao por fase, nao por arquivo), os rosters como denominadores declarados, o DAG com as dependencias duras, e a tabela que resolve duplicacao entre suites.
- Skills roteadas: `/ui-libraries`, `/wireframes`, `/interaction-inventory`, `/art-direction`, `/design consolidate`, `/brand-assets`.
- Suites irmas: `/branding` (a marca fora do produto), `/content` (o que e escrito).
- Meta-orquestrador: `/design`.
- Portal: `_core/DESIGN_PORTAL/core/{ART_DIRECTION_CANON,MOTION_VOCABULARY,INTERFACE_CRAFT_CANON}.md` + `page-paradigms/`, `interface-archetypes/`, `motion-archetypes/`, `imagery-archetypes/`.

ARGUMENTS: $ARGUMENTS
