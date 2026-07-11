---
name: brand-assets
description: Brand Asset Generation (v1.41.0+) — gera ativos de imagem intencionais para o brand book e para o site. O agente escreve o prompt a mao (nivel de direcao de arte, carregando o universo da marca), invoca hooks/generate_image.py (chave OpenAI fornecida em conversa, NUNCA persistida), avalia o resultado com vision e itera, e materializa o ativo + sidecar de proveniencia. Aciona brand-asset-producer. Sub-capacidade de /brand (B6) e /art-direction (slots de imagem).
argument-hint: "[--for=brand-book | --for=<page> | --regenerate=<slug>]"
non_user_invocable: false
protocol_skill_role: public_invocable
allowed-tools: [Read, Write, Edit, Glob, Grep, Bash]
---

# /brand-assets — Brand Asset Generation

## Contexto

O operador quer gerar **ativos de imagem intencionais** para a marca ou para o site. Materializacao vai para `core/brand/assets/` (brand book) ou `core/art-direction/assets/` (per-section), cada ativo com um sidecar de proveniencia.

A divisao de trabalho: o **prompt e autoria do agente** (escrito a mao, nivel de direcao de arte, sem custo de token da OpenAI na redacao); o **script `hooks/generate_image.py` so gera**; a **avaliacao com vision e do agente**. A **chave OpenAI vem do operador EM CONVERSA e NUNCA e persistida** (so via variavel de ambiente, nunca em disco/log/flag/sidecar). O operador tambem informa o modelo de imagem (sem default).

Sub-capacidade: invocada standalone, ou como sub-passo por `/brand` (B6 brand book) e `/art-direction` (slots de imagem, modo geradas).

## Instrucoes

1. Acionar o agente `brand-asset-producer`.
2. Interpretar argumentos:
   - **`--for=brand-book`**: gera as imagens do brand book (assets em `core/brand/assets/`).
   - **`--for=<page>`**: gera as imagens dos slots de uma pagina da art-direction (`core/art-direction/assets/`).
   - **`--regenerate=<slug>`**: regenera um ativo especifico (o sidecar registra o historico de prompts).
3. O agente sempre le a skill protocolar `image-prompt-craft`; le `core/brand/01-brand-universe.md` + `03-brand-decisions.md` como pre-condicao; **solicita a chave OpenAI rotacionavel e o modelo em conversa**; escreve o prompt a mao (multi-paragrafo, nivel de direcao de arte); invoca o script; **avalia cada resultado com vision e itera (max 3 tentativas; persistindo, human-gate)**; escreve o sidecar de proveniencia (prompt verbatim, modelo, params, veredito de QA — nunca a chave).
4. Apos materializacao: aciona `/brain-map rebuild`. Os binarios sao versionados no git (o pixel aprovado e verdade de produto; o sidecar torna o prompt reproduzivel).

## Comandos de exemplo

```
/brand-assets --for=brand-book        # imagens do brand book
/brand-assets --for=home              # imagens dos slots da home
/brand-assets --regenerate=hero-01    # regenerar um ativo especifico
```

## Pre-condicoes

- `core/brand/01-brand-universe.md` existe (o tratamento fotografico + mundo de cor alimentam o prompt).
- Operador fornece, em conversa: a chave OpenAI rotacionavel e o modelo de imagem.
- `metadata.yaml#active_track` resolvivel.

## Pos-condicoes

- Ativos `{slug}.{webp|png}` + sidecars `{slug}.md` em `core/brand/assets/` ou `core/art-direction/assets/`.
- Binarios versionados no git (`.gitattributes` marca `core/**/assets/*.{png,webp,jpg,jpeg}` como binario).
- Grafo materializado atualizado via `/brain-map rebuild`.

## Seguranca da chave

- A chave viaja SO no header da requisicao HTTPS via variavel de ambiente `OPENAI_API_KEY`.
- NUNCA e escrita em disco, log, flag de linha de comando ou sidecar; nunca ecoada.
- Em erro de autenticacao, a mensagem e generica (nao repassa fragmento de chave).

## Referencias

- Agente acionado: `agents/briefing/brand-asset-producer.md`.
- Skill de metodo: `skills/image-prompt-craft/SKILL.md`.
- Script gerador: `hooks/generate_image.py`.
- Portal: `_core/DESIGN_PORTAL/imagery-archetypes/`.
- Skills que a invocam como sub-passo: `/brand` (B6), `/art-direction` (slots de imagem).
- Schema do sidecar: `schemas/core/brand-asset-sidecar-schema.md`.

ARGUMENTS: $ARGUMENTS
