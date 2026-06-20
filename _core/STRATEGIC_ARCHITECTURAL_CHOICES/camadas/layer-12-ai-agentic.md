---
parent: _core/STRATEGIC_ARCHITECTURAL_CHOICES.md
split_axis: camadas
discriminator: layer-12-ai-agentic
reading_contract: fragment_of_cohesive_set
cohesive_set_id: cs-strategic-architectural-choices
must_read_together_with:
  - _core/STRATEGIC_ARCHITECTURAL_CHOICES/camadas/layer-01-estilo-macro.md
  - _core/STRATEGIC_ARCHITECTURAL_CHOICES/camadas/layer-02-composicao-produto.md
  - _core/STRATEGIC_ARCHITECTURAL_CHOICES/camadas/layer-03-organizacao-dominio.md
  - _core/STRATEGIC_ARCHITECTURAL_CHOICES/camadas/layer-04-backend-aplicacao.md
  - _core/STRATEGIC_ARCHITECTURAL_CHOICES/camadas/layer-05-frontend-experiencia.md
  - _core/STRATEGIC_ARCHITECTURAL_CHOICES/camadas/layer-06-dados-persistencia.md
  - _core/STRATEGIC_ARCHITECTURAL_CHOICES/camadas/layer-07-eventos-mensagens.md
  - _core/STRATEGIC_ARCHITECTURAL_CHOICES/camadas/layer-08-infra-deploy.md
  - _core/STRATEGIC_ARCHITECTURAL_CHOICES/camadas/layer-09-multi-tenant.md
  - _core/STRATEGIC_ARCHITECTURAL_CHOICES/camadas/layer-10-seguranca-governanca.md
  - _core/STRATEGIC_ARCHITECTURAL_CHOICES/camadas/layer-11-superficies-cliente.md
  - _core/STRATEGIC_ARCHITECTURAL_CHOICES/camadas/layer-12-ai-agentic.md
  - _core/STRATEGIC_ARCHITECTURAL_CHOICES/camadas/layer-13-organizacao-codigo.md
  - _core/STRATEGIC_ARCHITECTURAL_CHOICES/camadas/layer-14-decisoes-transversais.md
  - _core/STRATEGIC_ARCHITECTURAL_CHOICES/sintese-horizontal-e-casos.md
---

> ⚠️  **FRAGMENTO DE CONJUNTO COESO (P19)** — Este arquivo é uma parte do substrato fragmentado `_core/STRATEGIC_ARCHITECTURAL_CHOICES.md` (eixo `camadas`, discriminador `layer-12-ai-agentic`). Ele NÃO é autossuficiente. As 14 camadas são lidas em conjunto pelo `architecture-gate` para congelar a forma do sistema. Para entender a verdade arquitetural completa, leia o conjunto coeso via `/brain-query cohesive STRATEGIC_ARCHITECTURAL_CHOICES` ou abra o índice em `_core/STRATEGIC_ARCHITECTURAL_CHOICES.md`.
>
> **Conjunto coeso:** índice + 14 camadas + 1 síntese horizontal/casos canônicos = 16 arquivos.


---

## 12. AI e Agentic Architecture
> **Diagnóstico:** se o produto usa IA generativa, agentes ou pipelines com LLM, qual é a postura arquitetural?

Esta camada cobre decisões estruturais sobre o uso de LLMs e agentes no produto. Ela é decidida no Architecture Decision Gate quando o briefing indica uso de IA; é dispensada quando não há IA no produto. Para casos como Bizzidia (orquestração multiagente com Master Agent), esta camada é central e seu Gate é especialmente denso.

### Eixos de decisão estruturais

**Eixo 1 — Postura de LLM.** O produto usa LLM? Se sim, em qual papel? Opções estruturais: sem LLM; LLM como auxiliar de UI (assistente em campos); LLM como pipeline de processamento (extração, classificação, resumo); LLM como agente autônomo (toma ações, chama tools); LLM como orquestrador (Master Agent que coordena outros agentes).

**Eixo 2 — Estratégia de fundamentação (grounding).** Como o LLM acessa conhecimento específico do domínio? Opções estruturais: sem fundamentação (LLM puro com prompt engineering apenas); fine-tuning (modelo treinado em dados específicos); RAG (Retrieval-Augmented Generation) com vector store; fine-tuning + RAG combinados; tool use (LLM chama APIs do produto para buscar dados em tempo real); agente com memória (estado persistente entre interações).

**Eixo 3 — Modelo de agentes.** Se há agentes, qual a topologia? Opções estruturais: agente único; multiagente colaborativo (cada agente tem especialidade, coordenam por mensagens); multiagente hierárquico com Master Agent (Master coordena, sub-agentes executam); multiagente com mediação por contratos formais (agentes comunicam via schemas validados, não chamadas livres); enxame (agentes paralelos competindo).

**Eixo 4 — Postura de provedor de LLM.** O produto fica preso a um provedor? Opções estruturais: provedor único (lock-in deliberado, melhor performance); abstração com adapter (pode trocar provedor, mas requer engenharia); modelo aberto self-hosted (Llama, Mistral, etc., evita lock-in mas exige operação); estratégia híbrida (modelos diferentes para tarefas diferentes — modelo grande para complexidade, pequeno para volume).

**Eixo 5 — Estratégia de evals.** Como a qualidade do output do LLM é medida? Opções estruturais: sem evals (assume que funciona); evals manuais ad-hoc (humanos revisam amostras); evals automatizados em CI (testes regressivos contra dataset); evals contínuos em produção (sample de tráfego avaliado por LLM-as-judge ou humanos); evals com ground truth (dataset de referência mantido).

**Eixo 6 — Postura de MCP (Model Context Protocol).** O produto expõe capacidades como servidor MCP? Consome MCPs externos? Opções estruturais: sem MCP; consumidor de MCPs (produto usa servidores MCP de terceiros); servidor de MCP (produto expõe suas capacidades como MCP para agentes externos); ambos (consome e expõe).

**Eixo 7 — Estratégia de contexto e memória.** Como o agente mantém estado entre interações? Opções estruturais: sem memória (cada interação é fresh); memória de curto prazo (window de conversação); memória de longo prazo via vector store (busca semântica em interações passadas); memória estruturada (estado persistente em banco relacional ou KV); memória híbrida (estruturada para fatos, semântica para contexto).

**Eixo 8 — Modelo de orquestração de agentes.** Como agentes são coordenados em fluxos longos? Opções estruturais: chamadas síncronas (agente A chama agente B e espera); workflow durável (Temporal, Inngest — estado persistido, replay, retry); event-driven (agentes reagem a eventos, coreografia); Saga pattern para mudanças cross-domain com compensação.

### Cartões de decisão

| Escolha                          | Recomendação de quando usar                                   | Atenção                                |
| -------------------------------- | ------------------------------------------------------------- | -------------------------------------- |
| **RAG**                          | Conhecimento específico que muda com frequência; documentação proprietária | Qualidade depende fortemente de chunking, embeddings e re-ranking |
| **Fine-tuning**                  | Comportamento ou estilo específico; dados sensíveis offline   | Custo de treino; precisa retreinar quando dados mudam |
| **Tool Use**                     | LLM precisa agir no mundo (ler banco, chamar API, calcular)   | Tools precisam ter contratos formais e validação rigorosa |
| **Multiagent**                   | Tarefas que se beneficiam de especialização e divisão         | Coordenação fica complexa; latência soma |
| **Master Agent (orchestration)** | Sistema com domínios distintos que precisam mediação          | Master vira ponto único; precisa ser robusto e observável |
| **MCP Consumer**                 | Produto se beneficia de capacidades externas via padrão       | Depende de qualidade dos servidores externos |
| **MCP Server**                   | Produto quer se integrar com agentes (Claude, ChatGPT, etc.)  | Vira contrato público; deprecation precisa ser cuidadosa |
| **Evals automatizados**          | LLM no caminho crítico de funcionalidades importantes         | Dataset de referência precisa de manutenção |
| **Workflow durável para agentes**| Fluxos com múltiplos passos, retry, human-in-the-loop         | Adiciona infra (Temporal, etc.); compensa em complexidade |
| **CRDT-like consensus entre agentes** | Múltiplos agentes propõem mudanças no mesmo estado     | Resolução de conflitos é desafio aberto; usar com cuidado |

### Padrões críticos para AI/Agentic

**Schema-driven contracts entre agentes.** Quando há multiagent, agentes não devem se comunicar via prompts livres — devem trocar mensagens validadas contra schemas formais (JSON Schema, Zod, Pydantic). O Master Agent fala via schemas; sub-agentes recebem inputs estruturados e produzem outputs estruturados. Isso é o que diferencia "multiagent disciplinado" de "spaghetti de prompts".

**Idempotência em ações de agente.** Toda ação que o agente toma no mundo (criar registro, enviar email, cobrar cartão) precisa ser idempotente, porque retries são frequentes em fluxos com LLM (timeout, ambiguidade, falha de tool). Idempotency keys derivadas de contexto (não aleatórias) são preferíveis.

**Circuit breaker para LLM.** Se o provedor de LLM está degradado, o sistema precisa ter fallback (modelo menor, resposta cacheada, rejeição educada). Sem isso, falha de LLM derruba feature inteira.

**Audit-First para agentes.** Toda ação de agente é registrada com input completo, output completo, tools chamados, e justificativa quando disponível. Isso é não-negociável em domínios sensíveis (saúde, financeiro).

**Cost monitoring em tempo real.** Custo por interação com LLM varia ordens de magnitude entre modelos. Sem monitoramento por usuário/tenant/feature, custo escapa silenciosamente.

### Decisão no Architecture Gate

A camada inteira é decidida no Architecture Decision Gate quando o briefing indica uso de IA. As decisões mais radicais (LLM sim/não; multiagent sim/não; Master Agent sim/não; MCP sim/não) são travadas no Gate porque elas reorganizam ondas inteiras (Onda 6 — Harness Engineering — fica radicalmente diferente em produto agentic vs sem agente). Decisões internas (qual modelo de embedding, qual provedor específico, qual framework de evals) ficam para o Stack Decision Gate. A decisão de MCP merece destaque: se o produto será **servidor** MCP, isso é decisão estratégica que afeta contratos públicos e roadmap de longo prazo, e precisa ser deliberada no Gate, não emergir.

---
