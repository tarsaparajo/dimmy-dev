# {project_name} — Visao Arquitetural

> A camada arquitetural que cobre a visao de produto. Onde `core/product-vision/` diz **o que** o sistema faz e para quem, esta visao diz **como** ele e construido para faze-lo com robustez em producao — a topologia por bounded context, a forca de trabalho agentica, o cruzamento das 9 Harness Dimensions com os 14 Integration Planes, e a fisiologia transversal. Escrita para um arquiteto-implementador sem repertorio do dominio: ao terminar, ele conduz `/harness`, `/system-planes` e o briefing sem nenhuma pergunta de arquitetura macro. **Camada nao-vinculante upstream** — narra com conviccao, mas os pontos de congelamento sao o Architecture Gate (forma) e o Stack Gate (materia), a jusante. Toda peca de infraestrutura aparece pelo papel ubiquo; as stacks citadas vivem em `_stack-signals.md` (nao-vinculante, alimenta o Stack Gate).

{tese_arquitetural_em_3_a_4_paragrafos_curtos}

**Aforismo arquitetural:** *{aforismo}*.

O documento e um so, em seis partes continuas (§1–§{N}), mais o anexo de sinais de stack:

## [Parte 1 — Tese e Topologia](01-tese-e-topologia.md)

- **§{n} {titulo}** — {resumo de uma linha: a tese, o diagrama-mestre, a classificacao Scope, o(s) system(s) e a platform, o context map macro}.

## [Parte 2 — Territorios](02-territorios.md)

- **§{n} {titulo}** — {os bounded contexts um a um: subdomain class, ubiquitous language, aggregates, relacoes upstream/downstream + anti-corruption layers}.

## [Parte 3 — A Forca de Trabalho Agentica](03-forca-de-trabalho-agentica.md)

- **§{n} {titulo}** — {agent orchestrator vs automation orchestrator; a tabela da forca de trabalho; por agente: mandato, especificacao de system prompt, matriz agent x tools, documentos consumidos, loops, postura de raciocinio, ledger de handoffs}.

## [Parte 4 — Planes de Integracao](04-planes-de-integracao.md)

- **§{n} {titulo}** — {o fluxo mestre pelos planes ativos + transversais; por plane: habitantes, contrato de fronteira, familia de falha; matriz bounded-context x planes; linha do tempo de uma requisicao}.

## [Parte 5 — Fisiologia Transversal](05-fisiologia-transversal.md)

- **§{n} {titulo}** — {memoria; eventos & policies; guardrails em camadas; permission & control (matriz de autoridade, HITL gates); determinism boundary & CoT; trust & provenance; observabilidade; custo unitario}.

## [Parte 6 — Operacao e Falhas](06-operacao-e-falhas.md)

- **§{n} {titulo}** — {catalogo de failure modes; modos degradados; partida fria; operacao humana; evolucao sem quebra; "um turno na vida"; fechamento}.

## [Anexo — Sinais de Stack](_stack-signals.md)

Sinais de tecnologia capturados do product-vision e do operador, **nao-vinculantes** — cada sinal ligado ao papel ubiquo que instancia no corpo. Alimenta o Stack Gate (Onda 7-8); nunca decide.

## Como consumir

- **Destilacao no briefing:** `/canonize core/architecture-vision/` (idealmente junto com `core/product-vision/`).
- **Corte fino pos-briefing:** `/harness enrich` -> `/system-planes enrich` -> `/data-vision enrich` -> `/devops enrich` -> `/compliance enrich` -> `/security enrich` — consomem esta visao como insumo upstream e cortam com granularidade fina.
- **Modelagem:** Lentes 22 (Systems), 13 (Orchestration), 21 (Harness), 1 (Domain) consomem apos canonizacao.
- **Stack Gate:** consome `_stack-signals.md` como sinal nao-vinculante.
