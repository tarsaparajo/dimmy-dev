---
description: "Heuristica canonica de decomposicao em subpastas tematicas do Strategic Mapping (v1.17.0+) — declara faixas de densidade alvo <8kB / 8-20kB / >20kB e a regra de subdivisao em cada faixa. Consumida internamente por strategic-mapper antes de propor estrutura tripartite. Skill de referencia, nao invocavel diretamente."
argument-hint: ""
allowed-tools:
  - Read
non_user_invocable: true
protocol_skill_role: internal_canonical_reference
---

# /strategic-mapping-folder-structure — Heuristica de Decomposicao em Subpastas Tematicas

## Contexto

Esta skill declara a **heuristica canonica de densidade** para subdividir Strategic Mapping (SM) em subpastas tematicas. Foi introduzida em **v1.17.0** como skill de referencia interna consumida pelo `strategic-mapper`.

**Nao invocavel diretamente pelo operador.** Calibra subdivisao tematica conforme volume estrategico estimado.

## Filosofia

Subdivisao em subpastas tematicas reflete **decomposicao estrategica natural do dominio mapeado**, NAO contagem mecanica de arquivos. Mapping com 3 concorrentes diretos relevantes vive em 1 arquivo denso; mapping com 12 concorrentes em 4 quadrantes vive distribuido.

A heuristica de densidade orienta:

1. **Quantos eixos** de decomposicao sao apropriados.
2. **Quao granular** cada eixo deve ser.
3. **Quando fragmentar via P19** (`>20kB tokens` em arquivo individual).

Forma serve a navegabilidade, nao ao formato. Cada mapping pede granularidade propria — a heuristica calibra, nao prescreve.

## As 3 faixas canonicas

### Faixa 1 — Trivial (<8kB total)

**Quando:** mapping cobre dominio pequeno (poucos atores, poucas opcoes, dominio nicho).

**Estrutura:**

```
_strategic/<slug>/
├── README.md              # Mapping inteiro (sumario + analise + definicoes ancoradas)
└── _definitions/          # Reservada (vazia ou com 1-2 definicoes basicas)
    └── .gitkeep
```

**Sem subpastas tematicas.** README carrega o mapping completo em paragrafos densos. Subdivisao seria fragmentar prematuramente — operador navega arquivo unico mais rapido que multiplos arquivos pequenos.

**Exemplos canonicos:**
- Mapping de 2-3 concorrentes especificos com analise focada.
- Mapping de uma decisao tecnica binaria (Opcao A vs Opcao B).
- Mapping de uma regulacao incidente unica (ex.: GDPR aplicado ao projeto).

**Anti-padrao:** forcar subpastas tematicas quando densidade nao justifica. Inflacao estrutural quebra navegabilidade.

### Faixa 2 — Medium (8-20kB total)

**Quando:** mapping cobre dominio com 2-4 eixos naturais de decomposicao (jornada com 3 estagios, segmento com 4 personas, stack com 3 camadas).

**Estrutura:**

```
_strategic/<slug>/
├── README.md              # Sumario + estrutura + status (NAO carrega analise principal)
├── <tema-1>/
│   └── README.md          # Analise estruturada do tema 1
├── <tema-2>/
│   └── README.md          # Analise estruturada do tema 2
├── <tema-3>/
│   └── README.md          # Analise estruturada do tema 3
└── _definitions/
    ├── <termo-1>.md
    └── <termo-2>.md
```

**README raiz e sumario navegacional** — aponta para subpastas tematicas + status + definicoes. Analise principal vive nas subpastas.

**Granularidade alvo por subpasta:** 1-2 arquivos. Se uma subpasta passa de 3-4 arquivos densos, considerar fragmentar em subpastas adjacentes.

**Exemplos canonicos:**
- Positioning landscape com 3-4 quadrantes (direct/adjacent/substitutes/non-consumption).
- Segmentation matrix com 3-4 personas.
- Stack options com 3-4 camadas (frontend/backend/data).
- Pricing logic map com 3-4 arquetipos de cliente.

**Anti-padrao:** README raiz que tenta carregar analise principal alem do sumario — quebra contrato da faixa (analise vive distribuida).

### Faixa 3 — High (>20kB total)

**Quando:** mapping cobre dominio amplo com 4-8 eixos naturais + sub-eixos relevantes (15+ concorrentes em 5 categorias, stack candidata completa com observability/security/data, compliance map multi-jurisdicional).

**Estrutura:**

```
_strategic/<slug>/
├── README.md              # Indice navegacional (pode ser cs-index se cruzar 20kB tokens)
├── <tema-1>/
│   ├── README.md          # Sumario do tema 1
│   ├── <sub-tema-1.1>.md
│   ├── <sub-tema-1.2>.md
│   └── <sub-tema-1.3>.md
├── <tema-2>/
│   ├── README.md
│   ├── <sub-tema-2.1>.md
│   └── <sub-tema-2.2>.md
├── ... (4-8 subpastas tematicas)
└── _definitions/
    ├── <termo-1>.md
    ├── <termo-2>.md
    ├── <termo-3>.md
    └── ... (vocabulario amplo controlado)
```

**Cada subpasta tematica tem seu proprio README** sumarizando os sub-arquivos. Analise vive em arquivos atomicos por eixo.

**Quando fragmentar via P19:** se README raiz ou README de subpasta tematica cruza **20kB tokens** (limite canonico do plugin v1.2.0+), aplicar gramatica de fragmentacao coesa:

```
_strategic/<slug>/README.md (indice cs-strategic-mapping-<slug>)
_strategic/<slug>/README/parts/
├── 01-sumario-executivo.md
├── 02-estrutura-do-mapping.md
├── 03-decisoes-sustentadas.md
└── 04-status-e-evolucao.md
```

Frontmatter contratual (parent + split_axis + must_read_together_with[]) + banner P19 obrigatorios. Edges `derived_from` + `sibling_of` materializados pelo `brain-map`. Skill `/brain-query cohesive cs-strategic-mapping-<slug>` retorna conjunto coeso.

**Exemplos canonicos:**
- Competitive landscape extensa com 15+ concorrentes em 5 quadrantes.
- Stack options completa com 6 camadas analisadas.
- Compliance map multi-jurisdicional (UE + US + Brasil + APAC).
- Pricing logic map com 5+ arquetipos + segmentacao secundaria.
- Acquisition matrix com 8-10 canais + economics detalhada.

**Anti-padrao:** decompor demais (subpasta com 10+ arquivos cada vira labirinto) — fragmentar via P19 quando arquivo individual cruza 20kB, NAO criar 20 subpastas para evitar fragmentacao.

## Estimativa de densidade no momento da proposta

`strategic-mapper` estima densidade no Passo 7 (proposta) usando heuristicas:

| Sinal | Densidade inferida |
|---|---|
| `--topic` curto + sem `--themes` + briefing nao toca o dominio | Trivial |
| `--topic` medio + briefing toca o dominio com profundidade media | Medium |
| `--topic` extenso + `--themes` com 4+ entries + briefing tem secao dedicada | High |
| Slug do mapping sugere amplitude ("landscape", "matrix", "complete") | Medium-High |
| Slug do mapping sugere foco ("decision", "pivot", "single-option") | Trivial-Medium |

Estimativa fica em proposta YAML como `estimated_density`. Operador pode override no human-gate.

## Migracao entre faixas

Mapping inicia em uma faixa e cresce — `_strategic/<slug>/` pode migrar:

- **Trivial -> Medium:** README raiz fica grande demais. Operador extrai secoes para subpastas tematicas via edit manual. `/strategic-map <slug>` com extend formal sera v1.18.0+.
- **Medium -> High:** subpastas tematicas crescem com sub-arquivos. Operador adiciona arquivos atomicos nas subpastas. Quando uma subpasta passa de 3-4 arquivos densos, considerar nova subpasta adjacente.
- **High -> Cs-fragmented:** README raiz cruza 20kB tokens. Aplicar P19 + criar `cs-strategic-mapping-<slug>` (mesmo padrao de outros cohesive sets do plugin).

Cada migracao e human-gate explicito — agente nunca refatora estrutura sem confirmacao.

## Decomposicao tematica natural por arquetipo de mapping

| Arquetipo de SM | Decomposicao natural |
|---|---|
| Competitive landscape | `direct/`, `adjacent/`, `substitutes/`, `non-consumption/` |
| Segmentation matrix | `personas/`, `jobs-to-be-done/`, `segments-cross/` |
| Stack options | `frontend/`, `backend/`, `data-layer/`, `infra/`, `observability/` |
| Compliance map | `<jurisdicao-1>/`, `<jurisdicao-2>/`, `cross-jurisdiction/` |
| Acquisition matrix | `paid/`, `organic/`, `viral/`, `partnerships/`, `outbound/` |
| Pricing logic map | `<arquetipo-cliente-1>/`, `<arquetipo-cliente-2>/`, `cross-cutting/` |
| Three Horizons | `h1-defend-core/`, `h2-adjacent-bet/`, `h3-disruption/` |
| Technology bet matrix | `bets/`, `risks/`, `dependencies/`, `timeline/` |

Esta tabela e nao-exaustiva. Agente propoe decomposicao a partir do briefing + dominio mapeado.

## Como os agentes consultam esta skill

`strategic-mapper` consulta no Passo 6 (consulta a skills doutrinarias) para:

1. Estimar densidade inicial (Passo 7).
2. Propor numero apropriado de subpastas tematicas.
3. Avisar operador quando densidade estimada cruzar limite de fragmentacao P19.

Consulta nao e por turno — agente internaliza heuristica na primeira invocacao de uma sessao.

## Anti-padroes operacionais

- **Forcar subpastas em mapping trivial.** Inflacao estrutural quebra navegabilidade.
- **Manter mapping High sem subpastas.** Arquivo unico de 30kB vira labirinto.
- **Criar subpasta vazia "para reservar futuro".** Cresce sob demanda — pasta vazia gera ruido.
- **Decompor em 10+ subpastas para evitar P19.** P19 e mecanismo canonico — usar quando aplicavel, nao fugir com microsharding.
- **Nomear subpastas com numeracao posicional** (`01-direct/`, `02-adjacent/`) — quebra contrato de "nomes descritivos do conteudo". Numeracao so quando ordem temporal/sequencial e parte do conteudo (ex.: Three Horizons faz sentido numerado: `h1-defend-core/`, `h2-adjacent-bet/`, `h3-disruption/`).

## Versionamento

| Versao | Data | Mudancas |
|---|---|---|
| 1.2.0 | 2026-06-02 | Mudanca canonica em v1.20.0 do plugin: paths das 3 faixas atualizados de `core/_strategic/<slug>/` para `_strategic/<slug>/` sibling de `core/` no repo root. Separacao semantica de Empirical Canonical — SM e camada paralela transversal. Estrutura das faixas Trivial/Medium/High atualizada com novo path canonico. Tabela de decomposicao tematica natural por arquetipo mantida intacta. |
| 1.1.0 | 2026-05-31 | Mudanca canonica em v1.19.0 do plugin: paths das 3 faixas atualizados de `core/<slug>/` para `core/_strategic/<slug>/` (historico — realocado para `_strategic/` em v1.20.0). Tabela de decomposicao tematica natural por arquetipo mantida intacta. Path canonico do README fragmentado via P19 (`cs-strategic-mapping-<slug>`) atualizado. |
| 1.0.0 | 2026-05-29 | Skill introduzida em v1.17.0 do plugin. 3 faixas de densidade alvo (<8kB / 8-20kB / >20kB) com estrutura canonica por faixa. Heuristica de decomposicao tematica natural por arquetipo de mapping. Integracao com P19 (cohesive fragmentation) quando arquivo cruza limite. |
