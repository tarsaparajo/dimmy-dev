---
name: wireframe-method
description: Metodologia canonica da extracao de wireframes — o esqueleto das paginas/telas do produto, um arquivo por pagina, secoes com conteudo puro e ZERO estetica. Consumida internamente pelo agente wireframe-extractor. Preserva a cegueira deliberada a design e o semeio do namespace de element keys para a art-direction.
non_user_invocable: true
protocol_skill_role: internal_canonical_reference
---

# Wireframe Method — O Esqueleto das Paginas

## O que esta skill produz

Os **wireframes esqueleticos** das paginas e telas do produto, materializados em `core/wireframes/` — um arquivo por pagina, cada um descrevendo as secoes e seu CONTEUDO (headline, corpo, midia, cards, CTA) com ZERO estetica. E o esqueleto que a art-direction veste.

A disciplina central e a **cegueira deliberada a design**. O wireframe descreve O QUE cada secao entrega, nunca COMO ela se ve. Nada de cor, fonte, animacao, layout visual, sombra, gradiente. Essa cegueira e uma virtude: separar o conteudo da estetica permite que a art-direction depois projete a personalidade sobre um esqueleto neutro, em vez de herdar decisoes visuais tomadas por acidente na extracao.

---

## Contrato de invocacao

O agente `wireframe-extractor` chega com: o briefing; `core/product-vision/` e `core/product-defense/` (quando existem — as fontes das paginas e das headlines); `metadata.yaml#applications.frontend.clients` (para particionar por superficie). O trabalho tem dois passos com um gate entre eles.

---

## Passo 1 — Inventario de paginas (com gate)

Extraia do briefing + product-vision + product-defense a lista de paginas/telas do produto. Considere as superficies declaradas em `applications.frontend.clients` — um produto multi-cliente tem inventarios separados por cliente. Cada pagina ganha: um `page_id` (slug), um `page_kind` (landing, pricing, about, features, contact, app-screen, dashboard, auth, legal, other), e o cliente a que pertence.

**Gate na lista de paginas.** Antes de detalhar qualquer pagina, o operador aprova o inventario. Isto evita detalhar paginas que nao existem ou esquecer paginas que existem — o inventario e a fundacao.

---

## Passo 2 — Detalhar cada pagina

Para cada pagina aprovada, escreva `core/wireframes/{page}.md` (cliente unico) ou `core/wireframes/{client}/{page}.md` (multi-cliente). A pagina e uma sequencia de secoes (ou de regioes de shell, em telas de interface) ordenadas. Cada uma tem:

- **Nome da secao/regiao** — que semeia o namespace de element key para a art-direction. Em paginas de MARKETING (landing/pricing/about...), a secao narrativa (a secao "hero" gera keys `hero.*`). Em telas de INTERFACE (dashboard/app-screen/auth), a REGIAO do shell (`sidebar`, `topbar`, `canvas`, `table`, `card`, `modal`, `empty-state`... — ver DESIGN_TAXONOMY secao 7). O nome e a fronteira entre o wireframe e a direcao.
- **headline** — o **texto real** da headline, escrito na linguagem primaria do produto (ver "Texto na linguagem primaria" abaixo), derivado do phrasebook `core/product-defense/02-copy-foundations.md` quando existe (nao inventar do zero; materializar a substancia do phrasebook).
- **corpo** — o **texto real** do corpo, na linguagem primaria — o que a secao diz, escrito.
- **midia** — o slot de imagem/video: O QUE mostra, nunca COMO (a estetica da imagem e da art-direction).
- **itens/cards** — o que se repete e quantos (em interface: linhas de tabela, widgets, campos de formulario).
- **cta** — o **rotulo real** da acao (texto) + o destino.

E, ao fim, o modelo de **navegacao** — como a pagina/tela se liga as outras.

### Texto na linguagem primaria (invariante v1.42.0+)

O texto do wireframe (headline, corpo, rotulos de cta) e **texto real e concreto**, nao "intencao" — e e escrito na **linguagem primaria do produto** (`metadata.yaml#product_locales.primary`), porque e a partir dele que a modelagem e a implementacao materializam a copy. O texto e **objeto de primeira classe** (conteudo Nivel 3 — ortografia CORRETA e COMPLETA do locale primario, com acentos e diacriticos; a prosa DESCRITIVA do doc, fora do texto-de-produto, continua Nivel 2 sem acento). Quando `core/product-defense/` existe, o texto materializa o phrasebook (nao inventa uma mensagem nova); sem ele, o wireframe deriva o texto minimo do briefing.

**O texto e origem, nao contrato de forma.** Downstream, o art-director tem autonomia para adaptar a FORMA desse texto (encurtar, reformular, re-hierarquizar) para encaixar na direcao de arte — a MENSAGEM permanece fiel. O wireframe fornece o texto; a art-direction o refina; o implementador usa o texto final da art-direction. Ver a autonomia textual em `art-direction-method`.

---

## Verificacao (a cegueira, mecanicamente imposta)

- **Sweep estetico (bloqueante):** grep de vocabulario estetico no substrato = zero. Termos proibidos incluem `cor`, `paleta`, `hex`, `fonte`, `tipografia`, `font`, `animacao`, `hover`, `gradiente`, `sombra`, `shadow`, `parallax`, `scroll`, `shader`, `easing`, `blur`, `radius`, e similares. Um wireframe que descreve estetica falhou no seu unico proposito. (Cuidado com falsos positivos — "corpo" contem "cor"; investigue cada acerto.)
- **Um doc por pagina:** sem consolidar multiplas paginas num arquivo.
- **Namespace semeado:** cada secao tem um nome que serve de namespace de element key.
- **Headline referenciada:** quando `product-defense` existe, as headlines apontam para o phrasebook.
- **Inventario com gate:** a lista de paginas passou por human-gate.

---

## A escrita (leis)

1. **O QUE, nunca COMO.** Conteudo e estrutura; zero estetica.
2. **Presente do indicativo, direto.** A secao apresenta, oferece, lista.
3. **Materializar a substancia, nao inventar.** O texto real deriva do phrasebook do product-defense (quando existe); nao se inventa uma mensagem nova.
4. **Um arquivo por pagina.**
5. **Texto na linguagem primaria (Nivel 3).** O texto-de-produto (headline/corpo/cta) e escrito na linguagem primaria do projeto, com ortografia completa. A prosa descritiva do doc (nomes de regiao, notas) segue Nivel 2 (sem acento). O texto e adaptavel downstream pelo art-director — e origem, nao contrato de forma.

---

## Anti-padroes

- **O wireframe estetico:** descrever cor, fonte, animacao — a violacao cardinal.
- **A pagina-monolito:** varias paginas num arquivo so.
- **A copy inventada:** escrever headlines novas em vez de apontar para o product-defense.
- **A secao sem nome:** deixar a art-direction sem o namespace de element key.

---

## Entrega

Os artefatos ficam em `core/wireframes/` conforme `schemas/core/wireframe-artifact-schema.md`. Ao fim, o agente atualiza o `README.md` (mapa de paginas + navegacao), roda `/brain-map rebuild` e SUGERE seguir para `/art-direction` (que exige estes wireframes) e/ou `/canonize core/wireframes/`. O relatorio ao operador destaca o inventario de paginas e o modelo de navegacao.
