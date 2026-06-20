# Schema: Abstraction Output (Meta-schema — Saida Schema-First Emergente)

**Tipo:** Meta-schema de saida estruturada.
**Consumidores:** `briefing-foresight` (gera saida schema-first sob medida quando o operador pede sugestoes sobre abstracao); `briefing-ingest` (gera mesma saida schema-first quando o operador pede sistematizacao explicita de abstracao no briefing).
**Fase:** Briefing (Capacidade de abstracao introduzida em v1.10.0).
**Versao do schema:** 1.0 (introduzido em v1.10.0).

---

## Proposito

Quando o operador solicita ao `briefing-foresight` sugestoes sobre abstracao em plataformas (ou ao `briefing-ingest` uma sistematizacao explicita de abstracao no briefing), o agente age como **engenheiro de documento** e produz uma saida estruturada **schema-first** sob medida — gerada conforme o pedido, com forma emergente.

**Este meta-schema NAO declara a forma exata da saida.** Forma exata e responsabilidade do agente, conforme o pedido especifico. O meta-schema declara apenas as **invariantes** que qualquer saida sobre abstracao deve respeitar.

A razao para esta abordagem: o operador pode pedir desde uma matriz simples (eixos x momento) ate uma arvore profunda (camadas com eixos pendurados como folhas), passando por cartoes por eixo, comparativos entre opcoes, ou formatos hibridos. Fechar a forma engessaria o foresight como engenheiro de documento.

---

## Princípio P1 honrado

A saida e **amostragem sistematica para decisao humana**, nao prescricao. Operador escolhe o que incorporar; quando aceito, conteudo passa pelo `briefing-ingest` para roteamento semantico em prosa narrativa no briefing.

---

## Invariantes obrigatorias

Toda saida estruturada sobre abstracao gerada pelo `briefing-foresight` (ou pelo `briefing-ingest` quando solicitado explicitamente) deve satisfazer:

### Inv-1. Ancoragem no projeto

Cada item da saida (eixo, camada, padrao, recomendacao) deve estar **ancorado em evidencia do briefing atual** OU declarado explicitamente como **sugestao de expansao** com racional.

Forma livre — pode ser campo `evidence` apontando para secao do briefing, pode ser citacao narrativa inline, pode ser indice por bounded context, etc. O que importa: o operador consegue auditar de onde veio cada sugestao.

### Inv-2. Cruzamento camada + eixo (quando aplicavel)

Quando a saida toca tanto camadas (`_core/ABSTRACTION/core/TAXONOMY.md`) quanto eixos (`_core/ABSTRACTION/core/AXES_CATALOG.md`), a saida deve **correlacionar explicitamente** os dois. Ex.: "Provider Abstraction (eixo 1) materializa-se via Provider + Adapter + ACL (camadas 7-9) nesta lente".

Quando o pedido toca apenas um dos dois (ex.: operador pediu "sugestoes sobre os 18 eixos"), cruzamento explicito nao e necessario — mas eixos relevantes devem citar camadas-irma para orientar implementacao futura.

### Inv-3. Fonte dos termos canonicos

Todo termo canonico usado na saida (de `ABSTRACTION/core/TAXONOMY.md` ou `ABSTRACTION/core/AXES_CATALOG.md`) vem com **referencia explicita** ao documento canonico de origem. Pode ser via campo `source`, via footnote, via citacao inline — desde que auditavel.

Termos macro do `PRODUCT_TAXONOMY_GLOSSARY.md` (Module, Service, Engine, etc.) tambem citam fonte quando relevante.

### Inv-4. Trade-offs declarados

Cada recomendacao traz **pelo menos um trade-off explicito** — custo, complexidade, prematuridade, lock-in, blast radius, manutencao, time-to-value, etc. Heuristicas do `ABSTRACTION/core/TAXONOMY.md` (14 heuristicas finais) sao fonte primaria de trade-offs.

Recomendacao sem trade-off declarado e anti-padrao da saida — operador nao consegue tomar decisao informada sem ver o que se perde.

### Inv-5. Preservacao da decisao humana

A saida NUNCA toma decisao no lugar do operador. NUNCA grava no briefing automaticamente.

Quando o operador aprova um item da saida, o foresight passa o **conteudo do item em prosa narrativa** ao `briefing-ingest`, que aplica decomposicao semantica e roteamento conforme topologia atual do briefing. Sugestao aceita nao vai direto ao briefing.

### Inv-6. Amostragem, nao exaustao

A saida devolve **apenas o que e relevante** ao pedido do operador. Saida com todos os 18 eixos por padrao e anti-padrao — o foresight tem acesso aos 18 para consulta, nao para devolucao bruta.

Quando o pedido e ambiguo ("me mostre sobre abstracao"), o foresight pode oferecer amostragem inicial pequena (3-5 eixos / camadas mais relevantes ao briefing atual) e perguntar se o operador quer aprofundar areas especificas.

### Inv-7. Forma emergente, mas declarada

O agente DEVE declarar no inicio da saida **qual forma escolheu** e por que ela serve ao pedido. Ex.: "Estou usando matriz eixo x momento porque seu pedido foi 'o que ja e abstrato e o que ainda nao'" — uma frase basta. Isso ajuda o operador a entender a saida sem reverse-engineering.

---

## O que NAO esta neste schema

- **Lista fechada de campos.** Forma emergente conforme pedido.
- **Tipos / cardinalidades.** Cada saida escolhe seus tipos.
- **Validador automatico.** Conformidade e auditada por revisor humano (operador), nao por linter.
- **Edge type ou node type no grafo.** A saida estruturada e artefato efemero de decisao — nao gera node no grafo. O que pode gerar edge no grafo e a consulta posterior das lentes (`consults_canonical`) quando a sugestao for incorporada.

---

## Exemplos de formas validas (ilustrativas, nao prescritivas)

### Forma A — Matriz eixo x momento

```yaml
output_form: "matriz eixo x momento (escolhido porque pedido foi 'o que ja e abstrato hoje vs futuro')"
matrix:
  - axis: Provider Abstraction
    source: _core/ABSTRACTION/core/AXES_CATALOG.md#1
    current_state: "implicito no codigo — fornecedor X hardcoded"
    evidence: "briefing/parts/03-integracoes.md secao Pagamento"
    suggested_evolution: "extrair Port + Adapter quando segundo provider for confirmado"
    trade_offs:
      - "abstracao prematura: heuristica 'nao abstraia antes do segundo provider real' (ABSTRACTION/core/TAXONOMY.md heuristica 1)"
```

### Forma B — Arvore por camada com eixos como folhas

```yaml
output_form: "arvore por camada da taxonomia com eixos pendurados"
tree:
  - layer: Provider (Strategy)
    source: _core/ABSTRACTION/core/TAXONOMY.md#taxonomia-de-camadas
    relevant_axes:
      - Provider Abstraction (eixo 1)
      - Pricing Abstraction (eixo 11)
    context_in_briefing: "Mirror Edition Engine aponta para LLM Provider"
    trade_offs:
      - "lock-in vs portabilidade"
```

### Forma C — Cartoes por eixo

```yaml
output_form: "cartoes por eixo focados nos 4 eixos mais relevantes ao briefing"
cards:
  - axis_id: 3
    axis_name: Tenant Abstraction
    pergunta_que_responde: "para quem executa"
    status_atual_no_projeto: "single-tenant implicito"
    sugestao_de_evolucao: "manter single-tenant; introduzir tenant explicito apenas quando proposta B2B vier"
    trade_offs:
      - "tenant prematuro inflaria modelagem sem ROI"
      - "tenant tardio exige migracao de dados quando vier"
```

Todas as tres formas obedecem invariantes Inv-1 a Inv-7. Cada uma serve a um tipo de pedido diferente.

---

## Referencias cruzadas

- Taxonomia detalhada de abstracao: `_core/ABSTRACTION/core/TAXONOMY.md`
- Catalogo de 18 eixos transversais: `_core/ABSTRACTION/core/AXES_CATALOG.md`
- Skill protocolar: `skills/abstraction-protocol/SKILL.md`
- Agente foresight: `agents/briefing/briefing-foresight.md` (principio 9, subsecao "Foresight de Abstracao")
- Agente ingest: `agents/briefing/briefing-ingest.md` (principio 10, subsecao "Aplicacao da Taxonomia de Abstracao")
- Edge type: `schemas/_graph/edge-schema.md#consults_canonical`
