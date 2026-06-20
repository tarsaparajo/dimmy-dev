---
parent: _core/MODELING_FRAMEWORK.md
split_axis: lentes
discriminator: lens-03-data
reading_contract: fragment_of_cohesive_set
cohesive_set_id: cs-modeling-framework
must_read_together_with:
  - _core/MODELING_FRAMEWORK/preambulo/fluxo-de-dados-e-particao.md
  - _core/MODELING_FRAMEWORK/lentes/lens-01-domain.md
  - _core/MODELING_FRAMEWORK/lentes/lens-02-requirements.md
  - _core/MODELING_FRAMEWORK/lentes/lens-03-data.md
  - _core/MODELING_FRAMEWORK/lentes/lens-04-behavior.md
  - _core/MODELING_FRAMEWORK/lentes/lens-05-experience.md
  - _core/MODELING_FRAMEWORK/lentes/lens-06-ui-macro.md
  - _core/MODELING_FRAMEWORK/lentes/lens-07-components.md
  - _core/MODELING_FRAMEWORK/lentes/lens-08-tests.md
  - _core/MODELING_FRAMEWORK/lentes/lens-09-variability.md
  - _core/MODELING_FRAMEWORK/lentes/lens-10-structural.md
  - _core/MODELING_FRAMEWORK/lentes/lens-11-events.md
  - _core/MODELING_FRAMEWORK/lentes/lens-12-integrations.md
  - _core/MODELING_FRAMEWORK/lentes/lens-13-orchestration.md
  - _core/MODELING_FRAMEWORK/lentes/lens-14-coupling.md
  - _core/MODELING_FRAMEWORK/lentes/lens-15-opportunities.md
  - _core/MODELING_FRAMEWORK/lentes/lens-16-risks.md
  - _core/MODELING_FRAMEWORK/lentes/lens-17-observability.md
  - _core/MODELING_FRAMEWORK/lentes/lens-18-evolution.md
  - _core/MODELING_FRAMEWORK/lentes/lens-19-cost.md
  - _core/MODELING_FRAMEWORK/lentes/lens-20-governance.md
  - _core/MODELING_FRAMEWORK/lentes/lens-21-harness.md
  - _core/MODELING_FRAMEWORK/lentes/lens-22-systems.md
  - _core/MODELING_FRAMEWORK/lentes/lens-23-platform.md
  - _core/MODELING_FRAMEWORK/lentes/lens-24-positioning.md
  - _core/MODELING_FRAMEWORK/lentes/lens-25-release.md
  - _core/MODELING_FRAMEWORK/lentes/lens-26-analytics.md
  - _core/MODELING_FRAMEWORK/lentes/lens-27-teams.md
  - _core/MODELING_FRAMEWORK/lentes/lens-28-privacy.md
  - _core/MODELING_FRAMEWORK/lentes/lens-29-content.md
  - _core/MODELING_FRAMEWORK/lentes/lens-30-support.md
  - _core/MODELING_FRAMEWORK/lentes/lens-31-surfaces.md
  - _core/MODELING_FRAMEWORK/posfacio-camada-meta.md
  - _core/MODELING_FRAMEWORK/posfacio-gates.md
---

> ⚠️  **FRAGMENTO DE CONJUNTO COESO (P19)** — Este arquivo é uma parte do substrato fragmentado `_core/MODELING_FRAMEWORK.md` (eixo `lentes`, discriminador `lens-03-data`). Ele NÃO é autossuficiente. Para entender o substrato corretamente, leia o conjunto coeso completo via `/brain-query cohesive MODELING_FRAMEWORK` ou abra o índice em `_core/MODELING_FRAMEWORK.md` e siga os `must_read_together_with[]` listados no frontmatter.
>
> **Conjunto coeso:** índice + preâmbulo + 31 lentes + 2 posfácios = 35 arquivos.

> ⚠️  **DEPRECATED em v1.13.0 — Superseded pelo MODELING_PORTAL.**
>
> Esta lente foi materializada em **dois artefatos canonicos** no Portal:
> - `_core/MODELING_PORTAL/core/lens-03-data/taxonomy.md` (termos taxonomicos + filosofia + heuristicas + bibliografia + ferramentas + anti-padroes)
> - `_core/MODELING_PORTAL/core/lens-03-data/axis-cross.md` (eixos + 7 arquetipos + regras invalidas R1-RN + heuristicas de calibracao)
>
> Eixos canonicos de decisao consolidados em `_core/DECISION_AXES_BY_LENS.md` (secao desta lente).
>
> Este arquivo e preservado para referencia historica e source-of-truth da narrativa original. Detalhes em `_core/MODELING_FRAMEWORK/DEPRECATED.md`. Sunset planejado para v2.0.0.


---

## 3) Modelagem de Dados
Modela persistência, schemas, tabelas, documentos, índices, constraints, relações, políticas de acesso, classificação de sensibilidade (PII, dados financeiros, saúde), modelos de consistência (forte, eventual, causal), particionamento e sharding, camadas de cache, read models vs write models (CQRS quando aplicável), migrações, ciclo de vida do dado (criação, retenção, arquivamento, expurgo), backup e estratégia de disaster recovery. Inclui **schema evolution** como disciplina explícita — mudanças aditivas, renomeações, splits, merges, colunas depreciadas com janela de convivência, versionamento de documentos e compatibilidade entre produtores e consumidores do mesmo schema. Modela **data lineage** ponta a ponta (origem do dado, transformações aplicadas, destinos, quem leu, quem alterou) para fins de debugging, auditoria regulatória e confiança analítica. Trata **Change Data Capture (CDC)** como fonte confiável de eventos a partir de mudanças no banco, alimentando o item 11 (Eventos) sem exigir dual-writes frágeis. Distingue **camadas quentes, mornas e frias** de armazenamento (dados transacionais em OLTP, analíticos em OLAP/warehouse/lakehouse, arquivos em object storage com tiers por custo e latência), a estratégia de **ETL/ELT** entre elas e o contrato semântico que atravessa cada salto. Em sistemas com IA, modela **vector stores e bases vetoriais** (estratégia de embedding, dimensão, métrica de similaridade, índice, chunking, reindexação, versionamento de embeddings, custo de ingestão e consulta) como classe específica de persistência que alimenta RAG (item 21). Inclui ainda a relação **índice vs custo vs latência** (cada índice acelera leitura mas aumenta escrita, storage e custo de backup) como decisão consciente, não como reflexo. Trata **chaves, IDs e identificadores** (UUID vs ULID vs snowflake vs sequencial; IDs opacos vs significativos; idempotency keys) como decisão arquitetural com implicações em privacidade, ordenação, debugging e integração externa.

**Eixos de Decisão.** Categorias de banco no sistema (apenas relacional / relacional + KV/cache / relacional + documento / poliglota completa — relacional + KV + documento + vector + search + warehouse). Modelo de consistência por bounded context (forte global / forte local com eventual entre contextos / eventual com CRDTs / causal). Posição CQRS (sem CQRS / CQRS por contexto sensível apenas / CQRS sistêmico). Estratégia de schema evolution (sempre aditiva / aditiva + janela de convivência para renames / migrações big-bang em janela de manutenção). Lineage (não rastreado / rastreado em pipelines analíticos / rastreado ponta a ponta para auditoria regulatória). CDC sim/não como fonte de eventos. Estratégia de ID (UUID v4 / UUID v7 ou ULID com ordenação temporal / sequencial inteiro / snowflake / IDs por bounded context com namespacing). Tier de armazenamento (apenas OLTP / OLTP + warehouse / OLTP + warehouse + lake/lakehouse). Vector store (sem IA → não / ao lado do OLTP via pgvector / vector store dedicado externo). Política de retenção (indefinida / por categoria de dado / por base legal — ligação com item 28).
