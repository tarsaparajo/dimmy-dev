# Schema: Payload do Render Deterministico de Init (v1.40.0+)

**Consumido por:** `hooks/render_init.py` (render/check), `agents/transversal/project-init.md` (passo 1.9).
**Localizacao efemera:** `{repo-root}/.dimmy-init-payload.json` (gitignored pelo template do root .gitignore; apagado pelo agente apos o render).
**Natureza:** contrato de entrada do render — o agente coleta interativamente, monta este JSON e delega a materializacao ao script. O payload NUNCA e versionado nem persiste apos a init.

---

## Estrutura

```json
{
  "project_slug": "meu-saas",
  "project_name": "Meu SaaS",
  "description": "descricao curta do produto (vai para o AGENTS.md raiz)",
  "git_author": { "name": "Nome Humano", "email": "email@dominio.com" },
  "repositories": { "project": "https://github.com/org/repo.git" },
  "product_locales": {
    "primary": "pt-BR",
    "supported": ["pt-BR", "en-US"],
    "expansion_strategy": "i18n_via_branches"
  },
  "applications": {
    "backend":  { "services": [{ "id": "monolith", "name": "Backend", "responsibilities": ["{a definir}"] }] },
    "frontend": { "clients":  [{ "id": "web", "name": "Web Client", "platforms": ["browser"], "responsibilities": ["{a definir}"] }] },
    "services": { "workers": [] }
  },
  "timestamp": "2026-07-11T00:00:00+00:00",
  "plugin_version": null,
  "substrate_filename_mode": "auto"
}
```

## Regras

1. **Obrigatorios:** `project_slug` (kebab-case, `^[a-z][a-z0-9-]*$`), `project_name`, `description`, `git_author.name`, `git_author.email`. Payload invalido aborta com exit 2 e mensagem legivel.
2. **`repositories.project`:** URL do repo unico (v1.9.0+ single-repo) ou `null` (configuravel depois via `/repo-config`).
3. **`product_locales`:** objeto capturado OU `null` (adiado). Quando objeto: `primary` BCP-47 obrigatorio; `supported[]` recebe `primary` automaticamente se ausente; `expansion_strategy` fora do enum vira default `i18n_via_branches`. Quando `null`: o bloco e **removido integralmente** do metadata renderizado (comportamento canonico de adiamento — briefing-radar bloqueia Onda 0).
4. **`applications`:** objeto capturado OU `null` (adiado — bloco removido; lentes Grupo B/C bloqueiam). Quando objeto: `backend.services[]` nao pode ser vazio; todo `id` em kebab-case.
5. **`timestamp`:** ISO-8601 (o agente captura via `hooks/get_timestamp.py` UMA vez por rodada — `_core/TIMESTAMP_PROTOCOL.md`). Ausente: o script computa agora-UTC (mesma semantica).
6. **`plugin_version`:** ausente/null = o script le a fonte canonica (`VERSION`; fallback `.claude-plugin/plugin.json#version`). NUNCA vem de prosa/changelog.
7. **`substrate_filename_mode`:** `auto` (default — script sonda symlink no {repo-root} e resolve) | `symlink` | `copy` (forca INV-6 de `_core/SUBSTRATE_FILENAME_PROTOCOL.md`).

## Manifest de saida

A lista canonica de arquivos/pastas renderizados vive no proprio script (`build_manifest`/`build_dirs`/`build_gitkeeps` em `hooks/render_init.py`) — arvore de referencia documentada em `agents/transversal/project-init.md` secao 2. Invariantes de saida: sweep de placeholders sobreviventes zero (fora de whitelists documentadas), symlinks CLAUDE.md -> AGENTS.md conformes (ou marker copy-mode), metadata estruturalmente valido contra `schemas/project/metadata-schema.md`.
