---
name: wireframes
description: Wireframe Extraction (v1.41.0+) — extrai do briefing (+ product-vision + product-defense) as paginas/telas do produto, um arquivo por pagina, secoes com conteudo puro e ZERO estetica. Gate no inventario de paginas. Semeia o namespace de element keys para a art-direction. (v1.49.0+) Cego a ESTETICA, nao a ESTRUTURA — cada secao pode declarar `intencao-estrutural` (enum fechado) e `componentizacao` como hints NAO-VINCULANTES que as Lentes 6 e 7 formalizam, validam ou substituem com justificativa. Materializa core/wireframes/. Aciona wireframe-extractor. Sugere seguir para /art-direction e/ou /canonize core/wireframes/.
argument-hint: "[enrich | --client=<id> | refresh]"
non_user_invocable: false
protocol_skill_role: public_invocable
allowed-tools: [Read, Write, Edit, Glob, Grep, Bash]
---

# /wireframes — Wireframe Extraction

## Contexto

O operador quer extrair os **wireframes esqueleticos** das paginas e telas do produto — o esqueleto de conteudo que a art-direction depois veste. Materializacao vai para `core/wireframes/` (um arquivo por pagina). Quando estabilizado, pode ser canonizado via `/canonize core/wireframes/`.

O texto do wireframe (headline/corpo/cta) e **texto real na linguagem primaria** do produto (Nivel 3), materializando o phrasebook do product-defense — e objeto adaptavel downstream pelo art-director. Telas de interface (dashboard/app/auth) sao decupadas por regiao de shell.

O wireframe e deliberadamente **cego a ESTETICA, nao a ESTRUTURA** (v1.49.0+): descreve O QUE cada secao entrega (headline, corpo, midia, cards, CTA) e, opcionalmente, COMO ela se comporta (`intencao-estrutural` num enum fechado + `componentizacao`), nunca COMO ela se ve. Esses slots estruturais sao **hints nao-vinculantes** — o wireframe declara intencao estrutural; a Lente 6 (UI Macro) e a Lente 7 (Components) formalizam, validam ou substituem com justificativa registrada. O nome de cada secao semeia o namespace de element keys que a art-direction herda.

## Instrucoes

1. Acionar o agente `wireframe-extractor`.
2. Interpretar argumentos:
   - **`enrich`** (default): inventaria as paginas (gate na lista) e detalha cada uma com conteudo puro.
   - **`--client=<id>`**: extrai apenas as paginas de um cliente (superficie) especifico.
   - **`refresh`**: re-le e diffa idempotentemente; nunca destroi customizacao humana.
3. O agente sempre le a skill protocolar `wireframe-method`; le briefing + `core/product-vision/` + `core/product-defense/` + `metadata.applications.frontend.clients`; faz o gate no inventario de paginas antes de detalhar; roda o sweep estetico (bloqueante) que rejeita qualquer vocabulario de design.
4. Apos materializacao: aciona `/brain-map rebuild`; sugere seguir para `/art-direction` (que exige estes wireframes) e/ou `/canonize core/wireframes/`.

## Comandos de exemplo

```
/wireframes enrich          # inventario com gate + detalhe de cada pagina
/wireframes --client=web    # apenas as paginas do cliente web
/wireframes refresh         # re-leitura idempotente com diff
```

## Pre-condicoes

- Briefing existe e descreve paginas/superficies (ou `core/product-vision/` as descreve).
- **Recomendado rodar APOS `/product-defense`** — as headlines apontam para o phrasebook.
- `metadata.yaml#active_track` resolvivel.

## Pos-condicoes

- Pasta `{repo-root}/core/wireframes/` materializada: `README.md` (mapa de paginas + navegacao) + `{page}.md` por pagina (ou `{client}/{page}.md` multi-cliente).
- Grafo materializado atualizado via `/brain-map rebuild`.

## Posicao no pipeline (grupo de Design)

```
/product-defense -> /brand -> /wireframes -> /art-direction (↳ /brand-assets)
```

`/art-direction` EXIGE `core/wireframes/` (pre-condicao HARD). Posicao no grupo: **soft**, mas hard como dependencia da art-direction.

## Referencias

- Agente acionado: `agents/briefing/wireframe-extractor.md`.
- Skill de metodo: `skills/wireframe-method/SKILL.md`.
- Skill de canonizacao: `skills/canonize/SKILL.md`.
- Lentes consumidoras: Lente 6 (UI Macro), 31 (Surfaces), 5 (Experience).

ARGUMENTS: $ARGUMENTS
