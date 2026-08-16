---
id: detector-comparison-invariant
type: core-protocol
version: "1.110.0"
---

# Um detector compara duas coisas ESTRUTURADAS

> **Uma frase:** *prosa contra número, string contra caminho, atraso contra densidade — as três produzem o mesmo resultado: um detector que acusa demais e é desligado pelo operador, ou que aceita de menos e passa.*

## A prova, e ela está dentro do mesmo trem de releases

O plugin demonstrou **os dois lados desta regra em versões vizinhas**, e a diferença entre os resultados não é sofisticação:

| Detector | O que ele compara | Falso positivo medido |
|---|---|---|
| ~~`root_agents_md_stale` **depois** da correção~~ | ~~**diretório** contra diretório~~ | ~~**0%** (2 ocorrências, ambas reais)~~ — **RETIFICADO, ver errata** |
| `root_agents_md_stale` **antes** | string do slug contra path | **74%** |
| `theme_count_mismatch` como nasceu | **prosa** contra inventário | **87%** |

`root_agents_md_stale` caiu de 74% **trocando string por estrutura**. `theme_count_mismatch` nasceu com 87% **fazendo o contrário** — na mesma família de trabalho, com a mesma pessoa, dias depois.

### Errata (v1.110.0) — o "0%" era falso, e o modo como ele ficou falso é o assunto deste arquivo

**A linha riscada acima afirmava 0%. A medição a refuta: o falso positivo residual era de uma ocorrência POR PROJETO, universal e permanente.**

Depois da correção da v1.95.0, o guard aceitava `len(partes) >= 2` — isto é, aceitava `core/{arquivo}.md`, de dois segmentos, e tomava **o nome do arquivo como nome de tema**. O detector passava então a cobrar do mapa raiz uma linha `core/README.md/`: **um diretório que não existe e que nenhum curator jamais escreveria**. E `render_init.py:379` semeia `core/README.md` em **todo `/init`** — a convenção da pasta, que a doutrina exige que exista. `build_core_index` enumera todo `core/**/*.md` sem olhar header. O falso positivo não era possível: era **garantido, desde o primeiro rebuild, em 100% dos projetos**.

**Por que o número saiu 0%, e por que essa é a lição:** a fixture do grupo `(ap)` montava a lista de temas com `os.listdir` filtrando por `isdir`. Ela enumerava **diretórios**, então o caso de dois segmentos **nunca chegou ao laço**. A fixture não reproduzia o projeto que o plugin escreve — reproduzia uma versão dele **sem a convenção que o próprio plugin semeia**.

Isso não é uma segunda causa: é o `SCHEMA_FIXTURE_INVARIANT` operando um nível acima. Lá, o fixture derivado do código testa o código contra si mesmo; aqui, **o fixture derivado da suposição do detector mede o detector contra a própria suposição** — e devolve zero, com convicção.

**Três consequências que este arquivo passa a afirmar:**

1. **"0% de falso positivo" é uma afirmação sobre a fixture, não sobre o mundo**, até que a fixture seja confrontada com o artefato que o produto realmente escreve. Um número de falso positivo sem a proveniência do corpus é prosa com aparência de medida.
2. **Comparar objeto em vez de nome (regra 2) não basta se a comparação aceita o objeto errado.** Aqui os dois lados já eram caminhos — e um deles não era um diretório. *Estruturado não quer dizer certo: quer dizer conferível.*
3. **O detector que existe para acusar promessa não cumprida quebrou a própria promessa duas vezes seguidas**, em versões vizinhas, e a segunda quebra tinha por alvo justamente o arquivo que o plugin escreve sozinho. Nenhuma das duas foi apanhada por leitura — as duas foram apanhadas por medição contra o disco.

**Corrigido na v1.110.0** (`hooks/brain_rebuild.py`, guard `>= 3`), com a fixture do grupo `(ap)` passando a semear `core/README.md` e o mutante `>= 3 → >= 2` morto pelo grupo. O número honesto **depois** desta correção não é declarado aqui: será declarado quando houver varredura de corpus que o sustente.

## Por que a prosa é irrecuperável aqui (e não é questão de refinar o regex)

As duas frases que produziram 14 dos 16 falsos positivos medidos:

> *"a evolução já é expand-then-contract em **quatro artefatos**"* — os quatro **contratos de schema**.

> *"a identidade sobrevive intacta a **um arquivo** de fonte que não carrega"* — um arquivo de **fonte tipográfica**.

E a frase que o detector **deveria** pegar:

> *"O tema reúne **cinco artefatos**."*

**As três são gramaticalmente idênticas.** Numeral + substantivo, no mesmo campo semântico. Num substrato onde *"artefato"* e *"arquivo"* são palavras ordinárias do domínio, não existe refinamento de padrão que as separe — o detector falso-positiva **por construção**, e nenhuma quantidade de engenharia de regex muda isso.

**E o custo não é só ruído.** Com 87% de falso, as duas ocorrências possivelmente **reais** ficam indetectáveis dentro do que o próprio detector produz. Um detector que sempre acusa não é um detector fraco: ele é um detector que **esconde os próprios acertos**.

## A regra, em três formas operacionais

1. **Os dois lados da comparação são campos.** Se um dos lados é prosa, o detector não emite `finding` — no máximo `candidate`, e só quando houver consumidor para candidatos. **Sem campo, silêncio total:** um número que não está num campo não é uma afirmação de inventário, é uma frase.

2. **Compare o objeto, não o nome dele.** Diretório em vez do slug; caminho resolvido em vez da string; conjunto coeso em vez do prefixo textual. O nome é uma projeção do objeto e envelhece sozinho.

3. **Não agregue duas grandezas num escalar.** *Quão urgente* e *quão grande* são perguntas diferentes; somá-las apaga as duas. O caso medido: a severidade por tema saía de um `MAX` sobre as arestas do tema, e `MAX` sobre N amostras **cresce com N** — como N é o número de âncoras, o rollup **media ancoragem e reportava atraso**, invertendo o incentivo contra quem ancora melhor.

## O teste que decide, antes de escrever o detector

> **Existe um insumo em que os dois lados são igualmente estruturados?**

- **Sim** → construa sobre ele, e aceite ficar em silêncio quando o campo não existe. Silêncio honesto vale mais que cobertura ruidosa.
- **Não** → o detector não deve existir ainda. O trabalho que falta é **criar o campo**, não afinar o padrão.

## Fronteira — o que este invariante NÃO proíbe

- **Não proíbe ler prosa.** Proíbe **decidir** por prosa. Extrair, resumir, indexar texto é legítimo; emitir um veredito comparando texto com estrutura não é.
- **Não proíbe heurística com consumidor de candidatos.** Uma passada textual que produz *"candidato a X, confirme"* é útil quando existe alguém para confirmar — e foi exatamente essa a lição de que reconciliação por vocabulário mediu **33% de falso na direção otimista**, e que *"a única evidência que não tem esse defeito é a nominal"*.
- **Não exige campo novo para todo detector.** Exige que, quando o campo não existe, o detector **não invente um substituto textual**.

## Referências

- `_core/SCHEMA_FIXTURE_INVARIANT.md` — a causa de fundo irmã: o fixture deriva do schema, não do código.
- `_core/EMPTY_EXTRACTION_INVARIANT.md` — extração cujo vazio é válido precisa de total declarado.
- `_core/ANCHOR_RESOLUTION_PROTOCOL.md` — a resolução de âncora, que é o exemplo canônico de comparar objeto em vez de nome.
