# Evolution Ledger — dimmy-dev

Ledger append-only de evolucoes do plugin alinhadas a convencoes do global-plugins (a fonte canonica de "como um plugin multi-provider deve evoluir"). Cada entrada registra a versao, a data, o que foi alinhado/adotado da doutrina upstream, e a fronteira de excecao quando o dimmy-dev diverge deliberadamente do default upstream.

Complementa o `CHANGELOG.md` (que registra TODA mudanca, em formato Keep a Changelog). Este ledger e estreito: so o que toca **conformidade multi-provider e namespacing** vs global-plugins.

> Convencao herdada do global-plugins: edits fluem da fonte canonica; o delta e re-projetado a cada provider com paridade, bump SemVer, CHANGELOG e este ledger. Ver `_core/NAMESPACING_EXCEPTION_PROTOCOL.md`.

---

## [1.43.3] - 2026-07-13

**Fix de 2 bugs de resolucao de path nos hooks (`brain_reverse_link_hook.py` + `brain_drift_check_hook.py`) — re-projetado a cada provider com paridade.** Os hooks casavam `core/`/`-brain/` em qualquer posicao do path, sem distinguir "projeto" de "dentro da arvore do proprio plugin". BUG 1: o PostToolUse injetava header `core_artifact` espurio nos `.md` do plugin (guard `_is_inside_plugin` via `.claude-plugin/plugin.json` ancestral resolve). BUG 2: o Stop-hook lia o brain.db do projeto-hospedeiro (guard em `_find_brain_root` resolve). Os hooks vivem no bundle privado `_dimmy-dev/hooks/` de cada provider; a re-projecao via `node scripts/project-dimmy.mjs --apply` propagou o delta as 3 projecoes (opencode/codex/antigravity) com **paridade byte-a-byte confirmada** (sha256 identico nas 4 copias de cada hook). So stdlib; validado com fixtures (plugin nao recebe header, projeto real ainda recebe). Sem migracao de schema (chain_continuity). Detalhes em `CHANGELOG.md` [1.43.3].

## [1.43.2] - 2026-07-12

**Fix de resolucao no motor deterministico do rebuild (`brain_rebuild.py`) — re-projetado a cada provider com paridade.** Correcao de falso-positivos de `broken` no re-derivador: indexacao de `core/` sibling (referenced-only, `is_core=1`) + colapso de `../` + indice reverso node-id->path + parser de lista inline + ids-de-bloco de spec no `section_index`. O hook `brain_rebuild.py` vive no bundle privado `_dimmy-dev/hooks/` de cada provider; a re-projecao via `node scripts/project-dimmy.mjs --apply` propagou o delta as 3 projecoes (opencode/codex/antigravity) com **paridade byte-a-byte confirmada** (sha256 identico nas 4 copias). +103/-6 linhas num unico arquivo; nenhuma mudanca de superficie de descoberta, contagem de manifest, ou fronteira de excecao de namespacing — o escopo estreito deste ledger e tocado so pela propagacao mecanica do arquivo de hook. Sem migracao de schema (patch interno; chain_continuity salta). Detalhes em `CHANGELOG.md` [1.43.2].

## [1.43.1] - 2026-07-12

**Fix de quoting no emissor YAML do motor de rebuild (`brain_rebuild.py`) — re-projetado a cada provider com paridade.** Patch cirurgico de 2 linhas no `yaml_scalar` (o unico choke-point de serializacao YAML do motor deterministico de `/brain-map rebuild`): escalares com TAB literal agora sao quotados e o TAB e escapado para `\t`, fechando o ultimo gap residual do allowlist de quoting. O hook `brain_rebuild.py` vive no bundle privado `_dimmy-dev/hooks/` de cada provider (nao e superficie de descoberta nativa); a re-projeção via `node scripts/project-dimmy.mjs --apply` propagou o delta as 3 projecoes (opencode/codex/antigravity) com **paridade byte-a-byte confirmada** (sha256 identico nas 4 copias: canonica + 3 bundles). Nenhuma mudanca de superficie de descoberta, contagem de manifest, ou fronteira de excecao de namespacing — o escopo estreito deste ledger e tocado apenas pela propagacao mecanica do arquivo de hook. Sem migracao (patch interno; a cadeia de `/migrate-project` salta). Detalhes em `CHANGELOG.md` [1.43.1].

## [1.43.0] - 2026-07-12

**Architecture Vision + protocolos de producao + remocao do overlay LangChain/LangGraph — adicao liquida de superficie, sem impacto multi-provider estrutural.** A release adiciona 1 agente (`architecture-vision-writer`) + 4 skills (`architecture-vision` publica, `architecture-vision-narrative` + `harness-production-protocol` + `system-planes-production-protocol` protocolares `non_user_invocable`) + 1 schema + 3 templates + 1 entrada no `CANONICAL_TOPIC_REMAP` do hook, e **remove** 1 skill (`langchain-langgraph-practices`) + 1 template + 1 instancia de stack-refinement. Todos seguem os padroes canonicos de descoberta: a skill publica com frontmatter completo (emitida como `.codex/prompts/` no Codex, descoberta pelo Antigravity via `name:`); as skills protocolares `non_user_invocable` sao roteadas automaticamente para o bundle privado `_dimmy-dev/knowledge/` (nao viram command exposto); o agente em `agents/briefing/` e achatado pela projecao AGY. A projecao a cada provider e mecanica (auto-discovery do filesystem); os manifests carregam as contagens humano-visiveis (82/84/78). Reprojetado via `node scripts/project-dimmy.mjs --apply`. Fronteira de excecao (underscores semanticos de `_core/`) intacta. Detalhes em `CHANGELOG.md` [1.43.0] + `migrations/v1.42.0-to-v1.43.0.md`.

## [1.42.0] - 2026-07-11

**Interface & Dashboard Direction — extensao aditiva, sem impacto multi-provider estrutural.** A release adiciona 8 arquivos de doutrina ao `_core/DESIGN_PORTAL/` (6 interface-archetypes + 2 motion) e edita metodos/schemas/templates existentes; nenhum agente ou skill novo, entao a superficie de descoberta de cada provider (skills com `name:`, agentes flat no Antigravity, prompts no Codex) nao muda. Doutrina projeta como `_core` (bundle privado `_dimmy-dev/knowledge/` nos providers). Contagens 81/81/77 inalteradas. Reprojetado via `node scripts/project-dimmy.mjs --apply`. Fronteira de excecao (underscores semanticos) intacta. Detalhes em `CHANGELOG.md` [1.42.0].

## [1.41.0] - 2026-07-11

**Grupo transversal de Design (Brand & Front-end) — adicao de superficie, sem impacto multi-provider estrutural.** A release adiciona 5 agentes + 13 skills + `_core/DESIGN_PORTAL/` + 5 schemas + 2 hooks Python (`generate_image.py` novo; `render_init.py` chegou em 1.40.0). Todos seguem os padroes canonicos de descoberta: skills com `name:` no frontmatter (descobertas pelo Antigravity), agentes em `agents/briefing/` (achatados pela projecao AGY via `agentsFlat`), skills publicas com frontmatter completo (emitidas como `.codex/prompts/` no Codex). A projecao a cada provider e mecanica (auto-discovery do filesystem); os manifests carregam as contagens humano-visiveis (81/81/77). Reprojetado via `node scripts/project-dimmy.mjs --apply`. Fronteira de excecao (underscores semanticos de `_core/DESIGN_PORTAL/`) intacta — `_core/` e doutrina funcional, nunca renomeada (`_core/NAMESPACING_EXCEPTION_PROTOCOL.md`). Detalhes em `CHANGELOG.md` [1.41.0].

## [1.39.0] - 2026-07-10

**Descoberta de comandos alinhada ao global-plugins nos providers Codex e Antigravity.** A release espelha as correcoes v2.3.1 + v2.3.2 do global-plugins (fonte canonica), que resolvem a nao-descoberta de comandos em dois providers — precisamente o escopo estreito deste ledger.

- **Codex — superficie `prompts/` adotada.** O Codex varre `~/.codex/prompts/<name>.md` para o menu `/` (superficie SEPARADA de `skills/`). Diferenca de arquitetura vs global-plugins: o global tem pasta `commands/` canonica e usa o handler `commandsAsCommandsAndPrompts` (commands -> prompts). O dimmy-dev NAO tem `commands/` (toda invocacao e uma skill), entao o alinhamento equivalente e o handler `skillsAsSkillsAndPrompts` em `engine/providers/codex-home.js`: cada skill INVOCAVEL (pula `non_user_invocable`) emite tambem `.codex/prompts/<name>.md`. Sem isso, os comandos do dimmy-dev nunca apareciam no `/` do Codex.
- **Antigravity — `name:` explicito adotado (espelha global v2.3.2).** O AGY CLI exige `name:` por skill; sem ele surfaça como `<plugin>:SKILL`. `engine/frontmatter.js` passa a injetar `name: <nome-da-pasta>` quando falta (so antigravity, idempotente), com `defaultName` derivado em `engine/executor.js` (`skillNameFromSource`), igual ao global-plugins.
- **Antigravity — agentes FLAT (correcao de fonte no global-plugins).** O AGY CLI le apenas `agents/<name>.md` no nivel raiz do bundle e descarta agentes nested — os agentes do dimmy-dev sao nested (`agents/<fase>/<agente>.md`), entao o AGY carregava so 7 dos 76 (confirmado com `agy plugin validate`: 7 -> 76). A correcao foi aplicada PRIMEIRO na fonte canonica (`global-plugins`, o gerador dos plugins multi-provider — cuja propria doutrina `antigravity-harness.md` ja documentava agentes AGY como `agents/<name>.md` flat, mas cujo codigo `agents: defaultCopy` preservava o nested) e entao espelhada aqui: `engine/providers/antigravity-home.js` troca `defaultCopy` pelo handler `agentsFlat` (projeta `agents/<basename>.md`); `engine/builder.js` (`antigravity:plugin-json`) lista paths flat em `agents[]`. **So o Antigravity muda:** Codex re-expressa agentes como tabelas `[agents.<name>]`; OpenCode le a arvore nested nativamente (ambos verificados carregando os 76).

**Fronteira de excecao (mantida):** a investigacao de drift no global-plugins confirmou que a adicao do Antigravity NAO alterou o adapter do Codex — o Codex simplesmente nunca gerou `prompts/` ate a correcao; portanto o alinhamento e adicao de superficie, nunca reversao. Guard de regressao `projection-drift` (name Antigravity) adicionado ao `engine/compliance.js` como rede (o dimmy-dev nao tem testes). Underscores semanticos intactos (`_core/NAMESPACING_EXCEPTION_PROTOCOL.md`). Reprojetado via `node scripts/project-dimmy.mjs --apply`. Detalhes em `CHANGELOG.md` [1.39.0].

## [1.38.0] - 2026-07-10

**Sem mudanca de conformidade multi-provider ou namespacing.** A release adiciona o nucleo deterministico do `/brain-map rebuild` — o script stdlib `hooks/brain_rebuild.py` — replicando o padrao ja estabelecido `hooks/derive_dag.py` <-> agente `dag-derive`. O script e ferramenta de MANUTENCAO do grafo (rodado pelo agente `brain-map`), **nao** um hook de evento: entra no modulo `hooks-canonical` e projeta verbatim para os quatro providers pela maquinaria existente (identico a `derive_dag.py`; nao entra em `hooks.json` nem nos adapters de provider). A fronteira de excecao dos underscores semanticos permanece intacta; o schema do `.db`/projecoes fica em 1.3 (mudanca de gerador, nao de dados). Reprojetado via `node scripts/project-dimmy.mjs --apply`. Fora do escopo estreito deste ledger — detalhes em `CHANGELOG.md` [1.38.0].

## [1.37.0] - 2026-07-09

**Sem mudanca de conformidade multi-provider ou namespacing.** A release adiciona a capacidade transversal opt-in **Product Vision** (skill `/product-vision` + agente `product-vision-writer` + skill protocolar `product-vision-narrative`). Todos entram na projecao multi-provider pela maquinaria existente, identica aos quatro providers: a skill invocavel + o agente vao para as superficies padrao; a skill protocolar (`non_user_invocable`) e roteada para o bundle privado `_dimmy-dev/knowledge/` (Codex/Antigravity) e nao vira comando exposto — deteccao automatica pelo `project-dimmy.mjs` (regex `non_user_invocable`), sem registro manual. Nenhuma mudanca de substrato do Brain; modelo freeform sem schema dedicado; a fronteira de excecao dos underscores semanticos permanece intacta. Reprojetado via `node scripts/project-dimmy.mjs --apply`. Fora do escopo estreito deste ledger — detalhes em `CHANGELOG.md` [1.37.0].

## [1.36.0] - 2026-07-09

**Quarto provider — Antigravity (AGY CLI) — projetado a paridade; namespacing nativo por bundle.** A release adiciona o provider `antigravity-home`, alinhando o dimmy-dev ao provider Antigravity que o global-plugins (fonte canonica) ja ship. Adotado da doutrina upstream: o modelo de bundle namespaceado da AGY CLI (instala em `~/.gemini/antigravity-cli/plugins/<slug>/` — `plugin.json` obrigatorio + `skills/`/`agents/`/`hooks.json`), a reducao de frontmatter a `name`+`description` (mesma superficie do Codex), e a regra de **sem owner-prefix** (o Antigravity namespeia nativamente por diretorio de bundle, como o Claude namespeia por `/plugin:cmd` — diferente de OpenCode/Codex que compartilham um home e precisam de prefixo).

**Fronteira de excecao (divergencia deliberada do default upstream):** o engine do dimmy-dev e o frozen 0.8.1 (sem `payloadCopy`/`namespacePrivateFolders`/`privateBundleDir`), entao — ao contrario do global-plugins, que namespaceia no engine — o modulo `engine/providers/antigravity-home.js` e o shape SIMPLES (estilo `codex-home.js`) e o namespacing do bundle privado `_dimmy-dev/` (doutrina, schemas, knowledge, hooks, provenance) e materializado manualmente no driver `scripts/project-dimmy.mjs`, exatamente como ja e feito para `.codex/` e `.opencode/`. Os underscores semanticos do dimmy-dev (`_core`/`_graph`/`_strategic`/`_dag.md`) permanecem intactos (ver `_core/NAMESPACING_EXCEPTION_PROTOCOL.md`). O hook do Antigravity e best-effort (a superficie de command-hooks em bundle da AGY CLI e a menos documentada; degrada para latencia de freshness via staleness, nunca correcao). Reprojetado via `node scripts/project-dimmy.mjs --apply` (agora com tres targets: opencode, codex, antigravity). Detalhes fora do escopo estreito deste ledger em `CHANGELOG.md` [1.36.0].

## [1.35.1] - 2026-07-06

**Sem mudanca de conformidade multi-provider ou namespacing.** Patch de coerencia pos-auditoria: fix da ordem da Lente 32 na Onda 8 (reordenacao no `hooks/derive_dag.py` + regeneracao do DAG), sweep de linguagem "sincronia bidirecional" obsoleta → derivacao (30 axis-cross + 2 docs de `_core/`), e stragglers doc do v1.34.0 (GUIDE/brain-trend/brain-map). Tudo doutrina/tooling do plugin, projetado identico pela maquinaria existente. Reprojetado via `node scripts/project-dimmy.mjs --apply`. Fora do escopo estreito deste ledger — detalhes em `CHANGELOG.md` [1.35.1].

## [1.35.0] - 2026-07-06

**Novo agente + skill + contrato de doutrina — projetados aos 3 providers; sem mudanca de namespacing.** A release da derivacao total Portal → DAG adiciona o agente `dag-derive` (projetado como os demais agentes transversais), a skill `/derive-dag` (owner-prefixada nos providers como as demais: `dimmy-dev-derive-dag` no OpenCode/Codex), o contrato `_core/DAG_DERIVATION_CONTRACT.md` (sob `_core/`, ja no bundle privado `_dimmy-dev/_core/` por provider — underscore semantico existente, nao namespacing novo) e o gerador `hooks/derive_dag.py`. O gerador e **ferramenta de manutencao do plugin** (roda na fonte canonica para regenerar o DAG), NAO um hook de evento — nao entra em `hooks.json` nem nos adapters de hook de provider; e projetado como membro do modulo `hooks` (copia verbatim) para paridade, mas nao e disparado por evento. A fronteira de excecao dos underscores semanticos permanece intacta. Reprojetado via `node scripts/project-dimmy.mjs --apply`.

## [1.34.0] - 2026-07-06

**Novo hook `Stop` + novo schema — projetados aos 3 providers.** A release adiciona o hook `Stop` (`hooks/brain_drift_check_hook.py`, check read-only de drift do grafo) e o `schemas/_graph/sqlite-schema.md` (fonte canonica do `brain.db`). Ambos entram na projecao multi-provider: o hook via o adapter de hook de cada provider (Claude `hooks.json`, OpenCode `plugin/dimmy-dev.ts`, Codex `hooks/codex_hook_adapter.py`); o schema como copia verbatim (targets `[claude, opencode, codex]`). Sem mudanca de namespacing. A fronteira de excecao dos underscores semanticos permanece intacta (`_graph/brain.db` e substrato de projeto, nao do plugin). Reprojetado via `node scripts/project-dimmy.mjs --apply`.

## [1.33.0] - 2026-07-06

**Sem mudanca de conformidade multi-provider ou namespacing.**

- A lente condicional LangChain+LangGraph no Harness (nova skill protocolar `langchain-langgraph-practices`, gate de stack-lens no `/harness`, overlay paralelo em `core/harness/`, camada de refinamento de modelagem `stack-refinements/langchain-langgraph/lens-21-harness/`) e **feature/doutrina do proprio plugin** — projetada identica em Claude/OpenCode/Codex pela maquinaria existente (skill nova segue a mesma projecao das demais skills protocolares `non_user_invocable`; nao introduz superficie nao-padrao nem underscore de namespacing).
- **Fronteira de excecao inalterada.** O tree `_core/MODELING_PORTAL/stack-refinements/` fica sob `_core/` (ja no bundle privado `_dimmy-dev/_core/` por provider) — underscore semantico existente, nao namespacing novo. Nenhum ajuste em `project-dimmy.mjs` alem da reprojecao rotineira.
- Fora do escopo estreito deste ledger — detalhes em `CHANGELOG.md` [1.33.0].

## [1.32.0] - 2026-07-03

**Conformidade multi-provider de frontmatter: `model:` removido da FONTE dos 74 agentes.**

- **Alinhamento fonte<->engine (aditivo, byte-estavel).** A engine (`engine/frontmatter.js`) ja dropava `model:` em TODOS os targets (Claude/OpenCode/Codex — model e escolha de CLI/runtime, nunca preset) e `engine/compliance.js` ja emitia `error` para qualquer `model:` que vazasse a uma projecao. Faltava a fonte estar consistente: os 74 agentes ainda carregavam `model:` (66 `opus` + 7 `sonnet`). Agora a fonte nao carrega mais — o drop na projecao passa a ser defense-in-depth puro contra um `model:` autoral desgarrado. `manifests/frontmatter-transforms.json#source_schema_note` e a entrada `model` atualizados para refletir a fonte model-free.
- **Sem breaking change.** Claude com fonte sem `model:` percorre o caminho no-op de `adapt()` (byte-estavel); OpenCode/Codex ja omitiam. Projetos materializados nao afetados.

> As demais mudancas da v1.32.0 (capacidade Council; enriquecimento aditivo de `harness-9-dimensions` / `harness-integration-planes` / Portal da Lente 21 com Camadas Transversais + COT-first) sao **feature/doutrina do proprio plugin**, fora do escopo estreito deste ledger — ver `CHANGELOG.md` [1.32.0].

## [1.31.0] - 2026-06-22

**Alinhamento a convencoes recentes do global-plugins (1.1.0 / 2.0.0), seguro e aditivo — sem degradar funcionalidade.**

Adotado (aditivo, sem tocar paths funcionais):
- **Provenance stamp (global-plugins 2.0.0).** `scripts/project-dimmy.mjs` passa a emitir `install-state.json` no bundle privado de cada provider (`.opencode/_dimmy-dev/install-state.json`, `.codex/_dimmy-dev/install-state.json`) com `schemaVersion` (versao do install — chave de gating de migracao) e `generatedWith` (`dimmy-dev@<versao>` — release que autorou o install). Habilita rastreabilidade e futura migracao version-gated. Lido de `VERSION`.
- **Arquivo `VERSION` (governanca de child global-plugins).** Espelha `.claude-plugin/plugin.json#version`. Fonte do `schemaVersion` do provenance stamp.
- **Este `EVOLUTION.md` (governanca de child global-plugins).** Ledger de evolucao que todo child global-plugins carrega.

Fronteira de excecao formalizada (`_core/NAMESPACING_EXCEPTION_PROTOCOL.md`):
- **Underscores semanticos do dimmy-dev (`_core/`, `_graph/`, `_strategic/`, `_dag.md`, `_definitions/`, `_review.md`, `_mode.md`) NAO sao migrados.** Sao doutrina funcional referenciada por agentes por path literal e materializada no Brain do usuario — a convencao "clean bundle-member names" 2.0.0 nem os tocaria (`classifyTopLevelDir` so reposiciona, nunca renomeia; `_core` ja esta correto em `_dimmy-dev/_core/`).
- **Destino do bundle CORRIGIDO para `knowledge/` limpo; relocacao da FONTE canonical fica DIFERIDA.** A doutrina nao-invocavel agora projeta para `_dimmy-dev/knowledge/` (nome limpo, raiz do bundle, como o global-plugins 2.0.0) — antes ia para `_dimmy-dev/skills/_knowledge/` (errado: `skills/` dentro do bundle + underscore aninhado). A FONTE canonical permanece em `skills/<nome>/` ate o dimmy-dev migrar para engine >=2.0.0 com reescritor G5 (o Claude whole-repo le de `skills/`).

### Verificacao upstream (global-plugins 2.0.0)

- O global-plugins **2.0.0 NAO** projeta uma pasta `knowledge`/`skills_knowledge` em plugin filho que nao a tem. Sua projecao e **source-scan-based** (`namespacePrivateFolders` so itera pastas que existem na fonte; `generate` so semeia `nonStandardFolders[]` se o plano declarou; `adapt` re-homeia so o que a fonte ja tem; o template `templates/child/` nao traz `knowledge/`). O `skills/_knowledge` que existia no dimmy-dev foi auto-introduzido pelo `project-dimmy.mjs` a mao (engine 0.8.1 frozen que hardcoda `_knowledge` no canal de skills) — NAO e defeito do global-plugins 2.0.0. **Etapa futura:** ao evoluir o proprio global-plugins, verificar/blindar a regra "so move para o bundle o que existe e nao e superficie padrao" contra regressao (ver memoria do projeto).

Escopo: `provider_install` / `affects_materialized_projects: false`. Claude Code nao afetado. Migracao: `migrations/v1.30.2-to-v1.31.0.md` (auto-aplicavel, idempotente, com rollback).

### Fechamento de furos doutrinarios (follow-up plugin-side, mesma v1.31.0)

- **`_core/BUMP_PROTOCOL.md` — checklist canonico e exaustivo de bump-targets (A-E).** Fonte unica do que todo bump atualiza (fontes de versao incl. `VERSION`/`providers/codex/plugin.json`, superficies visuais incl. a chip do hero, docs incl. `GUIDE.md`, migracao, reprojecao). Motivado por bumps que esqueciam superficies (a hero ficou `v1.30.1`, o codex plugin.json `1.30.0`, o `GUIDE.md` `v1.29.1`). Esta evolucao deve ser **herdada pelos plugins filhos do global-plugins** — ver memoria do projeto para a etapa de evoluir o GP.
- **Principio do Output Unico — AGENTS.md** canonizado no `_core/SUBSTRATE_FILENAME_PROTOCOL.md` (§2.5 + INV-2 endurecido + INV-3 rotina unica + INV-6 marker). Fechado o write-hole ativo do `brain-map` Step 15 (escrevia CLAUDE.md fisico no Brain do usuario) e saneados ~55 residuos de wording em `_core/`/skills/agentes/schemas; 2 guards novos no `/plugin-coherence-check` (`substrate_filename_violation` + `substrate_filename_doc_drift`, modo `--substrate-filename`). Funcionalidade de geracao por-subpasta intacta (geradores ja escreviam AGENTS.md + symlink).
