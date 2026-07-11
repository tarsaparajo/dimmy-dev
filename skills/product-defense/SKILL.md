---
name: product-defense
description: Product Defense (v1.41.0+) — destila do briefing (+ product-vision) a defesa do produto: tese de valor honesta, pilares de prova, mapa de objecoes, hierarquia de messaging, espaco negativo, e o lexico canonico multilingue (brandavel/traduz-canonico/adapta-por-locale). Primeiro substrato do grupo de Design. Materializa core/product-defense/. Aciona briefing-defense-writer com modos list ou enrich. Sugere /canonize core/product-defense/ quando estabilizado.
argument-hint: "[list | enrich | enrich --locale=<bcp47> | refresh]"
non_user_invocable: false
protocol_skill_role: public_invocable
allowed-tools: [Read, Write, Edit, Glob, Grep, Bash]
---

# /product-defense — Product Defense

## Contexto

O operador quer materializar a **defesa do produto** — a fundacao argumentativa e verbal da marca — como primeiro substrato do grupo transversal de Design (Brand & Front-end). Materializacao vai para `core/product-defense/`. Quando estabilizado, pode ser canonizado via `/canonize core/product-defense/`.

A defesa nao e copy final; e o lastro da copy: tese honesta, pilares de prova, mapa de objecoes, hierarquia de messaging, espaco negativo, e o lexico canonico multilingue que governa como cada termo de marca vive em cada locale. A marca (`/brand`) consome esta defesa como substancia; os wireframes apontam suas headlines para o phrasebook daqui.

## Instrucoes

1. Acionar o agente `product-defense-writer`.
2. Interpretar argumentos:
   - **`list`**: materializa apenas o que o briefing crava (defesa minima, sem foresight).
   - **`enrich`** (default): defesa completa — tese honesta, pilares, objecoes, hierarquia de messaging (one-liner/elevator/por-audiencia), restricoes de tom, espaco negativo, + lexico canonico por locale.
   - **`enrich --locale=<bcp47>`**: enriquecimento seletivo de um lexico de locale.
   - **`refresh`**: re-leitura + diff idempotente com human-gate; nunca destroi customizacoes humanas.
3. O agente sempre le a skill protocolar `product-defense-method` como fonte da verdade metodologica; le briefing completo + `core/product-vision/` (se existe) + `metadata.product_locales`; opera as duas frentes com gates (G1 tese+hierarquia; G2 lista brandavel = decisao de produto); escreve os lexicos por locale em Nivel 3 (ortografia completa do locale).
4. Apos materializacao: aciona `/brain-map rebuild`; **NAO** canoniza automaticamente; sugere `/canonize core/product-defense/`.

## Comandos de exemplo

```
/product-defense enrich                # defesa completa + lexico por locale
/product-defense list                  # apenas o que o briefing crava
/product-defense enrich --locale=fr-FR # enriquecer so o lexico frances
/product-defense refresh               # re-leitura idempotente com diff
```

## Pre-condicoes

- Briefing existe e foi minimamente populado.
- `metadata.yaml#product_locales` preenchido (define os lexicos a materializar).
- **Recomendado rodar ANTES de `/brand` e `/wireframes`** — ambos consomem a defesa.
- `metadata.yaml#active_track` resolvivel.

## Pos-condicoes

- Pasta `{repo-root}/core/product-defense/` materializada: `README.md`, `01-defense-core.md`, `02-copy-foundations.md`, `lexicon/_index.md` + `lexicon/{locale}.md` por locale suportado.
- Grafo materializado atualizado via `/brain-map rebuild`.

## Posicao no pipeline (grupo de Design)

```
/product-defense -> /brand -> /wireframes -> /art-direction (↳ /brand-assets)
```

Posicao **soft** (recomendado, nao-bloqueante). `/readiness` emite `design_direction_not_materialized` severidade **info** quando o grupo de Design nao foi materializado num projeto com superficie de front-end.

## Distincao canonica vs irmas do grupo de Design

| Aspecto | `/product-defense` | `/brand` | `/wireframes` | `/art-direction` |
|---|---|---|---|---|
| Foco | defesa verbal + lexico | identidade visual/verbal | esqueleto de paginas | personalidade de front-end |
| Skill de metodo | `product-defense-method` | `brand-method` | `wireframe-method` | `art-direction-method` |
| core/ | `product-defense/` | `brand/` | `wireframes/` | `art-direction/` |
| Lente 1a | 24 (Positioning) | 24 (Positioning) | 6 (UI Macro) | 6 (UI Macro) |

## Referencias

- Agente acionado: `agents/briefing/product-defense-writer.md`.
- Skill de metodo (fonte da verdade metodologica): `skills/product-defense-method/SKILL.md`.
- Skills irmas do grupo: `/brand`, `/wireframes`, `/art-direction`, `/brand-assets`, `/design`.
- Skill de canonizacao: `skills/canonize/SKILL.md`.
- Lentes consumidoras: Lente 24 (Positioning, primaria), 29 (Content), 5 (Experience); 16 (Risks) para claims.

ARGUMENTS: $ARGUMENTS
