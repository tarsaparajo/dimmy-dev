---
name: brand-assets
description: Brand Asset Generation (v1.41.0+) — gera ativos de imagem intencionais para o brand book e para o site. O agente escreve o prompt a mao (nivel de direcao de arte, carregando o universo da marca), invoca hooks/generate_image.py (chave do OpenRouter fornecida em conversa, NUNCA persistida), avalia o resultado com vision e itera, julga a harmonia da colecao, e materializa o ativo + sidecar de proveniencia (+ manifesto de tratamento humano quando a API nao cumpre o asset_spec). Aciona brand-asset-producer. Sub-capacidade de /brand (B6) e /art-direction (slots de imagem + colecoes editoriais/de produto, v1.86.0+).
argument-hint: "[--for=institutional | --for=brandbook-plate --plate=<NN> | --for=<page> | --for=collection --set=<slug> | --regenerate=<slug>]"
non_user_invocable: false
protocol_skill_role: public_invocable
allowed-tools: [Read, Write, Edit, Glob, Grep, Bash]
---

# /brand-assets — Brand Asset Generation

## Contexto

O operador quer gerar **ativos de imagem intencionais** para a marca ou para o site. Materializacao vai para `core/brand/assets/` (brand book) ou `core/art-direction/assets/` (per-section), cada ativo com um sidecar de proveniencia.

A divisao de trabalho: o **prompt e autoria do agente** (escrito a mao, nivel de direcao de arte, sem custo de token do OpenRouter na redacao); o **script `hooks/generate_image.py` so gera** (via OpenRouter); a **avaliacao com vision e do agente** — a da peca e a da colecao. A **chave do OpenRouter vem do operador EM CONVERSA, e rotacionavel, e NUNCA e persistida em artefato** (nunca em sidecar, log ou frontmatter). Dois transportes (v1.86.0+): `OPENROUTER_API_KEY` no ambiente, ou **`--key-file <path>` com permissao 0600**, lido e nunca ecoado — que existe porque num harness de agente o estado do shell **nao persiste entre chamadas**, e repetir `OPENROUTER_API_KEY=<chave>` em cada uma das dezenas de invocacoes de uma rodada faz o segredo aparecer dezenas de vezes na transcricao, que e exatamente a exposicao que a regra "nunca por flag" existe para evitar. O arquivo e apagado ao fim da rodada.

O **modelo tem default canonico `openai/gpt-image-2`** (v1.86.0+). Override continua possivel via `--model`; o que governa os **parametros** e sempre o **catalogo** (`GET /api/v1/images/models`), lido pelo script antes de montar o payload — nao a lista de exemplos de uma skill, que apodrece. **Nota que custa dinheiro:** `GET /api/v1/models`, o endpoint obvio, enumera **apenas modelos de chat**; consultar o catalogo errado leva a concluir, com confianca e erro, que o modelo de imagem nao existe.

Sub-capacidade: invocada standalone, ou como sub-passo por **`/branding`** (ativos institucionais e laminas do brand book), `/brand` (B6) e `/art-direction` (slots de imagem, modo geradas).

> **As duas familias de ativo, e por que elas nao se misturam (v1.147.0+).** Os **ativos institucionais** (`core/brand/assets/institutional/`) pertencem ao **universo da marca**, nao ao produto: a imagem que ilustra um valor no brand book, a que vira fundo de um story, a que acompanha um comunicado. Eles sao gerados a partir da `core/brand/image-direction.md` e reusados em qualquer peca institucional. Os **ativos de superficie** (`core/art-direction/assets/`) pertencem a **uma secao de uma pagina do produto**. Confundi-los produz o erro mais comum de acervo: usar no site a imagem que foi feita para o brand book (que quase sempre e mais simbolica do que a pagina precisa) ou gerar de novo, para o brand book, uma imagem que ja existia. As duas familias tem pastas, planos de demanda e sidecars proprios.

## Instrucoes

1. Acionar o agente `brand-asset-producer`.
2. Interpretar argumentos:
   - **`--for=institutional`** (v1.147.0+): gera os **ativos institucionais** da marca (assets em `core/brand/assets/institutional/`), a partir da `core/brand/image-direction.md` e do plano de demanda `_asset-plan.md`. Sao as imagens do **universo da marca** — reusadas no brand book, em stories, em comunicados —, nunca imagens de uma secao de uma pagina do produto.
   - **`--for=brandbook-plate --plate=<NN>`** (v1.147.0+): gera uma **lamina do brand book** (assets em `core/brand/brand-book/plates/`). E uma geracao de **composicao**, nao de cena: o prompt compoe o conteudo da lamina com a direcao institucional, o caso de composicao, a tipografia e a paleta travadas, e passa o **ativo institucional aprovado** como `--input-references`. Ver `skills/brandbook-method/SKILL.md`. Exige `plan_approved: true`.
   - **`--for=brand-book`**: (compatibilidade) alias historico de `--for=institutional`.
   - **`--for=<page>`**: gera as imagens dos slots de uma pagina da art-direction (`core/art-direction/assets/`).
   - **`--for=collection --set=<slug>`** (v1.86.0+): gera as pecas de um **conjunto editorial ou de produto** declarado no `_image-demand.md` (assets em `core/art-direction/assets/collections/{set}/`). E a classe de imagem que nao pertence a uma secao de uma pagina: cabecalho editorial, arte de item de catalogo, avatar de arquetipo, ilustracao de tema — gerada **uma vez** e reusada por quantas superficies a exibirem.
   - **`--regenerate=<slug>`**: regenera um ativo especifico. **(v1.86.0+)** a regeneracao passa o ativo atual como `--input-references`, o que e o que torna a operacao o que o nome diz: sem referencia, "regenerar" era gerar **outro** ativo do zero, e a instrucao da doutrina — corrigir o outlier **sem tocar nos irmaos ja aprovados** — descrevia algo que a ferramenta nao oferecia.
3. O agente sempre le a skill protocolar `image-prompt-craft`; le `core/brand/01-brand-universe.md` + `03-brand-decisions.md` como pre-condicao; **(v1.147.0+) le `core/brand/image-direction.md` quando existe — ela e a substancia OPERACIONAL do prompt, escrita nos mesmos nove eixos, e a ausencia dela e a causa medida da colecao em que cada peca esta certa e o conjunto errado**; **solicita a chave rotacionavel do OpenRouter e o slug do modelo em conversa**; escreve o prompt a mao (multi-paragrafo, nivel de direcao de arte); invoca o script; **avalia cada resultado com vision e itera (max 3 tentativas; persistindo, human-gate)**; escreve o sidecar de proveniencia (prompt verbatim, modelo, params, veredito de QA — nunca a chave).
4. **O `asset_spec` do slot governa a geracao (v1.49.0+).** Quando o ativo vem de um slot da art-direction em modo `generated`, o slot carrega um `asset_spec` (`format`, `transparency_required`, `target_dimensions`, `video_intent`) — o contrato tecnico do arquivo. O agente deriva dele os flags: `--format`, `--size`, e **`--background transparent`** quando a transparencia e exigida (a flag exige `--format png|webp` e depende de suporte do modelo).
5. **Tratamento humano quando a API nao entrega (v1.49.0+).** Video (`video_intent: still_to_video`), compositing, ou transparencia recusada mesmo com `--background transparent` nao afrouxam o spec: o agente gera a melhor still, grava uma entrada `pending` no manifesto `{assets-dir}/_asset-treatments.md` (instrucao literal + `target_filename`), e instrui o operador em conversa. Quando o operador devolve o arquivo tratado, o agente re-verifica (metadata do arquivo — canal alpha, formato, dimensoes — **mais** vision) e so entao flipa para `done`. **Ativo `pending` nao e entregue como final**; quem consome asset le o STATUS do manifesto.
6. **Passada de harmonia de colecao (v1.49.0+).** Apos um batch, o agente le o SET de ativos junto com vision e julga a coerencia cross-asset (mesmo universo, textura, luz, grao). Outliers voltam ao loop de QA; o veredito vai para `collection_qa_verdict` nos sidecars do batch. **(v1.86.0+)** o outlier e corrigido passando os **irmaos ja aprovados** como `--input-references` — a instrucao "refinar o prompt do outlier, nunca dos irmaos" so e executavel com referencia; sem ela, a correcao era um redesenho.
7. **Gate de aprovacao e fixacao (v1.86.0+).** QA de peca e harmonia de colecao aprovadas **nao** fixam o ativo: quem fixa e o operador. Apresentar o batch (o que cada peca e, o papel que cumpre, onde sera usada) e capturar a decisao. So entao a linha correspondente do `_image-demand.md` vai a `approved` com a data em `fixado em`, e o sidecar recebe `demand_ref`. **Um ativo `generated` nunca e entregue ao implementador como final** — a mesma regra que ja vale para `treatment_pending`.
8. **Reuso, nao regeracao (v1.86.0+).** Um ativo `editorial` ou `product` **aprovado** e reutilizavel por qualquer superficie: acrescente a superficie ao `consumed_by[]` do sidecar. **Nunca regerar o que ja foi aprovado** para servir uma superficie nova — regerar desfaz o gate do operador e quebra a coerencia da colecao que a passada de harmonia acabou de estabelecer.
9. Apos materializacao: aciona `/brain-map rebuild`. Os binarios sao versionados no git (o pixel aprovado e verdade de produto; o sidecar torna o prompt reproduzivel).

## Comandos de exemplo

```
/brand-assets --for=brand-book                      # imagens do brand book
/brand-assets --for=home                            # imagens dos slots da home
/brand-assets --for=collection --set=hero-editorial # um conjunto editorial (v1.86.0+)
/brand-assets --regenerate=hero-01                  # regenerar (usa o ativo atual como referencia)
```

## Pre-condicoes

- `core/brand/01-brand-universe.md` existe (o tratamento fotografico + mundo de cor alimentam o prompt).
- Operador fornece, em conversa: a chave rotacionavel do OpenRouter (por ambiente ou `--key-file` 0600). O modelo tem default canonico; informar so quando quiser outro.
- **Para `--for=collection`:** o conjunto existe no `_image-demand.md` de `core/art-direction/` (materializado no L2-bis da art-direction, sob human-gate).
- `metadata.yaml#active_track` resolvivel.

## Pos-condicoes

- Ativos `{slug}.{webp|png}` + sidecars `{slug}.md` em `core/brand/assets/institutional/`, `core/brand/brand-book/plates/` ou `core/art-direction/assets/`.
- **(v1.147.0+)** `core/brand/assets/_asset-plan.md` — o plano de demanda institucional (contagem por estado; `approved` e o unico que conta como pronto).
- Manifesto `_asset-treatments.md` na pasta de assets quando houve tratamento humano a pedir (v1.49.0+, lazy). Entradas `done` re-verificadas; entradas `pending` reportadas ao operador como pendencia aberta.
- Binarios versionados no git (`.gitattributes` marca `core/**/assets/*.{png,webp,jpg,jpeg}` como binario).
- Grafo materializado atualizado via `/brain-map rebuild`.

## Seguranca da chave

- A chave viaja SO no header da requisicao HTTPS via variavel de ambiente `OPENROUTER_API_KEY`.
- NUNCA e escrita em disco, log, flag de linha de comando ou sidecar; nunca ecoada.
- Em erro de autenticacao, a mensagem e generica (nao repassa fragmento de chave).

## Video: quando o slot pede movimento (v1.96.0+)

Roda **so** com `asset_spec.video_intent: still_to_video` (ou `media: video` no `_image-demand.md`), e **sempre depois** da still aprovada — nunca no lugar dela.

**Duas fases, duas aprovacoes.** A still passa pelo ciclo de sempre (prompt de 9 eixos -> QA com vision -> tratamento -> aprovacao). So entao o video: motion prompt (`image-prompt-craft` §Motion — camera, ritmo, fisica, atmosfera, loop, degradacao) -> `generate_video.py --image {still}` -> **aprovacao HUMANA**.

**Vision nao avalia video.** O agente pode extrair 2-3 frames e conferir continuidade com a still (mundo de cor, geografia, materia) — verificacao mecanica de coerencia, nunca juizo estetico. **Quem aprova o movimento e o operador** (P1).

**Aprovado, o ativo de registro troca:** o `.mp4` vira o ativo do slot e a still vira **proveniencia** — e o **poster** que o front-end entrega em `prefers-reduced-motion`, conexao lenta e primeiro quadro. Mesmo precedente da vetorizacao (v1.87.0).

**Chave:** a mesma do irmao — do operador, **em conversa**, rotativa, nunca persistida (`OPENROUTER_API_KEY` ou `--key-file` 0600).

**Fallback:** modelo fora do catalogo, recusa dupla do operador, ou spec que o catalogo nao entrega caem no tratamento humano (`treatment_kind: video_conversion`), que continua valido — o mecanizado e o default, o humano e a saida quando a maquina nao alcanca.

### A escada de formato web (v1.148.0+)

Ativo aprovado que vai para o **produto** passa por uma escada de tres degraus, e ela **degrada declarando**:

1. **Nativo** — o gerador ja entrega o formato web (imagens saem assim por default). Nada a fazer.
2. **Codificacao local** — ha ferramenta de codificacao disponivel: o agente converte (video para WebM, imagem para o formato web moderno) e registra a conversao no sidecar.
3. **Tratamento humano** — nao ha ferramenta: entrada `pending` com `treatment_kind: web_encoding`, instrucao literal e `target_filename`.

**Por que escada e nao exigencia.** Exigir a ferramenta transformaria uma otimizacao em bloqueio de pipeline; ignora-la entregaria video pesado ao produto sem ninguem saber. A escada resolve os dois — e a ausencia da ferramenta vira **pendencia visivel** em vez de silencio.

**A regra do poster permanece.** Convertido o video, a **still aprovada continua sendo o poster** entregue sob movimento reduzido, conexao lenta e primeiro quadro.

## Referencias

- Agente acionado: `agents/briefing/brand-asset-producer.md`.
- Skill de metodo: `skills/image-prompt-craft/SKILL.md`.
- Script gerador de imagem: `hooks/generate_image.py` (via OpenRouter; default `openai/gpt-image-2`).
- Script gerador de **video**: `hooks/generate_video.py` (v1.96.0+; via OpenRouter; default `kwaivgi/kling-v3.0-pro`). **Image-to-video**: a still APROVADA entra como primeiro frame e o prompt descreve o MOVIMENTO. A geracao e **assincrona** — o script faz o poll e, se o teto de espera estourar, sai com **exit 8** imprimindo o **id do job**, que **nao falhou**: continua no servidor e ja foi cobrado.
- Portal: `_core/DESIGN_PORTAL/imagery-archetypes/`.
- Skills que a invocam como sub-passo: **`/branding` (ativos institucionais)**, **`/brandbook` (laminas)**, `/brand` (B6), `/art-direction` (slots de imagem + `asset_spec`).
- Substancia institucional: `skills/image-direction-method/SKILL.md` -> `core/brand/image-direction.md`.
- Metodo das laminas: `skills/brandbook-method/SKILL.md`.
- Schema do sidecar: `schemas/core/brand-asset-sidecar-schema.md`.
- Schema do manifesto de tratamento humano: `schemas/core/asset-treatments-schema.md` (v1.49.0+).

ARGUMENTS: $ARGUMENTS
