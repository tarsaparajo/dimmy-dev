# Schema: core/harness/agents/{agent-id}/ — Cognitive Harness Agent Artifact

**Tipo:** Schema canonico para artefatos materializados pelo agente `briefing-harness` em `core/harness/agents/{agent-id}/`.
**Introduzido em:** v1.21.0
**Consumidor primario:** `briefing-harness` (escritor), `lens-21-harness` (leitor quando canonizado), `impl-eval-executor` (leitor quando canonizado), `wave-reviewer` + `spec-reviewer`.
**Skill protocolar:** `skills/harness-9-dimensions/SKILL.md` (taxonomia canonica de 9 dimensoes).

---

## Header canonico (frontmatter obrigatorio)

Todo arquivo `core/harness/agents/{agent-id}/_harness.md` (e sub-arquivos por dimensao quando densidade exige) declara header canonico:

```yaml
---
core_artifact_id: "harness-agent-{agent-id}-{nanoid-curto}"
canonical_topic: "harness_design"        # canonical_topic v1.21.0+
harness_agent_id: "{agent-id}"           # slug do agente sob design (kebab-case)
harness_agent_name: "{Nome legivel}"     # nome humano apresentavel
harness_completeness_status: "listed_only | partial_enriched | fully_enriched | canonized"
archetype_identified: "B2B SaaS early | Plataforma B2B mature | Consumer mobile | Internal tool | AI-native product | Agentic workflow automation | Agentic developer tool | null"
created_at: "ISO-8601"
last_updated_at: "ISO-8601"
briefing_version_at_creation: "X.Y.Z"
briefing_version_at_last_update: "X.Y.Z"
pointed_from_briefing: false             # vira true apos /canonize core/harness/
pointed_from_anchors: []                 # paths de briefing/parts/{file}.md#secao que apontam para este artefato
silence_canonization_alert: false        # heranca core_artifact-schema
canonization_alert_extended_until: null  # idem
related_lenses: ["lens-21-harness", "lens-16-risks", "lens-17-observability"]  # lentes que consomem
file_kind: "harness_master | harness_dimension_detail"  # _harness.md vs {dimension}.md
dimension_covered: "identity | context | memory | skills | protocols | communication | permission | control | observability | null"  # apenas para file_kind=harness_dimension_detail
---
```

## Estrutura canonica de `_harness.md` (arquivo master por agente)

```markdown
# Cognitive Harness — Agente {Nome}

> **Modo de materializacao:** {list-only | partial-enriched | fully-enriched}.
> **Arquetipo:** {arquetipo detectado}.
> **Briefing fonte:** v{X.Y.Z}.

## Resumo executivo

{2-4 paragrafos densos sobre o agente: proposito, posicao no produto, dimensoes
criticas para este projeto, anti-padroes mais ameacadores. Tecnico, denso, sem
verbosidade desnecessaria.}

## Dimensao 1 — Identity

### O que o briefing diz
{Preservar literalmente quando especifico, sintetizar quando vago. Aplica
Glossario Taxonomico Canonico + Taxonomia de Abstracao com termos canonicos
em negrito.}

### Sub-itens das 9 dimensoes — diretrizes para modelagem
{Para cada sub-item aplicavel da skill `harness-9-dimensions` (8 sub-itens em Identity):
2-4 linhas tecnicas do que precisa estar no system prompt, persona,
escopo, etc. NAO escreve system prompt na integra — declara diretrizes ricas.}

> Para detalhamento na modelagem (Lente 21):
> - {ponto 1 a destrinchar}.
> - {ponto 2 a destrinchar}.

## Dimensao 2 — Context
{idem 8 sub-itens}

## Dimensao 3 — Memory
{idem 7 sub-itens}

## Dimensao 4 — Skills
{idem 7 sub-itens}

## Dimensao 5 — Protocols
{idem 7 sub-itens}

## Dimensao 6 — Communication
{idem 7 sub-itens}

## Dimensao 7 — Permission
{idem 8 sub-itens}

## Dimensao 8 — Control
{idem 8 sub-itens}

## Dimensao 9 — Observability
{idem 9 sub-itens — inclui sub-item evaluation que cross-referencia
agent-evaluation-protocol SKILL para detalhamento EDD}

## Anti-padroes possiveis neste projeto

### Aplicaveis por arquetipo {arquetipo}
- **{anti-padrao}:** {risco contextualizado em uma linha}. Mitigacao geral: {linha geral}.

### Aplicaveis por composicao multi-agente (quando aplicavel)
- **{anti-padrao}:** {risco}.

### Aplicaveis por escolhas mencionadas no briefing
- **{anti-padrao}:** {risco}.

> **Linhas gerais — detalhamento de mitigacao e da modelagem (Lente 21 + Lente 16 — Risks).**

## Mecanismos transversais relevantes

{Apenas os aplicaveis a este agente: hooks, tracing distribuido, schemas, sandbox,
audit log, feature flags, queues, secrets vault, caching, retry+idempotencia,
embeddings+vector store. Cada um com 2-3 linhas de como aplica a este agente.}
```

## Sub-arquivos por dimensao (opcional, quando densidade alta)

Quando uma dimensao tem mais de ~8 linhas de prosa tecnica densa, materializa-se
arquivo separado: `core/harness/agents/{agent-id}/{dimension}.md`. Frontmatter
herda do master mas com `file_kind: "harness_dimension_detail"` e
`dimension_covered: "<dimension>"`.

## Regras de validacao

1. **Header canonico obrigatorio** — sem frontmatter, hook `brain_reverse_link_hook.py` rejeita o arquivo.
2. **9 dimensoes sempre listadas** mesmo quando "Nao descrito.". Ausencia de dimensao = bug.
3. **System prompt NAO escrito na integra.** Apenas diretrizes ricas. `wave-reviewer` detecta como finding `system_prompt_inline_violation` severidade `medium`.
4. **Sub-itens das 9 dimensoes apareceram com nomes canonicos da skill.** Renomeacao local = finding `harness_dimension_subitem_drift` severidade `medium`.
5. **`harness_completeness_status` reflete estado real.** Promocao automatica de `listed_only -> partial_enriched -> fully_enriched -> canonized` rastreada por hook.
6. **`pointed_from_briefing: true` so apos `/canonize core/harness/`.** Edicao manual deste campo = finding `unauthorized_canonization` severidade `critical`.
7. **Anti-padroes secao obrigatoria em modo enrich.** Modo list-only nao tem essa secao.
8. **`related_lenses[]` minimo:** lens-21-harness sempre. Outras lentes conforme aplicabilidade.

## Edges materializados pelo grafo

Quando `briefing-harness` aciona `/brain-map rebuild` apos materializar:

- `core_artifact` node para cada arquivo em `core/harness/`.
- `derived_from` edges entre `{agent-id}/{dimension}.md` -> `{agent-id}/_harness.md`.
- `sibling_of` edges entre arquivos da mesma pasta `{agent-id}/`.
- `cohesive_sets[cs-harness-{agent-id}]` quando dimensoes fragmentadas em sub-arquivos.

Quando `/canonize core/harness/` executa:

- `empirical_anchor` edges (forward) de briefing/parts/{file}.md#secao -> core/harness/agents/{agent-id}/_harness.md.
- `empirical_anchor_reverse` edges (back-link via pointed_from_anchors[]).
- `references` edges de lens-21-harness output -> core/harness/agents/{agent-id}/_harness.md (quando lente modela agente).

## Compatibilidade com schemas existentes

Este schema **especializa** `schemas/core/core-artifact-schema.md`:
- Herda todos os campos base de core_artifact.
- Adiciona campos especificos: `harness_agent_id`, `harness_agent_name`, `harness_completeness_status`, `archetype_identified`, `file_kind`, `dimension_covered`.
- Especializa `canonical_topic` para `harness_design`.
- Compativel com hook `brain_reverse_link_hook.py` (atualizacao automatica de `last_updated_at`).

## Referencias cruzadas

- **Schema pai:** `schemas/core/core-artifact-schema.md`.
- **Skill protocolar canonica:** `skills/harness-9-dimensions/SKILL.md`.
- **Agente escritor:** `agents/briefing/briefing-harness.md`.
- **Lente consumidora:** `agents/modeling/wave-6/lens-21-harness.md`.
- **Template:** `templates/core/harness-agent.md`.
- **Empirical Protocol:** `_core/EMPIRICAL_PROTOCOL.md`.
- **Canonization:** `skills/canonize/SKILL.md`.
