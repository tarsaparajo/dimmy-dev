---
portal_version: "1.0.0"
wave: 2
profile_kind: wave_intake_profile
introduced_in: "1.133.0"
---

# Perfil de Destilação — Onda 2 · Núcleo semântico

**Lentes:** 1 (Domain), 4 (Behavior), 11 (Events)
**Consumidor:** `agents/modeling/wave-distiller.md`, via `/wave-distill 2`.
**Método:** `skills/wave-distill-method/SKILL.md`.

> Este perfil é **doutrina**, não código. O agente o lê; ele não o hardcoda — *um agente que hardcoda doutrina é um agente que precisa ser reescrito quando a doutrina muda.*

---

## 1. A esfera temática

O que as coisas **são**, como elas **mudam** e o que o sistema **anuncia** quando mudam. É o núcleo do qual quase toda onda posterior herda vocabulário.

**Litmus do alvo:** entra o item do briefing que **alguma lente desta onda precisa modelar**. *Se nenhuma lente desta onda o toca, ele não é alvo desta onda* — e se nenhuma onda o reivindica, vai para `unclaimed_targets[]`, porque um conceito que a modelagem inteira vai ignorar precisa de alguém avisando.

## 2. Enum de `nature` (fechado)

| Valor | O que é |
|---|---|
| `domain_entity` | uma coisa do domínio com identidade própria |
| `domain_rule` | uma regra que restringe estado ou transição |
| `invariant` | algo que precisa ser sempre verdade |
| `state_machine` | um ciclo de vida com estados nomeados |
| `domain_event` | um fato consumado que o domínio anuncia |
| `actor` | quem age sobre o domínio |
| `bounded_context_hint` | um indício de fronteira de contexto |

> O enum é **fechado por desenho** (D3 do `_core/DISTILLATION_PROTOCOL.md`). Alvo que não cabe em nenhum valor é sinal de que **a esfera desta onda foi mal recortada** ou de que o alvo é de outra onda — e as duas hipóteses precisam ser resolvidas, não contornadas com um valor genérico.

## 3. Gatilhos de varredura — o eixo da SEGUNDA passada

A passada 1 do contra-cheque percorre o briefing **por seção**. Esta lista é o eixo da passada 2: percorrer **por gatilho**, procurando ocorrência no briefing inteiro.

- entidade, cadastro, registro, objeto de negócio, agregado
- regra, não pode, só pode, obrigatório quando, condição
- sempre, nunca, invariante, consistência, garantia
- status, estado, fluxo, ciclo de vida, transição, aprovado/rejeitado
- quando X acontece, notifica, dispara, avisa, publica
- usuário, operador, administrador, sistema externo, agente
- módulo, área, subsistema, contexto, separação

> **Os dois eixos precisam ser diferentes.** Reenumerar por seção depois de enumerar por seção confirma o critério, não o universo. E `pass1_only` em massa é achado **sobre esta lista** — significa que os gatilhos envelheceram.

## 4. Relações intra-onda

As arestas entre as lentes desta onda vivem em `_core/LENS_RELATION_MATRIX.md`, seção **"Arestas intra-onda"** — artefato **derivado**, consultado, **nunca copiado para cá**. *Copiar a matriz para dentro do perfil recria exatamente a divergência de 57% que a derivação eliminou.*

Onda sem aresta intra-onda tem lentes mutuamente independentes — o que é **informação**, não lacuna.

## 5. Fronteira negativa — o que esta onda NÃO reivindica

| Não é desta onda | Onde é |
|---|---|
| Persistência e schema físico | Onda 3 (Lente 3) — aqui é o **conceito**, não a tabela |
| Orquestração entre componentes | Onda 6 (Lente 13) — aqui é o evento, não a saga |
| Tela e affordance | Onda 5 |
| Contrato de API | Onda 4 (Lente 12) |

> **A fronteira negativa é o que impede a onda de inchar.** Sem ela, toda onda tende a reivindicar todo conceito que a toca de longe — e um inventário que reivindica tudo deixa de discriminar qualquer coisa.

Alvo excluído aqui **não some**: ele carrega `also_in_waves[]` apontando o destino, para que a onda dona saiba que ele já foi visto.
