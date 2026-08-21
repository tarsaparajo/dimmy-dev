---
name: art-direction
description: Front-end Art Direction (v1.41.0+) — veste os wireframes com a personalidade da marca em camadas (L0 paradigma de pagina -> L1 arco -> L2 direcao milimetrica + tokens -> L3 motion -> L4 adaptacao responsiva multi-tier), no nivel de um diretor de arte descrevendo cada elemento. Cega a stack, element keys ubiquas, resultado inegociavel por secao, protocolo de referencias de inspiracao (arquetipo nunca copia), gate de modo de imagem (geradas vs placeholder). Materializa core/art-direction/. Aciona art-director. Sugere /canonize core/art-direction/.
argument-hint: "[enrich | --page=<id> | --layer=L0-bis..L4 | --batch-gates | refresh]"
non_user_invocable: false
protocol_skill_role: public_invocable
allowed-tools: [Read, Write, Edit, Glob, Grep, Bash]
---

# /art-direction — Front-end Art Direction

## Contexto

O operador quer a **direcao de arte de front-end** — a personalidade visual e de movimento de cada pagina, construida em camadas sobre os wireframes e o universo de marca, no nivel de um diretor de arte descrevendo milimetricamente cada elemento. E a etapa mais importante e de maior minucia do grupo transversal de Design. Materializacao vai para `core/art-direction/`. Quando estabilizada, pode ser canonizada via `/canonize core/art-direction/`.

O produto pode ter duas superficies do mesmo todo: **marketing** (site — performa, casa page-paradigms + um **expression level** `restrained | balanced | authorial` por pagina, v1.49.0+) e **interface** (dashboard/app/auth — serve com sobriedade e a marca sutil, casa interface-archetypes + um brand presence quiet/subtle/expressive; login e o limiar). O L0 bifurca por superficie e decide os dois dials: a proposta default vem do espectro de expressividade da marca, mas a decisao e humana no gate — nunca default silencioso. O expression level e o que deixa a home ser cinematografica enquanto as paginas legais permanecem sobrias no mesmo projeto; ele governa o orcamento expressivo do L3. O texto do wireframe (linguagem primaria) e substancia adaptavel — o diretor ajusta a forma para caber na arte, mantendo a mensagem; o texto final vive no page doc.

Cada pagina espelha 1:1 o wireframe. O implementador trata esta direcao como CONTRATO de fidelidade (persegue o resultado descrito, nao simplifica). Duas fronteiras: **cega a stack** (motion em vocabulario capability-level; a ponte tecnica vive nos protocolos de implementacao) e **arquetipo e lente, nunca estencil**.

## Instrucoes

1. Acionar o agente `art-director`.
2. Interpretar argumentos:
   - **`enrich`** (default): conduz a micro-pipeline L0->L4, pagina por pagina, com gate por camada.
   - **`--page=<id>`**: opera apenas uma pagina.
   - **`--layer=LN`**: opera apenas uma camada (**`L0-bis`** e a direcao de experiencia + craft, v1.148.0+).
   - **`--batch-gates`**: aprova L0+L1 juntas quando o operador confia no fluxo.
   - **`refresh`**: re-le e diffa idempotentemente; nunca destroi customizacao humana.
3. **(v1.148.0+) A camada L0-bis roda UMA VEZ por projeto, antes do L0** — `_experience-direction.md` (os doze eixos do `ART_DIRECTION_CANON` §5: hierarquia, tipografia em interface, materiais, **doutrina de estados**, **estrategia de responsividade**, iconografia, tema, **gramatica de formularios**, data-viz gated, acessibilidade, feedback e wayfinding, som e haptica) e `_craft-standards.md` (a especializacao do `INTERFACE_CRAFT_CANON`, com a **razao quando diverge**). Ela existe porque essas decisoes valem para **o produto inteiro**: escrita por pagina, a mesma decisao diverge — e a divergencia so aparece quando duas telas validam formulario de jeitos diferentes.
4. O agente sempre le a skill protocolar `art-direction-method`; **exige** `core/wireframes/` + `core/brand/03-brand-decisions.md` (pre-condicao HARD — para com erro legivel se faltarem); faz o gate de modo de imagem no inicio (geradas via `/brand-assets` vs placeholder fiel); consulta o `_core/DESIGN_PORTAL/` via descriptor-index (page-paradigms no L0, motion no L3, imagery no L2); decide no gate L0 o brand presence das paginas de interface e o `expression_level` das paginas de marketing (v1.49.0+ — proposta derivada do espectro da marca, nunca gravada sem a decisao humana; batchavel via `--batch-gates`); usa element keys ubiquas (nunca tags HTML); ancora tokens em `03-brand-decisions.md` (hex solto = zero); fecha cada secao com "resultado inegociavel"; trata referencias de inspiracao do operador como arquetipo (nunca copia — anti-copia bloqueante).
5. Apos materializacao: aciona `/brain-map rebuild`; sugere `/canonize core/art-direction/` (e `/canonize core/brand/` se pendente).

## Comandos de exemplo

```
/art-direction enrich                # micro-pipeline L0->L4 pagina a pagina
/art-direction --page=home           # dirigir so a home
/art-direction --layer=L3            # camada de motion de todas as paginas
/art-direction enrich --batch-gates  # aprovar L0+L1 juntas
/art-direction refresh               # re-leitura idempotente com diff
```

## Pre-condicoes (HARD)

- `core/wireframes/` DEVE existir (rode `/wireframes` antes).
- `core/brand/03-brand-decisions.md` DEVE existir (rode `/brand` ate o B4 antes).
- Sem esses dois, o agente para com erro legivel — nao ha o que dirigir nem com o que dirigir.
- `metadata.yaml#active_track` resolvivel.

## Pos-condicoes

- Pasta `{repo-root}/core/art-direction/` materializada: `README.md`, **`_experience-direction.md` + `_craft-standards.md` (v1.148.0+)**, `00-paradigm-map.md`, `_element-keys.md`, `_motion-language.md`, `pages/{page}.md` por pagina, e (modo geradas) `assets/`.
- Grafo materializado atualizado via `/brain-map rebuild`.
- Modo de imagem registrado (generated | placeholder).

## Posicao no pipeline (grupo de Design)

```
/product-defense -> /brand -> /wireframes -> /art-direction (↳ /brand-assets pos-L2)
```

## Referencias

- Agente acionado: `agents/briefing/art-director.md`.
- Skill de metodo: `skills/art-direction-method/SKILL.md`.
- Portal: `_core/DESIGN_PORTAL/` (page-paradigms, interface-archetypes, motion-archetypes, imagery-archetypes) + **`core/ART_DIRECTION_CANON.md` §5** (os doze eixos), **`core/MOTION_VOCABULARY.md`** (o vocabulario e a gramatica de decisao do L3) e **`core/INTERFACE_CRAFT_CANON.md`** (a baseline que o `_craft-standards.md` especializa).
- Protocolos de implementacao (consumidos por impl-frontend): `skills/animation-implementation-protocol`, `skills/shader-implementation-protocol`.
- Sub-capacidade (modo geradas): `/brand-assets`.
- Suite: `/uiux` (a marca DENTRO do produto). Irma institucional: `/brand-direction` (a marca fora dele, mesma anatomia, outro objeto).
- Skill de canonizacao: `skills/canonize/SKILL.md`.
- Lentes consumidoras: Lente 6 (UI Macro), 7 (Components), 5 (Experience), 31 (Surfaces).

ARGUMENTS: $ARGUMENTS
