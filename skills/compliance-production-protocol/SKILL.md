---
name: compliance-production-protocol
description: "Skill protocolar canônica (v1.68.0+) — protocolo de engenharia para materializar em produção a obrigação regulatória declarada em `core/compliance/`: consent e bases legais (consentimento granular registrado, revogável e tecnicamente aplicado, base legal por finalidade como campo de primeira classe, CMP/consent strings, propagação ao pipeline, consent de menor, revogação com efeito real), DSR e RTBF (DSAR ponta a ponta, portabilidade legível por máquina, apagamento com propagação a réplicas/backups/caches/índices/warehouse/embeddings/logs, verificação de identidade do titular, SLA legal por regime), evidência auditável e records (evento regulado como evidência distinta de log operacional, ROPA vivo, retention schedule e a tensão com o RTBF, tamper-evidence como requisito, prontidão para auditoria), residency e transferência internacional (residency derivada do regime, SCCs/adequação/BCRs, o mapa de onde o dado realmente repousa e transita incluindo CDN/backups/provedores de modelo, a transferência invisível via terceiro) e terceiros/DPA/vendor compliance (DPAs, inventário vivo de sub-processadores, vendor assessment proporcional, certificação herdada e seus limites, cadeia de notificação de breach, saída na terminação). Como os protocolos irmãos devops/security (e diferente de harness/system-planes, agnósticos de framework), este PERMITE literais de padrão — nomes de regime (LGPD, GDPR, CCPA/CPRA, HIPAA, PCI-DSS, SOC 2, ISO-27001, EU AI Act), padrões de consent (IAB TCF), instrumentos de transferência (SCCs, BCRs) — com a redação e a sintaxe exatas resolvidas em runtime via Context7. Consumida primariamente por `briefing-compliance` (enrich) e `impl-backend`/`impl-executor` (implementação), secundariamente por `impl-reviewer` (fidelidade), `lens-20-governance` e `lens-28-privacy`. NÃO invocável diretamente. Fronteira canônica definidora: este protocolo possui o COMO DE CUMPRIR a obrigação no produto; `security-production-protocol` possui a MECÂNICA de proteção (Domain 11 re-escopado em v1.68.0); `devops-production-protocol` possui a mecânica operacional/pipeline (regiões, backup/restore, jobs de retenção); a família F4 (legal/institucional) de `content-writing-protocol` possui a AUTORIA do texto legal (human-gate obrigatório); a Lente 20 (Governance) possui a MODELAGEM da conformidade (controle -> requisito, RACI, cadência de auditoria, prova auditável). Não é aconselhamento jurídico."
non_user_invocable: true
protocol_skill_role: internal_canonical_reference
substrate_status: cohesive_index
cohesive_set_id: cs-compliance-production-protocol
split_axis: parts
parts:
  - skills/compliance-production-protocol/parts/01-consent-e-bases-legais.md
  - skills/compliance-production-protocol/parts/02-dsr-e-rtbf.md
  - skills/compliance-production-protocol/parts/03-evidencia-auditavel-e-records.md
  - skills/compliance-production-protocol/parts/04-residency-e-transferencia-internacional.md
  - skills/compliance-production-protocol/parts/05-terceiros-dpa-e-vendor-compliance.md
reading_contract: cohesive_index_of_set
---

# Skill Protocolar — Compliance em Produção

**Tipo:** Skill protocolar interna, não invocável diretamente. Índice de conjunto coeso fragmentado por P19.
**Introduzida em:** v1.68.0.
**Consumidor primário:** `briefing-compliance` (no enrich — consome este protocolo para formular, por Compliance Domain aplicável, obrigações acionáveis com repertório de engenharia concreto) e `impl-backend` / `impl-executor` (implementação — materializam o cumprimento da obrigação nas superfícies que tratam dado pessoal, regulado ou fiscal).
**Consumidores secundários:** `impl-reviewer` (verifica que a implementação materializa as obrigações canonizadas — divergência sem ADR local = finding `compliance_fidelity_gap`, severidade `high`, exige ack), `lens-20-governance` (modelagem — mapeia controle -> requisito, RACI, cadência de auditoria), `lens-28-privacy` (modelagem — Privacy by Design, DPIA, consentimento).
**Companheiras:** `skills/compliance-domains/SKILL.md` (os 12 Compliance Domains canônicos que este protocolo instancia em engenharia de produção), `skills/security-production-protocol/SKILL.md` (fronteira obrigação x mecânica de proteção — ver §2), `skills/devops-production-protocol/SKILL.md` (fronteira obrigação x mecânica operacional/pipeline), `skills/data-vision-production-protocol/SKILL.md` (mecânica de propagação do apagamento pelo tecido de dados), `skills/content-writing-protocol/SKILL.md` (família F4 — autoria do texto legal, human-gate obrigatório).

> **Este arquivo é o ÍNDICE de um conjunto coeso fragmentado por P19.** O conteúdo vive em 5 fragmentos sob `skills/compliance-production-protocol/parts/`. Para consumir o protocolo completo, **ler o conjunto coeso inteiro** — leitura parcial é detectada como `partial_substrate_read` (severidade crítica) pelos revisores. Cada parte abre com banner de fragmento.

---

## 1. Filosofia canônica

A **postura regulatória** declarada em `core/compliance/` (os 12 Compliance Domains applicability-gated + o mapa de jurisdições + as obrigações derivadas) é a intenção; este protocolo é a **ponte para a engenharia concreta** que a materializa em produção. Entre a obrigação "o titular tem direito ao apagamento" e o sistema que de fato apaga o dado no banco, nas réplicas, nos backups, no cache, no índice de busca, no warehouse analítico, no vector store e nos logs há um repertório de técnica — e esse repertório vive aqui.

**A tese central:** *conformidade em produção é obrigação tecnicamente aplicada, não obrigação declarada.* Um regime perfeitamente mapeado atrás de um consentimento que ninguém consulta antes de processar, um DSAR que é atendido a mão fora do prazo legal, um ROPA mantido numa planilha que descolou do sistema há dois trimestres, ou um sub-processador de modelo que move o dado para outra jurisdição sem ninguém saber é um produto exposto — regulatória e reputacionalmente. Este protocolo cobre o *como de cumprir*: consent e bases legais, DSR/RTBF, evidência auditável e records, residency e transferência internacional, terceiros e vendor compliance.

**Diferença dos protocolos irmãos.** Como `devops-production-protocol` e `security-production-protocol` (e diferente de `harness-production-protocol` / `system-planes-production-protocol`, agnósticos de framework), este protocolo **PERMITE literais de padrão** — nomes de regime (LGPD, GDPR, CCPA/CPRA, PIPL, APPI, HIPAA, PCI-DSS, SOC 2, ISO-27001, EU AI Act), padrões de consent (IAB TCF e suas consent strings), instrumentos de transferência (SCCs, decisão de adequação, BCRs) — porque a obrigação é inseparável do instrumento nomeado que a expressa. A **redação e a sintaxe exatas** (o texto vigente de um artigo, o prazo corrente de notificação, o número da versão de um framework, o schema de uma consent string) são resolvidas em runtime via Context7 no ponto de uso — nunca cravadas aqui como verdade congelada.

Na família transversal `/harness -> /system-planes -> /data-vision -> /devops -> /compliance -> /security`, este protocolo ocupa o elo entre a postura de entrega e a passada adversarial de segurança: recebe o tecido já desenhado e declara o que o regime exige que ele faça.

Este protocolo é, por construção, uma **LENTE DE RECOMENDAÇÃO — nunca de imposição**, e **NÃO é aconselhamento jurídico**. Ele materializa em engenharia a obrigação já declarada pelo operador; a interpretação e a validação jurídica são humanas.

---

## 2. Invariantes deste protocolo

1. **Autocontido.** Doutrina própria e autossuficiente.
2. **Ponte de literais de padrão (INVARIANTE CENTRAL).** PERMITE nomes de regime, framework, padrão de consent e instrumento de transferência pelo nome estável; **redação, prazo e sintaxe exatos resolvidos em runtime via Context7** — nunca cravados como verdade congelada. Prazo legal citado no substrato do projeto é sempre acompanhado da fonte e da data de consulta.
3. **Sem código executável completo.** A prática em prosa, tabelas e shapes esqueléticos — nunca um arquivo pronto para copiar. O implementador resolve o literal em runtime.
4. **Fronteira obrigação x mecânica x autoria (INVARIANTE DEFINIDORA).** Este protocolo possui **o COMO DE CUMPRIR a obrigação no produto** — o repertório de engenharia que faz a obrigação virar código realmente aplicado. `security-production-protocol` possui **a MECÂNICA de proteção** (sanitização, RLS, hash-chain/tamper-evidence, enforcement de residency no dado) — Domain 11 re-escopado em v1.68.0. `devops-production-protocol` possui **a mecânica operacional/pipeline** (seleção de região, backup/restore, jobs de retenção). A família **F4 (legal/institucional)** de `content-writing-protocol` possui **a AUTORIA do texto legal** (termos, política de privacidade, copy de consent) com human-gate obrigatório. A **Lente 20 (Governance, Onda 1)** possui **a MODELAGEM da conformidade** (controle -> requisito, RACI, cadência de auditoria, prova auditável). Cada parte **referencia** o vizinho; nenhuma duplica.
5. **Applicability-gating estrito.** Dos 12 Compliance Domains, seis são quase universais (`regulatory-landscape-jurisdictions`, `privacy-data-protection-regimes`, `cross-border-transfer-residency`, `records-evidence-audit-trail`, `third-party-processors-dpa`, `accessibility-inclusion`) e seis são `[CONDICIONAL]` (`consumer-protection-commerce`, `sector-financial-payments`, `sector-health`, `ai-governance-algorithmic-accountability`, `tax-fiscal-invoicing`, `certifications-attestations`). Domínio não aplicável não gera obrigação inventada.
6. **Enriquecimento aditivo.** Evoluções acrescentam, nunca truncam.
7. **NÃO é aconselhamento jurídico.** O protocolo materializa a obrigação **já declarada** no `core/compliance/`; não interpreta lei, não decide aplicabilidade de regime e não substitui parecer. A validação jurídica é humana e antecede a canonização.

---

## 3. Doutrina Context7 (resolução de literais regulatórios em runtime)

Consequência da Invariante 2: **os nomes concretos de regime, o prazo vigente, o schema de consent string e a versão corrente de um framework de certificação são resolvidos pelos agentes consumidores no ponto de uso**, nunca cravados aqui.

- **`briefing-compliance`** cita a obrigação pelo regime e pelo padrão (`base legal por finalidade`, `DSAR com prazo legal por regime`, `SCCs para transferência a país sem adequação`, `consent string no padrão IAB TCF`) e consulta Context7 para a redação/prazo correntes quando o regime foi declarado no pré-gate.
- **`impl-backend`** e **`impl-executor`** resolvem os nomes concretos via Context7 no momento da escrita do código (o SDK de CMP decidido no Stack Gate, o formato de export de portabilidade, o schema de evento de consent).
- **`lens-20-governance`** e **`lens-28-privacy`**, ao mapear controle -> requisito e ao desenhar a DPIA, consultam Context7 (fallback web) para a versão corrente do framework.

> **Regra prática:** escopo restrito por consulta (uma obrigação por query — ex.: "prazo de resposta a DSAR sob GDPR e sob LGPD", "estrutura da consent string do IAB TCF v2", "o que uma DPA precisa cobrir sob o Art. 28 do GDPR"). Registrar a consulta e a data na evidência do artefato — prazo legal sem data de consulta é dívida.

---

## 4. Estrutura do conjunto coeso

| Parte | Arquivo | Conteúdo | Domínios que instancia |
|-------|---------|----------|------------------------|
| 01 | `parts/01-consent-e-bases-legais.md` | Consent granular registrado/revogável e tecnicamente aplicado, base legal por finalidade como campo de primeira classe, CMP e consent strings (IAB TCF), propagação do consent ao pipeline, consent de menor e verificação de idade, opt-in de marketing separado, revogação com efeito real | (2) privacy-data-protection-regimes, (1) regulatory-landscape-jurisdictions |
| 02 | `parts/02-dsr-e-rtbf.md` | DSAR ponta a ponta (acesso, portabilidade legível por máquina, correção, oposição), RTBF com propagação completa (banco, réplicas, backups, caches, search index, warehouse, embeddings, logs), verificação de identidade do titular, SLA legal por regime com alerta, trilha do atendimento como evidência | (2) privacy-data-protection-regimes, (4) records-evidence-audit-trail |
| 03 | `parts/03-evidencia-auditavel-e-records.md` | Evento regulado como evidência distinta de log operacional, ROPA vivo derivado do sistema, records retention schedule, a tensão retenção x RTBF, tamper-evidence como requisito, prontidão para auditoria | (4) records-evidence-audit-trail, (12) certifications-attestations |
| 04 | `parts/04-residency-e-transferencia-internacional.md` | Residency por jurisdição como requisito derivado do regime, salvaguardas de transferência (SCCs, adequação, BCRs), o mapa de onde o dado realmente repousa e transita (CDN, backups, provedores de modelo, sub-processadores), localização de processamento por LLM | (3) cross-border-transfer-residency, (5) third-party-processors-dpa |
| 05 | `parts/05-terceiros-dpa-e-vendor-compliance.md` | DPAs e cláusulas contratuais, inventário vivo de sub-processadores e notificação de mudança, vendor assessment proporcional, certificação de terceiro como evidência herdada e seus limites, cadeia de notificação de breach, saída/portabilidade na terminação | (5) third-party-processors-dpa, (12) certifications-attestations |

---

## 5. Como é consumido (por agente)

### 5.1 Por `briefing-compliance` (enrich no briefing)
Lê este protocolo integralmente (conjunto coeso — segue `parts[]`). Ao formular cada obrigação de um Compliance Domain aplicável, usa o repertório deste protocolo para dar à obrigação densidade acionável (o *como de cumprir* concreto), consultando Context7 para redação e prazos correntes quando o regime foi declarado. Nunca crava produto no `core/compliance/` — cita a obrigação pelo regime + o binding de engenharia quando a stack está declarada. Nunca produz texto legal (isso é da família F4 de `content-writing-protocol`, com human-gate).

### 5.2 Por `impl-backend` e `impl-executor` (implementação)
Quando a task toca superfície regulada (coleta de dado pessoal, processamento por finalidade, export/apagamento, chamada a provedor externo/modelo, emissão fiscal, decisão automatizada) com `core/compliance/` canonizado, `impl-backend` inclui os `{domain}.md` aplicáveis no contexto e referencia este protocolo para o repertório de cumprimento; `impl-executor` resolve os nomes concretos via Context7 e materializa o enforcement. A stack decidida no Stack Gate nunca é contradita, e a mecânica de proteção correspondente é buscada no `security-production-protocol`.

### 5.3 Por `impl-reviewer` (fidelidade)
Verifica que a implementação materializa as obrigações canonizadas (consulta de consent antes do processamento, base legal presente por finalidade, DSR com propagação e prazo instrumentados, eventos regulados emitidos como evidência, residency respeitada nos caminhos de dados, sub-processador declarado no inventário) — divergência sem ADR local = finding `compliance_fidelity_gap` (severidade `high`, exige ack).

---

## 6. Edges materializados

- **`derived_from`** — cada parte -> este índice (5 edges).
- **`sibling_of`** — cada parte <-> cada outra parte do mesmo split.
- **`cohesive_sets[cs-compliance-production-protocol]`** — entrada no índice de conjuntos coesos.
- **`consults_canonical`** (declarado pelos consumidores) — `briefing-compliance` / `impl-backend` / `impl-executor` / `impl-reviewer` / `lens-20-governance` / `lens-28-privacy` -> esta skill (`consultation_kind: protocol_skill`).

Re-fragmentação futura (adicionar parte) exige atualizar `must_read_together_with[]` em TODAS as parts + neste índice + tabela §4.

---

## 7. Referências cruzadas

- **Skill companheira (taxonomia dos 12 domínios):** `skills/compliance-domains/SKILL.md`.
- **Fronteira obrigação x mecânica de proteção:** `skills/security-production-protocol/SKILL.md` (sanitização, RLS, tamper-evidence, enforcement de residency no dado — Domain 11 re-escopado em v1.68.0).
- **Fronteira obrigação x mecânica operacional:** `skills/devops-production-protocol/SKILL.md` (região de infra, backup/restore, jobs de retenção).
- **Mecânica de propagação pelo tecido de dados:** `skills/data-vision-production-protocol/SKILL.md` (parte 04) — consumida pela Parte 02 no RTBF.
- **Autoria do texto legal (human-gate obrigatório):** `skills/content-writing-protocol/SKILL.md` (família F4 — legal/institucional).
- **Agentes consumidores:** `agents/briefing/briefing-compliance.md`, `agents/implementing/impl-backend.md`, `agents/implementing/impl-executor.md`, `agents/implementing/impl-reviewer.md`.
- **Lentes consumidoras:** `agents/modeling/wave-1/lens-20-governance.md` (lar de modelagem da conformidade), `agents/modeling/wave-1/lens-28-privacy.md`.
- **Doutrina MCP/Context7:** `_core/ARCHITECTURAL_PLAYBOOK/secoes/secao-09-mcps-fallbacks.md` §9.
