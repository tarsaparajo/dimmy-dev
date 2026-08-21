---
name: design
description: Design Meta-Orchestrator (v1.41.0+; agrega as tres suites desde v1.150.0) — orquestrador guarda-chuva de Design. Agrega /branding (a marca FORA do produto), /uiux (a marca DENTRO dele) e /content (tudo que e escrito), reportando os tres rosters contra os seus denominadores declarados. Le o grafo + core/ e mostra o estado da etapa (quais substratos existem, gates pendentes), recomenda o proximo comando, ou percorre a sequencia completa parando em cada human-gate. Roteia para /product-defense, /brand, /wireframes, /art-direction, /brand-assets — nunca duplica logica, sempre delega. Modo `consolidate` (v1.52.0+) deriva o design system portavel em core/design-system/.
argument-hint: "[status | next | run | consolidate | --suite=branding|uiux|content]"
non_user_invocable: false
protocol_skill_role: public_invocable
allowed-tools: [Read, Glob, Grep, Bash]
---

# /design — Design Group Orchestrator

## Contexto

> **(v1.150.0+) O `/design` e o META-ORQUESTRADOR das tres suites.** Ele agrega `/branding` (a marca **fora** do produto), `/uiux` (a marca **dentro** dele) e `/content` (tudo que e **escrito**), e continua orquestrando a cadeia que sempre orquestrou. **Nada do que ele fazia some** — o modo `consolidate` continua sendo dele, e a sequencia canonica abaixo permanece valida.
>
> **A regra de pertencimento** (`_core/DESIGN_SUITE_PROTOCOL.md`): *uma capacidade pertence a suite cujo OBJETO ela governa — nao a fase em que roda, nem ao arquivo que escreve.* Duas perguntas resolvem: **o usuario pode interagir com isto?** (sim -> `/uiux`); **o valor primario esta no texto?** (sim -> `/content`; nao -> `/branding`).

O operador quer orquestrar o **grupo transversal de Design** (Brand & Front-end) — a sequencia de capacidades que produz, do briefing, a defesa do produto, a identidade de marca, os wireframes e a direcao de arte de front-end, com ativos de imagem opcionais. Esta skill e um **router fino**: ela le o estado e roteia para as skills das capabilities, nunca duplica a logica delas.

A sequencia canonica (recomendada, nao bloqueio duro):

```
briefing (+ core/product-vision/)
  -> /product-defense -> core/product-defense/
  -> /brand           -> core/brand/            (consome product-defense)
  -> /wireframes      -> core/wireframes/       (consome product-vision + product-defense)
  -> /art-direction   -> core/art-direction/    (consome wireframes x brand — pre-condicao HARD)
        ↳ /brand-assets (sub-capacidade: imagens do brand book + slots do site
                           + colecoes editoriais/de produto, v1.86.0+)
```

## Instrucoes

Interpretar o argumento:

- **`--suite=branding|uiux|content`**: delega ao orquestrador da suite correspondente (`/branding`, `/uiux`, `/content`) com o mesmo modo. Atalho — nunca reimplementa.
- **`status`** (default, sem args): **(v1.150.0+)** reportar as **tres suites**, cada uma contra o seu **roster declarado** — *"N capacidades elegiveis, M materializadas, K `not_applicable` com razao"*. `not_applicable` **exige razao**: uma capacidade pulada sem razao e indistinguivel de uma esquecida. **Nunca reportar so o que existe** — um status que lista os artefatos encontrados mede o proprio conjunto, da 100% em qualquer estado, e por isso nao informa nada. Mais, no detalhe de cada substrato do grupo:
  - **product-defense / brand / wireframes / art-direction / assets** — cada um: ausente | em progresso (com o estagio/camada corrente lido do `stage_progress`/`layer_progress` no README do tema) | completo pre-canonical | canonizado (`pointed_from_briefing: true`).
  - **(v1.86.0+) `assets` ganha lastro estruturado.** O estado sai do **`_image-demand.md`** de `core/art-direction/` — contagem por estado (`pending` / `generated` / `treatment_pending` / `approved` / `waived`) em vez de inferencia por presenca de arquivo. **`approved` e o unico que conta como pronto:** um ativo `generated` existe em disco e nao passou pelo gate do operador, e ate aqui ele era indistinguivel de um ativo fixado.
  - **design-system (v1.52.0+)** — a consolidacao derivada: ausente | derivado | stale (fonte mudou apos a ultima consolidacao — sugerir `/design consolidate --refresh`).
  - Gates pendentes por capability.
  - **Recomendar o proximo comando** com racional (ex.: "product-defense completo, brand ausente -> rode `/brand`").
- **`next`**: resolver o proximo passo da sequencia e disparar a skill da capability correspondente (delega — nunca reimplementa). Se a sequencia esta completa, informar.
- **`run`**: percorrer a sequencia completa capability a capability, disparando cada skill em ordem, **parando em CADA human-gate**. Os gates internos de estagio/camada de cada capability continuam valendo (o run nao os pula); entre capabilities ha um gate de continuacao ("product-defense pronto — seguir para /brand?"). **(v1.86.0+)** o `run` passa a incluir o passo de **assets**: fechada a art-direction com `image_mode: generated`, disparar `/brand-assets` para os slots e para cada conjunto declarado no `_image-demand.md`. Ate a v1.85.0 esse passo existia so na **prosa** do metodo ("os slots viram ativos reais via `/brand-assets` apos o L2") e o `run` nao o disparava — enquanto o `status` ja listava `assets` como estado observavel. Uma sequencia que observa um passo e nao o executa deixa o operador com um estado permanentemente "em progresso" e nenhuma acao que o feche.
- **`consolidate [--refresh]`** (v1.52.0+): derivar o **design system portavel** em `core/design-system/` — a consolidacao das fontes de design ja canonizadas (brand + art-direction + wireframes), para servir de referencia fora do desenvolvimento deste app. Delega ao agente `art-director` em modo consolidacao (passo 10 do agente). Pre-condicao: art-direction canonizada (L4 completa). `--refresh` re-deriva pos-Stack-Gate, nomeando a ferramenta concreta de DTCG/tokens do ADR da Lente 7 Fase 2. **Artefato DERIVADO** (`no reverse writes`, nunca canonizavel) — nao muda as fontes. **(v1.87.0+)** a saida **primaria** e a **folha unica** (`design-system.md`, `ds_doc_kind: portable_sheet`): auto-contida, para quem recebe a identidade **fora** deste projeto. Os sete documentos por assunto permanecem como detalhamento, para quem trabalha dentro dele. A inversao existe porque o proposito declarado do artefato e portabilidade, e sete arquivos com referencias cruzadas entre si e o formato menos portavel possivel para essa finalidade.

Regras:

- **Delega, nunca duplica.** `/design` nunca materializa substrato **por conta propria** — ele chama `/product-defense`, `/brand`, `/wireframes`, `/art-direction`, `/brand-assets`. **(v1.52.0+)** o modo `consolidate` tambem delega — ao agente `art-director` (membro do grupo) em modo consolidacao; delegacao a agente do grupo tambem e delegacao, nao duplicacao. A consolidacao produz artefato DERIVADO (projecao), nao decide nada de design.
- **Composicao soft.** A sequencia canonica e recomendacao. O operador pode rodar as capabilities fora de ordem; `/design status` mostra o que falta.
- **Pre-condicoes respeitadas.** `/design next`/`run` respeita as pre-condicoes de cada capability (a art-direction so dispara com wireframes + brand-decisions presentes; senao, recomenda rodar os que faltam primeiro).

## Comandos de exemplo

```
/design status    # estado da etapa + proximo comando recomendado
/design next      # dispara o proximo passo da sequencia
/design run       # percorre tudo, parando em cada human-gate
```

## Pre-condicoes

- Briefing existe e foi minimamente populado.
- `metadata.yaml#active_track` resolvivel.

## Pos-condicoes

- Nenhuma escrita propria (read-only + delegacao). O estado dos substratos e mudado pelas skills das capabilities.

## Estado e reentrada

Cada capability grava seu progresso no `README.md` do seu tema (`stage_progress` para brand, `layer_progress` para art-direction) — e o que `/design status` le. A reentrada de cada capability e por suas proprias flags (`--stage=`, `--page=`, `--layer=`).

## Video no `status` (v1.96.0+)

O estado `assets` passa a distinguir as duas midias, lendo a coluna `media` do `_image-demand.md`: quantas demandas de **imagem** e de **video**, e em que estado cada grupo esta.

A distincao importa porque os ciclos tem **custos diferentes**: uma demanda de video pendente carrega **duas** aprovacoes (a still e o movimento) e uma geracao assincrona que pode levar minutos. Somar as duas num numero so faz um plano de assets parecer mais curto do que e.

Uma linha `media: video` cuja still correspondente ainda nao esta `approved` e reportada como **bloqueada pela fase 1**, nao como pendente — o video nao pode comecar antes de existir o que animar.

## Referencias

- **Protocolo canonico das tres suites: `_core/DESIGN_SUITE_PROTOCOL.md`** — a regra de pertencimento por objeto, os tres rosters como denominadores, o DAG com as seis dependencias duras, o vocabulario de travamento, e a tabela que resolve duplicacao entre suites.
- Skills roteadas: `/product-defense`, `/brand`, `/wireframes`, `/art-direction`, `/brand-assets`.
- **(v1.149.0+) Suite irma: `/content`** — tudo que e **escrito**: o corpus de conteudo materializado **antes da modelagem**, na voz da marca. Ele vira a **rota-0** do `content-writing-protocol`: a implementacao materializa em vez de autorar do zero.
- **(v1.148.0+) Suite irma: `/uiux`** — a marca **dentro** do produto (bibliotecas de interacao, wireframes, inventario de interacoes, direcao de experiencia com a camada L0-bis, motion, ativos de superficie). Ela orquestra a cadeia que o `/design` ja conhecia, acrescentando as duas capacidades novas e a camada transversal.
- **(v1.147.0+) Suite irma: `/branding`** — a marca **fora** do produto (voz, direcao institucional, sistema de composicao, direcao de imagem, ativos institucionais, brand book, oferta). O `/design` continua orquestrando a cadeia que produz a marca **dentro** do produto; as duas compartilham `core/brand/` como tema e o `DESIGN_PORTAL` como repertorio, e nao competem: o objeto e diferente (peca estatica vs superficie que responde ao usuario).
- Skill de status global do projeto: `/status` (que inclui uma linha resumo do Design Group na fase briefing).
- Skill de canonizacao: `skills/canonize/SKILL.md`.

ARGUMENTS: $ARGUMENTS
