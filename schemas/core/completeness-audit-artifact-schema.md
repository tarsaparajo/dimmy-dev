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


---

## O registro de reconhecimento — `_recon.md` (v1.135.0+)

Vive em `core/completeness-audit/_recon.md`, **no nivel do tema e fora das rodadas datadas**: o registro e **mutavel e vive**; as rodadas sao **imutaveis**.

`file_kind: completeness_recon`. Segue `_core/RECONNAISSANCE_PROTOCOL.md` + `_core/DISTILLATION_PROTOCOL.md`:

```yaml
recon:
  universe_source: "core/product-vision/ | briefing/briefing.md | core/{tema}/"
  universe_size: 0                       # derived — unidades auditaveis
  enumeration_method: deterministic | model_proposed
  enumeration_command: string | null     # ex.: "grep -n '^#' <alvo>" — re-executavel
  enumeration_crosscheck: string | null  # obrigatorio quando `model_proposed`
  survey_run_id: string
  targets:
    - target_id: string                  # a UNIDADE auditavel: secao, capability, jornada, tela
      title: string
      source_anchor: string
      read_in_full: boolean
      classification:
        coupling: none | low | medium | high | total
        disposition: core | translate | concept | discard | already_covered
      already_covered_by: string | null  # rodada anterior, ou /deepen
      depends_on: [string]
      precedence_rule: string | null
      priority: P0 | P1 | P2
      state: pending | in_progress | delivered | waived | extinct
      delivered_by: string | null
      waive_reason: string | null
      inquiries:
        - inquiry_id: string
          question: string
          kind: implied-and-required | missing-capability | missing-journey | missing-affordance | silent-edge-path | unstated-nfr
          state: open | answered | not_applicable
          answer_anchor: string | null
```

**O catalogo de `kind` nao foi inventado:** sao as **6 classes de gap** que o metodo ja declarava. A novidade nao e a taxonomia — e o **momento** em que ela e aplicada: antes, para planejar a cobertura; depois, para classificar o achado.

### Por que este registro fecha uma ambiguidade real

O schema sempre declarou — corretamente — que *"auditoria que nao achou nada e resultado, nao omissao"*. E `gaps_count` sempre contou **o que se achou**, nunca **o que se deveria ter olhado**.

> As duas afirmacoes so convivem com um **segundo numero**. Sem denominador, **`gaps: []` e indistinguivel de uma varredura que nao rodou** — e `_core/EMPTY_EXTRACTION_INVARIANT.md` existe exatamente para esse par.

### Regras de validacao do registro

1. **`enumeration_method` declarado**, com `enumeration_command` quando `deterministic` e `enumeration_crosscheck` quando `model_proposed`. Sem -> `enumeration_method_undeclared` (`high`).
2. **Todo alvo `delivered` tem `read_in_full: true`.** Sem -> `target_not_read_in_full` (`medium`).
3. **`waived` exige `waive_reason`; `already_covered` exige `already_covered_by`.**
4. **`depends_on` nao-vazio exige `precedence_rule`.** Sem -> `distillation_order_unrationalized` (`medium`).
5. **Rodada produzida sem registro** -> `recon_universe_undeclared` (`medium`) — o estado anterior da capacidade, agora nomeado.
6. **Alvo `P0` `pending` com o substrato ja avancado de fase** -> `recon_target_uncovered` (`medium`).
7. **As duas contagens derivadas**, com `derived:from=`.

### Findings novos

| Finding | Severidade | Quando |
|---|---|---|
| `completeness_recon_absent` | `medium` | rodada materializada sem registro de unidades |
| `completeness_coverage_unmeasured` | `medium` | `gaps: []` sem `universe_size` declarado — *o zero sem o segundo numero* |
| `completeness_unit_uncovered` | `medium` | unidade `P0` `pending` num alvo que ja avancou de fase |

**Contraprova:** registro completo com metodo declarado, leitura integral e razao em cada dispensa **nao emite nada**. Auditoria que enumerou 14 unidades, cobriu 14 e achou **zero gaps** sai **calada** — e essa e a diferenca que o registro compra: *o zero passa a ser um resultado, e nao uma duvida.*

## Referencias cruzadas

- **Schema pai:** `schemas/core/core-artifact-schema.md`.
- **Skill de metodologia:** `skills/completeness-audit-method/SKILL.md`.
- **Biblioteca reusada:** `skills/deepen-opacity-classes/SKILL.md`.
- **Agente escritor:** `agents/briefing/completeness-audit.md`.
- **Consumidor de requisitos (apos canonizacao):** `agents/modeling/wave-0/lens-02-requirements.md`.
- **Templates:** `templates/core/completeness-audit-readme.md`, `templates/core/completeness-audit-report.md`.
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
