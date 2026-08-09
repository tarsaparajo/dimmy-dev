# Schema: core/design-system/ — Consolidated Design System Artifact (DERIVADO)

**Tipo:** Schema canonico para o artefato DERIVADO materializado pelo agente `art-director` (modo `consolidate`) em `core/design-system/`.
**Introduzido em:** v1.52.0
**Consumidor primario:** externo — referencia portavel do design system para fora do desenvolvimento deste app (outros ecossistemas/ferramentas que consomem a identidade). Consumidores internos: nenhum obrigatorio (o codigo nasce da divisao brand->art-direction->lens-07, nao daqui).
**Skill protocolar:** `skills/art-direction-method/SKILL.md` (passo de consolidacao) + `_core/DESIGN_PORTAL/core/DESIGN_TAXONOMY.md` (§6 disciplina de tokens).
**Templates:** `templates/core/design-system-{readme,consolidation}.md`.

---

## Natureza — projecao derivada, NUNCA fonte da verdade

`core/design-system/` e uma **consolidacao DERIVADA** das fontes de design ja canonizadas — `core/brand/03-brand-decisions.md` (camada reference dos tokens), `core/art-direction/` (camadas semantic/component por secao, element keys, motion language, paradigmas), `core/wireframes/` (inventario de paginas), e — pos-Stack-Gate, quando `--refresh` roda — a decisao concreta de DTCG/tooling da Lente 7 Fase 2.

Invariantes canonicos (inviolaveis):

1. **No reverse writes.** O artefato NUNCA escreve de volta nas fontes. A divisao brand->art-direction->lens-07 **permanece a verdade de trabalho**; isto e uma projecao portavel, regeneravel a qualquer momento das fontes. Editar `core/design-system/` a mao e anti-padrao — editar a fonte e re-derivar.
2. **NAO canonizavel.** `pointed_from_briefing: false` PERMANENTE. Nao existe fluxo `/canonize core/design-system/` (as fontes ja sao canonizadas; consolidar o derivado seria canonizar duas vezes). `skills/canonize/` bloqueia o topic `design_system`.
3. **Sem finding de consumo.** Nenhuma lente/reviewer emite `design_system_canonical_not_consulted` — o artefato e destino portavel, nao fonte que a modelagem deva consultar. NAO aparece na lista de consumidores do `wave-reviewer` §5.12.
4. **Regeneravel + provenienciado.** Todo doc declara as fontes que consolidou + suas versoes + o `run_id` do grafo no momento da derivacao, para auditar staleness (fonte mudou apos a ultima consolidacao).

---

## Header canonico (frontmatter obrigatorio)

```yaml
---
core_artifact_id: "design-system-{doc-slug}"     # ex: design-system-readme, design-system-tokens, design-system-inventory
canonical_topic: "design_system"                  # fixo (v1.52.0+)
ds_doc_kind: "portable_sheet | readme | tokens | element_inventory | motion_summary | shells_paradigms | asset_inventory | lexicon_pointers"  # portable_sheet: v1.87.0+, a saida PRIMARIA
binding_status: "derived_consolidation"           # fixo — nunca decisorio, nunca canonizavel
pointed_from_briefing: false                       # PERMANENTE (invariante 2)
derived_from:                                      # proveniencia (invariante 4)
  - source: "core/brand/03-brand-decisions.md"
    version: "{version-ou-hash}"
  - source: "core/art-direction/"
    version: "{version-ou-hash}"
  - source: "core/wireframes/"
    version: "{version-ou-hash}"
  - source: "gates/stack/adr-{id}.md"              # so apos --refresh pos-Stack-Gate (DTCG/tooling concreto)
    version: "{version-ou-hash}"
graph_run_id: "{run_id do snapshot no momento da derivacao}"
generated_at: "{ISO-8601}"
regenerable: true                                  # fixo
---
```

---

## Estrutura de pastas

```
core/design-system/
├── README.md                 # visao geral + proveniencia + como regenerar (ds_doc_kind: readme)
├── tokens.md                 # tabelas consolidadas das 3 camadas DTCG como bloco ```json (ds_doc_kind: tokens)
├── element-inventory.md      # inventario completo de element keys reunido de _element-keys.md (ds_doc_kind: element_inventory)
├── motion-summary.md         # sintese da linguagem de motion de _motion-language.md (ds_doc_kind: motion_summary)
├── shells-paradigms.md       # shells de interface + paradigmas de pagina por rota (ds_doc_kind: shells_paradigms)
├── asset-inventory.md        # inventario de assets de imagem + proveniencia (ds_doc_kind: asset_inventory)
├── lexicon-pointers.md       # ponteiros ao lexico canonico multilingue de core/product-defense/ (ds_doc_kind: lexicon_pointers)
└── design-system.md          # v1.87.0+ — A FOLHA UNICA, auto-contida: a saida PRIMARIA do consolidate
                              #   (ds_doc_kind: portable_sheet). Os sete acima viram o detalhamento.
```

### A folha unica e a saida primaria (v1.87.0+)

**O proposito declarado deste artefato e ser *"referencia portavel do design system para fora do desenvolvimento deste app"*, e a forma contradizia o proposito.** Portabilidade — levar a identidade para outra ferramenta, outro time, outro ecossistema — quer exatamente o inverso de sete documentos com referencias cruzadas entre si e para as fontes: quer **um arquivo auto-contido**. Sete arquivos e o formato **menos** portavel possivel para a finalidade que o proprio schema enuncia.

`design-system.md` e a folha: frontmatter com os tokens das tres camadas seguido de secoes narrativas — paleta e papel de cada cor, escala tipografica, inventario de element keys, temperamento de motion, shells e paradigmas por rota, ponteiros de lexico. **Auto-contida**: quem a recebe nao precisa de mais nenhum arquivo deste diretorio.

Os sete documentos permanecem como **detalhamento** — quem trabalha dentro do projeto os prefere, porque cada um e navegavel por assunto. A mudanca e de **primazia**: o consolidate entrega a folha, e o detalhamento acompanha.

> **Nota de honestidade.** As regras de validacao deste schema estao escritas em prosa e **nenhum mecanismo as executa**: o `rebuild` roda limpo com documento a mais ou a menos, e um doc sem cabecalho canonico entra no indice como linha nula — cosmetico, sem quebra, sem alerta. Enquanto for assim, o enum acima e contrato **para quem escreve**, nao guarda contra quem esquece.

---

## Tokens consolidados (DTCG 3 camadas) — formato

O `tokens.md` reune as 3 camadas que hoje vivem dispersas (reference em `03-brand-decisions.md`; semantic/component por secao na art-direction) num unico bloco DTCG-shaped, como bloco de codigo dentro do `.md` (P15 — Markdown como substrato; JSON estruturado vive DENTRO do `.md`, nunca arquivo separado):

````markdown
## Reference (primitivos — de core/brand/03-brand-decisions.md)

```json
{
  "color": { "ink": { "$value": "#...", "$type": "color" }, "paper": { "$value": "#...", "$type": "color" } },
  "font": { "display": { "$value": "...", "$type": "fontFamily" } },
  "space": { "unit": { "$value": "8px", "$type": "dimension" } }
}
```

## Semantic (papel — de core/art-direction/ blocos por secao)

```json
{
  "surface": { "page": { "$value": "{color.paper}", "$type": "color" } },
  "text": { "heading": { "$value": "{color.ink}", "$type": "color" } },
  "action": { "primary": { "$value": "{color.accent}", "$type": "color" } }
}
```

## Component (aplicacao — de core/art-direction/ por element key)

```json
{
  "pricing": { "card": { "border": { "$value": "{surface.page}", "$type": "color" } } }
}
```
````

Quando `--refresh` roda pos-Stack-Gate, o header do `tokens.md` nomeia a ferramenta concreta de token (a decisao DTCG/Style-Dictionary da Lente 7 Fase 2, via ADR) — o artefato passa a ser exportavel para o pipeline de tokens real. Antes disso, e a consolidacao capability-level das 3 camadas narradas.

---

## Regras de Validacao

1. **`binding_status: derived_consolidation` obrigatorio** em todo doc — valor fixo, nunca outro.
2. **`pointed_from_briefing: false` obrigatorio e imutavel** — qualquer `true` e violacao (o artefato nao e canonizavel).
3. **`derived_from[]` nao-vazio** — todo doc declara ao menos `core/brand/` + `core/art-direction/` como fontes. Sem proveniencia = artefato orfao (nao regeneravel/auditavel).
4. **Sem hex solto fora de camada reference** — as camadas semantic/component referenciam SEMPRE nomes das camadas 1-2 (`{color.ink}`, `{surface.page}`), nunca valor bruto (mesma regra da art-direction, DESIGN_TAXONOMY §6).
5. **Regeneravel** — o artefato deve poder ser reconstruido byte-a-byte das fontes na versao declarada em `derived_from[]`. Divergencia entre o consolidado e a re-derivacao das fontes = `design_system_stale` (informativo, resolve rodando `/design consolidate --refresh`). NAO e finding bloqueante — o consolidado e projecao, staleness e esperada ate a proxima consolidacao.
