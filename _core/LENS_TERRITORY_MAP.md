# Mapa de Território das Lentes — artefato DERIVADO (v1.152.0+)

> **NÃO EDITE ESTE ARQUIVO.** Ele é gerado por
> `python3 hooks/derive_lens_territory.py` a partir dos blocos `governs:`
> dos 32 schemas de lente (`schemas/modeling/per-lens/lens-NN-schema.md`),
> que são a **fonte da verdade**. Mesma doutrina do DAG
> (`_core/DAG_DERIVATION_CONTRACT.md`) e da matriz de relação: *no reverse
> writes*. Edição manual é detectada por `--check` como
> `lens_territory_not_derived`.

**Para que serve.** Responde a pergunta que inverte o gatilho do
`sdd-slice` §4.3: em vez de *"a fatia toca uma superfície transversal com
substrato canonizado?"* — que depende de alguém ter canonizado —, a
pergunta passa a ser **"a fatia toca um ARTEFATO que alguma lente
governa?"**, que é derivável do que a fatia escreve.

**A classe é universal; o glob é do projeto.** Este mapa declara *que classe
de artefato* cada lente governa. A tradução classe → caminho vive em
`sdd/substrate.md#territory_map`, sob human-gate, porque um Next+Drizzle e um
Django+Postgres realizam a mesma classe com caminhos diferentes.

**Denominador:** 15 classes, 28 lentes governantes, 4 estratégicas declaradas — 32 de 32.

---

## 1. Classe → lentes governantes (a projeção reversa)

**O gate conta `primary`.** As `secondary` são conselho: dizem quem mais
deveria ser consultado, e nunca satisfazem sozinhas a cobrança — uma fatia
que toca `user_surface` e ancora só a lente de privacidade não olhou para a
superfície.

### `analytics_surface`

| lente | onda | papel | por quê |
|---|---|---|---|
| `lens-26-analytics` | 8 | **primary** | a taxonomia de evento, o experimento e a metrica de produto sao o artefato |
| `lens-05-experience` | 5 | secondary | a jornada e o que a instrumentacao mede; evento sem jornada nao responde nada |
| `lens-28-privacy` | 1 | secondary | rastreamento sem base legal e coleta ilegal com dashboard |

### `delivery_pipeline`

| lente | onda | papel | por quê |
|---|---|---|---|
| `lens-23-platform` | 7 | **primary** | IaC, ambiente e rede sao o artefato |
| `lens-25-release` | 7 | **primary** | o workflow de CI/CD, o canary e o rollback sao o artefato |
| `lens-08-tests` | 8 | secondary | o gate de CI e onde o teste vira condicao de promocao |
| `lens-17-observability` | 6 | secondary | o marcador de deploy e o que liga sintoma a mudanca |

### `domain_model`

| lente | onda | papel | por quê |
|---|---|---|---|
| `lens-01-domain` | 2 | **primary** | o modelo de dominio E o artefato: entidades, agregados e invariantes nascem aqui |
| `lens-04-behavior` | 2 | **primary** | a maquina de estado e a regra de transicao vivem no mesmo artefato do dominio |
| `lens-10-structural` | 4 | secondary | o PIM e o modelo de dominio numa forma processavel |

### `entitlement_surface`

| lente | onda | papel | por quê |
|---|---|---|---|
| `lens-09-variability` | 4 | **primary** | flag, plano e policy sao o artefato: quem pode o que |
| `lens-19-cost` | 7 | secondary | o tier e onde a margem por plano e decidida |

### `event_contract`

| lente | onda | papel | por quê |
|---|---|---|---|
| `lens-11-events` | 2 | **primary** | o evento, seu payload e sua versao sao o artefato |
| `lens-13-orchestration` | 6 | **primary** | a saga e o compensador sao contrato entre passos, com a mesma fisica do evento |
| `lens-26-analytics` | 8 | secondary | evento de produto e evento; o nome e o payload envelhecem igual |

### `external_contract`

| lente | onda | papel | por quê |
|---|---|---|---|
| `lens-12-integrations` | 4 | **primary** | o contrato de API, o adapter e o sandbox sao o artefato |
| `lens-14-coupling` | 3 | secondary | acoplamento a terceiro e acoplamento |

### `human_operation`

| lente | onda | papel | por quê |
|---|---|---|---|
| `lens-27-teams` | 3 | **primary** | o time, a carga cognitiva e o ownership sao o artefato |
| `lens-30-support` | 8 | **primary** | a macro, o runbook e o fluxo de escalacao sao o artefato |
| `lens-13-orchestration` | 6 | secondary | o ponto de HITL e onde a orquestracao devolve a decisao a um humano |

### `model_invocation`

| lente | onda | papel | por quê |
|---|---|---|---|
| `lens-19-cost` | 7 | **primary** | o token e a unidade de custo do produto agentico |
| `lens-21-harness` | 6 | **primary** | o prompt, a tool, o contexto e o eval sao o artefato |
| `lens-16-risks` | 1 | secondary | injecao de prompt e superficie de ataque, nao curiosidade de harness |

### `observability_surface`

| lente | onda | papel | por quê |
|---|---|---|---|
| `lens-17-observability` | 6 | **primary** | SLI, span, metrica e alerta sao o artefato |
| `lens-19-cost` | 7 | secondary | custo sem telemetria e estimativa |
| `lens-30-support` | 8 | secondary | suporte sem sinal descobre o incidente pelo cliente |

### `package_boundary`

| lente | onda | papel | por quê |
|---|---|---|---|
| `lens-10-structural` | 4 | **primary** | a transformacao CIM/PIM/PSM decide onde o codigo gerado e o escrito se separam |
| `lens-14-coupling` | 3 | **primary** | dependencia, blast radius e fronteira de modulo sao o artefato |
| `lens-12-integrations` | 4 | secondary | todo contrato externo e uma fronteira de pacote em disfarce |
| `lens-27-teams` | 3 | secondary | Conway: a fronteira de time vira fronteira de pacote, com ou sem decisao |

### `persistence_schema`

| lente | onda | papel | por quê |
|---|---|---|---|
| `lens-03-data` | 3 | **primary** | schema, migracao, indice e lineage sao o artefato desta lente |
| `lens-01-domain` | 2 | secondary | a entidade precede a tabela; mudanca de agregado reabre o schema |
| `lens-28-privacy` | 1 | secondary | retencao e PII sao decisoes sobre a coluna, nao sobre a prosa |

### `security_surface`

| lente | onda | papel | por quê |
|---|---|---|---|
| `lens-16-risks` | 1 | **primary** | o threat model e o guardrail sao o artefato |
| `lens-20-governance` | 1 | **primary** | a obrigacao regulatoria e o registro de auditoria sao o artefato |
| `lens-28-privacy` | 1 | **primary** | consentimento, base legal e minimizacao sao o artefato |
| `lens-09-variability` | 4 | secondary | entitlement e autorizacao vestida de produto |

### `systems_topology`

| lente | onda | papel | por quê |
|---|---|---|---|
| `lens-22-systems` | 3 | **primary** | o servico, a fila, o cache e a fronteira de rede sao o artefato |
| `lens-14-coupling` | 3 | secondary | a fronteira de pacote restringe a topologia possivel |
| `lens-23-platform` | 7 | secondary | a plataforma materializa a topologia que a Lente 22 desenha |

### `test_harness`

| lente | onda | papel | por quê |
|---|---|---|---|
| `lens-08-tests` | 8 | **primary** | o artefato de teste e o produto desta lente |
| `lens-32-static-code-quality` | 8 | **primary** | a metrica estatica, o threshold e o gate sao o artefato |
| `lens-21-harness` | 6 | secondary | o eval E o teste do estocastico |

### `user_surface`

| lente | onda | papel | por quê |
|---|---|---|---|
| `lens-05-experience` | 5 | **primary** | a jornada atravessa as telas; sem ela a superficie e um conjunto de paginas sem percurso |
| `lens-06-ui-macro` | 5 | **primary** | rota, shell e estrategia de renderizacao sao decisoes sobre o artefato de tela |
| `lens-07-components` | 5 | **primary** | o componente e a unidade fisica da superficie |
| `lens-29-content` | 5 | **primary** | o texto na tela e conteudo, e o CMS e i18n decidem como ele chega la |
| `lens-31-surfaces` | 5 | **primary** | a superficie (web, mobile, extensao, CLI) e o artefato, e cada uma tem ciclo proprio |
| `lens-09-variability` | 4 | secondary | a flag muda o que a tela mostra; superficie sem entitlement mente sobre o acesso |
| `lens-28-privacy` | 1 | secondary | o fluxo de consentimento e uma tela, e ela precisa dizer a verdade |

---

## 2. Lente → classes (a leitura direta)

| lente | onda | governa (primary) | consulta (secondary) |
|---|---|---|---|
| `lens-01-domain` | 2 | `domain_model` | `persistence_schema` |
| `lens-02-requirements` | 0 | — *(estratégica)* | — |
| `lens-03-data` | 3 | `persistence_schema` | — |
| `lens-04-behavior` | 2 | `domain_model` | — |
| `lens-05-experience` | 5 | `user_surface` | `analytics_surface` |
| `lens-06-ui-macro` | 5 | `user_surface` | — |
| `lens-07-components` | 5 | `user_surface` | — |
| `lens-08-tests` | 8 | `test_harness` | `delivery_pipeline` |
| `lens-09-variability` | 4 | `entitlement_surface` | `user_surface`, `security_surface` |
| `lens-10-structural` | 4 | `package_boundary` | `domain_model` |
| `lens-11-events` | 2 | `event_contract` | — |
| `lens-12-integrations` | 4 | `external_contract` | `package_boundary` |
| `lens-13-orchestration` | 6 | `event_contract` | `human_operation` |
| `lens-14-coupling` | 3 | `package_boundary` | `external_contract`, `systems_topology` |
| `lens-15-opportunities` | 0 | — *(estratégica)* | — |
| `lens-16-risks` | 1 | `security_surface` | `model_invocation` |
| `lens-17-observability` | 6 | `observability_surface` | `delivery_pipeline` |
| `lens-18-evolution` | 8 | — *(estratégica)* | — |
| `lens-19-cost` | 7 | `model_invocation` | `observability_surface`, `entitlement_surface` |
| `lens-20-governance` | 1 | `security_surface` | — |
| `lens-21-harness` | 6 | `model_invocation` | `test_harness` |
| `lens-22-systems` | 3 | `systems_topology` | — |
| `lens-23-platform` | 7 | `delivery_pipeline` | `systems_topology` |
| `lens-24-positioning` | 0 | — *(estratégica)* | — |
| `lens-25-release` | 7 | `delivery_pipeline` | — |
| `lens-26-analytics` | 8 | `analytics_surface` | `event_contract` |
| `lens-27-teams` | 3 | `human_operation` | `package_boundary` |
| `lens-28-privacy` | 1 | `security_surface` | `persistence_schema`, `user_surface`, `analytics_surface` |
| `lens-29-content` | 5 | `user_surface` | — |
| `lens-30-support` | 8 | `human_operation` | `observability_surface` |
| `lens-31-surfaces` | 5 | `user_surface` | — |
| `lens-32-static-code-quality` | 8 | `test_harness` | — |

---

## 3. As lentes estratégicas — exclusão DECLARADA, com razão

Estas 4 não governam classe nenhuma, e isso é uma **decisão escrita**, não
uma omissão. *Uma lente ausente do denominador sem razão é indistinguível de
uma lente esquecida* — e as duas têm curas opostas.

- **`lens-02-requirements`** (onda 0) — Requisitos e um eixo TRANSVERSAL, nao um territorio: o NFR incide sobre o artefato de outra lente (latencia e da plataforma, disponibilidade e da topologia). Governar uma classe seria reivindicar o artefato alheio.
- **`lens-15-opportunities`** (onda 0) — Oportunidade e sobre o produto que ainda NAO EXISTE. Um artefato so pertence a esta lente enquanto ninguem o escreveu — e nesse instante ele nao esta no diff de nenhuma fatia.
- **`lens-18-evolution`** (onda 8) — Evolucao governa o TEMPO de um artefato (deprecacao, strangler, sunset), nao o artefato. O territorio dela e a linha do tempo de qualquer classe, o que a torna secundaria em todas e primaria em nenhuma.
- **`lens-24-positioning`** (onda 0) — Posicionamento decide o que o produto E no mercado. Nenhum arquivo do repositorio muda quando ele muda — e essa e a definicao de estar fora do territorio.

