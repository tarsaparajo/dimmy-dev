---
parent: skills/data-vision-production-protocol/SKILL.md
split_axis: parts
discriminator: 04-retencao-tiering-e-lineage-operacional
must_read_together_with:
  - skills/data-vision-production-protocol/SKILL.md
  - skills/data-vision-production-protocol/parts/01-contratos-e-evolucao-de-schema.md
  - skills/data-vision-production-protocol/parts/02-pipelines-e-quality-gates.md
  - skills/data-vision-production-protocol/parts/03-instrumentacao-e-taxonomia-de-eventos.md
  - skills/data-vision-production-protocol/parts/05-experimentacao-e-activation-loops.md
reading_contract: fragment_of_cohesive_set
---

> **FRAGMENTO do conjunto coeso `cs-data-vision-production-protocol`.** Parte 04 de 5. Ler o índice + as 5 partes. Leitura parcial = `partial_substrate_read`.

# Parte 04 — Retenção, Tiering e Lineage Operacional

Instancia os domínios **(9) `data-retention-tiering-intent`**, **(6) `lineage-provenance-scope`** e **(10) `ai-data-provenance`**.

## 1. Retenção e tiering como job real

- A política de retenção só existe quando existe **job com dono, agenda e evidência de execução**: última execução, quantos registros moveu/apagou, por qual classe de dado, e o alerta quando não roda. Política em documento sem job é retenção infinita com boa intenção.
- **TTL por classe de dado**, não por tabela: cada classe declarada em `core/data-vision/` (evento bruto, agregado, log de aplicação, PII de conta encerrada, artefato de modelo) tem prazo próprio e destino próprio.
- **Tiering hot/warm/cold** com critério de movimentação declarado (idade, frequência de acesso) e **caminho de leitura do frio ainda funcional** — dado arquivado que ninguém consegue reler é dado apagado com custo de armazenamento.
- **Fronteira:** o *design físico* do tiering (formato, partição, classe de armazenamento) é da **Lente 3**; o *custo* é da **Lente 19**; a *mecânica de execução, backup e DR* é do `devops-production-protocol`; a **obrigação legal** de reter ou apagar é de `/compliance` + `compliance-production-protocol`. Aqui é o mecanismo que executa e prova.

## 2. Propagação de apagamento ponta a ponta

**Este é o mecanismo que `compliance-production-protocol` parte 02 (RTBF) e `security-production-protocol` parte 04 invocam como REQUISITO.** Lá está o dever de apagar; aqui está o como de apagar em toda superfície onde o dado fisicamente existe.

- **O apagamento é um fluxo com estados, não uma chamada.** Recebe a solicitação (com o identificador resolvido), enumera as superfícies, executa por superfície, registra resultado e prazo de cada uma, e fecha com **evidência auditável** — o registro do apagamento sobrevive ao dado apagado.
- **Superfícies canônicas a percorrer** (a lista concreta do projeto sai do `_data-flow-map`):

| Superfície | Mecanismo típico | Armadilha |
|---|---|---|
| Banco primário | delete real ou anonimização irreversível | soft-delete cosmético que deixa a PII |
| Réplicas de leitura | propagação pela replicação | réplica lógica desalinhada |
| Backups / snapshots | apagamento no vencimento do backup, com prazo declarado | prazo indefinido = dado eterno |
| Caches e filas | invalidação por chave + expiração da mensagem em trânsito | payload parado numa DLQ |
| Search index | delete do documento + reindex | documento órfão sem chave |
| Warehouse / lakehouse | reescrita da partição, não `DELETE` lógico | cópia derivada esquecida |
| **Embeddings / vector store** | remoção do vetor **e do texto-fonte do chunk** | o chunk sobrevive ao registro original |
| Logs e telemetria | expiração por retenção + redaction | PII que nunca deveria ter entrado (Parte 03) |
| Destinos de reverse-ETL | propagação ao destino operacional | ferramenta de terceiro fora do inventário |

- **Idempotência e reexecução:** o fluxo pode ser rodado de novo com segurança e reporta o que já estava apagado. **Prazo por superfície** é declarado (o backup pode levar até o vencimento; o primário é imediato) — prazo não declarado é o modo mais comum de falhar o dever regulatório.
- **A prova é um teste**, não uma promessa: um caso que cria um sujeito de teste, o propaga por todas as superfícies e verifica ausência em cada uma.

## 3. Lineage instrumentado

- **Lineage é emitido pelo pipeline, não desenhado à mão.** Cada execução emite início/fim, inputs e outputs com identidade estável, e a transformação aplicada — no padrão **OpenLineage-style** (job, run, dataset, facets). Diagrama mantido manualmente está errado no dia seguinte.
- O lineage responde às duas perguntas operacionais: **impacto** ("o que quebra se eu mudar esta coluna" — alimenta o gate da Parte 01) e **origem** ("de onde veio este número do dashboard" — alimenta o alerta da Parte 02).
- **Granularidade declarada:** dataset-level como default barato; column-level onde a auditoria ou o custo do erro exigem. Column-level em tudo é caro sem retorno.
- **Fronteira:** a *trilha de auditoria regulatória* (o que precisa ser provável a um auditor e por quanto tempo) é de `/compliance` + `security-production-protocol`; a **emissão técnica da proveniência** é daqui.

## 4. Proveniência de corpora de IA

- Todo corpus de treino/eval/RAG carrega um **manifesto versionado**: quais fontes de dado de produto entraram, com que filtro, em que data, sob que base declarada, e qual versão do corpus está ativa em produção.
- **Rastreabilidade bidirecional:** de um registro de produto para os chunks/vetores derivados dele (necessário para o apagamento da §2), e de uma saída do modelo para os documentos que a fundamentaram.
- **O ingest do corpus reusa os gates das partes anteriores:** contrato da fonte (Parte 01), qualidade e drift (Parte 02), varredura de PII (Parte 03). Corpus é dataset — não escapa do regime só porque alimenta um modelo.
- **Fronteira:** *chunking, embedding, refresh e golden sets* são da **Lente 21** + `harness-production-protocol`; o *vector store físico* é da **Lente 3**. Aqui é a proveniência do dado de produto que os alimenta.

**Foresight (por domínio):** após um apagamento executado hoje, em quantas superfícies físicas o dado ainda existe — e quem sabe listar todas? Quando um número de dashboard estiver errado, quanto tempo leva para chegar à coluna de origem? Que dado de produto já entrou num embedding de onde ninguém sabe removê-lo?

> Para detalhamento na modelagem (Lente 3 — Data + Lente 26 — Analytics): tiering e retenção físicos, formato e vector store são da Lente 3; a ferramenta concreta de lineage/catálogo é refinada nas Lentes 3 e 26; custo de armazenamento é da Lente 19; a obrigação regulatória e a base legal são de `/compliance` + Lente 28.
