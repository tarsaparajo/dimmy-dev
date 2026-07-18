# ABSTRACTION/core/TAXONOMY — Taxonomia de Camadas, Padroes de Composicao e Painel de Abstracao (v1.10.0+, reorganizado v1.12.0+)

**Tipo:** Documento canonico de referencia (taxonomia detalhada de abstracao em plataformas).
**Consumidores primarios:** `briefing-ingest`, `briefing-foresight` (capacidade narrativa e schema-first em abstracao).
**Consumidores condicionados (com human-gate):** lentes de modelagem que detectam abstracao no briefing — `lens-01-domain`, `lens-12-integrations`, `lens-14-coupling`, `lens-15-opportunities`.
**Companheiro:** `_core/ABSTRACTION/core/AXES_CATALOG.md` (catalogo de 18 eixos transversais genericos). **Plataformas especificas:** `_core/ABSTRACTION/{plataforma}/` adiciona refinamentos por superficie (backend-saas, mobile, browser-extension, desktop-native, cli-tool, embedded-iot) — ver `_core/ABSTRACTION/README.md`.
**Escopo:** vocabulario detalhado para narrar abstracao no briefing e para guiar modelagem de abstracao **somente quando aprovada pelo operador**.

---

## Filosofia

Este documento e a **fonte unica da verdade** sobre vocabulario, padroes e componentes operacionais de abstracao no plugin. Foi separado do `PRODUCT_TAXONOMY_GLOSSARY.md` (que carrega vocabulario macro do briefing) porque abstracao tem extensao e profundidade proprias — taxonomia de camadas, padroes de composicao com distincoes sutis, painel operacional do admin, e heuristicas de quando NAO abstrair.

**O `briefing-ingest` consulta este documento** quando o operador fala explicita ou implicitamente sobre abstracao, e aplica os termos canonicos em **negrito** na prosa do briefing — para narrar melhor e detalhar mais. Nao expoe a taxonomia inteira ao operador; usa-a como repertorio interno.

**O `briefing-foresight` consulta este documento + `ABSTRACTION/core/AXES_CATALOG.md`** quando o operador pede sugestoes sobre abstracao, cruza os dois, e devolve uma saida estruturada **schema-first** sob medida — gerada como engenheiro de documento, com forma emergente conforme o pedido.

**As lentes de modelagem consultam este documento somente quando o briefing menciona ou implica abstracao tocando o escopo da lente.** A consulta NAO obriga a modelagem — abstracao e decisao de produto, portanto decisao humana, portanto sujeita a human-gate explicito (P1). Sem aprovacao do operador, a lente NAO modela abstracao alem do que ja esta na sua doutrina padrao.

---

## Taxonomia de camadas

A taxonomia de camadas organiza, de cima para baixo, o caminho que uma capacidade percorre desde a razao de existir ate o sistema externo onde ela se materializa. Cada camada responde a uma pergunta distinta. Em ordem decrescente de abstracao:

```text
Domain / Subdomain           -> por que existe? (Core | Supporting | Generic)
        |
        v
Capability                   -> o que o produto sabe fazer?
        |
        v
Module / Bounded Context     -> onde mora? qual fronteira?
        |
        v
Application Service          -> qual caso de uso orquestra?
        |
        v
Domain Service               -> qual regra de negocio executa?
        |
        v
Port / Contract              -> como o dominio conversa?
        |
        v
Provider (Strategy)          -> quem fornece a capacidade?
        |
        v
Adapter                      -> como traduz tecnicamente?
        |
        v
Anti-Corruption Layer        -> como protege a semantica?
        |
        v
Driver / SDK / HTTP Client   -> como fala no protocolo? (opcional)
        |
        v
External System              -> onde acontece de verdade?
```

**Notas de leitura:**

- A camada **Domain / Subdomain** classifica em Core (diferencial competitivo), Supporting (necessario mas nao diferenciador) ou Generic (commodity).
- A camada **Capability** e a unidade que aparece nos catalogos do admin — independente de provider.
- **Application Service** orquestra um caso de uso (multiplos Domain Services + IO); **Domain Service** executa regra pura de negocio sem dependencia de infra.
- **Port / Contract** e a interface que o dominio publica; **Provider** e implementacao concreta consumida via Strategy; **Adapter** traduz tecnicamente entre Port e Provider; **ACL** protege semantica entre modelos heterogeneos.
- **Driver / SDK / HTTP Client** e camada opcional — aparece quando o Adapter precisa de cliente especializado para protocolo (gRPC, AWS SDK, JDBC).

---

## Padroes de composicao

Os padroes de composicao sao 15 ferramentas conceituais que combinam as camadas acima em sistemas reais. Cada padrao responde a uma pergunta especifica de design:

| # | Padrao | Pergunta que responde |
|---|---|---|
| 1 | **Module** | Onde esta a fronteira organizacional? |
| 2 | **Service** | Qual comportamento executa? |
| 3 | **Provider (Strategy)** | Qual implementacao fornece a capacidade? |
| 4 | **Adapter** | Como traduzir tecnicamente entre o seu mundo e o externo? |
| 5 | **Gateway** | Como expor um *agrupamento* de operacoes remotas como uma unica porta? |
| 6 | **Anti-Corruption Layer (ACL)** | Como impedir que o modelo externo contamine o seu dominio? |
| 7 | **Registry** | Onde esta catalogado o que existe? |
| 8 | **Resolver** | Qual instancia usar agora? |
| 9 | **Policy** | Qual a regra de decisao? |
| 10 | **Feature Flag** | Isto esta ligado para quem? |
| 11 | **Orchestrator** | Como coordenar passos com estado? |
| 12 | **Broker / Mediator** | Como desacoplar emissores e receptores? |
| 13 | **Middleware / Pipeline** | Como aplicar comportamentos transversais? |
| 14 | **Decorator** | Como adicionar capacidade sem trocar a interface? |
| 15 | **Facade** | Como simplificar um conjunto complexo? |

### Distincoes que costumam confundir

- **Adapter vs Gateway.** Adapter traduz **uma** interface; Gateway encapsula **um conjunto** de operacoes de um sistema remoto como uma porta unica.
- **ACL vs Adapter.** Adapter resolve impedancia **tecnica** (protocolo, formato, encoding); ACL resolve impedancia **semantica** (conceitos diferentes com nomes iguais, regras incompativeis entre modelos).
- **Broker vs Orchestrator.** Orchestrator **sabe** a sequencia (acoplamento centralizado, fluxo declarado); Broker apenas **roteia** eventos (coreografia, sem conhecimento global).
- **Middleware vs Decorator.** Middleware e tipicamente cadeia **configurada externamente** (pipeline declarado); Decorator e composicao **explicita no codigo** (wrap manual).

---

## Painel de abstracao — componentes do admin

Quando uma abstracao se materializa em produto operavel, ela ganha um painel administrativo. O painel exposto a humanos costuma combinar os 20 componentes abaixo. Em produto novo, raramente todos aparecem de inicio; em produto maduro, todos costumam existir em alguma forma:

| Componente | O que faz |
|---|---|
| **Capability Catalog** | Lista o que o produto *pode* fazer, independente de provider. |
| **Module Catalog** | Lista os modulos / bounded contexts ativos e seus owners. |
| **Provider Registry** | Catalogo de providers disponiveis por capability. |
| **Provider Config** | Parametros por provider / tenant (sem segredos). |
| **Provider Resolver** | Logica de escolha de provider em runtime. |
| **Policies** | Regras declarativas que alimentam o Resolver e governam decisoes. |
| **Feature Flags** | Liga / desliga capabilities e rotas por tenant / segmento / experimento. |
| **Routing Rules** | Como o trafego e distribuido entre providers. |
| **Orchestrations** | Sagas e workflows multi-passo configuraveis. |
| **Observability** | Metricas, traces e logs por provider e por capability. |
| **Fallbacks** | Plano B quando o primario falha. |
| **Circuit Breakers** | Para de tentar quando o downstream esta claramente degradado. |
| **Cost Controls** | Limites de gasto por provider / tenant / capability. |
| **Quotas & Rate Limits** | Controle de volume (diferente de custo). |
| **Audit Logs** | Quem mudou o que, quando e por que. |
| **Secrets** | Credenciais por provider / ambiente, com rotacao. |
| **Versioning** | Versao de contrato, de provider e de adapter. |
| **Health Checks** | Estado vivo de cada provider e dependencia. |
| **Sandbox / Test Mode** | Ambientes de teste por provider, isolados de producao. |
| **Deprecation & Migration** | Janela de transicao entre providers ou versoes. |

---

## Heuristicas finais (principios de decisao sobre abstracao)

Estas 14 heuristicas sao o nucleo doutrinario sobre **quando** e **como** abstrair. Sao consultadas como repertorio para sugerir trade-offs, defender escolhas e detectar anti-padroes em narrativa e modelagem.

- **Nao abstraia antes do segundo provider real.** A primeira abstracao e quase sempre vazada — voce so descobre o que importa quando precisa trocar. Antes disso, prefira codigo direto e claro a interfaces especulativas.
- **Subdominios Core raramente justificam Provider trocavel.** Se e diferencial do produto, voce quer controle, nao plug-and-play. Abstracao excessiva em Core esconde a logica que mais merece ser legivel.
- **ACL e o investimento que mais paga depois.** Quando o vendor muda nome de campo, semantica de status, ou regra de validacao, ela absorve o impacto sem propagar para o dominio.
- **Resolver + Policy explicitos vencem `if` espalhado.** Centralize a decisao de "qual provider agora" num unico ponto auditavel, declarativo, testavel de forma isolada.
- **Health Check sem Circuit Breaker e decorativo.** Saber que esta ruim sem reagir e so dashboard bonito; observabilidade so vira valor quando alimenta automacao.
- **Versionar contrato e o que viabiliza migracao sem big bang.** Sem versao explicita de Port, qualquer mudanca vira coordenacao global. Com versao, da para rodar v1 e v2 em paralelo e migrar tenants por cohort.
- **Observability precisa ser por provider, nao so agregada.** Metrica somada de "pagamentos" esconde que um provider esta com p99 3x pior que outro. Sem segmentar por provider, voce nao enxerga onde sangra.
- **Feature Flag nao substitui Resolver.** Flag liga / desliga; Resolver decide. Misturar os dois transforma o painel num emaranhado de flags com logica embutida que ninguem entende em seis meses.
- **Fallback automatico precisa ser idempotente.** Se o primario pode ter processado parcialmente antes de falhar, cair no secundario sem chave de idempotencia gera cobrancas duplas, e-mails duplicados, registros fantasma.
- **Custo e dimensao de SLA, nao apendice.** Em providers pagos por uso (LLM, SMS, geocoding), gasto sem teto e incidente esperando acontecer. Trate Cost Controls com o mesmo rigor de latencia e disponibilidade.
- **Secrets nunca em config plain.** Provider Config e Secrets sao planos diferentes do painel justamente porque um e versionavel em git e outro nao. Misturar os dois e como tempo regularmente vira vazamento de credencial.
- **Sandbox precisa ser indistinguivel em forma, distinguivel em destino.** O codigo nao muda entre staging e producao; o que muda e qual provider o Resolver escolhe. Forcar `if env=='prod'` no dominio e sinal de que o painel nao esta fazendo o trabalho dele.
- **Documentacao do contrato e parte do contrato.** Port sem descricao de invariantes, erros esperados e semantica de retorno vira folclore — cada Adapter implementa de um jeito sutilmente diferente e os bugs aparecem em producao.
- **Migracao entre providers comeca antes da decisao de migrar.** Se Adapter, ACL e Port estao bem separados desde o inicio, trocar provider e trabalho de semanas. Se estao fundidos, e trabalho de trimestres — e a decisao de migrar passa a ser refem do custo de migracao.

---

## Como este documento e consumido

**Pelo `briefing-ingest`:** quando detecta abstracao na fala do operador (gatilho explicito ou implicito), aplica termos canonicos em negrito na prosa do briefing. Nao expoe a taxonomia ao operador — usa como vocabulario interno para narrar melhor.

**Pelo `briefing-foresight`:** quando o operador pede sugestoes sobre abstracao, cruza este documento com `ABSTRACTION/core/AXES_CATALOG.md` e contexto do projeto, produzindo saida estruturada schema-first sob medida (forma emergente conforme o pedido). Tem acesso a tudo aqui para consulta, devolve apenas o que e relevante.

**Pelas lentes de modelagem (lens-01, lens-12, lens-14, lens-15):** consulta condicionada a gatilho (briefing menciona ou implica abstracao tocando o escopo). Apresenta ao operador o(s) padrao(oes) detectado(s) com fonte da heuristica aplicavel. Human-gate bloqueante: sem aprovacao explicita, NAO modela abstracao. Quando aprovada, modela respeitando as heuristicas consultadas.

---

## Referencias cruzadas

- Catalogo de eixos transversais de abstracao: `_core/ABSTRACTION/core/AXES_CATALOG.md`
- Glossario taxonomico canonico (vocabulario macro): `_core/PRODUCT_TAXONOMY_GLOSSARY.md`
- Modelagem (32 lentes): `_core/MODELING_PORTAL/core/lens-NN-{slug}/{taxonomy,axis-cross}.md` (v1.13.0+ — fonte canonica). Substrato legado `_core/MODELING_FRAMEWORK.md` deprecated em v1.13.0.
- Edge type para genealogia de consulta: `consults_canonical` (definido em `schemas/_graph/edge-schema.md`)
- Skill protocolar: `skills/abstraction-protocol/SKILL.md`
- Meta-schema da saida do foresight: `schemas/briefing/abstraction-output-schema.md`
