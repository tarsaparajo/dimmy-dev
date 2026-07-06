---
parent: skills/langchain-langgraph-practices/SKILL.md
split_axis: parts
discriminator: 05-eval-observabilidade-e-lock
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

> **AVISO — Este arquivo e fragmento.** Fragmento `05-eval-observabilidade-e-lock` do conjunto coeso `cs-langchain-langgraph-practices`. Lido isolado, e doutrina parcial. Indice em `skills/langchain-langgraph-practices/SKILL.md`. **Lembrete de nivel:** agnostico de termos exatos de API — nomes concretos resolvidos em runtime via Context7.

# Parte 05 — Eval, Observabilidade e Lock

> Instancia a dimensao **Observability** do harness + as Camadas Transversais **T.3 Determinism Boundary**, **T.6 Evaluation & QA**, **T.8 Evolution & Lifecycle**, **T.5 Cost**. Referencia (nao duplica) a skill `agent-evaluation-protocol` como fonte canonica de EDD.

## 1. Os quatro pilares da arquitetura confiavel

Alem dos guardrails (Parte 04), a confiabilidade se apoia em quatro verbos:

| Pilar | Verbo | Pergunta que responde |
|-------|-------|----------------------|
| **Observabilidade** | Ver | O que esta acontecendo agora? |
| **Eval** | Medir | Isso esta bom? Quao bom? |
| **Guardrails** | Limitar | O que o agente nunca pode fazer? (Parte 04) |
| **Ciclo de melhoria** | Melhorar | Como ficar melhor com o tempo? |

## 2. Observabilidade — tracing como inegociavel

**Tudo se beneficia de tracing** — do LLM simples ao agente longo, e algo inegociavel. **Sem log nao existe operacao confiavel; existe apenas uma resposta que parece correta.**

### 2.1 Trace = a historia da execucao

Guardar so a resposta final nao basta. O **trace** reconstroi o caminho: entrada do usuario -> decisao do agente -> tool chamada -> argumentos passados -> resultado -> resposta/acao. Quando uma eval falha, o trace mostra **onde** o problema foi: no contexto, no plano, na tool, nos argumentos ou no output final. O agente pode iterar tool -> decisao -> tool varias vezes; sub-agentes sao derivacoes do mesmo padrao.

### 2.2 O que instrumentar

Entrada E saida (nao so a saida), qual modelo/versao foi usado, qual tool foi chamada com quais parametros e qual retorno, o contexto recuperado, custo, latencia, e o usuario/thread responsavel. O objetivo e **reconstruir a execucao quando algo der certo, errado ou caro demais**. Registrar sem **timestamp** e voar no escuro.

### 2.3 Golden signals (metricas de projeto)

Distintas das metricas de eval — sao os sinais minimos de saude operacional:

| Signal | O que mede |
|--------|-----------|
| **Latencia** | Tempo total da requisicao (degradacao impacta UX). |
| **Taxa de erro** | % de chamadas com falha (um erro raro em muitas chamadas e ok; erro recorrente vira ticket + pull de traces). |
| **Tool call correta** | Se o agente chamou a tool certa — tao importante quanto o conhecimento do agente; revela diferencas brutais entre modelos. |
| **Saturacao** | Uso de tokens/contexto (previne truncamento silencioso). |

> **Nota de runtime (Context7):** plataformas de tracing/observabilidade proprias do ecossistema existem e evoluem; log e tracing sao intercambiaveis (log para fatos de sistema, tracing para detalhe de LLM). Os nomes atuais das plataformas e integracoes sao resolvidos via Context7.

## 3. Criterio de sucesso — definido antes do codigo

"Resposta correta" e obvio porem insuficiente (uma resposta pode acertar sem querer). Cresca o criterio de aceite antes de escrever codigo:

- Resposta bem fundamentada (faithfulness em RAG — fiel ao trecho recuperado).
- Chamou a tool certa, o mais cedo possivel.
- **Custo aceitavel** — projetar o uso esperado, decidir o que se pode pagar.
- Seguiu o formato esperado (schema).
- Tomou os passos necessarios (eficiencia — "saindo da era da forca bruta para a elegancia").

A metrica e so a regua; o **criterio de sucesso vem do produto, da operacao e do risco**.

## 4. Eval — sair do "feeling"

"Eu achei bom" nao escala. A disciplina de eval (medir sistematicamente a qualidade) e detalhada canonicamente na skill `agent-evaluation-protocol` (Eval-Driven Development — EDD, 4 dimensoes, multi-judge, golden lifecycle). **Esta parte referencia essa skill como fonte da verdade** — nao duplica sua taxonomia. Aqui ficam as praticas do ecossistema que a alimentam:

### 4.1 Golden datasets

- **~50 casos bem escolhidos** ja sao muito melhores que opiniao solta. Se nao ha 50 casos reais, **sintetize**. Comece pequeno (so a resposta vs. esperado) e enriqueca com o comportamento esperado: **acao, ferramenta, argumento, resultado**.
- O input que mais importa e o **input real de producao** — mais que um golden dataset (que carrega o vies de quem o montou).

### 4.2 Regressao

Todo mudanca apos o go-live exige **teste de regressao** — um modelo novo ou um ajuste de prompt pode quebrar o que ja funcionava. Comparar versoes lado a lado para saber se uma mudanca melhorou ou quebrou algo.

### 4.3 LLM-as-judge

Usar um modelo para avaliar a saida de outro — tecnica valida e cada vez mais adotada, escala a avaliacao alem do humano (detalhamento na skill `agent-evaluation-protocol`).

## 5. Versionamento + lock (T.3 Determinism, T.8 Evolution)

O que muda o comportamento entra no contexto do agente — logo tudo isso e versionado e, no caso do modelo, **travado**:

| Artefato | Acao | Justificativa |
|----------|------|---------------|
| **Prompt** | Versionar (ex.: em arquivo proprio, separado) e testar variacoes. | Um detalhe no prompt muda muito a qualidade. |
| **Modelo** | **Lockar a versao exata.** | **Jamais usar "latest" / "sempre o ultimo modelo" em producao** — isso e problema terrivel. Toda troca de modelo exige re-avaliacao completa com eval. Fez o agente, passou nos testes -> nao troca o modelo sem motivo e sem re-teste. |
| **Tool** | Versionar descricao e parametros. | Tudo na tool entra no contexto — mudanca tem efeito cascata; observar lado a lado ao longo do tempo. |
| **Contexto recuperado** | Registrar o que foi injetado. | Essencial para debug de alucinacao e qualidade de RAG. |

> **Nota de runtime (Context7):** provedores que oferecem uma tag "sempre o ultimo modelo" existem — o anti-padrao e usa-la em producao. Os nomes de modelos, versoes e provedores mudam constantemente; nunca cravar um nome de modelo especifico na doutrina — o modelo concreto e decidido no Stack Gate e resolvido em runtime.

## 6. Ciclo de melhoria — o loop virtuoso

```
Coletar dados de uso -> Analisar falhas e pontos cegos -> Melhorar prompt/tools/modelo -> Medir com eval -> Repetir
```

Use falhas para melhorar (como aprendizado humano — erra, corrige, melhora). Registre todas as interacoes; identifique padroes de falha; crie datasets de eval com casos reais; itere e compare metricas. Os traces permitem **criar e melhorar as evals que voce ja tem** — o flywheel que tira a solucao da infancia ("esta funcionando? nao sei o quanto e bom") para a maturidade.

## 7. Tipos de falha por arquitetura (o que observar em cada uma)

Conhecer o tipo de sistema permite prever/cercar a falha:

| Arquitetura | Falha tipica |
|-------------|--------------|
| LLM simples | Resposta ruim, formato errado, custo/latencia. |
| RAG | Contexto recuperado irrelevante (a falha nao e geracao — e retrieval). |
| Workflow/grafo | Estado incorreto, branch errado, loop ruim. |
| Agente com tools | Tool errada, argumento errado/JSON quebrado, acao indevida por gap de permissao. |
| Agente longo | Memoria/contexto ruim, plano fragil, sub-tarefa desalinhada. |

Quanto mais autonomia, estado e acao, maior a necessidade de trace, controle e aprovacao.

## 8. Checklist final da arquitetura confiavel

1. Consigo **ver** o que aconteceu? (observabilidade/trace)
2. Consigo **medir** se foi bom? (eval)
3. Consigo **limitar dano**? (guardrails — Parte 04)
4. Consigo **pausar acoes sensiveis**? (HITL — Parte 03)
5. Consigo **comparar versoes** (modelo/prompt/tool)?
6. Consigo **melhorar na base das falhas**?

Se a resposta for "nao", ainda nao ha arquitetura confiavel — ha uma demo que parece funcionar.

> **Para detalhamento na modelagem (Lente 21 + Lente 08 — Tests + Lente 17 — Observability):** as plataformas concretas de tracing/eval, o formato dos golden datasets e a estrategia de lock de modelo entram na modelagem via Context7 e cruzam com `agent-evaluation-protocol`. Esta parte fixa os **conceitos**; a modelagem e o EDD fixam a **forma concreta**.
