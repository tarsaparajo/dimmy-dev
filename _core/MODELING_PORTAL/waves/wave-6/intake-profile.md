---
portal_version: "1.0.0"
wave: 6
profile_kind: wave_intake_profile
introduced_in: "1.133.0"
---

# Perfil de Destilação — Onda 6 · Execução

**Lentes:** 13 (Orchestration), 21 (Harness), 17 (Observability)
**Consumidor:** `agents/modeling/wave-distiller.md`, via `/wave-distill 6`.
**Método:** `skills/wave-distill-method/SKILL.md`.

> Este perfil é **doutrina**, não código. O agente o lê; ele não o hardcoda — *um agente que hardcoda doutrina é um agente que precisa ser reescrito quando a doutrina muda.*

---

## 1. A esfera temática

O que o sistema **executa por conta própria** — processos longos, decisão estocástica e a instrumentação que torna os dois observáveis.

**Litmus do alvo:** entra o item do briefing que **alguma lente desta onda precisa modelar**. *Se nenhuma lente desta onda o toca, ele não é alvo desta onda* — e se nenhuma onda o reivindica, vai para `unclaimed_targets[]`, porque um conceito que a modelagem inteira vai ignorar precisa de alguém avisando.

## 2. Enum de `nature` (fechado)

| Valor | O que é |
|---|---|
| `process` | um fluxo de múltiplos passos com estado |
| `compensation` | o que precisa ser desfeito quando um passo falha |
| `agentic_capability` | uma decisão delegada a um agente ou modelo |
| `hitl_point` | um ponto onde um humano precisa entrar |
| `sli` | um indicador de saúde observável |
| `scheduled_work` | trabalho recorrente ou disparado por tempo |
| `retry_policy_need` | um ponto que pede política de repetição |

> O enum é **fechado por desenho** (D3 do `_core/DISTILLATION_PROTOCOL.md`). Alvo que não cabe em nenhum valor é sinal de que **a esfera desta onda foi mal recortada** ou de que o alvo é de outra onda — e as duas hipóteses precisam ser resolvidas, não contornadas com um valor genérico.

## 3. Gatilhos de varredura — o eixo da SEGUNDA passada

A passada 1 do contra-cheque percorre o briefing **por seção**. Esta lista é o eixo da passada 2: percorrer **por gatilho**, procurando ocorrência no briefing inteiro.

- processo, fluxo, etapa, orquestra, coordena, saga
- estorno, cancelamento, rollback, desfazer, compensar
- agente, IA, modelo, LLM, classifica, sugere, gera, decide
- aprovação humana, revisão manual, escalar para pessoa
- métrica, latência, taxa de erro, disponibilidade, SLO
- diariamente, cron, agendado, recorrente, batch noturno
- retry, tentativa, falha transitória, timeout, backoff

> **Os dois eixos precisam ser diferentes.** Reenumerar por seção depois de enumerar por seção confirma o critério, não o universo. E `pass1_only` em massa é achado **sobre esta lista** — significa que os gatilhos envelheceram.

## 4. Relações intra-onda

As arestas entre as lentes desta onda vivem em `_core/LENS_RELATION_MATRIX.md`, seção **"Arestas intra-onda"** — artefato **derivado**, consultado, **nunca copiado para cá**. *Copiar a matriz para dentro do perfil recria exatamente a divergência de 57% que a derivação eliminou.*

Onda sem aresta intra-onda tem lentes mutuamente independentes — o que é **informação**, não lacuna.

## 5. Fronteira negativa — o que esta onda NÃO reivindica

| Não é desta onda | Onde é |
|---|---|
| O evento em si | Onda 2 (Lente 11) — aqui é a **coordenação** entre eventos |
| A infraestrutura que executa | Onda 7 (Lente 23) |
| O custo do agente | Onda 7 (Lente 19) |
| A avaliação do agente | Onda 8 (Lente 8) — aqui é a **capacidade**, lá o eval |

> **A fronteira negativa é o que impede a onda de inchar.** Sem ela, toda onda tende a reivindicar todo conceito que a toca de longe — e um inventário que reivindica tudo deixa de discriminar qualquer coisa.

Alvo excluído aqui **não some**: ele carrega `also_in_waves[]` apontando o destino, para que a onda dona saiba que ele já foi visto.
