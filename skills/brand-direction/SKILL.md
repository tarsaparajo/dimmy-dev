---
name: brand-direction
description: Brand Art Direction (v1.147.0+) — a direcao de arte INSTITUCIONAL da marca: como ela se comunica visualmente FORA do produto (story, post, cartaz, panfleto, apresentacao, capa). Sete eixos obrigatorios — dinamica de layout, relacoes tipograficas, diagramacao e ritmo, casos de aplicacao, relacao imagem-tipografia, governanca de uso e co-branding, intencao de motion da marca — nas sete camadas do ART_DIRECTION_CANON. Cega a stack, arquetipo nunca estencil, protocolo de referencias do operador com anti-copia bloqueante. Materializa core/brand/direction/. Aciona brand-art-director.
argument-hint: "[enrich | --axis=<1..7> | --reference=<path-ou-url> | refresh]"
non_user_invocable: false
protocol_skill_role: public_invocable
allowed-tools: [Read, Write, Edit, Glob, Grep, Bash]
---

# /brand-direction — Brand Art Direction (institucional)

## Contexto

O operador quer a **direcao de arte institucional** — o manual que governa como a marca se comunica visualmente **fora do produto**. E o documento que, entregue junto com um texto a um designer ou a um modelo, produz um story, um cartaz, um panfleto ou uma lamina de apresentacao **no universo da marca**, sem precisar perguntar nada.

Materializacao vai para `core/brand/direction/00-brand-art-direction.md`, dentro do tema `brand_identity`.

> **A fronteira que define esta capacidade.** Existem **duas** direcoes de arte no plugin, e elas nao competem:
>
> | | `/brand-direction` (esta) | `/art-direction` |
> |---|---|---|
> | Governa | a marca **fora** do produto | a marca **dentro** do produto |
> | Objeto | pecas estaticas: story, post, carrossel, cartaz, panfleto, lamina, capa, banner | paginas, telas, regioes de shell |
> | Fisica | composicao e diagramacao | navegacao, estado, tempo, toque |
> | Materializa | `core/brand/direction/` | `core/art-direction/` |
> | Suite | `/branding` | `/uiux` |
>
> As duas seguem a **mesma anatomia** (`_core/DESIGN_PORTAL/core/ART_DIRECTION_CANON.md`) e a **mesma marca** — o que muda e o objeto e, por isso, os eixos obrigatorios.

## Instrucoes

1. Acionar o agente `brand-art-director`.
2. Interpretar argumentos:
   - **`enrich`** (default): percorre os sete eixos com gate por bloco.
   - **`--axis=<N>`**: opera apenas um eixo (1 dinamica de layout, 2 relacoes tipograficas, 3 diagramacao e ritmo, 4 casos de aplicacao, 5 imagem-tipografia, 6 governanca de uso, 7 intencao de motion).
   - **`--reference=<path-ou-url>`**: registra uma referencia de inspiracao do operador (print de Pinterest, layout, cartaz, link) para destilacao em nivel de **arquetipo**.
   - **`refresh`**: re-le e diffa idempotentemente; nunca destroi customizacao humana.
3. O agente le `brand-direction-method` (metodo) + `_core/DESIGN_PORTAL/core/ART_DIRECTION_CANON.md` (a anatomia das sete camadas + os eixos de §4) + `LENS_APPLICATION_PROTOCOL.md` (projecao e anti-copia) **na integra**.
4. **Reusa a lente ja casada, nunca re-casa.** O arquetipo de marca foi escolhido no B1 e o universo escrito no B2 — esta capacidade projeta a partir deles. Re-casar arquetipo aqui produziria uma segunda personalidade para a mesma marca.
5. **Protocolo de referencias (opcional, o pedido mais comum do operador).** Prints do Pinterest, layouts, cartazes e links sao **destilados em arquetipo** — o que se extrai e a diagramacao, o ritmo, a relacao imagem-tipografia, o trabalho das cores (jamais as cores em si, que sao da marca). Decisao ancorada na referencia sem ordem explicita = finding `decision_anchored_in_reference` (**bloqueante**).
6. Apos materializacao: aciona `/brain-map rebuild`; sugere seguir para `/brand-composition` (que detalha os casos que o eixo 4 declarou).

## Comandos de exemplo

```
/brand-direction enrich                         # os sete eixos, com gate por bloco
/brand-direction --axis=4                       # so os casos de aplicacao
/brand-direction --reference=~/refs/poster.png  # destilar uma referencia em arquetipo
/brand-direction refresh                        # re-leitura idempotente com diff
```

## Pre-condicoes (HARD)

- `core/brand/03-brand-decisions.md` DEVE existir com **tipografia e paleta travadas** (B4a e B4b). Sem materia nomeada nao ha direcao a escrever — so descricao de sentimento.
- `core/brand/01-brand-universe.md` DEVE existir (o universo que a direcao projeta).
- Sem esses dois, o agente para com erro legivel apontando `/brand --stage=B4`.
- **Recomendado:** `core/brand/04-brand-voice.md` (o eixo 4 declara o que cada peca **diz**, e isso herda a voz).

## Pos-condicoes

- `core/brand/direction/00-brand-art-direction.md` materializado (`brand_doc_kind: brand_direction`).
- `core/brand/direction/_references.md` quando houve referencia destilada (lazy).
- Grafo atualizado via `/brain-map rebuild`.

## Os sete eixos (o que o documento cobre)

| # | Eixo | O que decide |
|---|---|---|
| 1 | Dinamica de layout | campos de forca, ponto de entrada do olho, massa e vazio, tensao centro-margem |
| 2 | Relacoes tipograficas | o salto display-corpo, tracking em funcao da escala, entrelinhamento, o que carrega enfase e o que nunca carrega |
| 3 | Diagramacao e ritmo | margens e respiros como sistema proporcional, ritmo vertical, alinhamento dominante e excecoes |
| 4 | Casos de aplicacao | **quais** pecas a marca produz e **por que** (o **como** e do `/brand-composition`) |
| 5 | Relacao imagem-tipografia | sobreposicao e legibilidade conquistada na imagem, emolduramento, sangramento, convivencia de mundos de cor |
| 6 | Governanca de uso | area de protecao, escala minima, variantes autorizadas, o que nunca se faz, **co-branding** |
| 7 | Intencao de motion da marca | o temperamento do movimento da marca (abertura, assinatura animada, transicao de lamina) — capability-level |

Mais as camadas transversais do canon: principios, espaco negativo, degradacao, modos de falha, **resultado inegociavel por caso**, e a tabela de rastreabilidade.

## Referencias

- Agente acionado: `agents/briefing/brand-art-director.md`.
- Skill de metodo: `skills/brand-direction-method/SKILL.md`.
- Anatomia canonica: `_core/DESIGN_PORTAL/core/ART_DIRECTION_CANON.md` (§3 camadas + §4 eixos institucionais).
- Projecao e anti-copia: `_core/DESIGN_PORTAL/core/LENS_APPLICATION_PROTOCOL.md`.
- Capacidade seguinte: `/brand-composition` (detalha os casos do eixo 4).
- Irma de experiencia: `/art-direction` (a mesma anatomia, outro objeto).
- Schema: `schemas/core/brand-artifact-schema.md`. Template: `templates/core/brand-art-direction.md`.

ARGUMENTS: $ARGUMENTS
