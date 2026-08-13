# Schema: core/data-vision/ — Data & Analytics Posture Artifact

**Tipo:** Schema canonico para artefatos materializados pelo agente `briefing-data-vision` em `core/data-vision/`.
**Introduzido em:** v1.46.0
**Consumidor primario:** `briefing-data-vision` (escritor), `lens-03-data` + `lens-26-analytics` (leitores quando canonizado), `wave-reviewer` + `spec-reviewer`, `impl-backend`/`impl-executor` (consumo) + `impl-reviewer` (fidelidade).
**Skill protocolar:** `skills/data-vision-domains/SKILL.md` (catalogo canonico de 11 Data Domains + escalas + boundary map).

---

## Header canonico (frontmatter obrigatorio)

```yaml
---
core_artifact_id: "data-vision-{doc-slug}"      # ex: data-vision-readme, data-vision-data-plane-topology
canonical_topic: "data_vision"                   # canonical_topic v1.46.0+ (fixo; hook remapeia data-vision -> data_vision)
data_vision_doc_kind: "readme | posture_decisions | boundary_map | data_flow_map | domain"
domain_id: "data-plane-topology | product-signal-strategy | data-product-catalog | data-contract-posture | data-quality-doctrine | lineage-provenance-scope | experimentation-readiness | analytical-activation-loop | data-retention-tiering-intent | ai-data-provenance | cross-surface-data-consistency | null"
applicability_status: "active | partially_applicable | not_applicable" # so docs de dominio (data_vision_doc_kind: domain)
inapplicable_areas: []                          # v1.94.0+ — obrigatorio quando partially_applicable
                                                #   [{area, reason, revisit_when}]
enrichment_status: "listed_only | fully_enriched | canonized"
analytics_posture_declared: "basic_telemetry | product_analytics | data_driven_experimentation | null"  # V1 do pre-gate
created_at: "ISO-8601"
last_updated_at: "ISO-8601"
briefing_version_at_creation: "X.Y.Z"
briefing_version_at_last_update: "X.Y.Z"
pointed_from_briefing: false                     # vira true apos /canonize core/data-vision/
pointed_from_anchors: []
silence_canonization_alert: false
canonization_alert_extended_until: null
related_lenses: ["lens-03-data", "lens-26-analytics"]  # minimo lens-03-data + lens-26-analytics
canonical_description: "{1-2 linhas densas: superficie de dados coberta por este doc}"
---
```

> **NOTE:** especializa `schemas/core/core-artifact-schema.md`. `canonical_topic` fixo em `data_vision` (hook `brain_reverse_link_hook.py` remapeia `data-vision` -> `data_vision` via `CANONICAL_TOPIC_REMAP`). `domain_id` e `null` para os 4 docs globais (readme, posture_decisions, boundary_map, data_flow_map); preenchido para docs tematicos (`data_vision_doc_kind: domain`). `posture_decisions` so materializa em enrich.

> **Vocabulario de aplicabilidade: `_core/APPLICABILITY_VOCABULARY.md` (v1.100.0+).** Os tres estados (`active | partially_applicable | not_applicable`), o bloco `inapplicable_areas[]` e a obrigatoriedade de `revisit_when` sao definidos **uma vez**, la. Ate a v1.99.0 a doutrina vivia **replicada por copia literal** em quatro arquivos — e dois catalogos (`system-planes`, `harness`) ficaram para tras, exatamente o modo de falha que a copia produz. *Um vocabulario compartilhado replicado em N arquivos nao e um vocabulario compartilhado: e N vocabularios que hoje coincidem.*

> **`partially_applicable` — a aplicabilidade parcial e a REGRA, nao a excecao (v1.94.0+).**
>
> O binario `active | not_applicable` obriga uma escolha que **perde informacao nos dois lados**. Um dominio raramente e inteiramente aplicavel ou inteiramente inaplicavel: o tipico e que **algumas sub-areas valham e outras nao**, e cada uma pelo seu proprio motivo.
>
> - Marcar **`active`** e o que quase todo mundo faz — e ai **a informacao sobre o que NAO se aplica se perde**. O leitor a jusante assume o dominio inteiro em vigor, e a lente que o consome cobra o que nunca fez sentido cobrar.
> - Marcar **`not_applicable`** descarta o dominio **por inteiro**, inclusive as sub-areas que de fato valiam — e o registro passa a **negar** algo verdadeiro.
>
> Isso vale em **todos** os catalogos applicability-gated do plugin — devops, security, data, compliance, planes, harness —, e por isso a correcao e do vocabulario, nao de cada catalogo.
>
> ```yaml
> applicability_status: "active | partially_applicable | not_applicable"
> inapplicable_areas:                 # obrigatorio quando partially_applicable; vazio nos outros
>   - area: string                    # a sub-area do dominio que NAO se aplica, nomeada
>     reason: string                  # POR QUE nao se aplica — a razao e o conteudo,
>                                     #   e e ela que o leitor a jusante precisa
>     revisit_when: string | null     # o que faria a sub-area passar a valer
>                                     #   (null = nao ha gatilho previsto)
> ```
>
> **`revisit_when` e o que separa exclusao de decisao permanente.** Uma sub-area excluida porque *"nao ha multi-tenancy hoje"* volta a valer no dia em que houver — e sem o gatilho registrado, ninguem reabre: a exclusao vira invisivel e permanente por inercia.
>
> **LEITOR:** a lente consumidora (cobra so as sub-areas em vigor), o `impl-reviewer` (o `*_fidelity_gap` correspondente **nao** cobra sub-area declarada inaplicavel), `/status` e `gap-radar` (exibem as exclusoes com o gatilho, para que sejam **revisitaveis** em vez de esquecidas).

## Estrutura canonica da pasta `core/data-vision/`

Estrutura **FLAT** — um arquivo por dominio aplicavel + 4 globais:

```
core/data-vision/
├── README.md                              # Visao geral (data_vision_doc_kind: readme, domain_id: null)
├── _posture-decisions.md                  # Pre-gate V1-V3 (data_vision_doc_kind: posture_decisions; so em enrich)
├── _boundary-map.md                       # Contrato de fronteira: quem owna o que downstream (data_vision_doc_kind: boundary_map)
├── _data-flow-map.md                      # Mapa macro dos fluxos de dados (data_vision_doc_kind: data_flow_map; Mermaid LAZY)
├── data-plane-topology.md                 # Dominio (data_vision_doc_kind: domain)
├── product-signal-strategy.md             # Dominio
├── data-product-catalog.md                # Dominio
├── data-contract-posture.md               # Dominio
├── data-quality-doctrine.md               # Dominio
├── lineage-provenance-scope.md            # Dominio
├── experimentation-readiness.md           # Dominio
├── analytical-activation-loop.md          # Dominio
├── data-retention-tiering-intent.md       # Dominio
├── ai-data-provenance.md                  # Dominio
└── cross-surface-data-consistency.md      # Dominio
```

- **4 docs globais** (`data_vision_doc_kind`: `readme` / `posture_decisions` / `boundary_map` / `data_flow_map`): `domain_id: null`.
- **{domain}.md** (ate 11): `data_vision_doc_kind: domain` + `domain_id` do catalogo. Um por dominio **aplicavel**.
- **Subpasta `domains/{id}/` OPCIONAL** so quando denso. Em modo `list`, `_posture-decisions.md` NAO e materializado.

## Estrutura canonica de um doc de dominio (`{domain}.md`)

```markdown
# Data Vision — {Titulo do dominio}

**Status de enriquecimento:** {listed_only | fully_enriched | canonized}.
**Postura analitica neste projeto:** {basic_telemetry | product_analytics | data_driven_experimentation}.
**Briefing:** v{X.Y.Z}.

## Funcao no projeto

{2-4 paragrafos densos sobre como este dominio de dados se manifesta no sistema real.}

## Medidas

- **{Pratica}** — {1-3 linhas: risco de dados mitigado + contexto real} — {dataset/fluxo/fronteira} — [declarado|foresight, P0/P1/P2]

## Stack bindings  {so quando stack declarada}

- **{ferramenta}** — {como instancia; artefato concreto resolvido na modelagem}.

## Fronteira / dono downstream

- {qual lente/capacidade materializa — do _boundary-map.md}.

## Anti-padroes possiveis neste projeto

## Cross-references com outras lentes

> Para detalhamento na modelagem (Lente {N}): {pontos a destrinchar}.
```

- O par `[declarado|foresight, P0/P1/P2]` e **obrigatorio** em toda medida.

## Escalas canonicas

Reproduzidas da skill `skills/data-vision-domains/SKILL.md`.

### Priority (`P0/P1/P2`)

| Valor | Definicao |
|-------|-----------|
| `P0` | Critico — perda/corrupcao irreversivel de dado, violacao de dado (PII em evento/corpus), ou decisao sobre dado silenciosamente errado. Bloqueia. |
| `P1` | Importante — lacuna seria (tracking implicito, fronteira analitica sem contrato). Resolver antes de escala. |
| `P2` | Hardening — robustez incremental (lineage parcial, tiering nao-otimizado, catalogo ausente). |

### Status (`declarado/foresight`)

| Valor | Definicao |
|-------|-----------|
| `declarado` | Medida ja afirmada no briefing/core. |
| `foresight` | Medida proposta pelo agente por inferencia de postura + superficie. |

## Regras de validacao

1. **Header canonico obrigatorio** em todo arquivo.
2. **`domain_id` consistente com o catalogo de 11** (ou `null` para os 4 globais). Renomeacao = bug.
3. **Cada medida marcada `[declarado|foresight, P0/P1/P2]`.** Sem tag = finding `data_vision_measure_untagged` (medium).
4. **`applicability_status: not_applicable` exige justificativa** no corpo.
5. **`pointed_from_briefing: true` so apos `/canonize core/data-vision/`.**
6. **Doutrina foresight-gap:** P0 `foresight` nao silenciado por re-stamp; `silence_canonization_alert` permanece `false`. Apagar P0 foresight aberto = `p0_foresight_silenced` (high).
7. **`related_lenses[]` minimo `lens-03-data` + `lens-26-analytics`.**
8. **Globais obrigatorios em enrich:** `_boundary-map.md` + `_data-flow-map.md` (+ `_posture-decisions.md` em enrich) quando `enrichment_status` de qualquer dominio e `fully_enriched`. Ausencia = `data_vision_global_missing` (medium).
9. **`_boundary-map.md` obrigatorio em enrich.** E o contrato anti-duplicacao — ausencia = finding `data_vision_boundary_map_missing` (high), pois sem ele o agente/lente pode re-materializar territorio de dono downstream.

## Edges materializados pelo grafo

Quando `briefing-data-vision` aciona `/brain-map rebuild`:
- `core_artifact` node por arquivo em `core/data-vision/`.
- `derived_from`: cada `{domain}.md` -> globais (`_boundary-map.md`, `_data-flow-map.md`).
- `sibling_of` entre arquivos da mesma pasta.
- **Sem** `empirical_anchor` ate canonizacao.

Quando `/canonize core/data-vision/` executa:
- `empirical_anchor` forward + reverse.
- `references` edges de `lens-03-data` + `lens-26-analytics` (primarias) + `related_lenses` para os docs consumidos.

## Compatibilidade

Especializa `schemas/core/core-artifact-schema.md`: herda os campos base; `canonical_topic` fixo `data_vision`; adiciona `data_vision_doc_kind`, `domain_id`, `applicability_status`, `enrichment_status`, `analytics_posture_declared`, `canonical_description`. Compativel com hook (remap `data-vision` -> `data_vision`).

## Referencias cruzadas

- **Schema pai:** `schemas/core/core-artifact-schema.md`.
- **Skill protocolar canonica:** `skills/data-vision-domains/SKILL.md`.
- **Agente escritor:** `agents/briefing/briefing-data-vision.md`.
- **Lentes consumidoras primarias:** Lente 3 (Data), Lente 26 (Analytics).
- **Templates:** `templates/core/data-vision-{readme,domain,posture-decisions,boundary-map}.md`.
- **Empirical Protocol:** `_core/EMPIRICAL_PROTOCOL.md`. **Canonization:** `skills/canonize/SKILL.md`.

## `foresight_measures[]` — herdado do `core-artifact-schema` (v1.102.0+)

Este catalogo produz medidas marcadas `[declarado | foresight]`, entao ele **herda o bloco `foresight_measures[]`** definido em `schemas/core/core-artifact-schema.md`, com os mesmos tres estados (`open` / `modeled` / `propagated`) e a mesma regra de que **estado sem ancora e afirmacao sem lastro**.

**Por que a heranca precisou ser escrita.** A v1.94.0 criou o campo e o detector `silenced_with_open_p0` e **nao os ligou a nenhum produtor**: os quatro schemas especializados nao herdavam o bloco e nenhum agente o preenchia. Com `open_p0_count` sempre em zero, o detector era **inalcancavel** — e o modo de falha e o pior tipo, porque quem audita encontra o campo e o finding declarados e conclui que o caso esta coberto.

**O reciproco tambem passa a existir:** `foresight_measures_missing` (`medium`) quando o corpo carrega o par `[foresight, P0/P1/P2]` e o frontmatter nao tem o bloco. Sem ele, a ausencia do bloco continua indistinguivel de *"este artefato nao tem medidas de foresight"* — que e a assinatura de vazio-valido descrita em `_core/EMPTY_EXTRACTION_INVARIANT.md`.
