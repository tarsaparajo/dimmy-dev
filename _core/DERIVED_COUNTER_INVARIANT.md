# Invariante do Contador Derivado — todo contador é derivado ou é drift (v1.122.0+)

**Tipo:** Invariante canônico do plugin.
**Consumidores:** todo artefato que declare uma contagem — registros, catálogos, READMEs de domínio, `canonical_description`, tabelas de síntese; `brain-map`; `/plugin-coherence-check`; os revisores.
**Introduzido em:** v1.122.0.

---

## O enunciado

> **Manter N cópias de um número sincronizadas à mão é uma tarefa que falha por desenho.**
>
> Todo contador declarado ou é **derivado** da tabela que o alimenta, ou é **drift esperando acontecer** — e o drift erra para cima, que é a direção que ninguém audita.

## A medição que define a classe

Um registro de obrigações mantinha **107 linhas numa tabela plana**, e a contagem delas aparecia — escrita à mão — em **seis lugares**:

1. a tabela de cortes agregados (total, por prioridade, por status, por tipo de dono);
2. a tabela por domínio (uma linha de seis números por domínio);
3. o `canonical_description` do frontmatter, **em prosa dentro de um campo YAML**;
4. quatro menções nominais no corpo (*"31 das 104"*, *"39 obrigações P0"*);
5. o `README` do domínio, com **outra** tabela de síntese;
6. a tabela de domínios do `README`, com a contagem por domínio de novo.

**Seis lugares, uma verdade, zero derivação.** Acrescentar três obrigações exigia editar os seis à mão. E havia divergência **pré-existente** já instalada: um mapa declarava *"20 regimes incidentes"* enquanto a tabela tinha **21 linhas** — o tipo de erro que só se descobre contando, e que ninguém conta porque o número está escrito ali.

**Não há descuido nisto.** O plugin *institui* o padrão: os templates de `README` e de registro **pedem** a tabela de síntese, sem oferecer derivação.

## As três causas estruturais que um detector precisa conhecer

Uma contagem por prefixo erra por três razões somadas, e as três aparecem juntas:

1. **O template mora no mesmo arquivo que os dados** e casa com o mesmo padrão — um `grep -c '^### BUG-'` conta o template.
2. **Adendos reusam o prefixo do cabeçalho** (`### BUG-020 — ADENDO`), então continuações contam como entradas.
3. **Ids colidem e ids são pulados** — dois itens com o mesmo número, um número nunca usado.

Resultado: `count(cabeçalhos) ≠ count(ids distintos) ≠ count(entradas)`, e as três medidas **divergem em direções diferentes**. Medido: `total_entries` declarava **65**; o disco dava **61**.

## As três regras

**1. Marca de derivação.** Todo bloco de contagem declara de onde deriva:

```markdown
<!-- derived:from=_obligation-register.md#tabela-de-obrigacoes -->
```

O `brain-map` **recomputa** no rebuild em vez de comparar. Um contador recomputado não pode divergir.

**2. Enquanto a derivação não existir, a edição sincroniza na mesma passada.** Toda capacidade que edite uma tabela contável **recomputa da própria tabela** e sincroniza todas as cópias no mesmo ato, declarando a contagem derivada no output. Não é elegante; é o que impede o drift de nascer.

**3. `synthesis_count_drift` (`medium`).** `brain-map check` emite quando um número **em prosa** diverge da tabela que o alimenta. Complementa `substrate_count_mismatch` (v1.106.0), que compara a contagem declarada no frontmatter com o disco: aquele cobre o campo, este cobre **a prosa e as tabelas espelhadas**.

## A doutrina que o plugin já tinha e não estendeu

`sdd_progress` é derivado do grafo desde a v1.34.0, com a instrução explícita: *"NÃO é incrementado à mão; é DERIVADO"*. **A decisão foi tomada para os contadores de progresso e nunca desceu aos contadores de registro.** É a mesma doutrina, aplicada a menos lugares do que deveria — o padrão que reaparece em toda esta auditoria.

## O corolário da contagem que sobe

> **Se a contagem sobe depois de um trabalho de remoção bem-feito, a métrica está errada, não o trabalho.**

Remover uma declaração obsoleta de forma auditável exige **escrever sobre ela** (*"[REVOGADO] — antes dizia X, e saiu porque Y"*), e esse texto **contém X**. Quanto melhor o registro da revogação, mais alta a contagem por ocorrência. Medido: após reescrever cinco arquivos, a contagem por ocorrência deu **26 · 13 · 25 · 22** — números que, lidos ingenuamente, diziam *"o trabalho não foi feito"*; a medição por **afirmação** deu **0** afirmações vivas.

Daí a cláusula §10 do `_core/VERIFICATION_CONTRACT.md`: **varredura de remoção mede afirmação, não ocorrência.**

## Referências

- `_core/VERIFICATION_CONTRACT.md` §10 (unidade de medida) e §11 (superfície da varredura).
- `_core/EMPTY_EXTRACTION_INVARIANT.md` — o zero e o total.
- `_core/ABSENCE_CLAIM_PROTOCOL.md` — o irmão proposicional.
- `schemas/project/metadata-schema.md#sdd_progress` — a decisão de derivar, tomada em v1.34.0.
