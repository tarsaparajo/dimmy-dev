# Anchor Resolution Protocol — Protocolo Canonico

**Tipo:** documento canonico do `_core/`
**Status:** estavel
**Vigencia:** v0.5.0+
**Consumidores diretos:** todo agente que LE artefato apontado por ancora (path-ancora ou anchor_refs tipado): `spec-reviewer`, `wave-reviewer`, `gap-radar`, `impl-executor`, `impl-reviewer`, `impl-orchestrator`, `impl-frontend`, `impl-backend`, `evolving-router`, `evolving-feature`, `evolving-bugfix`, `qa-orchestrator`, `qa-executor`, `brain-map`, `phase-2-orchestrator`, lentes em modo cross-reference, gates em modo branch.
**Consumidores indiretos:** schemas que definem `anchor_refs[]`, `sources[]`, `consumers[]`, `manual_edges[]` — `slice-spec-schema.md`, `delivery-cut-schema.md`, `task-schema.md`, `lens-output-schema.md`, `adr.md` template, `_graph/edge-schema.md`, `_graph/graph-snapshot-schema.md`.

> **Convencao canonica de paths de branch (v1.7.0+):** todo path `branches/{slug}/` ou `branches/{branch_slug}/` mencionado neste protocolo deve ser interpretado como `branches/{NNN}-{slug}/` no filesystem real, onde `NNN` e o indice cronologico zero-padded da branch (3 digitos). O `branch_slug` canonico (sem prefixo) e a identidade. Resolver de path faz lookup via `metadata.yaml#tracks.branches[{slug}].index` ou glob `branches/*-{slug}/`. Ver `_core/BRANCH_FOLDER_NAMING.md`.

---

## Por que existe

Antes deste protocolo, a forma de uma ancora vivia repetida em cada schema (`{slug}-brain/modeling/wave-2/lens-01-domain.md#secao`), e a logica de resolucao (como abrir, validar, tratar branch, tratar fallback para trunk, tratar broken/stale, decidir se grep ou ler integral) estava implicita em prosa de cada agente.

Resultado: dois agentes podiam interpretar a mesma ancora de formas diferentes; a definicao de "broken" divergia entre `spec-reviewer` e `brain-map`; agentes esqueciam de aplicar o sombreamento branch->trunk em leituras; quando um agente lia um anchor_ref tipado nao sabia se devia carregar artefato inteiro ou so a secao apontada.

Este documento e a **fonte de verdade unica** para:

1. Como uma ancora se escreve.
2. Como se resolve em path absoluto considerando active_track e fallback de pista paralela esparsa.
3. Como se carrega (artefato inteiro vs secao especifica).
4. Como se classifica (`valid`/`stale`/`broken`).
5. O que cada classificacao implica em cada agente consumidor.
6. Como `anchor_refs[]` tipados se traduzem para `EdgeType` no `_graph/edges.yaml`.
7. Como se reage a fallback, sombreamento, edge manual.

Todo agente que precisa abrir ou validar ancora le este documento. Schemas referenciam pela linha `Conforme _core/ANCHOR_RESOLUTION_PROTOCOL.md`.

---

## 1. Forma da Ancora

### 1.0 Node-id semantico (v0.11.0+)

Em paralelo ao path-ancora (que e a forma canonica para humanos e schemas), o brain-map computa um **node_id semantico** estavel para cada artefato com `id:` no frontmatter. Formato:

```
{phase}:{frontmatter.id}
```

Exemplos:
- `modeling:lens-01-domain`
- `sdd:slice-spec-delivery-007`
- `gates:adr-003-event-driven`
- `evolution:bug-log`
- `briefing:briefing` (id literal "briefing")

`phase` e o prefixo canonico do path: `briefing`, `modeling`, `gates`, `sdd`, `specs`, `evolution`, `roadmap`, `operational`, `reviews`. Paths sob `branches/{slug}/` herdam a fase do segmento seguinte.

**Por que existe:** path-ancora quebra quando o arquivo e renomeado ou movido. node_id e funcao do `id:` declarado, que e estavel por contrato. brain-map mantem `index.yaml#node_index` mapeando `node_id -> current_path + previous_paths[]` e detecta renomeacoes comparando entre runs. Ediges referenciando paths antigos sao **auto-migrados** quando o node_id e identificavel no destino (sem precisar editar manualmente as ancoras).

**Quando consumir node_id em vez de path-ancora:**
- Brain-map usa node_id internamente para id determinista de edge (Regra 4 de `edge-schema.md`).
- `/brain-query` aceita ambos: path-ancora ou `node_id` (formato `phase:id`) e resolve transparentemente.
- Schemas (slice-spec, delivery-cut, task, etc.) **continuam** declarando paths-ancora — autores escrevem paths legiveis, nao node_ids opacos. brain-map faz a tradução interna.
- Reviewers podem usar node_id ao reportar drift cronico (mais robusto a movimentacao do que path).

Artefatos sem `id:` no frontmatter (raros, ex.: arquivos auxiliares) nao tem node_id; brain-map cai em fallback de id de edge baseado em path puro (Regra 4 de `edge-schema.md`).

### 1.1 Path-ancora canonico (formato unificado)

```
{phase}/{relative-subpath}/{file}.md[#secao-opcional]
```

Exemplos canonicos:
- `briefing/briefing.md`
- `modeling/wave-2/lens-01-domain.md`
- `modeling/wave-2/lens-01-domain.md#bounded-context-pedidos`
- `gates/architecture/adr-003-event-driven.md#decisao`
- `sdd/deliveries/delivery-007/slice-spec.md#cenario-checkout`
- `evolution/adr-revisions/2026-04/revision-001-monolito-para-microservico.md`

Regras:
- **Sempre relativo ao Brain root.** Nao usar `{slug}-brain/` como prefixo. O prefixo e adicionado pelo agente apenas no momento do read absoluto.
- **Slash unix.** Sem backslash, sem path windows.
- **Section anchor opcional.** Se ausente, a ancora aponta o artefato inteiro. Se presente, aponta a secao definida por heading markdown (`^#+\s+...`).
- **Section anchor em kebab-case.** Sem espacos, sem acentos, em minusculas. Heading "## Bounded Context: Pedidos" gera anchor `#bounded-context-pedidos` (acentos removidos, dois-pontos descartado, espacos viram hifens). Brain-map usa este algoritmo de slugify ao construir `target_section`. **Regra completa em §5 passo 3** — incluindo o **colapso de hifens consecutivos**, que esta descricao omitia ate a v1.76.1 (duas formulacoes do mesmo algoritmo no mesmo protocolo). Implementacao byte-exata: `hooks/brain_rebuild.py#slugify_section`, replicada em `hooks/brain_reverse_link_hook.py`.

### 1.2 Onde a ancora aparece

| Local                                       | Schema                                       | Tipo de campo                                                                 |
|---------------------------------------------|----------------------------------------------|-------------------------------------------------------------------------------|
| Frontmatter `sources[].path`                | `lens-output-schema.md`, qualquer artefato   | path-ancora simples (com ou sem `#secao`)                                     |
| Frontmatter `consumers[].path`              | idem                                         | path-ancora simples (back-filled pelo brain-map)                              |
| Frontmatter `manual_edges[].to`             | idem                                         | path-ancora simples + tipo + rationale                                        |
| `anchor_refs.{kind}_refs[].path`            | `slice-spec`, `delivery-cut`, `task`         | path-ancora tipado (a familia define o EdgeType)                              |
| `traceability_map.spec_to_pipeline[].pipeline_ref` | `slice-spec`                          | path-ancora simples + type discriminator                                      |
| `bdd_scenarios[].behavior_ref`              | `slice-spec`                                 | path-ancora apontando lens-04 ou cenario especifico                           |
| `invariants[].domain_ref`                   | `slice-spec`                                 | path-ancora apontando lens-01 ou conceito                                     |
| `slos[].nfr_ref`                            | `slice-spec`                                 | path-ancora apontando lens-02 ou requisito                                    |
| Inline links no corpo de qualquer .md       | qualquer                                     | `[texto]({path-ancora})` (capturados como `discovery_kind: inline_link`)      |
| `branch-manifest.md#canonical_divergences[].adr_invalidations[].path` | `branch-manifest-schema` | path-ancora apontando ADR canonico do trunk                |

Nao existe outro formato de ancora alem destes. Texto livre tipo "ver lens-04" sem path nao e ancora — e prosa, e nao e materializado no grafo.

### 1.3 EdgeType derivado por tipo de campo

A familia do `anchor_refs[]` traduz-se diretamente para o `EdgeType` correspondente em `_graph/edges.yaml`:

| Familia em anchor_refs | EdgeType emitido pelo brain-map |
|------------------------|---------------------------------|
| `domain_refs[]`        | `domain_ref`                    |
| `behavior_refs[]`      | `behavior_ref`                  |
| `data_refs[]`          | `data_ref`                      |
| `contract_refs[]`      | `contract_ref`                  |
| `adr_refs[]`           | `adr_ref`                       |
| `component_refs[]`     | `component_ref`                 |
| `event_refs[]`         | `event_ref`                     |
| `nfr_refs[]`           | `nfr_ref`                       |
| `privacy_refs[]`       | `privacy_ref`                   |
| `threat_refs[]`        | `threat_ref`                    |
| `invariant_refs[]` (v0.10.0+) | `invariant_ref`         |
| `slo_refs[]` (v0.10.0+)       | `slo_ref`               |
| `sources[]`            | `source` + reverso `consumer`   |
| `manual_edges[]`       | conforme `type:` declarado (`invalidates`/`supersedes`/`depends_on`/`covers`/`tested_by`/`derived_from`) |
| `canonical_adr_invalidated:` em ADR de branch (`branch_mode: reopen`) | `invalidates` (1-via, `discovery_kind: revision_adr`, v0.9.0+) — emitido automaticamente pelo brain-map sem precisar de `manual_edges[]` redundante |
| `task.spec_anchors.bdd_scenarios[]` / `invariants[]` / `slos[]` (ids) | `covers` task -> `slice-spec#scenario|invariant|slo-{id}` + reverso `tested_by` (v0.10.0+) — emitido automaticamente pelo brain-map a partir do `task.spec_ref` + ids |

Nao inventar `EdgeType` novo sem atualizar `_graph/edge-schema.md`. Adicionar uma nova familia `*_refs[]` exige bump no edge-schema, no slice/delivery schemas e neste documento — em uma unica mudanca.

---

## 2. Resolucao de Path (path absoluto considerando active_track)

Toda ancora e resolvida em **dois passos** antes de qualquer leitura:

### Passo 1 — Active Track Resolution (delegado)

Antes de resolver ancora, o agente ja resolveu `active_track` conforme `_core/ACTIVE_TRACK_RESOLUTION.md`. Este documento assume que o agente ja conhece:
- `active_track.type` (`trunk` ou `branch`)
- `active_track.branch_slug` (quando `type=branch`)

### Passo 2 — Aplicar fallback de pista paralela esparsa

Dada uma ancora `{phase}/{rel-path}.md[#secao]`:

```
candidate_branch = "{brain}/{phase}/branches/{branch_slug}/{rel-path}.md"  # se active_track=branch
candidate_trunk  = "{brain}/{phase}/{rel-path}.md"                          # canonico
```

**Regras de resolucao:**

1. Se `active_track.type=trunk`: o path absoluto e `candidate_trunk`. Sem fallback.
2. Se `active_track.type=branch`:
   - Se `candidate_branch` existe: usar `candidate_branch` (a branch tocou o artefato).
   - Se `candidate_branch` NAO existe: usar `candidate_trunk` (fallback para canonico — pista paralela esparsa).
   - Se `candidate_trunk` tambem nao existe: edge `broken` (ver Secao 4).

**Importante:** este fallback e sempre por **artefato**, nunca por **secao**. Se `candidate_branch` existe mas a `#secao` apontada nao existe nele, o edge esta broken **na branch**, nao faz fallback para trunk procurar a secao em outro arquivo. Branches devem ser internamente coerentes para o que tocaram.

### Passo 3 — Modo de leitura (artefato inteiro vs secao especifica)

Apos resolver path absoluto:

- Se a ancora **nao tem** `#secao`: o agente que precisa do contexto inteiro le o arquivo todo via `Read`. Para conferir existencia (sem precisar do conteudo), basta `ls`/`Glob`.
- Se a ancora **tem** `#secao`: o agente prefere `Grep` (`output_mode: content`, `context: 20`, `pattern: "^#+\\s+{slugified-section}"` reverso ou `pattern` do nome literal) para extrair so a secao. So abre o arquivo inteiro com `Read` se a secao estiver fragmentada por subsecoes que importam ao agente.

Modo de leitura e decisao do consumidor — este documento define o **contrato**, nao impoe ferramenta. O importante e que dois agentes lendo a mesma ancora cheguem ao mesmo conteudo.

---

## 3. Comparacao Branch x Trunk (leitura comparativa)

Quando o agente esta em `active_track.type=branch` e precisa **comparar** branch contra canonico (caso classico do `wave-reviewer`, `spec-reviewer`, `gap-radar` em modo branch), o protocolo e:

1. Resolver `candidate_branch` (pode nao existir).
2. Resolver `candidate_trunk` (deve existir; se nao existir o canonico tambem, e `broken_canonical` — drift critico).
3. Carregar ambos quando ambos existem.
4. Diferenca:
   - `candidate_branch` ausente → branch nao tocou artefato → leitura segue trunk → sem divergencia detectavel neste artefato.
   - `candidate_branch` presente, conteudo identico ao trunk → divergencia zero, registrar em `wave-review.report.canonical_divergences[]` como `divergence_kind: none` (raro — em geral sinaliza branch criada por engano).
   - `candidate_branch` presente, conteudo diferente → divergencia real. Categorizar conforme schema do reviewer apropriado.

Edges em `_graph/edges.yaml` carregam `metadata.track`. Em modo branch, edges criados a partir de `candidate_branch` **sombreiam** edges trunk com mesmo `(from, to, type)`. O `edges_by_type` no `index.yaml` contabiliza ambos; o agente que consome resolve por sombra consultando `metadata.track == active_track.type` primeiro, fallback `metadata.track == "trunk"`.

---

## 4. Status do Edge (valid / stale / broken)

A regra exata vive em `schemas/_graph/edge-schema.md` Secao "Regras de Status". Este documento **nao duplica**; reapresenta-a operacionalmente para o consumidor humano:

- **`valid`:** o `to` resolveu, a secao (se houver) existe, e `last_modified(to) <= last_modified(from)`. O agente pode usar a referencia confiando que o destino nao mudou desde que o edge foi criado.
- **`stale`:** `to` resolveu, secao existe, mas `last_modified(to) > last_modified(from)`. O destino mudou apos o edge ser criado. Consumidor que e revisor (`spec-reviewer`, `wave-reviewer`) deve reportar como `modeling_drift` (categoria do reviewer), NAO como erro estrutural. Consumidor que e implementador (`impl-executor`) deve reabrir o destino e validar se a mudanca afeta a implementacao planejada — e, em caso afirmativo, escalar para human-gate antes de codar.
- **`broken`:** `to` nao existe (`broken_cause: artifact_not_found`) OU a secao apontada nao existe (`broken_cause: section_not_found` — SECTION-ANCHOR DRIFT, v1.67.0+; curavel via §10.4). Severidade `critical` em qualquer reviewer. Bloqueia execucao em qualquer implementador. Resolver via uma das tres saidas:
  1. Atualizar a ancora para apontar artefato/secao corretos (caso de rename).
  2. Recriar o destino apontado (caso de exclusao indevida).
  3. Remover a ancora (caso de referencia obsoleta).

### 4.1-bis Revisao de lente por arquivo IRMAO — `modeling_lens_revision` (v1.123.0+)

**A generalizacao da topologia da Fase 2 para o caso em que a PREMISSA cai.**

Quando uma premissa externa cai — mudanca regulatoria, de fornecedor, de entidade, de mercado —, o raciocinio de uma lente inteira pode ficar obsoleto **sem que uma linha do projeto tenha mudado**. O plugin oferecia `/model` para re-rodar a lente, **e mais nada** — e nao existia caminho entre *"re-rodar"* e *"nao fazer nada"*.

**Re-rodar e destrutivo por construcao.** Uma lente madura acumula ancoras entrantes enderecadas a secao: outras lentes, specs, tasks e ADRs apontando para `#secao-especifica`. Re-rodar renomeia e reordena secoes, e a §4 deste protocolo e explicita — `valid -> broken` quando *"secao renomeada ou removida"*. Medido: duas lentes com **90** e **176** arestas entrantes enderecadas a secao; re-rodar moveria **266 enderecos** num grafo em `broken: 0`.

**A alternativa que os projetos adotam e declarar o drift em prosa** — um bloco dizendo *"este vocabulario envelheceu"*. E mais honesto que maquiar e **menos util que resolver**: o raciocinio continua sendo o do regime antigo, e o grafo nao sabe de nada, porque **prosa nao responde a query**.

**A forma ja existe neste protocolo, sob outro nome.** A Fase 2 e modelada como **arquivo separado com o mesmo slug base**, e a §4.1 acima trata o delta aditivo como **benigno** — a condicao 4 diz literalmente *"a Fase 1 nao mudou; apenas o delta foi adicionado"*. A revisao de premissa **nao e concretizacao de stack, e tem exatamente a mesma topologia**.

```yaml
# lens-NN-{slug}.revision-{NNN}.md  — irmao do original, nunca substituicao
kind: modeling_lens_revision
revises: "modeling/wave-N/lens-NN-{slug}.md"
reason_for_revision: premise_removed | premise_refuted | option_superseded | constraint_added
supersedes:                       # por SECAO, nunca o arquivo inteiro
  - section: string               # o `#slug` que este delta substitui
    rationale: string
```

**Deteccao e tratamento:** identicos aos da §4.1 — `stale_reason: lens_revision`, severidade `medium`, delta aditivo benigno, Fase 1 intacta. A diferenca esta na **aresta**: cada entrada de `supersedes[]` materializa uma aresta `supersedes` da revisao para a secao revisada, e o grafo passa a responder **"esta secao ainda e autoritativa?"** — uma pergunta que nenhuma quantidade de prosa responde.

> **O EdgeType ja existia no catalogo do motor; o que faltava era o genero declara-lo.** Ver `_core/REOPENING_VOCABULARY_PROTOCOL.md` §6.

### 4.1 Sub-status `stale_by_phase2_reprocessing` (v1.1.0+)

Caso especial de `stale`: a ancora aponta uma das **15 lentes elegiveis a Phase 2** (3, 7, 8, 10, 11, 12, 13, 17, 21, 22, 23, 25, 26, 31, 32), o `from` foi criado **antes** do Stack Gate fechar e da execucao de Phase 2, e o `to` recebeu `phase_2_delta` apos a criacao do edge. O `last_modified(to) > last_modified(from)` resulta da reprocessamento Phase 2 — nao de mudanca de modelagem agnostica.

**Detecao:** `brain-map check`/`rebuild` deteta este sub-status comparando:
1. `to` esta na lista das 15 lentes elegiveis.
2. `to` tem secao `phase_2_delta` presente.
3. `last_modified(to.phase_2_delta_block) > last_modified(from)`.
4. `last_modified(to.phase_1_block) <= last_modified(from)` (a Fase 1 nao mudou — apenas o delta de Fase 2 foi adicionado).

Se as 4 condicoes valem: marcar `status: stale` com `stale_reason: phase2_reprocessing` no edge.

**Tratamento:**
- **Reviewer (`spec-reviewer`, `wave-reviewer`):** reporta com severidade `medium` (nao `high`) e categoria `modeling_drift` com sub-categoria `phase2_reprocessing_drift` — a mudanca e esperada e bem-comportada (delta aditivo), mas o consumidor (spec/plano) ainda nao consumiu nomenclatura concreta. Acao recomendada: revisar se a spec se beneficia de re-spec com termos da stack concreta (ex.: trocar "evento de dominio" por "Kafka topic" se Lens 11 ganhou Kafka como broker).
- **Implementador (`impl-executor`):** reabrir destino, ler `phase_2_delta`, decidir se a tarefa pode usar nomenclatura concreta sem alterar comportamento da spec. Se mudanca semantica relevante: escalar para human-gate (re-spec da fatia via `/spec` ou aceitar override).
- **Skill `/brain-map check`:** lista transicoes para `stale_by_phase2_reprocessing` separadamente das transicoes `stale` regulares no relatorio, com mensagem canonica:
  ```
  N edges entraram em status stale_by_phase2_reprocessing nesta sessao.
    Razao: as 15 lentes elegiveis a Phase 2 receberam delta concreto apos /phase2 all.
    Acao recomendada: rodar /spec-review nas fatias afetadas (severidade medium, nao bloqueante).
    Se nenhuma fatia precisa re-spec: nao acao — o sub-status e benigno e coexiste com edges valid.
  ```
- **Override:** consumidor pode declarar `accepts_phase2_drift: true` no frontmatter da spec para suprimir warnings em re-runs de `/spec-review` referente a este edge especifico (registro auditavel).

**Por que existe:** sem este sub-status, todo Phase 2 produz "mar de stale" — 15 lentes mudam, dezenas de edges entram em stale, reviewers reportam tudo como `modeling_drift` `high` e usuario perde sinal versus ruido. Distinguir reprocessamento esperado de drift real e essencial para o ciclo agnostico → concreto funcionar sem fadiga de alertas.

Status nao e auto-curativo — `brain-map` apenas detecta. Resolucao e sempre humana.

---

## 5. Normalizacao de Path-Ancora antes do Hash

`brain-map` deriva `edge.id` por hash determinista. Para idempotencia entre runs, paths-ancora sao **normalizados** antes do hash:

1. Decompor em `path` + `section`.
2. `path`: relativo ao Brain root, sem prefixo `{slug}-brain/`, slash unix, sem `./` no comeco, sem `..`.
3. `section`: minuscula, sem acentos, espacos -> hifens, caracteres nao alfanumericos (exceto hifen) descartados, hifens consecutivos colapsados.
4. Concat do basis -> sha256 -> truncar 12 chars -> prefixar `edge-`. **Forma canonica (v1.77.0+, reconciliada com o motor):**
   `"{from_node_id}|{to_node_id}|{type}|{source_section}"` quando ambos os node_ids resolvem; senao `"{from_path}|{to_path}|{type}|{source_section}"`. Quando `target_section` esta preenchido, e **concatenado ao final**: `"...|{target_section}"`.

   > **Tres divergencias corrigidas em v1.77.0.** A formula anterior (a) misturava `{path}` de ORIGEM com `{to}` de DESTINO, (b) prefixava `#` na secao — o motor nunca prefixou — e (c) **nunca mencionava `source_section`**, que e justamente o campo que o motor usa. Doutrina e motor produziriam hashes diferentes se a doutrina fosse lida ao pe da letra. A implementacao e `hooks/brain_rebuild.py#compute_edge_id`, verificada pelo `--self-test`.

Ancora escrita como `{slug}-brain/modeling/wave-2/lens-01-domain.md#Bounded Context: Pedidos` produz mesmo `edge.id` que `modeling/wave-2/lens-01-domain.md#bounded-context-pedidos`. Isso garante que reformatacoes cosmeticas nao fragmentam o grafo entre runs.

---

## 6. Cardinalidade e Multiplicidade

Uma ancora aparece em N lugares do Brain (varios specs podem `domain_ref` o mesmo bounded-context). Brain-map produz **um edge por par** `(from-artifact + section-origem, to-artifact + section-destino, type)`.

Casos:
- Spec1 e spec2 ambos referenciam `lens-01#bc-pedidos` com `domain_ref` -> 2 edges (um por origem), nao 1.
- Spec1 referencia `lens-01#bc-pedidos` com `domain_ref` E `behavior_ref` (caso anomalo) -> 2 edges (um por type). Reviewer sinaliza `mixed_typing` se detecta.
- Spec1 referencia `lens-01` (sem secao) E `lens-01#bc-pedidos` -> 2 edges, com `target_section` distintos. Sao informacoes diferentes (artefato inteiro vs secao especifica).

---

## 7. Manual Edges (frontmatter `manual_edges[]`)

Casos legitimos (declarar edge que nao deriva de `sources/consumers/anchor_refs`):
- ADR de revision em branch declara `invalidates` ADR canonico do trunk.
- Lente declara `depends_on` outra lente fora da relacao predecessora-sucessora natural (caso raro).
- Spec declara `supersedes` spec anterior depois de refactor.
- Task declara `covers` cenario BDD que nao foi possivel emparelhar automaticamente via `behavior_ref`.

Nao usar para coisa que ja existe em outra fonte. `sources[]` e o lugar de "deriva de"; usar `manual_edges[]` para `derived_from` de algo ja apontado em `sources[]` produz edge duplicado e e detectado como `redundant_manual_edge` pelo brain-map.

---

## 8. Validacao no Tempo de Escrita

Quando um agente **escreve** anchor_ref novo:

1. Resolver path absoluto seguindo Secao 2.
2. Verificar existencia (Glob/ls) — nao validar conteudo, so existencia.
3. Se `#secao` esta presente, verificar existencia da secao **comparando SLUGS, nunca literais** (v1.81.0+): extrair os headings do alvo (`^#+\s+(.+)$`), aplicar a normalizacao da §5 passo 3 a cada um, e conferir se o slug da ancora esta no conjunto.

   > **A contradicao corrigida.** Ate a v1.80.0 este passo mandava `Grep ^#+\s+{secao-literal}` — mas a ancora e gravada **slugificada** (minuscula, sem acentos, espacos em hifens, nao-alfanumericos descartados, hifens colapsados). Procurar o **literal** de um heading a partir de um slug **nunca casa**: `#bounded-context-pedidos` jamais encontra `## Bounded Context: Pedidos`. O passo 6 abaixo entao promete "warning soft" e `broken` garantido no proximo rebuild — ou seja, a validacao de escrita **sempre falhava**, e a doutrina descrevia como comportamento normal o que era o proprio defeito. A §5 e a §1.1 ja foram reconciliadas com o motor na v1.77.0; esta e a terceira formulacao, e ela ficou para tras.
4. Se ambos passam: gravar o anchor_ref normalmente.
5. Se artefato nao existe: erro hard — anchor_ref invalido por construcao. Agente deve corrigir antes de gravar (ou converter em `manual_edge` com `rationale` explicando se for caso de declaracao prospectiva).
6. Se artefato existe mas secao nao: warning soft — agente pode gravar, mas brain-map vai marcar `broken` no proximo run; reviewer vai escalar.

Esta validacao em escrita custa O(1) por anchor (uma checagem de existencia) e evita acumulo de broken edges.

### 8.1 Regra de slug para AUTORES (v1.81.0+)

A §10.4 governa o **rename** de um heading ja existente. Nada governava a **escrita inicial** — e e ali que o autor decide a forma da ancora. Regra:

- **Escreva a ancora ja slugificada**, aplicando a §5 passo 3 ao heading de destino. Na duvida, prefira **copiar o heading literal e normalizar**, em vez de digitar o slug de memoria.
- Casos de borda que mais quebram, todos resolvidos pela mesma normalizacao: **acentos** (`## Modelagem de Integrações` -> `#modelagem-de-integracoes`), **dois-pontos e pontuacao** (`## Bounded Context: Pedidos` -> `#bounded-context-pedidos`), **numeros e pontos** (`## 4.2 Contratos` -> `#42-contratos`), **parenteses** (`## Cache (Redis)` -> `#cache-redis`), **travessao e hifens seguidos** (`## Auth — OAuth2` -> `#auth-oauth2`, com os hifens consecutivos **colapsados**), **code-span** (`## O campo \`status\`` -> `#o-campo-status`).
- **Heading duplicado no mesmo arquivo** produz slug duplicado, que o motor reporta (`duplicate_section_slug`) e que torna a ancora **ambigua**: desambiguar o heading no destino, nunca "escolher" qual ocorrencia se quis apontar.
- **Um heading com edge de entrada e contrato publicado** (§10.4) — a implicacao para quem escreve e simetrica: ao criar o heading que sera ancorado, escolha um titulo que voce nao pretende reescrever por estilo.

---

## 9. Interacao com `brain-map`

`brain-map` e o unico agente que materializa o grafo. Demais agentes:
- LE `_graph/edges.yaml` ou `_graph/index.yaml` para queries (ex: "quem consome lens-04?", "quais specs cobrem invariante I-001?").
- NUNCA escreve em `_graph/`.
- Para criar edge novo, edita o **frontmatter do artefato** (`sources[]`, `consumers[]`, `manual_edges[]`) ou o `anchor_refs[]` da spec — e roda `/brain-map` para regenerar o snapshot.

Se um agente precisa de uma query sem snapshot disponivel (ex: brain recem-criado, sem brain-map ainda rodado), o agente faz a query ad-hoc via Glob+Grep em `{brain}/` e registra warning para o usuario rodar `/brain-map`.

---

## 10. Casos de Borda

### 10.1 Ancora apontando artefato em fase ainda nao gerada

Spec que `adr_ref` um ADR de Stack Gate antes do Stack Gate ter rodado: ancora resolve para `gates/stack/adr-NNN-...` que nao existe. `broken`. Spec invalida — bloqueia `/plan` e `/implement`. Solucao: declarar `manual_edge` com `type: depends_on` apontando `gates/stack/` (pasta), e aguardar gate.

### 10.2 Ancora cross-branch (spec da branch A referencia artefato da branch B)

Proibido por construcao. Branches sao isoladas. Se a spec precisa do conteudo de outra branch, o usuario deve promover branch B para trunk antes (operacao do `evolving-router`), ou copiar o artefato relevante para branch A explicitamente. Brain-map detecta cross-branch references como `cross_branch_anchor` e bloqueia geracao do snapshot.

### 10.3 Ancora apontando branch quando track ativa e trunk

Caso anomalo (ancora `gates/branches/{slug}/architecture/adr-...md` aparecendo em frontmatter de artefato no trunk). Significa que o trunk esta dependendo de algo que so existe na branch — drift critico. Brain-map gera edge mas marca `metadata.notes: trunk_depends_on_branch`. Wave-reviewer escala como `canonical_divergences.trunk_polluted_by_branch`. Solucao: promover a branch ou remover a referencia.

### 10.4 Rename-Ripple — ancora cuja section mudou de nome ou migrou (v1.67.0+)

Heading `## Bounded Context: Pedidos` renomeado para `## Bounded Contexts: Pedidos e Cobrancas`. Ancoras antigas `#bounded-context-pedidos` quebram — o arquivo existe, mas o `#slug` nao resolve mais. O rebuild marca `broken` com `broken_cause: section_not_found`.

**Principio.** Um heading referenciado por edge(s) de entrada e um **contrato publicado** (linguagem ubiqua), nao texto livre. Renomear ou mover esse heading — ou fragmentar o arquivo por P19 — e um **evento de ripple**, nao uma edicao isolada. Rename e fragmentacao sao atos legitimos e frequentes; o contrato e **robustez ao rename, nao proibicao** do rename.

**Procedimento (o autor da mudanca).** Ao renomear ou mover um heading que tem edge de entrada: (a) **preservar o slug** (manter um heading cujo slug bata com o antigo, quando fizer sentido), OU (b) **fazer o ripple** — reescrever TODAS as referencias de entrada ao slug antigo para o novo alvo: `target_section` nos `anchor_refs.{tipo}[]` / `sources[]` / `manual_edges[]` dos artefatos de origem, e `pointed_from_anchors[]` no header canonico do `core/` (edges `empirical_anchor_reverse`). Na **fragmentacao P19**, re-apontar `parent.md#secao` para `parts[i].md#secao` (o sub-fragmento que passou a dono da secao).

**Defesas em profundidade (v1.67.0+, automatizam o ripple).** (i) **Rebuild-time:** o `hooks/brain_rebuild.py` marca `broken_cause: section_not_found` e o gerador deterministico casa o slug antigo contra os headings vivos do alvo (Levenshtein + contencao de tokens, limiar `>= 0.80`, vencedor unico; inclui o caso de fragmentacao via `cohesive_sets`) emitindo `gate.section_anchor_autofix[]`; a categoria de auto-fix `broken_section_anchor_with_renamed_heading` (`agents/transversal/brain-map.md` §2.1-bis) aplica a reancoragem com human-gate por correcao. Ambiguos (empate, duplicate slug §10.5, ou sem candidato `>= 0.80`) sao **pulados**, nao adivinhados. (ii) **Write-time:** o hook PostToolUse (`hooks/brain_reverse_link_hook.py`) detecta, no momento da edicao, um heading-contrato cujo slug deixou de resolver e propoe o ripple. (iii) **Stop:** o `hooks/brain_drift_check_hook.py` superficia "SECTION-ANCHOR DRIFT: N edge(s)" para o drift ser pego cedo em vez de acumular. Recuperacao manual continua valida para os ambiguos: editar as ancoras para o novo slug, ou recriar a secao com o nome antigo apontando ("see also") para a nova.

### 10.5 Section duplicada no mesmo arquivo

Dois headings `## Pedidos` no mesmo arquivo geram colisao de slug. Brain-map detecta via re-hash do AST de headings e gera erro `duplicate_section_slug` no relatorio. Resolver renomeando uma das duas (ex: `## Pedidos (consumer)` e `## Pedidos (producer)`).

---

## 11. Compatibilidade com Versoes Anteriores

Versoes pre-0.5.0 do Brain podem ter:
- Ancoras com prefixo `{slug}-brain/` (formato antigo) — brain-map normaliza removendo prefixo no proximo run; nao quebra.
- Ausencia de `manual_edges[]` em frontmatters antigos — campo opcional, nao obrigatorio.
- `anchor_refs[]` em formato flat (sem familia tipada) — brain-map de 0.5.0 emite warning `untyped_anchor_ref` mas continua processando como `derived_from` generico ate o agente migrar para familia tipada.

Migracao recomendada: rodar `/brain-map --check` apos upgrade para inventario de ancoras nao normalizadas; rodar `/brain-map` (rebuild) para regenerar snapshot com ancoras normalizadas; commit do `_graph/` resultante.

---

## 12. Sumario para o Consumidor

Ao implementar agente novo que consome ancoras, seguir checklist:

1. Resolver `active_track` antes de qualquer ancora.
2. Para cada ancora: aplicar Secao 2 (resolucao de path com fallback esparso).
3. Decidir modo de leitura (Secao 2 Passo 3): artefato inteiro ou secao especifica.
4. Antes de usar conteudo lido: consultar `_graph/edges.yaml` para `status`. Se `broken`, abortar; se `stale`, agir conforme Secao 4 (revisor reporta, implementador reabre); se `valid`, prosseguir.
5. Ao criar nova ancora: validar antes de gravar (Secao 8).
6. NUNCA escrever em `_graph/`.
7. NUNCA inventar `EdgeType` novo sem bump coordenado.

Este protocolo e a fonte de verdade. Disputa de interpretacao se resolve aqui.

---

## 13. Back-link Reverso Automatico (consumers[] back-fill)

Toda escrita de novo `sources[]`, `anchor_refs.{kind}_refs[]` ou `manual_edges[]` em qualquer artefato do Brain dispara uma cascata de back-fill: o destino da ancora recebe um item correspondente em seu proprio `consumers[]` (frontmatter), refletindo o reverso do edge.

### 13.1 Quem dispara

O **agente write-enabled** que cria a ancora (sdd-slice, agentes de lente, evolving-bugfix, claude-md-generator quando aplicavel, etc.) e responsavel por garantir que o back-link seja propagado. Tres caminhos suportados:

1. **Inline (preferido para escritas pontuais):** o proprio agente, apos gravar o artefato origem, abre o artefato destino, parseia frontmatter, anexa item em `consumers[]` se ausente, regrava destino. Auditoria via `discovery_kind: frontmatter`.
2. **Delegado a brain-map (preferido para batches):** o agente apenas grava o artefato origem com refs corretos e sinaliza ao orquestrador (skill) para invocar `/brain-map reverse-link-only` ao final da operacao. Mais barato quando varias ancoras sao criadas em sequencia (uma onda inteira, uma spec completa).
3. **Lazy via rebuild:** se nem o agente nem o orquestrador disparam back-fill, o proximo `/brain-map rebuild` fara o trabalho. Aceitavel mas indesejado — deixa o destino com `consumers[]` defasado entre runs.

A regra operacional canonica: **write-enabled NAO commita um artefato com refs novos sem garantir que pelo menos um dos tres caminhos foi acionado**. Skills de orquestracao (`/spec`, `/model`, `/dag`, `/fix`, `/feature`) DEVEM invocar `/brain-map reverse-link-only` automaticamente ao final da operacao, sem human-gate (operacao idempotente, sem efeito colateral fora do `consumers[]`).

### 13.2 Forma do item back-fillado

Quando o agente origem grava ancora `to: "modeling/wave-2/lens-04-behavior.md#cenario-checkout"`, o destino (`lens-04-behavior.md`) recebe em `consumers[]`:

```yaml
consumers:
  - path: "<path do artefato origem, formato canonico>"
    type: "<EdgeType reverso, conforme catalogo>"
    description: "auto-back-filled via {kind}_ref de {origem}"
    target_section: "#cenario-checkout"  # secao especifica que originou o edge
    discovery_kind: frontmatter
```

Se ja existe item identico (mesmo `path` + `target_section`), nao duplicar — atualizar `last_verified_at` (gerenciado pelo brain-map) e seguir.

### 13.3 Cardinalidade

Um destino pode ser consumido por N origens. Lente 4 pode aparecer em `consumers[]` de uma dezena de slice-specs. Sem limite de cardinalidade — o `consumers[]` e a memoria reversa explicita do grafo.

### 13.4 Quando NAO back-fillar

- Quando o destino e artefato externo (path fora do Brain root) — nao ha frontmatter para tocar.
- Quando o destino e `_graph/` — proibido escrever em snapshot derivado (Secao 12, regra 6).
- Quando o destino e um arquivo binario (imagem, asset) — frontmatter nao se aplica.
- Quando a ancora aponta para destino com `status: broken` — back-fill nao salva ancora quebrada; corrigir o broken antes.

### 13.5 Failsafe: brain-map auditoria

Em todo `/brain-map rebuild` ou `/brain-map check`, o agente compara `forward_index` vs `reverse_index`. Para cada edge presente em forward mas ausente em reverse: emitir warning `missing_back_link` com `evidence.discovered_in` (origem) + alvo. Esses edges sao automaticamente back-fillados em `rebuild`; em `check` sao listados como pendencia.

---

## 14. Auto-stale Detection e Propagacao de Drift

> **Vigencia:** v0.7.0+. Antes de v0.7.0, `stale` ja era classificado pelo brain-map (Secao 4) mas nao havia notificacao automatica para downstream. Esta secao define o contrato de propagacao.

### 14.1 Conceito

Edge `stale` significa: artefato destino existe e secao apontada existe, MAS `last_modified(to) > last_modified(from)`. O destino mudou apos o origem ter sido escrito. Pode indicar:

1. **Modeling drift legitimo:** lente alvo foi refinada, spec/task/codigo origem ainda nao reabriu.
2. **Drift textual significativo:** secao mudou semanticamente (renome, reescrita de cenario BDD, mudanca de invariante).
3. **Mudanca cosmetica:** typo corrigido na lente — sem impacto em downstream, mas detectado como stale por timestamp.

`brain-map` nao distingue (1)/(2)/(3) — apenas marca `stale` por timestamp. A distincao cabe ao revisor downstream.

### 14.2 Transicoes de status entre runs

A cada `/brain-map rebuild`, o agente compara o snapshot novo com `_graph/edges.yaml` anterior (carregado no passo 2 do rebuild). Para cada edge cujo `id` existia em ambos snapshots, classificar a **transicao**:

| Transicao              | Significado                                                      |
|------------------------|------------------------------------------------------------------|
| `valid -> stale`       | Destino mudou desde o ultimo run. Candidato a drift novo.         |
| `valid -> broken`      | Destino sumiu (artefato deletado ou secao renomeada/removida).    |
| `stale -> valid`       | Origem foi reabsorvido (atualizado depois do destino). Drift resolvido. |
| `stale -> broken`      | Stale evoluiu para broken (destino sumiu).                        |
| `broken -> valid`      | Destino restaurado. Drift resolvido.                              |
| `broken -> stale`      | Edge anteriormente broken voltou a apontar para destino existente, mas timestamp do origem ainda atras. |

Transicoes `valid -> *` e `stale -> broken` sao **drift novo desde o ultimo run** — alvo da propagacao deste contrato.

### 14.3 Materializacao no snapshot

Brain-map registra cada transicao em `{brain}/_graph/index.yaml#stale_transitions[]` (e quando aplicavel `broken_transitions[]`):

```yaml
stale_transitions:
  - edge_id: edge-a1b2c3d4e5f6
    from: sdd/deliveries/delivery-007/slice-spec.md
    to: modeling/wave-2/lens-04-behavior.md#cenario-checkout
    transition: "valid -> stale"
    detected_at_run_id: 01HXYZ...
    previous_status: valid
    previous_run_id: 01HXYW...
    last_modified_to: 2026-04-27T13:42:11Z
    last_modified_from: 2026-04-25T09:10:00Z
    metadata:
      track: trunk
      bidirectional_pair: edge-9z8y7x6w5v4u
broken_transitions:
  - edge_id: edge-fedcba654321
    from: sdd/deliveries/delivery-007/tasks/task-003.md
    to: modeling/wave-2/lens-04-behavior.md#cenario-renomeado
    transition: "valid -> broken"
    detected_at_run_id: 01HXYZ...
    cause: section_not_found
```

`stale_transitions[]` e `broken_transitions[]` sao **delta** — limpos a cada novo `rebuild` que muda algum status. Nao sao log historico (isso vive em `_graph/history/`).

### 14.4 Propagacao para downstream

#### wave-reviewer

Ao executar (graph-first, Secao "Consulta ao Grafo Materializado"):
1. Ler `index.yaml#stale_transitions[]` e `broken_transitions[]`.
2. Filtrar entradas onde `from` esta sob `modeling/wave-{N}/` (onda sob revisao) ou onde `to` aponta para artefato da onda.
3. Para cada entrada filtrada: elevar para finding `modeling_drift` (transicao para stale) ou `coverage_gaps`/`canonical_divergences` (transicao para broken). Severidade **por CAUSA** (v1.84.0) — a transicao de stale passa a carregar `cause`:

   | `cause` | Severidade | Por que |
   |---|---|---|
   | `semantic_drift` | **`high`** | a **fatia da secao ancorada** mudou — o trecho de que alguem dependeu literalmente mudou debaixo dele |
   | `content_changed` | `medium` | o arquivo mudou **fora** da secao ancorada (ou nao ha secao, ou nao ha linha de base) |
   | `phase2_reprocessing` | §4.1 (benigno) | reprocessamento Phase 2; nao escala severidade |
   | (ausente) | `medium` | snapshot em schema anterior a 1.8 — degrada para o comportamento antigo, **declarando** que a causa nao veio |

   Ate a 1.7 **todo** `valid -> stale` chegava aqui como um bloco unico `medium`, e a causa nao existia no motor. Um `touch` nao produz mais transicao alguma.

   **(v1.89.0) O mesmo instrumento pisa a severidade do `core_drift_index`.** A aresta `empirical_anchor_reverse` aponta do artefato `core/` para a secao ancorada do briefing; quando ela NAO esta em `semantic_drift`, o briefing nao mudou **onde aquele artefato aponta**, e a severidade de drift e pisada em `info` por mais minors que a versao tenha andado. A escada de versao permanece como **teto**; o conteudo passa a ser o **piso**.
4. Evidencia: `evidence.transition` + `detected_at_run_id`.

#### spec-reviewer

Identico ao wave-reviewer, mas filtragem por `from` ou `to` referenciando a spec sob revisao (delivery-cut, slice-spec, ADRs ancorados, contratos).

#### impl-executor / impl-reviewer

Stale na cadeia task -> spec -> Brain disparado por transicao `valid -> stale` recente: escalar para human-gate antes de prosseguir/aprovar. Evita codar contra spec que mudou ha minutos sem revisao.

### 14.5 Skill `/brain-map` reporta transicoes

Output da skill em modo `rebuild` e `check` inclui bloco:

```
Transicoes desde ultimo run ({previous_run_id}):
  valid -> stale:    {N}  -> ver _graph/index.yaml#stale_transitions
  valid -> broken:   {N}  -> ver _graph/index.yaml#broken_transitions
  stale -> valid:    {N}  (drift resolvido)
  stale -> broken:   {N}  (escalou)
  broken -> valid:   {N}  (drift resolvido)
  broken -> stale:   {N}
```

### 14.6 Quando NAO propagar

- **Snapshot inicial** (sem `previous_run_id`): nao ha transicao a comparar. Nao emitir `stale_transitions[]` neste run.
- **Mudanca cosmetica — IMPLEMENTADO em v1.84.0.** De v0.7.0 ate v1.83.0 esta linha dizia "nao implementado; todas as mudancas timestamp-based viram stale", e a supressao era prometida por um campo `cosmetic_change: true` que nenhum agente jamais escreveu. A implementacao real dispensa a declaracao: o motor **compara o sha do conteudo relevante** (a fatia da secao ancorada quando ha `target_section`; o arquivo inteiro quando nao ha) contra a linha de base gravada quando o edge esteve `valid`. **mtime novo com conteudo identico devolve `valid`** — um `touch`, um `chmod`, um checkout que reescreve o arquivo com o mesmo conteudo deixam de produzir drift, **sem ninguem precisar declarar nada**. Uma supressao que depende de declaracao voluntaria e uma supressao que nao acontece.
- **Edge manual_edges[] sem section anchor:** edges granulares (path-only) tem stale apenas se artefato destino for inteiramente substituido; renomear secoes nao afeta.

### 14.6-bis Reconciliar AUMENTA `stale` — e essa e a assinatura do sucesso (v1.89.0+)

Depois de uma reconciliacao em massa bem-sucedida, o operador ve **dois indicadores se movendo em direcoes opostas**: o indice de drift cai e a contagem de arestas `stale` sobe. Medido numa rodada real: drift de **621 para 22 linhas**, `stale` de **491 para 706**.

**Nao ha contradicao — os dois numeros medem coisas opostas.** Uma aresta reversa fica `stale` quando a origem dela foi reescrita depois da ancora, e **uma reconciliacao, por definicao, reescreve artefatos**. Reconciliar aumenta `stale` **necessariamente**: e o mecanismo funcionando, nao regredindo.

Vale registrar porque a leitura ingenua e desanimadora e leva a acao errada — desfazer a reconciliacao, ou tratar o `stale` novo como divida a "consertar". Ele se resolve sozinho na proxima passada de quem consome as arestas.

### 14.7 Escalada cronica via `stale_history` (v0.9.0+)

Alem do delta efemero (`stale_transitions[]` por run), brain-map persiste `metadata.stale_history` por edge — auditoria longitudinal que sobrevive entre runs. Os campos canonicos sao `consecutive_stale_runs`, `total_stale_episodes`, `consecutive_broken_runs`, `total_broken_episodes`, `first_stale_detected_at`, `last_stale_detected_at`, `last_resolved_at` (definidos em `schemas/_graph/edge-schema.md`).

**Thresholds canonicos para escalada de severidade** — aplicaveis por todos os consumidores do snapshot que classificam findings (`gap-radar`, `wave-reviewer`, `spec-reviewer`, futuros revisores):

| Condicao                                                              | Escalada de severidade                       | Significado                                                    |
|-----------------------------------------------------------------------|----------------------------------------------|----------------------------------------------------------------|
| `consecutive_stale_runs >= 3`                                         | `medium` -> `high`                            | Drift estavel; ancora "esquecida" por 3+ rebuilds              |
| `consecutive_stale_runs >= 6`                                         | qualquer -> `critical`                        | Drift muito estavel; revisao prioritaria                       |
| `total_stale_episodes >= 5`                                           | `medium` -> `high`                            | Edge oscilante; instabilidade no destino                       |
| `consecutive_stale_runs >= 3` E `total_stale_episodes >= 5`           | qualquer -> `critical`                        | Cronico + oscilante                                            |
| `consecutive_broken_runs >= 2`                                        | qualquer -> `critical`                        | Broken sustentado entre rebuilds (impede progresso)            |

Esses thresholds sao **canonicos**: alteracao requer atualizacao deste protocolo + `gap-radar` + `wave-reviewer` + `spec-reviewer` em uma unica mudanca, para preservar estabilidade de diagnostico entre revisores. Findings que aplicam escalada declaram em `evidence.stale_history` quais contadores foram acionados e qual threshold disparou.

**Invariante de monotonicidade (v0.15.0+).** Override por projeto via `metadata.yaml#quality_thresholds` deve preservar `0 < high < critical` estritamente. Caso contrario, agentes consumidores **abortam** com mensagem canonica antes de iniciar scan. `critical: 0` e proibido (mascara desabilitada — para desabilitar, remover o subcampo). Detalhe completo da validacao em `schemas/project/metadata-schema.md` regra 18.

`stale_history` complementa `stale_transitions[]`/`broken_transitions[]` (delta efemero por run): o delta diz "o que mudou agora"; `stale_history` diz "ha quanto tempo este edge esta degradado". Diagnosticos cronicos so aparecem via `stale_history`.

---

## 15. Limitacao: Leitura de Ancora Fria (Foresight — v0.12.1+)

O hook PostToolUse (v0.12.0 G3) aciona `/brain-map reverse-link-only` apos `Edit|Write|MultiEdit` em artefatos do Brain — cobrindo edicoes diretas fora de skills. Mas existe uma lacuna operacional residual:

**Caso nao coberto:** quando um agente **le** uma ancora (sem editar o artefato consumidor) mas o artefato-destino foi modificado externamente desde o ultimo rebuild, o hook nao dispara porque nao houve escrita. A ancora pode estar `stale` sem que o agente ou o snapshot atual saiba.

**Implicacao pratica:** agentes em fase `sdd` ou `implementing` que leem ancoras frias (artefatos nao tocados ha varios rebuilds) podem trabalhar contra destinos que mudaram. Esse risco e aceito como trade-off do modelo single-session.

**Mitigacao disponivel (nao automatica):**

1. Skills `/plan`, `/task` e `/implement` ja invocam `/brain-map check` antes de prosseguir (gate de ancora no fluxo).
2. O relatorio de `/brain-map check` exibe `stale_transitions[]` que ainda nao foram resolvidas desde o ultimo rebuild.
3. Quando `/brain-map check` reportar ancoras `stale` ou `broken` afetando o artefato sendo consumido, o agente DEVE invocar `/brain-map rebuild` antes de prosseguir — conforme Secao 4 deste protocolo.

**Recomendacao operacional:** ao iniciar sessao de trabalho apos intervalo (ex.: novo dia ou nova sessao de Claude Code), rodar `/brain-map check` antes do primeiro `/plan`, `/implement` ou `/spec-review`. Nao e automatico porque seria muito restritivo — e norma operacional documentada aqui.

---

## `stale` instantaneo nao e sinal; a PERSISTENCIA e (v1.95.0+)

Este protocolo ja registra que **reconciliar AUMENTA `stale`** — e a assinatura esperada do sucesso (medido: drift de 621 para 22 enquanto `stale` ia de 491 para 706). Segue uma consequencia que o hook de saida nao honrava: **alarmar sobre o total instantaneo e recomendar o comando que o CALCULA e um laco estavel de ruido** — seguir a sugestao devolve o mesmo numero.

Medido em campo, duas vezes: 709 `stale` (633 deles `empirical_anchor`) com `broken: 0`, emitidos **minutos depois** de um rebuild bem-sucedido; e noutro projeto 1.049, dos quais **73%** sao de uma classe que o rebuild **nunca** resolve — ela reconcilia por `/canonize` do tema.

**A regra:** `stale` isolado nao alarma. O gatilho e `consecutive_stale_runs >= quality_thresholds.consecutive_stale_runs.high` (canonico 3) — o que **nao se resolve rodando de novo**. O instrumento existe desde a v0.13.0 (`edge_stale_history`) e o hook o lia zero vezes.

**E a prescricao e POR CATEGORIA:** `counter_drift` resolve com rebuild (a unica que resolve); `broken` exige revisar a ancora (`auto-fix` cura as quebras mecanicas); `stale` persistente exige reconciliar a FONTE; `core_drift` exige decidir entre atualizar o `core/` ou absorver no briefing. *Um detector correto com prescricao errada e pior que nenhum detector, porque gasta a atencao que o detector certo vai precisar.*

## 16. Limites do PostToolUse Hook (v0.15.0+ — documentacao explicita)

O hook `hooks/brain_reverse_link_hook.py` automatiza reverse-link do grafo apos edicoes feitas via Edit/Write/MultiEdit dentro de Claude Code. Ele tem limites operacionais que o usuario deve conhecer para nao confiar no hook como fonte unica de freshness:

### 16.1 O que o hook FAZ
- Detecta paths sob `{slug}-brain/` ou layout custom (ancestor walk via `metadata.yaml`).
- Agrupa edicoes por sessao com **debounce de 30s** por path (mesmo path nao re-emite instrucao dentro da janela).
- Emite instrucao consolidada ao assistente quando `BATCH_THRESHOLD = 8` paths distintos sao acumulados (early-flush em sessao longa).
- Em SessionEnd: emite instrucao final consolidada cobrindo todos paths nao-emitidos.
- Persiste estado por sessao em `/tmp/dimmy-dev-hook-{session_id}.json`.

### 16.2 O que o hook NAO FAZ (limites)

**Limite 1: Edicoes externas.** O hook so dispara em Edit/Write/MultiEdit dentro de Claude Code. Edicoes feitas via Cursor, IDE direto (VS Code sem Claude Code), `vim` no terminal, `git checkout` que muda arquivos, ou edicao manual em editor externo NAO disparam o hook. O grafo fica obsoleto silenciosamente ate o proximo `/brain-map rebuild` ou edicao via Claude Code.

**Limite 2: Single-session.** Estado e por sessao (`session_id` do payload). Duas sessoes Claude Code paralelas no mesmo projeto produzem dois estados independentes — paths editados na sessao A nao aparecem no estado da sessao B. Modelo nao-recomendado (corrupcao de YAML).

**Limite 3: Janela de debounce.** Edicoes em rajada (lente reescrita 5 vezes em 20s) emitem instrucao 1x. Se a 5a edicao e a unica relevante semanticamente e as 4 anteriores foram triagem, o hook ainda agrupa todas — comportamento pretendido (consolidacao), mas pode mascarar quando exatamente o conteudo final foi escrito.

**Limite 4: Kill abrupto.** Se a sessao Claude Code morre antes de SessionEnd disparar (ex.: kill -9 do processo, crash de OS), o flush final nao ocorre. Paths agregados ficam em `/tmp/...json` mas nao sao consolidados — proximo `/brain-map rebuild` cobre, mas ha janela ate la.

**Limite 5: TTL de estado.** `/tmp` e limpo periodicamente pelo SO (varia entre macOS, Linux, container). Sessao com idle longa (> tempo de TTL do `/tmp`) pode perder estado mesmo viva. Mitigacao: rodar `/brain-map check` ao retomar trabalho apos pausa longa.

**Limite 6: Filtragem por extensao.** So processa `.md`, `.yaml`, `.yml`. Edicoes em `.json`, `.toml`, codigo da `app/` nao disparam. Por design — grafo do Brain so cobre artefatos do Brain.

**Limite 7: Ignora subpaths.** `_graph/`, `operational/logs/` e `CLAUDE.md` raiz do Brain sao ignorados (paths de saida do proprio brain-map ou logs ruidosos).

### 16.3 Recomendacao operacional consolidada

Para mitigar limites 1, 2, 4 e 5: rodar `/brain-map rebuild` (nao apenas `check`) **manualmente** em tres pontos:

- **Inicio de sessao** apos intervalo > 1 dia ou apos editar fora do Claude Code.
- **Antes de `/spec-review`, `/wave-review`, `/plan`, `/implement`** quando trabalho recente envolveu edicoes fora de skills.
- **Apos retomar de kill/crash** ou ao trocar entre branches (Git checkout muda arquivos sem disparar hook).

A regra de ouro: **o hook e otimizacao, nao garantia.** O grafo confiavel e o do `rebuild` mais recente.

## A ancora e validada na ESCRITA, nao no rebuild (v1.126.0+)

**Todo agente que emite `anchor_refs[].section` resolve o slug contra os headings REAIS do alvo antes de gravar.** O custo e um `Read` do alvo — que o agente **quase sempre ja fez**.

Medido: de 108 quebras num projeto, **35 eram `#slug` derivado de um label em NEGRITO**, nao de heading. E o defeito nao e do operador: o agente estava lendo o alvo e identificando *"a secao que fala de X"* — e **visualmente, `**X …**` seguido de tabela E uma secao**; e assim que um humano le. Ele aplicou a regra de slugificacao a esse texto e produziu um fragmento **sintaticamente perfeito e semanticamente impossivel**: negrito nao gera ancora em markdown. **A ancora nasceu quebrada.**

Duas metades, e a segunda e a pior:

1. **Na escrita**, nada validava que o `#slug` gerado existe no alvo — o contrato exige `path` + `section` e **aceita qualquer string como `section`**.
2. **Na leitura**, o resolvedor acerta — mas **no rebuild seguinte**, potencialmente muitos commits depois de quem escreveu ter saido do contexto. *O erro e detectado longe de quem o cometeu, que e a distancia mais cara para um defeito percorrer.*

**E a reincidencia e a prova de que nao se resolve com atencao:** o autor que documentou este achado **caiu nele duas vezes no mesmo arquivo**, escrevendo `#d7-o3` para uma secao intitulada "D7-O3 — …". *Qualquer coisa que dependa de o autor lembrar ja falhou o teste.*

**Corolario:** se um label em negrito e citado como secao, **ele deveria ser um heading**. A citacao repetida e a evidencia de que aquele bloco e uma **unidade enderecavel** — promove-lo cura o conjunto de uma vez e melhora a navegabilidade do alvo.

Ver `_core/SECTION_EXTENSION_INVARIANT.md`.
