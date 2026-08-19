---
name: benchmark
description: Competitive Benchmarking (v1.129.0+) — capacidade transversal opt-in que confronta o produto (briefing OU core/product-vision/, a escolha do operador) com o mercado, numa pipeline de quatro fases em turnos separados: R0 reconhecimento (enumera os alvos de benchmark e declara, por alvo, O QUE investigar), R0.5 expansao (resolve as linhas `expands_into` — e AQUI que os concorrentes sao nomeados, por alvo, porque concorrente e resposta e nao pergunta), execucao (um alvo por rodada, com pesquisa web real, precificacao, decupagem de feature, micro-features, modelo de entrega, gaps e oportunidades, mais as arestas para os outros alvos) e sintese (a revisao sobre todos os dossies, com o grafo de correlacoes e o veredito: table-stakes, diferencial, armadilha). Materializa rodadas datadas em core/benchmark/. Pesquisa web e IMPRESCINDIVEL — a skill declara WebSearch/WebFetch. Toda afirmacao sobre concorrente carrega source_url + observed_at + confidence, porque preco e capacidade ENVELHECEM. non_binding_upstream — para na materializacao; o operador canoniza o que quiser.
argument-hint: "[recon [--target=briefing|product-vision] | expand | run | run <target-id> | synthesize | status]"
non_user_invocable: false
protocol_skill_role: public_invocable
allowed-tools: [Read, Write, Edit, Glob, Grep, Bash, WebSearch, WebFetch]
---

# /benchmark — Competitive Benchmarking

## Contexto

O operador quer **confrontar o produto com o mercado** — o que os concorrentes entregam para cada capacidade, como cobram, o que a decupagem deles revela, onde estao os buracos e o que dá para potencializar. Materialização em `core/benchmark/`. `non_binding_upstream`: para na materialização; o operador canoniza o que quiser, quando quiser.

**Por que ele é uma pipeline em quatro fases e não um comando.** Um briefing maduro ou uma visão de produto de vinte mil palavras tem dezenas de capacidades. Investigar todas numa passada só produz uma amostra apresentada como varredura — e a amostra é escolhida pelo que estava mais perto do fim do contexto, não pelo que importa. **O reconhecimento declara o universo antes do trabalho** (`_core/RECONNAISSANCE_PROTOCOL.md`), e a execução percorre alvo a alvo, cada um com o orçamento de atenção inteiro.

## As quatro fases (cada uma em turno separado)

### R0 — `recon`: enumerar os alvos e declarar o que investigar

Varre o alvo (`--target=briefing` ou `--target=product-vision`; default: briefing quando existe) e materializa `core/benchmark/_recon.md`.

Cada **alvo de benchmark** é uma capacidade, feature, modelo de cobrança ou superfície que faz sentido confrontar. Por alvo, as **linhas de investigação** — livres, semeadas pelo catálogo de `benchmark-method`:

| `kind` | O que a linha pergunta |
|---|---|
| `competitor_scan` | **`expands_into: true`** — *quem* serve esta capacidade no mercado |
| `pricing_model` | como se cobra por isto (unidade, faixa, gatilho de upgrade) |
| `feature_decomposition` | em que sub-capacidades o mercado quebra isto |
| `micro_feature_inventory` | as micro-features que ninguém anuncia e todo mundo tem |
| `delivery_model` | como isto é entregue (self-serve, assistido, API, marketplace) |
| `positioning` | como o mercado **nomeia** e vende isto |
| `maturity_signal` | há quanto tempo existe, quão consolidado está |
| `gap_probe` | o que **ninguém** resolve bem, e por quê |
| `innovation_opportunity` | onde há espaço para fazer diferente e melhor |
| `constraint_probe` | que restrição (regulatória, técnica, econômica) molda as soluções |

**Termina no human-gate do registro**: `universe_size`, a lista com prioridade, e o operador confirma, reprioriza e dispensa.

### R0.5 — `expand`: nomear os concorrentes, por alvo

Segunda passada de reconhecimento (`survey_pass: 2`). Resolve as linhas `expands_into` — **e é aqui, e só aqui, que os concorrentes são nomeados**.

> **Por que isto é uma fase e não um passo.** *"Identificar quem serve esta capacidade"* **não é uma resposta: é um gerador de perguntas.** Tentar identificar e investigar na mesma passada é precisamente o que trunca — a lista é longa, o orçamento é finito, e o que sobra é uma amostra apresentada como varredura.

**Concorrentes são POR ALVO, e diferentes entre alvos.** Quem lidera o modelo de cobrança raramente é quem lidera a decupagem da feature; quem é referência numa superfície pode nem existir na outra. Um roster único para o produto inteiro é uma abstração falsa que empobrece todos os alvos ao mesmo tempo — e **diversificar é parte do método**, não acaso.

O resultado alimenta o registro: cada alvo passa a ter `competitors[]` com nome, `why_this_one` (o critério que o colocou ali) e as fontes onde procurar.

### Execução — `run`: um alvo por rodada

Percorre o registro executando **um alvo por invocação**, com **pesquisa web real**, e materializa `core/benchmark/{target-id}/benchmark-{run-id}/` — o **dossiê** do alvo.

O dossiê responde as linhas do registro e declara as **arestas** (`relates_to[]`): como este alvo se correlaciona com os outros — o que ele pressupõe, o que ele habilita, com o que ele compete por atenção do usuário ou por orçamento de engenharia.

### Síntese — `synthesize`: a revisão sobre todos os dossiês

Depois que os alvos `P0` fecharam, produz `core/benchmark/_synthesis-{run-id}/` — o grafo de correlações montado a partir dos `relates_to[]` e o **veredito** por alvo: `table_stakes` (sem isto o produto não entra na conversa), `differentiator` (aqui há vantagem defensável), `parity_sufficient` (empatar basta), `trap` (o mercado faz e não deveria) e `whitespace` (ninguém faz, e há razão para fazer).

**A síntese não decide o roadmap.** Ela entrega o veredito com evidência; o recorte é do operador, e o lugar dele é o `/launch-strategy` e os gates.

## A disciplina de fonte (obrigatória, e é o que separa dossiê de folclore)

Toda afirmação sobre concorrente carrega **`source_url` + `observed_at` + `confidence`**.

> **Preço e capacidade ENVELHECEM.** Um plano de preços observado hoje pode estar errado em três meses; uma capacidade "que ninguém tem" pode ter sido lançada semana passada. *Sem a data, o dossiê vira folclore* — e folclore com aparência de pesquisa é pior que pesquisa nenhuma, porque decide.

É o `_core/ABSENCE_CLAIM_PROTOCOL.md` aplicado à afirmação **positiva** sobre terceiro: o protocolo exige comando, data e universo de toda afirmação de ausência; aqui, a afirmação positiva sobre o mercado exige a fonte, a data e a confiança.

**E a afirmação de ausência sobre o mercado é a mais perigosa de todas:** *"nenhum concorrente faz X"* é a frase que vira diferencial no pitch, e é exatamente a que envelhece sem avisar. Ela carrega `absence_command` (a busca que a produziu), `absence_measured_at` e o roster contra o qual foi conferida.

## Instruções

Interpretar o argumento:

- **`recon [--target=briefing|product-vision]`** (default sem args): fase R0. Materializa o registro e **para** no human-gate.
- **`expand`**: fase R0.5. Resolve as linhas `expands_into`, nomeando concorrentes por alvo. Para no human-gate do roster.
- **`run [<target-id>]`**: executa um alvo (o próximo `P0` `pending`, ou o nomeado). **Um por invocação.**
- **`synthesize`**: a revisão sobre os dossiês fechados. Reporta **as duas contagens** antes de sintetizar: *"N alvos enumerados, M com dossiê"* — sintetizar sobre metade do registro é legítimo e **precisa ser declarado**.
- **`status`**: o estado da pipeline — fase corrente, contagens, alvos pendentes por prioridade.

## Regras

- **Pesquisa web é imprescindível, e a ausência dela é declarável.** Quando a busca não puder rodar (sem rede, sem resultado utilizável), o dossiê registra `not_runnable_reason` e o alvo **não** é marcado `delivered`. *Um dossiê sem fonte não é um dossiê ruim: é um dossiê que não existe.*
- **Não decide roadmap.** `non_binding_upstream`. A síntese entrega veredito com evidência; recortar é do operador.
- **Não copia concorrente.** O veredito `trap` existe justamente porque *"o mercado faz"* não é argumento — e a decupagem alheia é insumo para entender o problema, não gabarito.
- **Cego a stack.** Tecnologia observada no concorrente vai para `_stack-signals.md` como sinal não-vinculante ao Stack Gate; o corpo do dossiê fala de **capacidade**, não de produto de infraestrutura.
- **Escrita ubíqua.** Consulta `core/ontology/` antes de nomear; o termo do **nosso** produto é o do registro, e o termo do concorrente entra entre aspas como o **nome deles**. Confundir os dois importa o vocabulário do concorrente para dentro do nosso domínio.
- **Para na materialização.** `pointed_from_briefing: false`; sugere `/canonize core/benchmark/`. O operador decide o que canonizar.

## Comandos de exemplo

```
/benchmark recon --target=briefing   # enumera os alvos e o que investigar
/benchmark expand                    # nomeia os concorrentes, por alvo
/benchmark run                       # um alvo por rodada, com pesquisa web
/benchmark synthesize                # o grafo de correlacoes + o veredito
/benchmark status                    # as duas contagens
```

## Pré-condições

- Briefing populado **ou** `core/product-vision/` materializado.
- Acesso à web disponível para `run` (o `recon` e o `expand` funcionam sem — o `expand` degrada para os concorrentes que o substrato já cita, e **declara** a degradação).

## Referências

- `skills/benchmark-method/SKILL.md` — o método (catálogo de dimensões, disciplina de fonte, anti-padrões).
- `_core/RECONNAISSANCE_PROTOCOL.md` — o registro e as duas passadas.
- `_core/ABSENCE_CLAIM_PROTOCOL.md` — a disciplina de fonte e a afirmação de ausência sobre o mercado.
- `_core/ONTOLOGY_PROTOCOL.md` — o vocabulário; o nome deles não vira o nosso.
