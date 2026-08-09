---
type: lens_portal_taxonomy
lens_number: {NN}                                  # 01..32
lens_slug: "{slug-da-lente}"                       # ex.: domain, requirements, data
portal_version: "1.0.0"                            # semver proprio do portal (F5)
last_updated_at: "{ISO-8601}"
plugin_introduced_at: "1.11.0"
plugin_compatible_since: "1.11.0"
---

# Portal Taxonomico — Lente {NN}: {Nome Humano da Lente}

**Tipo:** Documento canonico de lente (vocabulario, praticas, anti-padroes, heuristicas, gatilhos, conexao inter-lente).
**Consumidor primario:** `lens-{NN}-{slug}` (agente da lente) — passo 4.6 do fluxo de operacao.
**Consumidores secundarios:** phase-2-orchestrator, evolving-feature, evolving-bugfix, wave-reviewer, spec-reviewer, portal-reviewer.
**Companheiro:** `_core/MODELING_PORTAL/lens-{NN}-{slug}/axis-cross.md`.

---

## Filosofia

[Paragrafo curto explicando a essencia da lente — o que ela modela e por que existe. Em v1.13.0+, esta filosofia e a fonte canonica original — nao referenciar mais o legado `_core/MODELING_FRAMEWORK/lentes/lens-{NN}.md` (deprecated em v1.13.0, sunset v2.0.0).]

---

## Metodos e frameworks aplicaveis

**Lista canonica** de metodos / frameworks que esta lente pode adotar. Cada item:
- **Nome canonico em negrito.**
- Resumo curto (1-2 linhas) do que o metodo entrega.
- Quando aplica.

Ex.: 
- **Requirements-Driven.** Disciplina classica de requisitos formalizados. Aplica em produtos regulados / mission-critical / contratos com SLAs.
- **INVEST.** Filtro de qualidade por unidade. Aplica como gate de aceitacao de story antes de execucao.
- (etc.)

---

## Vocabulario canonico (ubiquitous language da lente)

Termos canonicos que o output da lente DEVE usar **em negrito**, com consistencia ubiqua entre iteracoes. Termos com sinonimos comuns: declarar canonico + sinonimos rejeitados.

Ex.:
- **Requirement** (canonico) — sinonimo aceito: "necessidade funcional". Rejeitado em prosa: "feature" (pertence a Commercial).
- **Non-Functional Requirement (NFR)** — sem sinonimo curto aceito. Sempre por extenso ou sigla NFR.
- **Acceptance Criteria** — sinonimo aceito: "criterio de aceite".

---

## Praticas recomendadas

[Prosa estruturada + bullets quando necessario. Praticas que o agente deve aplicar quando o contexto pedir.]

Cada pratica:
- **Nome em negrito.**
- Quando aplica.
- Como aplica.
- Output esperado.

---

## Anti-padroes

Lista do que NAO fazer + por que. Anti-padroes sao detectados pelo agente e sinalizados ao operador.

- **Anti-padrao 1:** descricao. **Por que:** razao. **Sintoma observavel:** sinal.
- **Anti-padrao 2:** ...

---

## Gatilhos de deteccao

Palavras-chave e padroes implicitos no briefing que indicam que tal pratica desta lente se aplica.

### Modalidade explicita (palavras-chave)
- Termos diretos: [lista]

### Modalidade implicita (padroes semanticos)
- Padrao 1: operador descreve X -> aplicar **Pratica Y**.
- Padrao 2: ...

---

## Heuristicas finais

Principios decisorios consolidados (mesma forma das 14 heuristicas do `_core/ABSTRACTION/core/TAXONOMY.md`).

- **Heuristica 1:** declaracao curta. Racional. Quando override e legitimo.
- **Heuristica 2:** ...

---

## Conexao com lentes irmas (F1)

Declaracao explicita das conexoes inter-lentes que devem ser respeitadas:

### Upstream
- **Lente NN — {nome}:** que tipo de input flui daqui para esta lente. Ex.: lens-16-risks fornece para lens-02-requirements os requisitos derivados de risco.
- `nenhum` — valor legitimo e **explicito**. A ausencia da subsecao e indistinguivel de "nao depende de ninguem".

### Downstream
- **Lente NN — {nome}:** que tipo de output flui desta lente para a irma. Ex.: lens-02-requirements fornece para lens-08-tests os criterios de aceite que viram cenarios BDD.
- `nenhum` — idem.

> **Forma canonica dos titulos (v1.82.0+):** `### Upstream` e `### Downstream`, exatamente assim. Os titulos sao **slugificados como ancora** (`#upstream`, `#downstream`) — variacoes como "Lentes que alimentam esta (upstream)" produzem ancoras diferentes por portal, e uma referencia escrita contra uma delas quebra em todos os outros. O template se alinha a forma que a maioria dos portais ja usa; portais em forma antiga migram no proximo bump do proprio portal (F5), nunca em massa.

### Vocabulario compartilhado
- **{Termo}:** aparece em [lista de lentes]. **Convencao canonica:** [definicao].
- ...

### Anti-padroes de fronteira
Coisas que **parecem** desta lente mas pertencem a outra. Agente que detectar deve rotear corretamente.
- **Padrao X:** parece desta lente mas pertence a `lens-NN-{slug}`. Roteamento: redirecionar para o agente da lente correta.
- ...

---

## Limites

O que **NAO** pertence a esta lente. Granularidade que pertence a outras lentes ou a fases posteriores (SDD, implementacao).

- Detalhe X — pertence a lens-NN.
- Granularidade Y — pertence a fase SDD (spec).
- Decisao Z — pertence a {Architecture Gate | Stack Gate | DAG}.

---

## Referencias cruzadas

- **Axis-cross desta lente:** `_core/MODELING_PORTAL/core/lens-{NN}-{slug}/axis-cross.md`
- **Refinamentos por plataforma (v1.14+):** `_core/MODELING_PORTAL/platforms/{plataforma}/lens-{NN}/`
- **Framework integral:** [DEPRECATED em v1.13.0 — preservado para referencia historica] `_core/MODELING_FRAMEWORK/lentes/lens-{NN}-{slug}.md`
- **Eixos canonicos:** `_core/DECISION_AXES_BY_LENS.md` (secao da lente — **v1.35.0+ DERIVADO** deste axis-cross via `/derive-dag`; editar o eixo aqui, nao no DAG)
- **Agente da lente:** `agents/modeling/wave-{N}/lens-{NN}-{slug}.md`
- **Schema de output:** `schemas/modeling/per-lens/lens-{NN}-schema.md`

## Historico de versoes do portal

| Versao | Data | Mudancas |
|--------|------|----------|
| 1.0.0 | {ISO-8601} | Versao inicial materializada em v{plugin-version}. |
