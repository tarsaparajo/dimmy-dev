---
type: lens_portal_taxonomy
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

# Portal Taxonomy — Lente 25: Modelagem de Release Engineering e Entrega Continua

**Companheiro:** `_core/MODELING_PORTAL/core/lens-25-release/axis-cross.md`.

## Filosofia

**Release Engineering como Disciplina, Nao Acidente.** Modela o caminho entre "codigo aceito na branch principal" e "usuario usando a mudanca" — caminho que nenhum CI resolve sozinho. Decisoes coerentes sobre branching strategy, cadencia, artifact management, progressive delivery, rollback, hotfix e metricas DORA produzem velocity sustentavel. Decisoes incoerentes produzem ou estagnacao (release semanal manual com risco alto) ou caos (continuous deployment sem testes ou feature flags).

**Trunk-Based Development como Default (Accelerate research).** Forsgren+Humble+Kim _Accelerate_ (2018) provou empiricamente: equipes elite usam trunk-based development com branches curtas (< 1 dia). GitFlow é apropriado em contextos especificos (regulated industries com compliance heavy, software vendido em versoes com manutencao long-term), mas é minoria. Trunk-based + Feature Flags + Continuous Delivery = formula DORA Elite.

**Promote-Artifact-Don't-Rebuild.** O mesmo artefato testado em staging deve ir para producao. Rebuild por ambiente introduz variancia que invalida testes anteriores. Container images versionadas + container registries = baseline.

**Progressive Delivery como Padrao em Producao.** All-or-nothing deploys em producao acumulam risco. Canary (Netflix), Blue-Green (Humble), Shadow Traffic (Twitter), Ring Deployments (Microsoft) sao patterns canonicos. Feature Flags (cross lens-9) desacoplam deploy de ativacao.

**Rollback Playbook Explicito.** Nao apenas "como reverter" mas "em que condicoes revertemos, quem decide, qual e o criterio de saida, o que fazer com dados escritos pela versao revertida, como comunicar". Rollback de codigo é facil. Rollback de schema é dificil — Expand-Contract pattern.

**DORA Metrics como KPIs do Sistema de Entrega.** Deployment Frequency + Lead Time for Changes + Change Failure Rate + MTTR = espelho da maturidade arquitetural global (testes + acoplamento + observabilidade + organizacao). Forsgren+Humble+Kim mostrou correlacao com performance organizacional.

## Termos canonicos

### Branching Strategy

- **Trunk-Based Development.** Paul Hammant + Forsgren+Humble+Kim. Branches curtas (< 1 dia) ou direto na trunk + feature flags. DORA Elite practice.
- **GitHub Flow.** Lightweight: branch from main + PR + merge to main. Default GitHub.
- **GitFlow.** Vincent Driessen 2010. develop + main + release + hotfix + feature branches. Heavy. Declining mindshare em web/SaaS.
- **GitLab Flow.** GitLab variant: environment branches (production, staging).
- **Release Branch model.** Long-lived release branches para hotfixes em versoes anteriores. Apropriado em software vendido em versoes.
- **Release Train SAFe.** Scaled Agile Framework. Cadencia fixa multi-equipe.

### CI/CD Tools

- **GitHub Actions.** GitHub-native. Marketplace de actions. YAML.
- **GitLab CI.** GitLab-native. `.gitlab-ci.yml`.
- **CircleCI.** Independent CI/CD. Strong caching.
- **Jenkins.** Open source elder (2011 Hudson fork). Plugin ecosystem massivo. Declining mindshare.
- **Buildkite.** Hybrid (control plane managed + agents self-hosted).
- **Drone CI.** Container-native open source.
- **Argo Workflows CNCF.** Kubernetes-native workflows.
- **Tekton CNCF.** Kubernetes-native CI/CD primitives.
- **Concourse CI.** Resource-based pipelines.
- **Travis CI.** Legacy (acquired Idera 2019).
- **TeamCity JetBrains.** Commercial CI.
- **Azure DevOps Pipelines.** Microsoft.
- **AWS CodePipeline.** AWS-native.
- **Google Cloud Build.** GCP-native.
- **Bitbucket Pipelines.** Atlassian-native.
- **Spinnaker Netflix.** Multi-cloud CD.

### Build Tools

- **Bazel Google.** Multi-language hermetic builds. Used Google-scale.
- **Buck2 Meta.** Rust rewrite of Buck. Hermetic.
- **Pants Twitter.** Python+Java+Go.
- **Nx.** Monorepo build orchestration JS/TS.
- **Turborepo Vercel.** Monorepo cache-aware.
- **Lerna.** Monorepo JS/TS (Nx now).
- **Rush Microsoft.** Monorepo JS/TS.
- **Gradle.** JVM (Java+Kotlin+Scala+Android).
- **Maven.** JVM declarative XML.
- **npm/yarn/pnpm scripts.** Node ecosystem.
- **Make / Just.** Universal build runners.

### Container Registries

- **Docker Hub.** Original registry.
- **GitHub Container Registry GHCR.** GitHub-integrated.
- **AWS ECR Elastic Container Registry.** AWS-native.
- **GCP Artifact Registry.** GCP unified (formerly Container Registry).
- **Azure Container Registry ACR.** Microsoft.
- **Harbor CNCF.** Open source enterprise.
- **Quay Red Hat.** Red Hat enterprise.
- **JFrog Artifactory.** Universal artifact repo.
- **GitLab Container Registry.** GitLab-integrated.

### Progressive Delivery Tools

- **Argo Rollouts.** Kubernetes CRDs (Canary, Blue/Green, Experiment, AnalysisTemplate).
- **Flagger Weaveworks Flux.** Progressive Delivery K8s.
- **AWS CodeDeploy.** Blue/Green + Canary for EC2 / Lambda / ECS.
- **Spinnaker Netflix.** Multi-cloud CD with managed delivery.
- **LaunchDarkly.** Feature flags + progressive rollout.
- **Split.io.** Feature flags + impact measurement.
- **GrowthBook.** Open source experimentation + feature flags.

### Canary Analysis

- **Kayenta Spinnaker.** Google+Netflix Automated Canary Analysis (ACA).
- **Prometheus + custom rules.** Manual canary metrics.
- **Honeycomb queries.** High-cardinality canary diff.
- **Datadog monitors.** Datadog-based.
- **Argo Rollouts AnalysisTemplate.** K8s-native canary analysis.

### Deployment Strategies

- **Recreate.** Shutdown old + start new. Downtime. Default K8s `Recreate`.
- **Rolling Update.** Replace pods incrementally. K8s default.
- **Blue-Green Humble.** Two identical environments + traffic switch. Instant rollback.
- **Canary Netflix.** Subset of users sees new version. Metrics analysis. Promote or rollback.
- **A/B Testing Deployment (cross lens-26).** Statistical experiment with metrics. Not for risk reduction primarily.
- **Shadow Traffic Twitter.** Production receives real traffic, response discarded. Measure load+correctness.
- **Ring Deployments Microsoft.** Internal → Beta → Public rings of confidence.
- **Dark Launch.** Deploy code but inactive (feature flag off). Test in production with no users.

### Rollback Strategies

- **Rolling Rollback.** Revert via new deployment of previous version.
- **Database Forward-Fix-Only.** Never rollback schema. Always migrate forward to compatible state.
- **Schema Migration Reverse.** Flyway / Liquibase / Alembic `down` migrations. Risky.
- **Feature Flag Kill Switch.** Instant disable via flag. Cross lens-9.
- **Saga Compensating Transactions (cross lens-13).** For distributed transactions.
- **Auto-Rollback on Alarm.** SLO burn rate triggers automatic rollback.

### Artifact Management

- **Rebuild per environment ANTI-PATTERN.** Variance invalidates testing.
- **Artifact Promotion.** Same artifact dev → staging → prod.
- **Container Image Versioning.** Semantic version tags + immutable digest pinning.
- **Registry Retention Policy.** Keep N latest + signed releases + delete unsigned older.
- **Artifact Caching.** Build artifact cache between stages.

### Supply Chain Security

- **SBOM Software Bill of Materials.** Inventario de componentes em artefato.
- **SPDX Linux Foundation.** SBOM format standard.
- **CycloneDX OWASP.** SBOM format standard.
- **Syft Anchore.** SBOM generator open source.
- **Trivy SBOM.** Aqua Security SBOM generator.
- **FOSSA.** Commercial supply chain security.
- **Snyk.** Commercial supply chain + vulnerability.
- **Black Duck Synopsys.** Commercial OSS security.

### Build Provenance

- **Sigstore Linux Foundation.** Open source software signing ecosystem.
- **Cosign.** Container signing.
- **Rekor.** Transparency log.
- **Fulcio.** Free CA for code signing.
- **in-toto.** Attestation framework.
- **SLSA Supply-chain Levels for Software Artifacts.** Google framework Levels 1-4.
  - SLSA 1: Documented build process.
  - SLSA 2: Hosted build service + tamper-resistance.
  - SLSA 3: Hardened source + builds + isolated.
  - SLSA 4: Two-person review + hermetic + reproducible.
- **GUAC Graph Aggregation Universal Catalog.** Supply chain metadata graph.
- **Tekton Chains.** Tekton pipeline signing + attestation.

### Feature Flag Platforms (Cross Lens-9)

- **LaunchDarkly.** Market leader. Enterprise.
- **Split.io.** Feature flags + impact measurement.
- **GrowthBook.** Open source feature flags + experimentation.
- **Unleash.** Open source feature flags (Finn.no origin).
- **Flagsmith.** Open source feature flags.
- **ConfigCat.** Simple feature flags SaaS.
- **PostHog Feature Flags.** Integrated with analytics.
- **Statsig.** Feature flags + experimentation.
- **Optimizely Rollouts.** Free tier of Optimizely.

### DORA Metrics

- **Deployment Frequency.** How often production deployments.
- **Lead Time for Changes.** Time from code commit to production.
- **Change Failure Rate.** Percentage of deployments causing failure in production.
- **MTTR Mean Time To Recover.** Time to restore service after failure.

### DORA Performance Tiers

| Tier | Deploy Freq | Lead Time | CFR | MTTR |
|------|-------------|-----------|-----|------|
| Elite | On-demand multiple/day | < 1 hour | 0-15% | < 1 hour |
| High | 1/day to 1/week | 1 day to 1 week | 16-30% | < 1 day |
| Medium | 1/week to 1/month | 1 week to 1 month | 16-30% | 1 day to 1 week |
| Low | < 1/6 months | 1 to 6 months | 16-30% | 1 week to 1 month |

### DORA Metrics Platforms

- **Sleuth.** Engineering metrics.
- **Faros AI.** Engineering metrics platform.
- **LinearB.** Engineering performance.
- **Haystack.** Engineering metrics.
- **Jellyfish.** Engineering management.
- **Pluralsight Flow.** Code metrics.
- **Allstacks.** Engineering ops.
- **Code Climate Velocity.** Engineering metrics.
- **DX (DevExperience).** Developer experience platform.

### CI/CD Security

- **Secret scanning.** Gitleaks, TruffleHog, GitGuardian, GitHub Secret Scanning.
- **Dependency scanning.** Dependabot GitHub, Renovate Mend, Snyk Dependencies.
- **SAST Static Application Security Testing.** SonarQube, Semgrep, CodeQL GitHub, Checkmarx, Veracode, Snyk Code.
- **DAST Dynamic Application Security Testing.** OWASP ZAP, Burp Suite, Acunetix.
- **Container scanning.** Trivy, Grype, Snyk Container, Anchore.
- **IaC scanning.** Checkov Bridgecrew, tfsec, KICS, Snyk IaC.
- **License scanning.** FOSSA, Snyk License, WhiteSource Mend.

### Pre-Commit Hooks

- **Husky.** JS pre-commit hooks.
- **pre-commit.** Python framework (langs supported).
- **lefthook.** Go pre-commit fast.
- **simple-git-hooks.** Lightweight Husky alternative.

### Commit Conventions

- **Conventional Commits 1.0.0.** Spec for commit messages.
- **Angular Commits.** Format Angular team adopted.
- **SemVer Semantic Versioning.** MAJOR.MINOR.PATCH.
- **standard-version.** Automatic CHANGELOG.
- **semantic-release.** Fully automated release.
- **Release Please Google.** Release automation.
- **Changesets.** Monorepo versioning.

### Monorepo Tooling

- **Nx.** Affected-only builds + caching + plugins.
- **Turborepo Vercel.** Cache-aware monorepo.
- **Bazel.** Hermetic builds. Google-scale.
- **Rush Microsoft.** Monorepo JS/TS enterprise.
- **Lerna.** Now part of Nx.
- **Pants Twitter.** Polyglot monorepo.

### Cache Strategies

- **GitHub Actions cache.** `actions/cache` action.
- **BuildKit cache.** Docker BuildKit layer cache.
- **sccache Rust.** Shared compilation cache.
- **Docker layer caching.** Standard Docker layers.
- **Dependency caches.** node_modules, vendor, .m2, ~/.gradle.

### Hermetic Builds

- **Bazel hermetic.** No network during builds.
- **Nix builds.** Reproducible by design.
- **Docker BuildKit reproducible.** `--build-arg SOURCE_DATE_EPOCH`.

### Pipeline-as-Code

- **GitHub Actions YAML.**
- **GitLab CI YAML.**
- **Jenkinsfile Groovy.**
- **Tekton CRDs.**
- **Argo Workflows YAML.**

### Database Deployment Patterns

- **Expand-Contract.** Add new schema (Expand) + dual-write + migrate reads + remove old (Contract).
- **Blue-Green Database.** Two databases + switch (rare).
- **Online schema migration tools.**
  - **Vitess.** YouTube MySQL sharding + online migration.
  - **gh-ost GitHub.** Online schema migration MySQL.
  - **pt-online-schema-change Percona.** MySQL online migration.
  - **pg_repack.** PostgreSQL online VACUUM FULL.

### Hotfix Process

- **Forward-Fix-First (Amazon culture).** Avoid rollback when fix is faster.
- **Cherry-Pick to Release Branch.** In GitFlow.
- **Direct-to-Trunk (Etsy mode).** Trunk-based hotfix path.
- **Hotfix Gates Reduced.** Smoke tests + minimal canary, faster.

### Multi-Surface Release Pipelines (Cross Lens-31)

- **Web — continuous deployment.** Deploy direto.
- **Mobile native — TestFlight Apple + Google Play Internal Testing + Store Review (1-7 dias).**
- **Mobile hybrid — CodePush Microsoft / Expo OTA Updates JS bundle.**
- **Browser extension — Chrome Web Store + Mozilla Add-ons + Edge Add-ons (review 1-7 dias).**
- **Desktop — Code signing (Apple Notarization + Windows Authenticode) + auto-update (Electron-updater / Sparkle / Squirrel).**
- **WordPress plugin — WordPress.org SVN repository + version compatibility matrix.**
- **Webhooks — Versioned endpoints + signature versioning + sunset notification (cross lens-18).**

### Mobile Release Tools

- **Apple TestFlight.** iOS beta distribution.
- **Google Play Internal Testing.** Android beta.
- **Firebase App Distribution.** Cross-platform beta.
- **AppCenter Microsoft.** Cross-platform CI/CD + distribution.
- **Fastlane.** Mobile automation (iOS+Android).
- **Bitrise.** Mobile CI/CD.
- **Codemagic.** Flutter+RN+iOS+Android CI/CD.

### Browser Extension Tools

- **Chrome Web Store.** Google.
- **Mozilla Add-ons.** Firefox.
- **Microsoft Edge Add-ons.** Edge.
- **Safari Extensions.** Apple.
- **web-ext Mozilla.** CLI for extension dev+publish.

### Desktop Release Tools

- **Apple Notarization.** Required for macOS Catalina+.
- **Windows Authenticode.** Code signing Windows.
- **Electron-updater.** Auto-update Electron.
- **Squirrel.** Auto-update framework.
- **Sparkle macOS.** Auto-update macOS native.
- **MSI/DMG/AppImage.** Installer formats.

### Release Coordination Tools

- **ReleaseNotes.io.** Release notes service.
- **GitHub Releases.** GitHub integrated.
- **GitLab Releases.** GitLab integrated.
- **Conventional Commits.** Spec for commit messages.
- **Semantic Release.** Fully automated release.
- **Release Please Google.** Release automation.
- **Changesets.** Monorepo versioning.

## Heuristicas de modelagem

### Quando trunk-based vs GitFlow

- **Trunk-based** default em web/SaaS. < 1 day branches + feature flags.
- **GitHub Flow** se equipe pequena + sem feature flags maduros.
- **GitFlow** apenas em: software vendido em versoes long-term, regulated industries com release ceremony heavy, multiple maintenance branches.

### Quando continuous deployment vs cadencia

- **Continuous deployment** se: trunk-based + testes automaticos confiaveis + progressive delivery + observabilidade madura.
- **Multiplas/dia** se: CD-ready mas politica humana ainda manual.
- **Diario** se: testes manuais ainda parte do gate.
- **Semanal+** se: regulated industries OR compliance heavy.

### Quando progressive delivery

- **Canary** baseline em production user-facing.
- **Blue-Green** se: instant rollback critical OR stateful workload.
- **Shadow Traffic** se: testing real load before promoting.
- **Ring Deployments** se: large user base + risk mitigation por escalada.

### Quando feature flags

- **Sistemica** se: trunk-based + continuous deployment.
- **Parcial** se: feature flag para riskos + dark launches.
- **Sem flags** se: small team + lower risk tolerance.

### Quando rollback automatico

- **Auto-rollback** se: SLO burn rate elevado em canary.
- **Manual rollback** se: human decision required (business impact analysis).

### DORA Elite targets

- **Deployment Frequency: multiplas por dia.**
- **Lead Time for Changes: < 1h.**
- **Change Failure Rate: 0-15%.**
- **MTTR: < 1h.**

### Supply chain security

- **SBOM mandatory** em production deliverable.
- **Sigstore signing** baseline em containers.
- **SLSA Level 2+** apos compliance audit.

## Referencias bibliograficas

### Continuous Delivery

- **Humble, Jez + Farley, David. _Continuous Delivery_.** Addison-Wesley 2010. Foundational.
- **Forsgren, Nicole + Humble, Jez + Kim, Gene. _Accelerate_.** IT Revolution 2018. DORA research.
- **Kim, Gene et al. _The DevOps Handbook_.** IT Revolution 2016.
- **Beyer, Betsy et al. _Site Reliability Engineering_.** O'Reilly 2016. Google SRE Book.

### Trunk-Based Development

- **Hammant, Paul.** trunkbaseddevelopment.com.

### Progressive Delivery

- **Netflix Tech Blog.** Spinnaker + canary articles.
- **Humble, Jez.** Blue/Green deployment.

### Supply Chain Security

- **SLSA Framework.** slsa.dev. Google.
- **Sigstore.** sigstore.dev. Linux Foundation.
- **SPDX.** spdx.dev. Linux Foundation.
- **CycloneDX.** cyclonedx.org. OWASP.

### Branching Strategy

- **Driessen, Vincent.** "A successful Git branching model" 2010 (GitFlow original).
- **Atlassian GitFlow Tutorial.**

## Ferramentas e plataformas

### CI/CD Top Tier
- **GitHub Actions.** GitHub-native.
- **GitLab CI.** GitLab-native.
- **CircleCI.** Strong caching.

### Build Tools
- **Nx.** Monorepo JS/TS.
- **Turborepo.** Vercel monorepo cache.
- **Bazel.** Google-scale hermetic.

### Container Registries
- **GHCR.** GitHub-integrated.
- **AWS ECR.** AWS-native.
- **Harbor.** Enterprise open source.

### Progressive Delivery
- **Argo Rollouts.** K8s CRDs.
- **Flagger.** Weaveworks.
- **Spinnaker.** Multi-cloud CD.

### Feature Flags
- **LaunchDarkly.** Enterprise.
- **GrowthBook.** Open source.
- **Unleash.** Open source.

### Supply Chain
- **Sigstore.** Linux Foundation.
- **SLSA.** Google framework.
- **Syft.** SBOM generator.

### DORA Platforms
- **Sleuth.** Engineering metrics.
- **LinearB.** Performance.
- **Jellyfish.** Engineering mgmt.

### CI/CD Security
- **Dependabot.** Dependencies GitHub.
- **Snyk.** Multi-purpose.
- **Trivy.** Container.
- **Semgrep.** SAST.
- **Gitleaks.** Secret scanning.

## Heuristicas de modelagem por arquetipo

### Arquetipo "Solo Dev Continuous Deployment"

- **Branching:** trunk-based direto
- **Cadencia:** continuous deployment (Vercel/Netlify auto)
- **Progressive:** Vercel/Netlify automatic
- **Rollback:** Vercel/Netlify instant
- **DORA:** Elite by construction (small scope)

### Arquetipo "Trunk-Based Startup"

- **Branching:** trunk-based + PR review
- **Cadencia:** multiplas por dia
- **CI/CD:** GitHub Actions
- **Feature flags:** parcial (GrowthBook OS)
- **Progressive:** canary manual
- **DORA:** High tier target

### Arquetipo "Progressive Delivery Argo"

- **Branching:** trunk-based + GitFlow para release
- **CI/CD:** GitHub Actions + ArgoCD
- **Progressive:** Argo Rollouts canary + AnalysisTemplate
- **Feature flags:** sistemica (LaunchDarkly)
- **DORA:** Elite

### Arquetipo "Multi-Surface Coordinated Release"

- **Web:** Vercel/Netlify continuous
- **Mobile native:** TestFlight + Play Internal Testing + store review
- **Extension:** Chrome Web Store + Mozilla Add-ons + Edge Add-ons
- **Desktop:** Code signing + auto-update
- **WordPress:** WordPress.org SVN
- **Coordination:** dependency graph + multi-surface release window

### Arquetipo "Enterprise GitFlow + Release Train"

- **Branching:** GitFlow + SAFe Release Train
- **Cadencia:** mensal release train
- **Progressive:** Blue-Green + ring deployments
- **Artifact:** SBOM + signing + supply chain attestation
- **DORA:** Medium tier (regulated tradeoff)

### Arquetipo "Supply Chain Maximum SLSA Level 4"

- **Build:** Bazel hermetic
- **Signing:** Cosign + Sigstore + Rekor transparency log
- **SBOM:** Syft + SPDX + CycloneDX
- **Attestation:** in-toto + Tekton Chains
- **SLSA Level:** Level 4 (two-person review + hermetic + reproducible)
- **CI/CD security:** SAST + DAST + Container + IaC + License + Dependencies + Secret scan completo
- **Compliance:** SOC2 + ISO27001 + FedRAMP

### Arquetipo "DORA Elite High-Velocity Mature SRE"

- **Branching:** trunk-based
- **Cadencia:** continuous deployment
- **Progressive:** Argo Rollouts auto-promote + auto-rollback on SLO burn
- **Feature flags:** sistemica
- **Observability:** SLI/SLO + error budget burn rate + post-mortem culture
- **DORA metrics:** Elite (multiplas por dia + < 1h lead time + < 15% CFR + < 1h MTTR)
- **DORA platform:** Sleuth OR LinearB

## Anti-padroes

### Branching mismatch

- **GitFlow em startup pequeno.** Heavyweight ceremony.
- **Trunk-based sem feature flags.** Half-baked features em production.

### Cadencia mismatch

- **Continuous deployment sem testes confiaveis.** Outages.
- **Release semanal manual em SaaS.** DORA Low tier.

### Artifact mismatch

- **Rebuild per environment.** Variance invalidates testing.
- **Latest tag em production.** Untraceable rollback.
- **Sem retention policy.** Storage blow up.

### Progressive delivery mismatch

- **All-or-nothing em production user-facing.** Risk acumulado.
- **Canary sem metric analysis.** Manual canary doesn't help.

### Rollback mismatch

- **Sem rollback playbook.** Outage extension.
- **Schema migration sem reverse.** Hard rollback.
- **Forward-fix-only sem hotfix process.** Slow recovery.

### Feature flags mismatch

- **Trunk-based sem flags.** Half-baked features.
- **Flags sem cleanup.** Technical debt accumulation.

### Supply chain mismatch

- **Sem SBOM em production deliverable.** Compliance audit fail.
- **Sem signing em containers.** Supply chain attack.
- **Sem SLSA framework em high-trust.** Vulnerability.

### CI/CD security mismatch

- **Sem secret scanning.** Credentials leaked em commits.
- **Sem dependency scanning.** Vulnerable libraries.
- **Sem SAST/DAST.** OWASP attacks.

### DORA mismatch

- **DORA metrics vanity sem action.** Just dashboards.
- **Optimizing Deployment Frequency sem Change Failure Rate.** Speed without quality.

### Hotfix mismatch

- **Hotfix sem gates.** Quality regression.
- **Hotfix sem post-mortem.** Repeating issues.

### Multi-surface mismatch

- **Surfaces sem release coordination.** Inconsistency entre web e mobile.
- **Mobile sem TestFlight/Internal Testing.** Store rejection.

## Conexoes com outras lentes

- **Lente 8 (Testes):** Testes sao gates de qualidade do pipeline de release. Coverage + contract testing + E2E.
- **Lente 9 (Variabilidade):** Feature flags desacoplam deploy de ativacao. Sistemica em trunk-based.
- **Lente 12 (Integracoes):** API versioning + contract testing cross lens-12.
- **Lente 14 (Acoplamento):** Loose coupling permite deploy independente.
- **Lente 17 (Observabilidade):** SLO burn rate + canary metrics. Auto-rollback signal.
- **Lente 18 (Evolucao):** ADRs + deprecation policy + sunset cycles.
- **Lente 22 (Sistemas):** Topologia influencia release strategy (monolith vs microservices).
- **Lente 23 (Plataforma):** IaC + GitOps + ephemeral envs = platform of release pipeline.
- **Lente 26 (Analytics):** A/B testing deployment = analytics cross.
- **Lente 27 (Times):** Team Topologies + ownership + cognitive load on releases.
- **Lente 31 (Surfaces):** Pipeline por superficie + coordenacao multi-superficie.

## Historico

| Versao | Data | Mudancas |
|--------|------|----------|
| 1.0.0 | 2026-05-27 | Versao inicial (template generico). |
| 1.1.0 | 2026-05-28 | Materializacao completa (~48kB). 6 secoes Branching Strategy + CI/CD Tools + Build Tools + Container Registries + Progressive Delivery + Canary Analysis, 4 secoes Deployment + Rollback + Artifact Mgmt + Supply Chain Security, 5 secoes Build Provenance Sigstore+SLSA + Feature Flags + DORA Metrics + DORA Tiers + DORA Platforms, 7 secoes CI/CD Security + Pre-Commit + Commit Conventions + Monorepo Tooling + Cache + Hermetic + Pipeline-as-Code, 5 secoes Database Deployment + Hotfix + Multi-Surface + Mobile + Browser Extension + Desktop + Release Coordination. 7 arquetipos. Bibliografia Humble+Farley/Forsgren+Humble+Kim/Driessen/Sigstore/SLSA. |
