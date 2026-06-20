---
parent: _core/MODELING_FRAMEWORK.md
split_axis: lentes
discriminator: lens-08-tests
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

> ⚠️  **FRAGMENTO DE CONJUNTO COESO (P19)** — Este arquivo é uma parte do substrato fragmentado `_core/MODELING_FRAMEWORK.md` (eixo `lentes`, discriminador `lens-08-tests`). Ele NÃO é autossuficiente. Para entender o substrato corretamente, leia o conjunto coeso completo via `/brain-query cohesive MODELING_FRAMEWORK` ou abra o índice em `_core/MODELING_FRAMEWORK.md` e siga os `must_read_together_with[]` listados no frontmatter.
>
> **Conjunto coeso:** índice + preâmbulo + 31 lentes + 2 posfácios = 35 arquivos.

> ⚠️  **DEPRECATED em v1.13.0 — Superseded pelo MODELING_PORTAL.**
>
> Esta lente foi materializada em **dois artefatos canonicos** no Portal:
> - `_core/MODELING_PORTAL/core/lens-08-tests/taxonomy.md` (termos taxonomicos + filosofia + heuristicas + bibliografia + ferramentas + anti-padroes)
> - `_core/MODELING_PORTAL/core/lens-08-tests/axis-cross.md` (eixos + 7 arquetipos + regras invalidas R1-RN + heuristicas de calibracao)
>
> Eixos canonicos de decisao consolidados em `_core/DECISION_AXES_BY_LENS.md` (secao desta lente).
>
> Este arquivo e preservado para referencia historica e source-of-truth da narrativa original. Detalhes em `_core/MODELING_FRAMEWORK/DEPRECATED.md`. Sunset planejado para v2.0.0.


---

## 8) Modelagem de Testes e Validação
Baseada em **Test-Driven Development**. Modela casos de teste em múltiplas camadas (unitários, integração, contrato, e2e, carga, performance, segurança, caos, visual regression, acessibilidade), critérios de validação e cobertura, contratos esperados, falhas previstas, regressões, fixtures e dados de teste, ambientes de teste, comportamento verificável e definição objetiva de "pronto" (DoD). Trata **mocks como especificação antecipada do contrato** — quando a funcionalidade ainda não existe, o mock modela o que será validado antes da implementação e serve de âncora para o ciclo vermelho-verde-refatorar, especialmente relevante quando o código é produzido com assistência de IA. Define **gates de qualidade no CI** que bloqueiam merge na branch principal até que o conjunto inteiro passe: linter, formatter, testes automatizados, análise estática de segurança (SAST apropriado à stack, como Brakeman em Ruby, Bandit em Python, Semgrep cross-stack), auditoria de dependências (bundle audit, npm audit, pip-audit, cargo audit), cobertura mínima e, em sistemas com IA, regressão de qualidade de modelo e custo. Adota **ciclos curtos de entrega** (small releases) e mantém a master sempre publicável, integrando apenas código que já passou por todo o pipeline. Modela **dívida técnica como passivo governado**, não como resíduo aceitável — a cada conjunto de stories concluídas, prevê revisão crítica, identificação de duplicações e refatoração imediata (extração de services, reorganização de domínios). Quando usa IA como pair programmer, estrutura o fluxo como **explorar → avaliar → decidir → reconstruir corretamente → iterar com testes**: trata artefatos exploratórios (scripts, benchmarks, comparações A/B entre abordagens ou modelos) como descartáveis, e só após decisão reconstrói em projeto de produção já estruturado com testes desde o início.

**Eixos de Decisão.** Pirâmide de testes (clássica — muitos unit, alguns integration, poucos e2e / diamante — pesado em integration / inversa — pesado em e2e via contract testing). Camadas obrigatórias (unit / unit + integration / unit + integration + contract / unit + integration + contract + e2e + visual + a11y). Posição contract testing (não / consumer-driven via Pact ou similar / spec-first com OpenAPI/AsyncAPI gerando mocks). Cobertura mínima (sem mínimo / mínimo por linha / mínimo por branch / mínimo por mutation testing). Postura SAST/DAST (apenas dependency audit / SAST em CI / SAST + DAST / SAST + DAST + SBOM, ligação com item 25). Testes de IA (sem evals / evals manuais ad hoc / evals automatizados em CI / evals contínuos em produção, ligação com item 21). Estratégia de fixtures (factories no código / factory_bot ou equivalente / dataset de referência versionado). Testes de caos (não / em staging periodicamente / em produção como prática contínua). estratégia de testes por superfície (apenas web / matriz por superfície — Detox/Maestro para mobile, Playwright para web e extensão, Spectron/Playwright para desktop / device farm cloud — BrowserStack, Sauce Labs, Firebase Test Lab, AWS Device Farm).

**Cruzada com Lente 31.** Em produto multi-superfície, a pirâmide se mantém conceitualmente mas é instanciada por superfície. Testes contract entre backend e cada superfície tornam-se especialmente importantes porque previnem que mudanças no backend quebrem superfícies que estão fora do ciclo de release rápido (mobile, plugin).
