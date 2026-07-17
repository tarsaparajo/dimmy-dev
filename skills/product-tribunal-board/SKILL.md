---
name: product-tribunal-board
description: "Skill protocolar canonica (v1.55.0+) do Product Tribunal — declara o conselho canonico FIXO de 7 autoridades senioras de produto & negocio (a autarquia) que criticam um substrato upstream JA materializado (default core/product-vision/). Consumida internamente por product-tribunal. NAO invocavel diretamente pelo operador. Preserva a taxonomia canonica: filosofia do tribunal (critica de um artefato, nao deliberacao de uma solicitacao); o roster fixo das 7 autoridades e suas skills de disciplina; a disciplina critica (ancoragem obrigatoria + tres selos + frameworks canonicos + acionavel + adversarial + verificacao); o formato do card de achado; a forma do veredito de prontidao; a gramatica da rodada datada imutavel; a mini-pipeline; o ledger severidade x horizonte; anti-padroes."
non_user_invocable: true
protocol_skill_role: internal_canonical_reference
---

# Skill Protocolar — Product Tribunal Board

**Tipo:** Skill protocolar interna, nao invocavel diretamente.
**Consumidor primario:** `product-tribunal` (agente transversal de briefing).
**Consumidores secundarios:** `briefing-foresight` (quando o operador pede uma critica adversarial que extrapola o foresight linear), `wave-reviewer`/`spec-reviewer` (quando um veredito canonizado do Tribunal vira ancora empirica).
**Skills de disciplina (uma por autoridade):** `product-strategy-authority`, `business-model-authority`, `market-positioning-authority`, `gtm-growth-authority`, `jtbd-customer-authority`, `risk-governance-authority`, `adversary-premortem-authority`.

---

## 1. Filosofia canonica

Um **Product Tribunal** e um arnes **critico** que submete um substrato upstream **ja materializado** — tipicamente a visao de produto (`core/product-vision/`), tambem o briefing ou outro substrato `core/` — ao escrutinio de um **conselho canonico FIXO de autoridades senioras de produto & negocio**. Cada autoridade e uma **lente critica** com identidade profissional real, heuristica propria, vocabulario canonico e frameworks de mercado, ancorada na **sua propria skill de disciplina**. O alvo **atravessa cada lente** e recebe, de cada autoridade, uma **analise critica completa**; um **veredito** integrador destila as criticas e decide se a visao esta pronta para avancar ou pede outra iteracao.

O Tribunal existe porque a familia transversal do plugin e **construtiva** — o `product-vision`, o `architecture-vision`, o `harness`, o `brand` **produzem** substrato, cada um narrando como fato as decisoes que o briefing deixou em aberto. Ninguem, na pipeline, **contesta rigorosamente** o que foi produzido antes que ele congele nos gates. O Tribunal e essa passada adversarial: a autarquia dos profissionais de produto & negocio olhando a visao com a pergunta "onde isto falha, o que custa, o que voce nao viu".

**Autarquia — o termo canonico.** O board nao e um comite de opiniao; e a **autarquia** (a autoridade autonoma e senior) de produto & negocio. Toda autoridade fala do alto da sua disciplina, com o vocabulario e os frameworks que um praticante senior daquela area esperaria ver aplicados. Sem vocabulario canonico + frameworks, nao ha autoridade — ha palpite (anti-padrao `autoridade generica`, Secao 14).

**Distincao canonica vs Council (inviolavel).** O Tribunal **nao** e o Council. Sao capacidades ortogonais:

| Eixo | **Council** (`/council`, `/council-idea`) | **Product Tribunal** (`/product-tribunal`) |
|---|---|---|
| **Input** | uma **solicitacao aberta** (crie/decida/julgue X) | um **substrato JA materializado** (a visao de produto) |
| **Roster** | personas **projetadas** sob medida (ou 5 fixas turbinadas) | board **fixo canonico** de 7 autoridades com skill de disciplina dedicada |
| **Output** | uma **entrega produzida** (copy, naming, decisao) | **substratos criticos** (uma critica por autoridade) + **veredito de prontidao** |
| **Postura** | construtiva + adversarial equilibradas | **puramente adversarial por mandato** — toda autoridade e critica |
| **Materializacao** | pasta livre `core/{request-slug}/` estavel | **rodadas datadas imutaveis** sob topic fixo `core/product-tribunal/` |

O Tribunal PODE consumir o vocabulario das posturas transversais irmas (harness, security) quando a critica toca esses temas, sem duplica-las — mas o que ele produz e critica de um artefato, nunca uma postura nova.

**Insight canonico (por que o board e fixo, nao projetado).** O Council projeta personas porque a solicitacao e imprevisivel. O alvo do Tribunal, ao contrario, e sempre da mesma natureza — uma visao de produto — e o conjunto de angulos que um escrutinio senior de produto & negocio exige e **estavel e conhecido**: estrategia, modelo de negocio, mercado, go-to-market, cliente, risco, e o adversario. Fixar o board garante **cobertura comparavel entre rodadas** (a mesma autarquia julgando a visao em T0 e em T1) e permite que cada autoridade amadureca numa **skill de disciplina propria e reutilizavel**. O que varia por alvo nao e quem senta no board — e **quais autoridades sao convocadas** (ativacao cirurgica, Secao 7) e a **municao de dominio** que cada uma carrega (o vocabulario especifico do produto sob analise).

---

## 2. Anatomia de uma rodada materializada (canonica)

> O Tribunal materializa **rodadas datadas e imutaveis**. Cada invocacao cria uma pasta de rodada nova; rodadas anteriores **nunca** sao sobrescritas — sao historico. Isso e uma **divergencia intencional** das oito capacidades transversais irmas (que fazem refresh in-place de uma pasta estavel): a comparabilidade no tempo — a mesma autarquia julgando a visao em momentos diferentes — e o valor. Um argumento `refresh` e **redirecionado** para "nova rodada datada", nunca para sobrescrita.

```
core/product-tribunal/                                       # topic canonico FIXO (product_tribunal)
├── README.md                                                # orientacao do topic + historico de rodadas — file_kind: tribunal_readme
└── product-tribunal-{run-id}/                               # UMA por invocacao; run-id = timestamp fs-safe (Secao 9)
    ├── _roster.md                                            # a convocacao: alvo(+versao), autoridades ativadas + porque — file_kind: tribunal_roster
    ├── authority-01-product-strategy.md                     # uma critica COMPLETA por autoridade — file_kind: tribunal_authority_analysis
    ├── authority-02-business-model.md
    ├── ...                                                   # (uma por autoridade ativada, na ordem do roster)
    ├── authority-07-adversary-premortem.md
    └── _verdict.md                                           # a sintese + veredito de prontidao — file_kind: tribunal_verdict
```

Regras estruturais invariantes:

- **`_roster.md` e o indice da rodada** — nao ha `AGENTS.md` dentro das pastas do Tribunal. Isso evita o guard `substrate_filename_violation` e a injecao de header espuria (o hook nao pula `AGENTS.md` sob um tema). O `README.md` do topic (raiz de `core/product-tribunal/`) carrega header especializado e lista as rodadas.
- **Uma autoridade, um arquivo** — `authority-NN-{authority-id}.md`, `NN` na ordem canonica do roster (Secao 3).
- **O veredito e por ultimo** — `_verdict.md` le todas as criticas e destila; nunca antecede as autoridades.
- **Fragmentacao P19** — se um `authority-NN-*.md` cruzar 50kB, fragmenta pela gramatica canonica (Secao 10). O veredito raramente cruza; as criticas de autoridade densas podem.

---

## 3. A autarquia — o board canonico FIXO de 7 autoridades

> Roster fixo, ordem canonica. Cada autoridade declara: **skill de disciplina** (onde ela busca heuristica + vocabulario + frameworks), **lente** (o angulo), **heuristica** (como pensa), **frameworks-ancora** (2-4 modelos canonicos que aplica), **foco de ataque** (o que tenta expor), **criterio de saida** (o que a critica precisa entregar). A profundidade taxonomica de cada uma vive na sua skill de disciplina — esta secao e o cartao de convocacao.

### 3.1 Authority 01 — Product Strategy  `[estrategia de produto]`

- **Skill de disciplina:** `product-strategy-authority` (nivel CPO/VP de Produto).
- **Lente:** a coerencia estrategica da visao — product/market fit, tese de valor, priorizacao, os riscos de produto.
- **Heuristica:** pergunta "qual e o problema de valor real, para quem, e por que agora?"; separa a tese honesta da fantasia de vantagem; caca priorizacao por vaidade e o *product death cycle* (construir o que o cliente pede sem entender o job).
- **Frameworks-ancora:** os **quatro riscos de produto de Cagan** (value / usability / feasibility / viability), **product strategy stack** (Perri), **opportunity solution tree** (Torres), **RICE/ICE**.
- **Foco de ataque:** a tese de valor fraca, o escopo inflado, a ausencia de um "por que agora", a priorizacao sem criterio.
- **Criterio de saida:** o veredito sobre a solidez da tese estrategica + os 2-3 riscos de produto mais graves da visao, nomeados e ancorados.

### 3.2 Authority 02 — Business Model & Unit Economics  `[modelo de negocio]`

- **Skill de disciplina:** `business-model-authority` (analista de negocio senior / finance de produto).
- **Lente:** a viabilidade economica — como o produto captura valor, a que custo, com que margem.
- **Heuristica:** reconstroi o motor economico do produto pelo **Business Model Canvas**; caca a *unit economics* que nao fecha, o CAC que nao paga, a monetizacao que nao acompanha o valor entregue.
- **Frameworks-ancora:** **Business Model Canvas** (Osterwalder), **CAC/LTV/payback**, **contribution margin / unit economics**, logica de pricing (value metric, **Van Westendorp**).
- **Foco de ataque:** o modelo de receita implicito, a estrutura de custo ignorada, a margem que a visao assume mas nao justifica, a monetizacao desalinhada do valor.
- **Criterio de saida:** o veredito sobre a viabilidade economica + o(s) buraco(s) na unit economics + a pergunta de monetizacao que a visao deixou em aberto.

### 3.3 Authority 03 — Market & Competitive Positioning  `[mercado e posicionamento]`

- **Skill de disciplina:** `market-positioning-authority` (estrategista de mercado senior).
- **Lente:** a diferenciacao, os fossos (moats), o timing, o posicionamento competitivo.
- **Heuristica:** pergunta "por que este produto vence, e por que continua vencendo?"; caca a diferenciacao commodity, a ausencia de moat, a janela de timing errada, o posicionamento que nao ancora numa alternativa concreta.
- **Frameworks-ancora:** **7 Powers** (Helmer), **Porter Five Forces**, **posicionamento de April Dunford** (alternativas / atributos unicos / valor), **Crossing the Chasm** (Moore), **Blue Ocean**.
- **Foco de ataque:** a vantagem que qualquer concorrente copia em um trimestre, a ausencia de poder duravel, o "somos melhores" sem eixo de diferenciacao, o timing sem tese.
- **Criterio de saida:** o veredito sobre a defensabilidade + o moat real (ou a sua ausencia) + o risco competitivo de maior alavancagem.

### 3.4 Authority 04 — Go-to-Market & Growth  `[gtm e crescimento]`

- **Skill de disciplina:** `gtm-growth-authority` (lider de GTM / growth senior).
- **Lente:** a distribuicao, a aquisicao, o motor de crescimento, a cunha (wedge) que abre o mercado.
- **Heuristica:** pergunta "como o primeiro usuario chega, e como o crescimento se auto-alimenta?"; caca o produto sem canal, o *growth loop* inexistente (so funil pago), o cold-start ignorado, a cunha que nao vira plataforma.
- **Frameworks-ancora:** **AARRR** (pirate metrics), **growth loops vs funnels**, **PLG vs sales-led**, **cold-start problem** (Chen), channel-model fit.
- **Foco de ataque:** o "e so fazer marketing", a ausencia de motor de crescimento composto, o CAC de canal que a visao nao considera, o problema de partida a frio de marketplaces/redes.
- **Criterio de saida:** o veredito sobre a distribuibilidade + o motor de crescimento real (ou a sua ausencia) + o risco de cold-start/canal.

### 3.5 Authority 05 — Customer & Jobs-to-be-Done  `[cliente e jtbd]`

- **Skill de disciplina:** `jtbd-customer-authority` (voz do cliente / pesquisa senior).
- **Lente:** a demanda real, os segmentos, a friccao de adocao, a disposicao a mudar.
- **Heuristica:** pergunta "qual e o *job* real, e ele esta com o cabelo pegando fogo?"; caca a demanda presumida, o segmento fantasma, o custo de troca subestimado, a solucao a procura de problema.
- **Frameworks-ancora:** **Jobs-to-be-Done / ODI** (Ulwick), **forces of progress** (push / pull / anxiety / habit), **switching costs**, segmentacao por job (nao por demografia).
- **Foco de ataque:** o "todo mundo precisa disso", o job inventado, a inercia do status quo ignorada, a adocao que assume que o usuario vai mudar de habito sem forca suficiente.
- **Criterio de saida:** o veredito sobre a realidade da demanda + o job mais fragil da tese + a friccao de adocao subestimada.

### 3.6 Authority 06 — Risk, Governance & Viability  `[risco e governanca]`

- **Skill de disciplina:** `risk-governance-authority` (estrategista de risco / conformidade senior).
- **Lente:** os perigos regulatorios, eticos, reputacionais e estruturais — no curto, medio e longo prazo.
- **Heuristica:** pergunta "o que, se der certo, vira um problema; e o que a visao esta assumindo que o regulador/parceiro/sociedade vai permitir?"; caca a externalidade nao-precificada, a dependencia de concentracao, o risco regulatorio no horizonte, o compromisso irreversivel.
- **Frameworks-ancora:** matriz de risco (probabilidade x impacto), **horizon scanning** regulatorio, externalidades e risco reputacional, risco de concentracao/dependencia, optionality vs commitment.
- **Foco de ataque:** o sucesso que atrai regulacao, a dependencia de um unico fornecedor/plataforma, a aposta etica que envelhece mal, o compromisso estrutural que a visao trata como gratuito.
- **Criterio de saida:** o veredito sobre a exposicao a risco + os perigos por horizonte temporal (curto/medio/longo) + o risco estrutural de maior alavancagem.

### 3.7 Authority 07 — The Adversary  `[pre-mortem e inversao]`  — MANDATORIO

- **Skill de disciplina:** `adversary-premortem-authority` (red-team de produto & negocio).
- **Lente:** **assumir que o produto ja falhou** e reconstruir, de tras para frente, por que. E o angulo adversarial obrigatorio — sem ele o Tribunal vira camara de eco.
- **Heuristica:** roda um **pre-mortem** (a visao morreu em 18 meses — escreva o obituario) e aplica **inversao** (o que garantiria o fracasso?); ataca a suposicao mais perigosa e a checa contra a **taxa base** (quantos produtos com esta tese realmente vingam?).
- **Frameworks-ancora:** **pre-mortem** (Klein), **inversion** (Munger), **reference-class forecasting / base rates** (Kahneman), **red-teaming**, steelman-then-break.
- **Foco de ataque:** a suposicao unica cuja falha derruba tudo, o otimismo de planejamento, a narrativa que sobrevive so porque ninguem a atacou.
- **Criterio de saida:** o obituario mais provavel da visao + a suposicao unica mais letal + a taxa base que a visao esta ignorando.

> **Ativacao (Secao 7):** o Adversary (07) e **sempre** ativado. As demais autoridades sao ativadas quando o alvo toca o seu territorio (uma visao sem modelo de receita explicito ainda convoca Business Model — a ausencia e a critica). "Municao por-alvo" e obrigatoria: cada autoridade convocada recebe o vocabulario canonico **do dominio do produto sob analise** (uma visao de fintech arma a Authority 06 com "risco de KYC/AML", a Authority 02 com "take rate / interchange"). A pegada do board e fixa; a municao e por-alvo.

---

## 4. A disciplina critica (as leis inviolaveis da critica do Tribunal)

> E o coracao do valor. Uma critica que nao obedece estas leis e ruido — o operador nao consegue agir sobre ela. Analogas as leis da narrativa de `product-vision`, mas viradas para a critica.

1. **Ancoragem obrigatoria.** Todo achado cita a **afirmacao, secao ou numero literal do alvo** que contesta. Proibido o generico ("a visao poderia ser mais clara", "faltam metricas"). Exigido o especifico ("a §Dinheiro-e-custos assume margem de 70% sem justificar o custo de servir; a taxa base de SaaS com este perfil de infra fica em 55-65%"). Achado sem ancora = nao e achado.
2. **Os tres selos.** Todo achado carrega **severidade** (`critical` / `high` / `medium` / `low`), **horizonte** (`short` / `medium` / `long` — o prazo em que o perigo se materializa) e **trade-off** (o que se ganha na direcao atual vs o que se paga — e o inverso na direcao alternativa). Sem os tres selos, o achado nao entra no ledger.
3. **Frameworks canonicos em negrito.** Toda critica ancora num framework de mercado da disciplina da autoridade, nomeado **em negrito** na prosa. Sem framework canonico, a autoridade virou palpite (anti-padrao `autoridade generica`).
4. **Acionavel.** Todo achado nomeia uma **revisao concreta** ou uma **decisao a reabrir**. A critica que so aponta o problema, sem dizer o que revisitar, e meio-trabalho.
5. **Adversarial por construcao.** O trabalho da autoridade e a critica. Um "o que esta forte" curto (uma a duas linhas, para calibrar) e permitido no inicio de cada critica; o corpo e o ataque. Uma critica majoritariamente elogiosa e uma autoridade que nao trabalhou.
6. **Rigor antes de retorica.** Numeros concretos e taxas base antes de adjetivos. "Arriscado" nao e critica; "assume adocao de 20% no ano 1 contra uma taxa base de 3-5% para troca de habito nesta categoria" e critica. Quando a autoridade inventa um numero para ilustrar (porque o alvo nao deu), marca como estimativa e mantem coerencia.

**Verificacao mecanica (antes da editorial).** Antes de fechar a rodada, varreduras que devem **zerar**:
- Hedges vagos sem ancora: `recomendo`, `sugiro`, `talvez`, `poderia`, `seria interessante`, `depende` (soltos, sem citacao do alvo e sem os tres selos).
- Meta-discurso: `nesta analise`, `como autoridade`, `vale ressaltar`, `e importante notar`.
- Achado sem os tres selos (severidade + horizonte + trade-off).
- Achado sem ancora ao alvo (sem `§`, sem citacao, sem numero do alvo).
- Elogio sem critica: uma `authority-NN-*.md` cujo corpo nao traz nenhum achado de severidade >= `medium`.

Cuidado com falso-positivo: `depende` dentro de "independente" nao e hedge; um achado que **cita** o alvo com a palavra "recomendo" (porque o alvo recomenda algo) nao viola a lei 1.

---

## 5. O formato do card de achado (dentro de cada `authority-NN-*.md`)

Cada autoridade abre com um cartao denso de identidade (lente / heuristica / frameworks / vocabulario), depois **um "o que esta forte" de 1-2 linhas**, e entao o corpo: **achados**, cada um no formato canonico:

```markdown
### Achado {NN} — {titulo curto e afiado}

**Ancora:** {a afirmacao / secao / numero literal do alvo que este achado contesta}.

**Critica:** {o que esta errado, fragil ou arriscado — ancorado num framework canonico em **negrito**, com numeros/taxa base concretos}.

**Severidade:** `high`  |  **Horizonte:** `medium`  |  **Trade-off:** {o que se ganha na direcao atual vs o que se paga — e o inverso na direcao alternativa}.

**Revisao recomendada:** {a mudanca concreta na visao OU a decisao a reabrir — acionavel}.
```

Ao fim de cada `authority-NN-*.md`, a autoridade fecha com o **criterio de saida** cumprido (Secao 3): o veredito daquela lente em uma a tres linhas.

---

## 6. O veredito (`_verdict.md`) — a voz integradora

> O veredito **nao** e uma autoridade — e a sintese que le todas as criticas e destila o que nenhuma autoridade sozinha tem. Forma canonica densa:

```markdown
## Convergencias
- {onde autoridades diferentes apontam o mesmo perigo por caminhos distintos — o sinal mais forte}.

## Tensoes entre autoridades
- {onde as criticas se contradizem — a tensao mais produtiva primeiro (ex.: Growth quer velocidade, Risk quer contencao)}.

## O risco unico mais afiado
- {se o operador so puder enderecar UMA coisa antes de avancar, e esta — com a autoridade que a levantou}.

## Maior ponto cego coletivo
- {o que NENHUMA autoridade cobriu mas o alvo precisa — a lacuna que ate a autarquia deixou}.

## Ledger de achados (severidade x horizonte)
| Achado | Autoridade | Severidade | Horizonte | Revisao |
|--------|-----------|-----------|-----------|---------|
| ...    | ...       | `high`    | `medium`  | ...     |

## Veredito de prontidao
**{advance | iterate}** — {justificativa em 2-4 linhas}. As tres revisoes de maior alavancagem antes de canonizar/avancar: {1}, {2}, {3}.
```

O **veredito de prontidao** e `advance` (a visao esta solida o bastante para seguir para `/canonize`, gates ou destilacao) ou `iterate` (ha achados `critical`/`high` que pedem outra passada na visao antes de congelar). E o insumo direto do loop de iteracao do operador — **nao** e um comando; o operador decide.

---

## 7. Ativacao cirurgica do board

Cirurgia, nao exaustao — mas com um piso. A convocacao ativa uma autoridade quando o alvo **toca o territorio dela**:

1. **Adversary (07) e sempre ativado** — o piso adversarial e inviolavel.
2. **Product Strategy (01) e quase sempre ativado** — toda visao tem tese; toda tese pode ser fraca.
3. **As demais (02-06) sao ativadas quando o alvo toca o territorio** — e a ausencia tambem convoca: uma visao que nao fala de modelo de receita **convoca** Business Model (02), porque o silencio sobre monetizacao e, ele proprio, a critica de maior valor daquela autoridade.
4. **Municao por-alvo obrigatoria** — cada autoridade convocada carrega o vocabulario canonico do dominio do produto (fintech, healthtech, dev-tools, marketplace...), minerado do alvo e do briefing.
5. **O `_roster.md` declara a ativacao** — quais autoridades foram convocadas, quais foram dispensadas e **por que** (a dispensa e uma decisao auditavel, nao um esquecimento).

Piso pratico: uma visao de produto madura tipicamente convoca 5-7 autoridades. Convocar menos de 4 exige justificativa no roster (o alvo e realmente tao estreito?).

---

## 8. A mini-pipeline (gramatica canonica que `product-tribunal` executa)

```
0. Timestamp canonico (hooks/get_timestamp.py) — UMA vez; deriva o run-id fs-safe (Secao 9)
1. Parse de args + carregar esta skill + resolver o ALVO (default core/product-vision/; ou path core/ explicito; ou o briefing)
2. Ler o alvo INTEIRO (graph-first P16) + briefing + core/ relevante — minerar as afirmacoes ancoraveis + a municao de dominio
3. Projetar a convocacao: ativacao cirurgica do board (Secao 7) + municao por-alvo
4. HUMAN-GATE de convocacao (bloqueante, leve): apresentar alvo(+versao), autoridades ativadas + porque, substratos estimados, pasta da rodada -> [aprovar / ajustar roster / cancelar]
5. Criar core/product-tribunal/ (+ README.md do topic se ausente) + a pasta da rodada core/product-tribunal/product-tribunal-{run-id}/
6. Gravar _roster.md (a convocacao aprovada)
7. Passar o alvo pela LENTE de cada autoridade ativada, carregando a skill de disciplina de cada uma -> authority-NN-{id}.md
   (aplicando a disciplina critica da Secao 4; fragmentacao P19 se algum cruzar 50kB)
8. Destilar o veredito -> _verdict.md (Secao 6), com o ledger severidade x horizonte e o veredito de prontidao
9. Verificacao mecanica (Secao 4) — as varreduras devem zerar
10. /brain-map rebuild (edges derived_from + sibling_of da rodada) + atualizar last_activity_at
11. Relatorio de entrega ao operador + sugerir (NAO rodar) /canonize dos substratos que ele escolher
```

Regra de ordem canonica: **convocacao antes das autoridades** (o board precede as lentes); **veredito depois das autoridades** (le todas); **para na materializacao** — o passo 11 e o fim da capacidade. O que o operador faz com os substratos (canonizar, jogar no Ingest, aprofundar, descartar) e decisao dele, no momento do projeto, fora desta capacidade.

---

## 9. Timestamp e run-id (contrato)

Conforme `_core/TIMESTAMP_PROTOCOL.md`: `python3 {plugin_root}/hooks/get_timestamp.py` **uma vez** no inicio da rodada; cachear o valor para todos os campos timestampados.

- O helper emite ISO-8601 UTC com offset, ex.: `2026-07-17T14:32:09+00:00`.
- O **run-id fs-safe** deriva desse valor por duas transformacoes: (1) trocar o sufixo `+00:00` por `Z`; (2) trocar cada `:` por `-`. Resultado: `2026-07-17T14-32-09Z`. Nomeia a pasta da rodada e o campo `tribunal_run_id`.
- O valor ISO cru (inalterado) preenche `created_at`/`last_updated_at` dos headers.
- Falha do helper -> fallback `date -u +"%Y-%m-%dT%H-%M-%SZ"` **so com autorizacao do operador**; nunca inventar timestamp.

---

## 10. Fragmentacao P19 (verbatim — nao reinventar)

Um `authority-NN-*.md` que cruzar **50kB** e fragmentado pela gramatica canonica de `_core/COHESIVE_FRAGMENTATION_PROTOCOL.md` (Principio Inviolavel 19), eixo `parts`:

```
authority-06-risk-governance.md                 # indice (substrate_status: cohesive_index)
authority-06-risk-governance/
  parts/
    regulatory.md
    ethical.md
    structural.md
```

Cada parte abre com a **frontmatter contratual** (`parent`, `split_axis: parts`, `discriminator`, `must_read_together_with[]`, `reading_contract: fragment_of_cohesive_set`) + o **banner fixo** de fragmento. O `/brain-map rebuild` materializa os edges `derived_from` (parte -> indice) + `sibling_of` (parte <-> parte). Nao ha script de split — a fragmentacao e feita pela autoridade em prosa, seguindo o protocolo.

---

## 11. Para na materializacao (nao canoniza)

O Tribunal **para na materializacao**. Todos os arquivos nascem com `pointed_from_briefing: false`. A capacidade **sugere** (nunca roda) `/canonize core/product-tribunal/{rodada}/...` para os substratos que o operador escolher. A canonizacao e um ato humano, posterior e seletivo — o operador pode querer so a critica da Authority 02 no Ingest, ou nenhuma, ou rodar de novo mais tarde e comparar. Editar `pointed_from_briefing: true` a mao sem `/canonize` e o finding critico `unauthorized_canonization`.

---

## 12. Foresight prompts (para uma critica mais afiada)

O agente aplica estes prompts ao passar o alvo por cada autoridade:

1. **Qual afirmacao do alvo, se falsa, derruba a tese inteira?** -> alvo do achado de maior severidade.
2. **Onde o alvo apresenta como fato uma decisao de produto que e, na verdade, uma aposta nao-testada?** -> achado de suposicao.
3. **Que numero o alvo assume (margem, adocao, CAC, retencao) sem ancorar em taxa base?** -> achado quantitativo com reference-class.
4. **Qual perigo so aparece se o produto der certo (escala, regulacao, concentracao)?** -> achado de horizonte `long`.
5. **Que framework canonico desta disciplina o operador esperaria ver aplicado e nao esta?** -> ancora do achado.

---

## 13. Como esta skill e consumida

### 13.1 Pelo `product-tribunal`
1. Le esta skill integralmente + resolve o alvo.
2. Ativa o board cirurgicamente (Secao 7) e roda o human-gate de convocacao.
3. Para cada autoridade ativada, carrega a **sua skill de disciplina** e passa o alvo pela lente, aplicando a disciplina critica (Secao 4).
4. Destila o veredito, roda a verificacao mecanica, materializa a rodada datada.
5. Sugere (nao roda) `/canonize`.

### 13.2 Pelo `briefing-foresight`
Quando o operador pede uma critica adversarial da visao que extrapola o foresight linear ("onde essa visao pode falhar?"), o foresight pode sugerir a composicao com `/product-tribunal`. Opt-in, escolha humana.

### 13.3 Pelos reviewers (quando um veredito e canonizado)
Quando o operador canoniza um substrato do Tribunal via `/canonize`, ele vira ancora empirica — `wave-reviewer`/`spec-reviewer` o tratam como fonte da verdade empirica daquela critica.

---

## 14. Anti-padroes canonicos do Tribunal

- **Autoridade generica** — critica que qualquer produto receberia, sem vocabulario canonico + frameworks da disciplina. Sintoma: a critica poderia ter sido escrita sem ler o alvo. Mitigacao: municao por-alvo (Secao 7) + frameworks em negrito (lei 3).
- **Achado sem ancora** — critica flutuante que nao cita a afirmacao/secao/numero do alvo. Mitigacao: lei 1 + varredura mecanica.
- **Achado sem os tres selos** — critica sem severidade, horizonte ou trade-off. Sintoma: o operador nao sabe o que priorizar. Mitigacao: lei 2 + o ledger cobra os tres.
- **Camara de eco** — board sem o Adversary, ou autoridades majoritariamente elogiosas. Mitigacao: Adversary (07) sempre ativado + a varredura "elogio sem critica".
- **Veredito-resumo** — o `_verdict.md` vira sumario das criticas, sem risco mais afiado, sem ponto cego coletivo, sem veredito de prontidao. Mitigacao: a Secao 6 cobra sintese que nenhuma autoridade sozinha tem.
- **Critica nao-acionavel** — aponta o problema sem dizer o que revisar. Mitigacao: lei 4 (revisao recomendada obrigatoria).
- **Sobrescrita de rodada** — rodar de novo e sobrescrever a rodada anterior. Mitigacao: rodadas datadas imutaveis (Secao 2); `refresh` vira nova rodada.
- **Canonizacao automatica** — apontar no briefing sem o operador. Mitigacao: para na materializacao (Secao 11).
- **`AGENTS.md` dentro da rodada** — criar indice `AGENTS.md`/`CLAUDE.md` nas pastas. Mitigacao: `_roster.md` e o indice; so o `README.md` do topic existe (Secao 2).

---

## 15. Invariantes desta skill (versionamento)

- **Termos canonicos preservados.** `autarquia`, `authority`, `tribunal_run_id`, `_roster.md`, `_verdict.md`, os 7 `authority-id` (`product-strategy`, `business-model`, `market-positioning`, `gtm-growth`, `jtbd-customer`, `risk-governance`, `adversary-premortem`), os `file_kind` (`tribunal_readme`, `tribunal_roster`, `tribunal_authority_analysis`, `tribunal_verdict`), os tres selos (`severity`/`horizon`/`trade-off`) e o `readiness_verdict` (`advance`/`iterate`) sao vocabulario canonico — nao renomeaveis localmente. Renomear exige bump major + migracao.
- **O board de 7 e fixo.** Adicionar/remover autoridade do roster canonico e mudanca de contrato (bump minor+ com atualizacao das 7 skills de disciplina + schema). Projetos NAO reprojetam o board (diferente do Council).
- **A ativacao e cirurgica; o Adversary e piso.** A autoridade 07 e sempre ativada.
- **Rodadas sao datadas e imutaveis.** Nunca refresh in-place.
- **Para na materializacao.** Nunca canoniza automaticamente.

---

## 16. Referencias cruzadas canonicas

- **Agente consumidor:** `agents/briefing/product-tribunal.md`.
- **Skill publica:** `skills/product-tribunal/SKILL.md`.
- **Skills de disciplina (as 7 autoridades):** `skills/product-strategy-authority/SKILL.md`, `skills/business-model-authority/SKILL.md`, `skills/market-positioning-authority/SKILL.md`, `skills/gtm-growth-authority/SKILL.md`, `skills/jtbd-customer-authority/SKILL.md`, `skills/risk-governance-authority/SKILL.md`, `skills/adversary-premortem-authority/SKILL.md`.
- **Skills irmas (quando a critica toca agente/risco):** `skills/harness-9-dimensions/SKILL.md`, `skills/security-domains/SKILL.md` (consumo de vocabulario, sem duplicar).
- **Objeto de entrada primario:** `skills/product-vision/SKILL.md` (o alvo default).
- **Schema:** `schemas/core/product-tribunal-artifact-schema.md`.
- **Templates:** `templates/core/product-tribunal-readme.md`, `templates/core/product-tribunal-roster.md`, `templates/core/product-tribunal-authority.md`, `templates/core/product-tribunal-verdict.md`.
- **Protocolos:** `_core/CORE_FOLDER_PROTOCOL.md` (topic fixo + rodadas datadas), `_core/COHESIVE_FRAGMENTATION_PROTOCOL.md` (P19), `_core/TIMESTAMP_PROTOCOL.md`, `_core/EMPIRICAL_PROTOCOL.md` (canonizacao), `_core/SUBSTRATE_FILENAME_PROTOCOL.md`.
- **Canonizacao:** `skills/canonize/SKILL.md` — cada substrato da rodada e canonizavel individualmente pelo operador.
