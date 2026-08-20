---
name: completeness-audit
description: Completeness Audit — auditor de completude que detecta o ESSENCIAL-MAS-AUSENTE num substrato materializado (default core/product-vision/; parametrizavel para o briefing ou outro core/): capabilities, engines, jornadas, telas, affordances (ex.: a tela de login sem o checkbox de consentimento que a propria secao de compliance exige), requisitos nao-funcionais que o produto exige e que o substrato nao descreve. ELICITA e destrincha os requisitos latentes que percebe, tornando o implicito explicito em enunciados de requisito, e adapta o registro por alvo (prosa de product-vision para product-vision; de briefing para o briefing). Materializa um relatorio de completude em rodada DATADA e IMUTAVEL em core/completeness-audit/; para na materializacao (nao escreve no alvo/briefing automaticamente). Reusa a doutrina do Deepen como biblioteca — distinto do /deepen (que aprofunda o briefing) e do /foresight (que expande com o que enriqueceria). Capacidade transversal opt-in. (v1.135.0+) Adota o R0: `recon` enumera as UNIDADES AUDITAVEIS do alvo antes de auditar qualquer uma — ate a v1.134.0 ele lia o alvo inteiro e produzia numa passada so, e `gaps_count` contava o que ACHOU, nunca o que deveria ter olhado, o que torna `gaps: []` indistinguivel de uma varredura que nao rodou.
argument-hint: "[recon [<alvo>] | run | run <target-id> | status | <alvo> | refresh]"
non_user_invocable: false
protocol_skill_role: public_invocable
allowed-tools: [Read, Write, Edit, Glob, Grep, Bash]
---

# /completeness-audit — Completeness Audit

## Contexto

O operador tem um substrato materializado — tipicamente a visao de produto (`core/product-vision/`), tambem o briefing — e quer descobrir **o que e essencial para o produto e nao foi descrito**: jornadas, telas, capabilities, engines, affordances (o checkbox de consentimento implicado pela secao de compliance), requisitos nao-funcionais que passaram batido. O Completeness Audit **acha o essencial-mas-ausente**, **elicita e destrincha os requisitos latentes** que percebe (tornando o implicito explicito em enunciados "O sistema DEVE..."), e propoe o preenchimento **no registro do alvo** (narrativo para o product-vision; tecnico para o briefing).

E distinto dos irmaos: o **`/deepen`** aprofunda o **briefing** (detalha o que ja existe, escrevendo nele); o **`/foresight`** **expande** (o que enriqueceria o produto); os **tribunais** criticam adversarialmente. O Completeness Audit e o **auditor de completude**: sobre um **substrato**, acha o **essencial** que falta e propoe — nada de enriquecimento (isso e foresight), nada de aprofundar o briefing (isso e deepen). E **loop opt-in**, tipicamente durante a iteracao da visao ou antes da modelagem.

## Modos de entrada (v1.135.0+)

| Invocacao | Comportamento |
|---|---|
| `/completeness-audit recon [<alvo>]` | **R0** — enumera as **unidades auditaveis** do alvo, declara por unidade o que investigar, e **PARA** no human-gate |
| `/completeness-audit run` | percorre o registro, **uma unidade por rodada**, em turnos separados |
| `/completeness-audit run <target-id>` | audita uma unidade especifica |
| `/completeness-audit status` | as duas contagens |
| `/completeness-audit <alvo>` | **caminho rapido** — audita o alvo inteiro numa passada (comportamento historico) **e registra a cobertura no `_recon.md`** |
| `/completeness-audit refresh` | nova rodada datada sobre o registro existente |

### Por que o R0 entra aqui, e por que ele quase ja existia

O passo 2 do agente sempre foi *"ler o alvo INTEIRO e extrair as afirmacoes que **implicam** o essencial-mas-ausente"* — **isso ja e uma varredura de unidades auditaveis**, feita a cada rodada e **nunca materializada**.

E o unico inventario que existia era *a posteriori*: `gaps[]` + `gaps_count` no header, que contam **o que se achou**, nunca **o que se deveria ter olhado**. O schema declara — corretamente — que *"auditoria que nao achou nada e resultado, nao omissao"*; mas sem denominador, **`gaps: []` e indistinguivel de uma varredura que nao rodou**, e essa e exatamente a ambiguidade que o `_core/EMPTY_EXTRACTION_INVARIANT.md` existe para fechar.

**O human-gate tambem ja existia — no lugar errado.** O passo 5 apresenta *"{N} gaps por prioridade"* e pede `[aprovar / ajustar escopo / cancelar]` **depois** de produzir. Ajustar escopo depois da producao e ajustar o que ja foi pago; o gate do registro acontece **antes**, e por isso ele compra alguma coisa.

**O catalogo de `inquiry.kind` ja existe pronto:** sao as **6 classes de gap** do metodo — `implied-and-required`, `missing-capability`, `missing-journey`, `missing-affordance`, `silent-edge-path`, `unstated-nfr`.

## Instrucoes

1. **Pre-condicao dura.** Verificar que o alvo existe. Default `core/product-vision/`. Se ausente, **bloquear** com sugestao de `/product-vision`.

2. **Resolver o alvo + o registro.** Sem argumento -> `core/product-vision/` (registro product-vision). Argumento e o briefing -> o briefing da track ativa (registro briefing). Argumento e outro `core/...` -> aquele substrato. `refresh` **nao** faz refresh in-place: vira **nova rodada datada**.

3. **Acionar o agente `completeness-audit`** passando o alvo resolvido + o registro + o path de saida `core/completeness-audit/`. O agente roda autonomo, mas **pausa** no human-gate de convocacao (e nos cards P0).

4. O agente: captura o timestamp e o run-id; le o alvo INTEIRO (graph-first); detecta os **gaps essenciais-mas-ausentes** (por classe: implied-and-required, missing-capability, missing-journey, missing-affordance, silent-edge-path, unstated-nfr) e **elicita os requisitos latentes** (enunciados DEVE... ancorados, com prioridade P0/P1/P2); **defere ao DAG** os gaps que sao eixos de modelagem; **PAUSA** apresentando os gaps por prioridade + os **cards P0** (gaps que sao decisao de produto) para o operador decidir; materializa o **relatorio** em `core/completeness-audit/completeness-audit-{run-id}/_completeness-report.md` (propostas no registro do alvo; P19 se >50kB); roda a verificacao; **retorna o relatorio ao orquestrador**.

**Verificacao de entidade antes do preview (v1.90.0+).** Todo requisito elicitado nomeia entidades **em negrito** — tela, stage, componente, evento, papel. Cada uma e conferida por **busca literal** contra o alvo auditado **antes** de o preview ser montado; a que nao existir marca o item como **`unverified_entity`**, e o preview a **destaca**.

Isto nao exige NLP: e grep sobre substantivos que o proprio registro ja obriga a marcar. E existe porque a combinacao **"enunciado normativo + validacao apenas formal + rodada imutavel + canonizavel"** e uma linha reta entre uma alucinacao de nome e uma decisao de modelagem. Um requisito pode passar por **todas** as regras do schema — tem enunciado imperativo, tem tipo, tem ancora valida para um trecho que de fato fala do assunto — e ainda assim nomear uma tela que nao existe: **a ancora estava certa, a entidade era inventada**. E o operador nao tem defesa razoavel, porque conferir cada substantivo de trinta requisitos contra um substrato de quinze partes e exatamente o tipo de conferencia que humanos fazem mal.

Quando o erro escapa mesmo assim, o reparo e a **errata do topico** (`_core/CORE_FOLDER_PROTOCOL.md#errata-de-rodada-imutavel-v1900`) — a rodada e imutavel e nao pode ser corrigida no lugar.

**Orquestrador (v1.88.0+):** apos o agente retornar, **o ORQUESTRADOR** roda `/brain-map rebuild` e conduz o(s) human-gate(s). Ate a v1.87.0 as duas coisas estavam declaradas dentro do fluxo do agente — e **subagente nao resolve slash command nem suspende para entrada humana**: o comando nao rodava, e a pausa nao acontecia (o agente seguia e gravava). O contrato correto e de **duas invocacoes**: o agente devolve o preview sem gravar, o orquestrador apresenta e colhe a decisao, e re-invoca o agente com a aprovacao. Ver `_core/AGENT_INVOCATION_BOUNDARY.md`.

5. **Pos.** **NAO** escrever no alvo/briefing automaticamente nem canonizar. Sugerir aplicar as propostas (editar o alvo / `/product-vision refresh` / `/ingest`), ou `/canonize`. A capacidade **para aqui**.

## Reentrada / refresh (rodadas datadas imutaveis)

Cada invocacao — inclusive com `refresh` — cria uma **nova rodada datada**; as anteriores permanecem inalteradas. Historico comparavel (ex.: quantos gaps restaram depois que voce aplicou as propostas da rodada anterior?).

## Comandos de exemplo

```
/completeness-audit
/completeness-audit core/product-vision/
/completeness-audit briefing — audita o briefing antes da modelagem
/completeness-audit core/architecture-vision/
```

## Pre-condicoes

- Alvo materializado (default `core/product-vision/`; senao bloqueia com sugestao de `/product-vision`).
- `metadata.yaml#active_track` resolvivel.

## Pos-condicoes

- Pasta `{repo-root}/core/completeness-audit/completeness-audit-{run-id}/` materializada (datada, imutavel): `_completeness-report.md` (gaps + requisitos elicitados + propostas no registro do alvo + `deferred_axes`). Header especializado; `non_binding_upstream: true`; `immutable_run: true`; `pointed_from_briefing: false`.
- Relatorio ao operador (gaps por prioridade, requisitos elicitados, deferidos). Cards P0 decididos.
- Sugestao de aplicar / `/canonize` (nao executada).

## Distincao canonica

| Capacidade | O que faz |
|------------|-----------|
| **`/completeness-audit`** | Sobre um **substrato**, acha o **essencial-mas-ausente** + elicita requisitos + propoe no registro do alvo. |
| **`/deepen`** | Aprofunda o **briefing** (detalha o que ja existe, escrevendo nele via ingest). |
| **`/foresight`** | **Expande** — o que enriqueceria o produto (features, optionality). |
| **Lente 02 Requirements** | **Modela** requisitos formalmente na modelagem (NFRs, rastreabilidade) — consome os requisitos elicitados aqui, apos `/canonize`. |
| **tribunais** | **Criticam** adversarialmente a qualidade (produto&negocio / arquitetura). |

## Posicao no pipeline

Capacidade **transversal opt-in** — um **loop de completude** sobre a visao (durante a iteracao, antes de `/canonize`) ou sobre o briefing (antes da modelagem). Nao bloqueia nenhuma transicao. Os requisitos elicitados, apos canonizados, alimentam a Lente 02 Requirements.

## Referencias

- Agente acionado: `agents/briefing/completeness-audit.md`.
- Skill de metodologia: `skills/completeness-audit-method/SKILL.md`.
- Biblioteca reusada: `skills/deepen-opacity-classes/SKILL.md`, `skills/foresight-presentation/SKILL.md`.
- Registros de saida: `skills/product-vision-narrative/SKILL.md`, `agents/briefing/briefing-ingest.md`.
- Fronteira de modelagem: `agents/modeling/wave-0/lens-02-requirements.md`.
- Schema: `schemas/core/completeness-audit-artifact-schema.md`.
- Protocolos: `_core/CORE_FOLDER_PROTOCOL.md`, `_core/COHESIVE_FRAGMENTATION_PROTOCOL.md`, `_core/TIMESTAMP_PROTOCOL.md`, `_core/EMPIRICAL_PROTOCOL.md`.

ARGUMENTS: $ARGUMENTS
