---
portal_version: "1.0.0"
wave: 1
profile_kind: wave_intake_profile
introduced_in: "1.133.0"
---

# Perfil de Destilação — Onda 1 · Restrições externas

**Lentes:** 20 (Governance), 28 (Privacy), 16 (Risks)
**Consumidor:** `agents/modeling/wave-distiller.md`, via `/wave-distill 1`.
**Método:** `skills/wave-distill-method/SKILL.md`.

> Este perfil é **doutrina**, não código. O agente o lê; ele não o hardcoda — *um agente que hardcoda doutrina é um agente que precisa ser reescrito quando a doutrina muda.*

---

## 1. A esfera temática

O que o mundo **impõe** ao produto e o que pode dar errado. É a onda que fixa o perímetro dentro do qual o Architecture Gate vai poder escolher — e por isso ela vem antes dele.

**Litmus do alvo:** entra o item do briefing que **alguma lente desta onda precisa modelar**. *Se nenhuma lente desta onda o toca, ele não é alvo desta onda* — e se nenhuma onda o reivindica, vai para `unclaimed_targets[]`, porque um conceito que a modelagem inteira vai ignorar precisa de alguém avisando.

## 2. Enum de `nature` (fechado)

| Valor | O que é |
|---|---|
| `regulatory_obligation` | uma exigência de regime, lei ou norma |
| `data_subject_right` | um direito do titular de dados que o produto tem de honrar |
| `sensitive_data_class` | uma classe de dado que carrega tratamento especial |
| `threat` | um vetor de ataque ou abuso plausível |
| `failure_mode` | um modo de falha do produto com consequência declarada |
| `audit_requirement` | uma evidência que alguém de fora vai exigir ver |
| `jurisdiction` | um território cujo regime se aplica |

> O enum é **fechado por desenho** (D3 do `_core/DISTILLATION_PROTOCOL.md`). Alvo que não cabe em nenhum valor é sinal de que **a esfera desta onda foi mal recortada** ou de que o alvo é de outra onda — e as duas hipóteses precisam ser resolvidas, não contornadas com um valor genérico.

## 3. Gatilhos de varredura — o eixo da SEGUNDA passada

A passada 1 do contra-cheque percorre o briefing **por seção**. Esta lista é o eixo da passada 2: percorrer **por gatilho**, procurando ocorrência no briefing inteiro.

- LGPD, GDPR, HIPAA, PCI, SOC2, ISO, regulamentação, órgão
- consentimento, titular, exclusão, portabilidade, retenção
- dado pessoal, sensível, biométrico, saúde, financeiro, menor
- fraude, abuso, ataque, vazamento, acesso indevido, escalada
- indisponibilidade, perda de dado, inconsistência, corrupção
- auditoria, evidência, trilha, log obrigatório, prestação de contas
- país, região, residência de dados, transferência internacional

> **Os dois eixos precisam ser diferentes.** Reenumerar por seção depois de enumerar por seção confirma o critério, não o universo. E `pass1_only` em massa é achado **sobre esta lista** — significa que os gatilhos envelheceram.

## 4. Relações intra-onda

As arestas entre as lentes desta onda vivem em `_core/LENS_RELATION_MATRIX.md`, seção **"Arestas intra-onda"** — artefato **derivado**, consultado, **nunca copiado para cá**. *Copiar a matriz para dentro do perfil recria exatamente a divergência de 57% que a derivação eliminou.*

Onda sem aresta intra-onda tem lentes mutuamente independentes — o que é **informação**, não lacuna.

## 5. Fronteira negativa — o que esta onda NÃO reivindica

| Não é desta onda | Onde é |
|---|---|
| A mecânica de proteção | Onda 6/7 e `core/security/` — aqui entra a **obrigação**, não o controle que a satisfaz |
| Custo do controle | Onda 7 (Lente 19) |
| Teste do controle | Onda 8 (Lente 8) |
| Risco de produto/mercado | Onda 0 — aqui é risco **de sistema e de conformidade** |

> **A fronteira negativa é o que impede a onda de inchar.** Sem ela, toda onda tende a reivindicar todo conceito que a toca de longe — e um inventário que reivindica tudo deixa de discriminar qualquer coisa.

Alvo excluído aqui **não some**: ele carrega `also_in_waves[]` apontando o destino, para que a onda dona saiba que ele já foi visto.
