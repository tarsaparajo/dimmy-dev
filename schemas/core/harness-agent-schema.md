# Schema: core/harness/agents/{agent-id}/ — Cognitive Harness Agent Artifact

**Tipo:** Schema canonico para artefatos materializados pelo agente `briefing-harness` em `core/harness/agents/{agent-id}/`.
**Introduzido em:** v1.21.0
**Consumidor primario:** `briefing-harness` (escritor), `lens-21-harness` (leitor quando canonizado), `impl-eval-executor` (leitor quando canonizado), `wave-reviewer` + `spec-reviewer`.
**Skill protocolar:** `skills/harness-9-dimensions/SKILL.md` (taxonomia canonica de 9 dimensoes).

---

## Aplicabilidade (v1.100.0+)

```yaml
applicability_status: "active | partially_applicable | not_applicable"
inapplicable_areas:               # obrigatorio quando partially_applicable
  - area: string
    reason: string
    revisit_when: string | null
```

> **Vocabulario de aplicabilidade: `_core/APPLICABILITY_VOCABULARY.md` (v1.100.0+).** Os tres estados (`active | partially_applicable | not_applicable`), o bloco `inapplicable_areas[]` e a obrigatoriedade de `revisit_when` sao definidos **uma vez**, la. Ate a v1.99.0 a doutrina vivia **replicada por copia literal** em quatro arquivos — e dois catalogos (`system-planes`, `harness`) ficaram para tras, exatamente o modo de falha que a copia produz. *Um vocabulario compartilhado replicado em N arquivos nao e um vocabulario compartilhado: e N vocabularios que hoje coincidem.*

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
{Para cada sub-item aplicavel da skill `harness-9-dimensions` (8 sub-itens em Identity),
com o respectivo sinal de **Maturidade**:
2-4 linhas tecnicas do que precisa estar no system prompt, persona,
escopo, etc. NAO escreve system prompt na integra — declara diretrizes ricas.}

### Reasoning control (COT-first)
{Declarar a postura de reasoning deste agente seguindo a hierarquia canonica (reasoning
nativo e o ultimo recurso): `cot_explicit_native_off` (DEFAULT forte — CoT explicito
construido no harness, passos de raciocinio nomeados no system prompt, reasoning nativo
desligado; cada passo = ponto de controle) | `direct_no_cot_native_off` (tarefa simples,
sem CoT, nativo ainda OFF) | `native_reasoning_on` (EXCECAO rara — exige campo
`reasoning_native_rationale` preenchido). Anti-caixa-preta. Cross Observability 9.6 +
Determinism Boundary + Loop Engineering. Regra: `native_reasoning_on` sem rationale em
agente auditavel/compliance -> a modelagem (Lente 21, R31) PAUSA.}

> Para detalhamento na modelagem (Lente 21):
> - {ponto 1 a destrinchar}.
> - Eixo `reasoning_control` (COT explicito vs. reasoning nativo).

## Dimensao 2 — Context
{idem 9 sub-itens — inclui Cross-model context (v1.32.0+)}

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
agent-evaluation-protocol SKILL para detalhamento EDD; e o sub-item 9.6
chain-of-thought visibility, tornado nativamente auditavel pela postura COT-first}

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

## Camadas transversais (fisiologia — checklist de nao-escape)

{As 10 Camadas Transversais da skill `harness-9-dimensions` §6.5 aplicadas a este
agente: Loop Engineering, System Planes, Security, Trust & Provenance Spine,
Determinism Boundary, Failure & Resilience, Cost & Unit Economics, Evaluation & QA,
Governance & Compliance, Evolution & Lifecycle. Para cada uma: como este agente a
instancia OU em qual lente-lar ancora (L13/systemplanes/L16/L28/L10/L22-14-12/L19/
agent-evaluation-protocol+L08-17/L20-28/L18-25), OU `not_applicable` com justificativa.
Marcado tipicamente no `_meta-analysis.md` quando em modo enrich.}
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
9. **Reasoning posture declarada (v1.32.0+).** A secao "Reasoning control (COT-first)" da dimensao Identity declara `cot_explicit_native_off` (default) | `direct_no_cot_native_off` | `native_reasoning_on`. Quando `native_reasoning_on`, o campo `reasoning_native_rationale` e **obrigatorio** — ausencia = finding `unmitigated_blackbox_reasoning` severidade `high` (severidade `critical` quando o agente e auditavel/compliance, espelhando R31 da Lente 21).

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


---

## O registro de reconhecimento — `_recon.md` (v1.136.0+)

`core/harness/_recon.md`, `file_kind: harness_recon`. **No nivel do tema, fora de qualquer rodada** — o registro e mutavel e vive.

```yaml
recon:
  universe_source: "briefing/briefing.md@{version}"
  universe_size: 0                       # derived — agentes detectados
  enumeration_method: model_proposed     # agente em prosa nao e mecanicamente enumeravel
  enumeration_crosscheck: "pass1=gatilhos explicitos; pass2=semantica de decisao"
  survey_run_id: string
  targets:
    - target_id: string                  # o slug do agente
      title: string
      source_anchor: string
      trigger_evidence: string           # a EVIDENCIA TEXTUAL do briefing que o detectou
      crosscheck: both | pass1_only | pass2_only
      read_in_full: boolean
      classification:
        coupling: none | low | medium | high | total
        disposition: core | translate | concept | discard | already_covered
      complexity_rung: string | null     # o degrau da escada de complexidade agentica
      depends_on: [string]
      precedence_rule: string | null
      state: pending | in_progress | delivered | waived | extinct
      delivered_by: string | null
      waive_reason: string | null
```

### Por que esta capacidade precisava de R0 inteiro, e as irmas nao

As irmas da familia transversal tem **catalogo fechado** — 14 planes, 11/12 dominios — e o catalogo **e** o denominador: o agente e obrigado a se pronunciar sobre cada item, e o que nao se aplica fica declarado.

Aqui o universo e **descoberto**. Os agentes vem do briefing, e a lista nunca foi declarada como registro auditavel.

> **`enrich --agent=X` produz exatamente o buraco:** o agente nomeado e enriquecido e **o resto fica invisivel**. `_agents-inventory.md` com `partial_enriched` diz que falta alguma coisa e nao diz **quantas** nem **quais**.

E ha uma distincao que se perde facil: a matriz `_9-dimensions-coverage.md` **sempre teve denominador** — das **dimensoes**. O que faltava era o denominador dos **agentes**. *Cobrir 9 dimensoes de 3 agentes num briefing que tem 11 e 100% de cobertura sobre o conjunto errado.*

**`trigger_evidence` e obrigatorio.** O agente ja era obrigado a citar evidencia textual ao detectar; o registro **preserva** a citacao, para que a proxima rodada possa conferir se a deteccao continua valendo em vez de reconstrui-la.

### O veredito — `harness-verdict-{run-id}.md` (v1.137.0+)

`file_kind: harness_verdict`. Rodada **datada e imutavel** na raiz do tema.

```yaml
reviewer_context: fresh                 # D6 — subagente SEM historico de autoria
verdicts: []                            # [{agent_id, verdict: aprovado|refazer, evidence}]
set_verdict: aprovado | refazer         # reprovacao em QUALQUER agente devolve o CONJUNTO
acceptance:
  registry_closed: boolean              # todo agente delivered / waived-com-razao / extinct
  read_in_full_ratio: string            # "N/M" — derivado
  dimension_matrix_covers_registry: boolean
  relations_resolve_to_registry: boolean
agents_detected: 0                      # derived:from=_recon.md#targets
agents_enriched: 0                      # derived — as DUAS contagens
```

**`dimension_matrix_covers_registry` e o criterio que mais trabalha.** A matriz de 9 dimensoes sempre teve denominador — **das dimensoes**. Ela pode estar 100% completa para tres agentes num registro de onze e **parecer verde**. Este criterio confronta os dois eixos.

**`reprovacao devolve o conjunto`.** Remendar o agente reprovado e costurar com os aprovados produz um conjunto que nunca foi revisado como conjunto — e aqui o custo e concreto: as dimensoes de um agente sao escritas em relacao aos outros, entao uma relacao revista de um lado so fica **assimetrica**.

**Findings:** `verdict_self_reviewed` (`high`) quando falta `reviewer_context: fresh`; `harness_verdict_absent` (`low`, consultivo) quando ha registro e nenhum veredito.

### Findings

| Finding | Severidade | Quando |
|---|---|---|
| `harness_recon_absent` | `medium` | agentes enriquecidos sem registro (o estado anterior, agora nomeado) |
| `harness_agent_uncovered` | `medium` | agente `P0` detectado e nunca enriquecido, com o briefing ja congelado |
| `harness_agent_undetected_by_crosscheck` | `low` | `pass1_only` em massa — achado **sobre os gatilhos**, nao sobre o projeto |

**Contraprova:** registro com todos os agentes `delivered` ou `waived` com razao sai **calado**.

## Referencias cruzadas

- **Schema pai:** `schemas/core/core-artifact-schema.md`.
- **Skill protocolar canonica:** `skills/harness-9-dimensions/SKILL.md`.
- **Agente escritor:** `agents/briefing/briefing-harness.md`.
- **Lente consumidora:** `agents/modeling/wave-6/lens-21-harness.md`.
- **Template:** `templates/core/harness-agent.md`.
- **Empirical Protocol:** `_core/EMPIRICAL_PROTOCOL.md`.
- **Canonization:** `skills/canonize/SKILL.md`.
