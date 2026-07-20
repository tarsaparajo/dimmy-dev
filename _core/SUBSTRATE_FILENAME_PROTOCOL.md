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

**INV-2 — Escrever-so-o-real (binda TODO agente write-enabled — lista nao-exaustiva por construcao).** **TODO agente ou skill que escreve ou nomeia arquivo de instrucao** no substrato gerado escreve/edita APENAS `AGENTS.md` (atualmente os geradores conhecidos sao `project-init`, `brain-map`, `claude-md-generator`, `project-structure-curator` — **lista nao-exaustiva: a regra binda qualquer agente write-enabled, presente ou futuro, nao so estes quatro nomeados**). Checklist obrigatorio de todo gerador:
- (a) **NUNCA** fazer `Write`/`Edit` num path que termina em `CLAUDE.md` no substrato gerado (proibir a escrita em `CLAUDE.md` torna a divergencia irrepresentavel).
- (b) **Apos** escrever `AGENTS.md`, chamar a rotina canonica unica `ensure-symlink` (INV-3).
- (c) **Copy-mode** so via `metadata.yaml#substrate_filename_mode: copy` com a linha-marcador canonica (INV-6).

Um novo agente write-enabled herda a regra por construcao — nao precisa ser adicionado a uma lista. Violacao (corpo que escreve `CLAUDE.md`, ou prosa-que-define-agente afirmando que ele escreve em `CLAUDE.md`) e detectada pelo guard `substrate_filename_violation` do `/plugin-coherence-check` (Categoria V).

**INV-3 — `ensure-symlink` (rotina canonica UNICA, idempotente).** Esta e a **fonte unica** da rotina — geradores a **referenciam por nome** ("chamar `ensure-symlink` conforme `_core/SUBSTRATE_FILENAME_PROTOCOL.md` INV-3"), NUNCA re-inlinam a logica (re-inlinar gera drift entre copias — foi a causa-raiz de furos historicos). Dado o diretorio `D`:
- Se `D/CLAUDE.md` ja e symlink -> `AGENTS.md`: no-op.
- Se `D/CLAUDE.md` e symlink para outro alvo: re-apontar para `AGENTS.md` (`ln -sf AGENTS.md CLAUDE.md`).
- Se `D/CLAUDE.md` e arquivo REAL (projeto pre-migracao, ou editor materializou o link): NAO sobrescrever. Em geradores, emitir aviso instruindo `/migrate-project`; na migracao, executar a consolidacao `git mv` (Secao 5).
- Se `D/AGENTS.md` ausente mas `D/CLAUDE.md` e arquivo real: projeto nao-migrado -> mesmo caminho de aviso.
- Em copy-mode (INV-6): em vez do symlink, re-sincronizar `D/CLAUDE.md` (arquivo real com marker) a partir de `D/AGENTS.md`.

> Implementacao de referencia (shell, idempotente): `D=<dir>; if [ -L "$D/CLAUDE.md" ] || [ ! -e "$D/CLAUDE.md" ]; then ln -sf AGENTS.md "$D/CLAUDE.md"; else echo "CLAUDE.md real em $D — rode /migrate-project"; fi`. (Opcional materializar como `scripts/ensure-symlink.sh` invocavel via Bash; o contrato canonico e esta rotina referenciada por nome.)

**INV-4 — Edicao via symlink cai no real.** Qualquer ferramenta que abre `CLAUDE.md` le/escreve `AGENTS.md` (mesmo inode). O hook trata o nome como nao-evento nas locations de indice (Secao 4).

**INV-5 — Conteudo substantivo identico.** A renomeacao muda so o modelo de nome. O conteudo de instrucao e identico entre providers. Apenas mencoes auto-referenciais ao nome do arquivo (ex.: "este CLAUDE.md") sao atualizadas, por clareza — nao por necessidade, ja que ambos os nomes resolvem ao mesmo inode.

**INV-6 — Copy-mode fallback.** Em filesystems sem suporte a symlink (alguns Windows/CI/`git core.symlinks=false`/extracao de zip), o gerador escreve `CLAUDE.md` como arquivo REAL, re-sincronizado de `AGENTS.md` a cada run, com a **linha-marcador canonica de arquivo-gerado como primeira linha**:

```
<!-- GENERATED-COPY-OF: AGENTS.md — substrate_filename_mode=copy. NAO editar; edite AGENTS.md (_core/SUBSTRATE_FILENAME_PROTOCOL.md INV-6). -->
```

Controlado por `metadata.yaml#substrate_filename_mode: symlink | copy` (default `symlink`; auto-downgrade quando a sondagem do `project-init` falha; override manual permitido). **A linha-marcador e o que distingue um `CLAUDE.md` copy-mode LEGAL de uma regressao ILEGAL** (arquivo real sem marker) — o guard `substrate_filename_violation` (Categoria V do `/plugin-coherence-check`) so aceita um `CLAUDE.md` arquivo-real quando `substrate_filename_mode == copy` E a primeira linha bate com este marker canonico.

---

## 2.5. Principio do Output Unico — AGENTS.md (v1.31.0+, normativo)

**A partir de v1.29.0 (reafirmado, auditado e canonizado em v1.31.0), TODO local do plugin — agente, skill, template, doc de `_core/`, schema — que nomeia o arquivo de instrucao GERADO o nomeia como `AGENTS.md` (real) + `CLAUDE.md` (symlink relativo), NUNCA como `CLAUDE.md` solto.** Nomear `CLAUDE.md` como output gerado e **anti-padrao**:
- Se o local e um **passo executavel** de agente (Write/Edit), e **write-hole** — produz um `CLAUDE.md` fisico que diverge do `AGENTS.md` e quebra o substrato universal.
- Se o local e **prosa/doc** (descricao de skill, narrativa de `_core/`, comentario de schema), e **doc-drift** — engana quem le e arrisca reintroduzir o write-hole se um agente for regenerado a partir daquela descricao.

**Excecoes explicitas (NAO sao violacao — devem nomear `CLAUDE.md`):**
1. Arquivos do **proprio plugin**: `CLAUDE.md` raiz do repo e `_core/CLAUDE.md` (sao symlinks reais do plugin, parte do "plugin-self pass").
2. **Nomes de template/componente**: `agents/transversal/claude-md-generator.md`, `skills/claude-md/`, `schemas/project/claude-md-schema.md`, `templates/*claude-md*.md` — sao nomes-semente; o CONTEUDO que produzem cai em `AGENTS.md`.
3. **Guards INV-3 pre-migracao**: passos que detectam "se `D/CLAUDE.md` e arquivo real, NAO sobrescrever" PRECISAM nomear `CLAUDE.md`.
4. Mencoes a **Principios Inviolaveis 17-19** / indice do plugin / skip-list do hook que se referem ao `CLAUDE.md` do proprio plugin.

**Enforcement:** guards `substrate_filename_violation` (write-hole) + `substrate_filename_doc_drift` (prosa) do `/plugin-coherence-check` (Categoria V) com allowlist para as excecoes acima.

**Evidencia de saneamento (v1.31.0):** fechado o write-hole ativo do `brain-map` Step 15 (mandava "Regenerar CLAUDE.md textual") e saneados 53 residuos de wording em `_core/` (CODE_QUALITY_PRINCIPLES_CATALOG, APP_GLOBAL_INSTRUCTIONS_TEMPLATE, CORE_FOLDER/EMPIRICAL/STRATEGIC_MAPPING protocols, secao-04/05/06/08 do Playbook), skills (`claude-md`, `init`, `brain-map`, `status`, `migrate-project`), agentes (`briefing-ingest`) e schemas. Propagado no `ARCHITECTURAL_PLAYBOOK` e no `PLUGIN_BRIEFING`.

---

## 3. Locations geradas (todas seguem INV-1..6)

1. `{repo-root}/AGENTS.md` (+ `CLAUDE.md` ->) — por `project-init` (passo 4.5) + mantido por `project-structure-curator`.
2. `{slug}-brain/AGENTS.md` (+ `CLAUDE.md` ->) — por `brain-map` (passo 15); inicial por `project-init` (passo 4).
3. `{slug}-app/{subpasta}/AGENTS.md` (+ `CLAUDE.md` ->) — por `claude-md-generator` (passo 7).

(O proprio plugin tambem aplica a doutrina aos seus dois arquivos de documentacao: `AGENTS.md` raiz + `_core/AGENTS.md`, com `CLAUDE.md` symlink em cada — "plugin-self pass". Ver ARCHITECTURAL_PLAYBOOK secao de auto-melhoria.)

**Projecao multi-provider preserva o symlink (v1.65.1+, normativo).** Quando `scripts/project-dimmy.mjs` projeta a doutrina (`_core/`) para os bundles `{dot}/_dimmy-dev/`, o `CLAUDE.md` de `_core/` **permanece symlink** para o `AGENTS.md` irmao — nunca uma copia regular sem marker. `copyTree` recria o link (`readlinkSync` + `symlinkSync`) em vez de dereferencia-lo com `copyFileSync`. Escopo do guard `substrate_filename_violation` (Categoria V): os `CLAUDE.md` dos bundles de provider **contam** e devem ser symlink (ou copy-mode com marker INV-6) — nao sao isentos por serem projecao.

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
