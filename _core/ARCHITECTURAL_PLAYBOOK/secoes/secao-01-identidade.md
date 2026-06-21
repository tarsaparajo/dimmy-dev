---
parent: _core/ARCHITECTURAL_PLAYBOOK.md
split_axis: secoes
discriminator: secao-01-identidade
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

> ⚠️  **FRAGMENTO DE CONJUNTO COESO (P19)** — Este arquivo é uma parte do substrato fragmentado `_core/ARCHITECTURAL_PLAYBOOK.md` (eixo `secoes`, discriminador `secao-01-identidade`). Ele NÃO é autossuficiente. Para entender o Playbook como verdade arquitetural completa, leia o conjunto coeso via `/brain-query cohesive ARCHITECTURAL_PLAYBOOK` ou abra o índice em `_core/ARCHITECTURAL_PLAYBOOK.md` e siga os `must_read_together_with[]` listados no frontmatter.
>
> **Conjunto coeso:** índice + 15 seções (§0–§14) = 16 arquivos.


---

## 1. Identidade do Plugin

**Nome:** Dimmy Dev
**Slug:** `dimmy-dev`
**Natureza:** Plugin **multi-provider** (v1.29.0+) — opera nativamente em **Claude Code, OpenCode e Codex CLI** (os três providers de pleno direito; Codex co-primário). Sistema operacional de documentação, evolução arquitetural e implementação de código, operando como agente schema-driven e spec-driven. Opera como **harness completo** com: feedforward (cada fase alimenta a seguinte com artefatos estáveis), feedback (cada fase pode devolver à anterior ao detectar lacuna), separação de papéis (capacidades de captura, modelagem, decisão, especificação e implementação distintas), e autorregulação (ondas, gates e pipeline SDD se auto-verificam).
**Substrato universal (v1.29.0+):** o substrato gerado (Brain/App/`core/`/`_strategic/`) é lido nativamente por qualquer provider, byte-a-byte idêntico, em qualquer ordem de trânsito entre providers — um projeto iniciado em um provider continua em qualquer outro lendo o MESMO substrato. Os geradores materializam `AGENTS.md` (arquivo físico real) + `CLAUDE.md` (symlink relativo) por location. Doutrina canônica em `_core/SUBSTRATE_FILENAME_PROTOCOL.md`.
**Engine bundlada + owner-identity (v1.29.1+):** a engine `global-plugins` 0.8.1 é **bundlada** no plugin (`engine/` + `adapters/` + `scripts/`), tornando-o auto-suficiente e portável (sem path absoluto de cache); a invocação OpenCode/Codex é **namespaced** (`/dimmy-dev-<cmd>`, prefixo `[dimmy-dev]` nas descrições, agrupamento `### dimmy-dev` no `AGENTS.md` do Codex) para evitar colisão. Sem mudança de substrato, sem migração.
**Entrada:** Briefing em linguagem natural
**Saída:** Projeto modelado, especificado, implementado e evoluível — com fonte da verdade documental pareada com código executável.

---
