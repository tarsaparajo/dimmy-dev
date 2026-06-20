# Schema: Entrada de CHANGELOG do Plugin

**Tipo:** Schema de saida estruturada
**Consumidores:** self-improve agent, skill /self-improve
**Fase:** Plugin

---

## Estrutura

```yaml
changelog_entry:
  version: "{semver}"             # versao (MAJOR.MINOR.PATCH)
  date: "{ISO-8601}"              # data da release
  type: major | minor | patch     # tipo de mudanca (SemVer)
  summary: string                 # resumo da mudanca (1 linha)
  changes:
    added: string[]               # funcionalidades adicionadas
    changed: string[]             # funcionalidades alteradas
    fixed: string[]               # bugs corrigidos
    removed: string[]             # funcionalidades removidas
    deprecated: string[]          # funcionalidades deprecadas
  files_affected:
    - path: string                # path do arquivo alterado
      change: string              # descricao da mudanca
  core_updated: boolean           # se arquivos em _core/ foram atualizados
  core_files_affected: string[]   # quais arquivos de _core/ foram alterados
  breaking_changes: string[]      # mudancas que quebram compatibilidade
```

---

## Regras de Validacao

1. Toda mudanca no plugin incrementa a versao conforme SemVer.
2. Se `core_updated: true`, `core_files_affected` deve listar os arquivos alterados.
3. Alteracoes no plugin SEMPRE devem refletir em `_core/` quando afetam a verdade arquitetural.
4. `breaking_changes` nao vazio implica increment de MAJOR.
