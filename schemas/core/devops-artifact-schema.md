# Schema: core/devops/ — DevOps & Delivery Posture Artifact

**Tipo:** Schema canonico para artefatos materializados pelo agente `briefing-devops` em `core/devops/`.
**Introduzido em:** v1.44.0
**Consumidor primario:** `briefing-devops` (escritor), `lens-23-platform` + `lens-25-release` + `lens-17-observability` + `lens-19-cost` (leitores quando canonizado), `wave-reviewer` + `spec-reviewer`, `impl-devops` (materializador) + `impl-reviewer` (fidelidade).
**Skill protocolar:** `skills/devops-delivery-domains/SKILL.md` (catalogo canonico de 12 DevOps Delivery Domains + escalas) + `skills/devops-production-protocol/SKILL.md` (praticas de producao).

---

## Header canonico (frontmatter obrigatorio)

Todo arquivo em `core/devops/*.md` declara header canonico:

```yaml
---
core_artifact_id: "devops-{doc-slug}"          # ex: devops-readme, devops-iac-provisioning-drift
canonical_topic: "devops_architecture"          # canonical_topic v1.44.0+ (fixo)
devops_doc_kind: "readme | pre_gate_decisions | platform_signals | delivery_invariants | pipeline_map | domain"
domain_id: "environment-topology-promotion | source-control-delivery-workflow | build-artifacts-registry | ci-quality-gates | cd-gitops-progressive-delivery | iac-provisioning-drift | runtime-platform-scaling | config-secrets-supply-chain | release-observability-incident | developer-experience-golden-paths | data-lifecycle-operations | cost-guardrails-finops | null"
applicability_status: "active | partially_applicable | not_applicable" # so docs de dominio (devops_doc_kind: domain)
inapplicable_areas: []                          # v1.94.0+ — obrigatorio quando partially_applicable
                                                #   [{area, reason, revisit_when}]
enrichment_status: "listed_only | fully_enriched | canonized"
platform_archetype_declared: "cloud_primitives | managed_paas | hybrid | container_platform | null"
                                                # v1.88.0+ — `null` e INVALIDO em modo `enrich`. O pre-gate D1
                                                # declara-se "bloqueante"; sem esta regra a declaracao era prosa
                                                # sem mecanismo, e um artefato materializado sem arquetipo passava.
                                                # `null` so e legitimo em modo `list` (inventario, sem escrita firme).
binding_status: "non_binding_signal | null"     # non_binding_signal APENAS em platform_signals e pre_gate_decisions
created_at: "ISO-8601"
last_updated_at: "ISO-8601"
briefing_version_at_creation: "X.Y.Z"
briefing_version_at_last_update: "X.Y.Z"
pointed_from_briefing: false                     # vira true apos /canonize core/devops/
pointed_from_anchors: []
silence_canonization_alert: false
canonization_alert_extended_until: null
related_lenses: ["lens-23-platform", "lens-25-release"]  # minimo lens-23-platform + lens-25-release
canonical_description: "{1-2 linhas densas: superficie de entrega coberta por este doc}"
---
```

> **NOTE:** este header **especializa** `schemas/core/core-artifact-schema.md`. `canonical_topic` e fixo em `devops_architecture` (nao auto-derivado por subpasta, pois a estrutura e flat; o hook `brain_reverse_link_hook.py` remapeia `devops` -> `devops_architecture` via `CANONICAL_TOPIC_REMAP`). `domain_id` e `null` para os 5 docs globais (readme, pre_gate_decisions, platform_signals, delivery_invariants, pipeline_map); preenchido para docs tematicos (`devops_doc_kind: domain`). `binding_status: non_binding_signal` so em `platform_signals` e `pre_gate_decisions`.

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

## Estrutura canonica da pasta `core/devops/`

Estrutura **FLAT** por padrao — um arquivo por dominio aplicavel + 5 globais:

```
core/devops/
├── README.md                              # Visao geral (devops_doc_kind: readme, domain_id: null)
├── _decisions-pre-gate.md                 # Registro D1-D5 (devops_doc_kind: pre_gate_decisions, binding_status: non_binding_signal)
├── _platform-signals.md                   # Sinais de stack nao-vinculantes (devops_doc_kind: platform_signals, binding_status: non_binding_signal)
├── _delivery-invariants.md                # Invariantes de entrega transversais (devops_doc_kind: delivery_invariants)
├── _pipeline-map.md                       # Mapa macro do fluxo de entrega (devops_doc_kind: pipeline_map)
├── environment-topology-promotion.md      # Dominio (devops_doc_kind: domain)
├── source-control-delivery-workflow.md    # Dominio
├── build-artifacts-registry.md            # Dominio
├── ci-quality-gates.md                    # Dominio
├── cd-gitops-progressive-delivery.md      # Dominio
├── iac-provisioning-drift.md              # Dominio
├── runtime-platform-scaling.md            # Dominio
├── config-secrets-supply-chain.md         # Dominio
├── release-observability-incident.md      # Dominio
├── developer-experience-golden-paths.md   # Dominio
├── data-lifecycle-operations.md           # Dominio
└── cost-guardrails-finops.md              # Dominio
```

- **5 docs globais** (`devops_doc_kind`: `readme` / `pre_gate_decisions` / `platform_signals` / `delivery_invariants` / `pipeline_map`): `domain_id: null`. Os `_`-prefixados sao agregadores transversais.
- **{domain}.md** (ate 12 possiveis): `devops_doc_kind: domain` + `domain_id` do catalogo. Um arquivo por dominio **aplicavel**.
- **Subpasta `domains/{id}/` OPCIONAL** — materializada **so quando o dominio e muito denso** (heuristica: > ~25 medidas). Por padrao a estrutura permanece flat.
- Em modo `list`, `_decisions-pre-gate.md` e `_platform-signals.md` NAO sao materializados (o pre-gate so roda em enrich).

## Estrutura canonica de um doc de dominio (`{domain}.md`)

```markdown
# DevOps — {Titulo do dominio}

**Status de enriquecimento:** {listed_only | fully_enriched | canonized}.
**Arquetipo de plataforma neste projeto:** {cloud primitives | managed PaaS | hybrid | container platform}.
**Briefing:** v{X.Y.Z}.

## Funcao no projeto

{2-4 paragrafos densos sobre como este dominio de entrega se manifesta no
sistema real do projeto. Tecnico, denso, sem verbosidade.}

{Lista densa de MEDIDAS. Cada medida no formato canonico:}

- **{Pratica}** — {1-3 linhas: risco de entrega mitigado + contexto do sistema real} — {superficie/ambiente} — [declarado|foresight, P0/P1/P2]

## Stack bindings  {so quando plataforma declarada}

- **{ferramenta declarada}** — {como instancia as medidas deste dominio; literal exato resolvido via Context7 na implementacao}.

## Anti-padroes possiveis neste projeto

{Recombinacao cirurgica do catalogo da skill `devops-delivery-domains` com o contexto.}

## Cross-references com outras lentes

- **Lente {N1}:** {ponto de cruzamento}.

> Para detalhamento na modelagem (Lente {N}): {pontos a destrinchar}.
```

- O campo `{superficie/ambiente}` ancora a medida num componente real (ex: `ambiente staging`, `workflow de deploy`, `modulo IaC de rede`, `pipeline de CI`).
- O par `[declarado|foresight, P0/P1/P2]` e **obrigatorio** em toda medida.

## Escalas canonicas

Reproduzidas da skill `skills/devops-delivery-domains/SKILL.md` (fonte da verdade taxonomica).

### Priority (`P0/P1/P2`)

| Valor | Definicao |
|-------|-----------|
| `P0` | Critico — entrega insegura ou irreversivel (deploy sem rollback em servico critico, secret em claro no pipeline, migracao breaking, long-lived key no CI, ClickOps em prod). Bloqueia producao se aberto. |
| `P1` | Importante — lacuna seria de entrega sem catastrofe imediata (sem canary em risco medio, sem drift detection, CI sem cache). Resolver antes de escala. |
| `P2` | Hardening — robustez incremental (golden path faltante, cost tagging parcial, DORA nao-instrumentado). Oportunista. |

### Status (`declarado/foresight`)

| Valor | Definicao |
|-------|-----------|
| `declarado` | Medida ja afirmada no briefing/core do projeto — o operador a descreveu explicitamente. |
| `foresight` | Medida proposta pelo agente `briefing-devops` por inferencia de arquetipo de plataforma + superficie de entrega; ainda nao afirmada. Candidato a virar `declarado` via `/evolve-briefing` ou aceito na canonizacao. |

## `signal_class` (em `_platform-signals.md`)

| Valor | Semantica no Stack Gate |
|-------|-------------------------|
| `operator_selected` | O operador escolheu explicitamente esta stack no pre-gate. O Stack Gate a apresenta como **opcao principal/recomendacao default** da categoria; so diverge se o operador contrariar explicitamente no gate. |
| `mentioned` | A stack foi citada como ideia/tendencia. Entrada ponderada pelo Stack Gate, que pode divergir com racional. |

Ambos com `binding_status: non_binding_signal` — o Stack Gate (Onda 7-8) e o unico ponto de congelamento.

## Regras de validacao

1. **Header canonico obrigatorio** em todo arquivo de `core/devops/`.
2. **`domain_id` consistente com o catalogo de 12** (ou `null` para os 5 globais). Renomeacao de `domain_id` = bug bloqueante.
3. **Cada medida marcada `[declarado|foresight, P0/P1/P2]`** — par completo. Medida sem tag = finding `devops_measure_untagged` severidade `medium`.
4. **`applicability_status: not_applicable` exige justificativa** no corpo do doc. Senao bug.
5. **`pointed_from_briefing: true` so apos `/canonize core/devops/`.**
6. **Doutrina foresight-gap:** medida `P0` com status `foresight` **nao deve ser silenciada por re-stamp** na canonizacao — `silence_canonization_alert` permanece `false`. Re-stamp que apaga um P0 foresight em aberto = finding `p0_foresight_silenced` severidade `high`.
7. **`related_lenses[]` minimo `lens-23-platform` + `lens-25-release`** em todo doc de dominio e global.
8. **Globais obrigatorios em modo enrich:** `_decisions-pre-gate.md` + `_platform-signals.md` + `_delivery-invariants.md` + `_pipeline-map.md` devem existir quando `enrichment_status` de qualquer dominio e `fully_enriched`. Ausencia = finding `devops_global_missing` severidade `medium`.
9. **D1 (arquetipo de plataforma) obrigatorio em enrich.** `_decisions-pre-gate.md` sem D1 respondido = finding `devops_pre_gate_incomplete` severidade `high` (o enrich nao deveria ter prosseguido).
10. **`binding_status: non_binding_signal` obrigatorio** em `platform_signals` e `pre_gate_decisions`. Sinal sem esse marcador = bug (risco de o Stack Gate tratar como decisao).

## Edges materializados pelo grafo

Quando `briefing-devops` aciona `/brain-map rebuild`:

- `core_artifact` node para cada arquivo em `core/devops/`.
- `derived_from` edges: cada `{domain}.md` -> globais (`_delivery-invariants.md`, `_pipeline-map.md`).
- `sibling_of` edges entre arquivos da mesma pasta.
- **Sem** `empirical_anchor` ate canonizacao via `/canonize core/devops/`.

Quando `/canonize core/devops/` executa:

- `empirical_anchor` edges (forward) de `briefing/parts/{file}.md#secao` -> `core/devops/*.md`.
- `empirical_anchor_reverse` edges.
- `references` edges de `lens-23-platform` + `lens-25-release` (primarias) + `related_lenses` para os docs consumidos.
- O `_platform-signals.md` canonizado torna-se sinal consultavel pelo `gate-stack` (`binding_status: non_binding_signal`; `signal_class` governa a semantica).

## Compatibilidade com schemas existentes

Este schema **especializa** `schemas/core/core-artifact-schema.md`:
- Herda todos os campos base.
- Especializa `canonical_topic` para `devops_architecture` (fixo).
- Adiciona campos especificos: `devops_doc_kind`, `domain_id`, `applicability_status`, `enrichment_status`, `platform_archetype_declared`, `binding_status`, `canonical_description`. `signal_class` por linha de tabela em `_platform-signals.md`.
- Compativel com hook `brain_reverse_link_hook.py` (remap `devops` -> `devops_architecture`).

## Referencias cruzadas

- **Schema pai:** `schemas/core/core-artifact-schema.md`.
- **Skill protocolar canonica:** `skills/devops-delivery-domains/SKILL.md` (12 dominios + escalas) + `skills/devops-production-protocol/SKILL.md`.
- **Agente escritor:** `agents/briefing/briefing-devops.md`.
- **Agente materializador:** `agents/implementing/impl-devops.md`.
- **Lentes consumidoras primarias:** Lente 23 (Platform), Lente 25 (Release).
- **Templates:** `templates/core/devops-readme.md` + `templates/core/devops-domain.md` + `templates/core/devops-platform-signals.md` + `templates/core/devops-pre-gate.md`.
- **Empirical Protocol:** `_core/EMPIRICAL_PROTOCOL.md`.
- **Canonization:** `skills/canonize/SKILL.md`.

## `foresight_measures[]` — herdado do `core-artifact-schema` (v1.102.0+)

Este catalogo produz medidas marcadas `[declarado | foresight]`, entao ele **herda o bloco `foresight_measures[]`** definido em `schemas/core/core-artifact-schema.md`, com os mesmos tres estados (`open` / `modeled` / `propagated`) e a mesma regra de que **estado sem ancora e afirmacao sem lastro**.

**Por que a heranca precisou ser escrita.** A v1.94.0 criou o campo e o detector `silenced_with_open_p0` e **nao os ligou a nenhum produtor**: os quatro schemas especializados nao herdavam o bloco e nenhum agente o preenchia. Com `open_p0_count` sempre em zero, o detector era **inalcancavel** — e o modo de falha e o pior tipo, porque quem audita encontra o campo e o finding declarados e conclui que o caso esta coberto.

**O reciproco tambem passa a existir:** `foresight_measures_missing` (`medium`) quando o corpo carrega o par `[foresight, P0/P1/P2]` e o frontmatter nao tem o bloco. Sem ele, a ausencia do bloco continua indistinguivel de *"este artefato nao tem medidas de foresight"* — que e a assinatura de vazio-valido descrita em `_core/EMPTY_EXTRACTION_INVARIANT.md`.
