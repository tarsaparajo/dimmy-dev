---
type: lens_portal_taxonomy
substrate_status: monolith
lens_number: 15
lens_slug: "opportunities"
lens_name: "Modelagem de Oportunidades"
wave: 0
portal_version: "1.0.0"
last_updated_at: "2026-05-28"
plugin_introduced_at: "1.13.0"
plugin_compatible_since: "1.13.0"
---

# Portal Taxonomico — Lente 15: Modelagem de Oportunidades

**Tipo:** Documento canonico de lente — vocabulario, praticas, anti-padroes, heuristicas, gatilhos, conexao inter-lente.
**Consumidor primario:** agente `lens-15-opportunities` (passo 4.6).
**Consumidores secundarios:** `phase-2-orchestrator`, `evolving-feature`, `evolving-bugfix`, `wave-reviewer` (categoria `lens_portal_compliance`), `spec-reviewer`, `portal-reviewer`.
**Companheiro:** `_core/MODELING_PORTAL/core/lens-15-opportunities/axis-cross.md`.

---

## Filosofia

Esta lente modela **onde o sistema pode expandir** — feature plays, platform plays, adjacent possibles, ecosystem plays — e o **valor de manter opcoes abertas vs descarta-las conscientemente**. Oportunidades sao o **mapa estrategico de para onde o produto pode caminhar**; sem ela, decisoes arquiteturais sao tomadas apenas com horizonte de hoje, fechando portas que poderiam ter sido importantes amanha.

**Distincao fundamental:** Lente 15 trata de **onde o sistema pode ir**, nao **para onde vai**. E lente de **optionality e exploration**, nao de roadmap commitment. Roadmap commitment vive em Lente 2 (Requirements). Aqui modelamos o **espaco de possibilidades** e a **disciplina de escolha**.

**Optionality real** e ativo estrategico — decisoes tomadas hoje preservam (ou destroem) a capacidade de mover o produto sem reescrita. Optionality tem **custo de manter** (disciplina de contratos, ACLs, abstracoes corretas); produto que economiza nessa disciplina perde a optionality na pratica mesmo quando a arquitetura parece compostavel no diagrama.

**Posicao na Pipeline:**
- **Onda:** 0 (Enquadramento estrategico do produto)
- **Predecessoras:** Lente 2 (Requirements)
- **Sucessoras:** Lente 24 (Positioning), e ciclo de feedback com Lente 19 (Cost) + Lente 14 (Coupling) + Lente 31 (Surfaces)
- **Fase 2 pos-Stack Gate:** Nao — esta lente permanece agnostica de stack

---

## Metodos e frameworks aplicaveis

### Frameworks de horizonte temporal

- **Three Horizons (McKinsey).** Modelo canonico de horizonte temporal — H1 (core business, ja maduro, otimizar), H2 (negocios emergentes, escalar), H3 (opcoes futuras, experimentar). Aplica para organizar portfolio de oportunidades por maturidade + foco de investimento por horizonte.
- **McKinsey Three Horizons Refresh.** Critica e atualizacao do modelo classico — distincao mais forte entre evolucao (H1+H2) e revolucao (H3 como disruptive). Aplica em produtos onde mudancas estruturais sao iminentes.

### Frameworks de evolucao e timing

- **Wardley Mapping (Simon Wardley).** Mapeamento bidimensional de componentes do produto: eixo Y = visibility (cliente ↔ infra invisivel), eixo X = evolution (genesis → custom-built → product/rental → commodity/utility). Aplica para identificar onde inovar (genesis), onde construir custom (custom-built), onde adotar produto (product), onde commoditizar (commodity). Vocabulario canonico: **Wardley Map**, **Inertia**, **Climate Pattern**, **Doctrine**.
- **S-Curves / Diffusion of Innovation (Rogers).** Curva de adocao (innovators → early adopters → early majority → late majority → laggards). Aplica para timing de ativacao de oportunidade — qual segmento esta no inflection point agora.
- **Crossing the Chasm (Geoffrey Moore).** Distancia entre early adopters e early majority como ponto de morte da maioria dos produtos. Aplica em decisoes de quando transformar feature play em platform play (chasm crossing tipicamente exige beachhead em vertical especifica).

### Frameworks de disrupcao

- **Disruptive Innovation (Clayton Christensen).** Distincao **sustaining innovation** (melhora produto existente para clientes existentes) vs **disruptive innovation** (cria novo mercado / serve nao-consumo / ataca low-end). Aplica para distinguir tipo de oportunidade — sustaining e seguro mas commodifica; disruptive e arriscado mas cria categoria.
- **Jobs-to-be-Done (Christensen / Ulwick).** Discovery de oportunidades baseado em jobs nao-atendidos ou mal-atendidos. **Job Atlas** mapeia jobs adjacentes que persona faz; produto pode expandir atendendo jobs adjacentes (adjacent possible).
- **Innovator's Dilemma + Innovator's Solution (Christensen).** Por que empresas estabelecidas perdem para disruptors — decisoes racionais de servir clientes existentes deixam space para entrantes. Aplica como contraponto: oportunidades disruptive que parecem irrelevantes para core business hoje podem virar core de outro player.

### Frameworks de espaco de mercado

- **Blue Ocean Strategy (Kim & Mauborgne).** Criar mercado novo nao-contestado (blue ocean) vs competir em mercado existente (red ocean). Ferramentas: Strategy Canvas, Four Actions Framework (eliminate-reduce-raise-create), Six Paths Framework. Aplica em oportunidades de tipo adjacent possible / ecosystem play.
- **Strategy Canvas (Blue Ocean).** Comparacao visual de value curves entre produto + competidores. Aplica para identificar onde over-deliver / under-deliver / cortar / criar.
- **Six Paths Framework (Blue Ocean).** 6 caminhos para encontrar blue ocean — look across alternative industries, strategic groups, buyer groups, complementary offerings, functional-emotional appeal, time. Aplica como discovery sistematica de oportunidades adjacentes.

### Frameworks de plataforma

- **Platform Strategy (Cusumano, Gawer, Yoffie).** Quando produto vira plataforma. Distincao entre **innovation platform** (Microsoft Windows, iOS) vs **transaction platform** (Uber, Airbnb). Vocabulario: **multi-sided market**, **network effect (direct + indirect)**, **same-side vs cross-side effects**, **chicken-and-egg problem**, **WTA dynamics (winner-take-all)**.
- **Modular vs Integral Architectures (Christensen / Baldwin & Clark).** Modular permite multiplos players construirem partes (ecosystem); integral exige um player fazer tudo. Aplica em decisao platform play vs deeper integration.
- **Two-Sided Networks (Eisenmann, Parker, Van Alstyne).** Modelo formal de plataformas com dois lados (consumers + producers) com network effects. Aplica para validar se "platform play" hipotetico tem network effect real.

### Frameworks de optionality

- **Real Options Analysis (financial → strategy).** Quantificar valor financeiro de manter opcao aberta (option premium). Aplica em decisoes onde optionality tem custo concreto (manter ACL, contratos versionados, abstracao defensiva).
- **Composable Architecture / MACH.** Materializacao tecnica de optionality — Microservices + API-first + Cloud-native + Headless. PBCs (Packaged Business Capabilities) substituiveis. Aplica como **opcao tecnica** que preserva optionality estrategica.
- **Wardley Doctrine — "Use Appropriate Methods"**. Mapeia escolha de metodo (agile/lean/six-sigma) por estagio de evolucao do componente. Genesis exige experimentation; commodity exige operational excellence. Aplica como filtro de optionality — alguma optionality custa demais em commodity stages.

### Frameworks de discovery e validacao

- **Pretotyping (Alberto Savoia).** "Build the right it before you build it right." Validar oportunidade ANTES de construir produto via fake door, pinocchio, mechanical turk, etc. Aplica para evitar investimento em oportunidades nao validadas.
- **Capability-Based Planning (DOTMLPF / SAFe Strategic Themes).** Planejar capabilities que habilitam oportunidades futuras (vs planejar features que servem clientes atuais). Aplica para construir foundation que destrava adjacent possibles.
- **Strategic Choice Cascade (Roger Martin / Playing to Win).** 5 cascading choices: Winning Aspiration → Where-to-Play → How-to-Win → Capabilities required → Management Systems. Aplica para conectar visao strategica a oportunidades concretas com capabilities habilitadoras.

### Frameworks de descarte

- **Kill Criteria (Annie Duke).** Criterios pre-acordados que disparam descarte de oportunidade (ex.: "se em 6 meses NSM nao mover 20%, killing"). Aplica para evitar sunk cost fallacy.
- **Pre-mortem (Gary Klein).** Imaginar que oportunidade falhou e identificar causas. Aplica antes de comprometer recursos.

---

## Vocabulario canonico (ubiquitous language da lente)

### Tipos de oportunidade

- **Opportunity** (canonico) — possibilidade futura de expansao do produto. Sinonimo aceito: "oportunidade". Sinonimo rejeitado: "idea" (informal demais), "feature request" (cliente-driven, nao strategic).
- **Feature Play** — oportunidade incremental dentro do produto atual, servindo o mesmo publico. Sinonimo rejeitado: "enhancement" (vago).
- **Platform Play** — oportunidade que transforma produto em **infraestrutura** para outros — APIs publicas, marketplace, white-label, SDK, developer ecosystem. **Distinto de feature play:** platform play tem multiplos consumers (developers, partners), nao apenas end users.
- **Adjacent Possible (Stuart Kauffman / Steven Johnson)** — nicho vizinho alcancavel quando uma capability especifica amadurece. Termo canonico de complexity theory aplicado a innovation. Sinonimo rejeitado: "next step" (linear demais — adjacent possible e combinatorial).
- **Ecosystem Play** — produto vira **plataforma onde terceiros constroem**. Mais amplo que platform play — inclui community, partners, integrators, complementors. **Multi-sided market** tipico.

### Tipos de inovacao (Christensen)

- **Sustaining Innovation** — melhora produto existente para clientes existentes. Seguro mas commodifica ao longo do tempo.
- **Disruptive Innovation** — cria mercado novo OR serve nao-consumo OR ataca low-end. Arriscado mas cria categoria. NUNCA confundir com "disruptive" no sentido comum (ruptura) — Christensen tem definicao especifica.
- **Low-End Disruption** — entra servindo segmento desatendido por overshoot dos incumbentes; migra para cima conforme amadurece.
- **New-Market Disruption** — cria mercado novo servindo nao-consumo (pessoas que nao consumiam a categoria antes).

### Optionality

- **Optionality** — capacidade preservada de tomar decisao futura sem ser bloqueado por decisao passada. Asset estrategico.
- **Optionality Cost** — custo de manter opcao aberta (disciplina de contratos, ACLs, abstracoes, tests). Opcao com custo de manutencao > beneficio esperado deve ser descartada.
- **Time-to-Optionality** — tempo necessario para ativar uma opcao preservada quando o sinal disparar. Optionality que precisa de 18 meses para ser ativada quando o sinal e de janela de 6 meses e teorica.
- **Lock-in vs Lock-out** — Lock-in: cliente fica preso ao produto (positive para vendor). Lock-out: produto fica preso a fornecedor / arquitetura (negative). Optionality real reduz lock-out.
- **Switching Cost** — custo para cliente migrar de produto. Alto switching cost amplifica lock-in. Aparece em platform plays como moat.

### Frameworks tecnicos de optionality

- **PBC (Packaged Business Capability)** — termo MACH para unidade de negocio empacotada (checkout, search, identity). Substituivel por outro PBC equivalente sem reescrever produto. Sinonimo aceito: "Capability" (em contexto Composable).
- **Composable** — arquitetura onde PBCs sao montaveis. Vocabulario MACH.
- **MACH** — Microservices + API-first + Cloud-native + Headless. Padrao arquitetural que viabiliza optionality em escala.

### Frameworks de evolucao

- **Wardley Map** — mapeamento de componentes por value chain × evolution. Sinonimo rejeitado: "tech map" (vago).
- **Horizon (1/2/3)** — H1 (core, otimizar), H2 (emergente, escalar), H3 (futuro, experimentar). Vocabulario McKinsey Three Horizons.
- **Inertia (Wardley)** — resistencia organizacional / cultural / tecnica a evolucao de componente. Forca que mantem componente em estagio inferior que o mercado.
- **Climate Pattern (Wardley)** — padrao de evolucao previsivel (componentes evoluem genesis → commodity). Aplica como guia para timing.

### Frameworks de plataforma

- **Network Effect** — valor do produto aumenta com adocao. **Direct (same-side)** — usuarios do mesmo lado beneficiam-se (telefone, redes sociais). **Indirect (cross-side)** — usuarios de lado A beneficiam-se de adocao de lado B (marketplaces).
- **Multi-sided Market** — plataforma serve dois ou mais lados com necessidades distintas mas interdependentes. Sinonimo aceito: "two-sided" (caso especial), "platform business".
- **Chicken-and-Egg Problem** — em multi-sided, lado A nao adota sem lado B e vice-versa. Aplica em platform play bootstrapping.
- **WTA (Winner-Take-All) dynamics** — efeitos de rede levam a concentracao de mercado em 1-2 players. Aplica em decisoes de timing de platform play.

### Frameworks de estrategia

- **Where-to-Play / How-to-Win** — duas escolhas centrais de Playing to Win (Roger Martin). Where: em qual mercado/segmento/canal. How: com que proposta de valor distinta.
- **Strategic Theme** — area de investimento estrategico que justifica multiplas oportunidades. Vocabulario SAFe.
- **Blue Ocean vs Red Ocean** — Blue: mercado nao-contestado, valor criado, demanda nova. Red: mercado contestado, valor disputado, demanda existente.

### Frameworks de validacao

- **Activation Signal** — evidencia quantitativa ou qualitativa de que oportunidade esta pronta para ativacao. Sinais classicos: uso organico de hack/workaround, pedidos repetidos enterprise, saturacao do mercado atual, maturidade tecnologica habilitadora, mudanca regulatoria.
- **Kill Criteria** — criterios pre-acordados que disparam descarte de oportunidade. Vocabulario Annie Duke. Evita sunk cost fallacy.
- **Pretotype (Savoia)** — versao pre-MVP que valida desejo do mercado antes de construir produto. Tipos: fake door, pinocchio, mechanical turk, provincial, impersonator.
- **Job Atlas** — mapeamento de jobs adjacentes que persona faz fora do escopo atual do produto. Discovery sistematica de adjacent possibles.

### Capability vs Feature

- **Capability** — habilidade do produto/sistema/organizacao de fazer algo. **Distinto de feature:** feature e o que o produto faz; capability e o que o produto **pode** fazer. Capabilities habilitam multiplas features futuras.

---

## Praticas recomendadas

### Discovery e mapeamento

- **Wardley Map antes de roadmap de oportunidades.** Mapeamento bidimensional (value chain × evolution) revela onde investir tipo de oportunidade. Genesis exige experimentation; commodity exige operational excellence. Roadmap sem map vira lista de wishes desconectada de evolucao real.
- **Job Atlas para descobrir adjacent possibles.** Mapear jobs adjacentes que persona faz fora do escopo atual. Adjacent possible nao se descobre por brainstorming — descobre-se entendendo o que persona ja faz com produtos competidores ou substitutos.
- **Three Horizons como portfolio framework.** Catalogar oportunidades por H1/H2/H3. H1 sao melhorias incrementais do core (60-70% do investimento tipico). H2 sao novas linhas emergentes (20-30%). H3 sao opcoes futuras (5-10%). Misturar horizontes na mesma decisao causa paralisia.

### Disciplina de descarte

- **Kill Criteria pre-acordadas.** Para cada oportunidade ativa, declarar criterios que disparam descarte. Sem isso, time vive em sunk cost — "investimos tanto, vamos continuar". Kill criteria libera capital e atencao.
- **Pre-mortem antes de comprometer.** Imaginar oportunidade falhada e listar causas. Identifica riscos antes de investir.
- **Pretotyping antes de MVP.** MVP ainda exige construcao. Pretotyping valida desejo sem codigo (fake door landing pages, mechanical turk, pinocchio prototype). Bom para H2/H3.

### Optionality consciente

- **Optionality declarada explicitamente vs implicit.** Cada optionality preservada tem **custo declarado** (ex.: "manter API versionada custa N% do tempo da release"). Optionality sem custo declarado e self-deception.
- **Composable architecture como optionality tecnica deliberada.** PBCs substituiveis + ACLs + contratos versionados sao optionality real. Sem essa disciplina, "Composable" e diagrama sem realidade.
- **Time-to-optionality como criterio de validacao.** Se opcao demora 18 meses para ativacao mas janela do sinal e 6 meses, opcao e teorica. Validar tempo de ativacao realista.

### Validacao de tipo de oportunidade

- **Validar platform play via network effect real.** Antes de declarar platform play, identificar mecanismo concreto de network effect (same-side ou cross-side). "Vamos abrir API" nao e platform play sem network effect.
- **Validar adjacent possible via capability habilitadora.** Adjacent possible nao se materializa sem capability madura que o habilita. Listar capability primaria + capabilities secundarias necessarias.
- **Distinguir sustaining de disruptive opportunity.** Sustaining e seguro mas commodifica; disruptive e arriscado mas cria categoria. Orcamento e governance diferentes per tipo.

### Conexao com outras lentes

- **Optionality cost alinhada com Lente 19 (Cost).** Custo de manter optionality entra em unit economics. Sem isso, optionality vira buraco oculto.
- **Optionality tecnica alinhada com Lente 14 (Coupling).** ACLs + ports + adapters + Composable sao mecanismos de optionality tecnica. Sem disciplina de Lente 14, optionality estrategica nao se materializa.
- **Oportunidades por superficie alinhadas com Lente 31 (Surfaces).** Mesma oportunidade pode ser viavel em uma superficie e inviavel em outra. Mapear oportunidade x superficie.

---

## Anti-padroes

### Discovery

- **Oportunidades por brainstorming sem grounding.** Workshop produz lista de 50 ideias; nenhuma tem activation signal ou validation. Lista vira backlog eterno. Resolver: oportunidade so entra no catalogo se tem activation signal ancorado (uso organico de hack, pedido repetido, saturacao).
- **Adjacent possible sem capability habilitadora.** Time declara "vamos entrar em mercado adjacente X" sem identificar capability madura que habilita. Resultado: investimento sem fundacao. Resolver: capability check obrigatorio antes de comprometer.
- **Feature play disfarcado de platform play.** Time declara "vamos ser plataforma" mas o que esta construindo e feature para clientes existentes via API. Sem network effect, sem multi-sided market, sem developer ecosystem — e API publica de feature, nao platform play.

### Disciplina

- **Optionality sem disciplina de contrato/ACL.** Diagrama mostra Composable; codigo mostra tight coupling. Optionality teorica que nao se materializa quando precisa trocar componente. Resolver: auditoria de Lente 14 (Coupling) por componente declarado como "substituivel".
- **Oportunidade sem kill criteria.** Oportunidade ativa indefinidamente sem criterio de descarte. Time vive em sunk cost. Resolver: kill criteria pre-acordada antes de iniciar investimento.
- **Sunk cost fallacy em oportunidades.** "Investimos tanto, vamos continuar." Decisao racional ignora investimento passado (sunk) e olha custo futuro vs beneficio esperado.

### Conceitual

- **Confundir sustaining com disruptive.** Time chama "feature nova" de "disruptive". Christensen tem definicao especifica — disruptive serve nao-consumo OR low-end overshoot. Confusao gera estrategia errada (investir em disruption quando esta fazendo sustaining).
- **Network effect imaginado.** Declarar network effect em produto que nao tem mecanismo concreto. "Mais usuarios = melhor produto" nao e network effect — e quality improvement via data. Network effect precisa de **utility especifica** que aumenta com adocao.
- **Optionality como racionalizacao de overengineering.** Time constroi abstracao especulativa "porque um dia podemos trocar" sem validation de provider real. Custo de manter abstracao excede custo de simplesmente reescrever quando vier. Anti-padrao classico do `_core/ABSTRACTION/core/TAXONOMY.md` heuristica 1.

### Estrategia

- **Misturar horizontes na mesma decisao.** Tratar oportunidade H1 com mesma metrica de oportunidade H3. H1 tem ROI quantificavel; H3 tem opcao value (real options). Misturar leva a matar H3 prematuramente.
- **Platform play sem chasm crossing planejado.** Time pula direto para platform play sem ter beachhead em vertical especifica. Resultado: produto generico sem product-market fit em nenhum segmento.
- **Wardley Map sem reagir a inertia.** Mapeamento revela que componente precisa evoluir para commodity, mas time mantem custom por inertia (skin in the game, sunk cost, ego). Map vira documentation sem efeito.

---

## Gatilhos de deteccao

### Modalidade explicita (palavras-chave no briefing)

- **Termos de tipo:** "feature play", "platform play", "adjacent possible", "ecosystem", "marketplace", "ecosystem play", "white-label", "API publica", "developer ecosystem".
- **Termos de framework:** "Three Horizons", "Wardley Map", "Blue Ocean", "disruptive innovation", "sustaining", "Playing to Win", "Strategy Canvas", "Crossing the Chasm".
- **Termos de optionality:** "optionality", "manter opcao aberta", "preservar opcao", "PBC", "Composable", "MACH", "lock-in", "lock-out", "switching cost".
- **Termos de network effects:** "network effect", "multi-sided market", "two-sided", "chicken-and-egg", "WTA", "winner-take-all".
- **Termos de validacao:** "pretotyping", "pretotype", "fake door", "pinocchio", "kill criteria", "pre-mortem", "activation signal".
- **Termos de capabilities:** "capability", "capability-based planning", "strategic theme", "where to play", "how to win".

### Modalidade implicita (padroes semanticos)

- **Briefing menciona "futuro" / "expandir para" / "novos mercados":** mapear horizontes (H2/H3) explicitamente + activation signal.
- **Briefing menciona "trocar fornecedor um dia" / "manter flexibilidade":** optionality declarado — exigir disciplina de contrato/ACL + custo declarado.
- **Briefing menciona "abrir API" / "deixar terceiros construirem":** validar como platform play — exigir network effect concreto + multi-sided market validation.
- **Briefing menciona "concorrente faz X, vamos fazer tambem":** sustaining innovation provavel — alertar para risco de commodificacao + pensar disruptive.
- **Briefing menciona "entrar em mercado novo":** validar Blue Ocean vs Red Ocean + capability habilitadora.
- **Briefing menciona "talvez no futuro" / "se der certo":** hypothesis-level opportunity — exigir activation signal + kill criteria + horizon classification.

---

## Heuristicas finais

### Discovery

- **Adjacent possible nao se descobre por brainstorming.** Descobre-se via Job Atlas (jobs que persona ja faz fora do produto) + capability check (que capabilities maduras temos). Brainstorming sem grounding produz wishful thinking.
- **Activation signal precede investimento.** Nao investir em oportunidade sem sinal de ativacao ancorado (uso organico, pedido repetido, saturacao, maturidade tecnologica, mudanca regulatoria). Override raro — apenas em opcoes muito baratas de manter.
- **Wardley Map antes de roadmap.** Map revela onde investir tipo de oportunidade. Roadmap sem map ignora evolucao real do mercado.

### Disciplina

- **Kill criteria pre-acordada e a maior alavanca contra sunk cost.** Decisao de descarte tomada antes de investir e dramaticamente mais facil que decisao tomada depois. Pre-mortem ajuda articular kill criteria.
- **Optionality custa — declarar custo ou descartar.** Optionality sem custo declarado e self-deception. Cada opcao preservada tem custo de manutencao concreto.
- **Time-to-optionality e o teste real.** Optionality que demora mais que a janela do sinal e teorica. Validar tempo de ativacao realista antes de comprometer optionality cost.

### Validacao de tipo

- **Platform play sem network effect e API publica.** Network effect precisa de mecanismo concreto (same-side OR cross-side). Sem isso, e API publica de feature, nao plataforma.
- **Adjacent possible exige capability habilitadora.** Adjacent nao e teleporte — exige fundacao tecnica/operacional que habilita. Capability check obrigatorio.
- **Sustaining vs disruptive sao orcamentos diferentes.** Sustaining tem ROI quantificavel; disruptive tem option value (real options). Misturar paralisa orcamento.

### Conexao

- **Optionality estrategica precisa de Lente 14 (Coupling) materializada.** Sem ACLs + ports + contratos versionados, optionality e diagrama. Auditar Lente 14 antes de declarar Composable.
- **Optionality cost entra em Lente 19 (Cost).** Custo de manter optionality tem que aparecer em unit economics. Sem isso, optionality vira buraco oculto.
- **Oportunidade por superficie em Lente 31.** Mesma oportunidade pode ser viavel em uma superficie e inviavel em outra. Mapear per superficie evita assumption.

### Christensen

- **Inovacao incumbente otimiza para clientes existentes.** Decisoes racionais de servir clientes atuais deixam espaco para entrantes disruptivos. Anti-corpo de incumbentes contra disruption e racional, nao stupidez. Reconhecer para nao cair na armadilha.
- **Disruptive innovation parece irrelevante para core business hoje.** Se parece grande oportunidade obvia, e sustaining provavelmente. Disruptive comeca pequeno em segmento desatendido.

---

## Conexao com lentes irmas (F1)

### Lentes que alimentam esta (upstream)

- **Lente 2 — Requirements.** Requirements existentes definem product-market fit atual. Oportunidades expandem dali. **Termos compartilhados:** Hypothesis (opportunity-level em lens-15; requirement-level em lens-02), Capability.

### Lentes que esta alimenta (downstream)

- **Lente 24 — Positioning.** Oportunidades influenciam posicionamento — entrar em adjacent possible muda positioning. Ciclo de feedback bidirecional. **Termos compartilhados:** Where-to-Play, Strategic Theme, Goal.
- **Lente 19 — Cost.** Optionality cost entra em unit economics. Capability habilitadora tem custo de construcao. **Termos compartilhados:** Optionality Cost, Capability investment.
- **Lente 14 — Coupling.** Optionality tecnica materializa em ACLs + ports + adapters + Composable. **Termos compartilhados:** PBC, Composable, MACH, ACL.
- **Lente 31 — Surfaces.** Mesma oportunidade pode ser viavel em uma superficie e inviavel em outra. Mapear oportunidade x superficie. **Termos compartilhados:** Surface, Adjacent Possible (per surface).
- **Lente 26 — Analytics.** Activation signals quantitativos vem de Lente 26. Sem instrumentacao, signals sao apenas qualitativos. **Termos compartilhados:** Activation Signal (quantitativo).

### Lentes irmas intra-onda (Onda 0)

- **Lente 2 — Requirements** (`lens-02-requirements`)
- **Lente 24 — Positioning** (`lens-24-positioning`)

### Vocabulario compartilhado

- **Capability** — aparece em lens-15 (capability habilitadora de adjacent possible), lens-02 (capability-based planning), lens-14 (capability como PBC), `_core/ABSTRACTION/core/TAXONOMY.md` (Capability Catalog na camada 2). Convencao: Capability declarada em lens-15 como ativo estrategico; sua materializacao tecnica em lens-14; sua exposicao operacional em ABSTRACTION (Capability Catalog).
- **Hypothesis** — aparece em lens-15 (oportunidade hipotetica em horizonte), lens-02 (Lean Hypothesis Canvas como pre-requirement), lens-21 (eval hypothesis para IA). Convencao: hypothesis em lens-15 e mais larga (opportunity-level); em lens-02 e mais especifica (testavel com criterio).
- **Activation Signal** — aparece em lens-15 (signal de ativacao de oportunidade), lens-26 (instrumentacao que produz signal quantitativo). Convencao: signal declarado em lens-15; sua mecanica de medicao em lens-26.
- **Optionality** — aparece em lens-15 (estrategica), lens-14 (tecnica via Composable + ACL), lens-19 (custo via unit economics). Convencao: optionality declarada em lens-15; materializacao em lens-14; custo em lens-19.
- **PBC / Composable / MACH** — aparecem em lens-15 (como optionality tecnica), lens-14 (modelagem de Coupling com PBC + ACL + Composable). Convencao: declaracao em lens-14; uso estrategico em lens-15.
- **Goal / Strategic Theme / Where-to-Play** — aparecem em lens-24 (positioning canonico), lens-15 (oportunidades alinhadas a strategic themes). Convencao: declarado em lens-24; oportunidades em lens-15 referenciam strategic themes de lens-24.
- **Persona** — aparece em lens-24 (target persona), lens-15 (persona em Job Atlas para adjacent possibles), lens-02 (formato de user story), lens-05 (UX persona). Convencao: persona declarada em lens-24; reutilizada onde aparecer.

### Anti-padroes de fronteira

- **Modelar requirement aqui.** Requirements vivem em lens-02. Aqui sao oportunidades (espaco de possibilidades), nao commitments.
- **Modelar positioning aqui.** Positioning vive em lens-24. Aqui sao oportunidades que podem mudar positioning futuramente.
- **Modelar unit economics aqui.** Unit economics vivem em lens-19. Aqui declaramos optionality cost qualitativo; quantitativo materializa em lens-19.
- **Modelar coupling aqui.** Coupling tecnica vive em lens-14. Aqui declaramos que optionality tecnica e necessaria; sua materializacao e lens-14.
- **Modelar plataforma operacional aqui.** Plataforma operacional vive em lens-23. Aqui declaramos platform play estrategico; sua arquitetura em lens-22 + lens-23.

---

## Limites

- **Definir requirements** — pertence a lens-02.
- **Definir positioning + GTM + pricing** — pertence a lens-24.
- **Definir unit economics quantitativas** — pertence a lens-19.
- **Modelar coupling tecnica + Composable architecture** — pertence a lens-14.
- **Modelar plataforma operacional** — pertence a lens-22 (systems) + lens-23 (platform).
- **Definir tecnologias concretas** — pertence a Stack Gate.
- **Definir estilo arquitetural** — pertence a Architecture Gate.

---

## Referencias cruzadas

- **Axis-cross desta lente:** `_core/MODELING_PORTAL/core/lens-15-opportunities/axis-cross.md`
- **Eixos canonicos:** `_core/DECISION_AXES_BY_LENS.md` (secao Lente 15)
- **Refinamentos por plataforma (quando materializados em v1.14+):** `_core/MODELING_PORTAL/platforms/{plataforma}/lens-15/`
- **Agente da lente:** `agents/modeling/wave-0/lens-15-opportunities.md`
- **Schema de output:** `schemas/modeling/per-lens/lens-15-schema.md`
- **Portal de abstracao (para optionality tecnica):** `_core/ABSTRACTION/core/`
- **Framework historico (deprecated v1.13.0):** `_core/MODELING_FRAMEWORK/lentes/lens-15-opportunities.md`

## Historico de versoes do portal

| Versao | Data | Mudancas |
|--------|------|----------|
| 1.0.0 | 2026-05-28 | Versao inicial materializada em v1.13.0. Doutrina migrada de framework e enriquecida com vocabulario canonico expandido (~30 termos), 18 metodos/frameworks (Three Horizons, Wardley Mapping, Crossing the Chasm, Disruptive Innovation, JTBD, Blue Ocean, Strategy Canvas, Six Paths, Platform Strategy, Modular vs Integral, Two-Sided Networks, Real Options, Composable/MACH, Wardley Doctrine, Pretotyping, Capability-Based Planning, Strategic Choice Cascade, Kill Criteria, Pre-mortem), 12 praticas, 12 anti-padroes, 12 heuristicas, gatilhos explicitos + implicitos, conexao com 5 lentes downstream + 1 upstream + 7 termos compartilhados + 5 anti-padroes de fronteira. |
