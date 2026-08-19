---
name: product-vision-narrative
description: Metodologia completa para transformar um briefing bruto de software (texto livre, transcrição de áudio, anotações soltas) em um documento de visão de produto ponta a ponta — narrativo, assertivo, autocontido e profundo, escrito para um desenvolvedor técnico sem repertório de domínio. Use ao escrever, expandir ou revisar documentos desse tipo, para qualquer domínio de software (sistemas, SaaS, ferramentas internas, apps, pipelines, produtos agênticos).
non_user_invocable: true
protocol_skill_role: internal_canonical_reference
---

# Narrativa de Visão de Produto — A Metodologia

## O que esta skill produz

Um **documento de visão de produto ponta a ponta**: a descrição completa e definitiva de um software, escrita como se o produto já existisse e o autor o conhecesse intimamente. Não é uma lista de features, não é um PRD burocrático, não é uma proposta com alternativas — é a narrativa de um sistema inteiro, do porquê ao como, do caminho feliz à falha, da anatomia interna à tela que o usuário toca, com toda decisão de produto já tomada e narrada como fato.

A barra de qualidade tem um nome: **o teste do desenvolvedor**. O leitor-alvo é um desenvolvedor tecnicamente competente que não sabe nada do domínio nem de produto. Ao terminar de ler, ele consegue planejar a construção inteira sem fazer nenhuma pergunta *de produto*. Perguntas de stack são dele; perguntas de produto que sobraram são falhas do documento. Esse teste governa tudo nesta skill: cada heurística existe para que o documento passe nele.

O trabalho tem cinco fases: **minerar → nomear → esqueletar → escrever → verificar**. As fases são sequenciais e a tentação de pular direto para a escrita é o erro número um — um documento escrito sem a fase de nomeação vira uma colcha sem costura.

---

## Fase 0 — Minerar o briefing

Briefings brutos chegam como transcrições de áudio, parágrafos corridos, ideias empilhadas. A mineração extrai três camadas, e as três são obrigatórias.

**A camada explícita.** Liste cada pedido literal: cada funcionalidade citada, cada palavra-chave usada, cada restrição declarada. Regra dura: **tudo que o autor citou aparece no documento final, elevado** — se ele disse "sistema holônico", o documento define e realiza o conceito; se disse "piloto automático", o documento constrói a autonomia com engenharia real. Ignorar um item citado é a traição que o autor percebe primeiro. E "elevado" significa: a versão madura da ideia, não o eco dela — o autor disse a palavra; o documento entrega a arquitetura que a palavra merece.

**A camada implícita — as entrelinhas.** Todo desejo declarado arrasta consequências não ditas, e mapeá-las é onde o documento supera o briefing. O método: para cada desejo, pergunte "o que precisa existir para isso ser verdade?" e "o que isso torna necessário quando der errado?". Exemplos do padrão: "quase nenhuma intervenção humana" implica níveis de notificação, matriz de autoridade (o que roda sozinho / o que propõe / o que escala), e protocolos de emergência acessíveis de longe. "Só para mim" implica decidir forma física, implica que não há equipe de operação — logo o sistema se auto-repara e se auto-explica. "Dados de várias fontes" implica estados de saúde por fonte, divergência entre fontes e comportamento sob fonte morta. "Melhorar com o tempo" implica uma esteira de validação e promoção, porque melhoria sem portões é regressão com boas intenções.

**A camada de restrições reais.** Quem é o usuário de verdade, com que recursos, em que contexto. Desta camada sai a **tese de valor honesta**: se o briefing sonha uma vantagem que os recursos descritos não sustentam (o exemplo canônico: velocidade de execução institucional numa infraestrutura doméstica), não escreva a fantasia — redesenhe a tese para a vantagem que o contexto realmente permite (disciplina, amplitude, custo, memória — o que for) e narre essa com convicção. A honestidade da tese é o que separa um documento construível de um panfleto.

Ao fim da mineração, produza a **pauta de decisões em aberto**, separada em duas pilhas. Decisões **do dono** — dinheiro, risco, escopo de mercado, plataforma, grau de autonomia: no máximo duas a quatro, formuladas como perguntas objetivas com duas a três opções e uma recomendação; elas são resolvidas com o dono antes da escrita (ou, se o fluxo não permitir diálogo, decididas pela opção mais defensável e **destacadas no relatório de entrega**, nunca deixadas em aberto no documento). Decisões **do escritor** — todas as outras: decida todas, sozinho, sem cerimônia. O documento final não contém nenhuma decisão em aberto, de nenhuma pilha.

---

## Fase 1 — Nomear: a linguagem ubíqua

Antes de qualquer prosa, projete o vocabulário do produto. Esta fase produz o **inventário de coerência** — o esqueleto invisível que faz um documento de quinze mil palavras se costurar sozinho.

**Nomes próprios para os objetos centrais.** Todo conceito que viaja entre módulos merece um substantivo forte e memorável no idioma do documento: a *intenção*, o *passaporte*, o *veredito*, o *dossiê*, o *governador*. Heurísticas de nomeação: prefira metáforas de uma mesma família semântica por produto (um organismo: hólons, sentinela, batimento, medula; uma fábrica: esteira, portões, linha; um tribunal: veredito, dossiê, audiência) — a família dá textura e ajuda a memória; prefira palavras do idioma do texto a anglicismos, exceto onde o termo em inglês é o termo técnico consagrado; nunca use dois nomes para a mesma coisa nem o mesmo nome para duas coisas.

**Personagens para as automações.** Se o produto tem agentes, dê a cada um um nome de ofício (o Sentinela, o Cartógrafo, o Cronista, o Zelador, o Perito) e um mandato de uma frase. Personagens transformam uma lista de daemons em uma sociedade que o leitor visualiza — e o mandato estreito de cada um vira, naturalmente, a matriz de autoridade.

**Enums nomeados para todo conjunto fechado.** Estados de saúde, modos operacionais, vereditos, níveis de urgência, estágios de ciclo de vida: cada conjunto ganha valores em maiúsculas (`NORMAL / DEGRADADO / SUSPEITO / INOPERANTE`), definidos uma única vez em tabela com a semântica de cada valor, e reutilizados idênticos em todo o documento. Um conjunto de estados sem tabela de semântica é decoração; a coluna que importa é "o que muda quando este valor vigora".

**Máquinas de estados para os ciclos de vida.** O objeto central do produto (a ordem, o pedido, o documento, o caso) tem nascimento, vida e morte — desenhe a máquina antes de escrever, incluindo o estado que sistemas ingênuos esquecem: o **desconhecido**, quando o sistema agiu e não sabe o resultado. O tratamento do desconhecido como emergência com protocolo fixo é um dos marcadores mais fortes de sofisticação.

**O aforismo.** Uma frase curta que destila a filosofia e governa os trade-offs ("decidir pouco, medir tudo, errar pequeno, parar cedo, aprender todas as noites"). Ele aparece cedo (seção de identidade), ecoa no meio quando um trade-off o invoca, e fecha o documento. É o leitmotiv; sem ele, o documento tem seções mas não tem alma.

**O inventário.** Registre tudo que nomeou — termos, enums, personagens, números que serão reutilizados — e mantenha o registro vivo durante a escrita. Cada reaparição consulta o inventário; nada é renomeado no caminho.

### O inventário deixa de ser invisível: a linguagem ubíqua é uma SEÇÃO (v1.127.0+)

Até aqui o inventário era *"o esqueleto invisível"* — coerência interna do autor, consumida durante a escrita e nunca publicada. **O que faltava era publicar.** O vocabulário é o que o leitor consulta primeiro e o que o briefing herda; deixá-lo implícito obriga cada leitor a reconstruí-lo, e cada um reconstrói diferente.

O documento passa a carregar uma **seção de primeira classe de modelo institucional e linguagem ubíqua**, com cinco peças:

**1. A árvore de contenção.** Um bloco `text` com a hierarquia estrutural do produto — o que contém o quê, do tenant até a folha:

```text
Workspace
└── Grupo Econômico
    └── Entidade Legal
        ├── Unidades de Negócio
        ├── Conexões de Provedor
        │   └── Contas de Provedor
        │       └── Posições de Ativo
        └── Plano de Contas
```

Ela não é decoração: é o que permite ler *"toda Posição de Ativo pertence a exatamente uma Conta de Provedor"* como **fato estrutural** em vez de frase.

**2. Uma subseção por termo, com a fronteira.** Cada conceito central ganha parágrafo próprio que diz o que ele **é** — e, obrigatoriamente, **o que ele não é**.

> **A definição negativa é o mecanismo, e a razão é aritmética.** Uma definição positiva sozinha **não desambigua**: *"cliente é quem contrata"* e *"cliente é quem usa"* são as duas positivas e as duas verdadeiras. O que separa é a negativa — *"**Unidade de Negócio** analisa; **não possui livros**, não duplica o Plano de Contas e não é pai obrigatório de Conexão de Provedor."*

**3. A palavra nua reservada.** Quando uma palavra comum carrega mais de um referente no produto, o documento **proíbe o uso dela sozinha** e nomeia as formas que a substituem:

> A palavra `Conta` **nunca aparece isolada** em contrato de domínio: o tipo é sempre `Conta de Provedor`, `Posição de Ativo`, `Saldo em Moeda` ou `Conta Contábil`.

Isto não é preciosismo de nomenclatura — é o mecanismo. **A palavra nua é o que um leitor resolve sozinho; a forma qualificada é o que ele não consegue resolver errado.** E o custo é assimétrico quando o produto é agêntico: um humano desambigua por contexto e nem percebe que o fez; um agente resolve o homônimo **uma vez por chamada**, sem registro, e duas chamadas podem resolver diferente.

**4. O contrato de chaves, por entidade.** Não *"o objeto central em bloco de código"* — **um bloco por entidade que viaja**, com os campos em `snake_case`, agrupados por preocupação, seguidos da prosa que explica as chaves que decidem:

```text
registro_de_origem

id
entidade_legal_id

provedor
provedor_objeto_tipo
provedor_objeto_id

payload
recebido_em
hash_do_payload
canal_de_entrada
politica_de_retencao_id
```

O contrato é o que transforma um substantivo em **coisa construível**: um termo com definição e sem chaves é um nome; um termo com chaves é algo que o desenvolvedor consegue erguer. E ele resolve de graça uma ambiguidade que prosa nenhuma resolve — `quantidade_nativa` e `valor_convertido` são campos distintos, e nomeá-los separadamente impede a confusão que nenhuma frase evitaria.

**5. Os invariantes, numerados.** A seção fecha com as leis que a estrutura obedece — *"as seguintes leis são física do produto"* —, cada uma em uma frase que decide:

> 1. **Uma Entidade Legal, um conjunto de livros.** Todo lançamento pertence a exatamente uma.
> 2. **Workspace administra; Entidade Legal contabiliza.** Tenancy nunca se confunde com propriedade econômica.
> 3. **`Conta` é sempre qualificada.** As quatro formas não são intercambiáveis.

**E o inventário vira registro consultável.** Ao fechar o documento, o `product-vision-writer` materializa `core/ontology/` — termo, tipo, definição, `is_not[]`, aliases, árvore, chaves. O documento é para o leitor; o registro é para **o resto da pipeline**, que precisa consultá-lo por query e não por leitura. Ver `_core/ONTOLOGY_PROTOCOL.md`.

---

## Fase 2 — Esqueletar: a varredura de cobertura

Monte o sumário percorrendo as vinte dimensões abaixo. Para cada uma: se aplica ao produto, vira uma ou mais seções com nomes no vocabulário do produto; se não se aplica, descarte em silêncio (o documento jamais diz "não se aplica"); se o domínio tem dimensões próprias que a lista não prevê, acrescente-as. A ordem é narrativa e funciona na maioria dos casos — do porquê ao como, do normal à falha, fechando em princípios — mas cede quando o domínio pedir outra dramaturgia.

| # | Dimensão | A pergunta que a seção responde |
|---|---|---|
| 1 | Identidade e tese | O que é, para quem, qual a vantagem honesta, qual a filosofia? |
| 2 | Forma física e vida cotidiana | Onde roda, como se toca, como é um ciclo completo de uso? |
| 3 | Anatomia | Quais módulos, com que mandatos, ligados por quais leis invioláveis? |
| 4 | Plano de dados | O que entra, de onde, validado como, com que estados de saúde? |
| 5 | Núcleo de domínio | Onde vive a inteligência específica deste produto? |
| 6 | Cadeia de decisão | Como estímulo bruto vira ação comprometida, por quais objetos tipados? |
| 7 | O portão | O que valida, limita e autoriza antes de qualquer efeito colateral? |
| 8 | Execução e efeitos | Como o sistema age no mundo, com que ciclo de vida e que protocolo para o desconhecido? |
| 9 | Estado, verdade e conciliação | Qual é a fonte de verdade e o que acontece quando as visões divergem? |
| 10 | Dinheiro e custos | O que custa operar, o que se cobra, qual a economia unitária? |
| 11 | Risco, limites e contenção | O que operar pode destruir, e quais freios em camadas existem? |
| 12 | Conduta e conformidade | Que regras do mundo externo viram restrições duras? |
| 13 | Automação e agentes | O que roda sozinho, com que autoridade, escalando como? |
| 14 | Loop de melhoria | Como o produto fica melhor com o uso, por qual esteira com portões? |
| 15 | Memória e auditoria | O que é lembrado, com que linhagem, reproduzível como? |
| 16 | A interface | O que o usuário vê, tela por tela, e o que cada clique faz? |
| 17 | Configuração e mudança | Quem muda o quê, com que trilha e que salvaguardas? |
| 18 | Falhas e recuperação | O que quebra, com que resposta automática, e como se renasce? |
| 19 | Segurança e acesso | Quem entra, com que permissões, protegido como? |
| 20 | Fechamento | Quais princípios ficam quando os detalhes esmaecem? |

Duas heurísticas de esqueleto. **Profundidade segue risco:** as seções mais longas são aquelas onde mora o risco do produto — num sistema financeiro, o portão e a conciliação; num SaaS multiusuário, permissões e isolamento; num produto agêntico, autoridade e contenção. **Toda seção tem uma tese:** antes de escrever, formule em uma frase o que a seção afirma ("o gateway é a coisa mais chata e previsível do organismo — por desenho"); a frase-tese abre a seção e o resto a desenvolve. Seção sem tese vira inventário.

---

## Fase 3 — Escrever: as leis e o artesanato

### As oito leis (invioláveis)

1. **Presente do indicativo, voz assertiva.** O sistema é, faz, mantém. Zero condicional de recomendação.
2. **Zero meta-discurso.** Não conversar com o leitor, não anunciar estrutura, não justificar o documento. Narrar o produto.
3. **Decisão narrada, nunca oferecida.** Nenhuma alternativa em aberto, nenhum prós-e-contras diante do leitor, nenhum "depende". Racional de desenho entra na narrativa como convicção ("é desenho, não acidente"), não como comparação.
4. **Parágrafos dominam.** Bullets e tabelas só para enumerações genuinamente fechadas com semântica por linha. A prosa carrega o fluxo, o porquê e as entrelinhas — que é exatamente o que bullets destroem.
5. **Conceito, não tecnologia.** Nenhum nome de stack, framework ou fornecedor, salvo exigência do briefing. Capacidades e comportamentos, sempre.
6. **Termo de domínio explicado em linha, na primeira ocorrência**, dentro do ritmo da frase — nunca em glossário separado, nunca presumido.
7. **Números concretos, inventados com coerência.** Latências, quantias, percentuais e contagens dão vida — desde que plausíveis para o domínio e idênticos em toda reaparição (o inventário da Fase 1 os guarda).
8. **Espaço negativo.** Declarar o que o sistema **nunca** faz, como regra dura nomeada e com motivo. As proibições dão caráter; um produto sem "nuncas" é um produto sem espinha.

### O artesanato do parágrafo

Frase-tese primeiro; desenvolvimento depois; a frase final de um parágrafo importante pode cravar uma máxima ("na dúvida entre assumir que executou ou que não executou, o sistema não assume nada — ele pergunta até saber"). Varie o ritmo: uma frase longa que acumula cláusulas com ponto-e-vírgula pede uma curta em seguida. Use travessões para respiração explicativa e dois-pontos para desdobrar. Listas dentro da prosa (três ou quatro itens correndo na frase, separados por ponto-e-vírgula) quase sempre vencem bullets. E cada parágrafo deve sobreviver ao corte-teste: se removê-lo não mudaria o que o leitor construiria, remova-o.

### Fluxos e pipelines — a especialidade da casa

Este tipo de documento vive de narrar **fluxo**: o que nasce onde, viaja por quais estágios, transformado em quê, consumido por quem. As regras: todo fluxo é narrado de montante a jusante, com o objeto tipado que atravessa cada fronteira nomeado explicitamente ("sinal é hipótese; intenção é vontade; ordem é compromisso" — três coisas, três donos, três contratos); os contratos entre módulos são declarados como leis numeradas e invioláveis, e o leitor é avisado de que são física, não sugestão; existe **um** diagrama-mestre em arte ASCII mostrando o fluxo inteiro de ponta a ponta — e apenas um, porque o segundo diagrama é a confissão de que a prosa falhou; e as velocidades do sistema são explícitas quando houver mais de uma (o caminho quente determinístico, o morno supervisório, o frio analítico — cada um com o que pode e o que jamais faz).

### As vinhetas obrigatórias

Abstração sem encarnação não passa no teste do desenvolvedor. O documento contém, no mínimo: **o objeto central em bloco de código**, com campos e valores concretos e comentários curtos; **uma linha do tempo com carimbos reais** na granularidade do produto (milissegundos para um sistema reativo, minutos para um workflow, dias para um pipeline), mostrando uma decisão completa atravessando o sistema; e **um ciclo na vida** — a narração corrida de um dia, uma semana ou uma jornada inteira de uso, do despertar ao repouso, com o usuário aparecendo nos momentos exatos em que o produto o toca. As vinhetas usam os nomes e números do inventário — elas são a prova de que o vocabulário funciona.

### A interface, tela por tela

A seção de interface não descreve "um dashboard": percorre cada tela nomeada, e para cada uma diz o que o usuário vê (na ordem em que o olho encontra), o que acontece quando toca cada comando, quais ações são protegidas e por qual liturgia (segurar, reler a consequência por extenso, confirmar — e virar evento auditado). Notificações formam uma hierarquia nomeada de urgências, com exemplos concretos por nível e a disciplina declarada de que o crítico nunca se dilui no informativo. A pergunta-guia da seção: *que três perguntas o usuário faz ao abrir isto, e em quantos segundos cada tela as responde?*

### Falha em primeira classe

Em cada seção, depois do caminho feliz, o caminho quebrado: o que este módulo faz quando seu vizinho de montante adoece? A skill exige quatro peças de falha no documento: a **tabela de estados de saúde** com efeitos a jusante; o **protocolo do desconhecido**; o **catálogo de falhas** (tabela falha → resposta automática) cobrindo no mínimo: fonte de dados morta, dependência externa fora do ar, ação com resultado desconhecido, divergência de conciliação, processo morto, máquina reiniciada; e a **partida fria disciplinada** — como o sistema renasce sem sair atropelando (reidratar, conferir o mundo externo, provar saúde, só então operar). Um vigia externo mínimo e independente — o freio com cérebro próprio — completa o quadro quando o produto age sobre o mundo real.

---

## Fase 4 — Verificar

A verificação é mecânica primeiro, editorial depois.

**Varredura mecânica** (busca literal no texto, todas devem retornar zero):
- Meta-discurso e recomendação: `recomendo`, `sugiro`, `poderia`, `seria interessante`, `uma opção`, `o ideal seria`, `depende de`, `você pode escolher`, `como vimos`, `nesta seção`.
- Stack e fornecedores: nomes de linguagens, frameworks, bancos, filas, nuvens, produtos (salvo exigência do briefing).
- Restos de montagem: marcadores de continuação, placeholders, TODOs.
- Atenção aos falsos positivos: `continua` dentro de "continuamente" não é marcador; confirme cada achado antes de corrigir.

**Auditoria de costura:** cada enum, nome próprio e número do inventário — confira que toda ocorrência é idêntica à definição, e que os fios atravessam seções (os estados definidos no plano de dados reaparecem no portão e no catálogo de falhas; o teto definido no loop de melhoria é o mesmo do botão na interface; o objeto exemplificado na cadeia de decisão é o mesmo julgado no portão). Um documento bem costurado se referencia sem dizer que se referencia.

**Auditoria de briefing:** a lista da camada explícita da Fase 0, item a item — tudo presente, tudo elevado.

**Auditoria de ontologia (v1.127.0+):** quatro conferências mecânicas sobre a seção de linguagem ubíqua, cada uma com o total ao lado do achado (`_core/EMPTY_EXTRACTION_INVARIANT.md` — zero sozinho é uma pergunta sem resposta):

1. **Todo termo da árvore tem subseção própria**, e toda subseção tem `is_not` — a fronteira declarada. `is_not` vazio é resposta válida (há termos sem vizinho confundível); `is_not` **ausente** é omissão.
2. **Toda palavra declarada reservada tem forma qualificada**, e nenhuma ocorrência dela aparece **nua** no documento. Varredura por **palavra inteira**, com o escopo recortado antes — nomes de campo em `snake_case` e blocos de código saem da varredura, ou ela acusa a si mesma.
3. **Toda entidade que viaja entre módulos tem contrato de chaves.** Um substantivo central sem bloco de campos é um nome sem coisa.
4. **Os invariantes numerados não se contradizem** entre si nem com as subseções de termo — e cada um é uma frase que **decide**, não uma aspiração.

E, ao fechar, **materializar `core/ontology/`** com o que foi nomeado. O documento é para o leitor; o registro é para o resto da pipeline, que precisa consultá-lo **por query e não por leitura** — prosa não responde a query.

**O teste do desenvolvedor, por fim:** releia o documento inteiro encarnando o leitor. Cada módulo saiu com responsabilidade, entradas, saídas e comportamento sob falha? Alguma pergunta de produto sobreviveu? Se sim, a resposta entra no texto — não no relatório de entrega.

---

## Anti-padrões (o que este documento nunca é)

- **O documento-bullet:** esqueleto de tópicos sem prosa — informa sem explicar, e as entrelinhas (o porquê, o fluxo, a consequência) morrem.
- **A lista de features:** funcionalidades empilhadas sem anatomia, sem fluxo, sem falha — um cardápio, não uma visão.
- **A meta-conversa:** o texto que discute como descrever em vez de descrever ("a forma mais madura de narrar isso é...").
- **O leque aberto:** alternativas oferecidas ao leitor ("pode ser web ou desktop") — covardia de decisão travestida de flexibilidade.
- **O jargão presumido:** termos de domínio sem explicação em linha — expulsa exatamente o leitor para quem o documento existe.
- **O conto de fadas:** só caminho feliz — nenhum estado degradado, nenhum desconhecido, nenhuma partida fria. Metade de um produto.
- **A tabela-muleta:** tabelas carregando o que devia ser prosa, prosa parafraseando tabelas.
- **O comprimento sem densidade:** parágrafos que repetem, resumem o já dito ou enfeitam — comprimento é consequência de cobertura densa, nunca meta.
- **A fantasia de vantagem:** prometer o que as restrições reais negam, em vez de redesenhar a tese para a vantagem honesta.
- **O eco do briefing:** repetir as palavras do autor sem elevá-las — o documento deve devolver a ideia maior do que a recebeu.

---

## Entrega

O artefato é um único arquivo markdown: título forte, um parágrafo de abertura dizendo o que o documento é e para quem foi escrito, seções numeradas no vocabulário do produto, idioma do briefing. Junto dele (fora do documento), o relatório de entrega: as decisões de dono tomadas em nome dele (se o fluxo não permitiu perguntar), os destaques do que foi acrescentado além do briefing e por quê, e os pontos que merecem a atenção do dono na primeira leitura.
