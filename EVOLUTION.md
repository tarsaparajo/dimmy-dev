# Evolution Ledger — dimmy-dev

Ledger append-only de evolucoes do plugin alinhadas a convencoes do global-plugins (a fonte canonica de "como um plugin multi-provider deve evoluir"). Cada entrada registra a versao, a data, o que foi alinhado/adotado da doutrina upstream, e a fronteira de excecao quando o dimmy-dev diverge deliberadamente do default upstream.

Complementa o `CHANGELOG.md` (que registra TODA mudanca, em formato Keep a Changelog). Este ledger e estreito: so o que toca **conformidade multi-provider e namespacing** vs global-plugins.

> Convencao herdada do global-plugins: edits fluem da fonte canonica; o delta e re-projetado a cada provider com paridade, bump SemVer, CHANGELOG e este ledger. Ver `_core/NAMESPACING_EXCEPTION_PROTOCOL.md`.

---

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
