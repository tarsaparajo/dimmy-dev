---
type: deprecation_notice
substrate_status: deprecated
deprecated_in: "1.13.0"
sunset_in: "2.0.0"
superseded_by:
  - _core/MODELING_PORTAL/core/lens-NN-{slug}/taxonomy.md (per lente)
  - _core/MODELING_PORTAL/core/lens-NN-{slug}/axis-cross.md (per lente)
  - _core/DECISION_AXES_BY_LENS.md (eixos canonicos consolidados)
last_updated_at: "2026-05-28"
---

# ⚠️ MODELING_FRAMEWORK — DEPRECATED em v1.13.0

> **Esta pasta foi superseded pelo MODELING_PORTAL.** Os 34 fragmentos do MODELING_FRAMEWORK (preambulo + 31 lentes + 2 posfacios) continuam acessiveis para referencia historica e como **source-of-truth da narrativa canonica original do Tarsa**, mas **NAO** sao mais a fonte de consulta primaria das lentes de modelagem.

## Por que deprecated

O MODELING_FRAMEWORK era um substrato narrativo: cada lente descrevia conceitos em prosa rica, mas exigia que cada agente/operador re-derivasse termos taxonomicos, ferramentas concretas, arquetipos, regras de combinacao invalida e cross-references a cada uso. Isso produzia:

1. **Variacao arbitraria** entre invocacoes do mesmo agente.
2. **Reinvencao da roda** em cada modelagem (mesma decisao tomada de forma ligeiramente diferente em projetos distintos).
3. **Drift entre narrativa e DAG** (eixos no `DECISION_AXES_BY_LENS.md` evoluiam descoordenados da narrativa).
4. **Falta de heuristicas de combinacao explicitas** (anti-padroes cruzados ficavam apenas no contexto de cada modelagem).

## Substituicao canonica — MODELING_PORTAL

O **MODELING_PORTAL** materializa cada lente em **dois artefatos canonicos** consultaveis por qualquer agente:

| Artefato | Caminho | Conteudo |
|----------|---------|----------|
| **Taxonomy** | `_core/MODELING_PORTAL/core/lens-NN-{slug}/taxonomy.md` | Termos taxonomicos canonicos em ingles + filosofia + heuristicas + bibliografia + ferramentas + anti-padroes + conexoes |
| **Axis-Cross** | `_core/MODELING_PORTAL/core/lens-NN-{slug}/axis-cross.md` | Eixos de decisao (tabelas) + 7 arquetipos canonicos + regras invalidas R1-RN + heuristicas de calibracao |

Adicionalmente, o **DAG canonico** (`_core/DECISION_AXES_BY_LENS.md`) consolida todos os eixos de decisao (originais + v1.13.0+) de forma sincronizada bidirecionalmente com o Portal.

## Como migrar consultas

| Antes (MODELING_FRAMEWORK) | Agora (MODELING_PORTAL + DAG) |
|----------------------------|-------------------------------|
| Ler `_core/MODELING_FRAMEWORK/lentes/lens-NN-{slug}.md` para descobrir o que modelar | Ler `_core/MODELING_PORTAL/core/lens-NN-{slug}/taxonomy.md` (filosofia + termos + heuristicas) + `axis-cross.md` (arquetipos + regras) |
| Re-derivar eixos de decisao a cada uso | Consultar `_core/DECISION_AXES_BY_LENS.md` (secao Lente NN) — eixos canonicos + v1.13.0+ |
| Inferir arquetipos de combinacao a partir da narrativa | Usar diretamente os 7 arquetipos canonicos A-G em `axis-cross.md` |
| Lembrar de evitar combinacoes ruins | Aplicar regras invalidas R1-RN em `axis-cross.md` |

## Status dos arquivos legados

- **`_core/MODELING_FRAMEWORK.md`** (root cohesive_index): **DEPRECATED**. Carrega header de deprecation. Substituido por `_core/MODELING_PORTAL/README.md`.
- **`_core/MODELING_FRAMEWORK/preambulo/fluxo-de-dados-e-particao.md`**: **DEPRECATED**. Conteudo preservado para referencia historica.
- **`_core/MODELING_FRAMEWORK/lentes/lens-NN-{slug}.md`** (31 arquivos): **DEPRECATED**. Cada arquivo carrega header de deprecation apontando para `_core/MODELING_PORTAL/core/lens-NN-{slug}/{taxonomy,axis-cross}.md`.
- **`_core/MODELING_FRAMEWORK/posfacio-camada-meta.md`** + **`posfacio-gates.md`**: **DEPRECATED**. Conteudo preservado para referencia historica.

## Sunset planejado

- **v1.13.0** (Maio 2026): Deprecated. Arquivos mantidos com headers de aviso.
- **v2.0.0** (futuro, sem data definida): Sunset. Arquivos podem ser removidos do plugin OR movidos para `_archive/` para preservacao historica.

Ate sunset, projetos materializados em versoes anteriores continuam funcionando sem quebra. Migracao via `/migrate-project` recomendada.

## Referencias canonicas pos-deprecation

- **Portal:** `_core/MODELING_PORTAL/README.md` (visao geral + estrutura)
- **DAG:** `_core/DECISION_AXES_BY_LENS.md` (eixos canonicos consolidados)
- **Pipeline:** `_core/MODELING_AND_STACK_PIPELINE.md` (fluxo Onda 0-8 + Gates)
- **Migration:** `migrations/v1.12.x-to-v1.13.0.md` (instrucoes formais — Lote 4)
- **Protocolo de Sincronia Bidirecional Portal ↔ DAG:** `_core/PROTOCOLO_SINCRONIA_BIDIRECIONAL_PORTAL_DAG.md` (Tarefa #40)

---

**Autor da deprecation:** Tarsa Parajo <eitarcisio@live.com>
**Data:** 2026-05-28
**Versao do plugin:** dimmy-dev v1.13.0
