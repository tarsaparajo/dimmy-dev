---
parent: _core/MODELING_FRAMEWORK.md
split_axis: lentes
discriminator: lens-05-experience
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

> ⚠️  **FRAGMENTO DE CONJUNTO COESO (P19)** — Este arquivo é uma parte do substrato fragmentado `_core/MODELING_FRAMEWORK.md` (eixo `lentes`, discriminador `lens-05-experience`). Ele NÃO é autossuficiente. Para entender o substrato corretamente, leia o conjunto coeso completo via `/brain-query cohesive MODELING_FRAMEWORK` ou abra o índice em `_core/MODELING_FRAMEWORK.md` e siga os `must_read_together_with[]` listados no frontmatter.
>
> **Conjunto coeso:** índice + preâmbulo + 31 lentes + 2 posfácios = 35 arquivos.

> ⚠️  **DEPRECATED em v1.13.0 — Superseded pelo MODELING_PORTAL.**
>
> Esta lente foi materializada em **dois artefatos canonicos** no Portal:
> - `_core/MODELING_PORTAL/core/lens-05-experience/taxonomy.md` (termos taxonomicos + filosofia + heuristicas + bibliografia + ferramentas + anti-padroes)
> - `_core/MODELING_PORTAL/core/lens-05-experience/axis-cross.md` (eixos + 7 arquetipos + regras invalidas R1-RN + heuristicas de calibracao)
>
> Eixos canonicos de decisao consolidados em `_core/DECISION_AXES_BY_LENS.md` (secao desta lente).
>
> Este arquivo e preservado para referencia historica e source-of-truth da narrativa original. Detalhes em `_core/MODELING_FRAMEWORK/DEPRECATED.md`. Sunset planejado para v2.0.0.


---

## 5) Modelagem de Experiência
Baseada em **User-Centered Design**. Modela personas e contextos de uso, jornadas, telas, estados de UI (vazio, carregando, erro, sucesso, parcial, offline), fluxos do usuário, onboarding, feedbacks, microcopy e tom de voz, acessibilidade (WCAG), internacionalização e localização, responsividade e cross-device, latência percebida, dark patterns a evitar, necessidades humanas e interação humano-sistema. Distingue **personas operacionais** (owner, gestor, operador, analista, financeiro, suporte, compliance, admin técnico) dentro do mesmo tenant, cada uma com objetivos, frequência, linguagem e tolerância a risco diferentes — reconhecendo que permissão responde "quem pode fazer" mas experiência responde "como cada perfil encontra, entende e executa". Calibra **densidade informacional e priorização por perfil**, encapsulando complexidade sem destruir capacidade operacional (esconder complexidade avançada até o momento certo, oferecer defaults seguros, mostrar ações prioritárias por contexto). Trata **tempo até valor** como métrica central de onboarding e ativação, adaptando a trilha ao caso de uso, papel e maturidade do cliente em vez de aplicar uma sequência padronizada. Em fluxos críticos, modela **confiança operacional e previsibilidade percebida**: explicitar impacto antes da confirmação, mostrar estados intermediários de processamento, reforçar reversibilidade quando existe, explicar por que uma restrição foi aplicada. Usa **pesquisa contínua como governança de produto**, não apenas como descoberta inicial — detectando fricções invisíveis ao time interno, validando mudanças antes de rollout amplo e descobrindo diferenças entre uso imaginado e uso real.

**Eixos de Decisão.** Profundidade de pesquisa (descoberta inicial apenas / pesquisa contínua estruturada com cadência / pesquisa contínua + telemetria comportamental, ligação com item 26). Granularidade de personas (uma persona única / personas operacionais por papel dentro do tenant / personas por segmento de mercado / personas + jobs-to-be-done). Postura em acessibilidade (best effort sem auditoria / WCAG AA como requisito / WCAG AA + AAA em fluxos críticos / AAA + auditoria por terceiro). Estratégia de internacionalização (single-locale / multi-locale com fallback / multi-locale com adaptação cultural por mercado, ligação com item 29). Tratamento de estados de UI (apenas happy path / happy + loading + error / completo: vazio + loading + parcial + erro + sucesso + offline). Onboarding (auto-serviço linear / auto-serviço adaptativo por papel/maturidade / assistido por humano em tier alto / híbrido). Postura em dark patterns (sem disciplina / lista de práticas proibidas / auditoria periódica / aprovação ética para mudanças sensíveis). Latência percebida como NFR (não tratada / orçamento por interação / orçamento por jornada com instrumentação real-user, ligação com item 17). Estratégia cross-superfície (uma única superfície / múltiplas superfícies com experiência idêntica / múltiplas superfícies com experiência adaptada por contexto, ligação com item 31).
