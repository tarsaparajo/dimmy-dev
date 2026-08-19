---
name: ontology
description: Project Ontology (v1.127.0+) — inspeciona, confere e reconcilia o registro de ontologia do projeto em core/ontology/ — o vocabulario controlado DESTE produto (o que cada termo e, o que ele NAO e, as palavras nuas proibidas por ambiguidade e o contrato de chaves por entidade). Registro MULTI-ESCRITOR e INCREMENTAL: quem escreve sao o product-vision-writer e o briefing-ingest, no ato de nomear; esta skill nao e a unica porta de escrita, e por isso o registro nao fica vazio. Distinto do glossario taxonomico (que e do PLUGIN e vale para todo projeto) e da Lente 1 (que e o lar de MODELAGEM do dominio, onze etapas adiante). Modos list, verify e refresh. Sugere /canonize core/ontology/ quando estabilizado.
argument-hint: "[list | verify | refresh]"
non_user_invocable: false
protocol_skill_role: public_invocable
allowed-tools: [Read, Write, Edit, Glob, Grep, Bash]
---

# /ontology — Project Ontology

## Contexto

O operador quer inspecionar ou reconciliar o **registro de ontologia do projeto** — o vocabulario controlado deste produto. Materializacao em `core/ontology/`. Quando estabilizado, pode ser canonizado via `/canonize core/ontology/`.

**O plugin tem taxonomia e nao tinha ontologia.** O `_core/PRODUCT_TAXONOMY_GLOSSARY.md` diz o que *Engine*, *Subsystem* e *Module* significam **em qualquer projeto**. Este registro diz o que **`cliente` significa NESTE projeto** — e, sobretudo, **o que ele nao significa**.

**O defeito que ele fecha.** Uma palavra comum carrega varios sentidos dentro do mesmo produto: `cliente` pode ser a empresa que assina o contrato, a pessoa que opera a interface, o consumidor final do cliente da empresa, o aplicativo que consome a API e o registro no CRM — **cinco referentes, uma palavra**. Nada disso e ambiguo enquanto um humano escreve; fica ambiguo quando uma lente modela `Cliente` como agregado e outra como ator, quando uma spec diz *"o cliente recebe a notificacao"* e a implementacao nao sabe qual dos cinco, e sobretudo **quando um agente do produto recebe o termo num prompt**.

> **O ultimo e o mais caro.** Um humano desambigua por contexto e nem percebe que o fez. Um agente resolve o homonimo **uma vez por chamada**, sem registro, e duas chamadas podem resolver diferente — comportamento nao-deterministico cuja causa **nao aparece em lugar nenhum**.

**E a linguagem ubiqua so era formalizada na Lente 1 — Onda 2, depois do Architecture Gate.** Todo o upstream (visao de produto, briefing, `/harness`, `/system-planes`, `/data-vision`, `/devops`, `/compliance`, `/security`, `/solution-design`, `/component-orchestration`, grupo de Design) nomeia coisas e **nao tinha onde registrar o nome** — e o finding `ubiquitous_language_drift` comparava contra *"os termos da Lente 1"*, isto e, **rio abaixo do lugar onde o termo nasce**.

## Natureza: registro MULTI-ESCRITOR

Esta skill **nao e a unica porta de escrita**, e isso e deliberado.

Quem escreve o registro sao o **`product-vision-writer`** (quando projeta o vocabulario, Fase 1) e o **`briefing-ingest`** (quando destila e eleva) — **no ato de nomear**. Nao ha um passo *"agora registre a ontologia"* que alguem precisa lembrar de rodar.

> *Um registro cujo unico escritor e um comando opt-in e um registro vazio* — e os findings que o leem rodariam sobre conjunto vazio reportando verde para sempre (`_core/PRODUCER_BEFORE_CONSUMER_INVARIANT.md`).

## Instrucoes

Interpretar o argumento:

- **`list`** (default, sem args): ler `core/ontology/` e mostrar o estado — quantos termos, por `kind`; a arvore de contencao; as palavras nuas proibidas com suas formas qualificadas; quantas entidades tem contrato de chaves; quem escreveu (`written_by`). Reportar **as duas contagens** quando houver lacuna: *"N termos registrados, M sem `is_not` declarado"*.

- **`verify`** (READ-ONLY): confrontar o registro com o substrato. Tres varreduras, cada uma com `universe_source` e `universe_size` declarados (`_core/VERIFICATION_CONTRACT.md` §5):
  1. **`bare_ambiguous_term`** (`medium`) — palavra marcada `forbidden` em `_disambiguation.md` usada **nua** na visao de produto, no briefing ou em `core/` canonizado. Varredura por **palavra inteira** com o escopo recortado antes (frontmatter e nomes canonicos de campo saem) — a licao da v1.87.0: uma varredura por substring produziu 146 acertos e **zero reais**, e uma varredura que nenhum artefato valido consegue evitar deixa de ser controle.
  2. **`unregistered_term`** (`low`, consultivo) — termo recorrente em negrito/PascalCase ausente do registro. Consultivo por desenho: nem todo substantivo forte e um termo de dominio, e promover a `medium` produziria ruido que treina o operador a ignorar.
  3. **Integridade do proprio registro** — regras 1-6 do schema (definicao sem `is_not` declarado; dois termos com a mesma definicao; alias que colide com termo canonico; palavra proibida sem forma qualificada; `term_count` escrito a mao).

  **`verify` nao muta o registro.** Ele reporta; quem escreve sao os produtores ou o `refresh` sob human-gate.

- **`refresh`**: re-ler visao de produto + briefing + `core/` e **reconciliar** o registro — acrescentar termo novo que os produtores nomearam e ainda nao registraram, marcar `deprecated` o que saiu do substrato, atualizar `first_declared_in` que mudou de endereco. **Human-gate em duas etapas**, e o diff mostra **primeiro o que seria removido** (a metade assimetrica: acrescentar e barato de desfazer, apagar nao).

  **`refresh` NUNCA decide sentido.** Quando encontra uma palavra do registro de desambiguacao usada nua, ele **pergunta** — e decisao de produto — e registra a resposta com `declared_by: operator`. *Escolher em silencio e exatamente o defeito que este registro existe para impedir, cometido pelo proprio plugin.*

## Regras

- **Aditivo e opcional.** Projeto sem `core/ontology/` continua funcionando como sempre: o `ubiquitous_language_drift` segue comparando contra a Lente 1. O registro **acrescenta** referente upstream; nao substitui nada.
- **Nao modela dominio.** Bounded context, agregado e invariante de dominio sao da **Lente 1**. Aqui e **vocabulario** — o nome e a fronteira do nome. Cruzar essa linha e duplicar a modelagem (P3).
- **Nao e Strategic Mapping.** `_strategic/{slug}/_definitions/` e camada paralela agnostica ao projeto e nunca canonizada; este e do projeto, canonizavel e consumido pela modelagem.
- **Idioma do projeto.** O vocabulario segue `metadata.yaml#product_locales`; o que o protocolo exige nao e idioma, e **um nome por coisa e uma coisa por nome**.
- **Para na materializacao.** `pointed_from_briefing: false` ate o operador canonizar. Sugere `/canonize core/ontology/`; nunca canoniza sozinho.

## Comandos de exemplo

```
/ontology                 # estado do registro + lacunas, em duas contagens
/ontology verify          # confronta o registro com o substrato (read-only)
/ontology refresh         # reconcilia, com human-gate em duas etapas
/canonize core/ontology/  # quando estabilizado
```

## Pre-condicoes

- Briefing existe **ou** `core/product-vision/` materializado (o registro nasce de um dos dois).
- `metadata.yaml#active_track` resolvivel.

## Referencias

- `_core/ONTOLOGY_PROTOCOL.md` — o protocolo.
- `schemas/core/ontology-artifact-schema.md` — a forma dos quatro arquivos.
- `_core/PRODUCT_TAXONOMY_GLOSSARY.md` — a taxonomia do plugin (a escala `kind`).
- `skills/product-vision-narrative/SKILL.md` Fase 1 — o produtor upstream.
