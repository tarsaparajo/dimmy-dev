# Pipeline de Spec-Driven Development

## 0. Posicionamento do documento

Este documento descreve a **camada de execução** que opera sobre a pipeline macro de modelagem. O Spec-Driven Development (SDD) aqui não é um regime auto-suficiente: ele consome como entrada autoritativa o resultado consolidado das nove ondas de modelagem, dos dois Gates (Architecture Decision Gate e Stack Decision Gate) e da fase 2 das lentes que a exigem. Sem esses artefatos disponíveis em forma estável, o SDD não tem matéria-prima para operar.

A relação entre os dois é assimétrica: a pipeline macro modela o sistema; o SDD modela o trabalho sobre o sistema. Em termos de fluxo:

```
Briefing → Onda 0–1 → [Architecture Gate] → Onda 2–7 → [Stack Gate] → Onda 8 → [Pipeline SDD] → Código
```

O SDD começa após a Onda 8 ter consolidado Testes, Evolução, Analytics, Suporte e Static Code Quality (v1.23.0+) com tecnologias concretas. Nesse momento, todos os ADRs estruturais e tecnológicos estão travados, todas as **32 lentes** estão modeladas no nível necessário, e a pipeline macro entregou um sistema **descrito**. O que falta é executá-lo — e é isso que o SDD organiza.

**Princípio fundamental herdado da pipeline macro.** O SDD não preenche lacunas de modelagem. Quando a execução de uma fatia revela ambiguidade, contradição ou ausência em qualquer lente da pipeline macro, o SDD **expõe a lacuna e devolve para a onda correspondente**, em vez de resolvê-la localmente. A resolução local de lacunas de modelagem é o anti-padrão mais grave que o SDD pode cometer — equivale a tornar o SDD plano B do domínio mal-modelado, e produz, em poucos meses, divergência irrecuperável entre o sistema descrito e o sistema implementado.

Os artefatos de entrada que o SDD assume como pré-existentes são: Posicionamento e Requisitos consolidados (Lentes 24 e 2), modelo de domínio com bounded contexts nomeados (Lente 1), cenários BDD de comportamento (Lente 4), modelo de eventos e causalidade (Lente 11), modelo de sistemas com subsistemas técnicos identificados (Lente 22), modelo de integrações com contratos identificados (Lente 12), mapa de superfícies de cliente (Lente 31), modelo de times e ownership (Lente 27), estratégia de testes com ferramentas escolhidas (Lente 8), estratégia de release com pipelines por superfície (Lente 25), estratégia de observabilidade configurada (Lente 17), e ADRs dos dois Gates publicados na Lente 18 (Evolução). Lacuna em qualquer um deles é condição de bloqueio do SDD, não problema a contornar.

---

## 1. Consolidação de Substrato

A primeira etapa do SDD é **não-decisória**. Ela reúne, num único documento operacional, decisões que já foram tomadas distribuídamente entre lentes da pipeline macro, em formato consumível pelas etapas seguintes. Nenhuma decisão nova é feita aqui: se algo não estiver decidido em alguma lente, o SDD para e devolve para a onda correspondente.

A consolidação produz cinco artefatos amarrados num documento único:

**Mapa de subsistemas.** Lista nominal de todos os subsistemas técnicos do produto, extraída da Lente 22 e cruzada com a Lente 31. Cada subsistema declara: nome, responsabilidade primária, bounded contexts que contém ou serve, superfícies de cliente que materializa (quando aplicável), unidade de deploy, repositório ou pasta no monorepo, e ownership conforme Lente 27. Subsistemas típicos incluem backends por bounded context, clients web, clients mobile, extensões de browser, plugins, agentes autônomos, webhook receivers e serviços auxiliares de busca, fila ou cache. Agentes de IA são subsistemas de pleno direito quando têm ciclo de vida e ownership próprios — não são "feature dentro do backend".

**Matriz de contratos.** Tabela explícita de quem fala com quem, em qual protocolo, em qual versão. Cada linha da matriz é um contrato versionado, com produtor, consumidor (ou consumidores), protocolo (REST, GraphQL, gRPC, evento, schema de mensagem entre agentes, webhook), versão semântica atual, e link para a especificação do contrato (OpenAPI, GraphQL SDL, Protobuf, AsyncAPI, JSON Schema, conforme aplicável). Contratos são artefatos de spec de primeira classe — têm seu próprio versionamento, seu próprio CI de validação, sua própria política de breaking change.

**Mapa de superfícies operacional.** Recorte da Lente 31 focado no que afeta execução: quais superfícies existem, qual é o pipeline de release de cada uma (loja, code signing, notarização, review), qual é a janela de propagação de cada release (instantânea para web, dependente de loja para mobile, dependente de review para extensão), e qual é a política de versionamento mínimo suportado por superfície.

**Modelo de ownership.** Quem é responsável por cada subsistema e por cada contrato. A unidade de ownership pode ser time humano, indivíduo, ou agente de IA com supervisão declarada — em qualquer caso, ownership é nominal e auditável. Mudança em subsistema sem ownership claro é evento de bloqueio: devolve para Lente 27.

**Cardápio de políticas de fluxo entre subsistemas.** Esta é a única peça do substrato que é genuinamente nova em relação à pipeline macro — e mesmo assim é cardápio fechado, não decisão livre. As três políticas disponíveis são definidas na seção 6 deste documento. A consolidação apenas declara o cardápio como disponível; a escolha de qual política usar é feita fatia a fatia, no momento em que cada mudança coordenada é planejada.

**Regime de regressão graciosa.** Em projeto com subsistema único, o substrato colapsa naturalmente: mapa de subsistemas com uma entrada, matriz de contratos vazia ou contendo apenas contratos externos, mapa de superfícies com uma superfície, política de fluxo trivial. O vocabulário e a pipeline são os mesmos; a complexidade do substrato é proporcional à complexidade real do sistema. Não há "modo simples" e "modo complexo" — há um modelo único que escala.

---

## 2. Recorte de Entrega

O ponto de entrada operacional do SDD é o **Recorte de Entrega**: documento curto que abre o trabalho sobre uma fatia específica do produto. Ele não tem conteúdo original. É composto inteiramente por **referências âncora** aos artefatos da pipeline macro que essa entrega vai materializar.

Um Recorte de Entrega válido declara: subsistema em que a fatia vive (referência ao mapa de subsistemas), bounded contexts tocados (referência à Lente 1), cenários BDD que a fatia satisfaz (referências à Lente 4), eventos de domínio produzidos ou consumidos (referência à Lente 11), requisitos não-funcionais aplicáveis com SLOs específicos (referência à Lente 2), contratos consumidos ou produzidos com versão exata (referência à matriz de contratos), ADRs aplicáveis com identificadores estáveis (referência à Lente 18), e — quando aplicável — restrições de Privacy Engineering ativadas (referência à Lente 28) e ameaças do threat model que a fatia precisa endereçar (referência à Lente 16).

A regra estrutural é simples: **toda referência precisa apontar para artefato existente, com identificador estável, em local versionado.** Referência a "domínio em geral" ou "comportamento esperado" sem âncora específica indica que a pipeline macro não está pronta para receber essa fatia. Nesse caso, o SDD para e devolve para a onda correspondente.

Recorte de Entrega não é texto livre — é montagem disciplinada. A qualidade do Recorte é medida pela **completude das âncoras** (existe referência para cada decisão relevante?) e pela **estabilidade das âncoras** (os identificadores apontados continuam válidos quando a fatia for executada?). Recorte com âncoras instáveis é Recorte que vai precisar ser refeito; melhor detectar antes do trabalho começar.

---

## 3. Spec de Comportamento da Fatia

A spec de comportamento de uma fatia é uma **composição rastreável** de elementos já existentes na pipeline macro, não um documento original. Ela amarra à fatia o subconjunto específico de cenários BDD da Lente 4, invariantes da Lente 1, transições de estado da Lente 11, e SLOs da Lente 2 que essa fatia precisa preservar ou produzir.

A composição precisa atender a quatro propriedades:

**Rastreabilidade bidirecional.** Cada elemento da spec da fatia aponta para um elemento existente na pipeline macro, e cada elemento atingido na pipeline macro pelas fatias do trimestre é contável. Isso permite duas perguntas igualmente importantes: dado um cenário BDD, qual fatia o implementa? E dada uma fatia, quais cenários BDD ela cobre? Sem essa bidirecionalidade, a cobertura de implementação fica invisível e a pipeline macro vira documentação morta em poucos meses.

**Cobertura mensurável.** A pipeline macro tem uma quantidade finita de cenários BDD, invariantes e transições. As fatias em execução, somadas, deveriam progressivamente cobrir esse total. Cenários BDD não cobertos por nenhuma fatia em execução nem em backlog são sinal: ou a pipeline macro tem cenário desnecessário, ou existe trabalho não-planejado. Em qualquer caso, é informação acionável.

**Não-objetivos explícitos.** A spec da fatia declara também o que ela **não** faz, com referência aos cenários BDD que **outra** fatia cobre. Sem isso, fatias começam a se sobrepor silenciosamente e dois subsistemas implementam a mesma regra com pequenas divergências.

**Critérios de aceitação testáveis.** Cada elemento da spec mapeia para teste — e a regra do SDD genérico se aplica integralmente: se a spec mudar, os testes mudam primeiro; se um teste não rastreia até elemento da spec, ou o teste é supérfluo ou a spec está incompleta. Para a camada estocástica, ver seção 5 — testes determinísticos não bastam.

---

## 4. Decisões Locais da Fatia

Decisões arquiteturais globais foram travadas nos dois Gates e vivem na Lente 18. Decisões tecnológicas globais foram travadas no Stack Gate e também vivem na Lente 18. O que **não** estava decidido nesse nível, porque dependia da fatia, é decidido localmente: estrutura de pastas dentro do bounded context, contratos internos não-públicos entre módulos do subsistema, escolhas de biblioteca dentro da stack já escolhida, padrões de erro e logging, naming convention específico, esquema de migração local.

Tudo isso vive em **ADRs locais escopados à fatia ou ao subsistema**, com identificador estável e linkagem explícita aos ADRs globais que esses locais estão refinando. A regra estrutural é dura:

**ADR local pode refinar ADR global, nunca contradizê-lo.** Se uma decisão local exigir contradizer ADR global, isso é evento de **reabertura do Gate correspondente**, não decisão dentro do SDD. Mesma lógica do princípio fundamental da pipeline macro: SDD não preenche nem revisa lacunas de modelagem; expõe e devolve. Reabertura de Gate é cara e é deliberadamente cara — é dessa carestia que vem a disciplina dos Gates.

**ADR local é versionado junto com o código do subsistema.** Vive no repositório do subsistema, evolui com ele, é referenciado pelas fatias seguintes do mesmo subsistema. Não migra para a Lente 18 a menos que o aprendizado promova a decisão de local para global — caso em que segue o protocolo de adição à Lente 18 com revisão dos Gates afetados.

**Decisões locais têm escopo declarado.** Um ADR local pode valer para a fatia, para o subsistema, ou para um conjunto nomeado de subsistemas. Não há ADR local "ambiguamente compartilhado" — escopo indefinido é sinal de que a decisão pertence a outro nível e está mal-localizada.

---

## 5. Spec da Fronteira Estocástico/Determinístico

Esta seção trata da única novidade conceitual relevante do SDD para desenvolvimento com IA: o tratamento explícito da fronteira entre código determinístico e componentes estocásticos (LLMs, agentes, modelos de embedding, classificadores aprendidos). Para fatias que tocam IA — direta ou indiretamente — esta seção é obrigatória; para fatias puramente determinísticas, ela é dispensada.

O princípio arquitetural já está estabelecido na pipeline macro (Framework de Modelagem, camada meta, fronteira estocástico/determinístico): a camada estocástica produz **modelos estruturados validados por schema**; a camada determinística opera sobre esses modelos de forma pura e testável. O SDD operacionaliza essa fronteira em cinco artefatos:

**Contrato de saída da camada estocástica.** Schema formal (JSON Schema, Pydantic, Zod, Protobuf, conforme escolha de Lente 10) que define a estrutura exata do output esperado do componente estocástico. O schema é validado deterministicamente em runtime e bloqueia propagação de output malformado. Ausência de schema explícito é condição de bloqueio: significa que o componente estocástico está produzindo output não-estruturado consumido como se fosse estruturado, o que é a fonte mais comum de bugs silenciosos em sistemas com IA.

**Golden dataset.** Conjunto curado de pares (entrada, saída esperada ou propriedades esperadas da saída) que define o "comportamento aceitável" do componente estocástico. O dataset é versionado junto com a fatia, evolui com ela, e é consumido tanto pelos evals do CI quanto pela documentação de comportamento da camada estocástica. A definição de "saída esperada" pode ser exata (quando há resposta canônica) ou baseada em propriedades (quando há legítima variabilidade aceitável) — a forma é declarada por entrada do dataset.

**Suite de evals no CI.** Bateria automatizada que executa o componente estocástico contra o golden dataset e mede taxa de conformidade. Diferentemente de testes determinísticos, evals admitem flutuação estatística — a métrica é "taxa de aprovação acima do limiar X" e não "todos passam". O limiar é declarado explicitamente, com justificativa, e é critério de DoD da fatia (ver seção 12). Mudança de prompt, mudança de modelo, mudança de RAG ou mudança de fine-tuning são eventos que disparam re-execução completa da suite.

**Benchmark de modelo e playbook de decisão (v1.59.0+).** Quando há mais de um modelo-candidato para uma função estocástica, a escolha deixa de ser heurística: o operador fornece os candidatos (`candidate_models[]` na task), o `impl-eval-executor` roda o MESMO golden dataset sobre cada um, ranqueia por evidência (Bradley-Terry/Elo) e registra a decisão — human-gated — num **model-playbook** append-only (`sdd/model-playbook.md`). O playbook é consultado por `task_fingerprint` em tarefas futuras semelhantes, dando lastro empírico à escolha de modelo do `sdd-stochastic`, da Lente 21 e do Stack Gate. Distinto do multi-judge (que agrega N juízes sobre uma saída para reduzir viés); aqui são N modelos-candidatos ranqueados entre si. Contrato: `schemas/quality/model-selection-playbook-schema.md`.

**Guardrails de runtime.** Mecanismos que falham explicitamente em produção quando o output do componente estocástico viola o schema, excede limites de custo, ou cai abaixo de limiar de confiança declarado. Guardrails são código determinístico que protege a fronteira; são testados como código determinístico. A política de degradação (o que o sistema faz quando o guardrail dispara: degradar, fallback para versão anterior, errar para o usuário, fila para revisão humana) é declarada explicitamente e é parte do contrato de comportamento da fatia.

**Plano de degradação.** Para cada componente estocástico, declara-se: o que acontece quando o modelo está indisponível, quando está acima do limite de custo, quando está produzindo output abaixo do limiar aceitável, quando o provedor de LLM está com latência elevada. O plano referencia diretamente a Lente 16 (Riscos) e a Lente 21 (Harness Engineering). Fatia que toca IA sem plano de degradação é fatia incompleta.

**Sobre rastreabilidade.** O SDD genérico estabelece que cada teste rastreia até elemento da spec; aqui, **cada eval rastreia até elemento do golden dataset, e cada elemento do golden dataset rastreia até cenário BDD ou invariante** da pipeline macro. Essa cadeia mantém a propriedade central do SDD — testes (e evals) como tradução executável da spec — atravessando a fronteira estocástica sem quebrar a rastreabilidade.

---

## 6. Política de Fluxo entre Subsistemas

Mudança que afeta múltiplos subsistemas não vira fatia única atravessando subsistemas. Vira **mudança coordenada**: alteração de contrato (artefato versionado próprio) somada a fatias internas a cada subsistema afetado, organizadas segundo uma das três políticas do cardápio. A política aplicável é decidida no momento em que a mudança é planejada — não há política única para o produto inteiro. O cardápio é fechado:

**Contract-first sequencial.** O contrato é alterado primeiro (com versionamento explícito). A fatia interna ao subsistema produtor é executada, mergeada e implantada. Apenas depois, a fatia interna ao subsistema consumidor é executada contra o contrato real já em produção. Adequada para mudanças onde o consumidor genuinamente depende do produtor estar pronto, e onde o tempo de espera do consumidor é aceitável. É a política mais conservadora: zero risco de divergência, zero necessidade de mock, ordem clara, sem big-bang merge.

**Contract-first paralelo com mock.** O contrato é alterado primeiro. A fatia interna ao produtor e a fatia interna ao consumidor são abertas em paralelo. O consumidor trabalha contra um mock derivado automaticamente do contrato (geração via OpenAPI, GraphQL, Protobuf, conforme protocolo). A integração real vira fatia separada, executada quando ambos os lados estão prontos. Adequada quando há paralelismo de times ou de agentes que paga o custo de manter o mock fiel ao contrato. Exige disciplina: mock que diverge do contrato é fonte de bug surpresa na integração.

**Expand-contract coordenado.** Aplicável a mudanças em contrato existente que precisam ser feitas em produtor e consumidores simultaneamente. O produtor é alterado primeiro para aceitar **simultaneamente** versão antiga e nova do contrato. Cada consumidor migra independentemente, em fatias próprias, no seu próprio ritmo. Quando todos os consumidores migraram e a telemetria confirma que a versão antiga não tem mais tráfego, o produtor remove o suporte à versão antiga em uma fatia final de cleanup. É a política mais cara em número de fatias e em tempo total, e a única segura para breaking change em sistemas onde múltiplos consumidores estão em produção.

**Critério de escolha entre políticas.** Mudança nova onde consumidor pode esperar: sequencial. Mudança nova com paralelismo de times disponível: paralelo com mock. Mudança em contrato existente com consumidores em produção: expand-contract, sem exceção. Tentar atalho em expand-contract é a fonte mais comum de incidente em sistemas distribuídos maduros.

**Declaração da política.** Toda mudança coordenada declara explicitamente, no momento da abertura, qual das três políticas está usando, e essa declaração é parte do plano de implementação (seção 7). Mudança sem política declarada é mudança que vai virar incidente.

---

## 7. Plano de Implementação

O plano de implementação herda integralmente os princípios do SDD genérico — quebra em fatias verticais entregáveis dentro do subsistema, sequenciamento com riscos identificados, spike separado de fatia de entrega, definition of done explícito por fatia — adaptados para o substrato consolidado.

**Fatias são internas a um subsistema.** Uma fatia que tocaria dois subsistemas é decomposta em (mudança de contrato + N fatias internas a N subsistemas) coordenadas por uma das três políticas de fluxo da seção 6. Fatia "ponta-a-ponta atravessando subsistemas" é sinal de fatia mal-recortada — produz coordenação cross-team implícita, contratos não-versionados, e quebra a propriedade de "mergeable sozinha sem quebrar nada".

**Fatia precisa ser mergeável sozinha.** Critério inalterado do SDD genérico, agora com escopo claro: mergeável dentro do seu subsistema sem quebrar o subsistema, sem quebrar contratos publicados, e sem deixar a base em estado inconsistente. Fatia que viola contrato publicado é fatia que precisa ser precedida por mudança de contrato (que é fatia separada, com sua própria política).

**Spike é código descartável para reduzir incerteza.** Distinção crítica: spike não é fatia de entrega. Confundir os dois é a fonte de metade dos atrasos. Spike termina em decisão (de seguir, de mudar de abordagem, de reabrir alguma lente da pipeline macro) e em ADR local; nunca em código mergeado em main. Spike vira ADR; ADR vira fatia; fatia vira código.

**Sequenciamento e riscos.** Para cada fatia, declara-se ordem em relação a outras fatias do mesmo subsistema, dependências de mudança de contrato, dependências de fatias em outros subsistemas, e incógnitas técnicas que merecem spike antes. Política de fluxo entre subsistemas é declarada quando a fatia faz parte de mudança coordenada.

**Plano não vira Gantt.** Mantém-se a regra do SDD genérico: no momento que vira datas firmes em vez de sequência + riscos, para de ser atualizado e vira teatro.

---

## 8. Tasks

Decomposição de cada fatia em unidades que cabem numa sessão de foco humano ou num contexto de agente de IA. Os princípios universais do SDD genérico se aplicam integralmente:

Toda task cita explicitamente a parte da spec que endereça — link ou âncora no topo. Sem isso, vira "mexer no arquivo X" e perde rastreabilidade.

Toda task tem critério de aceitação local: testes específicos passam, invariantes da spec continuam valendo, evals da camada estocástica (quando aplicável) acima do limiar. Não é estimativa de tempo; é condição de saída.

Toda task é pequena o bastante para falhar barato. Task que não der certo em meio dia é jogada fora e replanejada sem trauma. Task de uma semana acumula sunk cost e vira zumbi no board.

**Adaptação para agentes de IA no loop.** Quando o executor é agente, o tamanho ideal de task encolhe ainda mais e o contrato fica mais apertado: spec da task referenciando spec da fatia, ambiente reproduzível declarado, critério de aceitação automatizável, política de degradação se o agente não conseguir concluir (parar e pedir revisão humana, não improvisar). A camada de planning ganha peso porque o executor é mais barato mas menos capaz de improvisar — economia em planejamento se paga com sobra em qualidade de execução.

---

## 9. Geração de Testes a partir da Spec

Antes do código de produção. Os testes são a tradução executável da spec da fatia. A regra de rastreabilidade bidirecional vale integralmente: se a spec mudar, os testes mudam primeiro; se um teste não rastreia até elemento da spec, ou o teste é supérfluo ou a spec está incompleta.

**Para a camada determinística**, testes seguem a tradição madura: unidade, integração, contrato (validação que produtor e consumidor honram o contrato versionado), end-to-end dentro do subsistema, property-based onde aplicável, fuzzing onde aplicável. Ferramentas concretas estão definidas na fase 2 da Lente 8.

**Para a camada estocástica**, ver seção 5: a tradução executável da spec é o golden dataset + suite de evals, não testes determinísticos. Tentar escrever teste determinístico para output de LLM é o erro mais comum em times entrando em desenvolvimento com IA — produz testes flaky que são silenciados ou removidos, e o sistema fica sem cobertura real da camada estocástica.

**Testes de contrato são especiais.** Eles validam que produtor e consumidores honram o contrato versionado declarado na matriz de contratos. Em mudança coordenada via política expand-contract, testes de contrato precisam validar **simultaneamente** versão antiga e nova durante a janela de coexistência. São o mecanismo que torna expand-contract executável com confiança.

---

## 10. Implementação

Aqui sim, código. Os ganhos de produtividade com agentes de IA aparecem aqui — porque spec + plano + testes (e evals, quando aplicável) formam contrato apertado o suficiente para deixar o agente trabalhar sem virar telefone-sem-fio.

A implementação respeita as fronteiras estabelecidas: fatia mexe no seu subsistema, não atravessa para outros; mudanças em contrato seguem a política declarada; ADRs locais são escritos quando decisões de implementação produzem decisão durável. Sem as etapas anteriores, a implementação é só código rápido a ser reescrito rápido.

**Ciclo de vida e evidência (v1.58.0+).** A task tem um `status` canônico com escritor único (o `impl-orchestrator`): `pending → in_progress → done`, com `blocked` + `blocked_reason` persistido em qualquer parada — os estados de falha antes efêmeros (eval, devops, stack, divergência de lente) agora vivem em disco. Antes de despachar, o orquestrador honra o gate de bug crítico do subsistema (bug-log regra 4, antes sem enforcer). O executor **roda** a validação e persiste `validation_evidence` no task file; o `impl-reviewer` — que não roda testes — lê essa evidência e grava seu veredito num relatório ancorado (`reviews/impl/{task-id}.md`, schema próprio, como spec-review/wave-review/qa-report); veredito `requer_correcao` devolve a task ao ciclo com os itens de correção. O planejamento de tasks emite os edges `depends_on` para a ordenação topológica ser graph-first.

---

## 11. Verificação contra Spec

Verificação não é apenas "os testes passam". É a pergunta mais ampla: a spec ainda descreve o sistema?

**Verificação atravessa múltiplos níveis.** Verifica-se contra Spec de Comportamento da Fatia (cenários BDD passam, invariantes preservados, SLOs respeitados), contra Decisões Locais (estrutura implementada bate com ADR local), contra Spec da Fronteira Estocástico/Determinístico quando aplicável (evals acima do limiar, guardrails ativos, plano de degradação testável), e contra Contratos (testes de contrato verde para todas as versões em coexistência).

**Diferenças entre spec e comportamento real são bugs.** São bugs de spec ou bugs de código — ambos contam, ambos exigem correção. Diferença crônica indica que ou a spec está desatualizada (caso em que se atualiza a spec, e potencialmente devolve para a onda correspondente da pipeline macro) ou o código está errado (caso em que se corrige o código).

**Property-based testing, fuzzing e — quando aplicável — verificação formal entram aqui** para a camada determinística. Para a camada estocástica, a contraparte é a expansão contínua do golden dataset com casos descobertos em produção via telemetria.

**A evidência de "os testes passam" é ancorada, não declarada (v1.58.0+).** Para o determinístico, é o `validation_evidence.result: passed` que o executor gravou no task file; para o estocástico, é o eval-report ancorado no Brain (`reviews/evals/{run-id}.md`, com pointer ao run completo no App). O revisor lê a evidência registrada — não reexecuta —, e o ciclo de QA promove um bug `fixed → verified` só ao re-executar o teste de regressão dele.

---

## 12. Definition of Done estendido

DoD não é checklist genérico; é checklist **derivado das lentes que a fatia ativa**. Fatia que toca PII ativa Lente 28; fatia em superfície regulada ativa Lente 20; fatia em componente estocástico ativa Lente 21. O DoD da fatia é a união dos critérios das lentes ativadas, mais os critérios universais.

**Critérios universais (toda fatia):** testes derivados da spec passam; spec atualizada se algo mudou no caminho; ADRs locais escritos e linkados aos globais; telemetria no lugar conforme Lente 17, com SLOs da Lente 2 dentro do envelope declarado; plano de rollback declarado conforme estratégia de release da Lente 25; cobertura de cenários BDD da Lente 4 atualizada na rastreabilidade.

**Critérios condicionais por lente ativada.** Fatia que toca PII: Privacy Engineering revisada conforme Lente 28; consentimento, propósito, minimização e direitos do titular endereçados. Fatia em superfície com release não-instantâneo (mobile via loja, extensão via Chrome Web Store, plugin com review): coordenação de release validada conforme Lente 25; janela de coexistência entre versões declarada. Fatia que toca componente estocástico: evals acima do limiar declarado; golden dataset versionado; guardrails de runtime ativos; plano de degradação testável. Fatia em mudança coordenada cross-subsistema: política de fluxo declarada; testes de contrato verdes; cleanup planejado quando aplicável (caso expand-contract).

**Critério de fechamento da mudança coordenada.** Quando a fatia é parte de mudança coordenada, existe um DoD adicional **da mudança inteira** (não apenas da fatia individual): todos os subsistemas afetados em estado consistente; contrato estável na nova versão; integração validada em ambiente de produção ou equivalente; em expand-contract, cleanup da versão antiga executado. Mudança coordenada cuja fatia individual está pronta mas cujo DoD agregado não fechou é mudança em estado intermediário — visível, telemetrada, e com plano de fechamento.

---

## 13. Evolução Bidirecional

A evolução de spec opera em dois loops aninhados. O loop interno do SDD: mudança de requisito vira PR na spec da fatia antes de PR no código. O loop externo entre SDD e pipeline macro: mudança que excede a fatia vira PR na lente correspondente da pipeline macro, antes de qualquer PR em fatia.

**Direção SDD → Pipeline Macro.** Quando a execução de uma fatia revela que uma lente da pipeline macro está incompleta, contraditória, ou desatualizada, o SDD para essa fatia, abre PR na lente afetada, e retoma a fatia depois que a lente está estável. Ignorar essa direção produz, em poucos meses, divergência irrecuperável: a pipeline macro descreve um sistema, o código implementa outro, e ninguém consegue dizer qual é o canônico.

**Direção Pipeline Macro → SDD.** Quando uma lente da pipeline macro evolui (correção de cenário BDD, novo invariante de domínio, mudança de requisito não-funcional, novo ADR) ou quando um Gate é reaberto, fatias em execução afetadas precisam ser reavaliadas. O critério de paralisação é direto: se a evolução invalida a Spec de Comportamento da fatia ou as Decisões Locais da fatia, a fatia para e é reaberta sob a regra nova. Se a evolução é compatível com a fatia em execução (adição de cenário BDD que será coberto por fatia futura, ADR local não-conflitante), a fatia segue sob a regra antiga e a evolução vira input para o próximo Recorte.

**Reabertura de Gate.** Reabertura é evento sério, registrado em ADR de revisão na Lente 18, com análise de impacto retroativa nas ondas afetadas. Não é proibida, mas é cara — é dessa carestia que vem a disciplina dos Gates. SDD nunca decide reabertura de Gate; SDD detecta a necessidade e devolve para o Gate, que reabre conforme processo da pipeline macro.

---

## 14. Hierarquia de Estabilidade

Em ordem do mais estável para o mais volátil:

```
Pipeline Macro (Lentes + ADRs dos Gates)
    ↓
Substrato Consolidado (mapa de subsistemas + matriz de contratos + cardápio de políticas)
    ↓
Recorte de Entrega
    ↓
Spec de Comportamento da Fatia
    ↓
Decisões Locais da Fatia
    ↓
Spec da Fronteira Estocástico/Determinístico (quando aplicável)
    ↓
Plano de Implementação
    ↓
Fatias
    ↓
Tasks
    ↓
Testes / Evals
    ↓
Código
    ↓
Commits
```

Cada nível referencia o de cima. Cada nível pode disparar revisão do de cima quando a realidade contradiz o que estava escrito — mas a revisão é explícita, com PR, no nível certo. Revisão silenciosa é divergência futura.

**O que cada nível pode reabrir acima.** Tasks reabrem fatias quando se descobre que a fatia foi mal-decomposta. Fatias reabrem o plano de implementação quando dependências mudam. Plano reabre Spec de Comportamento quando a execução revela ambiguidade na spec. Spec de Comportamento reabre o Recorte quando a composição de âncoras se mostra inconsistente. Recorte reabre o Substrato quando o mapa de subsistemas não comporta a entrega. Substrato devolve para a Pipeline Macro — Substrato não decide nada, então qualquer reabertura nele é, na verdade, reabertura da lente que ele consolidou. Pipeline Macro reabre Gates conforme seu próprio protocolo.

---

## 15. O Loop, não a Linha Reta

O desenho da hierarquia parece cascata, mas a operação é dois loops apertados, aninhados. O loop interno do SDD: Recorte → Spec da Fatia → Decisões Locais → Plano → Fatias → Tasks → Testes → Código → descoberta → volta ao nível certo. O loop externo entre SDD e pipeline macro: descoberta no SDD → revisão de lente → atualização da pipeline macro → propagação para fatias afetadas.

A diferença em relação a desenvolvimento "normal" é que a pipeline macro é sempre o ponto de entrada autoritativo, nunca o código — e o substrato é sempre derivado da pipeline macro, nunca o contrário. O loop existe para corrigir descoberta nova; não existe para legitimar atalho.

---

## 16. Armadilhas Recorrentes

**SDD virar plano B do domínio mal-modelado.** A mais grave. SDD começa a "resolver" no contrato local da fatia ambiguidades que pertencem ao domínio. Em três meses, o sistema implementado tem regras que não estão em nenhuma lente da pipeline macro, e a pipeline macro descreve regras que ninguém implementou. Sintoma precoce: Recorte com âncoras vagas ou inexistentes sendo aceito mesmo assim.

**ADR local revisar ADR global silenciosamente.** Decisão local que, na prática, contradiz ADR global, sem reabrir o Gate correspondente. Sintoma: subsistema com comportamento divergente do declarado nos ADRs globais, justificado por "necessidade local". Correção: toda contradição entre ADR local e global é evento de reabertura, sem exceção.

**Fatia atravessando subsistemas.** Fatia "vertical ponta-a-ponta" que toca dois ou mais subsistemas sem mediação de contrato versionado. Sintoma: PR único que mexe em múltiplos repositórios ou pastas de subsistemas distintos. Correção: decompor em mudança de contrato + N fatias internas com política de fluxo declarada.

**Mudança coordenada sem política declarada.** Fatia que altera contrato sem declarar se está usando sequencial, paralelo com mock, ou expand-contract. Sintoma: incidente de integração quando um lado é deployado sem o outro estar pronto. Correção: política declarada é parte obrigatória do plano de implementação.

**Tratar evals como testes determinísticos.** Esperar que evals passem em 100% como testes unitários, ou — pior — escrever testes determinísticos para output de LLM. Sintoma: testes flaky que são silenciados, ou suite de evals abandonada. Correção: evals têm limiar declarado abaixo de 100%, com justificativa; testes determinísticos cobrem schema de saída e guardrails, não conteúdo do output.

**Golden dataset desatualizado.** Dataset que reflete comportamento esperado de seis meses atrás, enquanto o produto evoluiu. Sintoma: evals passam, produção tem regressão. Correção: golden dataset é atualizado a cada fatia que toca o componente estocástico, e expandido com casos descobertos em produção via telemetria.

**Falta de plano de degradação para componente estocástico.** Fatia que toca IA sem declarar o que acontece quando o modelo está indisponível, caro, ou com qualidade abaixo do limiar. Sintoma: incidente em que provedor de LLM cai e o produto inteiro para. Correção: plano de degradação é parte obrigatória da Spec da Fronteira Estocástico/Determinístico.

**Fatia em superfície sem coordenação de release.** Fatia que assume release instantâneo em superfície que tem janela de propagação (mobile, extensão, plugin). Sintoma: usuários em versão antiga da superfície consumindo contrato novo, ou vice-versa. Correção: política de versionamento mínimo suportado declarada na Consolidação de Substrato e respeitada por toda fatia.

**Tasks sem âncora na spec.** Em três sprints ninguém sabe por que aquela task existe. Rastreabilidade não é burocracia, é o que permite deletar trabalho com confiança.

**Pular planning "porque é simples".** Significa que a complexidade vai aparecer durante a execução, sem ninguém ter decidido como tratá-la, e vai ser decidida no calor.

**Plano virar Gantt.** No momento que vira datas firmes em vez de sequência + riscos, para de ser atualizado e vira teatro.

**Spec depois do código para "documentar".** Não é SDD, é arqueologia. Spec que não foi escrita antes do código não tem autoridade sobre o código — descreve o que o código faz, não o que ele deveria fazer, e os dois divergem em silêncio.

**Loop bidirecional ignorado.** Descoberta no SDD que pertence a uma lente é "corrigida" localmente em vez de devolvida para a lente. É a versão sutil do plano B do domínio mal-modelado: cada correção local é pequena, mas a soma delas é divergência crônica.

---

## 17. Ecossistema de execução

Esta pipeline é desenhada para um ecossistema cujo objetivo é desenvolver, com IA, qualquer tipo de aplicação a partir de um briefing completo processado pela pipeline macro. As decisões estruturais refletem essa intenção:

A separação entre pipeline macro (modelagem) e Pipeline SDD (execução) permite que a primeira seja conduzida por humanos com apoio de IA — porque exige julgamento estratégico denso — enquanto a segunda pode ser conduzida por agentes de IA com supervisão humana — porque opera sob contratos apertados estabelecidos pela primeira.

O substrato consolidado é o ponto de transferência entre os dois regimes. Tudo acima dele exige pipeline macro estável; tudo abaixo dele opera sob contratos derivados. Agentes de IA podem ser executores de fatias inteiras quando o substrato está bem-formado; agentes de IA podem ser subsistemas de pleno direito quando o ecossistema os trata como tal, com ownership, contratos e ciclo de vida próprios.

A fronteira estocástico/determinístico tratada como princípio arquitetural — e não como detalhe técnico — é o que permite que sistemas com IA sejam verificáveis. Sem essa fronteira, evals viram teatro, guardrails viram opcional, e o sistema acumula dívida de comportamento estocástico não-rastreado. Com essa fronteira disciplinada, sistemas com IA têm a mesma rastreabilidade spec → teste → código que sistemas determinísticos sempre tiveram, sem fingir que LLM é função pura.

A pipeline é uma disciplina, não um dogma. Mas é uma disciplina que, quando seguida, produz sistemas onde estratégia, risco, forma, conteúdo, matéria e execução estão coerentes entre si — incluindo os componentes estocásticos, que ganham o mesmo tratamento de primeira classe que código determinístico recebe há décadas.

## 18. Verdade Empírica Transversal no SDD (v1.52.0+)

Quando o projeto materializou e canonizou substratos transversais — `core/security/` (medidas P0/P1 por domínio), `core/system-planes/` (contratos de fronteira e failure modes dos planes), `core/data-vision/` (contratos de sinal e postura de dados), `core/harness/` (contratos empíricos dos agentes) —, essa verdade empírica é **consumida no tempo de spec**, não apenas no review de implementação.

Até então, essas medidas só entravam na pipeline no reviewer de implementação (os fidelity gaps), depois do código escrito. A spec que o humano aprovava e o executor implementava era cega à postura de segurança obrigatória, aos failure modes do plane e aos contratos de sinal — uma inversão do princípio spec-driven (a fonte da verdade antes do código). A partir de v1.52.0, a fatia que toca uma superfície sensível, de fronteira, de dados ou agêntica **lifta** as medidas do substrato canonizado para dentro dos seus `acceptance_criteria`, invariantes e DoD, registrando-as no bloco `transversal_bindings` da slice-spec.

O lift é **derivado, não decisório**: formaliza a exigência que o substrato canonizado já decidiu — não reabre a modelagem. Em divergência, o `core/` prevalece (o briefing carrega a narrativa, o `core/` carrega o lastro empírico validado). É a mesma disciplina que a art-direction canonizada já impõe ao front-end (`frontend_profile`), estendida às quatro superfícies transversais não-design. `core/architecture-vision/` fica de fora: é `non_binding_upstream` (precedência invertida — insumo qualificado, nunca contrato).

A operação é opt-in e graph-first: sem o substrato canonizado, o passo é no-op; a resolução é sempre pelo grafo (`node_index` + `pointed_from_briefing`), nunca por varredura de `core/`. O resultado é que a fatia chega à implementação com a postura de segurança, os failure modes e os contratos de sinal já escritos como critérios verificáveis — e o fidelity gap do reviewer deixa de ser a primeira vez que essa verdade aparece.

**(v1.57.0+) Entrega (devops).** A postura de entrega canonizada em `core/devops/` — invariantes como build-once-promote-many, credenciais efêmeras via OIDC, segredo por referência, zero ClickOps e rollback — também entra no tempo de spec, mas por um caminho próprio: a fatia que materializa artefato de entrega (IaC, pipeline de CI/CD, configuração de ambiente, container, runbook) declara `devops_required: true` e preenche o bloco `devops_outline` (§11 da slice-spec) com os `verification_gates` do ladder de validação, em vez de um sub-bloco de `transversal_bindings`. Era o único substrato transversal sem passo de derivação no gerador de spec até v1.56.0 — a postura de entrega só aparecia no impl-time; agora o `spec-reviewer` cobra o flag omitido (finding `transversal_binding_gap`, categoria devops).

**(v1.57.0+) Verdade empírica genérica.** Além dos substratos com designer transversal nomeado, o projeto pode ter canonizado **prova empírica genérica** via `/empirical` + `/canonize` — pastas `core/{tema}/` de tópico `empirical_proof` ou `freeform`, carregando seletores validados, payloads de API reais, limites e fluxos provados em campo. Essa verdade também é liftada no tempo de spec, registrada no sub-bloco `transversal_bindings.empirical[]`, com uma disciplina de proveniência em duas rotas: a rota primária é a **provenance de lente** (a lente ancorada na fatia já roteou a verdade ao formalizar — respeita a camada de modelagem); a rota complementar é o **empirical_anchor** da seção de briefing em escopo. Quando só a segunda rota encontra o substrato — a lente competente nunca o roteou —, é sinal de possível lacuna de modelagem, registrado como warning e nunca resolvido na spec (P3/P8). Ficam de fora, por design: `architecture_vision` (non_binding_upstream), `design_system` (derivado), os tribunais (materialização imutável), `product_vision` (destilado no briefing, cuja linguagem ubíqua pertence à Lente 1) e `_strategic/` (fora do grafo). O `spec-reviewer` cobra a ausência com o finding `empirical_binding_gap` (severidade proporcional à contradição objetiva).

## 19. Conteúdo Escrito no SDD (v1.54.0+)

Todo produto demanda conteúdo escrito — qualquer artefato cujo valor primário é o **texto**, lido por um humano ou por um modelo. E-mails transacionais e mensagens de erro; o system prompt e as descrições de tools dos agentes-do-produto; o prompt do guardrail estocástico que julga pela semântica; as âncoras de nota de uma rubrica de judge; as descrições de campo de um structured output ou de um contrato OpenAPI; os termos de uso e a política de privacidade; as macros de suporte. Cada projeto acrescenta os seus, que nenhuma lista prévia antecipa.

Até v1.53.0 essa autoria era acionada apenas por detecção de superfície **dentro do executor**: a fatia chegava à implementação sem saber que peças de texto demandava, e o que ninguém detectava, ninguém escrevia. A partir de v1.54.0, a fatia que toca superfície de conteúdo escrito carrega a **decupagem** no bloco `content_profile` da slice-spec — cada peça com sua família, sua fonte de substância, seu dono de autoria e sua sensibilidade. Quando a Lente 29 produziu um `content_surface_inventory` aprovado pelo operador, o profile **lifta** dele; quando não, a decupagem acontece por detecção de superfície no tempo de spec.

O profile é **derivado, não decisório** — formaliza a exigência de autoria que a modelagem já decidiu, sem escolher o que o produto diz — e **não escreve o texto**: a materialização é da implementação, sob o `content-writing-protocol` (a mesma doutrina que separa `evaluation_outline` de evals executáveis). Territórios sensíveis carregam o gate do operador: todo conteúdo legal exige aprovação humana explícita e disclaimer de que o rascunho não é aconselhamento jurídico — o plugin rascunha, nunca publica. A operação é opt-in e graph-first: fatia que não toca conteúdo escrito é no-op; a resolução da substância é sempre pelo grafo.

O resultado é que a peça de texto deixa de ser descoberta tarde, quando alguém repara que o e-mail não tem corpo ou que o prompt do agente nunca foi escrito. A fatia chega à implementação sabendo o que precisa ser escrito, de onde tirar a substância, e quem assina.
