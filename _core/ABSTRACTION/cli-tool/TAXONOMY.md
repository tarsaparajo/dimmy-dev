# ABSTRACTION/cli-tool/TAXONOMY — Refinamentos de Abstracao para CLI Tools

**Tipo:** Documento canonico — taxonomia de abstracao especifica para ferramentas de linha de comando.
**Consumidor primario:** `abstraction-foresight` quando briefing detecta superficie CLI.
**Companheiro:** `_core/ABSTRACTION/cli-tool/AXES_CATALOG.md`.
**Heranca canonica:** complementa `_core/ABSTRACTION/core/TAXONOMY.md`.

---

## Filosofia

CLI tools sao **plataforma distinta** com filosofia propria:

1. **One-shot execution por default.** CLI start → executa → exit. Sem lifecycle complexo (excecao: daemons, REPLs, long-running watchers).
2. **Contracts via stdin/stdout/stderr + exit codes.** Saida estruturada (JSON, TSV) para piping. Exit code 0 = sucesso, !=0 = falha tipada.
3. **POSIX compliance e respeitado.** Flags GNU-style (--long-option) + short (-o). Subcommand pattern (git, kubectl, docker, npm). Pipes, redirects, signals (SIGINT, SIGTERM, SIGKILL).
4. **Config discovery convencional.** XDG Base Directory Spec, `~/.{tool}rc`, env vars, command-line flags. Precedence: flag > env > config file > defaults.
5. **Cross-shell + cross-OS.** bash, zsh, fish, PowerShell, cmd. Linux, macOS, Windows. Path separators, line endings.
6. **Distribution via package managers.** Homebrew, apt, yum, npm, pip, cargo, go install, scoop, winget. Cada um com filosofia + auditoria propria.

---

## Camadas refinadas (sob lente CLI)

### Provider (Strategy) — CLI

Provider tipicamente = libs externas que CLI consome:
- HTTP client libs.
- Auth libs (OAuth device flow tipicamente).
- Output formatters (JSON, YAML, TSV, tabela).
- Spinner / progress bar libs.
- TUI libs (Bubble Tea, blessed, prompt-toolkit, fzf).

### External System — CLI

- Backend proprio (REST/GraphQL/gRPC).
- File system local.
- OS shell / env vars.
- Outros CLI tools via pipes.
- Cloud APIs.

### Camadas novas (especificas CLI)

#### Camada nova cli-1 — Command Hierarchy

Comandos + subcomandos + flags + arguments. Pattern git-style: `tool subcommand --flag arg`.

#### Camada nova cli-2 — Input/Output Contract Layer

stdin (interactive vs piped), stdout (structured vs human), stderr (logs/erros), exit codes. Output format negotiable (--json, --format).

#### Camada nova cli-3 — Config Discovery Layer

Flag > env var > config file > default. XDG paths. Profile support (--profile prod).

#### Camada nova cli-4 — Shell Integration Layer

Completion (bash, zsh, fish, PowerShell). Aliases. Prompt integration.

---

## Padroes de composicao especificos de CLI

| # | Padrao | Pergunta que responde | Exemplo |
|---|--------|------------------------|---------|
| c1 | **Command / Subcommand / Flag** | Como estruturar interface CLI? | `git commit -m "msg"`, `kubectl get pods --namespace=x` |
| c2 | **Pipeable Output** | Como saida pode ser consumida por outro CLI? | `tool list --format=json | jq` |
| c3 | **Interactive vs Non-Interactive Mode** | Como detectar TTY e adaptar? | `isatty(stdout)` — se sim, output colorido + tabela; senao, JSON |
| c4 | **Profile / Context Switch** | Como gerenciar multiplos contextos? | `kubectl config use-context prod`, `aws --profile staging` |
| c5 | **Shell Completion Generation** | Como gerar completions per shell? | `tool completion bash > /etc/bash_completion.d/tool` |
| c6 | **Plugin Discovery (PATH-based)** | Como CLI carrega plugins externos? | `git-foo` no PATH = subcomando `git foo` (kubectl-style) |
| c7 | **OAuth Device Flow** | Como auth sem browser local? | Display code + URL; usuario abre em outro device; CLI poll backend |
| c8 | **Progressive Disclosure (--help)** | Como expor capacidade gradualmente? | `tool --help` curto; `tool subcmd --help` detalhado |

---

## Painel administrativo — componentes para CLI

| Componente | Manifestacao CLI |
|------------|------------------|
| Provider Resolver | Profile / context resolve qual backend / org / tenant |
| Feature Flags | Tipicamente via backend Remote Config + cache local em `~/.{tool}/cache` |
| Versioning | `tool --version`, `tool upgrade` |
| Updates | Self-update (`tool upgrade`) OR via package manager |
| Telemetry | Opt-in (CLI tools tem audiencia tecnica sensitiva a tracking) |
| Audit Logs | Tipicamente backend; CLI envia eventos via API |

---

## Heuristicas especificas de CLI

- **Exit code 0 = sucesso, nao zero = falha. Sempre.** Exit code 1 = generic error. 2 = misuse. 126 = permission. 127 = not found. Quebrar isso quebra pipelines.

- **stderr para logs, stdout para data.** Misturar quebra piping. `tool > output.json` espera so data; logs em stderr.

- **--quiet e --verbose sao convencao universal.** `-q` silencia tudo exceto erros, `-v` aumenta verbosity, `-vvv` debug.

- **JSON output e padrao para automacao.** Adicionar `--json` OR `--format=json` em todo comando que retorna data.

- **Cores so se TTY.** `if isatty(stdout): print(colored)` else plain. Suportar `NO_COLOR` env var, `FORCE_COLOR` env var.

- **Idempotent commands.** `tool apply` deve ser idempotente — rodar 2x nao quebra. Estado declarativo > estado imperativo.

- **--dry-run para acoes destrutivas.** `tool delete --dry-run` mostra o que faria sem fazer.

- **Confirmation para acoes destrutivas.** `tool delete x` pede confirmacao a menos que `--yes` / `-y`.

- **Errors actionable.** "Error: connection refused" e ruim. "Error: cannot connect to backend at https://x. Check network or run `tool config set backend-url=...`" e bom.

- **Help auto-generated.** Tool framework (Cobra Go, Click Python, Yargs Node, Clap Rust) gera --help. Manter atualizado.

- **Stdin pipe detection.** `if not isatty(stdin): read stdin as input data`. Permite `cat data.json | tool process`.

- **Exit on SIGPIPE corretamente.** `tool | head -n 10` deve nao crashar quando head fecha pipe.

- **Progress bars so se TTY + se operacao demorada.** Sem progress em scripts automatizados (poluiria logs).

- **Atomicidade no filesystem.** Escrita parcial = file corrompido. Escrever em temp + rename atomico.

- **Auth credenciais NUNCA em flags.** `tool --token=abc` aparece em `ps`. Usar env var OR config file OR OS keychain.

---

## Arquetipos de produto CLI

### Arquetipo CLI-A — Developer Tool

**Contexto:** ferramenta para devs (formatador, linter, scaffolder, deploy tool).

**Combinacao base:**
- Distribuido via npm / cargo / pip / go install / brew.
- Auto-update via package manager.
- Sem backend tipicamente.
- Output JSON-first.

### Arquetipo CLI-B — Cloud / Platform Companion

**Contexto:** CLI de plataforma SaaS (aws, gcloud, kubectl, gh, vercel, supabase, fly).

**Combinacao base:**
- Backend = API publica da plataforma.
- Auth via OAuth device flow + token em OS keychain.
- Multi-profile / multi-context.
- Plugin architecture (gh extensions, kubectl plugins).

### Arquetipo CLI-C — System / Operations Tool

**Contexto:** ferramenta de sysadmin / SRE (htop, jq, fzf, ripgrep).

**Combinacao base:**
- Single binary distribuido via brew / apt / direct.
- Sem backend.
- Performance critical (compilado, low overhead).

### Arquetipo CLI-D — Build / CI Tool

**Contexto:** ferramenta que roda em CI (jest, eslint, prettier, semantic-release).

**Combinacao base:**
- npm / pip dependency.
- Output structured for CI consumption.
- Caching agressivo.
- Sem auth (CI tem own credentials).

---

## Gatilhos de deteccao

### Modalidade explicita

- Termos: "CLI", "command line", "terminal", "linha de comando", "shell", "binario", "executavel".

### Modalidade implicita

- Briefing menciona "rodar em CI", "automacao", "script" -> CLI.
- Briefing menciona "developer experience" + "rodar localmente" -> CLI tool.

---

## Anti-padroes especificos CLI

- **Mensagens de erro sem context.** "Error" sozinho = inutil. Codigo, contexto, sugestao.
- **Output sempre em JSON mesmo em TTY interactive.** Humanos querem ler. Detectar TTY.
- **Cores sem detectar TTY.** Pipe captura escape sequences = quebra.
- **Sem --version.** Impossivel debugar versao.
- **Sem completion script.** Reduz UX em 50%.
- **Token em flag.** Vaza em ps + bash history.
- **--force como default.** Acoes destrutivas precisam de confirmacao.
- **Quebrar SIGPIPE.** Pipeline classic quebra.
- **Multiple positional args ambiguos.** `tool a b c` — quem e quem? Usar flags.

---

## Conexao com core e outras plataformas

### Heranca do core

11 camadas, 15 padroes, 14 heuristicas: aplicaveis.

### Refinamentos sobre o core

- 4 camadas novas (Command Hierarchy, I/O Contract, Config Discovery, Shell Integration).
- 8 padroes especificos.
- 15 heuristicas especificas.

### Cross-platform consistency

| Eixo CLI | Regra ↔ backend |
|----------|-------------------|
| Auth | OAuth Device Flow (cli mostra code + URL, user open in browser, cli poll). Token em OS keychain. |
| Sync | CLI tipicamente stateless contra backend. Cache em ~/.{tool}/cache. |
| Feature Flag | Backend Remote Config + cache local. Reset via `tool config refresh`. |
| Updates | Self-update OR package manager. |

---

## Limites

- Stack (Go vs Rust vs Node vs Python) -> Stack Gate.
- Plugin marketplace -> lens-31-surfaces.

---

## Referencias cruzadas

- **Core:** `_core/ABSTRACTION/core/TAXONOMY.md`
- **Axes:** `_core/ABSTRACTION/cli-tool/AXES_CATALOG.md`

## Historico de versoes

| Versao | Data | Mudancas |
|--------|------|----------|
| 1.0.0 | 2026-05-27 | v1.12.0 inicial. 4 camadas + 8 padroes + 15 heuristicas + 4 arquetipos + 9 anti-padroes. |
