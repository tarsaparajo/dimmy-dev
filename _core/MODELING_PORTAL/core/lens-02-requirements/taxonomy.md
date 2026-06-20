---
type: lens_portal_taxonomy
substrate_status: monolith
lens_number: 2
lens_slug: "requirements"
lens_name: "Modelagem de Requisitos"
wave: 0
portal_version: "1.1.0"
last_updated_at: "2026-05-28"
plugin_introduced_at: "1.13.0"
plugin_compatible_since: "1.13.0"
---

# Portal Taxonomico — Lente 02: Modelagem de Requisitos

**Tipo:** Documento canonico de lente — vocabulario, praticas, anti-padroes, heuristicas, gatilhos, conexao inter-lente.
**Consumidor primario:** agente `lens-02-requirements` (passo 4.6).
**Consumidores secundarios:** `phase-2-orchestrator`, `evolving-feature`, `evolving-bugfix`, `wave-reviewer` (categoria `lens_portal_compliance`), `spec-reviewer`, `portal-reviewer`.
**Companheiro:** `_core/MODELING_PORTAL/core/lens-02-requirements/axis-cross.md`.

---

## Filosofia

Esta lente formaliza o **contrato de problema-a-resolver** antes da modelagem tecnica. Requisitos sao a interface entre **discovery** (descobrir o problema — Lente 24 e Lente 15) e **producao** (resolver tecnicamente — todas as lentes downstream). Sem requisito explicito, modelagem vira adivinhacao; com requisito mal formulado, modelagem produz solucao para problema errado.

**Posicao na Pipeline:**
- **Onda:** 0 (Enquadramento estrategico do produto)
- **Predecessoras:** Lente 24 (Posicionamento), Lente 15 (Oportunidades)
- **Sucessoras:** todas as lentes downstream consomem requirements como input estruturado
- **Fase 2 pos-Stack Gate:** Nao — esta lente permanece agnostica de stack

---

## Metodos e frameworks aplicaveis

### Disciplinas formais (canonical)

- **Requirements-Driven.** Disciplina classica de requisitos formalizados com IDs, rastreabilidade e versionamento (raizes em IEEE 830 / ISO 29148). Aplica em produtos regulados / mission-critical / com SLAs contratuais.
- **Goal-Oriented Requirements Engineering (KAOS, i*).** Disciplinas formais para decomposicao de goals em sub-goals com responsabilidades. Aplica em dominios criticos / aeronautica / saude / nuclear / defesa.
- **Volere Requirements Specification Template (Robertson & Robertson).** Template formal canonico com 27+ secoes (purpose, stakeholders, functional, NFR, restricoes, premissas, fit criteria). Alternativa estruturada a IEEE 830. Aplica em arquetipo Regulado/Mission-Critical.

### Filtros de qualidade por unidade

- **INVEST (Bill Wake).** Cada story deve ser Independente, Negociavel, Valiosa, Estimavel, Small, Testavel. Aplica como gate de aceitacao de story antes de execucao.
- **3C (Card, Conversation, Confirmation) — Ron Jeffries.** Story como pretexto para conversa (Card), conversa rica de discovery (Conversation), criterios de aceite explicitos (Confirmation). Aplica como mindset de uso de stories.

### Tecnicas de priorizacao

- **MoSCoW (DSDM Consortium).** Classificacao em Must-have, Should-have, Could-have, Won't-have-this-time. Aplica para governar escopo de release e explicitar o que ficou de fora sem ambiguidade.
- **Kano (Noriaki Kano).** Classificacao por tipo de expectativa do usuario — basicos (must-be), performance (linear), atrativos (delighters), indiferentes, reversos. Aplica para orientar investimento diferenciado entre o que sustenta o produto e o que diferencia.
- **RICE (Intercom).** Pontuacao por Reach × Impact × Confidence / Effort. Aplica em priorizacao baseada em valor de produto com effort estimado.
- **WSJF (Weighted Shortest Job First) — SAFe.** Cost of Delay / Job Duration. Aplica em pipelines com fluxo continuo onde sequenciamento importa (ligacao com SAFe / Lean / Theory of Constraints).
- **Cost of Delay (Don Reinertsen).** Calculo do custo financeiro / estrategico de adiar entrega. Input para WSJF, mas tambem util como heuristica isolada.

### Discovery estruturada

- **User Story Mapping (Jeff Patton).** Mapeamento de backbone (user activities) + walking skeleton + release slices em quadro bidimensional. Aplica para descobrir negative scope visualmente + sequenciar release por valor.
- **Impact Mapping (Gojko Adzic).** Why → Who → How → What. Conecta business goal a ator a impacto a entregavel. Aplica como ponte entre Lente 24 (Positioning) e Lente 02 — exatamente o ponto onde requirements emergem de business outcomes.
- **Jobs-to-be-Done (JTBD) — Christensen / Ulwick.** Captura progresso que persona quer alcancar em situacao especifica. Aplica como formato alternativo a user stories quando contexto motivacional importa mais que atributos da persona.
- **Outcome-Driven Innovation (Anthony Ulwick).** Discovery baseada em outcomes ("statements of desired outcome") medidos por satisfaction + importance. Aplica em produtos B2C / consumer com inovacao incremental.
- **Opportunity Solution Tree (Teresa Torres).** Outcome → opportunities → solutions → experiments. Estrutura de discovery continua. Aplica em produto modernos com cultura discovery-led.
- **Event Storming (Alberto Brandolini).** Workshop colaborativo de descoberta com eventos de dominio + comandos + atores + politicas + read models + hotspots. Aplica em produtos complexos com fluxos cross-domain. **Cross-reference com lens-01-domain (descoberta de bounded contexts) e lens-11-events (descoberta de eventos de dominio).**

### Validacao e hipoteses

- **Lean Hypothesis Canvas.** Formato "We believe X. We'll know we're right when Y observable in Z timeframe." Aplica em early-stage para virar hipoteses em pre-requirements testaveis. Liga a Lean Startup (Eric Ries).
- **Spec by Example / ATDD (Acceptance Test-Driven Development) — Gojko Adzic / Lisa Crispin.** Criterios de aceite como exemplos executaveis. Aplica em fluxos com regras complexas onde exemplos comunicam melhor que descricao narrativa.
- **Behavior-Driven Development (BDD) — Dan North.** Given/When/Then como linguagem ubiqua compartilhada entre negocio e tecnologia. Aplica como formato de AC executavel. **Cross-reference com lens-04-behavior.**

### Alinhamento estrategico

- **OKRs (Objectives + Key Results) — Andy Grove / John Doerr.** Alinhamento estrategico que vira fonte de requirements de alto nivel. Aplica em produtos com governance maduro. Liga origem "top-down de produto" no DAG.
- **North Star Metric + Counter-metrics.** Single metric que captura value delivered + counter-metrics que previnem otimizacao perversa. Aplica como ancora de Definition of Success.

### NFRs operacionais

- **Fitness Functions (Neal Ford / Building Evolutionary Architectures).** NFRs automatizadas em CI (latencia p95, cobertura, complexidade ciclomatica, acoplamento, drift). Aplica quando NFR e parte do contrato de qualidade continua, nao so design-time (ligacao com lens-08-tests + lens-17-observability).
- **Google SRE SLI/SLO/SLA framework.** SLI (Service Level Indicator) e metrica observada; SLO (Service Level Objective) e meta interna com error budget; SLA (Service Level Agreement) e contrato externo com penalidade. Trio canonico — vocabulario rigoroso evita confusao.

---

## Vocabulario canonico (ubiquitous language da lente)

### Requirement e variantes

- **Requirement** (canonico) — necessidade funcional ou nao-funcional declarada. Sinonimo aceito: "necessidade". Sinonimo rejeitado: "feature" (pertence a Commercial). NUNCA confundir com "user story" (story e formato; requirement e conteudo).
- **Functional Requirement (FR)** — capacidade que o sistema deve ter (CRUD, fluxo, calculo). Resposta para "o que o sistema faz".
- **Non-Functional Requirement (NFR)** — caracteristica de qualidade transversal (performance, seguranca, escalabilidade, usabilidade, manutenibilidade, observabilidade). Sem sinonimo curto canonico — sempre por extenso ou sigla NFR. Sinonimo rejeitado: "quality attribute" (correto em SEI / arquitetura, mas portal canoniza NFR).
- **Constraint** — restricao tecnica, comercial, regulatoria, organizacional imposta de fora. **Distinto de NFR:** NFR e qualidade desejada; constraint e restricao imposta (ex.: "deve rodar em Postgres" e constraint; "p95 < 200ms" e NFR).
- **Assumption** — premissa explicitada que deve ser validada OR confirmada. Sinonimo rejeitado: "supposed", "expected" (vagos). Tracking de assumption obrigatorio em arquetipos formais.

### Formato e estrutura

- **User Story** — formato narrativo "Como [persona], eu quero [acao], para que [valor]". E **formato**, nao conteudo. Pode ou nao conter requirement. Liga 3C de Ron Jeffries.
- **Use Case** — formato com ator, fluxo principal, fluxos alternativos, exceptions. Mais formal que user story; aplica em dominios criticos.
- **Job Story** — formato JTBD "Quando [situacao], eu quero [motivacao], para que [resultado esperado]". Foco em contexto motivacional sobre persona. Sinonimo rejeitado: "user job" (ambiguo).
- **Acceptance Criteria (AC)** — condicoes verificaveis para considerar requirement atendido. Sinonimo aceito: "criterio de aceite". Sempre plural quando se refere ao conjunto (AC). Forma textual aqui; forma executavel em lens-04 (BDD).

### Agrupamento e escala

- **Backlog Item** — guarda-chuva para story, epic, task, spike. Distinto de requirement (backlog item pode conter zero ou multiplos requirements). Sinonimo aceito: "PBI" (Product Backlog Item em Scrum).
- **Epic** — agrupamento de stories com objetivo comum. Aplica em escala (arquetipo B+). Distinto de feature (feature e commercial; epic e organizacional).
- **Theme** — agrupamento de epics em iniciativa estrategica. Aplica em escala portfolio (arquetipo B+/C). Sinonimo aceito: "initiative".
- **Spike** — investigacao com timebox que produz aprendizado (nao requirement). Termo canonico XP / SAFe. Output: knowledge artifact + decisao + (talvez) requirement subsequente.
- **Walking Skeleton (Alistair Cockburn)** — minima implementacao end-to-end com baixa qualidade que atravessa todas as camadas. Liga User Story Mapping (primeira slice da release).

### Discovery e contexto

- **Persona** — arquetipo de usuario com contexto, restricoes, objetivos. Sinonimo aceito: "archetype". Sinonimo rejeitado: "user" (generico demais — quem e o user?). **Cross-reference com lens-05-experience + lens-24-positioning.**
- **Goal / Objective** — output de OKR ou Impact Mapping. **Distinto de requirement:** goal e onde voce quer chegar; requirement e como atingir o goal.
- **Hypothesis** — pre-requirement com criterio de validacao. **Distinto de requirement:** hypothesis pode ser refutada; requirement e commitment. Sinonimo rejeitado: "guess" (informal demais).
- **Stakeholder** — pessoa ou entidade com interesse no produto (cliente, regulador, time interno, parceiro). Cada stakeholder tem prioridade declarada. **Cross-reference com lens-27-teams + lens-20-governance.**
- **Requirement Origin** — origem do requirement (top-down produto / discovery / cliente / regulatorio / debito tecnico / plataforma / OKR / lean validation). Triagem por origem orienta priorizacao e governanca.

### Escopo e qualidade

- **Negative Scope** — o que o produto explicitamente NAO faz nesta release / fase. Tao importante quanto positive scope para evitar assumption silenciosa.
- **Definition of Ready (DoR)** — condicoes para um requirement entrar em execucao. Tipicamente: INVEST satisfeito + AC explicitos + dependencias resolvidas.
- **Definition of Done (DoD)** — condicoes para considerar requirement entregue. Tipicamente: AC validados + testes + observabilidade + documentacao.
- **Definition of Success (DoS)** — metricas que indicam que requirement entregou **valor** (alem de "feito"). Liga lens-26-analytics. Tipicamente: target metric movido por X% em N dias post-release.

### Rastreabilidade

- **Traceability** — rastro ponta a ponta de requirement → ADR → spec → impl → test → evidence. Sem sinonimo aceito. Profundidade catalogada em 3 niveis (minima, media, completa).
- **Impact Analysis** — avaliacao de quais artefatos sao afetados quando requirement muda. Saida tipica: lista de fluxos, contratos, automacoes, politicas, testes, runbooks, integracoes a revisar.

### NFRs operacionais

- **Fitness Function** — assercao executavel sobre NFR. Sinonimo rejeitado: "smoke test" (que e funcional). Vocabulario canonico Neal Ford.
- **Service Level Indicator (SLI)** — metrica observada em producao (ex.: % requests com latencia < threshold). Vocabulario Google SRE.
- **Service Level Objective (SLO)** — meta interna sobre SLI com error budget (ex.: 99.9% requests com latencia < 200ms em janela de 30 dias). Vocabulario Google SRE.
- **Service Level Agreement (SLA)** — contrato externo com cliente com consequencia de violacao (credit, penalty). **NUNCA confundir com SLO** — SLA e contratual e externo; SLO e operacional e interno.
- **Error Budget** — quanto de violacao de SLO e aceito por periodo. Ligacao operacional com NFR. Quando esgota, freeze de feature ate recuperar.

---

## Praticas recomendadas

### Triagem e classificacao

- **Triagem por natureza do requisito.** Antes de priorizar, classificar como Core transversal, Especifico de segmento, Contratual de cliente, Temporario, Regulatorio, ou Preferencia operacional que nao deveria virar requisito de sistema. Triagem evita inflar o produto com pedidos que sao processo / treinamento / configuracao.
- **Triagem por tipo Kano.** Para cada requirement, classificar em must-be / performance / delighter / indifferent / reverse. Investimento diferente per tipo — delighter justifica risco; must-be exige rigor.
- **Triagem regulatoria desde discovery.** Quando dominio toca area regulada (saude, financeiro, dados pessoais multi-jurisdicao), requisitos regulatorios sao Must-have nao-negociaveis. Identificar cedo — retrofit posterior e caro.

### Formato e qualidade

- **Acceptance criteria executaveis quando possivel.** Em fluxos complexos, escrever AC como exemplos Given/When/Then OU como specifications by example. AC executavel vira teste de aceitacao automatizado — ligacao com Lente 8.
- **3C aplicado em stories.** Story como Card (curto, pretexto de conversa), Conversation rica (discovery em workshop), Confirmation explicita (AC + DoR). Sem isso, story vira desejo abstrato.
- **INVEST como gate de DoR.** Story sem INVEST satisfeito nao entra em execucao. Especialmente "Small" e "Testavel" sao filtros que mais retornam.

### Discovery estruturada

- **Impact Mapping antes de roadmap.** Goal estrategico → Persona → Impacto desejado → Entregavel. Roadmap deriva de impactos, nao de wishlist.
- **User Story Mapping para release planning.** Backbone visualiza fluxo do usuario; slices horizontais sao releases. Negative scope emerge visualmente (o que NAO esta na primeira slice).
- **Event Storming em produtos complexos.** Workshop colaborativo para descobrir eventos de dominio, comandos, atores, policies. Liga lens-01 e lens-11. Output: vocabulario ubiquo + bounded contexts emergentes.
- **Lean Hypothesis Canvas para hipoteses.** Hipotese explicitada com criterio de validacao + timeframe. Sem isso, hipoteses viram backlog eterno.

### Escopo e versionamento

- **Negative scope explicito em cada release.** Catalogo do que o produto NAO faz nesta release. Reduz expectativa, gerencia escopo. Pode crescer em catalogo permanente (anti-features documentadas).
- **Versionar requirements quando contexto muda.** Discovery continua produz mudanca; requirements antigos precisam de sunset explicito, nao delecao silenciosa. Mantem auditabilidade.
- **Spike + timebox antes de comprometer.** Quando incerto, spike de N dias produz aprendizado. Decisao sai do spike; requirement emerge depois OU e descartado.

### Rastreabilidade e governanca

- **Rastreabilidade proporcional ao risco.** Minima para domains de baixo risco (story → commit); completa para regulados / mission-critical (story → ADR → impl → test → evidence → audit log). Investir mais que o risco pede e burocracia sem retorno.
- **DoR, DoD e DoS como contratos visiveis.** Time inteiro acorda DoR (entrada), DoD (saida funcional) e DoS (saida de valor). Sem DoS, time entrega feito mas nao sabe se entregou valor.

### NFRs operacionais

- **NFRs como SLOs com error budget quando aplicavel.** NFR sozinho e estatico ("p95 < 200ms"); SLO + error budget e operacional ("99.9% de requests com p95 < 200ms em janela de 30 dias, com 0.1% error budget"). Ligacao com Lente 17.
- **Distinguir SLI / SLO / SLA explicitamente.** SLI e o que voce mede; SLO e o que voce promete a si mesmo; SLA e o que voce promete ao cliente. Confusao gera contratos quebrados.
- **Fitness function por NFR critico.** SLO sem fitness function = surpresa em producao. Cada NFR critico tem teste em CI.

---

## Anti-padroes

### Forma e formato

- **Feature como requirement.** Briefing diz "feature X de pagamento". Feature e empacotamento commercial; requirement e capacidade. Resolver: extrair quais capabilities a feature exige (charge, refund, dispute) e formular como requirements.
- **Story sem acceptance criteria.** Story "usuario faz X" sem AC = espaco para interpretacao livre. Resultado: implementacao que nao corresponde a expectativa do PO/cliente. Detectavel via DoR.
- **Confusao Constraint vs NFR.** "Deve rodar em Postgres" tratado como NFR. E constraint (escolha imposta). Mistura confunde priorizacao + tradeoffs.
- **Hypothesis tratada como requirement.** "Acreditamos que X" entra em backlog como Must-have. Sem criterio de validacao, vira commitment falso.

### Priorizacao

- **MoSCoW com tudo Must-have.** Quando 80%+ dos requisitos sao Must-have, MoSCoW perde funcao discriminadora. Sintoma: time exausto, scope creep, deadlines quebrados. Correcao: forcar priorizacao real com cost of delay ou WSJF.
- **RICE em requirement regulatorio.** Regulatorio nao e priorizavel — e obrigatorio. RICE leva a pular regulatorio por impacto baixo. Correcao: regulatorio fora do RICE.
- **OKR como wish list.** OKRs sem KRs mensuraveis viram fluffy. Resultado: time alegre, sem direcao real. Correcao: KR e numero observavel + baseline + target.

### Discovery

- **Discovery sem ponte para requirements.** User interview rico, mas insight nao vira AC. Briefing fica narrativo, requirements ficam vagos. Resolver: workshop ponte (user research → AC explicitos).
- **Event Storming sem follow-through em modelagem.** Workshop produtivo, post-its coloridos, e os bounded contexts nao chegam em lens-01. Output do Event Storming **DEVE** virar input de Lente 1.
- **Impact Mapping sem stakeholder real participante.** Operador faz Impact Mapping sozinho como exercicio de imaginacao. Resulta em personas ficticias. Correcao: Impact Mapping com stakeholder real OR explicitamente declarado como "hypothesis-based mapping".

### NFRs e qualidade

- **NFR como afterthought.** NFRs aparecem apenas como "rapido", "seguro", "escalavel" sem numero. Resultado: sistema atinge funcional sem atingir NFR. Correcao: NFR com numero (p95 < 200ms, 99.9% uptime) — virou SLO operavel.
- **SLA copiado como SLO interno.** Cliente exige SLA 99.9%; time adota SLO interno 99.9% tambem. Sem margem. Correcao: SLO interno mais agressivo que SLA externo (ex.: SLO 99.95% para SLA 99.9%) — error budget = margem.

### Governanca

- **Negative scope implicito.** Cliente assume que produto faz X (porque concorrente faz). Produto nao faz. Conflito em entrega. Correcao: catalogo de negative scope explicito.
- **Requirements como compromisso politico.** "Cliente Y pediu" vira Must-have sem analise de impacto. Especialmente toxico em B2B early — entrega isolada nao escala. Resolver: triagem por natureza + analise de impacto + transparencia sobre custo de cliente-especifico.
- **Rastreabilidade overkill em dominio sem risco.** Forcar story → ADR → impl → test → evidence em CRUD-simples interno. Burocracia sem retorno. Calibrar profundidade ao risco real.
- **Assumption nao registrado.** Time toma decisao baseada em "achamos que cliente faz X". Sem registro, ninguem sabe a premissa. Quando X se prova falso, retrabalho misterioso. Correcao: assumption tracking explicito + validation timeline.

---

## Gatilhos de deteccao

### Modalidade explicita (palavras-chave no briefing)

- **Termos de formato:** "requisito", "requirement", "user story", "use case", "job story", "acceptance criteria", "criterio de aceite", "specification by example", "ATDD", "BDD", "Gherkin", "Given/When/Then".
- **Termos de NFR e qualidade:** "NFR", "non-functional", "performance requirement", "latencia", "throughput", "scalability", "availability", "SLI", "SLO", "SLA", "error budget", "fitness function".
- **Termos de priorizacao:** "MoSCoW", "Must-have", "Should-have", "Kano", "RICE", "WSJF", "cost of delay", "impact mapping".
- **Termos de discovery:** "user story mapping", "event storming", "impact mapping", "JTBD", "jobs-to-be-done", "outcome-driven", "opportunity solution tree", "lean hypothesis", "spike".
- **Termos de alinhamento:** "OKR", "objective", "key result", "north star", "business goal".
- **Termos de qualidade de processo:** "INVEST", "DoR", "DoD", "DoS", "Definition of Ready", "Definition of Done", "Definition of Success", "3C".
- **Termos de governanca:** "stakeholder", "traceability", "rastreabilidade", "negative scope", "fora-de-escopo", "impact analysis", "regulatory requirement", "constraint", "assumption", "hypothesis".
- **Termos de agrupamento:** "epic", "theme", "initiative", "portfolio", "PBI", "backlog item".

### Modalidade implicita (padroes semanticos)

- **Briefing menciona "deve fazer X" / "precisa de Y" sem priorizar:** aplicar MoSCoW + INVEST como filtro de qualidade.
- **Briefing menciona "rapido" / "escalavel" / "seguro" sem numero:** forcar NFR com metrica → SLO. Apresentar opcoes de NFR canonico ao operador.
- **Briefing menciona "regulamentacao" / "auditoria" / "compliance":** triagem regulatoria + rastreabilidade completa obrigatoria. Conectar com lens-20-governance e lens-28-privacy.
- **Briefing menciona "cliente disse que precisa de X":** triagem por natureza (e contratual? generico?) + AC explicitos + analise de impacto.
- **Briefing menciona "nao queremos X / nao faz Y":** negative scope explicito — catalogar em release notes.
- **Briefing menciona "P1, P2, P3" sem definicao do que cada um significa:** definir esquema de prioridade canonico do projeto antes de modelar.
- **Briefing menciona "objetivo da empresa" / "trimestre" / "meta anual":** OKR provavel — converter objetivo em KRs mensuraveis antes de derivar requirements.
- **Briefing menciona "acreditamos que" / "vamos testar se":** hypothesis explicita — formalizar com Lean Hypothesis Canvas antes de virar requirement.
- **Briefing menciona "estamos restritos a X" / "temos que usar Y":** constraint explicito — distinguir de NFR no output.
- **Briefing menciona "exige Postgres" / "tem que rodar em AWS" / "cliente exige Java":** constraint tecnico — distinguir de stack decision (Stack Gate) e de NFR.

---

## Heuristicas finais

### Forma e conteudo

- **Requirement sem acceptance criteria nao e requirement.** E desejo. Resultado: time interpreta livremente em execucao. Override legitimo: quando descoberta esta em andamento e AC vira mid-flight. Marcar explicitamente como "preliminary".
- **NFR sem numero nao e NFR.** "Rapido" nao serve — vira disputa interpretativa. Numero (p95 < 200ms) vira contrato. Override: quando dominio nao tem benchmark ainda; declarar "a calibrar com user research" e assumir como pre-requirement.
- **Constraint nao e NFR.** Confundir os dois confunde prioridade + tradeoffs. Constraint e o que voce nao pode mudar; NFR e o que voce quer atingir. Override raro.
- **Hypothesis sem criterio de validacao e wishful thinking.** Hipoteses indecisas viram backlog eterno. Lean Hypothesis Canvas ou outro formato — sempre com timeframe.

### Escopo e priorizacao

- **Negative scope reduz mais conflito que positive scope expande.** Explicitar o que NAO sera feito gera mais alinhamento que detalhar o que sera. Override raro — quando o produto e descoberta pura e escopo positivo ainda nao existe.
- **MoSCoW so funciona se Must-have e <= 50% do total.** Quando >70% e Must, escopo perdeu disciplina. Forcar reclassificacao via cost of delay ou WSJF antes de prosseguir.
- **OKR aspiracional + KR sem baseline = teatro.** Aspiracional sem ancora vira PR interno. KR precisa de baseline (estado atual) + target (meta) + timeframe.

### Rastreabilidade

- **Rastreabilidade tem custo — calibrar ao risco real.** Completa em regulados; minima em CRUD interno. Override: quando time quer praticar rastreabilidade completa como capability — ok, declarar como investimento de processo, nao como NFR do produto.

### Discovery

- **Toda hipotese tem que virar requirement testavel ou ser descartada.** Hipoteses indecisas viram backlog eterno. Ou aprovar/refutar em N sprints, ou descartar — sem meio-termo.
- **Event Storming sem persistencia em modelagem e workshop perdido.** Output **DEVE** alimentar lens-01 (bounded contexts) e lens-11 (eventos). Sem isso, post-its viram folclore.
- **Impact Mapping de cliente real vence Impact Mapping imaginado.** Stakeholder real produz mapas com surpresas; operador sozinho produz mapas que confirmam preconceito.

### Stakeholder e governanca

- **Stakeholder com interesse oposto e sinal, nao ruido.** Cliente, regulador, time interno podem ter prioridades conflitantes. Documentar conflito explicitamente, decidir, registrar trade-off em ADR.
- **DoR sem DoD vira gargalo; DoD sem DoR vira despejo.** Os dois sao contratos complementares — entrada e saida do pipeline de requisitos. Time inteiro precisa acordar antes de comecar.
- **DoS sem instrumentacao e DoD disfarcado.** Definition of Success precisa de metrica observavel + responsavel + cadencia. Liga lens-26-analytics + lens-17-observability.

### SLOs

- **SLO igual a SLA nao deixa margem para erro.** SLO interno deve ser mais agressivo que SLA externo. Error budget = margem para incidente.
- **SLO sem fitness function em CI e surpresa em producao.** Tempo entre violacao e descoberta importa. Fitness function descobre antes da producao.

---

## Conexao com lentes irmas (F1)

### Lentes que alimentam esta (upstream)

- **Lente 24 — Posicionamento.** Posicionamento define value proposition e personas — entrada de discovery. Requirement deriva do que persona precisa entregar como valor. **Termos compartilhados:** Persona, Goal, Value Proposition.
- **Lente 15 — Oportunidades.** Oportunidades sao hipoteses; requirements sao hipoteses validadas com criterios verificaveis. **Termos compartilhados:** Hypothesis, Opportunity, Validation Criteria.
- **Lente 16 — Riscos.** Riscos viram requirements de mitigacao (controle preventivo) OR NFRs de seguranca (controle reativo). **Termos compartilhados:** Constraint, Risk Treatment.
- **Lente 20 — Governanca.** Compliance e contratual viram requirements regulatorios; framework aplicavel (LGPD, GDPR, HIPAA) define rastreabilidade obrigatoria. **Termos compartilhados:** Stakeholder (regulador), Constraint (regulatorio).
- **Lente 28 — Privacidade.** Privacy by Design vira requirements de privacy (consent management, data minimization) + NFRs de protecao de dados.

### Lentes que esta alimenta (downstream)

- **Lente 4 — Comportamento.** Acceptance criteria viram cenarios BDD em behavior modeling. AC textual aqui, AC executavel la. **Termos compartilhados:** Given/When/Then, Invariant.
- **Lente 8 — Testes.** Acceptance criteria executaveis viram testes de aceitacao automatizados. Fitness functions viram testes de NFR em CI. **Termos compartilhados:** Fitness Function, Acceptance Test.
- **Lente 17 — Observabilidade.** NFRs viram SLOs com error budget operacional. Numero declarado aqui vira metrica monitorada la. **Termos compartilhados:** SLI, SLO, SLA, Error Budget.
- **Lente 26 — Analytics.** DoS + metricas de sucesso por requirement viram instrumentacao em produto. **Termos compartilhados:** Definition of Success, North Star Metric.
- **Lente 18 — Evolucao.** Negative scope catalogado + versoes de requirements orienta decisoes de deprecation futuras.

### Lentes irmas intra-onda (Onda 0)

- **Lente 24 — Posicionamento** (`lens-24-positioning`)
- **Lente 15 — Oportunidades** (`lens-15-opportunities`)

(Detalhes de combinacao intra-onda em `axis-cross.md` secao "Combinacoes com lentes da mesma onda".)

### Vocabulario compartilhado

- **Persona** — aparece em lens-02 (formato de user story), lens-24 (target persona de positioning), lens-05 (persona operacional de UX). Convencao canonica: persona declarada em lens-24; reutilizada em lens-02 (input) e lens-05 (operacionalizada para UX). NUNCA inventar persona em lens-02 sem cross-reference a lens-24.
- **Goal / Objective** — aparece em lens-02 (Impact Mapping → goal estrategico), lens-24 (value proposition / GTM goal), lens-26 (North Star Metric). Convencao: goal estrategico originado em lens-24, refinado em lens-02 (impact-to-requirement bridge), medido em lens-26.
- **Hypothesis** — aparece em lens-02 (Lean Hypothesis Canvas como pre-requirement), lens-15 (oportunidade hipotetica), lens-21 (eval hypothesis para IA). Convencao: hypothesis em lens-15 e mais larga (opportunity-level); em lens-02 e mais especifica (testavel com criterio).
- **Constraint** — aparece em lens-02 (constraint como input), lens-16 (risk-derived constraint), lens-20 (regulatory constraint), Stack Gate (tech constraint). Convencao: constraint catalogado aqui no requirement output; sua origem (risk, regulatory, tech) declarada.
- **INVARIANT** — aparece em lens-02 (como NFR sistemico declarado), lens-04 (como constraint comportamental em state machine) e lens-08 (como assertion testavel). Convencao: invariante de produto declarado aqui em prosa de NFR; sua forma executavel materializa em lens-04 (como invariant de aggregate) e lens-08 (como assertion em property-based test).
- **Acceptance Criteria / Cenarios** — aparece em lens-02 (AC textual) e lens-04 (cenario BDD Given/When/Then). Convencao: AC textual aqui; AC executavel vira cenario em lens-04.
- **SLO** — aparece em lens-02 (declarado como NFR com numero), lens-17 (operacionalizado como metrica + alarme + error budget), lens-08 (validado em fitness functions). Convencao: numero declarado aqui; operacionalizacao em lens-17.
- **Stakeholder** — aparece em lens-02 (stakeholder de requirement), lens-27 (RACI de stakeholders internos), lens-20 (governance stakeholder externo). Convencao: stakeholder declarado aqui; ownership operacional em lens-27.
- **Event** — aparece em lens-02 (Event Storming output), lens-01 (domain event), lens-11 (event stream). Convencao: descoberto em workshop (Event Storming), modelado em lens-01, operacionalizado em lens-11.

### Anti-padroes de fronteira

- **Modelar fluxo do usuario aqui.** Pertence a lens-05-experience (jornadas) ou lens-04-behavior (cenarios). Aqui sao apenas AC textual / spec by example.
- **Modelar metrica operacional aqui.** Pertence a lens-17-observability (SLO operacional) OR lens-26-analytics (metric instrumentation). Aqui e NFR (intencao); SLO operacional materializa la.
- **Modelar schema de dados aqui.** Pertence a lens-03-data. Aqui requirements sao agnosticos de storage.
- **Modelar decisao arquitetural aqui.** Pertence ao Architecture Gate. Aqui sao requirements (capacidades); estilo arquitetural decide-se entre Onda 1 e 2.
- **Modelar persona detalhada aqui.** Persona deriva de lens-24 (positioning) ou lens-05 (UX persona operacional). Aqui apenas referencia.
- **Bounded contexts aqui.** Aparecem em lens-01 (domain). Event Storming pode descobrir candidates aqui; modelagem formal e em lens-01.

---

## Limites

- **Decisao de modelo de pricing** — pertence a lens-24-positioning.
- **Detalhamento de schema / persistencia** — pertence a lens-03-data.
- **Detalhamento de fluxos de usuario / jornadas** — pertence a lens-05-experience.
- **Cenarios BDD executaveis** — pertence a lens-04-behavior.
- **Definir tecnologias concretas** — pertence a Stack Gate (entre Onda 7 e 8).
- **Definir estilo arquitetural** — pertence a Architecture Gate (entre Onda 1 e 2).
- **Modelagem de testes** — pertence a lens-08-tests.
- **Operacionalizacao de SLO em CI/observability** — pertence a lens-17-observability + lens-08-tests.
- **Bounded contexts formais** — pertence a lens-01-domain.

---

## Referencias cruzadas

- **Axis-cross desta lente:** `_core/MODELING_PORTAL/core/lens-02-requirements/axis-cross.md`
- **Eixos canonicos:** `_core/DECISION_AXES_BY_LENS.md` (secao Lente 2)
- **Refinamentos por plataforma (quando materializados em v1.14+):** `_core/MODELING_PORTAL/platforms/{plataforma}/lens-02/`
- **Agente da lente:** `agents/modeling/wave-0/lens-02-requirements.md`
- **Schema de output:** `schemas/modeling/per-lens/lens-02-schema.md`
- **Protocolo do portal:** `_core/MODELING_PORTAL/README.md`
- **Skill de auditoria:** `skills/portal-review/SKILL.md`
- **Framework historico (deprecated v1.13.0):** `_core/MODELING_FRAMEWORK/lentes/lens-02-requirements.md`

## Historico de versoes do portal

| Versao | Data | Mudancas |
|--------|------|----------|
| 1.0.0 | 2026-05-28 | Versao inicial materializada em v1.13.0. Doutrina migrada de `_core/MODELING_FRAMEWORK/lentes/lens-02-requirements.md` e enriquecida com vocabulario canonico expandido (16 termos), 8 praticas, 8 anti-padroes, 8 heuristicas. |
| 1.1.0 | 2026-05-28 | Expansao canonica: 10→18 metodos (adiciona Volere, 3C, Cost of Delay, User Story Mapping, Impact Mapping, Outcome-Driven Innovation, Opportunity Solution Tree, Event Storming, Lean Hypothesis Canvas, BDD, OKRs, North Star Metric, SLI/SLO/SLA framework). Vocabulario 16→28 termos (adiciona Persona, Goal, Hypothesis, Constraint, Assumption, Backlog Item, Epic, Theme, Spike, Walking Skeleton, Definition of Success, distincao SLI/SLO/SLA). Praticas 8→13. Anti-padroes 8→14. Heuristicas 8→14. Gatilhos expandidos. Vocabulario compartilhado 3→9 termos com cross-references. |
