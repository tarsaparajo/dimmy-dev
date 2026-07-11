# Brand — {project_name}

> **Materializado por:** `brand-designer` ({list_only_mode | enrich_mode}).
> **Skill protocolar canonica fonte:** `brand-method` (mini-pipeline B0-B6).
> **Briefing fonte:** v{briefing_version}.
> **Estado:** pre-canonical (`pointed_from_briefing: false`). **Estagio:** {stage_progress}.
> **Data:** {timestamp}.

## Proposito

Esta pasta materializa a **identidade de marca** do projeto — construida em camadas, conceito antes de selecao, cada camada com aprovacao humana. Nao e uma geracao unica: e uma mini-pipeline que decide a substancia estrategica, bifurca em direcoes distintas, aprofunda o universo conceitual da direcao escolhida, briefa a logomarca, e so entao concretiza (paleta com hex, tipografia nomeada, tokens).

O resultado e um universo de marca original — projetado da substancia DESTE projeto atraves de lentes de arquetipo, nunca carimbado de um template.

## Estado da mini-pipeline

| Estagio | Doc | Estado |
|---|---|---|
| B0 — Mineracao | `00-brand-brief.md` | {estado} |
| B1 — Bifurcacao de direcao | (materializa a direcao escolhida em 00/01) | {estado} |
| B2 — Universo conceitual | `01-brand-universe.md` | {estado} |
| B3 — Briefing de logomarca | `02-logo-brief.md` | {estado} |
| B4 — Concretizacao | `03-brand-decisions.md` | {estado} |
| B5 — Verificacao anti-template | `_verification.md` | {estado} |
| B6 — Brand book (opcional) | `brand-book/` | {estado} |

## Posicao no espectro

**Expressividade-alvo:** {expressiveness_target} (cravada no B0; constrange tudo downstream).

## Consumo downstream

- **`/art-direction`** consome `01-brand-universe.md` + `03-brand-decisions.md` (pre-condicao HARD).
- **`/brand-assets`** consome o universo para o prompt-craft de imagens.
- **Modelagem:** quando canonizado, `lens-24-positioning`, `lens-06-ui-macro`, `lens-29-content`, `lens-05-experience`.

## Proximo passo

Quando a marca estabilizar (B4 concluido, B5 sem findings bloqueantes), rode `/canonize core/brand/`.
