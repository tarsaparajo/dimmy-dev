---
id: schema-fixture-invariant
type: core-protocol
version: "1.107.0"
---

# O fixture deriva do SCHEMA, não do código

> **Uma frase:** *um fixture escrito a partir do código testa o código contra si mesmo — ele passa sempre, e a conformidade ao contrato publicado nunca é medida.*

## O problema, medido

Cinco defeitos independentes, encontrados numa única passada de campo, têm a **mesma assinatura**: o plugin exercitou a forma que o código aceita, e documentou a forma que quebra.

| Onde | O schema documenta | O plugin exercitou | O que aconteceu |
|---|---|---|---|
| `supersedes_run` | `string \| null` — **375 declarações `\| null` no corpus** | só valor preenchido | `null` virou nó chamado `"null"`; **8 de 8 arestas do tipo novo nasceram quebradas** |
| `supersedes_run` | *"a rodada que esta substitui"* (um run-id) | o fixture escreveu **um caminho** | quem escreve o run-id documentado ganha aresta quebrada |
| apêndice externalizado | ponteiro **no índice** | o plugin materializa o ponteiro **numa parte** | a isenção ficou **inerte no layout que ela existe para cobrir** |
| ordenação do rollup | self-test afirma *"ordena por severidade canônica"* | o código ordena **alfabeticamente** | o teste exercitava o helper, nunca a saída |
| corpus de migrações | 12 chaves YAML + 7 seções obrigatórias | **9 formas** de rubrica | a única que a capacidade lê por nome existe em **23,5%** dos arquivos |

Em todos, **o self-test passou**. Ele não podia falhar: ele não estava medindo o contrato.

## A regra

> **Todo fixture de um campo cobre os valores que o SCHEMA documenta** — não os valores que o código acerta.

Três corolários operacionais, todos mecanicamente verificáveis:

1. **Todo campo `string | null` com leitor nomeado tem fixture com o valor `null`.** O `null` não é caso de borda: ele é o valor documentado para "não se aplica" e é o estado da **maioria** dos artefatos na maioria dos campos. Um campo cujo `null` quebra o motor **não tem tipo `string | null`** — tem tipo `string`, e o schema está mentindo.

2. **Quando o schema admite mais de uma FORMA, o fixture cobre todas.** Um campo descrito como *"a rodada"* que o motor resolve como caminho precisa de fixture nas duas formas — ou o schema precisa mudar de nome. **O nome do campo é a documentação que o operador lê primeiro.**

3. **Quando o self-test afirma uma propriedade em prosa, ele exercita essa propriedade.** Um teste que afirma "ordena por X" e só exercita o comparador não testou a ordenação; ele testou o comparador, e a prosa virou uma afirmação sem lastro dentro do próprio aparato de verificação.

## Por que isto não é sobre disciplina pessoal

A tentação é ler os cinco casos como desatenção. Não são: **o caminho de menor esforço leva a eles**. Quem escreve um fixture logo depois de escrever o código tem o código na cabeça, e escreve o insumo que ele sabe que funciona. O schema está noutro arquivo, e frequentemente foi escrito por outro ato.

Por isso o remédio é **mecânico, não exortativo** — ver a categoria de lint abaixo.

## O lint: `schema_null_without_fixture`

Auditado por `/plugin-coherence-check` (**Categoria AF**), severidade **bloqueante do bump**:

> Para todo campo declarado `| null` nos `schemas/` **que o motor lê** (isto é, que aparece no vocabulário fechado de `parse_frontmatter`, de `parse_core_header` ou nas sub-chaves conhecidas de `_list_of_maps`), existe pelo menos um fixture de self-test que atribui a ele um literal nulo.

O recorte "que o motor lê" é o que torna o lint executável em vez de aspiracional: o corpus tem **274 nomes de campo distintos** declarados `| null`, e apenas ~28 cruzam com o vocabulário do motor. Cobrar fixture dos 274 seria ruído; cobrar dos ~28 é uma lista finita e verificável.

## Fronteira — o que este invariante NÃO exige

- **Não exige fixture para campo que o motor não lê.** Um campo `| null` consumido apenas por um agente (prosa) está fora: não há o que mecanizar.
- **Não exige cobertura de todo valor do enum.** A regra é sobre o valor **nulo** e sobre **formas alternativas declaradas**, que são as duas fontes medidas de divergência. Enums já são cobrados pela paridade emissor↔enum.
- **Não substitui a contraprova.** Fixture com `null` prova que o nulo não quebra; a **contraprova** — o valor real continua produzindo o efeito — prova que a normalização não desligou o campo. As duas são obrigatórias, e é a segunda que impede "corrigir" um detector transformando-o em silêncio.

## Referências

- `_core/EMPTY_EXTRACTION_INVARIANT.md` — a assinatura irmã: extração cujo vazio é válido precisa de total declarado independentemente.
- `_core/DETECTOR_COMPARISON_INVARIANT.md` — a outra causa de fundo da mesma passada: um detector compara duas coisas estruturadas.
- `_core/ANCHOR_RESOLUTION_PROTOCOL.md` — onde vivem as formas de âncora que este invariante manda cobrir.
