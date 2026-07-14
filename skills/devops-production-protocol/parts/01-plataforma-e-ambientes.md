---
parent: skills/devops-production-protocol/SKILL.md
split_axis: parts
discriminator: 01-plataforma-e-ambientes
must_read_together_with:
  - skills/devops-production-protocol/SKILL.md
  - skills/devops-production-protocol/parts/02-iac-e-provisionamento.md
  - skills/devops-production-protocol/parts/03-pipelines-ci.md
  - skills/devops-production-protocol/parts/04-cd-gitops-e-release.md
  - skills/devops-production-protocol/parts/05-operacao-continua-dx-e-custo.md
reading_contract: fragment_of_cohesive_set
---

> **FRAGMENTO do conjunto coeso `cs-devops-production-protocol`.** Este e o Parte 01 de 5. Para consumir o protocolo completo, ler o indice `skills/devops-production-protocol/SKILL.md` + as 5 partes. Leitura parcial = `partial_substrate_read`.

# Parte 01 — Plataforma e Ambientes

Instancia os dominios **(1) Environment Topology & Promotion** e **(7) Runtime Platform & Scaling**.

## 1. Arquetipos de plataforma (o pre-gate D1 aterrissa aqui)

A primeira decisao de entrega e onde e como as cargas executam. Cada arquetipo condiciona todos os outros dominios (o que o pipeline entrega, como o IaC descreve, como o scaling acontece).

### 1.1 Cloud primitives (AWS / GCP / Azure + IaC completo)
O projeto usa servicos gerenciados da nuvem (compute, banco, fila, storage) provisionados via IaC. **Quando escolher:** controle fino sobre infra, requisitos de compliance/residencia, custo em escala, workloads heterogeneos. **Trade-off:** maxima flexibilidade e controle, ao custo de operar a infra (o time possui o dia-2). **Instancia:** IaC completo (parte 02), pipeline que federa via OIDC (parte 03), observabilidade e custo proprios (parte 05).

### 1.2 PaaS gerenciado (Vercel / Railway / Fly / Supabase / Render)
A plataforma opera a infra; o projeto entrega codigo/config. **Quando escolher:** time pequeno/solo, produto web/frontend-heavy, velocidade de entrega > controle de infra, unit-economics que toleram o premium do PaaS. **Trade-off:** minima superficie operacional, ao custo de menos controle e possivel lock-in. **Instancia:** IaC vira config-as-code da plataforma (parte 02 §4), pipeline mais fino (a plataforma faz build/deploy), operacao minima (parte 05, postura D5 solo/dev-operado casa aqui).

### 1.3 Hibrido (PaaS + cloud primitives)
Frontend/db em PaaS (ex.: Vercel + Supabase) + workers/jobs em cloud primitives (ex.: fila + compute gerenciado). **Quando escolher:** o produto tem uma superficie web simples (PaaS entrega bem) mas cargas assincronas/pesadas que o PaaS nao serve bem. **Trade-off:** melhor de cada mundo, ao custo de duas fronteiras operacionais. **Instancia:** IaC parcial (so os primitives), dois caminhos de deploy, observabilidade que atravessa as duas fronteiras.

### 1.4 Container platform (Kubernetes / ECS / Fargate)
Orquestrador de containers como substrato. **Quando escolher:** multiplos servicos, necessidade de orquestracao fina, portabilidade entre nuvens, time com maturidade operacional (postura D5 time dedicado). **Trade-off:** maxima portabilidade e densidade, ao custo da complexidade operacional do orquestrador. **Cuidado canonico:** nao escolher K8s "porque todo mundo usa" — o arquetipo deve ser dirigido por carga real e unit-economics, nao por moda (anti-padrao do dominio 7).

> **Regra de resolucao de literal:** o arquetipo e escolhido no pre-gate D1 (nao-vinculante) e congelado no Stack Gate. O `impl-devops` resolve os nomes concretos (qual servico de compute, qual regiao) via Context7 + AWS MCPs quando a stack e AWS.

## 2. Topologia de ambientes

- **Ambientes nomeados com proposito.** No minimo dev + prod; recomendado dev + staging + prod. Cada ambiente tem dono, proposito e dados proprios.
- **Environment parity.** Ambientes diferem apenas em **escala** (tamanho de instancia, replicas) e **dados** (sinteticos vs reais), nunca em **forma** (mesma topologia, mesma config-shape, mesmo artefato). Divergencia de forma e drift — a causa raiz de "funciona em staging, quebra em prod".
- **Isolamento.** Ambientes isolados em contas/projetos/namespaces separados (blast-radius: um erro em staging nunca toca prod). Em cloud primitives, contas separadas por ambiente e o default canonico.

## 3. Promotion path

- **Caminho unico e auditavel.** A mudanca sobe dev -> staging -> prod por UM caminho (o pipeline), nunca por atalho manual. Promotion manual sem trilha e anti-padrao.
- **Promocao do artefato, nao do codigo.** O que promove entre ambientes e o **mesmo artefato imutavel** (build-once, parte 03), reconfigurado por ambiente — nunca um rebuild.
- **Gate de promocao.** Subir para prod pode exigir approval humano (postura D3 continuous delivery) ou ser automatico apos gates verdes (D3 continuous deployment). O gate e explicito, nunca implicito.

## 4. Ephemeral / preview environments

- **Quando aplica:** postura D2 com preview por PR. Cada PR ganha um ambiente efemero isolado para validacao da mudanca antes do merge.
- **Ciclo de vida:** criado no abrir do PR, destruido no fechar/merge. **Cleanup automatico e obrigatorio** — preview orfao vira custo silencioso (cruza dominio 12).
- **Data seeding:** ambientes efemeros/nao-prod recebem dados sinteticos ou fixtures, **nunca PII de prod sem anonimizacao** (cruza dominio 11 e privacy).

## 5. Scaling e capacidade (dominio 7)

- **Placement de workloads:** frontend no edge/CDN, workers em compute assincrono, jobs agendados em scheduler, agentes onde o loop cognitivo roda. Cada componente no substrato certo.
- **Scaling posture:** horizontal por metrica (CPU/fila/latencia) como default; scale-to-zero para cargas intermitentes (economia); vertical so quando o workload nao paraleliza.
- **Capacity + protecao:** headroom definido, limites de scale (teto que impede Denial-of-Wallet acidental — cruza dominio 12 e security abuse/DoS), protecao contra thundering herd (cruza system-planes borda, part 04 do protocolo irmao).
- **Disponibilidade:** single-region ate o SLO exigir HA; multi-regiao com failover quando o SLO pede — decisao calibrada por custo do downtime.

> **Fronteira:** a semantica de deploy que sobe as cargas (blue-green/canary/rollback) vive na Parte 04 (que referencia `system-planes-production-protocol` parte 05). Esta parte cobre ONDE as cargas rodam e COMO os ambientes se organizam.
