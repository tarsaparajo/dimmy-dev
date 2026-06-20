---
parent: _core/MODELING_FRAMEWORK.md
split_axis: lentes
discriminator: lens-22-systems
reading_contract: fragment_of_cohesive_set
cohesive_set_id: cs-modeling-framework
must_read_together_with:
  - _core/MODELING_FRAMEWORK/preambulo/fluxo-de-dados-e-particao.md
  - _core/MODELING_FRAMEWORK/lentes/lens-01-domain.md
  - _core/MODELING_FRAMEWORK/lentes/lens-02-requirements.md
  - _core/MODELING_FRAMEWORK/lentes/lens-03-data.md
  - _core/MODELING_FRAMEWORK/lentes/lens-04-behavior.md
  - _core/MODELING_FRAMEWORK/lentes/lens-05-experience.md
  - _core/MODELING_FRAMEWORK/lentes/lens-06-ui-macro.md
  - _core/MODELING_FRAMEWORK/lentes/lens-07-components.md
  - _core/MODELING_FRAMEWORK/lentes/lens-08-tests.md
  - _core/MODELING_FRAMEWORK/lentes/lens-09-variability.md
  - _core/MODELING_FRAMEWORK/lentes/lens-10-structural.md
  - _core/MODELING_FRAMEWORK/lentes/lens-11-events.md
  - _core/MODELING_FRAMEWORK/lentes/lens-12-integrations.md
  - _core/MODELING_FRAMEWORK/lentes/lens-13-orchestration.md
  - _core/MODELING_FRAMEWORK/lentes/lens-14-coupling.md
  - _core/MODELING_FRAMEWORK/lentes/lens-15-opportunities.md
  - _core/MODELING_FRAMEWORK/lentes/lens-16-risks.md
  - _core/MODELING_FRAMEWORK/lentes/lens-17-observability.md
  - _core/MODELING_FRAMEWORK/lentes/lens-18-evolution.md
  - _core/MODELING_FRAMEWORK/lentes/lens-19-cost.md
  - _core/MODELING_FRAMEWORK/lentes/lens-20-governance.md
  - _core/MODELING_FRAMEWORK/lentes/lens-21-harness.md
  - _core/MODELING_FRAMEWORK/lentes/lens-22-systems.md
  - _core/MODELING_FRAMEWORK/lentes/lens-23-platform.md
  - _core/MODELING_FRAMEWORK/lentes/lens-24-positioning.md
  - _core/MODELING_FRAMEWORK/lentes/lens-25-release.md
  - _core/MODELING_FRAMEWORK/lentes/lens-26-analytics.md
  - _core/MODELING_FRAMEWORK/lentes/lens-27-teams.md
  - _core/MODELING_FRAMEWORK/lentes/lens-28-privacy.md
  - _core/MODELING_FRAMEWORK/lentes/lens-29-content.md
  - _core/MODELING_FRAMEWORK/lentes/lens-30-support.md
  - _core/MODELING_FRAMEWORK/lentes/lens-31-surfaces.md
  - _core/MODELING_FRAMEWORK/posfacio-camada-meta.md
  - _core/MODELING_FRAMEWORK/posfacio-gates.md
---

> ⚠️  **FRAGMENTO DE CONJUNTO COESO (P19)** — Este arquivo é uma parte do substrato fragmentado `_core/MODELING_FRAMEWORK.md` (eixo `lentes`, discriminador `lens-22-systems`). Ele NÃO é autossuficiente. Para entender o substrato corretamente, leia o conjunto coeso completo via `/brain-query cohesive MODELING_FRAMEWORK` ou abra o índice em `_core/MODELING_FRAMEWORK.md` e siga os `must_read_together_with[]` listados no frontmatter.
>
> **Conjunto coeso:** índice + preâmbulo + 31 lentes + 2 posfácios = 35 arquivos.

> ⚠️  **DEPRECATED em v1.13.0 — Superseded pelo MODELING_PORTAL.**
>
> Esta lente foi materializada em **dois artefatos canonicos** no Portal:
> - `_core/MODELING_PORTAL/core/lens-22-systems/taxonomy.md` (termos taxonomicos + filosofia + heuristicas + bibliografia + ferramentas + anti-padroes)
> - `_core/MODELING_PORTAL/core/lens-22-systems/axis-cross.md` (eixos + 7 arquetipos + regras invalidas R1-RN + heuristicas de calibracao)
>
> Eixos canonicos de decisao consolidados em `_core/DECISION_AXES_BY_LENS.md` (secao desta lente).
>
> Este arquivo e preservado para referencia historica e source-of-truth da narrativa original. Detalhes em `_core/MODELING_FRAMEWORK/DEPRECATED.md`. Sunset planejado para v2.0.0.


---

## 22) Modelagem de Sistemas (Arquitetura de Referência)
Baseada em **Systems Thinking** e **System-of-Systems Architecture**. Modela o sistema como artefato concreto integrado: fronteiras do sistema (o que está dentro, o que está fora, o que atravessa), subsistemas e sua composição, topologia geral (monólito, modular monolith, microsserviços, **arquiteturas Composable/MACH com PBCs best-of-breed**, híbrido, edge, serverless-first), fluxos críticos end-to-end que atravessam múltiplos bounded contexts, fluxos de energia do sistema (dados em nível sistêmico, requisições, eventos, dinheiro, decisões, atenção humana), loops de feedback (reforçadores e balanceadores), efeitos emergentes que não existem em nenhuma parte isolada, propriedades sistêmicas (resiliência, antifragilidade, elasticidade, degradação graciosa), pontos de alavancagem onde pequenas mudanças produzem grandes efeitos, capacidade e limites de escala (vertical, horizontal, geográfico, organizacional), dependências externas estruturais (cloud, CDN, DNS, provedores críticos), modos de falha sistêmica vs falhas locais, acoplamento entre evolução do software e evolução da organização (Lei de Conway) e desenho da arquitetura de referência que serve de norte concreto para as demais modelagens. Reconhece que a escolha de topologia é também uma escolha de **estilo arquitetural** — MACH (Microservices, API-first, Cloud-native, Headless) é uma posição que impõe coerência transversal entre itens 6 (UI Macro headless), 12 (Integrações API-first), 14 (Acoplamento composable) e 23 (Plataforma cloud-native), e precisa ser assumida como conjunto, não como escolha isolada por componente.

**Eixos de Decisão.** Topologia macro (monolito clássico / monolito modular / Service-Based Architecture / microsserviços / serverless-first / híbrido — monolito modular + microsserviços específicos / Composable/MACH). Decomposição predominante (por camada técnica / por domínio / por capability / por team boundary, ligação com item 27). Postura sobre fronteiras (fronteiras lógicas em código / fronteiras lógicas + linter / fronteiras físicas — deployables separados). Estratégia multi-região (single-região / multi-região ativo-passivo / multi-região ativo-ativo). Resiliência alvo (best-effort / SLOs por serviço / chaos engineering em staging / chaos engineering em produção). Modelo de degradação (sem degradação graciosa — falha total / degradação por feature flag / degradação automática por circuit breaker / degradação com fallback de provider). Postura sobre Lei de Conway (ignorada / reconhecida ad hoc / decomposição alinhada explicitamente com Times — item 27 / reorgs deliberados como intervenção arquitetural). Reconhecimento de estilo arquitetural (sem estilo declarado / estilo declarado mas não verificado / estilo declarado e verificado por fitness functions). decomposição multi-superfície (sistema único servindo todas as superfícies / sistemas dedicados por superfície / sistema central + adaptadores por superfície via BFF, ligação com itens 4 e 31).
