---
name: security
description: Security Posture Designer (v1.27.0+; 360 em v1.45.0+) — analise de cybersecurity foresight senior que le TODO briefing/ + TODO core/ (incluindo core/harness/, core/system-planes/, core/architecture-vision/, core/devops/ e core/compliance/ como insumos) e mapeia o maximo de medidas de seguranca (fundamental -> foresight) do projeto, materializando core/security/. Faz pre-gate leve de postura S1-S3 (nao-bloqueante; v1.68.0+ o S1 e minerado de core/compliance/ quando existe) + stack bindings + consome security-production-protocol para densidade acionavel. Passada adversarial final da familia transversal (cadeia /harness -> /system-planes -> /data-vision -> /devops -> /compliance -> /security). Aciona briefing-security com modos list ou enrich. Suporta --domain=<id> para enriquecimento seletivo, refresh para re-leitura idempotente, e sugere /canonize core/security/ quando estabilizado.
argument-hint: "<list | enrich | enrich --domain=<id> | refresh> + observacoes inline opcionais"
non_user_invocable: false
protocol_skill_role: public_invocable
allowed-tools: [Read, Write, Edit, Glob, Grep, Bash]
---

# /security — Security Posture Designer

## Contexto

O operador quer materializar, listar ou enriquecer a **postura de seguranca transversal** do projeto — uma analise de **cybersecurity foresight senior** que mapeia o maximo de medidas de seguranca (do fundamental ao foresight) que atravessam o sistema inteiro. Materializacao vai para `core/security/` no repo root, separado do briefing. Quando estabilizado, pode ser canonizado via `/canonize core/security/` ganhando sincronia bilateral com o briefing.

Visao **complementar** aos demais membros da familia transversal (`/harness`, `/system-planes`, `/data-vision`, `/devops`, `/compliance`): `/security` cobre a **POSTURA DE SEGURANCA ACIONAVEL TRANSVERSAL** que atravessa todos + a app web. Roda **por ultimo** na cadeia `/harness -> /system-planes -> /data-vision -> /devops -> /compliance -> /security` (passada adversarial final). Por design, `/security` le `core/harness/` (Permission/Control), `core/system-planes/` (Edge/Identity/Action/HITL/Cross-Cutting), `core/devops/` (desenho de entrega) e `core/compliance/` (as obrigacoes regulatorias ja narradas) como **insumos** — destila a postura de seguranca a partir das fronteiras e dimensoes ja materializadas, sem duplica-las.

**Fronteira com `/compliance` (v1.68.0+).** `/compliance` descreve **a OBRIGACAO** — o QUE cada regime exige do produto. `/security` carrega **a MECANICA de protecao** — o COMO proteger —, e o Dominio 11 (`privacy-compliance`), re-escopado em v1.68.0, e exatamente onde essa mecanica de conformidade vive: ele **consome** `core/compliance/` em vez de reenunciar o dever. A **Lente 20 (Governance, Onda 1)** permanece o **lar de MODELAGEM** da conformidade, consumindo `core/compliance/` como **fonte primaria** e o Dominio 11 de `core/security/` como **secundaria**.

## Instrucoes

1. Acionar o agente `briefing-security`.
2. Interpretar argumentos:
   - **`list`** (sem argumentos extras): materializa apenas o que o briefing efetivamente descreve sobre seguranca — sem foresight, sem anti-padroes. Dominios nao-tocados pelo briefing sao flagged com justificativa.
   - **`enrich`**: materializa **estrutura completa** com:
     - Dominios aplicaveis avaliados (ativos + nao-aplicaveis com justificativa).
     - **Threat model** do projeto (assets, actors, attack surface, trust boundaries).
     - **Invariantes transversais** de seguranca que atravessam harness + planes + app.
     - **Cobertura OWASP** (Top 10 web + LLM Top 10 + API Top 10 conforme aplicavel).
     - **Medidas densas** por dominio, cada uma marcada `[declarado|foresight, P0/P1/P2]`.
     - **Anti-padroes** de seguranca possiveis neste projeto.
     - **Foresight cirurgico** — gaps fundamentais nao-cravados no briefing, nunca silenciados.
   - **`enrich --domain=<id>`**: enriquecimento seletivo apenas de um dominio (data-protection-access-control, identity-auth-session, authorization-privilege, secrets-key-management, application-transport-surface, abuse-rate-limit-fraud-dos, payments-financial-integrity, agentic-llm-security, untrusted-input-code-execution, infrastructure-network-resilience, privacy-compliance, observability-audit-incident).
   - **`refresh`**: re-leitura do briefing + core/ + diff com `core/security/` existente. Atualiza apenas o que mudou, com human-gate em duas etapas. Nunca destroi customizacoes humanas.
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
   - Aplica **densidade tecnica + verbosidade minima** — cada medida em 1-3 linhas contextualizada ao projeto.
   - Le `skills/security-domains/SKILL.md` (protocolar) como fonte da verdade taxonomica.
   - Le **TODO `core/`** (incluindo `core/harness/`, `core/system-planes/`, `core/devops/` e `core/compliance/` como insumos) + **TODO `briefing/`** para compreender o projeto. De `core/compliance/` colhe **a obrigacao ja narrada** (jurisdicoes, regimes, deveres) e a converte em **mecanica de protecao** nos Dominios 1 e 11 — nunca reenuncia o dever.
   - Marca cada medida `[declarado|foresight, P0/P1/P2]` — distingue o que o briefing cravou do que e foresight do agente.
   - **NAO silencia gaps de foresight P0** nao-cravados no briefing — eles sao a entrega de maior valor.
4. Apos materializacao:
   - Aciona `/brain-map rebuild`.
   - **NAO** canoniza automaticamente. Sugere `/canonize core/security/`.

## Comandos de exemplo

```
/security list                                    # listar apenas o que o briefing descreve sobre seguranca
/security enrich                                  # threat model + invariantes + OWASP + medidas densas + anti-padroes + foresight
/security enrich --domain=secrets-key-management  # enriquecer apenas o dominio de secrets/key management
/security refresh                                 # re-leitura idempotente com diff + human-gate
```

## Pre-condicoes

- Briefing existe e foi minimamente populado.
- **Recomendado rodar APOS `/harness`, `/system-planes`, `/data-vision`, `/devops` e `/compliance`** — `/security` os consome como insumos (Permission/Control do harness; Edge/Identity/Action/HITL/Cross-Cutting dos planes; classes de dado do data-vision; postura de entrega do devops — a passada adversarial cobre o desenho de entrega; obrigacoes regulatorias do compliance). Roda **por ultimo** na familia transversal (`/harness -> /system-planes -> /data-vision -> /devops -> /compliance -> /security`).
- **Reciprocidade com `/compliance` (v1.68.0+):** quando `core/compliance/` existe, o pre-gate **S1** (jurisdicoes e regimes) e **minerado** de `core/compliance/_posture-decisions.md` (C1) + `_regime-map.md` — o agente apresenta o resultado como default ja resolvido em vez de reperguntar ao operador.
- Recomendado rodar **ANTES de `/readiness`/modelagem**.
- `metadata.yaml#active_track` resolvivel.
- Em modo `refresh`: `core/security/` deve existir previamente.

## Pos-condicoes

- Pasta `{repo-root}/core/security/` materializada com estrutura canonica **FLAT** (sem subpastas, exceto subpasta opcional `domains/{id}/` quando dominio muito denso):
  - `README.md` (visao geral + dominios aplicaveis + arquetipo de postura).
  - 3 docs globais (+ 1 opcional em enrich):
    - `_posture-decisions.md` (v1.45.0+, so em enrich — registro do pre-gate leve S1-S3: jurisdicoes/regimes, authn, apetite de risco).
    - `_threat-model.md` (assets, actors, attack surface, trust boundaries).
    - `_transversal-invariants.md` (invariantes de seguranca que atravessam harness + planes + app).
    - `_owasp-coverage.md` (Top 10 web + LLM + API conforme aplicavel).
  - 1 doc tematico por dominio aplicavel: `{domain}.md` (medidas densas marcadas `[declarado|foresight, P0/P1/P2]`).
  - Subpasta opcional `domains/{id}/` apenas quando um dominio for muito denso.
- Grafo materializado atualizado via `/brain-map rebuild`.
- `metadata.yaml` last_activity_at atualizado.

## Distincao canonica vs /harness e /system-planes

| Aspecto | `/harness` | `/system-planes` | `/security` |
|---------|-----------|------------------|-------------|
| Foco | Dimensoes internas de UM agente | Fronteiras externas do SISTEMA | Postura de seguranca ACIONAVEL TRANSVERSAL |
| Catalogo canonico | 9 Harness Dimensions | 14 Integration Planes | 12 Security Domains |
| Unidade de materializacao | `core/harness/agents/{id}/` | `core/system-planes/planes/{id}/` | `core/security/{domain}.md` |
| Skill protocolar | `harness-9-dimensions` | `harness-integration-planes` | `security-domains` |
| Consome | — | — | `core/harness/` + `core/system-planes/` + `core/devops/` + `core/compliance/` como insumos |
| Lente 1a consumidora | 21 (Harness) | 22+ (Systems) | 16 (Risks) |
| Posicao no pipeline | pos-briefing | pos-briefing | pos-compliance pre-readiness |

## Posicao no pipeline

```
… /harness -> /system-planes -> /data-vision -> /devops -> /compliance -> /security -> /readiness -> modelagem
```

Posicao **soft** (recomendado, **nao-bloqueante**). `/readiness` emite o finding `security_posture_not_materialized` com severidade **medium** quando `core/security/` esta ausente — sinaliza, mas nao trava a transicao.

## Referencias

- Agente acionado: `agents/briefing/briefing-security.md`.
- Skill protocolar canonica (fonte da verdade taxonomica): `skills/security-domains/SKILL.md`.
- Skill protocolar de producao (v1.45.0+, repertorio de controles concretos): `skills/security-production-protocol/SKILL.md`.
- Skills irmas (familia transversal): `skills/harness/SKILL.md` + `skills/system-planes/SKILL.md` + `skills/data-vision/SKILL.md` + `skills/devops/SKILL.md` + `skills/compliance/SKILL.md`.
- Skills irmas de conformidade (v1.68.0+, insumo do Dominio 11): `skills/compliance-domains/SKILL.md` + `skills/compliance-production-protocol/SKILL.md`.
- Skill irma (canonizacao): `skills/canonize/SKILL.md`.
- Lente consumidora primaria: Lente 16 (Risks). Tambem consumida por Lentes 28 (Privacy), 20, 17 (Observability), 12 (Integrations), 14 (Coupling), 23 (Platform), 21 (Harness).

ARGUMENTS: $ARGUMENTS

## Modo `verify` (v1.102.0+) — READ-ONLY

`/security verify` percorre **toda** medida marcada `foresight` do catalogo materializado e confronta a afirmacao de ausencia com o corpus de insumo. Efeito unico: gravar `absence_checked_against[]` por medida. **Nao propoe, nao materializa, nao muta o corpo.**

**O defeito que ele fecha:** toda medida `foresight` afirma um fato sobre o corpus — *"isto nao esta la"* — e era **a unica classe de afirmacao do plugin sem verificacao**. Um `foresight` falso nao produz apenas uma proposta redundante: ele vira **gap canonico**, e priorizado, e a modelagem trabalha para fechar o que ja estava fechado — produzindo um segundo artefato sobre o mesmo assunto, que e pior que nenhum.

**Por que modo proprio e nao passo do `enrich`:** `enrich` **acrescenta** o que falta; `verify` **subtrai** o que nao faltava. Empilhadas na mesma invocacao, a segunda e lida atraves da primeira.

**Varredura completa, nunca amostral.** Medido no mesmo corpus: amostragem por suspeita deu **67%** de falsos, varredura completa deu **29%**. Quem amostra por suspeita amostra exatamente onde suspeita — a taxa da amostra **nao e** a taxa do conjunto, e a projecao esta errada por construcao.

**Termo-prova especifico, nunca generico** — a mesma disciplina do passo 4.5 do `/gate-stack`, pelo mesmo motivo aritmetico: falso negativo manda conferir a mao e custa pouco; falso positivo produz **cobertura fantasma** (a busca acende, ninguem confere, e a ausencia e declarada sobre uma verificacao que nao verificou nada).

**Saida:** o total percorrido ao lado das parcelas — *"N medidas, N verificadas, M refutadas"*. Sem o total, *"nenhuma refutada"* sobre uma varredura que nao rodou e **o mesmo texto** de um catalogo impecavel (`_core/EMPTY_EXTRACTION_INVARIANT.md`).
