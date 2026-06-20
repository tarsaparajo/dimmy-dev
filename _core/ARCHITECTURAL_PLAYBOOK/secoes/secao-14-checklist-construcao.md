---
parent: _core/ARCHITECTURAL_PLAYBOOK.md
split_axis: secoes
discriminator: secao-14-checklist-construcao
reading_contract: fragment_of_cohesive_set
cohesive_set_id: cs-architectural-playbook
must_read_together_with:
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
---

> ⚠️  **FRAGMENTO DE CONJUNTO COESO (P19)** — Este arquivo é uma parte do substrato fragmentado `_core/ARCHITECTURAL_PLAYBOOK.md` (eixo `secoes`, discriminador `secao-14-checklist-construcao`). Ele NÃO é autossuficiente. Para entender o Playbook como verdade arquitetural completa, leia o conjunto coeso via `/brain-query cohesive ARCHITECTURAL_PLAYBOOK` ou abra o índice em `_core/ARCHITECTURAL_PLAYBOOK.md` e siga os `must_read_together_with[]` listados no frontmatter.
>
> **Conjunto coeso:** índice + 15 seções (§0–§14) = 16 arquivos.


---

## 14. Checklist de Construção do Plugin

Este playbook é o ponto de partida para construir o plugin. A sequência de construção recomendada:

1. **`.claude-plugin/plugin.json`** — Manifesto com nome, slug, versão, lista de skills e agentes.
2. **CLAUDE.md do plugin** — Instruções para Claude Code reconhecer e operar o plugin.
3. **Schemas** — Todos os schemas de saída estruturada (briefing, **32 lentes** v1.23.0+, gates, SDD, project, plugin).
4. **Templates** — Templates de documentos para Brain e App.
5. **Agentes de Briefing** — Os 4 agentes com lógica de ingestão, foresight, radar, resolver.
6. **Agentes de Modeling** — Os **32 agentes de lente** (v1.23.0+) + 2 agentes de gate + phase-2-orchestrator. **Cada agente de lente consulta canonicamente o MODELING_PORTAL (`_core/MODELING_PORTAL/core/lens-NN-{slug}/{taxonomy,axis-cross}.md` — fonte canonica v1.13.0+) e o DAG (`_core/DECISION_AXES_BY_LENS.md`). O substrato legado `MODELING_FRAMEWORK.md` foi DEPRECATED em v1.13.0 (sunset em v2.0.0). Agentes de lente (v1.24.0+) consomem skills protocolares canonicas (`harness-9-dimensions`, `harness-integration-planes`, `agent-evaluation-protocol`) quando aplicaveis ao escopo da lente — alem do Portal + DAG.**
7. **Agentes de SDD** — Os 4 agentes com lógica do Pipeline SDD.
8. **Agentes de Implementing** — Os 5 agentes de implementação + 2 de QA.
9. **Agentes de Evolving** — Os 3 agentes de evolução.
10. **Agentes Transversais** — brain-map, claude-md-generator, git-ops, gap-radar, self-improve, project-init.
11. **Skills** — Todas as skills com mapeamento para agentes.
12. **README.md, CHANGELOG.md, GUIDE.md** — Documentação pública.
13. **Testes** — Validação do plugin.

---

*Este playbook é a verdade arquitetural e estratégica do plugin Dimmy Dev. Toda alteração no plugin deve ser refletida aqui. Toda construção do plugin parte daqui.*
