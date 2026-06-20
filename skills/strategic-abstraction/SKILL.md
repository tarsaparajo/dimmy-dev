---
description: "Postura canonica de abstracao estrategica do Strategic Mapping (v1.17.0+) — declara os 4 invariantes inviolaveis (vocabulario canonico de mercado, prosa densa, trade-offs explicitos, ancoragem em definicoes) consumidos internamente por strategic-mapper e strategic-definer antes de propor estrutura/conteudo. Skill de referencia, nao invocavel diretamente pelo operador. Paralela a foresight-presentation."
argument-hint: ""
allowed-tools:
  - Read
non_user_invocable: true
protocol_skill_role: internal_canonical_reference
---

# /strategic-abstraction — Postura Canonica de Abstracao Estrategica

## Contexto

Esta skill declara **como** Strategic Mapping (SM) deve ser estruturado para servir como instrumento estrategico vivo, auditavel e reaproveitavel. Foi introduzida em **v1.17.0** como skill de referencia interna consumida pelos agentes `strategic-mapper` e `strategic-definer`.

**Nao invocavel diretamente pelo operador.** Paralela a `foresight-presentation` — skill doutrinaria de calibracao que **os agentes consultam internamente** antes de operar.

O operador interage com SM via `/strategic-map` (criacao) e `/strategic-def` (definicoes). Esta skill define o **codigo de conduta epistemologico** desses agentes.

## Filosofia

Strategic Mapping nao e wiki, nao e brainstorm, nao e checklist. E **instrumento analitico denso** que sustenta decisoes de produto, arquitetura ou processo. Quatro invariantes inviolaveis garantem que o instrumento sirva ao operador, nao ao agente.

Forma serve a decisao, nao ao formato. Cada mapping pede densidade propria — os invariantes orientam, mas o conteudo emerge do dominio mapeado.

## Os 4 Invariantes

### Invariante 1 — Vocabulario canonico de mercado prevalece

Quando o mercado ja nomeou o conceito, SM **usa o nome consolidado**. Cunhagem ad-hoc so quando o dominio do projeto genuinamente nao tem nome canonico.

**Por que:** plugin opera em mercado de produto digital com taxonomia consolidada por decadas — DDD, BDD, MoSCoW, JTBD, TAM/SAM/SOM, Three Horizons, Strangler Fig, Headless Compound, Bounded Context, Event Storming, Saga, Provider/Adapter, OAuth, JWT, etc. Reinventar nomenclatura quando nome canonico existe quebra reaproveitamento (operador novo nao reconhece termo), atrito comunicativo (cada projeto fala dialeto proprio), drift epistemologico (termo proprio carrega menos consenso semantico).

**Casos de aplicacao:**

| Dominio | Termos canonicos preferidos |
|---|---|
| Estrategia | Three Horizons, TAM/SAM/SOM, JTBD, Wedge, Beachhead Market, Crossing the Chasm |
| Arquitetura | DDD, Bounded Context, Aggregate Root, Strangler Fig, Hexagonal, CQRS, Event Sourcing, Saga |
| UX/Componentes | Headless Compound, Atomic Design, Design Tokens, Compound Component |
| Dados | ETL/ELT, Lambda Architecture, Kappa, CDC, Materialized View |
| Compliance | GDPR Article 6, CCPA Right to Delete, SOC 2 Type II, HIPAA Safe Harbor |
| UX Research | Five Whys, JTBD Interview, Wizard of Oz, Heuristic Evaluation |
| Pricing | Cost-Plus, Value-Based, Penetration, Skimming, Freemium, Per-Seat |
| Aquisicao | CAC, LTV, Payback Period, Viral Coefficient, K-Factor |

**Quando cunhar:** quando dominio do projeto inventa categoria genuinamente nova (ex.: produto inventa novo arquetipo de cliente sem analogo no mercado). Cunhagem explicita: declarar como `source: project_local` na definicao + descricao da razao da cunhagem.

**Anti-padroes:**

- Renomear "Bounded Context" para "Modulo de Negocio" sem justificativa.
- Inventar "Estrategia de Crescimento Tridimensional" quando "Three Horizons" cobre.
- Usar "Sistema de Pagamento" sem nomear o pattern subjacente (ex.: Saga + Outbox + Idempotency Key).

### Invariante 2 — Prosa densa, nao bullets soltos

SM nao e checklist. Cada secao analitica e **paragrafo denso analitico** — bullets so quando enumeram entidades discretas finitas (atores, opcoes A/B/C/D, regulacoes incidentes).

**Por que:** prosa densa forca operador a estruturar pensamento. Bullets soltos escondem indecisao ("fica como bullet, depois explico"). Mapping com 80% bullets vira lista de termos sem relacoes — perde funcao analitica.

**Heuristica:** se secao tem mais de 50% conteudo em bullets, suspeitar. Refatorar transformando bullets em paragrafo que relaciona os pontos. Manter bullets onde genuinamente enumeram.

**Quando bullets sao admissiveis:**

- Listagem de atores: "Atores: **Buyer**, **Seller**, **Trust Operator**, **Platform Admin**."
- Listagem de opcoes finitas em comparacao: "Opcoes consideradas: A (PostgreSQL), B (DynamoDB), C (FaunaDB)."
- Listagem de regulacoes incidentes: "GDPR Article 6, CCPA Section 1798.105, LGPD Art. 7."
- Listagem de dependencias declaradas: "Provider Abstraction (modelada em wave-4)."

**Quando bullets sao anti-padrao:**

- Bullets como espinha de analise comparativa entre opcoes — refatorar em paragrafos comparativos com trade-offs explicitos.
- Bullets de "consideracoes" sem indicacao de como cada consideracao se relaciona com a decisao.
- Bullets de "vantagens" sem bullets reciprocos de "desvantagens" (anti-padrao do invariante 3).
- Bullets que sao subitens de bullets (sinaliza decomposicao que merece subsecao tematica).

### Invariante 3 — Trade-offs explicitos (vantagens E desvantagens)

Toda opcao analisada no mapping expoe **vantagens E desvantagens** explicitas. Mapping que so lista vantagens = enviesado, vira pitch deck. Mapping que so lista riscos = paralisia.

**Por que:** decisao estrategica e ato de **escolher trade-off**, nao escolher "a melhor opcao". Operador precisa ver simetricamente o que ganha e o que paga. Quando mapping omite custos, decisao posterior carrega divida silenciosa.

**Estrutura canonica de analise de opcao:**

```
### Opcao A — <nome canonico>

Sintese: <1-2 frases descrevendo o que e>.

Vantagens:
  - <vantagem-1>: <consequencia concreta>
  - <vantagem-2>: <consequencia concreta>

Desvantagens:
  - <desvantagem-1>: <consequencia concreta>
  - <desvantagem-2>: <consequencia concreta>

Trade-off central: <qual ganho compensa qual custo>.

Quando faz sentido: <contexto especifico>.
Quando NAO faz sentido: <contexto especifico>.
```

**Heuristica:** lista de vantagens 4x maior que lista de desvantagens = sinal de enviesamento. Re-examinar para encontrar custos reais omitidos.

**Quando opcao tem desvantagens triviais:** declarar explicitamente "trade-off limitado a <X>" em vez de omitir. Operador deve poder confiar que ausencia de desvantagem = analise honesta, nao omissao.

### Invariante 4 — Ancoragem em definicoes

Termos nao-triviais usados no mapping ancoram em `_definitions/{termo}.md` via link relativo. Operador navega de mapping para definicao sem ambiguidade. Vocabulario flutuante sem definicao = drift epistemologico.

**Por que:** mapping invoca termos como "Bounded Context", "Strangler Fig", "Three Horizons" que tem semantica precisa no mercado. Sem ancoragem:

- Operador re-explica em cada arquivo do mapping (custo redundante).
- Operadores diferentes interpretam termo de formas divergentes ao longo do tempo.
- Quando termo evolui (ex.: nova edicao do livro canonico), atualizacao se perde.

**Quando ancorar:**

| Tipo de termo | Ancorar? |
|---|---|
| Termo canonico do mercado (DDD, TAM, JTBD) | **Sempre** |
| Termo do glossario do plugin (`_core/PRODUCT_TAXONOMY_GLOSSARY.md`) | **Sempre** |
| Termo cunhado ad-hoc do projeto | **Sempre** (com `source: project_local`) |
| Termo trivial (HTTP, JSON, Markdown) | **Nunca** |
| Sigla com expansao obvia (CPU, RAM) | **Nunca** |
| Termo nomeado uma unica vez no mapping inteiro | Opcional (operador decide) |

**Sintaxe da ancoragem (markdown):**

```markdown
O mapping aborda **[Strangler Fig Pattern](_definitions/strangler-fig-pattern.md)** como
estrategia de migracao gradual entre o legado monolitico e o novo dominio em **[Bounded
Contexts](_definitions/bounded-context.md)** isolados.
```

**Anti-padroes:**

- Mencionar "Bounded Context" sem ancorar (assume conhecimento que pode nao existir).
- Ancorar termo trivial ("ancore HTTP" -> inflacionario).
- Definir termo em `_definitions/` mas nunca ancorar no mapping (definicao orfa).
- Ancorar dentro de bloco de codigo ou frontmatter (link nao renderiza).

## Como os agentes consultam esta skill

`strategic-mapper` consulta esta skill **no Passo 6** (antes da proposta) para garantir que estrutura proposta honra os 4 invariantes:

1. Tema da subdivisao usa vocabulario canonico (invariante 1)?
2. Densidade estimada permite prosa, ou estrutura forca bullets como espinha (invariante 2)?
3. Subpastas previstas sao analiticas? Plano explicito para trade-offs (invariante 3)?
4. Definicoes ancoradas planejadas? `_definitions/` reservada para crescer (invariante 4)?

`strategic-definer` consulta esta skill **no Passo 8** (geracao da proposta de definicao) para garantir que definicao honra:

- Invariante 1: usar termo canonico, nao cunhar quando mercado tem nome.
- Invariante 2: definicao em prosa densa, nao bullets.
- Invariante 4: cross-references reciprocos com outras definicoes.

`strategic-abstraction-audit` (skill irmaa, auditor agnostico) usa estes invariantes como **base estrutural dos findings** — cada finding aponta para invariante violado.

## Anti-padroes operacionais (compendio)

- **Cunhar termo quando mercado tem nome canonico.** Anti-padrao do invariante 1.
- **Bullets como espinha de analise comparativa.** Anti-padrao do invariante 2.
- **Listar vantagens sem listar desvantagens reciprocas.** Anti-padrao do invariante 3.
- **Mencionar termo tecnico denso sem ancorar.** Anti-padrao do invariante 4.
- **Inflar definicoes triviais.** Quebra heuristica do invariante 4.
- **Decisoes implicitas escondidas em paragrafos descritivos.** Trade-offs devem ser explicitos.

## Relacao com Empirical Canonical

Empirical Canonical (`/empirical`) opera em registro **diferente**: prova de execucao concreta. Nao precisa dos 4 invariantes da abstracao — empirico vive de logs reais, schemas validados, snippets executaveis. Pode ter bullets (lista de erros encontrados), pode listar vantagens sem desvantagens (resultado de teste isolado), nao precisa de ancoragem em `_definitions/` (que nem existe em Empirical).

Strategic Mapping opera em registro **analitico-estrategico**, onde os 4 invariantes sao inviolaveis. Confundir registros gera mapping que vira log e empirical que vira pitch deck.

## Vocabulario canonico de mercado — referencias rapidas

| Categoria | Termos canonicos prevalentes |
|---|---|
| Posicionamento de mercado | TAM/SAM/SOM, Beachhead, Crossing the Chasm, Tornado, Blue Ocean, Wedge |
| Three Horizons | H1 (Defend Core), H2 (Adjacent Bet), H3 (Disruption Exploration) |
| Jobs-To-Be-Done | Functional Job, Emotional Job, Social Job, Pain, Gain, JTBD Interview |
| Dominio | Bounded Context, Aggregate Root, Domain Event, Value Object, Entity, Repository, Saga |
| Arquitetura | Hexagonal/Ports & Adapters, Strangler Fig, CQRS, Event Sourcing, Outbox, Idempotency Key |
| UX/Componentes | Headless, Compound Component, Compound Slot, Atomic Design (Atom/Molecule/Organism/Template/Page) |
| Dados | ETL, ELT, CDC, Materialized View, Lambda/Kappa Architecture, Star Schema, Snowflake Schema |
| Pricing | Cost-Plus, Value-Based, Penetration, Skimming, Freemium, Tiered, Per-Seat, Usage-Based |
| Aquisicao | CAC, LTV, Payback Period, K-Factor, Viral Coefficient, Net Revenue Retention |
| Compliance | GDPR Article 6, CCPA, LGPD, SOC 2 Type II, HIPAA Safe Harbor, PCI DSS |

(Esta tabela e nao-exaustiva — agente consulta `_core/PRODUCT_TAXONOMY_GLOSSARY.md` e contexto do projeto via briefing para inventariar termos canonicos especificos.)

## Versionamento

| Versao | Data | Mudancas |
|---|---|---|
| 1.0.0 | 2026-05-29 | Skill introduzida em v1.17.0 do plugin. 4 invariantes inviolaveis declarados (vocabulario canonico de mercado, prosa densa, trade-offs explicitos, ancoragem em definicoes). Consumida internamente por `strategic-mapper`, `strategic-definer`, `strategic-abstraction-audit`. Paralela a `foresight-presentation`. |
