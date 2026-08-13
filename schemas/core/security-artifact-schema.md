# Schema: core/security/ — Security Posture Artifact

**Tipo:** Schema canonico para artefatos materializados pelo agente `briefing-security` em `core/security/`.
**Introduzido em:** v1.27.0
**Consumidor primario:** `briefing-security` (escritor), `lens-16-risks` + `lens-28-privacy` + `lens-20-governance` (leitores quando canonizado), `wave-reviewer` + `spec-reviewer`.
**Skill protocolar:** `skills/security-domains/SKILL.md` (catalogo canonico de 12 dominios de seguranca + escalas).

---

## Header canonico (frontmatter obrigatorio)

Todo arquivo em `core/security/*.md` declara header canonico:

```yaml
---
core_artifact_id: "security-{doc-slug}"        # ex: security-readme, security-data-protection-access-control
canonical_topic: "security"                     # canonical_topic v1.27.0+ (fixo)
security_doc_kind: "readme | threat_model | transversal_invariants | owasp_coverage | posture_decisions | domain"
domain_id: "data-protection-access-control | identity-auth-session | authorization-privilege | secrets-key-management | application-transport-surface | abuse-rate-limit-fraud-dos | payments-financial-integrity | agentic-llm-security | untrusted-input-code-execution | infrastructure-network-resilience | privacy-compliance | observability-audit-incident | null"
applicability_status: "active | partially_applicable | not_applicable" # so docs de dominio (security_doc_kind: domain)
inapplicable_areas: []                          # v1.94.0+ — obrigatorio quando partially_applicable
                                                #   [{area, reason, revisit_when}]
enrichment_status: "listed_only | fully_enriched | canonized"
archetype_identified: "Conversational AI assistant B2C | Agentic workflow automation B2B | Payments-bearing SaaS | Content-delivery product | null"
archetype_rationale: string | null   # v1.100.0+ — obrigatorio quando o valor e `null`

> **`null` com razao vale mais que um enum forcado (v1.100.0+).** Os valores do enum pressupoem, sem excecao, **produto comercial servindo terceiros**. Nao havia valor para software que serve o **proprio operador** — ferramenta interna, sistema de operacao pessoal, automacao de infraestrutura, produto de pesquisa, agente domestico —, e essa familia **nao e exotica: e uma fatia inteira do que se constroi com agentes**.
>
> E o campo nao e decorativo: o passo 4.1 do agente declara que o arquetipo *"informa quais dominios sao tipicamente aplicaveis e a intensidade recomendada"*. Medido: `null` foi escolhido nos **17** artefatos, **apagando o sinal que o proprio agente declara consumir**, e a razao teve de ser registrada em prosa no README porque o schema nao tinha onde.
>
> Preencher o valor mais proximo e **pior**: importa a heuristica errada e o resultado **parece fundamentado**.
>
> Entram `Owner-operated autonomous system` e `Internal tooling / platform` no enum — e, simetricamente ao que a v1.94.0 fez com `inapplicable_areas`, **`null` acompanhado de `archetype_rationale` passa a ser resposta de primeira classe**: enum fechado sobre taxonomia de produtos **envelhece a cada categoria nova**, e a razao e o que o leitor a jusante realmente precisa.

created_at: "ISO-8601"
last_updated_at: "ISO-8601"
briefing_version_at_creation: "X.Y.Z"
briefing_version_at_last_update: "X.Y.Z"
pointed_from_briefing: false                    # vira true apos /canonize core/security/
pointed_from_anchors: []
silence_canonization_alert: false
canonization_alert_extended_until: null
related_lenses: ["lens-16-risks", "lens-28-privacy", "lens-20-governance"]  # minimo lens-16-risks
canonical_description: "{1-2 linhas densas: superficie de seguranca coberta por este doc}"
---
```

> **NOTE:** este header **especializa** `schemas/core/core-artifact-schema.md`. `canonical_topic` e fixo em `security` (nao auto-derivado por subpasta, pois a estrutura e flat). `domain_id` e `null` para os 5 docs globais (readme, posture_decisions, threat_model, transversal_invariants, owasp_coverage); preenchido para docs tematicos (`security_doc_kind: domain`). `posture_decisions` (v1.45.0+) so materializa em modo enrich.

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

## Estrutura canonica da pasta `core/security/`

Estrutura **FLAT** por padrao — um arquivo por dominio aplicavel + 5 globais:

```
core/security/
├── README.md                              # Visao geral (security_doc_kind: readme, domain_id: null)
├── _posture-decisions.md                  # Pre-gate S1-S3 (v1.45.0+, security_doc_kind: posture_decisions, domain_id: null; so em enrich)
├── _threat-model.md                       # Modelo de ameaca do projeto (security_doc_kind: threat_model, domain_id: null)
├── _transversal-invariants.md             # Invariantes de seguranca transversais (security_doc_kind: transversal_invariants, domain_id: null)
├── _owasp-coverage.md                     # Cobertura OWASP Top 10 / ASVS (security_doc_kind: owasp_coverage, domain_id: null)
├── data-protection-access-control.md      # Dominio (security_doc_kind: domain, domain_id: data-protection-access-control)
├── identity-auth-session.md               # Dominio
├── authorization-privilege.md             # Dominio
├── secrets-key-management.md              # Dominio
├── application-transport-surface.md       # Dominio
├── abuse-rate-limit-fraud-dos.md          # Dominio
├── payments-financial-integrity.md        # Dominio
├── agentic-llm-security.md                # Dominio
├── untrusted-input-code-execution.md      # Dominio
├── infrastructure-network-resilience.md   # Dominio
├── privacy-compliance.md                  # Dominio
└── observability-audit-incident.md        # Dominio
```

- **5 docs globais** (`security_doc_kind`: `readme` / `posture_decisions` / `threat_model` / `transversal_invariants` / `owasp_coverage`): `domain_id: null`. Os `_`-prefixados sao agregadores transversais. `posture_decisions` (v1.45.0+) e opcional — so em modo enrich.
- **{domain}.md** (ate 12 possiveis): `security_doc_kind: domain` + `domain_id` do catalogo. Um arquivo por dominio **aplicavel** (docs `not_applicable` podem existir com justificativa, ou ser omitidos).
- **Subpasta `domains/{id}/` OPCIONAL** — materializada **so quando o dominio e muito denso** (heuristica: > ~25 medidas declaradas+foresight). Nesse caso o `{domain}.md` raiz vira indice e os sub-arquivos descem em `domains/{id}/`. Por padrao a estrutura permanece flat.

## Estrutura canonica de um doc de dominio (`{domain}.md`)

```markdown
# Security — {Titulo do dominio}

**Status de enriquecimento:** {listed_only | fully_enriched | canonized}.
**Arquetipo neste projeto:** {nome do arquetipo}.
**Briefing:** v{X.Y.Z}.

## Funcao no projeto

{2-4 paragrafos densos sobre como este dominio de seguranca se manifesta no
sistema real do projeto. Tecnico, denso, sem verbosidade. Ancora cada medida
em uma superficie concreta do produto.}

{Lista densa de MEDIDAS. Cada medida no formato canonico:}

- **{Controle}** — {1-3 linhas: ameaca mitigada + contexto do sistema real} — {superficie} — [declarado|foresight, P0/P1/P2]
- **{Controle}** — {...} — {superficie} — [declarado|foresight, P0/P1/P2]

## Anti-padroes possiveis neste projeto

{Recombinacao cirurgica do catalogo da skill `security-domains` com o contexto
do projeto: erros de implementacao plausiveis dado o arquetipo + superficies.}

## Cross-references com outras lentes

- **Lente {N1}:** {ponto de cruzamento}.
- **Lente {N2}:** {ponto de cruzamento}.

> Para detalhamento na modelagem (Lente {N}): {pontos a destrinchar}.
```

- O campo `{superficie}` ancora a medida num componente real (ex: `endpoint /onboarding`, `tabela chart_payloads`, `chart-scraper-agent`, `PDF delivery`).
- O par `[declarado|foresight, P0/P1/P2]` e **obrigatorio** em toda medida (ver Regras de validacao).

## Escalas canonicas

Reproduzidas da skill `skills/security-domains/SKILL.md` (fonte da verdade taxonomica).

### Priority (`P0/P1/P2`)

| Valor | Definicao |
|-------|-----------|
| `P0` | Critico — exploravel diretamente, perda de dados/fundos/controle, ou exigencia regulatoria Day-1. Bloqueia release se aberto. |
| `P1` | Importante — exposicao material sob condicoes realistas; mitigacao esperada antes de escala, mas nao bloqueia MVP fechado. |
| `P2` | Hardening — defesa em profundidade, reduz raio de impacto ou eleva custo do atacante; oportunista. |

### Status (`declarado/foresight`)

| Valor | Definicao |
|-------|-----------|
| `declarado` | Controle ja afirmado no briefing/core do projeto — o operador o descreveu explicitamente. |
| `foresight` | Controle proposto pelo agente `briefing-security` por inferencia de arquetipo + superficie; ainda nao afirmado pelo operador. Candidato a virar `declarado` via `/evolve-briefing` ou a ser aceito na canonizacao. |

## Regras de validacao

1. **Header canonico obrigatorio** em todo arquivo de `core/security/`.
2. **`domain_id` consistente com o catalogo de 12** (ou `null` para os 5 globais). Renomeacao de `domain_id` = bug bloqueante.
3. **Cada medida marcada `[declarado|foresight, P0/P1/P2]`** — par completo. Medida sem tag = finding `security_measure_untagged` severidade `medium`.
4. **`applicability_status: not_applicable` exige justificativa** no corpo do doc (secao "Funcao no projeto" ou nota dedicada explicando por que o dominio nao se aplica ao arquetipo). Senao bug.
5. **`pointed_from_briefing: true` so apos `/canonize core/security/`.**
6. **Doutrina foresight-gap:** medida `P0` com status `foresight` **nao deve ser silenciada por re-stamp** na canonizacao — `silence_canonization_alert` permanece `false`. Re-stamp de versao que apaga um P0 foresight em aberto = finding `p0_foresight_silenced` severidade `high`. (P0 foresight em aberto e lacuna real, nao ruido.)
7. **`related_lenses[]` minimo `lens-16-risks`** em todo doc de dominio e global.
8. **Globais obrigatorios em modo enrich:** `_threat-model.md` + `_transversal-invariants.md` + `_owasp-coverage.md` devem existir quando `enrichment_status` de qualquer dominio e `fully_enriched`. Ausencia = finding `security_global_missing` severidade `medium`.

## Edges materializados pelo grafo

Quando `briefing-security` aciona `/brain-map rebuild`:

- `core_artifact` node para cada arquivo em `core/security/`.
- `sibling_of` edges entre os 5 globais (README ↔ _posture-decisions ↔ _threat-model ↔ _transversal-invariants ↔ _owasp-coverage).
- **Sem subfolders por padrao** → **sem** `derived_from` edges. `derived_from` so materializa quando um dominio denso ganhou subpasta `domains/{id}/` (sub-arquivos -> `{domain}.md` indice).

Quando `/canonize core/security/` executa:

- `empirical_anchor` edges (forward) de `briefing/parts/{file}.md#secao` -> `core/security/*.md`.
- `empirical_anchor_reverse` edges.
- `references` edges de `lens-16-risks` (e demais `related_lenses`) para os docs de seguranca consumidos.

## Compatibilidade com schemas existentes

Este schema **especializa** `schemas/core/core-artifact-schema.md`:
- Herda todos os campos base.
- Especializa `canonical_topic` para `security` (fixo).
- Adiciona campos especificos: `security_doc_kind`, `domain_id`, `applicability_status`, `enrichment_status`, `archetype_identified`, `canonical_description`.
- Compativel com hook `brain_reverse_link_hook.py`.

## Referencias cruzadas

- **Schema pai:** `schemas/core/core-artifact-schema.md`.
- **Skill protocolar canonica:** `skills/security-domains/SKILL.md` (12 dominios + escalas P0/P1/P2 + declarado/foresight).
- **Agente escritor:** `agents/briefing/briefing-security.md`.
- **Lentes consumidoras primarias:** Lente 16 (Risks), Lente 28 (Privacy), Lente 20 (Governance).
- **Templates:** `templates/core/security-readme.md` + `templates/core/security-domain.md`.
- **Empirical Protocol:** `_core/EMPIRICAL_PROTOCOL.md`.
- **Canonization:** `skills/canonize/SKILL.md`.

## `foresight_measures[]` — herdado do `core-artifact-schema` (v1.102.0+)

Este catalogo produz medidas marcadas `[declarado | foresight]`, entao ele **herda o bloco `foresight_measures[]`** definido em `schemas/core/core-artifact-schema.md`, com os mesmos tres estados (`open` / `modeled` / `propagated`) e a mesma regra de que **estado sem ancora e afirmacao sem lastro**.

**Por que a heranca precisou ser escrita.** A v1.94.0 criou o campo e o detector `silenced_with_open_p0` e **nao os ligou a nenhum produtor**: os quatro schemas especializados nao herdavam o bloco e nenhum agente o preenchia. Com `open_p0_count` sempre em zero, o detector era **inalcancavel** — e o modo de falha e o pior tipo, porque quem audita encontra o campo e o finding declarados e conclui que o caso esta coberto.

**O reciproco tambem passa a existir:** `foresight_measures_missing` (`medium`) quando o corpo carrega o par `[foresight, P0/P1/P2]` e o frontmatter nao tem o bloco. Sem ele, a ausencia do bloco continua indistinguivel de *"este artefato nao tem medidas de foresight"* — que e a assinatura de vazio-valido descrita em `_core/EMPTY_EXTRACTION_INVARIANT.md`.
