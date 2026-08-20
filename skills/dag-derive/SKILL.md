---
description: "Deriva o DAG plano canonico (_core/DECISION_AXES_BY_LENS.md) dos 32 axis-cross.md do MODELING_PORTAL — o DAG e artefato 100% DERIVADO (v1.35.0+, principio 'no reverse writes'). Modos: rebuild (default — deriva + human-gate no three-way diff antes de escrever; --apply para confirmar) e check (dry-run read-only — afirma DAG == generate(Portal), feeds o gate de bump da categoria O). Nunca edita os axis-cross; nunca edita o DAG a mao. (v1.132.0+) Modos `matrix` e `matrix-check` derivam a SEGUNDA projecao read-only do plugin — _core/LENS_RELATION_MATRIX.md, a matriz de relacao entre lentes — dos blocos `lens_relations:` dos 32 schemas de lente, com o mesmo principio de no reverse writes; o check e BLOQUEANTE em duas frentes: matriz != generate(schemas) e reciprocidade aberta."
argument-hint: "[rebuild|check|matrix|matrix-check] [--apply]"
non_user_invocable: false
protocol_skill_role: public_invocable
allowed-tools: [Read, Write, Edit, Glob, Grep, Bash]
---

# /derive-dag — Derivacao Portal → DAG

## Contexto

A partir de v1.35.0 o **DAG plano canonico** (`_core/DECISION_AXES_BY_LENS.md` — a lista consolidada eixo-a-eixo das 32 lentes, navegada pelo `decision-axes-gate` antes de cada onda) e um **artefato 100% DERIVADO** dos `axis-cross.md` do MODELING_PORTAL. Ele deixa de ser espelhado a mao (mecanismo que garantia drift ao longo das versoes — 5a superficie de desync do plugin) e passa a ser GERADO por um passo deterministico.

**Fonte da verdade:** os 32 `_core/MODELING_PORTAL/core/lens-NN-{slug}/axis-cross.md`. **Contrato:** `_core/DAG_DERIVATION_CONTRACT.md`. **Gerador:** `hooks/derive_dag.py` (Python 3 stdlib, zero-dep). Esta skill aciona o agente `dag-derive`.

## Quando usar

- Apos editar QUALQUER `axis-cross.md` (eixo novo, opcao nova, nota nova) — para regenerar o DAG (`rebuild`).
- Para verificar que o DAG esta em sincronia com o Portal antes de um bump (`check`) — feeds a categoria O do `/plugin-coherence-check`.
- Como pos-passo do `/self-improve` quando ele mexe em modelagem de lente.

## Argumentos

- **`rebuild`** (default) — deriva o DAG e o escreve. Se houver `dag_corrected_from_portal` (eixo do Portal difere do bullet atual do DAG — drift real que a derivacao corrige), PARA num **human-gate**: lista as correcoes (before/after por lente); o operador confirma; so entao `rebuild --apply` escreve. Sem correcoes de conteudo, escreve direto.
- **`check`** — dry-run read-only. Exit 0 = DAG sincronizado (`== generate(Portal)`); exit 2 = divergente (finding `dag_not_derived`, `high`, bloqueia bump). Nao escreve.
- **`--apply`** — confirma a escrita apos revisar o human-gate do `rebuild`.

- **`matrix`** (v1.132.0+) — deriva `_core/LENS_RELATION_MATRIX.md` dos blocos `lens_relations:` dos 32 `schemas/modeling/per-lens/lens-NN-schema.md`. Gerador: `hooks/derive_lens_matrix.py` (stdlib, zero-dep).
- **`matrix-check`** (v1.132.0+) — dry-run. Exit 0 = matriz sincronizada **e** reciprocidade fechada; exit 1 = `lens_matrix_not_derived` (a matriz foi editada a mao) **ou** `lens_relation_unresolvable` (aresta declarada por um lado so).

### Por que a reciprocidade BLOQUEIA

Reciprocidade e **tautologia da relacao**: se a Lente 1 alimenta a Lente 4, a Lente 4 **e** alimentada pela Lente 1. Nao existe estado em que a assimetria seja legitima — ela e sempre omissao de um dos lados.

E a assimetria nao era hipotetica: no momento em que a matriz nasceu, **43 das 75 arestas (57%) eram declaradas por um lado so**. Duas prosas independentes descrevendo o mesmo grafo divergiram na maioria das arestas — que e exatamente o resultado que o `_core/DERIVED_COUNTER_INVARIANT.md` prevê para qualquer fato mantido a mao em dois lugares.

## Principio inviolavel — "no reverse writes"

O DAG e projecao read-only. Editar um eixo/opcao/nota acontece SO no `axis-cross.md` da lente; depois `/derive-dag rebuild`. **Nunca editar `_core/DECISION_AXES_BY_LENS.md` a mao.** Mesmo principio que v1.34.0 aplicou ao grafo SQLite. Ver `_core/DAG_DERIVATION_CONTRACT.md`.

**(v1.132.0+) O mesmo vale para `_core/LENS_RELATION_MATRIX.md`.** A relacao entre lentes se edita SO no bloco `lens_relations:` do schema da lente; depois `/derive-dag matrix`. A matriz carrega banner de nao-edicao e o `matrix-check` detecta a edicao manual.
