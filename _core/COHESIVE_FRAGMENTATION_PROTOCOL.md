# Cohesive Fragmentation Protocol (P19)

> **Versao:** 1.4.0 — protocolo canonico introduzido pelo Principio Inviolavel 19. Define a gramatica universal de fragmentacao coesa para todo substrato dividido por P17 (limite de tamanho) ou P18 (particao por aplicacao/cliente). v1.4.0 estende explicitamente o trigger P17 para o **briefing do projeto** (trunk e branches) — o briefing e narrativa viva e pode crescer alem do limite operacional, ativando fragmentacao por eixo `parts`. Alinhado com `_core/PLUGIN_BRIEFING.md` Principio 19 e com `CLAUDE.md` raiz Principio 19.

## O que NAO e parte de um conjunto coeso (v1.91.0+)

O conjunto coeso existe para substrato cujas partes **devem ser lidas juntas** — e por isso cada parte carrega `must_read_together_with[]` e um banner declarando que a leitura isolada e anti-padrao. Segue que **nem todo arquivo grande e candidato a fragmentacao coesa**.

**O contra-exemplo canonico e o log cronologico.** Um `## Historico de Iteracoes` (ou qualquer apendice `growth: append_only`) tem entradas **frias por natureza**: ninguem precisa ler a Iteracao 3 para entender a 15. Aplicar a gramatica coesa a ele produziria um conjunto cujas partes **nao sao coesas** — o banner mentiria, e `partial_substrate_read` passaria a acusar leituras perfeitamente corretas.

**A remediacao correta e a externalizacao**, e o apendice externalizado **fica FORA do conjunto**:

- nao entra em `parts[]`, nao conta em `total_parts`, nao aparece em `must_read_together_with[]`;
- o arquivo vivo guarda um **ponteiro** (`iteration_log_path`) e o conteudo migra byte a byte;
- o arquivo de destino declara `growth: append_only` no proprio header, e o ciclo se repete por faixa (`{log}/NN-{faixa-de-versao}.md`).

**Arquivamento PREVENTIVO a 70-80% do teto, nunca na travessia.** O `brain_rebuild.py` emite `substrate_ceiling_approaching` em duas faixas — **80%** para substrato comum, **70%** para o que declara `growth: append_only` — porque a colisao com o teto acontece **sempre no meio de outra operacao**: e a escrita que acrescenta o conteudo que estoura o limite. Reestruturar substrato nesse instante e o pior momento possivel, e e exatamente quando o protocolo antigo obrigava a faze-lo.

---

## Acrescentar uma parte irma — o procedimento (v1.91.0+)

Acrescentar uma parte a um conjunto de N partes exige, mecanicamente:

- **no indice:** `total_parts` incrementado, uma entrada nova em `parts[]`, e a linha nova na tabela de navegacao;
- **em CADA uma das N partes existentes:** a irma nova inserida em `must_read_together_with[]` **e** na lista em prosa do banner — porque o banner repete a lista;
- **na parte nova:** frontmatter completo com as N irmas + o banner correspondente.

São **2N insercoes distribuidas por N arquivos**, mais o indice. Numa operacao real com N=14: **28 insercoes em 14 arquivos**, todas a mao, todas conferidas a mao.

**Isso e mecanizavel por inteiro** — dado um indice e um discriminador novo, as 2N insercoes sao **derivadas** do `parts[]` resultante. Enquanto a mecanizacao nao existe, o procedimento acima e o contrato, e as asserções de `cohesive_set_malformed` (v1.85.0+) sao a rede: elas conferem `parts[]` contra o disco nos dois sentidos, `total_parts`, `must_read_together_with[]` e **o banner**, que era o unico artefato que um humano de fato le e o unico que nenhum mecanismo conferia.

**Ordem de execucao que evita o estado intermediario ruim:** criar a parte nova **por ultimo**. Com ela criada antes das insercoes, existe uma janela em que o disco tem N+1 arquivos e o indice declara N — e um rebuild nessa janela acusa o conjunto como malformado, corretamente.

## Proposito

Quando um substrato do Brain (ou do plugin, reflexivamente) e dividido em multiplos arquivos, a leitura por uma capacidade parcial — apenas um fragmento, sem o conjunto coeso — produz interpretacao incompleta. Esta interpretacao incompleta e indistinguivel de leitura completa para o agente que recebe o fragmento, gerando decisao tomada sobre evidencia parcial.

A gramatica de fragmentacao coesa torna **explicito ao leitor** que o arquivo lido e fragmento de um conjunto, declara o conjunto, e induz a leitura coesa. Combinada com o grafo materializado (P16), permite ainda que revisores detectem leitura parcial como anti-padrao operacional.

## Quando uma fragmentacao e exigida

Um substrato deve ser fragmentado segundo este protocolo quando:

1. **P17 — limite de tamanho.** O substrato monolitico ultrapassa o gatilho operacional de **50kB de bytes brutos** (margem para o limite duro de 25k tokens da ferramenta de leitura — em portugues com diacriticos e termos compostos, o tokenizador real produz ~1.5-1.6x o que `bytes/4` sugere). Aplica-se a qualquer substrato monolitico do Brain ou de `_core/`.
2. **P17 reflexivo no briefing do projeto (v1.4.0+).** O briefing-mestre (`briefing/briefing.md`) e narrativa viva — cresce com cada iteracao. Quando ultrapassa 50kB, e fragmentado pelo eixo `parts` (eixo livre — briefing nao se encaixa em `clients`/`applications`/`phases`). Discriminadores derivam dos titulos `##` agrupados por afinidade semantica, propostos pelo `briefing-ingest` no passo 7.5 do seu fluxo. **Briefings de branches** (`briefing/branches/{NNN}-{slug}/branch-briefing.md`, v1.7.0+) seguem a mesma regra — geralmente sao curtos, mas branches amplas podem disparar o gatilho. **`briefing-consolidated.md` foi descontinuado em v1.7.0** — branches consultam o trunk diretamente via `/brain-query cohesive {cohesive_set_id}`.
3. **P18 — particao por aplicacao/cliente.** O substrato e modelagem de lente do Grupo B (per-aplicacao) ou Grupo C (per-aplicacao + per-cliente), em trunk ou em branch.
4. **Fase 2 da modelagem.** Cada lente que tem reprocessamento na Fase 2 (pos-Stack Gate) declara sua Fase 2 em arquivo separado, **sempre**, independentemente do tamanho.
5. **Outros casos quando declarado pelo schema correspondente.** Schemas de saida estruturada podem declarar pontos de fragmentacao obrigatoria (ex.: ADR composto por multiplos eixos).

## Instrumento de medicao (v1.74.0+, inviolavel)

O gatilho do item 1 e expresso em **bytes**. Um agente dispoe de `Read`, `Glob` e `Grep` — **nenhum deles conta bytes**. Cobrar uma medicao de quem nao tem instrumento nao produz medicao: produz **estimativa**. E estimativa de tamanho de texto por leitura erra em ordem de grandeza, **nos dois sentidos** — o que a torna **ruido, nao vies**. Vies constante calibra-se com uma constante; ruido nao se calibra com prompt nenhum, e nenhuma instrucao de "desconte X%" conserta a ausencia de um instrumento.

**Regra.** O numero vem de um instrumento, sempre:

- **Preferencial (automatico):** o hook `PostToolUse` mede o arquivo escrito com `os.stat` e **devolve o numero** ao agente no mesmo turno da escrita, com o aviso a partir de 90% do gatilho. O agente nao precisa pedir nada — recebe.
- **Fallback (explicito):** quando a skill produtora tem `Bash`, medir com `wc -c` **antes** de gravar.
- **Proibido:** registrar como medicao um numero obtido por leitura ("este arquivo parece ter ~60kB"). Se nao ha instrumento disponivel, a postura honesta e declarar `nao medido`, nunca produzir um numero.

**Corolario — a hora de decidir e antes de escrever.** O gatilho e automatico e o remedio (fragmentacao coesa) e do produtor. Uma capacidade que mede o estouro **depois** de gravar entrega um monolito e um aviso; a fragmentacao entao custa uma reescrita. A decisao pertence ao passo que precede o write — ver o gate de fragmentacao pre-write da skill `/model`.

**Corolario — banda de erro so e honesta quando medida.** Quando um valor precisa ser reportado como faixa, a largura da faixa vem de um erro **medido**, nunca presumido. Converter um limite superior duro (que se sabe correto) num intervalo de dois lados (que se supoe) troca uma afirmacao verdadeira por uma plausivel.

## Eixos canonicos de divisao

A fragmentacao escolhe **um eixo canonico** entre os seguintes (declarado no campo `split_axis` do frontmatter):

| Eixo | Codigo `split_axis` | Quando usar |
|------|---------------------|-------------|
| Cliente | `clients` | Substrato per-cliente (lentes do Grupo C). Discriminador = identificador do cliente (web, mobile, extension, desktop, admin, etc.). |
| Aplicacao | `applications` | Substrato per-aplicacao (lentes do Grupo B e do Grupo C). Discriminador = `backend\|frontend\|services` ou identificador de servico/cliente concreto. |
| Fase | `phases` | Modelagem dividida em Fase 1 (pre-Stack Gate) e Fase 2 (pos-Stack Gate). Discriminador = `phase-1\|phase-2`. |
| Parte | `parts` | Substrato monolitico que precisa ser dividido por tamanho mas nao se encaixa nos eixos acima. Discriminador = identificador semantico da parte. Eixo de **ultimo recurso** — quando aplicavel, prefira `clients`, `applications` ou `phases`. |

**Regra:** uma fragmentacao usa **um e apenas um eixo principal**. Fragmentacoes multinivel sao expressas por **fragmentacao recursiva** — uma parte pode ser ela mesma indice de uma sub-fragmentacao por eixo diferente.

## Estrutura de arquivos

Para um substrato com nome-base `{nome-base}` (ex.: `lens-22-systems`, `ARCHITECTURAL_PLAYBOOK`), a fragmentacao gera:

```
{nome-base}.md                          # arquivo-indice (canonico)
{nome-base}/                            # subpasta com nome igual ao base
  {eixo}/                               # eixo da fragmentacao (clients, applications, phases, parts)
    {discriminador-1}.md                # parte 1
    {discriminador-2}.md                # parte 2
    ...
```

**Exemplos canonicos:**

```
modeling/wave-3/lens-22-systems.md                       # indice
modeling/wave-3/lens-22-systems/
  applications/
    backend.md                                            # parte: aplicacao backend
    frontend.md                                           # parte: aplicacao frontend
    services.md                                           # parte: aplicacao services
```

```
modeling/wave-5/lens-05-experience.md                    # indice
modeling/wave-5/lens-05-experience/
  applications/
    frontend/
      clients/                                            # fragmentacao recursiva
        web.md
        mobile.md
        extension.md
```

```
modeling/wave-2/lens-01-domain.md                        # indice (Fase 1 + Fase 2)
modeling/wave-2/lens-01-domain.phase-2.md                # NAO USAR — formato antigo
modeling/wave-2/lens-01-domain/
  phases/
    phase-1.md                                            # parte: Fase 1
    phase-2.md                                            # parte: Fase 2 (pos-Stack Gate)
```

> **Nota sobre Fase 2:** o nome do arquivo de Fase 2 e `phases/phase-2.md` dentro da subpasta da lente. **Nao usar** o formato antigo `lens-NN-{nome}.phase-2.md` (formato preterido — capacidades que ainda o gerem sao corrigidas como anti-padrao P19).

## Frontmatter contratual de cada parte

Cada arquivo-parte (nao o indice) abre com frontmatter YAML contratual obrigatorio:

```yaml
---
parent: <path-relativo-ao-brain>/{nome-base}.md
split_axis: clients | applications | phases | parts
discriminator: <identificador-da-parte>
must_read_together_with:
  - <path-relativo-da-parte-irma-1>
  - <path-relativo-da-parte-irma-2>
  - ...
reading_contract: fragment_of_cohesive_set
cohesive_set_id: <hash-curto-do-conjunto-coeso>     # opcional, computado pelo brain-map
---
```

**Campos:**

- `parent`: path do arquivo-indice (relativo ao root do Brain). Sempre obrigatorio.
- `split_axis`: eixo da fragmentacao. Um dos quatro valores canonicos.
- `discriminator`: identificador da parte. Para `clients`: web, mobile, extension. Para `applications`: backend, frontend, services. Para `phases`: phase-1, phase-2. Para `parts`: identificador semantico livre.
- `must_read_together_with[]`: lista de paths das **partes irmas do mesmo eixo de fragmentacao**. NAO inclui o indice (esta em `parent`). Conjunto coeso = `parent` + todas as `must_read_together_with[]` + a propria parte. Em fragmentacao recursiva, um indice intermediario tem seu proprio conjunto coeso (suas partes filhas), nao herda o conjunto do indice avo.
- `reading_contract`: literal `fragment_of_cohesive_set` (constante). Marca o arquivo como fragmento — leitor que ignora este contrato e detectado pela revisao.
- `cohesive_set_id`: hash curto computado pelo brain-map para identificar o conjunto. Permite consultas eficientes ao grafo. Opcional na escrita inicial (brain-map preenche).

## Banner visivel em texto livre

Apos o frontmatter, **toda parte** (nao o indice) abre com banner visivel em prosa, antes de qualquer outro conteudo:

```markdown
> **Fragmento de conjunto coeso (P19).** Este arquivo e parte de `<nome-base>`. Para interpretacao correta, leia o conjunto completo:
> - **Indice:** `<path-do-indice>`
> - **Partes irmas:**
>   - `<path-irma-1>`
>   - `<path-irma-2>`
>   - ...
> Leitura isolada deste fragmento gera decisao sobre evidencia parcial — anti-padrao detectado por revisao (`partial_substrate_read`).
```

O banner e formato **fixo** — capacidades que produzem fragmento usam exatamente esta estrutura para que revisores possam validar presenca via regex simples.

## Estrutura do arquivo-indice

O arquivo-indice (`{nome-base}.md`) carrega:

1. **Frontmatter** declarando o substrato como dividido:

   ```yaml
   ---
   substrate_status: cohesive_index
   split_axis: clients | applications | phases | parts
   parts:
     - discriminator: <id-1>
       path: {nome-base}/{eixo}/{id-1}.md
     - discriminator: <id-2>
       path: {nome-base}/{eixo}/{id-2}.md
   total_parts: <int>
   ---
   ```

2. **Cabecalho narrativo** descrevendo o substrato global e por que foi dividido.

3. **Mapa das partes** em prosa + tabela linkando cada parte com seu discriminador e foco.

4. **Conteudo cross-cutting** que se aplica a todas as partes (definicoes globais, glossarios, decisoes que valem para o conjunto inteiro).

5. **Anchors do grafo:** `derived_from_targets[]` (para o brain-map identificar as partes), `cohesive_set_id` (consistente com as partes).

O indice **nunca duplica** conteudo das partes — ele e o ponto de entrada e o agregador, nao a fonte do detalhe.

## Edges materializados pelo brain-map

A capacidade de mapeamento do Brain (`brain-map`) materializa duas relacoes proprias para fragmentacao no `_graph/edges.yaml`:

| EdgeType | Direcao | Significado |
|----------|---------|-------------|
| `derived_from` | parte → indice | A parte e fragmento derivado do indice. Materializada para cada parte com `parent` declarado. |
| `sibling_of` | parte ↔ parte | Duas partes pertencem ao mesmo conjunto coeso (mesmo `cohesive_set_id`, mesmo `split_axis`, mesmo `parent`). Materializada simetricamente para cada par dentro de um conjunto. |

**Diferenca de `consumer`:** `consumer` indica que um artefato consome outro como fonte (ex.: spec consome lente). `derived_from` e `sibling_of` indicam relacao **estrutural** dentro de um substrato fragmentado, nao relacao semantica entre substratos diferentes.

## Indice no `_graph/index.yaml`

O `index.yaml` exposto pelo brain-map carrega entrada dedicada:

```yaml
cohesive_sets:
  <cohesive_set_id-1>:
    parent: <path-do-indice>
    split_axis: <eixo>
    parts:
      - <path-parte-1>
      - <path-parte-2>
    total_parts: <int>
  <cohesive_set_id-2>: ...
```

Permite consulta direta: dado um `cohesive_set_id` ou path de qualquer parte, retornar o conjunto completo.

## Skill canonica `/brain-query cohesive`

A skill `/brain-query` ganha query-type dedicado:

```
/brain-query cohesive {nome-base}
```

Retorna o conjunto coeso completo: arquivo-indice + todas as partes, em ordem de leitura recomendada (indice primeiro, depois partes na ordem declarada no indice). Capacidades que precisam ler um substrato fragmentado sem saber de antemao quantas partes existem usam esta query como ponto de entrada.

## Finding `partial_substrate_read` em revisores

Os revisores (`wave-reviewer`, `spec-reviewer`) ganham finding canonica:

```yaml
- category: partial_substrate_read
  severity: critical
  blocking: true
  description: >
    Capacidade leu fragmento `<path-fragmento>` sem ler o conjunto coeso.
    Conjunto coeso esperado: indice `<path-indice>` + N partes irmas.
    Decisao tomada sobre evidencia parcial.
  evidence:
    fragment_read: <path>
    cohesive_set_id: <id>
    parts_missing: [<paths>]
  remediation: >
    Reler o conjunto coeso completo via `/brain-query cohesive {nome-base}`
    e revalidar a decisao.
```

**Como o revisor detecta leitura parcial:** o agente que produz artefato declara `evidence.graph_snapshot.run_id` + lista de paths consumidos (via `consumer` edges). O revisor compara cada path consumido contra o `index.yaml#cohesive_sets`: se um path consumido pertence a um conjunto coeso e os irmaos nao foram consumidos, leitura parcial detectada.

**Severidade:** `critical` por default. Bloqueante. Nao ha override silencioso — o usuario pode override com justificativa explicita registrada (ex.: leitura proposital de uma unica parte para auditoria pontual).

## Aplicacao reflexiva ao plugin

Os arquivos fundamentais do plugin que ultrapassam o limite operacional sao fragmentados pelo mesmo protocolo. O `self-improve` e qualquer agente de auto-melhoria do plugin operam sobre fragmentos coesos via `/brain-query cohesive` reflexivo (substituindo "Brain do projeto" por "_core/ do plugin" no contexto).

Indice + partes para arquivos de `_core/` ficam em:

```
_core/{NOME-BASE}.md                                 # indice
_core/{NOME-BASE}/{eixo}/{discriminador}.md          # partes
```

### Status — fragmentacao reflexiva executada (v1.2.2 + v1.2.3 + v1.4.0)

| Arquivo `_core/` | Eixo de split | Cohesive set ID | Total de fragmentos | Versao |
|------------------|---------------|-----------------|---------------------|--------|
| `MODELING_FRAMEWORK.md` (**DEPRECATED em v1.13.0**) | `lentes` + `parts` (preambulo + posfacios) | `cs-modeling-framework` | 34 | v1.2.2 (deprecated em v1.13.0 — preservado para referencia historica, sunset em v2.0.0; substituido por `MODELING_PORTAL/core/lens-NN-{slug}/{taxonomy,axis-cross}.md`) |
| `ARCHITECTURAL_PLAYBOOK.md` | `secoes` | `cs-architectural-playbook` | 15 | v1.2.2 |
| `STRATEGIC_ARCHITECTURAL_CHOICES.md` | `camadas` + `parts` (sintese) | `cs-strategic-architectural-choices` | 15 | v1.2.2 |
| `PLUGIN_BRIEFING.md` | `parts` (livre — substrato narrativo do plugin) | `cs-plugin-briefing` | 5 | v1.2.3 |

### Briefings de projeto (v1.4.0+) — fragmentacao por demanda

Briefings de projeto nao tem fragmentacao pre-executada (cada projeto comeca como monolito). A fragmentacao e ativada por demanda quando o gatilho de 50kB e atingido, com human-gate via `briefing-ingest` passo 7.5. Padroes canonicos por projeto:

| Substrato do projeto | Eixo de split | Cohesive set ID | Discriminadores tipicos |
|----------------------|---------------|-----------------|--------------------------|
| `briefing/briefing.md` (trunk) | `parts` | `cs-briefing-{slug}` | derivados dos titulos `##` agrupados (ex.: `01-fundacao`, `02-dominios`, `03-jornadas`, ...). Composicao concreta proposta pelo agente. |
| `briefing/branches/{NNN}-{slug}/branch-briefing.md` (v1.7.0+) | `parts` | `cs-branch-briefing-{slug}` | derivados dos titulos da branch (geralmente menos partes que o trunk — branches tem escopo estreito). |

> **v1.7.0:** `briefing-consolidated.md` foi descontinuado. Linha removida da tabela. Branches consultam o trunk diretamente via `/brain-query cohesive cs-briefing-{slug}` quando fragmentado.

**v1.2.2** fragmentou os tres primeiros arquivos (eram monoliticos em v1.2.1 e violavam P17 — bytes brutos 156kB / 90kB / 70kB respectivamente). **v1.2.3** fragmentou `PLUGIN_BRIEFING.md` apos auditoria detectar que o monolitico (63,934 bytes) ultrapassava o limite duro de 25k tokens da ferramenta de leitura — evidenciado por falha real do `Read` no monolitico ("File content (25648 tokens) exceeds maximum allowed tokens (25000)"). Esse caso expoe o anti-padrao de estimar tokens por bytes/4: em texto PT-BR com diacriticos e termos compostos, o tokenizador real produz **~1.5-1.6x** o que `bytes/4` sugere. Estimativas no protocolo passam a usar **bytes brutos** como referencia operacional, com gatilho de fragmentacao em ~50kB (margem de seguranca para o limite de 25k tokens).

Todos os fragmentados seguem gramatica P19 completa (frontmatter contratual, banner, edges `derived_from`/`sibling_of`, registro em `index.yaml#cohesive_sets`). Backups preservados em `.archive/v1.2.1-pre-p17-reflexive/` (3 primeiros) e `.archive/v1.2.2-pre-briefing-split/` (PLUGIN_BRIEFING).

**Outros arquivos `_core/` em v1.2.3** (medicao em bytes brutos): `ANCHOR_RESOLUTION_PROTOCOL.md` 41kB, `MODELING_AND_STACK_PIPELINE.md` 41kB, `SDD_PIPELINE.md` 37kB, `DECISION_AXES_BY_LENS.md` 35kB, `ACTIVE_TRACK_RESOLUTION.md` 17kB, `COHESIVE_FRAGMENTATION_PROTOCOL.md` 13kB, `APP_GLOBAL_INSTRUCTIONS_TEMPLATE.md` 10kB, `BRAIN_ROOT_RESOLUTION.md` 7kB, demais <7kB. Todos abaixo do gatilho de 50kB. Monitoramento contínuo: qualquer arquivo que ultrapasse 50kB entra em fila de fragmentacao reflexiva imediata.

## Resumo executivo

P19 e o "como" de P17 e P18: o **mecanismo formal** de fragmentacao. Sem P19, a divisao seria livre e capacidades poderiam ler parcialmente sem saber. Com P19:

1. Fragmentacao tem **gramatica fixa** (estrutura de arquivos + frontmatter + banner).
2. Conjunto coeso e **explicito** (lista no frontmatter + indice no grafo).
3. Leitura parcial e **detectavel** (revisores comparam consumo contra `cohesive_sets`).
4. Reuso e **uniforme** (mesmo protocolo para limite de tamanho, particao por aplicacao, Fase 2, e auto-melhoria do plugin).

## `fragment_axis` e `cohesive_unit` — o gatilho e tamanho, o corte e estrutura (v1.126.0+)

O gatilho P17 dispara por **bytes**; a cura e **estrutural**. **O plugin sabia quando avisar e nao tinha, em nenhum schema, o campo que declara ONDE um artefato pode ser cortado.**

```yaml
fragment_axis: string     # o NIVEL DE HEADING que delimita fragmento neste `kind`
cohesive_unit: true       # marca o bloco que NAO pode ser partido, ainda que
                          #   caiba na regra de tamanho
```

Medido num projeto real depois de uma fusao de artefatos: 41 artefatos de modelagem, **3.231 kB -> 6.337 kB (+96,1%)**, **33 acima do gatilho de 50 kB**, pior caso **7,6x o gatilho**. E o aviso `p17-size` dispara em cinco `kind` **sem que nenhum declare eixo de fragmentacao**.

> Sem eixo declarado e sem contrato de extensao de secao, *"fragmentar" nao e uma instrucao executavel* — **e um convite a cada agente inventar o corte, e a inventa-lo diferente**. E a consequencia compoe: **fragmentar renumera, renumerar move ancora, e mover ancora sem nocao de extensao e exatamente a operacao que produziu 722 duplicatas de slug num unico ato.**

Contrato de extensao: `_core/SECTION_EXTENSION_INVARIANT.md`.

## `carried_from` — o `append` no nivel em que o trabalho acontece (v1.126.0+)

O plugin protege ADRs com rigor — *"imutaveis apos a pipeline"*, revisao **por append, nunca por edicao**. **Isso e exemplar, no nivel do ARQUIVO.**

No nivel da SECAO, o mesmo pipeline autoriza rotineiramente absorver, promover e reescrever heading. **Nenhuma dessas operacoes tem o equivalente do append.** O marcador que existe em campo (`carried_from_trunk`) foi **inventado no ato** por quem precisou dele; nao esta em schema nenhum.

```yaml
carried_from:             # no heading absorvido, ou no frontmatter por slug
  source: string          # de onde veio
  operation: string       # em que operacao (promocao, fusao, fragmentacao)
  at: string              # em que data
```

*Uma secao movida sem proveniencia e indistinguivel de uma secao **escrita** ali.* Depois de duas ou tres promocoes, ninguem sabe qual parte de um artefato e original e qual foi absorvida — **e e exatamente essa distincao que decide se voce pode reescrever o texto ou se ele e substrato preservado de outra decisao.**
