---
parent: skills/harness-production-protocol/SKILL.md
split_axis: parts
discriminator: 02-loop-orquestracao-e-saida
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

> **AVISO — Este arquivo e fragmento.** Fragmento `02-loop-orquestracao-e-saida` do conjunto coeso `cs-harness-production-protocol`. Lido isolado, e doutrina parcial. O conjunto cobre: fundamentos e montagem de contexto (`01`), loop/orquestracao/saida (este arquivo), confiabilidade e economia (`03`), guardrails e defesa em profundidade (`04`), memoria/LLMOps/crosswalk (`05`). Indice em `skills/harness-production-protocol/SKILL.md`. **Lembrete de nivel:** agnostico de framework — nomes concretos de biblioteca resolvidos em runtime via Context7.

# Parte 02 — Loop, Orquestracao e Saida

> Instancia as dimensoes **Skills** (as ferramentas que o agente orquestra), **Protocols** (as interfaces deterministicas e o despacho) e **Communication** (streaming, handoffs entre agentes) do harness canonico, mais a Camada Transversal **T.1 Loop Engineering**.

## 1. O Loop Agentico

**Um agente e, na essencia, um loop.** Toda a orquestracao de execucao de ferramentas acontece dentro dele.

### 1.1 Fluxo de execucao de ferramentas

1. **Tool spec no contexto:** o LLM recebe a especificacao das ferramentas disponiveis — nome, **quando usar** (o campo mais critico, que guia a decisao), e o schema de parametros. Pode ficar no system prompt ou em bloco separado.
2. **Decisao do LLM:** o LLM **nao executa** a ferramenta; ele *indica* qual quer chamar e com quais parametros, emitindo uma saida estruturada (JSON) — por exemplo, o nome da ferramenta e um objeto de parametros como uma query de busca.
3. **Execucao pelo harness:** o codigo verifica se ha chamadas de ferramenta na mensagem, resolve a funcao por um **registry/dicionario** (nome -> callable) e a invoca com os parametros. O LLM so conhece uma ferramenta porque ela foi bem descrita na spec — o mecanismo e identico ao de *skills*: por baixo dos panos, a decisao de usar uma skill funciona pela mesma logica de decisao de tool, baseada fundamentalmente na qualidade da descricao de **quando** usa-la.
4. **Retorno ao contexto:** o resultado da ferramenta e concatenado ao historico. Como todo retorno vira contexto do LLM e **afeta seu comportamento**, cada retorno deve ser tratado e escrito de forma instrutiva.

> **Insight:** minimize a responsabilidade do LLM. Se uma ferramenta de busca aceita uma query e um numero de resultados, peca ao LLM **apenas** a query e deixe o harness controlar o numero. Quanto menos o modelo precisa gerar, menor a superficie de erro.

**Registry e despacho.** O padrao canonico mantem as funcoes num dicionario nome->callable e despacha o que o LLM pediu. Uma unica iteracao pode conter **multiplas** tool calls; o harness itera sobre elas, resolve cada nome no registry, executa (com tratamento de erro — 1.2 — e retry quando cabivel — Parte 03) e acumula os resultados. Se o nome pedido nao existe no registry, retorna-se ao LLM um erro instrutivo dizendo que a ferramenta e desconhecida, em vez de estourar.

Frameworks de orquestracao encapsulam esse loop e o tratamento de tool calls: define-se o agente declarativamente — modelo, temperatura e a lista de ferramentas — e o framework cuida do despacho. Os nomes concretos das primitivas de cada framework sao resolvidos em runtime via Context7.

### 1.2 Tratamento de erros de ferramenta

Envolva a execucao em captura de excecao, capture a mensagem de erro e **retorne-a ao LLM** como string instrutiva ("chamada falhou, erro X; corrija os parametros e chame a tool de novo"). Como o erro entra no historico, na iteracao seguinte o LLM **enxerga o que errou** (por exemplo, JSON quebrado por aspas nos parametros) e corrige a proxima chamada. Voce nao esta "conversando com a ferramenta" — esta conversando com o LLM atraves do retorno da ferramenta.

### 1.3 Condicoes de parada

O agente permanece no loop ate uma destas condicoes:

- **Ausencia de tool call:** se o LLM nao pede mais ferramentas, ele tem todas as informacoes -> encerra o loop e responde ao usuario. (Pode-se ter uma ferramenta explicita de "parar/responder".)
- **Guardrail de saida** dispara (por exemplo, jailbreak detectado) -> encerra.
- **Recursion limit atingido** (abaixo).

### 1.4 Limite de recursao (protecao obrigatoria)

Um loop pode se tornar eterno — o LLM falha ao corrigir uma tool call, recebe erro, tenta de novo, indefinidamente, **queimando creditos da API**. Substitua o loop infinito por um contador de passos com teto (por exemplo, 10 passos). Ao atingir o limite, encerre o loop e trate a resposta na aplicacao.

### 1.5 Execucao paralela vs. sequencial

Frameworks de orquestracao permitem escolher o modo:

- **Paralela:** para tarefas independentes. Por exemplo, pesquisar cinco itens diferentes cujas buscas nao dependem umas das outras — dispare todas em paralelo e **reduza drasticamente a latencia**.
- **Sequencial:** quando a ordem importa (por exemplo, escrita seguida de leitura dependente).

## 2. Orquestracao Multi-Agente

### 2.0 A escada de complexidade agentica (encaixe no nivel minimo)

Nem toda demanda e um agente, e nem todo agente e uma orquestracao. A visao de produto ja chega com uma descricao ampla de comportamento inteligente; o trabalho do harness e encaixar cada componente no **nivel minimo de complexidade que resolve a demanda** — cada degrau acima adiciona custo, latencia e superficie de falha. A escada canonica:

1. **Chamada LLM simples.** Uma unica chamada resolve — classificar, reescrever, resumir, extrair. Sem loop, sem ferramenta. O mais barato e o mais controlavel.
2. **Chamada LLM com saida estruturada.** A mesma simplicidade, com um schema de saida validado (Secao 4) — quando o consumidor a jusante precisa de dados tipados, nao prosa.
3. **Agente unico com ferramentas.** Quando resolver exige ler dados, falar com o backend ou agir no mundo — o agente chama ferramentas (as ferramentas sao o modo canonico de tocar dados/backend; ver Skills + Permission). Um loop, um conjunto de ferramentas, um system prompt focado.
4. **Agente com estado / memoria.** Quando a tarefa atravessa turnos ou precisa de contexto persistente — curto prazo, longo prazo via vector, ou estruturado (Parte 05).
5. **Orquestracao multi-agente.** Quando a especializacao ou o isolamento de contexto trazem ganho mensuravel — divide-se o trabalho entre agentes especializados coordenados por um grafo (Secao 2.1 abaixo).

**Regra de escalada.** Subir um degrau e **decisao human-gated** (P1): o operador confirma que a demanda justifica a complexidade adicional. Criar orquestracao de agentes onde uma chamada simples resolveria e anti-padrao — custo e fragilidade sem ganho. A postura de produto e cirurgica: o nivel minimo que entrega a melhor resposta.

**Duas camadas de framework, uma fronteira.** A construcao do agente (montar o loop, descrever ferramentas, validar saida — a camada micro) e um territorio; a orquestracao de agentes (o grafo, o estado compartilhado, os handoffs — a camada macro) e outro. A demanda dita qual camada entra: um agente unico com ferramentas nao precisa da maquinaria de grafo; uma orquestracao complexa precisa de ambas. Manter a fronteira clara evita puxar peso macro para um problema micro.

### 2.1 Orquestracao em grafo — arquetipos como possibilidades

Quando a demanda chega ao degrau 5, o trabalho se divide entre **agentes especializados** coordenados por um grafo. Ha varias formas de desenhar esse grafo — os arquetipos abaixo sao **possibilidades a servico da demanda, nunca template a aplicar por default**. A escolha serve ao que a visao de produto pede.

- **Supervisor / orchestrator-worker:** um agente coordenador roteia subtarefas para agentes especialistas (busca, escrita, codigo) e agrega os resultados.
- **Router por intencao (intent-dispatch):** um coordenador **detecta a intencao** da entrada e despacha para o sub-agente certo — cada especialista com seu proprio fluxo, seu proprio conjunto de ferramentas, seu proprio system prompt. Independente da intencao detectada, o roteador chama o agente adequado; o especialista opera isolado e devolve.
- **Pipeline sequencial de especialistas:** o controle passa de um agente a outro conforme a etapa (triagem -> especialista -> revisor). Cada etapa e um agente com contrato de entrada/saida.
- **Hierarquico com sub-routers:** roteadores em niveis — um roteador de topo despacha a roteadores de dominio, que despacham a especialistas. Para produtos com muitas verticais de intencao.

**Primitivos de grafo que sustentam os arquetipos:**

- **Estado tipado compartilhado (state channels).** O grafo carrega um estado que os nos leem e escrevem. Decida explicitamente o que e **compartilhado** (o estado tipado que atravessa o grafo, com disciplina de reducer/merge quando dois nos escrevem o mesmo campo) e o que e **isolado** (o contexto limpo de cada especialista). O isolamento de contexto e o maior ganho do multi-agente — evita a poluicao que degrada um agente monolitico.
- **Subgrafo encapsulado.** Quando um especialista e complexo o bastante para ser seu proprio grafo, encapsule-o como subgrafo com **contrato de entrada/saida** claro — em vez de inflar o grafo mestre. O subgrafo e uma caixa com fronteira; o grafo pai so ve entrada e saida.
- **Interrupt HITL como primitivo.** Nos de pausa declarados onde o grafo para e espera aprovacao/entrada humana, com **checkpoint resumivel** — o estado e salvo, a execucao retoma do ponto exato apos a decisao. E o gate humano (Parte 04) materializado como no do grafo, nao como afterthought.
- **Checkpointing de estado.** O estado do grafo pode ser persistido em pontos de checkpoint — para resumir apos interrupt, para tolerar falha, para auditar a trajetoria. Aqui encosta na **fronteira com o trabalho duravel** (Parte 03/05 + `system-planes-production-protocol`): o **grafo de orquestracao owna a logica de agente** (quem decide, com que ferramentas, sob que estado); o **engine de execucao duravel owna a persistencia e os retries** (a garantia de reentrega, o checkpoint duravel, a compensacao). Quando ambos existem no projeto, essa fronteira e explicita — o grafo nao reimplementa durabilidade, o engine duravel nao raciocina.

**Decisoes de projeto que importam:**

- **Isolamento de contexto.** Dar a cada especialista um contexto **limpo e focado**. Decida explicitamente o que e compartilhado (estado tipado, memoria) e o que e isolado.
- **Quando *nao* usar.** Multi-agente **multiplica custo e latencia** (mais chamadas de LLM) e adiciona complexidade de orquestracao. Se um degrau abaixo da escada resolve, prefira-o. Adote o grafo quando a especializacao ou o isolamento trouxerem ganho mensuravel — meca, nao presuma.
- **Observabilidade encadeada.** O trace (Parte 05) precisa atravessar as fronteiras entre agentes e os nos do grafo, senao voce perde a visao hierarquica de onde o custo/latencia foi gasto. Propague o identificador de trace nos handoffs e pelos state channels.
- **Right-sizing por no.** Cada no do grafo admite seu proprio modelo — ver Parte 03, "Right-sizing de modelo por no". Um no de roteamento simples nao precisa do modelo mais capaz; um no de escrita fina pode precisar. O grafo e onde o tiering de modelo se materializa concretamente.

## 3. Streaming de Respostas

Um LLM gera token a token. Sem streaming, o usuario espera a resposta inteira antes de ver qualquer coisa; com streaming, os tokens chegam a interface conforme sao gerados (via server-sent events ou websocket). Isso nao reduz a latencia total, mas **derruba drasticamente a latencia percebida** ao melhorar o *time-to-first-token* (TTFT).

**Interacoes com o resto do harness:**

- **Tool calls no meio do stream.** Quando o modelo decide chamar uma ferramenta, os *deltas* que chegam formam o JSON de argumentos incrementalmente. O harness precisa **acumular os deltas** e so despachar a tool quando o bloco de tool call estiver completo — parsear JSON parcial quebra. Em loops agenticos, isso significa: streamar o texto para o usuario, mas segurar as tool calls ate fecharem.
- **Guardrail de saida vs. streaming.** Ha tensao real: se voce streama enquanto gera, pode entregar conteudo indevido *antes* do guardrail de saida avalia-lo. Estrategias: (a) *buffering* por blocos/sentencas, avaliando cada bloco antes de emitir; (b) guardrail incremental sobre janelas do texto; (c) para dominios sensiveis, desligar streaming e validar a resposta completa. E um trade-off explicito entre UX e seguranca.
- **Prompt caching:** nao e afetado — o caching age no input (prefixo), o streaming age no output.
- **Observabilidade:** meca TTFT e *tokens/segundo* como metricas de span proprias; degradacao de TTFT costuma indicar fila/saturacao antes de a latencia total acusar.

## 4. Saida Estruturada e Validacao de Schema

O LLM emite um JSON na tool call. Em producao, garantir que esse JSON seja **valido e conforme o schema** e um problema a parte, com tres mecanismos de robustez crescente:

1. **JSON mode / instrucao no prompt:** pede-se JSON e torce-se para que venha bem formado. Fragil isoladamente.
2. **Tool/function calling com schema tipado:** o provedor forca a saida a aderir ao schema declarado dos parametros da ferramenta. E o caminho padrao para tool calls.
3. **Constrained decoding / grammar:** o *decoder* e restringido a so emitir tokens que respeitam a gramatica (por exemplo, um JSON Schema), garantindo saida sintaticamente valida por construcao. Nem todo provedor expoe isso.

**Padrao de validacao com retry semantico.** Independentemente do mecanismo, valide a saida contra um modelo tipado e, em caso de falha, devolva o erro de validacao ao LLM para correcao — reusando exatamente a logica de erro-vira-contexto da secao 1.2. O modelo tipado descreve os campos esperados e seus tipos; quando a saida do modelo nao adere, o erro estruturado de validacao volta ao contexto e o LLM corrige na proxima iteracao.

Diferencie a **saida de tool call** (schema dos argumentos que o modelo pede) da **saida final estruturada** (quando voce quer que a *resposta ao usuario* seja um objeto tipado — por exemplo, extracao de dados). Ambas usam validacao, mas em pontos diferentes do loop.
