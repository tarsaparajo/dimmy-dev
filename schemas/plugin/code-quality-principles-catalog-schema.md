# Schema: CODE_QUALITY_PRINCIPLES_CATALOG (v1.22.0+)

**Tipo:** Schema validador do catalogo canonico de principios de qualidade de codigo.
**Catalogo canonico:** `_core/CODE_QUALITY_PRINCIPLES_CATALOG.md`.
**Consumidor:** `claude-md-generator` (resolucao via DAG); `plugin-coherence-check` (validacao estrutural).
**Extensibilidade:** projetos estendem via `metadata.yaml#code_quality_principles.custom[]` — schema valida ambos canonicos e custom.

---

## Estrutura canonica

```yaml
principios:
  - id: string                              # kebab-case, unico no catalogo
    nome_canonico: string                   # nome curto apresentavel (ex: "DRY (Don't Repeat Yourself)")
    aplicabilidade: universal | conditional | specialized
    diretiva_1_linha: string                # <= 150 caracteres, denso, sem expansao didatica
    triggers_inclusao:                      # ausente ou vazio quando aplicabilidade=universal
      - eixo: string                        # ex: "lens-22.architecture_style"
        valor_in: [string, ...]             # OU valor: string
        AND:                                # opcional — composicao logica
          - eixo: string
            valor_in: [string, ...]
    triggers_exclusao:                      # opcional
      - eixo: string
        valor: string | valor_in: [string]
        rationale: string                   # obrigatorio quando exclusao
        acao: omit | strike_through_with_rationale | include_with_addendum
    cross_references:                       # opcional — lentes/portais relacionados
      - string
    versao_introducao: string               # versao do plugin que introduziu
    materializacao_dinamica: boolean        # default false; quando true, resolve parametros via DAG
    parametros_resolvidos_via_dag:          # presente apenas quando materializacao_dinamica=true
      - string                              # eixos do DAG cujos valores substituem placeholders na diretiva
```

## Aplicabilidades canonicas

| Valor | Significado | Comportamento default |
|-------|-------------|------------------------|
| `universal` | Aplicavel a qualquer projeto, salvo anti-padrao explicito | **Incluido** salvo `triggers_exclusao` ativo |
| `conditional` | Aplicavel quando contexto especifico do DAG ativa | **Excluido** salvo `triggers_inclusao` casa E nenhum `triggers_exclusao` ativo |
| `specialized` | Aplicavel apenas em nichos especificos | Idem `conditional` mas com triggers mais restritivos (frequentemente compostos) |

## Sintaxe de triggers

### Trigger simples

```yaml
- eixo: lens-22.architecture_style
  valor: functional_pure_pipeline
  rationale: "..."
```

### Trigger valor_in (multiplos valores)

```yaml
- eixo: lens-10.pattern_adoption
  valor_in: [hexagonal_ports_adapters, clean_architecture, ddd_tactical]
```

### Trigger composto AND

```yaml
- eixo: lens-22.architecture_style
  valor_in: [modular_monolith, ddd_tactical]
  AND:
    - eixo: lens-10.fluent_api_usage
      valor: minimal_or_none
```

Composicao logica e implicita `AND` entre triggers do mesmo `triggers_inclusao[]` ou `triggers_exclusao[]`. Composicao explicita via campo `AND[]` aninhado dentro de trigger especifico permite expressar regras mais ricas.

## Regras de validacao do schema

1. **`id` unico no catalogo + custom.** Conflito entre `id` canonico e `id` custom rejeita o custom com erro `principle_id_conflict` (severidade `critical`).
2. **`diretiva_1_linha` <= 150 caracteres.** Limite duro para garantir densidade. Excesso = `directive_too_long` (severidade `medium`).
3. **`aplicabilidade=universal` exige `triggers_inclusao` ausente ou vazio.** Universal nao tem condicoes de inclusao — viola contrato semantico (`universal_with_inclusion_triggers`, severidade `high`).
4. **`aplicabilidade=conditional|specialized` exige pelo menos 1 `triggers_inclusao`.** Sem triggers, principio nao seria nunca incluido — bug declarativo (`conditional_without_triggers`, severidade `high`).
5. **`triggers_exclusao` exige `rationale`.** Anti-padrao deve ser justificavel para auditoria (`exclusion_without_rationale`, severidade `high`).
6. **`eixo` em formato canonico `lens-NN.{axis_id}`.** Eixos referenciam DAG; formato incorreto rejeita catalogo (`invalid_axis_reference`, severidade `critical`).
7. **`materializacao_dinamica=true` exige `parametros_resolvidos_via_dag[]` nao-vazio.** Materializacao dinamica sem parametros e bug (`dynamic_without_params`, severidade `high`).
8. **`parametros_resolvidos_via_dag[]` referencia eixos validos.** Cada eixo declarado deve existir em `_core/DECISION_AXES_BY_LENS.md` (`parameter_axis_not_found`, severidade `high`).
9. **`versao_introducao` em formato SemVer ou `pre-X.Y.Z`.** Rastreabilidade obrigatoria (`invalid_version_format`, severidade `medium`).
10. **Catalogo nao pode ter principios duplicados (mesma diretiva, triggers semanticamente equivalentes).** `principle_semantic_duplicate` (severidade `medium`, warning).

## Schema de extensoes em `metadata.yaml`

```yaml
# metadata.yaml#code_quality_principles
code_quality_principles:
  custom:                                   # opcional — extensoes por projeto
    - id: string                            # kebab-case, NAO pode colidir com canonicos
      nome_canonico: string
      aplicabilidade: universal | conditional | specialized
      diretiva_1_linha: string
      triggers_inclusao: [...]              # mesmo formato canonico
      triggers_exclusao: [...]
      cross_references: [...]
      versao_introducao: string             # versao do projeto, nao do plugin
  overrides:                                # opcional — sobrescrever triggers de canonicos
    - id: solid
      override:
        triggers_exclusao:
          - eixo: custom.team_style
            valor: minimalist
            rationale: "Time usa estilo minimalista — SOLID adiciona ruido."
```

## Findings canonicos do `plugin-coherence-check`

| Finding | Severidade | Quando dispara |
|---------|------------|----------------|
| `code_quality_principle_drift` | `medium` | CLAUDE.md materializado tem principio que DAG corrente suprimiria via trigger_exclusao |
| `principle_id_conflict` | `critical` | `metadata.yaml#code_quality_principles.custom[].id` colide com canonico |
| `directive_too_long` | `medium` | `diretiva_1_linha` > 150 caracteres |
| `universal_with_inclusion_triggers` | `high` | Principio `universal` declara `triggers_inclusao` |
| `conditional_without_triggers` | `high` | Principio `conditional|specialized` sem `triggers_inclusao` |
| `exclusion_without_rationale` | `high` | `triggers_exclusao[]` sem `rationale` |
| `invalid_axis_reference` | `critical` | `eixo` nao segue formato `lens-NN.{axis_id}` |
| `dynamic_without_params` | `high` | `materializacao_dinamica=true` sem `parametros_resolvidos_via_dag[]` |
| `parameter_axis_not_found` | `high` | `parametros_resolvidos_via_dag[]` referencia eixo inexistente |
| `invalid_version_format` | `medium` | `versao_introducao` fora de SemVer ou `pre-X.Y.Z` |
| `principle_semantic_duplicate` | `medium` | Principios distintos com diretiva e triggers semanticamente equivalentes |

## Referencias

- Catalogo canonico: `_core/CODE_QUALITY_PRINCIPLES_CATALOG.md`.
- DAG canonico (eixos validos): `_core/DECISION_AXES_BY_LENS.md`.
- Consumidor primario: `agents/transversal/claude-md-generator.md`.
- Consumidor secundario: `skills/plugin-coherence-check/SKILL.md`.
- Schema irmao (extensoes em metadata): `schemas/project/metadata-schema.md`.
