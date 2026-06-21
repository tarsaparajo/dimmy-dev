# Dimmy Dev — Plano de Implementação Multi-Provider — PARTE 2
## Re-baseline na engine global-plugins 0.8.1 (v1.29.0 → v1.29.1)

> **Continuação do `MULTIPROVIDER_IMPLEMENTATION_PLAN.md` (Parte 1).** A Parte 1 entregou a adaptação multi-provider (substrato AGENTS.md+symlink, adapters de hook, migração unificada, projeção via engine 0.5.1). Esta Parte 2 **re-baselina a projeção na engine 0.8.1**, trazendo fixes/features que a engine implementou desde então — **apenas o que aprimora, nunca o que deteriora**.
> **Status:** ✅ CONCLUÍDO (commits `908fc55` re-baseline + propagação canônica). Verificação E2E toda verde.
> **Natureza:** TEMPORÁRIO e PERSISTENTE — só o operador exclui.
> **Versão-alvo:** `v1.29.0 → v1.29.1` (patch — fixes de projeção + owner-identity; sem tocar substrato; sem migração).

---

## 0. Princípio-guia do operador

> *"Não é pra você importar coisas que vão deteriorar o funcionamento do plugin. É só pra você ver o que cabe, o que funciona, o que é interessante a termos de aprimorar, de ajustar — e não de deteriorar, destruir, desfazer, romper."*

Toda decisão abaixo obedece: **aditivo/corretivo, preservando 100% do que já funciona.** Nada que quebre o substrato, a doutrina co-localizada, ou os adapters de hook.

---

## 1. Por que re-baselinar — a engine evoluiu 0.5.1 → 0.8.1

A projeção da Parte 1 usou a engine **v0.5.1**. A engine está em **v0.8.1**, com 6 releases que corrigem bugs que eu hand-patchei OU que ainda tenho **latentes**. Verificado no meu output committado atual:

| Release | Mudança | Estado no meu output |
|---|---|---|
| 0.6.0 | Drop `model:` em todos os targets | ✅ já tenho |
| 0.7.0 | Projector pula dirs não-tratados (não copia engine/manifests p/ dotfolders) | ✅ hand-fixei (`providers/` via `paths:[]`) |
| 0.7.0 | Projection-drift guard (`checkProjectionDrift`) | ➖ uso gitignore |
| **0.7.1a** | `[prompt_defense]` table (em vez de bare root key) | ❌ **BUG: tenho `prompt_defense_baseline = """` bare** |
| **0.7.1b** | SKILL.md `description` colon-quoting | ❌ **BUG: 3 skills Codex falham YAML e são puladas** |
| **0.8.0a** | Hex color quoting nativo (`needsYamlQuoting`) | 🔁 **hand-patchei (post-step redundante)** |
| **0.8.0b** | Owner-identity (`[plugin]` prefix + namespacing) | ➕ **não tenho (feature nova)** |
| 0.8.1 | Codex install command (`cp -R .codex/. ~/.codex/`) | 📄 doc only |

### Bugs latentes confirmados (verificação empírica)
- **`.codex/config.toml` linha 6:** `prompt_defense_baseline = """..."""` (bare root key). Ao mergear no `~/.codex/config.toml` do usuário que termina em `[desktop]`, o baseline vaza para `desktop.prompt_defense_baseline`. A engine 0.7.1 emite `[prompt_defense]\nbaseline = "..."` (table re-escopa, append-safe).
- **3 skills Codex (`harness`, `security`, `system-planes`):** `description:` contém `: ` não-quotada → **falham no parse PyYAML** (`mapping values are not allowed`) → Codex **pula silenciosamente** essas 3 skills. A engine 0.7.1 double-quota scalars que um leitor YAML misparsearia.

### Gap confirmado
- **8 skills `non_user_invocable: true`** (harness-9-dimensions, harness-integration-planes, agent-evaluation-protocol, security-domains, foresight-presentation, strategic-abstraction, strategic-abstraction-audit, strategic-mapping-folder-structure) estão **EXPOSTAS** como commands na projeção. A engine não conhece esse flag (só trata `_knowledge` como referência). Devem virar referência consultável, não command exposto. *(NB: `plugin-coherence-check` é `non_user_invocable: false` — fica exposta, correto.)*

---

## 2. Decisões do operador (registradas)

1. **Doutrina co-localizada — MANTER.** A engine 0.7.0+ dropa `_core/`, `schemas/`, `templates/`, `migrations/` das projeções (só projeta dirs tratados: agents/skills/commands/hooks). Hoje estão lá (driver 0.5.0 copiava). **Removê-las quebraria o funcionamento** — os 73 agentes referenciam `schemas/...` e `_core/...` por nome; o modelo precisa resolvê-las no install OpenCode/Codex. → **Re-colocar via post-step.** *(Princípio: importar só o que aprimora.)*
2. **Owner-identity — ADOTAR.** Default da engine 0.8.0; não-adotar exigiria fork dos adapters (re-aplicar a cada bump). Evita colisão de namespace (`/init`, `/model`, `/status`, `/commit` comuns a outros plugins; Codex issue #22626). Custo: invocação OpenCode/Codex vira `/dimmy-dev-init`. **Não toca substrato.**
3. **Versão — patch 1.29.0 → 1.29.1.** Majoritariamente fix de projeção + feature aditiva; sem tocar substrato; sem migração.
4. **Migração de projetos materializados — NÃO É PRECISO** (ver §6).

---

## 3. Abordagem — re-baseline corretivo via engine bundlada

Substituir o driver hand-rolled `scripts/project.js` (engine 0.5.1, path absoluto não-portável `~/.claude/...cache/0.5.0`) pela **engine 0.8.1 bundlada** + post-steps que preservam o que a engine não cobre.

### Passo 1 — Bundlar a engine 0.8.1
- `cp -R marketplaces/global-plugins/engine/ → dimmy-dev-multiprovider/engine/` + `scripts/evolve/project.mjs`. Torna o dimmy-dev **auto-suficiente e portável** (remove o path absoluto que quebra em outra máquina). Commitar (não gitignorar). Documentar a versão da engine bundlada (0.8.1) num header.

### Passo 2 — Driver: engine `project.mjs` + 3 post-steps (ordem importa)
1. **build-opencode primeiro:** `node engine/build-opencode.js <root>` (o `project.mjs` não builda; o adapter OpenCode hard-falha sem `dist/`).
2. **`resolve(root,{targets:['all']}) → projector.planAll → executor.applyPlan`** — aplica nativamente: `[prompt_defense]` table, SKILL.md colon-quoting, color quoting, model-drop, **owner-identity**, skip de dirs não-tratados.
3. **Post-step A — re-colocar doutrina:** `copyTree` de `_core/`, `schemas/`, `templates/`, `migrations/` → `.opencode/` e `.codex/`. Pular `__pycache__`/`*.pyc`. *(Preserva o funcionamento — decisão do operador.)*
4. **Post-step B — filtro non_user_invocable:** para cada skill canônica com `non_user_invocable: true` (8), mover a projetada de `.{opencode,codex}/skills/<dimmy-dev->name>/` → `.../skills/_knowledge/<name>/`. Keyar pelo flag canônico (`skills/<name>/SKILL.md`); contar com o owner-prefix no nome do dir projetado.
5. **Post-step C — re-colocar adapters de hook:** `copyTree(providers/opencode → .opencode)` + `copyTree(providers/codex → .codex)`. DEPOIS do applyPlan (senão a engine clobbera). O `codex_hook_adapter.py` já é location-agnostic.

### Passo 3 — Owner-identity (nativo, adotado)
Sai automático no applyPlan (default 0.8.0). Verificar: `[dimmy-dev]` nas descrições (OpenCode+Codex), `/dimmy-dev-<name>` no OpenCode, `### dimmy-dev` no `.codex/AGENTS.md`. **Não toca substrato.** Documentar a mudança de invocação (não é migração).

### Passo 4 — Limpeza do redundante
- Remover o post-step de color-quote do driver (nativo na engine 0.8.0).
- Remover `scripts/project.js` antigo (substituído por `scripts/evolve/project.mjs`).
- Reconciliar `manifests/frontmatter-transforms.json`: nota de que color quoting é nativo na engine 0.8.0.

---

## 4. O que NÃO muda (preservado — princípio do operador)
- ❌ Substrato gerado (`{slug}-brain/`+`{slug}-app/`, AGENTS.md+symlink) — byte-idêntico, MI-1.
- ❌ Doutrina co-localizada (`_core/schemas/templates/migrations` nas projeções) — re-colocada.
- ❌ Adapters de hook (`providers/opencode/*.ts`, `providers/codex/*`) — re-colocados.
- ❌ `_core/SUBSTRATE_FILENAME_PROTOCOL.md`, `hooks/`, templates — intactos.
- ❌ Migração de projetos materializados — nenhuma (§6).

---

## 5. Verificação E2E
- **config.toml:** `[prompt_defense]` table presente, `prompt_defense_baseline = """` ausente; append após `[desktop]` sintético + parse `tomllib` → baseline no root, sem leak.
- **3 skills Codex:** `harness`/`security`/`system-planes` SKILL.md parseiam com PyYAML (description quotada).
- **OpenCode colors:** todos `color: "#RRGGBB"` quotados (0 bare).
- **non_user_invocable:** as 8 skills protocolares sob `.{opencode,codex}/skills/_knowledge/`, não expostas como command.
- **owner-identity:** `[dimmy-dev]` nas descrições; `/dimmy-dev-*` no OpenCode; `### dimmy-dev` no Codex AGENTS.md.
- **doutrina preservada:** `_core/schemas/templates/migrations` presentes em ambos os dotfolders.
- **adapters de hook:** `.opencode/plugin/dimmy-dev.ts` + `.codex/hooks/codex_hook_adapter.py` no lugar.
- **conformance test:** Claude≡Codex headers (10 campos) ainda passa com o adapter projetado.
- **substrato MI-1:** gerar substrato de teste em cada provider → `AGENTS.md` byte-idêntico + `CLAUDE.md` symlink; diff pré/pós = zero.
- **paridade:** 73/73/73 agentes, 61/61/61 skills.

---

## 6. Migração de projetos materializados — NÃO É PRECISO (resposta à pergunta do operador)

Todas as mudanças desta Parte 2 são **plugin-side projection** — mudam bytes em `.opencode/.codex` (superfície de install do **plugin**), nunca o substrato gerado em projetos do usuário:
- `[prompt_defense]` table, colon-quoting, color quoting, non_user_invocable filter → serialização da config **do plugin**; um projeto materializado não tem esses arquivos.
- Owner-prefix → muda **strings de invocação do plugin** (`/dimmy-dev-init`), não arquivos de projeto.
- Doutrina co-localizada → afeta só o **install do plugin**, não projetos (que já têm seus artefatos gerados).
- O hook (`brain_reverse_link_hook.py`) não lê `_core/schemas/templates`; escreve só em paths resolvidos do projeto.

**Conclusão: zero entrada nova em `migrations/`.** A cadeia de migração (incl. `v1.28.0-to-v1.29.0`) fica intacta. *(Opcional: nota no README de que invocação OpenCode/Codex agora é namespaced — documentação, não migração.)*

---

## 7. Ordem de execução (auto mode)
1. Bundlar engine 0.8.1 + `project.mjs`.
2. Driver com build-opencode + applyPlan + 3 post-steps (doutrina, non_user_invocable, hook adapters).
3. Re-projetar limpo (`.opencode/.codex` regenerados).
4. Verificação E2E (§5).
5. Limpeza do redundante (color post-step, `scripts/project.js`).
6. Bump 1.29.1 + propagação canônica (§8).
7. Commit (autoria humana, P10 — sem footer de IA).
8. Atualizar este MD marcando concluído.

---

## 8. PROPAGAÇÃO CANÔNICA OBRIGATÓRIA (espelhamento — pedido explícito do operador)

> **Toda alteração desta Parte 2 DEVE ser espelhada nos arquivos canônicos do dimmy-dev** — senão é "mudança incompleta" (regra operacional do plugin: Playbook §10/§11/§14). Espelhar em:

| Alvo | O que atualizar na v1.29.1 |
|---|---|
| **`_core/ARCHITECTURAL_PLAYBOOK`** (+ secoes) | Engine 0.8.1 bundlada em `engine/`; novo fluxo de projeção via `scripts/evolve/project.mjs`; owner-identity; estrutura de pastas (`engine/`, `scripts/evolve/`). Bump `Plugin atual: 1.29.1`. |
| **`_core/PLUGIN_BRIEFING`** (parts) | Nota da engine bundlada + owner-identity + os 3 fixes de projeção (config.toml table, colon-quoting, color nativo) + filtro non_user_invocable. |
| **`CHANGELOG.md`** | Entry `[1.29.1]`: re-baseline engine 0.8.1 (fixes 0.7.1a/b config.toml + 3 skills Codex, color nativo 0.8.0, non_user_invocable filter, owner-identity 0.8.0), invocação OpenCode/Codex namespaced, doutrina preservada, sem migração. |
| **`README.md`** | Multi-provider: nota de invocação namespaced (`/dimmy-dev-<cmd>` no OpenCode/Codex), engine bundlada, install command Codex 0.8.1 (`cp -R .codex/. ~/.codex/`). Bump versão. |
| **`GUIDE.md`** | Guia de invocação OpenCode/Codex namespaced; como re-projetar (`scripts/evolve/project.mjs --apply`). Bump versão. |
| **`AGENTS.md`** (raiz, + `_core/AGENTS.md`) | Espelho operacional: engine bundlada, novo fluxo de projeção, owner-identity. Bump `Versao: 1.29.1`. |
| **`.claude-plugin/plugin.json`** | `version: 1.29.1` + descrição atualizada. |
| **`self-improve.md`** | Já referencia AGENTS.md como espelho canônico (Parte 1) — confirmar que cobre os novos arquivos (`engine/`, `scripts/evolve/`). |

**Regra:** os 2 `CLAUDE.md` do próprio plugin (raiz + `_core/`) são `AGENTS.md` real + `CLAUDE.md` symlink (Parte 1) — a propagação de conteúdo vai no `AGENTS.md`.

---

## 9. Garantias-âncora (mantidas da Parte 1)
- **MI-1:** substrato byte-idêntico entre providers (não tocado por esta Parte 2).
- **MI-2:** aditivo, nunca destrutivo (princípio do operador reforçado).
- **MI-3:** canônico (engine + canonical tree) é fonte única; projeções derivadas.
- **MI-4/MI-5:** sem truncar capacidade; doutrina integral preservada.
- **P10:** commits com autoria humana exclusiva (sem footer de IA).
