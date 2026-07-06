---
parent: skills/langchain-langgraph-practices/SKILL.md
split_axis: parts
discriminator: 02-workflow-estado-e-grafo
cohesive_set_id: cs-langchain-langgraph-practices
must_read_together_with:
  - skills/langchain-langgraph-practices/SKILL.md
  - skills/langchain-langgraph-practices/parts/01-tools-e-orquestracao.md
  - skills/langchain-langgraph-practices/parts/02-workflow-estado-e-grafo.md
  - skills/langchain-langgraph-practices/parts/03-human-in-the-loop-e-persistencia.md
  - skills/langchain-langgraph-practices/parts/04-confiabilidade-e-guardrails.md
  - skills/langchain-langgraph-practices/parts/05-eval-observabilidade-e-lock.md
  - skills/langchain-langgraph-practices/parts/06-crosswalk-9-dimensoes.md
reading_contract: fragment_of_cohesive_set
---

> **AVISO — Este arquivo e fragmento.** Fragmento `02-workflow-estado-e-grafo` do conjunto coeso `cs-langchain-langgraph-practices`. Lido isolado, e doutrina parcial. Indice em `skills/langchain-langgraph-practices/SKILL.md`. **Lembrete de nivel:** agnostico de termos exatos de API — nomes concretos resolvidos em runtime via Context7.

# Parte 02 — Workflow com Estado e Grafo

> Instancia as dimensoes **Memory** (estado persistente), **Control** (limites operacionais), **Protocols** (interfaces deterministicas entre passos) e **Context** (o que o agente sabe agora) do harness canonico.

## 1. A escada de orquestracao — escolher a menor arquitetura com controle

Antes de tudo: **problema antes da ferramenta.** A stack e escolha secundaria; primeiro se entende o problema. A arquitetura minima que resolve **com controle** e sempre o ponto de partida; a complexidade so aumenta quando custo, risco, evidencia ou variabilidade do problema exigirem.

Ha um espectro de orquestracao, do mais deterministico ao mais adaptativo:

```
[automacao] -> [LLM simples] -> [RAG pipeline] -> [workflow LLM/RAG] -> [workflow com estado/grafo] -> [agente com tools] -> [multi-agente]
|<-------------------- mais determinismo --------------------|-------------------- mais decisao adaptativa -------------------->|
```

**Recomendacao canonica de baseline (ecossistema LangChain+LangGraph):** hoje a arquitetura minima viavel e **workflow com estado** (quando o caminho e conhecido, deterministico) OU **agente com tools** (quando a entrada e variavel e requer interpretacao). Chatbot puro chamando LLM, chains rigidas e automacao sem estado sao pecas de museu como baseline. O ponto nao e decorar nomes — e reconhecer o tipo de controle que o problema pede.

> **Nem todo problema precisa de agente — usar agente onde bastava menos e overengineering.** Este e o principio inaugural: existe coisa simples que **uma unica chamada de LLM** resolve (resumir, classificar, extrair, reescrever texto livre quando o contexto cabe no prompt e nao ha acao externa), e existe coisa que **nem LLM precisa** — regra estavel, dado estruturado, calculo, consulta: **automacao/API deterministica**. Colocar um agente (ou multi-agente) nesses casos so adiciona incerteza probabilistica, custo, latencia e dificuldade de debug **sem necessidade**. Evite agente quando o problema pede **determinismo**. A pergunta certa nao e "como faco um agente pra isso?", e "qual e o menor nivel da escada que resolve com controle?".

| Situacao | Primeira escolha | Sinal para evoluir | Risco de comecar por agente (overengineering) |
|----------|------------------|--------------------|-----------------------------------------------|
| Regra estavel, calculo, consulta estruturada | Automacao/API (sem LLM) | Linguagem ambigua | Incerteza probabilistica sem necessidade num problema deterministico |
| Texto livre com transformacao simples (resumir/classificar/extrair/reescrever) | LLM simples (uma chamada) | Precisa de evidencia/tools | Overengineering — custo, latencia e debug de agente sem ganho |
| Pergunta baseada em documentos | RAG (como tool, ver §5) | Vira processo operacional | Agente mascara retrieval ruim |
| Processo conhecido com IA em etapas | Workflow LLM/RAG | Muitas ramificacoes | Variabilidade onde o fluxo deveria ser controlado |
| Estados, loops, checkpoints, revisao | **Workflow com estado/grafo** | Tools dinamicas | Complexidade extra sem estado real |
| Tarefa aberta e multi-ferramenta | **Agente com tools** | Acao sensivel -> humano no loop | Acao errada / debug dificil quando faltava controle |
| Decisao de alto impacto | Humano no loop | Metricas provam seguranca | Automatizar sem governanca |

## 2. Workflow com estado — o headline

Um **workflow com estado** carrega estado entre passos, permitindo **rastrear o progresso de cada entidade ao longo do tempo** — amplitude de conhecimento do problema que a automacao stateless nao da. Cada passo e um estado; se uma entidade travou em algum ponto, o operador sabe exatamente onde.

Exemplo conceitual (onboarding): compra -> webhook -> envia email -> detecta abertura -> envia convite -> adiciona a uma fila -> apos um prazo, libera acesso. Cada passo e um estado auditavel.

**Recomendacao:** modele o fluxo deterministico como grafo com estado explicito. O estado carrega o que cada no precisa; o modelo entra so nos nos que precisam de interpretacao (LLM "descartavel" — poe no contexto so o necessario, remove, chama o proximo no). Isso resolve o problema de contexto: contexto grande demais degrada o modelo; dividir contexto entre nos, com controle, e o segredo.

> **Nota de runtime (Context7):** a construcao concreta do grafo (definicao de estado, nos, arestas, o objeto de grafo) tem nomes especificos que evoluem — resolvidos via Context7 na modelagem.

## 3. Grafo que ramifica e volta — o diferencial

Um pipeline de dados classico e um **DAG que so anda para frente** — nunca volta ao comeco. O diferencial do ecossistema de grafo com estado e permitir, com controle, **voltar um passo** (ramificacao, retomada, loop) — algo que processos de negocio reais frequentemente exigem, e que a DAG pura nao da. E uma DAG com mais controle, onde alguns nos usam LLM.

**Use workflow com estado/grafo quando ha:** ramificacoes, checkpoints, retomada, revisao humana, ou necessidade de rastreabilidade. O grafo torna o workflow **explicito** quando estados e transicoes importam.

## 4. Loops, nos de verificacao e subgrafos

### 4.1 Loops com limite (Control)

Loops sao capacidade de primeira classe do grafo — e tambem uma fonte comum de bug ("loop ruim", agente repetindo a mesma tool quando uma chamada bastava). **Recomendacao:** todo loop tem **limite explicito** (teto de iteracoes, condicao de saida clara). Cross com a dimensao Control (recursion bounds, kill switch).

### 4.2 Nos de verificacao (nao-determinismo controlado)

Em vez de deixar o agente decidir sozinho quando re-buscar, construa **um no de verificacao** que checa se o no anterior respondeu o que devia; se nao, volta. Vantagem sobre o retry dirigido pelo agente: **muito mais precisao e menos custo de token.** Esse e o meio-termo canonico — dividir o contexto colocando o controle, entre o agente autonomo caotico e a chain rigida.

### 4.3 Subgrafos e decomposicao

**Subgrafo** e o conceito de encapsular um pedaco do fluxo como unidade reutilizavel/composavel — decomposicao controlada. Ligado ao padrao multi-agente: um planejador central pode decompor uma tarefa grande em sub-tarefas e coordena-las por um workflow rigido (nao um "enxame solto"). **Recomendacao:** use decomposicao/multi-agente como uma das **ultimas** alternativas — nao e a menor arquitetura. O motivo real de multi-agente e **nao consumir a janela de contexto de um unico agente com muitas tarefas**, nao "um time de agentes" de marketing.

**Trade-off canonico de multi-agente (por que e ultimo recurso):** custo que voce nao controla (muitas chamadas de LLM sem previsibilidade — contraste com o workflow, onde cada no tem custo conhecido) e dificuldade de medir/avaliar (dificil criar evaluator para um enxame). Verificacao manual por nos extras da mais precisao e menos custo.

## 5. RAG como tool e state como memoria

### 5.1 Retrieval e uma tool (Context)

No desenho agentic, RAG "nada mais e do que uma tool": o agente decide **quando** buscar, reescreve a consulta em vez de passar a pergunta crua, e combina com outras tools. Distinto do RAG antigo nao-agentico (pergunta -> banco -> LLM como etapa fixa). A pergunta-chave: retrieval e sempre necessario, ou o sistema precisa decidir quando buscar? Se precisa decidir -> retrieval como tool.

> **Recomendacao pratica de POC:** antes de construir um sistema RAG, valide a **recuperabilidade** com um POC pequeno — "eu consigo buscar essa informacao?". Documentos simples costumam ir bem com busca hibrida; diagramas/imagens estranhas exigem POC antes. Nao ser surpreendido no meio do caminho.

### 5.2 State como memoria em fluxos longos (Memory)

Em tarefas long-running e multi-agente, o estado do grafo e onde vive o contexto de multiplos passos/modelos — funciona como **memoria** do fluxo. Cuidado canonico com "plano fragil": em fluxos longos, sub-tarefas ruins em cascata sao o modo de falha tipico. **Recomendacao:** valide o plano antes de executar (no de verificacao de plano), e mantenha o estado como fonte unica de verdade do progresso.

## 6. Como classificar o problema (checklist de triagem)

Antes de escolher a arquitetura, classifique o problema:

- **Tarefa:** repetitiva ou variavel?
- **Fonte de verdade:** regra, API, banco, documento ou contexto aberto?
- **Acao:** responder, decidir ou agir?
- **Risco:** erro reversivel ou caro?
- **Evidencia:** precisa de citacao ou trilha?

Problema fechado (inicio, meio e fim conhecidos) -> workflow. Problema aberto, multi-turno, precisa acessar sistemas entre turnos -> agente com tools.

## 7. Anti-padroes

- **Overengineering — agente onde bastava uma chamada simples de LLM (ou automacao).** Colocar um agente num problema deterministico ou numa transformacao de texto que uma unica chamada resolveria adiciona incerteza, custo, latencia e debug sem ganho. "Quero um agente" antes do problema e a red flag de origem.
- Comecar por agente/multi-agente antes de definir o problema.
- Grafo sem limite de loop (custo/latencia descontrolados).
- Estado incorreto (uma flag que deveria ser verdadeira ficou falsa — bug de grafo).
- Multi-agente como primeira escolha ("forca bruta" — mais caro, menos mensuravel).
- Contexto crescendo sem poda entre nos (degradacao silenciosa do modelo).
- Usar agente onde o problema pede determinismo (RAG mascarando documento ruim; agente onde bastava workflow).

> **Para detalhamento na modelagem (Lente 21, camada stack-refinement):** a topologia concreta do grafo, os nomes atuais das primitivas de estado/no/aresta/subgrafo e os limites concretos de loop entram na modelagem via Context7. Esta parte fixa os **conceitos** de workflow com estado; a modelagem fixa a **forma concreta**.
