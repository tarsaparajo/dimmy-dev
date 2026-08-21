---
name: interaction-inventory
description: Interaction Inventory (v1.148.0+) — o UNIVERSO DECLARADO das interacoes de resposta do produto: avisos temporarios (toasts), tratamentos de erro, dicas contextuais (tooltips), e os seis estados por regiao (vazio, carregando, parcial, erro, sucesso, offline), mais confirmacoes e guardas destrutivas. Cada entrada carrega superficie, gatilho, classe, TEXTO RASCUNHADO na voz da marca, severidade e consumidor downstream. Human-gate no inventario. E o denominador que faltava — a modelagem (Lente 5, seis estados; Lente 29) valida e a implementacao materializa, em vez de cada uma redescobrir. Materializa core/interaction-inventory/. Aciona interaction-designer.
argument-hint: "[recon | run | --surface=<slug> | --class=<toast|error|tooltip|state|confirm> | refresh]"
non_user_invocable: false
protocol_skill_role: public_invocable
allowed-tools: [Read, Write, Edit, Glob, Grep, Bash]
---

# /interaction-inventory — Interaction Inventory

## Contexto

O operador quer mapear, **antes da modelagem**, as interacoes de resposta que o produto vai exigir: os avisos temporarios, os erros, as dicas contextuais, e os estados que cada regiao com dado precisa entregar. Materializacao vai para `core/interaction-inventory/`.

> **O defeito que esta capacidade fecha, e ele foi medido.** Numa varredura de 26 fatias entregues, **16 de 19 fatias que construiram tela nao ancoraram lente de superficie nenhuma**, e o sintoma chegou a producao como a tela de login que responde *"confira sua caixa de entrada"* mesmo quando o navegador nao conseguiu resolver o endereco do servidor — engolindo o erro de rede, o servidor inalcancavel e o limite de requisicoes. A v1.144.0 fechou o **gate** (a fatia que constroi tela ancora a lente que modela tela). Isto fecha o outro lado: **o denominador**. Sem uma lista declarada do que existe, a modelagem valida contra o que lembra e a implementacao descobre no caminho.

**O que este artefato e, e o que ele nao e.** Ele **declara o universo** e **rascunha o texto**. Ele **nao decide** — a Lente 5 modela os seis estados, a Lente 29 modela o inventario de conteudo, a fatia especifica o comportamento e a implementacao materializa. O inventario e a **entrada** deles, e a entrada que faltava.

## Instrucoes

1. Acionar o agente `interaction-designer`.
2. Interpretar argumentos:
   - **`recon`**: varre superficies e jornadas e declara o universo — quantas entradas por classe, de que fonte — e **para** no gate.
   - **`run`**: detalha as entradas, uma classe ou superficie por rodada, com o texto rascunhado.
   - **`--surface=<slug>`** / **`--class=<...>`**: recorta.
   - **`refresh`**: re-le e diffa idempotentemente.
3. O agente le `interaction-inventory-method` + `_core/DESIGN_PORTAL/core/INTERFACE_CRAFT_CANON.md` (a doutrina de estados) + `core/brand/04-brand-voice.md` (a voz em que o texto e rascunhado).
4. **O texto e rascunhado, nao inventado.** Ele nasce da voz da marca e do phrasebook do product-defense, em **Nivel 3** no locale primario. E rascunho de primeira classe: a modelagem pode ajusta-lo, a implementacao pode refina-lo, e as duas partem de algo escrito na voz certa em vez de de nada.
5. **Human-gate no inventario.** Quais dicas contextuais o produto de fato quer e **decisao de produto** — e a classe mais facil de exagerar. O agente propoe; a lista e do operador.
6. Apos materializacao: aciona `/brain-map rebuild`; sugere `/canonize core/interaction-inventory/`.

## Comandos de exemplo

```
/interaction-inventory recon                # declara o universo e para no gate
/interaction-inventory run                  # detalha, uma classe por rodada
/interaction-inventory --class=error        # so os tratamentos de erro
/interaction-inventory --surface=checkout   # so uma superficie
```

## Pre-condicoes

- **Recomendado:** `core/wireframes/` (as superficies e regioes) e `core/brand/04-brand-voice.md` (a voz). Sem a voz, o agente avisa e rascunha a partir do phrasebook, declarando a degradacao.
- **Roda ANTES da modelagem** — o valor esta em entregar o denominador a Lente 5, nao em auditar depois.
- `metadata.yaml#active_track` resolvivel.

## Pos-condicoes

- `core/interaction-inventory/_recon.md` (o universo declarado) + `{class}.md` por classe.
- Grafo atualizado via `/brain-map rebuild`.

## As cinco classes

| Classe | O que inventaria | Cuidado proprio |
|---|---|---|
| **Aviso temporario** (toast) | confirmacao nao-bloqueante, resultado de acao em segundo plano, desfazer | um aviso para tudo treina o usuario a ignorar todos |
| **Tratamento de erro** | falha de rede, servidor inalcancavel, limite de requisicoes, validacao, permissao, conflito, tempo esgotado, pagamento recusado | **cada um diz o que aconteceu e o proximo passo** — nunca a mensagem tecnica crua, nunca a culpa no usuario |
| **Dica contextual** (tooltip) | o rotulo que nao cabe, a unidade nao obvia, o atalho, o termo de dominio | **a mais facil de exagerar**: se o controle precisa de dica para ser entendido, o mapeamento esta fraco — a dica esconde o defeito |
| **Estado de regiao** | os seis estados de cada regiao que carrega dado | os cinco que nao sao o feliz sao os esquecidos, e o erro e o mais caro |
| **Confirmacao e guarda** | acao destrutiva, irreversivel, custosa | confirmacao em excesso treina a clicar sem ler, o que **anula** a guarda |

## O que cada entrada carrega

| Campo | Conteudo |
|---|---|
| `surface` | pagina, tela ou regiao (do inventario de wireframes quando existe) |
| `trigger` | o que a dispara, em termos observaveis |
| `class` | uma das cinco |
| `draft_text` | o texto **rascunhado na voz da marca**, Nivel 3 no locale primario |
| `severity` | quao alto ela fala |
| `recoverable` | ha proximo passo? qual? |
| `downstream_owner` | quem a valida e materializa (Lente 5 / 29 / fatia / implementacao) |
| `source` | o trecho do briefing ou do wireframe que a originou — **entrada sem fonte e entrada inventada** |

## Fronteira — quem decide o que

| Quem | O que |
|---|---|
| **Esta capacidade** | **declara o universo** e **rascunha o texto** |
| Lente 5 (Experience) | modela os **seis estados** e a jornada; valida o inventario |
| Lente 29 (Content) | modela o inventario de conteudo; o rascunho vira peca |
| `art-director` L2 | dirige o **estado** como regiao visual |
| Fatia (`sdd-slice`) | especifica o comportamento e os criterios de aceite |
| `impl-*` via `content-writing-protocol` | materializa o texto final |

## Referencias

- Agente acionado: `agents/briefing/interaction-designer.md`.
- Skill de metodo: `skills/interaction-inventory-method/SKILL.md`.
- Doutrina de estados: `_core/DESIGN_PORTAL/core/INTERFACE_CRAFT_CANON.md` §5.
- Voz: `core/brand/04-brand-voice.md` (via `/brand-voice`).
- Consumidores: `lens-05-experience` (primaria), `lens-29-content`, `lens-06-ui-macro`, `art-director` (L2), `content-writing-protocol` (F1).
- Schema: `schemas/core/interaction-inventory-artifact-schema.md`. Templates: `templates/core/interaction-inventory-*.md`.

ARGUMENTS: $ARGUMENTS
