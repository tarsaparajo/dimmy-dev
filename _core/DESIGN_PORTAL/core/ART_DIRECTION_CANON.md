---
portal_version: "1.0.0"
family: core
---

# ART_DIRECTION_CANON — A anatomia e a barra de qualidade de um documento de direcao (v1.147.0+)

**Tipo:** doutrina canonica do `_core/DESIGN_PORTAL/`.
**Consumidores:** `brand-art-director` (direcao institucional, `core/brand/direction/`), `art-director` (direcao de experiencia, `core/art-direction/_experience-direction.md`), e toda skill de metodo que produza um documento de direcao.
**Fronteira:** este arquivo diz **o que um documento de direcao precisa ter e em que nivel**. Ele NAO diz que estetica adotar — a estetica nasce da projecao dos arquetipos-lente atraves da substancia do projeto (`LENS_APPLICATION_PROTOCOL.md`).

---

## 1. A tese

Um documento de direcao existe para que alguem que nao participou das decisoes consiga **executar como se tivesse participado**. Ele falha de duas maneiras, e as duas sao comuns:

- **Falha por vaguidade.** "Design limpo e moderno, com boa hierarquia." Nao dirige nada; qualquer resultado o satisfaz, e por isso qualquer resultado sai.
- **Falha por catalogo.** Uma lista de valores de token sem principio nenhum. Diz o que fazer numa situacao e emudece em todas as outras, e o executor volta a improvisar no primeiro caso que a lista nao previu.

O documento correto vive entre os dois: **principios que geram decisoes** para os casos que ele nao enumerou, mais **decisoes concretas o suficiente** para que os casos que ele enumerou nao dependam de interpretacao. A regra pratica que separa os tres: *se o executor precisa perguntar, o documento e vago; se ele precisa perguntar sobre um caso que o documento nao previu e nao consegue derivar a resposta dos principios, o documento e catalogo.*

> **A barra:** o documento e bom quando um executor competente e sem repertorio do projeto produz, a partir dele, uma peca que o autor da direcao reconheceria como sua.

---

## 2. As duas audiencias, e por que a anatomia difere

| | **Direcao institucional** (`core/brand/direction/`) | **Direcao de experiencia** (`core/art-direction/`) |
|---|---|---|
| Governa | a marca **fora** do produto | a marca **dentro** do produto |
| Pecas | story, post, carrossel, cartaz, panfleto, apresentacao, capa, banner | paginas, telas, regioes de shell, componentes |
| Superficie | estatica, uma peca por vez, sem estado | interativa, com estado, com tempo, com toque |
| Executor tipico | um designer, ou **um modelo recebendo o documento junto com o texto** | um implementador de front-end |
| Fisica dominante | composicao e diagramacao | navegacao, hierarquia de interacao, responsividade |
| Secoes exclusivas | casos de aplicacao, governanca de uso, co-branding | estados, responsividade, acessibilidade operacional, feedback, wayfinding |

**A distincao NAO e de qualidade nem de profundidade** — as duas exigem o mesmo nivel de minucia. E de **objeto**: uma trata de pecas que nao respondem ao usuario, a outra de superficies que respondem.

---

## 3. Anatomia comum (as sete camadas obrigatorias)

Todo documento de direcao, das duas audiencias, carrega estas sete camadas nesta ordem. Uma camada ausente e drift de direcao — e a ausencia da **7** e a mais cara, porque ela e a unica que o executor consegue verificar sozinho.

### Camada 1 — Principios (3 a 7)

O que a direcao acredita, em prosa assertiva. Cada principio e **nomeado** (para virar vocabulario de conversa), tem uma frase de tese, e declara **a tensao que resolve**. Um principio que nao resolve tensao nenhuma e decoracao — se ninguem razoavel discordaria dele, ele nao esta dirigindo.

Cada principio ancora numa ancora de projecao do arquetipo casado (LENS_APPLICATION §2) — isto e, ele **projeta a substancia do projeto**, nao repete a lente.

### Camada 2 — Gramatica

O **como**, decomposto nos eixos que a audiencia exige (§4 e §5 abaixo). E a camada mais longa. Prosa milimetrica, presente do indicativo, decisao narrada nunca oferecida.

### Camada 3 — Espaco negativo

O que a direcao **nunca** faz. Esta camada carrega mais informacao por linha que qualquer outra, porque proibicao e falseavel: *"a marca nunca centraliza texto corrido"* dirige mais que tres paragrafos sobre alinhamento. Minimo de cinco proibicoes, cada uma com a razao.

### Camada 4 — Aplicacoes

Os casos concretos que a direcao governa, cada um levado ate o nivel de execucao. Na direcao institucional sao os **casos de composicao** (§4.4); na de experiencia sao os **tipos de superficie e seus estados** (§5.4).

A regra que impede esta camada de virar catalogo: **cada caso declara qual principio da Camada 1 o gerou**. Um caso sem principio de origem e uma decisao avulsa, e decisao avulsa nao ensina o executor a decidir o proximo caso.

### Camada 5 — Degradacao e limites

O que acontece quando as condicoes ideais nao existem: espaco insuficiente, texto mais longo que o previsto, imagem de qualidade ruim, tela pequena, impressao monocromatica, ausencia de rede. **Direcao que so descreve o caso feliz e uma direcao que sera abandonada no primeiro caso real.**

### Camada 6 — Modos de falha

O kitsch especifico **desta** direcao — como ela degrada quando mal aplicada por alguem que entendeu a letra e perdeu o espirito. Escrito para o executor se reconhecer no erro antes de comete-lo.

### Camada 7 — Resultado inegociavel

Por caso de aplicacao (ou por secao/regiao), **uma frase** que declara o que o executor DEVE reproduzir. Nao e sugestao: e o contrato de fidelidade que o revisor verifica.

> Esta camada e o que transforma um documento bonito em um documento **cobravel**. O `art_direction_fidelity_gap` do `impl-reviewer` existe porque ela existe.

### Camada 8 (transversal) — Rastreabilidade

A tabela obrigatoria do `LENS_APPLICATION_PROTOCOL` §4: cada decisao maior aponta o trecho literal da substancia que a gerou. Decisao ancorada na lente e finding `decision_anchored_in_lens` (`high`, bloqueante).

---

## 4. Eixos obrigatorios da direcao INSTITUCIONAL

Alem das sete camadas, a gramatica (Camada 2) da direcao institucional decompoe-se nestes eixos. Cada um e uma **secao propria** — omitir um e drift.

### 4.1 Dinamica de layout

Como a peca se organiza: os campos de forca da composicao, o ponto de entrada do olho, a relacao entre massa e vazio, a tensao entre centro e margem. Descreve o **comportamento** da composicao, nao um grid especifico (o grid concreto vive no Composition System).

### 4.2 Relacoes tipograficas

A tipografia como **sistema de relacoes**, nao como lista de tamanhos: o salto entre display e corpo, o comportamento do tracking conforme a escala cresce (texto grande pede aperto; texto pequeno pede respiro), o entrelinhamento em funcao do tamanho e do comprimento de linha, o que carrega enfase (peso, escala, cor, posicao — e em que ordem de preferencia), e o que **nunca** carrega enfase.

### 4.3 Diagramacao e ritmo

Margens e respiros como sistema proporcional (nao numeros avulsos), o ritmo vertical, o alinhamento dominante e as excecoes permitidas, o comportamento de blocos empilhados, e o tratamento de listas, tabelas e citacoes quando a peca as carrega.

### 4.4 Casos de aplicacao

O inventario das pecas que a marca produz, cada uma com proporcao, hierarquia esperada, colocacao da marca e comportamento do texto. Este eixo **aponta** para o Composition System (`core/brand/composition/`), que detalha cada caso — a direcao declara **quais** casos existem e **por que**; a composicao detalha **como**.

### 4.5 Relacao imagem-tipografia

Como texto e imagem coabitam: quando o texto se sobrepoe e o que garante legibilidade (o tratamento, nunca "usar sombra"), quando a imagem e emoldurada e como, quando ela sangra, e como o mundo de cor da marca convive com o mundo de cor da imagem.

### 4.6 Governanca de uso

O que protege a marca de erosao: area de protecao da assinatura, escala minima, as variantes autorizadas e seus contextos (positiva, negativa, monocromatica, reduzida), o que nunca se faz com a marca (distorcer, recolorir, aplicar efeito, reescrever), e o comportamento em **co-branding** (hierarquia, separador, alinhamento optico, quem cede espaco).

### 4.7 Intencao de motion da marca

Quando a marca se move — abertura de video, animacao de assinatura, transicao entre laminas —, **qual e o temperamento** desse movimento. Capability-level, sem lib e sem curva numerica: a fisica ("a assinatura se resolve, nao se monta"), o ritmo, o que nunca se anima. E a ponte conceitual com a `_motion-language.md` da experiencia, mantendo a mesma marca com ritmos distintos.

---

## 5. Eixos obrigatorios da direcao de EXPERIENCIA

A gramatica da direcao de experiencia decompoe-se nestes eixos. Os quatro primeiros espelham os institucionais (mesma materia, outro objeto); os demais existem porque a superficie responde.

### 5.1 Hierarquia e composicao de tela

O que o olho encontra primeiro e por que; como a importancia se codifica (posicao, escala, peso, cor, isolamento); a densidade-alvo por tipo de superficie; e a relacao entre chrome e conteudo.

### 5.2 Disciplina tipografica em interface

As mesmas relacoes do §4.2, mais o que so existe em tela: a escala que responde a preferencia de tamanho do usuario, o comportamento em coluna estreita, os numerais tabulares onde o valor muda, e o limite de comprimento de linha para leitura confortavel.

### 5.3 Materiais, profundidade e superficie

Como as camadas se distinguem: opacidade, desfoque, sombra, borda, e o que cada uma **significa** na hierarquia. A regra de nao empilhar duas superficies translucidas, o comportamento da sombra sobre fundos diferentes, e como a superficie **chega** (materializa) em vez de simplesmente aparecer.

### 5.4 Doutrina de estados

Cada regiao que carrega dado declara seus estados como **cidadaos de primeira classe**, nao como afterthought: vazio, carregando, parcial, erro, sucesso, offline. A direcao declara a intencao de cada um (o que o usuario ve, o que ele entende, o que ele pode fazer em seguida); o **texto** de cada estado e do corpus de conteudo; a **implementacao** e do executor.

> **A classe de defeito que este eixo fecha, medida:** a tela de login que diz "confira sua caixa de entrada" mesmo quando o navegador nao resolveu o DNS do servidor. Ela engole o erro de rede, engole o servidor inalcancavel, e custa horas de diagnostico em hipoteses erradas — porque a interface se recusa a dizer o que sabe.

### 5.5 Estrategia de responsividade

Como a composicao se readequa conforme a tela muda, em vocabulario capability-level (DESIGN_TAXONOMY §8b): o que **colapsa**, o que **reordena**, o que se **substitui**, o que **escala**, o que se **oculta-e-revela**, e — sempre explicito — como a **navegacao se transforma**. A direcao declara a politica; os page docs declaram o delta por secao.

### 5.6 Iconografia

O carater do sistema de icones: peso do traco, terminacoes, grau de arredondamento, nivel de detalhe, a grade em que sao desenhados, e a regra de quando um icone acompanha rotulo e quando pode existir sozinho.

### 5.7 Postura de tema (claro/escuro)

Se o produto tem tema, a direcao declara **a postura**, nao a paleta: o tema e uma inversao ou uma reformulacao; o que a cor de acao faz em cada tema; como a profundidade se expressa quando a sombra deixa de funcionar; e o comportamento na troca (instantanea ou suavizada, e por que).

### 5.8 Gramatica de formularios

A superficie onde a maioria dos produtos falha e quase nenhuma direcao entra: posicao e comportamento do rotulo, o que substitui o placeholder como rotulo, densidade e agrupamento de campos, o **momento** da validacao (a direcao declara: inline no borrao, nunca so no envio), como o erro se apresenta sem deslocar o layout, e o estado do botao durante o envio.

### 5.9 Direcao de visualizacao de dados (gated)

So quando o produto exibe dados quantitativos. A postura de cor em series (categorica vs sequencial vs divergente), a regra de eixo e escala (e a proibicao de eixo truncado sem marca), a densidade, o comportamento de tooltip/legenda, e o que acontece quando ha dado demais ou dado de menos.

### 5.10 Postura de acessibilidade

Contraste como decisao de direcao (nao remediacao): quando um par de tokens reprova, **muda o token, nao afrouxa o contraste**. Mais: foco visivel especificado e nunca removido "por estetica", ordem de leitura declarada, alvos de toque alcancaveis, e a degradacao sob reducao de movimento e de transparencia.

### 5.11 Feedback e wayfinding

As quatro classes de feedback (status, conclusao, aviso, erro) e onde cada uma aparece. E as quatro perguntas que toda tela responde: *onde estou, para onde posso ir, o que ha la, como saio*. Uma tela que nao responde a quarta e uma armadilha.

### 5.12 Intencao de som e haptica (opcional)

Quando o produto tem som ou vibracao, a direcao declara os tres criterios: **causalidade** (o que causou o feedback e obvio), **harmonia** (visual, som e haptica no mesmo instante) e **utilidade** (feedback so onde ganha o lugar — feedback demais treina o usuario a ignorar todo ele).

---

## 6. Leis de escrita (as duas audiencias)

1. **Presente do indicativo, voz assertiva.** A peca e, se ve, se move. Zero condicional.
2. **Decisao narrada, nunca oferecida.** O racional entra como conviccao ("e desenho, nao acidente"), jamais como comparacao de alternativas.
3. **Principio antes de valor.** Todo valor concreto e precedido pelo principio que o gera — senao o executor nao sabe extrapolar.
4. **Cego a stack.** Nenhuma lib, framework ou propriedade de plataforma. Motion e composicao em vocabulario capability-level; a ponte tecnica vive nos protocolos de implementacao.
5. **Paragrafos dominam.** Tabelas so para conjuntos fechados (casos, tokens, rastreabilidade).
6. **Escrita em passadas** para os docs longos, com o marcador `<!-- ===CONTINUA=== -->` removido ao fim.
7. **Idioma:** substrato de projeto (Nivel 2/3); nomes de token e element keys em ingles.

---

## 7. Verificacao (o que toda direcao passa antes de fechar)

| Varredura | Criterio |
|---|---|
| Sete camadas presentes | nenhuma ausente; a **7** (resultado inegociavel) cobre todo caso/secao |
| Eixos obrigatorios | todos os de §4 (institucional) ou §5 (experiencia) tem secao propria; os `gated` declaram inaplicabilidade **com razao**, nunca por omissao |
| Anti-template | slugs de arquetipo do portal = zero; toda decisao maior ancorada na substancia |
| Anti-copia | nenhuma decisao ancora em referencia de inspiracao sem ordem explicita (`decision_anchored_in_reference`) |
| Cegueira a stack | grep de lib/framework/propriedade-de-plataforma = zero |
| Espaco negativo | minimo de cinco proibicoes, cada uma com razao |
| Principio -> caso | todo caso de aplicacao declara o principio que o gerou |
| Meta-discurso | grep de `recomendo`/`sugiro`/`poderia`/`talvez` = zero (o proprio doc de verificacao e isento — ele existe para nomear os termos) |

**Contraprova:** um documento que passa todas as varreduras e ainda assim produziria a mesma peca para outro projeto **falhou** — e o teste dos dois projetos do `LENS_APPLICATION_PROTOCOL` §6, aplicado a direcao.

---

## 8. Referencias

- `_core/DESIGN_PORTAL/core/LENS_APPLICATION_PROTOCOL.md` — arquetipo como lente, projecao, rastreabilidade, anti-copia.
- `_core/DESIGN_PORTAL/core/DESIGN_TAXONOMY.md` — espectros, superficies, tokens, element keys, vocabulario de motion e de responsividade.
- `_core/DESIGN_PORTAL/core/MOTION_VOCABULARY.md` — o vocabulario e a gramatica de decisao de motion.
- `_core/DESIGN_PORTAL/core/INTERFACE_CRAFT_CANON.md` — a baseline de craft de interface.
- `_core/DESIGN_PORTAL/composition-archetypes/` — as gramaticas de composicao institucional (Camada 4 da direcao institucional).
