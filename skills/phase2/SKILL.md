---
description: "Executa Fase 2 de lente especifica ou todas as 15 lentes que tem contextualizacao pos-Stack Gate."
argument-hint: "[numero da lente (ex: 3) ou 'all' para todas]"
non_user_invocable: false
protocol_skill_role: public_invocable
allowed-tools: [Read, Write, Edit, Glob, Grep]
---

# /phase2 — Fase 2 Pos-Stack Gate

## Contexto

O usuario quer executar a Fase 2 de uma ou mais lentes, que contextualiza a modelagem agnostica com as decisoes de stack.

## Instrucoes

1. Resolver o contexto do projeto lendo `metadata.yaml`.
2. Ler `metadata.yaml#active_track`. Resolver path de gravacao via track ativa (trunk: `{brain}/modeling/wave-{N}/`; branch: `{brain}/modeling/branches/{slug}/wave-{N}/`). Se ausente: auto-migrar para `{ type: trunk }` e avisar.
3. **Verificar pre-requisito canonico (v1.5.0+) — Stack Gate fechado:** resolver `{brain}/gates/stack/` (em branch: precedencia `{brain}/gates/branches/{slug}/stack/` com `_mode.md` valido sobre o trunk). Esperado: pelo menos um `adr-NNN-*.md` com `status: accepted` declarando stack concreto. Se ausente:
   ```
   BLOQUEIO — Stack Gate nao fechado.
     /phase2 exige Stack Gate fechado (Phase 2 reprocessa lentes agnosticas com decisoes de stack concreta).
     Acao: rodar `/gate-stack` apos Onda 7 completa e wave-review aprovado.
   ```
   Override: `metadata.yaml#tracks[<active>].overrides[]` categoria `gate_stack_bypass`, severidade `critical`, justificativa obrigatoria, TTL 14 dias. Nao default.
4. Interpretar o argumento:
   - **Numero de lente (ex: `3`):** Executar Fase 2 apenas desta lente.
   - **`19` (v1.53.0+):** Executar a **fase 2 leve OPCIONAL** da Lente 19 (Custo) — produz `lens-19-cost.phase-2.md` com o substrato de precificacao (numeros reais via AWS Pricing MCP quando stack AWS, senao web_search; unit economics + COGS + margem + impostos declarados pelo operador + `pricing_inputs`). Fora do conjunto obrigatorio; NAO seta `phase_2_completed`.
   - **`all`:** Executar Fase 2 de todas as 15 lentes na sequencia recomendada.
   - **Sem argumento:** Mostrar quais lentes tem Fase 2 pendente e perguntar.
5. **Snapshot freshness gate (P16, ANTES do write):** invocar `/brain-map check`. Se reportar diff (`stale=true`), pausar e oferecer ao usuario: (a) `/brain-map rebuild` antes de prosseguir (recomendado), ou (b) prosseguir registrando `evidence.graph_snapshot.stale_at_read: true` em cada lente reprocessada (auditavel). Capturar `run_id` corrente de `_graph/index.yaml` e `consulted_at` ISO-8601 — agentes de lente em modo Phase 2 DEVEM incluir `evidence.graph_snapshot.run_id` no frontmatter dos outputs gerados.
6. Acionar o agente `phase-2-orchestrator` (ou o agente da lente especifica em modo Fase 2).
7. O agente contextualiza a modelagem agnostica com as decisoes de stack.
8. Gravar output atualizado em `{brain}/modeling/wave-{N}/` (trunk) ou `{brain}/modeling/branches/{slug}/wave-{N}/` (branch), com `evidence.graph_snapshot` preenchido (P16, v1.2.0+).
9. **Back-link reverso automatico** (conforme `_core/ANCHOR_RESOLUTION_PROTOCOL.md` Secao 13): apos cada lente reprocessada gravar com `sources[]`/`manual_edges[]` apontando para ADRs de stack + ADRs de architecture, invocar `/brain-map reverse-link-only` para back-fillar `consumers[]` nos ADRs referenciados. Em modo `all` (todas as 15 lentes), invocar uma unica vez ao final da sequencia. Idempotente, sem human-gate.
10. **Atualizar progresso da track ativa em `metadata.yaml#tracks` (v0.12.0+) — Finding #1/#3:**
    - Quando todo o conjunto de lentes solicitado concluir (modo `all`: todas as 15 lentes; modo lente individual: essa lente):
      - Se todas as 15 lentes de Fase 2 estiverem concluidas: `tracks[<active>].phase_2_completed: true`.
      - Caso contrario (lente individual — progresso parcial): `tracks[<active>].phase_2_completed: false` (ou manter `inherited` se a branch nao tocou nenhuma lente de Fase 2 ainda e esse e o primeiro passo — trocar de `inherited` para `false` ao primeiro delta de Fase 2).
    - `tracks[<active>].current_phase: modeling` (Fase 2 ainda e modelagem).
    - `tracks[<active>].last_activity_at = <agora>`.
    - Se `tracks` ausente em metadata legado: auto-migrar conforme regra 7 do `schemas/project/metadata-schema.md` antes de escrever. **Nao escrever** em campos globais removidos em v0.12.0.
11. Acionar `/brain-map rebuild` para atualizar o mapa textual + snapshot do grafo.
12. **Storybook trigger pos-Phase 2 da Lente 7 (v1.1.0+):** se a execucao incluiu reprocessamento da Lente 7 (Componentes) e o Stack Gate declara Storybook na stack escolhida, sugerir ao usuario rodar `/storybook` apos conclusao para gerar/atualizar stories concretas baseadas na decisao tecnologica final. Mensagem canonica:
    ```
    Lente 7 reprocessada com stack concreta. Sugerido:
      /storybook   # gera/atualiza storybook concreto baseado em phase_2_delta da Lente 7
    Pular nao bloqueia, mas componentes ficam sem stories ate /storybook rodar.
    ```
    Se a stack nao inclui Storybook (ou Stack Gate nao executado): nao sugerir.

## Lentes com Fase 2

Lentes 3, 7, 8, 10, 11, 12, 13, 17, 21, 22, 23, 25, 26, 31, 32.

**Fase 2 leve opcional (v1.53.0+):** a **Lente 19 (Custo)** ganha uma fase 2 leve **opt-in** via `/phase2 19` — fora do conjunto obrigatorio acima; produz o substrato de precificacao com numeros reais do provedor (unit economics, COGS, margem vs Lente 24, impostos declarados pelo operador). **Nao conta para `phase_2_completed`** — e opcional e nao altera o conjunto obrigatorio.

## Sequencia Recomendada

Plataforma → Dados → Eventos → Sistemas → Estrutural → Integracoes → Orquestracao → Harness AI → Componentes → Superficies → Observabilidade → Release → Testes → Dados de Produto → Static Code Quality.
