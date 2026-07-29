---
parent: skills/compliance-production-protocol/SKILL.md
split_axis: parts
discriminator: 02-dsr-e-rtbf
must_read_together_with:
  - skills/compliance-production-protocol/SKILL.md
  - skills/compliance-production-protocol/parts/01-consent-e-bases-legais.md
  - skills/compliance-production-protocol/parts/03-evidencia-auditavel-e-records.md
  - skills/compliance-production-protocol/parts/04-residency-e-transferencia-internacional.md
  - skills/compliance-production-protocol/parts/05-terceiros-dpa-e-vendor-compliance.md
reading_contract: fragment_of_cohesive_set
---

> **FRAGMENTO do conjunto coeso `cs-compliance-production-protocol`.** Parte 02 de 5. Ler o índice + as 5 partes. Leitura parcial = `partial_substrate_read`.

# Parte 02 — DSR e RTBF

Instancia os domínios **(2) privacy-data-protection-regimes** e parte de **(4) records-evidence-audit-trail**.

## 1. O catálogo de direitos e o fluxo DSAR ponta a ponta

- Os direitos do titular formam um **catálogo operável**, não uma lista no documento de privacidade: **acesso** (o que vocês têm sobre mim), **portabilidade** (me devolva em formato utilizável), **correção**, **oposição** e restrição de tratamento, **apagamento** (Parte 02 §3), **revisão de decisão automatizada** (quando o domínio (10) aplica) e **informação sobre compartilhamento com terceiros** (cruza Parte 05).
- **Ponta a ponta significa: canal de entrada -> identificação do titular -> descoberta do dado -> execução -> resposta -> evidência.** Um DSAR que depende de um engenheiro rodando queries a mão não é um fluxo; é uma promessa que quebra no volume ou no prazo.
- **Descoberta é o elo mais frágil.** Responder "o que vocês têm sobre mim" exige saber onde o dado do titular pode estar — o inventário de sistemas e a cartografia do dado vêm de `core/data-vision/`; o requisito de que o inventário exista e esteja vivo é daqui.
- **Um DSAR é um caso, com estado.** Recebido, identidade verificada, em execução, respondido, recusado (com motivo legal), prorrogado. Estado implícito na caixa de e-mail do jurídico não sobrevive a auditoria.
- **Recusa fundamentada é parte do fluxo**, não sua falha: pedido desproporcional, dado sujeito a retenção obrigatória (Parte 03) ou direito de terceiro conflitante são desfechos legítimos, desde que registrados com a base.

## 2. Acesso, portabilidade, correção e oposição

- **Portabilidade em formato legível por máquina** — estruturado, comum e interoperável (JSON/CSV com schema documentado), não um PDF que só um humano consegue ler. O critério é o dado poder ser levado a outro fornecedor.
- **O escopo do export é declarado**: dado fornecido pelo titular, dado observado pelo sistema, e (com fronteira explícita) dado inferido/derivado. O export que omite o inferido sem dizer é uma resposta incompleta disfarçada de completa.
- **Export não pode vazar terceiros.** Conversas, comentários e registros compartilhados carregam dado de outras pessoas; a filtragem/redação é requisito do export, e a mecânica de sanitização está no `security-production-protocol`.
- **Correção propaga.** Corrigir só no registro-mestre e deixar o valor antigo em réplicas, índices e derivados analíticos é correção cosmética — o mesmo grafo de propagação do apagamento se aplica, em modo update.
- **Oposição precisa de efeito técnico**, exatamente como a revogação de consent (Parte 01 §7): o tratamento contestado para, e a parada é observável.

## 3. RTBF e apagamento com propagação completa

- O apagamento só é real quando **percorre todo o tecido onde o dado se replicou**. O inventário mínimo de destinos: **banco primário**, **réplicas de leitura**, **backups e snapshots**, **caches** (aplicação, CDN, edge), **índice de busca**, **warehouse/lakehouse analítico**, **embeddings e vector store**, **filas e tópicos com retenção**, **logs e telemetria**, **exports e relatórios materializados**, **sistemas de terceiros** (Parte 05).
- **A mecânica de propagação pelo tecido de dados está no `data-vision-production-protocol` parte 04** — lineage, ordem de propagação, reprocessamento de derivados. Este protocolo declara o **requisito**: nenhum destino fica fora do plano, e cada destino tem um desfecho declarado (apaga, anonimiza irreversivelmente, ou justifica retenção legal).
- **Embeddings e vector store são o caso moderno mais esquecido.** Texto pessoal vetorizado continua sendo dado pessoal: o vetor precisa de chave de origem que permita localizar e remover, e artefatos derivados (índices compactados, modelos ajustados sobre o corpus) precisam de decisão explícita — reindexar, recortar ou retreinar.
- **Backups têm regime próprio.** Apagar dentro de um backup imutável é normalmente inviável; o padrão aceito é **suprimir na restauração** (lista de supressão aplicada em qualquer restore) com o ciclo natural de expiração do backup declarado. A mecânica de backup/restore é do `devops-production-protocol`; o requisito de supressão-no-restore é daqui.
- **Soft-delete cosmético é anti-padrão**: marcar `deleted_at` e continuar servindo o dado em relatórios, buscas e caches não cumpre a obrigação.
- **Anonimização irreversível é alternativa legítima ao apagamento** quando a métrica agregada precisa sobreviver — desde que seja de fato irreversível (sem chave de reidentificação guardada em lugar nenhum), o que é uma afirmação técnica verificável, não uma intenção.

## 4. Verificação de identidade do titular sem criar novo vetor

- **O paradoxo canônico:** para proteger o dado, verifica-se quem pede; ao verificar, coleta-se mais dado e cria-se um caminho novo de exfiltração. Um DSAR de acesso mal verificado é um vazamento completo com aparência de conformidade.
- **Proporcionalidade:** usar o vínculo de autenticação que já existe (sessão autenticada, e-mail verificado da conta, canal in-app) antes de pedir documento. Pedir documento a quem já está logado é coleta excessiva.
- **Descarte do artefato de verificação** logo após a decisão; nunca arquivar cópia de documento junto ao caso por conveniência.
- **Anti-enumeração e anti-abuso:** respostas e tempos uniformes para titular existente e inexistente, e limite de taxa no canal de DSAR. Os controles concretos estão no `security-production-protocol` partes 01 e 03.
- **Titular representado** (procurador, responsável legal, inventariante) é caminho previsto com prova de representação — e é o vetor mais explorado.

## 5. SLA legal por regime como requisito operacional

- O prazo de resposta **varia por regime e por tipo de direito**, e a prorrogação (quando existe) tem condições próprias. O valor corrente é resolvido via Context7 e registrado com a data de consulta — nunca cravado como constante eterna.
- **O prazo é instrumentado como SLO de conformidade:** relógio que começa na recepção do pedido (não na identificação), alerta em fração do prazo (por exemplo, na metade e às vésperas), e escalonamento antes do estouro. Prazo legal sem alarme é prazo que estoura.
- **O relógio não pausa por dependência interna.** Se o dado está num terceiro, o prazo do titular continua correndo — daí a obrigação contratual de tempo de resposta do processador (Parte 05).
- **Fila de DSAR é capacidade planejada**, não exceção: volume, sazonalidade (campanhas, incidentes) e custo por atendimento entram no dimensionamento.

## 6. A trilha do atendimento como evidência

- Cada DSR produz um **registro de evidência**: pedido recebido (canal, timestamp), método de verificação de identidade, escopo determinado, sistemas percorridos, desfecho por sistema, artefato entregue (hash, não o conteúdo), e o responsável.
- **Evidência ≠ log operacional.** O registro do atendimento é prova de conformidade, com retenção própria e integridade exigida — a distinção e o repertório completo estão na Parte 03; a mecânica de tamper-evidence está no `security-production-protocol` parte 05.
- **O que se guarda para provar o apagamento** é o registro do ato, não o dado apagado. Guardar uma cópia do que foi excluído "para comprovar" anula o próprio apagamento.
- **Métrica de conformidade viva:** taxa de atendimento dentro do prazo, tempo mediano, distribuição por tipo de direito e por regime — é o que um auditor pede primeiro e o que o time descobre tarde demais quando não é medido.

**Foresight (por domínio):** se um titular pedir apagamento hoje, em quantos lugares físicos o dado dele ainda existirá amanhã — incluindo backups, índice de busca, warehouse e vector store? Quem consegue disparar um export completo de um titular sem ser ele, e o que essa pessoa precisa provar? O relógio do prazo legal está instrumentado com alarme, ou o time descobre o estouro quando o titular reclama ao regulador?

> Para detalhamento na modelagem (Lente 20 — Governance + Lente 28 — Privacy): o fluxo DSR vira processo com RACI, cadência de teste (fire drill de RTBF) e prova auditável; a Lente 28 modela a DPIA do fluxo de verificação de identidade; a topologia concreta de propagação é resolvida com `core/data-vision/` pós-Stack Gate.
