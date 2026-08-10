---
name: council
description: Council Designer (v1.32.0+; topic dedicado datado desde v1.62.0) — projeta um conselho sob medida (arquétipo dinâmico de personas-lente) para responder a qualquer solicitação (criar copy, decidir naming/pricing, desenhar fluxo, comparar abordagens, julgar se uma ideia é boa), principalmente na fase de briefing. Aciona briefing-council, que projeta o arquétipo -> passa a solicitação por cada persona-lente -> traça um panorama -> destila a entrega. Materializa uma rodada DATADA e IMUTÁVEL em core/council/{assunto-slug}-{run-id}/ com heuristics/ (metodologia estável) e a entrega numa pasta delivery-{run-id}/ própria (append-only). Human-gate quando a projeção esbarra em decisão de produto. Sugere /canonize quando estabilizado.
argument-hint: "[solicitação a deliberar — ex: 'nomear o produto', 'decidir o modelo de pricing', 'copy da landing', 'comparar abordagens de onboarding', 'isso é uma boa ideia?']"
non_user_invocable: false
protocol_skill_role: public_invocable
---

# /council — Council Designer (dinâmico)

## Contexto

O operador quer submeter uma **solicitação** a um **conselho de personas que servem de lente** — projetado **sob medida** para o universo da solicitação. É a projeção **dinâmica**: o agente escolhe as personas (número cirúrgico, sempre com um ângulo adversarial), ancora cada uma em frameworks canônicos de mercado do universo, passa a solicitação por cada lente, traça um panorama e destila a entrega. Julgar se **uma ideia é boa** é apenas um universo como outro qualquer — o conselho dinâmico projeta um roster com forte ângulo adversarial (não há mais arquétipo fixo; o Good-Idea Council foi descontinuado em v1.62.0, redundante depois dos tribunais).

Materialização vai para `core/council/{assunto-slug}-{run-id}/` (topic dedicado datado): a metodologia em `heuristics/` (estável na rodada) e cada entrega numa pasta `delivery-{run-id}/` própria (a mesma metodologia pode gerar várias entregas datadas).

## Instruções

1. Acionar o agente `briefing-council` (projeção dinâmica).
2. O agente:
   - Lê a skill protocolar `skills/council-archetypes/SKILL.md` integralmente (fonte da verdade).
   - Captura o timestamp canônico + o `council_run_id` via `python3 hooks/get_timestamp.py --fs-safe` (v1.91.0+ — o helper emite a forma; não derivar por cirurgia de string).
   - Lê o briefing + `core/` relevante ao universo da solicitação.
   - **Nomeia um assunto-slug descritivo** (sem 'council') + cria `core/council/{assunto-slug}-{run-id}/` + `heuristics/` + o índice `_council.md` da rodada (NÃO `AGENTS.md`).
   - **Projeta o arquétipo** em `heuristics/_council-archetype.md`: personas cirúrgicas e ortogonais (sempre um ângulo adversarial), cada uma com **taxonomia canônica + frameworks** do universo, + a metodologia que as liga.
   - **Human-gate de decisão de produto (bloqueante):** se a projeção esbarra em decisão de produto (framework, heurística, direção estratégica), pausa e captura aprovação ANTES de gravar a heurística.
   - **Passa a solicitação pela lente de cada persona** -> `heuristics/persona-NN-{nome}.md`.
   - **Traça o panorama** -> `heuristics/_panorama.md` (visão integrada adicional, além das personas).
   - **Destila a entrega** -> `core/council/{assunto-slug}-{run-id}/delivery-{run-id}/{entrega}.md` (1+ arquivos) + atualiza o ledger de deliveries no `_council.md`.
   - Aciona `/brain-map rebuild` + atualiza `last_activity_at`.
   - **NÃO** canoniza. Sugere `/canonize core/council/{assunto-slug}-{run-id}/...`.
3. **Disciplina append-only:** outra entrega da mesma metodologia ⇒ nova pasta `delivery-{run-id}/` (reusa a `heuristics/`); metodologia diferente ⇒ nova rodada. Nunca muta entregas passadas nem reescreve a `heuristics/`.

## Comandos de exemplo

```
/council Cria a copy do hero baseada no briefing
/council Decide se começamos monolito ou já partimos pra serviços
/council Projeta o naming do produto
/council Isso é uma boa ideia: cobrar por assento em vez de por uso?
```

## Pré-condições

- Briefing existe e foi minimamente populado (para contextualizar a solicitação no produto real).
- `metadata.yaml#active_track` resolvível.

## Pós-condições

- Rodada `{repo-root}/core/council/{assunto-slug}-{run-id}/` materializada (datada, imutável):
  - `_council.md` (file_kind `council_index`) — solicitação normalizada + roster de personas + ledger de deliveries + regra append-only.
  - `heuristics/` — `_council-archetype.md` + `persona-NN-{nome}.md` (uma por persona) + `_panorama.md`.
  - `delivery-{run-id}/{entrega}.md` (1+ arquivos) — **a entrega**.
- Grafo materializado atualizado via `/brain-map rebuild`.
- `metadata.yaml#tracks[<active>].last_activity_at` atualizado.

## Distinção canônica vs a família transversal

A família transversal (`/harness` · `/system-planes` · `/data-vision` · `/devops` · `/compliance` · `/security`) são **posture designers** de catálogo canônico fixo; o `/council` é deliberação multi-perspectiva sob medida.

| Aspecto | `/council` | família transversal (posture designers) |
|---------|-----------|------------------------------------------|
| Arquétipo | **projetado** sob medida | catálogo canônico fixo por domínio |
| Uso | criar/decidir/comparar/julgar qualquer coisa | desenhar postura (harness/planes/dados/entrega/segurança) |
| Personas | dinâmicas, do universo da solicitação | — (dimensões/planes/domínios) |
| Pasta | `core/council/{assunto-slug}-{run-id}/` (datada) | `core/{harness\|system-planes\|data-vision\|devops\|compliance\|security}/` (fixo) |
| Skill protocolar | `council-archetypes` | `harness-9-dimensions` · `harness-integration-planes` · `data-vision-domains` · `devops-delivery-domains` · `compliance-domains` · `security-domains` |

Vs os **tribunais** (`/product-tribunal` · `/architecture-tribunal`): aqueles são um roster **fixo** de autoridades que **critica** um substrato materializado; o Council **projeta** um conselho sob medida que **produz uma entrega**.

## Posição no pipeline

Capacidade **transversal opt-in**, principalmente na fase de **briefing** (mas invocável a qualquer momento — inclusive na modelagem quando surge uma dúvida deliberativa). Não bloqueia nem gate nenhuma transição. A entrega é canonizável via `/canonize` quando o operador quer que vire âncora empírica.

## Referências

- Agente acionado: `agents/briefing/briefing-council.md`.
- Skill protocolar canônica (fonte da verdade): `skills/council-archetypes/SKILL.md`.
- Skill irmã (canonização): `skills/canonize/SKILL.md`.
- Protocolos: `_core/CORE_FOLDER_PROTOCOL.md`, `_core/EMPIRICAL_PROTOCOL.md`, `_core/TIMESTAMP_PROTOCOL.md`.

ARGUMENTS: $ARGUMENTS
