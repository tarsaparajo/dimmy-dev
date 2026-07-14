---
name: council-idea
description: Council Designer — arquetipo FIXO Good-Idea Council (v1.32.0+) para julgar se uma ideia e boa. Aciona briefing-council com o arquetipo canonico dos 5 conselheiros (Contrarian, First-Principles Thinker, Expansionist, Outsider, Executor) + panorama, turbinados com frameworks/vocabulario do dominio da ideia. Passa a ideia por cada persona-lente, traca um panorama e destila o veredito em core/{request-slug}/ (sem 'council' no nome, com heuristics/ interna). Human-gate quando a projecao esbarra em decisao de produto.
argument-hint: "[a ideia a julgar — frase ou paragrafo, ex: 'cobrar por assento em vez de por uso']"
non_user_invocable: false
protocol_skill_role: public_invocable
---

# /council-idea — Good-Idea Council (arquetipo fixo)

## Contexto

O operador quer **julgar se uma ideia e boa** submetendo-a ao **arquetipo canonico fixo** dos 5 conselheiros. Diferente de `/council` (que projeta um conselho dinamico), aqui o esqueleto de personas e **fixo** — mas **turbinado por ideia**: cada uma das 5 personas recebe frameworks + vocabulario canonico do **dominio da ideia julgada** (uma ideia de pricing turbina as personas com frameworks de pricing; uma ideia de produto, com frameworks de produto). Materializacao vai para `core/{request-slug}/` (folder livre, **sem 'council' no nome**), com a metodologia em `heuristics/` e o **veredito na raiz**.

As 5 personas canonicas (modelo LLM Council adaptado — diversidade de METODO no mesmo agente):

| Persona | Lente | O que entrega |
|---------|-------|---------------|
| **The Contrarian** | achar por que a ideia falha | os modos de falha mais letais + a premissa mais fragil |
| **The First-Principles Thinker** | reconstruir das bases | a ideia remontada + restricao real vs. convencao |
| **The Expansionist** | potencial nao-visto | as expansoes de maior valor que a ideia habilita |
| **The Outsider** | sem vies de contexto | a suposicao insider escondida + analogia externa |
| **The Executor** | proximo passo concreto | o menor teste que valida/mata a ideia + caminho critico |

Alem das 5, o **panorama** (a voz que le todas as lentes) destila convergencias, tensoes, o angulo mais forte e o ponto cego coletivo — insumo direto do veredito.

## Instrucoes

1. Acionar o agente `briefing-council` no ponto de partida **fixo** (`entrypoint: council_idea`).
2. O agente:
   - Le a skill protocolar `skills/council-archetypes/SKILL.md` (Secao 3 — arquetipo fixo).
   - Le o briefing + `core/` relevante ao dominio da ideia.
   - **Nomeia um slug descritivo** (sem 'council') + cria `core/{request-slug}/` + `heuristics/` + os dois AGENTS.md.
   - **Projeta o arquetipo** em `heuristics/_council-archetype.md`: as 5 personas fixas, **turbinadas** com frameworks + vocabulario do dominio da ideia + a metodologia.
   - **Human-gate de decisao de produto (bloqueante)** quando a projecao/turbinar esbarra em decisao de produto.
   - **Passa a ideia pela lente de cada uma das 5 personas** -> `heuristics/persona-NN-{nome}.md`.
   - **Traca o panorama** -> `heuristics/_panorama.md`.
   - **Destila o veredito** (a ideia e boa? sob que condicoes? o que muda a resposta?) -> `core/{request-slug}/{entrega}.md` (na raiz).
   - Aciona `/brain-map rebuild` + atualiza `last_activity_at`.
   - **NAO** canoniza. Sugere `/canonize core/{request-slug}/`.
3. **Regra bidirecional:** alteracao no veredito projeta na `heuristics/` e vice-versa.

## Comandos de exemplo

```
/council-idea Cobrar por assento em vez de por uso e uma boa ideia?
/council-idea Lancar um free tier ilimitado no primeiro mes
/council-idea Fazer o onboarding 100% self-serve sem call de vendas
```

## Pre-condicoes

- Briefing existe e foi minimamente populado (para contextualizar a ideia no produto real).
- `metadata.yaml#active_track` resolvivel.

## Pos-condicoes

- Pasta `{repo-root}/core/{request-slug}/` materializada (slug descritivo, **sem 'council'**):
  - `AGENTS.md` (+ `CLAUDE.md` symlink) + o **veredito** na raiz.
  - `heuristics/` — `AGENTS.md` (+ symlink) + `_council-archetype.md` (5 personas turbinadas) + `persona-01..05-{nome}.md` + `_panorama.md`.
- Grafo materializado atualizado via `/brain-map rebuild`.
- `metadata.yaml#tracks[<active>].last_activity_at` atualizado.

## Distincao canonica vs /council

| Aspecto | `/council-idea` | `/council` |
|---------|-----------------|-----------|
| Arquetipo | **fixo** (5 conselheiros canonicos) | **projetado** sob medida |
| Uso | julgar se uma ideia e boa | criar/decidir/comparar qualquer coisa |
| Personas | Contrarian/First-Principles/Expansionist/Outsider/Executor (turbinadas) | dinamicas, do universo da solicitacao |
| Entrega na raiz | o veredito (a ideia e boa?) | a entrega da solicitacao (copy, decisao, fluxo…) |

## Posicao no pipeline

Capacidade **transversal opt-in**, principalmente na fase de **briefing**. Nao bloqueia nem gate nenhuma transicao. O veredito e canonizavel via `/canonize` quando o operador quer que vire ancora empirica de uma decisao de produto.

## Referencias

- Agente acionado: `agents/briefing/briefing-council.md`.
- Skill protocolar canonica (arquetipo fixo — Secao 3): `skills/council-archetypes/SKILL.md`.
- Skill irma (conselho dinamico): `skills/council/SKILL.md`.
- Skill irma (canonizacao): `skills/canonize/SKILL.md`.

ARGUMENTS: $ARGUMENTS
