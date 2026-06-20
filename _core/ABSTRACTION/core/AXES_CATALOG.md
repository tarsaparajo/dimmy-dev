# ABSTRACTION/core/AXES_CATALOG — Catalogo de Eixos de Abstracao em Plataformas (v1.10.0+, reorganizado v1.12.0+)

**Tipo:** Documento canonico de referencia (catalogo de eixos transversais de abstracao).
**Consumidores primarios:** `briefing-foresight` (cruza este catalogo com `ABSTRACTION/core/TAXONOMY.md` quando o operador pede sugestoes sobre abstracao).
**Consumidor secundario:** `briefing-ingest` (consulta quando narrativa do operador toca multiplos eixos simultaneamente).
**Companheiro:** `_core/ABSTRACTION/core/TAXONOMY.md` (taxonomia de camadas, padroes de composicao, painel, heuristicas). **Plataformas especificas:** `_core/ABSTRACTION/{plataforma}/` adiciona refinamentos por superficie — ver `_core/ABSTRACTION/README.md`.
**Escopo:** repertorio de **eixos transversais** que recortam um sistema sob angulos distintos — usado pelo foresight como amostragem sistematica para o operador decidir.

---

## Filosofia

Cada eixo deste catalogo responde a uma pergunta especifica sobre o sistema ("quem executa", "onde executa", "para quem executa", "como cobrar", "como autenticar"). Sao **dimensoes independentes** que recortam o sistema de jeitos distintos — juntas formam o mapa completo da plataforma. Sao **complementares**, nao mutuamente exclusivos.

O catalogo abaixo enumera 18 eixos canonicos. **Esta lista nao e exaustiva nem fechada** — produtos especificos podem apresentar eixos proprios que nao aparecem aqui. O foresight tem acesso aos 18 como amostragem sistematica, podendo inclusive devolver eixos fora da lista quando o projeto pedir.

**Princípio central:** este catalogo e ferramenta de **amostragem para decisao humana**, nao prescricao. O foresight nunca devolve todos os 18; devolve apenas os eixos relevantes ao pedido do operador, cruzando-os com o contexto do projeto.

---

## 1. Provider Abstraction — "quem executa"

Desacopla a *capacidade* do *fornecedor concreto* que a implementa. O sistema fala com uma porta abstrata e a escolha do vendedor por tras e decisao de configuracao, nao de codigo.

## 2. Environment Abstraction — "onde executa"

Diferentes ambientes (dev, staging, sandbox, producao, canario) executam o mesmo codigo com configuracoes, dados e blast radius diferentes. A abstracao garante que o dominio nao precise saber em qual ambiente esta rodando — quem decide isso sao variaveis externas.

## 3. Tenant Abstraction — "para quem executa"

Em sistemas multi-tenant, o mesmo codigo serve multiplos clientes (organizacoes, workspaces, projetos) com isolamento de dados, configuracao e identidade. A abstracao de tenant aparece no dominio como parametro implicito que segue toda requisicao.

## 4. Feature Abstraction — "o que esta ligado"

Funcionalidades podem ser ligadas e desligadas em runtime, por tenant, por usuario, por percentual de trafego ou por experimento. O codigo contem *todos* os caminhos; a flag escolhe qual esta ativo agora.

## 5. Workflow Abstraction — "como executa"

Define a sequencia de passos, decisoes e transicoes que compoem um processo de negocio. O workflow e declarado (ou desenhado) separadamente do codigo que executa cada passo, permitindo mudanca sem deploy.

## 6. Policy Abstraction — "quais regras valem"

Regras de negocio expressas como dados, nao como codigo. Limites, condicoes, validacoes e decisoes automatizadas ficam num motor de politicas que pode ser editado sem recompilar a aplicacao.

## 7. Role / Permission Abstraction — "quem pode"

Separacao entre identidade (quem e a pessoa) e autorizacao (o que essa pessoa pode fazer). Papeis agrupam permissoes; permissoes protegem recursos; usuarios recebem papeis.

## 8. Content Abstraction — "o que aparece"

Separacao entre conteudo (texto, imagens, midia) e apresentacao (componentes, layout, estilo). O conteudo vive num CMS ou repositorio proprio e e injetado em runtime — trocar uma palavra nao e um deploy.

## 9. Template Abstraction — "estrutura reutilizavel"

Modelos pre-definidos que aceitam parametros e produzem instancias consistentes. Templates servem para e-mails, documentos, contratos, telas, infraestrutura — qualquer artefato repetido onde estrutura e constante e conteudo varia.

## 10. Resource Abstraction — "qual recurso fisico"

Recursos computacionais (CPU, memoria, disco, GPU, banda) sao alocados como unidades logicas (instances, pods, containers, functions) que escondem o hardware. Quem pede o recurso nao precisa saber em qual maquina ele vai rodar.

## 11. Pricing Abstraction — "como cobrar"

Modelo de preco (flat, tiered, usage-based, seat-based, freemium) desacoplado do codigo de billing. Mudar de "por usuario/mes" para "por requisicao" deveria ser configuracao de pricing, nao refatoracao do produto.

## 12. Identity Abstraction — "como autenticar"

Desacopla *como* o usuario se identifica (senha, SSO, OAuth, biometria, magic link, passkey) do *que* o usuario pode fazer depois. O dominio recebe um `UserId` autenticado e nao precisa saber qual metodo foi usado.

## 13. Schema / Data Abstraction — "como modelar"

Estrutura dos dados (entidades, relacionamentos, tipos, restricoes) desacoplada do codigo que os manipula. Schema evolui via migracoes versionadas; consumidores leem via contratos (GraphQL, OpenAPI, Protobuf) que nao vazam o storage fisico.

## 14. Execution Abstraction — "quem processa"

O modelo de execucao (sincrono, assincrono, batch, stream, serverless, long-running) fica oculto do solicitante. Voce dispara uma operacao e o sistema decide se ela roda agora numa lambda, daqui a 5 minutos numa fila, ou hoje a noite em um job.

## 15. Experience Abstraction — "como apresentar"

Camada que separa *o conteudo da informacao* de *como ela e exibida*. Design tokens, temas, densidade, idioma de UI, modo dark / light e variacoes por dispositivo coexistem sem duplicar logica.

## 16. Localization Abstraction — "em qual idioma e regiao"

Vai alem de traducao: envolve formato de data, moeda, numero, calendario, ordem de leitura (RTL / LTR), regulacoes locais e ate variacoes de produto por pais. O dominio fala uma linguagem; a apresentacao adapta para cada locale.

## 17. Event Abstraction — "o que dispara"

Eventos como cidadaos de primeira classe: o sistema emite acontecimentos significativos e quem se interessa se inscreve. Quem emite nao sabe quem ouve; quem ouve nao sabe quem emitiu.

## 18. State Abstraction — "em que estado esta"

Entidades com ciclo de vida explicito (pedido, contrato, assinatura, ticket, documento) sao modeladas como maquinas de estado: estados nomeados, transicoes permitidas, efeitos colaterais por transicao. Estado deixa de ser flag booleana solta e vira contrato.

---

## Visao geral — composicao e maturidade

Os eixos deste catalogo **se compoem**. Um pedido feito por um usuario (Identity) num workspace (Tenant) com plano especifico (Pricing) dispara um workflow (Workflow) governado por politicas (Policy) que emite eventos (Event) alterando o estado (State) e gerando notificacoes com conteudo (Content) em templates (Template) traduzidos (Localization) apresentados num tema (Experience). Cada eixo e dimensao independente que recorta o sistema de um jeito; juntos formam o mapa completo da plataforma.

A **presenca ou ausencia de cada eixo revela maturidade**. Produtos no inicio costumam ter feature, ambiente e tenant implicitos no codigo. A medida que escalam — mais clientes, mais paises, mais providers, mais regras — cada eixo vira explicito, ganha painel administrativo, ganha auditoria, ganha versionamento. O painel completo descrito em `ABSTRACTION/core/TAXONOMY.md` (componentes do admin) e, no fundo, a manifestacao operacional destes eixos exposta para humanos administrarem em runtime.

A pergunta util ao analisar um produto nao e "tem todos os 18 eixos?", e sim "quais eixos ja sao explicitos, quais estao implicitos, e quais estao ausentes — e cada uma dessas escolhas e deliberada ou acidental?". Produto maduro tem cada eixo numa posicao consciente, mesmo que essa posicao seja "ainda nao".

---

## Contrato de uso pelo `briefing-foresight`

O foresight age como **engenheiro de documento**: le o briefing atual (via `_graph/index.yaml` + briefing), identifica que camadas (de `ABSTRACTION/core/TAXONOMY.md`) e quais eixos (deste catalogo) o pedido do operador toca, **cruza com o contexto do projeto**, e produz uma saida **schema-first** sob medida — gerada como engenheiro de documento.

A forma exata do esquema **emerge** a partir do pedido do operador. Pode ser uma matriz de eixos x momento (agora / futuro / nao-aplicavel), pode ser um cartao por eixo com campos especificos (pergunta-que-responde, status-atual-no-projeto, sugestao-de-evolucao, trade-offs), pode ser uma arvore por camada da taxonomia com os eixos pendurados como folhas, ou outra forma. O foresight escolhe a estrutura mais util ao pedido.

**Invariantes que toda saida obedece** (definidas em `schemas/briefing/abstraction-output-schema.md`):

- **Ancoragem no projeto:** cada eixo / camada apresentado e cruzado com evidencia do briefing atual ou declarado como sugestao de expansao com racional.
- **Cruzamento camada + eixo:** quando aplicavel, a saida correlaciona camadas do `ABSTRACTION/core/TAXONOMY.md` com eixos deste catalogo.
- **Fonte dos termos canonicos:** termos das camadas, padroes ou eixos vem com referencia ao documento canonico.
- **Trade-offs declarados:** cada recomendacao traz pelo menos um trade-off explicito (custo, complexidade, prematuridade, lock-in, etc.).
- **Preservacao da decisao humana:** o output e amostragem sistematica para decisao, nao prescricao. Operador escolhe o que incorporar.

**Limites de uso:**

- O foresight tem acesso aos 18 eixos para **consulta**, nao para **devolucao exaustiva**. Devolve apenas os relevantes ao pedido.
- Pode inclusive devolver eixos **fora desta lista** quando o projeto pedir — o catalogo e referencia inicial, nao limite.
- A saida estruturada e ferramenta de **organizacao da sugestao para decisao humana** — quando o operador aceita uma sugestao, ela passa pelo `briefing-ingest` para roteamento semantico no briefing (vai em prosa, nao em YAML).

---

## Contrato de uso pelo `briefing-ingest`

O ingest consulta este catalogo principalmente para **reconhecer** que a fala do operador toca multiplos eixos simultaneamente (ex.: descreve isolamento por organizacao + cobranca por usuario + idioma do produto — toca Tenant + Pricing + Localization). Quando reconhece, aplica os termos canonicos dos eixos em negrito na prosa e, se o operador pedir explicitamente uma sistematizacao de abstracao no briefing, oferece a mesma saida schema-first emergente que o foresight produz.

O ingest **nao expoe a lista dos 18 ao operador** em ingestoes comuns — usa o catalogo como vocabulario interno para narrar melhor.

---

## Referencias cruzadas

- Taxonomia de camadas + padroes de composicao + painel + heuristicas: `_core/ABSTRACTION/core/TAXONOMY.md`
- Glossario taxonomico canonico (vocabulario macro do briefing): `_core/PRODUCT_TAXONOMY_GLOSSARY.md`
- Edge type para genealogia de consulta: `consults_canonical` (definido em `schemas/_graph/edge-schema.md`)
- Skill protocolar: `skills/abstraction-protocol/SKILL.md`
- Meta-schema da saida schema-first: `schemas/briefing/abstraction-output-schema.md`
