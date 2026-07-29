---
parent: _core/ARCHITECTURAL_PLAYBOOK.md
split_axis: secoes
discriminator: secao-04-fases-do-plugin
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

> ⚠️  **FRAGMENTO DE CONJUNTO COESO (P19)** — Este arquivo é uma parte do substrato fragmentado `_core/ARCHITECTURAL_PLAYBOOK.md` (eixo `secoes`, discriminador `secao-04-fases-do-plugin`). Ele NÃO é autossuficiente. Para entender o Playbook como verdade arquitetural completa, leia o conjunto coeso via `/brain-query cohesive ARCHITECTURAL_PLAYBOOK` ou abra o índice em `_core/ARCHITECTURAL_PLAYBOOK.md` e siga os `must_read_together_with[]` listados no frontmatter.
>
> **Conjunto coeso:** índice + 15 seções (§0–§14) = 16 arquivos.


---

## 4. Fases do Plugin — Orquestração Macro

### 4.1. Fluxo de fases

```
BRIEFING → MODELING (9 ondas + 2 gates) → SDD → IMPLEMENTING → EVOLVING
                ↑                              ↑
   Architecture Decision Gate          Stack Decision Gate
   (entre Onda 1 e Onda 2)            (entre Onda 7 e Onda 8)
```

**Cada onda de modelagem segue o padrão DAG → modelagem → Wave Review:**

```
[DAG da Onda N] → modelagem das lentes da Onda N → [Wave Review da Onda N] → [DAG da Onda N+1] → ...
```

- **Decision Axes Gate (DAG)** trava as decisões dos eixos de cada lente da onda como input estruturado, antes da modelagem começar. As lentes leem `_dag.md` e modelam dentro do escopo decidido — não reabrem eixos. Eixos transversais (Architecture Gate / Stack Gate) ficam read-only no DAG. Phase 2 herda DAG da Fase 1.
- **Wave Review** é revisão semântica consultiva pós-onda. Compara conteúdo da onda com briefing + ondas anteriores + DAG + gates + trunk canônico (quando track é branch). Sete categorias: `coverage_gaps`, `internal_incoherences`, `canonical_divergences`, `dag_drift`, `dag_drift_from_canonical` (eixo da branch reaberto silenciosamente vs. trunk), `ubiquitous_language_drift`, `canonical_adr_invalidation_check` (branch que invalida ADR canônico sem declarar `reopen` no `_mode.md`). `critical` bloqueia avanço com opção de override registrado. Read-only sobre Brain canônico, write-enabled sobre relatório em `reviews/`. Complementar (não substituto) ao `gap-radar` (estrutural).

**Active Track como pré-requisito de toda operação no Brain:** todo agente que lê ou escreve no Brain resolve `metadata.yaml#active_track` antes. `type=trunk` ou `type=branch` resolve o path da pista corrente. Mudança de track somente via `/track` (humano-iniciado) ou `evolving-router` (ao criar branch nova).

**Progresso da pipeline por track (v0.12.0+, completo em v0.12.1+, populado integralmente em v0.12.4+):** o estado de avanço da pipeline (current_phase, current_wave, waves_completed, dag_completed, gates_completed, phase_2_completed, sdd_progress, last_activity_at) **não é global** — vive em `metadata.yaml#tracks.<track-id>`. `tracks.trunk` cobre a track canônica. `tracks.branches[<slug>]` cobre cada evolution branch ativa, criada pelo `evolving-router` quando a branch nasce ou pelo `/track` quando o usuário ativa branch legacy sem registro. A partir de **v0.12.4**, `/init` popula o bloco completo de `tracks.trunk` no template (current_phase=briefing, current_wave=null, waves_completed=[], dag_completed=[], gates_completed={architecture: null, stack: null}, phase_2_completed=false, sdd_progress={deliveries_spec: 0, deliveries_planned: 0, deliveries_implemented: 0}, last_activity_at=now) — antes desse bump, projetos recém-criados disparavam auto-migração falso-positiva no primeiro `/status` ou `/track`. Skills que avançam pipeline (`/model`, `/dag`, `/gate-arch`, `/gate-stack`, `/phase2`, `/spec`, `/plan`, `/task`, `/implement`) escrevem em `tracks[<active>]`, não em campos globais — e respectivamente os agentes `sdd-slice`, `sdd-planner`, `impl-orchestrator` e `phase-2-orchestrator` fazem o mesmo. `/status` reporta a track corrente; `/status --all-tracks` enumera todas. Gates em branches têm estados enriquecidos: `inherited` (não tocou — herda canônico), `extend` (decidiu slot novo), `reopen` (invalidou ADR canônico). Phase 2 em branches transita de `inherited` (nunca tocou Fase 2) para `false` (em andamento) e para `true` (concluída) — nunca volta a `inherited`. Múltiplas branches em paralelo mantêm contagens independentes — `/track <branch>` alterna automaticamente o progresso exibido. Ao trocar de track no `/track switch`, **warning detectivo não-bloqueante (v0.12.4)** alerta caso haja tasks em `in_progress` ou wave/spec-review pendente na track corrente, registrando `pending_at_switch_out` em `tracks[<atual>]` se o usuário confirmar prosseguir.

### 4.2. Fase de Briefing

**Objetivo:** Produzir briefing estruturado, tecnicamente preciso, agnóstico de stack, em linguagem técnica não-dúbia.

**Agentes envolvidos:**
- `briefing-ingest` — Ingestão incremental. A cada turno do usuário, atualiza o documento estruturado. Preserva o que já foi capturado, integra novo conteúdo no lugar arquitetural correto. Organiza por domínios e subdomínios (vocabulário DDD: bounded contexts, subdomínios). Usa linguagem técnica concisa mas **mantendo o nível de detalhamento e contextualização do usuário integralmente** — não trunca, não resume a ponto de perder contexto. Detecta contextos nos detalhes do usuário e separa por domínios. Confirma com o usuário quando algo é ambíguo e pode ter múltiplas interpretações.
- `briefing-foresight` — Foresight cirúrgico. Sob demanda ou proativamente em momentos estratégicos, vasculha o briefing e traz possibilidades de expansão horizontal e vertical baseadas no que já foi dito. Entrega sugestão em saída estruturada com: oportunidade, racional, riscos, vantagens, trade-offs. Usuário decide se incorpora. Se incorporado, o plugin expande horizontalmente.
- `briefing-radar` — Radar de cobertura. Lê o briefing à luz das ondas de modelagem subsequentes e identifica brechas de produto — áreas que o briefing ainda não cobriu e que serão necessárias para que a modelagem avance sem bloqueio. Não elicita requisitos (isso é da modelagem) nem decide stack. Aponta lacunas de visão de produto e estrutura conceitual. Sugere incrementos; o que o usuário decidir, incorpora; o que não quiser, não incorpora.
- `briefing-deepen` (v1.48.0+) — Briefing Depth Auditor. Postura de **senior product editor / depth auditor**. Terceira capacidade de QUALIDADE do briefing ao lado de `briefing-foresight` e `briefing-radar` (NAO e posture designer transversal — nao materializa `core/`). Audita PROFUNDIDADE (nao expansao): opera sobre o que JA existe no briefing (+ substratos `core/` canonizados) e encontra o que esta opaco/sub-detalhado — jornadas mencionadas mas nao narradas, regras de dominio vagas, pipelines sem estagios, atores sem fronteira, edge cases silenciosos dentro de fluxos ja declarados, e sobretudo decisoes de produto implicitamente abertas ("X ou Y?") mais baratas de decidir agora (human-gate) do que descobrir abertas na modelagem. Classifica a opacidade em **10 Opacity Classes** (le a skill protocolar `deepen-opacity-classes` — 10 classes + decision cards + boundary map + regra de deferral ao DAG). Litmus vs foresight: expansao adiciona o que NAO existe; deepening detalha o que EXISTE. Fronteira vs DAG: captura decisoes de DONO DE PRODUTO e **defere eixos de modelagem ao DAG** (`deferred_axes[]`), nunca pre-empta a lente. Modos `scan` (mapa de opacidade read-only) e `resolve` (default: mapa -> decision cards com hard human-gate nos P0 de produto -> detalhamento -> entrega via `briefing-ingest`). Flags `--section=` e `--class=`. Momento canonico: **apos a familia transversal (`/security`), antes de `/readiness`** (contexto maximo); uma passada leve `scan` cedo (pos-product-vision) tambem e legitima. Emite finding soft `briefing_depth_gaps_open` (medium, nao-bloqueante) via readiness/radar e grava frontmatter `depth_audit: {last_run_at, open_p0, open_total, deferred_axes[]}` no briefing. Reusavel na fase Evolving como os demais agentes de briefing.
- `briefing-resolver` — Resolução de ambiguidade e prevenção de contradição. Quando o usuário fala algo que contradiz o que já foi dito, **avisa ANTES de implementar**. Mostra o que mudaria, o que já está consolidado que seria afetado, e pede confirmação. Resolve ambiguidade perguntando antes de ingestar. Também aplica linguagem técnica correta antes da ingestão (sem ambiguidade de nomenclatura).
- `briefing-harness` (v1.21.0+) — Cognitive Harness Designer. Detecta os agentes IA descritos no briefing e materializa em `core/harness/` a estrutura canonica das 9 Harness Dimensions (Identity, Context, Memory, Skills, Protocols, Communication, Permission, Control, Observability) com sub-itens preservados na integra da skill protocolar `harness-9-dimensions`. Modos `list` (apenas inventario do descrito) ou `enrich` (foresight cirurgico para fechar lacunas + anti-padroes possiveis). NAO escreve system prompts na integra — declara diretrizes ricas para destrinchamento na Lente 21. Sistematizacao Preview com human-gate bloqueante antes de gravar. Apos estabilizado, canonizavel via `/canonize core/harness/` com sincronia bilateral.
- `briefing-system-planes` (v1.21.0+) — System Integration Planes Designer. Detecta quais dos 14 Integration Planes canonicos (Channel, Edge, Durable Workflow, Pre-Processing, Identity Tenancy, Context Assembly, Reasoning, Action, HITL, Observability, Outbound, Operations, Persistence, Cross-Cutting) o projeto efetivamente toca e materializa em `core/system-planes/` com diagramas Mermaid, matriz Plane x Harness Dimension aplicada, decisoes cross-plane invariantes, failure modes, anti-padroes cross-plane, e bindings de stack quando briefing menciona tecnologias (Kestra, LangChain, Postgres, Twilio, etc.). Modos `list` ou `enrich` simetricos ao `briefing-harness`. Apos estabilizado, canonizavel via `/canonize core/system-planes/` com sincronia bilateral.
- `briefing-security` (v1.27.0+; **360 em v1.45.0+**) — Security Posture Designer. Postura explicita de **senior cybersecurity foresight analyst**. Le o briefing + todo o `core/` (incluindo `core/harness/`, `core/system-planes/`, `core/architecture-vision/` e `core/devops/` como insumos — a passada adversarial cobre tambem o desenho de entrega, pois supply-chain/CI-CD hardening precisa do devops existir) e materializa em `core/security/` os 12 Security Domains canonicos applicability-gated + frameworks transversais globais (`_posture-decisions` com o pre-gate leve S1-S3 v1.45.0+, `_threat-model` com STRIDE, `_transversal-invariants`, `_owasp-coverage` Web/API/LLM Top 10) + um doc por dominio aplicavel com medidas densas marcadas `[declarado|foresight, P0/P1/P2]` + **stack bindings** quando a stack foi declarada. Faz um **pre-gate leve de postura S1-S3** (nao-bloqueante — "captura, nao pergunta": jurisdicoes/regimes, authn, apetite de risco). Consome `security-production-protocol` (v1.45.0+) para dar densidade acionavel as medidas (o *como* concreto: headers/CSP, rate-limit, hashing, OIDC, sandbox, RLS). Aplica-se a **qualquer arquetipo de projeto** (nao so agentico). Modos `list` ou `enrich` simetricos ao `briefing-harness`. Posicao canonica: **por ultimo na familia transversal — apos `/harness` + `/system-planes` + `/data-vision` + `/devops` + `/compliance`, antes de `/readiness`** (cadeia `/harness -> /system-planes -> /data-vision -> /devops -> /compliance -> /security`). Le skill protocolar `security-domains`. Apos estabilizado, canonizavel via `/canonize core/security/` — Lente 16 (Risks) consome obrigatoriamente + Lente 20 (Governance) consome `core/compliance/` como fonte primaria e `privacy-compliance` + `_posture-decisions` como secundaria (v1.68.0+ — fronteira: a obrigacao e do `/compliance`, a mecanica de protecao e daqui); na implementacao, impl-backend/impl-executor consultam os controles e impl-reviewer verifica `security_fidelity_gap`. Doutrina **foresight-gap-nao-silenciado** preserva P0 de foresight nao-cravados ate a modelagem fechar. Fronteira com devops: security possui os REQUISITOS de hardening, devops a MECANICA da entrega. **Fronteira com compliance (v1.68.0+):** o `/compliance` declara **A OBRIGACAO** (o QUE cada regime exige) e roda antes; o Domain 11 daqui, re-escopado na mesma release, carrega **A MECANICA DE PROTECAO** (o COMO) e consome `core/compliance/_regime-map.md` + `_obligation-register.md`; o pre-gate S1 e minerado de `_posture-decisions.md` (C1) quando `core/compliance/` existe.

- `architecture-vision-writer` (v1.43.0+) — Architecture Vision Writer. Capacidade transversal **pre-briefing** (par arquitetural do `product-vision-writer`). A partir de `core/product-vision/` materializado, escreve a **visao arquitetural que cobre a visao de produto**: cruza as 9 Harness Dimensions com os 14 Integration Planes, organiza por bounded context com linguagem ubiqua (glossario Blocos 4/5/6), e descreve a forca de trabalho agentica (agentes nomeados, especificacao de system prompt, tools, handoffs, loops) e o tecido de infraestrutura (agent orchestrator vs automation orchestrator, workers, event backbone, cache, tenancy) no nivel de **papel ubiquo — sem congelar stack**. A skill casca `/architecture-vision` faz um **pre-gate humano de 5 decisoes estruturais** (topologia de orquestracao, espinha de execucao, autoridade/HITL, postura de raciocinio, memoria inter-sessoes) + captura de sinais de stack. Camada **nao-vinculante upstream** (`non_binding_upstream: true`) — os gates (Architecture, Stack) sao os pontos de congelamento; o anexo `_stack-signals.md` alimenta o Stack Gate como sinal. Le a metodologia `architecture-vision-narrative` (estilo) + `harness-9-dimensions` + `harness-integration-planes` (taxonomia) + `harness-production-protocol` + `system-planes-production-protocol` (praticas de producao). Materializa em `core/architecture-vision/`; apos `/canonize`, `/harness` e `/system-planes` consomem como insumo upstream e cortam fino por cima. Posicao canonica: **depois de `/product-vision`, antes de `/harness` + `/system-planes`**.

- `briefing-devops` (v1.44.0+) — DevOps & Delivery Architect. **Membro da familia transversal** (apos `briefing-data-vision`, antes de `briefing-compliance`; cadeia `/harness -> /system-planes -> /data-vision -> /devops -> /compliance -> /security`; postura explicita de **senior platform & delivery engineer**). Le o briefing + todo o `core/` (incluindo `core/architecture-vision/`, `core/harness/` e `core/system-planes/` como insumos) e materializa em `core/devops/` os 12 DevOps Delivery Domains applicability-gated (environment-topology-promotion, source-control-delivery-workflow, build-artifacts-registry, ci-quality-gates, cd-gitops-progressive-delivery, iac-provisioning-drift, runtime-platform-scaling, config-secrets-supply-chain, release-observability-incident, developer-experience-golden-paths, data-lifecycle-operations, cost-guardrails-finops) + quatro globais (`_decisions-pre-gate`, `_platform-signals`, `_delivery-invariants`, `_pipeline-map`). A skill casca `/devops` faz um **pre-gate humano D1-D5 de postura de plataforma** — **D1 (arquetipo: cloud primitives | PaaS | hibrido | container platform) e OBRIGATORIA e bloqueia o enrich**. Aplica-se a **qualquer produto destinado a producao**, com qualquer arquetipo de plataforma. Modos `list` ou `enrich` simetricos aos irmaos. Camada **nao-vinculante** — o Stack Gate e o freeze; o anexo `_platform-signals.md` alimenta o gate como sinal (`signal_class: operator_selected` = sugestao primaria). Le as skills protocolares `devops-delivery-domains` (taxonomia) + `devops-production-protocol` (praticas de producao, ponte de literais concretos). Posicao canonica: **apos `briefing-data-vision`, antes de `briefing-compliance`**. Apos `/canonize core/devops/`, as Lentes 23 (Platform) + 25 (Release) consomem obrigatoriamente; doutrina **foresight-gap-nao-silenciado** preserva P0 de foresight de entrega. Fronteira com security: devops possui a mecanica da entrega, security possui os requisitos de hardening.

- `briefing-data-vision` (v1.46.0+) — Data & Analytics Vision Designer. **Membro da familia transversal** (apos `briefing-system-planes`, antes de `briefing-devops`; cadeia `/harness -> /system-planes -> /data-vision -> /devops -> /compliance -> /security`; postura explicita de **senior data & analytics architect**, na altitude do briefing). Le o briefing + todo o `core/` (incluindo `core/architecture-vision/`, `core/harness/`, `core/system-planes/` e `core/devops/` como insumos — usa `architecture-vision` + os planes `⑥ Context Assembly` e `⑬ Persistence` do system-planes + a `Memory` do harness como fronteiras ja desenhadas, e nao as redesenha) e materializa em `core/data-vision/` os 11 Data Domains applicability-gated (data-plane-topology, product-signal-strategy, data-product-catalog, data-contract-posture, data-quality-doctrine, lineage-provenance-scope, experimentation-readiness, analytical-activation-loop, data-retention-tiering-intent, ai-data-provenance, cross-surface-data-consistency) + o global `_boundary-map.md` (fronteiras herdadas dos insumos) + um doc por dominio aplicavel. A skill casca `/data-vision` faz um **pre-gate leve de postura V1-V3** (nao-bloqueante — "captura, nao pergunta": maturidade analitica alvo, apetite de experimentacao, postura de proveniencia de dados de IA). Aplica-se a **qualquer produto com superficie de dados** (nao so agentico). Modos `list` ou `enrich` simetricos aos irmaos. Le a skill protocolar `data-vision-domains` (taxonomia). **Possui production-protocol proprio desde v1.68.0** (`data-vision-production-protocol`, conjunto coeso P19 de 5 partes: contratos e evolucao de schema, pipelines e quality gates, instrumentacao e taxonomia de eventos, retencao/tiering/lineage operacional, experimentacao e activation loops) — a v1.68.0 reverteu, de forma estrita, a doutrina anterior de "sem protocolo proprio": a **fronteira permanece** (Lente 03 = substrato fisico de persistencia; Lente 26 = tracking plan concreto + metodo estatistico), mas nenhuma das duas carregava o **repertorio de producao no impl-time**, e era esse vazio que o protocolo preenche. Posicao canonica: **apos `briefing-system-planes`, antes de `briefing-devops`** (pipeline transversal: `/harness -> /system-planes -> /data-vision -> /devops -> /compliance -> /security -> /readiness`). Apos `/canonize core/data-vision/`, as Lentes 03 (§4.5) + 26 (§4.5) consomem obrigatoriamente (finding `data_vision_canonical_not_consulted`); na implementacao, `impl-reviewer` verifica `data_vision_fidelity_gap` (§3.8). Doutrina **foresight-gap-nao-silenciado** preserva P0 de foresight de dados ate a modelagem fechar.

- `briefing-compliance` (v1.68.0+) — Regulatory & Compliance Posture Designer. **Membro da familia transversal** (apos `briefing-devops`, antes de `briefing-security`; cadeia `/harness -> /system-planes -> /data-vision -> /devops -> /compliance -> /security`; postura explicita de **senior regulatory & compliance strategist**, na altitude do briefing). Sua capacidade definidora e a **varredura**: le TODO o briefing + TODO o `core/` (`product-vision`, `architecture-vision`, `harness`, `system-planes`, `data-vision`, `devops`, `brand`/`wireframes` e engines empiricas) procurando tudo que precisa ser descrito e narrado em conformidade, para que nenhuma obrigacao passe despercebida quando as lentes da modelagem passarem. Materializa em `core/compliance/` os 12 Compliance Domains applicability-gated (regulatory-landscape-jurisdictions, privacy-data-protection-regimes, cross-border-transfer-residency, records-evidence-audit-trail, third-party-processors-dpa, accessibility-inclusion, consumer-protection-commerce, sector-financial-payments, sector-health, ai-governance-algorithmic-accountability, tax-fiscal-invoicing, certifications-attestations) + tres globais (`_posture-decisions` com o pre-gate C1-C3, `_regime-map` com regime x jurisdicao x gatilho + regimes nao incidentes + horizonte regulatorio, `_obligation-register` com cada obrigacao carregando prioridade, status, **dono downstream obrigatorio** e evidencia exigida). A skill casca `/compliance` faz um **pre-gate leve C1-C3** (nao-bloqueante — "captura, nao pergunta": jurisdicoes e mercados-alvo, postura de regime, ambicao de evidencia). Modos `list` ou `enrich` simetricos aos irmaos. Le as skills protocolares `compliance-domains` (taxonomia) + `compliance-production-protocol` (o *como cumprir* em producao). **Reversao formal da doutrina de folding de compliance (v1.45.0).** A doutrina anterior negava a existencia de uma capacidade `/compliance` sob a premissa de que seriam "as mesmas medidas"; a premissa era falsa — um dominio de seguranca responde *como proteger*, nunca *qual regime incide, que dever cria, em que prazo e com que evidencia* — e o folding deixava regimes inteiros sem lar (acessibilidade legal, protecao do consumidor, obrigacao fiscal, saude, financeiro, governanca de IA). A fronteira pos-reversao: `/compliance` = **A OBRIGACAO**; `/security` Domain 11 (re-escopado na mesma release) = **A MECANICA DE PROTECAO**; Lente 20 (Governance) = **O LAR DE MODELAGEM** (controle -> requisito, RACI, cadencia de auditoria, prova auditavel), consumindo `core/compliance/` como **primaria**; familia F4 do `content-writing-protocol` = **A AUTORIA** do texto legal (human-gate obrigatorio); `/strategic-map` "compliance map" = camada agnostica preservada. O `_obligation-register.md` e o contrato anti-duplicacao: obrigacao sem dono downstream e lacuna, nao registro. Apos `/canonize core/compliance/`, a Lente 20 consome obrigatoriamente (finding `compliance_canonical_not_consulted`, `critical`) e as Lentes 28/16/3/26/29 como secundarias (`high`); na implementacao, `impl-reviewer` verifica `compliance_fidelity_gap`. **Nao e aconselhamento juridico** — produz o mapa de deveres na altitude de engenharia de produto para validacao juridica humana. Doutrina **foresight-gap-nao-silenciado** preserva P0 de foresight regulatorio ate a modelagem fechar.

**Saída estruturada:** Briefing em formato definido pelo schema `schemas/briefing/briefing-schema.md`, organizado por domínios, com hierarquia de títulos e parágrafos.

**Imutabilidade do trunk:** O trunk (`briefing.md`) congela quando a pipeline avança para Modeling. A partir desse ponto é snapshot histórico imutável. Única exceção: correção de erro factual via fix direto (Rota E).

**Briefing consolidado (descontinuado em v1.7.0):** `briefing-consolidated.md` foi removido do plugin. A fonte viva canonica e o trunk (`briefing/briefing.md`) ou seu conjunto coeso (`briefing/parts/` quando fragmentado por P19). Branches consultam o trunk diretamente via `/brain-query cohesive cs-briefing-{slug}` quando fragmentado, ou leitura direta quando monolito. **Motivacao:** o arquivo derivado tinha lifecycle complexo, ficava orfao no grafo na maioria dos projetos, e duplicava informacao ja entregue pelo conjunto coeso P19.

**Evolution branches (v1.7.0+):** Demandas que exigem modelagem são construídas em evolution branches isoladas (`briefing/branches/{NNN}-{branch-slug}/`, onde `NNN` e o indice cronologico canonico — ver `_core/BRANCH_FOLDER_NAMING.md`). O `briefing-ingest` opera em **modo branch** (alvo = `branch-briefing.md`) sem alterar o trunk. Branches leem o trunk como contexto macro. Schema do manifesto: `schemas/project/branch-manifest-schema.md`.

**Critério de prontidão para modelagem:** Completude suficiente nas dimensões que alimentam Posicionamento, Requisitos e Oportunidades (Onda 0). O agente `briefing-radar` avalia e apresenta lacunas residuais com recomendação explícita de complementação. A skill `/readiness` aciona essa avaliação.

**Reentrada (Evolving):** Os agentes de briefing são reutilizados na fase Evolving. Em modo branch, `briefing-ingest` opera sobre `branch-briefing.md`. O contexto macro é lido **diretamente do trunk** (v1.7.0+ — `briefing-consolidated.md` descontinuado), via `/brain-query cohesive cs-briefing-{slug}` quando fragmentado por P19.

### 4.3. Fase de Modeling

**Objetivo:** Modelar o sistema em **32 lentes** (v1.23.0+) organizadas em 9 ondas com 2 gates, produzindo artefatos documentais no Brain com saída estruturada por lente.

**Princípio fundamental (v1.13.0+):** Cada lente tem um agente dedicado. O conteúdo canônico de cada lente vive no **MODELING_PORTAL** (`_core/MODELING_PORTAL/core/lens-NN-{slug}/taxonomy.md` + `axis-cross.md`), e é **consultado canonicamente** pelo agente correspondente — taxonomy traz termos canonicos em ingles + filosofia + heuristicas + bibliografia + ferramentas + anti-padroes + conexoes; axis-cross traz eixos + 7 arquetipos canonicos A-G + regras invalidas R1-RN + heuristicas calibracao. O DAG da onda (`_dag.md`) é input estruturado das decisões. **Substrato legado `MODELING_FRAMEWORK.md` foi DEPRECATED em v1.13.0** (preservado para referência histórica, sunset em v2.0.0). A razão da consulta canônica: o agente precisa dominar o contexto canônico para identificar tudo o que é pertinente ao projeto a partir do briefing e das decisões anteriores, e produzir saída estruturada que contemple toda a abrangência possível.

**Reentrada na Modelagem (Evolving com branches):** Quando agentes de lente são reacionados pelo `evolving-feature` em contexto de branch, a contextualização a partir do trunk é obrigatória:
1. **Ler modelagem existente no trunk** (read-only) como contexto macro — o agente precisa saber o que já está consolidado.
2. **Ler o `branch-briefing.md`** como fonte da demanda da branch.
3. **Identificar a relação branch ↔ trunk** para a lente: a branch está expandindo (conceitos novos), estendendo (ampliando existentes sem mudar semântica), ou substituindo (alterando semântica)?
4. A saída da remodelagem deve fazer sentido no contexto macro do trunk — não pode conflitar com decisões consolidadas salvo quando a propagação `replace` for explicitamente autorizada.
5. A responsabilidade de injetar este contexto é do **orquestrador** (`evolving-feature`), não do agente de lente individualmente — o agente de lente recebe o contexto e opera sobre ele.

**Fluxo de dados como atributo transversal:** Fluxo de dados NÃO é uma lente única — é um atributo que cada lente trata no seu nível de granularidade: sistêmico (Lente 22), infraestrutura (Lente 23), aplicação (Lente 6), componente (Lente 7), evento/causalidade (Lente 11), configuração (Lente 9), analítico (Lente 26), cross-superfície (Lente 31), com recorte ortogonal por dados pessoais (Lente 28) e por propagação de código (Lente 25). Cada agente de lente deve tratar o fluxo de dados no seu nível sem duplicar o de outra lente.

#### Agentes por lente — construção

Para **cada uma das 32 lentes** (v1.23.0+), o agente correspondente segue a Rota 5 da seção 8.7:

1. **Consultar canonicamente** o MODELING_PORTAL: `_core/MODELING_PORTAL/core/lens-NN-{slug}/taxonomy.md` (termos canonicos + filosofia + heuristicas + ferramentas + anti-padroes) + `_core/MODELING_PORTAL/core/lens-NN-{slug}/axis-cross.md` (eixos + 7 arquetipos canonicos A-G + regras invalidas R1-RN + heuristicas calibracao) — fonte canonica v1.13.0+. Cross-reference com `_core/DECISION_AXES_BY_LENS.md` para eixos consolidados. **Substrato legado `_core/MODELING_FRAMEWORK.md` foi DEPRECATED em v1.13.0** (preservado para referência histórica, sunset em v2.0.0).

1.1. **Detectar plataformas pertinentes do projeto** lendo `metadata.yaml#applications` (P18) + briefing. Para cada plataforma do conjunto canonico (backend-saas, mobile-native, mobile-hybrid, browser-extension, desktop-native, cli-tool, wordpress-plugin, embedded-iot, webhook-receiver), verificar se a lente toca essa superficie no projeto.

1.2. **Resolver delta per-plataforma per-lente** para cada plataforma detectada (modo agentico canonico v1.13.0+):
   - **Path canonico:** `{slug}-brain/modeling/wave-{N}/lens-{NN}-{slug}/platforms/{plataforma}/{taxonomy,axis-cross}.md`.
   - **Se existir** (gerado em onda anterior, em evolving, ou materializado manualmente), carregar como **delta canonico** que **complementa** (nao substitui) o core do MODELING_PORTAL.
   - **Se nao existir**, **gerar on-demand** usando os moldes em `_core/MODELING_PORTAL/platforms/_templates/{platform-lens-taxonomy,platform-lens-axis-cross}.template.md` como estrutura + heranca canonica explicita do core (`inherits_from: "core/lens-{NN}-{slug}/{taxonomy,axis-cross}.md"`) + densidade-alvo **15-20kB** (delta enxuto e denso — captura apenas o que e proprio da combinacao lente×plataforma sem duplicar o core; ferramentas + bibliografia + APIs especificas + anti-padroes + arquetipos adaptados + cross-platform rules tipicamente cabem nesse range).
   - **NUNCA duplicar conteudo do core no delta** — delta carrega apenas o que e especifico da plataforma (Manifest V3 em browser-extension, dark mode + dynamic type em mobile-native, RTOS + power budgets em embedded, etc.).
   - **Cross-platform consistency:** se o projeto tem N plataformas, deltas precisam respeitar regras de consistencia entre superficies para a mesma lente (cross lens-31).
   - **Frontmatter dos deltas gerados:** `density_target_kb: "15-20"` + `density_actual_kb` (registrado apos geracao) + `inherits_from: "core/lens-{NN}-{slug}/{taxonomy,axis-cross}.md"` + `generated_by: "lens-{NN} agent v1.13.0"` + `generated_at` + `generation_mode: "agentic_on_demand"`. Tamanho fora da faixa-alvo dispara revisao: muito curto (< 10kB) sinaliza cobertura insuficiente; muito longo (> 25kB) sinaliza potencial duplicacao com o core.
   - **Arquivos vivem no Brain do projeto, NAO no plugin.** O plugin nao tem deltas pre-feitos em `MODELING_PORTAL/platforms/{plataforma}/lens-NN/` — apenas os 2 templates moldes em `MODELING_PORTAL/platforms/_templates/`.

1.3. **Compor contexto de modelagem** combinando `core canonico` (universal, do plugin) + `deltas per-plataforma` (especificos, do projeto) — o agente opera sobre a composicao, nao sobre uma camada apenas.

2. **Carregar o schema de saída** de `schemas/modeling/per-lens/lens-{NN}-schema.md`.
3. **Ler o briefing** do projeto em `{slug}-brain/briefing/briefing.md`.
4. **Ler as modelagens anteriores** das ondas precedentes — paths concretos conforme Rota 5: `{slug}-brain/modeling/wave-{N}/lens-{NN}-*.md`.
5. **Ler as decisões de gate** quando aplicável: `{slug}-brain/gates/architecture/adr-*.md` e/ou `gates/stack/adr-*.md`.
6. **Avaliar quais sub-recortes da lente são pertinentes** ao projeto específico, baseado no briefing e nas decisões anteriores.
7. **Produzir saída estruturada** seguindo o schema, contemplando tudo o que foi identificado como pertinente. Cada eixo de decisão é avaliado e posicionado.
8. **Gravar em** `{slug}-brain/modeling/wave-{N}/lens-{NN}-{nome}.md` com frontmatter contendo `id`, `wave`, `version`, `sources[]`, `consumers[]`.
9. **Referenciar fontes** — campo `sources[]` no frontmatter lista os artefatos que alimentaram a modelagem.
10. **Identificar lacunas** — se a lente expõe buraco em onda anterior, devolver à onda competente (NUNCA resolver localmente).

#### Agentes por lente — expansão de saída estruturada

Os schemas de saída por lente (`schemas/modeling/per-lens/`) devem ser construídos para cobrir **toda a abrangência possível** descrita no framework, com:
- Campos obrigatórios para o que todo projeto precisa endereçar naquela lente.
- Campos opcionais para sub-recortes que só se aplicam a certos projetos.
- Cada eixo de decisão como campo com as opções estruturadas.
- Seção de referências cruzadas (fontes que alimentaram, projeções que consome).
- Seção de lacunas detectadas para devolução.

Nem todo projeto ativa toda a abrangência, mas o schema precisa estar pronto para o caso em que ativa.

#### Architecture Decision Gate

**Posição:** Entre Onda 1 e Onda 2.

**Agente:** `gate-architecture/architecture-gate.md`

**Pré-requisito canônico (v1.6.1+):** o gate só inicia se `reviews/wave-1/_review.md` da onda anterior existir e seus findings críticos estão `resolved` ou cobertos por override ativo (TTL canônico de 14 dias). Reaproveita o contrato de TTL chain enforcement implementado em `impl-executor`/`impl-reviewer` Step 0 (H1+H2). Razão: Architecture Gate congela **forma** sobre as 6 lentes das Ondas 0-1 — abrir o gate sobre lentes com `coverage_gap`, `internal_incoherence` ou `dag_drift` críticos pendentes propaga dissonância para os 14 ADRs e para todas as ondas seguintes. Pré-condição substitui orientação narrativa pré-v1.6.1 (declarada apenas em `/dag` e `/model`).

**Instruções estratégicas:** O agente do Architecture Gate deve carregar na íntegra o conteúdo de `_core/STRATEGIC_ARCHITECTURAL_CHOICES.md` — todas as 14 camadas de decisão, todos os eixos, todas as tabelas de opções com recomendações e atenções, todas as combinações estratégicas comuns, toda a leitura estratégica. NÃO truncar, NÃO resumir. O agente precisa de toda essa abrangência para:
- Identificar todas as lacunas de decisão arquitetural a partir das modelagens da Onda 0 e Onda 1.
- **Apresentar combinações estratégicas como ponto de partida** quando o projeto se encaixa num padrão conhecido (SaaS simples, saúde/clinical, enterprise modular, plugin-based, commerce/marketplace, multi-superfície). As 6 combinações do ESCOLHAS servem como acelerador — o usuário pode adotar uma combinação e ajustar, em vez de decidir cada camada do zero.
- Apresentar cada decisão com trade-offs em saída estruturada.
- Aplicar **regras práticas**: produto multi-superfície torna Headless + BFF quase compulsório; produto agentic torna evals + idempotência + cost monitoring + audit-first compulsórios.
- Aguardar decisão humana para cada item.
- Produzir ADRs após aprovação.

**Saída estruturada:** Schema em `schemas/gates/architecture-gate-schema.md`. Cada decisão vira ADR com: enunciado, opções consideradas, decisão tomada, racional ancorado nas modelagens, dependências com outras decisões do gate, premissas que justificam revisão futura.

**Schema de saída para o usuário (antes da decisão):** Para cada slot de decisão não resolvido:
- `decision_slot`: Camada de decisão (ex: "Estilo Macro de Arquitetura")
- `pertinent_context`: O que das Ondas 0-1 informa esta decisão
- `options`: Array de opções com nome, descrição, recomendação, riscos, trade-offs
- `dependencies`: Quais outras decisões do Gate esta afeta
- `recommendation`: Opção recomendada com racional
- `human_decision`: Campo a ser preenchido pelo usuário

#### Stack Decision Gate

**Posição:** Entre Onda 7 e Onda 8.

**Agente:** `gate-stack/stack-gate.md`

**Pré-requisito canônico (v1.6.1+):** o gate só inicia se `reviews/wave-7/_review.md` da onda anterior existir e seus findings críticos estão `resolved` ou cobertos por override ativo (TTL canônico de 14 dias). Mesmo contrato e mesma razão do Architecture Gate (acima): Stack Gate congela **matéria** sobre lentes da Onda 7 (Plataforma, Release, Custo) — abrir o gate sobre lentes com críticas pendentes propaga dissonância para todas as decisões de stack e para a Fase 2 inteira.

**Instruções estratégicas:** O agente do Stack Gate deve analisar retroativamente **todas as ondas anteriores** (0-7) e as decisões do Architecture Gate para identificar **todos os slots de tecnologia concreta** que precisam ser preenchidos. Carregar na íntegra a seção "Lentes que imprescindivelmente passam por fase 2 após Stack Gate" de `_core/MODELING_AND_STACK_PIPELINE.md` — **as 15 lentes (v1.26.0+ — anteriormente 14; Lens 32 Static Code Quality adicionada)** que precisam de fase 2. NÃO truncar, NÃO resumir.

**Saída estruturada:** Schema em `schemas/gates/stack-gate-schema.md`. Para cada slot:
- `stack_decision_slot`: Lacuna identificada (provedor, framework, ferramenta, etc.)
- `pertinent_lenses`: Lentes que motivam a decisão
- `recommended_options`: Opções com trade-offs, custos estimados, maturidade, ecossistema
- `recommendation_rationale`: Racional baseado nas modelagens anteriores
- `human_decision`: Campo a ser preenchido pelo usuário

#### Fase 2 das 15 lentes (v1.26.0+) e Onda 8 — sequenciamento pós-Stack Gate

Após o Stack Gate, dois fluxos ocorrem:

1. **Fase 2 das 15 lentes (v1.26.0+)** (3, 7, 8, 10, 11, 12, 13, 17, 21, 22, 23, 25, 26, 31, **32**) — reprocessadas pelo mesmo agente da lente, agora operando em **modo Phase 2**: com as tecnologias concretas decididas no Stack Gate. Cada agente de lente deve distinguir claramente entre modo Phase 1 (agnóstico, pré-Stack Gate) e modo Phase 2 (contextualizado com stack concreta). A fronteira agnostic ↔ concrete é explícita nas instruções do agente. **Lens 32 entrou na Fase 2 em v1.26.0+** pois `static_analysis_tool` tem opções concretas pós-Stack Gate (SonarQube Community vs SonarCloud vs Qodana Ultimate vs CodeClimate vs CodeScene vs Codacy vs DeepSource), plugins linguagem-específicos dependem do stack escolhido (Python → Pylint/Ruff + SonarQube Python; JS/TS → ESLint + SonarQube JS; Java → SpotBugs/PMD + SonarQube Java), e gates CI/CD dependem do provider escolhido em Lens 25 (GitHub Actions vs GitLab CI vs Azure DevOps vs Buildkite vs CircleCI).

2. **Onda 8** (lentes 8, 18, 26, 30, **32**) — modelagem de Testes, Evolução, Analytics, Suporte e **Static Code Quality (Lente 32, v1.23.0+)**, que também se beneficiam das tecnologias concretas do Stack Gate. **Lente 32 (v1.23.0+)** formaliza metricas estaticas de qualidade de codigo (cyclomatic + cognitive complexity + module/function size + nesting depth + maintainability index + code duplication + tooling) como disciplina canonica do plugin, separada da Lente 8 (Tests) que cobre metricas dinamicas (coverage + mutation testing — exigem execucao). Treze eixos canonicos no DAG (oito thresholds + cinco estendidos: threshold_strategy, new_code_period_policy, hotspot_detection, static_quality_owner, trend_dashboard). Skill `/quality` invocavel para gerar relatorio contra thresholds modelados. Cross-pedido com `_core/CODE_QUALITY_PRINCIPLES_CATALOG.md` (v1.22.0+): principio `static_quality_gates` resolve parametros dinamicamente desta lente.

Note que as lentes 8, 26 e **32 (v1.26.0+)** aparecem em ambos os fluxos — são modeladas na Onda 8 E reprocessadas na Fase 2. O `phase-2-orchestrator` coordena a sequência da Fase 2. A Onda 8 segue a sequência normal de ondas.

#### Autorregulação entre ondas

- Cada onda só é concluída quando suas lentes estão modeladas no nível necessário para alimentar a próxima.
- O `gap-radar` vasculha ondas anteriores quando nova onda expõe lacuna.
- Lacunas são devolvidas à onda competente com apontamento explícito do que falta.
- O avanço é bloqueado enquanto houver lacuna detectável.

### 4.4. Fase de SDD

**Objetivo:** Traduzir modelagem consolidada em trabalho executável — specs, planos, fatias, tasks.

**Referência canônica:** `_core/SDD_PIPELINE.md` — carregar na íntegra nos agentes de SDD.

**Pré-condições de entrada (condição de bloqueio):** O SDD só inicia quando os seguintes 12 artefatos existem de forma estável no Brain: Posicionamento e Requisitos consolidados (Lentes 24 e 2), modelo de domínio com bounded contexts nomeados (Lente 1), cenários BDD de comportamento (Lente 4), modelo de eventos e causalidade (Lente 11), modelo de sistemas com subsistemas identificados (Lente 22), modelo de integrações com contratos (Lente 12), mapa de superfícies de cliente (Lente 31), modelo de times e ownership (Lente 27), estratégia de testes (Lente 8), estratégia de release (Lente 25), estratégia de observabilidade (Lente 17), e ADRs dos dois Gates publicados na Lente 18. O `sdd-substrate` valida existência de cada um antes de iniciar — lacuna em qualquer deles é condição de bloqueio, não problema a contornar.

**Regime de regressão graciosa:** Em projetos com subsistema único, o substrato colapsa naturalmente: mapa de subsistemas com uma entrada, matriz de contratos vazia ou apenas contratos externos, política de fluxo trivial. O vocabulário é o mesmo; a complexidade é proporcional à realidade do sistema. Não há "modo simples" separado.

**Agentes:**
- `sdd-substrate` — Consolida substrato: mapa de subsistemas, matriz de contratos, mapa de superfícies operacional, modelo de ownership, cardápio de políticas de fluxo. O cardápio de políticas é fechado em 3 opções: **(1) Contract-first sequencial** — contrato alterado primeiro, produtor mergeado/deployado, depois consumidor trabalha contra contrato real (zero mock, zero risco de divergência); **(2) Contract-first paralelo com mock** — contrato alterado primeiro, produtor e consumidor em paralelo, consumidor contra mock derivado do contrato, integração real como fatia separada; **(3) Expand-contract coordenado** — produtor aceita versão antiga e nova simultaneamente, consumidores migram independentemente, cleanup após telemetria confirmar zero tráfego na versão antiga. Critério: consumidor pode esperar → sequencial; paralelismo de times → paralelo com mock; breaking change com consumidores em produção → expand-contract sem exceção. Toda mudança coordenada declara a política no plano de implementação.
- `sdd-slice` — Produz recortes de entrega e specs de fatia com referências âncora aos artefatos do Brain. Toda referência usa o formato de âncora definido na seção 8.7 (path relativo + seção opcional). O slice-spec.md produzido contém campos `anchor_refs` tipados: `domain_refs[]`, `behavior_refs[]`, `data_refs[]`, `contract_refs[]`, `adr_refs[]`, `component_refs[]` — cada um apontando para o artefato exato no Brain. Referência a artefato inexistente é condição de bloqueio. O Recorte de Entrega tem qualidade medida por completude de âncoras (existe referência para cada decisão?) e estabilidade de âncoras (IDs ainda válidos?). A Spec de Comportamento da fatia deve atender 4 propriedades obrigatórias: **(1) rastreabilidade bidirecional** — cada elemento da spec aponta para a pipeline macro, e cada elemento da pipeline macro coberto é contável; **(2) cobertura mensurável** — cenários BDD não cobertos por nenhuma fatia são sinal acionável; **(3) não-objetivos explícitos** — a spec declara o que NÃO faz, referenciando outra fatia; **(4) critérios de aceitação testáveis** — cada elemento mapeia para teste (determinístico) ou eval (estocástico).
- `sdd-planner` — Produz planos de implementação e decompõe fatias em tasks. Fatias internas a um subsistema. Tasks pequenas com critério de aceitação local. Distingue spike (código descartável para reduzir incerteza → termina em ADR, nunca em código mergeado) de fatia de entrega. Quando o executor é agente de IA, task sizing encolhe e contrato fica mais apertado (spec da task referenciando spec da fatia, ambiente reproduzível, critério de aceitação automatizável, política de degradação se agente não conseguir concluir). ADRs locais produzidos durante execução podem refinar ADR global (nunca contradizer — contradição é reabertura de Gate); têm escopo declarado (fatia, subsistema ou conjunto nomeado); são versionados junto com o subsistema; podem ser promovidos de local para global via protocolo de adição à Lente 18 com revisão dos Gates afetados.
- `sdd-stochastic` — Quando fatia toca IA: contrato de saída da camada estocástica (schema), golden dataset, suite de evals, guardrails de runtime, plano de degradação.

**Princípio bidirecional:** Quando SDD descobre lacuna em qualquer lente, **devolve para a onda correspondente**. NUNCA resolve localmente.

**Definition of Done estendido:** DoD não é checklist genérico — é checklist derivado das lentes que a fatia ativa. Critérios universais (toda fatia): testes derivados da spec passam; spec atualizada se algo mudou; ADRs locais escritos e linkados aos globais; telemetria conforme Lente 17 com SLOs da Lente 2; plano de rollback conforme Lente 25; rastreabilidade de cenários BDD da Lente 4. Critérios condicionais: fatia que toca PII ativa Lente 28; fatia em superfície com release não-instantâneo ativa Lente 25 (janela de coexistência); fatia em componente estocástico exige evals acima do limiar, golden dataset versionado, guardrails ativos, plano de degradação testável; fatia em mudança coordenada cross-subsistema exige política de fluxo declarada e testes de contrato verdes. Referência canônica completa: `_core/SDD_PIPELINE.md` seção 12.

**Hierarquia de estabilidade:** Do mais estável ao mais volátil: Pipeline Macro (Lentes + ADRs dos Gates) → Substrato Consolidado → Recorte de Entrega → Spec de Comportamento da Fatia → Decisões Locais da Fatia → Spec da Fronteira Estocástico/Determinístico → Plano de Implementação → Fatias → Tasks → Testes/Evals → Código → Commits. Cada nível referencia o de cima. Cada nível pode disparar revisão do de cima quando a realidade contradiz o escrito — mas a revisão é explícita, no nível certo. Revisão silenciosa é divergência futura. Referência canônica completa: `_core/SDD_PIPELINE.md` seção 14.

**Armadilhas recorrentes (o que os agentes de SDD devem vigiar):** SDD virar plano B do domínio mal-modelado (SDD "resolve" ambiguidades do domínio localmente); ADR local revisar ADR global silenciosamente; fatia atravessando subsistemas sem contrato versionado; mudança coordenada sem política de fluxo declarada; tratar evals como testes determinísticos; golden dataset desatualizado; falta de plano de degradação para componente estocástico; fatia em superfície sem coordenação de release; tasks sem âncora na spec; pular planning "porque é simples"; plano virar Gantt; spec depois do código para "documentar"; loop bidirecional ignorado. Referência canônica completa com sintomas e correções: `_core/SDD_PIPELINE.md` seção 16.

**Apontamento para Brain:** Specs e tasks referenciam ancoradamente os schemas detalhados do Brain usando o formato de âncora da seção 8.7. Tasks apontam para specs; specs apontam para artefatos do Brain via `anchor_refs[]` tipados. O Brain é a fonte da verdade técnica detalhada; specs são o contrato de execução que aponta para essa fonte. As rotas concretas de navegação (Task → Spec → Schemas → Modelagens) estão definidas na seção 8.7.

### 4.5. Fase de Implementing

**Objetivo:** Código executável a partir de specs, planos e tasks com âncoras ao Brain.

**Agentes:**
- `impl-orchestrator` — Coordena execução de tasks, sequência, dependências. Opera dentro do ecossistema de execução definido pelo Pipeline SDD: a separação entre pipeline macro (modelagem, julgamento estratégico, condução humana com apoio de IA) e Pipeline SDD (execução sob contratos apertados, condução por agentes de IA com supervisão humana) permite que agentes de IA sejam executores de fatias inteiras quando o substrato está bem-formado. O substrato consolidado é o ponto de transferência entre os dois regimes — tudo acima dele exige pipeline macro estável; tudo abaixo dele opera sob contratos derivados. `impl-orchestrator` é o ponto de entrada do regime de execução: recebe tasks com âncoras válidas e orquestra o ciclo gerar testes → implementar → verificar.
- `impl-frontend` — Enriquece contexto frontend (componentização, design system, padrões). Prepara contexto, NÃO escreve código.
- `impl-backend` — Enriquece contexto backend (domínio, dados, integrações). Prepara contexto, NÃO escreve código.
- `impl-executor` — Executa tasks seguindo a Rota 1 da seção 8.7: abre task → lê `spec_ref` → abre slice-spec → percorre `anchor_refs[]` tipados para ler artefatos do Brain (domínio, comportamento, dados, contratos, ADRs, componentes). Sempre lê a fonte no Brain — nunca trabalha apenas com o resumo da task. Consulta Context7 antes de escrever código com bibliotecas externas (escopo restrito à funcionalidade em desenvolvimento). Para frontend: segue Rota 2 da seção 8.7 (design system → tokens → componentes → hierarquia) e respeita o sub-design-system ativo (marketing, interface, mobile) com tokens corretos. Para componentes estocásticos: respeita a fronteira estocástico/determinístico, implementa guardrails de runtime, e segue o plano de degradação declarado na spec.
- `impl-reviewer` — Revisa implementação contra specs, contratos, qualidade, simplicity. Segue Rota 3 da seção 8.7: abre a task → localiza spec → extrai cenários BDD, invariantes, SLOs → abre contratos e ADRs referenciados → valida que o código implementa o que a spec diz (nem mais, nem menos). **Verificação multi-nível:** verifica contra Spec de Comportamento da Fatia (cenários BDD passam, invariantes preservados, SLOs respeitados), contra Decisões Locais (estrutura implementada bate com ADR local), contra Spec da Fronteira Estocástica quando aplicável (evals acima do limiar, guardrails ativos, plano de degradação testável), e contra Contratos (testes de contrato verdes para todas as versões em coexistência). Diferenças entre spec e comportamento real são bugs — de spec ou de código, ambos exigem correção. Diferença crônica indica spec desatualizada (atualizar spec, potencialmente devolver para onda competente) ou código errado (corrigir código). Detecta divergência para propagação reversa (Rota 4, seção 8.7).
- `impl-eval-executor` (v1.21.0+) — Executor canonico de Eval-Driven Development (EDD). **v1.23.0+ cross com Lente 32:** quando Lente 32 modelada com `static_analysis_tool != none`, `impl-reviewer` ganha finding novo `static_quality_threshold_violation` (severidade `critical`, bloqueia DoD) que valida codigo modificado pela task contra thresholds da Lente 32 (cyclomatic, cognitive, module/function size, nesting, MI, duplication). Threshold strategy resolvida via Lente 22 quando `per_layer`/`per_subsystem`. New code period respeitado quando configurado em SonarQube/SonarCloud. Recomenda `/quality --scope={subsystem}` para relatorio detalhado. Paralelo ao `impl-executor` (que cobre TDD para componentes deterministicos). Acionado pelo `impl-orchestrator` quando task carrega flag `evaluation_required: true`. Le skill protocolar canonica `agent-evaluation-protocol` (taxonomia EDD integral: 4 dimensoes ortogonais — Trajectory Correctness + Tool-Call Correctness + Final Output Quality + Operational Metrics; 3 modos de julgamento — Deterministic Match + Programmatic Check + LLM-as-a-Judge com G-Eval; 5 categorias de golden — Happy Path + Edge Cases + Adversarial + Regression + Multi-Turn). Materializa em `{slug}-app/evals/` golden datasets stack-aware, evaluators executaveis, judges (rubricas), user simulators para HITL eval, politicas de online evaluation (sampling estratificado, shadow, canary, drift detection). Multi-Judge Majority com 3 familias distintas (default: Claude + GPT + Gemini) como sweet spot canonico. Captura segue OpenTelemetry GenAI Semantic Conventions (replay-fidelity como invariante). Bloqueia DoD da task se regression > threshold ou cost ceiling excedido. Sequencia controlada pelo `impl-orchestrator`: TDD primeiro (eval depende de codigo rodando), EDD depois.
- `impl-devops` (v1.44.0+) — DevOps Engineer. Executor canonico de materializacao de entrega, **paralelo** ao `impl-executor` (TDD) e ao `impl-eval-executor` (EDD). Acionado pelo `impl-orchestrator` quando a task carrega flag `devops_required: true`. Le a skill protocolar `devops-production-protocol` (praticas de producao — ponte de literais concretos) + `devops-delivery-domains` (taxonomia). Materializa em `{slug}-app/` os artefatos de entrega: modulos de IaC (`infra/`), workflows de CI/CD (`.github/workflows/` ou equivalente da plataforma decidida), config por ambiente, wiring de feature flags e runbooks (`ops/runbooks/`) — a partir de `core/devops/` canonizado + os ADRs do Stack Gate (autoridade sobre plataforma/ferramenta, nunca contradita), resolvendo literais via Context7 + AWS MCPs condicionais (IaC/IAM/Knowledge/Pricing quando stack AWS). A estrategia de validacao e um **validation-gate ladder** nao-destrutivo (fmt/lint -> validate -> plan/dry-run -> policy check, com evidencia capturada) — o analogo do TDD para artefatos de entrega. **NUNCA aplica em infra real**: o `apply`/deploy contra ambiente real e human-gated fora do agente. Invariantes: build-once-promote-many, zero ClickOps, OIDC > chaves long-lived, rollback-first, segredo por referencia. Sequencia canonica controlada pelo `impl-orchestrator`: TDD -> EDD -> DevOps (o pipeline materializado gateia os testes/evals que precisam existir antes). Fidelidade verificada pelo `impl-reviewer` via finding `devops_fidelity_gap` (severidade `high`; segredo literal ou apply real = bloqueio).

**Testes antes do código (TDD + EDD canonicos, v1.21.0+):** A implementação segue duas disciplinas canonicas paralelas e complementares: **TDD** (Test-Driven Development) para componentes deterministicos — database CRUD, business logic pura, request parsing, API contracts, authentication, pure functions — executado pelo `impl-executor`; e **EDD** (Eval-Driven Development) para componentes estocasticos — LLM calls, agent trajectories, RAG retrieval, planner outputs — executado pelo `impl-eval-executor`. Para componentes hibridos (endpoint deterministico que chama agente estocastico), ambos sao executados em sequencia canonica TDD primeiro, EDD depois — eval depende de codigo rodando para avaliar. O `impl-orchestrator` orquestra a sequencia com base nos flags `tests_required` e `evaluation_required` que cada task herda da slice-spec ancorada via `evaluation_outline` e `mock_outline`. Distincao operacional preservada: TDD usa assertEqual sobre comportamento deterministico; EDD usa rubricas multi-dimensionais com LLM-as-a-Judge multi-judge majority para comportamento estocastico. Anti-padroes evitados: TDD em saida estocastica (testes flaky), EDD em logica determinista (custo de eval > custo de producao), duplicacao TDD+EDD para mesmo componente.

**Storybook antes de páginas:** Quando a stack contempla Storybook, implementação de frontend produz primeiro o Storybook (componentes primitivos, compostos, templates) e depois as páginas.

**Local Development Tooling:** Cada cliente e serviço em `{slug}-app` requer documentação operacional gerada com base na stack: README.md (setup local, scripts, requisitos de ambiente), arquivo de dependências (package.json, requirements.txt, etc.), .gitignore, configuração de deploy. O `impl-orchestrator` instrui geração desta documentação ao criar novas subpastas. CLIs específicas da stack (Supabase CLI, AWS SAM, Docker Compose, etc.) são documentadas no README e referenciadas no AGENTS.md local (substrato real da subpasta; CLAUDE.md e symlink).

**Múltiplos design systems coordenados:** O projeto pode contemplar mais de um design system dentro do mesmo produto, seguindo a prática de multi-brand design systems (sub-brands). Exemplos: design system de marketing (rotas públicas, pegada narrativa, layouts expressivos), design system de interface (áreas autenticadas, densidade informacional, padrões consistentes), design system mobile (quando adaptações forem necessárias). Os sub-systems conversam entre si preservando identidade visual macro e consistência de cliente — a divisão é de tom e linguagem, não de identidade. Tokens compartilhados (identidade base) + tokens específicos (tom por sub-system). O Storybook reflete a divisão com seções dedicadas por sub-system. A modelagem na lente de componentes reconhece sub-design-systems e produz esquemas próprios para cada um.

**Bidirecionalidade Brain ↔ Storybook ↔ Código:** Alterações aprovadas no Storybook ou no código que impactem a geometria modelada são propagadas de volta ao Brain seguindo a Rota 4 da seção 8.7: `impl-reviewer` ou `evolving-bugfix` detecta divergência → cria proposta de atualização com artefato Brain afetado (via `anchor_refs`) → human-gate → atualização do Brain → `brain-map` atualiza mapa → `gap-radar` verifica cascata. A fonte da verdade técnica permanece no Brain, mas o ciclo é bidirecional.

### 4.6. Fase de Evolving

**Objetivo:** Novas features, refinamento, fixes, ajustes estratégicos — cada item reentra na pipeline na fase apropriada.

**Agentes:**
- `evolving-router` — Determina onde o item entra: briefing, modelagem, SDD, ou fix direto. Se altera briefing global → fase de briefing. Se cabe sob ADRs existentes → modelagem das lentes afetadas. Se exige nova decisão estratégica → reabertura de Gate (evento sério, ADR de revisão). Se fix isolado → SDD com reentrada limitada. Opera sobre dois loops aninhados: **loop interno SDD** (mudança de requisito → PR na spec da fatia antes de PR no código) e **loop externo SDD ↔ Pipeline Macro** (mudança que excede a fatia → PR na lente da pipeline macro antes de PR em fatia). Critério de paralisação de fatia: se evolução invalida a Spec de Comportamento ou Decisões Locais, fatia para e reabre sob regra nova; se evolução é compatível (cenário BDD novo coberto por fatia futura), fatia segue e evolução vira input do próximo Recorte.
- `evolving-feature` — Feature ripple: propaga feature nova pelas camadas afetadas. Quando opera com evolution branch, rastreia progresso per-lens no manifesto da branch.
- `evolving-bugfix` — Fix com propagação ao Brain. Bug registrado em log estruturado.

**Reuso de agentes de briefing:** Os agentes `briefing-ingest`, `briefing-foresight`, `briefing-radar` e `briefing-resolver` são reutilizados na fase Evolving quando features novas requerem iteração no briefing. Em modo branch, `briefing-ingest` opera sobre `branch-briefing.md` (nunca altera o trunk diretamente).

#### 4.6.1. Evolution Branches

**Modelo trunk-based para briefing documental (v1.7.0+).** O briefing global (`briefing.md`) é o trunk. Quando uma demanda de evolução exige modelagem (Rotas A, B ou C do router), o `evolving-router` cria uma **evolution branch** — uma pasta isolada em `briefing/branches/{NNN}-{branch-slug}/` (onde `NNN` e o indice cronologico canonico — ver `_core/BRANCH_FOLDER_NAMING.md`) com:

- `branch-briefing.md` — Briefing escopado à demanda, segue o mesmo schema do trunk com campos adicionais (`parent_briefing_version`, `branch_ref`, `scope`). O usuário constrói este briefing iterativamente (cada conversa = uma iteração).
- `branch-manifest.md` — Artefato de tracking com: origem, impacto (seções do trunk afetadas com estratégia de relacionamento, lentes a remodelar, gates afetados com modo extend/reopen), status de fechamento da branch, e rastreabilidade SDD (deliveries novas, specs afetadas, fatias paralisadas).

**Ciclo de vida da branch:**
1. `briefing` — Branch criada, usuário construindo briefing iterativamente.
2. `routing` — Briefing pronto, router classifica e determina rota.
3. `modeling` — Lentes afetadas sendo remodeladas (status per-lens no manifesto).
4. `sdd` — Specs e fatias sendo criadas/atualizadas.
5. `propagating` — Relacionamento da branch com o trunk sendo registrado secao por secao (human-gate por seção; v1.7.0+ — sem mutacao de arquivo derivado).
6. `merged` — Registro completo, branch encerrada.
7. `abandoned` — Branch cancelada pelo usuário.

**Três estratégias de relacionamento branch ↔ trunk (v1.7.0+):**
- **append** — Adiciona informação nova sem contradizer existente.
- **extend** — Expande algo existente sem alterar semântica.
- **replace** — Altera semântica existente. Evento sério com human-gate enfático.

**Critério para abrir branch vs. não abrir:**
- **Abre branch:** Item que exige modelagem (Rotas A, B ou C).
- **Não abre branch:** Fix isolado (Rota E) ou ajuste contido em SDD (Rota D).

**Contextualização obrigatória a partir do trunk (v1.7.0+):** Quando agentes de lente remodelam para uma branch, devem **sempre** ler a modelagem existente e o **briefing trunk** (`briefing/briefing.md`, via `/brain-query cohesive cs-briefing-{slug}` quando fragmentado) como contexto macro (read-only). O agente precisa entender se a branch está expandindo, estendendo ou substituindo aspectos do estado atual — essa relação determina como a saída se integra. Sem essa contextualização, a remodelagem pode conflitar com o que já existe.

**Gates imutáveis no trunk:** Os ADRs dos gates originais (Architecture Gate e Stack Gate) são imutáveis após a pipeline horizontal ter passado. Branches que precisam de decisões produzem seus próprios ADRs dentro de `gates/branches/{NNN}-{branch-slug}/architecture/` ou `gates/branches/{NNN}-{branch-slug}/stack/`. Ao merge, esses ADRs são consolidados no trunk via passo 8.1 do `evolving-router`. (Layout legado pré-0.4.0: `briefing/branches/{branch-slug}/gate-adrs/` — auto-migrado pelo `evolving-router`.)

**Gates: extensão (preferido) vs. reabertura (excepcional):** A Rota C opera em dois modos. `extend` (adiciona novas decisões sem invalidar existentes — ADR complementar na branch) é o modo preferido. Exemplo: branch que adiciona superfície mobile precisa de decisões de stack para React Native sem alterar decisões da web. `reopen` (invalida ADRs existentes — severidade `critical`, human-gate em duas etapas) é excepcional e regulado por regras estritas (ver seção de Regras de Reopen).

**Relação com loops do SDD:**
- Branch que não toca SDD: novas fatias surgem no próximo Recorte.
- Branch que invalida fatias ativas: fatias paralisam, loop externo ativado.
- Descoberta SDD que excede pipeline macro: pode gerar nova branch (origin: `implementation_discovery`).

**Regras de Reopen (gates):**

O modo `reopen` invalida ADRs existentes — é um evento de severidade `critical` com impacto cascata. Deve ser usado apenas em cenários excepcionais e está sujeito a regras estritas.

*Cenários válidos para reopen (lista exaustiva):*
1. **Bug crítico intratável na stack atual.** A stack escolhida no gate original possui limitação técnica comprovada que impede a correção de um bug crítico. Todas as alternativas dentro da stack atual foram tentadas e documentadas como inviáveis.
2. **Mudança regulatória ou legal imperativa.** Nova legislação ou regulamentação torna a decisão original não-conforme. Exemplo: lei de proteção de dados que exige residência em região não suportada pelo provider escolhido.
3. **Pivô estratégico com aprovação explícita do stakeholder.** Mudança fundamental no produto (novo mercado, novo público, mudança de modelo de negócio) que invalida premissas do gate original. Exige justificativa formal.

*Anti-patterns (quando NÃO usar reopen):*
- Preferência pessoal por outra tecnologia — usar `extend` se possível, ou aceitar a decisão existente.
- Performance insuficiente em cenário não-modelado — modelar o cenário primeiro, depois avaliar se é `extend` (otimização dentro da stack) ou realmente `reopen`.
- Dependência com vulnerabilidade — atualizar versão ou buscar alternativa compatível dentro do `extend`.
- Novo membro da equipe prefere outra stack — irrelevante para decisão arquitetural.
- Feature nova que "funcionaria melhor" em outra tecnologia — avaliar com `extend` primeiro.

*Human-gate em duas etapas:*
- **Etapa 1 — Análise de impacto.** O sistema produz um relatório completo: quais ADRs são invalidados, quais lentes são afetadas, quais specs são invalidadas, quais fatias ficam paralisadas, quais áreas de código são impactadas, estimativa de retrabalho, e alternativas consideradas (incluindo por que `extend` não resolve). O usuário revisa o impacto antes de prosseguir.
- **Etapa 2 — Confirmação explícita.** O usuário deve fornecer justificativa formal que é registrada no ADR de revisão. O sistema pede confirmação explícita ("Confirmo que este reopen é necessário porque [justificativa]"). Sem justificativa = sem reopen.

*Severidade e registro:*
- Todo `reopen` é registrado com severidade `critical` no manifesto da branch.
- O ADR de revisão referencia o ADR original, lista o impacto cascata completo, e inclui a justificativa do usuário.
- Fatias ativas invalidadas pelo reopen entram em status `paralyzed` com razão documentada no manifesto.

---
