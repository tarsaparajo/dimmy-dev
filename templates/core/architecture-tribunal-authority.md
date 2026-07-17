---
core_artifact_id: architecture-tribunal-{run_id}-authority-{NN}-{authority_id}-{nanoid}
canonical_topic: "architecture_tribunal"
type: core_artifact
core_kind: freeform
file_kind: tribunal_authority_analysis
tribunal_run_id: "{run_id}"
authority_id: "{authority_id}"
authority_index: {NN}
critique_target:
  path: "{target_path}"
  kind: "{architecture_vision | harness_system | product_vision | core_substrate}"
  version: "{target_version}"
findings:
  - id: "F1"
    anchor: "{path-ou-secao-do-alvo}"
    severity: "{critical | high | medium | low}"
    horizon: "{short | medium | long}"
non_binding_upstream: true
immutable_run: true
created_at: "{timestamp}"
last_updated_at: "{timestamp}"
briefing_version_at_creation: "{briefing_version}"
briefing_version_at_last_update: "{briefing_version}"
pointed_from_briefing: false
pointed_from_anchors: []
---

# Authority {NN} — {nome_da_autoridade}  `[{lente}]`

> **Critica do Architecture Tribunal por esta autoridade** — uma lente tecnica senior sobre o design implicado pelo alvo. Nao e o veredito; e uma das criticas que o alimentam. Ver `_roster.md` e `_verdict.md`.

## Como esta autoridade pensa

- **Lente:** {o angulo em uma linha}.
- **Heuristica:** {como raciocina}.
- **Frameworks-ancora aplicados:** {frameworks canonicos — em negrito no corpo abaixo (9 dimensions / 14 planes / T.4-T.5 / EDD)}.
- **Vocabulario canonico:** {termos da disciplina usados}.
- **Foco de ataque:** {o que esta lente tenta expor}.

## Linha estrategica sob a qual critica

{A linha do `_strategic-intent.md` que esta critica assume, em uma linha — a critica e condicional a ela.}

## O que esta forte (calibracao — 1 a 2 linhas)

{O que a arquitetura acerta neste territorio. Curto. So para calibrar.}

## Achados

### Achado F1 — {titulo curto e afiado}

**Ancora:** {a afirmacao / secao / decisao do alvo que este achado contesta}.

**Critica:** {o que esta errado, fragil ou arriscado — ancorado num framework canonico em **negrito**, com o modo de falha concreto}.

**Severidade:** `{severity}`   ·   **Horizonte:** `{horizon}`   ·   **Trade-off:** {o que se ganha na direcao atual vs o que se paga — over vs under-engineering}.

**Revisao recomendada:** {a mudanca concreta OU a decisao de arquitetura a reabrir — acionavel}.

### Achado F2 — {...}

{... mesmo formato ...}

## Veredito desta lente (criterio de saida)

{O veredito desta autoridade em 1 a 3 linhas — o que so esta lente conclui, conforme o criterio de saida da sua disciplina.}
