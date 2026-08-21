---
portal_version: "1.0.0"
family: composition
---

# composition-archetypes — Descriptor Index

Lentes de **composicao institucional** — as gramaticas de diagramacao das pecas que a marca produz FORA do produto: story, post, carrossel, cartaz, panfleto, lamina de apresentacao, capa, banner. Cada uma e uma forma de organizar imagem, tipografia e vazio num quadro **estatico**, projetada da substancia do projeto — nunca um layout pronto.

Consumida pelo `brand-composition-method` (a gramatica de composicao e os casos de aplicacao) e pelo `brand-direction-method` (o eixo 4.4 da direcao institucional, que declara quais casos existem).

Casar o descritor contra a direcao de arte institucional ja aprovada + a substancia do projeto, selecionar **no maximo 3** por caso de aplicacao, carregar so os casados na integra e projetar via `core/LENS_APPLICATION_PROTOCOL.md`. Uma peca pode combinar duas gramaticas com dominante declarada; o contraste e assinatura, nunca acidente.

**Fronteira com as familias irmas.** `page-paradigms/` governa a **fisica de navegacao** de um site (scroll, snap, scrubbing) — tem tempo e interacao. `interface-archetypes/` governa o **shell** de uma aplicacao. Esta familia governa o **quadro parado**: uma peca que nao responde ao usuario, que sera vista de uma vez, e cuja unica dimensao e a composicao.

| arquetipo | descritor semantico | arquivo |
|---|---|---|
| Full-Bleed Type Over Image | imagem ocupa o quadro inteiro e a tipografia vive por cima, disputando e vencendo; a legibilidade e conquistada no tratamento da imagem, nunca numa caixa opaca por cima; serve impacto imediato, atmosfera, peca que precisa parar o polegar, marca com mundo imagetico forte; NAO serve informacao densa, texto longo, dado tabular, nem marca cuja imagem e fraca; falha no texto ilegivel sobre foto ocupada | `full-bleed-type-over-image.md` |
| Framed Object | a imagem e emoldurada por vazio generoso e o texto ocupa a moldura; o respiro e o material principal e o objeto e apresentado como peca de museu; serve produto, artesania, luxo silencioso, marca que quer ser vista com calma, catalogo; NAO serve urgencia, densidade, energia jovem, nem peca que compete por atencao em feed saturado; falha no vazio sem intencao, que le como peca inacabada | `framed-object.md` |
| Split Band | o quadro parte em duas ou tres faixas de peso desigual, cada uma com um papel (imagem, afirmacao, assinatura); a divisao e a estrutura e a proporcao entre as faixas e a decisao; serve clareza, sistema, peca que se repete em serie com conteudo variavel, comunicacao institucional recorrente; NAO serve peca unica de alto impacto emocional nem composicao organica; falha na divisao ao meio, que anula a hierarquia que a proporcao existia para criar | `split-band.md` |
| Typographic Poster | a tipografia E a imagem; a peca se resolve so com palavra, escala e vazio, sem fotografia nenhuma; serve manifesto, afirmacao, anuncio de dado ou numero, marca de carater verbal forte, peca produzida em volume sem custo de imagem; NAO serve narrativa sensorial, produto que precisa ser visto, nem marca cuja forca esta no mundo imagetico; falha no cartaz de conferencia generico, onde a escala grande substitui a ideia | `typographic-poster.md` |
| Grid Collage | multiplos elementos convivem numa grade explicita, e a tensao entre eles e o assunto; serve variedade, portfolio, resumo de muitos itens, energia editorial, peca que precisa mostrar amplitude; NAO serve foco unico, mensagem singular, calma, nem conteudo que ainda nao tem massa suficiente para preencher a grade com verdade; falha no mosaico decorativo, onde a grade existe porque sobrou material | `grid-collage.md` |
| Sequential Carousel | a peca e uma sequencia de quadros lidos em ordem, e a composicao governa o que **atravessa** de um quadro ao outro; serve explicacao, narrativa em passos, argumentacao encadeada, conteudo que nao cabe num quadro; NAO serve mensagem unica, impacto instantaneo, nem conteudo cuja ordem e indiferente; falha na sequencia sem fio, onde cada quadro e um cartaz independente e o carrossel e so uma pasta | `sequential-carousel.md` |
