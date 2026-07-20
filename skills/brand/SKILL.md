---
name: brand
description: Brand Identity (v1.41.0+) — conduz a mini-pipeline de marca em camadas (B0 minerar -> B1 bifurcar direcao -> B2 universo conceitual -> B3 briefing de logomarca -> B4 concretizar -> B5 verificar anti-template -> B6 brand book), projetando a identidade unica do projeto atraves de arquetipos-lente do DESIGN_PORTAL, conceito antes de selecao, cada camada com human-gate. Materializa core/brand/. Aciona brand-designer. Sugere /canonize core/brand/ quando estabilizado.
argument-hint: "[enrich | --stage=B0..B6 | refresh]"
non_user_invocable: false
protocol_skill_role: public_invocable
allowed-tools: [Read, Write, Edit, Glob, Grep, Bash]
---

# /brand — Brand Identity

## Contexto

O operador quer construir a **identidade de marca** do projeto — em camadas, com bifurcacao de direcao e gates, projetada da substancia atraves de arquetipos-lente do `_core/DESIGN_PORTAL/`. Materializacao vai para `core/brand/`. Quando estabilizada, pode ser canonizada via `/canonize core/brand/`.

A construcao e uma mini-pipeline: minerar a substancia (B0), bifurcar em direcoes distintas e escolher uma (B1), construir o universo conceitual (B2), briefar a logomarca com preferencias do operador (B3), concretizar as decisoes nomeadas — cores com hex, fontes nomeadas (B4), verificar anti-template (B5), e opcionalmente compor o brand book (B6). Duas convicoes governam tudo: **conceito precede selecao** e **arquetipo e lente, nunca estencil**.

## Instrucoes

1. Acionar o agente `brand-designer`.
2. Interpretar argumentos:
   - **`enrich`** (default): conduz a mini-pipeline completa B0->B6, com human-gate por estagio.
   - **`--stage=BN`**: reentrada num estagio especifico (B0..B6).
   - **`refresh`**: re-le briefing + product-defense e diffa idempotentemente; nunca destroi customizacao humana. **Em contexto de evolucao (v1.66.0+):** `/brand refresh` numa branch e a capacidade primaria de um **rebrand** — caso canonico da Rota F do `evolving-router`, que cascateia para `/product-defense` + `/art-direction` (+ `/wireframes` se copy muda), Lentes 24/6/7 e `required_changes[]` de codigo (tokens/tema/assets em `{slug}-app/frontend/`). O efeito no `core/brand/` global segue a reconciliacao de `_core/ACTIVE_TRACK_RESOLUTION.md#48-core`.
3. O agente sempre le a skill protocolar `brand-method` como fonte da verdade metodologica; consulta o `_core/DESIGN_PORTAL/` via descriptor-index (casa <= 3 arquetipos, carrega so os casados); mantem conceito antes de selecao (docs B0-B3 sem hex/fonte); faz a bifurcacao obrigatoria (B1); captura preferencias do operador no logo-brief (B3, gate interativo); roda a verificacao anti-template (B5).
4. Apos materializacao: aciona `/brain-map rebuild`; **NAO** canoniza automaticamente; sugere `/canonize core/brand/`.

## Comandos de exemplo

```
/brand enrich            # mini-pipeline completa B0->B6 com gates
/brand --stage=B2        # refaz/retoma no universo conceitual
/brand --stage=B4        # refaz/retoma na concretizacao
/brand refresh           # re-leitura idempotente com diff
```

## Pre-condicoes

- Briefing existe e foi minimamente populado.
- **Recomendado rodar APOS `/product-defense`** — a marca consome a defesa como substancia (avisa se ausente; prossegue com `--force`).
- `metadata.yaml#active_track` resolvivel.

## Pos-condicoes

- Pasta `{repo-root}/core/brand/` materializada: `README.md`, `00-brand-brief.md`, `01-brand-universe.md`, `02-logo-brief.md`, `03-brand-decisions.md`, `_verification.md`, e (opcional) `brand-book/` + `assets/`.
- Grafo materializado atualizado via `/brain-map rebuild`.

## Posicao no pipeline (grupo de Design)

```
/product-defense -> /brand -> /wireframes -> /art-direction (↳ /brand-assets)
```

Posicao **soft** (recomendado, nao-bloqueante).

## Referencias

- Agente acionado: `agents/briefing/brand-designer.md`.
- Skill de metodo: `skills/brand-method/SKILL.md`.
- Portal de arquetipos: `_core/DESIGN_PORTAL/` (brand-archetypes, logo-archetypes, imagery-archetypes).
- Sub-capacidade (B6): `/brand-assets`.
- Skill de canonizacao: `skills/canonize/SKILL.md`.
- Lentes consumidoras: Lente 24 (Positioning), 6 (UI Macro), 29 (Content), 5 (Experience).

ARGUMENTS: $ARGUMENTS
