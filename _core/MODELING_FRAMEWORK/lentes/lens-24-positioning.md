---
parent: _core/MODELING_FRAMEWORK.md
split_axis: lentes
discriminator: lens-24-positioning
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

> ⚠️  **FRAGMENTO DE CONJUNTO COESO (P19)** — Este arquivo é uma parte do substrato fragmentado `_core/MODELING_FRAMEWORK.md` (eixo `lentes`, discriminador `lens-24-positioning`). Ele NÃO é autossuficiente. Para entender o substrato corretamente, leia o conjunto coeso completo via `/brain-query cohesive MODELING_FRAMEWORK` ou abra o índice em `_core/MODELING_FRAMEWORK.md` e siga os `must_read_together_with[]` listados no frontmatter.
>
> **Conjunto coeso:** índice + preâmbulo + 31 lentes + 2 posfácios = 35 arquivos.

> ⚠️  **DEPRECATED em v1.13.0 — Superseded pelo MODELING_PORTAL.**
>
> Esta lente foi materializada em **dois artefatos canonicos** no Portal:
> - `_core/MODELING_PORTAL/core/lens-24-positioning/taxonomy.md` (termos taxonomicos + filosofia + heuristicas + bibliografia + ferramentas + anti-padroes)
> - `_core/MODELING_PORTAL/core/lens-24-positioning/axis-cross.md` (eixos + 7 arquetipos + regras invalidas R1-RN + heuristicas de calibracao)
>
> Eixos canonicos de decisao consolidados em `_core/DECISION_AXES_BY_LENS.md` (secao desta lente).
>
> Este arquivo e preservado para referencia historica e source-of-truth da narrativa original. Detalhes em `_core/MODELING_FRAMEWORK/DEPRECATED.md`. Sunset planejado para v2.0.0.


---

## 24) Modelagem de Posicionamento e Narrativa de Produto
Modela como o produto se apresenta ao mundo e se defende no mercado, em complemento à Experiência (item 5) que trata da interação com quem já está dentro. Inclui proposta de valor central e sua articulação em uma frase, job-to-be-done que o produto resolve, público-alvo primário e secundário com recortes por persona de compra (distinta da persona de uso quando aplicável), categoria de mercado em que o produto compete e categoria em que deseja competir (reframing competitivo), concorrentes diretos, indiretos e substitutos, mapa de posicionamento em relação aos concorrentes, defesa do produto e fontes de vantagem competitiva duradoura (moats — efeito de rede, custo de mudança, dados proprietários, marca, economia de escala, integração, distribuição, propriedade intelectual), narrativa de origem e propósito da empresa, storytelling do produto (o problema, o vilão, a transformação prometida), mensagens-chave por segmento de público, tom de voz externo e personalidade da marca (distinta do tom de uso dentro do produto), identidade verbal (vocabulário preferido, vocabulário proibido, nomenclatura de features, como nomear o próprio produto em diferentes contextos), identidade visual externa e sua relação com a identidade visual do produto (item 5 e 6), pricing e packaging como mensagem (o que o preço comunica), canais de distribuição e como o produto se comporta em cada um (landing page, marketplaces, app stores, parceiros, sales-led vs product-led vs community-led), objeções previsíveis do mercado e respostas preparadas, prova social (cases, depoimentos, logotipos, números, certificações), relações públicas e comunicação de lançamentos e marcos, gestão de reputação e crise, SEO e presença orgânica como extensão da narrativa, e evolução da narrativa ao longo do ciclo de vida do produto (introdução, crescimento, maturidade, repositionamento).

**Eixos de Decisão.** Estratégia go-to-market (sales-led / product-led / community-led / híbrido por segmento). Categoria competitiva (compete em categoria existente / cria categoria nova — category design / reframing de categoria existente). Moats principais (efeito de rede / custo de mudança / dados proprietários / marca / economia de escala / integração / IP / mistura). Modelo de pricing (flat / por seat / por usage / por tier com bundling / freemium / mistura — modelo crescente conforme tier). Canais predominantes (auto-serviço web / app stores / marketplaces / parceiros / direct sales / mistura). Postura sobre persona de compra (mesma da persona de uso / distinta — buyer vs user / múltiplas personas de compra por segmento). Estratégia SEO/orgânica (não — paid only / SEO básico / content-led com cadência / programmatic SEO em escala). Postura sobre identidade verbal (informal sem disciplina / brand voice document / + vocabulário preferido e proibido / + glossário cruzado com linguagem ubíqua do item 1).
