---
parent: _core/MODELING_FRAMEWORK.md
split_axis: lentes
discriminator: lens-28-privacy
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

> ⚠️  **FRAGMENTO DE CONJUNTO COESO (P19)** — Este arquivo é uma parte do substrato fragmentado `_core/MODELING_FRAMEWORK.md` (eixo `lentes`, discriminador `lens-28-privacy`). Ele NÃO é autossuficiente. Para entender o substrato corretamente, leia o conjunto coeso completo via `/brain-query cohesive MODELING_FRAMEWORK` ou abra o índice em `_core/MODELING_FRAMEWORK.md` e siga os `must_read_together_with[]` listados no frontmatter.
>
> **Conjunto coeso:** índice + preâmbulo + 31 lentes + 2 posfácios = 35 arquivos.

> ⚠️  **DEPRECATED em v1.13.0 — Superseded pelo MODELING_PORTAL.**
>
> Esta lente foi materializada em **dois artefatos canonicos** no Portal:
> - `_core/MODELING_PORTAL/core/lens-28-privacy/taxonomy.md` (termos taxonomicos + filosofia + heuristicas + bibliografia + ferramentas + anti-padroes)
> - `_core/MODELING_PORTAL/core/lens-28-privacy/axis-cross.md` (eixos + 7 arquetipos + regras invalidas R1-RN + heuristicas de calibracao)
>
> Eixos canonicos de decisao consolidados em `_core/DECISION_AXES_BY_LENS.md` (secao desta lente).
>
> Este arquivo e preservado para referencia historica e source-of-truth da narrativa original. Detalhes em `_core/MODELING_FRAMEWORK/DEPRECATED.md`. Sunset planejado para v2.0.0.


---

## 28) Modelagem de Privacy Engineering
Modela a disciplina técnica que garante que dados pessoais sejam tratados conforme princípios de privacidade por design, complementando Governança (item 20, que é o quê de compliance) com o **como técnico**. Aplica os princípios de **Privacy by Design** como restrições de engenharia: **data minimization** (coletar só o que é necessário para a finalidade declarada — se um campo não é usado hoje, a pergunta é por que está sendo coletado), **purpose limitation** (dados coletados para finalidade X não são reutilizados para finalidade Y sem nova base legal), **storage limitation** (retenção alinhada à finalidade, com expurgo automático ao fim do ciclo), **privacy as default** (configurações iniciais mais privativas, não mais permissivas). Modela **consent management architecture**: granularidade do consentimento (por finalidade, por categoria de dado, por destinatário), registro auditável de consentimento (timestamp, versão do texto, canal, IP), revogação fácil (tão fácil quanto conceder), propagação da revogação para todos os sistemas downstream, e integração com policy engine (item 9) para que decisões em runtime reflitam consentimento vigente. Distingue técnicas de **proteção de dados** e suas propriedades: **anonimização** (irreversível, fora do escopo de LGPD/GDPR quando genuína, mas difícil de garantir contra re-identificação via fusão), **pseudonimização** (reversível sob chave controlada, ainda dado pessoal, reduz risco), **tokenização** (substituição por token em vault, útil para dados de pagamento sob PCI-DSS), **criptografia em repouso e em trânsito** (controle padrão mas com nuances de gestão de chaves, rotação, separação de funções), **differential privacy** (ruído estatístico que preserva utilidade agregada sem expor indivíduos, relevante em analytics e em treinamento de modelos de IA), **k-anonymity e l-diversity** para publicação de datasets. Implementa **direitos do titular** como fluxo técnico rastreável: acesso (export completo em formato portável), retificação (propagação da correção para todos os sistemas), exclusão/**right to be forgotten** (hard delete vs tombstone, reconciliação com backups, com warehouse analítico, com índices de busca, com vector stores, com logs) e oposição a tratamento específico. Modela **data flow mapping** como artefato vivo usado para **Data Protection Impact Assessment (DPIA)** em operações de alto risco: de onde o dado vem, que transformações sofre, onde é armazenado, quem acessa, com quem é compartilhado (incluindo sub-processadores e parceiros), por quanto tempo fica, onde cruza fronteiras geográficas. Trata **privacidade em IA** como classe própria: distinção entre dados de treinamento, dados de fine-tuning, dados em prompt e dados em output; risco de **memorization** (modelos reproduzirem dados de treinamento); estratégias de redação de PII antes de enviar ao modelo; separação entre tenant data e prompt context compartilhado; proibição ou controle de uso de dados de cliente para treinamento sem base legal específica; **model cards** e **data cards** documentando origem e limites. Alimenta Dados (item 3, com classificação e ciclo de vida), Governança (item 20, com evidência de controle), Riscos (item 16, com threat modeling focado em privacy), Experiência (item 5, com consent flows e transparência) e é transversal a todos os fluxos de dados do sistema.

**Eixos de Decisão.** Adoção de Privacy by Design (reativa — adicionada quando exigida / proativa parcial / sistêmica). Granularidade de consent (binário — opt-in geral / por categoria / por finalidade / por finalidade + destinatário + tempo). Técnicas de proteção predominantes (apenas criptografia em repouso e trânsito / + pseudonimização em pipelines / + tokenização para dados de pagamento / + differential privacy em analytics / + k-anonymity em publicação). Direito ao esquecimento (hard delete simples / hard delete com reconciliação backup / hard delete + reconciliação com warehouse + índices + vector stores). Data flow mapping (não / mapeamento estático / DPIA por feature de alto risco / mapeamento contínuo automatizado). Privacidade em IA (não considerada / redação de PII em prompt / + separação tenant data vs prompt context / + model cards e data cards / + proibição contratual de treino com dados de cliente). Postura sobre fronteiras geográficas (sem restrição / por mercado / + isolamento físico / + soberania de dados regulamentada).
