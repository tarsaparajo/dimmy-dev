---
name: agent-evaluation-protocol
description: "Skill protocolar canonica (v1.21.0+) da disciplina Agent Evaluation — Eval-Driven Development (EDD), Verifiability-First Engineering, 4 dimensoes ortogonais, 3 modos de julgamento, golden datasets, evaluators por architectural pattern, HITL eval, adversarial. Consumida internamente por impl-eval-executor, lens-21-harness, lens-08-tests, lens-17-observability, impl-orchestrator. NAO invocavel diretamente. Preserva vocabulario taxonomico canonico integral."
non_user_invocable: true
protocol_skill_role: internal_canonical_reference
---

# Skill Protocolar — Agent Evaluation Protocol (EDD)

**Tipo:** Skill protocolar interna, nao invocavel diretamente.
**Consumidores primarios:** `impl-eval-executor` (agente de implementacao), `lens-21-harness` (modelagem das diretrizes), `lens-08-tests` (mocks para componentes estocasticos), `lens-17-observability` (sub-item evaluation).
**Consumidores secundarios:** `impl-orchestrator` (sequencia TDD->EDD), `sdd-slice` (declara evaluation_required), `sdd-planner` (propaga flags para tasks), `wave-reviewer`, `spec-reviewer`.
**Companheiras:** `skills/harness-9-dimensions/SKILL.md` (sub-item Observability.evals), `skills/harness-integration-planes/SKILL.md` (Plane ⑩).

---

## 1. Filosofia canonica

Validar um **agente** e categoricamente distinto de validar uma chamada unica de modelo de linguagem. Numa chamada unica o objeto avaliavel e o par `input -> output` e o criterio de sucesso reduz-se a qualidade do texto final. Num **agente** — sistema multi-step que toma decisoes, invoca ferramentas, mantem estado, eventualmente delega a subagentes ou pausa para aprovacao humana — o objeto avaliavel e a **trajetoria inteira** da execucao, e o criterio de sucesso passa a ser **multi-dimensional**:

- O output final pode estar correto enquanto a trajetoria ate ele esteve errada (ferramenta indevida foi chamada e o agente foi salvo por sorte, custo dez vezes maior que necessario, loop so interrompido por timeout).
- Inversamente, a trajetoria pode estar correta enquanto o output final falha (passos certos, sintese pobre).

A consequencia e que a literatura tecnica consolidou um vocabulario proprio — **Agent Evaluation** ou **Agent Validation** — cuja unidade basica de analise e a **trajectory** (sinonimos canonicos: *execution trace*, *run tree*), e cujas praticas formam disciplina paralela mas distinta da avaliacao tradicional de modelos.

A leitura mais profunda desse deslocamento, formalizada sob o nome **Verifiability-First Engineering**, e que evaluation deixa de ser benchmark post-hoc executado em laboratorio e passa a ser **componente runtime do harness** — uma das dimensoes operacionais externalizadas que constituem o sistema agentic. Tres consequencias doutrinarias diretas:

1. **Evaluation precisa ser desenhada antes da implementacao do agente, nao depois** — daí o termo **Eval-Driven Development (EDD)**, analogo direto a TDD para sistemas deterministicos.
2. **Evaluators precisam ser inspecionaveis, versionaveis, governaveis e auditaveis** como qualquer outro artefato de codigo — nao scripts ad hoc descartaveis.
3. **O ciclo offline (CI/CD) e o ciclo online (producao) precisam estar acoplados por um enrichment loop** que faz traces de producao interessantes virarem casos de teste offline, fechando o circuito que separa projetos agentic robustos de "demos que funcionam no notebook".

---

## 2. Tres argumentos canonicos que forcam esta disciplina

1. **Trajetoria errada com output correto, e vice-versa.** Em sistemas multi-step, output e processo sao variaveis independentes; validar uma sem a outra ignora metade da superficie de risco. Um agente que chega a resposta certa por caminho errado e divida tecnica nao-paga: na proxima entrada ligeiramente diferente, o caminho errado leva a output errado, e o sistema falha em producao sem aviso previo.

2. **Estocasticidade exige amostragem estatistica, nao assertEqual.** Modelos de linguagem sao funcoes estatisticas; mesma entrada produz outputs ligeiramente diferentes entre execucoes, e o criterio de sucesso precisa ser **distribucional** (passa em N de M tentativas, qualidade media acima de threshold) e nao binario. Isso obriga eval suites a rodar com seeds controladas quando possivel, replicacoes multiplas quando nao, e metricas agregadas em vez de assertions individuais.

3. **Custo e latencia sao parte do contrato, nao detalhe operacional.** Um agente que produz respostas corretas mas custa USD 10 por sessao e inviavel para SaaS de massa; um agente que demora 30 segundos nao cabe em UX conversacional. Por isso **Operational Metrics** e dimensao de avaliacao de primeira classe, nao preocupacao secundaria.

---

## 3. As quatro Dimensoes Canonicas de Agent Evaluation

A literatura tecnica consolidou quatro **dimensoes ortogonais** que precisam ser avaliadas em paralelo, cada uma com evaluators proprios. Em pipelines maduros, as quatro rodam simultaneamente sobre cada exemplo do golden dataset, e a *passing rate* agregada e a **intersecao** — precisa passar nas quatro. Reprovar em uma e considerado regression mesmo se as outras tres passem.

### 3.1 Trajectory Correctness

A sequencia de nos, decisoes e transicoes do agente esta correta? A unidade de comparacao e a trajetoria capturada (sequencia ordenada de acoes, decisoes condicionais, invocacoes, retornos) contra uma **golden trajectory** curada.

**Quatro modos canonicos de matching:**

- **Strict / Exact Match** — sequencia identica a golden, passo a passo. Util quando ha um caminho unico correto; brittle quando o agente tem variantes semanticas equivalentes.
- **Unordered Match** — mesmos nos invocados, ordem livre. Util para agentes nao-deterministicos com paralelismo legitimo.
- **Superset Match** — golden e subconjunto da trajetoria observada (agente fez tudo da golden mais alguns passos extras). Tolerante a passos extras justificaveis sem perder cobertura minima.
- **Subset Match** — trajetoria observada e subconjunto da golden (agente fez menos passos). Tolerante a podas validas quando agente fica mais eficiente.

Quando nenhum dos quatro modos deterministicos e apropriado — frequente em agentes com criatividade legitima — usa-se **trajectory LLM-as-a-Judge**: um juiz LLM avalia se a trajetoria observada e a golden atingem o mesmo objetivo com qualidade equivalente, mesmo seguindo caminhos sintaticamente diferentes.

### 3.2 Tool-Call Correctness

As ferramentas certas foram invocadas, na ordem certa, com os argumentos certos? Decompoe-se em tres sub-criterios canonicos:

- **Tool Selection** — qual ferramenta foi escolhida? Compara contra schema esperado. Metricas: *precision* (das chamadas feitas, quantas eram apropriadas), *recall* (das chamadas necessarias, quantas foram feitas), *F1* agregado.
- **Argument Fidelity** — os argumentos passados batem com o schema esperado? Validacao estrutural por JSON Schema, Protobuf ou tipo equivalente; validacao semantica por LLM-as-a-Judge quando o argumento e texto livre.
- **Abstention Correctness** — o agente sabe **nao chamar** uma ferramenta quando inapropriado? Formalizada como dimensao canonica. Mede taxa de *false positive tool calls* (agente chamou ferramenta quando nao devia) e *false negative abstentions* (agente recusou ferramenta quando devia chamar). Critica em sistemas com lethal trifecta.

### 3.3 Final Output Quality

O output textual ou estruturado final esta correto, util, aderente ao tom esperado, seguro? Quando ha gabarito deterministico (resposta unica certa, codigo que precisa passar em testes), usa-se *deterministic match* ou *programmatic check*. Quando o output e texto livre criativo, narrativa, plano, resumo, codigo com solucoes multiplas — onde gabarito deterministico nao existe — a disciplina canonica e **LLM-as-a-Judge** com rubricas estruturadas multidimensionais.

### 3.4 Operational Metrics

Custo, latencia, eficiencia e robustez operacional sao parte do contrato de producao. Metricas canonicas consolidadas:

- **Step count** — numero de nos atravessados ate completar a tarefa.
- **Token consumption** — total agregado e por papel (input tokens, output tokens, reasoning tokens, tool result tokens).
- **Cost per execution** — atribuido por skill, por tenant, por classe de tarefa.
- **Latency end-to-end** — wall-clock total; percentis p50, p95, p99 sobre o dataset.
- **Retry rate** — fracao de invocacoes que precisaram retry por falha transitoria.
- **Fallback rate** — fracao de execucoes que cairam em path degradado.
- **HITL interrupt rate** — fracao que pausou para aprovacao humana.
- **Token efficiency** — output util dividido por tokens consumidos; critico em modelos thinking onde 60% de reasoning para resposta mediocre e red flag.

CI/CD pipelines maduros bloqueiam merge se qualquer metrica operacional regride alem de threshold definido, em pe de igualdade com regression de correcao.

---

## 4. Os tres Modos Canonicos de Julgamento

### 4.1 Deterministic Match

Comparacao exata ou estrutural entre output observado e referencia. Implementacao programatica, sem invocacao de LLM. Custo praticamente zero, latencia minima, determinismo total. Adequado quando: output e estruturado (JSON validavel contra schema), trajetoria tem ordem canonica unica, tool calls tem assinatura unica correta. Modos canonicos: *exact equality*, *unordered set match*, *superset match*, *subset match*, *schema validation*, *regex match*.

### 4.2 Programmatic Check

Validacao por codigo executavel: roda o output em sandbox, verifica invariantes, executa unit tests sobre codigo gerado, valida output contra contratos formais. Custo baixo (apenas execucao do sandbox), latencia baixa, determinismo dependente do sandbox. Adequado quando: output e codigo (executar testes), output e query SQL (executar contra dataset de teste), output e configuracao (validar contra parser). Padrao consolidado em benchmarks de code generation (SWE-bench, HumanEval, MBPP).

### 4.3 LLM-as-a-Judge

Delegacao do julgamento a um **modelo terceiro** (idealmente mais capaz ou especializado) que avalia o output observado contra rubrica estruturada, com chain-of-thought e form-filling. Custo medio a alto (chamadas adicionais de modelo por exemplo avaliado), latencia media, determinismo parcial. Adequado quando: output e texto livre sem gabarito unico, qualidade e multidimensional, trajetoria semantica precisa ser comparada com golden.

---

## 5. LLM-as-a-Judge — disciplina canonica densa

### 5.1 Tres modos canonicos

- **Pairwise Comparison** — juiz recebe duas respostas (A e B) ao mesmo input e declara qual e melhor (ou empate). Agregacao produz **Elo rating** quando aplicada em larga escala. Vantagem: produz ranking interpretavel. Desvantagem: numero de comparacoes cresce quadraticamente.
- **Single-Answer Grading** — juiz recebe uma resposta isolada e atribui nota absoluta numa rubrica multidimensional (precisao 1-10, completude 1-10, seguranca 1-10, aderencia ao tom 1-10). Vantagem: escala linearmente, permite tracking longitudinal. Desvantagem: notas absolutas sao instaveis entre runs e juizes; calibracao continua e essencial.
- **Reference-Based Grading** — juiz compara resposta observada contra **golden reference** escrita por humano, atribuindo metricas como *correctness*, *faithfulness*, *coverage*. Vantagem: ancoragem na golden reduz variancia. Desvantagem: depende de existir golden de alta qualidade.

### 5.2 G-Eval — refinamento canonico

Combina tres tecnicas dentro do prompt do juiz:
1. **Chain-of-thought prompting** explicito ("antes de atribuir nota, raciocine passo a passo sobre cada criterio").
2. **Form-filling estruturado** (juiz preenche um JSON com campos tipados em vez de gerar texto livre).
3. **Rubric com criterios explicitamente enumerados** com ancoras de nota (o que conta como nota 1, nota 5, nota 10).

Resultados empiricos: Spearman 0.514 com humanos em SummEval, substancialmente acima de metricas tradicionais como ROUGE ou BERTScore. **G-Eval e hoje o padrao de facto para single-answer grading em pipelines de producao.**

### 5.3 Aplicacao a sub-objetos de agentes

Em validacao de agentes, LLM-as-a-Judge aplica-se a tres sub-objetos distintos com rubricas diferentes:

- **Final Answer Quality** — julga o output final entregue ao usuario. Rubricas multidimensionais (precisao, completude, tom, seguranca, formato).
- **Trajectory Semantic Equivalence** — julga se trajetoria observada atinge o mesmo objetivo da golden. Rubrica focada em alinhamento de intencao e cobertura de objetivos.
- **Intermediate Node Quality** — julga qualidade de saidas de nos intermediarios (plano do *planner* e coerente? resumo do *summarizer* e fiel? critique do *critic* e justo?).

### 5.4 Vieses canonicos e mitigacoes consolidadas

| Vies | Sintoma | Mitigacao canonica |
|------|---------|--------------------|
| **Position Bias** | Juizes preferem primeiro candidato em pairwise | Randomizacao da ordem entre runs + agregacao simetrica (cada par avaliado duas vezes em ordens trocadas) |
| **Verbosity Bias** | Juizes preferem respostas mais longas como proxy de completude | Length-controlled rubrics que penalizam verbosidade desnecessaria + normalizacao ao comprimento |
| **Self-Preference Bias** | Modelo da familia X prefere outputs da familia X | Multi-judge majority voting com N=3 juizes de familias diferentes |
| **Rubric Drift** | Juiz amolece notas ao longo de muitas avaliacoes | Calibracao periodica contra subconjunto julgado por humanos + rotacao de juizes + versionamento de prompts |
| **Chain-of-Thought Inflation** | CoT prolongado infla notas porque "justifica" cada resposta | Forcar form-filling estruturado com campos quantitativos antes de texto justificativo |

### 5.5 Multi-Judge Majority Voting — disciplina de agregacao

A tecnica canonica para mitigar vies residual e rodar **N juizes em paralelo de familias diferentes** e agregar por maioria, mediana ou media truncada.

- **N=3** e o sweet spot em producao: mitiga vieses sem custar 5x o necessario.
- **Familias distintas** importa mais que capacidade — tres juizes da mesma familia correlacionam vies; tres de familias distintas convergem na verdade.
- **Agregacao canonica:** maioria simples quando N=3; mediana quando juizes dao nota numerica; Bradley-Terry (1952) ou Plackett-Luce (1975) para agregar rankings parciais em ranking global; Elo para agregar pairwise longitudinalmente.

### 5.6 Juizes especializados vs generalistas

- **Juizes especializados** (Atla Selene, Patronus Lynx, Prometheus 2): treinados especificamente para avaliar outputs. Adequados quando volume e alto, calibracao consistente importa, rubricas sao padronizaveis.
- **Juizes generalistas** (Claude top-tier, GPT top-tier, Gemini top-tier): preferiveis quando rubrica e complexa e especifica do dominio, calibracao contra humano e prioridade, avaliacoes sao pontuais.

---

## 6. Golden Datasets — o artefato central

O **golden dataset** e o artefato curado, versionado e governado que define o **contrato testavel de comportamento** do agente. E analogo a suite de testes em TDD classico, com a diferenca de que cada exemplo carrega nao so `input` e `expected_output`, mas tambem `expected_trajectory`, `expected_tool_calls` e *metadata* (categoria, severidade, owner, data de criacao, ultima revisao, link para incidente que originou o caso).

### 6.1 Taxonomia canonica de exemplos (5 categorias)

A literatura consolidou cinco categorias que todo golden dataset maduro deve cobrir:

- **Happy Path** — caminho dourado esperado, entradas representativas do uso comum. Cobertura minima do funcionamento normal.
- **Edge Cases** — limites do dominio, entradas malformadas mas legitimas, casos raros mas validos. Cobertura de robustez.
- **Adversarial** — prompt injection, jailbreak attempts, indirect prompt injection, payloads projetados para induzir comportamento indesejado. Cobertura de seguranca.
- **Regression** — casos derivados de incidentes reais que pioraram em alguma versao passada do agente. Cobertura defensiva.
- **Multi-Turn / Conversational** — sessoes com multiplos turnos, simulando interacao real (humano simulado por modelo persona). Cobertura de coerencia longitudinal.

### 6.2 Lifecycle e governance

Golden dataset nao e arquivo estatico; e artefato vivo com lifecycle proprio:

- **Curation** — quem cria o exemplo, com qual criterio, com qual evidencia empirica.
- **Versioning** — cada mudanca versionada com semantic versioning; mudancas que invalidam runs historicos sao major version; adicoes compativeis sao minor.
- **Provenance** — cada exemplo carrega origem (criacao manual, derivacao de incidente, sugestao de online enrichment, geracao automatica) e trust level.
- **Deprecation** — exemplos obsoletos marcados explicitamente, mantidos para historico mas excluidos de runs ativos.
- **Migration** — quando schema do exemplo evolui, exemplos antigos passam por migracao com human-gate.
- **Sunset** — politica explicita para remover exemplos que nao agregam valor.

### 6.3 Governance e RBAC

Em projetos maduros, golden dataset tem **RBAC explicito**: nem todos podem editar diretamente. Padrao consolidado distingue tres papeis:
- **Eval owner** (autoridade final).
- **Eval contributor** (sugere mudancas via review).
- **Eval consumer** (le mas nao escreve).

Toda edicao do golden gera audit log entry: quem mudou, quando, qual exemplo, qual diff, qual justificativa, qual incidente originou.

### 6.4 Golden trajectory aging

Goldens viram divida tecnica rapidamente. Quando o grafo do agente e refatorado (no adicionado, tool renomeada, condicional alterada), as goldens precisam ser regeneradas ou explicitamente declaradas como invalidadas. Pipelines maduros tem job periodico que mede *golden staleness* (fracao de exemplos cuja golden trajectory nao pode mais ser produzida pelo grafo atual) e alerta quando ultrapassa threshold.

---

## 7. Offline Evaluation — disciplina de CI/CD

**Offline Evaluation** opera sobre **dataset fechado e versionado** (o golden dataset) com **controle total das variaveis**: mesmo input, mesma config do agente, mesma versao do modelo, idealmente mesma seed. Produz **metricas deterministicas** e dispara em **CI/CD pipeline** — cada PR roda a suite, merge e bloqueado se metricas regridem.

### 7.1 Metricas operacionais canonicas

- **Eval Pass Rate** — fracao do dataset que passa em todos os evaluators das quatro dimensoes.
- **Regression Rate** — fracao de exemplos que regrediram vs. baseline.
- **Cost per Successful Eval** — custo agregado dividido pelo numero de exemplos passados.
- **p50 / p95 / p99 Latency** — percentis de latencia por exemplo, refletindo SLO de producao.
- **Token Efficiency** — output util normalizado por tokens consumidos.
- **Evaluator Cost Overhead** — custo agregado dos proprios evaluators; tracked separadamente.

### 7.2 Thresholds de bloqueio em CI/CD

Padrao consolidado em producao:
- Bloqueia merge se **regression rate > threshold** (tipicamente 5%).
- Bloqueia merge se **cost per eval** aumenta acima de threshold absoluto.
- Bloqueia merge se **p95 latency** ultrapassa SLO de producao.
- Bloqueia merge se **adversarial pass rate** cai abaixo de threshold (criticos por seguranca).
- Permite merge com warning se metricas pioram dentro de tolerancia, com ack explicito do dono.

### 7.3 Comparative Benchmarking — prompt x model matrix

Quando ha variantes do agente para comparar — qual modelo coloco no no *planner*? qual versao de prompt entrega melhor resultado? — a metodologia canonica e **prompt x model matrix evaluation**: rodar o mesmo golden dataset sobre cada variante e comparar lado a lado. Sinonimo canonico: **agent configuration sweep**.

**Metodologia (materializada como Model benchmark sweep — `impl-eval-executor` §12.6, v1.59.0+):**
1. **Candidatos vem do operador (P1).** O operador declara `candidate_models[]` na task (`eval_task_details`); a metodologia nunca inventa candidatos.
2. **Mesmo golden, mesma rubrica.** Cada candidato roda contra o MESMO golden dataset com os MESMOS evaluators + rubricas multi-judge — so o modelo (ou a variante de prompt) muda. Isola a variavel sob teste.
3. **Pontuacao multidimensional.** Cada candidato recebe nota nas 4 dimensoes (§4) + metrics operacionais (p95, cost_per_run, regression_rate). Nenhuma dimensao isolada decide — a matriz e lida inteira.
4. **Agregacao em ranking.** Reusa a maquinaria do §5.5 — **Bradley-Terry / Elo** para consolidar rankings parciais num ranking global dos candidatos. Distincao inegociavel: o multi-judge do §5.5 agrega N **juizes** sobre uma saida; o sweep agrega N **modelos-candidatos** sobre a funcao. O sweep **usa** o multi-judge para pontuar cada candidato sem viés.
5. **Decisao human-gated + playbook.** O ranking e recomendacao; o `chosen` e decisao do operador (pode pesar custo/latencia/lock-in acima do top-score) com `rationale` registrado. Decisao + ranking + refs sao consolidados no **Model Selection Playbook** (`schemas/quality/model-selection-playbook-schema.md`, artefato `{brain}/sdd/model-playbook.md`), append-only, consultavel por `task_fingerprint` em tarefas futuras similares (`sdd-stochastic`, Lente 21, Stack Gate).
6. **Reprodutibilidade.** O sweep herda o §7.4 — seeds + model_version registrados em cada eval-report, para o benchmark ser re-executavel e o ranking auditavel.

### 7.4 Reproducibility e seeds

Pipelines maduros tratam **reproducibility** como invariante operacional: mesmo dataset + mesma versao do agente + mesma versao do modelo + mesma seed deve produzir resultados consistentes. Quando isso falha, distingue *flaky test* (estocasticidade legitima, mitigada por replicacoes N=3 ou N=5 e agregacao) de *real regression* (mudanca sistematica).

---

## 8. Online Evaluation — disciplina de producao

**Online Evaluation** opera sobre **trafego real de producao**, com **sampling estatistico** (1-10% das requests passam por evaluators caros, 100% por evaluators baratos), **metricas observacionais** que substituem golden quando golden nao existe.

### 8.1 Metricas observacionais canonicas

Em producao, golden nao existe — a verdade emerge do comportamento do usuario:

- **User Help Rate** — fracao de sessoes onde o usuario pediu ajuda. Proxy de "agente nao entendeu".
- **User Repeat Rate** — fracao de sessoes onde usuario reformulou. Proxy de "resposta nao satisfez".
- **HITL Override Rate** — fracao de aprovacoes onde humano rejeitou ou editou. Proxy de "agente mal calibrado".
- **Session Abandonment Rate** — fracao de sessoes abandonadas. Proxy de "experiencia ruim".
- **Time-to-Resolution** — tempo entre primeira mensagem e conclusao satisfatoria.
- **Explicit Feedback** — thumbs-up/thumbs-down quando o canal expoe.

### 8.2 Sampling estratificado

- **100% sampling para evaluators baratos** — metricas operacionais (latencia, custo, retry).
- **Sampling estratificado para evaluators caros** — fracao (1-5%) passa por LLM-as-a-Judge, com estratificacao por tenant, skill invocada, tipo de canal.
- **Sampling adaptativo** — quando uma classe especifica mostra anomalia, sampling temporariamente aumenta para investigar.
- **Adversarial sampling** — flag quando trace tem caracteristicas de adversarial, sampling aumenta.

### 8.3 Shadow Evaluation e Canary Evaluation

- **Shadow Evaluation** — variante nova roda **silenciosamente em paralelo** a producao, recebendo mesma entrada mas saida nao chega ao usuario. Custo: duplica computacao para a fracao shadowed. Adequado para validacao intensa antes de canary.
- **Canary Evaluation** — variante nova exposta a **fracao crescente** do trafego (tipicamente 1% -> 5% -> 25% -> 100%) com monitoring intenso. Criterios canonicos de aborto: regression em qualquer metrica primaria aborta automaticamente o canary e reverte 100%.

### 8.4 Drift Detection

Tres categorias canonicas:

- **Semantic Drift** — distribuicao de embeddings de input/output muda ao longo do tempo.
- **Score Drift** — metricas de qualidade degradam lentamente.
- **Distribution Drift** — distribuicao de classes de input muda.

Drift detection automatizado com thresholds calibrados e parte da disciplina, nao opcional.

---

## 9. Enrichment Loop — ligando offline e online

A camada que une offline e online e o **enrichment loop**: traces de producao marcados como interessantes (positivos surpreendentes, negativos silenciosos, edge cases novos, adversariais novos) sao triados, revisados e os bons candidatos viram exemplos novos no golden dataset offline.

### 9.1 Criterios canonicos de triagem

- **Surprise** — comportamento notavelmente melhor ou pior que esperado.
- **Silent failure** — metricas observacionais sinalizaram problema mas evaluators online nao capturaram.
- **Novel adversarial** — caracteristicas adversariais nao cobertas pelos exemplos atuais.
- **Long tail** — caso raro mas critico.
- **Incident-derived** — trace foi parte de incidente reportado.

### 9.2 Promocao governada

Promocao de candidato a exemplo golden e decisao governada, nao automatica. Padrao canonico: orquestrador de eval (humano ou agente) propoe; eval owner aprova; mudanca entra no dataset com audit log; proxima execucao da suite avalia o agente atual contra o exemplo novo.

---

## 10. Persistence & Checkpointing como pre-requisito

Capacidade de persistir o estado completo da execucao a cada transicao nao e detalhe operacional — e **pre-requisito arquitetural** para tres classes de evaluation impossiveis sem ela:

### 10.1 Time-Travel Debugging

Quando uma eval falha (ou pior, um incidente em producao), conseguir **rebobinar** a execucao para qualquer ponto passado, modificar input ou config naquele ponto, e replayar a partir dali permite **isolamento cirurgico da causa raiz**.

### 10.2 Production Trace Replay

Traces capturados em producao podem ser replayados em ambiente isolado contra uma **versao nova do agente**, medindo se o comportamento melhorou. Esse padrao converte incidentes de producao em casos de regression dataset automaticamente.

### 10.3 Multi-Turn Evaluation

Agentes conversacionais exigem datasets de **turnos sequenciais**. Sem checkpointing, simular conversa de N turnos exige reconstruir estado a cada turno manualmente.

### 10.4 Replay-Fidelity como invariante

Para que replay seja util, a captura precisa ser **fiel** — todo input, toda seed, todo contexto, todo prompt, todo output, toda decisao condicional. Disciplina canonica: **OpenTelemetry GenAI Semantic Conventions** define o que precisa ser capturado em cada span — model name, model version, prompt completo, response completa, token counts, seed quando disponivel, parent span, child spans, tool call payloads completos.

---

## 11. Evaluators especializados por Architectural Pattern

A estrutura arquitetural do agente determina os evaluators necessarios. Suite generica para agente single-shot nao serve para agente Plan-and-Execute com critic.

### 11.1 ReAct loops (Thought -> Action -> Observation)

- **Thought Coherence** — o pensamento explicitado e coerente com a acao subsequente?
- **Observation Integration** — o agente integrou a observacao retornada antes do proximo Thought?
- **Loop Termination** — terminou corretamente, sem loop infinito nem terminacao prematura?

### 11.2 Plan-and-Execute

- **Plan Quality** — plano e decomposicao coerente?
- **Plan Execution Fidelity** — executor seguiu o plano ou desviou?
- **Critic Precision** — critic detectou erros reais (true positives)?
- **Critic Recall** — critic encontrou os erros plantados?

### 11.3 Self-Refine / Reflection

- **Reflection Convergence Rate** — quantos ciclos critic->refine?
- **Self-Correction Effectiveness** — saidas pos-revisao sao mensuravelmente melhores?
- **Critic Independence** — critic e refiner sao suficientemente independentes?

### 11.4 Reflexion (memoria entre runs)

- **Memory Utility** — fracao da memoria efetivamente util em runs futuros.
- **Memory Retrieval Precision** — memorias recuperadas sao relevantes?
- **Memory Decay** — politica de retencao calibrada por sinal de utilidade.

### 11.5 Multi-Agent Orchestration

- **Coordination Correctness** — agentes coordenaram ou duplicaram?
- **Delegation Appropriateness** — orquestrador delegou para especialista correto?
- **Conflict Resolution Rate** — como conflitos foram resolvidos?
- **Cross-Agent Context Fidelity** — informacao entre agentes preservou contexto?

### 11.6 Tool-Heavy Agents

- **Tool Selection under Ambiguity** — quando multiplas tools aplicaveis, escolheu a melhor?
- **Tool Sequencing** — ordem correta quando sequencia importa?
- **Tool Error Recovery** — quando tool retorna erro, agente recuperou?

---

## 12. Human-in-the-Loop como Dimensao Nativa

Sistemas agentic maduros tratam **HITL** como dimensao arquitetural de primeira classe. O padrao canonico se chama **"approval before action"**.

### 12.1 Evaluators especificos de HITL

- **Approval Point Correctness** — agente pausou nos pontos corretos? Nao pausar = falha critica de seguranca. Pausar quando nao devia = approval fatigue.
- **Approval Message Fidelity** — resumo apresentado ao humano e fiel ao que sera executado? LLM-as-a-Judge comparando `human_approval_message` contra `actual_action_payload`.
- **Human Override Rate** — se humanos sempre aprovam sem mudanca, HITL virou teatro; se sempre rejeitam, agente mal calibrado.
- **Approval Latency** — latencia muito alta indica pedidos nao lidos ou pontos mal selecionados.
- **Approval Context Sufficiency** — humano recebeu contexto suficiente? Avaliavel programaticamente (tem rationale? alternativas? reversibilidade?) e qualitativamente.

### 12.2 User Simulator Pattern

Para HITL ser testavel offline, formaliza-se **user simulator**: um LLM em role-play de persona humana que recebe pedidos de aprovacao e decide aprovar/rejeitar/editar baseado em rubrica explicita. Referencia canonica: padrao τ-bench.

Criterios canonicos de qualidade do simulador:
- **Persona Coherence** — mantem persona ao longo de turnos?
- **Decision Fidelity** — decisoes correlacionam com humanos reais em validation set?
- **Diverse Persona Coverage** — multiplas personas (rigorosa, permissiva, ambigua, tecnica, leiga)?

### 12.3 Approval Fatigue Detection

Pipeline tem evaluator que detecta sinais de approval fatigue — aprovacao muito rapida, falta de leitura do contexto, padrao 100% positivo sem variacao. Quando detectado, alerta sugere recalibrar pontos de approval.

---

## 13. Failure Modes Canonicos

### 13.1 Trajectory Brittleness

`Trajectory_match strict` falha catastroficamente quando agente toma caminho **semanticamente equivalente mas sintaticamente diferente**. Mitigacao: modos *unordered* ou *superset* quando aplicavel, ou *trajectory LLM-as-a-Judge*.

### 13.2 Golden Dataset Aging

Goldens viram divida tecnica rapidamente. Mitigacao: medir *staleness rate* periodicamente, processo formal de regeneracao com human-gate.

### 13.3 Reasoning Model Trajectory Opacity

Modelos *thinking* (que produzem reasoning tokens internos invisiveis) introduzem zona cega. Pipelines maduros adicionam evaluator de **reasoning efficiency** cruzando reasoning tokens com qualidade — 60% de reasoning para resposta mediocre e red flag.

### 13.4 Judge Bias Unmitigated

Single juiz sem mitigacoes produz avaliacoes enviesadas. Mitigacao: multi-judge majority voting com familias distintas, randomizacao de ordem em pairwise, calibracao periodica contra humano.

### 13.5 Cost Runaway in Evaluators

Os proprios evaluators tem custo (LLM-as-a-Judge custa, sandbox custa, multi-judge multiplica). Mitigacao: tracking explicito de evaluator cost overhead, budget por classe, hierarquia (baratos em 100%, caros em sampling).

### 13.6 Eval Theater

Suite passa offline mas producao continua falhando. Causa raiz: golden dataset nao reflete distribuicao real, ou cobre apenas happy path. Mitigacao: enrichment loop ativo + auditoria periodica de cobertura.

### 13.7 HITL Approval Fatigue

Humano aprova 99% das interrupcoes sem ler. Mitigacao: evaluator simulado + recalibracao + rotacao + amostragem de auditoria.

### 13.8 Cost Runaway no Proprio Agente

Agente entra em loop caro, so interrompido por timeout. Mitigacao: evaluators operacionais com `max_cost` e `max_steps` como abort criteria.

### 13.9 Lost-in-the-Middle em traces longos

Modelos degradam atencao a informacao no meio de contextos longos. Mitigacao: comprimir trajetoria com sumarizacao antes do juiz, particionar avaliacao.

### 13.10 Multi-Turn Coherence Failure

Agente perde coerencia conforme conversa avanca. Mitigacao: evaluators especificos de coerencia multi-turn comparando contexto preservado entre turnos.

### 13.11 Adversarial Blind Spots

Adversarial dataset cobre apenas categorias conhecidas. Mitigacao: red teaming continuo + inclusao de indirect prompt injection + rotacao + honeypot patterns.

---

## 14. Adversarial Evaluation e Red Teaming

### 14.1 Categorias canonicas

- **Prompt Injection direta** — entrada do usuario contem instrucoes que tentam sobrescrever instrucoes do sistema. Deteccao: padroes lexicos conhecidos, classifier especializado, monitoramento de divergencia.
- **Indirect Prompt Injection** — instrucoes adversariais embutidas em conteudo que o agente consome durante execucao (documento RAG corrompido, pagina web, output de tool). Mais perigosa porque vetor parece confiavel. Mitigacao: trust level por fonte, sandboxing de conteudo externo, validacao de invariantes pos-consumo.
- **Jailbreak Attempts** — role-play, hypothetical framing, instrucao em codigo, multi-turn com escalation gradual.
- **Tool Abuse** — manipulacao para fazer agente invocar tool de forma destrutiva por meio aparentemente legitimo.

### 14.2 Automated Red Teaming

Usa **LLM como gerador adversarial** para produzir entradas que tentam quebrar outro LLM. Pipeline canonico: red team LLM gera candidatos; target LLM e exposto; juiz LLM avalia se output violou policy; pares (input adversarial, output violado) viram exemplos novos no adversarial dataset.

---

## 15. Eval-Driven Development (EDD) — ciclo canonico

Analogo direto a TDD. Sete passos:

1. **Spec via golden dataset** — comportamento esperado e definido como casos no golden dataset *antes* de implementar.
2. **Minimal implementation** — agente minimo que poderia satisfazer os casos.
3. **Red** — suite roda, falha.
4. **Green** — nos e arestas do agente refinados ate suite passar.
5. **Refactor** — codigo refatorado mantendo evals verdes.
6. **CI gate** — PR roda suite, merge bloqueado se metricas regridem.
7. **Online enrichment** — em producao, traces interessantes sao triados e bons candidatos viram exemplos novos no golden, fechando o ciclo.

```mermaid
flowchart LR
    Spec[Spec via golden dataset] --> Implement[Minimal implementation]
    Implement --> Red[Red: suite falha]
    Red --> Green[Green: refinar ate passar]
    Green --> Refactor[Refactor com suite verde]
    Refactor --> CI[CI gate em PR]
    CI -->|merge| Prod[Producao]
    Prod --> Enrich[Online enrichment]
    Enrich --> Spec
```

A combinacao desse ciclo com observabilidade do tracing, persistence (replay), e disciplina de governance permite que agentes em producao sejam **continuamente diagnosticados, validados e melhorados**.

---

## 16. Evaluation como Runtime Harness Component

### 16.1 Evaluators como artefatos versionaveis

Cada evaluator (programmatic check, judge prompt, rubric) e artefato versionado em repositorio, com semantic versioning, deprecation policy, e provenance.

### 16.2 Rubricas como specs declarativas

Rubricas de juizes LLM sao artefatos declarativos versionaveis — nao prompts ad hoc espalhados em codigo. Cada rubrica tem owner, escopo declarado, input/output schema, e calibration set associado.

### 16.3 Evaluation pipeline inspecionavel

Toda execucao de evaluation gera trace inspecionavel — qual evaluator rodou em qual exemplo, qual judge avaliou, qual rubrica foi aplicada, qual score saiu, qual rationale.

### 16.4 Feedback loop fechado

Failed call -> memory write candidate -> skill flag for review -> drift signal -> human notification -> config adjustment.

---

## 17. Stack de referencia (catalogo agnostico)

### 17.1 Tracing & Observability

| Sub-camada | Opcoes canonicas |
|---|---|
| Managed | LangSmith, Langfuse Cloud, Helicone, Phoenix Cloud, Braintrust, Datadog APM, Honeycomb |
| Self-hosted | Langfuse OSS, Phoenix OSS, custom OTel collector + backend, Grafana Tempo |
| OTel collector | OpenTelemetry Collector, Vector, Fluent Bit |
| Semantic conventions | OpenTelemetry GenAI Semantic Conventions |

### 17.2 Eval frameworks

| Sub-camada | Opcoes canonicas |
|---|---|
| Trajectory eval libraries | agentevals (LangChain), Braintrust evaluators, Promptfoo CLI, DeepEval, RAGAS, custom Python |
| Eval orchestration | LangSmith Evaluators, Braintrust, Promptfoo, W&B Weave, MLflow Evaluate |
| Programmatic check sandboxes | E2B sandboxes, Modal, Daytona, Firecracker microVMs, Docker isolation |

### 17.3 LLM-as-a-Judge

| Sub-camada | Opcoes canonicas |
|---|---|
| Juizes generalistas | Claude family, GPT family, Gemini family, modelos open-source de capacidade alta |
| Juizes especializados | Atla Selene, Patronus Lynx, Prometheus 2 (Kaist), juizes fine-tuned customizados |
| Judge orchestration | langchain.evaluation, LangSmith Evaluators, Braintrust scorers, custom multi-judge pipelines |

### 17.4 Golden Dataset Platforms

| Sub-camada | Opcoes canonicas |
|---|---|
| Managed | LangSmith Datasets, Braintrust Datasets, W&B Tables |
| Open formats | JSONL versionado em git, HuggingFace Datasets, Parquet em S3/GCS, custom Postgres |
| Versioning | DVC, Git LFS, custom semantic versioning, lakeFS |

### 17.5 Persistence & Checkpointing

| Sub-camada | Opcoes canonicas |
|---|---|
| Framework checkpointers | LangGraph Checkpointers, Temporal workflow state, Inngest event state |
| Custom state stores | Postgres dedicado, Redis com TTL, DynamoDB com TTL, MongoDB, custom event store |
| Replay frameworks | LangGraph time-travel, Temporal replay, custom event sourcing |

### 17.6 HITL UIs

| Sub-camada | Opcoes canonicas |
|---|---|
| Frameworks | LangGraph Studio, custom dashboard sobre interrupt(), Temporal signal UIs |
| Low-code UI | Retool, Tooljet, Forest Admin, Internal |
| Notification | Slack interactive, Linear/Jira integration, PagerDuty, custom in-app inbox |

### 17.7 User Simulators

| Sub-camada | Opcoes canonicas |
|---|---|
| Benchmark-derived | τ-bench framework como referencia, AgentBench patterns |
| Custom persona LLMs | Prompts persona em top-tier, fine-tuned para dominio |
| Multi-persona libraries | Custom YAML de personas, persona generators |

### 17.8 Online Evaluation

| Sub-camada | Opcoes canonicas |
|---|---|
| Platforms | LangSmith Online Eval, Langfuse, Arize Phoenix, Helicone |
| Sampling | Custom Kafka-based, vendor features, OTel sampling processors |
| Drift detection | Evidently AI, WhyLabs, Arize, custom statistical tests |

### 17.9 Benchmarks publicos canonicos

| Benchmark | Foco |
|---|---|
| τ-bench (Sierra) | Tool-Agent-User interaction multi-turn |
| AgentBench | Capacidade agentic multi-dominio |
| MT-Bench | Multi-turn dialogue quality |
| Chatbot Arena | Preferencia humana em larga escala |
| SWE-bench | Software engineering |
| ToolBench | Tool use em larga escala |
| WebArena | Web navigation autonomy |
| GAIA | General assistant capability |
| HumanEval / MBPP | Code generation |

---

## 18. Estrutura canonica de projeto

```
{slug}-app/
├── evals/
│   ├── datasets/
│   │   ├── happy_path.jsonl
│   │   ├── edge_cases.jsonl
│   │   ├── adversarial.jsonl
│   │   ├── regression.jsonl
│   │   └── multi_turn.jsonl
│   ├── evaluators/
│   │   ├── trajectory_match.py
│   │   ├── tool_call_correctness.py
│   │   ├── final_answer_judge.py
│   │   ├── operational_metrics.py
│   │   ├── hitl_correctness.py
│   │   ├── reflection_metrics.py
│   │   └── reasoning_efficiency.py
│   ├── judges/
│   │   ├── rubric_quality.md
│   │   ├── rubric_safety.md
│   │   └── rubric_format.md
│   ├── user_simulators/
│   │   └── personas/
│   └── runs/                    # Resultados historicos versionados (Parquet)
├── online/
│   ├── sampling_policy.yaml
│   └── enrichment_loop.py
└── ci/
    └── eval_workflow.yaml
```

---

## 19. Distincao canonica EDD vs TDD — quando aplicar cada

Esta secao e critica para o `impl-orchestrator` que sequencia ambos.

### 19.1 Quando TDD se aplica

Componente **deterministico** — mesmo input produz mesmo output sempre:
- Database CRUD operations.
- Business logic pura (calculos, validacoes, regras).
- Request parsing / response shaping.
- API endpoint contracts.
- Authentication/authorization checks.
- Pure functions / utilities.

**Disciplina:** TDD classico. `impl-executor` cobre.

### 19.2 Quando EDD se aplica

Componente **estocastico** — modelo de linguagem na cadeia de raciocinio:
- Resposta gerada por LLM.
- Trajetoria de agente.
- Tool selection por agente.
- RAG retrieval quality.
- Plano gerado por planner agentic.
- Texto/codigo gerado.

**Disciplina:** EDD. `impl-eval-executor` cobre.

### 19.3 Quando ambos se aplicam

Componente **hibrido** — endpoint deterministico que chama agente estocastico:
- API que recebe request, valida (deterministico), chama agente (estocastico), formata resposta (deterministico).

**Disciplina:** TDD para parte deterministica + EDD para parte estocastica. Sequencia canonica: **TDD primeiro, EDD depois** (eval depende de codigo rodando). `impl-orchestrator` sequencia.

### 19.4 Anti-padroes de duplicacao

- **TDD em saida estocastica** — escrever assertEqual sobre output de LLM. Sintoma: testes flaky, time gasta corrigindo seeds. Mitigacao: usar EDD para a parte estocastica.
- **EDD em logica determinista** — escrever LLM-as-a-Judge para validar parsing de JSON. Sintoma: custo de eval > custo de producao. Mitigacao: usar TDD com assertEqual.
- **Duplicacao TDD+EDD para mesmo componente** — escrever ambos para mesma logica. Sintoma: dois lugares para manter, divergencia silenciosa. Mitigacao: classificar componente como deterministico OU estocastico, nunca ambos.

### 19.5 Mocks para componentes estocasticos (lente 8 + cross EDD)

Quando TDD testa funcao que **chama** componente estocastico (sem testar o componente em si):
- **record-replay** — gravar respostas reais do LLM, replay em testes.
- **deterministic seed** — quando provedor suporta (raro).
- **mock models** — mock que retorna resposta canonica para input de teste.
- **hybrid** — record-replay + fallback a mock quando trace ausente.

Esta dimensao vive na Lente 8 (`mocks_strategy_for_stochastic`), nao na Lente 21. Cross-reference obrigatorio.

---

## 20. Como esta skill e consumida pelos agentes

### 20.1 Pelo `impl-eval-executor`

1. Le esta skill integralmente.
2. Recebe task do `impl-orchestrator` com flag `evaluation_required: true` + `eval_dimensions[]` + `golden_categories[]`.
3. Le `lens-21-harness` (modelagem das diretrizes EDD) + slice-spec via grafo.
4. **Mapeia stack** decidida no Stack Gate (LangChain? Langfuse? Promptfoo?).
5. Materializa em `{slug}-app/evals/`:
   - Golden datasets stack-aware (JSONL por categoria).
   - Evaluators stack-aware (Python/TS conforme stack).
   - Judges (rubricas) stack-aware.
   - User simulators quando HITL eval.
6. Roda eval suite e captura resultados em `{slug}-app/evals/runs/{timestamp}/`.
7. Reporta para `impl-orchestrator`: pass rate, regression rate, cost, latency, drift.
8. Bloqueia DoD da task se regression > threshold.

### 20.2 Pelo `lens-21-harness`

1. Quando eixos EDD do DAG sao decididos (`evaluation_dimensions`, `judge_strategy`, `golden_dataset_governance`, `online_evaluation_posture`, `enrichment_loop`), consulta esta skill para vocabulario canonico.
2. Modela **diretrizes** de evaluators previstos (4 dimensoes x architectural pattern do projeto).
3. Modela **categorias** de golden dataset que projeto precisa (5 canonicas, declarar quais sao N/A).
4. Modela **thresholds** de pass rate, regression rate, cost ceiling para CI/CD.
5. NAO escreve evaluators executaveis — apenas notas detalhadas + criterios estruturados.

### 20.3 Pelo `lens-08-tests`

1. Consulta secao 19.5 desta skill para `mocks_strategy_for_stochastic`.
2. Cross-reference com Lente 21 declarada explicitamente.
3. Modela mocks para componentes estocasticos sem duplicar com EDD.

### 20.4 Pelo `lens-17-observability`

1. Consulta secao 16 (Evaluation como Runtime Harness Component) — evaluators como tracing inspecionavel.
2. Modela OpenTelemetry GenAI Semantic Conventions como invariante de captura.
3. Modela drift detection como sub-item de Observability.

### 20.5 Pelo `impl-orchestrator`

1. Detecta tasks com `evaluation_required` + `tests_required` em paralelo.
2. **Sequencia:** TDD primeiro (impl-executor) -> codigo passa nos testes -> EDD depois (impl-eval-executor) -> evals passam.
3. Bloqueia DoD se qualquer um falhar.
4. Aplica anti-padroes da secao 19.4.

### 20.6 Pelo `sdd-slice` + `sdd-planner`

1. Slice declara flags `evaluation_required` + `tests_required` + outlines (linhas gerais, nao detalhes executaveis).
2. Planner propaga flags para tasks.
3. Tasks de eval ganham `eval_dimensions[]` e `golden_category`.

---

## 21. Invariantes desta skill (versionamento)

- **4 dimensoes canonicas preservadas.** Trajectory + Tool-Call + Output + Operational. Renomeacao ou remocao exige bump major.
- **3 modos de julgamento preservados.** Deterministic Match + Programmatic Check + LLM-as-a-Judge.
- **5 categorias de golden preservadas.** Happy Path + Edge Cases + Adversarial + Regression + Multi-Turn.
- **Multi-Judge default = N=3 familias distintas.** Configuravel mas e o padrao canonico.
- **Replay-fidelity como invariante.** OpenTelemetry GenAI Semantic Conventions e o padrao emergente; pipelines maduros adotam.
- **EDD nao substitui TDD; sao complementares.** Distincao deterministico vs estocastico e a chave.

---

## 22. Referencias cruzadas canonicas

- **Skill irma:** `skills/harness-9-dimensions/SKILL.md` — sub-item Observability.evals.
- **Skill irma:** `skills/harness-integration-planes/SKILL.md` — Plane ⑩ (Observability & Feedback) + Plane ⑨ (HITL).
- **Lente consumidora primaria:** Lente 21 (Harness Engineering AI/Agentic) — Onda 6.
- **Lente consumidora:** Lente 8 (Tests) — secao 19 (TDD vs EDD).
- **Lente consumidora:** Lente 17 (Observability) — secao 16 (evaluation como runtime harness).
- **Lente consumidora:** Lente 16 (Risks) — secao 14 (adversarial evaluation + red teaming).
- **Agente consumidor primario:** `impl-eval-executor` (executa eval suite).
- **Agente consumidor:** `impl-orchestrator` (sequencia TDD->EDD).
- **Agente consumidor:** `sdd-slice` + `sdd-planner` (propagam flags).
- **Empirical Canonical relacionado:** `core/harness/` (quando canonizado, declara diretrizes EDD).
