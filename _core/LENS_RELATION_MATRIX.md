# Matriz de Relação entre Lentes — artefato DERIVADO (v1.132.0+)

> **NÃO EDITE ESTE ARQUIVO.** Ele é gerado por `python3 hooks/derive_lens_matrix.py`
> a partir dos blocos `lens_relations:` dos 32 schemas de lente
> (`schemas/modeling/per-lens/lens-NN-schema.md`), que são a **fonte da verdade**.
> Mesma doutrina do DAG (`_core/DAG_DERIVATION_CONTRACT.md`): *no reverse writes*.
> Edição manual é detectada por `--check` como `lens_matrix_not_derived`.

**Para que serve.** Uma lente precisa saber **de quem herda** e **quem herda dela**
antes de modelar — e a onda precisa saber a ordem interna que essas arestas impõem.
Até a v1.131.0 essa relação existia só em prosa, declarada nos dois lados
independentemente, e **57% das arestas divergiam entre eles**.

---

## Sumário

| Métrica | Valor |
|---|---|
| Lentes | 32 |
| Arestas lente → lente | 78 |
| Arestas para fora do conjunto de lentes | 10 |
| Arestas sem reciprocidade | **0** |

## Arestas por lente de origem

| Origem | Onda | Destino | Onda | Proveniência | Nota |
|---|---|---|---|---|---|
| `lens-01` | 2 | `lens-03` | 3 | both_sides | domain |
| `lens-01` | 2 | `lens-04` | 2 | both_sides | comportamento |
| `lens-01` | 2 | `lens-09` | 4 | both_sides | domain |
| `lens-01` | 2 | `lens-10` | 4 | both_sides | domain |
| `lens-01` | 2 | `lens-11` | 2 | both_sides | eventos |
| `lens-01` | 2 | `lens-22` | 3 | both_sides | sistemas |
| `lens-01` | 2 | `lens-27` | 3 | both_sides | times |
| `lens-02` | 0 | `all-downstream-lenses` | — | external_endpoint | — |
| `lens-02` | 0 | `lens-01` | 2 | both_sides | — |
| `lens-02` | 0 | `lens-04` | 2 | both_sides | comportamento |
| `lens-02` | 0 | `lens-05` | 5 | both_sides | — |
| `lens-02` | 0 | `lens-08` | 8 | both_sides | testes |
| `lens-02` | 0 | `lens-15` | 0 | both_sides | — |
| `lens-02` | 0 | `lens-17` | 6 | both_sides | observabilidade |
| `lens-02` | 0 | `lens-20` | 1 | both_sides | — |
| `lens-02` | 0 | `lens-26` | 8 | both_sides | requisitos |
| `lens-02` | 0 | `lens-30` | 8 | both_sides | requisitos |
| `lens-03` | 3 | `lens-11` | 2 | both_sides | eventos via CDC |
| `lens-03` | 3 | `lens-21` | 6 | both_sides | dados). Consumida em implementacao por: `impl-eval-executor` (executa EDD |
| `lens-03` | 3 | `sdd` | — | external_endpoint | schemas de dados |
| `lens-04` | 2 | `lens-08` | 8 | both_sides | testes |
| `lens-04` | 2 | `lens-11` | 2 | both_sides | behavior |
| `lens-04` | 2 | `lens-13` | 6 | both_sides | behavior |
| `lens-04` | 2 | `sdd` | — | external_endpoint | cenarios BDD |
| `lens-05` | 5 | `lens-06` | 5 | both_sides | UI macro |
| `lens-05` | 5 | `lens-07` | 5 | both_sides | componentes |
| `lens-05` | 5 | `lens-29` | 5 | both_sides | experiencia |
| `lens-05` | 5 | `lens-31` | 5 | both_sides | superficies |
| `lens-06` | 5 | `lens-07` | 5 | both_sides | componentes |
| `lens-07` | 5 | `impl-executor-hierarquia` | — | external_endpoint | hierarquia |
| `lens-07` | 5 | `sdd` | — | external_endpoint | componentes |
| `lens-08` | 8 | `impl-executor` | — | external_endpoint | TDD |
| `lens-08` | 8 | `impl-reviewer` | — | external_endpoint | gates de qualidade |
| `lens-08` | 8 | `lens-25` | 7 | both_sides | testes |
| `lens-09` | 4 | `lens-25` | 7 | both_sides | release |
| `lens-10` | 4 | `lens-12` | 4 | both_sides | integracoes |
| `lens-11` | 2 | `lens-13` | 6 | both_sides | orquestracao |
| `lens-11` | 2 | `lens-14` | 3 | both_sides | acoplamento |
| `lens-11` | 2 | `lens-22` | 3 | both_sides | eventos |
| `lens-12` | 4 | `lens-10` | 4 | both_sides | structural |
| `lens-13` | 6 | `lens-17` | 6 | both_sides | observabilidade |
| `lens-13` | 6 | `lens-21` | 6 | both_sides | harness |
| `lens-14` | 3 | `lens-12` | 4 | both_sides | integracoes |
| `lens-15` | 0 | `lens-19` | 7 | both_sides | custo |
| `lens-15` | 0 | `lens-24` | 0 | both_sides | posicionamento |
| `lens-16` | 1 | `gate-architecture` | — | external_endpoint | — |
| `lens-17` | 6 | `lens-25` | 7 | both_sides | release — metricas DORA |
| `lens-17` | 6 | `lens-26` | 8 | both_sides | observabilidade |
| `lens-17` | 6 | `lens-30` | 8 | both_sides | observabilidade |
| `lens-18` | 8 | `sdd` | — | external_endpoint | ADRs sao ancora |
| `lens-19` | 7 | `lens-15` | 0 | both_sides | oportunidades |
| `lens-19` | 7 | `lens-24` | 0 | both_sides | posicionamento — via `pricing_inputs` da fase 2 leve, v1.53.0+ |
| `lens-19` | 7 | `lens-26` | 8 | both_sides | analytics — contrato de cost-attribution, v1.53.0+ |
| `lens-20` | 1 | `lens-16` | 1 | both_sides | risks |
| `lens-20` | 1 | `lens-28` | 1 | both_sides | privacy |
| `lens-21` | 6 | `lens-08` | 8 | both_sides | mocks_strategy_for_stochastic |
| `lens-21` | 6 | `lens-16` | 1 | both_sides | guardrails IA |
| `lens-21` | 6 | `lens-17` | 6 | both_sides | observabilidade de IA |
| `lens-22` | 3 | `lens-03` | 3 | both_sides | dados |
| `lens-22` | 3 | `lens-12` | 4 | both_sides | sistemas |
| `lens-22` | 3 | `lens-14` | 3 | both_sides | acoplamento |
| `lens-22` | 3 | `lens-23` | 7 | both_sides | plataforma |
| `lens-22` | 3 | `lens-27` | 3 | both_sides | sistemas |
| `lens-23` | 7 | `lens-19` | 7 | both_sides | custo |
| `lens-23` | 7 | `lens-25` | 7 | both_sides | release |
| `lens-24` | 0 | `lens-01` | 2 | both_sides | — |
| `lens-24` | 0 | `lens-02` | 0 | both_sides | requisitos |
| `lens-24` | 0 | `lens-05` | 5 | both_sides | experiencia |
| `lens-24` | 0 | `lens-15` | 0 | both_sides | oportunidades |
| `lens-24` | 0 | `lens-19` | 7 | both_sides | custo |
| `lens-24` | 0 | `lens-20` | 1 | both_sides | — |
| `lens-24` | 0 | `lens-29` | 5 | both_sides | posicionamento |
| `lens-25` | 7 | `lens-08` | 8 | both_sides | release |
| `lens-25` | 7 | `lens-18` | 8 | both_sides | evolucao |
| `lens-25` | 7 | `lens-19` | 7 | both_sides | custo |
| `lens-26` | 8 | `lens-15` | 0 | both_sides | oportunidades |
| `lens-27` | 3 | `lens-22` | 3 | both_sides | sistemas |
| `lens-28` | 1 | `lens-03` | 3 | both_sides | dados |
| `lens-28` | 1 | `lens-16` | 1 | both_sides | risks |
| `lens-29` | 5 | `lens-21` | 6 | both_sides | harness — RAG content |
| `lens-30` | 8 | `lens-05` | 5 | both_sides | experiencia |
| `lens-31` | 5 | `lens-06` | 5 | both_sides | UI macro — clients alimentam decisao de sub-DS |
| `lens-31` | 5 | `lens-07` | 5 | both_sides | componentes — hierarquia por sub-DS |
| `lens-31` | 5 | `lens-25` | 7 | both_sides | release |
| `lens-32` | 8 | `impl-reviewer` | — | external_endpoint | finding `static_quality_threshold_violation` |
| `lens-32` | 8 | `lens-17` | 6 | downstream_only | trend dashboard |
| `lens-32` | 8 | `lens-25` | 7 | downstream_only | gates CI configurados |
| `lens-32` | 8 | `lens-27` | 3 | downstream_only | ownership |

## Arestas intra-onda (a ordem interna que cada onda herda)

| Onda | Origem | Destino |
|---|---|---|
| 0 | `lens-02` | `lens-15` |
| 0 | `lens-15` | `lens-24` |
| 0 | `lens-24` | `lens-02` |
| 0 | `lens-24` | `lens-15` |
| 1 | `lens-20` | `lens-16` |
| 1 | `lens-20` | `lens-28` |
| 1 | `lens-28` | `lens-16` |
| 2 | `lens-01` | `lens-04` |
| 2 | `lens-01` | `lens-11` |
| 2 | `lens-04` | `lens-11` |
| 3 | `lens-22` | `lens-03` |
| 3 | `lens-22` | `lens-14` |
| 3 | `lens-22` | `lens-27` |
| 3 | `lens-27` | `lens-22` |
| 4 | `lens-10` | `lens-12` |
| 4 | `lens-12` | `lens-10` |
| 5 | `lens-05` | `lens-06` |
| 5 | `lens-05` | `lens-07` |
| 5 | `lens-05` | `lens-29` |
| 5 | `lens-05` | `lens-31` |
| 5 | `lens-06` | `lens-07` |
| 5 | `lens-31` | `lens-06` |
| 5 | `lens-31` | `lens-07` |
| 6 | `lens-13` | `lens-17` |
| 6 | `lens-13` | `lens-21` |
| 6 | `lens-21` | `lens-17` |
| 7 | `lens-23` | `lens-19` |
| 7 | `lens-23` | `lens-25` |
| 7 | `lens-25` | `lens-19` |

> Aresta intra-onda é a que **ordena as lentes dentro de uma mesma rodada**.
> Onda sem aresta intra-onda tem lentes mutuamente independentes — o que é
> informação, não ausência.

## Arestas sem reciprocidade

Nenhuma. Toda aresta lente → lente é declarada pelos dois lados.

