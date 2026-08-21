---
name: image-direction-method
description: Metodologia canonica da direcao de imagem — os nove eixos escritos em correspondencia literal com o image-prompt-craft (composicao, luz, textura, geografia, mood, mundo de cor, tratamento, diretivas negativas, consistencia de serie), mais tratamento de pessoas e variacoes por colecao. Consumida internamente pelo agente brand-art-director em modo direcao de imagem. Preserva o espaco negativo planejado para tipografia e a regra de aprofundar a lente ja casada em vez de re-casar.
non_user_invocable: true
protocol_skill_role: internal_canonical_reference
---

# Image Direction Method — A Direcao de Imagem

## O que esta skill produz

A **direcao de imagem** de uma marca, materializada em `core/brand/image-direction.md` — a descricao operacional de como sao as imagens deste universo. O conceito imagetico do B2 diz **que mundo** a marca habita; este documento diz **como se fotografa (ou se gera) dentro dele**.

A forma e a decisao mais importante desta skill: **os nove eixos deste documento sao literalmente os nove eixos que o `image-prompt-craft` usa para redigir um prompt.** A correspondencia e deliberada, e ela reduz a zero a distancia entre a decisao de marca e o texto que vai para o gerador. Um documento organizado de outra forma obrigaria cada geracao a traduzir — e traducoes divergem.

**A consequencia medida da ausencia deste documento:** cada geracao reconstroi a direcao a partir do conceito, e reconstrucoes divergem. A colecao sai com cada peca certa e o conjunto errado — imagens que nao se reconhecem como parentes. A passada de harmonia do `brand-asset-producer` detecta isso **depois** de gerar e de pagar; este documento previne **antes**.

---

## Contrato de invocacao

O agente chega com: `core/brand/01-brand-universe.md` (o conceito imagetico e o tratamento fotografico — a substancia), `core/brand/03-brand-decisions.md` (**paleta travada** — o vies cromatico deriva dela), `core/brand/direction/00-brand-art-direction.md` quando existe (o eixo 5 informa onde o espaco negativo precisa estar), e a lente imagetica **ja casada no B2**.

**Aprofunda a lente casada; nunca re-casa.** O arquetipo imagetico foi escolhido no B2 contra a substancia. Casar de novo aqui produz duas gramaticas visuais para a mesma marca.

---

## Os nove eixos

### 1. Composicao e enquadramento

Os angulos que a marca usa e os que ela recusa. O tipo de corte (aberto, medio, macro). A profundidade de campo e o que ela isola. A regra de composicao dominante — e a excecao autorizada.

**E aqui que vive a decisao mais operacional do documento: o espaco negativo planejado.** Toda imagem que vai receber tipografia precisa de uma area de baixa complexidade **onde a composicao institucional vai por o texto**. Declare onde: um terco superior, uma faixa lateral, o quadrante inferior. Sem isso, cada peca resolve legibilidade com uma caixa opaca por cima, e a caixa opaca le como remendo em toda peca da marca.

### 2. Luz

A qualidade (dura e direcional vs suave e envolvente), a direcao dominante, a temperatura, e o comportamento das sombras (profundas e graficas vs abertas e suaves). **A luz e o instrumento principal de mood** — mais que a cor, mais que o assunto. Uma direcao de imagem que trata a luz de passagem nao dirige nada.

### 3. Textura e materia

A superficie das imagens: limpa e digital, ou com grao, halation, imperfeicao. Se ha textura, **de onde ela vem** (grao de pelicula, ruido digital, materia do proprio assunto) e **quanta**. Textura e o eixo que mais rapidamente diferencia duas marcas com o mesmo assunto.

### 4. Geografia da imagem

O espaco: cenario limpo ou habitado, escala do assunto no quadro, presenca de horizonte, relacao entre figura e ambiente. Se o cenario tem regra — *"o cenario e sempre despovoado"*, *"sempre ha um segundo plano legivel"* —, ela vive aqui.

### 5. Mood e atmosfera

O sentimento. Escrito como **estado**, nao como adjetivo de catalogo: nao "moderno e sofisticado", mas *"a imagem parece um instante antes de algo acontecer"*. Estado dirige; adjetivo de catalogo produz imagem de banco.

### 6. Mundo de cor

O vies cromatico, **derivado da paleta travada**: quais cores da marca aparecem na imagem, em que proporcao, e o que a imagem faz com as que nao aparecem. Declare tambem o que a imagem **nunca** carrega (uma cor de acento que so existe na interface, por exemplo).

### 7. Tratamento

O grading e o acabamento: contraste, ponto preto, saturacao, se ha viragem de tom nas sombras ou nas altas luzes. Coerente com o conceito imagetico do B2 e com a paleta.

### 8. Diretivas negativas

O que **nunca** aparece. Tres classes, e as tres importam:

- **Assunto proibido** — o que o produto ou a marca nao quer associar.
- **Estetica proibida** — o que a marca recusa (a pose de banco de imagem, o sorriso de catalogo, o gradiente arco-iris, o mockup em perspectiva forcada).
- **Cliche do setor** — a imagem que **todo** concorrente usa. Nomea-la e o que impede a marca de produzi-la sem perceber.

### 9. Consistencia de serie

O que faz duas imagens deste universo se reconhecerem como parentes. Nao e "a mesma cor" — e o conjunto de invariantes: a mesma qualidade de luz, a mesma escala de detalhe, o mesmo tratamento, o mesmo grau de encenacao. **Declare tres a cinco invariantes nomeados.** Sao eles que a passada de harmonia do QA verifica.

---

## Tratamento de pessoas

Quando o produto mostra pessoas — e a maioria mostra —, este bloco e obrigatorio. Sem ele, a geracao produz o cliche de banco de imagem por default.

- **Enquadramento e distancia:** rosto, meio corpo, pessoa no ambiente. E o que a distancia comunica.
- **Direcao de olhar:** para a camera (confronto, confianca), para fora do quadro (aspiracao), para a tarefa (competencia).
- **Encenacao:** flagrante documental ou pose declarada. A meia-encenacao — a pose fingindo flagrante — e o cliche mais comum e o mais facil de detectar.
- **Diversidade como decisao declarada.** Nao como caixa a marcar: quem o produto serve, e como isso aparece nas imagens, escrito com a mesma clareza dos demais eixos.
- **Maos, gestos e objetos.** O que as pessoas fazem nas imagens desta marca — e o eixo que mais separa uma imagem verdadeira de uma imagem de estoque.

---

## Variacoes por colecao

A direcao e uma; as colecoes variam dentro dela. Cada colecao declara **o que herda** e **os dois ou tres eixos em que diverge** — nunca uma direcao paralela.

| Colecao tipica | Divergencia comum |
|---|---|
| Institucional (brand book, apresentacao) | encenacao mais alta, assunto mais simbolico |
| Editorial (cabecalho de artigo, tema) | geografia mais aberta, espaco negativo maior para titulo |
| Produto | luz mais controlada, cenario mais limpo, escala mais proxima |
| Retrato | tratamento de pessoas em primeiro plano, luz mais suave |
| Textura de fundo | assunto abstrato, contraste baixo, sem ponto focal |

**Uma colecao que diverge em mais de tres eixos nao e uma colecao — e uma segunda direcao**, e isso e um sinal de que a marca tem dois universos e nao decidiu.

---

## Verificacao

- **Nove eixos presentes**, na ordem canonica.
- **Espaco negativo declarado** no eixo 1 — sem ele, a composicao institucional nao fecha.
- **Diretivas negativas com as tres classes** (assunto, estetica, cliche do setor).
- **Invariantes de serie nomeados** (3 a 5).
- **Tratamento de pessoas** presente quando o produto mostra pessoas; ausencia declarada com razao quando nao mostra.
- **Vies cromatico ancorado** na paleta travada; **hex solto = zero**.
- **Anti-template:** slugs de arquetipo do portal = zero.
- **Mood como estado, nao como adjetivo:** grep de pares de adjetivo generico ("moderno e sofisticado", "limpo e minimalista") = zero.
- **Meta-discurso:** grep de `recomendo`/`sugiro`/`poderia`/`talvez` = zero.

---

## Anti-padroes

- **O adjetivo de catalogo.** "Moderno, limpo, sofisticado." Nao dirige; produz imagem de banco.
- **A luz de passagem.** Um paragrafo sobre luz, tres sobre assunto. Inverte a importancia.
- **O espaco negativo esquecido.** Toda peca institucional resolve com caixa opaca.
- **A colecao paralela.** Uma colecao que diverge em tudo — sao duas marcas.
- **A re-casagem de lente.** Casar arquetipo imagetico de novo.
- **A diversidade tacita.** Nao declarar quem aparece; o gerador decide, e ele decide pelo default do treino.
- **O cliche nao nomeado.** Nao listar a imagem que todo concorrente usa — e por isso produzi-la.

---

## Entrega

O artefato fica em `core/brand/image-direction.md` conforme `schemas/core/brand-artifact-schema.md` (`brand_doc_kind: image_direction`). Ao fim, o agente atualiza o `README.md` do tema, roda `/brain-map rebuild` e sugere `/brand-assets --for=institutional`. O relatorio destaca os invariantes de serie, o espaco negativo declarado, e os cliches nomeados.
