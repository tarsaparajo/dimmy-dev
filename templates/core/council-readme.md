# {request_title} — {project_name}

> **Este e o `AGENTS.md` da raiz do request** (arquivo real; `CLAUDE.md` e symlink relativo -> `AGENTS.md`).
> **Materializado por:** `briefing-council` ({council | council_idea}).
> **Skill protocolar canonica fonte:** `council-archetypes`.
> **Briefing fonte:** v{briefing_version}.
> **Estado:** pre-canonical (`pointed_from_briefing: false`).
> **Data:** {timestamp}.

## O que e esta pasta

Esta pasta responde a uma solicitacao submetida a um **conselho de personas-lente**. Ela tem duas camadas:

- **A ENTREGA vive nesta raiz** — os arquivos abaixo (`{deliverable_files}`) sao a resposta efetiva a solicitacao. **E isto que responde ao que foi pedido.**
- **A metodologia vive em `heuristics/`** — o arquetipo do conselho, as respostas de cada persona-lente e o panorama. E o rastro de COMO a entrega foi produzida, nao a entrega.

## Solicitacao

{solicitacao normalizada — o que foi pedido, criterio de sucesso, restricoes, fora de escopo}.

## Entrega (nesta raiz)

| Arquivo | O que e |
|---------|---------|
| `{deliverable_file_1}.md` | {descricao} |
| `{deliverable_file_n}.md` | {descricao} |

## Metodologia (em `heuristics/`)

| Arquivo | O que e |
|---------|---------|
| `heuristics/_council-archetype.md` | O arquetipo projetado — personas, metodologia, universo taxonomico, frameworks |
| `heuristics/persona-NN-{nome}.md` | A solicitacao vista pela lente de cada persona |
| `heuristics/_panorama.md` | A visao integrada (convergencias, tensoes, angulo mais forte, ponto cego coletivo) |

## Regra bidirecional (IMPORTANTE)

- Alteracao pedida **na entrega** (esta raiz) -> deve ser **projetada tambem na `heuristics/`** (arquetipo/personas/panorama afetados).
- Alteracao pedida **na `heuristics/`** -> deve ser **re-destilada na entrega**.

Entrega e metodologia caminham juntas. Nunca deixe uma dessincronizada da outra.

## Canonizacao

Esta pasta nasce **pre-canonical** (`pointed_from_briefing: false`). E um folder livre de `core/` — canonizavel via `/canonize core/{request-slug}/` quando a entrega estiver estabilizada, para virar ancora empirica no briefing.
