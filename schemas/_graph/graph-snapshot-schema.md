# Schema: Graph Snapshot do Brain

**Tipo:** Schema de saida estruturada (indice global derivado do Brain)
**Consumidores:** brain-map agent (projeta), wave-reviewer, spec-reviewer, gap-radar, impl-executor (le)
**Fase:** Transversal
**Localizacao:** `{project-slug}-brain/_graph/edges.yaml` + `{project-slug}-brain/_graph/index.yaml` — **projecoes read-only do `brain.db` (v1.34.0)**
**Fonte do grafo (v1.34.0):** `schemas/_graph/sqlite-schema.md` (o `brain.db`)
**Schema base de cada edge:** schemas/_graph/edge-schema.md

> **v1.34.0 — este schema descreve a PROJECAO.** O grafo passa a viver no `{brain}/_graph/brain.db` (SQLite, fonte derivada dos `.md`). O `edges.yaml`/`index.yaml` sao **projecoes read-only ENXUTAS** geradas do `.db` para diffabilidade no git e para os consumidores graph-first que ja leem os YAMLs. Os formatos abaixo permanecem validos (os consumidores nao mudam), porem: (a) o `edges.yaml` projetado nao carrega `raw_snippet`/`notes`/`stale_history` por edge (vivem so no `.db`); (b) `canonical_description` no `node_index` e opcional; (c) o `edges_by_type_index` rico deixa de ser materializado no YAML (vira query no `.db`). Ver `schemas/_graph/sqlite-schema.md`.

> **Convencao canonica de paths de branch (v1.7.0+):** todos os paths `branches/{slug}/`, `branches/{branch-slug}/` ou `branches/{branch_slug}/` referenciados neste schema (em paths de edge `source`/`target`, em `reverse_index` keys, em `cohesive_sets[].parts[]`, etc.) devem ser interpretados como `branches/{NNN}-{slug}/` no filesystem real (NNN = indice cronologico zero-padded). O `branch_slug` canonico (sem prefixo) permanece como identidade em chaves de mapa do grafo. Ver `_core/BRANCH_FOLDER_NAMING.md`.

---

## Forma do arquivo — stream de DOIS documentos (declarado em v1.142.0)

As duas projecoes (`edges.yaml`, `index.yaml`) sao emitidas como **stream YAML de dois documentos**, espelhando a convencao de frontmatter de todo o plugin:

```yaml
---
schema_version: "..."      # documento 1 — o CABECALHO
generator: "..."
---

edges:                     # documento 2 — o CORPO
  - id: "..."
```

**Consumidor externo: use `load_all`, nunca `load`.**

```python
import yaml
header, body = list(yaml.safe_load_all(open("_graph/edges.yaml")))
```

`yaml.safe_load()` carrega **um** documento e recusa o segundo com *"expected a single document in the stream"*. O arquivo **e YAML valido** — o que a chamada de documento unico nao suporta e a forma.

> **Por que isto esta declarado aqui, e nao era antes.** Entre a v1.120.0 e a v1.141.0 o proprio validador do gerador usava `safe_load` e emitia **dois falsos `generator_output_unparseable` em severidade `high` a cada rodada limpa** — sobre um arquivo perfeitamente valido. Um falso positivo permanente em `high` e a classe que treina o operador a ignorar `high`, e o descredito nao fica contido nele.
>
> A auditoria que trouxe o achado o descreveu como *"o motor emite YAML que o parser estrito do proprio motor recusa"*. A metade certa e que havia divergencia entre gerador e validador; a metade que a medicao corrigiu foi **de que lado estava o defeito**.

O validador passou a exigir o que o contrato afirma: **carrega, e tem exatamente dois documentos, ambos mapeamentos**. E `--apply` **bloqueia** quando a projecao nao passa — *gravar assim exportaria a falha para o consumidor mais distante, que e quem nao tem o parser tolerante do plugin*.


## Proposito

O Graph Snapshot materializa o grafo de informacao do Brain em arquivo unico, queryavel, derivado dos frontmatters e `anchor_refs[]` de todos os artefatos. Substitui navegacao artefato-por-artefato por leitura unica.

Snapshot e **derivado**, **idempotente** e **track-aware**. Editar manualmente e proibido — toda mudanca vem do brain-map.

---

## Schema versioning (v1.3.0+)

| Schema version | Introduzido em plugin | Mudancas |
|----------------|------------------------|----------|
| `1.0`          | v1.2.0 (P16 baseline)  | Inicial: edges, totals, generator metadata. |
| `1.1`          | v1.3.0                 | Adiciona `cohesive_set_calculated_id` em `cohesive_sets[]` (id calculado por brain-map), `external_edits_detected[]` em `index.yaml`, `cohesive_set_autofix[]` no run report, `cohesive_set_inconsistency[]` (renomeado de warning para diagnostic). Compatibilidade reversa: consumidores 1.0 ignoram campos 1.1 silenciosamente. |
| `1.2`          | v1.5.0                 | (1) Alinhamento `edges.yaml` e `index.yaml` no mesmo `schema_version` (antes `index.yaml` ficava em `1.0` enquanto `edges.yaml` em `1.1` — divergencia que confundia consumidores). (2) Adiciona `auto_fix_runs[]` em `index.yaml` apontando para logs em `_graph/history/auto-fix-{run_id}.yaml` (suporte ao novo modo `auto-fix` do brain-map). (3) Schema_version sempre derivado do plugin canonico — alinhamento automatico em rebuild. |
| `1.3`          | v1.34.0                | **Grafo migrado para SQLite (`brain.db`).** O `.db` (ver `schemas/_graph/sqlite-schema.md`) e a fonte derivada dos `.md`; `edges.yaml`/`index.yaml` viram projecoes read-only enxutas. (1) `edges.yaml` projetado sem `raw_snippet`/`notes`/`stale_history` por edge (tabelas `edge_audit`/`edge_stale_history` no `.db`). (2) `node_index.canonical_description` opcional (antes obrigatorio). (3) `edges_by_type_index` rico deixa de ser materializado no YAML — vira query no `.db`. (4) `index.yaml` ganha `briefing_graph_drift[]` (detector briefing↔grafo) — **projetado nunca materializado; a tabela `briefing_graph_drift` foi REMOVIDA em v1.63.0 por não ter produtor nem consumidor (schema honesto)**. (5) History migra de `_graph/history/*.yaml` para a tabela `snapshots` do `.db` (janela ilimitada). (6) Contadores (`totals`, `sdd_progress`) derivados. Compatibilidade: consumidores 1.2 leem a projecao enxuta sem quebrar (campos removidos eram de auditoria, nao lidos em runtime). |
| `1.4`          | v1.67.0                | **Split de `broken_cause` (SECTION-ANCHOR DRIFT).** A causa da quebra de edge deixa de ser o rótulo composto `artifact_or_section_not_found` e passa a distinguir `artifact_not_found` (arquivo `to` ausente) de `section_not_found` (arquivo existe, `#seção` não resolve — heading renomeado/fragmentado). (1) `brain.db` ganha a coluna `edges.broken_cause`; a view `v_brokenness` projeta `COALESCE(broken_cause,'artifact_not_found')`. (2) `index.yaml#brokenness_index.broken[].cause` e `broken_transitions[].cause` carregam o valor desmembrado. (3) `index.yaml` (via gate report) ganha `section_anchor_autofix[]` (propostas de cura determinística) — consumido pela categoria de auto-fix `broken_section_anchor_with_renamed_heading`. Compatibilidade reversa: consumidores 1.3 leem a projeção sem quebrar (a chave `cause` já existia; só o valor estreitou). |
| `1.17`         | v1.154.0               | **O que o motor descarta, projetado; o contrato inteiro; os segundos numeros.** (1) O contrato do `index.yaml` vai de **15 para 20 chaves**: entram `core_drift_summary`, `transversal_decision_index`, `surface_coverage_index`, `lens_coverage_index` (os quatro que o emissor JA produzia — a tupla publicada como contrato dizia 15 contra 19 emitidos, a classe da v1.140.0 dentro do proprio contrato) e `lens_portal_consultation_universe` (novo). (2) O header do `index.yaml` ganha `active_track` + `totals{edges_total, artifacts_indexed, edge_types_declared}` — quem le o index SOZINHO passa a distinguir "trunk, logo `shadowed_in_branch: []` e vazio por definicao" de "quebrou", e `orphan_artifacts` ganha denominador no MESMO arquivo (as duas superficies que o `EMPTY_EXTRACTION_INVARIANT` nomeia desde v1.98.0). (3) `core_index[]` ganha `immutable_run`, `applicability_status`, `inapplicable_areas_count`, `open_p0_count`, `decided_not_materialized_count` — todos computados ha releases e nunca projetados (o comentario do motor afirmava "entra no INDICE" desde v1.100.0; `inapplicable_areas_count` era **0 estrutural** ate as sub-chaves entrarem no vocabulario do extrator nesta release). (4) Emissores novos: `empirical[]` (morto por 96 releases), `evaluation_outline`/`mock_outline`/`devops_outline`/`content_profile`/`deployment_gate_policy` `.anchor_to[]` -> `empirical_anchor` (so alvos `core/`; slug nu tem canal proprio em `anchor_refs`). Compatibilidade: **aditivo** — consumidor 1.16 ignora as chaves novas; seeds do `/init` atualizados na mesma release (estavam em `1.6` desde v1.71.0, 45 releases atras do motor — a classe C14, no proprio par que o guarda-corpo do render deveria proteger). |
| `1.16`         | v1.121.0               | **`owner_phase` na metadata do achado devolvido.** `edge_finding_meta` ganha a coluna e a projecao a carrega em `edges.yaml#metadata.owner_phase`. O campo existia so em `suggested_actions[]` — um bloco que **nao vira aresta** —, entao a capacidade *premissas expiradas* (v1.93.0), construida exatamente para responder *"a fase-dona ja executou desde a devolucao?"*, **nao tinha como computar a resposta**: 3 leitores, 2 declaracoes de schema, ZERO emissores no motor, e 0 ocorrencias num projeto 21 versoes depois da introducao. O enum ganha `operator` e `external`, que **nao sao fases da pipeline**: sao donos que nenhuma lente e nenhuma fatia pode executar. Compatibilidade: **aditivo** — consumidor 1.15 ignora a chave nova; o `.db` e recriado pelo caminho de upgrade da v1.77.0. |
| `1.15`         | v1.120.0               | **Integridade do que o motor le e do que ele emite.** (1) `broken_cause` ganha **`target_block_undeclared`**: o alvo existe e **nao declara bloco nenhum** do tipo que a ancora endereca — distinto de `section_not_found` (o alvo declara blocos do tipo e o `#slug` especifico nao resolve). Estas arestas nao foram escritas por autor nenhum: o motor as SINTETIZA de `task.spec_anchors.*` e reportava a propria sintese, prescrevendo `auto-fix` de um heading renomeado que nunca existiu (medido: **105 de 108** quebras num projeto). (2) As duas projecoes ganham **`omitted_fields[]`** — o campo cortado da projecao **nao produz erro no consumidor, produz um numero plausivel**, e o numero erra sempre para MAIS porque ausencia e indistinguivel de nulo (medido: **109** contra a verdade **42**). (3) `meta` ganha **`artifact_integrity_high`**, **`artifact_integrity_classes`** e **`metadata_top_keys`** — as duas primeiras abrem o canal do Stop hook para a integridade de artefato (que o motor detectava e nao tinha como entregar); a terceira e a linha de base do guard do `metadata.yaml`, um lastro com oito escritores e nenhum leitor de integridade. Compatibilidade: **aditivo na projecao** — consumidor 1.14 ignora `omitted_fields[]` e a causa nova; o `.db` e recriado pelo caminho de upgrade da v1.77.0. |
| `1.10`         | v1.90.0                | **Canonizacao de Mao Dupla.** (1) `core_index[]` ganha **`maintained_by`** (`/skill | manual`) — o plugin aceitava tema criado a mao e canonizacao de qualquer topico, e nao oferecia a porta de MANUTENCAO: medido, **17% do indice** pertencia a temas que nenhum comando sabe reconciliar, e o numero prometia uma correcao inexistente. (2) Detector **`partial_canonization`** — tema `canonized` com artefatos `pointed_from_briefing: false`, que acontece **por default** toda vez que um tema canonizado cresce (o fluxo que o proprio plugin recomenda). (3) **`.coreignore`** exclui caminho do roster **e** da guarda de escrita do hook. Compatibilidade: aditivo na projecao; consumidor 1.9 ignora a chave nova. O `.db` e recriado pelo caminho de upgrade da v1.77.0. |
| `1.9`          | v1.89.0                | **Piso de Conteudo na severidade de drift.** `edge_empirical_meta` ganha `drift_floored_by_content`, e o `core_drift_index` passa a rebaixar a severidade a `info` quando a **secao ancorada do briefing nao mudou** desde o carimbo — sinal lido da aresta `empirical_anchor_reverse` (o `semantic_drift` da 1.8). Ate a 1.8 a severidade era **aritmetica pura de versao**: medido em experimento controlado, um bump MINOR levou o indice de 86 para 546 linhas movendo 529 de `medium` para `high` **sem um byte divergir**, e um bump PATCH moveu zero. A `drift_magnitude` NAO muda — a distancia de versao continua reportada; o que deixa de mentir e a severidade. Compatibilidade: **aditivo na projecao** (consumidor 1.8 ignora a chave nova); o que muda e o **comportamento** — a contagem de `high`/`medium` tende a CAIR muito. O `.db` e recriado pelo caminho de upgrade da v1.77.0. |
| `1.8`          | v1.84.0                | **Semantica de Status.** `stale` deixa de nascer de um unico lugar comparando **mtime** — um `touch` virava drift, e uma mudanca NA secao ancorada era indistinguivel de uma mudanca em qualquer outro canto do arquivo. (1) `edges.target_content_sha` (`.db`-only) guarda a linha de base do conteudo relevante — **composta** (`fatia:arquivo`) quando ha `target_section` — capturada quando o edge computa `valid` e **CARREGADA ADIANTE** enquanto ele esta stale/broken. (2) `stale_reason` ganha `content_changed` e `semantic_drift` (mais `phase2_reprocessing`, que precede as duas mas **nao** o touch) e passa a ser **projetado** no `edges.yaml`. (3) `edges.target_class` (`exists_unindexed`/`external`/`unverifiable`) — "fora do indice" deixa de ser sinonimo de "nao existe"; tambem projetado. (4) `*_transitions[]` de stale passam a carregar `cause` (a chave ja era emitida desde a 1.4; o motor so a preenchia em broken). (5) `v_brokenness` estende o CASE para stale. Compatibilidade: **aditivo na projecao** — consumidor 1.7 ignora as duas chaves novas; o que muda e o **comportamento** (`touch` deixa de produzir stale, entao a contagem de stale tende a CAIR). O `.db` e recriado pelo caminho de upgrade da v1.77.0; na primeira rodada nao ha linha de base, e a degradacao declarada e `content_changed`. |
| `1.7`          | v1.77.0                | **Identidade de aresta + canal de achado.** `target_section` entra no hash do `edge.id` (duas ancoras ao mesmo arquivo, uma com secao e uma sem, deixam de colidir), `finding_returned_to` entra no CHECK da tabela `edges` (era EdgeType em memoria e **derrubava o rebuild com `IntegrityError`**), e nasce o **caminho de upgrade de schema** (a DDL usa `CREATE TABLE IF NOT EXISTS`, entao coluna/tabela/CHECK novos eram no-op silencioso em `.db` existente — a evolucao de schema nao alcancava projeto nenhum). |
| `1.6`          | v1.71.0                | **Graph Integrity 360.** Quatro mudancas de contrato, todas fechando drift doc↔engine **a favor do que este schema ja prometia**. (1) **`track`/`branch_slug` de edges e nodes nao-`core:` passam a ser PATH-DERIVADOS** (do prefixo `branches/{NNN}-{slug}/` no path do artefato), nao mais carimbados com a track ativa do rebuild — o que fazia a mesma aresta oscilar entre `trunk` e `branch` conforme a track em que a rebuild rodava. (Os nodes `core:` ja eram anchor-derivados desde v1.69.0.) (2) **`node_index` de artefato de BRANCH ganha o sufixo `@{branch_slug}` no node_id** (`modeling:lens-01-domain@checkout`); o trunk permanece sem sufixo. Antes, o gemeo de branch colidia com o do trunk e era **silenciosamente sobrescrito** — o artefato da branch sumia do `node_index` e seus edges ficavam com `from_node_id`/`to_node_id` `None`. `node_index` e o unico indice afetado: anchors, `forward_index` e `reverse_index` sao **path-keyed** e permanecem identicos. Efeito colateral deterministico: **edge ids de artefato de branch re-hasham** uma vez (ver `edge-schema.md` Regra 4). (3) **`canonical_divergences_index` passa a ser EMITIDO** (era chave documentada sem produtor), sempre presente — `shadowed_in_branch: []` numa run de trunk — e entra no guard de chaves do contrato. (4) **`node_index["core:{id}"]` passa a emitir os 13 campos extras prometidos desde v1.8.0** (incluindo `pointed_from_anchors[]`), que ate v1.70.0 so existiam no `.db`. Compatibilidade: (1) e (4) sao aditivos/corretivos e transparentes para consumidor 1.5; (2) **quebra query por node_id literal de artefato de branch** — ver a gramatica de chave em `node_index` abaixo (a forma bare continua resolvendo trunk); (3) e puramente aditivo. Um projeto **trunk-only** produz snapshot semanticamente identico ao de 1.5. |
| `1.5`          | v1.69.0                | **Canonizacao track-aware (Canonize 360).** O `{repo-root}/core/` continua **GLOBAL e nao track-scoped** — o que se tornou track-aware e o **apontamento**. (1) Os nodes `core:` deixam de ser carimbados `track: trunk` incondicionalmente: `track`/`branch_slug` sao **derivados de `pointed_from_anchors[]`** (`derive_track_from_anchors` em `hooks/brain_rebuild.py`). (2) As entradas de `core_index[]` ganham `track`/`branch_slug` pela mesma derivacao. (3) As entradas de `core_drift_index[]` ganham `track`/`branch_slug` **derivados por-anchor** (cada edge sabe de qual anchor veio) e, num anchor de branch, `briefing_version_current` passa a ser a versao do **branch-briefing** (fallback: a do trunk). (4) `edges.metadata.{track,branch_slug}` dos `empirical_anchor`/`empirical_anchor_reverse` deixam de herdar a track ativa e passam a carregar a derivacao do proprio anchor. **Nenhum campo novo entra no header do artefato `core/`** — a dimensao de track e derivada do path. Compatibilidade reversa: puramente aditivo; consumidores 1.4 ignoram `track`/`branch_slug` nas duas listas, e um projeto **trunk-only** deriva exatamente os mesmos valores de antes (`trunk`/`null`). Normativo: `_core/ACTIVE_TRACK_RESOLUTION.md` §4.8.1. |

**Regra v1.5.0+ (alinhamento de schema_version entre edges.yaml e index.yaml):** ambos os arquivos DEVEM ter o mesmo valor de `schema_version`. Brain-map no rebuild aplica o canonico do plugin atual em ambos. Consumidores que detectam divergencia entre `edges.yaml.schema_version` e `index.yaml.schema_version` reportam `schema_version_mismatch` (severidade `critical`, bloqueante) e instruem `/brain-map rebuild` para realinhar. Snapshots pre-1.5.0 onde `index.yaml` aparece em `1.0` e `edges.yaml` em `1.1`: brain-map aplica bump implicito de `index.yaml` para `1.1` no primeiro rebuild pos-upgrade, (a transicao aparece no proprio `git log` do `index.yaml`, que e versionado — ver a nota v1.154.0 abaixo sobre `schema_version_history[]`).

**Detecao de bump:** brain-map em rebuild verifica `previous_snapshot.schema_version`. Se difere do corrente:
- Bump (current > previous): aceitavel — projeto migrou; o rebuild aplica o canonico do plugin e segue.

  > **`schema_version_history[]` NUNCA foi materializado (nota v1.154.0 — o que existe, nao o que foi prometido).** Este schema prometia, desde a v1.3.0, registrar cada transicao em `index.yaml#schema_version_history[]` com `{from, to, bumped_at, bumped_by_plugin_version}` — e o emissor nunca produziu a chave: quem a consultasse lia vazio para sempre, indistinguivel de "nunca houve bump". E a mesma classe do bloqueio-de-downgrade que a v1.71.0 corrigiu uma secao abaixo, na metade que aquela correcao nao alcancou. O rastro REAL de transicoes e o `git log` do proprio `index.yaml` (versionado e diffavel — cada rebuild pos-upgrade regrava o `schema_version`), e e para la que o consumidor deve olhar. A promessa esta removida em vez de implementada: um historico dentro de um arquivo que o rebuild REESCREVE INTEIRO exigiria carrega-lo do snapshot anterior a cada run — estado acumulativo num artefato declarado como projecao pura, contra o desenho.
- Downgrade (current < previous): **o snapshot anterior tem `schema_version` MAIOR que o do plugin instalado.**

> **Comportamento real do downgrade (v1.71.0+) — o que EXISTE, nao o que foi prometido.** De v1.3.0 ate v1.70.0 este schema prometia **bloquear o rebuild** nesse caso ("Snapshot anterior tem schema_version mais novo. Plugin foi rebaixado? Migracao reversa via `/migrate-project --rollback` necessaria antes de rebuild"). **Esse bloqueio nunca foi implementado** — o engine simplesmente sobrescrevia o snapshot mais novo com o schema mais antigo, em silencio. A v1.71.0 fecha a lacuna pelo lado honesto e **nao-destrutivo**: o rebuild passa a emitir um **warning em stderr** identificando as duas versoes e prossegue. A escolha de warning-em-vez-de-bloqueio e deliberada: o `.db` e os YAMLs sao **integralmente derivados dos `.md`**, entao um rebuild sob plugin mais antigo nao perde verdade — perde no maximo campos que so a versao mais nova materializa, recuperaveis por um rebuild sob o plugin correto. Bloquear o unico comando que reconstroi o grafo travaria o projeto sem ganho de seguranca. A recomendacao operacional continua sendo reinstalar a versao correta do plugin (ou rodar `/migrate-project --rollback`) antes de confiar no snapshot regravado.

**Compatibilidade:** consumidores leem `schema_version` no init e validam:
- Se `schema_version > {versao_canonica_do_consumidor}`: warning informativo "Snapshot mais novo do que esperado — campos extras serao ignorados. Atualize plugin para usar features novas."
- Se `schema_version < {versao_canonica_minima}`: bloquear, "Snapshot defasado. Rode `/brain-map rebuild` para regenerar com schema atual."

## Estrutura do `edges.yaml`

```yaml
---
schema_version: "1.10"
generator: brain-map
project_slug: "{project-slug}"
generated_at: "{ISO-8601}"
generated_by: brain-map | brain-map-skill | hook
generator_run_id: "{ulid-or-uuid}"  # id do run que gerou este snapshot
active_track:
  type: trunk | branch
  branch_slug: string | null
totals:
  edges_total: integer
  edges_by_type: object             # { source: N, consumer: N, domain_ref: N, ... }
  edges_by_status: object           # { valid: N, stale: N, broken: N }
  artifacts_indexed: integer        # numero de artefatos do Brain varridos
  trunk_only_edges: integer         # edges presentes so no trunk
  branch_only_edges: integer        # edges presentes so na branch ativa
  shadowed_edges: integer           # edges do trunk sombreados por edges da branch
previous_snapshot_ref: string | null  # path do snapshot anterior (para diff entre runs)
---

edges:
  - id: "edge-{stable-hash}"
    from: string
    to: string
    type: string
    source_section: string | null
    target_section: string | null
    bidirectional_pair: string | null
    created_at: "{ISO-8601}"
    last_verified_at: "{ISO-8601}"
    status: valid | broken | stale
    evidence:
      discovered_in: string
      discovery_kind: frontmatter | anchor_refs | inline_link | manual
      raw_snippet: string | null
    metadata:
      track: trunk | branch
      branch_slug: string | null
      notes: string | null
  # ... uma entrada por edge
```

---

## Estrutura do `index.yaml` (indices auxiliares)

`index.yaml` e um arquivo **derivado de edges.yaml** que materializa indices para queries comuns. Brain-map regenera junto com edges.yaml.

```yaml
---
schema_version: "1.10"   # alinhado com edges.yaml.schema_version (canonico do plugin: hooks/brain_rebuild.py#SCHEMA_VERSION)
project_slug: "{project-slug}"
generated_at: "{ISO-8601}"
generator_run_id: "{ulid-or-uuid}"
source_snapshot: "_graph/edges.yaml"
---

# Indice de nodes semanticos (v0.11.0+): mapeia node_id estavel para path corrente
# node_id = "{phase}:{frontmatter.id}" (formato canonico). Phase derivada do prefixo do path:
# briefing/, modeling/, gates/, sdd/, specs/, evolution/, roadmap/, operational/, reviews/.
# v1.8.0+: namespace adicional `core:{core_artifact_id}` para artefatos sob {repo-root}/core/.
# Permite ao grafo sobreviver a renomeacoes/movimentacoes de arquivos: o id semantico nao muda
# mesmo se o path mudar. Quando brain-map detecta path novo + node_id ja conhecido, atualiza
# current_path e adiciona path antigo a previous_paths[]. Edges sao reescritos para apontar
# o path corrente; edges referenciando previous_paths sao auto-migrados (com warning de "renamed").
#
# GRAMATICA DA CHAVE (v1.71.0+ — sufixo `@{branch_slug}` para artefato de BRANCH):
#   trunk   -> "{phase}:{frontmatter.id}"                     ex.: "modeling:lens-01-domain"
#   branch  -> "{phase}:{frontmatter.id}@{branch_slug}"       ex.: "modeling:lens-01-domain@checkout"
# O `branch_slug` do sufixo e o CANONICO (sem o prefixo cronologico `NNN-` da pasta —
# _core/BRANCH_FOLDER_NAMING.md). Motivo do sufixo: ate v1.70.0 o gemeo de branch e o do trunk
# disputavam a MESMA chave e o trunk vencia silenciosamente — o artefato da branch desaparecia
# do node_index e os edges dele ficavam com from_node_id/to_node_id `None`, tornando a modelagem
# da branch invisivel a toda consulta node-addressed. O sufixo torna os dois gemeos coexistentes.
#
# O QUE NAO MUDA: `pointed_from_anchors[]`, `forward_index` e `reverse_index` sao PATH-KEYED
# (a chave e o path do artefato, nao o node_id) e portanto sao INALTERADOS por essa gramatica.
# `cohesive_sets` (parent/parts) idem — paths. O unico indice afetado e o `node_index`.
# Consequencia deterministica no `edges.yaml`: os ids dos edges de artefato de branch
# RE-HASHAM uma vez (o node_id entra no hash) — resolvido por UM rebuild; ver
# `schemas/_graph/edge-schema.md` Regra 4. Ids de edges de trunk sao inalterados.
node_index:
  "modeling:lens-01-domain":
    current_path: "modeling/wave-2/lens-01-domain.md"
    previous_paths: []                  # v1.71.0+ ALINHADO AO ENGINE: lista PLANA de path strings (max 5, FIFO,
                                        # ord 0 = mais recente). Ate v1.70.0 este schema documentava objetos
                                        # {path, renamed_at_run_id, renamed_at} que o `index.yaml` NUNCA carregou —
                                        # esses tres campos existem, mas nas colunas da tabela `node_previous_paths`
                                        # do `.db` (schemas/_graph/sqlite-schema.md), consultaveis on-demand. A
                                        # PROJECAO sempre foi so a lista de paths. Doc cede ao engine: a forma plana
                                        # tem consumidores vivos (auto-migracao de ancora renomeada).
    track: trunk | branch
    branch_slug: string | null
    last_seen_run_id: "{ulid-or-uuid}"
    canonical_description: "Lente 01 — Dominio (DDD, bounded contexts, linguagem ubiqua)"   # v1.9.0+; OPCIONAL desde v1.34.0 — so materializada quando o path nao e auto-explicativo (ver cascata abaixo)

  # v1.71.0+ — o GEMEO DE BRANCH da lente acima: mesma `frontmatter.id`, chave distinta pelo
  # sufixo `@{branch_slug}`. Coexiste com o node de trunk em vez de sobrescreve-lo.
  "modeling:lens-01-domain@checkout":
    current_path: "modeling/branches/007-checkout/wave-2/lens-01-domain.md"
    previous_paths: []
    track: branch
    branch_slug: "checkout"             # canonico, SEM o prefixo `007-` da pasta
    last_seen_run_id: "{ulid-or-uuid}"

  "sdd:slice-spec-delivery-007":
    current_path: "sdd/specs/slice-spec-delivery-007.md"
    previous_paths:
      - "sdd/deliveries/delivery-007/slice-spec.md"   # v1.71.0+ — path string plano (ver nota acima)
    track: trunk
    branch_slug: null
    last_seen_run_id: "01HXYZ..."
    canonical_description: "Slice spec da delivery 007 — Checkout"   # v1.9.0+

  # v1.8.0+: nodes do namespace `core:` (artefatos sob {repo-root}/core/, fora do Brain)
  "core:cd-partner-discovery-engine-decisions-log":
    current_path: "core/partner-discovery/_engine-decisions-log.md"   # path relativo ao {repo-root}, NAO ao Brain
    previous_paths: []
    # v1.69.0+ (Canonize 360): track: trunk | branch, DERIVADO de pointed_from_anchors[].
    # O ARTEFATO core/ permanece GLOBAL e nao track-scoped (uma copia por tema, sem overlay
    # esparso de branch — §4.8 inalterado); o que se tornou track-aware e o APONTAMENTO.
    # Anchor com prefixo `briefing/branches/{NNN}-{slug}/` = anchor de BRANCH; o branch_slug
    # canonico e o slug SEM o prefixo numerico (_core/BRANCH_FOLDER_NAMING.md). Sem esse
    # prefixo = anchor de trunk. Regra do rollup: todos os anchors de branch do MESMO slug ->
    # (branch, slug); sem anchors, qualquer anchor de trunk, ou slugs MISTOS -> (trunk, null)
    # — trunk-dominante, pois o artefato e compartilhado. A dimensao de track e DERIVADA do
    # path, nunca um campo novo no header. Normativo: _core/ACTIVE_TRACK_RESOLUTION.md §4.8.1.
    track: trunk
    branch_slug: null
    last_seen_run_id: "01HXYZ..."
    # Campos extras especificos do namespace `core:` (v1.8.0+, lidos do header canonico — schemas/core/core-artifact-schema.md)
    #
    # >>> EMITIDOS A PARTIR DE v1.71.0+ <<<
    # Prometidos por este schema desde v1.8.0, os 13 campos abaixo viveram ate v1.70.0 APENAS no
    # `.db` (tabelas `node_core_meta` + `node_pointed_from_anchors`) — o `index.yaml` projetava so
    # o nucleo comum a todo node (current_path/previous_paths/track/branch_slug/last_seen_run_id/
    # canonical_description). Consumidores que os liam do `index.yaml` liam vazio; os que precisavam
    # deles tinham de abrir o `.db` por SQL ou reabrir o header do `core/` (custo de token que a
    # doutrina graph-first existe para eliminar). v1.71.0 promove os 13 a projecao de primeira classe.
    # O caso decisivo e `pointed_from_anchors[]`: sem ele, nenhum consumidor conseguia distinguir
    # anchor de trunk de anchor de branch a partir do snapshot — so via o rollup ja colapsado em
    # `track`/`branch_slug`, que e trunk-dominante em anchors mistos e portanto MASCARA exatamente o
    # estado que o guard `branch_canonization_desync` precisa ver (trunk+branch coexistindo apos um
    # merge). Ver `skills/plugin-coherence-check/SKILL.md` Categoria P.
    core_artifact_id: "cd-partner-discovery-engine-decisions-log"
    core_kind: "decisions_log"                                         # mockup | empirical_report | decisions_log | data_sample | freeform
    canonical_topic: "partner-discovery"
    created_at: "2026-05-26T19:34:00+00:00"
    last_updated_at: "2026-05-27T02:28:47+00:00"
    briefing_version_at_creation: "0.11.0"
    briefing_version_at_last_update: "0.12.0"
    pointed_from_briefing: true
    pointed_from_anchors:
      - "briefing/parts/04-monetization.md#partner-discovery-engine"
    incoming_anchors_count: 5                                          # via reverse_index — edges empirical_anchor incoming
    outgoing_anchors_count: 0                                          # core/ nao aponta para Brain explicitamente
    validation_errors: []                                              # populado se header invalido (header ausente, campo obrigatorio faltando, etc.)
    validation_warnings: []

# Indice forward: para cada artefato, lista de edges que SAEM dele
forward_index:
  "modeling/wave-2/lens-01-domain.md":
    - edge_id: "edge-..."
      to: "briefing/briefing.md"
      type: "source"
    - edge_id: "edge-..."
      to: "modeling/wave-2/lens-04-behavior.md"
      type: "consumer"

# Indice reverso: para cada artefato, lista de edges que CHEGAM nele
reverse_index:
  "modeling/wave-2/lens-01-domain.md":
    - edge_id: "edge-..."
      from: "modeling/wave-2/lens-04-behavior.md"
      type: "domain_ref"
    - edge_id: "edge-..."
      from: "sdd/deliveries/delivery-001/slice-spec.md"
      type: "domain_ref"

# Indice de quebras: edges em status broken/stale (projetado da view v_brokenness)
#
# v1.71.0+ — FORMA ALINHADA AO ENGINE. Ate v1.70.0 este bloco documentava um agrupamento
# `[{artifact, edges: [...]}]` com timestamps (`discovered_in`, `target_modified_at`,
# `spec_modified_at`) que o `index.yaml` nunca emitiu: a projecao sempre foi uma lista PLANA de
# `{edge_id, from, to, cause?}`, uma entrada por EDGE (nao por artefato), ordenada por `edge_id`.
# Doc cede ao engine — a forma plana tem consumidores vivos (spec-reviewer, wave-reviewer,
# impl-reviewer, gap-radar leem `brokenness_index.broken[]` direto). O `from` E o artefato de
# origem (a view expoe `from_path AS artifact`), entao o agrupamento por artefato continua
# derivavel pelo consumidor com um group-by; os timestamps ficam no `.db` (tabela `files.mtime`).
brokenness_index:
  broken:
    - edge_id: "edge-..."
      from: "modeling/wave-2/lens-04-behavior.md"
      to: "modeling/wave-2/lens-99-inexistente.md"
      cause: artifact_not_found   # v1.67.0+: artifact_not_found (arquivo ausente) | section_not_found (arquivo existe E DECLARA blocos do tipo, o #slug especifico nao resolve — SECTION-ANCHOR DRIFT) | target_block_undeclared (v1.120.0+: o arquivo existe e NAO declara bloco nenhum do tipo — cura diferente, ver edge-schema) | target_is_directory
  stale:
    - edge_id: "edge-..."
      from: "sdd/deliveries/delivery-001/slice-spec.md"
      to: "modeling/wave-2/lens-01-domain.md"
      # sem `cause` — a view so preenche a causa quando status=broken
# Vazio -> `broken: []` / `stale: []`.

# Indice por tipo: para cada EdgeType, conjunto de edges
edges_by_type:
  source: ["edge-id-1", "edge-id-2", ...]
  consumer: ["edge-id-3", ...]
  domain_ref: [...]
  # ...

# =====================================================================================
# [HISTORICO — REMOVIDO EM v1.34.0. Marcador explicito adicionado em v1.71.0+]
# `edges_by_type_index` (o bloco RICO com by_status/by_track/by_phase/last_changed_run_id/
# diff_hint) foi DE-MATERIALIZADO no YAML em v1.34.0, quando o grafo migrou para o `brain.db`:
# virou QUERY no `.db` (o brain-trend consulta as views `v_edges_by_type`/`snapshots` sob
# demanda). A tabela de versionamento acima (linha `1.3`) e o `sqlite-schema.md#contrato-de-
# projecao` sempre registraram a remocao; o corpo deste schema continuou descrevendo a spec rica
# SEM marcador, o que fazia consumidor novo implementar contra um bloco que nao existe no
# `index.yaml` ha 37 versoes. O que E emitido e o `edges_by_type` simples (mapa type -> lista de
# ids) documentado logo acima. A spec abaixo fica preservada como REFERENCIA da query
# equivalente no `.db` — nunca como contrato de leitura do `index.yaml`.
# =====================================================================================
edges_by_type_index:   # [NAO EMITIDO desde v1.34.0 — query no .db; ver marcador acima]
  source:
    count: integer                   # cardinalidade — atalho para sumarios
    by_status:
      valid: integer
      stale: integer
      broken: integer
    by_track:
      trunk: integer
      "branches/{slug}": integer     # mapa por branch-slug
    by_phase:
      modeling: integer              # quantos edges desta type apontam para fase modeling
      sdd: integer
      gates: integer
      # ...
    last_changed_run_id: string      # run_id em que algum edge desta type teve add/remove/status change
    diff_hint:                       # facilita brain-trend diff: o que mudou em relacao ao snapshot anterior
      added_edge_ids: ["edge-..."]   # edges desta type novos neste run
      removed_edge_ids: ["edge-..."] # edges desta type removidos neste run
      status_changed_edge_ids: ["edge-..."]  # edges desta type cujo status mudou
  # ...mesma estrutura para cada EdgeType
  invalidates:
    count: integer
    by_status: { ... }
    # ...

# Indice de orfaos: artefatos do Brain sem nenhum edge de entrada (potencialmente nao usados)
#
# v1.71.0+ — FORMA ALINHADA AO ENGINE: lista PLANA de path strings, ordenada por path. Ate
# v1.70.0 este bloco documentava objetos `{artifact, reason}`; a projecao (view `v_orphans`)
# sempre emitiu so o path. O `reason` era constante (`"no incoming edges"` — a propria definicao
# da view), entao nao carregava informacao: documentar um campo que so tem um valor possivel e
# ruido. Doc cede ao engine. `is_core = 0` no filtro: artefatos de `core/` nunca contam como
# orfaos (por construcao so entram no grafo quando ja apontados). Vazio -> `orphan_artifacts: []`.
orphan_artifacts:
  - "modeling/wave-3/lens-XX-experimento.md"

# Indice de conjuntos coesos (P19, v1.2.0+) — fragmentacao P17/P18
# Consumido por /brain-query cohesive {nome-base} e por revisores para detectar partial_substrate_read
cohesive_sets:
  "cs-{stable-hash}":
    parent: "modeling/wave-3/lens-22-systems.md"
    split_axis: applications | clients | phases | parts
    parts:
      - "modeling/wave-3/lens-22-systems/applications/backend.md"
      - "modeling/wave-3/lens-22-systems/applications/frontend.md"
      - "modeling/wave-3/lens-22-systems/applications/services.md"
    total_parts: 3
    detected_in_run_id: "01HXYZ..."
    last_seen_in_run_id: "01HXYZ..."
  # Fragmentacao recursiva: parte de um conjunto pode ser indice de outro
  "cs-{another-hash}":
    parent: "modeling/wave-3/lens-22-systems/applications/backend.md"
    split_axis: parts
    parts:
      - "modeling/wave-3/lens-22-systems/applications/backend/parts/auth.md"
      - "modeling/wave-3/lens-22-systems/applications/backend/parts/payments.md"
    total_parts: 2
    detected_in_run_id: "01HXYZ..."
    last_seen_in_run_id: "01HXYZ..."

# Indice de canonical_divergences — o que a branch ativa SOMBREIA do trunk
#
# v1.71.0+ — AGORA EMITIDO. De v0.7.0 ate v1.70.0 esta chave foi contrato documentado SEM
# PRODUTOR: o `brain-map` declarava materializa-la, os consumidores (wave-reviewer, spec-reviewer,
# /brain-query shadowed) declaravam le-la, e o `index.yaml` nunca a carregou. A v1.71.0 fecha o
# ciclo porque a pre-condicao passou a existir: com `metadata.track` PATH-DERIVADO (v1.71.0, ver
# `edge-schema.md` Regra 5) o sombreamento trunk↔branch e finalmente estavel entre runs — antes,
# com a track ativa carimbada em todo edge, um rebuild rodado no trunk zerava a marca de branch e
# um rodado na branch marcava ate edges puramente de trunk, de modo que qualquer divergencia
# calculada seria artefato da track do rebuild, nao do conteudo.
#
# CONTRATO: chave SEMPRE presente (entra no guard de chaves top-level do `_run_index_self_check`).
# Numa run com `active_track.type=trunk` nao ha branch a sombrear -> `shadowed_in_branch: []`.
# Numa run com `active_track.type=branch`, uma entrada por ARTEFATO cujo gemeo existe nas duas
# pistas: `trunk_edge_count`/`branch_edge_count` sao as cardinalidades de edges que SAEM de cada
# lado, e `diff.added`/`diff.removed` sao os edge_ids presentes so na branch / so no trunk.
canonical_divergences_index:
  shadowed_in_branch:
    - artifact: "modeling/wave-2/lens-01-domain.md"   # o path do artefato de TRUNK sombreado
      branch_artifact: "modeling/branches/001-checkout/wave-2/lens-01-domain.md"  # v1.71.0+ — o gemeo da branch
      branch_slug: "checkout"                          # v1.71.0+ — slug canonico (sem o prefixo NNN)
      trunk_edge_count: 5
      branch_edge_count: 7
      diff: { added: ["edge-..."], removed: ["edge-..."] }
# Vazio (ou run de trunk) -> `shadowed_in_branch: []`.
#
# v1.71.0+ — POR QUE `branch_artifact` e `branch_slug` sao emitidos alem da forma
# originalmente documentada: o header do `index.yaml` NAO carrega `active_track` (so o
# `edges.yaml` carrega), e o indice `NNN` da pasta vive apenas no `metadata.yaml`. Sem esses
# dois campos, um consumidor que le SO o `index.yaml` (o caso da maioria das lentes e dos
# revisores) nao consegue reconstruir QUAL branch sombreia nem ONDE esta o arquivo dela.
# Aditivo — nenhum consumidor da forma anterior quebra.

# Transicoes de status detectadas neste run vs run anterior (v0.7.0+)
# Conforme _core/ANCHOR_RESOLUTION_PROTOCOL.md Secao 14
# Delta — limpo a cada novo rebuild que altera algum status. Nao e log historico.
# v1.63.0 — AGORA EMITIDO: projetado da tabela `transitions` do .db (populada por
# upsert_all a partir de compute_transitions), com JOIN em edges para from/to.
# Consumido por spec-reviewer, wave-reviewer, impl-reviewer, impl-executor,
# gap-radar, brain-trend. VOLATIL (detected_at_run_id/previous_run_id per-run):
# fora da asserção de idempotência do --self-test.
# v1.71.0+ — FORMA ALINHADA AO ENGINE: os campos emitidos sao exatamente
# `{edge_id, from, to, transition, detected_at_run_id, previous_status, previous_run_id}`
# (+ `cause`, so em `broken_transitions`). Ate v1.70.0 este bloco documentava tambem
# `last_modified_to`/`last_modified_from` e um sub-bloco `metadata.{track, bidirectional_pair}`
# que a projecao nunca carregou — a tabela `transitions` do `.db` nao tem essas colunas. Nenhum
# dado se perde: os mtimes vivem em `files.mtime` e `track`/`bidirectional_pair` estao no proprio
# edge (`edges.yaml`), acessiveis por join via `edge_id`. Doc cede ao engine: os 6 agentes
# consumidores (spec-reviewer, wave-reviewer, impl-reviewer, impl-executor, gap-radar,
# brain-trend) ja leem a forma enxuta.
stale_transitions:
  - edge_id: "edge-a1b2c3d4e5f6"
    from: "sdd/deliveries/delivery-007/slice-spec.md"
    to: "modeling/wave-2/lens-04-behavior.md#cenario-checkout"
    transition: "valid -> stale"      # valid->stale | stale->broken | broken->stale
    detected_at_run_id: "01HXYZ..."
    previous_status: valid
    previous_run_id: "01HXYW..."
broken_transitions:
  - edge_id: "edge-fedcba654321"
    from: "sdd/deliveries/delivery-007/tasks/task-003.md"
    to: "modeling/wave-2/lens-04-behavior.md#cenario-renomeado"
    transition: "valid -> broken"     # valid->broken | stale->broken
    detected_at_run_id: "01HXYZ..."
    previous_status: valid | stale
    previous_run_id: "01HXYW..."
    cause: section_not_found | artifact_not_found | target_block_undeclared | target_is_directory
resolved_transitions:
  # transicoes que reverteram drift (informativo)
  - edge_id: "edge-..."
    transition: "stale -> valid"      # stale->valid | broken->valid | broken->stale
    detected_at_run_id: "01HXYZ..."

# v1.8.0+ — Core Drift Index (alimenta findings core_drift no /radar)
# v1.63.0 — AGORA EMITIDO, version-based. Projetado da view v_core_drift (edges
# `empirical_anchor` com drift_detected=1). Cada entrada carrega EXATAMENTE os
# campos da view (subconjunto DETERMINISTICO) + suggested_action. O drift e
# puramente por SemVer: drift_detected=1 sse briefing.version corrente >
# core_artifact.briefing_version_at_last_update (version-wise).
# v1.69.0+ (Canonize 360): cada entrada carrega `track`/`branch_slug` DERIVADOS
# POR-ANCHOR (o edge sabe exatamente de qual anchor de pointed_from_anchors[] veio —
# mais preciso que o rollup do node, que e trunk-dominante em anchors mistos). Num
# anchor de BRANCH, `briefing_version_current` e a versao do BRANCH-BRIEFING
# (`briefing/branches/{NNN}-{slug}/branch-briefing.md`), NAO a do trunk: um artefato
# ancorado em branch compara seu briefing_version_at_last_update contra a versao da
# propria branch. Fallback para a versao do trunk quando o branch-briefing nao e
# legivel (degradacao graciosa — nunca drift falso). Um mesmo core/{tema}/ pode
# emitir entradas de trunk E de branch simultaneamente (uma por anchor).
core_drift_index:
  - edge_id: "edge-..."
    from: "briefing/parts/04-monetization.md"
    from_section: "#partner-discovery-engine"
    to: "core/partner-discovery/_engine-decisions-log.md"
    to_node_id: "core:cd-partner-discovery-engine-decisions-log"
    track: trunk                                    # v1.69.0+ — derivado do anchor `from`
    branch_slug: null                               # v1.69.0+ — slug canonico (sem prefixo NNN) ou null
    briefing_version_current: "0.13.2"
    core_artifact_briefing_version_at_last_update: "0.12.0"
    drift_magnitude: "1 minor + 2 patches behind"   # TEXT, version-based
    drift_severity: "info | medium | high | critical"   # v1.89.0+: PISADA em `info` quando a secao
                                                        # ancorada do briefing nao mudou desde o carimbo
    drift_floored_by_content: 1 | null                  # v1.89.0+: marca que o piso de conteudo agiu
    suggested_action: "revisar se o briefing absorveu mudancas do core OU se o core precisa atualizar para {briefing_version_current}"
  # v1.69.0+ — a MESMA core/ ancorada tambem numa branch: compara contra a versao
  # do branch-briefing daquela branch (aqui 0.12.1), nao contra a do trunk (0.13.2).
  - edge_id: "edge-..."
    from: "briefing/branches/007-add-pix/branch-briefing.md"
    from_section: "#partner-discovery-engine"
    to: "core/partner-discovery/_engine-decisions-log.md"
    to_node_id: "core:cd-partner-discovery-engine-decisions-log"
    track: branch
    branch_slug: "add-pix"
    briefing_version_current: "0.12.1"              # versao do branch-briefing
    core_artifact_briefing_version_at_last_update: "0.12.0"
    drift_magnitude: "1 patch behind"
    drift_severity: "info"
    suggested_action: "revisar se o briefing absorveu mudancas do core OU se o core precisa atualizar para 0.12.1"
# Vazio -> `core_drift_index: []`. Degradacao graciosa (v1.63.0): header sem
# stamps / SemVer nao-parseavel / sem briefing.version -> sem entrada de drift
# (nunca excecao). Populado por edge_empirical_meta (so os forward
# empirical_anchor), node_core_meta e node_pointed_from_anchors, materializados
# do conjunto de core/**/*.md CANONIZADO (header pointed_from_briefing: true) —
# nodes core:{core_artifact_id} de primeira classe (nao-canonizados seguem
# referenced-only). Ver schemas/_graph/sqlite-schema.md (view v_core_drift).

# v1.64.0 — core_index: roster DETERMINISTICO de TODO core/**/*.md (canonizado +
# PRE-CANONICAL), enumeracao pura dos headers via build_core_index(repo_root).
# Fecha o furo em que a visao pre-canonical do project-structure-curator (idade +
# nudge de canonizacao) era consumidor sem produtor: o core_drift_index/node_index
# so materializam o CANONIZADO; este roster tambem lista o pre-canonical (o
# discover_canonized_core descartava os pointed_from_briefing: false). A idade em
# dias e o nudge (>14/>30) sao overlay de LEITURA do curator, NAO materializados
# (so created_at STAMPADO entra — o golden do fixture prova a idempotencia). O
# drift NAO se duplica aqui: fica no core_drift_index; o consumidor faz o join por
# path. Ordenado por path. Alimenta tambem radar/brain-query (roster completo).
# v1.69.0+ (Canonize 360): cada entrada ganha `track`/`branch_slug` pela MESMA
# derivacao do node `core:` (rollup de pointed_from_anchors[], trunk-dominante em
# anchors mistos). Pre-canonical (sem anchors) resolve para trunk/null. O artefato
# em si permanece GLOBAL — o roster nao vira pista paralela.
core_index:
  - path: "core/partner-discovery/_engine-decisions-log.md"
    canonical_topic: "partner-discovery"
    core_artifact_id: "cd-partner-discovery-engine-decisions-log"
    state: "canonized"                # canonized | pre_canonical
    created_at: "2026-05-26T19:34:00+00:00"
    pointed_from_anchors_count: 1
    track: trunk                      # v1.69.0+ — trunk | branch, derivado dos anchors
    branch_slug: null                 # v1.69.0+ — slug canonico (sem prefixo NNN) ou null
    archetype: null                   # A-M (opcional; null quando ausente)
    maintained_by: "/skill | manual"                    # v1.90.0+: QUEM reconcilia este tema.
                                                        # `manual` = nenhum comando o atualiza — o drift
                                                        # dele e real e irremediavel por comando.
    silence_canonization_alert: false
    canonization_alert_extended_until: null
    # v1.154.0 — os CINCO computados-e-nao-projetados. O motor os calculava
    # por artefato ha releases e a emissao nunca aconteceu — o comentario de
    # `build_core_index` afirmava "entra no INDICE" (v1.100.0) e os leitores
    # prometidos (`/status`, `gap-radar`, `impl-reviewer`) seguiam sem rota.
    immutable_run: false                # rodada datada imutavel (v1.95.0)
    applicability_status: null          # fully_applicable | partially_applicable | null
    inapplicable_areas_count: 0         # era 0 ESTRUTURAL ate v1.154.0 (sub-chaves
                                        #   `area`/`reason`/`revisit_when` fora do
                                        #   vocabulario do extrator)
    open_p0_count: 0                    # medidas foresight P0 em `open` (v1.94.0)
    decided_not_materialized_count: 0   # decidido != construido (v1.123.0)
  - path: "core/pricing-experiments/notes.md"
    canonical_topic: "pricing-experiments"
    core_artifact_id: "cd-pricing-experiments-notes"
    state: "pre_canonical"
    created_at: "2026-05-20T10:00:00+00:00"
    pointed_from_anchors_count: 0
    track: trunk                      # sem anchors -> trunk/null
    branch_slug: null
    archetype: "L"
    silence_canonization_alert: false   # header silence_canonization_alert
    canonization_alert_extended_until: null  # data de extensao do nudge (>agora=ativo)
# Vazio -> `core_index: []`. Degradacao graciosa: header sem created_at/archetype
# -> campo null, nunca excecao. silence_canonization_alert + o extended_until sao
# campos stampados (materializados); a comparacao do extended_until com "agora" e
# a idade em dias sao overlay de LEITURA do curator (nao materializados).

# v1.141.0 — transversal_decision_index: as TRES contagens da decisao que vale
# para um TIPO de fatia. DERIVADO das duas pontas, e de blocos DIFERENTES:
#   declared — `transversal_decisions[]` das lentes (schema §2.6)
#   cited    — `transversal_bindings.lens_decisions.axis_ids` das specs
#   waived   — a dispensa registrada com razao
#   uncited  — os axis_id declarados e nao citados, NOMEADOS (nunca so contados)
#
# O denominador e o conjunto que a LENTE declarou transversal — **nunca o
# catalogo de 1.546 eixos**. Um detector sobre o catalogo inteiro dispararia em
# quase todo o corpus, e um contra-cheque que dispara em 92% do corpus nao e
# contra-cheque: e ruido, e ensina o operador a ignora-lo.
#
# E ele NAO bloqueia. A auditoria que originou a medicao provou que **ID ausente
# != decisao perdida**: de 12 casos amostrados, 6 tinham a substancia presente e
# so o identificador ausente. Bloquear sobre um numero que mistura duas
# populacoes com curas opostas seria repetir o defeito que ele mede.
transversal_decision_index:
  declared: integer
  cited: integer
  waived: integer
  uncited: [string]        # axis_id — nomeados

# v1.144.0 — surface_coverage_index: quantas TELAS tem dono.
#
# O plugin sabia perguntar "esta fatia liftou o que devia?" — por fatia — e nao
# sabia perguntar "o produto tem N telas e o recorte produziu M fatias; quantas
# telas nenhuma fatia reivindicou?" — pelo corpus. Medido num corpus de 26
# fatias: 16 de 19 fatias que construiram tela nao ancoraram lente de
# superficie nenhuma, e 80% dos arquivos de tela de producao vieram delas.
#
# O DENOMINADOR e declarado, nunca inferido, em duas rotas nesta ordem:
#   1. `core/wireframes/` CANONIZADO — o inventario human-gated de paginas (o
#      `wireframe-extractor` faz gate na LISTA antes do detalhamento). Da
#      denominador E numerador: a aresta de `frontend_profile.anchor_to[]`
#      (v1.144.0) diz quem reivindicou cada pagina. Inventario nao-canonizado
#      NAO e denominador — nao passou pelo gate, logo nao afirma nada sobre o
#      produto.
#   2. `lens-31#surfaces_catalog[]` — obrigatoriamente nao-vazio (regra 4 do
#      lens-31-schema), presente sem canonizacao nenhuma. Da o denominador em
#      ROTAS; o numerador fica `null`, porque `frontend_profile.anchor_to[]`
#      endereca DOCUMENTO e nao rota.
#
# Sem nenhuma das duas, `universe_source: null` — o indice diz "nao medi", e
# NUNCA reporta zero. Um zero de instrumento e indistinguivel de um zero de
# saude (PRODUCER_BEFORE_CONSUMER_INVARIANT; sweep_zero_without_crosscheck).
#
# NAO bloqueia: e medicao de corpus. O gate por fatia e o
# `surface_lens_unanchored` (`high`, spec-reviewer §5.11.2).
surface_coverage_index:
  universe_source: core_wireframes | lens_31_surfaces | null
  universe_size: integer            # paginas (rota 1) ou rotas (rota 2); 0 quando source e null
  claimed: integer | null           # null = numerador nao mensuravel por esta rota
  unclaimed: [string]               # page_id das paginas sem dono — NOMEADAS, nunca so contadas
  slices_surface_unanchored: [string]  # specs com frontend_required: true e ZERO ancora de superficie
  slices_frontend_required: integer
  slices_frontend_undeclared: integer  # specs de fatia que OMITIRAM o campo (nem true nem false)

# v1.65.0 — lens_portal_consultation_index: mapa DETERMINÍSTICO por lente das duas
# consultas de portal. Projetado dos edges `consults_canonical` cujo
# `consultation_kind` é `lens_portal_taxonomy` ou `lens_portal_axis_cross` (via
# `edge_consults_meta`). A chave é o path da lente (o `from` do edge); os campos:
# `taxonomy`/`axis_cross` (bool — cada consulta de portal presente), `outcome`
# (`modeled` | `deferred` | `discarded`) e `complete` (= `taxonomy` AND
# `axis_cross`). `complete: false` significa que a lente NÃO consultou ambos os
# artefatos de portal (`taxonomy.md` + `axis-cross.md`). Propósito: torna as
# checagens 5.11.1/2/3 do `wave-reviewer` DETERMINÍSTICAS (contagem de engine, não
# cross-referência de edges pelo LLM), como `dependency_cycles`. Ordenado por path.
lens_portal_consultation_index:
  modeling/wave-2/lens-01-domain.md:
    taxonomy: true
    axis_cross: true
    outcome: modeled
    complete: true
# Vazio -> `lens_portal_consultation_index: {}`.

# v1.154.0 — lens_portal_consultation_universe: o SEGUNDO NUMERO do indice
# acima. O `EMPTY_EXTRACTION_INVARIANT` (v1.98.0) nomeia esta superficie desde
# que existe: um projeto com 32 lentes consultantes e um projeto onde o extrator
# de `consults_canonical` quebrou produziam `{}` IDENTICO. O denominador e o
# roster de lentes do MOTOR (`LENS_ROSTER`) — um total declarado
# independentemente, nunca o proprio conjunto contado.
lens_portal_consultation_universe:
  lens_roster_size: 32                  # len(LENS_ROSTER) do motor
  lenses_consulting: 1                  # len() do mapa acima

# v1.63.0 — Dependency Cycles (ciclos determinsticos no subgrafo depends_on)
# Detectados por DFS stdlib ORDENADA (detect_dependency_cycles). Cada ciclo e
# uma lista ordenada de paths (rotacionada para comecar no menor path). Vazio ->
# `dependency_cycles: []`. GATE: ciclo = erro de plano — bloqueia o rebuild
# independentemente do diff (`check`/`rebuild` sem `--apply` saem 2 quando ha ciclo).
dependency_cycles:
  - - "sdd/tasks/task-a.md"
    - "sdd/tasks/task-b.md"
```

> **Severidade version-based (v1.63.0 — o que o grafo MATERIALIZA):** `info` (1 patch atras), `medium` (1 minor atras), `high` (2+ minor atras), `critical` (1 major atras). Thresholds customizaveis por **eixo de versao** em `{slug}-brain/metadata.yaml#core_drift_thresholds` (ver `schemas/project/metadata-schema.md`); defaults em `_core/CORE_FOLDER_PROTOCOL.md#thresholds-de-drift-defaults-canonicos`. **`drift_magnitude_days` e a severidade-por-tempo (eixo de dias / `max(versao, tempo)`) NAO sao materializados** — sao **overlay de leitura do consumidor** (a view `v_core_drift` ja os exclui). Consumidores que queiram escalar por tempo derivam `drift_magnitude_days` de `node_core_meta.last_updated_at` (no `.db`) na leitura.

> **Canonizacao track-aware (v1.69.0+, Canonize 360) — o que o grafo materializa.** O `{repo-root}/core/` permanece **GLOBAL e nao track-scoped**: uma unica copia por tema, comum a trunk e a todas as branches, sem overlay esparso de branch. O que se tornou track-aware e o **APONTAMENTO**. Consequencias no snapshot: (a) `node_index["core:{id}"].track`/`.branch_slug` sao **derivados de `pointed_from_anchors[]`**, nao mais carimbados `trunk` incondicionalmente; (b) `core_index[]` carrega a mesma derivacao (rollup trunk-dominante); (c) `core_drift_index[]` carrega a derivacao **por-anchor** e compara um artefato ancorado em branch contra a versao do **branch-briefing** daquela branch (fallback: a do trunk); (d) `edges.metadata.{track,branch_slug}` dos `empirical_anchor`/`empirical_anchor_reverse` vem do anchor de origem, nao da track ativa do rebuild. Um mesmo `core/{tema}/` pode carregar anchors de trunk e de branch simultaneamente. **Nada disso adiciona campo ao header do artefato `core/`** — a dimensao de track e derivada do path do anchor. Fonte normativa: `_core/ACTIVE_TRACK_RESOLUTION.md` §4.8.1 (registro no `branch-manifest.md#impact.transversal_reruns[]`, promocao human-gated no merge, reversao no abandono, guard `branch_canonization_desync`).

> **Graph Integrity 360 (v1.71.0+) — a track do grafo passa a ser funcao do PATH.** Ate v1.70.0 o `brain-map` carimbava a **track ativa do rebuild** em `metadata.track`/`metadata.branch_slug` de todo edge e node nao-`core:` que tocasse naquele run. O efeito pratico era que a dimensao de track do grafo descrevia **a sessao**, nao **o conteudo**: rodar `/brain-map rebuild` no trunk zerava a marca de branch dos edges da branch; rodar dentro da branch marcava `track: branch` ate em arestas entre dois artefatos do trunk. Nada que dependesse dessa dimensao podia funcionar — nem o skip rule "edges com `metadata.track=branch` quando `active_track.type=trunk`: pular" do `brain-map`, nem o `canonical_divergences_index`, nem qualquer distincao entre drift ancorado em trunk e em branch nos radares. A v1.71.0 substitui o carimbo por **derivacao do path**: `branches/{NNN}-{slug}/` no path do artefato de origem ⇒ `(branch, slug-canonico)`; qualquer outro path ⇒ `(trunk, null)`. Os `core:` ja eram anchor-derivados desde v1.69.0 e permanecem como estao. **Onde doc e engine divergiam, quem cedeu foi o engine** — a derivacao por path e o que este schema e o `edge-schema.md` sempre descreveram. Consequencia direta em `node_index`: o gemeo de branch ganha a chave `@{branch_slug}` (ver a gramatica de chave acima) e para de ser sobrescrito pelo trunk; os edges de branch **re-hasham uma vez** por causa disso (deterministico, resolvido por UM rebuild).

> **Politica:** core_drift e **alerta, nao bloqueio**. Edges com drift continuam `status: valid` (campo `status` do edge nao escala). `core_drift_index[]` alimenta finding `core_drift` no `briefing-radar` (passo 4.5) e no `gap-radar` (`core_drift_gaps`). Edges com drift recebem campos extras em `metadata.drift_detected`, `metadata.drift_magnitude`, `metadata.drift_severity` (ver `schemas/_graph/edge-schema.md#regras-especificas-de-empirical_anchor-v180`).

### Campo `canonical_description` no `node_index` (v1.9.0+)

Descricao enxuta de uma linha por artefato, populada pelo `brain-map` durante o rebuild. **Consumida pelo `project-structure-curator`** para renderizar a "Estrutura do Projeto" do `{repo-root}/AGENTS.md` (CLAUDE.md symlink) sem precisar reabrir arquivos individuais — token-efficient (curator opera read-from-snapshot-only).

**Cascata canonica de extracao (brain-map):**

1. **Frontmatter `description:`** do artefato (se existe) — fonte preferencial; operador pode controlar manualmente
2. **Frontmatter `discriminator:`** (P19 fragments) — para parts de cohesive sets
3. **Frontmatter `summary:`** se existir
4. **Primeiro `# H1` do conteudo** (apos frontmatter)
5. **`core_artifact_id` traduzido** (artefatos `core/`) — formato "Tema: {topic} — {kind}"
6. **Fallback canonico por path:**
   - `modeling/wave-N/lens-NN-{nome}.md` -> lookup em `_core/MODELING_PORTAL/core/lens-NN-{slug}/taxonomy.md` campo `lens_name` (fonte canonica v1.13.0+). Fallback historico: `_core/MODELING_FRAMEWORK.md` ("Lente NN — {Nome Humano}") — deprecated em v1.13.0.
   - `gates/architecture/adr-NNN-{nome}.md` -> "ADR-NNN — {Nome}"
   - `sdd/deliveries/{slug}/slice-spec.md` -> "Slice spec — {slug}"
   - Outros -> path-anchor sem extensao

**Tamanho recomendado:** ate 120 caracteres. Acima disso, truncar com `...` no display do curator.

**Idempotencia:** mesmo artefato em estado inalterado produz mesma `canonical_description` em runs consecutivos. Mudanca de descricao = sinal de edicao do artefato origem.

---

## Regras de Validacao

1. **edges.yaml e index.yaml sao gerados juntos.** Index sempre referencia o `generator_run_id` do snapshot que o originou. Diff entre `generator_run_id` no edges.yaml e no index.yaml = stale, brain-map deve regenerar.
2. **Idempotencia.** Re-rodar brain-map em estado inalterado do Brain produz arquivos byte-identicos (modulo `generated_at` e `generator_run_id`). Diferenca de conteudo entre runs = sinal de mudanca real, log explicito no relatorio.
3. **Track-aware.** `active_track` no header reflete a track ativa quando o snapshot foi gerado. Snapshot regenerado apos `/track <branch>` deve ter o novo `active_track`.
4. **previous_snapshot_ref.** Quando ha snapshot anterior na pasta `_graph/history/`, o novo snapshot referencia para auditoria. brain-map mantem ate `N=10` snapshots historicos por default.
5. **Edge ids globais e estaveis.** Mesmo `(from, to, type, source_section)` produz mesmo `id` independente de quando o snapshot foi gerado. Permite diff util entre snapshots.
6. **Sem editar manualmente.** Edits diretos em edges.yaml ou index.yaml sao sobrescritos no proximo run. Edges manuais (ex: `depends_on` em ADR) entram pelo frontmatter do artefato origem com `manual_edges:` (ver "Manual Edges" abaixo).

---

## Manual Edges (frontmatter `manual_edges:`)

Quando um agente precisa declarar edge que nao deriva de `sources[]`/`consumers[]`/`anchor_refs[]` (ex: ADR que declara `invalidates` outra ADR, lente que declara `depends_on` outra lente), o frontmatter do artefato origem ganha bloco opcional:

```yaml
manual_edges:
  - to: "gates/architecture/adr-001-monolito-modular.md"
    type: invalidates
    rationale: "branch decide microservicos por requisito de escalabilidade isolada"
    target_section: null
```

Brain-map varre `manual_edges:` ao construir edges.yaml e adiciona com `discovery_kind: manual`. Esses edges sobrevivem entre runs porque brain-map os re-extrai de cada artefato.

---

## Localizacao no Brain (Active Track)

```
{slug}-brain/
├── _graph/
│   ├── edges.yaml                    # snapshot principal, atualizado a cada run do brain-map
│   ├── index.yaml                    # indices auxiliares derivados
│   └── history/
│       ├── edges-{generator_run_id}.yaml   # snapshots historicos (N ultimos)
│       └── ...
├── briefing/
├── modeling/
└── ...
```

Em modo `active_track.type=branch`, brain-map ainda escreve em `_graph/` global do Brain (nao cria `_graph/branches/{slug}/`). **v1.71.0+:** a marca `metadata.track=branch` / `metadata.branch_slug=...` **nao depende da track em que a rebuild rodou** — e derivada do path do artefato de origem de cada edge (`branches/{NNN}-{slug}/`). Por isso um unico snapshot representa trunk + TODAS as branches materializadas com sombreamento correto e **estavel entre runs**, e nao apenas a branch que por acaso estava ativa. Ate v1.70.0 a marca era o carimbo da track ativa, e o sombreamento so era observavel na run em que a branch estava ativa.

---

## Novidades da projecao (v1.95.0+)

### `core_drift_index[].drift_class: drift_by_design`

`immutable_run: true` era **obrigatorio em seis schemas** de rodada datada e tinha **zero leitores** no motor. O indice tratava a rodada como qualquer artefato e imprimia *"revisar se o briefing absorveu mudancas do core OU se o core precisa atualizar"* — **duas saidas que nao existem**: o artefato nao pode ser reescrito (a imutabilidade e o que o formato existe para preservar) e o briefing ja absorveu o conteudo quando a rodada aconteceu. `refresh` numa rodada datada cria rodada NOVA; nao carimba a antiga.

Medido: das 692 linhas que o piso de conteudo (v1.89.0) reduziu a 22, **as 22 eram exatamente as que nenhuma rodada futura poderia reduzir** — `7 minor behind`, `4 minor behind`, monotonicas para sempre. E o agravante: 16 delas cobravam uma rodada **ja superada** pelo mecanismo que o proprio protocolo prescreve (rodada nova, materializada horas antes). *"Cobranca impossivel" se reconhece como ruido; "cobranca de trabalho ja feito" convida a refaze-lo.*

A linha permanece no indice — a distancia de versao e um fato — e a `suggested_action` passa a dizer a verdade: reconferir e o ato de **abrir uma rodada nova**, nunca de recarimbar esta.

### `frontmatter_warnings[].severity`

A lista era plana, com o tipo concatenado dentro da string e **nenhum campo de gravidade**: defeito estrutural e aviso informativo chegavam com o mesmo peso, sem ordenacao e sem filtro. Medido numa rodada real: 20 avisos de tres classes radicalmente diferentes — `cohesive_set_malformed` (leitura parcial **silenciosa** de conjunto coeso) misturado a 15 avisos de teto.

O relato de campo e a prova do custo: *"o detector de banner malformado disparou em 21 arquivos, ao longo de sete ondas, e eu nunca agi — porque ele chegava misturado a 13 avisos informativos, todos com o mesmo peso visual."* **Um aviso que nao se distingue de ruido e um aviso que nao existe.**

`severity` e `high | medium | low | info`, sai da tabela canonica `WARNING_SEVERITY` (`hooks/brain_rebuild.py`) e a lista vem **ordenada por gravidade**. Classe desconhecida degrada para `medium` — nunca some, e nunca e promovida sem declaracao.

## Ordem de Geracao (algoritmo do brain-map)

1. Resolver `active_track`.
2. Glob de todos os .md em `{brain}/` (exceto `_graph/` e `operational/logs/`).
3. Para cada arquivo:
   - Parsear frontmatter (`sources`, `consumers`, `anchor_refs`, `manual_edges`).
   - Para cada referencia encontrada, criar edge candidato.
   - Para `anchor_refs` tipados, criar edges com `type` correspondente (domain_ref, behavior_ref, etc.).
   - Para `sources` em frontmatter, criar edge `type: source` + edge reverso `type: consumer`.
4. Computar id estavel via hash de `"{from}|{to}|{type}|{source_section}"`.
5. Para cada edge candidato, validar status (valid/stale/broken) seguindo regras do edge-schema.
6. De-duplicar (mesmo id = mesmo edge); preservar `created_at` do snapshot anterior se existir.
7. Atualizar `last_verified_at` para todos os edges encontrados neste run.
8. Computar `bidirectional_pair` para edges com reverso natural.
9. Materializar edges.yaml.
10. Derivar index.yaml a partir de edges.yaml.
11. Mover snapshot anterior para `_graph/history/`.
12. Escrever edges.yaml + index.yaml novos.

Toda execucao: O(N artefatos + M edges); brain-map roda em segundos para Brain de tamanho realista (centenas a milhares de artefatos).
