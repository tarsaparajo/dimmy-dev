---
name: deepen
description: Briefing Depth Auditor (v1.48.0+) — audita o que JA existe no briefing (+ substratos core/ canonizados) e encontra o que esta OPACO ou sub-detalhado: jornadas mencionadas mas nao narradas, regras de dominio vagas, pipelines sem estagios, atores sem fronteira, edge cases silenciosos dentro de fluxos declarados, e sobretudo decisoes de produto implicitamente abertas ("vai ser X ou Y?") que sao mais baratas de decidir AGORA, antes da modelagem. Apos human-gate nas decisoes, escreve o detalhamento no briefing via briefing-ingest. Complementa (nunca duplica) o /foresight, que EXPANDE com o novo. Aciona briefing-deepen com modos scan (mapa read-only) ou resolve (mapa -> cards de decisao -> detalhamento). Suporta --section=<secao> e --class=<opacity-class>.
argument-hint: "[scan | resolve (default) | --section=<secao> | --class=<opacity-class>]"
non_user_invocable: false
protocol_skill_role: public_invocable
allowed-tools: [Read, Glob, Grep]
---

# /deepen — Briefing Depth Auditor

## Contexto

O operador quer **fechar as brechas de profundidade** do briefing antes de passar para a modelagem. Diferente do `/foresight` (que EXPANDE o produto com capacidades/dominios/superficies NOVAS), o `/deepen` olha o que **JA esta declarado** e detecta o que ficou **opaco, raso ou implicitamente indeciso** — para que a modelagem receba um produto redondo, com as decisoes de dono de produto ja tomadas e o detalhamento escrito.

O valor central: **decisoes de produto implicitamente abertas** ("o onboarding vai ser self-serve ou assistido?", "o plano free tem limite de X ou de Y?", "esse ator pode fazer Z ou nao?") sao mais baratas de decidir AGORA, com human-gate, do que descobri-las abertas na modelagem — onde cada onda assume um caminho e propaga a suposicao. Ao detalhar agora, a lente de modelagem correspondente ja recebe a decisao tomada e apenas a **lapida**.

`/deepen` **nao materializa `core/`** — e uma capacidade de QUALIDADE do briefing (irma de `/foresight` e `/radar`), nao uma posture designer transversal. O que ele produz vira **texto no proprio briefing**, escrito via `briefing-ingest`.

## Argumentos

- **Sem argumento ou `resolve`** (default): passada completa — mapa de opacidade -> cards de decisao (human-gate) -> composicao do detalhamento -> entrega ao `briefing-ingest`.
- **`scan`**: passada **read-only** — apenas o **mapa de opacidade** (findings por classe, P0/P1/P2, com a ancora de secao afetada) + grava o frontmatter `depth_audit`. Nao abre cards nem escreve no corpo. Util para ver o estado antes de decidir.
- **`--section=<secao>`**: restringe a auditoria a uma secao do briefing.
- **`--class=<opacity-class>`**: restringe a uma classe de opacidade (ex.: `--class=undecided-product-decision`).

## Instrucoes

1. Resolver o contexto do projeto lendo `metadata.yaml`.
2. Ler `metadata.yaml#active_track`. Resolver leitura via track ativa (trunk: `{brain}/briefing/briefing.md`; branch: `{brain}/briefing/branches/{slug}/branch-briefing.md` com fallback para trunk). Se ausente: auto-migrar para `{ type: trunk }` e avisar.
3. Acionar o agente `briefing-deepen` com o modo resolvido.
4. O agente:
   - Le a skill protocolar `deepen-opacity-classes` (fonte da verdade taxonomica das 10 Opacity Classes + formato dos decision cards + mapa de fronteiras + regra de deferral ao DAG).
   - Le o briefing completo + **TODOS** os substratos `core/` canonizados + o grafo (P16).
   - Constroi o **mapa de opacidade**: findings classificados por Opacity Class, cada um com prioridade P0/P1/P2 e a ancora da secao/trecho afetado.
   - **Classifica cada decisao aberta** em: decisao de **dono de PRODUTO** (vira card, human-gate) vs **eixo de MODELAGEM** (defere para o DAG da onda correspondente, registra em `deferred_axes[]`, nunca vira card).
5. Em `resolve`: apresenta os **decision cards** — **hard human-gate em P0** (decisoes de produto que a modelagem propagaria erradas se ficassem abertas); P1/P2 com defaults destacados ("captura, nao pergunta"). O operador decide.
6. Apos as decisoes, o agente compoe a **prosa narrativa** de cada item resolvido/detalhado (postura GDD) e entrega ao `briefing-ingest` — que aplica a **Sistematizacao Preview** (segundo human-gate, bloqueante) e escreve no briefing, incrementando `iteration_count`. `/deepen` **nunca escreve o corpo do briefing diretamente** — so o frontmatter `depth_audit`.
7. Ao final, o agente reporta o **residuo** (o que continua opaco + o que foi deferido ao DAG) e sugere `/readiness`.

## Momentos estrategicos para uso

- **Canonico — apos a familia transversal (`/security`), antes de `/readiness`.** Contexto maximo: briefing destilado + todos os substratos canonizados (`core/product-vision/`, `core/architecture-vision/`, `core/harness/`, `core/system-planes/`, `core/data-vision/`, `core/devops/`, `core/compliance/`, `core/security/`, grupo de Design) + a linguagem ubiqua ja projetada. A classe `cross-substrate-opacity` (briefing raso em relacao a um substrato canonizado) so funciona plenamente aqui.
- **Recomendado — passada leve `scan` logo apos a primeira ingestao substancial / `/canonize core/product-vision/`.** Decisao de produto P0 e mais barata de tomar cedo, e uma jornada bem narrada melhora tudo que vem depois — inclusive a propria familia transversal.
- Re-invocavel a qualquer momento; idempotente (cada rodada recomputa o que continua opaco; itens deferidos ao DAG persistem e nao viram card de novo).

## Distincao canonica

| Aspecto | `/deepen` | `/foresight` | `/radar` | `briefing-resolver` |
|---------|-----------|--------------|----------|---------------------|
| Objeto | o que JA existe, raso/opaco | o que NAO existe ainda | cobertura vs dimensoes de Onda 0 | inconsistencia interna |
| Acao | detalha + captura decisao aberta | expande com novo | diagnostica (read-only) | resolve contradicao/ambiguidade |
| Escreve no briefing? | sim, via ingest (apos human-gate) | sim, via ingest | nao (so frontmatter de readiness) | sim, in-place (apos confirmacao) |
| Fronteira com modelagem | defere eixos de MODELAGEM ao DAG | — | — | — |

**Litmus vs foresight:** expansao adiciona o que nao existe; deepening detalha o que existe. Uma capacidade so implicada-e-exigida pelo que ja esta escrito (ex.: reset de senha implicado por "login com email") e do `/deepen`; uma capacidade que apenas enriquece o produto e do `/foresight`.

**Fronteira com o DAG:** `/deepen` captura decisoes de **dono de produto** (o que o produto faz/e). Quando uma decisao aberta e um **eixo de modelagem** (uma escolha que a lente daquela onda existe para decidir), o agente NAO abre card — registra em `deferred_axes[]` e informa que sera decidida no DAG da onda correspondente.

## Pre-condicoes

- Briefing existe e foi minimamente populado.
- **Recomendado rodar APOS a familia transversal** (`/harness` -> `/system-planes` -> `/data-vision` -> `/devops` -> `/compliance` -> `/security`) e **ANTES de `/readiness`** — para auditar profundidade com todo o contexto canonizado. Passada leve `scan` cedo tambem e legitima.
- `metadata.yaml#active_track` resolvivel.

## Pos-condicoes

- Frontmatter do briefing ganha `depth_audit: {last_run_at, open_p0, open_total, deferred_axes[]}`.
- Em `resolve`: detalhamento escrito no corpo do briefing via `briefing-ingest` (com `iteration_count` incrementado); decisoes de produto P0 tomadas com human-gate registradas no `## Historico de Iteracoes`.
- Relatorio de residuo (opacidade remanescente + eixos deferidos) + sugestao de `/readiness`.

## Referencias

- Agente acionado: `agents/briefing/briefing-deepen.md`.
- Skill protocolar canonica (fonte da verdade das Opacity Classes): `skills/deepen-opacity-classes/SKILL.md`.
- Skills irmas de qualidade do briefing: `skills/foresight/SKILL.md` (expande) + `skills/radar/SKILL.md` (cobertura) + `briefing-resolver` (contradicao).
- Escrita no briefing: `skills/ingest/SKILL.md` (unico caminho de escrita no corpo).
- Fronteira com modelagem: `_core/DECISION_AXES_BY_LENS.md` (eixos de DAG — deferral).

ARGUMENTS: $ARGUMENTS
