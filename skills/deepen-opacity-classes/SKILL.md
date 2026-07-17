---
name: deepen-opacity-classes
description: Skill protocolar canonica (v1.48.0+) do Briefing Depth Auditor — as 10 Opacity Classes (tipos de opacidade/sub-detalhamento auditaveis no briefing), a rubrica de prioridade P0/P1/P2, o formato dos decision cards (schema-first, herda os 4 invariantes de foresight-presentation), o mapa de fronteiras vs foresight/radar/resolver/DAG/product-vision, e a regra de deferral ao DAG (decisao de dono de produto vs eixo de modelagem). Consumida internamente por briefing-deepen. NAO invocavel diretamente.
argument-hint: ""
allowed-tools: [Read]
non_user_invocable: true
protocol_skill_role: internal_canonical_reference
---

# /deepen-opacity-classes — Taxonomia Canonica de Opacidade do Briefing

## Contexto

Esta skill declara **o que** o `briefing-deepen` procura no briefing e **como** ele apresenta o que encontra. E o protocolo de referencia consumido internamente pelo agente antes de construir o mapa de opacidade e os decision cards. O operador interage via `/deepen`.

## Filosofia

Um briefing pode estar **completo em cobertura** (o `/radar` diz que todas as dimensoes de Onda 0 estao presentes) e ainda assim estar **raso em profundidade**: a jornada esta mencionada mas nao narrada, a regra de dominio esta enunciada mas vaga, o pipeline esta nomeado mas sem estagios, e — o mais caro — uma decisao de produto esta **implicitamente aberta**, esperando que alguem a decida. Se essa decisao chega aberta na modelagem, cada onda assume um caminho e propaga a suposicao; corrigir depois custa uma cascata de re-modelagem.

O `/deepen` fecha isso ANTES da modelagem: encontra a opacidade, forca a decisao de dono de produto ao human-gate agora, e escreve o detalhamento — para que a lente de modelagem correspondente receba a decisao tomada e apenas a **lapide**.

**Nao e foresight.** Foresight adiciona o que nao existe (expansao). Deepening detalha o que existe (aprofundamento). O litmus test esta na Secao 4 (classe 4) e no mapa de fronteiras (Secao 6).

## 1. As 10 Opacity Classes

Cada finding do mapa de opacidade pertence a exatamente uma classe. Cada classe tem heuristica de deteccao + rubrica de prioridade.

### Classe 1 — `undecided-product-decision` (a mais importante)
**O que e:** uma decisao de DONO DE PRODUTO implicitamente aberta no briefing — o texto pressupoe uma escolha ("o produto faz X") mas nao a crava, ou apresenta duas leituras plausiveis sem decidir entre elas.
**Heuristica:** procurar (a) alternativas nao-resolvidas ("pode ser self-serve ou assistido", "talvez com aprovacao"); (b) pressuposicoes silenciosas que mudam o produto se forem o contrario (um limite, um default, uma permissao, um modelo de cobranca, um grau de automacao); (c) termos que escondem uma bifurcacao ("gerenciar", "processar", "notificar" — como? sincrono? quem dispara?).
**Prioridade:** P0 quando a decisao, se ficar aberta, faz a modelagem propagar uma suposicao cara de reverter (modelo de cobranca, tenancy, grau de autonomia, fronteira de permissao). P1/P2 quando a decisao e local e barata de mudar depois.
**Contrato:** SEMPRE vira decision card se for decisao de produto; se for eixo de modelagem, defere ao DAG (Secao 5).

### Classe 2 — `undetailed-journey`
**O que e:** jornada/fluxo de usuario mencionado mas nao narrado passo a passo (entrada, passos, ramificacoes, saida, o que o usuario ve/faz em cada ponto).
**Heuristica:** uma jornada citada por nome ("onboarding", "checkout", "aprovacao") sem os passos; um verbo de fluxo sem o antes/depois.
**Prioridade:** P0 se e jornada de caminho critico do produto; P1 secundaria; P2 marginal.

### Classe 3 — `opaque-domain-rule`
**O que e:** regra de negocio/dominio enunciada de forma vaga — sem a condicao, o efeito, ou os casos-limite que a tornam implementavel.
**Heuristica:** "o sistema valida X" (com que criterio?), "aplica desconto" (qual regra?), "so pode se Y" (Y definido?).
**Prioridade:** P0 se a regra governa dinheiro/acesso/integridade; senao P1/P2.

### Classe 4 — `implied-capability-gap`
**O que e:** uma capacidade **implicada-e-exigida** pelo que ja esta escrito, mas nao declarada — se ela nao existir, o que JA esta no briefing quebra.
**Litmus test (a fronteira com foresight):** *"se isto nao existir, o que JA esta escrito quebra?"* — SIM = deepen (ex.: "login com email" implica reset de senha e verificacao de email); NAO, apenas enriqueceria = foresight (ex.: "login social" e uma adicao, nao uma exigencia do que ja existe).
**Prioridade:** P0 se o que quebra e caminho critico; senao P1/P2.

### Classe 5 — `undetailed-pipeline`
**O que e:** um pipeline/processamento nomeado sem os estagios (ingest -> transform -> output), sem o que aciona, sem o que produz.
**Heuristica:** "pipeline de dados", "processamento de imagens", "fluxo de aprovacao" citados sem estagios.
**Prioridade:** P1 tipico; P0 se e o core do produto.

### Classe 6 — `unspecified-actor-boundary`
**O que e:** um ator/persona citado sem a fronteira do que ele pode e nao pode fazer (permissoes, escopo, o que ve).
**Heuristica:** "admin", "usuario", "operador", "parceiro" citados sem a matriz de capacidade.
**Prioridade:** P0 se ha dado sensivel/multi-tenant/dinheiro no meio; senao P1.

### Classe 7 — `vague-quantifier`
**O que e:** quantificador vago onde um numero/faixa muda a decisao de arquitetura ("muitos usuarios", "rapido", "grandes arquivos", "varios idiomas").
**Heuristica:** adjetivos de escala/tempo/tamanho sem grandeza; NFR implicado sem alvo.
**Prioridade:** P1 tipico; P0 se dobra a arquitetura (escala, latencia, volume).

### Classe 8 — `unnamed-state-lifecycle`
**O que e:** uma entidade com ciclo de vida implicito mas sem os estados nomeados e as transicoes (o que pode ir de onde para onde, o que dispara).
**Heuristica:** "pedido", "assinatura", "documento", "ticket" com verbos de mudanca ("cancelar", "aprovar", "expirar") mas sem a maquina de estados.
**Prioridade:** P1 tipico; P0 se governa dinheiro/compliance.

### Classe 9 — `silent-edge-case`
**O que e:** um edge case DENTRO de um fluxo JA declarado que o briefing nao trata (o que acontece quando falha, quando esta vazio, quando concorre, quando o ator desiste no meio). Distingue-se do foresight-vertical: aqui o fluxo JA existe e so falta o galho de excecao; foresight adicionaria um fluxo novo.
**Heuristica:** para cada jornada/regra declarada, perguntar o caminho-triste correspondente.
**Prioridade:** P0 se o caminho-feliz declarado corrompe estado sem o tratamento; senao P1/P2.

### Classe 10 — `cross-substrate-opacity`
**O que e:** o briefing esta **raso em relacao a um substrato core/ canonizado** — o `core/architecture-vision/` (ou harness/system-planes/data-vision/devops/security) descreve uma decisao/fronteira que o briefing menciona so de passagem, sem a narrativa de produto que a justifica. NAO e contradicao (isso e do resolver) — e ausencia de profundidade no lado do briefing.
**Heuristica:** cruzar cada substrato canonizado com a secao correspondente do briefing; onde o substrato e denso e o briefing e uma frase, ha opacidade cross-substrate.
**Prioridade:** P1 tipico; P0 quando a decisao de produto por tras da fronteira tecnica esta implicita.
**Nota:** so funciona plenamente na passada canonica (apos a familia transversal).

## 2. Rubrica de prioridade

- **P0** — decidir/detalhar AGORA e mais barato: (a) a modelagem propagaria uma suposicao cara de reverter, OU (b) o caminho-feliz declarado corrompe estado/dinheiro/acesso sem o tratamento, OU (c) toca tenancy/cobranca/autonomia/permissao/compliance. **Hard human-gate** quando e decisao de produto.
- **P1** — importante, mas local e reversivel; default destacado ("captura, nao pergunta") — o agente propoe a leitura mais defensavel e o operador confirma ou ajusta.
- **P2** — polimento; registrado no mapa, default aplicado, sem forcar a atencao do operador.

## 3. Formato dos decision cards (schema-first)

Herda os **4 invariantes de `foresight-presentation`** (schema-first, baixa verbosidade, multi-lente contextual, forma emergente). Diferenca central: o card do deepen frequentemente **pede uma decisao** (nao so apresenta uma sugestao) — entao carrega **opcoes + recomendacao + custo-de-decidir-depois**.

Arquetipo de forma (repertorio, nao template — conteudo emerge do briefing):

```
### D1 — {titulo da opacidade} [undecided-product-decision | P0]

Onde: secao "{secao}" — "{trecho citado, curto}".
Opacidade: {uma frase — o que esta implicito/raso e por que importa}.
Decisao aberta: {a pergunta de produto que precisa de resposta}.
Opcoes:
  (a) {opcao A} — {consequencia curta}.
  (b) {opcao B} — {consequencia curta}.
  (c) {opcao C, se houver}.
Recomendacao: (b) — {racional ancorado em sinal do briefing}.
Custo de decidir depois: {o que a modelagem propaga errado se ficar aberto}.
Angulos: · {Dominio/Ator/Fluxo/Risco — 2 a 4, so os que servem}.
```

- **P0 (decisao de produto):** hard gate — o agente NAO aplica default; espera a escolha do operador. Cards P0 sao **batchable** (apresentar em lote, decidir em lote).
- **P1/P2:** default destacado — o agente marca a recomendacao como escolha provisoria e segue; o operador pode reverter. Nunca trava.
- Para findings que sao **detalhamento sem decisao aberta** (ex.: classe 2/5/8 sem bifurcacao de produto), o card vira uma **proposta de detalhamento** (o agente propoe a narrativa; o operador aprova/ajusta) — mesmo formato, sem a linha "Opcoes/Decisao aberta".

## 4. Composicao do detalhamento + entrega ao ingest

Apos as decisoes, o agente **compoe prosa narrativa** por item resolvido (postura GDD — vocabulario canonico, nomes ubiquos em negrito), ancorada a secao afetada. Entrega essa prosa ao `briefing-ingest` (nunca escreve o corpo do briefing diretamente). O ingest aplica a **Sistematizacao Preview** (segundo human-gate) e escreve, incrementando `iteration_count`. O agente atualiza apenas o frontmatter `depth_audit`.

## 5. Regra de deferral ao DAG (fronteira com a modelagem)

Nem toda decisao aberta e do dono de produto. Antes de abrir um card da classe 1, o agente cruza a decisao candidata com `_core/DECISION_AXES_BY_LENS.md`:

- **Casa com um eixo de DAG de alguma lente** (ex.: "que estrategia de cache?", "SQL ou NoSQL?", "que estilo de API?") = **eixo de MODELAGEM**. NAO vira card. Registrar em `deferred_axes[]` (com a lente/onda alvo) e informar o operador: "esta decisao e um eixo da Onda N — sera decidida no DAG, nao aqui".
- **Nao casa com nenhum eixo — e uma decisao sobre O QUE o produto faz/e** (self-serve vs assistido; free tem limite de X ou Y; esse ator pode Z) = **decisao de DONO DE PRODUTO**. Vira card, human-gate.

Litmus: se a lente daquela onda EXISTE para tomar essa decisao, defira; se e uma escolha de produto que a lente vai apenas MODELAR, capture agora.

## 6. Mapa de fronteiras (nao duplicar)

| Vizinho | O que e dele | O que e do `/deepen` |
|---------|--------------|----------------------|
| `/foresight` | expandir com dominios/atores/superficies/features NOVAS (o que nao existe) | detalhar o que JA existe; capacidade implicada-e-exigida (litmus classe 4) |
| `/completeness-audit` (v1.56.0+) | achar o **essencial-mas-AUSENTE** num **substrato** (default `core/product-vision/`; tambem o briefing) + elicitar requisitos latentes, escrevendo no registro do alvo e materializando em `core/completeness-audit/` (rodadas datadas) | detalhar a profundidade do que JA existe **no briefing** (litmus 'quebra o que ja esta escrito'), escrevendo no briefing via `briefing-ingest`. Complementares: Deepen = profundidade do briefing; completeness-audit = omissao essencial em substrato |
| `/radar` | cobertura (dimensoes de Onda 0 presentes?) + drift Brain x core/ (read-only) | profundidade (o que esta presente esta detalhado o suficiente?) |
| `briefing-resolver` | contradicao/ambiguidade/nomenclatura (conflito interno) | opacidade/sub-detalhamento (ausencia de profundidade — nao conflito) |
| DAG (decision-axes-gate) | eixos de MODELAGEM por onda (escolhas tecnicas que a lente decide) | decisoes de DONO DE PRODUTO (o que o produto faz/e); defere eixos de modelagem via Secao 5 |
| product-vision / os posture designers | escrever a visao / a postura transversal (produto, arquitetura, harness, planes, dados, entrega, seguranca) | auditar se o BRIEFING absorveu profundidade suficiente deles (classe 10) |

## 7. Anti-padroes operacionais

- **Abrir card de expansao** (feature nova) — isso e foresight; deepen so aprofunda o existente.
- **Abrir card de eixo de modelagem** — deve deferir ao DAG (Secao 5); nao pre-empta a lente.
- **Reportar contradicao como opacidade** — contradicao e do resolver.
- **Escrever no corpo do briefing sem passar pelo ingest** — o ingest e o unico caminho de escrita (+ sua Preview).
- **Forcar decisao P1/P2 ao human-gate** — so P0 (decisao de produto) trava; P1/P2 tem default.
- **Silenciar um gap P0** — um P0 aberto que o operador adia continua no `depth_audit.open_p0` e re-emerge na proxima rodada + no `/readiness`.
- **Inventar decisao sem lastro** — toda opacidade cita o trecho do briefing que a origina.
- **Exaustao** — mais de ~4 angulos por card; listar toda micro-opacidade P2 como se fosse P0.

## 8. Referencias

- `agents/briefing/briefing-deepen.md` (o agente consumidor).
- `skills/foresight-presentation/SKILL.md` (os 4 invariantes de apresentacao herdados).
- `_core/PRODUCT_TAXONOMY_GLOSSARY.md` (vocabulario GDD).
- `_core/DECISION_AXES_BY_LENS.md` (eixos de DAG — regra de deferral).
- `skills/ingest/SKILL.md` (caminho de escrita no briefing).

## Versionamento

| Versao | Data | Mudancas |
|--------|------|----------|
| 1.0.0 | 2026-07-14 | Skill introduzida em v1.48.0. 10 Opacity Classes + rubrica P0/P1/P2 + formato dos decision cards + regra de deferral ao DAG + mapa de fronteiras. Consumida internamente por briefing-deepen. |
