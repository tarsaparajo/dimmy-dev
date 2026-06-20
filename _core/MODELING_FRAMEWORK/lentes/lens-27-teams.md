---
parent: _core/MODELING_FRAMEWORK.md
split_axis: lentes
discriminator: lens-27-teams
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

> ⚠️  **FRAGMENTO DE CONJUNTO COESO (P19)** — Este arquivo é uma parte do substrato fragmentado `_core/MODELING_FRAMEWORK.md` (eixo `lentes`, discriminador `lens-27-teams`). Ele NÃO é autossuficiente. Para entender o substrato corretamente, leia o conjunto coeso completo via `/brain-query cohesive MODELING_FRAMEWORK` ou abra o índice em `_core/MODELING_FRAMEWORK.md` e siga os `must_read_together_with[]` listados no frontmatter.
>
> **Conjunto coeso:** índice + preâmbulo + 31 lentes + 2 posfácios = 35 arquivos.

> ⚠️  **DEPRECATED em v1.13.0 — Superseded pelo MODELING_PORTAL.**
>
> Esta lente foi materializada em **dois artefatos canonicos** no Portal:
> - `_core/MODELING_PORTAL/core/lens-27-teams/taxonomy.md` (termos taxonomicos + filosofia + heuristicas + bibliografia + ferramentas + anti-padroes)
> - `_core/MODELING_PORTAL/core/lens-27-teams/axis-cross.md` (eixos + 7 arquetipos + regras invalidas R1-RN + heuristicas de calibracao)
>
> Eixos canonicos de decisao consolidados em `_core/DECISION_AXES_BY_LENS.md` (secao desta lente).
>
> Este arquivo e preservado para referencia historica e source-of-truth da narrativa original. Detalhes em `_core/MODELING_FRAMEWORK/DEPRECATED.md`. Sunset planejado para v2.0.0.


---

## 27) Modelagem de Times e Topologia Organizacional
Modela a arquitetura humana do sistema, reconhecendo que a estrutura de times é a maior variável arquitetural não-técnica — e, pela Lei de Conway, uma das mais determinantes. Adota vocabulário de **Team Topologies** para classificar times por tipo e intenção: **stream-aligned teams** (times responsáveis por um fluxo de valor end-to-end, com autonomia sobre um bounded context ou produto); **platform teams** (times que constroem plataforma interna consumida por stream-aligned teams, tratando-a como produto com usuários, SLA, roadmap e DX deliberada); **enabling teams** (times especialistas transitórios que transferem capacidade para stream-aligned teams — por exemplo, time de SRE ajudando um squad a adotar observabilidade — e se retiram quando a capacidade está internalizada); **complicated-subsystem teams** (times dedicados a subsistemas que exigem expertise profunda e rara — motor de machine learning, engine de cálculo fiscal, infraestrutura criptográfica). Modela as **três modalidades de interação** entre times — **collaboration** (dois times trabalham juntos em problema ambíguo por período definido), **X-as-a-service** (um time consome o output de outro via contrato bem definido sem ficar acoplado à implementação), **facilitating** (um time ajuda outro a aprender, sem produzir código em conjunto) — e trata a modalidade como decisão consciente que evolui conforme o problema amadurece. Gerencia **cognitive load por time** como restrição de capacidade explícita (intrinsic, extraneous, germane): um time não deve ser responsável por mais domínios, tecnologias e sistemas do que seu tamanho e composição suportam, sob pena de virar gargalo, cometer erros ou queimar pessoas. Define **ownership maps** explícitos (qual time é dono de qual serviço, qual repositório, qual bounded context, qual on-call) com política contra zonas cinzentas e órfãs, e **API contracts entre times como contratos sociais** (SLA, deprecation policy, canais de comunicação, processo de breaking change) tão importantes quanto contratos técnicos. Inclui **inner source** (práticas de open source dentro da empresa — PRs entre times, ownership compartilhado de ferramentas comuns) e **RFC process** (propostas arquiteturais discutidas por escrito antes de implementação, com carimbo de ADR quando aprovadas — ligação com item 18). Modela o **deliberate reorg** como intervenção arquitetural: mudanças na estrutura de times alteram o que é fácil e o que é difícil construir (fusões de times consolidam, divisões especializam, criação de platform team extrai responsabilidade). Alimenta Domínio (item 1, com bounded contexts alinhados a times), Sistemas (item 22, com decomposição refletindo organização), Acoplamento (item 14, com deploy independence como propriedade desejável) e Governança (item 20, com RACI e ownership formalizado).

**Eixos de Decisão.** Adoção de Team Topologies (informal / vocabulário adotado / + classificação explícita por time / + revisão periódica de tipos). Modalidades de interação (informal / declaradas por par de times / + revisão por evolução do problema). Cognitive load (não gerenciado / monitorado em retros / + cap formal por número de domínios/tecnologias por time). Ownership maps (informal / em wiki / em arquivo versionado no repo / + on-call rotation por componente). Inner source (não / encorajado / + processo formal de PR cross-team / + ownership compartilhado de ferramentas). RFC process (não / informal / formal com aprovadores nomeados / + linkado a ADRs do item 18). Postura sobre reorgs (reativa — quando dói / proativa — alinhamento periódico com domínio / como intervenção deliberada — reorg para habilitar mudança arquitetural).
