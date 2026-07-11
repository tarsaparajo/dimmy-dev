# Wireframes — {project_name}

> **Materializado por:** `wireframe-extractor` ({list_only_mode | enrich_mode}).
> **Skill protocolar canonica fonte:** `wireframe-method`.
> **Briefing fonte:** v{briefing_version}.
> **Estado:** pre-canonical (`pointed_from_briefing: false`).
> **Data:** {timestamp}.

## Proposito

Esta pasta materializa os **wireframes esqueleticos** das paginas/telas do produto — extraidos do briefing, do Product Vision e do Product Defense. Cada pagina e um arquivo; cada arquivo descreve as secoes e seu CONTEUDO (headline, corpo, midia, cards, CTA) com ZERO estetica. E o esqueleto que a art-direction veste.

O wireframe e deliberadamente cego a design: nada de cor, fonte, animacao, layout visual. So O QUE cada secao entrega. A art-direction (`core/art-direction/`) espelha 1:1 estas paginas e adiciona a direcao.

## Mapa de paginas

{Cliente unico: lista flat. Multi-cliente: agrupado por client.}

| Pagina (page_id) | Tipo | Cliente |
|---|---|---|
| ... | ... | ... |

## Modelo de navegacao

{Como as paginas se ligam — o grafo de navegacao do produto.}

## Consumo downstream

- **`/art-direction`** espelha estas paginas (mesmos page_id) e as dirige (pre-condicao HARD).
- **Modelagem:** quando canonizado, `lens-06-ui-macro`, `lens-31-surfaces`, `lens-05-experience`.

## Proximo passo

Quando o inventario estabilizar, siga para `/art-direction` (que exige estes wireframes) e/ou rode `/canonize core/wireframes/`.
