---
description: "Executa task de implementacao seguindo o ciclo testes-codigo-verificacao. Aciona impl-orchestrator que coordena frontend/backend enrichment, executor, e reviewer."
argument-hint: "[id da task ou 'next' para proxima task pendente]"
non_user_invocable: false
protocol_skill_role: public_invocable
allowed-tools: [Read, Write, Edit, Glob, Grep, Bash]
---

# /implement — Execucao de Task de Implementacao

## Capacidades da toolchain — confrontadas ANTES do despacho (v1.112.0+)

Canon: `_core/VERIFICATION_CONTRACT.md` + `schemas/sdd/impl-plan-schema.md#toolchain_capabilities`.

Antes de despachar, **rodar o `probe` de cada `toolchain_capabilities[]` do plano** e gravar `status`. O `capability_probe` (v1.75.0) pergunta *"o instrumento existe?"* item a item, na hora de rodar; este passo pergunta antes e no plural: **"a maquina onde isto vai rodar sabe fazer o que este plano PRESSUPOE?"**

- `status: absent` + `absent_impact: blocking` -> **nao despachar**; gravar `blocked_reason: capability_absent`.
- `status: absent` + `absent_impact: degraded` -> despachar, e os `required_by[]` daquela capacidade **NAO contam como verificados**. Eles ficam `inconclusive`, nunca `passed`.
- Silencio nao e uma opcao: um item dado como coberto por instrumento ausente e `capability_absent_silently` (`critical`).

**Medicao que originou o passo:** uma fatia inteira — **43 testes, 7 portoes, 1 QA, 1 revisao** — foi entregue com o detector de corrida **desligado por falta de compilador C**. Tudo verde. Ligado na fatia seguinte, **a primeira coisa que ele achou foi uma corrida real no nucleo**. *Um detector que nao roda nao reprova, e a ausencia nao deixa rastro.*

**E o roteiro de verificacao e reconciliado com o DISCO, nao consigo mesmo.** Todo pacote que tem teste proprio no disco e conferido contra o roteiro; o que estiver fora vira `verification_roster_unreconciled` (`high`). O sintoma desta classe e **a ausencia de uma linha**, e por isso nenhuma leitura a encontra — no caso medido, a arvore ja tinha a disciplina certa noutro lugar e ninguem a aplicou ao script.

## Contexto

O usuario quer implementar uma task especifica ou avancar para a proxima task pendente.

## Instrucoes

0. **Capturar a BASELINE antes da primeira mutacao (v1.125.0+).** Rodar a suite, o typecheck e o lint do alvo e persistir `validation_evidence.baseline{captured_at, passed, failed, skipped, typecheck_ok, lint_by_rule}` **antes de tocar em qualquer arquivo**.

   **Por que aqui e nao depois.** O `/implement` tinha gate de spec-review, de ancora e de fronteira estocastica; **nao tinha gate de estado-anterior**, e o efeito e assimetrico — *quando a suite fica verde, ninguem sente falta do baseline*. Ele so e necessario no momento em que algo falha, **que e exatamente o momento em que nao da mais para colhe-lo**. Medido em 13 tasks: usado quatro vezes, e em duas foi o que impediu uma conclusao errada — duas falhas de eval classificadas como instaveis (e nao como regressao minha) porque havia estado verde anterior; cinco erros de lint atribuidos corretamente ao autor apos comparacao regra a regra contra o commit-base (14 warnings, 0 errors no baseline). *Sem a comparacao, o candidato natural teria sido "isso ja estava aqui" — e teria sido falso.*

   **E o DoD passa a COMPARAR, nunca a afirmar estado absoluto:** `failed == baseline.failed` **e** `skipped <= baseline.skipped`. **A clausula `skipped` e a que importa** — uma suite fica verde marcando testes como skip, e um DoD que so olha `failed` aceita isso silenciosamente. (`validation_evidence` ja carrega as tres colunas desde a v1.75.0, com a doutrina escrita: *"um teste que nao rodou nao e um teste que passou"* — o que faltava era compara-las com o ANTES.)

   Baseline indisponivel (repo sem suite, primeiro commit) e **estado declaravel**: gravar `baseline.captured_at: null` com a razao. O que nao pode e a ausencia ser silenciosa.

   Contrato canonico: `_core/CODE_AS_SUBSTRATE_PROTOCOL.md` §1.

1. Resolver o contexto do projeto lendo `metadata.yaml`.
2. **Active track resolution:** ler `metadata.yaml#active_track` para resolver paths.
3. Interpretar o argumento:
   - **ID da task:** Implementar esta task especifica.
   - **`next`:** Identificar a proxima task pendente (respeitando dependencias) e implementar.
   - **Sem argumento:** Listar tasks prontas para implementacao.
4. **Spec-review blocking gate:** identificar a fatia (`spec_id`) da task selecionada via task-frontmatter ou plano. Verificar se existe relatorio de spec-review da fatia em `reviews/spec-review/{spec_id}.md` (trunk) ou `reviews/branches/{slug}/spec-review/{spec_id}.md` (branch).
   - Se nao existe: **BLOQUEAR** e instruir `/spec-review {spec_id}` (v1.76.0+). Ate a v1.75.0 este gate dizia "recomendado, nao obrigatorio" aqui enquanto o `impl-executor` §0.1 ja **bloqueava** com `spec_review_missing` severidade `critical` — duas metades do mesmo pipeline com contratos opostos, e a mais permissiva era a que o operador lia primeiro. O review mais barato do ciclo era opcional exatamente na fase em que corrigir ainda custa pouco. **Valvula:** override registrado (`OVERRIDE: {justificativa}`, TTL 14 dias, mesma gramatica dos gates) — quem pula, pula por escrito.
   - Se existe e tem `critical` sem override: bloquear `/implement` e listar achados.
   - Se existe e passou: prosseguir.
5. **Anchor status gate** (consumir grafo materializado): consultar `{slug}-brain/_graph/edges.yaml` para validar `status` de cada `anchor_refs[].path` da task (e da spec/plano referenciados). Se snapshot ausente ou defasado, invocar `/brain-map check` antes. Se qualquer anchor_ref da task tem `status: broken`: abortar `/implement` e escalar para usuario corrigir spec/Brain conforme `_core/ANCHOR_RESOLUTION_PROTOCOL.md` Secao 4. Se ha `stale`: avisar `impl-executor` para reabrir destinos antes de codar (escalar para human-gate se afeta o plano).
6. Acionar `impl-orchestrator` com a task selecionada.
7. O orquestrador segue o ciclo:
   - Validar ancoras da task (task → spec → Brain) consultando `_graph/edges.yaml`.
   - Enriquecer contexto via `impl-frontend` ou `impl-backend`.
   - **Rota empirica condicional (v1.43.0+, estendida v1.44.0/v1.45.0/v1.46.0/v1.68.0):** quando a task toca componente agentico/infra (`evaluation_required: true`, ancoras em lens-21/22/13/17, ou edges `empirical_anchor` com `canonical_topic in {harness_design, system_planes, architecture_vision}` canonizados), o executor consulta os contratos de `core/harness/`, `core/system-planes/` e `core/architecture-vision/` + as skills de producao `harness-production-protocol` / `system-planes-production-protocol`. Quando a task tem `devops_required: true` (v1.44.0+), o `impl-devops` materializa a partir de `core/devops/` + `devops-production-protocol`. Quando a task toca superficie sensivel com `core/security/` canonizado (v1.45.0+), o executor consulta os `core/security/{domain}.md` aplicaveis + `security-production-protocol`. Quando a task toca superficie de dados com `core/data-vision/` canonizado (v1.46.0+), o executor consulta os `core/data-vision/{domain}.md` aplicaveis + `_boundary-map.md` + `data-vision-production-protocol` (v1.68.0+ — o repertorio de producao: contratos e evolucao de schema, quality gates de pipeline, instrumentacao e taxonomia de eventos, retencao/tiering e lineage, experimentacao e activation loops; ate v1.67.0 o `/data-vision` nao tinha protocolo proprio — a fronteira segue no `_boundary-map.md`, que mantem a persistencia fisica na Lente 3 e o tracking plan concreto/metodo estatistico na Lente 26, sem re-owna territorio de dono downstream). **Quando a task toca superficie regulada com `core/compliance/` canonizado (v1.68.0+)** — consent, DSR/RTBF, retencao legal, transferencia internacional, texto legal, decisao automatizada, documento fiscal, acessibilidade de fluxo critico —, o executor consulta os `core/compliance/{domain}.md` aplicaveis + `_obligation-register.md` (obrigacoes P0/P1 com regime, evidencia exigida e dono downstream) + `compliance-production-protocol`, materializando o **cumprimento da obrigacao**: compliance owna a obrigacao (o QUE o regime exige), `/security` a mecanica de protecao, `/devops` a mecanica operacional, e a familia F4 do `content-writing-protocol` a autoria do texto legal (human-gate obrigatorio). **Quando a task materializa conteudo escrito (v1.53.0+, generalizado v1.54.0+)** — qualquer artefato cujo valor primario e o TEXTO, lido por humano ou por modelo: as familias F1-F6 do `content-writing-protocol` (F1 transacional/UX — e-mails, push, mensagens de erro, onboarding; F2 model-facing — system prompts, tool descriptions, prompts de guardrail estocastico, rubricas, goldens, simuladores; F3 schema-como-conteudo — descricoes de campo e textos de erro de API; F4 legal — termos/privacidade/consent, com human-gate obrigatorio + disclaimer juridico; F5 suporte — macros, help center, release notes; F6 projeto-especifico, o catch-all da taxonomia aberta) —, o executor (§1.7) consome `content_task_details`/`content_profile` quando presentes (a decupagem ja feita no tempo de spec) e cai na deteccao por superficie quando ausentes, lendo `content-writing-protocol` + as fontes de substancia (`core/product-defense/`, `core/brand/`, `core/harness/` para prompts, Lentes 20/28 para legal, Lente 30 para suporte, Lente 12 para contrato). **Fidelidade de stack (v1.54.0+):** o executor le os ADRs de `gates/stack/` antes de escrever codigo (§1.8) — a stack decidida no Stack Gate **nunca e contradita**: tecnologia de categoria ja decidida nao e trocada (divergencia volta ao gate, nunca se resolve localmente); dependencia de categoria nao decidida vira ADR-local candidato, nunca escolha silenciosa; utilitario trivial e isento.
   - **Rota Storybook (v1.49.0+):** quando o ADR de design tooling do Stack Gate registra `storybook: adopted` e a task toca superficie de UI, o `impl-frontend` entrega o pacote de co-producao (element keys + tokens por secao + estados L3 + `storybook_strategy`) e o **catalogo** de componentes; o `impl-executor` escreve a `.stories` **junto com** cada componente (story-per-component, §2.5) e **monta as paginas a partir do catalogo** (nao re-implementa ad-hoc componente ja catalogado). `/storybook` fica como backfill/auditoria do catalogo.
   - Gerar testes a partir da spec (test-first).
   - **Pre-compromisso antes de medir (v1.75.0+):** quando o instrumento da task pode "nascer verde", o `impl-executor` escreve `task.precommitment` **antes** de rodar qualquer comando — o que o verde precoce significaria (resultado **invalido**, nunca sucesso: **parar**, jamais ajustar a assercao), a saida que alguem razoavel vai propor para nao parar, e por que ela e o defeito. Escrito depois da medicao, vale como racionalizacao do que ja se decidiu.
   - Implementar codigo via `impl-executor`.
   - **Fechar com instrumento, nao com julgamento (v1.75.0+):** no fechamento, o executor **re-executa** os instrumentos dos numeros que a task afirma (`measured_claims[]`, uma vez por task — nunca copiar de run anterior) e **atesta mecanicamente** cada item de DoD (`dod_evidence[]`, com `test -e` para todo artefato que a task declara entregar e `predicate` decidivel para os verificaveis por comando). `validation_evidence` carrega **tres** colunas — `skipped` nunca conta como verde.
   - Revisar via `impl-reviewer` (verifica `art_direction_fidelity_gap` + `frontend_nfr_fidelity_gap` — a11y/web-vitals, §3.9 — no front-end; `storybook_coverage_gap` / `storybook_catalog_bypass` — §3.11 — no catalogo de componentes; `harness_fidelity_gap` / `system_planes_fidelity_gap` / `architecture_vision_fidelity_gap` (v1.50.0+, divergencia silenciosa do desenho macro) / `data_vision_fidelity_gap` em componente agentico/infra/dados; `compliance_fidelity_gap` — §3.8.1, v1.68.0+ — em superficie regulada (consent aplicado, DSR/RTBF propagado, retencao legal, residency; processamento sem base legal onde a obrigacao P0 exige consentimento = bloqueio); `contract_fidelity_gap` — §3.10 — em fronteira de API; `content_fidelity_gap` — §3.13 — na autoria de conteudo escrito, incl. cobertura da decupagem e gate do legal; `stack_fidelity_gap` — §3.15, v1.54.0+ — na identidade da stack: tecnologia de categoria decidida divergente do ADR congelado = `critical`, dependencia de categoria nao decidida sem ADR-local = `high`).
8. Task marcada `done` quando o DoD **do momento da implementacao** e atendido — **v1.93.0+:** so os itens de `definition_of_done[]` com `verifiable_at: implementation` sao portao aqui. Os de `merge`, `release` e `attestation` **continuam existindo e nao sao cobrados nesta fase**: cobra-los aqui os torna impossiveis de fechar honestamente, e o desfecho previsivel e marca-los como atendidos de um jeito que tecnicamente passa e nao significa nada (o mesmo verde vazio que `premise_refuted` existe para evitar). Item `attestation` que **seria mecanizavel** sela obrigacao (`dod_evidence[].seals_obligation`, v1.92.0). Task marcada `done` quando isso vale **e o veredito de `/review` (impl-reviewer) e `aprovado`** — o `impl-orchestrator` e o escritor unico do `status` (ciclo `pending -> in_progress -> done`, task-schema regra 17). Veredito `requer_correcao` devolve a task a `in_progress` com os itens de correcao como checklist (ver passo 7 do orquestrador); `requer_atualizacao_spec` segue a Rota 4.
8-bis. **Passo de fecho: REABRIR a review que gateava (v1.123.0+).** Quando a **ultima** task gateada por um achado fecha, o orquestrador reabre a review que a gateava — `/spec-review --reemit <spec-id>` (ou `/wave-review --reemit <onda>`) — com `reemission_evidence[]` por achado. **E o inverso exato do `blocks_plan`:** o pipeline sabia bloquear a partir de um achado e nao sabia desbloquear a partir do fechamento dele.

   O plugin **ja tinha o diagnostico escrito** — em prosa livre, dentro do proprio artefato afetado: *"o pipeline nao tem passo que RE-EMITA o veredito apos a correcao — a remediacao vive no commit e no plano, e o relatorio (que e o que os gates leem) continua dizendo o estado antigo"*. Nenhum schema o consumia, nenhum detector o levantava. **Um diagnostico correto que vive onde nenhum mecanismo o le e indistinguivel de um diagnostico que ninguem fez.**

   O passo e **sugerido, nunca automatico**: a re-emissao exige evidencia por achado e autoria distinta de quem remediou (`verdict_written_by`), e ambas sao decisoes que so o fluxo orquestrado pode conduzir (`_core/AGENT_INVOCATION_BOUNDARY.md`). O que o orquestrador faz e **nomear a pendencia** — a task fechou, a review continua bloqueando, e o operador tem o comando na mao.

9. **Atualizar progresso da track ativa em `metadata.yaml#tracks` quando fatia completa (v0.12.0+):**
   - **`sdd_progress.deliveries_implemented` NAO e incrementado a mao (v1.34.0+).** E DERIVADO pelo `brain-map` (conta deliveries cujas tasks estao todas `done`, escopado a track ativa) no proximo `rebuild` — NAO fazer `+= 1`. O `impl-orchestrator` apenas marca a task `done` (task-schema regra 17); o brain-map deriva o resto (elimina drift de contadores).
   - `tracks[<active>].current_phase: implementing` (se nao estava).
   - `tracks[<active>].last_activity_at = <agora>`.
   - Se `tracks` ausente em metadata legado: auto-migrar conforme regra 7 do `schemas/project/metadata-schema.md` antes de escrever. **Nao escrever** em campos globais removidos em v0.12.0.
10. **QA gate sugerido pos-DoD (v1.1.0+):** ao concluir a ultima task de uma fatia, sugerir `/qa feature <delivery-id>` como next-step canonico. Recomendado, nao bloqueante:
    - Se a fatia tem cenarios BDD declarados na spec (`scenarios[]` com `priority: critical | high`): sugerir QA enfaticamente.
    - Se a fatia e somente refactor sem mudanca comportamental observavel: sugerir `/qa regression <area>` como alternativa.
    - Mensagem canonica:
      ```
      Fatia <delivery-id> concluida (DoD atendido + impl-review aprovado). Sugerido:
        /qa feature <delivery-id>   # planeja e executa QA estruturado da fatia
        /commit                     # registra a fatia (mensagem proposta com rastreabilidade delivery/task)
      Pular nao bloqueia, mas o ciclo Brain ↔ App fica sem evidencia auditavel (QA) e sem checkpoint (git) ate rodarem.
      ```

## Fecho da fatia: os quatro passos que faltavam (v1.104.0+)

### 1. Acionar o `impl-reviewer` — a regra 17 prendia `done` a um veredito que o fluxo nunca produzia

A regra 17 do `task-schema` condiciona `done` ao veredito do revisor de implementacao. Medido: **0 de 73 tasks** tinham relatorio em `reviews/impl/`. **O fluxo nunca acionava o revisor**, e nao havia como: o passo simplesmente nao existia em lugar nenhum.

Uma regra que prende um estado a um artefato que nada produz tem duas saidas honestas, e o silencio nao e uma delas: **acionar o revisor**, ou **tirar a regra do contrato**. O plugin escolhe a primeira, porque o revisor mede coisas que nenhum outro passo mede (fidelidade a spec, adiamento nao registrado, `enforced_by` em prosa).

**E o orquestrador carimba `verification_last_run` ao rodar os comandos que o revisor le.** O schema do revisor declara *"o orquestrador roda"* — e o prompt do orquestrador tinha **zero mencoes** ao carimbo. Quem ja escreve no Brain e quem carimba; sem isso, `local_adr_unverified` acusa uma lacuna que nao e do ADR, e sim do fluxo.

### 2. `/brain-map rebuild` no fecho — o QA precisa do grafo que o QA vai usar

Medido: **duas fatias consecutivas com ZERO nodes no grafo** no momento do QA (8 tasks / 21 ancoras numa; 9 / 31 na outra). *No QA o grafo e o INSTRUMENTO — e um instrumento que nao ve o objeto reporta ausencia como conformidade.*

O gatilho pertence ao **produtor**, nao ao consumidor, e ele e mecanicamente detectavel: **a ultima task da fatia entrou em `done`**. Deixar o rebuild para o QA e pedir que quem mede providencie o proprio instrumento — e quando ele nao providencia, o resultado nao e erro: e um relatorio limpo sobre um grafo vazio.

### 3. O carteiro do `deferred_work[]`

Medido: uma previsao **correta**, com dono e gatilho declarados, morreu — **o gatilho disparou na task seguinte, e ela nao leu** (zero mencoes ao campo no fluxo do executor).

O `/implement` le o `deferred_work[]` das tasks **das quais esta depende** — a mesma travessia de `depends_on` que ele ja faz para ordenar — e o apresenta como **checklist de entrada**. Nao e uma varredura nova: e uma leitura a mais sobre um conjunto que o passo ja resolve.

> **A classe do defeito e "o registro estava certo e faltava o carteiro"**, e ela ja apareceu tres vezes no plugin em superficies diferentes. A cura e sempre a mesma forma: **quem tem o gatilho na mao le o registro de quem o deixou.**

### 4. `derived_from_tree_at` — "no fecho" significa DEPOIS da ultima mudanca

Medido: um limiar foi re-derivado **duas vezes na mesma fatia** (20 -> 53 -> 56) e a re-derivacao "no fecho" aconteceu **antes** da ultima mudanca de conteudo. O efeito: a injecao de controle **parou de acender** — o numero declarado nao correspondia mais ao corpus, e o teste que deveria falhar sob mutacao passou a nao falhar.

`measured_claims[].derived_from_tree_at` grava o **SHA da arvore** no momento da derivacao. O finding compara com o SHA do fecho: diferentes = a medida precede uma mudanca de conteudo, e precisa ser refeita.

**A doutrina, que vale alem do campo:** *"no fecho" nao e um momento do calendario da sessao — e a posicao **depois da ultima mudanca de conteudo**.* Sem um carimbo que amarre a medida a arvore, "no fecho" e uma intencao, e intencoes nao sao verificaveis.

## Roadmap: destino que existe, ou destino criado (v1.104.0+)

O passo de propagacao manda escrever em `roadmap.md`, e o arquivo **ainda nao foi materializado no projeto**. O template **existe** (`templates/brain/roadmap.md`) desde muito antes — o que faltava era **a instrucao de usa-lo**, e a diferenca importa: o problema nunca foi a ausencia do molde, e sim o passo nao dizer o que fazer quando o destino nao esta la. Medido: **tres agentes improvisaram o MESMO destino errado**, e o destino escolhido era um arquivo de credenciais de 107 kB.

Que os tres tenham convergido nao e coincidencia: diante de um destino ausente, o comportamento razoavel e procurar o arquivo mais parecido, e a semelhanca por nome nao tem relacao com a semelhanca por proposito. **Um destino que nao existe nao produz erro — produz um destino inventado, e ele e plausivel.**

- **Se `roadmap.md` nao existe, criar de `templates/brain/roadmap.md` e prosseguir.** Criar e a acao certa: o passo ja decidiu que a informacao pertence ao roadmap.
- **Nunca escrever num arquivo "parecido".**

## Rotas de Navegacao (SDD_PIPELINE.md)

- **Rota 1:** Task → Spec → Schemas → Modelagens.
- **Rota 2:** Frontend Design System.
- **Rota 3:** Reviewer.
- **Rota 4:** Reverse Propagation (descoberta → atualiza Brain).
- **Rota 5:** Lens Agent (consulta modelagem durante implementacao).
