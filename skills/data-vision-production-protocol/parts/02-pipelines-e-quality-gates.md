---
parent: skills/data-vision-production-protocol/SKILL.md
split_axis: parts
discriminator: 02-pipelines-e-quality-gates
must_read_together_with:
  - skills/data-vision-production-protocol/SKILL.md
  - skills/data-vision-production-protocol/parts/01-contratos-e-evolucao-de-schema.md
  - skills/data-vision-production-protocol/parts/03-instrumentacao-e-taxonomia-de-eventos.md
  - skills/data-vision-production-protocol/parts/04-retencao-tiering-e-lineage-operacional.md
  - skills/data-vision-production-protocol/parts/05-experimentacao-e-activation-loops.md
reading_contract: fragment_of_cohesive_set
---

> **FRAGMENTO do conjunto coeso `cs-data-vision-production-protocol`.** Parte 02 de 5. Ler o índice + as 5 partes. Leitura parcial = `partial_substrate_read`.

# Parte 02 — Pipelines e Quality Gates

Instancia os domínios **(5) `data-quality-doctrine`** e **(1) `data-plane-topology`**.

## 1. Teste de dado é gate, não dashboard

- O teste roda **dentro do pipeline, entre os estágios**, e tem poder de **parar a promoção** do dado ao consumidor. Qualidade que só aparece num painel é qualidade descoberta depois que a decisão errada já foi tomada.
- Famílias canônicas de teste, por dataset:
  - **Freshness** — a partição mais recente é mais nova que o limite declarado.
  - **Volume** — a contagem da janela está dentro da faixa esperada (queda de 90% e explosão de 10x são o mesmo tipo de defeito).
  - **Completude** — campos obrigatórios não-nulos na proporção declarada.
  - **Unicidade / integridade referencial** — chave primária única, chave estrangeira resolvível.
  - **Distribuição / drift** — categorias novas inesperadas, deslocamento de média/proporção acima do tolerado.
- **Onde o teste roda importa:** na origem (o mais barato de corrigir), na transformação (onde a lógica erra) e antes da publicação (o gate final). Testar só no consumo é descobrir o erro no relatório final.

## 2. Thresholds declarados por dataset crítico

- Threshold é **declarado no contrato ou ao lado do dataset**, com número e janela — "freshness < 3h", "volume diário entre 0,6x e 1,8x a mediana de 28 dias", "`user_id` nulo <= 0,1%". Threshold implícito é opinião.
- **Severidade explícita por teste:** `block` (não promove), `warn` (promove e alerta), `observe` (registra tendência). A escolha é calibrada pelo custo do erro: dado que alimenta cobrança, decisão clínica ou modelo em produção tende a `block`; métrica exploratória tende a `warn`.
- **Nem todo dataset é crítico.** A lista de datasets críticos vem da postura em `core/data-vision/`; aplicar `block` em tudo produz pipeline sempre vermelho e time que ignora o vermelho.

## 3. Quarentena e dead-letter — a linha ruim não some

- Registro que viola o contrato vai para **quarentena/dead-letter com o motivo anexado** (regra violada, payload original, timestamp, origem), não é descartado nem escrito com valor default silencioso.
- **A quarentena tem dono e fila de reprocessamento**, com métrica de tamanho e idade — quarentena que só cresce é falha silenciosa com passo extra.
- **Decisão explícita por fluxo:** falha dura do lote (tudo ou nada, para dado financeiro/contábil) vs isolamento por linha (o lote passa, as linhas ruins param). Misturar os dois sem declarar produz dado parcial que parece completo.

## 4. Idempotência e reprocessamento

- **Toda escrita analítica é idempotente por chave de negócio + janela.** Rodar o mesmo job duas vezes produz o mesmo estado — `MERGE`/upsert por chave, ou substituição atômica de partição; nunca `INSERT` cego.
- **Backfill não duplica:** o reprocessamento de uma janela histórica substitui a janela inteira (partição como unidade), com registro de que foi reprocessada e por quê. Backfill sem essa disciplina é a origem clássica do número que muda sozinho.
- **Watermark / marca d'água explícita** para dado que chega atrasado: até quando uma janela fechada ainda aceita reescrita, e o que acontece com o que chega depois.
- **Fronteira:** o *agendamento, retry, execução e observabilidade de infraestrutura* do job pertencem ao `devops-production-protocol`; aqui é a **semântica** — o que significa rodar de novo sem estragar o dado.

## 5. Data observability e o dono do alerta

- Observabilidade de dado tem os mesmos sinais de qualquer serviço: frescura, volume, schema, distribuição, e **lineage do incidente** (quem consome o dataset quebrado — Parte 04).
- **Todo alerta tem dono nomeado e rota**, herdado do owner do data product (Parte 01). Alerta que cai num canal sem dono é ruído com carimbo de diligência.
- O alerta carrega **impacto declarado**: quais dashboards, modelos, sincronizações reversas e decisões dependem daquele dataset. Sem isso, o plantão não sabe se acorda alguém.
- **Fronteira da topologia (domínio 1):** quando o plano analítico é separado do transacional, o gate de qualidade mora **na fronteira de saída do plano analítico**, e a carga analítica não bate no OLTP — o *desenho* dos planos é decisão de postura + Lente 3; aqui é onde o gate se posiciona no fluxo.

**Foresight (por domínio):** qual decisão de produto seria tomada errada se um dataset específico estivesse silenciosamente incorreto — e existe teste que a impediria? Se o pipeline quebrar às 3h, quem é acionado e o alerta diz o que quebrou a jusante? Rodar o backfill do mês passado hoje produz exatamente o mesmo resultado, ou duplica?

> Para detalhamento na modelagem (Lente 3 — Data + Lente 26 — Analytics): as dimensões de qualidade priorizadas e a ferramenta concreta de teste/observability são refinadas na Lente 3; as métricas de negócio afetadas e o metric tree são da Lente 26; a mecânica de execução do pipeline é do `devops-production-protocol`.
