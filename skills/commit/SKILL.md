---
description: "Commit com human-gate. Aciona git-ops para criar commit com aprovacao explicita, mostrando staged changes, mensagem proposta, e efeito esperado."
argument-hint: "[mensagem de commit ou vazio para geracao automatica]"
non_user_invocable: false
protocol_skill_role: public_invocable
allowed-tools: [Read, Glob, Grep, Bash]
---

# /commit — Commit com Human-Gate

## Contexto

O usuario quer fazer commit das mudancas com rastreabilidade e aprovacao.

## Instrucoes

1. Resolver o contexto do projeto lendo `metadata.yaml`.
2. **Step 0 — Sincronizar committer canonico (v1.9.0+; TRAVA DURA v1.34.0, obrigatorio).** Antes de qualquer outra acao, aplicar protocolo "Resolucao de Committer canonico" descrito em `agents/transversal/git-ops.md` (parse YAML robusto via Python stdlib):
   - Ler `{brain-root}/metadata.yaml#git_author.name` e `git_author.email` (parse robusto — nao grep/sed)
   - **Fail-closed:** se `git_author` ausente/ilegivel, bloquear (committer oficial e obrigatorio, P10).
   - Comparar com `git config user.name` e `user.email` no `.git/` local do `{repo-root}/`
   - Se divergem: auto-corrigir via `git config user.name "<metadata_name>"` + `git config user.email "<metadata_email>"` no repo local + warn ao operador
   - Operacao **silenciosa** quando ja sincronizado
   - Razao: o committer e SEMPRE o `metadata.yaml#git_author` (o unico committer oficial cadastrado no /init) — trava dura, ignorando heranca de `git config global`. Operador nao precisa mais solicitar manualmente.
3. **Sync pre-requisito sugerido (v1.1.0+, nao bloqueante):** verificar se ha divergencia Brain ↔ App pendente consultando `metadata.yaml#last_sync_at` ou comparando timestamp do ultimo `/brain-map rebuild` com o ultimo commit do projeto. Se ha indicio de drift (snapshot do grafo defasado, anchors com `status: stale` ou `broken`, ou ausencia de `/sync` recente apos mudancas de modelagem/spec): sugerir ao usuario:
   ```
   Recomendado antes de /commit: /sync ou /brain-map rebuild
     Reason: detectada possivel divergencia Brain ↔ App (snapshot defasado / anchors stale / sync ausente).
     Pular nao bloqueia commit, mas pode introduzir commit com estado inconsistente do grafo.
   ```
   Usuario decide prosseguir ou rodar `/sync` antes. Decisao registrada como nota informativa, sem bloqueio.
4. Acionar `git-ops` em modo commit.
5. O agente:
   - Mostra arquivos staged e unstaged no `{repo-root}/` (single-repo v1.9.0+ — Brain + App + core/ podem ser misturados livremente no mesmo commit).
   - Propoe mensagem de commit em **Conventional Commits** por default (`feat|fix|refactor|docs|test|chore(escopo): ...`) + **rastreabilidade** no corpo (ids de delivery/task da fatia em andamento, quando ha contexto SDD ativo) — **proposta, nunca enforcement** (a convencao de commit e decisao de projeto no eixo da Lente 25/Release; o plugin sugere, o operador edita livremente antes do human-gate).
   - Mostra estado atual do repositorio.
   - Mostra efeito esperado do commit.
   - Usa autoria do `metadata.yaml#git_author` ja sincronizada no Step 0.
6. Pedir confirmacao explicita do usuario (human-gate).
7. **Guardrail P10 (anti-credito-de-IA, v1.5.0+; endurecido v1.34.0 — regra dura):** o agente NAO gera nenhum trailer/footer de credito de IA ao montar a mensagem. Antes de executar `git commit`, validar a mensagem (titulo + body + rodape) contra os 4 regexes declarados em `agents/transversal/git-ops.md` secao "Guardrail anti-credito-de-IA em historico Git" (Co-Authored-By + footer `Claude-Session:`/de sessao + "Generated with ..." + assinatura terminal). Em match, bloquear com mensagem canonica e parar — P10 e principio inviolavel, override do operador nao se aplica.
8. Executar commit apos validacao do guardrail.
9. Confirmar resultado.
