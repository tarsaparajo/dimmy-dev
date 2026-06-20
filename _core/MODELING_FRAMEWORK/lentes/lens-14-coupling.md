---
parent: _core/MODELING_FRAMEWORK.md
split_axis: lentes
discriminator: lens-14-coupling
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

> ⚠️  **FRAGMENTO DE CONJUNTO COESO (P19)** — Este arquivo é uma parte do substrato fragmentado `_core/MODELING_FRAMEWORK.md` (eixo `lentes`, discriminador `lens-14-coupling`). Ele NÃO é autossuficiente. Para entender o substrato corretamente, leia o conjunto coeso completo via `/brain-query cohesive MODELING_FRAMEWORK` ou abra o índice em `_core/MODELING_FRAMEWORK.md` e siga os `must_read_together_with[]` listados no frontmatter.
>
> **Conjunto coeso:** índice + preâmbulo + 31 lentes + 2 posfácios = 35 arquivos.

> ⚠️  **DEPRECATED em v1.13.0 — Superseded pelo MODELING_PORTAL.**
>
> Esta lente foi materializada em **dois artefatos canonicos** no Portal:
> - `_core/MODELING_PORTAL/core/lens-14-coupling/taxonomy.md` (termos taxonomicos + filosofia + heuristicas + bibliografia + ferramentas + anti-padroes)
> - `_core/MODELING_PORTAL/core/lens-14-coupling/axis-cross.md` (eixos + 7 arquetipos + regras invalidas R1-RN + heuristicas de calibracao)
>
> Eixos canonicos de decisao consolidados em `_core/DECISION_AXES_BY_LENS.md` (secao desta lente).
>
> Este arquivo e preservado para referencia historica e source-of-truth da narrativa original. Detalhes em `_core/MODELING_FRAMEWORK/DEPRECATED.md`. Sunset planejado para v2.0.0.


---

## 14) Modelagem de Acoplamento
Modela dependências entre módulos, serviços, domínios, banco, front-end, back-end, agentes e integrações; classifica tipos de acoplamento (temporal, de dados, comportamental, deploy-time, runtime, estrutural via shared database, semântico via linguagem compartilhada), direcionalidade das dependências, blast radius (o que cai junto se algo falhar), pontos de risco por dependência forte e estratégias de desacoplamento (eventos, adapters, feature toggles, anti-corruption layers, ports and adapters / hexagonal). Aplica **Dependency Inversion no nível sistêmico** — módulos de alto nível (domínio, casos de uso) não devem depender de módulos de baixo nível (infra, provedores); ambos dependem de abstrações, materializadas em interfaces, ports ou contratos. Identifica padrões de acoplamento problemáticos: **shared database** como anti-pattern quando múltiplos serviços escrevem no mesmo schema sem coordenação (cada serviço deveria possuir seu storage ou ter contratos claros sobre quem pode ler/escrever o quê); **distributed monolith** em que serviços são fisicamente separados mas deploy-coupled, dado-coupled e release-coupled, combinando o pior dos dois mundos; **chatty interfaces** que exigem N chamadas para completar uma operação de negócio, aumentando latência e blast radius. Modela também o sentido de **fan-out/fan-in** (quantos consumidores dependem de um produtor, quantos produtores alimentam um consumidor) como indicador de fragilidade sistêmica e candidato a introdução de buffer, broker ou anti-corruption layer. Reconhece **arquiteturas Composable / MACH** como posição explícita de desacoplamento: o sistema é montado a partir de **PBCs (Packaged Business Capabilities)** best-of-breed — checkout, busca, catálogo, pagamento, recomendação, identity, CMS, personalização — cada um substituível sem comprometer o resto, conectados por APIs contratadas e eventos. A promessa de substituibilidade é real apenas quando acompanhada de anti-corruption layers em cada fronteira (traduzindo o vocabulário do PBC para a linguagem ubíqua do item 1) e de contratos versionados que isolam mudanças do fornecedor. Sem isso, Composable vira integração frágil com muitos pontos de falha — o risco clássico de distributed monolith agravado por múltiplos fornecedores com ciclos de release independentes. A lente Composable exige governança ativa de integrações (item 12), observabilidade por fronteira (item 17) e política clara de fallback quando um PBC degrada. A lente Acoplamento alimenta e é alimentada por Sistemas (item 22, que desenha fronteiras) e Eventos (item 11, que é uma das principais estratégias de desacoplamento).

**Eixos de Decisão.** Tipos de acoplamento monitorados (apenas estrutural — imports / temporal — runtime synchronous / dado — schema compartilhado / deploy — release coordenado / completo — todos os tipos rastreados). Postura sobre shared database (proibida — cada serviço tem schema próprio / aceita em monolito modular / aceita com contratos formais sobre quem lê/escreve o quê). Estratégia de Dependency Inversion (não aplicada / aplicada em fronteiras críticas / aplicada sistemicamente — Hexagonal/Clean). Estratégia de anti-corruption layer (não / em integrações externas apenas / em todas as fronteiras de bounded context, ligação com item 1). Postura Composable (não / parcial — alguns PBCs / sistêmica MACH). Modelo de governança de fronteiras (sem governança / linter de imports / project boundaries em Nx ou similar / regras formais com gates em CI). Estratégia para fan-out crítico (sem mitigação / cache + circuit breaker / broker como buffer / read replicas dedicadas). Postura sobre distributed monolith (aceita por necessidade / evitada como anti-pattern / detectada por análise de blast radius em cada release).
