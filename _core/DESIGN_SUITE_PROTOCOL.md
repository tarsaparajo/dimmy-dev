# Protocolo das Suítes de Design — três guarda-chuvas, três objetos (v1.150.0+)

**Tipo:** protocolo canônico do plugin.
**Consumidores:** `/design` (o meta-orquestrador), `/branding`, `/uiux`, `/content` (os três orquestradores de suíte), os agentes das três, `/status`, `/readiness`, e `self-improve` (ao inserir capacidade nova numa suíte).

---

## 1. O enunciado

> **Uma capacidade de design pertence à suíte cujo OBJETO ela governa — não à fase em que roda, nem ao arquivo que escreve.**

O plugin teve, até a v1.146.0, **um** guarda-chuva de design. Ele funcionava, e por isso o defeito demorou a aparecer: ele misturava três objetos que só parecem o mesmo porque compartilham a identidade da marca.

| Suíte | Objeto | Física | O que caracteriza |
|---|---|---|---|
| **`/branding`** | a marca **fora** do produto | o **quadro parado** | a peça não responde ao usuário; será vista de uma vez; a única dimensão é a composição |
| **`/uiux`** | a marca **dentro** do produto | a **superfície que responde** | tem estado, tem tempo, muda quando alguém toca nela |
| **`/content`** | tudo que é **escrito** | o **texto** | o valor do artefato é a palavra, lida por um humano |

**O teste que separa as três**, e ele resolve os casos de fronteira sem apelar a intuição:

1. *O usuário pode interagir com isto?* Sim → `/uiux`. Não → segue.
2. *O valor primário está no texto?* Sim → `/content`. Não → `/branding`.

O motion de um botão é `/uiux` (responde). A animação da assinatura numa abertura de vídeo é `/branding` (não responde). O texto de um estado vazio é `/content` (o valor é a palavra); a **intenção** daquele estado é `/uiux` (a direção decide o que ele comunica); e as duas coexistem sem duplicar, porque decidem coisas diferentes sobre a mesma tela.

---

## 2. Por que o objeto, e não a fase

A alternativa óbvia seria organizar por fase — o que roda antes do briefing, o que roda depois, o que roda na modelagem. Ela falha por uma razão medida: **as três suítes rodam na mesma fase**, e várias capacidades das três se entrelaçam no tempo (a voz da marca alimenta o inventário de interações, que alimenta o corpus de conteúdo, que volta para a direção de arte).

Organizar por **arquivo escrito** falha por outra: `core/brand/` recebe artefatos de duas suítes (a identidade e a direção institucional), e `core/art-direction/` recebe de uma só, mas é consumido pelas três.

**O objeto é o único eixo estável.** Ele não muda quando a pipeline muda, não depende de quem escreve primeiro, e responde sozinho a pergunta *"onde isto vai?"* para uma capacidade que ainda não existe.

---

## 3. Os três rosters são DENOMINADORES declarados

Cada suíte carrega, no seu `SKILL.md`, a lista das capacidades que a compõem. **Essa lista é o denominador** contra o qual o `status` reporta — e é por isso que ela vive no plugin, e não num `core/` materializado: *um denominador que cada projeto pudesse reescrever não é denominador*.

**Contrato de leitura, idêntico nas três:**

> *"N capacidades elegíveis, M materializadas, K `not_applicable` com razão registrada."*

`not_applicable` **exige razão** (`_core/APPLICABILITY_VOCABULARY.md`). *Uma capacidade pulada sem razão registrada é indistinguível de uma capacidade esquecida* — e a diferença entre as duas é exatamente o que o roster existe para tornar visível.

**Nunca reportar só o que existe.** Um `status` que lista os artefatos encontrados mede o próprio conjunto: ele dá 100% de cobertura em qualquer estado, e por isso não informa nada.

---

## 4. O DAG, e as dependências que são duras

A ordem entre capacidades é um **grafo**, não uma fila. A maioria das arestas é recomendação; **seis são duras**, e cada uma tem razão estrutural:

| Dependência dura | Razão |
|---|---|
| `/art-direction` exige `core/wireframes/` | sem esqueleto não há o que vestir |
| `/art-direction` exige `core/brand/03-brand-decisions.md` | sem matéria nomeada não há com o que vestir |
| `/brand-direction` exige **tipografia e paleta travadas** | sem matéria nomeada, o que se escreve não é direção — é descrição de sentimento, que já existe no universo |
| `/brand-composition` exige o **eixo 4** da direção | ele é a lista de casos a detalhar; um caso sem declaração é um documento que ninguém usa |
| `/brandbook render` exige **plano aprovado** + ativos `approved` | sem o gate, o livro é decidido lâmina a lâmina no meio da produção, e cada correção custa uma geração paga |
| `/content` (escrita) exige **inventário aprovado** | a lista é decisão de produto; escrever antes é inventar demanda |

**Três atravessam suítes**, e é isso que faz o meta-orquestrador necessário:

```
/brand-voice (branding) ──> /interaction-inventory (uiux)   [o texto rascunhado nasce na voz]
/brand-voice (branding) ──> /content (content)              [todo texto herda a voz]
/offer-design (branding) ─> /content emails/marketing       [a campanha materializa a oferta]
/interaction-inventory ───> /content                        [o texto de erro e estado já existe: consumir, não refazer]
```

**A ordem canônica entre suítes:** `/branding` → `/uiux` → `/content`. Não porque uma seja mais importante, mas porque a voz e as decisões nomeadas da marca são insumo das outras duas, e o texto se beneficia de saber onde vai aparecer.

---

## 5. O vocabulário de travamento (o que atravessa as três)

Estes termos são o vocabulário canônico com que as três suítes conversam. Eles **precedem** o desmembramento e não mudaram com ele — o desmembramento os herdou:

| Eixo | Valores | Onde é decidido | O que governa |
|---|---|---|---|
| **Espectro de expressividade** | `restrained ↔ maximal` | brand-brief (B0) | a posição-alvo da marca; constrange tudo downstream |
| **Tipo de superfície** | `marketing \| interface` | art-direction L0 (derivado do `page_kind`) | qual gramática a página casa |
| **Presença de marca** | `quiet \| subtle \| expressive` | art-direction L0, por tela de interface | quanto da marca transparece na interface |
| **Nível de expressão** | `restrained \| balanced \| authorial` | art-direction L0, por página de marketing | o orçamento expressivo do motion (L3) |
| **Classe do léxico** | `brandable_never_translate \| translate_canonical \| adapt_per_locale` | product-defense (G2) | como cada termo vive em cada locale |

**Os dois dials são projetados da substância e decididos em gate humano — nunca default silencioso.** É o `expression_level` que deixa a home ser cinematográfica enquanto as páginas legais permanecem sóbrias, no mesmo projeto e com a mesma marca. E é o `brand_presence` que faz um dashboard ter a marca presente sem gritar, em vez de ser genérico.

Definições completas: `_core/DESIGN_PORTAL/core/DESIGN_TAXONOMY.md` §2, §5b, §5c, §5d.

---

## 6. Onde cada decisão mora (a tabela que resolve duplicação)

Quando duas suítes parecem decidir a mesma coisa, elas decidem **aspectos diferentes**. Esta tabela é o desempate:

| Assunto | `/branding` decide | `/uiux` decide | `/content` decide |
|---|---|---|---|
| **Tipografia** | a família e a escala institucional | a escala em interface, tabulares, coluna estreita | — |
| **Cor** | a paleta e os papéis | o comportamento em tema, o contraste dos pares em uso | — |
| **Imagem** | a direção de imagem e os ativos institucionais | os slots de página e os ativos de superfície | — |
| **Motion** | a intenção do movimento da marca | a linguagem de motion do produto | — |
| **Estados** | — | a **intenção** de cada estado | o **texto** de cada estado |
| **Erro** | — | a intenção e a região visual | o texto, enumerado **por causa** |
| **Voz** | os quatro eixos e a modulação por canal | — | aplica a voz em cada peça |
| **Oferta** | a arquitetura da proposta | — | os e-mails de campanha que a materializam |
| **Composição** | a geometria da peça institucional | a composição de tela | — |

**A regra que decorre:** quando uma capacidade precisa de algo que outra suíte decide, ela **consome** — nunca redecide. Redecidir produz duas verdades sobre o mesmo assunto, e a segunda sempre diverge da primeira com o tempo.

---

## 7. Inserir capacidade nova numa suíte

Uma release que insere capacidade numa suíte faz **cinco coisas na mesma release** — e a lista existe porque esquecer qualquer uma produz uma capacidade cabeada pela metade:

1. **Declarar o objeto** (§1) e, portanto, a suíte. Se as duas perguntas do teste não resolvem, a capacidade provavelmente pertence a duas — e aí ela é duas.
2. **Acrescentar a linha no roster** do `SKILL.md` da suíte, com a coluna *elegível quando*.
3. **Registrar o `canonical_topic`** na tabela do `/canonize` **e** no mapa de escritores do motor (o guarda `(bo)` do `--self-test` cobra os dois).
4. **Declarar o finding de consumo — ou a exclusão, com razão.** Um `canonical_topic` sem finding declarado é indistinguível de um esquecimento. Quando há finding, ele nasce **junto com o passo de consumo instruído no agente da lente** — sem isso, ele cobra uma lente que nunca foi mandada ler, que é falso-positivo estrutural.
5. **Atualizar o DAG** (§4) quando a capacidade cria dependência, sobretudo se ela atravessa suítes.

---

## 8. Fronteiras com o resto do plugin

- **`/design` continua existindo** e passa a **agregar as três**. Ele não foi substituído: a cadeia que ele orquestrava (`/product-defense → /brand → /wireframes → /art-direction → /brand-assets`) permanece, e o modo `consolidate` continua sendo dele.
- **`core/art-direction/` não se move.** Ele **é** a direção de experiência, e o grafo depende dele — a aresta que o `frontend_profile.anchor_to[]` produz (v1.144.0), o `design_canonical_divergence`, o esqueleto dos wireframes, e as Lentes 5/6/7/31.
- **O `DESIGN_PORTAL` é de todas as três.** Ele é repertório, não capacidade: as famílias de arquétipos e os quatro documentos de `core/` são consultados por quem precisa, e nenhuma suíte é dona dele.
- **A modelagem continua sendo a autoridade.** As três suítes produzem substrato **pré-modelagem**; as lentes modelam. Quando um substrato canonizado e uma lente divergem, a regra de precedência de cada tema vale — e ela não mudou.

## 9. Referências

- `skills/branding/SKILL.md`, `skills/uiux/SKILL.md`, `skills/content/SKILL.md` — os três rosters.
- `skills/design/SKILL.md` — o meta-orquestrador.
- `_core/DESIGN_PORTAL/README.md` — o repertório compartilhado e a tabela de consumo por capacidade.
- `_core/DESIGN_PORTAL/core/{DESIGN_TAXONOMY,ART_DIRECTION_CANON,MOTION_VOCABULARY,INTERFACE_CRAFT_CANON,LENS_APPLICATION_PROTOCOL}.md`.
- `_core/APPLICABILITY_VOCABULARY.md` — o vocabulário de `not_applicable` com razão.
