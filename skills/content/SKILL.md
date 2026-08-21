---
name: content
description: Content Suite (v1.149.0+) — escreve, ANTES da modelagem, o corpus de conteudo do produto em core/content/, na voz da marca: notificacoes, e-mails transacionais e de campanha, produtos internos (ebook, manual, guia), o corpus legal (termos, privacidade, cookies) sob human-gate obrigatorio com disclaimer juridico, metadados de SEO, help center e copy de onboarding. Comeca por uma destilacao que declara o UNIVERSO (o inventario, que semeia o content_surface_inventory da Lente 29) e para no gate. O texto materializado vira a rota-0 do content-writing-protocol: a implementacao MATERIALIZA em vez de autorar do zero, e divergencia surgida la volta ao core. Aciona content-writer.
argument-hint: "[status | inventory | notifications | emails | products | legal | seo | help | onboarding | run | refresh]"
non_user_invocable: false
protocol_skill_role: public_invocable
allowed-tools: [Read, Write, Edit, Glob, Grep, Bash]
---

# /content — Content Suite

## Contexto

O operador quer **escrever o conteudo do produto** — todo ele — antes da modelagem, na voz da marca, materializado em `core/content/`. E a terceira das tres suites de Design: `/branding` cuida da marca fora do produto, `/uiux` da marca dentro dele, e esta de **tudo que e texto**.

> **A mudanca de postura, e ela e aditiva.** O `content-writing-protocol` (v1.54.0) governa a **autoria em implementacao** e continua valendo integralmente. O que muda e que, quando `core/content/` cobre a peca, a implementacao passa a **materializar** (adaptar para codigo, externalizar em chave de i18n) em vez de **autorar do zero**. E a **rota-0**: uma rota nova a frente das que ja existem, nao uma substituicao.
>
> **Por que isso importa.** Texto escrito no meio da implementacao e escrito por quem estava implementando naquela tarde — com o contexto da task, nao o do produto. Escrito aqui, ele nasce com o briefing inteiro em vista, na voz materializada, e passa por gate antes de existir codigo que dependa dele.

## Instrucoes

1. Acionar o agente `content-writer`.
2. Interpretar argumentos:
   - **`status`**: estado do corpus contra o **inventario declarado** (o denominador) — quantas pecas por familia, quantas escritas, quantas `not_applicable` com razao.
   - **`inventory`**: a destilacao — varre briefing, product-defense, harness, compliance, wireframes e o inventario de interacoes, e **enumera TODA peca** por familia F1-F6 com dono, substancia e sensibilidade. **Para no gate.**
   - **`notifications` | `emails` | `products` | `legal` | `seo` | `help` | `onboarding`**: escreve uma sub-familia.
   - **`run`**: percorre as sub-familias do inventario aprovado, parando em cada gate.
   - **`refresh`**: re-le as fontes e diffa; **reconcilia** o que a modelagem ou a implementacao mudaram.
3. O agente le `content-method` + `content-writing-protocol` (a taxonomia F1-F6, que **nao se reinventa aqui**) + `core/brand/04-brand-voice.md` (a voz e a modulacao por canal).
4. **Human-gate obrigatorio no inventario** e, separadamente, **em toda peca legal** — com **disclaimer explicito de que o rascunho nao e aconselhamento juridico e exige revisao humana**. O plugin **rascunha, nunca publica**.
5. **Nivel 3** no locale primario: ortografia completa, **sem travessao**, **sem emoji** por padrao (salvo sancao de marca declarada).
6. Apos materializacao: aciona `/brain-map rebuild`; sugere `/canonize core/content/`.

## Comandos de exemplo

```
/content inventory     # a destilacao: enumera TODA peca e para no gate
/content legal         # termos, privacidade, cookies — sob gate + disclaimer
/content emails        # transacionais e de campanha (campanha consome /offer-design)
/content status        # o corpus contra o denominador declarado
/content run           # percorre o inventario aprovado, parando em cada gate
```

## Pre-condicoes

- Briefing existe e foi minimamente populado.
- **Recomendado (forte):** `core/brand/04-brand-voice.md` — sem ela o agente escreve do phrasebook e **declara a degradacao**; o corpus inteiro herda essa perda.
- **Para `legal`:** `core/compliance/` materializado. Sem ele, o agente **avisa** que o rascunho vai cobrir o que o briefing crava e nao o regime completo, e marca `pre_modeling_draft: true`.
- `metadata.yaml#active_track` resolvivel.

## Pos-condicoes

- `core/content/00-inventory.md` (o universo declarado) + as sub-pastas escritas.
- Grafo atualizado via `/brain-map rebuild`.

## O corpus

| Sub-familia | Pasta | Familia | Nota |
|---|---|---|---|
| **Inventario** | `00-inventory.md` | — | o denominador; **semeia o `content_surface_inventory` da Lente 29** |
| Notificacoes | `notifications/{journey}.md` | F1 | push e in-app; uma acao clara, nunca duas |
| E-mails transacionais | `emails/transactional/{journey}.md` | F1 | o assunto e a promessa; o corpo a cumpre |
| E-mails de campanha | `emails/marketing/{campaign}.md` | F1 | consome `core/offer-design/` (as fundacoes de copy) |
| Produtos internos | `products/{slug}/` | F6 | ebook, manual, guia — **gated pela demanda real do briefing** |
| **Corpus legal** | `legal/{terms-of-use,privacy-policy,cookie-policy}.md` | **F4** | **human-gate + disclaimer SEMPRE**; ancora em `core/compliance/` |
| SEO | `seo/{page}.md` | F6 | title, descricao e cartao social por pagina do inventario de wireframes |
| Help center | `help/` | F5 | gated (Lente 30 modela a operacao de suporte) |
| Onboarding | `onboarding/{flow}.md` | F1 | a jornada de primeira sessao |
| **Projeto-especifico** | `{slug}/` | F6 | o caso normal, nao a excecao — cada produto tem o seu |

## O corpus legal e o feedback-loop (a decisao que exige nota)

O texto legal e escrito **aqui, por inteiro** — mesmo antes de a modelagem (Lentes 20 e 28) fechar. Duas salvaguardas tornam isso seguro:

1. **`pre_modeling_draft: true`** quando escrito antes das lentes. O campo declara que o rascunho cobre o que o briefing e o `core/compliance/` cravam — nao o regime completo modelado.
2. **Reconciliacao obrigatoria.** Fechadas as Lentes 20/28, `/content refresh legal` **volta e ajusta**. E quando a implementacao muda um texto (porque um requisito apareceu tarde), a mudanca **volta ao core** pela rota de evolucao — o `core_drift_index` ja detecta a divergencia.

> **Por que escrever antes, apesar disso.** Um texto legal que so existe depois da modelagem chega tarde para as telas que precisam linkar para ele, para os fluxos de consentimento que dependem do que ele afirma, e para o operador que precisa revisa-lo juridicamente com tempo. O rascunho antecipado e util **desde que declare que e rascunho** — e o campo faz exatamente isso.

**O human-gate e o disclaimer nunca sao dispensados**, em nenhuma das duas passadas. *O plugin rascunha; nunca publica.*

## Referencias

- **Protocolo canonico das tres suites: `_core/DESIGN_SUITE_PROTOCOL.md`** — a regra de pertencimento por **objeto** (nao por fase, nao por arquivo), os rosters como denominadores declarados, o DAG com as dependencias duras, e a tabela que resolve duplicacao entre suites.
- Agente acionado: `agents/briefing/content-writer.md`.
- Skill de metodo: `skills/content-method/SKILL.md`.
- Taxonomia canonica (F1-F6, **nao reinventada aqui**): `skills/content-writing-protocol/SKILL.md`.
- Voz: `core/brand/04-brand-voice.md`. Oferta: `core/offer-design/`. Regime: `core/compliance/`.
- Consumidores: `lens-29-content` (primaria — o inventario semeia o `content_surface_inventory`), `lens-20-governance` e `lens-28-privacy` (o corpus legal), `sdd-slice` (`content_profile`), `impl-*` via `content-writing-protocol` (**rota-0**).
- Schema: `schemas/core/content-artifact-schema.md`. Templates: `templates/core/content-*.md`.

ARGUMENTS: $ARGUMENTS
