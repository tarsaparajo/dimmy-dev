---
name: architecture-vision
description: Architecture Vision Writer — transforma um product-vision materializado (core/product-vision/) num documento de visao arquitetural ponta a ponta que cobre a visao de produto: cruza as 9 Harness Dimensions com os 14 Integration Planes, organiza por bounded context com linguagem ubiqua, e descreve a forca de trabalho agentica e o tecido de infraestrutura no nivel de papel ubiquo — sem congelar stack. Faz um pre-gate humano de 5 decisoes estruturais + captura de sinais de stack, aciona o agente architecture-vision-writer, materializa em core/architecture-vision/ e sugere destilar no briefing via /canonize. Capacidade transversal opt-in, depois de /product-vision e antes de /harness e /system-planes. Camada nao-vinculante upstream — os gates (Architecture, Stack) sao os pontos de congelamento.
argument-hint: "<caminho de core/product-vision/ (default) | refresh para re-leitura idempotente + observacoes inline opcionais>"
non_user_invocable: false
protocol_skill_role: public_invocable
allowed-tools: [Read, Write, Edit, Glob, Grep, Bash]
---

# /architecture-vision — Architecture Vision Writer

## Contexto

O operador ja tem um **product-vision materializado** (`core/product-vision/`, via `/product-vision`) e quer a **camada arquitetural que o cobre**: a descricao completa e definitiva de **como** o sistema e construido para fazer, com robustez em producao, o que a visao de produto descreve. A visao arquitetural cruza as **9 Harness Dimensions** com os **14 Integration Planes**, organiza tudo por **bounded context** com linguagem ubiqua, e descreve a **forca de trabalho agentica** (agentes nomeados, mandatos, especificacao de system prompts, tools, handoffs, loops) e o **tecido de infraestrutura** (agent orchestrator vs automation orchestrator, workers, event backbone, cache, tenancy) — tudo no nivel de **papel ubiquo**, sem congelar stack. A barra de qualidade e **o teste do arquiteto-implementador**: um arquiteto sem repertorio do dominio termina a leitura sabendo conduzir `/harness`, `/system-planes` e o briefing sem nenhuma pergunta de arquitetura macro.

Esta e uma **capacidade transversal opt-in**, recomendada **depois de `/product-vision`** e **antes de `/harness` e `/system-planes`**. Junto com o product-vision, os dois substratos sao destilados no briefing via `/canonize`, deixando o produto muito bem delimitado; depois, `/harness` e `/system-planes` cortam fino por cima do briefing destilado. **Camada nao-vinculante upstream** — narra a arquitetura com conviccao, mas os pontos canonicos de congelamento sao o Architecture Gate (forma) e o Stack Gate (materia), a jusante.

## Instrucoes

1. **Pre-condicao dura.** Verificar que `core/product-vision/` existe e esta materializado. Se ausente, **bloquear** com a sugestao de rodar `/product-vision` primeiro (a visao arquitetural cobre uma visao de produto — sem ela, nao ha o que cobrir).

2. **Pre-gate humano — 5 decisoes estruturais (human-gate).** Antes de acionar o agente, resolver com o operador as decisoes pre-arquiteturais que a escrita firme exige. Formular como perguntas objetivas com 2-3 opcoes + recomendacao (minerada do product-vision). **Nenhuma congela stack** — congelamento e do Stack Gate.

   - **Q1 — Topologia de orquestracao.** Existe orquestrador de agentes? Separado da orquestracao de automacao? (a) orquestrador unico para agentes + automacao; (b) *agent orchestrator* separado do *automation orchestrator* — recomendado quando ambos existem; (c) sem orquestrador — agentes pontuais invocados por workflows.
   - **Q2 — Espinha de execucao.** Workers dedicados? Event backbone? (a) request-response sincrono sem espinha duravel; (b) *durable queue* + workers dedicados; (c) *event backbone* completo (pub/sub) + workers.
   - **Q3 — Autoridade e HITL.** Onde ficam os gates humanos? (a) so acoes destrutivas/irreversiveis; (b) matriz de autoridade por classe de acao (`AUTONOMOUS / PROPOSE / ESCALATE`); (c) sem HITL em runtime, so auditoria a posteriori.
   - **Q4 — Postura de raciocinio.** CoT explicito? (a) `cot_explicit_native_off` como default do sistema (recomendacao canonica COT-first); (b) `direct_no_cot_native_off` para a maioria + CoT explicito nos agentes criticos; (c) reasoning nativo em agentes especificos (exige rationale — sem ele o desenho PAUSA, espelhando a doutrina de `harness-9-dimensions`).
   - **Q5 — Memoria inter-sessoes.** (a) sem memoria persistente entre sessoes; (b) memoria por tenant/usuario com tiers; (c) memoria compartilhada entre agentes com resolucao de conflito.

   **Captura, nao pergunta:** avisar o operador que, se ele ja tem stack em mente (nomes concretos de framework/infra), pode cita-la agora — a citacao vai para o anexo **nao-vinculante** `_stack-signals.md`, ligada ao papel ubiquo que instancia; o corpo do documento permanece neutro. Deixar explicito: **nenhuma dessas respostas congela stack.**

   O que o operador nao decidir, o agente decide pela opcao mais defensavel e **destaca no relatorio**.

3. **Acionar o agente `architecture-vision-writer`** passando **explicitamente**: (a) o path de `core/product-vision/`; (b) as decisoes do pre-gate (Q1-Q5) + os stack signals capturados; (c) o **path de saida `core/architecture-vision/`** (repo root).

4. O agente:
   - Carrega a metodologia `architecture-vision-narrative` (estilo) + as taxonomias `harness-9-dimensions` e `harness-integration-planes` + o glossario (Blocos 4/5/6) + os protocolos de producao `harness-production-protocol` e `system-planes-production-protocol` (lastro).
   - Minera o product-vision, projeta a linguagem ubiqua arquitetural, varre pelos 6 portais, escreve em passadas e roda a verificacao mecanica.
   - **Materializa em `core/architecture-vision/`** (raiz-indice + 6 partes numeradas + anexo `_stack-signals.md`). Header canonico injetado pelo hook.
   - Retorna o relatorio de entrega.

5. **Pos.** Acionar `/brain-map rebuild`. **NAO** canonizar automaticamente. Sugerir `/canonize core/architecture-vision/` (idealmente junto com `core/product-vision/`) e, apos o briefing destilado, a familia transversal `/harness enrich` -> `/system-planes enrich` -> `/data-vision enrich` -> `/devops enrich` -> `/compliance enrich` -> `/security enrich`.

## Reentrada / refresh (v1.47.0+)

Quando o argumento e **`refresh`** (e `core/architecture-vision/` ja existe), a capacidade opera em modo **idempotente**, simetrico aos oito irmaos transversais: o agente **re-le os insumos** (`core/product-vision/` + briefing atual + o proprio documento arquitetural existente) e apresenta um **diff em duas etapas** ao operador — primeiro o que os insumos mudaram desde a ultima escrita (visao de produto evoluida? novo bounded context? nova superficie?), depois a proposta de atualizacao do documento. A escrita e **aditiva e reconciliatoria**: **nunca destroi customizacao humana**; conflitos entre os insumos evoluidos e a redacao humana sao apresentados como escolha, nunca sobrescritos silenciosamente. O pre-gate de 5 decisoes estruturais so reabre eixo que o diff mostrar afetado (as demais decisoes sao herdadas). Sem `core/architecture-vision/` previo, `refresh` degrada para uma escrita nova (avisando o operador). Reconciliacao pos-Stack-Gate: se ADRs de arquitetura ja fecharam e divergem, o diff propoe alinhar o documento aos ADRs — a camada e nao-vinculante, os gates prevalecem.

## Comandos de exemplo

```
/architecture-vision
/architecture-vision core/product-vision/ — a orquestracao de agentes e separada da automacao; ja penso num event backbone
/architecture-vision Desenha a visao arquitetural cobrindo o product-vision antes de rodar o harness
```

## Pre-condicoes

- `core/product-vision/` materializado (senao bloqueia com sugestao de `/product-vision`).
- `metadata.yaml#active_track` resolvivel.

## Pos-condicoes

- Pasta `{repo-root}/core/architecture-vision/` materializada (raiz-indice + 6 partes + `_stack-signals.md`). Header canonico de `core_artifact` injetado pelo hook; `non_binding_upstream: true`.
- Relatorio de entrega apresentado (decisoes pre-arquiteturais, stack signals, planes nao-ativos, enriquecimentos, verificacao).
- Sugestao de `/canonize core/architecture-vision/` (nao executada automaticamente).

## Distincao canonica vs /harness e /system-planes

| Capacidade | Quando | Altitude | Congela? |
|------------|--------|----------|----------|
| **`/architecture-vision`** | Pre-briefing, depois de `/product-vision` | Macro — papel ubiquo, cruzando 9 dimensoes x 14 planes por bounded context | Nao (`non_binding_upstream`) |
| **`/harness`** | Pos-briefing destilado | Fino — os 70 sub-itens das 9 dimensoes por agente | Nao (verdade empirica) |
| **`/system-planes`** | Pos-briefing destilado | Fino — os 14 planes com componentes, decisoes, failure modes | Nao (verdade empirica) |
| **Architecture Gate / Stack Gate** | Na modelagem | Congelamento canonico | **Sim** |

A visao arquitetural e o insumo upstream que `/harness` e `/system-planes` consomem e refinam — eles alinham nomes de agentes/planes ao inventario dela e cortam fino, nunca a tratam como rival. Divergencia entre a visao e o corte fino aparece como drift-flag no preview deles, nunca sobrescrita silenciosa.

## Posicao no pipeline

Capacidade **transversal opt-in**. Ordem recomendada: `/product-vision` -> **`/architecture-vision`** -> `/architecture-tribunal` (opcional — loop critico tecnico: a autarquia tecnica de 5 autoridades contesta adversarialmente o design agentico e de sistema desta visao arquitetural, com veredito de prontidao, antes de congelar) -> `/canonize` (ambos) -> briefing destilado -> `/harness enrich` -> `/system-planes enrich` -> `/data-vision enrich` -> `/devops enrich` -> `/compliance enrich` -> `/security enrich` -> `/deepen` -> `/readiness` -> modelagem. Nao bloqueia nem gate nenhuma transicao. O `_stack-signals.md` canonizado e consumido pelo Stack Gate (Onda 7-8) como sinal nao-vinculante.

## Referencias

- Agente acionado: `agents/briefing/architecture-vision-writer.md`.
- Skill de metodologia canonica (fonte do estilo): `skills/architecture-vision-narrative/SKILL.md`.
- Taxonomias: `skills/harness-9-dimensions/SKILL.md`, `skills/harness-integration-planes/SKILL.md`, `_core/PRODUCT_TAXONOMY_GLOSSARY.md`.
- Protocolos de producao: `skills/harness-production-protocol/SKILL.md`, `skills/system-planes-production-protocol/SKILL.md`.
- Objeto de entrada: `skills/product-vision/SKILL.md` (par pre-briefing).
- Destilacao: `skills/canonize/SKILL.md`.
- Corte fino a jusante: `skills/harness/SKILL.md`, `skills/system-planes/SKILL.md`.
- Schema: `schemas/core/architecture-vision-artifact-schema.md`.
- Protocolos: `_core/CORE_FOLDER_PROTOCOL.md`, `_core/EMPIRICAL_PROTOCOL.md`.

ARGUMENTS: $ARGUMENTS
