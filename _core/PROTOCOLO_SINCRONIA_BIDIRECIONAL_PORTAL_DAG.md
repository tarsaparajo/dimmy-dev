---
type: canonical_protocol
substrate_status: monolith
protocol_id: PROTOCOLO_SINCRONIA_BIDIRECIONAL_PORTAL_DAG
introduced_in: "1.13.0"
last_updated_at: "2026-07-06"
consumers:
  - agents/modeling/decision-axes-gate.md
  - 32 agentes de lente (agents/modeling/wave-*/lens-*.md)
  - agents/transversal/self-improve.md
  - agents/transversal/dag-derive.md
  - skills/plugin-coherence-check/SKILL.md
---

# Protocolo Canonico de Derivacao Portal → DAG

> **v1.35.0 — de sincronia bidirecional para derivacao unidirecional.** Ate v1.34.0 este protocolo governava um **espelhamento bidirecional manual** entre o Portal e o DAG — mecanismo que, por depender de disciplina humana, garantia drift ao longo das versoes (a 5a superficie de desync do plugin). A partir de v1.35.0 o DAG e um **artefato 100% DERIVADO** do Portal (principio "no reverse writes", o mesmo que v1.34.0 aplicou ao grafo SQLite). Nao ha mais duas copias para divergir. O `protocol_id` e o path deste arquivo sao preservados (refs estaveis); o conteudo abaixo foi reescrito para o modelo de derivacao. As secoes historicas de sincronia bidirecional ficam preservadas no `## Historico` para referencia.

## Visao

O **MODELING_PORTAL** (`_core/MODELING_PORTAL/core/lens-NN-{slug}/`) e a **FONTE DA VERDADE UNICA** sobre os eixos de decisao das **32 lentes** do plugin. O **DAG canonico** (`_core/DECISION_AXES_BY_LENS.md`) e uma **PROJECAO DERIVADA** dele — gerado por `/derive-dag` (agente `dag-derive`, `hooks/derive_dag.py`), nunca editado a mao. Contrato de derivacao: `_core/DAG_DERIVATION_CONTRACT.md`.

**Por que uma fonte e uma projecao.** O Portal carrega a narrativa rica (termos taxonomicos canonicos, filosofia, heuristicas, arquetipos, regras invalidas, anti-padroes, bibliografia) — cada lente tem dois artefatos (`taxonomy.md` + `axis-cross.md`). Os **eixos + opcoes + notas** vivem nas tabelas `## Eixos ...` do `axis-cross.md`. O DAG e o sumario plano navegavel por lente que o `decision-axes-gate` le antes de cada onda — e ele e GERADO das tabelas do Portal, achatando-as por lente na ordem das ondas (`_core/MODELING_AND_STACK_PIPELINE.md`) e embrulhando com o frame de `_core/DAG_DERIVATION_CONTRACT.md`.

**Por que derivacao (e nao mais sincronia).** Sincronia bidirecional manual garante drift: novos eixos surgem em um lado sem espelho no outro, opcoes mudam de redacao, vocabulario diverge. A solucao estrutural e nao ter dois lados: o DAG e funcao do Portal (`DAG = generate(Portal)`), computado por um passo deterministico. Editar um eixo/opcao/nota acontece SO no `axis-cross.md` da lente; depois roda-se `/derive-dag rebuild`. Impossivel divergir de si mesmo.

## Modelo de derivacao (v1.35.0+)

### O que deriva e o que nao deriva

| Conteudo | Onde vive no Portal (axis-cross.md) | Vai para o DAG? | Como |
|----------|-------------------------------------|-----------------|------|
| **Eixos + opcoes** | Tabelas `## Eixos ...` cujo header 1a-coluna e `Eixo` (cross-reference + "Eixos novos v1.13.0+" + variantes por lente + H3 sub-tabelas) | **SIM (derivado)** | Cada linha `\| **Nome** \| opts \|` vira bullet `- **Nome:** opts.` sob `### Lente NN`, agrupada por onda |
| **Nota por-eixo** | Coluna opcional `Nota` na tabela de eixos | **SIM (derivado)** | Sufixo ` — {nota}` apos as opcoes no bullet |
| **Arquetipos canonicos** | Secao "Arquetipos canonicos" no axis-cross | Nao | Existem so no Portal (DAG e plano) |
| **Regras invalidas R1-RN** | Secao "Regras de combinacao invalida" | Nao | Existem so no Portal |
| **Termos taxonomicos** | taxonomy.md | Indiretamente | Aparecem como opcoes nas tabelas de eixos do axis-cross, que sao a fonte derivada |
| **Frame / chrome do DAG** (preambulo, nomes/ordem de onda, gates, blockquotes, trailers) | Nao vive no Portal | — | Vem do frame template de `_core/DAG_DERIVATION_CONTRACT.md` (doutrina estavel do documento) |

### Workflow canonico UNICO (Portal → DAG, sempre)

1. Operador identifica eixo novo, opcao nova ou nota nova (durante modelagem de projeto OU self-improve do plugin).
2. Materializa a mudanca **SO no Portal**:
   - Eixo/opcao/nota novo: adicionar/editar a linha na tabela de eixos apropriada do `_core/MODELING_PORTAL/core/lens-NN-{slug}/axis-cross.md` (cross-reference, "Eixos novos v1.13.0+", ou coluna `Nota`).
   - Termo/ferramenta/bibliografia/arquetipo/regra: `taxonomy.md` ou secoes narrativas do `axis-cross.md` conforme o caso.
3. Bump `portal_version` + `last_updated_at` no frontmatter do `axis-cross.md` afetado; atualizar `Historico` da lente.
4. **Rodar `/derive-dag rebuild`** (agente `dag-derive`). O DAG e regenerado do Portal. Human-gate no `dag_corrected_from_portal` se houver correcao de conteudo.
5. **NUNCA editar `_core/DECISION_AXES_BY_LENS.md` a mao.** Nao ha mais "espelhar no DAG" — o DAG e derivado.

> **O antigo "workflow inverso" (DAG → Portal, hotfix direto no DAG com sufixo `[PORTAL_SYNC_PENDING]`) esta ABOLIDO em v1.35.0.** Editar o DAG a mao e anti-padrao. Todo hotfix acontece no `axis-cross.md` da lente + `rebuild`. O sufixo `[PORTAL_SYNC_PENDING]` nao e mais usado.

### Regras invariantes (v1.35.0+)

1. **Uma fonte, uma projecao.** O Portal e a fonte; o DAG e `generate(Portal)`. Impossivel divergir.
2. **DAG nunca editado a mao.** Escrito apenas pelo gerador (`hooks/derive_dag.py` via `/derive-dag`).
3. **Opcoes verbatim.** A col1 da tabela do Portal e copiada para o bullet do DAG sem strip (bare-`/` preservado; sem bold em opcao individual — ver contrato R4).
4. **Marcador `(v1.13.0+)` / `(vX.Y.Z+)` dentro do nome do eixo** — copiado verbatim da col0 do Portal.
5. **Idempotencia.** `rebuild` 2x sobre Portal inalterado = DAG byte-identico.
6. **Ordem = ondas + document-order.** Lentes agrupam por `wave:` e ordenam por `_core/MODELING_AND_STACK_PIPELINE.md`; eixos dentro da lente seguem a ordem de documento do `axis-cross.md`.

Regras detalhadas de parse/emit/frame: `_core/DAG_DERIVATION_CONTRACT.md`.

## Auditoria e drift detection

### Categoria de finding canonica (v1.35.0 — de deteccao de drift para verificacao de derivacao)

```yaml
finding_type: dag_not_derived
severity: high
detected_by: plugin-coherence-check categoria O (--structural ou --full)
verificacao: DECISION_AXES_BY_LENS.md == generate(Portal)  # via `python3 hooks/derive_dag.py check`
```

**Implementacao real (v1.35.0+):**

- A categoria O agora e uma **verificacao unica de igualdade**: roda `hooks/derive_dag.py check` e afirma que o DAG committed e identico a `generate(Portal)`. Um unico finding `dag_not_derived` (`high`, bloqueia bump) quando o DAG committed nao e a derivacao atual do Portal. As antigas sub-categorias de drift bidirecional (`portal_only_axis`, `dag_only_axis`, `name_mismatch`, `options_mismatch`, `missing_v113_marker`, `portal_sync_pending`, `version_drift`) foram **retiradas** — nao existem mais duas copias mantidas a mao para divergir.
- **wave-reviewer e spec-reviewer NAO duplicam** esta categoria — derivacao Portal→DAG e responsabilidade do coherence-check do plugin (estrutural), nao dos reviewers de projeto.
- **Sem override TTL** — `dag_not_derived` se resolve rodando `/derive-dag rebuild`, nao adiando.

### Auditoria (verificacao de derivacao)

```bash
# Afirma que o DAG committed e a derivacao atual do Portal (exit 0 = OK, exit 2 = dag_not_derived)
python3 hooks/derive_dag.py check
```

### Politicas de resolucao

1. **`dag_not_derived` detectado** → rodar `/derive-dag rebuild` (human-gate no `dag_corrected_from_portal` se houver correcao de conteudo do Portal).
2. **Nunca editar o DAG a mao para "resolver"** — a resolucao e sempre regenerar do Portal.

## Sub-protocolo: extensao do Portal com nova lente

Se o plugin ganhar uma lente nova (33a):

1. Adicionar `_core/MODELING_PORTAL/core/lens-NN-{slug}/{taxonomy,axis-cross}.md` com o frontmatter correto (`lens_number`, `lens_slug`, `lens_name`, `wave`).
2. Adicionar a lente ao frame de `_core/DAG_DERIVATION_CONTRACT.md` (mapa `LENS_HDR`/nome curto de header + ordem na onda em `_core/MODELING_AND_STACK_PIPELINE.md`). **Nao** editar o DAG a mao — `/derive-dag rebuild` o regenera.
3. Adicionar agente `agents/modeling/wave-{N}/lens-NN-{slug}.md`.
4. Adicionar schema `schemas/modeling/per-lens/lens-NN-schema.md`.
5. Atualizar as referencias de contagem de lentes (32→33) em PLUGIN_BRIEFING, README, GUIDE, AGENTS.md, secoes do ARCHITECTURAL_PLAYBOOK.
6. `/derive-dag rebuild` para materializar a lente nova no DAG.
7. Bump versao do plugin (MINOR ou MAJOR conforme impacto).
8. Materializar migration `migrations/v{atual}-to-v{novo}.md`

## Sub-protocolo: refinamento per-plataforma (modo agentico v1.13.0+)

Quando agentes de lente geram deltas per-plataforma em `{slug}-brain/modeling/wave-N/lens-NN-{slug}/platforms/{plataforma}/{taxonomy,axis-cross}.md`:

- Os deltas **nao alteram** o Portal nem o DAG do plugin
- Eles **complementam localmente no projeto** o vocabulario canonico universal
- Densidade-alvo: **15-20kB** por delta (enxutos e densos)
- Heranca canonica explicita no frontmatter: `inherits_from: "core/lens-NN-{slug}/{taxonomy,axis-cross}.md"`
- Se um delta per-plataforma identificar **padrao recorrente que deveria virar canonico universal**, o operador propoe atraves de self-improve a promocao do conteudo para o core do Portal (sincronizado com DAG por este protocolo)

## Workflow do agente self-improve sob este protocolo

`agents/transversal/self-improve.md` segue este protocolo quando propoe mudancas em modelagem de lente:

1. Identifica mudanca proposta (termo, eixo, opcao, nota, arquetipo, regra)
2. Aplica a mudanca **SO no Portal** (`axis-cross.md` da lente + `taxonomy.md` se for termo)
3. Atualiza `Historico` em axis-cross e bump `portal_version`
4. **Roda `/derive-dag rebuild`** para regenerar o DAG do Portal (human-gate no `dag_corrected_from_portal`)
5. Roda `plugin-coherence-check` categoria O para validar `dag_not_derived == 0`

## Workflow do operador durante modelagem de projeto

Durante modelagem de um projeto especifico, operador pode identificar gap:

1. Modelagem revela que opcao `X` deveria existir no eixo `Y` da lente `NN`
2. Operador edita o `axis-cross.md` da lente `NN` (adiciona a opcao na tabela de eixos) — **nunca o DAG a mao**
3. Bump `portal_version` e `last_updated_at` no `axis-cross.md`
4. Roda `/derive-dag rebuild` — o DAG e regenerado com a opcao nova
5. Modelagem do projeto prossegue com o DAG atualizado

## Tooling (v1.35.0+)

- **Agente `dag-derive`** (`agents/transversal/dag-derive.md`) + **skill `/derive-dag`** — deriva o DAG do Portal (modos `rebuild`/`check`). Gerador: `hooks/derive_dag.py` (stdlib, zero-dep). Este e o tooling que a nota "Tooling futuro" antecipava — agora realizado como derivacao total.

## Conexoes com outros protocolos

- **`_core/DAG_DERIVATION_CONTRACT.md`:** o contrato canonico da derivacao (regras de parse/emit/frame). Este protocolo aponta para ele para a mecanica.
- **`schemas/_graph/sqlite-schema.md`:** o precedente "no reverse writes" (v1.34.0, grafo SQLite) — mesma doutrina aplicada aqui a doutrina de modelagem.
- **`_core/COHESIVE_FRAGMENTATION_PROTOCOL.md` (P19):** protocolo geral de fragmentacao de substratos do Brain.
- **`_core/MODELING_FRAMEWORK/DEPRECATED.md`:** declara o framework legado como deprecated e aponta para o MODELING_PORTAL + este protocolo como o caminho canonico de evolucao da modelagem
- **`_core/MODELING_PORTAL/README.md`:** descreve a arquitetura do Portal e referencia este protocolo
- **`schemas/plugin/migration-impact-schema.md`:** migracoes que afetam modelagem citam este protocolo no campo `migration_protocol`

## Historico

| Versao | Data | Mudancas |
|--------|------|----------|
| 1.0.0 | 2026-05-28 | Protocolo introduzido em v1.13.0 do plugin. Formaliza sincronia bidirecional MODELING_PORTAL ↔ DECISION_AXES_BY_LENS. Define workflow Portal → DAG (default) + DAG → Portal (hotfix). Categorias de finding `portal_dag_sync_drift`. Regras invariantes (nomes identicos, opcoes identicas, marcador v1.13.0+, bump sincronizado). Sub-protocolos para extensao com nova lente e refinamento per-plataforma agentico. |
| 2.0.0 | 2026-05-29 | **v1.16.0:** Divida tecnica de drift residual declarada em v1.13.0 follow-up fechada integralmente. Auditoria E2E pos-v1.15.0 detectou ~860 findings de drift (482 nomes ausentes em um dos lados + 376 opcoes divergentes + 19 marcadores v1.13.0+ ausentes no Portal). Sincronizacao em 4 tiers executada com script `audit_dag_portal.py` + `auto_sync_v3.py` (portal-wins-fuzzy normalization + union de opcoes + dedup intra-portal). Resultado: **1.492 eixos sincronizados perfeitamente** nas 31 lentes pre-existentes. Drift global zero. Padrao canonico de nomes consolidado: prosa operacional em portugues sem acentos + termos taxonomicos consolidados em ingles. Caso especial L31 preservado via script dedicado. Detalhes da migracao em `migrations/v1.15.0-to-v1.16.0.md`. |
| 2.1.0 | 2026-06-02 | **v1.23.0:** Lente 32 — Static Code Quality adicionada conforme sub-protocolo "Adicao de Lente Nova". 13 eixos novos materializados simultaneamente em `_core/MODELING_PORTAL/core/lens-32-static-code-quality/{taxonomy,axis-cross}.md` e em `_core/DECISION_AXES_BY_LENS.md` secao `### Lente 32 — Static Code Quality`. Sincronia validada no momento da introducao via auditoria estrutural: nomes identicos, opcoes identicas, marcador `(v1.13.0+)` aplicado, bump sincronizado. **Sync log Lente 32 explicito:** 13 eixos canonicos espelhados perfeitamente — 8 thresholds (cyclomatic_complexity_threshold, cognitive_complexity_threshold, module_size_threshold, function_size_threshold, nesting_depth_threshold, maintainability_index, code_duplication_threshold, static_analysis_tool) + 5 estendidos (threshold_strategy, new_code_period_policy, hotspot_detection, static_quality_owner, trend_dashboard). Resultado agregado preserva drift global zero — 1.492 eixos pre-existentes + 13 novos = 1.505 eixos sincronizados. **Auditoria via `plugin-coherence-check` Categoria `portal_dag_sync_drift` confirma Lente 32 sincronizada.** Detalhes em `migrations/v1.22.0-to-v1.23.0.md`. |
| 2.2.0 | 2026-06-02 | **v1.24.0:** Doutrina retificada do `_core/STRATEGIC_MAPPING_PROTOCOL.md` (v2.0.0). Sem impacto direto neste protocolo, mas referencia cruzada: Strategic Mapping nunca participa de sincronia Portal-DAG porque SM nao tem eixos de decisao do projeto — e camada paralela transversal agnostica. Lente 21 (Harness) v1.24.0+ consome skills protocolares canonicas (`harness-9-dimensions`, `agent-evaluation-protocol`) alem do Portal — sub-protocolo de Adicao de Lente Nova nao alterado (skills protocolares sao referenciadas no `agent` da lente, nao no `axis-cross.md`). |
| 3.0.0 | 2026-07-06 | **v1.35.0 — DERIVACAO TOTAL (fim do espelhamento bidirecional).** O DAG (`_core/DECISION_AXES_BY_LENS.md`) deixa de ser espelhado a mao e passa a ser um artefato **100% DERIVADO** do Portal (`generate(Portal)`), computado por `hooks/derive_dag.py` via agente `dag-derive` + skill `/derive-dag`. Principio "no reverse writes" (o mesmo de v1.34.0 no grafo SQLite) aplicado a doutrina de modelagem — nao ha mais duas copias para divergir; a 5a superficie de desync do plugin fecha na raiz. Contrato de derivacao novo em `_core/DAG_DERIVATION_CONTRACT.md` (regra "1a-coluna=Eixo" para o parser + col1 verbatim + coluna `Nota` opcional + frame template). **Rota A (Portal como fonte 100% completa):** conteudo antes DAG-only absorvido no Portal — coluna `Nota` na Lente 32 (prosa por-eixo); Lente 21 reordenada (10 eixos v1.21.0+ promovidos apos `Postura LLM`, `Dimensao fechada`/`Pilar EDD` absorvidos no nome do eixo); Lente 8 corrigida (drift real `Testes de IA` -> `Mocks para componentes estocasticos`); Lente 24 higienizada (bold removido de 5 opcoes). Verificacao: 32/32 lentes derivam byte-identicas (drift zero). Categoria O do `plugin-coherence-check` narrada de deteccao-de-drift multi-sub-categoria para verificacao unica `dag_not_derived` (`DAG == generate(Portal)`). Workflow bidirecional + sufixo `[PORTAL_SYNC_PENDING]` ABOLIDOS. `self-improve` passa a editar so o Portal + `/derive-dag rebuild`. Migracao `v1.34.0-to-v1.35.0` (chain_continuity, `affects_materialized_projects: false`). |
