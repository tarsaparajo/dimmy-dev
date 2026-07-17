---
parent: _core/ARCHITECTURAL_PLAYBOOK.md
split_axis: secoes
discriminator: secao-09-mcps-fallbacks
reading_contract: fragment_of_cohesive_set
cohesive_set_id: cs-architectural-playbook
must_read_together_with:
  - _core/ARCHITECTURAL_PLAYBOOK/secoes/secao-00-contrato-de-verdade.md
  - _core/ARCHITECTURAL_PLAYBOOK/secoes/secao-01-identidade.md
  - _core/ARCHITECTURAL_PLAYBOOK/secoes/secao-02-estrutura-pastas-plugin.md
  - _core/ARCHITECTURAL_PLAYBOOK/secoes/secao-03-estrutura-pastas-projeto.md
  - _core/ARCHITECTURAL_PLAYBOOK/secoes/secao-04-fases-do-plugin.md
  - _core/ARCHITECTURAL_PLAYBOOK/secoes/secao-05-agentes-transversais.md
  - _core/ARCHITECTURAL_PLAYBOOK/secoes/secao-06-skills-mapeamento.md
  - _core/ARCHITECTURAL_PLAYBOOK/secoes/secao-07-grafo-orquestracao.md
  - _core/ARCHITECTURAL_PLAYBOOK/secoes/secao-08-decisoes-estrategicas.md
  - _core/ARCHITECTURAL_PLAYBOOK/secoes/secao-09-mcps-fallbacks.md
  - _core/ARCHITECTURAL_PLAYBOOK/secoes/secao-10-versionamento.md
  - _core/ARCHITECTURAL_PLAYBOOK/secoes/secao-11-auto-melhoria.md
  - _core/ARCHITECTURAL_PLAYBOOK/secoes/secao-12-principios-invioloaveis.md
  - _core/ARCHITECTURAL_PLAYBOOK/secoes/secao-13-referencia-cruzada.md
  - _core/ARCHITECTURAL_PLAYBOOK/secoes/secao-14-checklist-construcao.md
---

> ⚠️  **FRAGMENTO DE CONJUNTO COESO (P19)** — Este arquivo é uma parte do substrato fragmentado `_core/ARCHITECTURAL_PLAYBOOK.md` (eixo `secoes`, discriminador `secao-09-mcps-fallbacks`). Ele NÃO é autossuficiente. Para entender o Playbook como verdade arquitetural completa, leia o conjunto coeso via `/brain-query cohesive ARCHITECTURAL_PLAYBOOK` ou abra o índice em `_core/ARCHITECTURAL_PLAYBOOK.md` e siga os `must_read_together_with[]` listados no frontmatter.
>
> **Conjunto coeso:** índice + 15 seções (§0–§14) = 16 arquivos.


---

## 9. MCPs e Fallbacks

| MCP | Prioridade | Propósito | Fallback |
|---|---|---|---|
| **Context7** | Alta | Docs oficiais de frameworks/SDKs/bibliotecas | `web_fetch` + `web_search` |
| **Playwright MCP** | Média | Testes QA, validação funcional, visual, e2e | Testes manuais escritos pela IA |
| **AWS Knowledge** | Condicional (stack AWS) | Docs AWS, Well-Architected | Context7 |
| **AWS IaC** | Condicional (stack AWS) | CloudFormation, CDK, CFN Lint | Context7 |
| **AWS IAM** | Condicional (stack AWS) | Policies, Roles, Simulation | Context7 |
| **AWS Pricing** | Condicional (stack AWS) | Cálculos de custo | `web_fetch` + `web_search` |
| **shadcn MCP** | Condicional (stack shadcn/ui) | Componentes shadcn | Context7 |

### 9.1. Estratégia de Uso Geral

Antes de escrever código com biblioteca externa, consultar Context7 com escopo restrito à funcionalidade específica em desenvolvimento.

### 9.2. Ativação Condicional por Stack

Os MCPs condicionais só são ativados quando a stack do projeto (definida no Stack Gate) inclui a tecnologia correspondente. A verificação é feita lendo os ADRs do Stack Gate em `{slug}-brain/gates/stack/`.

> **(v1.54.0+)** Essa mesma leitura direta de `gates/stack/` é **contexto obrigatório do `impl-executor` e do `impl-backend` antes de escrever código** — não apenas para rotear MCP. Os `adr_refs[]` da spec continuam a rota primária; a leitura direta é a rede de segurança para o caso de a spec não ter ancorado o ADR aplicável. Dependência que materializa decisão de categoria já congelada e diverge do ADR é **devolvida ao gate**, nunca resolvida localmente (guard no `impl-executor` §1.8; verificação no `impl-reviewer` §3.15 — `stack_fidelity_gap`).

- **Stack inclui AWS:** Ativa AWS Knowledge, AWS IaC, AWS IAM, AWS Pricing.
- **Stack inclui shadcn/ui:** Ativa shadcn MCP.
- **Stack não inclui nenhum dos acima:** Usa fallbacks (Context7, `web_fetch`, `web_search`).

### 9.3. Orquestração por Fase e por Agente

| Fase | Agente(s) | MCPs Utilizados | Estratégia |
|------|----------|----------------|-----------|
| **Modeling** | `lens-19-cost` | AWS Pricing (se stack AWS) | Calcular custos de infraestrutura com dados reais. Se stack não-AWS, usar `web_search` para estimativas de pricing do cloud provider definido. **(v1.53.0+)** Na fase 2 leve opcional (`/phase2 19`, pós-Stack Gate), o AWS Pricing MCP é o passo operacional que produz a `unit_economics_table` (custo-por-usuário/ação/AI-credit por cenário) + COGS do substrato de precificação. |
| **Modeling** | `lens-23-platform` | AWS Knowledge (se stack AWS) | Consultar Well-Architected, docs de serviços ao modelar a plataforma de execução. Se stack não-AWS, usar Context7 para docs do provider. **(agente wired em v1.53.0+ — bloco "Uso de MCPs" próprio.)** |
| **Modeling** | `lens-25-release` | — | Consultar estado de branches/pipelines via `git`/`gh` CLI quando necessário. Sem MCP. |
| **Briefing** | `briefing-devops` (v1.44.0+) | Context7 | Resolucao de literais de IaC/CI/GitOps ao descrever a postura de entrega quando a plataforma foi declarada nos sinais. Escopo restrito: uma query por padrao (ex.: "sintaxe de OIDC federation GitHub Actions x AWS"). Nao crava sintaxe no `core/devops/` — cita o padrao. |
| **Briefing** | `briefing-data-vision` (v1.46.0+) | Context7 | Resolucao de literais concretos de data-tooling (plataformas de warehouse/ETL/tracking/experimentacao — ex.: "sintaxe de tracking plan do Segment", "config de source do dbt", "API de feature flag / experimentacao") ao descrever a postura de dados & analytics quando as ferramentas foram sinalizadas. Escopo restrito: uma query por padrao. Nao crava sintaxe no `core/data-vision/` — cita o padrao (a doutrina concreta e das Lentes 03/26). |
| **SDD** | `sdd-stochastic` | Context7 | Docs de frameworks de AI/ML referenciados na spec. Escopo: apenas a funcionalidade estocástica da fatia. |
| **Implementing** | `impl-executor` | Context7 | Docs de bibliotecas ANTES de implementar. **Eficiência:** consulta escopada à feature/task atual, não bulk. Uma query por biblioteca por task. Buscar apenas a API/método necessário, não a doc inteira. |
| **Implementing** | `impl-executor` | AWS IaC / AWS IAM / AWS Knowledge (se stack AWS) | IaC (CDK/CloudFormation), IAM (policies/roles), **e (v1.53.0+) AWS Knowledge** (docs AWS + Well-Architected) ao implementar código que toca serviços AWS. Fallback: Context7. |
| **Implementing** | `impl-frontend` | shadcn MCP (se stack shadcn/ui) | Consultar componentes, variantes, props. Se stack não-shadcn, usar Context7 para docs do design system definido. |
| **Implementing** | `impl-frontend` | Context7 | Docs do framework frontend (React, Next.js, etc.). Mesma regra de eficiência: escopo restrito à feature. |
| **Implementing** | `impl-backend` | Context7 | Docs do framework backend. Escopo restrito. **(v1.45.0+)** Tambem para literais de controle de seguranca (sintaxe de header/CSP, lib de authn/hashing, algoritmo de rate-limit) ao consumir `core/security/` + `security-production-protocol`. |
| **Implementing** | `impl-backend` | AWS IaC (se stack AWS) | CDK/CloudFormation para infraestrutura como código. |
| **Implementing** | `impl-backend` | AWS IAM (se stack AWS) | Policies e roles para serviços. |
| **Implementing** | `impl-devops` (v1.44.0+) | Context7 | Resolucao de literais de IaC/CI/GitOps (Terraform resources, GitHub Actions, ArgoCD, etc.) ao materializar. Escopo restrito por query. |
| **Implementing** | `impl-devops` (v1.44.0+) | AWS IaC / AWS IAM / AWS Knowledge / AWS Pricing (se stack AWS) | Condicionais a stack AWS nos ADRs do Stack Gate: IaC (CloudFormation/CDK/CFN Lint), IAM (roles/OIDC trust policy), Knowledge (Well-Architected), Pricing (cost gates). Nunca `apply` — materializa + valida ate `plan`/`dry-run`. |
| **QA** | `qa-executor` | Playwright MCP | Execução de testes e2e, validação visual. |
| **Evolving** | `evolving-router` | — | Consultar estado de branches/PRs via `git`/`gh` CLI. Sem MCP. |
| **Transversal** | `git-ops` | — | Operações Git com human-gate via `git`/`gh` CLI. **v1.9.0+ — single-repo:** resolve `repositories.project` em `metadata.yaml` (cobre `{repo-root}/` inteiro: brain + app + core/). Antes de cada commit, sincroniza `git config user.*` local com `metadata.yaml#git_author` (committer canonico v1.9.0+). Sem MCP. |

### 9.4. Eficiência de Tokens com Context7

Context7 é poderoso mas pode inflacionar tokens se usado sem critério. Regras:

1. **Uma query por biblioteca por task.** Não consultar todas as bibliotecas de uma vez.
2. **Escopo restrito à funcionalidade.** Buscar a API/método específico necessário, não a documentação inteira do framework.
3. **Cache mental:** Se a mesma biblioteca já foi consultada nesta sessão para uma funcionalidade similar, não repetir a consulta.
4. **Fallback consciente:** Se Context7 não retornar resultado útil em uma consulta, usar `web_search` direcionado antes de tentar consultas mais amplas.
5. **Prioridade de consulta:** Framework principal (React, Next.js, etc.) > bibliotecas de estado/data > utilitários. Não consultar docs de utilitários triviais (lodash, date-fns) — usar conhecimento do modelo.

### 9.5. MCP na Pipeline de Branches

Quando uma evolution branch introduz stack nova (ex: branch "app-mobile" adiciona React Native à stack que antes era apenas web), os MCPs condicionais correspondentes são ativados para aquela branch:

- O Stack Gate em modo `extend` define novas decisões de stack.
- Os ADRs complementares habilitam MCPs correspondentes.
- Os agentes de lente em remodelagem de branch usam os MCPs da stack expandida.
- Exemplo: Branch "app-mobile" com React Native → Context7 consultado para docs React Native durante modelagem e implementação dessa branch.

### 9.6. Refinamentos de Modelagem Stack-Condicionais + Context7 para Termos de API (v1.33.0+)

Certos refinamentos de doutrina de modelagem são **stack-condicionais**: ativam apenas quando a stack decidida no Stack Gate inclui um ecossistema específico. A verificação segue a mesma mecânica da ativação condicional de MCP (§9.2 — ler os ADRs do Stack Gate em `{slug}-brain/gates/stack/`).

O mecanismo é genérico: quando um ADR de Stack Gate (`stack_adr.category` + `stack_adr.decision`) nomeia um framework para o qual existe uma camada de refinamento materializada em `_core/MODELING_PORTAL/stack-refinements/{stack-slug}/lens-{NN}-{slug}/`, o `lens-21-harness` e o `phase-2-orchestrator` consultam essa camada de refinamento (em adição ao core, refina — não substitui) + a skill protocolar da stack quando existir. Atualmente nenhum refinamento de stack está materializado; o tree carrega apenas a infra reutilizável (`_templates/`).

**Divisão de responsabilidade doutrina estável vs. termos de API (canônica):** a doutrina do ecossistema (skill + refinamento) é mantida **agnóstica de termos exatos de API** — no nível arquitetural amplo (conceitos como `tool`, `human-in-the-loop`, `workflow com estado`, `checkpoint/persistência`, `structured output`), nunca nomes literais de API que datam. Os **nomes concretos e atuais** da API são resolvidos em **runtime** pelo agente consumidor via **Context7** (prioridade alta; fallback `web_fetch`+`web_search`), no momento da materialização/modelagem, com escopo restrito por consulta. Assim a doutrina não desatualiza quando a API do ecossistema evolui, e o agente sempre confere se surgiu termo/capacidade novo. Esta divisão é generalizável a futuras stacks com refinamento materializado.

---
