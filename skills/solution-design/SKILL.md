---
name: solution-design
description: Solution Design — decupador tecnico CONSTRUTIVO de UMA feature/algoritmo: estudo de viabilidade -> arquitetura da solucao -> desenho de algoritmo -> especificacao tecnica. Pega uma feature de substancia tecnica nao-trivial (ex.: transferir a paleta de um frame para um video inteiro, preservando tons de pele e consistencia temporal) e a destrincha em quatro stages com contrato de I/O por stage, tecnica+alternativas+pseudocodigo, e acceptance criteria+metricas. Vive na altitude do briefing/pre-modelagem, uma altitude abaixo de architecture-vision (macro) — per-feature. Cego a stack (tecnicas no corpo; bibliotecas/produtos em _stack-signals.md). Materializa uma rodada DATADA e IMUTAVEL em core/solution-design/{capability}/; para na materializacao (non_binding_upstream — os gates congelam; a decupagem alimenta a modelagem, que MODELA). Distinto do /completeness-audit (auditor) e do /architecture-vision (macro). Capacidade transversal opt-in.
argument-hint: "[recon | run | run <target-id> | status | <feature/capability> | refresh -> nova rodada datada]"
non_user_invocable: false
protocol_skill_role: public_invocable
allowed-tools: [Read, Write, Edit, Glob, Grep, Bash]
---

# /solution-design — Solution Design

## Contexto

O operador tem uma **feature ou algoritmo** de substancia tecnica nao-trivial — descrita na visao de produto ou no briefing — cuja solucao precisa ser **destrinchada** antes de a modelagem chegar, para nao deixar a brecha de uma feature sub-especificada. O exemplo canonico: um app que pega a paleta de cor de um frame de referencia e a aplica ao video inteiro (validar entradas -> extrair frames -> analisar cor/contraste/luz -> escolher tecnica de transferencia -> aplicar por frame -> manter consistencia temporal -> preservar tons de pele -> remontar -> restaurar audio -> avaliar qualidade). O Solution Design **decupa** isso: **S1 viabilidade** (espaco de tecnicas + restricoes duras + risco + veredito go/no-go), **S2 arquitetura da solucao** (stages nomeados com contrato de I/O + invariante), **S3 algoritmo** (tecnica + alternativas + trade-offs + pseudocodigo por stage), **S4 spec tecnica** (acceptance criteria + metricas + budgets + avaliacao).

E distinto dos irmaos: o **`/architecture-vision`** desenha o **macro** do sistema (o produto inteiro, uma altitude acima); o **`/completeness-audit`** **audita** um substrato (acha o essencial-ausente, defere o "como"); este **constroi o "como"** de UMA feature. E cego a stack (tecnicas no corpo; produtos em `_stack-signals.md`) e **non_binding_upstream** (os gates congelam; a decupagem alimenta as lentes, que MODELAM). E **loop opt-in**, tipicamente durante a iteracao da visao ou antes da modelagem.

## Modos de entrada (v1.128.0+) — o R0 e o default, e o alvo nomeado pula direto

| Invocacao | O que acontece |
|---|---|
| `/solution-design` (sem argumento) | roda o **R0 — Reconhecimento**: varre o substrato, materializa `core/solution-design/_recon.md` com `universe_size` e um alvo por feature, e **PARA** no human-gate do registro |
| `/solution-design recon` | idem, explicito (ou re-varre para acrescentar alvos novos que o substrato ganhou) |
| `/solution-design run` | percorre o registro — **um alvo por rodada, em turnos separados** — executando a mini-pipeline completa e marcando `delivered` |
| `/solution-design run <target-id>` | executa **um** alvo especifico do registro |
| `/solution-design status` | le o registro e mostra **as duas contagens**: *"N alvos enumerados, M entregues, K dispensados com razao"* |
| `/solution-design <feature>` | **comportamento de sempre** — executa direto o alvo nomeado, e o **registra como `delivered`** |

**Por que o R0 e o default.** A capacidade recebia **um** alvo nomeado e produzia. Quando o operador queria cobrir o produto, ele nomeava um por vez — e **os que ele nao lembrou nao existiam**. Nada enumerava o que deveria ter sido coberto, entao a cobertura era uma **afirmacao** e nunca uma medida, e a saida de uma passada que cobriu tres de onze **nao tem aparencia diferente** da que cobriu as onze.

**Por que o caminho rapido continua.** Quem ja sabe o alvo nao deve pagar uma rodada extra de varredura. Mas o alvo nomeado **entra no registro** — *um alvo produzido fora do registro e um alvo que a cobertura nao enxerga*.

**E a separacao em turnos e o mecanismo, nao cerimonia.** O que degrada a qualidade nao e falta de instrucao: e o orcamento de atencao de uma passada dividido por onze alvos. Uma rodada por alvo devolve a cada um o orcamento inteiro — e o registro torna a separacao **retomavel** (`state` diz onde parou; a proxima invocacao nao reconstroi contexto de memoria).

Contrato canonico: `_core/RECONNAISSANCE_PROTOCOL.md`.

## Instrucoes

1. **Resolver a feature.** O argumento nomeia a feature/capability. Sem argumento -> o agente le a feature de substancia tecnica dominante no `core/product-vision/`/briefing e confirma o escopo (uma feature; litmus contra decupar o produto inteiro). `refresh` **nao** faz refresh in-place: vira **nova rodada datada**.

2. **Acionar o agente `solution-design-writer`** passando a feature resolvida + o `capability_slug` + o path de saida `core/solution-design/{capability}/`. O agente roda autonomo, mas **pausa** no human-gate de viabilidade (veredito S1) e nos cards P0.

3. O agente: captura o timestamp e o run-id; le a feature INTEIRA (graph-first) + consulta os insumos upstream canonizados (`core/architecture-vision/`, `core/harness/`, `core/system-planes/`); roda **S1 viabilidade** e **PAUSA** no veredito (go/no_go/go_with_conditions); roda **S2 arquitetura** (decupagem em stages com I/O + invariante), **S3 algoritmo** (tecnica + alternativas + pseudocodigo), **S4 spec** (acceptance criteria + metricas + budgets); **defere ao DAG** o que e eixo de modelagem; apresenta os **cards P0**; materializa o **report** em `core/solution-design/{capability}/solution-design-{run-id}/_solution-design.md` (+ `_stack-signals.md` quando ha sinais de produto; P19 se >50kB); roda a verificacao; **retorna o relatorio ao orquestrador**.

**Orquestrador (v1.88.0+):** apos o agente retornar, **o ORQUESTRADOR** roda `/brain-map rebuild` e conduz o(s) human-gate(s). Ate a v1.87.0 as duas coisas estavam declaradas dentro do fluxo do agente — e **subagente nao resolve slash command nem suspende para entrada humana**: o comando nao rodava, e a pausa nao acontecia (o agente seguia e gravava). O contrato correto e de **duas invocacoes**: o agente devolve o preview sem gravar, o orquestrador apresenta e colhe a decisao, e re-invoca o agente com a aprovacao. Ver `_core/AGENT_INVOCATION_BOUNDARY.md`.

4. **Pos.** **NAO** escrever no alvo/briefing automaticamente nem canonizar. Sugerir `/canonize core/solution-design/{capability}/{run-id}/...` para as lentes consumidoras (L4/L10/L13 primarias; L1/L21/L8/L2 secundarias) lerem a decupagem. A capacidade **para aqui**.

## Reentrada / refresh (rodadas datadas imutaveis)

Cada invocacao — inclusive com `refresh` — cria uma **nova rodada datada** sob `{capability}/`; as anteriores permanecem inalteradas. Historico comparavel (ex.: a decupagem mudou depois que a viabilidade revelou um sub-problema mais dificil?).

## Comandos de exemplo

```
/solution-design video-color-transfer
/solution-design a engine de recomendacao
/solution-design refresh — nova rodada da mesma feature
```

## Pre-condicoes

- Uma feature/capability de substancia tecnica nomeavel (do argumento ou do `core/product-vision/`/briefing).
- `metadata.yaml#active_track` resolvivel.

## Pos-condicoes

- Pasta `{repo-root}/core/solution-design/{capability}/solution-design-{run-id}/` materializada (datada, imutavel): `_solution-design.md` (S1-S4) + `_stack-signals.md` (quando aplicavel). Header especializado; `non_binding_upstream: true`; `immutable_run: true`; `pointed_from_briefing: false`.
- Relatorio ao operador (veredito, stages, deferidos, cards P0 decididos).
- Sugestao de `/canonize` (nao executada).

## Distincao canonica

| Capacidade | O que faz |
|------------|-----------|
| **`/solution-design`** | Sobre UMA feature, **constroi** o "como" (viabilidade -> arquitetura -> algoritmo -> spec), cego a stack, non_binding_upstream. |
| **`/architecture-vision`** | Desenha o **macro** do sistema (o produto inteiro) — uma altitude acima. |
| **`/completeness-audit`** | **Audita** um substrato (acha o essencial-ausente + elicita requisitos), defere o "como". |
| **`/harness` / `/system-planes`** | Desenham o **ambiente cognitivo** / as **fronteiras de integracao** transversais; o solution-design os CONSULTA, nao os duplica. |
| **Lentes (modelagem)** | **Modelam** o contrato agnostico; consomem a decupagem como input apos `/canonize` (P3 — o solution-design nao decide eixo de lente). |

## Posicao no pipeline

Capacidade **transversal opt-in** — um **loop de decupagem** de feature (durante a iteracao da visao, antes de `/canonize`) ou antes da modelagem. Nao bloqueia nenhuma transicao; **nao entra na cadeia linear** `/harness -> /system-planes -> /data-vision -> /devops -> /compliance -> /security` (e per-feature, nao postura transversal). Uma altitude abaixo de `/architecture-vision`: rode-o depois de a visao arquitetural existir, para a decupagem viver dentro do macro.

## Referencias

- Agente acionado: `agents/briefing/solution-design-writer.md`.
- Skill de metodologia: `skills/solution-design-method/SKILL.md`.
- Bibliotecas reusadas: `skills/deepen-opacity-classes/SKILL.md`, `skills/foresight-presentation/SKILL.md`.
- Insumos upstream: `agents/briefing/architecture-vision-writer.md`, `skills/harness/SKILL.md`, `skills/system-planes/SKILL.md`.
- Consumidoras (apos canonizacao): `agents/modeling/wave-2/lens-04-behavior.md`, `agents/modeling/wave-4/lens-10-structural.md`, `agents/modeling/wave-6/lens-13-orchestration.md` (primarias); `lens-01-domain`, `lens-21-harness`, `lens-08-tests`, `lens-02-requirements` (secundarias).
- Schema: `schemas/core/solution-design-artifact-schema.md`.
- Protocolos: `_core/CORE_FOLDER_PROTOCOL.md`, `_core/COHESIVE_FRAGMENTATION_PROTOCOL.md`, `_core/TIMESTAMP_PROTOCOL.md`, `_core/EMPIRICAL_PROTOCOL.md`.

ARGUMENTS: $ARGUMENTS
