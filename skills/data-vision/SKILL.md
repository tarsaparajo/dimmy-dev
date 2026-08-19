---
name: data-vision
description: Data & Analytics Vision Designer (v1.46.0+) — analise de senior data & analytics architect que le TODO briefing/ + TODO core/ (incluindo core/architecture-vision/, core/system-planes/ Persistence/Context-Assembly e core/harness/ Memory como fronteiras) e desenha a postura de dados e analytics transversal do projeto (topologia de planos de dados, estrategia de sinal de produto, data products, contratos de dados, qualidade, lineage, experimentacao, retencao), materializando core/data-vision/. Membro da familia transversal (apos /system-planes, antes de /devops; cadeia /harness -> /system-planes -> /data-vision -> /devops -> /compliance -> /security). Faz um pre-gate humano leve V1-V3 de postura analitica (nao-bloqueante) + consome data-vision-production-protocol (v1.68.0+) para densidade acionavel. Aciona briefing-data-vision com modos list ou enrich. Suporta --domain=<id> para enriquecimento seletivo, refresh para re-leitura idempotente, e sugere /canonize core/data-vision/ quando estabilizado.
argument-hint: "<list | enrich | enrich --domain=<id> | refresh> + observacoes inline opcionais"
non_user_invocable: false
protocol_skill_role: public_invocable
allowed-tools: [Read, Write, Edit, Glob, Grep, Bash]
---

# /data-vision — Data & Analytics Vision Designer

## Contexto

O operador quer materializar, listar ou enriquecer a **postura de dados e analytics transversal** do projeto — uma analise de **senior data & analytics architect** que decide, na altitude do briefing, quais planos de dados existem (transacional vs analitico vs archival), se o produto precisa de uma taxonomia de eventos formal, quais datasets sao data products, onde contratos de dados sao obrigatorios, que disciplina de qualidade/lineage/experimentacao se aplica, e qual a intencao de retencao. Materializacao vai para `core/data-vision/` no repo root, separado do briefing. Quando estabilizado, pode ser canonizado via `/canonize core/data-vision/` ganhando sincronia bilateral com o briefing.

Visao **complementar** aos demais membros da familia transversal (`/architecture-vision`, `/harness`, `/system-planes`, `/devops`, `/compliance`, `/security`): `/data-vision` cobre a **POSTURA DE DADOS E ANALYTICS ACIONAVEL TRANSVERSAL** — a decisao estrategica de arquitetura de dados de PRODUTO que as Lentes 3 (Data) e 26 (Analytics) depois modelam fundo. Roda apos `/system-planes`, antes de `/devops` (cadeia `/harness -> /system-planes -> /data-vision -> /devops -> /compliance -> /security`).

**Fronteiras rigidas (nao duplica os vizinhos):** a arquitetura de dados de PRODUTO e desta capacidade; o **substrato fisico de persistencia** (paradigma de banco, sharding, schema fisico, vector store fisico) e da Lente 3; o **tracking plan concreto e metodo estatistico** sao da Lente 26; o **transporte de eventos** (outbox/CQRS/sagas) e da Lente 11 + system-planes; a **memoria do agente + RAG assembly** sao do harness Memory + planes ⑥/⑬; a **mecanica de migracao/backup/DR** e do devops (dominio data-lifecycle-operations); a **obrigacao regulatoria** sobre o dado (que regime exige RTBF, em que prazo, com que evidencia, em que jurisdicao) e do `/compliance` (v1.68.0+), enquanto a **mecanica de protecao** que a cumpre (RLS/RTBF/residency/DSR) e do security (Domains 1/11) + Lente 28; o **custo de storage** e da Lente 19; **chunking/embedding/golden-sets** sao da Lente 21 + harness-production-protocol. `/data-vision` **referencia** esses donos — nunca os re-materializa. O doc global `_boundary-map.md` fixa esse contrato de fronteira.

## Instrucoes

1. **Pre-gate humano leve — 3 decisoes de postura analitica (human-gate NAO-bloqueante).** Antes de acionar o agente em modo `enrich`, capturar 3 decisoes com o operador — **"captura, nao pergunta"** (defaults + recomendacao minerada de `core/architecture-vision/` + briefing; o que o operador nao decidir, o agente decide pela opcao mais defensavel e destaca). Nenhuma bloqueia o enrich; nenhuma congela stack.

   - **V1 — Postura analitica:** (a) telemetria basica (logs + metricas operacionais, sem analytics de produto); (b) analytics de produto formal (tracking plan + product analytics); (c) data-driven com experimentacao (analytics + A/B + warehouse).
   - **V2 — Separacao OLTP/OLAP:** (a) unificado (o banco transacional serve os relatorios por enquanto); (b) separar quando escalar (plano analitico previsto mas nao agora); (c) plano analitico desde ja (warehouse/lakehouse separado).
   - **V3 — Ambicao data-as-product:** (a) nenhuma (dados sao subproduto interno); (b) contratos em fronteiras-chave (data products pontuais com ownership); (c) data mesh (dados como produto de primeira classe).

2. Acionar o agente `briefing-data-vision`. Interpretar argumentos:
   - **`list`** (sem extras): materializa apenas o que o briefing descreve sobre dados — sem foresight, sem anti-padroes, **sem pre-gate**. Dominios nao-tocados flagged com justificativa.
   - **`enrich`**: pre-gate V1-V3, depois materializa **estrutura completa** com: 11 Data Domains applicability-gated; **mapa de fronteiras** (`_boundary-map.md` — qual preocupacao de dados pertence a qual lente/capacidade); **mapa de fluxo de dados** (`_data-flow-map.md`); medidas densas `[declarado|foresight, P0/P1/P2]`; anti-padroes; foresight cirurgico; stack bindings por dominio quando stack declarada.
   - **`enrich --domain=<id>`**: seletivo (data-plane-topology, product-signal-strategy, data-product-catalog, data-contract-posture, data-quality-doctrine, lineage-provenance-scope, experimentation-readiness, analytical-activation-loop, data-retention-tiering-intent, ai-data-provenance, cross-surface-data-consistency).
   - **`refresh`**: re-leitura + diff com `core/data-vision/` existente, human-gate em duas etapas, nunca destroi customizacoes.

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

3. O agente sempre: **Sistematizacao Preview** bloqueante (enrich); densidade tecnica + verbosidade minima; le `skills/data-vision-domains/SKILL.md` (protocolar) como fonte da verdade taxonomica; em `enrich`, le `skills/data-vision-production-protocol/SKILL.md` (v1.68.0+, **conjunto coeso** — ler as 5 partes) como repertorio de producao para densidade acionavel, do mesmo modo que `/devops` consome o seu; le TODO `core/` (incl. architecture-vision/system-planes/harness como fronteiras) + TODO briefing; marca cada medida `[declarado|foresight, P0/P1/P2]`; NAO silencia gaps de foresight P0.
4. Apos materializacao: aciona `/brain-map rebuild`; **NAO** canoniza automaticamente; sugere `/canonize core/data-vision/`.

## Comandos de exemplo

```
/data-vision list                                # listar apenas o que o briefing descreve sobre dados
/data-vision enrich                              # pre-gate V1-V3 + 11 dominios + boundary map + flow map + medidas + anti-padroes + foresight
/data-vision enrich --domain=product-signal-strategy   # enriquecer apenas o dominio de tracking plan / North Star
/data-vision refresh                             # re-leitura idempotente + human-gate
```

## Pre-condicoes

- Briefing existe e foi minimamente populado.
- **Recomendado rodar APOS `/harness` e `/system-planes`** (consome Persistence/Context-Assembly dos planes + Memory do harness como fronteiras) e **ANTES de `/devops`, `/compliance` e `/security`** (devops consome a intencao de retencao/tiering; compliance le as classes de dado para dizer que regime incide sobre elas; security consome as mesmas classes para a mecanica de protecao).
- `metadata.yaml#active_track` resolvivel.
- Em modo `refresh`: `core/data-vision/` deve existir previamente.

## Pos-condicoes

- Pasta `{repo-root}/core/data-vision/` materializada **FLAT**:
  - `README.md` (visao geral + dominios aplicaveis + resumo V1-V3 + fronteiras consumidas).
  - `_posture-decisions.md` (registro V1-V3 — so em enrich).
  - `_boundary-map.md` (o contrato de fronteira: qual preocupacao de dados pertence a qual lente/capacidade downstream).
  - `_data-flow-map.md` (mapa macro dos fluxos de dados de produto — Mermaid LAZY).
  - 1 doc por dominio aplicavel: `{domain}.md` (medidas densas `[declarado|foresight, P0/P1/P2]` + Stack bindings quando stack declarada).
- Grafo materializado atualizado via `/brain-map rebuild`. `metadata.yaml` last_activity_at atualizado.

## Distincao canonica vs os irmaos transversais

| Aspecto | `/architecture-vision` | `/system-planes` | `/devops` | `/security` | `/data-vision` |
|---------|------------------------|------------------|-----------|-------------|----------------|
| Foco | Forma macro | Fronteiras do sistema | Postura de ENTREGA | Postura de SEGURANCA | Postura de DADOS & ANALYTICS |
| Catalogo canonico | 9 dim x 14 planes | 14 Integration Planes | 12 DevOps Delivery Domains | 12 Security Domains | 11 Data Domains |
| Lente 1a consumidora | — (upstream) | 22 (Systems) | 23+25 (Platform/Release) | 16 (Risks) | 3 (Data) + 26 (Analytics) |
| Posicao no pipeline | pre-briefing | pos-briefing | pos-data-vision | por ultimo | pos-system-planes, pre-devops |

## Posicao no pipeline

```
… /harness -> /system-planes -> /data-vision -> /devops -> /compliance -> /security -> /readiness -> modelagem
```

Posicao **soft** (recomendado, **nao-bloqueante**). `/readiness` emite `data_vision_not_materialized` severidade **medium** quando o projeto tem superficie de dados nao-trivial (analytics, experimentos, multi-fonte, IA com corpora) e `core/data-vision/` ausente.

## Referencias

- Agente acionado: `agents/briefing/briefing-data-vision.md`.
- Skill protocolar canonica (fonte da verdade taxonomica): `skills/data-vision-domains/SKILL.md`.
- Skill protocolar de producao **propria** (v1.68.0+, conjunto coeso de 5 partes — repertorio de impl-time: enforcement de data contract no CI, propagacao de apagamento ate o vector store, tracking plan tipado que quebra o build): `skills/data-vision-production-protocol/SKILL.md`. Ate v1.68.0 esta capacidade era a unica da familia transversal **sem** protocolo de producao proprio; v1.68.0 fecha o gap sem mover as fronteiras da Lente 3 (substrato fisico) nem da Lente 26 (tracking plan concreto + metodo estatistico).
- Skills irmas (familia transversal): `skills/architecture-vision/SKILL.md` + `skills/harness/SKILL.md` + `skills/system-planes/SKILL.md` + `skills/devops/SKILL.md` + `skills/compliance/SKILL.md` + `skills/security/SKILL.md`.
- Skill irma (canonizacao): `skills/canonize/SKILL.md`.
- Lentes consumidoras primarias: Lente 3 (Data) + Lente 26 (Analytics). Tambem Lentes 11 (Events), 19 (Cost), 21 (Harness), 28 (Privacy), 31 (Surfaces), 9 (Variability), 12 (Integrations).

ARGUMENTS: $ARGUMENTS

## Modo `verify` (v1.102.0+) — READ-ONLY

`/data-vision verify` percorre **toda** medida marcada `foresight` do catalogo materializado e confronta a afirmacao de ausencia com o corpus de insumo. Efeito unico: gravar `absence_checked_against[]` por medida. **Nao propoe, nao materializa, nao muta o corpo.**

**O defeito que ele fecha:** toda medida `foresight` afirma um fato sobre o corpus — *"isto nao esta la"* — e era **a unica classe de afirmacao do plugin sem verificacao**. Um `foresight` falso nao produz apenas uma proposta redundante: ele vira **gap canonico**, e priorizado, e a modelagem trabalha para fechar o que ja estava fechado — produzindo um segundo artefato sobre o mesmo assunto, que e pior que nenhum.

**Por que modo proprio e nao passo do `enrich`:** `enrich` **acrescenta** o que falta; `verify` **subtrai** o que nao faltava. Empilhadas na mesma invocacao, a segunda e lida atraves da primeira.

**Varredura completa, nunca amostral.** Medido no mesmo corpus: amostragem por suspeita deu **67%** de falsos, varredura completa deu **29%**. Quem amostra por suspeita amostra exatamente onde suspeita — a taxa da amostra **nao e** a taxa do conjunto, e a projecao esta errada por construcao.

**Termo-prova especifico, nunca generico** — a mesma disciplina do passo 4.5 do `/gate-stack`, pelo mesmo motivo aritmetico: falso negativo manda conferir a mao e custa pouco; falso positivo produz **cobertura fantasma** (a busca acende, ninguem confere, e a ausencia e declarada sobre uma verificacao que nao verificou nada).

**Saida:** o total percorrido ao lado das parcelas — *"N medidas, N verificadas, M refutadas"*. Sem o total, *"nenhuma refutada"* sobre uma varredura que nao rodou e **o mesmo texto** de um catalogo impecavel (`_core/EMPTY_EXTRACTION_INVARIANT.md`).
