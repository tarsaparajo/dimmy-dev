---
core_artifact_id: solution-design-readme-{nanoid}
canonical_topic: "solution_design"
type: core_artifact
core_kind: freeform
file_kind: solution_design_readme
immutable_run: true
non_binding_upstream: true
created_at: "{timestamp}"
last_updated_at: "{timestamp}"
briefing_version_at_creation: "{briefing_version}"
briefing_version_at_last_update: "{briefing_version}"
pointed_from_briefing: false
pointed_from_anchors: []
---

# Solution Design — {project_name}

> **README do topic `core/solution-design/`** (orientacao; nao ha `AGENTS.md` nas pastas — o substrato de cada rodada e o `_solution-design.md`).
> **Materializado por:** `solution-design-writer`.
> **Skill fonte:** `solution-design-method`.
> **Estado:** material de trabalho **NAO-canonico** (`pointed_from_briefing: false`).

## O que e esta pasta

Decupagens tecnicas de **feature/algoritmo** — o `solution-design-writer` recebe uma feature de substancia tecnica nao-trivial e a decupa em quatro stages: **S1 viabilidade** (espaco de tecnicas + restricoes duras + risco + veredito go/no-go), **S2 arquitetura da solucao** (a decupagem em stages nomeados com contrato de fronteira + invariante), **S3 desenho de algoritmo** (tecnica + alternativas + trade-offs + pseudocodigo por stage) e **S4 spec tecnica** (acceptance criteria + metricas de qualidade + budgets + metodo de avaliacao). Existe para que a modelagem nao deixe a brecha de uma feature sub-especificada.

- **Namespace per-feature** — cada feature decupada tem sua subpasta `{capability}/`; cada invocacao cria uma rodada datada e imutavel `solution-design-{run-id}/`.
- **Uma altitude abaixo de architecture-vision** — architecture-vision e macro (o produto inteiro); solution-design e uma feature. Um produto tem UMA architecture-vision e MUITAS solution-designs.
- **Distinto do completeness-audit** — aquele AUDITA (acha o essencial-ausente, defere o "como" ao DAG); este CONSTROI (produz o "como").
- **A capacidade para na materializacao.** A decupagem e nao-vinculante (os gates congelam); o operador decide canonizar (`/canonize`), aplicar ou descartar. Os stages que sao eixos de modelagem ficam **deferidos ao DAG**, nao decididos.

## Capabilities decupadas

| Capability | Rodada (run-id) | Feature | Veredito S1 | Stages | Data |
|------------|-----------------|---------|-------------|--------|------|
| `{capability}` | `solution-design-{run_id}` | {feature_statement} | {go\|no_go\|go_with_conditions} | {N} | {timestamp} |

## O que fazer com uma rodada (decisao do operador)

Canonizar (`/canonize core/solution-design/{capability}/{run-id}/...`) para que as lentes consumidoras (L4/L10/L13 primarias; L1/L21/L8/L2 secundarias) leiam a decupagem como input; absorver no briefing (`/ingest`); ou descartar. Os stages deferidos ao DAG serao decididos pelas lentes da modelagem.
