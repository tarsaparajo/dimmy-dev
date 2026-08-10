# Schema: core/completeness-audit/ — Completeness Audit Artifact

**Tipo:** Schema canonico para artefatos materializados pelo agente `completeness-audit` em `core/completeness-audit/`.
**Introduzido em:** v1.56.0
**Consumidor primario:** `completeness-audit` (escritor); `briefing-ingest --from-core` (quando o operador canoniza um relatorio); `wave-reviewer`/`spec-reviewer` (quando canonizado); `lens-02-requirements` (le os requisitos elicitados como insumo, apos canonizacao).
**Skill de metodologia:** `skills/completeness-audit-method/SKILL.md` (fonte da verdade: classes de gap, elicitacao, regua P0/P1/P2, deferral ao DAG, adaptacao de registro).

---

## Header canonico (frontmatter obrigatorio)

Todo arquivo em `core/completeness-audit/**/*.md` declara header especializado. O header base de `core_artifact` e reconhecido pelo hook `brain_reverse_link_hook.py` (que remapeia via `CANONICAL_TOPIC_REMAP["completeness-audit"] = "completeness_audit"`) e **nao e re-injetado** (o header ja declara `canonical_topic`/`core_artifact_id`; o hook so atualiza `last_updated_at`).

```yaml
---
core_artifact_id: "completeness-audit-{run-id}-{discriminator}-{nanoid-curto}"
canonical_topic: "completeness_audit"            # remap completeness-audit -> completeness_audit (v1.56.0+)
file_kind: "completeness_readme | completeness_report"
audit_run_id: "2026-07-17T14-32-09Z"             # fs-safe: get_timestamp.py, +00:00 -> Z, ':' -> '-'
audit_target:                                     # o substrato auditado
  path: "core/product-vision/"                    # default; parametrizavel (briefing ou outro core/)
  kind: "product_vision | briefing | core_substrate"
  version: "X.Y.Z"                               # briefing.version no momento da leitura
target_register: "product_vision | briefing"      # o registro em que as propostas sao escritas (adaptado ao alvo)
non_binding_upstream: true                        # invariante — proposta, nao decisao (os gates congelam)
immutable_run: true                               # invariante — rodadas datadas nao sofrem refresh in-place
superseded_items: []                            # v1.90.0+ — a UNICA excecao admitida a imutabilidade,
                                                #   porque NAO altera o conteudo: aponta para fora dele.
                                                #   [{item_ref, superseded_by: "_errata.md#{ancora}"}]
                                                #   Sem ela, quem abre a rodada DIRETAMENTE (o caso natural,
                                                #   ja que e ela que as arestas citam) le o item errado e nao
                                                #   tem como saber que existe correcao.
                                                #   Ver `_core/CORE_FOLDER_PROTOCOL.md#errata-de-rodada-imutavel-v1900`.
# --- campos so em completeness_report ---
gaps:                                              # os gaps essenciais-mas-ausentes detectados
  - id: "G1"
    gap_class: "implied-and-required | missing-capability | missing-journey | missing-affordance | silent-edge-path | unstated-nfr"
    priority: "P0 | P1 | P2"                       # P0 = decisao de produto (hard gate); P1 = default destacado; P2 = polimento
    anchor: "core/product-vision/...#secao"        # a afirmacao do alvo que implica o gap
    elicited_requirements:                         # os requisitos latentes destrinchados
      - statement: "O sistema DEVE ..."            # enunciado explicito, ancorado
        req_kind: "functional | journey | ux | nfr | compliance"
        open_decision: true | false                # se preencher exige decisao de produto -> card P0
deferred_axes: []                                  # gaps que casam com um eixo de DAG -> deferidos a modelagem (Lente NN)
gaps_count: 0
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

## Campos obrigatorios por `file_kind` (v1.91.0+)

O header acima e **um so**, mas os arquivos que ele governa **nao sao da mesma especie**. O `README.md` do topico e um **indice vivo** — ele existe antes da primeira rodada, sobrevive a todas e e reescrito a cada nova; a rodada e um **artefato datado e imutavel**. Cobrar do README os campos da rodada obriga o agente a **inventar** um `{run_id}` para um arquivo que nao pertence a rodada nenhuma, e a declarar `immutable_run: true` num arquivo que e reescrito por contrato — duas afirmacoes falsas gravadas por obediencia ao schema.

O inverso e pior: como nada declarava a obrigatoriedade **por especie**, um arquivo de rodada podia omitir o campo que o torna auditavel e passar, porque o schema tratava tudo como opcional na pratica.

A regra: **`obrigatorio` significa obrigatorio para aquele `file_kind`, e `n/a` significa que o campo NAO deve ser declarado** — nao que possa ficar vazio. Campo declarado vazio e ruido que o proximo leitor interpreta como lacuna.

| Campo | `completeness_readme` | `completeness_report` |
|---|---|---|
| `audit_run_id` | **n/a** (o README precede as rodadas) | obrigatorio |
| `audit_target` | n/a | obrigatorio |
| `target_register` | n/a | obrigatorio |
| `immutable_run` | **`false`** (o indice e reescrito a cada rodada) | `true` |
| `gaps` | n/a | **obrigatorio** (pode ser `[]` — auditoria que nao achou nada e resultado, nao omissao) |
| `deferred_axes` | n/a | obrigatorio (pode ser `[]`) |
| `gaps_count` | n/a | obrigatorio |
| `non_binding_upstream` | obrigatorio | obrigatorio |

**Campos base de `core_artifact`** (`type`, `core_kind`, `created_at`, `last_updated_at`, `briefing_version_at_*`, `pointed_from_*`) sao obrigatorios em **todos** os `file_kind` — sao do artefato, nao da rodada.

**`superseded_items[]`** e sempre **opcional** e so aparece quando ha errata: e a unica excecao admitida a imutabilidade, porque aponta para fora do conteudo em vez de altera-lo.

---

## Estrutura canonica de pasta `core/completeness-audit/`

```
core/completeness-audit/                                     # topic canonico FIXO
├── README.md                                                # file_kind: completeness_readme (orientacao + historico de rodadas)
└── completeness-audit-{run-id}/                             # UMA por invocacao; datada e imutavel
    ├── _completeness-report.md                              # file_kind: completeness_report (gaps + requisitos elicitados + propostas)
    └── _completeness-report/                                # SO se o relatorio cruzar 50kB (P19)
        └── parts/
            ├── {discriminador-1}.md
            └── {discriminador-2}.md
```

- **Rodadas datadas e imutaveis** — cada invocacao cria uma pasta nova `completeness-audit-{run-id}/`; nunca refresh in-place. O `README.md` do topic lista as rodadas.
- **Sem `AGENTS.md`/`CLAUDE.md` nas pastas** — o `_completeness-report.md` (ou o indice, se fragmentado por P19) e o substrato.
- **Gatilho P17 de 50kB** — se o relatorio estourar, fragmenta por P19 (eixo `parts`) numa subpasta homonima na mesma rodada.

## Regras de validacao

1. **Header especializado obrigatorio** (declarando `canonical_topic: completeness_audit`).
2. **`non_binding_upstream: true` e `immutable_run: true` invariantes** — o auditor propoe, nao decide, e nao sobrescreve rodada.
3. **`audit_target` + `target_register` obrigatorios** — o auditor incide sobre um alvo e escreve no registro dele. Ausencia = finding `completeness_target_missing` severidade `high`.
4. **Todo gap tem `gap_class` + `priority` + `anchor`** — gap sem ancora ao alvo = finding `completeness_gap_unanchored` severidade `medium`.
5. **Todo requisito elicitado tem `statement` (DEVE...) + `req_kind` + ancora** — requisito sem enunciado explicito = finding `completeness_requirement_vague` severidade `medium`.
6. **Litmus de escopo** — gaps sao **essenciais** (nao enriquecimento); um gap que e so foresight = finding `completeness_scope_creep` severidade `medium` (pertence ao `/foresight`).
7. **Deferral ao DAG** — gap que casa com um eixo de DAG de lente e registrado em `deferred_axes[]`, nao proposto como preenchido. Preencher um eixo de modelagem = finding `completeness_modeling_overreach` severidade `medium`.
> **`deferred_axes[]` passa a ser CONFERIVEL (v1.94.0+).** O campo aponta eixos de DAG desde que existe, e **nada podia dizer se o eixo apontado existe**: um deferral para um `axis_id` inexistente — por erro de digitacao, por rotulo reescrito, por eixo que saiu do Portal — era **indistinguivel** de um deferral legitimo. O campo prometia fechar um laco (*"isto vai ser decidido na modelagem"*) e nao tinha com o que fecha-lo.
>
> O indice derivado `_core/DECISION_AXES_INDEX.md` (gerado por `/derive-dag` junto com o DAG) e o registro consultavel. Todo `axis_id` de `deferred_axes[]` resolve nele; o que nao resolver e **`deferred_axis_unresolvable`** — e a cura depende do caso: id errado se corrige, eixo removido do Portal significa que **o deferral perdeu o destino** e precisa de outro dono.
>
> **`source` no indice e o que torna a reescrita de rotulo legivel.** O `axis_id` deriva do par (lente, rotulo), entao reescrever o rotulo **muda o id**. Com a fonte ao lado, o diff do indice mostra `id_velho -> id_novo` **na mesma fonte** — a reescrita para de parecer *"um eixo sumiu e outro nasceu"*, que e como ela aparecia antes.

8. **Registro adaptado** — `target_register` bate com `audit_target.kind` (product-vision -> prosa de product-vision; briefing -> prosa de briefing). Divergencia = finding `completeness_register_mismatch` severidade `low`.
9. **`pointed_from_briefing: true` so apos `/canonize`** — edicao manual = finding critico `unauthorized_canonization`.

## Edges materializados pelo grafo

`references` de `core/completeness-audit/{run-id}/` -> `audit_target.path`; `cohesive_sets` se P19. Apos `/canonize`: `empirical_anchor` (+reverse); as lentes consumidoras (esp. Lente 02 Requirements) leem os requisitos elicitados.

## Compatibilidade

Este schema **especializa** `schemas/core/core-artifact-schema.md`: herda os campos base, adiciona os campos de auditoria (`file_kind`, `audit_run_id`, `audit_target`, `target_register`, `non_binding_upstream`, `immutable_run`, `gaps`, `deferred_axes`, `gaps_count`), especializa `canonical_topic` para `completeness_audit`, e e compativel com o hook via `CANONICAL_TOPIC_REMAP`.

## Referencias cruzadas

- **Schema pai:** `schemas/core/core-artifact-schema.md`.
- **Skill de metodologia:** `skills/completeness-audit-method/SKILL.md`.
- **Biblioteca reusada:** `skills/deepen-opacity-classes/SKILL.md`.
- **Agente escritor:** `agents/briefing/completeness-audit.md`.
- **Consumidor de requisitos (apos canonizacao):** `agents/modeling/wave-0/lens-02-requirements.md`.
- **Templates:** `templates/core/completeness-audit-readme.md`, `templates/core/completeness-audit-report.md`.
- **Protocolos:** `_core/CORE_FOLDER_PROTOCOL.md`, `_core/COHESIVE_FRAGMENTATION_PROTOCOL.md`, `_core/TIMESTAMP_PROTOCOL.md`, `_core/EMPIRICAL_PROTOCOL.md`.
- **Canonizacao:** `skills/canonize/SKILL.md`.
