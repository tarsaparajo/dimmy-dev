# Schema: AGENTS.md por Subpasta de App

> **Nota (v1.29.0+):** este schema descreve o arquivo fisicamente nomeado AGENTS.md; CLAUDE.md e um symlink irmao. Ver `_core/SUBSTRATE_FILENAME_PROTOCOL.md`.

**Tipo:** Schema de saida estruturada
**Consumidores:** claude-md-generator agent, skill /claude-md
**Fase:** Implementing, Evolving
**Fonte canonica:** _core/APP_GLOBAL_INSTRUCTIONS_TEMPLATE.md

---

## Estrutura

```yaml
---
id: "claude-md-{client-or-service}"
schema_version: "1.0"
project_slug: "{project-slug}"
target_path: string               # path da subpasta (ex: "{slug}-app/frontend/web")
last_updated: "{ISO-8601}"

# Frontmatter Padrao do Grafo (v0.10.0+) — referenciar schemas/_graph/edge-schema.md
sources: []                       # geralmente vazio — CLAUDE.md de subpasta nao deriva diretamente do Brain
consumers: []                     # back-filled pelo brain-map (raro)
manual_edges:                     # OBRIGATORIO em v0.10.0+: cada brain_pointer[] DEVE ter entrada correspondente
                                  # com type: depends_on apontando o path-ancora. Permite ao brain-map materializar
                                  # quem aponta o que entre app e Brain. (Arquivo gerado: AGENTS.md; CLAUDE.md e symlink irmao — v1.29.0+)
  - to: string                    # mesmo path do brain_pointers[].path
    type: depends_on
    rationale: string             # mesma justificativa de brain_pointers[].relevance
    target_section: string | null # secao especifica (se brain_pointers[].path tem #anchor)
---
```

## Camada 1: Instrucoes Globais

Reproduzidas NA INTEGRA em cada AGENTS.md (CLAUDE.md symlink irmao). Conteudo base:

```markdown
## 1. Think Before Coding

Nao assumir. Nao esconder confusao. Explicitar trade-offs.

Antes de implementar:
- Declarar premissas explicitamente. Se incerto, perguntar.
- Se existem multiplas interpretacoes, apresenta-las — nao escolher silenciosamente.
- Se existe abordagem mais simples, dizer. Resistir quando justificado.
- Se algo nao esta claro, parar. Nomear o que confunde. Perguntar.

## 2. Simplicity First

Minimo codigo que resolve o problema. Nada especulativo.

- Sem features alem do pedido.
- Sem abstracoes para codigo de uso unico.
- Sem "flexibilidade" ou "configurabilidade" nao solicitada.
- Sem error handling para cenarios impossiveis.
- Se voce escreveu 200 linhas e poderia ser 50, reescreva.

Pergunte-se: "Um engenheiro senior diria que esta complicado demais?" Se sim, simplifique.

## 3. Surgical Changes

Tocar apenas o necessario. Limpar apenas a propria bagunca.

Ao editar codigo existente:
- Nao "melhorar" codigo adjacente, comentarios ou formatacao.
- Nao refatorar o que nao esta quebrado.
- Seguir o estilo existente, mesmo que faria diferente.
- Se notar dead code pre-existente, mencionar — nao deletar.

Quando suas mudancas criam orfaos:
- Remover imports/variaveis/funcoes que SUAS mudancas tornaram nao-usados.
- Nao remover dead code pre-existente a menos que solicitado.

O teste: toda linha alterada deve rastrear diretamente ao pedido do usuario.

## 4. Goal-Driven Execution

Definir criterios de sucesso. Iterar ate verificar.

Transformar tarefas em objetivos verificaveis:
- "Adicionar validacao" -> "Escrever testes para inputs invalidos, depois faze-los passar"
- "Corrigir o bug" -> "Escrever teste que reproduz, depois faze-lo passar"
- "Refatorar X" -> "Garantir que testes passam antes e depois"

Para tarefas multi-passo, declarar plano breve:
1. [Passo] -> verificar: [check]
2. [Passo] -> verificar: [check]
3. [Passo] -> verificar: [check]
```

### Principios adicionais (globais)

```markdown
## 5. Principios de Qualidade de Codigo

- **DRY** (Don't Repeat Yourself) — eliminar duplicacao de logica, nao de codigo superficial.
- **KISS** (Keep It Simple, Stupid) — preferir solucoes simples a elegantes.
- **YAGNI** (You Aren't Gonna Need It) — nao implementar o que nao foi pedido.
- **SOLID** — Single Responsibility, Open/Closed, Liskov Substitution, Interface Segregation, Dependency Inversion.
- **Object Calisthenics** (quando aplicavel) — restricoes de design para codigo limpo.

## 6. Fonte da Verdade

- Specs e tasks em: `{slug}-brain/sdd/deliveries/`
- Modelagens detalhadas em: `{slug}-brain/modeling/`
- Contratos em: `{slug}-brain/sdd/contracts/`
- ADRs em: `{slug}-brain/gates/`

Sempre consultar o Brain para contexto detalhado. Nunca implementar sem spec.
```

## Camada 2: Instrucoes Especificas

```yaml
specific_instructions:
  context: string                 # descricao contextual da subpasta
  folder_tree: string             # arvore de pastas local com descricoes
  conventions:
    naming: string                # convencoes de nomenclatura locais
    file_organization: string     # organizacao de arquivos
    test_patterns: string         # padroes de teste locais
    import_patterns: string       # padroes de import
  dependencies:
    key_packages: string[]        # pacotes principais com versao
    dev_dependencies: string[]    # dependencias de desenvolvimento
  brain_pointers:                 # apontamentos estrategicos para o Brain
    - section: string             # secao do Brain
      path: string                # path ancora
      relevance: string           # por que e relevante para esta subpasta
  build_and_run:
    dev_command: string           # comando para desenvolvimento local
    build_command: string         # comando para build
    test_command: string          # comando para testes
    lint_command: string | null   # comando para lint
  design_system:                  # apenas para frontend
    active_sub_system: string | null  # marketing | interface | mobile
    tokens_location: string | null    # onde estao os tokens
    component_library: string | null  # biblioteca de componentes
```

---

## Regras de Validacao

1. Instrucoes globais reproduzidas NA INTEGRA — sem truncar.
2. Instrucoes especificas NAO duplicam conteudo do Brain — fazem apontamentos.
3. `brain_pointers` deve referenciar paths existentes no Brain.
4. Na fase Evolving, AGENTS.md e atualizado quando novas specs/tasks surgem (CLAUDE.md symlink reflete automaticamente).
5. Cada AGENTS.md e autocontido — carregavel sem dependencias externas.
6. **Espelhamento `brain_pointers` -> `manual_edges` (v0.10.0+).** Toda entrada de `brain_pointers[]` exige entrada correspondente em `manual_edges[]` (frontmatter) com `type: depends_on`, mesmo `path` em `to`, e mesma `relevance` em `rationale`. claude-md-generator emite ambos atomicamente; brain-map materializa edges `depends_on` (AGENTS.md de subpasta -> artefato do Brain) a partir de `manual_edges`. Sem essa entrada, o ponteiro fica orfão no grafo.
7. **Arquivo fisico AGENTS.md + symlink CLAUDE.md (v1.29.0+).** O gerador escreve APENAS AGENTS.md; CLAUDE.md e um symlink relativo no mesmo diretorio (`ln -s AGENTS.md CLAUDE.md`). Ver `_core/SUBSTRATE_FILENAME_PROTOCOL.md` (INV-1..6).
