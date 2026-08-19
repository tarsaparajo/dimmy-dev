# Protocolo da Ontologia — a taxonomia é do plugin, a ontologia é do projeto (v1.127.0+)

**Tipo:** Protocolo canônico do plugin.
**Consumidores:** `product-vision-writer`, `briefing-ingest`, `briefing-foresight`, `briefing-deepen`, as 32 lentes (a Lente 1 como lar de modelagem), `sdd-slice`, `impl-reviewer`, `spec-reviewer`, `wave-reviewer`, e toda capacidade transversal que nomeia coisa.
**Introduzido em:** v1.127.0.

---

## O enunciado

> **O plugin tem TAXONOMIA e não tinha ONTOLOGIA.**
>
> A taxonomia (`_core/PRODUCT_TAXONOMY_GLOSSARY.md`) diz o que *Engine*, *Subsystem*, *Module* e *Platform* significam **em qualquer projeto**. A ontologia diz o que **`cliente` significa NESTE projeto** — e, sobretudo, **o que ele não significa**.

E a segunda faltava inteira.

## O defeito, na sua forma mais barata de reconhecer

Uma palavra comum carrega vários sentidos dentro do mesmo produto. `cliente` pode ser: a empresa que assina o contrato; a pessoa que usa a interface; o consumidor final do cliente da empresa; o aplicativo que consome a API; e o registro no CRM. **Cinco referentes, uma palavra.**

Nada disso é ambíguo enquanto um humano escreve. Fica ambíguo quando:

- uma lente lê o briefing e modela `Cliente` como agregado, enquanto outra o modela como ator;
- uma spec escreve *"o cliente recebe a notificação"* e a implementação não sabe qual dos cinco;
- **um agente do produto** — um sistema agêntico — recebe o termo num prompt e escolhe o referente por conta própria, silenciosamente, a cada execução.

> **O último é o mais caro, e é o que torna isto urgente.** Um humano desambigua por contexto e nem percebe que o fez. Um agente resolve o homônimo **uma vez por chamada**, sem registro, e duas chamadas podem resolver diferente — o que produz comportamento não-determinístico cuja causa não aparece em lugar nenhum.

## Onde a linguagem ubíqua vivia, e por que era tarde

O único lugar em que a linguagem ubíqua era **formalizada** é a **Lente 1 (Domain), na Onda 2** — depois do Architecture Gate.

Tudo o que vem antes opera sem registro: a visão de produto, o briefing, `/harness`, `/system-planes`, `/data-vision`, `/devops`, `/compliance`, `/security`, `/solution-design`, `/component-orchestration` e o grupo de Design inteiro. **Todos nomeiam coisas. Nenhum tinha onde registrar o nome.**

E o finding que cobra a coerência — `ubiquitous_language_drift`, no `spec-review` e no `wave-review` — compara contra *"os termos da Lente 1"*: **rio abaixo do lugar onde o termo nasce.** Ele detecta a divergência depois de ela ter atravessado meia dúzia de substratos.

## A ontologia é escrita por quem NOMEIA, não por um passo separado

Esta é a decisão de desenho que faz o protocolo funcionar em vez de virar mais um artefato que ninguém mantém.

**`core/ontology/` é escrito incrementalmente pelos produtores** — o `product-vision-writer` quando projeta o vocabulário, o `briefing-ingest` quando destila e eleva. Não há um passo *"agora registre a ontologia"* que alguém precisa lembrar de rodar; o registro cresce **no ato de nomear**.

O comando `/ontology` é **leve e opcional** (`list | verify | refresh`) — ele inspeciona, confere e reconcilia. Ele **não é** a única porta de escrita, e é justamente por isso que o registro não fica vazio: um registro cujo único escritor é um comando opt-in é um registro vazio (é a classe que o `_core/PRODUCER_BEFORE_CONSUMER_INVARIANT.md` nomeia).

## Os três artefatos

### 1. `_term-register.md` — o vocabulário controlado

```yaml
terms:
  - term: string                 # o nome canônico, como aparece na prosa
    kind: enum                   # a escala do PRODUCT_TAXONOMY_GLOSSARY quando é peça de
                                 #   arquitetura (Module | Service | Engine | Subsystem |
                                 #   System | Platform | Ecosystem); ou a natureza de
                                 #   domínio (Entity | ValueObject | Event | Role |
                                 #   State | Policy | Metric | Surface)
    definition: string           # o que ELE É — uma frase que decide
    is_not: [string]             # o que ELE NÃO É — a fronteira, e é aqui que a
                                 #   ambiguidade morre
    aliases: [string]            # o que o operador diz e que mapeia para cá
    parent: string | null        # a árvore de contenção
    keys: [string]               # o contrato de campos que a entidade carrega
    first_declared_in: string    # path#seção onde nasceu
    status: active | deprecated | superseded_by
```

**`is_not[]` é o campo load-bearing.** Uma definição positiva sozinha não desambigua — *"cliente é quem contrata"* e *"cliente é quem usa"* são as duas positivas e verdadeiras. O que separa é a negativa: *"**Contratante** não é quem opera a interface; quem opera é o **Operador**."*

### 2. `_disambiguation.md` — a palavra nua proibida

```yaml
reserved_bare_words:
  - bare_word: string            # a palavra que NÃO pode aparecer sozinha
    reason: string               # quantos referentes ela tem neste produto
    qualified_forms: [string]    # as formas que a substituem
    enforcement: forbidden | discouraged
```

O padrão canônico:

> A palavra `Conta` **nunca aparece isolada** em contrato de domínio: o tipo é sempre `Conta de Provedor`, `Posição de Ativo`, `Saldo em Moeda` ou `Conta Contábil`.

**Isto não é preciosismo de nomenclatura — é o mecanismo.** A palavra nua é o que um agente resolve sozinho; a forma qualificada é o que ele não consegue resolver errado. Proibir a nua é mais barato que corrigir a resolução.

### 3. `_key-contracts.md` — as chaves por entidade

```yaml
contracts:
  - entity: string               # o termo do registro
    keys:
      - key: string              # snake_case, o nome do campo
        meaning: string
        immutable: boolean       # o campo é observação preservada, ou derivação?
```

O contrato de chaves é o que transforma um substantivo em algo **tangível**. Um termo com definição e sem chaves é um nome; um termo com chaves é uma coisa que o desenvolvedor consegue construir. E ele resolve, de graça, uma ambiguidade que a prosa não resolve: *quantidade nativa* e *valor convertido* são campos diferentes, e nomeá-los separadamente impede a confusão que nenhuma frase evitaria.

## O que os produtores passam a fazer

**`product-vision-writer`** — a linguagem ubíqua deixa de ser *"o esqueleto invisível"* e passa a ser **seção publicada** do documento, com: a **árvore de contenção**, uma subseção por termo (com a definição negativa), o **contrato de chaves por entidade**, e os **invariantes** numerados (as leis que a estrutura obedece). O inventário continua existindo como disciplina de coerência — o que muda é que ele **também sai no documento**, porque é o que o leitor consulta e o que o briefing herda.

**`briefing-ingest`** — ao destilar visão narrativa, **eleva** a prosa para termo ubíquo aplicando a escala do glossário taxonômico (o que ele já faz na postura GDD) **e registra o termo**. Quando o material de origem é generalista — *"o sistema gerencia os clientes"* —, a elevação é o momento em que a ambiguidade é decidida, e a decisão precisa ficar registrada, não implícita na escolha de palavra.

> **A regra da elevação:** quando a fonte usa uma palavra que já está no registro de desambiguação como nua e proibida, o `briefing-ingest` **não escolhe sozinho**. Ele pergunta — é decisão de produto — e registra a resposta. Escolher em silêncio é exatamente o defeito que o protocolo existe para impedir, cometido pelo próprio plugin.

## Como é cobrado

| Finding | Severidade | Condição |
|---|---|---|
| `bare_ambiguous_term` | `medium` | palavra declarada `forbidden` no registro de desambiguação usada **nua** num substrato canônico |
| `unregistered_term` | `low` (consultivo) | termo em negrito/PascalCase recorrente que não está no registro |
| `ontology_absent_with_surface` | `medium` | o projeto tem visão de produto ou briefing populado e `core/ontology/` não existe |
| `ontology_canonical_not_consulted` | `high` | a Lente 1 modelou o glossário ubíquo **sem** consultar o registro canonizado |

E o `ubiquitous_language_drift` (que já existe) **ganha referente upstream**: quando `core/ontology/` existe, ele compara contra o registro; quando não existe, continua comparando contra a Lente 1, como sempre fez. **Aditivo — nenhuma cobrança nova sobre projeto que não tem o registro.**

## Fronteira — o que este protocolo NÃO é

- **Não substitui a Lente 1.** A Lente 1 continua sendo o **lar de modelagem** do domínio: bounded contexts, agregados, invariantes de domínio. O registro é o **vocabulário**, disponível desde a primeira palavra escrita; a Lente 1 o consome e o aprofunda.
- **Não é o glossário taxonômico.** `_core/PRODUCT_TAXONOMY_GLOSSARY.md` é do **plugin** e vale para todo projeto. Este registro é do **projeto** e não vale para nenhum outro.
- **Não é Strategic Mapping.** `_strategic/{slug}/_definitions/` é camada paralela, agnóstica ao projeto e nunca canonizada. O registro de ontologia é **do projeto**, canonizável e consumido pela modelagem.
- **Não força vocabulário em inglês nem em português.** O idioma é o do projeto (`metadata.yaml#product_locales`); o que o protocolo exige é **um nome por coisa e uma coisa por nome**.

## Referências

- `_core/PRODUCT_TAXONOMY_GLOSSARY.md` — a taxonomia do plugin; a escala `kind` do registro sai dela.
- `_core/PRODUCER_BEFORE_CONSUMER_INVARIANT.md` — a razão de o registro ser escrito pelos produtores, e não por um comando opt-in.
- `_core/RECONNAISSANCE_PROTOCOL.md` (v1.128.0+) — os registros de alvo nomeiam coisas, e nomeiam com termos daqui.
- `schemas/core/ontology-artifact-schema.md` — a forma dos três artefatos.
