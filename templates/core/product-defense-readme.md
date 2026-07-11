# Product Defense — {project_name}

> **Materializado por:** `product-defense-writer` ({list_only_mode | enrich_mode}).
> **Skill protocolar canonica fonte:** `product-defense-method`.
> **Briefing fonte:** v{briefing_version}.
> **Estado:** pre-canonical (`pointed_from_briefing: false`).
> **Data:** {timestamp}.

## Proposito

Esta pasta materializa a **defesa do produto** — a fundacao argumentativa e verbal da marca, destilada do briefing (e do Product Vision, quando existe). E o primeiro substrato do grupo de Design: estabelece o que o produto afirma, para quem, com que prova, e em que idioma canonico — antes de qualquer decisao visual.

A defesa nao e copy final; e o LASTRO da copy: a hierarquia de messaging, o mapa de objecoes e contra-argumentos, o phrasebook canonico e o lexico multilingue (o que e brandavel e nunca traduz, o que traduz canonicamente, o que adapta por mercado). A marca (`core/brand/`) consome esta defesa como substancia estrategica; os wireframes apontam suas headlines para o phrasebook daqui.

## Indice

| Doc | Conteudo |
|-----|----------|
| `01-defense-core.md` | Tese de defesa, pilares de prova, objecao->contra-argumento, hierarquia de messaging, restricoes de tom, espaco negativo |
| `02-copy-foundations.md` | Phrasebook canonico (copy candidata, **na linguagem primaria do produto** — Nivel 3): one-liners, value props por persona, vocabulario de CTA, claims/palavras proibidas |
| `lexicon/_index.md` | Registro de termos: classe (brandable / traduz-canonico / adapta-por-locale), dono, nota |
| `lexicon/{locale}.md` | Um por locale suportado — traducoes canonicas + regras de adaptacao (conteudo no idioma do locale) |

## Locales cobertos

{lista de locales de metadata.product_locales.supported — um lexicon/{locale}.md por locale}

## Consumo downstream

- **`/brand`** consome `01-defense-core.md` como substancia do brand-brief (B0).
- **`/wireframes`** aponta headlines para `02-copy-foundations.md`.
- **Modelagem:** quando canonizado, `lens-24-positioning` (primaria), `lens-29-content`, `lens-05-experience`; `lens-16-risks` audita compliance de claims.

## Proximo passo

Quando a defesa estabilizar, rode `/canonize core/product-defense/` para aponta-la no briefing (materializa edges `empirical_anchor` para as lentes consumidoras).
