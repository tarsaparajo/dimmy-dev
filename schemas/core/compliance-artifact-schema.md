# Schema: core/compliance/ — Regulatory & Compliance Posture Artifact

**Tipo:** Schema canonico para artefatos materializados pelo agente `briefing-compliance` em `core/compliance/`.
**Introduzido em:** v1.68.0
**Consumidor primario:** `briefing-compliance` (escritor), `lens-20-governance` (leitor primario quando canonizado — o lar de modelagem da conformidade), `lens-28-privacy` + `lens-16-risks` + `lens-03-data` + `lens-26-analytics` + `lens-29-content` (leitores secundarios), `briefing-security` (leitor reciproco — minera C1 no pre-gate S1 e o `_obligation-register.md` no Domain 11), `wave-reviewer` + `spec-reviewer`, `impl-backend`/`impl-executor` (consumo) + `impl-reviewer` (fidelidade).
**Skill protocolar:** `skills/compliance-domains/SKILL.md` (catalogo canonico de 12 Compliance Domains + escalas + doutrina de fronteira) + `skills/compliance-production-protocol/SKILL.md` (repertorio de producao).

---

## Header canonico (frontmatter obrigatorio)

```yaml
---
core_artifact_id: "compliance-{doc-slug}"        # ex: compliance-readme, compliance-privacy-data-protection-regimes
canonical_topic: "compliance"                    # fixo — pasta == canonico, SEM remap (como security/council)
compliance_doc_kind: "readme | posture_decisions | regime_map | obligation_register | domain"
domain_id: "regulatory-landscape-jurisdictions | privacy-data-protection-regimes | cross-border-transfer-residency | records-evidence-audit-trail | third-party-processors-dpa | accessibility-inclusion | consumer-protection-commerce | sector-financial-payments | sector-health | ai-governance-algorithmic-accountability | tax-fiscal-invoicing | certifications-attestations | null"
applicability_status: "active | partially_applicable | not_applicable"  # so docs de dominio (compliance_doc_kind: domain)
inapplicable_areas: []                          # v1.94.0+ — obrigatorio quando partially_applicable
                                                #   [{area, reason, revisit_when}]
enrichment_status: "listed_only | fully_enriched | canonized"
regime_posture_declared: "minimo_legal | padrao_mercado | industria_regulada | null"   # C2 do pre-gate
created_at: "ISO-8601"
last_updated_at: "ISO-8601"
briefing_version_at_creation: "X.Y.Z"
briefing_version_at_last_update: "X.Y.Z"
pointed_from_briefing: false                     # vira true apos /canonize core/compliance/
pointed_from_anchors: []
silence_canonization_alert: false
canonization_alert_extended_until: null
related_lenses: ["lens-20-governance", "lens-28-privacy", "lens-16-risks"]  # minimo lens-20-governance
canonical_description: "{1-2 linhas densas: superficie regulatoria coberta por este doc}"
---
```

> **NOTE:** especializa `schemas/core/core-artifact-schema.md`. `canonical_topic` fixo em `compliance` — a pasta `compliance/` mapeia diretamente para o canonico `compliance`, **sem entrada em `CANONICAL_TOPIC_REMAP`** (`hooks/brain_reverse_link_hook.py`), como `security` e `council`. `domain_id` e `null` para os 4 docs globais (readme, posture_decisions, regime_map, obligation_register); preenchido para docs tematicos (`compliance_doc_kind: domain`). `posture_decisions` so materializa em enrich. Os campos de reconciliacao de branch (`refreshed_by_branch`, `refresh_pending_merge`, `track_origin`) sao herdados do schema pai e aplicam-se normalmente quando a capacidade re-roda em contexto de branch (`_core/ACTIVE_TRACK_RESOLUTION.md` §4.8).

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

## Estrutura canonica da pasta `core/compliance/`

Estrutura **FLAT** — um arquivo por dominio aplicavel + 4 globais:

```
core/compliance/
├── README.md                                    # Visao geral (compliance_doc_kind: readme, domain_id: null)
├── _posture-decisions.md                        # Pre-gate C1-C3 (compliance_doc_kind: posture_decisions; so em enrich)
├── _regime-map.md                               # Regime x jurisdicao x aplicabilidade x dominios x gatilho (compliance_doc_kind: regime_map)
├── _obligation-register.md                      # Registro cross-domain com dono downstream (compliance_doc_kind: obligation_register)
├── regulatory-landscape-jurisdictions.md        # Dominio (compliance_doc_kind: domain)
├── privacy-data-protection-regimes.md           # Dominio
├── cross-border-transfer-residency.md           # Dominio
├── records-evidence-audit-trail.md              # Dominio
├── third-party-processors-dpa.md                # Dominio
├── accessibility-inclusion.md                   # Dominio
├── consumer-protection-commerce.md              # Dominio [CONDICIONAL]
├── sector-financial-payments.md                 # Dominio [CONDICIONAL]
├── sector-health.md                             # Dominio [CONDICIONAL]
├── ai-governance-algorithmic-accountability.md  # Dominio [CONDICIONAL]
├── tax-fiscal-invoicing.md                      # Dominio [CONDICIONAL]
└── certifications-attestations.md               # Dominio [CONDICIONAL]
```

- **4 docs globais** (`compliance_doc_kind`: `readme` / `posture_decisions` / `regime_map` / `obligation_register`): `domain_id: null`.
- **{domain}.md** (ate 12): `compliance_doc_kind: domain` + `domain_id` do catalogo. Um por dominio **aplicavel**.
- **Subpasta `domains/{id}/` OPCIONAL** so quando denso. Em modo `list`, `_posture-decisions.md` NAO e materializado.

## Estrutura canonica de um doc de dominio (`{domain}.md`)

```markdown
# Compliance — {Titulo do dominio}

**Status de enriquecimento:** {listed_only | fully_enriched | canonized}.
**Postura de regime neste projeto:** {minimo_legal | padrao_mercado | industria_regulada}.
**Briefing:** v{X.Y.Z}.

> Este documento descreve **obrigacoes** na altitude de engenharia de produto. **Nao e aconselhamento juridico** — a validacao juridica e humana e externa.

## Funcao no projeto

{2-4 paragrafos densos sobre como este corpo de obrigacoes incide sobre o sistema real.}

## Obrigacoes

### {enunciado da obrigacao}  `[declarado|foresight, P0]`

**Obrigacao para este projeto:** {1-3 linhas contextualizadas ao fluxo/dado/superficie real}.
**Regime & jurisdicao:** {norma, jurisdicao, gatilho concreto que a faz incidir}.
**Dono downstream:** {security dominio N | devops | data-vision | Lente N | content-writing-protocol F4 | processo humano}.
**Evidencia exigida:** {o que provaria o cumprimento}.

## Stack bindings  {so quando stack declarada}

- **{ferramenta}** — {que dever instancia; artefato concreto resolvido na modelagem}.

## Fronteira / dono downstream

- {qual capacidade/lente materializa — nunca re-materializado aqui}.

## Anti-padroes de compliance possiveis neste projeto

## Cross-references com outras lentes

> Para detalhamento na modelagem (Lente 20 — Governance): {pontos a destrinchar}.
```

- O par `[declarado|foresight, P0/P1/P2]` e **obrigatorio** em toda obrigacao.
- O campo **Dono downstream** e **obrigatorio** em toda obrigacao — e o mecanismo estrutural anti-duplicacao.

**`owner_class` — dono NOMEADO nao e dono ACIONAVEL (v1.126.0+).** Ao lado do `Dono downstream` em prosa, toda obrigacao declara a **classe** do dono:

```yaml
owner_class: modeling | slice | operator | external
```

**Por que o campo em prosa nao basta, e por que isto nao e o mesmo que "obrigacao sem dono".** O plugin ja tem `launch_compliance_obligation_unowned` (`critical`) — *"obrigacao P0 sem dono e obrigacao que ninguem cumpre"* —, e ele **nao cobre este caso, porque aqui TODAS tem dono**.

Medido num registro que cumpria com rigor o proprio invariante — **0 de 104 obrigacoes sem dono**, verificado independentemente —, triando as **40 obrigacoes P0** pela NATUREZA do dono:

| pilha | n | quem pode fechar |
|---|---:|---|
| **A** | **21** | lente de modelagem e/ou fatia SDD — **o pipeline fecha** |
| **B** | **19** | `humano`, `operador`, `humano (contador)` — assinar um DPA, designar representante legal, nomear DPO, enquadrar payout, definir regime tributario |

**Quase metade das obrigacoes P0 tinha dono que nenhuma lente e nenhuma fatia pode executar** — e o `/readiness launch` contava **as duas pilhas juntas**, emitindo `launch_compliance_p0_open` (`critical`) sobre a soma.

O campo era **prosa livre** (`"**humano** + Lente 20 + F4-CWP"`): nao e enum, nao resolve para uma fase, e **nao distingue "a Lente 20 fecha isto" de "alguem precisa assinar um contrato"**.

> Um gate que bloqueia go-live por 19 obrigacoes cujo cumprimento e um **ato juridico** ensina o operador a usar override **por habito** — e o override por habito desativa o gate para as 21 que o pipeline realmente deveria fechar. O plugin escreveu esta exata cadeia causal na doutrina das duas contagens (v1.98.0), sobre achados. **Nao a aplicara a obrigacoes.**

**Regra:** o `/readiness` reporta as duas pilhas **separadas** e **so bloqueia pela que o pipeline pode fechar**. As demais entram como **pre-condicao de negocio declarada**, que e o que sao. `operator` e `external` sao os mesmos valores que entraram no enum de `owner_phase` na v1.121.0 — *nao sao fases da pipeline*.


## Escalas canonicas

Reproduzidas da skill `skills/compliance-domains/SKILL.md` §4.

### Priority (`P0/P1/P2`)

| Valor | Definicao |
|-------|-----------|
| `P0` | Critico — dever cujo descumprimento gera exposicao imediata: tratamento sem base legal, direito do titular inatendivel, dado em jurisdicao proibida, operacao regulada sem habilitacao, receita sem documento fiscal, decisao automatizada de alto risco sem revisao. Bloqueia lancamento. |
| `P1` | Alto — dever exigivel cujo descumprimento e serio mas nao imediato (evidencia fraca, DPA pendente com fornecedor secundario, acessibilidade parcial em fluxo nao-critico). Resolver antes de escala. |
| `P2` | Medio / maturidade — robustez da conformidade (ROPA automatizado, cadencia de revisao, preparo de certificacao futura, documentacao de vies). |

### Status (`declarado/foresight`)

| Valor | Definicao |
|-------|-----------|
| `declarado` | Obrigacao ja cravada no briefing/core. |
| `foresight` | Obrigacao proposta pelo agente a partir de um gatilho concreto do produto. |

## Regras de validacao

1. **Header canonico obrigatorio** em todo arquivo.
2. **`domain_id` consistente com o catalogo de 12** (ou `null` para os 4 globais). Renomeacao = drift.
3. **Cada obrigacao marcada `[declarado|foresight, P0/P1/P2]`.** Sem tag = finding `compliance_obligation_untagged` (medium).
4. **Cada obrigacao com dono downstream declarado.** Obrigacao orfa = finding `unowned_compliance_obligation` (`high`; `critical` quando a obrigacao e P0) — e lacuna, nao registro.
5. **`applicability_status: not_applicable` exige justificativa** no corpo, e — quando houver — o limiar futuro que ativaria o dominio.
6. **`pointed_from_briefing: true` so apos `/canonize core/compliance/`.** Edicao manual = `unauthorized_canonization` (critical), conforme `skills/canonize/SKILL.md`.
7. **Doutrina foresight-gap:** P0 `foresight` nao silenciado por re-stamp; `silence_canonization_alert` permanece `false` ate a modelagem cobrir o gap e propaga-lo ao briefing. Apagar P0 foresight aberto = `foresight_gap_silenced` (critical).
8. **`related_lenses[]` minimo `lens-20-governance`** (a lente primaria, lar de modelagem da conformidade).
9. **Globais obrigatorios em enrich:** `_regime-map.md` + `_obligation-register.md` (+ `_posture-decisions.md`) quando `enrichment_status` de qualquer dominio e `fully_enriched`. Ausencia = `compliance_global_missing` (medium).
10. **`_obligation-register.md` obrigatorio em enrich.** E o contrato anti-duplicacao — ausencia = finding `compliance_obligation_register_missing` (high), pois sem ele nenhuma obrigacao tem dono rastreavel e a capacidade regride a uma camada de medidas duplicadas.
11. **Aviso de nao-aconselhamento-juridico obrigatorio** no `README.md` e em cada `{domain}.md`.

## Edges materializados pelo grafo

Quando `briefing-compliance` aciona `/brain-map rebuild`:
- `core_artifact` node por arquivo em `core/compliance/`.
- `derived_from`: cada `{domain}.md` -> globais (`_regime-map.md`, `_obligation-register.md`).
- `sibling_of` entre arquivos da mesma pasta.
- **Sem** `empirical_anchor` ate canonizacao.

Quando `/canonize core/compliance/` executa:
- `empirical_anchor` forward + reverse.
- `references` edges de `lens-20-governance` (primaria) + `related_lenses` para os docs consumidos.
- Consumo reciproco: `briefing-security` declara `references` para `_posture-decisions.md` (C1) + `_regime-map.md` + `_obligation-register.md`.

## Compatibilidade

Especializa `schemas/core/core-artifact-schema.md`: herda os campos base (incluindo `refreshed_by_branch` / `refresh_pending_merge` / `track_origin`); `canonical_topic` fixo `compliance`; adiciona `compliance_doc_kind`, `domain_id`, `applicability_status`, `enrichment_status`, `regime_posture_declared`, `canonical_description`. Compativel com o hook **sem remap** (pasta == canonical_topic).

Fronteira de schema com `schemas/core/security-artifact-schema.md`: os dois coexistem sem sobreposicao — `security_doc_kind: domain` + `domain_id: privacy-compliance` carrega a **mecanica de protecao**; `compliance_doc_kind: domain` + `domain_id: privacy-data-protection-regimes` carrega **a obrigacao**. Ambos podem existir simultaneamente e se referenciam.

## Referencias cruzadas

- **Schema pai:** `schemas/core/core-artifact-schema.md`.
- **Schema irmao (mecanica de protecao):** `schemas/core/security-artifact-schema.md`.
- **Skill protocolar canonica:** `skills/compliance-domains/SKILL.md`.
- **Skill protocolar de producao:** `skills/compliance-production-protocol/SKILL.md`.
- **Agente escritor:** `agents/briefing/briefing-compliance.md`.
- **Lente consumidora primaria:** Lente 20 (Governance, Onda 1) — o lar de modelagem da conformidade. Secundarias: Lentes 28 (Privacy), 16 (Risks), 3 (Data), 26 (Analytics), 29 (Content).
- **Templates:** `templates/core/compliance-{readme,domain,posture-decisions,regime-map,obligation-register}.md`.
- **Empirical Protocol:** `_core/EMPIRICAL_PROTOCOL.md`. **Canonization:** `skills/canonize/SKILL.md`.

## `foresight_measures[]` — herdado do `core-artifact-schema` (v1.102.0+)

Este catalogo produz medidas marcadas `[declarado | foresight]`, entao ele **herda o bloco `foresight_measures[]`** definido em `schemas/core/core-artifact-schema.md`, com os mesmos tres estados (`open` / `modeled` / `propagated`) e a mesma regra de que **estado sem ancora e afirmacao sem lastro**.

**Por que a heranca precisou ser escrita.** A v1.94.0 criou o campo e o detector `silenced_with_open_p0` e **nao os ligou a nenhum produtor**: os quatro schemas especializados nao herdavam o bloco e nenhum agente o preenchia. Com `open_p0_count` sempre em zero, o detector era **inalcancavel** — e o modo de falha e o pior tipo, porque quem audita encontra o campo e o finding declarados e conclui que o caso esta coberto.

**O reciproco tambem passa a existir:** `foresight_measures_missing` (`medium`) quando o corpo carrega o par `[foresight, P0/P1/P2]` e o frontmatter nao tem o bloco. Sem ele, a ausencia do bloco continua indistinguivel de *"este artefato nao tem medidas de foresight"* — que e a assinatura de vazio-valido descrita em `_core/EMPTY_EXTRACTION_INVARIANT.md`.
