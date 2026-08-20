---
portal_version: "1.0.0"
wave: 5
profile_kind: wave_intake_profile
introduced_in: "1.133.0"
---

# Perfil de Destilação — Onda 5 · Experiência

**Lentes:** 5 (Experience), 31 (Surfaces), 6 (UI Macro), 7 (Components), 29 (Content)
**Consumidor:** `agents/modeling/wave-distiller.md`, via `/wave-distill 5`.
**Método:** `skills/wave-distill-method/SKILL.md`.

> Este perfil é **doutrina**, não código. O agente o lê; ele não o hardcoda — *um agente que hardcoda doutrina é um agente que precisa ser reescrito quando a doutrina muda.*

---

## 1. A esfera temática

Como uma pessoa **encontra, entende e usa** o produto — em cada superfície onde ele existe.

**Litmus do alvo:** entra o item do briefing que **alguma lente desta onda precisa modelar**. *Se nenhuma lente desta onda o toca, ele não é alvo desta onda* — e se nenhuma onda o reivindica, vai para `unclaimed_targets[]`, porque um conceito que a modelagem inteira vai ignorar precisa de alguém avisando.

## 2. Enum de `nature` (fechado)

| Valor | O que é |
|---|---|
| `journey` | um percurso do usuário com começo e fim |
| `surface` | um lugar onde o produto se manifesta (web, mobile, extensão, e-mail, API pública) |
| `screen` | uma tela ou vista nomeada |
| `affordance` | algo que o usuário pode fazer numa tela |
| `content_artifact` | um texto, mídia ou conteúdo gerenciado |
| `accessibility_need` | uma exigência de acesso declarada |
| `locale_need` | uma exigência de idioma ou convenção regional |
| `onboarding_step` | um passo de primeira experiência |

> O enum é **fechado por desenho** (D3 do `_core/DISTILLATION_PROTOCOL.md`). Alvo que não cabe em nenhum valor é sinal de que **a esfera desta onda foi mal recortada** ou de que o alvo é de outra onda — e as duas hipóteses precisam ser resolvidas, não contornadas com um valor genérico.

## 3. Gatilhos de varredura — o eixo da SEGUNDA passada

A passada 1 do contra-cheque percorre o briefing **por seção**. Esta lista é o eixo da passada 2: percorrer **por gatilho**, procurando ocorrência no briefing inteiro.

- jornada, fluxo do usuário, passo a passo, o usuário faz
- web, app, mobile, extensão, desktop, e-mail, portal
- tela, página, dashboard, painel, listagem, formulário
- botão, filtro, exportar, editar, aprovar, arrastar
- texto, copy, mensagem, template, artigo, ajuda, notificação
- acessibilidade, leitor de tela, contraste, teclado, WCAG
- idioma, tradução, moeda, fuso, formato de data
- primeiro acesso, cadastro, tutorial, setup inicial, convite

> **Os dois eixos precisam ser diferentes.** Reenumerar por seção depois de enumerar por seção confirma o critério, não o universo. E `pass1_only` em massa é achado **sobre esta lista** — significa que os gatilhos envelheceram.

## 4. Relações intra-onda

As arestas entre as lentes desta onda vivem em `_core/LENS_RELATION_MATRIX.md`, seção **"Arestas intra-onda"** — artefato **derivado**, consultado, **nunca copiado para cá**. *Copiar a matriz para dentro do perfil recria exatamente a divergência de 57% que a derivação eliminou.*

Onda sem aresta intra-onda tem lentes mutuamente independentes — o que é **informação**, não lacuna.

## 5. Fronteira negativa — o que esta onda NÃO reivindica

| Não é desta onda | Onde é |
|---|---|
| Regra por trás da tela | Onda 2 |
| Estilo visual e tokens | `core/art-direction/` e a Lente 7 — aqui é **estrutura**, não estética |
| Rota e renderização | Lente 6 modela; aqui o alvo é a **necessidade** de superfície |
| Métrica de uso | Onda 8 (Lente 26) |

> **A fronteira negativa é o que impede a onda de inchar.** Sem ela, toda onda tende a reivindicar todo conceito que a toca de longe — e um inventário que reivindica tudo deixa de discriminar qualquer coisa.

Alvo excluído aqui **não some**: ele carrega `also_in_waves[]` apontando o destino, para que a onda dona saiba que ele já foi visto.
