---
core_artifact_id: "compliance-obligation-register"
canonical_topic: "compliance"
compliance_doc_kind: "obligation_register"
domain_id: null
enrichment_status: "{fully_enriched | canonized}"
regime_posture_declared: "{minimo_legal | padrao_mercado | industria_regulada}"
created_at: "{ISO-8601}"
last_updated_at: "{ISO-8601}"
briefing_version_at_creation: "{X.Y.Z}"
briefing_version_at_last_update: "{X.Y.Z}"
pointed_from_briefing: false
pointed_from_anchors: []
silence_canonization_alert: false
canonization_alert_extended_until: null
related_lenses: ["lens-20-governance", "lens-28-privacy", "lens-16-risks"]
canonical_description: "Registro cross-domain de obrigações regulatórias com prioridade, dono downstream e evidência exigida."
---

# Registro de Obrigações (cross-domain)

> {Banner de modo: `Modo: enrich (fully_enriched) — materializado a partir do briefing v{X.Y.Z}.` OU `Canonizado no briefing v{X.Y.Z}.`}

> Consolidação plana de **todas** as obrigações espalhadas pelos domínios de `core/compliance/`, para que a Lente 20 (Governance) as converta em controles rastreáveis sem varrer arquivo por arquivo. Cada linha é uma obrigação **do regime**, não um controle — o controle é a resposta que a modelagem dá a ela.

## Obrigações P0 em destaque

> As que travam lançamento. Se uma delas não tiver dono downstream nomeado até o `/readiness launch`, é bloqueio, não pendência — o gate emite `launch_compliance_obligation_unowned` (`critical`, v1.70.0+).

1. **{Obrigação P0}** — {1-2 linhas: o que a lei exige e o que acontece se o produto lançar sem isso}. Dono downstream: {...}.
2. **{Obrigação P0}** — {...}. Dono downstream: {...}.

## Registro completo

| Obrigação | Regime | Domínio | Prioridade | Status | Dono downstream | Evidência exigida |
|-----------|--------|---------|------------|--------|-----------------|-------------------|
| {ex.: base legal declarada por finalidade de tratamento} | {LGPD} | {privacy-data-protection-regimes} | P0 | declarado | {Lente 28 (Privacy)} | {registro de operações de tratamento} |
| {ex.: atendimento a requisição de titular em prazo legal} | {LGPD / GDPR} | {privacy-data-protection-regimes} | P0 | foresight | {`security` D-{N} + Lente 20} | {log de DSR com prazo e desfecho} |
| {ex.: DPA assinado com cada processador} | {GDPR Art. 28} | {third-party-processors-dpa} | P1 | foresight | {`content-writing-protocol` F4 (human-gate)} | {contrato assinado + inventário de subprocessadores} |
| {ex.: contraste e navegação por teclado nas jornadas críticas} | {WCAG 2.2 AA} | {accessibility-inclusion} | P1 | declarado | {Lente 5 (Experience) + Lente 7 (Components)} | {relatório de auditoria de acessibilidade} |
| {ex.: trilha imutável dos eventos regulados} | {—} | {records-evidence-audit-trail} | P2 | foresight | {`devops` D-{N} + Lente 17 (Observability)} | {retenção declarada + prova de imutabilidade} |
| {...} | {...} | {...} | {P0 \| P1 \| P2} | {declarado \| foresight} | {...} | {...} |

> **Status `declarado`** = o briefing (ou um `core/` já canonizado) crava a obrigação. **Status `foresight`** = um compliance counsel sênior a anteciparia, mas nada no briefing a menciona.
> **Dono downstream** é sempre nomeado: `security` D-{N} (mecânica de proteção), `devops` D-{N} (mecânica operacional), Lente {N} (modelagem), `content-writing-protocol` F4 (autoria do texto legal, com human-gate obrigatório). Obrigação sem dono é gap, não linha completa.

## Foresight-gaps P0 não-cravados no briefing

> **Doutrina `foresight-gap-nao-silenciado`.** Estas são obrigações de prioridade P0 que o briefing **não menciona** e que, portanto, ninguém no projeto assumiu ainda. Elas permanecem visíveis aqui até que a **Lente 20 (Governance)** decida explicitamente absorvê-las ou diferi-las com racional registrado.
>
> **A canonização NÃO silencia estes gaps.** Rodar `/canonize core/compliance/` apenas transforma esta pasta em verdade empírica consumida pela modelagem — a lista abaixo continua aberta, e continua sendo lida pelo `/radar` e pelo `/readiness launch` — que emite `launch_compliance_p0_open` (`critical`, v1.70.0+) — até ser fechada na modelagem (Lente 20/28).

- **{gap P0}** — {a obrigação} · {regime} · {domínio} · {por que o briefing não a cobre} · {o que precisa ser decidido para fechá-la}.
- **{gap P0}** — {...}.
