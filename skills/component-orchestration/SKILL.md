---
name: component-orchestration
description: Component Orchestration — mapeador da saga de negócio cross-componente de UM processo ponta-a-ponta. Pega um processo (compra online, onboarding, refund) e o mapeia em cinco stages: O1 decomposição de componentes (1:1 aos bounded contexts), O2 grafo de orquestração (a espinha da saga + ordem de execução), O3 contratos de dados por edge, O4 camada de controle (guards condicionais + retry automático + tratamento de erro + pontos HITL), O5 modelo de estado do processo (a máquina de estado da saga + compensações). Vive na altitude do briefing/pré-modelagem, product-wide (a saga cross-componente de um processo, não a decupagem de uma feature nem a topologia macro). Cego a stack (padrões de orquestração no corpo; brokers/engines em _stack-signals.md). Materializa uma rodada DATADA e IMUTÁVEL em core/component-orchestration/{process}/; para na materialização (non_binding_upstream — os gates congelam; o mapa alimenta a Lente 13, que MODELA). Distinto do /solution-design (per-feature) e do /architecture-vision (macro estático). Capacidade transversal opt-in.
argument-hint: "[recon | run | run <target-id> | status | <processo> — ex: 'compra online', 'onboarding' | refresh -> nova rodada datada]"
non_user_invocable: false
protocol_skill_role: public_invocable
allowed-tools: [Read, Write, Edit, Glob, Grep, Bash]
---

# /component-orchestration — Component Orchestration

## Contexto

O operador tem um **processo de negócio** multi-passo cross-componente — descrito no briefing ou na visão de produto — cuja orquestração precisa ser **mapeada** antes de a modelagem chegar, para não deixar a brecha de um produto com gaps entre componentes. O exemplo canônico: uma compra online = validar o pedido → verificar/reservar estoque → processar o pagamento → gerar a nota fiscal → organizar a entrega → confirmar ao cliente, com a **entrega gated pelo pagamento aprovado**. O Component Orchestration **mapeia** isso: **O1 decomposição de componentes** (1:1 aos bounded contexts), **O2 grafo de orquestração** (a espinha da saga + ordem de execução + lean de coordenação), **O3 contratos de dados por edge** (o dado que trafega entre componentes), **O4 camada de controle** (guards condicionais + retry automático + tratamento de erro + pontos HITL), **O5 modelo de estado do processo** (a máquina de estado da saga + compensações/rollback).

É distinto dos irmãos: o **`/architecture-vision`** desenha a **topologia macro estática** (o produto inteiro); o **`/solution-design`** decupa o **algoritmo de UMA feature** DENTRO de um componente; este mapeia a **saga dinâmica ENTRE componentes** de um processo. É cego a stack (padrões no corpo; brokers/engines em `_stack-signals.md`) e **non_binding_upstream** (os gates congelam; o mapa alimenta a Lente 13, que MODELA). É **loop opt-in**, tipicamente depois de `/architecture-vision` (contra o briefing, que a essa altura já tem bounded contexts).

## Modos de entrada (v1.128.0+) — o R0 e o default, e o alvo nomeado pula direto

| Invocacao | O que acontece |
|---|---|
| `/component-orchestration` (sem argumento) | roda o **R0 — Reconhecimento**: varre o substrato, materializa `core/component-orchestration/_recon.md` com `universe_size` e um alvo por processo, e **PARA** no human-gate do registro |
| `/component-orchestration recon` | idem, explicito (ou re-varre para acrescentar alvos novos que o substrato ganhou) |
| `/component-orchestration run` | percorre o registro — **um alvo por rodada, em turnos separados** — executando a mini-pipeline completa e marcando `delivered` |
| `/component-orchestration run <target-id>` | executa **um** alvo especifico do registro |
| `/component-orchestration status` | le o registro e mostra **as duas contagens**: *"N alvos enumerados, M entregues, K dispensados com razao"* |
| `/component-orchestration <processo>` | **comportamento de sempre** — executa direto o alvo nomeado, e o **registra como `delivered`** |

**Por que o R0 e o default.** A capacidade recebia **um** alvo nomeado e produzia. Quando o operador queria cobrir o produto, ele nomeava um por vez — e **os que ele nao lembrou nao existiam**. Nada enumerava o que deveria ter sido coberto, entao a cobertura era uma **afirmacao** e nunca uma medida, e a saida de uma passada que cobriu tres de onze **nao tem aparencia diferente** da que cobriu as onze.

**Por que o caminho rapido continua.** Quem ja sabe o alvo nao deve pagar uma rodada extra de varredura. Mas o alvo nomeado **entra no registro** — *um alvo produzido fora do registro e um alvo que a cobertura nao enxerga*.

**E a separacao em turnos e o mecanismo, nao cerimonia.** O que degrada a qualidade nao e falta de instrucao: e o orcamento de atencao de uma passada dividido por onze alvos. Uma rodada por alvo devolve a cada um o orcamento inteiro — e o registro torna a separacao **retomavel** (`state` diz onde parou; a proxima invocacao nao reconstroi contexto de memoria).

Contrato canonico: `_core/RECONNAISSANCE_PROTOCOL.md`.

## Instruções

1. **Resolver o processo.** O argumento nomeia o processo. Sem argumento → o agente lê o processo de negócio dominante no briefing/`core/product-vision/` e confirma o escopo (um processo; litmus contra mapear o produto inteiro). `refresh` **não** faz refresh in-place: vira **nova rodada datada**.

2. **Acionar o agente `component-orchestration-writer`** passando o processo resolvido + o `process_slug` + o path de saída `core/component-orchestration/{process}/`. O agente roda autônomo, mas **pausa** no human-gate de decomposição do processo (após O2) e nos cards P0.

3. O agente: captura o timestamp e o run-id; lê o processo INTEIRO (graph-first) + consulta os insumos upstream canonizados (`core/architecture-vision/` para os bounded contexts, `core/harness/`, `core/system-planes/`, `core/solution-design/`); roda **O1 decomposição de componentes** e **O2 grafo de orquestração**, e **PAUSA** no human-gate (os componentes + a espinha da saga); roda **O3 contratos de dados por edge**, **O4 camada de controle** (guards/retry/erro/HITL), **O5 modelo de estado** (saga + compensações); **defere ao DAG** o que é eixo de modelagem (coordenação L13, eventos L11, máquina de estado L4); apresenta os **cards P0**; materializa o **mapa** em `core/component-orchestration/{process}/component-orchestration-{run-id}/_component-orchestration.md` (+ `_stack-signals.md` quando há sinais de broker/engine; P19 se >50kB); roda a verificação; **retorna o relatório ao orquestrador**.

**Orquestrador (v1.88.0+):** apos o agente retornar, **o ORQUESTRADOR** roda `/brain-map rebuild` e conduz o(s) human-gate(s). Ate a v1.87.0 as duas coisas estavam declaradas dentro do fluxo do agente — e **subagente nao resolve slash command nem suspende para entrada humana**: o comando nao rodava, e a pausa nao acontecia (o agente seguia e gravava). O contrato correto e de **duas invocacoes**: o agente devolve o preview sem gravar, o orquestrador apresenta e colhe a decisao, e re-invoca o agente com a aprovacao. Ver `_core/AGENT_INVOCATION_BOUNDARY.md`.

4. **Pós.** **NÃO** escrever no briefing automaticamente nem canonizar. Sugerir `/canonize core/component-orchestration/{process}/{run-id}/...` para a Lente 13 (primária, whole-substrate) + Lentes 11/4/1/22 (secundárias) lerem o mapa. A capacidade **para aqui**.

## Reentrada / refresh (rodadas datadas imutáveis)

Cada invocação — inclusive com `refresh` — cria uma **nova rodada datada** sob `{process}/`; as anteriores permanecem inalteradas. Histórico comparável (ex.: a orquestração mudou depois que um componente novo entrou no processo?).

## Comandos de exemplo

```
/component-orchestration order-checkout
/component-orchestration a compra online
/component-orchestration refresh — nova rodada do mesmo processo
```

## Pré-condições

- Um processo de negócio ponta-a-ponta nomeável (do argumento ou do briefing/`core/product-vision/`).
- Recomendado: `core/architecture-vision/` canonizado (para os bounded contexts que os componentes espelham).
- `metadata.yaml#active_track` resolvível.

## Pós-condições

- Pasta `{repo-root}/core/component-orchestration/{process}/component-orchestration-{run-id}/` materializada (datada, imutável): `_component-orchestration.md` (O1-O5) + `_stack-signals.md` (quando aplicável). Header especializado; `non_binding_upstream: true`; `immutable_run: true`; `pointed_from_briefing: false`.
- Relatório ao operador (componentes, espinha da saga, guards/retries, máquina de estado, deferidos, cards P0 decididos).
- Sugestão de `/canonize` (não executada).

## Distinção canônica

| Capacidade | O que faz |
|------------|-----------|
| **`/component-orchestration`** | Sobre UM processo, **mapeia** a saga cross-componente (componentes → ordem → dados → guards/retry → estado), product-wide, cego a stack, non_binding_upstream. |
| **`/solution-design`** | Sobre UMA feature, **decupa** o "como" (algoritmo DENTRO de um componente) — per-feature. |
| **`/architecture-vision`** | Desenha a **topologia macro estática** (o produto inteiro). |
| **Lente 13 (modelagem)** | **Modela** a orquestração (workflows, sagas, HITL, retry policies); consome o mapa como input whole-substrate após `/canonize` (P3 — o mapa não decide eixo de lente). |

## Posição no pipeline

Capacidade **transversal opt-in** — um **loop de decomposição** de processo (durante a iteração da visão, antes de `/canonize`) ou antes da modelagem. Não bloqueia nenhuma transição; **não entra na cadeia linear** `/harness -> /system-planes -> /data-vision -> /devops -> /compliance -> /security` (é decomposição product-wide, não postura transversal). Rode-o **depois de `/architecture-vision`**, contra o briefing (que a essa altura já tem os bounded contexts que os componentes espelham).

## Referências

- Agente acionado: `agents/briefing/component-orchestration-writer.md`.
- Skill de metodologia: `skills/component-orchestration-method/SKILL.md`.
- Bibliotecas reusadas: `skills/solution-design-method/SKILL.md`, `skills/deepen-opacity-classes/SKILL.md`, `skills/foresight-presentation/SKILL.md`.
- Insumos upstream: `agents/briefing/architecture-vision-writer.md`, `skills/harness/SKILL.md`, `skills/system-planes/SKILL.md`.
- Consumidoras (após canonização): `agents/modeling/wave-6/lens-13-orchestration.md` (primária, whole-substrate); `lens-11-events`, `lens-04-behavior`, `lens-01-domain`, `lens-22-systems` (secundárias).
- Schema: `schemas/core/component-orchestration-artifact-schema.md`.
- Protocolos: `_core/CORE_FOLDER_PROTOCOL.md`, `_core/COHESIVE_FRAGMENTATION_PROTOCOL.md`, `_core/TIMESTAMP_PROTOCOL.md`, `_core/EMPIRICAL_PROTOCOL.md`.

ARGUMENTS: $ARGUMENTS
