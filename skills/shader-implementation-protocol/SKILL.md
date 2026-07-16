---
name: shader-implementation-protocol
description: Protocolo tecnico canonico de implementacao de efeitos de GPU e canvas de front-end — a ponte entre a direcao de arte narrativa de shaders/webgl/canvas (cega a stack) e o codigo real. PERMITE nomes de classe de biblioteca e resolve literais de API em runtime via MCP de docs. Consumido por impl-frontend e impl-executor quando a task carrega shader/canvas. Cobre objeto 3D heroi, campo de particulas/distorcao, texture overlays, carregamento e preloader, gating por capacidade de device, fallback estatico gracioso, budgets e acessibilidade.
non_user_invocable: true
protocol_skill_role: internal_canonical_reference
---

# Shader Implementation Protocol — GPU e Canvas na Implementacao

## Proposito e fronteira

Este e o lugar onde os efeitos de GPU e canvas viram tecnica concreta. Os catalogos do `_core/DESIGN_PORTAL/` descrevem `webgl-hero-object`, `webgl-particle-distortion` e `canvas-texture-overlays` em nivel de capacidade (cegos a stack); a art-direction narra a intencao ("campo de particulas ambiente atras da tipografia, reagindo sutilmente ao cursor"). Este protocolo traduz a intencao em codigo, e AQUI classes de biblioteca (WebGL wrapper, 3D scene library, GPU rendering framework) sao permitidas.

Como o protocolo de animacao, e **agnostico de literais de API**: nomeia as CLASSES de ferramenta e a doutrina; os literais concretos e atuais sao resolvidos em runtime via MCP de docs (Context7, fallback web). Consumido por `impl-frontend` e `impl-executor` quando a task toca uma secao com shader/canvas canonizado OU quando `task.frontend_task_details.graphics_class` in `[canvas_2d, webgl_shader, scene_3d]` (v1.51.0+). O contrato de fidelidade e o mesmo do protocolo de animacao: o resultado inegociavel e perseguido; simplificar sem ADR e finding.

---

## Resolucao de stack — ADR congelado primeiro (v1.51.0+)

A escolha da tecnologia de renderizacao (Canvas 2D vs WebGL raw vs cena 3D) e da autoria de shader nao e improvisada na implementacao: e um eixo de decisao da Lente 7 (`Rendering technology`, `Shader authoring approach` — v1.51.0+) congelado como ADR no **Stack Gate** (Fase 2 da Lente 7). A ordem canonica:

1. **Ler o ADR de Stack Gate primeiro.** A task carrega `frontend_task_details.stack_adr_ref` — o ADR que nomeia a tecnologia congelada (o wrapper WebGL, a scene library 3D, o approach de shader) e o fallback estatico obrigatorio para device-capability gating. Esse ADR e a fonte da verdade da CLASSE e da lib.
2. **Context7 resolve os literais DA lib congelada.** Conhecida a lib pelo ADR, o agente consulta a documentacao mais atual via Context7 (fallback web) para a API vigente.
3. **Fallback documentado.** Sem ADR congelado, o agente escolhe pela doutrina abaixo e registra a escolha como candidata a ADR-local — nunca silenciosa. Dado o custo da fronteira grafica, a ausencia de ADR e sinal de que o Stack Gate deveria ter congelado a decisao.

---

## Os padroes e sua doutrina

**Objeto 3D heroi (`webgl-hero-object`).** Uma cena tridimensional com um objeto no centro de gravidade. Doutrina: o objeto justifica o palco — WebGL e o recurso mais caro; sem objeto que mereca, e desperdicio. A cena tem um plano de carregamento honesto (o objeto nao aparece instantaneo; o preloader ou um estado de baixa fidelidade cobre a chegada). A interatividade (girar, aproximar, reagir) acrescenta sentido, nao so espetaculo.

**Campo de particulas / distorcao (`webgl-particle-distortion`).** Superficie viva em GPU — particulas, ruido, distorcao de imagem, reacao a cursor/scroll. Doutrina: pode ser ambiente (presente sem dominar); a distorcao sobre texto que precisa ser lido e dosada para nao virar esforco; o efeito ancora na mensagem (superficie que responde reforca "produto que responde"), nunca e tecnologia pela tecnologia.

**Texture overlays em canvas (`canvas-texture-overlays`).** Halftone, grain, textura — pos-processamento 2D que da caracter analogico sem WebGL completo. Doutrina: o de menor custo dos efeitos de superficie; quando estatico e quase gratuito; quando animado (grain que cintila) entra na disciplina de degradacao; nunca compromete o contraste/legibilidade do conteudo por baixo.

---

## Carregamento e preloader

- **Assets pesados carregam progressivamente.** Geometria, texturas e shaders nao bloqueiam a primeira pintura; a pagina entrega um estado utilizavel enquanto o efeito chega.
- **O preloader (quando existe) cobre a chegada** do efeito pesado — e a ligacao natural com o arquetipo `preloader-transitions-morphs`. A saida do preloader inaugura a cena.
- **Estado de baixa fidelidade primeiro:** um poster/imagem estatica ou uma versao simplificada aparece antes da cena completa, evitando o buraco visual.

---

## Gating por capacidade de device e fallback gracioso (invariante)

Nem todo dispositivo aguenta GPU pesada. O protocolo exige:

- **Deteccao de capacidade:** detectar suporte a WebGL e o nivel aproximado de capacidade do device antes de instanciar a cena pesada.
- **Fallback estatico gracioso:** onde a GPU nao aguenta (ou o suporte falta), a secao mostra um estado estatico fiel — uma imagem que representa a cena, o texto sobre um fundo solido derivado da marca. O fallback NAO e um buraco; e uma versao digna do mesmo conteudo. Este fallback estatico e frequentemente o MESMO ativo do modo placeholder da art-direction.
- **Degradacao por prefers-reduced-motion:** shaders animados param ou viram estaticos; a intencao de degradacao vem da art-direction.

A ausencia de fallback estatico e finding bloqueante — um efeito de GPU sem plano B exclui parte do publico.

---

## Budgets (invariantes)

- **Custo de GPU continuo cabe no orcamento** do device-alvo mais modesto do publico. Um campo pesado rodando o tempo todo drena bateria e engasga; medir consumo, nao presumir.
- **Pausar fora do viewport:** o efeito nao renderiza quando a secao nao esta visivel.
- **Resolucao adaptativa:** reduzir a resolucao de render em devices fracos antes de desligar por completo.
- **Memoria:** liberar contextos, texturas e geometrias na desmontagem — vazamento de contexto WebGL trava a aba.

---

## Acessibilidade

- O efeito nunca carrega informacao essencial que so exista nele (quem nao ve o shader nao perde conteudo).
- Contraste do conteudo sobre o efeito permanece legivel em todos os estados do shader (nao so no frame inicial).
- `prefers-reduced-motion` e respeitado; movimento vestibular agressivo tem caminho de desligamento.

---

## Anti-padroes

- **O WebGL decorativo:** efeito de GPU sem objeto/mensagem que o justifique — o recurso mais caro gasto no vazio.
- **O sem-fallback:** cena pesada sem estado estatico para quem nao aguenta.
- **A distorcao ilegivel:** shader sobre texto que precisa ser lido, mal dosado.
- **O vazamento de contexto:** nao liberar recursos de GPU na desmontagem.
- **O sempre-ligado:** renderizar fora do viewport, drenando bateria.
- **O literal de API hardcoded:** fixar sintaxe de lib no protocolo em vez de resolver em runtime.

---

## Entrega

Este protocolo nao materializa artefato — e consumido como contexto por `impl-frontend`/`impl-executor`. O codigo de shader/canvas vive em `{slug}-app/`. A conformidade com a fidelidade e verificada por `impl-reviewer` (finding `art_direction_fidelity_gap`).
