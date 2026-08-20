---
name: harness
description: Cognitive Harness Designer (v1.21.0+) — detecta agentes IA mencionados no briefing, materializa core/harness/ com 9 Harness Dimensions + 11 mecanismos transversais + anti-padroes possiveis. Aciona briefing-harness com modos list (apenas listar o descrito) ou enrich (foresight cirurgico para fechar lacunas). Suporta --agent=<id> para enriquecimento seletivo, --refresh para re-leitura idempotente, e sugere /canonize core/harness/ quando estabilizado.
argument-hint: "[list | recon | enrich | enrich --agent=<id> | verdict | status | refresh]"
non_user_invocable: false
protocol_skill_role: public_invocable
---

# /harness — Cognitive Harness Designer

## Contexto

O operador quer materializar, listar ou enriquecer a estrutura de **harness em torno dos agentes IA do projeto** seguindo as 9 Harness Dimensions canonicas. Materializacao vai para `core/harness/` no repo root, separado do briefing. Quando estabilizado, pode ser canonizado via `/canonize core/harness/` ganhando sincronia bilateral com o briefing.

## O veredito adversarial (v1.137.0+)

**A familia transversal inteira nao tinha nenhum.** Cada capacidade materializava a própria postura e declarava a própria cobertura — e *cobertura conferida por quem produziu é autoavaliação*.

`/harness verdict` fecha isso, e a independência vem de **contexto fresco**: um subagente novo, **sem histórico de autoria** desta rodada. Não precisa ser outro modelo; precisa ser outra memória.

- Confronta **registro × agentes materializados**, agente a agente, com evidência.
- **Reprovação em qualquer agente devolve o conjunto**, não o agente — no harness isso importa mais que na média, porque as dimensões de um agente são escritas **em relação** aos outros, e uma relação revista de um lado só fica assimétrica.
- **Não bloqueia.** O veredito informa; quem decide é o operador. O que não pode é ele **não existir**.

## R0 — o universo dos agentes (v1.136.0+)

**Esta era a unica capacidade da familia transversal sem denominador algum.**

As irmas tem catalogo fechado — 9 dimensoes, 14 planes, 11/12 dominios — e o catalogo **e** o denominador. Aqui o universo e **descoberto**: os agentes sao detectados no briefing, e a lista nunca era declarada como registro auditavel.

> O `enrich --agent=X` produz exatamente o buraco: **o agente nomeado e enriquecido e o resto fica invisivel**. `_agents-inventory.md` com `partial_enriched` diz que falta alguma coisa e **nao diz quantas nem quais** — que e literalmente o modo de falha que o `_core/RECONNAISSANCE_PROTOCOL.md` descreve: *"um relatorio que cobriu tres de onze nao tem aparencia diferente de um que cobriu as onze"*.

**A distincao que importa:** a matriz `_9-dimensions-coverage.md` sempre teve denominador — **das dimensoes**. O que faltava era o denominador **dos agentes**. Cobrir 9 dimensoes de 3 agentes num briefing que tem 11 e 100% de cobertura sobre o conjunto errado.

- **`recon`** — varre o briefing, enumera os agentes detectados como **alvos** com evidencia textual citada, declara `universe_size`, e **PARA** no human-gate. `enumeration_method: model_proposed` (agente em prosa nao e mecanicamente enumeravel), com **contra-cheque por outro eixo**: gatilhos explicitos numa passada (a palavra "agente", nomes proprios, "subagent"), semantica de decisao na outra (*"o sistema decide"*, *"classifica"*, *"sugere"*).
- **`enrich`** passa a **percorrer o registro**, marcando `delivered_by` por agente, e reporta as duas contagens: *"N agentes detectados, M enriquecidos, K dispensados com razao"*.
- **`enrich --agent=<id>`** continua sendo o caminho rapido — **e o agente entra no registro como coberto**.
- **`status`** — as duas contagens, por estado.

**Sem registro, tudo opera como antes** e o `list`/`enrich` seguem funcionando; o que muda e que a ausencia passa a ser **nomeada** (`harness_recon_absent`, `medium`).

## Instrucoes

1. Acionar o agente `briefing-harness`.
2. Interpretar argumentos:
   - **`list`** (sem argumentos extras): materializa apenas o que ja existe descrito no briefing sobre agentes — listagem + diagrama Mermaid de relacoes + 9 dimensoes preenchidas apenas com o que o briefing diz, `Nao descrito.` no resto. Sem sugestoes, sem foresight, sem anti-padroes.
   - **`enrich`**: materializa **listagem + diagrama + sistematizacao com foresight cirurgico para fechar lacunas das 9 dimensoes**. Inclui:
     - Sugestoes cirurgicas para cada dimensao ausente baseadas em arquetipo detectado (com **sinais de maturidade** por sub-item).
     - Diretriz **COT-first** com hierarquia estrita (reasoning nativo = ultimo recurso): `cot_explicit_native_off` (DEFAULT — CoT explicito no harness, nativo OFF) > `direct_no_cot_native_off` (tarefa simples, nativo OFF) > `native_reasoning_on` (excecao rara, `reasoning_native_rationale` obrigatorio). Anti-caixa-preta, ancorado em Identity + Observability (9.6) + Determinism Boundary + Loop Engineering. PAUSA se `native_reasoning_on` sem rationale em agente auditavel/compliance.
     - Anti-padroes possiveis para cada agente neste projeto (linhas gerais).
     - Mecanismos transversais aplicaveis ao projeto.
     - **Camadas Transversais** (Loop, System Planes, Security, Trust & Provenance, Determinism Boundary, Failure & Resilience, Cost, Evaluation & QA, Governance, Evolution) apontadas por agente para nao escaparem da modelagem.
     - Lacunas adjacentes detectadas (sugere acionar `briefing-foresight` quando extrapola harness).
   - **`enrich --agent=<id>`**: enriquecimento seletivo apenas do agente especificado.
   - **`refresh`**: re-leitura do briefing + diff com `core/harness/` existente. Atualiza apenas o que mudou, com human-gate em duas etapas. Nunca destroi customizacoes humanas.

> **O `refresh` RE-EXECUTA as afirmacoes de ausencia antes de acrescentar novas (v1.122.0+).** Hoje ele acrescenta sem reconferir — e uma afirmacao de ausencia nao e um veredito que alguem decidiu: e uma **proposicao sobre o mundo, que envelhece sozinha**. Medido em campo: um documento de postura declarava **seis gaps P0 abertos**; **quatro tinham sido fechados por fatias entregues depois**, e o documento nunca foi reaberto — os seis entraram no `/readiness launch` como `critical` e **bloquearam go-live**, um gate de producao travando por ameacas que o codigo ja havia eliminado. O saldo da re-execucao, na mesma medicao: **de 6 gaps P0 abertos para 1 aberto + 1 parcial, sem uma linha de codigo novo**. Toda afirmacao de ausencia gravada carrega `absence_command`, `absence_measured_at` e `absence_universe_size` — nao para ser re-executada sozinha, mas para que **a proxima leitura possa re-executar em vez de acreditar**. Contrato canonico: `_core/ABSENCE_CLAIM_PROTOCOL.md`.

> **O `refresh` LISTA os nao-apontados, mesmo sem poder promove-los (v1.90.0+).** Quem escreve `pointed_from_anchors[]` e o `/canonize`; o refresh atualiza conteudo e carimbo e passa ao lado. Um arquivo que entrou na pasta **depois** da canonizacao permanece `pointed_from_briefing: false` — invisivel para o grafo, para o indice de drift e para a cobranca de consumo — e pode atravessar um refresh completo sem que nada o mencione (medido: oito arquivos nessa condicao por tres rodadas). O relatorio final do refresh passa a **listar** esses arquivos e a sugerir `/canonize {tema}`. **Sinalizar o que nao se pode corrigir e melhor que silenciar**, e o detector `partial_canonization` (v1.90.0+) cobre o mesmo caso pelo lado do rebuild.

> **O `refresh` mostra PRIMEIRO o que ele apagaria (v1.94.0+).** O diff de refresh comparava a proposta nova contra o artefato existente e apresentava **o que muda** — e um diff assim tem duas metades com riscos **assimetricos**:
>
> | Metade | O que e | Risco |
> |---|---|---|
> | presente na proposta, ausente do artefato | conteudo **novo** | nenhum: o pior caso e ruido |
> | **presente no artefato, ausente da proposta** | conteudo que o refresh **apagaria** | **e a unica metade onde ha perda** |
>
> A segunda e a que o operador precisa ler com atencao, e era a que o formato nao destacava. Ela e apresentada **primeiro**, e cada item vem com a pergunta certa: *"isto ficou de fora porque deixou de valer, ou porque a passada nova nao o encontrou?"* — os dois casos parecem iguais no diff e pedem decisoes opostas.
>
> **Blocos protegidos.** Trechos entre `<!-- humano:inicio -->` e `<!-- humano:fim -->` sao copiados **verbatim** para a versao nova, sempre, sem entrar no diff. Sao a anotacao que o operador acrescentou a mao e que nenhuma passada automatica reproduziria — perde-la e a forma mais desmoralizante de perda, porque foi trabalho **humano** e o refresh a apaga em silencio.
>
> **Snapshot pre-refresh.** Antes de escrever, copiar o estado atual para `core/{tema}/.refresh-backup/{run-id}/`. O custo e uma copia; a alternativa e depender do git ter sido commitado **antes** de uma operacao que o operador rodou justamente porque estava iterando.
>
> **Ordem de reconciliacao (v1.94.0+).** As skills transversais declaram que os substratos sao **materializados independentemente** — e isso e verdade para a **materializacao**, e **falso para o refresh**. Um refresh le insumos (o briefing, outros temas `core/` ja canonizados) e produz conteudo derivado deles: refrescar na ordem errada faz o tema novo herdar o estado **antigo** do insumo, e o resultado parece atualizado porque o carimbo e novo. Antes de refrescar, **verificar o carimbo dos insumos declarados** — insumo mais novo que o ultimo refresh deste tema significa que a ordem importa aqui, e a skill diz qual e.

3. O agente sempre:
   - Faz **Sistematizacao Preview** ao operador antes de gravar (human-gate bloqueante).
   - Aplica **densidade tecnica + verbosidade minima** — sub-itens das 9 dimensoes como cabecalho denso com 2-4 linhas tecnicas.
   - **NUNCA escreve system prompts na integra** — apenas diretrizes ricas.
   - Adiciona notas `> Para detalhamento na modelagem (Lente 21): ...` em cada sub-item complexo.
   - Le `skills/harness-9-dimensions/SKILL.md` (protocolar) como fonte da verdade taxonomica.
4. Apos materializacao, agente:
   - Aciona `/brain-map rebuild` para materializar nodes + edges no grafo.
   - **NAO** canoniza automaticamente. Sugere ao operador rodar `/canonize core/harness/` quando estiver pronto.
5. **Apontamento canonico no briefing acontece via `/canonize`** — esta skill apenas materializa em `core/harness/`. Canonizacao + sincronia bilateral sao da skill `/canonize`.

## Comandos de exemplo

```
/harness list                          # listar apenas o descrito no briefing
/harness enrich                        # foresight cirurgico completo + 9 dimensoes + anti-padroes
/harness enrich --agent=mirror-protocol  # enriquecer apenas Mirror Protocol
/harness refresh                       # re-leitura idempotente com diff + human-gate
```

## Pre-condicoes

- Briefing existe e foi minimamente populado (pelo menos agentes mencionados).
- `metadata.yaml#active_track` resolvivel.
- Em modo `refresh`: `core/harness/` deve existir previamente.

## Pos-condicoes

- Pasta `{repo-root}/core/harness/` materializada com estrutura canonica:
  - `README.md` (visao geral + diagrama macro).
  - `_agents-graph.md` (Mermaid).
  - `_agents-inventory.md` (tabela).
  - `_9-dimensions-coverage.md` (matriz).
  - Em modo `enrich`: `_cross-cutting-mechanisms.md` + `_meta-analysis.md`.
  - `agents/{agent-id}/_harness.md` por agente detectado.
  - Quando dimensao densa: `agents/{agent-id}/{dimension}.md` separado.
- Grafo materializado atualizado via `/brain-map rebuild`.
- `metadata.yaml#tracks[<active>].last_activity_at` atualizado.

## Referencias

- Agente acionado: `agents/briefing/briefing-harness.md`.
- Skill protocolar canonica (fonte da verdade taxonomica): `skills/harness-9-dimensions/SKILL.md`.
- Skill irma (planes externos): `skills/system-planes/SKILL.md` + `skills/harness-integration-planes/SKILL.md`.
- Skill irma (canonizacao): `skills/canonize/SKILL.md`.
- Lente consumidora primaria: Lente 21 (Harness Engineering AI/Agentic) — Onda 6.

ARGUMENTS: $ARGUMENTS
