# Schema: Strategic Abstraction Audit Output

**Tipo:** Schema de output estruturado da skill `strategic-abstraction-audit`
**Consumidores:** `strategic-mapper` agente (consome em Passo 9 — auditoria pre-criacao), `/plugin-coherence-check --full` (integracao em Categoria Q v1.19.0+, ampliada em v1.20.0)
**Fase:** Plugin (auditoria estrutural agnostica de Strategic Mapping)
**Versao do schema:** 1.2 (atualizado em v1.20.0 — pasta agregadora realocada para `_strategic/` sibling de `core/`)

---

## Proposito

Define **output canonico** da skill `strategic-abstraction-audit` quando consumida internamente. Estrutura YAML padronizada permite agentes consumidores reagir programaticamente aos findings.

---

## Estrutura do output

```yaml
strategic_abstraction_audit:
  ran_at: <ISO-8601>
  mode: pre_creation | post_creation
  target:
    slug: <slug-mapping>
    path: <_strategic/<slug-mapping>/ | null>   # null em pre_creation (v1.20.0+ — v1.19.0 era core/_strategic/<slug-mapping>/, pre-v1.19.0 era core/<slug-mapping>/)
  findings:
    strategic_vocabulary_drift: []
    strategic_bullet_as_spine: []
    strategic_one_sided_trade_off: []
    strategic_unanchored_term: []
    strategic_orphan_definition: []
    strategic_definition_too_long: []
    strategic_missing_definitions_folder: []
  totals:
    by_category:
      strategic_vocabulary_drift: <integer>
      strategic_bullet_as_spine: <integer>
      strategic_one_sided_trade_off: <integer>
      strategic_unanchored_term: <integer>
      strategic_orphan_definition: <integer>
      strategic_definition_too_long: <integer>
      strategic_missing_definitions_folder: <integer>
    by_severity:
      high: <integer>
      medium: <integer>
      low: <integer>
    total: <integer>
  overall_assessment: clean | minor_drift | structural_drift | critical_violation
  recommended_actions:
    - action: <descricao acionavel>
      priority: high | medium | low
      target_files: []
```

---

## Estrutura de um finding individual

```yaml
- category: <nome-finding>
  severity: high | medium | low
  location:
    file: <path-relativo-ao-mapping>   # null em pre_creation
    section: <nome-secao> | null
    line_range: [<start>, <end>] | null
  description: <descricao curta do problema detectado>
  evidence: <trecho citado | contagem | termo identificado>
  suggestion: <acao acionavel concreta>
```

---

## Categorias de findings (catalogo canonico)

### `strategic_vocabulary_drift`

**Invariante violado:** 1 (vocabulario canonico de mercado prevalece).

**Severidade:**

- `high`: termo central do mapping (slug ou titulo principal) cunhado ad-hoc.
- `medium`: termo recorrente (3+ ocorrencias) cunhado.
- `low`: termo isolado (1-2 ocorrencias) cunhado.

**Evidencia tipica:**

```yaml
evidence: "Termo 'Modulo de Negocio' usado em vez de 'Bounded Context' (canonico DDD)"
```

### `strategic_bullet_as_spine`

**Invariante violado:** 2 (prosa densa, nao bullets soltos).

**Severidade:**

- `high`: secao com >70% conteudo em bullets.
- `medium`: secao com 50-70% bullets.
- `low`: secao com 30-50% bullets (limite cinzento).

**Evidencia tipica:**

```yaml
evidence: "Secao 'Analise Comparativa' com 18 bullets vs 2 paragrafos de prosa (90% bullets)"
```

### `strategic_one_sided_trade_off`

**Invariante violado:** 3 (trade-offs explicitos).

**Severidade:**

- `high`: opcao analisada com vantagens listadas + sem mencao a desvantagens.
- `medium`: razao vantagens:desvantagens >= 4:1.
- `low`: razao vantagens:desvantagens 3:1 (limite cinzento).

**Evidencia tipica:**

```yaml
evidence: "Opcao 'PostgreSQL' lista 6 vantagens, 0 desvantagens"
```

### `strategic_unanchored_term`

**Invariante violado:** 4 (ancoragem em definicoes).

**Severidade:**

- `high`: termo central (>5 ocorrencias) sem `_definitions/<termo-slug>.md`.
- `medium`: termo recorrente (3-5 ocorrencias) sem ancoragem.
- `low`: termo isolado (2 ocorrencias) sem ancoragem.

**Evidencia tipica:**

```yaml
evidence: "Termo 'Strangler Fig' mencionado 7 vezes; arquivo _definitions/strangler-fig.md ausente"
```

### `strategic_orphan_definition`

**Invariante violado:** 4 (ancoragem reversa — definicao deve servir ao mapping).

**Severidade:** `low` (limpeza, nao critico).

**Evidencia tipica:**

```yaml
evidence: "Arquivo _strategic/<slug>/_definitions/saga-pattern.md sem referencias em nenhum arquivo do mapping"
```

### `strategic_definition_too_long`

**Invariante violado:** 4 (densidade controlada da definicao).

**Severidade:** `medium`.

**Evidencia tipica:**

```yaml
evidence: "Arquivo _definitions/bounded-context.md com 7 paragrafos (limite canonico: 5)"
```

### `strategic_missing_definitions_folder`

**Invariante violado:** Tripartite obrigatoria.

**Severidade:** `high` (estrutura canonica quebrada).

**Evidencia tipica:**

```yaml
evidence: "Pasta _strategic/competitive-landscape/_definitions/ ausente"
```

---

## Overall assessment

| Status | Criterio |
|---|---|
| `clean` | 0 findings em todas as categorias |
| `minor_drift` | Findings somente `low`, e total <= 5 |
| `structural_drift` | Findings `medium` presentes, ou total `low` > 5 |
| `critical_violation` | Findings `high` presentes (qualquer numero) |

Logica de calculo:

```python
if total_high > 0:
    return "critical_violation"
elif total_medium > 0 or total_low > 5:
    return "structural_drift"
elif total_low > 0:
    return "minor_drift"
else:
    return "clean"
```

---

## Recommended actions

Lista de acoes acionaveis derivadas dos findings, agrupadas por categoria e priorizadas:

```yaml
recommended_actions:
  - action: "Substituir 'Modulo de Negocio' por 'Bounded Context' (DDD canonico). Preservar 'Modulo de Negocio' como alias em _definitions/bounded-context.md#aliases."
    priority: high
    target_files:
      - _strategic/competitive-landscape/README.md
      - _strategic/competitive-landscape/direct/README.md
  - action: "Rodar /strategic-def competitive-landscape 'Strangler Fig' para ancorar termo recorrente."
    priority: medium
    target_files:
      - _strategic/competitive-landscape/_definitions/
  - action: "Refatorar secao 'Analise Comparativa' em direct/README.md transformando bullets em paragrafos analiticos."
    priority: medium
    target_files:
      - _strategic/competitive-landscape/direct/README.md
```

---

## Modos de operacao

### Modo `pre_creation`

Consumido por `strategic-mapper` no Passo 9.

- `target.path: null` (proposta ainda nao escrita no filesystem).
- Findings limitados a 1 (vocabulario nos slugs), 3 (plano simetrico declarado), 7 (`_definitions/` planejada).
- Findings 2, 4, 5, 6 nao acionaveis em pre_creation (precisam de conteudo escrito).

### Modo `post_creation`

Consumido por `/plugin-coherence-check --full` (Categoria Q v1.19.0+).

- `target.path: _strategic/<slug-mapping>/` (filesystem real, path canonico v1.19.0+).
- Findings 1-7 todos acionaveis.
- Heuristicas textuais (contagem de bullets, razao vantagens/desvantagens, ocorrencias por termo).
- Findings adicionais quando SM esta em path legado em vez de `_strategic/<slug-mapping>/`:
  - `strategic_mapping_in_legacy_path` (pre-v1.19.0, em `core/<slug-mapping>/`) — sugerir `/migrate-project` aplicando cadeia v1.18.0->v1.19.0->v1.20.0.
  - `strategic_mapping_in_core_aggregator_path` (v1.19.0, em `core/_strategic/<slug-mapping>/`) — sugerir `/migrate-project` aplicando v1.19.0->v1.20.0.

---

## Exemplo de output canonico (modo post_creation com findings)

```yaml
strategic_abstraction_audit:
  ran_at: "2026-05-29T14:42:18Z"
  mode: post_creation
  target:
    slug: competitive-landscape
    path: _strategic/competitive-landscape/
  findings:
    strategic_vocabulary_drift:
      - category: strategic_vocabulary_drift
        severity: high
        location:
          file: _strategic/competitive-landscape/direct/README.md
          section: "Analise estrategica"
          line_range: [42, 87]
        description: "Termo cunhado 'Modulo de Negocio' usado quando 'Bounded Context' (DDD) e canonico"
        evidence: "Modulo de Negocio aparece 8 vezes; Bounded Context nunca"
        suggestion: "Substituir por 'Bounded Context'; preservar 'Modulo de Negocio' como alias em _definitions/bounded-context.md"
    strategic_bullet_as_spine: []
    strategic_one_sided_trade_off:
      - category: strategic_one_sided_trade_off
        severity: medium
        location:
          file: _strategic/competitive-landscape/direct/README.md
          section: "Concorrente A"
          line_range: [120, 135]
        description: "Concorrente A com 5 vantagens listadas vs 0 desvantagens"
        evidence: "Bloco 'Vantagens' presente; bloco 'Desvantagens'/'Trade-offs' ausente"
        suggestion: "Adicionar bloco 'Desvantagens' listando custos concretos da opcao Concorrente A"
    strategic_unanchored_term:
      - category: strategic_unanchored_term
        severity: high
        location:
          file: _strategic/competitive-landscape/_definitions/
          section: null
          line_range: null
        description: "Termo 'Strangler Fig' mencionado 7 vezes sem _definitions/strangler-fig.md"
        evidence: "7 ocorrencias em direct/README.md (5), adjacent/README.md (2)"
        suggestion: "Rodar /strategic-def competitive-landscape 'Strangler Fig' para ancorar"
    strategic_orphan_definition: []
    strategic_definition_too_long: []
    strategic_missing_definitions_folder: []
  totals:
    by_category:
      strategic_vocabulary_drift: 1
      strategic_bullet_as_spine: 0
      strategic_one_sided_trade_off: 1
      strategic_unanchored_term: 1
      strategic_orphan_definition: 0
      strategic_definition_too_long: 0
      strategic_missing_definitions_folder: 0
    by_severity:
      high: 2
      medium: 1
      low: 0
    total: 3
  overall_assessment: critical_violation
  recommended_actions:
    - action: "Substituir 'Modulo de Negocio' por 'Bounded Context' (DDD canonico). Preservar como alias."
      priority: high
      target_files:
        - _strategic/competitive-landscape/direct/README.md
    - action: "Rodar /strategic-def competitive-landscape 'Strangler Fig' para ancorar termo recorrente."
      priority: high
      target_files:
        - _strategic/competitive-landscape/_definitions/
    - action: "Adicionar bloco 'Desvantagens' em direct/README.md secao 'Concorrente A'."
      priority: medium
      target_files:
        - _strategic/competitive-landscape/direct/README.md
```

---

## Relacao com schemas vizinhos

| Schema | Relacao |
|---|---|
| `schemas/strategic-mapping/strategic-mapping-schema.md` | Pai — define estrutura auditada. Auditoria reporta drift contra contratos do schema do mapping. |
| `schemas/strategic-mapping/strategic-definition-schema.md` | Filho — define estrutura dos arquivos em `_definitions/`. Auditoria reporta drift contra contratos do schema de definicao. |
| `schemas/_graph/edge-schema.md` | Independente — quando mapping e canonizado, edges `empirical_anchor` materializam normalmente (sem mudanca no edge schema). |

---

## Versionamento

| Versao | Data | Mudancas |
|---|---|---|
| 1.2 | 2026-06-02 | Schema atualizado em v1.20.0 do plugin. Pasta agregadora realocada de `core/_strategic/` para `_strategic/` sibling de `core/` no repo root. Paths em `target.path`, exemplos de findings, recommended actions, target_files movidos para `_strategic/<slug-mapping>/`. Finding adicional `strategic_mapping_in_core_aggregator_path` declarado no modo post_creation (cobre esquema v1.19.0 legado). |
| 1.1 | 2026-05-31 | Schema atualizado em v1.19.0 do plugin. Paths em `target.path`, exemplos de findings e recommended actions movidos para `core/_strategic/<slug-mapping>/` (historico — realocado para `_strategic/` em v1.20.0). Finding adicional `strategic_mapping_in_legacy_path` declarado no modo post_creation. Compatibilidade com pre-v1.19.0 documentada. |
| 1.0 | 2026-05-29 | Schema introduzido em v1.17.0 do plugin. Estrutura canonica do output da `strategic-abstraction-audit`. 7 categorias de findings. 2 modos (pre_creation / post_creation). Overall assessment com 4 niveis. Recommended actions acionaveis com priorizacao. |
