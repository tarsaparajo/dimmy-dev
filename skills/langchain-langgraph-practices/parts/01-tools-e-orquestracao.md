---
parent: skills/langchain-langgraph-practices/SKILL.md
split_axis: parts
discriminator: 01-tools-e-orquestracao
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

> **AVISO — Este arquivo e fragmento.** Fragmento `01-tools-e-orquestracao` do conjunto coeso `cs-langchain-langgraph-practices`. Lido isolado, e doutrina parcial. O conjunto cobre: tools e orquestracao (este arquivo), workflow com estado e grafo (`02`), human-in-the-loop e persistencia (`03`), confiabilidade e guardrails (`04`), eval/observabilidade/lock (`05`), crosswalk das 9 dimensoes (`06`). Indice em `skills/langchain-langgraph-practices/SKILL.md`. **Lembrete de nivel:** este documento e agnostico de termos exatos de API — os nomes concretos e atuais das primitivas do ecossistema sao resolvidos em runtime via Context7 pelos agentes consumidores.

# Parte 01 — Tools e Orquestracao

> Instancia as dimensoes **Skills** (capacidades reutilizaveis), **Protocols** (interfaces deterministicas) e **Permission** (o que o agente pode fazer) do harness canonico.

## 1. O agente como orquestrador de sistemas

Antes das LLMs com ferramentas, a logica de integracao era: chega um sinal (payload de API, mensagem, webhook), codigo duro decide o que fazer com `if/else`. Com o ecossistema LangChain, entra um componente no meio que **interpreta** a entrada nao-estruturada e **decide** qual acao tomar — gerar uma resposta ou acionar outro sistema por meio de uma **tool**.

A distincao operacional que sustenta toda a arquitetura: **o agente nao e dono da operacao — ele e uma camada de decisao controlada.** O agente interpreta e decide; as tools bem desenhadas executam com seguranca; os sistemas internos validam e aplicam efeito. O agente e, no fundo, a extensao de um ou mais sistemas — a tool e a ponte, e o sistema e quem manda.

**Recomendacao canonica:** trate o agente como um funcionario competente porem falivel. A decisao que ele propoe nao e a decisao que se executa cega — ela passa por uma camada deterministica antes de virar efeito. Essa e a diferenca entre uma demo que funciona uma vez e uma arquitetura que fica de pe.

## 2. Anatomia de uma boa tool

No ecossistema LangChain, uma funcao comum vira uma **tool** por um mecanismo declarativo simples, e a **descricao textual da tool e injetada no contexto do agente** — e o equivalente funcional ao docstring/comentario da funcao, so que agora com efeito operacional: e por essa descricao que o modelo decide se e como chamar a tool. Consequencia direta: **uma tool bem escrita reduz o que voce precisa repetir no prompt.** O prompt fica limpo; a tool carrega a propria semantica.

> **Nota de runtime (Context7):** o mecanismo declarativo concreto (decorator/wrapper) e a forma de anexar tools ao modelo tem nomes especificos e evoluem — o agente consumidor resolve o termo atual via Context7 no momento da materializacao.

Uma boa tool tem **contrato minimo explicito** — pense nela como uma boa funcao de codigo:

| Elemento do contrato | Recomendacao |
|----------------------|-------------|
| **Nome claro** | Descritivo, com verbo de acao a frente (leitura tende a comecar por um verbo de consulta). O nome entra no contexto do modelo E e lido por humanos — importa para os dois. |
| **Entrada esperada (tipada)** | Parametros que a tool precisa, tipados. O agente precisa saber exatamente o que passar. |
| **Descricao** | O que a tool faz, em linguagem que o modelo entenda — vira contexto. Sem vazar detalhe interno do sistema. |
| **Saida esperada (tipada)** | Tipo e estrutura do retorno declarados. Garante que o agente saiba o que esperar e como usar. Entrada + saida tipadas = o contrato completo. |
| **Tratamento de erro** | Obrigatorio. Se a tool chama um sistema externo que falha, ela comunica isso de volta ao agente de forma estruturada — senao o agente pode **alucinar que a acao aconteceu** (ex.: "enviei o email") quando nao aconteceu. |
| **Escopo/limite operacional** | Uma tool faz **uma coisa bem**. Uma tool de email so faz email. Nao a estenda para varias responsabilidades. Excecao: tools generativas por design (ex.: execucao de codigo). Ao conectar sistemas — o caso comum — a tool deve ser o mais especifica possivel. |

**Anti-padrao:** tool generica demais (`run_sql`, `execute_action`, `update_anything`). Ela **transfere o risco do sistema para o agente** — permite instrucao ampla demais e perde-se o controle. Especificidade da tool = controle.

## 3. Read tools vs Write tools

A distincao mais importante do design de tools. Ferramentas de leitura e de escrita tem riscos diferentes e exigem politicas diferentes.

| Tipo | Exemplos conceituais | Risco | Politica recomendada |
|------|----------------------|-------|----------------------|
| **Read tool** | buscar cliente, listar pedidos, consultar politica, verificar agenda, recuperar historico | Baixo — sem efeito colateral | Uso mais livre, mas ainda com **controle de acesso** (ver §4) e cuidado com **custo** (query cara pode derrubar o banco). |
| **Write tool** | enviar email, alterar status, cancelar pedido, criar cobranca, abrir solicitacao | Alto — efeito colateral permanente | **Controle de efeito colateral.** Escrita sensivel exige aprovacao humana no inicio do projeto (ver Parte 03 — human-in-the-loop). |

**Recomendacao canonica (permissao de banco):** a permissao do agente sobre a base deve ser **read-only**. Se e preciso escrever, faca-o por uma tool especifica e restrita ("uma tool bonitinha, so para escrever numa tabela"), nunca dando conexao crua com permissao de escrita/delete ao agente. Dar permissao de delete ao agente e anti-padrao total e absoluto.

**Regra de escrita irreversivel:** para efeitos sem volta (transferir dinheiro, criar cobranca, cancelar pedido), o desenho canonico **pausa o agente e pede aprovacao humana** ate a solucao ganhar confianca comprovada por testes extensivos — e, em contexto enterprise, com a responsabilidade dividida (sign-off de superiores). A metafora canonica: uma acao irreversivel e como atirar uma flecha — nao tem volta.

## 4. Autorizacao e escopo — no codigo, nunca no prompt

Quando o agente recebe uma requisicao de um usuario autenticado, o fluxo canonico e:

1. O front-end/back-end resolve a identidade e as permissoes do usuario (esse usuario pode X, Y, Z?).
2. As permissoes entram no **contexto** do agente como flag.
3. Quando o agente chama uma tool, ele passa essas permissoes.
4. A **tool valida rigidamente**, em codigo duro, se a acao e permitida.

**Regra de ouro (inviolavel):** permissao sensivel de escrita **NAO vai no prompt** — vai em **codigo duro** dentro da tool. Prompt e probabilistico e pode errar; codigo duro nao. "Se isso, entao nao faca aquilo" escondido no prompt e um dos anti-padroes classicos.

O escopo de cada tool responde quatro perguntas: **Quem** (usuario autenticado, papel/grupo), **Quando** (o contexto valido para a operacao), **Campos** (quais campos podem retornar / sem vazar dado confidencial ao cliente final), **Limite** (valor maximo, rate limit, paginacao). Permissao nao e frase solta no prompt — ela vive no contrato e na execucao.

## 5. Regra de negocio pertence ao sistema, nao ao agente

Load-bearing: o agente entende o que entra e propoe uma decisao; **quem valida a decisao nao e outra LLM — e uma regra dura.** O agente pode pedir "cancele o pedido", mas quem sabe se o pedido pode ser cancelado e o dominio de pedidos (existe? o usuario pode? o status permite? precisa de aprovacao? o que logar?). O agente conversa em **intencao**; o sistema interno opera com comandos, estados, regras e efeitos colaterais.

**Recomendacao de forma:** o agente nao fala a linguagem crua do sistema (nao manipula SQL, nao mexe em dominio cru). Ele solicita uma **intencao controlada** por uma tool com contrato claro (`solicitar_cancelamento(pedido, motivo)`), e o sistema decide se a acao e permitida e a executa. A protecao nao vem de um prompt melhor — vem do desenho da integracao.

## 6. Anti-Corruption Layer (ACL) — a camada deterministica

Padrao geral de design (nao especifico de IA) que, no contexto agentic, **vive dentro da tool** (ou entre a tool e o sistema). Sua funcao: impedir que a LLM probabilistica tome uma decisao que corrompa o sistema a jusante. Quatro responsabilidades canonicas:

| Funcao | O que faz |
|--------|-----------|
| **Traduzir** | Converte entre o formato/intencao do agente e o formato do sistema externo. |
| **Validar** | Garante que os parametros estao corretos antes de executar. |
| **Limitar** | Impede o agente de sair do escopo permitido (ex.: so ler tabelas especificas, so escrever numa tabela). |
| **Registrar** | Loga toda interacao para auditoria e observabilidade (ver Parte 05). |

A ACL e, na pratica, um **guardrail deterministico** entre o agente probabilistico e os sistemas. Ela pode atrasar um pouco o projeto — mas e o que diferencia uma solucao que fica de pe de uma que da problema todo dia. Uma tool de banco correta e uma **funcao restrita que abstrai o SQL por completo**, longe do modelo.

## 7. MCP como tool registry (visao geral — detalhe na Parte 04)

Em vez de a tool nascer sempre junto do agente, o ecossistema permite concentrar tools num servico dedicado (**tool registry** de um dominio ou empresa), com regras de acesso governadas em um unico lugar. Isso e tratado em profundidade na Parte 04 (confiabilidade e guardrails), incluindo o cuidado critico de **nunca usar registry de terceiro nao-auditado** — porque as descricoes das tools entram no contexto do seu agente.

## 8. Red flags de design de tools

- Agente com acesso direto a banco/CRM/pagamento, sem camada de protecao.
- Tool generica demais (escopo aberto — o agente pode fazer qualquer coisa).
- Regra critica de negocio escondida no prompt (classico dos classicos).
- Acao com efeito colateral sem aprovacao humana.
- Permissao infinita dada ao agente ("a responsabilidade e sua, nao e do agente — foi voce que deu a permissao errada").
- Nenhum fallback quando a tool falha.

> **Para detalhamento na modelagem (Lente 21, camada stack-refinement):** o desenho concreto de cada tool (contrato tipado, ACL, read/write split, escopo de permissao) e os nomes atuais das primitivas do ecossistema entram na modelagem via Context7. Esta parte fixa os **conceitos**; a modelagem fixa a **forma concreta**.
