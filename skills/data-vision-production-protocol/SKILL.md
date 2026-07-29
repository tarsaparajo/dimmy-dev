---
name: data-vision-production-protocol
description: "Skill protocolar canônica (v1.68.0+) — protocolo de engenharia para materializar em produção a postura de dados & analytics de um projeto: contratos de dados e evolução de schema (data contract como artefato executável e versionado, validação em CI como gate de breaking change, expand-contract para dado e evento, versionamento com janela de coexistência, schema registry), pipelines e quality gates (freshness/volume/completude/unicidade/drift como gate e não como dashboard, thresholds por dataset crítico, quarentena e dead-letter, idempotência e backfill que não duplica, data observability com dono do alerta), instrumentação e taxonomia de eventos (tracking plan como código que gera tipos, convenção Object-Action, propriedades obrigatórias e contrato de identidade anonymous-id -> user-id, PII-free por design no ingest, consistência cross-surface), retenção/tiering e lineage operacional (job de retenção com dono e evidência, propagação de apagamento ponta a ponta incluindo embeddings e vector store, lineage instrumentado no padrão OpenLineage-style, proveniência de corpora de IA) e experimentação e activation loops (wiring de assignment/atribuição, guardrails e SRM em produção, disciplina anti-peeking, reverse-ETL com contrato, frescor do loop de ativação). Como os protocolos irmãos devops/security e diferente de harness/system-planes (agnósticos de framework), este PERMITE literais de padrão (spec de data contract, schema registry, OpenLineage, testes de dado no pipeline, SRM) com sintaxe exata resolvida em runtime via Context7. Consumida primariamente por briefing-data-vision (enrich) e impl-backend/impl-executor (implementação), secundariamente por impl-reviewer (fidelidade — data_vision_fidelity_gap), lens-03-data e lens-26-analytics. NÃO invocável diretamente. Fronteira definidora: este protocolo possui o COMO de produção do dado e nunca re-materializa o substrato físico de persistência (Lente 3), o tracking plan concreto e o método estatístico (Lente 26), o transporte de evento (Lente 11), a mecânica de pipeline/backup/DR (devops), a proteção do dado (security) nem a obrigação regulatória (compliance)."
non_user_invocable: true
protocol_skill_role: internal_canonical_reference
substrate_status: cohesive_index
cohesive_set_id: cs-data-vision-production-protocol
split_axis: parts
parts:
  - skills/data-vision-production-protocol/parts/01-contratos-e-evolucao-de-schema.md
  - skills/data-vision-production-protocol/parts/02-pipelines-e-quality-gates.md
  - skills/data-vision-production-protocol/parts/03-instrumentacao-e-taxonomia-de-eventos.md
  - skills/data-vision-production-protocol/parts/04-retencao-tiering-e-lineage-operacional.md
  - skills/data-vision-production-protocol/parts/05-experimentacao-e-activation-loops.md
reading_contract: cohesive_index_of_set
---

# Skill Protocolar — Data & Analytics em Produção

**Tipo:** Skill protocolar interna, não invocável diretamente. Índice de conjunto coeso fragmentado por P19.
**Introduzida em:** v1.68.0.
**Consumidor primário:** `briefing-data-vision` (no enrich — consome este protocolo para dar às medidas P0/P1 de cada Data Domain aplicável densidade de produção, com o mecanismo concreto e não só a intenção) e `impl-backend` / `impl-executor` (implementação — materializam contrato, gate de qualidade, instrumentação, job de retenção e wiring de experimento nas superfícies de dado).
**Consumidores secundários:** `impl-reviewer` (verifica que a implementação materializa a postura canonizada em `core/data-vision/` — divergência sem ADR local = finding `data_vision_fidelity_gap`, severidade `high`), `lens-03-data` e `lens-26-analytics` (modelagem — refinam com artefato concreto o que aqui é repertório de padrão).
**Companheiras:** `skills/data-vision-domains/SKILL.md` (os 11 Data Domains canônicos que este protocolo instancia em mecanismo de produção), `skills/security-production-protocol/SKILL.md` (fronteira produção x proteção), `skills/devops-production-protocol/SKILL.md` (fronteira semântica de dado x mecânica de pipeline), `skills/compliance-production-protocol/SKILL.md` (fronteira mecanismo x obrigação regulatória).

> **Este arquivo é o ÍNDICE de um conjunto coeso fragmentado por P19.** O conteúdo vive em 5 fragmentos sob `skills/data-vision-production-protocol/parts/`. Para consumir o protocolo completo, **ler o conjunto coeso inteiro** — leitura parcial é detectada como `partial_substrate_read` (severidade crítica) pelos revisores. Cada parte abre com banner de fragmento.

---

## 1. Filosofia canônica

A **postura de dados e analytics** declarada em `core/data-vision/` (os 11 Data Domains + `_posture-decisions` + `_boundary-map` + `_data-flow-map`) é a intenção; este protocolo é a **ponte para o mecanismo concreto** que a materializa em produção. Entre a medida "exigir contrato na fronteira analítica" e o commit que a implementa há um repertório de técnica — como o contrato vira arquivo versionado, onde o gate roda no CI, o que exatamente falha o build, como a quebra é comunicada ao consumidor — e esse repertório vive aqui.

**A tese central:** *dado em produção é um contrato executado, não um diagrama de fluxo.* Um `_boundary-map` impecável atrás de um schema que muda sem gate, um job de retenção que ninguém executa, um tracking plan que existe só no Notion, ou um apagamento que para no banco primário e deixa o embedding intacto — isso é uma postura de dados que não chegou à produção. Este protocolo cobre o *como* de cada território: contrato e evolução de schema, pipelines e quality gates, instrumentação e taxonomia, retenção/tiering e lineage, experimentação e activation loops.

**A reversão de doutrina (v1.68.0).** Até v1.68.0 o plugin declarava explicitamente que `/data-vision` era a única capacidade da cadeia transversal `/harness -> /system-planes -> /data-vision -> /devops -> /compliance -> /security` **sem protocolo de produção próprio**, sob a justificativa de que "as Lentes 3 (Data) e 26 (Analytics) carregam a doutrina concreta". v1.68.0 **reverte essa declaração de forma estreita e explícita**, e a razão é precisa: a fronteira original continua intacta — a Lente 3 continua dona do **substrato físico de persistência** (paradigma de banco, sharding, schema físico, vector store físico) e a Lente 26 continua dona do **tracking plan concreto e do método estatístico** — mas nenhuma das duas carrega o **repertório de produção no impl-time**: *como um data contract é de fato enforçado no CI, como um job de retenção de fato propaga um apagamento até o vector store, como um tracking plan de fato vira tipo que quebra o build quando um evento não declarado é emitido.* Esse repertório não pertencia a ninguém; era o gap. É ele — e só ele — que este protocolo acrescenta. Não é uma contradição da doutrina anterior: é a correção do escopo dela.

**Diferença dos protocolos irmãos.** Como `devops-production-protocol` e `security-production-protocol` (e diferente de `harness-production-protocol` / `system-planes-production-protocol`, agnósticos de framework), este protocolo **PERMITE literais de padrão** — spec de data contract, schema registry, formato de teste de dado no pipeline, OpenLineage, SRM, reverse-ETL — porque o mecanismo de produção do dado é inseparável da técnica que o implementa. A **sintaxe exata** (nome de chave no YAML de contrato, assinatura do teste, nome do evento de lineage) é resolvida em runtime via Context7 no ponto de uso.

Este protocolo é, por construção, uma **LENTE DE RECOMENDAÇÃO — nunca de imposição**. Mecanismos são recomendações calibradas por custo do erro; o operador, a modelagem (Lentes 3 e 26) e a superfície real de dados decidem o que aplicar.

---

## 2. Invariantes deste protocolo

1. **Autocontido.** Doutrina própria e autossuficiente; não referencia fonte externa de origem.
2. **Ponte de literais concretos (INVARIANTE CENTRAL).** PERMITE nomes de mecanismo no nível de padrão (data contract versionado, schema registry, expand-contract, testes de freshness/volume/unicidade, quarentena, OpenLineage-style, SRM, reverse-ETL). Conceitos duradouros pelo nome estável; **sintaxe literal exata resolvida em runtime via Context7** — nunca cravada aqui como verdade congelada.
3. **Sem código executável completo.** A prática em prosa, tabelas e shapes esqueléticos — nunca um arquivo de contrato, teste ou pipeline pronto para copiar. O implementador resolve o literal em runtime.
4. **Recomendações calibradas por custo do erro.** Escolhas (gate bloqueante vs alerta, quarentena vs falha dura, contrato em toda fronteira vs só nas críticas, tiering agressivo vs conservador) são decisões de engenharia com trade-off explícito.
5. **Enriquecimento aditivo.** Evoluções acrescentam, nunca truncam mecanismos já canonizados.
6. **Vocabulário canônico dos domínios preservado.** Os 11 Data Domains mantêm os `domain_id` canônicos de `data-vision-domains` (`data-plane-topology`, `product-signal-strategy`, `data-product-catalog`, `data-contract-posture`, `data-quality-doctrine`, `lineage-provenance-scope`, `experimentation-readiness`, `analytical-activation-loop`, `data-retention-tiering-intent`, `ai-data-provenance`, `cross-surface-data-consistency`). Este protocolo os INSTANCIA em mecanismo de produção, não os renomeia.
7. **Fronteira do COMO de produção do dado (INVARIANTE DEFINIDORA).** Este protocolo possui **o COMO de produção do dado** — o mecanismo que faz a postura ser verdade no repositório e no runtime. Ele **nunca re-materializa**: o **substrato físico de persistência** (paradigma de banco, sharding, schema físico, vector store físico) da **Lente 3**; o **tracking plan concreto e o método estatístico** da **Lente 26**; o **transporte de evento** (outbox, CQRS, sagas) da **Lente 11**; o **custo** da **Lente 19**; **chunking/embedding/golden sets** da **Lente 21** + `harness-production-protocol`; a **mecânica de pipeline, backup, DR e região** do `devops-production-protocol`; a **proteção do dado** (RLS, redaction, controle de acesso) do `security-production-protocol`; e a **obrigação regulatória** (retenção legal, RTBF como dever, base legal, DSR) de `/compliance` + `compliance-production-protocol`. Este protocolo **referencia** esses donos em cada parte. Quando um mecanismo daqui é invocado como REQUISITO por outro protocolo — caso central: a propagação de apagamento da Parte 04, que `compliance-production-protocol` parte 02 (RTBF) e `security-production-protocol` parte 04 citam como requisito — o mecanismo é daqui e o dever é de lá.

---

## 3. Doutrina Context7 (resolução de literais de mecanismo em runtime)

Consequência da Invariante 2: **os nomes concretos de spec de contrato, framework de teste de dado, cliente de lineage, SDK de instrumentação e plataforma de experimento são resolvidos pelos agentes consumidores no ponto de uso**, nunca cravados aqui.

- **`briefing-data-vision`** cita o mecanismo pelo padrão (`data contract versionado com gate de breaking change no CI`, `teste de freshness por dataset crítico`, `tracking plan gerando tipos`, `propagação de apagamento ponta a ponta`) e, quando a stack foi declarada nos sinais, consulta Context7 para nomear a ferramenta atual ao preencher "Stack bindings".
- **`impl-backend`** e **`impl-executor`** resolvem os nomes concretos via Context7 no momento da escrita (o formato de contrato decidido no Stack Gate, a sintaxe do teste no orquestrador escolhido, a API do emissor de lineage).
- **`lens-03-data`** e **`lens-26-analytics`**, ao instanciar para a stack decidida (Fase 2 pós-Stack Gate), consultam Context7 para os nomes atuais.

> **Regra prática:** escopo restrito por consulta (uma capacidade por query — ex.: "como declarar um teste de freshness no orquestrador X", "como validar compatibilidade de schema contra o registry Y", "como emitir evento de lineage no padrão OpenLineage"). Registrar a consulta na evidência do artefato.

---

## 4. Estrutura do conjunto coeso

| Parte | Arquivo | Conteúdo | Domínios que instancia |
|-------|---------|----------|------------------------|
| 01 | `parts/01-contratos-e-evolucao-de-schema.md` | Data contract como artefato executável e versionado, validação em CI como gate de breaking change, expand-contract para dado e evento, versionamento e deprecação com janela de coexistência, schema registry, owner/SLA do data product | (4) `data-contract-posture`, (3) `data-product-catalog` |
| 02 | `parts/02-pipelines-e-quality-gates.md` | Testes de dado como gate (freshness, volume, completude, unicidade, distribuição/drift), thresholds por dataset crítico, quarentena e dead-letter, idempotência e backfill sem duplicação, data observability e o dono do alerta | (5) `data-quality-doctrine`, (1) `data-plane-topology` |
| 03 | `parts/03-instrumentacao-e-taxonomia-de-eventos.md` | Tracking plan como código gerando tipos, convenção Object-Action, propriedades obrigatórias, contrato de identidade e o merge anonymous -> user, PII-free por design no ingest, consistência cross-surface | (2) `product-signal-strategy`, (11) `cross-surface-data-consistency` |
| 04 | `parts/04-retencao-tiering-e-lineage-operacional.md` | Retenção/tiering como job real com dono e evidência, **propagação de apagamento ponta a ponta** (o mecanismo invocado por compliance/security), lineage instrumentado OpenLineage-style, proveniência de corpora de IA | (9) `data-retention-tiering-intent`, (6) `lineage-provenance-scope`, (10) `ai-data-provenance` |
| 05 | `parts/05-experimentacao-e-activation-loops.md` | Wiring de assignment/atribuição e fronteira com feature flags, guardrails e SRM em produção, disciplina operacional anti-peeking, reverse-ETL com contrato, latência e frescor do loop de ativação | (7) `experimentation-readiness`, (8) `analytical-activation-loop` |

---

## 5. Como é consumido (por agente)

### 5.1 Por `briefing-data-vision` (enrich em `core/data-vision/`)
Lê este protocolo integralmente (conjunto coeso — segue `parts[]`). Ao formular cada medida P0/P1 de um domínio aplicável, usa o repertório daqui para dar à medida densidade acionável — o mecanismo, não só a intenção ("contrato exigido nesta fronteira" vira "contrato versionado no repositório do produtor + gate de compatibilidade no CI + janela de coexistência declarada"). Não crava produto no `core/data-vision/`: cita o mecanismo pelo padrão e preenche "Stack bindings" quando a stack foi declarada, consultando Context7 para os nomes atuais.

### 5.2 Por `impl-backend` e `impl-executor` (implementação)
Quando a task toca superfície de dado (schema de dataset/evento, pipeline, instrumentação, job de retenção, wiring de experimento, sincronização reversa) com `core/data-vision/` canonizado, `impl-backend` inclui os `{domain}.md` aplicáveis + `_boundary-map.md` no contexto e referencia este protocolo para o repertório de mecanismo; `impl-executor` resolve os nomes concretos via Context7 e materializa. A stack decidida no Stack Gate nunca é contradita, e a fronteira da Invariante 7 é respeitada — o que é da Lente 3, da Lente 26, do devops, do security ou do compliance é referenciado, não reimplementado aqui.

### 5.3 Por `impl-reviewer`, `lens-03-data` e `lens-26-analytics` (fidelidade e modelagem)
`impl-reviewer` verifica que a implementação materializa a postura canonizada (contrato presente e gateado, testes de dado como gate e não como painel, evento tipado pela taxonomia, job de retenção com evidência, apagamento propagado às superfícies declaradas, experimento com guardrail) — divergência sem ADR local = finding `data_vision_fidelity_gap` (severidade `high`, exige ack). As Lentes 3 e 26 consomem este protocolo como repertório ao modelar o artefato concreto, sem transformá-lo em decisão de substrato ou de método estatístico.

---

## 6. Edges materializados

- **`derived_from`** — cada parte -> este índice (5 edges).
- **`sibling_of`** — cada parte <-> cada outra parte do mesmo split.
- **`cohesive_sets[cs-data-vision-production-protocol]`** — entrada no índice de conjuntos coesos.
- **`consults_canonical`** (declarado pelos consumidores) — `briefing-data-vision` / `impl-backend` / `impl-executor` / `impl-reviewer` / `lens-03-data` / `lens-26-analytics` -> esta skill (`consultation_kind: protocol_skill`).

Re-fragmentação futura (adicionar parte) exige atualizar `must_read_together_with[]` em TODAS as parts + neste índice + tabela §4.

---

## 7. Referências cruzadas

- **Skill companheira (taxonomia dos 11 domínios):** `skills/data-vision-domains/SKILL.md` — o `_boundary-map.md` que ela define é o contrato de fronteira que a Invariante 7 executa.
- **Fronteira mecanismo x proteção:** `skills/security-production-protocol/SKILL.md` (RLS, redaction, controle de acesso, tenant isolation).
- **Fronteira semântica de dado x mecânica de pipeline:** `skills/devops-production-protocol/SKILL.md` (execução, agendamento, backup/DR, região).
- **Fronteira mecanismo x obrigação regulatória:** `skills/compliance-production-protocol/SKILL.md` (retenção legal, RTBF como dever, base legal, DSR).
- **Protocolos irmãos agnósticos de framework:** `skills/harness-production-protocol/SKILL.md` (chunking/embedding/golden sets), `skills/system-planes-production-protocol/SKILL.md`.
- **Protocolo irmão de contrato síncrono:** `skills/api-contract-protocol/SKILL.md` (contrato de API; aqui, contrato de dado/evento).
- **Agentes consumidores:** `agents/briefing/briefing-data-vision.md`, `agents/implementing/impl-backend.md`, `agents/implementing/impl-executor.md`, `agents/implementing/impl-reviewer.md`.
- **Lentes consumidoras:** `agents/modeling/wave-3/lens-03-data.md`, `agents/modeling/wave-8/lens-26-analytics.md`.
- **Doutrina MCP/Context7:** `_core/ARCHITECTURAL_PLAYBOOK/secoes/secao-09-mcps-fallbacks.md` §9.
