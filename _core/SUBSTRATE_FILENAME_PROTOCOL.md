# SUBSTRATE_FILENAME_PROTOCOL — Substrato universal multi-provider (v1.29.0+)

**Versao:** 1.0.0 (introduzido em dimmy-dev v1.29.0)
**Natureza:** Protocolo canonico do `_core/`. Governa o modelo de nome de arquivo dos artefatos de instrucao gerados pelo plugin, de modo que o MESMO substrato seja lido nativamente por Claude Code, OpenCode e Codex CLI, byte-a-byte identico, em qualquer ordem de transito entre providers.

> **Consumido por:** `project-init`, `brain-map`, `claude-md-generator`, `project-structure-curator` (geradores), `brain_reverse_link_hook.py` (skip-list), `migrate-project` (migracao), `metadata-schema` (campo `substrate_filename_mode`), e todo agente/skill que escreve ou nomeia arquivo de instrucao em projeto materializado. Propagado em `PLUGIN_BRIEFING.md` e no `ARCHITECTURAL_PLAYBOOK`.

---

## 1. Motivacao

Antes da v1.29.0 o plugin gerava arquivos de instrucao nomeados `CLAUDE.md` (convencao do Claude Code). OpenCode le `AGENTS.md` nativo (e `CLAUDE.md` so como fallback desligavel); Codex le `AGENTS.md`. Para que um projeto iniciado em qualquer provider continue em qualquer outro lendo o MESMO substrato, o plugin passa a materializar:

- **`AGENTS.md`** — arquivo fisico real e canonico (conteudo de instrucao).
- **`CLAUDE.md`** — symlink relativo para `AGENTS.md` no mesmo diretorio.

Um unico inode, dois nomes. Cada provider le seu nome nativo; o conteudo e identico por construcao. Doutrina invioladaa: o substrato no disco NUNCA muda por provider (o provider muda so COMO le/dispara, nunca O QUE grava).

---

## 2. Invariantes (INV-1..6)

**INV-1 — Arquivo canonico fisico.** Em toda location gerada, o arquivo real com bytes e `AGENTS.md`. `CLAUDE.md` e um symlink RELATIVO no mesmo diretorio: `ln -s AGENTS.md CLAUDE.md`. Relativo (nao absoluto) para sobreviver a move/rename/clone.

**INV-2 — Escrever-so-o-real.** Geradores (`project-init`, `brain-map`, `claude-md-generator`, `project-structure-curator`) escrevem/editam APENAS `AGENTS.md`. NUNCA fazem `Write`/`Edit` num path que termina em `CLAUDE.md` no substrato gerado. Apos escrever `AGENTS.md`, chamam a rotina idempotente `ensure-symlink`. (Escrever ambos os paths separadamente faria divergir; proibir escrita em `CLAUDE.md` torna a falha irrepresentavel.)

**INV-3 — `ensure-symlink` idempotente.** Dado o diretorio `D`:
- Se `D/CLAUDE.md` ja e symlink -> `AGENTS.md`: no-op.
- Se `D/CLAUDE.md` e symlink para outro alvo: re-apontar para `AGENTS.md`.
- Se `D/CLAUDE.md` e arquivo REAL (projeto pre-migracao, ou editor materializou o link): NAO sobrescrever. Em geradores, emitir aviso instruindo `/migrate-project`; na migracao, executar a consolidacao `git mv` (Secao 5).
- Se `D/AGENTS.md` ausente mas `D/CLAUDE.md` e arquivo real: projeto nao-migrado -> mesmo caminho de aviso.

**INV-4 — Edicao via symlink cai no real.** Qualquer ferramenta que abre `CLAUDE.md` le/escreve `AGENTS.md` (mesmo inode). O hook trata o nome como nao-evento nas locations de indice (Secao 4).

**INV-5 — Conteudo substantivo identico.** A renomeacao muda so o modelo de nome. O conteudo de instrucao e identico entre providers. Apenas mencoes auto-referenciais ao nome do arquivo (ex.: "este CLAUDE.md") sao atualizadas, por clareza — nao por necessidade, ja que ambos os nomes resolvem ao mesmo inode.

**INV-6 — Copy-mode fallback.** Em filesystems sem suporte a symlink (alguns Windows/CI/`git core.symlinks=false`/extracao de zip), o gerador escreve `CLAUDE.md` como arquivo REAL, re-sincronizado de `AGENTS.md` a cada run, com uma primeira linha-marcador de arquivo-gerado. Controlado por `metadata.yaml#substrate_filename_mode: symlink | copy` (default `symlink`; auto-downgrade quando a sondagem do `project-init` falha; override manual permitido).

---

## 3. Locations geradas (todas seguem INV-1..6)

1. `{repo-root}/AGENTS.md` (+ `CLAUDE.md` ->) — por `project-init` (passo 4.5) + mantido por `project-structure-curator`.
2. `{slug}-brain/AGENTS.md` (+ `CLAUDE.md` ->) — por `brain-map` (passo 15); inicial por `project-init` (passo 4).
3. `{slug}-app/{subpasta}/AGENTS.md` (+ `CLAUDE.md` ->) — por `claude-md-generator` (passo 7).

(O proprio plugin tambem aplica a doutrina aos seus dois arquivos de documentacao: `AGENTS.md` raiz + `_core/AGENTS.md`, com `CLAUDE.md` symlink em cada — "plugin-self pass". Ver ARCHITECTURAL_PLAYBOOK secao de auto-melhoria.)

---

## 4. Interacao com o hook (`brain_reverse_link_hook.py`)

O hook deve aprender `AGENTS.md` nas locations de indice, espelhando o tratamento atual de `CLAUDE.md`:
- `is_brain_artifact()` exclui o indice do Brain por nome: a checagem passa de `pure.name == "CLAUDE.md"` para `pure.name in ("AGENTS.md", "CLAUDE.md")`. Com INV-1, as edicoes caem em `AGENTS.md` (o real), entao o hook ve `AGENTS.md` e DEVE puला-lo (skip) exatamente como pulava `CLAUDE.md`. Manter tambem o ramo `CLAUDE.md` (defensivo: editor que escreva via symlink pode expor qualquer nome).
- O `{repo-root}/AGENTS.md` ja esta fora do escopo `-brain/` do hook (`is_brain_artifact` retorna False) — sem mudanca de comportamento alem do docstring.
- App-subfolders `AGENTS.md` vivem sob `{slug}-app/`, fora de `-brain/` — o hook ja os ignora.

Nota de fidelidade (v1.28.0): o hook NAO usa `${CLAUDE_PLUGIN_ROOT}` no codigo Python — resolve `get_timestamp.py` via `Path(__file__).parent` (ja provider-agnostico) e `session_id` via `payload.get("session_id") or os.environ.get("CLAUDE_SESSION_ID") or pid`. Ver PLUGIN_ROOT_RESOLUTION abaixo.

---

## 5. Migracao (projetos materializados)

Projetos materializados antes da v1.29.0 tem `CLAUDE.md` reais. A migracao `v1.28.0-to-v1.29.0` (ver `migrations/`) detecta (read-only) `CLAUDE.md` real sem `AGENTS.md` irmao e, com human-gate em duas etapas:
- `git tag pre-migration-v1.29.0` (projetos gerados sao repo git — `project-init` faz `git init`).
- Para cada location (repo-root, brain-root, cada app-subfolder): `git mv CLAUDE.md AGENTS.md` (preserva conteudo + history) + `ln -s AGENTS.md CLAUDE.md`.
- Setar `metadata.yaml#substrate_filename_mode` + `multiprovider_enabled[]`.
- `/brain-map rebuild` pos-acao (re-assegura symlinks). Verificacao: `readlink CLAUDE.md == AGENTS.md`; hash de `AGENTS.md` == hash do antigo `CLAUDE.md`; grafo inalterado.

Copy-mode (INV-6) e o escape para FS sem symlink.

---

## 6. PLUGIN_ROOT_RESOLUTION — resolucao agnostica de raiz do plugin

`${CLAUDE_PLUGIN_ROOT}` e uma variavel injetada SO pelo Claude Code, e aparece APENAS no manifesto de hooks (`hooks.json`), nunca no codigo Python do hook. Resolucao canonica multi-provider, em ordem:
1. **Variavel do provider** quando existe: `${CLAUDE_PLUGIN_ROOT}` (Claude). OpenCode/Codex resolvem o path do plugin pela sua propria convencao (path absoluto materializado na instalacao; Codex usa path relativo `./scripts/...` no `hooks.json` bundlado).
2. **`Path(__file__).parent`** para scripts que se auto-localizam (ja e o caso de `get_timestamp.py` e do proprio hook) — provider-agnostico, preferencial.
3. **Ancestor-walk** via `metadata.yaml#project_slug` (fallback, ja usado por `find_brain_root_via_metadata`).

Regra: nenhum codigo de logica do hook depende de `${CLAUDE_PLUGIN_ROOT}`; apenas o manifesto de cada provider resolve o comando do hook para o seu mecanismo. O `_core/` permanece referencia externa estavel (namespace `plugin_core:` no grafo) independente da convencao de plugin-root do provider.

---

## 7. Grafo permanece filename-agnostico

A renomeacao `CLAUDE.md`->`AGENTS.md` NAO altera `_graph/edges.yaml` nem `index.yaml`: nenhum `node_id` ou edge codifica o nome "CLAUDE.md". O indice do Brain e OUTPUT do `brain-map`, nao um node indexado (excluido do glob de descoberta). Belt-and-suspenders: o glob de exclusao do `brain-map` adiciona `AGENTS.md` alem de `CLAUDE.md`. Edge.id hashing/slugify permanece fixado a um unico script compartilhado (nenhum provider reimplementa) para nao fragmentar o grafo entre runs cross-provider.

---

## 8. Anti-padroes

- Escrever `CLAUDE.md` diretamente no substrato gerado (viola INV-2; cria divergencia). 
- Reimplementar `ensure-symlink`/edge.id por provider (fragmenta).
- Sobrescrever `CLAUDE.md` real de projeto legado sem passar pela migracao (perda de conteudo).
- Symlink absoluto (quebra em move/clone) — usar sempre relativo.
- Tratar `AGENTS.md` do indice do Brain como artefato indexavel (poluiria grafo + dispararia hook).
