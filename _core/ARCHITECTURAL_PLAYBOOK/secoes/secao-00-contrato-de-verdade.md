---
parent: _core/ARCHITECTURAL_PLAYBOOK.md
split_axis: secoes
discriminator: secao-00-contrato-de-verdade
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

> ⚠️  **FRAGMENTO DE CONJUNTO COESO (P19)** — Este arquivo é uma parte do substrato fragmentado `_core/ARCHITECTURAL_PLAYBOOK.md` (eixo `secoes`, discriminador `secao-00-contrato-de-verdade`). Ele NÃO é autossuficiente. Para entender o Playbook como verdade arquitetural completa, leia o conjunto coeso via `/brain-query cohesive ARCHITECTURAL_PLAYBOOK` ou abra o índice em `_core/ARCHITECTURAL_PLAYBOOK.md` e siga os `must_read_together_with[]` listados no frontmatter.
>
> **Conjunto coeso:** índice + 15 seções (§0–§14) = 16 arquivos.


---

## 0. Contrato de Verdade — Playbook ↔ Briefing

Este Playbook é a **verdade técnica granular** do plugin. Ele é a fonte canônica para `self-improve` e para qualquer agente que precise navegar o esqueleto operacional (nomes de skills, agentes, schemas, paths, versões, regras de migração, contratos de edge no grafo). Toda alteração estrutural no plugin deve ser refletida aqui.

`_core/PLUGIN_BRIEFING.md` é o **briefing-mestre narrativo** do plugin — agnóstico à infraestrutura (não nomeia skills, agentes ou rotas técnicas), serve como contexto de sistema para todos os agentes durante operação. O briefing tem peso **zero para auto-melhoria** (não é input de `self-improve`), mas **sempre** deve ser atualizado quando a narrativa macro do plugin mudar (novas fases, novos princípios, mudanças no funcionamento das lentes, expansão de capacidades). Briefing dissonante do código produz agentes que descrevem um plugin que não é o que existe.

**Regra operacional:** alterar este Playbook sem propagar para o briefing-mestre é mudança incompleta, mesmo quando a alteração é puramente técnica — a narrativa macro deve refletir as capacidades reais do plugin, ainda que sem nomeá-las.

---
