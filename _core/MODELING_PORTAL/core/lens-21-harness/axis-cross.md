---
type: lens_portal_axis_cross
substrate_status: monolith
lens_number: 21
lens_slug: "harness"
lens_name: "Modelagem de Harness Engineering (AI/Agentic)"
wave: 6
portal_version: "1.4.0"
last_updated_at: "2026-07-16"
plugin_introduced_at: "1.13.0"
plugin_compatible_since: "1.13.0"
v1_21_0_additions: ["9_harness_dimensions_complete", "eval_driven_development_canonical"]
v1_32_0_additions: ["reasoning_control_cot_axis", "transversal_layers_coverage_axis"]
v1_52_0_additions: ["agentic_complexity_tier_axis", "model_tiering_right_sizing_axis", "intent_routing_posture_axis", "agent_graph_state_management_axis", "subgraph_encapsulation_axis"]
---

# Portal Axis-Cross — Lente 21: Modelagem de Harness Engineering

**Companheiro:** `_core/MODELING_PORTAL/core/lens-21-harness/taxonomy.md`.

## Filosofia

Eixos canonicos em `_core/DECISION_AXES_BY_LENS.md` (secao Lente 21). Arquetipos representam combinacoes coerentes. Decisoes sobre **Postura LLM + Fundamentacao + Agentes + Provedor + Evals + MCP + Contexto+Memoria + Orquestracao + System Prompt + RAG + Tool Use** produzem invariantes que esta lente cataloga.

## Eixos de decisao (cross-reference)

| Eixo | Opcoes principais | Nota |
|------|-------------------|------|
| **Postura LLM** | sem LLM / auxiliar UI / pipeline / agente / orquestrador Master Agent / pipeline de processamento / orquestrador (Master Agent) | |
| **Communication posture (v1.21.0+, fecha 9 dimensoes — Communication)** | none / clarification_only / full_handoff_escalation / multi_agent_messaging | declara como agente clarifica ambiguidade, escala para humano, coordena com outros agentes, reporta progresso, adapta tom, recusa+explica e confirma instrucoes importantes. |
| **Permission model (v1.21.0+, fecha 9 dimensoes — Permission)** | sandboxing_only / hitl_gates / capability_scoping / full_least_privilege_with_audit | declara nivel de protecao de blast radius: sandboxing minimo, gates HITL para acoes irreversiveis, scoping por contexto/tenant, ou suite completa com least privilege + audit trail. |
| **Control limits (v1.21.0+, fecha 9 dimensoes — Control)** | none / timeout_only / recursion_plus_cost / full_circuit_breakers_with_killswitch | declara limites operacionais: recursion bounds, cost ceilings, timeout, rate limiting, concurrency limits, backpressure, graceful degradation paths. |
| **Observability depth (v1.21.0+, fecha 9 dimensoes — Observability)** | logs_only / structured_traces / plus_drift_detection / full_with_cost_attribution_and_alerting | declara profundidade da observabilidade: logs simples, traces OTel GenAI Semantic Conventions, drift detection automatica, suite completa com cost attribution + SLO alerting + replay-fidelity. |
| **Evaluation dimensions (v1.21.0+, EDD canonico)** | none / output_only / trajectory_plus_output / all_four_dimensions | declara quais das 4 dimensoes canonicas (Trajectory + Tool-Call + Final Output + Operational) sao avaliadas. Sub-conjuntos validos: only output (gabarito deterministico), trajectory+output, ou completo. Bloqueia merge em CI se regression > threshold. |
| **Judge strategy (v1.21.0+, EDD)** | none / single_judge / multi_judge_majority / calibrated_against_humans | declara modo de julgamento LLM-as-a-Judge. Multi-judge N=3 familias distintas e o sweet spot canonico para mitigar Position Bias + Self-Preference Bias + Verbosity Bias. Calibrated_against_humans inclui calibration set periodico contra anotacao humana. |
| **Golden dataset governance (v1.21.0+, EDD)** | none / versioned_files / full_lifecycle_with_rbac | declara nivel de governanca dos golden datasets. RBAC distingue eval_owner (autoridade final), eval_contributor (sugere via review), eval_consumer (le). Lifecycle inclui curation, versioning, deprecation, migration, sunset. |
| **Online evaluation posture (v1.21.0+, EDD)** | none / sampling_only / shadow / canary / shadow_plus_canary | declara nivel de avaliacao em producao. Shadow = variante nova roda silenciosamente em paralelo. Canary = exposicao crescente (1% -> 5% -> 25% -> 100%) com aborto automatico em regression. Sampling estratificado (1-5% para evaluators caros, 100% para baratos). |
| **Enrichment loop (v1.21.0+, EDD)** | none / manual_promotion / semi_automatic / fully_automated_with_human_gate | declara como traces interessantes de producao viram exemplos novos no golden dataset offline. Manual = eval_owner aprova um por um. Semi-automatic = orquestrador propoe, humano aprova. Fully automated = pipeline propoe + eval_owner aprova em batch. |
| **Estrategia fundamentacao** | prompt-only / RAG / fine-tuning / RAG+FT / tool use sem RAG / agente memoria+RAG+tool use | |
| **Modelo agentes** | single agent / multiagent colaborativo / hierarquico Master / mediacao schema-driven / enxame | |
| **Postura provedor** | lock-in / abstracao adapter / self-hosted / hibrido / lock-in deliberado / modelo aberto self-hosted | |
| **Estrategia evals** | sem evals / manuais ad hoc / automatizados CI / continuos producao / + ground truth dataset | |
| **Postura MCP** | sem MCP / consumer / server / ambos | |
| **Contexto e memoria** | sem memoria / curto prazo apenas / curto + longo via vector / estruturada via banco / hibrida fatos+contexto | |
| **Orquestracao agentes** | sincrono / workflow duravel / event-driven / Saga compensacao cross-domain / Saga com compensacao | |
| **System prompt artefato** | hard-coded / arquivo versionado / + testes contra evals / + revisao+rollout+ownership | |
| **RAG** | nao / RAG simples / + hybrid search + re-ranking / + query rewriting + HyDE + multi-query / simples | |
| **Tool use** | nao / basicas / + schema validation + sandbox + observabilidade / + caps iteracao+custo | |
| **Estrategia de contexto e memoria** | sem memoria / curto prazo / + longo via vector / estruturada via banco / hibrida | |

## Eixos novos v1.13.0+

| Eixo | Opcoes |
|------|--------|
| **LLM provider primary (v1.13.0+)** | nao / OpenAI GPT-4o+o1+o3 / Anthropic Claude 3.5 Sonnet+Opus / Google Gemini 1.5+2.0 / Cohere Command R+ / Mistral Large / Meta Llama 3.x / xAI Grok / DeepSeek / Together AI / Groq / Fireworks AI / Replicate / Hugging Face Inference |
| **LLM gateway abstraction (v1.13.0+)** | nao / LiteLLM unified API 100+ providers / OpenRouter multi-provider proxy / Portkey production AI gateway / Azure OpenAI Service enterprise / AWS Bedrock multi-provider managed / GCP Vertex AI / Helicone observability proxy / Cloudflare Workers AI edge inference |
| **Self-hosted LLM deployment (v1.13.0+)** | nao / vLLM high-throughput / TGI Text Generation Inference Hugging Face / Ollama local / LM Studio desktop / SGLang structured outputs efficient / ExLlama+ExLlamaV2 quantized / llama.cpp C++ / MLX Apple Silicon optimization / TensorRT-LLM NVIDIA-optimized |
| **Eval framework (v1.13.0+)** | nao / LangSmith LangChain tracing+evals integrated / Langfuse open source LLM observability+evals / Ragas RAG evaluation / DeepEval Pytest-style / Promptfoo prompt eval+red-teaming / OpenAI Evals native / Inspect AI Anthropic+UK AISI safety / Confident AI production / TruLens / Galileo / Arize Phoenix / MLflow Tracing |
| **Eval datasets used (v1.13.0+)** | nao / MMLU Multitask Language Understanding / HellaSwag commonsense / TruthfulQA truthfulness / HumanEval code / MBPP Microsoft code / GSM8K math / BigBench / HELM Stanford holistic / SWE-bench software engineering / GAIA general AI assistants / MATH / DROP reading comprehension |
| **Benchmark leaderboards (v1.13.0+)** | nao / LMSYS Chatbot Arena human-rated / MT-Bench multi-turn / AlpacaEval / Berkeley Function-Calling Leaderboard tool use / WildBench real-world / OpenLLM Leaderboard Hugging Face |
| **Chunking strategy primary (v1.13.0+)** | nao / Fixed-size N tokens / Semantic meaning boundaries / Recursive LangChain RecursiveCharacterTextSplitter / Document-level / Sentence-level / Sliding window overlapping / Hierarchical parent+children / Late chunking Jina AI |
| **Embedding model (v1.13.0+)** | nao / OpenAI text-embedding-3-large 3072d / text-embedding-3-small 1536d / ada-002 legacy / Cohere embed-v3 multilingual / BGE Beijing Academy / Sentence Transformers BERT / Voyage AI voyage-2+voyage-3 / JinaAI late chunking support / Nomic Embed open source / Stella multi-task / E5 Microsoft |
| **Embedding model versioning (v1.13.0+)** | nao / opt-in / sistemic + reindexacao planejada |
| **Vector store (v1.13.0+)** | nao / Pinecone managed serverless / Weaviate open source+managed / Qdrant open source Rust / Chroma open source simple / Milvus open source / Vespa Yahoo / pgvector Postgres / LanceDB embedded / Marqo open source / Vald CNCF distributed |
| **Hybrid search adoption (v1.13.0+)** | nao / vector only / BM25 + vector with RRF Reciprocal Rank Fusion / Convex combination |
| **Re-ranking (v1.13.0+)** | nao / Cohere Rerank production-quality / Cross-encoder models bi+cross pipeline / ColBERT late interaction / Voyage Rerank / MS MARCO Cross-Encoder |
| **Query rewriting (v1.13.0+)** | nao / HyDE Hypothetical Document Embeddings Gao / Multi-query expansion / Step-back prompting / Query decomposition / Sub-query |
| **Tool calling standard (v1.13.0+)** | nao / OpenAI Function Calling first mover / Anthropic Tool Use Claude / Gemini Function Calling / structured outputs JSON mode + JSON Schema |
| **MCP (Model Context Protocol) adoption (v1.13.0+)** | nao / Consumer LLM-side / Server tool+resource providers / Both |
| **MCP primitives used (v1.13.0+)** | nenhum / Resources / + Tools / + Prompts (all 3) |
| **Agent framework (v1.13.0+)** | nao / LangChain Python+JS foundational / LangGraph stateful workflows / LlamaIndex data framework+agents / AutoGen Microsoft multi-agent / CrewAI crew orchestration / OpenAI Assistants API hosted / Pydantic AI type-safe / DSPy Stanford programmatic prompts / Haystack deepset RAG+agents / Semantic Kernel Microsoft .NET |
| **Memory framework (v1.13.0+)** | nao / Mem0 self-improving / LangChain Memory / LlamaIndex Memory / Letta formerly MemGPT OS-style / Zep long-term service |
| **Memory variants used (v1.13.0+)** | nenhum / STM Short-Term conversation / + LTM Long-Term persistent / + Episodic event sequences / + Semantic facts / + Working task-specific / + Procedural skills |
| **Prompt management (v1.13.0+)** | nao / LangSmith tracing+evals+prompt hub / Langfuse open source / PromptLayer versioning / Helicone observability / Pezzo OS LLM ops / Mirascope Python |
| **Prompt versioning (v1.13.0+)** | nao / semver per prompt / + audit trail / + A/B testing |
| **System prompt layers (v1.13.0+)** | single / system+agent / + dynamic context injections / + user input with precedence order |
| **Guardrails framework (v1.13.0+)** | nao / NeMo Guardrails NVIDIA open source / Guardrails AI Python validation / Llama Guard Meta safety classifier / Constitutional AI Anthropic self-revision / Lakera Guard production / Protect AI commercial |
| **Red-teaming tools (v1.13.0+)** | nao / PyRIT Microsoft Python Risk Identification Toolkit / Garak NVIDIA LLM vulnerability scanner / Promptfoo redteam / Adversarial Robustness Toolbox IBM / AutoRedTeam frameworks |
| **Fine-tuning approach (v1.13.0+)** | nao / OpenAI Fine-tuning GPT-4+GPT-4o+GPT-3.5 / Anthropic Custom Training Claude limited / LoRA Hu et al 2021 / QLoRA Quantized / PEFT Parameter-Efficient / Hugging Face TRL Transformers RL / Unsloth fast / Axolotl open source |
| **RLHF/RLAIF/DPO (v1.13.0+)** | nao / PPO Proximal Policy Optimization OpenAI / DPO Direct Preference Optimization Rafailov et al / RLAIF RL from AI Feedback / Constitutional AI CAI Anthropic / KTO Kahneman-Tversky Optimization |
| **Eval categories (v1.13.0+)** | offline only / + online production / + reference-based vs ground truth / + reference-free LLM-as-judge / + adversarial red-team / + behavioral capability / + bias-fairness / + safety |
| **RAG metrics tracked (v1.13.0+)** | nao / Recall@k / + Precision@k / + MRR Mean Reciprocal Rank / + NDCG Normalized Discounted Cumulative Gain / + Groundedness / + Citation Accuracy / + Answer Relevance / + Context Relevance |
| **Agent metrics tracked (v1.13.0+)** | nao / Task success rate / + Tool selection accuracy / + Argument extraction accuracy / + Loop count + Backtrack count / + Cost per task |
| **Context engineering (v1.13.0+)** | nao / few-shot exemplar selection / + context pruning + context compression / + token budget + latency budget management |
| **Multimodal AI (v1.13.0+)** | nao / VLM Vision Language Models GPT-4 Vision+Claude 3 Sonnet vision+Gemini+LLaVA / + audio Whisper / + video Gemini 1.5 |
| **Computer Use (v1.13.0+)** | nao / Claude Computer Use Anthropic screen control / OpenAI Operator browser agents / Anthropic MCP for computer use |
| **AI observability platform (cross lens-17) (v1.13.0+)** | nao / LangSmith / Langfuse / Phoenix Arize / Helicone / Pezzo / PromptLayer / W&B Prompts / OpenLLMetry Traceloop / TruLens / Galileo / Arize AI / WhyLabs / Aporia |
| **Token observability sistemic (v1.13.0+)** | nao / opt-in / sistemic em production |
| **Cost per outcome tracking (v1.13.0+)** | nao / per conversation / + per successful outcome / + per tenant / + per feature |
| **Hallucination rate measurement (v1.13.0+)** | nao / opt-in vs ground truth / sistemic com evals |
| **Model drift detection (v1.13.0+)** | nao / opt-in / sistemic |
| **Tool tracing (v1.13.0+)** | nao / opt-in / sistemic (invocation + arguments + results + chain reconstruction) |
| **Eval gates in CI (v1.13.0+)** | nao / regression / + toxicity / + cost / + latency |
| **Prompt injection defense (cross lens-16) (v1.13.0+)** | nao / opt-in / sistemic (input filtering + output verification + privilege separation + sandbox) |
| **AI safety policy (cross lens-16, lens-20) (v1.13.0+)** | nao / opt-in / sistemic + documented + audit trail |
| **Sandbox isolation for tool use (cross lens-16) (v1.13.0+)** | nao / opt-in / sistemic (process / container / VM-level) |
| **AI cost caps automaticos (cross lens-19) (v1.13.0+)** | nao / per request / + per session / + per user / + global circuit breakers |
| **Retry/backoff strategy LLM calls (v1.13.0+)** | nao / opt-in / sistemic (exponential backoff + jitter + max retries) |
| **Streaming responses (v1.13.0+)** | nao / SSE Server-Sent Events / + chunked tool calls / + websockets bidirectional |
| **JSON Mode/Structured Outputs (v1.13.0+)** | nao / opt-in / sistemic (JSON Schema validation + retry on invalid) |
| **Context window management (v1.13.0+)** | nao / max tokens hard cap / + summarization fallback / + sliding window / + map-reduce for long docs |
| **Reasoning control / COT (v1.32.0+)** | hierarquia canonica de preferencia (reasoning nativo e SEMPRE o ultimo recurso) — `cot_explicit_native_off` (DEFAULT forte: Chain-of-Thought explicito construido no harness, passos de raciocinio nomeados e observaveis, reasoning nativo do modelo DESLIGADO — controle granular anti-caixa-preta; cada passo vira ponto de controle) / `direct_no_cot_native_off` (tarefa simples: execucao direta sem CoT elaborado, reasoning nativo AINDA OFF — a ausencia de CoT nao liga o thinking nativo) / `native_reasoning_on` (EXCECAO rara: reasoning nativo ligado so quando extremamente necessario, com `reasoning_native_rationale` OBRIGATORIO). Mecanismo AVISAR (recomendacao forte) por default; PAUSAR (human-gate) quando `native_reasoning_on` sem rationale em produto que exige auditabilidade/determinismo/compliance. Ancora Determinism Boundary + Identity + Observability 9.6 + Loop Engineering |
| **Transversal layers coverage (v1.32.0+)** | checklist obrigatorio das 10 Camadas Transversais (Loop / System Planes / Security / Trust & Provenance / Determinism Boundary / Failure & Resilience / Cost / Evaluation & QA / Governance / Evolution) — cada uma modeled (instanciada) / anchored (na lente-lar L13/systemplanes+L22/L16/L28/L10/L22-14-12/L19/agent-evaluation-protocol+L08-17/L20/L18-25) / not_applicable (com justificativa). Silenciar sem justificativa = finding transversal_layer_gap. Ver skill harness-9-dimensions §6.5 + Portal taxonomy#camadas-transversais |

**Atualizacao (v1.35.0+):** este axis-cross e a FONTE da verdade dos eixos; o DAG (`_core/DECISION_AXES_BY_LENS.md`) e DERIVADO dele via `/derive-dag` (nunca editado a mao). Editar um eixo/opcao/nota AQUI e rodar `/derive-dag rebuild`. Ver `_core/DAG_DERIVATION_CONTRACT.md` + `_core/PROTOCOLO_SINCRONIA_BIDIRECIONAL_PORTAL_DAG.md` (protocolo de derivacao).

## Eixos novos v1.52.0+

**Escada de complexidade agentica + right-sizing de modelo + primitivos de grafo.** A visao de produto ja chega com uma descricao ampla de harness (o operador narra agentes na propria visao). Estes eixos deixam o designer encaixar a demanda no nivel MINIMO de complexidade que a resolve (nem toda demanda e agente), dimensionar o modelo por no (o harness fornece o raciocinio; do modelo se quer escrita/processamento/tool-calling, nao conhecimento), e — quando a orquestracao multi-agente e mesmo necessaria — escolher entre os arquetipos de grafo como POSSIBILIDADES a servico da demanda, nunca template. Complementam os eixos "Modelo agentes" e "Postura LLM" (que descrevem O QUE e o agente): estes descrevem QUANTA complexidade e QUAL modelo por no. Termos capability-level; a lib de orquestracao concreta e congelada no Stack Gate + resolvida via Context7.

| Eixo | Opcoes | Nota |
|------|--------|------|
| **Agentic complexity tier (v1.52.0+)** | chamada LLM simples / chamada LLM com saida estruturada / agente unico com tools / agente com estado-memoria / orquestracao multi-agente | a escada de complexidade — encaixar a demanda no nivel MINIMO que resolve; cada degrau acima adiciona custo/latencia/superficie de falha; escalada de degrau e decisao human-gated (P1); orquestracao desnecessaria e anti-padrao. Distingue framework de construcao de agente (micro: tool-calling, montagem) de framework de orquestracao (macro: grafo, estado, handoffs) |
| **Model tiering / right-sizing (v1.52.0+)** | modelo unico / tiered por no conforme capacidade exigida / roteamento dinamico por custo-capacidade | o harness fornece o raciocinio via CoT explicito, entao o modelo NAO e escolhido por reasoning nem por conhecimento — e escolhido pela capacidade que o no exige (escrever bem, processar, chamar ferramenta); nos sem tool-calling admitem tier ainda mais barato; liga com Lente 19 (custo). Mentalidade de profissional de produto: margem + entrega bem desenhada |
| **Intent routing posture (v1.52.0+)** | none / static dispatch / router-agent detecta intent e despacha a especialistas / hierarchical routers | quando multi-agente: como o controle chega ao agente certo — um coordenador detecta a intencao e despacha a sub-agentes especialistas (cada um com fluxo + toolset proprios), ou roteadores em hierarquia. Uma possibilidade entre varias, ditada pela demanda |
| **Agent graph state management (v1.52.0+)** | stateless per-call / shared typed state / state channels com reducers / checkpointed resumable | como o estado atravessa o grafo de agentes — sem estado, estado tipado compartilhado, canais de estado com reducers/merge disciplinado, ou estado com checkpoint resumivel (liga com a fronteira de trabalho duravel: o grafo owna a logica de agente, o engine duravel owna persistencia/retries) |
| **Subgraph encapsulation (v1.52.0+)** | monolithic graph / subgraph por especialista com contrato de entrada-saida | quando um especialista e complexo o bastante para ser seu proprio grafo — encapsular como subgrafo com contrato de entrada/saida claro em vez de inflar o grafo mestre |

## Arquetipos canonicos

### Arquetipo A — Prompt-Only LLM Auxiliary UI

**Combinacao:**
- Postura LLM: auxiliar de UI
- Fundamentacao: prompt-only
- Modelo agentes: nao (single LLM call)
- Provedor: lock-in deliberado (OpenAI GPT-4o)
- Evals: manuais ad hoc
- MCP: sem
- Memoria: sem
- System prompt: arquivo versionado
- RAG: nao
- Tool use: nao
- LLM provider: OpenAI GPT-4o
- Eval framework: opt-in Promptfoo
- AI observability: opt-in Langfuse

**Quando aplica:**
- Features pontuais (autocomplete, summarization, translate)
- LLM como UX enhancer
- Single-shot calls

**Tradeoffs:**
- Simplicity maxima.
- Limited capability.
- Cost minimal.

---

### Arquetipo B — RAG Mainstream Chatbot

**Combinacao:**
- Postura LLM: pipeline de processamento
- Fundamentacao: RAG
- Modelo agentes: single agent
- Provedor: abstracao com adapter (LiteLLM)
- Evals: automatizados em CI
- MCP: nao
- Memoria: curto prazo apenas
- System prompt: artefato com testes contra evals
- RAG: hybrid search e re-ranking
- Tool use: basicas
- LLM provider: Anthropic Claude 3.5 Sonnet OR OpenAI GPT-4o
- LLM gateway: LiteLLM
- Eval framework: LangSmith OR Langfuse + Ragas RAG-specific
- Eval datasets: MMLU + custom
- Chunking: Recursive baseline
- Embedding: OpenAI text-embedding-3-large
- Vector store: Pinecone OR pgvector
- Hybrid search: BM25 + vector RRF
- Re-ranking: Cohere Rerank
- Query rewriting: opt-in HyDE
- Tool calling: OpenAI Function Calling
- Agent framework: LangChain
- Memory framework: LangChain Memory STM
- Prompt management: LangSmith
- Guardrails: NeMo Guardrails baseline
- RAG metrics: Recall@k + Precision@k + Groundedness + Answer Relevance
- Token observability: sistemic
- Cost per outcome: per conversation

**Quando aplica:**
- B2B SaaS com chatbot help
- Internal knowledge assistants
- RAG-heavy products

**Tradeoffs:**
- Stack mainstream moderno.
- RAG quality dependente de content (cross lens-29).
- Cost moderado.

---

### Arquetipo C — Multi-Agent System AutoGen/CrewAI

**Combinacao:**
- Postura LLM: agente
- Fundamentacao: agente com memoria + RAG + tool use
- Modelo agentes: multiagent colaborativo OR hierarquico com Master
- Provedor: hibrido (modelos diferentes por tarefa)
- Evals: continuos em producao + ground truth dataset
- MCP: server (expose tools to other agents)
- Memoria: hibrida (estruturada para fatos + semantica para contexto)
- Orquestracao: workflow duravel (Temporal + LangGraph)
- System prompt: + revisao por pares + rollout gradual + ownership
- RAG: + query rewriting + HyDE + multi-query
- Tool use: + caps de iteracao e custo
- LLM provider: hibrido (Anthropic Claude reasoning + OpenAI GPT-4o tools + Llama 3 self-hosted)
- LLM gateway: LiteLLM sistemic
- Agent framework: AutoGen Microsoft OR CrewAI OR LangGraph
- Memory framework: Mem0 OR Letta
- Memory variants: STM + LTM + Episodic + Working
- MCP primitives: Resources + Tools + Prompts (all 3)
- Prompt management: LangSmith + PromptLayer
- Guardrails: NeMo Guardrails + Guardrails AI dual
- Red-teaming: PyRIT + Garak em CI
- Agent metrics: Task success + Tool selection + Argument extraction + Loop count + Cost per task
- Eval categories: + adversarial + behavioral + safety
- AI observability: LangSmith + Langfuse + Phoenix Arize multi-stack

**Quando aplica:**
- AI-Native products multi-agent
- Agent platforms
- Complex workflows com specialized agents

**Tradeoffs:**
- Capability maxima.
- Operational complexity.
- Cost runaway risk (mitigated com caps).

---

### Arquetipo D — Hybrid Self-Hosted + Commercial

**Combinacao:**
- Postura LLM: pipeline ou agente
- Provedor: hibrido com self-hosted + commercial
- Self-hosted: vLLM + Llama 3.3 70B + Mistral Large
- Commercial: OpenAI GPT-4o + Anthropic Claude Opus para reasoning critico
- Privacy-sensitive: self-hosted only
- LLM gateway: LiteLLM sistemic + adapter
- Fine-tuning: LoRA + QLoRA em domain-specific
- Eval framework: Langfuse open source self-hosted
- AI observability: OpenLLMetry Traceloop OTel-based (vendor-neutral)
- Vector store: Qdrant OR Weaviate self-hosted
- Guardrails: Guardrails AI + Llama Guard self-hosted

**Quando aplica:**
- Privacy/Compliance heavy (healthcare, banking, gov)
- Cost optimization at scale
- Vendor risk mitigation
- Open source mandate

**Tradeoffs:**
- Privacy maintained.
- Operational burden self-hosted.
- Quality tradeoff (self-hosted vs commercial).

---

### Arquetipo E — Production-Grade Evals SRE-Driven

**Combinacao:**
- Evals: continuos em producao + ground truth dataset mantido
- Eval framework: LangSmith + Ragas + DeepEval + Inspect AI multi-stack
- Eval gates em CI: regression + toxicity + cost + latency completo
- Eval categories: offline + online + reference-based + reference-free + adversarial + behavioral + bias-fairness + safety completo
- Red-teaming: PyRIT + Garak sistemic em CI
- RAG metrics: completo (Recall+Precision+MRR+NDCG+Groundedness+Citation+Answer Relevance+Context Relevance)
- Agent metrics: completo
- Hallucination rate: sistemic vs ground truth
- Model drift detection: sistemic
- SLI/SLO: AI quality SLOs (cross lens-17)

**Quando aplica:**
- Production AI critical (medical advice, financial, legal)
- Compliance heavy AI
- High-stakes deployments

**Tradeoffs:**
- Quality assurance maxima.
- Investment significativo em harness.
- Slower deployment cycle.

---

### Arquetipo F — Computer Use Agentic Anthropic

**Combinacao:**
- Postura LLM: agente
- Computer Use: Claude Computer Use Anthropic + OpenAI Operator
- Tool use: + caps iteracao + custo + sandbox sistemic
- Agent framework: Anthropic-native OR Pydantic AI
- Memory: STM + Working memory
- Guardrails: NeMo Guardrails + Lakera Guard production
- Sandbox: VM-level isolation
- Red-teaming: sistemic em CI
- Cost tracking: per task + per outcome
- AI observability: LangSmith + Langfuse

**Quando aplica:**
- Browser automation agents
- Desktop automation
- RPA replacement com AI

**Tradeoffs:**
- Computer Use capability nova.
- Security risk mandatory mitigation.
- Cost per task significativo.

---

### Arquetipo G — Multimodal Vision+Audio+Video

**Combinacao:**
- Multimodal: VLM + audio Whisper + video Gemini 1.5
- LLM providers: Gemini 1.5 Pro multimodal native + Claude 3 Sonnet vision + GPT-4 Vision
- Tool use: + structured outputs JSON mode
- RAG: + multimodal embeddings
- Vector store: multimodal-capable (Weaviate / Pinecone)
- Eval framework: Ragas + DeepEval multimodal evals

**Quando aplica:**
- Vision-heavy products (medical imaging, design review)
- Audio products (voice agents, transcription)
- Video analysis

**Tradeoffs:**
- Multimodal capability.
- Cost significativo (multimodal calls).
- Storage requirements multimodal.

---

## Anti-padroes cruzados

### Provider mismatch

- **Single LLM provider sem failover.** Outage = product down.
- **Lock-in sem abstraction.** Vendor pricing risk.

### Eval mismatch

- **Sem evals em CI.** Quality drift.
- **Apenas offline evals.** Production gaps.
- **Reference-free apenas (LLM-as-judge bias).**

### System Prompt mismatch

- **Hard-coded em codigo.** No reviews + no versioning.
- **Sem precedencia explicita entre camadas.** Confusion.
- **Sem defense contra prompt injection.** Security risk.

### RAG mismatch

- **RAG simples top-k em production.** Recall pobre.
- **Sem re-ranking em retrieval-critical.** Quality drop.
- **Embedding upgrade sem re-embed plan.** Old vectors broken.
- **Sem groundedness measurement.** Hallucination risk.

### Tool Use mismatch

- **Tool sem schema validation.** Garbage.
- **Sem sandbox em untrusted actions.** Security risk.
- **Sem caps em agents.** Cost runaway.

### Memory mismatch

- **PII em LTM sem privacy policy.** GDPR violation.
- **Memory sem compactacao.** Storage explosion.

### Guardrails mismatch

- **Sem guardrails em production AI.** Safety + reputational risk.
- **Guardrails apenas em input.** Output unsafe possivel.

### Fine-tuning mismatch

- **Full fine-tuning quando LoRA serve.** Cost.
- **Fine-tuning sem eval before/after.** No measure.

### Red-Teaming mismatch

- **Sem red-team em production AI.** Adversarial unprepared.

### Context Engineering mismatch

- **Sem token budget.** Cost runaway.
- **Sem context compression em long contexts.** Latency + cost.

---

## Heuristicas de calibracao

### Provider

- **LiteLLM multi-provider abstraction.**
- **Anthropic para reasoning + tool use.**

### Eval

- **LangSmith / Langfuse em production.**
- **Eval gates em CI.**

### RAG

- **Hybrid search + re-ranking.**
- **Embedding versioning explicit.**

### Tool Use

- **Schema validation + sandbox + caps.**

### Memory

- **STM + LTM hybrid.**

### Guardrails

- **NeMo OR Guardrails AI em production.**

### MCP

- **Consumer baseline em new agents.**

### Context

- **Token budget tracked.**

---

## Regras de combinacao invalida (R1-R22)

### R1 — Single LLM provider sem failover em production
- **Padrao:** `ai_production == true AND llm_providers == 1 AND failover == "nao"`
- **Acao:** PAUSAR. Outage = product down.

### R2 — Sem evals em CI
- **Padrao:** `production == true AND eval_gates_ci == "nao"`
- **Acao:** PAUSAR. Quality drift.

### R3 — System prompt hard-coded
- **Padrao:** `system_prompt == "hardcoded"`
- **Acao:** AVISAR. No reviews + no versioning.

### R4 — RAG simples em production
- **Padrao:** `rag_production == true AND rag_complexity == "simples"`
- **Acao:** AVISAR. Recall pobre.

### R5 — Sem re-ranking em retrieval-critical
- **Padrao:** `retrieval_critical == true AND re_ranking == "nao"`
- **Acao:** AVISAR. Quality drop.

### R6 — Embedding upgrade sem re-embed plan
- **Padrao:** `embedding_upgrade == true AND reembed_strategy == "nao"`
- **Acao:** PAUSAR. Old vectors broken.

### R7 — Tool sem schema validation
- **Padrao:** `tool_use == true AND schema_validation == "nao"`
- **Acao:** PAUSAR. Garbage in.

### R8 — Sem caps em agents
- **Padrao:** `agent_orchestrated == true AND iteration_cost_caps == "nao"`
- **Acao:** PAUSAR. Cost runaway.

### R9 — Sem sandbox em untrusted actions
- **Padrao:** `untrusted_actions == true AND sandbox == "nao"`
- **Acao:** PAUSAR. Security risk.

### R10 — PII em LTM sem privacy policy
- **Padrao:** `ltm_used == true AND pii_in_ltm == true AND privacy_policy == "nao"`
- **Acao:** PAUSAR. GDPR violation.

### R11 — Sem guardrails em production AI
- **Padrao:** `ai_production == true AND guardrails == "nao"`
- **Acao:** PAUSAR. Safety risk.

### R12 — Guardrails apenas em input
- **Padrao:** `guardrails_input == true AND guardrails_output == "nao"`
- **Acao:** AVISAR. Output unsafe possivel.

### R13 — Full fine-tuning quando LoRA serve
- **Padrao:** `fine_tuning == "full" AND domain_adaptation == true`
- **Acao:** AVISAR. Cost.

### R14 — Sem red-team em production AI
- **Padrao:** `ai_production == true AND red_teaming == "nao"`
- **Acao:** AVISAR. Adversarial unprepared.

### R15 — Sem token budget management
- **Padrao:** `ai_production == true AND token_budget == "nao"`
- **Acao:** AVISAR. Cost runaway.

### R16 — Sem cost tracking per outcome
- **Padrao:** `ai_production == true AND cost_tracking == "nao"`
- **Acao:** AVISAR. Cost surprises.

### R17 — Sem hallucination rate measurement
- **Padrao:** `production_user_facing == true AND hallucination_rate == "nao"`
- **Acao:** AVISAR. Quality drift.

### R18 — Sem prompt injection defense
- **Padrao:** `user_input_in_prompt == true AND injection_defense == "nao"`
- **Acao:** PAUSAR. Security vulnerability.

### R19 — Multi-agent sem orchestration explicit
- **Padrao:** `multi_agent == true AND orchestration == "ad_hoc"`
- **Acao:** AVISAR. Coordination chaos.

### R20 — Sem AI observability em production
- **Padrao:** `ai_production == true AND ai_observability == "nao"`
- **Acao:** PAUSAR. Debug impossivel.

### R21 — Reference-free LLM-as-judge sem reference-based
- **Padrao:** `eval_strategy == "reference_free_only"`
- **Acao:** AVISAR. LLM-as-judge bias.

### R22 — MCP server sem MCP consumer testing
- **Padrao:** `mcp_server == true AND mcp_client_tests == "nao"`
- **Acao:** AVISAR. Integration broken.

---

## Eixos v1.21.0+ — Fecham 9 Harness Dimensions + Eval-Driven Development (EDD)

A Lente 21 ganhou em v1.21.0 cobertura integral das **9 Harness Dimensions canonicas** (skill `harness-9-dimensions`) + disciplina canonica de **Eval-Driven Development** (skill `agent-evaluation-protocol`). Quatro eixos novos fecham as dimensoes ausentes (Communication, Permission, Control, Observability) e cinco eixos novos formalizam a disciplina EDD.

> **Nota (v1.35.0+):** os 10 eixos v1.21.0+ (4 que fecham as dimensoes Communication/Permission/Control/Observability + 5 da disciplina EDD) vivem agora na tabela `## Eixos de decisao (cross-reference)` no topo deste arquivo — foram promovidos para la (logo apos `Postura LLM`) na v1.35.0 quando o DAG (`_core/DECISION_AXES_BY_LENS.md`) passou a ser DERIVADO deste Portal (contrato `_core/DAG_DERIVATION_CONTRACT.md`), com a `Dimensao fechada` absorvida no nome do eixo e a explicacao na coluna `Nota`. Esta secao permanece como narrativa doutrinaria (racional das 9 Harness Dimensions + EDD); os eixos NAO sao mais listados aqui como tabela para nao duplicar a fonte.

**Mapa eixo -> dimensao/pilar fechado** (referencia): Communication posture -> Communication; Permission model -> Permission; Control limits -> Control; Observability depth -> Observability; Evaluation dimensions -> 4 dimensoes ortogonais (Trajectory + Tool-Call + Final Output + Operational); Judge strategy -> LLM-as-a-Judge com mitigacoes de vieses; Golden dataset governance -> Lifecycle + RBAC (eval_owner/contributor/consumer); Online evaluation posture -> Avaliacao em producao; Enrichment loop -> Online -> Offline feedback loop.

### Cobertura final da Lente 21 (apos v1.21.0)

Total de **20 eixos** cobertos pela Lente 21 (11 originais v1.13.0 + 4 fechando 9 dimensoes + 5 EDD). Maior densidade da Onda 6 — proporcional a complexidade da disciplina AI agentic.

### Arquetipos v1.21.0+ — Production-Grade EDD

**Arquetipo H — Production-Grade Agentic com EDD canonica:**
- `evaluation_dimensions: all_four_dimensions`
- `judge_strategy: multi_judge_majority` (N=3 familias distintas: Claude + GPT + Gemini)
- `golden_dataset_governance: full_lifecycle_with_rbac`
- `online_evaluation_posture: shadow_plus_canary`
- `enrichment_loop: semi_automatic`
- `observability_depth: full_with_cost_attribution_and_alerting`
- `permission_model: full_least_privilege_with_audit`
- `control_limits: full_circuit_breakers_with_killswitch`

Aplicavel a: B2B SaaS mature, Agentic workflow automation, sistemas com compliance pesado, agentes de alto blast radius.

**Arquetipo I — Lean Startup Agentic (mantem agnosticismo):**
- `evaluation_dimensions: output_only`
- `judge_strategy: single_judge`
- `golden_dataset_governance: versioned_files`
- `online_evaluation_posture: sampling_only`
- `enrichment_loop: manual_promotion`
- `observability_depth: structured_traces`
- `permission_model: hitl_gates`
- `control_limits: recursion_plus_cost`

Aplicavel a: MVPs agentic, validacao de hipotese, primeiros 6-12 meses do produto.

### Anti-padroes v1.21.0+

### R23 — EDD ausente em production agentic
- **Padrao:** `agentic_production == true AND evaluation_dimensions == "none"`
- **Acao:** PAUSAR. Sistema agentic em producao sem EDD e debug as cegas + drift silencioso garantido.

### R24 — Single judge em high-stakes
- **Padrao:** `judge_strategy == "single_judge" AND blast_radius == "high"`
- **Acao:** AVISAR. Self-preference + position + verbosity bias unmitigados.

### R25 — Golden sem governance
- **Padrao:** `golden_dataset_governance == "none" AND golden_size > 100`
- **Acao:** AVISAR. Sem RBAC + audit log, golden apodrece rapidamente e perde credibilidade.

### R26 — Online evaluation sem enrichment loop
- **Padrao:** `online_evaluation_posture != "none" AND enrichment_loop == "none"`
- **Acao:** AVISAR. Traces interessantes em producao nao viram regression cases = ciclo aberto.

### R27 — Observability depth incompativel com judge_strategy
- **Padrao:** `judge_strategy == "calibrated_against_humans" AND observability_depth == "logs_only"`
- **Acao:** PAUSAR. Calibracao contra humanos exige traces completos OTel GenAI Semantic Conventions.

### R28 — Control limits ausentes em agente que invoca tools pagos
- **Padrao:** `tool_use != "none" AND control_limits == "none"`
- **Acao:** PAUSAR. Cost runaway garantido. Cost ceiling + recursion bounds obrigatorios.

### R29 — Permission model insuficiente em multi-tenant
- **Padrao:** `multi_tenant == true AND permission_model in ["sandboxing_only"]`
- **Acao:** PAUSAR. Cross-tenant leak inevitavel sem capability scoping + audit trail.

### R30 — Communication posture insuficiente em sistema com HITL
- **Padrao:** `hitl_required == true AND communication_posture in ["none", "clarification_only"]`
- **Acao:** AVISAR. HITL precisa de handoff_escalation explicito.

### R31 — Reasoning nativo ligado sem rationale em produto auditavel (v1.32.0+)
- **Padrao:** `reasoning_control == "native_reasoning_on" AND reasoning_native_rationale is empty AND (audit_trail_required OR compliance_required OR determinism_required)`
- **Acao:** **PAUSAR** (human-gate). O reasoning nativo e caixa-preta nao-inspecionavel — em produto que exige auditabilidade/determinismo/compliance so e admissivel com justificativa registrada. Operador deve preencher `reasoning_native_rationale` OU trocar para `cot_explicit_native_off`/`direct_no_cot_native_off`.
- **Nota:** fora de produto auditavel, `native_reasoning_on` sem rationale gera apenas AVISAR (recomendacao forte de CoT-first), nao PAUSAR.

---

## Referencias cruzadas

- **Taxonomy:** `_core/MODELING_PORTAL/core/lens-21-harness/taxonomy.md`
- **Eixos canonicos:** `_core/DECISION_AXES_BY_LENS.md` (secao Lente 21)
- **Refinamentos por plataforma (v1.14+):** `_core/MODELING_PORTAL/platforms/{plataforma}/lens-21/`
- **Agente da lente:** `agents/modeling/wave-6/lens-21-harness.md`

## Historico

| Versao | Data | Mudancas |
|--------|------|----------|
| 1.0.0 | 2026-05-27 | Versao inicial (template generico). |
| 1.1.0 | 2026-05-28 | Materializacao completa (axis-cross 24kB+). Termos taxonomicos canonicos em ingles. 7 arquetipos (A=Prompt-Only LLM Auxiliary UI, B=RAG Mainstream Chatbot, C=Multi-Agent System AutoGen/CrewAI, D=Hybrid Self-Hosted + Commercial, E=Production-Grade Evals SRE-Driven, F=Computer Use Agentic Anthropic, G=Multimodal Vision+Audio+Video). 10 categorias anti-padroes cruzados. 8 categorias heuristicas. 22 regras invalidas R1-R22. |
| 1.2.0 | 2026-06-02 | v1.21.0 — fechamento das 9 Harness Dimensions (Communication, Permission, Control, Observability) via 4 eixos novos + formalizacao da disciplina Eval-Driven Development (EDD) canonica via 5 eixos novos (evaluation_dimensions, judge_strategy, golden_dataset_governance, online_evaluation_posture, enrichment_loop). 2 arquetipos novos (H=Production-Grade EDD, I=Lean Startup Agentic). 8 regras invalidas novas R23-R30. Consumo obrigatorio de `core/harness/` quando canonizado via `/canonize`. Cross-reference com skill protocolar `harness-9-dimensions` + `agent-evaluation-protocol`. |
| 1.3.0 | 2026-07-03 | v1.32.0 — 2 eixos novos: `reasoning_control` (COT-first, hierarquia estrita de 3 niveis `cot_explicit_native_off` > `direct_no_cot_native_off` > `native_reasoning_on` com rationale obrigatorio — reasoning nativo e o ultimo recurso; ancorado em Determinism Boundary + Identity + Observability 9.6 + Loop Engineering) + `transversal_layers_coverage` (checklist de blindagem das 10 Camadas Transversais da fisiologia do harness, cada uma modeled/anchored/not_applicable). Nova regra invalida **R31** (native_reasoning_on sem rationale em produto auditavel -> PAUSAR). Sincronizado com `harness-9-dimensions` §6.5 + `DECISION_AXES_BY_LENS.md` (Lente 21) + `taxonomy.md#camadas-transversais`. Aditivo. |
| 1.4.0 | 2026-07-16 | Eixos novos v1.52.0+ — escada de complexidade agentica (nivel minimo que resolve; escalada human-gated), right-sizing de modelo por no (harness fornece raciocinio; modelo escolhido por escrita/processamento/tool-calling, nao reasoning), e primitivos de grafo (intent routing, state management, subgraph encapsulation) como possibilidades a servico da demanda. Complementam Modelo agentes + Postura LLM. Aditivo. |
