---
name: product-defense-method
description: Metodologia canonica da defesa do produto — a fundacao argumentativa e verbal da marca (tese, pilares de prova, hierarquia de messaging, espaco negativo) mais o lexico canonico multilingue (brandavel/traduz-canonico/adapta-por-locale). Consumida internamente pelo agente product-defense-writer. Preserva a disciplina de claims com lastro e a governanca de marca por locale.
non_user_invocable: true
protocol_skill_role: internal_canonical_reference
---

# Product Defense Method — A Defesa do Produto

## O que esta skill produz

A **defesa do produto**, materializada em `core/product-defense/` — a fundacao argumentativa e verbal sobre a qual toda a copy e a marca se apoiam. Nao e copy final; e o lastro da copy: a tese de valor honesta, os pilares de prova, o mapa de objecoes e contra-argumentos, a hierarquia de messaging, e o lexico canonico multilingue que governa como cada termo de marca vive em cada locale.

E o primeiro substrato do grupo de Design. A marca (`core/brand/`) consome esta defesa como substancia estrategica; os wireframes apontam suas headlines para o phrasebook daqui; a modelagem, quando canonizada, a leva para as lentes de posicionamento e conteudo. A barra de qualidade e a honestidade: uma defesa que promete o que o produto nao entrega corroi a credibilidade que deveria construir.

---

## Contrato de invocacao

O agente `product-defense-writer` chega com: o briefing; `core/product-vision/` (quando existe); `metadata.yaml#product_locales` (os locales que exigem um lexico). O trabalho tem duas frentes com gates proprios: a defesa argumentativa (G1) e o lexico canonico (G2).

---

## Frente 1 — A defesa (`01-defense-core.md` + `02-copy-foundations.md`)

**Tese de valor honesta.** Destile do briefing a promessa central do produto — o que ele faz de verdade e por que importa. A regra da honestidade: se o briefing sonha uma vantagem que os recursos descritos nao sustentam, redesenhe a tese para a vantagem real que o contexto permite. A tese honesta e o que separa uma defesa construivel de um panfleto.

**Pilares de prova.** Cada afirmacao de valor amarrada a prova que a sustenta — capacidade real ancorada no briefing, nao aspiracional. Um pilar por bloco.

**Mapa objecao -> contra-argumento.** Para cada objecao que um ceptico levantaria, o contra-argumento ancorado em prova. Este mapa e o que a copy usa para antecipar resistencia.

**Hierarquia de messaging.** O one-liner (o produto em uma linha), o elevator (produto + problema + diferenca em 2-3 frases), e as narrativas por audiencia (o mesmo valor pela lente de cada persona do briefing). Sem truncar — a hierarquia completa e o que evita que cada superficie invente sua propria mensagem.

**Restricoes de tom.** Como a marca fala e como NAO fala. Atributos de voz operacionalizaveis.

**Espaco negativo (obrigatorio).** Declare o que o produto NUNCA afirma — a fronteira de claims que protege a credibilidade. Esta secao e verificada; sua ausencia e finding.

O `02-copy-foundations.md` destila isso num phrasebook canonico: one-liners, value props por persona, vocabulario de CTA, e a lista de claims/palavras proibidas. **O phrasebook e copy candidata** — escrito na **linguagem primaria do produto** (`metadata.yaml#product_locales.primary`), conteudo Nivel 3 (ortografia completa do locale primario, com acentos), porque e a copy que os wireframes materializam e a implementacao usa. O `01-defense-core.md` (argumentacao interna, estrategica) permanece Nivel 2 no idioma do operador; a fronteira e: argumentacao interna = Nivel 2; copy candidata a virar texto de produto = Nivel 3 na linguagem primaria.

**Gate G1:** o operador aprova a tese e a hierarquia de messaging.

---

## Frente 2 — O lexico canonico multilingue (`lexicon/`)

A governanca de marca por locale. Cada termo do produto e classificado quanto a traducao, em `lexicon/_index.md`:

- **`brandable_never_translate`** — termo de marca que permanece identico em todos os locales (nome do produto, feature branded, big-idea word). O tradutor sabe que NAO deve tocar.
- **`translate_canonical`** — traduz, mas ha UMA traducao canonica por locale (nao livre), registrada em `lexicon/{locale}.md`.
- **`adapt_per_locale`** — adapta culturalmente por mercado; o conceito e re-expresso no locale, nao traduzido literalmente.

Para cada locale suportado em `metadata.yaml#product_locales`, escreva `lexicon/{locale}.md` com as traducoes canonicas e as regras de adaptacao. **Estes arquivos sao conteudo Nivel 3** — escritos na ortografia CORRETA e COMPLETA do locale-alvo, com acentos e diacriticos. A regra "sem acento" do Nivel 1 NAO se aplica; precisao ortografica e contrato com o usuario final.

**Gate G2:** a lista de `brandable_never_translate` e decisao de PRODUTO — sempre human-gated. O operador crava o que e brandavel antes de os lexicos serem escritos.

---

## Verificacao

- **Espaco negativo presente** em `01-defense-core.md`.
- **Hierarquia completa:** one-liner + elevator + por-audiencia, sem truncar.
- **Lexico coerente com `product_locales`:** um `lexicon/{locale}.md` por locale suportado; classes consistentes no `_index`.
- **Nivel 3 respeitado:** os lexicos tem a ortografia completa do locale.
- **Claims com lastro:** todo claim em `02-copy-foundations.md` ancora numa prova do `01-defense-core.md`.
- **Phrasebook na linguagem primaria (Nivel 3):** `02-copy-foundations.md` esta na linguagem primaria do produto com ortografia completa (nao no idioma do operador).
- **Meta-discurso e markers:** grep de `recomendo`/`sugiro`/`poderia` = zero; marcadores removidos.

---

## A escrita (leis)

1. **Presente do indicativo, voz assertiva.** O produto afirma, prova, recusa. Zero condicional.
2. **Honestidade acima de hype.** A tese e a vantagem real, nunca a fantasia.
3. **Claim com prova, sempre.** Nenhuma afirmacao sem lastro no briefing.
4. **Paragrafos dominam;** tabelas para o mapa de objecoes e o registro de lexico.
5. **Espaco negativo declarado.** O que o produto nunca afirma da caracter a defesa.
6. **Idioma:** `01-defense-core.md` (argumentacao interna) e Nivel 2 no idioma do operador; `02-copy-foundations.md` (phrasebook = copy candidata) e Nivel 3 na linguagem primaria do produto; os `lexicon/{locale}.md` sao Nivel 3 no locale respectivo.

---

## Anti-padroes

- **A fantasia de vantagem:** prometer o que as restricoes reais negam.
- **O claim sem lastro:** afirmar valor que o briefing nao sustenta.
- **A hierarquia truncada:** so o one-liner, sem elevator nem narrativas por audiencia.
- **O lexico ASCII:** escrever os `lexicon/{locale}.md` sem os acentos do locale (viola o Nivel 3).
- **A ausencia de espaco negativo:** uma defesa que so afirma, sem declarar o que recusa.

---

## Entrega

Os artefatos ficam em `core/product-defense/` conforme `schemas/core/product-defense-artifact-schema.md`. Ao fim, o agente atualiza o `README.md`, roda `/brain-map rebuild` e SUGERE `/canonize core/product-defense/`. O relatorio ao operador destaca a tese honesta, a lista de brandaveis aprovada no G2, e os locales cobertos.
