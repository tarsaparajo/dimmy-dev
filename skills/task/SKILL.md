---
description: "Decompoem fatia em tasks de implementacao. Gera tasks individuais com ancoras para specs, schemas, e artefatos do Brain."
argument-hint: "[nome ou id da fatia, ou 'next' para proxima task pendente]"
non_user_invocable: false
protocol_skill_role: public_invocable
allowed-tools: [Read, Write, Edit, Glob, Grep, Bash]
---

# /task — Decomposicao em Tasks

## Delivery Decomposition Gate — MUDOU DE CASA na v1.138.0

**A doutrina deste gate vivia aqui, e este era o lugar errado.** O `/task` roda **duas fases depois** do recorte, **por fatia** — o momento que decide a forma de toda a fase seguinte estava documentado na skill que so existe **depois** que a forma ja foi decidida. E enquanto isso `delivery_map[]` nao tinha produtor nenhum.

**O gate agora e executavel:** `/decompose` (`skills/delivery-decompose/SKILL.md`, agente `delivery-distiller`, schema `schemas/sdd/delivery-decomposition-schema.md`). Ele varre a modelagem, enumera as unidades entregaveis, recorta em `F1..Fn` sob human-gate e **escreve** `delivery_map[]`, `task_flag_matrix[]`, `subsystem[]` e `slice_id_convention`.

**O que o `/task` faz com isso agora:** consome. As quatro decisoes chegam **decididas** do mapa, e o `/task` as le em vez de as inferir:

1. **`delivery_map`** — quantas fatias, com que fronteira, em que ordem, e **por que ESTA fronteira e nao a vizinha**.
2. **`task_flag_matrix[]`** — as flags **uma a uma**. Medido: `evaluation_required` era verdadeiro para **1 de 13** unidades sob **um escalar global**. *Um flag global que vale para 1/13 nao e um default: e uma afirmacao errada sobre 12 unidades.*
3. **`subsystem[]`** — a lista, nao o primeiro item. Medido: **1 entrega cobre 3 subsistemas**, e o campo era singular.
4. **`slice_id_convention`** — `F{n}`, conferido contra a tabela de prefixos ocupados (`S`/`D`/`V`/`C`). Ver `schemas/sdd/delivery-cut-schema.md`.

## `writes_to[]` confrontado com o DISCO (v1.119.0+)

Antes de gravar, **confrontar cada path de `writes_to[]` e `reconciles[]` com o filesystem**. Medido: **7 falhas de territorio**, e **3 delas eram mecanicamente detectaveis**:

| Confronto | O que pega |
|---|---|
| `test -e <path>` no diretorio pai | path para diretorio que nao existe |
| dry-run do cruzador de territorio | interseccao com task paralela |
| `include[]` dos runners de teste | arquivo declarado que **nenhum runner alcanca** |

**`reconciles[]` NAO entra na revisao de escopo, e entra na serializacao.** Territorio proprio e territorio reconciliado tem tratamentos diferentes: sem a distincao, **toda reconciliacao legitima parece violacao de escopo** — e o unico jeito de prosseguir e inflar o `writes_to[]`, que apaga a distincao que ele existe para fazer. Medido: a ausencia do campo **parou uma task**, com commit de parada, sobre **66 testes em 8 arquivos**.

## `scope_conflict` do plano — o gate de fronteira (v1.151.0+)

Canon: `schemas/sdd/impl-plan-schema.md` §2 + `skills/plan/SKILL.md` §"A fronteira de arquitetura".

O `/plan` **registra** o confronto entre o `writes_to[]` de cada fatia interna e as regras de fronteira do projeto; ele nao bloqueia. **Quem recusa avancar e o `/task`** — e a razao e de custo: registrar e barato no momento em que o plano e escrito, e decompor em tasks um plano que a fronteira ja recusou e produzir trabalho que a primeira compilacao vai desfazer.

**O gate, em modo decomposicao:** para cada `internal_slices[]` da fatia sendo decomposta, ler `scope_verified_against` e `scope_conflict`.

| Estado | Leitura | Acao |
|---|---|---|
| `scope_verified_against: null` | o projeto **nao declara** arquivo de regra de fronteira | prosseguir; nao ha o que confrontar |
| `verified != null`, `conflict: null` | a regra foi consultada e **concordou** | prosseguir |
| `verified != null`, `conflict != null` | a regra foi consultada e **discordou** | **BLOQUEAR** — `internal_slice_scope_conflict` (`high`) |
| campos **ausentes** | ninguem olhou | avisar `internal_slice_scope_unverified` (`low`) e prosseguir |

**A quarta linha e a que importa desenhar direito.** Campo ausente nao pode bloquear: os planos escritos antes da v1.151.0 nao tinham onde declarar isto — os dois campos viviam **fora do item de lista**, e nenhum plano real poderia te-los preenchido na posicao certa. Bloquear por ausencia converteria uma divida historica em parede, que e o oposto do que o `PRODUCER_BEFORE_CONSUMER_INVARIANT` manda fazer com corpus legado: **date-gate, nao muro**.

**Valvula:** override registrado (`OVERRIDE: {justificativa}`, TTL 14 dias, mesma gramatica dos demais gates). Quem decide contra a fronteira decide **por escrito** — e o registro e o que permite descobrir, depois, se a fronteira e que estava errada.

## Capacidades da toolchain — confrontadas ANTES do despacho (v1.112.0+)

Canon: `_core/VERIFICATION_CONTRACT.md` + `schemas/sdd/impl-plan-schema.md#toolchain_capabilities`.

Antes de despachar, **rodar o `probe` de cada `toolchain_capabilities[]` do plano** e gravar `status`. O `capability_probe` (v1.75.0) pergunta *"o instrumento existe?"* item a item, na hora de rodar; este passo pergunta antes e no plural: **"a maquina onde isto vai rodar sabe fazer o que este plano PRESSUPOE?"**

- `status: absent` + `absent_impact: blocking` -> **nao despachar**; gravar `blocked_reason: capability_absent`.
- `status: absent` + `absent_impact: degraded` -> despachar, e os `required_by[]` daquela capacidade **NAO contam como verificados**. Eles ficam `inconclusive`, nunca `passed`.
- Silencio nao e uma opcao: um item dado como coberto por instrumento ausente e `capability_absent_silently` (`critical`).

**Medicao que originou o passo:** uma fatia inteira — **43 testes, 7 portoes, 1 QA, 1 revisao** — foi entregue com o detector de corrida **desligado por falta de compilador C**. Tudo verde. Ligado na fatia seguinte, **a primeira coisa que ele achou foi uma corrida real no nucleo**. *Um detector que nao roda nao reprova, e a ausencia nao deixa rastro.*

**E o roteiro de verificacao e reconciliado com o DISCO, nao consigo mesmo.** Todo pacote que tem teste proprio no disco e conferido contra o roteiro; o que estiver fora vira `verification_roster_unreconciled` (`high`). O sintoma desta classe e **a ausencia de uma linha**, e por isso nenhuma leitura a encontra — no caso medido, a arvore ja tinha a disciplina certa noutro lugar e ninguem a aplicou ao script.

## Contexto

O usuario quer decompor uma fatia em tasks de implementacao ou visualizar/avancar tasks existentes.

## Comando de verificacao: escrever, RODAR, e so entao entregar (v1.104.0+)

**Medido: de oito comandos de verificacao escritos por uma execucao, cinco estavam quebrados; noutra, sete de quatorze.** As causas nao sao exoticas — sao as tres que qualquer um comete e nenhuma revisao de leitura pega:

1. **`2>/dev/null` engolindo o erro** — o comando falha, a saida some, e o exit code se perde na cadeia de pipes. **Ele "passa".**
2. **Consulta estruturada sobre o shape errado** — o extrator devolve vazio porque o caminho de chave nao existe, e vazio e indistinguivel de *"nao ha ocorrencias"*, que e exatamente o resultado que a verificacao esperava.
3. **Busca cega a diretorios ocultos** — a ferramenta ignora `.`-dirs por padrao, e parte do corpus **nunca foi visitada**.

Nos tres casos o comando **devolve o resultado da conformidade**. Um comando de verificacao quebrado nao e neutro: ele e uma **prova falsa a favor**.

**A regra:** o `/task` **executa** cada comando que escreve, e registra `exit_code` + as primeiras linhas da saida. **Comando que nao roda nao e entregue.** O custo e uma execucao por comando; o retorno e nao entregar prova falsa.

## O EIXO da varredura e a FORMA, nunca a palavra (v1.104.0+)

**Medido:** uma varredura que deveria devolver **vazio** devolveu **72 arquivos**, porque o padrao `-i 'cover'` casa `disCOVERy`. O comando estava sintaticamente perfeito e semanticamente sem relacao com a pergunta.

**A escolha do padrao e pela forma do que se procura, e as formas sao poucas:**

| A pergunta e sobre | O padrao ancora em |
|---|---|
| um simbolo | delimitador de palavra + o simbolo **exato** |
| uma invocacao | o nome **mais** o parentese/argumento que a caracteriza |
| um caminho | a barra e a extensao, nunca o nome solto |
| um numero | o literal **com** a unidade ou o campo que o carrega |

**E todo comando negativo precisa de um controle POSITIVO com a forma vizinha.** Se a varredura deve devolver zero, ela precisa ser acompanhada de uma que devolva **algo conhecido** — senao *"zero ocorrencias"* e indistinguivel de *"o padrao nao casa nada, nem o que deveria"*. O controle e uma linha, e e a unica coisa que separa uma prova de uma tautologia.

## O caminho de FALHA e o que precisa da saida (v1.104.0+)

Um helper de gate que envolve o comando em `>/dev/null 2>&1` produz, na falha, **exatamente uma linha**: `FAIL (1)`. Toda a informacao que explicaria o que quebrou — a assercao, o arquivo, a linha, a diferenca esperada/obtida — foi descartada **pelo proprio mecanismo que existe para reportar**.

A inversao e o ponto: o silenciamento faz sentido no caminho de **sucesso** (dezenas de gates verdes nao precisam encher a tela) e e exatamente onde ele **nao** custa nada. No caminho de falha ele custa tudo, e o resultado e que o operador roda o comando de novo, a mao, para ver o que o gate ja tinha visto.

**Capturar sempre; imprimir no caminho de falha.** Em silencio so o verde.

## Serializacao de comando: aspas simples ou bloco literal (v1.104.0+)

**`\b` dentro de aspas duplas em YAML vira o byte de backspace (0x08), sem erro e sem aviso.** O comando gravado fica com um caractere de controle no lugar do delimitador de palavra; a busca nao casa nada; e a varredura negativa devolve **"0 ocorrencias"** — que e, exatamente, o sinal da conformidade que ela deveria provar.

- Campo que carrega comando usa **aspas simples** ou **bloco literal** (`|`), nunca aspas duplas.
- **Validacao mecanica:** recusar qualquer byte de controle `0x00-0x1F` (exceto `\n` e `\t`) em campo de comando. E uma checagem de um caractere por byte, e ela pega **toda** a familia (`\b`, `\f`, `\v`, `\a`), nao so o caso que doeu.

## Coordenadas literais apodrecem por construcao (v1.104.0+)

`arquivo:linha` entre tasks **irmas do mesmo DAG** morre por construcao: a task A edita o arquivo, e a coordenada que a task B carrega passa a apontar para outra linha. Nao e um risco — e uma certeza, e ela se realiza dentro da mesma sessao.

- **Derivar** a coordenada (ancora de secao, nome de simbolo, marcador estavel), **ou**
- declarar **`territory_overlap`** entre as tasks que compartilham arquivo, para que a segunda releia antes de editar.

O `/task` **recusa** coordenada literal em arquivo que outra task da mesma decomposicao tambem toca.

## Predicados irmaos contraditorios (v1.104.0+)

Uma task pode ter um predicado **negativo** — *"a varredura X deve voltar vazia"* — que exige vazio **exatamente o que o gate de uma task irma exige preenchido**. As duas passam isoladamente e **nao podem passar juntas**, e a decomposicao que as criou nao tinha como notar: cada task foi escrita corretamente contra a sua propria fatia.

Na decomposicao, o `/task` confere **colisao negativo x positivo** sobre o mesmo alvo. Quando existe, ha duas saidas legitimas — ordenar (a negativa antes da que preenche) ou reescrever a negativa com o escopo certo — e **nenhuma delas e descobrir isso na execucao**.

## Instrucoes

1. Resolver o contexto do projeto lendo `metadata.yaml`.
2. **Active track resolution:** ler `metadata.yaml#active_track` para resolver paths.
3. Interpretar o argumento:
   - **Nome/id da fatia:** Decompor esta fatia em tasks.
   - **`next`:** Mostrar a proxima task pendente para implementacao.
   - **Sem argumento:** Listar tasks pendentes de todas as fatias.
4. **Spec-review blocking gate (apenas em modo decomposicao):** verificar se existe relatorio de spec-review para a fatia em `reviews/spec-review/{spec_id}.md` (trunk) ou `reviews/branches/{slug}/spec-review/{spec_id}.md` (branch).
   - Se nao existe: **BLOQUEAR** e instruir `/spec-review {spec_id}` (v1.76.0+). Ate a v1.75.0 este gate dizia "recomendado, nao obrigatorio" aqui enquanto o `impl-executor` §0.1 ja **bloqueava** com `spec_review_missing` severidade `critical` — duas metades do mesmo pipeline com contratos opostos, e a mais permissiva era a que o operador lia primeiro. O review mais barato do ciclo era opcional exatamente na fase em que corrigir ainda custa pouco. **Valvula:** override registrado (`OVERRIDE: {justificativa}`, TTL 14 dias, mesma gramatica dos gates) — quem pula, pula por escrito.
   - Se existe e tem `critical` sem override: bloquear decomposicao e listar achados.
   - Se existe e passou: prosseguir.
5. **Anchor status gate (apenas em modo decomposicao):** consultar `{slug}-brain/_graph/edges.yaml` para validar `status` de cada `anchor_refs[].path` da spec. Se snapshot ausente ou defasado, invocar `/brain-map check` antes (rebuild se diff). Se algum `anchor_ref` tem `status: broken`: bloquear decomposicao — task nao pode herdar ancora quebrada conforme `_core/ANCHOR_RESOLUTION_PROTOCOL.md` Secao 4.
5.1. **Gate de fronteira de arquitetura (apenas em modo decomposicao, v1.151.0+):** ler `internal_slices[]` do `impl-plan.md` da fatia. Bloquear quando alguma fatia interna tem `scope_verified_against != null` **e** `scope_conflict != null`, nomeando a fatia, o caminho e a regra violada. Campos ausentes avisam (`internal_slice_scope_unverified`, `low`) e nao bloqueiam — e a divida dos planos anteriores a v1.151.0, quando os campos ainda estavam declarados fora do item de lista. Valvula: `OVERRIDE: {justificativa}`, TTL 14 dias.
6. Se decompondo:
   - Acionar `sdd-planner` em modo task-decomposition.
   - Cada task inclui: descricao, ancoras (spec, schema, artefatos do Brain), dependencias, DoD.
   - Ancoras usam typed anchor_refs: domain, behavior, event, data, nfr, contract, adr, privacy, threat.
   - Gravar tasks em `{slug}-brain/sdd/deliveries/{delivery-id}/tasks/` (trunk) ou `{slug}-brain/sdd/branches/{slug}/deliveries/{delivery-id}/tasks/` (branch).
   - **Back-link reverso automatico** (conforme `_core/ANCHOR_RESOLUTION_PROTOCOL.md` Secao 13): apos gerar todas as tasks, invocar `/brain-map reverse-link-only` uma vez para back-fillar `consumers[]` nos artefatos-alvo (spec, plano, lentes, ADRs, contratos). Idempotente.
7. Se listando/avancando:
   - Ler tasks existentes e mostrar status.
8. **Atualizar progresso da track ativa em `metadata.yaml#tracks` (apenas em modo decomposicao — v0.12.0+):**
   - `tracks[<active>].current_phase: sdd` (se nao estava).
   - `tracks[<active>].last_activity_at = <agora>`.
   - Se `tracks` ausente em metadata legado: auto-migrar conforme regra 7 do `schemas/project/metadata-schema.md` antes de escrever. **Nao escrever** em campos globais removidos em v0.12.0.
