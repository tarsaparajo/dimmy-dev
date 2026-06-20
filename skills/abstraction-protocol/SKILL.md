---
description: "Protocolo canonico de consulta a taxonomia de abstracao (v1.10.0+) — declara como `briefing-ingest`, `briefing-foresight` e lentes de modelagem (lens-01-domain, lens-12-integrations, lens-14-coupling, lens-15-opportunities) consultam `_core/ABSTRACTION/core/TAXONOMY.md` e `_core/ABSTRACTION/core/AXES_CATALOG.md` quando o briefing menciona ou implica abstracao."
argument-hint: ""
non_user_invocable: false
protocol_skill_role: public_invocable
allowed-tools:
  - Read
---

# /abstraction-protocol — Protocolo Canonico de Consulta a Taxonomia de Abstracao

## Contexto

Este protocolo declara como o plugin lida com **abstracao em plataformas** — vocabulario taxonomico de camadas, padroes de composicao, painel operacional, heuristicas e eixos transversais. Foi introduzido em **v1.10.0** para capacitar `briefing-ingest`, `briefing-foresight` e quatro lentes de modelagem a reconhecer, narrar e (quando aprovado pelo operador) modelar abstracao com vocabulario canonico.

Esta nao e uma skill **invocavel diretamente pelo operador** com efeito de mutacao. E **protocolo de referencia** consumido por agentes — o operador interage com abstracao via `/ingest`, `/foresight`, ou via lentes da modelagem (`/model`).

## Artefatos canonicos

| Documento | Escopo |
|---|---|
| `_core/ABSTRACTION/core/TAXONOMY.md` | Taxonomia de camadas (11 niveis: Domain -> External System), padroes de composicao (15: Module, Service, Provider, Adapter, Gateway, ACL, Registry, Resolver, Policy, Feature Flag, Orchestrator, Broker, Middleware, Decorator, Facade), painel de abstracao (20 componentes do admin), heuristicas (14 principios de decisao). |
| `_core/ABSTRACTION/core/AXES_CATALOG.md` | Catalogo de 18 eixos transversais de abstracao em plataformas SaaS — repertorio de amostragem sistematica. |
| `schemas/briefing/abstraction-output-schema.md` | Meta-schema declarando invariantes (nao forma fixa) da saida estruturada **schema-first** que o foresight gera sob medida. |

## Regras de consulta

### Regra 1 — `briefing-ingest` (uso narrativo)

Quando o operador fala explicita ou implicitamente sobre abstracao (palavras-chave: "abstracao", "provider", "adapter", "feature flag", "tenant", "policy", "broker", "registry", "resolver", "decorator", "facade", "hexagonal", "ports and adapters", "ACL", "anti-corruption", "saga", "orchestrator", "circuit breaker", "fallback"; OU padroes implicitos: trocar fornecedor, ligar / desligar feature por cliente, isolar dados por organizacao, regras configuraveis em runtime, retry com backoff, etc.):

1. Consultar `_core/ABSTRACTION/core/TAXONOMY.md` para vocabulario canonico.
2. Aplicar termos canonicos em **negrito** na prosa do briefing (ex.: "O sistema deve suportar trocar **Provider** de pagamento, com **Resolver** baseado em **Policy** por tenant").
3. Reusar consistentemente o vocabulario emergente (ubiquitous language).
4. NAO expor a lista dos 18 eixos ao operador em ingestoes comuns — o catalogo de eixos e consultado apenas quando a narrativa toca multiplos eixos simultaneamente (entao oferecer saida schema-first sob demanda).

### Regra 2 — `briefing-foresight` (uso schema-first sob demanda)

Quando o operador pede sugestoes ou expansoes sobre abstracao (explicita ou implicita):

1. Consultar **ambos** `_core/ABSTRACTION/core/TAXONOMY.md` E `_core/ABSTRACTION/core/AXES_CATALOG.md`.
2. Cruzar com o contexto do projeto (briefing atual + grafo materializado).
3. Produzir saida estruturada **schema-first** sob medida — gerada como engenheiro de documento, com **forma emergente** conforme o pedido.
4. Respeitar invariantes de `schemas/briefing/abstraction-output-schema.md`: ancoragem no projeto, cruzamento camada + eixo, fonte dos termos canonicos, trade-offs declarados, preservacao da decisao humana.
5. Devolver **amostragem sistematica** (apenas eixos / padroes relevantes ao pedido), nao exaustao. Pode inclusive devolver eixos fora dos 18 catalogados quando o projeto pedir.
6. Quando o operador aceita sugestao, passar conteudo em prosa narrativa ao `briefing-ingest` — sugestao nao vai direto ao briefing.

### Regra 3 — Lentes de modelagem (uso condicionado + human-gate bloqueante)

As lentes `lens-01-domain`, `lens-12-integrations`, `lens-14-coupling`, `lens-15-opportunities` **NAO modelam abstracao por padrao**. Abstracao e decisao de produto, portanto decisao humana, portanto sujeita a human-gate explicito.

Quando a lente detecta gatilho de abstracao no briefing tocando seu escopo:

1. Consultar `_core/ABSTRACTION/core/TAXONOMY.md`.
2. Apresentar ao operador, em prosa estruturada, o(s) padrao(oes) detectado(s) com fonte da heuristica aplicavel.
3. Aguardar decisao explicita: `modelar` | `adiar` | `descartar`.
4. Modelar apenas o que foi aprovado, respeitando heuristicas consultadas.
5. Registrar a decisao no campo `decisions[]` da lente como `abstraction_consultation` com `outcome: modeled | deferred | discarded`.
6. Declarar edge `consults_canonical` apontando da lente para o documento canonico consultado (rastreabilidade no grafo).

Sem aprovacao do operador, a lente NAO modela abstracao alem do que ja esta na sua doutrina padrao. Heuristica "Nao abstraia antes do segundo provider real" governa.

## Edge type no grafo

Toda consulta efetiva de uma lente a `_core/ABSTRACTION/core/TAXONOMY.md` ou `_core/ABSTRACTION/core/AXES_CATALOG.md` que resulte em aprovacao do operador (`outcome: modeled`) declara edge `consults_canonical` no `{slug}-brain/_graph/edges.yaml` do projeto. Edges com `outcome: deferred` ou `outcome: discarded` tambem sao registrados — historico de decisao auditavel.

Edge `consults_canonical` e **additive** e **soft** (nao bloqueante, nao invalida nada quando ausente). Schema canonico em `schemas/_graph/edge-schema.md`.

## Limites

- Esta skill **nao muta arquivos**. E protocolo de referencia para agentes.
- Operador nao invoca esta skill diretamente para causar efeito. Invocacao manual apenas para inspecionar o protocolo.
- A taxonomia e o catalogo sao **referencia externa estavel** vivendo em `_core/` do plugin. Projetos materializados leem em runtime via agentes; nao precisam copia-los.
