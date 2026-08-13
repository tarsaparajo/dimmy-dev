# Schema: Decision Axes Gate (DAG por onda)

**Tipo:** Schema de saida estruturada
**Consumidores:** decision-axes-gate agent, skill /dag, agentes de lente (input)
**Fase:** Modeling (antes de cada onda)
**Fonte canonica:** `_core/DECISION_AXES_BY_LENS.md` (DAG canonico — **v1.35.0+ artefato DERIVADO** dos `_core/MODELING_PORTAL/core/lens-NN-{slug}/axis-cross.md` via `/derive-dag`, nunca editado a mao; ver `_core/DAG_DERIVATION_CONTRACT.md`. Substrato `_core/MODELING_FRAMEWORK.md` foi deprecated em v1.13.0 — preservado para referencia historica, sunset em v2.0.0.)
**Catalogo canonico de EdgeType:** `schemas/_graph/edge-schema.md` (Secao "Catalogo de Tipos") — fonte unica para todos os valores aceitos em `manual_edges[].type`.

> **Convencao canonica de paths de branch (v1.7.0+):** todos os paths `branches/{slug}/`, `branches/{branch-slug}/` ou `branches/{branch_slug}/` referenciados neste schema devem ser interpretados como `branches/{NNN}-{slug}/` no filesystem real (NNN = indice cronologico zero-padded). O `branch_slug` canonico (sem prefixo) e a identidade. Path resolution via `metadata.yaml#tracks.branches[{slug}].index` ou glob `branches/*-{slug}/`. Ver `_core/BRANCH_FOLDER_NAMING.md`.

---

## Posicao no fluxo

O DAG roda **antes** de cada onda de modelagem. Para uma onda N, o DAG:
1. Carrega os eixos das lentes que compoem a onda N (de `_core/DECISION_AXES_BY_LENS.md`).
2. Para cada eixo, monta recomendacao + risco + trade-offs com base em briefing + ondas anteriores + gates fechados (na track ativa).
3. Captura a escolha humana (human-gate) por eixo.
4. Persiste como `_dag.md` no path da onda corrente, na track ativa.
5. As lentes da onda N leem `_dag.md` como input e modelam **dentro** das opcoes escolhidas.

A Phase 2 (pos-Stack Gate) nao reabre eixos — herda o `_dag.md` da Fase 1 da mesma lente. O que muda na Phase 2 e a materializacao concreta com a stack travada, nao as decisoes de escopo.

---

## Estrutura (YAML)

```yaml
---
id: "dag-wave-{wave-number}"
type: decision-axes-gate
wave: integer                       # 0..8
status: in_progress | completed
created_at: "{ISO-8601}"
completed_at: "{ISO-8601}" | null
project_slug: "{project-slug}"
active_track:
  type: trunk | branch
  branch_slug: string | null

# Frontmatter Padrao do Grafo (referenciar schemas/_graph/edge-schema.md + schemas/_graph/graph-snapshot-schema.md)
sources:                            # briefing + ondas anteriores + gates fechados consumidos
  - path: string
    type: briefing | wave | gate | other
    description: string
consumers: []                       # back-filled pelo brain-map — lentes desta onda referenciam o DAG como input
manual_edges: []                    # edges declaradas explicitamente fora de sources

# Evidence (P16 — graph-first universal, v1.2.0+)
# Materializa o run_id do snapshot do grafo consultado durante a producao deste DAG.
# Permite ao wave-reviewer auditar leitura parcial (P19) e detectar producao sobre snapshot stale.
evidence:
  graph_snapshot:
    run_id: string                  # run_id de _graph/index.yaml consultado (ULID|UUID)
    consulted_at: string            # ISO-8601 do momento da consulta
    stale_at_read: boolean          # true se /brain-map check reportou diff e usuario optou prosseguir
---
```

> **Nota sobre o grafo.** O DAG e input estruturado das lentes da onda. Cada lente que ancorar no `_dag.md` adiciona edge `derived_from` para o DAG, back-fillado pelo `brain-map` em `consumers`. `inputs_consulted` (corpo) tem semantica equivalente a `sources` mas e mais detalhado por categoria.

```yaml
inputs_consulted:
  briefing_path: string             # path do briefing da track ativa
  prior_waves:
    - wave: integer
      lenses: integer[]
      path: string                  # path relativo ao Brain root
  gates_consulted:
    - gate_id: string               # ex: "architecture-gate" | "stack-gate"
      adrs: string[]                # ADR IDs consultados
  active_branches: string[]         # snapshot da lista no momento do DAG

lenses:
  - lens_number: integer            # 1..32
    lens_name: string               # nome da lente
    axes:
      - axis_id: string           # v1.78.0+ — chave canonica `lens-{NN}.{axis-slug}`.
                                  #   Prefixada pela lente: prefixos curtos (A1, B3, D1)
                                  #   COLIDEM entre lentes da mesma onda, e uma extracao
                                  #   indexada por id guardaria so o ultimo, perdendo o
                                  #   resto em silencio.
        decidido_por: operador | agente_default
        # v1.101.0+ — `decided_by` era escrito pelo MESMO ator nos dois casos
        #   (o operador escolheu no portao / o eixo caiu no default da regra 2),
        #   e os arquivos resultantes eram **byte-identicos**. Um campo cujo
        #   valor nao depende de quem o escreve nao carrega informacao.
        #
        #   A fronteira de invocacao (v1.101.0) e o que permite corrigi-lo:
        #   quem grava na RE-INVOCACAO sabe se a escolha veio de fora, porque
        #   ela chegou como entrada.
        #
        #   `axes_default_assumed` diz QUANTOS; `decidido_por` diz QUAIS — e um
        #   eixo `agente_default` que atravessa os dois gates e chega a
        #   implementacao e uma decisao de produto que **ninguem tomou**.
        #   Ver `_core/AGENT_INVOCATION_BOUNDARY.md`.
        choice_authority: dag | architecture_gate | stack_gate | lens_proposal_pending_ratification | not_applicable
        # v1.99.0+ — `not_applicable` e o terceiro estado que faltava, e a
        # ausencia dele NAO era neutra: a regra 2 ("eixo nao aprofundado recebe
        # a primeira opcao listada") era o UNICO escape do schema, entao ela
        # governava tambem "este eixo pressupoe um produto que este nao e" — e
        # ali ela nao produz um default: produz **uma afirmacao falsa sobre o
        # produto, carimbada como decisao**, que a lente vai consumir.
        #
        # Medido em duas ondas: Lente 24 com 10 de 12 eixos sem objeto; Lente 28
        # com 40 de 47. **59 eixos, 50 sem objeto.** Exemplo do que se
        # materializava: um eixo de algoritmo de aprendizado federado recebendo
        # uma escolha de arquitetura num produto que nao treina modelo nenhum.
        #
        # O alcance e universal, nao de nicho: toda ferramenta interna, todo
        # sistema single-tenant, todo produto nao-comercial e todo projeto de
        # uso proprio atravessa o mesmo funil.
        inapplicable_reason_class: string | null   # obrigatorio quando not_applicable
        revisit_when: string | null               # obrigatorio quando not_applicable
        # `revisit_when` e o que separa exclusao de decisao PERMANENTE. "Nao se
        # aplica" e uma afirmacao sobre o produto **hoje**, e sem gatilho ela
        # vira sobre o produto **para sempre**. No DAG isso e mais consequente
        # que nos catalogos transversais: a decisao **vincula todas as lentes**
        # que consomem o eixo, atravessa os dois gates e chega a implementacao.
        # Medido: 50 eixos de um projeto dependiam de QUATRO fatos de arquetipo
        # — uma so identidade humana, nenhum titular terceiro, nenhum treino de
        # modelo, nenhuma superficie comercial. Se qualquer um mudar, **50
        # respostas passam a estar erradas em silencio**, e nenhum detector
        # acorda: nao e drift de versao (o carimbo esta certo), nao e aresta
        # quebrada (nada aponta para lugar nenhum), nao e cobertura (a lente foi
        # modelada).
                                  # v1.78.0+ — QUEM decidiu. `dag` = aqui. `*_gate` = herdado
                                  #   de ADR congelado (o DAG nao reabre o que o gate fechou).
                                  #   `lens_proposal_pending_ratification` NAO e decisao: e
                                  #   proposta de lente aguardando ratificacao do operador.
        decided_by: string        # operador | gate | heranca de {ADR}
        pre_decided_from: string | null
      - axis_name: string           # ex: "Adocao de DDD"
        axis_description: string    # parafrase do eixo
        options:                    # opcoes possiveis (extraidas do framework)
          - label: string           # ex: "DDD integral"
            description: string     # descricao curta
        recommendation:
          option_label: string      # opcao recomendada pelo gate
          rationale: string         # racional ancorado no contexto
          risk_level: low | medium | high
          trade_offs: string[]
          attention_points: string[]
        chosen:
          option_label: string      # opcao escolhida pelo usuario
          rationale_user: string    # racional do usuario (pode ser breve)
          deviation_from_recommendation: boolean
          confirmed_at: "{ISO-8601}"
        cross_links:
          - lens_number: integer    # outras lentes que dependem ou alimentam
            relationship: depends_on | feeds | constrains
            note: string

summary:
  total_axes: integer
  axes_decided: integer
  axes_default_assumed: integer     # eixos cujo usuario aceitou recomendacao sem aprofundar
  axes_not_applicable: integer      # v1.99.0+ — SAI de `axes_default_assumed`, onde se
                                    #   escondia somado a um sinal de natureza OPOSTA
  axes_exceeds_catalog: integer     # v1.99.0+ — o produto faz algo que o enum nao contem
  deviations_count: integer         # quantos deviaram da recomendacao
  blockers: string[]                # eixos com decisao pendente bloqueante
  notes: string                     # notas livres do gate

gate_decisions_without_axis:        # v1.99.0+ — decisao do gate que o roster NAO tem
  - decision_id: string
    label: string
    decision: string
    decided_by: string
    rationale: string
    materialized_by: string | null   # onde a decisao foi gravada, ja que nao ha bloco de eixo
    proposed_axis: string | null     # o eixo que o catalogo DEVERIA ter

next_steps:
  - "Iniciar lente {N} desta onda usando este DAG como input."
  - "Apos onda completa, rodar /wave-review {wave}."
```

---

## Regras de Validacao

1. Toda lente da onda corrente deve aparecer em `lenses[]`. Se a onda nao tem lente em `_core/DECISION_AXES_BY_LENS.md`, o gate falha e bloqueia.
2. Todo eixo deve ter `chosen` preenchido antes de `status=completed`. Se eixo nao foi aprofundado, `chosen.option_label` recebe a primeira opcao listada (ou a recomendacao do gate) e `axes_default_assumed` incrementa.

   > **A regra 2 NAO se aplica quando `choice_authority: not_applicable` (v1.99.0+), e `chosen` fica `null`.** Ela foi escrita para *"o operador nao quis aprofundar"* — e era **o unico escape do schema**, entao governava tambem *"este eixo pressupoe um produto que este nao e"*. Ali ela nao produz um default: produz **uma afirmacao falsa sobre o produto, carimbada como decisao**, que a lente vai consumir e propagar. Medido em duas ondas: **59 eixos, 50 sem objeto** — um eixo de algoritmo de aprendizado federado receberia uma escolha de arquitetura num produto que nao treina modelo nenhum.

   > **`exceeds_catalog` — o produto que e MAIS que o catalogo (v1.99.0+).** Cada eixo oferece lista fechada e a lente escolhe uma; nao havia como declarar que o produto faz algo **que a lista nao contem**. O unico escape parecido (`mistura per dominio`) significa *"uso varios do enum"*, nao *"uso algo que nao esta aqui"* — **as duas situacoes colapsavam no mesmo valor**. Medido: tres ocorrencias numa **unica onda**, a primeira do projeto, num catalogo de 1.546 eixos. O contraste que fecha o argumento: **o plugin ja resolveu o problema simetrico** — quando o enum nao alcanca o produto existe `not_applicable` com justificativa obrigatoria — e *previu o produto que e MENOS que o catalogo sem prever o que e MAIS*. Forma: `chosen.option_label: "exceeds_catalog"` + `exceeds_catalog_description` (obrigatorio) + `nearest_catalog_option` (preserva o rollup a jusante). E ele vira **fonte de evolucao**: eixo com muitos `exceeds_catalog` na mesma direcao e um valor de enum faltando.
3. `active_track` no DAG deve ser identico ao `active_track` em `metadata.yaml` no momento da gravacao.
4. `inputs_consulted.prior_waves` deve listar todas as ondas anteriores **modeladas na track ativa**. Ondas pendentes nao bloqueiam mas viram nota em `summary.notes`.
5. DAG e gravado em path resolvido por `active_track`:
   - `type=trunk`: `{brain}/modeling/wave-{N}/_dag.md`
   - `type=branch`: `{brain}/modeling/branches/{slug}/wave-{N}/_dag.md`
6. Eixos transversais decididos no Architecture Decision Gate (estilo arquitetural, mapa de superficies, postura AI, etc.) **nao** aparecem no DAG das ondas — sao input read-only.
7. Eixos de tecnologia concreta decididos no Stack Decision Gate **nao** aparecem no DAG da Phase 2 — sao input read-only.
8. Mudanca de escolha em eixo ja decidido exige nova entrada com `chosen.confirmed_at` atualizado e justificativa em `rationale_user`. Versao anterior preservada em comentario ou append. (Decisao: append-log dentro do mesmo `_dag.md`).
9. DAG completo bloqueia inicio das lentes da onda. Skill `/model` verifica existencia de `_dag.md` com `status=completed`.

---

## Ligacao com Wave Review

Apos a onda ser modelada, o `wave-reviewer` agente compara:
- Modelagens da onda × `_dag.md` (drift de escopo: lente saiu das opcoes escolhidas?).
- Modelagens da onda × briefing da track + ondas anteriores (gaps de cobertura).
- Modelagens da branch × trunk canonico (divergencias canonicas).

Categoria `dag_drift` no relatorio do `wave-review-schema.md` consome este artefato.

---

## Modo de Operacao em Branch (NOVO em v0.4.0)

Quando o DAG opera em branch, e gravado em `modeling/branches/{branch-slug}/wave-{N}/_dag.md`. O DAG da branch declara explicitamente, para cada eixo, sua relacao com o DAG do trunk:

```yaml
lenses:
  - lens_number: integer
    lens_name: string
    axes:
      - axis_name: string
        axis_description: string
        # ... campos existentes ...
        canonical_relation:
          type: inherited | reopened | independent
          canonical_dag_path: string | null     # path do _dag.md do trunk para esta onda (null quando independent ou wave nao modelada no trunk)
          canonical_choice: string | null       # option_label decidida no trunk para este eixo (null quando reopened/independent)
          rationale_for_relation: string        # por que herdou, reabriu ou e independente
```

### Tipo `inherited` (default)

- Branch herda a escolha do trunk para o eixo. Sem human-gate adicional.
- `canonical_relation.type=inherited`, `canonical_choice` preenchido com a escolha do trunk.
- `chosen.option_label` deve ser **identico** a `canonical_choice` — divergencia rejeitada.
- Sem registro em `branch-manifest.md#canonical_divergences`.

### Tipo `reopened`

- Branch reabre eixo decidido no trunk e escolhe opcao diferente.
- `canonical_relation.type=reopened`, `canonical_choice` registrado.
- `chosen.option_label` **diferente** de `canonical_choice`.
- Human-gate em **duas etapas**:
  1. **Etapa 1:** apresenta `canonical_choice` e justificativa para reabertura. Usuario aprova **a reabertura**.
  2. **Etapa 2:** apresenta opcoes (recomendadas a luz do contexto da branch). Usuario decide.
- Atualiza `branch-manifest.md#canonical_divergences.dag_axis_reopened[]` (severidade `critical`).
- Reabertura **silenciosa** (sem registro em `dag_axis_reopened[]`) e detectada pelo `wave-reviewer` como `dag_drift_from_canonical` (Principio 13).

### Tipo `independent`

- Eixo aparece na branch mas a onda correspondente nao foi modelada no trunk (eixo nao decidido em nenhum lugar canonico).
- `canonical_relation.type=independent`, `canonical_dag_path=null`, `canonical_choice=null`.
- Human-gate normal (uma etapa).
- Sem entrada em `canonical_divergences` (nao ha divergencia se nao ha canonico).

### Validacoes adicionais em branch

10. Branch sem `canonical_relation` em todos os eixos: bloquear gravacao.
11. `canonical_relation.type=inherited` com `chosen.option_label != canonical_choice`: bloquear (ou reclassificar como `reopened` apos human-gate).
12. `canonical_relation.type=reopened` sem registro em `branch-manifest.md#canonical_divergences.dag_axis_reopened[]`: bloquear.
13. Wave-reviewer detecta `canonical_relation` ausente ou inconsistente como `dag_drift_from_canonical` severidade `critical`.
14. **Evidence graph_snapshot obrigatorio (P16, v1.2.0+).** Todo DAG gravado DEVE declarar `evidence.graph_snapshot.run_id` apontando para o `run_id` de `_graph/index.yaml` consultado pela skill `/dag` antes do write. Sem evidence, bloqueio pelo wave-reviewer (categoria `graph_evidence_missing`, severidade `critical`).
15. **Chave canonica `(lens_number, axis_id)` (v1.78.0+).** Todo eixo declara `axis_id` no formato `lens-{NN}.{axis-slug}` — slug ASCII em kebab-case, **prefixado pela lente**. Motivo: prefixos curtos (`A1`, `B3`, `D1`) **colidem entre lentes da mesma onda** e ate entre ondas (`D` de Domain na Onda 2, `D` de Data na Onda 3). Uma extracao indexada por `axis_id` sem prefixo guardaria apenas o ultimo homonimo e **perderia o resto em silencio**; e uma referencia cruzada a "D1" seria ambigua sem que nada acusasse. Referencias entre artefatos (incluindo `canonical_relation.canonical_dag_path`) usam `#{axis_id}`, nunca o nome do eixo — ancorar pelo nome torna o ponteiro refem da redacao.
16. **Cross-check aritmetico obrigatorio e NAO-REMOVIVEL (v1.78.0+).** O bloco `## Sumario` do `_dag.md` carrega, em texto, as duas identidades que o tornam falseavel: `total_axes == numero de blocos axis_id no arquivo` e `total_axes == axes_decided + axes_default_assumed + axes_not_applicable + axes_exceeds_catalog + len(blockers)`. Um agregado escrito **uma vez** e nunca re-verificado envelhece a cada mudanca de parte, enquanto o especifico e tocado sempre — e a autoridade percebida **inverte** a confiabilidade. Herdar o artefato **removendo o cross-check** transforma o numero num numero solto: isso e violacao desta regra, nao simplificacao. O `/dag` verifica a primeira identidade relendo o arquivo gravado (passo 8.5).

    > **v1.101.0 — a QUARTA identidade, e ela cruza um agregado com um campo por item.** `axes_decided == count(decidido_por == "operador")` e `axes_default_assumed == count(decidido_por == "agente_default")`. Os dois lados ja estao em disco no mesmo arquivo, entao a conferencia sao **dois greps** — a mesma forma da regra 16, e o mesmo motivo: *um agregado que ninguem confronta com as parcelas e uma afirmacao, nao uma medida.*

    > **v1.99.0 — a identidade ganhou duas parcelas e uma TERCEIRA identidade.** `axes_not_applicable` **sai** de `axes_default_assumed`, onde se escondia somado a um sinal de **natureza oposta** ("aceitei a recomendacao" e "isto nao tem objeto" nao sao a mesma coisa e nao devem somar no mesmo balde). E a terceira identidade cobre a decisao **sem eixo**: `total_decisions == total_axes + len(gate_decisions_without_axis)`.

17. **Decisao de gate que o roster nao tem (v1.99.0+).** O `_dag.md` e um bloco por `axis_id`, e a regra 16 institui `total_axes == numero de blocos`. Uma decisao que **nao corresponde a um eixo canonico nao tem onde ser gravada** — cai na prosa do indice, onde e invisivel ao cross-check, invisivel ao `dag_drift` (nao tem `chosen_option`) e invisivel a qualquer rollup.

    E isso **nao e caso de borda**: *o gate existe justamente para o operador decidir o que a modelagem precisa, e o roster e derivado dos `axis-cross.md`, que sao escritos antes de qualquer projeto existir.* Caso medido: uma politica de snapshot por fronteira de janela contabil, com divergencia tratada como incidente, decidida no gate da Onda 3 — e **nao existe `axis_id` para isso** no roster das quatro lentes da onda.

    `gate_decisions_without_axis[]` e o bloco irmao. **`proposed_axis` e a parte que se paga:** decisoes sem eixo, acumuladas entre projetos, sao **a lista de eixos que o catalogo deveria ter**.
