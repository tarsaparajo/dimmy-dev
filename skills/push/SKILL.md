---
description: "Push com human-gate. Aciona git-ops para push com aprovacao explicita, mostrando commits a serem enviados, branch, remoto, e reversibilidade."
argument-hint: "[branch ou vazio para branch atual]"
non_user_invocable: false
protocol_skill_role: public_invocable
allowed-tools: [Read, Glob, Grep, Bash]
---

# /push — Push com Human-Gate

## Contexto

O usuario quer fazer push para o repositorio remoto.

## Instrucoes

1. Resolver o contexto do projeto lendo `metadata.yaml`.
2. **Verificar que `repositories.project` esta configurado** (v1.9.0+ — single-repo). Se null: bloquear com mensagem instruindo `/repo-config --project <url>`.
3. **Step 0 — Sincronizar committer canonico (v1.9.1+; TRAVA DURA v1.34.0, obrigatorio).** Mesmo padrao do `/commit` Step 0: aplicar protocolo "Resolucao de Committer canonico" descrito em `agents/transversal/git-ops.md` (parse YAML robusto):
   - Ler `{brain-root}/metadata.yaml#git_author.name` e `git_author.email` (parse robusto — nao grep/sed)
   - **Fail-closed:** se `git_author` ausente/ilegivel, bloquear (committer oficial obrigatorio, P10).
   - Comparar com `git config user.name` e `user.email` no `.git/` local do `{repo-root}/`
   - Se divergem: auto-corrigir via `git config` local + warn ao operador
   - Operacao **silenciosa** quando ja sincronizado
   - **Razao especifica do /push:** se operador commitou via `git commit` direto (fora do plugin), o committer pode ter ficado errado — Step 0 detectaria pre-push + re-configuraria `.git/config` local antes que futuros commits saiam com nome incorreto. Tambem garante que merge commits feitos no push (se houver) usem committer canonico.
4. Acionar `git-ops` em modo push.
5. O agente:
   - Resolve `{repo-root}/` (single-repo v1.9.0+).
   - Mostra branch e remoto (lido de `metadata.yaml#repositories.project`).
   - Mostra quantos commits serao enviados.
   - Mostra efeito esperado.
   - Explica como reverter se necessario.
6. Pedir confirmacao explicita do usuario (human-gate).
7. Executar push apos aprovacao.
8. Confirmar resultado.
