# BRANCH_FOLDER_NAMING — Protocolo Canonico de Nomeacao de Branches (v1.7.0+)

**Tipo:** Protocolo canonico
**Consumidores:** `skills/track`, `evolving-router`, `evolving-feature`, `evolving-bugfix`, `brain-map`, `spec-reviewer`, `wave-reviewer`, `migrate-project`
**Schemas relacionados:** `schemas/project/metadata-schema.md` (campo `tracks.branches[{slug}].index`).

---

## Problema que este protocolo resolve

Antes de v1.7.0, pastas de branch usavam apenas o slug semantico
(`branches/add-pix/`). Em projetos com varias branches, a ordem cronologica
de criacao ficava implicita — para entender se a branch 9 toca algo da
branch 5, o operador (e os agentes) precisava consultar
`branch-manifest.md#created_at` de cada branch.

**Falta de informacao visual instantanea** sobre cronologia gerava friccao
em projetos de media/longa duracao com branches sobrepostas.

---

## Solucao canonica

Pastas de branch usam prefixo numerico cronologico `{NNN}-{slug}` no
filesystem (zero-padded para 3 digitos). O **`branch_slug` canonico**
(sem prefixo) continua sendo a identidade da branch em manifestos, anchors,
grafo, cohesive sets e referencias cruzadas.

```
{slug}-brain/
├── briefing/branches/
│   ├── 001-add-pix/                          # NNN-{slug}
│   │   ├── branch-briefing.md                # frontmatter.branch_ref: "add-pix"
│   │   ├── branch-manifest.md                # frontmatter.branch_slug: "add-pix"
│   │   └── branch-briefing/parts/            # se fragmentar por P19
│   ├── 002-refund-flow/
│   │   ├── branch-briefing.md                # frontmatter.branch_ref: "refund-flow"
│   │   └── branch-manifest.md
│   └── 003-multi-currency/
├── modeling/branches/
│   ├── 001-add-pix/                          # mesma branch — mesmo NNN em todas as fases
│   │   └── wave-{N}/...
│   └── 002-refund-flow/...
├── gates/branches/
│   ├── 001-add-pix/{architecture|stack}/...
│   └── ...
├── sdd/branches/{NNN}-{slug}/{deliveries|plans|tasks}/...
├── specs/branches/{NNN}-{slug}/{spec_id}.md
└── reviews/branches/{NNN}-{slug}/...
```

**Princípio:** uma branch e UNA (Principio 18). O mesmo `NNN` aparece em
todas as fases que a branch tocar — uniformidade vertical.

---

## Formato `NNN`

| Campo            | Regra                                                                  |
|------------------|------------------------------------------------------------------------|
| Largura          | **3 digitos** zero-padded (`001`, `002`, ..., `999`).                  |
| Origem do indice | `metadata.yaml#tracks.branches[{slug}].index` — auto-atribuido na criacao da branch pela skill `/track`. |
| Reuso            | **Nunca reusar.** Branch abandonada/mergeada preserva seu indice — proxima branch usa o proximo numero disponivel. |
| Limite           | 999 branches por projeto antes de re-pensar topologia (extremamente raro). Acima disso, eleva para 4 digitos via nova migracao. |

### Identidade canonica preservada

O `branch_slug` canonico (sem prefixo) continua sendo a identidade:

- `branch-manifest.md#branch_slug` = `add-pix` (nao `001-add-pix`).
- `branch_ref` em frontmatter de qualquer artefato = `add-pix`.
- Cohesive set IDs = `cs-branch-briefing-add-pix` (nao `cs-branch-briefing-001-add-pix`).
- Anchors em frontmatter (`sources[]`, `consumers[]`) tipam paths completos com prefixo, mas o slug logico nas mensagens permanece sem prefixo.

---

## Auto-atribuicao do indice (skill `/track`)

Quando a skill `/track {slug}` registra uma nova branch:

1. Le `metadata.yaml#tracks.branches[]` — lista existente.
2. Encontra o maior `index` ja atribuido (`max_index`). Se vazio: `max_index = 0`.
3. Atribui `index = max_index + 1` ao novo registro.
4. Materializa pasta filesystem como `{NNN}-{slug}` em todas as fases que a branch tocar (sob demanda — pasta esparsa, criada apenas quando a branch grava algo naquela fase).

```yaml
# metadata.yaml#tracks.branches snippet
tracks:
  trunk: {...}
  branches:
    add-pix:
      index: 1
      created_at: "2026-06-01T14:23:55+00:00"
      status: active
      last_activity_at: "2026-06-02T18:01:12+00:00"
    refund-flow:
      index: 2
      created_at: "2026-06-05T09:11:33+00:00"
      status: active
```

---

## Path Resolution

Quando um agente precisa descobrir o path filesystem de uma branch a partir
do `branch_slug` canonico:

**Caminho rapido (preferido):** consultar `metadata.yaml#tracks.branches[{slug}].index` e construir
`{NNN}-{slug}`.

**Fallback (sem metadata acessivel):** glob `branches/*-{slug}/` na fase
correspondente. Espera-se 0 ou 1 match.

```python
# Pseudo-codigo
def resolve_branch_folder(brain_root, phase, branch_slug):
    metadata = read_yaml(f"{brain_root}/metadata.yaml")
    branch_meta = metadata["tracks"]["branches"].get(branch_slug)
    if branch_meta and "index" in branch_meta:
        nnn = f"{branch_meta['index']:03d}"
        return f"{brain_root}/{phase}/branches/{nnn}-{branch_slug}"
    # Fallback
    matches = glob(f"{brain_root}/{phase}/branches/*-{branch_slug}")
    if len(matches) == 1:
        return matches[0]
    if len(matches) == 0:
        return None  # branch nao escreveu nesta fase ainda
    raise AmbiguousBranchPath(matches)
```

---

## Auto-migracao para projetos materializados (v1.6.x → v1.7.0)

Projetos materializados em v1.6.x cujas branches usam pastas sem prefixo
(`branches/add-pix/`) sao auto-migrados pela skill `/migrate-project`
(migration v1.6.1-to-v1.7.0):

1. **Ordenar branches existentes por `created_at` ascendente** (timestamp do `branch-manifest.md`).
2. **Atribuir indices `001`, `002`, ...** na ordem cronologica.
3. **Renomear pasta** em todas as fases que a branch tocou (`mv branches/{slug}/ branches/{NNN}-{slug}/`).
4. **Atualizar `metadata.yaml#tracks.branches[{slug}].index`** com o indice atribuido.
5. **Atualizar `_graph/edges.yaml`** — paths em anchors `source` e `target` ganham o prefixo. `brain-map` deteta os renames e materializa as atualizacoes.

Branches **mergeadas/abandoned** tambem ganham prefixo — historico cronologico preservado.

---

## Identidade vs filesystem — resumo

| Onde aparece               | Forma                          | Exemplo                       |
|----------------------------|--------------------------------|-------------------------------|
| Pasta filesystem           | `{NNN}-{slug}`                 | `001-add-pix/`                |
| `branch_slug` canonico     | `{slug}` sem prefixo           | `add-pix`                     |
| `branch_ref` em frontmatter| `{slug}` sem prefixo           | `add-pix`                     |
| Cohesive set ID            | `cs-branch-briefing-{slug}`    | `cs-branch-briefing-add-pix`  |
| Skill argument             | `{slug}` sem prefixo           | `/track add-pix`              |
| `metadata.yaml#tracks.branches[]` chave | `{slug}` sem prefixo | `add-pix:`                    |
| `metadata.yaml#tracks.branches[{slug}].index` | inteiro | `1`                           |

**Regra de outro:** quando ler nome de branch em documento ou conversa, o
operador sempre fala em `{slug}` canonico. O prefixo `NNN` e detalhe de
filesystem para ordem visual.

---

## Anti-padroes

| Anti-padrao                                                | Por que e ruim                                                                  |
|------------------------------------------------------------|----------------------------------------------------------------------------------|
| Usar `001-add-pix` como `branch_slug` em manifestos        | Quebra identidade canonica. Manifestos cross-fase ficariam acoplados ao prefixo. |
| Reusar indice de branch abandonada                          | Auditoria temporal fica confusa. Indices sao monotonicos por projeto.            |
| Renomear branch e mudar o prefixo                          | Cronologia se preserva, o prefixo nao. Renomear branch = renomear slug; prefixo permanece. |
| Atribuir prefixo "criativo" tipo `feat-001-add-pix`        | Quebra o regex `^\d{3}-[a-z0-9-]+$` esperado por resolvers.                      |
| Misturar branches com e sem prefixo no mesmo projeto       | Inconsistencia. Auto-migracao garante uniformidade — se detectar mistura, e bug. |
