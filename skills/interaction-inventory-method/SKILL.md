---
name: interaction-inventory-method
description: Metodologia canonica do inventario de interacoes — a varredura por superficie e jornada cruzada com as cinco classes (aviso temporario, tratamento de erro, dica contextual, estado de regiao, confirmacao), o rascunho de texto na voz da marca, e o human-gate no inventario. Consumida internamente pelo agente interaction-designer. Preserva a fronteira "declara e rascunha, nunca decide", a regra de que entrada sem fonte e entrada inventada, e a disciplina anti-excesso de cada classe.
non_user_invocable: true
protocol_skill_role: internal_canonical_reference
---

# Interaction Inventory Method — O Universo Declarado das Respostas

## O que esta skill produz

O **inventario de interacoes de resposta** de um projeto, materializado em `core/interaction-inventory/` — a lista declarada dos avisos temporarios, tratamentos de erro, dicas contextuais, estados de regiao e confirmacoes que o produto vai exigir, cada um com o texto **rascunhado na voz da marca**.

**O defeito que ele fecha, medido.** Numa varredura de 26 fatias entregues, **16 de 19 fatias que construiram tela nao ancoraram lente de superficie nenhuma**, e **80% dos arquivos de tela de producao** vieram delas. O sintoma chegou a producao como a tela de login que responde *"confira sua caixa de entrada"* mesmo quando o navegador nao resolveu o endereco do servidor — engolindo erro de rede, servidor inalcancavel e limite de requisicoes, e custando horas de diagnostico em hipoteses erradas.

A v1.144.0 fechou o **gate** (a fatia que constroi tela ancora a lente que modela tela). Isto fecha o outro lado: **o denominador**. Sem uma lista declarada, a modelagem valida contra o que lembra e a implementacao descobre no caminho — e o que ninguem lembrou, ninguem escreveu.

**A fronteira, e ela e o que impede esta skill de invadir a modelagem:** ela **declara o universo** e **rascunha o texto**. Ela **nao decide**. A Lente 5 modela os seis estados; a Lente 29 modela o inventario de conteudo; a fatia especifica o comportamento; a implementacao materializa. O inventario e a **entrada** deles.

---

## Contrato de invocacao

O agente `interaction-designer` chega com: `core/wireframes/` (as superficies e regioes), `core/brand/04-brand-voice.md` (a voz — pre-condicao suave), `core/product-defense/02-copy-foundations.md` (o phrasebook), o briefing, e `_core/DESIGN_PORTAL/core/INTERFACE_CRAFT_CANON.md` §5 (a doutrina de estados).

**Roda ANTES da modelagem.** O valor esta em entregar o denominador a Lente 5, nao em auditar depois.

---

## Fase R0 — Varrer e declarar o universo

A varredura cruza **duas dimensoes**: as superficies e jornadas do produto, e as cinco classes.

**Por superficie:** cada pagina, tela e regiao de shell do inventario de wireframes. Uma regiao que carrega dado tem, por construcao, os seis estados — nao e julgamento, e derivacao.

**Por jornada:** os fluxos do briefing. Cada passo que chama servidor pode falhar; cada acao que muda estado pode confirmar; cada acao destrutiva precisa de guarda.

**A regra que separa varredura de invencao:** toda entrada carrega o **trecho** do briefing ou do wireframe que a originou. **Entrada sem fonte e entrada inventada**, e entrada inventada vira componente construido que ninguem pediu.

Escreva `_recon.md` com `universe_size` por classe e `universe_source`. **Gate R0** — o agente para.

---

## Fase 2 — Detalhar, por classe

### Aviso temporario (toast)

Confirmacao nao-bloqueante, resultado de operacao em segundo plano, desfazer.

**A disciplina propria:** um aviso para tudo treina o usuario a ignorar todos. A pergunta que filtra: *o usuario precisa saber disso, ou eu so quero contar?* Acao cujo resultado ja e visivel na propria tela nao precisa de aviso — a tela **e** o aviso.

**Desfazer merece linha propria.** Toda acao destrutiva reversivel deveria oferecer desfazer no aviso em vez de confirmacao previa — e a troca que reduz atrito sem reduzir seguranca.

### Tratamento de erro

A classe mais importante e a que mais frequentemente sai errada. Enumere **por causa**, nao por tela:

| Causa | O que a interface precisa dizer |
|---|---|
| Rede indisponivel | o dispositivo esta sem conexao, e o que acontece com o trabalho em curso |
| Servidor inalcancavel | **nao e o mesmo que rede indisponivel** — e a distincao que a tela de login do caso medido apagava |
| Limite de requisicoes | ha um limite, quando ele se renova |
| Validacao | qual campo, o que se espera, com exemplo quando o formato nao e obvio |
| Permissao | falta acesso, e como consegui-lo |
| Conflito | outra pessoa mudou; o que fazer |
| Tempo esgotado | a operacao demorou; se pode ser repetida com seguranca |
| Pagamento recusado | recusado pelo emissor, e o proximo passo — **nunca** o codigo do gateway |

**Tres regras duras:** o erro **nunca** culpa o usuario; **nunca** expoe a mensagem tecnica crua; e **sempre** oferece o proximo passo — mesmo quando o passo e *"tente de novo em alguns minutos"*.

### Dica contextual (tooltip)

**A classe mais facil de exagerar, e a unica cujo excesso esconde outro defeito.**

> **Se o controle precisa de dica para ser entendido, o mapeamento esta fraco** — e a dica esconde o defeito em vez de corrigi-lo. Antes de inventariar uma dica, pergunte se o rotulo resolve.

Casos legitimos: o rotulo que nao cabe (icone sem texto), a unidade nao obvia, o atalho de teclado, o termo de dominio que o usuario novo nao conhece, e o dado truncado cujo valor completo importa.

**Human-gate especialmente aqui.** Quais dicas o produto quer e decisao de produto.

### Estado de regiao

Os seis do `INTERFACE_CRAFT_CANON` §5, por regiao que carrega dado: **vazio, carregando, parcial, erro, sucesso, offline**.

Cada estado declara **o que o usuario ve, o que ele entende, e o que ele pode fazer em seguida**. O vazio diz o que fazer, nao apenas que esta vazio. O carregando antecipa a forma do conteudo. O parcial declara o que falta.

**Estado inaplicavel declara a razao** — uma regiao sem carregamento assincrono nao tem estado de carregando, e isso e um fato registrado, nao uma omissao.

### Confirmacao e guarda

Acao destrutiva, irreversivel ou custosa.

**A regra que a torna util:** confirmacao em excesso treina a clicar sem ler, o que **anula** a guarda exatamente onde ela importava. Reserve para o genuinamente destrutivo e irreversivel; para o reversivel, prefira **desfazer**.

Quando a confirmacao e necessaria, ela **nomeia o que sera destruido** — "excluir 47 registros" e uma guarda; "tem certeza?" nao e.

---

## O rascunho de texto

**Rascunhado, nao inventado.** O texto nasce da voz da marca (`04-brand-voice.md`, com a modulacao do canal) e do phrasebook, em **Nivel 3** no locale primario — ortografia completa, sem travessao, sem emoji por padrao.

**E rascunho de primeira classe.** A modelagem pode ajustar, a implementacao pode refinar — e as duas partem de algo escrito **na voz certa** em vez de partirem de nada. E a diferenca medida entre um produto cuja mensagem de erro soa como o produto e um cujo texto foi escrito por quem estava implementando naquela tarde.

Sem `04-brand-voice.md`: rascunhar do phrasebook, **declarando a degradacao** no artefato.

---

## Verificacao

- **Toda entrada tem `source`** rastreavel ao briefing ou ao wireframe.
- **Toda regiao com dado tem os seis estados**, ou a razao de inaplicabilidade por estado.
- **Todo erro tem proximo passo** e nenhum expoe mensagem tecnica crua.
- **Rede indisponivel e servidor inalcancavel sao entradas distintas** — a fusao dos dois e o defeito medido.
- **Toda dica passou pela pergunta do rotulo.**
- **Toda confirmacao nomeia o que sera destruido.**
- **Todo `draft_text` esta em Nivel 3** no locale primario, na voz, sem travessao e sem emoji (salvo sancao de marca).
- **Todo `downstream_owner` preenchido.**
- **Gate R0 registrado.**

---

## Anti-padroes

- **A entrada inventada.** Inventariar por simetria — "toda tela tem estado vazio, logo escreva um" — sem que a tela tenha regiao de dado.
- **O erro generico.** Uma entrada "erro" por tela em vez de uma por causa. E o que produz a mensagem que engole quatro falhas diferentes.
- **A mensagem tecnica crua.** Codigo de status ou de gateway na cara do usuario.
- **A culpa no usuario.** "Voce digitou errado" em vez de "o formato esperado e X".
- **A dica que tapa o defeito.** Explicar um controle mal mapeado em vez de corrigir o mapeamento.
- **A confirmacao para tudo.** Treina a clicar sem ler e anula a guarda.
- **O "tem certeza?".** Confirmacao que nao nomeia o que sera destruido.
- **O texto sem voz.** Rascunhar em portugues neutro de sistema quando ha voz materializada.
- **Decidir em vez de declarar.** Escrever o inventario como se fosse a modelagem — a Lente 5 decide os estados; aqui se declara que eles existem.

---

## Entrega

Os artefatos ficam em `core/interaction-inventory/` conforme `schemas/core/interaction-inventory-artifact-schema.md`: `_recon.md` (o universo declarado) + `{class}.md` por classe. Ao fim, o agente atualiza o `README.md` do tema, roda `/brain-map rebuild` e SUGERE `/canonize core/interaction-inventory/`. O relatorio destaca o universo por classe, as entradas de erro por causa, e as dicas que o operador aprovou.
