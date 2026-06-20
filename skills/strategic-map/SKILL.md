---
description: "Cria Strategic Mapping em _strategic/{slug}/ sibling de core/ no repo root (v1.20.0+) — mapeamento estrategico vivo, opt-in, auditavel. Tripartite canonica: README.md + subpastas tematicas + _definitions/ (reservada). Pasta agregadora _strategic/ materializada lazy na primeira invocacao como sibling de core/, separada semanticamente de Empirical Canonical (camada paralela transversal sem contrato pre-canonical -> canonical). Agente strategic-mapper consulta briefing, aplica 4 invariantes da abstracao (skill strategic-abstraction), heuristica de densidade (skill strategic-mapping-folder-structure), auditor agnostico (skill strategic-abstraction-audit). Human-gate antes de criar. Argumentos _definitions e _strategic sao bloqueados como slug. Casos de uso: positioning landscape, segmentation matrix, stack options, compliance map, acquisition matrix, pricing logic map."
argument-hint: "<slug-mapping> [--topic '<descricao>'] [--themes 'tema1,tema2,...'] [--dry-run]"
non_user_invocable: false
protocol_skill_role: public_invocable
allowed-tools:
  - Read
  - Write
  - Edit
  - Glob
  - Grep
  - Bash
---

# /strategic-map — Criacao de Strategic Mapping em `_strategic/` (sibling de `core/`)

## Contexto

Operador quer estruturar conhecimento estrategico vivo dentro de `_strategic/{tema}/` (v1.20.0+, sibling de `core/` no repo root). Strategic Mapping (SM) e capacidade canonica do plugin **paralela a Empirical Canonical**:

| Capacidade | Captura |
|---|---|
| `/empirical` | Prova de execucao validada (raspagem testada, API integrada, fluxo medido) |
| `/strategic-map` | Modelo conceitual estruturado (concorrentes mapeados, opcoes de stack analisadas, taxonomia de personas) |

SM e **opt-in puro** — plugin funciona identicamente sem nunca chamar `/strategic-map`. Capacidade ativa apenas quando operador invoca explicitamente.

## Argumentos

### Forma 1 — Criacao basica

```bash
/strategic-map <slug-mapping>
```

Exemplos:

```bash
/strategic-map competitive-landscape
/strategic-map segmentation-matrix
/strategic-map stack-options
/strategic-map compliance-map
/strategic-map acquisition-matrix
/strategic-map pricing-logic
```

Agente le briefing, propoe subdivisao tematica natural baseada no dominio mapeado + heuristica de densidade <8/8-20/>20kB.

### Forma 2 — Com descricao curta

```bash
/strategic-map <slug-mapping> --topic "<descricao>"
```

Exemplos:

```bash
/strategic-map competitive-landscape --topic "concorrentes diretos B2B + adjacentes + substitutos non-consumption"
/strategic-map stack-options --topic "frontend React vs Vue vs Svelte; backend Node vs Go vs Rust"
```

`--topic` ajuda agente a propor subdivisao tematica precisa quando briefing nao tem contexto suficiente.

### Forma 3 — Com temas pre-sugeridos

```bash
/strategic-map <slug-mapping> --themes "tema1,tema2,tema3"
```

Exemplos:

```bash
/strategic-map competitive-landscape --themes "direct,adjacent,substitutes,non-consumption"
/strategic-map stack-options --themes "frontend,backend,data-layer,infra,observability"
```

Operador ja sabe a decomposicao desejada. Agente honra os temas mas ainda aplica auditoria interna dos 4 invariantes.

### Forma 4 — Dry-run

```bash
/strategic-map <slug-mapping> --dry-run
```

Mostra proposta de estrutura sem criar arquivos. Util para preview antes de comprometer.

## Argumentos bloqueados

```bash
/strategic-map _definitions   # BLOQUEADO
/strategic-map _strategic     # BLOQUEADO (v1.20.0+)
```

Slugs `_definitions` e `_strategic` sao **reservados**:
- `_definitions` reserva a pasta de vocabulario controlado dentro de cada mapping.
- `_strategic` reserva a pasta agregadora canonica que agrupa todos os Strategic Mappings em `{repo-root}/_strategic/` sibling de `core/`.

Skill bloqueia com mensagem canonica e sugere alternativas.

## Comportamento

1. **Validacao do slug** (kebab-case, max 50 chars, sem `_definitions`, sem `_strategic`, sem colisao com `_strategic/<slug>/` existente).
2. **Brain Root Resolution** + **Active Track Gating** (somente trunk).
3. **Leitura do briefing** + **glossario canonico** (P16 graph-first).
4. **Consulta as 3 skills doutrinarias internas**:
   - `skills/strategic-abstraction/` (4 invariantes).
   - `skills/strategic-mapping-folder-structure/` (heuristica densidade).
   - `skills/strategic-abstraction-audit/` (auditor pre-criacao).
5. **Lazy materialization da pasta agregadora `_strategic/`** (sibling de `core/` no repo root) se ainda nao existir (criacao silenciosa + `.gitkeep`).
6. **Proposta tripartite** (README.md + N subpastas tematicas + `_definitions/` vazia reservada).
7. **Human-gate explicito** com formato compacto.
8. **Auditoria interna pre-criacao** dos 4 invariantes sobre a proposta confirmada.
9. **Criacao dos arquivos** via `Write` em `_strategic/<slug>/` (hook injeta header canonico com `canonical_topic: strategic_mapping`).
10. **Confirmacao + proximos passos** (sugere usar `/strategic-def` para definicoes e `/canonize` quando maduro).

## Estrutura criada

```
{repo-root}/_strategic/<slug-mapping>/
├── README.md                    # Mapping raiz (sumario + estrutura + status)
├── <tema-1>/
│   └── README.md                # Stub tematico inicial
├── <tema-2>/
│   └── README.md
├── ...
└── _definitions/                # Pasta reservada (vazia, cresce via /strategic-def)
    └── .gitkeep
```

Cada arquivo `.md` recebe automaticamente:
- Header canonico de 9 campos (via hook PostToolUse).
- Campo `canonical_topic: strategic_mapping` (distingue de Empirical Canonical).
- `pointed_from_briefing: false` (estado pre-canonical default).

## Estado pre-canonical

Apos criacao, mapping vive em `_strategic/` **sem apontamento no briefing**. Operador desenvolve mapping (preenche subpastas tematicas com analise estruturada, adiciona definicoes via `/strategic-def`) ate maturidade.

Quando mapping deve influenciar briefing, operador canoniza:

```bash
/canonize <slug-mapping>
```

(Alias historico equivalente: `/ingest --from-core <slug-mapping>` — comportamento identico ao Empirical Canonical.)

## Idempotencia

Se `_strategic/<slug>/` ja existe, skill oferece:
- **abort:** nao tocar (default seguro).
- **extend:** adicionar nova subpasta tematica ou definicao via comandos complementares.

Em v1.20.0, extend formal nao e suportado pelo `/strategic-map` adicional — operador adiciona subpastas manualmente ou via `/strategic-def` para o `_definitions/`.

## Pasta agregadora `_strategic/` (v1.20.0+)

A partir de v1.20.0, todos os Strategic Mappings vivem dentro da pasta agregadora canonica `_strategic/`, **sibling de `core/` no repo root**. A pasta:

- **E materializada lazy** na primeira invocacao de `/strategic-map` ou `/strategic-def` em um projeto — nao existe ate o primeiro SM ser criado.
- **Vive como sibling de `core/`**, separada semanticamente: `core/` carrega contrato pre-canonical -> canonical obrigatorio (Empirical), enquanto `_strategic/` e camada paralela transversal sem esse contrato (SM e removivel a qualquer momento sem afetar o substrato canonico em `{slug}-brain/`).
- **Carrega `.gitkeep`** para preservar a pasta agregadora em git mesmo se algum dia vazia.
- **Tem slug `_strategic` bloqueado** como argumento de `/strategic-map` — colisao gera mensagem canonica.

Trajetoria historica: v1.17.0–v1.18.0 SMs viviam em `core/<slug-mapping>/` (raiz, lado a lado com Empirical Canonical). v1.19.0 movimentou para subpasta agregadora `core/_strategic/<slug-mapping>/`. v1.20.0 realocou a pasta agregadora para `_strategic/` sibling de `core/` via `migrations/v1.19.0-to-v1.20.0.md`. Projetos materializados em versoes anteriores precisam rodar `/migrate-project` para conformar (cadeia v1.18.0->v1.19.0->v1.20.0 quando aplicavel).

## Coexistencia com Empirical Canonical

`core/` e `_strategic/` vivem como **siblings no repo root**, separados semanticamente:

```
{repo-root}/
├── core/                            # Verdade empirica candidata a canonizacao
│   ├── linkedin-scraping/           # Empirical Canonical (canonical_topic: empirical_proof)
│   │   ├── pipeline.md
│   │   └── logs/
│   └── partner-discovery/           # Empirical Canonical (Empirical complexo, sem _definitions)
│       ├── README.md
│       └── ...
└── _strategic/                      # Mappings estrategicos paralelos (v1.20.0+, sibling de core/)
    └── competitive-landscape/       # Strategic Mapping (canonical_topic: strategic_mapping)
        ├── README.md
        ├── direct/
        ├── adjacent/
        └── _definitions/
```

Distincao automatica via `canonical_topic` no header canonico + **path raiz distinto** (`_strategic/<slug>/` sibling para SM, `core/<slug>/` para Empirical). Pasta `_definitions/` reservada apenas para SM.

## Densidade alvo

| Densidade | Subdivisao recomendada |
|---|---|
| **Trivial (<8kB total)** | README.md unico, sem subpastas tematicas |
| **Medium (8-20kB)** | README.md + 2-4 subpastas tematicas, 1-2 arquivos cada |
| **High (>20kB)** | README.md + 4-8 subpastas tematicas, arquivos atomicos por eixo. Considerar fragmentar README via P19 se cruzar 20kB tokens. |

Heuristica detalhada em `skills/strategic-mapping-folder-structure/SKILL.md`.

## Os 4 invariantes (resumo)

Skill consulta `skills/strategic-abstraction/` antes da proposta:

1. **Vocabulario canonico de mercado prevalece** (DDD, TAM, Strangler Fig, etc.).
2. **Prosa densa, nao bullets soltos** (bullets so para enumeracoes discretas).
3. **Trade-offs explicitos** (vantagens E desvantagens por opcao).
4. **Ancoragem em definicoes** (termos nao-triviais -> `_definitions/{termo}.md`).

Auditoria pre-criacao detecta violacoes destes invariantes na proposta antes de escrever arquivos.

## Quando usar

- Mapear concorrentes (positioning landscape).
- Estruturar personas + jobs-to-be-done (segmentation matrix).
- Catalogar opcoes de stack com trade-offs (stack options).
- Mapear regulacoes incidentes por jurisdicao (compliance map).
- Catalogar canais de aquisicao com economics (acquisition matrix).
- Estruturar narrativa de pricing por arquetipo de cliente (pricing logic map).

## Quando NAO usar

- Para capturar prova de execucao validada -> `/empirical`.
- Para descrever produto narrativamente -> `/ingest`.
- Para tomar decisao arquitetural irreversivel -> modelagem + gates.
- Para spec executavel -> `/spec`.
- Para glossario emergente do projeto -> deixar GDD nomear via `/ingest`.

## Referencias

- Protocolo canonico: `_core/STRATEGIC_MAPPING_PROTOCOL.md`
- Agente: `agents/transversal/strategic-mapper.md`
- Skill complementar: `skills/strategic-def/SKILL.md` (`/strategic-def`)
- Schemas: `schemas/strategic-mapping/strategic-mapping-schema.md`, `schemas/strategic-mapping/strategic-abstraction-audit-schema.md`
- Template: `templates/strategic-mapping-readme.md`
- Skills doutrinarias internas:
  - `skills/strategic-abstraction/SKILL.md`
  - `skills/strategic-mapping-folder-structure/SKILL.md`
  - `skills/strategic-abstraction-audit/SKILL.md`

## Versionamento

| Versao | Data | Mudancas |
|---|---|---|
| 1.2.0 | 2026-06-02 | Mudanca canonica em v1.20.0 do plugin: pasta agregadora SM realocada de `core/_strategic/` para `_strategic/` sibling de `core/` no repo root. Separacao semantica completa de Empirical Canonical — `core/` carrega contrato pre-canonical -> canonical, `_strategic/` e camada paralela transversal. Descricao do frontmatter atualizada. Estrutura criada cita `{repo-root}/_strategic/<slug-mapping>/`. Secao "Coexistencia com Empirical Canonical" reescrita mostrando `core/` e `_strategic/` como siblings no repo root, nao mais em niveis hierarquicos dentro de `core/`. Secao "Pasta agregadora" atualizada com trajetoria historica (v1.17 raiz -> v1.19 subpasta -> v1.20 sibling). |
| 1.1.0 | 2026-05-31 | Mudanca canonica em v1.19.0 do plugin: SMs movidos de `core/<slug>/` para `core/_strategic/<slug>/` (historico — em v1.20.0 a pasta agregadora foi realocada para `_strategic/` sibling de `core/`). Pasta agregadora `_strategic/` materializada lazy na primeira invocacao. Slug `_strategic` adicionado a lista de slugs reservados. Coexistencia com Empirical Canonical em niveis hierarquicos distintos. |
| 1.0.0 | 2026-05-29 | Skill introduzida em v1.17.0 do plugin. Cria SM em `core/{slug}/` com estrutura tripartite. Bloqueia `_definitions` como argumento. Human-gate explicito. Auditoria interna pre-criacao dos 4 invariantes. |
