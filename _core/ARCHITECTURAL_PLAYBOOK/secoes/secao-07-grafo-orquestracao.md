---
parent: _core/ARCHITECTURAL_PLAYBOOK.md
split_axis: secoes
discriminator: secao-07-grafo-orquestracao
reading_contract: fragment_of_cohesive_set
cohesive_set_id: cs-architectural-playbook
must_read_together_with:
  - _core/ARCHITECTURAL_PLAYBOOK/secoes/secao-00-contrato-de-verdade.md
  - _core/ARCHITECTURAL_PLAYBOOK/secoes/secao-01-identidade.md
  - _core/ARCHITECTURAL_PLAYBOOK/secoes/secao-02-estrutura-pastas-plugin.md
  - _core/ARCHITECTURAL_PLAYBOOK/secoes/secao-03-estrutura-pastas-projeto.md
  - _core/ARCHITECTURAL_PLAYBOOK/secoes/secao-04-fases-do-plugin.md
  - _core/ARCHITECTURAL_PLAYBOOK/secoes/secao-05-agentes-transversais.md
  - _core/ARCHITECTURAL_PLAYBOOK/secoes/secao-06-skills-mapeamento.md
  - _core/ARCHITECTURAL_PLAYBOOK/secoes/secao-07-grafo-orquestracao.md
  - _core/ARCHITECTURAL_PLAYBOOK/secoes/secao-08-decisoes-estrategicas.md
  - _core/ARCHITECTURAL_PLAYBOOK/secoes/secao-09-mcps-fallbacks.md
  - _core/ARCHITECTURAL_PLAYBOOK/secoes/secao-10-versionamento.md
  - _core/ARCHITECTURAL_PLAYBOOK/secoes/secao-11-auto-melhoria.md
  - _core/ARCHITECTURAL_PLAYBOOK/secoes/secao-12-principios-invioloaveis.md
  - _core/ARCHITECTURAL_PLAYBOOK/secoes/secao-13-referencia-cruzada.md
  - _core/ARCHITECTURAL_PLAYBOOK/secoes/secao-14-checklist-construcao.md
---

> ⚠️  **FRAGMENTO DE CONJUNTO COESO (P19)** — Este arquivo é uma parte do substrato fragmentado `_core/ARCHITECTURAL_PLAYBOOK.md` (eixo `secoes`, discriminador `secao-07-grafo-orquestracao`). Ele NÃO é autossuficiente. Para entender o Playbook como verdade arquitetural completa, leia o conjunto coeso via `/brain-query cohesive ARCHITECTURAL_PLAYBOOK` ou abra o índice em `_core/ARCHITECTURAL_PLAYBOOK.md` e siga os `must_read_together_with[]` listados no frontmatter.
>
> **Conjunto coeso:** índice + 15 seções (§0–§14) = 16 arquivos.


---

## 7. Relação entre Agentes — Grafo de Orquestração

```
                    ┌─────────────────────────────────────────────────────┐
                    │                  project-init                        │
                    │  (cria estrutura, metadata, Brain AGENTS.md)         │
                    └──────────────────────┬──────────────────────────────┘
                                           │
                    ┌──────────────────────▼──────────────────────────────┐
                    │              FASE: BRIEFING                          │
                    │                                                      │
                    │  briefing-ingest ←→ briefing-resolver                │
                    │       ↕                    ↕                         │
                    │  briefing-foresight   briefing-radar                 │
                    │                                                      │
                    │  → Produz: {slug}-brain/briefing/briefing.md         │
                    └──────────────────────┬──────────────────────────────┘
                                           │ readiness check
                    ┌──────────────────────▼──────────────────────────────┐
                    │              FASE: MODELING                          │
                    │                                                      │
                    │  Onda 0: lens-24 → lens-02 → lens-15                │
                    │  Onda 1: lens-20 → lens-28 → lens-16                │
                    │                                                      │
                    │  ═══ ARCHITECTURE DECISION GATE ═══                  │
                    │  architecture-gate (lê ESCOLHAS na íntegra)          │
                    │  → Produz: {slug}-brain/gates/architecture/          │
                    │                                                      │
                    │  Onda 2: lens-01 → lens-04 → lens-11                │
                    │  Onda 3: lens-22 → lens-14 → lens-03 → lens-27      │
                    │  Onda 4: lens-10 → lens-12 → lens-09                │
                    │  Onda 5: lens-05 → lens-31 → lens-06 → lens-07      │
                    │          → lens-29                                    │
                    │  Onda 6: lens-13 → lens-21 → lens-17                │
                    │  Onda 7: lens-23 → lens-25 → lens-19                │
                    │                                                      │
                    │  ═══ STACK DECISION GATE ═══                         │
                    │  stack-gate (retroanalisa Ondas 0-7)                 │
                    │  → Produz: {slug}-brain/gates/stack/                 │
                    │                                                      │
                    │  Fase 2: phase-2-orchestrator (15 lentes)            │
                    │  Onda 8: lens-08 → lens-18 → lens-26 → lens-30      │
                    │  (lentes 8 e 26 aparecem em ambos os fluxos)         │
                    │                                                      │
                    │  → Produz: {slug}-brain/modeling/                    │
                    └──────────────────────┬──────────────────────────────┘
                                           │
                    ┌──────────────────────▼──────────────────────────────┐
                    │              FASE: SDD                               │
                    │                                                      │
                    │  sdd-substrate → sdd-slice → sdd-planner            │
                    │       ↕               ↕            ↕                 │
                    │  sdd-stochastic (quando toca IA)                    │
                    │                                                      │
                    │  → Produz: {slug}-brain/sdd/                        │
                    └──────────────────────┬──────────────────────────────┘
                                           │
                    ┌──────────────────────▼──────────────────────────────┐
                    │              FASE: IMPLEMENTING                      │
                    │                                                      │
                    │  impl-orchestrator                                   │
                    │       ↓                                              │
                    │  impl-frontend / impl-backend (enriquecimento)      │
                    │       ↓                                              │
                    │  impl-executor (escreve código)                     │
                    │       ↓                                              │
                    │  impl-reviewer                                      │
                    │       ↓                                              │
                    │  qa-orchestrator → qa-executor                       │
                    │                                                      │
                    │  → Produz: {slug}-app/                              │
                    └──────────────────────┬──────────────────────────────┘
                                           │
                    ┌──────────────────────▼──────────────────────────────┐
                    │              FASE: EVOLVING                          │
                    │                                                      │
                    │  evolving-router                                     │
                    │       ├── → briefing (reusa agentes de briefing)    │
                    │       ├── → modeling (reusa agentes de lente)       │
                    │       ├── → sdd (reusa agentes de SDD)             │
                    │       └── → fix direto                              │
                    │  evolving-feature / evolving-bugfix                  │
                    │                                                      │
                    └─────────────────────────────────────────────────────┘

        TRANSVERSAIS (atuam em qualquer fase):
        ├── brain-map (atualiza mapa do Brain)
        ├── claude-md-generator (gera/atualiza CLAUDE.md por subpasta)
        ├── git-ops (commits, push, PR com human-gate)
        ├── gap-radar (lacunas entre fases)
        └── self-improve (auto-melhoria do plugin)

        LOOPS (o fluxo NÃO é linha reta — são dois loops aninhados):
        ├── Loop interno SDD: Recorte → Spec → Decisões Locais → Plano
        │   → Fatias → Tasks → Testes → Código → descoberta → volta ao nível certo
        └── Loop externo SDD ↔ Pipeline Macro: descoberta no SDD → revisão
            de lente → atualização da pipeline macro → propagação para fatias afetadas
```

---
