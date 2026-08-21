---
description: "Canoniza artefato(s) core/{tema}/ no briefing — marca pointed_from_briefing: true, sistematiza preview da narrativa para o briefing, atualiza tabela viva em parts/, materializa edges empirical_anchor via brain-map. Inclui renomeacao on-canonization quando engine canonical foi declarada no briefing. Alias canonico de /ingest --from-core com vocabulario mais intuitivo."
argument-hint: "[<tema> | core/<tema>/ ... (lista, v1.89.0+)] [--stamp-at <versao>] [--pointer-only]"
non_user_invocable: false
protocol_skill_role: public_invocable
allowed-tools: [Read, Write, Edit, Glob, Grep, Bash]
---

# /canonize — Canonizar artefato core/ no briefing

> **Historico de renomeacao:** este comando se chamava `/canonizar` em v1.13.0–v1.14.0. Foi renomeado para `/canonize` em v1.15.0 para conformar com a Convencao de Idioma do Plugin (Nivel 1 — identificadores tecnicos em ingles, declarada em `_core/PLUGIN_BRIEFING/parts/01-fundacao.md`). O nome `/canonizar` foi mantido como stub de transicao em v1.15.0 e **removido definitivamente em v1.18.0**. Use apenas `/canonize`.

## Contexto

Operador validou empiricamente um artefato em `{repo-root}/core/{tema}/` e quer **apontar no briefing** para que vire fonte canonica da verdade empirica das lentes da modelagem.

Este comando substitui semanticamente `/ingest --from-core` com vocabulario mais intuitivo (operador pensa em "canonizar" naturalmente). **Preserva** `/ingest --from-core` como alias historico funcional para nao quebrar fluxos existentes.

## Argumentos

### Forma 1 — Canonizar tema inteiro

```bash
/canonize partner-discovery
/canonize discovery-engine
/canonize pricing-experiments
```

Canoniza todos artefatos sob `core/{tema}/` em uma unica sessao. Util quando operador finalizou validacao do tema completo.

### Forma 1-bis — Canonizar uma CADEIA de temas acoplados (v1.89.0+)

```bash
/canonize core/brand/ core/wireframes/ core/art-direction/
/canonize --stamp-at 0.12.0 core/harness/ core/system-planes/
```

**Um preview, um bump, um carimbo.** Os temas do grupo de Design sao canonicamente uma **cadeia acoplada** — a propria skill os lista juntos num bloco de quatro comandos, e `/art-direction` tem `core/wireframes/` e `core/brand/03-brand-decisions.md` como **pre-condicao dura**. Mesmo assim, ate a v1.88.0 `/canonize` aceitava **um tema por invocacao**, e cada invocacao era uma ingestao com bump proprio.

**A consequencia era medida e inevitavel:** canonizar tres temas acoplados produzia **setenta linhas de drift criadas pela propria canonizacao**, e so o ultimo ato ficava em paridade — porque cada bump deixava os temas ja carimbados um passo atras. **O estado imediatamente posterior a uma canonizacao correta e completa nunca era limpo**, e nao havia como limpa-lo sem recarimbar temas que nao mudaram, que e a definicao de mentir no carimbo. Quanto mais acoplada a cadeia, pior: com quatro temas seriam tres em drift em vez de dois.

Com a lista, a semantica passa a ser a que a decisao de fato tem — **uma so**: um unico preview (a narrativa consolidada dos N temas), um unico bump (PATCH, pela regra do apontamento canonico), e **todos os N temas carimbados na versao final**. O `--stamp-at <versao>` cobre o caso em que a cadeia ja foi canonizada em atos separados e o operador quer reconcilia-la **declarando a intencao**, em vez de deixa-la inferida.

**Invariante:** os temas da lista sao canonizados **atomicamente** — ou todos, ou nenhum. Um preview parcialmente aprovado nao grava metade da cadeia.

### Forma 2 — Canonizar artefato especifico

```bash
/canonize partner-discovery/07-linkedin/pipeline.md
/canonize pricing-experiments/_decisions-log.md
```

Canoniza apenas o artefato especifico. Util quando operador quer canonizacao granular.

## Comportamento

### Passo 1 — Resolver target

Capturar argumento, distinguir entre `{tema}` (canonizar pasta inteira) e `{tema}/{artefato.md}` (canonizar artefato especifico).

Verificar que target existe em `{repo-root}/core/`. Se nao existir, abortar com mensagem clara.

### Passo 1.2 — Active Track Resolution (v1.69.0+, Canonize 360)

> Conforme `_core/ACTIVE_TRACK_RESOLUTION.md` §4.8.1. Ate v1.68.0 este passo nao existia: a skill assumia trunk como pre-condicao documental, sem verificar. Agora a track resolve o **alvo do apontamento** — o artefato `core/` permanece global em ambos os casos.

1. Ler `{brain}/metadata.yaml#active_track`. Se ausente, auto-migrar para `{ type: trunk }` e avisar (o `briefing-ingest` acionado no Passo 2 e write-enabled e faz a mesma resolucao).

2. **`type=trunk`** — comportamento historico, inalterado. O apontamento vai para `briefing/parts/<part>.md`; `pointed_from_anchors[]` recebe paths sem prefixo de branch.

3. **`type=branch`** — anunciar ao operador, antes de qualquer escrita:

   > **Canonizacao em branch `{slug}`.** O artefato `core/{tema}/` permanece **global** (nao ha copia por branch). O **apontamento canonico** sera gravado em `briefing/branches/{NNN}-{slug}/branch-briefing.md`, e a versao bumpada e a do **proprio branch-briefing** — o briefing do trunk permanece intocado. No merge da branch, o `evolving-router` (§8.1bis) apresenta este apontamento para **promocao ao trunk sob human-gate**; no abandono, ele e revertido. As lentes desta branch ja consomem o substrato como canonizado; para o trunk, so apos a promocao.

   Registrar o efeito em `branch-manifest.md#impact.transversal_reruns[]` para o substrato correspondente (criando a entrada quando o `/canonize` for a primeira operacao da branch sobre ele):
   - `canonized_in_branch: true`
   - `canonical_anchors[]` — os paths gravados, no formato `briefing/branches/{NNN}-{slug}/...#secao`
   - `canonization_promotion: pending`

4. **Invariante preservado:** nunca escrever no trunk a partir de uma branch. A unica escrita de trunk originada de branch e a promocao do §8.1bis do `evolving-router`, que roda no fluxo de merge — nao aqui.

### Passo 1.5 — Pre-check de maturidade (canonization_premature, v1.65.0)

**O sinal MUDOU na v1.89.0 — o anterior acertava 100% da populacao que deveria deixar passar.** O pre-check emitia quando `enrichment_status` **nao** era `canonized`/`stable`. Mas o enum e `listed_only | fully_enriched | canonized`, e **`fully_enriched` e o estado TERMINAL pre-canonizacao**: por construcao, todo tema pronto para ser canonizado carrega exatamente esse valor, e `canonized` so existe *depois* do ato. O alerta disparava, portanto, sobre precisamente a populacao que ele existia para nao incomodar, e **nunca distinguia um tema maduro de um imaturo**. Medido: **oito ocorrencias consecutivas** num unico projeto, seis pela mesma razao estrutural. Um alerta com taxa de acerto de 100% sobre a populacao pretendida nao e controle: e liturgia — e ensina o operador a reconhecer sem ler, que e o custo real, porque na nona vez um aviso verdadeiro passaria despercebido.

**O sinal novo mede ESTABILIDADE, que e o que o check quer saber.** Emitir `canonization_premature` (severidade `medium`, **nao-bloqueante**) quando **ambas** as condicoes valem:

1. `briefing_version_at_creation == briefing_version_at_last_update` — o tema **nunca foi revisitado** desde que nasceu; e
2. o carimbo e **recente** (`last_updated_at` a menos de 24h) — foi escrito agora, na mesma sessao.

As duas juntas descrevem o que o check procura: um substrato **escrito na hora e canonizado em seguida**, sem nenhuma passada de amadurecimento. Um tema que atravessou dois ou mais bumps do briefing **estabilizou**, qualquer que seja o `enrichment_status` dele. Mensagem: "Este substrato nasceu nesta sessao e nao passou por nenhuma revisao desde entao; rode `/{topic} enrich` mais uma vez, ou confirme para prosseguir." Prossegue com ack do operador.

**A lista de topicos do parentese tambem estava fora de sincronia.** Ela nomeava harness, system-planes, security, devops, data-vision, compliance e architecture-vision, e **omitia `brand_identity`, `wireframes` e `art_direction`** — que tambem carregam `enrichment_status`. O check acertava esses tres por acidente de implementacao, nao por especificacao. Com o sinal novo a lista deixa de importar: `briefing_version_at_creation`/`_at_last_update` e `last_updated_at` sao campos do **header canonico**, presentes em todo artefato `core/`, entao o check vale uniformemente — inclusive para `empirical_proof`/`freeform`/tribunais/council, que antes nao disparavam por nao terem `enrichment_status`.

### Passo 2 — Reusar fluxo do briefing-ingest --from-core

Acionar agente `briefing-ingest` em modo `--from-core` com:

- Target = `{tema}` ou `{tema}/{artefato.md}`
- Source = `/canonize` (em vez de `/ingest --from-core`) — apenas para telemetria

Fluxo internal do `briefing-ingest --from-core`:

1. Le artefatos em `core/{tema}/`
2. Sistematiza preview da narrativa para o briefing (passo 4.5 do briefing-ingest)
3. Apresenta para operador aprovar
4. Apos aprovacao, grava no briefing + bloco "Apontamento Canonico para `core/{tema}/`"
5. Marca `pointed_from_briefing: true` nos headers dos artefatos (via Edit)
5-bis. **(v1.81.0+) Reconcilia o CORPO na MESMA operacao.** Ate a v1.80.0 a canonizacao tocava **so o header** — o artefato virava **fonte da verdade empirica** (`_core/CORE_FOLDER_PROTOCOL.md`, doutrina de divergencia) com o corpo ainda dizendo "hipotese a validar", "a testar", "PoC descartavel", "pre-canonical". Uma lente que leia o corpo conclui "isto ainda nao vale" e pula o substrato; uma que leia o header consome como verdade. **O mesmo artefato passa a afirmar duas coisas incompativeis, e o campo estruturado e o que governa.**
   - Varrer o corpo por marcadores de estado provisorio (`hipotese`, `a validar`, `a testar`, `pre-canonical`, `PoC`, `rascunho`, `provisorio`, `nao validado`).
   - Cada ocorrencia entra no **preview** que o operador ja aprova no sub-passo 3 — a reconciliacao **nao e automatica**: mudar o que um artefato empirico AFIRMA e decisao de produto (P1).
   - Aprovada, a reescrita acontece **junto** da marcacao do header. **Nao existe estado intermediario** em que header e corpo discordam.
   - Nenhum marcador encontrado: seguir em silencio (o caso comum).
6. Atualiza `pointed_from_anchors[]` com paths das secoes do briefing

### Passo 2-bis — Modo PONTEIRO e similaridade pre-escrita (v1.90.0+)

O fluxo tinha **um caminho so**: ler os artefatos, sistematizar a narrativa para o briefing, apresentar o preview, gravar narrativa + bloco de apontamento. Duas coisas quebravam nesse caminho unico.

**A primeira: a sequencia que a propria documentacao recomenda produz o caso em que narrar e duplicar.** As capacidades de rodada datada recomendam explicitamente **aplicar as propostas antes de canonizar** (*"sugerir aplicar as propostas (editar o alvo / refresh / ingest), **ou** `/canonize`"*). Seguindo a recomendacao na ordem natural — aplicar, depois canonizar —, o conteudo **ja esta no alvo** quando a canonizacao roda. Narrar de novo e duplicar. **O caminho recomendado pela documentacao levava ao caso que o fluxo nao tratava.**

**A segunda: nao havia motor de diff.** A unica barreira contra duplicacao era o preview — um humano lendo milhares de palavras e reconhecendo o que ja leu. E o dano nao e o tamanho: e que **as duas copias divergem com o tempo**. A proxima edicao toca uma; a proxima ancora aponta para a outra; e o briefing passa a afirmar duas versoes ligeiramente diferentes do mesmo fato, **ambas canonicas**.

**`--pointer-only` — e ele e o DEFAULT para rodada datada.** O delta passa a ser **o bloco de apontamento e nada mais**, que e o que o ato realmente precisa entregar: as arestas. Narrar uma rodada no briefing vira a **excecao**, nao a regra — porque o conteudo dela ou ja foi aplicado, ou foi deliberadamente recusado. Para os demais topicos o default continua sendo narrar.

**Similaridade pre-escrita (sempre, em todos os modos).** Antes de montar o preview, comparar cada paragrafo proposto com o texto da parte de destino — similaridade de sequencia sobre texto normalizado basta; nao e preciso embedding. Paragrafos acima do limiar entram no preview marcados como **"ja presente em `parte.md:NN` — omitir?"**, com **omissao como default**.

Isso muda o preview de *"leia estas quatro mil palavras e confie"* para *"estas tres ja existem; as outras sao novas"* — que e uma decisao que um humano consegue tomar. Composto com o modo ponteiro, fecha a classe: o ponteiro resolve o caso conhecido, e a similaridade pega o nao previsto (uma iteracao manual, um `/deepen`, a canonizacao de um tema vizinho que tocou o mesmo territorio).

### Passo 2.5 — Exibir o CUSTO da magnitude no preview (v1.89.0+)

O preview passa a mostrar, ao lado da magnitude proposta, **quantas linhas do `core_drift_index` cada escolha produz**. O dado e derivavel do indice corrente (numero de temas canonizados x a escada de versao), e e a informacao que torna a escolha obvia em vez de arbitraria:

```
Bump proposto: PATCH (...) -> core_drift_index: +{N} linhas `info` · {M} escalam de severidade
Bump proposto: MINOR (...) -> core_drift_index: +{N} linhas `medium` · {K} escalam para `high`

> **v1.100.0 — o display declarava a grandeza ERRADA.** Ele exibia `-> core_drift_index: +0 linhas` para o PATCH, e o medido foi **+666**.
>
> A frase da regra (*"PATCH moveu ZERO linhas do indice"*) e **verdadeira sobre movimento ENTRE SEVERIDADES** — e nada escalou de fato. Mas `+0 linhas` e uma afirmacao sobre **o tamanho do indice**, e essa e **falsa por construcao**: todo bump PATCH num projeto com temas canonizados em paridade cria **uma linha `info` por ancora**, porque o piso da escada e `info_min_patch: 1`.
>
> Medido num PATCH (`0.15.1 -> 0.15.2`): indice **antes 21 linhas** (7 high, 14 info), **depois 687** (0 high, 687 info) — **+666**, vindas de treze **outros** temas, todos em paridade exata antes. **Nao e caso de borda: e o caso normal, e quanto mais madura a canonizacao do projeto, maior o numero.**
>
> O operador que le `+0` e ve `+666` conclui que errou **ou que o display nao e confiavel** — e a segunda e a correta e a mais cara, porque **desativa o unico instrumento construido para tornar a escolha de magnitude nao-arbitraria**.
>
> As duas grandezas sao derivaveis do mesmo indice; exibir **ambas** diz a coisa verdadeira **e** preserva o argumento. E a frase da regra ganha as tres palavras que lhe faltam: *"PATCH moveu zero linhas **entre severidades**"*.


Alternativa:   MINOR (0.11.1 -> 0.12.0)   -> core_drift_index: +N linhas (M temas escalam para `high`)
```

**Por que exibir e nao so recomendar.** A escolha certa e contra-intuitiva — PATCH parece pouco para um ato tao cerimonioso quanto uma canonizacao — e ate a v1.88.0 nenhum documento a orientava, apesar de **toda** canonizacao enfrenta-la. Com o piso de conteudo (v1.89.0+) o numero de linhas caiu muito, mas a escolha continua tendo custo, e mostra-lo e mais barato que explica-lo.

### Passo 3 — Renomeacao on-canonization (se aplicavel)

**Detectar nome canonico de engine no briefing relevante ao tema:**

```python
# Pseudocodigo
engine_canonical = find_canonical_engine_in_briefing(briefing, tema)
if engine_canonical and slugify(engine_canonical) != tema:
    propose_rename_to_operator(tema, slugify(engine_canonical))
```

**Apresentar ao operador:**

```markdown
Detectei que esse tema agora tem engine canonical "Discovery Engine" no briefing.

Quer renomear:
- core/partner-discovery/   →  core/discovery-engine/

Isso vai:
1. Rodar `git mv core/partner-discovery/ core/discovery-engine/`
2. Atualizar `canonical_topic` em todos os headers
3. Atualizar apontamentos no briefing parts/
4. Re-materializar grafo via `/brain-map rebuild`
5. Adicionar `previous_artifact_ids[]` em cada header (genealogia preservada)

Confirma? (y/n/postpone)
```

**Opcoes do operador:**

- `y` — executar renomeacao com human-gate em duas etapas
- `n` — manter nome atual, registrar decisao no `_decisions-log.md` do tema
- `postpone` — manter nome atual, agendar lembrete na proxima `/canonize` ou `/empirical --status`

**Se operador escolher `y`:**

1. **Preview da renomeacao:**

   ```markdown
   Vou executar:
   - git mv core/partner-discovery/ core/discovery-engine/
   - Atualizar headers em 23 arquivos: canonical_topic: "discovery-engine"
   - Adicionar previous_artifact_ids[] em cada header
   - Atualizar 3 referencias no briefing parts/04-monetization.md
   - Rodar /brain-map rebuild para re-materializar edges

   Confirma execucao? (y/n)
   ```

2. **Apos confirmacao final:**

   - Executar `git mv` (preserva historia git)
   - Atualizar `canonical_topic` em todos os headers via `Edit`
   - Adicionar `previous_artifact_ids: [{ids antigos}]` em cada header
   - Atualizar referencias no briefing
   - Invocar `/brain-map rebuild`
   - Atualizar `{repo-root}/AGENTS.md` (CLAUDE.md e symlink) secao "Pasta core/" via `project-structure-curator`

### Passo 4 — Confirmacao final ao operador

```markdown
✅ Tema canonizado no briefing!

**Artefatos canonizados:**
- core/{tema}/README.md
- core/{tema}/_decisions-log.md
- {...}

**Briefing atualizado:**
- briefing/parts/{part}.md — secao "Apontamento Canonico para `core/{tema}/`" criada

**Grafo materializado:**
- 23 edges `empirical_anchor` forward criadas
- 23 edges `empirical_anchor_reverse` criadas

**AGENTS.md raiz atualizado (CLAUDE.md e symlink):**
- Tabela "Pasta core/ — Conteudo Atual" atualizada

{Se track ativa e branch (v1.69.0+):}
**Canonizacao em branch `{slug}`:**
- Apontamento gravado em `briefing/branches/{NNN}-{slug}/branch-briefing.md` (o briefing do trunk permanece intocado)
- Versao bumpada: a do proprio `branch-briefing.md`
- `branch-manifest.md#impact.transversal_reruns[]` atualizado: `canonized_in_branch: true`, `canonical_anchors[N]`, `canonization_promotion: pending`
- **AGENTS.md raiz NAO atualizado** — permanece refletindo o trunk canonico (branches nao geram mapa raiz proprio); a tabela viva atualizada e a do bloco dentro do briefing da branch
- **Proximo passo do ciclo:** no merge, o `evolving-router` (§8.1bis) apresenta este apontamento para promocao ao trunk sob human-gate; no abandono, ele e revertido

{Se renomeacao executada:}
**Renomeacao on-canonization:**
- core/partner-discovery/ → core/discovery-engine/ ✅
- 23 arquivos com canonical_topic atualizado
- previous_artifact_ids[] preservado em cada header

**Estado:** canonizado. Drift sera monitorado por `/radar` (finding `core_drift` se aplicavel).
```

## Pre-condicoes

- Projeto inicializado (`/init` rodado)
- Briefing da track ativa existe (trunk: `{slug}-brain/briefing/briefing.md`; branch: `{slug}-brain/briefing/branches/{NNN}-{slug}/branch-briefing.md`), idealmente com versao recente
- Target em `{repo-root}/core/` existe
- **Track ativa resolvivel — trunk OU branch (v1.69.0+, Canonize 360).** O **artefato** `core/` permanece GLOBAL (nao e versionado por branch); o que se tornou track-aware e o **APONTAMENTO**: ele e gravado no briefing da track ativa e, quando gravado numa branch, e promovido ao trunk no merge sob human-gate. Contrato normativo em `_core/ACTIVE_TRACK_RESOLUTION.md` §4.8.1. Ate v1.68.0 esta pre-condicao exigia trunk — o que contradizia o `evolving-feature`, que ja instruia re-canonizar apos um re-run transversal em branch.

## Instrucoes

1. **Acionar agente `briefing-ingest`** em modo `--from-core` com target derivado dos argumentos.

2. **Apos passo 2 do briefing-ingest concluido**, verificar se ha engine canonical no briefing relevante ao tema.

3. **Se houver match**, executar fluxo de renomeacao on-canonization com human-gate em duas etapas.

4. **Apos o agente RETORNAR** (passo do orquestrador, nao do agente — `_core/AGENT_INVOCATION_BOUNDARY.md`), invocar `project-structure-curator`. Em **trunk**: atualiza `{repo-root}/AGENTS.md` (CLAUDE.md e symlink) + a tabela viva em `briefing/parts/`. Em **branch** (v1.69.0+): atualiza apenas a tabela viva dentro do bloco "Apontamento Canonico" do `branch-briefing.md`; o `AGENTS.md` raiz permanece trunk-only e o briefing do trunk nao e tocado.

5. **Retornar saida estruturada do fluxo** ao operador, incluindo confirmacao final.

## Comandos equivalentes

Duas formas funcionais (apos remocao do alias pt em v1.18.0):

```bash
# Duas formas equivalentes:
/canonize partner-discovery              # nome canonico v1.15.0+ (ingles)
/ingest --from-core partner-discovery    # alias historico (v1.8.0+)
```

Alias em portugues `/canonizar` foi introduzido em v1.15.0 como stub de transicao e **removido em v1.18.0**. Use `/canonize` ou `/ingest --from-core`.

## Canonical topics suportados (v1.21.0+)

A partir de v1.21.0, `/canonize` suporta canonization de pastas com `canonical_topic` especifico:

| canonical_topic | Pasta canonica | Materializado por | Lentes consumidoras primarias |
|-----------------|----------------|-------------------|-------------------------------|
| `empirical_proof` / `freeform` | `core/{tema}/` | `/empirical` ou criacao manual | Variavel por tema |
| **`completeness_audit` (registrado em v1.90.0)** | **`core/completeness-audit/{run-id}/`** | **`/completeness-audit`** | **Lente 02 (Requirements) — primaria; consome os requisitos elicitados.** Finding: `completeness_audit_canonical_not_consulted` |
| **`council` (v1.32.0+; topic dedicado datado v1.62.0+)** | **`core/council/{assunto-slug}-{run-id}/`** | **`/council`** | **Deliberacao sob medida — entrega em `delivery-{run-id}/`, metodologia em `heuristics/` (estavel). Ancora empirica generica: sem lente consumidora mandatoria, sem finding de consumo.** |
| **`component_orchestration` (v1.62.0+)** | **`core/component-orchestration/{process}/`** | **`/component-orchestration`** | **Lente 13 (Orchestration) — primaria (whole-substrate); Lente 11 (Events), Lente 4 (Behavior), Lente 1 (Domain), Lente 22 (Systems) — secundarias** |
| **`ontology` (v1.127.0+)** | **`core/ontology/`** | **`product-vision-writer` + `briefing-ingest` (escritores incrementais); `/ontology refresh`** | **Lente 1 (Domain) — primaria: o registro e o VOCABULARIO, a Lente 1 e o lar de MODELAGEM do dominio e o aprofunda. Finding: `ontology_canonical_not_consulted`. Pasta == `canonical_topic` (sem remap, como `security`/`compliance`/`council`). Natureza MULTI-ESCRITOR e INCREMENTAL — sem rodada datada: o registro cresce no ato de nomear, e um registro cujo unico escritor e um comando opt-in e um registro vazio.** |
| **`benchmark` (v1.129.0+)** | **`core/benchmark/`** | **`benchmark-writer` via `/benchmark recon \| expand \| run \| synthesize`** | **Lentes 24 (Positioning), 15 (Opportunities) e 2 (Requirements) — primarias; 9/19/12 secundarias gated; as autoridades `market-positioning-authority` e `gtm-growth-authority` como insumo de primeira ordem; `/launch-strategy` como entrada de recorte. Finding: `benchmark_canonical_not_consulted`. Pasta == `canonical_topic` (sem remap). Rodadas DATADAS IMUTAVEIS per-alvo + sintese. Canonizacao SELETIVA — o normal e canonizar a `_synthesis` e os dossies que sustentam veredito, nao a pasta inteira: um dossie e uma OBSERVACAO datada do mercado, e observacao envelhece.** |
| **`stack_strategy` (v1.130.0+)** | **`core/stack-strategy/`** | **`stack-strategy-writer` via `/stack-strategy recon \| run \| synthesize`** | **`architecture-gate` e `stack-gate` — ENTRADA PRIMARIA de evidencia (finding `stack_strategy_canonical_not_consulted`, `high`, **NOS DOIS GATES** — o unico finding de consumo do plugin que mora em gate, porque e la que a materia congela; exclusao declarada na Categoria AA). **(v1.158.0 — esta celula mentia:** dizia "Lentes 23/25/19/22 primarias, 3/12/21 secundarias gated" enquanto a exclusao da Categoria AA declara o consumo nos gates e NENHUMA lente tinha passo — medido: zero ocorrencias nas sete. A FONTE e que estava errada: cabear 32 lentes a um dossie `non_binding_upstream` seria o detector-de-92%, e a autoridade e do ADR do gate. As lentes LEEM o dossie como contexto quando presente, sem cobranca propria.) Remap `stack-strategy` -> `stack_strategy`. Rodadas DATADAS IMUTAVEIS per-slot + sintese; `_recon.md` estavel. `non_binding_upstream` — o dossie e o que os gates LEEM, o ADR continua sendo deles. A canonizacao aqui e o que TROCA o gate de 'pesquisa inline no meio da decisao' para 'decide sobre dossie'.** |
| **`launch_strategy` (v1.131.0+)** | **`core/launch-strategy/`** | **`launch-strategy-writer` via `/launch-strategy recon \| run \| synthesize`** | **Consumo REAL (v1.158.0 — esta celula prometia "as 32 lentes (entrada obrigatoria)" com ZERO passos em qualquer lente, medido; a fiacao verdadeira e a da Categoria AA):** `wave-distiller` + `architecture-gate` e `stack-gate` (os `stack_implication` dos seams) + `sdd-slice`/delivery cut (que HERDA o incremento) + os findings de seam nos revisores (`deferred_capability_without_seam`/`seam_unbuilt_in_launch` no wave-reviewer; `launch_increment_drift`/`seam_promised_not_specified` no spec-reviewer §5.16). Lente que quiser o mapa o le como contexto — sem cobranca por lente, por exclusao declarada. Findings: `deferred_capability_without_seam` (`high`) e `seam_unbuilt_in_launch` (`high`). Remap `launch-strategy` -> `launch_strategy`. Forma MISTA E PECULIAR: analises e propostas em rodadas datadas imutaveis, mas o **`_launch-map.md` e ESTAVEL e versionado por `map_revision`** — e o unico artefato desta capacidade que o downstream cita continuamente, e uma ancora que muda de endereco a cada revisao quebra todo mundo que a cita. `non_binding_upstream` COM DENTES: nao escreve escopo no `metadata.yaml` nem no grafo (os gates congelam), mas cobra a coerencia de quem decide.** |
| **`content_corpus` (v1.149.0+)** | **`core/content/`** | **`content-writer` via `/content inventory \| run`** | **Lente 29 (Content) — primaria (o `00-inventory.md` **semeia** o `content_surface_inventory`); Lentes 20 (Governance) e 28 (Privacy) — secundarias gated (o corpus legal e o rascunho que elas reconciliam). Finding `content_corpus_canonical_not_consulted` (`high`), que dispara sobretudo por **redescoberta** — montar o inventario do zero com o corpus disponivel descarta um universo que ja passou pelo gate. Remap `content` -> `content_corpus`. **Natureza INCREMENTAL e RECONCILIADA**, sem rodada datada (precedente: `ontology`): o corpus e a **fonte** e o codigo a **materializacao**; quando divergem, quem se ajusta e o `core/`, e o ajuste e feito, nao adiado — *um corpus que diverge do produto por tres releases deixa de ser consultado, e um corpus nao consultado e pior que nenhum, porque parece cobertura*. **F2 e F3 (model-facing) NAO existem neste corpus**, por exclusao declarada: nao carregam voz de marca e dependem de decisoes que so existem no impl-time. **Toda peca F4 carrega human-gate + disclaimer juridico nas duas passadas** — o plugin rascunha, nunca publica.** |
| **`ui_libraries` (v1.148.0+)** | **`core/ui-libraries/`** | **`ui-librarian` via `/ui-libraries recon \| run`** | **NENHUMA lente consumidora obrigatoria — o consumidor e o `stack-gate` (Fase 2 da Lente 7), como ENTRADA DE EVIDENCIA. `binding_status: non_binding_upstream` (fixo): o dossie entrega evidencia datada; o **ADR e do gate**, que tem o contexto de custo, equipe e prazo que ele nao tem. **Exclusao de finding DECLARADA** — nao existe `ui_libraries_canonical_not_consulted`, pela mesma razao que exclui `architecture_vision` e `solution_design` do lift empirico: cobrar o *consumo* de um dossie que a autoridade pode legitimamente contradizer inverteria a relacao. O que E cobravel continua com o dono: o `experience-stack-protocol` ja exige que toda lib escolhida mapeie a um recurso do inventario. Remap `ui-libraries` -> `ui_libraries`. Forma mista: `_recon` e `_stack-signals` estaveis, `{feature}/` em rodada datada imutavel — **maturidade envelhece**.** |
| **`interaction_inventory` (v1.148.0+)** | **`core/interaction-inventory/`** | **`interaction-designer` via `/interaction-inventory recon \| run`** | **Lente 5 (Experience) — primaria (os seis estados); Lentes 29 (Content) e 6 (UI Macro) — secundarias gated. Finding `interaction_inventory_canonical_not_consulted` (`high`, gated por canonizacao). **`high` e nao `critical` porque o inventario DECLARA, nao decide** — a Lente 5 pode reduzir o conjunto com racional; o que ela nao pode e reduzi-lo EM SILENCIO, que e como o E5 se perdeu no corpus medido (16 de 19 fatias que construiram tela sem lente de superficie; 80% dos arquivos de tela vindos delas). Remap `interaction-inventory` -> `interaction_inventory`. Natureza INCREMENTAL com human-gate no inventario — a lista, sobretudo a de dicas, e decisao de produto.** |
| **`offer_design` (v1.147.0+)** | **`core/offer-design/`** | **`offer-designer` via `/offer-design recon \| run \| synthesize`** | **Lente 24 (Positioning) — primaria; Lentes 9 (Variability, tiering e entitlements), 19 (Cost, unit economics e o custo da reversao de risco) e 2 (Requirements) — secundarias. Finding `offer_design_canonical_not_consulted` (`medium`), **gated por canonizacao** — nem todo produto e vendido, e ferramenta interna nao tem oferta. Remap `offer-design` -> `offer_design`. **Forma MISTA, mesmo precedente do `launch_strategy`:** o `_recon.md` (o universo declarado) e o `_synthesis.md` (o mapa consolidado) sao **estaveis e versionados**, porque o downstream os cita continuamente e uma ancora que muda de endereco quebra quem a cita; cada `{offer-id}/` e **rodada DATADA IMUTAVEL**, porque uma oferta e uma decisao comercial num momento e revisa-la e desenhar outra. **O numero do preco NUNCA e materializado** (`price_decision_owner: operator`, fixo) — o plugin desenha a estrutura e a logica, e para; mesma postura da doutrina de `tax_inputs`.** |
| **`readiness` (v1.134.0+)** | **`core/readiness/`** | **`readiness-distiller` via `/readiness distill \| run \| verdict`** | **NENHUM — `pointed_from_briefing: false` PERMANENTE, como o `core/design-system/`. Natureza distinta de todos os outros: carrega verdade sobre o **estado do processo**, nao sobre o produto, e por isso nao e canonizavel no briefing. Entra na tabela para que a excecao seja **declarada** — um `canonical_topic` sem linha aqui dispara `canonical_topic_unregistered`, e a ausencia de destino de canonizacao precisa ser um fato registrado, nao um esquecimento.** |
| **`product_vision` (v1.50.0+)** | **`core/product-vision/`** | **`/product-vision`** | **Narrativa de visao de produto — destilada no briefing; sem lente consumidora dedicada (o briefing destilado e o veiculo). Sem finding de consumo.** |
| **`architecture_vision` (v1.43.0+)** | **`core/architecture-vision/`** | **`/architecture-vision`** | **Lente 22 (Systems), Lente 13 (Orchestration), Lente 21 (Harness) — primarias; Lente 1 (Domain), Lente 12 (Integrations), Lente 10 (Structural), Lente 14 (Coupling), Lente 17 (Observability) — secundarias** |
| **`solution_design` (v1.60.0+)** | **`core/solution-design/{capability}/`** | **`/solution-design`** | **Lente 4 (Behavior), Lente 10 (Structural), Lente 13 (Orchestration) — primarias; Lente 1 (Domain), Lente 21 (Harness), Lente 8 (Tests), Lente 2 (Requirements) — secundarias (gated per-feature)** |
| **`harness_design` (v1.21.0+)** | **`core/harness/`** | **`/harness enrich`** | **Lente 21 (Harness Engineering AI/Agentic)** |
| **`system_planes` (v1.21.0+)** | **`core/system-planes/`** | **`/system-planes enrich`** | **Lente 22 (Systems), Lente 12 (Integrations), Lente 13 (Orchestration), Lente 17 (Observability), Lente 23 (Platform), Lente 28 (Privacy)** |
| **`security` (v1.27.0+)** | **`core/security/`** | **`/security enrich`** | **Lente 16 (Risks) — primaria; Lente 28 (Privacy), Lente 20 (Governance), Lente 17 (Observability), Lente 12 (Integrations), Lente 14 (Coupling), Lente 23 (Platform), Lente 21 (Harness)** |
| **`devops_architecture` (v1.44.0+)** | **`core/devops/`** | **`/devops enrich`** | **Lente 23 (Platform) + Lente 25 (Release) — primarias; Lente 17 (Observability), Lente 19 (Cost), Lente 13 (Orchestration), Lente 22 (Systems), Lente 32 (Static Code Quality)** |
| **`data_vision` (v1.46.0+)** | **`core/data-vision/`** | **`/data-vision enrich`** | **Lente 3 (Data) + Lente 26 (Analytics) — primarias; Lente 11 (Events), Lente 19 (Cost), Lente 21 (Harness), Lente 28 (Privacy), Lente 31 (Surfaces), Lente 9 (Variability), Lente 12 (Integrations)** |
| **`compliance` (v1.68.0+)** | **`core/compliance/`** | **`/compliance enrich`** | **Lente 20 (Governance) — primaria (o lar de modelagem da conformidade); Lente 28 (Privacy), Lente 16 (Risks), Lente 3 (Data), Lente 26 (Analytics), Lente 29 (Content) — secundarias** |
| **`product_defense` (v1.41.0+)** | **`core/product-defense/`** | **`/product-defense enrich`** | **Lente 24 (Positioning) — primaria; Lente 29 (Content), Lente 5 (Experience); Lente 16 (Risks) para claims-compliance** |
| **`brand_identity` (v1.41.0+; consumo reclassificado v1.65.0)** | **`core/brand/`** | **`/brand enrich`** | **Identidade de marca — consumida via a cadeia de design (brand -> art-direction/wireframes -> impl-frontend) + verificada no spec-time por `design_canonical_divergence` (`spec-reviewer`). Brand e upstream do grupo de Design, nao input direto de lente: SEM finding de consumo direto no wave-review (como `product_vision`/`design_system`). As referencias de marca chegam a modelagem ja digeridas em wireframes/art-direction (que TEM findings de consumo).** |
| **`wireframes` (v1.41.0+)** | **`core/wireframes/`** | **`/wireframes enrich`** | **Lente 6 (UI Macro) + Lente 7 (Components) — primarias; Lente 5 (Experience), Lente 29 (Content), Lente 31 (Surfaces)** |
| **`art_direction` (v1.41.0+)** | **`core/art-direction/`** | **`/art-direction enrich`** | **Lente 6 (UI Macro) + Lente 7 (Components) — primarias; Lente 5 (Experience), Lente 29 (Content)** |

### A fonte-maquina — `canonical_consumption:` (v1.158.0+)

> A tabela acima e a FONTE humana (v1.90.0+) e o motor ja a parseia (`declared_canonical_topics`,
> v1.147.0) — mas os CONSUMIDORES e os findings viviam so em prosa de celula, e a auditoria v1.158.0
> mediu o custo: **4 listas divergentes dentro do proprio wave-reviewer** (12/7/4/17), **2 findings
> prometidos sem emissor**, **6 topicos com lente cobrada sem passo de leitura** (zero mencoes,
> contra a doutrina do proprio §5.12:325), e **2 celulas desta tabela contradizendo as exclusoes
> declaradas da Categoria AA**. O bloco abaixo e o irmao-maquina NO MESMO ARQUIVO — drift entre os
> dois e impossivel de nao ver — e `hooks/check_canonical_consumption.py` (§6 do BUMP_PROTOCOL)
> censa os quatro planos: bloco ↔ tabela ↔ motor; finding ↔ emissor (§5.12 + enum); lente listada ↔
> passo de leitura no agente; linha sem finding ↔ exclusao com razao.

```yaml
canonical_consumption:
  - topic: empirical_proof
    folder: null                    # generico — pasta por tema
    consumers: []
    finding: null
    exclusion_reason: "ancora empirica generica do /empirical; consumo por tema, cobrado pelo empirical_binding_gap no spec-time"
  - topic: freeform
    folder: null
    consumers: []
    finding: null
    exclusion_reason: "mesmo regime do empirical_proof"
  - topic: completeness_audit
    folder: completeness-audit
    consumers: [{lens: 2, role: primary, gated: false}]
    finding: {name: completeness_audit_canonical_not_consulted, severity: high, emitter: wave_reviewer}
  - topic: council
    folder: council
    consumers: []
    finding: null
    exclusion_reason: "deliberacao sob demanda; sem lente consumidora mandatoria por desenho (v1.62.0)"
  - topic: component_orchestration
    folder: component-orchestration
    consumers: [{lens: 13, role: primary, gated: false}, {lens: 11, role: secondary, gated: true}, {lens: 4, role: secondary, gated: true}, {lens: 1, role: secondary, gated: true}, {lens: 22, role: secondary, gated: true}]
    finding: {name: component_orchestration_canonical_not_consulted, severity: critical, emitter: wave_reviewer}
  - topic: ontology
    folder: ontology
    consumers: [{lens: 1, role: primary, gated: false}]
    finding: {name: ontology_canonical_not_consulted, severity: critical, emitter: wave_reviewer}
  - topic: benchmark
    folder: benchmark
    consumers: [{lens: 24, role: primary, gated: false}, {lens: 15, role: primary, gated: false}, {lens: 2, role: primary, gated: false}, {lens: 9, role: secondary, gated: true}, {lens: 19, role: secondary, gated: true}, {lens: 12, role: secondary, gated: true}]
    finding: {name: benchmark_canonical_not_consulted, severity: medium, emitter: wave_reviewer}
  - topic: stack_strategy
    folder: stack-strategy
    consumers: []
    finding: {name: stack_strategy_canonical_not_consulted, severity: high, emitter: gates}
  - topic: launch_strategy
    folder: launch-strategy
    consumers: []
    finding: null
    exclusion_reason: "fiacao propria da Categoria AA: wave-distiller herda o incremento; seam findings nos revisores (deferred_capability_without_seam / seam_unbuilt_in_launch / launch_increment_drift); cobrar 32 lentes seria o detector-de-92%"
  - topic: content_corpus
    folder: content
    consumers: [{lens: 29, role: primary, gated: false}, {lens: 20, role: secondary, gated: true}, {lens: 28, role: secondary, gated: true}]
    finding: {name: content_corpus_canonical_not_consulted, severity: high, emitter: wave_reviewer}
  - topic: ui_libraries
    folder: ui-libraries
    consumers: []
    finding: null
    exclusion_reason: "non_binding_upstream; o consumidor e o stack-gate como ENTRADA DE EVIDENCIA — cobrar consumo de dossie que a autoridade pode contradizer inverteria a relacao (v1.148.0)"
  - topic: interaction_inventory
    folder: interaction-inventory
    consumers: [{lens: 5, role: primary, gated: false}, {lens: 29, role: secondary, gated: true}, {lens: 6, role: secondary, gated: true}]
    finding: {name: interaction_inventory_canonical_not_consulted, severity: high, emitter: wave_reviewer}
  - topic: offer_design
    folder: offer-design
    consumers: [{lens: 24, role: primary, gated: false}, {lens: 9, role: secondary, gated: true}, {lens: 19, role: secondary, gated: true}, {lens: 2, role: secondary, gated: true}]
    finding: {name: offer_design_canonical_not_consulted, severity: medium, emitter: wave_reviewer}
  - topic: readiness
    folder: readiness
    consumers: []
    finding: null
    exclusion_reason: "pointed_from_briefing: false PERMANENTE — verdade sobre o processo, nunca canonizada; a linha existe para a exclusao ser declarada (v1.134.0)"
  - topic: product_vision
    folder: product-vision
    consumers: []
    finding: null
    exclusion_reason: "a destilacao no briefing e o veiculo; sem lente consumidora dedicada (v1.50.0)"
  - topic: architecture_vision
    folder: architecture-vision
    consumers: [{lens: 22, role: primary, gated: false}, {lens: 13, role: primary, gated: false}, {lens: 21, role: primary, gated: false}, {lens: 1, role: secondary, gated: false}, {lens: 12, role: secondary, gated: false}, {lens: 10, role: secondary, gated: false}, {lens: 14, role: secondary, gated: false}, {lens: 17, role: secondary, gated: false}]
    finding: {name: architecture_vision_canonical_not_consulted, severity: critical, emitter: wave_reviewer}
  - topic: solution_design
    folder: solution-design
    consumers: [{lens: 4, role: primary, gated: false}, {lens: 10, role: primary, gated: false}, {lens: 13, role: primary, gated: false}, {lens: 1, role: secondary, gated: true}, {lens: 21, role: secondary, gated: true}, {lens: 8, role: secondary, gated: true}, {lens: 2, role: secondary, gated: true}]
    finding: {name: solution_design_canonical_not_consulted, severity: critical, emitter: wave_reviewer}
  - topic: harness_design
    folder: harness
    consumers: [{lens: 21, role: primary, gated: false}]
    finding: {name: harness_canonical_not_consulted, severity: critical, emitter: wave_reviewer}
  - topic: system_planes
    folder: system-planes
    consumers: [{lens: 22, role: primary, gated: false}, {lens: 12, role: secondary, gated: false}, {lens: 13, role: secondary, gated: false}, {lens: 17, role: secondary, gated: false}, {lens: 23, role: secondary, gated: false}, {lens: 28, role: secondary, gated: false}]
    finding: {name: system_planes_canonical_not_consulted, severity: critical, emitter: wave_reviewer}
  - topic: security
    folder: security
    consumers: [{lens: 16, role: primary, gated: false}, {lens: 28, role: secondary, gated: false}, {lens: 20, role: secondary, gated: false}, {lens: 17, role: secondary, gated: false}, {lens: 12, role: secondary, gated: false}, {lens: 14, role: secondary, gated: false}, {lens: 23, role: secondary, gated: false}, {lens: 21, role: secondary, gated: false}]
    finding: {name: security_canonical_not_consulted, severity: critical, emitter: wave_reviewer}
  - topic: devops_architecture
    folder: devops
    consumers: [{lens: 23, role: primary, gated: false}, {lens: 25, role: primary, gated: false}, {lens: 17, role: secondary, gated: false}, {lens: 19, role: secondary, gated: false}, {lens: 13, role: secondary, gated: false}, {lens: 22, role: secondary, gated: false}, {lens: 32, role: secondary, gated: false}]
    finding: {name: devops_canonical_not_consulted, severity: critical, emitter: wave_reviewer}
  - topic: data_vision
    folder: data-vision
    consumers: [{lens: 3, role: primary, gated: false}, {lens: 26, role: primary, gated: false}, {lens: 11, role: secondary, gated: false}, {lens: 19, role: secondary, gated: false}, {lens: 21, role: secondary, gated: false}, {lens: 28, role: secondary, gated: false}, {lens: 31, role: secondary, gated: false}, {lens: 9, role: secondary, gated: false}, {lens: 12, role: secondary, gated: false}]
    finding: {name: data_vision_canonical_not_consulted, severity: critical, emitter: wave_reviewer}
  - topic: compliance
    folder: compliance
    consumers: [{lens: 20, role: primary, gated: false}, {lens: 28, role: secondary, gated: false}, {lens: 16, role: secondary, gated: false}, {lens: 3, role: secondary, gated: false}, {lens: 26, role: secondary, gated: false}, {lens: 29, role: secondary, gated: false}]
    finding: {name: compliance_canonical_not_consulted, severity: critical, emitter: wave_reviewer}
  - topic: product_defense
    folder: product-defense
    consumers: [{lens: 24, role: primary, gated: false}, {lens: 29, role: secondary, gated: false}, {lens: 5, role: secondary, gated: false}, {lens: 16, role: secondary, gated: false}]
    finding: {name: product_defense_canonical_not_consulted, severity: critical, emitter: wave_reviewer}
  - topic: brand_identity
    folder: brand
    consumers: []
    finding: null
    exclusion_reason: "upstream do grupo de Design — chega a modelagem digerida em wireframes/art-direction (que TEM findings) e ao spec-time via design_canonical_divergence (v1.65.0)"
  - topic: wireframes
    folder: wireframes
    consumers: [{lens: 6, role: primary, gated: false}, {lens: 7, role: primary, gated: false}, {lens: 5, role: secondary, gated: false}, {lens: 29, role: secondary, gated: false}, {lens: 31, role: secondary, gated: false}]
    finding: {name: wireframes_canonical_not_consulted, severity: critical, emitter: wave_reviewer}
  - topic: art_direction
    folder: art-direction
    consumers: [{lens: 6, role: primary, gated: false}, {lens: 7, role: primary, gated: false}, {lens: 5, role: secondary, gated: false}, {lens: 29, role: secondary, gated: false}]
    finding: {name: art_direction_canonical_not_consulted, severity: critical, emitter: wave_reviewer}
```

**Severidade do consumo por papel (v1.50.0+).** Apos a canonizacao, o `wave-reviewer` (secao 5.12) cobra o consumo com severidade proporcional ao papel: **lente primaria** que ignora o substrato = `critical` (ela owna o territorio que o substrato decidiu); **lente secundaria** = `high` (consulta o(s) dominio(s) do seu escopo quando aplicavel; exige ack, nao bloqueia por si so). **Lente cujo territorio o substrato canonizado nao toca nao emite finding.** Ate v1.49.0 toda lente do mapeamento era cobrada como `critical` — o que produzia falso-positivo estrutural contra secundaria sem passo de consumo instruido no agente.

### O REGISTRO E UNICO, e os outros dois derivam dele (v1.90.0+)

Saber se um topico e canonizavel — e o que a canonizacao dele provoca — exigia consultar **tres lugares que nao se derivavam**: os `canonical_topic` declarados nos `schemas/core/*-artifact-schema.md`, esta tabela, e as constantes `*_canonical_not_consulted` espalhadas por agentes e skills (que sao o que efetivamente **cobra** uma lente que ignorou o substrato). Os tres divergiam em cinco pontos, e **apenas um dos cinco era declarado**.

**Esta tabela e a FONTE.** As duas outras derivam:

1. **O nome do finding deriva por regra fixa** — `{canonical_topic}_canonical_not_consulted` — **exceto** onde a coluna de finding o declara explicitamente. Tres topicos precisam da declaracao porque o nome foi batizado a partir do nome da **capacidade** (`/brand`, `/devops`, `/harness`) e o topico, a partir do nome do **conteudo**: `brand_identity` → `brand_*`, `devops_architecture` → `devops_*`, `harness_design` → `harness_*`. Qualquer codigo ou agente que construa o nome pela regra erra nesses tres — e errava em silencio.
2. **A existencia do schema e conferida contra esta tabela**, nao o contrario.

**A promessa que estava quebrada em operacao.** `completeness_audit` nao figurava aqui, enquanto a skill do proprio topico promete a canonizacao **tres vezes** e o schema do artefato **nomeia o consumidor por arquivo** (`lens-02-requirements`). Verificado: a lente nao continha uma unica ocorrencia do topico. **A canonizacao funcionava** — o rebuild deriva as arestas do bloco de apontamento, independentemente do registro —, e o unico efeito ausente era o que motivava o ato: nenhuma lente instruida a ler, nenhum revisor cobrando. **O dano e proporcional a confianca:** quanto mais o operador aprende que `canonizado` significa "a modelagem vai ler isto", mais caro fica o caso em que nao vai. Registrado nesta versao, com o passo de leitura acrescentado a Lente 02.

**Topico ausente desta tabela nao bloqueia — AVISA.** `/canonize` sobre topico nao registrado emite: *"este topico nao esta registrado; a canonizacao vai materializar as arestas, mas nenhuma lente sera cobrada por consumi-lo."* E o mesmo tratamento que `design_system` ja recebia, com desfecho diferente — e a ausencia deixa de ser silenciosa nos dois sentidos (nem o operador era avisado, nem a lente sabia que havia substrato novo).

**Topic EXCLUIDO — `design_system` (v1.52.0+).** `core/design-system/` **NAO** e canonizavel: e um artefato **DERIVADO** (`binding_status: derived_consolidation`, `pointed_from_briefing: false` permanente) — a consolidacao portavel das fontes de design ja canonizadas (brand + art-direction + wireframes). Canonizar o derivado seria canonizar duas vezes. `/canonize core/design-system/` deve ser **bloqueado** com a mensagem: "core/design-system/ e consolidacao derivada, nao canonizavel — as fontes (brand/art-direction/wireframes) e que se canonizam; regenere via `/design consolidate`." Nao ha finding de consumo (nenhuma lente deve consulta-lo — e destino portavel, nao fonte). Ver `schemas/core/design-system-artifact-schema.md`.

### Canonization especifica de `core/architecture-vision/` (v1.43.0+)

```bash
/canonize core/architecture-vision/                  # canoniza a visao arquitetural inteira
/canonize core/architecture-vision/03-forca-de-trabalho-agentica.md  # canoniza apenas uma parte
```

**Comportamento especial:**

1. Detecta `canonical_topic: architecture_vision` no header dos artefatos.
2. **Apontamento canonico no briefing** vai para secao "Visao Arquitetural / Architecture Vision" — se nao existe, o agente cria com nome canonico (tipicamente destilada junto com o product-vision, deixando o produto muito bem delimitado).
3. **Edges materializados** apos canonizacao:
   - `empirical_anchor` forward: `briefing/parts/{file}.md#secao -> core/architecture-vision/{doc}.md`.
   - `empirical_anchor_reverse` back-link via `pointed_from_anchors[]`.
   - `references` edges das lentes consumidoras primarias (lens-22-systems, lens-13-orchestration, lens-21-harness) + secundarias (lens-01-domain, lens-12-integrations, lens-10-structural, lens-14-coupling, lens-17-observability) -> as partes de `core/architecture-vision/`.
4. **Sincronia bilateral** identica a `core/harness/` e `core/system-planes/`.
5. **Status do `enrichment_status` muda para `canonized`**; headers ganham `pointed_from_briefing: true`.
6. **Lentes consumidoras primarias** consomem obrigatoriamente apos canonizacao — finding `architecture_vision_canonical_not_consulted` severidade `critical` se ignorar.
7. **Sinal para o Stack Gate:** o anexo `_stack-signals.md` canonizado torna-se **sinal consultavel pelo `gate-stack`** (Onda 7-8) — nao-vinculante (`binding_status: non_binding_signal`). O corpo (partes 01-06) permanece agnostico de stack por desenho; a visao arquitetural nao congela nada, apenas alimenta o gate.
8. **Nao-rivalidade com `/harness` e `/system-planes`:** a visao arquitetural e a camada macro upstream (`non_binding_upstream: true`). Quando `/harness enrich` e `/system-planes enrich` rodam pos-briefing, eles leem `core/architecture-vision/` como insumo, alinham nomes de agentes/planes ao inventario dela e cortam fino — divergencia aparece como drift-flag no preview deles, nunca sobrescrita silenciosa.

### Canonization especifica de `core/solution-design/` (v1.60.0+)

```bash
/canonize core/solution-design/video-color-transfer/                           # canoniza a decupagem de uma feature (rodada mais recente)
/canonize core/solution-design/video-color-transfer/solution-design-{run-id}/  # canoniza uma rodada especifica
```

**Comportamento especial (per-feature):**

1. Detecta `canonical_topic: solution_design` no header + o `design_target.capability_slug` (o namespace da feature).
2. **Apontamento canonico no briefing** vai para a secao da feature correspondente (a parte do briefing/visao que descreve a capability) — o apontamento e **per-feature**, nao global.
3. **Edges materializados** apos canonizacao:
   - `empirical_anchor` forward: `briefing/parts/{file}.md#feature -> core/solution-design/{capability}/{run-id}/_solution-design.md`.
   - `empirical_anchor_reverse` back-link via `pointed_from_anchors[]`.
   - `references` edges das lentes consumidoras cujo **territorio cobre a feature** — primarias (lens-04-behavior, lens-10-structural, lens-13-orchestration) + secundarias gated (lens-01-domain, lens-21-harness, lens-08-tests, lens-02-requirements) -> a decupagem.
4. **Consumo per-feature (nao whole-substrate):** o finding `solution_design_canonical_not_consulted` (`wave-reviewer` §5.12) dispara **apenas** quando a lente modela o territorio da feature decupada e ignora a decupagem — primaria `critical`, secundaria `high`. Lente cujo escopo nao toca a feature **nao emite finding** (sem intersecao real != omissao). Esta e a divergencia deliberada vs architecture-vision (que e whole-substrate).
5. **Sinal para o Stack Gate:** o anexo `_stack-signals.md` canonizado torna-se sinal consultavel pelo `gate-stack` (`binding_status: non_binding_signal`). O corpo permanece agnostico de stack (tecnicas, nao produtos).
6. **Nao-rivalidade:** a decupagem e per-feature nao-vinculante; consulta `core/architecture-vision/` (macro), `core/harness/` (stage agentico), `core/system-planes/` (stage que cruza fronteira) como insumos — nao os redesenha. Os gates congelam.

### Canonization especifica de `core/component-orchestration/` (v1.62.0+)

```bash
/canonize core/component-orchestration/order-checkout/                                   # canoniza o mapa de um processo (rodada mais recente)
/canonize core/component-orchestration/order-checkout/component-orchestration-{run-id}/  # canoniza uma rodada especifica
```

**Comportamento especial (whole-substrate, como architecture-vision):**

1. Detecta `canonical_topic: component_orchestration` no header + o `process_target.process_slug`.
2. **Apontamento canonico no briefing** vai para a secao do processo correspondente (a parte do briefing que descreve o processo de negocio).
3. **Edges materializados** apos canonizacao: `empirical_anchor` forward `briefing/parts/{file}.md#processo -> core/component-orchestration/{process}/{run-id}/_component-orchestration.md` + `empirical_anchor_reverse`; `references` edges da Lente 13 (primaria) + Lentes 11/4/1/22 (secundarias) -> o mapa.
4. **Consumo whole-substrate (nao per-feature):** a Lente 13 consome **TODOS** os mapas de processo canonizados (todos sao territorio de orquestracao) — ignorar qualquer um dispara `component_orchestration_canonical_not_consulted` (`wave-reviewer` §5.12) severidade `critical`. As secundarias (11/4/1/22) sao `high` quando o mapa toca o territorio delas. Esta e a divergencia deliberada vs solution-design (que e per-feature).
5. **Sinal para o Stack Gate:** o anexo `_stack-signals.md` canonizado (broker/engine candidatos) torna-se sinal consultavel pelo `gate-stack` (`binding_status: non_binding_signal`). O corpo permanece agnostico de stack.
6. **Nao-rivalidade:** o mapa e product-wide nao-vinculante; consulta `core/architecture-vision/` para os bounded contexts (nao redesenha a topologia) e **defere** ao DAG os eixos de coordenacao/saga da Lente 13/11/4 (P3). A modelagem MODELA a orquestracao; o mapa so a pre-monta.

### Canonization especifica de `core/council/` (v1.62.0+)

```bash
/canonize core/council/hero-copy-{run-id}/                              # canoniza a rodada inteira
/canonize core/council/hero-copy-{run-id}/delivery-{run-id}/{entrega}.md  # canoniza apenas uma entrega
```

**Comportamento especial (ancora empirica generica, sem consumo mandatorio):**

1. Detecta `canonical_topic: council` no header (pasta `council/` == canonico, sem remap).
2. **Apontamento canonico no briefing** vai para a secao de produto que a entrega decide/informa (ex.: a copy do hero -> secao de mensagem; a decisao de pricing -> secao de monetizacao).
3. **Edges materializados** apos canonizacao: `empirical_anchor` forward `briefing/parts/{file}.md#secao -> core/council/{assunto-slug}-{run-id}/delivery-{run-id}/{entrega}.md` + `empirical_anchor_reverse`.
4. **Sem finding de consumo.** Council e **ancora empirica generica** — deliberacao sob demanda, nao uma postura que as lentes precisem ler. Nenhuma lente e cobrada por consumi-lo (divergencia deliberada dos tribunais/solution-design; **nao** ha entrada no `wave-reviewer §5.12`). Uma entrega canonizada e tratada como qualquer `core/` empirico canonizado.
5. **Granularidade:** canonizar uma **entrega** especifica (o caso comum — a copy/decisao que estabilizou) ou a **rodada** inteira. A `heuristics/` e rastro metodologico; tipicamente a entrega e o que se canoniza.

### Canonization especifica de `core/harness/` (v1.21.0+)

```bash
/canonize core/harness/                              # canoniza pasta inteira
/canonize core/harness/agents/{agent-id}/             # canoniza apenas um agente
/canonize core/harness/agents/{agent-id}/_harness.md  # canoniza apenas arquivo master
```

**Comportamento especial:**

1. Detecta `canonical_topic: harness_design` no header dos artefatos.
2. **Apontamento canonico no briefing** vai para secao "Sistemas Agenticos / Cognitive Harness" — se nao existe, agente cria com nome canonico.
3. **Edges materializados** apos canonizacao:
   - `empirical_anchor` forward: briefing/parts/{file}.md#secao -> core/harness/agents/{agent-id}/_harness.md.
   - `empirical_anchor_reverse` back-link.
   - `references` edges de lens-21-harness output -> core/harness/agents/{agent-id}/_harness.md (quando lente modela esse agente).
4. **Sincronia bilateral:**
   - Edits em `core/harness/agents/{id}/_harness.md` apos canonizacao -> hook `brain_reverse_link_hook.py` atualiza `last_updated_at` + marca briefing como `briefing_version_drift_candidate`.
   - Edits no briefing apontando para harness atualizam `briefing_version_at_last_update` nos headers.
5. **Status do `harness_completeness_status` muda para `canonized`** automaticamente.
6. **Lente 21 consome obrigatoriamente** apos canonizacao — finding `harness_canonical_not_consulted` severidade `critical` se ignorar.

### Canonization especifica de `core/system-planes/` (v1.21.0+)

```bash
/canonize core/system-planes/                        # canoniza pasta inteira
/canonize core/system-planes/planes/{plane-id}/      # canoniza apenas um plane
```

**Comportamento especial:**

1. Detecta `canonical_topic: system_planes` no header.
2. **Apontamento canonico no briefing** vai para secao "Arquitetura do Sistema / Integration Planes" — agente cria se nao existe.
3. **Edges materializados:**
   - `empirical_anchor` forward + reverse.
   - `references` edges de multiplas lentes (lens-22, lens-12, lens-13, lens-17, lens-23, lens-28) para os planes que cada uma consome.
4. **Sincronia bilateral** identica a `core/harness/`.
5. **Status do `enrichment_status` muda para `canonized`**.
6. **Lentes consumidoras** consomem obrigatoriamente apos canonizacao — finding `system_planes_canonical_not_consulted` **por papel (v1.65.0, alinhado a §5.12): Lente 22 (primaria) `critical`; Lentes 12/13/17/23/28 (secundarias) `high`** (antes cobrado `critical` flat — falso-positivo estrutural da classe da v1.50.0, migrado nesta release).

### Canonization especifica de `core/security/` (v1.27.0+)

```bash
/canonize core/security/                           # canoniza pasta inteira
/canonize core/security/secrets-key-management.md  # canoniza apenas um doc de dominio
```

**Comportamento especial:**

1. Detecta `canonical_topic: security` no header dos artefatos.
2. **Apontamento canonico no briefing** vai para secao "Postura de Seguranca / Security Posture" — se nao existe, agente cria com nome canonico (tipicamente em `parts/` de constraints/plataforma).
3. **Edges materializados** apos canonizacao:
   - `empirical_anchor` forward: `briefing/parts/{file}.md#secao -> core/security/{doc}.md`.
   - `empirical_anchor_reverse` back-link via `pointed_from_anchors[]`.
   - `references` edges de `lens-16-risks` (primaria) + lentes 28/20/17/12/14/23/21 -> `core/security/*` (quando a lente consome o dominio).
4. **Sincronia bilateral** identica a `core/harness/` e `core/system-planes/`.
5. **Status do `enrichment_status` muda para `canonized`** automaticamente; headers ganham `pointed_from_briefing: true`.
6. **Lente 16 (Risks) consome obrigatoriamente** apos canonizacao — finding `security_canonical_not_consulted` severidade `critical` se ignorar.
7. **Doutrina foresight-gap-nao-silenciado:** a canonizacao **NAO** marca como resolvidos os gaps P0 de foresight que ainda nao estao cravados no briefing — `silence_canonization_alert: false` permanece ate a modelagem (Lente 16/21/28) cobrir e propagar ao briefing. Re-stamp prematuro desses P0 e anti-padrao (analogo ao drift deliberado de `core/`).

### Canonization especifica de `core/compliance/` (v1.68.0+)

```bash
/canonize core/compliance/                                    # canoniza a postura regulatoria inteira
/canonize core/compliance/privacy-data-protection-regimes.md  # canoniza apenas um doc de dominio
```

**Comportamento especial:**

1. Detecta `canonical_topic: compliance` no header dos artefatos (pasta == canonico, **sem remap** no hook — como `security` e `council`).
2. **Apontamento canonico no briefing** vai para secao "Conformidade Regulatoria / Regulatory & Compliance" — se nao existe, agente cria com nome canonico (tipicamente em `parts/` de constraints/governanca, vizinha da secao de Postura de Seguranca).
3. **Edges materializados** apos canonizacao:
   - `empirical_anchor` forward: `briefing/parts/{file}.md#secao -> core/compliance/{doc}.md`.
   - `empirical_anchor_reverse` back-link via `pointed_from_anchors[]`.
   - `references` edges de `lens-20-governance` (primaria) + lentes 28/16/3/26/29 -> `core/compliance/*` (quando a lente consome o dominio).
4. **Sincronia bilateral** identica aos demais topics transversais.
5. **Status do `enrichment_status` muda para `canonized`** automaticamente; headers ganham `pointed_from_briefing: true`.
6. **Lente 20 (Governance) consome obrigatoriamente** apos canonizacao — finding `compliance_canonical_not_consulted` severidade `critical` se ignorar. A Lente 20 e o **lar de modelagem** da conformidade: modela cada obrigacao contra os frameworks (controle -> requisito), usando o `dono downstream` do `_obligation-register.md` como semente do RACI e a `evidencia exigida` como semente da cadencia de auditoria.
7. **Fronteira canonica com `core/security/` (v1.68.0+).** Os dois substratos coexistem sem sobreposicao e podem ser canonizados juntos: `core/compliance/` carrega **A OBRIGACAO** (o QUE cada regime exige), `core/security/` Domain 11 carrega **A MECANICA DE PROTECAO** (o COMO). Apos a canonizacao do compliance, o `briefing-security` passa a minerar as jurisdicoes e regimes de `_posture-decisions.md` (C1) + `_regime-map.md` no seu pre-gate S1. A **autoria** do texto legal exigido permanece da familia F4 do `content-writing-protocol` (human-gate obrigatorio) — canonizar a obrigacao nao escreve o texto.
8. **Doutrina foresight-gap-nao-silenciado:** identica a `/security` — a canonizacao NAO silencia gaps P0 de foresight regulatorio nao-cravados (tipicamente um regime setorial inteiro recem-descoberto); eles fecham via modelagem (Lente 20/28/16) -> propagacao ao briefing -> so entao re-stamp.
9. **Obrigacao sem dono downstream bloqueia a canonizacao util.** Se o `_obligation-register.md` carrega obrigacao sem `dono downstream`, emitir o warning `unowned_compliance_obligation` (severidade `high`; `critical` quando a obrigacao e P0) antes de canonizar — sem dono, a obrigacao nao chega a implementacao. O mesmo finding e emitido pelo `spec-reviewer` (§5.12.1) no spec-time e vira bloqueio de go-live no `/readiness launch` (`launch_compliance_obligation_unowned`).

### Canonization especifica de `core/devops/` (v1.44.0+)

```bash
/canonize core/devops/                              # canoniza a postura de entrega inteira
/canonize core/devops/cd-gitops-progressive-delivery.md  # canoniza apenas um doc de dominio
```

**Comportamento especial:**

1. Detecta `canonical_topic: devops_architecture` no header dos artefatos.
2. **Apontamento canonico no briefing** vai para secao "Arquitetura de Entrega / DevOps & Delivery" — se nao existe, agente cria com nome canonico.
3. **Edges materializados** apos canonizacao:
   - `empirical_anchor` forward: `briefing/parts/{file}.md#secao -> core/devops/{doc}.md`.
   - `empirical_anchor_reverse` back-link via `pointed_from_anchors[]`.
   - `references` edges de `lens-23-platform` + `lens-25-release` (primarias) + lentes 17/19/13/22/32 -> `core/devops/*` (quando a lente consome o dominio).
4. **Sincronia bilateral** identica aos demais topics transversais.
5. **Status do `enrichment_status` muda para `canonized`** automaticamente; headers ganham `pointed_from_briefing: true`.
6. **Lentes 23 (Platform) e 25 (Release) consomem obrigatoriamente** apos canonizacao — finding `devops_canonical_not_consulted` severidade `critical` se ignorar.
7. **Sinal para o Stack Gate:** o anexo `_platform-signals.md` canonizado torna-se **sinal consultavel pelo `gate-stack`** (Onda 7-8) — nao-vinculante (`binding_status: non_binding_signal`). A coluna `signal_class` governa a semantica: `operator_selected` vira sugestao primaria/recomendacao default do gate (so diverge por contrariedade explicita do operador); `mentioned` e entrada ponderada. O corpo dos dominios permanece agnostico de stack por desenho.
8. **Doutrina foresight-gap-nao-silenciado:** identica a `/security` — a canonizacao NAO silencia gaps P0 de foresight de entrega nao-cravados; eles fecham via modelagem (Lente 23/25/17) -> propagacao ao briefing -> so entao re-stamp.

### Canonization especifica de `core/data-vision/` (v1.46.0+)

```bash
/canonize core/data-vision/                         # canoniza a postura de dados & analytics inteira
/canonize core/data-vision/product-signal-strategy.md   # canoniza apenas um doc de dominio
```

**Comportamento especial:**

1. Detecta `canonical_topic: data_vision` no header dos artefatos.
2. **Apontamento canonico no briefing** vai para secao "Arquitetura de Dados / Data & Analytics" — se nao existe, agente cria com nome canonico.
3. **Edges materializados** apos canonizacao:
   - `empirical_anchor` forward: `briefing/parts/{file}.md#secao -> core/data-vision/{doc}.md`.
   - `empirical_anchor_reverse` back-link via `pointed_from_anchors[]`.
   - `references` edges de `lens-03-data` + `lens-26-analytics` (primarias) + lentes 11/19/21/28/31/9/12 -> `core/data-vision/*` (quando a lente consome o dominio).
4. **Sincronia bilateral** identica aos demais topics transversais.
5. **Status do `enrichment_status` muda para `canonized`** automaticamente; headers ganham `pointed_from_briefing: true`.
6. **Lentes 3 (Data) e 26 (Analytics) consomem obrigatoriamente** apos canonizacao — finding `data_vision_canonical_not_consulted` severidade `critical` se ignorar.
7. **Contrato de fronteira (`_boundary-map.md`):** a canonizacao preserva o mapa de fronteiras — data-vision declara postura, os donos downstream (Lente 3/26/11, harness Memory + planes ⑥⑬, devops D11, security D1/D11, Lente 19/21/28) materializam. Nao ha duplicacao; a canonizacao nao transfere ownership.
8. **Doutrina foresight-gap-nao-silenciado:** identica a `/security` — a canonizacao NAO silencia gaps P0 de foresight de dados nao-cravados; eles fecham via modelagem (Lente 3/26) -> propagacao ao briefing -> so entao re-stamp.

### Anti-padroes de canonization v1.21.0+

- **Canonizacao prematura.** Operador roda `/canonize` sobre substrato que nasceu na mesma sessao e nunca foi revisitado — finding `canonization_premature` severidade `medium`, **emitido no Passo 1.5 desta skill** com o sinal de ESTABILIDADE da v1.89.0 (`briefing_version_at_creation == briefing_version_at_last_update` E carimbo < 24h). *(v1.158.0 — este bullet descrevia o sinal ANTIGO, baseado em `enrichment_status != canonized/stable`, que a v1.89.0 substituiu por acertar 100% da populacao que deveria deixar passar: duas descricoes do mesmo detector no mesmo arquivo, uma delas a que ja tinha sido removida por ser liturgia.)* Recomendacao: rodar `/{topic} enrich` mais uma iteracao antes de canonizar.
- **Canonizacao parcial sem track.** Canonizar apenas um agente da harness sem registrar status global = drift potencial. Mitigacao: atualizar `_agents-inventory.md` com agente canonizado vs nao-canonizado.
- **Edicao manual de `pointed_from_briefing: true` sem rodar `/canonize`** — finding `unauthorized_canonization` severidade `critical`, **detectado deterministicamente pelo `gap-radar`** (v1.65.0): um `core_index[]` entry com `state: canonized` E `pointed_from_anchors_count: 0` = promocao manual sem a ancora do briefing que o `/canonize` sempre cria. Ver `agents/transversal/gap-radar.md`.


### Canonization do grupo de Design (v1.41.0+)

```bash
/canonize core/product-defense/    # canonical_topic: product_defense
/canonize core/brand/              # canonical_topic: brand_identity
/canonize core/wireframes/         # canonical_topic: wireframes
/canonize core/art-direction/      # canonical_topic: art_direction
```

**Comportamento especial (grupo de Design — Brand & Front-end):**

1. Detecta o `canonical_topic` correspondente no header dos artefatos (`product_defense` / `brand_identity` / `wireframes` / `art_direction`).
2. **Apontamento canonico no briefing** vai para uma secao de Design/Marca/Front-end — se nao existe, o agente cria com nome canonico.
3. **Edges materializados** apos canonizacao: `empirical_anchor` forward (briefing -> arquivo core/) + `empirical_anchor_reverse` (via `pointed_from_anchors[]`). As lentes consumidoras primarias (tabela acima) passam a consumir a pasta como fonte da verdade empirica.
4. **Cadeia de consumo downstream:** os substratos canonizados de Design sao surfaced aos implementadores via a Secao 6.1 do `AGENTS.md` de cada subpasta do app (gerada por `claude-md-generator`) e resolvidos por `impl-frontend` — o `art_direction` carrega o contrato de fidelidade (element keys + tokens por secao + resultado inegociavel).
5. **Lentes consumidoras consomem obrigatoriamente apos canonizacao (v1.49.0+):** `core/wireframes/` -> Lentes 6 + 7 (primarias) + 5/29/31 — finding `wireframes_canonical_not_consulted` severidade `critical` se ignorar. `core/art-direction/` -> Lentes 6 + 7 (primarias) + 5/29 — finding `art_direction_canonical_not_consulted` severidade `critical` se ignorar. Ambas consomem via o passo 4.5 da lente (`references` edges declarados no output).
6. **Intencao estrutural nao-vinculante (v1.49.0+):** a canonizacao dos wireframes NAO transfere autoridade estrutural — os slots `intencao-estrutural` e `componentizacao` permanecem **hints**. O wireframe declara intencao estrutural; a lente formaliza, valida ou substitui com justificativa. As **Lentes 6 (padroes de estrutura) e 7 (primitivo vs composto)** registram a triagem em `decisions[].structural_intent_triage` (`validated` | `substituted`) — finding `wireframe_structural_intent_untriaged` severidade `high` quando consomem wireframes com intencao declarada sem registrar a triagem. Substituir sem justificativa e drift.
## `--restamp` — re-carimbo em lote sob UM gate (v1.103.0+)

**O problema, medido:** toda canonizacao bumpa o briefing, e o bump defasa **N−1 temas de uma vez**. O indice de drift passa a listar cada um deles, e a unica cura disponivel era o `refresh` — que rele o tema inteiro contra o briefing, com gate proprio. Num projeto com **298 artefatos** distribuidos em dezenas de temas, isso e trabalho manual proporcional ao **tamanho do projeto**, disparado por uma acao que nao tocou nenhum daqueles temas.

**A distincao que o modo faz, e ela e a coisa toda:** ha duas razoes diferentes para um tema aparecer atrasado.

1. **O briefing mudou onde o tema ancora.** Aqui o `refresh` e a resposta certa, e nao ha atalho: alguem precisa reler.
2. **O briefing mudou em outro lugar.** O tema esta atrasado **por aritmetica de versao**, e a resposta certa e um carimbo — porque nao ha nada a reconciliar.

O plugin ja tem o mecanismo para separar as duas: **`empirical_anchor_reverse`** diz exatamente quais secoes do briefing cada tema ancora. `--restamp` computa o diff do briefing entre a versao carimbada e a corrente, cruza com as ancoras reversas do tema, e:

- **toca alguma ancora** -> o tema **nao** e re-carimbado; ele entra na lista de *"precisa de `refresh`"*, nomeado;
- **nao toca nenhuma** -> re-carimbo, em lote, sob **um** gate que lista todos os temas e o diff que os deixou de fora.

**Por que um gate so, e nao um por tema.** O gate existe para o operador **decidir**, e aqui a decisao e uma: *"aceito que estes N temas nao foram afetados por este diff"*. N gates identicos nao produzem N decisoes — produzem **uma decisao e N−1 confirmacoes por habito**, que e como um portao deixa de ser portao.

**A raiz, e ela vale mais que o modo.** Se a distancia entre o carimbo do tema e a versao corrente e **inteiramente** composta de bumps que o tema nao podia absorver, o indice de drift nao deveria emitir a linha — ele estaria reportando um fato aritmetico como se fosse divida. `--restamp` e a ferramenta; a linha nao emitida e a cura.

## `declared_artifact_count` — a contagem do tema, quando ela for uma afirmacao (v1.108.0+)

Ao canonizar (ou re-canonizar) um tema, **oferecer** o campo `declared_artifact_count` no header do `README.md`: quantos artefatos o tema declara ter.

**E opcional, e o silencio e resposta valida.** Sem o campo, o detector `theme_count_mismatch` **nao emite nada** — porque um numero que nao esta num campo nao e uma afirmacao de inventario, e sim uma frase.

**Por que ele nao e derivado automaticamente.** O motor sabe contar os arquivos; o que ele nao sabe e se o operador **afirma** aquele numero. O campo existe para transformar uma intencao em algo confrontavel — e a diferenca entre os dois so o operador conhece.

**O que ele substituiu.** A versao anterior comparava a **prosa** do README com o inventario e mediu **87% de falso positivo**: frases como *"expand-then-contract em quatro artefatos"* (contratos de schema) e *"um arquivo de fonte"* (tipografia) sao gramaticalmente identicas a uma afirmacao de inventario. Ver `_core/DETECTOR_COMPARISON_INVARIANT.md`.

## Referencias

- `_core/EMPIRICAL_PROTOCOL.md` — protocolo formal
- `_core/CORE_FOLDER_PROTOCOL.md` — protocolo base v1.8.0
- `agents/briefing/briefing-ingest.md` — agente executor (modo --from-core)
- `agents/briefing/briefing-harness.md` — escritor de `core/harness/` (v1.21.0+)
- `agents/briefing/briefing-system-planes.md` — escritor de `core/system-planes/` (v1.21.0+)
- `agents/briefing/briefing-security.md` — escritor de `core/security/` (v1.27.0+)
- `agents/briefing/architecture-vision-writer.md` — escritor de `core/architecture-vision/` (v1.43.0+)
- `skills/architecture-vision/SKILL.md` — comando complementar para materializar a visao arquitetural (v1.43.0+)
- `schemas/core/architecture-vision-artifact-schema.md` — schema canonico de architecture-vision artifacts (v1.43.0+)
- `agents/briefing/briefing-devops.md` — escritor de `core/devops/` (v1.44.0+)
- `skills/devops/SKILL.md` — comando complementar para materializar a postura de entrega (v1.44.0+)
- `schemas/core/devops-artifact-schema.md` — schema canonico de devops artifacts (v1.44.0+)
- `agents/briefing/briefing-data-vision.md` — escritor de `core/data-vision/` (v1.46.0+)
- `skills/data-vision/SKILL.md` — comando complementar para materializar a postura de dados & analytics (v1.46.0+)
- `schemas/core/data-vision-artifact-schema.md` — schema canonico de data-vision artifacts (v1.46.0+)
- `agents/briefing/briefing-compliance.md` — escritor de `core/compliance/` (v1.68.0+)
- `skills/compliance/SKILL.md` — comando complementar para materializar a postura regulatoria (v1.68.0+)
- `skills/compliance-domains/SKILL.md` — skill protocolar canonica (12 Compliance Domains + fronteira obrigacao x mecanica) (v1.68.0+)
- `schemas/core/compliance-artifact-schema.md` — schema canonico de compliance artifacts (v1.68.0+)
- `agents/transversal/project-structure-curator.md` — atualizacao do AGENTS.md raiz (CLAUDE.md e symlink)
- `agents/transversal/brain-map.md` — re-materializacao de edges
- `skills/empirical/SKILL.md` — comando complementar para criar pre-canonical
- `skills/harness/SKILL.md` — comando complementar para materializar harness (v1.21.0+)
- `skills/system-planes/SKILL.md` — comando complementar para materializar planes (v1.21.0+)
- `skills/ingest/SKILL.md` — comando legado preservado como alias
- `schemas/core/harness-agent-schema.md` — schema canonico de harness artifacts (v1.21.0+)
- `schemas/core/system-plane-schema.md` — schema canonico de system planes artifacts (v1.21.0+)
- `schemas/core/security-artifact-schema.md` — schema canonico de security artifacts (v1.27.0+)
- `skills/security/SKILL.md` — comando complementar para materializar postura de seguranca (v1.27.0+)
- `skills/security-domains/SKILL.md` — skill protocolar canonica (12 Security Domains) (v1.27.0+)
