---
parent: skills/harness-production-protocol/SKILL.md
split_axis: parts
discriminator: 05-memoria-llmops-e-crosswalk
cohesive_set_id: cs-harness-production-protocol
must_read_together_with:
  - skills/harness-production-protocol/SKILL.md
  - skills/harness-production-protocol/parts/01-fundamentos-e-montagem-de-contexto.md
  - skills/harness-production-protocol/parts/02-loop-orquestracao-e-saida.md
  - skills/harness-production-protocol/parts/03-confiabilidade-e-economia.md
  - skills/harness-production-protocol/parts/04-guardrails-e-defesa-em-profundidade.md
  - skills/harness-production-protocol/parts/05-memoria-llmops-e-crosswalk.md
reading_contract: fragment_of_cohesive_set
---

> **AVISO — Este arquivo e fragmento.** Fragmento `05-memoria-llmops-e-crosswalk` do conjunto coeso `cs-harness-production-protocol`. Lido isolado, e doutrina parcial. O conjunto cobre: fundamentos e montagem de contexto (`01`), loop/orquestracao/saida (`02`), confiabilidade e economia (`03`), guardrails e defesa em profundidade (`04`), memoria/LLMOps/crosswalk (este arquivo). Indice em `skills/harness-production-protocol/SKILL.md`. **Lembrete de nivel:** agnostico de framework — nomes concretos de biblioteca resolvidos em runtime via Context7.

# Parte 05 — Memoria, LLMOps e Crosswalk

> Instancia as dimensoes **Memory** (o que persiste entre invocacoes e sessoes) e **Observability** (traces, avaliacoes, metricas) do harness canonico, mais as Camadas Transversais **T.3 Determinism Boundary**, **T.6 Evaluation & QA** e **T.8 Evolution & Lifecycle**. Fecha com o crosswalk que amarra o protocolo inteiro as 9 dimensoes.

## 1. Memoria

Distincao fundamental:

| Tipo | Escopo | Natureza |
|------|--------|----------|
| **Intra-sessao** | Dentro de uma conversa | E o **historico** — nao e "memoria" propriamente dita |
| **Inter-sessoes** (*across*) | Cruza todas as sessoes do usuario | E a **memoria** de fato |

Memoria inter-sessoes faz o agente lembrar preferencias e fatos mencionados numa conversa quando questionado em outra, de contexto limpo. Divide-se em tres tipos.

### 1.1 Memoria Procedural

**Como o agente deve agir** — regras gerais de comportamento que cruzam todas as sessoes. Armazenada tipicamente em **arquivo Markdown**. Uma **skill** e, essencialmente, memoria procedural. Exemplo concreto: instrucoes de comportamento ("responda sem bullet points, sem travessoes") sao memoria procedural inter-sessao. Se o usuario pede uma regra pontual numa sessao, ela vale so ali; sem instrucao, o agente segue a memoria procedural.

**Como e gravada:** quando o usuario expressa uma regra de comportamento ("a partir de agora responda sem travessoes"), a intencao e detectada — por um modelo anterior no pipeline (adiciona latencia/custo) **ou**, preferencialmente, por uma **tool call** do LLM principal. A ferramenta pega o historico + o pedido, transforma em regra via LLM e atualiza o arquivo de memoria procedural.

### 1.2 Memoria Episodica

**Eventos datados** — coisas que aconteceram em pontos especificos no tempo ("hoje o usuario fez tal coisa"). Vai montando um historico factual do usuario. Armazenada em bancos de dados relacionais.

### 1.3 Memoria Semantica

**Fatos e preferencias** que nao sao instrucoes nem eventos datados ("prefere X a Y"). Detectada por uma ferramenta cuja descricao cobre "fatos e preferencias do usuario"; o LLM normaliza a afirmacao e a armazena em **banco vetorial**. Na recuperacao, uma query semanticamente proxima faz a informacao ser injetada no contexto pelo score alto. E **RAG** aplicado a memoria.

### 1.4 Estrategias de gravacao: Hot Path vs. Scheduled

- **Hot path (tempo real):** enquanto o usuario conversa, o LLM chama a ferramenta de salvar memoria e responde.
- **Scheduled (consolidacao):** um *cron job* roda em intervalos (por exemplo, a cada poucos dias, de madrugada), pega todas as conversas recentes de cada usuario, respeita limites de contexto por lote (agrupando conversas ate um teto de tokens) e usa um LLM para **classificar** o conteudo em procedural, semantica e episodica.

Todas as tres memorias sao **injetadas no contexto efemero a cada prompt**.

> **Nota de seguranca (cruza com Parte 04):** memoria e superficie de ataque — *memory poisoning* (injetar um "fato" falso que sera recuperado depois) e *cross-tenant leakage* (memoria de um tenant vazando para outro) sao os dois anti-padroes canonicos. Toda escrita de memoria carrega o identificador de tenant; toda leitura filtra por ele.

## 2. Checkpointers

Em frameworks de grafo de estado, o sistema e um grafo onde cada no pode ser um LLM com seu proprio system prompt e funcao, possivelmente formando loops ate responder ao usuario.

**Problema:** se o sistema cai no meio da execucao, o usuario recebe erro e todo o progresso se perde.

**Solucao — checkpointer:** salva o **estado do grafo a cada passo** no banco (tipicamente um documento JSON indexado por id de thread). Ao voltar de uma falha, o sistema **retoma exatamente de onde parou**, sem reprocessar tudo.

**Capacidades habilitadas:**

- **Recuperacao de falha:** resume a partir do ultimo estado persistido.
- **Time travel:** como cada estado e armazenado, pode-se voltar a um no anterior e reexecutar a partir dali.
- **HITL eficiente:** num no critico com aprovacao humana (que pode levar dias), sem checkpointer a conexao ficaria aberta o tempo todo. Com checkpointer, **encerra-se a conexao**, libera-se processamento para outros usuarios e retoma-se quando a aprovacao chegar — horas, dias ou semanas depois.

**Cuidados operacionais:**

- **Limpeza:** o volume de escritas de estado cresce depressa (numero de nos x mensagens por usuario por dia x usuarios). Tenha um **job noturno** que apaga checkpoints de threads antigas (acima de uma semana ou um mes). HITL pendente ha semanas sem aprovacao pode ser descartado.
- **Pool de conexoes:** dimensione o pool do banco considerando **todos** os pontos de acesso (agente, checkpointers, memoria, login, cadastro). Regra pratica: ocupe no maximo cerca de 70% da capacidade de conexoes suportada, deixando folga para as demais funcionalidades do sistema.

## 3. LLMOps: Observabilidade, Avaliacao e CI/CD

A parte mais ignorada — e a que garante que tudo funcione. Todos os componentes anteriores sao *helpers* que fazem o agente funcionar melhor; a observabilidade e o que **mede** se estao funcionando.

### 3.1 Traces e Spans

- **Span:** uma acao executada no sistema (chamada de LLM, chamada de tool, chamada de API externa).
- **Trace:** um conjunto de spans, estruturado em **arvore hierarquica**.

Exemplo de hierarquia: uma chamada ao agente aciona uma busca na web, que aciona uma API externa; em seguida uma chamada ao LLM aciona a atualizacao de memoria procedural. A chamada externa e filha da busca, que e filha da chamada ao agente. Cada passo — guardrails, retries, idas e vindas — e salvo no trace.

**Metricas por span:** tokens de input/output, latencia, custo (derivado dos tokens), taxa de erros, taxa de chamada de ferramenta, e resultado de avaliacoes. Permitem diagnostico preciso ("esse usuario demorou muito — onde travou? a latencia da chamada externa estava altissima"). Sem observabilidade, isso e invisivel. Ferramentas de mercado de observabilidade para LLM sao resolvidas em runtime via Context7 quando a stack e decidida.

### 3.2 Avaliacoes

**LLM-as-a-judge:** um LLM com prompt contendo os criterios de qualidade julga a saida do agente em producao (por exemplo, criterios do que e um bom resumo -> pontuacao).

**Golden Set (golden dataset):** conjunto de duas colunas — input e output esperado — com casos curados manualmente. Roda-se o componente (por exemplo, um guardrail anti-jailbreak) contra o golden set e mede-se a taxa de acerto. A metrica em teste nao garante o mesmo valor em producao, mas da **confianca** de que o componente nao esta errando grosseiramente.

**Refinamento continuo:** crie o golden set uma vez com sua experiencia (pode pedir ajuda a um modelo *top tier* para gerar, com ressalvas — ver 3.4). O melhor enriquecimento vem de **producao**: quando um caso passa errado, use o trace para pegar o span do guardrail, extraia o input real, adicione ao golden set com o output esperado correto e refine o prompt do classificador ate passar naquele caso.

**Metricas — atencao ao desbalanceamento:** **acuracia e enganosa** com classes desbalanceadas (por exemplo, 90% de uma classe — um classificador que sempre responde essa classe tem 90% de acuracia e nenhuma utilidade). Use **precision, recall, F1-score** e analise a **matriz de confusao**.

**Qual metrica priorizar depende do custo do erro.** Precision e recall otimizam erros opostos, e a escolha e uma decisao de engenharia, nao de estatistica:

| Priorize... | Quando o erro caro e... | Exemplo |
|-------------|-------------------------|---------|
| **Recall** | Deixar passar um caso positivo (falso-negativo) | Guardrail de seguranca: nao pode deixar um jailbreak/ataque passar. Aceita-se bloquear alguns inocentes. |
| **Precision** | Marcar como positivo algo que nao e (falso-positivo) | Bloqueio de usuario legitimo, cobranca indevida: o falso-positivo tem custo alto de negocio/UX. |
| **F1** | Ambos importam de forma equilibrada | Classificacoes gerais sem assimetria clara de custo. |

Em guardrails de seguranca, quase sempre se **favorece recall** e se tolera precision menor — e preferivel revisar alguns bloqueios legitimos a permitir um ataque. Explicite esse trade-off ao definir o baseline do gate de CI.

### 3.3 Pipeline de CI/CD

- **Versionamento de prompt:** prompts devem ser versionados como codigo (v1, v2...) para comparacao e rollback.
- **Versionamento de config:** configuracao do modelo (por exemplo, temperatura), mudancas de ferramentas/descricoes, parametros de RAG (numero de resultados na busca semantica e por keyword, reranking).
- **Gate de CI:** bloqueia o deploy se alguma metrica ficar abaixo de um baseline. Por exemplo, so promove se o guardrail acertar acima de um limiar, se a latencia p95 estiver dentro do limite, se o custo/tokens estiver aceitavel.
- **Fluxo tipico:** abre PR -> roda dataset de eval no CI (usando o golden set) -> mede acuracia, *groundedness*, toxicidade, custo, latencia p95 -> gate bloqueia se abaixo do baseline -> promove para **staging** -> **canario** em producao -> **rollback automatico** se a metrica cai.

**Canario:** libera a nova versao gradualmente (5% -> 10% -> 25% -> 50% -> 100% da base) para detectar problemas com exposicao limitada.

**Rollback:** botao de retorno a versao anterior. Pode ser automatico, disparado por queda de metrica.

### 3.4 Dois cuidados criticos

- **Eval sem golden set versionado = sensacao, nao medicao.** Sem um conjunto de dados confiavel, curado e versionado, voce *acha* que melhorou mas nao sabe "de quanto para quanto". Meca.
- **LLM-as-a-judge tem vies.** Existe o **self-preference bias**: LLMs tendem a marcar como boas as respostas geradas por eles mesmos. **Calibre o juiz contra rotulos humanos** antes de confiar no score. Por isso vale criar algumas centenas de exemplos **manualmente** — e trabalhoso, mas entrega confiabilidade real a avaliacao.

## 4. Crosswalk — o protocolo x as 9 Dimensions x as Camadas Transversais

Tabela de sustentacao: onde cada topico deste protocolo instancia o vocabulario canonico de `harness-9-dimensions`. Referencia, nunca redefinicao — os nomes das dimensoes e camadas pertencem a skill de taxonomia.

| Topico do protocolo | Parte | Dimensao(oes) primaria(s) | Camada Transversal | Anti-padrao que previne |
|---------------------|-------|---------------------------|--------------------|-------------------------|
| System prompt estavel + montagem de contexto | 01 | Identity, Context | — | System prompt como dump ad hoc |
| Compressao de contexto (sumarizacao hierarquica ancorada) | 01 | Context, Memory | — | Estouro de janela silencioso; perda de ancoras factuais; agente que se perde do fio em conversa longa |
| Loop agentico + recursion limit | 02 | Skills, Protocols, Control | T.1 Loop | Loop eterno queimando creditos |
| Tool spec + registry + despacho | 02 | Skills, Protocols | — | Tool generica demais; risco transferido ao modelo |
| Erro-vira-contexto | 02 | Protocols, Control | T.4 Failure | Alucinacao de acao ("enviei o email") |
| Orquestracao multi-agente | 02 | Communication, Context | T.1 Loop | Contexto poluido; multi-agente sem ganho medido |
| Streaming | 02 | Communication, Observability | — | Conteudo indevido emitido antes do guardrail |
| Saida estruturada + validacao | 02 | Protocols | T.3 Determinism | JSON invalido quebrando o loop |
| Retry + backoff + jitter | 03 | Control | T.4 Failure | Thundering herd; retry de erro deterministico |
| Fallback multi-provedor | 03 | Control | T.4 Failure | Fallback no mesmo fornecedor; schema divergente na tool call |
| Idempotencia | 03 | Control, Permission | T.4 Failure | Cobranca dupla; registro duplicado |
| Caching (prompt/semantic/tool) | 03 | Context, Memory | T.5 Cost | Falso-positivo semantico; dado obsoleto com alta confianca |
| Rate limiting + orcamento | 03 | Control | T.5 Cost | Um ator drena a cota compartilhada |
| Guardrail de entrada em camadas | 04 | Permission | T.2 Trust, T.9 Security | PII vazada ao classificador; regex tentando cobrir semantica |
| Guardrail de saida + HITL | 04 | Permission, Communication | T.0 Human Oversight | Acao destrutiva sem aprovacao |
| Least privilege de tools | 04 | Permission | T.9 Security | Modelo como fronteira de autorizacao |
| Defesa contra prompt injection | 04 | Permission, Context | T.2 Trust, T.9 Security | Lethal trifecta; injecao indireta via conteudo recuperado |
| Memoria inter-sessoes | 05 | Memory | — | Memory poisoning; cross-tenant leakage |
| Checkpointers | 05 | Memory, Control | T.4 Failure | Progresso perdido na queda; conexao presa durante HITL |
| Observabilidade (traces/spans) | 05 | Observability | T.6 Evaluation | Diagnostico impossivel; custo invisivel |
| Golden sets + eval + CI gate | 05 | Observability | T.6 Evaluation, T.8 Evolution | Eval por sensacao; deploy que regride sem alarme |

**Sintese.** Construir um agente de IA em producao e, em quase sua totalidade, **construir o harness**. O LLM apenas gera texto; robustez, seguranca, custo e confiabilidade vem das camadas ao redor — e cada camada e mensuravel e ajustavel a partir do que a observabilidade revela em producao. E esse ciclo de medir, refinar e promover com seguranca que separa uma demo de um sistema confiavel.
