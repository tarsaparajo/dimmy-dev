# Template: README por Subpasta de App
# Localização: {project-slug}-app/{frontend|backend}/{client|service}/README.md

# {client-or-service}

<!-- Descricao breve do cliente ou servico -->

## Pre-requisitos

<!-- Runtime, versoes, ferramentas necessarias -->

- Node.js >= {version}
- {package-manager} (npm/yarn/pnpm)
- {additional-tools}

## Setup Local

```bash
# Clonar o repositorio
git clone {repo-url}

# Instalar dependencias
{install-command}

# Configurar variaveis de ambiente
cp .env.example .env
# Editar .env com valores locais

# Iniciar desenvolvimento
{dev-command}
```

## Scripts Disponiveis

| Script | Descricao |
|--------|-----------|
| `{dev-command}` | Inicia servidor de desenvolvimento |
| `{build-command}` | Build de producao |
| `{test-command}` | Executa testes |
| `{lint-command}` | Executa linter |

## Variaveis de Ambiente

| Variavel | Descricao | Obrigatoria |
|----------|-----------|-------------|
| <!-- variavel --> | <!-- descricao --> | <!-- sim/nao --> |

## Estrutura de Pastas

```
{client-or-service}/
├── ...
```

## Ferramentas de Desenvolvimento Local

<!-- CLIs e ferramentas especificas da stack -->

## Deploy

<!-- Processo de build de producao e deploy -->

## Referencia

- Brain do projeto: `{slug}-brain/`
- Specs: `{slug}-brain/sdd/deliveries/`
- ADRs: `{slug}-brain/gates/`
