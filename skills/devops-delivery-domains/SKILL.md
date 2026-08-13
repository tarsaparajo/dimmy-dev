---
name: devops-delivery-domains
description: "Skill protocolar canonica dos 12 DevOps Delivery Domains + 3 frameworks transversais que estruturam a postura de entrega de um projeto. Consumida por briefing-devops, lens-23-platform, lens-25-release, lens-17-observability, lens-19-cost, wave/spec-reviewers e impl-devops. NAO invocavel diretamente. Preserva: 12 dominios applicability-gated, escalas P0/P1/P2 + status declarado/foresight, anti-padroes, foresight prompts, doutrina foresight-gap-nao-silenciado."
non_user_invocable: true
protocol_skill_role: internal_canonical_reference
---

# Skill Protocolar — 12 DevOps Delivery Domains

**Tipo:** Skill protocolar interna, nao invocavel diretamente.
**Introduzida em:** v1.44.0.
**Consumidores primarios:** `briefing-devops` (agente de briefing da feature `/devops`), `lens-23-platform` + `lens-25-release` (lentes de modelagem — Onda 7).
**Consumidores secundarios:** `lens-17-observability`, `lens-19-cost`, `lens-13-orchestration`, `lens-22-systems`, `lens-32-static-code-quality`, `wave-reviewer`, `spec-reviewer`, `impl-devops`, `briefing-foresight` (quando foresight toca entrega).
**Companheira:** `skills/devops-production-protocol/SKILL.md` (a ponte de literais concretos — como cada dominio vira IaC/pipeline/config), `skills/harness-integration-planes/SKILL.md` (planes Operations/Cross-Cutting/Observability que viram insumo), `skills/security-domains/SKILL.md` (fronteira mecanica x hardening — ver §1).

---

## 1. Filosofia canonica

A **postura de entrega** de um projeto nao e uma lente isolada nem um checklist de ferramentas — e a **sintese acionavel transversal** sobre como o sistema sai da cabeca do arquiteto e chega ao usuario final em producao, de forma repetivel, segura e reversivel. Ela cai por cima de tres territorios que ja sao endereçados parcialmente em outras skills protocolares, mas que sem um centro de gravidade proprio ficam orfaos:

1. **A forma macro do sistema** — o tecido de infraestrutura descrito em `core/architecture-vision/` (agent orchestrator vs automation orchestrator, workers, event backbone, cache, tenancy). A postura de entrega decide *como esse tecido e provisionado e operado*.
2. **As fronteiras externas do sistema** — os planes onde o sistema toca o mundo (`skills/harness-integration-planes/SKILL.md`): Operations & Admin (⑫), Cross-Cutting (⑭ — CI/CD para artefatos de harness, secrets, config, policy-as-code), Observability & Feedback (⑩). A postura de entrega decide *como esses planes sao materializados como pipeline, IaC e runbook*.
3. **O ciclo de vida da entrega** — o territorio de platform/release engineering que nenhuma das duas skills acima cobre por completo: topologia de ambientes, promotion, build reproduzivel, gates de CI, CD progressivo, IaC, drift, DX/golden paths, custo.

A postura canonica do agente que consome esta skill e a de um **senior platform & delivery engineer**: nao um operador que carimba ferramentas da moda, mas um engenheiro que desenha o caminho da mudanca ate producao com melhores praticas, mapeia o que quebra a entrega, e — crucialmente — **descobre gaps de entrega especificos do projeto que nenhum catalogo generico preve**.

**Fronteira canonica com as Lentes 23/25/17/19.** As lentes de modelagem carregam eixos de decisao de **ferramenta concreta** (qual CI provider, qual IaC tool, qual controller GitOps, qual nivel SLSA, qual plataforma DORA) que so fecham no Stack Gate (Onda 7-8) e ganham Fase 2. Esta skill sintetiza a **postura de entrega acionavel na altitude do briefing** — o *que* deve ser verdade sobre a entrega, antes de a modelagem decidir o *com qual ferramenta*. E exatamente a relacao que `security-domains` tem com a `lens-16-risks`: sintese transversal upstream, nunca substituindo o aprofundamento da modelagem.

**Fronteira canonica com Security.** O dominio (8) `config-secrets-supply-chain` desta skill cobre a **MECANICA** da entrega (como o pipeline injeta config por ambiente, como o OIDC federa credenciais, como o scan roda no CI). Os **REQUISITOS de hardening** (o que o scan deve exigir, least-privilege da role de deploy, postura SLSA como controle) sao do dominio de `security-domains` + `security-production-protocol`. Os dois se referenciam; nenhum duplica o outro.

Por isso esta skill e, por construcao, uma **LENTE DE RECOMENDACAO — nunca de imposicao**. Ela tem duas metades inseparaveis:

- **Catalogo-ancora** (Secoes 2-5): 12 DevOps Delivery Domains + 3 frameworks transversais + escalas + anti-padroes. Vocabulario canonico, fundamental, exaustivo no que cobre — mas explicitamente incompleto por design.
- **Foresight prompts** (Secao 7 + por-dominio): perguntas que **forcam o agente a sair do catalogo** e procurar o gap de entrega proprio daquele projeto, daquele arquetipo de plataforma, daquele modelo de operacao.

---

## 2. Os 12 DevOps Delivery Domains canonicos (applicability-gated)

Cada dominio carrega: **Funcao**, **Por que e dominio separado**, **Categorias de medidas canonicas** (praticas fundamentais, denso e exaustivo), **Applicability heuristic** (quando aplica, por arquetipo de plataforma detectado), **Anti-padroes canonicos**, **Foresight prompts**, **Para detalhamento na modelagem (Lente N)**.

Convencao de aplicabilidade: dominios `(1)`-`(6)` e `(9)`-`(10)` sao **quase universais** (raramente `not_applicable` para um produto destinado a producao); dominios `(7)`(11)`(12)` variam com o arquetipo de plataforma e a maturidade operacional declarada.

**IDs canonicos dos 12 dominios** (vocabulario compartilhado por `/devops enrich --domain=<id>`, pelo campo `domain_id` do `schemas/core/devops-artifact-schema.md`, e como nome de arquivo `core/devops/{id}.md`):

| # | Dominio | `domain_id` canonico |
|---|---------|----------------------|
| 1 | Environment Topology & Promotion | `environment-topology-promotion` |
| 2 | Source Control & Delivery Workflow | `source-control-delivery-workflow` |
| 3 | Build, Artifacts & Registry | `build-artifacts-registry` |
| 4 | CI & Quality Gates | `ci-quality-gates` |
| 5 | CD, GitOps & Progressive Delivery | `cd-gitops-progressive-delivery` |
| 6 | IaC, Provisioning & Drift | `iac-provisioning-drift` |
| 7 | Runtime Platform & Scaling | `runtime-platform-scaling` |
| 8 | Config, Secrets & Supply Chain [MECANICA] | `config-secrets-supply-chain` |
| 9 | Release Observability & Incident (DORA) | `release-observability-incident` |
| 10 | Developer Experience & Golden Paths | `developer-experience-golden-paths` |
| 11 | Data Lifecycle Operations | `data-lifecycle-operations` |
| 12 | Cost Guardrails & FinOps | `cost-guardrails-finops` |

> Estes IDs sao **canonicos e nao-renomeaveis localmente** — renomear e drift. Projetos PODEM adicionar dominios proprios (catalogo non-limiting) com IDs novos, mas os 12 acima sao preservados.

---

### 2.1 Domain (1) — Environment Topology & Promotion

**Funcao:** Definir quantos ambientes existem, o que cada um representa, e como uma mudanca sobe de um para o outro com paridade e sem surpresa.

**Por que e dominio separado:** Todo o resto (build, CD, IaC) opera *dentro de* uma topologia de ambientes. Se a topologia e implicita ou os ambientes divergem (snowflake), toda promocao vira loteria — "funciona em staging, quebra em prod" e um problema de topologia, nao de codigo.

**Categorias de medidas canonicas:**
- **Ambientes nomeados e proposito claro** — dev / staging / prod no minimo; cada um com dono e proposito.
- **Environment parity** — ambientes diferem apenas em escala e dados, nunca em forma; divergencia e drift.
- **Promotion path explicito** — a mudanca sobe dev -> staging -> prod por um caminho unico e auditavel, nunca por atalho manual.
- **Ephemeral / preview environments** — ambiente efemero por PR quando o arquetipo pede (validacao isolada de mudanca).
- **Data seeding entre ambientes** — como dados de teste/fixtures chegam a ambientes nao-prod sem vazar PII de prod.
- **Configuracao por ambiente** — o que muda entre ambientes vive em config versionada, nunca hardcoded (cruza dominio 8).

**Applicability heuristic:** aplica a **qualquer** projeto destinado a producao. `not_applicable` apenas para scripts descartaveis ou provas de conceito sem deploy.

**Anti-padroes canonicos:**
- **Snowflake environment** — prod configurado a mao, irreproduzivel. Mitigacao: IaC (dominio 6) descreve todo ambiente.
- **Staging que nao parece prod** — paridade quebrada; bugs so aparecem em prod. Mitigacao: mesma forma via IaC + mesma config-shape.
- **Promotion manual sem trilha** — alguem "sobe" a mudanca clicando; sem auditoria. Mitigacao: promotion pelo pipeline.

**Foresight prompts:**
- Onde um ambiente diverge silenciosamente do que o IaC descreve?
- Existe algum caminho de mudanca que chega a prod SEM passar por staging?
- Como um dado de prod poderia vazar para um ambiente de preview via seeding?

> Para detalhamento na modelagem (Lente 23 — Platform): topologia concreta de ambientes, contas/projetos por ambiente, isolamento de rede.

---

### 2.2 Domain (2) — Source Control & Delivery Workflow

**Funcao:** Definir a topologia de repositorio e o fluxo pelo qual uma mudanca entra no codigo-fonte de forma que a entrega continua possa acontecer.

**Por que e dominio separado:** A entrega continua tem pre-requisitos no controle de fonte — trunk-based ou GitFlow, branch protection, required checks, CODEOWNERS. Uma estrategia de branch errada trava o CD (branches longevas quebram trunk-based deployment).

**Categorias de medidas canonicas:**
- **Topologia de repo** — mono-repo vs multi-repo, com criterio (coesao de deploy vs isolamento de ownership).
- **Branching strategy** — trunk-based (default canonico para CD, por _Accelerate_) vs GitFlow (release train).
- **Branch protection** — required status checks, revisao obrigatoria, no direct push em main.
- **CODEOWNERS** — dono por area, revisao roteada automaticamente.
- **Conventional commits / changelog** — quando release automatizado precisa derivar versao/notas.
- **Merge queue** — serializacao de merge para manter main sempre verde em repos de alto trafego.

**Applicability heuristic:** aplica a qualquer projeto versionado. Intensidade cresce com numero de contribuidores e frequencia de deploy.

**Anti-padroes canonicos:**
- **Branches longevas em CD trunk-based** — integracao adiada; merge hell. Mitigacao: feature flags + branches curtas.
- **Main sem branch protection** — push direto quebra o trunk. Mitigacao: required checks + no direct push.
- **Sem CODEOWNERS em repo multi-time** — revisao vira gargalo aleatorio. Mitigacao: ownership roteado.

**Foresight prompts:**
- A estrategia de branch escolhida e compativel com a postura de entrega (D3)? (CD trunk-based exige trunk-based.)
- Quem pode fazer push direto em main hoje, e isso deveria ser possivel?

> Para detalhamento na modelagem (Lente 25 — Release): branching strategy concreta, provider de merge queue, politica de required checks.

---

### 2.3 Domain (3) — Build, Artifacts & Registry

**Funcao:** Transformar codigo-fonte em um artefato imutavel, reproduzivel e versionado, construido UMA vez e promovido por todos os ambientes.

**Por que e dominio separado:** O principio **build-once-promote-many** e o coracao da confiabilidade de entrega — se cada ambiente reconstroi, cada ambiente pode divergir. O artefato e a unidade de promocao; sem ele, nao ha o que promover deterministicamente.

**Categorias de medidas canonicas:**
- **Build reproduzivel** — mesma entrada produz mesmo artefato (lockfiles, versoes pinadas, build hermetico quando possivel).
- **Toolchain declarada UMA vez** (v1.83.0+) — runtime e ferramentas do build vem de um bloco unico que o CI instala e o ambiente de desenvolvimento reproduz. Duas declaracoes independentes divergem por padrao, e a divergencia so aparece na execucao: o verde local e o vermelho do CI passam a ser sobre coisas diferentes. Mecanica em `devops-production-protocol` parte 03 §6.3.
- **Build-once-promote-many** — o artefato construido em CI e o MESMO em staging e prod; nunca rebuild por ambiente.
- **Imagens / containers** — quando containerizado, imagem versionada por digest, nao so por tag mutavel (`latest` e anti-padrao).
- **Registry** — artefatos vivem em registry versionado (container registry, package registry) com retencao e imutabilidade.
- **Versionamento de artefato** — SemVer ou versao derivada de commit; rastreavel do artefato ate o commit.
- **SBOM / proveniencia** — bill of materials do artefato (cruza dominio 8 e security supply-chain).

**Applicability heuristic:** aplica a qualquer projeto que produz um artefato deployavel (imagem, bundle, binario, pacote). PaaS que faz build a partir do source ainda tem artefato — so gerenciado pela plataforma.

**Anti-padroes canonicos:**
- **Rebuild por ambiente** — staging e prod constroem separado; divergem. Mitigacao: build-once, promova o digest.
- **Tag mutavel (`latest`)** — rollback impossivel, deploy nao-deterministico. Mitigacao: pin por digest/versao imutavel.
- **Artefato sem rastreio ao commit** — impossivel saber o que esta em prod. Mitigacao: versao derivada do commit.

**Foresight prompts:**
- Dado o que esta em prod agora, consigo apontar o commit exato que o gerou?
- Se eu precisar fazer rollback, o artefato da versao anterior ainda existe e e imutavel?

> Para detalhamento na modelagem (Lente 25 — Release): registry concreto, estrategia de versionamento, retencao de artefatos.

---

### 2.4 Domain (4) — CI & Quality Gates

**Funcao:** Rodar, a cada mudanca proposta, o conjunto de verificacoes que decide se a mudanca pode entrar — testes, lint, analise estatica, evals, gates de qualidade — antes de qualquer merge.

**Por que e dominio separado:** O CI e a fronteira de admissao do codigo. Ele integra os artefatos de verificacao produzidos por outras disciplinas (TDD do `impl-executor`, evals do `impl-eval-executor` via `ci/eval_workflow.yaml`, metricas estaticas da Lente 32) num unico gate de merge. Desenhar o pipeline de CI e distinto de escrever os testes.

**Categorias de medidas canonicas:**
- **Pipeline de CI disparado por PR + push em main** — nenhuma mudanca sem verificacao.
- **Gates de qualidade** — teste (unit/integration/e2e), lint/format, analise estatica (Lente 32 — complexity/duplication thresholds), type-check.
- **Gate de eval** — integra `{slug}-app/ci/eval_workflow.yaml` (do `impl-eval-executor`) SEM reescreve-lo, quando ha componente estocastico.
- **Required checks / merge-blocking** — gates que reprovam bloqueiam merge; nao sao advisory.
- **Caching de dependencias e build** — CI rapido; cache de deps/build/layers.
- **Flakiness management** — deteccao e quarentena de testes instaveis; retry controlado, nunca mascaramento.
- **Matrix builds** — quando multi-versao/multi-plataforma.

**Applicability heuristic:** aplica a qualquer projeto com controle de fonte + intencao de qualidade. `not_applicable` so para one-shot scripts.

**Anti-padroes canonicos:**
- **Gate advisory que ninguem respeita** — check falha mas merge acontece. Mitigacao: required checks bloqueantes.
- **CI lento sem cache** — dev espera 30min, comeca a pular o CI. Mitigacao: caching agressivo + paralelizacao.
- **Flaky test mascarado com retry infinito** — esconde regressao real. Mitigacao: quarentena + investigacao.

**Foresight prompts:**
- Qual verificacao critica (seguranca, eval adversarial, migracao de schema) NAO esta no gate de merge hoje?
- O gate de eval do componente estocastico esta wired no CI, ou so roda manual?

> Para detalhamento na modelagem (Lente 25 — Release + Lente 32 — Static Code Quality + Lente 8 — Tests): thresholds concretos, provider de CI, politica de flakiness.
>
> **Deployment Gate Policy (v1.59.0+).** A postura de gates que este dominio declara (required checks, gate de eval, thresholds de qualidade) e **formalizada** no `deployment_gate_policy` da Lente 25 (`schemas/modeling/deployment-gate-policy-schema.md`) — o contrato unico, applicability-gated, por dimensao (deterministico + estocastico) — e **enforçada** pelo `impl-devops` como required-check que bloqueia a promocao a producao. Fecha a cadeia briefing (postura de gates aqui) -> modelagem (contrato na Lente 25) -> implementacao (gate materializado no CD). O readiness `launch` e o preview consultivo do mesmo contrato.

---

### 2.5 Domain (5) — CD, GitOps & Progressive Delivery

**Funcao:** Levar o artefato aprovado ate producao de forma progressiva e reversivel, com o estado desejado declarado e reconciliado, e um caminho de volta sempre disponivel.

**Por que e dominio separado:** Deploy nao e o fim do CI — e uma disciplina propria com modos de falha proprios (deploy que quebra sem rollback, config drift entre o declarado e o real). GitOps (estado desejado em git, reconciliado por controller) e progressive delivery (canary/blue-green) sao respostas canonicas.

**Categorias de medidas canonicas:**
- **Estrategia de deploy** — rolling / blue-green / canary / shadow, com criterio por risco (referencia `system-planes-production-protocol` parte 05 para a semantica).
- **Rollback-first** — todo deploy tem caminho de volta testado ANTES de subir; rollback nao e improviso.
- **GitOps posture** — estado desejado declarado em git, reconciliado por controller; deriva detectada e corrigida.
- **Release orchestration** — ordem de deploy entre servicos, dependencias, health checks entre etapas.
- **Feature flag wiring** — separacao entre deploy (codigo em prod) e release (feature ligada); rollout por flag.
- **Progressive rollout** — % de trafego crescente com metricas de saude gateando a progressao (cruza dominio 9).

**Applicability heuristic:** aplica a qualquer projeto com deploy automatizado. Intensidade (canary vs rolling simples) cresce com o custo de um deploy ruim.

**Anti-padroes canonicos:**
- **Pipeline sem rollback** — deploy quebra, nao ha volta rapida. Mitigacao: rollback-first testado.
- **GitOps bypass** — alguem muda o cluster a mao, controller reconcilia de volta ou entra em conflito. Mitigacao: mudanca so via git.
- **Deploy = release acoplados** — nao da para subir codigo sem expor a feature. Mitigacao: feature flags.
- **Big-bang deploy** — 100% de uma vez em servico critico. Mitigacao: canary com metricas gateando.

**Foresight prompts:**
- Se o deploy que sobe agora quebrar em 2 minutos, qual e o caminho de volta e quanto tempo leva?
- Onde o estado real do ambiente pode divergir do declarado sem ninguem perceber?

> Para detalhamento na modelagem (Lente 25 — Release): controller GitOps concreto, estrategia canary (Argo Rollouts/Flagger), politica de rollback.

---

### 2.6 Domain (6) — IaC, Provisioning & Drift

**Funcao:** Descrever toda a infraestrutura como codigo versionado, provisionar a partir dessa descricao, e detectar/corrigir quando o real diverge do declarado.

**Por que e dominio separado:** Infraestrutura provisionada a mao (ClickOps) e irreproduzivel, imperita e o oposto de environment parity. IaC como fonte da verdade unica e o que torna ambientes reproduziveis e promotion confiavel.

**Categorias de medidas canonicas:**
- **IaC como fonte da verdade unica** — zero ClickOps; toda infra nasce do codigo.
- **Layout de modulos** — infra modularizada e reusavel; ambientes como composicao de modulos.
- **State management** — estado do IaC versionado, com lock, remoto e backupeado (quando a ferramenta usa state).
- **Plan/apply gates** — mudanca de infra passa por plan revisado antes de apply; apply em prod e human-gated.
- **Drift detection** — deteccao periodica de divergencia entre declarado e real; drift e alerta, nao surpresa.
- **Policy-as-code** — regras de conformidade (tags obrigatorias, sem recurso publico acidental) checadas no plan (cruza security + dominio 12).
- **IaC em PaaS** — mesmo em PaaS gerenciado, a config da plataforma vive como config-as-code versionada (nao clicada no dashboard).

**Applicability heuristic:** intensidade maxima para arquetipo cloud primitives / container platform; para PaaS gerenciado, reduz a config-as-code da plataforma. `not_applicable` raro (ate PaaS tem config versionavel).

**Anti-padroes canonicos:**
- **ClickOps** — infra clicada no console; irreproduzivel. Mitigacao: IaC descreve tudo.
- **State sem lock** — dois applies concorrentes corrompem o estado. Mitigacao: state remoto com lock.
- **Apply direto em prod sem plan revisado** — mudanca destrutiva silenciosa. Mitigacao: plan gate + human-gate no apply.

**Foresight prompts:**
- Qual recurso em prod hoje NAO esta descrito em IaC (nasceu de um clique)?
- Se o state do IaC fosse perdido, quanto da infra seria reconstruivel?

> Para detalhamento na modelagem (Lente 23 — Platform): ferramenta IaC concreta (Terraform/OpenTofu/Pulumi/CDK), backend de state, estrategia de modulos.

---

### 2.7 Domain (7) — Runtime Platform & Scaling

**Funcao:** Decidir onde e como as cargas de trabalho executam em producao e como escalam com a demanda.

**Por que e dominio separado:** A escolha de arquetipo de plataforma (cloud primitives vs PaaS vs container platform) condiciona todos os outros dominios — o que o pipeline entrega, como o IaC descreve, como o scaling acontece. E o dominio onde o pre-gate D1 aterrissa.

**Categorias de medidas canonicas:**
- **Arquetipo de plataforma** — cloud primitives (VMs/serverless/managed services + IaC) vs PaaS gerenciado vs container platform (K8s/ECS) vs hibrido.
- **Placement de workloads** — onde cada componente roda (frontend edge/CDN, workers, jobs agendados, agentes).
- **Scaling posture** — horizontal vs vertical, autoscaling por metrica, scale-to-zero para cargas intermitentes.
- **Capacity planning** — headroom, limites, protecao contra thundering herd (cruza system-planes borda).
- **Multi-regiao / disponibilidade** — quando o SLO exige; failover e replicacao.

**Applicability heuristic:** sempre aplicavel — o arquetipo (D1) determina a intensidade. PaaS gerenciado absorve muito desse dominio na plataforma.

**Anti-padroes canonicos:**
- **Escolher K8s "porque todo mundo usa"** — complexidade sem necessidade. Mitigacao: arquetipo dirigido por unit-economics e carga real.
- **Sem autoscaling em carga variavel** — ou paga demais ocioso, ou cai no pico. Mitigacao: scaling por metrica.
- **Single-region para SLO que exige HA** — indisponibilidade regional derruba tudo. Mitigacao: multi-regiao quando o SLO pede.

**Foresight prompts:**
- O arquetipo de plataforma escolhido (D1) e o mais simples que atende a carga real, ou herdado por moda?
- Onde uma carga intermitente esta pagando por recurso ocioso 24/7?

> Para detalhamento na modelagem (Lente 23 — Platform): orquestrador concreto (K8s/ECS/Lambda/Cloud Run), politica de autoscaling, topologia multi-regiao.

---

### 2.8 Domain (8) — Config, Secrets & Supply Chain [MECANICA]

**Funcao:** Gerenciar a mecanica de como config por ambiente, segredos e dependencias fluem pelo pipeline ate o runtime — sem vazar, sem long-lived keys, sem cadeia de suprimentos comprometida.

**Por que e dominio separado:** Config e segredo sao ortogonais ao codigo — mudam por ambiente sem mudar o artefato. A **mecanica** de como eles chegam ao runtime (config-as-code, secret manager, OIDC federation) vive aqui; os **requisitos de hardening** (o que scan deve exigir, least-privilege) sao do dominio de Security. Este dominio possui o *como*, Security possui o *o que deve ser verdade*.

**Categorias de medidas canonicas:**
- **Config por ambiente** — o que varia entre ambientes vive em config-as-code versionada; nunca hardcoded, nunca no artefato.
- **Secret management** — segredos em secret manager / vault; NUNCA em repo, log de CI, ou artefato. Referencia, nunca valor literal.
- **OIDC federation** — pipeline autentica na nuvem via OIDC (credencial efemera), NUNCA long-lived access keys no CI.
- **Supply chain (mecanica)** — dependency scanning, secret scanning e SAST rodam no CI como STEPS (o *que* eles exigem e requisito de security); lockfiles + verificacao de integridade.
- **SBOM / proveniencia** — geracao no build (cruza dominio 3).
- **Rotacao** — segredos e credenciais rotacionaveis; a mecanica de rotacao existe no pipeline/plataforma.

**Applicability heuristic:** aplica a **qualquer** projeto que tem config diferente por ambiente ou usa segredo. `not_applicable` praticamente nunca.

**Anti-padroes canonicos:**
- **Secret em repo / log de CI** — vazamento catastrofico. Mitigacao: secret manager + secret scanning gate.
- **Long-lived cloud keys no CI** — chave vazada = acesso permanente. Mitigacao: OIDC federation (credencial efemera).
- **Config hardcoded no artefato** — impossivel promover o mesmo artefato entre ambientes. Mitigacao: config injetada em runtime.

**Foresight prompts:**
- Qual segredo poderia acabar em um log de CI ou no bundle por algum caminho?
- O CI usa long-lived keys para acessar a nuvem, ou OIDC efemero?
- (Fronteira com Security) Os requisitos de hardening da supply-chain estao declarados em `core/security/`?

> Para detalhamento na modelagem (Lente 23 — Platform + Lente 12 — Integrations): secret manager concreto, provedor OIDC, ferramentas de scan. Requisitos de hardening -> `core/security/` (dominios secrets-key-management + config-secrets-supply-chain).

---

### 2.9 Domain (9) — Release Observability & Incident (DORA)

**Funcao:** Tornar a saude da entrega visivel e medivel, fechar o loop com metricas DORA, e ter um caminho definido de resposta quando um release causa incidente.

**Por que e dominio separado:** Deploy sem observabilidade de release e voo cego — nao se sabe se a mudanca melhorou ou piorou o sistema. As metricas DORA (deployment frequency, lead time, change failure rate, MTTR) sao o instrumento canonico de saude da entrega, distinto da observabilidade de runtime da aplicacao.

**Categorias de medidas canonicas:**
- **Golden signals wired por release** — latencia/trafego/erro/saturacao instrumentados e correlacionados ao deploy.
- **Metricas DORA** — deployment frequency, lead time for changes, change failure rate, MTTR — medidas e visiveis.
- **Deploy markers** — cada deploy marcado na observabilidade; correlacao release <-> regressao.
- **Incident response** — runbook de incidente, on-call (dimensionado por D5), escalonamento, postmortem.
- **Error budget gating** — orcamento de erro que bloqueia deploy arriscado quando esgotado (cruza SLO da Lente 17).
- **Rollback trigger automatico** — metricas de saude que disparam rollback no progressive delivery (cruza dominio 5).

**Applicability heuristic:** aplica a qualquer produto em producao com usuarios. Intensidade (DORA formal + error budget) cresce com criticidade e maturidade.

**Anti-padroes canonicos:**
- **Deploy sem marker** — impossivel correlacionar regressao ao release que a causou. Mitigacao: deploy markers.
- **On-call sem runbook** — incidente vira improviso as 3h. Mitigacao: runbook por classe de incidente.
- **Sem MTTR medido** — nao se sabe se a resposta a incidente esta melhorando. Mitigacao: DORA instrumentado.

**Foresight prompts:**
- Quando um release causa regressao, quanto tempo ate detectar e quanto ate reverter (MTTR)?
- Existe algum deploy que nao deixa marker na observabilidade?

> Para detalhamento na modelagem (Lente 17 — Observability + Lente 25 — Release): plataforma DORA concreta, definicao de error budget, runbooks.

---

### 2.10 Domain (10) — Developer Experience & Golden Paths

**Funcao:** Garantir que um desenvolvedor consegue subir o ambiente, entender o caminho padrao e entregar uma mudanca sem atrito nem conhecimento tribal.

**Por que e dominio separado:** A velocidade e a corretude da entrega dependem de quao facil e fazer a coisa certa. Golden paths (o caminho pavimentado e documentado para tarefas comuns) e scaffolding reduzem erro e onboarding. DX e um multiplicador de todos os outros dominios.

**Categorias de medidas canonicas:**
- **Bootstrap local** — um comando (ou poucos) sobe o ambiente de desenvolvimento; sem "funciona na minha maquina".
- **Bootstrap provado em diretorio LIMPO** (v1.83.0+) — o golden path e exercitado num clone efemero, nunca so na maquina de quem o escreveu: ali o estado local ja tinha o que falta ao proximo. Um bootstrap que so foi rodado onde ja funcionava nao foi testado, foi **assistido**. Mecanica em `devops-production-protocol` parte 03 §6.4.
- **Golden paths** — caminho pavimentado documentado para tarefas comuns (criar servico, adicionar endpoint, subir feature).
- **Scaffolding / templates** — geradores que produzem estrutura padronizada; padronizacao por construcao.
- **Docs-as-code** — documentacao de operacao versionada junto ao codigo; runbooks e ADRs no repo.
- **Tooling definitions** — ferramentas de dev padronizadas e versionadas (devcontainer, Makefile, task runner).
- **Standardization / governance** — convencoes de projeto aplicadas por lint/template, nao por revisao manual.

**Applicability heuristic:** aplica a qualquer projeto com mais de um desenvolvedor ou intencao de longevidade. Intensidade cresce com tamanho de time.

**Anti-padroes canonicos:**
- **"Funciona na minha maquina"** — ambiente local irreproduzivel. Mitigacao: bootstrap em um comando + devcontainer.
- **Conhecimento tribal** — so uma pessoa sabe subir a feature. Mitigacao: golden path documentado.
- **Padronizacao por revisao manual** — inconsistencia + gargalo humano. Mitigacao: scaffolding + lint.

**Foresight prompts:**
- Quanto tempo um dev novo leva do zero ate subir uma mudanca em prod?
- Qual tarefa comum hoje depende de conhecimento tribal de uma unica pessoa?

> Para detalhamento na modelagem (Lente 27 — Teams + Lente 25 — Release): golden paths concretos, ferramentas de scaffolding, platform engineering.

---

### 2.11 Domain (11) — Data Lifecycle Operations

**Funcao:** Operar o ciclo de vida dos dados em producao — migracoes de schema seguras, backup, restore, disaster recovery — sem perda nem downtime evitavel.

**Por que e dominio separado:** Dados sao stateful e irreversiveis de um jeito que codigo nao e. Uma migracao de schema mal feita ou um backup nunca testado sao classes de falha de entrega proprias, que a estrategia de deploy de codigo (dominio 5) nao cobre.

**Categorias de medidas canonicas:**
- **Migracao de schema expand-contract** — mudanca de schema em fases compativeis (expand, migrate, contract); nunca breaking em um passo.
- **Migracao acoplada ao deploy** — migracao roda no pipeline, ordenada em relacao ao deploy de codigo; rollback de schema pensado.
- **Backup** — backup automatizado, com politica de retencao; backup que ninguem restaurou nao existe.
- **Restore testado** — restore exercitado periodicamente; RTO/RPO medidos, nao presumidos.
- **Disaster recovery** — plano de DR com RPO/RTO definidos por criticidade.
- **Seeding entre ambientes** — dados nao-prod derivados sem vazar PII (cruza dominio 1 e privacy).

**Applicability heuristic:** aplica a qualquer projeto com persistencia stateful. `not_applicable` para produtos totalmente stateless.

**Anti-padroes canonicos:**
- **Migracao breaking em um passo** — deploy quebra clientes na janela de transicao. Mitigacao: expand-contract.
- **Backup nunca restaurado** — descobre-se que nao funciona no dia do desastre. Mitigacao: restore testado periodicamente.
- **RPO/RTO presumidos** — "temos backup" sem saber quanto se perde. Mitigacao: RPO/RTO medidos.

**Foresight prompts:**
- A proxima migracao de schema quebra clientes na janela entre deploy e migracao?
- Quando foi a ultima vez que o backup foi efetivamente restaurado num teste?

> Para detalhamento na modelagem (Lente 3 — Data + Lente 25 — Release): estrategia de migracao concreta, ferramenta de backup, RPO/RTO por dataset.

---

### 2.12 Domain (12) — Cost Guardrails & FinOps

**Funcao:** Manter o custo da infraestrutura visivel, atribuivel e sob guardrails, para que a entrega nao gere surpresa financeira.

**Por que e dominio separado:** Custo de nuvem cresce silenciosamente — um autoscaling sem teto ou um ambiente esquecido drena orcamento sem sinal. FinOps trata custo como cidadao de primeira classe da entrega, distinto do unit-economics de produto (Lente 19).

**Categorias de medidas canonicas:**
- **Budgets e alertas** — orcamento por ambiente/projeto com alerta antes do estouro.
- **Tagging / atribuicao** — todo recurso taggeado; custo atribuivel a time/ambiente/feature (showback/chargeback).
- **Right-sizing por ambiente** — nao-prod nao paga como prod; scale-down/scale-to-zero em ambientes ociosos.
- **Cost gates no pipeline** — estimativa de custo de mudanca de infra no plan (ex.: analise de custo do IaC no PR).
- **Cleanup de recursos orfaos** — ambientes efemeros e recursos abandonados destruidos automaticamente.

**Applicability heuristic:** aplica a arquetipos cloud primitives / container platform com custo variavel. PaaS gerenciado com preco previsivel reduz a intensidade; ainda aplica para budget/alerta.

**Anti-padroes canonicos:**
- **Custo sem guardrail** — autoscaling sem teto vira Denial-of-Wallet acidental. Mitigacao: budget + limite de scale.
- **Ambiente efemero que nunca morre** — preview de PR fechado ha meses ainda rodando. Mitigacao: cleanup automatico.
- **Custo sem atribuicao** — impossivel saber quem gasta o que. Mitigacao: tagging obrigatorio via policy-as-code.

**Foresight prompts:**
- Qual recurso escala sem teto e poderia gerar uma conta-surpresa?
- Quantos ambientes efemeros/recursos orfaos estao vivos sem dono agora?

> Para detalhamento na modelagem (Lente 19 — Cost): budgets concretos, estrategia de tagging, cost gates. Usa AWS Pricing MCP quando stack AWS.

---

## 3. Frameworks transversais globais

Alem dos 12 dominios, `core/devops/` materializa quatro docs globais transversais.

### 3.1 `_decisions-pre-gate` (D1-D5)

Registro do pre-gate humano de postura de plataforma, respondido antes do enrich:

- **D1 — Arquetipo de plataforma (OBRIGATORIA, bloqueia enrich):** cloud primitives | managed PaaS | hibrido | container platform.
- **D2 — Topologia de ambientes e promocao:** dev/prod | dev/staging/prod | + ephemeral por PR.
- **D3 — Postura de entrega:** continuous deployment trunk-based | continuous delivery com approval | release train.
- **D4 — Postura de IaC/GitOps:** IaC completo + GitOps | IaC parcial | plataforma gerencia.
- **D5 — Postura de operacao:** time dedicado/on-call | solo/dev-operado | managed/terceirizado.

Cada decisao registra: pergunta, opcoes apresentadas, escolha, racional, e quem decidiu (`operador` ou `agente-default`). D1 nunca tem default — sem ela, o enrich bloqueia.

### 3.2 `_platform-signals` (extensao do mecanismo `_stack-signals`)

Anexo NAO-VINCULANTE que captura, verbatim, os nomes concretos de stack/plataforma que o operador citou no pre-gate. Cada linha liga a tecnologia citada ao dominio/papel ubiquo que ela instancia. Estende o mecanismo de `core/architecture-vision/_stack-signals.md` com a coluna canonica:

- **`signal_class: operator_selected`** — o operador escolheu explicitamente esta stack. Vira **sugestao primaria/recomendacao default** do Stack Gate para aquela categoria (o gate a apresenta como opcao principal; so diverge se o operador contrariar explicitamente no gate).
- **`signal_class: mentioned`** — a stack foi citada como ideia/tendencia. Entrada ponderada pelo Stack Gate, que pode divergir com racional.

`binding_status: non_binding_signal` sempre. O Stack Gate (Onda 7-8) e o unico ponto de congelamento; este anexo alimenta o gate como sinal, nunca o substitui.

### 3.3 `_delivery-invariants`

Invariantes de entrega que atravessam multiplos dominios — os principios inegociaveis da postura de entrega deste projeto:

1. **Build-once-promote-many** — o artefato e construido uma vez e promovido; nunca rebuild por ambiente.
2. **Zero ClickOps** — toda infra e config nascem de codigo versionado.
3. **Sem credencial long-lived** — OIDC federation no lugar de access keys estaticas no CI.
4. **Rollback-first** — todo deploy tem caminho de volta testado antes de subir.
5. **Environment parity** — ambientes diferem em escala e dados, nunca em forma.
6. **Promotion auditavel** — mudanca sobe por um caminho unico e rastreavel.
7. **Segredo nunca em claro** — nunca em repo, log de CI, artefato; sempre referencia.
8. **Capacidade provada, nunca presumida** (v1.83.0+) — todo passo de instalacao ou provisionamento prova a **capacidade que o passo seguinte usa**, nunca a existencia do artefato. Um binario responde a `--version` por um atalho e falha no comando real um passo depois, com a causa **deslocada** do ponto onde nasceu; um container que existe no registro nao e um container que **sobe**. Vale igual para toolchain de CI, imagem publicada e referencia externa cuja sintaxe e valida mas cujo alvo pode nao existir.

### 3.4 `_pipeline-map`

Mapa macro (Mermaid, materializado LAZY como `_planes-map` do system-planes) do fluxo de entrega deste projeto: provisionamento (IaC) -> build (artefato imutavel) -> CI (gates) -> promotion (ambientes) -> CD (progressive delivery) -> operacao (observabilidade de release + incidente). Mostra onde cada dominio aplicavel se materializa no fluxo.

---

## 4. Escalas canonicas

Toda medida carrega **prioridade** e **status** — identicas as escalas de `security-domains` (vocabulario canonico compartilhado do plugin).

### 4.1 Prioridade

- **P0 — critico.** Sem esta medida a entrega e insegura ou irreversivel: deploy sem rollback em servico critico, secret em claro no pipeline, migracao breaking sem expand-contract, long-lived key no CI, ClickOps em prod. Bloqueante: nao avanca para producao com P0 aberto.
- **P1 — alto.** Lacuna seria de entrega sem catastrofe imediata (sem canary em servico de risco medio, sem drift detection, CI sem cache tornando o ciclo lento). Resolver antes de escala.
- **P2 — medio / hardening.** Robustez incremental (golden path faltante, cost tagging parcial, DORA nao-instrumentado). Oportunista.

### 4.2 Status

- **declarado** — a medida esta cravada no briefing ou no `core/` (o operador a descreveu). Conhecida e endereçada.
- **foresight** — lacuna de entrega que NAO esta declarada; descoberta pelo agente via foresight prompts. Um P0 `foresight` e o achado de maior valor desta skill — e dispara a doutrina da Secao 6.

---

## 5. Anti-padroes transversais canonicos

Anti-padroes que cruzam multiplos dominios — os mais perigosos porque a deteccao exige correlacao:

1. **ClickOps** — infra provisionada a mao; irreproduzivel. Mitigacao: IaC como fonte da verdade.
2. **Snowflake environment** — ambientes divergentes; "funciona em staging". Mitigacao: environment parity via IaC.
3. **Rebuild-per-environment** — cada ambiente reconstroi; divergencia. Mitigacao: build-once-promote-many.
4. **Secret no repo / log de CI** — vazamento catastrofico. Mitigacao: secret manager + secret scanning gate.
5. **Long-lived cloud keys no CI** — chave vazada = acesso permanente. Mitigacao: OIDC federation efemera.
6. **Pipeline sem rollback** — deploy quebra sem volta. Mitigacao: rollback-first testado.
7. **Migracao sem expand-contract** — schema breaking quebra clientes na janela. Mitigacao: fases compativeis.
8. **GitOps bypass** — mudanca manual no cluster fora do git. Mitigacao: estado desejado so via git.
9. **"Funciona na minha maquina" sem golden path** — ambiente local irreproduzivel. Mitigacao: bootstrap padronizado.
10. **Custo sem guardrail** — autoscaling sem teto vira Denial-of-Wallet. Mitigacao: budget + limite (cruza security abuse/DoS).
11. **Gate advisory ignorado** — check falha mas o merge/deploy acontece. Mitigacao: gates bloqueantes.
12. **Backup nunca restaurado** — descobre-se quebrado no desastre. Mitigacao: restore testado periodicamente.

---

## 6. Doutrina foresight-gap-nao-silenciado

Herdada verbatim de `security-domains` §6 (mesma doutrina canonica). Quando o agente descobre, via foresight prompts, um gap **P0 com status `foresight`** — uma lacuna de entrega fundamental que NAO esta cravada no briefing — esse gap **NAO pode ser marcado como resolvido** por uma simples `/canonize core/devops/`. Canonizar o artefato empirico nao fecha a lacuna: o briefing continua sem a contramedida narrativa.

O ciclo canonico de fechamento de um foresight-gap P0 de entrega e:

```
descoberta (foresight prompt) ->
  modelagem (Lente 23 Platform / Lente 25 Release / Lente 17 Observability) ->
    propagacao ao briefing (a contramedida vira narrativa canonica) ->
      SO ENTAO re-stamp do core/devops/ (briefing_version_at_last_update atualizado)
```

Enquanto o gap nao esta coberto pela modelagem + propagado ao briefing, o artefato mantem `silence_canonization_alert: false`. Impede o anti-padrao de "carimbar entrega" — re-stampar a versao fingindo que o gap foi resolvido quando foi apenas documentado.

---

## 7. Foresight prompts canonicos (a parte NAO-limitante)

Alem dos foresight prompts por-dominio (Secao 2), o agente aplica este conjunto de perguntas universais a TODO projeto, para achar o gap de entrega que e proprio daquele sistema:

1. **Deploy sem volta:** Onde um deploy quebrado NAO tem caminho de volta rapido e testado?
2. **Drift silencioso:** Onde um ambiente pode divergir do que o IaC descreve sem ninguem perceber?
3. **Segredo em transito:** Onde um segredo pode atravessar o pipeline em claro (log de CI, artefato, variavel exposta)?
4. **Onboarding travado:** O que impede um dev novo de subir o ambiente e entregar uma mudanca em pouco tempo?
5. **Migracao destrutiva:** Qual proxima mudanca de dados quebra clientes na janela entre deploy e migracao?
6. **Custo desgovernado:** Qual recurso escala sem teto e poderia gerar conta-surpresa (Denial-of-Wallet acidental)?
7. **Gate ausente:** Qual verificacao critica NAO esta no gate de merge/deploy hoje (roda so manual, ou nem roda)?
8. **Rebuild divergente:** Existe algum ambiente que reconstroi o artefato em vez de promover o mesmo?

Estas perguntas sao o coracao NAO-limitante: o catalogo diz *o que normalmente existe*; os foresight prompts forcam o agente a descobrir *o que falta so aqui*.

---

## 8. Matriz Domain x Lente consumidora
### `related_lenses[]` e DERIVADO da matriz — nunca preenchido com o minimo (v1.94.0+)

O schema de cada catalogo declara um **minimo** de `related_lenses[]` (as consumidoras primarias), e o minimo virou, na pratica, **o valor**: preenche-se as duas lentes exigidas e pronto.

**O problema e que o proprio catalogo ja diz outra coisa.** A secao *"Matriz Domain x Lente consumidora"* deste documento lista, por dominio, **todas** as lentes que o consomem — e frequentemente sao cinco, seis, sete. Cumprir o minimo, portanto, **afirma um consumo que a propria taxonomia nega**: o artefato declara que duas lentes o consomem enquanto a matriz, no mesmo repositorio, lista sete.

A consequencia e a que o campo existia para evitar: `briefing-ingest` le `related_lenses[]` para dizer **quais lentes sao afetadas** por uma canonizacao, e passa a listar duas onde deveria listar sete. **As cinco restantes nao sao avisadas de que ha substrato novo** — e nenhuma delas sabe que perdeu alguma coisa.

**A regra:** `related_lenses[]` de um doc de dominio e a **linha daquele dominio na matriz** — todas as lentes com marca de consumo (`●` primaria ou `◐` parcial). O minimo do schema continua sendo minimo: **piso, nunca alvo**.

### O executor: derivar no ATO da materializacao (v1.100.0+)

A regra da v1.94.0 e normativa e o verificador existe — **e nada no caminho automatico o executa**. A Categoria AD vive no `plugin-coherence-check`, que e **skill**, nao hook: ela roda quando um humano a invoca, e **nenhuma capacidade transversal a invoca ao encerrar**.

Medido: **12 artefatos escritos sob a v1.94.0 sairam TODOS com o minimo do schema** (3 lentes), enquanto as linhas corretas da matriz vao de **4 a 8** — um dominio manda 8, outro 7, outro 5, outro 4. **Nada avisou**: rebuild limpo, `broken: 0`, gate de frontmatter mudo, agente escritor sem passo que conferisse. **Teriam sido canonizados assim.**

**Duas metades, e as duas usam dado que ja esta no repositorio:**

1. **No agente escritor** — passo de materializacao que deriva `related_lenses[]` da **linha da matriz**, que esta **no mesmo documento que o agente ja le integralmente**.
2. **No motor** — para artefato com `domain_id`, comparar com a linha da matriz e emitir **`related_lenses_below_matrix`** quando divergir sem `related_lenses_exceptions`.


**Excecao declarada, nunca silenciosa.** Quando o autor conscientemente omite uma lente que a matriz marca, a omissao entra no proprio artefato:

```yaml
related_lenses_exceptions:
  - lens: "lens-NN-{slug}"
    reason: string        # POR QUE esta lente nao e avisada, apesar da matriz
```

Sem a excecao explicita, a divergencia entre `related_lenses[]` e a matriz e **erro**, e nao escolha — e e assim que o `plugin-coherence-check` a trata.


**Lente 23 (Platform)** e **Lente 25 (Release)** sao as consumidoras **PRIMARIAS** — juntas consomem os 12 dominios. As demais consomem subconjuntos.

| Domain | 23 Platform | 25 Release | 17 Obs | 19 Cost | 13 Orch | 22 Systems | 32 Static |
|---|:---:|:---:|:---:|:---:|:---:|:---:|:---:|
| (1) Environment Topology & Promotion | ● | ● | | | | ◐ | |
| (2) Source Control & Delivery Workflow | | ● | | | | | ◐ |
| (3) Build, Artifacts & Registry | ◐ | ● | | | | | |
| (4) CI & Quality Gates | | ● | | | | | ● |
| (5) CD, GitOps & Progressive Delivery | ◐ | ● | ◐ | | ◐ | | |
| (6) IaC, Provisioning & Drift | ● | ◐ | | ◐ | | | |
| (7) Runtime Platform & Scaling | ● | | ◐ | ◐ | | ● | |
| (8) Config, Secrets & Supply Chain | ● | ◐ | | | | ◐ | |
| (9) Release Observability & Incident | | ● | ● | | ◐ | | |
| (10) Developer Experience & Golden Paths | | ● | | | | ◐ | ◐ |
| (11) Data Lifecycle Operations | ◐ | ● | | | | ◐ | |
| (12) Cost Guardrails & FinOps | ◐ | | ◐ | ● | | | |

Notacao: `●` consumidor forte, `◐` consumidor parcial/contextual.

**Leitura:** Lente 23 (Platform) ancora os dominios de substrato (IaC, runtime, config, ambientes). Lente 25 (Release) ancora os dominios de fluxo (source workflow, build, CI, CD, DORA, DX, data ops). Lente 19 (Cost) especializa-se em (12) com toques em (6)(7). Lente 17 (Observability) consome (9) forte. Lente 32 (Static Code Quality) cruza (4) nos gates de CI.

---

## 9. Como esta skill e consumida

### 9.1 Pelo `briefing-devops` (feature `/devops`)

1. Le esta skill **integralmente** + `devops-production-protocol` (repertorio de praticas concretas).
2. Roda o pre-gate D1-D5 (D1 obrigatorio, bloqueia enrich sem arquetipo de plataforma).
3. Detecta quais dos 12 dominios sao **aplicaveis**, aplicando as `applicability heuristics` contra o arquetipo de plataforma + superficies declaradas no briefing + insumos (`core/architecture-vision/`, `core/system-planes/`, `core/harness/`).
4. Para cada dominio aplicavel, materializa `core/devops/{domain}.md` com medidas densas marcadas `[declarado|foresight, P0/P1/P2]` + secao "Stack bindings" quando plataforma declarada.
5. Materializa os 4 globais: `_decisions-pre-gate.md`, `_platform-signals.md`, `_delivery-invariants.md`, `_pipeline-map.md`.
6. Aplica os foresight prompts universais (Secao 7).
7. Apresenta Sistematizacao Preview ao operador antes de gravar (human-gate). Sugere `/canonize core/devops/` quando estabilizado — respeitando a doutrina da Secao 6 para gaps P0-foresight.

### 9.2 Pelas `lens-23-platform` e `lens-25-release` (Onda 7)

1. No passo de Consulta ao Portal, consultam tambem esta skill protocolar.
2. Quando `core/devops/` esta canonizado no briefing, leem **integralmente** como input empirico prioritario.
3. Modelam os dominios aplicaveis com ferramenta concreta (pos-Stack Gate ganham Fase 2).
4. Os foresight-findings P0 viram itens de modelagem de primeira classe; a doutrina da Secao 6 governa o fechamento.
5. **Finding `devops_canonical_not_consulted` severidade `critical`** quando `core/devops/` esta canonizado mas a lente nao o consultou.

### 9.3 Pelas lentes secundarias, reviewers e impl-devops

- `lens-17-observability` consome (9); `lens-19-cost` consome (12); `lens-13-orchestration` consome (5); `lens-22-systems` consome (7)(1); `lens-32` cruza (4).
- `wave-reviewer`/`spec-reviewer`: dominio aplicavel ausente sem justificativa = finding `devops_domain_gap` severidade `medium`; anti-padrao declarado que reaparece = `unmitigated_delivery_antipattern` severidade `high`; gap P0-foresight silenciado indevidamente por `/canonize` = `foresight_gap_silenced` severidade `critical`.
- `impl-devops` le esta skill + `devops-production-protocol` para materializar IaC/pipelines/config conforme os dominios canonizados; `impl-reviewer` verifica fidelidade via `devops_fidelity_gap`.

---

## 10. Invariantes desta skill (versionamento)

- **12 dominios + 4 globais preservados na integra.** Vocabulario canonico do plugin — nao renomeaveis localmente. Renomeacao exige bump major + migracao.
- **Dominios sao EXTENSIVEIS por projeto (NON-LIMITING).** Um projeto PODE adicionar dominios proprios quando seu modelo de entrega expoe uma superficie que o catalogo nao nomeia. O catalogo e ancora, nao teto.
- **Dominios podem ser `not_applicable` com justificativa — nunca removidos.**
- **Escalas P0/P1/P2 + status declarado/foresight sao fixos.**
- **Doutrina foresight-gap-nao-silenciado e invariante.**
- **Fronteira mecanica x hardening com security e invariante.** Este dominio possui a mecanica da entrega; `security-domains` possui os requisitos de hardening. Nenhum duplica o outro.

---

## 11. Referencias cruzadas canonicas

- **Skill companheira (ponte de literais concretos):** `skills/devops-production-protocol/SKILL.md` — como cada dominio vira IaC/pipeline/config de producao.
- **Skill companheira (planes externos):** `skills/harness-integration-planes/SKILL.md` — Operations (⑫), Cross-Cutting (⑭), Observability (⑩) sao os planes onde os dominios se materializam.
- **Skill irma (fronteira mecanica x hardening):** `skills/security-domains/SKILL.md` — dominio (8) desta skill possui a mecanica; security possui os requisitos.
- **Lentes consumidoras primarias:** Lente 23 (Platform) + Lente 25 (Release) — Onda 7 — destino canonico dos 12 dominios.
- **Lentes consumidoras secundarias:** Lente 17 (Observability), 19 (Cost), 13 (Orchestration), 22 (Systems), 32 (Static Code Quality).
- **Agente escritor:** `agents/briefing/briefing-devops.md`.
- **Agente de implementacao:** `agents/implementing/impl-devops.md`.
- **Empirical Canonical:** `core/devops/` — apontado pelo briefing via `/canonize` quando aprovado; header dos artefatos declara `canonical_topic: devops_architecture`.
