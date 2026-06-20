---
parent: _core/MODELING_FRAMEWORK.md
split_axis: lentes
discriminator: lens-29-content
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

> ⚠️  **FRAGMENTO DE CONJUNTO COESO (P19)** — Este arquivo é uma parte do substrato fragmentado `_core/MODELING_FRAMEWORK.md` (eixo `lentes`, discriminador `lens-29-content`). Ele NÃO é autossuficiente. Para entender o substrato corretamente, leia o conjunto coeso completo via `/brain-query cohesive MODELING_FRAMEWORK` ou abra o índice em `_core/MODELING_FRAMEWORK.md` e siga os `must_read_together_with[]` listados no frontmatter.
>
> **Conjunto coeso:** índice + preâmbulo + 31 lentes + 2 posfácios = 35 arquivos.

> ⚠️  **DEPRECATED em v1.13.0 — Superseded pelo MODELING_PORTAL.**
>
> Esta lente foi materializada em **dois artefatos canonicos** no Portal:
> - `_core/MODELING_PORTAL/core/lens-29-content/taxonomy.md` (termos taxonomicos + filosofia + heuristicas + bibliografia + ferramentas + anti-padroes)
> - `_core/MODELING_PORTAL/core/lens-29-content/axis-cross.md` (eixos + 7 arquetipos + regras invalidas R1-RN + heuristicas de calibracao)
>
> Eixos canonicos de decisao consolidados em `_core/DECISION_AXES_BY_LENS.md` (secao desta lente).
>
> Este arquivo e preservado para referencia historica e source-of-truth da narrativa original. Detalhes em `_core/MODELING_FRAMEWORK/DEPRECATED.md`. Sunset planejado para v2.0.0.


---

## 29) Modelagem de Knowledge Management e Conteúdo
Modela o tratamento de conteúdo — documentação, help center, base de conhecimento, conteúdo editorial, conteúdo de marketing, conteúdo educacional, dados de treinamento de agentes — como ativo arquitetural, não como arquivo Word no Drive de alguém. Distingue **content modeling** de data modeling: enquanto dados transacionais (item 3) descrevem entidades de negócio, content modeling descreve **objetos editoriais** (artigo, tutorial, FAQ, caso de uso, glossário, release note, tour de feature) com seus campos, relações, estados editoriais, ciclo de publicação e variantes por idioma e persona. Adota **headless CMS** ou equivalente estruturado como fonte única de verdade de conteúdo, separando **conteúdo** (o quê se diz) de **apresentação** (como aparece na landing, no app, no email, no PDF exportado, no contexto de RAG do agente), seguindo a mesma lógica estrutural do item 10 (MDA) aplicada a conteúdo. Modela **taxonomia editorial**: categorias, tags, hierarquias, sinônimos, termos-chave por segmento de público, alinhamento com SEO (item 24) e com o vocabulário do item 1 (linguagem ubíqua do domínio). Define **workflow de publicação** com estados (rascunho, revisão, aprovação legal quando aplicável, publicado, revisão agendada, arquivado), papéis (autor, revisor, aprovador, tradutor, SEO) e SLA editorial, integrando com Times (item 27) quando o conteúdo atravessa disciplinas. Trata **internacionalização e localização** como problema estrutural (não só tradução, mas adaptação cultural, formatação, variantes regionais, fallback para idioma-mãe quando uma versão atrasa). Modela **fonte única de verdade alimentando múltiplos consumidores**: help center público, in-app hints, email transacional, chatbot de suporte, RAG de agente interno ou externo (item 21), materiais de vendas, training de time interno — evitando que a mesma explicação exista em quatro versões ligeiramente diferentes que envelhecem em ritmos diferentes. Em produtos com IA, reconhece **conteúdo como infraestrutura de RAG**: chunks bem estruturados, metadata rica, reindexação programada, qualidade editorial como fator direto da qualidade do agente (lixo dentro = lixo fora). Inclui **governança de conhecimento tácito** — como conhecimento que vive na cabeça de pessoas (decisões informais, histórico de exceções comerciais, conhecimento operacional de clientes) é capturado, estruturado e preservado contra saída de pessoas. Alimenta Experiência (item 5, com microcopy, help e onboarding), Posicionamento (item 24, com SEO, content marketing, thought leadership), Harness de IA (item 21, via RAG) e Operação Humana (item 30, com base de conhecimento de suporte).

**Eixos de Decisão.** CMS (sem CMS — conteúdo no código / CMS tradicional acoplado / headless CMS / + multi-tenant para conteúdo branco-rotulado). Content model (informal / objetos editoriais com schema / + relações entre objetos / + variantes por persona/locale). Workflow de publicação (sem workflow / draft → published / + revisão / + aprovação legal). Internacionalização (single-locale / multi-locale com fallback / + adaptação cultural por mercado, ligação com item 5). Fonte única de verdade (não — conteúdo duplicado / parcial / sistêmica — todo conteúdo público vem do CMS). RAG content (não / + tags para chunking / + reindexação programada / + qualidade editorial verificada por evals do item 21). Governança de conhecimento tácito (não — vive em cabeças / wiki / + processo de captura em offboarding / + ritual de captura contínua). entrega de conteúdo por superfície (mesmo conteúdo servido para web help center, in-app hints mobile, popup de extensão, documentação de plugin; ligação com item 31).
