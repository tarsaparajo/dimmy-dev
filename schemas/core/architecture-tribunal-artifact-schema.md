# Schema: core/architecture-tribunal/ — Architecture Tribunal Artifact

**Tipo:** Schema canonico para artefatos materializados pelo agente `architecture-tribunal` em `core/architecture-tribunal/`.
**Introduzido em:** v1.56.0
**Consumidor primario:** `architecture-tribunal` (escritor); `briefing-ingest --from-core` (destila via `/canonize`, quando o operador escolhe um substrato); `briefing-foresight`; `wave-reviewer` + `spec-reviewer` (quando um substrato e canonizado).
**Skills de metodologia:** `skills/tribunal-protocol/SKILL.md` (motor: disciplina critica, gramatica da rodada, strategic-intent gate, veredito) + `skills/architecture-tribunal-board/SKILL.md` (roster tecnico).
**Skills de disciplina consumidas pelo escritor:** as 5 skills de disciplina (`harness-architecture-authority`, `system-integration-authority`, `reliability-failure-authority`, `cost-unit-economics-authority`, `adversary-architecture-authority`).

---

## Header canonico (frontmatter obrigatorio)

Todo arquivo em `core/architecture-tribunal/**/*.md` declara header especializado. O header base de `core_artifact` e reconhecido pelo hook `brain_reverse_link_hook.py` (que remapeia a pasta via `CANONICAL_TOPIC_REMAP["architecture-tribunal"] = "architecture_tribunal"`) e **nao e re-injetado** (o header ja declara `canonical_topic`/`core_artifact_id`; o hook so atualiza `last_updated_at`).

```yaml
---
core_artifact_id: "architecture-tribunal-{run-id}-{discriminator}-{nanoid-curto}"
canonical_topic: "architecture_tribunal"         # remap architecture-tribunal -> architecture_tribunal (v1.56.0+)
file_kind: "tribunal_readme | tribunal_roster | tribunal_strategic_intent | tribunal_authority_analysis | tribunal_verdict"
tribunal_run_id: "2026-07-17T14-32-09Z"          # fs-safe: get_timestamp.py, +00:00 -> Z, ':' -> '-'
critique_target:                                  # o substrato criticado nesta rodada (cadeia de resolucao do board)
  path: "core/architecture-vision/"               # default; fallback harness/+system-planes/; fallback product-vision/
  kind: "architecture_vision | harness_system | product_vision | core_substrate"
  version: "X.Y.Z"                                # briefing.version no momento da leitura
non_binding_upstream: true                        # invariante — nao congela decisao (gates congelam)
immutable_run: true                               # invariante — rodadas datadas nao sofrem refresh in-place
superseded_items: []                            # v1.90.0+ — a UNICA excecao admitida a imutabilidade,
                                                #   porque NAO altera o conteudo: aponta para fora dele.
                                                #   [{item_ref, superseded_by: "_errata.md#{ancora}"}]
                                                #   Sem ela, quem abre a rodada DIRETAMENTE (o caso natural,
                                                #   ja que e ela que as arestas citam) le o item errado e nao
                                                #   tem como saber que existe correcao.
                                                #   Ver `_core/CORE_FOLDER_PROTOCOL.md#errata-de-rodada-imutavel-v1900`.
# --- campos so em tribunal_roster e tribunal_verdict ---
authorities_activated: []                         # authority_id[] convocados
authorities_dismissed: []                         # authority_id[] dispensados + justificativa (auditavel)
# --- campos so em tribunal_strategic_intent (ecoados em tribunal_verdict) ---
strategic_forks:                                  # bifurcacoes estrategicas capturadas no gate (forks tecnicos)
  - id: "F1"
    title: "simplicidade vs optionality de arquitetura"
    detection: "explicit | quasi_explicit | implicit | strategic_recommended"
    anchor: "core/architecture-vision/...#secao"
    options: ["simple-first", "optionality-first"]
    recommended: "simple-first"
    chosen: "simple-first"
    decided_by: "operator | most_defensible_default"
    risk: "low | medium | high"
    sensitive_authorities: ["harness-architecture", "reliability-failure"]
strategic_line_chosen: "resumo da linha estrategica que a critica seguiu"
declared_assumptions:
  - fork_id: "F3"
    assumed: "..."
    rationale: "..."
    flagged: true
# --- campos so em tribunal_authority_analysis ---
authority_id: "harness-architecture | system-integration | reliability-failure | cost-unit-economics | adversary-architecture"
authority_index: 1                                # 1..5 (ordem canonica do roster)
findings:
  - id: "F1"
    anchor: "core/architecture-vision/...#secao"
    severity: "critical | high | medium | low"
    horizon: "short | medium | long"
    # trade_off e recommended_revision vivem na prosa do card de achado
# --- campos so em tribunal_verdict ---
findings_ledger_count: 0
readiness_verdict: "advance | iterate"
# --- campos base de core_artifact (reconhecidos pelo hook; nao re-injetados) ---
type: core_artifact
core_kind: freeform
created_at: "ISO-8601"
last_updated_at: "ISO-8601"
briefing_version_at_creation: "X.Y.Z"
briefing_version_at_last_update: "X.Y.Z"
pointed_from_briefing: false                      # PARA na materializacao; vira true so apos /canonize
pointed_from_anchors: []
---
```

**Header especifico de `README.md`** (orientacao do topic): igual ao acima com `file_kind: "tribunal_readme"` + `immutable_run: true` + `non_binding_upstream: true` + campos base.

## Campos obrigatorios por `file_kind` (v1.91.0+)

O header acima e **um so**, mas os arquivos que ele governa **nao sao da mesma especie**. O `README.md` do topico e um **indice vivo** — ele existe antes da primeira rodada, sobrevive a todas e e reescrito a cada nova; a rodada e um **artefato datado e imutavel**. Cobrar do README os campos da rodada obriga o agente a **inventar** um `{run_id}` para um arquivo que nao pertence a rodada nenhuma, e a declarar `immutable_run: true` num arquivo que e reescrito por contrato — duas afirmacoes falsas gravadas por obediencia ao schema.

O inverso e pior: como nada declarava a obrigatoriedade **por especie**, um arquivo de rodada podia omitir o campo que o torna auditavel e passar, porque o schema tratava tudo como opcional na pratica.

A regra: **`obrigatorio` significa obrigatorio para aquele `file_kind`, e `n/a` significa que o campo NAO deve ser declarado** — nao que possa ficar vazio. Campo declarado vazio e ruido que o proximo leitor interpreta como lacuna.

| Campo | `tribunal_readme` | `tribunal_roster` | `tribunal_strategic_intent` | `tribunal_authority_analysis` | `tribunal_verdict` |
|---|---|---|---|---|---|
| `tribunal_run_id` | **n/a** (o README precede as rodadas) | obrigatorio | obrigatorio | obrigatorio | obrigatorio |
| `critique_target` | n/a | obrigatorio | obrigatorio | obrigatorio | obrigatorio |
| `immutable_run` | **`false`** (o indice e reescrito a cada rodada) | `true` | `true` | `true` | `true` |
| `authorities_activated` / `authorities_dismissed` | n/a | **obrigatorio** | n/a | n/a | opcional (eco) |
| `strategic_forks` / `strategic_line_chosen` / `declared_assumptions` | n/a | n/a | **obrigatorio** | n/a | n/a |
| `authority_id` / `authority_index` | n/a | n/a | n/a | **obrigatorio** | n/a |
| `findings` / `findings_ledger_count` | n/a | n/a | n/a | **obrigatorio** (pode ser `[]`) | obrigatorio (consolidado) |
| `readiness_verdict` | n/a | n/a | n/a | n/a | **obrigatorio** |
| `non_binding_upstream` | obrigatorio | obrigatorio | obrigatorio | obrigatorio | obrigatorio |

**Campos base de `core_artifact`** (`type`, `core_kind`, `created_at`, `last_updated_at`, `briefing_version_at_*`, `pointed_from_*`) sao obrigatorios em **todos** os `file_kind` — sao do artefato, nao da rodada.

**`superseded_items[]`** e sempre **opcional** e so aparece quando ha errata: e a unica excecao admitida a imutabilidade, porque aponta para fora do conteudo em vez de altera-lo.

---

## Estrutura canonica de pasta `core/architecture-tribunal/`

```
core/architecture-tribunal/                                  # topic canonico FIXO
├── README.md                                                # file_kind: tribunal_readme
└── architecture-tribunal-{run-id}/                          # UMA por invocacao; datada e imutavel
    ├── _roster.md                                            # file_kind: tribunal_roster
    ├── _strategic-intent.md                                 # file_kind: tribunal_strategic_intent (so quando houve forks)
    ├── authority-01-harness-architecture.md                 # file_kind: tribunal_authority_analysis
    ├── authority-02-system-integration.md
    ├── ...                                                  # uma por autoridade ativada (ordem canonica 01-05)
    ├── authority-05-adversary-architecture.md
    └── _verdict.md                                          # file_kind: tribunal_verdict
```

- **Rodadas datadas e imutaveis;** nunca refresh in-place. Sem `AGENTS.md`/`CLAUDE.md` nas pastas (`_roster.md` e o indice). Gatilho P17 de 50kB por substrato -> fragmenta por P19 na mesma pasta de rodada.

## Regras de validacao

1. **Header especializado obrigatorio** (declarando `canonical_topic: architecture_tribunal`).
2. **`non_binding_upstream: true` e `immutable_run: true` invariantes.**
3. **`critique_target` obrigatorio** (path + kind + version) — ausencia = finding `tribunal_target_missing` severidade `high`.
4. **`_roster.md` presente e primeiro** — ausencia = `tribunal_roster_missing` (`high`).
5. **Adversary sempre ativado** — `authorities_activated` DEVE conter `adversary-architecture`. Ausencia = `tribunal_no_adversary` (`medium`).
6. **`_verdict.md` presente e por ultimo** com `readiness_verdict` — ausencia = `tribunal_verdict_missing` (`medium`).
7. **Tres selos por achado** (anchor + severity + horizon; trade-off + recommended_revision na prosa) — falta = `tribunal_finding_unanchored` (`medium`).
8. **Autoridade nao-generica** — cada `tribunal_authority_analysis` ancora em frameworks canonicos (9 dimensions / 14 planes / T.4-T.5 / EDD) — critica generica = `tribunal_authority_generic` (`medium`).
9. **`pointed_from_briefing: true` so apos `/canonize`** — edicao manual = `unauthorized_canonization` (`critical`).
10. **Linha estrategica capturada quando ha forks** — `_strategic-intent.md` com `strategic_line_chosen` + `strategic_forks[]`; forks abertos viram `declared_assumptions[]`. Forks detectados sem linha = `tribunal_strategic_line_missing` (`medium`).

## Edges materializados pelo grafo

`derived_from` (`authority-NN` -> `_roster`; `_verdict` -> `authority-NN`), `sibling_of` (entre `authority-NN`), `references` (a rodada -> `critique_target.path`), `cohesive_sets` se P19. Apos `/canonize`: `empirical_anchor` (+reverse).

## Compatibilidade

Este schema **especializa** `schemas/core/core-artifact-schema.md` (mesma familia do `product-tribunal-artifact-schema.md`): herda os campos base, adiciona os campos do tribunal (identicos ao Product Tribunal, incluindo os do strategic-intent gate), especializa `canonical_topic` para `architecture_tribunal`, e e compativel com o hook via `CANONICAL_TOPIC_REMAP`. Os `file_kind` e os findings genericos (`tribunal_*`) sao compartilhados com o Product Tribunal (motor comum `tribunal-protocol`).

## Referencias cruzadas

- **Schema pai:** `schemas/core/core-artifact-schema.md`. **Schema irmao:** `schemas/core/product-tribunal-artifact-schema.md`.
- **Motor:** `skills/tribunal-protocol/SKILL.md`. **Board (roster):** `skills/architecture-tribunal-board/SKILL.md`.
- **Skills de disciplina consumidas:** as 5 `skills/*-authority/SKILL.md` tecnicas.
- **Agente escritor:** `agents/briefing/architecture-tribunal.md`.
- **Templates:** `templates/core/architecture-tribunal-{readme,roster,strategic-intent,authority,verdict}.md`.
- **Protocolos:** `_core/CORE_FOLDER_PROTOCOL.md`, `_core/COHESIVE_FRAGMENTATION_PROTOCOL.md`, `_core/TIMESTAMP_PROTOCOL.md`, `_core/EMPIRICAL_PROTOCOL.md`.
- **Canonizacao:** `skills/canonize/SKILL.md`.

## Linhagem entre rodadas (v1.103.0+)

Uma rodada datada e **imutavel**, e isso e o formato — nao um limite. O que faltava nao era poder reescrever: era **vocabulario para a relacao entre duas rodadas**.

Medido: uma segunda rodada abriu declarando *"14 de 15 gaps da rodada anterior fechados"* — uma afirmacao substancial, verificavel, e **sem nenhum campo onde morar**. Ela ficou em prosa, invisivel para o grafo, para o rollup e para qualquer consulta. E uma superacao **parcial** (uma rodada nova cobrindo 3 dos 16 estagios da anterior) era **ilegivel**: nada distinguia *"esta rodada substitui aquela"* de *"esta rodada cobre um pedaco daquela e o resto continua valendo"*.

```yaml
previous_run: string | null      # a rodada anterior do MESMO tema (linhagem simples)
supersedes_run: string | null    # a rodada que esta substitui
supersedes_scope: total | partial | null   # obrigatorio quando `supersedes_run`
superseded_areas: [string]       # obrigatorio quando `supersedes_scope: partial`
                                 #   — as areas efetivamente cobertas
reconfirmed_findings: integer | null   # quantos achados da anterior esta rodada
                                 #   RECONFERIU (nao "fechou" — ver abaixo)
```

**`supersedes_scope: partial` e o campo que se paga.** Sem ele, a unica leitura possivel de `supersedes_run` e total — e uma rodada que cobriu 3 de 16 estagios seria lida como tendo aposentado os outros 13, que continuam sendo a melhor informacao disponivel. **A superacao parcial e o caso comum**, nao o excepcional: rodadas novas nascem de um recorte que ficou urgente, quase nunca de uma varredura completa.

**`reconfirmed_findings` conta RECONFERENCIA, nunca fechamento.** A distincao e a mesma que a v1.98.0 estabeleceu para o canal de achados: *"a rodada nova olhou e o achado continua valendo"* e informacao; *"o achado foi fechado"* e uma afirmacao sobre trabalho feito, e ela pertence a `closes_findings[]` no artefato que o fechou. Conflar as duas produz o viés otimista que a medicao de campo ja pegou uma vez — **33% de falso-fechado** quando a reconciliacao foi por vocabulario em vez de por citacao nominal.

> **Fronteira com `superseded_items[]` (v1.90.0).** Aquele campo e **errata dentro de UMA rodada** — o item X desta rodada corrige o item Y desta mesma rodada. Este bloco e a relacao **entre** rodadas. Sao relacoes diferentes com nomes parecidos, e conflalas faz a errata parecer superacao.

> **`supersedes_run` aceita run-id E caminho (v1.108.0+).** O campo se chama `_run`, este schema o descreve como *"a rodada que esta substitui"*, e ate a v1.107.0 o motor o resolvia **exclusivamente como caminho de arquivo** — entao um valor legitimo como `solution-design-2026-08-03T21-30-12Z` (o nome do diretorio da rodada) quebrava.
>
> O self-test nao pegava porque **o fixture escreveu um caminho**: ele exercitou a forma que o motor aceita em vez da forma que este schema documenta (`_core/SCHEMA_FIXTURE_INVARIANT.md`).
>
> A resolucao agora aceita as duas: valor com `/` ou `.md` e tratado como caminho; caso contrario e resolvido como **run-id irmao** (`{diretorio-da-rodada-corrente}/{run-id}.md`). **O nome do campo e a documentacao que o operador le primeiro** — e ele diz "rodada".

**Aresta derivada:** `supersedes_run` materializa `supersedes` (tipo ja canonico) da rodada nova para a anterior — o que torna a linhagem consultavel pelo grafo em vez de legivel apenas por quem abrir os dois arquivos.
