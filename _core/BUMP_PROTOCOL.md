# BUMP_PROTOCOL — Checklist canonico de bump de versao do plugin (v1.31.0+)

**Versao:** 1.0.0 (introduzido em dimmy-dev v1.31.0)
**Natureza:** Protocolo canonico do `_core/`. Catalogo UNICO e exaustivo dos bump-targets do plugin — todos os lugares (fontes de versao, superficies visuais, docs narrativas, cadeia de migracao, reprojecao) que TODO bump de versao deve atualizar na mesma release. Fonte unica: `secao-10-versionamento.md` e `AGENTS.md` §Versionamento apenas APONTAM para este arquivo (sem duplicar a lista).

> **Consumido por:** `self-improve` (etapa de versionamento), `plugin-coherence-check` (Categoria R `--version-marker-audit`), `scripts/render-hero.mjs` (chip do hero), `scripts/project-dimmy.mjs` (provenance stamp), e todo agente/operador que faz release. Propagado em `PLUGIN_BRIEFING.md` (parte 05) e referenciado por `_core/ARCHITECTURAL_PLAYBOOK/secoes/secao-10-versionamento.md` (§10).

---

## 1. Motivacao

Ate v1.30.x a doutrina de versionamento listava apenas 4 bump-targets (`plugin.json`, `CLAUDE.md`, `ARCHITECTURAL_PLAYBOOK.md`, `README.md`). Bumps reais esqueciam superficies fora dessa lista — o bump v1.31.0 saiu com a **hero pill** defasada (`v1.30.1`), o `providers/codex/plugin.json` em `1.30.0` e o `GUIDE.md` em `v1.29.1` (drift de 2 releases). Este protocolo cataloga **exaustivamente** o que um bump deve tocar, para que nenhuma superficie fique dissonante. Drift entre bump-targets e anti-padrao `version_marker_drift`, detectado por `/plugin-coherence-check --version-marker-audit`.

## 2. Bump-targets (catalogo exaustivo A-E)

### A. Fontes de versao (string `X.Y.Z` literal — bumpar em TODA release)

| # | Arquivo / campo | Formato | Nota |
|---|-----------------|---------|------|
| A1 | `.claude-plugin/plugin.json#version` | bare `1.31.0` | **FONTE CANONICA PRIMARIA.** `render-hero.mjs` le daqui. |
| A2 | `VERSION` (arquivo de uma linha) | bare `1.31.0\n` (sem `v`) | Espelha A1. **Fonte do `schemaVersion` do provenance stamp** (`project-dimmy.mjs` Post-step E) — bumpar ANTES da reprojecao (E15). |
| A3 | `providers/codex/plugin.json#version` | bare | Metadata do bundle Codex (`.codex/_dimmy-dev/plugin.json` e a projecao gitignored). |
| A4 | `_core/ARCHITECTURAL_PLAYBOOK.md` linha `**Plugin atual:** X.Y.Z` | bare | NB: o `**Versao:**` do proprio doc-Playbook e INDEPENDENTE — **NAO** bumpar junto. |
| A5 | `AGENTS.md` linha `**Versao:** X.Y.Z` | bare | `CLAUDE.md` e symlink relativo -> `AGENTS.md` e propaga sozinho. **NUNCA** editar `CLAUDE.md` separadamente. |
| A6 | `.claude-plugin/marketplace.json#plugins[0].version` | bare | **(v1.51.0+)** Versao voltada ao marketplace. `engine/semver.js#checkSync` JA compara este campo — esquece-lo faz compliance falhar. Historicamente defasado (ficou preso em `1.35.1` por 15 releases ate v1.51.0). O `#version` top-level do `plugin.json` (A1) NAO tem `plugins[]`; este campo vive so no marketplace.json. |

### B. Superficies visuais (refletem a versao para o usuario)

| # | Arquivo | Formato | Nota |
|---|---------|---------|------|
| B6 | `README.md` badge `versão-X.Y.Z-green` | embedded no slug | Unico marker de versao do README. Locale READMEs em `docs/` sao condicionais e NAO existem hoje. |
| B7 | `assets/hero.svg` chip `vX.Y.Z · <Mes> 2026` + `assets/hero.png` regenerado | `v`-prefixed | **NUNCA editar a mao.** Rodar `node scripts/render-hero.mjs` (le A1, sincroniza a chip preservando o sufixo `· <Mes> 2026`, regenera o PNG sem dependencias). Auditar com `node scripts/render-hero.mjs --check`. |

### C. Documentacao narrativa (conteudo da release)

| # | Arquivo | Nota |
|---|---------|------|
| C8 | `CHANGELOG.md` | Nova entrada `## [X.Y.Z] - <data>` (obrigatorio; versao concreta + data, NUNCA `[Unreleased]`). |
| C9 | `EVOLUTION.md` | Entrada `## [X.Y.Z]` no ledger append-only (evolucoes de namespacing/conformidade multi-provider). **AUDITADO desde a v1.110.0** pelo finding `evolution_ledger_gap` (Categoria R do `/plugin-coherence-check`): quando `SCHEMA_VERSION` de `hooks/brain_rebuild.py` muda em relacao a release anterior, a entrada e **obrigatoria**. Ate a v1.109.0 C9 era o unico alvo do grupo C com gatilho **condicional e sem verificador nenhum**, e nas duas unicas releases em que se aplicava (v1.95.0 e v1.98.0) foi esquecido — **0 de 2**. A isencao de C9 na varredura de *marcadores de versao* (§4) e legitima e foi lida como isencao de auditoria; sao coisas diferentes. |
| C10 | `GUIDE.md` linha `**Versao do plugin:** vX.Y.Z` | `v`-prefixed. Marker de versao vigente do guia. |
| C11 | `_core/ARCHITECTURAL_PLAYBOOK/secoes/secao-10-versionamento.md` | Entrada no "Catalogo de releases recentes". |
| C12 | `_core/PLUGIN_BRIEFING/release-narrative/{faixa-mais-recente}.md` | Clausula narrativa da release (regra de propagacao `_core/` <-> `PLUGIN_BRIEFING`). **v1.91.0+: o alvo mudou** — o apendice e append-only e saiu do `parts/05`, que chegou a 307 kB (6x o teto do P19) com 213 kB so de narrativa. Escrever na faixa **mais recente**; quando ela passar de **70%** do teto, abrir a proxima (`NN+1-vX-a-vY.md`) e acrescentar a linha na tabela do `parts/05`. As faixas **NAO** sao partes do conjunto coeso — `total_parts` continua 5. |
| C13 | `README.md` / `GUIDE.md` body | Atualizar quando componentes/estrutura/fluxos afetados. |

### D. Cadeia de migracao (quando a release afeta instalacao ou projetos materializados)

| # | Arquivo | Nota |
|---|---------|------|
| D14 | `migrations/vX-to-vY.md` + linha na tabela de `migrations/README.md` (`total_migrations` + `last_updated`) | Releases plugin-internas geram entrada `chain_continuity_bump` (bump-only) para preservar a cadeia continua. |

### E. Reprojecao (quando ha mudanca plugin-side de projecao)

| # | Acao | Nota |
|---|------|------|
| E15 | `node scripts/project-dimmy.mjs --apply` | Regenera `.opencode/`/`.codex/` (provenance stamp pega o `VERSION` novo A2; bundle Codex pega o `providers/codex/plugin.json` novo A3). Dotfolders sao gitignored, mas reprojetar confirma que a versao propaga ao install. **Default e dry-run; `--apply` e obrigatorio para escrever.** |

## 3. Formato heterogeneo dos markers

- **bare `X.Y.Z`** (sem `v`): A1, A2, A3, A4, A5, A6, e o slug do badge B6.
- **`v`-prefixed (`vX.Y.Z`)**: chip do hero B7, header do GUIDE C10.

Confundir os formatos quebra a auditoria — respeitar o formato por marker.

## 4. Markers HISTORICOS (nunca bumpar)

Nao sao bump-targets — descrevem o passado e ficam congelados:
- Mencoes narrativas tipo `(vX.Y.Z+)`, "introduzido em vX.Y.Z", "a partir de vX.Y.Z".
- Entradas antigas do CHANGELOG `## [X.Y.Z]` e do catalogo de releases da §10.
- Versoes citadas em entradas de `migrations/` ja registradas.

## 5. Ordem de execucao

1. **A1 + A2 primeiro** (`plugin.json` + `VERSION`) — `VERSION` gateia o provenance stamp; render-hero le `plugin.json`.
2. **A3, A4, A5, B6, C** (demais fontes + docs narrativas).
3. **B7** — rodar `node scripts/render-hero.mjs` (sincroniza chip + regenera PNG).
4. **D14** — migracao + indice.
5. **E15 por ULTIMO** — `node scripts/project-dimmy.mjs --apply` (pega A2/A3 ja bumpados).

## 6. Auditoria

- `/plugin-coherence-check --version-marker-audit` (Categoria R) cruza os bump-targets A (incl. A6 marketplace.json v1.51.0+) + B + C10 e reporta `plugin_version_marker_drift` (sub-categorias por marker, incl. `version_drift_marketplace_json`) quando divergem de `plugin.json#version`.
- `node scripts/render-hero.mjs --check` audita especificamente o drift da chip do hero (B7), exit != 0 se defasada.
- `/plugin-coherence-check --migration-index-audit` valida a cadeia (D14).

### Hooks executaveis — obrigatorios no fecho de toda release (v1.146.0+)

As auditorias de skill acima rodam quando o operador lembra de invocar `/plugin-coherence-check`. Os comandos abaixo sao **executaveis** — o fecho de release nao esta completo sem TODOS (a contagem e o proprio bloco; esta frase ja disse "os dois" sobre um bloco de quatro, que e um `synthesis_count_drift` dentro da secao que existe para auditar o fecho — v1.159.0):

```bash
python3 hooks/brain_rebuild.py --self-test      # o motor inteiro (grupos (a)..(bw)) — fora do §6 ate v1.158.0
python3 hooks/check_bump_targets.py             # alvos de CONTEUDO + mapa de cobertura BIDIRECIONAL + sonda E15
python3 hooks/check_promised_definitions.py     # promessas de `_core/` E `schemas/` (universo estendido v1.159.0)
python3 hooks/check_canonical_consumption.py    # a matriz de consumo canonico: 4 planos (v1.158.0)
python3 hooks/derive_dag.py check               # a PRIMEIRA projecao derivada (v1.35.0) — fora do §6 ate v1.158.0
python3 hooks/derive_lens_matrix.py --check     # a matriz == generate(schemas) + reciprocidade
python3 hooks/derive_lens_territory.py --check  # o mapa == generate(schemas) + 3 invariantes
node scripts/render-hero.mjs --check            # B7 — estava fora do bloco obrigatorio, na posicao exata que esta secao descreve como o defeito que cura
```

> **As fronteiras DECLARADAS deste bloco (v1.159.0).** (1) **C13** (corpo de README/GUIDE) e
> julgamento editorial e **nao e mecanizavel** — um detector de prosa desta classe ja mediu 87% de
> falso positivo (`DETECTOR_COMPARISON_INVARIANT`); a exclusao fica escrita para nao ser lida como
> esquecimento. (2) **E15** ganhou sonda dentro do `check_bump_targets`: quando os dotfolders
> projetados existem, o provenance stamp e comparado ao `VERSION`; ausentes (gitignored, checkout
> limpo), a sonda **pula declarando** — nunca verde por presuncao. (3) As Categorias **AG
> (`--orphan-fields`) e Y (`--orphan-enums`) permanecem skill-only**: nao existe recorte estrutural
> honesto para "campo lido por alguem" sem minerar prosa de agente, e o proxy de FINDINGS (o censo
> estendido) entrega a maior parte do valor — a fronteira esta escrita aqui exatamente para que o
> que o hook NAO cobre seja fato declarado, nao descoberta futura.

> **As duas ultimas entraram na v1.152.0, e a segunda delas e a razao da primeira.** As projecoes read-only do plugin sao **derivadas**, e um artefato derivado que ninguem regenera no fecho de release fica atras da fonte em silencio — nao ha erro, nao ha aviso, so um arquivo que descreve um estado anterior. O `derive_lens_matrix --check` existia desde a **v1.132.0** e vivia so como instrucao da skill `/derive-dag matrix`: *rodava quando o operador lembrava*. Ao acrescentar o terceiro derivador foi impossivel nao ver que o segundo estava na mesma posicao em que o `check_bump_targets.py` esteve por tres releases. Os dois entram juntos.

> **Por que esta secao existe, e por que ela nomeia um hook que ja existia.** O `check_bump_targets.py` foi criado na **v1.143.0** — precisamente para detectar a divida de bump-target que o autor tinha acumulado — e **nunca foi ligado a nada**. Ele aparecia no `CHANGELOG.md`, no `EVOLUTION.md` e na migracao, e nao nesta secao. *Construi o detector da minha propria divida e nao o pus no caminho onde ele rodaria* — que e a mesma classe que ele existe para pegar, um degrau acima.
>
> O `check_promised_definitions.py` (v1.146.0) fecha a classe irma: **83 findings nomeados em `_core/`**, cruzados contra os schemas que os definem e os agentes, skills e hooks que os emitem. Contraprova historica: rodado contra a v1.143.0 acusa **sete**, contra a v1.142.0 acusa **dois**, e contra a versao corrente sai **calado**.
>
> Os dois carregam `--self-test` proprio. **A instrucao de skill continua valendo** — o hook e a forma executavel, nao a substituta: a Categoria X do `/plugin-coherence-check` continua sendo a rota semantica, que le contexto e julga; o hook e a rota mecanica, que nao esquece.

## 7. Watch-list (futuros bump-targets)

- `providers/opencode/opencode.json` hoje **nao** carrega campo `version` — NAO e bump-target. Se ganhar um, vira target do grupo A.
- Qualquer novo manifesto JSON com chave `version` entra no grupo A.

## 8. Referencias

- Doutrina de versionamento + catalogo de releases: `_core/ARCHITECTURAL_PLAYBOOK/secoes/secao-10-versionamento.md` (§10).
- Provenance stamp: `scripts/project-dimmy.mjs` Post-step E + `migrations/v1.30.2-to-v1.31.0.md`.
- Render do hero: `scripts/render-hero.mjs`.
- Auditoria: `skills/plugin-coherence-check/SKILL.md` Categoria R.
- Esta lista substitui a antiga "Bump aplicado em: plugin.json/CLAUDE.md/PLAYBOOK/README" (incompleta).
