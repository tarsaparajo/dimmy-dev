# Schema: core/council/ — Council Artifact

**Tipo:** Schema canônico para artefatos materializados pelo agente `briefing-council` em `core/council/`.
**Introduzido em:** v1.32.0 (como overlay de folder livre). **Elevado a topic dedicado datado em v1.62.0.**
**Consumidor primário:** `briefing-council` (escritor); `briefing-ingest --from-core` / `/canonize` (quando o operador canoniza uma entrega ou uma rodada); `brain-map` (edges); `briefing-foresight` (sugere a composição). Council é âncora empírica genérica após canonização — **não** é uma postura de consumo mandatório pelas lentes (ver Natureza).
**Skill protocolar:** `skills/council-archetypes/SKILL.md` (taxonomia canônica: filosofia, projeção dinâmica de personas, mini-pipeline, foresight prompts, anti-padrões).

---

## Natureza (o que distingue este artefato)

O **Council** transforma uma **solicitação aberta** numa **entrega multi-perspectiva auditável**, projetando um conselho (arquétipo) de personas que servem de lente e fazendo a solicitação atravessar cada lente antes de destilar a entrega. É uma capacidade **transversal opt-in**, principalmente na fase de briefing (mas invocável a qualquer momento).

- **Topic dedicado datado (v1.62.0+).** Materializa em `core/council/{assunto-slug}-{council_run_id}/` — uma solicitação por rodada, **datada e imutável**. A metodologia (arquétipo + personas + panorama) vive em `heuristics/` e é **estável na rodada**; cada entrega vive numa pasta `delivery-{delivery_run_id}/` própria, **append-only** — a mesma `heuristics/` pode produzir várias entregas datadas.
- **`council` == `canonical_topic` — sem remap.** A pasta se chama `council` e o `canonical_topic` também é `council`; o hook `brain_reverse_link_hook.py` deriva `canonical_topic = parts[0] = "council"` diretamente (como `security`), **sem entrada em `CANONICAL_TOPIC_REMAP`**. Divergência deliberada dos irmãos hifenizados (`product-tribunal`, `solution-design`), que precisam de remap só porque o nome da pasta tem hífen.
- **Índice de rodada é `_council.md`, não `AGENTS.md`.** Como os topics dedicados irmãos (`_roster.md` nos tribunais, `_solution-design.md`), a rodada usa um arquivo-índice próprio — evita o guard `substrate_filename_violation` e a injeção de header espúria. Council **não** carrega mais `AGENTS.md`/`CLAUDE.md` symlink (divergência da v1.32.0-v1.61.0).
- **vs os tribunais:** o tribunal é um roster **fixo** de autoridades que **critica** um substrato materializado; o Council **projeta** um conselho sob medida que **produz uma entrega** (copy, naming, decisão, fluxo).
- **vs solution-design/completeness-audit:** aqueles alimentam a modelagem como input mandatório (findings de consumo no `wave-reviewer §5.12`); o Council é deliberação sob demanda — canonizável como âncora empírica genérica, **sem** consumo mandatório pelas lentes.

---

## Header canônico (frontmatter obrigatório)

Todo arquivo em `core/council/**/*.md` declara header especializado. O header base de `core_artifact` (10 campos) é reconhecido pelo hook `brain_reverse_link_hook.py` e **não é re-injetado** (o header já declara `canonical_topic`/`core_artifact_id`; o hook apenas atualiza `last_updated_at`). Como `council` == topic, **não há remap** — o auto-derive do nome da pasta já resolve para `council`.

```yaml
---
core_artifact_id: "council-{assunto-slug}-{council_run_id}-{file_kind}-{nanoid-curto}"
canonical_topic: "council"                        # pasta == canônico (sem remap, como security)
file_kind: "council_readme | council_index | council_archetype | council_persona_lens | council_panorama | council_deliverable"
council_run_id: "2026-07-19T14-32-09Z"           # fs-safe: get_timestamp.py, +00:00 -> Z, ':' -> '-'
delivery_run_id: "2026-07-19T14-32-09Z"          # só em council_deliverable; = council_run_id na 1a entrega
request_target:                                   # a solicitação desta rodada
  assunto_slug: "hero-copy"                       # o {assunto-slug} da pasta (SEM 'council')
  request_statement: "..."                        # a solicitação em uma frase
  source_anchor: "briefing/parts/...#secao | core/product-vision/...#secao | null"
immutable_run: true                               # invariante — rodadas datadas não sofrem refresh in-place
superseded_items: []                            # v1.90.0+ — a UNICA excecao admitida a imutabilidade,
                                                #   porque NAO altera o conteudo: aponta para fora dele.
                                                #   [{item_ref, superseded_by: "_errata.md#{ancora}"}]
                                                #   Sem ela, quem abre a rodada DIRETAMENTE (o caso natural,
                                                #   ja que e ela que as arestas citam) le o item errado e nao
                                                #   tem como saber que existe correcao.
                                                #   Ver `_core/CORE_FOLDER_PROTOCOL.md#errata-de-rodada-imutavel-v1900`.
non_binding_upstream: true                        # invariante — não congela decisão; canonização é o único caminho ao briefing
# --- campos só em council_persona_lens ---
persona_name: "{nome}"
persona_index: 1                                  # ordem da persona no arquétipo
persona_count: 5                                  # total de personas (declarado no _council-archetype.md)
archetype_ref: "core/council/{assunto-slug}-{council_run_id}/heuristics/_council-archetype.md"
# --- campos só em council_index (_council.md) e council_deliverable ---
delivery_refs: []                                 # (no _council.md) ledger de deliveries: [{delivery_run_id, path}]
# --- campos base de core_artifact (reconhecidos pelo hook; não re-injetados) ---
type: core_artifact
core_kind: freeform
created_at: "ISO-8601"
last_updated_at: "ISO-8601"
briefing_version_at_creation: "X.Y.Z"
briefing_version_at_last_update: "X.Y.Z"
pointed_from_briefing: false                      # PARA na materialização; vira true só após /canonize
pointed_from_anchors: []
---
```

**Header específico de `README.md`** (orientação do topic, na raiz de `core/council/`):

```yaml
---
core_artifact_id: "council-readme-{nanoid-curto}"
canonical_topic: "council"
file_kind: "council_readme"
immutable_run: true
non_binding_upstream: true
# ... campos base de core_artifact ...
---
```

## Campos obrigatorios por `file_kind` (v1.91.0+)

O header acima e **um so**, mas os arquivos que ele governa **nao sao da mesma especie**. O `README.md` do topico e um **indice vivo** — ele existe antes da primeira rodada, sobrevive a todas e e reescrito a cada nova; a rodada e um **artefato datado e imutavel**. Cobrar do README os campos da rodada obriga o agente a **inventar** um `{run_id}` para um arquivo que nao pertence a rodada nenhuma, e a declarar `immutable_run: true` num arquivo que e reescrito por contrato — duas afirmacoes falsas gravadas por obediencia ao schema.

O inverso e pior: como nada declarava a obrigatoriedade **por especie**, um arquivo de rodada podia omitir o campo que o torna auditavel e passar, porque o schema tratava tudo como opcional na pratica.

A regra: **`obrigatorio` significa obrigatorio para aquele `file_kind`, e `n/a` significa que o campo NAO deve ser declarado** — nao que possa ficar vazio. Campo declarado vazio e ruido que o proximo leitor interpreta como lacuna.

| Campo | `council_readme` | `council_index` | `council_archetype` | `council_persona_lens` | `council_panorama` | `council_deliverable` |
|---|---|---|---|---|---|---|
| `council_run_id` | **n/a** (o README precede as rodadas) | obrigatorio | obrigatorio | obrigatorio | obrigatorio | obrigatorio |
| `delivery_run_id` | n/a | n/a | n/a | n/a | n/a | **obrigatorio** (a entrega e datada a parte) |
| `request_target` | n/a | obrigatorio | obrigatorio | obrigatorio | obrigatorio | obrigatorio |
| `immutable_run` | **`false`** (o indice e reescrito a cada rodada) | `true` | `true` | `true` | `true` | `true` |
| `archetype_ref` | n/a | n/a | n/a | **obrigatorio** | obrigatorio | opcional |
| `persona_name` / `persona_index` / `persona_count` | n/a | n/a | n/a | **obrigatorio** | n/a | n/a |
| `delivery_refs` | n/a | obrigatorio (lista as entregas da rodada) | n/a | n/a | n/a | n/a |
| `non_binding_upstream` | obrigatorio | obrigatorio | obrigatorio | obrigatorio | obrigatorio | obrigatorio |

**Campos base de `core_artifact`** (`type`, `core_kind`, `created_at`, `last_updated_at`, `briefing_version_at_*`, `pointed_from_*`) sao obrigatorios em **todos** os `file_kind` — sao do artefato, nao da rodada.

**`superseded_items[]`** e sempre **opcional** e so aparece quando ha errata: e a unica excecao admitida a imutabilidade, porque aponta para fora do conteudo em vez de altera-lo.

---

## Estrutura canônica de pasta `core/council/`

```
core/council/                                     # topic canônico FIXO (== canonical_topic; sem remap)
├── README.md                                     # file_kind: council_readme — índice de conselhos + histórico de rodadas
└── {assunto-slug}-{council_run_id}/              # UMA solicitação; datada; assunto-slug descritivo SEM 'council'
    ├── _council.md                               # file_kind: council_index — índice da rodada
    │                                             #   (solicitação normalizada + roster de personas +
    │                                             #    ponteiro p/ heuristics/ + ledger de deliveries + regra append-only)
    ├── heuristics/                               # a METODOLOGIA — ESTÁVEL na rodada
    │   ├── _council-archetype.md                 # file_kind: council_archetype (o motor)
    │   ├── persona-01-{nome}.md                  # file_kind: council_persona_lens
    │   ├── persona-02-{nome}.md
    │   ├── ...
    │   └── _panorama.md                          # file_kind: council_panorama (visão integrada)
    └── delivery-{delivery_run_id}/               # APPEND-ONLY, datada — reusa a MESMA heuristics/
        └── {entrega}.md                          # file_kind: council_deliverable (1+ arquivos)
```

- **Rodadas datadas e imutáveis** — cada solicitação cria `{assunto-slug}-{council_run_id}/`; nunca refresh in-place. Mudança material de metodologia ⇒ **nova rodada**, não mutação. O `README.md` do topic lista os conselhos.
- **`heuristics/` estável + `delivery-{run-id}/` append-only (novidade v1.62.0).** A metodologia é única na rodada; as entregas são pastas datadas empilhadas. Uma segunda entrega da mesma rodada reusa a `heuristics/` e cria `delivery-{novo-run-id}/` — **nunca** muta uma entrega passada nem reescreve a `heuristics/` (isso seria nova rodada). Isso substitui a antiga regra bidirecional entrega↔heuristics (incoerente com N entregas por uma metodologia).
- **`_council.md` é o índice da rodada, não `AGENTS.md`** — evita `substrate_filename_violation` e a injeção de header espúria. Sem `AGENTS.md`/`CLAUDE.md` nas pastas.
- **Assunto-slug descritivo, SEM 'council'** — o slug deriva da solicitação (`hero-copy`, `pricing-decision`, `onboarding-flow`), nunca expõe o mecanismo.
- **Gatilho P17 de 50kB** — se um `.md` estourar, fragmenta por P19 (eixo `parts`), permanecendo dentro da pasta da rodada.

## Regras de validação (aplicáveis por revisores quando a rodada é canonizada)

| Regra | Severidade | Finding |
|-------|------------|---------|
| `assunto_slug` contém 'council' (vaza o mecanismo) | high | `council_slug_leaks_mechanism` |
| `_council.md` (índice da rodada) ausente | high | `council_index_missing` |
| `heuristics/_council-archetype.md` ausente | critical | `council_archetype_missing` |
| `heuristics/_panorama.md` ausente | medium | `council_panorama_missing` |
| Entrega gravada fora de uma pasta `delivery-{run-id}/` (na raiz da rodada ou dentro de `heuristics/`) | high | `council_deliverable_not_in_delivery_folder` |
| Pasta de entrega sem `delivery_run_id` datado (fs-safe) | high | `council_delivery_undated` |
| Persona sem taxonomia canônica / frameworks âncora | medium | `council_persona_generic` |
| Arquétipo sem ângulo adversarial | medium | `council_no_adversary` |
| `pointed_from_briefing: true` sem `/canonize` | critical | `unauthorized_canonization` |

> **Removido em v1.62.0:** a regra `substrate_filename_violation` (Categoria V) — Council não usa mais `AGENTS.md`. E a regra `council_deliverable_in_heuristics` foi generalizada para `council_deliverable_not_in_delivery_folder` (entrega vive sempre numa pasta `delivery-{run-id}/`).

## Edges materializados pelo grafo (`/brain-map rebuild`)

- `core_artifact` node por arquivo (namespace `core:`).
- `derived_from` (cruza a fronteira de nesting `delivery/` ↔ `heuristics/`): `heuristics/persona-NN-*.md` → `heuristics/_council-archetype.md`; `heuristics/_panorama.md` → as `persona-NN-*.md`; `delivery-{run-id}/{entrega}.md` → `heuristics/_panorama.md` **e** → `heuristics/_council-archetype.md`.
- `sibling_of` entre as `persona-NN-*.md` da mesma rodada; entre as pastas `delivery-{run-id}/` da mesma rodada.
- `references` de `{assunto-slug}-{council_run_id}/` → `request_target.source_anchor` (quando há âncora).
- `empirical_anchor` (forward + reverse via `pointed_from_anchors[]`): apenas **após** `/canonize` (de uma entrega ou da rodada).

## Compatibilidade

Este schema **especializa** `schemas/core/core-artifact-schema.md`: herda os campos base, adiciona os campos datados (`file_kind`, `council_run_id`, `delivery_run_id`, `request_target`, `immutable_run`, `non_binding_upstream`, `persona_*`, `archetype_ref`, `delivery_refs`), especializa `canonical_topic` para `council`, e é compatível com o hook **sem remap** (pasta == canônico, como `security`). Migração da forma freeform anterior (v1.32.0-v1.61.0): rodadas antigas em `core/{request-slug}/` **permanecem válidas** e canonizáveis como folder livre; só rodadas novas usam `core/council/`.

## Referências cruzadas

- **Schema pai:** `schemas/core/core-artifact-schema.md`.
- **Skill protocolar:** `skills/council-archetypes/SKILL.md`.
- **Agente escritor:** `agents/briefing/briefing-council.md`.
- **Skill pública:** `skills/council/SKILL.md`.
- **Templates:** `templates/core/council-readme.md` (README do topic), `templates/core/council-heuristics-readme.md` (índice `_council.md` da rodada), `templates/core/council-persona.md`.
- **Protocolos:** `_core/CORE_FOLDER_PROTOCOL.md` (topic dedicado datado), `_core/EMPIRICAL_PROTOCOL.md` (canonização), `_core/TIMESTAMP_PROTOCOL.md` (run-id fs-safe), `_core/COHESIVE_FRAGMENTATION_PROTOCOL.md` (P19).
- **Canonização:** `skills/canonize/SKILL.md` (subseção específica de `core/council/`).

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
