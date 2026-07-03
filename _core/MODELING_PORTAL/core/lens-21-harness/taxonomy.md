---
type: lens_portal_taxonomy
substrate_status: monolith
lens_number: 21
lens_slug: "harness"
lens_name: "Modelagem de Harness Engineering (AI/Agentic)"
wave: 6
portal_version: "1.2.0"
last_updated_at: "2026-07-03"
plugin_introduced_at: "1.13.0"
plugin_compatible_since: "1.13.0"
---

# Portal Taxonomico — Lente 21: Modelagem de Harness Engineering

**Tipo:** Documento canonico de lente.
**Consumidor primario:** agente `lens-21-harness`.
**Consumidores secundarios:** `phase-2-orchestrator`, `evolving-feature`, `evolving-bugfix`, `wave-reviewer`, `spec-reviewer`, `portal-reviewer`.
**Companheiro:** `_core/MODELING_PORTAL/core/lens-21-harness/axis-cross.md`.

---

## Filosofia

Esta lente modela **toda infraestrutura de apoio que sustenta desenvolvimento, avaliacao, entrega e operacao de produtos com LLMs e agentes — sem fazer parte do produto final**. Aplica **Harness-Driven Engineering** ao dominio de IA.

**Componentes do Harness:**
- Ambientes de desenvolvimento (playgrounds, shadow runs, dry-runs)
- Pipelines CI/CD com gates AI-specific (regressao qualidade, toxicidade, custo, latencia)
- Suites de avaliacao (evals) offline + online
- Benchmarks de referencia
- Datasets de avaliacao curados + sinteticos
- Replay de conversas + traces de agentes
- Observabilidade cadeia de raciocinio (tool calls, tokens, loops, backtracking)
- Guardrails automatizados pre + pos processamento
- Sandboxes isoladas para tool execution por agentes
- Fault injection em respostas + ferramentas
- Versionamento conjunto: prompts + modelos + ferramentas + politicas
- Fixtures + mocks de modelos para teste deterministico
- Scaffolding de agentes (capability, memoria, ferramentas, politicas)
- Tooling interno (dashboards custo, heatmaps falha, A/B versoes)
- DX para prompt + agent engineering
- Red-teaming automatizado
- Drift detection
- HITL como parte do harness

**System Prompt como Artefato de Primeira Classe** — com as mesmas exigencias de modulo de codigo:
- Versionamento
- Revisao por pares
- Testes contra suite de evals
- Documentacao de intencao + changelog
- Rollout gradual + rollback
- Ownership explicito
- **Separacao clara de camadas:**
  - System prompt da plataforma
  - System prompt do agente especifico
  - Injecoes dinamicas de contexto
  - Input do usuario
- Ordem de precedencia definida
- Prompt injection tratada como ameaca de seguranca (cross lens-16)

**RAG (Retrieval-Augmented Generation) como Subsistema Proprio** — decisoes explicitas:
- **Chunking strategy** (tamanho, overlap, fronteiras semanticas, metadata por chunk)
- **Embedding model** (dimensao, custo, qualidade semantica, multilingue, versionamento + reindexacao planejada)
- **Vector store** (cross lens-3 — tipo indice, metrica similaridade, filtros metadata, escalabilidade)
- **Retrieval strategy** (top-k / hybrid search semantico+keyword / re-ranking cross-encoder / query rewriting / HyDE / multi-query)
- **Contexto no prompt** (janela, priorizacao, compressao, citacao fonte)
- Guardrails contra prompt injection via documento recuperado
- **Quality metrics** (recall, precision, groundedness, citation accuracy, answer relevance)
- Loop de melhoria a partir de falhas observadas

**Tool Use / Function Calling como Superficie Critica:**
- Schema das ferramentas expostas ao modelo
- Descricoes como prompt implicito
- Validacao de argumentos
- Sandboxing da execucao
- Observabilidade per tool call
- Caps de iteracao + custo
- Erros como sinal para o modelo (vs crash silencioso)

**Memoria de Agente em Variantes Canonical:**
- **Short-Term (STM).** Conversacional
- **Long-Term (LTM).** Episodica
- **Semantica.** Compartilhada
- **Working Memory.** Tarefa
- Politicas: escrita, leitura, expiracao, compactacao, privacidade

**Context Engineering como Disciplina Irma do Prompt Engineering:**
- Montar dinamicamente contexto otimo (system prompt + instrucoes + few-shot examples + RAG docs + historico + estado ferramenta + metadata usuario)
- Dentro de orcamento tokens + latencia
- Trade-offs explicitos custo / qualidade / determinismo

**Posicao na Pipeline:**
- **Onda:** 6 (Orchestration + Observability + Harness AI)
- **Predecessoras:** Lente 13 (Orchestration — agents como participantes), Lente 17 (Observability — AI obs), Lente 16 (Risks — AI guardrails), Lente 10 (Structural — Stochastic/Deterministic boundary)
- **Sucessoras:** Lente 19 (Cost — AI cost tracking), Lente 25 (Release — model rollout)
- **Fase 2 pos-Stack Gate:** Sim — LLM provider + Vector store + Eval framework + Agent framework sao stack-specific.

---

## Metodos e frameworks aplicaveis

### LLM Providers comparison

- **OpenAI.** GPT-4o, GPT-4o-mini, o1, o3-mini, o1-pro. Function calling, JSON mode, structured outputs, vision.
- **Anthropic.** Claude 3.5 Sonnet, Claude 3 Opus, Claude 3 Haiku. Tool use, prompt caching, vision, computer use.
- **Google.** Gemini 1.5 Pro, Gemini 1.5 Flash, Gemini 2.0 Flash. Multimodal native (audio + video).
- **Cohere.** Command R+, Command R. RAG-focused.
- **Mistral.** Mistral Large, Mistral Small, Codestral. European.
- **Meta.** Llama 3.3, Llama 3.2 (multimodal), Llama 3.1. Open weights.
- **xAI.** Grok-2, Grok-3.
- **DeepSeek.** DeepSeek-V3, DeepSeek-R1 (reasoning).
- **Open Source.** Qwen 2.5, Phi-4 (Microsoft), Falcon, Mistral Nemo.

### LLM Gateways + Proxies

- **LiteLLM.** Unified API for 100+ providers.
- **OpenRouter.** Multi-provider proxy.
- **Portkey.** Production AI gateway.
- **Azure OpenAI Service.** Enterprise OpenAI on Azure.
- **AWS Bedrock.** Multi-provider managed.
- **GCP Vertex AI.** Multi-provider managed.
- **Helicone.** Observability proxy.
- **Cloudflare Workers AI.** Edge inference.

### Self-hosted LLM Deployment

- **vLLM.** High-throughput inference.
- **TGI (Text Generation Inference, Hugging Face).**
- **Ollama.** Local LLM runner.
- **LM Studio.** Desktop LLM runner.
- **SGLang.** Structured outputs efficient.
- **ExLlama / ExLlamaV2.** Quantized LLM inference.
- **llama.cpp.** C++ inference.
- **MLX (Apple).** Apple Silicon optimization.
- **TensorRT-LLM (NVIDIA).** NVIDIA-optimized.

### Eval Frameworks deep

- **LangSmith (LangChain).** Tracing + evals integrated.
- **Langfuse.** Open source LLM observability + evals.
- **Ragas.** RAG evaluation framework.
- **DeepEval.** Pytest-style LLM evals.
- **Promptfoo.** Prompt eval framework + red-teaming.
- **OpenAI Evals.** OpenAI-native eval framework.
- **Inspect AI (Anthropic / UK AISI).** AI safety evals.
- **Confident AI.** Production eval platform.
- **TruLens.** LLM evals + observability.
- **Galileo.** LLM observability + evals.
- **Arize Phoenix.** Open source LLM/ML observability.
- **MLflow Tracing.** ML tracking + LLM evals.

### Eval Datasets canonical

- **MMLU.** Multitask Language Understanding.
- **HellaSwag.** Commonsense reasoning.
- **TruthfulQA.** Truthfulness.
- **HumanEval.** Code generation.
- **MBPP (Microsoft).** Code generation.
- **GSM8K.** Math reasoning.
- **BigBench.** Beyond Imitation Game.
- **HELM (Stanford).** Holistic Evaluation.
- **SWE-bench.** Software engineering tasks.
- **GAIA.** General AI Assistants.
- **MATH.** Math problem-solving.
- **DROP.** Reading comprehension.

### Benchmarks Leaderboards

- **LMSYS Chatbot Arena.** Human-rated battles.
- **MT-Bench.** Multi-turn benchmarks.
- **AlpacaEval.** Automatic eval.
- **Berkeley Function-Calling Leaderboard.** Tool use eval.
- **WildBench.** Real-world tasks.
- **OpenLLM Leaderboard (Hugging Face).**

### Chunking strategies deep (cross lens-29)

- **Fixed-size chunking.** N tokens.
- **Semantic chunking.** Meaning boundaries.
- **Recursive chunking.** Hierarchical (LangChain RecursiveCharacterTextSplitter).
- **Document-level chunking.** Whole docs.
- **Sentence-level chunking.** Per sentence.
- **Sliding window.** Overlapping.
- **Hierarchical chunking.** Parent + children chunks.
- **Late chunking (Jina AI).** Embed before chunking.

### Embedding Models deep

- **OpenAI text-embedding-3-large.** 3072d, best quality.
- **OpenAI text-embedding-3-small.** 1536d, fast/cheap.
- **OpenAI ada-002.** Legacy 1536d.
- **Cohere embed-v3.** Multilingual.
- **BGE (Beijing Academy).** Various sizes.
- **Sentence Transformers.** Sentence-BERT.
- **Voyage AI embeddings.** voyage-2, voyage-3.
- **JinaAI embeddings.** Late chunking support.
- **Nomic Embed.** Open source.
- **Stella.** Multi-task embedding.
- **E5 (Microsoft).**

### Vector Stores deep

- **Pinecone.** Managed serverless.
- **Weaviate.** Open source + managed.
- **Qdrant.** Open source Rust.
- **Chroma.** Open source simple.
- **Milvus.** Open source.
- **Vespa (Yahoo).** Hybrid search engine.
- **pgvector.** Postgres extension.
- **LanceDB.** Embedded.
- **Marqo.** Open source.
- **Vald (CNCF).** Distributed.

### Hybrid Search patterns

- **BM25 + Vector.** Sparse + Dense.
- **Reciprocal Rank Fusion (RRF).** Combination algorithm.
- **Convex combination.** Weighted scoring.

### Re-ranking deep

- **Cohere Rerank.** Production-quality.
- **Cross-encoder models.** Bi-encoder + cross-encoder pipeline.
- **ColBERT.** Late interaction.
- **Voyage Rerank.** Cohere alternative.
- **MS MARCO Cross-Encoder.** Open source.

### Query Rewriting techniques

- **HyDE (Hypothetical Document Embeddings).** Gao et al.
- **Multi-query expansion.**
- **Step-back prompting.** Take a step back, ask broader question.
- **Query decomposition.** Break into sub-queries.
- **Sub-query / Sub-question.**

### Tool Use / Function Calling deep

- **OpenAI Function Calling.** First mover.
- **Anthropic Tool Use.** Claude Tool Use.
- **Gemini Function Calling.**
- **Structured outputs (JSON mode / JSON Schema).**
- **Tool description as implicit prompt.**
- **Tool argument validation.**
- **Tool sandbox.**

### MCP (Model Context Protocol)

- **MCP spec (Anthropic, 2024).** Open standard for LLM tool integration.
- **MCP Servers.** Tool/resource providers.
- **MCP Clients.** LLM-side consumers.
- **MCP Primitives.** Resources / Tools / Prompts.
- **MCP SDK.** Python, TypeScript.

### Agent Frameworks deep

- **LangChain (Python + JS).** Foundational.
- **LangGraph.** Stateful workflows.
- **LlamaIndex.** Data framework + agents.
- **AutoGen (Microsoft).** Multi-agent conversations.
- **CrewAI.** Crew orchestration.
- **OpenAI Assistants API.** Hosted.
- **Pydantic AI.** Type-safe agents.
- **DSPy (Stanford).** Programmatic prompts.
- **Haystack (deepset).** RAG + agents.

### Memory Frameworks deep

- **Mem0.** Self-improving memory layer.
- **LangChain Memory.**
- **LlamaIndex Memory.**
- **Letta (formerly MemGPT).** OS-style memory.
- **Zep.** Long-term memory service.

### Memory variants canonical

- **Short-Term Memory (STM).** Conversation context.
- **Long-Term Memory (LTM).** Persistent across sessions.
- **Episodic Memory.** Event sequences.
- **Semantic Memory.** Facts knowledge.
- **Working Memory.** Task-specific.
- **Procedural Memory.** Skills.

### Prompt Management

- **LangSmith.** Tracing + evals + prompt hub.
- **Langfuse.** Open source.
- **PromptLayer.** Prompt versioning.
- **Helicone.** Observability + prompts.
- **Pezzo.** Open source LLM ops.
- **Mirascope.** Python prompt management.

### Guardrails deep

- **NeMo Guardrails (NVIDIA).** Open source.
- **Guardrails AI (Python).** Validation framework.
- **Llama Guard (Meta).** Safety classifier.
- **Constitutional AI (Anthropic).** Self-revision.
- **Lakera Guard.** Production guardrails.
- **Protect AI.** Commercial guardrails.

### Red-Teaming tools

- **PyRIT (Microsoft).** Python Risk Identification Toolkit.
- **Garak (NVIDIA).** LLM vulnerability scanner.
- **Promptfoo redteam.**
- **Adversarial Robustness Toolbox (IBM).**
- **AutoRedTeam frameworks.**

### Fine-tuning approaches

- **OpenAI Fine-tuning.** GPT-4 + GPT-4o + GPT-3.5.
- **Anthropic Custom Training.** Claude (limited availability).
- **LoRA (Low-Rank Adaptation).** Hu et al 2021.
- **QLoRA.** Quantized LoRA.
- **PEFT (Parameter-Efficient Fine-Tuning).**
- **Hugging Face TRL.** Transformers RL.
- **Unsloth.** Fast fine-tuning.
- **Axolotl.** Open source fine-tuning framework.

### RLHF/RLAIF/DPO

- **PPO (Proximal Policy Optimization).** OpenAI RLHF.
- **DPO (Direct Preference Optimization).** Rafailov et al.
- **RLAIF (RL from AI Feedback).**
- **Constitutional AI (CAI).** Anthropic.
- **KTO (Kahneman-Tversky Optimization).**

### Eval categories

- **Offline evals.** Pre-deployment.
- **Online evals.** Production.
- **Reference-based.** vs ground truth.
- **Reference-free.** LLM-as-judge.
- **Adversarial evals.** Red-team scenarios.
- **Behavioral evals.** Capability tests.
- **Bias/Fairness evals.**
- **Safety evals.**

### RAG metrics

- **Recall@k.** Retrieval recall.
- **Precision@k.** Retrieval precision.
- **MRR (Mean Reciprocal Rank).**
- **NDCG.** Normalized Discounted Cumulative Gain.
- **Groundedness.** Generation grounded in retrieved.
- **Citation Accuracy.**
- **Answer Relevance.**
- **Context Relevance.**

### Agent metrics

- **Task success rate.**
- **Tool selection accuracy.**
- **Argument extraction accuracy.**
- **Loop count.**
- **Backtrack count.**
- **Cost per task.**

### Context Engineering disciplines

- **Few-shot exemplar selection.**
- **Context pruning.**
- **Context compression.**
- **Token budget management.**
- **Latency budget.**

### Multimodal AI

- **Vision Language Models (VLM).** GPT-4 Vision, Claude 3 Sonnet vision, Gemini, LLaVA.
- **Audio LLMs.** Whisper, Speech-to-text, Voice models.
- **Video LLMs.** Gemini 1.5 video.

### Agent OS / Computer Use

- **Claude Computer Use (Anthropic).** Screen control.
- **OpenAI Operator.** Browser agents.
- **Anthropic MCP for computer use.**

### AI Observability (cross lens-17)

- **LangSmith / Langfuse / Phoenix Arize / Helicone / Pezzo / PromptLayer / W&B Prompts / OpenLLMetry Traceloop / TruLens / Galileo / Arize AI / WhyLabs / Aporia.**

---

## Vocabulario canonico

### LLM Providers

- **OpenAI / Anthropic / Google / Cohere / Mistral / Meta / xAI / DeepSeek / Open Source.**

### LLM Gateways

- **LiteLLM / OpenRouter / Portkey / Azure OpenAI / AWS Bedrock / GCP Vertex AI / Helicone / Cloudflare Workers AI.**

### Self-hosted

- **vLLM / TGI / Ollama / LM Studio / SGLang / ExLlama / llama.cpp / MLX / TensorRT-LLM.**

### Eval Frameworks

- **LangSmith / Langfuse / Ragas / DeepEval / Promptfoo / OpenAI Evals / Inspect AI / Confident AI / TruLens / Galileo / Arize Phoenix / MLflow.**

### Eval Datasets

- **MMLU / HellaSwag / TruthfulQA / HumanEval / MBPP / GSM8K / BigBench / HELM / SWE-bench / GAIA / MATH / DROP.**

### Benchmarks

- **LMSYS Chatbot Arena / MT-Bench / AlpacaEval / Berkeley FC / WildBench / OpenLLM Leaderboard HF.**

### Chunking

- **Fixed-size / Semantic / Recursive / Document-level / Sentence-level / Sliding window / Hierarchical / Late chunking.**

### Embedding Models

- **OpenAI 3-large+3-small / Cohere v3 / BGE / Sentence Transformers / Voyage / JinaAI / Nomic / Stella / E5.**

### Vector Stores

- **Pinecone / Weaviate / Qdrant / Chroma / Milvus / Vespa / pgvector / LanceDB / Marqo / Vald.**

### Hybrid + Re-ranking

- **BM25+Vector + RRF + Convex / Cohere Rerank + Cross-encoder + ColBERT + Voyage Rerank.**

### Query Rewriting

- **HyDE / Multi-query / Step-back / Decomposition / Sub-query.**

### Tool Use / Function Calling

- **OpenAI Function Calling / Anthropic Tool Use / Gemini Function Calling / structured outputs JSON mode.**

### MCP

- **MCP spec Anthropic 2024 / Servers / Clients / Resources+Tools+Prompts primitives / MCP SDK Python+TypeScript.**

### Agent Frameworks

- **LangChain / LangGraph / LlamaIndex / AutoGen Microsoft / CrewAI / OpenAI Assistants API / Pydantic AI / DSPy Stanford / Haystack deepset / Semantic Kernel.**

### Memory Frameworks

- **Mem0 / LangChain Memory / LlamaIndex Memory / Letta MemGPT / Zep.**

### Memory variants

- **STM (Short-Term) / LTM (Long-Term) / Episodic / Semantic / Working / Procedural.**

### Prompt Management

- **LangSmith / Langfuse / PromptLayer / Helicone / Pezzo / Mirascope.**

### System Prompt layers

- **Platform system prompt / Agent-specific system prompt / Dynamic context injections / User input.**
- **Ordem de precedencia.**
- **Prompt injection as security threat.**

### Guardrails

- **NeMo Guardrails NVIDIA / Guardrails AI Python / Llama Guard Meta / Constitutional AI Anthropic / Lakera Guard / Protect AI.**

### Red-Teaming

- **PyRIT Microsoft / Garak NVIDIA / Promptfoo redteam / ART IBM.**

### Fine-tuning

- **OpenAI Fine-tuning / Anthropic Custom Training / LoRA Hu 2021 / QLoRA / PEFT / Hugging Face TRL / Unsloth / Axolotl.**

### RLHF/DPO

- **PPO OpenAI / DPO Rafailov / RLAIF / Constitutional AI CAI / KTO.**

### Eval categories

- **Offline / Online / Reference-based / Reference-free LLM-as-judge / Adversarial / Behavioral / Bias-Fairness / Safety.**

### RAG metrics

- **Recall@k / Precision@k / MRR / NDCG / Groundedness / Citation Accuracy / Answer Relevance / Context Relevance.**

### Agent metrics

- **Task success rate / Tool selection accuracy / Argument extraction accuracy / Loop count / Backtrack count / Cost per task.**

### Context Engineering

- **Few-shot exemplar selection / Context pruning / Context compression / Token budget / Latency budget.**

### Multimodal

- **VLM (Vision Language Models) / Audio LLMs (Whisper) / Video LLMs.**

### Computer Use

- **Claude Computer Use Anthropic / OpenAI Operator / Anthropic MCP for computer use.**

### AI Observability

- **LangSmith / Langfuse / Phoenix Arize / Helicone / Pezzo / PromptLayer / W&B Prompts / OpenLLMetry Traceloop / TruLens / Galileo / Arize AI / WhyLabs / Aporia.**

### Anti-padroes nomeados

- **System prompt hard-coded sem versioning.** No reviews.
- **RAG simples sem hybrid search.** Recall pobre.
- **Tool sem schema validation.** Garbage in.
- **Sem caps em agents.** Cost runaway.
- **Sem guardrails em production.** Safety risk.
- **Sem evals em CI.** Quality drift.
- **Single provider lock-in.** Outage = product down.
- **Embedding upgrade sem re-embed plan.** Old vectors broken.

---

## Praticas recomendadas

### LLM Provider Strategy

- **Multi-provider via LiteLLM (vendor-neutral).**
- **Anthropic Claude para reasoning + Tool Use.**
- **OpenAI GPT-4o para function calling.**
- **Self-hosted Llama/Mistral em sensitive data.**

### Eval Strategy

- **LangSmith OR Langfuse em production.**
- **Ragas em RAG-specific evals.**
- **Promptfoo em prompt iteration.**
- **Eval gates em CI mandatory.**
- **Online + offline evals combinados.**

### System Prompt

- **First-class artifact com versioning + reviews.**
- **Camadas separadas com precedencia explicit.**
- **Prompt injection defense sistemic.**

### RAG

- **Hybrid search (BM25 + vector) sistemic.**
- **Re-ranking em retrieval-critical.**
- **Query rewriting (HyDE) em complex queries.**
- **Recursive chunking baseline.**
- **Embedding versioning explicit.**
- **Groundedness + citation accuracy tracked.**

### Tool Use

- **Schema validation mandatory.**
- **Sandbox em untrusted actions.**
- **Caps de iteracao + custo sistemic.**
- **Tool errors as signals (not crashes).**

### Memory

- **Short-Term + Long-Term hybrid.**
- **Mem0 OR Letta em production.**
- **Privacy policy explicit (PII em LTM).**

### Guardrails

- **NeMo Guardrails OR Guardrails AI em production.**
- **Llama Guard em output validation.**

### Red-Teaming

- **PyRIT / Garak sistemic em CI.**

### MCP

- **MCP consumer baseline em new agents.**
- **MCP server quando exposing tools.**

### Context Engineering

- **Token budget tracked.**
- **Context compression em long contexts.**
- **Few-shot dynamic selection.**

### Observability

- **LangSmith / Langfuse sistemic.**
- **Token + cost per outcome tracking mandatory.**

### Fine-tuning

- **LoRA / QLoRA em domain adaptation.**
- **DPO para preference alignment.**

---

## Anti-padroes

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

## Gatilhos de deteccao

### Explicita

- **LLM:** "GPT-4", "Claude", "Gemini", "Llama", "Mistral", "OpenAI", "Anthropic", "DeepSeek", "Qwen".
- **Gateway:** "LiteLLM", "OpenRouter", "Portkey", "Azure OpenAI", "AWS Bedrock", "GCP Vertex AI", "Helicone".
- **Self-hosted:** "vLLM", "TGI", "Ollama", "LM Studio", "SGLang", "ExLlama", "llama.cpp", "MLX", "TensorRT-LLM".
- **Eval:** "LangSmith", "Langfuse", "Ragas", "DeepEval", "Promptfoo", "OpenAI Evals", "Inspect AI", "TruLens", "Galileo", "Arize Phoenix".
- **Eval Datasets:** "MMLU", "HellaSwag", "TruthfulQA", "HumanEval", "MBPP", "GSM8K", "BigBench", "HELM", "SWE-bench", "GAIA".
- **Benchmarks:** "LMSYS Chatbot Arena", "MT-Bench", "AlpacaEval", "Berkeley FC".
- **Chunking:** "Fixed-size", "Semantic chunking", "Recursive", "Sliding window", "Hierarchical chunking", "Late chunking", "Jina".
- **Embedding:** "OpenAI text-embedding-3", "Cohere embed-v3", "BGE", "Sentence Transformers", "Voyage", "JinaAI", "Nomic", "Stella".
- **Vector Store:** "Pinecone", "Weaviate", "Qdrant", "Chroma", "Milvus", "pgvector", "LanceDB", "Marqo".
- **Hybrid + Rerank:** "BM25 + vector", "RRF", "Cohere Rerank", "Cross-encoder", "ColBERT".
- **Query Rewriting:** "HyDE", "Multi-query", "Step-back prompting", "Query decomposition".
- **Tool Use:** "Function Calling", "Tool Use", "Anthropic Tool Use", "structured outputs", "JSON mode".
- **MCP:** "MCP", "Model Context Protocol", "MCP Server", "MCP Client".
- **Agent:** "LangChain", "LangGraph", "LlamaIndex", "AutoGen", "CrewAI", "OpenAI Assistants", "Pydantic AI", "DSPy".
- **Memory:** "Mem0", "Letta", "MemGPT", "Zep", "LangChain Memory", "STM", "LTM", "episodic memory", "semantic memory".
- **Prompt Mgmt:** "PromptLayer", "Helicone", "Pezzo", "Mirascope".
- **Guardrails:** "NeMo Guardrails", "Guardrails AI", "Llama Guard", "Constitutional AI", "Lakera Guard".
- **Red-Teaming:** "PyRIT", "Garak", "Promptfoo redteam", "ART".
- **Fine-tuning:** "LoRA", "QLoRA", "PEFT", "TRL", "Unsloth", "Axolotl".
- **RLHF:** "PPO", "DPO", "RLAIF", "Constitutional AI".
- **Multimodal:** "Vision Language Model", "VLM", "LLaVA", "Whisper".
- **Computer Use:** "Claude Computer Use", "OpenAI Operator".

### Implicita

- **Briefing menciona "chatbot" / "agente":** Eval framework + RAG + Tool Use + Memory.
- **Briefing menciona "RAG":** Embedding + Vector store + Hybrid search + Re-ranking.
- **Briefing menciona "AI quality":** Eval framework + Ground truth datasets.
- **Briefing menciona "LLM":** Provider strategy + Gateway + Fine-tuning.
- **Briefing menciona "agent autonomy":** Tool Use + MCP + Guardrails + Caps.

---

## Heuristicas finais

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

## Conexao com lentes irmas

### Upstream

- **Lente 13 — Orchestration.** Agents como participantes. **Termos:** Agent, Workflow.
- **Lente 17 — Observability.** AI observability. **Termos:** LangSmith, Token tracking.
- **Lente 16 — Risks.** AI guardrails. **Termos:** Guardrails, Caps.
- **Lente 10 — Structural.** Stochastic/Deterministic boundary. **Termos:** Structured outputs.

### Downstream

- **Lente 19 — Cost.** AI cost tracking. **Termos:** Cost per outcome.
- **Lente 25 — Release Engineering.** Model rollout. **Termos:** Eval gates.
- **Lente 3 — Data.** Vector store. **Termos:** Vector Store.
- **Lente 29 — Content.** RAG content. **Termos:** RAG, Chunking.
- **Lente 28 — Privacy.** AI privacy. **Termos:** PII redaction, Crypto-shredding.

### Irmas Onda 6

- **Lente 13 — Orchestration** (`lens-13-orchestration`)
- **Lente 17 — Observability** (`lens-17-observability`)

### Vocabulario compartilhado

- **RAG / Chunking / Embedding** — lens-21 (canonical Harness), lens-29 (content), lens-3 (vector store). Convencao: canonical aqui.
- **Vector Store (Pinecone/Weaviate/etc)** — lens-3 (data), lens-21 (Harness). Convencao: canonical em lens-3.
- **AI Observability (LangSmith/Langfuse)** — lens-17 (canonical), lens-21 (Harness). Convencao: canonical em lens-17.
- **Agent / ReAct / Tool Use** — lens-4 (behavior), lens-13 (orchestration), lens-21 (canonical Harness). Convencao: canonical aqui em Harness context.
- **Guardrails (NeMo / Guardrails AI / Llama Guard)** — lens-16 (risks), lens-21 (Harness impl). Convencao: declared em lens-16.
- **System Prompt** — lens-21 (canonical), lens-9 (variability prompts), lens-29 (content). Convencao: canonical aqui.
- **MCP (Model Context Protocol)** — lens-12 (integration), lens-21 (Harness canonical). Convencao: canonical aqui.
- **Eval frameworks (LangSmith/Ragas/DeepEval)** — lens-21 (canonical), lens-8 (tests). Convencao: canonical aqui.
- **Token observability** — lens-17 (observability), lens-19 (cost), lens-21 (Harness). Convencao: canonical em lens-17.
- **Hallucination rate** — lens-21 (eval metric), lens-17 (observability). Convencao: canonical aqui.

### Anti-padroes de fronteira

- **Modelar event broker aqui.** Pertence a lens-11.
- **Modelar workflow engine aqui.** Pertence a lens-13.
- **Modelar observability impl aqui.** Pertence a lens-17.
- **Modelar vector store choice aqui.** Pertence a lens-3.

---

## Limites

- **Event broker** — lens-11.
- **Workflow engine** — lens-13.
- **Observability impl** — lens-17.
- **Vector store choice** — lens-3.
- **Content modeling** — lens-29.
- **Cost analysis** — lens-19.
- **Stack LLM provider** — Stack Gate.
- **Stack Eval framework** — Stack Gate.

---

## Camadas Transversais — blindagem da modelagem (v1.32.0+)

> **Proposito canonico.** Ao modelar harness, esta lente **percorre obrigatoriamente as 10 Camadas Transversais** (a *fisiologia* do harness) da skill `harness-9-dimensions` §6.5 — para que Loop, System Planes, Security, Trust & Provenance, Determinism Boundary, Failure & Resilience, Cost, Evaluation & QA, Governance e Evolution **nunca escapem** da modelagem. A lente **NAO duplica** a profundidade das camadas que tem lente-lar propria — **ancora** nelas. Camada silenciada sem justificativa = finding `transversal_layer_gap` (severidade `medium`) no `wave-reviewer`.

| Camada transversal | Pergunta central | O que a Lente 21 modela | Lente-lar (ancora, nao duplica) |
|--------------------|------------------|--------------------------|----------------------------------|
| **Loop Engineering** | o que move o agente de um passo ao proximo? | o loop agentico (perceive->reason->act->observe->stop-check), condicoes de parada redundantes, no-progress guard, budget-aware iteration, idempotencia/retomada, convergencia | **Lente 13 (Orchestration)** |
| **System Planes** | onde o harness toca o mundo? | os planes ativos que o harness atravessa | `/system-planes` + **Lente 22 (Systems)** |
| **Security & Threat Modeling** | quem ataca o agente? | prompt injection, tool/skill abuse, jailbreak, supply chain, lethal trifecta | `/security` + **Lente 16 (Risks)** |
| **Trust & Provenance Spine** | em que confiar, e quanto? | trust labels que modulam autoridade, provenance propagation (taint), trust-gated action | **Lente 16 (Risks)** + **Lente 28 (Privacy)** |
| **Determinism Boundary** | onde o estocastico vira deterministico? | contratos de saida estruturada, zonas deterministicas vs estocasticas, **eixo `reasoning_control` (COT-first)**, degradacao deterministica | **Lente 10 (Structural)** + `sdd-stochastic` |
| **Failure & Resilience** | o que acontece quando quebra? | failure mode catalog, blast radius, retry/backoff/idempotencia, self-healing, chaos | **Lente 22 (Systems)** + **Lente 14 (Coupling)** + **Lente 12 (Integrations)** |
| **Cost & Unit Economics** | quanto custa cada unidade? | drivers de custo do harness (tokens+tools+retries+sub-agentes), cost-quality tradeoff, budget em camadas | **Lente 19 (Cost)** |
| **Evaluation & QA** | como sabemos que esta bom? | disciplina EDD (4 dimensoes ortogonais, golden datasets, 3 modos de julgamento, evals offline/online, verifiability-first) | skill `agent-evaluation-protocol` + **Lente 08 (Tests)** + **Lente 17 (Observability)** |
| **Governance & Compliance** | quem responde? | audit trail end-to-end, policy as code, RACI, decision transparency | **Lente 20 (Governance)** + **Lente 28 (Privacy)** |
| **Evolution & Lifecycle** | como muda no tempo sem quebrar? | versionamento do harness inteiro, model upgrade & migration (eval de regressao), deprecation, progressive delivery, self-improvement loop | **Lente 18 (Evolution)** + **Lente 25 (Release)** |

### Eixo novo — `reasoning_control` (COT-first vs. reasoning nativo)

Ancorado na camada **Determinism Boundary** + **Loop Engineering** + dimensoes Identity/Observability/Control. Modela **como o raciocinio do agente e construido**. Postura canonica: **desabilitar o reasoning nativo e construir o encadeamento de pensamento explicito** — reasoning nativo e SEMPRE o ultimo recurso, nunca o caminho facil.

- **Hierarquia canonica de preferencia:**
  1. **`cot_explicit_native_off` (DEFAULT forte)** — Chain-of-Thought explicito construido no harness (passos de raciocinio nomeados e observaveis), reasoning nativo do modelo **desligado**. Cada passo do CoT vira ponto de controle (cross Control + Loop Engineering). Postura recomendada por padrao.
  2. **`direct_no_cot_native_off`** — tarefa simples que nao precisa de CoT elaborado: execucao direta, reasoning nativo **ainda OFF**. A ausencia de CoT NAO liga o thinking nativo — o nativo nao e o fallback padrao.
  3. **`native_reasoning_on` (EXCECAO rara)** — reasoning nativo ligado so quando extremamente necessario por motivo especifico, com **`reasoning_native_rationale` obrigatorio** (justificativa registrada). Sem rationale, e anti-padrao (`Reasoning caixa-preta`).
- **Mecanismo AVISAR vs. PAUSAR:** recomendacao forte com trade-offs (AVISAR) por default; **PAUSAR** (human-gate) quando `native_reasoning_on` sem rationale em produto que exige **auditabilidade / determinismo / compliance** (regra invalida **R31** no axis-cross).
- **Racional:** o COT explicito torna cada passo do raciocinio um artefato rastreavel (cross Observability 9.6 chain-of-thought visibility) e determinizavel (cross Determinism Boundary), substituindo a caixa-preta do reasoning nativo por controle granular auditavel — melhores resultados na maioria dos casos.
- **Para detalhamento:** o `briefing-harness` propoe a postura por agente em `core/harness/` (default nivel 1); a lente a trava aqui como eixo, com R31 como combinacao invalida.

---

## Referencias cruzadas

- **Axis-cross:** `_core/MODELING_PORTAL/core/lens-21-harness/axis-cross.md`
- **Eixos canonicos:** `_core/DECISION_AXES_BY_LENS.md` (secao Lente 21)
- **Refinamentos por plataforma (v1.14+):** `_core/MODELING_PORTAL/platforms/{plataforma}/lens-21/`
- **Agente da lente:** `agents/modeling/wave-6/lens-21-harness.md`

## Historico

| Versao | Data | Mudancas |
|--------|------|----------|
| 1.2.0 | 2026-07-03 | v1.32.0: secao **Camadas Transversais — blindagem da modelagem** (10 camadas da fisiologia do harness com lente-lar de ancoragem, checklist de nao-escape) + novo eixo `reasoning_control` (COT-first vs. reasoning nativo, ancorado em Determinism Boundary + Identity/Observability). Aditivo — nenhum termo/pratica pre-existente removido. Sincronizado com `harness-9-dimensions` §6.5 + `DECISION_AXES_BY_LENS.md` (Lente 21). |
| 1.0.0 | 2026-05-27 | Versao inicial (template generico). |
| 1.1.0 | 2026-05-28 | Materializacao completa partindo do framework canonical (taxonomy 35kB+). Termos taxonomicos canonicos em ingles. ~200 termos + 100 metodos/frameworks (LLM Providers OpenAI GPT-4o+o1+o3+o1-pro+function calling+JSON mode+structured outputs+vision / Anthropic Claude 3.5 Sonnet+3 Opus+3 Haiku+Tool Use+prompt caching+vision+computer use / Google Gemini 1.5 Pro+1.5 Flash+2.0 Flash multimodal native audio+video / Cohere Command R+ RAG-focused / Mistral Large+Small+Codestral European / Meta Llama 3.3+3.2 multimodal+3.1 open weights / xAI Grok 2+3 / DeepSeek V3+R1 reasoning / Open Source Qwen 2.5+Phi-4 Microsoft+Falcon+Mistral Nemo, LLM Gateways LiteLLM 100+ providers+OpenRouter+Portkey production+Azure OpenAI Service+AWS Bedrock+GCP Vertex AI+Helicone+Cloudflare Workers AI edge, Self-hosted vLLM high-throughput+TGI Hugging Face+Ollama local+LM Studio desktop+SGLang structured outputs+ExLlama+ExLlamaV2 quantized+llama.cpp C++ +MLX Apple Silicon+TensorRT-LLM NVIDIA, Eval frameworks LangSmith LangChain tracing+evals integrated+Langfuse open source LLM obs+evals+Ragas RAG eval framework+DeepEval Pytest-style+Promptfoo prompt eval+red-teaming+OpenAI Evals native+Inspect AI Anthropic+UK AISI safety+Confident AI production+TruLens evals+observability+Galileo+Arize Phoenix open source LLM/ML+MLflow Tracing, Eval Datasets MMLU multitask+HellaSwag commonsense+TruthfulQA truthfulness+HumanEval code+MBPP Microsoft code+GSM8K math+BigBench+HELM Stanford holistic+SWE-bench SWE tasks+GAIA general AI assistants+MATH+DROP reading, Benchmarks LMSYS Chatbot Arena human-rated+MT-Bench multi-turn+AlpacaEval+Berkeley Function-Calling Leaderboard+WildBench real-world+OpenLLM Leaderboard Hugging Face, Chunking Fixed-size+Semantic+Recursive LangChain RecursiveCharacterTextSplitter+Document-level+Sentence-level+Sliding window+Hierarchical parent+children+Late chunking Jina AI, Embedding Models OpenAI text-embedding-3-large 3072d+3-small 1536d+ada-002 legacy+Cohere embed-v3 multilingual+BGE Beijing Academy+Sentence Transformers BERT+Voyage AI voyage-2+voyage-3+JinaAI late chunking+Nomic Embed open source+Stella multi-task+E5 Microsoft, Vector Stores Pinecone managed serverless+Weaviate open source+managed+Qdrant Rust+Chroma simple+Milvus+Vespa Yahoo+pgvector Postgres+LanceDB embedded+Marqo+Vald CNCF distributed, Hybrid Search BM25+vector RRF+Convex+Reciprocal Rank Fusion, Re-ranking Cohere Rerank+Cross-encoder+ColBERT late interaction+Voyage Rerank+MS MARCO Cross-Encoder, Query Rewriting HyDE Hypothetical Document Embeddings Gao+Multi-query expansion+Step-back prompting+Query decomposition+Sub-query, Tool Use OpenAI Function Calling first mover+Anthropic Tool Use Claude+Gemini Function Calling+structured outputs JSON mode+JSON Schema+Tool description as implicit prompt+Tool argument validation+Tool sandbox, MCP Anthropic 2024 spec+Servers tool+resource providers+Clients LLM-side consumers+Resources+Tools+Prompts primitives+MCP SDK Python+TypeScript, Agent Frameworks LangChain Python+JS foundational+LangGraph stateful workflows+LlamaIndex data framework+agents+AutoGen Microsoft multi-agent conversations+CrewAI crew orchestration+OpenAI Assistants API hosted+Pydantic AI type-safe+DSPy Stanford programmatic prompts+Haystack deepset RAG+agents+Semantic Kernel Microsoft .NET, Memory Frameworks Mem0 self-improving+LangChain Memory+LlamaIndex Memory+Letta formerly MemGPT OS-style+Zep long-term service+MemoryGPT pattern, Memory variants Short-Term STM conversation+Long-Term LTM persistent+Episodic event sequences+Semantic facts+Working task-specific+Procedural skills, Prompt Management LangSmith+Langfuse+PromptLayer versioning+Helicone+Pezzo+Mirascope Python, Guardrails NeMo Guardrails NVIDIA+Guardrails AI Python validation+Llama Guard Meta safety classifier+Constitutional AI Anthropic self-revision+Lakera Guard production+Protect AI commercial, Red-Teaming PyRIT Microsoft Python Risk Identification Toolkit+Garak NVIDIA LLM vulnerability scanner+Promptfoo redteam+Adversarial Robustness Toolbox IBM+AutoRedTeam, Fine-tuning OpenAI GPT-4+GPT-4o+GPT-3.5+Anthropic Custom Training Claude limited+LoRA Hu 2021+QLoRA Quantized+PEFT Parameter-Efficient+Hugging Face TRL Transformers RL+Unsloth fast+Axolotl open source, RLHF/RLAIF/DPO PPO Proximal Policy Optimization OpenAI+DPO Direct Preference Optimization Rafailov+RLAIF RL from AI Feedback+Constitutional AI CAI Anthropic+KTO Kahneman-Tversky Optimization, Eval categories Offline pre-deployment+Online production+Reference-based vs ground truth+Reference-free LLM-as-judge+Adversarial red-team+Behavioral capability+Bias/Fairness+Safety, RAG metrics Recall@k+Precision@k+MRR+NDCG+Groundedness+Citation Accuracy+Answer Relevance+Context Relevance, Agent metrics Task success rate+Tool selection accuracy+Argument extraction+Loop count+Backtrack count+Cost per task, Context Engineering Few-shot exemplar selection+Context pruning+Context compression+Token budget+Latency budget, Multimodal VLM Vision Language Models GPT-4 Vision+Claude 3 Sonnet vision+Gemini+LLaVA+Audio LLMs Whisper+Speech-to-text+Voice+Video LLMs Gemini 1.5 video, Computer Use Claude Computer Use Anthropic screen control+OpenAI Operator browser+MCP for computer use). 20 praticas + 16 anti-padroes + 8 categorias heuristicas + 5 lentes downstream + 10 termos compartilhados + 4 anti-padroes de fronteira + 8 limites. |
