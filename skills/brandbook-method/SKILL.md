---
name: brandbook-method
description: Metodologia canonica do brand book imagetico — Fase 1 escreve o livro inteiro por escrito (arco + todas as laminas com conteudo, asset, caso de composicao e resultado inegociavel) sob gate bloqueante; Fase 2 gera cada lamina compondo conteudo x direcao institucional x caso de composicao x tipografia x paleta, com o asset aprovado como input-reference, QA com vision e gate do operador por lamina. Consumida internamente pelo agente brand-asset-producer em modo brandbook. Preserva o gate de plano (render recusa sem ele) e a passada de harmonia do livro.
non_user_invocable: true
protocol_skill_role: internal_canonical_reference
---

# Brandbook Method — O Brand Book Imagetico

## O que esta skill produz

O **brand book** de um projeto, materializado em `core/brand/brand-book/` como uma **sequencia de laminas imageticas** — nao como capitulos de markdown.

A razao e simples e dura: um brand book e a **prova** de que a marca funciona. Ele e o artefato que alguem abre para decidir se confia naquela identidade. Um brand book em markdown prova o contrario do que se propoe a provar.

**Duas fases, com um gate estruturante entre elas.** Gerar lamina a lamina, decidindo o conteudo na hora, produz um livro sem arco — cada lamina correta, a sequencia sem argumento — e cada correcao de rumo custa uma geracao paga. A Fase 1 escreve o livro **inteiro por escrito** e o submete; a Fase 2 apenas executa o aprovado.

---

## Contrato de invocacao

O agente chega com: `core/brand/03-brand-decisions.md` (tipografia e paleta travadas), `core/brand/direction/00-brand-art-direction.md`, `core/brand/composition/` (gramatica + casos), `core/brand/04-brand-voice.md`, `core/brand/image-direction.md`, os ativos **aprovados** em `core/brand/assets/institutional/`, e a chave do OpenRouter em conversa.

**Pre-condicao HARD para a Fase 2:** plano aprovado. `render` sem `plan_approved: true` para com erro legivel.

---

## Fase 1 — O plano (`00-plan.md`)

### O arco

Antes das laminas, o **argumento do livro**: o que ele prova, em que ordem, e o que cada bloco de laminas estabelece. Um brand book sem arco e um catalogo de elementos — tecnicamente completo e inutil como apresentacao.

Escreva o arco em prosa, em tres a cinco movimentos. Cada movimento nomeia as laminas que o compoem e o que o leitor deve sentir ou entender ao fim dele.

### A lamina, por escrito

Cada lamina do plano carrega **sete campos**, e nenhum e opcional:

| Campo | Conteudo |
|---|---|
| `plate` | numero e papel na sequencia |
| `content` | o **texto real** da lamina, na voz da marca (Nivel 3) — headline, apoio, legenda |
| `asset_ref` | o slug do ativo aprovado em `assets/institutional/`, ou `null` quando a lamina e so tipografica |
| `composition_case` | o slug de `composition/cases/` que governa a diagramacao |
| `type_treatment` | escala, peso e hierarquia, derivados do caso |
| `palette_role` | quais papeis de cor a lamina usa (fundo, texto, acento) |
| `non_negotiable` | a frase que declara o que a lamina DEVE entregar — o criterio do QA |

O `non_negotiable` e o campo que torna a Fase 2 verificavel. Sem ele o QA com vision julga "esta bonita?", que nao e um criterio.

### Gate de plano (bloqueante)

O operador aprova o plano **inteiro**. O gate registra `plan_approved: true` + a data. **`render` recusa rodar sem ele** — e essa recusa e o mecanismo, nao uma cortesia: ela e o que impede que o livro seja decidido lamina a lamina no meio da producao.

---

## Fase 2 — As laminas

### O prompt de composicao

Para cada lamina, o prompt e **composto**, e a composicao e literal:

1. **O conteudo da lamina** — o texto que aparece, verbatim do plano.
2. **A direcao institucional** — os principios e a gramatica que governam a peca (dinamica de layout, relacoes tipograficas, diagramacao).
3. **O caso de composicao** — grid, margens, escala **deste formato**, colocacao da assinatura, a gramatica casada.
4. **A tipografia travada** — a familia nomeada, com a escala do caso.
5. **A paleta travada** — os papeis de cor com hex.
6. **O ativo aprovado** — passado como `--input-references`, **nunca redescrito no prompt**. Redescrever a imagem faz o modelo tentar reconciliar duas versoes dela e devolver uma terceira.

**A regra que mais economiza geracao:** o prompt descreve **a diagramacao**, nao a cena. A cena ja esta resolvida no ativo aprovado.

### QA com vision, por lamina

Apos cada geracao, o agente **le a lamina** e a avalia contra o `non_negotiable` do plano, contra o caso de composicao (o grid foi respeitado? a assinatura esta na posicao? a area segura foi respeitada?) e contra a marca (a tipografia e a certa? a paleta e a certa?).

Insatisfatorio -> refina o prompt (registrando a razao) e regera. **Maximo de 3 tentativas.** Persistindo, human-gate: aceitar a melhor, ajustar o plano da lamina, ou pular.

**Limite honesto declarado:** modelos de imagem renderizam texto com fidelidade variavel. Quando a lamina exige texto tipografado exato e o gerador nao o entrega em 3 tentativas, a saida canonica e o **tratamento humano** — entrada `pending` no `_asset-treatments.md` com `treatment_kind: typography_composition`, a instrucao literal e o `target_filename`. E o mesmo mecanismo do video e da vetorizacao: *o mecanizado e o default, o humano e a saida quando a maquina nao alcanca.* Fingir que o gerador compoe tipografia perfeita nao muda o fato.

### Gate por lamina

Aprovada no QA, a lamina vai ao **operador**. QA aprovado nao fixa a lamina — quem fixa e o operador, mesma doutrina do `/brand-assets`.

### Passada de harmonia do livro

Fechadas todas as laminas, o agente **le a sequencia inteira** com vision e julga: o conjunto se reconhece como um livro so? A pergunta e por consistencia de sistema (mesma escala, mesma posicao de assinatura, mesmo tratamento de imagem), nao por gosto. Outliers voltam ao loop da lamina — **refinando o prompt do outlier, nunca dos irmaos aprovados**, e passando os irmaos como `--input-references`.

---

## Verificacao

- **Plano completo:** toda lamina com os sete campos.
- **Arco declarado** em tres a cinco movimentos.
- **`plan_approved: true`** antes de qualquer geracao.
- **Toda lamina com `asset_ref` aponta ativo `approved`** — ativo `generated` ou `treatment_pending` nao entra em lamina.
- **Todo `composition_case` existe** em `composition/cases/`.
- **Sidecar por lamina** com prompt verbatim, modelo, params, veredito de QA e `plate_ref`; **a chave nunca aparece**.
- **Harmonia do livro** julgada e registrada.
- **Texto na voz:** o `content` das laminas respeita `04-brand-voice.md` e o espaco negativo do product-defense.

---

## Anti-padroes

- **O livro sem plano.** Gerar lamina a lamina decidindo na hora — sequencia sem argumento, e cada correcao custa uma geracao.
- **A cena redescrita.** Passar o ativo como referencia **e** descreve-lo no prompt; o modelo devolve uma terceira imagem.
- **A lamina sem inegociavel.** O QA vira "esta bonita?", que nao e criterio.
- **O ativo nao aprovado na lamina.** Usar um `generated` que ainda nao passou pelo gate do operador.
- **A harmonia pulada.** Aprovar lamina a lamina e nunca ler o livro junto.
- **A promessa de tipografia perfeita.** Insistir alem de 3 tentativas em vez de registrar o tratamento humano.
- **O brand book em markdown.** Voltar a produzir capitulos de texto e chamar de brand book.

---

## Entrega

Os artefatos ficam em `core/brand/brand-book/` conforme `schemas/core/brand-artifact-schema.md`: `00-plan.md` (`brand_doc_kind: brandbook_plan`), `plates/plate-NN.md` (`brand_doc_kind: brandbook_plate`) + `plates/plate-NN.{webp|png}` + sidecares. Os binarios sao versionados no git. Ao fim, o agente atualiza o `README.md` do tema e roda `/brain-map rebuild`. O relatorio destaca o arco aprovado, as laminas fixadas, e as pendencias de tratamento humano.
