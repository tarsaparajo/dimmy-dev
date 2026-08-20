---
portal_version: "1.0.0"
wave: 7
profile_kind: wave_intake_profile
introduced_in: "1.133.0"
---

# Perfil de Destilação — Onda 7 · Plataforma e economia

**Lentes:** 23 (Platform), 25 (Release), 19 (Cost)
**Consumidor:** `agents/modeling/wave-distiller.md`, via `/wave-distill 7`.
**Método:** `skills/wave-distill-method/SKILL.md`.

> Este perfil é **doutrina**, não código. O agente o lê; ele não o hardcoda — *um agente que hardcoda doutrina é um agente que precisa ser reescrito quando a doutrina muda.*

---

## 1. A esfera temática

Onde o sistema **roda**, como ele **chega lá** e **quanto custa** — as três decisões que o Stack Gate vai congelar logo depois.

**Litmus do alvo:** entra o item do briefing que **alguma lente desta onda precisa modelar**. *Se nenhuma lente desta onda o toca, ele não é alvo desta onda* — e se nenhuma onda o reivindica, vai para `unclaimed_targets[]`, porque um conceito que a modelagem inteira vai ignorar precisa de alguém avisando.

## 2. Enum de `nature` (fechado)

| Valor | O que é |
|---|---|
| `runtime_need` | uma necessidade de execução (compute, rede, região) |
| `environment` | um ambiente com propósito declarado |
| `release_constraint` | algo que restringe como o produto sobe |
| `cost_driver` | algo cujo volume gera custo |
| `scaling_need` | um eixo que precisa escalar |
| `availability_target` | uma expectativa de disponibilidade |
| `operational_burden` | algo que alguém vai ter de operar |

> O enum é **fechado por desenho** (D3 do `_core/DISTILLATION_PROTOCOL.md`). Alvo que não cabe em nenhum valor é sinal de que **a esfera desta onda foi mal recortada** ou de que o alvo é de outra onda — e as duas hipóteses precisam ser resolvidas, não contornadas com um valor genérico.

## 3. Gatilhos de varredura — o eixo da SEGUNDA passada

A passada 1 do contra-cheque percorre o briefing **por seção**. Esta lista é o eixo da passada 2: percorrer **por gatilho**, procurando ocorrência no briefing inteiro.

- servidor, cloud, região, rede, VPC, on-premise, edge
- staging, homologação, produção, sandbox, ambiente de demo
- deploy, release, janela, aprovação, canário, rollback
- custo, por requisição, por usuário, por token, por GB, margem
- escala, crescimento, multi-tenant, isolamento, sharding
- uptime, disponibilidade, 99., janela de manutenção
- plantão, suporte, operação, monitoramento, quem acorda

> **Os dois eixos precisam ser diferentes.** Reenumerar por seção depois de enumerar por seção confirma o critério, não o universo. E `pass1_only` em massa é achado **sobre esta lista** — significa que os gatilhos envelheceram.

## 4. Relações intra-onda

As arestas entre as lentes desta onda vivem em `_core/LENS_RELATION_MATRIX.md`, seção **"Arestas intra-onda"** — artefato **derivado**, consultado, **nunca copiado para cá**. *Copiar a matriz para dentro do perfil recria exatamente a divergência de 57% que a derivação eliminou.*

Onda sem aresta intra-onda tem lentes mutuamente independentes — o que é **informação**, não lacuna.

## 5. Fronteira negativa — o que esta onda NÃO reivindica

| Não é desta onda | Onde é |
|---|---|
| A tecnologia concreta | Stack Gate — aqui é a **necessidade** |
| O pipeline de CI escrito | `core/devops/` e a implementação |
| Preço ao cliente | Onda 0 (modelo) — aqui é **custo**, não preço |
| O SLI | Onda 6 (Lente 17) — aqui é o **alvo** de disponibilidade |

> **A fronteira negativa é o que impede a onda de inchar.** Sem ela, toda onda tende a reivindicar todo conceito que a toca de longe — e um inventário que reivindica tudo deixa de discriminar qualquer coisa.

Alvo excluído aqui **não some**: ele carrega `also_in_waves[]` apontando o destino, para que a onda dona saiba que ele já foi visto.
