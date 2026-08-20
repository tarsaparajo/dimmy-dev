---
portal_version: "1.0.0"
wave: 8
profile_kind: wave_intake_profile
introduced_in: "1.133.0"
---

# Perfil de Destilação — Onda 8 · Validação e continuidade

**Lentes:** 8 (Tests), 18 (Evolution), 26 (Analytics), 30 (Support), 32 (Static Code Quality)
**Consumidor:** `agents/modeling/wave-distiller.md`, via `/wave-distill 8`.
**Método:** `skills/wave-distill-method/SKILL.md`.

> Este perfil é **doutrina**, não código. O agente o lê; ele não o hardcoda — *um agente que hardcoda doutrina é um agente que precisa ser reescrito quando a doutrina muda.*

---

## 1. A esfera temática

Como se **sabe que funciona**, como o produto **muda sem quebrar**, o que se **aprende do uso** e quem **atende quando falha**.

**Litmus do alvo:** entra o item do briefing que **alguma lente desta onda precisa modelar**. *Se nenhuma lente desta onda o toca, ele não é alvo desta onda* — e se nenhuma onda o reivindica, vai para `unclaimed_targets[]`, porque um conceito que a modelagem inteira vai ignorar precisa de alguém avisando.

## 2. Enum de `nature` (fechado)

| Valor | O que é |
|---|---|
| `verification_need` | algo que precisa ser demonstrado por teste |
| `quality_gate` | um limiar que bloqueia a entrega |
| `evolution_path` | uma mudança prevista e como ela chega |
| `deprecation` | algo que vai deixar de existir |
| `product_metric` | um dado de uso que orienta decisão de produto |
| `experiment` | uma hipótese a ser testada em produção |
| `support_scenario` | uma situação que o suporte humano vai encontrar |
| `code_quality_constraint` | um limiar de qualidade estática |

> O enum é **fechado por desenho** (D3 do `_core/DISTILLATION_PROTOCOL.md`). Alvo que não cabe em nenhum valor é sinal de que **a esfera desta onda foi mal recortada** ou de que o alvo é de outra onda — e as duas hipóteses precisam ser resolvidas, não contornadas com um valor genérico.

## 3. Gatilhos de varredura — o eixo da SEGUNDA passada

A passada 1 do contra-cheque percorre o briefing **por seção**. Esta lista é o eixo da passada 2: percorrer **por gatilho**, procurando ocorrência no briefing inteiro.

- teste, verificar, garantir que, cenário de aceite, regressão
- gate, bloqueia, cobertura mínima, não passa se
- migração, versionamento, compatibilidade, evolução, breaking
- descontinuar, legado, sunset, remover, substituir
- analytics, funil, conversão, retenção, engajamento, evento de produto
- experimento, A/B, hipótese, teste de mercado
- suporte, chamado, ticket, dúvida frequente, erro do usuário
- complexidade, duplicação, dívida técnica, lint, manutenibilidade

> **Os dois eixos precisam ser diferentes.** Reenumerar por seção depois de enumerar por seção confirma o critério, não o universo. E `pass1_only` em massa é achado **sobre esta lista** — significa que os gatilhos envelheceram.

## 4. Relações intra-onda

As arestas entre as lentes desta onda vivem em `_core/LENS_RELATION_MATRIX.md`, seção **"Arestas intra-onda"** — artefato **derivado**, consultado, **nunca copiado para cá**. *Copiar a matriz para dentro do perfil recria exatamente a divergência de 57% que a derivação eliminou.*

Onda sem aresta intra-onda tem lentes mutuamente independentes — o que é **informação**, não lacuna.

## 5. Fronteira negativa — o que esta onda NÃO reivindica

| Não é desta onda | Onde é |
|---|---|
| O SLI operacional | Onda 6 (Lente 17) — aqui é métrica **de produto** |
| O eval do agente | Lente 8 modela; o alvo vem da Onda 6 |
| A obrigação de auditoria | Onda 1 |
| A jornada de suporte na UI | Onda 5 |

> **A fronteira negativa é o que impede a onda de inchar.** Sem ela, toda onda tende a reivindicar todo conceito que a toca de longe — e um inventário que reivindica tudo deixa de discriminar qualquer coisa.

Alvo excluído aqui **não some**: ele carrega `also_in_waves[]` apontando o destino, para que a onda dona saiba que ele já foi visto.
