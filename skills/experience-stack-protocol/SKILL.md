---
name: experience-stack-protocol
description: Protocolo canonico de curadoria da Experience Stack — as bibliotecas de padroes de interacao que potencializam a UI/UX (arrastar-soltar, canvas de nos, grade de dados, editor rico, paleta de comandos, virtualizacao, graficos, calendario, upload, sourcing de toasts). Le as entrelinhas do briefing/product-vision/wireframes/art-direction, mapeia cada recurso de interacao a sua biblioteca-fonte com trade-offs, evita bloat (preferir built-in do component library salvo necessidade declarada), so bibliotecas consolidadas e ativamente mantidas. Consumido pelo Stack Gate (curadoria + congelamento como ADR) e por impl-frontend (leitura do ADR). Uma visao de produto para UI/UX, cirurgica, antes de congelar a stack.
non_user_invocable: true
protocol_skill_role: internal_canonical_reference
---

# Experience Stack Protocol — Curadoria de Bibliotecas de Interacao

## Proposito e fronteira

A visao de produto e a direcao de arte descrevem UI/UX ricas — dashboards, editores, listas densas, fluxos visuais — mas a lib que materializa cada recurso de interacao nunca era classificada. O eixo "Component library choice" (Lente 7, v1.13.0+) decide a fundacao (shadcn, MUI, Mantine, Ant); o eixo "Animation library" decide o motion. Faltava a camada de **recursos de interacao**: o drag-and-drop, o canvas de nos, a grade de dados, o editor de texto rico, a paleta de comandos, a virtualizacao, os graficos, o calendario, o upload, e a origem dos toasts.

Este protocolo e a **curadoria cirurgica** dessa camada. E consumido no **Stack Gate** (Fase 2 da Lente 7) para propor, com trade-offs, a biblioteca-fonte de cada recurso que o produto exige — congelando a decisao como ADR de interaction-libraries. E uma **visao de produto para UI/UX**: le as entrelinhas do que ja foi descrito e potencializa a experiencia, sem inventar recursos que o produto nao pede.

Como os protocolos de motion/shader, e agnostico de literais de API — nomeia as bibliotecas (opcoes dos eixos v1.52.0+ da Lente 7) mas os literais concretos e atuais sao resolvidos em runtime via Context7 no ponto de implementacao.

## O inventario de recursos de interacao

Cada recurso mapeia 1:1 a um intent estrutural de wireframe (v1.52.0+) e a um eixo da Lente 7. O inventario e o contrato: **toda biblioteca escolhida mapeia a um recurso declarado**; biblioteca sem recurso no inventario e bloat.

| Recurso | Intent de wireframe | Eixo Lente 7 | Sinal que o exige |
|---|---|---|---|
| Arrastar-soltar / reordenacao / kanban | `arrastar-soltar` / `kanban` | Drag-and-drop toolkit | "reorganizar", "quadro", "arrastar entre colunas/listas", "priorizar visualmente" |
| Canvas de nos / editor de fluxo / whiteboard | `canvas-de-nos` | Node-based canvas library | "pipeline visual", "editor de fluxo", "automacao no-code", "diagrama editavel", "grafo interativo" |
| Grade de dados densa | `grade-de-dados` | Data grid library | "tabela com sort/filter/group", "planilha", "milhares de linhas", "edicao inline em grade" |
| Editor de texto rico | `editor-rico` | Rich text editor framework | "editor de documento", "comentarios formatados", "conteudo estruturado", "blocos" |
| Paleta de comandos | `paleta-de-comandos` | Command palette | "Cmd+K", "acao rapida por teclado", "app denso de produtividade" |
| Virtualizacao de listas | `lista-virtualizada` | Virtualization library | "feed infinito", "lista/tabela muito longa", "performance de render" |
| Graficos / dashboard | `grafico-area` | Charting library | "dashboard", "metricas", "series temporais", "visualizacao de dados" |
| Calendario / selecao de data | `calendario` | Date-calendar library | "agenda", "selecao de intervalo", "calendario de eventos", "agendamento" |
| Upload de arquivos | `upload-arquivos` | File upload pipeline | "arrastar para enviar", "preview de upload", "upload resumable", "envio direto pro storage" |
| Toasts / notificacoes | `toast-area` | Toast-notification sourcing | qualquer feedback nao-bloqueante — SEMPRE mapeado a uma origem |

## Ler as entrelinhas (a visao de produto para UI/UX)

O recurso raramente e nomeado explicitamente. O protocolo infere do que ja foi descrito:

- **Product-vision fala de "editor de pipeline de marketing", "montar o fluxo visualmente"** → canvas de nos. Os nos podem ser compostos de forma especifica (entrada, transformacao, saida) — a proposta descreve a composicao.
- **"Painel com muitos dados", "tabela que o usuario configura"** → grade de dados; se milhares de linhas, combinada com virtualizacao.
- **"Reorganizar", "priorizar", "quadro de tarefas"** → arrastar-soltar; se colunas, kanban.
- **"Escrever conteudo", "comentar", "documento"** → editor rico.
- **App denso, muitas acoes** → paleta de comandos potencializa a produtividade mesmo sem pedido explicito.

A regra e potencializar o que o produto pede, nunca sobrepor recurso que ele nao precisa. Toda inferencia vai ao human-gate do Stack Gate — a proposta e apresentada com racional, o operador decide.

## Doutrina anti-bloat (cirurgica)

1. **Built-in primeiro.** O default de todo recurso e o built-in do component library escolhido (shadcn/MUI/Mantine ja trazem toasts, tabelas simples, date pickers). Lib dedicada so quando o inventario declara uma **necessidade de experiencia** que o built-in nao entrega (ex.: grade com virtualizacao + edicao inline; toasts com stacking rico + promise-toasts + undo).
2. **Uma lib por recurso.** Nao acumular duas libs que fazem a mesma coisa. Se ja ha uma lib de animacao capaz do micro-drag, nao adicionar uma segunda so para reordenar uma lista pequena.
3. **Combinacao intencional.** Recursos combinam-se quando a experiencia exige (grade de dados + virtualizacao; canvas de nos + arrastar-soltar) — a proposta declara a combinacao e por que.
4. **So consolidadas e ativamente mantidas.** Bibliotecas com manutencao ativa, comunidade, releases recentes — nunca abandonware. O objetivo e robustez de longo prazo + UI/UX atual (sem cara defasada), nao a lib da moda. Verificar via Context7/web no momento do gate quando ha duvida de maturidade.
5. **Trade-off explicito.** Cada escolha carrega o trade-off (peso de bundle, curva de aprendizado, lock-in, capacidade). Ex.: uma grade full-featured e poderosa mas pesada; uma headless e leve mas exige mais montagem.

## Formato do mapa de sourcing (o que o Stack Gate congela)

Para cada recurso presente no inventario, o ADR de interaction-libraries registra:

```yaml
experience_stack:
  - recurso: string                 # ex: grade-de-dados
    intent_wireframe: string        # ex: grade-de-dados (o intent que o originou)
    fonte: string                   # a lib escolhida (opcao do eixo Lente 7) OU "built-in do component library"
    combinada_com: [string]         # outras libs quando a experiencia exige (ex: virtualizacao)
    justificativa: string           # a necessidade de experiencia declarada que justifica (ou "built-in atende")
    trade_off: string               # peso/curva/lock-in/capacidade
    maturidade: string              # sinal de consolidacao/manutencao (verificado via Context7 quando ha duvida)
```

O `impl-frontend` le esse ADR primeiro; lib fora do ADR na implementacao e escolha ad-hoc (candidata a ADR-local, mesmo padrao dos protocolos de motion/shader). Os literais de API da lib congelada sao resolvidos via Context7 no ponto de uso.

## Fronteira com o resto do plugin

- **Component library / animation library / rendering tech** (Lente 7, eixos pre-existentes + v1.51.0) decidem fundacao, motion 2D e graficos 3D — este protocolo decide os **recursos de interacao** por cima.
- **Wireframe** declara o intent estrutural (`grade-de-dados`, `canvas-de-nos`...); a Lente 7 tria; este protocolo escolhe a lib-fonte no gate.
- **Art-direction** narra a estetica dos recursos (como o canvas se ve, o ritmo do drag); este protocolo escolhe a lib que materializa — sem tocar a estetica.
- Consumido por: `agents/modeling/gate-stack/stack-gate.md` (curadoria + ADR), `agents/implementing/impl-frontend.md` (leitura do ADR).
