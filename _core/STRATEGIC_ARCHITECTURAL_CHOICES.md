---
substrate_status: cohesive_index
cohesive_set_id: cs-strategic-architectural-choices
split_axis: camadas
parts:
  - _core/STRATEGIC_ARCHITECTURAL_CHOICES/camadas/layer-01-estilo-macro.md
  - _core/STRATEGIC_ARCHITECTURAL_CHOICES/camadas/layer-02-composicao-produto.md
  - _core/STRATEGIC_ARCHITECTURAL_CHOICES/camadas/layer-03-organizacao-dominio.md
  - _core/STRATEGIC_ARCHITECTURAL_CHOICES/camadas/layer-04-backend-aplicacao.md
  - _core/STRATEGIC_ARCHITECTURAL_CHOICES/camadas/layer-05-frontend-experiencia.md
  - _core/STRATEGIC_ARCHITECTURAL_CHOICES/camadas/layer-06-dados-persistencia.md
  - _core/STRATEGIC_ARCHITECTURAL_CHOICES/camadas/layer-07-eventos-mensagens.md
  - _core/STRATEGIC_ARCHITECTURAL_CHOICES/camadas/layer-08-infra-deploy.md
  - _core/STRATEGIC_ARCHITECTURAL_CHOICES/camadas/layer-09-multi-tenant.md
  - _core/STRATEGIC_ARCHITECTURAL_CHOICES/camadas/layer-10-seguranca-governanca.md
  - _core/STRATEGIC_ARCHITECTURAL_CHOICES/camadas/layer-11-superficies-cliente.md
  - _core/STRATEGIC_ARCHITECTURAL_CHOICES/camadas/layer-12-ai-agentic.md
  - _core/STRATEGIC_ARCHITECTURAL_CHOICES/camadas/layer-13-organizacao-codigo.md
  - _core/STRATEGIC_ARCHITECTURAL_CHOICES/camadas/layer-14-decisoes-transversais.md
  - _core/STRATEGIC_ARCHITECTURAL_CHOICES/sintese-horizontal-e-casos.md
total_parts: 15
reading_contract: cohesive_index_of_set
---

# Escolhas Estratégicas Arquiteturais — Índice

**Versão:** 1.2.2
**Tipo:** Verdade arquitetural estratégica das 14 camadas — substrato fragmentado por P19
**Localização canônica:** `_core/STRATEGIC_ARCHITECTURAL_CHOICES.md`
**Cohesive set ID:** `cs-strategic-architectural-choices`
**Consumidor primário:** `architecture-gate` (lê o conjunto coeso completo para congelar a forma do sistema entre Onda 1 e Onda 2)

---

> ℹ️  **Este é um ÍNDICE de conjunto coeso (P19).** As 14 camadas estratégicas estão fragmentadas para respeitar P17. O `architecture-gate` lê o conjunto coeso completo via `/brain-query cohesive STRATEGIC_ARCHITECTURAL_CHOICES` antes de produzir os ADRs do gate. Substrato monolítico foi dividido em v1.2.2.

---

## Como ler este substrato

1. **Caminho rápido (capacidade que toca uma camada específica):** abra diretamente `_core/STRATEGIC_ARCHITECTURAL_CHOICES/camadas/layer-NN-{slug}.md`. Cada camada declara o conjunto coeso completo no frontmatter.
2. **Leitura completa (`architecture-gate`):** invoque `/brain-query cohesive STRATEGIC_ARCHITECTURAL_CHOICES` e leia todas as 14 camadas + síntese.
3. **Detecção de leitura parcial:** o `architecture-gate` deve declarar `evidence.cohesive_set_consumed: cs-strategic-architectural-choices` em seu output. Produzir ADR de gate sem ter lido as 14 camadas é finding `partial_substrate_read` severidade `critical`.

---

## Estrutura

### Parte I — Camadas originais (1–10)

| § | Camada | Arquivo |
|---|--------|---------|
| 1 | Estilo Macro de Arquitetura | [`camadas/layer-01-estilo-macro.md`](STRATEGIC_ARCHITECTURAL_CHOICES/camadas/layer-01-estilo-macro.md) |
| 2 | Modelo de Composição de Produto | [`camadas/layer-02-composicao-produto.md`](STRATEGIC_ARCHITECTURAL_CHOICES/camadas/layer-02-composicao-produto.md) |
| 3 | Organização de Domínio | [`camadas/layer-03-organizacao-dominio.md`](STRATEGIC_ARCHITECTURAL_CHOICES/camadas/layer-03-organizacao-dominio.md) |
| 4 | Backend e Aplicação | [`camadas/layer-04-backend-aplicacao.md`](STRATEGIC_ARCHITECTURAL_CHOICES/camadas/layer-04-backend-aplicacao.md) |
| 5 | Frontend e Experiência | [`camadas/layer-05-frontend-experiencia.md`](STRATEGIC_ARCHITECTURAL_CHOICES/camadas/layer-05-frontend-experiencia.md) |
| 6 | Dados e Persistência | [`camadas/layer-06-dados-persistencia.md`](STRATEGIC_ARCHITECTURAL_CHOICES/camadas/layer-06-dados-persistencia.md) |
| 7 | Eventos, Mensagens e Integrações | [`camadas/layer-07-eventos-mensagens.md`](STRATEGIC_ARCHITECTURAL_CHOICES/camadas/layer-07-eventos-mensagens.md) |
| 8 | Infraestrutura e Deploy | [`camadas/layer-08-infra-deploy.md`](STRATEGIC_ARCHITECTURAL_CHOICES/camadas/layer-08-infra-deploy.md) |
| 9 | Multi-Tenant e Produto SaaS | [`camadas/layer-09-multi-tenant.md`](STRATEGIC_ARCHITECTURAL_CHOICES/camadas/layer-09-multi-tenant.md) |
| 10 | Segurança, Governança e Confiabilidade | [`camadas/layer-10-seguranca-governanca.md`](STRATEGIC_ARCHITECTURAL_CHOICES/camadas/layer-10-seguranca-governanca.md) |

### Parte II — Camadas adicionais (11–14)

| § | Camada | Arquivo |
|---|--------|---------|
| 11 | Superfícies de Cliente, Distribuição e Ciclo de Vida | [`camadas/layer-11-superficies-cliente.md`](STRATEGIC_ARCHITECTURAL_CHOICES/camadas/layer-11-superficies-cliente.md) |
| 12 | AI e Agentic Architecture | [`camadas/layer-12-ai-agentic.md`](STRATEGIC_ARCHITECTURAL_CHOICES/camadas/layer-12-ai-agentic.md) |
| 13 | Organização de Código | [`camadas/layer-13-organizacao-codigo.md`](STRATEGIC_ARCHITECTURAL_CHOICES/camadas/layer-13-organizacao-codigo.md) |
| 14 | Decisões Transversais entre Superfícies | [`camadas/layer-14-decisoes-transversais.md`](STRATEGIC_ARCHITECTURAL_CHOICES/camadas/layer-14-decisoes-transversais.md) |

### Síntese e casos canônicos

- [Visão horizontal consolidada + leitura estratégica + combinações + regra prática](_core/STRATEGIC_ARCHITECTURAL_CHOICES/sintese-horizontal-e-casos.md) — agrega "Visão Horizontal Consolidada", "Leitura Estratégica", "Combinações Estratégicas Comuns" e "Regra prática" do substrato original.

---

## Conjunto coeso (cs-strategic-architectural-choices)

Total de fragmentos: **15** (14 camadas + 1 síntese). Índice (este arquivo) é navegação.

---

## Migração (v1.2.2 — P17 reflexivo)

- **Antes (v1.2.1 e anteriores):** arquivo monolítico de ~20.5k tokens em `_core/STRATEGIC_ARCHITECTURAL_CHOICES.md`, violava P17 marginalmente. Camada 11 (superfícies, ~180 linhas) e camada 12 (AI/agentic, ~55 linhas) puxavam o tamanho.
- **Depois (v1.2.2+):** este índice + 15 fragmentos cohesivos. Conteúdo preservado integralmente.
- **Capacidade afetada (única):** `architecture-gate` — referência atualizada para ler o conjunto coeso. ADRs já produzidos em projetos pré-v1.2.2 não são afetados (referenciam camadas pelo número, ex.: "Layer 1 — Estilo Macro").

---

## Referências canônicas

- `_core/COHESIVE_FRAGMENTATION_PROTOCOL.md` — protocolo P19 completo.
- `CLAUDE.md` raiz — Princípio Inviolável 17, 18, 19.
- `agents/modeling/gate-architecture/architecture-gate.md` — consumidor primário deste substrato.
- `schemas/_graph/graph-snapshot-schema.md` — bloco `cohesive_sets`.
