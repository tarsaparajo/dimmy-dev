---
name: council
description: Council Designer (v1.32.0+) — projeta um conselho sob medida (arquetipo dinamico de personas-lente) para responder a qualquer solicitacao (criar copy, decidir naming/pricing, desenhar fluxo, comparar abordagens), principalmente na fase de briefing. Aciona briefing-council, que projeta o arquetipo -> passa a solicitacao por cada persona-lente -> traca um panorama -> destila a entrega em core/{request-slug}/ (sem 'council' no nome, com heuristics/ interna). Human-gate quando a projecao esbarra em decisao de produto. Sugere /canonize quando estabilizado.
argument-hint: "[solicitacao a deliberar — ex: 'nomear o produto', 'decidir o modelo de pricing', 'copy da landing', 'comparar abordagens de onboarding']"
non_user_invocable: false
protocol_skill_role: public_invocable
---

# /council — Council Designer (dinamico)

## Contexto

O operador quer submeter uma **solicitacao** a um **conselho de personas que servem de lente** — projetado **sob medida** para o universo da solicitacao. E a projecao **dinamica**: o agente escolhe as personas (numero cirurgico, sempre com um angulo adversarial), ancora cada uma em frameworks canonicos de mercado do universo, passa a solicitacao por cada lente, traca um panorama e destila a entrega. Materializacao vai para `core/{request-slug}/` no repo root (folder livre por solicitacao, **sem 'council' no nome**), com a metodologia em `heuristics/` e a **entrega na raiz**.

Para julgar se **uma ideia e boa** com o arquetipo fixo dos 5 conselheiros, use `/council-idea`.

## Instrucoes

1. Acionar o agente `briefing-council` no ponto de partida **dinamico** (`entrypoint: council`).
2. O agente:
   - Le a skill protocolar `skills/council-archetypes/SKILL.md` integralmente (fonte da verdade).
   - Le o briefing + `core/` relevante ao universo da solicitacao.
   - **Nomeia um slug descritivo** (sem 'council') + cria `core/{request-slug}/` + `heuristics/` + os dois AGENTS.md (arquivo real + symlink `CLAUDE.md`).
   - **Projeta o arquetipo** em `heuristics/_council-archetype.md`: personas cirurgicas e ortogonais (sempre um angulo adversarial), cada uma com **taxonomia canonica + frameworks** do universo, + a metodologia que as liga.
   - **Human-gate de decisao de produto (bloqueante):** se a projecao esbarra em decisao de produto (framework, heuristica, direcao estrategica), pausa e captura aprovacao ANTES de gravar a heuristica.
   - **Passa a solicitacao pela lente de cada persona** -> `heuristics/persona-NN-{nome}.md`.
   - **Traca o panorama** -> `heuristics/_panorama.md` (visao integrada adicional, alem das personas).
   - **Destila a entrega** -> `core/{request-slug}/{entrega}.md` (na raiz, 1+ arquivos).
   - Aciona `/brain-map rebuild` + atualiza `last_activity_at`.
   - **NAO** canoniza. Sugere `/canonize core/{request-slug}/`.
3. **Regra bidirecional:** alteracao pedida na entrega projeta na `heuristics/` e vice-versa (registrada nos dois AGENTS.md).

## Comandos de exemplo

```
/council Cria a copy do hero baseada no briefing
/council Decide se comecamos monolito ou ja partimos pra servicos
/council Projeta o naming do produto
/council Desenha o fluxo de onboarding com o menor time-to-value
```

## Pre-condicoes

- Briefing existe e foi minimamente populado (para contextualizar a solicitacao no produto real).
- `metadata.yaml#active_track` resolvivel.

## Pos-condicoes

- Pasta `{repo-root}/core/{request-slug}/` materializada (slug descritivo, **sem 'council'**):
  - `AGENTS.md` (+ `CLAUDE.md` symlink) — relacao raiz<->heuristics + regra bidirecional.
  - `{entrega}.md` (1+ arquivos na raiz) — **a entrega**.
  - `heuristics/` — `AGENTS.md` (+ symlink) + `_council-archetype.md` + `persona-NN-{nome}.md` (uma por persona) + `_panorama.md`.
- Grafo materializado atualizado via `/brain-map rebuild`.
- `metadata.yaml#tracks[<active>].last_activity_at` atualizado.

## Distincao canonica vs /council-idea e vs a familia transversal

A familia transversal (`/harness` · `/system-planes` · `/data-vision` · `/devops` · `/security`) sao **posture designers** de catalogo canonico fixo; o `/council` e deliberacao multi-perspectiva sob medida.

| Aspecto | `/council` | `/council-idea` | familia transversal (posture designers) |
|---------|-----------|-----------------|------------------------------------------|
| Arquetipo | **projetado** sob medida | **fixo** (Good-Idea Council, 5 personas turbinadas) | catalogo canonico fixo por dominio |
| Uso | criar/decidir/comparar qualquer coisa | julgar se uma ideia e boa | desenhar postura (harness/planes/dados/entrega/seguranca) |
| Personas | dinamicas, do universo da solicitacao | Contrarian/First-Principles/Expansionist/Outsider/Executor | — (dimensoes/planes/dominios) |
| Pasta | `core/{request-slug}/` (livre, sem 'council') | `core/{request-slug}/` (livre) | `core/{harness\|system-planes\|data-vision\|devops\|security}/` (fixo) |
| Skill protocolar | `council-archetypes` | `council-archetypes` | `harness-9-dimensions` · `harness-integration-planes` · `data-vision-domains` · `devops-delivery-domains` · `security-domains` |

## Posicao no pipeline

Capacidade **transversal opt-in**, principalmente na fase de **briefing** (mas invocavel a qualquer momento — inclusive na modelagem quando surge uma duvida deliberativa). Nao bloqueia nem gate nenhuma transicao. A entrega e canonizavel via `/canonize` quando o operador quer que vire ancora empirica.

## Referencias

- Agente acionado: `agents/briefing/briefing-council.md`.
- Skill protocolar canonica (fonte da verdade): `skills/council-archetypes/SKILL.md`.
- Skill irma (arquetipo fixo): `skills/council-idea/SKILL.md`.
- Skill irma (canonizacao): `skills/canonize/SKILL.md`.
- Protocolos: `_core/CORE_FOLDER_PROTOCOL.md`, `_core/EMPIRICAL_PROTOCOL.md`, `_core/SUBSTRATE_FILENAME_PROTOCOL.md`.

ARGUMENTS: $ARGUMENTS
