---
name: brand-direction-method
description: Metodologia canonica da direcao de arte INSTITUCIONAL — os sete eixos (dinamica de layout, relacoes tipograficas, diagramacao e ritmo, casos de aplicacao, imagem-tipografia, governanca de uso e co-branding, intencao de motion) escritos nas sete camadas do ART_DIRECTION_CANON, projetados da marca ja decidida. Consumida internamente pelo agente brand-art-director. Preserva a cegueira a stack, o reuso da lente ja casada (nunca re-casar), o protocolo de referencias com anti-copia bloqueante e o resultado inegociavel por caso.
non_user_invocable: true
protocol_skill_role: internal_canonical_reference
---

# Brand Direction Method — A Direcao de Arte Institucional

## O que esta skill produz

A **direcao de arte institucional** de um projeto, materializada em `core/brand/direction/` — o manual que governa como a marca se comunica visualmente **fora do produto**. Nao e um manual de identidade (isso e o `03-brand-decisions.md`, que ja existe) nem um brand book (isso e apresentacao, o B6). E o documento **operacional**: quem o recebe junto com um texto produz a peca.

A barra de qualidade e a do `_core/DESIGN_PORTAL/core/ART_DIRECTION_CANON.md`, lido na integra antes de escrever: sete camadas obrigatorias, os sete eixos de §4, e a regra que separa direcao de decoracao — *se o executor precisa perguntar, o documento e vago; se ele precisa perguntar sobre um caso nao previsto e nao consegue derivar a resposta dos principios, o documento e catalogo*.

**Duas fronteiras governam tudo.** **Cega a stack:** nenhuma ferramenta, formato de arquivo de software, nem propriedade de plataforma — a direcao descreve composicao e comportamento visual, e quem materializa escolhe a ferramenta. **A lente ja foi casada:** o arquetipo de marca vem do B1 e o universo do B2; esta skill **projeta a partir deles** e nunca re-casa — duas casamentos produzem duas personalidades para a mesma marca.

---

## Contrato de invocacao

O agente `brand-art-director` chega com: `core/brand/01-brand-universe.md` (o universo conceitual), `core/brand/03-brand-decisions.md` (**tipografia e paleta travadas** — pre-condicao HARD), `core/brand/04-brand-voice.md` (quando existe — o eixo 4 declara o que cada peca diz), `core/product-defense/` (a hierarquia de messaging e o espaco negativo), e o briefing.

**Pre-condicao HARD (bloqueante):** `03-brand-decisions.md` com tipografia e paleta travadas. Sem materia nomeada, o que se escreve nao e direcao — e descricao de sentimento, que ja existe no universo. Se faltar, parar com erro legivel apontando `/brand --stage=B4`.

---

## Eixo 1 — Dinamica de layout

Como a peca se organiza **antes** de saber qual peca e. Escreva os campos de forca da composicao: onde o olho entra e por que, como ele percorre, o que o retem. A relacao entre massa e vazio — qual dos dois e o material principal desta marca (a resposta e uma decisao, e ela ecoa em toda peca). A tensao entre centro e margem: uma marca que ancora tudo nas bordas comunica algo diferente de uma que centraliza, e a diferenca e de postura, nao de gosto.

Declare o **eixo de alinhamento dominante** e as excecoes autorizadas. Marca sem alinhamento dominante produz peca que parece montada por acidente.

---

## Eixo 2 — Relacoes tipograficas

A tipografia como **sistema de relacoes**, nunca como tabela de tamanhos.

**O salto.** A distancia entre display e corpo e a assinatura tipografica da marca. Salto curto le como sobriedade editorial; salto extremo le como drama. Declare o salto e a razao.

**O tracking em funcao da escala.** Letras lidas grandes parecem afastadas; lidas pequenas parecem apertadas. Uma marca com um unico valor de tracking esta errada em algum lugar do sistema. Declare o comportamento: aperto progressivo conforme a escala cresce, respiro conforme ela diminui.

**O entrelinhamento** em funcao do tamanho **e do comprimento da linha** — linha longa exige mais respiro para o olho encontrar a proxima.

**A enfase.** O que carrega enfase nesta marca — peso, escala, cor, posicao isolada — e **em que ordem de preferencia**. E o que **nunca** carrega: sublinhado, italico decorativo, caixa alta em texto corrido, cor em texto corrido. A lista do que nunca carrega enfase dirige mais que a do que carrega.

---

## Eixo 3 — Diagramacao e ritmo

Margens e respiros como **sistema proporcional**, derivados de uma unidade declarada — nunca numeros avulsos, porque numero avulso nao se estende ao formato que a direcao nao previu.

O **ritmo vertical**: a distancia entre blocos e sempre um multiplo da unidade, e a variacao dessa distancia e o que agrupa e separa. Proximidade implica relacao — dois blocos proximos sao lidos como um.

O comportamento de **blocos empilhados**, o tratamento de **listas, tabelas e citacoes** quando a peca as carrega, e a regra de **quebra de linha** (por sentido, nunca por espaco).

---

## Eixo 4 — Casos de aplicacao

O **inventario** das pecas que a marca produz. Cada caso declara: proporcao, papel comunicacional, hierarquia esperada, colocacao da assinatura, comportamento do texto, e **qual principio da Camada 1 o gerou**.

Inventario minimo a considerar (mantenha so os que o projeto de fato produz — caso inventado por simetria e caso que ninguem usa):

| Caso | Proporcao tipica | Papel |
|---|---|---|
| Story vertical | 9:16 | interrupcao, atmosfera, uma ideia |
| Post quadrado / retrato | 1:1, 4:5 | afirmacao, anuncio, dado |
| Carrossel | sequencia 1:1 ou 4:5 | explicacao, argumentacao encadeada |
| Cartaz | vertical A-series ou livre | manifesto, evento, presenca fisica |
| Panfleto / folheto | A5, A4 dobrado | informacao densa em maos |
| Lamina de apresentacao | 16:9 | argumento por lamina, leitura projetada |
| Capa (documento, playlist, episodio) | 1:1 ou livre | identidade de uma serie |
| Banner / cabecalho | horizontal largo | contexto, nao mensagem |
| Cabecalho de e-mail | horizontal estreito | assinatura, nao arte |

**Este eixo declara QUAIS casos existem e POR QUE; o `/brand-composition` detalha COMO cada um se compoe.** Confundir os dois transforma a direcao num manual de layout e a composicao numa repeticao.

---

## Eixo 5 — Relacao imagem-tipografia

Quando o texto se **sobrepoe** a imagem, o que garante legibilidade — e a resposta e sempre um **tratamento da imagem** (gradacao direcional, reducao de saturacao local, enquadramento com area vazia planejada), nunca "usar sombra". A caixa opaca por cima e o ultimo recurso e le como remendo.

Quando a imagem e **emoldurada**, qual e a moldura e qual e a proporcao. Quando ela **sangra**, o que a autoriza a sangrar.

E como o **mundo de cor da marca convive com o mundo de cor da imagem**: quem cede. A resposta correta e quase sempre a mesma (a marca marca presenca pontual e a imagem carrega o campo), mas ela precisa estar escrita, porque a resposta contraria tambem e legitima em algumas marcas.

---

## Eixo 6 — Governanca de uso

O que protege a marca de erosao. Este eixo e o mais mecanico e o mais esquecido.

- **Area de protecao** da assinatura, expressa em unidade da propria marca (a altura do simbolo, a altura da letra) — nunca em milimetros, que nao escalam.
- **Escala minima** por contexto (tela, impresso, bordado, favicon), e a variante que assume abaixo dela.
- **Variantes autorizadas** e seus contextos: positiva, negativa, monocromatica, reduzida (so simbolo), horizontal e vertical.
- **O que nunca se faz:** distorcer, recolorir fora da paleta, aplicar efeito, reescrever com outra fonte, poe sobre fundo que reduz contraste abaixo do minimo, rodar.
- **Co-branding:** hierarquia (quem vem primeiro e por que), separador, alinhamento **optico** (nao geometrico — marcas de pesos visuais diferentes alinhadas geometricamente parecem desalinhadas), e quem cede espaco.

---

## Eixo 7 — Intencao de motion da marca

Quando a marca se move — abertura de video, assinatura animada, transicao entre laminas, elemento em loop —, **qual e o temperamento**. Capability-level: a fisica ("a assinatura se resolve, nao se monta"), o ritmo, a duracao percebida (curta e decisiva vs longa e contemplativa), e o que **nunca** se anima.

E a ponte conceitual com a `_motion-language.md` da experiencia: a mesma marca, ritmos distintos. Sem lib, sem curva numerica, sem valor em milissegundos — isso vive nos protocolos de implementacao.

---

## Referencias de inspiracao do operador

O operador frequentemente traz prints (Pinterest, layouts, cartazes) ou links. O tratamento e o de um diretor de arte que entende o que o cliente gostou e **cria o original** — nunca o de um copista. A salvaguarda esta no `LENS_APPLICATION_PROTOCOL` §7.

**O que se destila** (nivel de arquetipo): o arquetipo de layout (diagramacao, colocacao da informacao, ritmo), o sentimento do design, o carater da relacao imagem-tipografia, e o **trabalho** das cores — como elas se relacionam, quantas ha, qual domina.

**O que NUNCA se extrai:** as cores em si, a fonte em si, o layout literal, o conteudo. Esses vem da marca do projeto.

Quando ha mais de uma referencia, **cruze-as**: o que elas tem em comum e o sinal do que o operador quer; o que elas tem de diferente e ruido de gosto. O comum vira entrada para o casamento de lentes; o diferente e descartado com a razao registrada.

O destilado vai para `direction/_references.md` (lazy) como "referencia interpretada", e a direcao segue **original**. Decisao ancorada na referencia sem ordem explicita = `decision_anchored_in_reference` (**bloqueante**). Copia literal so sob ordem explicita do operador, registrada como decisao rastreavel.

---

## Verificacao

Antes de fechar, rode as varreduras do `ART_DIRECTION_CANON` §7. Todas devem ZERAR:

- **Sete camadas presentes**, com **resultado inegociavel** cobrindo todo caso de aplicacao.
- **Sete eixos com secao propria**; eixo inaplicavel declara a razao (nunca omite).
- **Cega a stack:** grep de ferramenta/formato-de-software/propriedade-de-plataforma = zero.
- **Anti-template:** slugs de arquetipo do DESIGN_PORTAL = zero; toda decisao maior ancorada na substancia.
- **Anti-copia:** nenhuma decisao ancora em referencia sem ordem explicita.
- **Espaco negativo:** minimo de cinco proibicoes com razao.
- **Principio -> caso:** todo caso de aplicacao declara o principio que o gerou.
- **Tokens ancorados:** toda mencao a cor ou fonte referencia o nome do token de `03-brand-decisions.md`; **hex solto = zero**.
- **Meta-discurso:** grep de `recomendo`/`sugiro`/`poderia`/`talvez` = zero.

**Teste dos dois projetos:** a tabela de rastreabilidade prova que esta direcao nasceu DESTA substancia. Se ela produziria a mesma peca para outro projeto, a projecao falhou.

---

## A escrita (leis)

1. **Presente do indicativo, voz assertiva.** A peca e, se organiza, respira.
2. **Decisao narrada, nunca oferecida.**
3. **Principio antes de valor.** Todo valor concreto precedido do principio que o gera.
4. **Cega a stack.**
5. **Paragrafos dominam;** tabelas so para casos, tokens e rastreabilidade.
6. **Escrita em passadas** com o marcador `<!-- ===CONTINUA=== -->` removido ao fim.
7. **Idioma:** substrato de projeto (Nivel 2/3); nomes de token em ingles.

---

## Anti-padroes

- **A re-casagem de lente:** casar arquetipo de marca de novo aqui. A marca ja tem personalidade; casar duas vezes produz duas.
- **O manual de layout:** detalhar cada caso aqui em vez de declarar quais existem — invade o `/brand-composition` e deixa a direcao sem principios.
- **O hex solto:** contrabandear cor concreta em vez de referenciar o token travado no B4b.
- **O copista:** ancorar decisao na referencia do operador.
- **A governanca ausente:** pular o eixo 6 porque "e obvio". Area de protecao e escala minima nao sao obvias para quem nao as escreveu, e sao a primeira coisa que erode.
- **O motion com numero:** declarar duracao em milissegundos ou curva de easing. Isso e implementacao.
- **O caso inventado por simetria:** listar panfleto porque a tabela tem panfleto, num projeto que nunca imprimira nada.

---

## Entrega

O artefato fica em `core/brand/direction/00-brand-art-direction.md` conforme `schemas/core/brand-artifact-schema.md` (`brand_doc_kind: brand_direction`), mais `direction/_references.md` quando houve destilacao. Ao fim, o agente atualiza o `README.md` do tema, roda `/brain-map rebuild` e sugere seguir para `/brand-composition`. O relatorio ao operador destaca os principios nomeados, os casos de aplicacao declarados, e as proibicoes do espaco negativo.
