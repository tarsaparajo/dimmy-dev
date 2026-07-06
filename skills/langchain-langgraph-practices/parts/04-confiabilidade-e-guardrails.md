---
parent: skills/langchain-langgraph-practices/SKILL.md
split_axis: parts
discriminator: 04-confiabilidade-e-guardrails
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

> **AVISO — Este arquivo e fragmento.** Fragmento `04-confiabilidade-e-guardrails` do conjunto coeso `cs-langchain-langgraph-practices`. Lido isolado, e doutrina parcial. Indice em `skills/langchain-langgraph-practices/SKILL.md`. **Lembrete de nivel:** agnostico de termos exatos de API — nomes concretos resolvidos em runtime via Context7.

# Parte 04 — Confiabilidade e Guardrails

> Instancia as dimensoes **Permission** (limites), **Control** (barreiras), **Protocols** (validacao) do harness + as Camadas Transversais **T.2 Trust & Provenance Spine** e **T.9 Security & Threat Modeling**.

## 1. Confiabilidade e desenhada, nao acoplada no final

Tese canonica: **confiabilidade nao e algo que se pensa no final** — e um conjunto minimo de mecanismos desenhados desde o inicio. Pode nao ser totalmente *implementavel* no dia um (time pequeno, prazo curto — isso e ok), mas deve ser *desenhado* desde o inicio.

Anti-slogans: "funcionou uma vez", "funcionou na minha maquina", "botei no ar e responde" — nada disso e arquitetura confiavel; e apenas um teste de fumaca. Producao traz variacoes que nao estavam no teste; usuarios erram, abusam, colam dado ruim, tentam manipular; tools falham, ficam lentas, mudam contrato; o proprio provedor de modelo pode trocar/quantizar o modelo silenciosamente. A unica protecao real e desenhar os mecanismos de confiabilidade — guardrails (esta parte), observabilidade e eval (Parte 05).

## 2. Guardrails em 3 camadas

Guardrails nao sao so prompt — mas o prompt tambem e um guardrail (instrucoes basicas de comportamento). A protecao precisa **viver no sistema, nao apenas na instrucao enviada ao modelo.** As tres camadas:

```
[Usuario] -> Input Guard -> [Agente] -> Agent Guard -> [Usuario]
                                |            ^
                                v            |
                          Tool Guard (entrada e saida)
                                |
                             [Tool] -> sistema
```

| Camada | Onde | O que faz |
|--------|------|-----------|
| **Input Guard** | Entrada do usuario, antes do agente | Bloqueia/limpa a entrada. Protege contra **prompt injection direto**. Pode sanitizar, classificar intencao, redirecionar. Filtra PII que nao deve entrar no modelo. |
| **Tool Guard** | Entrada E saida de cada tool | Na entrada: valida parametros antes de executar (a ACL da Parte 01 e o corpo desse guard). Na **saida**: inspeciona o que a tool retornou antes de devolver ao agente — critico para tools que trazem conteudo externo (busca na internet, leitura de documentos). |
| **Agent Guard** | Saida final do agente | Verifica se a resposta e segura, esta no formato esperado, nao vaza dado sensivel. |

## 3. Prompt injection — direto e indireto

O ecossistema de aplicacoes com LLM tem uma familia de riscos que a modelagem de seguranca (Lente 16) consome. Quatro que precisam aparecer:

| Risco | Descricao | Mitigacao |
|-------|-----------|-----------|
| **Prompt injection direto** | Usuario tenta manipular a instrucao do sistema. | Input guard + prompt escrito para nao vazar informacao + golden dataset de casos de ataque (Parte 05). |
| **Prompt injection indireto** | Conteudo externo (email, documento, site, ticket, resultado de busca) vira instrucao maliciosa que o agente consome e executa. | **Tool guard na SAIDA da tool** — se o conteudo recuperado tras instrucoes suspeitas, bloqueia antes de chegar ao agente. Atencao a caracteres invisiveis em email/pagina web. |
| **Output handling** | Saida do modelo vai direto para outro sistema sem validacao. | Validar a saida antes de qualquer efeito (Agent Guard + Tool Guard de entrada do proximo passo). |
| **Excessive agency** | Agente com autonomia/permissao demais para agir. | Menor privilegio, escopo restrito de tool, gate HITL (Parte 03). "Uma coisa e read, outra e write — cuidado com o excesso de permissao." |

A resposta arquitetural a esses riscos e **defesa em profundidade**: menor privilegio, validacao, logs, escopo de tool e aprovacao humana. O prompt injection indireto e o mais subestimado — especialmente em agentes que leem email ou buscam na web.

> **Nota de runtime (Context7):** bibliotecas e utilitarios do ecossistema para validacao de entrada/saida e para forcar formato evoluem — os nomes atuais sao resolvidos via Context7.

## 4. Structured output como guardrail de formato

Forcar a saida do modelo a obedecer um **schema/estrutura** (structured output) e um guardrail de confiabilidade, nao so uma conveniencia. Em vez da tecnica fragil de pedir "responda em JSON valido" no prompt, o ecossistema oferece um modo de **forcar a saida estruturada** — que tenta obedecer o schema e, se falhar, tenta de novo internamente. Critico em **nos de roteamento** ("se aquele no quebra, tudo quebra") e em qualquer ponto que alimenta um sistema a jusante.

> **Nota de runtime (Context7):** o mecanismo concreto de forcar saida estruturada tem nome de API que evolui — resolvido via Context7 na modelagem.

## 5. MCP como tool registry governado

O **MCP (Model Context Protocol)** padroniza a conexao entre agentes e tools, funcionando como um **tool registry** — uma "caixa de ferramentas" governada de um dominio ou empresa. Em vez de espalhar tools em cada agente, concentram-se num servico dedicado com regras de acesso em um unico lugar (naming, ACL, permissoes, restricao read-only), garantindo que **qualquer** agente que chame o registry respeite as mesmas restricoes.

**Recomendacoes canonicas:**
- **Crie o SEU registry.** Nao use registry de terceiro que voce nao auditou — as descricoes das tools entram no contexto do seu agente, uma dependencia que voce nao controla ("garantia de fracasso").
- Nao use registries genericos crus (o registry generico de um banco/cache) — crie a tool especifica que voce precisa (ex.: read-only de uma tabela, com as restricoes do seu contexto).
- **Cuidado:** o registry e mais um servico para manter (latencia, deploy, comunicacao). Ele padroniza a exposicao, mas **permissao, contrato, validacao, logging e fallback continuam sendo decisoes de arquitetura** — o registry nao substitui a arquitetura.
- **Anti-padrao:** tratar MCP como solucao magica.

## 6. Custo e latencia como eixo de primeira classe

Em producao, custo e latencia passam a importar tanto quanto correcao — sao "vida ou morte" para uma solucao comercial. **Recomendacoes:**
- Projete o uso esperado e decida o que pode pagar **antes** de escrever codigo — o custo minimo aceitavel pode nao suportar o modelo mais caro; isso muda a engenharia.
- No **workflow com estado**, o custo e previsivel: cada no se sabe quando executa, sem surpresa. No multi-agente, o custo escapa (Parte 02 §4.3).
- Modelos mais baratos hoje sao otimos em chamada de tool — para solucoes de orquestracao, o conhecimento embutido do modelo importa menos que a **chamada de tool correta** e uma janela de contexto onde ele nao alucina.

## 7. Idempotencia e rate limit como guardrails

- **Idempotencia:** desenhada como guardrail. Se uma automacao reinicia e re-envia um email num passo, use uma **chave de idempotencia** — o efeito acontece uma vez so, mesmo repetindo a operacao (analogia: apertar o botao do elevador duas vezes nao chama dois elevadores). Fundamental em operacoes criticas de automacao profissional.
- **Rate limit:** barreira contra abuso e custo descontrolado; entra no escopo/limite das tools (Parte 01 §4) e nos guardrails de Control.

## 8. Anti-padroes

- Guardrail so no prompt (protecao que nao vive no sistema).
- Tool que traz conteudo externo sem guard de saida (porta aberta para injection indireto).
- Registry de terceiro nao-auditado plugado no agente.
- MCP tratado como solucao magica.
- Structured output "na base do prompt" em no critico de roteamento.
- Sem chave de idempotencia em operacao critica repetivel.
- Custo/latencia deixados para descobrir em producao.

> **Para detalhamento na modelagem (Lente 21 + Lente 16 — Risks):** o desenho concreto dos guardrails, as bibliotecas de validacao atuais, o mecanismo de structured output e a topologia do tool registry entram na modelagem via Context7 e cruzam com a postura de seguranca (`core/security/`, dominio `agentic-llm-security`). Esta parte fixa os **conceitos**; a modelagem fixa a **forma concreta**.
