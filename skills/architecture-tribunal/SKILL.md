---
name: architecture-tribunal
description: Architecture Tribunal — convoca um conselho canonico FIXO de 5 autoridades senioras de arquitetura (a autarquia tecnica) para criticar adversarialmente o DESIGN AGENTICO E DE SISTEMA implicado por um substrato upstream JA materializado (default core/architecture-vision/; fallback core/harness/+core/system-planes/; fallback core/product-vision/). Cada autoridade e ancorada na sua propria disciplina (harness/agentic-architecture, system/integration, reliability/failure, cost/unit-economics, adversary/pre-mortem tecnico); o alvo passa por cada lente e materializa UMA analise critica por autoridade + um veredito de prontidao, numa rodada DATADA e IMUTAVEL em core/architecture-tribunal/. Critica over/under-engineering agentico, evals/guardrails/HITL ausentes, loops sem bound, blowup de custo, gaps de plane e failure modes — ancorado nas 9 Harness Dimensions, nos 14 Integration Planes, na escada de right-sizing, no COT-first e no EDD. Strategic-intent gate de duas partes (convocacao + bifurcacoes tecnicas). NAO canoniza — para na materializacao. Complementa /harness e /system-planes (que produzem a postura; este a contesta). Opt-in, tipicamente apos /architecture-vision e antes de congelar nos gates.
argument-hint: "[alvo a criticar — default core/architecture-vision/ | core/harness/ | core/system-planes/ | core/product-vision/ | refresh -> nova rodada datada]"
non_user_invocable: false
protocol_skill_role: public_invocable
allowed-tools: [Read, Write, Edit, Glob, Grep, Bash]
---

# /architecture-tribunal — Architecture Tribunal

## Contexto

O operador tem uma **arquitetura upstream ja materializada** — a visao arquitetural (`core/architecture-vision/`, via `/architecture-vision`), o harness (`core/harness/`, via `/harness`), os planes de sistema (`core/system-planes/`, via `/system-planes`) — OU uma visao de produto com **arquitetura implicada**, e quer submete-la ao **escrutinio de um conselho canonico FIXO de 5 autoridades senioras de arquitetura** (a autarquia tecnica): Harness/Agentic-Architecture, System/Integration, Reliability/Failure, Cost/Unit-Economics, e o Adversary (pre-mortem tecnico). Cada autoridade critica ao longo de uma **linha estrategica** capturada no gate, e o Tribunal emite um **veredito de prontidao**.

O Architecture Tribunal existe porque `/architecture-vision`, `/harness` e `/system-planes` sao **construtivos** — produzem a postura tecnica, narrando como fato o desenho. Ninguem a **contesta** antes que ela congele nos gates (Architecture, Stack). Este Tribunal e essa passada adversarial: critica **over/under-engineering** agentico (orquestracao multi-agente onde bastava um prompt; prompt cru onde precisa de estado/guardrails/evals), evals/guardrails/HITL ausentes, loops sem bound, blowup de custo, gaps de plane e failure modes — ancorado no canone real (9 Harness Dimensions, 14 Integration Planes, escada de right-sizing, COT-first, EDD, T.4/T.5). **Complementa, nao duplica**, `/harness` e `/system-planes`; consome o vocabulario deles. E **loop critico opt-in**, tipicamente **apos `/architecture-vision`** e antes de congelar nos gates.

## Instrucoes

1. **Pre-condicao dura.** Verificar que existe pelo menos um alvo da cadeia: `core/architecture-vision/` -> `core/harness/`+`core/system-planes/` -> `core/product-vision/`. Se nenhum, **bloquear** com a sugestao de rodar `/product-vision` (ou `/architecture-vision`) primeiro.

2. **Resolver o alvo** (cadeia de resolucao do board, o mais rico primeiro): `core/architecture-vision/` se presente; senao `core/harness/`+`core/system-planes/` se materializados; senao `core/product-vision/` (arquitetura implicada — a ausencia dos substratos e ela propria a critica). Parametrizavel para qualquer `core/...` explicito. `refresh` **nao** faz refresh in-place: vira **nova rodada datada**.

3. **Acionar o agente `architecture-tribunal`** passando o alvo resolvido + o path de saida `core/architecture-tribunal/`. O agente roda autonomo, mas **pausa** no strategic-intent gate.

4. O agente: captura o timestamp e deriva o run-id; le o alvo INTEIRO (graph-first); projeta a convocacao + **detecta as bifurcacoes tecnicas** (simplicidade vs optionality, custo vs resiliencia, autonomia agentica vs controle) e **PAUSA no strategic-intent gate de duas partes** (convocacao + forks) para o operador escolher a **linha estrategica**; materializa a rodada datada `core/architecture-tribunal/architecture-tribunal-{run-id}/` (`_roster.md` + `_strategic-intent.md` quando ha forks + uma `authority-NN-*.md` por autoridade, criticando ao longo da linha + `_verdict.md` com a **falha combinada** do Adversary + veredito de prontidao); roda a verificacao mecanica; **retorna o relatorio ao orquestrador**.

**Orquestrador (v1.88.0+):** apos o agente retornar, **o ORQUESTRADOR** roda `/brain-map rebuild` e conduz o(s) human-gate(s). Ate a v1.87.0 as duas coisas estavam declaradas dentro do fluxo do agente — e **subagente nao resolve slash command nem suspende para entrada humana**: o comando nao rodava, e a pausa nao acontecia (o agente seguia e gravava). O contrato correto e de **duas invocacoes**: o agente devolve o preview sem gravar, o orquestrador apresenta e colhe a decisao, e re-invoca o agente com a aprovacao. Ver `_core/AGENT_INVOCATION_BOUNDARY.md`.

5. **Pos.** **NAO** canonizar automaticamente. Sugerir `/canonize core/architecture-tribunal/{run-id}/{substrato}.md`, ou `/ingest` de trechos, ou revisar a arquitetura e rodar de novo. A capacidade **para aqui**.

## Reentrada / refresh (rodadas datadas imutaveis)

Cada invocacao — inclusive com `refresh` — cria uma **nova rodada datada**; as anteriores permanecem inalteradas. Historico comparavel (ex.: o veredito passou de `iterate` para `advance` depois que voce enxugou a orquestracao?).

## Comandos de exemplo

```
/architecture-tribunal
/architecture-tribunal core/architecture-vision/
/architecture-tribunal core/harness/ — critica o harness materializado
/architecture-tribunal core/product-vision/ — critica a arquitetura implicada pela visao
```

## Pre-condicoes

- Pelo menos um alvo da cadeia materializado (senao bloqueia com sugestao de `/product-vision` ou `/architecture-vision`).
- `metadata.yaml#active_track` resolvivel.

## Pos-condicoes

- Pasta `{repo-root}/core/architecture-tribunal/architecture-tribunal-{run-id}/` materializada (datada, imutavel): `_roster.md` + `_strategic-intent.md` (quando houve forks) + `authority-NN-*.md` (uma por autoridade ativada) + `_verdict.md`. Header especializado; `non_binding_upstream: true`; `immutable_run: true`; `pointed_from_briefing: false`.
- Veredito de prontidao (`advance`/`iterate`) + as tres revisoes de maior alavancagem apresentados.
- Sugestao de `/canonize` (nao executada).

## Distincao canonica

| Capacidade | O que faz |
|------------|-----------|
| **`/architecture-vision`, `/harness`, `/system-planes`** | **PRODUZEM** a postura tecnica (constroem o design). |
| **`/architecture-tribunal`** | **CONTESTA** o design produzido/implicado (critica adversarial tecnica + veredito). |
| **`/product-tribunal`** | Critica a visao pela lente de **produto & negocio** (tese, modelo de negocio, mercado, GTM, cliente, risco). |
| **`/security`** | **PRODUZ** a postura de seguranca (12 Security Domains) — o Architecture Tribunal consome o vocabulario, sem duplicar. |

## Posicao no pipeline

Capacidade **transversal opt-in** — um **loop critico** sobre a arquitetura, tipicamente **apos `/architecture-vision`** (e/ou apos `/harness`+`/system-planes`) e antes de congelar nos gates. Nao bloqueia nenhuma transicao. Par tecnico do `/product-tribunal` (que critica pela lente de produto & negocio).

## Referencias

- Agente acionado: `agents/briefing/architecture-tribunal.md`.
- Motor: `skills/tribunal-protocol/SKILL.md`. Board (roster): `skills/architecture-tribunal-board/SKILL.md`.
- Skills de disciplina: `skills/harness-architecture-authority/SKILL.md`, `skills/system-integration-authority/SKILL.md`, `skills/reliability-failure-authority/SKILL.md`, `skills/cost-unit-economics-authority/SKILL.md`, `skills/adversary-architecture-authority/SKILL.md`.
- Vocabulario: `skills/harness-9-dimensions/SKILL.md`, `skills/harness-integration-planes/SKILL.md`, `skills/agent-evaluation-protocol/SKILL.md`.
- Objetos de entrada: `skills/architecture-vision/SKILL.md`, `skills/harness/SKILL.md`, `skills/system-planes/SKILL.md`.
- Schema: `schemas/core/architecture-tribunal-artifact-schema.md`.
- Protocolos: `_core/CORE_FOLDER_PROTOCOL.md`, `_core/COHESIVE_FRAGMENTATION_PROTOCOL.md`, `_core/TIMESTAMP_PROTOCOL.md`, `_core/EMPIRICAL_PROTOCOL.md`.

ARGUMENTS: $ARGUMENTS
