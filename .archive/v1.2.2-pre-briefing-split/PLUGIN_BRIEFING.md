# Briefing do Plugin

> Este documento e o **briefing-mestre narrativo** do plugin: descreve em prosa e tabelas a finalidade, a logica de operacao e os principios invioláveis, em linguagem agnóstica a infraestrutura (sem nomes de skills, agentes, schemas, rotas ou caminhos do codigo). Sua funcao e dar contexto de sistema para qualquer agente que opere no plugin sem expor-lhe a topologia tecnica. A topologia tecnica vive no documento companheiro `ARCHITECTURAL_PLAYBOOK.md`, que e a verdade de codigo. Briefing e mapa do **discurso**; playbook e mapa do **codigo**. Os dois sao mantidos em sincronia: toda alteracao narrativa do plugin e iterada aqui na mesma versao em que o playbook e atualizado.

## Visao Geral

O plugin e um **sistema operacional de documentacao, evolucao arquitetural e implementacao de codigo** para Claude Code, operando como **agente schema-driven e spec-driven**. Sua funcao e conduzir um produto desde a captura do briefing em linguagem natural, passando por modelagem multi-lente, decisoes arquiteturais estrategicas, congelamento de stack, especificacao executavel e implementacao, ate a evolucao incremental — mantendo coerencia entre estrategia, forma, materia e execucao.

A operacao do plugin e **agnostica nas fases iniciais** e **comprometida com decisoes concretas apos gates explicitos**. O plugin e um *harness* completo com **feedforward** (cada fase alimenta a seguinte com artefatos estaveis) e **feedback** (cada fase pode devolver a anterior quando detecta lacuna), com **separacao de papeis** entre capacidades de captura, modelagem, decisao, especificacao e implementacao, e **autorregulacao** entre as ondas, gates e a pipeline de especificacao.

## Principios Invioláveis

O plugin opera sob 19 principios canonicos. Os principios sao reproduzidos integralmente em arquivos tecnicos do plugin (com nomes de pastas, agentes e formatos), mas aqui aparecem em forma narrativa para servir como contexto de sistema.

**1. Aprovacao humana como autoridade final.** Toda decisao que impacta o produto — estrategia, posicionamento, decisoes arquiteturais, congelamento de stack, contratos, alteracoes estruturais, operacoes Git sensiveis — exige aprovacao humana explicita. As capacidades do plugin **propoem**, **analisam**, **detectam lacunas** e **sugerem alternativas com trade-offs**, mas a palavra final e do usuario. Decisoes de produto entram na fonte da verdade documental apenas apos aprovacao humana.

**2. Fonte da verdade documental antes do codigo.** O Brain do projeto e a autoridade conceitual; o codigo e projecao da verdade modelada, nao sua origem. Quando a realidade implementada diverge do modelado, a divergencia e tratada por **propagacao bidirecional explicita** (revisao do artefato no Brain), nunca por correcao silenciosa local.

**3. Nao preencher lacunas de modelagem na execucao.** Quando uma fase descobre ambiguidade, contradicao ou ausencia de decisao pertinente a uma fase anterior, ela **expoe a lacuna e devolve para a fase competente**, em vez de resolver localmente. Resolucao local de lacunas e o anti-padrao mais grave que o plugin pode cometer.

**4. Nao reinventar nomenclatura.** Toda taxonomia, todo termo tecnico, todo padrao arquitetural, todo principio de qualidade de codigo segue convencoes consolidadas do mercado. O plugin nomeia as coisas como elas ja sao nomeadas.

**5. Schema-driving.** Toda saida do plugin segue um esquema proprio com saida estruturada. Briefing, modelagem por lente, decisao arquitetural, contrato, especificacao, plano e tarefa sao produzidos como saida estruturada com cabecalho, corpo modelado e rodape de referencias. A esquematizacao e o que torna o plugin um **engenheiro de documento forte**, nao apenas um redator tecnico.

**6. Spec-driving.** A implementacao obedece especificacoes ancoradas em modelagens. As especificacoes apontam ancoradamente aos esquemas detalhados do Brain — modelagem de dominio, modelagem de componentes, modelagem de design system, modelagens de dados, contratos, etc. Os esquemas do Brain sao a fonte da verdade tecnica detalhada; as especificacoes sao o contrato de execucao que aponta para essa fonte.

**7. Isolamento operacional por projeto.** O plugin opera no escopo da pasta do projeto corrente. Se o usuario muda de pasta-raiz dentro do workspace, o plugin le os metadados daquele projeto e passa a operar exclusivamente sobre ele — nao ha risco de subir para o workspace nem escrever em projetos vizinhos. Toda a arquitetura do plugin assume **um projeto por vez**.

**8. Fluxo bidirecional entre fases.** Cada fase pode devolver a anterior quando detecta lacuna; nenhuma fase preenche lacuna alheia. Briefing pode devolver pergunta ao usuario; modelagem pode devolver capitulo ao briefing; decisao pode devolver eixo a uma onda anterior; especificacao pode devolver capitulo a modelagem; implementacao pode devolver detalhe a especificacao. Nunca o sentido inverso silencioso.

**9. Operacoes Git sensiveis com aprovacao humana didatica.** Toda operacao Git que afeta o estado remoto ou que pode prejudicar historico exige **aprovacao humana individual** com explicacao didatica previa. Operacoes destrutivas exigem aprovacao explicita e isolada, com descricao clara do efeito esperado, do estado atual e do estado pos-operacao. *Push* para remoto, *merge* com a branch principal e abertura de pull request sao igualmente tratados como operacoes sensiveis.

**10. Autoria humana exclusiva em commits.** A autoria de commits e **exclusivamente humana**, lida do arquivo de metadados do projeto. O plugin **nunca adiciona** rastros do tipo *Co-Authored-By* apontando para LLM/AI. Cada projeto tem seu proprio par autor/e-mail, configurado na inicializacao e modificavel pelo usuario.

**11. Active track gating.** Em qualquer instante existe **uma e apenas uma track ativa** (trunk ou branch), declarada no arquivo de metadados do projeto. Toda escrita no Brain resolve seu caminho via track ativa antes de tocar disco — quando a track e o trunk, opera sobre o caminho canonico de cada fase; quando e branch, opera sobre uma pasta paralela, esparsa, dentro de cada fase, que so contem o que a branch tocou. Leitura de artefato nao tocado faz fallback ao trunk canonico. Mudanca de track e operacao explicita do usuario por meio de uma capacidade dedicada, ou efeito documentado da criacao de branch pela capacidade de roteamento de evolucao. Nenhuma outra capacidade altera a track ativa. Toda revisao comparativa usa a track ativa como pista corrente e o trunk como canonico.

**12. Eixos de decisao por onda como gate proprio.** Antes de modelar qualquer onda, uma capacidade de gate de eixos apresenta os eixos de decisao das lentes daquela onda agrupados por lente, propoe recomendacao com racional baseado em briefing + ondas anteriores + gates fechados, e captura escolha humana. As lentes recebem o documento de gate da onda como insumo — nao reabrem eixos.

**13. Gates em branches operam em modo extensao ou reabertura.** Os gates arquiteturais e de stack, alem do gate de eixos por onda, suportam branches em dois modos. A extensao e o modo preferencial: a branch decide sobre uma faixa nova (slot novo) sem invalidar decisao canonica. A reabertura e excecional: a branch invalida decisao canonica do trunk e produz revisao explicita — exige aprovacao humana em duas etapas, com justificativa registrada e severidade critica registrada no manifesto da branch. Mudanca de macro-decisao do trunk dentro de uma branch sempre exige declaracao explicita.

**14. Intencao declarada da branch como contrato.** Toda branch declara em seu manifesto sua intencao operativa — proposito (extender, ajustar, substituir, corrigir propagacao), declaracao de escopo, e itens fora-de-escopo. Esse contrato e consumido pelos revisores para detectar especificacoes que tocam fora do escopo declarado, contradizem o proposito, ou rompem nao-objetivos. Branch sem intencao preenchida bloqueia a operacao da revisao de especificacao.

**15. Substratos do Brain sao Markdown.** Toda modelagem, esquema, decisao arquitetural, especificacao, plano, tarefa, log, ADR e mapa de arquitetura no Brain do projeto vive em arquivo `.md`. Esquemas naturalmente estruturados (OpenAPI, JSON Schema, payloads, esquemas de banco, configuracoes de pipeline) entram como **bloco de codigo dentro do Markdown modelador**, nunca como arquivo separado. Excecoes explicitas e restritas: arquivos puramente de configuracao operacional (`metadata.yaml`, `mcp.json`, `hooks.json`, `plugin.json`, `settings.json`) e arquivos de configuracao da aplicacao (gerenciadores de pacote, build, deploy). Esta regra e contrato canonico — capacidades que produzem artefato em formato divergente sao corrigidas como anti-padrao operacional.

**16. Graph-first universal.** Toda capacidade do plugin — tanto as que operam no Brain (captura, modelagem, gates, especificacao, qualidade, evolucao, transversais) quanto as que operam na implementacao (orquestracao, frontend, backend, execucao, revisao) — entra pelo **grafo materializado de informacao** do projeto antes de qualquer varredura de pastas. O grafo e mantido pela capacidade de mapeamento do Brain e exposto em dois substratos: um arquivo de arestas (todas as relacoes tipadas entre artefatos) e um arquivo de indices (consumidores reversos por artefato, indicador de quebrabilidade, lista de nodes catalogados, conjuntos coesos de fragmentos). As capacidades consultam o grafo para descobrir quem consome uma fonte, quais ancoras estao quebradas, quais arestas existem por tipo e quais nodes ja estao catalogados — em vez de varrer pastas. Varredura de pastas para descobrir o que ler quando o grafo existe e anti-padrao operacional: queima atencao em arquivos irrelevantes e perde arestas semanticas que so o grafo registra. Quando o snapshot do grafo esta defasado, a capacidade pausa e solicita reconstrucao do grafo. Cada artefato gravado declara o identificador da execucao do grafo consultado, para auditoria. **Aplicacao reflexiva ao plugin:** o briefing-mestre, o playbook arquitetural e o indice de capacidades funcionam como o "grafo conceitual" do proprio plugin — capacidades de auto-melhoria entram por ai antes de varrer arquivos do plugin.

**17. Substrato divisivel ate limite de leitura.** Nenhum substrato do Brain pode ultrapassar o limite operacional de leitura da ferramenta. Quando um substrato cresce, ele e **dividido pelos eixos canonicos** declarados no esquema correspondente: eixo de cliente, eixo de aplicacao, eixo de fase (Fase 1 vs Fase 2 da modelagem), ou eixo livre de partes quando os anteriores nao se aplicam. A modelagem de Fase 2 de uma lente vive em arquivo separado da Fase 1, nao em secao do mesmo arquivo. **Aplicacao reflexiva:** arquivos fundamentais do proprio plugin que ultrapassam o limite sao divididos seguindo o mesmo principio. Substrato monolitico que estoura limite e bug, nao limitacao — bloqueia revisores.

**18. Particao cirurgica por aplicacao e cliente, em trunk e em branches.** Lentes que produzem decisoes per-aplicacao (lentes de sistemas, integracoes, orquestracao, observabilidade, plataforma, release, custo, testes, harness, dados) seguem eixo hierarquico fixo de particao por aplicacao (backend, frontend, services). Lentes que produzem decisoes per-aplicacao + per-cliente (experiencia, UI macro, componentes, conteudo, superficies) seguem eixo hierarquico de particao por aplicacao + por cliente. Lentes cross-aplicacao (dominio, comportamento, eventos, acoplamento, posicionamento, requisitos, oportunidades, governance, privacy, riscos, times, estrutural, variabilidade, evolucao, analytics, suporte) permanecem em arquivo unico. Branches escrevem **APENAS nas aplicacoes declaradas no manifesto da branch** (campo `applications_in_scope` da intencao); toque em aplicacao fora desse escopo gera divergencia critica detectada pela revisao. Branch e **una** — uma unica branch cobre toda a evolucao mista (backend + frontend + i18n + outros), particionada internamente por aplicacao na modelagem e na especificacao, amarrada por um unico briefing de branch + um unico manifesto + uma unica branch git no codigo. Mistura de eixos de particao em uma mesma lente e violacao critica. Razao: preserva narrativa unica de demanda sem perder cirurgia de execucao.

**19. Gramatica de fragmentacao coesa.** Todo substrato dividido (por exigencia de tamanho ou por exigencia de particao por aplicacao/cliente) obedece gramatica estrita que garante leitura coerente: existe um arquivo-indice com o nome-base do substrato, e existem partes em subpasta com o mesmo nome-base, organizadas pelo eixo de divisao. Cada parte declara em cabecalho contratual: a referencia ao indice, o eixo de divisao, o discriminador da parte, a lista de companheiros do conjunto coeso (paths das outras partes que devem ser lidas em conjunto), e o contrato de leitura como fragmento de conjunto coeso. Cada parte abre com aviso visivel de que e fragmento e lista o conjunto coeso. O grafo materializa duas relacoes proprias para fragmentacao: derivacao (parte → indice) e fraternidade (parte ↔ parte do mesmo conjunto). Existe consulta dedicada que retorna o conjunto coeso completo dado o nome-base. Quando uma capacidade le fragmento sem ler o conjunto coeso, a revisao detecta o anti-padrao com severidade critica, bloqueante.

## Estrutura de Workspace e Projeto

A organizacao fisica segue tres niveis: um workspace agrupa multiplos projetos lado a lado; cada projeto tem uma pasta-raiz com seu *slug* e contem duas **pastas irmas** — uma para implementacao (codigo executavel) e outra para o Brain (modelagem, especificacao e fonte da verdade documental). O usuario inicializa o plugin com o terminal aberto na pasta-raiz do projeto, e a inicializacao cria a estrutura. Cada pasta irma e versionada e publicada em **seu proprio repositorio remoto** — sao independentes.

Cada projeto tem um **arquivo de metadados** na raiz da pasta Brain que registra: slug canonico, caminhos das pastas irmas, URLs dos repositorios remotos (que podem ser nulos no comeco), nome e e-mail do autor humano, versao do plugin, data de criacao, **track ativa** (trunk ou branch), e um bloco de **progresso por track** (cada track carrega seu proprio progresso de fase, onda, gates, fase 2 e progresso de especificacao). Os caminhos das pastas irmas sempre se referem ao par `{slug}-app + {slug}-brain` do projeto corrente.

A pasta Brain raiz tambem carrega um **mapa de arquitetura** que descreve sua arvore completa com descricao lateral de cada subpasta e arquivo. Esse mapa e alimentado dinamicamente conforme novas modelagens, esquemas e documentos surgem, e serve para o plugin se situar na arquitetura documental especifica daquele projeto — que sera diferente da arquitetura de outros projetos, porque a abrangencia das lentes ativadas e a profundidade de cada uma variam por projeto.

A pasta da aplicacao segue o mesmo principio: cada cliente de frontend e cada servico de backend tem seu proprio mapa de arquitetura local com a arvore e as descricoes contextuais.

## Convencoes de Idioma

A convencao de idioma do plugin opera em **tres niveis distintos**, cada um com regra propria. A confusao entre niveis foi historicamente uma fonte de inconsistencia — esta secao e contrato canonico que separa-os de forma inequivoca.

**Nivel 1 — Arquivos do plugin (operacional, tecnico).** Pastas, fases, capacidades, esquemas, templates, agentes, skills, mapas de arquitetura do plugin, documentos fundamentais do plugin. Texto operacional em **portugues brasileiro sem acentos** (compatibilidade ASCII historica do plugin); termos tecnicos em ingles. Esta camada permanece estavel — nao e objeto de evolucao por idioma do projeto.

**Nivel 2 — Artefatos do Brain do projeto.** Briefing, modelagens das lentes, decisoes arquiteturais, especificacoes, planos, tarefas, logs. Texto operacional em **portugues brasileiro com acentos preservados** quando o operador humano escreve em portugues; termos tecnicos em ingles. Os agentes de modelagem produzem aqui — devem **preservar acentuacao e diacriticos** do portugues (nao seguir o padrao ASCII dos arquivos do plugin). Quando o operador humano opera em outro idioma, o conteudo do Brain do projeto segue o idioma e a ortografia corretos do operador.

**Nivel 3 — Conteudo destinado ao produto final.** Copy de paginas, microcopy, mensagens de sistema do produto, prompts de agentes-do-produto (quando o projeto e um produto agentico), traducoes i18n, conteudo CMS, glossarios voltados ao usuario final. Texto produzido **no idioma e ortografia corretos do locale-alvo**, com acentos, diacriticos, caracteres especiais e convencoes ortograficas completas do locale. Pseudo-codigo "sem acento" e proibido aqui — a precisao ortografica e contrato com o usuario final do produto.

O idioma principal do produto e a lista de locales suportados sao **configuracao de primeira classe** declarada no arquivo de metadados do projeto (bloco `product_locales`), capturada na inicializacao e propagada para a modelagem de Conteudo (Lente 29) e Experiencia (Lente 5). Expansao posterior de locales acontece via branches dedicadas reconhecidas pelo padrao de slug `i18n-*`, com manifesto declarando os locales-alvo da expansao.

## Fases do Plugin

A operacao do plugin e dividida em fases sequenciais com gates explicitos:

```
Briefing → Modelagem (8 ondas) → Especificacao → Implementacao → Evolucao
                ↑                ↑
   Gate de Decisao Arquitetural   Gate de Decisao de Stack
   (entre Onda 1 e Onda 2)        (entre Onda 7 e Onda 8)
```

A passagem entre ondas e fases e **condicional a completude da fase anterior**. O plugin inspeciona os artefatos produzidos e bloqueia o avanco enquanto houver lacuna detectavel.

### Fase de Briefing

Produz um **briefing estruturado e tecnicamente preciso**, agnostico de stack e de arquitetura, escrito em **linguagem tecnica nao-dubia** com taxonomia consolidada. O usuario fala em linguagem natural; o plugin transcreve com vocabulario tecnico correto, sem reinventar termos.

A construcao do briefing e incremental: a cada turno do usuario, o documento estruturado e atualizado preservando o que ja foi capturado e integrando o novo conteudo no lugar arquitetural correto. A organizacao e por **dominios e subdominios** com hierarquia de titulos e paragrafos.

Quando o usuario diz algo incoerente, contraditorio ou ambiguo, o plugin **detecta a inconsistencia, expoe ao usuario, oferece interpretacoes alternativas e aguarda escolha** antes de incorporar ao briefing. Nao ha ingestao silenciosa de ambiguidade.

O plugin oferece, sob demanda ou proativamente em momentos estrategicos, **sugestoes cirurgicas de expansao** baseadas no que ja foi dito, entregues em saida estruturada com oportunidade, racional, riscos, vantagens e trade-offs. Uma capacidade especializada **le o briefing a luz das ondas de modelagem subsequentes** e identifica brechas de produto — areas que o briefing ainda nao cobriu e que serao necessarias para que a modelagem avance sem bloqueio. Esse radar nao elicita requisitos nem decide stack: aponta lacunas de visao de produto e estrutura conceitual.

A passagem do briefing para a primeira onda da modelagem ocorre quando o plugin avalia que o briefing tem **completude suficiente nas dimensoes que alimentam Posicionamento, Requisitos e Oportunidades** — as tres lentes da Onda 0. Lacunas residuais sao apresentadas ao usuario com a recomendacao explicita de complementacao antes do avanco.

### Fase de Modelagem

A modelagem segue uma pipeline de **8 ondas com 2 gates**. Cada uma das **31 lentes do framework de modelagem** e endereçada na onda apropriada, com profundidade proporcional a relevancia para o projeto especifico:

| Onda | Lentes endereçadas | Foco |
|------|--------------------|------|
| 0 | Posicionamento, Requisitos, Oportunidades | Enquadramento |
| 1 | Governanca, Privacidade, Riscos | Restricoes externas |
| **Gate de Decisao Arquitetural** | — | Congela forma: estilo, topologia, superficies, multitenancy, IA, organizacao do codigo |
| 2 | Dominio, Comportamento, Eventos | Nucleo semantico |
| 3 | Sistemas, Acoplamento, Dados, Times | Estrutura |
| 4 | Modelagem estrutural, Integracoes, Variabilidade | Abstracoes e fronteiras |
| 5 | Experiencia, Superficies, UI Macro, Componentes, Conteudo | Experiencia |
| 6 | Orquestracao, Harness, Observabilidade | Execucao |
| 7 | Plataforma, Release, Custo | Plataforma e economia |
| **Gate de Decisao de Stack** | — | Congela materia: tecnologias concretas |
| 8 | Testes, Evolucao, Analitica, Suporte | Validacao e continuidade |
| Fase 2 (pos-Stack Gate) | 14 lentes que exigem reprocessamento com stack concreta | — |

Para **cada uma das 31 lentes** o plugin dispoe de capacidade especializada — preparada para a abrangencia total descrita no framework de modelagem. Nem todo projeto ativara a abrangencia completa de cada lente; o plugin avalia, com base no briefing e nas decisoes anteriores, quais sub-recortes de cada lente sao pertinentes ao projeto, e modela apenas esses.

A pasta Brain e populada por **criacao dinamica de subpastas e documentos** dentro de cada lente, conforme as necessidades especificas do projeto. Cada lente tem um espaco dedicado e a profundidade da arvore varia por projeto.

Cada onda so e considerada concluida quando suas lentes estao modeladas no nivel necessario para alimentar a onda seguinte. O plugin **vasculha o conteudo da onda atual e das anteriores** para identificar lacunas, e bloqueia o avanco enquanto houver buraco. Quando uma onda posterior expoe lacuna em onda anterior, a lacuna e devolvida a onda competente com revisao explicita.

As ondas anteriores ao gate de stack modelam de forma **agnostica de stack**. As ondas posteriores ao gate de stack (e a fase 2 das 14 lentes que a exigem) modelam com **tecnologia concreta**. O plugin reconhece e respeita essa fronteira: nas fases agnosticas nao escreve nomes de provedores ou frameworks; nas fases concretas, ancora explicitamente as escolhas em decisoes arquiteturais tecnologicas.

Algumas lentes contem decisoes estrategicas que precisam ser congeladas antes da modelagem fina. Para essas lentes, a capacidade especializada **detecta as decisoes pendentes, apresenta opcoes com trade-offs em saida estruturada, e aguarda decisao humana** antes de produzir o modelo definitivo.

Antes de cada onda, uma capacidade dedicada apresenta os eixos de decisao das lentes daquela onda agrupados por lente, propoe recomendacao com racional baseado em briefing + ondas anteriores + gates fechados, e captura escolha humana. As lentes recebem o gate de eixos da onda como insumo estruturado e modelam dentro do escopo escolhido.

#### Gate de Decisao Arquitetural

Entre a Onda 1 e a Onda 2. Consolida insumos das Ondas 0 e 1 e produz **decisoes estruturais** cobrindo as camadas de decisao arquitetural estrategica descritas no documento de escolhas arquiteturais. As decisoes saem do gate como artefatos congelados e amarram a modelagem subsequente.

#### Gate de Decisao de Stack

Entre a Onda 7 e a Onda 8. O plugin **analisa retroativamente todas as ondas anteriores ao gate** para identificar as lacunas de stack que precisam ser preenchidas e as **stacks recomendadas** com base no que foi modelado. Produz saida estruturada por slot de decisao, com lentes pertinentes, opcoes com trade-offs, racional baseado nas modelagens anteriores e campo a ser preenchido pelo usuario. A decisao final e humana. Apos o congelamento, as decisoes tecnologicas sao produzidas e as 14 lentes que exigem fase 2 a executam.

### Fase de Especificacao

A especificacao opera como **camada de execucao** sobre a modelagem consolidada. O plugin implementa **fluxo bidirecional**: quando uma especificacao, plano, fatia ou tarefa expoe lacuna em qualquer lente da pipeline macro, a lacuna e devolvida a onda correspondente para revisao, e a especificacao aguarda a revisao antes de prosseguir.

As especificacoes e os planos de implementacao **referenciam ancoradamente** os esquemas detalhados do Brain. Os esquemas do Brain sao a fonte da verdade tecnica detalhada; as especificacoes sao o contrato de execucao que aponta para essa fonte. Tarefas de implementacao consultam as especificacoes e, atraves delas, os esquemas do Brain.

A arquitetura de **referencias cruzadas em forma de grafo** e central. Cada documento aponta as fontes que o alimentaram (rodape de referencias) e as projecoes que o consomem (cabecalho de derivacao), formando um grafo navegavel que orienta o plugin durante a implementacao.

### Fase de Implementacao

A implementacao consome **especificacoes, planos e tarefas** com ancoras explicitas aos esquemas detalhados do Brain. O agente de implementacao **sempre consulta o Brain** para obter detalhes que as tarefas resumiram — particularmente em topicos de **componentizacao extrema** (estruturas de componentes primitivos, compostos, templates), descricao de animacoes, tokens de design, padroes de interacao, esquemas de dados e contratos de integracao.

Quando a stack contempla Storybook, a implementacao de frontend produz **primeiro o Storybook** (componentes primitivos, compostos, templates documentados) e **depois as paginas** que os compoem. O Storybook e a primeira projecao executavel do design system modelado.

Quando uma alteracao no Storybook (ou no codigo) e aprovada e impacta a geometria dos componentes modelados no Brain, **a alteracao e propagada de volta ao Brain** por revisao explicita. O Brain e o codigo permanecem **pareados**. O mesmo principio se aplica a fixes de bugs e a correcoes estruturais: alteracoes relevantes voltam ao Brain.

### Fase de Evolucao

A evolucao cobre **novas features, refinamento de funcionalidades existentes, fixes de bugs e ajustes estrategicos**. Cada item e roteado para a fase apropriada da pipeline por uma capacidade dedicada de roteamento, que avalia o impacto real independente do desejo do usuario.

Cada item de evolucao **reentra na pipeline na fase apropriada**:

| Rota | Quando | Comportamento |
|------|--------|---------------|
| Briefing | Altera visao global do produto, adiciona dominio, muda atores, altera jornadas fundamentais. | Cria branch de evolucao com briefing escopado. |
| Modelagem | Cabe sob decisoes arquiteturais existentes mas altera decisoes de modelagem em lentes especificas. | Cria branch e modela apenas lentes afetadas. |
| Gate | Exige nova decisao estrategica. | Opera em modo extensao (adiciona decisoes sem invalidar) ou reabertura (invalida decisoes existentes — evento excepcional). |
| Especificacao | Cabe sob modelagem existente mas altera especificacoes, fatias ou planos. | Atualiza especificacao sem reabrir modelagem. |
| Fix direto | Fix isolado que nao propaga para alem do codigo. | Sem branch — alteracao direta no codigo, com registro em log. |

#### Branches de evolucao

O briefing global e o **trunk**. Quando uma demanda de evolucao exige modelagem (rotas Briefing, Modelagem ou Gate), a capacidade de roteamento cria uma **branch de evolucao** — uma pasta isolada com briefing escopado e manifesto de tracking.

Uma feature pode envolver muitas iteracoes de construcao do briefing. Alterar o trunk a cada iteracao parcial colocaria modelagens existentes em risco. A branch isola a construcao incremental e so propaga ao consolidado quando estiver completa e validada.

O trunk congela quando a pipeline avanca para a modelagem. Apos o congelamento, o trunk e imutavel — apenas correcoes factuais com aprovacao humana sao permitidas. Toda evolucao posterior opera via branches.

Um **briefing consolidado** mantem a visao acumulada que funde trunk + todas as branches que fizeram merge. Branches leem o consolidado como contexto macro (nao o trunk). Propagacao acontece sempre ao consolidado, nunca ao trunk congelado.

A propagacao ao consolidado e controlada por aprovacao humana por secao, com tres estrategias: **adicionar** (informacao nova sem contradizer existente), **estender** (expansao sem alterar semantica) ou **substituir** (alteracao semantica — evento serio com aprovacao humana enfatica).

As decisoes arquiteturais e de stack originais sao imutaveis apos a pipeline horizontal ter passado. Branches produzem suas proprias decisoes em pasta dedicada de gates por branch. Branches que precisam de decisoes de gate operam em **modo extensao** (preferido — adiciona novas decisoes sem invalidar existentes, com aprovacao humana normal) ou **modo reabertura** (excepcional — invalida decisoes existentes, severidade critica, aprovacao humana em duas etapas com analise de impacto e justificativa formal registrada). Cenarios validos para reabertura: bug critico intratavel na stack atual com alternativas esgotadas, mudanca regulatoria imperativa, pivo estrategico com aprovacao de stakeholder. Anti-padroes: preferencia pessoal, performance em cenario nao-modelado, vulnerabilidade resoluvel por atualizacao, feature que "funcionaria melhor" em outra stack.

Cada branch carrega um **manifesto** que declara sua intencao (proposito, escopo declarado, itens fora-de-escopo), suas modelagens afetadas, suas decisoes locais e — quando opera em modo reabertura — quais decisoes canonicas invalida e qual a cascata de invalidacao. O manifesto e contrato consumido pelos revisores.

Bugs detectados, fixes aplicados, ajustes implementados e decisoes de evolucao sao **registrados em log estruturado dentro do Brain**, em local mapeado e referenciado pelo mapa de arquitetura. O plugin consulta esses logs sempre que precisa entender o historico do projeto, e o grafo de referencias mantem a rastreabilidade.

## Camada de Qualidade — Revisao Pos-Onda e Pos-Especificacao

Alem das capacidades de captura, modelagem, decisao, especificacao e implementacao, o plugin opera uma **camada dedicada de qualidade** com tres papeis principais:

**Revisao pos-onda.** Apos cada onda de modelagem, uma capacidade revisora compara a modelagem da onda contra: briefing da track, briefing consolidado, ondas anteriores na track, ondas correspondentes do trunk (canonico), gates fechados e o gate de eixos daquela onda. Identifica lacunas de cobertura, incoerencias internas, divergencias canonicas (quando a track e branch), drift de eixos de decisao em relacao ao gate da onda, drift de eixos em relacao ao trunk canonico (eixo reaberto silenciosamente), drift de linguagem ubiqua e — quando aplicavel — invalidacao indevida de decisoes canonicas. Severidade `critica` bloqueia avanco por padrao; o usuario pode sobrescrever com justificativa registrada.

**Revisao pos-especificacao.** Apos uma especificacao executavel ser produzida (recorte de entrega ou especificacao de fatia), antes de planejar implementacao ou decompor em tarefas, uma capacidade revisora compara a especificacao contra: briefing da track, briefing consolidado, modelagens ancoradas pelas referencias da especificacao, decisoes arquiteturais aplicaveis, trunk canonico (quando branch) e — sobretudo — a intencao declarada da branch (quando branch). Identifica lacunas de cobertura, incoerencias internas, divergencias canonicas, drift de modelagem, drift de intencao da branch (categoria propria — detecta especificacao da branch que toca itens fora-de-escopo, contradiz proposito ou desvia de escopo declarado) e drift de linguagem ubiqua. Severidade `critica` bloqueia planejamento, decomposicao em tarefas e implementacao da fatia revisada; o usuario pode sobrescrever com justificativa registrada.

**Validacao funcional automatizada.** Uma capacidade dedicada coordena execucao de testes funcionais e *end-to-end*, validando comportamento implementado contra os cenarios e invariantes declarados na especificacao. Quando a stack contempla automacao, a validacao roda em pipeline; quando nao, e descrita textualmente para execucao manual pelo usuario.

A camada de qualidade e **read-only sobre o Brain canonico** — nao muta artefatos modelados ou especificados, apenas produz relatorios estruturados.

## Tipologia de Capacidades — Como Cada Agente Lida com a Track Ativa

Capacidades do plugin que tocam o Brain caem em quatro tipos, cada um com regra propria de comportamento em relacao a track ativa:

| Tipo | Comportamento |
|------|---------------|
| **Que escreve no Brain** | Le a track ativa antes de gravar. Resolve caminho via track. Auto-migra metadado legado para `trunk` se ausente, e avisa o usuario. |
| **Que apenas le no Brain (revisores e radares)** | Le a track ativa apenas para resolver pista corrente. **Nao auto-migra** se metadado ausente — para com mensagem orientando o usuario a registrar a track ativa antes de revisar. Auto-migracao em capacidade read-only violaria o principio 11 (so quem escreve auto-migra). |
| **Que muta a track ativa (mutador canonico)** | Existe apenas para a operacao explicita de mudanca de track pelo usuario. Captura estado anterior em campo de auditoria, escreve novo estado, confirma ao usuario. |
| **Que define a track ativa pela primeira vez (inicializador canonico)** | Existe apenas na inicializacao do projeto. Cria o metadado completo com `track ativa: trunk` e progresso inicial. |

Alem disso, a capacidade de roteamento de evolucao tambem altera a track ativa como **efeito documentado** da criacao de branch — operacao indireta, sempre comunicada ao usuario com aviso explicito antes do gate humano de criacao.

Essa tipologia evita auto-migracao indevida em revisores (que rodam sob track desconhecida sem permissao para inferir) e garante que a track ativa so muda por caminhos previsiveis e auditaveis.

## Progresso por Track

Cada track (trunk + cada branch) carrega seu proprio bloco de progresso no arquivo de metadados — fase corrente, onda corrente, ondas concluidas, gates de eixos concluidos, estado dos gates arquiteturais e de stack, conclusao da fase 2 e progresso da especificacao. As capacidades que avancam a pipeline escrevem progresso na track ativa, nao em campos globais.

Branches tem estados de gate enriquecidos: **herdado** (a branch nao tocou e herda canonico do trunk), **estendido** (a branch decidiu sobre slot novo) ou **reaberto** (a branch invalidou canonico). Quando o usuario muda de track, o progresso exibido alterna automaticamente para a track destino — multiplas branches paralelas mantem contagens independentes.

O plugin tambem reporta **progresso de todas as tracks** sob demanda, em sumario consolidado, util antes de planejar merge ou ao auditar projeto inteiro.

## Pista Paralela Esparsa

Toda fase com possibilidade de evolucao via branch suporta **pista paralela esparsa** — briefing, modelagem, gates, revisoes, especificacao e specs. Quando uma branch toca um artefato, o artefato vive em pasta paralela dentro daquela fase, pertencente exclusivamente a branch. Quando a branch nao toca um artefato, leitura comparativa faz fallback ao trunk canonico. As pastas paralelas nascem vazias na inicializacao do projeto e sao preenchidas dinamicamente conforme a evolucao acontece — o contrato de pista paralela existe desde o tempo zero, mesmo sem branch criada.

## Grafo de Documentacao

A arquitetura documental do Brain e **um grafo, nao uma arvore**. Cada documento contem:

- **Cabecalho** com identificacao, versao, escopo, lente de origem e referencias as fontes (documentos que o alimentaram).
- **Corpo** estruturado conforme o esquema do tipo de artefato.
- **Rodape** com referencias as projecoes (documentos que ele alimenta) e as fontes externas consultadas.

Esses apontamentos cruzados sao **explicitos como links navegaveis** dentro dos arquivos Markdown, permitindo que o plugin atravesse o grafo durante leitura, modelagem, decisao e implementacao.

Todo artefato do Brain declara em seu cabecalho tres blocos canonicos: **fontes** (referencias as fontes que alimentaram este artefato — declarado pelo autor), **consumidores** (referencias aos artefatos que consomem este — preenchido automaticamente pela capacidade de mapeamento do Brain, **nunca preenchido manualmente**) e **arestas manuais** (declaracoes explicitas de relacao entre artefatos, como invalidacao, substituicao ou dependencia).

Tipos de aresta seguem um catalogo canonico — fonte unica de verdade. Inventar tipo fora do catalogo e rejeitado pela capacidade de mapeamento do Brain como tipo desconhecido.

### Grafo materializado

O grafo deixa de existir apenas implicitamente nos cabecalhos e e **materializado** em arquivos consultaveis dentro de uma pasta dedicada do Brain — um snapshot principal por aresta (com identificador deterministico, origem, destino, tipo, secoes, par bidirecional, datas, status, evidencia, track), indices auxiliares (forward, reverso, brokenness, por tipo, orfaos, divergencias canonicas, transicoes de status entre runs), e snapshots historicos por execucao para auditoria e diff.

O grafo e gerado e mantido por uma capacidade dedicada de mapeamento, que opera em tres modos: reconstrucao integral, verificacao (dry-run) e back-link reverso (idempotente). E **derivado, idempotente e ciente de track**. Editar manualmente e proibido — toda mudanca vem do mapeamento.

### Status de aresta e propagacao de drift

Cada aresta tem status:

- **`valid`** — destino existe e foi modificado antes do origem.
- **`stale`** — destino existe mas foi modificado depois do origem (drift potencial).
- **`broken`** — destino sumiu (artefato deletado ou secao renomeada).

A capacidade de mapeamento compara cada execucao com o snapshot anterior e classifica **transicoes** entre status. As transicoes viram sinais consumidos pelos revisores (que elevam para drift de modelagem) e pelo executor (que escala aprovacao humana quando ancora da tarefa transitou recentemente).

### Consumo do grafo (graph-first)

Revisoes, gap radar e o executor de implementacao consomem o snapshot **uma unica vez no inicio do fluxo**, em vez de re-resolver artefato-por-artefato. Re-resolucao manual e fallback. Cada relatorio cita o identificador de execucao do snapshot consultado.

Os produtores tambem sao graph-first: as capacidades de modelagem por lente, gates de eixos, mapeamento de Brain e capacidades de evolucao consomem o snapshot no comeco do fluxo (antes de briefing/predecessoras/gate de eixos). Consultas primarias canonicas: indice reverso para descobrir consumidores downstream (guarda-corpo de nomenclatura — termo ubiquo da lente nao deve colidir com termos ja consumidos), indice de brokenness apontando para a lente (sinaliza ancoras orfas a corrigir), indice de divergencias canonicas em modo branch.

A capacidade de mapeamento parsea automaticamente o campo de invalidacao canonica em revisoes-de-decisao de branches em modo reabertura e emite aresta tipada de invalidacao — sem precisar de aresta manual redundante. Essa aresta alimenta indice por tipo, consumido pelos revisores via indice reverso.

### Identidade estavel dos nos

Todo artefato com identificador no cabecalho ganha identidade canonica derivada da fase + identificador. A capacidade de mapeamento resolve essa identidade em cada execucao e persiste em indice de nos — caminho corrente, caminhos anteriores, track, ultima execucao em que foi visto. Renomeacoes/movimentos sao detectados automaticamente: mesmo identificador em caminho diferente registra renomeacao no run, anexa o caminho antigo ao historico, e ancoras em outros artefatos que apontavam para o caminho antigo sao auto-migradas.

Resultado: a identidade do no sobrevive a refactors no Brain — renomear lente, mover decisao ou trocar slug nao quebra mais consumidores.

### Escalada de severidade derivada de historico de drift

O plugin persiste por aresta um historico de status (quantos runs consecutivos em stale ou broken, total acumulado de episodios). Drift cronico passa a escalar prioridade automaticamente sem precisar de transicao recente — runs consecutivos em stale escalam medio para alto e depois critico; runs consecutivos em broken escalam diretamente para critico; total acumulado de episodios tambem escala. Drift cronico passa a falar mais alto que drift recente isolado.

### Edges para invariantes e SLOs

Invariantes e SLOs sao cidadaos de primeira classe no grafo. Especificacoes declaram suas familias de invariantes e SLOs em listas estruturadas; tarefas declaram quais invariantes/SLOs cobrem; a capacidade de mapeamento materializa automaticamente arestas de cobertura e teste reverso a partir desses identificadores. Resultado: "qual tarefa cobre invariante X?" resolve em consulta direta sobre o indice reverso, sem reabrir tarefas.

### Frontmatter de grafo em pontos cegos

Substrate consolidado, bugs propagados ao Brain e mapas de arquitetura de subpastas viram nos integrados ao grafo. Cada um desses tipos de artefato declara fontes ou arestas manuais espelhando seus apontamentos — sem isso, ficam orfaos do grafo apesar de canonicamente referenciados.

### Consultas estruturadas, exportacao visual e analise temporal

O plugin oferece tres capacidades de consulta read-only sobre o grafo materializado, sem mutar o Brain:

- **Consulta estruturada.** Traduz consultas estruturadas em leituras eficientes sobre o indice. Tipos de consulta canonicos cobrem: consumidores e fontes de um artefato, ancoras quebradas, ancoras stale (com filtro por minimo de runs), artefatos orfaos, decisoes invalidadas por uma decisao especifica, decisoes que invalidaram outras, tarefas que cobrem uma fatia ou invariante, divergencias sombreadas em branch, arestas por tipo, drift cronico, no por identidade canonica, renomeacoes detectadas. Cita identificador do snapshot em todo relatorio. Emite alerta se algum artefato e mais novo que o snapshot, sugerindo reconstrucao.

- **Exportacao visual.** Projeta o snapshot para formatos visualizaveis (DOT do Graphviz e Mermaid). Filtros combinaveis: por fase, tipo de aresta, track/branch, no-raiz com profundidade BFS, status, inclusao de orfaos. Saida agrupada por fase em subgrafos. Cor por status: verde valid, amarelo stale, vermelho broken. Estilo de linha por origem da descoberta: solido para frontmatter, tracejado para ancoras manuais, ponto-traco para revisoes-de-decisao. Auditoria visual do grafo, antes acessivel so via leitura programatica, vira operacao de primeira classe — util em PRs, wikis e investigacao de drift cronico.

- **Analise temporal de tendencia.** Combina contadores cumulativos persistentes por aresta com snapshots historicos para produzir relatorio longitudinal: tendencia agregada (serie de totais e drift por run, velocidade de drift media, aceleracao, velocidade de resolucao), top edges cronicas com severidade derivada dos thresholds canonicos, hot-spots por fase (densidade de drift), hot-spots por identidade de no, drift novos no run mais recente, drift resolvidos, tendencia de descoberta via revisoes-de-decisao, renomeacoes do periodo. Fecha o ultimo angulo cego: alem de "qual o estado atual do grafo?", o plugin agora responde "como o grafo esta evoluindo?" — drift acelerando, fase dolorosa, edges cronicamente quebrados, velocidade de resolucao do projeto.

### Gates de freshness e back-link automatico

Para garantir que revisores e executor sempre operam contra grafo atualizado, capacidades consumidoras (revisao pos-onda, revisao pos-especificacao, planejamento, decomposicao em tarefas, implementacao) invocam **verificacao de freshness do snapshot** antes de operar. Diff vazio prossegue; diff nao-vazio oferece reconstrucao ou warning. Ancoras `broken` bloqueiam operacao; `stale` avisa drift de modelagem.

Capacidades que escrevem no Brain (especificacao, modelagem, gate de eixos, fix, feature) invocam **back-link reverso automatico** apos gravar artefato com novas fontes ou arestas manuais — consumidores dos artefatos-alvo sao preenchidos automaticamente sem aprovacao humana, em operacao idempotente.

Para cobrir o caso de edicao direta fora das capacidades write-enabled (edicao manual no editor, refactor por instrucao livre), o plugin registra um **hook automatico pos-ferramenta** que detecta edicoes em artefatos do Brain e injeta instrucao orientando o assistente a invocar back-link reverso. O hook usa **debounce por caminho** (janela curta) e **agrupamento por sessao** com flush consolidado no encerramento — em vez de gerar uma instrucao por edicao (ruidoso em ondas inteiras de modelagem), o plugin emite uma unica instrucao final cobrindo todos os caminhos editados na sessao. Idempotente; preserva o protocolo de track ativa e aprovacoes humanas (apenas instrui — nao executa o mapeamento sozinho).

## Format de Arquivos

**Principio canonico (Principio Inviolavel 15): substratos do Brain sao Markdown.** Toda modelagem, esquema, decisao arquitetural, especificacao, plano, tarefa, log, ADR e mapa de arquitetura no Brain do projeto vive em arquivo `.md`. O Markdown e o **substrato unico** do plugin — escolha deliberada para garantir que nenhuma capacidade gere artefato em formato divergente por descuido, e para que o grafo de referencias cruzadas opere sobre uma unica camada de parsing.

**Esquemas estruturados entram como bloco de codigo dentro do Markdown modelador.** Quando uma modelagem precisa expressar um esquema naturalmente estruturado — contrato OpenAPI, JSON Schema, payload de webhook, esquema de banco de dados, definicao de evento, configuracao de pipeline — o conteudo estruturado vive como **bloco de codigo (` ```yaml `, ` ```json `, ` ```sql `)** dentro do `.md` da lente ou ADR que o modela. **Nao se cria arquivo `.json`, `.yaml` ou `.sql` separado** para conter esse esquema dentro do Brain do projeto.

**Excecoes explicitas e restritas.** Ficam fora do principio apenas arquivos puramente de **configuracao operacional do plugin ou do projeto** — nao substratos modelados:
- `metadata.yaml` (lastro do projeto: slug, repositorios, autoria, track ativa, progresso por track).
- `mcp.json`, `hooks.json`, `plugin.json`, `settings.json` (configuracoes do plugin).
- Arquivos de configuracao da aplicacao (gerenciadores de pacote, build, deploy) que vivem na pasta da aplicacao, nao no Brain.

**Exemplo canonico — esquema OpenAPI modelado dentro da lente de Integracoes.**

`````markdown
# Lente 12 — Integracao com Servico de Pagamento (Stripe)

## Contrato OpenAPI

```yaml
openapi: 3.0.3
info:
  title: Payments API (interno)
  version: 1.0.0
paths:
  /charges:
    post:
      summary: Cria cobranca
      requestBody:
        required: true
        content:
          application/json:
            schema:
              type: object
              required: [amount, currency, customer_id]
              properties:
                amount: { type: integer, description: "valor em centavos" }
                currency: { type: string, enum: [BRL, USD] }
                customer_id: { type: string }
      responses:
        '201':
          description: Cobranca criada
          content:
            application/json:
              schema: { $ref: '#/components/schemas/Charge' }
```

## Eventos Emitidos

```json
{
  "event": "charge.created",
  "version": "1.0",
  "payload": {
    "charge_id": "string",
    "amount": "integer",
    "status": "pending"
  }
}
```
`````

A lente acima vive em `lens-12-integrations.md` (ou em uma subpasta dedicada da lente quando o projeto modela varias integracoes). O OpenAPI e o esquema de evento sao **conteudo do `.md`**, nao arquivos separados. A capacidade de mapeamento do Brain consome o `.md` e identifica os blocos estruturados; o grafo aponta para a lente, nao para um eventual arquivo de contrato externo.

A arquitetura documental e **Markdown-first**, com YAML restrito a metadados de configuracao e blocos de codigo dentro do Markdown.

## Identificadores em Esquemas

Variaveis dinamicas dentro de esquemas e templates usam **delimitadores explicitos por chaves** — convencao unica no plugin, treinada nas capacidades, garante que nenhuma capacidade interprete o placeholder literal como conteudo a ser produzido.

## Versionamento Semantico

### No projeto

O plugin gerencia **versionamento semantico** do projeto: tags Git, README, CHANGELOG, mensagens de commit padronizadas (padrao tipo Conventional Commits, sem reinventar a roda). Toda operacao que altera a versao segue o padrao semantico (MAJOR.MINOR.PATCH).

### No proprio plugin

Quando o plugin executa **auto-melhoria** — alteracoes em sua propria arquitetura, capacidades, esquemas ou templates — o mesmo padrao semantico se aplica.

**Documentacao do plugin obrigatoria:** toda alteracao que muda comportamento, componentes, estrutura ou fluxos deve ser refletida em CHANGELOG, README, GUIDE, mapa de arquitetura do plugin e documentos fundamentais do plugin. Mudanca sem atualizacao destes arquivos e incompleta.

**Propagacao narrativa ↔ tecnica.** Toda alteracao em qualquer arquivo de verdade tecnica do plugin (incluindo mapas, frameworks, pipelines, escolhas estrategicas, templates globais e protocolos canonicos) que mude conceito, fluxo, principio ou contrato canonico **deve ser iterada tambem neste briefing-mestre** na mesma versao. Este briefing serve de contexto de sistema para todos os agentes e deve refletir a verdade tecnica em forma narrativa. Alterar a verdade tecnica sem atualizar o briefing produz dissonancia entre discurso e codigo e e tratado como mudanca incompleta. A inversa tambem vale: alterar este briefing em ponto que toca verdade tecnica exige sincronizacao.

> **Contrato briefing ↔ playbook (v0.12.4+).** Este documento (briefing-mestre) e narrativo, agnostico de infraestrutura, sem nomes de skills/agentes/rotas tecnicas. O playbook tecnico companheiro destrincha essa narrativa como esqueleto oficial do plugin com nomes concretos. **Para auto-melhoria do plugin, a verdade peso-zero e o briefing**: o plugin nao se auto-melhora a partir do briefing. A auto-melhoria parte do playbook tecnico e dos arquivos de verdade tecnica. **Mas o briefing sempre deve ser atualizado quando houver mudanca ou expansao na narrativa geral do plugin** — para manter o contexto de sistema dos agentes alinhado a realidade tecnica.

## Integracao Git e GitHub

### Deteccao de contexto via metadados

Operacoes Git consultam o **arquivo de metadados do projeto corrente** para identificar os repositorios remotos das pastas irmas. Quando o usuario pede operacoes genericas (commit, push, PR, merge), o plugin identifica o repositorio alvo pelo contexto da pasta atual ou pelo vocabulario "pastas irmas" (que sempre se refere ao par `{slug}-app + {slug}-brain` daquele projeto).

### Repositorio nulo

Quando o repositorio remoto esta nulo no metadado e o usuario solicita operacao que exige remoto, o plugin **bloqueia a operacao e solicita a configuracao** (URL do repositorio). Operacoes locais (commits) podem prosseguir antes da configuracao do remoto.

### Aprovacao humana em operacoes sensiveis

Toda operacao Git que afeta o estado remoto ou que pode prejudicar historico exige **aprovacao humana individual** com explicacao didatica previa. Operacoes destrutivas exigem aprovacao explicita e isolada, com descricao clara do efeito esperado, do estado atual e do estado pos-operacao. Push para remoto, merge com a branch principal e abertura de pull request sao igualmente tratados como operacoes sensiveis.

### Autoria humana exclusiva

A autoria de commits e exclusivamente humana, lida do arquivo de metadados do projeto. O plugin nunca adiciona rastros do tipo *Co-Authored-By* apontando para LLM/AI.

## MCPs e Fallbacks

O plugin aciona **Model Context Protocol servers** em momentos pertinentes da operacao, com fallback explicito para cada um:

| MCP | Prioridade | Proposito | Fallback |
|---|---|---|---|
| **Context7** | Alta | Documentacao oficial atualizada de frameworks, SDKs e bibliotecas | `web_fetch` + `web_search` |
| **Playwright MCP** | Media | Testes QA, validacao funcional, visual e end-to-end | Testes manuais escritos pela IA |
| **AWS Knowledge** | Condicional (stack AWS) | Docs oficiais AWS, Well-Architected, Guidance | Context7 |
| **AWS IaC** | Condicional (stack AWS) | CloudFormation, CDK Docs, CFN Lint, troubleshooting | Context7 |
| **AWS IAM** | Condicional (stack AWS) | Policies, Roles, Simulation, Boundaries | Context7 |
| **AWS Pricing Calculator** | Condicional (stack AWS) | Calculos de custo de infraestrutura | `web_fetch` + `web_search` |
| **shadcn MCP** | Condicional (stack shadcn/ui) | Geracao de componentes shadcn quando ativada na stack | Context7 |

Antes de iniciar a escrita de qualquer codigo que dependa de biblioteca externa, o plugin consulta Context7 com **escopo restrito a funcionalidade especifica em desenvolvimento** — nao toda a documentacao da biblioteca — para garantir que esta usando API atualizada sem inflar o contexto.

**Operacoes Git** (branches, commits, push, PR, merge) sao executadas via `git` e `gh` CLIs — sem dependencia de MCP. O agente `git-ops` resolve repositorios remotos lendo `{brain}/metadata.yaml#repositories.app` (operacoes na pasta `{slug}-app/`) e `{brain}/metadata.yaml#repositories.brain` (operacoes na pasta `{slug}-brain/`). Quando o campo correspondente e `null`, operacoes que exigem remoto sao bloqueadas com mensagem orientando configuracao.

## Componentizacao e Design Systems

### Storybook como documentacao de componentes

Onde a stack contempla, Storybook e a ferramenta padrao de documentacao de componentes de frontend. A componentizacao segue a hierarquia consolidada de **componentes primitivos → compostos → templates → paginas**, com componentizacao extrema modelada na lente de Componentes.

### Sub-design-systems por cliente

Cada **cliente** do produto (web, mobile, extensao, desktop) toma sua propria decisao de **sub-design-systems**, capturada como eixo de decisao na onda de modelagem de UI. Existem tres posturas possiveis:

- **Sub-design-system unico** — um design system serve todo o cliente.
- **Dois sub-design-systems com naturezas distintas** — um sub-design-system para **rotas publicas** (landing, marketing, autenticacao, recuperacao — pegada narrativa, conversao, SEO) e outro para a **interface autenticada** (dashboard, app interno — densidade informacional, produtividade). A divisao e de **natureza**, nao apenas de tom: rotas publicas e interface autenticada vivem objetivos distintos e podem demandar tipografia, grid e linguagem visual proprios.
- **Sub-design-system hibrido** — um unico sub-design-system quando rotas publicas e interface compartilham linguagem visual integral.

Cada cliente decide sua propria postura. Web pode adotar dois sub-design-systems enquanto mobile adota hibrido. A decisao e estruturada (registrada como saida de decisao da onda) e materializada em artefato de modelagem da lente de UI, alimentando a lente de Componentes (que cataloga componentes por cliente e por sub-design-system) e a lente de Superficies (que mapeia rotas concretas ao sub-design-system aplicavel).

Em cada cliente, **componentes primitivos** (atomos como botao base, input base, tipografia, icones) sao **compartilhados na raiz do cliente**; **componentes compostos, templates e paginas** vivem **dentro de cada sub-design-system**. Tokens compartilhados na raiz do cliente carregam a identidade base; tokens especificos de cada sub-design-system sobrescrevem os compartilhados onde a natureza exige.

O Storybook por padrao e **um por cliente** com toolbar para alternar entre sub-design-systems no mesmo build — o usuario abre uma vez e navega ambos sem trocar de processo. Quando o branding e integralmente distinto entre os sub-design-systems (caso raro mas legitimo), o projeto pode optar por Storybooks isolados, com justificativa registrada na propria modelagem.

A bidirecionalidade Brain ↔ Storybook ↔ codigo e fechada: alteracoes aprovadas no Storybook que impactem a geometria modelada sao propagadas de volta ao Brain por revisao explicita, e as capacidades que geram Storybook fazem back-link reverso automatico aos artefatos modelados.

### Bidirecionalidade Brain ↔ Storybook ↔ Codigo

Alteracoes aprovadas no Storybook ou no codigo que impactem a geometria modelada sao **propagadas de volta ao Brain** por revisao explicita. A fonte da verdade tecnica do design system permanece no Brain, mas o ciclo e bidirecional. As capacidades que geram Storybook fazem **back-link reverso automatico** aos artefatos modelados — auditavel via consulta estruturada ao grafo.

## Logs de Bugs e Fixes

Bugs identificados, suas causas-raiz e os fixes aplicados sao **registrados em log estruturado** dentro do Brain, em local mapeado e referenciado. Cada entrada do log inclui identificador, descricao, causa-raiz, fix aplicado, testes adicionados, lente afetada (se houver), commit/PR de referencia. O plugin consulta esses logs durante implementacao e evolucao para evitar regressoes e identificar padroes.

## Roadmap

Cada projeto mantem um arquivo de **roadmap** em Markdown. A modelagem precisa decidir, na lente apropriada, se o roadmap mora no Brain (visao de produto agnostica), na pasta da aplicacao (planejamento de implementacao por cliente/servico) ou em ambas as camadas com escopos diferentes. A decisao e registrada em decisao arquitetural e os arquivos correspondentes seguem o esquema definido.

## Mapas de Arquitetura em Cada Cliente e Servico

A pasta da aplicacao exige **um mapa de arquitetura por cliente de frontend e por servico de backend** — em cada subpasta. Cada mapa tem duas camadas:

**Instrucoes globais.** Conjunto de instrucoes comuns a todos os clientes/servicos do projeto que ditam regras transversais de escrita de codigo. Inclui principios de qualidade de codigo (DRY, KISS, YAGNI, principios SOLID, Object Calisthenics quando aplicavel) e outros principios consolidados de engenharia. As instrucoes globais sao reproduzidas integralmente em cada mapa para garantir que sejam carregadas no contexto do agente de implementacao de cada subpasta.

**Instrucoes especificas.** Conjunto de instrucoes contextuais a subpasta — particularidades daquele cliente ou servico, padroes de pasta, convencoes de nomenclatura locais, mapa da arvore daquela subpasta, descricao das dependencias, padroes de teste locais, particularidades de build. As instrucoes especificas sao geradas com base nas modelagens do Brain pertinentes aquele cliente/servico. Aqui e muito importante ser estrategico: o Brain ja tem as especificacoes e os esquemas detalhados; o mapa da subpasta direciona para esses arquivos contextualizando, sem reescrever na integra conteudos que ja estao la.

Capacidade especializada do plugin produz cada mapa como **saida estruturada** seguindo um esquema proprio que cobre globais + especificos + arvore contextual + descricao de dependencias.

## Local Development Tooling

Cada cliente e cada servico da pasta da aplicacao exige documentacao operacional para desenvolvimento local, gerada com base na stack escolhida. O conjunto minimo: README com setup local, instrucoes de execucao, requisitos de ambiente, scripts disponiveis; arquivo de dependencias conforme stack; gitignore com exclusoes pertinentes; configuracao de deploy.

A modelagem identifica CLIs e ferramentas necessarias para desenvolvimento local com base na stack congelada — exemplos: Supabase CLI, AWS SAM ou LocalStack, Docker Compose, gerenciadores de versao de runtime, gerenciadores de ambiente virtual. A instalacao e configuracao dessas ferramentas e documentada no README de cada subpasta e referenciada pelo mapa de arquitetura correspondente.

## Auto-arquitetura do Plugin

O proprio plugin tem um **mapa de gestao das suas pastas internas** — capacidades, esquemas, templates, configuracoes dinamicas. O mapa serve para que o plugin se compreenda enquanto opera, e e base para sua auto-melhoria: quando o plugin altera sua propria arquitetura, o faz consultando esse mapa e atualizando-o com versionamento semantico, CHANGELOG, README, GUIDE e arquivos fundamentais proprios.

A arquitetura interna do plugin nao e objeto deste briefing; aqui apenas se registra que ela existe como artefato consultavel e versionado, distinto da arquitetura do projeto que o plugin modela.

## Limitacoes Operacionais Conhecidas

**Single-session por projeto.** O plugin assume que apenas um terminal de Claude Code opera por projeto por vez. O arquivo de metadados e editado sem lock; dois terminais simultaneos sobre o mesmo projeto (mesmo que em branches diferentes) podem produzir corrupcao de YAML por escrita concorrente. Se ocorrer, restaurar via Git checkout do metadados. Trabalhar branches paralelas de forma sequencial — nao simultanea. Quando o usuario solicita troca de track no meio de trabalho em curso (tarefas em andamento ou revisoes pendentes), o plugin emite **aviso detectivo nao-bloqueante** orientando concluir o trabalho corrente antes da troca, mas prossegue se o usuario confirmar.

**Leitura de ancora fria nao coberta pelo hook automatico.** O hook pos-ferramenta dispara apenas em edicao. Ancoras lidas (sem editar o consumidor) contra artefatos modificados externamente podem estar `stale` sem que o snapshot atual saiba. Mitigacao: invocar verificacao do snapshot ao iniciar sessao apos intervalo. As capacidades de planejamento, decomposicao em tarefas e implementacao ja fazem isso automaticamente.

**Cleanup manual de branches mergeadas.** O mapa de progresso por track cresce com branches criadas e nao tem rotina de cleanup automatica. Quando o acumulo de branches mergeadas torna o sumario consolidado ruidoso, usar a capacidade dedicada de cleanup (lista entradas mergeadas/arquivadas, confirma com aprovacao humana, remove do mapa sem apagar filesystem). Reter as ultimas execucoes para auditoria recente; remover o restante.

**Capacidades de modelagem por lente devem ser invocadas pela skill de modelagem para consistencia garantida**, mas funcionam corretamente tambem por acionamento direto. Skills de evolucao avisam explicitamente quando a capacidade de roteamento vai mutar a track ativa automaticamente ao criar uma branch.

## Principios Operacionais Resumidos

| Principio | Implicacao |
|---|---|
| **Schema-driving** | Toda saida segue esquema proprio com saida estruturada |
| **Spec-driving** | Implementacao obedece especificacoes ancoradas em modelagens |
| **Source of Truth no Brain** | Codigo projeta verdade modelada; divergencia exige revisao explicita |
| **Aprovacao humana em decisoes de produto** | Plugin propoe; usuario decide |
| **Isolamento por projeto** | Pasta corrente determina escopo; nunca cruza projetos |
| **Pastas irmas com repositorios distintos** | Implementacao e Brain como par lastreado |
| **Convencao de idioma** | Termos tecnicos em ingles; conteudo em portugues |
| **Fluxo bidirecional** | Cada fase pode devolver a anterior; nunca preenche lacuna alheia |
| **Nao reinventar a roda** | Taxonomia, padroes e principios seguem convencoes consolidadas |
| **Autoria humana exclusiva em commits** | Sem rastros automaticos de IA |
| **Operacoes Git sensiveis com aprovacao humana** | Aprovacao explicita e didaticamente explicada |
| **Versionamento semantico** | No projeto e no proprio plugin |
| **Active track gating** | Uma e apenas uma track ativa por momento; pista paralela esparsa para branches |
| **Progresso por track** | Cada track carrega seu proprio progresso; branches herdam ou sobrescrevem gates canonicos |
| **Camada dedicada de qualidade** | Revisao pos-onda, revisao pos-especificacao e validacao funcional como papeis distintos das capacidades produtoras |
| **Tipologia de capacidades** | Quem escreve auto-migra metadado; quem so le nao auto-migra; mutacao da track ativa e operacao explicita |
| **Harness completo** | Feedforward + feedback + separacao de papeis + autorregulacao |
