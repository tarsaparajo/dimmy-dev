---
name: product-tribunal
description: Product Tribunal — convoca um conselho canonico FIXO de 7 autoridades senioras de produto & negocio (a autarquia) para criticar rigorosamente um substrato upstream JA materializado (default core/product-vision/; parametrizavel para o briefing ou outro substrato core/). Cada autoridade e uma identidade profissional ancorada na sua propria disciplina canonica; o alvo passa por cada lente-autoridade e materializa UMA analise critica por autoridade + um veredito de prontidao, numa rodada DATADA e IMUTAVEL em core/product-tribunal/. Adversarial por mandato: expoe trade-offs e riscos de curto/medio/longo prazo ancorados em frameworks canonicos, cada achado preso a uma afirmacao especifica do alvo. Pre-gate humano leve de convocacao antes de tocar disco. NAO canoniza — para na materializacao e sugere /canonize. Capacidade transversal opt-in, tipicamente apos /product-vision e antes de /canonize.
argument-hint: "[alvo a criticar — default core/product-vision/ | outro substrato core/ ou o briefing | refresh -> nova rodada datada]"
non_user_invocable: false
protocol_skill_role: public_invocable
allowed-tools: [Read, Write, Edit, Glob, Grep, Bash]
---

# /product-tribunal — Product Tribunal

## Contexto

O operador tem um substrato upstream **ja materializado** — tipicamente a visao de produto (`core/product-vision/`, via `/product-vision`), avancada e em iteracao antes de congelar nos gates ou destilar no Ingest — e quer submete-la ao **escrutinio de um conselho canonico FIXO de 7 autoridades senioras de produto & negocio** (a autarquia): Product Strategy, Business Model & Unit Economics, Market & Positioning, Go-to-Market & Growth, Customer & JTBD, Risk & Governance, e o Adversary (pre-mortem). Cada autoridade e uma **lente critica** ancorada na sua propria skill de disciplina; o alvo atravessa cada lente e recebe **uma analise critica completa por autoridade**, mais um **veredito de prontidao** que decide se a visao esta pronta para avancar ou pede outra iteracao.

E uma **capacidade transversal opt-in**, um **loop critico** recomendado **depois de `/product-vision`** e **antes de `/canonize`** (iterar a visao -> `/product-tribunal` -> revisar a visao -> repetir -> `/canonize`). Uso secundario: rodar sobre o briefing inteiro (pos-`/canonize`, pre-modelagem) para achar brechas antes de congelar. A capacidade **adversarial por mandato**: toda autoridade critica, expondo trade-offs e riscos de curto/medio/longo prazo, cada achado preso a uma afirmacao especifica do alvo. **Para na materializacao** — materializa a critica em `core/` e nada depois disso; o que fazer com ela (canonizar, absorver, aprofundar, descartar) e decisao do operador.

## Instrucoes

1. **Pre-condicao dura.** Verificar que o alvo existe e esta materializado. Default: `core/product-vision/`. Se ausente, **bloquear** com a sugestao de rodar `/product-vision` primeiro (o Tribunal critica um substrato existente — sem ele, nao ha o que criticar).

2. **Resolver o alvo.** Sem argumento -> `core/product-vision/`. Argumento e path `core/...` -> aquele substrato. Argumento indica o briefing -> o briefing da track ativa. `refresh` **nao** faz refresh in-place: cada rodada e datada e imutavel; `refresh` vira **nova rodada** comparavel com as anteriores.

3. **Acionar o agente `product-tribunal`** passando o alvo resolvido + o path de saida `core/product-tribunal/` (repo root). O agente roda autonomo, mas **pausa** no strategic-intent gate (passo 4 do seu fluxo).

4. O agente:
   - Captura o timestamp canonico e o **run-id fs-safe** via `python3 hooks/get_timestamp.py --fs-safe` (v1.91.0+ — o helper EMITE a forma; nao derivar por cirurgia de string, porque o erro e permanente: rodada e imutavel e nao ha refresh in-place para corrigir nome de pasta).
   - Le o alvo INTEIRO (graph-first) + briefing + `core/` relevante — minera as afirmacoes ancoraveis + a municao de dominio.
   - **Projeta a convocacao** (ativacao cirurgica do board; o Adversary sempre) + **detecta as bifurcacoes estrategicas** e **PAUSA no strategic-intent gate de duas partes** — Parte 1 a convocacao (alvo, autoridades ativadas, substratos), Parte 2 os **forks** (opcoes + recomendacao + risco + trade-off) para o operador escolher a **linha estrategica** que a critica vai seguir; o que ele nao decidir vira suposicao declarada -> `[aprovar convocacao + linha estrategica / ajustar roster ou forks / cancelar]`.
   - Materializa a rodada datada `core/product-tribunal/product-tribunal-{run-id}/`: `_roster.md` + `_strategic-intent.md` (quando houve forks) + uma `authority-NN-*.md` por autoridade (carregando a skill de disciplina de cada uma, aplicando a disciplina critica **ao longo da linha estrategica capturada**) + `_verdict.md` (suposicoes declaradas + ledger severidade x horizonte + veredito de prontidao). Fragmentacao P19 se algum substrato cruzar 50kB. Header especializado injetado/reconhecido pelo hook.
   - Roda a verificacao mecanica, aciona `/brain-map rebuild`, e retorna o relatorio de entrega.

5. **Pos.** **NAO** canonizar automaticamente. Sugerir `/canonize core/product-tribunal/{run-id}/{substrato}.md` para os substratos que o operador escolher, ou `/ingest` de trechos, ou iterar a visao e rodar de novo. A capacidade **para aqui**.

## Reentrada / refresh (rodadas datadas imutaveis)

O Tribunal **nao** faz refresh in-place (divergencia intencional das oito capacidades transversais irmas). Cada invocacao — inclusive com o argumento `refresh` — cria uma **nova rodada datada**, e as rodadas anteriores permanecem byte-a-byte inalteradas. E historico comparavel: o operador roda o Tribunal, revisa a visao a partir dos achados, roda de novo, e compara os vereditos (ex.: o veredito passou de `iterate` para `advance`?). Nada se sobrescreve.

## Comandos de exemplo

```
/product-tribunal
/product-tribunal core/product-vision/
/product-tribunal briefing — critica o briefing inteiro antes da modelagem
/product-tribunal core/architecture-vision/ — critica a visao arquitetural
```

## Pre-condicoes

- Alvo materializado (default `core/product-vision/`; senao bloqueia com sugestao de `/product-vision`).
- `metadata.yaml#active_track` resolvivel.

## Pos-condicoes

- Pasta `{repo-root}/core/product-tribunal/product-tribunal-{run-id}/` materializada (datada, imutavel): `_roster.md` + `authority-NN-*.md` (uma por autoridade ativada) + `_verdict.md`. Header especializado; `non_binding_upstream: true`; `immutable_run: true`; `pointed_from_briefing: false`.
- `README.md` do topic atualizado com a rodada no historico.
- Veredito de prontidao (`advance`/`iterate`) + as tres revisoes de maior alavancagem apresentados.
- Sugestao de `/canonize` dos substratos escolhidos (nao executada automaticamente).

## Distincao canonica vs /council

| Aspecto | **`/product-tribunal`** | **`/council`** |
|---------|-------------------------|----------------|
| Input | um substrato JA materializado (a visao de produto) | uma solicitacao aberta (crie/decida/julgue X) |
| Roster | board FIXO de 7 autoridades com skill de disciplina dedicada | personas projetadas sob medida (ou 5 fixas) |
| Output | substratos criticos + veredito de prontidao | uma entrega produzida (copy, naming, decisao) |
| Postura | puramente adversarial (toda autoridade critica) | construtiva + adversarial equilibradas |
| Pasta | rodadas datadas imutaveis `core/product-tribunal/` | pasta livre `core/{request-slug}/` estavel |

O Tribunal pode CONSUMIR o vocabulario das posturas transversais (harness, security) quando a critica toca esses temas, sem duplica-las.

## Posicao no pipeline

Capacidade **transversal opt-in** — um **loop critico**, nao um estagio linear. Ordem recomendada: `/product-vision` -> (iterar) -> **`/product-tribunal`** -> revisar a visao -> repetir -> `/canonize` -> briefing destilado -> familia transversal (`/harness`, `/system-planes`, ...) -> `/deepen` -> `/readiness` -> modelagem. Nao bloqueia nem gate nenhuma transicao. Uso secundario: sobre o briefing destilado, pre-modelagem.

## Referencias

- Agente acionado: `agents/briefing/product-tribunal.md`.
- Skill de metodologia canonica (fonte do roster + disciplina critica): `skills/product-tribunal-board/SKILL.md`.
- Skills de disciplina (as 7 autoridades): `skills/product-strategy-authority/SKILL.md`, `skills/business-model-authority/SKILL.md`, `skills/market-positioning-authority/SKILL.md`, `skills/gtm-growth-authority/SKILL.md`, `skills/jtbd-customer-authority/SKILL.md`, `skills/risk-governance-authority/SKILL.md`, `skills/adversary-premortem-authority/SKILL.md`.
- Objeto de entrada default: `skills/product-vision/SKILL.md`.
- Destilacao (ato humano posterior): `skills/canonize/SKILL.md`.
- Schema: `schemas/core/product-tribunal-artifact-schema.md`.
- Protocolos: `_core/CORE_FOLDER_PROTOCOL.md`, `_core/COHESIVE_FRAGMENTATION_PROTOCOL.md`, `_core/TIMESTAMP_PROTOCOL.md`, `_core/EMPIRICAL_PROTOCOL.md`.

ARGUMENTS: $ARGUMENTS
