---
name: tribunal-protocol
description: "Skill protocolar canonica (v1.56.0+) do MOTOR compartilhado dos tribunais criticos do Dimmy Dev. Consumida internamente pelos boards de tribunal (product-tribunal-board, architecture-tribunal-board, e futuros). NAO invocavel diretamente. Declara, target-agnostica e roster-plugavel, tudo que e comum a qualquer tribunal: o que e um tribunal (critica adversarial de um substrato JA materializado, distinto do Council); a gramatica da rodada datada imutavel; a disciplina critica (ancoragem + tres selos severidade/horizonte/trade-off + frameworks em negrito + acionavel + verificacao mecanica); o formato do card de achado; a forma do veredito de prontidao; o STRATEGIC-INTENT GATE de duas partes (convocacao + bifurcacoes estrategicas capturadas antes da critica); a ativacao cirurgica (Adversary sempre); timestamp/run-id; fragmentacao P19; para-na-materializacao; anti-padroes genericos. Um board declara so a sua identidade + topic + roster e consome este protocolo."
non_user_invocable: true
protocol_skill_role: internal_canonical_reference
---

# Skill Protocolar — Tribunal Protocol (o motor compartilhado)

**Tipo:** Skill protocolar interna, nao invocavel diretamente.
**Consumidores primarios (os boards):** `product-tribunal-board` (autarquia de produto & negocio), `architecture-tribunal-board` (autarquia tecnica). Futuros tribunais consomem o mesmo motor.
**Consumidores secundarios:** os agentes de tribunal (`product-tribunal`, `architecture-tribunal`), `briefing-foresight`, `wave-reviewer`/`spec-reviewer` (quando um veredito e canonizado).

> **O que este protocolo e.** Um tribunal e um arnes de **critica**. Este arquivo declara o MOTOR — tudo que e comum a qualquer tribunal, **independente do roster e do alvo**. Cada **board** (`{tribunal}-board`) declara so tres coisas: sua **identidade/filosofia** (que autarquia e), seu **topic** (`core/{tribunal}/`), e seu **roster** (as autoridades + suas skills de disciplina). O board consome este protocolo para a disciplina critica, a gramatica da rodada, o strategic-intent gate, o veredito e a verificacao. `{tribunal}` e o placeholder do topic (ex.: `product-tribunal`, `architecture-tribunal`).

---

## 1. O que e um tribunal (filosofia comum)

Um **tribunal** submete um substrato upstream **ja materializado** ao escrutinio de um **conselho canonico FIXO de autoridades senioras** — a **autarquia** de uma disciplina. Cada autoridade e uma **lente critica** com identidade profissional real, heuristica propria, vocabulario canonico e frameworks de mercado, ancorada na **sua propria skill de disciplina**. O alvo **atravessa cada lente ativada** e recebe, de cada autoridade, uma **analise critica completa**; um **veredito** integrador destila as criticas e emite um **veredito de prontidao** (`advance`/`iterate`).

Os tribunais existem porque a familia transversal do plugin e **construtiva** — `product-vision`, `architecture-vision`, `harness`, `system-planes`, `brand` **produzem** substrato, cada um narrando como fato as decisoes deixadas em aberto. Ninguem, na pipeline, **contesta rigorosamente** o que foi produzido antes que ele congele nos gates. O tribunal e essa passada adversarial: a autarquia olhando o substrato com a pergunta "onde isto falha, o que custa, o que voce nao viu".

**Autarquia — o termo canonico.** Um board nao e comite de opiniao; e a **autarquia** (autoridade autonoma e senior) de uma disciplina. Toda autoridade fala do alto da sua area, com o vocabulario e os frameworks que um praticante senior daquela area esperaria ver aplicados. Sem vocabulario canonico + frameworks, nao ha autoridade — ha palpite (anti-padrao `autoridade generica`).

**Distincao canonica vs Council (inviolavel).** Um tribunal **nao** e o Council:

| Eixo | **Council** (`/council`) | **Tribunal** (`/{tribunal}`) |
|---|---|---|
| **Input** | uma **solicitacao aberta** (crie/decida/julgue X) | um **substrato JA materializado** |
| **Roster** | personas **projetadas** sob medida | board **fixo canonico** com skills de disciplina dedicadas |
| **Output** | uma **entrega produzida** | **substratos criticos** + **veredito de prontidao** |
| **Postura** | construtiva + adversarial equilibradas | **puramente adversarial por mandato** |
| **Materializacao** | pasta livre `core/{request-slug}/` | **rodadas datadas imutaveis** sob topic fixo `core/{tribunal}/` |

Um tribunal PODE consumir o vocabulario de posturas transversais irmas (harness, security) quando a critica toca esses temas, sem duplica-las — o que ele produz e critica de um artefato, nunca uma postura nova.

**Insight canonico (por que o board e fixo, nao projetado).** O Council projeta personas porque a solicitacao e imprevisivel. O alvo de um tribunal e sempre da mesma natureza — um substrato de uma disciplina conhecida — e o conjunto de angulos que um escrutinio senior exige e **estavel e conhecido**. Fixar o board garante **cobertura comparavel entre rodadas** e permite que cada autoridade amadureca numa **skill de disciplina propria e reutilizavel**. O que varia por alvo nao e quem senta no board — e **quais autoridades sao convocadas** (Secao 8) e a **municao de dominio** que cada uma carrega.

---

## 2. Anatomia de uma rodada materializada (gramatica canonica)

> Rodadas **datadas e imutaveis**. Cada invocacao cria uma pasta de rodada nova; rodadas anteriores **nunca** sao sobrescritas — sao historico. Divergencia intencional das capacidades transversais irmas (que fazem refresh in-place): a comparabilidade no tempo e o valor. Um argumento `refresh` e **redirecionado** para "nova rodada datada".

```
core/{tribunal}/                                          # topic canonico FIXO (ex.: product_tribunal, architecture_tribunal)
├── README.md                                             # orientacao do topic + historico de rodadas — file_kind: tribunal_readme
└── {tribunal}-{run-id}/                                  # UMA por invocacao; run-id = timestamp fs-safe (Secao 6)
    ├── _roster.md                                         # a convocacao aprovada — file_kind: tribunal_roster
    ├── _strategic-intent.md                               # a linha estrategica capturada no gate — file_kind: tribunal_strategic_intent
    ├── authority-01-{id}.md                               # uma critica COMPLETA por autoridade — file_kind: tribunal_authority_analysis
    ├── authority-02-{id}.md
    ├── ...                                                # (uma por autoridade ativada, na ordem do roster)
    └── _verdict.md                                        # a sintese + veredito de prontidao — file_kind: tribunal_verdict
```

Regras estruturais invariantes:

- **`_roster.md` e o indice da rodada** — **nao ha `AGENTS.md` dentro das pastas do tribunal**. Evita `substrate_filename_violation` e injecao de header espuria (o hook nao pula `AGENTS.md` sob um tema). O `README.md` do topic carrega header especializado e lista as rodadas.
- **`_strategic-intent.md` e opcional-por-conteudo:** so materializa quando o gate detectou bifurcacoes estrategicas (Secao 7); quando o alvo nao abre nenhum fork, e omitido (o `_roster.md` registra "sem bifurcacoes").
- **Uma autoridade, um arquivo** — `authority-NN-{authority-id}.md`, `NN` na ordem canonica do roster do board.
- **O veredito e por ultimo** — `_verdict.md` le todas as criticas e destila; nunca antecede as autoridades.
- **Fragmentacao P19** — se um `authority-NN-*.md` cruzar 50kB, fragmenta pela gramatica canonica (Secao 9).

---

## 3. A disciplina critica (as leis inviolaveis de qualquer critica de tribunal)

> O coracao do valor. Uma critica que nao obedece estas leis e ruido — o operador nao consegue agir sobre ela.

1. **Ancoragem obrigatoria.** Todo achado cita a **afirmacao, secao ou numero literal do alvo** que contesta. Proibido o generico ("poderia ser mais claro", "faltam metricas"). Exigido o especifico. Achado sem ancora = nao e achado.
2. **Os tres selos.** Todo achado carrega **severidade** (`critical`/`high`/`medium`/`low`), **horizonte** (`short`/`medium`/`long` — o prazo em que o perigo se materializa) e **trade-off** (o que se ganha na direcao atual vs o que se paga — e o inverso na alternativa). Sem os tres selos, o achado nao entra no ledger.
3. **Frameworks canonicos em negrito.** Toda critica ancora num framework de mercado da disciplina da autoridade, nomeado **em negrito** na prosa. Sem framework canonico, virou palpite.
4. **Acionavel.** Todo achado nomeia uma **revisao concreta** ou uma **decisao a reabrir**. Critica que so aponta o problema, sem dizer o que revisitar, e meio-trabalho.
5. **Adversarial por construcao.** O trabalho da autoridade e a critica. Um "o que esta forte" curto (1-2 linhas, para calibrar) e permitido no inicio; o corpo e o ataque. Critica majoritariamente elogiosa e autoridade que nao trabalhou.
6. **Rigor antes de retorica.** Numeros concretos e taxas base antes de adjetivos. "Arriscado" nao e critica. Quando a autoridade inventa um numero para ilustrar (porque o alvo nao deu), marca como estimativa e mantem coerencia.
7. **Critica ao longo da linha estrategica capturada.** Toda autoridade le o `_strategic-intent.md` (Secao 7) ANTES de criticar e critica **condicionada a linha escolhida** — uma objecao de Risk sob uma linha `speed-first` e explicitamente condicional, nao um veto geral. Suposicoes declaradas (forks nao decididos) sao tratadas como premissa, nunca como fato.

**Verificacao mecanica (antes da editorial).** Antes de fechar a rodada, varreduras que devem **zerar**:
- Hedges vagos sem ancora (`recomendo`, `sugiro`, `talvez`, `poderia`, `seria interessante`, `depende` soltos).
- Meta-discurso (`nesta analise`, `como autoridade`, `vale ressaltar`, `e importante notar`).
- Achado sem os tres selos; achado sem ancora ao alvo.
- Elogio sem critica: uma `authority-NN-*.md` sem nenhum achado de severidade >= `medium`.
- Autoridade que nao referencia a linha estrategica quando ha `_strategic-intent.md`.

Cuidado com falso-positivo: `depende` em "independente" nao e hedge; um achado que **cita** o alvo com "recomendo" (porque o alvo recomenda algo) nao viola a lei 1.

---

## 4. O formato do card de achado (dentro de cada `authority-NN-*.md`)

Cada autoridade abre com um cartao denso de identidade (lente / heuristica / frameworks / vocabulario), depois **a linha estrategica sob a qual critica** (1 linha, do `_strategic-intent.md`), depois **um "o que esta forte" de 1-2 linhas**, e entao o corpo: **achados** no formato canonico:

```markdown
### Achado {NN} — {titulo curto e afiado}

**Ancora:** {a afirmacao / secao / numero literal do alvo que este achado contesta}.

**Critica:** {o que esta errado, fragil ou arriscado — ancorado num framework canonico em **negrito**, com numeros/taxa base concretos}.

**Severidade:** `high`  |  **Horizonte:** `medium`  |  **Trade-off:** {o que se ganha na direcao atual vs o que se paga — e o inverso na alternativa}.

**Revisao recomendada:** {a mudanca concreta OU a decisao a reabrir — acionavel}.
```

Ao fim, a autoridade fecha com o **criterio de saida** cumprido (o veredito daquela lente em 1-3 linhas).

---

## 5. O veredito (`_verdict.md`) — a voz integradora

> O veredito **nao** e uma autoridade — e a sintese que le todas as criticas e destila o que nenhuma sozinha tem. Forma canonica densa:

```markdown
## Convergencias
- {onde autoridades diferentes apontam o mesmo perigo por caminhos distintos}.

## Tensoes entre autoridades
- {onde as criticas se contradizem — a tensao mais produtiva primeiro}.

## O risco unico mais afiado
- {se o operador so puder enderecar UMA coisa antes de avancar, e esta — com a autoridade que a levantou}.

## Maior ponto cego coletivo
- {o que NENHUMA autoridade cobriu mas o alvo precisa}.

## Suposicoes declaradas
- {cada fork que o operador deixou aberto no gate: a opcao mais defensavel adotada + por que — a critica a tratou como premissa}.

## Ledger de achados (severidade x horizonte)
| Achado | Autoridade | Severidade | Horizonte | Revisao |
|--------|-----------|-----------|-----------|---------|

## Veredito de prontidao
**{advance | iterate}** — {justificativa em 2-4 linhas}. As tres revisoes de maior alavancagem: {1}, {2}, {3}.
```

`advance` = o substrato esta solido o bastante para seguir (canonizar/gates/destilacao); `iterate` = ha achados `critical`/`high` (ou suposicoes declaradas decisivas em aberto) que pedem outra passada antes de congelar. E insumo do loop do operador — **nao** e um comando; o operador decide.

---

## 6. Timestamp e run-id (contrato)

Conforme `_core/TIMESTAMP_PROTOCOL.md`: `python3 {plugin_root}/hooks/get_timestamp.py` **uma vez** no inicio da rodada; cachear o valor.

- O helper emite ISO-8601 UTC com offset, ex.: `2026-07-17T14:32:09+00:00`.
- O **run-id fs-safe** deriva por duas transformacoes: (1) trocar `+00:00` por `Z`; (2) trocar cada `:` por `-` -> `2026-07-17T14-32-09Z`. Nomeia a pasta da rodada e o campo `tribunal_run_id`.
- O ISO cru (inalterado) preenche `created_at`/`last_updated_at`.
- Falha do helper -> fallback `date -u +"%Y-%m-%dT%H-%M-%SZ"` **so com autorizacao**; nunca inventar.

---

## 7. O Strategic-Intent Gate (o gate de duas partes — antes das autoridades)

> **Por que existe.** Para formular uma critica, uma autoridade segue uma **linha estrategica de pensamento** — e ha varias validas. Como o produto e do operador, antes de as autoridades tracarem sozinhas as decisoes estrategicas sobre as quais criticam, o tribunal **captura a intencao do operador** via human-gate. As bifurcacoes sao exatamente as **tensoes inter-autoridade** (ex.: Growth quer velocidade, Risk quer contencao) trazidas para a FRENTE, em vez de descobertas dentro do veredito. Assim como as lentes de modelagem leem o `_dag.md` e modelam **dentro** das opcoes escolhidas, as autoridades leem a linha capturada e criticam **ao longo dela**.

### 7.1 Deteccao dos forks

Ao projetar a convocacao (depois de ler o alvo, minerar as afirmacoes ancoraveis, e ativar o board), o agente detecta os **forks estrategicos** — as decisoes de dono de produto de que o *caminho critico* da critica depende. Heuristica de deteccao: um fork e um ponto onde **duas autoridades ativadas criticariam em direcoes opostas** conforme a escolha. Cada fork e graduado por uma das **4 classes de deteccao** (herdadas do abstraction-foresight):

- **explicita:** o alvo ja compromete uma linha (sem fork; so registra).
- **quase-explicita:** o alvo tende a uma linha mas nao compromete.
- **implicita:** o arquetipo do produto forca uma escolha estrategica que o alvo nunca nomeia (ex.: wedge-to-platform vs ferramenta focada).
- **estrategica-recomendada:** um fork que as autoridades julgam decisivo mesmo com o alvo em silencio (ecoa "a ausencia tambem convoca").

Forks tipicos: velocidade-de-mercado vs defensabilidade; wedge-to-platform vs ferramenta focada; apetite de risco; monetizacao-agora vs adocao-primeiro; para tribunais tecnicos: simplicidade vs otionality de arquitetura, custo vs resiliencia, autonomia agentica vs controle.

### 7.2 O gate (uma pausa so, duas partes)

Depois de detectar os forks, apresentar **um blockquote de duas partes** (a Parte 1 e a convocacao que ja existia; a Parte 2 e nova):

> **{Tribunal} — convocacao a confirmar (antes de gravar):**
>
> **Alvo:** `{path}` (v{version}) — {N} afirmacoes ancoraveis detectadas.
> **Autarquia convocada ({N}/{total}):** [NN — autoridade — municao de dominio].
> **Dispensadas:** [autoridade — por que] (o Adversary nunca e dispensado).
> **Rodada:** `core/{tribunal}/{tribunal}-{run-id}/` (datada, imutavel).
>
> **Bifurcacoes estrategicas detectadas ({M})** — a linha que a critica vai seguir. O produto e seu; escolha a intencao:
>
> **Fork F1 — {titulo} [{explicita|quase-explicita|implicita|estrategica-recomendada}]**
> **Ancora:** {afirmacao/secao do alvo que abre a bifurcacao}.
> **Opcoes:** (a) {linha A} — {consequencia}. (b) {linha B} — {consequencia}. (c) {...}.
> **Recomendacao:** (b) — {racional ancorado em sinal do briefing/alvo}.
> **Risco:** `{low|medium|high}`  |  **Trade-off:** {o que se ganha na direcao escolhida vs o que se paga}.
> **Autoridades sensiveis:** [NN, MM] — criticam em direcoes opostas conforme esta escolha.
> **Custo de criticar pela linha errada:** {o que a critica propaga errado se ficar aberto}.
>
> *(... F2, F3 ...)*
>
> **Confirma? [aprovar convocacao + linha estrategica / ajustar roster ou forks / cancelar]**
>
> O que voce nao decidir, a autarquia adota pela **opcao mais defensavel** e registra como **suposicao declarada** no `_strategic-intent.md` — a critica a trata como premissa, nao como fato.

Se **nenhum** fork for detectado (o alvo compromete todas as linhas relevantes, ou e estreito), a Parte 2 e omitida e o gate degrada para a convocacao leve; o `_roster.md` registra "sem bifurcacoes estrategicas".

### 7.3 Handoff estruturado

A linha capturada vira `_strategic-intent.md` (file_kind `tribunal_strategic_intent`), com o registro por-fork (reusando a proveniencia do DAG):

```yaml
strategic_forks:
  - id: "F1"
    title: "speed-to-market vs defensibility"
    detection: "quasi-explicit"           # classe de deteccao
    anchor: "core/product-vision/...#go-to-market"
    options: ["speed-first", "moat-first"]
    recommended: "moat-first"
    chosen: "speed-first"
    decided_by: operator                   # operator | most_defensible_default
    risk: "high"
    sensitive_authorities: ["gtm-growth", "risk-governance"]
declared_assumptions:                      # forks deixados abertos
  - fork_id: "F3"
    assumed: "focused-tool"                # opcao mais defensavel
    rationale: "sinal do briefing: escopo unico, sem multi-segmento"
    flagged: true
```

`decided_by: most_defensible_default` e o analogo do `axes_default_assumed` do DAG — uma suposicao declarada, nunca um pulo silencioso. Cada autoridade sensivel le a sua linha e critica condicionada a ela; o Adversary pode **atacar a propria linha escolhida** no pre-mortem ("falhou porque otimizou speed-first e um fast-follower com moat comeu o mercado"). O veredito lista todas as suposicoes declaradas em `## Suposicoes declaradas`.

---

## 8. Ativacao cirurgica do board

Cirurgia, nao exaustao — com um piso:

1. **O Adversary e sempre ativado** — o piso adversarial e inviolavel (anti-camara-de-eco).
2. **A autoridade "primaria" do board e quase sempre ativada** (o board declara qual).
3. **As demais sao ativadas quando o alvo toca o territorio** — e a **ausencia tambem convoca** (um alvo que silencia sobre um territorio critico convoca a autoridade dele, porque o silencio e a critica de maior valor).
4. **Municao por-alvo obrigatoria** — cada autoridade convocada carrega o vocabulario canonico do dominio do alvo.
5. **O `_roster.md` declara a ativacao** — ativadas, dispensadas + por que (dispensa e decisao auditavel).

---

## 9. Fragmentacao P19 (verbatim — nao reinventar)

Um `authority-NN-*.md` que cruzar **50kB** e fragmentado pela gramatica canonica de `_core/COHESIVE_FRAGMENTATION_PROTOCOL.md` (P19), eixo `parts`: indice `{substrato}.md` + `{substrato}/parts/{discriminador}.md`, cada parte com a frontmatter contratual (`parent`, `split_axis: parts`, `discriminator`, `must_read_together_with[]`, `reading_contract: fragment_of_cohesive_set`) + o banner fixo. `/brain-map rebuild` materializa `derived_from` + `sibling_of`. Sem script de split — a autoridade fragmenta em prosa.

---

## 10. Para na materializacao (nao canoniza)

Todo tribunal **para na materializacao**. Todos os arquivos nascem com `pointed_from_briefing: false`. A capacidade **sugere** (nunca roda) `/canonize core/{tribunal}/{rodada}/...` para os substratos que o operador escolher. Editar `pointed_from_briefing: true` a mao sem `/canonize` e o finding critico `unauthorized_canonization`.

---

## 11. A mini-pipeline canonica (que o agente de qualquer tribunal executa)

```
0. Timestamp canonico (get_timestamp.py) — UMA vez; deriva o run-id (Secao 6)
1. Parse de args + carregar o board (que carrega este protocolo) + resolver o ALVO (default do board; ou path explicito)
2. Ler o alvo INTEIRO (graph-first P16) + briefing + core/ relevante — minerar afirmacoes ancoraveis + municao de dominio
3. Projetar a convocacao (ativacao cirurgica, Secao 8) + DETECTAR os forks estrategicos (Secao 7.1)
4. STRATEGIC-INTENT GATE de duas partes (bloqueante, Secao 7.2): convocacao + forks -> [aprovar / ajustar / cancelar]
5. Criar core/{tribunal}/ (+ README do topic se ausente) + a pasta da rodada
6. Gravar _roster.md + _strategic-intent.md (a linha capturada; forks abertos -> declared_assumptions)
7. Passar o alvo pela LENTE de cada autoridade ativada, carregando a skill de disciplina de cada uma e a linha estrategica -> authority-NN-{id}.md (disciplina critica da Secao 3; P19 se >50kB)
8. Destilar o veredito -> _verdict.md (Secao 5), com suposicoes declaradas + ledger + veredito de prontidao
9. Verificacao mecanica (Secao 3) — as varreduras devem zerar
10. /brain-map rebuild (edges derived_from + sibling_of) + atualizar last_activity_at
11. Relatorio ao operador + sugerir (NAO rodar) /canonize dos substratos escolhidos
```

Ordem canonica: **convocacao + captura da linha antes das autoridades**; **veredito depois** (le todas); **para na materializacao** (passo 11 e o fim).

---

## 12. Foresight prompts (genericos — para uma critica mais afiada)

O agente aplica ao passar o alvo por cada autoridade:
1. **Qual afirmacao do alvo, se falsa, derruba a tese inteira?** -> achado de maior severidade.
2. **Onde o alvo apresenta como fato uma decisao que e, na verdade, uma aposta nao-testada?** -> achado de suposicao (ou fork, se for de dono).
3. **Que numero o alvo assume sem ancorar em taxa base?** -> achado quantitativo com reference-class.
4. **Qual perigo so aparece se der certo (escala/regulacao/concentracao)?** -> achado de horizonte `long`.
5. **Que framework canonico desta disciplina o operador esperaria ver aplicado e nao esta?** -> ancora do achado.

---

## 13. Anti-padroes genericos do tribunal

- **Autoridade generica** — critica que qualquer alvo receberia, sem vocabulario/frameworks da disciplina. Mitigacao: municao por-alvo + frameworks em negrito.
- **Achado sem ancora / sem os tres selos.** Mitigacao: leis 1-2 + varredura mecanica.
- **Camara de eco** — board sem Adversary, ou autoridades elogiosas. Mitigacao: Adversary sempre + varredura "elogio sem critica".
- **Veredito-resumo** — sem risco mais afiado, sem ponto cego coletivo, sem veredito de prontidao. Mitigacao: Secao 5.
- **Critica sem linha estrategica** — autoridades criticam por linhas privadas divergentes. Mitigacao: o strategic-intent gate (Secao 7); finding `tribunal_strategic_line_missing` quando ha forks detectados sem linha capturada.
- **Sobrescrita de rodada / canonizacao automatica / `AGENTS.md` na pasta.** Mitigacao: rodadas datadas (Secao 2), para-na-materializacao (Secao 10), `_roster.md` e o indice (Secao 2).

---

## 14. Contrato de um board (o que um `{tribunal}-board` declara)

Um board consome este protocolo e declara **so**:
1. **Identidade/filosofia:** qual autarquia e (produto&negocio, tecnica, ...), a sua especializacao da filosofia da Secao 1.
2. **Topic + naming:** `core/{tribunal}/`, `canonical_topic: {tribunal_snake}`, o padrao `authority-NN-{id}`.
3. **Roster fixo:** as autoridades (nome / skill de disciplina / lente / heuristica / frameworks-ancora / foco de ataque / criterio de saida), a ordem canonica, e qual e a "primaria" (quase-sempre ativada) alem do Adversary.
4. **Alvo default + resolucao:** qual substrato o board critica por padrao e a ordem de fallback.
5. **Consumo:** "para a disciplina critica, a gramatica da rodada, o strategic-intent gate, o veredito e a verificacao, consultar `tribunal-protocol`."

O board **nao** re-declara a disciplina critica, o gate, o veredito, a P19 ou o run-id — isso vive aqui.

---

## 15. Invariantes deste protocolo (versionamento)

- **Termos canonicos preservados** (compartilhados por todos os tribunais): `autarquia`, `authority`, `tribunal_run_id`, `_roster.md`, `_strategic-intent.md`, `_verdict.md`, os `file_kind` (`tribunal_readme`, `tribunal_roster`, `tribunal_strategic_intent`, `tribunal_authority_analysis`, `tribunal_verdict`), os tres selos (`severity`/`horizon`/`trade-off`), `readiness_verdict` (`advance`/`iterate`), e os campos do gate (`strategic_forks`, `strategic_line_chosen`/`chosen`, `declared_assumptions`, `decided_by`). Renomear exige bump major + migracao.
- **Rodadas datadas e imutaveis;** nunca refresh in-place.
- **O Adversary e piso;** sempre ativado.
- **O strategic-intent gate precede as autoridades;** a critica corre ao longo da linha capturada.
- **Para na materializacao;** nunca canoniza automaticamente.

---

## 16. Referencias cruzadas canonicas

- **Boards consumidores:** `skills/product-tribunal-board/SKILL.md`, `skills/architecture-tribunal-board/SKILL.md`.
- **Agentes de tribunal:** `agents/briefing/product-tribunal.md`, `agents/briefing/architecture-tribunal.md`.
- **Gates fonte do gate estrategico:** `agents/modeling/decision-axes-gate.md` (formato do fork), `agents/modeling/abstraction-foresight.md` (4 classes de deteccao), `skills/product-vision/SKILL.md` (fallback opcao-mais-defensavel).
- **Schemas:** `schemas/core/product-tribunal-artifact-schema.md`, `schemas/core/architecture-tribunal-artifact-schema.md` (ambos especializam `core-artifact-schema.md` e declaram os campos do gate).
- **Protocolos:** `_core/CORE_FOLDER_PROTOCOL.md`, `_core/COHESIVE_FRAGMENTATION_PROTOCOL.md`, `_core/TIMESTAMP_PROTOCOL.md`, `_core/EMPIRICAL_PROTOCOL.md`, `_core/SUBSTRATE_FILENAME_PROTOCOL.md`.
- **Canonizacao:** `skills/canonize/SKILL.md`.
