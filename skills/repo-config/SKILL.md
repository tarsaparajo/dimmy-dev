---
description: "Configura ou atualiza metadata.yaml#repositories.project (v1.9.0+ — single-repo) — remoto git do projeto consumido pelo agente git-ops para commit/push/PR. Sem esse campo, operacoes git que exigem remoto sao bloqueadas."
argument-hint: "[--project <url>] [--clear-project]"
non_user_invocable: false
protocol_skill_role: public_invocable
allowed-tools:
  - Read
  - Edit
  - Bash
  - Glob
---

# /repo-config — Configuracao de Repositorio Git (single-repo v1.9.0+)

## Contexto

`metadata.yaml#repositories.project` declara o remoto git **unico** do projeto, consumido pelo agente `git-ops` para operacoes de commit/push/PR/merge.

**Single-repo canonico v1.9.0+:** o `{repo-root}/` (raiz do projeto, contendo `{slug}-brain/`, `{slug}-app/`, `core/`) e um **unico repositorio git**. Versoes anteriores tinham 2 repos separados (`repositories.app` + `repositories.brain`) — consolidado em v1.9.0 via `migrations/v1.8.1-to-v1.9.0.md`.

Quando `repositories.project` e `null`, operacoes que exigem remoto sao bloqueadas com mensagem instruindo configuracao via esta skill. Esta skill e o caminho dedicado e didatico para popular ou atualizar esse campo.

## Argumentos

- **Sem argumento**: modo interativo. Lista estado atual e oferece coleta do remoto via prompt.
- **`--project <url>`**: define `repositories.project = <url>`. URL deve ser SSH (`git@github.com:org/repo.git`) ou HTTPS (`https://github.com/org/repo.git`).
- **`--clear-project`**: define `repositories.project = null` (operacoes git que exigem remoto passam a bloquear).

## Instrucoes

### 1. Resolver contexto

Localizar `{slug}-brain/metadata.yaml` via Brain Root Resolution. Resolver `{repo-root}/` = pai do brain root. Se nao encontrar metadata, parar:
> "Nao ha projeto Dimmy materializado nesta pasta. Esta skill so opera apos `/init`."

### 2. Carregar estado atual

Ler `metadata.yaml#repositories`. Se ausente: estrutura inicial vazia
```yaml
repositories:
  project: null
```

**Caso legado:** se metadata ainda tem campos antigos `repositories.app` + `repositories.brain` (projeto pre-v1.9.0 sem migracao aplicada), avisar:
> "Detectado layout legado `repositories.{app,brain}`. Rode `/migrate-project` para consolidar em `repositories.project` (single-repo v1.9.0+) antes de prosseguir. Abortando."

### 3. Modo interativo (sem argumento)

Apresentar:
```
Configuracao de repositorio git (single-repo v1.9.0+):

Estado atual:
  project: {repositories.project | "(nao configurado)"}

Acoes possiveis:
  a) Configurar/atualizar remoto do projeto
  b) Limpar (clear) remoto do projeto
  c) Sair

Escolha:
```

Para `a`, prompt:
```
URL do remoto (SSH preferida: git@github.com:org/repo.git; ou HTTPS):
```

Validar formato (regex basica): SSH `^git@[\w\.-]+:[\w\.-]+/[\w\.-]+(\.git)?$` ou HTTPS `^https?://[\w\.-]+/[\w\.-]+/[\w\.-]+(\.git)?$`. Se nao bater: avisar e re-prompt.

Para `b`: confirmar com human-gate antes de limpar.

### 4. Modo direto (com argumentos)

Para `--project <url>`: validar URL como acima e gravar.
Para `--clear-project`: confirmar com human-gate single-step:
```
Confirmar limpar repositories.project? Operacoes git que exigem remoto serao bloqueadas. (s/N)
```

### 5. Validacao adicional (best-effort)

Para a URL configurada, executar `git ls-remote --exit-code {url}` (timeout 10s) para verificar conectividade. Reportar:
- **Sucesso**: "Conectividade OK."
- **Falha de auth**: "Aviso: `git ls-remote` retornou erro de autenticacao. Verifique chave SSH ou credenciais HTTPS. Configuracao salva mesmo assim."
- **Falha de rede ou repo inexistente**: "Aviso: nao foi possivel conectar ao remoto. Verifique URL. Configuracao salva mesmo assim."

Validacao e informativa — nao bloqueia gravacao (usuario pode estar offline temporariamente).

### 6. Aplicar via Edit

Edit cirurgico em `metadata.yaml`:
```yaml
repositories:
  project: "{nova_url ou null}"
```

Preservar outros campos do metadata.

### 7. Sincronizar `git remote` local

Se URL fornecida (nao null), opcionalmente configurar o `origin` local:

```bash
cd {repo-root}
current_origin=$(git remote get-url origin 2>/dev/null || echo "")
if [ -z "$current_origin" ]; then
  git remote add origin "{nova_url}"
elif [ "$current_origin" != "{nova_url}" ]; then
  # Confirmar com human-gate antes de mudar
  echo "Origin atual: $current_origin"
  echo "Novo origin:  {nova_url}"
  echo "Atualizar origin local para corresponder? (s/N)"
  # Se confirmado:
  git remote set-url origin "{nova_url}"
fi
```

### 8. Confirmar

```
Configuracao salva.
  project: {valor}

Proximas operacoes git via /commit, /push, /pr usarao este remoto.
```

## Cuidados

- **URLs SSH preferidas** quando o time usa chave SSH. HTTPS funciona com credential helper configurado no git local.
- **Nao tocar git_author**. Esta skill so toca `repositories`. Para configurar autor, editar manualmente em `metadata.yaml#git_author` ou via `/init` na inicializacao.
- **Validacao de conectividade e best-effort**. Falha de validacao nao impede gravacao — usuario pode estar offline ou em ambiente sem rede.
- **Idempotencia**: configurar a mesma URL duas vezes nao gera mudanca em diff.
- **Auditoria**: cada mudanca registra `repositories_history[]` com `{ field, previous_value, new_value, set_at, set_by: repo-config-skill }` (cap 10 entradas mais recentes).
- **Layout legado v1.8.x:** se metadata ainda tem `repositories.{app,brain}`, abortar e instruir `/migrate-project`.

## Quando invocar

- Apos `/init` (project-init pode popular `repositories.project` se URL foi fornecida; senao operador roda esta skill depois).
- Quando criar repo novo no GitHub/GitLab/etc e quiser apontar projeto para ele.
- Quando migrar projeto para novo remoto (ex: `git@github.com:old-org/repo.git` -> `git@github.com:new-org/repo.git`).
- Quando `/commit`, `/push`, `/pr` bloquearem com mensagem "repositories.project esta null".

## Referencias

- Schema: `schemas/project/metadata-schema.md` (regra 4 — bloqueio quando null; v1.9.0+ — single-repo)
- Agente `git-ops`: `agents/transversal/git-ops.md` (consumidor + protocolo committer canonico)
- Skills consumidoras: `/commit`, `/push`, `/pr`
- Migracao v1.8.x -> v1.9.0: `migrations/v1.8.1-to-v1.9.0.md` (consolidacao de repos separados em repo unico)
