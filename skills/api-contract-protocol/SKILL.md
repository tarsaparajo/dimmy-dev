---
name: api-contract-protocol
description: Protocolo tecnico canonico de implementacao, teste e versionamento de contratos de API — a ponte entre a especificacao de contrato modelada (Lente 12 / SDD contracts, cega a stack) e o codigo real que a produz, consome, testa e versiona. Diferente da Lente 12 (que MODELA o contrato como artefato versionado), este protocolo cobre o COMO de implementar: consumer-driven contract testing, mock-from-spec, sandbox parity, e o versionamento/deprecation de contrato (SemVer, sunset, janela de coexistencia). Resolve literais de ferramenta (Pact, OpenAPI tooling, schema registry) em runtime via MCP de docs. Consumido por impl-backend e impl-executor quando a task produz/consome uma fronteira de API, e por impl-reviewer para o finding contract_fidelity_gap.
non_user_invocable: true
protocol_skill_role: internal_canonical_reference
---

# API Contract Implementation Protocol — Do Contrato Modelado ao Codigo Testado

## Proposito e fronteira

Este e o unico lugar do plugin onde um contrato de API vira **tecnica concreta de implementacao, teste e versionamento**. A **Lente 12 (Integracoes)** e a fonte da verdade que MODELA o contrato — o artefato versionado (OpenAPI/AsyncAPI/gRPC IDL/JSON Schema) que precede a implementacao, com seus eventos, payloads, circuit breakers e sandbox parity. O **SDD** ancora esse contrato nas specs (`contract_ref`). Este protocolo e consumido na **implementacao** para traduzir o contrato modelado em codigo que o **produz, consome, testa e evolui** — e AQUI nomes de ferramenta (Pact, Spring Cloud Contract, Prism, WireMock, schema registry) sao permitidos.

**Fronteira rigida:**
- **Especificacao do contrato** = Lente 12 + SDD contracts (o *que* e o contrato: forma, campos, eventos, invariantes, SLAs). Nao e reescrito aqui.
- **Enforcement na entrega** = `core/devops/` dominio `ci-quality-gates` (o contract test roda no pipeline; breaking-change detection como gate de CI). Este protocolo diz *como escrever* o teste; o devops diz *onde ele trava o merge*.
- **Este protocolo** = o *como* de implementar/testar/versionar o contrato no codigo. A ponte de implementacao.

Contradizer a stack decidida no Stack Gate e anti-padrao — os literais concretos (qual lib de contract testing, qual registry) chegam pelo Stack Gate + Context7, nao sao presumidos aqui.

## Principio central: o contrato precede a implementacao

O contrato e um artefato versionado que **precede** produtor e consumidor — ja e doutrina da Lente 12. A consequencia de implementacao: nem produtor nem consumidor codam contra a *outra implementacao*; ambos codam contra o **contrato**. O que este protocolo garante e que essa promessa seja **verificavel em codigo** (contract tests), **mockavel antes da integracao** (mock-from-spec), e **evoluivel sem quebrar consumidores** (versionamento/deprecation).

## 1. Consumer-Driven Contract Testing (CDC)

Quando ha uma fronteira produtor <-> consumidor **de mesma organizacao ou parceiro rastreavel** (nao um terceiro imutavel), o contrato e verificado dos dois lados:

- **Lado consumidor:** o consumidor declara o que espera do contrato (as interacoes que ele efetivamente usa — nao o contrato inteiro). Isso gera um **pact/contract artifact** (o conjunto de expectativas). Consumidor testa contra um mock derivado dessas expectativas.
- **Lado produtor (provider verification):** o produtor roda **verificacao** contra os pacts publicados por TODOS os seus consumidores — prova que a implementacao real satisfaz cada expectativa declarada. Um campo que o produtor renomeou e que algum consumidor ainda espera = verificacao vermelha.
- **Broker/registry:** os pacts vivem num broker versionado; a matriz consumidor x versao-do-produtor diz o que pode ir a producao junto (can-i-deploy).

**Quando e obrigatorio (medida P0):** fronteira interna sincrona ou assincrona com >= 2 consumidores, OU qualquer fronteira que a Lente 12 modelou com `contract_enforcement: required`. **Quando e opcional:** fronteira com um unico consumidor sob o mesmo deploy (schema test simples pode bastar). **Quando NAO se aplica:** consumo de API de terceiro imutavel (ali o padrao e um **contract test unilateral de consumidor** + adaptador anticorrupcao, nao CDC bilateral).

## 2. Mock-from-spec + sandbox parity

- **Mock-from-spec:** o mock do produtor e **derivado do contrato** (OpenAPI -> Prism/Mockoon; AsyncAPI -> mock broker; gRPC -> mock server do IDL), nunca escrito a mao divergindo do spec. Mock a mao que diverge do contrato = **falso verde** — o consumidor passa contra a mentira e quebra em producao. Este e um anti-padrao capital.
- **Sandbox parity (cruza Lente 12):** quando ha sandbox de terceiro, verificar que a sandbox honra o mesmo contrato que producao (versao, campos, codigos de erro, rate-limits). Divergencia sandbox x prod e registrada como risco — o adaptador anticorrupcao absorve o delta conhecido.
- **Contract-first vs code-first:** preferir contract-first (o spec e a fonte; o codigo e gerado/validado a partir dele). Quando a stack impoe code-first, o contrato gerado e **diffado** contra o contrato canonico da Lente 12 no CI — drift = gate vermelho.

## 3. Versionamento e deprecation de contrato

Contrato evolui; a regra e **nunca quebrar consumidor silenciosamente** (cruza Lente 18 Evolution + Lente 25 Release + o padrao expand-contract do devops):

- **SemVer de contrato:** MINOR = additivo compativel (campo opcional novo, endpoint novo). MAJOR = breaking (campo removido/renomeado, tipo mudado, semantica alterada). PATCH = correcao sem mudanca de forma.
- **Expand-contract (migracao sem downtime):** para uma mudanca breaking, **expandir** primeiro (adicionar o novo ao lado do velho, ambos suportados), migrar consumidores, depois **contrair** (remover o velho apos a janela). Nunca remover antes de migrar.
- **Janela de coexistencia + sunset:** toda deprecation declara `deprecated_at` + `sunset_at` + header de deprecation (`Deprecation` / `Sunset` HTTP, ou campo equivalente no contrato assincrono). Consumidores sao avisados **por telemetria** (quem ainda chama o endpoint depreciado) antes do sunset.
- **Breaking-change detection (gate de CI, cruza devops ci-quality-gates):** o diff do contrato roda no pipeline; um breaking sem MAJOR bump + sem janela = **gate vermelho**. Este protocolo escreve o teste; o devops o posiciona como gate.

## 4. Consumo pelos agentes de implementacao

- **`impl-backend`** (enrichment): quando a task produz/consome uma fronteira de API, enriquece o contexto com o contrato modelado da Lente 12 + a postura de contract testing aplicavel (CDC obrigatorio? mock-from-spec? janela de deprecation vigente?).
- **`impl-executor`:** implementa o produtor/consumidor **contra o contrato**, escreve o contract test (consumidor e/ou provider verification) e o mock-from-spec, e respeita a janela de coexistencia em mudancas breaking. Resolve literais de ferramenta via Context7.
- **`impl-reviewer`** (finding **`contract_fidelity_gap`**, severidade `high`): fronteira de API consumida/produzida **sem contract test onde a Lente 12 exige** (`contract_enforcement: required`); **breaking change sem MAJOR bump + sem janela de coexistencia**; **mock divergente do spec** (mock a mao que nao deriva do contrato); sandbox parity nao verificada onde ha sandbox declarada. Nao bloqueia DoD por si so, exige ack do operador. A especificacao do contrato permanece autoridade da Lente 12; este finding cobre a **fidelidade de implementacao** do contrato.

## 5. Anti-padroes

- **Mock a mao divergente do spec** — falso verde; o consumidor valida contra uma mentira.
- **Breaking change sem MAJOR bump** — quebra consumidor silenciosamente; viola a promessa do contrato.
- **Remover antes de migrar** — contrair sem expandir; derruba consumidor que ainda depende do velho.
- **CDC unilateral tratado como bilateral** (ou vice-versa) — verificar terceiro imutavel com "provider verification" e impossivel; verificar fronteira interna so do lado consumidor deixa o produtor livre para quebrar.
- **Contract test que testa a implementacao, nao o contrato** — acopla os dois lados; perde o ponto do contrato como fronteira.
- **Sunset sem telemetria** — depreciar as cegas, sem saber quem ainda chama, e quebrar consumidor no escuro.

## 6. Referencias

- Fonte da verdade da especificacao do contrato: `agents/modeling/wave-4/lens-12-integrations.md` + `_core/MODELING_PORTAL/core/lens-12-integrations/`.
- Enforcement na entrega: `skills/devops-delivery-domains/SKILL.md` (dominio `ci-quality-gates`) + `skills/devops-production-protocol/`.
- Evolucao/deprecation: `agents/modeling/wave-8/lens-18-evolution.md` + `agents/modeling/wave-7/lens-25-release.md`.
- Consumidores de implementacao: `agents/implementing/impl-backend.md`, `agents/implementing/impl-executor.md`, `agents/implementing/impl-reviewer.md`.
- Literais concretos de ferramenta: resolvidos em runtime via Context7 (Pact, OpenAPI tooling, schema registry) conforme a stack do Stack Gate.
