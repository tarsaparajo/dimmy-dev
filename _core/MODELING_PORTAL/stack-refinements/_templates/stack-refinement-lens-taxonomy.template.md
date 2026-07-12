---
type: lens_portal_stack_refinement_taxonomy
lens_number: {NN}                                  # 01..32
lens_slug: "{slug-da-lente}"
stack_slug: "{slug-da-stack}"                      # ex.: slug de uma stack decidida no Stack Gate
portal_version: "1.0.0"
last_updated_at: "{ISO-8601}"
plugin_introduced_at: "1.33.0"
---

# Portal Taxonomico — Lente {NN}: {Nome da Lente} (refinamento sob stack {Stack})

**Tipo:** Documento canonico de refinamento de lente para uma STACK especifica (roteado por ADR de Stack Gate).
**Consumidor primario:** agente da lente quando o Stack Gate decidiu a stack `{stack-slug}` (verificado lendo `{slug}-brain/gates/stack/`).
**Consumidores secundarios:** `phase-2-orchestrator` (re-consulta obrigatoria pos-Stack-Gate), `evolving-feature`, `wave-reviewer` (categoria `lens_portal_compliance`).
**Heranca canonica:** este documento **complementa** `_core/MODELING_PORTAL/core/lens-{NN}-{slug}/taxonomy.md`. NAO duplicar conteudo do core. Refina, nao substitui.
**Companheiro:** `_core/MODELING_PORTAL/stack-refinements/{stack-slug}/lens-{NN}-{slug}/axis-cross.md`.

> **Distincao vs. `platforms/`:** o tree `stack-refinements/` roteia por **decisao de stack** (ADR do Stack Gate — `stack_adr.category` + `stack_adr.decision`), tipicamente ativado em **Fase 2** pos-Stack-Gate. O tree `platforms/` roteia por **superficie** (`metadata.yaml#client_surfaces[]`), decidido no Architecture Gate. Sinais e fases distintos.

> **Nivel — agnostico de API-literal:** este refinamento fica no nivel arquitetural/conceitual. Os **termos concretos e atuais da API** da stack sao resolvidos em runtime pela lente via **Context7** (fallback web), nunca cravados aqui — a API muda e cravar nomes datados desatualiza o portal.

---

## Filosofia

[Por que esta lente tem nuances especificas quando a stack e {stack}. O que o ecossistema faz de melhor que refina a modelagem desta lente.]

---

## Refinamentos sobre o core

### Vocabulario conceitual adicional sob {stack}

[Conceitos duradouros do ecossistema que o output da lente deve considerar quando a stack e {stack}. Sem nomes literais de API.]

### Praticas adicionais (recomendacoes) sob {stack}

[Melhores praticas do ecossistema — recomendacoes, nunca hardcode.]

### Anti-padroes adicionais sob {stack}

[Anti-padroes especificos do ecossistema.]

### Gatilhos de deteccao (ADR de Stack Gate)

[Como detectar que a stack `{stack-slug}` foi decidida: `stack_adr.category: framework` (ou outra) + `stack_adr.decision` nomeando a stack.]

### Heuristicas adicionais sob {stack}

[Heuristicas que so se aplicam quando a lente + esta stack se combinam.]

---

## Skill protocolar de referencia

[Aponta para a skill protocolar canonica que carrega o repertorio conceitual completo desta stack — lida integralmente pela lente. Ex.: `skills/{stack-slug}-practices/SKILL.md` (quando existir).]

---

## Referencias cruzadas

- **Core desta lente:** `_core/MODELING_PORTAL/core/lens-{NN}-{slug}/taxonomy.md`
- **Axis-cross do refinamento:** `_core/MODELING_PORTAL/stack-refinements/{stack-slug}/lens-{NN}-{slug}/axis-cross.md`
- **Skill protocolar:** `skills/{skill}/SKILL.md`
- **Doutrina de ativacao condicional por stack + Context7:** `_core/ARCHITECTURAL_PLAYBOOK/secoes/secao-09-mcps-fallbacks.md`
- **Indice:** `_core/MODELING_PORTAL/README.md`

## Historico de versoes

| Versao | Data | Mudancas |
|--------|------|----------|
| 1.0.0 | {ISO-8601} | Versao inicial. |
