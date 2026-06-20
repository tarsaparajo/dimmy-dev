---
type: canonical_protocol
substrate_status: monolith
protocol_id: PROTOCOLO_SINCRONIA_BIDIRECIONAL_PORTAL_DAG
introduced_in: "1.13.0"
last_updated_at: "2026-05-28"
consumers:
  - agents/modeling/decision-axes-gate.md
  - 31 agentes de lente (agents/modeling/wave-*/lens-*.md)
  - agents/transversal/self-improve.md
  - skills/plugin-coherence-check/SKILL.md
---

# Protocolo Canonico de Sincronia Bidirecional Portal ↔ DAG

## Visao

O **MODELING_PORTAL** (`_core/MODELING_PORTAL/core/lens-NN-{slug}/`) e o **DAG canonico** (`_core/DECISION_AXES_BY_LENS.md`) sao **duas faces da mesma fonte da verdade** sobre os eixos de decisao das **32 lentes** do plugin (v1.13.0+, estendido em v1.23.0+ com Lente 32 Static Code Quality). Este protocolo formaliza como mudancas em um lado se propagam ao outro de forma controlada, auditavel e human-gated.

**Por que duas faces.** O Portal carrega a narrativa rica (termos taxonomicos canonicos, filosofia, heuristicas, arquetipos, regras invalidas, anti-padroes, bibliografia) — cada lente tem dois artefatos (`taxonomy.md` + `axis-cross.md`) de ~46-50kB. O DAG carrega o sumario consolidado eixo-a-eixo (uma lista plana navegavel por lente) — todos os eixos de todas as **32 lentes** em um unico arquivo navegavel pelo `decision-axes-gate` antes de cada onda.

**Por que sincronia bidirecional.** Sem sincronia formal, os dois lados drift-am: novos eixos surgem em um lado sem espelho no outro, opcoes mudam de redacao, vocabulario diverge, ferramentas novas aparecem em um e nao no outro. O resultado e ruido para o operador e fonte de bugs canonicos. Este protocolo garante que toda mudanca em um lado dispara espelho no outro, com schema explicito e auditoria.

## Modelo de sincronia

### Camadas de sincronia

| Camada | Onde vive no Portal (axis-cross.md) | Onde vive no DAG (DECISION_AXES_BY_LENS.md) | Direcao canonica de mudanca |
|--------|-------------------------------------|---------------------------------------------|-----------------------------|
| **Eixos canonicos** (originais do framework legado) | Tabela "Eixos de decisao (cross-reference)" no axis-cross | Bullets sob a secao `### Lente NN — {Nome}` (sem marcador `(v1.13.0+)`) | Foram extraidos do MODELING_FRAMEWORK em v1.13.0 → DAG canonical. Hoje, mudanca surge no DAG primeiro, espelha em axis-cross |
| **Eixos novos v1.13.0+** | Tabela "Eixos novos v1.13.0+" no axis-cross | Bullets com marcador `(v1.13.0+)` na mesma secao da lente | Mudanca pode surgir em qualquer lado; sempre espelha o outro com marcador `(v1.13.0+)` |
| **Arquetipos canonicos A-G** | Secao "Arquetipos canonicos" no axis-cross (combinacoes de eixos) | Nao vivem no DAG | Existem so no Portal (DAG e plano, sem arquetipos) |
| **Regras invalidas R1-RN** | Secao "Regras de combinacao invalida" no axis-cross | Nao vivem no DAG | Existem so no Portal (DAG e plano, sem regras) |
| **Termos taxonomicos** | taxonomy.md (secao "Termos canonicos" + categorias) | Aparecem como **opcoes** dos eixos no DAG (lista pos ":" em cada bullet) | Termo novo na taxonomy → opcao nova no eixo do DAG (com nome consistente) |

### Direcao default da mudanca

**Workflow canonico (sentido Portal → DAG):**

1. Operador identifica termo novo, ferramenta nova, arquetipo novo ou regra nova durante modelagem de um projeto OU durante self-improve do plugin
2. Materializa a mudanca primeiro no Portal:
   - Se for termo/ferramenta/bibliografia/anti-padrao: adicionar em `_core/MODELING_PORTAL/core/lens-NN-{slug}/taxonomy.md` na categoria apropriada
   - Se for eixo novo ou opcao nova de eixo existente: adicionar em `_core/MODELING_PORTAL/core/lens-NN-{slug}/axis-cross.md` na tabela "Eixos novos v1.13.0+"
   - Se for arquetipo novo ou regra invalida nova: adicionar em axis-cross secao apropriada
3. Bump `portal_version` no frontmatter do(s) arquivo(s) do Portal afetado(s)
4. **Espelhar no DAG** (`_core/DECISION_AXES_BY_LENS.md`) na secao `### Lente NN` correspondente, com marcador `(v1.13.0+)` na linha do eixo novo
5. Bump `last_updated_at` em ambos os lados na mesma data
6. Atualizar `Historico` em axis-cross com versao + descricao da mudanca

**Workflow inverso (sentido DAG → Portal):**

1. Operador adiciona eixo novo ou opcao nova diretamente no DAG (caso de hotfix rapido durante modelagem de projeto)
2. **Marcar o eixo no DAG** com `(v1.13.0+)` e ate sincronia, com sufixo `[PORTAL_SYNC_PENDING]` para auditoria
3. Em ate uma rodada subsequente, **espelhar no Portal** na tabela "Eixos novos v1.13.0+" do axis-cross da lente afetada
4. Remover sufixo `[PORTAL_SYNC_PENDING]` apos espelho completo
5. Bump `last_updated_at` e `portal_version` no Portal

### Regras invariantes

1. **Nomes de eixos identicos entre os dois lados.** Se o eixo no DAG e `**LLM provider primary (v1.13.0+):**`, o eixo na tabela do Portal e `LLM provider primary (v1.13.0+)`. Sem variacao de nome.
2. **Lista de opcoes textualmente identica entre os dois lados.** As opcoes em uma linha do DAG (separadas por ` / `) batem com as opcoes na celula da tabela do Portal (separadas por ` / `).
3. **Ordem de eixos preservada quando possivel.** Adicao no DAG vai ao final da secao da lente; espelho no Portal mantem mesma ordem.
4. **Marcador `(v1.13.0+)` mandatorio para eixos novos.** Eixos sem marcador sao eixos canonicos pre-v1.13.0 (vindos do framework legado deprecated).
5. **Bump de versao sincronizado.** Se Portal `portal_version: 1.1.0`, o `last_updated_at` em ambos os lados deve refletir a mesma janela temporal (mesma sessao ideal).
6. **Adicao retroativa de marcador.** Se um eixo canonico antigo ganha opcoes novas em v1.13.0+, marca-se apenas as novas opcoes adicionadas com sufixo `(v1.13.0+ extension)` na propria linha — nao se reclassifica o eixo todo.

## Auditoria e drift detection

### Categoria de finding canonica (implementada em `plugin-coherence-check` Categoria O — v1.13.0+)

```yaml
finding_type: portal_dag_sync_drift
severity: high | medium | low
detected_by: plugin-coherence-check categoria O (--structural ou --full)
categories:
  - portal_only_axis: eixo aparece no Portal axis-cross mas nao no DAG (severidade high)
  - dag_only_axis: eixo aparece no DAG mas nao no Portal axis-cross (severidade high)
  - name_mismatch: eixo com mesma identidade conceitual mas nomes textualmente divergentes apos normalizacao (severidade medium)
  - options_mismatch: eixo com mesma identidade mas listas de opcoes divergentes (severidade medium)
  - version_drift: `last_updated_at` defasado entre os dois lados em mais de 30 dias (severidade low)
  - missing_v113_marker: eixo novo (introduzido apos v1.13.0) sem marcador `(v1.13.0+)` (severidade low)
  - portal_sync_pending: sufixo `[PORTAL_SYNC_PENDING]` no DAG por mais de uma rodada de modelagem (severidade medium)
```

**Implementacao real (v1.13.0+):**

- **plugin-coherence-check categoria O** detecta todas as sub-categorias acima durante `--structural` ou `--full`. Detalhes em `skills/plugin-coherence-check/SKILL.md#o-sincronia-bidirecional-portal-dag-v1130`.
- **wave-reviewer e spec-reviewer NAO duplicam** esta categoria — drift de sincronia Portal-DAG e responsabilidade do coherence-check do plugin (estrutural), nao dos reviewers de projeto (semantico de modelagem). Reviewers focam em coverage_gaps + internal_incoherences + canonical_divergences + dag_drift (sintoma diferente).
- **Override TTL 14 dias** aplicavel via `metadata.yaml#pending_overrides[]` quando operador aceita drift residual como divida tecnica documentada.

### Auditoria humana

Operador pode rodar auditoria manual via:

```bash
# Listar todos eixos do Portal por lente
grep -c "^| \*\*" _core/MODELING_PORTAL/core/lens-NN-*/axis-cross.md

# Listar todos eixos do DAG por lente
awk '/^### Lente NN/,/^### Lente/' _core/DECISION_AXES_BY_LENS.md | grep -c "^- \*\*"

# Comparar contagens — devem ser identicas
```

### Politicas de resolucao de drift

1. **Drift detectado em wave-review ou plugin-coherence-check** → notifica operador com finding `portal_dag_sync_drift`
2. **Severidade `high`** se eixo existe em um lado mas nao no outro
3. **Severidade `medium`** se nome ou opcoes divergem
4. **Override TTL 14 dias** aplicavel (`overrides[]` em `metadata.yaml#pending_overrides`) — operador pode adiar resolucao por ate 14 dias mediante justificativa
5. **Resolucao automatica nao permitida** — toda mudanca exige human-gate explicito porque pode envolver mudanca de semantica

## Sub-protocolo: extensao do Portal com nova lente (futuro)

Se em algum momento futuro o plugin ganhar uma 32a lente (improvavel mas formalizado):

1. Adicionar `_core/MODELING_PORTAL/core/lens-32-{slug}/{taxonomy,axis-cross}.md` seguindo os 2 templates moldes
2. Adicionar secao `### Lente 32 — {Nome}` em `_core/DECISION_AXES_BY_LENS.md`
3. Adicionar agente `agents/modeling/wave-{N}/lens-32-{slug}.md` (escolher onda apropriada)
4. Adicionar schema `schemas/modeling/per-lens/lens-32-schema.md`
5. Atualizar todas as referencias ao numero "31 lentes" para "32 lentes" em PLUGIN_BRIEFING, README, GUIDE, CLAUDE.md, secoes do ARCHITECTURAL_PLAYBOOK
6. Atualizar `must_read_together_with[]` dos 33 outros fragmentos do `cs-modeling-framework` legado (se ainda nao sunset) OU explicitar que a nova lente nao tem espelho no legado deprecated
7. Bump versao do plugin (MINOR ou MAJOR conforme impacto)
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

1. Identifica mudanca proposta (termo, eixo, opcao, arquetipo, regra)
2. Propoe ao operador onde aplicar primariamente (Portal ou DAG)
3. Apos aprovacao, aplica em ambos os lados no mesmo ciclo
4. Atualiza `Historico` em axis-cross e bump `portal_version`
5. Roda `plugin-coherence-check` para validar ausencia de drift

## Workflow do operador durante modelagem de projeto

Durante modelagem de um projeto especifico, operador pode identificar gap:

1. Modelagem revela que opcao `X` deveria existir no eixo `Y` da lente `NN`
2. Operador faz hotfix direto no DAG (mais rapido para nao bloquear modelagem)
3. DAG marca o eixo afetado com sufixo `[PORTAL_SYNC_PENDING]` na linha
4. Modelagem do projeto prossegue
5. Ao final da rodada de modelagem (ou imediatamente apos), operador propaga ao Portal com axis-cross.md da lente afetada
6. Bump `portal_version` e `last_updated_at` em ambos os lados
7. Remove sufixo `[PORTAL_SYNC_PENDING]` do DAG

## Tooling futuro (v1.13.1+ ou v1.14.0)

Considerar:

- **Agente `portal-dag-sync`** — varre Portal e DAG, compara entradas, produz relatorio de drift, opcionalmente aplica correcoes simples mediante human-gate
- **Skill `/sync-portal-dag`** — invoca o agente acima para uma lente especifica ou para todas as 31

Por enquanto (v1.13.0), o protocolo e executado manualmente pelo operador com auxilio de `plugin-coherence-check`.

## Conexoes com outros protocolos

- **`_core/COHESIVE_FRAGMENTATION_PROTOCOL.md` (P19):** protocolo geral de fragmentacao de substratos do Brain — este protocolo Portal/DAG e uma instancia especifica de sincronia entre dois substratos relacionados
- **`_core/MODELING_FRAMEWORK/DEPRECATED.md`:** declara o framework legado como deprecated e aponta para este protocolo como o caminho canonico de evolucao da modelagem
- **`_core/MODELING_PORTAL/README.md`:** descreve a arquitetura do Portal e referencia este protocolo
- **`schemas/plugin/migration-impact-schema.md`:** migracoes que afetam modelagem citam este protocolo no campo `migration_protocol`

## Historico

| Versao | Data | Mudancas |
|--------|------|----------|
| 1.0.0 | 2026-05-28 | Protocolo introduzido em v1.13.0 do plugin. Formaliza sincronia bidirecional MODELING_PORTAL ↔ DECISION_AXES_BY_LENS. Define workflow Portal → DAG (default) + DAG → Portal (hotfix). Categorias de finding `portal_dag_sync_drift`. Regras invariantes (nomes identicos, opcoes identicas, marcador v1.13.0+, bump sincronizado). Sub-protocolos para extensao com nova lente e refinamento per-plataforma agentico. |
| 2.0.0 | 2026-05-29 | **v1.16.0:** Divida tecnica de drift residual declarada em v1.13.0 follow-up fechada integralmente. Auditoria E2E pos-v1.15.0 detectou ~860 findings de drift (482 nomes ausentes em um dos lados + 376 opcoes divergentes + 19 marcadores v1.13.0+ ausentes no Portal). Sincronizacao em 4 tiers executada com script `audit_dag_portal.py` + `auto_sync_v3.py` (portal-wins-fuzzy normalization + union de opcoes + dedup intra-portal). Resultado: **1.492 eixos sincronizados perfeitamente** nas 31 lentes pre-existentes. Drift global zero. Padrao canonico de nomes consolidado: prosa operacional em portugues sem acentos + termos taxonomicos consolidados em ingles. Caso especial L31 preservado via script dedicado. Detalhes da migracao em `migrations/v1.15.0-to-v1.16.0.md`. |
| 2.1.0 | 2026-06-02 | **v1.23.0:** Lente 32 — Static Code Quality adicionada conforme sub-protocolo "Adicao de Lente Nova". 13 eixos novos materializados simultaneamente em `_core/MODELING_PORTAL/core/lens-32-static-code-quality/{taxonomy,axis-cross}.md` e em `_core/DECISION_AXES_BY_LENS.md` secao `### Lente 32 — Static Code Quality`. Sincronia validada no momento da introducao via auditoria estrutural: nomes identicos, opcoes identicas, marcador `(v1.13.0+)` aplicado, bump sincronizado. **Sync log Lente 32 explicito:** 13 eixos canonicos espelhados perfeitamente — 8 thresholds (cyclomatic_complexity_threshold, cognitive_complexity_threshold, module_size_threshold, function_size_threshold, nesting_depth_threshold, maintainability_index, code_duplication_threshold, static_analysis_tool) + 5 estendidos (threshold_strategy, new_code_period_policy, hotspot_detection, static_quality_owner, trend_dashboard). Resultado agregado preserva drift global zero — 1.492 eixos pre-existentes + 13 novos = 1.505 eixos sincronizados. **Auditoria via `plugin-coherence-check` Categoria `portal_dag_sync_drift` confirma Lente 32 sincronizada.** Detalhes em `migrations/v1.22.0-to-v1.23.0.md`. |
| 2.2.0 | 2026-06-02 | **v1.24.0:** Doutrina retificada do `_core/STRATEGIC_MAPPING_PROTOCOL.md` (v2.0.0). Sem impacto direto neste protocolo, mas referencia cruzada: Strategic Mapping nunca participa de sincronia Portal-DAG porque SM nao tem eixos de decisao do projeto — e camada paralela transversal agnostica. Lente 21 (Harness) v1.24.0+ consome skills protocolares canonicas (`harness-9-dimensions`, `agent-evaluation-protocol`) alem do Portal — sub-protocolo de Adicao de Lente Nova nao alterado (skills protocolares sao referenciadas no `agent` da lente, nao no `axis-cross.md`). |
