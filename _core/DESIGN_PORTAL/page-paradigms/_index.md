---
portal_version: "1.0.0"
family: page-paradigm
---

# page-paradigms — Descriptor Index

Paradigmas de pagina — a fisica de navegacao do site. Cada um e uma gramatica de comportamento de scroll e ritmo de revelacao projetada da marca e do conteudo, nunca um efeito por moda. Consumido pela `art-direction-method` na camada L0 (paradigma por pagina: spine do site + excecoes).

Casar o descritor contra a substancia (briefing, brand-decisions com temperamento de motion, wireframes) e as restricoes declaradas (performance, acessibilidade, alcance), selecionar o paradigma-spine do site e as excecoes por pagina, carregar so os casados na integra e projetar via `core/LENS_APPLICATION_PROTOCOL.md`. A escolha e fisica, nao estetica — ela constrange todas as camadas seguintes.

| arquetipo | descritor semantico | arquivo |
|---|---|---|
| Editorial Long-Scroll | rolagem continua com ritmo de leitura; serve quando o conteudo E o produto (texto substantivo, historia em ordem, argumento que se desdobra), tons reflexivos/humanistas/jornalisticos; NAO serve afirmacao curta que precisa detonar, catalogo lateral, ferramenta interativa, briefing sem conteudo; o MAIS generoso tecnicamente — atravessa restricoes duras de performance/acessibilidade/compatibilidade sem concessao | `editorial-long-scroll.md` |
| Full-Screen Snap Panels | paineis tela-cheia, scroll vira paginacao; serve sequencia de afirmacoes fortes e distintas, poucos pontos poderosos, imagem grande, impacto sobre profundidade, tons confiantes/de alta producao; NAO serve muito conteudo (cruel com volume), comparacao lado a lado, varredura, busca; risco de acessibilidade no sequestro do gesto — exige caminhos alternativos desenhados | `full-screen-snap-panels.md` |
| Cinematic Scrubbed Scenes | scroll dirige timeline, cenas pinadas com scrubbing e parallax; serve quando a experiencia E o produto, historia filmica com transformacao, assombro controlado, tons cinematograficos/futuristas/premium com orcamento a altura; NAO serve eficiencia informacional, uso frequente, orcamento apertado, publico em dispositivos modestos; a MAIOR divida de acessibilidade e performance — exige degradacao seria e testada + trade-off aceito no briefing | `cinematic-scrubbed-scenes.md` |
| SPA Page Transitions | transicoes orquestradas entre rotas, sensacao de aplicativo fluido; serve site multi-destino navegado com frequencia, portfolios/catalogos com detalhe, fluidez como argumento de valor, tons contemporaneos/polidos; NAO serve pagina unica/linear, primeiro carregamento que precisa ser instantaneo, estrutura imprevisivel; exige preservar os contratos do navegador (voltar/avancar, deep-link, foco, indexacao) | `spa-page-transitions.md` |
| Corporate Restrained | sobriedade premium, motion sutil e proposital, credibilidade; serve quando a confianca e o ativo central (financeiro, empresarial, infraestrutura, decisao racional de alto risco), tons sobrios/maduros/institucionais, briefings com restricoes duras (abraca como virtude); NAO serve competir por desejo/audacia/espetaculo; o risco caracteristico e a esterilidade — precisa ser premium e contido, nunca generico e vazio | `corporate-restrained.md` |
