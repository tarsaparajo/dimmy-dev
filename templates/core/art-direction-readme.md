# Art Direction — {project_name}

> **Materializado por:** `art-director` ({list_only_mode | enrich_mode}).
> **Skill protocolar canonica fonte:** `art-direction-method` (micro-pipeline L0-L4).
> **Briefing fonte:** v{briefing_version}.
> **Estado:** pre-canonical (`pointed_from_briefing: false`). **Camada:** {layer_progress}.
> **Modo de imagem:** {generated | placeholder}.
> **Data:** {timestamp}.

## Proposito

Esta pasta materializa a **direcao de arte de front-end** — a personalidade visual e de movimento de cada pagina, construida em camadas sobre os wireframes e o universo de marca. E o substrato mais minucioso do grupo: por secao, define composicao, tokens, imagem, motion e adaptacao mobile, no nivel de um diretor de arte descrevendo milimetricamente cada elemento.

Cada pagina espelha 1:1 o wireframe correspondente. O implementador (`impl-frontend`) trata esta direcao como CONTRATO de fidelidade — persegue o resultado descrito, nao uma versao simplificada.

## Modo de imagem

**{generated | placeholder}.**
- `generated`: os slots de imagem sao materializados como ativos reais via `/brand-assets` (chave do OpenRouter fornecida em conversa). Cada slot carrega um `asset_spec` (formato, transparencia, dimensoes, intencao de video — v1.49.0+). Assets em `assets/` + sidecars, mais `_asset-treatments.md` quando algum ativo depende de tratamento humano.
- `placeholder`: os slots viram spec de placeholder fiel que o implementador materializa (sem gerar imagem).

## Estado das camadas

| Camada | Escopo | Estado |
|---|---|---|
| L0 — Paradigma de pagina | `00-paradigm-map.md` | {estado} |
| L1 — Arco da pagina | (por pagina, em `pages/`) | {estado} |
| L2 — Direcao milimetrica + tokens | (por secao) | {estado} |
| L3 — Motion | (por secao + `_motion-language.md`) | {estado} |
| L4 — Mobile | (por secao) | {estado} |

## Indice

| Doc | Conteudo |
|---|---|
| `00-paradigm-map.md` | Paradigma de pagina por pagina + referencias de inspiracao interpretadas |
| `_element-keys.md` | Inventario de coerencia: todo element key + enums de token por secao |
| `_motion-language.md` | Motion transversal: spine de scroll, transicoes, preloader, shaders/canvas |
| `pages/{page}.md` | Uma por pagina do wireframe — L1-L4 por secao + resultado inegociavel |

## Consumo downstream

- **`impl-frontend`** (quando canonizado): resolve o page doc + `_motion-language.md` + `03-brand-decisions.md` + sidecars, entrega element keys + tokens + resultado inegociavel ao executor (contrato de fidelidade).
- **Modelagem:** `lens-06-ui-macro`, `lens-07-components`, `lens-05-experience`, `lens-31-surfaces`.

## Superficies e presenca de marca (v1.42.0+)

Este projeto pode ter duas superficies do mesmo produto: **marketing** (site — performa) e **interface** (dashboard/app/auth — serve, com a marca transparecendo de forma sutil). Cada pagina declara `surface_kind`; cada pagina de interface declara um `brand_presence` ({quiet | subtle | expressive}). O `00-paradigm-map.md` registra ambos por pagina.

## Proximo passo

Quando a direcao estabilizar, rode `/canonize core/art-direction/` (e `/canonize core/brand/` se ainda nao feito).
