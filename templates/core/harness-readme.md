# Cognitive Harness — {project_name}

> **Materializado por:** `briefing-harness` ({list_only_mode | enrich_mode}).
> **Skill protocolar canonica fonte:** `harness-9-dimensions`.
> **Briefing fonte:** v{briefing_version}.
> **Data:** {timestamp}.

## Visao geral

Este projeto opera **{N_agents} agente(s) IA** organizados em torno de **9 Harness Dimensions canonicas** (Identity, Context, Memory, Skills, Protocols, Communication, Permission, Control, Observability). Cada agente tem cognitive harness proprio materializado em `agents/{agent-id}/_harness.md`.

**Arquetipo do projeto:** {arquetipo}.
**Intensidade recomendada de harness:** {minima | media | alta}.

## Agentes (mapa)

```mermaid
{mermaid_diagram}
```

> Ver `_agents-graph.md` para diagrama detalhado.

## Inventario de agentes

| Agente | Proposito | Status | Path |
|--------|-----------|--------|------|
| {agent_1} | {purpose_1} | {status_1} | `agents/{agent_1_id}/_harness.md` |
| {agent_2} | {purpose_2} | {status_2} | `agents/{agent_2_id}/_harness.md` |
| ... | ... | ... | ... |

## Cobertura das 9 Harness Dimensions

Ver `_9-dimensions-coverage.md` para matriz detalhada (agente x dimensao).

## Mecanismos transversais aplicados (modo enrich)

Ver `_cross-cutting-mechanisms.md` — mecanismos que atravessam multiplos agentes: hooks, tracing, schemas, sandbox, audit log, feature flags, queues, secrets vault, caching, retry, embeddings.

## Meta-analise (modo enrich)

Ver `_meta-analysis.md` — suposicoes implicitas, pontos cegos, principios transversais aplicados a este projeto.

## Como consumir

- **Modelagem (Lente 21):** consome esta pasta quando canonizado via `/canonize core/harness/`. Lente 21 modela diretrizes formais de cada dimensao.
- **Implementacao (impl-eval-executor):** consome diretrizes EDD declaradas aqui + Lente 21 modelada + slice-spec.
- **Reviewers:** `wave-reviewer` e `spec-reviewer` validam cobertura das 9 dimensoes contra esta pasta.

## Canonizacao

Para canonizar esta pasta (apontamento canonico no briefing + sincronia bilateral): rodar `/canonize core/harness/` quando o cognitive harness estiver estabilizado.
