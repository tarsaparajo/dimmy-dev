---
parent: _core/MODELING_FRAMEWORK.md
split_axis: lentes
discriminator: lens-01-domain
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

> ⚠️  **FRAGMENTO DE CONJUNTO COESO (P19)** — Este arquivo é uma parte do substrato fragmentado `_core/MODELING_FRAMEWORK.md` (eixo `lentes`, discriminador `lens-01-domain`). Ele NÃO é autossuficiente. Para entender o substrato corretamente, leia o conjunto coeso completo via `/brain-query cohesive MODELING_FRAMEWORK` ou abra o índice em `_core/MODELING_FRAMEWORK.md` e siga os `must_read_together_with[]` listados no frontmatter.
>
> **Conjunto coeso:** índice + preâmbulo + 31 lentes + 2 posfácios = 35 arquivos.

> ⚠️  **DEPRECATED em v1.13.0 — Superseded pelo MODELING_PORTAL.**
>
> Esta lente foi materializada em **dois artefatos canonicos** no Portal:
> - `_core/MODELING_PORTAL/core/lens-01-domain/taxonomy.md` (termos taxonomicos + filosofia + heuristicas + bibliografia + ferramentas + anti-padroes)
> - `_core/MODELING_PORTAL/core/lens-01-domain/axis-cross.md` (eixos + 7 arquetipos + regras invalidas R1-RN + heuristicas de calibracao)
>
> Eixos canonicos de decisao consolidados em `_core/DECISION_AXES_BY_LENS.md` (secao desta lente).
>
> Este arquivo e preservado para referencia historica e source-of-truth da narrativa original. Detalhes em `_core/MODELING_FRAMEWORK/DEPRECATED.md`. Sunset planejado para v2.0.0.


---

## 1) Modelagem de Domínio
Baseada em **Domain-Driven Design**. Modela os conceitos centrais do negócio: entidades, value objects, agregados com suas raízes e invariantes, domain services, policies de domínio, eventos de domínio, bounded contexts e seus relacionamentos (context map com upstream/downstream, conformist, shared kernel, customer-supplier), anti-corruption layers entre contextos, regras de domínio e linguagem ubíqua compartilhada entre negócio e engenharia. Distingue **DDD estratégico** (classificação de subdomínios em core, supporting e generic para decidir onde investir engenharia própria vs onde adotar solução pronta; desenho de bounded contexts como unidades de autonomia linguística, organizacional e técnica; context map expondo relações de poder entre contextos) de **DDD tático** (padrões dentro de um contexto: agregados, repositórios, fábricas, domain services, specifications, eventos). Trata **Event Storming** e **Domain Storytelling** como técnicas colaborativas de descoberta, mapeando eventos de negócio, comandos, atores, políticas, read models e hotspots de dúvida ao longo de uma linha do tempo — o output alimenta diretamente o item 11 (Eventos e Causalidade), o item 22 (Sistemas, que usa os bounded contexts como subsistemas), o item 4 (Comportamento, via políticas) e o item 20 (Governança, via ownership por contexto). Reconhece a **Lei de Conway** como restrição bidirecional — a estrutura de times tende a espelhar a estrutura de bounded contexts, o que exige coerência consciente entre modelagem de domínio e desenho organizacional. A linguagem ubíqua é materializada em glossários vivos por contexto, em nomes de tabelas, classes, endpoints, eventos e UI strings, evitando que tradução silenciosa entre termos técnicos e de negócio introduza ambiguidade.

**Eixos de Decisão.** Adoção de DDD (sim integral / DDD leve apenas onde justifica / sem DDD para domínios CRUD-simples). Granularidade de bounded contexts (poucos contextos coarse-grained / muitos contextos fine-grained / por domínio de negócio / por capability). Padrão de relacionamento entre contextos (shared kernel / customer-supplier / conformist / partnership / anti-corruption layer obrigatório em todas as fronteiras). Técnica de descoberta predominante (Event Storming colaborativo / Domain Storytelling / análise de documentação / engenharia reversa de sistema legado via T2M, ligação com item 10). Materialização da linguagem ubíqua (glossário vivo por contexto / convenção de nomenclatura imposta por linter / DSL formal por contexto, ligação com item 10). Estratégia de evolução do modelo (refatoração contínua / versionamento explícito de modelo / branching de contexto durante migração).
