# Schema: core/solution-design/ — Solution Design Artifact

**Tipo:** Schema canonico para artefatos materializados pelo agente `solution-design-writer` em `core/solution-design/{capability}/`.
**Introduzido em:** v1.60.0
**Consumidor primario:** `solution-design-writer` (escritor); `briefing-ingest --from-core` / `/canonize` (quando o operador canoniza uma decupagem); as lentes consumidoras apos canonizacao — **primarias** `lens-04-behavior`, `lens-10-structural`, `lens-13-orchestration`; **secundarias (gated)** `lens-01-domain`, `lens-21-harness`, `lens-08-tests`, `lens-02-requirements`.
**Skill de metodologia:** `skills/solution-design-method/SKILL.md` (fonte da verdade: as 4 stages S1-S4, outputs, deferral ao DAG, boundary map, verificacao).
> **`deferred_axes[]` passa a ser CONFERIVEL (v1.94.0+).** O campo aponta eixos de DAG desde que existe, e **nada podia dizer se o eixo apontado existe**: um deferral para um `axis_id` inexistente — por erro de digitacao, por rotulo reescrito, por eixo que saiu do Portal — era **indistinguivel** de um deferral legitimo. O campo prometia fechar um laco (*"isto vai ser decidido na modelagem"*) e nao tinha com o que fecha-lo.
>
> O indice derivado `_core/DECISION_AXES_INDEX.md` (gerado por `/derive-dag` junto com o DAG) e o registro consultavel. Todo `axis_id` de `deferred_axes[]` resolve nele; o que nao resolver e **`deferred_axis_unresolvable`** — e a cura depende do caso: id errado se corrige, eixo removido do Portal significa que **o deferral perdeu o destino** e precisa de outro dono.
>
> **`source` no indice e o que torna a reescrita de rotulo legivel.** O `axis_id` deriva do par (lente, rotulo), entao reescrever o rotulo **muda o id**. Com a fonte ao lado, o diff do indice mostra `id_velho -> id_novo` **na mesma fonte** — a reescrita para de parecer *"um eixo sumiu e outro nasceu"*, que e como ela aparecia antes.


---

## Natureza (o que distingue este artefato)

Solution Design e a **decupagem tecnica CONSTRUTIVA de UMA feature/algoritmo**: estudo de viabilidade -> arquitetura da solucao -> desenho de algoritmo -> especificacao tecnica. Vive na altitude do briefing/pre-modelagem, **uma altitude ABAIXO de architecture-vision** (que e system-wide; esta e per-feature). Existe para que "a modelagem nao deixe a brecha" — uma feature cuja solucao tecnica ficaria sub-especificada chega a modelagem ja decupada.

- **vs `completeness-audit`:** aquele e AUDITOR (detecta o essencial-ausente, defere o "como" ao DAG); este e **CONSTRUTIVO** (produz o "como"). Auditar substrato vs construir decupagem de feature.
- **vs `architecture-vision`:** aquele e macro system (9 dims x 14 planes, todos os bounded contexts); este e uma feature. Um produto tem **UMA** architecture-vision e **MUITAS** solution-designs.
- **vs `harness`/`system-planes`:** stage agentico entrega a especificidade cognitiva ao harness (nao duplica as 9 dimensoes); stage que cruza fronteira referencia um plane (nao redesenha os 14). Solution Design e dono da **decupagem algoritmica**.
- **vs as lentes (P3):** `non_binding_upstream` + deferral ao DAG. Alimenta a modelagem; a modelagem MODELA. Nunca preenche eixo de lente.

---

## Header canonico (frontmatter obrigatorio)

Todo arquivo em `core/solution-design/**/*.md` declara header especializado. O header base de `core_artifact` e reconhecido pelo hook `brain_reverse_link_hook.py` (que remapeia via `CANONICAL_TOPIC_REMAP["solution-design"] = "solution_design"`) e **nao e re-injetado** (o header ja declara `canonical_topic`/`core_artifact_id`; o hook so atualiza `last_updated_at`). O segmento extra `{capability}` no path e tratado nativamente pelo hook (`canonical_topic = parts[0]` apos `core/`).

```yaml
---
core_artifact_id: "solution-design-{capability}-{run-id}-{file_kind}-{nanoid-curto}"
canonical_topic: "solution_design"               # remap solution-design -> solution_design (v1.60.0+)
file_kind: "solution_design_readme | solution_design_recon | solution_design_report | solution_design_stack_signals"
design_run_id: "2026-07-18T14-32-09Z"            # fs-safe: get_timestamp.py, +00:00 -> Z, ':' -> '-'
design_target:                                    # o FEATURE decupado (nao um substrato inteiro)
  capability_slug: "video-color-transfer"         # o namespace {capability} da pasta
  feature_statement: "..."                        # a feature em uma frase
  source_anchor: "core/product-vision/...#feature | briefing/parts/...#feature"
non_binding_upstream: true                        # invariante — os gates congelam, nao esta decupagem
immutable_run: true                               # invariante — rodadas datadas nao sofrem refresh in-place
superseded_items: []                            # v1.90.0+ — a UNICA excecao admitida a imutabilidade,
                                                #   porque NAO altera o conteudo: aponta para fora dele.
                                                #   [{item_ref, superseded_by: "_errata.md#{ancora}"}]
                                                #   Sem ela, quem abre a rodada DIRETAMENTE (o caso natural,
                                                #   ja que e ela que as arestas citam) le o item errado e nao
                                                #   tem como saber que existe correcao.
                                                #   Ver `_core/CORE_FOLDER_PROTOCOL.md#errata-de-rodada-imutavel-v1900`.
# --- campos so em solution_design_report ---
feasibility_verdict: "go | no_go | go_with_conditions"   # o veredito de S1 (o human-gate natural)
decupage:                                          # S2: os stages nomeados com contrato de fronteira
  - stage_id: "S2.3"
    name: "analyze reference frame"
    io_contract: "in: frame -> out: perfil de cor/contraste/iluminacao/estilo"
    preserved_invariants: ["..."]                  # a invariante que o stage preserva
    approach_ref: "#s3-analyze-reference-frame"     # link ao algorithm design (S3) do stage
open_decisions: []                                 # P0 tecnico/produto -> card (reusa deepen-opacity-classes)
deferred_axes: []                                  # stage que E eixo de DAG -> deferido a modelagem (lens-NN#eixo), NAO decidido
# --- campos base de core_artifact (reconhecidos pelo hook; nao re-injetados) ---
type: core_artifact
core_kind: freeform
created_at: "ISO-8601"
last_updated_at: "ISO-8601"
briefing_version_at_creation: "X.Y.Z"
briefing_version_at_last_update: "X.Y.Z"
pointed_from_briefing: false                       # PARA na materializacao; vira true so apos /canonize
pointed_from_anchors: []
---
```

## Campos obrigatorios por `file_kind` (v1.91.0+)

O header acima e **um so**, mas os arquivos que ele governa **nao sao da mesma especie**. O `README.md` do topico e um **indice vivo** — ele existe antes da primeira rodada, sobrevive a todas e e reescrito a cada nova; a rodada e um **artefato datado e imutavel**. Cobrar do README os campos da rodada obriga o agente a **inventar** um `{run_id}` para um arquivo que nao pertence a rodada nenhuma, e a declarar `immutable_run: true` num arquivo que e reescrito por contrato — duas afirmacoes falsas gravadas por obediencia ao schema.

O inverso e pior: como nada declarava a obrigatoriedade **por especie**, um arquivo de rodada podia omitir o campo que o torna auditavel e passar, porque o schema tratava tudo como opcional na pratica.

A regra: **`obrigatorio` significa obrigatorio para aquele `file_kind`, e `n/a` significa que o campo NAO deve ser declarado** — nao que possa ficar vazio. Campo declarado vazio e ruido que o proximo leitor interpreta como lacuna.

| Campo | `solution_design_readme` | `solution_design_report` | `solution_design_stack_signals` |
|---|---|---|---|
| `design_run_id` | **n/a** (o README precede as rodadas) | obrigatorio | obrigatorio |
| `design_target` | n/a | obrigatorio | obrigatorio |
| `immutable_run` | **`false`** (o indice e reescrito a cada rodada) | `true` | `true` |
| `feasibility_verdict` | n/a | **obrigatorio** (o go/no-go do S1 e o que a rodada existe para produzir) | n/a |
| `decupage` | n/a | obrigatorio | n/a |
| `open_decisions` / `deferred_axes` | n/a | obrigatorio (podem ser `[]`) | n/a |
| `non_binding_upstream` | obrigatorio | obrigatorio | obrigatorio |

**Campos base de `core_artifact`** (`type`, `core_kind`, `created_at`, `last_updated_at`, `briefing_version_at_*`, `pointed_from_*`) sao obrigatorios em **todos** os `file_kind` — sao do artefato, nao da rodada.

**`superseded_items[]`** e sempre **opcional** e so aparece quando ha errata: e a unica excecao admitida a imutabilidade, porque aponta para fora do conteudo em vez de altera-lo.

---

## Estrutura canonica de pasta `core/solution-design/`

```
core/solution-design/                                       # topic canonico FIXO
├── README.md                                               # file_kind: solution_design_readme (indice de capabilities + historico de rodadas)
└── {capability}/                                           # per-feature namespace (ex: video-color-transfer)
    └── solution-design-{run-id}/                           # UMA por invocacao; datada e imutavel
        ├── _solution-design.md                             # file_kind: solution_design_report (S1-S4)
        ├── _solution-design/parts/                         # SO se o report cruzar 50kB (P19)
        │   ├── 01-feasibility.md
        │   ├── 02-architecture.md
        │   ├── 03-algorithm.md
        │   └── 04-spec.md
        └── _stack-signals.md                               # file_kind: solution_design_stack_signals (bibliotecas/produtos citados; nao-vinculante)
```

- **Rodadas datadas e imutaveis** — cada invocacao cria `solution-design-{run-id}/` sob `{capability}/`; nunca refresh in-place. O `README.md` do topic lista as capabilities e rodadas.
- **Namespace per-feature `{capability}`** — cada feature decupada tem sua subpasta; o mesmo produto acumula multiplas capabilities.
- **Sem `AGENTS.md`/`CLAUDE.md` nas pastas** — o `_solution-design.md` (ou o indice, se fragmentado por P19) e o substrato.
- **Gatilho P17 de 50kB** — se o report estourar, fragmenta por P19 (eixo `parts`, discriminadores 01-feasibility/02-architecture/03-algorithm/04-spec) na mesma rodada.

---

## O registro de reconhecimento — `_recon.md` (v1.128.0+)

**Arquivo unico por topico**, na raiz do tema (nao dentro de rodada datada — ele **atravessa** as rodadas):

```
core/solution-design/
├── README.md
├── _recon.md                <- file_kind: solution_design_recon   (v1.128.0+)
└── {capability}/
    └── solution-design-{run-id}/    <- as rodadas datadas imutaveis
```

Ele **nao e rodada datada e nao e imutavel**: e um registro **vivo** que acumula estado por alvo. `survey_run_id` datado registra **quando a varredura rodou**; `survey_pass` distingue a varredura inicial das passadas de expansao.

```yaml
recon:
  universe_source: string          # briefing | core/product-vision/ | ambos
  universe_size: integer           # alvos enumerados — o DENOMINADOR
  survey_run_id: string            # fs-safe (hooks/get_timestamp.py --fs-safe)
  survey_pass: integer             # 1 = varredura inicial; 2+ = expansao
  targets:
    - target_id: string            # slug estavel — e o ENDERECO do alvo
      title: string
      source_anchor: string        # path#secao onde ele foi lido
      rationale: string
      priority: P0 | P1 | P2
      state: pending | in_progress | delivered | waived | extinct
      delivered_by: string | null  # a rodada datada que o cobriu
      waive_reason: string | null  # OBRIGATORIO quando `waived`
      extinct_reason: string | null
      inquiries:
        - inquiry_id: string
          question: string
          kind: string             # catalogo da capacidade — SEMENTE, nao gaiola
          sources: [string]
          expands_into: boolean
          state: open | answered | not_applicable
          answer_anchor: string | null
```

### Regras de validacao do registro

1. **`universe_size` == `len(targets)`.** Contador derivado, nunca escrito a mao (`_core/DERIVED_COUNTER_INVARIANT.md`).
2. **`waived` exige `waive_reason`; `extinct` exige `extinct_reason`.** *Um alvo descartado sem razao registrada e indistinguivel de um alvo esquecido.*
3. **`delivered` exige `delivered_by`** apontando uma rodada que existe em disco. Estado sem lastro e afirmacao sem prova.
4. **Toda `inquiry` tem `kind` e `question`.** O catalogo e semente; `kind` fora dele e legitimo **desde que a `question` o justifique** — *um formulario identico para todos os alvos produz a mesma passada rasa que o registro existe para evitar*.
5. **`expands_into: true` so e resolvido em `survey_pass >= 2`.** Resolver na rodada de execucao e o que trunca.
6. **`extinct` NAO soma aos entregues** em nenhum contador.

### Findings

| Finding | Severidade | Condicao |
|---|---|---|
| `recon_target_uncovered` | `medium` | alvo `P0` ainda `pending` com o substrato ja em fase adiante |
| `recon_universe_undeclared` | `medium` | ha rodadas datadas e nao ha `_recon.md` — o estado anterior do plugin, agora nomeado |
| `recon_inquiry_unanswered` | `low` (consultivo) | a rodada de um alvo fechou com linhas `open` |

Protocolo: `_core/RECONNAISSANCE_PROTOCOL.md`.

---

## Regras de validacao

1. **Header especializado obrigatorio** (declarando `canonical_topic: solution_design`).
2. **`non_binding_upstream: true` e `immutable_run: true` invariantes** — o writer decupa, nao decide a stack/forma final, e nao sobrescreve rodada.
3. **`design_target.capability_slug` + `feature_statement` obrigatorios** — sem alvo de feature, nao ha decupagem. Ausencia = finding `solution_design_target_missing` severidade `high`.
4. **S1 produz veredito** — `feasibility_verdict` obrigatorio no report. Ausencia = finding `solution_design_feasibility_missing` severidade `high`.
5. **Todo `decupage[]` stage tem `io_contract` + `preserved_invariants`** — stage sem contrato de fronteira/invariante = finding `solution_design_stage_uncontracted` severidade `medium`.
6. **Lei dura suavizada (divergencia deliberada de architecture-vision).** O corpo PODE nomear **tecnicas/algoritmos** (vocabulario consolidado de mercado — P4; desenho de algoritmo exige isto). **Nomes de biblioteca/framework/produto** vao para `_stack-signals.md` (nao-vinculante). Produto no corpo do report = finding `solution_design_stack_leakage` severidade `medium`.
7. **Deferral ao DAG (P3)** — stage cujo "como" e um eixo de DAG de lente e registrado em `deferred_axes[]`, nao decidido. Decidir um eixo de modelagem = finding `solution_design_modeling_overreach` severidade `medium`.
8. **Litmus de escopo** — a rodada decupa **UMA** feature/capability (nao o produto inteiro; isso e architecture-vision). Decupar mais de uma feature = finding `solution_design_scope_creep` severidade `medium`.
9. **`pointed_from_briefing: true` so apos `/canonize`** — edicao manual = finding critico `unauthorized_canonization`.

## Edges materializados pelo grafo

`references` de `core/solution-design/{capability}/{run-id}/` -> `design_target.source_anchor`; `cohesive_sets` se P19. Apos `/canonize`: `empirical_anchor` (+reverse) para as lentes consumidoras cujo territorio cobre a feature — primarias (L4/L10/L13) e secundarias gated (L1/L21/L8/L2) leem a decupagem como INPUT nao-vinculante.

## Compatibilidade

Este schema **especializa** `schemas/core/core-artifact-schema.md`: herda os campos base, adiciona os campos de decupagem (`file_kind`, `design_run_id`, `design_target`, `non_binding_upstream`, `immutable_run`, `feasibility_verdict`, `decupage`, `open_decisions`, `deferred_axes`), especializa `canonical_topic` para `solution_design`, e e compativel com o hook via `CANONICAL_TOPIC_REMAP` (incluindo o segmento extra `{capability}`).

## Referencias cruzadas

- **Schema pai:** `schemas/core/core-artifact-schema.md`.
- **Skill de metodologia:** `skills/solution-design-method/SKILL.md`.
- **Bibliotecas reusadas:** `skills/deepen-opacity-classes/SKILL.md` (regua P0/P1/P2 + decision card), `skills/foresight-presentation/SKILL.md` (invariantes schema-first).
- **Agente escritor:** `agents/briefing/solution-design-writer.md`.
- **Consumidores (apos canonizacao):** `agents/modeling/wave-2/lens-04-behavior.md`, `agents/modeling/wave-4/lens-10-structural.md`, `agents/modeling/wave-6/lens-13-orchestration.md` (primarias); `agents/modeling/wave-2/lens-01-domain.md`, `agents/modeling/wave-6/lens-21-harness.md`, `agents/modeling/wave-8/lens-08-tests.md`, `agents/modeling/wave-0/lens-02-requirements.md` (secundarias gated). Verificacao de consumo: `agents/quality/wave-reviewer.md §5.12` (finding `solution_design_canonical_not_consulted`, escopo per-feature).
- **Templates:** `templates/core/solution-design-readme.md`, `templates/core/solution-design-report.md`, `templates/core/solution-design-stack-signals.md`.
- **Protocolos:** `_core/CORE_FOLDER_PROTOCOL.md`, `_core/COHESIVE_FRAGMENTATION_PROTOCOL.md`, `_core/TIMESTAMP_PROTOCOL.md`, `_core/EMPIRICAL_PROTOCOL.md`.
- **Canonizacao:** `skills/canonize/SKILL.md` (subsecao especifica de `core/solution-design/`, per-feature).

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
