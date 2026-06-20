# Strategic Mapping — {titulo-descritivo-do-mapping}

> **Slug:** {slug-mapping}
> **Densidade:** {trivial | medium | high}
> **Estado:** {pre-canonical | canonical}

## Sumario executivo

{paragrafo-1: o que e o mapping — qual recorte estrategico cobre}

{paragrafo-2 (opcional): por que existe — qual decisao(oes) do projeto sustenta}

{paragrafo-3 (opcional): contexto temporal — quando foi criado, quais sinais do briefing motivaram}

## Estrutura do mapping

| Tema | Responsabilidade | Arquivos |
|---|---|---|
| [{tema-1-slug}](/{tema-1-slug}/) | {responsabilidade-1} | {N-arquivos} |
| [{tema-2-slug}](/{tema-2-slug}/) | {responsabilidade-2} | {N-arquivos} |
| [{tema-3-slug}](/{tema-3-slug}/) | {responsabilidade-3} | {N-arquivos} |
| ... | ... | ... |

## Definicoes ancoradas

> Lista crescera conforme `/strategic-def {slug-mapping} {termo}` for invocado.

- (vazio inicialmente — operador adiciona via `/strategic-def`)

## Status atual

- **Estado de canonizacao:** {pre-canonical | canonical}
- **Ultima auditoria:** {ISO-8601 | nunca}
- **Resultado da auditoria:** {clean | minor_drift | structural_drift | critical_violation}
- **Drift conhecido:** {descricao livre ou "nenhum"}
- **Override de auditoria aplicado:** {false | true com justificativa}

## Cross-references

- **Briefing apontador:** {path-do-briefing-quando-canonical | "nao apontado (pre-canonical)"}
- **Outras pastas core/ relacionadas:** {lista ou "nenhuma"}
- **ADRs relacionados:** {lista ou "nenhum"}
- **Modelagens de lente relacionadas:** {lista ou "nenhuma"}

## Decisoes sustentadas pelo mapping

{paragrafo-descritivo: quais decisoes do projeto este mapping informa — landscape competitivo, escolha de stack, segmentacao de mercado, mapa de compliance, etc.}

{paragrafo-descritivo (opcional): trade-offs centrais que o mapping deixa explicitos}

---

## Como usar este mapping

1. **Explorar subpastas tematicas** seguindo a tabela "Estrutura do mapping" para analise detalhada de cada eixo.
2. **Consultar `_definitions/`** quando termo nao-trivial aparecer — todos os termos chave do mapping estao ancorados.
3. **Adicionar novas definicoes** via `/strategic-def {slug-mapping} {termo}` quando termo recorrente surgir.
4. **Canonizar no briefing** via `/canonize {slug-mapping}` quando mapping estiver maduro para influenciar a narrativa canonica do projeto.

## Convencoes seguidas

Este mapping segue as **4 invariantes da abstracao estrategica** (v1.17.0+):

1. **Vocabulario canonico de mercado prevalece** — termos consolidados (DDD, TAM, JTBD, Strangler Fig, etc.) usados onde aplicavel.
2. **Prosa densa, nao bullets soltos** — bullets so para enumeracoes discretas (atores, opcoes A/B/C).
3. **Trade-offs explicitos** — toda opcao com vantagens E desvantagens declaradas.
4. **Ancoragem em definicoes** — termos nao-triviais linkados em `_definitions/{termo}.md`.

Auditoria via `strategic-abstraction-audit` skill (consumida internamente em criacao + invocavel via `/plugin-coherence-check --full` em versoes futuras).

## Versionamento do mapping

| Versao | Data | Mudancas |
|---|---|---|
| 0.1.0 | {ISO-8601-criacao} | Mapping criado via `/strategic-map {slug-mapping}`. Estrutura tripartite: README + {N} subpastas tematicas + `_definitions/`. Estado inicial pre-canonical. Path canonico: `_strategic/{slug-mapping}/` sibling de `core/` no repo root (v1.20.0+ — v1.19.0 era `core/_strategic/{slug-mapping}/`, pre-v1.19.0 era `core/{slug-mapping}/`). |
