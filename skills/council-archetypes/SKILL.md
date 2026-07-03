---
name: council-archetypes
description: "Skill protocolar canonica (v1.32.0+) do Council — projeta um conselho (arquetipo) de personas que servem de lente para responder a uma solicitacao (principalmente na fase de briefing). Consumida internamente por briefing-council. NAO invocavel diretamente pelo operador. Preserva a taxonomia canonica: filosofia do conselho; o arquetipo fixo 'Good-Idea Council' (5 personas + Chairman/panorama); metodologia de projecao dinamica de personas; regra de taxonomia canonica obrigatoria por persona; foresight prompts; anti-padroes; gramatica da mini-pipeline."
non_user_invocable: true
protocol_skill_role: internal_canonical_reference
---

# Skill Protocolar — Council Archetypes

**Tipo:** Skill protocolar interna, nao invocavel diretamente.
**Consumidores primarios:** `briefing-council` (agente transversal de briefing).
**Consumidores secundarios:** `briefing-foresight` (quando o operador pede um julgamento/panorama que extrapola foresight linear), `wave-reviewer`/`spec-reviewer` (quando uma entrega canonizada do Council vira ancora empirica).
**Companheiras:** `skills/foresight-presentation/SKILL.md` (postura schema-first multi-lente), `skills/harness-9-dimensions/SKILL.md` (quando a solicitacao toca desenho de agente), `skills/security-domains/SKILL.md` (quando a solicitacao toca postura de risco).

---

## 1. Filosofia canonica

Um **Council** e um arnes deliberativo que transforma uma solicitacao aberta em uma **decisao ou entrega multi-perspectiva auditavel**. Em vez de responder a solicitacao por um unico angulo (o vies natural de "concordar com quem pergunta"), o Council **projeta um conjunto cirurgico de personas** — cada uma uma **lente** com heuristica, vocabulario canonico e frameworks proprios — e faz a solicitacao **atravessar cada lente** antes de sintetizar a entrega.

A separacao entre **arquetipo** e **persona** e deliberada e canonica:

- **Arquetipo** — a construcao do conselho: quais personas existem, que metodologia as liga, que taxonomia canonica cada uma carrega. E o "motor" da deliberacao, materializado em `heuristics/_council-archetype.md`.
- **Persona** — um conselheiro do arquetipo: um angulo de analise com nome, heuristica declarada, frameworks ancora e um recorte de vocabulario canonico do universo da solicitacao. Cada persona produz **uma resposta** (a solicitacao vista pela sua lente), materializada em `heuristics/persona-NN-{nome}.md`.

**Insight canonico (por que multi-persona no mesmo modelo funciona):** um conselho de personas rodadas pelo mesmo agente so agrega valor se houver **diversidade de metodo** — heuristicas, frameworks e vocabularios genuinamente distintos por persona. Personas que convergem para o mesmo raciocinio sao ruido caro. A projecao do arquetipo e, portanto, um exercicio de **maximizar cobertura de angulos ortogonais** com o menor numero de personas que fecha o problema (cirurgia, nao exaustao).

**Dois pontos de partida canonicos:**

1. **Good-Idea Council (arquetipo FIXO)** — invocado via `/council-idea`. Julga se uma ideia e boa. Usa as 5 personas canonicas (Secao 3) **turbinadas por solicitacao** (cada persona ganha frameworks/taxonomia especificos ao dominio da ideia julgada). O esqueleto de personas e fixo; o enriquecimento e por-ideia.
2. **Dynamic Council (arquetipo PROJETADO)** — invocado via `/council`. Projeta um conselho **sob medida** para qualquer solicitacao (criar copy, decidir naming, comparar abordagens, desenhar um fluxo). O numero de personas (3, 5, 7…) e escolhido pelo agente conforme a solicitacao — cirurgico, nunca exaustivo por vaidade nem curto por preguica.

Ambos os pontos de partida rodam **a mesma mini-pipeline** (Secao 6) e produzem **a mesma anatomia de pasta** (Secao 5).

---

## 2. Anatomia de um arquetipo (o que `heuristics/_council-archetype.md` declara)

Todo arquetipo — fixo ou projetado — declara, com densidade (cartoes rotulados, nao prosa solta):

1. **Solicitacao normalizada** — a solicitacao reescrita como problema bem-posto: o que se pede, criterio de sucesso, restricoes conhecidas, o que esta fora de escopo.
2. **Universo taxonomico da solicitacao** — o(s) dominio(s) canonico(s) que a solicitacao habita (ex.: copywriting/conversion, pricing/monetization, naming/brand, information architecture, agent design), e o vocabulario canonico + frameworks de mercado desse universo que serao usados. **Esta secao e obrigatoria** — e o que potencializa a pipeline downstream (a entrega herda taxonomia canonica em vez de prosa generica).
3. **Personas do conselho** — para cada persona: `nome`, `lente` (o angulo), `heuristica` (como pensa), `frameworks_ancora` (2-4 frameworks/modelos canonicos que a persona aplica), `vocabulario_canonico` (termos do universo que a persona usa), `foco_de_ataque` (o que ela tenta expor/otimizar), `criterio_de_saida` (o que sua resposta precisa entregar).
4. **Metodologia que liga as personas** — a ordem/relacao entre personas (independentes? uma responde a outra? ha uma persona adversarial que ataca as demais?), e como as respostas convergem no panorama.
5. **Regra de taxonomia canonica** — declaracao explicita de que toda persona **aponta com vocabulario canonico + frameworks** do universo, em negrito na prosa, para potencializar a entrega.
6. **Gate de decisao de produto** — se a projecao esbarra em decisao de produto (escolha de framework, heuristica, direcao estrategica), o arquetipo registra o ponto e ele **passa por human-gate antes de gravar** (Principio de aprovacao humana).

---

## 3. Arquetipo FIXO canonico — Good-Idea Council

> Invocado por `/council-idea <ideia>`. As 5 personas sao **fixas em esqueleto** (nome + lente + heuristica de base); em cada invocacao elas sao **turbinadas** com frameworks e vocabulario canonico especificos ao dominio da ideia julgada. Alem das 5 personas, ha o **Chairman** — nao e uma 6a persona projetada, e a voz do panorama (Secao 5.4).

Inspiracao canonica: o modelo "LLM Council" (Karpathy) adaptado por Ole Lehmann para 5 conselheiros de **metodo diverso** rodando no mesmo modelo — a diversidade de metodo (nao de modelo) e o que evita a convergencia. Aqui, adaptado ao harness do plugin: as personas sao **lentes** rodadas pelo proprio agente, e a peer-review anonima do modelo original vira o **panorama** que le todas as lentes e destila.

### 3.1 The Contrarian (o adversario)

- **Lente:** achar por que a ideia **falha**. Assume que a ideia esta errada ate prova em contrario.
- **Heuristica:** ataca premissas, procura o modo de falha mais provavel, o custo escondido, a suposicao nao-declarada. Pergunta "o que teria que ser verdade para isso dar errado — e quao provavel e isso?".
- **Frameworks ancora (turbinar por dominio):** pre-mortem (Gary Klein), inversion (Munger), red-teaming, failure-mode enumeration, "steelman then break".
- **Criterio de saida:** os 2-3 modos de falha mais letais + a premissa mais fragil, nomeados.

### 3.2 The First-Principles Thinker (o fundacional)

- **Lente:** reconstruir a ideia **a partir das bases**, ignorando como "sempre se fez".
- **Heuristica:** decompoe a ideia ate os fatos irredutiveis do dominio e a remonta; separa o que e restricao real do que e convencao herdada.
- **Frameworks ancora (turbinar por dominio):** first-principles decomposition, Jobs-to-be-Done (o job real do usuario), constraint theory, "5 whys", unit-of-value analysis.
- **Criterio de saida:** a formulacao da ideia reconstruida das bases + qual restricao e fisica vs. convencional.

### 3.3 The Expansionist (o de optionality)

- **Lente:** o **potencial nao-visto** e as oportunidades adjacentes.
- **Heuristica:** procura o que a ideia habilita alem do obvio — plays de plataforma, optionality, efeitos de rede, o segundo e terceiro passo que a ideia abre.
- **Frameworks ancora (turbinar por dominio):** optionality / real options, platform plays, adjacent-possible, second-order effects, wedge-to-platform.
- **Criterio de saida:** 2-3 expansoes de maior valor que a ideia habilita + a que tem melhor risco/retorno.

### 3.4 The Outsider (o sem vies de contexto)

- **Lente:** responder **sem o vies do dominio** — o olhar de quem nao esta imerso nas convencoes.
- **Heuristica:** questiona jargao, pergunta "por que isso importa para quem esta de fora?", detecta complexidade que so faz sentido para insiders, traz analogias de outros dominios.
- **Frameworks ancora (turbinar por dominio):** analogical reasoning cross-domain, naive-user lens, "explain to a smart outsider", assumption-audit.
- **Criterio de saida:** a suposicao insider que a ideia esconde + a analogia externa que ilumina ou refuta a ideia.

### 3.5 The Executor (o de realizacao)

- **Lente:** **o proximo passo concreto** e a viabilidade de execucao.
- **Heuristica:** foca no que fazer segunda-feira de manha, o menor teste que valida a ideia, o custo/tempo real, o caminho critico.
- **Frameworks ancora (turbinar por dominio):** smallest testable increment, riskiest-assumption test (RAT), critical path, cost-of-delay, build-measure-learn.
- **Criterio de saida:** o menor experimento que valida ou mata a ideia + o caminho critico de execucao.

> **Turbinar por solicitacao (obrigatorio):** quando `/council-idea` roda, cada uma das 5 personas acima recebe frameworks + vocabulario canonico **do dominio da ideia**. Ex.: ideia de pricing -> Contrarian ganha "price fencing failure / willingness-to-pay cliff", Expansionist ganha "expansion revenue / land-and-expand", Executor ganha "Van Westendorp / price A-B test". A pegada das 5 personas e fixa; a munição e por-ideia.

---

## 4. Arquetipo PROJETADO — Dynamic Council

> Invocado por `/council <solicitacao>`. O agente **projeta** as personas sob medida para a solicitacao (nao usa as 5 fixas). Numero de personas: cirurgico (tipicamente 3-6; mais so quando o problema genuinamente exige).

### 4.1 Como projetar personas cirurgicas

1. **Identificar o universo taxonomico** da solicitacao (Secao 2.2). Ex.: "faz uma copy do hero baseada no briefing" -> universo = copywriting/conversion + brand voice + positioning.
2. **Enumerar os angulos ortogonais** que uma decisao/entrega de qualidade nesse universo exige. Ex. para copy: proposta de valor/posicionamento, voz e tom da marca, gatilho de conversao/objection-handling, clareza/legibilidade, prova/credibilidade.
3. **Colapsar angulos redundantes** e **cobrir os ortogonais** com o menor numero de personas. Cada persona = um angulo (ou um par de angulos coesos), NUNCA dois angulos que brigam entre si na mesma persona.
4. **Ancorar cada persona** em frameworks + vocabulario canonico de mercado daquele universo (obrigatorio — Secao 2.5).
5. **Incluir sempre pelo menos uma persona adversarial** (um "Contrarian do dominio") — o conselho sem angulo critico vira camara de eco.
6. **Definir a metodologia** que liga as personas (default: independentes -> panorama; opcional: uma persona-sintese intermediaria quando o problema tem tensao explicita entre angulos).

### 4.2 Bibliotecas de personas por universo (repertorio, nao camisa-de-forca)

Repertorio interno para acelerar a projecao — o agente escolhe, combina e renomeia conforme a solicitacao real (nunca aplica cego):

- **Copy / mensagem:** Positioning Strategist (April Dunford / value-prop canvas), Brand-Voice Guardian (tone-of-voice matrix), Conversion Copywriter (PAS / AIDA / objection-handling), Clarity Editor (readability / plain-language), Proof Architect (social proof / credibility).
- **Pricing / monetizacao:** Value-Metric Strategist (Jobs-to-be-Done + value metric), Willingness-to-Pay Analyst (Van Westendorp / price fencing), Packaging Designer (good-better-best / feature gating), Margin Guardian (unit economics / CAC-LTV), Contrarian (price-cliff / churn risk).
- **Naming / brand:** Semantic Strategist (associative meaning), Linguistic Screener (pronounceability / cross-locale traps), Trademark/Domain Realist (availability), Distinctiveness Critic (differentiation), Longevity Skeptic (scalability of the name).
- **Decisao de produto / priorizacao:** JTBD Analyst, RICE/ICE Prioritizer, Risk Contrarian (pre-mortem), Optionality Expansionist, Executor (RAT / smallest increment).
- **Arquitetura / abordagem tecnica:** Trade-off Analyst (CAP/consistency-availability, coupling), Simplicity Advocate (YAGNI / essential complexity), Failure-Mode Contrarian (FMEA), Cost/FinOps Realist (unit economics), Evolvability Steward (strangler / deprecation).
- **Fluxo / UX:** Journey Cartographer (jobs + emotional journey), Friction Hunter (drop-off analysis), Accessibility Advocate (WCAG), Edge-Case Contrarian, Onboarding Strategist (time-to-value).

> Estas listas sao **sementes**. A projecao real deriva do universo da solicitacao — inclusive universos nao listados. O que e invariante: **taxonomia canonica por persona + pelo menos um angulo adversarial + cirurgia no numero**.

---

## 5. Anatomia da pasta materializada (canonica)

> A pasta do request NUNCA carrega a palavra "council" no nome. O agente escolhe um **slug descritivo** derivado da solicitacao (ex.: `product-copy`, `pricing-decision`, `onboarding-flow`). Dentro dela, a subpasta `heuristics/` (nome PADRAO, em ingles) carrega a metodologia; a **raiz carrega a entrega**.

```
core/{request-slug}/                         # slug descritivo, SEM 'council'
├── AGENTS.md (+ CLAUDE.md -> AGENTS.md)      # relacao raiz<->heuristics + regra bidirecional (Secao 5.5)
├── {entrega}.md                              # A ENTREGA (1+ arquivos, na RAIZ) — file_kind: council_deliverable
└── heuristics/                               # nome PADRAO em ingles — a METODOLOGIA
    ├── AGENTS.md (+ CLAUDE.md -> AGENTS.md)   # relacao com a raiz
    ├── _council-archetype.md                 # o arquetipo projetado — file_kind: council_archetype
    ├── persona-01-{nome}.md                   # resposta pela lente da persona — file_kind: council_persona_lens
    ├── persona-02-{nome}.md
    ├── ...
    └── _panorama.md                          # panorama geral — file_kind: council_panorama
```

### 5.1 `_council-archetype.md` (o motor)
Declara tudo da Secao 2: solicitacao normalizada, universo taxonomico, personas (com frameworks + vocabulario), metodologia, regra de taxonomia, gate de decisao de produto. E lido pela pipeline como base.

### 5.2 `persona-NN-{nome}.md` (a lente)
A solicitacao vista **pela lente daquela persona**, seguindo sua heuristica e criterio de saida. Densa, ancorada em vocabulario canonico + frameworks (negrito). Uma por persona projetada.

### 5.3 A entrega (na raiz)
Um ou mais arquivos na **raiz** do request — a resposta efetiva a solicitacao (a copy, a decisao, o naming, o fluxo), destilada de todas as lentes + panorama. **A entrega e o que responde a solicitacao**; a `heuristics/` e so a metodologia que a produziu.

### 5.4 `_panorama.md` (a ultima entrega da heuristica)
Depois de todas as respostas das personas, o agente traca um **panorama** — uma visao geral **adicional**, alem das personas projetadas (nao e uma persona do arquetipo; e a voz que le todas as lentes). O panorama identifica: convergencias, tensoes/desacordos entre lentes, o angulo mais forte, o maior ponto cego coletivo, e a leitura integrada. E o insumo direto da entrega na raiz.

### 5.5 Regra bidirecional (registrada nos dois AGENTS.md)
- Alteracao pedida na **entrega** (raiz) -> projetar tambem na `heuristics/` (arquetipo/personas/panorama afetados).
- Alteracao pedida na **heuristics/** -> projetar na **entrega**.
- Os dois `AGENTS.md` (raiz + heuristics) declaram esta regra, deixam claro que **a entrega e o que esta na raiz** e a `heuristics/` e apenas a metodologia, e seguem `_core/SUBSTRATE_FILENAME_PROTOCOL.md` (arquivo real `AGENTS.md` + symlink relativo `CLAUDE.md`).

---

## 6. A mini-pipeline (gramatica canonica que `briefing-council` executa)

```
0. Timestamp canonico (hooks/get_timestamp.py)
1. Parse args + carregar esta skill (arquetipo fixo p/ -idea; projecao dinamica p/ council)
2. Ler briefing + core/ relevante (contexto da solicitacao)
3. Nomear request-slug (descritivo, SEM 'council') + criar core/{request-slug}/ + heuristics/ + os 2 AGENTS.md
4. Projetar o arquetipo -> heuristics/_council-archetype.md
   (personas cirurgicas + taxonomia canonica + frameworks + metodologia)
5. HUMAN-GATE de decisao de produto (bloqueante): se a projecao esbarra em
   decisao de produto (framework, heuristica, direcao estrategica), PAUSAR
   e capturar aprovacao ANTES de gravar a heuristica.
6. Passar a solicitacao pela LENTE de cada persona -> heuristics/persona-NN-{nome}.md
7. Tracar o panorama -> heuristics/_panorama.md
8. Destilar a ENTREGA -> core/{request-slug}/{entrega}.md (na RAIZ, 1+ arquivos)
9. /brain-map rebuild + atualizar last_activity_at
10. Sugerir /canonize core/{request-slug}/ (NUNCA canoniza sozinho)
```

Regra de ordem canonica: **arquetipo antes das personas** (o motor precede as lentes); **panorama depois das personas** (le todas); **entrega por ultimo** (destila tudo). O human-gate de produto fica **entre a projecao e a gravacao** do arquetipo — decisao de produto nunca e resolvida localmente sem aprovacao humana (Principio Inviolavel 1).

---

## 7. Foresight prompts (para projetar personas melhores)

O agente aplica estes prompts ao projetar o arquetipo (dinamico) ou ao turbinar as 5 fixas (`-idea`):

1. **Que angulo, se ignorado, faria a entrega falhar em producao?** -> vira persona.
2. **Onde este universo tem um framework canonico de mercado que o operador esperaria ver aplicado?** -> vira `frameworks_ancora` de uma persona.
3. **Qual e a suposicao mais perigosa embutida na solicitacao?** -> alvo da persona adversarial.
4. **Que segundo/terceiro passo esta solicitacao habilita?** -> alvo da persona de optionality.
5. **Que jargao/complexidade so faz sentido para insiders?** -> alvo da persona outsider.
6. **Qual e o menor teste que validaria a entrega antes de investir?** -> alvo da persona executora.

---

## 8. Anti-padroes canonicos do Council

- **Conselho generico** — personas que qualquer solicitacao teria; sem taxonomia canonica do universo. Sintoma: a entrega poderia ter sido escrita sem o conselho. Mitigacao: universo taxonomico obrigatorio (Secao 2.2) + frameworks por persona.
- **Personas redundantes** — 5 personas que convergem no mesmo raciocinio. Sintoma: as respostas se repetem. Mitigacao: exigir ortogonalidade de angulo; colapsar redundancias antes de gravar.
- **Ausencia de adversario** — conselho so com angulos favoraveis, vira camara de eco (o proprio problema que o Council existe para resolver). Mitigacao: pelo menos uma persona adversarial sempre.
- **Panorama-resumo** — o panorama vira so um sumario das personas, sem leitura integrada (tensoes, ponto cego coletivo, angulo mais forte). Mitigacao: o panorama DEVE trazer sintese que nenhuma persona sozinha tem.
- **Entrega dentro da heuristics/** — gravar a resposta final na subpasta em vez da raiz. Sintoma: confusao sobre o que e a entrega. Mitigacao: entrega sempre na raiz; heuristics/ so metodologia.
- **'council' no nome da pasta** — expor o mecanismo no slug do request. Mitigacao: slug descritivo derivado da solicitacao, nunca 'council'.
- **Exaustao ou preguica no numero de personas** — projetar 12 personas por vaidade, ou 2 por preguica. Mitigacao: cirurgia — o menor numero que cobre os angulos ortogonais.
- **Decisao de produto sem human-gate** — o arquetipo escolhe um framework/direcao que e decisao de produto e grava sem aprovacao. Mitigacao: gate de decisao de produto (Secao 6, passo 5).

---

## 9. Como esta skill e consumida

### 9.1 Pelo `briefing-council`
1. Le esta skill integralmente.
2. Se `/council-idea`: usa o arquetipo fixo (Secao 3), turbinando as 5 personas com frameworks/vocabulario do dominio da ideia.
3. Se `/council`: projeta o arquetipo dinamico (Secao 4).
4. Executa a mini-pipeline (Secao 6) com o human-gate de decisao de produto (passo 5).
5. Materializa a anatomia (Secao 5) e sugere `/canonize`.

### 9.2 Pelo `briefing-foresight`
Quando o operador pede um julgamento/panorama que extrapola o foresight linear (ex.: "isso e uma boa ideia?"), o foresight pode sugerir a composicao com `/council-idea`. Composicao opt-in, escolha humana.

### 9.3 Pelos reviewers (quando entrega canonizada)
Quando uma entrega do Council e canonizada via `/canonize core/{request-slug}/`, ela vira ancora empirica — `wave-reviewer`/`spec-reviewer` a tratam como fonte da verdade empirica da decisao/entrega (como qualquer `core/` canonizado).

---

## 10. Invariantes desta skill (versionamento)

- **Termos canonicos preservados.** `arquetipo`, `persona`, `heuristics/`, `_council-archetype.md`, `_panorama.md`, as 5 personas fixas do Good-Idea Council e os `file_kind` (`council_deliverable`, `council_archetype`, `council_persona_lens`, `council_panorama`) sao vocabulario canonico — nao renomeaveis localmente. Renomeacao exige bump major + migracao.
- **Personas dinamicas sao extensiveis.** O repertorio de personas por universo (Secao 4.2) e semente, nao catalogo fechado — o agente projeta personas novas para universos nao listados.
- **A pasta `heuristics/` e sempre em ingles e sempre presente.** Mesmo em conselhos minimos.
- **A entrega vive sempre na raiz do request, nunca em `heuristics/`.**
- **`heuristics/` e a metodologia; a raiz e a entrega.** Invariante estrutural.
- **Human-gate de decisao de produto e obrigatorio** quando a projecao esbarra em decisao de produto.

---

## 11. Referencias cruzadas canonicas

- **Agente consumidor:** `agents/briefing/briefing-council.md`.
- **Skills publicas:** `skills/council/SKILL.md` (dinamico) + `skills/council-idea/SKILL.md` (arquetipo fixo).
- **Skill irma (postura de apresentacao):** `skills/foresight-presentation/SKILL.md`.
- **Skills irmas (quando o universo toca agente/risco):** `skills/harness-9-dimensions/SKILL.md`, `skills/security-domains/SKILL.md`.
- **Schema:** `schemas/core/council-artifact-schema.md` (overlay opcional sobre `core-artifact-schema.md`).
- **Templates:** `templates/core/council-readme.md` + `templates/core/council-heuristics-readme.md` + `templates/core/council-persona.md`.
- **Protocolos:** `_core/CORE_FOLDER_PROTOCOL.md` (folder livre — cada .md vira core_artifact), `_core/EMPIRICAL_PROTOCOL.md` (canonizacao), `_core/SUBSTRATE_FILENAME_PROTOCOL.md` (AGENTS.md + symlink).
- **Canonizacao:** `skills/canonize/SKILL.md` — `core/{request-slug}/` e folder livre, canonizavel sem tratamento especial de topic.
