# ABSTRACTION/cli-tool/AXES_CATALOG — Eixos de Abstracao para CLI Tools

**Tipo:** Documento canonico — eixos especificos para CLI.
**Companheiro:** `_core/ABSTRACTION/cli-tool/TAXONOMY.md`.

---

## Filosofia

CLI tools tem eixos derivados de POSIX, pipes, shell integration, distribuicao via package managers.

---

## Refinamentos dos 18 eixos genericos sob lente CLI

### Eixo 1 — Provider Abstraction em CLI

Provider tipicamente = lib externa (HTTP client, OAuth, formatador). Trocar = dependency change.

### Eixo 2 — Environment Abstraction em CLI

Ambiente = env vars + config file + profile + flag. Precedence claro.

### Eixo 10 — Resource Abstraction em CLI

Recursos: CPU/memoria limit (CI tipicamente restrito), disco (cache `~/.{tool}/`), network.

### Eixo 12 — Identity Abstraction em CLI

OAuth Device Flow (device code) OR PAT (Personal Access Token). Storage em OS keychain.

### Eixo 14 — Execution Abstraction em CLI

One-shot (default) vs daemon (long-running watcher) vs REPL (interactive shell).

### Eixo 18 — State Abstraction em CLI

State stateless tipicamente. Quando stateful: profile / context / workspace persistido em config.

---

## Eixos novos especificos de CLI

### Eixo cli-1 — POSIX Compliance — "respeita conventions"

Flags GNU-style, exit codes padronizados, SIGPIPE handling, stdin pipe detection.

### Eixo cli-2 — Output Format Negotiation — "como adaptar output"

TTY interactive: human-readable + colors. Piped: JSON/TSV plain. Flag --format override.

### Eixo cli-3 — Config Discovery Strategy — "ordem de precedence"

Flag > env var > project config (`.{tool}rc`) > user config (`~/.config/{tool}/config`) > default. XDG spec.

### Eixo cli-4 — Distribution Channel — "como users instalam"

Homebrew, apt, yum, npm, pip, cargo, go install, scoop, winget, snap, direct binary.

### Eixo cli-5 — Update Strategy — "como push updates"

Self-update (`tool upgrade`) OR package manager OR notification de versao nova.

### Eixo cli-6 — Plugin Architecture — "como extensoes externas funcionam"

PATH-based (`git-foo`) OR registered in config OR npm-style plugin install.

### Eixo cli-7 — Shell Completion Strategy

bash, zsh, fish, PowerShell completions. Auto-generated OR manual.

### Eixo cli-8 — Auth Method Strategy

OAuth Device Flow, PAT, SSH key (git-style), kerberos, mTLS cert.

### Eixo cli-9 — Profile / Context Multi-Tenant

`kubectl config use-context`, `aws --profile`, `gcloud config configurations`. Multi-context CLI.

### Eixo cli-10 — Interactive vs Scripted Mode

Detectar TTY + adaptar. `--interactive` flag para forcar. `--no-prompt` para CI.

---

## Cross-platform consistency

| Eixo CLI | Regra ↔ backend |
|----------|-------------------|
| Auth | OAuth Device Flow → token em keychain |
| Sync | CLI consume backend API; cache local em `~/.{tool}/cache` |
| Versioning | CLI versao + API versao reportados em backend |

## Historico de versoes

| Versao | Data | Mudancas |
|--------|------|----------|
| 1.0.0 | 2026-05-27 | v1.12.0 inicial. 6 refinamentos + 10 eixos especificos CLI. |
