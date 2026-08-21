---
description: "Fix com propagacao ao Brain. Registra bug em log estruturado, diagnostica causa raiz, corrige codigo, e propaga para specs e artefatos afetados."
argument-hint: "[descricao do bug]"
non_user_invocable: false
protocol_skill_role: public_invocable
allowed-tools: [Read, Write, Edit, Glob, Grep, Bash]
---

# /fix — Fix com Propagacao ao Brain

## Contexto

O usuario quer corrigir um bug com rastreabilidade e propagacao ao Brain.

## Instrucoes

1. Resolver o contexto do projeto lendo `metadata.yaml`.
2. Receber descricao do bug do usuario.
3. Acionar `evolving-router` para classificar o bug:
   - Fix isolado (Rota E): Bug simples sem impacto em specs. Nao abre branch.
   - Fix com propagacao: Bug que revela falha na spec ou modelagem — pode exigir evolution branch. **Aviso importante:** se o router decidir criar uma branch, `metadata.yaml#active_track` sera atualizado automaticamente para a nova branch sem que o usuario invoque `/track` explicitamente. Informar o usuario antes de prosseguir.
4. Acionar `evolving-bugfix`:
   - Registrar bug no log estruturado (`{slug}-brain/evolution/bug-log.md`).
   - Diagnosticar causa raiz.
   - Implementar correcao + teste de regressao.
   - Se necessario, propagar ao Brain (atualizar specs, sinalizar modelagens).
5. Human-gate para propagacao ao Brain.
6. **Back-link reverso automatico** (conforme `_core/ANCHOR_RESOLUTION_PROTOCOL.md` Secao 13): apos `evolving-bugfix` gravar entrada no `bug-log.md` com `manual_edges[]` (apontando lentes/specs invalidadas ou de onde derivam) e apos atualizacoes propagadas no Brain, invocar `/brain-map reverse-link-only` para back-fillar `consumers[]` nos artefatos-alvo. Operacao idempotente, sem human-gate.
   - **(v1.157.0+) Conferir a regra 7 antes de fechar:** toda entrada com `brain_impact.brain_update_needed: true` tem `manual_edges[]` apontando o `brain_update_ref`? O motor emite `bug_brain_impact_unlinked` no rebuild (o validador que a regra 7 prometia desde v0.10.0 e nao existia); este passo corrige NO ATO — acrescentar o manual_edge junto do fix e mais barato que descobrir o impacto orfao no proximo rebuild. E gravar `brain_propagation` (agora declarado no schema) com o que a propagacao efetivamente tocou.
