# Schema: Briefing Estruturado

**Tipo:** Schema de saida estruturada
**Consumidores:** briefing-ingest, briefing-foresight, briefing-radar, briefing-resolver
**Fase:** Briefing
**Catalogo canonico de EdgeType:** `schemas/_graph/edge-schema.md` (Secao "Catalogo de Tipos") — fonte unica para todos os valores aceitos em `manual_edges[].type`.

---

## Estrutura

```yaml
---
id: briefing
schema_version: "1.0"
project_slug: "{project-slug}"
last_updated: "{ISO-8601}"
readiness_score: null | float  # 0.0 a 1.0 — preenchido pelo briefing-radar
readiness_gaps: []             # lacunas residuais para modelagem
active_branches: []            # lista de branch-slugs com branches abertas (status != merged/abandoned)

# Substrato (fragmentacao coesa P19) — atualizado pelo briefing-ingest passo 7.5
substrate_status: monolith     # monolith | cohesive_index — default monolith
growth: append_only            # v1.91.0+ — declara que o substrato SO ACUMULA (o
                               #   `## Historico de Iteracoes` e append-only por regra).
                               #   Lido por `substrate_ceiling_report` (brain_rebuild.py):
                               #   baixa a faixa do aviso de teto de 80% para 70%, porque
                               #   aqui o crescimento nao e eventual, e a regra.
iteration_log_path: null       # v1.91.0+ — null = o log vive DENTRO deste arquivo (default,
                               #   compativel com projeto jovem). Quando preenchido, o
                               #   apendice foi EXTERNALIZADO para o path declarado — que
                               #   NAO e parte do conjunto coeso (nao entra em `parts[]`,
                               #   `total_parts` nem `must_read_together_with[]`).
cohesive_set_id: null          # preenchido pelo brain-map quando substrate_status = cohesive_index

# --- Escopo NEGATIVO (v1.102.0+) ------------------------------------------
# O que o produto DECIDIU NAO SER nao tinha lugar canonico. Escopo positivo
# tem: o corpo do briefing inteiro. Escopo negativo virava frase solta numa
# secao qualquer — legivel por um humano atento, invisivel para todo mecanismo.
#
# O simetrico existe desde a v1.94.0 um nivel abaixo: `inapplicable_areas` diz
# "este DOMINIO nao se aplica a este produto". `declared_exclusions` e a mesma
# ideia no nivel do PRODUTO, e a diferenca importa: um dominio inaplicavel e
# uma constatacao; uma exclusao declarada e uma **decisao**, e decisoes tem
# autor, prazo e gatilho de revisita.
declared_exclusions:
  - item: string               # o que esta fora, enunciado como o briefing enunciaria
    reason: string             # POR QUE — obrigatorio: exclusao sem razao e
                               #   indistinguivel de esquecimento, e um leitor a
                               #   jusante nao tem como decidir se a respeita
    until: string | null       # quando a exclusao expira (marco, versao, data)
    revisit_when: string | null  # o gatilho que a reabre
    decided_at: string         # ISO-8601 — a exclusao e datada porque o produto muda
# LEITOR: `briefing-foresight` (filtra propostas que colidem), `completeness-audit`
#   (nao fabrica gap P0 sobre item excluido), `briefing-deepen` (nao aprofunda o
#   que esta fora), os tribunais (criticam a exclusao, nao a ausencia dela).
#
# > **`until`/`revisit_when` sao o que separa exclusao de decisao PERMANENTE.**
# > "Isto esta fora" e uma afirmacao sobre o produto **hoje**. Sem gatilho, ela
# > vira sobre o produto **para sempre** — e a forma mais cara de erro de escopo
# > nao e incluir o que devia ficar fora: e manter fora, por inercia, o que a
# > razao original ja nao sustenta.

# Frontmatter Padrao do Grafo (referenciar schemas/_graph/edge-schema.md + schemas/_graph/graph-snapshot-schema.md)
sources: []                    # briefing e raiz — geralmente vazio (origem da arvore)
consumers: []                  # back-filled pelo brain-map — lentes, ADRs, deliveries que derivam do briefing
manual_edges: []               # edges declaradas explicitamente
---
```

Quando `substrate_status: cohesive_index`, o frontmatter ganha mais dois campos canonicos do P19 (declarados pelo `briefing-ingest` na fragmentacao e mantidos pelo `brain-map`):

```yaml
split_axis: parts              # eixo livre — briefing nao se encaixa em clients/applications/phases
parts:
  - discriminator: <id-1>      # ex.: 01-fundacao
    path: briefing/{path-relativo-da-parte-1}
  - discriminator: <id-2>
    path: briefing/{path-relativo-da-parte-2}
total_parts: <int>
```

> **Nota sobre o grafo.** O briefing e raiz da arvore semantica do projeto — `sources` geralmente vazio. Lentes, gates e deliveries declaram o briefing como source, e o `brain-map` back-filla `consumers` neste arquivo. Em fragmentacao coesa, **lentes/gates/deliveries declaram source apontando para o indice ou para uma parte especifica** — quando apontam para parte, o `brain-map` deriva `derived_from` (parte → indice) e `sibling_of` (parte ↔ parte) automaticamente, e revisores cobram leitura coesa.

## Corpo do Briefing — Contrato de Forma

O corpo do briefing e **prosa tecnica densa em Markdown**, agnostica de stack, organizada em titulos (`##`) e subtitulos (`###`) que **emergem do conteudo capturado**. Nao ha esqueleto fixo de secoes — a topologia do documento e funcao do que o produto e, nao de um template. Dois projetos diferentes podem ter titulos com nomes diferentes para conteudos analogos. Ha apenas duas constantes do briefing-mestre, e ambas sao apendices fixos: o `## Historico de Iteracoes` (log append-only) e — quando aplicavel — referencias a branches via frontmatter.

### Forma

Paragrafos narrativos tecnicos e concisos, com densidade informacional alta por paragrafo. Tabelas quando comparam dimensoes, listam atores com atributos ou expressam matriz (ex.: estado x evento, persona x jornada). **Negrito** em termos canonicos do dominio na primeira ocorrencia da secao. Vocabulario tecnico consolidado de dominio (DDD, bounded context, persona, jornada, NFR, etc. — termos canonicos em ingles conforme convencao do plugin) sem reinventar nomenclatura, mas **sem comprometimento com stack concreta**: o briefing pode dizer "o sistema valida CNPJ junto a Receita Federal antes de emitir nota fiscal", mas nao diz "via chamada REST POST /api/v1/cnpj/validate retornando JSON". A primeira e intencao; a segunda e decisao de stack que pertence a modelagem (Lente 12 — Integracoes).

### Proibido

**Blocos de codigo de qualquer linguagem.** Briefing e narrativa pura — nao contem ` ```yaml `, ` ```json `, ` ```sql `, ` ```python `, ` ```ts `, ` ```bash ` nem qualquer outra forma de codigo embutido. Quando o operador injeta um trecho de codigo (script, schema, payload, contrato de API, exemplo de configuracao), o agente **transforma o conteudo em paragrafo descritivo**: explica o que aquele codigo faz conceitualmente, quais entradas e saidas mobiliza, qual fluxo expressa, quais regras carrega — mas o codigo em si nao entra no documento. Briefing e agnostico de stack e de sintaxe; modelagem e o lugar onde codigo vira artefato (lentes carregam ` ```yaml ` de OpenAPI, ` ```json ` de payloads, ` ```sql ` de schemas — Principio Inviolavel 15). Confundir as fases e anti-padrao operacional bloqueante.

Bullet points e listas com hifen (`- item`) **como forma narrativa primaria**. Listas so sao aceitas quando o conteudo e genuinamente enumerativo, curto e nao pede prosa (ex.: tres permissoes discretas de um ator que nao se beneficiam de paragrafo). Default e paragrafo.

Numeracao de secoes fixa do tipo `## 1. Visao Geral`, `## Secao 3`, `## 3. Atores`. Titulos descrevem o conteudo, nao a posicao. A unica numeracao toleravel e a do apendice fixo `## Historico de Iteracoes`.

Esqueletos com secoes vazias aguardando preenchimento. Secao que nao tem conteudo ainda **nao existe** no documento.

### Decomposicao Semantica em Secoes Dinamicas

Quando o operador injeta conteudo no briefing, o `briefing-ingest` decompoe a fala em **eixos semanticos** e roteia cada fragmento para o titulo/subtitulo correspondente — criando-o se ainda nao existe, ou aumentando o paragrafo existente quando ja existe.

Exemplos de eixos que podem emergir (catalogo orientativo, nao exaustivo nem obrigatorio): visao e proposta de valor; publico-alvo e personas; dominios e contextos do negocio; jornadas criticas; integracoes com sistemas externos; superficies de cliente; restricoes regulatorias; hipoteses de modelo de negocio; cenario competitivo; premissas de time e stack pre-existente; expectativas de timeline; riscos conhecidos. A escolha do titulo nao vem de uma tabela rigida — vem da **semantica do que o operador disse** e do vocabulario ubiquo emergente do produto.

**Regra de granularidade:** quando o operador menciona uma dimensao pela primeira vez, mesmo que com uma unica frase, o agente cria a secao e escreve essa frase como paragrafo inicial. Em iteracoes posteriores, novo conteudo sobre aquela dimensao e fundido naquele paragrafo (expandindo-o) ou divide-o em subtitulos quando o volume justifica. **A secao comeca pequena e cresce — nunca nasce vazia esperando preenchimento.** Cada projeto tem topologia propria que reflete sua natureza.

### Apendice fixo — Historico de Iteracoes

> **`iteration_log_path` e o teto duro (v1.91.0+).** Este apendice e **append-only por regra** — uma entrada por iteracao, "nunca remover entradas anteriores" — e vive dentro de um arquivo com **teto duro de 50.000 bytes** (P19). **Duas regras que se contradizem no tempo:** um log que so cresce sob um teto que nao cede colide **sempre**; a unica variavel e quando, e ela e funcao da frequencia de canonizacao. Com entradas de ~5 kB (elas sao substanciais, porque descrevem o que mudou e por que), o log sozinho consome o teto inteiro em cerca de dez iteracoes — e o indice ainda precisa carregar a tabela de navegacao, a linguagem ubiqua e o inventario taxonomico.
>
> **A unica remediacao que o P19 oferece e semanticamente ERRADA aqui.** A fragmentacao coesa existe para conjuntos cujas partes **devem ser lidas juntas**: os fragmentos carregam `must_read_together_with[]` e um banner declarando que a leitura isolada e anti-padrao. **Um changelog cronologico e o oposto exato** — as entradas antigas sao frias por natureza, e ninguem precisa ler a Iteracao 3 para entender a 15. Aplicar P19 a ele produziria um conjunto coeso cujas partes **nao sao coesas**.
>
> **Campo canonico:** `iteration_log_path` no frontmatter do briefing. Default: `null` (o log vive dentro do proprio arquivo — compativel com projeto jovem). Quando o indice se aproxima do teto, o log e **externalizado** para `briefing/iteration-log/NN-{faixa-de-versao}.md`, com **ponteiro no vivo** e conteudo preservado byte a byte.
>
> **O apendice externalizado NAO e uma parte do conjunto coeso.** Ele nao entra em `total_parts`, nem em `parts[]`, nem nos `must_read_together_with[]`. O schema precisa dizer isso, porque a alternativa e cada projeto decidir sozinho — e metade decidir errado.
>
> **Arquivamento PREVENTIVO, nao na travessia.** A rotacao acontece a **70-80% do teto**, e nao quando ele estoura — porque o estouro sempre acontece **no meio de outra operacao** (e a operacao que acrescenta a entrada que estoura o limite), que e o pior momento possivel para reestruturar substrato. Um projeto real colidiu **tres vezes**, e a terceira exigiu mover 12.748 bytes para arquivo **antes de comecar** a ingestao.


Apos todo o corpo emergente, o briefing termina com a secao `## Historico de Iteracoes`, contendo log append-only **em prosa**, uma entrada por iteracao em paragrafo proprio, com timestamp ISO-8601, identificador da iteracao, resumo do que mudou e (quando aplicavel) referencia a branch de origem. Nao usar bloco YAML — manter como prosa tabelar ou paragrafo curto. Estrutura sugerida por entrada:

> **Iteracao N — {ISO-8601} — action: {ingest | foresight_accepted | foresight_rejected | radar_gap_filled | resolver_applied | evolving_update | branch_propagation | gate_consolidation | canonization_promotion}.** Sumario do que mudou nesta iteracao. Secoes afetadas: lista descritiva. Branch de origem (se aplicavel): {branch-ref}.

> **Nota (v1.69.0).** Os dois ultimos valores sao as **escritas autorizadas no trunk apos o congelamento**, ambas gravadas pelo `evolving-router` no fluxo de merge e detalhadas na secao "Imutabilidade do Trunk": `gate_consolidation` (v1.7.0+, §8.1 passo 7) e `canonization_promotion` (v1.69.0+, §8.1bis). Ate v1.68.0 nenhum dos dois constava desta lista, embora `gate_consolidation` ja fosse escrito — drift de enum corrigido nesta release.

Em modo branch (`branch-briefing.md`), o apendice de iteracoes refere-se exclusivamente a iteracoes da branch — nao toca o trunk nem o consolidado.

### Bump de `version` — REGRA OWNED (v1.34.0)

O campo `version:` do frontmatter do briefing **DEVE avancar a cada iteracao que muda o corpo**, seguindo SemVer por magnitude. Donos do bump: `briefing-ingest` (passo 6 do seu Fluxo) e `/evolve-briefing`. Nenhum outro agente escreve `version`.

| Bump | Quando | Exemplo |
|------|--------|---------|
| **MAJOR** (`X+1.0.0`) | Mudanca de escopo/direcao do produto | pivot; remocao/reinterpretacao de secao macro; contradicao resolvida que muda premissa |
| **MINOR** (`X.Y+1.0`) | Conteudo substantivo NOVO | nova secao `##`; nova capability; novo eixo de dominio (caso comum de `/ingest`) |
| **PATCH** (`X.Y.Z+1`) | Refinamento pontual | reescrita de paragrafo; correcao; detalhamento sem novo eixo |

**Razao (anti-desync):** `briefing.version` e a referencia do `core_drift_index` (drift briefing↔core, em `schemas/_graph/graph-snapshot-schema.md#core_drift_index`). Uma versao que estagna enquanto o corpo evolui **cega o unico detector de drift do plugin**. Validadores emitem finding `stale_briefing_version` (severidade `medium`) quando o corpo do briefing tem `last_modified` mais novo que a ultima iteracao que bumpou `version`.

---

## Regras de Validacao

1. Todo paragrafo deve usar linguagem tecnica concisa em portugues brasileiro (operador em portugues) ou no idioma do operador, com termos tecnicos consolidados (DDD, bounded context, persona, jornada, NFR, etc.) em ingles conforme convencao do plugin. Acentuacao e diacriticos preservados (Nivel 2 da convencao de idioma).
2. Termos tecnicos canonicos permanecem em ingles e sao escritos em **negrito** na primeira ocorrencia da secao em que aparecem.
3. Informacao ausente nao gera campo `null` — gera **ausencia de paragrafo**. O briefing nao tem placeholders.
4. O `readiness_score` (frontmatter) e calculado pelo `briefing-radar` com base na cobertura das **dimensoes semanticas** necessarias para Onda 0 — nao por presenca de titulos especificos.
5. O apendice `## Historico de Iteracoes` e append-only — novas entradas sao adicionadas, entradas anteriores nunca removidas.
6. Quando uma dimensao do dominio (DDD bounded context) for mencionada, o paragrafo deve preservar o vocabulario ubiquo emergente: nomes de bounded contexts, entidades-chave, operacoes-chave aparecem em **negrito** e sao reusados consistentemente nas secoes que os referenciam.
7. Quando um ator for mencionado, o paragrafo descreve seu papel, ao menos um objetivo e ao menos uma interacao com o sistema. Atores sem objetivo ou sem interacao indicam underspecification.
8. `active_branches` e `tracks` (frontmatter) sao mantidos atualizados pelo `evolving-router` (criacao de branch) e pela skill `/track`. Nenhum agente de briefing altera esses campos.
9. Quando uma entrada do apendice `## Historico de Iteracoes` registra `action: branch_propagation`, ela deve referenciar a branch de origem em prosa (`{branch-ref}`) — vincula a entrada ao manifesto da branch.
10. **Idioma do produto (v1.0.0+)** vive como configuracao canonica em `metadata.yaml#product_locales` (ver `schemas/project/metadata-schema.md` regra 20). O briefing pode mencionar mercados-alvo e adaptacao cultural por mercado em prosa, mas nao decide locales — fonte canonica e `metadata.yaml`. O `briefing-radar` consulta `metadata.product_locales` para liberar readiness; ausencia bloqueia avanco para a Onda 0 com mensagem orientando `/init` ou `/migrate-project`.
11. **Topologia emergente sem esqueleto fixo.** Validadores que esperam "secao X obrigatoria" falham por construcao — readiness e avaliado por **cobertura semantica** de dimensoes (capturadas via `briefing-radar`), nao por presenca de titulos especificos. Briefing valido pode ter tres titulos ou trinta, dependendo da natureza do produto e do estagio da iteracao.
12. **Sem codigo embutido.** O corpo do briefing nao contem nenhum bloco ` ``` ` em nenhuma linguagem. Validadores que detectarem qualquer cerca de codigo no corpo (excluindo frontmatter YAML) emitem finding `narrative_form_violation` severidade `critical` bloqueante. Codigo pertence a modelagem (lentes), nao ao briefing. Operador que injeta codigo tem o conteudo transformado em paragrafo descritivo pelo `briefing-ingest`.
13. **Sem numeracao posicional de titulos.** Titulos sao descritivos, nunca posicionais. Validadores que detectarem `## N. ` ou `## Secao N` (com N numero) no corpo emitem finding `positional_heading` severidade `critical` bloqueante. Excecao unica: o apendice fixo `## Historico de Iteracoes` (sem prefixo numerico — apenas a label literal).

---

## Fragmentacao Coesa do Briefing (P19, v1.4.0+)

O briefing-mestre (`briefing/briefing.md`) e os briefings de branches (`briefing/branches/{NNN}-{slug}/branch-briefing.md`) sao **substratos vivos** — crescem com cada iteracao do operador. Quando um deles ultrapassa o gatilho operacional de **50kB de bytes brutos**, o `briefing-ingest` (passo 7.5 do seu fluxo) propoe fragmentacao coesa via human-gate, conforme `_core/COHESIVE_FRAGMENTATION_PROTOCOL.md`.

> **v1.7.0+:** o arquivo `briefing-consolidated.md` foi descontinuado. A fonte viva canonica e o trunk (ou seu conjunto coeso quando fragmentado por P19). Branches consultam o trunk diretamente via `/brain-query cohesive {cohesive_set_id}` quando fragmentado, ou leitura direta quando monolito.

### Eixo de fragmentacao

`split_axis: parts` (eixo livre — briefing nao se encaixa em `clients`/`applications`/`phases`). Discriminadores derivam dos titulos `##` agrupados por afinidade semantica, propostos pelo agente baseado na topologia atual do briefing. Composicao concreta varia por projeto.

### Estrutura gerada

```
briefing/
  briefing.md                                # indice canonico (apos fragmentacao)
  briefing/                                  # subpasta com nome igual ao base
    parts/
      01-fundacao.md                         # parte: visao + posicionamento + atores
      02-dominios-e-jornadas.md              # parte: dominios DDD + bounded contexts + jornadas
      03-integracoes-e-superficies.md        # parte: integracoes + superficies de cliente
      04-restricoes-e-contexto.md            # parte: restricoes, premissas, contexto adicional
      ...
```

Para branches:

```
briefing/branches/{slug}/
  branch-briefing.md                         # indice da branch
  branch-briefing/
    parts/
      ...                                    # discriminadores derivados da topologia da branch
```

### Frontmatter contratual de cada parte

Cada arquivo-parte abre com frontmatter conforme `_core/COHESIVE_FRAGMENTATION_PROTOCOL.md`:

```yaml
---
parent: briefing/briefing.md                 # ou briefing/branches/{slug}/branch-briefing.md
split_axis: parts
discriminator: <id-da-parte>
must_read_together_with:
  - briefing/briefing/parts/<irma-1>.md
  - briefing/briefing/parts/<irma-2>.md
reading_contract: fragment_of_cohesive_set
cohesive_set_id: cs-briefing-{slug}          # ou cs-branch-briefing-{slug}
---
```

### Banner visivel em cada parte

Apos o frontmatter, antes do conteudo, banner P19 padrao (texto fixo conforme protocolo). Capacidades que produzem parte usam exatamente a forma canonica para deteccao por regex.

### Cohesive set IDs canonicos

| Substrato | Cohesive set ID |
|-----------|-----------------|
| `briefing/briefing.md` (trunk) | `cs-briefing-{slug}` |
| `briefing/branches/{NNN}-{branch-slug}/branch-briefing.md` | `cs-branch-briefing-{branch-slug}` |

> **Nota v1.7.0:** o cohesive set ID `cs-briefing-consolidated-{slug}` foi removido — `briefing-consolidated.md` foi descontinuado. Cohesive sets de branches usam o `branch-slug` canonico (sem prefixo numerico de pasta — o prefixo `NNN-` e apenas convencao de filesystem, nao identidade canonica). Ver `_core/BRANCH_FOLDER_NAMING.md`.

`{slug}` e `{branch-slug}` derivam de `metadata.yaml#project_slug` e do slug da branch respectivamente.

### Edges materializados pelo brain-map

Ao detectar fragmentacao do briefing, o `brain-map` materializa em `_graph/edges.yaml`:

- `derived_from`: cada parte → indice (1-via).
- `sibling_of`: cada par de partes irmas (simetrico).

E em `_graph/index.yaml#cohesive_sets`:

```yaml
cohesive_sets:
  cs-briefing-{slug}:
    parent: briefing/briefing.md
    split_axis: parts
    parts:
      - briefing/briefing/parts/<id-1>.md
      - briefing/briefing/parts/<id-2>.md
    total_parts: <int>
```

### Skill canonica de leitura coesa

`/brain-query cohesive cs-briefing-{slug}` retorna indice + todas as partes em ordem de leitura recomendada. Capacidades de briefing (`briefing-ingest`, `briefing-radar`, `briefing-resolver`, `briefing-foresight`) e capacidades downstream (revisores, lentes, gates) que precisam ler o briefing fragmentado usam essa query como ponto de entrada.

### Finding `partial_substrate_read` em revisores

Revisor que detecta capacidade lendo apenas o indice ou apenas uma parte do briefing (sem ler o conjunto coeso) emite finding `partial_substrate_read` severidade `critical` bloqueante. Decisao tomada sobre evidencia parcial — readiness, modelagem ou revisao baseada em fragmento isolado e anti-padrao operacional.

### Quando NAO fragmentar

Briefings pequenos (abaixo de 50kB) permanecem monolito. Fragmentacao prematura (poucos paragrafos divididos em muitas partes minusculas) e tao anti-padrao quanto fragmentacao tardia. O gatilho de 50kB e o **piso operacional** — abaixo dele, manter monolito.

---

## Bloco "Apontamento Canonico para `core/{tema}/`" (v1.8.0+, cravado retroativamente em v1.9.1)

Quando o briefing aponta para artefatos da pasta `{repo-root}/core/` via `/ingest --from-core`, o `briefing-ingest` agent adiciona ao final da secao alvo do briefing (ou de um part fragmentado) o **bloco canonico "Apontamento Canonico para `core/{tema}/`"**. Esta estrutura e canonica desde v1.8.0 mas foi formalmente cravada no schema do briefing em v1.9.1.

**Forma canonica do bloco:**

```markdown
### Apontamento Canonico para `core/{tema}/` — Verdade Empirica para Modelagem

Esta secao do briefing apresenta {tema} de forma **narrativa e organizada** (canonica). A **verdade empirica detalhada** — incluindo snippets reais executados em validacao empirica, schemas validados, decision logs com rastreabilidade — vive em `core/{tema}/` no monorepo do projeto (fora do brain, irma de `{slug}-brain/` e `{slug}-app/`).

**Instrucao canonica para as lentes da modelagem (Ondas 0-8):** ao modelar qualquer aspecto de {tema}, **consultar obrigatoriamente** os artefatos abaixo em `core/{tema}/`. Estes documentos foram produzidos em validacao empirica e contem o nivel de detalhe que esta sub-secao do briefing nao carrega.

| Lente afetada | Artefato canonico em `core/{tema}/` | O que olhar |
|---|---|---|
| Lente N | `path/relativo/ao/artefato.md` | breve descricao do que essa lente extrai |
| ... | ... | ... |

**Politica:** durante a modelagem, divergencias entre briefing e `core/{tema}/` sao **resolvidas pelos artefatos do `core/` como fonte da verdade empirica** — o briefing carrega a narrativa canonica, mas o `core/` carrega o lastro operacional validado.

**Estrutura do `core/{tema}/`:**

(arvore textual com pastas/subpastas/arquivos canonicos da pasta `core/{tema}/` — tabela viva mantida pelo `project-structure-curator` v1.9.0+)
```

**Regras canonicas do bloco:**

1. **Cabecalho fixo:** `### Apontamento Canonico para \`core/{tema}/\` — Verdade Empirica para Modelagem`
2. **Cabecalho alternativo para artefato unico:** `### Apontamento Canonico para \`core/{tema}/{arquivo}.md\` — Verdade Empirica para Modelagem` (quando o apontamento e a um arquivo especifico, nao a tema completo).
3. **Tabela de lentes afetadas:** sempre presente, mesmo que com 1 linha. Cada linha lista uma lente que consulta o artefato `core/` durante a modelagem (extraido do header canonico `related_lenses[]` se preenchido, OU inferido pelo `briefing-ingest` baseado no contexto).
4. **Politica canonica de divergencia:** sempre incluida verbatim. Reforco a doutrina inviolavel.
5. **Estrutura do `core/{tema}/`:** arvore textual atualizada pelo `project-structure-curator` v1.9.0+ (sub-passo final do `/brain-map rebuild`). Operador nao mantem manualmente.

**Materializacao bidirecional no grafo:**

Quando o bloco existe no briefing E o header canonico do artefato `core/` aponta de volta (`pointed_from_briefing: true` + `pointed_from_anchors[]` contem o path da secao do briefing), o `brain-map rebuild` materializa edges `empirical_anchor` (forward Brain -> core) + `empirical_anchor_reverse` (backward core -> Brain) no grafo. Detalhes em `schemas/_graph/edge-schema.md#regras-especificas-de-empirical_anchor-v180`.

**Reviewers (briefing-radar + gap-radar) consomem este bloco:** detectam drift entre `briefing.version` corrente e `core_artifact.briefing_version_at_last_update` via `_graph/index.yaml#core_drift_index[]` (preenchido por `brain-map`). Finding `core_drift` emitido com severidade `info`/`medium`/`high`/`critical` (NAO bloqueante).

---

## Imutabilidade do Trunk

O briefing trunk (`briefing.md`) **congela** quando a pipeline avanca para a fase de Modeling. A partir desse ponto, o trunk e um snapshot historico imutavel que registra o briefing original que fundamentou a pipeline horizontal.

**O que pode alterar o trunk apos congelamento:**
- **Nada em circunstancias normais.** O trunk e imutavel. O **corpo narrativo** do trunk nunca e reescrito por nenhuma das excecoes abaixo.
- **Excecoes autorizadas — lista exaustiva e fechada:**
  1. **Correcao de erro factual** (typo, dado incorreto) via fix direto (Rota E) com registro no `iteration_log`. Isso NAO e alteracao de conteudo — e correcao de registro.
  2. **Append ao `iteration_log` na consolidacao de merge** (v1.7.0+): entrada `action: gate_consolidation` gravada pelo `evolving-router` no passo 7 do §8.1, ao consolidar os gates da branch ao trunk. Escrita cirurgica, restrita ao apendice `## Historico de Iteracoes`, exclusiva daquele passo.
  3. **Promocao human-gated do bloco "Apontamento Canonico"** (**novo em v1.69.0, Canonize 360**): no fecho do merge, o `evolving-router` (§8.1bis) apresenta lado a lado o bloco como existe no briefing da branch e a secao correspondente do trunk (ou sua ausencia), e — **sob aprovacao explicita do operador, por substrato** — atualiza-ou-cria **cirurgicamente** esse bloco em `briefing/parts/<part>.md`, acompanhado do append `action: canonization_promotion` ao `iteration_log`. Escrita **limitada ao bloco** "Apontamento Canonico" (cabecalho + tabela de lentes + politica + arvore de estrutura), **human-gated**, **exclusiva daquele passo do fluxo de merge**. Em recusa, nada e escrito no trunk. O **corpo narrativo permanece intocado**.
- **Fora desta lista:** qualquer outra escrita no trunk pos-congelamento exige o **fluxo de reabertura explicita do trunk** coordenado pelo `evolving-router` (human-gate enfatico, raro). As excecoes 2 e 3 sao deliberadamente estreitas e pertencem ambas ao fluxo de merge do `evolving-router` — nenhuma delas e rota de contorno da imutabilidade.

## Briefing pos-congelamento (v1.7.0+)

Apos o congelamento do trunk, a visao acumulada do produto continua vivendo
em `briefing/briefing.md` (e seu conjunto coeso `briefing/parts/` se
fragmentado por P19) — **a fonte viva canonica**. Branches que necessitam
contexto macro consultam esse trunk diretamente via `/brain-query cohesive
{cohesive_set_id}` quando fragmentado, ou leitura direta quando monolito.

Nao ha mais arquivo derivado tipo "consolidado" mantido sincronizado por
regras de lifecycle — o conjunto coeso ja entrega a mesma necessidade de
"visao macro lida-em-conjunto" com custo zero de regeneracao.

**Antes do congelamento** (fase de Briefing): trunk e editavel normalmente
via `briefing-ingest` com sistematizacao preview.

**Apos o congelamento** (fase de Modeling em diante): trunk congela.
Evolucao opera via branches que escrevem em
`briefing/branches/{NNN}-{branch-slug}/branch-briefing.md`. Branches leem o
trunk como contexto macro (read-only).

## Evolution Branches

Novas demandas que exigem modelagem sao construidas em **evolution branches** separadas (`briefing/branches/{branch-slug}/`), com seu proprio briefing escopado e proprio `iteration_log`.

Cada branch tem:
- `branch-briefing.md` — segue este mesmo schema com campos adicionais (`parent_briefing_version`, `branch_ref`, `scope`).
- `branch-manifest.md` — metadata de tracking (schema: `schemas/project/branch-manifest-schema.md`).

**Versionamento proprio do `branch-briefing.md` (cravado em v1.69.0).** O `branch-briefing.md` carrega **`version` propria**, iniciada em `0.1.0` na criacao da branch (template: `templates/brain/branch-briefing.md`), **alem** de `parent_briefing_version` — a versao do trunk no momento em que a branch foi aberta, que fica congelada como lastro de proveniencia e nao acompanha bumps posteriores da branch. As duas nao se confundem: `version` mede a evolucao **da branch**; `parent_briefing_version` registra **de onde ela partiu**.

Consequencia direta da canonizacao track-aware (v1.69.0+, Canonize 360): **canonizar dentro de uma branch bumpa a `version` do proprio `branch-briefing.md` — nunca a do trunk.** O `/canonize` grava o bloco "Apontamento Canonico" no briefing da **track ativa** (`type=trunk` -> `briefing/parts/<part>.md`, comportamento historico inalterado; `type=branch` -> `briefing/branches/{NNN}-{slug}/branch-briefing.md` ou suas `parts/`), e o bump acompanha o alvo. O **artefato** `core/{tema}/` permanece **global** (nao track-scoped) — o que resolve pela track e o **apontamento**. A deteccao de drift acompanha: artefato ancorado em branch compara sua `briefing_version_at_last_update` contra a versao do **branch-briefing**, nao contra a do trunk. Contrato normativo: `_core/ACTIVE_TRACK_RESOLUTION.md#481-canonizacao-track-aware`.

Criterio para abertura de branch vs. ajuste direto:
- **Abre branch**: demanda que exige modelagem (Rotas A, B ou C do evolving-router).
- **Nao abre branch**: fix isolado (Rota E) ou ajuste em SDD sem impacto em modelagem (Rota D).

Estrategias de propagacao em merge de branch (v1.7.0+):

- **append**: adiciona informacao nova sem contradizer existente.
- **extend**: expande algo existente sem alterar semantica.
- **replace**: altera semantica existente — evento serio com human-gate enfatico.

**Nota v1.7.0 (precisada em v1.69.0):** apos congelamento do trunk, o trunk
continua imutavel. Merge do **conteudo narrativo** de uma branch para
`briefing/briefing.md` exige reabertura do trunk via processo especial
coordenado pelo `evolving-router` — nao e fluxo padrao. O fluxo padrao apos
congelamento mantem o conhecimento da branch dentro de
`branches/{NNN}-{branch-slug}/`, com referencia cruzada visivel via grafo,
sem reescrever o trunk.

As duas escritas cirurgicas listadas em "Imutabilidade do Trunk" (append ao
`iteration_log` na consolidacao de gates, §8.1 passo 7 do `evolving-router`;
e promocao human-gated do bloco "Apontamento Canonico", §8.1bis, v1.69.0+)
**nao sao excecao a esta nota** — nenhuma delas mescla narrativa de branch no
trunk. A primeira escreve so no apendice de iteracoes; a segunda so no bloco
de apontamento, que e ponteiro para `core/`, nao conteudo de briefing.
