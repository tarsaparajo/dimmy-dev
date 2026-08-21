---
portal_version: "1.0.0"
family: core
---

# MOTION_VOCABULARY — o vocabulario e a gramatica de decisao de motion (v1.148.0+)

**Tipo:** doutrina canonica do `_core/DESIGN_PORTAL/`.
**Consumidores:** `art-director` (camada L3 e `_motion-language.md`), `brand-art-director` (o eixo 7 da direcao institucional), `interaction-designer`, `wave-reviewer` e `spec-reviewer` (quando cobram coerencia de motion).
**Fronteira:** este arquivo e **capability-level**. Nenhuma lib, nenhuma curva numerica, nenhum valor em milissegundos. Os valores concretos vivem em `skills/animation-implementation-protocol/SKILL.md`, que e o lado stack-aware e pode nomear classe de biblioteca.

---

## 1. Por que um vocabulario, e por que ele vem antes da gramatica

Um operador descreve motion pelo que **sente**: *"aquele negocio meio elastico quando o menu abre"*, *"o efeito de rolagem do iOS que resiste e volta"*, *"quando o texto aparece letra por letra"*. Um agente que nao tem o termo exato responde com uma aproximacao, e a aproximacao vira decisao — porque ninguem volta para conferir se *"animacao suave"* era mesmo o que se queria.

O vocabulario existe para fazer a **traducao reversa**: da sensacao para o termo. Ele serve tres momentos:

- **Na conversa com o operador** — nomear o que ele descreveu, para que os dois estejam falando da mesma coisa.
- **Na escrita da direcao** — usar o termo preciso em vez da parafrase, para que o executor nao interprete.
- **Na revisao** — verificar se o motion entregue e o motion descrito.

> **A regra de uso:** quando o operador descreve um efeito sem nomea-lo, devolva o **termo** primeiro e a explicacao depois. Quando dois termos competem, **contraste-os** — e o contraste que ensina.

---

## 2. Glossario

### Entradas e saidas — como elementos aparecem e desaparecem

- **Fade in / fade out** — o elemento aparece ou some por mudanca de opacidade.
- **Slide in** — entra deslizando de fora do quadro (de um dos quatro lados).
- **Scale in** — cresce ate o tamanho final ao aparecer, quase sempre acompanhado de fade.
- **Pop in** — aparece com leve ultrapassagem, como se quicasse ao chegar.
- **Reveal** — o conteudo e descoberto progressivamente, por recorte ou mascara, em vez de aparecer inteiro.
- **Enter / exit** — a animacao que o elemento toca ao ser inserido ou removido da tela.

### Sequenciamento e tempo — coordenar varios elementos ou momentos

- **Interpolacao** — a geracao dos quadros intermediarios entre um estado e outro, que e o que torna a mudanca continua.
- **Stagger** — varios itens animam em cascata, cada um com um pequeno atraso em relacao ao anterior.
- **Orquestracao** — o encadeamento deliberado de varias animacoes para que leiam como um movimento so.
- **Atraso** — o tempo antes de a animacao comecar.
- **Duracao** — quanto a animacao leva.
- **Animacao em passos** — a animacao avanca em incrementos discretos em vez de continuamente (um contador, um cronometro).

### Movimento e transformacao — mudar posicao, tamanho ou angulo

- **Translacao** — mover ao longo de um eixo.
- **Escala** — aumentar ou reduzir.
- **Rotacao** — girar em torno de um ponto.
- **Inclinacao (skew)** — cisalhar o elemento fora do retangulo.
- **Giro 3D** — rotacionar em profundidade, criando dimensao.
- **Perspectiva** — a intensidade do efeito tridimensional; menor valor exagera a profundidade, como se o observador estivesse mais perto.
- **Origem da transformacao** — o ponto ancora a partir do qual a escala ou a rotacao acontece.
- **Animacao ciente da origem** — o elemento cresce **a partir do gatilho** que o abriu, em vez de a partir do proprio centro. E a diferenca entre um menu que parece sair do botao e um que parece aparecer do nada.

### Transicoes entre estados — conectar um estado, tela ou elemento a outro

- **Crossfade** — um elemento esmaece enquanto outro surge, no mesmo lugar.
- **Transicao de continuidade** — a mudanca mantem o usuario orientado ligando visualmente o antes e o depois.
- **Morph** — uma forma se transforma continuamente em outra.
- **Transicao de elemento compartilhado** — um elemento viaja e se transforma de uma posicao para outra (a miniatura que vira o cartao aberto).
- **Animacao de layout** — quando o tamanho ou a posicao muda, o elemento **anima** ate o novo lugar em vez de saltar.
- **Sanfona (collapse)** — uma secao expande e recolhe a propria altura para mostrar ou esconder conteudo.
- **Transicao ciente de direcao** — o conteudo desliza para um lado ao avancar e para o outro ao voltar, dando sentido de direcao a navegacao.

### Rolagem — movimento ligado ao scroll ou a navegacao

- **Revelacao por rolagem** — elementos entram ou esmaecem conforme alcancam a area visivel.
- **Animacao dirigida por rolagem** — o progresso da animacao e ligado **diretamente** a posicao do scroll (nao disparado por ela).
- **Parallax** — fundo e primeiro plano se movem em velocidades diferentes, criando profundidade.
- **Cena pinada** — a secao trava na tela e o scroll passa a dirigir uma linha do tempo interna.
- **Transicao de pagina** — a animacao entre uma rota e outra.
- **Rolagem suave** — o scroll ganha inercia, deixando de ser instantaneo.

### Resposta e interacao — reagir ao usuario

- **Efeito de hover** — mudanca visual quando o ponteiro passa por cima.
- **Resposta ao toque (press feedback)** — a reducao sutil de escala ao ser pressionado, que faz o elemento parecer fisico.
- **Segurar para confirmar** — um progresso que preenche enquanto o usuario mantem pressionado.
- **Arrasto** — mover um elemento agarrando-o, quase sempre com inercia ao soltar.
- **Arrastar para reordenar** — rearranjar itens de uma lista, com os demais abrindo espaco.
- **Deslizar para dispensar** — arrastar para fora da tela para fechar.
- **Efeito elastico de borda (rubber-banding)** — resistencia progressiva e retorno ao arrastar alem de um limite.
- **Tremor** — um solavanco lateral rapido, sinalizando erro ou entrada recusada.
- **Ondulacao (ripple)** — um circulo que se expande a partir do ponto tocado, confirmando o toque.

### Aceleracao — como a velocidade muda ao longo da animacao

- **Curva de aceleracao (easing)** — o perfil de variacao de velocidade.
- **Desaceleracao (ease-out)** — comeca rapido e desacelera. O default de quase toda interface e de tudo que responde ao usuario.
- **Aceleracao (ease-in)** — comeca lento e acelera. **Evitada em interface** — ela atrasa exatamente o instante em que o usuario esta olhando.
- **Aceleracao e desaceleracao (ease-in-out)** — lento, rapido, lento. Serve o elemento que ja esta na tela e se move de A para B.
- **Linear** — velocidade constante. Reservada a movimento continuo (marquee, barra de progresso).
- **Curva personalizada** — um perfil definido sob medida, quando os padroes nao tem a intencao certa.
- **Aceleracao assimetrica** — a subida e a descida com perfis diferentes; sente-se mais viva que a simetrica.

### Molas — movimento por fisica em vez de duracao fixa

- **Mola (spring)** — o movimento e governado por fisica (tensao, massa, amortecimento) em vez de por uma duracao declarada.
- **Rigidez** — o quanto a mola puxa em direcao ao alvo. Maior = mais seca.
- **Amortecimento** — a rapidez com que ela assenta. Menor = mais quique.
- **Massa** — o peso aparente do elemento. Mais massa = mais lento e mais pesado.
- **Quique (bounce)** — a ultrapassagem antes de assentar.
- **Duracao percebida** — quando a mola **parece** terminada, ainda que siga micro-assentando.
- **Inercia (momentum)** — o movimento que carrega velocidade adiante, sobretudo apos um arrasto.
- **Velocidade** — quao rapido e em que direcao o elemento se move; uma mola a **carrega** para a proxima animacao quando interrompida.
- **Animacao interrompivel** — pode ser redirecionada em pleno voo, em vez de precisar terminar primeiro.

### Movimento ambiente — animacoes que rodam sozinhas

- **Marquee** — conteudo que rola continuamente em laco.
- **Laco (loop)** — a animacao repete, um numero de vezes ou indefinidamente.
- **Alternancia (yoyo)** — o laco vai e volta, em vez de saltar de volta ao inicio.
- **Orbita** — um elemento circula outro continuamente.
- **Pulso** — uma variacao suave e repetida de escala ou opacidade, para chamar atencao.
- **Flutuacao** — deriva continua e leve, que faz um elemento parado parecer vivo.
- **Animacao ociosa** — movimento sutil enquanto o elemento espera interacao.

### Acabamento — os detalhes que separam bom de otimo

- **Desfoque (blur)** — usado para suavizar ou para mascarar a imperfeicao de uma transicao.
- **Recorte (clip-path)** — limitar o elemento a uma forma; a base de revelacoes, mascaras e comparadores.
- **Mascara** — como o recorte, porem com bordas suaves e degradaveis.
- **Comparador antes/depois** — um divisor arrastavel que revela uma imagem sobre a outra.
- **Desenho de traco** — um caminho vetorial que se desenha, como uma caneta invisivel percorrendo-o.
- **Morph de texto** — o texto anima caractere a caractere ao mudar, chamando atencao para o novo valor.
- **Esqueleto (skeleton)** — um marcador de posicao com brilho em movimento, exibido enquanto o conteudo carrega.
- **Contador rolante** — digitos que rolam ate o valor final.
- **Numerais tabulares** — digitos de largura fixa, para que os numeros nao dancem enquanto mudam. **Essencial** em contadores, cronometros e valores que atualizam.
- **Maquina de escrever** — o texto aparece caractere a caractere.

### Desempenho — o que mantem o movimento fluido

- **Taxa de quadros** — quantos quadros por segundo; a base e sessenta, e telas modernas dobram isso.
- **Engasgo (jank)** — a trepidacao visivel quando quadros sao perdidos.
- **Quadro perdido** — o quadro que o navegador nao desenhou a tempo.
- **Composicao (compositing)** — deixar o processador grafico mover ou esmaecer o elemento em camada propria, sem refazer layout nem pintura.
- **Aviso de mudanca iminente** — a dica que promove o elemento a camada propria antes de ele animar.
- **Recalculo de layout em cadeia** — animar propriedades que forcam o navegador a recalcular a geometria a cada quadro, causando engasgo.

---

## 3. A gramatica de decisao — as seis perguntas, nesta ordem

O vocabulario nomeia; esta secao **decide**. As perguntas sao sequenciais e as duas primeiras sao portoes: nao se escolhe curva antes de saber se aquilo anima.

### 3.1 Isto deve animar?

A pergunta e de **frequencia de uso**, e ela produz zero linha de motion com frequencia — o que e um acerto, nao uma esquiva.

| Frequencia | Decisao |
|---|---|
| Centenas de vezes por dia (atalho de teclado, abrir a paleta de comandos) | **Nao anima. Nunca.** |
| Dezenas de vezes por dia (hover, navegar lista) | quase imperceptivel, ou nada |
| Ocasional (modal, gaveta, aviso temporario) | animacao padrao |
| Raro ou de primeira vez (onboarding, sucesso, celebracao) | e aqui que mora o orcamento de encanto |

**Acao iniciada por teclado e desqualificador, nao ponderacao.** Ela sera repetida centenas de vezes ao dia, e a animacao a faz parecer lenta e desconectada do comando.

### 3.2 Qual e o proposito?

Nomeie um destes **antes** de continuar. Nao consegue nomear? Nao construa.

- **Resposta** — confirmar que a interface ouviu o usuario.
- **Consistencia espacial** — mostrar de onde algo veio ou para onde foi.
- **Indicacao de estado** — tornar legivel uma mudanca de estado.
- **Evitar salto brusco** — ligar conteudo que de outro modo teleportaria.
- **Explicacao** — demonstrar como algo funciona (so em marketing e onboarding).
- **Encanto** — permitido **apenas** no patamar raro/primeira-vez.

E uma checagem de **funcao**: dado que o usuario esta lendo ou operando nao se move por estilo. Um efeito decorativo que segue o ponteiro pertence a uma pagina de marketing, nunca a um grafico num painel financeiro.

### 3.3 Que classe de aceleracao?

| Situacao | Classe |
|---|---|
| Entrando ou saindo | desaceleracao |
| Movendo ou transformando na tela | aceleracao e desaceleracao |
| Hover ou mudanca de cor | aceleracao suave padrao |
| Movimento continuo (marquee, progresso) | linear |
| Default | desaceleracao |

**Nunca aceleracao pura em interface.** Ela retarda o inicio — exatamente o instante que o usuario mais observa —, e o mesmo tempo total **parece** mais longo.

### 3.4 Duracao ou mola?

**Duracao** quando o movimento e previsivel e nao interrompivel. A regra de ordem de grandeza: resposta ao toque e o mais curto; dica e balao vem em seguida; menus e listas suspensas depois; modais e gavetas sao os mais longos da interface. **Interface fica abaixo de um terco de segundo** — o mais curto parece mais responsivo, e a diferenca e percebida.

**Mola** quando ha arrasto com inercia, quando o elemento deve parecer vivo, quando o gesto pode ser interrompido ou revertido, ou quando o efeito e decorativo e segue o ponteiro. A mola nao tem duracao fixa: o assentamento **emerge** dos parametros.

**O quique tem uma regra so:** ele e legitimo quando **o gesto carregou inercia** — um arremesso, um arrasto solto. Ultrapassagem num menu que so esmaeceu parece errada; num cartao que foi arremessado, parece certa.

### 3.5 Como interrompe, e como sai?

- **Transicoes, nao sequencias fixas, para o que dispara rapido.** Um aviso temporario, um alternador, qualquer coisa que o usuario possa acionar duas vezes num segundo: a transicao **re-mira a partir do valor atual**; a sequencia fixa reinicia do zero.
- **Molas para gesto**, porque elas carregam a velocidade atraves da interrupcao.
- **Sempre animar a partir do valor que esta na TELA**, nunca do valor logico. Comecar do alvo produz um salto visivel na interrupcao.
- **Sai pelo mesmo caminho por onde entrou.** O que entrou pela direita sai pela direita. E a simetria que torna o deslizar-para-dispensar obvio.
- **Tempo assimetrico onde o usuario decide.** Lento na fase deliberada (segurar para confirmar), rapido na resposta do sistema (soltar).

### 3.6 Como degrada?

Ships **junto** com a animacao, nunca depois.

- **Movimento reduzido** significa **mais gentil, nao ausente**: trocar deslocamentos e molas por transicoes curtas de opacidade; remover ultrapassagem; manter as mudancas que ajudam a compreender.
- **Transparencia reduzida:** superficies translucidas ficam mais solidas; o desfoque cai.
- **Contraste aumentado:** fundos quase solidos com borda definida.
- **Toque:** hover nao existe. Efeito de hover sem protecao dispara falso no primeiro toque.

E evitar, em qualquer modo: fundo inteiro em movimento, oscilacoes lentas de ciclo longo, e saltos bruscos de brilho.

---

## 4. Erros que este documento existe para nomear

| Erro | Por que |
|---|---|
| **A animacao sem proposito nomeado** | se ninguem consegue dizer por que aquilo anima, e decoracao — e decoracao em elemento frequente vira irritacao |
| **A aceleracao pura na entrada** | atrasa o instante mais observado; o mesmo tempo parece mais longo |
| **A sequencia fixa no elemento rapido** | reinicia do zero na interrupcao, em vez de re-mirar |
| **A entrada a partir do nada** | nada no mundo fisico aparece do zero absoluto; comece de quase-cheio |
| **A origem no centro** | o menu que parece aparecer do nada em vez de sair do botao |
| **A saida por outro caminho** | entra pela direita e sai por baixo; desorienta e quebra o gesto de dispensar |
| **O movimento reduzido esquecido** | a degradacao tratada como tarefa posterior, que e como ela deixa de existir |
| **O hover sem protecao** | toque dispara hover; o elemento fica preso no estado |
| **Tudo entrando de uma vez** | sem cascata, a chegada de uma lista le como estalo |
| **O numero que danca** | contador sem largura fixa de digito; o valor pula a cada atualizacao |

---

## 5. Fronteiras

- **Os valores concretos vivem em `skills/animation-implementation-protocol/SKILL.md`** — curvas, milissegundos, configuracoes de mola, e a tabela do que nunca se envia. Aquele e o lado stack-aware, e ele pode nomear classe de biblioteca.
- **Os arquetipos de motion vivem em `motion-archetypes/`** — este arquivo da o vocabulario e a decisao; aquela familia da as **gramaticas expressivas** (o spine de rolagem, a cena pinada, o objeto tridimensional).
- **A intencao de motion da marca vive na direcao institucional** (`ART_DIRECTION_CANON` §4.7); a de experiencia, na `_motion-language.md` da art-direction. Mesma marca, ritmos distintos.
