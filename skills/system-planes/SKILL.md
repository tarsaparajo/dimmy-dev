---
name: system-planes
description: System Integration Planes Designer (v1.21.0+) — detecta planes ativos no briefing, materializa core/system-planes/ com 14 Integration Planes + matriz Plane x Dimension + failure modes + anti-padroes cross-plane + stack bindings (quando stack declarada). Aciona briefing-system-planes com modos list ou enrich. Suporta --plane=<id> para enriquecimento seletivo, --refresh para idempotencia, e sugere /canonize core/system-planes/ quando estabilizado.
argument-hint: "[list | enrich | enrich --plane=<id> | status | refresh]"
non_user_invocable: false
protocol_skill_role: public_invocable
---

# /system-planes — System Integration Planes Designer

## Contexto

O operador quer materializar, listar ou enriquecer a estrutura de **fronteiras funcionais do sistema** seguindo os 14 Integration Planes canonicos. Materializa em `core/system-planes/` no repo root. Quando estabilizado, pode ser canonizado via `/canonize core/system-planes/`. Visao **complementar** ao `/harness` — `/harness` cobre 9 dimensoes internas do harness em torno de UM agente; `/system-planes` cobre 14 planes externos onde o sistema inteiro se conecta com o mundo.

## Estado de execucao por plane (v1.136.0+)

**O denominador de CATALOGO aqui ja estava certo, e nao foi mexido.** O catalogo tem 14 planes, o agente e obrigado a se pronunciar sobre todos, e os nao-aplicaveis ficam no `_planes-map.md` com justificativa. Isso e prestacao de contas de verdade, e continua exatamente como estava.

**O que faltava era o denominador de TRABALHO:** quantos dos planes **ativos** foram efetivamente enriquecidos, e quais faltam.

`enrichment_status` existia **por arquivo** (`listed_only | partial_enriched | fully_enriched | canonized`) — um status agregado, nao uma fila. Sem `state` por plane, sem `delivered_by`, sem retomabilidade: uma sessao interrompida no meio de um `enrich` de 14 planes nao tinha como dizer onde parou.

- **`status`** (novo) — as **tres contagens**: *"14 no catalogo, N ativos, M enriquecidos, K nao-aplicaveis com razao."*
- **`enrich`** passa a marcar `delivered_by` por plane e a ser **retomavel**: reinvocacao continua do primeiro plane ativo ainda `pending`, em vez de recomecar.
- **`enrich --plane=<id>`** continua o caminho seletivo, agora registrando o plane como coberto.

> **Isto e deliberadamente menos que o R0 do `/harness`.** La o universo e descoberto e faltava o denominador inteiro; aqui o universo e catalogo fechado e falta so o estado. *Aplicar R0 completo a um catalogo fixo seria cerimonia sobre um problema que nao existe.*

## Instrucoes

1. Acionar o agente `briefing-system-planes`.
2. Interpretar argumentos:
   - **`list`** (sem argumentos extras): materializa apenas planes que o briefing efetivamente toca, sem sugestoes/foresight/anti-padroes. Planes nao-aplicaveis sao flagged com justificativa em `_planes-map.md`.
   - **`enrich`**: materializa **estrutura completa** com:
     - 14 planes avaliados (ativos + nao-aplicaveis com justificativa).
     - Diagrama Mermaid macro do fluxo end-to-end.
     - Matriz Plane x Harness Dimension aplicada ao projeto.
     - Componentes recorrentes + eixos de decisao + failure modes por plane ativo.
     - Anti-padroes cross-plane possiveis neste projeto.
     - Stack bindings quando stack declarada no briefing (Kestra, LangChain, Postgres, Twilio, etc.) — mapeamento automatico para planes correspondentes.
     - Decisoes cross-plane (idempotency, tenant_id, provenance, schema versioning).
     - Padrao de composicao arquetipico identificado (Conversational AI assistant / Agentic workflow automation / Agentic developer tool).
   - **`enrich --plane=<id>`**: enriquecimento seletivo apenas de um plane (channel, edge, durable_workflow, pre_processing, identity_tenancy, context_assembly, reasoning, action, hitl, observability, outbound, operations, persistence, cross_cutting).
   - **`refresh`**: re-leitura + diff + human-gate em duas etapas. Nunca destroi customizacoes humanas.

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
   - Aplica **densidade tecnica + verbosidade minima** — eixos como cabecalho denso com 2-4 linhas tecnicas.
   - Stack-aware quando briefing declara tecnologias; agnostico quando nao.
   - Adiciona notas `> Para detalhamento na modelagem (Lente {N}): ...` em cada eixo complexo, referenciando lente correspondente (12, 22, 13, 17, 21, etc.).
   - Le `skills/harness-integration-planes/SKILL.md` (protocolar) como fonte da verdade taxonomica.
4. Apos materializacao:
   - Aciona `/brain-map rebuild`.
   - **NAO** canoniza automaticamente. Sugere `/canonize core/system-planes/`.

## Comandos de exemplo

```
/system-planes list                       # listar apenas planes descritos
/system-planes enrich                     # 14 planes + foresight + anti-padroes + stack bindings
/system-planes enrich --plane=action      # enriquecer apenas Action via Protocols (plane ⑧)
/system-planes refresh                    # re-leitura idempotente
```

## Pre-condicoes

- Briefing existe com conteudo minimo sobre interacoes do sistema.
- `metadata.yaml#active_track` resolvivel.
- Em modo `refresh`: `core/system-planes/` deve existir.

## Pos-condicoes

- Pasta `{repo-root}/core/system-planes/` materializada com estrutura canonica:
  - `README.md` (visao geral + diagrama macro + arquetipo).
  - `_planes-map.md` (Mermaid macro com todos os 14 planes — ativos destacados).
  - `_plane-dimension-matrix.md` (matriz aplicada ao projeto).
  - Em modo `enrich`: `_cross-plane-decisions.md` + `_failure-modes-catalog.md` + `_anti-patterns-catalog.md`.
  - `planes/{plane-id}/` por plane ativo, com README + _diagram + components + decisions + failure-modes + stack-bindings.
- Grafo materializado atualizado.
- `metadata.yaml` last_activity_at atualizado.

## Distincao canonica vs /harness

| Aspecto | `/harness` | `/system-planes` |
|---------|-----------|------------------|
| Foco | Dimensoes internas de UM agente | Fronteiras externas do SISTEMA inteiro |
| Catalogo canonico | 9 Harness Dimensions | 14 Integration Planes |
| Unidade de materialização | `core/harness/agents/{agent-id}/` | `core/system-planes/planes/{plane-id}/` |
| Skill protocolar | `harness-9-dimensions` | `harness-integration-planes` |
| Cross-reference | Plane ⑩ (Observability) materializa dimensao Observability | Cada plane materializa 2-4 das 9 dimensoes |
| Pode rodar antes do outro? | Sim — independentes |
| Composicao | Recomendado: `/harness enrich` antes de Lente 21 + `/system-planes enrich` antes de Lente 22 |

## Referencias

- Agente acionado: `agents/briefing/briefing-system-planes.md`.
- Skill protocolar canonica: `skills/harness-integration-planes/SKILL.md`.
- Skill irma: `skills/harness/SKILL.md` + `skills/harness-9-dimensions/SKILL.md`.
- Skill irma (canonizacao): `skills/canonize/SKILL.md`.
- Lentes consumidoras primarias: Lente 22 (Systems), Lente 12 (Integrations), Lente 13 (Orchestration), Lente 17 (Observability), Lente 23 (Platform), Lente 28 (Privacy).

ARGUMENTS: $ARGUMENTS
