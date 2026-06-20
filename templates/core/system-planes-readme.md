# System Integration Planes — {project_name}

> **Materializado por:** `briefing-system-planes` ({list_only_mode | enrich_mode}).
> **Skill protocolar canonica fonte:** `harness-integration-planes`.
> **Briefing fonte:** v{briefing_version}.
> **Data:** {timestamp}.

## Visao geral

Este projeto atravessa **{N_active_planes}/14 Integration Planes canonicos** seguindo a decomposicao funcional canonica de systems engineering aplicada a sistemas com Cognitive Harness.

**Arquetipo do projeto:** {arquetipo}.
**Stack declarada:** {stack_summary}.

## Mapa dos planes

```mermaid
{mermaid_diagram_macro}
```

> Ver `_planes-map.md` para diagrama detalhado com todos os 14 planes (ativos + nao-aplicaveis).

## Planes ativos no projeto

| Plane | Nome canonico | Status | Path |
|-------|---------------|--------|------|
| {N_1} | {plane_name_1} | {status_1} | `planes/{plane_id_1}/README.md` |
| ... | ... | ... | ... |

## Planes nao-aplicaveis

| Plane | Nome canonico | Justificativa |
|-------|---------------|---------------|
| {N_x} | {plane_name_x} | {justificativa} |

## Matriz Plane x Harness Dimension

Ver `_plane-dimension-matrix.md` — matriz aplicada ao projeto.

## Decisoes cross-plane

Ver `_cross-plane-decisions.md` — invariantes que atravessam multiplos planes (idempotency, tenant_id, provenance, schema versioning, observability cross-plane, HITL flag).

## Failure modes aplicaveis

Ver `_failure-modes-catalog.md` — catalogo de failure modes por plane ativo + cross-plane.

## Anti-padroes cross-plane possiveis

Ver `_anti-patterns-catalog.md` — anti-padroes que cruzam multiplos planes (lethal trifecta, plane misturado, contrato implicito entre planes, observabilidade fragmentada, permission distribuida sem politica central, tenant_id perdido, retencao desalinhada).

## Como consumir

- **Modelagem (Lente 22 Systems + Lente 12 Integrations + Lente 13 Orchestration + Lente 17 Observability + Lente 23 Platform + Lente 28 Privacy):** consomem esta pasta quando canonizada via `/canonize core/system-planes/`.
- **Reviewers:** `wave-reviewer` e `spec-reviewer` validam cobertura dos planes ativos.

## Canonizacao

Para canonizar esta pasta: rodar `/canonize core/system-planes/` quando os planes estiverem estabilizados.
