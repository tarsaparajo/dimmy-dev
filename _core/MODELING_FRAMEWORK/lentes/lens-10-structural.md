---
parent: _core/MODELING_FRAMEWORK.md
split_axis: lentes
discriminator: lens-10-structural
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

> ⚠️  **FRAGMENTO DE CONJUNTO COESO (P19)** — Este arquivo é uma parte do substrato fragmentado `_core/MODELING_FRAMEWORK.md` (eixo `lentes`, discriminador `lens-10-structural`). Ele NÃO é autossuficiente. Para entender o substrato corretamente, leia o conjunto coeso completo via `/brain-query cohesive MODELING_FRAMEWORK` ou abra o índice em `_core/MODELING_FRAMEWORK.md` e siga os `must_read_together_with[]` listados no frontmatter.
>
> **Conjunto coeso:** índice + preâmbulo + 31 lentes + 2 posfácios = 35 arquivos.

> ⚠️  **DEPRECATED em v1.13.0 — Superseded pelo MODELING_PORTAL.**
>
> Esta lente foi materializada em **dois artefatos canonicos** no Portal:
> - `_core/MODELING_PORTAL/core/lens-10-structural/taxonomy.md` (termos taxonomicos + filosofia + heuristicas + bibliografia + ferramentas + anti-padroes)
> - `_core/MODELING_PORTAL/core/lens-10-structural/axis-cross.md` (eixos + 7 arquetipos + regras invalidas R1-RN + heuristicas de calibracao)
>
> Eixos canonicos de decisao consolidados em `_core/DECISION_AXES_BY_LENS.md` (secao desta lente).
>
> Este arquivo e preservado para referencia historica e source-of-truth da narrativa original. Detalhes em `_core/MODELING_FRAMEWORK/DEPRECATED.md`. Sunset planejado para v2.0.0.


---

## 10) Modelagem Estrutural e Semântica
Baseada em **Model-Driven Architecture (MDA)** da OMG. Modela como representações formais viram código, APIs, tipos, contratos, componentes e módulos, organizadas em três níveis: **CIM (Computation Independent Model)** descrevendo o domínio de negócio sem qualquer decisão computacional; **PIM (Platform Independent Model)** expressando funcionalidade e comportamento de forma agnóstica de tecnologia; **PSM (Platform Specific Model)** materializando o PIM em implementações concretas por plataforma (API REST, contratos assíncronos, classes de domínio, schemas de persistência, DTOs, validações, documentação). Define fontes da verdade entre artefatos, fronteira entre código gerado e código manual, e os três estilos de transformação que ligam os níveis: **M2M (model-to-model)** transformando um modelo em outro modelo dentro do pipeline (ex: PIM → PSM específico); **M2T (model-to-text)** materializando modelo em código, documentação, IaC ou artefato final; e **T2M (text-to-model)** extraindo modelos a partir de texto — recuperação de modelo a partir de código legado via parsing e engenharia reversa, ingestão de documentação ou especificações em linguagem natural em metamodelos estruturados, e, crescentemente, uso de LLMs como extratores de modelo a partir de requisitos, transcrições de Event Storming, contratos legais ou artefatos textuais diversos, sempre com validação contra metamodelo para evitar contaminação estocástica do lado estruturado. Todas as transformações são tratadas como funções versionadas e testáveis, com suas próprias suítes de regressão, e o sistema como um todo é governado por versionamento dos contratos estruturais. Suporta **DSLs de domínio** (Domain-Specific Languages) para capturar variações estruturadas dentro de um metamodelo controlado — workflows de negócio, regras de decisão, perfis de marca, schemas de produto — permitindo que o sistema gere artefatos operacionais, validadores, UI administrativa e documentação funcional a partir da DSL. Estabelece a distinção entre **metamodelo** (o que define a estrutura válida), **modelo** (uma instância conforme o metamodelo) e **instância em runtime**. Em sistemas com geração de conteúdo por IA, modela explicitamente a fronteira entre a **camada estocástica** (agentes produzindo modelos estruturados validados por schema, não artefatos finais, inclusive via T2M) e a **camada determinística** (transformações M2M e M2T puras, testáveis e versionadas que materializam o modelo em saídas concretas como EPUB, PDF, HTML, app nativo) — essa fronteira é o que permite branding consistente, regeneração barata de saídas, testes de snapshot e separação entre criatividade e rigor. Trata a tentação de "escapes" (campos livres no PIM que deixam apresentação vazar para o conteúdo) como débito arquitetural a ser resistido, estendendo o metamodelo em vez de permitir vazamento. Permite também **core de domínio único servindo múltiplas superfícies** (web, mobile, backoffice, APIs públicas, integrações B2B, painéis operacionais) e **modelo canônico de integração** que preserva semântica própria e transforma em PSMs por fornecedor externo (Salesforce, HubSpot, SAP, webhooks, filas), reduzindo acoplamento a provedores específicos.

**Eixos de Decisão.** Adoção de MDA explícita (não — modelagem ad hoc / parcial — apenas alguns subsistemas / completa — CIM/PIM/PSM como disciplina sistêmica). Fonte da verdade do modelo (código manual / schema files versionados / DSL própria com gerador / banco de modelo em ferramenta MDA). Fronteira código gerado vs manual (sem geração / geração de tipos e validadores / geração de tipos + clients + servidores / geração ampla com partial files para extensão). Posição em DSL (não / DSL embarcada — Ruby/Kotlin DSL / DSL externa com parser próprio / DSL externa com tooling — LSP, syntax highlight). Postura T2M (não / parsing de código legado / extração de requisitos via LLM com validação rigorosa contra metamodelo). Fronteira estocástico/determinístico em sistemas com IA (sem fronteira — IA produz output final / fronteira presente — IA produz modelo, código determinístico renderiza). Versionamento de contratos estruturais (sem versionamento explícito / SemVer / SemVer + breaking change policy + deprecation / SemVer + dual-write/dual-read durante migração).
