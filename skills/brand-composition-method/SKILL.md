---
name: brand-composition-method
description: Metodologia canonica do sistema de composicao institucional — a gramatica transversal (unidade, grid, ritmo, assinatura, imagem+tipo, cor em superficie) mais o documento auto-suficiente por caso de aplicacao, com escala tipografica POR FORMATO. Consumida internamente pelo agente brand-art-director em modo composicao. Preserva a auto-suficiencia por caso (o doc se le sozinho), a especificidade executavel (grid e margens em fracao do formato) e o resultado inegociavel por caso.
non_user_invocable: true
protocol_skill_role: internal_canonical_reference
---

# Brand Composition Method — O Sistema de Composicao Institucional

## O que esta skill produz

O **sistema de composicao** de uma marca, materializado em `core/brand/composition/` — a geometria que transforma a direcao de arte em peca concreta. Uma gramatica transversal (`00-grammar.md`) mais um documento por caso de aplicacao (`cases/{case}.md`).

**O proposito e operacional e ele define a forma.** Este conjunto — direcao institucional, este sistema, tipografia travada, paleta travada — e entregue de uma vez, com um texto e (quando houver) uma imagem aprovada, a quem vai produzir a peca: um designer, ou **um modelo**. Duas exigencias decorrem disso:

**Auto-suficiencia por caso.** O documento de um caso se le sozinho. Quem vai produzir um story nao reconstroi o sistema a partir de sete arquivos — o doc do caso repete o que precisa da gramatica, com a repeticao declarada como tal. *Repeticao deliberada e mais barata que referencia cruzada quando o leitor e externo.*

**Especificidade executavel.** Grid em colunas e calha, margens em **fracao do formato** (nunca em pixels — pixel nao escala entre formatos), escala tipografica **por formato**, posicao da assinatura, e o comportamento quando o conteudo diverge do previsto.

---

## Contrato de invocacao

O agente chega com: `core/brand/direction/00-brand-art-direction.md` (**pre-condicao HARD** — o eixo 4 e a lista de casos a detalhar), `core/brand/03-brand-decisions.md` (tipografia e paleta travadas), `core/brand/01-brand-universe.md`, e o caso-alvo quando ha `--case=`.

**Os casos vem do eixo 4 da direcao, nunca de uma lista generica.** Escrever um caso que a direcao nao declarou e produzir um documento que ninguem usa e que envelhece sem ninguem notar.

---

## Parte 1 — A gramatica transversal (`00-grammar.md`)

O que vale para **todos** os casos, escrito uma vez.

### A unidade

Uma marca compoe sobre uma **unidade** — a medida da qual margens, calhas e ritmo derivam. Ela e declarada como **fracao do formato** (por exemplo, um quarenta-avos da largura), nao como valor absoluto, porque so a fracao atravessa o story vertical e a lamina horizontal mantendo a mesma sensacao.

Toda distancia do sistema e um multiplo da unidade. Uma distancia que nao e multiplo e uma excecao, e excecao carrega razao escrita.

### O grid

Colunas e calha por familia de formato (vertical, quadrado, horizontal). O grid nao precisa ser o mesmo nos tres — precisa ser **derivado do mesmo principio**. Declare tambem o **ritmo vertical**: a distancia base entre blocos, e como ela varia para agrupar e separar (proximidade implica relacao).

### A assinatura no sistema

Posicao canonica por familia de formato, escala em funcao da largura do formato (nunca fixa), variante por contexto de fundo, e a area de protecao expressa em unidade da propria marca.

### Imagem e tipografia

A regra transversal de convivencia: quando o texto pousa sobre imagem, o que garante contraste (o tratamento **na imagem**); quando a imagem e emoldurada, qual e a proporcao da moldura; qual e o ponto focal padrao no recorte.

### Cor em superficie

Como a paleta travada se comporta em **campo cheio** — o que pode ser fundo pleno, o que so pode ser acento, o par de texto sobre cada superficie e o contraste verificado. Este bloco e o que impede a peca de usar uma cor de acento como fundo de meio metro quadrado.

### Escala tipografica: o principio

A escala **nao e unica**. A gramatica declara o **principio** de derivacao (a relacao entre display, subtitulo, corpo e legenda; o salto; o comportamento do tracking conforme a escala cresce) e cada caso deriva **seus proprios valores**. Uma escala unica atravessando 9:16 e 16:9 produz peca errada em pelo menos um dos dois.

---

## Parte 2 — O documento de caso (`cases/{case}.md`)

Dez blocos. Nenhum e opcional; um bloco inaplicavel declara a razao.

**1. Proporcao e area segura.** O formato e a margem que nenhum elemento cruza — incluindo as **areas que a plataforma cobre** (barra superior, rodape de interface, zona de gesto). Peca desenhada sem area segura e peca com a assinatura escondida atras de um botao.

**2. Grid deste caso.** Colunas, calha e ritmo, derivados da unidade.

**3. Escala tipografica deste formato.** Os tamanhos e pesos concretos, derivados da familia travada e do principio da gramatica. Com o **comprimento maximo de linha** em caracteres.

**4. Colocacao da assinatura.** Posicao, escala, variante, area de protecao — para este formato.

**5. Gramatica casada.** Qual(is) arquetipo(s) de `composition-archetypes/` governa(m) este caso e qual e a **dominante** quando ha duas. Com a razao: por que esta gramatica serve esta peca.

**6. Comportamento do texto.** O que acontece quando o texto e mais curto que o previsto (o vazio cresce onde? a escala sobe?) e quando e mais longo (a escala cede? quebra em mais linhas? o conteudo e cortado e por onde?). **Este bloco e o que separa um sistema de um mockup** — mockup assume o texto ideal; sistema sobrevive ao texto real.

**7. Comportamento da imagem.** Recorte para este formato, ponto focal, tratamento para receber tipografia (quando o caso o exige), e o que fazer quando a imagem disponivel nao suporta o corte.

**8. Degradacao.** Monocromatico, baixa resolucao, **sem imagem disponivel** (o caso mais comum e o menos previsto — quase todo sistema precisa de uma versao so-tipografica de cada caso).

**9. Resultado inegociavel.** Uma frase declarando o que quem executa DEVE reproduzir.

**10. Exemplo descrito.** Uma peca concreta narrada elemento a elemento — nao um mockup, uma **descricao executavel**: "o quadro abre com a imagem sangrando nos quatro lados; a partir de um terco da altura, a gradacao escurece progressivamente ate o rodape; a afirmacao ocupa duas linhas alinhadas a esquerda, comecando na segunda coluna...". E o bloco que mais ensina, e o unico que prova que o sistema fecha.

---

## Verificacao

- **Todo caso declarado no eixo 4 da direcao tem documento**; nenhum documento sem caso declarado.
- **Auto-suficiencia:** cada doc de caso carrega o que precisa da gramatica (a repeticao e declarada como tal).
- **Escala por formato:** nenhum caso reusa a escala de outro sem declarar que a compartilha e por que.
- **Fracao, nao pixel:** grep de unidade absoluta em margem/calha/grid = zero.
- **Tokens ancorados:** toda cor e fonte referencia o token travado; **hex solto = zero**.
- **Area segura declarada** em todo caso destinado a plataforma com interface por cima.
- **Comportamento do texto e degradacao** presentes em todo caso.
- **Resultado inegociavel** em todo caso.
- **Anti-template:** slugs de arquetipo do portal = zero.
- **Meta-discurso:** grep de `recomendo`/`sugiro`/`poderia`/`talvez` = zero.

---

## Anti-padroes

- **A escala unica.** Um conjunto de tamanhos atravessando todos os formatos. Errado em pelo menos um.
- **O pixel no grid.** Margem em valor absoluto; o sistema quebra no primeiro formato novo.
- **O caso sem degradacao.** Sistema que so descreve o caso feliz e abandonado na primeira peca sem imagem boa.
- **O mockup disfarcado de sistema.** Descrever a peca ideal e calar sobre o texto longo e a imagem ruim.
- **A referencia cruzada em cascata.** "Ver gramatica §3" repetido cinco vezes num doc de caso — o leitor externo desiste. Repetir e mais barato.
- **O caso inventado por simetria.** Panfleto num projeto que nunca imprimira.
- **A area segura esquecida.** A assinatura embaixo da barra de gesto.

---

## Entrega

Os artefatos ficam em `core/brand/composition/` conforme `schemas/core/brand-artifact-schema.md` (`brand_doc_kind: composition_grammar | composition_case`). Ao fim, o agente atualiza o `README.md` do tema, roda `/brain-map rebuild` e sugere seguir para `/image-direction` ou `/brand-assets --for=institutional`. O relatorio destaca os casos escritos, a unidade do sistema, e os resultados inegociaveis.
