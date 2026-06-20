---
description: "Compacta entradas obsoletas de `metadata.yaml#tracks.branches` (branches mergeadas/arquivadas). Read-only ate human-gate. Por default nao apaga artefatos do filesystem — apenas remove registros do mapa de progresso. Flag `--purge-artifacts` (v1.5.0+) opcional remove tambem artefatos esparsos da branch sob branches/{slug}/ via git rm com human-gate adicional."
argument-hint: "[--keep-last N] [--dry-run] [--purge-artifacts]"
non_user_invocable: false
protocol_skill_role: public_invocable
allowed-tools:
  - Read
  - Edit
  - Glob
  - Grep
  - Bash
---

# /track-cleanup — Compactacao de Branches Obsoletas

## Contexto

`metadata.yaml#tracks.branches` e um mapa esparso que cresce conforme branches sao criadas. Branches mergeadas ou descartadas nao sao removidas automaticamente — sem rotina de cleanup, o mapa pode acumular dezenas de entradas tornando `metadata.yaml` pesado, `/status --all-tracks` ruidoso, e dificultando auditoria.

Esta skill e o caminho dedicado para compactar entradas de branches marcadas como `merged: true` ou `archived: true`. Read-only ate human-gate explicito. **Nao apaga artefatos do filesystem** (`briefing/branches/{slug}/`, `modeling/branches/{slug}/`, etc. permanecem) — apenas remove a entrada do registro de progresso em `metadata.tracks.branches`.

Esta skill **delega** para a logica ja documentada em `skills/track/SKILL.md` (secao "Politica de Cleanup de Branches"). E o ponto de entrada explicito prometido pelo `_core/PLUGIN_BRIEFING.md`.

## Argumentos

- **Sem argumento**: lista entradas com `merged: true` ou `archived: true`, apresenta plano de remocao mantendo as **5 mais recentes** (politica default), confirma com human-gate, aplica.
- **`--keep-last N`**: mantem as N branches mais recentes (por `merged_at` ou `archived_at` descendente). Default = 5.
- **`--dry-run`**: lista o que seria removido **e** o que seria mantido. Nao aplica nada.
- **`--purge-artifacts` (v1.5.0+)**: alem de remover entradas do mapa, **tambem deleta artefatos esparsos da branch** em todas as fases (`briefing/branches/{slug}/`, `modeling/branches/{slug}/`, `gates/branches/{slug}/`, `reviews/branches/{slug}/`, `sdd/branches/{slug}/`, `specs/branches/{slug}/`) via `git rm -r`. Exige human-gate adicional explicito (segundo prompt) com lista detalhada dos paths a serem deletados. NAO opera sem `git rm` — sem versionamento, recusa. Combinavel com `--dry-run` para preview completo.

## Instrucoes

### 1. Resolver contexto

Localizar `{slug}-brain/metadata.yaml` via Brain Root Resolution (`_core/BRAIN_ROOT_RESOLUTION.md`). Se nao encontrar, parar com mensagem padrao da skill `/track`.

### 2. Carregar `metadata.yaml#tracks.branches`

Ler todas as entradas. Filtrar:
- `eligible_for_cleanup[]`: entradas com `merged: true` OU `archived: true`.
- `active_or_unknown[]`: demais entradas. **Nao tocar.**

Se `eligible_for_cleanup` e vazio:
> "Nenhuma branch marcada como merged/archived encontrada em `metadata.tracks.branches`. Nada a compactar."
parar.

### 3. Ordenar e particionar

Ordenar `eligible_for_cleanup` por `merged_at` ou `archived_at` (qualquer um que estiver presente) descendente. Branch sem timestamp = mais antiga (vai para o final).

Definir `keep_last = N` (default 5, ou argumento `--keep-last`).

- `to_keep[]`: primeiras N entradas (mais recentes).
- `to_remove[]`: restantes.

Se `to_remove` e vazio:
> "Total de {len(eligible)} entradas elegiveis, todas dentro do limite de retencao ({keep_last}). Nada a compactar."
parar.

### 4. Apresentar plano

```
Cleanup de branches em metadata.tracks.branches:

Total de entradas no mapa: {total}
Ativas/desconhecidas: {len(active_or_unknown)}  (preservadas integralmente)
Elegiveis (merged/archived): {len(eligible)}

Politica de retencao: manter ultimas {keep_last} mais recentes.

A manter ({len(to_keep)}):
  - {slug-1}  (merged_at: {ts}, status: merged)
  - {slug-2}  (archived_at: {ts}, status: archived)
  ...

A remover ({len(to_remove)}):
  - {slug-N+1}  (merged_at: {ts})
  - {slug-N+2}  (archived_at: {ts})
  ...

NOTA: artefatos em briefing/branches/{slug}/, modeling/branches/{slug}/,
      gates/branches/{slug}/, etc. NAO serao apagados do filesystem.
      Apenas as entradas do mapa metadata.tracks.branches sao removidas.

Modo: {default | dry-run}
```

Se `--dry-run`: parar aqui.

### 5. Human-gate

```
Confirmar remocao de {len(to_remove)} entradas? (s/N)
```

Se `N` ou vazio: parar sem alterar nada.

### 5.5 Human-gate adicional para `--purge-artifacts` (v1.5.0+)

Aplicado **apenas** quando flag `--purge-artifacts` esta presente.

1. **Pre-condicao git:** verificar via Bash `git -C {brain} rev-parse --is-inside-work-tree` que o Brain esta sob versionamento. Se nao: abortar com mensagem:
   ```
   --purge-artifacts exige Brain versionado em git para reversibilidade. Diretorio nao e repo git.
   Recomendacao: inicializar git no Brain antes de purge, ou rodar sem --purge-artifacts.
   ```
2. **Listar paths a deletar:** para cada `slug` em `to_remove[]`, computar paths via Glob:
   - `briefing/branches/{slug}/**`
   - `modeling/branches/{slug}/**`
   - `gates/branches/{slug}/**`
   - `reviews/branches/{slug}/**`
   - `sdd/branches/{slug}/**`
   - `specs/branches/{slug}/**`
3. **Apresentar plano detalhado:**
   ```
   PURGE de artefatos esparsos das {N} branches em to_remove[]:

   Branch: {slug-1}  ({K} arquivos)
     - briefing/branches/{slug-1}/branch-briefing.md
     - briefing/branches/{slug-1}/branch-manifest.md
     - modeling/branches/{slug-1}/wave-2/lens-01-domain.md
     - ...
   Branch: {slug-2}  ({K} arquivos)
     - ...

   Total a deletar: {N} arquivos via git rm -r.
   Reversibilidade: git checkout HEAD -- briefing/branches/{slug}/ etc. ate que commit seja push.
   Apos commit + push: irreversivel sem rollback de commit.
   ```
4. **Human-gate textual explicito:**
   ```
   Confirmar PURGE de artefatos esparsos das branches listadas? Digite "PURGE" para confirmar (qualquer outra entrada cancela):
   ```
   Aceitar APENAS string literal `PURGE` (case-sensitive). Qualquer outra resposta = cancelar purge (mas continuar com remocao do mapa, conforme step 6).
5. Se `--dry-run`: parar aqui sem aplicar.

### 6. Aplicar

Edit cirurgico em `metadata.yaml`:
- Remover cada entrada de `tracks.branches[<slug>]` listada em `to_remove[]`.
- Preservar `tracks.branches[<slug>]` para entradas em `to_keep[]` e `active_or_unknown[]`.
- Atualizar `metadata.tracks.last_cleanup_at: <ISO-8601 agora>` (campo informativo).

**Se `--purge-artifacts` foi confirmado (PURGE):** apos o Edit do metadata.yaml, executar para cada `slug` em `to_remove[]`:
```
git -C {brain} rm -r briefing/branches/{slug}/
git -C {brain} rm -r modeling/branches/{slug}/
git -C {brain} rm -r gates/branches/{slug}/
git -C {brain} rm -r reviews/branches/{slug}/
git -C {brain} rm -r sdd/branches/{slug}/
git -C {brain} rm -r specs/branches/{slug}/
```
Pular silenciosamente paths que nao existem (branch esparsa pode nao ter tocado todas as fases). NAO criar commit — apenas stage. Operador faz commit explicito apos revisar.

### 7. Confirmar

```
Cleanup concluido.
  Removidas: {len(to_remove)} entradas do mapa
  Preservadas (politica de retencao): {len(to_keep)}
  Preservadas (ativas/desconhecidas): {len(active_or_unknown)}

{se --purge-artifacts confirmado:}
PURGE de artefatos:
  Total de arquivos staged para delecao via git rm: {N}
  Branches purgadas: {lista}

  ATENCAO: arquivos foram staged mas NAO commitados.
  Acao recomendada: revisar `git status` no Brain e criar commit explicito:
    git commit -m "chore(brain): purge branches obsoletas {lista}"
{else:}
Artefatos no filesystem: intactos. Para deletar tambem os artefatos, rode novamente
com `--purge-artifacts` ou faca-o manualmente.
```

## Cuidados

- **Nao tocar em `active_track`** nem em outros campos do metadata fora de `tracks.branches`.
- **Nao tocar em entradas sem flag** `merged: true` ou `archived: true`. Branches ativas ou cujo estado e desconhecido sao preservadas — usuario deve marcar manualmente antes do cleanup se desejar removelas.
- **Nao apagar artefatos do filesystem**. Skill opera apenas no registro do mapa.
- **Idempotencia**: rodar duas vezes em sequencia — segunda chamada nao remove nada novo (ja foi compactado).
- **Single-session**: skill assume operacao single-session. Multi-sessao pode corromper YAML.

## Politica de geracao do aviso (em /track)

A skill `/track` (em modo exibicao sem argumento) emite aviso quando `tracks.branches` acumula mais de **10 entradas merged/archived**:

```
AVISO: {N} branches mergeadas/arquivadas em tracks.branches.
Considere rodar `/track-cleanup` para compactar entradas obsoletas.
```

Esta skill (`/track-cleanup`) e a resposta ao aviso.

## Referencias

- Skill `/track`: `skills/track/SKILL.md` (secao "Politica de Cleanup de Branches")
- Schema: `schemas/project/metadata-schema.md` (regra 7 — tracks)
- PLUGIN_BRIEFING: `_core/PLUGIN_BRIEFING/parts/05-operacao-e-meta.md`
