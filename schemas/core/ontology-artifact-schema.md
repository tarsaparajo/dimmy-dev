# Schema: core/ontology/ — Project Ontology Artifact

**Tipo:** Schema canonico para os artefatos do registro de ontologia do projeto em `core/ontology/`.
**Introduzido em:** v1.127.0
**Consumidor primario:** `product-vision-writer` e `briefing-ingest` (**escritores** — o registro cresce no ato de nomear); `/ontology` (`list | verify | refresh`); `briefing-foresight`, `briefing-deepen`, as capacidades transversais e as 32 lentes (**leitores**); `spec-reviewer` e `wave-reviewer` (`ubiquitous_language_drift` ganha referente upstream); `lens-01-domain` (consumidora primaria — o lar de modelagem).
**Protocolo:** `_core/ONTOLOGY_PROTOCOL.md` (fonte da verdade: a distincao taxonomia x ontologia, a regra da palavra nua, a regra da elevacao).

---

## Natureza (o que distingue este artefato)

O plugin tem **taxonomia** — `_core/PRODUCT_TAXONOMY_GLOSSARY.md` diz o que *Engine*, *Subsystem*, *Module* significam **em qualquer projeto**. Este e o registro da **ontologia**: o que cada termo significa **NESTE** projeto, e sobretudo **o que ele nao significa**.

- **vs a Lente 1 (Domain):** a Lente 1 continua sendo o **lar de MODELAGEM** do dominio (bounded contexts, agregados, invariantes). Este e o **VOCABULARIO**, disponivel desde a primeira palavra escrita — na visao de produto, no briefing, nas transversais —, **onze etapas antes** de a Lente 1 existir. A Lente 1 o consome e o aprofunda; nao o substitui.
- **vs `_strategic/{slug}/_definitions/`:** Strategic Mapping e camada paralela, agnostica ao projeto e **nunca canonizada**. Este e do projeto, canonizavel, e consumido pela modelagem.
- **vs os demais `core/`:** os outros topicos declaram **postura** ou **decupagem**; este declara **nome**. Ele nao decide nada sobre o produto — ele fixa como o que ja foi decidido e chamado.

**Natureza de escrita: INCREMENTAL e MULTI-ESCRITOR.** Divergencia deliberada das capacidades transversais irmas: nao ha rodada datada nem `refresh` que reescreve tudo. O registro **cresce no ato de nomear**, escrito por `product-vision-writer` e `briefing-ingest` enquanto eles trabalham. `/ontology` inspeciona e reconcilia; ele **nao e a unica porta de escrita**, e e por isso que o registro nao fica vazio — *um registro cujo unico escritor e um comando opt-in e um registro vazio* (`_core/PRODUCER_BEFORE_CONSUMER_INVARIANT.md`).

---

## Header canonico (frontmatter obrigatorio)

Todo arquivo em `core/ontology/*.md` declara header especializado. O hook `brain_reverse_link_hook.py` reconhece o `canonical_topic` e **nao re-injeta** header base; a pasta `ontology/` **e** o `canonical_topic` (sem remap — como `security/`, `compliance/` e `council/`).

```yaml
---
core_artifact_id: "ontology-{file_kind}-{nanoid-curto}"
canonical_topic: "ontology"
file_kind: "ontology_readme | ontology_term_register | ontology_disambiguation | ontology_key_contracts"
created_at: "{ISO-8601}"
last_updated_at: "{ISO-8601}"
briefing_version_at_creation: string
briefing_version_at_last_update: string
pointed_from_briefing: boolean            # false ate o operador canonizar
pointed_from_anchors: [string]
# --- especifico do topico ---
written_by: [string]                      # OS escritores que ja tocaram este registro
                                          #   (product-vision-writer | briefing-ingest |
                                          #    ontology | operator). LISTA por desenho:
                                          #   registro multi-escritor, e saber QUEM nomeou
                                          #   um termo e o que permite auditar a elevacao.
term_count: integer                       # DERIVADO da tabela (nunca escrito a mao —
                                          #   `_core/DERIVED_COUNTER_INVARIANT.md`)
                                          #   Marca `<!-- derived:from=_term-register.md#terms -->`
                                          #   sobre o bloco de contagem.
locale: string                            # o idioma do vocabulario (metadata.yaml#product_locales[0])
---
```

---

## Forma do topico (FLAT — quatro arquivos, sem rodada datada)

```
core/ontology/
├── README.md                  # file_kind: ontology_readme
├── _term-register.md          # file_kind: ontology_term_register
├── _disambiguation.md         # file_kind: ontology_disambiguation
└── _key-contracts.md          # file_kind: ontology_key_contracts
```

Quando o registro cruzar 50 kB, fragmenta por **P19** (`_term-register.md` como indice + `parts/` por inicial ou por bounded context). O gatilho e tamanho; o eixo de corte declarado e `fragment_axis: "## {termo}"` (`_core/SECTION_EXTENSION_INVARIANT.md`).

---

## 1. `_term-register.md` — o vocabulario controlado

```yaml
terms:
  - term: string                 # o nome canonico, como aparece na prosa
    kind: enum
      # Peca de arquitetura (escala do PRODUCT_TAXONOMY_GLOSSARY):
      #   Module | Service | Engine | Subsystem | System | Platform | Ecosystem
      # Natureza de dominio:
      #   Entity | ValueObject | Event | Role | State | Policy | Metric | Surface
    definition: string           # o que ELE E — uma frase que DECIDE
    is_not: [string]             # o que ELE NAO E — a fronteira
    aliases: [string]            # o que o operador diz e que mapeia para ca
    parent: string | null        # a arvore de contencao (o termo que o contem)
    keys: [string]               # os campos que a entidade carrega (ver _key-contracts.md)
    first_declared_in: string    # path#secao onde nasceu
    declared_by: string          # product-vision-writer | briefing-ingest | ontology | operator
    status: active | deprecated | superseded_by
    superseded_by: string | null
```

> **`is_not[]` e o campo load-bearing, e a razao e aritmetica.** Uma definicao positiva sozinha **nao desambigua**: *"cliente e quem contrata"* e *"cliente e quem usa"* sao ambas positivas e ambas verdadeiras. O que separa e a negativa — *"**Contratante** nao e quem opera a interface; quem opera e o **Operador**"*. Termo com `is_not: []` **vazio e declarado** e legitimo (ha termos sem vizinho confundivel); termo com `is_not` **ausente** e omissao.

**A arvore de contencao.** `parent` materializa a hierarquia que o `README.md` publica como bloco `text`. Ela nao e decoracao: e o que permite ler *"toda Posicao de Ativo pertence a exatamente uma Conta de Provedor"* como fato estrutural em vez de frase.

---

## 2. `_disambiguation.md` — a palavra nua proibida

```yaml
reserved_bare_words:
  - bare_word: string            # a palavra que NAO pode aparecer sozinha
    referent_count: integer      # quantos sentidos ela tem NESTE produto
    reason: string               # os sentidos, enumerados
    qualified_forms: [string]    # as formas que a substituem
    enforcement: forbidden | discouraged
    registered_at: string
```

O padrao canonico da declaracao:

> A palavra `Conta` **nunca aparece isolada** em contrato de dominio: o tipo e sempre `Conta de Provedor`, `Posicao de Ativo`, `Saldo em Moeda` ou `Conta Contabil`.

**Por que a proibicao e do termo NU e nao do uso ambiguo.** A palavra nua e o que um leitor — humano ou agente — **resolve sozinho**; a forma qualificada e o que ele **nao consegue resolver errado**. Proibir a nua custa uma regra; corrigir a resolucao custa rastrear onde ela foi feita, e ela e feita em silencio.

> **E o custo e assimetrico quando o produto e agentico.** Um humano desambigua por contexto e nem percebe que o fez. Um agente resolve o homonimo **uma vez por chamada**, sem registro, e duas chamadas podem resolver diferente — comportamento nao-deterministico cuja causa nao aparece em lugar nenhum.

---

## 3. `_key-contracts.md` — as chaves por entidade

```yaml
contracts:
  - entity: string               # o termo do registro
    contract_block: string       # o nome do bloco (snake_case), como sai no documento
    keys:
      - key: string              # snake_case
        meaning: string
        immutable: boolean       # observacao preservada (true) vs derivacao (false)
        group: string | null     # agrupamento visual do bloco
```

O contrato e o que transforma um substantivo em **coisa construivel**. Um termo com definicao e sem chaves e um nome; um termo com chaves e algo que o desenvolvedor consegue erguer.

E ele resolve de graca uma ambiguidade que prosa nenhuma resolve: **`quantidade_nativa` e `valor_convertido` sao campos distintos**, e nomea-los separadamente impede a confusao que nenhuma frase evitaria — *nenhuma apresentacao em outra moeda apaga o ativo original*.

`immutable` carrega a distincao **observacao x derivacao**: o que foi observado nao e reescrito; o que foi derivado carrega a fonte e o instante.

---

## Regras de validacao

1. **Todo termo tem `definition` e `is_not` DECLARADOS.** `is_not: []` vazio e resposta valida; `is_not` ausente e omissao — *a lista vazia e um resultado, a chave ausente e uma pergunta sem resposta*.
2. **Um nome por coisa, uma coisa por nome.** Dois termos com a mesma `definition` = `duplicate_term_sense`; um termo com dois registros = colisao.
3. **`aliases[]` nao colide com `term`.** Um alias que e termo canonico de outra entrada e homonimo nao declarado — vai para `_disambiguation.md`.
4. **Palavra em `reserved_bare_words` tem `qualified_forms` nao-vazio.** Proibir sem oferecer substituto e proibir o vocabulario.
5. **`term_count` e DERIVADO.** Nunca escrito a mao; marca `derived:from` obrigatoria (`_core/DERIVED_COUNTER_INVARIANT.md`).
6. **`declared_by` obrigatorio.** Saber **quem** nomeou um termo e o que permite auditar a elevacao — quando o `briefing-ingest` eleva prosa generalista a termo ubiquo, ele **decidiu** algo, e a decisao precisa ter autor.
7. **A elevacao de palavra proibida NAO e automatica.** Quando a fonte usa uma palavra registrada como nua e `forbidden`, o escritor **pergunta** — e decisao de produto — e registra a resposta. *Escolher em silencio e o defeito que o protocolo existe para impedir, cometido pelo proprio plugin.*

---

## Findings

| Finding | Severidade | Emissor | Condicao |
|---|---|---|---|
| `bare_ambiguous_term` | `medium` | `spec-reviewer`, `wave-reviewer`, `/ontology verify` | palavra `forbidden` usada **nua** em substrato canonico |
| `unregistered_term` | `low` (consultivo) | `/ontology verify` | termo recorrente em negrito/PascalCase ausente do registro |
| `ontology_absent_with_surface` | `medium` | `/readiness briefing` | visao de produto ou briefing populado e `core/ontology/` ausente |
| `ontology_canonical_not_consulted` | `high` | `wave-reviewer` §5.12 | a Lente 1 modelou o glossario ubiquo **sem** consultar o registro canonizado |

**`ubiquitous_language_drift` ganha referente upstream (aditivo).** Quando `core/ontology/` existe, ele compara contra o registro; quando nao existe, continua comparando contra a Lente 1, exatamente como sempre fez. **Nenhuma cobranca nova sobre projeto que nao tem o registro.**

---

## Anti-padroes

- **Registro escrito so pelo comando.** Se `/ontology` for a unica porta de escrita, o registro fica vazio e os findings rodam sobre conjunto vazio reportando verde. Mitigacao: os produtores escrevem (natureza multi-escritor, acima).
- **Definicao sem fronteira.** Termo com `definition` rica e `is_not` vazio-por-omissao nao desambigua nada. Mitigacao: regra 1.
- **Proibir sem substituir.** Marcar palavra como `forbidden` sem `qualified_forms`. Mitigacao: regra 4.
- **Elevar em silencio.** O `briefing-ingest` escolher um dos sentidos de uma palavra proibida sem perguntar. Mitigacao: regra 7.
- **Duplicar a Lente 1.** Modelar bounded context, agregado ou invariante de dominio aqui. Mitigacao: a fronteira da secao "Natureza" — aqui e **vocabulario**, la e **modelagem**.
- **Contador a mao.** `term_count` escrito e nao derivado. Mitigacao: regra 5.

---

## Referencias cruzadas

- `_core/ONTOLOGY_PROTOCOL.md` — o protocolo (a distincao, a regra da palavra nua, a regra da elevacao).
- `_core/PRODUCT_TAXONOMY_GLOSSARY.md` — a taxonomia do plugin; a escala `kind` sai dela.
- `_core/PRODUCER_BEFORE_CONSUMER_INVARIANT.md` — a razao da natureza multi-escritor.
- `_core/DERIVED_COUNTER_INVARIANT.md` — `term_count`.
- `_core/SECTION_EXTENSION_INVARIANT.md` — `fragment_axis` quando o registro cruzar o teto.
- `skills/product-vision-narrative/SKILL.md` Fase 1 — o produtor upstream.
- `agents/briefing/briefing-ingest.md` — o produtor de destilacao (a elevacao).
