---
core_artifact_id: "harness-agent-{agent_id}-{nanoid}"
canonical_topic: "harness_design"
harness_agent_id: "{agent_id}"
harness_agent_name: "{agent_name}"
harness_completeness_status: "{status}"
archetype_identified: "{archetype}"
created_at: "{timestamp}"
last_updated_at: "{timestamp}"
briefing_version_at_creation: "{briefing_version}"
briefing_version_at_last_update: "{briefing_version}"
pointed_from_briefing: false
pointed_from_anchors: []
silence_canonization_alert: false
canonization_alert_extended_until: null
related_lenses: ["lens-21-harness"]
file_kind: "harness_master"
---

# Cognitive Harness — Agente {agent_name}

> **Modo:** {list_only | partial_enriched | fully_enriched}.
> **Arquetipo:** {archetype}.
> **Briefing fonte:** v{briefing_version}.

## Resumo executivo

{2-4 paragrafos densos sobre o agente: proposito, posicao no produto, dimensoes
criticas para este projeto, anti-padroes mais ameacadores.}

---

## 1. Identity

### O que o briefing diz
{Preservar literalmente quando especifico, sintetizar quando vago.
Termos canonicos em negrito.}

### Sub-itens da skill `harness-9-dimensions`
- **System prompt:** {diretrizes ricas do que o system prompt deve cobrir — NAO escrever na integra}.
- **Persona and voice:** {diretrizes}.
- **Values and ethical constraints:** {diretrizes}.
- **Scope of authority:** {diretrizes}.
- **Loyalty and alignment:** {diretrizes}.
- **Self-knowledge / model card:** {diretrizes}.
- **Continuity of identity:** {diretrizes}.
- **Distinguibilidade vs outros agentes:** {diretrizes}.

> Para detalhamento na modelagem (Lente 21):
> - {ponto 1}.
> - {ponto 2}.

---

## 2. Context

{Mesma estrutura para 8 sub-itens de Context.}

---

## 3. Memory

{Mesma estrutura para 7 sub-itens de Memory.}

---

## 4. Skills

{Mesma estrutura para 7 sub-itens de Skills.}

---

## 5. Protocols

{Mesma estrutura para 7 sub-itens de Protocols.}

---

## 6. Communication

{Mesma estrutura para 7 sub-itens de Communication.}

---

## 7. Permission

{Mesma estrutura para 8 sub-itens de Permission.}

---

## 8. Control

{Mesma estrutura para 8 sub-itens de Control.}

---

## 9. Observability

{Mesma estrutura para 9 sub-itens de Observability — inclui sub-item Evaluation
que cross-referencia `skills/agent-evaluation-protocol/SKILL.md` para EDD.}

---

## Anti-padroes possiveis neste projeto (modo enrich)

### Aplicaveis por arquetipo {archetype}
- **{anti_padrao_1}:** {risco contextualizado}. Mitigacao geral: {linha geral}.

### Aplicaveis por composicao multi-agente (quando aplicavel)
- **{anti_padrao_2}:** {risco}.

### Aplicaveis por escolhas mencionadas no briefing
- **{anti_padrao_3}:** {risco}.

> **Linhas gerais — detalhamento de mitigacao e da modelagem (Lente 21 + Lente 16).**

---

## Mecanismos transversais relevantes

- **Hooks:** {como aplica}.
- **Tracing distribuido:** {como aplica}.
- **Schemas:** {como aplica}.
- **Sandbox:** {como aplica}.
- **Audit log:** {como aplica}.
- **Feature flags:** {como aplica}.
- **Queues:** {como aplica}.
- **Secrets vault:** {como aplica}.
- **Caching:** {como aplica}.
- **Retry+idempotencia:** {como aplica}.
- **Embeddings+vector store:** {como aplica}.
