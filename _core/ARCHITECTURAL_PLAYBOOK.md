---
substrate_status: cohesive_index
cohesive_set_id: cs-architectural-playbook
split_axis: secoes
parts:
  - _core/ARCHITECTURAL_PLAYBOOK/secoes/secao-00-contrato-de-verdade.md
  - _core/ARCHITECTURAL_PLAYBOOK/secoes/secao-01-identidade.md
  - _core/ARCHITECTURAL_PLAYBOOK/secoes/secao-02-estrutura-pastas-plugin.md
  - _core/ARCHITECTURAL_PLAYBOOK/secoes/secao-03-estrutura-pastas-projeto.md
  - _core/ARCHITECTURAL_PLAYBOOK/secoes/secao-04-fases-do-plugin.md
  - _core/ARCHITECTURAL_PLAYBOOK/secoes/secao-05-agentes-transversais.md
  - _core/ARCHITECTURAL_PLAYBOOK/secoes/secao-06-skills-mapeamento.md
  - _core/ARCHITECTURAL_PLAYBOOK/secoes/secao-07-grafo-orquestracao.md
  - _core/ARCHITECTURAL_PLAYBOOK/secoes/secao-08-decisoes-estrategicas.md
  - _core/ARCHITECTURAL_PLAYBOOK/secoes/secao-09-mcps-fallbacks.md
  - _core/ARCHITECTURAL_PLAYBOOK/secoes/secao-10-versionamento.md
  - _core/ARCHITECTURAL_PLAYBOOK/secoes/secao-11-auto-melhoria.md
  - _core/ARCHITECTURAL_PLAYBOOK/secoes/secao-12-principios-invioloaveis.md
  - _core/ARCHITECTURAL_PLAYBOOK/secoes/secao-13-referencia-cruzada.md
  - _core/ARCHITECTURAL_PLAYBOOK/secoes/secao-14-checklist-construcao.md
total_parts: 15
reading_contract: cohesive_index_of_set
---

# Playbook Arquitetural — Plugin Dimmy Dev (Índice)

**Versão:** 1.10.0
**Plugin atual:** 1.102.0
**Tipo:** Verdade arquitetural e estratégica do plugin — substrato fragmentado por P19
**Localização canônica:** `_core/ARCHITECTURAL_PLAYBOOK.md`
**Cohesive set ID:** `cs-architectural-playbook`

---

> ℹ️  **Este é um ÍNDICE de conjunto coeso (P19).** A verdade arquitetural completa do plugin está distribuída nas 15 seções abaixo. Capacidades de auto-melhoria e revisão (`self-improve`, `plugin-coherence-check`) DEVEM ler o conjunto coeso completo via `/brain-query cohesive ARCHITECTURAL_PLAYBOOK`. Substrato monolítico foi dividido em v1.2.2 para respeitar P17 (limite operacional de 20k tokens por substrato).

---

## 0. Contrato de Verdade — Playbook ↔ Briefing

Este Playbook é a **verdade técnica granular** do plugin. Ele é a fonte canônica para `self-improve` e para qualquer agente que precise navegar o esqueleto operacional (nomes de skills, agentes, schemas, paths, versões, regras de migração, contratos de edge no grafo). Toda alteração estrutural no plugin deve ser refletida aqui.

`_core/PLUGIN_BRIEFING.md` é o **briefing-mestre narrativo** do plugin — agnóstico à infraestrutura (não nomeia skills, agentes ou rotas técnicas), serve como contexto de sistema para todos os agentes durante operação. O briefing tem peso **zero para auto-melhoria** (não é input de `self-improve`), mas **sempre** deve ser atualizado quando a narrativa macro do plugin mudar (novas fases, novos princípios, mudanças no funcionamento das lentes, expansão de capacidades). Briefing dissonante do código produz agentes que descrevem um plugin que não é o que existe.

**Regra operacional:** alterar este Playbook sem propagar para o briefing-mestre é mudança incompleta, mesmo quando a alteração é puramente técnica — a narrativa macro deve refletir as capacidades reais do plugin, ainda que sem nomeá-las.

---

## Como ler este substrato

1. **Caminho rápido (capacidade que precisa de uma seção específica):** abra diretamente `_core/ARCHITECTURAL_PLAYBOOK/secoes/secao-NN-{slug}.md`. Cada seção declara o conjunto coeso completo no frontmatter para auditoria.
2. **Leitura completa (`self-improve`, `plugin-coherence-check`):** invoque `/brain-query cohesive ARCHITECTURAL_PLAYBOOK` e leia índice + 15 seções.
3. **Detecção de leitura parcial:** revisores comparam paths consumidos contra `cohesive_sets[cs-architectural-playbook]` no `_graph/index.yaml`. Mudanças estruturais propostas pelo `self-improve` que toquem em uma seção sem reler as cruzadas (notavelmente §0 contrato + §12 princípios + §13 referência cruzada) é finding `partial_substrate_read` severidade `critical`.

---

## 15 Seções

| § | Título | Arquivo |
|---|--------|---------|
| 0 | Contrato de Verdade — Playbook ↔ Briefing | [`secoes/secao-00-contrato-de-verdade.md`](ARCHITECTURAL_PLAYBOOK/secoes/secao-00-contrato-de-verdade.md) |
| 1 | Identidade do Plugin | [`secoes/secao-01-identidade.md`](ARCHITECTURAL_PLAYBOOK/secoes/secao-01-identidade.md) |
| 2 | Estrutura de Pastas do Plugin | [`secoes/secao-02-estrutura-pastas-plugin.md`](ARCHITECTURAL_PLAYBOOK/secoes/secao-02-estrutura-pastas-plugin.md) |
| 3 | Estrutura de Pastas do Projeto (criada pelo plugin) | [`secoes/secao-03-estrutura-pastas-projeto.md`](ARCHITECTURAL_PLAYBOOK/secoes/secao-03-estrutura-pastas-projeto.md) |
| 4 | Fases do Plugin — Orquestração Macro | [`secoes/secao-04-fases-do-plugin.md`](ARCHITECTURAL_PLAYBOOK/secoes/secao-04-fases-do-plugin.md) |
| 5 | Agentes Transversais | [`secoes/secao-05-agentes-transversais.md`](ARCHITECTURAL_PLAYBOOK/secoes/secao-05-agentes-transversais.md) |
| 6 | Skills — Mapeamento | [`secoes/secao-06-skills-mapeamento.md`](ARCHITECTURAL_PLAYBOOK/secoes/secao-06-skills-mapeamento.md) |
| 7 | Relação entre Agentes — Grafo de Orquestração | [`secoes/secao-07-grafo-orquestracao.md`](ARCHITECTURAL_PLAYBOOK/secoes/secao-07-grafo-orquestracao.md) |
| 8 | Decisões Estratégicas de Construção | [`secoes/secao-08-decisoes-estrategicas.md`](ARCHITECTURAL_PLAYBOOK/secoes/secao-08-decisoes-estrategicas.md) |
| 9 | MCPs e Fallbacks | [`secoes/secao-09-mcps-fallbacks.md`](ARCHITECTURAL_PLAYBOOK/secoes/secao-09-mcps-fallbacks.md) |
| 10 | Versionamento | [`secoes/secao-10-versionamento.md`](ARCHITECTURAL_PLAYBOOK/secoes/secao-10-versionamento.md) |
| 11 | Auto-Melhoria do Plugin | [`secoes/secao-11-auto-melhoria.md`](ARCHITECTURAL_PLAYBOOK/secoes/secao-11-auto-melhoria.md) |
| 12 | Princípios Invioláveis | [`secoes/secao-12-principios-invioloaveis.md`](ARCHITECTURAL_PLAYBOOK/secoes/secao-12-principios-invioloaveis.md) |
| 13 | Referência Cruzada — _core/ ↔ Plugin | [`secoes/secao-13-referencia-cruzada.md`](ARCHITECTURAL_PLAYBOOK/secoes/secao-13-referencia-cruzada.md) |
| 14 | Checklist de Construção do Plugin | [`secoes/secao-14-checklist-construcao.md`](ARCHITECTURAL_PLAYBOOK/secoes/secao-14-checklist-construcao.md) |

---

## Conjunto coeso (cs-architectural-playbook)

Total de fragmentos: **15** (uma seção por arquivo). Índice (este arquivo) referencia mas não conta como fragmento de leitura obrigatória — ele é navegação. A §0 também é replicada inline no topo do índice por ser contrato fundamental que rege toda manutenção do Playbook.

---

## Migração (v1.2.2 — P17 reflexivo)

- **Antes (v1.2.1 e anteriores):** arquivo monolítico de ~33k tokens em `_core/ARCHITECTURAL_PLAYBOOK.md`, violava P17 em ~63%.
- **Depois (v1.2.2+):** este índice + 15 fragmentos cohesivos. Conteúdo preservado integralmente.
- **Capacidades afetadas:** `self-improve` (precisa do conjunto completo — agora opera via brain-query), todos os agentes que citavam "ARCHITECTURAL_PLAYBOOK secao N" (a referência continua válida — vira o fragmento `secoes/secao-NN-{slug}.md`).

---

## Referências canônicas

- `_core/COHESIVE_FRAGMENTATION_PROTOCOL.md` — protocolo P19 completo.
- `CLAUDE.md` raiz — Princípio Inviolável 17, 18, 19.
- `_core/PLUGIN_BRIEFING.md` — briefing-mestre narrativo (par desta verdade técnica).
- `schemas/_graph/graph-snapshot-schema.md` — bloco `cohesive_sets`.
