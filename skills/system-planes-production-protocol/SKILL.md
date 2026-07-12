---
name: system-planes-production-protocol
description: "Skill protocolar canonica (v1.43.0+) — protocolo de engenharia para operar em producao os planes de integracao de um sistema com Cognitive Harness: trabalho duravel (filas, workers, sagas, DLQ, backpressure, outbox/inbox), eventos e contratos (event backbone, ordering, schema registry, versionamento, CDC), estado/cache/tenancy (cache em camadas, invalidacao, stampede, persistencia, isolamento multi-tenant, secrets), borda e entrega (edge/admission, rate limiting, timeouts em cascata, webhooks com reentrega, outbound com retry) e operacao/deploy/observabilidade (blue-green/canary/rollback, config/flags, golden signals, tracing cross-plane, runbooks, capacity). Protocolo irmao de harness-production-protocol — enquanto aquele cobre o INTERIOR de um agente (loop, guardrails, memoria), este cobre as FRONTEIRAS onde o sistema inteiro se conecta ao mundo (os 14 Integration Planes). Consumida primariamente por architecture-vision-writer e secundariamente por briefing-system-planes, lens-22-systems, lens-13-orchestration e a camada de implementacao. NAO invocavel diretamente. Agnostico de framework — nomes concretos de biblioteca resolvidos em runtime via Context7."
non_user_invocable: true
protocol_skill_role: internal_canonical_reference
substrate_status: cohesive_index
cohesive_set_id: cs-system-planes-production-protocol
split_axis: parts
parts:
  - skills/system-planes-production-protocol/parts/01-trabalho-duravel.md
  - skills/system-planes-production-protocol/parts/02-eventos-e-contratos.md
  - skills/system-planes-production-protocol/parts/03-estado-cache-e-tenancy.md
  - skills/system-planes-production-protocol/parts/04-borda-e-entrega.md
  - skills/system-planes-production-protocol/parts/05-operacao-deploy-e-observabilidade.md
reading_contract: cohesive_index_of_set
---

# Skill Protocolar — System Planes em Producao

**Tipo:** Skill protocolar interna, nao invocavel diretamente. Indice de conjunto coeso fragmentado por P19.
**Introduzida em:** v1.43.0.
**Consumidor primario:** `architecture-vision-writer` (desenha o cruzamento Harness x System Planes ponta a ponta antes do briefing — consome este protocolo para descrever com fidelidade de producao como o fluxo mestre atravessa os planes: filas e workers, event backbone, cache e tenancy, borda e entrega, deploy e observabilidade de infraestrutura).
**Consumidores secundarios:** `briefing-system-planes` (enrich — instancia estas praticas por plane em `core/system-planes/`), `lens-22-systems` + `lens-13-orchestration` + `lens-17-observability` (modelagem — refinam os planes com estas praticas), `impl-backend` / `impl-executor` / `impl-reviewer` (implementacao e revisao de componentes de infraestrutura — verificam que a implementacao materializa estas praticas).
**Companheiras:** `skills/harness-integration-planes/SKILL.md` (os 14 Integration Planes canonicos que este protocolo instancia em codigo de producao), `skills/harness-9-dimensions/SKILL.md` (as 9 dimensoes internas que os planes materializam), `skills/harness-production-protocol/SKILL.md` (protocolo irmao — producao do interior do agente).

> **Este arquivo e o INDICE de um conjunto coeso fragmentado por P19.** O conteudo vive em 5 fragmentos sob `skills/system-planes-production-protocol/parts/`. Para consumir o protocolo completo, **ler o conjunto coeso inteiro** — leitura parcial e detectada como `partial_substrate_read` (severidade critica) pelos revisores. Cada parte abre com banner de fragmento.

---

## 1. Filosofia canonica

Um sistema com Cognitive Harness nao e so um agente — e um **organismo distribuido** cujo agente e apenas o nucleo de decisao. Ao redor dele vivem os **14 Integration Planes** (skill `harness-integration-planes`): as fronteiras funcionais onde o sistema recebe o mundo (Channel, Edge), transforma o input (Pre-Processing), monta contexto (Context Assembly), decide (Reasoning), age (Action), pede aprovacao (HITL), entrega (Outbound), se observa (Observability), se administra (Operations) e persiste (Persistence, Cross-Cutting). Cada plane e uma fronteira com contrato proprio, modo de falha proprio e disciplina de producao propria.

**A tese central que organiza este protocolo:** *a robustez de um sistema agentico em producao mora nas fronteiras, nao no modelo.* O `harness-production-protocol` cobre o INTERIOR do agente — o loop, os guardrails, a memoria, o pipeline de eval. Este protocolo cobre o TECIDO CONECTIVO — as filas que sustentam o trabalho quando ele nao cabe num request sincrono, os eventos que propagam fatos sem acoplar produtores a consumidores, o cache que evita recomputar o caro, o isolamento que impede um tenant de ver o outro, a borda que absorve o abuso, o deploy que troca a versao sem derrubar o sistema, e a observabilidade que atravessa todos os planes para que um problema em um deles seja diagnosticavel a partir de qualquer outro. Um agente perfeito atras de uma fila mal desenhada, um contrato de evento sem versao ou um cache que serve dado obsoleto e um sistema fragil.

Este protocolo e, por construcao, uma **LENTE DE RECOMENDACAO — nunca de imposicao**. Melhores praticas sao recomendacoes calibradas por trade-off; o operador e a modelagem decidem o que aplicar dado o contexto concreto.

---

## 2. Invariantes deste protocolo

Espelham as invariantes de `harness-production-protocol` §2. Violacao = anti-padrao operacional detectavel.

1. **Autocontido.** Nao referencia nenhuma fonte externa de origem. Doutrina propria e autossuficiente.
2. **Agnostico de framework (INVARIANTE CENTRAL).** Nivel de engenharia de producao — praticas, criterios de decisao e trade-offs. Conceitos duradouros (durable queue, dead-letter queue, backpressure, outbox, schema registry, cache stampede, tenancy pool/silo, canary) pelo nome estavel; **nomes literais de produto, biblioteca, broker ou nuvem NAO sao cravados** — resolvidos em runtime pelos agentes consumidores via Context7. No architecture-vision, aparecem pelo papel ubiquo (durable queue, event backbone, cache backbone).
3. **Sem exemplos de codigo.** A pratica em prosa e tabelas — nunca em blocos de codigo executavel. A pratica descrita sobrevive a troca de broker/framework.
4. **Recomendacoes calibradas por custo do erro.** Escolhas (at-least-once vs exactly-once, cache-aside vs write-through, silo vs pool, sync vs async) sao decisoes de engenharia com trade-off explicito — o protocolo explicita o trade-off e recomenda o default.
5. **Enriquecimento aditivo.** Evolucoes acrescentam, nunca truncam praticas ja canonizadas.
6. **Vocabulario canonico dos planes preservado.** Os 14 planes mantem os nomes canonicos de `harness-integration-planes`. Este protocolo os INSTANCIA em codigo de producao, nao os renomeia.

---

## 3. Doutrina Context7 (resolucao de nomes de infraestrutura em runtime)

Consequencia da Invariante 2: **os nomes concretos de broker, banco, cache, orquestrador de fila e plataforma de observabilidade sao resolvidos pelos agentes consumidores no ponto de uso**, nunca cravados aqui.

- **`architecture-vision-writer`** cita o papel ubiquo (`durable queue`, `event backbone`, `cache backbone`, `relational system of record`) — nunca o produto; a stack concreta e sinal nao-vinculante que alimenta o Stack Gate.
- **`briefing-system-planes`** e **`lens-22-systems`**, ao instanciar para uma stack decidida, consultam Context7 (fallback web) para os nomes atuais.
- **`impl-backend`** e **`impl-executor`** resolvem os nomes concretos via Context7 no momento da escrita do codigo.

> **Regra pratica:** escopo restrito por consulta (uma capacidade por query — ex.: "como configurar uma dead-letter queue", "como isolar dados por tenant em pool com row-level security"). Registrar a consulta na evidencia do artefato materializado.

---

## 4. Estrutura do conjunto coeso

| Parte | Arquivo | Conteudo | Planes que instancia |
|-------|---------|----------|----------------------|
| 01 | `parts/01-trabalho-duravel.md` | Filas duraveis, workers, sagas, idempotencia de infra, DLQ, backpressure, outbox/inbox, retry de infra | ③ Durable Workflow, ⑪ Outbound |
| 02 | `parts/02-eventos-e-contratos.md` | Event backbone, pub/sub, ordering/duplicacao/perda, schema contracts + registry, versionamento de contrato, CDC | ③ Durable Workflow, ⑭ Cross-Cutting |
| 03 | `parts/03-estado-cache-e-tenancy.md` | Cache em camadas + invalidacao + stampede, persistencia de estado, tenancy (silo/pool/bridge), secrets e credential broker | ⑬ Persistence, ⑤ Identity & Tenancy, ⑭ Cross-Cutting |
| 04 | `parts/04-borda-e-entrega.md` | Edge & admission, rate limiting/quotas, timeouts em cascata, webhooks (assinatura, reentrega, ACK), entrega outbound com retry | ① Channel, ② Edge & Admission, ⑪ Outbound |
| 05 | `parts/05-operacao-deploy-e-observabilidade.md` | Deploy (blue-green/canary/rollback), config/flags, golden signals, tracing cross-plane, runbooks, capacity/custo + crosswalk praticas x 14 planes | ⑩ Observability, ⑫ Operations, ⑭ Cross-Cutting |

---

## 5. Como e consumido (por agente)

### 5.1 Por `architecture-vision-writer` (desenho pre-briefing)
Le este protocolo integralmente (conjunto coeso — segue `parts[]`). No Portal P5 (Fronteiras) e P6 (Fisiologia) da metodologia `architecture-vision-narrative`, usa estas praticas para descrever, no nivel de papel ubiquo, como o fluxo mestre atravessa cada plane ativo: onde ha fila duravel e worker, onde ha event backbone, como o cache e invalidado, como o tenant e isolado, como a borda absorve o abuso, e como o sistema faz deploy e se observa. Nunca crava produto.

### 5.2 Por `briefing-system-planes` (enrich no briefing)
Le este protocolo integralmente. Consulta Context7 para os nomes atuais da stack decidida. Instancia as praticas por plane em `core/system-planes/planes/{plane-id}/`, alinhadas aos contratos de fronteira e failure modes.

### 5.3 Por `lens-22-systems`, `lens-13-orchestration` e camada de implementacao
As lentes refinam os planes na modelagem. `impl-backend`, `impl-executor` e `impl-reviewer` verificam que a implementacao materializa as praticas canonizadas (idempotencia de escrita na fila, DLQ configurada, contratos de evento versionados, isolamento de tenant, timeouts em cascata) — divergencia = finding `system_planes_fidelity_gap`.

---

## 6. Edges materializados

- **`derived_from`** — cada parte -> este indice (5 edges).
- **`sibling_of`** — cada parte <-> cada outra parte do mesmo split.
- **`cohesive_sets[cs-system-planes-production-protocol]`** — entrada no indice de conjuntos coesos.
- **`consults_canonical`** (declarado pelos consumidores) — `architecture-vision-writer` / `briefing-system-planes` / `lens-22-systems` -> esta skill (`consultation_kind: protocol_skill`).

Re-fragmentacao futura (adicionar parte) exige atualizar `must_read_together_with[]` em TODAS as parts + neste indice + tabela §4.

---

## 7. Referencias cruzadas

- **Skill companheira (taxonomia dos 14 planes):** `skills/harness-integration-planes/SKILL.md`.
- **Skill companheira (9 dimensoes internas):** `skills/harness-9-dimensions/SKILL.md`.
- **Protocolo irmao (producao do interior do agente):** `skills/harness-production-protocol/SKILL.md`.
- **Metodologia consumidora primaria:** `skills/architecture-vision-narrative/SKILL.md`.
- **Agentes consumidores:** `agents/briefing/architecture-vision-writer.md`, `agents/briefing/briefing-system-planes.md`, `agents/modeling/wave-3/lens-22-systems.md`, `agents/modeling/wave-6/lens-13-orchestration.md`, `agents/implementing/impl-backend.md`, `agents/implementing/impl-executor.md`, `agents/implementing/impl-reviewer.md`.
- **Doutrina MCP/Context7:** `_core/ARCHITECTURAL_PLAYBOOK/secoes/secao-09-mcps-fallbacks.md` §9.
