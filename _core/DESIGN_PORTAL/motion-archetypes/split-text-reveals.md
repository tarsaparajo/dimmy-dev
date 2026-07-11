---
portal_version: "1.0.0"
family: motion
archetype: split-text-reveals
---

# Split Text Reveals

## Identidade narrativa

Texto que ja esta na tela quando a tela aparece nao tem entrada — ele simplesmente esta la, inerte, como legenda de um objeto parado. O split-text reveal recusa essa inercia. Ele quebra o texto em unidades — caracteres, palavras ou linhas — e faz cada unidade entrar em cena com uma defasagem minima em relacao a anterior, de modo que a frase se monta diante do olho em vez de estar pronta. O efeito e o de assistir a linguagem se constituir: as letras sobem, o borrado vira nitidez, a mascara desliza e revela — e uma afirmacao que apareceria de uma vez ganha um ritmo, um comeco e um fim, uma respiracao.

Este e o reveal mais universal da familia porque age sobre o material mais universal da web: a palavra. Ele nao pede tridimensionalidade, nao pede GPU, nao pede uma cena inteira — pede apenas que o texto que ja seria lido seja lido no tempo certo. A tensao que resolve e a da chegada: sem ele, cada bloco de copy aterrissa sem cerimonia; com ele, o texto tem a dignidade de uma entrada, e o leitor e conduzido pela hierarquia da pagina na ordem em que o design quer que ele a percorra. O stagger e a batuta — ele dita o compasso da leitura antes mesmo que o leitor decida ler.

## Sinais de adequacao

Serve em praticamente qualquer paradigma de pagina que tenha momentos de afirmacao textual: titulos de secao, frases-manifesto, aberturas de bloco, chamadas que carregam peso. Serve especialmente bem quando a marca tem voz verbal forte e quer que as palavras sejam eventos, nao rotulos — quando a copy foi escrita para ser dita, e nao so lida. Serve como o gesto de entrada padrao de conteudo que aparece por scroll: sempre que um titulo cruza o limiar de visibilidade, o reveal transforma esse cruzamento em um momento. E o mais barato dos arquetipos em orcamento de performance, o que o torna aplicavel em larga escala sem custo proibitivo.

Nao serve como tratamento universal e indiscriminado — aplicado a todo paragrafo de corpo, vira maneirismo cansativo: o leitor que so quer ler passa a esperar cada linha se montar antes de poder consumi-la, e a leitura, que deveria ser fluida, fica gaguejada. Nao serve para blocos densos de texto longo, onde a fragmentacao atrasa a compreensao sem adicionar significado. Nao serve quando a marca performa sobriedade institucional extrema, em que qualquer entrada teatral do texto contradiz a promessa de seriedade direta. E exige cuidado com a legibilidade durante a propria transicao: um reveal que deixa o texto ilegivel por tempo longo demais penaliza justamente quem chegou para ler.

## Gramatica

A gramatica comeca pela unidade de quebra, que e a decisao de maior consequencia. Quebrar por linha entrega blocos que sobem inteiros, com defasagem entre linhas — leitura de peso, cadencia de estrofe, adequada a titulos e manifestos. Quebrar por palavra entrega uma montagem mais granular, em que a frase se escreve termo a termo — sensacao de fala, de enfase, de ideia se formando. Quebrar por caractere entrega o extremo da granularidade, com cada letra entrando em sequencia — efeito mais tecnico e mais teatral ao mesmo tempo, poderoso em doses curtas e insuportavel em doses longas. A unidade escolhida determina o carater inteiro do gesto antes de qualquer outra escolha.

Sobre a unidade age a variante de transicao, que define O QUE muda quando cada pedaco entra. Ha o deslocamento — o pedaco entra a partir de uma posicao adjacente e assenta, tipicamente subindo por tras de uma borda que o recorta, de modo que o texto parece emergir de baixo de uma linha. Ha o clip-wipe — uma mascara que corre e descobre o texto ja em posicao, como uma cortina que passa. Ha a passagem de borrado a nitido — o pedaco chega desfocado e ganha foco, sugerindo que a linguagem se materializa a partir de um estado nebuloso. Cada variante carrega um afeto distinto: o deslocamento e fisico e confiante, o wipe e limpo e editorial, o borrado-a-nitido e atmosferico e suave. A variante nunca e escolhida por novidade — e escolhida pelo afeto que casa com a voz da marca.

O stagger e o terceiro parametro e o que transforma um conjunto de entradas em um gesto unico. A defasagem incremental entre unidades e o que da direcao ao reveal: um stagger apertado faz a frase quase explodir junta, com so um fio de sequencia; um stagger folgado faz cada pedaco ter seu momento, alongando o gesto ate a beira da impaciencia. A easing personality de cada unidade — a curva com que ela acelera e assenta — soma-se ao stagger para definir se o reveal e seco e decidido ou macio e demorado. O gatilho canonico e a visibilidade: o reveal dispara quando o texto cruza o limiar da tela pela primeira vez, e nao se repete, para que o gesto seja um evento e nao um loop.

A degradacao e obrigatoria e nasce aqui. Sob prefers-reduced-motion o texto nao se monta: ele aparece inteiro e legivel de imediato, sem quebra, sem stagger, sem deslocamento — porque o valor do conteudo e a palavra, e a palavra tem de estar disponivel sem exigir que o usuario assista a uma coreografia. O reveal e um enfeite da chegada, jamais um portao para o significado; removido, nada de essencial se perde. No toque, o gesto sobrevive mas encolhe: em telas pequenas, onde blocos de texto ja consomem altura preciosa e onde o scroll cruza os limiares depressa, o stagger aperta e a variante recua para a mais discreta, de modo que o reveal nunca segure a leitura nem dispare tarde demais para ser visto. A regra invariavel em qualquer degradacao: o texto que importa jamais fica ilegivel a espera do seu proprio efeito.

## Calibracao no espectro

Na dimensao motion, este arquetipo e flexivel e cobre desde o discreto ate o expressivo conforme a unidade, a variante e o stagger escolhidos — um reveal por linha com stagger folgado e movimento contido; um reveal por caractere com wipe e stagger dramatico ja flerta com a coreografia. Ele toca de leve a dimensao de drama tipografico, porque a maneira como o texto entra amplifica ou serena a escala com que ele foi composto, mas nao decide essa escala. Deixa em aberto densidade grafica, presenca de cor e textura — o reveal e agnostico ao conteudo visual que o cerca. Sua contribuicao ao espectro e sempre relativa a voz verbal da marca: ele e o gesto que da corpo temporal a essa voz, e por isso sua calibracao segue a assertividade ou a exuberancia com que a marca fala.

## Modos de falha

O modo de falha central e a gratuidade por ubiquidade: aplicado a tudo, o reveal deixa de marcar o que importa e vira ruido de fundo — quando todo texto entra com stagger, nenhum texto entra com peso, e o gesto que servia para hierarquizar passa a achatar. O segundo modo e a espera: stagger folgado demais ou unidade granular demais em frase longa faz o leitor aguardar o texto se montar antes de poder le-lo, e a impaciencia mata a sofisticacao. O terceiro e a ilegibilidade transitoria: uma variante que mantem o texto borrado ou mascarado por tempo excessivo penaliza o leitor rapido, que ve palavra ainda em formacao onde queria informacao pronta. O quarto e o descompasso com a voz: um reveal teatral por caractere numa marca de sobriedade institucional, ou um reveal severo e seco numa marca calorosa e conversacional — o afeto do gesto contradiz o afeto da copy, e o resultado soa desafinado. O quinto e o disparo fora de vista: reveal atado a visibilidade que so completa quando o texto ja passou pela area de leitura, de modo que o usuario nunca ve o gesto e paga o custo dele sem colher o beneficio. A degradacao descrita na gramatica neutraliza os modos ligados a acessibilidade e a tela pequena; os demais sao responsabilidade da calibracao.

## Ancoras de projecao

A projecao diverge por projeto ao longo destas dimensoes, cada uma ancorada na substancia:

- **A unidade de quebra projeta a CADENCIA da voz verbal.** Uma voz de peso e declaracao pede quebra por linha; uma voz de enfase e fala pede quebra por palavra; uma voz tecnica e teatral, em doses curtas, admite quebra por caractere. A ancora sao os atributos de voz declarados no brand-brief.
- **A variante de transicao projeta o AFETO da marca.** O deslocamento fisico casa com confianca e presenca; o clip-wipe casa com limpeza editorial; a passagem de borrado a nitido casa com atmosfera e suavidade. A ancora e o territorio emocional do posicionamento.
- **A folga do stagger projeta o TEMPO que a marca concede ao leitor.** Marcas que performam agilidade apertam o stagger; marcas que performam contemplacao o afrouxam. A ancora e a relacao com o tempo implicita na promessa do produto.
- **A frequencia de aplicacao projeta a HIERARQUIA de conteudo.** Onde os reveals sao reservados a poucos marcos, o gesto retem peso; onde se espalham, precisam recuar em intensidade. A ancora e a arquitetura de importancia herdada do wireframe e da experiencia.
- **A extensao da degradacao no toque projeta o PERFIL de leitura movel do publico.** Publicos que consomem majoritariamente em tela pequena empurram para stagger apertado e variante discreta. A ancora e o perfil de superficie e audiencia do briefing.
