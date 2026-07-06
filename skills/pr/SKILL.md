---
description: "Cria Pull Request com human-gate. Aciona git-ops para criar PR com titulo, descricao, branch source/target, e aprovacao explicita."
argument-hint: "[titulo do PR ou vazio para geracao automatica]"
non_user_invocable: false
protocol_skill_role: public_invocable
allowed-tools: [Read, Glob, Grep, Bash]
---

# /pr — Pull Request com Human-Gate

## Contexto

O usuario quer criar um Pull Request.

## Instrucoes

1. Resolver o contexto do projeto lendo `metadata.yaml`.
2. **Verificar que `repositories.project` esta configurado** (v1.9.0+ — single-repo). Se null: bloquear com mensagem instruindo `/repo-config --project <url>`.
3. **Step 0 — Sincronizar committer canonico (v1.9.0+, obrigatorio).** Aplicar protocolo "Resolucao de Committer canonico" descrito em `agents/transversal/git-ops.md` (igual a `/commit` Step 0) — garante que commits anteriores ja no PR foram criados com committer correto e que merge commit (se houver) tambem usara `metadata.yaml#git_author`.
4. **Sync pre-requisito sugerido (v1.1.0+, nao bloqueante):** verificar se ha divergencia Brain ↔ App pendente consultando `metadata.yaml#last_sync_at` ou comparando timestamp do ultimo `/brain-map rebuild` com os commits incluidos no PR. Se ha indicio de drift (snapshot do grafo defasado, anchors com `status: stale` ou `broken`, ou ausencia de `/sync` recente apos mudancas que entram no PR): sugerir ao usuario:
   ```
   Recomendado antes de /pr: /sync
     Reason: detectada possivel divergencia Brain ↔ App (snapshot defasado / anchors stale / sync ausente).
     Pular nao bloqueia PR, mas reviewers podem encontrar Brain dessincronizado do App proposto.
   ```
   Usuario decide prosseguir ou rodar `/sync` antes. Decisao registrada como nota informativa, sem bloqueio.
5. Acionar `git-ops` em modo PR.
6. O agente:
   - Identifica branch source (atual) e target (default do metadata).
   - Lista commits incluidos no PR.
   - Propoe titulo e descricao (baseado nas mudancas ou no argumento do usuario).
   - Relaciona com specs e tasks do Brain quando possivel.
   - Mostra efeito esperado.
7. Pedir confirmacao explicita do usuario (human-gate).
8. **Guardrail P10 (anti-credito-de-IA, v1.5.0+; endurecido v1.34.0 — regra dura):** o agente NAO gera nenhum credito de IA ao montar titulo/descricao. Antes de executar `gh pr create`, validar titulo e descricao (+ rodape) contra os 4 regexes declarados em `agents/transversal/git-ops.md` secao "Guardrail anti-credito-de-IA em historico Git" (Co-Authored-By + footer de sessao + "Generated with ..." + assinatura terminal). Em match, bloquear com mensagem canonica e parar — P10 e principio inviolavel, override do operador nao se aplica.
9. Criar PR apos validacao do guardrail.
10. Retornar URL do PR criado.
