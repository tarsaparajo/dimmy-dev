# NAMESPACING_EXCEPTION_PROTOCOL — Fronteira entre underscore semantico e underscore de namespacing (v1.31.0+)

**Versao:** 1.0.0 (introduzido em dimmy-dev v1.31.0)
**Natureza:** Protocolo canonico do `_core/`. Declara a fronteira entre os dois usos distintos de prefixo underscore (`_`) no dimmy-dev, e formaliza por que o dimmy-dev e **excecao** a convencao "clean bundle-member names" do global-plugins 2.0.0. Garante que nenhuma leitura ampla de "remover underscores" toque a doutrina semantica do plugin.

> **Consumido por:** `project-dimmy.mjs` (driver de projecao — placement do bundle), `self-improve` + `plugin-coherence-check` (auditoria de conformidade vs global-plugins), `migrate-project` (reconhece a excecao ao computar cadeia), e todo agente que evolui o plugin alinhando-o a convencoes upstream. Propagado em `PLUGIN_BRIEFING.md` (parte 05) e no `ARCHITECTURAL_PLAYBOOK`.

---

## 1. Dois usos de underscore — nunca confundir

O dimmy-dev usa o prefixo `_` em **dois sentidos completamente distintos**. Confundi-los e anti-padrao operacional.

### 1.1 Underscore SEMANTICO (doutrina funcional — NUNCA renomear)

Pastas e arquivos cujo `_` faz parte da **funcionalidade do plugin**: sao referenciados por agentes/skills por **path literal** e/ou **materializados no Brain do projeto do usuario** (`{slug}-brain/`) e no repo root (`core/`/`_strategic/`). Renomear qualquer um quebra a leitura graph-first (P11/P16), o DAG por onda, e a estrutura em disco de projetos ja materializados.

| Path semantico | Refs (agents/skills/_core) | Papel | Materializado em |
|----------------|----------------------------|-------|------------------|
| `_core/` | ~293 | Verdade fundamental do plugin + verdade empirica do projeto | repo root `core/` + `{slug}-brain/` interno |
| `_graph/` | ~123 | Grafo materializado (`edges.yaml` + `index.yaml`) | `{slug}-brain/_graph/` |
| `_dag.md` | ~59 | Decision Axes Gate por onda | `{slug}-brain/modeling/wave-N/_dag.md` |
| `_strategic/` | ~28 | Strategic Mapping sibling de `core/` | repo root `_strategic/` |
| `_definitions/` | ~16 | Vocabulario controlado de Strategic Mapping | `_strategic/{slug}/_definitions/` |
| `_review.md` | ~14 | Relatorio de wave-review | `{slug}-brain/reviews/wave-N/_review.md` |
| `_mode.md` | ~13 | Modo extend/reopen de gate em branch | `{slug}-brain/gates/branches/{slug}/{gate}/_mode.md` |

**Regra dura:** nenhuma migracao, refactor ou alinhamento a convencao upstream pode renomear, mover de eixo, ou despojar do underscore qualquer item desta tabela. Eles sao contrato com agentes E com o disco de projetos materializados.

### 1.2 Underscore de NAMESPACING (infra de bundle — convencao global-plugins)

O unico underscore "de namespacing" e o **bundle privado** `_dimmy-dev/` (= `_<slug>`) projetado em cada provider home (`~/.config/opencode/_dimmy-dev/`, `~/.codex/_dimmy-dev/`). Ele agrupa a infra nao-padrao do plugin (`_core/`, `schemas/`, `templates/`, `migrations/`, scripts de `hooks/`, e a doutrina nao-invocavel em `knowledge/`) para que dois plugins co-instalados no mesmo provider home nao colidam (ver `migrations/v1.29.4-to-v1.30.0.md` e a doutrina de namespacing em `PLUGIN_BRIEFING` parte 05).

Note que o `_core/` **dentro** do bundle preserva seu nome: `_dimmy-dev/_core/`. O bundle so muda a **PLACEMENT** (onde, no provider home), nunca o **NOME** dos membros semanticos.

---

## 2. Por que o dimmy-dev e excecao a "clean bundle-member names" (global-plugins 2.0.0)

A convencao 2.0.0 do global-plugins ("clean bundle-member names") faz duas coisas, ambas cirurgicas e ambas inaplicaveis ou ja satisfeitas aqui:

### 2.1 `rename-bundle-member` `_engine` -> `engine` — NO-OP no dimmy-dev

A regra renomeia apenas os membros de infra do bundle listados na constante fixa `BUNDLE_SIBLING_NAMES = ['engine','dist']`. O dimmy-dev **nunca projeta** `_engine/` nem `dist/` para o bundle de provider — a engine 0.8.1 bundlada vive **so no repo do plugin** (`/engine/`), e o OpenCode carrega o plugin TS de `plugins/` (sem `dist/`). Logo a regra nao tem alvo aqui. O `_core/` NAO esta em `BUNDLE_SIBLING_NAMES` e portanto nunca seria renomeado por ela.

### 2.2 Destino no bundle JA CORRIGIDO para `knowledge/` limpo; relocacao da FONTE canonical fica diferida

Aqui ha **dois conceitos distintos** que nunca devem ser confundidos (a confusao foi corrigida em v1.31.0):

**(a) Destino da projecao no bundle — JA CORRETO (`_dimmy-dev/knowledge/`, v1.31.0+).** As 8 skills protocolares `non_user_invocable` (`harness-9-dimensions`, `agent-evaluation-protocol`, `security-domains`, `harness-integration-planes`, `foresight-presentation`, `strategic-abstraction`, `strategic-abstraction-audit`, `strategic-mapping-folder-structure`) sao projetadas para **`_dimmy-dev/knowledge/<nome>/`** — nome LIMPO, na RAIZ do bundle, sibling de `_core/`/`schemas/`/`templates/`/`migrations/`/`hooks/` — exatamente como o global-plugins 2.0.0 projeta sua doutrina em `_<slug>/knowledge/`. Antes de v1.31.0 o `project-dimmy.mjs` projetava para `_dimmy-dev/skills/_knowledge/`, errado de duas formas: criava um `skills/` DENTRO do bundle (mas `skills/` e superficie PADRAO da RAIZ do home, nunca do bundle) e usava `_knowledge` aninhado. **Esse destino e livre e mudavel plugin-side** — nenhum agente o referencia (os agentes leem `skills/<nome>/SKILL.md`), entao corrigi-lo nao quebra nada. Feito em v1.31.0 editando uma linha do Post-step B do `project-dimmy.mjs`.

**(b) Relocacao da FONTE canonical `skills/<nome>` para um `knowledge/` top-level — DIFERIDA.** A regra `relocate-subpath` do global-plugins 2.0.0 move a doutrina para fora do canal `skills/` **tambem no canonical**, e depende do reescritor G5 `rewriteNamespacedRefs` (engine >=1.1.0) para reescrever referencias internas por provider. A engine bundlada do dimmy-dev e **0.8.1 frozen pre-1.0.0** (sem `classifyTopLevelDir`/`bundleSubPath`/`privateBundleDir`/G5). Alem disso, o Claude (whole-repo install) le essas skills **de `skills/` direto**, e os agentes referenciam `skills/<nome>/SKILL.md` — mover a FONTE quebraria o Claude. Portanto a fonte canonical permanece em `skills/<nome>/` ate (e se) o dimmy-dev migrar para uma engine >=2.0.0 com G5. **Isto e independente do destino no bundle**, ja corrigido em (a).

### 2.3 `classifyTopLevelDir` nunca renomeia — so reposiciona

O classificador de diretorios do global-plugins (1.1.0+) decide apenas **PLACEMENT** (SHARED na raiz vs PRIVATE no bundle `_<slug>/` vs SKIP), e **nunca renomeia** uma pasta. Sob essa logica, `_core` permaneceria `_core` mesmo no global-plugins — ele so iria para `_<slug>/_core/`, que e exatamente onde o dimmy-dev ja o coloca. A conformidade de placement ja esta satisfeita; nao ha rename a fazer.

---

## 3. Invariantes

1. **Underscore semantico e intocavel.** Itens da tabela §1.1 nunca sao renomeados, movidos de eixo, nem despojados do `_` por nenhuma migracao, refactor ou alinhamento upstream.
2. **So o bundle `_dimmy-dev/` e namespacing.** O unico underscore "de infra" e o diretorio de bundle por-plugin. Membros dentro dele preservam o proprio nome.
3. **Placement, nao nome.** Alinhamento a convencoes de namespacing do global-plugins muda onde a infra vive no provider home, nunca o nome de um path semantico.
4. **Destino do bundle = `knowledge/` limpo (v1.31.0+); fonte canonical fica em `skills/<nome>/`.** As 8 skills protocolares sao projetadas para `_dimmy-dev/knowledge/` (raiz do bundle, nome limpo); a FONTE permanece em `skills/<nome>/` ate o dimmy-dev rodar uma engine >=2.0.0 com reescritor G5 (mover a fonte quebraria o Claude, que le de `skills/`). Nunca um `skills/` dentro do bundle.
5. **Auditoria respeita a excecao.** `self-improve` e `plugin-coherence-check`, ao comparar o dimmy-dev com convencoes upstream do global-plugins, tratam os itens §1.1 como excecao documentada — nunca emitem finding pedindo rename desses paths.

## 3.5. Nota — Codex projection omite o symlink CLAUDE.md (parity gap conhecido, baixo impacto)

Na projecao do **proprio plugin** para os dotfolders, o `engine/providers/opencode-home.js` emite o par `AGENTS.md` (real) + `CLAUDE.md` (symlink); o `engine/providers/codex-home.js` emite **apenas** `AGENTS.md` (sem `opSymlink` do CLAUDE.md). Resultado: `.opencode/` ganha o par symlink, `.codex/` ganha so `AGENTS.md`. **Impacto baixo e deliberadamente aceito por ora:** o Codex le `AGENTS.md` nativo (nao precisa de `CLAUDE.md`), e a engine 0.8.1 bundlada e frozen — adicionar o `opSymlink` ao adapter Codex toca a engine, fora do escopo de uma release plugin-side. Registrado aqui como divergencia conhecida de INV-1 nas projecoes de provider; fechavel em release futura que mexa na engine (ou documentar como omissao permanente, ja que Codex nao consome `CLAUDE.md`). NAO afeta o substrato gerado em projetos do usuario (la INV-1 e integral).

---

## 4. Referencias

- Namespacing do bundle: `_core/PLUGIN_BRIEFING/release-narrative/` (apendice append-only por faixa de versao, **fora** do conjunto coeso desde a v1.91.0), clausula v1.30.0 na faixa `01-v1.34.0-a-v1.47.0.md`; a divisao por faixa e a razao de o alvo ter mudado + `migrations/v1.29.4-to-v1.30.0.md`.
- Driver de projecao: `scripts/project-dimmy.mjs` (BUNDLE = `_dimmy-dev`; Post-steps A/B/D/E).
- Engine 0.8.1 frozen: comentario de cabecalho de `scripts/project-dimmy.mjs`.
- Convencao upstream: global-plugins CHANGELOG 1.1.0 (namespacing generico) + 2.0.0 (clean bundle-member names).
- Migracao que introduz este protocolo: `migrations/v1.30.2-to-v1.31.0.md`.
