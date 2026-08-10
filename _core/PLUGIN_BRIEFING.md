---
substrate_status: cohesive_index
cohesive_set_id: cs-plugin-briefing
split_axis: parts
parts:
  - _core/PLUGIN_BRIEFING/parts/01-fundacao.md
  - _core/PLUGIN_BRIEFING/parts/02-fases.md
  - _core/PLUGIN_BRIEFING/parts/03-qualidade-e-tracks.md
  - _core/PLUGIN_BRIEFING/parts/04-grafo-e-formato.md
  - _core/PLUGIN_BRIEFING/parts/05-operacao-e-meta.md
reading_contract: cohesive_index_of_set
---

# PLUGIN_BRIEFING — Briefing-Mestre Narrativo do Plugin Dimmy Dev

> **Este arquivo e o INDICE de um conjunto coeso fragmentado por P19 (v1.2.3+).** O conteudo narrativo do briefing-mestre vive em 5 fragmentos coesos sob `_core/PLUGIN_BRIEFING/parts/`. Para auto-melhoria do plugin, plugin-coherence-check, ou contexto de sistema dos agentes, **ler o conjunto coeso completo via `/brain-query cohesive PLUGIN_BRIEFING`** — leitura parcial e detectada como anti-padrao operacional pelos revisores (finding `partial_substrate_read`, severidade critica).

## Por que fragmentado

O briefing monolitico ultrapassou o limite duro da ferramenta de leitura (Principio Inviolavel 17 — substrato divisivel ate limite operacional). Em v1.2.3, o briefing foi dividido pelo eixo canonico `parts` (parts livres — apropriado para substrato narrativo do proprio plugin, sem hierarquia natural por cliente, aplicacao ou fase de projeto), preservando integralmente o conteudo original e a coerencia conceitual entre os fragmentos.

A reflexividade do principio aplica-se aqui: arquivos do plugin que estouram limite operacional sao divididos com a mesma gramatica usada para artefatos do Brain de projetos.

## Conjunto coeso

| Parte | Arquivo | Conteudo |
|-------|---------|----------|
| 01 | `parts/01-fundacao.md` | Identidade do briefing, visao geral, **19 principios inviolaveis** (P1-P19), estrutura de workspace e projeto, convencoes de idioma (3 niveis) |
| 02 | `parts/02-fases.md` | Fases da pipeline: briefing, modelagem (9 ondas + tabela completa), Decision Axes Gate por onda, Architecture Decision Gate, Stack Decision Gate, Fase 2, especificacao executavel (SDD), implementacao (Storybook quando ha frontend), evolucao (rotas + branches + manifesto + modos extend/reopen) |
| 03 | `parts/03-qualidade-e-tracks.md` | Camada de qualidade (revisao pos-onda, revisao pos-especificacao, validacao funcional), tipologia de capacidades vs track ativa (4 tipos), progresso por track, pista paralela esparsa |
| 04 | `parts/04-grafo-e-formato.md` | Grafo de documentacao (frontmatter, materializacao, status valid/stale/broken, graph-first, identidade estavel, escalada de severidade, edges para invariantes/SLOs, hooks de freshness), format de arquivos (Markdown-first, excecoes, exemplo OpenAPI) |
| 05 | `parts/05-operacao-e-meta.md` | Contrato narrativo do briefing (v1.4.0+), fragmentacao coesa aplicada ao briefing (v1.4.0+), versionamento semantico (projeto e plugin), Git/GitHub, MCPs e fallbacks, componentizacao e design systems (Storybook, sub-design-systems), logs de bugs e fixes, roadmap, mapas de arquitetura, local development tooling, auto-arquitetura, migracoes pos-upgrade, concorrencia multi-sessao e heartbeat, higiene operacional, limitacoes operacionais conhecidas, principios operacionais resumidos |

## Apendice externalizado — narrativa de releases (v1.91.0+)

A narrativa causal das releases **nao e parte do conjunto coeso**. Ela vive em `_core/PLUGIN_BRIEFING/release-narrative/`, em faixas de versao, cada uma com `growth: append_only` no header.

**`total_parts` continua 5.** As faixas nao entram em `parts[]`, nao contam em `total_parts` e nao aparecem em `must_read_together_with[]` — e `/brain-query cohesive PLUGIN_BRIEFING` **nao** as retorna, corretamente.

**Por que fora, e nao como sexta parte.** O conjunto coeso existe para partes que **devem ser lidas juntas**; a narrativa de releases e um **log cronologico**, cujas entradas sao frias por natureza — ninguem precisa da narrativa da v1.43.0 para entender a mais recente. Como sexta parte, o banner do conjunto afirmaria uma obrigacao falsa, e `partial_substrate_read` passaria a acusar leituras corretas. Medido: o `parts/05` chegou a **307 kB** (mais de **seis vezes** o teto do P19), dos quais **213 kB** eram narrativa; a divida ja estava registrada desde a v1.48.0, quando eram 126 kB. A externalizacao custou **zero ancoras quebradas** — nenhum artefato apontava para uma secao `#release-vX-Y-Z`.

**Onde escrever a proxima:** na faixa mais recente; quando ela passar de **70%** do teto, abrir a proxima. A tabela de faixas vive em `parts/05-operacao-e-meta.md`.

## Como consumir

| Caso de uso | Operacao |
|-------------|----------|
| **Auto-melhoria (self-improve)** | `/brain-query cohesive PLUGIN_BRIEFING` — retorna indice + 5 parts em sequencia, garantindo leitura total do contrato canonico antes de propor mudanca |
| **Plugin coherence check** | Mesma consulta — necessaria para diff `_core/` ↔ briefing |
| **Contexto de sistema para agente novo** | Mesma consulta na inicializacao do agente, ou referenciar fragmento especifico quando o agente so precisa de uma dimensao (ex: `parts/02-fases.md` para um agente que so toca pipeline) |
| **Exploracao narrativa pontual** | Ler fragmento relevante diretamente — banner do fragmento alerta se conjunto coeso e necessario para a operacao |

## Edges materializados

A capacidade de mapeamento do Brain (e o brain-map reflexivo do plugin) materializa, por execucao:
- **`derived_from`** — cada parte → indice (5 edges).
- **`sibling_of`** — cada parte ↔ cada outra parte do mesmo split (10 edges, simetricos).
- **`cohesive_sets[cs-plugin-briefing]`** — entrada no indice de conjuntos coesos, listando indice + 5 parts.

Re-fragmentacao futura (adicionar parte) exige atualizar `must_read_together_with[]` em TODAS as parts existentes + neste indice + tabela acima — sob pena de produzir leitura parcial silenciosa.

## Auditoria

Backup do briefing monolitico pre-fragmentacao em `.archive/v1.2.2-pre-briefing-split/PLUGIN_BRIEFING.md`. Conteudo do conjunto coeso e equivalente ao original com reorganizacao apenas dos limites de fragmentacao — nenhum conceito removido, nenhuma narrativa adicionada.

## Cruzamento com outros conjuntos coesos do plugin

| Conjunto coeso | Indice | Parts | Edges para este briefing |
|----------------|--------|-------|--------------------------|
| `cs-architectural-playbook` | `_core/ARCHITECTURAL_PLAYBOOK.md` | 15 secoes | Briefing narra; playbook destrincha tecnicamente (contrato de propagacao narrativa ↔ tecnica em `parts/05-operacao-e-meta.md`) |
| `cs-modeling-framework` (**DEPRECATED em v1.13.0**) | `_core/MODELING_FRAMEWORK.md` | 34 fragmentos (preambulo + 31 lentes + 2 posfacios) — preservado para referencia historica, sunset em v2.0.0 | Substituido pelo MODELING_PORTAL (`_core/MODELING_PORTAL/core/lens-NN-{slug}/{taxonomy,axis-cross}.md` — 62 arquivos). Briefing menciona fases e ondas; o Portal destrincha lentes. Detalhes em `_core/MODELING_FRAMEWORK/DEPRECATED.md`. |
| **MODELING_PORTAL** (fonte canonica v1.13.0+ — substituiu o framework deprecated acima) | `_core/MODELING_PORTAL/README.md` | **64 arquivos canonicos** em `core/lens-NN-{slug}/` (**32 lentes** × 2 artefatos taxonomy+axis-cross, ~46-50kB cada, v1.23.0+) + 2 templates agenticos em `platforms/_templates/` para geracao on-demand de deltas per-plataforma per-lente no Brain dos projetos (densidade-alvo 15-20kB) | Briefing narra as 32 lentes em fases e ondas; o Portal entrega o vocabulario canonico + eixos + arquetipos + regras invalidas que cada agente de lente consulta. Eixos sincronizados bidirecionalmente com `DECISION_AXES_BY_LENS.md` via `PROTOCOLO_SINCRONIA_BIDIRECIONAL_PORTAL_DAG.md`. Em v1.25.0+ todas as 32 lentes incluindo a Lens 32 (Static Code Quality, v1.23.0+) seguem padrao Portal-first canonico — sweep finalizado via auditoria E2E (gap C2-G1). |
| `cs-strategic-architectural-choices` | `_core/STRATEGIC_ARCHITECTURAL_CHOICES.md` | 15 fragmentos (14 camadas + sintese) | Briefing menciona Architecture Gate; STRATEGIC_ARCHITECTURAL_CHOICES destrincha as 14 camadas |
| `cs-plugin-briefing` | `_core/PLUGIN_BRIEFING.md` (este arquivo) | 5 parts | — |
