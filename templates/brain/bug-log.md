# Template: Log de Bugs/Fixes
# Localização: {project-slug}-brain/evolution/bug-log.md
# Schema: schemas/project/bug-log-schema.md

---
id: bug-log
version: "0.1.0"
project_slug: "{project-slug}"
last_updated: "{ISO-8601}"
total_entries: 0

# Lastro de track ativa (Princípio 11). Cada entrada tambem registra a sua propria
# active_track no momento do bug; este bloco aqui e o estado corrente do header.
active_track:
  type: trunk             # trunk | branch
  branch_slug: null

# Fontes (geralmente vazio para bug-log; bugs vem do mundo, nao do Brain)
sources: []

# Consumidores (lentes/specs atualizadas via Rota 4 — back-filled pelo brain-map)
consumers: []

# Edges manuais — cada bug pode declarar invalidates/derived_from de artefatos
# do Brain afetados pela causa-raiz, alimentando o grafo de propagacao Code -> Brain.
manual_edges: []
# Exemplo:
#   - to: "modeling/wave-2/lens-04-behavior.md#cenario-checkout-falha-pix"
#     type: derived_from
#     rationale: "BUG-042 revelou que o cenario nao previa fallback de PIX indisponivel"
#     target_section: "#cenario-checkout-falha-pix"
---

## Entradas

<!-- Append-only. Cada entrada segue o formato abaixo: -->

<!--
### BUG-{NNN}

**Data:** {ISO-8601}
**Severidade:** critical | high | medium | low
**Status:** open | investigating | fixing | fixed | verified | wont_fix
**Active track:** trunk | branch ({slug se branch})

**Descricao:** ...
**Passos para reproduzir:** ...
**Comportamento esperado:** ...
**Comportamento observado:** ...

**Causa-raiz:** ...
**Categoria:** logic | data | integration | concurrency | config | dependency | design | stochastic | spec_divergence | other

**Fix:**
- Descricao: ...
- Arquivos alterados: ...
- Testes adicionados: ...
- Commit: ...
- PR: ...

**Impacto no Brain:**
- Lente afetada: ...
- Atualizacao necessaria: sim/nao
- Artefato atualizado: ...
- Rota de propagacao: route-4

**Relacionados:**
- Delivery: ...
- Task: ...
- Regressao de: ...
-->
