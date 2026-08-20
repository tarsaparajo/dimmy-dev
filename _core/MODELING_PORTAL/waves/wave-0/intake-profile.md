---
portal_version: "1.0.0"
wave: 0
profile_kind: wave_intake_profile
introduced_in: "1.133.0"
---

# Perfil de Destilação — Onda 0 · Enquadramento

**Lentes:** 24 (Positioning), 2 (Requirements), 15 (Opportunities)
**Consumidor:** `agents/modeling/wave-distiller.md`, via `/wave-distill 0`.
**Método:** `skills/wave-distill-method/SKILL.md`.

> Este perfil é **doutrina**, não código. O agente o lê; ele não o hardcoda — *um agente que hardcoda doutrina é um agente que precisa ser reescrito quando a doutrina muda.*

---

## 1. A esfera temática

O que o produto **é para o mercado e para quem o usa**, e o que ele precisa satisfazer para existir. É a onda que traduz a intenção do briefing em posição, exigência e espaço de expansão — antes de qualquer decisão de forma.

**Litmus do alvo:** entra o item do briefing que **alguma lente desta onda precisa modelar**. *Se nenhuma lente desta onda o toca, ele não é alvo desta onda* — e se nenhuma onda o reivindica, vai para `unclaimed_targets[]`, porque um conceito que a modelagem inteira vai ignorar precisa de alguém avisando.

## 2. Enum de `nature` (fechado)

| Valor | O que é |
|---|---|
| `value_claim` | uma afirmação sobre o valor que o produto entrega |
| `market_segment` | um recorte de público, vertical ou geografia |
| `requirement` | uma exigência funcional ou não-funcional nomeada |
| `constraint_external` | uma restrição imposta de fora (prazo, orçamento, contrato, parceiro) |
| `opportunity` | uma expansão possível declarada ou implícita |
| `success_metric` | como o produto saberá que funcionou |
| `competitive_claim` | uma afirmação sobre o mercado ou sobre concorrentes |

> O enum é **fechado por desenho** (D3 do `_core/DISTILLATION_PROTOCOL.md`). Alvo que não cabe em nenhum valor é sinal de que **a esfera desta onda foi mal recortada** ou de que o alvo é de outra onda — e as duas hipóteses precisam ser resolvidas, não contornadas com um valor genérico.

## 3. Gatilhos de varredura — o eixo da SEGUNDA passada

A passada 1 do contra-cheque percorre o briefing **por seção**. Esta lista é o eixo da passada 2: percorrer **por gatilho**, procurando ocorrência no briefing inteiro.

- proposta de valor, diferencial, posicionamento, "por que nós"
- segmento, persona de compra, ICP, vertical, mercado-alvo
- requisito, precisa, deve, obrigatório, SLA, performance esperada
- prazo, orçamento, contrato, parceiro, dependência externa
- fase seguinte, depois, expansão, roadmap, "um dia"
- métrica, KPI, meta, sucesso, adoção
- concorrente, alternativa, hoje as pessoas usam, substituto

> **Os dois eixos precisam ser diferentes.** Reenumerar por seção depois de enumerar por seção confirma o critério, não o universo. E `pass1_only` em massa é achado **sobre esta lista** — significa que os gatilhos envelheceram.

## 4. Relações intra-onda

As arestas entre as lentes desta onda vivem em `_core/LENS_RELATION_MATRIX.md`, seção **"Arestas intra-onda"** — artefato **derivado**, consultado, **nunca copiado para cá**. *Copiar a matriz para dentro do perfil recria exatamente a divergência de 57% que a derivação eliminou.*

Onda sem aresta intra-onda tem lentes mutuamente independentes — o que é **informação**, não lacuna.

## 5. Fronteira negativa — o que esta onda NÃO reivindica

| Não é desta onda | Onde é |
|---|---|
| Jornada de uso passo a passo | Onda 5 (Lente 5) — aqui entra só o *que* o usuário obtém, não *como* ele navega |
| Regra de negócio e invariante | Onda 2 (Lente 1) — posicionamento não modela domínio |
| Obrigação regulatória | Onda 1 (Lente 20) — aqui entra como `constraint_external` **só** quando restringe o próprio escopo comercial |
| Preço e unit economics | Onda 7 (Lente 19) — aqui entra o *modelo* de cobrança como `value_claim`, nunca o número |

> **A fronteira negativa é o que impede a onda de inchar.** Sem ela, toda onda tende a reivindicar todo conceito que a toca de longe — e um inventário que reivindica tudo deixa de discriminar qualquer coisa.

Alvo excluído aqui **não some**: ele carrega `also_in_waves[]` apontando o destino, para que a onda dona saiba que ele já foi visto.
