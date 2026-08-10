---
name: system-planes
description: System Integration Planes Designer (v1.21.0+) — detecta planes ativos no briefing, materializa core/system-planes/ com 14 Integration Planes + matriz Plane x Dimension + failure modes + anti-padroes cross-plane + stack bindings (quando stack declarada). Aciona briefing-system-planes com modos list ou enrich. Suporta --plane=<id> para enriquecimento seletivo, --refresh para idempotencia, e sugere /canonize core/system-planes/ quando estabilizado.
argument-hint: "<list | enrich | enrich --plane=<id> | --refresh> + observacoes inline opcionais"
non_user_invocable: false
protocol_skill_role: public_invocable
---

# /system-planes — System Integration Planes Designer

## Contexto

O operador quer materializar, listar ou enriquecer a estrutura de **fronteiras funcionais do sistema** seguindo os 14 Integration Planes canonicos. Materializa em `core/system-planes/` no repo root. Quando estabilizado, pode ser canonizado via `/canonize core/system-planes/`. Visao **complementar** ao `/harness` — `/harness` cobre 9 dimensoes internas do harness em torno de UM agente; `/system-planes` cobre 14 planes externos onde o sistema inteiro se conecta com o mundo.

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
> **O `refresh` LISTA os nao-apontados, mesmo sem poder promove-los (v1.90.0+).** Quem escreve `pointed_from_anchors[]` e o `/canonize`; o refresh atualiza conteudo e carimbo e passa ao lado. Um arquivo que entrou na pasta **depois** da canonizacao permanece `pointed_from_briefing: false` — invisivel para o grafo, para o indice de drift e para a cobranca de consumo — e pode atravessar um refresh completo sem que nada o mencione (medido: oito arquivos nessa condicao por tres rodadas). O relatorio final do refresh passa a **listar** esses arquivos e a sugerir `/canonize {tema}`. **Sinalizar o que nao se pode corrigir e melhor que silenciar**, e o detector `partial_canonization` (v1.90.0+) cobre o mesmo caso pelo lado do rebuild.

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
