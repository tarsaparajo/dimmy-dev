# ABSTRACTION_FORESIGHT_PROTOCOL — Protocolo do Gate Ondular de Abstracao (v1.11.0+, multi-plataforma v1.12.0+)

**Tipo:** Protocolo canonico de decisao de produto sobre abstracao.
**Consumidores primarios:** `abstraction-foresight` (agente), skill `/abstraction-foresight`, `decision-axes-gate` (le `abstraction-decisions.md` como input).
**Consumidores secundarios:** lentes `lens-01-domain`, `lens-12-integrations`, `lens-14-coupling`, `lens-15-opportunities` (passo 4.5 — preservado de v1.10.0).
**Companheiros:** `_core/ABSTRACTION/core/TAXONOMY.md`, `_core/ABSTRACTION/core/AXES_CATALOG.md`, e refinamentos por plataforma em `_core/ABSTRACTION/{platform}/` (v1.12.0+ — backend-saas, mobile, browser-extension, desktop-native, cli-tool, embedded-iot).
**Indice do portal:** `_core/ABSTRACTION/README.md`.

---

## Roteamento condicional por superficie detectada (v1.12.0+)

Abstracao em **plataformas diferentes** tem vocabulario, padroes, anti-padroes e heuristicas distintos. Backend SaaS tem Provider Registry administravel via UI; mobile tem Remote Config envelopado; extension tem Manifest V3 + permissions; CLI tem POSIX compliance + pipes; embedded tem HAL + RTOS + OTA. O `core/` e generico de verdade; refinamentos vivem em `{platform}/`.

**Regra de consulta canonica:**

1. **Sempre carregar:** `_core/ABSTRACTION/core/TAXONOMY.md` + `_core/ABSTRACTION/core/AXES_CATALOG.md`.
2. **Carregar condicionalmente por superficie detectada via `metadata.yaml`:**

| Sinal | Adicionar |
|-------|-----------|
| `client_surfaces` contem `web` OU `applications.backend.services` nao vazio OU produto e SaaS | `backend-saas/` |
| `client_surfaces` contem `mobile`/`ios`/`android` OU briefing menciona "app mobile" | `mobile/` |
| `client_surfaces` contem `extension` OU briefing menciona "Chrome extension" | `browser-extension/` |
| `client_surfaces` contem `desktop` OU briefing menciona "Electron" / "Tauri" | `desktop-native/` |
| `client_surfaces` contem `cli` OU briefing menciona "CLI" / "linha de comando" | `cli-tool/` |
| `client_surfaces` contem `embedded`/`iot`/`firmware` OU briefing menciona "dispositivo IoT" | `embedded-iot/` |

**Produtos multi-superficie:** carregam multiplos `{platform}/` simultaneamente. Agente cruza eixos cross-platform para detectar **conflitos** (ex.: backend planeja Provider Registry administravel mas mobile nao planeja Remote Config para sincronizar -> drift entre superficies).

Detalhamento completo em `_core/ABSTRACTION/README.md`.

---

## Filosofia

Abstracao em produto e **decisao estrategica que precede a modelagem tecnica**. Decidir abstrair pagamento (trocar provider trocavel) muda os eixos do DAG da lens-12-integrations e da lens-14-coupling — passa a haver eixo real "estrategia de Resolver + Policy" no DAG, que sem decisao de abstracao seria hipotese estranha.

Por isso, abstracao tem **momento proprio no fluxo**: o **Abstraction Foresight Gate**, que roda **antes** do DAG da onda que materializaria aquela abstracao. Sequencia:

```
Briefing pronto
   |
   v
[gate ondular] Abstraction Foresight Gate da Onda N
   - Detecta abstracao no briefing: explicita | quase-explicita | implicita | estrategica-recomendada.
   - Apresenta ao operador via schema-first (forma emergente).
   - Operador decide: abstrair X, Y, Z; nao abstrair W.
   - Output: abstraction-decisions.md (na onda N, na track ativa).
   |
   v
DAG da Onda N
   - Le abstraction-decisions.md como input.
   - Eixos das lentes incorporam abstracoes decididas.
   |
   v
Lentes da Onda N
   - Consultam portal por lente (taxonomy + axis-cross).
   - Lentes "tocadas por decisao de abstracao" consultam tambem ABSTRACTION/core/TAXONOMY.md + ABSTRACTION/core/AXES_CATALOG.md (passo 4.5).
```

**Diferenca fundamental vs. v1.10.0:** no v1.10.0, a deteccao de abstracao acontecia dentro de cada lente (passo 4.5) e gerava decisao reativa. Em v1.11.0, a deteccao acontece **antes da onda** como gate proativo, e a decisao alimenta o DAG. O passo 4.5 dentro da lente continua existindo (preservado) mas agora le `abstraction-decisions.md` como insumo, em vez de partir do zero.

---

## Quando rodar

O Abstraction Foresight Gate **NAO roda para todas as ondas**. Roda **antes das ondas que materializam abstracao**:

| Onda | Foco do gate | Camadas / eixos tipicos |
|------|--------------|-------------------------|
| **0 — Enquadramento** | Posicionamento de platform play (Capability Catalog estrategico) | Capability, Provider, Tenant, Pricing (eixos macro) |
| **2 — Nucleo semantico** | Domain / Module / Bounded Context / ACL como decisao de fronteira | Domain, Capability, Module, ACL |
| **3 — Estrutura sistemica** | Sistemas externos como providers trocaveis; Tenant Abstraction explicita | Provider, Tenant, External System, Data Schema |
| **4 — Compor com variabilidade** | Feature Flag, Policy, Variability, MDA como abstracao formal | Feature, Policy, Schema/Data, Workflow |
| **6 — Execucao** | Orchestrator, Broker, Event como cidadaos primarios | Workflow, Event, Execution |
| **7 — Plataforma e custo** | Environment Abstraction, Resource Abstraction, Pricing Abstraction | Environment, Resource, Pricing |

Ondas 1, 5 e 8 tipicamente **nao tem gate de abstracao proprio** — sao ondas que herdam decisoes de abstracao das ondas anteriores. Operador pode forcar gate em qualquer onda se quiser.

**Skill `/abstraction-foresight {N}`** (analogo a `/dag {N}`) — opcional, mas recomendado antes das ondas listadas acima.

---

## Modos de deteccao

O agente `abstraction-foresight` classifica cada candidato a abstracao em quatro niveis:

| Nivel | Definicao | Acao do agente |
|-------|-----------|----------------|
| **Explicita** | Briefing diz literalmente "abstracao", "provider trocavel", "feature flag", "multi-tenant", "policy engine", "saga", "broker", etc. | Apresentar com confianca alta. Recomendar "modelar com abstracao explicita". |
| **Quase-explicita** | Briefing descreve dor que abstracao resolveria, sem usar termo canonico ("se um dia mudar de fornecedor"; "cada cliente tem seu plano"). | Apresentar com confianca media. Sugerir abstracao com racional + trade-offs. |
| **Implicita** | Briefing nao toca a abstracao, mas o dominio descrito tipicamente exige ela (ex.: pagamento multi-pais sem mencionar Provider Abstraction). | Apresentar como sugestao com base em arquetipo. Pedir confirmacao explicita. |
| **Estrategica-recomendada** | Briefing nao implica abstracao, mas a abstracao **abriria optionality** (platform play, expansao). | Apresentar como oportunidade. Marcar claramente como sugestao do plugin, nao requerimento. |

**Heuristicas de freio (do ABSTRACTION/core/TAXONOMY.md heuristicas 1-2):**
- Nao abstrair antes do segundo provider real.
- Subdominios Core raramente justificam Provider trocavel.

Heuristicas sao **guarda-corpo declarado**, nao bloqueio — operador decide.

---

## Output schema-first emergente

O agente produz saida estruturada **schema-first**, com forma emergente conforme contexto do briefing (mesma postura do `briefing-foresight` em v1.10.0). Invariantes de `schemas/briefing/abstraction-output-schema.md` aplicam-se integralmente. Esta saida e **ferramenta de decisao para o operador**, nao o output final do gate.

Apos a decisao humana, o agente grava o output canonico do gate em `abstraction-decisions.md`.

---

## Artefato canonico do gate — `abstraction-decisions.md`

Path resolvido pela track ativa:
- **Trunk:** `{slug}-brain/modeling/wave-{N}/abstraction-decisions.md`
- **Branch:** `{slug}-brain/modeling/branches/{NNN}-{slug}/wave-{N}/abstraction-decisions.md`

Schema: `schemas/modeling/abstraction-decisions-schema.md`.

Estrutura canonica (resumo):

```yaml
---
id: "abstraction-decisions-wave-{N}"
type: abstraction-decisions
wave: {N}
status: completed
created_at: "{ISO-8601}"
project_slug: "{slug}"
active_track:
  type: trunk | branch
  branch_slug: null | "{slug}"
sources:
  - path: "briefing/briefing.md"
    type: briefing
consumers: []  # populado por brain-map quando DAG e lentes ancorarem
---

# Abstraction Foresight — Onda {N}

## Contexto consumido
- Briefing: ...
- Ondas anteriores: ...
- Gates fechados: ...

## Decisoes

### Abstracao: {Nome canonico} ({Provider | Tenant | Feature | ...})
- **Nivel de deteccao:** explicita | quase-explicita | implicita | estrategica-recomendada
- **Decisao:** modelar | adiar | descartar
- **Lentes tocadas:** [lens-12, lens-14, ...]
- **Eixos do DAG impactados:** [...] (sugestao de eixos novos para o DAG)
- **Racional:** ...
- **Trade-offs:** ...
- **Heuristicas aplicadas:** ...
- **Decidido em:** {ISO-8601}
```

---

## Integracao com o DAG

O `decision-axes-gate` (DAG agent), ao rodar para a onda N, **le `abstraction-decisions.md` da onda N** como input estruturado adicional. Decisoes com `outcome: modeled` viram **eixos do DAG** sob a lente correspondente.

Exemplo: se `abstraction-decisions-wave-2.md` declara "Provider Abstraction em pagamento — modelar", o DAG da Onda 2 ganha eixo novo na lens-01-domain: "estrategia de fronteira com vendor externo (ACL obrigatoria / ACL leve / sem ACL)". Esse eixo nao existia na lista canonica do `DECISION_AXES_BY_LENS.md` — e **eixo derivado de decisao de abstracao**.

Eixos derivados sao marcados no `_dag.md` com `axis_source: abstraction-decisions-wave-N` — auditoria.

---

## Integracao com as lentes

Lentes da onda N, no passo 4.5 (preservado de v1.10.0), agora:

1. Le `abstraction-decisions.md` da onda N (se existir).
2. Filtra decisoes que tocam o escopo da lente.
3. Para cada decisao `modeled`, consulta `ABSTRACTION/core/TAXONOMY.md` + `ABSTRACTION/core/AXES_CATALOG.md` para vocabulario canonico.
4. Modela a abstracao na lente respeitando as heuristicas.
5. Declara edges `consults_canonical` apontando para `ABSTRACTION/core/TAXONOMY.md` + `ABSTRACTION/core/AXES_CATALOG.md` (com `consultation_kind: abstraction_modeling`).

Lentes nao decidem mais "se abstrai" — a decisao ja foi tomada no gate. Lentes apenas **materializam** a decisao.

---

## Branches e modo "Phase 2"

**Modo branch:** mesmo padrao do DAG — gate roda na branch quando branch tem ondas reabertas. Path da branch.

**Phase 2 pos-Stack Gate:** gate de abstracao roda novamente apos Stack Gate apenas se Stack Gate revelar mudanca em decisao de abstracao (ex.: stack escolhida nao suporta abstracao decidida; ou abre novas abstracoes — ex.: Edge Computing como Environment Abstraction nova). Operador decide se roda.

---

## Edges no grafo

Toda decisao gerada pelo gate produz edges:

1. **Edge `consults_canonical`** de `abstraction-decisions.md` -> `_core/ABSTRACTION/core/TAXONOMY.md` (`consultation_kind: abstraction_decision_gate`).
2. **Edge `consults_canonical`** de `abstraction-decisions.md` -> `_core/ABSTRACTION/core/AXES_CATALOG.md` (`consultation_kind: abstraction_decision_gate`).
3. **Edges `derived_from`** de cada lente que materializa abstracao -> `abstraction-decisions.md` (lente deriva da decisao).

Brain-map materializa automaticamente. Auditavel via `reverse_index[abstraction-decisions-wave-N]`.

---

## Cuidados

- **Nao decidir por conta propria.** Operador decide. Agente propoe.
- **Nao modelar abstracao.** Gate apenas decide; modelagem fica nas lentes.
- **Nao re-abrir decisoes ja tomadas em ondas anteriores.** Gate de Onda 4 nao re-discute Provider Abstraction ja decidida em Onda 2 — apenas considera o efeito cascata.
- **Honra P1.** Decisao de produto e do operador. Heuristicas sao guarda-corpo, nao bloqueio.

---

## Referencias cruzadas

- Taxonomia detalhada: `_core/ABSTRACTION/core/TAXONOMY.md`
- Catalogo de eixos transversais: `_core/ABSTRACTION/core/AXES_CATALOG.md`
- Skill: `skills/abstraction-foresight/SKILL.md`
- Agente: `agents/modeling/abstraction-foresight.md`
- Schema do artefato: `schemas/modeling/abstraction-decisions-schema.md`
- Meta-schema da saida schema-first: `schemas/briefing/abstraction-output-schema.md`
- Edge type: `consults_canonical` (`schemas/_graph/edge-schema.md`)
- DAG agent: `agents/modeling/decision-axes-gate.md`
