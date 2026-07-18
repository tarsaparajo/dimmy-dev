---
type: lens_portal_axis_cross
substrate_status: monolith
lens_number: 25
lens_slug: "release"
lens_name: "Modelagem de Release Engineering e Entrega Continua"
wave: 7
portal_version: "1.1.0"
last_updated_at: "2026-05-28"
plugin_introduced_at: "1.13.0"
plugin_compatible_since: "1.13.0"
---

# Portal Axis-Cross — Lente 25: Modelagem de Release Engineering e Entrega Continua

**Companheiro:** `_core/MODELING_PORTAL/core/lens-25-release/taxonomy.md`.

## Filosofia

Eixos canonicos em `_core/DECISION_AXES_BY_LENS.md` (secao Lente 25). Arquetipos representam combinacoes coerentes. Decisoes sobre **Branching + Cadencia + Progressive Delivery + Artifact Mgmt + Feature Flags + Rollback + Hotfix + DORA + Multi-Superficie + Supply Chain** produzem invariantes que esta lente cataloga.

## Eixos de decisao (cross-reference)

| Eixo | Opcoes principais |
|------|-------------------|
| **Branching strategy** | trunk-based / GitHub Flow / GitFlow / release-branch |
| **Cadencia** | continuous deployment / multiplas por dia / diario / semanal / mensal / release train |
| **Progressive delivery** | all-or-nothing / canary manual / canary automatico / + blue-green / + shadow traffic / + ring deployments / canary automatico com metricas |
| **Artifact management** | rebuild por ambiente ANTI / promocao de artefato / + SBOM / + assinatura / + supply chain attestation |
| **Feature flags** | nao / parcial / sistemica (separacao deploy/ativacao) |
| **Release orchestration multi-servico** | nao / coordenacao manual / orquestracao automatica com dependency graph |
| **Rollback** | sem / playbook documentado / + automatizado por alarme / + rollback de schema com migration reversa |
| **Metricas DORA** | nao medidas / medidas / + targets / + comparacao benchmark |
| **Pipeline por superficie** | cross lens-31 |
| **Feature flags como disciplina** | nao / parcial / sistemica (separacao deploy/ativacao, liga com Lente 9) |

## Eixos novos v1.13.0+

| Eixo | Opcoes |
|------|--------|
| **CI/CD platform (v1.13.0+)** | nao / GitHub Actions / GitLab CI / CircleCI / Jenkins / Buildkite / Drone CI / Argo Workflows CNCF / Tekton CNCF / Concourse CI / TeamCity JetBrains / Azure DevOps Pipelines / AWS CodePipeline / Google Cloud Build / Bitbucket Pipelines / Spinnaker Netflix multi-cloud CD |
| **Build tool (v1.13.0+)** | nao / Bazel Google hermetic / Buck2 Meta Rust / Pants Twitter / Nx monorepo JS+TS / Turborepo Vercel / Lerna / Rush Microsoft / Gradle JVM / Maven JVM / npm+yarn+pnpm scripts / Make+Just |
| **Container registry (v1.13.0+)** | nao / Docker Hub / GitHub Container Registry GHCR / AWS ECR / GCP Artifact Registry / Azure Container Registry ACR / Harbor CNCF / Quay Red Hat / JFrog Artifactory / GitLab Container Registry |
| **Progressive delivery tool (v1.13.0+)** | nao / Argo Rollouts K8s CRDs Canary+Blue-Green+Experiment+AnalysisTemplate / Flagger Weaveworks Flux / AWS CodeDeploy Blue-Green+Canary EC2+Lambda+ECS / Spinnaker Netflix multi-cloud CD managed delivery / LaunchDarkly Galaxy progressive rollout / Split.io / GrowthBook OS / Flagger Weaveworks Flux Progressive Delivery K8s / Split.io feature flags+impact measurement / GrowthBook OS experimentation+feature flags |
| **Canary analysis tool (v1.13.0+)** | nao / Kayenta Spinnaker Google+Netflix ACA / Prometheus + custom rules / Honeycomb queries high-cardinality / Datadog monitors / Argo Rollouts AnalysisTemplate K8s-native / Kayenta Spinnaker Google+Netflix Automated Canary Analysis ACA / Prometheus + custom rules manual canary metrics |
| **Deployment strategy primary (v1.13.0+)** | Recreate downtime / Rolling Update K8s default / Blue-Green Humble two envs+switch instant rollback / Canary Netflix subset users metrics / A/B Testing Deployment statistical / Shadow Traffic Twitter / Ring Deployments Microsoft internal+beta+public / Dark Launch deploy inactive / Recreate downtime K8s default / Rolling Update replace pods incrementally K8s default / Canary Netflix subset users metrics analysis promote+rollback / A/B Testing Deployment statistical experiment metrics cross lens-26 / Shadow Traffic Twitter production real traffic response discarded / Dark Launch deploy inactive feature flag off |
| **Rollback strategy (v1.13.0+)** | sem playbook ANTI / Rolling Rollback revert deployment / Database Forward-Fix-Only never rollback schema / Schema Migration Reverse Flyway+Liquibase+Alembic down risky / Feature Flag Kill Switch instant / Saga Compensating Transactions cross lens-13 / Auto-Rollback on Alarm SLO burn rate / Rolling Rollback revert new deployment previous version / Feature Flag Kill Switch instant disable via flag cross lens-9 |
| **SBOM tool (v1.13.0+)** | nao / Syft Anchore OS / SPDX Linux Foundation standard / CycloneDX OWASP standard / Trivy SBOM Aqua Security / FOSSA commercial / Black Duck Synopsys commercial / Snyk commercial |
| **Supply chain security framework (v1.13.0+)** | nao / Sigstore Linux Foundation OS / Cosign container signing / Rekor transparency log / Fulcio free CA / in-toto attestation / SLSA Levels 1+2+3+4 Google / GUAC supply chain metadata graph / Tekton Chains pipeline signing / Sigstore Linux Foundation OS software signing ecosystem / Fulcio free CA code signing / in-toto attestation framework / SLSA Supply-chain Levels for Software Artifacts Google Levels 1-4 / GUAC Graph Aggregation Universal Catalog supply chain metadata graph |
| **SLSA Level (v1.13.0+)** | nao / Level 1 Documented build process / Level 2 Hosted build service+tamper-resistance / Level 3 Hardened source+builds+isolated / Level 4 Two-person review+hermetic+reproducible |
| **Feature flag platform (cross lens-9) (v1.13.0+)** | nao / LaunchDarkly market leader enterprise / Split.io feature flags+impact measurement / GrowthBook OS / Unleash OS Finn.no / Flagsmith OS / ConfigCat simple SaaS / PostHog Feature Flags integrated analytics / Statsig flags+experimentation / Optimizely Rollouts free tier / GrowthBook OS feature flags+experimentation / Unleash OS Finn.no origin |
| **DORA metrics platform (v1.13.0+)** | nao / Sleuth engineering metrics / Faros AI / LinearB engineering performance / Haystack / Jellyfish engineering mgmt / Pluralsight Flow / Allstacks engineering ops / Code Climate Velocity / DX DevExperience platform / Pluralsight Flow code metrics |
| **DORA tier targeted (v1.13.0+)** | Low 1/6months+1-6months+16-30% / Medium 1/week-1/month+1week-1month+16-30% / High 1/day-1/week+1day-1week+16-30% / Elite multiplas/dia+<1h+0-15% |
| **Deployment risk evaluation (v1.13.0+)** | nao / Pre-deployment checks / Smoke tests post-deploy / Synthetic monitoring cross lens-17 / Canary error budget burn rate alerts / Auto-rollback policies / Canary error budget burn rate alerts Google SRE Workbook |
| **GitOps for CD (cross lens-23) (v1.13.0+)** | nao / ArgoCD CNCF Apps-of-Apps pattern / Flux CNCF Kustomize+Helm / Image Updater ArgoCD automation / Image Reflector Flux |
| **CI/CD secret scanning (v1.13.0+)** | nao / Gitleaks / TruffleHog / GitGuardian / GitHub Secret Scanning / GitGuardian commercial |
| **CI/CD dependency scanning (v1.13.0+)** | nao / Dependabot GitHub / Renovate Mend / Snyk Dependencies |
| **CI/CD SAST (v1.13.0+)** | nao / SonarQube / Semgrep / CodeQL GitHub / Checkmarx commercial / Veracode commercial / Snyk Code |
| **CI/CD DAST (v1.13.0+)** | nao / OWASP ZAP / Burp Suite / Acunetix |
| **CI/CD container scanning (v1.13.0+)** | nao / Trivy OS / Grype OS / Snyk Container commercial / Anchore |
| **CI/CD IaC scanning (v1.13.0+)** | nao / Checkov Bridgecrew / tfsec / KICS / Snyk IaC |
| **CI/CD license scanning (v1.13.0+)** | nao / FOSSA / Snyk License / WhiteSource Mend |
| **Hotfix process (v1.13.0+)** | sem ANTI / Forward-Fix-First Amazon Andon Cord / Cherry-Pick to Release Branch GitFlow / Direct-to-Trunk Etsy mode / Hotfix Gates Reduced smoke tests+minimal canary / Forward-Fix-First Amazon Andon Cord avoid rollback when fix faster |
| **Release coordination tool (v1.13.0+)** | nao / ReleaseNotes.io / GitHub Releases / Conventional Commits spec / Semantic Release / Release Please Google / Changesets monorepo / Semantic Release fully automated / Changesets monorepo versioning |
| **Pre-Commit hooks (v1.13.0+)** | nao / Husky JS / pre-commit Python / lefthook Go fast / simple-git-hooks lightweight / pre-commit Python framework / simple-git-hooks lightweight Husky alternative |
| **Commit conventions (v1.13.0+)** | nao / Conventional Commits 1.0.0 / Angular Commits / SemVer MAJOR+MINOR+PATCH / standard-version / semantic-release / Release Please Google / Changesets / standard-version automatic CHANGELOG / semantic-release fully automated / Changesets monorepo |
| **Monorepo tooling (v1.13.0+)** | nao / Nx affected-only builds+caching+plugins / Turborepo Vercel cache-aware / Bazel hermetic Google-scale / Rush Microsoft enterprise / Pants Twitter polyglot |
| **Cache strategy (v1.13.0+)** | nao / GitHub Actions cache / BuildKit cache / sccache Rust / Docker layer caching / Dependency caches node_modules+vendor+.m2+.gradle / sccache Rust shared compilation |
| **Hermetic builds (v1.13.0+)** | nao / Bazel hermetic no network / Nix builds reproducible / Docker BuildKit reproducible SOURCE_DATE_EPOCH / Bazel hermetic no network during builds |
| **Pipeline-as-Code format (v1.13.0+)** | YAML / Groovy Jenkinsfile / Tekton CRDs K8s / Argo Workflows YAML / YAML GitHub Actions+GitLab CI |
| **Database deployment pattern (v1.13.0+)** | nao / Expand-Contract / Blue-Green Database / Vitess YouTube MySQL sharding online / gh-ost GitHub MySQL online / pt-online-schema-change Percona / pg_repack Postgres / Expand-Contract pattern dual-write+migrate reads+remove old / Blue-Green Database two dbs+switch rare / pg_repack PostgreSQL online VACUUM FULL |
| **Mobile release pipeline (cross lens-31) (v1.13.0+)** | nao / TestFlight Apple iOS beta / Google Play Internal Testing Android beta / Firebase App Distribution cross-platform / AppCenter Microsoft / Fastlane automation iOS+Android / Bitrise mobile CI/CD / Codemagic Flutter+RN+iOS+Android / AppCenter Microsoft cross-platform CI/CD+distribution |
| **Browser extension pipeline (cross lens-31) (v1.13.0+)** | nao / Chrome Web Store Google / Mozilla Add-ons Firefox / Microsoft Edge Add-ons / Safari Extensions Apple / web-ext Mozilla CLI / web-ext Mozilla CLI for extension dev+publish |
| **Desktop release pipeline (cross lens-31) (v1.13.0+)** | nao / Apple Notarization required macOS Catalina+ / Windows Authenticode signing / Electron-updater auto-update / Squirrel framework / Sparkle macOS native / MSI+DMG+AppImage installers / Squirrel auto-update framework |
| **WordPress plugin pipeline (cross lens-31) (v1.13.0+)** | nao / WordPress.org SVN repository + version compatibility matrix |
| **Webhook release pipeline (cross lens-31) (v1.13.0+)** | nao / Versioned endpoints / Signature versioning / Subscriber notification breaking changes (cross lens-18 sunset) / Subscriber notification breaking changes cross lens-18 sunset |
| **Continuous Delivery maturity (v1.13.0+)** | nao / Continuous Integration / + Continuous Delivery ready-to-deploy / + Continuous Deployment auto-deploy |
| **Build provenance attestation (v1.13.0+)** | nao / opt-in / sistemic (in-toto + Tekton Chains + Sigstore Rekor) |
| **Auto-rollback policy (v1.13.0+)** | nao / opt-in / sistemic (SLO burn rate threshold triggers automatic rollback) |
| **Release notes automation (v1.13.0+)** | nao / manual / semantic-release automated / Release Please Google / Changesets monorepo |
| **Deployment gate composition (v1.59.0+)** | minimal exit-code checks / per-dimension hard gates / progressive-with-canary-gates / advisory-first then harden |

**Atualizacao (v1.35.0+):** este axis-cross e a FONTE da verdade dos eixos; o DAG (`_core/DECISION_AXES_BY_LENS.md`) e DERIVADO dele via `/derive-dag` (nunca editado a mao). Editar um eixo/opcao/nota AQUI e rodar `/derive-dag rebuild`. Ver `_core/DAG_DERIVATION_CONTRACT.md` + `_core/PROTOCOLO_SINCRONIA_BIDIRECIONAL_PORTAL_DAG.md` (protocolo de derivacao).

## Arquetipos canonicos

### Arquetipo A — Solo Dev Continuous Deployment Heroku/Vercel

**Combinacao:**
- Branching: trunk-based direto
- Cadencia: continuous deployment (Vercel/Netlify auto)
- Progressive: Vercel/Netlify automatic preview + production
- Artifact: promocao automatica (Vercel Atomic Deploys)
- Feature flags: nao OR Vercel Flags simples
- Release orchestration: nao (single service)
- Rollback: Vercel/Netlify instant (button rollback)
- DORA: Elite by construction (small scope)
- CI/CD platform: GitHub Actions OR Vercel built-in
- Build tool: npm/pnpm scripts
- Container registry: nao (serverless)
- Progressive delivery tool: nao (PaaS handles)
- Deployment strategy: Recreate (Vercel atomic)
- Rollback strategy: Feature Flag Kill Switch + Vercel rollback button
- SBOM tool: nao
- Supply chain security: opt-in
- SLSA Level: nao
- DORA tier: Elite by construction
- CI/CD secret scanning: GitHub Secret Scanning
- Commit conventions: Conventional Commits
- Continuous Delivery maturity: Continuous Deployment

**Quando aplica:**
- Solo dev / very small team
- Frontend SPA / Jamstack
- Marketing sites + e-commerce frontend

**Tradeoffs:**
- Velocity maxima.
- Production risk per deploy alto (sem progressive).
- Cost predictable.

---

### Arquetipo B — Trunk-Based Startup GitHub Actions + Feature Flags

**Combinacao:**
- Branching: trunk-based + PR review (< 1 day branches)
- Cadencia: multiplas por dia
- Progressive: canary manual baseline
- Artifact: promocao + container images SemVer
- Feature flags: parcial (GrowthBook OS)
- Release orchestration: coordenacao manual
- Rollback: playbook documentado + feature flag kill switch
- DORA: High tier target
- CI/CD platform: GitHub Actions
- Build tool: Turborepo monorepo OR npm scripts
- Container registry: GHCR
- Progressive delivery tool: AWS CodeDeploy basic canary OR opt-in
- Deployment strategy: Rolling Update K8s OR Canary basic
- Rollback strategy: Rolling Rollback + Feature Flag Kill Switch
- SBOM tool: opt-in Syft
- Supply chain security: opt-in Cosign signing
- SLSA Level: Level 1 documented
- Feature flag platform: GrowthBook OS OR Unleash
- DORA tier: High
- CI/CD secret scanning: GitHub Secret Scanning + Gitleaks
- CI/CD dependency scanning: Dependabot
- CI/CD SAST: Semgrep
- CI/CD container scanning: Trivy
- Commit conventions: Conventional Commits + Changesets
- Pre-Commit hooks: Husky + lint-staged
- Continuous Delivery maturity: Continuous Delivery (manual deploy approval)

**Quando aplica:**
- Startup 5-20 engineers
- Web SaaS B2B/B2C
- Mid-velocity team building product

**Tradeoffs:**
- Velocity solida.
- Operational complexity moderada.
- DORA High alcancavel em 6-12 meses.

---

### Arquetipo C — Progressive Delivery Argo Rollouts + Flagger

**Combinacao:**
- Branching: trunk-based
- Cadencia: continuous deployment com auto-promote
- Progressive: Argo Rollouts canary + AnalysisTemplate automated metric analysis
- Artifact: promocao + SBOM + signing
- Feature flags: sistemica (LaunchDarkly)
- Release orchestration: orquestracao automatica via ArgoCD dependency graph
- Rollback: automatizado por alarme SLO + schema reversa
- DORA: Elite
- CI/CD platform: GitHub Actions + ArgoCD GitOps
- Build tool: Nx OR Bazel monorepo
- Container registry: GHCR OR Harbor enterprise
- Progressive delivery tool: Argo Rollouts K8s CRDs + Flagger
- Canary analysis tool: Kayenta Spinnaker OR Argo Rollouts AnalysisTemplate
- Deployment strategy: Canary auto-promote + Blue-Green em stateful
- Rollback strategy: Auto-Rollback on Alarm SLO burn rate + Feature Flag Kill Switch
- SBOM tool: Syft + SPDX
- Supply chain security: Sigstore + Cosign + Rekor + in-toto
- SLSA Level: Level 3 hardened
- Feature flag platform: LaunchDarkly enterprise
- DORA tier: Elite
- DORA metrics platform: Sleuth OR LinearB
- Deployment risk evaluation: Pre-deployment checks + Synthetic monitoring + Canary error budget burn rate alerts + Auto-rollback policies
- GitOps for CD: ArgoCD Apps-of-Apps + Image Updater
- CI/CD secret scanning: GitGuardian
- CI/CD dependency scanning: Snyk Dependencies
- CI/CD SAST: SonarQube + Semgrep
- CI/CD DAST: OWASP ZAP
- CI/CD container scanning: Trivy + Snyk Container
- CI/CD IaC scanning: Checkov + tfsec
- CI/CD license scanning: FOSSA
- Hotfix process: Direct-to-Trunk Etsy mode + Hotfix Gates Reduced
- Continuous Delivery maturity: Continuous Deployment auto-deploy
- Auto-rollback policy: sistemic SLO burn rate

**Quando aplica:**
- Mid-late stage SaaS ($10M+ ARR)
- Kubernetes-native production
- DORA Elite target

**Tradeoffs:**
- Velocity + safety maxima.
- Operational complexity alta.
- Investment em platform engineering significativo.

---

### Arquetipo D — Multi-Surface Coordinated Release

**Combinacao:**
- Branching: trunk-based
- Cadencia: web continuous + mobile semanal + extension semanal + desktop quinzenal
- Progressive: web canary + mobile TestFlight stages + extension rollout phased
- Artifact: artifact promotion per-surface
- Feature flags: sistemica cross-surface
- Release orchestration: orquestracao automatica com dependency graph multi-surface
- Rollback: per-surface playbook + feature flag cross-surface kill switch
- DORA: High em web, Medium em mobile/extension/desktop
- CI/CD platform: GitHub Actions multi-pipeline
- Build tool: Turborepo monorepo OR Nx
- Mobile release pipeline: TestFlight + Google Play Internal Testing + Fastlane automation
- Browser extension pipeline: Chrome Web Store + Mozilla Add-ons + Edge Add-ons + web-ext
- Desktop release pipeline: Apple Notarization + Windows Authenticode + Electron-updater
- WordPress plugin pipeline: WordPress.org SVN
- Webhook release pipeline: Versioned endpoints + Signature versioning + Subscriber notification
- Feature flag platform: LaunchDarkly cross-surface
- Container registry: GHCR (web) + Mobile-specific signing
- Release coordination tool: GitHub Releases + Conventional Commits + Changesets monorepo
- Continuous Delivery maturity: Continuous Delivery per-surface

**Quando aplica:**
- Multi-surface product (web + mobile + extension)
- Coordenated UX cross-surface
- Cross-surface feature parity targets

**Tradeoffs:**
- Coordenacao multi-surface complexa.
- Asymmetric velocity (web fast vs mobile slow).
- Feature flag sistemica essencial.

---

### Arquetipo E — Enterprise GitFlow + Release Train SAFe

**Combinacao:**
- Branching: GitFlow + release branches long-lived
- Cadencia: mensal release train SAFe
- Progressive: Blue-Green + ring deployments internal+beta+GA
- Artifact: promocao + SBOM + signing + supply chain attestation mandatory
- Feature flags: parcial (regulated)
- Release orchestration: orquestracao manual via release manager + dependency graph
- Rollback: playbook + automatizado por alarme + schema reversa testada
- DORA: Medium tier (regulated tradeoff)
- CI/CD platform: Jenkins enterprise OR Azure DevOps Pipelines
- Build tool: Bazel hermetic OR Maven/Gradle JVM
- Container registry: Harbor enterprise OR JFrog Artifactory
- Progressive delivery tool: Spinnaker Netflix multi-cloud OR AWS CodeDeploy
- Deployment strategy: Blue-Green + Ring Deployments internal+beta+public
- Rollback strategy: playbook + Auto-Rollback on Alarm + Database Forward-Fix-Only OR Schema Migration Reverse tested
- SBOM tool: Syft + SPDX mandatory
- Supply chain security: Sigstore + Cosign + SLSA Level 3
- SLSA Level: Level 3 hardened
- Feature flag platform: LaunchDarkly enterprise
- DORA tier: Medium target
- DORA metrics platform: Jellyfish engineering mgmt
- CI/CD secret scanning: GitGuardian commercial
- CI/CD dependency scanning: Snyk Dependencies + Black Duck
- CI/CD SAST: Checkmarx + Veracode
- CI/CD DAST: Acunetix
- CI/CD container scanning: Snyk Container
- CI/CD license scanning: FOSSA + Black Duck Synopsys
- Hotfix process: Cherry-Pick to Release Branch GitFlow
- Pipeline-as-Code format: Jenkinsfile Groovy
- Continuous Delivery maturity: Continuous Delivery (gated)

**Quando aplica:**
- Enterprise regulated (financial / healthcare / gov)
- Compliance heavy (SOX / HIPAA / PCI-DSS)
- Software vendido em versoes long-term support

**Tradeoffs:**
- Compliance maintained.
- Velocity Medium tradeoff.
- Operational ceremony heavy.

---

### Arquetipo F — Supply Chain Maximum SLSA Level 4 + Sigstore

**Combinacao:**
- Branching: trunk-based + two-person review mandatory
- Cadencia: diaria com gates supply chain heavy
- Progressive: canary + ring deployments
- Artifact: promocao + SBOM + signing + supply chain attestation + reproducible builds
- Feature flags: sistemica
- Rollback: automatizado + schema reversa + supply chain rollback
- DORA: High (tradeoff Elite for supply chain)
- CI/CD platform: GitHub Actions + Tekton Chains
- Build tool: Bazel hermetic reproducible builds
- Container registry: Harbor + Sigstore signed artifacts
- Progressive delivery tool: Argo Rollouts + AnalysisTemplate
- SBOM tool: Syft + SPDX + CycloneDX dual format
- Supply chain security framework: Sigstore + Cosign + Rekor transparency log + Fulcio CA + in-toto attestations + SLSA Level 4 + GUAC supply chain graph + Tekton Chains
- SLSA Level: Level 4 (two-person review + hermetic + reproducible)
- Feature flag platform: LaunchDarkly enterprise
- DORA tier: High
- Build provenance attestation: sistemic (in-toto + Tekton Chains + Sigstore Rekor)
- CI/CD secret scanning: GitGuardian + Gitleaks + TruffleHog triple
- CI/CD dependency scanning: Snyk + Dependabot + Renovate triple
- CI/CD SAST: SonarQube + Semgrep + CodeQL + Checkmarx quad
- CI/CD DAST: OWASP ZAP + Burp Suite
- CI/CD container scanning: Trivy + Grype + Snyk Container triple
- CI/CD IaC scanning: Checkov + tfsec + KICS triple
- CI/CD license scanning: FOSSA + Snyk License + WhiteSource triple
- Hermetic builds: Bazel hermetic mandatory
- Hotfix process: Hotfix Gates Reduced (mas mantendo supply chain)
- Continuous Delivery maturity: Continuous Delivery (supply chain gated)

**Quando aplica:**
- High-trust software (security tools, healthcare, financial infra)
- Government contracts (FedRAMP, GovCloud)
- Open source projects targeting SLSA Level 4

**Tradeoffs:**
- Supply chain security maxima.
- Build complexity alta (hermetic + reproducible).
- Investment significativo em platform engineering.

---

### Arquetipo G — DORA Elite High-Velocity Mature SRE

**Combinacao:**
- Branching: trunk-based + short branches < 1 day
- Cadencia: continuous deployment + multiplas por dia
- Progressive: Argo Rollouts canary auto-promote + auto-rollback on SLO burn
- Artifact: promocao + SBOM + signing + reproducible
- Feature flags: sistemica (LaunchDarkly)
- Release orchestration: orquestracao automatica + dependency graph + multi-service coordination
- Rollback: automatizado + schema reversa testada + feature flag kill switch
- DORA: Elite (multiplas por dia + < 1h lead time + < 15% CFR + < 1h MTTR)
- CI/CD platform: GitHub Actions + ArgoCD GitOps
- Build tool: Bazel OR Nx monorepo cache-aware
- Container registry: GHCR + Harbor
- Progressive delivery tool: Argo Rollouts + AnalysisTemplate K8s-native
- Canary analysis tool: Argo Rollouts AnalysisTemplate + Prometheus + Honeycomb
- Deployment strategy: Canary auto-promote + Blue-Green em stateful
- Rollback strategy: Auto-Rollback on Alarm SLO burn rate + Feature Flag Kill Switch
- SBOM tool: Syft + SPDX
- Supply chain security framework: Sigstore + Cosign + Rekor + in-toto + SLSA Level 3+
- SLSA Level: Level 3 hardened
- Feature flag platform: LaunchDarkly enterprise
- DORA tier: Elite
- DORA metrics platform: Sleuth OR LinearB
- Deployment risk evaluation: Pre-deployment checks + Smoke tests post-deploy + Synthetic monitoring + Canary error budget burn rate alerts + Auto-rollback policies completo
- GitOps for CD: ArgoCD Apps-of-Apps + Image Updater + Image Reflector
- CI/CD secret scanning: GitGuardian + GitHub Secret Scanning
- CI/CD dependency scanning: Snyk Dependencies + Dependabot
- CI/CD SAST: Semgrep + CodeQL
- CI/CD DAST: OWASP ZAP
- CI/CD container scanning: Trivy + Snyk Container
- CI/CD IaC scanning: Checkov
- Hotfix process: Direct-to-Trunk Etsy mode + Hotfix Gates Reduced
- Commit conventions: Conventional Commits + semantic-release automated
- Monorepo tooling: Nx affected-only builds + Turborepo cache
- Hermetic builds: opt-in
- Continuous Delivery maturity: Continuous Deployment auto-deploy
- Build provenance attestation: sistemic
- Auto-rollback policy: sistemic SLO burn rate

**Quando aplica:**
- Mature SaaS ($50M+ ARR)
- Strong SRE culture
- Mission-critical reliability + velocity

**Tradeoffs:**
- DORA Elite achievable.
- Investment platform engineering signficativo.
- Cultural maturity required (blameless post-mortems, SLO-driven).

---

## Anti-padroes cruzados

### Branching mismatch

- **GitFlow em startup pequeno.** Heavyweight ceremony.
- **Trunk-based sem feature flags.** Half-baked features em production.
- **Long-lived feature branches > 1 week.** Merge hell.

### Cadencia mismatch

- **Continuous deployment sem testes confiaveis.** Outages.
- **Release semanal manual em SaaS.** DORA Low tier.
- **Continuous deployment sem observabilidade madura.** Blind deploys.

### Artifact mismatch

- **Rebuild per environment.** Variance invalidates testing.
- **`latest` tag em production.** Untraceable rollback.
- **Sem retention policy.** Storage blow up.

### Progressive delivery mismatch

- **All-or-nothing em production user-facing.** Risk acumulado.
- **Canary sem metric analysis.** Manual canary doesn't help.
- **Canary sem error budget burn rate alerts.** Slow detection.

### Rollback mismatch

- **Sem rollback playbook.** Outage extension.
- **Schema migration sem reverse testado.** Hard rollback.
- **Forward-fix-only sem hotfix process.** Slow recovery.
- **Auto-rollback sem human-in-loop em business decisions.** False positives.

### Feature flags mismatch

- **Trunk-based sem flags.** Half-baked features.
- **Flags sem cleanup.** Technical debt accumulation.
- **Flags hard-coded em codigo.** Deploy required to change.

### Supply chain mismatch

- **Sem SBOM em production deliverable.** Compliance audit fail.
- **Sem signing em containers.** Supply chain attack.
- **Sem SLSA framework em high-trust.** Vulnerability.

### CI/CD security mismatch

- **Sem secret scanning.** Credentials leaked em commits.
- **Sem dependency scanning.** Vulnerable libraries.
- **Sem SAST/DAST.** OWASP attacks.
- **Sem container scanning.** Vulnerable base images.

### DORA mismatch

- **DORA metrics vanity sem action.** Just dashboards.
- **Optimizing Deployment Frequency sem Change Failure Rate.** Speed without quality.
- **Sem MTTR tracking.** Recovery blind.

### Hotfix mismatch

- **Hotfix sem gates.** Quality regression.
- **Hotfix sem post-mortem.** Repeating issues.
- **Hotfix path identico ao release normal.** Slow when needed fast.

### Multi-surface mismatch

- **Surfaces sem release coordination.** Inconsistency entre web e mobile.
- **Mobile sem TestFlight/Internal Testing.** Store rejection.
- **Extension sem rollout phased.** Buggy mass rollout.

---

## Heuristicas de calibracao

### Branching

- **Trunk-based default em SaaS.**
- **GitFlow em regulated industries.**

### Cadencia

- **Continuous deployment em SaaS web.**
- **Mensal em mobile native + extension.**

### Progressive Delivery

- **Canary baseline em production user-facing.**
- **Blue-Green em stateful workloads.**

### Feature Flags

- **Sistemica em trunk-based.**
- **LaunchDarkly em enterprise.**

### Rollback

- **Playbook documentado sempre.**
- **Auto-rollback em SLO burn rate.**

### Supply Chain

- **SBOM mandatory em production deliverable.**
- **Sigstore signing baseline em containers.**

### DORA

- **High tier achievable em 6-12 meses.**
- **Elite requires platform engineering maturity.**

### CI/CD Security

- **Secret scanning + Dependency scanning mandatory.**
- **SAST + Container scanning baseline.**

---

## Regras de combinacao invalida (R1-R22)

### R1 — Rebuild per environment
- **Padrao:** `artifact_management == "rebuild_per_env" AND production == true`
- **Acao:** PAUSAR. Variance invalidates testing.

### R2 — GitFlow em startup pequeno
- **Padrao:** `branching == "GitFlow" AND team_size < 20 AND industry != "regulated"`
- **Acao:** AVISAR. Heavyweight ceremony.

### R3 — Trunk-based sem feature flags
- **Padrao:** `branching == "trunk_based" AND feature_flags == "nao"`
- **Acao:** AVISAR. Half-baked features em production.

### R4 — Continuous deployment sem testes confiaveis
- **Padrao:** `cadencia == "continuous_deployment" AND test_coverage_critical < 70%`
- **Acao:** PAUSAR. Outages.

### R5 — Sem rollback playbook em production
- **Padrao:** `production == true AND rollback_strategy == "nao"`
- **Acao:** PAUSAR. Outage extension.

### R6 — Sem SBOM em production deliverable supply chain critical
- **Padrao:** `supply_chain_critical == true AND sbom == "nao"`
- **Acao:** PAUSAR. Compliance audit fail.

### R7 — Sem signing em containers production
- **Padrao:** `containers_production == true AND container_signing == "nao"`
- **Acao:** AVISAR. Supply chain attack risk.

### R8 — Sem secret scanning em CI/CD
- **Padrao:** `cicd_active == true AND secret_scanning == "nao"`
- **Acao:** PAUSAR. Credentials leaked.

### R9 — Sem dependency scanning em CI/CD
- **Padrao:** `cicd_active == true AND dependency_scanning == "nao"`
- **Acao:** PAUSAR. Vulnerable libraries.

### R10 — Sem SAST em production user-facing
- **Padrao:** `production_user_facing == true AND sast == "nao"`
- **Acao:** AVISAR. OWASP attacks.

### R11 — Sem container scanning em production
- **Padrao:** `containers_production == true AND container_scanning == "nao"`
- **Acao:** PAUSAR. Vulnerable base images.

### R12 — `latest` tag em production
- **Padrao:** `production == true AND container_tag == "latest"`
- **Acao:** PAUSAR. Untraceable rollback.

### R13 — Canary sem metric analysis automatica
- **Padrao:** `progressive_delivery == "canary" AND canary_analysis == "nao"`
- **Acao:** AVISAR. Manual canary doesn't help.

### R14 — All-or-nothing em production user-facing
- **Padrao:** `production_user_facing == true AND progressive_delivery == "all_or_nothing"`
- **Acao:** AVISAR. Risk acumulado.

### R15 — DORA vanity metrics sem action
- **Padrao:** `dora_tracked == true AND dora_action_loop == "nao"`
- **Acao:** AVISAR. Just dashboards.

### R16 — Optimizing Deployment Frequency sem CFR
- **Padrao:** `dora_optimized == "deployment_frequency" AND change_failure_rate_tracked == false`
- **Acao:** AVISAR. Speed without quality.

### R17 — Hotfix path identico ao release normal
- **Padrao:** `hotfix_process == "normal_release_path"`
- **Acao:** AVISAR. Slow when needed fast.

### R18 — Schema migration sem reverse testado
- **Padrao:** `schema_migrations == true AND reverse_tested == false`
- **Acao:** PAUSAR. Hard rollback.

### R19 — Auto-rollback sem human-in-loop em business decisions
- **Padrao:** `auto_rollback == "sistemic" AND human_in_loop == "nao" AND business_critical == true`
- **Acao:** AVISAR. False positives.

### R20 — Surfaces sem release coordination
- **Padrao:** `multi_surface == true AND release_coordination == "nao"`
- **Acao:** AVISAR. Inconsistency entre web e mobile.

### R21 — Mobile sem TestFlight/Internal Testing
- **Padrao:** `mobile_native == true AND testflight_internal_testing == "nao"`
- **Acao:** PAUSAR. Store rejection risk.

### R22 — Long-lived feature branches > 1 week
- **Padrao:** `branching == "trunk_based" AND avg_branch_lifetime > 7days`
- **Acao:** AVISAR. Merge hell.

---

## Referencias cruzadas

- **Taxonomy:** `_core/MODELING_PORTAL/core/lens-25-release/taxonomy.md`
- **Eixos canonicos:** `_core/DECISION_AXES_BY_LENS.md` (secao Lente 25)
- **Refinamentos por plataforma (v1.14+):** `_core/MODELING_PORTAL/platforms/{plataforma}/lens-25/`
- **Agente da lente:** `agents/modeling/wave-7/lens-25-release.md`

## Historico

| Versao | Data | Mudancas |
|--------|------|----------|
| 1.0.0 | 2026-05-27 | Versao inicial (template generico). |
| 1.1.0 | 2026-05-28 | Materializacao completa (axis-cross ~25kB). Termos taxonomicos canonicos em ingles. 7 arquetipos (A=Solo Dev Continuous Deployment Heroku/Vercel, B=Trunk-Based Startup GitHub Actions + Feature Flags, C=Progressive Delivery Argo Rollouts + Flagger, D=Multi-Surface Coordinated Release web+mobile+extension, E=Enterprise GitFlow + Release Train SAFe, F=Supply Chain Maximum SLSA Level 4 + Sigstore, G=DORA Elite High-Velocity Mature SRE). 11 categorias anti-padroes cruzados. 8 categorias heuristicas. 22 regras invalidas R1-R22. |
