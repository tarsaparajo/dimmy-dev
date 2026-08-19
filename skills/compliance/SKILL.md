---
name: compliance
description: Regulatory & Compliance Posture Designer (v1.68.0+) — analise de senior regulatory & compliance strategist que le TODO briefing/ + TODO core/ (product-vision, architecture-vision, harness, system-planes, data-vision, devops, brand/wireframes como insumos) e varre tudo que e compliance-relevante, materializando core/compliance/ com 12 Compliance Domains applicability-gated + mapa de regimes + registro de obrigacoes com dono downstream. Membro da familia transversal (apos /devops, antes de /security). Faz pre-gate leve C1-C3 de postura regulatoria (nao-bloqueante). Descreve a OBRIGACAO (o QUE o regime exige); a mecanica de protecao e do /security, o lar de modelagem e a Lente 20 (Governance). Aciona briefing-compliance com modos list ou enrich. Suporta --domain=<id> para enriquecimento seletivo, refresh para re-leitura idempotente, e sugere /canonize core/compliance/ quando estabilizado.
argument-hint: "<list | enrich | enrich --domain=<id> | refresh> + observacoes inline opcionais"
non_user_invocable: false
protocol_skill_role: public_invocable
allowed-tools: [Read, Write, Edit, Glob, Grep, Bash]
---

# /compliance — Regulatory & Compliance Posture Designer

## Contexto

O operador quer materializar, listar ou enriquecer a **postura regulatoria transversal** do projeto — uma analise de **senior regulatory & compliance strategist** que responde, na altitude do briefing, a pergunta que nenhuma outra capacidade responde inteira: *quais regimes incidem sobre este produto, que deveres concretos cada um cria, em que prazo, com que evidencia, e quem materializa cada dever.* Materializacao vai para `core/compliance/` no repo root, separado do briefing. Quando estabilizado, pode ser canonizado via `/canonize core/compliance/` ganhando sincronia bilateral com o briefing.

Esta capacidade e uma **varredura**, nao um checklist: ela le tudo que ja foi projetado antes (visao de produto, arquitetura, harness, planes, classes de dado, postura de entrega, marca e telas) e passa por cima procurando **tudo que precisa ser descrito e narrado em conformidade** — para que, quando as lentes da modelagem passarem, nada de compliance passe despercebido. Roda apos `/devops` e antes de `/security` (cadeia `/harness -> /system-planes -> /data-vision -> /devops -> /compliance -> /security`), porque precisa do sistema ja desenhado para dizer o que a lei exige dele, e porque a passada adversarial de seguranca que vem depois **herda** as jurisdicoes e regimes capturados aqui.

**Doutrina de fronteira (v1.68.0 — reversao formal do folding de compliance da v1.45.0).** `/compliance` descreve **a OBRIGACAO** (o QUE cada regime exige do produto). O `/security`, no Domain 11 re-escopado, implementa **a MECANICA de protecao** (o COMO de proteger: enforcement tecnico de consent, sanitizacao, isolamento, propagacao de apagamento, tamper-evidence) — e passa a consumir `core/compliance/` como insumo. A **Lente 20 (Governance, Onda 1)** permanece o **lar de MODELAGEM** da conformidade (controle -> requisito de framework, RACI, cadencia de auditoria, prova auditavel), agora com `core/compliance/` como fonte **primaria** e `core/security/` Domain 11 como **secundaria**. A **autoria** do texto legal (termos, politica de privacidade, copy de consentimento) e da familia **F4** do `content-writing-protocol`, com human-gate obrigatorio. O `/strategic-map` "compliance map" segue como camada estrategica agnostica ao projeto. Racional completo da reversao em `skills/compliance-domains/SKILL.md` §1.1.

**Nao e aconselhamento juridico.** Esta capacidade produz o mapa de deveres na altitude de engenharia de produto, para que um juridico humano valide — nunca no lugar dele. Todo artefato materializado carrega esse aviso.

## Instrucoes

1. **Pre-gate humano leve — 3 decisoes de postura regulatoria (human-gate NAO-bloqueante).** Antes de acionar o agente em modo `enrich`, capturar 3 decisoes com o operador — **"captura, nao pergunta"** (defaults + recomendacao minerada de `metadata.yaml#product_locales` + briefing + `core/`; o que o operador nao decidir, o agente decide pela opcao mais defensavel e destaca). Nenhuma bloqueia o enrich; nenhuma congela stack.

   - **C1 — Jurisdicoes e mercados-alvo:** jurisdicoes incidentes (minerado de `product_locales` + publico-alvo real + sede da operacao + onde o dado repousa) e setor de atuacao. Alimenta o Domain (1) e o `_regime-map.md`. **Reciprocidade:** quando `core/security/_posture-decisions.md` (S1) ja existe, C1 e minerado de la — nao se pergunta duas vezes.
   - **C2 — Postura de regime:** (a) **minimo legal** (cumprir o exigivel, sem antecipar); (b) **padrao de mercado** (o que pares do setor praticam); (c) **industria regulada** (postura evidencia-first, conformidade demonstravel por construcao). Calibra a intensidade de todos os dominios.
   - **C3 — Ambicao de evidencia/auditabilidade:** (a) **registro basico**; (b) **trilha auditavel** dos eventos regulados; (c) **certification-ready** (SOC2/ISO). Calibra o Domain (4) e ativa o Domain (12).

2. Acionar o agente `briefing-compliance`. Interpretar argumentos:
   - **`list`** (sem extras): materializa apenas o que o briefing efetivamente descreve sobre conformidade — sem foresight, sem anti-padroes, **sem pre-gate**. Dominios nao-tocados sao flagged com justificativa.
   - **`enrich`**: pre-gate C1-C3, depois materializa **estrutura completa** com: 12 Compliance Domains applicability-gated; **mapa de regimes** (`_regime-map.md` — regime x jurisdicao x aplicabilidade x dominios x gatilho, incluindo os avaliados e NAO incidentes com justificativa e o horizonte regulatorio); **registro de obrigacoes** (`_obligation-register.md` — cada dever com prioridade, status, **dono downstream obrigatorio** e evidencia exigida); obrigacoes densas `[declarado|foresight, P0/P1/P2]`; anti-padroes; foresight cirurgico; stack bindings por dominio quando a stack esta declarada.
   - **`enrich --domain=<id>`**: enriquecimento seletivo de um dominio (regulatory-landscape-jurisdictions, privacy-data-protection-regimes, cross-border-transfer-residency, records-evidence-audit-trail, third-party-processors-dpa, accessibility-inclusion, consumer-protection-commerce, sector-financial-payments, sector-health, ai-governance-algorithmic-accountability, tax-fiscal-invoicing, certifications-attestations).
   - **`refresh`**: re-leitura do briefing + core/ + diff com `core/compliance/` existente. Atualiza apenas o que mudou, com human-gate em duas etapas. Nunca destroi customizacoes humanas. **Reentrada canonica em evolucao:** feature nova frequentemente ativa um dominio antes nao-aplicavel (pagamento -> `sector-financial-payments`; decisao automatizada -> `ai-governance-algorithmic-accountability`; novo mercado -> novas jurisdicoes).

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
   - Aplica **densidade tecnica + verbosidade minima** — cada obrigacao em 1-3 linhas contextualizada ao projeto.
   - Le `skills/compliance-domains/SKILL.md` (protocolar) como fonte da verdade taxonomica + `skills/compliance-production-protocol/SKILL.md` (protocolar de producao, conjunto coeso) para densidade acionavel.
   - Le **TODO `core/`** (product-vision, architecture-vision, harness, system-planes, data-vision, devops, brand/wireframes e engines empiricas) + **TODO `briefing/`** — a varredura e o ponto.
   - Marca cada obrigacao `[declarado|foresight, P0/P1/P2]` e atribui **dono downstream obrigatorio** — obrigacao sem dono e lacuna, nao registro.
   - **NAO silencia gaps de foresight P0** nao-cravados no briefing — tipicamente um regime setorial inteiro que ninguem tinha visto incidir.
4. Apos materializacao:
   - Aciona `/brain-map rebuild`.
   - **NAO** canoniza automaticamente. Sugere `/canonize core/compliance/`.

## Comandos de exemplo

```
/compliance list                                       # listar apenas o que o briefing descreve sobre conformidade
/compliance enrich                                     # pre-gate C1-C3 + 12 dominios + regime map + obligation register + anti-padroes + foresight
/compliance enrich --domain=ai-governance-algorithmic-accountability   # enriquecer apenas o dominio de governanca de IA
/compliance refresh                                    # re-leitura idempotente + human-gate em duas etapas
```

## Pre-condicoes

- Briefing existe e foi minimamente populado.
- **Recomendado rodar APOS `/harness`, `/system-planes`, `/data-vision` e `/devops`** — `/compliance` os consome como insumos (as classes de dado do data-vision dizem sobre o que a obrigacao incide; a postura de entrega do devops diz onde o dado repousa; harness e planes dizem onde a decisao automatizada e a fronteira externa vivem).
- **Recomendado rodar ANTES de `/security`** — o pre-gate S1 do `/security` minera as jurisdicoes e regimes daqui, e o Domain 11 do `security-domains` consome o `_obligation-register.md` para saber quais deveres instanciar em mecanica de protecao.
- Recomendado rodar **ANTES de `/readiness`/modelagem**.
- `metadata.yaml#active_track` resolvivel.
- Em modo `refresh`: `core/compliance/` deve existir previamente.

## Pos-condicoes

- Pasta `{repo-root}/core/compliance/` materializada com estrutura canonica **FLAT** (sem subpastas, exceto subpasta opcional `domains/{id}/` quando dominio muito denso):
  - `README.md` (visao geral + tabela de dominios aplicaveis/nao-aplicaveis + arquetipo regulatorio + resumo C1-C3 + insumos transversais consumidos + fronteiras).
  - 4 docs com `domain_id: null` — o `README.md` acima + os 3 frameworks globais `_`-prefixados (`_posture-decisions.md` so em enrich):
    - `_posture-decisions.md` (registro do pre-gate leve C1-C3: jurisdicoes/mercados, postura de regime, ambicao de evidencia).
    - `_regime-map.md` (matriz regime x jurisdicao x aplicabilidade x dominios x gatilho + regimes avaliados e nao incidentes + horizonte regulatorio).
    - `_obligation-register.md` (registro cross-domain: obrigacao, regime, dominio, prioridade, status, **dono downstream**, evidencia exigida + destaque de P0 + foresight-gaps P0).
  - 1 doc tematico por dominio aplicavel: `{domain}.md` (obrigacoes densas marcadas `[declarado|foresight, P0/P1/P2]` + secao Stack bindings quando stack declarada).
  - Subpasta opcional `domains/{id}/` apenas quando um dominio for muito denso.
- Grafo materializado atualizado via `/brain-map rebuild`.
- `metadata.yaml` last_activity_at atualizado.

## Distincao canonica vs /security e Lente 20

| Aspecto | `/compliance` | `/security` | Lente 20 (Governance) |
|---------|---------------|-------------|------------------------|
| Objeto | **A OBRIGACAO** — o QUE o regime exige | **A MECANICA de protecao** — o COMO proteger | **A MODELAGEM** — controle -> requisito, RACI, prova |
| Altitude | Briefing (pre-modelagem) | Briefing (pre-modelagem) | Modelagem (Onda 1) |
| Catalogo canonico | 12 Compliance Domains | 12 Security Domains | frameworks (LGPD/GDPR/SOC2/ISO-27001...) |
| Unidade | `core/compliance/{domain}.md` | `core/security/{domain}.md` | `modeling/wave-1/lens-20-governance.md` |
| Skill protocolar | `compliance-domains` + `compliance-production-protocol` | `security-domains` + `security-production-protocol` | Portal da Lente 20 |
| Relacao | insumo do `/security` (S1 + Domain 11) | consome `core/compliance/` | consome `core/compliance/` (primaria) + `core/security/` D11 (secundaria) |
| Saida-chave | registro de obrigacoes com dono downstream | threat model + medidas de protecao | mapa de controle + RACI + cadencia de auditoria |

Fronteiras adjacentes: a **autoria** do texto legal e da familia **F4** do `content-writing-protocol` (human-gate obrigatorio); a **mecanica operacional** (regiao de infra, backup/DR, jobs de retencao) e do `/devops`; as **classes de dado** sobre as quais o dever incide sao do `/data-vision`; o mapa de regulacoes reusavel entre verticais e do `/strategic-map`.

## Posicao no pipeline

```
… /harness -> /system-planes -> /data-vision -> /devops -> /compliance -> /security -> /readiness -> modelagem
```

Posicao **soft** (recomendado, **nao-bloqueante**). `/readiness` emite o finding `compliance_posture_not_materialized` com severidade **medium** quando o projeto tem superficie regulatoria nao-trivial (dado pessoal multi-jurisdicao, setor regulado, decisao automatizada, comercio/consumidor, acessibilidade legal, receita tributavel) e `core/compliance/` esta ausente — sinaliza, mas nao trava a transicao.

## Referencias

- Agente acionado: `agents/briefing/briefing-compliance.md`.
- Skill protocolar canonica (fonte da verdade taxonomica): `skills/compliance-domains/SKILL.md`.
- Skill protocolar de producao (repertorio do como cumprir): `skills/compliance-production-protocol/SKILL.md`.
- Skills irmas (familia transversal): `skills/harness/SKILL.md` + `skills/system-planes/SKILL.md` + `skills/data-vision/SKILL.md` + `skills/devops/SKILL.md` + `skills/security/SKILL.md`.
- Skill irma (canonizacao): `skills/canonize/SKILL.md`.
- Skill irma (autoria do texto legal — familia F4): `skills/content-writing-protocol/SKILL.md`.
- Lente consumidora primaria: Lente 20 (Governance, Onda 1) — o lar de modelagem da conformidade. Tambem consumida por Lentes 28 (Privacy), 16 (Risks), 3 (Data), 26 (Analytics), 29 (Content).

ARGUMENTS: $ARGUMENTS

## Modo `verify` (v1.102.0+) — READ-ONLY

`/compliance verify` percorre **toda** medida marcada `foresight` do catalogo materializado e confronta a afirmacao de ausencia com o corpus de insumo. Efeito unico: gravar `absence_checked_against[]` por medida. **Nao propoe, nao materializa, nao muta o corpo.**

**O defeito que ele fecha:** toda medida `foresight` afirma um fato sobre o corpus — *"isto nao esta la"* — e era **a unica classe de afirmacao do plugin sem verificacao**. Um `foresight` falso nao produz apenas uma proposta redundante: ele vira **gap canonico**, e priorizado, e a modelagem trabalha para fechar o que ja estava fechado — produzindo um segundo artefato sobre o mesmo assunto, que e pior que nenhum.

**Por que modo proprio e nao passo do `enrich`:** `enrich` **acrescenta** o que falta; `verify` **subtrai** o que nao faltava. Empilhadas na mesma invocacao, a segunda e lida atraves da primeira.

**Varredura completa, nunca amostral.** Medido no mesmo corpus: amostragem por suspeita deu **67%** de falsos, varredura completa deu **29%**. Quem amostra por suspeita amostra exatamente onde suspeita — a taxa da amostra **nao e** a taxa do conjunto, e a projecao esta errada por construcao.

**Termo-prova especifico, nunca generico** — a mesma disciplina do passo 4.5 do `/gate-stack`, pelo mesmo motivo aritmetico: falso negativo manda conferir a mao e custa pouco; falso positivo produz **cobertura fantasma** (a busca acende, ninguem confere, e a ausencia e declarada sobre uma verificacao que nao verificou nada).

**Saida:** o total percorrido ao lado das parcelas — *"N medidas, N verificadas, M refutadas"*. Sem o total, *"nenhuma refutada"* sobre uma varredura que nao rodou e **o mesmo texto** de um catalogo impecavel (`_core/EMPTY_EXTRACTION_INVARIANT.md`).
