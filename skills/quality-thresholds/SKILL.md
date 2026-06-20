---
description: "Configura ou ajusta `metadata.yaml#quality_thresholds` — overrides locais dos thresholds canonicos para escalada de findings stale/broken (consecutive_stale_runs.high|critical, consecutive_broken_runs.high|critical). Valida invariante `0 < high < critical`."
argument-hint: "[--show | --set <subcampo> high=N critical=M | --reset]"
non_user_invocable: false
protocol_skill_role: public_invocable
allowed-tools:
  - Read
  - Edit
---

# /quality-thresholds — Configuracao de Thresholds de Qualidade

## Contexto

`quality_thresholds` em `metadata.yaml` permite que cada projeto **sobrescreva** os thresholds canonicos definidos em `_core/ANCHOR_RESOLUTION_PROTOCOL.md` Secao 14.7 para escalada de findings em revisores (wave-reviewer, spec-reviewer, gap-radar, brain-trend). Os thresholds controlam quando uma ancora `stale` ou `broken` consecutiva escala de severidade `medium` para `high` para `critical`.

Defaults canonicos:
- `consecutive_stale_runs`: `high: 3`, `critical: 6`.
- `consecutive_broken_runs`: `high: 2`, `critical: 4`.

Projetos com cadencia muito alta de modelagem (multiplos rebuilds por dia) podem querer thresholds mais altos para evitar ruido. Projetos que querem deteccao mais agressiva podem reduzir.

Esta skill e o caminho dedicado para configurar com **validacao de invariante** (`0 < high < critical` estritamente). Configurar manualmente pode introduzir valores invalidos — detectados em runtime e bloqueando agentes.

## Argumentos

- **Sem argumento ou `--show`**: exibe configuracao atual (override + canonico que seria usado se override ausente).
- **`--set <subcampo> high=N critical=M`**: define override para um subcampo. `<subcampo>` ∈ `consecutive_stale_runs | consecutive_broken_runs`.
- **`--reset`**: remove `quality_thresholds` inteiro (volta a canonicos).
- **`--reset <subcampo>`**: remove apenas um subcampo (volta apenas aquele a canonico).

## Instrucoes

### 1. Resolver contexto

Localizar `{slug}-brain/metadata.yaml` via Brain Root Resolution. Se nao encontrar, parar com mensagem padrao.

### 2. Carregar estado

Ler `metadata.yaml#quality_thresholds`. Se ausente: tratar como `{}`.

Carregar canonicos de `_core/ANCHOR_RESOLUTION_PROTOCOL.md` secao 14.7 — para apresentacao comparativa.

### 3. Modo `--show` (ou sem argumento)

Apresentar:
```
Quality thresholds para {project_slug}:

consecutive_stale_runs:
  high:     {override.high | "(canonico: 3)"}
  critical: {override.critical | "(canonico: 6)"}

consecutive_broken_runs:
  high:     {override.high | "(canonico: 2)"}
  critical: {override.critical | "(canonico: 4)"}

Override ativo: {sim | nao}

Para alterar:
  /quality-thresholds --set consecutive_stale_runs high=5 critical=10
  /quality-thresholds --set consecutive_broken_runs high=3 critical=6
  /quality-thresholds --reset
```

### 4. Modo `--set <subcampo> high=N critical=M`

#### 4.1 Validar argumentos

- `<subcampo>` deve ser `consecutive_stale_runs` ou `consecutive_broken_runs`. Caso contrario, bloquear:
  > "Subcampo invalido. Use `consecutive_stale_runs` ou `consecutive_broken_runs`."
- `N` e `M` devem ser inteiros positivos.
- **Invariante critica**: `0 < N < M`. Se nao bater:
  - `N <= 0` ou `M <= 0`: bloquear, "Thresholds devem ser inteiros positivos."
  - `N >= M`: bloquear, "Invariante exigida: high < critical estritamente. high={N}, critical={M} invalida escalada."
  - `M == 0`: bloquear, "critical=0 desabilita silenciosamente deteccao. Para desabilitar, use `--reset {subcampo}`."
- `N >= 50` ou `M >= 50`: warning informativo, prosseguir:
  > "Aviso: threshold acima de 50 runs e provavel erro de digitacao ou tentativa de mascarar drift cronico. Configuracao salva mesmo assim."

#### 4.2 Apresentar plano

```
Configuracao proposta:
  {subcampo}:
    high:     {atual | canonico} -> {N}
    critical: {atual | canonico} -> {M}

Impacto:
  - Findings em revisores (wave-reviewer, spec-reviewer, gap-radar, brain-trend) escalarao para 'high' apos {N} runs consecutivas
    e para 'critical' apos {M} runs consecutivas.
  - Demais subcampos NAO sao afetados.

Confirmar? (s/N)
```

#### 4.3 Aplicar

Edit cirurgico em `metadata.yaml`:
```yaml
quality_thresholds:
  {subcampo_alterado}:
    high: {N}
    critical: {M}
  # outros subcampos preservados
```

Se `quality_thresholds` nao existia, criar bloco. Preservar outros subcampos existentes.

### 5. Modo `--reset` (sem subcampo)

Confirmar:
```
Confirmar reset COMPLETO de quality_thresholds?
Todos os subcampos voltarao aos canonicos:
  consecutive_stale_runs: high=3, critical=6
  consecutive_broken_runs: high=2, critical=4
(s/N)
```

Se confirmado: remover bloco `quality_thresholds` inteiro do metadata.

### 6. Modo `--reset <subcampo>`

Confirmar:
```
Confirmar reset do subcampo `{subcampo}`?
Voltara ao canonico: high={canonico_high}, critical={canonico_critical}.
Outros subcampos preservados.
(s/N)
```

Se confirmado: remover apenas o subcampo. Se ele era o unico em `quality_thresholds`, remover o bloco inteiro.

### 7. Confirmar ao usuario

```
Configuracao salva. Ver estado atual com /quality-thresholds --show.
Proximas execucoes de /wave-review, /spec-review, /brain-trend, /gap-radar usarao novos thresholds.
```

## Cuidados

- **Invariante 0 < high < critical e bloqueante.** Nao gravar valores que invalidam.
- **Ausencia restaura canonico.** Para "desativar" um threshold, use `--reset <subcampo>` ao inves de tentar zerar valores.
- **Edit cirurgico.** Nao tocar outros campos do metadata.
- **Auditoria opcional**: registrar override em `quality_thresholds_history[]` (cap 10 entradas) com `{ subcampo, previous, new, set_at, set_by: quality-thresholds-skill }` para rastrear quem mudou quando.
- **Idempotencia**: `--set` com mesmos valores ja gravados nao gera diff.

## Quando invocar

- Quando wave-review/spec-review estao gerando muito ruido por findings consecutivamente stale (cadencia alta de modelagem) → aumentar thresholds.
- Quando o time quer deteccao mais agressiva de drift → reduzir thresholds.
- Quando projeto tem caracteristica especial (ex: muito modelado em paralelo, muitos commits manuais entre rebuilds) → calibrar thresholds.
- Apos auditoria via `/brain-trend` que mostra que escalada esta acontecendo cedo demais ou tarde demais.

## Referencias

- Canonicos: `_core/ANCHOR_RESOLUTION_PROTOCOL.md` secao 14.7
- Schema: `schemas/project/metadata-schema.md` (regra 18 — invariante e validacao)
- Consumidores: `agents/quality/wave-reviewer.md`, `agents/quality/spec-reviewer.md`, `agents/transversal/gap-radar.md`, `skills/brain-trend/SKILL.md`
