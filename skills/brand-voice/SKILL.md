---
name: brand-voice
description: Brand Voice (v1.147.0+) — materializa a voz operacional da marca em core/brand/04-brand-voice.md — quatro eixos com posicao e razao (formalidade, calor, densidade, autoridade), modulacao por canal (microcopia, erro, e-mail transacional, campanha, notificacao, legal), lexico de voz (prefere/evita/proibido) e pares certo/errado. E a fonte que TODO texto downstream consome: /content, /interaction-inventory, /offer-design, wireframes, art-direction e a autoria em implementacao. Estagio B7 do brand-method; aciona brand-designer.
argument-hint: "[enrich | refresh]"
non_user_invocable: false
protocol_skill_role: public_invocable
allowed-tools: [Read, Write, Edit, Glob, Grep, Bash]
---

# /brand-voice — Brand Voice

## Contexto

O operador quer a **voz operacional da marca** — o documento que governa como a marca fala em cada canal, escrito para ser consumido por autores diferentes em momentos diferentes da pipeline. Materializacao vai para `core/brand/04-brand-voice.md` (estagio **B7** da mini-pipeline de marca).

O `01-brand-universe.md` (B2) ja declara voice & tone em nivel **conceitual**. Isso bastava quando a copy do produto nascia de uma cadeia so. Hoje o plugin escreve texto em dezenas de lugares — notificacao, e-mail transacional, campanha, mensagem de erro, estado vazio, macro de suporte, texto legal, prompt de agente, descricao de campo — e cada um tem autor proprio. **Um capitulo conceitual dentro de um doc de universo nao sustenta isso.**

A diferenca de forma e o que faz o documento funcionar: a voz e declarada em **eixos com posicao e razao**, nunca em adjetivos. *"Amigavel e profissional"* nao dirige — dois autores o interpretam diferente e os dois acham que acertaram. *"Formalidade: coloquial, porque o publico e tecnico e trata cerimonia como distancia"* dirige, porque a posicao e comparavel e a extremidade oposta esta nomeada.

## Instrucoes

1. Acionar o agente `brand-designer` no estagio **B7**.
2. Interpretar argumentos:
   - **`enrich`** (default): materializa o documento completo — quatro eixos, modulacao por canal, lexico de voz, pares certo/errado.
   - **`refresh`**: re-le `01-brand-universe.md` + `core/product-defense/` e diffa idempotentemente; nunca destroi customizacao humana.
3. O agente le a skill protocolar `brand-method` (estagio B7) como fonte da verdade; consome `core/brand/01-brand-universe.md` (o capitulo voice & tone conceitual, que ele **operacionaliza, nunca reabre**) + `core/product-defense/01-defense-core.md` (restricoes de tom e **espaco negativo** — que prevalecem em divergencia) + `lexicon/` (as tres classes de traducao) + o briefing (publico e contexto).
4. **A fronteira model-facing e declarada, nao inferida:** o documento afirma explicitamente que texto lido por um modelo (system prompt, descricao de campo, rubrica de judge) **nao carrega voz de marca** — precisao semantica governa la. Sem essa linha, a voz vaza para prompts e os deixa floreados e ambiguos.
5. **Gate G7** obrigatorio nos eixos e na modulacao antes de gravar.
6. Apos materializacao: aciona `/brain-map rebuild`; sugere `/canonize core/brand/` quando a marca inteira estiver estabilizada (a voz e parte do tema `brand_identity`, nao um tema proprio).

## Comandos de exemplo

```
/brand-voice enrich     # o documento completo, com gate nos eixos
/brand-voice refresh    # re-leitura idempotente com diff
```

## Pre-condicoes

- `core/brand/01-brand-universe.md` existe (o capitulo voice & tone conceitual e a substancia).
- **Recomendado:** `core/product-defense/` materializado — as restricoes de tom e o espaco negativo sao o lastro. Sem ele, avisa e prossegue com `--force` usando so o universo + briefing.
- `metadata.yaml#active_track` resolvivel.

## Pos-condicoes

- `core/brand/04-brand-voice.md` materializado (`brand_doc_kind: brand_voice`, `stage_progress: B7`).
- `README.md` do tema atualizado; grafo atualizado via `/brain-map rebuild`.

## Posicao na suite `/branding`

```
/product-defense -> /brand (B0-B4) -> /brand-voice -> /brand-direction -> /brand-composition
                                            ↳ /offer-design (paralelo)
```

A voz vem **logo apos as decisoes nomeadas** e **antes** de qualquer capacidade que escreva texto — porque todas elas a consomem.

## Quem consome este documento

| Consumidor | O que ele tira daqui |
|---|---|
| `/content` (v1.149.0+) | a voz de toda familia human-facing (F1, F4, F5, F6) |
| `/interaction-inventory` (v1.148.0+) | o texto rascunhado de toasts, erros, estados vazios |
| `/offer-design` | as fundacoes de copy da oferta |
| `wireframe-extractor` | o texto real das secoes |
| `art-director` | o texto final por element key (a adaptacao de forma preserva a voz) |
| `impl-*` via `content-writing-protocol` | a autoria em implementacao |
| `impl-reviewer` | `content_fidelity_gap` (restricoes de tom desrespeitadas) |

## Referencias

- Agente acionado: `agents/briefing/brand-designer.md` (estagio B7).
- Skill de metodo: `skills/brand-method/SKILL.md` — **Estagio B7**.
- Vocabulario: `_core/DESIGN_PORTAL/core/DESIGN_TAXONOMY.md` §3 (voice & tone no vocabulario canonico de branding).
- Fronteira de autoria: `skills/content-writing-protocol/SKILL.md` (F1-F6; a fronteira model-facing).
- Schema: `schemas/core/brand-artifact-schema.md`.
- Template: `templates/core/brand-voice.md`.

ARGUMENTS: $ARGUMENTS
