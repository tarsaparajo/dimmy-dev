---
portal_version: "1.0.0"
family: core
---

# INTERFACE_CRAFT_CANON — a baseline de acabamento de interface (v1.148.0+)

**Tipo:** doutrina canonica do `_core/DESIGN_PORTAL/`.
**Consumidores:** `art-director` (a camada L0-bis, `_craft-standards.md`), `interaction-designer`, `impl-frontend` e `impl-executor` (via os protocolos de implementacao), `/storybook`, `impl-reviewer` (`frontend_nfr_fidelity_gap`).
**Fronteira:** capability-level. Nenhuma lib, nenhum valor numerico. Os literais vivem em `skills/animation-implementation-protocol/SKILL.md` e nos demais protocolos de implementacao.

---

## 1. A tese

Existe uma classe de decisao de interface que **nenhum requisito pede** e que **todo usuario percebe** — nao conscientemente, mas no acumulado. O botao que nao responde ao ser pressionado. O menu que aparece do nada em vez de sair do botao. O foco que some porque alguem achou o contorno feio. O numero que dança enquanto atualiza. Nenhuma dessas coisas aparece num backlog, e todas juntas sao a diferenca entre um produto que parece cuidado e um que parece montado.

> **A propriedade que torna isso uma doutrina e nao uma lista de gostos:** cada item aqui e uma decisao que **so tem custo se for esquecida**. Nenhuma delas exige tempo significativo quando e feita junto; todas exigem retrabalho quando sao feitas depois — e a maioria nunca e feita depois, porque nao ha quem as reclame.

Este documento existe para que essas decisoes tenham **um lugar declarado** antes de a implementacao comecar. Ele nao substitui a direcao de experiencia: a direcao diz **como este produto se ve e se comporta**; esta baseline diz **o que vale para qualquer produto bem-feito**, e a direcao a especializa.

---

## 2. Resposta — a interface confirma que ouviu

**Todo elemento pressionavel responde no instante da pressao, nao na soltura.** Esperar a soltura para dar sinal faz a interface parecer morta, e o intervalo — mesmo curto — e percebido como lentidao do sistema.

**A resposta e continua durante a interacao, nao apenas no fim.** Num arrasto, num controle deslizante, numa gaveta puxada: a interface acompanha o dedo o percurso inteiro. Animar so quando o gesto termina transforma manipulacao direta em comando remoto.

**Latencia artificial e regressao.** Todo atraso no caminho de entrada — anti-repique, temporizador, espera de transicao — que nao esteja resolvendo um problema real e uma decisao de tornar o produto mais lento.

---

## 3. Manipulacao direta — o objeto acompanha o dedo

Quando o usuario arrasta algo, o objeto fica **colado** ao ponteiro e **respeita o ponto onde foi agarrado**. Saltar para o centro no instante do agarre quebra a ilusao imediatamente, e e o erro mais comum de arrasto.

O rastreio continua mesmo quando o ponteiro sai dos limites do elemento — soltar o rastreio na borda faz o objeto travar no meio do gesto.

**Nas bordas, resistir progressivamente em vez de parar seco.** Parada dura le como travamento; resistencia crescente le como *"responde, mas nao ha mais nada aqui"*.

---

## 4. Origem — as coisas vem de algum lugar

**Sobreposicoes ancoradas crescem a partir do gatilho.** Menu, balao, dica, lista suspensa: a origem da transformacao e o elemento que os abriu, e nao o proprio centro. E a diferenca entre uma superficie que **sai do botao** e uma que **aparece do nada**.

**Modais sao a excecao declarada** — eles nao pertencem a um gatilho especifico; aparecem centrados, e centrados devem crescer.

**Nada entra do zero absoluto.** Nenhum objeto no mundo fisico surge de tamanho nulo. A entrada comeca de quase-cheio com transparencia, o que basta para a chegada parecer natural.

---

## 5. Estados — cidadaos de primeira classe

Toda regiao que carrega dado tem **seis estados**, e os cinco que nao sao o feliz costumam ser tratados como afterthought:

| Estado | O que a interface precisa entregar |
|---|---|
| **Vazio** | o que fazer agora — nunca apenas "sem resultados" |
| **Carregando** | forma antecipada do conteudo, nao um girador generico sobre o vazio |
| **Parcial** | o que ja chegou, com o que falta declarado |
| **Erro** | o que aconteceu, em linguagem de usuario, e o proximo passo |
| **Sucesso** | confirmacao proporcional ao peso da acao |
| **Offline** | o que ainda funciona, e o que sera sincronizado |

> **A classe de defeito que este bloco fecha, medida em campo:** a tela de login que responde *"confira sua caixa de entrada"* mesmo quando o navegador nao conseguiu resolver o endereco do servidor. Ela engole o erro de rede, engole o servidor inalcancavel, engole o limite de requisicoes — e custa horas de diagnostico em hipoteses erradas, **porque a interface se recusa a dizer o que sabe**.

**O erro nunca culpa o usuario e nunca expoe a mensagem tecnica crua.** O texto de cada estado pertence ao corpus de conteudo, na voz da marca; a **intencao** de cada estado pertence a direcao; a implementacao entrega os dois.

---

## 6. Foco e alcance — a interface que funciona sem ponteiro

**O indicador de foco e especificado, nunca removido.** Remove-lo "por estetica" e a decisao mais frequentemente tomada e menos frequentemente justificavel de todo o front-end: ela quebra a operacao por teclado inteira para resolver um incomodo visual que se resolve **desenhando** um indicador melhor.

**A ordem de leitura e de foco e declarada** e corresponde a ordem visual. Quando as duas divergem, a estrutura esta errada — nao o leitor.

**Alvos de toque tem folga de alcance** alem da area visivel, e permitem cancelar arrastando para fora e voltando.

**Contraste e decisao de direcao, nao remediacao.** Quando um par de cores reprova, **muda-se o token** — nunca se afrouxa o criterio.

---

## 7. Alinhamento e ritmo — o que o olho percebe sem saber

**Alinhamento optico vence alinhamento geometrico.** Formas de pesos visuais diferentes alinhadas pela caixa parecem desalinhadas; o ajuste e para o que o olho ve, nao para o que a medida diz.

**Proximidade implica relacao.** A distancia entre elementos **e** informacao: dois blocos proximos sao lidos como um. Espacamento uniforme em toda parte destroi o agrupamento.

**O espacamento vem de um sistema**, e toda excecao carrega razao. Valor avulso nao se estende ao caso que ninguem previu.

---

## 8. Cascata e coordenacao

**Multiplos elementos que entram juntos entram em cascata**, com atraso curto entre eles — o suficiente para o olho perceber sequencia, nao o suficiente para parecer lento.

**A cascata e decorativa e nunca bloqueia interacao.** Um item ja visivel e um item ja clicavel.

**Tempo assimetrico onde o usuario delibera:** lento na fase de decisao, rapido na resposta do sistema. Segurar para confirmar e lento de proposito; a soltura e imediata.

---

## 9. Consistencia — o que parece igual se comporta igual

Dois elementos com a mesma aparencia **fazem a mesma coisa**, e vivem no mesmo lugar. Quebrar essa correspondencia e o que faz o usuario deixar de prever o proprio produto.

**Rotulos diretos e especificos vencem rotulos genericos seguros.** Nomear a navegacao pelo conteudo (*"Biblioteca"*, *"Progresso"*) e mais util que por um guarda-chuva vago (*"Inicio"*), porque especificidade cria previsibilidade.

**Se um controle precisa de rotulo para ser entendido, o mapeamento esta fraco.** Aproximar o controle do que ele afeta resolve mais que explicar.

---

## 10. Revisao — o que so se ve com distancia

**Ver em camera lenta.** Reproduzir a interacao devagar revela o que passa despercebido em velocidade normal: duas cores que se cruzam em vez de se transformarem, uma origem errada, propriedades fora de sincronia.

**Ver quadro a quadro** revela descompasso entre propriedades que animam juntas.

**Testar em aparelho real** para gesto. Emulacao nao reproduz inercia, precisao de toque nem latencia de tela.

**Rever no dia seguinte.** Imperfeicoes invisiveis durante a construcao ficam obvias com olhos frescos — e este item e o mais barato e o mais ignorado da lista.

---

## 11. Como esta baseline vira contrato

O `art-director` materializa `_craft-standards.md` na camada L0-bis, **especializando** esta baseline para o produto: o que este produto faz em cada item, e a razao quando diverge. O documento resultante e consumido por `impl-frontend`, pelo `/storybook` e pelo `impl-reviewer`.

**Divergir e legitimo; divergir em silencio nao e.** Um produto pode ter razao para nao dar resposta de pressao num contexto especifico — e essa razao fica escrita.
