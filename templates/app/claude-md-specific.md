# Template: Instrucoes Especificas para AGENTS.md de App
# Localização: parte especifica de cada {project-slug}-app/{frontend|backend}/{client|service}/AGENTS.md (CLAUDE.md e symlink irmao -> AGENTS.md, v1.29.0+)
# Schema: schemas/project/claude-md-schema.md

## Contexto

<!-- Descricao contextual desta subpasta: o que e, para que serve -->

## Arvore de Pastas

```
{client-or-service}/
├── ...
```

<!-- Arvore com descricao lateral de cada pasta/arquivo relevante -->

## Convencoes Locais

### Nomenclatura
<!-- Convencoes de nomenclatura de arquivos, componentes, funcoes -->

### Organizacao de Arquivos
<!-- Como arquivos sao organizados nesta subpasta -->

### Padroes de Teste
<!-- Padroes de teste locais: onde ficam, como rodar, convencoes -->

### Padroes de Import
<!-- Convencoes de import: aliases, ordem, agrupamento -->

## Dependencias Principais

<!-- Pacotes principais com versao e proposito -->

## Apontamentos para o Brain (graph-first — P16)

> **Entrada canonica:** `{slug}-brain/_graph/edges.yaml` + `{slug}-brain/_graph/index.yaml`. A tabela abaixo lista pontos-de-partida para descoberta via grafo, NAO substitui a consulta ao grafo. Para listas exaustivas de specs/tasks/lentes relacionadas a esta subpasta, usar `/brain-query lens-consumers <lens-id>` ou `/brain-query task-context <task-id>`.

<!-- Apontamentos estrategicos para artefatos do Brain relevantes a esta subpasta -->

| Secao | Path | Relevancia | Query no grafo |
|-------|------|-----------|----------------|
| <!-- secao --> | <!-- {slug}-brain/... --> | <!-- por que e relevante --> | <!-- /brain-query <type> <id> --> |

## Build e Execucao

| Operacao | Comando |
|----------|---------|
| Desenvolvimento | <!-- npm run dev, etc. --> |
| Build | <!-- npm run build, etc. --> |
| Testes | <!-- npm test, etc. --> |
| Lint | <!-- npm run lint, etc. --> |

## Design System (apenas frontend)

<!-- Preenchido apenas para subpastas de frontend (clients: web, mobile, extension, desktop) -->

### Pattern de Sub-Design-Systems (v0.14.0+)

<!-- Resolvido a partir de lens-06.md#sub_design_systems_by_client[] -->

| Campo | Valor |
|-------|-------|
| Pattern aplicado | <!-- single_ds / dual_ds_public_routes_and_interface / hybrid_ds --> |
| Storybook strategy | <!-- shared_with_toolbar / isolated_per_sub_ds --> |
| Localizacao dos tokens compartilhados | <!-- {client}/shared-tokens --> |
| Biblioteca de componentes | <!-- shadcn, MUI, etc. --> |

### Catalogo de Sub-DS

<!-- Uma entrada por sub-DS declarado na Lente 6 para este client.
     Quando pattern=single_ds ou hybrid_ds, ha uma entrada unica.
     Quando pattern=dual_ds_public_routes_and_interface, ha duas entradas. -->

| Sub-DS ID | Natureza | Escopo | Tokens especificos | Brain anchor |
|-----------|----------|--------|--------------------|--------------|
| <!-- {client}-public-routes-ds --> | <!-- public-routes-ds --> | <!-- landing, marketing, auth, recovery --> | <!-- {client}/{sub_ds_id}/tokens --> | <!-- modeling/wave-5/lens-06-ui_macro.md#sub-ds-{id} --> |
| <!-- {client}-interface-ds --> | <!-- interface-ds --> | <!-- dashboard, app autenticado --> | <!-- {client}/{sub_ds_id}/tokens --> | <!-- modeling/wave-5/lens-06-ui_macro.md#sub-ds-{id} --> |

### Hierarquia de Componentes

| Camada | Localizacao |
|--------|-------------|
| Primitivos (compartilhados) | <!-- {client}/shared/components/primitives --> |
| Compostos (por sub-DS) | <!-- {client}/{sub_ds_id}/components/composites --> |
| Templates (por sub-DS) | <!-- {client}/{sub_ds_id}/components/templates --> |
| Paginas (por sub-DS) | <!-- {client}/{sub_ds_id}/pages --> |

### Mapeamento Rota -> Sub-DS

<!-- Resolvido a partir de lens-31.md#surfaces_catalog[].routes_to_sub_ds[].
     Tabela obrigatoria quando pattern=dual_ds_public_routes_and_interface. -->

| Rota / Padrao | Sub-DS aplicavel |
|---------------|-------------------|
| <!-- /, /login, /signup, /marketing/** --> | <!-- {client}-public-routes-ds --> |
| <!-- /app/**, /dashboard/** --> | <!-- {client}-interface-ds --> |
