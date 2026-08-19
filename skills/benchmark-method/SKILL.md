---
name: benchmark-method
description: "Skill protocolar canonica (v1.129.0+) da metodologia do Competitive Benchmarking — a pipeline de quatro fases (R0 reconhecimento, R0.5 expansao de concorrentes, execucao por alvo com pesquisa web, sintese com veredito), o catalogo de dimensoes de investigacao, a disciplina de fonte (source_url + observed_at + confidence, porque preco e capacidade ENVELHECEM), o vocabulario de veredito (table_stakes | differentiator | parity_sufficient | trap | whitespace) e os anti-padroes. Consumida internamente por benchmark-writer. NAO invocavel diretamente. Reusa o RECONNAISSANCE_PROTOCOL (registro e duas passadas), o ABSENCE_CLAIM_PROTOCOL (a afirmacao sobre terceiro envelhece) e a doutrina do Deepen (P0/P1/P2, card) como BIBLIOTECA."
non_user_invocable: true
protocol_skill_role: internal_canonical_reference
---

# Skill Protocolar — Benchmark Method

**Tipo:** Skill protocolar interna, nao invocavel diretamente.
**Consumidor primario:** `benchmark-writer` (agente transversal de briefing).
**Biblioteca reusada (nao forkada):** `_core/RECONNAISSANCE_PROTOCOL.md` (o registro e as duas passadas), `_core/ABSENCE_CLAIM_PROTOCOL.md` (proveniencia da afirmacao), `skills/deepen-opacity-classes/SKILL.md` (regua P0/P1/P2 + card).
**Skills irmas (fronteira declarada):** `market-positioning-authority` e `gtm-growth-authority` (as autoridades do Product Tribunal), `product-defense-method` (a defesa verbal).

---

## 1. Filosofia canonica

O **Benchmark** olha o produto e pergunta: **"o mercado ja resolve isto, e como?"**. Ele **investiga** — nao critica, nao desenha, nao decide. Produz **evidencia datada e com fonte** sobre o que existe fora, para que a decisao de produto seja tomada com o mapa na mao.

**A fronteira que evita duplicar tres capacidades vizinhas:**

| Eixo | **Benchmark** | `market-positioning-authority` (Tribunal) | `product-defense` |
|---|---|---|---|
| **Verbo** | **investiga** o mercado | **critica** a visao pela lente do mercado | **argumenta** a favor do produto |
| **Insumo** | a web, em tempo real | o substrato ja materializado | o briefing + a visao |
| **Saida** | dossies com fonte + veredito por alvo | achados adversariais ancorados | tese, objecoes, lexico |
| **Momento** | opt-in, a qualquer altura pre-modelagem | loop de critica antes de `/canonize` | primeiro passo do grupo de Design |

A autoridade do Tribunal pergunta *"esta visao ignora que moat?"* usando o que ela sabe; o Benchmark **vai olhar**. Sao complementares: o dossie do Benchmark e insumo de primeira ordem para a autoridade.

---

## 2. Alvo + namespace

- **Alvo:** o **briefing** (default, quando populado) ou `core/product-vision/` — a escolha do operador via `--target`.
- **Litmus de alvo de benchmark:** entra a capacidade, feature, modelo de cobranca ou superficie que **existe no mercado de alguma forma** e cuja comparacao muda decisao. **Nao entra** o que e puramente interno (uma escolha de particao de modulo), nem o que e obviamente commodity sem trade-off (autenticacao por e-mail e senha).

  O sinal: *se saber como os outros fazem nao mudaria nenhuma decisao, nao e alvo.*

- **Namespace per-alvo:** `core/benchmark/{target-id}/benchmark-{run-id}/`. O registro `_recon.md` e a sintese `_synthesis-{run-id}/` vivem na raiz do tema.

---

## 3. As quatro fases

### R0 — Reconhecimento

Enumera os alvos e, **por alvo**, as linhas de investigacao. Catalogo de `kind` — **semente, nao gaiola**:

| `kind` | A pergunta | `expands_into` |
|---|---|---|
| `competitor_scan` | *quem* serve esta capacidade | **sim** |
| `pricing_model` | como se cobra (unidade, faixa, gatilho de upgrade, free tier) | nao |
| `feature_decomposition` | em que sub-capacidades o mercado quebra isto | nao |
| `micro_feature_inventory` | as micro-features que ninguem anuncia e todo mundo tem | nao |
| `delivery_model` | self-serve, assistido, API, marketplace, servico | nao |
| `positioning` | como o mercado **nomeia** e vende isto | nao |
| `maturity_signal` | ha quanto tempo existe, quao consolidado esta | nao |
| `gap_probe` | o que **ninguem** resolve bem, e por que | nao |
| `innovation_opportunity` | onde ha espaco para fazer diferente **e melhor** | nao |
| `constraint_probe` | que restricao (regulatoria, tecnica, economica) molda as solucoes | nao |
| `switching_cost_probe` | o que prende o cliente no incumbente | nao |
| `integration_surface` | com o que os concorrentes se integram, e o que isso revela do fluxo real | nao |

**O agente le a natureza do alvo e escreve as linhas dele.** Um alvo de cobranca pede `pricing_model`, `switching_cost_probe` e `positioning`; um alvo de capacidade tecnica pede `feature_decomposition`, `micro_feature_inventory` e `constraint_probe`. *Um formulario identico para todos os alvos produz a mesma passada rasa que o registro existe para evitar.*

### R0.5 — Expansao (os concorrentes)

**Concorrente e RESPOSTA, nao pergunta.** A linha `competitor_scan` diz *"e para descobrir quem serve isto"*; a descoberta acontece **na fase seguinte**, e o resultado **acrescenta linhas ao registro**.

**Por alvo, e diferentes entre alvos.** Quem lidera o modelo de cobranca raramente e quem lidera a decupagem da feature. Um roster unico para o produto inteiro e uma abstracao falsa que **empobrece todos os alvos ao mesmo tempo** — e diversificar e parte do metodo, nao acaso.

Por concorrente: `name`, `why_this_one` (o criterio que o colocou ali — lider de categoria? challenger com abordagem oposta? adjacente que resolve o mesmo job?), `sources[]`.

**Inclui o adjacente e o substituto.** O concorrente que nao se chama concorrente — a planilha, o processo manual, o produto de outra categoria que resolve o mesmo *job* — costuma ser o que de fato disputa a adocao. *Um roster so de rivais nominais mede a categoria, nao o problema.*

### Execucao — um alvo por rodada

Pesquisa web real. Para cada linha `open` do alvo: buscar, ler, extrair, **e registrar a fonte**. Ao fim, o dossie declara:

- as respostas por linha, com `source_url` + `observed_at` + `confidence`;
- **`relates_to[]`** — as arestas para os outros alvos: o que este pressupoe, o que ele habilita, com o que ele compete por atencao do usuario ou por orcamento de engenharia;
- **`opportunity_cards[]`** — as oportunidades de potencializar, no formato do card do Deepen (Onde / Decisao aberta / Opcoes / Recomendacao / Custo de deixar aberto);
- **`_stack-signals.md`** quando a investigacao revelar tecnologia — sinal nao-vinculante ao Stack Gate.

### Sintese

O grafo de correlacoes (montado dos `relates_to[]`) + o **veredito por alvo**:

| Veredito | Significa | O que a decisao deve fazer |
|---|---|---|
| `table_stakes` | sem isto o produto nao entra na conversa | **incluir**, e nao gastar diferenciacao aqui |
| `differentiator` | ha vantagem defensavel | **investir**, e proteger o que a torna defensavel |
| `parity_sufficient` | empatar basta | fazer o suficiente e parar |
| `trap` | o mercado faz e **nao deveria** | **nao copiar** — e registrar por que |
| `whitespace` | ninguem faz, e ha razao para fazer | tratar como aposta, com a premissa nomeada |

**`trap` e `whitespace` sao os dois vereditos que justificam a capacidade existir.** Sem eles, o benchmark vira lista de features a copiar — e *"o mercado faz"* nunca foi argumento. `whitespace` exige a **contraprova**: por que ninguem faz? Se a resposta e *"porque nao da certo"*, e `trap` disfarcado.

---

## 4. A disciplina de fonte

Toda afirmacao sobre concorrente carrega:

```yaml
claim: string
source_url: string          # a pagina, nao a busca
observed_at: string         # ISO-8601 — a data da OBSERVACAO
confidence: high | medium | low
confidence_rationale: string | null   # obrigatorio quando `low`
```

> **Preco e capacidade ENVELHECEM.** Um plano observado hoje pode estar errado em tres meses; uma capacidade *"que ninguem tem"* pode ter sido lancada semana passada. **Sem a data, o dossie vira folclore** — e folclore com aparencia de pesquisa e pior que pesquisa nenhuma, porque decide.

**A afirmacao de AUSENCIA sobre o mercado e a mais perigosa.** *"Nenhum concorrente faz X"* e a frase que vira diferencial no pitch, e e exatamente a que envelhece sem avisar. Ela carrega, alem do acima:

```yaml
absence_command: string          # a busca que a produziu
absence_measured_at: string
absence_universe_size: integer   # contra quantos concorrentes foi conferida
```

E o **contra-teste do discriminador** (`_core/INSTRUMENT_CONTRACT.md` §5): a busca que sustenta *"ninguem faz"* precisa **encontrar** o caso quando ele existe. Buscar o nome que so o nosso produto usa e confirmar a si mesmo.

---

## 5. Regua de prioridade + human-gate

- **Gate do registro (R0):** `universe_size` + lista com prioridade. O operador confirma, reprioriza, dispensa (`waived` + razao).
- **Gate do roster (R0.5):** os concorrentes por alvo, com `why_this_one`. O operador acrescenta o que sabe e remove o que nao serve — *ele conhece o mercado dele*.
- **Cards P0** — oportunidades que sao decisao de produto aberta reusam o card do Deepen. Batchable.

---

## 6. Materializacao (rodadas datadas per-alvo; para na materializacao)

- `core/benchmark/` na primeira invocacao + `README.md` do topico + `_recon.md`.
- Por alvo: `core/benchmark/{target-id}/benchmark-{run-id}/` com `_dossier.md` (file_kind `benchmark_dossier`) e, quando houver, `_stack-signals.md`.
- A sintese: `core/benchmark/_synthesis-{run-id}/` com `_synthesis.md` (file_kind `benchmark_synthesis`).
- Run-id fs-safe via `python3 hooks/get_timestamp.py --fs-safe`.
- Se o dossie cruzar 50 kB, fragmenta por **P19** (`fragment_axis: "## {linha de investigacao}"`).
- **Para na materializacao:** `pointed_from_briefing: false`; sugere `/canonize`. O operador decide.

---

## 7. Verificacao + anti-padroes

**Verificacao mecanica (antes de fechar um dossie):**
- Toda afirmacao sobre concorrente tem `source_url` **e** `observed_at`.
- Toda afirmacao de **ausencia** tem `absence_command` + `absence_universe_size` + contra-teste.
- `relates_to[]` preenchido (ou declarado vazio com razao — um alvo que nao se relaciona com nenhum outro e raro e merece a frase).
- Nenhum **produto de infraestrutura no corpo** (vai para `_stack-signals.md`).
- Termo do **nosso** produto vem de `core/ontology/`; termo do concorrente entra entre aspas como **nome deles**.

**Anti-padroes:**

- **Concorrente na primeira passada.** Enumerar e investigar juntos trunca — a lista e longa, o orcamento e finito, e o que sobra e amostra apresentada como varredura. Mitigacao: `expands_into` + fase R0.5.
- **Roster unico para o produto inteiro.** Empobrece todos os alvos ao mesmo tempo. Mitigacao: concorrentes **por alvo** (Secao 3).
- **So rivais nominais.** O concorrente que nao se chama concorrente — a planilha, o processo manual, o produto de outra categoria — costuma ser quem de fato disputa a adocao. *Um roster so de rivais nominais mede a categoria, nao o problema.*
- **Afirmacao sem data.** Vira folclore. Mitigacao: Secao 4.
- **"Ninguem faz" sem denominador.** A frase mais perigosa do dossie. Mitigacao: `absence_universe_size` + contra-teste.
- **Lista de features a copiar.** *"O mercado faz"* nunca foi argumento. Mitigacao: os vereditos `trap` e `whitespace`.
- **`whitespace` sem contraprova.** Se ninguem faz, **por que**? Sem a resposta, e `trap` disfarcado de oportunidade.
- **Importar o vocabulario do concorrente.** O nome deles nao vira o nosso. Mitigacao: `core/ontology/` + aspas.
- **Decidir roadmap.** `non_binding_upstream` — a sintese entrega veredito; recortar e do operador (`/launch-strategy` e os gates).

---

## 8. Referencias cruzadas canonicas

- `_core/RECONNAISSANCE_PROTOCOL.md` — o registro, as duas passadas, as duas contagens.
- `_core/ABSENCE_CLAIM_PROTOCOL.md` — a proveniencia; aqui aplicada tambem a afirmacao **positiva** sobre terceiro.
- `_core/INSTRUMENT_CONTRACT.md` §5 — o contra-teste do discriminador.
- `_core/ONTOLOGY_PROTOCOL.md` — o nome deles nao vira o nosso.
- `skills/deepen-opacity-classes/SKILL.md` — o card P0/P1/P2.
- `skills/market-positioning-authority/SKILL.md` — a autoridade que **critica** com o que sabe; este **vai olhar**.
