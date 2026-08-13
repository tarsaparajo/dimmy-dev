# Schema: core/product-tribunal/ — Product Tribunal Artifact

**Tipo:** Schema canonico para artefatos materializados pelo agente `product-tribunal` em `core/product-tribunal/`.
**Introduzido em:** v1.55.0
**Consumidor primario:** `product-tribunal` (escritor); `briefing-ingest --from-core` (destila no briefing via `/canonize`, quando o operador escolhe um substrato); `briefing-foresight` (sugere a composicao); `wave-reviewer` + `spec-reviewer` (quando um substrato e canonizado).
**Skills de metodologia:** `skills/tribunal-protocol/SKILL.md` (motor: disciplina critica, gramatica da rodada, strategic-intent gate, veredito) + `skills/product-tribunal-board/SKILL.md` (roster de produto & negocio).
**Skills protocolares consumidas pelo escritor:** as 7 skills de disciplina (`product-strategy-authority`, `business-model-authority`, `market-positioning-authority`, `gtm-growth-authority`, `jtbd-customer-authority`, `risk-governance-authority`, `adversary-premortem-authority`).

---

## Header canonico (frontmatter obrigatorio)

Todo arquivo em `core/product-tribunal/**/*.md` declara header especializado. O header base de `core_artifact` (10 campos) e reconhecido pelo hook `brain_reverse_link_hook.py` (que remapeia a pasta via `CANONICAL_TOPIC_REMAP["product-tribunal"] = "product_tribunal"`) e **nao e re-injetado** porque o header ja declara `canonical_topic`/`core_artifact_id`; o hook apenas atualiza `last_updated_at`. Os campos especificos abaixo sao escritos pelo template/agente.

```yaml
---
core_artifact_id: "product-tribunal-{run-id}-{discriminator}-{nanoid-curto}"
canonical_topic: "product_tribunal"              # remap product-tribunal -> product_tribunal (v1.55.0+)
file_kind: "tribunal_readme | tribunal_roster | tribunal_strategic_intent | tribunal_authority_analysis | tribunal_verdict"
tribunal_run_id: "2026-07-17T14-32-09Z"          # fs-safe: get_timestamp.py, +00:00 -> Z, ':' -> '-'
critique_target:                                  # o substrato criticado nesta rodada
  path: "core/product-vision/"                    # default; parametrizavel (outro core/ ou o briefing)
  kind: "product_vision | briefing | core_substrate"
  version: "X.Y.Z"                                # briefing.version no momento da leitura do alvo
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
authorities_activated: []                         # authority_id[] convocados nesta rodada
authorities_dismissed: []                         # authority_id[] dispensados + justificativa (auditavel)
# --- campos so em tribunal_strategic_intent (linha capturada no gate; ecoados em tribunal_verdict) ---
strategic_forks:                                  # as bifurcacoes estrategicas capturadas
  - id: "F1"
    title: "speed-to-market vs defensibility"
    detection: "explicit | quasi_explicit | implicit | strategic_recommended"
    anchor: "core/product-vision/...#secao"
    options: ["speed-first", "moat-first"]
    recommended: "moat-first"
    chosen: "speed-first"
    decided_by: "operator | most_defensible_default"
    risk: "low | medium | high"
    sensitive_authorities: ["gtm-growth", "risk-governance"]
strategic_line_chosen: "resumo da linha estrategica que a critica seguiu"
declared_assumptions:                             # forks deixados abertos -> opcao mais defensavel (ecoados no verdict)
  - fork_id: "F3"
    assumed: "focused-tool"
    rationale: "sinal do briefing"
    flagged: true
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

## Estrutura canonica de pasta `core/product-tribunal/`

```
core/product-tribunal/                                       # topic canonico FIXO
├── README.md                                                # file_kind: tribunal_readme (orientacao + historico de rodadas)
└── product-tribunal-{run-id}/                               # UMA por invocacao; datada e imutavel
    ├── _roster.md                                            # file_kind: tribunal_roster (a convocacao aprovada)
    ├── _strategic-intent.md                                  # file_kind: tribunal_strategic_intent (a linha estrategica capturada — so quando houve forks)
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
10. **Linha estrategica capturada quando ha forks** — se o strategic-intent gate (`tribunal-protocol` Secao 7) detectou bifurcacoes, a rodada tem `_strategic-intent.md` com `strategic_line_chosen` + `strategic_forks[]`; forks abertos viram `declared_assumptions[]` (ecoadas no `_verdict.md`). Forks detectados sem linha capturada = finding `tribunal_strategic_line_missing` severidade `medium`.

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
- Adiciona campos especificos: `file_kind`, `tribunal_run_id`, `critique_target`, `non_binding_upstream`, `immutable_run`, `authorities_activated`, `authorities_dismissed`, `strategic_forks`, `strategic_line_chosen`, `declared_assumptions`, `authority_id`, `authority_index`, `findings`, `findings_ledger_count`, `readiness_verdict`.
- Especializa `canonical_topic` para `product_tribunal`.
- Compativel com hook `brain_reverse_link_hook.py` via `CANONICAL_TOPIC_REMAP`.

## Referencias cruzadas

- **Schema pai:** `schemas/core/core-artifact-schema.md`.
- **Motor:** `skills/tribunal-protocol/SKILL.md`. **Board (roster):** `skills/product-tribunal-board/SKILL.md`.
- **Skills de disciplina consumidas:** as 7 `skills/*-authority/SKILL.md`.
- **Agente escritor:** `agents/briefing/product-tribunal.md`.
- **Templates:** `templates/core/product-tribunal-readme.md`, `templates/core/product-tribunal-roster.md`, `templates/core/product-tribunal-strategic-intent.md`, `templates/core/product-tribunal-authority.md`, `templates/core/product-tribunal-verdict.md`.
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
