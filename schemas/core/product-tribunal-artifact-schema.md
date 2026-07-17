# Schema: core/product-tribunal/ — Product Tribunal Artifact

**Tipo:** Schema canonico para artefatos materializados pelo agente `product-tribunal` em `core/product-tribunal/`.
**Introduzido em:** v1.55.0
**Consumidor primario:** `product-tribunal` (escritor); `briefing-ingest --from-core` (destila no briefing via `/canonize`, quando o operador escolhe um substrato); `briefing-foresight` (sugere a composicao); `wave-reviewer` + `spec-reviewer` (quando um substrato e canonizado).
**Skill de metodologia:** `skills/product-tribunal-board/SKILL.md` (fonte da verdade do roster, da disciplina critica e da gramatica da rodada).
**Skills protocolares consumidas pelo escritor:** as 7 skills de disciplina (`product-strategy-authority`, `business-model-authority`, `market-positioning-authority`, `gtm-growth-authority`, `jtbd-customer-authority`, `risk-governance-authority`, `adversary-premortem-authority`).

---

## Header canonico (frontmatter obrigatorio)

Todo arquivo em `core/product-tribunal/**/*.md` declara header especializado. O header base de `core_artifact` (10 campos) e reconhecido pelo hook `brain_reverse_link_hook.py` (que remapeia a pasta via `CANONICAL_TOPIC_REMAP["product-tribunal"] = "product_tribunal"`) e **nao e re-injetado** porque o header ja declara `canonical_topic`/`core_artifact_id`; o hook apenas atualiza `last_updated_at`. Os campos especificos abaixo sao escritos pelo template/agente.

```yaml
---
core_artifact_id: "product-tribunal-{run-id}-{discriminator}-{nanoid-curto}"
canonical_topic: "product_tribunal"              # remap product-tribunal -> product_tribunal (v1.55.0+)
file_kind: "tribunal_readme | tribunal_roster | tribunal_authority_analysis | tribunal_verdict"
tribunal_run_id: "2026-07-17T14-32-09Z"          # fs-safe: get_timestamp.py, +00:00 -> Z, ':' -> '-'
critique_target:                                  # o substrato criticado nesta rodada
  path: "core/product-vision/"                    # default; parametrizavel (outro core/ ou o briefing)
  kind: "product_vision | briefing | core_substrate"
  version: "X.Y.Z"                                # briefing.version no momento da leitura do alvo
non_binding_upstream: true                        # invariante — nao congela decisao (gates congelam)
immutable_run: true                               # invariante — rodadas datadas nao sofrem refresh in-place
# --- campos so em tribunal_roster e tribunal_verdict ---
authorities_activated: []                         # authority_id[] convocados nesta rodada
authorities_dismissed: []                         # authority_id[] dispensados + justificativa (auditavel)
# --- campos so em tribunal_authority_analysis ---
authority_id: "product-strategy | business-model | market-positioning | gtm-growth | jtbd-customer | risk-governance | adversary-premortem"
authority_index: 1                                # 1..7 (ordem canonica do roster)
findings:                                          # os achados desta autoridade (os tres selos por achado)
  - id: "F1"
    anchor: "core/product-vision/...#secao ou citacao"
    severity: "critical | high | medium | low"
    horizon: "short | medium | long"
    # trade_off e recommended_revision vivem na prosa do card de achado
# --- campos so em tribunal_verdict ---
findings_ledger_count: 0                          # total de achados da rodada (severidade x horizonte)
readiness_verdict: "advance | iterate"            # o veredito de prontidao (so no _verdict.md)
# --- campos base de core_artifact (reconhecidos pelo hook; nao re-injetados) ---
type: core_artifact
core_kind: freeform
created_at: "ISO-8601"
last_updated_at: "ISO-8601"
briefing_version_at_creation: "X.Y.Z"
briefing_version_at_last_update: "X.Y.Z"
pointed_from_briefing: false                      # PARA na materializacao; vira true so apos /canonize do substrato
pointed_from_anchors: []
---
```

**Header especifico de `README.md`** (orientacao do topic, na raiz de `core/product-tribunal/`):

```yaml
---
core_artifact_id: "product-tribunal-readme-{nanoid-curto}"
canonical_topic: "product_tribunal"
file_kind: "tribunal_readme"
immutable_run: true
non_binding_upstream: true
# ... campos base de core_artifact ...
---
```

## Estrutura canonica de pasta `core/product-tribunal/`

```
core/product-tribunal/                                       # topic canonico FIXO
├── README.md                                                # file_kind: tribunal_readme (orientacao + historico de rodadas)
└── product-tribunal-{run-id}/                               # UMA por invocacao; datada e imutavel
    ├── _roster.md                                            # file_kind: tribunal_roster (a convocacao aprovada)
    ├── authority-01-product-strategy.md                     # file_kind: tribunal_authority_analysis
    ├── authority-02-business-model.md
    ├── ...                                                   # uma por autoridade ativada (ordem canonica 01-07)
    ├── authority-07-adversary-premortem.md
    └── _verdict.md                                           # file_kind: tribunal_verdict (sintese + veredito de prontidao)
```

- **Rodadas datadas e imutaveis** — cada invocacao cria uma pasta nova `product-tribunal-{run-id}/`; nunca refresh in-place (divergencia intencional das capacidades transversais irmas). O `README.md` do topic lista as rodadas.
- **Sem `AGENTS.md`/`CLAUDE.md` nas pastas** — `_roster.md` e o indice da rodada. Evita o guard `substrate_filename_violation` e a injecao de header espuria.
- **Gatilho P17 de 50kB por substrato** — se um `authority-NN-*.md` estourar, fragmenta por P19 (eixo `parts` recursivo), permanecendo dentro da mesma pasta de rodada.

## Regras de validacao

1. **Header especializado obrigatorio** em todos os arquivos (declarando `canonical_topic: product_tribunal`), para o hook nao injetar header duplicado.
2. **`non_binding_upstream: true` e `immutable_run: true` invariantes** — o Tribunal NUNCA congela decisao e NUNCA sobrescreve rodada. Header divergente = bug bloqueante.
3. **`critique_target` obrigatorio** — o Tribunal critica um alvo; sem referencia ao alvo (path + kind + version), o substrato e orfao. Ausencia = finding `tribunal_target_missing` severidade `high`.
4. **`_roster.md` presente e primeiro** — toda rodada declara a convocacao (autoridades ativadas + dispensadas + porque). Ausencia = finding `tribunal_roster_missing` severidade `high`.
5. **Adversary sempre ativado** — `authorities_activated` DEVE conter `adversary-premortem`. Ausencia = finding `tribunal_no_adversary` severidade `medium` (o piso adversarial e inviolavel — anti-camara-de-eco).
6. **`_verdict.md` presente e por ultimo** — toda rodada destila um veredito com `readiness_verdict` (`advance`/`iterate`). Ausencia = finding `tribunal_verdict_missing` severidade `medium`.
7. **Tres selos por achado** — todo `finding` em `tribunal_authority_analysis` carrega `anchor` + `severity` + `horizon`, e o card em prosa carrega `trade-off` + `recommended_revision`. Achado sem ancora ou sem os tres selos = finding `tribunal_finding_unanchored` severidade `medium`.
8. **Autoridade nao-generica** — cada `tribunal_authority_analysis` ancora em frameworks canonicos (negrito) da sua disciplina + municao de dominio do alvo. Critica generica = finding `tribunal_authority_generic` severidade `medium`.
9. **`pointed_from_briefing: true` so apos `/canonize`** do substrato escolhido pelo operador. Edicao manual = finding critico `unauthorized_canonization`.

## Edges materializados pelo grafo

Quando `product-tribunal` aciona `/brain-map rebuild`:

- `core_artifact` node para cada arquivo em `core/product-tribunal/{run-id}/`.
- `derived_from` edges: `authority-NN-*.md` -> `_roster.md` (as criticas derivam da convocacao); `_verdict.md` -> `authority-NN-*.md` (o veredito deriva das criticas).
- `sibling_of` edges entre as `authority-NN-*.md` da mesma rodada.
- `references` de `core/product-tribunal/{run-id}/` -> `critique_target.path` (a rodada referencia o alvo criticado).
- `cohesive_sets[cs-...]` se fragmentacao P19 ativa numa `authority-NN-*.md`.

Quando `/canonize core/product-tribunal/{run-id}/{substrato}.md` executa (ato humano, seletivo):

- `empirical_anchor` edges (forward) de `briefing/parts/{file}.md#secao -> core/product-tribunal/{run-id}/{substrato}.md`.
- `empirical_anchor_reverse` edges (via `pointed_from_anchors[]`).

## Compatibilidade com schemas existentes

Este schema **especializa** `schemas/core/core-artifact-schema.md`:
- Herda todos os campos base.
- Adiciona campos especificos: `file_kind`, `tribunal_run_id`, `critique_target`, `non_binding_upstream`, `immutable_run`, `authorities_activated`, `authorities_dismissed`, `authority_id`, `authority_index`, `findings`, `findings_ledger_count`, `readiness_verdict`.
- Especializa `canonical_topic` para `product_tribunal`.
- Compativel com hook `brain_reverse_link_hook.py` via `CANONICAL_TOPIC_REMAP`.

## Referencias cruzadas

- **Schema pai:** `schemas/core/core-artifact-schema.md`.
- **Skill de metodologia:** `skills/product-tribunal-board/SKILL.md`.
- **Skills de disciplina consumidas:** as 7 `skills/*-authority/SKILL.md`.
- **Agente escritor:** `agents/briefing/product-tribunal.md`.
- **Templates:** `templates/core/product-tribunal-readme.md`, `templates/core/product-tribunal-roster.md`, `templates/core/product-tribunal-authority.md`, `templates/core/product-tribunal-verdict.md`.
- **Protocolos:** `_core/CORE_FOLDER_PROTOCOL.md`, `_core/COHESIVE_FRAGMENTATION_PROTOCOL.md`, `_core/TIMESTAMP_PROTOCOL.md`, `_core/EMPIRICAL_PROTOCOL.md`.
- **Canonizacao:** `skills/canonize/SKILL.md`.
