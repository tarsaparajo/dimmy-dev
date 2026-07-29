---
description: "Cobertura do briefing vs ondas de modelagem. Avalia o briefing a luz das ondas de modelagem subsequentes e identifica brechas de produto. Detecta drift entre briefing e artefatos da pasta core/ (v1.8.0+)."
argument-hint: ""
non_user_invocable: false
protocol_skill_role: public_invocable
allowed-tools: [Read, Glob, Grep]
---

# /radar — Radar de Cobertura do Briefing

## Contexto

O usuario quer avaliar a cobertura do briefing em relacao as necessidades das ondas de modelagem.

## Instrucoes

1. Resolver o contexto do projeto lendo `metadata.yaml`.
2. Ler `metadata.yaml#active_track`. Resolver leitura via track ativa (trunk: `{brain}/briefing/...`; branch: `{brain}/briefing/branches/{slug}/...` com fallback para trunk). Se ausente: auto-migrar para `{ type: trunk }` e avisar.
3. Acionar o agente `briefing-radar`.
4. O agente avalia a cobertura do briefing por dimensao: visao de produto, dominios e BCs, atores e personas, jornadas, NFRs, integracoes, superficies, restricoes.
5. Calcula `readiness_score` (0.0 a 1.0) baseado na completude das dimensoes que alimentam Onda 0.
6. Lista lacunas com severidade, dimensao afetada, ondas impactadas, recomendacao, e se e bloqueante.
7. **(v1.8.0+) Findings `core_drift`:** o agente consulta `_graph/index.yaml#core_drift_index[]` (preenchido por `brain-map` passo 11.6.5) e adiciona findings `core_drift` a `readiness_gaps[]` para edges `empirical_anchor` com severidade `>= medium`. Findings `core_drift` **NUNCA** bloqueiam `readiness_score`. Operador decide: atualizar `core/` ou rodar `/canonize` (alias historico `/ingest --from-core`) para absorver delta. **(v1.71.0+)** A severidade e **puramente version-based** (SemVer) — o campo emitido e `drift_magnitude` (unico, textual), e **nao existe** eixo de dias (`drift_magnitude_days` nunca foi materializado; wall-clock e overlay de leitura). Cada finding carrega tambem `track`/`branch_slug` derivados por-anchor: um drift ancorado em branch compara contra a versao do `branch-briefing.md` daquela branch, entao a apresentacao nomeia a pista e direciona a acao para o briefing correto.
8. **(v1.24.0+) `_strategic/` EXCLUIDO:** a pasta `_strategic/` (Strategic Mapping) **nao e avaliada** por `/radar`. SM e camada paralela transversal agnostica ao projeto — NUNCA gera finding de cobertura, drift, lacuna ou divergencia. Os 5 invariantes da agnose ao projeto (`_core/STRATEGIC_MAPPING_PROTOCOL.md` Secao 10) sao inviolaveis. Glob aplicado pelo agente exclui `_strategic/**` explicitamente. Mesmo quando `_strategic/<slug>/` esta materializado, conteudo nao aparece em `readiness_gaps[]` nem afeta `readiness_score`.
9. Apresentar ao usuario: score, lacunas ordenadas por severidade, recomendacoes.
