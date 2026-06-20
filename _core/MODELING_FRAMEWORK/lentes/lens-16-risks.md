---
parent: _core/MODELING_FRAMEWORK.md
split_axis: lentes
discriminator: lens-16-risks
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

> ⚠️  **FRAGMENTO DE CONJUNTO COESO (P19)** — Este arquivo é uma parte do substrato fragmentado `_core/MODELING_FRAMEWORK.md` (eixo `lentes`, discriminador `lens-16-risks`). Ele NÃO é autossuficiente. Para entender o substrato corretamente, leia o conjunto coeso completo via `/brain-query cohesive MODELING_FRAMEWORK` ou abra o índice em `_core/MODELING_FRAMEWORK.md` e siga os `must_read_together_with[]` listados no frontmatter.
>
> **Conjunto coeso:** índice + preâmbulo + 31 lentes + 2 posfácios = 35 arquivos.

> ⚠️  **DEPRECATED em v1.13.0 — Superseded pelo MODELING_PORTAL.**
>
> Esta lente foi materializada em **dois artefatos canonicos** no Portal:
> - `_core/MODELING_PORTAL/core/lens-16-risks/taxonomy.md` (termos taxonomicos + filosofia + heuristicas + bibliografia + ferramentas + anti-padroes)
> - `_core/MODELING_PORTAL/core/lens-16-risks/axis-cross.md` (eixos + 7 arquetipos + regras invalidas R1-RN + heuristicas de calibracao)
>
> Eixos canonicos de decisao consolidados em `_core/DECISION_AXES_BY_LENS.md` (secao desta lente).
>
> Este arquivo e preservado para referencia historica e source-of-truth da narrativa original. Detalhes em `_core/MODELING_FRAMEWORK/DEPRECATED.md`. Sunset planejado para v2.0.0.


---

## 16) Modelagem de Riscos e Guardrails
Modela limites, validações, permissões sob princípio de least privilege e separação de funções, segurança, rollback, auditoria, aprovação humana em pontos críticos, kill switches, classificação de risco por natureza (financeiro, legal, operacional, reputacional, segurança, risco específico de IA) e por severidade/probabilidade, runbooks de incidente, prevenção de ações destrutivas e contenção de comportamento indevido. Adota **threat modeling** como disciplina sistemática — **STRIDE** (Spoofing, Tampering, Repudiation, Information disclosure, Denial of service, Elevation of privilege) aplicado por componente ou fluxo crítico, complementado por **abuse cases** (como um ator malicioso poderia subverter o fluxo legítimo) e **misuse cases** (como um usuário legítimo poderia causar dano por engano ou sobrecarga). Aplica **defense in depth**: múltiplas camadas de controle em que nenhuma camada isolada é suficiente (validação no client, validação no servidor, validação no banco, policy engine, monitoramento, alerta, resposta) — de modo que a falha de uma camada não compromete o sistema todo. Modela **guardrails específicos para agentes de IA** como classe própria: distinção explícita entre **ações reversíveis** (consultar, sumarizar, sugerir) que podem ser automatizadas com supervisão leve e **ações irreversíveis** (enviar email para cliente, fazer cobrança, publicar conteúdo, chamar API externa paga, deletar dado) que exigem confirmação humana, caps de frequência ou janelas de revisão; **caps de gasto** por execução, por agente e por tenant, com kill switch automático ao atingir; **caps de iteração** contra loops infinitos de raciocínio; **allowlist de ferramentas** por agente (nenhum agente tem acesso irrestrito ao catálogo de tools); **sandboxing de execução de código** gerado; **prompt injection defense** em pré-processamento de inputs que chegam ao modelo via dados de terceiros (webpages, emails, documentos); **output filters** contra vazamento de PII, credenciais ou conteúdo tóxico. Distingue **prevenção** (bloquear antes que aconteça), **detecção** (perceber que aconteceu rapidamente) e **resposta** (contenção, erradicação, recuperação, lições aprendidas) como três fases complementares com investimento próprio. Mantém **runbooks vivos** testados periodicamente (game days, tabletop exercises) para que não sejam documentação morta no momento do incidente.

**Eixos de Decisão.** Threat modeling (não / STRIDE em fluxos críticos / STRIDE sistêmico + abuse cases + misuse cases / threat modeling contínuo com revisão a cada feature). Defense in depth (validação em uma camada / em duas camadas — cliente + servidor / em três camadas — cliente + servidor + banco / completa — cliente + servidor + banco + policy engine + monitoramento). Postura sobre ações irreversíveis (sem distinção / confirmação humana sempre / classificação ação-a-ação com caps por tipo). Guardrails de IA (não — agentes sem guardrails / caps de custo apenas / caps + allowlist de tools / completa — caps + allowlist + sandboxing + injection defense + output filters). Política de runbooks (sem runbooks / runbooks como documentação / runbooks testados em game days / runbooks como código com automação parcial). Modelo de aprovação humana (manual via processo / via fluxo no produto / via human-in-the-loop estruturado, ligação com item 13). Categorização de risco (informal / por severidade / por severidade + probabilidade / matriz de risco com tratamento por categoria). threat modeling por superfície (cada superfície tem seu mapa de ameaças — extensão tem ameaças específicas como prompt injection via página hospedeira, plugin WordPress tem ameaças via outros plugins maliciosos, mobile tem ameaças via reverse engineering; ligação com item 31).
