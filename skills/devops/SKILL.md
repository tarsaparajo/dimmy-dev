---
name: devops
description: DevOps & Delivery Architect (v1.44.0+) — analise de senior platform & delivery engineer que le TODO briefing/ + TODO core/ (incluindo core/architecture-vision/, core/harness/ e core/system-planes/ como insumos) e desenha a postura de entrega transversal do projeto (infra, automacao, CI/CD, ambientes, GitOps, tooling, padronizacao, governanca), materializando core/devops/. Membro da familia transversal (apos /data-vision, antes de /compliance). Faz um pre-gate humano D1-D5 de postura de plataforma (D1 arquetipo obrigatorio, bloqueia enrich) + captura de sinais de plataforma nao-vinculantes. Aciona briefing-devops com modos list ou enrich. Suporta --domain=<id> para enriquecimento seletivo, refresh para re-leitura idempotente com reconciliacao pos-Stack-Gate, e sugere /canonize core/devops/ quando estabilizado.
argument-hint: "<list | enrich | enrich --domain=<id> | refresh> + observacoes inline opcionais"
non_user_invocable: false
protocol_skill_role: public_invocable
allowed-tools: [Read, Write, Edit, Glob, Grep, Bash]
---

# /devops — DevOps & Delivery Architect

## Contexto

O operador quer materializar, listar ou enriquecer a **postura de entrega transversal** do projeto — uma analise de **senior platform & delivery engineer** que desenha como o sistema e provisionado, construido, testado, promovido, entregue e operado em producao. Materializacao vai para `core/devops/` no repo root, separado do briefing. Quando estabilizado, pode ser canonizado via `/canonize core/devops/` ganhando sincronia bilateral com o briefing.

Visao **complementar** a `/architecture-vision` (forma macro do sistema), `/harness` (9 dimensoes internas por agente) e `/system-planes` (14 planes externos do sistema): `/devops` **embrulha** os tres — cai por cima do que ja foi destilado no briefing — e cobre a **POSTURA DE ENTREGA ACIONAVEL TRANSVERSAL**: infraestrutura, automacao, CI/CD (ex: GitHub Actions), definicao de tooling, padronizacao e governanca de entrega, topologia de ambientes e GitOps. **Membro da familia transversal** (apos `/data-vision`, antes de `/compliance`; cadeia `/harness -> /system-planes -> /data-vision -> /devops -> /compliance -> /security`). Por design, `/devops` le `core/architecture-vision/` (tecido de infra + espinha de execucao), `core/harness/` (Cross-Cutting CI/CD para artefatos de harness), `core/system-planes/` (planes Operations, Cross-Cutting, Observability) e `core/data-vision/` (retention-intent do dominio data-retention-tiering-intent) como **insumos** — destila a postura de entrega a partir da forma e das fronteiras ja materializadas, sem duplica-las.

Serve **qualquer arquetipo de plataforma**: cloud primitives (AWS/GCP/Azure com IaC completo), PaaS gerenciado (Vercel/Railway/Fly/Supabase), hibrido, ou container platform (K8s/ECS). Desenha com **melhores praticas** (build-once-promote-many, zero ClickOps, OIDC no lugar de chaves long-lived, rollback-first, environment parity) no nivel de **papel ubiquo** — nomes concretos de stack sao **sinais nao-vinculantes** que alimentam o Stack Gate, nao congelamento.

## Instrucoes

1. **Pre-gate humano — 5 decisoes de postura de plataforma (human-gate).** Antes de acionar o agente em modo `enrich`, resolver com o operador as decisoes que a escrita firme exige. **(v1.88.0) O pre-gate e DESTE passo, e so dele.** Ate a v1.87.0 ele estava declarado aqui **e** como passo 4 do fluxo do agente — dois donos: numa execucao rodava duas vezes, noutra **nenhuma**, e a afirmacao de que D1 "bloqueia enrich sem resposta" era prosa sem mecanismo. O mecanismo agora e material: **`platform_archetype_declared: null` e INVALIDO em modo `enrich`** — o artefato materializado sem arquetipo definido e artefato invalido, e o `/readiness` o cobra. Ver `_core/AGENT_INVOCATION_BOUNDARY.md`. Formular como perguntas objetivas com 2-4 opcoes + recomendacao (minerada de `core/architecture-vision/` + `core/system-planes/` + briefing). **Nenhuma congela stack** — congelamento e do Stack Gate.

   - **D1 — Arquetipo de plataforma (OBRIGATORIA, sem default — bloqueia enrich sem resposta):** (a) cloud primitives (AWS/GCP/Azure + IaC completo); (b) PaaS gerenciado (Vercel/Railway/Fly/Supabase — a plataforma opera a infra); (c) hibrido (PaaS para frontend/db + cloud primitives para workers); (d) container platform (K8s/ECS/Fargate).
   - **D2 — Topologia de ambientes e promocao:** (a) dev/prod minimo; (b) dev/staging/prod; (c) + ephemeral/preview por PR.
   - **D3 — Postura de entrega:** (a) continuous deployment trunk-based; (b) continuous delivery com approval gate; (c) release train.
   - **D4 — Postura de IaC/GitOps:** (a) IaC completo + GitOps; (b) IaC parcial + excecao documentada; (c) plataforma gerencia (config-as-code minimo).
   - **D5 — Postura de operacao:** (a) time dedicado/on-call; (b) solo/dev-operado (automacao maxima, superficie operacional minima); (c) managed/terceirizado.

   **Captura, nao pergunta:** avisar o operador que, se ele ja tem stack em mente (nomes concretos de nuvem/ferramenta/plataforma), pode cita-la agora — a citacao vai para o anexo **nao-vinculante** `_platform-signals.md`, ligada ao dominio/papel que instancia, marcada `signal_class: operator_selected` (vira **sugestao primaria do Stack Gate**) ou `mentioned` (entrada ponderada). O corpo permanece neutro. Deixar explicito: **nenhuma dessas respostas congela stack.** O que o operador nao decidir alem de D1, o agente decide pela opcao mais defensavel e destaca.

2. Acionar o agente `briefing-devops`. Interpretar argumentos:
   - **`list`** (sem argumentos extras): materializa apenas o que o briefing efetivamente descreve sobre entrega — sem foresight, sem anti-padroes, **sem pre-gate**. Dominios nao-tocados sao flagged com justificativa.
   - **`enrich`**: **exige pre-gate D1-D5 (D1 obrigatorio)**, depois materializa **estrutura completa** com:
     - 12 DevOps Delivery Domains aplicaveis avaliados (ativos + nao-aplicaveis com justificativa).
     - **Invariantes de entrega** transversais (build-once-promote-many, zero ClickOps, OIDC, rollback-first, environment parity).
     - **Mapa de pipeline** (macro do fluxo de provisionamento -> build -> CI -> CD -> operacao).
     - **Medidas densas** por dominio, cada uma marcada `[declarado|foresight, P0/P1/P2]`.
     - **Anti-padroes** de entrega possiveis neste projeto.
     - **Foresight cirurgico** — gaps fundamentais nao-cravados no briefing, nunca silenciados.
     - **Stack bindings** por dominio quando a plataforma foi declarada nos sinais.
   - **`enrich --domain=<id>`**: enriquecimento seletivo de um dominio (environment-topology-promotion, source-control-delivery-workflow, build-artifacts-registry, ci-quality-gates, cd-gitops-progressive-delivery, iac-provisioning-drift, runtime-platform-scaling, config-secrets-supply-chain, release-observability-incident, developer-experience-golden-paths, data-lifecycle-operations, cost-guardrails-finops).
   - **`refresh`**: re-leitura do briefing + core/ + diff com `core/devops/` existente. Atualiza apenas o que mudou, com human-gate em duas etapas. **Reconciliacao pos-Stack-Gate:** quando ADRs de stack ja fecharam e divergem dos sinais/pre-gate, o diff apresenta a divergencia e propoe alinhar `core/devops/` aos ADRs — o gate prevalece. Nunca destroi customizacoes humanas.

> **O `refresh` RE-EXECUTA as afirmacoes de ausencia antes de acrescentar novas (v1.122.0+).** Hoje ele acrescenta sem reconferir — e uma afirmacao de ausencia nao e um veredito que alguem decidiu: e uma **proposicao sobre o mundo, que envelhece sozinha**. Medido em campo: um documento de postura declarava **seis gaps P0 abertos**; **quatro tinham sido fechados por fatias entregues depois**, e o documento nunca foi reaberto — os seis entraram no `/readiness launch` como `critical` e **bloquearam go-live**, um gate de producao travando por ameacas que o codigo ja havia eliminado. O saldo da re-execucao, na mesma medicao: **de 6 gaps P0 abertos para 1 aberto + 1 parcial, sem uma linha de codigo novo**. Toda afirmacao de ausencia gravada carrega `absence_command`, `absence_measured_at` e `absence_universe_size` — nao para ser re-executada sozinha, mas para que **a proxima leitura possa re-executar em vez de acreditar**. Contrato canonico: `_core/ABSENCE_CLAIM_PROTOCOL.md`.

> **O `refresh` LISTA os nao-apontados, mesmo sem poder promove-los (v1.90.0+).** Quem escreve `pointed_from_anchors[]` e o `/canonize`; o refresh atualiza conteudo e carimbo e passa ao lado. Um arquivo que entrou na pasta **depois** da canonizacao permanece `pointed_from_briefing: false` — invisivel para o grafo, para o indice de drift e para a cobranca de consumo — e pode atravessar um refresh completo sem que nada o mencione (medido: oito arquivos nessa condicao por tres rodadas). O relatorio final do refresh passa a **listar** esses arquivos e a sugerir `/canonize {tema}`. **Sinalizar o que nao se pode corrigir e melhor que silenciar**, e o detector `partial_canonization` (v1.90.0+) cobre o mesmo caso pelo lado do rebuild.

> **O `refresh` mostra PRIMEIRO o que ele apagaria (v1.94.0+).** O diff de refresh comparava a proposta nova contra o artefato existente e apresentava **o que muda** — e um diff assim tem duas metades com riscos **assimetricos**:
>
> | Metade | O que e | Risco |
> |---|---|---|
> | presente na proposta, ausente do artefato | conteudo **novo** | nenhum: o pior caso e ruido |
> | **presente no artefato, ausente da proposta** | conteudo que o refresh **apagaria** | **e a unica metade onde ha perda** |
>
> A segunda e a que o operador precisa ler com atencao, e era a que o formato nao destacava. Ela e apresentada **primeiro**, e cada item vem com a pergunta certa: *"isto ficou de fora porque deixou de valer, ou porque a passada nova nao o encontrou?"* — os dois casos parecem iguais no diff e pedem decisoes opostas.
>
> **Blocos protegidos.** Trechos entre `<!-- humano:inicio -->` e `<!-- humano:fim -->` sao copiados **verbatim** para a versao nova, sempre, sem entrar no diff. Sao a anotacao que o operador acrescentou a mao e que nenhuma passada automatica reproduziria — perde-la e a forma mais desmoralizante de perda, porque foi trabalho **humano** e o refresh a apaga em silencio.
>
> **Snapshot pre-refresh.** Antes de escrever, copiar o estado atual para `core/{tema}/.refresh-backup/{run-id}/`. O custo e uma copia; a alternativa e depender do git ter sido commitado **antes** de uma operacao que o operador rodou justamente porque estava iterando.
>
> **Ordem de reconciliacao (v1.94.0+).** As skills transversais declaram que os substratos sao **materializados independentemente** — e isso e verdade para a **materializacao**, e **falso para o refresh**. Um refresh le insumos (o briefing, outros temas `core/` ja canonizados) e produz conteudo derivado deles: refrescar na ordem errada faz o tema novo herdar o estado **antigo** do insumo, e o resultado parece atualizado porque o carimbo e novo. Antes de refrescar, **verificar o carimbo dos insumos declarados** — insumo mais novo que o ultimo refresh deste tema significa que a ordem importa aqui, e a skill diz qual e.

3. O agente sempre:
   - Faz **Sistematizacao Preview** ao operador antes de gravar (human-gate bloqueante, modo enrich).
   - Aplica **densidade tecnica + verbosidade minima** — cada medida em 1-3 linhas contextualizada ao projeto.
   - Le `skills/devops-delivery-domains/SKILL.md` (protocolar) como fonte da verdade taxonomica + `skills/devops-production-protocol/SKILL.md` (protocolar de producao) para o repertorio de praticas concretas.
   - Le **TODO `core/`** (incluindo `core/architecture-vision/`, `core/harness/`, `core/system-planes/` como insumos) + **TODO `briefing/`**.
   - Marca cada medida `[declarado|foresight, P0/P1/P2]`.
   - **NAO silencia gaps de foresight P0** nao-cravados no briefing.
4. Apos materializacao:
   - Aciona `/brain-map rebuild`.
   - **NAO** canoniza automaticamente. Sugere `/canonize core/devops/`.

## Comandos de exemplo

```
/devops list                                        # listar apenas o que o briefing descreve sobre entrega
/devops enrich                                       # pre-gate D1-D5 + 12 dominios + invariantes + pipeline map + medidas densas + anti-padroes + foresight
/devops enrich --domain=cd-gitops-progressive-delivery  # enriquecer apenas o dominio de CD/GitOps/progressive delivery
/devops refresh                                      # re-leitura idempotente + reconciliacao pos-Stack-Gate + human-gate
```

## Pre-condicoes

- Briefing existe e foi minimamente populado.
- **Recomendado rodar APOS `/harness` e `/system-planes`** — `/devops` os consome como insumos (Cross-Cutting/Operations dos planes; tecido de infra da architecture-vision).
- Recomendado rodar **ANTES de `/compliance` e `/security`** (a varredura regulatoria le o desenho de entrega para dizer o que o regime exige dele; a passada de seguranca cobre esse mesmo desenho) e **ANTES de `/readiness`/modelagem**.
- Em modo `enrich`: pre-gate D1 (arquetipo de plataforma) respondido.
- `metadata.yaml#active_track` resolvivel.
- Em modo `refresh`: `core/devops/` deve existir previamente.

## Pos-condicoes

- Pasta `{repo-root}/core/devops/` materializada com estrutura canonica **FLAT** (sem subpastas, exceto subpasta opcional `domains/{id}/` quando dominio muito denso):
  - `README.md` (visao geral + dominios aplicaveis + arquetipo de plataforma + resumo D1-D5).
  - 4 docs globais:
    - `_decisions-pre-gate.md` (registro D1-D5: pergunta, opcoes, escolha, racional, quem decidiu).
    - `_platform-signals.md` (sinais de stack nao-vinculantes com `signal_class` — consumidos pelo Stack Gate).
    - `_delivery-invariants.md` (invariantes de entrega transversais + anti-padroes cross-domain).
    - `_pipeline-map.md` (mapa macro do fluxo de entrega — Mermaid LAZY).
  - 1 doc tematico por dominio aplicavel: `{domain}.md` (medidas densas marcadas `[declarado|foresight, P0/P1/P2]` + secao Stack bindings quando plataforma declarada).
  - Subpasta opcional `domains/{id}/` apenas quando um dominio for muito denso.
- Grafo materializado atualizado via `/brain-map rebuild`.
- `metadata.yaml` last_activity_at atualizado.

## Distincao canonica vs /architecture-vision, /harness e /system-planes

| Aspecto | `/architecture-vision` | `/harness` | `/system-planes` | `/devops` |
|---------|------------------------|-----------|------------------|-----------|
| Foco | Forma macro do sistema | Dimensoes internas de UM agente | Fronteiras externas do SISTEMA | Postura de ENTREGA ACIONAVEL TRANSVERSAL |
| Catalogo canonico | 9 dim x 14 planes por BC | 9 Harness Dimensions | 14 Integration Planes | 12 DevOps Delivery Domains |
| Unidade de materializacao | `core/architecture-vision/` | `core/harness/agents/{id}/` | `core/system-planes/planes/{id}/` | `core/devops/{domain}.md` |
| Skill protocolar | `architecture-vision-narrative` | `harness-9-dimensions` | `harness-integration-planes` | `devops-delivery-domains` + `devops-production-protocol` |
| Consome | `core/product-vision/` | — | — | `core/architecture-vision/` + `core/harness/` + `core/system-planes/` como insumos |
| Lente 1a consumidora | — (upstream) | 21 (Harness) | 22+ (Systems) | 23 (Platform) + 25 (Release) |
| Posicao no pipeline | pre-briefing, pos product-vision | pos-briefing | pos-briefing | pos-data-vision, pre-compliance |

## Posicao no pipeline

```
… /harness -> /system-planes -> /data-vision -> /devops -> /compliance -> /security -> /readiness -> modelagem
```

Posicao **soft** (recomendado, **nao-bloqueante**). `/readiness` emite o finding `devops_architecture_not_materialized` com severidade **medium** quando o projeto tem superficie de deploy nao-trivial e `core/devops/` esta ausente — sinaliza, mas nao trava a transicao. O `_platform-signals.md` canonizado e consumido pelo Stack Gate (Onda 7-8) como sinal (`operator_selected` = sugestao primaria; `mentioned` = entrada ponderada).

## Referencias

- Agente acionado: `agents/briefing/briefing-devops.md`.
- Skill protocolar canonica (fonte da verdade taxonomica): `skills/devops-delivery-domains/SKILL.md`.
- Skill protocolar de producao (repertorio de praticas concretas): `skills/devops-production-protocol/SKILL.md`.
- Skills irmas (familia transversal): `skills/architecture-vision/SKILL.md` + `skills/harness/SKILL.md` + `skills/system-planes/SKILL.md` + `skills/data-vision/SKILL.md` + `skills/compliance/SKILL.md` + `skills/security/SKILL.md`.
- Skill irma (canonizacao): `skills/canonize/SKILL.md`.
- Agente de implementacao parceiro: `agents/implementing/impl-devops.md` (materializa IaC/pipelines/ambientes na fase de implementacao).
- Lentes consumidoras primarias: Lente 23 (Platform) + Lente 25 (Release). Tambem consumida por Lentes 17 (Observability), 19 (Cost), 13 (Orchestration), 22 (Systems), 32 (Static Code Quality).

ARGUMENTS: $ARGUMENTS

## Modo `verify` (v1.102.0+) — READ-ONLY

`/devops verify` percorre **toda** medida marcada `foresight` do catalogo materializado e confronta a afirmacao de ausencia com o corpus de insumo. Efeito unico: gravar `absence_checked_against[]` por medida. **Nao propoe, nao materializa, nao muta o corpo.**

**O defeito que ele fecha:** toda medida `foresight` afirma um fato sobre o corpus — *"isto nao esta la"* — e era **a unica classe de afirmacao do plugin sem verificacao**. Um `foresight` falso nao produz apenas uma proposta redundante: ele vira **gap canonico**, e priorizado, e a modelagem trabalha para fechar o que ja estava fechado — produzindo um segundo artefato sobre o mesmo assunto, que e pior que nenhum.

**Por que modo proprio e nao passo do `enrich`:** `enrich` **acrescenta** o que falta; `verify` **subtrai** o que nao faltava. Empilhadas na mesma invocacao, a segunda e lida atraves da primeira.

**Varredura completa, nunca amostral.** Medido no mesmo corpus: amostragem por suspeita deu **67%** de falsos, varredura completa deu **29%**. Quem amostra por suspeita amostra exatamente onde suspeita — a taxa da amostra **nao e** a taxa do conjunto, e a projecao esta errada por construcao.

**Termo-prova especifico, nunca generico** — a mesma disciplina do passo 4.5 do `/gate-stack`, pelo mesmo motivo aritmetico: falso negativo manda conferir a mao e custa pouco; falso positivo produz **cobertura fantasma** (a busca acende, ninguem confere, e a ausencia e declarada sobre uma verificacao que nao verificou nada).

**Saida:** o total percorrido ao lado das parcelas — *"N medidas, N verificadas, M refutadas"*. Sem o total, *"nenhuma refutada"* sobre uma varredura que nao rodou e **o mesmo texto** de um catalogo impecavel (`_core/EMPTY_EXTRACTION_INVARIANT.md`).

## `liveness_beyond_process` — o que prova que o processo AVANCA (v1.125.0+)

**Uma politica de reinicio prova que o processo EXISTE. Nada no schema provava que ele AVANCA.**

Medido: um servico com politica de reinicio ficou **dezenove horas de pe**, dezessete delas sem fazer nada — a goroutine principal bloqueada ha 1120 minutos. **A politica nunca disparou, porque o processo nao morreu.**

E a assimetria vale registrar, porque ela engana: **sem o deadlock, o mesmo defeito de base teria produzido uma saida limpa** — o servico encerraria, o orquestrador o reiniciaria, e o sintoma seria *"reinicia de vez em quando"* em vez de *"parou ha dezessete horas"*.

> *Um deadlock e pior que um crash exatamente por isso: o crash e visivel e tem cura automatica; o deadlock nao tem nenhum dos dois.*

No dominio de runtime, um campo:

```yaml
liveness_beyond_process:
  kind: heartbeat | healthcheck | progress_counter | none
  what_it_proves: string      # "o processo avanca", nao "o processo existe"
  silence_threshold: string
```

**`none` e resposta valida e visivel.** O que nao pode acontecer e **a ausencia ser silenciosa** — porque a politica de reinicio *parece* cobrir liveness, e cobre so metade dela.

Contrato: `_core/CODE_AS_SUBSTRATE_PROTOCOL.md` §8.
