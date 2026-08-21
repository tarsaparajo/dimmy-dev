---
name: ui-libraries-method
description: Metodologia canonica da descoberta de bibliotecas de interacao — a destilacao das necessidades (intents de wireframe x entrelinhas do briefing, sobre o inventario do experience-stack-protocol), a investigacao com pesquisa web real e disciplina de fonte datada, e a shortlist por recurso com maturidade, acessibilidade, peso e trade-off. Consumida internamente pelo agente ui-librarian. Preserva a doutrina anti-bloat (built-in primeiro), a natureza non_binding_upstream (o ADR e do Stack Gate) e a regra de que manutencao envelhece.
non_user_invocable: true
protocol_skill_role: internal_canonical_reference
---

# UI Libraries Method — A Descoberta de Bibliotecas de Interacao

## O que esta skill produz

O **dossie de bibliotecas de interacao** de um projeto, materializado em `core/ui-libraries/` — quais recursos de interacao o produto exige, quais bibliotecas os entregam, quao maduras elas sao hoje, e qual serve.

**Por que separar investigar de decidir.** O `experience-stack-protocol` (v1.52.0) ja define o inventario canonico de recursos e a doutrina anti-bloat, e o Stack Gate ja congela a escolha como ADR. O que faltava era a pesquisa: **o gate decidia com o repertorio que o agente tinha na cabeca**, no meio de uma sessao de decisao, sobre um mercado que muda mais rapido que qualquer treino. E o mesmo movimento que o `/stack-strategy` fez para a stack e o `/benchmark` para o mercado — o gate passa de *"pesquisa inline no meio da decisao"* para *"decide sobre dossie"*.

**`non_binding_upstream`, e isso e estrutural.** O artefato entrega evidencia; o **ADR continua sendo do Stack Gate**. Um dossie que congelasse a decisao roubaria do gate a autoridade que e dele — e o Stack Gate e o lugar onde o operador tem o contexto de custo, equipe e prazo que este dossie nao tem.

---

## Contrato de invocacao

O agente `ui-librarian` chega com: `core/wireframes/` (os `intencao-estrutural` declarados — o sinal mais direto), o briefing, `core/product-vision/` e `core/solution-design/` quando existem, e o inventario canonico do `experience-stack-protocol`.

**Roda ANTES do Stack Gate.** Depois dele, a decisao ja esta congelada e o dossie vira auditoria em vez de insumo.

---

## Fase R0 — Destilar as necessidades

Escreva `_recon.md`. Duas fontes, e a segunda e a que exige leitura:

**1. Derivacao mecanica.** Cada `intencao-estrutural` declarado nos wireframes mapeia 1:1 a um recurso do inventario canonico (`arrastar-soltar` -> arrastar-soltar; `grade-de-dados` -> grade densa; `canvas-de-nos` -> canvas de nos; e assim por diante). E derivacao, nao julgamento.

**2. Leitura das entrelinhas.** O recurso raramente e nomeado. O produto que fala em *"montar o fluxo visualmente"* pede canvas de nos; o que fala em *"tabela que o usuario configura"* pede grade densa, e se forem milhares de linhas, combinada com virtualizacao; o que e denso em acoes ganha com paleta de comandos mesmo sem pedido explicito.

**A regra que separa leitura de invencao:** potencializar o que o produto **pede**, nunca sobrepor recurso que ele nao precisa. Toda inferencia carrega o **trecho** que a originou. Inferencia sem trecho rastreavel e recurso inventado, e recurso inventado vira biblioteca instalada.

**Gate R0:** o operador aprova o universo (`universe_size` + `universe_source`). O agente **para**.

---

## Fase 2 — Investigar (um recurso por rodada)

### Built-in primeiro, sempre

O primeiro bloco de todo dossie responde: **o que o component library candidato ja entrega?** Bibliotecas de componentes maduras trazem avisos temporarios, tabelas simples, seletores de data. A biblioteca dedicada so entra quando o inventario declara uma **necessidade de experiencia** que o built-in nao cobre — e a necessidade e **citada**, nao presumida.

> *Uma grade densa com edicao em linha e virtualizacao e uma necessidade declarada. "Uma tabela" nao e.*

### As candidatas, com fonte datada

Duas a tres por recurso. **Toda afirmacao carrega `source_url` + `observed_at`**, e a razao e dura: **manutencao, peso e postura de acessibilidade envelhecem**. Uma biblioteca que era o padrao ha dois anos pode estar sem release ha um. Um dossie sem fonte nao e um dossie ruim — e um dossie que nao existe.

### Os cinco eixos de avaliacao

| Eixo | O que verificar | Por que |
|---|---|---|
| **Maturidade** | ultima release, cadencia, tamanho e atividade da comunidade, issues abertas vs fechadas | o objetivo e robustez de longo prazo, nao a biblioteca da moda |
| **Acessibilidade** | o que ela **declara** e o que ela **entrega** — navegacao por teclado, semantica, gestao de foco | e o eixo mais frequentemente prometido e menos frequentemente verificado; uma grade sem teclado exclui uma classe inteira de usuario |
| **Peso** | ordem de grandeza do impacto no pacote, e se ha carga sob demanda | peso importa mais em superficie de marketing que em painel logado — declare o contexto |
| **Aprisionamento** | quanto do codigo do produto assume a forma dela | uma biblioteca headless deixa sair; uma que dita a estrutura, nao |
| **Curva** | o que a equipe precisa aprender | o custo que nunca aparece na comparacao de recursos |

### A recomendacao

**Uma**, com o racional em uma frase. **Nunca um menu.** Quando duas empatam de verdade, declare o criterio de desempate que o operador precisa aplicar (custo, equipe, prazo) — e passe a decisao a ele nomeando o que falta saber.

### Combinacao intencional

Recursos se combinam quando a experiencia exige (grade densa + virtualizacao; canvas de nos + arrastar-soltar). A combinacao e **declarada com a razao**. Duas bibliotecas que fazem a mesma coisa e bloat, e bloat aqui custa peso, superficie de bug e uma segunda curva de aprendizado.

---

## Fase 3 — Consolidar (`_stack-signals.md`)

O formato e o que o `experience-stack-protocol` ja declara para o ADR — deliberadamente, para que o Stack Gate consuma sem traduzir:

```yaml
experience_stack_signals:              # SINAIS, nao decisao — o ADR e do Stack Gate
  - recurso: string                    # do inventario canonico
    intent_wireframe: string           # o intent que o originou (ou o trecho do briefing)
    candidatas:
      - fonte: string
        maturidade: string
        acessibilidade: string
        peso: string
        trade_off: string
        source_url: string
        observed_at: string
    recomendada: string                # UMA, ou "built-in do component library"
    justificativa: string              # a necessidade de experiencia declarada
    combinada_com: [string]
    criterio_de_desempate: string | null   # quando duas empatam: o que o OPERADOR precisa decidir
```

**O cabecalho declara `binding_status: non_binding_upstream`.** O Stack Gate le, decide e congela; divergir do dossie e legitimo — o gate tem contexto que ele nao tem. O que o gate **nao** pode e divergir sem racional.

---

## Verificacao

- **Toda necessidade tem trecho rastreavel** ao wireframe ou ao briefing.
- **Todo dossie responde "built-in cobre?"** antes de listar candidatas.
- **Toda afirmacao sobre biblioteca tem `source_url` + `observed_at`.**
- **Os cinco eixos preenchidos** por candidata; eixo nao verificavel declara a razao.
- **Uma recomendacao por recurso**, nunca um menu; empate declara o criterio de desempate.
- **Combinacao com razao.**
- **`binding_status: non_binding_upstream`** no cabecalho.
- **Nenhum recurso inventado** — sem trecho, sem linha.

---

## Anti-padroes

- **O recurso inventado.** Listar paleta de comandos porque o inventario tem paleta de comandos, num produto que nao e denso em acoes.
- **O dossie sem fonte.** Afirmar maturidade de memoria. Manutencao envelhece, e a memoria do agente e mais velha que o repositorio.
- **O menu de opcoes.** Tres candidatas e nenhuma recomendacao — devolve ao operador exatamente o trabalho que o dossie existia para fazer.
- **A acessibilidade presumida.** Aceitar a declaracao da biblioteca sem verificar o que ela entrega.
- **O built-in pulado.** Ir direto a biblioteca dedicada sem responder o que o component library ja faz.
- **A decisao congelada aqui.** Escrever o dossie como se fosse ADR. O gate decide.
- **Duas libs para o mesmo recurso.** Bloat com peso, superficie de bug e curva dobrada.

---

## Entrega

Os artefatos ficam em `core/ui-libraries/` conforme `schemas/core/ui-libraries-artifact-schema.md`: `_recon.md` (estavel), `{feature}/00-dossier.md` (rodada datada), `_stack-signals.md` (consolidacao nao-vinculante). Ao fim, o agente atualiza o `README.md` do tema, roda `/brain-map rebuild` e SUGERE `/canonize core/ui-libraries/`. O relatorio destaca os recursos investigados, as recomendacoes com racional, e os empates que precisam de decisao do operador.
