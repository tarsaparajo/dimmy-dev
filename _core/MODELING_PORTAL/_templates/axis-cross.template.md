---
type: lens_portal_axis_cross
lens_number: {NN}                                  # 01..31
lens_slug: "{slug-da-lente}"                       # ex.: domain, requirements, data
portal_version: "1.0.0"                            # semver proprio do portal (F5)
last_updated_at: "{ISO-8601}"
plugin_introduced_at: "1.11.0"
plugin_compatible_since: "1.11.0"
---

# Portal Axis-Cross — Lente {NN}: {Nome Humano da Lente}

**Tipo:** Documento canonico — impacto da combinacao dos eixos do DAG.
**Consumidor primario:** agente da lente (passo 4.6) + `decision-axes-gate` (pre-validacao opcional via gate de combinacao anti-padrao precoce).
**Consumidores secundarios:** wave-reviewer (categoria `lens_portal_compliance`).
**Companheiro:** `_core/MODELING_PORTAL/lens-{NN}-{slug}/taxonomy.md`.

---

## Filosofia

Eixos do DAG nao existem isoladamente — eles se combinam. Algumas combinacoes sao **arquetipicas** (coerentes e recomendadas por contexto); outras sao **anti-padroes cruzados** (parecem ok individualmente mas geram conflito); outras sao **formalmente invalidas** (impossiveis em combinacao).

Este documento mapeia o **espaco de combinacao** dos eixos desta lente — sob forma de arquetipos canonicos (F2), anti-padroes (combinacoes de alto risco), conexoes com lentes irmas intra-onda (F3), sinais de lente prematura (F4), e regras de combinacao invalida.

---

## Eixos consumidos

Lista dos eixos do `_core/DECISION_AXES_BY_LENS.md` desta lente (referenciados aqui para ancorar combinacoes):

| Eixo | Opcoes canonicas |
|------|------------------|
| **{nome-do-eixo-1}** | opcao A / opcao B / opcao C / ... |
| **{nome-do-eixo-2}** | ... |
| ... | ... |

**Fonte canonica das opcoes:** `_core/DECISION_AXES_BY_LENS.md` secao da lente {NN}. Atualizar este bloco quando o catalogo canonico mudar.

---

## Arquetipos canonicos de produto (F2)

Arquetipos sao **combinacoes tipicas** dos eixos desta lente associadas a um contexto de produto. Reduzem a complexidade cognitiva (em vez de enumerar 2^N combinacoes, declarar combinacoes que aparecem em projetos reais).

### Arquetipo 1 — {Nome do Arquetipo}

**Contexto tipico:** [descricao do tipo de produto que tipicamente cai aqui]

**Combinacao base dos eixos:**
- {eixo-1}: opcao X
- {eixo-2}: opcao Y
- {eixo-3}: opcao Z
- (...)

**Racional:** [por que esta combinacao faz sentido neste contexto]

**Trade-offs:**
- Trade-off A
- Trade-off B

**Praticas recomendadas:** (referencia cruzada para `taxonomy.md`)
- **Pratica X** (do taxonomy.md secao "Praticas recomendadas")
- **Pratica Y** (idem)

**Quando desviar:** [contexto em que mesmo dentro deste arquetipo vale a pena trocar uma opcao]

---

### Arquetipo 2 — {Nome}

(mesmo template — repetir para cada arquetipo canonico)

---

### Hibrido

Operador pode declarar **hibrido entre arquetipos** (ex.: "B2B SaaS early mas com componente AI-native"). Neste caso, o agente da lente apresenta a combinacao base do arquetipo dominante + delta do arquetipo secundario, e pergunta ao operador qual opcao adotar em cada eixo conflitante.

---

## Combinacoes de alto risco (anti-padroes cruzados)

Combinacoes que **parecem coerentes** isoladamente mas geram conflito sistemico em projetos reais. Estes sao detectados pelo agente da lente no passo 4.6 e sinalizados ao operador via human-gate.

### Anti-padrao cruzado 1

**Combinacao:**
- {eixo-1}: opcao X
- {eixo-2}: opcao Y

**Por que e armadilha:** [explicacao da incompatibilidade ou custo escondido]

**Sintoma observavel:** [como o problema se manifesta em produto real]

**Correcao recomendada:** [opcoes para resolver — trocar opcao do eixo X, ou trocar opcao do eixo Y, ou aceitar com mitigacao explicita]

---

### Anti-padrao cruzado 2

(mesmo template — repetir)

---

## Combinacoes com lentes da mesma onda (F3 — distribuido)

Combinacoes entre eixos **desta lente** e eixos de **lentes irmas da mesma onda** que afetam coerencia. Cada lente declara apenas a propria perspectiva (distribuido, nao duplicado).

### Conexao 1 — com `lens-NN-{slug-irma}`

**Eixo desta lente:** {nome-eixo-N}
**Eixo da lente irma:** {nome-eixo-M}

| Esta lente | Lente irma | Coerencia | Racional |
|------------|------------|-----------|----------|
| opcao A1 | opcao A2 | recomendada | ... |
| opcao A1 | opcao B2 | aceitavel | ... |
| opcao B1 | opcao A2 | anti-padrao | ... |

---

### Conexao 2 — com `lens-NN-{slug-irma-2}`

(repetir para cada lente irma intra-onda relevante)

---

## Premature detection (F4)

Sinais detectaveis no briefing + ondas anteriores de que esta lente **nao deveria estar sendo modelada ainda** neste projeto. Agente apresenta ao operador via human-gate.

### Sinal 1 — {Nome do sinal}

**Contexto detectavel:** [como o agente identifica — ex.: briefing single-tenant + sem pricing definido + sem plano de expansao]

**Por que e prematuro:** [explicacao]

**Sugestao ao operador:**
- `model_minimum`: modelar versao minima da lente focada apenas no que ja existe no briefing.
- `deferred`: adiar a lente. Operador volta quando contexto mudar.
- `forced_with_override`: forcar modelagem com override registrado em `decisions[]` + racional do operador.

**Onda em que tipicamente faz sentido voltar:** [N — apos qual evento ou marco]

---

### Sinal 2 — {Nome}

(repetir para cada sinal aplicavel)

---

## Heuristicas de combinacao

Meta-heuristicas sobre combinacoes — quando uma combinacao "pequena" virou padrao maior, quando uma combinacao parece simples mas tem custo escondido, etc.

- **Meta-heuristica 1:** declaracao curta. Quando override e legitimo.
- **Meta-heuristica 2:** ...

---

## Regras de combinacao invalida

Combinacoes **formalmente impossiveis** — devem ser bloqueadas com human-gate forte (operador pode override mas tem que registrar racional forte).

### Regra invalida 1

**Combinacao:**
- {eixo-X}: opcao A
- {eixo-Y}: opcao B

**Por que e invalida:** [explicacao tecnica ou logica — ex.: as opcoes A e B sao mutuamente exclusivas por definicao]

**Como o agente trata:**
1. PAUSAR antes de modelar.
2. Apresentar ao operador a combinacao invalida + explicacao.
3. Operador decide:
   - `revisar DAG`: voltar e ajustar uma das opcoes (recomendado).
   - `aceitar com override forte`: registrar racional detalhado em `decisions[]`. Override gera finding no wave-reviewer severidade `high`.

---

## Referencias cruzadas

- **Taxonomy desta lente:** `_core/MODELING_PORTAL/lens-{NN}-{slug}/taxonomy.md`
- **Eixos canonicos:** `_core/DECISION_AXES_BY_LENS.md` (secao da lente)
- **DAG agent (pre-validacao):** `agents/modeling/decision-axes-gate.md`
- **Agente da lente:** `agents/modeling/wave-{N}/lens-{NN}-{slug}.md`
- **Wave-reviewer (categoria lens_portal_compliance):** `agents/quality/wave-reviewer.md`

## Historico de versoes do portal

| Versao | Data | Mudancas |
|--------|------|----------|
| 1.0.0 | {ISO-8601} | Versao inicial materializada em v{plugin-version}. |
