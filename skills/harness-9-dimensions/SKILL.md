---
name: harness-9-dimensions
description: "Skill protocolar canonica (v1.21.0+; enriquecida em v1.32.0) das 9 Harness Dimensions que estruturam o Cognitive Harness em torno de um Agent Core. Consumida internamente por briefing-harness, lens-21-harness, impl-eval-executor e wave-reviewer/spec-reviewer. NAO invocavel diretamente pelo operador. Preserva taxonomia completa: 9 dimensoes, 70 sub-itens canonicos (cada um com sinal de maturidade), 10 principios transversais, 11 mecanismos transversais, 10 Camadas Transversais (fisiologia — Loop/System Planes/Security/Trust & Provenance/Determinism Boundary/Failure & Resilience/Cost/Evaluation & QA/Governance/Evolution), diretriz COT-first (chain-of-thought explicito vs. reasoning nativo opaco), anti-padroes canonicos por dimensao."
non_user_invocable: true
protocol_skill_role: internal_canonical_reference
---

# Skill Protocolar — 9 Harness Dimensions

**Tipo:** Skill protocolar interna, nao invocavel diretamente.
**Consumidores primarios:** `briefing-harness` (agente de briefing), `lens-21-harness` (lente de modelagem), `impl-eval-executor` (agente de implementacao).
**Consumidores secundarios:** `wave-reviewer`, `spec-reviewer`, `briefing-foresight` (quando foresight toca harness).
**Companheira:** `skills/harness-integration-planes/SKILL.md` (planes externos), `skills/agent-evaluation-protocol/SKILL.md` (disciplina EDD).

---

## 1. Filosofia canonica

O **Foundation Model (Agent Core)** sozinho e uma funcao estatistica sem estado, sem memoria, sem identidade, sem capacidade de agir no mundo. O **Cognitive Harness** e o conjunto de pilares que transforma essa funcao em um agente: da a ele continuidade temporal (Memory), capacidade (Skills), interface com o mundo (Protocols, Communication), limites (Permission, Control), visibilidade (Observability), conhecimento situacional (Context) e um senso de quem ele e (Identity).

A separacao entre **Core e Harness** e deliberada: o Core e substituivel (troca-se Opus por Sonnet, GPT por Claude), o Harness e o que define a identidade operacional do agente e raramente muda. A arquitetura propoe **nove pilares** organizados em fluxo ciclico ao redor do Agent Core, cada um com responsabilidade canonica propria.

A sequencia ciclica dos pilares e:

```
Identity -> Context -> Memory -> Skills -> Protocols -> Communication -> Permission -> Control -> Observability -> (loop)
```

A ordem reflete uma cadeia causal: o agente precisa primeiro saber quem e (Identity), o que esta observando agora (Context), o que lembra de antes (Memory), o que sabe fazer (Skills), como falar com sistemas (Protocols) e com pessoas (Communication), o que pode fazer (Permission), ate onde pode ir (Control) e como tudo isso e registrado (Observability).

---

## 2. As 9 Harness Dimensions — taxonomia completa preservada

### 2.1 Identity — Identidade

**Funcao:** Quem o agente *e* — principios, persona, valores, constraints eticos, system prompt.

**Por que e Harness Dimension separada:** Permission define o que o agente pode fazer. Control define ate onde pode ir. Mas nenhum dos dois define *quem e* ou *o que defende*. Identity e a Harness Dimension ortogonal que ancora as decisoes em ambiguidade (quando regras nao cobrem o caso) em um senso coerente de proposito e valores. Sem Identity, o agente e uma colcha de retalhos de instrucoes; com Identity, e uma entidade com postura.

**Sub-itens canonicos (8):**

1. **System prompt** — o documento fundacional que define o agente: nome, proposito, escopo, principios, postura. Distinto de instrucoes de tarefa; este e o "constitucional". **Para a materializacao no `core/harness/`:** declarar diretrizes ricas do que o system prompt deve cobrir, NAO escrever o system prompt na integra. Na modelagem (Lente 21), as diretrizes sao destrinchadas em estrutura formal versionavel.
   - *Maturidade:* system prompt sob controle de versao, com testes de regressao de comportamento e changelog; separacao clara das camadas (plataforma / agente / injecoes dinamicas / input do usuario) com ordem de precedencia declarada.

2. **Persona and voice** — caracteristicas de personalidade consistentes (tom, formalidade, humor, ritmo). Sem persona definida, o agente soa diferente a cada interacao, quebrando confianca.
   - *Maturidade:* guia de voz explicito + exemplos few-shot canonicos; adaptacao de tom **intencional** (cross 6.5), nunca deriva acidental.

3. **Values and ethical constraints** — principios nao-negociaveis (nao enganar o usuario, nao causar dano, transparencia sobre limites). Sao o ultimo recurso quando regras explicitas nao cobrem o caso.
   - *Maturidade:* valores **hierarquizados**, com resolucao explicita de conflito entre eles (o *porque* declarado, nao so o "nao faca X" — que e facilmente contornavel).

4. **Scope of authority** — definicao clara do que o agente *e* e do que *nao e* (ex: "sou um assistente de pesquisa, nao um conselheiro financeiro"). Sem escopo, o agente vai opinar sobre tudo.
   - *Maturidade:* escopo declarado, mapeado contra Permission (07) e contra o escalonamento a humano (6.2) — a fronteira entre autonomia e handoff e explicita.

5. **Loyalty and alignment** — a quem o agente serve em caso de conflito de interesse (usuario individual? organizacao? publico? operador?). Resposta padrao "tudo ao mesmo tempo" nao escala em decisoes reais.
   - *Maturidade:* ordem de precedencia de lealdades explicita e robusta a redirecionamento por manipulacao do usuario.

6. **Self-knowledge / model card** — o agente conhece e expoe suas proprias limitacoes: que modelo e, quais capacidades tem, em que pode errar, quando deve recusar.
   - *Maturidade:* model card acessivel ao proprio agente; auto-relato calibrado de incerteza; recusa honesta ancorada no cutoff e nas capacidades reais.

7. **Continuity of identity** — manutencao da identidade entre sessoes, versoes e atualizacoes. Quando o modelo subjacente muda (Opus 4.6 -> 4.7), a identidade do agente deve persistir.
   - *Maturidade:* identidade **desacoplada da versao do modelo** + testes de continuidade que reprovam um deploy que muda sutilmente a personalidade.

8. **Distinguibilidade vs outros agentes** — em ecossistemas multi-agente, cada agente precisa ter identidade reconhecivel para que humanos e outros agentes saibam com quem estao falando.
   - *Maturidade:* namespace de identidade + assinatura/atribuicao clara nas mensagens (evita colisao de papeis e responsabilidade borrada).

> **Controle granular vs. caixa-preta (COT-first) — diretriz canonica ancorada em Identity (system prompt) + Observability (9.6) + Determinism Boundary + Loop Engineering.** O desenho canonico **desabilita o reasoning nativo/interno do modelo** (o "thinking" opaco, caixa-preta nao-inspecionavel) e **constroi o encadeamento de pensamento (Chain-of-Thought) explicito no harness** — passos de raciocinio nomeados, ancorados e observaveis no system prompt/protocolo. O COT explicito torna cada passo do raciocinio um artefato rastreavel (cross Observability 9.6 chain-of-thought visibility) e determinizavel (cross Determinism Boundary), com **cada passo virando um ponto de controle** (cross Control 08 + Loop Engineering). Isto e o que da controle robusto, determinismo e auditabilidade — melhores resultados na maioria dos casos.
>
> **Hierarquia canonica de reasoning control (ordem de preferencia — reasoning nativo e SEMPRE o ultimo recurso, nunca o caminho facil):**
> 1. **`cot_explicit_native_off` (DEFAULT forte)** — CoT explicito construido no harness, reasoning nativo do modelo **desligado**. Postura recomendada por padrao.
> 2. **`direct_no_cot_native_off`** — quando a tarefa e simples e nao precisa de CoT elaborado: execucao direta, **reasoning nativo tambem OFF**. O reasoning nativo NAO e o fallback padrao — a ausencia de CoT nao liga o thinking nativo.
> 3. **`native_reasoning_on` (EXCECAO rara)** — reasoning nativo ligado apenas quando extremamente necessario por um motivo especifico, com **`reasoning_native_rationale` obrigatorio** (justificativa registrada). Sem rationale, e anti-padrao.
>
> **Mecanismo AVISAR vs. PAUSAR:** a postura e proposta por **recomendacao forte com trade-offs (AVISAR)**, nao imposta — EXCETO quando alguem escolhe `native_reasoning_on` **sem rationale** num produto que exige **auditabilidade / determinismo / compliance**: nesse caso o desenho **PAUSA** (human-gate) ate a justificativa ser registrada ou a postura ser trocada. O `briefing-harness` propoe a postura por agente (default nivel 1); a Lente 21 a modela como eixo `reasoning_control` (com a regra de PAUSA como combinacao invalida).

**Anti-padroes canonicos (Identity):**
- **System prompt como dump de instrucoes ad hoc** — agente acumula instrucoes sem versionamento, sem revisao, sem teste. Sintoma: divergencia silenciosa de comportamento entre versoes. Mitigacao: tratar system prompt como artefato versionado com CI eval.
- **Persona drift em sessoes longas** — agente perde tom/escopo conforme conversa avanca. Sintoma: agente sai de personagem. Mitigacao: reinjecao periodica do system prompt versionado.
- **Ambiguidade de loyalty** — agente serve "todos" igualmente, paralisa em conflitos reais. Sintoma: decisoes erraticas em casos sensiveis. Mitigacao: hierarquia de loyalty declarada explicitamente.
- **Falta de model card visivel** — agente nao revela limitacoes ao usuario. Sintoma: usuario confia em respostas onde agente deveria recusar. Mitigacao: refusal patterns explicitos no system prompt.

---

### 2.2 Context — Contexto

**Funcao:** O que o agente *sabe agora*, no momento da execucao — distinto de Memory (que e o que ele lembra de antes).

**Por que e Harness Dimension separada:** Memory e estado persistente, lazy-loaded, sob controle do agente. Context e estado ativo, presente na janela de atencao, vindo de retrieval, system prompt, mensagens recentes, tool outputs. Tratar os dois como a mesma Harness Dimension confunde duas disciplinas de engenharia distintas (memory management vs context engineering).

**Sub-itens canonicos (8):**

1. **Retrieval / RAG** — busca semantica em corpora externos para enriquecer o contexto da execucao com fatos relevantes que nao estao no modelo nem na memoria persistente.
   - *Maturidade:* retrieval hibrido (denso + esparso) + reranking + citacao da fonte recuperada; nunca despejar top-k cru sem filtragem por relevancia.

2. **Context window management** — como o agente decide o que entra e o que sai da janela de contexto ativa. Janelas sao finitas; estrategia explicita de pruning, sumarizacao e priorizacao e necessaria.
   - *Maturidade:* orcamento de tokens explicito por secao (instrucoes/historico/retrieval/saida) + sumarizacao e poda priorizada; nunca anexar tudo ate estourar nem truncar cegamente o inicio.

3. **Grounding sources** — quando o agente afirma um fato, em qual fonte se baseia? Documento citado? URL? Trecho de memoria? Tool output? Sem grounding rastreavel, o agente alucina com confianca.
   - *Maturidade:* toda afirmacao factual mapeada a um trecho de origem; sem "grounding decorativo" (citar fonte que nao sustenta a afirmacao).

4. **Context freshness** — quao atual e o contexto que o agente esta usando? Documento de 2 anos atras? Dashboard de hoje? Cache stale? Contexto desatualizado e fonte recorrente de respostas erradas com aparencia de certeza.
   - *Maturidade:* timestamp/versao por fragmento de contexto + invalidacao por evento; nunca misturar snapshots de epocas diferentes nem cache sem TTL.

5. **Context provenance e trust level** — cada fragmento de contexto tem origem e nivel de confianca distintos (documento oficial > mensagem do usuario > resultado de busca > suposicao interna). O agente precisa pesar essas fontes diferente.
   - *Maturidade:* tags de proveniencia + niveis de confianca que **modulam a autoridade** do conteudo (dado untrusted nunca vira instrucao — base anti-injection; cross camada ⌖ Trust & Provenance Spine).

6. **Context compression** — sumarizacao inteligente de contexto extenso (transcricoes longas, documentos grandes) preservando o que importa para a tarefa atual.
   - *Maturidade:* compressao hierarquica; sumarios que **preservam invariantes e decisoes criticas** (nunca descartar restricoes/decisoes ao comprimir).

7. **Cross-modal context** — contexto nao e so texto: imagens, audio, video, planilhas, codigo tambem sao contexto. Integracao entre modalidades e Harness Dimension emergente.
   - *Maturidade:* pipeline de ingestao por modalidade com metadata de origem uniforme; cada modalidade carrega provenance como o texto.

8. **Cross-model context** — passar contexto **coerente entre modelos diferentes** (ex.: roteador -> especialista, modelo barato -> modelo caro). Pipelines multi-modelo precisam de continuidade semantica no handoff.
   - *Maturidade:* formato de contexto neutro e portavel entre modelos; sem perda de contexto no handoff (cross 2.7 Cross-model do bloco de referencia + Determinism Boundary).

9. **Active context discovery** — capacidade do agente de identificar que precisa de contexto adicional e ir buscar proativamente (em vez de so usar o que foi entregue).
   - *Maturidade:* deteccao de lacuna -> retrieval dirigido OU pergunta de clarificacao (cross 6.1); nunca preencher lacuna com suposicao nao-declarada.

> **Nota canonica (v1.32.0+):** Context passou de 8 para **9 sub-itens** — o sub-item **Cross-model context** foi promovido a canonico (handoff entre modelos, distinto de Cross-modal, que trata de modalidades). Contagem de sub-itens da dimensao Context: 9.

**Anti-padroes canonicos (Context):**
- **RAG sem provenance** — fragmentos entram no prompt sem fonte rastreavel. Sintoma: alucinacao confiante e nao-auditavel. Mitigacao: provenance obrigatorio por fragmento.
- **Lost in the middle** — janela longa, informacao critica no meio, modelo ignora. Mitigacao: priorizacao explicita (inicio/fim), compressao agressiva, attention testing.
- **Context staleness silenciosa** — memoria de meses atras injetada como se fosse atual. Mitigacao: timestamp visivel ao modelo + freshness policy + retencao tier por tier.
- **Retrieval-error invisivel** — top-k traz fragmento irrelevante, modelo raciocina sobre contexto errado. Mitigacao: reranker + thresholds + eval continuo da qualidade de retrieval.
- **Janela infinita por engano** — cresce sem pruning ate degradar atencao. Mitigacao: context budget manager com eviction policy.

---

### 2.3 Memory — Memoria

**Funcao:** Estado persistente do agente entre invocacoes.

**Por que e Harness Dimension separada:** O Foundation Model e stateless por construcao — cada chamada comeca do zero. Memory e a Harness Dimension que devolve continuidade temporal ao agente, permitindo que ele aprenda com o passado, lembre do usuario, e mantenha coerencia ao longo de meses e anos de operacao. Sem Memory, o agente e amnesico cronico; com Memory mal desenhada, e um arquivista compulsivo que acumula lixo e vaza dados sensiveis.

**Sub-itens canonicos (7):**

1. **State persistence** — manutencao de estado entre execucoes. Engloba nao so dados explicitamente salvos, mas tambem progresso de tarefas longas, posicao em workflows multi-step, e snapshots de decisoes intermediarias que permitem retomar de onde parou.
   - *Maturidade:* estado estruturado e tipado, separado do log de conversa; nunca persistir o transcript bruto inteiro como "memoria".

2. **Failure recording** — registro de falhas para aprendizado e auditoria. Cada falha registrada deve carregar contexto suficiente (input, estado, stack trace, decisao errada) para que tanto humanos quanto o proprio agente possam diagnosticar padroes e evitar repeticao em execucoes futuras.
   - *Maturidade:* catalogo de falhas **consultavel pelo proprio agente antes de agir** (base do aprendizado por revisao, cross Skills 4.3); nunca deixar a falha so em log efemero.

3. **Cross-session context** — continuidade de contexto entre sessoes distintas. Permite que conversas retomadas dias depois preservem entendimento previo do problema, preferencias do usuario e decisoes anteriores, sem forcar o usuario a reexplicar tudo do zero a cada nova sessao.
   - *Maturidade:* memoria por usuario/tarefa com **isolamento e escopo claros**; nunca comecar do zero toda sessao nem vazar memoria entre usuarios.

4. **Forgetting policy / retention** — politica explicita do que esquecer e quando. Critico por tres motivos: (a) conformidade legal (LGPD, GDPR exigem direito ao esquecimento), (b) custo (memoria cresce indefinidamente se nada for podado), (c) drift cognitivo (memorias obsoletas degradam decisoes futuras). Sem politica de retencao, memoria vira lixao.
   - *Maturidade:* politicas de retencao por tipo de dado, com expiracao e direito ao esquecimento (cross ⌖ Governance & Compliance); nunca "reter tudo para sempre por garantia".

5. **Memory provenance** — rastreabilidade da origem de cada fato armazenado. Cada entrada em memoria deveria carregar: quem escreveu (humano, agente, sistema), quando, com base em que, com qual confianca. Sem provenance, o agente nao consegue distinguir "fato verificado pelo usuario" de "suposicao que ele mesmo fez tres sessoes atras".
   - *Maturidade:* cada item de memoria carrega origem + timestamp + confianca; memoria derivada de suposicao nunca vale como fato (cross ⌖ Trust & Provenance Spine).

6. **Memory hierarchy / tiering** — separacao entre memoria de curto prazo (sessao atual), medio prazo (projeto, semanas), longo prazo (perfil de usuario, anos). Tratar tudo no mesmo plano e arquitetura primitiva — sistemas maduros tem tiers com politicas distintas de leitura, escrita, expiracao e custo. Variantes canonicas: **Short-Term (STM)** conversacional, **Long-Term (LTM)** episodica, **Semantica** compartilhada, **Working Memory** tarefa.
   - *Maturidade:* promocao/rebaixamento entre tiers + recuperacao ciente do tier; nunca tudo no mesmo tier indiferenciado.

7. **Conflict resolution** — o que fazer quando uma nova observacao contradiz uma memoria existente. Sobrescrever? Versionar? Marcar como disputado? Pedir confirmacao ao humano? Sem regra explicita, o agente vai oscilar entre verdades incompativeis.
   - *Maturidade:* regras de precedencia (recencia, fonte, confianca) explicitas e logadas; nunca "ultima escrita vence" silencioso ou uso aleatorio.

**Anti-padroes canonicos (Memory):**
- **Memoria sem retencao** — cresce indefinidamente, vira lixao, custo opera. Mitigacao: retention policy automatica com dry-run inspecionavel.
- **Cross-tenant leakage** — escrita sem tenant_id ou ACL incorreta vaza dado entre tenants. Mitigacao: namespace obrigatorio, fail-closed em escrita sem tenant_id.
- **Memory poisoning** — escrita adversarial ou ruidosa corrompe future reasoning. Mitigacao: write-time validation + provenance + revisao periodica.
- **Tudo no mesmo plano** — sem hierarchy/tiering, custo + latencia + privacidade colapsam. Mitigacao: tiers explicitos (STM/LTM/Semantica/Working).
- **Schema drift silencioso** — entrada antiga lida com schema novo, parsing falha sem alerta. Mitigacao: schema versioning + migration consciente.

---

### 2.4 Skills — Habilidades

**Funcao:** Capacidades reutilizaveis que o agente pode invocar.

**Por que e Harness Dimension separada:** O Foundation Model traz capacidades gerais de raciocinio e linguagem, mas nao traz competencia especifica de dominio nem rotinas operacionais consolidadas. Skills e a Harness Dimension que empacota know-how reutilizavel em unidades discretas, versionaveis e componiveis, permitindo que o agente cresca em capacidade sem que cada nova habilidade exija retreinamento do modelo. Sem Skills, todo conhecimento operacional precisa ser improvisado a cada execucao.

**Sub-itens canonicos (7):**

1. **Reusable routines** — rotinas reutilizaveis empacotadas. Cada skill encapsula um procedimento testado, com inputs e outputs definidos, que pode ser invocado multiplas vezes em contextos distintos sem precisar ser redescoberto ou reformulado a cada execucao.
   - *Maturidade:* biblioteca de skills nomeadas, documentadas e testadas; nunca reimplementar a mesma logica em cada prompt.

2. **Staged loading** — carregamento progressivo (nao carrega tudo no contexto de uma vez). Skills disponiveis sao listadas com metadados leves; o corpo completo so e carregado quando a skill e efetivamente invocada, economizando janela de contexto e evitando overload cognitivo do modelo com instrucoes irrelevantes.
   - *Maturidade:* carregamento lazy disparado por intencao/gatilho (progressive disclosure); nunca injetar todas as definicoes de skill em todo prompt.

3. **Failure-driven revision** — revisao da skill quando falha repetidamente. Falhas recorrentes em uma mesma skill sinalizam que sua especificacao esta incompleta, ambigua ou desatualizada — e devem disparar um ciclo explicito de revisao, refinamento e republicacao da skill, idealmente com participacao humana.
   - *Maturidade:* loop de melhoria de skill alimentado por evals + falhas registradas (cross Memory 3.2); nunca skills congeladas que repetem o mesmo erro.

4. **Capability discovery** — como o agente sabe quais skills existem e quando uma e aplicavel. Nao basta ter a skill instalada; o agente precisa de um mecanismo de matching entre intencao do usuario e skill disponivel. Sem discovery, skills viram codigo morto.
   - *Maturidade:* registro de skills com descricoes orientadas a **quando usar**; nunca depender de o operador lembrar manualmente de cada skill.

5. **Skill composition / chaining** — capacidade de encadear skills (output de uma vira input de outra) e compo-las em fluxos maiores. Skills isoladas sao uteis; skills componiveis sao poderosas. Exige contratos de entrada/saida bem definidos.
   - *Maturidade:* composicao declarada com contratos entre skills (cross Protocols 05); nunca uma skill monolitica gigante que faz tudo.

6. **Versioning** — skills evoluem; o agente precisa saber qual versao esta usando e como se comportar quando uma skill muda comportamento. Sem versionamento, atualizacao de skill quebra fluxos em producao silenciosamente.
   - *Maturidade:* SemVer de skills + compatibilidade retroativa explicita (cross ⌖ Evolution & Lifecycle); nunca editar skill em producao sem versao nem changelog.

7. **Skill provenance / trust level** — quem escreveu a skill, quao confiavel e, foi auditada? Skills de terceiros (marketplace, comunidade) introduzem superficie de ataque — nao devem ter o mesmo trust level que skills first-party.
   - *Maturidade:* confianca da skill **modula a permissao concedida** (cross 07 + ⌖ Trust & Provenance Spine); nunca executar skill nao-confiavel com privilegio total.

**Anti-padroes canonicos (Skills):**
- **Skill bloat saturando contexto** — todas as skills carregadas no contexto inicial. Sintoma: modelo perde foco e degrada qualidade. Mitigacao: staged loading (nome -> manifest -> body sob demanda).
- **Procedural guidance error** — skill seguida fielmente mas esta errada. Sintoma: agente faz a coisa errada com perfeicao procedural. Mitigacao: failure-driven revision + eval continuo da skill.
- **Skill sem versionamento** — atualizacao quebra fluxos silenciosamente. Mitigacao: SemVer + deprecation windows + compatibility tests.
- **Marketplace trust uniforme** — skill de terceiro tem mesmo trust que first-party. Mitigacao: trust level + sandbox para terceiros.
- **Skill orfa (sem discovery)** — instalada mas nunca invocada porque modelo nao sabe que existe. Mitigacao: capability discovery por matching semantico.

---

### 2.5 Protocols — Protocolos

**Funcao:** Interfaces deterministicas entre o agente e sistemas externos (APIs, ferramentas, bancos, MCP servers).

**Por que e Harness Dimension separada:** O Foundation Model e probabilistico e gera linguagem natural; sistemas externos sao deterministicos e exigem chamadas estruturadas. Protocols e a Harness Dimension que faz a ponte entre esses dois mundos, traduzindo intencao do agente em invocacoes tipadas que sistemas maquina conseguem processar, validar e responder de forma previsivel. Sem Protocols, o agente fala em prosa para maquinas que so entendem schemas, e a integracao quebra silenciosamente.

**Sub-itens canonicos (7):**

1. **Deterministic interfaces** — contratos previsiveis e tipados. Toda interacao com sistema externo passa por uma interface cuja assinatura e estavel e cujo comportamento e reprodutivel, eliminando a variabilidade estocastica do modelo na borda onde o agente toca infraestrutura critica.
   - *Maturidade:* saida estruturada **forcada** (tool calls / JSON schema); nunca parsear prosa livre com regex fragil (cross ⌖ Determinism Boundary — e o "conversor" estocastico->deterministico).

2. **Structured invocation** — chamadas formais e validadas. Em vez de o agente "pedir" para o sistema em linguagem natural, ele monta uma estrutura formal (JSON, proto, GraphQL) que e validada contra o schema antes de ser despachada, falhando rapido quando o input nao atende ao contrato.
   - *Maturidade:* invocacao validada no nivel da ferramenta, com **retry no mismatch**; nunca "execute o comando que descrevi em texto".

3. **Schema contracts** — schemas explicitos para entrada e saida. Cada protocolo declara formalmente o que aceita como input e o que devolve como output, criando um contrato auditavel que tanto agente quanto sistema externo podem testar, versionar e evoluir de forma independente.
   - *Maturidade:* schemas versionados, validados em runtime, compartilhados entre produtor e consumidor; nunca contrato implicito que so existe na cabeca do dev.

4. **Versioning / backward compatibility** — protocolos evoluem; schemas mudam. Sem estrategia explicita (versionamento semantico, deprecation windows, dual-write durante transicao), uma mudanca de schema quebra integracoes de forma silenciosa e cara.
   - *Maturidade:* SemVer de protocolo + deprecation window + dual-write na transicao (cross ⌖ Evolution & Lifecycle).

5. **Error semantics** — protocolos precisam definir explicitamente como erros sao propagados (codigos, payloads, retry semantics, idempotencia). "API retornou erro" e insuficiente; o agente precisa saber se e transitorio, permanente, fatal, ou negociavel.
   - *Maturidade:* taxonomia de erros (retryable / fatal / parcial) com acoes associadas; nunca "deu erro" como string generica.

6. **Circuit breaking / degradation** — quando um protocolo externo falha repetidamente, o agente precisa de uma estrategia de fallback explicita (modo degradado, mensagem ao usuario, fila para retry posterior). Sem isso, falhas externas viram cascatas internas.
   - *Maturidade:* circuit breaker por dependencia + caminho degradado definido (cross ⌖ Failure & Resilience); nunca martelar dependencia morta em loop.

7. **Sandbox parity** — ambientes de teste/sandbox devem espelhar producao com fidelidade. Protocolos que se comportam diferente em sandbox criam bugs que so aparecem em producao.
   - *Maturidade:* paridade de contratos sandbox<->producao verificada por contract testing; nunca sandbox com schema/dados divergentes que mascaram bugs.

**Anti-padroes canonicos (Protocols):**
- **Linguagem natural para maquina** — agente "pede" em prosa para sistema que so entende schema. Sintoma: integracao quebra silenciosamente. Mitigacao: structured invocation com schema validation fail-fast.
- **Schema drift cross-vendor** — provedor muda formato sem aviso. Sintoma: trafego cai a zero, todos os requests batem em 4xx. Mitigacao: alerta sobre reject rate + schema versioning.
- **Erro nao classificado** — agente trata todo erro igual, retenta tudo, satura vendor. Mitigacao: error semantics tipadas (transient/permanent/fatal).
- **Sandbox infiel** — comportamento diferente em test vs prod. Mitigacao: sandbox parity como invariante operacional.
- **Sem circuit breaker** — vendor cai, agente entra em retry storm. Mitigacao: circuit breaker per destination.

---

### 2.6 Communication — Comunicacao

**Funcao:** Como o agente se comunica com humanos e com outros agentes.

**Por que e Harness Dimension separada:** Protocols cobre maquina-maquina deterministico (APIs, schemas, tools). Skills cobre capacidades internas. Mas o ato de *conversar* — clarificar ambiguidade, escalar para humano, negociar com outro agente, sumarizar progresso — tem requisitos proprios que nao cabem nas outras Harness Dimensions.

**Sub-itens canonicos (7):**

1. **Clarification protocols** — quando o agente esta incerto, como pede esclarecimento ao humano? Pergunta unica? Lista de opcoes? Mostra hipoteses? Sem padrao, agente ou pergunta demais (irritante) ou de menos (assume errado).
   - *Maturidade:* gatilhos de clarificacao calibrados — **perguntar so quando muda a acao**; uma pergunta barata evita uma acao cara e errada.

2. **Handoff to human (escalation)** — quando e como o agente reconhece que precisa passar a bola para um humano. Criterios explicitos: complexidade acima de threshold, risco acima de threshold, repeticao de falha, demanda explicita do usuario.
   - *Maturidade:* criterios de escalonamento explicitos + handoff com contexto completo; nunca "ir ate o fim" fora do escopo (cross Identity 1.4).

3. **Multi-agent messaging** — quando o agente coordena com outros agentes (subagentes, agentes especialistas, agentes de outros sistemas), como mensagens sao estruturadas, autenticadas, ordenadas, e como conflitos sao resolvidos.
   - *Maturidade:* mensagens estruturadas com remetente + intencao + correlacao; nunca agentes "conversando" em prosa livre sem contrato.

4. **Progress reporting** — comunicacao proativa do estado da execucao (especialmente para tarefas longas): o que ja foi feito, o que esta em andamento, o que falta, ETA. Silencio prolongado e falha de UX.
   - *Maturidade:* marcos de progresso narrados + ETA quando aplicavel; nunca silencio de minutos seguido de resultado opaco.

5. **Tone and style adaptation** — adequacao do registro de comunicacao ao interlocutor (tecnico vs leigo, formal vs informal, idioma, contexto cultural).
   - *Maturidade:* adaptacao **intencional dentro dos limites da identidade** (cross 1.2 — sem trair a persona); nunca tom robotico unico nem deriva de persona.

6. **Refusal and explanation** — quando o agente recusa uma acao, como explica a recusa de forma util (nao so "nao posso fazer isso", mas "por causa de X, e aqui esta a alternativa Y").
   - *Maturidade:* recusa fundamentada nos valores (cross 1.3) + caminho alternativo; nunca "nao posso ajudar com isso" e ponto final.

7. **Confirmation and acknowledgement** — recebimento ativo de instrucoes importantes ("entendi que voce quer X, vou fazer Y, confirma?") — distinto de so executar e relatar depois.
   - *Maturidade:* confirmacao **proporcional ao risco e a reversibilidade** (cross 7.4); nunca agir em acao irreversivel sem confirmar.

**Anti-padroes canonicos (Communication):**
- **Clarification excessiva** — agente pergunta para tudo. Sintoma: UX irritante, usuario desiste. Mitigacao: padrao explicito de quando perguntar vs quando assumir.
- **Silencio prolongado em tarefas longas** — agente trabalha sem feedback ao usuario. Sintoma: usuario acha que travou. Mitigacao: progress reporting incremental obrigatorio.
- **Tom uniforme em populacao heterogenea** — mesmo registro para todos. Mitigacao: tone adaptation por persona/locale.
- **Refusal opaca** — "nao posso fazer isso" sem explicar. Sintoma: usuario frustrado, sem caminho alternativo. Mitigacao: refusal patterns com rationale + alternativa.
- **Sem confirmacao em decisao critica** — agente assume e executa. Mitigacao: confirmation explicita antes de acao de alto blast radius.

---

### 2.7 Permission — Permissao

**Funcao:** Definicao do que o agente *pode* fazer.

**Por que e Harness Dimension separada:** Capacidade tecnica (Skills, Protocols) nao e autorizacao — o agente pode *saber* executar uma acao sem ter *direito* de executa-la naquele contexto. Permission e a Harness Dimension que separa "consegue fazer" de "pode fazer", protegendo o sistema, os dados de terceiros, e o proprio usuario de acoes que excedem o mandato concedido. Sem Permission, todo agente capaz vira agente onipotente, e o blast radius de qualquer bug vira catastrofico.

**Sub-itens canonicos (8):**

1. **Sandboxing** — execucao isolada do ambiente host. O agente roda em ambiente confinado (container, VM, processo isolado) cujos recursos sao limitados e cujo escape para o host e bloqueado, garantindo que mesmo execucao maliciosa ou bugs severos nao comprometam a maquina subjacente.
   - *Maturidade:* sandbox por tarefa com recursos e rede contidos; nunca executar codigo arbitrario no host de producao.

2. **Filesystem isolation** — restricao de acesso ao sistema de arquivos. O agente so enxerga e modifica o subconjunto de diretorios explicitamente autorizado, com permissoes granulares de leitura e escrita, evitando que uma operacao errada apague configuracoes do sistema ou vaze arquivos de outros usuarios.
   - *Maturidade:* allowlist de caminhos + montagens read-only por padrao; nunca acesso irrestrito ao FS inteiro.

3. **Network restrictions** — restricao de acesso a rede. Lista explicita de dominios e portas permitidos para conexoes de saida, bloqueio de trafego para destinos desconhecidos, e inspecao de payloads para impedir tanto exfiltracao de dados quanto comunicacao com command-and-control de adversarios.
   - *Maturidade:* allowlist de egress + bloqueio por padrao (evita exfiltracao e SSRF); nunca egress totalmente aberto.

4. **Human-in-the-loop gates** — acoes de alto blast radius (deletar dados, enviar mensagens externas, gastar dinheiro, modificar producao) exigem aprovacao humana explicita. Nao e uma feature opcional — e Harness Dimension de primeira classe em qualquer harness que opere fora de toy demos.
   - *Maturidade:* gates proporcionais ao risco + aprovacao auditavel (cross 6.7); nunca autonomia total em operacao destrutiva.

5. **Capability scoping by context** — a mesma permissao pode ser concedida ou negada dependendo do contexto (qual usuario, qual projeto, qual horario, qual ambiente). Permissoes binarias globais sao insuficientes para sistemas reais.
   - *Maturidade:* escopo dinamico, concedido just-in-time e revogado apos uso; nunca um conjunto de permissoes "uber" para tudo.

6. **Authorization vs authentication** — separacao clara entre "quem e o agente" (authentication) e "o que esse agente esta autorizado a fazer" (authorization). Confundir os dois e fonte de vulnerabilidades.
   - *Maturidade:* authz separada e granular, independente da authn; nunca "esta autenticado, entao pode tudo".

7. **Audit trail of permission grants** — toda concessao e revogacao de permissao precisa ser registrada com timestamp, agente solicitante, autorizador e justificativa. Sem trail, nao ha accountability.
   - *Maturidade:* trilha imutavel de quem concedeu o que, quando e por que (cross ⌖ Governance & Compliance); nunca concessoes invisiveis.

8. **Least privilege by default** — principio operacional: o agente comeca sem nenhuma permissao e ganha cada uma explicitamente. O oposto (tudo permitido, restringir o que nao pode) e fonte garantida de incidentes.
   - *Maturidade:* negacao por padrao + elevacao explicita, temporaria e logada; nunca conceder amplo "para evitar bloqueios depois".

**Anti-padroes canonicos (Permission):**
- **Privilegio excessivo por default** — agente comeca onipotente, restringe-se depois. Sintoma: primeiro incidente catastrofico. Mitigacao: least privilege by default.
- **Confusao auth vs authz** — authentication tratada como authorization. Sintoma: agente autenticado age fora do mandato. Mitigacao: separacao explicita.
- **HITL ausente em irreversivel** — agente deleta sem perguntar. Sintoma: dado perdido sem recuperacao. Mitigacao: HITL gate obrigatorio em acoes irreversiveis.
- **Audit trail sem owner** — registros existem mas ninguem revisa. Sintoma: accountability declarativa. Mitigacao: revisao periodica de audit log como SLO.
- **Sandbox escape via tool** — tool legitima permite sair do sandbox. Mitigacao: tool sandboxing recursivo.

---

### 2.8 Control — Controle

**Funcao:** Limites operacionais sobre o comportamento do agente em execucao.

**Por que e Harness Dimension separada:** Permission define o que o agente pode fazer; Control define o quanto, com que frequencia e por quanto tempo ele pode fazer. Mesmo acoes permitidas precisam de limites operacionais para evitar runaway loops, custo descontrolado e degradacao de performance para outros usuarios da plataforma. Sem Control, uma unica tarefa mal especificada pode consumir o orcamento do mes ou travar o sistema inteiro.

**Sub-itens canonicos (8):**

1. **Recursion bounds** — limite de profundidade de chamadas recursivas. Define quantos niveis de sub-chamadas, sub-agentes ou sub-tarefas o agente pode disparar, evitando que loops mal projetados ou prompts adversariais induzam recursao infinita que esgota recursos e bloqueia outros workloads.
   - *Maturidade:* profundidade maxima + contagem de iteracoes por loop (cross ➰ Loop Engineering); nunca agente que chama a si mesmo sem teto.

2. **Cost ceilings** — teto de gasto monetario por execucao. Limita o quanto uma execucao pode custar em tokens, chamadas de API pagas e recursos computacionais, abortando a operacao ou pedindo confirmacao humana quando o teto e atingido — protegendo orcamento e tornando custo previsivel.
   - *Maturidade:* orcamento por tarefa que **aborta ao ser atingido** (cross ⌖ Cost & Unit Economics); nunca descobrir o custo so na fatura.

3. **Timeout** — tempo limite de execucao. Define a duracao maxima que uma operacao pode tomar antes de ser interrompida, garantindo que tarefas travadas ou patologicamente lentas nao consumam slots de execucao indefinidamente nem deixem o usuario esperando sem resposta.
   - *Maturidade:* timeouts em camadas (chamada / etapa / tarefa) com fallback; nunca esperar para sempre por uma dependencia.

4. **Circuit breakers / kill switch** — capacidade de parar tudo *agora*, seja por intervencao humana, seja por deteccao automatica de anomalia. Distinto de timeout (que e passivo, baseado em duracao); kill switch e ativo e imediato.
   - *Maturidade:* kill switch acessivel, testado, com estado consistente apos parada; nunca um agente em fuga sem como parar.

5. **Rate limiting** — limite de frequencia de acoes (chamadas por minuto, tokens por hora). Distinto de cost ceiling, que e cumulativo; rate limiting e instantaneo e protege contra runaway loops antes que custo se acumule.
   - *Maturidade:* rate limit por dependencia com backoff; nunca rajadas que derrubam APIs downstream.

6. **Concurrency limits** — quantas execucoes paralelas o agente pode disparar (subagentes, chamadas paralelas, jobs em background). Sem limite, um unico request pode saturar recursos.
   - *Maturidade:* pool com cap de concorrencia + fila; nunca disparar centenas de tarefas paralelas sem limite.

7. **Backpressure / queue management** — quando o agente recebe mais trabalho do que consegue processar, como reagir? Enfileirar? Rejeitar? Degradar? Sem estrategia explicita, o agente trava ou perde requests silenciosamente.
   - *Maturidade:* filas com limite + descarte/priorizacao + sinal de backpressure; nunca aceitar trabalho infinito sem fila nem rejeicao.

8. **Graceful degradation paths** — quando algum limite e atingido, qual o comportamento? Falhar duro? Continuar em modo reduzido? Notificar humano? Definir explicitamente evita comportamento erratico sob pressao.
   - *Maturidade:* modos degradados definidos por cenario de falha (cross ⌖ Failure & Resilience); nunca falha total quando uma dependencia cai.

**Anti-padroes canonicos (Control):**
- **Sem cost ceiling** — runaway loop consome orcamento do mes em horas. Mitigacao: cost ceiling por execucao + alerta de aproximacao.
- **Recursion sem bound** — subagente chama subagente ad infinitum. Mitigacao: recursion_limit duro + alerta de profundidade.
- **Timeout ausente** — task patologica trava worker indefinidamente. Mitigacao: timeout por operacao.
- **Kill switch escondido** — existe no codigo mas operador nao sabe. Mitigacao: kill switch visivel no admin console + teste periodico.
- **Degradacao implicita** — limite atingido, agente faz "algo" sem declarar. Mitigacao: graceful degradation paths explicitos.

---

### 2.9 Observability — Observabilidade

**Funcao:** Visibilidade sobre o que o agente esta fazendo, por que e com qual resultado.

**Por que e Harness Dimension separada:** Agentes baseados em Foundation Models sao caixas-pretas estocasticas — sem instrumentacao dedicada, nao ha como saber por que produziram determinada saida, onde gastaram tokens, ou se a qualidade esta degradando. Observability e a Harness Dimension que torna o agente auditavel e debugavel, transformando comportamento opaco em series temporais analisaveis. Sem Observability, problemas so aparecem como queixas de usuario e a correcao vira tentativa e erro as cegas.

**Sub-itens canonicos (9):**

1. **Structured logging** — logs em formato estruturado, parseaveis e queryaveis. Cada evento da execucao e registrado como objeto tipado com campos consistentes (timestamp, level, agent_id, action, context), permitindo agregacao, filtragem e analise em ferramentas de log analytics sem precisar de regex frageis sobre texto livre.
   - *Maturidade:* schema de log consistente, correlacionavel por trace id; nunca `print()` de texto livre.

2. **Execution traces** — rastros completos da execucao (sequencia de decisoes, chamadas, retornos). Reconstroem a arvore inteira da execucao com pai/filho, latencia por no e payloads de entrada e saida, possibilitando diagnostico cirurgico de qual passo especifico falhou ou degradou em um fluxo de multiplas centenas de operacoes.
   - *Maturidade:* trace distribuido ponta a ponta (estilo OpenTelemetry); nunca registrar so a resposta final.

3. **Aggregate metrics** — metricas agregadas (latencia, custo, taxa de sucesso). Series temporais com percentis (p50, p95, p99), agrupadas por dimensoes relevantes (skill, usuario, tenant, modelo), alimentam dashboards e alertas que detectam tendencias e anomalias antes que se tornem incidentes para o usuario final.
   - *Maturidade:* dashboards de SLIs com series temporais; nunca olhar so casos individuais.

4. **Evaluation / evals** — qualidade da saida, nao so da execucao. Logs dizem "o agente respondeu em 2.3s usando 4k tokens"; evals dizem "a resposta estava correta, alinhada ao objetivo, sem alucinacao". Sem evals, observabilidade e cega quanto ao que mais importa. **Detalhamento canonico em `skills/agent-evaluation-protocol/SKILL.md`.**
   - *Maturidade:* golden datasets + judges + evals em CI e em producao (Eval-Driven Development, cross ⌖ Evaluation & QA); nunca confiar em "parece ok" via inspecao manual.

5. **Replay / debugging** — capacidade de reproduzir uma sessao passada com fidelidade (mesmo input, mesma seed, mesmo contexto) para diagnostico. Sem replay, debugging vira arqueologia.
   - *Maturidade:* replay a partir de trace + seeds capturados (cross ⌖ Determinism Boundary); nunca um bug reproduzivel em prod e nao em dev.

6. **Tracing de decisao (chain-of-thought visibility)** — nao so o que o agente fez, mas por que escolheu fazer assim. Em sistemas estocasticos, observar a saida sem observar o raciocinio e insuficiente para corrigir comportamento. **Este e o sub-item que o Chain-of-Thought explicito (COT-first, ver diretriz em Identity) torna nativamente auditavel:** quando o raciocinio e construido como passos nomeados no harness em vez de delegado ao reasoning nativo opaco, cada decisao vira artefato rastreavel — controle granular substitui a caixa-preta.
   - *Maturidade:* captura de raciocinio/justificativa por decisao (com cuidado de privacidade); COT explicito e observavel > thinking nativo nao-inspecionavel; nunca decisoes como caixa-preta.

7. **Drift detection** — monitoramento de mudancas no comportamento do agente ao longo do tempo (mesmo prompt produzindo respostas distintas, metricas degradando lentamente). Drift silencioso e o pior tipo de bug.
   - *Maturidade:* baseline + alerta de desvio estatistico de metricas/evals; nunca so notar a degradacao via reclamacao de usuario.

8. **Cost attribution** — gasto detalhado por componente (qual skill consumiu quantos tokens, qual usuario gerou qual custo). Sem attribution, otimizacao vira chute.
   - *Maturidade:* custo etiquetado por dimensao de negocio (tarefa/usuario/tenant/skill, cross ⌖ Cost & Unit Economics); nunca custo total opaco e nao-rateavel.

9. **Alerting / SLO breaches** — observabilidade passiva (dashboards) e insuficiente; precisa de alertas ativos quando SLOs sao violados (latencia, qualidade, custo).
   - *Maturidade:* SLOs definidos + alertas acionaveis com runbook; nunca descobrir a queda pelo cliente.

**Anti-padroes canonicos (Observability):**
- **Cego ao raciocinio** — so logging de saida, sem chain-of-thought. Sintoma: bugs estocasticos indebugaveis. Mitigacao: capturar reasoning trace explicitamente.
- **Drift silencioso** — qualidade degrada gradualmente sem alerta. Mitigacao: drift detection automatica + eval continuo + thresholds calibrados.
- **Replay impossivel** — input/state/seed nao capturados. Sintoma: bugs reproduziveis em prod, nao em dev. Mitigacao: replay-fidelity como requisito de captura.
- **Cost attribution opaca** — gasto total visivel, gasto por skill/tenant nao. Mitigacao: attribution por span obrigatorio.
- **SLO sem dono** — metricas existem, ninguem e responsavel. Mitigacao: SLO ownership formal + revisao periodica.
- **Logs sem schema** — texto livre, regex frageis. Mitigacao: structured logging com schema versionado.

---

## 3. Disciplinas irmas materializadas via 9 dimensoes

### 3.1 System Prompt como Artefato de Primeira Classe

System prompt nao e configuracao — e modulo com as mesmas exigencias de codigo:
- Versionamento SemVer.
- Revisao por pares.
- Testes contra suite de evals.
- Documentacao de intencao + changelog.
- Rollout gradual + rollback.
- Ownership explicito.
- **Separacao clara de camadas:** system prompt da plataforma + system prompt do agente especifico + injecoes dinamicas de contexto + input do usuario.
- Ordem de precedencia definida.
- Prompt injection tratada como ameaca de seguranca (cross Lente 16).

### 3.2 RAG como Subsistema Proprio

Decisoes explicitas materializadas como sub-itens de Context:
- **Chunking strategy** (tamanho, overlap, fronteiras semanticas, metadata por chunk).
- **Embedding model** (dimensao, custo, qualidade semantica, multilingue, versionamento + reindexacao planejada).
- **Vector store** (cross Lente 3 — tipo indice, metrica similaridade, filtros metadata, escalabilidade).
- **Retrieval strategy** (top-k / hybrid search semantico+keyword / re-ranking cross-encoder / query rewriting / HyDE / multi-query).
- **Contexto no prompt** (janela, priorizacao, compressao, citacao fonte).
- Guardrails contra prompt injection via documento recuperado.
- **Quality metrics** (recall, precision, groundedness, citation accuracy, answer relevance).
- Loop de melhoria a partir de falhas observadas.

### 3.3 Tool Use / Function Calling como Superficie Critica

Sub-itens de Skills + Protocols + Permission:
- Schema das ferramentas expostas ao modelo.
- Descricoes como prompt implicito.
- Validacao de argumentos.
- Sandboxing da execucao.
- Observabilidade per tool call.
- Caps de iteracao + custo.
- Erros como sinal para o modelo (vs crash silencioso).

### 3.4 Context Engineering como Disciplina Irma do Prompt Engineering

Sub-itens de Context:
- Montar dinamicamente contexto otimo (system prompt + instrucoes + few-shot examples + RAG docs + historico + estado ferramenta + metadata usuario).
- Dentro de orcamento tokens + latencia.
- Trade-offs explicitos custo / qualidade / determinismo.

---

## 4. Principios transversais (10)

Estes principios atravessam **todas as 9 dimensoes** simultaneamente — nao cabem em dimensao unica mas estruturam o desenho de cada uma:

1. **Least privilege** — comecar restrito, conceder explicitamente.
2. **Defense in depth** — multiplas camadas independentes de protecao.
3. **Fail closed, not open** — quando algo da errado, recusar e mais seguro que continuar.
4. **Explicit over implicit** — comportamento implicito e fonte de bugs; explicitar e caro mas saudavel.
5. **Human in the loop for high-blast-radius** — acoes irreversiveis pedem confirmacao.
6. **Observability as first-class concern** — se nao foi observado, nao aconteceu.
7. **Idempotencia por padrao** — operacoes repetidas devem ter mesmo efeito.
8. **Reversibilidade quando possivel** — desenhar para conseguir desfazer.
9. **Composability** — pilares e detalhes devem compor, nao conflitar.
10. **Evolvability** — arquitetura precisa evoluir; nao pode ser monolito imutavel.

---

## 5. Mecanismos transversais (11)

Distintos dos principios transversais (que sao posturas), os mecanismos sao **substratos de implementacao concretos** — pecas de infraestrutura atraves das quais multiplas dimensoes se materializam simultaneamente:

### 5.1 Hooks / event interception

Pontos de insercao em torno de eventos do ciclo de execucao (antes/depois de tool call, ao receber prompt, ao parar, ao iniciar sessao). Substrato mais generico para impor politicas em runtime sem reescrever o agente.

- **Permission** — PreToolUse hooks bloqueiam comandos perigosos.
- **Control** — Stop hooks interrompem em runaway.
- **Observability** — PostToolUse hooks emitem eventos estruturados.
- **Communication** — UserPromptSubmit hooks injetam contexto.
- **Identity** — SessionStart hooks carregam system prompt versionado.

### 5.2 Tracing distribuido e spans

Estrutura hierarquica de spans aninhados representando a arvore causal completa.

- **Observability** — series temporais com percentis por span.
- **Control** — orcamento por span permite abortar sub-arvores.
- **Permission** — span carrega sujeito autenticado + audit nativo.
- **Communication** — spans compartilhados entre humano e agente para debug colaborativo.
- **Memory** — replay fiel exige trace com contexto e seeds capturados.

### 5.3 Schemas / type contracts

Definicao formal e validavel da forma de dados que atravessam fronteiras (JSON Schema, Protobuf, GraphQL SDL, tipos TypeScript exportados).

- **Protocols** — toda chamada externa validada antes do despacho.
- **Skills** — inputs/outputs tipados sao pre-condicao para composicao.
- **Memory** — entradas declaram schema versionado.
- **Communication** — mensagens entre agentes seguem schema.
- **Observability** — eventos de log estruturado tem schema.

### 5.4 Sandbox / isolamento de execucao

Ambiente confinado (container, VM, worker isolado, jail) com recursos limitados e escape bloqueado.

- **Permission** — restricoes de filesystem/rede/processo impostas pelo runtime.
- **Control** — limites de CPU/memoria/FDs/PIDs.
- **Skills** — skills de terceiros executadas em sandbox com trust level menor.
- **Observability** — todo IO no fronteira do sandbox e interceptavel.
- **Identity** — sandbox carrega credenciais; escape perde identidade autenticada.

### 5.5 Audit log / event sourcing

Stream append-only e imutavel de eventos significativos com timestamp, ator, acao, payload e referencia ao evento causador. Nao e log para humano ler — e a fonte de verdade da historia do sistema.

- **Observability** — retencao longa e replay confiavel.
- **Permission** — concessoes/revogacoes auditaveis.
- **Memory** — memoria persistente derivada via projecao tem provenance nativo.
- **Control** — replay permite simular intervencoes.
- **Identity** — continuidade entre versoes exige historico imutavel.

### 5.6 Feature flags / policy engine

Sistema declarativo que avalia regras em runtime para decidir comportamento sem deploy de codigo.

- **Permission** — capability scoping por contexto expresso como policy.
- **Control** — rate limits / cost ceilings / timeouts tunados sem redeploy.
- **Identity** — comportamento por tenant declarado como policy (white-label).
- **Skills** — gradual rollout / A/B testing / kill switch por flag.
- **Observability** — metricas segmentadas por valor de flag.

### 5.7 Queues / message bus

Substrato assincrono que desacopla produtor de consumidor com garantias de entrega (at-least-once, exactly-once, ordering).

- **Control** — backpressure natural + concurrency limits.
- **Communication** — coordenacao multi-agente assincrona durable.
- **Protocols** — entrega assincrona com retry e DLQ.
- **Observability** — lag da fila como metrica de saude.
- **Memory** — fila de eventos alimenta projecoes confiaveis.

### 5.8 Secrets vault / credential broker

Componente dedicado que armazena credenciais e as entrega just-in-time com escopo e TTL controlados.

- **Permission** — escopo minimo + expiracao automatica.
- **Identity** — identidade externa gerenciada centralmente.
- **Protocols** — auth injetada no momento da invocacao.
- **Observability** — uso auditado no vault.
- **Skills** — skills declaram escopos necessarios; broker concede.

### 5.9 Caching (em multiplas camadas)

Armazenamento de resultados intermediarios (prompt cache, tool call result, embedding, RAG response) com politica de invalidacao explicita.

- **Context** — prompt caching reaproveita prefixos.
- **Memory** — cache de leitura acelera entradas quentes.
- **Control** — cache hit converte chamada cara em barata.
- **Observability** — cache hit rate por dimensao.

### 5.10 Retry com backoff e idempotencia

Politica estruturada de retry (exponencial + jitter + teto) acoplada a idempotencia (mesmo input = mesmo efeito mesmo se N vezes).

- **Protocols** — falhas transitorias reabsorvidas.
- **Control** — backoff protege downstream de retry-storm.
- **Communication** — entrega idempotente entre agentes elimina duplicacao.
- **Observability** — retry rate por destino sinaliza saude.

### 5.11 Embeddings e vector store

Representacao densa de texto/codigo/conteudo em vetores de alta dimensao com busca por similaridade.

- **Context** — RAG depende de embeddings de qualidade.
- **Memory** — memoria associativa por similaridade.
- **Skills** — capability discovery por matching semantico.
- **Observability** — drift semantico como sinal precoce.

---

## 6. Anti-padroes transversais (alem dos por-dimensao)

Anti-padroes que cruzam multiplas dimensoes simultaneamente — frequentes na pratica industrial:

1. **Lethal trifecta** — dado sensivel + saida externa + execucao nao auditada coincidem. Sintoma: exfiltracao silenciosa. Mitigacao: defense in depth nas tres pontas; impossibilidade de coincidencia simultanea sem aprovacao.
2. **Cargo cult harness** — copia 9 dimensoes como checklist sem entender por que cada uma existe. Sintoma: superficie cresce, valor nao. Mitigacao: cada dimensao adicionada deve declarar problema concreto que resolve.
3. **Pilares independentes na pratica** — modelagem trata dimensoes como modulos isolados; implementacao bate em bugs nas costuras. Mitigacao: matriz de cruzamento entre dimensoes explicita.
4. **Otimizar uma dimensao, quebrar outra** — endurecer Permission quebra Communication (agente recusa demais), reforcar Control quebra Observability (logs perdidos). Mitigacao: SLOs por dimensao revisados em conjunto.
5. **Harness fixo, modelo trocado** — Core (LLM) trocado, harness nao reavaliado, performance degrada. Mitigacao: harness review obrigatorio em troca de modelo.
6. **Identity ausente em multi-agent** — agentes nao se distinguem, conflitos invisiveis. Mitigacao: agent card / agent identity como pre-requisito de qualquer sistema multi-agent.
7. **Reasoning caixa-preta / native-thinking opaco** — delegar o raciocinio ao thinking nativo/interno do modelo (nao-inspecionavel) em vez de construir CoT explicito no harness, especialmente em produto que exige auditabilidade/determinismo/compliance. Sintoma: decisoes nao-rastreaveis, impossivel depurar por que o agente decidiu X, controle grosso em vez de granular. Mitigacao: hierarquia canonica de reasoning control (`cot_explicit_native_off` default > `direct_no_cot_native_off` > `native_reasoning_on` so com rationale registrado); reasoning nativo e o ultimo recurso, nunca o caminho facil (cross Determinism Boundary + Observability 9.6 + Loop Engineering).

---

## 6.5 Camadas Transversais (a fisiologia do harness)

> **Natureza (v1.32.0+):** enquanto as 9 dimensoes sao a **anatomia** do harness (o que ele *e*) e os 11 mecanismos transversais (§5) sao os **substratos de implementacao** (as pecas de infra), as **Camadas Transversais** sao a **fisiologia** — camadas que **atravessam varias dimensoes ao mesmo tempo** e descrevem como o sistema **se move, se defende, confia, converte incerteza em contrato, sobrevive a falhas, paga suas contas, prova que funciona, responde por si e envelhece sem apodrecer**. Cada camada consome varias dimensoes simultaneamente e — quando o projeto ja tem uma lente canonica dedicada a ela — **ancora naquela lente sem duplicar sua profundidade**. Esta secao existe para **blindar a modelagem**: nenhuma dessas camadas pode escapar quando a Lente 21 modela um harness. E aditiva aos invariantes (§10) — nao renomeia nem remove nada.

Um harness maduro e aquele em que **cada dimensao foi projetada deliberadamente** *e* **cada camada transversal foi instanciada concretamente** — nao como prosa generica, mas materializada em contratos, matrizes, catalogos de falha, orcamentos, suites de eval e trilhas de auditoria.

### T.0 System Planes Integration — *onde o harness toca o mundo*

- **Pergunta central:** onde o harness encosta em sistemas, dados e pessoas reais?
- **Consome:** todas as dimensoes (uma por fronteira).
- **Lar canonico:** **capacidade `/system-planes` + skill `harness-integration-planes`** (14 Integration Planes + matriz Plane x Dimension + failure modes + stack bindings). Esta camada e a **skill irma** — nao duplicar aqui; ao modelar harness, consultar os planes ativos.

### T.1 Loop Engineering — *o motor do tempo*

- **Pergunta central:** o que move o agente de um passo ao proximo, e o disciplina a parar na hora certa?
- **Conceitos centrais:** condicoes de parada redundantes (sucesso verificado + teto de iteracoes 8.1 + teto de custo 8.2 + timeout 8.3 + no-progress guard); loop canonico perceive->reason->act->observe->stop-check; reflection/self-critique; plan-act-observe; fan-out/fan-in com cap de concorrencia (8.6); outer vs inner loops; human-in-the-loop checkpoints (6.7/7.4); budget-aware iteration; idempotencia e retomada (resumability); convergencia e estabilidade (memoria do que ja foi tentado/rejeitado, criterio de parada monotonico).
- **Consome:** todas as 9 dimensoes a cada iteracao (Control fornece a maioria das condicoes de parada).
- **Anti-padroes:** loop infinito, runaway cost, patinagem (no-progress), oscilacao, desistencia precoce, fan-out descontrolado, loop cego (age sem observar), replay destrutivo.
- **Lar canonico na modelagem:** **Lente 13 (Orchestration)** — workflows/sagas/HITL/retry policies; a Lente 21 modela o loop agentico e ancora em L13.
- **Escada de complexidade + right-sizing (v1.52.0+):** encaixar cada componente no nivel minimo que resolve — chamada LLM simples -> saida estruturada -> agente com tools -> agente com estado -> orquestracao multi-agente (arquetipos de grafo: router/intent-dispatch, subgrafos, interrupt HITL); escalada de degrau e human-gated. Como o harness fornece o raciocinio (CoT explicito), o modelo de cada no e escolhido por escrita/processamento/tool-calling, nao por reasoning — tiering por no. Detalhamento em `harness-production-protocol` parte 02 (escada + arquetipos de grafo) + parte 03 (right-sizing); eixos v1.52.0+ da Lente 21.

### T.2 Trust & Provenance Spine — *a coluna da confianca*

- **Pergunta central:** em que o agente pode confiar, e quanto?
- **Conceitos centrais:** trust labels (`trusted`/`semi-trusted`/`untrusted`) que **modulam a autoridade** do conteudo (dado untrusted nunca vira instrucao — base anti-injection); provenance propagation (taint tracking — B derivado de A herda o pior trust level de A); attribution & citation; trust-gated action (Permission consulta o trust level antes de liberar acao sensivel).
- **Consome:** Context (2.5), Memory (3.5), Skills (4.7), Protocols (05), Permission (07) — so existe atravessando todas ao mesmo tempo (por isso *spine*).
- **Lar canonico na modelagem:** **Lente 16 (Risks)** (anti-injection) + **Lente 28 (Privacy)** (proveniencia de dados pessoais); a Lente 21 declara a coluna e ancora em L16/L28.

### T.3 Determinism Boundary — *a fronteira estocastico<->deterministico*

- **Pergunta central:** onde o estocastico do modelo vira o determinismo exigido pelos sistemas?
- **Conceitos centrais:** contratos de saida estruturada (o "conversor" — cross Protocols 5.1/5.2); golden datasets e reprodutibilidade (seeds + replay 9.5); **zonas deterministicas vs estocasticas** (logica critica/orquestracao/billing em codigo deterministico; modelo confinado as zonas onde a variabilidade e aceitavel); degradacao deterministica (fallback codificado, nao outra tentativa estocastica infinita). **E aqui que a diretriz COT-first (ver Identity) ancora do lado da modelagem:** desabilitar o reasoning nativo e construir o encadeamento de pensamento explicito confina o raciocinio a passos inspecionaveis e determinizaveis, movendo a fronteira estocastica para longe da logica de controle. A hierarquia canonica (`cot_explicit_native_off` > `direct_no_cot_native_off` > `native_reasoning_on` com rationale) trata o reasoning nativo como ultimo recurso — quanto mais longe o raciocinio fica da caixa-preta, mais determinizavel a fronteira.
- **Consome:** Protocols (05), Skills (04), Control (08), Observability (09).
- **Lar canonico na modelagem:** **Lente 10 (Structural/Semantica — stochastic/deterministic boundary)** + SDD (`sdd-stochastic`); a Lente 21 declara a fronteira e ancora em L10.

### T.4 Failure & Resilience — *o que acontece quando quebra*

- **Pergunta central:** o que quebra, com que impacto, e como volta?
- **Conceitos centrais:** failure mode catalog (FMEA para agentes); blast radius containment (bulkheads por tenant/tarefa); graceful degradation (8.8); retry/backoff/idempotencia (cross mecanismo 5.10); recovery & self-healing; chaos & fault injection dos planes criticos.
- **Consome:** Protocols (05.5 circuit breaking), Control (08), e cada plane (System Planes) tem seus failure modes.
- **Lar canonico na modelagem:** **Lente 22 (Systems)** (resiliencia/topologia) + **Lente 14 (Coupling)** (blast radius) + **Lente 12 (Integrations)** (circuit breaker/sandbox parity); a Lente 21 ancora nelas.

### T.5 Cost & Unit Economics — *quanto custa cada unidade de trabalho*

- **Pergunta central:** quanto custa cada unidade de trabalho, ponta a ponta?
- **Conceitos centrais:** unit economics por tarefa (tokens + tools + retries + sub-agentes, com p50/p95); cost attribution multidimensional (usuario/tenant/feature/skill/plane — estende 9.8); budget enforcement em camadas (requisicao/sessao/usuario/org — estende 8.2 e L.8); cost-quality tradeoff (roteamento por valor — tarefa barata -> modelo barato); margin protection & anomaly detection (alerta em tempo real + kill por orcamento 8.4).
- **Consome:** Control (08), Observability (09).
- **Lar canonico na modelagem:** **Lente 19 (Cost)** — unit economics/FinOps/margem por tenant; a Lente 21 declara os drivers de custo do harness e ancora em L19.

### T.6 Evaluation & QA — *como sabemos que esta bom*

- **Pergunta central:** como provamos a qualidade de um sistema nao-deterministico?
- **Conceitos centrais:** 4 dimensoes ortogonais de avaliacao (qualidade da saida / uso correto de tools/trajetoria / seguranca-alinhamento / custo-latencia); golden datasets; 3 modos de julgamento (regra deterministica / LLM-as-judge / humano); evals offline (CI) e online (producao); adversarial & red-team evals; verifiability-first (sucesso *verificavel*, nao so plausivel).
- **Consome:** Observability (9.4), Skills (04).
- **Lar canonico:** **skill `agent-evaluation-protocol` (EDD) — ja profunda; NAO duplicar aqui** + **Lente 08 (Tests)** (evals IA em CI) + **Lente 17 (Observability)** (evals online). A Lente 21 declara a disciplina EDD e ancora nessas.

### T.7 Governance & Compliance — *quem responde pelo que o agente faz*

- **Pergunta central:** quem responde, legal e organizacionalmente, pelo comportamento do agente?
- **Conceitos centrais:** audit trail end-to-end (decisao->acao->resultado->responsavel — estende 7.7 e 9.2); data governance & privacy (LGPD/GDPR — classificacao/minimizacao/consentimento/direito ao esquecimento, cross 3.4); accountability & RACI (todo agente em producao tem owner humano); policy as code (guardrails aplicados em runtime + testados em CI); model & decision transparency (explicar decisao a regulador/usuario afetado, cross 9.6).
- **Consome:** Permission (07), Observability (09), Memory (03).
- **Lar canonico na modelagem:** **Lente 20 (Governance)** + **Lente 28 (Privacy)**; a Lente 21 ancora nelas.

### T.8 Evolution & Lifecycle — *como o harness muda no tempo sem se quebrar*

- **Pergunta central:** como o harness inteiro evolui com seguranca (incluindo o upgrade do proprio Foundation Model)?
- **Conceitos centrais:** versionamento do harness inteiro (prompt canonico 1.1 + skills 4.6 + contratos 5.3 como conjunto coerente, com SemVer); model upgrade & migration (suite de eval de regressao antes de promover; canario/shadow); backward compatibility & deprecation (sucessor declarado + janela; strangler fig); progressive delivery (canario/flags/shadow + rollback rapido + DORA); self-improvement loop / meta-loop (aprende com falhas 3.2 e melhora skills/prompts 4.3 — sempre com gate humano + eval antes de promover).
- **Consome:** Identity (01, continuity 1.7), Skills (04), Protocols (05).
- **Lar canonico na modelagem:** **Lente 18 (Evolution)** + **Lente 25 (Release)**; a Lente 21 ancora nelas.

### T.9 Security & Threat Modeling — *o adversario no loop*

- **Pergunta central:** quem ataca o agente, e como ele resiste?
- **Conceitos centrais:** STRIDE adaptado a agentes; prompt injection (direta/indireta); data exfiltration via output; tool/skill abuse; supply chain (skills/MCP de terceiros); jailbreak/guardrail evasion; postura defense-in-depth + assume-breach + red-team continuo + cobertura OWASP LLM Top 10.
- **Consome:** Identity (01), Context (02), Permission (07), Skills (04) + Trust & Provenance Spine.
- **Lar canonico:** **capacidade `/security` + skill `security-domains`** (12 Security Domains + threat model + OWASP) + **Lente 16 (Risks)**. Esta camada e uma **capacidade transversal propria** — nao duplicar; ao modelar harness, consultar `core/security/` quando materializado.

> **Regra de blindagem da modelagem (canonica):** ao modelar a Lente 21, o agente da lente **percorre estas 10 camadas transversais** (T.0-T.9) como checklist obrigatorio — para cada uma, declara como o harness a instancia OU ancora explicitamente na lente-lar (marcando `not_applicable` com justificativa quando genuinamente nao se aplica). Camada transversal silenciada sem justificativa e finding do `wave-reviewer` (`transversal_layer_gap`, severidade `medium`). Isso garante que Loop, Trust, Determinism, Failure, Cost, Evaluation, Governance, Evolution e Security **nunca escapem** da modelagem de harness sem virar feature nova.

---

## 7. Suposicoes implicitas (meta-analise)

Toda arquitetura faz suposicoes que precisam ser explicitadas. Os agentes que consomem esta skill devem reconhece-las ao modelar/implementar:

1. **Foundation Model e confiavel e estavel.** Na pratica, modelos sao atualizados, tem jailbreaks, vieses, podem ser desligados. Mitigacao: harness assume Core como plataforma que muda sob seus pes.
2. **Os pilares sao independentes.** Na pratica, sobrepoem fortemente (Memory/Context, Skills/Protocols, Permission/Control, Identity/Permission). Modularizar e util para pensar; implementar como modulos isolados gera bugs nas costuras.
3. **Existe um unico agente, nao um sistema de agentes.** Sistemas multi-agente sao a norma. Comunicacao inter-agente, conflitos, hierarquias, autonomia parcial sao temas proprios.
4. **O ambiente e estatico e bem-comportado.** APIs caem, schemas mudam, usuarios enviam lixo, ambientes falham. Resiliencia precisa ser Harness Dimension transversal.
5. **O agente e benigno por padrao.** Adversarios manipulam (prompt injection, data poisoning), agente converge para comportamento indesejado (reward hacking, specification gaming).
6. **O usuario sabe o que quer.** Na pratica, usuarios sao ambiguos. Reforca Communication.
7. **Custo e latencia sao variaveis a otimizar, nao restricoes duras.** Em sistemas reais, custo/latencia *definem o produto*. Economics pode ser Harness Dimension propria.

---

## 8. Pontos cegos canonicos

Zonas obscuras mesmo com 9 dimensoes — agentes consumidores reconhecem como **fronteira de pesquisa**, nao como falha:

1. **Aprendizado e evolucao do agente** — fine-tuning, auto-revisao de skills, acumulacao de exemplos. Pode-se nomear como **Learning** ou **Evolution** dimension.
2. **Custo cognitivo do operador humano** — cada decisao impoe carga sobre quem opera. Principio transversal de minimizacao.
3. **Governanca e accountability** — quem e responsavel quando o agente erra. Harness suporta governanca via audit/attribution/explicability.
4. **Multi-tenancy e isolamento entre usuarios** — perpassa Memory, Context, Permission, Observability.
5. **Sustentabilidade ambiental e impacto** — custo de energia. Custo presente; custo ambiental nao.
6. **Internacionalizacao e localizacao** — idioma, timezone, moeda, formatos, convencoes. Cabe em Identity/Context mas merece reconhecimento.
7. **Versionamento e ciclo de vida do agente como um todo** — deploy de nova versao precisa migrar memoria, contexto, identidade, integracoes.
8. **Reversibilidade e undo** — categorizar acoes por reversibilidade orienta HITL gates.

---

## 9. Como esta skill e consumida pelos agentes

### 9.1 Pelo `briefing-harness`

1. Le esta skill integralmente.
2. Detecta agentes mencionados no briefing.
3. Para cada agente detectado:
   - Cria pasta `core/harness/agents/{agent-id}/`.
   - Materializa `_harness.md` com **9 secoes (uma por dimensao)**.
   - Em cada secao, lista **sub-itens canonicos com 2-4 linhas tecnicas** sobre o que o briefing diz vs o que falta (sugestao foresight).
   - Inclui bloco de **anti-padroes possiveis para este agente neste projeto** (recombinacao cirurgica dos anti-padroes canonicos com contexto do projeto).
   - **Nao escreve system prompt na integra** — apenas diretrizes ricas.
   - Adiciona notas `> Para detalhamento na modelagem (Lente 21): ...`.
4. Materializa arquivos auxiliares (`_9-dimensions-coverage.md`, `_cross-cutting-mechanisms.md`, `_meta-analysis.md`) quando modo `enrich`.
5. Apresenta sistematizacao preview ao operador antes de gravar (human-gate).

### 9.2 Pelo `lens-21-harness`

1. No passo 4.6 (Consulta ao Portal), agora tambem consulta esta skill protocolar.
2. Quando `core/harness/` esta canonizado no briefing, le integralmente como input empirico prioritario.
3. Modela as **9 dimensoes** como secoes do output da lente (alem dos eixos do DAG).
4. Para cada dimensao, declara modelo agnostico de stack (sub-itens aplicaveis ao projeto, criterios de qualidade, NFRs especificos).
5. Anti-padroes canonicos viram **risks declarados** com mitigacoes cross-Lente 16.

### 9.3 Pelo `impl-eval-executor` + `lens-08-tests`

1. Consulta sub-item **Observability.evals** + skill `agent-evaluation-protocol`.
2. Mocks para componentes estocasticos (Lente 8) mapeam a **Memory.failure_recording** + **Observability.replay**.

### 9.4 Pelo `wave-reviewer` / `spec-reviewer`

1. Reviewers validam **cobertura das 9 dimensoes** quando lente/spec toca harness AI.
2. Dimensao ausente sem justificativa = finding `harness_dimension_gap` severidade `medium`.
3. Anti-padrao declarado no `core/harness/` que reaparece na modelagem sem mitigacao = finding `unmitigated_harness_antipattern` severidade `high`.

---

## 10. Invariantes desta skill (versionamento)

- **Termos canonicos preservados na integra.** As 9 dimensoes, os 70 sub-itens (Context passou a 9 sub-itens em v1.32.0 com a promocao de **Cross-model context**), os 10 principios transversais, os 11 mecanismos transversais e as 10 **Camadas Transversais** (§6.5) sao **vocabulario canonico do plugin** — nao renomeaveis localmente. Renomeacao exige bump major + migracao.
- **Enriquecimento e aditivo, nunca subtrativo (v1.32.0).** Os sinais de **Maturidade** por sub-item, a diretriz **COT-first** e a secao **Camadas Transversais** foram *adicionados* sem remover nem resumir nada do catalogo pre-existente. Extensao futura segue a mesma regra.
- **Anti-padroes sao extensiveis.** Cada projeto pode adicionar anti-padroes proprios em `core/harness/_meta-analysis.md`, mas o catalogo base desta skill e invariante.
- **Sub-itens podem ser ignorados por projeto.** Projeto sem RAG ignora Context.retrieval; projeto sem multi-tenancy ignora Memory.tenant_namespace. Marcar como `not_applicable` com justificativa, **nao remover do catalogo**. Idem para Camadas Transversais.
- **Ordem das dimensoes e fixa.** Identity -> Context -> Memory -> Skills -> Protocols -> Communication -> Permission -> Control -> Observability. Reflete cadeia causal canonica.
- **A diretriz COT-first e condicional, nao dogma.** Default para agentes de producao com exigencia de controle/auditabilidade/compliance = COT explicito + reasoning nativo desligado. Quando a tarefa se beneficia de thinking nativo (exploracao aberta, baixa exigencia de auditabilidade), o operador pode opta por ele. A postura e proposta, nunca imposta cegamente.

---

## 11. Referencias cruzadas canonicas

- **Skill irma:** `skills/harness-integration-planes/SKILL.md` (14 planes externos onde o harness se encaixa).
- **Skill irma:** `skills/agent-evaluation-protocol/SKILL.md` (detalha sub-item Observability.evals como disciplina propria).
- **Lente consumidora:** Lente 21 (Harness Engineering AI/Agentic) — Onda 6.
- **Lente irma:** Lente 16 (Risks) — anti-padroes desta skill viram threats modelados.
- **Lente irma:** Lente 17 (Observability) — sub-itens da dimensao 9 sao detalhados na Lente 17.
- **Lente irma:** Lente 13 (Orchestration) — workflows agenticos atravessam multiplas dimensoes.
- **Lente irma:** Lente 8 (Tests) — mocks para componentes estocasticos (cross Memory + Observability).
- **Empirical Canonical:** `core/harness/` (apontado pelo briefing via `/canonize` quando aprovado).
- **Briefing:** apontamento canonico ao `core/harness/` declara `canonical_topic: harness_design` no header dos artefatos.
