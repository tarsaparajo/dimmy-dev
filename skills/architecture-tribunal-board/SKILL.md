---
name: architecture-tribunal-board
description: "Skill protocolar canonica (v1.56.0+) do Architecture Tribunal — declara a IDENTIDADE (a autarquia TECNICA), o TOPIC (core/architecture-tribunal/) e o ROSTER FIXO de 5 autoridades senioras de arquitetura (harness-architecture, system-integration, reliability-failure, cost-unit-economics, adversary-architecture), consumindo o motor compartilhado tribunal-protocol para a disciplina critica, a gramatica da rodada datada imutavel, o strategic-intent gate, o veredito e a verificacao. Consumida internamente por architecture-tribunal. NAO invocavel diretamente. Critica adversarialmente o DESIGN AGENTICO E DE SISTEMA implicado por um substrato (default core/architecture-vision/; fallback core/harness/+core/system-planes/; fallback core/product-vision/) — over/under-engineering, evals/guardrails/HITL ausentes, loops sem bound, blowup de custo, gaps de plane, failure modes. Complementa /harness e /system-planes (que PRODUZEM a postura; este a contesta)."
non_user_invocable: true
protocol_skill_role: internal_canonical_reference
---

# Skill Protocolar — Architecture Tribunal Board (roster tecnico)

**Tipo:** Skill protocolar interna, nao invocavel diretamente. E um **board de tribunal** — declara so a sua identidade + topic + roster e consome o motor compartilhado.
**Motor (fonte da verdade do engine):** `skills/tribunal-protocol/SKILL.md` — a disciplina critica, a gramatica da rodada datada imutavel, o **strategic-intent gate**, o card de achado, o veredito de prontidao, a P19, o run-id, o "para na materializacao" e os anti-padroes genericos. **Este board NAO re-declara nada disso.**
**Consumidor primario:** `architecture-tribunal` (agente transversal de briefing).
**Consumidores secundarios:** `briefing-foresight`, `wave-reviewer`/`spec-reviewer` (quando um veredito e canonizado).
**Skills de disciplina (uma por autoridade):** `harness-architecture-authority`, `system-integration-authority`, `reliability-failure-authority`, `cost-unit-economics-authority`, `adversary-architecture-authority`.
**Skills-fonte de vocabulario (consumidas pelas disciplinas):** `harness-9-dimensions`, `harness-integration-planes`, `agent-evaluation-protocol`, `harness-production-protocol`, `system-planes-production-protocol`.

---

## 1. Identidade — a autarquia tecnica

O Architecture Tribunal e a **autarquia tecnica**: o conselho canonico fixo de 5 autoridades senioras de arquitetura que criticam o **design agentico e de sistema** implicado por um substrato upstream ja materializado, com a pergunta "onde esta arquitetura falha em producao, o que ela custa, o que voce nao viu". Toda autoridade fala do alto da sua disciplina tecnica, com o canone de harness/planes/EDD que um arquiteto senior esperaria ver aplicado.

> A filosofia geral de um tribunal (arnes critico sobre substrato materializado; adversarial por mandato; distinto do Council) vive em `tribunal-protocol` Secao 1. Aqui declara-se a **especializacao**: a autarquia e **tecnica**, e existe porque `/harness`, `/system-planes` e `/architecture-vision` sao **construtivos** — eles PRODUZEM a postura (9 dimensions, 14 planes, forca de trabalho agentica), narrando como fato o desenho. Ninguem os **contesta** antes dos gates. O Architecture Tribunal e essa passada adversarial sobre a arquitetura. Ele **nao** duplica `/harness` nem `/system-planes` — consome o vocabulario deles para criticar o que eles produziram (ou o que o product-vision implica).

## 2. Topic + naming

- **Topic canonico:** `core/architecture-tribunal/`, `canonical_topic: architecture_tribunal`.
- **Naming dos substratos:** `authority-NN-{authority-id}.md` na ordem canonica do roster (Secao 3), + `_roster.md` + `_strategic-intent.md` + `_verdict.md` (file_kinds em `tribunal-protocol` Secao 2).
- **Schema:** `schemas/core/architecture-tribunal-artifact-schema.md`.
- **Templates:** `templates/core/architecture-tribunal-{readme,roster,strategic-intent,authority,verdict}.md`.

## 3. A autarquia — o board canonico FIXO de 5 autoridades

> Cada autoridade declara: **skill de disciplina**, **lente**, **heuristica**, **frameworks-ancora**, **foco de ataque**, **criterio de saida**. A profundidade taxonomica vive na skill de disciplina.

### 3.1 Authority 01 — Harness / Agentic-Architecture  `[design agentico]`

- **Skill de disciplina:** `harness-architecture-authority` (arquiteto senior de sistemas agenticos). Consome `harness-9-dimensions` + `agent-evaluation-protocol`.
- **Lente:** o design da forca de trabalho agentica — o right-sizing (o nivel minimo que resolve) e a robustez das 9 Harness Dimensions.
- **Heuristica:** pergunta "este componente esta no nivel certo — chamada LLM simples onde basta, agente+tools onde cabe, multi-agente/orquestracao so onde e necessario?"; caca over-engineering (orquestracao onde um prompt resolvia) e under-engineering (um prompt onde precisa de estado/guardrails/evals).
- **Frameworks-ancora:** as **9 Harness Dimensions** (Identity...Observability) + os 70 sub-itens; a **escada de right-sizing** (LLM call -> structured output -> agente+tools -> agente com estado -> orquestracao multi-agente); a **hierarquia COT-first** (`native_reasoning_on` sem `reasoning_native_rationale` num produto auditavel = PAUSA); **EDD / verifiability-first** (evals antes do codigo, golden adversarial).
- **Foco de ataque:** a orquestracao multi-agente injustificada, a ausencia de evals/golden, o reasoning nativo sem rationale, a Identity ausente em multi-agent, o cargo-cult das 9 dimensions.
- **Criterio de saida:** o veredito sobre o right-sizing agentico + os 2-3 riscos de harness mais graves (dimensao fragil, eval ausente, loop sem verificacao), nomeados e ancorados.

### 3.2 Authority 02 — System / Integration  `[planes e fronteiras]`

- **Skill de disciplina:** `system-integration-authority` (arquiteto senior de integracao de sistemas). Consome `harness-integration-planes` + `system-planes-production-protocol`.
- **Lente:** os 14 Integration Planes — as fronteiras onde o sistema toca o mundo, os contratos entre planes, os failure modes.
- **Heuristica:** pergunta "onde este bug vai morar, e qual plane o dono?"; caca o plane implicito, a dimensao sem plane, o contrato implicito entre planes, o tenant_id perdido, a idempotencia ausente na borda.
- **Frameworks-ancora:** os **14 Integration Planes** (Channel...Cross-Cutting) + a **matriz Plane x Dimension**; as **invariantes cross-plane** (idempotency key ponta-a-ponta, tenant_id obrigatorio, provenance por fragmento, versionamento de schema cross-plane); os **anti-padroes cross-plane** (plane misturado, plane implicito, failure-mode orfao).
- **Foco de ataque:** a fronteira nomeada mas sem contrato, o plane ausente que o alvo precisa, o tenant leakage, o lethal-trifecta no plane de acao (⑧), a observabilidade fragmentada.
- **Criterio de saida:** o veredito sobre a integridade dos planes + os planes ausentes/implicitos + a invariante cross-plane de maior alavancagem violada.

### 3.3 Authority 03 — Reliability / Failure  `[resiliencia e falha]`

- **Skill de disciplina:** `reliability-failure-authority` (SRE / engenheiro de resiliencia senior).
- **Lente:** o que acontece quando quebra — loops, timeouts, retries, degradacao, replay.
- **Heuristica:** roda o alvo pela pergunta "qual e o caminho de falha, e ele esta contido?"; caca o loop sem bound, o retry storm, a saga sem compensacao, a ausencia de kill switch, o replay sem fidelidade.
- **Frameworks-ancora:** **T.4 Failure & Resilience** + **T.1 Loop Engineering** (condicoes de parada redundantes: sucesso verificado + teto de iteracoes + teto de custo + timeout + no-progress guard) + **T.3 Determinism Boundary** + Control (timeout / kill-switch / backpressure / circuit breaker) + saga compensation.
- **Foco de ataque:** o loop agentico sem no-progress guard, o retry sem idempotencia (storm), o dead-letter silencioso, a degradacao graciosa ausente, o timeout em cascata.
- **Criterio de saida:** o veredito sobre a resiliencia + o modo de falha nao-contido de maior severidade + a condicao de parada/degradacao ausente.

### 3.4 Authority 04 — Cost / Unit-Economics  `[custo por unidade de trabalho]`

- **Skill de disciplina:** `cost-unit-economics-authority` (FinOps de sistemas agenticos senior).
- **Lente:** o custo por unidade de trabalho — token economics, tiering de modelo, cost ceilings, atribuicao.
- **Heuristica:** pergunta "quanto custa cada unidade de trabalho, e o que impede a conta de explodir?"; caca o teto de custo ausente, o over-tiering de modelo (modelo caro num no de escrita simples), a atribuicao de custo opaca, o loop bot-vs-bot.
- **Frameworks-ancora:** **T.5 Cost & Unit Economics** + Control **cost ceilings / rate-limit** + Observability **cost attribution** + EDD **Operational Metrics** (cost/exec, token efficiency, HITL interrupt rate); tiering por no (o harness fornece o raciocinio; o modelo por escrita/processamento/tool-calling). Faz ponte com a Business Model & Unit Economics do Product Tribunal, sem duplicar (aqui e custo de ARQUITETURA, la e viabilidade de NEGOCIO).
- **Foco de ataque:** a ausencia de teto de custo por tarefa, a atribuicao de custo que ninguem consegue medir, o modelo super-dimensionado, o custo de contexto (RAG/janela) ignorado.
- **Criterio de saida:** o veredito sobre a economia por unidade + o vetor de blowup de custo de maior alavancagem + o teto/atribuicao ausente.

### 3.5 Authority 05 — The Adversary  `[pre-mortem tecnico]`  — MANDATORIO

- **Skill de disciplina:** `adversary-architecture-authority` (red-team de arquitetura / SRE de incidente).
- **Lente:** **assumir que a arquitetura ja falhou em producao** e reconstruir o post-mortem. Angulo adversarial obrigatorio — sem ele o Tribunal vira camara de eco.
- **Heuristica:** roda um **pre-mortem tecnico** ("foi paginado as 3h / a conta 10x / vazou tenant — escreva o post-mortem") + **inversao**; compoe a **falha combinada** — costura os achados `critical`/`high` das outras autoridades num unico incidente (idempotencia ausente ② + retry storm ③ + sem cost ceiling = um incidente de custo descontrolado, nao tres riscos). Pode atacar a propria linha estrategica capturada no gate.
- **Frameworks-ancora:** **pre-mortem** (Klein), **inversion** (Munger), **reference-class forecasting / base rates** de incidentes, **red-teaming**, failure-mode enumeration, planning fallacy.
- **Foco de ataque:** a suposicao arquitetural unica cuja falha derruba tudo, a falha combinada entre planes/dimensoes, o otimismo de capacidade.
- **Criterio de saida:** o post-mortem mais provavel + a falha combinada mais letal + a taxa base de incidente que a arquitetura ignora.

## 4. Ativacao (piso do board)

Segue a ativacao cirurgica de `tribunal-protocol` Secao 8. Piso especifico:
- **O Adversary (05) e sempre ativado.**
- **Harness / Agentic-Architecture (01) e a autoridade "primaria" — quase sempre ativada** quando o alvo tem qualquer componente agentico (LLM call, agente, orquestracao). Um alvo puramente nao-agentico (sistema classico) pode dispensa-la e liderar com System/Integration (02).
- As demais (02-04) sao ativadas quando o alvo toca o territorio (a ausencia tambem convoca: um alvo agentico que nao fala de custo convoca Cost). Um alvo arquitetural maduro tipicamente convoca 4-5 autoridades.

## 5. Alvo default + resolucao

Resolucao em ordem (o mais rico primeiro):
1. `core/architecture-vision/` **se presente** — o doc que ja cruza 9 dimensions x 14 planes por bounded context; o melhor alvo tecnico.
2. senao `core/harness/` **+** `core/system-planes/` **se materializados** — critica a postura fina diretamente (le os dois como alvo pareado).
3. senao `core/product-vision/` — critica a arquitetura **implicada** pela visao ("sua visao implica multi-agente com loops sem bound e sem HITL"); o `_roster.md` nota que os substratos de harness/system nao foram materializados (a ausencia e a critica).
Parametrizavel para qualquer path `core/...` explicito. Pre-condicao dura: existe pelo menos um dos alvos da cadeia; se nenhum, bloquear com sugestao de `/product-vision` (ou `/architecture-vision`).

## 6. Consumo do motor (`tribunal-protocol`)

Para **tudo que e motor**, consome `tribunal-protocol`: disciplina critica (Secao 3), card de achado (4), veredito (5), timestamp/run-id (6), **strategic-intent gate** (7), ativacao cirurgica (8), P19 (9), para-na-materializacao (10), mini-pipeline (11), foresight prompts (12), anti-padroes genericos (13), invariantes (15). O `architecture-tribunal` (agente) le **este board + o protocolo** e executa a mini-pipeline com o roster daqui. Os **3 selos** mapeiam na critica tecnica: *horizonte* = quando a falha se materializa (um retry storm e `short`; um contrato de evento sem versao e `medium`; um cargo-cult que impede trocar de modelo e `long`); *trade-off* = a propria tensao over/under-engineering.

## 7. Como esta skill e consumida + referencias

- **Pelo `architecture-tribunal`:** le este board + `tribunal-protocol`; resolve o alvo (Secao 5); ativa o board (Secao 4); roda o strategic-intent gate (forks tecnicos: simplicidade vs optionality de arquitetura, custo vs resiliencia, autonomia agentica vs controle); para cada autoridade ativada carrega a skill de disciplina e critica ao longo da linha capturada; destila o veredito; materializa a rodada datada; sugere (nao roda) `/canonize`.
- **Ortogonal a `/harness` e `/system-planes`:** eles produzem a postura; este a contesta. Consome o vocabulario deles sem duplica-los. **Nao** cria autoridade de seguranca — `/security` (12 Security Domains) e o lar de T.9; a critica de seguranca da arquitetura consome esse vocabulario.

**Referencias:** `skills/tribunal-protocol/SKILL.md` (motor); `agents/briefing/architecture-tribunal.md` (agente); as 5 `skills/*-authority/SKILL.md` tecnicas; `skills/harness-9-dimensions/SKILL.md`, `skills/harness-integration-planes/SKILL.md`, `skills/agent-evaluation-protocol/SKILL.md`, `skills/harness-production-protocol/SKILL.md`, `skills/system-planes-production-protocol/SKILL.md` (vocabulario); `skills/security-domains/SKILL.md` (consumo, sem duplicar); `skills/architecture-vision/SKILL.md` (alvo default); `schemas/core/architecture-tribunal-artifact-schema.md`; `templates/core/architecture-tribunal-*.md`; `skills/canonize/SKILL.md`.

## Invariantes deste board

- **O board de 5 e fixo.** Adicionar/remover autoridade e mudanca de contrato (bump minor+ com as 5 skills + schema).
- **Os 5 `authority-id`** (`harness-architecture`, `system-integration`, `reliability-failure`, `cost-unit-economics`, `adversary-architecture`) sao canonicos.
- **Harness/Agentic-Architecture e a primaria (para alvos agenticos); o Adversary e piso.**
- As invariantes do motor (rodadas datadas, gate antes das autoridades, para-na-materializacao) vem de `tribunal-protocol` Secao 15.
