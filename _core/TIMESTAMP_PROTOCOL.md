# TIMESTAMP_PROTOCOL — Protocolo Canonico de Timestamp (v1.7.0+)

**Tipo:** Protocolo canonico (referenciavel por qualquer agente ou skill)
**Helper:** `hooks/get_timestamp.py`
**Consumidores:** todos os agentes **write-enabled** do plugin (briefing, modeling, gates, sdd, evolving, implementing, quality, transversal).

## Forma fs-safe do run-id (v1.91.0+)

`python3 hooks/get_timestamp.py --fs-safe` emite `2026-05-25T04-18-55Z` — a forma utilizavel como **nome de diretorio**.

**Por que a flag existe.** Toda capacidade de rodada datada precisa dessa forma, e **seis delas a derivavam a mao**, por cirurgia de string descrita em **prosa** dentro de cada skill: trocar `+00:00` por `Z`, depois `:` por `-`. Seis reimplementacoes da mesma regra a partir de uma descricao em linguagem natural, **sem validador de formato em lugar nenhum**.

**E o erro de derivacao e permanente.** Um `:` que sobrou cria uma pasta de rodada com nome fora do canonico — e como **rodadas sao imutaveis por invariante**, nao ha refresh in-place que corrija o nome de uma pasta que nao pode ser reescrita.

Forma canonica (regex): `^\d{4}-\d{2}-\d{2}T\d{2}-\d{2}-\d{2}Z$`.

## Sessao que cruza a meia-noite UTC (v1.91.0+)

O protocolo manda capturar o timestamp **uma vez** no inicio da capacidade e reutiliza-lo. Numa sessao longa que atravesse a meia-noite UTC — e elas acontecem —, o run-id carrega a data **anterior** a da materializacao.

**Isso e correto por desenho:** o run-id identifica a **rodada**, nao o instante de cada gravacao. Fica registrado porque, sem o registro, a divergencia aparente vira algo que alguem "corrige" depois — reescrevendo o nome de uma pasta imutavel.

## Aplicacao default (v1.7.0+)

**Este protocolo aplica-se por default a TODOS os agentes write-enabled do plugin a partir de v1.7.0**, independentemente de o agente cita-lo explicitamente em seu corpo. A regra e normativa: nenhum agente write-enabled pode gravar `last_updated`, `last_modified_at`, `set_at`, `last_activity_at`, `ran_at`, `created_at`, `merged_at`, `archived_at`, `consolidated_at`, `superseded_at` ou qualquer outro campo timestampado canonico **sem ter capturado o valor via `hooks/get_timestamp.py` no inicio da invocacao da skill**.

**Lista canonica de agentes write-enabled abrangidos pela regra default:**

| Categoria       | Agentes                                                                                              |
|-----------------|------------------------------------------------------------------------------------------------------|
| Briefing        | `briefing-ingest`, `briefing-foresight`, `briefing-resolver`                                          |
| Modeling        | as **32 lentes** v1.23.0+ (`lens-01-domain`..`lens-32-static-code-quality`), `decision-axes-gate`, `phase-2-orchestrator`     |
| Gates           | `architecture-gate`, `stack-gate`                                                                     |
| SDD             | `sdd-substrate`, `sdd-slice`, `sdd-planner`, `sdd-stochastic`                                         |
| Evolving        | `evolving-router`, `evolving-feature`, `evolving-bugfix`                                              |
| Implementing    | `impl-orchestrator`, `impl-executor` (`impl-frontend`, `impl-backend`, `impl-reviewer` sao read-only) |
| Quality         | `qa-orchestrator`, `qa-executor` (`spec-reviewer`, `wave-reviewer` gravam relatorio com timestamp)    |
| Transversal     | `project-init`, `brain-map`, `claude-md-generator`, `git-ops`, `migrate-project`, `self-improve`     |

Agentes **read-only** (`gap-radar`, `spec-reviewer`, `wave-reviewer`, `briefing-radar`, `impl-frontend`, `impl-backend`, `impl-reviewer`) tambem aplicam o protocolo **quando gravam relatorios** (em `reviews/`, em `_review.md`, etc.) — read-only refere-se ao corpo modelado, nao a metadados de execucao.

**Como reforco operacional**, agentes podem citar o protocolo em uma linha em sua secao "Contexto de Operacao", mas a ausencia da citacao **nao** dispensa a aplicacao default. O `plugin-coherence-check` (categoria N, v1.7.0+) deteta divergencia entre timestamp gravado e timestamp capturavel via helper, flagando inconsistencia como warning.

**Ancoragem normativa:** este protocolo e referenciado a partir de `_core/ACTIVE_TRACK_RESOLUTION.md` (precondicao implicita de toda operacao write-enabled), garantindo que todo agente que ja le `ACTIVE_TRACK_RESOLUTION` no inicio da invocacao tambem conhece o contrato de timestamp.

---

## Problema que este protocolo resolve

Antes de v1.7.0, agentes inferiam timestamps a partir da data fornecida pelo
system prompt — disponivel apenas em granularidade de **data** (`YYYY-MM-DD`),
nunca com hora real. Documentos gerados em sequencias rapidas na mesma data
recebiam `"2026-05-24T00:00:00Z"` (hora fake `00:00:00`), perdendo a
capacidade de distinguir ordem de modificacoes intra-dia.

Resultado pratico observado: dificuldade em auditar a ordem real de iteracoes
quando varias rodadas aconteciam na mesma data (`iteration_log`,
`last_updated`, `set_at`, `last_consolidated_at`, `ran_at`, etc.).

---

## Solucao canonica

Helper Python local (`hooks/get_timestamp.py`) que imprime UMA linha
ISO-8601 UTC com precisao de segundos derivada do relogio da maquina onde
o plugin esta sendo executado.

```
$ python3 hooks/get_timestamp.py
2026-05-25T04:18:55+00:00
```

**Sem rede. Sem API externa. Sem dependencias.** Custo: < 50ms por chamada.

---

## Contrato de uso (obrigatorio para agentes write-enabled)

### Regra 1 — Uma chamada por invocacao de skill

No **inicio da invocacao da skill** (antes do primeiro `Write`/`Edit`), o
agente executa via Bash:

```bash
python3 {plugin_root}/hooks/get_timestamp.py
```

O resultado (linha unica) e **cacheado no contexto do agente** e reutilizado
para todos os arquivos gravados naquela rodada.

### Regra 2 — NAO chamar por arquivo

Chamar o helper a cada arquivo gravado e **anti-padrao operacional**:
- Infla o numero de chamadas Bash sem ganho semantico (todos os arquivos
  daquela rodada pertencem a mesma "iteracao" do operador).
- Cria divergencia espuria de timestamp dentro da mesma rodada — auditoria
  fica confusa.

A rodada inteira recebe o **mesmo** timestamp. A proxima invocacao de skill
captura novo timestamp.

### Regra 3 — Onde aplicar o timestamp

Campos canonicos que consomem este timestamp:

| Campo                          | Onde vive                                        |
|--------------------------------|--------------------------------------------------|
| `last_updated`                 | frontmatter de briefing, lentes, ADRs, specs     |
| `last_modified_at`             | frontmatter de qualquer artefato versionado      |
| `set_at`                       | `metadata.yaml#active_track.set_at`              |
| `last_activity_at`             | `metadata.yaml#tracks.*.last_activity_at`        |
| `ran_at`                       | reviews (`wave-{N}/_review.md`, spec-reviews)    |
| `created_at`                   | branch-manifest.md, ADRs locais                  |
| `merged_at`                    | branch-manifest.md (em merge)                    |
| Apendice `## Historico de Iteracoes` | timestamps em prosa por entrada           |

Frontmatter YAML usa o timestamp **literal** retornado pelo helper (sem aspas
quando o parser aceita, com aspas para evitar ambiguidade). Prosa narrativa
embute o timestamp em frase descritiva.

### Regra 4 — Auto-migracao de timestamps legados

Quando agente write-enabled abre artefato cujo `last_updated` tem hora
`00:00:00` ou ausente, **NAO migra retroativamente** (auditoria preserva o
registro original). Apenas escreve o novo timestamp com hora real na proxima
modificacao.

---

## Falha do helper

Se `python3 hooks/get_timestamp.py` falhar (Python ausente, hook removido,
permissao negada), o agente:

1. Avisa o operador com mensagem diagnostica clara.
2. Solicita autorizacao para usar fallback `date -u +"%Y-%m-%dT%H:%M:%SZ"`
   (POSIX) — mesma semantica, sintaxe diferente.
3. Se ambos falharem: aborta a operacao de escrita. **Nao inventa
   timestamp**. Escrita sem timestamp confiavel quebra auditoria.

---

## Resumo do protocolo em uma linha por agente

Cada agente write-enabled cita este protocolo via referencia curta:

> Timestamp via `_core/TIMESTAMP_PROTOCOL.md` (helper `hooks/get_timestamp.py`,
> uma chamada por invocacao, reutilizar valor para toda a rodada).

Nada alem disso precisa entrar no corpo do agente. O protocolo central
concentra o conhecimento; agentes apenas referenciam.

## O carimbo e funcao da FERRAMENTA, nao da mudanca (v1.126.0+)

O hook que atualiza `last_updated_at` e `briefing_version_at_last_update` dispara nas **ferramentas de edicao do agente**. **Um artefato editado por SCRIPT — `sed`, Python, um utilitario — muda de conteudo e nao muda de carimbo.** E editar por script e a forma natural de aplicar uma mudanca mecanica a dezenas de arquivos.

**O efeito e pior que "carimbo velho": o artefato PARECE NAO TER MUDADO**, e todo consumidor que use o carimbo para decidir frescor — indice de drift, alerta de canonizacao, `/radar` — **decide errado com confianca**. Medido numa unica passada: **100 artefatos** nesse estado, com o indice de drift do proprio plugin reportando-os como defasados — *o que e a leitura correta do carimbo e a leitura errada do disco*.

**Regra:** derivar o frescor do **hash do conteudo**, que o rebuild **ja calcula**, ou **reconciliar carimbo contra hash** no rebuild e avisar quando divergirem (`stamp_desync` ja existe e exige dois sinais desde a v1.85.0 — o que muda e a direcao: passa a cobrir tambem **conteudo novo com carimbo velho**, nao so mtime novo com conteudo intacto).

## Tabela de decisao derivada do grafo carrega `derived_from_run_id` (v1.126.0+)

O plugin tem playbooks que registram decisoes por artefato em **tabela** — tamanho, carga de ancora, o que fragmentar. **Essas tabelas sao MEDICOES COM CARIMBO DE TEMPO e sao consumidas depois como se fossem REGRAS.**

Medido: uma tabela de decisao de fragmentacao escrita com **dois dias** de diferenca do consumo ja estava obsoleta a ponto de **inverter a decisao** — de **15** artefatos aprovados para fragmentar, apenas **4** sobreviviam ao criterio da propria tabela quando re-derivada. E **dois artefatos marcados "zero risco de ancora, 0 ancoras"** tinham, na medicao fresca, **196** e **156** arestas entrantes enderecadas a secao. **Executar a tabela como escrita teria movido ~400 enderecos.**

*E o documento antecipava isso* — dizia, na secao seguinte, que *"uma lista de ancoras e uma medicao com carimbo de tempo"*. **E era ele proprio a lista.**

**Regra:** toda tabela de decisao derivada do grafo carrega `derived_from_run_id` e e **re-derivavel por comando**. O plugin ja tem o grafo; o que falta e o habito de **nao deixar a derivacao virar prosa**.
