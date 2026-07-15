---
name: brand-assets
description: Brand Asset Generation (v1.41.0+) — gera ativos de imagem intencionais para o brand book e para o site. O agente escreve o prompt a mao (nivel de direcao de arte, carregando o universo da marca), invoca hooks/generate_image.py (chave do OpenRouter fornecida em conversa, NUNCA persistida), avalia o resultado com vision e itera, julga a harmonia da colecao, e materializa o ativo + sidecar de proveniencia (+ manifesto de tratamento humano quando a API nao cumpre o asset_spec). Aciona brand-asset-producer. Sub-capacidade de /brand (B6) e /art-direction (slots de imagem).
argument-hint: "[--for=brand-book | --for=<page> | --regenerate=<slug>]"
non_user_invocable: false
protocol_skill_role: public_invocable
allowed-tools: [Read, Write, Edit, Glob, Grep, Bash]
---

# /brand-assets — Brand Asset Generation

## Contexto

O operador quer gerar **ativos de imagem intencionais** para a marca ou para o site. Materializacao vai para `core/brand/assets/` (brand book) ou `core/art-direction/assets/` (per-section), cada ativo com um sidecar de proveniencia.

A divisao de trabalho: o **prompt e autoria do agente** (escrito a mao, nivel de direcao de arte, sem custo de token do OpenRouter na redacao); o **script `hooks/generate_image.py` so gera** (via OpenRouter); a **avaliacao com vision e do agente** — a da peca e a da colecao. A **chave do OpenRouter vem do operador EM CONVERSA e NUNCA e persistida** (so via variavel de ambiente `OPENROUTER_API_KEY`, rotacionavel, nunca em disco/log/flag/sidecar). O operador tambem informa o slug do modelo de imagem no OpenRouter (sem default) — ex.: `openai/gpt-image-1`, `google/gemini-2.5-flash-image`, `black-forest-labs/flux.2-pro`, `bytedance-seed/seedream-4.5`.

Sub-capacidade: invocada standalone, ou como sub-passo por `/brand` (B6 brand book) e `/art-direction` (slots de imagem, modo geradas).

## Instrucoes

1. Acionar o agente `brand-asset-producer`.
2. Interpretar argumentos:
   - **`--for=brand-book`**: gera as imagens do brand book (assets em `core/brand/assets/`).
   - **`--for=<page>`**: gera as imagens dos slots de uma pagina da art-direction (`core/art-direction/assets/`).
   - **`--regenerate=<slug>`**: regenera um ativo especifico (o sidecar registra o historico de prompts).
3. O agente sempre le a skill protocolar `image-prompt-craft`; le `core/brand/01-brand-universe.md` + `03-brand-decisions.md` como pre-condicao; **solicita a chave rotacionavel do OpenRouter e o slug do modelo em conversa**; escreve o prompt a mao (multi-paragrafo, nivel de direcao de arte); invoca o script; **avalia cada resultado com vision e itera (max 3 tentativas; persistindo, human-gate)**; escreve o sidecar de proveniencia (prompt verbatim, modelo, params, veredito de QA — nunca a chave).
4. **O `asset_spec` do slot governa a geracao (v1.49.0+).** Quando o ativo vem de um slot da art-direction em modo `generated`, o slot carrega um `asset_spec` (`format`, `transparency_required`, `target_dimensions`, `video_intent`) — o contrato tecnico do arquivo. O agente deriva dele os flags: `--format`, `--size`, e **`--background transparent`** quando a transparencia e exigida (a flag exige `--format png|webp` e depende de suporte do modelo).
5. **Tratamento humano quando a API nao entrega (v1.49.0+).** Video (`video_intent: still_to_video`), compositing, ou transparencia recusada mesmo com `--background transparent` nao afrouxam o spec: o agente gera a melhor still, grava uma entrada `pending` no manifesto `{assets-dir}/_asset-treatments.md` (instrucao literal + `target_filename`), e instrui o operador em conversa. Quando o operador devolve o arquivo tratado, o agente re-verifica (metadata do arquivo — canal alpha, formato, dimensoes — **mais** vision) e so entao flipa para `done`. **Ativo `pending` nao e entregue como final**; quem consome asset le o STATUS do manifesto.
6. **Passada de harmonia de colecao (v1.49.0+).** Apos um batch, o agente le o SET de ativos junto com vision e julga a coerencia cross-asset (mesmo universo, textura, luz, grao). Outliers voltam ao loop de QA; o veredito vai para `collection_qa_verdict` nos sidecars do batch.
7. Apos materializacao: aciona `/brain-map rebuild`. Os binarios sao versionados no git (o pixel aprovado e verdade de produto; o sidecar torna o prompt reproduzivel).

## Comandos de exemplo

```
/brand-assets --for=brand-book        # imagens do brand book
/brand-assets --for=home              # imagens dos slots da home
/brand-assets --regenerate=hero-01    # regenerar um ativo especifico
```

## Pre-condicoes

- `core/brand/01-brand-universe.md` existe (o tratamento fotografico + mundo de cor alimentam o prompt).
- Operador fornece, em conversa: a chave rotacionavel do OpenRouter e o slug do modelo de imagem.
- `metadata.yaml#active_track` resolvivel.

## Pos-condicoes

- Ativos `{slug}.{webp|png}` + sidecars `{slug}.md` em `core/brand/assets/` ou `core/art-direction/assets/`.
- Manifesto `_asset-treatments.md` na pasta de assets quando houve tratamento humano a pedir (v1.49.0+, lazy). Entradas `done` re-verificadas; entradas `pending` reportadas ao operador como pendencia aberta.
- Binarios versionados no git (`.gitattributes` marca `core/**/assets/*.{png,webp,jpg,jpeg}` como binario).
- Grafo materializado atualizado via `/brain-map rebuild`.

## Seguranca da chave

- A chave viaja SO no header da requisicao HTTPS via variavel de ambiente `OPENROUTER_API_KEY`.
- NUNCA e escrita em disco, log, flag de linha de comando ou sidecar; nunca ecoada.
- Em erro de autenticacao, a mensagem e generica (nao repassa fragmento de chave).

## Referencias

- Agente acionado: `agents/briefing/brand-asset-producer.md`.
- Skill de metodo: `skills/image-prompt-craft/SKILL.md`.
- Script gerador: `hooks/generate_image.py` (gera via OpenRouter).
- Portal: `_core/DESIGN_PORTAL/imagery-archetypes/`.
- Skills que a invocam como sub-passo: `/brand` (B6), `/art-direction` (slots de imagem + `asset_spec`).
- Schema do sidecar: `schemas/core/brand-asset-sidecar-schema.md`.
- Schema do manifesto de tratamento humano: `schemas/core/asset-treatments-schema.md` (v1.49.0+).

ARGUMENTS: $ARGUMENTS
