---
description: "Auditor agnostico de Strategic Mapping (v1.17.0+) — audita SM contra os 4 invariantes da abstracao estrategica (vocabulario canonico, prosa densa, trade-offs explicitos, ancoragem em definicoes). Output: findings com severidade + sugestoes acionaveis. Consumida internamente por strategic-mapper no Passo 9 (pre-criacao) e disparavel por /plugin-coherence-check em auditoria E2E. Paralela a foresight-presentation."
argument-hint: ""
allowed-tools:
  - Read
  - Glob
  - Grep
non_user_invocable: true
protocol_skill_role: internal_canonical_reference
---

# /strategic-abstraction-audit — Auditor Agnostico de Strategic Mapping

## Contexto

Esta skill declara o **protocolo de auditoria estrutural** de Strategic Mapping (SM) contra os 4 invariantes canonicos. Foi introduzida em **v1.17.0** como skill de referencia interna consumida por:

1. `strategic-mapper` no Passo 9 (auditoria pre-criacao da proposta).
2. `/plugin-coherence-check` em auditoria E2E (futuras categorias `strategic_mapping_*`).

**Nao invocavel diretamente pelo operador.** Auditoria estrutural agnostica — agente audita SM existente ou proposta sem conhecer dominio especifico do mapping.

Paralela a `foresight-presentation`: skill doutrinaria que **agentes consultam internamente** para calibrar comportamento. Aqui calibra deteccao de violacoes; la calibra apresentacao de sugestoes.

## Filosofia

Auditoria estrutural agnostica significa: agente NAO julga **conteudo estrategico** (essa decisao e humana — `P1: Aprovacao humana como autoridade final`). Agente julga **estrutura epistemologica** — vocabulario, densidade textual, simetria de trade-offs, ancoragem semantica.

Findings sao acionaveis — cada um aponta para invariante violado + sugestao concreta de correcao. Operador decide se corrigir ou justificar override.

## Modos de operacao

### Modo 1 — Pre-creation (consumido por `strategic-mapper` Passo 9)

Auditoria sobre **proposta** confirmada (antes de escrever arquivos no filesystem). Avalia:

1. **Vocabulario nao-canonico (preview):** slug do mapping ou slugs das subpastas tematicas usam nome cunhado ad-hoc quando mercado tem nome consolidado?
2. **Bullets como espinha (preview):** estrutura proposta sugere secoes com bullets como espinha (ex.: subpasta "vantagens" sem subpasta "desvantagens")?
3. **Vantagens sem desvantagens (preview):** subpastas previstas sao todas "analise de opcao" sem expor trade-offs simetricos no plano?
4. **Termos sem definicao (preview):** termos nao-triviais ja aparecem em `--topic` ou no slug sem `_definitions/` planejada para crescer?

Output: findings em saida estruturada. Se algum `high`, `strategic-mapper` re-apresenta warning ao operador.

### Modo 2 — Post-creation (consumido por `/plugin-coherence-check --full` em auditoria E2E)

Auditoria sobre **arquivos existentes** em `_strategic/<slug>/`. Avalia:

1. **Vocabulario nao-canonico (deteccao):** grep contra catalogo de termos canonicos consolidados (DDD, TAM, JTBD, etc.) — falta de termo canonico em mapping que claramente toca o dominio?
2. **Bullets como espinha (deteccao):** analise textual — secoes com >50% conteudo em bullets soltos.
3. **Vantagens sem desvantagens (deteccao):** secoes com palavras "vantagens" / "advantages" / "benefits" sem palavras reciprocas "desvantagens" / "disadvantages" / "trade-offs" / "drawbacks".
4. **Termos sem definicao (deteccao):** termos do catalogo canonico mencionados sem ancoragem em `_definitions/{termo}.md`.

Output: findings com severidade + sugestoes acionaveis. Operador roda `/strategic-def` para corrigir invariante 4, edita manualmente para invariantes 1-3.

## Catalogo de findings

### Finding 1 — `strategic_vocabulary_drift`

**Invariante violado:** 1 (vocabulario canonico de mercado prevalece).

**Severidade:**

- `high`: termo central do mapping (no slug ou no titulo principal) usa nome cunhado quando mercado tem nome consolidado.
- `medium`: termo recorrente no mapping (3+ ocorrencias) usa nome cunhado.
- `low`: termo isolado (1-2 ocorrencias) usa nome cunhado.

**Sugestao acionavel:** "Substituir `<termo-cunhado>` por `<termo-canonico>` (fonte: `<referencia>`). Para preservar nome do operador como alias, adicionar em `_definitions/<termo-canonico>.md#aliases`."

### Finding 2 — `strategic_bullet_as_spine`

**Invariante violado:** 2 (prosa densa, nao bullets soltos).

**Severidade:**

- `high`: secao com >70% conteudo em bullets.
- `medium`: secao com 50-70% conteudo em bullets.
- `low`: secao com 30-50% conteudo em bullets (limite cinzento — operador decide).

**Heuristica de deteccao:**

```
- Contar linhas com markdown bullets (`- `, `* `, `+ `).
- Contar linhas com prosa (paragrafo, frase fora de bullet).
- Razao bullets / (bullets + prosa) > 0.5 -> finding.
```

**Sugestao acionavel:** "Refatorar secao `<nome-secao>` transformando bullets em paragrafo analitico que relaciona os pontos. Manter bullets onde genuinamente enumeram entidades discretas (atores, opcoes finitas A/B/C)."

### Finding 3 — `strategic_one_sided_trade_off`

**Invariante violado:** 3 (trade-offs explicitos).

**Severidade:**

- `high`: opcao analisada com vantagens listadas + sem qualquer mencao a desvantagens.
- `medium`: opcao analisada com 4+ vantagens vs 1 desvantagem (razao 4:1 ou maior).
- `low`: opcao analisada com 3 vantagens vs 1 desvantagem (razao 3:1 — limite cinzento).

**Heuristica de deteccao:**

```
- Detectar blocos de analise de opcao (titulo "### Opcao X", "### <Nome>", etc.).
- Procurar palavras-chave: "vantagens", "advantages", "benefits", "pros", "ganhos".
- Procurar palavras-chave reciprocas: "desvantagens", "disadvantages", "trade-offs", "drawbacks", "cons", "custos".
- Se palavras-chave de um lado ausentes: finding.
- Se ambos presentes mas razao > 3:1: finding com severidade media.
```

**Sugestao acionavel:** "Adicionar bloco `Desvantagens:` em `<bloco-de-analise>` listando custos concretos. Decisao estrategica e ato de escolher trade-off — assimetria de analise revela enviesamento."

### Finding 4 — `strategic_unanchored_term`

**Invariante violado:** 4 (ancoragem em definicoes).

**Severidade:**

- `high`: termo central do mapping (recorrente >5x) sem arquivo em `_definitions/<termo-slug>.md`.
- `medium`: termo recorrente (3-5x) sem ancoragem.
- `low`: termo isolado (2x) sem ancoragem.

**Heuristica de deteccao:**

```
- Carregar catalogo de termos canonicos (DDD, TAM, JTBD, Strangler Fig, ...).
- Carregar catalogo de termos cunhados do projeto (do briefing GDD).
- Grep no mapping inteiro contando ocorrencias por termo.
- Para cada termo recorrente: verificar existencia de _definitions/<termo-slug>.md.
- Ausencia + recorrencia >= threshold -> finding.
```

**Sugestao acionavel:** "Termo `<termo>` mencionado `<N>` vezes no mapping sem arquivo de definicao. Rodar `/strategic-def <slug-mapping> <termo>` para ancorar. Substituir mencoes no mapping pela forma `[<termo>](_definitions/<termo-slug>.md)`."

### Finding 5 — `strategic_orphan_definition`

**Invariante violado:** 4 (ancoragem em definicoes) — caso reverso.

**Severidade:** `low` (limpeza, nao critico).

**Heuristica de deteccao:**

```
- Listar arquivos em _definitions/*.md.
- Grep cada termo no mapping inteiro (README + subpastas tematicas).
- Termo sem nenhuma referencia direta -> finding.
```

**Sugestao acionavel:** "Definicao `<termo-slug>.md` existe mas nao e referenciada em nenhum arquivo do mapping. Considerar: (a) referenciar em arquivo apropriado; (b) remover definicao orfa."

### Finding 6 — `strategic_definition_too_long`

**Invariante violado:** 4 (densidade controlada da definicao).

**Severidade:** `medium` (qualidade epistemologica).

**Heuristica de deteccao:**

```
- Ler cada arquivo em _definitions/*.md.
- Contar paragrafos de conteudo (excluindo frontmatter + titulo + cross-references).
- > 5 paragrafos: finding.
```

**Sugestao acionavel:** "Definicao de `<termo>` tem `<N>` paragrafos — excede densidade canonica (1-3 paragrafos). Provavelmente mistura definicao com analise. Mover analise para subpasta tematica do mapping; preservar somente definicao formal densa em `_definitions/`."

### Finding 7 — `strategic_missing_definitions_folder`

**Invariante violado:** Tripartite obrigatoria (`_definitions/` reservada).

**Severidade:** `high` (estrutura canonica quebrada).

**Heuristica de deteccao:**

```
- Verificar `_strategic/<slug>/_definitions/` existe.
- Ausente: finding.
```

**Sugestao acionavel:** "Pasta `_definitions/` ausente em `_strategic/<slug>/`. Strategic Mapping exige tripartite canonica (README + subpastas tematicas + `_definitions/`). Criar `_strategic/<slug>/_definitions/.gitkeep` para reservar mesmo sem definicoes ainda."

## Estrutura do output (saida estruturada)

```yaml
strategic_abstraction_audit:
  ran_at: "<ISO-8601>"
  mode: pre_creation | post_creation
  target:
    slug: <slug-mapping>
    path: _strategic/<slug-mapping>/   # null em pre_creation (proposta ainda nao escrita)
  findings:
    strategic_vocabulary_drift: []
    strategic_bullet_as_spine: []
    strategic_one_sided_trade_off: []
    strategic_unanchored_term: []
    strategic_orphan_definition: []
    strategic_definition_too_long: []
    strategic_missing_definitions_folder: []
  totals:
    by_category: { ... }
    high: <integer>
    medium: <integer>
    low: <integer>
  overall_assessment: clean | minor_drift | structural_drift | critical_violation
  recommended_actions: []
```

Cada finding individual carrega:

```yaml
- category: <nome-finding>
  severity: high | medium | low
  location:
    file: <path-relativo>
    section: <nome-secao> | null
    line_range: [<start>, <end>] | null
  description: <descricao curta do problema>
  evidence: <trecho ou contagem>
  suggestion: <acao acionavel>
```

## Heuristicas de calibracao por modo

### Modo pre_creation

- Operador ainda nao escreveu nada — auditoria opera sobre **proposta YAML** do `strategic-mapper`.
- Severidade `low` raramente acionavel (proposta ainda e abstrata).
- Foco em findings 1 (vocabulario), 3 (planejamento simetrico), 7 (`_definitions/` planejada).
- Findings 2, 4, 5, 6 sao detectaveis somente em modo post_creation (conteudo real escrito).

### Modo post_creation

- Auditoria opera sobre **arquivos no filesystem**.
- Findings 1-7 todos acionaveis.
- Heuristicas de contagem (bullets vs prosa, razao vantagens/desvantagens, ocorrencias por termo) usam analise textual.
- Quando ambiguidade (limite cinzento de severidade), agente prefere severidade menor — operador decide se escalar.

## Limites da auditoria agnostica

A skill **NAO** audita:

- **Conteudo estrategico:** se mapping aponta para concorrente real / ficticio, se trade-off declarado e realista, se opcao escolhida vai funcionar. Decisao humana.
- **Profundidade analitica:** se 3 paragrafos sao "suficientes" para o dominio mapeado. Decisao humana.
- **Coerencia com briefing:** se mapping reflete corretamente o produto declarado. Outras skills cuidam (`/radar`, `/wave-review`).
- **Prioridade:** qual finding corrigir primeiro. Operador decide com base em contexto do projeto.

Auditoria foca em **higiene epistemologica estrutural** — propriedades verificaveis sem julgar conteudo.

## Como os agentes consultam esta skill

`strategic-mapper` consulta no Passo 9 (auditoria pre-criacao):

1. Recebe proposta confirmada pelo operador.
2. Roda auditoria em modo `pre_creation`.
3. Se algum finding `high`: re-apresenta warning ao operador antes de escrever arquivos.
4. Se operador insiste: prossegue registrando `audit_overridden: true` no header do README.

`/plugin-coherence-check --full` (futuro — possivel integracao em v1.18.0+):

1. Roda auditoria em modo `post_creation` sobre todos `_strategic/<slug>/` com `canonical_topic: strategic_mapping`.
2. Agrega findings em relatorio de coerencia estrutural do plugin.

## Anti-padroes operacionais

- **Auditar conteudo estrategico (decisao humana).** Apenas auditar estrutura epistemologica.
- **Severidade alta em finding ambiguo.** Calibrar conservador — operador decide se escalar.
- **Findings sem sugestao acionavel.** Cada finding aponta correcao concreta.
- **Reportar todos os termos canonicos como `strategic_unanchored_term`.** Aplicar threshold de recorrencia para nao gerar finding por mencao isolada.

## Versionamento

| Versao | Data | Mudancas |
|---|---|---|
| 1.2.0 | 2026-06-02 | Mudanca canonica em v1.20.0 do plugin: heuristicas + output schema atualizam paths de `core/_strategic/<slug>/` para `_strategic/<slug>/` sibling de `core/` no repo root. Separacao semantica completa de Empirical Canonical — auditor opera apenas em SMs do path canonico v1.20.0+. Finding `strategic_missing_definitions_folder` reformulado para path canonico v1.20.0+. |
| 1.1.0 | 2026-05-31 | Mudanca canonica em v1.19.0 do plugin: heuristicas + output schema atualizam paths de `core/<slug>/` para `core/_strategic/<slug>/` (historico — realocado para `_strategic/` em v1.20.0). Finding `strategic_missing_definitions_folder` reformulado para path canonico v1.19.0+. Integracao com `/plugin-coherence-check --full` atualizada. |
| 1.0.0 | 2026-05-29 | Skill introduzida em v1.17.0 do plugin. Auditor agnostico com 7 findings canonicos (vocabulary_drift, bullet_as_spine, one_sided_trade_off, unanchored_term, orphan_definition, definition_too_long, missing_definitions_folder). 2 modos (pre_creation consumido por strategic-mapper; post_creation consumido por /plugin-coherence-check). Paralela a foresight-presentation. |
