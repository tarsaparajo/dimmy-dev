# Dimmy Dev — Plano de Implementação Multi-Provider
## Claude Code + OpenCode + Codex CLI

> **Status:** PLANEJAMENTO — nada implementado ainda. Aguardando aprovação do operador.
> **Natureza deste documento:** TEMPORÁRIO e PERSISTENTE. **Só o operador o exclui, quando estiver satisfeito.** O agente não sugere nem executa sua exclusão.
> **Modo de execução previsto:** AutoMode, após aprovação.
> **Versão-alvo:** `v1.28.0 → v1.29.0` (minor — novo contrato de substrato + camada multi-provider + migração).
> **Destino de materialização:** cópia adaptada ao lado (`dimmy-dev-multiprovider/`), preservando o original intacto até validar.

---

## 0. Sumário executivo

Transformar o `dimmy-dev` (hoje exclusivo do Claude Code) em **plugin multi-provider** que opera nativamente em **Claude Code**, **OpenCode** e **Codex CLI**, com três garantias inegociáveis:

1. **Substrato universal e byte-idêntico.** Brain/App/`core/`/`_strategic/` gerados são iguais em qualquer provider, nos mesmos paths. Um projeto iniciado em qualquer provider continua em qualquer outro. Mecanismo: **`AGENTS.md` = arquivo físico canônico real + `CLAUDE.md` = symlink relativo → `AGENTS.md`** (um único inode; cada provider lê seu nome nativo).
2. **Potencialização sem truncamento.** A harness mais rica de cada provider é aproveitada de forma **aditiva**, **nunca** reduzindo a complexidade do substrato nem defasando os outros providers.
3. **Todos os providers levantados ao máximo da sua harness.** **Claude Code, OpenCode e Codex** são tratados como **providers de pleno direito** — cada um elevado até onde sua harness alcança (decisão do operador, 2026-06-20: *"se o Codex é tão capaz, talvez ele não precise ser tratado como secundário... levante ele até onde ele conseguir"*). A pesquisa empírica (Codex CLI v0.141.0) mostrou que o Codex tem hooks Claude-shaped, skills, subagents, MCP e config de projeto — logo é **co-primário-capaz**. Onde a harness de um provider for genuinamente mais rasa, há **degradação graciosa** — mas o plugin **nunca** se rebaixa nem trunca o substrato/capacidade para caber em ninguém.

### Invariantes-mestre (MI) — governam todo o plano
- **MI-1 — Substrato byte-idêntico entre providers.** O que é gravado no disco não muda por provider. O provider muda só *como lê/dispara*, nunca *o que grava*.
- **MI-2 — Aditivo, nunca destrutivo.** Cada provider novo é adição. Nenhuma regressão nos existentes.
- **MI-3 — Canônico é fonte única.** O lift canônico (engine `global-plugins`) é a verdade; Claude, OpenCode e Codex são projeções.
- **MI-4 — Sem truncamento de capacidade nem de teto.** O plugin entrega sua potência máxima em **todos** os providers. Cada provider é elevado até o limite real da sua harness; degradação graciosa só onde for tecnicamente inevitável. O substrato/capacidade **nunca** é simplificado para caber em provider algum.
- **MI-5 — Fidelidade integral da harness do Claude Code.** A adaptação **não resume, não trunca, não condensa** nada da harness atual: os **73 agentes**, **61 skills**, **32 lentes × 2 artefatos do Portal**, **schemas**, **14 camadas estratégicas**, **13 arquétipos empíricos**, todos os **eixos de decisão (DAG)**, e — sobretudo — **o uso do grafo materializado** (graph-first P16, reverse_index, brokenness, conjuntos coesos P19, `evidence.graph_snapshot.run_id`) são projetados **na íntegra** e funcionam **identicamente** nos 3 providers. Conteúdo estratégico é preservado em fidelidade máxima. *(Matriz de preservação detalhada na §11, derivada da leitura integral do `_core/` — 179 arquivos.)*

---

## 1. Fatos verificados (a base empírica do plano)

> Toda decisão abaixo está ancorada em verificação real (não em suposição de treino).

### 1.1 Filesystem & substrato
- ✅ **Symlink funciona** no FS alvo (APFS): `ln -s AGENTS.md CLAUDE.md` lê através.
- ✅ **Grafo do Brain é filename-agnóstico** — nenhum `node_id`/edge codifica "CLAUDE.md"; o Brain-index é *output*, não nó. → Renomear `CLAUDE.md`→`AGENTS.md` **não altera `edges.yaml`/`index.yaml`**. (Maior de-risk.)
- ✅ Plugin **não é repo git** → "cópia ao lado" = cópia real para diretório irmão.
- ✅ **88 arquivos** mencionam "CLAUDE.md" (632 hits), mas só **15** são emissores/nomeadores de substrato; o resto refere-se ao `CLAUDE.md` *do próprio plugin* ou a CHANGELOG/prosa histórica (fora de escopo).

### 1.2 Claude Code (primário — baseline atual)
- Hooks via `hooks.json` (command-string) + `${CLAUDE_PLUGIN_ROOT}`. Eventos: `PostToolUse(Edit|Write|MultiEdit)`, `SessionEnd`.
- Lê `CLAUDE.md`. Agentes `.claude/agents/*.md`, skills `.claude/skills/*/SKILL.md`, MCP `.mcp.json`.

### 1.3 OpenCode (primário)
- ✅ Lê **`AGENTS.md`** primeiro, **`CLAUDE.md`** como fallback nativo (desligável via `OPENCODE_DISABLE_CLAUDE_CODE`). → `AGENTS.md` real + `CLAUDE.md` symlink serve ambos.
- ✅ **Sem command-hooks** — só plugin TS (`.opencode/plugin/`). Mas o plugin TS **roda shell** (Bun `$`) e tem `tool.execute.after` (≈PostToolUse) + `event:session.idle/ended` (≈SessionEnd). → wrap do **mesmo** `.py`.
- ✅ Agentes markdown (mesmo shape), skills (descobre inclusive de `.claude/skills/`), MCP em `opencode.json#mcp`.
- ⚠️ Ambiguidade `.opencode/plugin/` vs `plugins/` entre versões — fixar empiricamente no build.

### 1.4 Codex CLI v0.141.0 (secundário-capaz) — **muito mais rico que o esperado**
Verificado no install local + config-reference oficial:
- ✅ **Hooks lifecycle COMPLETOS, schema quase idêntico ao Claude:** `hooks.json` ou `[hooks]` inline, eventos `PreToolUse`, `PostToolUse`, `Stop`, `SessionStart`, `SubagentStart/Stop`, `UserPromptSubmit`, `PreCompact`, etc. Hooks **rodam comando shell** (`type:"command"`, `command`, `matcher`, `timeout`, `commandWindows`).
  - **stdin idêntico:** `session_id`, `cwd`, `hook_event_name`, `tool_name`, `tool_input`, `tool_response` (PostToolUse); `stop_hook_active`, `last_assistant_message` (Stop).
  - **stdout idêntico:** suporta `hookSpecificOutput.additionalContext`, `systemMessage`, `decision:"block"`, `continue`. → **O `brain_reverse_link_hook.py` roda no Codex quase sem alteração.**
  - Descoberta: `~/.codex/hooks.json`, projeto `.codex/hooks.json`, **plugin-bundled `hooks/hooks.json`**.
  - **Trust model:** hooks não-managed exigem trust (hash); `/hooks` para revisar; `--dangerously-bypass-hook-trust` p/ automação.
- ✅ **Skills reais:** `~/.codex/skills/<name>/SKILL.md` + `references/ agents/ scripts/ assets/` (mesmo shape). Frontmatter `name` + `description` + `metadata`.
- ✅ **Subagents:** eventos `SubagentStart/Stop` + `agents/openai.yaml` nos skills → orquestração multi-agente existe (profundidade a confirmar).
- ✅ **MCP:** `[mcp_servers.<id>]` (command/args/url/env/enabled/approval) + `codex mcp-server` (Codex *como* servidor) + `codex mcp add/list`.
- ✅ **`notify`:** array de comando, recebe JSON, evento `turn-ended` (canal de automação secundário).
- ✅ **Config projeto:** `.codex/config.toml` (overrides) + `project_doc_fallback_filenames` (AGENTS.md→fallbacks configurável) + `model_instructions_file`. Trust por projeto.
- ✅ **Plugins/marketplace:** `codex plugin add/list/marketplace`, `plugin.json` spec próprio.
- ⚠️ **Var de root do plugin:** Codex não usa `${CLAUDE_PLUGIN_ROOT}`. Resolver caminho do hook por path absoluto/var própria (a confirmar no build).
- ⚠️ **Profundidade de modelo/orquestração:** gpt-class vs opus; multi-agente possivelmente mais raso → degradação graciosa (MI-4).

### 1.5 Conclusão da pesquisa — Codex elevado a co-primário
Codex **não é** alvo passivo só-leitura **nem secundário**. Tem hooks Claude-shaped, skills, subagents, MCP e config de projeto. Roda o **mesmo `.py`**, o **mesmo `AGENTS.md`** (symlink já serve), as **mesmas skills**. Os deltas reais são pequenos e contornáveis: nome da var de root (resolvível via A4), trust de hook (política managed / flag), e — único delta de fundo — possível profundidade de orquestração multi-agente (a validar empiricamente). **Decisão (operador, 2026-06-20):** Codex é **co-primário**, levantado até o limite real da sua harness. Nada disso exige tocar no substrato.

### 1.6 Matriz de capacidade por provider

| Capacidade | Claude Code | OpenCode | Codex CLI |
|---|---|---|---|
| Lê substrato (`AGENTS.md`+symlink) | `CLAUDE.md` (symlink) | `AGENTS.md` nativo | `AGENTS.md` nativo |
| Hook pós-edição | `PostToolUse` (command) | `tool.execute.after` (TS) | `PostToolUse` (command) ✅ |
| Hook fim-de-sessão | `SessionEnd` (command) | `event:session.idle` (TS) | `Stop` (command) ✅ |
| Roda o mesmo `.py` | direto | via wrap TS (Bun `$`) | direto |
| `additionalContext` ao assistente | nativo | bridge (toast/client) | nativo ✅ |
| Agentes (.md) | ✅ 73 | ✅ (mesmo shape) | ✅ (subagents; profundidade a validar) |
| Skills (SKILL.md) | ✅ 61 | ✅ | ✅ |
| MCP | `.mcp.json` | `opencode.json#mcp` | `[mcp_servers]` |
| Var root do plugin | `${CLAUDE_PLUGIN_ROOT}` | path do plugin | path próprio (sem a var) |
| Papel | **primário** | **primário** | **co-primário-capaz** |

### 1.7 Decisões confirmadas pelo operador
- Nível OpenCode: **Paridade + ganhos seguros** (wrap do mesmo `.py` + heartbeat nativo + nudge + guard `tool.execute.before` da active_track).
- Modelo de arquivo: **`AGENTS.md` primário + `CLAUDE.md` symlink**.
- Destino: **cópia ao lado** (`dimmy-dev-multiprovider/`).
- Codex: **incluído nesta mesma versão**; secundário-capaz; **sem truncar substrato** (MI-4).
- Migração: **única, no final**, cobrindo os **três** providers.

---

## 2. Arquitetura macro — três workstreams

```
A) ADAPTAÇÃO MULTI-PROVIDER (engine global-plugins / adapt)
   Fingerprint → Lift canônico → Harness-lens → Projeção Claude+OpenCode+Codex → Validação
        └─ produz: árvore canônica + manifests + alvos .claude / .opencode / .codex

B) SUBSTRATO UNIVERSAL (AGENTS.md-primário + CLAUDE.md symlink)
   Propaga modelo de arquivo por 15 arquivos emissores/nomeadores
        └─ produz: substrato lido nativamente pelos 3 providers (1 inode, 2 nomes)

C) MIGRAÇÃO UNIFICADA (final)
   Projetos materializados Claude-only → universais multi-provider
        └─ produz: rename CLAUDE.md→AGENTS.md+symlink + habilitação OpenCode/Codex
```

A, B, C são ortogonais e combináveis. A torna o *plugin* instalável/operável nos 3; B torna o *substrato gerado* universal; C migra o legado.

---

## 3. WORKSTREAM A — Adaptação multi-provider

### A1. Lift para canônico
Árvore canônica que o projetor consome: `agents/ skills/ commands/ hooks/ rules/ mcp/` + `manifests/{components,modules,profiles}.json`. Mapeamento do `dimmy-dev`:
- **agents/** (73) → copiados verbatim. Frontmatter (`description`,`tools`,`model`,`color`) compatível com os 3. `model: sonnet|opus|haiku` mapeado para forma provider-neutra quando necessário (sem quebrar Claude).
- **skills/** (61) → copiadas verbatim. Os 3 providers têm skills `SKILL.md`.
- **hooks/** → ver A3.
- **mcp/** → MCPs hoje em prosa (Context7, Playwright, AWS, shadcn, Supabase) canonizados como `mcp/*.json` neutro → Claude `.mcp.json`, OpenCode `opencode.json#mcp`, Codex `[mcp_servers]`.
- **schemas/ + templates/ + _core/ + migrations/** → meta/plataforma, copiados verbatim sob a raiz; fonte conceitual da verdade.
- **manifests/** → criar declarando paths + `targets: ["claude","opencode","codex"]`.

### A2. Manifestos por provider (todos derivados do canônico — MI-3)
- **Claude:** manter `.claude-plugin/plugin.json` (lido por project-init/migrate-project/status). MCP→`.mcp.json`.
- **OpenCode:** `opencode.json` (registro do plugin TS, discovery, `mcp`, `instructions`).
- **Codex:** `plugin.json` (spec Codex) + entrada de hooks (`hooks/hooks.json` plugin-bundled) + `[mcp_servers]` quando aplicável.
- **Versão única** SemVer sincronizada (version-sync do engine).

### A3. Porta de hooks — o coração da paridade (preserva substrato byte-a-byte)

**Fonte única de comportamento:** o **mesmo** `hooks/brain_reverse_link_hook.py` (+ `get_timestamp.py`) faz **todas** as escritas de disco nos 3 providers. Só o *disparo* difere.

- **Claude Code:** `hooks.json` atual (`PostToolUse` + `SessionEnd`, `${CLAUDE_PLUGIN_ROOT}`). **Sem mudança de comportamento.**
- **Codex CLI:** **`hooks.json` quase idêntico** — eventos `PostToolUse(matcher: Edit|Write|MultiEdit|apply_patch)` + `Stop`. Mesmo `type:"command"`, mesmo stdin/stdout. Única diferença: resolver o caminho do `.py` sem `${CLAUDE_PLUGIN_ROOT}` (path absoluto na instalação ou var própria do Codex). O `.py` ganha um **shim de detecção de provider** (lê `hook_event_name`/env para saber se é Codex `Stop` vs Claude `SessionEnd` — ambos significam "flush consolidado").
- **OpenCode:** plugin TS fino (`.opencode/plugin/dimmy-dev.ts`) que em `tool.execute.after` e `event:session.idle/ended` invoca via Bun `$` o **mesmo** `.py` com o payload no contrato esperado.
- **Bridge do `additionalContext`:** Claude e **Codex** entregam nativo (`hookSpecificOutput.additionalContext`). OpenCode entrega por canal nativo (toast/`client`). **Afeta só a entrega do aviso, nunca o substrato** (o `.py` já gravou tudo). MI-1 preservado.

**Ganhos seguros (nível aprovado, aditivos):**
- Heartbeat de sessão concorrente (já no `.py`) ativado nativamente em OpenCode e Codex.
- Guard `tool.execute.before` (OpenCode) / `PreToolUse` (Codex): aviso não-bloqueante quando escrita no Brain cai fora da `active_track`. Preventivo; não grava nada divergente.

**Trust do Codex:** documentar que hooks do plugin exigem trust (`/hooks`) na 1ª execução; para AutoMode usar política managed ou `--dangerously-bypass-hook-trust` em ambiente vetado.

### A4. Generalização do `${CLAUDE_PLUGIN_ROOT}`
- Introduzir resolução de **plugin-root agnóstica**: hooks/scripts resolvem o diretório do plugin por (1) var do provider quando existe (`${CLAUDE_PLUGIN_ROOT}` no Claude), (2) path absoluto materializado na instalação (OpenCode/Codex), (3) fallback por ancestor-walk. Documentar em `_core/` (novo protocolo) e propagar ao `.py` e aos manifestos.

### A5. Harness-lens light pass + governança-filho
Rodar a lente de 9 dimensões p/ preencher lacunas (Observability/Control) e avaliar a superfície de evolução/migração-filho do engine — **sem duplicar** o `migrations/` + `plugin-coherence-check` já maduros do dimmy-dev. Integrar, não sobrepor.

### A6. Projeção + build + validação — ✅ CONCLUÍDO (commit `36f620c`)
- **Projeção** via engine `global-plugins` v0.5.1 (`scripts/project.js`: resolve → planAll → applyPlan por target). OpenCode (`.opencode/` + `opencode.json` + `plugin/dimmy-dev.ts` + `dist/`), Codex (`.codex/` + `config.toml` com 73 `[agents.*]` + `AGENTS.md` + `plugin.json` + `hooks.json` + `hooks/codex_hook_adapter.py`). Claude usa o canônico direto (`hooks/hooks.json`). `.opencode/`+`.codex/` são gitignored (regeneráveis).
- **Frontmatter transformado pelo engine** (`engine/frontmatter.js`): OpenCode `tools` array→objeto `{read:true}`, `color` nome→hex (quotado pós-projeção p/ evitar trap de comentário YAML), `model` **DROPADO em todos os targets**; Codex SKILL.md reduzido a name+description + agentes como `[agents.<name>]`. **Reconciliação:** `manifests/frontmatter-transforms.json` alinhado ao engine (model→drop universal; engine é a fonte da verdade do transform mecânico).
- **Pré-requisito do `tools`:** agentes/skills canônicos convertidos de array multiline (`- Read`) para inline (`[Read, ...]`) — o `decodeInlineArray` do engine só parseia inline. 123 arquivos.
- **Build OpenCode:** `node engine/build-opencode.js` → `.opencode/dist/{index.js,plugins/,tools/}`.
- **Validação (toda verde):** paridade **73/73/73** agentes + **61/61/61** skills; OpenCode tools=objeto (0 arrays), color quotado (0 hex sem aspas), model dropado (0); Codex sem leak `.ts`, `config.toml`/`plugin.json`/`hooks.json` válidos; foreign-path limpo (`providers/` não duplica). **Conformance re-confirmado com o adapter PROJETADO em `.codex/`** (Claude≡Codex, headers 10 campos) — MI-1 provado end-to-end.

---

## 4. WORKSTREAM B — Substrato universal (`AGENTS.md`-primário + `CLAUDE.md` symlink)

### Invariantes do substrato (novo `_core/SUBSTRATE_FILENAME_PROTOCOL.md`)
- **INV-1.** Arquivo real = `AGENTS.md`; `CLAUDE.md` = **symlink relativo** no mesmo dir (`ln -s AGENTS.md CLAUDE.md`).
- **INV-2.** Geradores escrevem **só `AGENTS.md`** e garantem o symlink. **Nunca** `Write`/`Edit` em path `CLAUDE.md`. (Elimina "double-write diverge".)
- **INV-3.** `ensure-symlink` idempotente: correto→no-op; errado→re-aponta; `CLAUDE.md` real (legado/editor)→não sobrescreve, avisa `/migrate-project`.
- **INV-4.** Edição via `CLAUDE.md` cai em `AGENTS.md` (mesmo inode); hook trata o nome como não-evento nas locations de índice.
- **INV-5.** Conteúdo substantivo inalterado entre providers (só menções auto-referenciais ao nome do arquivo são atualizadas, por clareza).
- **INV-6.** **Copy-mode fallback** p/ FS sem symlink (Windows/CI/`core.symlinks=false`): grava `CLAUDE.md` real re-sincronizado de `AGENTS.md` a cada run, com marcador. Novo `metadata.yaml#substrate_filename_mode: symlink | copy` (default `symlink`, auto-downgrade na sondagem do project-init).

### Três locations geradas (todas seguem INV-1..6)
1. `{repo-root}/AGENTS.md` (+`CLAUDE.md`→) — **project-init** + **project-structure-curator**.
2. `{slug}-brain/AGENTS.md` (+`CLAUDE.md`→) — **brain-map** (inicial por project-init).
3. `{slug}-app/{subpasta}/AGENTS.md` (+`CLAUDE.md`→) — **claude-md-generator**.

### Propagação keyed-by-file (15 arquivos)
| # | Arquivo | Mudança |
|---|---------|---------|
| 1 | **`_core/SUBSTRATE_FILENAME_PROTOCOL.md`** (novo) | INV-1..6 + algoritmo ensure-symlink + copy-mode. Propagar a `PLUGIN_BRIEFING.md`. |
| 2 | `agents/transversal/project-init.md` | Steps 4/4.5: escreve `AGENTS.md` + ensure-symlink em repo-root e brain-root; sonda symlink → `substrate_filename_mode`. |
| 3 | `agents/transversal/brain-map.md` | Step 15 escreve `AGENTS.md` + novo 15.1 ensure-symlink; **glob exclude +`AGENTS.md`**; literais descrição/contexto/modos/report; handoff curator lê `AGENTS.md`. **Grafo: zero mudanças.** |
| 4 | `agents/transversal/claude-md-generator.md` | Step 7 escreve `{subpasta}/AGENTS.md` + ensure-symlink; literais de write-target. |
| 5 | `agents/transversal/project-structure-curator.md` | Edita 4 seções canônicas em `{repo-root}/AGENTS.md` (não `CLAUDE.md`) + ensure-symlink; lê `{slug}-brain/AGENTS.md`. |
| 6 | `hooks/brain_reverse_link_hook.py` | `is_brain_artifact` skip-name `in ("AGENTS.md","CLAUDE.md")`; docstring; **+ shim provider-detect (Codex `Stop` ≡ Claude `SessionEnd`)** (ver A3). |
| 7 | `hooks/hooks.json` | Descrição: "exceto ... `AGENTS.md`/`CLAUDE.md` raiz". |
| 8 | `schemas/project/brain-map-schema.md` | `Localizacao` → `{slug}-brain/AGENTS.md (canonical; CLAUDE.md symlink)`. |
| 9 | `schemas/project/claude-md-schema.md` | Conteúdo → AGENTS.md + nota symlink. **Mantém nome do arquivo.** |
| 10 | `schemas/project/metadata-schema.md` | Novo `substrate_filename_mode`; prosa ~L369. |
| 11–13 | `templates/project-root-claude-md.md`, `templates/app/claude-md-global.md`, `templates/app/claude-md-specific.md` | Alvo emitido = `AGENTS.md`; menções auto-referenciais. **Mantém nomes-fonte.** |
| 14 | `migrations/v1.28.0-to-v1.29.0.md` (novo) | Migração unificada (Workstream C). |
| 15 | `migrations/README.md` | Linha na tabela + contagem. SemVer minor. |

**Não tocar (verificado):** `git-ops.md` (ref ao CLAUDE.md *do plugin*), `self-improve.md` (CLAUDE.md *do plugin*), refs a `_core/CLAUDE.md`, schemas `_graph/` e o grafo (filename-agnóstico). ~73/88 menções são ao CLAUDE.md do próprio plugin/CHANGELOG — fora de escopo.

### Arquivos próprios do plugin (`CLAUDE.md` raiz + `_core/CLAUDE.md`) — "plugin-self pass"
Os **dois** `CLAUDE.md` do próprio plugin (raiz e `_core/`, o espelho operacional do `_core/`) seguem a **mesma doutrina de substrato na v1.29.0**: `mv CLAUDE.md AGENTS.md` (AGENTS.md vira o real) + `ln -s AGENTS.md CLAUDE.md`, na raiz e em `_core/`. Assim o próprio plugin é desenvolvido/lido por Claude **e** OpenCode **e** Codex. Ajustar `self-improve.md`/`git-ops.md` p/ referenciar `AGENTS.md` como espelho operacional canônico.

> ⚠️ **Esclarecimento de propagação canônica (reforço do operador):** quando a regra operacional diz "propagar em CHANGELOG + README + GUIDE + **CLAUDE.md** + `_core/` (Playbook + PLUGIN_BRIEFING)", o "CLAUDE.md" referido é **o arquivo de documentação do próprio plugin** — que na v1.29.0 **é `AGENTS.md` (real) + `CLAUDE.md` (symlink)**. Logo, o alvo de propagação de conteúdo é o `AGENTS.md` (raiz e `_core/`); o symlink `CLAUDE.md` resolve para ele. Todo o conteúdo das mudanças (multi-provider, AGENTS.md+symlink, drift v1.28.0 corrigido, frontmatter transforms) é propagado nesses arquivos na **mesma versão** — senão é "mudança incompleta" (Playbook §10/§11/§14). Este pass é **desacoplado do ship do substrato gerado** (pode ser último), mas é **obrigatório antes do release**.

---

## 5. WORKSTREAM C — Migração unificada (FINAL) — projetos materializados → multi-provider

> Deliverable final. Cobre os **três** providers de uma vez.

**Arquivo:** `migrations/v1.28.0-to-v1.29.0.md`.
**Trigger:** `substrate_agents_md_primary + claude_md_symlink + multiprovider_enablement`.
**Afeta materializados:** SIM. **Rollback:** sim (git tag + reverse `git mv`).

**Detecção (read-only):** `needs_migration` se algum `CLAUDE.md` gerado (repo-root / brain-root / app-subfolders) é arquivo **real** (não symlink) e o `AGENTS.md` irmão está ausente; OU faltam configs de provider (opencode.json / .codex).

**Passos (human-gate em duas etapas — doutrina do plugin):**
1. **Backup:** árvore git limpa em `{repo-root}`; `git tag pre-migration-v1.29.0`.
2. **Repo-root:** `git mv CLAUDE.md AGENTS.md` + `ln -s AGENTS.md CLAUDE.md`.
3. **Brain-root:** idem `{slug}-brain/`.
4. **App subfolders (loop, human-gate em lote):** `git mv {subpasta}/CLAUDE.md AGENTS.md` + symlink, por subpasta (glob).
5. **Habilitação multi-provider (aditiva, opt-in por provider):**
   - **OpenCode:** materializar `opencode.json` + plugin TS de hooks no projeto (ou confiar na instalação do plugin dual).
   - **Codex:** materializar `.codex/hooks.json` (ou confiar no plugin-bundled) + `[mcp_servers]` quando aplicável; nota de trust de hook.
   - Setar `metadata.yaml#substrate_filename_mode`, `multiprovider_enabled: [claude, opencode, codex]`, bump `plugin_version`, append `plugin_version_history[]`.
6. **Pós-ação:** `/brain-map rebuild` (re-roda curator, re-assegura symlinks). Verificações: `readlink CLAUDE.md == AGENTS.md`; hash `AGENTS.md` == hash do antigo `CLAUDE.md`; grafo inalterado.

**Nota:** plugin não é git, mas **projetos gerados SÃO** (project-init faz `git init`) → `git mv` válido. Copy-mode (INV-6) é o escape p/ FS sem symlink.

---

## 6. Ordem de execução (AutoMode, pós-aprovação)
1. **A1–A2** Lift canônico + manifests + manifestos dos 3 providers em `dimmy-dev-multiprovider/`.
2. **A4** Generalizar `${CLAUDE_PLUGIN_ROOT}` (plugin-root agnóstico) + novo `_core/` doc. **Fixar `edge.id` hashing/slugify num script/spec compartilhado** (R13) e re-ancorar a parametrização de filename excluído + exclusão `_strategic/**` nos protocolos (§11.2, R15/R16).
3. **B (1–13)** Propagação do substrato `AGENTS.md`+symlink nos 15 arquivos.
4. **A3** Hooks: módulo CORE provider-agnóstico + adaptadores finos de I/O — `.py` com shim provider-detect; `hooks.json` do Codex (quase-idêntico); plugin TS do OpenCode. **Suprimir P10 (footer/`Co-Authored-By: AI`) na git-ops de cada provider** (R14).
5. **A5–A6** Harness-lens + projeção Claude+OpenCode+Codex (preservando §11.5 em fidelidade máxima) + build + validação + **teste de conformidade cross-provider do hook** (§11.4).
6. **C** Migração `v1.28.0→v1.29.0` (unificada, 3 providers) + `migrations/README.md` + SemVer bump.
7. **Doc-sync** CHANGELOG/README/GUIDE/AGENTS(CLAUDE).md/`_core/` conforme regra operacional.
8. **Plugin-self** (desacoplado) `AGENTS.md`+symlink na raiz do plugin.

---

## 7. Verificação end-to-end
- **Substrato idêntico:** gerar projeto-teste; `readlink CLAUDE.md == AGENTS.md` nas 3 locations; `diff` de conteúdo vazio; `/brain-map rebuild` → grafo inalterado.
- **Trânsito 3-vias:** editar arquivo do Brain e confirmar que o **mesmo `.py`** grava o mesmo header/heartbeat disparado por (a) Claude `PostToolUse`, (b) OpenCode `tool.execute.after`, (c) Codex `PostToolUse`. Fim-de-sessão: Claude `SessionEnd`, OpenCode `session.idle`, Codex `Stop` → mesmo flush.
- **Migração:** `--dry-run` em fixture Claude-only; detecção; aplicar; validar symlinks + hashes + rebuild + configs de provider.
- **Engine:** build OpenCode + `compliance-validator` (paridade/round-trip/prompt-defense/version-sync) verdes nos 3.
- **Coerência:** `/plugin-coherence-check --full` + novo `--substrate-symlink-audit` (detecta `CLAUDE.md` real em substrato).
- **Codex específico:** `codex --version` ≥ 0.141.0; `/hooks` mostra hook do plugin; trust aplicado; AGENTS.md lido.

---

## 8. Riscos & mitigação
| # | Risco | Sev | Mitigação |
|---|------|-----|-----------|
| R1 | Editor rebobina symlink → arquivo real | Alto | INV-2 (editar só AGENTS.md) + self-heal no rebuild + `--substrate-symlink-audit`. |
| R2 | Windows / `core.symlinks=false` | Alto | INV-6 copy-mode + sonda no project-init. |
| R3 | `git mv` portátil | Médio | Projetos gerados são git; copy-mode é escape. |
| R4 | `OPENCODE_DISABLE_CLAUDE_CODE` | Baixo | `AGENTS.md` é o arquivo real (lido 1º); só o *nome* CLAUDE.md é symlink. Sem efeito comportamental. |
| R6 | `AGENTS.md` indexado como nó | Médio | glob-exclude no brain-map + skip no hook. |
| R7 | Double-write diverge | Designed-out | INV-2 torna a falha irrepresentável. |
| R8 | `.opencode/plugin/` vs `plugins/` | Médio | Fixar no build; suportar ambos se preciso. |
| R9 | **Codex hook trust bloqueia AutoMode** | Médio | Política managed / `--dangerously-bypass-hook-trust` em ambiente vetado; documentar `/hooks`. |
| R10 | **Codex var de root ≠ `${CLAUDE_PLUGIN_ROOT}`** | Médio | A4 (plugin-root agnóstico): path absoluto + ancestor-walk. |
| R11 | **Codex multi-agente mais raso que opus** | Baixo/Médio | MI-4: degradação graciosa; substrato nunca simplificado; operação principal em Claude/OpenCode. |
| R12 | Bridge `additionalContext` no OpenCode | Baixo | Só entrega do aviso; degrada p/ log. Substrato intacto. |
| R13 | **`edge.id` hashing/slugify reimplementado por provider → grafo fragmenta** | **Alto** | Fixar num único script/spec compartilhado (Python canônico do hook); nenhum provider reimplementa. Teste de conformidade em CI (§11.4). |
| R14 | **P10 conflita com default do harness** (footer "🤖 Generated with…", `Co-Authored-By: AI`) | **Alto** | Supressão explícita na projeção git-ops de CADA provider; committer de `metadata.yaml#git_author`. P10 sobrepõe a convenção genérica. |
| R15 | `_strategic/` gera nós/edges fantasma num provider | Médio | Exclusão `_strategic/**` re-âncora em graph-scan/radar/canonize de todo provider (5 invariantes da agnose). |
| R16 | Strings de warning/erro dos protocolos divergem (quebra grep/auditoria) | Médio | Reproduzir verbatim (são contratos de grep): active-track §6.4/§11, brain-root §4.1–4.5, heartbeat banners. |
| R17 | **Frontmatter não-portável reprovado na validação nativa** (`tools` array, `color: cyan`, `model` bare, `identifier`, falta `mode`) — afeta 70+ agentes | **Alto** | Tabela de transformação por-campo §12.2 + validação **nativa do provider** pós-projeção §12.3 + "confirmar na doc, não presumir". Canônico lossless/reversível (MI-5). |
| R18 | **Adapter `codex-home` do engine assume schema Codex desatualizado** (`agents/**`→`<name>.toml`); Codex real usa plugin+skills+`agents/openai.yaml` | **Alto** | Reescrever projeção Codex p/ modelo real (§12.4) + validação nativa via `codex plugin`/`codex doctor`. Campos `tools`/`color`/`model` sem equivalente de frontmatter → re-expressar nas estruturas nativas. |

---

## 9. Garantias-âncora
- **MI-1:** substrato no disco é o mesmo nos 3 providers (o `.py` grava; o arquivo real é sempre `AGENTS.md`).
- **MI-2:** Claude lê `CLAUDE.md` (symlink) + command-hook como hoje — zero regressão.
- **MI-3:** canônico é a fonte; Claude/OpenCode/Codex são projeções; nada se bifurca em conteúdo.
- **MI-4:** Codex acompanha ao máximo (hooks/skills/MCP/subagents reais) com degradação graciosa; o plugin **não** se rebaixa para caber no Codex; operação principal permanece em Claude/OpenCode.

---

## 10. O que NÃO será feito (escopo negativo explícito)
- ❌ Não simplificar/truncar o substrato para qualquer provider (MI-1, MI-4, MI-5).
- ❌ Não resumir/condensar agentes, skills, schemas, lentes, eixos, protocolos ou o grafo (MI-5 — ver §11.5).
- ❌ Não alterar o grafo materializado pela renomeação (filename-agnóstico).
- ❌ Não reimplementar `edge.id` hashing / slugify por provider (fragmentaria o grafo — ver §11.3).
- ❌ Não introduzir pasta `commands/` ao projetar skills (anti-padrão; v1.25.0+ usa só `skills/<nome>/SKILL.md`).
- ❌ Não reescrever nomes de vendor que aparecem como OPÇÕES de eixo (são conteúdo de domínio, não acoplamento — ex.: Lens 1 "LLM-assisted Claude/ChatGPT", Lens 21 observability).
- ❌ Não tocar os ~73 arquivos que referenciam o `CLAUDE.md` *do próprio plugin* (exceto o pass desacoplado §4-final).
- ❌ Não implementar nada antes da aprovação do operador.
- ❌ Não excluir este documento — só o operador o faz, quando satisfeito.

---

## 11. Matriz de preservação de doutrina (leitura integral do `_core/` — 179 arquivos)

> **Certificação de entendimento (pedido do operador):** todos os **179 arquivos** do `_core/` (3,6 MB) foram lidos integralmente por 7 agentes em paralelo (1,08M tokens) e sintetizados nesta matriz. Cobre os **protocolos canônicos**, o **grafo**, o **pipeline de modelagem**, o **SDD**, o **hook**, e o **inventário anti-truncamento**. Esta é a base que garante que a adaptação para OpenCode + Codex **não trunca nem resume** nada da harness do Claude Code.

### 11.1 Invariantes invioláveis (comportamento byte-idêntico nos 3 providers)

**Tema A — Grafo (P16 + maquinaria):**
- **Graph-first universal (P16):** todo agente entra por `{slug}-brain/_graph/edges.yaml` + `index.yaml` ANTES de varrer filesystem. Varrer-para-descobrir = anti-padrão. Os 3 providers devem entrar pelo snapshot.
- **brain-map é o ÚNICO escritor de edges.** Demais agentes são read-only no `_graph/`; criam edges só editando frontmatter (`sources[]`/`consumers[]`/`manual_edges[]`) ou `anchor_refs[]`. **Comportamento, não config** — nenhum provider pode escrever edge direto.
- **`evidence.graph_snapshot.run_id`** carimbado em todo artefato + freshness gate (`/brain-map check` antes de escrever, `reverse-link-only` depois). Stale → pausar + `/brain-map rebuild`.
- **Superfície de query idêntica:** `reverse_index`, `edges_by_type`, `brokenness_index`, `node_index`, `cohesive_sets` retornam o mesmo em qualquer provider.
- **Semântica de status:** valid/stale/broken + `stale_by_phase2_reprocessing` + thresholds crônicos (`consecutive_stale_runs ≥3→high/≥6→critical`; `total_stale_episodes ≥5→high`; `consecutive_broken_runs ≥2→critical`). **Números idênticos** ou o mesmo Brain gera findings diferentes por provider.
- **node_id rename-stável** (`phase:frontmatter.id`, com `previous_paths[]`); brain-map auto-migra edges no rename.
- **`monotonicity invariant`** de `quality_thresholds`: `0 < high < critical` ou agentes abortam.

**Tema B — Substrato / protocolos de resolução:**
- **Ordem canônica root → track → anchor** (Brain Root → Active Track → Anchor Resolution; cada um opera sobre o resultado do anterior). Reordenar/pular = escrita no path errado silenciosa.
- **Brain Root Resolution:** fast-path `{slug}-brain/` → ancestor-walk via `metadata.yaml#project_slug` (regex `^project_slug:` MULTILINE), profundidade máx 6, hit válido mais próximo vence.
- **Path-anchor:** `{phase}/{subpath}/{file}.md[#section]`, relativo ao Brain root, unix slashes, kebab-case; fallback de seção só por ARTEFATO, nunca por seção.
- **Fallback esparso branch → trunk:** lê branch primeiro, cai pro trunk; escritas SEMPRE em `branches/{NNN}-{slug}/<phase>/`; nunca escreve trunk de uma branch; anchors cross-branch proibidos.
- **P15** (substratos Markdown), **P17** (≤20k tokens, split por eixo canônico), **P18** (partição cirúrgica Grupo A/B/C + eixo fixo), **P19** (gramática de fragmentação coesa + frontmatter contratual + banner — regex-detectado).
- **Captura de timestamp:** UMA chamada ISO-8601 UTC por invocação de skill via `get_timestamp.py`, reusada; falha → POSIX `date -u` fallback → ABORTA (nunca inventa).
- **Branch naming:** `NNN` zero-padded; `branch_slug` canônico (sem prefixo) é identidade em manifestos/anchors/grafo; filesystem carrega `NNN`.

**Tema C — Pipeline de modelagem / DAG / Portal:**
- **Sequência de ondas/gates canônica:** 8 ondas, membership fixo, 2 gates (Architecture W1→W2 congela FORMA; Stack W7→W8 congela MATÉRIA); Phase 2 = 15 lentes.
- **DAG separa escopo de modelagem:** `decision-axes-gate` congela eixos em `_dag.md` ANTES da onda; lentes modelam DENTRO do escopo, **nunca reabrem eixos**; mudança = append-log com timestamp+justificativa.
- **Wave Review semântico, pós-onda, gate-blocking:** 7 categorias de finding; critical bloqueia avanço; precondição v1.6.1+ (review anterior existe + criticals resolvidos/cobertos) é ENFORCEMENT, não aviso.
- **Portal-first:** 64 arquivos do Portal são fonte canônica de modelagem por lente (Padrão A em `axis-cross.md`); MODELING_FRAMEWORK DEPRECATED.
- **Sincronia Portal↔DAG bidirecional:** nomes de eixo + opções textualmente idênticos nos dois lados; **1.505 eixos sincronizados, drift zero**; `portal_dag_sync_drift` só no coherence-check, resolução human-gated.

**Tema D — Disciplina SDD:**
- **SDD nunca preenche lacuna de modelagem (P3):** expose-and-return à onda/lente competente; resolução local é o pior anti-padrão.
- **ADR local refina ADR global, nunca contradiz** (contradição = reabertura de Gate + revision-ADR + impacto retroativo).
- **Fatias internas a um subsistema;** cross-subsystem = mudança coordenada com política de fluxo declarada (menu fechado de 3); breaking change com consumidor em produção = expand-contract, sem exceção.
- **Fronteira estocástica first-class:** 5 artefatos (output-contract + golden dataset + CI eval suite + guardrails + degradation plan); eval = pass-rate acima de threshold X (<100%), NÃO all-pass.
- **Hierarquia de estabilidade:** ordem estrita Pipeline Macro → Substrate → Delivery Cut → … → Code → Commits; cada nível revisa o de cima só via PR no nível certo.
- **Strategic Choices = 1 conjunto coeso (16 arquivos) lido na íntegra pelo architecture-gate** (`evidence.cohesive_set_consumed: cs-strategic-architectural-choices`); leitura parcial = `partial_substrate_read` (critical).

**Tema E — Active-track / governança / autoridade humana:**
- **P1** (aprovação humana final, incl. human-gate em duas etapas p/ reopen + migrações).
- **P11** (active track gating + assimetria: write-enabled **auto-migra** metadata legado p/ `{type:trunk}`+avisa; read-only **NUNCA** auto-migra). Strings de warning canônicas (§6.4.a/b/c) são contratos de grep — **verbatim**.
- **P10 — autoria humana exclusiva: SEM `Co-Authored-By: AI`, SEM footer "🤖 Generated with Claude Code".** ⚠️ **CONFLITO DIRETO com o default do harness** — deve ser explicitamente suprimido na projeção git-ops de **CADA** provider; este princípio inviolável SOBREPÕE a convenção genérica de commit/PR.
- **P7** (isolamento por projeto). **Dual-truth governance** (Playbook ↔ PLUGIN_BRIEFING ↔ `_core/CLAUDE.md` espelho; `_core/` canônico).
- **Strategic Mapping — 5 invariantes da agnose:** `_strategic/` NÃO é canonizável, NÃO mapeado no Brain, NÃO no pipeline, NÃO no gap-radar, NÃO no versionamento/migração. → Toda maquinaria de graph-scan/radar/canonize precisa de exclusão explícita `_strategic/**`.

### 11.2 Inventário de protocolos canônicos (o que o operador destacou — "o uso dos protocolos")
A adaptação preserva e re-âncora estes **12 protocolos** (todos em `_core/`), com suas strings de erro/warning **verbatim** (são contratos de grep/auditoria):

| Protocolo | Governa | Acoplamento a generalizar |
|---|---|---|
| `ACTIVE_TRACK_RESOLUTION.md` | Resolução de path por track; auto-migração assimétrica | nenhum (puro comportamento) |
| `ANCHOR_RESOLUTION_PROTOCOL.md` | Formato path-âncora, fallback esparso, status valid/stale/broken, EdgeType | refs a `CLAUDE.md` na ignore-list (§16.2) → parametrizar |
| `BRAIN_ROOT_RESOLUTION.md` | Fast-path + ancestor-walk (depth 6) | refs a `CLAUDE.md` (§4.4) → parametrizar |
| `COHESIVE_FRAGMENTATION_PROTOCOL.md` | P19 (índice+parts+banner+`derived_from`/`sibling_of`) | thresholds 20k/25k → re-ancorar ao read-limit de cada provider |
| `SESSION_HEARTBEAT_PROTOCOL.md` | Heartbeat detectivo (`.session-heartbeat.yaml`) | mantido pelo hook → ver §11.4 |
| `CORE_FOLDER_PROTOCOL.md` | Header canônico de `core/` (injetado pelo hook) | hook → ver §11.4 |
| `EMPIRICAL_PROTOCOL.md` | 13 arquétipos A-M + estado pré-canonical | hook header injection → ver §11.4 |
| `STRATEGIC_MAPPING_PROTOCOL.md` | `_strategic/` + 5 invariantes da agnose | exclusão `_strategic/**` em todo provider |
| `PROTOCOLO_SINCRONIA_BIDIRECIONAL_PORTAL_DAG.md` | Sincronia Portal↔DAG (1.505 eixos) | nenhum (doutrina/substrato) |
| `ABSTRACTION_FORESIGHT_PROTOCOL.md` | Gate de abstração pré-DAG (ondas 0/2/3/4/6/7) | nenhum |
| `TIMESTAMP_PROTOCOL.md` | Captura ISO-8601 UTC única por skill | `python3 get_timestamp.py` → fallback POSIX `date -u` (já existe) |
| `BRANCH_FOLDER_NAMING.md` | `NNN` prefix vs `branch_slug` canônico | nenhum |

### 11.3 Contrato de preservação do grafo
O grafo é **filename/provider-agnóstico por construção** (YAML em paths relativos fixos sob o Brain, nunca sob `.claude/`). O que deve funcionar idêntico: entrada P16, superfície de query, regra de escritor único (brain-map), carimbo `run_id`+freshness, tabela de derivação EdgeType (famílias `*_refs`), status+escalada, identidade `node_id`, conjuntos coesos P19, namespaces (`core:{id}` fwd+rev; `plugin_core:` sem reverse; `_strategic/` **dependência negativa** = zero nós/edges), edges Tier-2 invariant/SLO.

> ⚠️ **O ÚNICO ponto não-agnóstico:** `edge.id` hashing (`sha256({path}|{to}|{type}|#{section})` truncado 12 + prefixo `edge-`) + slugify (lowercase, strip acentos, drop `:`, espaços→hífen, colapsa). Se OpenCode/Codex reimplementarem diferente, **o grafo fragmenta entre runs cross-provider no mesmo Brain.** → **Mitigação:** fixar num único script/spec compartilhado (o Python canônico do módulo do hook), invocado idêntico nos 3; nenhum provider reimplementa.

### 11.4 Contrato de comportamento do hook (o efeito multi-provider mais importante)
O `brain_reverse_link_hook.py` é tratado como **módulo CORE provider-agnóstico + adaptadores de I/O finos por provider** (não reescrever a lógica por provider). ⚠️ **Todos os fatos abaixo foram verificados contra o CÓDIGO REAL v1.28.0 (não a doutrina `_core/`, que tem drift — ver §11.7).** Efeitos de disco que devem ser **byte-idênticos** disparados por Claude `PostToolUse`, OpenCode `tool.execute.after`, ou Codex `PostToolUse`:
1. **Header injection em `core/` + `_strategic/`** — arquivo novo: header canônico de **10 campos** em ordem fixa: `core_artifact_id, type: core_artifact, core_kind, created_at, last_updated_at, briefing_version_at_creation, briefing_version_at_last_update, pointed_from_briefing: false, pointed_from_anchors: [], canonical_topic`. Existente: atualiza SÓ `last_updated_at` + `briefing_version_at_last_update` via `re.sub`, **preserva** genealogia (incl. campos empíricos opcionais). Layout de bytes exato (ordem de chaves, quoting, framing `---\n…---\n\n`). `has_core_header` **3-way** (`type: core_artifact` OU `canonical_topic:` OU `core_artifact_id:` — um port ingênuo que cheque só `type: core_artifact` **reintroduz o bug de dual-header**); `CANONICAL_TOPIC_REMAP` = `{harness→harness_design, system-planes→system_planes}` (`security` não precisa remap, pasta==tópico); guard `/_core/` checado 2× (raw norm + pós-`Path.resolve()`). ⚠️ **`_strategic/` recebe o MESMO header completo de 10 campos** que `core/` (via `inject_core_header(…, "strategic_mapping")`, id `cd-strategic-{slug}-…`), só com `canonical_topic: strategic_mapping`. **(O `STRATEGIC_MAPPING_PROTOCOL.md §16` afirma "5 campos simplificados" — isso é DOUTRINA STALE; o código injeta 10 campos. Espelhar o código, nunca o protocolo.)** `.md` apenas.
2. **Reverse-link aggregation** (back-fill `consumers[]`) — state `/tmp` por sessão, debounce 30s, batch threshold 8 paths distintos; emite instruções `/brain-map reverse-link-only` (nunca executa brain-map); state limpo no SessionEnd.
3. **Session heartbeat** (`.session-heartbeat.yaml`) — warn quando heartbeat anterior é session_id diferente E idade `<300s` (5min); re-warn cooling-off default `1800s` (override `metadata.yaml#concurrency_policy.rewarn_interval_minutes`, `0`=warn-once). ⚠️ **O takeover de timeout `>30min` é DEAD CODE** (`HEARTBEAT_STALENESS_TIMEOUT_SECONDS` definido mas nunca referenciado) — **NÃO portar**. SessionEnd grava `current_session` com **`session_id=""`** (string vazia, **não `null`**) e `reason: "graceful"` apenas.
4. **Timestamp** (`python3 get_timestamp.py`, 2s timeout, fallback datetime).

**Contrato de I/O REAL (verificado no código):** STDIN lê SÓ `session_id`, `hook_event_name`, `tool_input.file_path` (⚠️ **`tool_response` está no docstring mas NUNCA é lido**). STDOUT = JSON único `{"hookSpecificOutput": {"hookEventName": <camelCase>, "additionalContext": <string>}}` (note: **`hookEventName` camelCase na saída** vs `hook_event_name` snake_case na entrada); quando não há nada a dizer, **não escreve nada** (sem envelope vazio). **Puramente detectivo** — o único canal é `additionalContext`; **não pode bloquear/abortar/vetar** uma tool call. `main()` ramifica SÓ em `hook_event_name == "SessionEnd"`; todo o resto → PostToolUse.

**Adaptador por provider (única casca específica):** normaliza payload de entrada → `{file_path, session_id, event_name}`; roteia a string advisory ao canal de contexto do provider (se não houver, **descarta** — o efeito de disco é o que importa); mapeia eventos + var de plugin-root.

**Degradação graciosa** onde falte hook confiável (OpenCode session-end): back-fill defere ao próximo `/brain-map rebuild` (o protocolo declara o hook "otimização, não garantia"); heartbeat staleness cobre concorrência. Aceitável porque a defense-in-depth é pré-construída (agentes write-enabled carregam suas próprias cláusulas de reverse-link/heartbeat). → **`/brain-map rebuild` é a fonte-da-verdade em todo provider; fallback POSIX de timestamp sempre presente; brain-map sempre o escritor único.**

**Teste de conformidade cross-provider (obrigatório em CI):** um arquivo `core/` **E um arquivo `_strategic/`** criados no Claude, editados no OpenCode, canonizados no Codex → **headers idênticos** (ambos 10 campos) + **edges `empirical_anchor` idênticos**. (O path `_strategic/` é o mais propenso a mis-port por causa do drift D1.)

### 11.5 Lista de garantia anti-truncamento (carregar em fidelidade MÁXIMA — MI-5)
**Contagens (filesystem-verificadas v1.28.0):** **73 agentes** (briefing 7 · modeling 37 · sdd 4 · implementing 6 · evolving 3 · transversal 11 · quality 5) · **61 skills** (~53 públicas + 8 protocolares internas) · 32 lentes × 2 artefatos do Portal = 64 arquivos + README + templates = 68 · **38 migrations** · **69 schemas** em 11 famílias (32 por lente + core 5 + project 6 + sdd 6 + gates 4 + quality 4 + plugin 3 + strategic-mapping 3 + briefing 2 + _graph 2 + modeling top-level 2) · **1.505 eixos de decisão** (1.492 + 13 da lens-32) · 9 Harness Dimensions · 14 Integration Planes · 12 Security Domains.

**Conteúdo byte-verbatim, nunca resumido:** os 19 princípios P1–P19; topologia completa 32-lentes × 8-ondas × 2-gates × Phase-2 (membership exato por onda); todos os eixos de `DECISION_AXES_BY_LENS.md` (237kB) com nomes+opções; os 64 arquivos do Portal na íntegra (anatomia taxonomy + axis-cross; profundidade especial lens-21-harness e lens-32); SDD pipeline 17 seções; as 14 camadas estratégicas (16 arquivos, incl. Layer 11 com 7 catálogos de sub-superfície + Layer 12 com 8 eixos AI/agentic); Harness Engineering Suite (9 Dimensions+69 sub-itens+11 mecanismos; 14 Integration Planes; EDD; 12 Security Domains+STRIDE+OWASP); 13 arquétipos empíricos A-M; substrato de Abstração (11 camadas, 15 padrões, 18 eixos); Code Quality Catalog (8 princípios+8 regras de resolução); Product Taxonomy Glossary (7 blocos); APP_GLOBAL_INSTRUCTIONS_TEMPLATE (9 seções+5 slots dinâmicos); os 12 protocolos canônicos com strings de erro/warning verbatim; 11 rotas de navegação; categorias do migration-impact-schema; convenção de idioma 3-níveis + mapeamento `color:` (8 cores).

### 11.6 Veredito Codex — co-primário (não secundário)
**Codex CLI v0.141.0 = co-primário.** O maior risco histórico da adaptação era cobertura de hook (reverse-link + heartbeat dependem do hook pós-tool/session-end). Codex **elimina esse risco**: tem hooks reais com **o mesmo schema `hooks.json` e o mesmo contrato stdin/stdout do Claude**. Logo o §11.4 roda no Codex com adaptador quase-identidade — o core Python roda **byte-a-byte inalterado**; header injection, reverse-link e heartbeat são **live (não lazy)**, como no Claude. Skills, subagents, MCP e config de projeto também são nativos.

**Cuidados (não bloqueantes):** `python3` no PATH do ambiente de hook do Codex (fallback POSIX cobre o helper); rebind `${CLAUDE_PLUGIN_ROOT}`→var de plugin-root do Codex; `session_id` estável no payload (senão PID); **P10 git-ops** (suprimir footer AI, usar `git_author`); mapear `AGENTS.md` + reescrever strings advisory `/brain-map …` p/ sintaxe Codex.

**Assimetria real (única):** o evento do OpenCode é `tool.execute.after` (shape diferente, pode faltar `SessionEnd` exato → heartbeat-teardown degrada p/ staleness-timeout). Codex `PostToolUse`/`Stop` + `hooks.json` idêntico = **menor superfície de adaptador dos 3**. Portanto: **Claude + Codex = co-primários (hook live completo); OpenCode = first-class com degradação graciosa documentada na cobertura de hook.** Nenhuma capacidade se perde em nenhum dos 3 — a diferença é *latência de freshness*, não *correção*; a defense-in-depth garante substrato idêntico em todos.

### 11.7 Auditoria de drift doutrina × implementação real (v1.28.0) — fonte da verdade

> **Pedido do operador:** *"os arquivos do core podem estar desatualizados em relação à funcionalidade do plugin... tem que ser tudo do jeito atual que tá operando o plugin na versão 1.28.0."* Rodei uma auditoria (5 auditores paralelos + reconciliação) comparando `_core/` declarado vs implementação real (código do hook, agentes, skills, schemas, filesystem).

**Veredito:** `_core/` está **amplamente atual** com v1.28.0 — todas as features frescas (trinca harness/system-planes/security, fix do hook v1.28.0, lens-32, modos novos do coherence-check, EDD) estão **real-and-wired end-to-end**. O drift é de dois tipos: **(a) um erro substantivo de protocolo** e **(b) defasagem cosmética de contagens/labels**. Markers de versão estão limpos (tudo lê 1.28.0).

**Regra de segurança da adaptação (INVIOLÁVEL):** quando `_core/` e a implementação real divergem, **a implementação real vence — sempre projetar o comportamento/número v1.28.0 verificado, nunca a prosa stale.** Ao encontrar texto stale do `_core/` durante a projeção (ex.: "9 campos", "header _strategic 5 campos", "34 migrations", "31 lentes", "timeout 30min"), projetar o valor real, opcionalmente sinalizar a staleness do `_core/` numa linha, e **NUNCA propagar o valor stale** para a adaptação ou qualquer provider.

**Drifts confirmados (`_core/` é o lado defasado):**

| # | Onde | Doutrina diz | Realidade v1.28.0 (verificada no código) | Sev | Já corrigido no plano |
|---|------|-------------|------------------------------------------|-----|----------------------|
| D1 | `STRATEGIC_MAPPING_PROTOCOL.md §16/§9` | `_strategic/` = header **5 campos** simplificado | `inject_core_header(…, "strategic_mapping")` injeta o **header completo de 10 campos** | **HIGH** | ✅ §11.4 |
| D2 | `SESSION_HEARTBEAT_PROTOCOL.md §3.3/§6` | SessionEnd → `current_session: null`; warn-once por boolean | grava `session_id=""` (não null), `reason:"graceful"`; re-warn por timestamp+cooling-off | MED | ✅ §11.4 |
| D3 | `SESSION_HEARTBEAT_PROTOCOL.md §3.4` | timeout `>30min` → takeover `reason: timeout` | **dead code** (`HEARTBEAT_STALENESS_TIMEOUT_SECONDS` nunca referenciado) — não portar | MED | ✅ §11.4 |
| D4 | `ACTIVE_TRACK_RESOLUTION.md §10` | "31 agentes de lente" + 4 briefing | **32 lentes + 7 briefing** | low | ✅ §11.5 |
| D5 | `core-artifact-schema.md` + `CORE_FOLDER_PROTOCOL.md` + `hooks.json` | core/ header = "**9 campos**"; label "v1.8.0" | header emite **10 campos** (omite `type: core_artifact`) | low | ✅ §11.4 |
| D6 | `README.md` L51 + `CLAUDE.md` L4 | "72 agentes, 57 skills, 34 migrations" | **73 / 61 / 38** | low | ✅ §11.5 |
| D7 | `migrations/README.md` L55 ("37") vs CLAUDE.md ("34") | 37 / 34 migrations | **38** (a tabela-índice já está correta com 38 linhas; só os labels de contagem defasam) | low | ✅ §11.5 |
| D8 | `EMPIRICAL_PROTOCOL.md` frontmatter | "hook sem mudança / unchanged" | hook mudou em v1.20.0 (`_strategic/`) e v1.28.0 (remap + has_core_header 3-way) | cosmetic | nota |
| D9 | `metadata-schema.md` L461 Exemplo | `repositories: {app, brain}` (two-repo) | v1.9.0+ single-repo `repositories.project` (corpo canônico L20-21 já correto; só o Exemplo defasa) | low | corrigir ao editar §4-item10 |

**Verificado limpo (NÃO "consertar"):** integridade do índice de migrations (38=38=38); 32 schemas por lente contíguos; Playbook `Versão: 1.10.0` (versão-de-documento intencional, não drift); fix do hook v1.28.0 em lockstep com a doutrina; **todas as trincas v1.21–1.27 totalmente wired** (cada uma com agente + skill pública + skill protocolar + schema + lente-consumidora + finding de reviewer); zero schema quebrado/órfão.

**Modos REAIS do `/plugin-coherence-check` (confirmados):** `--strict`, `--summary`, `--section`, `--structural`, `--full`, `--version-marker-audit`, `--orphan-skills`, `--migration-index-audit`, `--materialized-claude-md`, `--auto-fix` (declarado, não-implementado em v1.25), `--severity`, `--from-core`. O `--substrate-symlink-audit` proposto na §7 é **net-new** (não existe ainda — criar, não re-adicionar).

---

## 12. Contrato de transformação de frontmatter por-campo (schema-verificado por provider)

> **Arquétipo a evitar (erro real do OpenCode reportado pelo operador):**
> ```
> Configuration is invalid — Expected object | undefined, got ["Read","Grep","Glob","Bash"] (campo tools);
> Expected ^#[0-9a-fA-F]{6}$, got "cyan" e Expected "primary"|"secondary"|"accent"|"success"|"warning"|"error"|"info", got "cyan" (campo color).
> ```
> **Lição canônica: adaptar NÃO é copiar.** Cada provider define o próprio schema de frontmatter (tipos, formatos, enums, obrigatórios). O `copy-path` genérico do engine copiaria o frontmatter verbatim e **reprovaria na validação do OpenCode/Codex**. A miolo do agente (instruções/comportamento) pode estar perfeito — o que falha são os **metadados do frontmatter**. → Todo campo de frontmatter passa por uma **transformação schema-aware por provider**, com valores **confirmados na doc oficial de cada ferramenta, nunca presumidos**.

### 12.1 Blast radius verificado (frontmatter Claude-source real, 73 agentes)
| Campo | Forma na fonte (Claude) | Ocorrências | Aceito pelo OpenCode? | Ação |
|---|---|---|---|---|
| `tools:` | **array** YAML (`- Read`, `- Write`, …) | **72 agentes** | ❌ exige **objeto** `{read: true, …}` ou ausência (`tools` está deprecated → preferir `permission`) | transformar array→objeto OU omitir e derivar `permission` |
| `color:` | nomes (`green/yellow/blue/red/magenta/cyan/orange/purple`) | **70 agentes** (incl. **cyan ×7, magenta ×8, orange ×3**) | ❌ exige `#RRGGBB` **ou** enum `primary\|secondary\|accent\|success\|warning\|error\|info` | mapear nome→hex `#RRGGBB` (preserva a cor exata) OU omitir |
| `model:` | bare `opus` (×66) / `sonnet` (×7) | 73 agentes | ❌ exige `provider/model-id` | transformar → `anthropic/claude-opus-…` / `…-sonnet-…` |
| `identifier:` | chave Claude (×69) | 69 agentes | ❌ desconhecido (OpenCode usa nome do arquivo / `name`) | remapear → `name` ou omitir |
| `whenToUse:` | bloco Claude (×69) | 69 agentes | ❌ desconhecido | mover p/ corpo do prompt OU omitir |
| `description:` | string | 73 agentes | ✅ (required) | manter |
| `mode:` | ausente | 0 | ⚠️ **required** no OpenCode | **injetar** (`subagent` p/ os 72 sub-agentes; `primary`/`all` p/ orquestradores) |

> Conclusão: **frontmatter de agente NÃO é portável as-is** — ≥5 campos divergem. Mesma lógica para skills (`allowed-tools`, `argument-hint`) e para Codex (TOML, schema próprio).

### 12.2 Schema real de frontmatter por provider (confirmado em doc oficial / código)
- **Claude Code (fonte):** `identifier`, `description`, `model: opus|sonnet|haiku`, `color:` (8 nomes), `tools:` (array de nomes `Read/Write/Edit/Glob/Grep/Bash/…`), `whenToUse`. Skills: `description`, `argument-hint`, `allowed-tools` (array), `non_user_invocable`, `protocol_skill_role`.
- **OpenCode (alvo):** agente = `description` (req) + `mode: primary|subagent|all` (req) + opcionais `model: provider/model-id`, `temperature`, `permission: {edit,bash,…: allow|ask|deny}`, `tools: {read: true,…}` (objeto, **deprecated** → preferir `permission`), `color: #RRGGBB | primary|secondary|accent|success|warning|error|info`, `prompt`, `steps`, `disable`. **`cyan` é inválido.**
- **Codex (alvo):** agentes projetados como `.toml` (transform `agents->toml` do engine) + `AGENTS.md` consolidado; permissões/sandbox em `config.toml`; skills `SKILL.md` (`name`+`description`+`metadata`). Confirmar enum de `color`/campos no schema Codex antes de emitir (não presumir).

### 12.3 Regra operacional (vira passo no projetor + finding no validador)
1. **Tabela de transformação canônica por campo × provider** — fonte única, derivada da doc oficial de cada ferramenta. Mapeamentos confirmados: `color` nome→`#RRGGBB` (preserva a cor; ex.: `cyan`→`#00bcd4` *a confirmar no theme do provider*), `model` bare→`provider/model-id`, `tools` array→objeto/`permission`, `identifier`→`name`, injetar `mode`.
2. **Lossless + reversível (MI-5):** o **canônico preserva o frontmatter rico integral**; cada projeção transforma para o schema-válido do provider. Nada se perde na fonte; cada alvo é válido.
3. **Validação obrigatória pós-projeção:** rodar o validador de schema **nativo de cada provider** (não só o `compliance-validator` do engine) — ex.: carregar a config no OpenCode e confirmar zero `Configuration is invalid`. Um novo finding `frontmatter_schema_invalid` bloqueia o ship.
4. **"Confirmar, não presumir":** qualquer valor (nomes de cor, IDs de modelo, nomes de ferramenta, enums) é confirmado na **doc oficial do provider** antes de emitir. O erro-arquétipo nasce exatamente de presumir que "o formato da fonte é o formato oficial".

> **Impacto no plano:** esta transformação entra como sub-passo de **A6 (projeção)** — entre o `copy-path` e a validação — e adiciona o risco **R17 (Alto): frontmatter não-portável reprovado na validação nativa do provider** → mitigado pela tabela §12.2 + validação nativa §12.3.

### 12.4 Propagação ao Codex — divergência ainda MAIOR (verificado no install local v0.141.0)

> Pedido do operador: *"analisar como isso se propaga ao Codex."* Verifiquei o schema REAL do Codex (não presumido) lendo o install local + doc oficial. **A divergência no Codex é maior que no OpenCode**, e — crítico — **invalida a suposição do adapter `codex-home` do engine** (que faz `agents/**` → `.codex/agents/<name>.toml` por md→toml). O Codex real **não** usa frontmatter markdown para metadados de agente.

**Schema real do Codex (confirmado):**
- **Capacidade é empacotada como PLUGIN** (`plugin.json`: `name`, `version`, `description`, `skills: "./skills/"`, `hooks: "./hooks.json"`, `mcpServers: "./.mcp.json"`, `interface: {displayName, shortDescription, category, capabilities[], brandColor: "#RRGGBB", composerIcon, …}`).
- **Skills** = `SKILL.md` com frontmatter **mínimo: só `name` + `description`** (+ `metadata` opcional). **Sem `color`, sem `tools`, sem `model` no frontmatter.**
- **Metadados de agente/subagente** vivem em **`agents/openai.yaml`** (arquivo YAML separado, NÃO frontmatter): `interface: {display_name, short_description, icon_*}` + `dependencies.tools` = **array de objetos** `{type, value, description}`.
- **`color`** não existe por-agente; o equivalente é `interface.brandColor: "#RRGGBB"` no nível do **plugin** (hex, como OpenCode).
- **`hooks`** = `hooks.json` bundlado pelo plugin (schema quase-idêntico ao Claude — já coberto na §11.4/§11.6).

**Tabela de propagação do erro-arquétipo aos 3 providers:**
| Campo Claude-source | OpenCode | Codex | Observação |
|---|---|---|---|
| `tools:` (array de nomes) | objeto `{read:true,…}` (deprecated→`permission`) | **array de objetos** em `agents/openai.yaml#dependencies.tools` `{type,value,description}` — **fora do frontmatter** | 3 formatos distintos; nenhum copiável |
| `color:` (nome, ex. `cyan`) | `#RRGGBB` ou enum próprio | **sem equivalente por-agente**; só `interface.brandColor #RRGGBB` no plugin | mapear nome→hex; no Codex, **omitir do agente** |
| `model:` (bare `opus`) | `provider/model-id` | **sem slot de frontmatter** (runtime/config) | omitir do frontmatter Codex |
| `identifier:` | `name`/nome do arquivo | nome do arquivo/skill dir | remapear |
| `whenToUse:` | corpo do prompt | corpo do prompt / `description` | mover p/ corpo |
| `description:` | ✅ required | ✅ required | manter |
| `mode:` (ausente) | **required** (`subagent`/…) | conceito de subagent próprio | injetar/mapear |

**Conclusão da propagação:** no Codex, os campos problemáticos (`tools`/`color`/`model`/`identifier`/`whenToUse`) **não têm equivalente de frontmatter** — devem ser **removidos do frontmatter** e **re-expressos nas estruturas nativas do Codex** (`agents/openai.yaml` interface/dependencies; `plugin.json` interface.brandColor; ou simplesmente omitidos). Isso reforça "adaptar não é copiar" em triplo: cada um dos 3 providers quer uma forma diferente do mesmo dado.

**Correção ao plano:** a tabela §12.2 ganha a **coluna Codex** (acima); o **adapter `codex-home` do engine precisa ser estendido** — o `agents/**`→`<name>.toml` ingênuo não reflete o Codex real (plugin+skills+`agents/openai.yaml`). Risco **R18 (Alto): adapter codex-home do engine assume schema Codex desatualizado** → mitigar reescrevendo a projeção Codex para o modelo plugin/skills/`openai.yaml`/`hooks.json` real, com **validação nativa via `codex` CLI** (`codex plugin`/`doctor`) pós-projeção. **Confirmar cada campo na doc oficial do Codex, nunca presumir** (a própria suposição do adapter atual é o exemplo do anti-padrão).

### 12.5 Campos de SKILL (slash commands) — verificação completa nos 3 providers

> "Descarrego de consciência" do operador: verifiquei **TODOS** os campos restantes de frontmatter (skills + agentes) contra os schemas reais. **Conjunto fechado confirmado** — sem campos ocultos. Agentes: exatamente 7 chaves (`model`, `description`, `tools`, `color`, `whenToUse`, `identifier`, `name`) — **nenhum agente usa** `temperature`/`permission`/`disable`/`proactive`. Skills: exatamente 6 chaves.

**Como as skills do dimmy-dev funcionam:** cada `skills/<nome>/SKILL.md` é um **slash command que despacha para um agente nomeado** ("Aciona o agente `briefing-ingest`"). Isso mapeia limpo para o campo `agent:` do command do OpenCode.

**Schema real de command/skill por provider (confirmado):**
- **OpenCode command:** `template` (req), `description`, `agent`, `model`, `subtask`. **Sem `allowed-tools`, sem `argument-hint`.** Argumentos via `$ARGUMENTS`/`$1`. (Skills OpenCode são separadas; podem coexistir.)
- **Codex:** SKILL.md frontmatter = **só `name` + `description` (+ `metadata` opcional)** — confirmado em 3 system-skills reais. **Sem `allowed-tools`, `argument-hint`, `color`, `tools`.** Prompts/commands custom via `~/.codex/prompts/` (args `$ARGUMENTS`/`$1`).

**Tabela de campos de SKILL (Claude-source → 3 providers):**
| Campo Claude (skill) | Ocorr. | OpenCode | Codex | Ação |
|---|---|---|---|---|
| `description:` | 61 | ✅ | ✅ (req) | manter |
| `argument-hint:` | 54 | ❌ sem equivalente (args via `$ARGUMENTS`) | ❌ sem equivalente | mover p/ corpo do command/`description`; **não** emitir como campo |
| `allowed-tools:` (array) | 54 | ❌ sem equivalente (command usa `agent`/`model`) | ❌ sem equivalente (SKILL.md não tem) | derivar `permission`/`agent` no alvo; **não** emitir array |
| `non_user_invocable:` (bool) | 61 | ❌ não-padrão | ❌ não-padrão | **lógica do plugin, não do provider** — preservar no canônico; no alvo, skills internas viram referência (não command) ou ganham `disable`/omissão |
| `protocol_skill_role:` | 61 | ❌ não-padrão | ❌ não-padrão | idem — metadado canônico do plugin; filtra o que vira command vs skill-de-referência |
| `name:` | 7 | ✅ (skill) | ✅ (req) | manter quando presente; senão derivar do dir |

**Achado importante (`non_user_invocable`/`protocol_skill_role`):** essas 2 chaves são **taxonomia interna do plugin** (distinguem as ~8 skills protocolares não-invocáveis das ~53 públicas), **não campos de provider**. Devem (a) ser **preservadas no canônico** (MI-5), e (b) governar a **projeção seletiva**: skill `public_invocable` → vira slash command no provider; skill `non_user_invocable` (ex.: `harness-9-dimensions`, `security-domains`) → projeta como **skill/referência consultável**, NÃO como command exposto. Um port ingênuo que emitisse todas as 61 como commands exporia 8 skills internas ao operador — anti-padrão.

**Bônus verificado — `hooks.json` do Codex é byte-shape-idêntico ao do Claude:** exemplo real do install (`{"hooks":{"PostToolUse":[{"matcher":"Write|Edit","hooks":[{"type":"command","command":"./scripts/…"}]}]}}`). Codex usa **path relativo `./scripts/`** (não `${CLAUDE_PLUGIN_ROOT}`) → o rebind de plugin-root é trivial (path relativo ao plugin). Reconfirma o veredito co-primário (§11.6).

**Conclusão do descarrego:** nenhum campo fica sem destino. Campos sem equivalente de provider (`argument-hint`, `allowed-tools`, `non_user_invocable`, `protocol_skill_role`, `whenToUse`, `identifier`, `tools`-array, `color`-nome, `model`-bare) → **transformados ou movidos para corpo/estruturas nativas, nunca emitidos verbatim**. Campos canônicos-do-plugin (`non_user_invocable`, `protocol_skill_role`) → preservados na fonte + governam projeção seletiva. Tudo validado por **schema nativo do provider** pós-projeção (R17/R18).
```
