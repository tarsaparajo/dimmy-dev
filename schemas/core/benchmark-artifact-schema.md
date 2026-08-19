# Schema: core/benchmark/ — Competitive Benchmark Artifact

**Tipo:** Schema canonico para artefatos materializados pelo agente `benchmark-writer` em `core/benchmark/`.
**Introduzido em:** v1.129.0
**Consumidor primario:** `benchmark-writer` (escritor); `/canonize` (quando o operador canoniza a sintese ou um dossie); apos canonizacao — **primarias** `lens-24-positioning`, `lens-15-opportunities`, `lens-02-requirements`; **secundarias (gated)** `lens-09-variability`, `lens-19-cost`, `lens-12-integrations`; `market-positioning-authority` e `gtm-growth-authority` do Product Tribunal como insumo de primeira ordem; `/launch-strategy` como entrada de recorte.
**Skill de metodologia:** `skills/benchmark-method/SKILL.md` (fonte da verdade: as quatro fases, o catalogo de dimensoes, a disciplina de fonte, o vocabulario de veredito, os anti-padroes).

---

## Natureza (o que distingue este artefato)

Benchmark e a **investigacao datada e com fonte do MERCADO**, confrontada com o produto. Ele **olha para fora** — e essa e a fronteira que evita duplicar tres capacidades vizinhas:

- **vs `market-positioning-authority` (Product Tribunal):** aquela **critica** a visao pela lente do mercado com o que ja sabe; esta **vai olhar**, em tempo real, e produz a evidencia. O dossie e insumo de primeira ordem para a autoridade.
- **vs `product-defense`:** aquele **argumenta a favor** do produto (tese, objecoes, lexico); este **investiga terceiros**.
- **vs `completeness-audit`:** aquele detecta o essencial-mas-ausente **dentro** do substrato; este compara o substrato **com o que existe fora**.
- **vs as lentes (P3):** `non_binding_upstream`. Alimenta a modelagem e os gates; nunca preenche eixo de lente nem decide roadmap.

---

## Anatomia da pasta

```
core/benchmark/
├── README.md                                   # benchmark_readme — o estado da pipeline
├── _recon.md                                   # benchmark_recon — o registro (RECONNAISSANCE_PROTOCOL)
├── {target-id}/
│   └── benchmark-{run-id}/
│       ├── _dossier.md                         # benchmark_dossier — a investigacao do alvo
│       └── _stack-signals.md                   # benchmark_stack_signals (opcional)
└── _synthesis-{run-id}/
    └── _synthesis.md                           # benchmark_synthesis — grafo + veredito
```

O `_recon.md` e o `README.md` sao **estaveis e mutaveis** (o registro evolui de estado). Os dossies e a sintese sao **rodadas datadas imutaveis**.

---

## Header canonico (frontmatter obrigatorio)

Todo arquivo em `core/benchmark/**/*.md` declara header especializado. O hook `brain_reverse_link_hook.py` trata `canonical_topic = parts[0]` apos `core/` **sem remap** (`benchmark` ja e um identificador valido) e **nao re-injeta** o header base.

```yaml
---
core_artifact_id: "benchmark-{target-id|synthesis}-{run-id}-{file_kind}-{nanoid-curto}"
canonical_topic: "benchmark"                     # sem remap (v1.129.0+)
file_kind: "benchmark_readme | benchmark_recon | benchmark_dossier | benchmark_synthesis | benchmark_stack_signals"
benchmark_run_id: "2026-08-19T14-32-09Z"         # fs-safe: get_timestamp.py --fs-safe
universe_source: "briefing | core/product-vision/"   # o substrato varrido — nunca implicito
non_binding_upstream: true                       # invariante — os gates congelam, nao este dossie
immutable_run: true                              # dossie e sintese; o _recon.md e o README sao estaveis
superseded_items: []                             # [{item_ref, superseded_by: "_errata.md#{ancora}"}]
# --- campos so em benchmark_dossier ---
benchmark_target:
  target_id: "billing-model"
  title: "..."
  source_anchor: "core/product-vision/...#secao"
competitors_examined: []                         # os nomes efetivamente investigados NESTA rodada
relates_to: []                                   # [{target_id, relation, note}] — as arestas
opportunity_cards: []                            # P0/P1/P2 no formato do card do Deepen
deferred_axes: []                                # eixo de DAG -> deferido, NAO decidido
not_runnable_reason: null                        # obrigatorio quando a pesquisa web nao pode rodar
# --- campos so em benchmark_synthesis ---
verdicts: []                                     # [{target_id, verdict, evidence_anchor}]
targets_enumerated: 0                            # derived:from=_recon.md#targets
targets_with_dossier: 0                          # derived — as DUAS contagens, nunca uma
---
```

---

## O registro de reconhecimento — `_recon.md`

Segue integralmente `_core/RECONNAISSANCE_PROTOCOL.md`. O bloco `recon:` canonico, com o catalogo de `kind` de benchmark (**semente, nao gaiola**): `competitor_scan` (o unico `expands_into: true`), `pricing_model`, `feature_decomposition`, `micro_feature_inventory`, `delivery_model`, `positioning`, `maturity_signal`, `gap_probe`, `innovation_opportunity`, `constraint_probe`, `switching_cost_probe`, `integration_surface`.

Extensao propria do benchmark — o roster **por alvo**, materializado na segunda passada:

```yaml
    # dentro de recon.targets[]
      competitors:
        - name: string
          why_this_one: string        # o criterio que o colocou ali
          kind: incumbent | challenger | adjacent | substitute
          sources: [string]
      expansion_degraded: boolean     # true quando o roster saiu sem rede
      expansion_degraded_reason: string | null
```

**`kind: adjacent | substitute` nao e enfeite.** O concorrente que nao se chama concorrente — a planilha, o processo manual, o produto de outra categoria que resolve o mesmo *job* — costuma ser quem de fato disputa a adocao. *Um roster so de rivais nominais mede a categoria, nao o problema.*

---

## A disciplina de fonte (o que separa dossie de folclore)

Toda afirmacao sobre concorrente, no corpo do dossie, e ancorada num bloco:

```yaml
claims:
  - claim: string
    competitor: string
    source_url: string               # a PAGINA, nunca a busca
    observed_at: string              # ISO-8601 — a data da OBSERVACAO
    confidence: high | medium | low
    confidence_rationale: string | null    # obrigatorio quando `low`
```

> **Preco e capacidade ENVELHECEM.** Um plano observado hoje pode estar errado em tres meses; uma capacidade *"que ninguem tem"* pode ter sido lancada semana passada. **Sem a data, o dossie vira folclore** — e folclore com aparencia de pesquisa e pior que pesquisa nenhuma, porque decide.

A afirmacao de **ausencia** sobre o mercado carrega, alem do acima:

```yaml
absence_claims:
  - claim: string                    # "nenhum concorrente faz X"
    absence_command: string          # a busca que a produziu
    absence_measured_at: string
    absence_universe_size: integer   # contra quantos concorrentes foi conferida
    counter_test: string             # a prova de que a busca ENCONTRA o caso quando ele existe
```

E o `_core/ABSENCE_CLAIM_PROTOCOL.md` estendido a afirmacao **positiva** sobre terceiro, mais o contra-teste do discriminador (`_core/INSTRUMENT_CONTRACT.md` §5).

---

## Regras de validacao

1. **`universe_source` e `universe_size` declarados** no `_recon.md`. Registro sem denominador -> `recon_universe_undeclared`.
2. **Toda linha `competitor_scan` nasce `expands_into: true`** e so vira `answered` na passada 2+. Concorrente nomeado na passada 1 -> `benchmark_competitor_premature`.
3. **Todo `claim` sobre concorrente tem `source_url` E `observed_at`.** Faltando qualquer um -> `benchmark_claim_unsourced` (`high`).
4. **Toda `absence_claim` tem `absence_command` + `absence_universe_size` + `counter_test`.** Faltando -> `benchmark_absence_undenominated` (`high`).
5. **`relates_to[]` preenchido ou declarado vazio com razao.** Um alvo que nao se relaciona com nenhum outro e raro e merece a frase.
6. **Nenhum produto de infraestrutura no corpo** do dossie — vai para `_stack-signals.md`. Violacao -> `stack_leak_in_body`.
7. **Todo veredito da sintese tem `evidence_anchor`** apontando um dossie. Veredito sem evidencia -> `benchmark_verdict_unevidenced` (`high`).
8. **`whitespace` exige contraprova declarada** (por que ninguem faz). Sem ela -> `benchmark_whitespace_unproven` (`medium`) — *sem a resposta, e `trap` disfarcado de oportunidade.*
9. **As duas contagens na sintese.** `targets_enumerated` e `targets_with_dossier` marcados `derived:from=`; escritos a mao -> `synthesis_count_drift` (`_core/DERIVED_COUNTER_INVARIANT.md`).
10. **Termo do nosso produto vem de `core/ontology/`; termo do concorrente entre aspas como nome deles.** Violacao -> `bare_ambiguous_term` / importacao de vocabulario alheio.
11. **`not_runnable_reason` preenchido impede `delivered`.** *Um dossie sem fonte nao e um dossie ruim: e um dossie que nao existe.*
12. **P15 / P17 / P19** — `.md` com bloco YAML dentro; dossie que cruza 50 kB fragmenta por `## {linha de investigacao}` com `fragment_axis` declarado.

---

## Findings emitidos

| Finding | Severidade | Quando |
|---|---|---|
| `benchmark_claim_unsourced` | `high` | afirmacao sobre concorrente sem `source_url` ou `observed_at` |
| `benchmark_absence_undenominated` | `high` | *"ninguem faz X"* sem comando, denominador ou contra-teste |
| `benchmark_verdict_unevidenced` | `high` | veredito da sintese sem ancora num dossie |
| `benchmark_competitor_premature` | `medium` | concorrente nomeado na primeira passada de recon |
| `benchmark_whitespace_unproven` | `medium` | `whitespace` sem a contraprova de por que ninguem faz |
| `benchmark_canonical_not_consulted` | `medium` | `core/benchmark/` canonizado e nao lido por quem deveria (registro C do `canonical_topic`) |
| `benchmark_absent_with_surface` | `low` | o irmao de ausencia: substrato com superficie competitiva declarada e nenhum benchmark |

Mais os herdados do reconhecimento: `recon_universe_undeclared`, `recon_target_uncovered`, `recon_inquiry_unanswered`.

---

## Contraprova obrigatoria

O estado correto sai **calado**. Um dossie com fonte e data em toda afirmacao **nao emite** `benchmark_claim_unsourced`; um `whitespace` com contraprova escrita **nao emite** `benchmark_whitespace_unproven`; um registro completo **nao emite** `recon_target_uncovered`. Um detector que dispara no estado correto deixa de ser controle e vira ruido que treina o operador a ignorar (licao da v1.87.0).

---

## Referencias

- `skills/benchmark-method/SKILL.md` — o metodo.
- `_core/RECONNAISSANCE_PROTOCOL.md` — o registro e as duas passadas.
- `_core/ABSENCE_CLAIM_PROTOCOL.md` — a proveniencia.
- `_core/INSTRUMENT_CONTRACT.md` §5 — o contra-teste do discriminador.
- `_core/DERIVED_COUNTER_INVARIANT.md` — as duas contagens derivadas.
- `_core/ONTOLOGY_PROTOCOL.md` — o nome deles nao vira o nosso.
- `_core/CORE_FOLDER_PROTOCOL.md` — pasta canonica de nome fixo + rodada datada imutavel + errata.
