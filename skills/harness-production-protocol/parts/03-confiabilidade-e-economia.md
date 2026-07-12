---
parent: skills/harness-production-protocol/SKILL.md
split_axis: parts
discriminator: 03-confiabilidade-e-economia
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

> **AVISO — Este arquivo e fragmento.** Fragmento `03-confiabilidade-e-economia` do conjunto coeso `cs-harness-production-protocol`. Lido isolado, e doutrina parcial. O conjunto cobre: fundamentos e montagem de contexto (`01`), loop/orquestracao/saida (`02`), confiabilidade e economia (este arquivo), guardrails e defesa em profundidade (`04`), memoria/LLMOps/crosswalk (`05`). Indice em `skills/harness-production-protocol/SKILL.md`. **Lembrete de nivel:** agnostico de framework — nomes concretos de biblioteca resolvidos em runtime via Context7.

# Parte 03 — Confiabilidade e Economia

> Instancia a dimensao **Control** (limites, retries, condicoes de parada) e as Camadas Transversais **T.4 Failure & Resilience** e **T.5 Cost & Unit Economics** do harness canonico.

## 1. Retries com exponential backoff + jitter

Ferramentas e provedores falham (por exemplo, o motor de busca cai). Configure retentativas com **backoff exponencial** (fator 2), progredindo em uma sequencia crescente de esperas — tipicamente 4s, 8s, 16s, 32s, 64s, 128s. Aplique retry **tanto nas tools quanto no proprio LLM**, e onde mais fizer sentido (inclusive guardrails nao deterministicos).

O **jitter** adiciona aleatoriedade ao tempo de espera para evitar o *thundering herd*: se mil usuarios falham no mesmo instante, sem jitter todos retentam simultaneamente e sobrecarregam o servidor. Com jitter, cada retentativa cai em um instante levemente diferente, distribuindo a carga e **aumentando a probabilidade de sucesso**. O padrao canonico e *full jitter*: sortear a espera real uniformemente entre zero e o teto de backoff daquela tentativa.

**Cuidado ao combinar retry com o loop agentico.** Retry de rede (falha transitoria, mesma requisicao) e diferente de retry semantico (o LLM refaz a chamada porque errou os parametros). O primeiro e responsabilidade do harness; o segundo emerge naturalmente do loop (Parte 02, secao 1.2). Nao empilhe os dois sem limite, ou o produto `retries x recursion_limit` explode o custo. **So faca retry de erros transitorios** (timeout, 5xx, conexao) — nunca de erros deterministicos (4xx de validacao), que vao falhar igual em toda tentativa.

## 2. Fallbacks entre provedores

Se o LLM primario retorna erro **500** (falha do lado do provedor — distinto de **429**, rate limit), roteie para um modelo alternativo. Use **provedores diferentes**, tipicamente tres em cascata de fornecedores distintos.

Nao adianta ter um modelo primario e outro do mesmo fornecedor como fallback: se o fornecedor cai, ambos caem. A diversidade de provedores e o que garante alta disponibilidade. Combine fallbacks com retry no LLM.

**Distincao operacional entre 429 e 500.** Sao falhas de naturezas opostas e pedem respostas opostas:

| Codigo | Significado | Resposta correta |
|--------|-------------|------------------|
| **429** | Rate limit — *seu* problema (excedeu a cota) | Backoff/enfileiramento; trocar de provedor pode so transferir o estouro. Considere degradar para modelo menor. |
| **500 / 5xx** | Falha do provedor — problema *deles* | **Fallback** para outro provedor; retry no mesmo tende a falhar de novo. |

Um ponto sutil de fallback: modelos diferentes tem formatos de tool call e de saida ligeiramente diferentes. Se voce roteia de um provedor para outro no meio de um loop com historico ja acumulado, garanta que o harness normaliza o schema de mensagens/ferramentas entre providers, ou o fallback quebra na primeira tool call.

## 3. Idempotencia (critico para escritas)

Retries em acoes de escrita sao perigosos. Considere uma ferramenta que faz uma cobranca: se o gateway processa a cobranca mas o sistema cai **antes** de o retorno chegar ao contexto do LLM, um retry **cobra o usuario duas vezes**.

**Toda acao de escrita precisa de idempotencia.** Use um identificador — um id de thread (uma por conversa) ou de usuario (quando o usuario so tem uma conversa) — como base da chave. A garantia necessaria: **chamar a ferramenta N vezes produz o mesmo efeito de chama-la uma vez**. Aplica-se a cobrancas, criacao de registros no CRM, criacao de usuarios (evitando duplicatas), etc. — tipicamente registrando no banco que a operacao ja foi executada.

**Mecanismo concreto — idempotency key.** A chave precisa ser estavel e especifica da operacao (nao so do usuario): tipicamente um hash de `thread_id + nome_da_acao + parametros`. O padrao e *checar-antes-de-executar* e *persistir-apos-executar*, idealmente numa transacao: antes de executar, consultar se aquela chave ja foi processada e, em caso afirmativo, devolver o mesmo resultado sem reexecutar; caso contrario, executar e persistir o resultado atrelado a chave.

Dois reforcos valem: (1) delegue a idempotencia **tambem** ao provedor externo quando ele suportar (muitos gateways aceitam uma chave de idempotencia propria no cabecalho), criando dupla protecao na borda deles; (2) o registro no banco e a execucao devem ser atomicos o suficiente para que uma queda entre as duas etapas nao deixe estado inconsistente — dai o uso de transacao ou de uma restricao de unicidade na chave.

## 4. Caching

Caching reduz latencia e custo ao evitar operacoes caras repetidas. E um conceito de arquitetura de software (nao exclusivo de IA), com metodos como *cache-aside*, *write-behind*, *write-through* e *read-through*.

### 4.1 Prompt Caching

O tipo mais facil de implementar e o de maior impacto: **ate 90% de economia** no custo de tokens de input.

**Como funciona:** o cache e acionado quando o **prefixo** do prompt nao muda. O que tipicamente nao muda e o **system prompt** — dai a exigencia (Parte 01) de coloca-lo primeiro e jogar tudo que e dinamico para o final. Prefixo instavel = zero aproveitamento de cache.

**Fundamento — KV Caching:** vem da arquitetura Transformer. O calculo de atencao usa tres matrizes por token — **Query, Key, Value (QKV)**. Na fase de *prefill*, essas matrizes sao calculadas para cada token; como as matrizes **Key** e **Value** dos tokens do prefixo ja foram computadas, elas sao **reutilizadas** em vez de recalculadas. Essa economia intrinseca do modelo e o que os provedores expoem como prompt caching.

**Operacional:** alguns provedores aplicam automaticamente; outros exigem solicitacao explicita via API e cobram uma especie de "aluguel" pelo cache no servidor deles. E um ajuste no prompt, nao na arquitetura do seu codigo.

### 4.2 Semantic Caching

Para chatbots de FAQ/e-commerce onde poucas perguntas representam a maioria dos casos. Faca o **embedding da query** do usuario e armazene em **banco vetorial**. Quando outra pergunta semanticamente equivalente chega (por exemplo, duas formas de perguntar quais produtos a loja vende), recupera-se a resposta por **similaridade de cosseno** — o mesmo fundamento do RAG — sem executar tools nem chamar o LLM. So cacheie informacoes que **raramente mudam** (nao cacheie, por exemplo, prazo de entrega que varia por regiao).

**Risco central — o falso-positivo semantico.** O perigo do semantic cache e servir a resposta cacheada para uma pergunta que *parece* proxima mas quer coisa diferente. "Posso trocar o produto?" e "Posso cancelar o produto?" tem embeddings vizinhos, mas respostas opostas. O parametro que controla isso e o **limiar de similaridade (threshold)**: acima dele, serve o cache; abaixo, vai ao fluxo completo. Threshold baixo demais -> respostas erradas (perde-se em precisao); alto demais -> cache raramente acerta (perde-se em cobertura). Ajuste-o empiricamente com um golden set (Parte 05) e trate-o como um parametro versionado. Some a isso a **invalidacao por conteudo**: se a informacao-fonte muda, o cache semantico daquela resposta precisa ser expirado, senao voce serve dado obsoleto com alta confianca.

### 4.3 Tool Caching

Cacheie o resultado de chamadas caras ao banco quando o retorno **nao varia por usuario nem por tempo** — por exemplo, numero de funcionarios de uma empresa, catalogo de produtos de um chatbot interno. Em vez de o LLM chamar a tool que consulta o banco (com latencia e conexao aberta), busca-se numa camada de cache muito mais rapida e barata.

### 4.4 Invalidacao (TTL)

Defina um **TTL** (time-to-live) coerente com a volatilidade do dado (4h, 1 dia — nunca 1 ano para dados que mudam). No padrao *cache-aside*: tenta o cache -> se invalido/ausente, busca no banco -> grava o resultado no cache -> proxima leitura ja vem do cache.

## 5. Rate Limiting e Orcamento de Custo

A secao 2 trata do 429 do *provedor*. Falta o outro lado: **voce** precisa limitar seus proprios usuarios, ou um unico ator satura o sistema e/ou estoura seu custo de API.

- **Limites por usuario/tenant:** requisicoes por minuto e **orcamento de tokens** por janela de tempo. Um agente em loop pode consumir muitos tokens por turno; sem teto por usuario, um caso patologico (ou abusivo) drena a cota compartilhada.
- **Teto de custo por conversa/thread:** combine com o recursion limit (Parte 02, secao 1.4) um limite de **custo acumulado**; ao atingi-lo, encerre com mensagem em vez de continuar gastando.
- **Enfileiramento e degradacao graciosa:** sob pico, enfileirar (com backpressure) ou **degradar para um modelo menor/mais barato** e preferivel a devolver erro. Isso se conecta ao jitter (secao 1): distribuir carga e a mesma disciplina.
- **Distincao de responsabilidade:** rate limit *da sua aplicacao* (voce define e aplica) nao e o rate limit *do provedor* (429, voce respeita). O primeiro protege seu custo e sua disponibilidade; o segundo e uma restricao externa.
