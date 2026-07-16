---
name: harness-production-protocol
description: "Skill protocolar canonica (v1.43.0+) — protocolo de engenharia para construir sistemas agenticos robustos em producao, do ponto de entrada da requisicao ao pipeline de avaliacao e deploy. Traduz a arquitetura completa do harness em processos executaveis e boas praticas aplicaveis: montagem e compressao de contexto, guardrails de entrada e saida, loop agentico com tratamento de erro e recursion limit, retries com backoff e jitter, fallbacks multi-provedor, idempotencia em escritas, HITL, caching em multiplas camadas, memoria inter-sessoes, checkpointers, LLMOps (observabilidade, golden sets, gates de CI/CD), streaming, saida estruturada, least privilege de ferramentas, rate limiting e defesa em profundidade contra prompt injection. Consumida primariamente por architecture-vision-writer (desenho arquitetural pre-briefing) e secundariamente por briefing-harness, lens-21-harness e a camada de implementacao. NAO invocavel diretamente. Nivel de engenharia de producao, agnostico de framework — nomes concretos de biblioteca sao resolvidos em runtime pelos agentes consumidores via Context7."
non_user_invocable: true
protocol_skill_role: internal_canonical_reference
substrate_status: cohesive_index
cohesive_set_id: cs-harness-production-protocol
split_axis: parts
parts:
  - skills/harness-production-protocol/parts/01-fundamentos-e-montagem-de-contexto.md
  - skills/harness-production-protocol/parts/02-loop-orquestracao-e-saida.md
  - skills/harness-production-protocol/parts/03-confiabilidade-e-economia.md
  - skills/harness-production-protocol/parts/04-guardrails-e-defesa-em-profundidade.md
  - skills/harness-production-protocol/parts/05-memoria-llmops-e-crosswalk.md
reading_contract: cohesive_index_of_set
---

# Skill Protocolar — Harness em Producao

**Tipo:** Skill protocolar interna, nao invocavel diretamente. Indice de conjunto coeso fragmentado por P19.
**Introduzida em:** v1.43.0.
**Consumidor primario:** `architecture-vision-writer` (desenha o cruzamento Harness x System Planes ponta a ponta antes do briefing — consome este protocolo para descrever com fidelidade de producao o loop agentico, os guardrails, a confiabilidade e o pipeline de eval de cada agente).
**Consumidores secundarios:** `briefing-harness` (enrich — instancia estas praticas por agente em `core/harness/`), `lens-21-harness` (modelagem da Onda 6 — refina o harness com estas praticas), `impl-executor` / `impl-eval-executor` / `impl-reviewer` (implementacao e revisao de componentes agenticos — verificam que a implementacao materializa estas praticas).
**Companheiras:** `skills/harness-9-dimensions/SKILL.md` (as 9 Harness Dimensions + 70 sub-itens + 10 Camadas Transversais que este protocolo instancia em codigo de producao), `skills/harness-integration-planes/SKILL.md` (os 14 planes externos onde estas praticas se materializam), `skills/system-planes-production-protocol/SKILL.md` (protocolo irmao — boas praticas de producao dos planes de integracao), `skills/agent-evaluation-protocol/SKILL.md` (disciplina EDD — referenciada em avaliacao, nao duplicada).

> **Este arquivo e o INDICE de um conjunto coeso fragmentado por P19.** O conteudo vive em 5 fragmentos sob `skills/harness-production-protocol/parts/`. Para consumir o protocolo completo, **ler o conjunto coeso inteiro** — leitura parcial e detectada como `partial_substrate_read` (severidade critica) pelos revisores. Cada parte abre com banner de fragmento.

---

## 1. Filosofia canonica

Um **LLM** e uma maquina de gerar texto: recebe texto, preve o proximo token mais provavel e devolve texto. Ele **nao** chama ferramentas, nao pesquisa na internet, nao gerencia o proprio contexto, nao faz caching e nao se protege de inputs indevidos. Tudo aquilo que **nao e gerar texto** e responsabilidade de codigo externo.

**Harness** e o nome dado a esse codigo: toda a camada que envolve o LLM e lhe confere capacidade de agir, proteger-se, otimizar custo e persistir estado. A relacao se resume assim:

> **Agente = LLM + Harness**

O termo *agente* deriva de *agere* (agir). Um LLM isolado nao age — apenas gera texto. Ele passa a agir quando o harness lhe fornece **atuadores** (mecanismos para executar acoes no mundo) e **sensores** (mecanismos para receber o feedback dessas acoes de volta no contexto). Ferramentas de agente sao exatamente isso: o LLM e o nucleo, mas o gerenciamento de contexto, a busca na web e a execucao de acoes sao harness.

**Implicacao central:** o trabalho de engenharia de IA em producao e, em quase sua totalidade, **construir o harness**. O LLM e um componente que se acopla; o valor e a robustez do sistema estao em tudo que o cerca — montagem e compressao de contexto, guardrails de entrada e saida, o loop de execucao de ferramentas com tratamento de erro e limite de recursao, retries com backoff e jitter, fallbacks multi-provedor, idempotencia em escritas, HITL para acoes criticas, caching em multiplos niveis, memoria inter-sessoes, checkpointers para persistencia de estado, e um pipeline de LLMOps com observabilidade, golden sets versionados e gates de CI/CD. Cada camada e mensuravel e ajustavel a partir do que a observabilidade revela em producao — e e esse ciclo de medir, refinar e promover com seguranca que separa uma demo de um sistema confiavel.

---

## 2. Invariantes deste protocolo

Espelham as invariantes de `harness-9-dimensions` §10 e das demais skills protocolares. Violacao = anti-padrao operacional detectavel.

1. **Autocontido.** Este documento e as suas partes NAO referenciam nenhuma fonte externa de origem (material, curso, autor, transcricao). Todo o conhecimento e apresentado como doutrina propria e autossuficiente.
2. **Agnostico de framework (INVARIANTE CENTRAL).** O nivel e de **engenharia de producao** — praticas, criterios de decisao e trade-offs. Conceitos duradouros (loop agentico, guardrail, idempotency key, checkpointer, prompt caching, golden set) aparecem pelo nome estavel; **nomes literais de biblioteca, assinaturas de funcao, decorators e classes NAO sao cravados** — a API muda com o tempo e cravar nomes datados desatualiza o protocolo. Os nomes concretos e atuais sao **responsabilidade dos agentes consumidores em runtime**, resolvidos via Context7 (fallback web) no ponto de uso.
3. **Sem exemplos de codigo.** Este protocolo descreve a **pratica** em prosa e tabelas — nunca em blocos de codigo executavel. Codigo data e engessa; a pratica descrita sobrevive a troca de framework.
4. **Recomendacoes calibradas por custo do erro.** Muitas escolhas (precision vs recall, sumarizar vs podar, retry vs fallback) sao decisoes de engenharia com trade-off explicito — o protocolo explicita o trade-off e recomenda o default, mas a escolha final e do contexto.
5. **Enriquecimento aditivo.** Evolucoes deste protocolo acrescentam, nunca truncam praticas ja canonizadas.
6. **Vocabulario canonico do harness preservado.** As 9 dimensoes, os 70 sub-itens e as 10 Camadas Transversais mantem os nomes canonicos de `harness-9-dimensions`. Este protocolo os INSTANCIA em codigo de producao, nao os renomeia.

---

## 3. Doutrina Context7 (resolucao de nomes de API em runtime)

Consequencia direta da Invariante 2: **os nomes concretos e atuais das primitivas de framework sao resolvidos pelos agentes consumidores no ponto de uso**, nunca cravados aqui.

- **`architecture-vision-writer`**, ao descrever a arquitetura de um agente, cita o papel ubiquo da pratica (ex.: "checkpointer de estado", "guardrail deterministico de entrada") — nunca o produto concreto; a stack concreta e sinal nao-vinculante que alimenta o Stack Gate.
- **`briefing-harness`** e **`lens-21-harness`**, ao instanciar estas praticas para uma stack ja decidida, DEVEM consultar Context7 (fallback `web_fetch` + `web_search`, conforme `_core/ARCHITECTURAL_PLAYBOOK` §9) para os nomes atuais das primitivas do framework que materializam cada pratica.
- **`impl-executor`** e **`impl-eval-executor`**, ao implementar, resolvem os nomes concretos via Context7 no momento da escrita do codigo.

> **Regra pratica:** escopo restrito por consulta (uma capacidade por query — ex.: "como configurar retry com backoff exponencial", "como persistir o estado de um workflow entre execucoes"). Registrar a consulta na evidencia do artefato materializado.

---

## 4. Estrutura do conjunto coeso

| Parte | Arquivo | Conteudo | Dimensoes / Camadas que instancia |
|-------|---------|----------|-----------------------------------|
| 01 | `parts/01-fundamentos-e-montagem-de-contexto.md` | Montagem do contexto da requisicao (ordem estavel/dinamico), compressao de contexto (sumarizacao vs poda, estimativa de tokens, sumarizacao hierarquica ancorada para conversas longas) | Identity, Context |
| 02 | `parts/02-loop-orquestracao-e-saida.md` | Loop agentico (tool spec, despacho, registry, tratamento de erro, condicoes de parada, recursion limit, paralelo vs sequencial); escada de complexidade agentica (nivel minimo que resolve, escalada human-gated); orquestracao multi-agente + arquetipos de grafo (router/intent-dispatch, estado tipado compartilhado, subgrafos, interrupt HITL, checkpointing, fronteira com trabalho duravel); streaming; saida estruturada e validacao de schema | Skills, Protocols, Communication + T.1 Loop |
| 03 | `parts/03-confiabilidade-e-economia.md` | Retries com backoff exponencial + jitter; fallbacks multi-provedor (429 vs 500); idempotencia em escritas; caching (prompt, semantic, tool, TTL); rate limiting e orcamento de custo; right-sizing de modelo por no (o harness fornece o raciocinio; modelo escolhido por escrita/processamento/tool-calling, nao reasoning; tiering no grafo) | Control + T.4 Failure, T.5 Cost |
| 04 | `parts/04-guardrails-e-defesa-em-profundidade.md` | Guardrails de entrada (deterministico vs nao-deterministico, camadas); guardrails de saida + HITL; escopo e permissao de ferramentas (least privilege); defesa em profundidade contra prompt injection | Permission + T.0 Human Oversight, T.2 Trust, T.9 Security |
| 05 | `parts/05-memoria-llmops-e-crosswalk.md` | Memoria (procedural, episodica, semantica; hot path vs scheduled); checkpointers; LLMOps (traces/spans, avaliacoes, golden sets, metricas, CI/CD, canario); **crosswalk** protocolo x 9 Dimensions x Camadas Transversais | Memory, Observability + T.3, T.6, T.8 |

---

## 5. Como e consumido (por agente)

Espelha `harness-9-dimensions` §9.

### 5.1 Por `architecture-vision-writer` (desenho pre-briefing)
Le este protocolo integralmente (conjunto coeso — segue `parts[]`). No Portal P6 (Fisiologia) da metodologia `architecture-vision-narrative`, usa estas praticas para descrever, no nivel de papel ubiquo e por agente, o loop agentico, os guardrails em camadas, a confiabilidade (retry/fallback/idempotencia), o caching, a memoria e o pipeline de eval. Nunca crava produto — o corpo do substrato narra a pratica; a stack citada pelo operador vai para o anexo `_stack-signals.md`.

### 5.2 Por `briefing-harness` (enrich no briefing)
Le este protocolo integralmente. Consulta Context7 para os nomes atuais da stack decidida. Instancia as praticas por agente em `core/harness/agents/{agent-id}/_harness.md`, alinhadas as 9 dimensoes.

### 5.3 Por `lens-21-harness` e camada de implementacao
`lens-21-harness` refina o harness na modelagem com estas praticas. `impl-executor`, `impl-eval-executor` e `impl-reviewer` verificam que a implementacao materializa as praticas canonizadas (guardrails presentes, recursion limit, idempotencia de escrita, HITL nos pontos declarados, spans de observabilidade) — divergencia = finding `harness_fidelity_gap`.

---

## 6. Edges materializados

- **`derived_from`** — cada parte -> este indice (5 edges).
- **`sibling_of`** — cada parte <-> cada outra parte do mesmo split.
- **`cohesive_sets[cs-harness-production-protocol]`** — entrada no indice de conjuntos coesos.
- **`consults_canonical`** (declarado pelos consumidores) — `architecture-vision-writer` / `briefing-harness` / `lens-21-harness` -> esta skill (`consultation_kind: protocol_skill`).

Re-fragmentacao futura (adicionar parte) exige atualizar `must_read_together_with[]` em TODAS as parts + neste indice + tabela §4.

---

## 7. Referencias cruzadas

- **Skill companheira (taxonomia das 9 dimensoes):** `skills/harness-9-dimensions/SKILL.md`.
- **Skill companheira (14 planes externos):** `skills/harness-integration-planes/SKILL.md`.
- **Protocolo irmao (producao dos planes):** `skills/system-planes-production-protocol/SKILL.md`.
- **Skill companheira (EDD — referenciada em eval, nao duplicada):** `skills/agent-evaluation-protocol/SKILL.md`.
- **Metodologia consumidora primaria:** `skills/architecture-vision-narrative/SKILL.md`.
- **Agentes consumidores:** `agents/briefing/architecture-vision-writer.md`, `agents/briefing/briefing-harness.md`, `agents/modeling/wave-6/lens-21-harness.md`, `agents/implementing/impl-executor.md`, `agents/implementing/impl-eval-executor.md`, `agents/implementing/impl-reviewer.md`.
- **Doutrina MCP/Context7:** `_core/ARCHITECTURAL_PLAYBOOK/secoes/secao-09-mcps-fallbacks.md` §9.
