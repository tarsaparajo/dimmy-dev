---
core_artifact_id: "compliance-readme"
canonical_topic: "compliance"
compliance_doc_kind: "readme"
domain_id: null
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
canonical_description: "{1-2 linhas densas: postura regulatória e de conformidade transversal do projeto}"
---

# Regulatory & Compliance Posture — {Nome do Projeto}

> {Banner de modo: `Modo: list-only — materializado a partir do briefing v{X.Y.Z}; domínios listados com aplicabilidade decidida, obrigações ainda não enriquecidas.` OU `Modo: enrich (fully_enriched) — materializado a partir do briefing v{X.Y.Z}.` OU `Canonizado no briefing v{X.Y.Z}.`}

## Propósito

Esta pasta consolida **o que os regimes regulatórios exigem deste produto** — a obrigação, nunca a mecânica que a cumpre. Escrita sob a ótica de um compliance & privacy counsel sênior que leu o produto inteiro: quais leis incidem, por qual gatilho concreto, sobre quais domínios, com que prova exigida, e o que ainda não está cravado no briefing. {1-2 linhas: a leitura regulatória específica deste produto — o que ele coleta, onde opera, quem são os titulares, que decisão automatizada toma, que dinheiro movimenta.}

## Arquétipo regulatório detectado

**{produto sem superfície regulada relevante | produto com dados pessoais em escala | comércio ao consumidor | setor regulado (financeiro/pagamentos ou saúde) | plataforma com decisão algorítmica | multi-jurisdicional com transferência internacional}** — {1-2 linhas: o que no produto define o arquétipo}.

## Resumo das decisões de postura (pré-gate C1-C3 — leve e não-bloqueante, "captura, não pergunta"; registro completo em `_posture-decisions.md`)

| Decisão | Escolha | Quem decidiu |
|---------|---------|--------------|
| C1 — Jurisdições e mercados-alvo | {jurisdições incidentes + setor de atuação} | {operador \| agente-default} |
| C2 — Postura de regime | {mínimo legal \| padrão de mercado \| indústria regulada} | {operador \| agente-default} |
| C3 — Ambição de evidência/auditabilidade | {registro básico \| trilha auditável \| certification-ready} | {operador \| agente-default} |

## Insumos transversais consumidos

- **core/product-vision/** — {que titulares, mercados e promessas ao usuário o produto assume}.
- **core/architecture-vision/** — {onde o dado nasce, onde repousa, que fronteira cruza}.
- **core/harness/** — {componente agêntico: decisão automatizada, corpora, memória — gatilho de AI governance}.
- **core/system-planes/** — {planes que cruzam fronteira de confiança ou de território}.
- **core/data-vision/** — {retenção/tiering, proveniência de corpora, datasets com dado pessoal}.
- **core/devops/** — {região de execução, residência de backup, trilha de promoção auditável}.
- **core/brand/ + core/wireframes/** — {quando existem: superfícies onde consentimento, aviso legal e acessibilidade são visíveis ao usuário}.

## Índice — documentos globais

| Doc | Tema |
|-----|------|
| `_posture-decisions.md` | Registro do pré-gate C1-C3 — jurisdições, postura de regime, ambição de evidência |
| `_regime-map.md` | Matriz regime × jurisdição × aplicabilidade × domínios afetados × gatilho no produto |
| `_obligation-register.md` | Registro cross-domain de obrigações com prioridade, dono downstream e evidência exigida |

## Domínios de compliance

> Domínio marcado `não` **não é omitido**: nasce com `applicability_status: not_applicable` e justificativa, para que a modelagem saiba que foi avaliado e descartado conscientemente.

| # | Domínio | Aplicável? | Evidência / Justificativa |
|---|---------|-----------|---------------------------|
| 1 | regulatory-landscape-jurisdictions | {sim/não} | {citação do briefing/core OU justificativa} |
| 2 | privacy-data-protection-regimes | {sim/não} | {...} |
| 3 | cross-border-transfer-residency | {sim/não} | {...} |
| 4 | records-evidence-audit-trail | {sim/não} | {...} |
| 5 | third-party-processors-dpa | {sim/não} | {...} |
| 6 | accessibility-inclusion | {sim/não} | {...} |
| 7 | consumer-protection-commerce | {sim/não} | {condicional — só quando há venda/assinatura ao consumidor} |
| 8 | sector-financial-payments | {sim/não} | {condicional — só quando há movimentação financeira/cartão} |
| 9 | sector-health | {sim/não} | {condicional — só quando há dado de saúde} |
| 10 | ai-governance-algorithmic-accountability | {sim/não} | {condicional — só quando há decisão automatizada/modelo} |
| 11 | tax-fiscal-invoicing | {sim/não} | {condicional — só quando há emissão fiscal} |
| 12 | certifications-attestations | {sim/não} | {condicional — só quando há exigência contratual de atestado} |

## Fronteira — quem owna o que downstream

- **`/compliance` descreve a OBRIGAÇÃO** — o QUE o regime exige deste produto, com gatilho, jurisdição e prova esperada.
- **`/security` (Domain 11) implementa a MECÂNICA de proteção** — o COMO: criptografia, isolamento de tenant, RLS, retenção técnica, DSR pipeline.
- **Lente 20 (Governance) é o lar de MODELAGEM da conformidade** — controle → requisito, RACI, cadência, prova auditável — e consome `core/compliance/` como **fonte PRIMÁRIA**.
- **A AUTORIA do texto legal** (termos, política de privacidade, avisos de consentimento) é da **família F4 do `content-writing-protocol`**, com **human-gate obrigatório**. Esta pasta nunca redige a peça legal — declara que ela é exigida e por quê. Já `/devops` materializa a mecânica operacional (região, retenção de backup, trilha de promoção), a **Lente 28 (Privacy)** modela DPIA, base legal e consentimento, e a **Lente 16 (Risks)** absorve o risco regulatório residual.

## Foresight-gaps abertos (P0 não-cravados)

- {gap P0 foresight — obrigação que um counsel sênior anteciparia e que o briefing não crava; permanece rastreável até a Lente 20 fechá-la (doutrina `foresight-gap-nao-silenciado`)}.

## Canonização

Esta pasta nasce **pre-canonical** (`pointed_from_briefing: false`). Para canonizar: rodar `/canonize core/compliance/` quando os domínios estabilizarem — a partir daí a **Lente 20 (Governance)** a consome como verdade empírica primária, com as Lentes 28 e 16 como consumidoras secundárias.
