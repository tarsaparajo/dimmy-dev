---
type: lens_portal_axis_cross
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

# Portal Axis-Cross — Lente 23: Modelagem de Plataforma e Infraestrutura de Execucao

**Companheiro:** `_core/MODELING_PORTAL/core/lens-23-platform/taxonomy.md`.

## Filosofia

Eixos canonicos em `_core/DECISION_AXES_BY_LENS.md` (secao Lente 23). Arquetipos representam combinacoes coerentes. Decisoes sobre **Container Orchestration + Provedor + IaC + Network + Multi-Region + Edge + Lock-In + Ephemeral + Secrets + Cost** produzem invariantes que esta lente cataloga.

## Eixos de decisao (cross-reference)

| Eixo | Opcoes principais |
|------|-------------------|
| **Categoria de execucao** | containers K8s / containers PaaS / serverless / VMs / PaaS gerenciado / mistura / containers em Kubernetes / em PaaS (ECS, Cloud Run) / serverless functions |
| **Modelo de provedor** | single-cloud / multi-cloud / hybrid / on-premise + cloud / multi-cloud deliberado / hybrid cloud |
| **IaC** | sem / parcial / completo / + drift detection + GitOps / parcial em staging / completo via Terraform/Pulumi/CDK |
| **Topologia de rede** | flat public / public+private / + peering / + service mesh / + zero-trust / public-facing flat / public + private subnets / + VPC peering |
| **Estrategia multi-regiao** | single / ativo-passivo / ativo-ativo / + isolamento por tenant |
| **Postura edge** | nao / CDN apenas / edge functions / edge para compute / edge para parte significativa |
| **Postura lock-in** | deliberado / abstracoes portabilidade / multi-cloud verdadeiro |
| **Sandbox e ambientes efemeros** | dev/staging/prod / + review apps / + per-PR / + per-feature / + branches review apps / + per-feature persistentes |
| **Postura sobre lock-in** | deliberado em troca de produtividade / abstracoes para portabilidade / multi-cloud verdadeiro |

## Eixos novos v1.13.0+

| Eixo | Opcoes |
|------|--------|
| **Container orchestration platform (v1.13.0+)** | nao / Kubernetes self-hosted / EKS AWS / GKE GCP / AKS Azure / OpenShift Red Hat / Rancher SUSE / K3s lightweight / Nomad HashiCorp |
| **PaaS container platform (v1.13.0+)** | nao / AWS ECS Fargate / GCP Cloud Run / Azure Container Apps / Render / Fly.io / Railway / Heroku / Koyeb / Northflank / DigitalOcean App Platform |
| **Serverless functions provider (v1.13.0+)** | nao / AWS Lambda / GCP Cloud Functions / Azure Functions / Cloudflare Workers V8 isolates / Vercel Functions / Netlify Functions / Deno Deploy / Fastly Compute@Edge WebAssembly / Akamai EdgeWorkers / AWS Lambda@Edge |
| **Frontend PaaS (v1.13.0+)** | nao / Vercel Next.js native / Netlify Jamstack / Cloudflare Pages / AWS Amplify Hosting / Azure Static Web Apps / Firebase Hosting / GitHub Pages / GitLab Pages / Render Static Sites / Surge.sh |
| **Cloud provider primary (v1.13.0+)** | nao / AWS largest / Azure 2nd / GCP 3rd / Cloudflare edge-first / DigitalOcean / Vercel frontend / Netlify Jamstack / Fly.io region-distributed / Hetzner European / Oracle Cloud / IBM Cloud / Alibaba Cloud / GCP 3rd 10% / Hetzner European cost-effective |
| **Multi-cloud abstraction tool (v1.13.0+)** | nao / Terraform multi-provider / OpenTofu fork / Pulumi multi-language / Crossplane Kubernetes-native / SST AWS serverless / Terraform multi-provider 1000+ providers / Pulumi multi-language TS+Py+Go+C#+Java |
| **IaC tool (v1.13.0+)** | nao / Terraform HashiCorp HCL / OpenTofu fork / Pulumi real languages TS+Py+Go+C# / AWS CDK / AWS CloudFormation / Azure ARM Templates+Bicep / GCP Deployment Manager / Crossplane K8s-native / AWS CDK Cloud Development Kit / AWS CloudFormation YAML+JSON |
| **Configuration management (v1.13.0+)** | nao / Ansible Red Hat agentless YAML / Chef Progress Ruby / Puppet DSL / SaltStack Python / Puppet Perforce DSL |
| **GitOps controller (v1.13.0+)** | nao / ArgoCD CNCF de facto / Flux CNCF / Jenkins X / Argo Rollouts Progressive Delivery / Flagger Weaveworks / ArgoCD CNCF Kubernetes GitOps de facto / Jenkins X cloud-native CI/CD K8s / Argo Rollouts Progressive Delivery Canary+Blue/Green / Flagger Weaveworks Progressive Delivery |
| **Drift detection (v1.13.0+)** | nao / Driftctl Snyk OS / env0 / Spacelift / Terraform Cloud HashiCorp / Atlantis OS / Spacelift sophisticated / Atlantis OS PR automation |
| **Network architecture (v1.13.0+)** | nao / Public subnets only / Public + Private subnets baseline / + VPC Peering / + Transit Gateway hub-spoke / + PrivateLink+Private Service Connect+Private Link / + Direct Connect+Cloud Interconnect+ExpressRoute |
| **Service mesh (v1.13.0+)** | nao / Istio Google+IBM feature-rich / Linkerd CNCF lightweight Rust / Cilium eBPF / Consul Connect HashiCorp / AWS App Mesh / Envoy CNCF underlying proxy / Cilium eBPF kernel |
| **Ingress controller (v1.13.0+)** | nao / NGINX Ingress de facto / Traefik modern / Envoy Proxy L7 / Contour CNCF Envoy-based / Gloo Edge Solo.io API Gateway / AWS ALB+NLB / GCP Cloud Load Balancing / Azure Load Balancer / Traefik modern reverse proxy |
| **Zero-trust networking (v1.13.0+)** | nao / BeyondCorp Google paper / Cloudflare Access ZTNA / Tailscale WireGuard mesh / Twingate / Zscaler enterprise / Palo Alto Prisma Access / Okta WIC / Zscaler enterprise ZTNA leader |
| **Multi-region detalhada (v1.13.0+)** | single-region / multi-region active-passive DR / Pilot-light / Warm Standby / Hot Standby / Geographic isolation per tenant GDPR data residency |
| **Data replication cross-region (v1.13.0+)** | nao / S3 CRR Cross-Region Replication / DynamoDB Global Tables / Aurora Global Database / Spanner multi-region / CockroachDB Multi-Region / Cosmos DB multi-master / DynamoDB Global Tables multi-master / Spanner multi-region globally consistent / CockroachDB Multi-Region distributed SQL / Cosmos DB multi-master multi-region |
| **DNS provider + failover (v1.13.0+)** | nao / AWS Route53 + health checks / GCP Cloud DNS / Azure DNS / Cloudflare DNS / NS1 IBM / Anycast routing / GSLB F5+Citrix+A10 / AWS Route53 + health checks + failover routing / Cloudflare DNS 1.1.1.1 / NS1 IBM enterprise |
| **CDN provider (v1.13.0+)** | nao / AWS CloudFront / Cloudflare edge-first / Fastly real-time / Akamai original / Bunny CDN cost-effective / KeyCDN / Azure CDN / Google Cloud CDN / jsDelivr OS / Akamai original 1998 enterprise / KeyCDN mid-tier / jsDelivr OS for npm+GitHub |
| **Edge platform (v1.13.0+)** | nao / Cloudflare Workers+R2+D1+KV+Durable Objects+Queues+Vectorize / Vercel Edge Functions+KV+Postgres+Blob / Netlify Edge Functions+Blobs / Fastly Compute@Edge WASM / Netlify full stack Edge Functions+Blobs+Forms |
| **Edge database (v1.13.0+)** | nao / Cloudflare D1 SQLite / R2 S3-compatible no-egress / KV eventually-consistent / Durable Objects strong consistency / Turso libSQL / Fauna / Upstash Redis / PlanetScale edge replicas / Neon Serverless Postgres / Vercel KV+Postgres+Blob / Turso libSQL globally distributed / Fauna multi-region serverless / Upstash Redis serverless edge |
| **Lock-in posture (v1.13.0+)** | deliberado AWS-native+GCP-native+Azure-native deepest / Abstracao wrapper interno / Multi-cloud verdadeiro Crossplane+Pulumi+Terraform / Open standards CNCF+OCI+OpenTelemetry / Abstracao wrapper interno isolando vendor APIs / Open standards CNCF Kubernetes+OCI containers+OpenTelemetry |
| **Ephemeral environment tool (v1.13.0+)** | nao / Vercel Preview Deployments / Netlify Deploy Previews / Render PR Previews / Heroku Review Apps / Garden.io multi-service / Okteto Cloud K8s / Tilt local-first / Devbox Jetify Nix / GitPod / GitHub Codespaces / Coder self-hosted / Daytona OS / GitPod cloud |
| **Org hierarchy (v1.13.0+)** | nao / AWS Organizations OUs+SCPs / AWS Control Tower landing zone / GCP Resource Manager Folders+Projects / GCP Organization Policy Service / Azure Management Groups / Azure Subscriptions+Resource Groups / Cross-account IAM AssumeRole federated / AWS Organizations OUs Organizational Units+SCPs Service Control Policies |
| **Secrets manager (v1.13.0+)** | hard-coded ANTI / AWS Secrets Manager / AWS SSM Parameter Store cheap / GCP Secret Manager / Azure Key Vault / HashiCorp Vault multi-cloud+PKI+transit encryption / Doppler / 1Password Secrets Automation / Infisical OS / Doppler developer-friendly |
| **KMS provider (v1.13.0+)** | nao / AWS KMS / GCP Cloud KMS / Azure Key Vault / HashiCorp Vault Transit / HashiCorp Vault Transit encryption-as-a-Service |
| **Certificate manager (v1.13.0+)** | nao / AWS ACM free for AWS services / Let's Encrypt ACME 90-day / Cloudflare SSL free Universal / cert-manager Kubernetes automated / DigiCert commercial CA / Sectigo commercial CA / AWS ACM Certificate Manager free for AWS services |
| **WAF (v1.13.0+)** | nao / AWS WAF / Cloudflare WAF edge / Google Cloud Armor / Azure WAF / Imperva enterprise leader / F5 Advanced WAF hardware+software / Fastly Next-Gen WAF Signal Sciences / Akamai Kona Site Defender enterprise / AWS WAF managed |
| **DDoS protection (v1.13.0+)** | nao / AWS Shield Standard free / AWS Shield Advanced 24/7 DRT / Cloudflare DDoS unmetered free / Google Cloud Armor / Akamai Prolexic enterprise / Imperva DDoS enterprise |
| **Container base image (v1.13.0+)** | nao / Distroless Google minimal / Wolfi Chainguard Linux undistro / Scratch base empty Go static / Alpine Linux musl libc |
| **Container vulnerability scanner (v1.13.0+)** | nao / Trivy Aqua Security OS / Grype Anchore / Snyk Container commercial / Sysdig Secure / Aqua Security commercial |
| **Container signing (v1.13.0+)** | nao / Cosign Sigstore signing / Notary CNCF trust framework / Sigstore software signing ecosystem / SLSA Supply-chain Levels for Software Artifacts build provenance |
| **Reserved compute commitment (v1.13.0+)** | nao / AWS Reserved Instances 1y+3y / AWS Savings Plans flexible / GCP Committed Use Discounts CUDs / Azure Reserved VM Instances / AWS Reserved Instances RIs 1y+3y EC2 commitments |
| **Spot adoption (v1.13.0+)** | nao / AWS Spot Instances 90% discount / GCP Preemptible+Spot VMs / Azure Spot VMs / Karpenter K8s autoscaler spot / AWS Spot Instances up to 90% discount interruptible / Karpenter AWS Kubernetes autoscaler with spot |
| **Rightsizing tool (v1.13.0+)** | nao / AWS Compute Optimizer native / AWS Cost Explorer / GCP Recommender / Azure Advisor / Cast.ai K8s optimization / Spot.io NetApp multi-cloud / Densify multi-cloud / Cast.ai Kubernetes cost optimization |
| **Cost tagging strategy (v1.13.0+)** | nao / AWS Cost Allocation Tags / GCP Labels / Azure Tags / Mandatory Environment+Owner+BoundedContext+Tenant+Feature |
| **FinOps tool (v1.13.0+)** | nao / Vantage cloud cost mgmt / CloudHealth VMware multi-cloud / Cloudability Apptio / CloudZero engineering-centric / Kubecost OS K8s / OpenCost CNCF OS / FinOps Foundation Linux Foundation framework / Kubecost OS Kubernetes / OpenCost CNCF open source K8s cost |
| **BaaS Backend-as-a-Service (v1.13.0+)** | nao / Firebase Google Firestore+Auth+Functions+Hosting / Supabase Postgres-based OS Firebase alternative / AWS Amplify / PocketBase self-hosted single-binary / Appwrite OS / NHost OS Firebase alternative / Convex reactive / Nakama games |
| **DBaaS (v1.13.0+)** | nao / Neon Serverless Postgres branching / PlanetScale MySQL Vitess / CockroachDB Serverless / Turso libSQL edge / Supabase Postgres / Xata serverless / Tigris S3-compatible / MongoDB Atlas / DataStax Astra Cassandra / CockroachDB Serverless distributed SQL |
| **Kubernetes operators (v1.13.0+)** | nao / CoreOS Operator Pattern Burns / Operator SDK Red Hat / Kubebuilder K8s-native SDK / Helm CNCF package manager / Helm Operator Flux GitOps |
| **Cloud-native security stack (v1.13.0+)** | nao / Pod Security Standards PSS / OPA Open Policy Agent CNCF policy-as-code / Kyverno CNCF K8s-native policy / Falco CNCF runtime security / Tetragon CNCF eBPF Isovalent / Cilium CNCF eBPF network+security / Pod Security Standards PSS K8s pod-level / Sysdig Secure / Aqua Security / Snyk Container |
| **Multi-tenancy isolation (cross lens-22) (v1.13.0+)** | nao / Silo per tenant dedicated highest isolation / Pool shared with tenant_id lower cost / Bridge mix critical siloed+shared support / K8s Namespaces soft isolation / vCluster Loft Labs virtual K8s clusters / Kiosk Loft / Capsule Clastix / Hierarchical Namespaces HNC / Kiosk Loft multi-tenant K8s / Capsule Clastix multi-tenant framework |
| **Edge-first architecture (v1.13.0+)** | nao / Cloudflare full stack Workers+R2+D1+KV+Durable Objects+Queues+Vectorize+AI / Vercel full stack Edge Functions+KV+Postgres+Blob / Netlify full stack Edge Functions+Blobs+Forms / Fastly Compute@Edge WASM |
| **Serverless containers (v1.13.0+)** | nao / AWS Fargate ECS+EKS / GCP Cloud Run Knative / Azure Container Apps Knative / Knative CNCF OS K8s / AWS Fargate serverless ECS+EKS / Knative CNCF open source serverless on K8s |
| **Carbon-aware computing (v1.13.0+)** | nao / Google Carbon-Aware SDK emissions API / AWS Carbon Footprint Tool emissions reports / Azure Sustainability Calculator / Cloud Carbon Footprint Thoughtworks OS / GSF Green Software Foundation Linux Foundation |
| **Multi-region strategy detalhada (v1.13.0+)** | single-region / multi-region active-passive DR / multi-region active-active concurrent / Pilot-light minimal DR / Warm Standby smaller copy / Hot Standby full DR copy / Geographic isolation per tenant GDPR data residency |
| **RPO/RTO documented (v1.13.0+)** | nao / opt-in / sistemic mandatory em multi-region |
| **Cost observability maturity (cross lens-19) (v1.13.0+)** | nao / showback informal / chargeback / + unit economics tracking + anomaly detection sistemic |
| **GitOps maturity (v1.13.0+)** | Manual sync / Auto sync / + Drift detection / + Progressive Delivery Flagger+Argo Rollouts |

**Atualizacao (v1.35.0+):** este axis-cross e a FONTE da verdade dos eixos; o DAG (`_core/DECISION_AXES_BY_LENS.md`) e DERIVADO dele via `/derive-dag` (nunca editado a mao). Editar um eixo/opcao/nota AQUI e rodar `/derive-dag rebuild`. Ver `_core/DAG_DERIVATION_CONTRACT.md` + `_core/PROTOCOLO_SINCRONIA_BIDIRECIONAL_PORTAL_DAG.md` (protocolo de derivacao).

## Arquetipos canonicos

### Arquetipo A — Vercel/Netlify Frontend-First Serverless

**Combinacao:**
- Categoria de execucao: PaaS gerenciado (frontend) + serverless functions
- Provedor: Vercel OR Netlify (frontend PaaS-native)
- IaC: Terraform para infra suporte (Postgres + KV)
- Topologia rede: gerenciada por PaaS
- Multi-regiao: automatico via PaaS
- Edge: Vercel Edge Functions OR Netlify Edge Functions
- Lock-in: deliberado em Vercel/Netlify
- Ephemeral: Vercel Preview Deployments / Netlify Deploy Previews
- Container orchestration: nao
- Serverless functions provider: Vercel Functions OR Netlify Functions
- Frontend PaaS: Vercel Next.js native OR Netlify Jamstack
- Cloud provider primary: Vercel + Cloudflare DNS+CDN
- IaC tool: Terraform
- Network architecture: managed
- Secrets manager: Vercel Environment Variables
- WAF: Cloudflare WAF (front)
- DDoS: Cloudflare unmetered
- Container base image: nao
- Reserved compute: nao (PaaS billing)
- Cost tagging: simplistico
- FinOps tool: Vercel built-in cost dashboard

**Quando aplica:**
- Next.js apps (Vercel native)
- Jamstack sites (Netlify)
- Marketing sites + e-commerce frontend
- B2B SaaS frontend SPA

**Tradeoffs:**
- Developer experience maxima.
- Vendor lock-in deep.
- Cost imprevisivel em scale.

---

### Arquetipo B — AWS-Native Containers ECS+Fargate

**Combinacao:**
- Categoria de execucao: containers PaaS (ECS Fargate)
- Provedor: AWS deep
- IaC: Terraform OR AWS CDK + GitOps via CodePipeline
- Topologia rede: VPC + public/private subnets + ALB
- Multi-regiao: active-passive baseline
- Edge: CloudFront + Lambda@Edge
- Lock-in: deliberado AWS-native
- Ephemeral: AWS Copilot per-PR + Pulumi/CDK ephemeral stacks
- Container orchestration: ECS Fargate (serverless containers)
- PaaS container platform: AWS ECS Fargate
- Cloud provider primary: AWS
- Multi-cloud abstraction: nao (deliberadamente AWS-native)
- IaC tool: Terraform OR AWS CDK
- GitOps controller: ArgoCD se EKS migration futuro
- Network architecture: Public + Private subnets baseline
- DNS: AWS Route53
- CDN: AWS CloudFront
- Lock-in: deliberado
- Secrets manager: AWS Secrets Manager + SSM Parameter Store
- KMS: AWS KMS
- Certificate manager: AWS ACM
- WAF: AWS WAF
- DDoS: AWS Shield Standard (free baseline) + Advanced em internet-facing critical
- Container base image: Distroless OR Wolfi Chainguard
- Container vulnerability scanner: Trivy OS
- Container signing: Cosign Sigstore
- Reserved compute: AWS Reserved Instances + Savings Plans
- Spot adoption: AWS Spot em stateless batch
- Rightsizing tool: AWS Compute Optimizer
- Cost tagging strategy: Mandatory Environment+Owner+BoundedContext
- FinOps tool: AWS Cost Explorer + Vantage em scale

**Quando aplica:**
- B2B SaaS AWS-shop
- Equipes com AWS expertise
- Pipeline AWS CodePipeline OR GitHub Actions+AWS integrado

**Tradeoffs:**
- AWS depth aproveitada.
- Lock-in AWS-deep (sair custa caro).
- Bedrock multi-region OK mas complexo.

---

### Arquetipo C — Kubernetes Multi-Cloud Production (EKS+GKE+AKS+ArgoCD)

**Combinacao:**
- Categoria de execucao: containers Kubernetes
- Provedor: multi-cloud verdadeiro (EKS + GKE + AKS)
- IaC: Terraform modular + ArgoCD GitOps + drift detection sistemic
- Topologia rede: Cilium eBPF + zero-trust + service mesh Istio OR Linkerd
- Multi-regiao: active-active por cloud
- Edge: CloudFront + Cloudflare hybrid
- Lock-in: open standards CNCF
- Ephemeral: Garden.io OR Okteto Cloud + per-PR namespaces
- Container orchestration: Kubernetes self-hosted OR EKS+GKE+AKS managed
- PaaS container: nao (Kubernetes direct)
- Cloud provider primary: AWS + GCP + Azure (multi-cloud)
- Multi-cloud abstraction tool: Crossplane Kubernetes-native OR Pulumi multi-language
- IaC tool: Terraform multi-provider + Crossplane K8s-native
- GitOps controller: ArgoCD CNCF de facto
- Drift detection: Spacelift + ArgoCD reconciliation
- Network architecture: + service mesh + zero-trust networking
- Service mesh: Istio feature-rich OR Linkerd lightweight Rust
- Ingress controller: NGINX Ingress + Envoy
- Zero-trust networking: Tailscale WireGuard mesh + Cloudflare Access ZTNA
- Multi-region detalhada: multi-region active-active per cloud
- Data replication cross-region: CockroachDB Multi-Region + Cassandra DataStax Astra
- Lock-in posture: open standards CNCF+OCI+OpenTelemetry
- Ephemeral environment tool: Garden.io OR Okteto Cloud + per-PR K8s namespaces
- Org hierarchy: AWS Organizations OUs + GCP Folders + Azure Management Groups
- Secrets manager: HashiCorp Vault multi-cloud + PKI
- KMS: HashiCorp Vault Transit encryption-as-a-service
- Certificate manager: cert-manager Kubernetes automated
- WAF: Cloudflare WAF edge (front of clouds)
- Container base image: Distroless OR Wolfi Chainguard
- Container vulnerability scanner: Trivy + Sysdig Secure + Falco runtime
- Container signing: Cosign + Sigstore + SLSA Level 3+
- Cloud-native security stack: OPA + Kyverno + Falco + Tetragon eBPF + Cilium eBPF
- Multi-tenancy isolation: vCluster Loft Labs + Capsule Clastix
- Reserved compute: opt-in per cloud
- Spot adoption: Karpenter K8s autoscaler spot AWS + GCP Spot + Azure Spot
- Rightsizing tool: Cast.ai K8s optimization + Spot.io multi-cloud
- Cost tagging strategy: Mandatory Environment+Owner+BoundedContext+Tenant+Feature
- FinOps tool: Kubecost OS K8s + Vantage multi-cloud

**Quando aplica:**
- Multi-cloud strategy genuina (compliance / vendor risk)
- $50M+ ARR
- Polyglot workloads + diverse runtimes
- > 50 microservices

**Tradeoffs:**
- Portabilidade maxima.
- Operational complexity altissima.
- Talent pool restrito (K8s seniors).

---

### Arquetipo D — Cloudflare Edge-First (Workers+R2+D1+KV)

**Combinacao:**
- Categoria de execucao: serverless edge (Cloudflare Workers V8 isolates)
- Provedor: Cloudflare full-stack
- IaC: Terraform + Wrangler CLI
- Topologia rede: edge automatic (200+ POPs)
- Multi-regiao: automatic via edge
- Edge: entire stack
- Lock-in: deliberado Cloudflare
- Ephemeral: Cloudflare Pages Preview Deployments
- Container orchestration: nao
- Serverless functions provider: Cloudflare Workers V8 isolates low cold start
- Frontend PaaS: Cloudflare Pages
- Cloud provider primary: Cloudflare edge-first 200+ POPs
- IaC tool: Terraform + Wrangler CLI
- Network architecture: edge automatic (gerenciada)
- DNS: Cloudflare DNS (1.1.1.1)
- CDN: Cloudflare integrated
- Edge platform: Cloudflare Workers+R2+D1+KV+Durable Objects+Queues+Vectorize+AI
- Edge database: Cloudflare D1 SQLite + R2 S3-compatible no-egress + KV eventually-consistent + Durable Objects strong consistency
- Lock-in posture: deliberado Cloudflare (edge depth)
- Ephemeral: Cloudflare Pages Preview Deployments automaticas
- Secrets manager: Cloudflare Workers Secrets + Wrangler
- Certificate manager: Cloudflare SSL free Universal
- WAF: Cloudflare WAF edge
- DDoS: Cloudflare DDoS unmetered free
- Reserved compute: nao (edge billing per request)
- Cost tagging: Cloudflare Analytics
- FinOps tool: Cloudflare cost dashboard built-in
- Carbon-aware: Cloudflare carbon neutral

**Quando aplica:**
- Edge-first arquitetura proposital
- Low egress critico (R2 zero-egress)
- Globally distributed audience
- Low latency global mandatory

**Tradeoffs:**
- Latency global otima.
- Cost previsivel + baixo.
- Stack proprio Cloudflare (lock-in deep).
- Limitacao: CPU+memoria por Worker (50ms CPU baseline).

---

### Arquetipo E — Hybrid On-Premise + Cloud Burst

**Combinacao:**
- Categoria de execucao: containers Kubernetes on-premise + AWS Outposts OR Azure Arc OR Google Anthos
- Provedor: hybrid cloud
- IaC: Terraform + provider modules
- Topologia rede: Direct Connect AWS / ExpressRoute Azure / Cloud Interconnect GCP
- Multi-regiao: + on-premise DR sites
- Edge: opcional (CDN para static)
- Lock-in: abstracoes para portabilidade
- Ephemeral: K8s namespaces per-PR (on-premise + cloud)
- Container orchestration: Kubernetes self-hosted OpenShift OR Rancher + EKS Outposts
- Cloud provider primary: AWS + on-premise OR Azure + on-premise OR GCP + on-premise
- IaC tool: Terraform + provider modules (Vsphere + AWS + Azure)
- Network architecture: + Direct Connect+Cloud Interconnect+ExpressRoute dedicated
- Multi-region detalhada: + on-premise DR sites
- Lock-in posture: abstracao wrapper interno isolando vendor APIs
- Org hierarchy: AWS Organizations + on-premise AD federated
- Secrets manager: HashiCorp Vault on-premise + cloud
- Certificate manager: cert-manager + internal CA on-premise
- Multi-tenancy isolation: Silo per tenant on-premise + Pool shared cloud burst
- Carbon-aware: on-premise renewable + cloud regional optimization

**Quando aplica:**
- Compliance data residency mandatory (financial / healthcare / gov)
- Sensitive data on-premise + burst cloud para non-sensitive
- Existing on-premise infra heavy (capex)

**Tradeoffs:**
- Compliance maintained.
- Operational complexity hybrid.
- Latency on-premise to cloud non-trivial (Direct Connect mitigates).

---

### Arquetipo F — Multi-Region Active-Active Global SaaS

**Combinacao:**
- Categoria de execucao: Kubernetes multi-region (EKS multi-region OR GKE Anthos)
- Provedor: single-cloud (AWS recommended) OR multi-cloud
- IaC: Terraform modular + ArgoCD multi-cluster
- Topologia rede: + service mesh Istio multi-cluster
- Multi-regiao: active-active 3+ regions
- Edge: CloudFront + Lambda@Edge
- Lock-in: deliberado em troca de produtividade
- Ephemeral: per-region preview environments
- Container orchestration: Kubernetes multi-region
- PaaS container platform: opt-in AWS Fargate per-region
- Cloud provider primary: AWS primario
- IaC tool: Terraform modular + Crossplane
- GitOps controller: ArgoCD CNCF multi-cluster
- Network architecture: + Transit Gateway hub-spoke + PrivateLink
- Service mesh: Istio multi-cluster
- DNS: AWS Route53 latency-based + health checks failover
- CDN: CloudFront + Lambda@Edge
- Multi-region detalhada: multi-region active-active 3+ regions
- Data replication cross-region: Aurora Global Database + DynamoDB Global Tables + Spanner multi-region
- DNS provider + failover: AWS Route53 + health checks + failover routing
- Org hierarchy: AWS Organizations OUs + Control Tower landing zone
- Secrets manager: AWS Secrets Manager (per-region replication)
- Certificate manager: AWS ACM (per-region certs)
- WAF: AWS WAF per-region + Cloudflare WAF edge
- DDoS: AWS Shield Advanced 24/7 DRT (critical SaaS)
- Container base image: Distroless OR Wolfi Chainguard
- Container vulnerability scanner: Trivy + Snyk Container commercial
- Container signing: Cosign + SLSA Level 3+
- Cloud-native security stack: OPA + Kyverno + Falco + Tetragon
- Multi-tenancy isolation: Pool shared + per-region tenant routing
- Reserved compute: Savings Plans heavy + Reserved Instances baseline
- Spot adoption: Karpenter K8s spot 30-40% stateless workloads
- Rightsizing tool: Cast.ai K8s + AWS Compute Optimizer
- Cost tagging strategy: Environment+Owner+BoundedContext+Tenant+Feature+Region
- FinOps tool: Kubecost K8s + Vantage multi-cloud + CloudHealth VMware

**Quando aplica:**
- $100M+ ARR global SaaS
- Global audience (US+EU+APAC)
- RTO < 5min critico (mission-critical)
- Compliance multi-jurisdictional

**Tradeoffs:**
- Resilience maxima.
- Cost altissimo (3x infra baseline).
- Operational complexity extrema.

---

### Arquetipo G — Cost-Optimized Spot+Reserved Mix

**Combinacao:**
- Categoria de execucao: Kubernetes + Karpenter spot-heavy
- Provedor: single-cloud (AWS) com Spot agressivo
- IaC: Terraform + ArgoCD
- Multi-regiao: single-region OR active-passive (cost-conscious)
- Spot: 70-80% workloads stateless
- Reserved/Savings Plans: 20-30% baseline
- Container orchestration: Kubernetes + Karpenter K8s autoscaler spot
- PaaS container: nao
- Cloud provider primary: AWS
- IaC tool: Terraform
- GitOps controller: ArgoCD
- Multi-region detalhada: single-region OR active-passive
- Reserved compute: AWS Reserved Instances + Savings Plans baseline 20-30%
- Spot adoption: AWS Spot Instances 70-80% stateless batch + Karpenter
- Rightsizing tool: Cast.ai K8s + AWS Compute Optimizer + Spot.io
- Cost tagging strategy: Mandatory Environment+Owner+Feature+Tenant
- FinOps tool: Kubecost K8s OS + Vantage cost mgmt
- Cost observability: unit economics tracking sistemic + anomaly detection

**Quando aplica:**
- Startup pre-Series B (cost critical)
- Batch workloads heavy (ETL, ML training)
- Stateless services dominant
- Engineering quer ownership cost

**Tradeoffs:**
- Cost 50-70% redux vs on-demand.
- Spot interruption handling required.
- Stateless apenas (stateful em Reserved).

---

## Anti-padroes cruzados

### Provider mismatch

- **Single-cloud em compliance multi-region rigida.** Vendor risk.
- **Multi-cloud sem real necessidade.** Operational complexity desnecessaria.
- **Frontend PaaS sem exit plan.** Vendor lock-in trap.

### IaC mismatch

- **ClickOps em production.** Drift + no audit.
- **Sem drift detection.** State eventual divergence.
- **State file no Git sem encryption.** Secrets vazados.
- **Sem state locking.** Race conditions destrutivas.

### Network mismatch

- **Public subnets para tudo.** Attack surface.
- **Sem segmentation per environment.** Blast radius.
- **Sem VPC Peering em multi-account.** Cross-account complexity.

### Multi-region mismatch

- **Multi-region sem data replication.** Failover impossivel.
- **Active-active sem conflict resolution.** Data corruption.
- **Sem RPO/RTO documentados.** Compliance fail.

### Edge mismatch

- **Edge functions sem cold start budget.** Latency spikes.
- **Edge state em KV eventual consistency para strong needs.**
- **Edge sem fallback regional.** Single-edge-POP failure = global outage.

### Lock-in mismatch

- **Lock-in deliberado sem exit plan documentado.** Trap.
- **Abstracao prematura.** Lowest-common-denominator pain.

### Security mismatch

- **Secrets hard-coded em Dockerfile/ENV.** Leaked em CI logs.
- **Sem WAF em Internet-facing.** OWASP attacks.
- **Sem image scanning.** Vulnerable base images.
- **Containers privileged sem necessidade.** Escape risk.
- **Sem container signing em supply chain critical.** Supply chain attack.

### Cost mismatch

- **Sem tagging strategy.** Cost attribution impossivel.
- **Spot em workloads stateful.** Data loss.
- **Reserved sem usage planning.** Overcommit waste.
- **Sem FinOps tool em $50K+/month spend.** Cost runaway.

### Ephemeral envs mismatch

- **Ephemeral envs com dados de production.** Data leak.
- **Sem cleanup automatico.** Cost explosion.
- **Ephemeral envs sem TTL.** Resource exhaustion.

### K8s mismatch

- **Kubernetes sem expertise interna.** Outage risk.
- **K8s sem service mesh em microservices > 20.** Observability black hole.
- **K8s sem network policies.** Lateral movement risk.

---

## Heuristicas de calibracao

### Provider

- **AWS padrao seguro.**
- **Cloudflare edge-first cost-effective.**
- **Multi-cloud only if real need.**

### IaC

- **Terraform baseline.**
- **GitOps via ArgoCD em K8s.**

### Multi-region

- **Single-region default startup.**
- **Active-passive em compliance critical.**
- **Active-active em $100M+ ARR.**

### Lock-in

- **Lock-in deliberado com exit plan.**

### Security

- **Secrets manager sempre.**
- **WAF em internet-facing.**
- **Image scanning sistemic.**

### Cost

- **Tagging mandatory.**
- **Reserved + Spot mix em K8s.**
- **FinOps tool em $50K+/month.**

### K8s

- **PaaS containers primeiro (ECS Fargate / Cloud Run / Container Apps).**
- **K8s apenas se polyglot OR multi-cloud OR > 50 servicos.**

### Edge

- **CDN baseline.**
- **Edge Functions para low-latency-mandatory.**

---

## Regras de combinacao invalida (R1-R25)

### R1 — ClickOps em production
- **Padrao:** `iac == "nao" AND environment == "production"`
- **Acao:** PAUSAR. Drift + no audit trail.

### R2 — Sem drift detection em IaC production
- **Padrao:** `iac == "completo" AND drift_detection == "nao" AND production == true`
- **Acao:** AVISAR. State eventual divergence.

### R3 — Secrets hard-coded em codigo
- **Padrao:** `secrets_strategy == "hardcoded"`
- **Acao:** PAUSAR. Leaked em CI logs + audit fail.

### R4 — Sem WAF em internet-facing production
- **Padrao:** `internet_facing == true AND waf == "nao"`
- **Acao:** PAUSAR. OWASP attacks.

### R5 — Sem image scanning em containers production
- **Padrao:** `containers_production == true AND image_scanning == "nao"`
- **Acao:** PAUSAR. Vulnerable base images.

### R6 — Containers privileged sem necessidade
- **Padrao:** `containers_privileged == true AND need_kernel_access == false`
- **Acao:** AVISAR. Escape risk.

### R7 — Multi-region sem data replication
- **Padrao:** `multi_region == "active_passive" OR "active_active" AND data_replication == "nao"`
- **Acao:** PAUSAR. Failover impossivel.

### R8 — Active-active sem conflict resolution
- **Padrao:** `multi_region == "active_active" AND conflict_resolution == "nao"`
- **Acao:** PAUSAR. Data corruption.

### R9 — Sem RPO/RTO documentados em multi-region
- **Padrao:** `multi_region != "single" AND rpo_rto_documented == false`
- **Acao:** AVISAR. Compliance fail.

### R10 — Spot em workloads stateful
- **Padrao:** `spot_adoption == true AND workload_stateful == true`
- **Acao:** PAUSAR. Data loss em interruption.

### R11 — Reserved sem usage planning
- **Padrao:** `reserved_compute == "Reserved Instances" AND usage_planning == "nao"`
- **Acao:** AVISAR. Overcommit waste.

### R12 — Sem tagging strategy em FinOps maturity
- **Padrao:** `finops_required == true AND tagging_strategy == "nao"`
- **Acao:** PAUSAR. Cost attribution impossivel.

### R13 — Sem FinOps tool em high spend
- **Padrao:** `monthly_spend > 50000 USD AND finops_tool == "nao"`
- **Acao:** AVISAR. Cost runaway.

### R14 — Frontend PaaS sem exit plan
- **Padrao:** `frontend_paas == "Vercel" OR "Netlify" AND scale_critical == true AND exit_plan == "nao"`
- **Acao:** AVISAR. Vendor lock-in trap.

### R15 — Lock-in deliberado sem exit plan documentado
- **Padrao:** `lock_in == "deliberado" AND exit_plan_documented == false`
- **Acao:** AVISAR. Trap.

### R16 — Abstracao multi-cloud prematura
- **Padrao:** `multi_cloud_abstraction == true AND multi_cloud_real_need == false`
- **Acao:** AVISAR. LCD pain.

### R17 — K8s sem expertise interna
- **Padrao:** `kubernetes == true AND k8s_expertise_internal == false`
- **Acao:** PAUSAR. Outage risk.

### R18 — K8s sem service mesh em microservices > 20
- **Padrao:** `kubernetes == true AND microservices_count > 20 AND service_mesh == "nao"`
- **Acao:** AVISAR. Observability black hole.

### R19 — K8s sem network policies
- **Padrao:** `kubernetes == true AND network_policies == "nao"`
- **Acao:** AVISAR. Lateral movement risk.

### R20 — Ephemeral envs com dados de production
- **Padrao:** `ephemeral_envs == true AND production_data_copied == true`
- **Acao:** PAUSAR. Data leak.

### R21 — Ephemeral envs sem TTL
- **Padrao:** `ephemeral_envs == true AND ttl_policy == "nao"`
- **Acao:** AVISAR. Resource exhaustion + cost explosion.

### R22 — Public subnets para todos os recursos
- **Padrao:** `network_architecture == "flat_public" AND production == true`
- **Acao:** PAUSAR. Attack surface.

### R23 — Sem container signing em supply chain critical
- **Padrao:** `supply_chain_critical == true AND container_signing == "nao"`
- **Acao:** AVISAR. Supply chain attack risk.

### R24 — Edge functions sem cold start budget
- **Padrao:** `edge_functions == true AND cold_start_budget == "nao"`
- **Acao:** AVISAR. Latency spikes.

### R25 — Sem cleanup automatico em ephemeral envs
- **Padrao:** `ephemeral_envs == true AND cleanup_automation == "nao"`
- **Acao:** PAUSAR. Cost explosion.

---

## Referencias cruzadas

- **Taxonomy:** `_core/MODELING_PORTAL/core/lens-23-platform/taxonomy.md`
- **Eixos canonicos:** `_core/DECISION_AXES_BY_LENS.md` (secao Lente 23)
- **Refinamentos por plataforma (v1.14+):** `_core/MODELING_PORTAL/platforms/{plataforma}/lens-23/`
- **Agente da lente:** `agents/modeling/wave-7/lens-23-platform.md`

## Historico

| Versao | Data | Mudancas |
|--------|------|----------|
| 1.0.0 | 2026-05-27 | Versao inicial (template generico). |
| 1.1.0 | 2026-05-28 | Materializacao completa (axis-cross ~25kB). Termos taxonomicos canonicos em ingles. 7 arquetipos (A=Vercel/Netlify Frontend-First Serverless, B=AWS-Native Containers ECS+Fargate, C=Kubernetes Multi-Cloud Production EKS+GKE+AKS+ArgoCD, D=Cloudflare Edge-First Workers+R2+D1+KV, E=Hybrid On-Premise + Cloud Burst, F=Multi-Region Active-Active Global SaaS, G=Cost-Optimized Spot+Reserved Mix). 10 categorias anti-padroes cruzados. 8 categorias heuristicas. 25 regras invalidas R1-R25. |
