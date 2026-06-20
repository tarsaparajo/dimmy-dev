---
type: lens_portal_taxonomy
substrate_status: monolith
lens_number: 23
lens_slug: "platform"
lens_name: "Modelagem de Plataforma e Infraestrutura de Execucao"
wave: 7
portal_version: "1.1.0"
last_updated_at: "2026-05-28"
plugin_introduced_at: "1.13.0"
plugin_compatible_since: "1.13.0"
---

# Portal Taxonomy — Lente 23: Modelagem de Plataforma e Infraestrutura de Execucao

**Companheiro:** `_core/MODELING_PORTAL/core/lens-23-platform/axis-cross.md`.

## Filosofia

**Plataforma como Substrato Concreto Onde o Sistema Roda.** A modelagem de plataforma define a camada concreta — agnostica de provedor em principio, mas explicita em decisoes estruturais: escolha de cloud/edge/on-premise, hierarquia organizacional, topologia de rede, IaC, seguranca, custo. A fronteira critica: o que e responsabilidade da plataforma (compartilhada entre produtos) vs o que e responsabilidade de cada produto. Lock-in deliberado vs abstracao para portabilidade e decisao consciente — nao acidental.

**Provider-Agnostico vs Provider-Specifico.** A modelagem da lente deve **descrever decisoes em termos agnosticos** (multi-region active-active, GitOps, zero-trust network) e mapear para primitivas especificas (Route53 + DynamoDB Global Tables; Cloud DNS + Spanner; etc) apenas quando necessario. Isso preserva opcionalidade arquitetural e permite refinamento durante Stack Decision Gate.

**IaC como Fonte da Verdade Unica.** Toda infraestrutura provisionada via codigo versionado. Mudancas via PR review + drift detection sistemica. Zero-tolerance para "ClickOps" em production (configuracao manual via console).

**Custo como Cidadao de Primeira Classe.** FinOps Foundation principles: showback/chargeback, tagging para atribuicao, unit economics, anomaly detection. Custo nao e afterthought — e dimensao de design.

## Termos canonicos

### Container orchestration

- **Kubernetes (CNCF).** Container orchestrator de facto. Self-hosted ou managed.
- **EKS Elastic Kubernetes Service AWS.** Managed Kubernetes control plane.
- **GKE Google Kubernetes Engine.** GCP managed Kubernetes (referencia historica — Google invented K8s from Borg).
- **AKS Azure Kubernetes Service.** Microsoft managed Kubernetes.
- **OpenShift Red Hat.** Enterprise Kubernetes distribution com developer tooling.
- **Rancher SUSE.** Multi-cluster Kubernetes management.
- **K3s Rancher.** Lightweight Kubernetes para edge/IoT.
- **Nomad HashiCorp.** Alternative orchestrator (containers + non-container workloads).
- **Docker Swarm.** Legacy (Docker Inc abandoned focus em favor de K8s).

### PaaS Container

- **AWS ECS Elastic Container Service.** AWS-native container orchestration.
- **AWS Fargate.** Serverless containers (ECS/EKS).
- **Google Cloud Run.** Serverless containers Google. Knative-based.
- **Azure Container Apps.** Microsoft managed container platform.
- **Azure Container Instances ACI.** Simple container hosting Azure.
- **Render.** Developer-friendly PaaS (containers + static + databases).
- **Fly.io.** Region-distributed container platform com global Anycast.
- **Railway.** Heroku-style PaaS modern.
- **Heroku Salesforce.** Original PaaS (declining mindshare 2020+).
- **Koyeb.** Serverless container platform European.
- **Northflank.** Modern PaaS com microservices focus.
- **DigitalOcean App Platform.** DO managed PaaS.

### Serverless Functions

- **AWS Lambda.** Functions-as-a-Service AWS.
- **Google Cloud Functions.** GCP FaaS.
- **Azure Functions.** Microsoft FaaS.
- **Cloudflare Workers.** V8 isolates edge runtime (low cold start).
- **Vercel Functions.** Node/Edge Runtime integrated Next.js.
- **Vercel Edge Functions.** V8 isolates edge.
- **Netlify Functions.** AWS Lambda underneath.
- **Netlify Edge Functions.** Deno-based edge.
- **Deno Deploy.** Deno runtime edge functions.
- **Fastly Compute@Edge.** WebAssembly-based edge compute.
- **Akamai EdgeWorkers.** JavaScript edge.
- **AWS Lambda@Edge.** Lambda em CloudFront edge locations.

### VMs

- **AWS EC2 Elastic Compute Cloud.** AWS VMs.
- **GCE Google Compute Engine.** GCP VMs.
- **Azure Virtual Machines.** Microsoft VMs.
- **DigitalOcean Droplets.** Developer-friendly VPS.
- **Linode Akamai.** VPS provider acquired Akamai.
- **Hetzner.** Cost-effective European VPS.
- **OVH OVHcloud.** European cloud.
- **Scaleway.** French cloud.
- **Vultr.** Independent cloud VPS.
- **Oracle Cloud Infrastructure OCI.** Oracle cloud.
- **IBM Cloud.** IBM (former SoftLayer).

### Frontend PaaS

- **Vercel.** Next.js-native deployment platform. Co-creator Next.js.
- **Netlify.** Jamstack pioneer. SPA + static.
- **Cloudflare Pages.** Cloudflare static + Functions integration.
- **AWS Amplify Hosting.** AWS frontend platform.
- **Azure Static Web Apps.** Microsoft static + Functions.
- **Firebase Hosting.** Google integrated com Firestore + Functions.
- **GitHub Pages.** Free static (Jekyll-based default).
- **GitLab Pages.** Self-hosted GitLab static.
- **Render Static Sites.** Static hosting Render.
- **Surge.sh.** Simple static deploy.

### Cloud Provider Primary

- **AWS Amazon Web Services.** Largest cloud (33% market share). Deepest service catalog.
- **Microsoft Azure.** 2nd largest (22%). Enterprise/Windows shop preferred.
- **GCP Google Cloud Platform.** 3rd largest (~10%). Strong em data/ML.
- **Cloudflare.** Edge-first (200+ POPs). Workers ecosystem.
- **DigitalOcean.** Developer-friendly. Predictable pricing.
- **Vercel.** Frontend specialty (Next.js native).
- **Netlify.** Jamstack specialty.
- **Fly.io.** Region-distributed app platform.
- **Hetzner.** Cost-effective European bare metal.
- **Oracle Cloud.** Oracle workloads + Free Tier generous.
- **IBM Cloud.** Enterprise IBM customers.
- **Alibaba Cloud.** China + APAC.

### Multi-Cloud Abstraction Tools

- **Terraform HashiCorp.** Provider-agnostic IaC (1000+ providers).
- **OpenTofu Fork Terraform.** Open source community fork (post-license change 2023).
- **Pulumi.** Multi-language SDK (TypeScript/Python/Go/.NET/Java).
- **Crossplane CNCF.** Kubernetes-native multi-cloud.
- **AWS CDK Cloud Development Kit.** AWS-specific multi-language IaC.
- **CDKTF CDK for Terraform.** TypeScript/Python over Terraform.
- **SST Serverless Stack.** AWS serverless IaC.
- **Ansible Red Hat.** Configuration management.

### IaC Tool

- **Terraform.** Industry standard. HCL DSL.
- **OpenTofu.** Open source Terraform fork.
- **Pulumi.** Real languages (TS/Py/Go/C#/Java/YAML).
- **AWS CDK.** AWS-native multi-language.
- **AWS CloudFormation.** AWS-native YAML/JSON IaC.
- **Azure ARM Templates / Bicep.** Microsoft IaC.
- **GCP Deployment Manager.** GCP-native.
- **Crossplane.** Kubernetes-native multi-cloud.

### Configuration Management

- **Ansible Red Hat.** Agentless config mgmt (SSH-based). YAML.
- **Chef Progress Software.** Ruby-based.
- **Puppet Perforce.** DSL-based.
- **SaltStack VMware.** Python-based.

### GitOps

- **ArgoCD CNCF.** Kubernetes GitOps de facto.
- **Flux CNCF.** Alternative GitOps controller.
- **Jenkins X.** Cloud-native CI/CD em K8s.
- **Argo Rollouts.** Progressive Delivery K8s (Canary, Blue/Green).
- **Flagger Weaveworks.** Progressive Delivery.

### Drift Detection

- **Driftctl Snyk.** Open source drift detection.
- **env0.** Terraform Cloud alternative.
- **Spacelift.** Sophisticated IaC platform.
- **Terraform Cloud HashiCorp.** Hosted Terraform + drift detection.
- **Atlantis.** Open source Terraform PR automation.

### Network Connectivity

- **VPC Virtual Private Cloud AWS.** AWS network isolation.
- **VNet Virtual Network Azure.** Microsoft equivalent.
- **VPC GCP.** GCP equivalent.
- **Subnets public + private.** Public Internet routing vs private internal.
- **NAT Gateway.** Outbound from private subnets.
- **Internet Gateway IGW.** Inbound + outbound public.
- **VPC Peering.** Direct connection between VPCs.
- **Transit Gateway AWS.** Hub-and-spoke network topology.
- **VPN Site-to-Site.** Encrypted tunnel on-premise to cloud.
- **AWS PrivateLink.** Private endpoint to AWS services.
- **GCP Private Service Connect.** GCP equivalent.
- **Azure Private Link.** Microsoft equivalent.
- **Direct Connect AWS.** Dedicated network connection.
- **Cloud Interconnect GCP.** GCP dedicated.
- **ExpressRoute Azure.** Microsoft dedicated.

### Service Mesh

- **Istio.** Google/IBM-backed feature-rich service mesh.
- **Linkerd CNCF.** Lightweight Rust-based.
- **Cilium eBPF.** Network + mesh via eBPF kernel.
- **Consul Connect HashiCorp.** Service mesh + service discovery.
- **AWS App Mesh.** AWS-native.
- **Envoy CNCF.** Underlying proxy (Istio + others).

### Ingress / Load Balancers

- **NGINX Ingress Controller.** K8s ingress de facto.
- **Traefik.** Modern reverse proxy + ingress.
- **Envoy Proxy.** Lightning fast L7.
- **Contour Project Contour CNCF.** Envoy-based ingress.
- **Gloo Edge Solo.io.** API Gateway + Ingress.
- **AWS ALB Application Load Balancer.** AWS L7.
- **AWS NLB Network Load Balancer.** AWS L4.
- **GCP Cloud Load Balancing.** GCP integrated.
- **Azure Load Balancer.** Microsoft.

### Zero-Trust Networking

- **BeyondCorp Google.** Original zero-trust paper.
- **Cloudflare Access.** Zero-trust network access (ZTNA).
- **Tailscale.** WireGuard mesh VPN.
- **Twingate.** Zero-trust remote access.
- **Zscaler.** Enterprise ZTNA leader.
- **Palo Alto Prisma Access.** Enterprise.
- **Okta WIC Workforce Identity Cloud.** Identity-driven access.

### Multi-Region Strategy

- **Single-region.** All resources em uma regiao.
- **Multi-region active-passive.** Primary + DR standby.
- **Multi-region active-active.** Traffic served from multiple regions concurrently.
- **Pilot-light.** Minimal DR infra (data replicated, compute scaled-up on failover).
- **Warm Standby.** Smaller DR copy running.
- **Hot Standby.** Full DR copy running.
- **Geographic isolation per tenant.** EU customers em EU, US em US (GDPR + data residency).

### Data Replication Cross-Region

- **AWS S3 Cross-Region Replication CRR.** Object storage replication.
- **DynamoDB Global Tables.** Multi-region multi-master.
- **Aurora Global Database.** Postgres/MySQL low-RPO replication.
- **Google Cloud Spanner multi-region.** Globally consistent.
- **CockroachDB Multi-Region.** Distributed SQL.
- **Cosmos DB Azure.** Multi-master multi-region.

### RPO / RTO

- **RPO Recovery Point Objective.** Max data loss tolerable.
- **RTO Recovery Time Objective.** Max downtime tolerable.

### DNS / Failover

- **AWS Route53.** AWS DNS + health checks + failover routing.
- **GCP Cloud DNS.** GCP DNS.
- **Azure DNS.** Microsoft DNS.
- **Cloudflare DNS.** Edge DNS (1.1.1.1).
- **NS1 IBM.** Enterprise DNS.
- **Anycast routing.** Single IP from multiple locations.
- **GSLB Global Server Load Balancing.** F5 BIG-IP, Citrix NetScaler, A10.

### CDN

- **AWS CloudFront.** AWS CDN.
- **Cloudflare.** Edge-first CDN + Workers + R2.
- **Fastly.** Real-time CDN + Compute@Edge.
- **Akamai.** Original CDN (1998). Enterprise.
- **Bunny CDN.** Cost-effective.
- **KeyCDN.** Mid-tier.
- **Azure CDN.** Microsoft.
- **Google Cloud CDN.** GCP.
- **jsDelivr.** Open source CDN for npm/GitHub.

### Edge Database

- **Cloudflare D1.** SQLite at edge.
- **Cloudflare R2.** S3-compatible object storage (no egress fees).
- **Cloudflare KV.** Eventually-consistent key-value.
- **Cloudflare Durable Objects.** Strong consistency stateful.
- **Cloudflare Vectorize.** Vector database edge.
- **Cloudflare Queues.** Message queue edge.
- **Turso libSQL.** Edge SQLite globally distributed.
- **Fauna.** Multi-region serverless database.
- **Upstash Redis.** Serverless Redis edge.
- **PlanetScale.** MySQL with edge replicas.
- **Neon Serverless Postgres.** Postgres branching.
- **Vercel KV.** Redis-compatible managed.
- **Vercel Postgres.** Neon under the hood.
- **Vercel Blob.** Object storage.

### Lock-In Posture

- **Lock-in deliberado.** Vendor depth em troca de produtividade (AWS-native).
- **Abstracoes para portabilidade.** Wrapper interno isolando vendor APIs.
- **Multi-cloud verdadeiro.** Crossplane / Pulumi / Terraform com providers multiplos.
- **Open standards.** CNCF Kubernetes, OCI containers, OpenTelemetry — portabilidade via standards.

### Ephemeral Environments

- **Vercel Preview Deployments.** PR previews automaticos.
- **Netlify Deploy Previews.** PR previews.
- **Render PR Previews.** PR-scoped envs.
- **Heroku Review Apps.** Per-PR env.
- **Garden.io.** Multi-service ephemeral envs.
- **Okteto Cloud.** K8s development environments.
- **Tilt.** Local-first K8s dev.
- **Devbox Jetify.** Nix-based dev environments.
- **GitPod.** Cloud development environments.
- **GitHub Codespaces.** GitHub-integrated cloud IDE.
- **Coder.** Self-hosted dev environments.
- **Daytona.** Open source dev environment manager.

### Organizational Hierarchy

- **AWS Organizations.** Multi-account management. OUs (Organizational Units) + SCPs (Service Control Policies).
- **AWS Control Tower.** Landing zone setup.
- **GCP Resource Manager.** Folders + Projects hierarchy.
- **GCP Organization Policy Service.** Cross-project constraints.
- **Azure Management Groups.** Hierarchical scope.
- **Azure Subscriptions + Resource Groups.** Microsoft scoping.
- **Cross-account IAM AssumeRole.** Federated access between accounts.

### Secrets Management

- **AWS Secrets Manager.** AWS-native secrets.
- **AWS Systems Manager Parameter Store.** Cheap secret storage AWS.
- **GCP Secret Manager.** GCP-native.
- **Azure Key Vault.** Microsoft-native.
- **HashiCorp Vault.** Multi-cloud secrets + PKI + transit encryption.
- **Doppler.** Developer-friendly secrets.
- **1Password Secrets Automation.** 1Password for infra.
- **Infisical.** Open source secrets management.

### KMS Key Management Service

- **AWS KMS.** AWS managed keys.
- **GCP Cloud KMS.** GCP equivalent.
- **Azure Key Vault.** Combines secrets + keys.
- **HashiCorp Vault Transit.** Encryption-as-a-Service.

### Certificate Management

- **AWS ACM Certificate Manager.** Free TLS certs for AWS services.
- **Let's Encrypt.** Free ACME-based certs (90-day).
- **Cloudflare SSL.** Free Universal SSL.
- **cert-manager Kubernetes.** Automated cert provisioning K8s.
- **DigiCert.** Enterprise commercial CA.
- **Sectigo.** Commercial CA.

### WAF Web Application Firewall

- **AWS WAF.** AWS managed WAF.
- **Cloudflare WAF.** Edge WAF.
- **Google Cloud Armor.** GCP equivalent.
- **Azure WAF.** Microsoft.
- **Imperva.** Enterprise WAF leader.
- **F5 Advanced WAF.** Hardware + software.
- **Fastly Next-Gen WAF.** Signal Sciences acquisition.
- **Akamai Kona Site Defender.** Enterprise.

### DDoS Protection

- **AWS Shield Standard.** Free baseline.
- **AWS Shield Advanced.** Paid (24/7 DRT team).
- **Cloudflare DDoS Protection.** Free unmetered.
- **Google Cloud Armor.** GCP DDoS.
- **Akamai Prolexic.** Enterprise.
- **Imperva DDoS.** Enterprise.

### Image Hardening

- **Distroless Google.** Minimal base images (no shell).
- **Wolfi Chainguard.** Linux undistro for containers.
- **Scratch base.** Empty base (compile Go static).
- **Alpine Linux.** Minimal Linux (musl libc).
- **Trivy Aqua Security.** Container vulnerability scanner.
- **Grype Anchore.** Vulnerability scanner.
- **Cosign Sigstore.** Container signing.
- **Notary CNCF.** Trust framework.
- **Sigstore.** Software signing ecosystem.
- **SLSA Supply-chain Levels for Software Artifacts.** Build provenance.

### Reserved Compute Commitments

- **AWS Reserved Instances RIs.** 1/3 year EC2 commitments.
- **AWS Savings Plans.** Flexible compute commitments.
- **GCP Committed Use Discounts CUDs.** GCP equivalent.
- **Azure Reserved VM Instances.** Microsoft equivalent.

### Spot / Preemptible

- **AWS Spot Instances.** Up to 90% discount, interruptible.
- **GCP Preemptible VMs / Spot VMs.** GCP equivalent.
- **Azure Spot VMs.** Microsoft equivalent.
- **Karpenter AWS.** Kubernetes autoscaler with spot.

### Rightsizing Tools

- **AWS Compute Optimizer.** AWS native rightsizing.
- **AWS Cost Explorer.** Cost analysis + recommendations.
- **GCP Recommender.** GCP native.
- **Azure Advisor.** Microsoft.
- **Cast.ai.** Kubernetes cost optimization.
- **Spot.io.** Multi-cloud rightsizing (NetApp).
- **Densify.** Multi-cloud rightsizing.

### Cost Tagging Strategy

- **AWS Cost Allocation Tags.** AWS.
- **GCP Labels.** GCP.
- **Azure Tags.** Microsoft.
- **Mandatory tags: Environment, Owner, BoundedContext, Tenant, Feature.**

### FinOps Tools

- **Vantage.** Cloud cost management.
- **CloudHealth Tech VMware.** Multi-cloud FinOps.
- **Cloudability Apptio.** Cost optimization.
- **CloudZero.** Engineering-centric FinOps.
- **Kubecost OS.** Kubernetes cost.
- **OpenCost CNCF.** Open source K8s cost.
- **FinOps Foundation Linux Foundation.** FinOps framework.

### BaaS Backend-as-a-Service

- **Firebase Google.** Firestore + Auth + Functions + Hosting.
- **Supabase.** Open source Firebase alternative (Postgres-based).
- **AWS Amplify.** AWS BaaS.
- **PocketBase.** Self-hosted single-binary.
- **Appwrite.** Open source BaaS.
- **NHost.** Open source Firebase alternative.
- **Convex.** Reactive BaaS.
- **Nakama.** Games BaaS.

### DBaaS Database-as-a-Service

- **Neon.** Serverless Postgres with branching.
- **PlanetScale.** MySQL Vitess sharded.
- **CockroachDB Serverless.** Distributed SQL.
- **Turso.** libSQL edge SQLite.
- **Supabase.** Postgres BaaS.
- **Xata.** Serverless database.
- **Tigris.** S3-compatible global object storage.
- **MongoDB Atlas.** Managed MongoDB.
- **DataStax Astra.** Managed Cassandra.

### Kubernetes Operators

- **CoreOS Operator Pattern.** Brendan Burns original concept.
- **Operator SDK.** Red Hat framework.
- **Kubebuilder.** Kubernetes-native SDK.
- **Helm CNCF.** K8s package manager.
- **Helm Operator Flux.** Helm via GitOps.

### Multi-Tenancy Isolation Models (Cross Lens-22)

- **Silo per tenant.** Dedicated infra (highest isolation, highest cost).
- **Pool shared.** Shared infra with tenant_id in queries (lower isolation, lower cost).
- **Bridge mix.** Critical resources siloed + shared support.
- **Kubernetes Namespaces.** Soft isolation.
- **vCluster Loft Labs.** Virtual K8s clusters.
- **Kiosk Loft.** Multi-tenant K8s.
- **Capsule Clastix.** Multi-tenant K8s framework.
- **Hierarchical Namespaces HNC.** GCP+CNCF.

### Edge-First Architectures

- **Cloudflare full stack edge.** Workers + R2 + D1 + KV + Durable Objects + Queues + Vectorize + AI.
- **Vercel full stack edge.** Edge Functions + KV + Postgres (Neon) + Blob.
- **Netlify full stack edge.** Edge Functions + Blobs + Forms.
- **Fastly Compute@Edge.** WebAssembly edge.

### Serverless Containers

- **AWS Fargate.** Serverless ECS/EKS.
- **GCP Cloud Run.** Knative-based.
- **Azure Container Apps.** Knative-based.
- **Knative CNCF.** Open source serverless on K8s.

### Cloud Native Security

- **Pod Security Standards PSS.** K8s pod-level security.
- **OPA Open Policy Agent CNCF.** Policy as code.
- **Kyverno CNCF.** K8s-native policy engine.
- **Falco CNCF.** Runtime security monitoring.
- **Tetragon CNCF.** eBPF-based observability + security (Isovalent).
- **Cilium CNCF.** eBPF networking + security.
- **Sysdig Secure.** Container security.
- **Aqua Security.** Container security.
- **Snyk Container.** Vulnerability + IaC scanning.

### Carbon-Aware Computing

- **Google Carbon-Aware SDK.** Google emissions API.
- **AWS Carbon Footprint Tool.** AWS emissions reports.
- **Azure Sustainability Calculator.** Microsoft.
- **Cloud Carbon Footprint.** Open source (Thoughtworks).
- **GSF Green Software Foundation.** Linux Foundation initiative.

## Heuristicas de modelagem

### Quando escolher Kubernetes vs PaaS

- **Kubernetes** se: equipe com expertise K8s, polyglot workloads, multi-cloud strategy, > 50 servicos, fine-grained controle de recursos.
- **PaaS containers (ECS Fargate / Cloud Run / Container Apps)** se: equipe pequena, AWS/GCP/Azure-native deliberado, foco em produto vs ops.
- **Serverless functions** se: workloads event-driven, traffic bursty, scale-to-zero importante.
- **Frontend PaaS (Vercel/Netlify)** se: Next.js / SPA / Jamstack, foco em developer experience frontend.

### Quando escolher single-region vs multi-region

- **Single-region** se: < $10M ARR, sem requisitos legais data residency, latency aceitavel para audiencia.
- **Multi-region active-passive** se: DR critico, compliance, mas budget limitado.
- **Multi-region active-active** se: $100M+ ARR, global audience, RTO < 5min critico.

### Quando escolher AWS vs GCP vs Azure vs Cloudflare

- **AWS** padrao seguro: depth de servicos, mindshare, talent pool.
- **GCP** se: data/ML heavy (BigQuery, Vertex AI), Kubernetes-first (GKE).
- **Azure** se: enterprise Windows shop, AD integration, Office365 + ecosystem.
- **Cloudflare** se: edge-first arquitetura, baixo egress critico (R2 zero-egress), low latency global.

### IaC obrigatorio

- **Production sempre via IaC.** Zero-tolerance ClickOps em production.
- **Terraform** baseline (mindshare maior).
- **OpenTofu** se HashiCorp license preocupa.
- **Pulumi** se equipe prefere TypeScript/Python over HCL.

### Secrets sempre via manager

- **Hard-coded secrets em codigo: NUNCA.**
- **AWS Secrets Manager / Azure Key Vault / GCP Secret Manager** baseline.
- **HashiCorp Vault** se multi-cloud OR PKI necessario.

### Cost discipline

- **Tagging mandatory: Environment + Owner + BoundedContext + Tenant.**
- **Reserved capacity** para baseline workloads.
- **Spot/Preemptible** para batch/stateless.
- **FinOps tool** apos $50K/month AWS spend.

## Referencias bibliograficas

### Cloud Native

- **Burns, Brendan. _Designing Distributed Systems_.** O'Reilly 2018. K8s co-creator.
- **CNCF Landscape.** landscape.cncf.io. Catalogo de tecnologias cloud-native.
- **Kubernetes Documentation.** kubernetes.io.

### Infrastructure as Code

- **Morris, Kief. _Infrastructure as Code_.** O'Reilly 2020 (2nd ed).
- **Terraform Documentation.** terraform.io.
- **Pulumi Documentation.** pulumi.com.

### SRE / Reliability

- **Beyer, Betsy et al. _Site Reliability Engineering_.** Google SRE Book. O'Reilly 2016.
- **Beyer et al. _The Site Reliability Workbook_.** O'Reilly 2018.

### FinOps

- **FinOps Foundation.** finops.org. Linux Foundation project.
- **Storment, J.R. + Fuller, Mike. _Cloud FinOps_.** O'Reilly 2023 (2nd ed).

### Zero-Trust

- **NIST SP 800-207 Zero Trust Architecture.** Standard reference.
- **Ward, R. + Beyer, B. BeyondCorp: A New Approach to Enterprise Security.** USENIX 2014. Google paper.

### Multi-Region

- **AWS Multi-Region Application Architecture.** Whitepaper.
- **GCP Disaster Recovery Planning Guide.** Google docs.

## Anti-padroes

### Provider mismatch

- **Single-cloud em compliance multi-region rigida.** Vendor risk.
- **Multi-cloud sem real necessidade.** Operational complexity desnecessaria.

### IaC mismatch

- **ClickOps em production.** Drift + no audit.
- **Sem drift detection.** State eventual divergence.
- **State file no Git sem encryption.** Secrets vazados.
- **Sem state locking.** Race conditions.

### Network mismatch

- **Public subnets para tudo.** Attack surface.
- **Sem segmentation per environment.** Blast radius.

### Multi-region mismatch

- **Multi-region sem data replication.** Failover impossivel.
- **Active-active sem conflict resolution.** Data corruption.

### Edge mismatch

- **Edge functions sem cold start budget.** Latency spikes.
- **Edge state em KV eventual consistency para strong needs.**

### Lock-in mismatch

- **Lock-in deliberado sem exit plan.** Trap.
- **Abstracao prematura.** Lowest-common-denominator pain.

### Security mismatch

- **Secrets hard-coded em Dockerfile/ENV.** Leaked.
- **Sem WAF em Internet-facing.** OWASP attacks.
- **Sem image scanning.** Vulnerable base images.
- **Containers privileged sem necessidade.** Escape risk.

### Cost mismatch

- **Sem tagging strategy.** Cost attribution impossivel.
- **Spot em workloads stateful.** Data loss.
- **Reserved sem usage planning.** Overcommit waste.

### Ephemeral envs mismatch

- **Ephemeral envs com dados de production.** Data leak.
- **Sem cleanup automatico.** Cost explosion.

## Conexoes com outras lentes

- **Lente 22 (Sistemas):** Plataforma instancia a topologia de sistemas. Service mesh + ingress = como sistemas se comunicam.
- **Lente 16 (Riscos):** WAF, DDoS, secrets, IAM = controles de plataforma para riscos de seguranca.
- **Lente 17 (Observabilidade):** Plataforma fornece primitivas (CloudWatch, Stackdriver). Vendor-agnostic via OpenTelemetry.
- **Lente 19 (Custo):** Cost discipline implementada em plataforma (Reserved + Spot + tagging + FinOps tools).
- **Lente 20 (Governanca):** IAM, AWS Organizations SCPs = governance enforcement em plataforma.
- **Lente 25 (Release):** IaC + GitOps + ephemeral envs = release pipeline platform-level.
- **Lente 28 (Privacy):** Data residency, encryption KMS, regional isolation = privacy controls platform.
- **Lente 31 (Surfaces):** Surfaces criam variability em platform (web vs mobile push vs webhooks).

## Historico

| Versao | Data | Mudancas |
|--------|------|----------|
| 1.0.0 | 2026-05-27 | Versao inicial (template generico). |
| 1.1.0 | 2026-05-28 | Materializacao completa (~50kB). 11 secoes Container Orchestration/PaaS/Serverless/VMs/Frontend PaaS, 12 secoes Cloud Providers, 8 secoes IaC + GitOps + Drift Detection, 11 secoes Network + Service Mesh + Zero-Trust, 7 secoes Multi-Region + DNS + CDN + Edge Database, 8 secoes Lock-In + Ephemeral + Org Hierarchy + Secrets/KMS/Cert, 7 secoes Security (WAF/DDoS/Image Hardening), 6 secoes Cost (Reserved/Spot/Rightsizing/Tagging/FinOps/BaaS-DBaaS). Bibliografia Burns/Beyer/Morris/FinOps Foundation/BeyondCorp. |
