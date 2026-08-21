# Schema: Log de Bugs/Fixes

**Tipo:** Schema de saida estruturada
**Consumidores:** evolving-bugfix agent, impl-reviewer, skill /fix
**Fase:** Implementing, Evolving
**Localizacao:** {project-slug}-brain/evolution/bug-log.md
**Catalogo canonico de EdgeType:** `schemas/_graph/edge-schema.md` (Secao "Catalogo de Tipos") — fonte unica para todos os valores aceitos em `manual_edges[].type`.

---

## Estrutura

```yaml
---
id: bug-log
schema_version: "1.0"
project_slug: "{project-slug}"
last_updated: "{ISO-8601}"
total_entries: derivado   # v1.105.0+ — era MANUAL, e defasou: 31 declarado
                          #   contra 59 no disco, congelado por tres dias. O
                          #   numero e a primeira coisa que alguem le para
                          #   decidir se o log esta sendo mantido — e ele
                          #   dizia que estava, com metade das entradas.
                          #   Derivado por `len()` no rebuild, como a v1.34.0
                          #   ja fez com os contadores do SDD.

# Lastro de track ativa no momento do registro (Princípio 11 — Active Track Gating).
# Apenas para o cabecalho do bug-log; cada `entries[].active_track` registra a track
# em que o bug foi observado, permitindo filtragem branch vs trunk.
active_track:
  type: trunk | branch
  branch_slug: string | null

# Frontmatter Padrao do Grafo (referenciar schemas/_graph/edge-schema.md + schemas/_graph/graph-snapshot-schema.md)
sources: []                       # geralmente vazio — bugs vem do mundo, nao do Brain
consumers: []                     # back-filled pelo brain-map — lentes/specs atualizadas via Rota 4
manual_edges: []                  # cada bug pode declarar invalidates/derived_from/depends_on de artefatos do Brain afetados pela causa-raiz
# OBRIGATORIO em v0.10.0+: para CADA entry com brain_impact.brain_update_needed: true,
# uma entrada correspondente em manual_edges[] apontando o brain_update_ref.
# Type: derived_from quando a entrada do bug origina atualizacao em lente/spec;
#       invalidates quando o bug invalida regra/cenario previo.
# Exemplo:
#   - to: "modeling/wave-2/lens-04-behavior.md#cenario-checkout-falha-pix"
#     type: derived_from
#     rationale: "BUG-042 revelou que o cenario nao previa fallback de PIX indisponivel"
#     target_section: "#cenario-checkout-falha-pix"
---
```

> **Nota sobre o grafo.** Bugs alimentam o grafo via `manual_edges` (declarando o que invalidaram ou de onde derivaram). `consumers` e back-filled — quando uma lente/spec e atualizada por Rota 4, o `brain-map` adiciona edge `derived_from` apontando para a entrada do bug-log.

## Entradas do Log

```yaml
entries:
  - entry_id: string              # identificador unico (ex: "BUG-001")
    date: "{ISO-8601}"            # data de registro
    severity: critical | high | medium | low
    status: open | investigating | fixing | fixed | verified | wont_fix

    active_track:                 # v0.8.2+ — track em que o bug foi observado/registrado
      type: trunk | branch
      branch_slug: string | null  # preenchido se type=branch

    description: string           # descricao do bug
    reproduction_steps: string[]  # passos para reproduzir
    expected_behavior: string     # comportamento esperado
    actual_behavior: string       # comportamento observado

    root_cause: string | null     # causa-raiz identificada
    root_cause_category: logic | data | integration | concurrency | config | dependency | design | stochastic | spec_divergence | other | null
                                  # stochastic (v1.51.0+): defeito de componente estocastico/LLM — reproduz de forma
                                  # intermitente, saida fora do contrato de output, degradacao de qualidade do agente
                                  # spec_divergence (v1.58.0+): a causa e a spec/modelagem errada, nao o codigo — o fix
                                  # roteia pela Rota 4 (atualizar Brain), nao por patch local. TAXONOMIA CANONICA UNICA:
                                  # o evolving-bugfix alinha a esta (termos antigos: race_condition->concurrency,
                                  # integration_failure->integration, data_integrity->data, missing_validation->design,
                                  # regression->use related.regression_of + a causa real).

    fix:
      description: string | null  # descricao do fix
      files_changed: string[]     # arquivos alterados
      tests_added: string[]       # testes adicionados
      commit_ref: string | null   # hash do commit
      pr_ref: string | null       # numero/URL do PR

    golden_dataset_push:          # (v1.51.0+) null exceto quando root_cause_category == stochastic
      candidate: boolean          # o caso falho deve virar caso de golden dataset (regressao)
      golden_category: regression | adversarial | edge_cases | null  # em qual categoria do golden entra
      dataset_ref: string | null  # path do golden dataset alvo no APP (ex: {slug}-app/evals/datasets/regression.jsonl — lar canonico, P15)
      pushed: boolean             # se o caso ja foi materializado no golden (fecha o loop bug -> eval)

    brain_impact:
      lens_affected: string | null  # lente afetada (ex: "lens-04-behavior")
      brain_update_needed: boolean  # se precisa atualizar artefato do Brain
      brain_update_ref: string | null  # referencia ao artefato atualizado
      propagation_route: "route-4" | null  # rota de propagacao reversa

    brain_propagation:            # (v1.157.0+) o registro da PROPAGACAO executada — o bloco
                                  #   que o evolving-bugfix escrevia desde sempre e o schema
                                  #   nunca declarou (agente e schema afirmando formas diferentes
                                  #   do mesmo log). Preenchido quando a Rota 4 rodou:
      specs_updated: string[]     # specs tocadas pela propagacao
      modeling_flagged: string[]  # lentes marcadas para re-visita
      tasks_affected: string[]    # tasks re-abertas/ajustadas
      golden_dataset_pushed: boolean | null  # espelho de golden_dataset_push.pushed

    related:
      delivery_ref: string | null # delivery afetada
      task_ref: string | null     # task que originou
      regression_of: string | null  # entry_id do bug original (se regressao)
```

---

## Regras de Validacao

1. Todo bug com `status: fixed` deve ter `fix.description`, `fix.files_changed`, e `fix.tests_added` preenchidos.
2. Bugs com `brain_impact.brain_update_needed: true` devem ter `brain_update_ref` preenchido apos atualizacao.
3. Log e append-only — entradas nao sao removidas.
4. `severity: critical` exige atencao imediata e bloqueia outras tasks do mesmo subsistema.
5. Regressoes (`regression_of` preenchido) elevam a severidade em um nivel.
6. **Active track obrigatorio (v0.8.2+).** Toda nova entrada deve ter `active_track` preenchido com a track corrente no momento do registro (resolvido a partir de `metadata.yaml#active_track`). Bugs registrados em branches mantem `active_track.type=branch` mesmo apos a branch ser merged ao trunk — preservando a rastreabilidade historica.
7. **Manual edge obrigatorio para impacto no Brain (v0.10.0+).** Toda entrada com `brain_impact.brain_update_needed: true` exige entrada correspondente em `manual_edges[]` apontando `brain_update_ref` (mesmo path-ancora). Sem `manual_edges[]`, o brain-map nao consegue materializar `derived_from` (bug-log -> lente/spec) e o impacto fica orfão no grafo. **O validador existe desde a v1.157.0** — `bug_brain_impact_unlinked` (`medium`), emitido pelo motor em todo rebuild (funcao `check_bug_brain_impact_links`) e conferido pelo passo da skill `/fix`; de v0.10.0 a v1.156.0 esta frase prometia um validador que nao existia em lugar nenhum (o `/fix` so invocava reverse-link-only e o motor so validava `total_entries`). O "bloqueio de merge" e do `evolving-router`, que passa a ler o aviso.
8. **Push de golden para bug estocastico (v1.51.0+).** Toda entrada com `root_cause_category: stochastic` deve ter `golden_dataset_push` preenchido (nao-null) com `candidate` avaliado. Quando `candidate: true`, `golden_category` e `dataset_ref` obrigatorios — o caso falho vira caso de regressao/adversarial no golden dataset, fechando o loop `bug -> eval` (o `evolving-bugfix` empurra; o `impl-eval-executor` ja consumia `regression.jsonl` derivado de incidentes). `pushed: false` com `candidate: true` e sinal acionavel (`golden_push_pending`) ate o caso ser materializado. Bug estocastico sem `golden_dataset_push` = warning `stochastic_bug_without_golden_assessment`.
9. **Contrato de fechamento e reincidencia (v1.58.0+).** `fixed` e escrito pelo `evolving-bugfix` apos o fix + `fix.tests_added` (regra 1). `verified` e escrito pelo **ciclo de QA** (`qa-orchestrator`), que re-executa o(s) `fix.tests_added` do bug quando o escopo o cobre e confirma verde — o agente/skill que ABRIU o bug (qa-executor, impl-reviewer, operador) nao o promove a `verified` sozinho; `fixing` marca o fix em andamento. `wont_fix` e decisao humana registrada. **Reincidencia:** um bug `verified` (ou `fixed`) que volta a falhar NAO reabre a entrada (log append-only) — gera **nova entrada** com `related.regression_of` apontando a original; a regra 5 eleva a severidade em um nivel, e a nova falha entra em `qa-report#regressions[]`. Enforca o loop bug->fix->verificacao sem deixar o fechamento ambiguo (ate v1.57.0 `fixed`/`verified` nao tinham dono declarado).

## `known_facts[]` x `hypotheses[]` — o que foi MEDIDO e o que se SUSPEITA (v1.125.0+)

Ao registrar um bug aberto, o instinto correto e anotar o que se sabe **e** o que se suspeita. O formato nao separava os dois — e o resultado medido:

> **Registrado:** *"a esteira nao distingue retrato de delta"* — plausivel, ancorada no ADR que declara *"a unica porta de volta e o retrato"*.
>
> **Medido, trinta segundos depois:** o retrato saia com faixa `[0..0]`. A esteira estava certa; ela ancorava num zero que o adaptador entregou.

**A hipotese estava no mesmo bloco que os fatos, com a mesma tipografia.** Quem lesse o bug-log depois — **inclusive quem o escreveu** — a leria como diagnostico.

> *E ha um agravante que a torna perigosa: uma hipotese boa e mais convincente que uma ruim, e portanto mais capaz de encerrar a investigacao antes da medicao.*

```yaml
known_facts:                  # o que foi MEDIDO
  - fact: string
    measured_by: string       # o instrumento que produziu a observacao
hypotheses:                   # SEPARADO, e com estado
  - hypothesis: string
    grounded_in: string       # o ADR/invariante/secao que a fundamenta
    status: untested | confirmed | REFUTED
    refuted_by: string | null # a medicao que a derrubou
```

**`REFUTED` e o valor que importa**, e nao existia em formato nenhum. *Uma hipotese refutada apagada some com a licao; mantida sem estado, mente.*

### A ordem de producao: medir antes de teorizar

O pipeline e rico em leitura — substrato canonico, ADRs, invariantes, ancoras. Um agente com esse material produz hipoteses **muito boas**, e o custo delas e baixo, o que as torna a primeira coisa a fazer. Medido, duas vezes na mesma sessao:

| Caminho | Custo | Resultado |
|---|---|---|
| ler substrato e formar hipotese | ~4 leituras de arquivo | **errada** |
| imprimir o que a fronteira externa entrega | **1 teste de 30 s** | causa exata, em 3 linhas |

**A medicao nao era mais cara. Ela simplesmente nao estava no roteiro.**

> **Antes de formar hipotese sobre comportamento observavel, produza a observacao.** Se o sistema tem fronteira externa — praca, API, provedor —, imprimir o que ela de fato entrega custa minutos e decide o que horas de leitura nao decidem. Registre a observacao em `known_facts[]` **antes** de escrever qualquer `hypothesis`.

*Uma hipotese bem fundamentada e uma medicao de trinta segundos nao sao substitutos uma da outra — e quando discordam, e a medicao que decide.*

### Promocao do instrumento descartavel

O instrumento que resolveu o bug medido **nasceu descartavel** — um teste para imprimir faixas — e foi **promovido a portao** depois, com assercoes. *Um instrumento que encontrou um defeito desta classe uma vez vai encontra-lo de novo quando a fronteira externa mudar.* Nada no fluxo sugeria essa promocao; ela foi decisao de quem estava la. Ao fechar um bug cuja causa estava numa fronteira externa, **propor a promocao** e o passo canonico.

Contrato: `_core/CODE_AS_SUBSTRATE_PROTOCOL.md` §9.
