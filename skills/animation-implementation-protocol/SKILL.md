---
name: animation-implementation-protocol
description: Protocolo tecnico canonico de implementacao de motion de front-end — a ponte entre a direcao de arte narrativa (cega a stack) e o codigo real. Diferente dos catalogos do DESIGN_PORTAL (capability-level, sem lib), este protocolo PERMITE nomes de classe de biblioteca e resolve literais de API em runtime via MCP de docs. Consumido por impl-frontend e impl-executor quando a task carrega motion. Cobre smooth-scroll, timelines dirigidas por scroll, text-splitting, pinned/scrub, marquee/carousel, easing, budgets de performance, prefers-reduced-motion e fallbacks mobile.
non_user_invocable: true
protocol_skill_role: internal_canonical_reference
---

# Animation Implementation Protocol — Da Narrativa ao Codigo

## Proposito e fronteira

Este e o unico lugar do grupo de Design onde o motion vira tecnica concreta. Os catalogos do `_core/DESIGN_PORTAL/` descrevem motion em nivel de CAPACIDADE (cegos a stack, sem lib); a art-direction canonizada narra a intencao ("reveal com easing seca por linha, com stagger curto"). Este protocolo e consumido em IMPLEMENTACAO para traduzir essa intencao em codigo, e AQUI classes de biblioteca sao permitidas.

Este protocolo e **agnostico de literais de API**: ele nomeia as CLASSES de ferramenta (smooth-scroll engine, scroll-timeline library, text-splitting utility) e a doutrina de bom uso, mas os literais concretos e atuais da API sao resolvidos em runtime pelo agente consumidor via MCP de docs (Context7, fallback web). Isso mantem o protocolo duravel quando as APIs evoluem.

Consumido por `impl-frontend` (enriquecimento de contexto) e `impl-executor` (escrita de codigo) quando a task toca uma pagina com motion canonizado em `core/art-direction/` OU quando `task.frontend_task_details.motion_class` in `[narrative, immersive]` (v1.51.0+).

---

## Resolucao de stack — ADR congelado primeiro (v1.51.0+)

A escolha da CLASSE de ferramenta (smooth-scroll engine sim/nao, motor de scroll-timeline vs nativo) nao e mais improvisada na implementacao: ela e um eixo de decisao da Lente 7 (`Smooth-scroll engine`, `Animation library` — v1.51.0+/v1.13.0+) congelado como ADR no **Stack Gate** (Fase 2 da Lente 7). A ordem canonica de resolucao:

1. **Ler o ADR de Stack Gate primeiro.** A task carrega `frontend_task_details.stack_adr_ref` — o ADR que nomeia a biblioteca congelada (ex.: o motor de smooth-scroll escolhido, o animador). Esse ADR e a fonte da verdade da CLASSE e da lib.
2. **Context7 resolve os literais DA lib congelada.** Uma vez conhecida a lib pelo ADR, o agente consulta a documentacao mais atual via Context7 (fallback web) para a API vigente — mantendo o codigo alinhado a versao real sem hardcodar literais neste protocolo.
3. **Fallback documentado.** Se nenhum ADR congelou a escolha (fatia frontend que correu sem Stack Gate materializado, ou motion nao previsto), o agente escolhe a classe/lib com base na doutrina abaixo e **registra a escolha como candidata a ADR-local** — nunca uma escolha silenciosa. A escolha ad-hoc e a excecao auditavel, nao o caminho padrao.

---

## O contrato de fidelidade

A regra que governa a implementacao de motion: **a art-direction canonizada e contrato, nao inspiracao.** Cada secao da art-direction termina com um "resultado inegociavel" — o implementador persegue exatamente esse resultado. Simplificar um reveal, uma pinned scene ou um shader descrito sem um ADR local que justifique e uma quebra de fidelidade (finding `art_direction_fidelity_gap` do impl-reviewer). Quando a fidelidade e tecnicamente inviavel no orcamento do projeto, isso vira um ADR local explicito, nao uma simplificacao silenciosa.

---

## Classes de ferramenta e doutrina de uso

**Smooth-scroll engine.** A rolagem interpolada que sustenta o `smooth-scroll-spine`. Doutrina: um unico motor governa a pagina inteira (o relogio-mestre); tudo que faz parallax le a posicao dele; a curva de amortecimento realiza a easing personality da art-direction. Resolver a lib atual e sua API via MCP de docs.

**Scroll-driven timeline.** A timeline cujo progresso e a posicao de scroll (scrubbing), base das `pinned-scrubbed-scenes`. Doutrina: preferir mecanismos nativos de scroll-timeline quando disponiveis e suficientes; recorrer a biblioteca quando a coreografia exige controle fino. O pin e a timeline sao um par — pinar sem timeline e so travar a pagina.

**Text-splitting utility.** A quebra de texto em chars/palavras/linhas para os `split-text-reveals`. Doutrina: preservar a acessibilidade — o texto dividido continua legivel por leitores de tela (o split e visual, nao semantico); reprocessar no resize; nunca dividir blocos longos de corpo.

**Easing systems.** As curvas que realizam a easing personality. Doutrina: a curva e a personalidade — uma marca de precisao usa curvas secas/expo; uma calma usa curvas longas; scrubbing usa curva linear. Centralizar as curvas como tokens de motion, nunca espalhar valores magicos.

**Marquee e carousel.** As bandas e trilhos horizontais. Doutrina: marquee infinito precisa de loop sem salto perceptivel; carousel precisa de sinalizacao clara de que ha mais conteudo lateral (o gesto nao-sinalizado esconde informacao); ambos pausam em hover/focus quando carregam conteudo legivel.

---

## Budgets de performance (invariantes)

- **Compositor-only:** animar preferencialmente as propriedades que nao disparam layout/paint (transformacao e opacidade). Animar propriedades que forcam reflow em loop de scroll e o caminho mais rapido para o engasgo.
- **Trabalho por frame:** o custo continuo (smooth-scroll + parallax + shaders + timelines) precisa caber no orcamento do frame no dispositivo-alvo mais modesto do publico. Medir, nao presumir.
- **Lazy e sob demanda:** motion de secoes fora do viewport nao roda; timelines instanciam quando a secao se aproxima.
- **Degradacao por capacidade:** em hardware fraco detectado, reduzir ou desligar os efeitos mais caros antes que engasguem.
- **Web Vitals como metrica dos budgets (v1.47.0+):** o orcamento de frame se traduz nas Core Web Vitals que o `impl-reviewer` verifica (`frontend_nfr_fidelity_gap`, §3.9) quando a art-direction/modelagem declara budget — **INP** (motion e handlers nao bloqueiam a thread de interacao), **CLS** (reveal/pin/scrub nao empurram layout — reservar espaco, animar transform/opacity, nunca dimensoes), **LCP** (o hero/imagem critica nao espera timeline para pintar — motion decora, nao gateia o first paint). O budget de motion e sub-orcamento do budget de performance da pagina; medir com os thresholds de Web Vitals do publico-alvo.

**Expression level como shaping de budget (v1.49.0+).** Em paginas de marketing, o `expression_level` do header do page doc (`restrained | balanced | authorial`, DESIGN_TAXONOMY secao 5d) calibra o orcamento antes de qualquer medicao — ele diz quanto motion aquela pagina tem direito a gastar. **`restrained`** implica sem smooth-scroll engine e sem pinned scene (salvo ADR local que justifique): o custo continuo tende a zero, e o que roda sao reveals e micro-interacoes. **`balanced`** admite UM momento-assinatura por pagina dentro do budget — o gasto concentra num ponto, nao se dilui em coreografia continua. **`authorial`** libera o repertorio pleno (smooth-scroll, scrubbing, pinned scenes, shader) — mas ainda **dentro dos Web Vitals**: o dial autoriza o repertorio, nunca dispensa o orcamento de frame nem os thresholds de INP/CLS/LCP. Divergir do dial sem ADR local — para cima (pinned scene numa pagina `restrained`) ou para baixo (home `authorial` entregue so com fades) — e `art_direction_fidelity_gap`. Em telas de interface o dial nao se aplica: quem calibra a dose e o `brand_presence`.

---

## prefers-reduced-motion (obrigatorio, nao opcional)

Toda implementacao de motion respeita `prefers-reduced-motion`. A INTENCAO de degradacao ja nasce na art-direction (o que vira estatico, o que permanece); este protocolo a executa:

- Reveals viram aparicao imediata (sem translate/blur/wipe).
- Smooth-scroll desliga (volta a rolagem nativa).
- Pinned/scrubbed scenes viram conteudo estatico empilhado, com todos os beats visiveis sem scrubbing.
- Marquees param ou reduzem drasticamente.
- O conteudo permanece INTEGRALMENTE acessivel — o que se perde e so a coreografia, que era sempre luxo e nunca estrutura.

A ausencia de um caminho de reduced-motion e finding bloqueante.

---

## Fallbacks mobile (a camada L4 da art-direction)

A passada mobile da art-direction (L4) diz o que colapsa/reordena/substitui. Este protocolo a executa: pinned scenes que viram stacks estaticos no toque, sliders que ganham gesto de arrasto nativo, transicoes encurtadas, e a regra de nunca sobrepor uma segunda inercia ao momentum fisico do dispositivo. Os deltas de token mobile da art-direction sao aplicados.

---

## SSR, hidratacao e ordem de execucao

- Motion que depende de medicao de layout roda apos a hidratacao/montagem, nunca no servidor.
- Evitar flash de conteudo nao-animado ou salto de layout na hidratacao (reservar espaco, esconder ate pronto com fallback acessivel).
- Instanciar os motores (smooth-scroll, timelines) uma vez e limpar na desmontagem — vazamento de listener de scroll e bug comum.

---

## Os valores concretos (v1.148.0+) — o lado stack-aware do vocabulario

O `_core/DESIGN_PORTAL/core/MOTION_VOCABULARY.md` da o **vocabulario** e a **gramatica de decisao**, em nivel de capacidade e sem lib. **Este bloco e o outro lado**: os valores que o executor precisa e que o portal, por desenho, nao pode carregar.

### Curvas — as embutidas sao fracas demais

As curvas padrao da plataforma nao tem a intencao que uma animacao deliberada pede. Use estas como base de sistema:

```css
--ease-out:    cubic-bezier(0.23, 1, 0.32, 1);      /* desaceleracao forte — entrada, saida, UI em geral */
--ease-in-out: cubic-bezier(0.77, 0, 0.175, 1);     /* movimento na tela, de A para B */
--ease-drawer: cubic-bezier(0.32, 0.72, 0, 1);      /* gaveta/painel — o perfil de sistema movel */
```

**Nunca `ease-in` em interface.** Ela retarda o inicio — exatamente o instante mais observado —, e o mesmo tempo total **parece** mais longo. Precisa de uma curva que nao esta aqui? Tire de um catalogo de curvas; nao invente a mao.

### Duracoes

| Elemento | Faixa |
|---|---|
| Resposta de pressao | 100-160 ms |
| Dica, balao pequeno | 125-200 ms |
| Lista suspensa, seletor | 150-250 ms |
| Modal, gaveta | 200-500 ms |
| Marketing / explicativo | pode ser mais longa |

**Interface fica abaixo de 300 ms.** Uma lista suspensa de 180 ms **parece** mais responsiva que a mesma a 400 ms — e a percepcao de velocidade importa tanto quanto a velocidade.

### Molas

Duas gramaticas, e a primeira e mais facil de raciocinar:

```js
{ type: "spring", duration: 0.5, bounce: 0.2 }              // quique + duracao percebida
{ type: "spring", mass: 1, stiffness: 100, damping: 10 }    // fisica tradicional, mais controle
```

Valores de referencia por interacao: **reposicionamento** pede amortecimento critico e resposta rapida (sem ultrapassagem); **rotacao** e **gaveta** admitem leve quique. Mantenha o quique entre 0,1 e 0,3 — e **so quando o gesto carregou inercia**.

### Entrega de velocidade e projecao de inercia

Ao fim de um arrasto, a animacao continua **na velocidade exata do dedo** — e o que elimina a emenda visivel entre arrastar e animar. Algumas APIs querem velocidade **relativa**, normalizada pela distancia restante:

```
velocidadeRelativa = velocidadeDoGesto / (alvo − atual)
```

E o ponto de repouso de um arremesso **se projeta**, em vez de saltar para o limite mais proximo do ponto de soltura:

```js
// taxa de desaceleracao ~0.998 para inercia de rolagem; 0.99 para mais seco
function projetar(velocidadeInicial /* px/s */, taxa = 0.998) {
  return (velocidadeInicial / 1000) * taxa / (1 - taxa);
}
const repouso = posicaoAtual + projetar(velocidadeNaSoltura);
```

A forma de **decaimento exponencial** acima e a que produz a sensacao correta; a formula de fisica de livro-texto nao.

### Interrupcao

- **Transicoes, nao sequencias de quadros-chave, para o que dispara rapido.** A transicao re-mira a partir do valor atual; a sequencia reinicia do zero.
- **Anime sempre a partir do valor que esta na TELA**, nunca do valor logico — comecar do alvo produz salto visivel.
- **Na reversao, misture a velocidade em vez de corta-la.** Substituir uma animacao por outra no instante da reversao cria descontinuidade — uma parede.
- **Decomponha movimento bidimensional em duas molas independentes.** Uma mola unica sobre a distancia dessincroniza quando os eixos tem velocidades diferentes.

### Desempenho

- **Anime apenas transformacao e opacidade.** Elas pulam layout e pintura. Largura, altura, margem e posicionamento disparam os tres.
- **Recorte (`clip-path`) e a quarta sancionada**; altura e tolerada apenas em sanfona, onde nao ha equivalente em transformacao.
- **Nao dirija a transformacao de um filho por variavel herdada do pai** — recalcula estilo de todos os filhos. Aplique no proprio elemento.
- **Atalhos de eixo de bibliotecas de movimento nao sao acelerados por hardware** em varias delas; a string de transformacao completa e.
- **Animacao declarativa da plataforma vence sob carga**, porque roda fora da thread principal — use-a para movimento predeterminado, e a programatica para o dinamico e interrompivel.

### Protecoes que enviam junto

```css
@media (prefers-reduced-motion: reduce) { /* opacidade curta; sem deslocamento */ }
@media (hover: hover) and (pointer: fine) { /* so aqui o hover e real */ }
```

### O que nunca enviar

| Nunca | Em vez disso |
|---|---|
| transicao em `all` | nomear as propriedades exatas |
| entrada a partir de escala zero | quase-cheio + opacidade |
| `ease-in` em elemento de interface | desaceleracao ou curva forte |
| animacao em atalho de teclado ou acao de centenas de vezes ao dia | nenhuma |
| duracao de interface acima de 300 ms sem razao | 150-250 ms |
| origem no centro em sobreposicao ancorada | origem no gatilho (modal e excecao) |
| quadros-chave em elemento disparado rapidamente | transicoes |
| animar largura/altura/margem/posicionamento | transformacao e opacidade |
| hover sem protecao de ponteiro | a consulta de midia acima |
| ausencia de movimento reduzido | variante mais gentil, nunca zero |
| tudo entrando de uma vez | cascata de 30-80 ms |
| digito de largura variavel em valor que muda | numerais tabulares |

## Anti-padroes

- **A simplificacao silenciosa:** entregar menos que o resultado inegociavel sem ADR.
- **O reflow no scroll:** animar propriedades que forcam layout em loop de rolagem.
- **O reduced-motion esquecido:** motion sem caminho de degradacao.
- **A segunda inercia no toque:** smooth-scroll sobreposto ao momentum nativo do dispositivo.
- **O literal de API hardcoded:** fixar sintaxe de lib no protocolo em vez de resolver em runtime.

---

## Entrega

Este protocolo nao materializa artefato — e consumido como contexto por `impl-frontend`/`impl-executor`. O codigo de motion vive em `{slug}-app/`. A conformidade com a fidelidade e verificada por `impl-reviewer` (finding `art_direction_fidelity_gap`).
