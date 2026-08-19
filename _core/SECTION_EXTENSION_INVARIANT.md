# Invariante da Extensão de Seção — o plugin define o endereço e não define a seção (v1.126.0+)

**Tipo:** Invariante canônico do plugin.
**Consumidores:** toda capacidade que move, copia, absorve, fragmenta, promove ou remove seção — fragmentação P17/P19, `evolving-router` §8.1bis, absorção em fusão de artefato, `auto-fix` de section-anchor drift, `brain-map`, os revisores.
**Introduzido em:** v1.126.0.

---

## O enunciado

> **O bloco de um heading de nível *N* vai da sua linha até a linha imediatamente anterior ao próximo heading de nível ≤ *N*, ou ao fim do arquivo. Uma seção CONTÉM as suas subseções.**
>
> **Toda operação que move, copia, absorve, fragmenta ou remove seção opera sobre o BLOCO, nunca sobre a linha do heading.**

Custa um parágrafo, e fecha quatro capacidades de uma vez.

## O que o plugin definia e o que não definia

| conceito | onde é definido | estava definido? |
|---|---|---|
| endereço de seção | `ANCHOR_RESOLUTION_PROTOCOL` — *"a âncora de seção é o slug de um heading"* | **sim** |
| **extensão** — onde ela termina | — | **em lugar nenhum** |
| relação pai-filho entre headings | — | **em lugar nenhum** |
| o que *"mover uma seção"* move | — | **em lugar nenhum** |

**Isso define endereço, e está certo.** Mas toda operação real sobre substrato precisa da **extensão**, e sem ela cada agente reinventa a regra — **e a regra que parece óbvia (`de um heading ao próximo`) é justamente a errada, porque ignora nível.**

## As quatro capacidades que dependem dela

1. **Fragmentação (P17/P19)** — parte um artefato em fragmentos. *Onde corta?* O gatilho é **tamanho**; o corte é **estrutura**.
2. **Promoção de branch ao trunk** (`evolving-router` §8.1bis) — promove *"o bloco Apontamento Canônico"*. **"Bloco" aparecia na doutrina sem definição operacional.**
3. **Absorção em fusão de artefato.**
4. **`auto-fix` de section-anchor drift** — re-aponta uma âncora para *"o heading renomeado"*. **Sem noção de árvore, não distingue renomear um pai de renomear um filho.**

## O que a ausência custou

Medido: uma absorção que anexou a **seção-pai e os filhos dela separadamente** — porque cada um tinha slug próprio e nenhum era "já presente" — produziu **722 duplicatas em 38 artefatos**, com **zero duplicatas prévias em qualquer dos dois lados**.

E quando as duas leituras convivem no mesmo pipeline — um agente absorvendo por *"próximo heading"* e outro por *"nível ≤"* —, o conteúdo duplica **silenciosamente**: os dois anexam, nenhum detecta, e **o resultado passa em todo gate porque duplicata de heading não é âncora quebrada**.

## O dual que ninguém pegava

O plugin tinha detector para o **inverso** — a âncora que aponta para heading inexistente (`section_not_found`, o drift de section-anchor, o `auto-fix` de heading renomeado). **Nenhum pegava o dual:** dois headings com o mesmo slug no mesmo arquivo.

E **o dual é pior de auditar, porque não falha**: a âncora resolve — **para a primeira ocorrência** — e ninguém sabe que havia uma segunda. Se as duas divergirem (e divergem no instante em que alguém editar uma), o artefato passa a **afirmar duas coisas sob o mesmo endereço**.

É a mesma classe que o plugin já nomeou noutro nível: *"duas versões do mesmo `lens-NN` reintroduzem a colisão de `node_id`… um artefato por lente é invariante do sistema"*. **A doutrina existia para o arquivo e não descia para a seção.**

> O guard `duplicate_section_slug` **existe e funciona** — o motor já extrai todos os headings para construir o `section_index`, e o dado está na mão. O que faltava era **severidade declarada e canal** (fechados na v1.120.0). Este invariante fecha a outra metade: **a operação que produz a duplicata.**

## Os dois campos que a fragmentação exigia e não tinha

O gatilho P17 dispara por **tamanho** (bytes) e a cura é **estrutural** (partir em fragmentos coesos). Medido num projeto real, depois de uma fusão de artefatos: 41 artefatos de modelagem, **3.231 kB → 6.337 kB (+96,1%)**, **33 acima do gatilho**, pior caso **7,6× o gatilho**.

**O plugin sabe quando avisar. Não tinha, em nenhum schema, o campo que declara ONDE um artefato pode ser cortado.**

```yaml
fragment_axis: string        # qual NÍVEL DE HEADING delimita fragmento neste `kind`
cohesive_unit: true          # marca o bloco que NÃO pode ser partido, ainda que
                             #   caiba na regra de tamanho
```

E a consequência compõe com a ausência da extensão: **fragmentar renumera, renumerar move âncora, e mover âncora sem noção de extensão de seção é exatamente a operação que produziu as 722 duplicatas.**

> Sem eixo declarado e sem contrato de extensão, *"fragmentar" não é uma instrução executável* — **é um convite a cada agente inventar o corte, e a inventá-lo diferente.**

## Proveniência por seção — o `append` no nível em que o trabalho acontece

O plugin protege ADRs de gate com rigor: *"os ADRs do trunk são **imutáveis** após a pipeline"*, e a revisão é **por append, nunca por edição**. **Isso é exemplar — no nível do arquivo.**

No nível da seção, o mesmo pipeline autoriza rotineiramente: **absorver** seção de um artefato noutro, **promover** *"o bloco"* de um briefing para outro, e **reescrever heading** em `auto-fix`. **Nenhuma dessas operações tem o equivalente do append** — nenhuma declara o que preservou, nenhuma carrega proveniência por seção.

O marcador que existe em campo (`carried_from_trunk`) foi **inventado no ato** por quem precisou dele; **não está em schema nenhum**.

```yaml
carried_from:                # no heading absorvido, ou no frontmatter por slug
  source: string             # de onde veio
  operation: string          # em que operação
  at: string                 # em que data
```

**Por que importa para qualquer projeto:** *uma seção movida sem proveniência é indistinguível de uma seção **escrita** ali.* Depois de duas ou três operações de promoção, ninguém sabe qual parte de um artefato é original e qual foi absorvida — **e é exatamente essa distinção que decide se você pode reescrever o texto ou se ele é substrato preservado de outra decisão.**

## A âncora validada na ESCRITA, não no rebuild

Todo agente que emite `anchor_refs[].section` **resolve o slug contra os headings reais do alvo antes de gravar**. O custo é um `Read` do alvo, que o agente **quase sempre já fez**.

Medido: de 108 quebras num projeto, **35 eram `#slug` derivado de um label em NEGRITO**, não de heading. O agente estava lendo o alvo e identificando "a seção que fala de X" — e visualmente, `**X …**` seguido de tabela **é** uma seção; é assim que um humano lê. Ele aplicou a regra de slugificação a esse texto e produziu um fragmento **sintaticamente perfeito e semanticamente impossível**: negrito não gera âncora em markdown. **A âncora nasceu quebrada.**

E o defeito tem duas metades, sendo a segunda a pior:

1. **Na escrita**, nada valida que o `#slug` gerado existe no alvo — o contrato aceita qualquer string como `section`.
2. **Na leitura**, o resolvedor acerta, mas **no rebuild seguinte**, potencialmente muitos commits depois de quem escreveu ter saído do contexto. *O erro é detectado longe de quem o cometeu, que é a distância mais cara para um defeito percorrer.*

**E a reincidência é a prova de que não se resolve com atenção:** o autor que escreveu este achado **caiu nele duas vezes no mesmo arquivo**, escrevendo `#d7-o3` para uma seção chamada "D7-O3 — …". *Qualquer coisa que dependa de o autor lembrar já falhou o teste.*

**Corolário:** se um label em negrito é citado como seção, **ele deveria ser um heading**. A citação repetida é a evidência de que aquele bloco é uma **unidade endereçável**, e promovê-lo cura o conjunto de uma vez e melhora a navegabilidade do alvo.

## Referências

- `_core/ANCHOR_RESOLUTION_PROTOCOL.md` — o endereço; este invariante é a extensão.
- `_core/COHESIVE_FRAGMENTATION_PROTOCOL.md` — a gramática do conjunto coeso, que este invariante torna executável.
- `_core/REOPENING_VOCABULARY_PROTOCOL.md` §6 — `sibling_of` entre a seção promovida e a cópia preservada.
