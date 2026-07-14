# {project_name} — Projeto

**Slug:** {slug}
**Plugin:** dimmy-dev v{plugin_version}
**Autor:** {author_name} <{author_email}>
**Criado em:** {created_at_date}
**Briefing atual:** {briefing_version}

> **⚠️ Manutencao canonica (v1.9.0+) — este arquivo e vivo.** Toda migracao do plugin deve atualizar:
> 1. Linha `**Plugin:** dimmy-dev vX.Y.Z` (sincronizar com `{slug}-brain/metadata.yaml#plugin_version`)
> 2. Linha `**Briefing atual:** vX.Y.Z` quando briefing bumpa
> 3. Secao "Estrutura do Projeto" quando pastas/arquivos novos materializam (Brain, App, core/, _strategic/)
> 4. Secao "Pasta `core/` — Apontamentos Vivos" quando `/ingest --from-core` registra apontamento
> 5. Secao "Pasta `_strategic/` — Mappings Vivos" quando `/strategic-map` materializa SM (v1.20.0+)
>
> Estas atualizacoes sao automatizadas pelo agente `project-structure-curator` (sub-passo do `/brain-map rebuild`). Operador nao precisa editar manualmente — apenas rodar `/brain-map rebuild` apos qualquer mudanca estrutural significativa.

---

## Descricao

{project_description}

---

## Estrutura do Projeto

> **Vivo (v1.9.0+):** esta secao reflete o estado real do projeto materializado. Mantida automaticamente pelo `project-structure-curator` apos cada `/brain-map rebuild`. Cada linha tem comentario enxuto extraido do `node_index[node_id].canonical_description` do grafo materializado.

```
{repo_root}/
├── AGENTS.md                          # Este arquivo — mapa raiz do projeto (vivo; CLAUDE.md e symlink -> AGENTS.md, v1.29.0+)
├── CLAUDE.md -> AGENTS.md             # Symlink para compatibilidade Claude Code (v1.29.0+)
├── {slug}-app/                        # Codigo executavel da aplicacao
├── {slug}-brain/                      # Fonte da verdade documental canonica (Brain)
│   ├── metadata.yaml                  # Lastro canonico: slug, repo, autor, active_track, product_locales
│   ├── AGENTS.md                      # Mapa de navegacao do Brain (indice de artefatos; CLAUDE.md symlink -> AGENTS.md, v1.29.0+)
│   ├── briefing/                      # Briefing estruturado do produto
│   │   └── briefing.md                # Briefing trunk (vazio na inicializacao)
│   ├── modeling/                      # Modelagens das lentes em 8 ondas (preenche conforme modela)
│   ├── gates/                         # ADRs dos gates (Architecture + Stack)
│   ├── reviews/                       # Relatorios de wave-review e spec-review
│   ├── sdd/                           # Spec-Driven Development (deliveries, plans, tasks)
│   ├── specs/                         # Specs executaveis
│   ├── evolution/                     # Bug log e ADR revisions
│   ├── roadmap/                       # Roadmap do projeto
│   ├── operational/                   # Logs operacionais
│   └── _graph/                        # Grafo materializado (edges.yaml + index.yaml + history/)
├── core/                              # Verdade empirica complementar (v1.8.0+ — mockups, relatorios, decision logs)
│   └── README.md                      # Convencao da pasta core/
└── _strategic/                        # Mappings estrategicos paralelos (v1.20.0+, sibling de core/ — lazy)
    └── (vazia ate primeira invocacao de `/strategic-map`)
```

> **Esta arvore cresce conforme o projeto materializa.** Curator adiciona dinamicamente: pastas/subpastas/arquivos do Brain (lentes da modelagem, deliveries, specs, tasks, ADRs); subpastas do App; temas apontados em `core/` (todos os arquivos + subpastas); Strategic Mappings em `_strategic/<slug>/` (v1.20.0+, lazy — materializa apenas quando operador invoca `/strategic-map`). Pastas vazias (`.gitkeep` apenas) sao suprimidas ate ganhar conteudo.

---

## Repositorios

| Repo | URL |
|------|-----|
| Projeto (single-repo v1.9.0+) | {repo_url_project} |

> **Single-repo canonico (v1.9.0+):** o `{repo_root}/` e um unico repositorio git cobrindo `{slug}-brain/`, `{slug}-app/`, `core/` e demais arquivos. Anterior a v1.9.0 o plugin canonizava dois repos separados (`{slug}-app/` + `{slug}-brain/`) — esquema consolidado em um unico repo via migracao `v1.8.1-to-v1.9.0`.

**Committer canonico (v1.9.0+):** `git config user.name` e `user.email` do repo sao sincronizados automaticamente com `{slug}-brain/metadata.yaml#git_author` pelo agente `git-ops` antes de cada commit. Configuracao global do git do operador e ignorada — sempre prevalece o committer declarado no metadata do projeto.

---

## Idioma do Produto

| Campo | Valor |
|-------|-------|
| Primary locale | {primary_locale} |
| Supported locales | {supported_locales} |
| RTL locales | {rtl_locales} |
| Expansion strategy | {expansion_strategy} |

---

## Fontes da Verdade — Brain + core/ + _strategic/

O projeto tem **fontes da verdade canonicas complementares** com semanticas distintas:

**1. Brain (`{slug}-brain/`) — Verdade Documental Canonica.** Autoridade narrativa e organizada. Toda modelagem, decisao arquitetural, spec, plano e log vive la. O codigo em `{slug}-app/` e projecao da verdade modelada no Brain.

**2. `core/` — Verdade Empirica Complementar (v1.8.0+).** Validacoes pre-modelagem com snippets executaveis, schemas validados empiricamente, JSONs de saida reais, decision logs com rastreabilidade completa. **Apontado pelo briefing** quando uma capability tem detalhamento implementacional alem do narrativo, via `/ingest --from-core`. Politica canonica: durante a modelagem, **divergencias entre briefing e `core/` sao resolvidas pelos artefatos do `core/` como fonte da verdade empirica** — o briefing carrega a narrativa canonica, o `core/` carrega o lastro operacional validado.

**3. `_strategic/` — Camada Estrategica Paralela (v1.20.0+, sibling de `core/`).** Strategic Mappings (SM) — modelos conceituais estruturados (positioning landscape, segmentation matrix, stack options, compliance map, etc.) materializados via `/strategic-map`. **Nao herda contrato pre-canonical -> canonical de `core/`** — SM e transversal, removivel a qualquer momento sem afetar o substrato canonico em `{slug}-brain/`. Canonizacao opcional via `/canonize` quando mapping deve influenciar briefing. Pasta materializada lazy na primeira invocacao de `/strategic-map`.

**Entrada canonica para qualquer agente (Principio 16 — graph-first):**

```yaml
graph_entry_points:
  edges:     "{slug}-brain/_graph/edges.yaml"
  index:     "{slug}-brain/_graph/index.yaml"
  brain_map: "{slug}-brain/AGENTS.md"   # CLAUDE.md symlink -> AGENTS.md (v1.29.0+)
```

---

## Pasta `core/` — Apontamentos Vivos

> **Vivo (v1.9.0+):** esta tabela reflete apontamentos canonicos registrados via `/ingest --from-core`. Mantida automaticamente pelo `project-structure-curator`. Operador nao precisa editar manualmente.

| Tema/Arquivo | Tipo | Apontado em | Drift |
|--------------|------|-------------|-------|

> Tabela vazia na inicializacao. Curator preenche conforme `/ingest --from-core` registra apontamentos. Lentes da modelagem (Ondas 0-8) **consultam `core/` obrigatoriamente** para detalhamento implementacional quando o briefing apontar.

**Convencao de agrupamento:**
- **>= 3 artefatos** com mesmo `canonical_topic` apontados -> mostra como **tema completo** (`core/{tema}/` na coluna)
- **< 3 artefatos** -> mostra arquivos individuais com path direto
- **Coluna `Drift`** = severidade do `core_drift_index` (info | medium | high | critical | none)

Detalhes da convencao em `core/README.md` e na doutrina canonica do plugin: `dimmy-dev/_core/CORE_FOLDER_PROTOCOL.md`.

---

## Pasta `_strategic/` — Mappings Vivos

> **Vivo (v1.20.0+):** esta tabela reflete Strategic Mappings materializados via `/strategic-map`. Mantida automaticamente pelo `project-structure-curator`. Operador nao precisa editar manualmente.

| Slug do Mapping | Densidade | Apontado em | Estado |
|-----------------|-----------|-------------|--------|

> Tabela vazia na inicializacao. Curator preenche conforme `/strategic-map <slug>` materializa novos SMs. SMs sao **pre-canonical por default** — apontados no briefing apenas via `/canonize` explicito. Path canonico v1.20.0+: `_strategic/<slug>/` (sibling de `core/` no repo root, nao mais subpasta de `core/`).

**Distincao semantica de `core/`:**
- `core/` carrega contrato pre-canonical -> canonical obrigatorio (artefatos candidatos a canonizacao no briefing).
- `_strategic/` e camada paralela transversal — extrai estrategia para uso externo, removivel a qualquer momento.

Detalhes em `dimmy-dev/_core/STRATEGIC_MAPPING_PROTOCOL.md`.

---

## Track Ativa

```yaml
active_track:
  type: trunk
  branch_slug: null
```

Mudanca de track somente via `/track`. Estado canonico em `{slug}-brain/metadata.yaml#active_track`.

---

## Fluxo de Trabalho

```
/product-vision        Product Vision Writer -> core/product-vision/ (pre-briefing, opt-in; narrativa de visao de produto)
/architecture-vision   Architecture Vision Writer -> core/architecture-vision/ (v1.43.0+, opt-in; apos product-vision, antes de harness+system-planes; cobre a visao de produto cruzando 9 Harness Dimensions x 14 Integration Planes, nao-vinculante)
/ingest                Ingere descricao do produto no briefing
/ingest --from-core    Absorve artefato de core/ no briefing (v1.8.0+)
/canonize              Destila artefato de core/ no briefing (alias de /ingest --from-core)
/foresight             Sugestoes de expansao do briefing
/radar                 Cobertura do briefing vs lentes + drift Brain x core/ (v1.8.0+)
/harness               Cognitive Harness Designer -> core/harness/ (v1.21.0+, opt-in)
/system-planes         System Integration Planes Designer -> core/system-planes/ (v1.21.0+, opt-in)
/data-vision           Data & Analytics Vision Designer -> core/data-vision/ (v1.46.0+, opt-in; pre-gate V1-V3; 11 Data Domains + _boundary-map; apos system-planes, antes de devops)
/devops                DevOps & Delivery Architect -> core/devops/ (v1.44.0+, opt-in; pre-gate D1-D5; apos data-vision, antes de security)
/security              Security Posture Designer -> core/security/ (v1.27.0+, opt-in; por ultimo, apos harness+system-planes+data-vision+devops, antes de readiness)
/readiness             Prontidao para modelagem
/dag                   Decision Axes Gate por onda
/model                 Avanca modelagem de uma onda
/wave-review           Revisa onda concluida
/gate-arch             Architecture Decision Gate (entre Onda 1 e 2)
/gate-stack            Stack Decision Gate (entre Onda 7 e 8)
/phase2                Fase 2 pos-Stack Gate
/spec                  Gera spec de fatia (SDD)
/plan                  Gera plano de implementacao
/task                  Decompoe fatia em tasks
/implement             Executa task
/review                Revisa implementacao
/status                Status atual do projeto
/brain-map             Rebuild do grafo materializado (invoca project-structure-curator no passo final — v1.9.0+)
/commit                Commit local (sincroniza git config user.* com metadata.yaml#git_author — v1.9.0+)
/push                  Push para repositorio remoto (repositories.project)
/pr                    Cria PR (repositories.project)
/repo-config           Configura repositories.project (v1.9.0+ — substituiu --app/--brain)
```
