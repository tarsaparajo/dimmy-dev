---
portal_version: "1.0.0"
wave: 4
profile_kind: wave_intake_profile
introduced_in: "1.133.0"
---

# Perfil de Destilação — Onda 4 · Abstrações e fronteiras

**Lentes:** 10 (Structural), 12 (Integrations), 9 (Variability)
**Consumidor:** `agents/modeling/wave-distiller.md`, via `/wave-distill 4`.
**Método:** `skills/wave-distill-method/SKILL.md`.

> Este perfil é **doutrina**, não código. O agente o lê; ele não o hardcoda — *um agente que hardcoda doutrina é um agente que precisa ser reescrito quando a doutrina muda.*

---

## 1. A esfera temática

O que **varia**, o que **atravessa a fronteira** e o que precisa ser **abstraído** para que os dois primeiros não multipliquem o custo.

**Litmus do alvo:** entra o item do briefing que **alguma lente desta onda precisa modelar**. *Se nenhuma lente desta onda o toca, ele não é alvo desta onda* — e se nenhuma onda o reivindica, vai para `unclaimed_targets[]`, porque um conceito que a modelagem inteira vai ignorar precisa de alguém avisando.

## 2. Enum de `nature` (fechado)

| Valor | O que é |
|---|---|
| `external_integration` | um sistema de terceiro com que o produto fala |
| `contract` | uma interface versionada entre partes |
| `variability_point` | algo que muda por cliente, plano, região ou flag |
| `entitlement` | um direito que alguém tem ou não tem |
| `abstraction_candidate` | uma repetição que pede forma comum |
| `extension_point` | um lugar onde comportamento novo se pluga |
| `transformation` | uma conversão entre representações |

> O enum é **fechado por desenho** (D3 do `_core/DISTILLATION_PROTOCOL.md`). Alvo que não cabe em nenhum valor é sinal de que **a esfera desta onda foi mal recortada** ou de que o alvo é de outra onda — e as duas hipóteses precisam ser resolvidas, não contornadas com um valor genérico.

## 3. Gatilhos de varredura — o eixo da SEGUNDA passada

A passada 1 do contra-cheque percorre o briefing **por seção**. Esta lista é o eixo da passada 2: percorrer **por gatilho**, procurando ocorrência no briefing inteiro.

- API, webhook, integração, provedor, gateway, ERP, CRM
- contrato, versão, breaking change, compatibilidade, schema de troca
- por cliente, por plano, por região, depende do tier, configurável
- plano, licença, cota, limite, permissão, feature paga
- igual ao, mesmo padrão, se repete, também vale para
- plugin, extensão, customização, template, regra configurável
- converte, mapeia, traduz, normaliza, transforma

> **Os dois eixos precisam ser diferentes.** Reenumerar por seção depois de enumerar por seção confirma o critério, não o universo. E `pass1_only` em massa é achado **sobre esta lista** — significa que os gatilhos envelheceram.

## 4. Relações intra-onda

As arestas entre as lentes desta onda vivem em `_core/LENS_RELATION_MATRIX.md`, seção **"Arestas intra-onda"** — artefato **derivado**, consultado, **nunca copiado para cá**. *Copiar a matriz para dentro do perfil recria exatamente a divergência de 57% que a derivação eliminou.*

Onda sem aresta intra-onda tem lentes mutuamente independentes — o que é **informação**, não lacuna.

## 5. Fronteira negativa — o que esta onda NÃO reivindica

| Não é desta onda | Onde é |
|---|---|
| O que a integração faz no domínio | Onda 2 |
| Como a variabilidade é operada | Onda 7 (Lente 25 — release/flags) |
| Preço do plano | Onda 7 (Lente 19) |
| Abstração de UI | Onda 5 (Lente 7) |

> **A fronteira negativa é o que impede a onda de inchar.** Sem ela, toda onda tende a reivindicar todo conceito que a toca de longe — e um inventário que reivindica tudo deixa de discriminar qualquer coisa.

Alvo excluído aqui **não some**: ele carrega `also_in_waves[]` apontando o destino, para que a onda dona saiba que ele já foi visto.
