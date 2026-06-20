---
description: "Auditoria read-only de evidencia canonica de lentes modeladas em projeto materializado (v1.25.0+). Para cada lente da Onda N, valida: evidence.graph_snapshot.run_id presente; edges consults_canonical para Portal taxonomy + axis-cross declarados; _dag.md lido como input; ancoragem reversa em specs/tasks downstream (consumers no grafo). Detecta lentes vazias (sem genealogia) e lentes sem consumers (sem rota descendente). Foresight 2 da auditoria E2E v1.24.1."
argument-hint: "[wave-N | lens-NN | --all | --strict]"
non_user_invocable: false
protocol_skill_role: public_invocable
allowed-tools:
  - Read
  - Glob
  - Grep
---

# /lens-evidence-audit — Auditoria de Evidencia Canonica de Lentes

## Contexto

Toda lente modelada deve declarar evidencia canonica (P16 graph-first universal): `evidence.graph_snapshot.run_id`, edges `consults_canonical` para Portal canonico (`taxonomy.md` + `axis-cross.md`), leitura de `_dag.md` como input. Lentes sem evidencia canonica sao "vazias" — modeladas sem genealogia. Lentes modeladas mas sem consumers downstream (specs, tasks, ADRs ancorando-as) sao "ilhas" — modeladas mas sem rota descendente.

Esta skill audita projetos materializados para detectar essas duas falhas de integridade.

## Argumentos

- **`wave-N`** (ex: `/lens-evidence-audit wave-2`): audita todas as lentes da onda N na track ativa.
- **`lens-NN`** (ex: `/lens-evidence-audit lens-01`): audita uma lente especifica.
- **`--all`** (default): audita todas as 32 lentes (apenas as que ja foram modeladas).
- **`--strict`**: falha (exit code != 0) quando ha qualquer finding `lens_evidence_missing` ou `lens_no_consumers` severidade `high+`.

## Quando usar

- **Apos `/wave-review`** de uma onda concluida — wave-reviewer ja audita coverage, esta skill foca em evidencia canonica.
- **Antes de bumpar briefing** que pode invalidar evidencia de lentes (drift de versao do briefing nao propagado para a lente).
- **Periodicamente** (por release minor / por iteracao de briefing) — garante que pipeline de modelagem nao acumula lentes orfas.
- **Antes de release de projeto** — auditoria final de integridade.

## Instrucoes

1. Resolver contexto: `metadata.yaml`, `active_track`, `briefing/briefing.md#frontmatter.version`.
2. Ler `_graph/index.yaml` + `_graph/edges.yaml` do projeto. Cache `run_id`.
3. Para cada lente em escopo:
   - Localizar arquivo `modeling/wave-N/lens-NN-{slug}.md` na track ativa (fallback trunk).
   - Extrair frontmatter — validar `evidence.graph_snapshot.run_id` presente e ULID/UUID valido.
   - Buscar edges no grafo: `from=lens-NN to=_core/MODELING_PORTAL/core/lens-NN-{slug}/taxonomy.md` tipo `consults_canonical` sub-tipo `lens_portal_taxonomy`.
   - Buscar edges: `from=lens-NN to=_core/MODELING_PORTAL/core/lens-NN-{slug}/axis-cross.md` tipo `consults_canonical` sub-tipo `lens_portal_axis_cross`.
   - Buscar edges: `from=lens-NN to=modeling/wave-N/_dag.md` tipo `consults` (input do DAG).
   - Buscar consumers downstream: edges com `to=lens-NN` tipo `anchor_of` (de specs, tasks, ADRs).
4. Classificar findings por lente:
   - **`lens_evidence_missing`** (severidade `critical`): `evidence.graph_snapshot.run_id` ausente OU malformado.
   - **`lens_portal_consultation_missing`** (severidade `high`): nenhum edge `consults_canonical` para `taxonomy.md` OU `axis-cross.md` da lente correspondente. Indica fallback transitional sendo usado ao inves do Portal canonico.
   - **`lens_dag_input_missing`** (severidade `high`): nenhum edge `consults` para `_dag.md` da onda da lente. Indica DAG nao foi lido como input estruturado — eixos reabertos ad-hoc.
   - **`lens_no_consumers`** (severidade `medium`): nenhum edge `anchor_of` apontando para a lente. Lente modelada mas sem rota descendente — possivel ilha. Excecao: lentes do Grupo C cross-app que ainda nao foram fragmentadas em fatias.
   - **`lens_run_id_stale`** (severidade `low`): `run_id` declarado nao bate com `run_id` corrente do `_graph/index.yaml`. Aceitavel se modelagem foi feita em snapshot anterior.
5. Estruturar relatorio:

```yaml
lens_evidence_audit:
  ran_at: "{ISO-8601}"
  active_track: "{type=trunk|branch}/{slug|null}"
  briefing_version: "{semver}"
  lenses_in_scope: integer
  lenses_modeled: integer
  findings:
    lens_evidence_missing: []
    lens_portal_consultation_missing: []
    lens_dag_input_missing: []
    lens_no_consumers: []
    lens_run_id_stale: []
  totals:
    critical: integer
    high: integer
    medium: integer
    low: integer
  overall_assessment: "evidencia_integra | gaps_menores | gaps_criticos"
  recommended_actions: []
```

6. Saida humana resumida no terminal:
   - Cabecalho com totais por severidade.
   - Top 5 findings por categoria com path:linha.
   - Comando sugerido (ex: "re-modelar lens-NN com consulta canonica ao Portal", "criar spec ancorando lens-NN para fechar rota descendente").

## Output

Relatorio markdown apresentado ao operador, sem gravar em arquivo (a menos que operador peca explicitamente para gravar em `{repo-root}/.lens-evidence-audit.md` ou similar).

## Cuidados

- **Read-only.** Nao muta lentes nem edges nem nada.
- **Nao automatiza correcao.** Apresenta findings; operador decide se re-modelagem ou ajuste manual.
- **Lentes nao modeladas nao sao auditadas.** Se Onda 3 ainda nao foi modelada, lentes 22, 14, 3, 27 nao geram findings.
- **Branch:** auditoria opera na track ativa. Se branch declarou apenas algumas aplicacoes em scope, lentes Grupo B/C fora do scope nao geram `lens_no_consumers`.

## Referencias cruzadas

- Princípio Inviolável 16 (graph-first universal): `CLAUDE.md` raiz.
- Schema de edges: `schemas/_graph/edge-schema.md` — tipos `consults_canonical` + `anchor_of`.
- Portal canonico: `_core/MODELING_PORTAL/README.md`.
- DAG por onda: `_core/MODELING_AND_STACK_PIPELINE.md` Secao DAG.
- Wave-reviewer (complementar): `agents/quality/wave-reviewer.md`.
