---
portal_version: "1.0.0"
wave: 3
profile_kind: wave_intake_profile
introduced_in: "1.133.0"
---

# Perfil de Destilação — Onda 3 · Estrutura

**Lentes:** 22 (Systems), 14 (Coupling), 3 (Data), 27 (Teams)
**Consumidor:** `agents/modeling/wave-distiller.md`, via `/wave-distill 3`.
**Método:** `skills/wave-distill-method/SKILL.md`.

> Este perfil é **doutrina**, não código. O agente o lê; ele não o hardcoda — *um agente que hardcoda doutrina é um agente que precisa ser reescrito quando a doutrina muda.*

---

## 1. A esfera temática

Como o sistema **se divide** e quem **é dono** de cada parte. É a onda que transforma o vocabulário da Onda 2 em partes com fronteira, dado e responsável.

**Litmus do alvo:** entra o item do briefing que **alguma lente desta onda precisa modelar**. *Se nenhuma lente desta onda o toca, ele não é alvo desta onda* — e se nenhuma onda o reivindica, vai para `unclaimed_targets[]`, porque um conceito que a modelagem inteira vai ignorar precisa de alguém avisando.

## 2. Enum de `nature` (fechado)

| Valor | O que é |
|---|---|
| `subsystem` | uma parte do sistema com ciclo de vida próprio |
| `data_store_need` | uma necessidade de persistência com forma declarada |
| `dependency` | um acoplamento entre partes |
| `ownership_unit` | uma unidade humana ou agêntica responsável |
| `data_lifecycle` | nascimento, mutação, retenção e morte de um dado |
| `integration_boundary` | uma fronteira que dado atravessa |
| `scale_pressure` | um ponto onde volume ou concorrência pressiona a estrutura |

> O enum é **fechado por desenho** (D3 do `_core/DISTILLATION_PROTOCOL.md`). Alvo que não cabe em nenhum valor é sinal de que **a esfera desta onda foi mal recortada** ou de que o alvo é de outra onda — e as duas hipóteses precisam ser resolvidas, não contornadas com um valor genérico.

## 3. Gatilhos de varredura — o eixo da SEGUNDA passada

A passada 1 do contra-cheque percorre o briefing **por seção**. Esta lista é o eixo da passada 2: percorrer **por gatilho**, procurando ocorrência no briefing inteiro.

- serviço, backend, worker, job, componente, módulo deployável
- banco, tabela, coleção, índice, histórico, arquivo, blob
- depende de, chama, precisa que, acoplado, integra com
- time, squad, responsável, dono, quem mantém
- retenção, arquivamento, expurgo, versão anterior, histórico
- importa, exporta, sincroniza, replica, feed
- volume, pico, concorrência, milhões, crescimento

> **Os dois eixos precisam ser diferentes.** Reenumerar por seção depois de enumerar por seção confirma o critério, não o universo. E `pass1_only` em massa é achado **sobre esta lista** — significa que os gatilhos envelheceram.

## 4. Relações intra-onda

As arestas entre as lentes desta onda vivem em `_core/LENS_RELATION_MATRIX.md`, seção **"Arestas intra-onda"** — artefato **derivado**, consultado, **nunca copiado para cá**. *Copiar a matriz para dentro do perfil recria exatamente a divergência de 57% que a derivação eliminou.*

Onda sem aresta intra-onda tem lentes mutuamente independentes — o que é **informação**, não lacuna.

## 5. Fronteira negativa — o que esta onda NÃO reivindica

| Não é desta onda | Onde é |
|---|---|
| Escolha de tecnologia | Stack Gate — aqui é a **necessidade**, não o produto que a atende |
| Topologia de infraestrutura | Onda 7 (Lente 23) |
| Regra de negócio | Onda 2 |
| Modelo de dados analítico | Onda 8 (Lente 26) |

> **A fronteira negativa é o que impede a onda de inchar.** Sem ela, toda onda tende a reivindicar todo conceito que a toca de longe — e um inventário que reivindica tudo deixa de discriminar qualquer coisa.

Alvo excluído aqui **não some**: ele carrega `also_in_waves[]` apontando o destino, para que a onda dona saiba que ele já foi visto.
