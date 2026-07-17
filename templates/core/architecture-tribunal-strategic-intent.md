---
core_artifact_id: architecture-tribunal-{run_id}-strategic-intent-{nanoid}
canonical_topic: "architecture_tribunal"
type: core_artifact
core_kind: freeform
file_kind: tribunal_strategic_intent
tribunal_run_id: "{run_id}"
critique_target:
  path: "{target_path}"
  kind: "{architecture_vision | harness_system | product_vision | core_substrate}"
  version: "{target_version}"
strategic_forks:
  - id: "F1"
    title: "{titulo do fork tecnico}"
    detection: "{explicit | quasi_explicit | implicit | strategic_recommended}"
    anchor: "{alvo#secao}"
    options: ["{opcao a}", "{opcao b}"]
    recommended: "{opcao}"
    chosen: "{opcao}"
    decided_by: "{operator | most_defensible_default}"
    risk: "{low | medium | high}"
    sensitive_authorities: ["{authority_id}", "{authority_id}"]
strategic_line_chosen: "{resumo em uma linha da intencao arquitetural escolhida}"
declared_assumptions:
  - fork_id: "{Fn}"
    assumed: "{opcao mais defensavel adotada}"
    rationale: "{racional ancorado no alvo}"
    flagged: true
non_binding_upstream: true
immutable_run: true
created_at: "{timestamp}"
last_updated_at: "{timestamp}"
briefing_version_at_creation: "{briefing_version}"
briefing_version_at_last_update: "{briefing_version}"
pointed_from_briefing: false
pointed_from_anchors: []
---

# Linha estrategica capturada — {run_id}

> **A intencao arquitetural do operador, capturada no gate ANTES da critica.** Ha varias linhas validas (simplicidade vs optionality, custo vs resiliencia, autonomia agentica vs controle); a arquitetura serve ao produto do operador. As autoridades criticam **ao longo desta linha**; as suposicoes declaradas (forks abertos) sao tratadas como **premissa**. Nao-vinculante — os gates (Architecture, Stack) congelam.

## Bifurcacoes decididas

### Fork F1 — {titulo}  `[{classe de deteccao}]`

- **Ancora:** {a afirmacao / secao do alvo que abre a bifurcacao}.
- **Opcoes:** (a) {linha A} — {consequencia tecnica}. (b) {linha B} — {consequencia tecnica}.
- **Recomendacao (autarquia):** {opcao} — {racional ancorado no alvo}.
- **Linha escolhida:** **{opcao}**  ·  **por:** {operador | opcao mais defensavel}.
- **Risco:** `{low | medium | high}`  ·  **Trade-off:** {o que se ganha na direcao escolhida vs o que se paga}.
- **Autoridades sensiveis:** [{NN}, {MM}] — criticam em direcoes opostas conforme esta escolha.

## Suposicoes declaradas (forks deixados abertos pelo operador)

| Fork | Opcao mais defensavel adotada | Racional |
|------|-------------------------------|----------|
| {Fn} | {opcao} | {racional} |

> Cada autoridade sensivel abre a sua critica declarando a linha sob a qual critica. O Adversary pode atacar a propria linha escolhida. O `_verdict.md` repete estas suposicoes em `## Suposicoes declaradas`.
