---
core_artifact_id: "compliance-{domain-id}"
canonical_topic: "compliance"
compliance_doc_kind: "domain"
domain_id: "{um dos 12 domain_id canônicos}"
applicability_status: "{active | not_applicable}"
enrichment_status: "{listed_only | fully_enriched | canonized}"
regime_posture_declared: "{minimo_legal | padrao_mercado | industria_regulada | null}"
created_at: "{ISO-8601}"
last_updated_at: "{ISO-8601}"
briefing_version_at_creation: "{X.Y.Z}"
briefing_version_at_last_update: "{X.Y.Z}"
pointed_from_briefing: false
pointed_from_anchors: []
silence_canonization_alert: false
canonization_alert_extended_until: null
related_lenses: ["lens-20-governance", "lens-28-privacy", "lens-16-risks"]
canonical_description: "{1-2 linhas densas: superfície regulatória coberta por este domínio}"
---

# Compliance — {Título do domínio}

> {Banner de modo: `Modo: list-only — domínio listado a partir do briefing v{X.Y.Z}; obrigações ainda não enriquecidas.` OU `Modo: enrich (fully_enriched) — briefing v{X.Y.Z}.` OU `Canonizado no briefing v{X.Y.Z}.`}

**Aplicabilidade:** {active | not_applicable} — {justificativa em 1 linha; quando `not_applicable`, o documento para aqui e registra só o motivo da avaliação negativa}. **Postura de regime:** {mínimo legal | padrão de mercado | indústria regulada}.

## Função no projeto

{2-4 parágrafos densos: como esta superfície regulatória incide neste sistema real. Ancore cada afirmação num gatilho concreto do produto — um dado coletado, uma jurisdição de operação, um fluxo de dinheiro, uma decisão automatizada, uma fronteira que o dado cruza. Nomeie o regime e o artigo/seção quando o gatilho for inequívoco; quando for inferido, diga que é inferido.}

## Obrigações

### O1 — {Nome curto da obrigação} · [declarado, P0]

- **Obrigação para este projeto:** {1-3 linhas: o que o regime exige, dito no vocabulário deste produto — que dado, que titular, que prazo, que superfície}.
- **Regime & jurisdição:** {ex.: LGPD art. {N} — BR; GDPR Art. {N} — UE; WCAG 2.2 AA via LBI — BR}.
- **Dono downstream:** {quem materializa: `security` D-{N} / `devops` D-{N} / Lente {N} / `content-writing-protocol` F4 (human-gate)}.

### O2 — {Nome curto da obrigação} · [foresight, P1]

- **Obrigação para este projeto:** {1-3 linhas}.
- **Regime & jurisdição:** {...}.
- **Dono downstream:** {...}.

### O{N} — {repetir o cartão denso por obrigação; cobrir também `[foresight, P2]` quando houver}

## Stack bindings

> Preencher **só** quando a stack já foi declarada. Senão, omitir a seção inteira — a obrigação permanece agnóstica e o Stack Gate decide.

- **{tecnologia/provedor declarado}** — {que obrigação deste domínio ele toca e qual evidência ele passa a ter que produzir; o artefato concreto é resolvido na modelagem}.

## Fronteira / dono downstream

- **Esta pasta descreve a OBRIGAÇÃO** — o QUE o regime exige neste domínio.
- **`/security` (Domain 11) implementa a MECÂNICA de proteção** — o COMO: {controles concretos que este domínio aciona}.
- **Lente 20 (Governance) é o lar de MODELAGEM da conformidade** — controle → requisito, RACI, cadência, prova auditável — e consome este documento como **fonte PRIMÁRIA**.
- **A AUTORIA do texto legal** derivado destas obrigações é da **família F4 do `content-writing-protocol`**, com **human-gate obrigatório**; `devops` D-{N} responde pela mecânica operacional, Lente 28 pela base legal/DPIA e Lente 16 pelo risco residual.

## Anti-padrões de compliance possíveis neste projeto

- **{anti-padrão}:** {risco contextualizado — ex.: consentimento agregado num único aceite indivisível; retenção "para sempre" por ausência de decisão; processador contratado sem DPA; log de auditoria mutável pelo próprio operador}. Mitigação geral: {1 linha}.

## Cross-references com outras lentes

- **Lente {N}:** {ponto de cruzamento concreto}.

> Para detalhamento na modelagem (Lente 20 — Governance):
> - {obrigação a converter em controle rastreável com RACI, cadência e evidência auditável especificada}.
> - {foresight-gap P0 a absorver ou diferir explicitamente}.
