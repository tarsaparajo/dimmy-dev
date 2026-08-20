---
name: completeness-audit-method
description: "Skill protocolar canonica (v1.56.0+) da metodologia do Completeness Audit — o auditor de completude que detecta o ESSENCIAL-MAS-AUSENTE (capabilities, engines, jornadas, telas, affordances, requisitos nao-funcionais que o produto exige e que o substrato nao descreve) sobre um substrato materializado (default core/product-vision/; parametrizavel para o briefing), ELICITA e destrincha os requisitos latentes que percebe, e adapta o registro por alvo. Consumida internamente por completeness-audit. NAO invocavel diretamente. Reusa a doutrina do Deepen (opacity classes, regua P0/P1/P2, card de decisao, deferral ao DAG, 4 invariantes do foresight-presentation) como BIBLIOTECA, com postura distinta: substrato-first, essencial-mas-ausente (mais amplo que o litmus 'quebra o que ja esta escrito' do Deepen), register-adaptado, materializando o proprio output."
non_user_invocable: true
protocol_skill_role: internal_canonical_reference
---

# Skill Protocolar — Completeness Audit Method

**Tipo:** Skill protocolar interna, nao invocavel diretamente.
**Consumidor primario:** `completeness-audit` (agente transversal de briefing).
**Biblioteca reusada (nao forkada):** `skills/deepen-opacity-classes/SKILL.md` (opacity classes 4 e 9, regua P0/P1/P2, card, deferral ao DAG), `skills/foresight-presentation/SKILL.md` (4 invariantes schema-first).
**Skills irmas (fronteira declarada):** `deepen` (profundidade do briefing), `foresight` (expansao), os tribunais (critica adversarial).

---

## 1. Filosofia canonica

O **Completeness Audit** olha um substrato materializado (tipicamente a visao de produto) e pergunta: **"o que este produto essencialmente exige e que ninguem descreveu?"**. Ele acha o **essencial-mas-AUSENTE** — a capability, o engine, a jornada, a tela, a affordance, o requisito nao-funcional que o produto **precisa** e que passou batido — e **elicita os requisitos latentes** que percebe, destrinchando o implicito em enunciados explicitos que o operador revisa e aceita ou rejeita.

O exemplo canonico: a visao descreve um login e uma secao de compliance que exige consentimento — mas nunca descreve **a tela de login com o checkbox de consentimento explicando X, Y, Z**. Essa affordance e essencial (a propria visao a exige) e esta ausente. O Completeness Audit a detecta, elicita o requisito ("a tela de login DEVE apresentar consentimento explicito cobrindo X, Y, Z, conforme §compliance"), e propoe o preenchimento no registro do alvo.

**Distincao canonica vs Deepen (inviolavel — a fronteira que evita duplicar).** O Deepen e o **Briefing Depth Auditor**: seu sujeito e sempre o **briefing**, escreve so nele (via `briefing-ingest`), e sua deteccao de omissao e **litmus-gated** a "implicado-e-exigido (quebra o que ja esta escrito)" — mandando o essencial-mas-apenas-ausente ao `/foresight`. O Completeness Audit diverge nos tres eixos que definem o Deepen:

| Eixo | **Deepen** | **Completeness Audit** |
|---|---|---|
| **Sujeito** | o **briefing** (substratos sao regua) | um **substrato materializado** (product-vision default; briefing como alvo) |
| **Deteccao** | so o implicado-e-exigido que **quebra o que ja esta escrito** | o **essencial-mas-ausente** (mais amplo) + elicitacao de requisitos |
| **Output** | prosa de briefing via `briefing-ingest` | **materializa o proprio relatorio** (rodada datada), no **registro do alvo** |

O Completeness Audit **nao** substitui o Deepen — sao complementares. E **nao** e um tribunal: nao critica adversarialmente a qualidade de decisoes; acha o que **falta** e propoe.

**Elicitacao na altitude da visao.** Os requisitos elicitados aqui sao **propostas nao-vinculantes** na altitude da visao/briefing (pre-modelagem). Nao substituem a **Lente 02 Requirements** (que MODELA requisitos formalmente na modelagem, com NFRs, rastreabilidade, priorizacao) — sao insumo para ela. Um requisito que so a Lente 02 pode decidir e **deferido** (Secao 6), nao proposto como fato.

---

## 2. Alvo + adaptacao de registro

- **Alvo default:** `core/product-vision/` (pre-canonizacao). Parametrizavel para o briefing (`{slug}-brain/briefing/`) ou outro substrato `core/`.
- **Registro adaptado por alvo (obrigatorio):** quando o alvo e `core/product-vision/`, as propostas sao escritas **no registro do product-vision** (narrativo, assertivo, presente do indicativo, decisao narrada como fato, vocabulario ubiquo — as leis de `product-vision-narrative`). Quando o alvo e o briefing, no **registro do briefing** (prosa tecnica densa, vocabulario canonico GDD — como `briefing-ingest`). O mesmo gap vira prosa diferente conforme o alvo.
- **Nao escreve no alvo automaticamente:** materializa o **relatorio** com as propostas; o operador decide aplicar (editando o alvo, ou via `/product-vision refresh` / `/ingest`).

---

## 2.5 — R0: Reconhecimento das unidades auditaveis (v1.135.0+)

Antes de auditar qualquer unidade, **enumerar todas**.

**O defeito que isto fecha.** O passo 2 do agente sempre foi *"ler o alvo INTEIRO e extrair as afirmacoes que implicam"* — **ja era uma varredura de unidades, feita toda rodada e nunca materializada**. E o unico inventario era `gaps_count`, *a posteriori*: ele conta o que se achou, nunca o que se deveria ter olhado.

> Sem denominador, **`gaps: []` e indistinguivel de uma varredura que nao rodou.** O schema afirma — com razao — que auditoria vazia e resultado legitimo; as duas coisas so convivem com um segundo numero.

**A unidade auditavel** e a **secao, capability, jornada ou tela** do alvo: o menor artefato que recebe classificacao, decisao e estado proprios.

**Litmus:** entra a unidade que **pode conter uma omissao essencial**. Nao entra a que e puramente declarativa (um sumario, um indice, um glossario que apenas nomeia). *Se nao ha nada que possa faltar ali, nao ha o que auditar.*

**Metodo de enumeracao (D1).** `deterministic` quando o alvo tem estrutura e as unidades saem dos headings — `enumeration_command` registra o comando **re-executavel**. `model_proposed` quando o alvo e prosa continua, e ai o **contra-cheque por outro eixo** e obrigatorio: headings numa passada, entidades nomeadas na outra. *Um alvo com sumario e o caso facil: a enumeracao e mecanica, e o denominador nao depende de julgamento.*

**Catalogo de `kind`: ja existe.** Sao as **6 classes de gap** da Secao 3. A novidade nao e a taxonomia — e o **momento**: antes, para planejar a cobertura; depois, para classificar o achado.

**`already_covered` e o valor que mais trabalha na classificacao.** A unidade ja auditada numa rodada anterior, ou ja coberta pelo `/deepen`, nao e um gap desta rodada — e sem o valor, *"esta rodada nao auditou"* e *"ja foi auditado"* saem iguais no relatorio.

**Human-gate do registro — e ele ja existia no lugar errado.** O passo 5 do fluxo apresenta *"{N} gaps"* e pede `[aprovar / ajustar escopo / cancelar]` **depois** de produzir. *Ajustar escopo depois da producao e ajustar o que ja foi pago.* O gate do registro acontece **antes**, e e por isso que ele compra alguma coisa — inclusive a economia concreta: **unidade dispensada no gate nao e relida**.

**Caminho rapido preservado.** `/completeness-audit <alvo>` continua auditando tudo numa passada — **e registrando a cobertura no `_recon.md`**, porque *uma auditoria feita fora do registro e uma auditoria que a cobertura nao enxerga*.

## 3. As classes de gap (a taxonomia da completude)

Reusa as duas classes de omissao do Deepen e as estende para o essencial-mas-ausente. Cada gap carrega **classe + prioridade + ancora**.

1. **`implied-and-required`** (reuso da opacity class 4 do Deepen) — algo **implicado-e-exigido** pelo que ja esta escrito; se ausente, o que esta na visao **quebra** (ex.: "login por email" implica reset de senha + verificacao). A omissao mais forte, sempre P0/P1.
2. **`missing-capability`** — uma **capability/engine essencial** que o produto exige e que a visao nunca declara (ex.: um produto de busca sem engine de indexacao descrita; um produto de pagamento sem reconciliacao).
3. **`missing-journey`** — uma **jornada/fluxo essencial** inteiramente ausente (ex.: onboarding, recuperacao de conta, offboarding, upgrade) que o produto precisa mas a visao nao narra.
4. **`missing-affordance`** — um **elemento de tela / affordance de UX essencial** dado o que a visao ja diz (o checkbox de consentimento, o empty state, o estado de erro visivel, a confirmacao de acao destrutiva).
5. **`silent-edge-path`** (reuso da opacity class 9 do Deepen) — um **caminho de excecao dentro de um fluxo ja declarado** que a visao nao trata (falha, vazio, concorrencia, abandono no meio).
6. **`unstated-nfr`** — um **requisito nao-funcional essencial** que o produto exige e a visao nao enuncia (latencia percebida, privacidade, acessibilidade, retencao de dados, disponibilidade) — proposto como requisito, deferindo a modelagem formal a Lente 02.

> **Litmus de escopo (a fronteira com o `/foresight`):** o Completeness Audit acha o **essencial** — o que o produto **precisa** para ser o que a visao diz que e. O `/foresight` acha o que **enriqueceria** (features novas, expansao). Se a resposta a "o produto ainda e o que a visao promete sem isto?" e **NAO** (e essencial) -> Completeness Audit. Se e **SIM, so seria melhor** -> foresight. Diferente do Deepen, o litmus aqui NAO exige "quebra o que ja esta escrito" — exige "e essencial para o produto prometido".

---

## 4. Elicitacao de requisitos (o destrinchar do implicito)

Para cada gap detectado (e para elementos implicitos que a visao menciona sem detalhar), o auditor **elicita os requisitos latentes** — torna o implicito explicito como **enunciados de requisito**:

- **Requisito funcional:** "O sistema DEVE {capacidade concreta}, conforme {ancora do alvo}."
- **Requisito de jornada:** "A jornada {nome} DEVE cobrir {entrada -> passos -> saida -> excecoes}."
- **Requisito de UX/affordance:** "A tela {nome} DEVE apresentar {affordance} explicando {conteudo}, porque {ancora — ex.: a §compliance exige}."
- **Requisito nao-funcional:** "O sistema DEVE {NFR mensuravel}, deferido a Lente 02 para modelagem formal."
- **Requisito de compliance:** "O produto DEVE {controle}, porque {clausula da visao}."

Cada requisito elicitado carrega: **ancora** (a afirmacao do alvo que o implica), **enunciado** (o requisito explicito), **prioridade** (P0/P1/P2), e **decisao aberta?** (se preencher exige uma decisao de dono de produto — ex.: "o consentimento cobre quais dados?" — vira card P0, Secao 5). O auditor **nao inventa** requisitos que a visao nao implica; ele **destrincha** o que ja esta latente.

---

## 5. Regua de prioridade + human-gate (reuso do Deepen)

- **P0** — essencial e/ou implica **decisao de produto** — **hard human-gate** (card de decisao; o auditor nao preenche default; espera a escolha). Ex.: o consent-checkbox exige decidir **o que** consentir.
- **P1** — essencial mas a leitura mais defensavel e clara — **default destacado** ("captura, nao pergunta"): o auditor propoe o preenchimento como provisorio; o operador confirma ou ajusta.
- **P2** — completude de polimento — registrado no relatorio, default aplicado, sem forcar atencao.

O **card de decisao** (P0) reusa o formato do Deepen (`skills/deepen-opacity-classes/SKILL.md` Secao 3): `Onde` (ancora) / `Gap` (o essencial-mas-ausente) / `Decisao aberta` / `Opcoes` / `Recomendacao` / `Custo de deixar ausente` / `Angulos`. O human-gate de **convocacao** (leve) confirma alvo + escopo antes de materializar; os cards P0 sao batchable.

---

## 6. Deferral ao DAG (nao invadir a modelagem)

Reusa a regra de deferral do Deepen (`skills/deepen-opacity-classes/SKILL.md` Secao 5): um gap candidato e cruzado contra `_core/DECISION_AXES_BY_LENS.md`. **Se casa com um eixo de DAG de alguma lente** = e um **eixo de MODELAGEM** — nao vira proposta preenchida; e registrado em `deferred_axes[]` (a lente da onda vai decidir). **Litmus:** se a lente daquela onda EXISTE para tomar a decisao, defira; se e um essencial-mas-ausente que a visao precisa declarar agora, capture. Um `unstated-nfr` tipicamente e proposto como enunciado + deferido a Lente 02 para modelagem formal (ambos: enuncia agora, modela depois).

---

## 7. Materializacao (rodadas datadas; para na materializacao)

Como o tribunal, o Completeness Audit materializa **rodadas datadas e imutaveis**:
- Cria `core/completeness-audit/` na primeira invocacao + o `README.md` do topic.
- A cada chamada, uma pasta nova `core/completeness-audit/completeness-audit-{run-id}/` (run-id fs-safe via `python3 hooks/get_timestamp.py --fs-safe` (v1.91.0+ — o helper EMITE a forma; ate a v1.90.0 seis capacidades derivavam a mesma cirurgia de string a partir de prosa, sem validador, e o erro e PERMANENTE porque rodada e imutavel)).
- Dentro: o **relatorio de completude** (`_completeness-report.md`, file_kind `completeness_report`) — gaps por classe + prioridade + os requisitos elicitados + as propostas no registro do alvo + `deferred_axes[]`. Se o relatorio cruzar 50kB, fragmenta por **P19** (indice + `parts/` na mesma pasta).
- **Para na materializacao:** `pointed_from_briefing: false`; **nao** escreve no alvo nem no briefing automaticamente; sugere ao operador aplicar (editar o alvo / `/product-vision refresh` / `/ingest`) ou `/canonize`. O operador decide.
- **Sem `AGENTS.md`/`CLAUDE.md` nas pastas** — o `_completeness-report.md` (ou o indice, se fragmentado) e o substrato; o `README.md` do topic lista as rodadas.

---

## 8. Verificacao + anti-padroes

**Verificacao mecanica (antes de fechar):**
- Todo gap tem **classe + prioridade + ancora** ao alvo (sem ancora = nao e gap).
- Todo requisito elicitado tem **enunciado explicito** (DEVE...) + ancora.
- Nenhuma proposta e **enriquecimento** (foresight) disfarcado de completude — passa o litmus "e essencial para o produto prometido?".
- O registro bate com o alvo (prosa de product-vision para product-vision; de briefing para o briefing).

**Anti-padroes:**
- **Foresight disfarcado** — propor features novas como "completude". Mitigacao: o litmus de escopo (Secao 3).
- **Invadir a modelagem** — preencher o que uma lente vai decidir. Mitigacao: deferral ao DAG (Secao 6).
- **Requisito inventado** — enunciar o que a visao nao implica. Mitigacao: todo requisito ancorado.
- **Registro errado** — escrever prosa de briefing quando o alvo e product-vision. Mitigacao: adaptacao de registro (Secao 2).
- **Duplicar o Deepen** — auditar profundidade do briefing. Mitigacao: a fronteira da Secao 1 (Deepen = profundidade; este = omissao essencial em substrato).
- **Escrever no alvo/briefing automaticamente** — Mitigacao: para na materializacao (Secao 7).

---

## 9. Referencias cruzadas canonicas

- **Agente consumidor:** `agents/briefing/completeness-audit.md`.
- **Skill publica:** `skills/completeness-audit/SKILL.md`.
- **Biblioteca reusada:** `skills/deepen-opacity-classes/SKILL.md` (opacity classes + card + P0/P1/P2 + deferral), `skills/foresight-presentation/SKILL.md`.
- **Registros de saida:** `skills/product-vision-narrative/SKILL.md` (registro product-vision), `agents/briefing/briefing-ingest.md` (registro briefing).
- **Fronteira de modelagem:** `agents/modeling/wave-0/lens-02-requirements.md` (a Lente 02 modela requisitos formalmente; aqui e elicitacao pre-modelagem).
- **Schema:** `schemas/core/completeness-audit-artifact-schema.md`.
- **Templates:** `templates/core/completeness-audit-readme.md`, `templates/core/completeness-audit-report.md`.
- **Protocolos:** `_core/CORE_FOLDER_PROTOCOL.md`, `_core/COHESIVE_FRAGMENTATION_PROTOCOL.md`, `_core/TIMESTAMP_PROTOCOL.md`, `_core/EMPIRICAL_PROTOCOL.md`.
- **Canonizacao:** `skills/canonize/SKILL.md`.
