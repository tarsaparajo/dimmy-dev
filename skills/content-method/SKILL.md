---
name: content-method
description: Metodologia canonica do corpus de conteudo — a destilacao que declara o universo (o inventario que semeia o content_surface_inventory da Lente 29), a escrita por sub-familia sobre a taxonomia F1-F6 do content-writing-protocol, o human-gate e o disclaimer juridico obrigatorios no corpus legal, e o feedback-loop de reconciliacao. Consumida internamente pelo agente content-writer. Preserva a rota-0 (a implementacao materializa em vez de autorar), o Nivel 3 sem travessao e sem emoji, e a regra de que o plugin rascunha e nunca publica.
non_user_invocable: true
protocol_skill_role: internal_canonical_reference
---

# Content Method — O Corpus de Conteudo

## O que esta skill produz

O **corpus de conteudo** de um projeto, materializado em `core/content/` — o texto real de notificacoes, e-mails, produtos internos, termos, politicas, metadados de SEO, ajuda e onboarding, escrito **antes da modelagem**, na voz da marca.

**A taxonomia nao e reinventada aqui.** As familias F1-F6 sao as do `content-writing-protocol` (v1.54.0), lido na integra: F1 transacional/UX, F2 model-facing, F3 schema-como-conteudo, F4 legal/institucional, F5 suporte/ajuda, F6 projeto-especifico. Esta skill governa **onde e quando** o texto human-facing nasce; aquela governa **como se escreve** e a fronteira de cada familia.

**A rota-0, e ela e aditiva.** O `content-writing-protocol` continua governando a autoria em implementacao. O que muda: quando `core/content/` cobre a peca, a implementacao **materializa** — adapta para codigo, externaliza em chave de i18n — em vez de **autorar do zero**. Uma rota nova a frente das que existem, nunca uma substituicao.

> **Por que escrever antes.** Texto escrito no meio da implementacao e escrito por quem estava implementando naquela tarde, com o contexto da task e nao o do produto. Escrito aqui, ele nasce com o briefing inteiro em vista, na voz materializada, e passa por gate **antes de existir codigo que dependa dele**.

**F2 e F3 continuam da implementacao.** Prompt de sistema, descricao de tool, rubrica de judge, item de golden, descricao de campo de schema: sao **model-facing**, dependem de decisoes que so existem no impl-time, e **nao carregam voz de marca**. Escrever aqui seria escrever contra um contrato que ainda nao existe.

---

## Contrato de invocacao

O agente `content-writer` chega com: o briefing; `core/brand/04-brand-voice.md` (a voz e a modulacao por canal — pre-condicao forte); `core/product-defense/` (o phrasebook, a hierarquia de messaging e o **espaco negativo**); `core/offer-design/` (as fundacoes de copy, para campanha); `core/compliance/` (o regime, para F4); `core/harness/` (para saber o que e model-facing e portanto **fora** de escopo); `core/wireframes/` (as paginas, para SEO); `core/interaction-inventory/` (o texto ja rascunhado de erros e estados — **consumir, nao refazer**).

Sem `04-brand-voice.md`: escrever do phrasebook e **declarar a degradacao**. O corpus inteiro herda essa perda, e por isso o aviso e explicito.

---

## Fase 1 — O inventario (a destilacao que declara o universo)

Antes de escrever qualquer coisa, **enumerar**. Escreva `00-inventory.md`.

**A varredura cruza superficies com familias**, exatamente como a decupagem do `content-writing-protocol`: para cada superficie que o produto materializa, perguntar *ha texto aqui cujo valor e o proprio texto?* Uma tela tem erros e estados vazios; um fluxo tem e-mails; uma jornada tem notificacoes; uma pagina legal tem termos; um produto interno tem capitulos.

**Para cada peca, nomear:** superficie, familia (F1-F6), **fonte de substancia** (graph-first), **dono de autoria**, e **sensibilidade** (`legal_requires_human_gate` para F4 e para qualquer F6 de dominio sensivel; `normal` para o resto).

**O inventario e o denominador, e ele viaja.** Ele **semeia o `content_surface_inventory` da Lente 29** — que ate aqui nascia vazio ou era montado do zero na modelagem. Uma lista aprovada aqui chega la como entrada, e a Lente 29 valida e aprofunda em vez de redescobrir.

**Gate de inventario (bloqueante).** A lista e **decisao de produto**: quantas pecas, que papel cumprem, se o produto de fato as quer. O agente propoe; o operador aprova. Nenhuma escrita comeca antes.

**Anti-padrao:** inventar demanda por simetria — *"todo produto tem newsletter, logo escreva uma"* — sem que o briefing a peca. Cada peca carrega o **trecho** que a originou.

---

## Fase 2 — Escrever, por sub-familia

### Notificacoes (F1)

Push e in-app. Texto curto, **uma acao clara — nunca duas**. A voz na modulacao de notificacao (densidade ao minimo absoluto). Respeita o espaco negativo: notificacao nao promete o que o produto nao afirma.

### E-mails transacionais (F1)

Por jornada que os dispara: confirmacao, recuperacao de acesso, recibo, convite, aviso de expiracao. Estrutura: **assunto** (curto, orientado a acao — o assunto e a promessa), texto de previsualizacao, corpo ancorado na jornada, e o rotulo real da acao. **O corpo cumpre o que o assunto prometeu** — a distancia entre os dois e o que faz um e-mail transacional parecer isca.

### E-mails de campanha (F1)

Quando o produto os tem. **Consomem `core/offer-design/01-copy-foundations.md`** — a promessa, a agitacao ancorada em prova, o stack narrado, a reversao de risco, a chamada. E herdam o **guardrail etico** da oferta: escassez fabricada e contagem que reinicia reprovam aqui tambem.

Separados em pasta propria dos transacionais, porque a natureza e outra: um o usuario pediu; o outro, nao.

### Produtos internos (F6)

Quando o produto **entrega** conteudo como parte da proposta — ebook, manual, guia, curso. Duas fases: **outline** (a estrutura, sob gate) e **capitulos** (o texto). Gated pela demanda real: um produto que nao entrega conteudo nao tem esta pasta.

### Corpus legal (F4) — a sub-familia com regra propria

Termos de uso, politica de privacidade, politica de cookies, e os avisos que o regime exige.

**A substancia vem de `core/compliance/`** (o regime, as obrigacoes com dono, a evidencia exigida) e do briefing — **nunca de invencao**. O texto reflete **o que o produto de fato faz**, conforme materializado.

**`pre_modeling_draft: true`** quando escrito antes das Lentes 20 e 28. O campo declara que o rascunho cobre o que o briefing e o `core/compliance/` cravam, nao o regime completo modelado. Fechadas as lentes, `refresh` **volta e ajusta**.

> **Human-gate obrigatorio (P1), nas duas passadas.** Todo texto legal exige **aprovacao humana explicita** antes de entrar no produto, com **disclaimer explicito de que o rascunho NAO e aconselhamento juridico e exige revisao juridica humana**. **O plugin rascunha, nunca publica.** Mesma postura da doutrina de `tax_inputs`: territorio onde a autoridade e do operador.

**A fronteira de dono permanece.** Obrigacao cujo dono downstream e outro protocolo (`security` dominio N, `devops`, `data-vision`, Lente N, processo humano) entra como **cross-reference, nunca duplicada** — a mesma fronteira que o `sdd-slice` §4.3 e o `impl-reviewer` §3.8.1 aplicam.

### SEO (F6)

Por pagina do inventario de wireframes: titulo, descricao, e os textos do cartao social. Curto, especifico, e **consistente com o que a pagina de fato entrega** — descricao que promete o que a pagina nao tem e a forma mais barata de perder confianca duas vezes (com o leitor e com o buscador).

### Help center (F5)

Gated: existe quando a **Lente 30** modela operacao de suporte, ou quando o briefing declara autoatendimento. Macros de resposta, artigos, perguntas frequentes. A voz e a mesma do produto — *uma macro de suporte que soa como outra empresa quebra a experiencia*.

### Onboarding (F1)

A copy da jornada de primeira sessao, quando ela nao e uma pagina com page doc (nesse caso a cadeia on-page ja tem dono).

### Projeto-especifico (F6)

**O caso normal, nao a excecao.** Cada produto tem conteudo que nenhuma familia previa antecipa. A regra de tres passos do `content-writing-protocol`: identificar a substancia (graph-first; sem fonte, devolver a lacuna a fase competente), atribuir o autor da voz, e human-gate quando o dominio e sensivel.

---

## O feedback-loop (a reconciliacao que fecha o ciclo)

O corpus e escrito antes da modelagem. Duas coisas o mudam depois, e as duas voltam:

**A modelagem muda.** As Lentes 20/28 fecham e o regime cobre mais do que o briefing cravava; a Lente 29 valida o inventario e acrescenta uma peca. `refresh` re-le e diffa; o corpus e ajustado.

**A implementacao muda.** Um requisito aparece tarde, um texto e refinado no codigo. A divergencia **volta ao core** pela rota de evolucao — e o `core_drift_index` ja a detecta, porque o artefato canonizado passa a divergir da versao materializada.

> **A regra que impede o corpus de apodrecer:** o `core/` e a **fonte**; o codigo e a **materializacao**. Quando eles divergem, quem se ajusta e o `core/` — e o ajuste e feito, nao adiado. Um corpus que diverge do produto por tres releases deixa de ser consultado, e um corpus nao consultado e pior que nenhum, porque parece cobertura.

---

## Nivel 3, sem travessao, sem emoji

- **Nivel 3** no locale primario: ortografia completa, acentos e diacriticos.
- **Sem travessao** (o caractere longo). No lugar dele: virgula, parenteses, dois-pontos, ou reescrever. O hifen de compostos e a meia-risca de intervalos permanecem.
- **Sem emoji por padrao** — tell de escrita automatica e informal demais para transacional e institucional. **Override de marca:** quando a voz ou o lexico o sancionam explicitamente, e permitido no escopo sancionado.
- **Chaves de i18n:** quando o produto e multi-locale hoje ou planeja locales futuros, o conteudo **nasce ja externalizado** — chave + token no arquivo do locale primario. O finding `i18n_externalization_gap` cobra a violacao no impl-time.

---

## Verificacao

- **Inventario aprovado** antes de qualquer escrita; toda peca com `source` rastreavel.
- **Nenhuma peca fora do inventario**, e nenhuma peca do inventario sem escrita ou sem `waived` com razao — **nos dois sentidos**.
- **Substancia nunca inventada:** toda afirmacao ancora no phrasebook, na lente ou no `core/` que modela o territorio.
- **Espaco negativo inviolado.**
- **Classes do lexico respeitadas** (`brandable_never_translate` nunca traduzido, etc.).
- **Voz e modulacao por canal** respeitadas.
- **Toda peca F4 com human-gate registrado E disclaimer juridico.** Ausencia = `content_fidelity_gap / legal_gate_missing` (`critical`).
- **`pre_modeling_draft` declarado** em peca legal escrita antes das Lentes 20/28.
- **Nivel 3, sem travessao, sem emoji** (salvo sancao declarada).
- **F2 e F3 ausentes** deste corpus — sao da implementacao, e escreve-las aqui e escrever contra contrato que ainda nao existe.

---

## Anti-padroes

- **A peca inventada por simetria.** "Todo produto tem newsletter."
- **A escrita antes do gate.** O inventario e decisao de produto.
- **O legal sem gate ou sem disclaimer.** `critical`, e a razao nao e formal: o plugin **rascunha, nunca publica**.
- **A obrigacao duplicada.** Reescrever aqui a obrigacao cujo dono e outro protocolo, em vez de cross-referenciar.
- **O model-facing no corpus.** Escrever prompt de sistema ou descricao de campo aqui.
- **O corpus que apodrece.** Deixar a divergencia com o produto acumular por releases — corpus nao consultado e pior que nenhum, porque parece cobertura.
- **O travessao e o emoji.** Os dois tells, num texto que deveria soar como a marca.
- **A campanha sem oferta.** Escrever e-mail de campanha inventando a proposta, com `core/offer-design/` disponivel.

---

## Entrega

Os artefatos ficam em `core/content/` conforme `schemas/core/content-artifact-schema.md`. Ao fim, o agente atualiza o `README.md` do tema, roda `/brain-map rebuild` e SUGERE `/canonize core/content/`. O relatorio destaca o inventario aprovado, as pecas escritas por familia, as pendencias de gate legal, e o que ficou `waived` com razao.
