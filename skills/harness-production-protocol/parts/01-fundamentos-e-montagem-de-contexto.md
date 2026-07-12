---
parent: skills/harness-production-protocol/SKILL.md
split_axis: parts
discriminator: 01-fundamentos-e-montagem-de-contexto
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

> **AVISO — Este arquivo e fragmento.** Fragmento `01-fundamentos-e-montagem-de-contexto` do conjunto coeso `cs-harness-production-protocol`. Lido isolado, e doutrina parcial. O conjunto cobre: fundamentos e montagem de contexto (este arquivo), loop/orquestracao/saida (`02`), confiabilidade e economia (`03`), guardrails e defesa em profundidade (`04`), memoria/LLMOps/crosswalk (`05`). Indice em `skills/harness-production-protocol/SKILL.md`. **Lembrete de nivel:** este documento e agnostico de framework — os nomes concretos das primitivas de biblioteca sao resolvidos em runtime via Context7 pelos agentes consumidores.

# Parte 01 — Fundamentos e Montagem de Contexto

> Instancia as dimensoes **Identity** (o que o agente e, o system prompt estavel) e **Context** (o que o agente sabe na hora da execucao, como o contexto e montado e comprimido) do harness canonico.

## 1. Fundamentos: LLM, Harness e Agente

Um **LLM** e uma maquina de gerar texto: recebe texto, preve o proximo token mais provavel e devolve texto. Ele **nao** chama ferramentas, nao pesquisa na internet, nao gerencia o proprio contexto, nao faz caching e nao se protege de inputs indevidos. Tudo aquilo que **nao e gerar texto** e responsabilidade de codigo externo.

**Harness** e o nome dado a esse codigo: toda a camada que envolve o LLM e lhe confere capacidade de agir, proteger-se, otimizar custo e persistir estado. A relacao se resume assim:

> **Agente = LLM + Harness**

O termo *agente* deriva de *agere* (agir). Um LLM isolado nao age — apenas gera texto. Ele passa a agir quando o harness lhe fornece **atuadores** (mecanismos para executar acoes no mundo) e **sensores** (mecanismos para receber o feedback dessas acoes de volta no contexto). Um agente de codigo ou uma interface de chat sao agentes nesse sentido: o LLM e o nucleo, mas o gerenciamento de contexto, a busca na web e a execucao de acoes sao harness.

**Implicacao pratica:** o trabalho do engenheiro de IA em producao e, em quase sua totalidade, **construir o harness**. O LLM e um componente que se acopla; o valor e a robustez do sistema estao em tudo que o cerca.

## 2. Montagem do Contexto da Requisicao

O `user_prompt` **nao** e enviado sozinho ao LLM. O contexto efemero (montado em *runtime*) e composto, no minimo, por tres blocos concatenados numa ordem especifica:

| Ordem | Bloco | Origem |
|-------|-------|--------|
| 1 | **System prompt** | Estatico, definido pela aplicacao |
| 2 | **Historico da conversa** | Puxado do banco e formatado como string |
| 3 | **Ultima mensagem do usuario** | `user_prompt` da requisicao atual |

O historico geralmente retorna do banco como um array; aplica-se uma transformacao para converter cada mensagem no formato de string esperado antes de concatenar.

**A ordem nao e arbitraria.** O bloco estavel (system prompt) deve vir **primeiro** e o dinamico (mensagem do usuario) por **ultimo**. Essa disposicao e pre-requisito para o *prompt caching* (ver Parte 03): qualquer conteudo dinamico no inicio invalida o cache. **Regra:** dados dinamicos (data, hora, contexto variavel) vao para o **final** do prompt; o prefixo deve permanecer o mais estavel possivel.

## 3. Compressao de Contexto

Conversas longas e uploads extensos podem estourar a janela de contexto. Aplique uma condicional **antes** de chamar o LLM para comprimir quando um limiar de tokens for atingido.

**Estimativa de tokens — duas abordagens:**

- **Heuristica (recomendada como padrao):** numero de tokens aproximadamente igual ao numero de caracteres dividido por quatro. Barata e de baixa latencia; funciona bem, especialmente para ingles. E a mesma heuristica usada por agentes autonomos para compressao de contexto.
- **Tokenizer real:** modelo *encode-only* que conta tokens com precisao. Tem **latencia maior**, pode ser **pago** e, para modelos fechados, nem sempre esta disponivel. Use apenas quando a precisao exata for necessaria.

**Exemplo de gatilho:** para uma janela de um milhao de tokens, disparar a compressao quando a estimativa `caracteres / 4` ultrapassar a metade da janela (~500 mil tokens).

**Estrategias de compressao:**

- **Sumarizacao:** enviar o historico a um LLM que retorna uma versao resumida.
- **Poda (pruning):** parar de puxar o historico completo e buscar apenas as ultimas N mensagens, descartando as mais antigas.

A escolha depende do caso: sumarizacao preserva informacao semantica ao custo de uma chamada extra; poda e mais barata mas descarta contexto antigo.

**Detalhe de implementacao — onde colocar a condicional.** A verificacao vive **dentro** do loop agentico (Parte 02), avaliada a cada iteracao antes de montar o contexto e chamar o LLM. Como o historico cresce a cada tool call (o resultado de cada ferramenta e concatenado), o mesmo turno pode passar do limiar no meio da execucao; checar so na entrada do turno nao basta. O padrao concreto: estimar os tokens do contexto combinado (system prompt + historico + user prompt), e quando ultrapassa o limiar de compressao, substituir o historico pela versao sumarizada ou podada antes de concatenar e chamar o modelo.

**Ressalva:** a sumarizacao e destrutiva — informacao que o modelo precisar depois pode ter sido descartada no resumo. Em fluxos onde precisao factual importa (dados numericos, IDs, decisoes anteriores), prefira poda + preservacao de ancoras (system prompt, ultimas N mensagens, e um bloco fixo de "fatos consolidados") a resumir tudo. A compressao tambem **invalida o prompt cache** a partir do ponto alterado, entao ha um trade-off entre economizar janela e perder o desconto de caching.

### 3.1 Sumarizacao hierarquica com preservacao de ancoras (conversas longas)

A sumarizacao ingenua — "quando estourar, resuma tudo o que passou numa versao curta" — resolve a janela mas perde o fio: o agente esquece uma decisao tomada trinta mensagens atras, ou reintroduz uma pergunta que ja foi respondida, porque o resumo achatou o detalhe que importava. Para agentes de **conversa longa** ou **orquestracao multi-turno** (onde o mesmo thread se estende por dezenas ou centenas de trocas), o padrao de producao e a **sumarizacao hierarquica ancorada** — comprimir em camadas, incrementalmente, preservando um esqueleto que nunca e comprimido.

O contexto efemero passa a ser montado em quatro faixas, da mais estavel (topo, cacheavel) a mais volatil (fim):

| Faixa | Conteudo | Compressao |
|-------|----------|------------|
| **System prompt** | Identidade estavel do agente | Nunca comprimido — e o prefixo do prompt cache (Secao 2). |
| **Bloco de ancoras (fatos consolidados)** | Decisoes tomadas, IDs, valores numericos, restricoes, estado do objeto central, "nuncas" ja acordados | Nunca comprimido; **cresce por acrescimo, nao por reescrita** — cada fato consolidado entra uma vez e permanece verbatim. |
| **Resumo hierarquico do historico antigo** | O que aconteceu antes da janela recente, em camadas: resumos de blocos antigos podem ser eles mesmos resumidos num resumo-de-resumos quando envelhecem | Comprimido incrementalmente (abaixo). |
| **Janela recente intacta** | As ultimas N mensagens/turnos, verbatim | Nunca comprimida — e onde a conversa "esta". |

**A regra de ouro — o que vira ancora nunca vira resumo.** Antes de comprimir um bloco antigo do historico, extraia dele os **fatos consolidados** (decisoes, IDs, numeros, compromissos, estados) e promova-os ao bloco de ancoras verbatim. So entao o bloco pode ser resumido ou descartado. Assim a sumarizacao perde a *prosa* do que foi dito, mas nunca o *fato* que precisa sobreviver. E a diferenca entre um agente que "lembra que decidimos X" e um que "acha que talvez tenhamos falado de X".

**Incremental, nao tudo-de-uma-vez.** A compressao roda por **blocos**, disparada pelo mesmo limiar de tokens da Secao 3 mas aplicada seletivamente: quando a janela estoura, comprime-se o **bloco mais antigo ainda nao comprimido** (nao o historico inteiro), promovendo suas ancoras antes. Blocos ja resumidos que continuam envelhecendo entram numa **segunda camada** — um resumo-de-resumos — quando a soma dos resumos de primeira camada volta a pressionar a janela. Isso mantem o custo de cada compressao baixo (uma chamada sobre um bloco, nao sobre tudo) e o degrade suave (a informacao antiga perde resolucao aos poucos, nao de uma vez).

**Interacao com o prompt cache.** Como as duas faixas do topo (system prompt + ancoras-por-acrescimo) so **crescem no fim** e nunca reescrevem o inicio, o prefixo permanece estavel entre turnos — o prompt cache (Secao 8) continua valido ate o ponto onde o bloco de ancoras cresceu. Comprimir o historico antigo (faixa 3) invalida o cache **apenas dali para baixo**, nao do inicio; a perda de caching fica confinada a parte volatil. Reescrever o bloco de ancoras (em vez de crescer por acrescimo) jogaria fora essa vantagem — dai a regra de crescer por acrescimo.

**Quando NAO usar.** Para tarefas de turno unico ou conversas curtas que nunca se aproximam da janela, a hierarquia e complexidade desnecessaria — poda simples (ultimas N) ou nem comprimir basta. A sumarizacao hierarquica ancorada e para o caso em que o **fio da conversa precisa sobreviver a muitos turnos** sem o agente se perder: assistentes de longa duracao, orquestracao multi-agente com handoffs que carregam historico, workflows que pausam para HITL (Secao 7) e retomam dias depois. Nesses, o bloco de ancoras e, na pratica, a memoria de trabalho da tarefa — e cruza diretamente com a memoria inter-sessoes (Secao 9): fatos consolidados que precisam durar alem da sessao sao persistidos como memoria; os que valem so para a tarefa corrente vivem no bloco de ancoras e morrem com ela.
