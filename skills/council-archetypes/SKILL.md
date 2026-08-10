---
name: council-archetypes
description: "Skill protocolar canônica (v1.32.0+) do Council — projeta um conselho (arquétipo) de personas que servem de lente para responder a uma solicitação (principalmente na fase de briefing). Consumida internamente por briefing-council. NÃO invocável diretamente pelo operador. Preserva a taxonomia canônica: filosofia do conselho; metodologia de projeção dinâmica de personas; regra de taxonomia canônica obrigatória por persona; foresight prompts; anti-padrões; gramática da mini-pipeline; anatomia da rodada datada (heuristics/ estável + delivery-{run-id}/ append-only)."
non_user_invocable: true
protocol_skill_role: internal_canonical_reference
---

# Skill Protocolar — Council Archetypes

**Tipo:** Skill protocolar interna, não invocável diretamente.
**Consumidores primários:** `briefing-council` (agente transversal de briefing).
**Consumidores secundários:** `briefing-foresight` (quando o operador pede um julgamento/panorama que extrapola foresight linear), `wave-reviewer`/`spec-reviewer` (quando uma entrega canonizada do Council vira âncora empírica).
**Companheiras:** `skills/foresight-presentation/SKILL.md` (postura schema-first multi-lente), `skills/harness-9-dimensions/SKILL.md` (quando a solicitação toca desenho de agente), `skills/security-domains/SKILL.md` (quando a solicitação toca postura de risco).

---

## 1. Filosofia canônica

Um **Council** é um arnês deliberativo que transforma uma solicitação aberta em uma **decisão ou entrega multi-perspectiva auditável**. Em vez de responder a solicitação por um único ângulo (o viés natural de "concordar com quem pergunta"), o Council **projeta um conjunto cirúrgico de personas** — cada uma uma **lente** com heurística, vocabulário canônico e frameworks próprios — e faz a solicitação **atravessar cada lente** antes de sintetizar a entrega.

A separação entre **arquétipo** e **persona** é deliberada e canônica:

- **Arquétipo** — a construção do conselho: quais personas existem, que metodologia as liga, que taxonomia canônica cada uma carrega. É o "motor" da deliberação, materializado em `heuristics/_council-archetype.md`.
- **Persona** — um conselheiro do arquétipo: um ângulo de análise com nome, heurística declarada, frameworks âncora e um recorte de vocabulário canônico do universo da solicitação. Cada persona produz **uma resposta** (a solicitação vista pela sua lente), materializada em `heuristics/persona-NN-{nome}.md`.

**Insight canônico (por que multi-persona no mesmo modelo funciona):** um conselho de personas rodadas pelo mesmo agente só agrega valor se houver **diversidade de método** — heurísticas, frameworks e vocabulários genuinamente distintos por persona. Personas que convergem para o mesmo raciocínio são ruído caro. A projeção do arquétipo é, portanto, um exercício de **maximizar cobertura de ângulos ortogonais** com o menor número de personas que fecha o problema (cirurgia, não exaustão).

**Ponto de partida único — projeção dinâmica.** Invocado via `/council`. O agente **projeta** um conselho **sob medida** para qualquer solicitação (criar copy, decidir naming, comparar abordagens, desenhar um fluxo, **julgar se uma ideia é boa**). O número de personas (3, 5, 7…) é escolhido pelo agente conforme a solicitação — cirúrgico, nunca exaustivo por vaidade nem curto por preguiça.

> **Nota histórica (v1.62.0):** havia um segundo ponto de partida — o arquétipo FIXO "Good-Idea Council" (`/council-idea`, 5 conselheiros canônicos). Foi **descontinuado** — redundante depois que os tribunais entraram, e o conselho dinâmico já cobre o caso "isso é uma boa ideia?" projetando um roster com forte ângulo adversarial sob medida ao domínio da ideia. A projeção dinâmica é agora o caminho único.

---

## 2. Anatomia de um arquétipo (o que `heuristics/_council-archetype.md` declara)

Todo arquétipo declara, com densidade (cartões rotulados, não prosa solta):

1. **Solicitação normalizada** — a solicitação reescrita como problema bem-posto: o que se pede, critério de sucesso, restrições conhecidas, o que está fora de escopo.
2. **Universo taxonômico da solicitação** — o(s) domínio(s) canônico(s) que a solicitação habita (ex.: copywriting/conversion, pricing/monetization, naming/brand, information architecture, agent design), e o vocabulário canônico + frameworks de mercado desse universo que serão usados. **Esta seção é obrigatória** — é o que potencializa a pipeline downstream (a entrega herda taxonomia canônica em vez de prosa genérica).
3. **Personas do conselho** — para cada persona: `nome`, `lente` (o ângulo), `heuristica` (como pensa), `frameworks_ancora` (2-4 frameworks/modelos canônicos que a persona aplica), `vocabulario_canonico` (termos do universo que a persona usa), `foco_de_ataque` (o que ela tenta expor/otimizar), `criterio_de_saida` (o que sua resposta precisa entregar).
4. **Metodologia que liga as personas** — a ordem/relação entre personas (independentes? uma responde a outra? há uma persona adversarial que ataca as demais?), e como as respostas convergem no panorama.
5. **Regra de taxonomia canônica** — declaração explícita de que toda persona **aponta com vocabulário canônico + frameworks** do universo, em negrito na prosa, para potencializar a entrega.
6. **Gate de decisão de produto** — se a projeção esbarra em decisão de produto (escolha de framework, heurística, direção estratégica), o arquétipo registra o ponto e ele **passa por human-gate antes de gravar** (Princípio de aprovação humana).

---

## 3. Projeção dinâmica (como o arquétipo é montado)

> Invocado por `/council <solicitacao>`. O agente **projeta** as personas sob medida para a solicitação. Número de personas: cirúrgico (tipicamente 3-6; mais só quando o problema genuinamente exige).

### 3.1 Como projetar personas cirúrgicas

1. **Identificar o universo taxonômico** da solicitação (Seção 2.2). Ex.: "faz uma copy do hero baseada no briefing" -> universo = copywriting/conversion + brand voice + positioning.
2. **Enumerar os ângulos ortogonais** que uma decisão/entrega de qualidade nesse universo exige. Ex. para copy: proposta de valor/posicionamento, voz e tom da marca, gatilho de conversão/objection-handling, clareza/legibilidade, prova/credibilidade.
3. **Colapsar ângulos redundantes** e **cobrir os ortogonais** com o menor número de personas. Cada persona = um ângulo (ou um par de ângulos coesos), NUNCA dois ângulos que brigam entre si na mesma persona.
4. **Ancorar cada persona** em frameworks + vocabulário canônico de mercado daquele universo (obrigatório — Seção 2.5).
5. **Incluir sempre pelo menos uma persona adversarial** (um "Contrarian do domínio") — o conselho sem ângulo crítico vira câmara de eco. Quando a solicitação é "isso é uma boa ideia?", o ângulo adversarial ganha peso (pre-mortem, inversion, red-teaming) — mas ainda projetado sob medida ao domínio da ideia, não um esqueleto fixo.
6. **Definir a metodologia** que liga as personas (default: independentes -> panorama; opcional: uma persona-síntese intermediária quando o problema tem tensão explícita entre ângulos).

### 3.2 Bibliotecas de personas por universo (repertório, não camisa-de-força)

Repertório interno para acelerar a projeção — o agente escolhe, combina e renomeia conforme a solicitação real (nunca aplica cego):

- **Copy / mensagem:** Positioning Strategist (April Dunford / value-prop canvas), Brand-Voice Guardian (tone-of-voice matrix), Conversion Copywriter (PAS / AIDA / objection-handling), Clarity Editor (readability / plain-language), Proof Architect (social proof / credibility).
- **Pricing / monetização:** Value-Metric Strategist (Jobs-to-be-Done + value metric), Willingness-to-Pay Analyst (Van Westendorp / price fencing), Packaging Designer (good-better-best / feature gating), Margin Guardian (unit economics / CAC-LTV), Contrarian (price-cliff / churn risk).
- **Naming / brand:** Semantic Strategist (associative meaning), Linguistic Screener (pronounceability / cross-locale traps), Trademark/Domain Realist (availability), Distinctiveness Critic (differentiation), Longevity Skeptic (scalability of the name).
- **Julgar uma ideia:** Contrarian (pre-mortem Klein / inversion Munger / red-teaming), First-Principles Thinker (decomposição às bases / restrição real vs convenção), Expansionist (optionality / platform plays / second-order effects), Outsider (analogias cross-domain / naive-user lens), Executor (riskiest-assumption test / smallest testable increment) — turbinados com frameworks do domínio da ideia.
- **Decisão de produto / priorização:** JTBD Analyst, RICE/ICE Prioritizer, Risk Contrarian (pre-mortem), Optionality Expansionist, Executor (RAT / smallest increment).
- **Arquitetura / abordagem técnica:** Trade-off Analyst (CAP/consistency-availability, coupling), Simplicity Advocate (YAGNI / essential complexity), Failure-Mode Contrarian (FMEA), Cost/FinOps Realist (unit economics), Evolvability Steward (strangler / deprecation).
- **Fluxo / UX:** Journey Cartographer (jobs + emotional journey), Friction Hunter (drop-off analysis), Accessibility Advocate (WCAG), Edge-Case Contrarian, Onboarding Strategist (time-to-value).

> Estas listas são **sementes**. A projeção real deriva do universo da solicitação — inclusive universos não listados. O que é invariante: **taxonomia canônica por persona + pelo menos um ângulo adversarial + cirurgia no número**.

---

## 4. Anatomia da pasta materializada (rodada datada — v1.62.0+)

> Council é um **topic dedicado datado** (`core/council/`) desde v1.62.0. A pasta da rodada é `{assunto-slug}-{run-id}/`, onde o assunto-slug é descritivo, derivado da solicitação, e **NUNCA carrega a palavra 'council'**. Dentro dela: o índice `_council.md`, a subpasta `heuristics/` (a metodologia, **estável na rodada**) e uma pasta `delivery-{run-id}/` por entrega (**append-only**).

```
core/council/                                     # topic FIXO (== canonical_topic; sem remap, como security)
├── README.md                                     # file_kind: council_readme — índice de conselhos
└── {assunto-slug}-{council_run_id}/              # UMA solicitação; datada; assunto-slug SEM 'council'
    ├── _council.md                               # file_kind: council_index — índice da rodada (NÃO AGENTS.md)
    ├── heuristics/                               # a METODOLOGIA — estável na rodada
    │   ├── _council-archetype.md                 # o arquétipo projetado — file_kind: council_archetype
    │   ├── persona-01-{nome}.md                  # resposta pela lente da persona — file_kind: council_persona_lens
    │   ├── persona-02-{nome}.md
    │   ├── ...
    │   └── _panorama.md                          # panorama geral — file_kind: council_panorama
    └── delivery-{delivery_run_id}/               # APPEND-ONLY, datada — reusa a MESMA heuristics/
        └── {entrega}.md                          # A ENTREGA (1+ arquivos) — file_kind: council_deliverable
```

### 4.1 `_council.md` (o índice da rodada)
Declara: a solicitação normalizada + critério de sucesso + fora de escopo; o roster de personas (tabela nome — lente — frameworks); o ponteiro para `heuristics/`; e o **ledger de deliveries** (`delivery_refs[]`, que cresce a cada entrega) + a regra append-only. É o substrato-índice — **substitui o antigo `AGENTS.md`** (evita o guard `substrate_filename_violation` e a injeção de header espúria; Council não usa mais symlink `CLAUDE.md`).

### 4.2 `_council-archetype.md` (o motor)
Declara tudo da Seção 2: solicitação normalizada, universo taxonômico, personas (com frameworks + vocabulário), metodologia, regra de taxonomia, gate de decisão de produto. É lido pela pipeline como base. Estável na rodada.

### 4.3 `persona-NN-{nome}.md` (a lente)
A solicitação vista **pela lente daquela persona**, seguindo sua heurística e critério de saída. Densa, ancorada em vocabulário canônico + frameworks (negrito). Uma por persona projetada.

### 4.4 `_panorama.md` (a última entrega da heurística)
Depois de todas as respostas das personas, o agente traça um **panorama** — uma visão geral **adicional**, além das personas projetadas (não é uma persona do arquétipo; é a voz que lê todas as lentes). O panorama identifica: convergências, tensões/desacordos entre lentes, o ângulo mais forte, o maior ponto cego coletivo, e a leitura integrada. É o insumo direto da entrega.

### 4.5 A entrega (em `delivery-{run-id}/`)
Um ou mais arquivos dentro de uma pasta `delivery-{delivery_run_id}/` — a resposta efetiva à solicitação (a copy, a decisão, o naming, o fluxo), destilada de todas as lentes + panorama. **A entrega é o que responde à solicitação**; a `heuristics/` é só a metodologia que a produziu.

### 4.6 Disciplina append-only datada (substitui a antiga regra bidirecional)
- A `heuristics/` é **estável na rodada**. Uma segunda entrega usando a mesma metodologia cria uma **nova** pasta `delivery-{novo-run-id}/` e reusa a `heuristics/` — nunca muta uma entrega passada nem reescreve a metodologia.
- Mudança **material** da metodologia (novas personas, frameworks diferentes) ⇒ **nova rodada** `{assunto-slug}-{novo-run-id}/`, não edição in-place.
- A regra bidirecional entrega↔heuristics (v1.32.0-v1.61.0) foi **descartada** — era incoerente com N entregas por uma metodologia (editar uma entrega não pode projetar de volta sem corromper as outras).

---

## 5. A mini-pipeline (gramática canônica que `briefing-council` executa)

```
0. Timestamp canônico + run-id: `python3 hooks/get_timestamp.py --fs-safe` (v1.91.0+ — uma chamada; o helper já emite a forma de nome de pasta)
1. Parse args + carregar esta skill (projeção dinâmica)
2. Ler briefing + core/ relevante (contexto da solicitação)
3. Nomear assunto-slug (descritivo, SEM 'council') + criar core/council/{assunto-slug}-{run-id}/
   + heuristics/ + o índice _council.md (NÃO AGENTS.md); criar/atualizar core/council/README.md
4. Projetar o arquétipo -> heuristics/_council-archetype.md
   (personas cirúrgicas + taxonomia canônica + frameworks + metodologia)
5. HUMAN-GATE de decisão de produto (bloqueante): se a projeção esbarra em
   decisão de produto (framework, heurística, direção estratégica), PAUSAR
   e capturar aprovação ANTES de gravar a heurística.
6. Passar a solicitação pela LENTE de cada persona -> heuristics/persona-NN-{nome}.md
7. Traçar o panorama -> heuristics/_panorama.md
8. Destilar a ENTREGA -> core/council/{assunto-slug}-{run-id}/delivery-{run-id}/{entrega}.md
   + atualizar delivery_refs[] no _council.md
9. /brain-map rebuild + atualizar last_activity_at
10. Sugerir /canonize core/council/{assunto-slug}-{run-id}/... (NUNCA canoniza sozinho)
```

Regra de ordem canônica: **arquétipo antes das personas** (o motor precede as lentes); **panorama depois das personas** (lê todas); **entrega por último** (destila tudo). O human-gate de produto fica **entre a projeção e a gravação** do arquétipo — decisão de produto nunca é resolvida localmente sem aprovação humana (Princípio Inviolável 1).

---

## 6. Foresight prompts (para projetar personas melhores)

O agente aplica estes prompts ao projetar o arquétipo dinâmico:

1. **Que ângulo, se ignorado, faria a entrega falhar em produção?** -> vira persona.
2. **Onde este universo tem um framework canônico de mercado que o operador esperaria ver aplicado?** -> vira `frameworks_ancora` de uma persona.
3. **Qual é a suposição mais perigosa embutida na solicitação?** -> alvo da persona adversarial.
4. **Que segundo/terceiro passo esta solicitação habilita?** -> alvo da persona de optionality.
5. **Que jargão/complexidade só faz sentido para insiders?** -> alvo da persona outsider.
6. **Qual é o menor teste que validaria a entrega antes de investir?** -> alvo da persona executora.

---

## 7. Anti-padrões canônicos do Council

- **Conselho genérico** — personas que qualquer solicitação teria; sem taxonomia canônica do universo. Sintoma: a entrega poderia ter sido escrita sem o conselho. Mitigação: universo taxonômico obrigatório (Seção 2.2) + frameworks por persona.
- **Personas redundantes** — personas que convergem no mesmo raciocínio. Sintoma: as respostas se repetem. Mitigação: exigir ortogonalidade de ângulo; colapsar redundâncias antes de gravar.
- **Ausência de adversário** — conselho só com ângulos favoráveis, vira câmara de eco (o próprio problema que o Council existe para resolver). Mitigação: pelo menos uma persona adversarial sempre.
- **Panorama-resumo** — o panorama vira só um sumário das personas, sem leitura integrada (tensões, ponto cego coletivo, ângulo mais forte). Mitigação: o panorama DEVE trazer síntese que nenhuma persona sozinha tem.
- **Entrega fora de `delivery-{run-id}/`** — gravar a resposta final na raiz da rodada ou dentro de `heuristics/`. Sintoma: confusão sobre o que é a entrega. Mitigação: entrega sempre numa pasta `delivery-{run-id}/` datada; `heuristics/` só metodologia.
- **Mutar entrega passada / reescrever a heuristics/** — editar in-place em vez de nova pasta/nova rodada. Mitigação: disciplina append-only (Seção 4.6).
- **'council' no nome do assunto-slug** — expor o mecanismo no slug. Mitigação: slug descritivo derivado da solicitação, nunca 'council'.
- **Exaustão ou preguiça no número de personas** — projetar 12 personas por vaidade, ou 2 por preguiça. Mitigação: cirurgia — o menor número que cobre os ângulos ortogonais.
- **Decisão de produto sem human-gate** — o arquétipo escolhe um framework/direção que é decisão de produto e grava sem aprovação. Mitigação: gate de decisão de produto (Seção 5, passo 5).

---

## 8. Como esta skill é consumida

### 8.1 Pelo `briefing-council`
1. Lê esta skill integralmente.
2. Projeta o arquétipo dinâmico (Seção 3).
3. Executa a mini-pipeline (Seção 5) com o human-gate de decisão de produto (passo 5).
4. Materializa a anatomia datada (Seção 4) e sugere `/canonize`.

### 8.2 Pelo `briefing-foresight`
Quando o operador pede um julgamento/panorama que extrapola o foresight linear (ex.: "isso é uma boa ideia?"), o foresight pode sugerir a composição com `/council`. Composição opt-in, escolha humana.

### 8.3 Pelos reviewers (quando entrega canonizada)
Quando uma entrega do Council é canonizada via `/canonize core/council/{assunto-slug}-{run-id}/...`, ela vira âncora empírica — `wave-reviewer`/`spec-reviewer` a tratam como fonte da verdade empírica da decisão/entrega (como qualquer `core/` canonizado). Council é âncora empírica **genérica** — não é uma postura de consumo mandatório pelas lentes (sem finding no `wave-reviewer §5.12`).

---

## 9. Invariantes desta skill (versionamento)

- **Termos canônicos preservados.** `arquetipo`, `persona`, `heuristics/`, `_council.md`, `_council-archetype.md`, `_panorama.md`, `delivery-{run-id}/` e os `file_kind` (`council_readme`, `council_index`, `council_archetype`, `council_persona_lens`, `council_panorama`, `council_deliverable`) são vocabulário canônico — não renomeáveis localmente. Renomeação exige bump major + migração.
- **Personas dinâmicas são extensíveis.** O repertório de personas por universo (Seção 3.2) é semente, não catálogo fechado — o agente projeta personas novas para universos não listados.
- **A pasta `heuristics/` é sempre em inglês, sempre presente, e estável na rodada.** Mesmo em conselhos mínimos.
- **A entrega vive sempre numa pasta `delivery-{run-id}/`, nunca na raiz da rodada nem em `heuristics/`.**
- **Rodadas datadas e imutáveis; entregas append-only.** Nova entrega ⇒ nova pasta `delivery-{run-id}/`; nova metodologia ⇒ nova rodada.
- **`_council.md` é o índice; Council não usa `AGENTS.md`.**
- **Human-gate de decisão de produto é obrigatório** quando a projeção esbarra em decisão de produto.

---

## 10. Referências cruzadas canônicas

- **Agente consumidor:** `agents/briefing/briefing-council.md`.
- **Skill pública:** `skills/council/SKILL.md`.
- **Skill irmã (postura de apresentação):** `skills/foresight-presentation/SKILL.md`.
- **Skills irmãs (quando o universo toca agente/risco):** `skills/harness-9-dimensions/SKILL.md`, `skills/security-domains/SKILL.md`.
- **Schema:** `schemas/core/council-artifact-schema.md` (topic dedicado datado).
- **Templates:** `templates/core/council-readme.md` (README do topic) + `templates/core/council-heuristics-readme.md` (índice `_council.md` da rodada) + `templates/core/council-persona.md`.
- **Protocolos:** `_core/CORE_FOLDER_PROTOCOL.md` (topic dedicado datado), `_core/EMPIRICAL_PROTOCOL.md` (canonização), `_core/TIMESTAMP_PROTOCOL.md` (run-id fs-safe).
- **Canonização:** `skills/canonize/SKILL.md` — subseção específica de `core/council/`.
