# Schema: Saida Generica de Lente

**Tipo:** Schema de saida estruturada (base para todos os 31 schemas per-lens)
**Consumidores:** Todos os agentes de lente (wave-0 a wave-8)
**Fase:** Modeling
**Catalogo canonico de EdgeType:** `schemas/_graph/edge-schema.md` (Secao "Catalogo de Tipos") — fonte unica para todos os valores aceitos em `manual_edges[].type`. Inventar tipo fora do catalogo e rejeitado pelo brain-map (`unknown_edge_type`).

---

## Estrutura Base (comum a todas as lentes)

```yaml
---
id: "lens-{NN}-{nome}"
lens_number: integer              # 1 a 31
lens_name: string                 # nome da lente em ingles
wave: integer                     # 0 a 8
phase: 1 | 2                     # fase 1 (agnostica) ou fase 2 (pos-Stack Gate)
schema_version: "1.0"
project_slug: "{project-slug}"
bounded_contexts_touched: string[]  # BCs tocados por esta modelagem
last_updated: "{ISO-8601}"

# Fragmentacao coesa (P17 + P19) — declaracao de status do substrato
substrate_status: full | cohesive_index | cohesive_fragment
# - full: substrato monolitico em arquivo unico (lente cabe em <20k tokens, sem particao P18)
# - cohesive_index: arquivo-indice de conjunto coeso (declara split_axis + parts[])
# - cohesive_fragment: parte de conjunto coeso (declara parent + must_read_together_with[])

# Quando substrate_status: cohesive_index
split_axis: clients | applications | phases | parts | null
parts:                            # null quando substrate_status != cohesive_index
  - discriminator: string         # ex.: backend, frontend, web, mobile, phase-1, phase-2
    path: string                  # path relativo ao root do Brain
total_parts: integer              # null quando substrate_status != cohesive_index

# Quando substrate_status: cohesive_fragment
parent: string                    # null quando substrate_status != cohesive_fragment
discriminator: string             # null quando substrate_status != cohesive_fragment
must_read_together_with:          # null quando substrate_status != cohesive_fragment
  - string                        # paths das partes irmas (NAO inclui o parent)
reading_contract: fragment_of_cohesive_set  # literal fixo quando cohesive_fragment
cohesive_set_id: string           # opcional, computado pelo brain-map

sources:                          # alimenta edges do tipo derived_from no grafo
  - path: string                  # path relativo ao Brain root (formato ancora)
    type: briefing | lens | gate_adr | constraint | dag
    description: string           # o que foi extraido desta fonte

consumers:                        # back-filled pelo brain-map — nao preencher manualmente
  - path: string                  # path relativo ao Brain root
    type: lens | gate | sdd | spec
    description: string           # como este artefato alimenta o consumidor

manual_edges: []                  # edges declaradas explicitamente fora de sources/cross_references
# Cada manual_edge:
#   - to: string                  # path relativo ao Brain root (com #section opcional)
#     type: <EdgeType do catalogo canonico — schemas/_graph/edge-schema.md, Secao "Catalogo de Tipos">
#     rationale: string
#     target_section: string | null

# Evidence (P16 — graph-first universal, v1.2.0+)
# Materializa o run_id do snapshot do grafo consultado durante a producao desta lente.
# Permite ao revisor auditar leitura parcial (P19) e detectar producao sobre snapshot stale.
evidence:
  graph_snapshot:
    run_id: string                # run_id de _graph/index.yaml consultado (ULID|UUID)
    consulted_at: string          # ISO-8601 do momento da consulta
    stale_at_read: boolean        # true se /brain-map check reportou diff e usuario optou prosseguir
---
```

> **Nota sobre o grafo.** Esta lente alimenta o `_graph/edges.yaml` (catalogo canonico em `schemas/_graph/edge-schema.md`) via:
> - `sources[]` → edges tipo **`source`** (e seu reverso natural **`consumer`** back-fillado no artefato-alvo). Briefing, ondas anteriores, gates, DAG sao casos comuns.
> - `cross_references.feeds_into[]` → edges tipo **`source`** do alvo apontando para esta lente (alvo recebe back-fill em `consumers`). Equivalente semantico de "esta lente alimenta o alvo".
> - `cross_references.depends_on[]` → edges tipo **`depends_on`** (semantico, 1-via, sem reverso).
> - `cross_references.tensions_with[]` → edges tipo **`depends_on`** com `metadata.notes` registrando a tensao e a resolucao (campos `relationship_kind`/`tension_resolution` nao fazem parte do schema de edge — usar `metadata.notes`).
> - `manual_edges[]` → relacoes nao derivaveis das anteriores (`invalidates`, `supersedes`, `derived_from`, `covers`, `tested_by`, `domain_ref`, `behavior_ref`, etc.). Tipos validos seguem o catalogo canonico (`schemas/_graph/edge-schema.md` — Catalogo de Tipos). Tipo fora do catalogo e rejeitado pelo brain-map (`unknown_edge_type`).
> - `consumers[]` e back-filled pelo `brain-map` — nunca preencher manualmente.

## Corpo da Modelagem

### 1. Resumo Executivo

```yaml
executive_summary:
  pertinence_assessment: string   # por que esta lente e pertinente ao projeto
  activated_axes: string[]        # eixos de decisao ativados (subset dos eixos da lente)
  skipped_axes: string[]          # eixos nao pertinentes ao projeto + justificativa
  key_decisions: string[]         # decisoes principais tomadas nesta lente
```

### 2. Eixos de Decisao (dinamico por lente)

```yaml
decision_axes:
  - axis_id: string               # identificador do eixo
    axis_name: string             # nome do eixo (conforme _core/DECISION_AXES_BY_LENS.md — v1.13.0+ sincronizado com _core/MODELING_PORTAL/core/lens-NN-{slug}/axis-cross.md; legado MODELING_FRAMEWORK.md deprecated em v1.13.0)
    pertinent: boolean            # se e pertinente ao projeto
    pertinence_rationale: string | null  # por que sim ou por que nao
    chosen_option: string | null  # opcao escolhida (quando pertinente)
    options_considered:
      - option: string            # nome da opcao
        description: string       # descricao breve
        trade_offs: string        # trade-offs
        rejected_reason: string | null  # por que foi rejeitada (se foi)
    rationale: string | null      # racional da escolha
    dependencies: string[]        # dependencias com outros eixos/lentes
    constraints_applied: string[] # restricoes que influenciaram
```

### 2.6 Decisoes TRANSVERSAIS — a decisao que vale para um TIPO (v1.140.0+)

> **Por que esta secao existe.** `decision_axes[]` acima e a decisao **intra-lente**: ela vale para
> o que esta lente modela, e viaja por **ancora de secao** — quem precisa dela ancora nela, e o
> mecanismo funciona.
>
> Esta e a irma **inter-fatia** da mesma decisao. Ela existe porque uma decisao que vale para
> **todo artefato de um tipo** nao e secao de ninguem em particular: ela vale para dezenas de
> fatias que nao tem razao nenhuma para ancorar a secao onde ela por acaso foi escrita.
>
> Medido em v1.139.0: **`axis_id` tinha zero ocorrencias** em `schemas/sdd/`, `agents/sdd/`,
> `agents/implementing/` e `skills/spec|task|implement`. A spec ancora uma **secao** da lente, e a
> secao **nao carrega o `axis_id`** — a identidade da decisao morria no hop lente -> spec. O canal
> ADR nao tem esse problema porque o ADR carrega id em todo hop; e por isso a decisao consolidada
> (que vira ADR de gate) chegava, e a decisao por lente nao.

```yaml
transversal_decisions:            # [] quando a lente nao produziu nenhuma — o default e LOCAL
  - axis_id: string               # lens-{NN}.{axis-slug} — a IDENTIDADE que viaja
    statement: string             # a decisao, em UMA frase normativa
    applies_to:
      surface: sensitive | regulated | plane_crossing | data | agentic | delivery | user_surface | any
      condition: string | null    # refinamento — "somente quando houver upload"
    obligation: string            # o que a fatia PRECISA fazer
    verifiable_as: acceptance_criterion | invariant | dod_item
    source_anchor: string         # path#secao onde a decisao mora nesta lente
    waived_for: []                # [{slice_id, reason}] — razao OBRIGATORIA
```

**`applies_to.surface` reusa o vocabulario que a fatia JA detecta** no `sdd-slice` §4.3, para que o
lift seja mecanico. `user_surface` e o acrescimo da v1.140.0 — a UI tinha canal (`frontend_profile`)
e ele tambem era **`core/`-only**, entao decisao de experiencia registrada em lente nao descia.

**`any` e deliberadamente estreito.** *Uma decisao que vale para tudo raramente e decisao — costuma
ser principio, e principio ja tem lugar.* Usar `any` para escapar de escolher a superficie
transforma o lift em ruido em toda fatia.

**`verifiable_as` impede a decisao de virar prosa liftada.** Ela desce como criterio de aceite,
invariante ou item de DoD — as tres formas que a fatia ja sabe verificar, e que a regra 16 do
`slice-spec-schema` ja mapeia 1:1. *Uma obrigacao que nao diz como se verifica volta a ser uma
secao, so que noutro arquivo.*

**`waived_for[]` registra a dispensa.** Nem toda decisao de tipo vale para toda instancia do tipo —
e *uma dispensa sem razao registrada e indistinguivel de um lift esquecido*, com curas opostas.

**Regras.**
1. `axis_id` resolve em `_core/DECISION_AXES_INDEX.md`, **ou** e `null` com `statement_origin`
   declarado (a decisao pode ter nascido fora do roster — ver `gate_decisions_without_axis[]`).
2. `source_anchor` aponta secao **desta** lente, e a secao existe.
3. `obligation` e imperativa e verificavel; `statement` pode ser descritiva.
4. `waived_for[].reason` obrigatorio.
5. **O default e vazio.** *Declarar tudo como transversal e a mesma coisa que nao declarar nada.*

### 2.5 Decisoes de Consulta Canonica e Provenance (v1.73.0+)

> **Por que esta secao existe.** Ate a v1.72.0 os agentes de lente escreviam `decisions[]`
> e `provenance.consults_canonical[]`, e o `wave-reviewer` os cobrava **pelo nome** nos
> sub-findings 5.11.4/5.11.5 — mas **nenhum schema os definia**. Sem definicao nao havia
> enum, sem enum o campo aceitava prosa livre, e sem enum nao havia como escrever a regra
> que impede o veredito de coerencia de ser emitido sobre uma consulta que a propria lente
> declarou nao ter feito. Esta secao define o que o pipeline ja produz e ja le.

```yaml
decisions:
  - decision_type: portal_consultation   # | abstraction_consultation | protocol_consultation
    taxonomy_practices_applied: string[] # praticas do taxonomy.md aplicadas neste projeto
    axis_combination_coherence: coherent | acceptable | antipattern | invalid_override | not_evaluated
    archetype_identified: string | null  # arquetipo canonico do axis-cross.md
    premature_detection_outcome: null | model_minimum | deferred | forced_with_override
    antipattern_override_rationale: string | null
    portal_taxonomy_version: string | null
    portal_axis_cross_version: string | null

provenance:
  consults_canonical:
    - to: string                 # path ABSOLUTO tentado, normalizado para o path canonico
      consultation_kind: lens_portal_taxonomy | lens_portal_axis_cross | abstraction_modeling | protocol_skill
      outcome: modeled | deferred
      failed_absolute_path: string | null   # o path absoluto que NAO resolveu (obrigatorio em deferred)
      portal_version_at_consultation: string | null
```

**Resolucao de path (v1.73.0+).** O portal vive no **plugin-root**, nao no workspace do
projeto. Um glob relativo ao `cwd` do agente (que e o Brain) **nao alcanca o plugin** e
volta vazio — e vazio e indistinguivel de inexistente. A consulta resolve por **path
absoluto** a partir do plugin-root; artefatos de projeto resolvem a partir do repo-root.
Quando o path absoluto nao resolve, a lente registra `outcome: deferred` **com o
`failed_absolute_path` preenchido** e segue. **A lente nunca conclui que o portal nao
existe** — existencia e veredito do revisor, que a verifica com uma chamada de `Glob`.

### 3. Modelagem Detalhada (livre por lente)

```yaml
detailed_modeling:
  # Secao livre — cada schema per-lens define os campos especificos
  # O conteudo aqui e o nucleo da modelagem: entidades, comportamentos,
  # componentes, fluxos, decisoes, etc. conforme a lente
  sections: []
```

### 4. Referencia Cruzada com Outras Lentes

```yaml
cross_references:
  feeds_into:
    - lens: string                # lens-NN-nome
      what: string                # o que esta lente fornece para aquela
  depends_on:
    - lens: string                # lens-NN-nome
      what: string                # o que esta lente precisa daquela
  tensions_with:
    - lens: string                # lens-NN-nome
      tension: string             # descricao da tensao
      resolution: string          # como resolver
```

### 5. Lacunas Detectadas

```yaml
detected_gaps:
  - gap_id: string                # identificador
    target_wave: integer          # onda competente para resolver
    target_lens: string           # lente competente
    description: string           # o que falta
    severity: blocking | important | minor
    recommendation: string        # recomendacao de resolucao
```

### 6. Fluxo de Dados (atributo transversal)

```yaml
data_flow_at_this_level:
  description: string             # como fluxo de dados e tratado nesta lente
  granularity: systemic | infrastructure | application | component | event | configuration | analytical | cross_surface | privacy | code_propagation
  flows:
    - flow_name: string           # nome do fluxo
      source: string              # origem
      destination: string         # destino
      data_description: string    # o que trafega
      notes: string | null        # observacoes
```

### 7. Fase 2 Delta (apenas quando phase: 2)

> **Mudanca canonica em v1.2.0 (P17 + P19):** Fase 2 vive em arquivo separado, NAO em secao do mesmo arquivo de Fase 1. A lente vira conjunto coeso por eixo `phases` (ou fragmentacao recursiva quando ja particionada por P18). O conteudo abaixo e o **corpo do arquivo `phase-2.md`**, que tem `phase: 2` no proprio frontmatter, `discriminator: phase-2`, `parent` apontando para o indice da lente, e `must_read_together_with: [phase-1.md]`. Anti-padrao: gravar `phase_2_delta` como secao do arquivo de Fase 1.

```yaml
phase_2_delta:                    # corpo do arquivo phase-2.md (NAO secao do arquivo de Fase 1)
  stack_decisions_applied:
    - decision: string            # decisao do Stack Gate aplicada
      adr_ref: string             # referencia ao ADR
      impact: string              # como impacta esta lente
  concrete_choices:
    - aspect: string              # aspecto que ganhou escolha concreta
      agnostic_version: string    # como era na fase 1
      concrete_version: string    # como ficou com stack
      rationale: string           # por que esta escolha
  migration_from_phase_1: string | null  # notas sobre transicao fase 1 -> fase 2
```

---

## Passo 9.6 — `decision_axes[]` conferido ANTES de gravar (v1.99.0+)

`decision_axes[]` e o coracao do contrato DAG-lente (`axis_id`, `pertinent`, `chosen_option`, `rationale`), e a regra de validacao dos **31 schemas per-lens** diz o mesmo. **Nao havia gate pre-write que o conferisse.**

Medido: tres lentes de uma onda gravadas **sem ele** — `grep -c '^decision_axes:'` = 0, 0, 0 — enquanto `executive_summary.activated_axes` (uma lista de strings) estava **preenchido nas tres**. *A assinatura e ainda mais enganosa por causa disso: `activated_axes` preenchido faz o artefato **parecer** completo.*

E o mesmo fluxo ja tem **tres** gates pre-write mecanicos: P16 (`/brain-map check` antes do write), P17/P19 (`wc -c`, *"nunca estimar por leitura"*) e o **8.5 do `/dag`** (conta e cruza com um total declarado independentemente). **O terceiro e exatamente o remedio que falta, aplicado ao artefato errado.**

Sem ele, a consequencia chega tarde e cara: o `wave-reviewer` emitiria `dag_drift` **critical** nas tres, bloqueando a onda **depois** de o substrato existir e ja estar indexado no grafo.

**O passo, que custa dois `grep`** — e o dado dos dois lados **ja esta em disco**:

```
n_lente = entradas em decision_axes[] do output
n_dag   = axis_id do _dag.md da onda, filtrados por esta lente

n_lente == 0 e n_dag > 0  -> ERRO de gravacao: NAO gravar
n_lente != n_dag          -> divergencia: reportar e parar
por eixo: chosen_option deve casar a `decision` do _dag.md
```

## Arquetipo: `portal_archetype`, `archetype_fit` e `null_reason` (v1.100.0+)

### O nome era HOMONIMO, com vocabularios disjuntos

`archetype_identified` existia em **duas familias** cujos espacos de valor **nao se sobrepoem em nenhum valor**:

| Onde | O que e | Forma |
|---|---|---|
| `schemas/core/*` | arquetipo de **produto** | enum fechado (`B2B SaaS early`, `Internal tool`, ...) |
| `lens-output-schema` | a **letra do axis-cross** daquela lente | string livre (`"S"`, `"C+D"`, `"A+H"`) |

Valores gravados no mesmo projeto: `"S"`, `"C+D"`, `"A+H"`, `"Internal tool"`. **O formato hibrido `"B+C"` esta declarado em exatamente 1 dos 32 `axis-cross.md`**, e nada valida a sintaxe nem confere que as letras existem naquela lente.

> **A evidencia mais forte do defeito e que ele enganou quem o media:** tres relatorios de uma serie contaram *"cinco `archetype_identified: null`"* como um unico sinal. *"Isso estava errado [...] sao dois sinais, nao um. E a facilidade com que eu os conflatei, tres vezes, medindo com atencao, e a melhor evidencia do defeito."*

**Renomeacao:** `portal_archetype` nas lentes, `product_archetype` em `core/`. O `portal_archetype` e **validado contra o `axis-cross.md` da propria lente**, e o formato hibrido e especificado **no protocolo do Portal** — nao num arquivo de 32. **So entao** os nulos podem ser agregados, com **dois contadores separados**.

### `archetype_fit` — o veredito colapsava tres causas

`axis_combination_coherence` (`coherent | acceptable | antipattern | invalid_override | not_evaluated`) recebia, no valor `acceptable`, tres situacoes que pedem **acoes opostas**: **lacuna do plugin** (nenhum arquetipo cobre este produto), **decisao do projeto** (um arquetipo cobre, com divergencias declaradas) e **caso que a heuristica nao sabe ler**.

O terceiro e universal e vale ser enunciado: a heuristica da Lente 20 diz *"Framework escala = controles + RACI + CCM + audit trail proporcionais. Sem isso, compliance theater"*, e o anti-padrao instancia **aparato-sem-substancia**. **A heuristica e enunciada numa direcao so** — um produto com **substancia sem aparato** (log imutavel encadeado, evidencia por construcao, monitoramento real, e nenhum framework/DPO/GRC declarado) e o **inverso item a item** do anti-padrao, e **o catalogo nao tem nome para ele**. Que e a forma exata de toda equipe pequena com disciplina forte.

```yaml
archetype_fit: matched | matched_with_deviations | no_archetype_applies | inverse_of_antipattern
```

**E as heuristicas de proporcionalidade passam a ser enunciadas nas DUAS direcoes.**

### `null_reason` estruturado — a falha do catalogo vira dado

Medido sobre as **32 lentes** de uma pipeline completa: `archetype_identified: null` em **10 (31%)**; encaixe direto 11; hibrido 11. E o erro e **sistematico, nao aleatorio**:

| Acertam (11) | Falham (10) |
|---|---|
| medem **o que o sistema faz ou e** — 3, 6, 7, 9, 10, 11, 12, 14, 16, 27, 32 | medem **relacao com populacao externa** — usuarios (5, 26, 30, 31), mercado (15, 24), terceiros (20, 28), elasticidade (23), enquadramento (2) |

**A instancia mais aguda:** a Lente 27 tem `Arquetipo S — Operador Solo` e encaixou **exatamente**, porque mede **cardinalidade** — *quantas pessoas ha, que e um fato simples e verificavel*. **A Lente 30 mede exatamente o mesmo fato e nao tem o equivalente**: os sete arquetipos dela pressupoem, sem excecao, alguem do outro lado. *O plugin escreveu o arquetipo certo uma vez, em dez oportunidades.*

**Duas saidas, e a segunda e a mais barata e a mais valiosa:**

1. acrescentar **arquetipo de cardinalidade 1** aos catalogos que medem populacao (30, 26, 5, 31) — o da 27 e o molde e ja provou que funciona;
2. tornar `archetype_identified: null` **resultado de primeira classe** com `null_reason` **estruturado**, em vez de prosa livre — *dez nulos com dez explicacoes em texto livre nao sao agregaveis; foi preciso um script para descobrir que sao 31%*.

**A segunda transforma a falha do catalogo em DADO**, que e o insumo da auto-melhoria.

```yaml
portal_archetype: string | null
null_reason: no_archetype_for_cardinality_1 | no_archetype_for_this_population
           | product_exceeds_catalog | inverse_of_antipattern | not_evaluated | null
```

## Regras de Validacao

1. Todo campo `sources[]` deve referenciar artefatos existentes no Brain. Referencia a artefato inexistente e condicao de bloqueio.
2. Todo campo `consumers[]` deve ser atualizado quando novos artefatos consumirem esta lente.
3. O `executive_summary.pertinence_assessment` nunca pode estar vazio.
4. Eixos de decisao marcados como `pertinent: true` devem ter `chosen_option` e `rationale` preenchidos.
5. Lacunas com `severity: blocking` impedem o avanco para a proxima onda.
6. Na fase 2, `phase_2_delta` e obrigatorio e deve referenciar ao menos um ADR do Stack Gate.
7. O `data_flow_at_this_level` respeita o nivel de granularidade da lente — nao duplica o de outra lente.
8. Hash de integridade conceitual: todas as referencias em `sources[]` e `consumers[]` devem apontar para artefatos com IDs estaveis.
DAG obrigatorio em `sources[]` para **as ondas 0-8** (v1.99.0+).

> **A excecao da Onda 0 foi REMOVIDA, e ela nao era isencao de campo — era afirmacao sobre o pipeline.** O `/model` declara `Onda 0: DAG -> lens-24 -> lens-02 -> lens-15 -> /wave-review 0` e o `/dag` aceita `0..8`; esta regra dizia o contrario. Tres leituras incompativeis, **todas defensaveis**: rodar `/dag 0` e declarar (produz artefato correto); rodar e nao declarar (o `_dag.md` fica **orfao no grafo**); ou **nao rodar** — e ai as tres lentes da Onda 0 modelam **sem eixos travados**, que e o que o DAG existe para impedir. **A terceira e a mais cara, e era a que esta regra autorizava.**
>
> Medido: o `/dag 0` fechou **dois eixos deferidos** por rodadas anteriores e registrou **dez eixos `not_applicable` com justificativa** — sem o gate, teriam virado silencio.

10. **Fragmentacao coesa (P17 + P19, v1.2.0+).** Quando `substrate_status: cohesive_index`, os campos `split_axis`, `parts[]` e `total_parts` sao obrigatorios; `parent`, `discriminator`, `must_read_together_with[]` ficam null. Quando `substrate_status: cohesive_fragment`, os campos `parent`, `split_axis`, `discriminator`, `must_read_together_with[]` e `reading_contract` sao obrigatorios; `parts[]` e `total_parts` ficam null. Quando `substrate_status: full`, todos os campos de fragmentacao ficam null. Toda parte (cohesive_fragment) abre com banner visivel P19 antes de qualquer outro conteudo — formato canonico em `_core/COHESIVE_FRAGMENTATION_PROTOCOL.md`.
11. **Phase 2 em arquivo separado (P17 + P19, v1.2.0+).** Quando uma lente recebe Fase 2, ela vira conjunto coeso por eixo `phases`. O arquivo `lens-NN-{nome}.md` torna-se `cohesive_index`; o conteudo de Fase 1 migra para `lens-NN-{nome}/phases/phase-1.md`; o delta de Fase 2 vai para `lens-NN-{nome}/phases/phase-2.md`. Nunca gravar `phase_2_delta` como secao do mesmo arquivo de Fase 1 — capacidades que produzem este formato sao bloqueadas como bug operacional.
12. **Limite de tamanho operacional (P17, v1.2.0+).** Nenhuma parte de modelagem (arquivo individual, seja `cohesive_fragment` ou `full`) ultrapassa 20k tokens. Quando aproxima do limite, a parte e fragmentada por eixo canonico declarado no schema correspondente. Substrato monolitico que estoura limite e bug — bloqueia revisores via finding `partial_substrate_read`.
13. **Evidence graph_snapshot obrigatorio (P16, v1.2.0+).** Toda lente gravada DEVE declarar `evidence.graph_snapshot.run_id` apontando para o `run_id` de `_graph/index.yaml` consultado pela skill produtora antes do write. `consulted_at` deve refletir o momento da consulta (anterior a `last_updated`). `stale_at_read: true` quando o usuario optou prosseguir apos `/brain-map check` reportar diff. Lente sem `evidence.graph_snapshot.run_id` e bloqueada pelo wave-reviewer (categoria `graph_evidence_missing`, severidade `critical`); lente com `stale_at_read: true` recebe finding `produced_against_stale_snapshot` (severidade `high`, nao bloqueante — auditavel).
14. **Veredito de coerencia depende da consulta que o produz (v1.73.0+).** `decisions[].axis_combination_coherence` so pode assumir um valor de veredito (`coherent`, `acceptable`, `antipattern`, `invalid_override`) quando **AMBAS** as entradas de portal em `provenance.consults_canonical[]` (`lens_portal_taxonomy` E `lens_portal_axis_cross`) tem `outcome: modeled`. Havendo qualquer entrada `deferred` — ou faltando entrada —, o unico valor admissivel e **`not_evaluated`**. Motivo: sem o `axis-cross.md` em maos nao ha com o que cruzar os eixos, e um veredito verde emitido sobre uma consulta que a propria lente declarou nao ter feito e **indistinguivel** de um veredito verde legitimo em qualquer rollup a jusante. Violacao e reportada pelo wave-reviewer como `coherence_verdict_over_unconsulted`, severidade `critical`.
15. **`deferred` exige o path que falhou (v1.73.0+).** Toda entrada de `provenance.consults_canonical[]` com `outcome: deferred` deve preencher `failed_absolute_path` com o path **absoluto** efetivamente tentado. O campo existe para tornar a afirmacao **falseavel**: o revisor testa a existencia do arquivo com uma chamada de `Glob` e, existindo, emite `deferred_with_extant_portal` (`critical`) — a lente afirmou a inexistencia de um artefato que existe. Sem o campo, "nao materializado" e uma afirmacao sobre o estado do plugin que ninguem consegue verificar.
16. **Obrigatoriedade e grandfathering (v1.73.0+).** `decisions[]` e `provenance.consults_canonical[]` sao obrigatorios em toda lente gravada a partir da v1.73.0. Lentes materializadas em versoes anteriores **nao** sao bloqueadas pela ausencia: as regras 14 e 15 e os findings correspondentes so se aplicam a artefatos cujo `last_updated` e posterior a migracao, espelhando o backfill previsto em 5.11.1. Artefato antigo que **tem** os campos e avaliado normalmente.
