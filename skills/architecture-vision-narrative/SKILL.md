---
name: architecture-vision-narrative
description: Metodologia completa para transformar um product-vision materializado (core/product-vision/) num documento de visao arquitetural ponta a ponta — narrativo, assertivo, autocontido e profundo, escrito para um arquiteto-implementador sem repertorio do dominio. Cruza as 9 Harness Dimensions com os 14 Integration Planes, organiza por bounded context com linguagem ubiqua, e descreve a forca de trabalho agentica (agentes, especificacao de system prompt, tools, handoffs, loops) e o tecido de infraestrutura (workers, event backbone, cache, tenancy) no nivel de papel ubiquo — sem congelar stack. Use ao escrever, expandir ou revisar a visao arquitetural que cobre a visao de produto, antes do briefing e das capacidades /harness e /system-planes.
non_user_invocable: true
protocol_skill_role: internal_canonical_reference
---

# Narrativa de Visao Arquitetural — A Metodologia

## O que esta skill produz

Um **documento de visao arquitetural ponta a ponta**: a descricao completa e definitiva da arquitetura de um software, escrita como se o sistema ja existisse e o autor conhecesse cada agente, cada fila, cada fronteira intimamente. E a camada que **sobrepoe** a visao de produto (`core/product-vision/`): onde o product-vision responde *o que o sistema faz e para quem*, a visao arquitetural responde *como o sistema e construido para fazer isso de forma robusta em producao* — a topologia por bounded context, a forca de trabalho agentica com seus mandatos e prompts especificados, o cruzamento das 9 Harness Dimensions com os 14 Integration Planes, e a fisiologia transversal (memoria, guardrails, observabilidade, custo). Nao e um diagrama comentado, nao e um ADR, nao e uma proposta com alternativas — e a narrativa de uma arquitetura inteira, do bounded context ao contrato de fronteira, do mandato de um agente a especificacao do seu system prompt, do caminho feliz ao failure mode, com toda decisao arquitetural macro tomada e narrada como fato.

A barra de qualidade tem um nome: **o teste do arquiteto-implementador**. O leitor-alvo e um arquiteto tecnicamente competente que nao sabe nada do dominio. Ao terminar de ler, ele consegue conduzir as capacidades `/harness`, `/system-planes` e o briefing sem fazer nenhuma pergunta *de arquitetura macro*. Perguntas de stack sao dele — e alimentadas pelo anexo de sinais de stack. Perguntas de topologia, mandato de agente, contrato de fronteira ou modo de falha que sobraram sao falhas do documento. Esse teste governa tudo nesta skill.

O documento e uma camada **nao-vinculante upstream** (`non_binding_upstream: true`): narra a arquitetura com conviccao, mas nao congela nada. Os pontos canonicos de congelamento continuam sendo o Architecture Gate (forma) e o Stack Gate (materia), a jusante. A visao arquitetural e o insumo empirico macro que torna o briefing robusto e da a `/harness` e `/system-planes` um substrato ja desenhado para cortar fino por cima.

O trabalho tem cinco fases: **minerar -> nomear -> varrer pelos portais -> escrever -> verificar**. As fases sao sequenciais no macro (a mineracao precede a nomeacao, que precede a varredura); dentro da varredura, os seis portais podem ser percorridos em qualquer ordem e revisitados, mas todos fecham antes da escrita. Pular direto para a escrita e o erro numero um.

---

## Fase 0 — Minerar o product-vision

O objeto de entrada e `core/product-vision/` (conjunto coeso, lido integralmente via grafo). A mineracao extrai tres camadas, e as tres sao obrigatorias.

**A camada explicita — o inventario de rastreio.** Liste cada modulo, personagem, enum, fluxo, tela e numero que o product-vision nomeou. Regra dura de cobertura 1:1: **toda capacidade narrada no product-vision e coberta por pelo menos um elemento arquitetural nomeado no documento final** — a auditoria da Fase 4 cobra esta lista item a item. Ignorar uma capacidade do product-vision e a traicao que o autor percebe primeiro; deixar um agente sem tools, um fluxo sem plane, um bounded context sem fronteira, e a mesma falha por dentro.

**A camada implicita — as entrelinhas arquiteturais.** Todo comportamento narrado no product-vision arrasta decisoes de arquitetura nao ditas, e mapea-las e onde o documento supera a visao de produto. O metodo: para cada comportamento, pergunte "que peca precisa existir para isso ser verdade em producao?" e "onde essa peca quebra, e o que acontece entao?". Exemplos do padrao: "o agente decide e o motor materializa" implica um **agent orchestrator** distinto de um **automation orchestrator**, com contrato de handoff entre eles; "roda quase sozinho" implica uma matriz de autoridade (`AUTONOMOUS / PROPOSE / ESCALATE`) e HITL gates nos pontos irreversiveis; "le de varias fontes" implica um plane de Context Assembly com estados de saude por fonte; "melhora com o tempo" implica um plane de Observability com eval e um determinism boundary claro entre o que o modelo decide e o que o codigo valida; "multi-tenant" implica tenant context atravessando todos os planes e uma decisao silo/pool/bridge.

**A camada de decisoes pre-arquiteturais.** Separada em duas pilhas. Decisoes **do operador** — as cinco perguntas estruturais do pre-gate (topologia de orquestracao, espinha de execucao, autoridade/HITL, postura de raciocinio, memoria inter-sessoes), ja resolvidas pela casca `/architecture-vision` antes da invocacao. Decisoes **do escritor** — todas as outras (numero e mandato dos agentes, contratos de tools, planes ativos, classificacao Scope de cada peca, taxonomia de eventos, camadas de guardrails, tiers de memoria em detalhe, todos os numeros): decididas sozinho, narradas como fato, destacadas no relatorio. O documento final nao contem nenhuma decisao em aberto, de nenhuma pilha.

**Coleta de stack signals (obrigatoria).** Toda mencao de tecnologia concreta — no product-vision ou nas respostas do operador ao pre-gate — e registrada **verbatim** para o anexo `_stack-signals.md`, ligada ao papel ubiquo que ela instancia no corpo. Nunca para o corpo. Se o operador disse "vai ser um orquestrador de grafo de estado com um cache em memoria", o corpo escreve "agent-orchestration worker" e "cache backbone", e o anexo registra o sinal verbatim apontando esses papeis. A neutralizacao e rastreavel, nao perda de informacao.

---

## Fase 1 — Nomear: a linguagem ubiqua ARQUITETURAL

Antes de qualquer prosa, projete o vocabulario da arquitetura. Esta fase **herda** o inventario de coerencia do product-vision (nunca renomeia o que ele nomeou — a *intencao*, o *veredito*, os hólons, o Sentinela continuam com os nomes que tem) e o **estende** com quatro registros novos.

**Papeis ubiquos de infraestrutura.** Registro inicial canonico que a metodologia carrega — cada peca de infraestrutura aparece por um papel em ingles canonico, explicado inline na primeira ocorrencia, nunca dois papeis para a mesma peca:

`agent orchestrator` (coordena agentes que raciocinam) · `automation orchestrator` (coordena workflows deterministicos que nao raciocinam) · `agent-orchestration worker` (executor durável de trabalho agentico) · `automation worker` (executor durável de trabalho deterministico) · `durable queue` (fila que sobrevive a queda) · `event backbone` (barramento pub/sub de fatos) · `cache backbone` (camada de cache) · `vector memory store` (memoria semantica por embedding) · `relational system of record` (fonte de verdade transacional) · `document store` (persistencia de estado semiestruturado) · `secrets vault` (cofre de credenciais) · `credential broker` (resolve handle -> credencial no ponto de uso) · `identity provider` (autenticacao e identidade) · `observability backbone` (traces, metricas, logs) · `model provider` (fornecedor de LLM) · `delivery gateway` (entrega outbound ao mundo).

A distincao **agent orchestrator vs automation orchestrator** e a mais importante e a mais confundida: orquestracao de agentes coordena entidades que **raciocinam** (chamam LLM, decidem, podem errar e precisam de guardrails); orquestracao de automacao coordena passos **deterministicos** (um workflow que sempre faz o mesmo). Endurecer essa distincao no vocabulario e obrigatorio — mesmo que o operador cite uma unica stack para ambos, o corpo os nomeia separadamente por funcao.

**A forca de trabalho.** Cada agente ganha um nome de oficio (herdado do product-vision quando existir; projetado quando nao), um **mandato de uma frase** e uma **classe de autoridade** (`AUTONOMOUS` — age sozinho; `PROPOSE` — propoe e um humano ou uma regra dispoe; `ESCALATE` — para e escala). O mandato estreito de cada agente vira, naturalmente, a matriz de autoridade.

**Objetos tipados de fronteira.** Tudo que atravessa um handoff entre agentes ou uma fronteira entre planes ganha um substantivo forte com contrato — "o sinal e hipotese; a intencao e vontade; a ordem e compromisso; o veredito e decisao". Tres objetos, tres donos, tres contratos.

**Enums operacionais em MAIUSCULAS.** Estados de worker, modos de operacao, classes de acao, postura de raciocinio por agente: cada conjunto fechado ganha valores em maiusculas, definidos uma vez em tabela com a semantica por valor, reutilizados identicos.

**O aforismo arquitetural.** Uma frase curta que destila a filosofia da arquitetura (distinta do aforismo de produto, que e citado uma vez e nao repetido) — governa os trade-offs arquiteturais, aparece na tese, ecoa quando um trade-off o invoca, e fecha o documento.

**O inventario vivo.** Registre tudo que nomeou e consulte a cada reaparicao; nada e renomeado no caminho.

---

## Fase 2 — Varrer e esqueletar: os 6 portais

Este e o coracao operacional da metodologia. A varredura NAO percorre as 126 celulas da matriz 9 dimensoes x 14 planes uma a uma — isso e teoria morta. Ela e operacionalizada por **seis portais**, cada um com um eixo, um conjunto de perguntas operacionais por item, e as partes do substrato que alimenta. Os portais podem ser percorridos em qualquer ordem e revisitados; todos fecham antes da escrita.

### Portal P1 — Territorios (Bloco 4 do glossario, por bounded context)

Eixo: cada bounded context detectado no product-vision. Para cada um, responda:
- Que classe de **subdomain** e (core / supporting / generic)?
- Que termos da **ubiquitous language** governam aqui — e qual e o mesmo termo com significado diferente em outro contexto (o sinal de que a fronteira e real)?
- Quais **aggregates** sao a unidade transacional?
- **Context map:** e upstream ou downstream de quem? Onde precisa de uma **anti-corruption layer** para que o modelo de um contexto nao vaze no outro?

Alimenta: Parte 02 (territorios) + as linhas da matriz bounded-context x planes.

### Portal P2 — Pecas (Bloco 5 do glossario, por capacidade)

Eixo: cada capacidade nomeada no product-vision. Para cada uma, classifique no vocabulario Scope:
- E **module** (unidade de dominio coesa), **service** (capacidade transacional consumida), **engine** (transforma input em output via pipeline interno — o teste do engine) ou **subsystem** (composicao de engines/services)?
- Que **system** essas pecas compoem? Existe uma **platform** horizontal que sustenta os outros (transversalidade "para baixo")? Ha **ecosystem** (atores externos)?
- Dimensao transversal: que superficies e consumidores cada peca toca (UI, admin, users, webhook, API)?

Alimenta: Parte 01 (tabela de classificacao Scope + tese de topologia).

### Portal P3 — Runtime (Bloco 6 do glossario, por comportamento)

Eixo: cada comportamento narrado. Para cada um:
- E **pipeline** (sequencia deterministica) ou **workflow** (orquestracao com estado e ramificacao)?
- Quem orquestra — **automation orchestrator** ou **agent orchestrator** (decisao Q1 do pre-gate)? O trabalho e durável (passa por `durable queue` + worker) ou sincrono? Quando ha `agent orchestrator`, **qual topologia** — um coordenador que detecta a intencao e despacha a especialistas (router/intent-dispatch), supervisor com workers, pipeline sequencial, ou hierarquico? A topologia e uma **possibilidade a servico da demanda**, nunca template; o corpo narra a escolhida como fato, com o estado tipado que atravessa o grafo e os pontos de handoff/HITL nomeados (o detalhamento de arquetipos vive no `harness-production-protocol` parte 02 e nos eixos v1.52.0+ da Lente 21).
- Que **events** existem e quem reage (feeds o event backbone)? Que **policies** governam a decisao em runtime? Em que **layer** vive cada peca?

Alimenta: Partes 03 e 05.

### Portal P4 — Forca de trabalho (9 Harness Dimensions x agente)

Eixo: cada agente nomeado; bateria das 9 perguntas por agente. Consulta `harness-9-dimensions` (taxonomia) e `harness-production-protocol` (praticas). Por agente:
- **Identity:** o mandato + a **especificacao do system prompt** — que secoes o prompt deve conter, que tom, que verbosidade, que camadas de precedencia, o que jamais entra nele. NUNCA o texto do prompt.
- **Context:** o que o agente precisa saber na execucao, de que fontes, com que frescor.
- **Memory:** o que persiste entre invocacoes e entre sessoes (decisao Q5 do pre-gate).
- **Skills:** cada **tool** com contrato — o que recebe, o que devolve, semantica de erro, classe read/write. NUNCA a assinatura de codigo.
- **Protocols:** que sistemas o agente toca; que **documentos/skills consome e o que cada documento deve conter** (especificacao, nao o documento).
- **Communication:** os handoffs agente->agente e agente->humano, com o objeto tipado que cruza cada um.
- **Permission:** o que o agente nunca faz sozinho; onde estao os HITL gates (decisao Q3 do pre-gate).
- **Control:** limites de loop, custo e timeout, com numeros.
- **Observability:** a postura de raciocinio (decisao Q4 do pre-gate; default `cot_explicit_native_off`) e o que do raciocinio e visivel.

**Regra dos hot-cells (o cruzamento 9x14 operacional):** para cada agente, identifique os 2 a 4 planes que ele efetivamente habita; para cada par (agente, plane), responda explicitamente como **Permission** e **Observability** se materializam ALI — as duas dimensoes que mais mudam por plane. E a resposta direta ao anti-padrao "dimensao sem plane". A matriz Plane x Dimension canonica de `harness-integration-planes` §5 e **referenciada, jamais duplicada**.

Alimenta: Parte 03 (forca de trabalho + matriz agent x tools + especificacoes de prompt).

### Portal P5 — Fronteiras (14 Integration Planes, pelo fluxo mestre)

Eixo: o fluxo mestre da requisicao, plane a plane, na ordem nominal (Channel -> Edge -> Durable Workflow -> Pre-Processing -> Identity & Tenancy -> Context Assembly -> Reasoning -> Action -> HITL -> Observability -> Outbound -> Operations, mais Persistence e Cross-Cutting transversais). Consulta `harness-integration-planes` (taxonomia) e `system-planes-production-protocol` (praticas). Por plane **ativo**:
- Que bounded contexts e workers o habitam?
- Qual o **contrato de fronteira in/out** (o objeto tipado nomeado que entra e o que sai)?
- Que familia de **failure mode** mora aqui, e qual o modo degradado?
- Que praticas de producao se aplicam (fila duravel, DLQ, backpressure, schema registry, tenancy, timeout em cascata, canary — do `system-planes-production-protocol`)?

Planes **nao-ativos**: descartados em silencio na prosa (o documento jamais diz "este plane nao se aplica"), justificados no inventario de rastreio e listados no relatorio final.

Alimenta: Parte 04 (planes) + matriz bounded-context x planes.

### Portal P6 — Fisiologia (Camadas Transversais T.0-T.9 + protocolos de producao)

Eixo: uma vez, no nivel do sistema inteiro. Consulta `harness-production-protocol` e `system-planes-production-protocol`:
- Onde passa a fronteira **estocastico / deterministico** (T.3) — o que o modelo decide vs o que a regra dura valida?
- Qual a coluna de **trust & provenance** (T.2) — dado nao confiavel nunca vira instrucao?
- O que custa a **unidade de trabalho** (T.5)?
- Como o sistema sabe que esta bom — **eval** (T.6)?
- Como **evolui** sem quebrar (T.8)?
- Guardrails em que camadas (entrada, saida, HITL — do `harness-production-protocol`)?

Alimenta: Partes 05 e 06.

**O esqueleto** sai dos portais com o arco fixo-mas-adaptavel da secao "Entrega" abaixo, a distribuicao das dez vinhetas obrigatorias, e uma frase-tese por secao. **Profundidade segue risco:** num produto agentico, a Parte 03 (forca de trabalho) e a Permission/HITL sao as mais longas. **Toda secao tem uma tese** formulada antes de escrever.

---

## Fase 3 — Escrever: as dez leis

1. **Presente do indicativo, voz assertiva.** A arquitetura e, faz, mantem. Zero condicional de recomendacao.
2. **Zero meta-discurso.** Nao conversar com o leitor, nao anunciar estrutura, nao justificar o documento. Narrar a arquitetura.
3. **Decisao narrada, nunca oferecida.** As decisoes do pre-gate e as do escritor entram como fato ("a orquestracao de agentes e separada da orquestracao de automacao — e desenho, nao acidente"). Nenhuma alternativa em aberto, nenhum "depende".
4. **Paragrafos dominam; tabelas so nas vinhetas canonicas.** Fora das dez vinhetas, prosa. A prosa carrega o fluxo, o porque e as entrelinhas.
5. **LEI DURA — papel ubiquo, nunca produto (neutralizacao de stack).** Nenhum nome de stack, framework, produto, nuvem ou modelo no corpo, SEM excecao (nem "exigencia do briefing" — diferenca deliberada em relacao ao product-vision). Toda peca de infraestrutura aparece pelo papel ubiquo do registro da Fase 1. Toda citacao de stack (do operador ou do product-vision) vai verbatim para `_stack-signals.md`, ligada ao papel que instancia. Violacao e bloqueante na verificacao.
6. **Taxonomia canonica em ingles, explicada inline.** Os termos dos Blocos 4/5/6 do glossario, das 9 Dimensions e dos 14 Planes usados com o nome canonico exato (nunca renomeados), explicados no ritmo da frase na primeira ocorrencia — nunca em glossario separado, nunca presumidos.
7. **Numeros concretos coerentes.** Orcamentos de latencia por caminho, tetos de custo, limites de loop, SLAs de HITL, TTLs — plausiveis para o dominio e identicos em toda reaparicao (o inventario guarda).
8. **Espaco negativo arquitetural.** Declarar o que cada agente e cada plane **nunca** faz, como regra dura nomeada com motivo ("o agent-orchestration worker nunca escreve no system of record; ele propoe, o service dispoe"). As proibicoes dao espinha.
9. **Especificacao, nunca transcricao.** System prompts sao **especificados** (o que contem, verbosidade, tom, ordem de precedencia), jamais escritos na integra; tools sao descritas por **contrato**, jamais por assinatura de codigo; documentos consumidos sao descritos pelo que devem conter. (Espelha a regra do `/harness` de nunca escrever system prompts na integra.)
10. **Cobertura sem orfaos.** Nada do product-vision fica sem peca arquitetural que o cubra; nada no documento existe sem lastro no product-vision ou em entrelinhas declaradas como enriquecimento no relatorio.

### O artesanato

Frase-tese primeiro; desenvolvimento depois; a frase final de um paragrafo importante pode cravar uma maxima. Fluxos sao narrados de montante a jusante, com o objeto tipado que atravessa cada fronteira nomeado. Existe **um** diagrama-mestre em arte ASCII mostrando a topologia inteira — e apenas um; o segundo diagrama e a confissao de que a prosa falhou. As velocidades do sistema sao explicitas quando ha mais de uma (o caminho quente sincrono, o morno durável, o frio analitico — cada um com o que pode e o que jamais faz).

---

## Fase 4 — Verificar

Mecanica primeiro, editorial depois.

**Varredura mecanica** (busca literal, todas devem retornar zero no corpo — `_stack-signals.md` excluido do escopo):
- **Stack leakage (bloqueante):** nomes de stack, framework, banco, fila, cache, nuvem, provedor de modelo (a lista vive na skill e e extensivel: langchain, langgraph, redis, kafka, postgres, mysql, mongo, rabbitmq, sqs, kinesis, temporal, kestra, airflow, celery, docker, kubernetes, k8s, aws, gcp, azure, vercel, supabase, openai, gpt, claude, anthropic, gemini, llama, pinecone, weaviate, qdrant, chroma, twilio, stripe, nextjs, react, fastapi, django, nodejs). Confirmar cada acerto antes de corrigir (falsos positivos: "reactive" contem "react").
- **Meta-discurso e recomendacao:** `recomendo`, `sugiro`, `poderia`, `seria interessante`, `uma opcao`, `o ideal seria`, `depende de`, `voce pode escolher`, `como vimos`, `nesta secao`.
- **Restos de montagem:** marcadores de continuacao (`===CONTINUA===`), `TODO`, `TBD`, placeholders.
- **Transcricao de prompt (lei 9):** dentro das secoes de especificacao de prompt, nenhum bloco de codigo comecando com "Voce e" / "Você é" / "You are" — o prompt e especificado, nao transcrito.
- **Continuidade de §:** os cabecalhos de secao numerados atravessam as partes em sequencia continua, sem lacuna nem repeticao.

**Auditoria de cobertura de agentes:** para cada agente da tabela da forca de trabalho, o nome aparece em: a matriz agent x tools, a especificacao de prompt, e pelo menos uma secao de plane. Todos com pelo menos uma ocorrencia.

**Auditoria de cobertura bounded-context x planes:** todo bounded context nomeado nas Partes 01/02 aparece na matriz bounded-context x planes.

**Auditoria de cobertura do product-vision:** a lista da camada explicita da Fase 0, item a item — cada capacidade coberta por elemento arquitetural nomeado.

**Auditoria de costura:** cada enum, papel ubiquo, objeto tipado e numero identico a definicao do inventario em toda ocorrencia; os fios atravessam as secoes (o objeto tipado que sai de um handoff na Parte 03 e o mesmo que entra num plane na Parte 04; o teto de custo definido na fisiologia e o mesmo citado no agente).

**O teste do arquiteto-implementador, por fim:** releia encarnando o leitor. Cada agente saiu com mandato, prompt especificado, tools contratadas, autoridade e comportamento sob falha? Cada plane ativo saiu com contrato de fronteira e failure mode? Alguma pergunta de arquitetura macro sobreviveu? Se sim, a resposta entra no texto — nao no relatorio.

---

## Anti-padroes (o que este documento nunca e)

- **O harness prematuro:** descer a granularidade que pertence ao `/harness` pos-briefing — sub-item por sub-item das 9 dimensoes, eixo de decisao por eixo. A visao arquitetural opera no nivel de papel ubiquo macro; o corte fino e da capacidade a jusante.
- **O stack fantasma:** um papel ubiquo que e nome de produto disfarcado ("the Redis-like cache", "um orquestrador tipo LangGraph"). Se o leitor consegue ler a stack, a lei 5 falhou.
- **O inventario de planes:** listar os 14 planes mecanicamente em vez de narrar o fluxo mestre pelos planes ativos.
- **A duplicacao doutrinaria:** recopiar a taxonomia das 9 dimensoes, dos 14 planes ou dos protocolos de producao em vez de referencia-la. Os portais carregam as PERGUNTAS; a doutrina vive nas skills protocolares.
- **O prompt transcrito:** escrever o system prompt na integra em vez de especifica-lo.
- **O eco do product-vision:** repetir a visao de produto sem projetar a arquitetura que ela exige — o documento deve devolver a arquitetura, nao ecoar o produto.
- **O gate usurpado:** linguagem de decisao congelada. O texto narra com conviccao, mas o header declara `non_binding_upstream: true` e o congelamento e do Architecture Gate e do Stack Gate.

---

## Entrega

O artefato e materializado em `core/architecture-vision/` como conjunto flat narrativo: um arquivo raiz-indice `{slug}-architecture-vision.md` (tese arquitetural em poucos paragrafos, contrato de leitura, mapa das partes, aforismo) + seis partes com secoes numeradas continuas atraves das partes, mais o anexo `_stack-signals.md` (fora da numeracao de secao). Arco fixo-mas-adaptavel:

- **`01-tese-e-topologia`** — a tese arquitetural, o diagrama-mestre ASCII unico, a tabela de classificacao Scope, o(s) system(s) e a platform, o context map macro.
- **`02-territorios`** — os bounded contexts um a um: subdomain class, ubiquitous language, aggregates, modules/services/engines do contexto, relacoes upstream/downstream + anti-corruption layers.
- **`03-forca-de-trabalho-agentica`** — agent orchestrator vs automation orchestrator (a decisao do pre-gate narrada como fato), a tabela da forca de trabalho, e por agente: mandato, especificacao do system prompt, matriz agent x tools, documentos que consome (e o que devem conter), loops com limites, postura de raciocinio, ledger de handoffs agente->agente.
- **`04-planes-de-integracao`** — o fluxo mestre narrado pelos planes ativos + os transversais; por plane: habitantes, contrato de fronteira (objeto tipado), familia de falha; a matriz bounded-context x planes; a linha do tempo de uma requisicao com carimbos.
- **`05-fisiologia-transversal`** — memoria (tiers, inter-sessoes), eventos & policies, guardrails em camadas, permission & control (matriz de autoridade, HITL gates), determinism boundary & CoT, trust & provenance, observabilidade, custo unitario.
- **`06-operacao-e-falhas`** — catalogo de failure modes, modos degradados, partida fria, operacao humana (console, runbooks narrados), evolucao sem quebra, "um turno na vida do sistema", fechamento (nuncas + aforismo).

O anexo **`_stack-signals.md`** e nao-vinculante (`binding_status: non_binding_signal`, `feeds: stack_gate`): tabela `sinal (citacao verbatim + origem: operador | product-vision) -> papel ubiquo que instancia no corpo -> plane(s) onde se ligaria -> nota de trade-off do escritor`.

### As dez vinhetas obrigatorias

Abstracao sem encarnacao nao passa no teste do arquiteto-implementador. O documento contem, no minimo:

1. **Diagrama-mestre ASCII unico** (Parte 01): a topologia ponta a ponta — bounded contexts como territorios, o fluxo mestre atravessando os planes, a forca de trabalho posicionada.
2. **Tabela de classificacao Scope**: peca -> {module/service/engine/subsystem/system/platform} -> bounded context -> superficies transversais.
3. **Tabela da forca de trabalho**: agente -> mandato (1 frase) -> classe de autoridade (`AUTONOMOUS/PROPOSE/ESCALATE`) -> planes que habita.
4. **Matriz agent x tools**: por linha, tool com contrato de uma linha (o que recebe, o que devolve, classe read/write, semantica de erro).
5. **Especificacao de system prompt por agente** (subsecao em prosa na Parte 03): secoes que o prompt deve conter, tom, verbosidade, camadas de precedencia, o que jamais entra nele.
6. **Ledger de handoffs**: agente->agente e plane->plane, com o objeto tipado que cruza cada fronteira.
7. **Matriz bounded-context x planes**: que contexto habita que plane.
8. **Catalogo de failure modes**: falha -> plane onde mora -> resposta automatica -> modo degradado; cobrindo no minimo: fila entupida, evento duplicado/reordenado, tool com resultado desconhecido, contexto envenenado (injection), worker morto, provedor de modelo fora, memoria inconsistente, tenant vazando.
9. **Linha do tempo de uma requisicao** com carimbos reais atravessando os planes.
10. **Um turno na vida do sistema** — narracao corrida de um ciclo operacional inteiro (do evento que acorda o backbone ao repouso), com o operador humano aparecendo nos HITL gates exatos.

Junto do documento (fora dele), o **relatorio de entrega**: paths + tamanhos por parte; as decisoes pre-arquiteturais tomadas em nome do operador (as Q1-Q5 nao respondidas + as estruturais do escritor), cada uma com uma linha de justificativa; os stack signals capturados no anexo; os planes declarados nao-ativos com justificativa de uma linha; os tres a cinco enriquecimentos mais importantes alem do product-vision; o resultado da verificacao; e os proximos passos (`/canonize core/architecture-vision/`, depois `/harness enrich` + `/system-planes enrich` pos-briefing).
