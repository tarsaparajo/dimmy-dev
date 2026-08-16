# Changelog

Todas as mudancas notaveis do plugin Dimmy Dev sao documentadas neste arquivo.

O formato segue [Keep a Changelog](https://keepachangelog.com/en/1.1.0/), e o versionamento segue [Semantic Versioning](https://semver.org/spec/v2.0.0.html).

## [1.119.0] - 2026-08-16

**Territorio e Reconciliacao — FECHA O TREM 6.** Dez releases, da v1.110.0 a esta.

### Added

- **`reconciles[]`** + `scope_violation_was_reconciliation` (`medium`). Medido: a ausencia deste campo **PAROU uma task**, com commit de parada registrado — **66 testes em 8 arquivos** fora do `writes_to[]`. A task estava certa: ela reconciliava um contrato que atravessava oito modulos. ***Sem o campo, toda reconciliacao legitima parece violacao de escopo*** — e o unico jeito de prosseguir e inflar o `writes_to[]`, **que apaga a distincao que ele existe para fazer**.
- **`writes_to[]` confrontado com o DISCO no `/task`** + `writes_to_unreachable` (`high`). Das **7 falhas de territorio** medidas, **3 eram mecanicamente detectaveis**: diretorio pai inexistente (`test -e`), interseccao com task paralela (dry-run do cruzador) e **arquivo declarado que nenhum runner alcanca** (`include[]`).
- **`exclusive_resources` com MODALIDADE** (`uses` × `destroys`) + imposicao **cross-fatia e dentro do runner** + `exclusive_resource_unenforced` (`high`). A declaracao **precedeu o mecanismo por 3 fatias** e cobrou **26 testes em 3 pacotes**, com o sintoma sempre longe da causa. *Dois `uses` podem coexistir se o recurso for reentrante; um `destroys` nunca coexiste com nada — tratar os dois como um so serializa demais ou de menos.*
- **`local_adrs[].status` + `refutation_mode` + `adr_reexecution: not_applicable`.** Medido: **3 de 19 refutados**, **8 de 13 nao-aplicaveis**. ***Uma decisao trocada por gosto e uma derrubada por medicao ensinam coisas diferentes*** — a segunda vale para todo projeto com o mesmo substrato; a primeira, so para este.
- **`subsystem` vira LISTA** — 1 entrega medida cobre **3 subsistemas**, e o campo era singular: o valor gravado era o primeiro que o autor pensou, e **toda consulta por subsistema perdia os outros dois**.
- **`skills/mutation-harness/`** — nunca reprova · exige suite verde · restaura em `try/finally`. Com `mutation_report` carregando `universe_size`, `survivors[].explanation` **obrigatoria** e `obsolete_explanations[]`. *O plugin ja operava assim a mao: cada detector deste trem saiu com fixture, contraprova e mutante — e em **tres ocasioes o mutante sobreviveu e estava certo**.*

### Added — Delivery Decomposition Gate

**A entrada no SDD era a unica transicao do pipeline sem um passo que decidisse a FORMA da fase seguinte.** Modelagem tem o DAG; arquitetura, o Architecture Gate; stack, o Stack Gate. A decomposicao acontecia **dentro do `sdd-slice`**, e quatro decisoes eram tomadas como efeito colateral de escrever a primeira spec:

- **`delivery_map`** — quantas fatias, com que fronteira, em que ordem, e **por que ESTA fronteira e nao a vizinha**.
- **`task_flag_matrix[]`** — as flags **uma a uma**. `evaluation_required` era verdadeiro para **1 de 13** unidades sob **um escalar global**: *um flag global que vale para 1/13 nao e um default — e uma afirmacao errada sobre 12 unidades*.
- **`subsystem[]`** — a lista, nao o primeiro item.
- **`slice_id_convention: "F{n}"`** — abaixo.

#### `slice_id_convention` — o achado do sufixo

Uma spec com **24 identificadores** escrita com prefixo `S` em vez de `F` **atravessou os tres portoes**: fecho de slugs **24/24**, `/spec-review` **`approved`**, varredura de `ubiquitous_language_drift` **limpa**. Foi apanhada por **leitura humana**.

**Por que nada pegou:** `scenario_id: string` e `invariant_id: string` sao **livres**, e a unica indicacao de forma em todo o plugin esta numa **frase de exemplo**, dentro de um paragrafo sobre outro assunto (`skills/spec/SKILL.md`, secao sobre resolucao de ancora). O portao de fecho da v1.104.0 confere **coerencia interna** — `declarados` contra `emitidos` — e **os dois lados usam o mesmo prefixo errado**, entao fecham perfeitamente.

**O argumento decisivo, e ele nao e hipotetico: `S1`–`S3` ja e o vocabulario de pre-gate do `/security`.** `/devops` usa `D1`–`D5`; `/data-vision`, `V1`–`V3`; `/compliance`, `C1`–`C3`. Num projeto com as duas superficies materializadas, **buscar `S1` devolve as duas coisas misturadas** — medido.

**O agravante e universal e nao depende de descuido:** o schema e escrito em ingles (`slice`) e o substrato de projetos nao-anglofonos usa outra palavra. ***O autor escolhe o prefixo pela lingua do documento que esta lendo***, e as duas escolhas sao defensaveis — por isso a convencao precisa ser **declarada**, nunca inferida. Findings: `slice_id_prefix_collision` (`high`), `slice_id_convention_undeclared` (`medium`). **Custo: uma linha a mais no portao que ja existe.**

### Counts

92 agentes, **122 skills**, 93 schemas, 83 templates, 136 migracoes.

## [1.118.0] - 2026-08-16

**O Enum Que Fecha o Ciclo — quando um valor entra num enum, ele entra em TODOS os enums do mesmo ciclo de vida, ou nao entra em nenhum.**

***Meio ciclo e pior que nenhum: produz um artefato que PARECE completo e perde exatamente a informacao que o valor novo existia para carregar.***

### Fixed

- **`gate_test` / `sweep` em `failures[].type` e `failures[].derived_from`** — os dois valores existiam em `sources[].kind` e `test_plan.derived_from` e **nao aqui**. **Terceira rodada consecutiva do mesmo achado.** Volume medido: **53 gate tests / 988 assercoes** contra **46 cenarios** — *a maior massa de verificacao da fatia nao tinha como ser reportada na propria categoria*, e era registrada como `integration` ou `manual`.
- **`EMPTY_EXTRACTION_INVARIANT` passa a valer nas QUATRO secoes do `qa-report`** (eram 2). As duas que faltavam eram **`regressions[]` e `override_log[]`** — precisamente **as duas que registram o que NAO aconteceu**. Uma `regressions[]` ausente afirma, para quem herda o relatorio, *"nada regrediu"*; um `override_log[]` ausente afirma *"ninguem forcou nada"*. **Sao as duas afirmacoes mais consequentes do documento, e eram as unicas que ninguem precisava fazer.**
- **`verdict` DECLARADO na raiz do `impl-review-report-schema`.** A trava anti-auto-aprovacao da v1.76.0 foi ancorada neste campo — e **o schema so o declarava dentro de `reviews[]`**. *A trava mais importante do revisor dependia de um campo que, formalmente, nao existia no documento onde ela e verificada:* um leitor estrito que validasse o artefato contra o schema **removeria a trava sem saber**.
- **`schema_version` derivado DE FATO** — o exemplo minimo do `qa-report` ainda escrevia o **literal `"1.0"`**, tres releases depois de a doutrina proibi-lo. *Um exemplo e copiado; o literal sobrevive a regra que o proibe, porque ninguem le a regra quando ha um modelo a copiar.*
- **Isencao de P17 COMPLETA — 5 kinds em 2 rotas** (eram 2 kinds em 1 rota). Entram `impl-review-report`, `eval-report` e `spec-review`, pela mesma razao que ja valia para `task` e `qa-report`: o aviso de teto os empurra **contra a propria qualidade**, e o texto que explica *por que* — `correction_items[]`, `known_blind_spot`, o `detail` de um achado — e sempre o primeiro a ser encurtado. E a isencao passa a ser reconhecida tambem pelo **prefixo do `id`**: um relatorio gerado sob pressa, sem `type` preenchido, **nao herdava isencao nenhuma**.

### Added

- **`asserts_count_of`** no item de DoD — a contagem esperada vivia **na prosa**, e prosa nao e conferivel. E a mesma classe que o `theme_count_mismatch` (v1.103.0) ja detecta para temas do `core/`, **nunca generalizada** para o resto do plugin. Com `universe_source`, o `DETECTOR_COMPARISON_INVARIANT` passa a poder comparar o numero com o **inventario** em vez de com a frase.
- **Categoria R3 do `/plugin-coherence-check`: `enum_value_half_propagated`** (`high`), com os **4 ciclos de vida canonicos declarados literalmente**. A fronteira e explicita: *nao e todo enum que tem irmao* — inferir parentesco por semelhanca de nome produziria falso positivo em toda enumeracao do plugin.

### Counts

92 agentes, 121 skills, 93 schemas, 83 templates, 135 migracoes.

## [1.117.0] - 2026-08-16

**A Medicao No Tempo — uma medicao nao e um alvo, e um numero sem serie e uma opiniao com unidade.**

### Added

- **`samples` / `measured_range` / `conditions` / `volatility` / `target_derivation` / `range_is_indicative`** nos SLOs — **verificado: nao existiam** (a premissa de um relatorio, que afirmava o contrario, foi **refutada** na medicao). Medido: um alvo de **641 ns** derivado de **amostra unica com cache quente**; reexecutado em 6 amostras, **1.280-1.481 ns**. *`target` sozinho e indistinguivel de uma media, de um p99 e de um **recorde** — os tres viajam com a mesma autoridade e pedem decisoes opostas.*
- **`slos[].instrument`** — o `brain_staleness` varria `measured_claims` da **task** e **nao os SLOs da spec**, *que e exatamente onde o numero velho fecha DoD*. Sem instrumento nao ha o que reexecutar, e o numero envelhece **no lugar de maior consequencia do artefato**.
- **Severidade DERIVADA** no `brain_staleness`: `target_violated` → `high`; `range_violated` com **`samples < 10`** → `info`; com `samples >= 10` → `medium`; conferido sem divergencia → `low`. Medido: **5 ciclos, 5 faixas erradas, 4 alvos intactos** — **uma metrica errando nas duas direcoes sem que uma linha de codigo mudasse**. *A v1.108.0 ja fez esta jogada no drift do grafo e nao a generalizou.*
- **`thresholds[]` como IRMAO de `slos`**, com `governs` (`rejection`/`discard`/`degradation`/`alarm`), **`derivation` obrigatorio** e `reversible`. ***Errar um alvo de desempenho produz um sistema mais lento; errar um limiar de recusa produz dado descartado que nao volta.*** Medido: **3 limiares numa spec, 0 com derivacao, e os 3 desfechos corretos diferentes entre si**. `derivation: "escolha"` e resposta legitima — *o que nao e legitimo e o numero sem procedencia, porque ele e indistinguivel de um valor medido*.
- **`composed_budgets[]` + `bottleneck` obrigatorio** — a peca que **parece complexa** custa **2%**; a que **parece trivial** custa **98%**, e o numero nao existia em artefato nenhum: **toda otimizacao era decidida por aparencia**.
- **`code_measurements` ganha `scope`** (`working_tree`/`ci`/`release`) — **0 ocorrencias no plugin inteiro**. Medicao feita **no CI** lida como feita na arvore fez agir sobre o escopo errado.
- **`floor_rederived_at`** — **4 re-derivacoes numa unica fatia**: 62 → 67 → 84 → 96. *Cada commit muda o conteudo varrido*, e um piso sem data e lido como constante: quem compara conclui que o sistema piorou, **quando o que mudou foi o denominador**.
- **`platform_changed_since` / `capabilities_gained` / `findings_attributable_to_capability_change[]`** — sem eles, *um achado que so apareceu porque o instrumento apareceu vira, no registro, um achado que sempre esteve la*, e a serie historica mostra uma degradacao que nunca houve.
- **`expected_drift_reason` obrigatorio** — a flag era **um selo que desligava a investigacao sem lastro**: custava um caractere e comprava silencio permanente.

### Counts

92 agentes, 121 skills, 93 schemas, 83 templates, 134 migracoes.

## [1.116.0] - 2026-08-16

**A Direcao Lateral — a fatia IRMA. Nove itens convergem aqui.**

**Todas as checagens do plugin olham para tras e para cima:** a spec contra a modelagem, a task contra a spec, o codigo contra a task. **A fatia irma esta para o LADO** — e e la que mora o artefato executavel que a proxima fatia vai precisar consumir.

### Added

- **`contract_impact[]`** (`consumes`/`produces`/`expands`/`breaks`, `frozen_by`, **`invisible_to_origin`**) + `frozen_contract_insufficient` (`critical`). Medido **dois ciclos seguidos**: specs **integras em toda checagem** e **materialmente impossiveis** — o contrato de que dependiam ja estava congelado numa fatia anterior, numa forma que nao comporta a demanda. *A razao e **geometrica**, nao descuido: a verificacao correta e "cabe no que ja foi materializado?", e a resposta negativa e **informacao de planejamento, nao defeito**.*
- **`first_consumer_delivery`** + `contract_produced_never_consumed` (`high`) — **4 fatias produziram, 0 consumiram**. *Verificar o produtor nao verifica que alguem o usa*, e por isso o caso passa em toda verificacao existente.
- **`hot_path_probe[]`** + `contract_not_on_hot_path` (`high`). Medido: **5 mecanismos verdes** com o contrato **nunca no caminho de gravacao**, e 2 de 3 instrumentos de tempo morrendo em memoria — **perda irreversivel**. ***Estar implementado e estar no caminho sao fatos diferentes, e ate aqui so o primeiro tinha verificador.***
- **`junction_verification[]`** (obrigatorio com `slices > 1`) + `slice_kind: composition`. ***A junta nao e a assinatura entre duas fatias: e o ARTEFATO que a travessia produz*** — verificar as duas pontas separadamente e verificar dois lados de uma ponte sem nunca atravessa-la.
- **`binds_siblings[]` + `binding_statement`**, com o **`/plan` lendo os das irmas como entrada obrigatoria**. *O projeto medido inventou o campo por conta propria, e nada o lia.*
- **`external_resources[]`** (`owner`, `writers[]`, `destructive_ops_allowed_by[]`) + `destructive_op_unauthorized` (`critical`). Medido: **dois adapters que nao se conhecem** escrevendo no mesmo schema, um com `DROP SCHEMA ... CASCADE`. **Nenhum dos dois estava errado sozinho.**
- **`canonical_tensions[]` + `upstream_correction_needed`** — briefing e recorte **se contradizem** sobre estado, e sem estado **2 das 5 etapas nao existem**. A contradicao foi resolvida em prosa, na fatia, e **a fonte canonica continua dizendo a coisa incompleta**: *resolver so na fatia e pagar o mesmo custo em todas as seguintes, uma por uma.*
- **`dependencies.decisions[]`** + `task_depends_on_refuted_decision` (`high`) — task planejada sobre um ADR que **outra task ja refutou**, sem que nada avisasse. As duas eram independentes na ordem e nao compartilhavam territorio: ***a dependencia real nao era de sequencia nem de arquivo — era de PREMISSA.***
- **`routed_to_slice` + `closed_by.{severity_at_closure, severity_changed_because}`** — a severidade no fecho nao e a da abertura, e a diferenca e informacao: sem os dois numeros, **a calibragem de quem abre nunca melhora**.

### Counts

92 agentes, 121 skills, 93 schemas, 83 templates, 133 migracoes.

## [1.115.0] - 2026-08-16

**Campo Sem Consumidor — a regra que o plugin escreveu para si e viola em cinco pontas. Schema do grafo 1.13 -> 1.14.**

A regra 29 do `task-schema` diz que **campo sem leitor nao entra no schema**. A face inversa — **campo sem ESCRITOR** — nunca teve verificador, e e a que mais dói: *um campo que o motor LE e que ninguem PREENCHE produz um caminho de codigo que roda sobre `null` para sempre, e nenhum teste o distingue de um caminho correto.*

### Fixed

- **R1 — `transversal_bindings[].anchor_to[]` ganha LEITOR no motor.** O achado reincidiu por **tres rodadas consecutivas**: o campo existe no schema desde a v1.52.0, o `spec-reviewer` o cobra (`transversal_binding_gap`, `high`), e o motor tinha **zero ocorrencias** dele. Medido em duas rodadas: **5 -> 0** e **12 -> 0** arestas.
  - **O agravante fecha o circulo:** o §5.12 do `spec-reviewer` manda *"nunca varrer `core/` a mao — use o grafo"*. Sem estas arestas, **o grafo nao tem a informacao, e a instrucao fica inexecutavel** — o revisor e mandado usar uma rota que nao existe, e a alternativa que sobra e a que foi proibida.
  - Grupo de self-test **(ba)**, tres mutantes, tres mortes. O terceiro (leitor guloso pegando o sub-bloco inteiro) **sobreviveu na primeira tentativa** — a prosa da fixture estava em YAML de fluxo, fora do alcance do parser guloso: a contraprova existia e **nao era alcancavel**.
- **A rota de lift empirico estava ESTRUTURALMENTE VAZIA.** O predicado escrito era `canonical_topic in {empirical_proof, freeform}`, e `canonical_topic` e **auto-derivado do nome da pasta**. Os dois literais sao **categorias, nao valores de topico**: o filtro casava **0 de 17** topics de um corpus real, e a rota **nunca disparou desde que foi escrita**. *Uma rota que nunca dispara e indistinguivel de uma que nunca precisou disparar.* Corrigido pela **complementar**, que nao envelhece quando um topico novo nasce.

### Added

- **EdgeType `harness_ref` + familia `harness_refs`.** A Lente 21 e **primaria de toda fatia estocastica** e nao tinha familia: as fatias a ancoravam em `nfr_refs` **por aproximacao**. Uma consulta por *"o que consome a modelagem de harness?"* devolvia arestas de requisito nao-funcional misturadas, e **a pergunta inversa nao tinha resposta**.
- **EdgeType `implements` + `sources[].kind: code`** — a relacao spec -> **codigo** era a **unica de primeira ordem do SDD que o grafo nao via**. Pergunte *"o que consome esta lente?"* e o grafo responde; pergunte *"que codigo materializa esta fatia?"* e **nao ha rota** — a resposta so existia na memoria de quem implementou.
- **Os 6 produtores de rodada datada passam a ESCREVER a linhagem** (`previous_run`, `supersedes_run`, `supersedes_scope`, `superseded_areas[]`, `reconfirmed_findings`). Medido: **0 de 6**. *A linhagem inteira da v1.103.0 nao tinha produtor, e a v1.108.0 ainda refinou a resolucao de run-id para um campo que ninguem escrevia.*
- **`golden_policy[].policy_carrier`** — medido: **77 de 156 casos (49,4%)** carregavam decisao de politica, e **o numero mais estrito do repositorio vivia numa constante de codigo**, invisivel para toda revisao de spec. *Mudar o golden mudava a POLITICA DO PRODUTO sem passar por decisao nenhuma.*
- **Categoria R2 do `/plugin-coherence-check`: `conditional_field_without_writer`** (`high`) + a sub-classe **`conditional_field_reader_only`**, que e a mais grave e a menos visivel: o campo tem consumidor, tem codigo dedicado, tem teste que passa — **e o valor nunca chega**. *Um campo sem leitor nem escritor e uma linha morta; um campo com leitor e sem escritor e uma linha morta que PARECE cobertura.*

### Counts

92 agentes, 121 skills, 93 schemas, 83 templates, 132 migracoes.

## [1.114.0] - 2026-08-16

**O Terceiro Estado — 15 pontas onde o binario obriga quem executa a escolher uma caixa que nao serve.**

E a caixa escolhida na pratica e sempre a mesma: **`passa`, porque e a unica que nao pede explicacao.**

### Fixed

- **A soma do `qa-report` nao fechava.** `total/passed/failed/blocked/skipped` nao tem lugar para o caso **executado cujo resultado nao decide**: nao e `passed` (nao passou), nao e `failed` (nao reprovou), nao e `blocked` (rodou) e nao e `skipped` (nao foi pulado). Ele era distribuido a mao entre as quatro caixas erradas. **`inconclusive` + `inconclusive_reason[]`**, com o invariante escrito: `total == passed + failed + blocked + skipped + inconclusive`. *Sem razao obrigatoria, `inconclusive` viraria o novo `passed` — o balde onde se poe o que nao se quer explicar.*
- **`eval-report` tinha 4 valores de veredito enquanto o `qa-report` tinha 6, no mesmo plugin.** Entram **`inconclusive`** e **`not_runnable`**, e os dois que faltavam sao justamente os que separam *"o sistema esta ruim"* de *"eu nao consegui medir"*. **Um eval `not_runnable` reportado como `failed` produz investigacao de qualidade sobre um componente que nunca foi avaliado.**
- **`dod_item_status` vivia so no revisor** (v1.104.0), com **0 ocorrencias** na task e na slice-spec — os dois artefatos onde o item nasce e fecha. Propagado com `status`/`closed_at`/`evidence_ref`/`waived_rationale`. Agrava: o `/readiness launch` dim. 7 le *"sem `critical` ABERTO"* — **sem `status`, "aberto" nao e computavel**, e o portao decidia sobre uma propriedade que nenhum campo carregava.
- **`spec-review` nao tinha campo para o melhor desfecho possivel.** Medido: **5 achados, 3 corrigidos na spec ANTES do `/plan`** — e **nada dizia que deixaram de existir**. O relatorio e append-log: os tres seguiam sendo lidos como abertos por toda leitura posterior. Entra `status: open | corrected_in_spec | accepted_risk | superseded` + `status_evidence`.
- **A doutrina exige TRES saidas para um achado — absorver, recusar com racional, manter aberto declarando por que — e o schema tinha campo para duas.** A terceira caia no default. Medido: **o unico `recusado` do inventario conta como aberto** desde que foi escrito. Entra `open_rationale` + `refusal_without_rationale` (`medium`): *um achado aberto por DECISAO e um aberto por OMISSAO pedem acoes opostas e eram indistinguiveis no artefato.*

### Added

- **`not_runnable` + `verification_requires[]` no ADR local.** O segundo tinha **0 ocorrencias no plugin** e projetos ja o preenchiam por conta propria — *um campo que o substrato inventa e o sinal mais forte de que ele faltava*. `not_runnable` nao e `inconclusive`: aqui **nao rodou**, e tratar os dois como um so faz a decisao parecer conferida.
- **`failure_classification: harness`** + `harness_defects[]` com **`product_verdict_unknown`** — o defeito do APARATO era imputado ao codigo (e o retry queimava tentativas contra um produto correto) ou ao ambiente (e a investigacao ia para a maquina errada). O campo novo impede o desfecho pior: *consertar o teste, ver verde, e concluir que o produto estava certo o tempo todo.*
- **`external_dependency` / `inconclusive_when` / `never_green_when`** nos criterios de aceite. O terceiro revela o criterio **redigido para um estado do sistema que nao existe mais** — vermelho para sempre, sem que nada diga por que.
- **`measured_claims[].substrate`** (`real`/`double`/`synthetic`). *O numero medido sobre dublê e o mais perigoso dos tres porque e ESTAVEL: repete-se identico em toda execucao, o que se parece exatamente com confiabilidade.* **Uma latencia medida contra mock nao e uma latencia otimista — e uma medida de outra coisa, e nenhuma margem de seguranca a corrige.**
- **`brain_staleness[].severity: low`** = **conferido e sem divergencia**. Ate aqui um numero reconferido e correto **nao aparecia** — e a ausencia da linha e indistinguivel de *"ninguem conferiu"*, entao a proxima rodada refazia o trabalho inteiro.
- **`slos[].deferred` + `deferred_until` + `deferred_owner`** — um SLO adiado sem destino **nao esta coberto nem descoberto**, e nenhuma varredura o encontra em nenhum dos dois lados.
- **`deferred_dod[]`** + `launch_deferred_dod_open` (`high`) — itens que vencem **depois** do QA nao estavam abertos nem fechados: estavam **fora de toda lista**.
- **`invalidated_by` estendido a `product_property`** — a restricao a `phase_state` presumia que propriedade de produto nao pode ser derrubada, e ela pode: **por medicao**. Ate aqui, um `product_property` falsificado **nao tinha onde ser registrado**.
- **`eval_design[]` promovido a campo**, com `known_blind_spot`. O executor **inventou o bloco** porque precisava dele — *inventar e o sinal, nao o defeito*.

### Counts

92 agentes, 121 skills, 93 schemas, 83 templates, 131 migracoes.

## [1.113.0] - 2026-08-16

**O Teste Que Nao Podia Reprovar — o verde sem vermelho possivel.**

A v1.112.0 tratou do verde produzido por uma maquina que nao era a esperada. Esta trata do verde produzido por um teste que **nunca teve como reprovar** — e a diferenca importa, porque o primeiro se conserta ligando um instrumento e o segundo exige reescrever a assercao.

### Added

- **`falsifier` POR CRITERIO** + `criterion_without_falsifier` (`high`). O campo existia desde a v1.92.0 — em `constitutive_properties`, que e a altitude da **fatia**. Nenhum criterio individual respondia a pergunta. Medido: **1 criterio com 2 assercoes verdes durante 4 fatias**, gravando o byte errado o tempo todo — *as duas verificavam que a escrita ACONTECEU; nenhuma verificava O QUE foi escrito*. **O falsificador existia, na altitude errada.** A pergunta e literal e vem antes do teste: ***"existe um estado defeituoso em que este criterio ainda passa?"***
- **`red_required_before`** + `criterion_born_green` (`high`). Medido: **3 criterios nasceram verdes**. O RED **existia** — reprovou 3x em 3 expansoes anteriores — e **nao foi guardado**. `early_green_means` vivia na **task** e nao no **plano**, *que e onde o reuso de um teste existente e decidido*: quando o plano mapeia um criterio a um teste que ja passa, a decisao ja foi tomada e a task so registra o efeito.
- **`expected_failure_shape`** + `failure_shape_diverged` (`medium`) — a **predicao** da falha, escrita antes. `failure_output` guardava a **medicao**; sem os dois nao ha confronto, so registro. Medido: **3 instrumentos previstos vermelhos nasceram verdes**, os tres por razao estrutural. *Sem predicao, um verde inesperado e indistinguivel de um verde merecido.*
- **`red_modality` ganha `mutation` e `module_absent`.** `mutation` e a **unica modalidade que prova que o teste DISCRIMINA**, e nao apenas que ele reprova alguma coisa; `module_absent` e o RED mais fraco de todos — prova que o teste roda, nao que ele discrimina. *Um RED por modulo ausente e um RED por assercao violada provam coisas diferentes, e ate aqui tinham o mesmo nome.*
- **`shuffle_failures[].classified_as`** (`order_dependency`/`shared_fixture`/`real_defect`/`harness`) + `shuffle_failure_unclassified` (`medium`). Medido: **3 causas possiveis, 2 nao sao dependencia de ordem, e as 3 no mesmo ciclo**; o diagnostico errado custou **1 hora**. *"O shuffle quebrou" e um sintoma com tres tratamentos opostos — e escolher errado nao e so perder tempo: e concluir que o produto esta certo quando ele nao esta.*
- **`dod_item_status: satisfied_with_refuting_result`** — o desfecho mais perigoso da lista: **o registro fica verde exatamente onde a informacao era negativa**.

### Counts

92 agentes, 121 skills, 93 schemas, 83 templates, 130 migracoes.

## [1.112.0] - 2026-08-16

**A Maquina Que Nao Era A Que Se Pensou — cinco itens, uma forma so: a verificacao rodou, e a maquina nao era a que o registro presume.**

Nenhum destes e defeito de codigo. Os cinco sao defeitos de **registro sobre a execucao** — e por isso nenhum deles reprova nada: eles produzem verde.

### Added

- **`toolchain_capabilities[]` no `impl-plan-schema`** + `capability_absent_silently` (`critical`). **O achado de maior alcance do conjunto.** Medido: uma fatia inteira — **43 testes, 7 portoes, 1 QA, 1 revisao** — entregue com o detector de corrida **DESLIGADO por falta de compilador C**. Tudo verde. Ligado na fatia seguinte, a **primeira** coisa que ele achou foi uma **corrida real no nucleo**. *Um detector que nao roda nao reprova, e a ausencia nao deixa rastro.*
  - **Fronteira com `capability_probe` (v1.75.0):** aquele pergunta *"o instrumento existe?"* item a item, na hora de rodar. Este pergunta **antes e no plural** — *"a maquina onde isto vai rodar sabe fazer o que este plano PRESSUPOE?"*. Os dois compoem; a diferenca e **quando** a pergunta e feita, e ela decide se a fatia inteira sai com um furo invisivel.
  - `absent_impact: degraded` nao bloqueia — mas os `required_by[]` daquela capacidade ficam **`inconclusive`, nunca `passed`**. E `none` e proibido quando `required_by` e nao-vazio: *se nada depende dela, a capacidade nao devia estar declarada.*
- **`environment_fingerprint` em `dod_evidence`** + `environment_drift` (`high`). Medido: QA reportou `exit 1` com `SIGSEGV` e censo **138/136**; reexecutado minutos depois **no mesmo disco**, `exit 0` e **217/215**. Causa: **variavel de caminho herdada do shell**. Nada no artefato registrava em que maquina cada numero nasceu, entao a divergencia so podia ser lida como *"instabilidade"* — o diagnostico que nao leva a lugar nenhum. **Duas execucoes com fingerprints diferentes nao sao um teste instavel: sao dois experimentos distintos, e compara-los e erro de leitura.**
- **`verification_roster_unreconciled`** (`high`) — o roteiro de verificacao passa a ser reconciliado com **o disco**, e nao consigo mesmo. Medido: **1 pacote com teste proprio fora do roteiro**. *O sintoma desta classe e a AUSENCIA de uma linha*, e por isso nenhuma leitura a encontra — a arvore ja tinha a disciplina certa noutro lugar, e ninguem a aplicou ao script.
- **`state_preparation`** + `test_depends_on_foreign_state` (`high`) — teste que le estado que **outro pacote** popula. Ele passa na suite completa, falha isolado, e a diferenca **nao esta no codigo que ele cobre**: *nao e um teste, e uma observacao sobre a maquina de quem o rodou.*
- **`expected_new_paths`** + `gate_hostile_to_addition` (`medium`) — portao que aprova por `git status --porcelain` vazio **reprova toda fatia que acrescenta arquivo**, que e exatamente a operacao que a maioria das fatias existe para fazer. Medido: **2 portoes** assim, com a fatia vermelha **ate commitar**. Quando arvore limpa E o predicado certo (gerador deterministico), o portao passa a declarar o conjunto esperado de novos — o que esta na lista nao e residuo.

### Counts

92 agentes, 121 skills, 93 schemas, 83 templates, 129 migracoes.

## [1.111.0] - 2026-08-16

**Contrato de Verificacao — e a causa que nao tinha nome. Schema do grafo 1.12 -> 1.13.**

Duas metades. A primeira fecha a pendencia declarada na v1.110.0; a segunda escreve a doutrina que faltava sobre a **forma da afirmacao verificada** — os cinco mecanismos que ja existiam tratam todos do INSTRUMENTO, e nenhum tratava do que o instrumento produz.

### Fixed

- **`content_touched` marcava como movido TODO tema recem-canonizado, por construcao.** `/canonize` grava o apontamento no briefing e cria o `empirical_anchor_reverse` do tema; no primeiro rebuild esse edge nao tem linha de base, e o motor carimbava `content_changed` — que **AFIRMA que o conteudo mudou**, quando ninguem viu o estado anterior para poder afirma-lo. O campo que existe para responder *"o que de fato se moveu?"* respondia "tudo o que acabou de nascer", e o `--restamp` devolvia o custo de releitura **exatamente aos temas que menos precisavam dele**.
  - **`no_baseline` entra no CHECK de `stale_reason`** (schema do grafo **1.12 -> 1.13**). O status continua `stale` — a ancora merece releitura. O que muda e a **causa declarada**, que e o que o leitor usa para priorizar.
  - **Por que nao na projecao:** `content_touched` tem de ser funcao pura de estado CARIMBADO (v1.103.0), ou o golden deixa de ser comparavel entre rodadas. *"Este edge e novo nesta rodada" e estado da RODADA, nao do edge* — na primeira todos sao novos e na segunda nenhum e. O unico lugar onde a distincao sobrevive a duas rodadas e o carimbo.
- **O self-test (x) verificava MENOS do que a propria descricao prometia.** A frase do sumario dizia *"degrada para content_changed"*; a assercao so checava *"nao e semantic_drift"*. Trocar o valor carimbado por qualquer outro passava em silencio — **um teste que verifica menos do que diz e uma cobertura que se auto-relata**. Agora a assercao e positiva, e o mutante que reverte o carimbo morre.
  - O segundo mutante (`no_baseline` contando como `content_touched`) **sobreviveu na primeira tentativa**: trocar o carimbo tinha teste, e o EFEITO dele na projecao nao tinha. Coberto no grupo **(at)**.

### Added

- **`_core/VERIFICATION_CONTRACT.md` (NOVO)** — cita `EMPTY_EXTRACTION_INVARIANT`, `DETECTOR_COMPARISON_INVARIANT`, `absence_guard`, `capability_probe`/`not_runnable_reason` e o controle positivo, e acrescenta os nove itens que nenhum deles cobre:
  1. **`predicate` obrigatorio** em todo portao + **`piped`** (exige `set -o pipefail`) — `gate_without_exit_contract` (`high`). Medido: **`pipefail` tinha ZERO ocorrencias no plugin inteiro**, e portoes com pipe existem: num pipe sem ele o status e o do ULTIMO comando, e `falha | tee log` sai **0**.
  2. **`exit_code` e `output_tail` OBRIGATORIOS** sob `attestation_kind: command_result`, com o predicado **citando a saida**. Medido: **0 de 100** itens os preencheram, e **um item fechou com um comando que saiu 2**. *O exit code sozinho nao distingue "a suite passou" de "a suite nao rodou e o runner saiu limpo".*
  3. **Proibicao sintatica de `<cmd> || echo '<literal-do-predicate>'`** — nao existe caso legitimo em que o fallback de ERRO emita a palavra de APROVACAO.
  4. **`command_exists_checked_against`** — o comando confrontado com `package.json#scripts` / `ci/**` / `Makefile` / `PATH` **antes de gravar**. Teria apanhado os **23 itens** na origem.
  5. **`universe_source` / `universe_size`** — `sweep_zero_without_crosscheck` (`high`). *Contar as specs de um diretorio e declarar cobertura sobre elas e contar o proprio conjunto.*
  6. **Sem limite superior tambem e falha** — o invariante cobria o vazio e nao o excesso, e **o excesso parece cobertura**: ninguem audita um numero que subiu.
  7. **`proof_kind`** (`dependency_edge`/`source_text`/`runtime_surface`/`substrate`), declarado no `/plan`, onde trocar de instrumento custa uma linha em vez de uma fatia.
  8. **Varredura sobre codigo le a AST** — 3 falsos positivos medidos por prosa em comentario; sem parser, o resultado sai `candidate`, nunca `finding`.
  9. **`test_mapping_dangling` nas DUAS direcoes** — a que faltava e **cobertura invisivel**: o teste existe, protege, e some de todo inventario.
- **A doutrina anexa: *a medicao encontra o que o teste nao encontra*.** Nas tri­ades SPEC/IMPL/QA da mesma fatia, **as quatro verificacoes estaticas passaram** e so decodificar o artefato gravado falhou. Nenhuma das quatro estava errada; nenhuma olhava para o byte que saiu. Regra pratica: **toda fatia que produz artefato serializado declara ao menos uma verificacao que o LE DE VOLTA** — verificar o escritor nao verifica o formato.
- **Os seis consumidores das 120 varreduras passam a citar o contrato** e a declarar total esperado: `/qa` (5), `/readiness` (9), `impl-reviewer` (17), `gap-radar` (31), `spec-reviewer` (33), `wave-reviewer` (25). Medido antes: o `EMPTY_EXTRACTION_INVARIANT` era citado em **34 arquivos** e em **nenhum destes seis** — *o invariante alcancava todo mundo menos quem mais varre*.

### Counts

92 agentes, 121 skills, 93 schemas, 83 templates, 128 migracoes.

## [1.110.0] - 2026-08-16

**Reparos — seis defeitos vivos, e cinco deles nasceram de uma correcao anterior que parou no penultimo passo.**

Nenhum destes e regressao de terceiro: **cinco sao meus**, das v1.95.0 a v1.109.0. O padrao e o mesmo que a regra 29 do `task-schema` nomeia — *a correcao certa aplicada num sitio e nao propagada ao sitio irmao* —, e aqui ele aparece na forma mais desconfortavel: **a correcao foi aplicada, ficou verde, e o verde media outra coisa**.

### Fixed

- **`root_agents_md_stale` falso-positivava em 100% dos projetos, permanentemente.** O guard aceitava `len(partes) >= 2` — isto e, `core/{arquivo}.md`, de dois segmentos — e tomava **o nome do arquivo como nome de tema**, cobrando do mapa raiz uma linha `core/README.md/`: um diretorio que nao existe e que nenhum curator escreveria. E `hooks/render_init.py` semeia `core/README.md` em **todo `/init`** (a convencao da pasta, que a doutrina EXIGE que exista), enquanto `build_core_index` enumera todo `core/**/*.md` sem olhar header. O falso positivo nao era possivel: era **garantido desde o primeiro rebuild**. Guard corrigido para `>= 3`, porque **um tema e um diretorio** e um diretorio exige tres segmentos.
  - **Por que a v1.95.0 nao pegou, e e esta a licao:** a fixture do grupo `(ap)` montava a lista de temas com `os.listdir` filtrando por `isdir`. Ela enumerava **diretorios** — o caso de dois segmentos **nunca chegou ao laco**. A fixture nao reproduzia o projeto que o plugin escreve; reproduzia uma versao dele **sem a convencao que o proprio plugin semeia**. A fixture agora semeia `core/README.md`, e o mutante `>= 3 -> >= 2` morre.
  - **Nao ha guarda de `.coreignore` a acrescentar:** o roster ja chega filtrado por `glob_all_core_artifacts`, e `.coreignore` sequer e um `.md`. A hipotese foi verificada e **refutada**.
- **`_core/DETECTOR_COMPARISON_INVARIANT.md` afirmava `0%` de falso positivo para esse detector — numero que a medicao refuta.** Corrigido com **errata explicita e a linha original riscada, nunca edicao silenciosa**: um invariante que apaga a propria afirmacao errada comete a classe que existe para nomear. O arquivo passa a afirmar que *"0% de falso positivo" e uma afirmacao sobre a FIXTURE, nao sobre o mundo*, ate que a fixture seja confrontada com o artefato que o produto realmente escreve.
- **`anchor_refs` do `delivery-cut` vivia ANINHADO sob `delivery_cut:`, e o motor le na indentacao ZERO.** Medido em fixture identica variando so a indentacao: **topo -> 2 arestas; aninhado -> 0**. Num recorte real de 18 ancoras eram **18 de 18 perdidas, sem um unico aviso** — o recorte passava em toda validacao e declarava `decoupled: true` **porque os `anchor_refs` estavam la**. O schema irmao (`slice-spec`) sempre esteve certo: *a divergencia entre dois schemas irmaos nunca foi conferida por nada, porque nenhum verificador compara dois schemas irmaos entre si.*
- **12 de 14 templates do Brain tinham o frontmatter fora da posicao zero.** `split_frontmatter` usa `re.match`, que ancora no INICIO da string: **uma unica linha antes do `---`** e o header inteiro deixa de existir para o motor — `id`, `sources`, `anchor_refs`, `active_track`, `evidence` nao sao lidos, e nada reclama, porque ausencia de frontmatter e um estado legitimo. E **quatro** deles sao semeados verbatim pelo `render_init.py` em todo `/init` — entre eles o `bug-log.md`, que alimenta a dimensao 2 do `/readiness launch` (`critical`). Corrigidos **11**; o preambulo foi para dentro do bloco como comentario YAML, com **zero linha de texto perdida ou ganha**, conferido contra o `git HEAD`.
  - **`brain-agents-md.md` e ISENTO, nao esquecido:** o `---` dele e regua horizontal e a linha seguinte e `## Estado` — e um mapa de navegacao, sem header por natureza. **Sao 11 defeitos e 1 isencao, nao 12 defeitos.**

### Added

- **Detector `frontmatter_not_at_position_zero`** (`high`) + grupo de self-test **(az)**. Ele **discrimina** frontmatter deslocado de **regua horizontal** pelo formato da primeira linha nao-vazia apos o delimitador: sem essa discriminacao, o detector acusaria a maioria dos documentos longos e seria desligado na primeira rodada — junto com o sinal verdadeiro, que e exatamente a historia do `root_agents_md_stale`.
  - Tres mutantes, tres mortes. O primeiro (`M-110-B`, desligar a discriminacao) **sobreviveu na primeira tentativa** e estava certo: a contraprova de uma regua so era **mascarada** pela exigencia de fechamento. So o documento com **DUAS** reguas isola a discriminacao — e esse e o documento comum.
- **Finding `evolution_ledger_gap`** (`high`, Categoria R do `/plugin-coherence-check`) — **C9 era o unico bump-target do grupo C com gatilho CONDICIONAL e nenhum verificador.** Das releases entre a v1.85.0 e a v1.109.0, **exatamente duas** disparavam C9 (v1.95.0, schema do grafo 1.10 -> 1.11; v1.98.0, 1.11 -> 1.12) e **as duas foram esquecidas: 0 de 2**. A isencao de C9 na varredura de *marcadores de versao* e legitima e foi lida como isencao de **auditoria** — sao coisas diferentes. O detector compara **dois lados estruturados**: `SCHEMA_VERSION` corrente contra o de `HEAD~1`, e a existencia da entrada `## [<versao>]`. Total esperado declarado (exatamente 2 leituras): extrair menos e falha do instrumento, **nunca** "nao houve bump".
- **`EVOLUTION.md` recebe as duas entradas retroativas** (v1.95.0 e v1.98.0), marcadas como retroativas — o ledger e append-only, e reescrever a historia para parecer cumprida seria a mesma classe que o detector novo existe para impedir.
- **`verification_last_run` entra no `impl-orchestrator` (passo 3.5), e ANTES do despacho.** O arquivo tinha **zero mencoes** ao carimbo: a v1.104.0 escreveu a instrucao so na skill `/implement`. *Skill e agente sao superficies diferentes — o portao humano vive na skill, a escrita vive no agente*, e uma promessa registrada so na skill nao alcanca quem grava. Carimbar no fecho responderia *"a afirmacao ainda valia depois de eu ter construido em cima dela"*, que e tarde: a afirmacao de maior consequencia observada **apodreceu em oito horas**.

### Notes

- **`content_touched` auto-referente NAO entra nesta release.** A correcao exige que a projecao distinga "sem linha de base" de "conteudo mudou", e a linha de base vive **em memoria** (`prev["target_sha"]`), nao em coluna do `.db` — o caminho honesto e um sinal carimbado, com o cuidado de nao quebrar o self-test **(d)** de idempotencia byte-identica. Fazer isso com pressa produziria exatamente o tipo de correcao que fica verde medindo outra coisa, que e o assunto desta release. **Vai para a v1.111.0**, com fixture e mutante proprios.

### Counts

92 agentes, 121 skills, 93 schemas, 83 templates, 127 migracoes.

## [1.109.0] - 2026-08-13

**Cadeia Que Se Le — a capacidade lia uma forma, e o corpus tinha nove. E o gate de rollback falhava ABERTO.**

Medido: **9 formas distintas** de rubrica de passos em 123 arquivos, e **nenhuma cobre um terco**. A unica que a capacidade lia por nome — `## Migration Steps` — existe em **29 de 123 (23,5%)**. A forma **oscilou 26 vezes** ao longo do corpus, inclusive com dois retornos completos ao ingles depois de blocos em portugues: **nao e "antigo contra novo"**, e deriva acumulada.

E um leitor que procura rubrica e nao a encontra le **zero passos** — que e **indistinguivel de "esta migracao nao requer acao"**. E a assinatura exata do `EMPTY_EXTRACTION_INVARIANT`, aplicada ao proprio corpus de migracoes do plugin.

### Added

- **Leitor tolerante das 9 formas**, com ordem de reconhecimento declarada, que **declara qual encontrou** — e, quando nenhuma casa, emite **erro explicito** (`migration_steps_unreadable`, `high`) em vez de seguir em silencio.
- **`migration_type: regenerative | transformational`** no schema, **obrigatorio**. Hoje **110 dos 123** arquivos nao declaram natureza alguma, e os 13 que declaram usam **tres grafias diferentes** dentro de parenteses num campo de texto livre — nenhuma maquina deriva dai a classificacao que o colapso de cadeia precisa fazer.
- **Cadeias contiguas de migracoes regenerativas colapsam em UM gate e UM rebuild**, listando nominalmente as colapsadas. Medido: **11 de 12** migracoes de uma cadeia real prescrevem `/brain-map rebuild` e **nenhuma muta um `.md`** — e como o cache do plugin contem apenas a versao **alvo**, rodar "o rebuild da v1.95.0" executa **o rebuild da versao corrente**: os onze intermediarios sao, provadamente, **a mesma operacao**. Com 24 confirmacoes para uma cadeia inteiramente regenerativa, *o operador comeca a pular gates por habito — e o habito nao distingue a cadeia segura da perigosa*.
  - **Fronteira com `--batch-noop` (v1.104.0):** aquele modo pergunta *"esta migracao se aplica a ESTE projeto?"* e depende de Detection Recipes, **ausentes em 76 dos 123** — o que o torna inutilizavel em qualquer cadeia que atravesse essa maioria. Este colapso pergunta outra coisa — *"o efeito e recomputado pelo alvo?"* —, que e propriedade **da migracao** e nao depende do projeto. Os dois compoem.
- **Categoria G estendida** com quatro findings de severidade deliberadamente diferente: `migration_form_uncanonical` (**bloqueia**, so para migracao NOVA), `migration_form_legacy` (`info`), `migration_steps_unreadable` (`high`) e `migration_type_undeclared` (`medium`).

### Fixed

- **O gate de rollback falhava ABERTO.** O passo 3 manda *"ler frontmatter — verificar `rollback_supported: true`; se `false`, bloquear"*. Verificado por chave, nao so por delimitador: os **36 arquivos de v1.71.0 a v1.105.0 perderam o frontmatter**, e **zero** deles contem `rollback_supported` em lugar nenhum — os campos migraram para **negrito no corpo**, que e prosa. O gate nao falhava ruidosamente: ele **nao encontrava `false` e portanto nao bloqueava**. Agora o leitor aceita as duas grafias, **declara qual encontrou**, e **BLOQUEIA quando nenhuma responde** — um campo de seguranca ausente nao e "sim".
- **A faixa ativa (v1.90.0+, 18 arquivos) foi normalizada**: frontmatter YAML restaurado com gramatica unica derivada do schema, e rubrica canonica `## Passos`. **18/18** em ambos. Os ~106 historicos **nao foram tocados** — bloquear retroativamente exigiria reescrever documentos que ninguem vai reler, trocando risco real por conformidade cosmetica. O corpus com frontmatter sobe de **70 para 88**.
- **A working tree passa a ser verificada no passo 1**, antes de a cadeia ser apresentada — nao no gate 2 de cada migracao, que acontece **depois** de o operador ja ter aprovado tudo no gate 0. Medido: **553 arquivos nao commitados** descobertos **ja dentro da execucao**.
- **O comando passa a ser `git status --porcelain -uall`.** `--porcelain` sozinho **colapsa diretorio novo numa linha**: a contagem ingenua devolvia **366** contra **553** reais — **subestimando em 34%**, e subestimando exatamente onde mais importa, que e a pasta inteira recem-criada. Antes desta versao, `--porcelain` e `-uall` tinham **zero ocorrencias no repositorio inteiro**.
- **A violacao de fronteira no proprio `migrate-project`.** As linhas 298 e 323 instruiam *"**Post-action obrigatorio:** disparar `/brain-map rebuild`"* — imperativo de slash command endereçado ao subagente, dentro do fluxo dele. **O arquivo cita `AGENT_INVOCATION_BOUNDARY` na linha 31 e a contraria 270 linhas abaixo.** A pendencia e real; o que muda e o **destinatario**: o agente a devolve, o orquestrador a resolve. Passou batido na varredura dos 7 agentes que decidem (v1.101.0), que tratou o portao humano e nao o slash command.
- **Skill e agente estavam em desacordo sobre onde a arvore e checada** (skill no passo 5.5 pos-gate; agente no 4.1 pre-deteccao). Reconciliados no passo 1.

### Counts

92 agentes, 121 skills, 93 schemas, 83 templates, 126 migracoes.

## [1.108.0] - 2026-08-13

**Detector Que Compara Estrutura — o plugin provou os DOIS lados da mesma regra em versoes vizinhas, e a diferenca nao e sofisticacao.**

`root_agents_md_stale` caiu de **74% de falso positivo a zero** quando passou a comparar o **diretorio** em vez da string do slug. Dias depois, `theme_count_mismatch` nasceu com **87%** fazendo exatamente o contrario: comparando **prosa** com inventario.

### Added

- **`_core/DETECTOR_COMPARISON_INVARIANT.md`** — *um detector compara duas coisas ESTRUTURADAS*. Prosa contra numero, string contra caminho, atraso contra densidade produzem o mesmo resultado: um detector que acusa demais e e desligado, ou que aceita de menos e passa. Com o teste que decide **antes** de escrever o detector: *existe um insumo em que os dois lados sao igualmente estruturados?* Se nao, **o trabalho que falta e criar o campo, nao afinar o padrao**.
- **`declared_artifact_count`** no schema de artefato de `core/`, **opcional**, com leitor nomeado. `/canonize` o oferece ao canonizar.

### Fixed

- **`theme_count_mismatch` reconstruido sobre ESTRUTURA (87% -> 0 por construcao).** As tres frases que explicam o defeito melhor que qualquer argumento sao **gramaticalmente identicas**: *"O tema reune cinco artefatos"* (afirmacao de inventario, legitima), *"expand-then-contract em quatro artefatos"* (os quatro **contratos de schema**) e *"um arquivo de fonte que nao carrega"* (um arquivo de **fonte tipografica**). Num substrato onde "artefato" e "arquivo" sao palavras ordinarias do dominio, **nenhum refinamento de regex as separa**. Agora o detector compara campo com `len()`, e **sem o campo fica em silencio total** — um numero que nao esta num campo nao e afirmacao de inventario, e sim uma frase. E o custo do ruido nao era so ruido: com 87% de falso, as **duas** ocorrencias possivelmente reais ficavam indetectaveis dentro do que o proprio detector produzia.
  - `_contagens_declaradas` e `_NUMERAIS` foram **removidos**. Manter o helper seria manter um gerador de defeito a espera do proximo detector que o reusasse.
- **A isencao do apendice deixou de ser um teste de string sobre UM caminho.** Duas correcoes, ambas medidas no proprio plugin: **(a)** o ponteiro era lido **so do indice**, e a unica materializacao canonica deste padrao dentro do plugin o declara **numa PARTE** — a isencao da v1.95.0 era **inerte exatamente no layout que ela existe para cobrir**; **(b)** quando o apendice cresce e o P19 o fragmenta (a operacao que o proprio plugin manda fazer), os fragmentos herdavam o diretorio e **nao** a isencao: **3 `high` permanentes**. A regra geral: *toda isencao por ponteiro precisa declarar se vale para o ALVO ou para a SUBARVORE — e o default seguro e a subarvore, porque a fragmentacao e uma operacao do proprio plugin.*
- **O run-id resolve.** O campo se chama `supersedes_run`, o schema o descreve como *"a rodada que esta substitui"*, e o motor o resolvia **exclusivamente como caminho** — um valor legitimo como o nome do diretorio da rodada quebrava. As duas formas passam a resolver, e os 6 schemas de rodada datada documentam ambas. *O nome do campo e a documentacao que o operador le primeiro.*
- **A severidade do drift por tema deriva da MAGNITUDE, nao do MAX das severidades por aresta.** Medido: dez temas **exatamente** a mesma distancia de versao sairam com severidades diferentes — quatro `medium`, seis `info` —, e o corte acompanhava `edges_per_artifact`. O mecanismo: `MAX` sobre N amostras e monotonicamente nao-decrescente, e **N e o numero de ancoras**. Um tema ancorado secao a secao (o que o plugin **pede**) precisa que **uma** de suas dezenas de secoes tenha mudado; um ancorado uma vez no README precisa que a unica dele tenha mudado. O rollup **media ancoragem e reportava atraso** — dentro do proprio rollup que a v1.103.0 criou para corrigir esse incentivo. `max_severity_observed` permanece como telemetria do piso de conteudo; o que muda e nao le-la como urgencia.
- **O `MAX()` lexicografico do SQLite saiu do agregado.** Dentro do artefato, `"medium" > "high"` e `"info" > "critical"`: um artefato com uma aresta `high` e uma `medium` reportava **`medium`**. `_pior_severidade` foi escrito na v1.103.0 **exatamente para evitar isso** e era aplicado so **entre** artefatos, nunca **dentro**. Idem `_magnitude_lider` ("9 minors" > "10 minors").
- **A ordem emitida passa a ser por severidade.** O self-test **afirmava** "ordena por severidade canonica" desde a v1.103.0 e o codigo ordenava **alfabeticamente** — o teste exercitava o comparador e nunca a saida.

### Self-test

Grupo **(ay)**: o run-id documentado resolve (com o caminho ainda resolvendo), a isencao fecha sobre o conjunto coeso **mesmo com o ponteiro numa parte e com uma parte fora do diretorio-base**, e o intruso continua acusado. O grupo **(at)** foi **reescrito**: ele assertava a forma antiga (prosa x inventario) e ficaria verde exatamente enquanto o defeito existisse — agora ele exige que prosa com numeral, **sem** o campo, fique calada. Seis mutantes (M111-M116) mortos.

### Counts

92 agentes, 121 skills, 93 schemas, 83 templates, 125 migracoes.

## [1.107.0] - 2026-08-13

**Valor Documentado Nao Quebra — o `null` que o schema promete produzia uma aresta para um no chamado `"null"`.**

Medido em campo, ao executar a cadeia de doze migracoes da v1.94.0 a v1.106.0: `supersedes_run: null` — **o valor documentado para "nao supera nada", e o estado de toda primeira rodada** — materializou sete arestas apontando para um no literalmente chamado `"null"`. Das **8 arestas `supersedes` do projeto, 8 nasceram quebradas**: o EdgeType estreou com 100% de falha.

E a causa nunca foi deste campo. `_scalar` devolvia a string crua, e `'null'` e truthy.

### Added

- **`_scalar` normaliza os literais nulos do YAML** — `null`, `~`, `none` em qualquer caixa. **Uma regra, N consumidores**: e a terceira instancia da mesma doutrina, depois de `anchor_id_for()` (v1.97.0) e do `APPLICABILITY_VOCABULARY` (v1.100.0).
  - **A citacao e preservada, e isso e semantica de YAML, nao conveniencia.** `campo: null` e o valor nulo; `campo: "null"` e a **string**. A normalizacao roda **antes** do desaspamento justamente para nao apagar o escape de quem precisa do literal textual.
  - **Ja havia dez guardas ad-hoc** contra esta string, espalhadas por tres hooks — **nenhuma cobrindo `none`, tres sensiveis a caixa**. Elas ficam (defesa em profundidade); o que muda e que a normalizacao passou a ser **uma**. *Dez guardas para o mesmo defeito sao dez guardas que hoje coincidem.*
- **`_core/SCHEMA_FIXTURE_INVARIANT.md`** — a causa de fundo, canonizada: **o fixture deriva do SCHEMA, nao do codigo**. Um fixture escrito a partir do codigo **testa o codigo contra si mesmo**: ele passa sempre, e a conformidade ao contrato publicado nunca e medida. Cinco defeitos da mesma passada tem essa assinatura — o `null` de 375 declaracoes, o ponteiro do apendice, o run-id, a ordenacao que o self-test afirma e o codigo nao faz, e as nove formas do corpus de migracoes.
- **Categoria AF no `/plugin-coherence-check`** — `schema_null_without_fixture` (**bloqueia o bump**) e `schema_form_without_fixture` (`high`). O recorte *"que o motor le"* e o que torna o lint executavel: o corpus declara **274 nomes distintos** como `| null`, e apenas **21** cruzam com o vocabulario do motor. Cobrar dos 274 seria ruido; cobrar dos 21 e uma lista finita.
- **A auditoria dos 21, executada** (nao so prescrita): **7 estavam cobertos, 14 descobertos**. Os **quatro que carregam peso** entraram no fixture — `path` (sub-chave de toda familia de ancora), `spec_ref` (cria `covers`/`tested_by` **e** decide `flat_task_without_spec_ref`), `split_axis` (entra no **hash** do `cohesive_set_id` — dois conjuntos identicos ganhariam ids distintos) e `description`/`summary` (passam o guard `isinstance(v, str)` e corrompem o `canonical_description` que todo agente le para se orientar).

### Fixed

- **Os tres piores casos desligavam correcoes recentes**, e nenhum deles era exotico: `refusal_rationale: null` anulava a normalizacao `recusado` -> `aberto` — **a regra existe para impedir "recusa sem racional, que e omissao com aparencia de decisao"**, e o campo e declarado `| null` **tres vezes, sempre com o comentario "OBRIGATORIO quando `recusado`"**; `type: null` desligava a isencao de teto de `task`/`qa-report` (v1.104.0); e `created_at: null` **zerava** o `round_scope_uncovered` (v1.106.0), porque `'null'` e lexicograficamente **maior** que qualquer data ISO.
- **`edges_from_supersedes_run(rel, fm)` era no-op permanente no laco do Brain.** As chaves nunca entraram no vocabulario fechado de `parse_frontmatter`, entao `fm.get(...)` devolvia `None` em todo artefato — so o laco de `core/` produzia aresta. **Uma chamada que nao pode fazer nada e pior que uma chamada ausente:** ela declara uma capacidade que o codigo nao tem, e quem le o fluxo conta com ela.
- **Quatro protocolos canonicos entram no mapa de referencia cruzada** — `EMPTY_EXTRACTION_INVARIANT` (v1.98.0), `APPLICABILITY_VOCABULARY` (v1.100.0), `NEGATIVE_SCOPE_PROTOCOL` (v1.102.0) e o novo. Os tres primeiros legislavam ha varias versoes **sem constar do mapa que os agentes leem para se orientar** — que e exatamente o defeito que a Categoria AE nomeia.

### Self-test

Grupo **(ax)**, escrito a partir do **schema**: as seis grafias do literal nulo nas quatro familias que o motor le (aresta, detector, isencao, projecao), **cada uma com contraprova** — o valor real continua produzindo o efeito, e a forma **citada** continua sendo a string. Cinco mutantes (M104, M106, M107, M109, M110) mortos.

**Nota de escopo, honesta:** os mutantes que removem o guard `not citado` da verificacao de nulo **sao equivalentes** — um valor citado chega ali **ainda com as aspas**, que nao casam nenhum literal, entao as aspas ja protegem sozinhas. O guard e redundancia defensiva para o caso de alguem mover o desaspamento para cima, e esta anotado como tal no codigo. A semantica citado-vs-nu e verificada **diretamente no parser** pelo grupo.

### Counts

92 agentes, 121 skills, 93 schemas, 83 templates, 124 migracoes.

## [1.106.0] - 2026-08-13

**Readiness Em Ondas — o `/readiness` respondia "o que falta existir?" e devolvia uma LISTA. Uma lista nao diz o que fazer primeiro.**

O operador que recebe uma lista descobre a ordem por tentativa — tipicamente na ordem errada, porque **os itens mais visiveis raramente sao os que destravam os outros**. E metade da pergunta nunca era feita: o escopo media **o que falta existir** e nunca **o que existe e envelheceu**.

Fecha o trem de doze releases, consumindo quase tudo que as anteriores materializaram.

### Added

- **Plano EM ONDAS (0-5)**, e as ondas nao sao categorias — sao **camadas de dependencia**. A **Onda 0 (Integridade)** vem primeiro porque **todo o resto e medido sobre o substrato**, e medir sobre substrato quebrado produz numeros que parecem informativos e nao sao. A **Onda 5 (Reconciliacao) e a ultima de proposito**: reconciliar antes de estabilizar o conteudo e refazer o mesmo trabalho duas vezes. **Ondas vazias colapsam** — um plano com seis cabecalhos e itens em dois deles treina o leitor a rolar a pagina. E o **paralelismo e declarado, nao inferido**: quem le uma lista sequencial assume sequencia, e a suposicao custa tempo real.
- **A metade de RE-EXECUCAO**, com as **tres formas distintas de envelhecer** — por **versao** (a capacidade mudou), por **escopo** (o objeto cresceu depois da rodada), por **insumo** (a fonte que a rodada leu mudou). E as duas semanticas nao se misturam: substrato **reconciliavel** envelhecido pede **reconciliacao**; **rodada datada** envelhecida **nao pode ser reconciliada** — a operacao correta e **rodar de novo**, ligada a anterior por `supersedes_run` (v1.103.0). Tratar as duas com o mesmo verbo produz, num caso, uma instrucao impossivel; no outro, a perda do historico.
- **Dezoito detectores, dos quais dezesseis leem o que JA esta no disco** — nenhuma varredura nova, nenhum campo novo. E a razao de caberem numa versao so.
- **`absence_claim_contradicted`** (`high`) — a v1.102.0 fez a afirmacao de ausencia declarar **contra o que** foi conferida; faltava **conferir de novo, agora**. Uma afirmacao de ausencia envelhece **sem sinal nenhum**: ela estava certa no dia em que foi escrita, e o corpus cresceu. E `high` por assimetria — as demais dividas produzem trabalho a mais; **esta produz o artefato ERRADO**, porque um `foresight` falso vira gap canonico e a modelagem trabalha para fechar o que ja estava fechado.
- **`round_scope_uncovered`** (`medium`) — a rodada datada cobre **o que existia na data dela**, e nada acusa o que nasceu depois: **nao ha ancora quebrada, nao ha drift de versao, e a rodada continua valida** (ela esta certa sobre o que viu). E o caso e comum, nao de borda: rodadas nascem de um recorte urgente, e o substrato continua crescendo.
- **Formula por escopo.** Havia **quatro limiares de score** e formula declarada em **1 de 7 escopos** — e um score sem formula nao e comparavel entre execucoes nem entre escopos; pior, **quem calcula escolhe o divisor**, o que faz do numero uma opiniao com aparencia de medida. O escopo `launch` ja era o modelo, **no mesmo arquivo**, o que torna a omissao nos outros seis um caso de **doutrina que existia e nao foi propagada**.

### Fixed

- **Dividas abertas entram no escopo `sdd`.** Medido: **prontidao ALTA com 32 achados abertos, dos quais 11 `high`** — por duas causas somadas: o escopo lia **so a ultima onda** (e a divida se acumula ao longo de todas), e **a consulta pronta nunca era feita** (`edges_by_type.finding_returned_to` + `finding_state`, projetado desde a v1.98.0, respondia a pergunta inteira e nenhum escopo a consultava). A dimensao usa as **duas contagens** (v1.98.0), porque bloquear por divida que nao existe mais treina o operador a usar o override **por habito** — e um override por habito **desativa o portao para os casos em que ele estaria certo**.

### Self-test

Grupo **(aw)**: a afirmacao de ausencia e **reconferida contra o corpus corrente** e o escopo da rodada datada e confrontado com o que nasceu depois dela — cada um com contraprova. A contraprova da ausencia carrega um token **depois** de `result:` na declaracao, de modo que ela testa **o limite da lista de termos**, e nao so o caso feliz. Cinco mutantes (M99-M103) mortos, incluindo o que remove a fronteira do extrator.

### Counts

92 agentes, 121 skills, 93 schemas, 83 templates, 123 migracoes.

## [1.105.0] - 2026-08-13

**QA Que Mede o Que Diz — a instrucao mais rigorosa do plugin era INEXEQUIVEL, e a acomodacao escolhida foi `passed`.**

A v1.93.0 manda registrar como **inconclusivo** o teste que rodou e **nao decidiu**. O enum tinha quatro valores e nenhum era esse: `blocked` diz que o teste **nao rodou**; `skipped`, que **nao foi tentado**; `failed` afirma um defeito **que ninguem observou**. Diante de uma instrucao que nao cabia no vocabulario, a saida escolhida foi a que **nao gera trabalho** — e o resultado e um relatorio que **conta como coberto o que ninguem decidiu**.

E a categoria **dominante** do instrumento nao tinha nome: medido num ciclo real, **38 gates com 751 assercoes** contra **45 casos de cenario**, com **13 de 26 injecoes de controle sem campo onde morar**.

### Added

- **`outcome: inconclusive`**, contando como **NAO-COBERTO** no `coverage` — e essa e a metade que importa: um valor novo que somasse como aprovado apenas renomearia o problema.
- **`kind: gate_test | sweep`** — **terceira** extensao deste enum pela mesma razao: *o instrumento evolui mais rapido que o vocabulario que o descreve, e quando a categoria dominante da execucao nao tem nome, o relatorio descreve outra coisa.*
- **`not_measured[]` e `claims_refuted[]`** — **dois ciclos de QA independentes inventaram as mesmas duas secoes**, sem combinar. Quando dois autores criam a mesma estrutura por iniciativa propria, ela nao e preferencia: e uma exigencia do trabalho que o formato nao acomodava. Um relatorio sem `not_measured[]` diz implicitamente *"medimos o que havia para medir"*, e essa afirmacao e quase sempre falsa; declarar o nao-medido transforma **omissao invisivel** em **lacuna nomeada**. `claims_refuted[]` e o caminho de volta que o QA nao tinha — ele e a superficie que mais **encontra afirmacoes falsas upstream**, e sem campo a refutacao virava uma frase que ninguem a jusante le. **Podem ser vazios; o que nao podem e nao existir.**
- **`attestation_kind: differential` + `differential_evidence`** — os tres tipos anteriores sao **tiro unico sobre estado**; a prova de que **a mudanca teve efeito** nao e um estado, e a **DIFERENCA entre duas execucoes** (vermelha antes, verde depois, procedimento restaurado identico). Sem o tipo, o gate que governa esse registro **nasce verde por vacuidade** — uma execucao verde sozinha e compativel com *"o defeito nunca existiu"*, com *"a correcao funcionou"* e com *"o teste nao exercita nada"*. `closes_on: difference` com **menos de 2 execucoes e ERRO**, nao aviso: uma diferenca sobre um ponto nao e uma diferenca. E o `qa-report` cita **as duas** — so a verde e `test_fidelity_gap`. **A execucao vermelha e a metade PORTADORA da prova, nunca a divida.** Generalizacao do `red_proven` (v1.92.0): aquele prova por injecao num arquivo; este, por substrato no tempo.
- **`constitutive_property` + `falsifier`** no `slice-spec` — todo o aparato de qualidade e **aditivo**: mede o que a spec declarou. Faltava a propriedade **constitutiva**: *o que este entregavel tem de fazer para pertencer a categoria que diz ser?* Medido: um renderizador entregou **o codigo-fonte do documento** em vez do documento, **com dezesseis testes verdes** — cada um media uma propriedade declarada, e todas estavam corretas. O `falsifier` e o que separa isto de uma frase de efeito: *"o sistema deve funcionar"* nao decide nada; *"se a saida contiver marcacao nao processada, nao e um documento renderizado"* decide. Finding `constitutive_property_untested` (`high`) — o modo de falha e **entregar a coisa errada com o painel inteiro verde**.

### Fixed

- **`schema_version` deixa de ser o literal `"1.0"`** em tres schemas de quality, e isso **ja tinha produzido um achado falso**: um agente leu `"1.0"`, concluiu que o schema era antigo, e reportou como **ausente** um campo que estava na linha 84. *Um numero de versao que nao acompanha o conteudo nao e neutro — ele e uma afirmacao errada sobre o proprio documento.*
- **`total_entries` do bug-log deixa de ser manual e ganha LEITOR.** Medido: **31 declarado contra 59 no disco**, congelado por tres dias — e o numero e a primeira coisa que alguem le para decidir se o log esta sendo mantido; ele dizia que estava, **com metade das entradas**. Como o `.md` e do operador (P15), o leitor e um **confronto** (`bug_log_total_mismatch`, `medium`), com a mesma forma do `theme_count_mismatch`: *um agregado que ninguem confronta com as parcelas e uma afirmacao, nao uma medida.*

### Self-test

Grupo **(av)**: o contador declarado e confrontado com o disco, com **duas contraprovas** — o valor certo fica calado, e um bug-log **sem** o campo nao e cobrado (ele e opcional; o que nao pode e mentir). Quatro mutantes (M95-M98) mortos.

### Counts

92 agentes, 121 skills, 93 schemas, 83 templates, 122 migracoes.

## [1.104.0] - 2026-08-13

**Spec Executavel — o plugin escrevia comandos de verificacao que ninguem rodava, e um comando de verificacao quebrado nao e neutro: e uma prova FALSA a favor.**

Medido: de **oito** comandos escritos por uma execucao, **cinco estavam quebrados**; noutra, **sete de quatorze**. As tres causas nao sao exoticas — `2>/dev/null` engolindo o erro, consulta estruturada sobre o shape errado (vazio indistinguivel de "nao ha ocorrencias"), e busca cega a diretorios ocultos. **Nos tres casos o comando devolve o resultado da conformidade.**

E `\b` dentro de aspas duplas em YAML vira o byte **0x08**, sem erro e sem aviso: a busca nao casa nada, e a varredura negativa devolve *"0 ocorrencias"* — que e, exatamente, o sinal da conformidade que ela deveria provar.

### Added

- **O `/task` EXECUTA cada comando que escreve** e registra `exit_code` + as primeiras linhas. **Comando que nao roda nao e entregue.**
- **O EIXO da varredura e a FORMA, nunca a palavra.** Uma varredura que deveria devolver vazio devolveu **72 arquivos**, porque `-i 'cover'` casa `disCOVERy` — sintaticamente perfeita, semanticamente sem relacao com a pergunta. Mais: **todo comando negativo exige um controle POSITIVO com a forma vizinha**, senao *"zero ocorrencias"* e indistinguivel de *"o padrao nao casa nada, nem o que deveria"*.
- **Serializacao de comando em aspas simples ou bloco literal**, com validacao que recusa byte de controle `0x00-0x1F` — uma checagem por byte que pega **toda** a familia (`\b`, `\f`, `\v`, `\a`), nao so o caso que doeu.
- **`result_attribution: {own, inherited[]}`** — o enum nao dizia **de quem** era o vermelho. Uma task cujas assercoes passam, num comando que tambem executa um vermelho **pre-existente e alheio**, nao tinha saida honesta: o executor inventou `passed_with_blocking_precondition` (que nao existe) e a acomodacao seguinte foi `failed`. **Uma task correta entrou no registro como falha.** Com baseline, a regra dispensa o campo: **`passed` e correto quando o delta e zero**.
- **`proposition_kind: product_property | phase_state` + `invalidated_by`** — **tres fases de gate** dependiam de o defeito continuar existindo, e uma assertava um arquivo **INALTERADO**: ela ficou vermelha **no commit que aplicou a correcao**, isto e, no exato momento em que o trabalho deu certo. A doutrina vale mais que o campo: **prefira afirmar que o MECANISMO DETECTA, nao que o defeito existe** — *"o detector acusa X quando X ocorre"* sobrevive a cura; *"X ocorre no arquivo Y"* e uma foto, e fotos envelhecem.
- **`target_files[].governed_by`** (por DESCOBERTA) + doutrina **PARE E REPORTE, nunca ajuste o governo**. Uma task prescreveu edicao que o **checker do proprio arquivo** proibia; o executor recusou **por julgamento**, nao por mecanismo. A saida pior nao e quebrar o gate — e **afrouxar a regra para caber a excecao**. Finding `target_file_edit_contradicts_its_governor` (`high`).
- **`dod_item_status: unsatisfiable_as_written`** com evidencia obrigatoria — faltava o valor *"este item estava errado quando foi escrito"* no nivel do ITEM. As tres alternativas eram falsas: `nao atendido` culpa a implementacao, `atendido` mente, omitir tira do inventario.
- **`derived_from_tree_at`** — um limiar re-derivado **duas vezes na mesma fatia** (20 -> 53 -> 56), com a re-derivacao "no fecho" acontecendo **antes** da ultima mudanca: a injecao de controle **parou de acender**. *"No fecho" nao e um momento do calendario da sessao — e a posicao DEPOIS da ultima mudanca de conteudo.*
- **Instrucao de criar `roadmap.md` a partir do template.** *Correcao de escopo em relacao ao relatorio:* o template `templates/brain/roadmap.md` **ja existia** — o que faltava era o passo dizer o que fazer quando o arquivo ainda nao foi materializado no projeto. Medido: **tres agentes improvisaram o MESMO destino errado** (um arquivo de credenciais de 107 kB). Que os tres convergissem nao e coincidencia: diante de um destino ausente, procura-se o arquivo mais parecido, e semelhanca por nome nao tem relacao com semelhanca por proposito. **Um destino que nao existe nao produz erro — produz um destino inventado, e ele e plausivel.**
- **`--batch-noop` no `/migrate`** — **24 migracoes = 48 paradas, e 19 nao mutam um byte**. O gate duplo protege de uma **mutacao** que o operador nao viu; aplicado ao no-op ele nao protege de nada e **treina o dedo a confirmar** — e a 39a confirmacao, que era a que importava, chega com o dedo ja treinado. Detection Recipes primeiro, gate unico para o conjunto de no-ops, gate duplo preservado para tudo que muta.
- **Via de ACK no hook de back-link** — o aviso tinha destinatario certo (v1.88.0) e **nenhuma via de saida**: **6 de 6 agentes** terminaram a sessao com o item pendente, cada um explicando por escrito por que nao o executou, e todos tinham razao. *Um aviso que so pode ser IGNORADO treina o leitor a ignorar avisos* — e o descredito nao fica contido nele: a proxima mensagem do mesmo canal herda.

### Fixed

- **A regra 17 prendia `done` a um veredito que o fluxo NUNCA produzia.** **0 de 73 tasks** tinham relatorio em `reviews/impl/` — o passo de acionar o revisor **nao existia em lugar nenhum**. E o orquestrador passa a carimbar `verification_last_run` ao rodar os comandos: o schema do revisor declarava *"o orquestrador roda"* e o prompt do orquestrador tinha **zero mencoes** ao carimbo.
- **`/brain-map rebuild` no fecho da fatia.** Medido: **duas fatias consecutivas com ZERO nodes no grafo** no momento do QA. *No QA o grafo e o INSTRUMENTO, e um instrumento que nao ve o objeto reporta ausencia como conformidade.* O gatilho e do **produtor** e e mecanicamente detectavel (a ultima task entrou em `done`).
- **O carteiro do `deferred_work[]`.** Uma previsao correta, com dono e gatilho, morreu porque **o gatilho disparou na task seguinte e ela nao leu**. O `/implement` passa a ler o `deferred_work[]` das tasks das quais depende — a mesma travessia de `depends_on` que ele ja faz.
- **O `/plan` NAO decompoe em tasks, e escreve incremental.** Plano + ADRs + tasks numa invocacao: **64 mil tokens de saida e ZERO artefatos em disco** — perda **total**, nao parcial. *Um artefato que so existe quando o ultimo byte e escrito e um artefato que nao existe durante todo o tempo em que ele esta sendo feito.*
- **Fecho do `/spec` verifica que cada id declarado existe como SLUG emitido** — **16 ancoras quebradas** cuja culpa era do **alvo**; o erro nasce no `/spec` e so e observavel no `/task`, ja multiplicado por todas as tasks da fatia. Bloqueia, porque corrigir agora e uma linha de heading e corrigir depois e reabrir N tasks e o grafo.
- **Coordenadas literais entre tasks irmas sao recusadas** — `arquivo:linha` entre tasks do mesmo DAG morre **por construcao**, e dentro da mesma sessao. Derivar, ou declarar `territory_overlap`.
- **Colisao de predicados irmaos** — um predicado negativo que exige vazio **o que o gate da irma exige preenchido**. As duas passam isoladamente e **nao podem passar juntas**; cada uma foi escrita corretamente contra a propria fatia.
- **`verification_command` obrigatorio sob literal numerico** — **quatro** literais errados em ADR (uma banda de 28-40 onde a fixture media 17; um piso de 4 contradizendo a prosa duas linhas acima), e o campo da v1.92.0 estava **`null` em todos**. O comando **deriva o numero do disco**; um que confere `28 == 28` contra o proprio texto passa sempre.
- **Ancora UNICA em ledger + aritmetica verificavel** — *"primeira ocorrencia de X"* num append-only substituiu uma entrada de **oito fatias atras**, com numero final plausivel e arquivo bem formado. Localizar por conteudo num append-only e localizar por algo que **se repete por construcao**.
- **O caminho de FALHA e o que precisa da saida** — `>/dev/null 2>&1` no helper de gate reduz a falha a `FAIL (1)`. O silenciamento faz sentido no verde, onde nao custa nada; no vermelho custa tudo.
- **P17: `task` e `qa-report` isentos do aviso de teto.** O P19 exige um EIXO de fragmentacao e estes dois **nao tem nenhum** — a identidade de uma task **e o path**, e fragmenta-la quebra toda aresta `covers`/`tested_by`: para a task, **o conselho do aviso e destrutivo**. Medido nas duas direcoes: uma task de **45.769 bytes (91%)** como autorada pelo `/task`, e **~15 edicoes comprimindo PROSA** de um `qa-report` para passar do gatilho — *o hook otimizou contra a qualidade do relatorio*.

### Self-test

Grupo **(au)**: `task` e `qa-report` a 85% do teto ficam calados e **o artefato comum do mesmo tamanho continua avisado** — a isencao e por TIPO, nao um afrouxamento. Quatro mutantes (M91-M94) mortos, incluindo o que isenta tudo e o que isenta so metade.

### Counts

92 agentes, 121 skills, 93 schemas, 83 templates, 121 migracoes.

## [1.103.0] - 2026-08-13

**Rodada Com Linhagem — uma rodada datada e imutavel, e o que faltava nao era poder reescrever: era vocabulario para a relacao ENTRE duas rodadas.**

Medido: uma segunda rodada abriu declarando *"14 de 15 gaps da rodada anterior fechados"* — uma afirmacao substancial, verificavel, e **sem nenhum campo onde morar**. Ficou em prosa, invisivel para o grafo, o rollup e qualquer consulta. E uma superacao **parcial** (3 de 16 estagios) era **ilegivel**: nada distinguia *"esta rodada substitui aquela"* de *"esta rodada cobre um pedaco daquela e o resto continua valendo"*.

E `maintained_by` respondia **"quem reconcilia"** enquanto era lido como **"quem mantem"** — duas perguntas que divergem numa classe inteira. Medido: **6 topicos** de rodada datada reportados `manual` tendo capacidade escritora. `manual` significa, para quem le, *"nao ha comando; e no bracinho"* — falso **e** desanimador na mesma medida.

### Added

- **Linhagem entre rodadas** nos 6 schemas de rodada datada: `previous_run`, `supersedes_run`, **`supersedes_scope: total | partial`**, `superseded_areas[]`, `reconfirmed_findings`. **`partial` e o campo que se paga:** sem ele, `supersedes_run` so pode ser lido como total, e uma rodada que cobriu 3 de 16 estagios seria lida como tendo aposentado os 13 restantes — que continuam sendo a melhor informacao disponivel. E a superacao parcial **e o caso comum**: rodadas novas nascem de um recorte que ficou urgente, quase nunca de uma varredura completa. Aresta derivada `supersedes` (mais `derived_from` para `previous_run`), extraida **tambem de `core/`** — que e onde as rodadas sempre vivem, e onde a cadeia `edges_from_*` nao chegava.
  - **`reconfirmed_findings` conta RECONFERENCIA, nunca fechamento.** *"A rodada nova olhou e o achado continua valendo"* e informacao; *"o achado foi fechado"* e uma afirmacao sobre trabalho feito, e pertence a `closes_findings[]`. Conflar as duas produz o vies otimista ja medido — **33% de falso-fechado** quando a reconciliacao foi por vocabulario em vez de citacao nominal.
- **`written_by` + `reconciled_by`** no `core_index` — as duas perguntas, separadas. A **terceira condicao** que o campo unico nao expressava e a dos seis topicos: **regeneravel e imutavel**. Rodada imutavel grava `reconciled_by: not_applicable_immutable_run` — nao por omissao do plugin, mas porque a rodada **nao pode ser reescrita**: a operacao correta e rodar de novo, e a rodada nova e outro artefato.
- **`core_drift_summary`** — o rollup **por TEMA**. O indice e por **aresta**, e por isso a mesma defasagem produz **186 linhas num tema e 17 noutro** (multiplicidade medida de **1,0x a 3,7x**). A consequencia inverte o incentivo: **quem ancora melhor aparece pior** — um tema com uma ancora por secao (o que o plugin pede) produz centenas de linhas; um ancorado uma vez no README produz tres. `edges_per_artifact` e o numero que explica o tamanho do bloco, e ele e propriedade do **ancoramento**, nunca do atraso.
- **`content_touched`** no indice de drift. O piso de conteudo e por arquivo, e essa granularidade e grossa demais: **uma palavra** alterada numa secao-ancora escalou o piso em **45 arquivos, dos quais 41 nunca foram tocados**. A correcao **nao** e apertar o piso (isso reintroduziria o falso `info` que a v1.89.0 removeu) — e **reclassificar**. A fonte e o `stale_reason` da aresta reversa, **ja carimbado no `.db`**, e nao o diff da rodada: a projecao tem de ser funcao pura de estado carimbado, ou o golden deixa de ser comparavel entre rodadas.
- **`--restamp`** no `/canonize` — toda canonizacao bumpa o briefing e o bump defasa **N−1 temas de uma vez**; num projeto de **298 artefatos** isso e trabalho manual proporcional ao tamanho do projeto, disparado por uma acao que **nao tocou nenhum daqueles temas**. O modo cruza o diff do briefing com `empirical_anchor_reverse`: **toca ancora** -> entra na lista de *"precisa de `refresh`"*, nomeado; **nao toca** -> re-carimbo em lote sob **um** gate. *N gates identicos nao produzem N decisoes — produzem uma decisao e N−1 confirmacoes por habito.*
- **`deferred_descent[]`** no protocolo de `core/` — o `refresh` nunca reliaa o que a reconciliacao **anterior** declarou em aberto. Passo pre-diff que reavalia `unlocks_when`: destravado vira **proposta desta rodada**; reafirmado permanece **sem atualizar `deferred_at`** (a idade do adiamento e informacao, e zera-la apagaria o unico sinal de que algo esta parado ha muito tempo). *O registro estava certo, e faltava o carteiro.*

### Fixed

- **`theme_count_mismatch`** (`medium`) — um README declarando **"52 artefatos"** num tema com **56** no `core_index` que o **mesmo rebuild** monta, e a frase quebrada era, de todas as possiveis, *"a soma agora fecha em todo lugar"*. O numero em prosa e o que o operador usa para decidir se um tema esta completo, e ele **congela** no dia em que foi escrito enquanto o tema cresce. Numerais **por extenso** entram na deteccao, porque a prosa canonica os usa naturalmente — um detector que so lesse digitos deixaria passar exatamente as afirmacoes mais bem escritas. **Rodada imutavel e excluida:** ali o numero descreve corretamente o que a rodada continha naquela data.
- **`iteration_log_behind_version`** (`medium`) — briefing em **0.15.2** com a ultima entrada do log em **0.11.2**: **cinco bumps sem entrada**. Um log com buraco e **pior que log ausente** — quem le um ausente procura noutro lugar; quem le um com buraco conclui que nada aconteceu no intervalo, e essa conclusao e falsa e confiante ao mesmo tempo. Escopo restrito a secao do log: varrer o corpo inteiro atras de semver produziria a leitura mais **otimista** possivel, que e o oposto do que o detector existe para dar.
- **`cohesive_fragment_without_artifact_header`** (`high`) — **4 partes** com apenas o bloco P19, sem o header de artefato de `core/`. A invisibilidade e total e nenhum sinal a acusa: o fragmento **nao entra no `core_index`**, nao gera ancoragem, nao entra no indice de drift, e o rebuild fecha **limpo**. O conteudo esta no disco, legivel por quem abrir a pasta, e **nao existe para nenhum mecanismo do plugin**. A varredura e do **disco** — porque um fragmento sem header nunca entra em `core_scanned`, e essa e exatamente a propriedade sob teste.
- **A marca obrigatoria ganha EXECUTOR no motor.** Quatro schemas declaram `*_measure_untagged` / `*_obligation_untagged`; a regra estava implementada **na skill de coerencia** (que roda quando alguem a invoca) e o self-check existia em **1 dos 4 agentes**. **Nada no caminho automatico a executava** — e a v1.102.0 acabou de fazer da marca um insumo, porque sem ela `foresight_measures[]` nao tem de onde nascer.
- **A severidade do rollup ordena pela escala CANONICA, nao alfabetica** — `MAX()` do SQLite sobre texto poe `"medium" > "high"` e `"info" > "critical"`, e o rollup sairia errado **exatamente nos casos que mais importam**. Mesmo cuidado em `drift_magnitude`, que e texto (`"2 minors behind"`): ordenado como texto, `"10 minors"` viria antes de `"2 minors"`.

### Self-test

Grupo **(at)**: sete propriedades, **cada uma com contraprova** — `written_by`/`reconciled_by` (com a rodada imutavel dizendo que reconciliar nao se aplica), a prosa conferida contra o `core_index` (numero certo cala), o fragmento sem header (fragmento completo e `.md` avulso calam), a marca obrigatoria (arquivo global cala), a linhagem virando aresta, o log com buraco (log em dia cala), e o rollup por tema com severidade canonica **mais a deteccao de YAML malformado** — `core_drift_summary: []` com linhas embaixo passa em qualquer teste que so procure a substring. Treze mutantes (M78-M90) mortos.

### Counts

92 agentes, 121 skills, 93 schemas, 83 templates, 120 migracoes.

## [1.102.0] - 2026-08-12

**Escopo Negativo e Proveniencia — o plugin inteiro e uma maquina de preencher ausencias, e nao tinha onde registrar uma ausencia DELIBERADA.**

Escopo positivo tem o briefing inteiro para se declarar. Escopo negativo — o que o produto **decidiu nao ser** — nao tinha uma linha. E a assimetria e estrutural: **uma recusa nao produz texto; ela produz a ausencia de texto**, que e exatamente o sinal que toda capacidade de expansao le como lacuna a preencher. Medido: o `/foresight` propos **11 itens, dos quais 6 ja estavam recusados** com data e motivo; o `/completeness-audit` fabricou um **gap P0 sobre um item deliberadamente excluido** — e um gap P0 fabricado entra no inventario, e priorizado por ser P0, e a modelagem trabalha para fecha-lo.

E toda medida marcada `foresight` afirma um fato sobre o corpus — *"isto nao esta la"* — sendo **a unica classe de afirmacao do plugin sem verificacao**. Varredura completa: **29% eram falsas** (12 de 41), **quatro contraditadas pelas MESMAS palavras** do remedio proposto.

### Added

- **`_core/NEGATIVE_SCOPE_PROTOCOL.md` + `declared_exclusions[]`** no frontmatter do briefing, com **`reason` obrigatorio** (exclusao sem razao e indistinguivel de esquecimento, e quem le a jusante nao tem como decidir se a respeita) e **gatilho de revisita** (`until` / `revisit_when`) — *"isto esta fora" e uma afirmacao sobre o produto HOJE, e sem gatilho ela vira sobre o produto para sempre*. A forma mais cara de erro de escopo nao e incluir o que devia ficar fora: e **manter fora, por inercia, o que a razao original ja nao sustenta**.
- **Quatro leitores nomeados, e cada um faz algo diferente.** `/foresight` filtra **e declara o que filtrou** (suprimir em silencio troca um erro por outro — o operador precisa saber que a maquina viu e respeitou); `/completeness-audit` transforma o item em **linha de escopo negativo**, nunca em gap; `/deepen` **nao entra** — e este e o mais importante, porque aprofundar um item excluido **fabrica a substancia que o escopo positivo normalmente tem**, e um assunto fora de escopo destrinchado com jornadas e regras **parece parte do produto**; os tribunais mudam o **objeto** da critica: nao *"o substrato nao cobre X"* (falso — ele decidiu nao cobrir), e sim *"a razao registrada nao se sustenta"*.
- **A terceira saida: reperguntar o numero.** Quando a razao e aritmetica ou datada e a condicao mudou, propor de novo ignoraria que a decisao existiu e suprimir trataria uma decisao datada como eterna. A resposta correta e devolver a **pergunta**.
- **`absence_checked_against[]`** — a ausencia declarada passa a dizer contra o que foi conferida (`corpus`, `terms`, `result`). A disciplina do termo e a mesma do passo 4.5 do `/gate-stack`, pelo mesmo motivo aritmetico: **termo especifico que nao aparece manda conferir a mao e custa pouco; termo generico produz cobertura fantasma** — a busca acende, ninguem confere, e a ausencia e declarada sobre uma verificacao que nao verificou nada.
- **Modo `verify` (READ-ONLY) nas 4 capacidades applicability-gated.** Modo **proprio**, e nao passo do `enrich`, porque as duas operacoes tem sinais opostos: `enrich` **acrescenta** o que falta, `verify` **subtrai** o que nao faltava — empilhadas, a segunda e lida atraves da primeira. **Varredura completa, nunca amostral:** no mesmo corpus, amostragem por suspeita deu **67%** e varredura completa deu **29%** — a projecao pela amostra estava errada **por construcao**, porque quem amostra por suspeita amostra exatamente onde suspeita.
- **Rodada datada do `/foresight`** (`canonical_topic: foresight`) com as **duas metades**: o aceito e o **descartado com a razao**. Era **a unica capacidade GERADORA do plugin que nao materializava nada** — as outras produzem substrato datado, esta produzia conversa. O descarte e a metade que se paga: e o que impede repropor.
- **`ingested_from: {capability, run_id, item}`** — depois da ingestao, **nada distinguia o paragrafo proposto por uma capacidade e aceito, do afirmado por quem decide**. `run_id` e o que torna a proveniencia util e nao decorativa: ele resolve para a rodada onde vivem o racional, as alternativas e o descarte.

### Fixed

- **`foresight_measures[]` tinha DETECTOR e nao tinha PRODUTOR.** A v1.94.0 criou o campo e o finding `silenced_with_open_p0`; os 4 schemas especializados **nao herdavam o bloco** e nenhum agente o escrevia. Com `open_p0_count` sempre em zero, o detector era **inalcancavel para sempre** — e o modo de falha e o pior tipo: quem audita encontra o campo e o finding declarados e conclui que o caso esta coberto. Correcao em tres partes, e nenhuma sozinha resolve: **(1)** os 4 schemas herdam o bloco, **(2)** os 4 agentes o escrevem (*uma mudanca de schema so esta completa quando entra no agente que escreve*), **(3)** `foresight_measures_missing` (`medium`) e o **reciproco** — sem ele, a ausencia do bloco continua indistinguivel de *"este artefato nao tem medidas de foresight"*.
- **`foresight_without_provenance`** (`medium`) — medida que afirma ausencia sem declarar contra o que foi conferida.
- **`core_files` passa a carregar o `fm_text`** — ate aqui a unica coisa que atravessava o merge de `core/` era o corpo, e os detectores de frontmatter sobre `core/` nao tinham insumo.

### Substrato do plugin

**Rotacao preventiva da narrativa de releases (faixa 07 -> 08).** A faixa 07 chegou a **37,2 kB (74% do teto)** com a entrada da v1.101.0 — acima da faixa de aviso de **70%** que a v1.91.0 fixou para substrato `growth: append_only` — e a entrada seguinte a levaria a ~92%. Abrir aqui custou mover **zero** entradas; abrir durante a colisao teria acontecido no meio de uma release.

### Self-test

Grupo **(as)**: o par reciproco pega o bloco ausente e a medida sem proveniencia, com **duas contraprovas** — o artefato que declarou tudo e silencioso, e o que so tem `[declarado, PN]` no corpo nao e cobrado pelo bloco que nao precisa ter. Seis mutantes (M72-M77) mortos, incluindo os dois que fazem o detector acusar quem fez certo.

### Counts

92 agentes, 121 skills, 93 schemas, 83 templates, 119 migracoes.

## [1.101.0] - 2026-08-12

**Portao Que Verifica — o gate que produz ADRs nunca perguntou o que ficou de fora, e os agentes que decidem eram os unicos sem a fronteira que os deixa decidir.**

Um Stack Gate real materializou dez ADRs, fechou verde, gravou `stack: passed` e reportou sucesso — enquanto **um mecanismo de autenticacao inteiro nao tinha decisao**, sete papeis declarados no substrato estavam abertos, dez dependencias travadas nao estavam registradas, e dois pares de ADRs **se contradiziam ativamente**. No fim, **7 de 14 artefatos finais (50%) vieram da auditoria, nao do gate**. O `/dag` tem 6 passos **mais o 8.5 bloqueante**; o `/gate-stack` tinha 6 passos e **zero ocorrencias** de "verificar", "conferir" ou "reler" aplicadas ao proprio produto.

E a v1.88.0, que tirou o portao humano do fluxo de 39 agentes, alcancou **48 de 88**. Os 40 restantes nao eram um resto aleatorio: entre eles estavam **os quatro portoes, o `git-ops`, o `migrate-project` e o `self-improve`** — exatamente os agentes que existem para decidir. *Uma correcao aplicada onde ela e barata e omitida onde ela e cara nao e cobertura parcial: e a parte que menos importa.*

### Added

- **Passo 4.5 do `/gate-stack` — verificacao de cobertura POS-gravacao, BLOQUEANTE.** O metodo e por **INVENTARIOS cruzados por TERMO-PROVA**, porque cruzar prosa contra prosa nao converge e cruzar **lista** contra prosa, sim. Cinco inventarios com assinatura no disco (papeis ubiquos, bindings por tema, dependencias travadas, capabilities tecnicas, intents de interacao), classificacao **A-E** antes de reportar qualquer numero, e tres saidas por item das quais **nenhuma e silencio** — `decidido` (com o ADR nomeado), `nao-aplicavel` (com justificativa) ou `NAO COBERTO`, que **bloqueia**. `stack: passed` passa a significar *"os inventarios foram cruzados e nada ficou aberto"* em vez de *"os ADRs foram escritos"*. Custo medido: ~10 comandos.
  - **A heuristica central, e ela e contraintuitiva:** *um arquivo que declara "zero sinais" nao e um arquivo vazio — e frequentemente exatamente onde a restricao mora.* A ausencia de escolha de produto e o que libera espaco para a restricao ser enunciada, e a restricao **elimina candidatos**, o que vale mais que o nome do produto. O gate lia esses arquivos procurando produtos, nao encontrava nenhum, e ia embora — **com a restricao intacta na tela**.
  - **Termo-prova especifico, nunca generico:** falso negativo e barato (manda checar a mao); **falso positivo produz cobertura fantasma**. E **medir a medicao**: duas varreduras devolveram numero errado e as duas foram apanhadas *porque o substrato declara o numero certo* — dai a regra de que **inventario sem contagem declarada nao e auditavel**.
- **Fronteira de invocacao nos sete agentes que DECIDEM** (`architecture-gate`, `stack-gate`, `decision-axes-gate`, `abstraction-foresight`, `git-ops`, `migrate-project`, `self-improve`), cada um com a consequencia especifica escrita: no `architecture-gate`, um portao pulado grava **um ADR** — o artefato cujo valor inteiro vem de ter sido decidido por um humano; no `git-ops`, grava historia versionada e, em `push`, **publica**; no `self-improve`, um agente sem portao **pode remover o proprio portao**. E no `stack-gate` a composicao fecha o argumento: um passo 4.5 bloqueante so vale se existe um ator capaz de parar.
- **`decidido_por: operador | agente_default`** — o carimbo que a fronteira torna possivel. `decided_by` era escrito **pelo mesmo ator nos dois casos**, e os arquivos resultantes eram **byte-identicos**: um campo cujo valor nao depende de quem o escreve nao carrega informacao. Agora quem grava na **re-invocacao** sabe se a escolha veio de fora, porque ela chegou como entrada. `axes_default_assumed` diz **quantos**; `decidido_por` diz **quais** — e um eixo `agente_default` que atravessa os dois gates e chega a implementacao e **uma decisao de produto que ninguem tomou**. Passo 8.5 ganha a **quarta identidade** (dois greps sobre o mesmo arquivo), porque os dois lados tem escritores diferentes.
- **`agent_human_stop_without_contract`** (`medium`, Categoria AB) — o simetrico do `agent_declares_human_gate`. A mencao descritiva a portao humano e **permitida e desejavel**; o que o lint cobra e que ela diga **de quem** o portao e. *"human-gate obrigatorio"* numa lista de principios, sem dono declarado, e indistinguivel de uma ordem para quem executa.
- **`enforced_by` SOMADO no fecho dos dois gates**, em tres contagens (`mechanized` / `by_convention` / `prose`) com o **total declarado ao lado** (`_core/EMPTY_EXTRACTION_INVARIANT.md`). O campo existe desde a v1.80.0 e **morria no arquivo onde nascia**: respondia por um ADR e nunca pela decisao inteira. Somado, ele responde *"deste gate, quanto vale por mecanismo e quanto vale por lembranca?"* — que e **a previsao de onde a arquitetura vai erodir primeiro**.
- **`adr_enforcement_prose`** (`medium`) — o terceiro estado, e e ele que mente. A doutrina previu dois (`string` = mecanismo, `null` = convencao registrada); a medicao encontrou **prosa descrevendo a ausencia** (`"nenhum — vale por convencao"`), que e sintaticamente uma `string` e por isso **e contada como mecanizada**. Das tres formas, e a unica que faz o contador **errar para cima** — o `null` honesto diz a mesma coisa e conta certo. Mais `gate_closed_with_unenforced_decisions` (`info`, com a lista nominal): convencao explicita e escolha legitima; o valor esta em ela ficar contada em vez de dispersa em N arquivos.
- **`/wave-review phase-2`** (`review_scope: phase_2`, `wave: null`, `waves_touched[]`) — a Fase 2 era **a unica producao de modelagem sem porta de revisao**, apesar de produzir delta em 15 lentes, no ponto em que a decisao de stack encosta na modelagem. A causa era de **forma**: `wave: integer` e obrigatorio e a Fase 2 **nao pertence a onda nenhuma**. *O relatorio nao podia ser escrito, entao nao era.* Nenhum relatorio de onda existente muda (`review_scope: wave` e o default).
- **`target_is_cohesive_index` + `target_total_parts` na projecao de arestas** — medido: **47% das lentes de um projeto viraram `cohesive_index`** por P17/P19, e *nada distinguia "ancorado no conteudo" de "ancorado no indice"*. As duas arestas sao `valid`; a diferenca e que uma resolve para a modelagem e a outra para **um sumario com links**. Os campos so aparecem quando o alvo **e** um indice — marcar todas as arestas destruiria o sinal.
- **`lens_filename_off_roster`** (warning-only na estreia) — o nome do arquivo de lente **nunca foi confrontado com nada**: o motor extraia so o NUMERO, e o numero estava certo em `lens-05-experiencia.md` (slug traduzido) e em `wave-5/lens-21-harness.md` (onda errada). A consequencia e de resolucao: `anchor_to: [lens-05-experience]`, que e a forma que as specs escrevem, **nao casa** o arquivo — e a aresta quebrada **aponta a culpa para quem ancorou certo**. `LENS_ROSTER` (32 lentes) e derivado de `agents/modeling/wave-{N}/lens-{NN}-{slug}.md`, que e a fonte de verdade do plugin.

### Fixed

- **`phase_2_completed` era estruturalmente false no unico ponto em que e avaliado.** Ele exigia as 15 lentes, e **tres delas (8, 18, 32) pertencem a Onda 8** — que ainda nao existe quando o Stack Gate fecha, entre a Onda 7 e a 8. Um booleano que **nao pode** ser verdadeiro quando e consultado nao bloqueia nada: ele treina o operador a passar por cima, e um portao que se aprende a ignorar deixou de ser portao. Agora `phase_2_progress.{post_gate_lenses, wave_8_lenses}` expoe as duas metades e `phase_2_completed` e **derivado**. A regra transferivel: *um campo agregado cujas parcelas se tornam verdadeiras em momentos diferentes do pipeline precisa expor as parcelas.*
- **`sdd-slice`, `sdd-stochastic` e `impl-orchestrator` aprendem a ler conjunto coeso.** As duas falhas eram silenciosas e diferentes: o **glob casa o indice** (o arquivo existe, tem frontmatter valido, e traz um sumario onde antes havia a modelagem), e a **ancora resolve para o indice** (que **e** o node canonico). Detector `cohesive_index_consumed_as_content` (`high`), pela mesma razao que `partial_substrate_read` e `critical`: o dano nao e ausencia de dado, e **dado plausivel no lugar do dado certo** — o agente prossegue, produz, e o resultado passa por todos os portoes.
- **Os imperativos de portao nos 7** (`Aguardar decisao do usuario`, `Apresentar ao operador`, `Apresentar ao usuario`, as duas etapas do `migrate-project`, o `Executar apos aprovacao` do `git-ops`) passam a **compor e devolver**; a decisao chega como **entrada da re-invocacao**.
- **Dois inventarios do passo 4.5 nascem computados:** `structural_intent_triage` e **um grep** sobre `intencao-estrutural:` — *uma lista que se computa com um comando nao tem desculpa para nao existir*, e a ausencia dela era o que fazia a cobertura de interacao ser avaliada por leitura. E o sweep de Experience Stack (`experience_stack_uncovered`, `medium` — o que se cobra e que a cobertura seja **declarada**, nao presumida).

### Self-test

Grupo **(ar)**: `target_is_cohesive_index`/`target_total_parts` viajam na projecao quando o alvo e indice, **com a contraprova de que aresta para arquivo comum NAO recebe os campos** (marcar todas destruiria o sinal); e `lens_filename_off_roster` pega **slug divergente** e **onda divergente**, com o nome canonico silencioso. Seis mutantes (M66-M71) mortos pelo grupo — incluindo o que marca todas as arestas e o que corrompe uma entrada do roster.

### Counts

92 agentes, 121 skills, 93 schemas, 83 templates, 118 migracoes.

## [1.100.0] - 2026-08-12

**Catalogo Que Aprende — o plugin inventou o conceito de escala, nomeou, versionou, e o aplicou em UMA lente; mede inaplicabilidade mil vezes e nao soma nenhuma; e a falha do proprio catalogo nao tinha como virar dado.**

> **Nota de numeracao:** `1.99.0 -> 1.100.0` e SemVer valido (minor multi-digito, comparacao numerica). A `v2.0.0` fica reservada para um ato deliberado — ela carrega a promessa registrada de sunset do `MODELING_FRAMEWORK` deprecated, que e trabalho fora do escopo destes relatorios.

### Added

- **`_core/APPLICABILITY_VOCABULARY.md`** — a definicao unica dos tres estados, agora referenciada pelos **seis** catalogos. A v1.94.0 concluiu, corretamente, que *"a correcao e do vocabulario, nao de cada catalogo"* — e implementou a conclusao por **copia literal do mesmo bloco de ~25 linhas em quatro arquivos**, que e precisamente o metodo que faz dois ficarem para tras: `system-planes` (sem vocabulario nenhum) e `harness` (so o binario que a doutrina acabara de declarar lossy). *Um vocabulario compartilhado replicado em N arquivos nao e um vocabulario compartilhado: e N vocabularios que hoje coincidem.*
- **`guard_scale` promovido a propriedade do Portal** (`axis_scale: absolute | proportional(piso)` + `Escala assumida` em arquetipo + terceiro estado no veredito). O plugin **inventou o conceito, nomeou, versionou — e o aplicou em 1 de 32 lentes**, com o diagnostico escrito por ele mesmo: *"um guard cujo antecedente pressupoe frota de servicos, aplicado a um operador solo com um servico, nao mede nada e mesmo assim sai verde."* **Tres mecanismos que resolvem o mesmo problema, em duas lentes, sem se conhecerem** — e em 12 de 12 lentes conferidas o primeiro arquetipo e sempre "Early Stage/Startup", que mede **maturidade**, nao **cardinalidade**. Urgencia: a regra 2 do DAG manda preencher com *"a primeira opcao listada"*, e aplicada a um eixo **cujo antecedente nao existe** ela **materializa uma decisao falsa**.
- **Inaplicabilidade SOMADA** (`lens_applicability_low`, `roster_applicability_gap`, ambos `info`). Cada lente grava `pertinent: false` eixo a eixo e **nenhum consumidor soma** — *o operador que quiser saber quanto da modelagem foi obrigacao em vez de decisao precisa escrever um script*. Medido: **1.000 eixos em 6 ondas, 435 `not_applicable` (44%)**, com distribuicao **bimodal e limpa**: lentes que medem *o que o sistema faz* ficam em 0-18% (Requisitos 0%, Riscos 0%, Governanca 0%); as que medem contexto/escala/mercado, em 34-85% (Times 74%, Posicionamento 83%, Privacy 85%). **Ambos `info` de proposito: o valor esta no numero, nao na severidade** — isto e **telemetria de cobertura do catalogo**, o insumo da auto-melhoria, e nao defeito do projeto que o recebe.
- **`requires_surface`** — o eixo de INSTANCIA sai da conta. As outras lentes com muito `not_applicable` medem **contexto**; a Lente 31 **enumera instancias**, e um projeto responde os 84 eixos **independentemente de quantas superficies tem**: **57 de 84 nao se aplicam (68%)**, a maior concentracao da pipeline, contra **10%** na Lente 4 e **14%** na Lente 1, que enumeram **decisoes**. Projeto sem a superficie **nao ve o eixo**: nao e respondido, **nao e `not_applicable`, e nao entra na contagem**. O template de "como adicionar uma superficie" **ja pressupunha essa estrutura**; faltava declarar a dependencia no sentido inverso.
- **`decision_phase` + caixa de entrada do Stack Gate.** **62 eixos** foram deferidos com `source: stack_gate` nos DAGs — e o `stack-gate` tem **zero mencoes** a `_dag`. Causa raiz medida sobre o roster inteiro: **186 de 1.546 eixos (12%) sao selecao de produto**, concentrados em L26 (33%), L7 (32%), L8 (31%), L23 (25%) — **contradizendo a doutrina que o proprio plugin escreve na camada 11**: *"catalogo por eixos, nao por produtos"*. O canal espelha o que a v1.94.0 fez para o DAG, uma etapa acima.
- **`archetype_fit` + `null_reason` estruturado + arquetipo de cardinalidade 1.** Medido sobre as 32 lentes: **10 com `null` (31%)**, e o erro e **sistematico**: catalogos que medem *o que o sistema faz* acertam (11 de 11); os que medem **relacao com populacao externa** falham (usuarios, mercado, terceiros, elasticidade). **A instancia mais aguda:** a Lente 27 tem `Arquetipo S — Operador Solo` e encaixou **exatamente**, porque mede **cardinalidade**; **a Lente 30 mede o mesmo fato e nao tem o equivalente** — os sete arquetipos dela pressupoem, sem excecao, alguem do outro lado. *O plugin escreveu o arquetipo certo uma vez, em dez oportunidades.* E `null_reason` estruturado e o que **transforma a falha do catalogo em dado**: *dez nulos com dez explicacoes em texto livre nao sao agregaveis — foi preciso um script para descobrir que sao 31%*.

### Fixed

- **`archetype_identified` era HOMONIMO**, com vocabularios **disjuntos**: em `core/*` e arquetipo de **produto** (enum fechado); em `lens-output` e a **letra do axis-cross** (string livre). Valores no mesmo projeto: `"S"`, `"C+D"`, `"A+H"`, `"Internal tool"`. Renomeado para `portal_archetype` / `product_archetype`, com o hibrido especificado **no protocolo** (ele estava declarado em **1 dos 32** arquivos) e validado contra o `axis-cross.md` da propria lente. **A evidencia mais forte do defeito e que ele enganou quem o media:** tres relatorios contaram os dois sinais como um so — *"a facilidade com que eu os conflatei, tres vezes, medindo com atencao, e a melhor evidencia do defeito"*.
- **O veredito de coerencia colapsava tres causas** com acoes opostas. A terceira e universal: as heuristicas de proporcionalidade sao **enunciadas numa direcao so** — *"framework sem substancia e teatro"* —, e um produto com **substancia sem aparato** e o **inverso item a item** do anti-padrao, sem nome no catalogo. Que e a forma exata de toda equipe pequena com disciplina forte.
- **O agente `data-vision` nao conhecia o proprio campo.** O `partially_applicable` chegou ao schema de **4** catalogos e ao agente de **3** — e **o schema nao e o que o agente executa**. Um campo que existe no schema e nao nos passos **e um campo que nunca e preenchido**, com divergencia silenciosa nos dois sentidos. **A regra que fecha a classe:** *quando um campo entra num schema, a mudanca nao esta completa ate entrar no agente que o escreve.*
- **`applicability_status` entra no `core_index`.** Ele vivia so no frontmatter, e os leitores que o schema promete teriam de **abrir todos os artefatos de todos os temas** — contra a doutrina `read-from-snapshot-only` do proprio plugin. E a consequencia maior: **um dominio deliberadamente avaliado e excluido ficava indistinguivel de um que o agente nunca considerou** (4 de 12 dominios nessa condicao numa rodada, com a unica prova sendo uma tabela em prosa).
- **`related_lenses[]` ganha EXECUTOR.** A regra e normativa, o verificador existe — e nada no caminho automatico o executava (a Categoria AD vive numa **skill**, e nenhuma capacidade a invoca ao encerrar). Medido: **12 artefatos escritos sob a v1.94.0 sairam TODOS com o minimo** (3 lentes) enquanto as linhas corretas vao de **4 a 8**. Nada avisou, e **teriam sido canonizados assim**. Agora o agente deriva no ato (do documento que **ja le integralmente**) e o motor emite `related_lenses_below_matrix`.
- **A coluna `05b` foi removida da matriz.** Ela marcava uma **sub-lente que nao existe** — e **era erro de documentacao ate a v1.94.0 e virou defeito com ela**: a regra nova torna a matriz **normativa**, entao derivar fielmente escreveria um slug **sem consumidor**, e omitir e o que a regra classifica como erro — **as duas saidas passaram a estar erradas**. As colunas de toda matriz Domain x Lente passam a ser **validadas contra o roster**.
- **O preview de custo declarava a grandeza errada.** Ele exibia `+0 linhas` para o PATCH e o medido foi **+666** (indice de 21 para 687 linhas). A frase da regra e verdadeira sobre movimento **entre severidades**; `+0 linhas` e uma afirmacao sobre o **tamanho do indice**, e essa e **falsa por construcao** — todo PATCH cria uma linha `info` por ancora, e **quanto mais madura a canonizacao, maior o numero**. O operador que le `+0` e ve `+666` conclui que o display nao e confiavel — *e essa e a leitura correta, e a mais cara, porque desativa o unico instrumento construido para tornar a escolha de magnitude nao-arbitraria*.
- **`archetype_identified: null` com `archetype_rationale`.** O enum pressupunha, sem excecao, **produto comercial servindo terceiros**; nao havia valor para software que serve **o proprio operador** — e essa familia **nao e exotica: e uma fatia inteira do que se constroi com agentes**. Medido: `null` nos **17** artefatos, **apagando o sinal que o passo 4.1 do agente declara consumir**. Preencher o valor mais proximo e **pior**: importa a heuristica errada e **parece fundamentado**.

### Counts

92 agentes, 121 skills, 93 schemas, 83 templates, 117 migracoes.

**Affects materialized projects: SIM — migracao REGENERATIVA.** Uma acao: `/brain-map rebuild`. **Nenhum `.md` e tocado.** Os campos novos sao **null-ate-usar**; o `core_index` ganha duas colunas. `migrations/v1.99.0-to-v1.100.0.md`.

---

## [1.99.0] - 2026-08-12

**DAG Soberano — o portao que decide os eixos nao lia os arquetipos, nao tinha vocabulario para "isto nao se aplica", e a unica verificacao que ele tinha conferia UM campo de nove.** Cada um desses tres produzia um artefato que **passava por todos os portoes parecendo completo**.

### Added

- **`choice_authority: not_applicable` + `inapplicable_reason_class` + `revisit_when` no DAG.** A regra 2 (*"eixo nao aprofundado recebe a primeira opcao listada"*) era **o unico escape do schema**, entao ela governava tambem *"este eixo pressupoe um produto que este nao e"* — e ali ela nao produz um default: produz **uma afirmacao falsa sobre o produto, carimbada como decisao**, que a lente consome e propaga. Medido em duas ondas: **59 eixos, 50 sem objeto** (Lente 24: 10 de 12; Lente 28: 40 de 47) — um eixo de aprendizado federado receberia escolha de arquitetura num produto que **nao treina modelo nenhum**. E o alcance e universal: *toda ferramenta interna, todo sistema single-tenant, todo produto nao-comercial e todo projeto de uso proprio atravessa o mesmo funil.* `revisit_when` e obrigatorio porque **"nao se aplica" e uma afirmacao sobre o produto HOJE**: medido, **50 eixos dependiam de QUATRO fatos de arquetipo**, e se qualquer um mudar as 50 respostas passam a estar erradas **em silencio** — sem que nenhum detector acorde (nao e drift de versao, nao e aresta quebrada, nao e cobertura).
- **`exceeds_catalog` — o produto que e MAIS que o catalogo.** Nao havia como declarar que o produto faz algo que o enum **nao contem**; o unico escape parecido (`mistura per dominio`) significa *"uso varios do enum"*, e **as duas situacoes colapsavam no mesmo valor**. Medido: tres ocorrencias numa **unica onda**, a primeira do projeto, num catalogo de 1.546 eixos. **O plugin previu o produto que e MENOS que o catalogo (`not_applicable` com justificativa) e nao previu o que e MAIS.** E vira fonte de evolucao: eixo com muitos `exceeds_catalog` na mesma direcao e um valor de enum faltando.
- **`gate_decisions_without_axis[]` + `proposed_axis`.** Uma decisao que nao corresponde a eixo canonico **nao tinha onde ser gravada** — caia na prosa do indice, invisivel ao cross-check, ao `dag_drift` e a qualquer rollup. E **nao e caso de borda**: *o gate existe justamente para o operador decidir o que a modelagem precisa, e o roster e derivado dos `axis-cross.md`, escritos antes de qualquer projeto existir.* **`proposed_axis` e a parte que se paga:** decisoes sem eixo, acumuladas entre projetos, sao a lista de eixos que o catalogo deveria ter.
- **`append_log[]` no `_dag.md`.** Cinco `axis-cross.md` declaram que divergir do DAG **sem `append_log[]` e invalido** — e o campo **nao existia em lugar nenhum** (5 ocorrencias em prosa, 0 como campo). E o unico mecanismo de reabertura existente e **exclusivamente branch-versus-trunk**: **em trunk, uma lente nao tinha nenhum caminho valido para divergir**. Caso medido: o passo 4.6 — **obrigatorio** — devolveu que o arquetipo canonico declara um framework adversarial essencial, **contra decisao tomada no gate tres horas antes**. *O passo obrigatorio do plugin produziu exatamente a informacao que invalida uma decisao do portao, e nao havia canal para agir sobre ela.* A regra dos 32 `axis-cross.md` ganha a frase que faltava: ela nomeava a proibicao e nunca a permissao.
- **`derive_dag.py lint`** — quase-duplicatas por normalizacao, com whitelist postura/ferramenta. **Rodado no proprio Portal: 20 achados sobre 1.546 eixos**, confirmando a medicao de campo (21 em 13 lentes). O padrao dominante e `X` + `X (v1.13.0+)` — expansao que anexou **sem conferir contra o roster** —, e **tres pares sao a mesma decisao em portugues e em ingles**. O custo tem tres partes: infla `total_axes`; **permite decisoes contraditorias na mesma onda** (nada impedia, e nenhum detector compara eixos entre si); e consome a atencao do operador N vezes para produzir uma decisao. **NAO funde automaticamente** — fusao automatica destruiria a distincao legitima entre postura (agnostica, Fase 1) e ferramenta (produto, Stack Gate).
- **Categoria AE no coherence-check** — `_core/` legisla e `schemas/` nao sabe. Tres instancias medidas, e a mais instrutiva e a das duas listas de 14 camadas: **a colisao era invisivel porque as duas tem exatamente 14 itens**, entao qualquer verificacao de *"cobriu as 14?"* confirmava por qualquer dos dois caminhos.

### Fixed

- **O arquetipo passa a ser lido ANTES da decisao.** A consulta ao Portal era **obrigatoria depois** do portao e **opcional no** portao: quem **escolhe** nao era obrigado a ler os arquetipos, e quem **consome** era. Um arquetipo prescreve posicao em **catorze eixos simultaneamente**, e um gate que nao o conhece decide os catorze **independentemente** — enquanto o proprio portal declara que *"arquetipo manda em opcoes individuais"*. Agora o gate le, identifica (com human-gate quando ambiguo), grava no `_dag.md`, e **a lente HERDA** em vez de recomputar.
- **O passo 8.5 confere os campos obrigatorios, o conjunto coeso, e o ROSTER.** Ele conferia **um campo de nove** e devolvia **156/156 verde em oito execucoes consecutivas** sobre DAGs escritos com quatro campos — enquanto `option_label`, que a regra 9 exige rastreavel, **nao existia em nenhum deles**. Alem disso, P19 o quebrava: um `_dag.md` de onda grande passa do teto **por aritmetica** (52.459 bytes na Onda 2), e o indice fragmentado devolve `grep -c` **zero** — que o proprio passo classifica como erro e manda **parar a onda**; as tres saidas eram todas ruins. E **os `axis_id` ESCRITOS nunca eram confrontados** com o `DECISION_AXES_INDEX`: um hifen a mais passa `74/74` e a lente cai no default da regra 2 — **tres artefatos concordando entre si e todos errados**. O gate ja resolvia contra o INDEX, mas **so os ids que ele LE** (`deferred_axes`), nao os que ele **ESCREVE** — *e os que ele escreve sao a decisao*.
- **Passo 9.6 — `decision_axes[]` conferido ANTES de gravar.** Tres lentes de uma onda foram gravadas **sem ele**, com `activated_axes` preenchido — *e a assinatura e enganosa por isso: o artefato PARECE completo*. O mesmo fluxo ja tem tres gates pre-write mecanicos, e **o terceiro (8.5) e exatamente o remedio, aplicado ao artefato errado**. Sem ele, o `wave-reviewer` emitiria `dag_drift` critical **depois** de o substrato existir e ja estar indexado.
- **A Onda 0 TEM DAG.** A regra 9 declarava a Onda 0 *"isenta"* — e isso **nao era isencao de campo, era afirmacao sobre o pipeline**, contra o `/model` e o `/dag`. Tres leituras incompativeis, todas defensaveis, e **a mais cara era a que a regra autorizava**: as tres lentes modelarem **sem eixos travados**. Medido, o `/dag 0` fechou **dois eixos deferidos** e registrou **dez `not_applicable` com justificativa** — que sem o gate teriam virado silencio.
- **`deferred_axis_unresolvable` vira DOIS findings.** *O plugin era tolerante com a decisao ausente (a regra 2 preenche) e severo com a **pergunta** ausente — que e a informacao mais valiosa das duas.* Medido: **8 de 13 nao resolvem (62%)**, por **tres capacidades independentes**, e **nenhum e erro de digitacao** — cada um nomeia uma pergunta real. *Tres autores diferentes chegaram independentemente a eixos que o roster nao tem: isso nao e ruido, e sinal.* `deferred_axis_malformed` (`high`) conserta o artefato; **`axis_proposed_by_upstream` (`info`)** registra a lacuna do catalogo, e o **contador de proposicoes da a ordenacao**.
- **`evidence.cohesive_set_consumed[]` existe.** O detector `partial_substrate_read` esta implantado em ~50 arquivos; **o campo que ele checaria tinha uma ocorrencia no plugin — a frase que o exige**.
- **As duas listas de "14 camadas" viram uma.** Treze das catorze linhas divergiam, e **tres camadas do substrato nao tinham contrapartida** — incluindo Organizacao de Dominio, *a decisao que ordena a Onda 2 inteira*. `layer` era `integer` sem enum: **dois projetos gravavam `layer: 3` significando coisas diferentes**.

### Counts

92 agentes, 121 skills, 93 schemas, 83 templates, 116 migracoes.

**Affects materialized projects: SIM — migracao REGENERATIVA.** Uma acao: `/brain-map rebuild`, mais `python3 hooks/derive_dag.py lint` (novo) para ver as quase-duplicatas do catalogo. **Nenhum `.md` e tocado.** **Divida registrada com medicao:** as **20 quase-duplicatas** que o lint encontra no proprio Portal **nao foram fundidas nesta release** — fundir exige decidir, eixo a eixo, qual rotulo sobrevive, e isso e edicao de conteudo canonico que muda o DAG de **todo** projeto. A cura e nomeada: `/derive-dag lint` -> decidir no `axis-cross.md` -> `/derive-dag rebuild`. `migrations/v1.98.0-to-v1.99.0.md`.

---

## [1.98.0] - 2026-08-12

**Fechamento Com Endereco — o canal de achados foi desenhado com o remetente e o vigia, e sem o destinatario.** Quem escreve `finding_state` e o revisor que **acabou de descobrir** o achado, e ele so pode escrever `aberto`. Quem **resolve** e uma onda posterior, um gate ou o SDD: invocacao diferente, agente diferente, **sem instrucao de voltar**. O enum tinha tres valores e **um unico alcancavel**.

### Added

- **`closes_findings[]` — o artefato declara o que ele fechou**, materializando o EdgeType `finding_closed_by`. A relacao existia numa direcao so desde a v1.76.0; o caminho de volta nao tinha campo, nao tinha aresta e nao tinha como ser respondido sem ler prosa. Medido: as **tres unicas provas de fechamento** de um projeto inteiro eram **linhas em prosa escritas a mao**, por habito, no meio de tres ADRs — *essas tres linhas eram o mecanismo inteiro, e nada no plugin as exigia, validava ou sabia ler*.
- **O estado e da ACAO, e `finding_state` vira DERIVADO** (`action_state` + `closed_by` em `suggested_actions[]`; `parcial` entra no enum). Um achado com tres acoes tem **tres donos** e tinha **um so estado**: nada dizia **qual metade falta**, e quem o pegasse refaria a investigacao inteira. Medido — um achado com a acao do DAG **feita e verificavel** e a de modelagem **sem evidencia**; e outro cujas **duas** acoes fecharam em fases diferentes: *nenhuma sozinha o fecharia, e e por isso que ele atravessou tres ondas — o roteamento aponta para UMA fase e o fechamento precisava de DUAS.* As duas saidas antigas mentiam em direcoes opostas, e a conservadora (`aberto`) e justamente a que **infla a divida**.
- **`_core/EMPTY_EXTRACTION_INVARIANT.md`** — a instrucao local do passo 8.5 do `/dag` (v1.78.0) promovida a **invariante do plugin**: *toda extracao cujo resultado vazio e semanticamente valido DEVE ter um total declarado independentemente contra o qual conferir*. Sem o segundo numero, o detector nao distingue *"nada a reportar"* de *"eu quebrei"* — e num sistema que muda, **a segunda hipotese e sempre a mais provavel**. Tres instancias medidas com a mesma assinatura, e no caso do canal de achados **o cross-check estava a uma linha**: *"o indice tem 21 arestas; as revisoes declaram 47 achados devolvidos; e o filtro casou 0 — tres numeros que nao fecham."*
- **Passos de ABERTURA e FECHAMENTO** em `/model`, `/dag`, `/gate-arch`, `/gate-stack` e `/spec`. A abertura apresenta as devolucoes em escopo como **entrada obrigatoria**, com o cross-check do invariante; o fechamento exige **uma das tres saidas por acao** — e a terceira (`aberto` **com a razao de nao ter dado**) e o que impede o passo de virar teatro: *nao dar conta e legitimo; nao dizer nada nao e*.
- **`findings_forwarded[]` — devolver para quem ainda nao existe.** O canal pressupunha alvo existente, entao cobria so o caso **minoritario**: medido, **15 das 44 acoes** apontavam para lentes das Ondas 7 e 8, que ainda nao tinham rodado. E esse **e o padrao normal** de uma pipeline com ordem de dependencia — *quem descobre nao e quem resolve, e quem resolve ainda nao existe*. Sem aresta por escolha; lido como entrada obrigatoria pelo `/dag` da onda-alvo.
- **`residual_risks[]` estruturado** no ADR (global e local) com **`verification_state`**, mais a dimensao no `/readiness launch` e o detector **`residual_risk_refuted`** (`high`). A tabela em prosa tinha coluna para *"se falhar"* e **nenhuma para "eu medi"**: medido, **quatro pre-condicoes load-bearing atravessaram dois meses com zero medicoes** — as quatro eram consulta a documentacao de fornecedor, **nenhuma exigia uma linha de codigo**, e uma governava diferenca de custo de quase **10x** no item mais caro da operacao. Uma delas, quando medida, **refutou** a premissa — e o ADR **ja dizia o que fazer**, sem que nada lesse a refutacao de volta. *O plugin tem detector para achado nao absorvido, para consumo canonico ausente, para drift de DAG, para canonizacao parcial e para conjunto coeso malformado — e nenhum para a premissa que o proprio ADR declarou que precisaria ser conferida.*
- **`finding_route_undeclared`** (`medium`) — o cross-check **no ato da escrita** do relatorio. Medido: **44 `suggested_actions` ao longo de sete ondas**, todas com dono, e `findings_returned[]` **vazio nos mesmos sete relatorios** — **zero arestas durante seis ondas consecutivas**, com o passo 5.16 rodando sobre conjunto vazio a cada revisao. Nenhum mecanismo notou, e cada um por uma razao correta. *A informacao redundante degrada na direcao do campo em PROSA*, porque e o que o autor preenche ao narrar.
- **Duas contagens em `/status` e `/readiness`**, nunca uma. Medido: **6 de 32** achados `aberto` ja estavam fechados — **4 deles `high`**, e isso nao e acaso: *o trabalho posterior prioriza `high`, entao a classe com maior probabilidade de estar falsamente aberta e exatamente a que mais pesa em qualquer gate — o vies do erro e sempre na direcao que TRAVA a entrega*. E o ponto onde deixa de ser cosmetico: o `/readiness launch` bloqueia go-live por `critical` aberto, medindo divida que **ja nao existe**, e o operador aprende a fazer override **por habito** — o que desativa o gate inteiro.

### Fixed

- **`finding_ref` entra tambem no DEDUP**, fechando o par com a identidade (v1.97.0). Duas devolucoes distintas ao mesmo alvo colidiam na chave e uma era descartada **em silencio** — levando o estado dela junto.
- **Uma FASE nao e um endereco.** `owner_phase` passa a ser **derivado** do artefato-alvo. Uma fase nao tem frontmatter, nao recebe aresta e **nao pode registrar que absorveu nada**; as duas coordenadas conviviam sem se falarem (`owner_phase` diz **quando**, a aresta diz **onde**, e nenhuma dizia **onde registrar que fechou**). A taxa nao e coincidencia: dos tres rerroteamentos de um achado, os **dois** para LENTES aconteceram e o **unico** para um EVENTO nao.
- **O alvo precisa ser REPROCESSAVEL, nao so existente** (`finding_returned_to_terminal_target`, `medium`). Medido: um achado foi roteado **corretamente** para a lente que possui a fronteira de pacote, e essa lente **nao tem Fase 2** — *o endereco certo, e fechado*.

### Doutrina

- **Detector construido antes do campo exige citacao NOMINAL.** Busca textual **nao funciona** aqui: um gap **reafirmado** usa as mesmas palavras de um gap **fechado**. Medido: a heuristica por vocabulario deu **6 fechamentos** contra **3** reais — **33% de falso positivo, na direcao OTIMISTA** —, e o caso limpo foi ler **a tabela de gaps da propria lente reafirmando o problema** como se fosse a resolucao. *Um detector que sub-reporta divida e pior que nenhum, porque produz confianca.*
- **A ordem das correcoes IMPORTA e esta declarada:** o **escritor** antes do **transporte**. Corrigir so o transporte faria todo achado ja resolvido — **19% do inventario** — disparar `finding_unabsorbed` e escalar para `high` na revisao seguinte.

### Counts

92 agentes, 121 skills, 93 schemas, 83 templates, 115 migracoes. **Schema do grafo 1.11 -> 1.12** (EdgeType `finding_closed_by`).

**Affects materialized projects: SIM — migracao REGENERATIVA.** Uma acao: `/brain-map rebuild`. **Nenhum `.md` e tocado.** Esperar devolucoes que colapsavam **voltarem a existir separadamente** e `finding_state` **aparecendo na projecao** — o que significa que consumidores que liam "nenhum achado aberto" passam a ler a verdade. **Faca a triagem EM LOTE uma vez**, antes de deixar o `finding_unabsorbed` escalar. `migrations/v1.97.0-to-v1.98.0.md`.

---

## [1.97.0] - 2026-08-12

**Ancora Que Nasce — a v1.93.0 ensinou o ALVO a emitir os slugs e o PRODUTOR nunca ganhou o ramo.** Nao havia como uma aresta `covers` nascer de um criterio de aceitacao ou de um item de DoD: ela nao nascia `valid`, nem `broken`, nem `ambiguous` — ela **sumia**, que e a unica das quatro possibilidades que nenhum detector alcanca. Medido em **tres grafos reais** (7.099, 3.952 e 4.138 arestas): `#ac-*` = 0 e `#dod-*` = 0 nos tres.

### Fixed

- **O produtor de arestas `ac`/`dod` passa a existir** (`edges_from_spec_anchors` + `spec_anchors.{acceptance_criteria,definition_of_done}` no task-schema). O contador `acceptance_criteria_covered` do `qa-report` (v1.93.0) tinha, ate aqui, **lastro zero** — ele media uma populacao que o grafo nao conseguia representar.
- **O prefixo e derivado do CAMPO e aplicado UMA vez, com escritor e indexador compartilhando a regra.** Eram duas regras diferentes para o mesmo slug: o escritor prefixava **incondicionalmente** (`AC-1` -> `ac-ac-1`; e nenhuma forma de id produzia o `#dod-{id}` prometido) e o indexador exigia que o id se **auto-identificasse** (um SLO de id `LD-6` gerava `#slo-ld-6` no escritor e **nada** no indexador). Medido: **9 das 24 ancoras quebradas** de um projeto eram exatamente isto — os SLOs existiam, estavam declarados, as lentes os consumiam; **o que nao existia era a aresta**. E o plugin ja tinha resolvido isso do jeito certo **quinze linhas acima**, para `criterion_id`, sem estender a forma correta a nenhuma outra familia. Pior: ele **punia a convencao mais limpa**, porque escrever `id: "SLO-LD-6"` dentro de um bloco `slos[]` e redundante. A derivacao agora vive num lugar so (`anchor_id_for`) — qualquer mudanca de convencao muda os dois lados de uma vez.
- **O indexador para de ler comentarios YAML.** O `findall` rodava sobre o frontmatter cru: um exemplo escrito num comentario virava ancora indexada. Medido: **17 `criterion_id` capturados onde havia 14 reais**, e os dois extras vieram do comentario escrito para **explicar** o defeito do prefixo. *A documentacao do defeito materializava o defeito.*
- **A metadata DECLARADA por tipo passa a ser PROJETADA.** O `edge-schema` declara `finding_ref` + `finding_state` + `refusal_rationale` para `finding_returned_to`; o extrator gravava os tres no `.db` e a projecao carregava **so** `{track, branch_slug}`. O consumidor le a projecao — "graph-first" e o que o plugin manda —, entao o passo 5.16 do `wave-reviewer` resolvia os ids, lia `None` em todos, e concluia **corretamente, dado o que enxergava**, que nenhum achado estava aberto. Medido: **11/11 no `.db`, 0/11 na projecao**, contra **47 ocorrencias** de `finding_state: aberto` no frontmatter das revisoes. **A clausula de degradacao do agente nao protegia**, porque ela cobre a *chave ausente* e a chave estava la, com 11 entradas: a ausencia estava um nivel **abaixo** do que ela inspeciona. E a lacuna era do **motor**, nao do tipo — qualquer EdgeType futuro que declarasse metadata propria nasceria com o mesmo defeito.
- **`finding_ref` COMPOE a identidade da aresta.** Duas devolucoes distintas do mesmo relatorio para o mesmo artefato colapsavam numa aresta so: **14 declaradas, 11 materializadas, 3 perdidas**. E **a perda nao e o pior — a mistura de estados e**: se a sobrevivente for a `absorvido`, o revisor le "fechado" para um achado **aberto**, e o detector de reincidencia (que escala `medium` -> `high` porque o achado voltou) **nunca ve a segunda volta**. A justificativa e a mesma que a v1.77.0 escreveu para a secao; o caso mais frequente — **dois findings, um alvo** — e que nao tinha sido resolvido, e aconteceu em **3 de 6 revisoes**.
- **`architecture_adr_ref` vira `depends_on`.** O `stack-gate-schema` prometia a conversao desde a v1.26.0 e ela **nunca existiu**: o campo aparecia **uma** vez em todo o plugin — no proprio paragrafo que a promete — e zero vezes no motor. Medido: 10 ADRs com o campo preenchido e apontando para ADRs existentes produziram 60 arestas e **zero `depends_on`**. E o efeito de segunda ordem fecha o argumento: a **regra 11 do proprio schema** ("decisao de stack em branch que contradiz o Architecture Gate canonico sem reabri-lo e bloqueada") **precisa do vinculo para existir** — ela estava escrita sobre uma aresta que nao era produzida.
- **`constrains` foi RETIRADO da promessa.** Ele nao consta do catalogo de EdgeTypes, entao ainda que o extrator existisse o `CHECK` da tabela recusaria a aresta. **Prometer conversao para um tipo inexistente e pior que nao prometer nada:** quem depende dela nao encontra a aresta e conclui que o substrato esta incompleto, quando o incompleto e o catalogo.
- **`last_verified_at` sai da projecao.** Ele recebe o mesmo instante em **todas** as arestas do run — e uma constante da rodada, duplicada por linha. Medido: um rebuild que tocou **tres** artefatos produziu **15.386 linhas de diff**, das quais **12.908 eram esse carimbo** e **74 eram a mudanca real**: sinal de **0,48%**. O `.db` prova a natureza do campo (`count(distinct last_verified_at)` = **1**, contra dezenas em `created_at`, que e proveniencia real), e **o fator de ruido E o numero de arestas** — pior exatamente nos projetos grandes, onde revisar o diff mais importa. O schema ja tinha o precedente com a justificativa escrita (`target_content_sha`: *insumo de comparacao entre rodadas, nao dado de consulta*). A frase da skill `/brain-map`, que omitia o terceiro item e extraia dele a conclusao oposta, foi reconciliada.

### Added

- **O fecho do `/spec` verifica os slugs que a spec PROMETE.** O erro nascia no `/spec` e so era observavel no `/task`: medido, 8 tasks corretas produziram **16 arestas broken** porque o **alvo** nao emitia os slugs (uma spec com headings bare produz 12; a irma, com heading narrativo em crase e dez invariantes numa **tabela**, produz **zero**). E o `brain-map check` do `/spec` **passa**, porque as tasks que referenciarao os slugs ainda nao existem — o defeito atravessa um `/spec-review` completo e um `/plan` inteiro sem poder ser visto. **O custo cresce com a qualidade da escrita:** e o autor que capricha no titulo que se afasta da forma bare.
- **`covers[].heading_on_disk` declarado como DERIVADO.** A transcricao envelhece **sem sinal** — o slug continua batendo, a ancora fica `valid`, e nada acende mesmo com `verified: true` sobre um titulo que o disco nao tem. **Quem confia nele e exatamente quem nao vai perceber.**

### Changed

- **O grupo (an) foi reescrito pelo FLUXO NORMAL.** A versao da v1.93.0 alimentava `manual_edges` **a mao** e assertava que o slug resolvia: ela provava que o **consumidor** funcionava num mundo onde o **produtor** nao existia, ficava verde para sempre, e **nao podia ficar vermelha por nenhuma quantidade de uso real**. A regra transferivel: *quando o fixture precisa escrever a mao o artefato cuja producao e a propriedade sob teste, o self-test mudou de assunto.* Agora ele parte de `spec_anchors`, cobre as tres familias, e mantem tres contraprovas (ancora inexistente, id neutro e exemplo dentro de comentario). **4 mutantes, 4 mortos.**

### Counts

92 agentes, 121 skills, 93 schemas, 83 templates, 114 migracoes.

**Affects materialized projects: SIM — migracao REGENERATIVA.** Uma acao: `/brain-map rebuild`. **Nenhum `.md` e tocado.** Esperar **arestas novas** (`covers` de AC/DoD e `depends_on` de stack->architecture que nunca existiram), **ids de aresta reatribuidos** nas devolucoes (a identidade mudou) e um **diff de `edges.yaml` drasticamente menor** daqui em diante. Ancoras que usavam o prefixo duplicado (`#ac-AC-1`) passam a resolver pela forma canonica (`#ac-1`) — se voce aplicou o contorno de escrever ids sem prefixo, ele continua funcionando. `migrations/v1.96.0-to-v1.97.0.md`.

---

## [1.96.0] - 2026-08-12

**Still Que Ganha Movimento — o substrato de video existia inteiro, e faltava o gerador.** `asset_spec.video_intent: still_to_video` e canonico desde a v1.49.0, `mp4` esta nos formatos aceitos, `treatment_kind: video_conversion` esta no manifesto, e `*.mp4 binary` esta no `.gitattributes` desde a v1.86.0. O que nao havia era como **produzir** — e por isso a unica saida era o tratamento humano fora do plugin.

### Added

- **`hooks/generate_video.py`** — irmao estrutural do `generate_image.py`, deliberadamente com o mesmo desenho: catalogo (`GET /api/v1/videos/models`) como fonte da verdade dos parametros, chave nunca persistida (`OPENROUTER_API_KEY` ou `--key-file` 0600), bundle de CA resolvido explicitamente, exit codes nomeados, `--self-test` offline. Default canonico **`kwaivgi/kling-v3.0-pro`**.
- **O fluxo canonico e image-to-video, e o script o EXIGE.** A still aprovada entra como `frame_images[0]` (data URI, mesma forma do `--input-references` do irmao) e o prompt descreve o **movimento**. Rodar sem `--image` **falha com exit 2**: a cadeia inteira de Design existe para produzir e aprovar um pixel — nove eixos de prompt, QA com vision, tratamento, aprovacao —, e gerar o video do prompt sozinho **descartaria tudo isso e produziria outra cena**, parecida e outra. `--no-image` existe como escape **declarado**, com aviso de que sai do fluxo canonico.
- **Assincronia tratada como assincronia, com exit code proprio (8).** `POST /api/v1/videos` devolve um **job**, nao um arquivo; o script submete, faz poll ate `completed` e baixa de `unsigned_urls[0]`. Quando o teto de espera estoura, o job **nao falhou**: ele continua no servidor e **ja foi cobrado**. Confundi-lo com erro de rede (6) mandaria o operador reexecutar e **pagar duas vezes pelo mesmo video** — entao o codigo e proprio e o **id do job e impresso** para consulta.
- **A fase de video no `brand-asset-producer` (§4.4-bis), com aprovacao HUMANA.** **Vision nao avalia video.** O agente pode extrair 2-3 frames e conferir **continuidade com a still** (mundo de cor, geografia, materia) — verificacao mecanica de coerencia, **nunca juizo estetico**. Quem aprova o movimento e o operador (P1). Aprovado, **o ativo de registro troca**: o `.mp4` vira o ativo do slot e a still vira **proveniencia** — e vira o **poster**. Mesmo precedente da vetorizacao (v1.87.0): *o ativo de registro troca, o anterior muda de papel*.
- **Motion prompt como gramatica propria** (`image-prompt-craft` §Motion): camera, ritmo, **fisica da materia**, atmosfera, loop, degradacao. **O erro mais caro e o mais comum e re-descrever a cena** — o modelo recebe a still como primeiro frame **e** uma descricao da cena, tenta reconciliar as duas, e devolve uma terceira imagem em movimento, que nao e a que foi aprovada. *Se voce esta escrevendo substantivos do que aparece, esta escrevendo o prompt errado.*
- **A fronteira L3 x video-asset, declarada** no `art-direction-method`. As duas descrevem coisas que se movem e sao naturezas diferentes, e confundi-las custa nos dois sentidos: um `.mp4` onde caberia CSS carrega peso, prejudica acessibilidade e nao responde a `prefers-reduced-motion`; uma promessa de codigo onde so filme entrega vira uma task impossivel na implementacao. **O teste que separa:** *um desenvolvedor com a still e as regras do L3 consegue produzir este movimento?* Se o movimento **e a propria materia** — o liquido que escorre, a luz que atravessa —, e video-asset.
- **As tres origens da demanda, todas propondo e nenhuma decidindo:** pedido explicito do operador; **referencia de inspiracao que usa video** (a destilacao passa a registrar isso, que antes morria na leitura da referencia); e **espontanea da propria direcao** (pagina `authorial`, hero cinematografico) — onde o art-director **propoe** e nunca decide, porque video custa producao, peso e um segundo ciclo de aprovacao, e essas sao consequencias de produto (P1).
- **`_image-demand.md` ganha a coluna `media`** (`image | video`): a demanda de video entra **no mesmo inventario**, com o mesmo ciclo de estado e o mesmo registro de "aprovado e fixado". Um inventario paralelo so para video produziria duas listas do mesmo produto que divergem no primeiro mes. Linha `media: video` sem still aprovada correspondente e **demanda mal formada** — nao ha o que animar.
- **Campos de video no sidecar** (`media`, `source_still`, `motion_prompt` + historico, `video_model`, `video_params`, `job_id`, `video_qa_verdict`). Reprodutibilidade honesta: o sidecar torna reproduzivel o **prompt** e a **proveniencia**, nunca o frame — o que ele garante e a **cadeia**.
- **O contrato de consumo:** o `impl-frontend` entrega **sempre o par** `.mp4` + `source_still` como **poster**. A still nao e sobra do processo — e o que o front-end mostra em `prefers-reduced-motion`, em conexao lenta e como primeiro quadro. **Um video entregue sem poster obriga a implementacao a inventar o fallback**, e o inventado costuma ser um frame extraido que nao passou por aprovacao nenhuma. Sidecar `media: video` sem `source_still` = WARN e nao entregar, mesma regra do `pending`.

### Changed

- **`treatment_kind: video_conversion` ganha caminho mecanizado — e o humano permanece.** Ate a v1.95.0 ele era **so** tratamento externo, porque a ferramenta nao existia. O default passa a ser o mecanizado, e o humano vira **fallback declarado** (modelo fora do catalogo, recusa dupla do operador, spec que o catalogo nao entrega). **Nada e truncado:** o fluxo antigo continua valido e continua sendo a saida quando a maquina nao alcanca — nunca o contrario, e nunca em silencio.
- **`/design status` distingue as duas midias.** Os ciclos tem **custos diferentes**: uma demanda de video pendente carrega **duas** aprovacoes e uma geracao assincrona de minutos. Somar as duas num numero so faz o plano de assets parecer mais curto do que e.

### Counts

92 agentes, 121 skills, 93 schemas, 83 templates, 113 migracoes. **8 scripts em `hooks/`** (era 7 — entra o `generate_video.py`).

**Affects materialized projects: NAO — capacidade nova, opt-in.** Nenhum artefato muda, nenhum detector novo dispara. A capacidade so entra em cena quando um slot declara `video_intent: still_to_video`. `migrations/v1.95.0-to-v1.96.0.md` preserva a continuidade da cadeia.

---

## [1.95.0] - 2026-08-12

**Motor Sem Falso Positivo — os detectores rodavam, passavam, e mediam outra coisa.** Um deles acusava **74% de temas presentes** porque comparava `snake_case` contra um documento escrito em `kebab-case`; outro reportava o `core/` inteiro como desaparecido em toda execucao; o hook de saida alarmava sobre o numero que o proprio comando sugerido **produz**; e um `type` fora do catalogo apagava **81% das arestas declaradas** sem uma linha de aviso. Nenhum deles falhava — todos passavam, e e por isso que sobreviveram.

### Fixed

- **`root_agents_md_stale` compara o DIRETORIO, nao o slug do topico.** Ele montava `core/{canonical_topic}/` e procurava a string literal no mapa raiz: `canonical_topic` e snake_case (`solution_design`) e o disco e o curator escrevem kebab (`core/solution-design/`) — **a string procurada nunca podia existir**. Medido: **14 de 19 temas acusados estando presentes (74%)**, cada um com 2 a 10 ocorrencias reais no mapa. Trocar `_` por `-` conserta 11 e deixa tres, porque em tres casos o topico e batizado do nome da CAPACIDADE e a pasta do nome do CONTEUDO (`brand_identity` → `core/brand/`) — a mesma assimetria que a Categoria AC (v1.90.0) documenta para o nome dos findings. A correcao que dispensa os casos especiais e nao envelhece: **o diretorio ja esta no mesmo registro que o laco itera**. A ironia que fecha o argumento: o detector nasceu na v1.85.0 para dar a promessa de automacao um finding **quando ela nao se cumpre** — e emitia o finding **inclusive quando ela se cumpria**.
- **`incremental.missing` deixa de reportar o `core/` como desaparecido.** `classify_changes` rodava **antes** do merge dos `.md` de `core/`, e os dois conjuntos sao gravados **juntos** na tabela `files`: no run seguinte `prev_files` trazia o total, `scanned` trazia so o Brain, e a diferenca era carimbada `missing`. Medido: `{"unchanged": 558, "changed": 0, "new": 0, "missing": 415}` — **um grafo que nao mudou nenhum arquivo nao perde 415**; conferidos 973 paths contra o disco, **973 de 973 existiam**, e `missing` era exatamente o tamanho do `core/`. O dano e de sinal: **o contador que existe para detectar desaparecimento era o unico que nao conseguia detecta-lo**, porque ja estava saturado. O comentario do proprio merge declarava a intencao que a ordem quebrava.
- **O hook de saida para de alarmar sobre `stale` isolado — e prescreve POR CATEGORIA.** `stale` nao se acumula fora do grafo: e **calculado** pelo rebuild, e a doutrina de ancoras (v1.89.0) registra que **reconciliar o AUMENTA** — "a assinatura esperada do sucesso". Medido duas vezes: 709 stale (633 `empirical_anchor`) com `broken: 0` emitidos **minutos depois** de um rebuild bem-sucedido; e 1.049 noutro projeto, **73% de uma classe que o rebuild nunca resolve**. Seguir a sugestao devolvia o mesmo numero: um laco estavel de ruido. O gatilho passa a ser a **persistencia** (`consecutive_stale_runs >= high`), instrumento que existe desde a v0.13.0 e que o hook lia **zero vezes**; e a saida acionavel passa a ser uma por classe, terminando em *"nenhuma acao necessaria"* quando e o caso. **Um detector correto com prescricao errada e pior que nenhum detector, porque gasta a atencao que o detector certo vai precisar.**
- **`manual_edges` com `type` fora do catalogo AVISA, com sugestao por proximidade.** O rebuild valida com rigor o ALVO de uma aresta e **nao validava o TIPO** — e o tipo e o que define a semantica. Medido: **47 declaradas, 9 materializadas, 38 perdidas em silencio (81%)**, todas com um `type` plausivel e inexistente, atravessando **tres ondas, dois `wave-review` aprovados e uma duzia de rebuilds com `broken: 0`**. A assimetria medida na mesma sessao e o argumento: apontar para um diretorio produzia `new_broken: 1` na hora; usar um tipo inexistente nao produzia nada. E o efeito colateral era invisivel — o back-fill de `consumers[]` deriva das arestas, entao 38 alvos nunca receberam o back-link e *"quem consome X?"* devolvia resposta errada **e completa**. A v1.85.0 entregou `source_type_discarded` para `sources[]` e nao estendeu aqui; pior, a mensagem daquele aviso **mandava usar esta rota**. Reconciliada.
- **`partial_canonization` para de acusar rodada datada e passa a honrar o silenciador.** Duas cegueiras, ambas medidas. **(i)** Toda capacidade de rodada datada materializa `pointed_from_briefing: false` **por contrato**, entao toda segunda invocacao num topico canonizado disparava — **por funcionar corretamente** —, com o numerador congelado e o denominador subindo (`(6/12)` → `(6/27)`: 21 artefatos falsamente acusados). E a cura sugerida proporia adotar rodadas que o operador nunca aprovou, **inclusive uma rodada que SUPERA outra**. Agora agrupa por rodada: rodada toda `false` e rodada **nova**. **(ii)** O detector lia so `state` e ignorava `silence_canonization_alert` — dos 37 artefatos acusados em tres temas, **27 eram decisao declarada por escrito** (73% de FP sobre decisao fundamentada **e mais antiga que o detector**). A assimetria fecha: a v1.94.0 introduziu `silenced_with_open_p0`, que **cobra** o silenciador — o plugin sabia ler o campo; so nao o honrava quando ele estava legitimamente ligado.
- **Rodada datada IMUTAVEL nao recebe mais acao impossivel** (`drift_class: drift_by_design`). `immutable_run: true` era obrigatorio em **seis** schemas e tinha **zero leitores**: o indice imprimia *"revisar se o briefing absorveu OU se o core precisa atualizar"* — as duas saidas inexistentes. Medido: das 692 linhas que o piso reduziu a 22, **as 22 eram exatamente as que nenhuma rodada futura poderia reduzir**; e 16 delas cobravam uma rodada **ja superada** horas antes. *"Cobranca impossivel" se reconhece como ruido; "cobranca de trabalho ja feito" convida a refaze-lo.*
- **O apendice externalizado deixa de ser acusado de fragmento omitido.** A v1.91.0 reconheceu `iteration_log_path` como padrao legitimo e declarou o apendice **fora** do conjunto coeso; `cohesive_set_malformed` nao consultava o campo — que o **proprio motor ja lia** para escolher a faixa de 70% do teto. Medido: quatro avisos por rodada sobre uma exclusao declarada em **tres lugares**, com as duas saidas disponiveis ambas erradas (incluir em `parts[]` afirmaria que ler o changelog e pre-condicao para entender o produto; mover quebraria o ponteiro que a v1.91.0 acabou de reconhecer).
- **A fatia de ancora e normalizada pelo CORPO, nao pela fronteira.** Remover uma secao **posterior** move a fronteira final da anterior, e o texto extraido muda **sem que um caractere dela mude**: `semantic_drift` em secao byte-identica, o piso da v1.89.0 deixando de valer, severidade escalando. O laco e o que torna grave: **a fragmentacao e exatamente o que `substrate_ceiling_approaching` recomenda** — seguir a remediacao correta produzia o falso alarme que o piso existe para impedir. Medido: 692 linhas, 682 rebaixadas, **10 permanecendo `high` — 8 saindo de uma parte fragmentada e 5 em arquivos com zero linhas alteradas em `git diff`**, com um par decisivo de arestas na mesma distancia e desfechos opostos.
- **Caminho ABSOLUTO preserva a barra inicial na projecao.** O `strip("/")` comia a raiz de arestas `consults_canonical` (`target_class: external`, sempre `valid`): a aresta era gravada valida com um caminho que **nao resolve de lugar nenhum** — nem absoluto nem relativo ao Brain. E a consequencia atravessava o mecanismo que a regra 15 do `lens-output-schema` construiu **sobre caminho absoluto**: o revisor que lesse pela projecao, que e o que graph-first manda, testava um caminho inexistente.
- **`broken_cause: target_is_directory`** — o enum tinha dois valores e um diretorio existente nao e nenhum deles: o operador recebia *"artefato nao encontrado"* para um caminho que o `ls` encontra. **O erro e induzido pelo proprio substrato** (os temas de `core/` sao apresentados como pastas em toda a documentacao). Diretorio com **um unico `.md`** ou com `README.md` resolve sem adivinhacao e avisa (`anchor_target_is_directory`, `low`); so a ambiguidade real quebra, e com a causa certa.
- **`.refresh-backup/` fica fora da guarda de escrita, e o padrao com barra casa em qualquer nivel.** A v1.94.0 manda criar o snapshot **dentro** de `core/`, e o hook injeta cabecalho canonico em qualquer `.md` que passe por Write/Edit: escrever nele **corrompe a copia cuja integridade byte a byte e o unico proposito**. E o matcher comparava padrao-com-barra apenas contra o primeiro nivel — `vendor/` nao excluia `core/{tema}/vendor/`, e o `.coreignore` nao valida padroes contra o disco, entao **a tentativa de conserto pela intuicao nao consertava e nao era avisada**. *(Nota de escopo: o roster nunca esteve exposto por este caminho — `glob(**)` do Python nao entra em diretorio oculto. A exposicao real era a escrita, e e ela que a release fecha.)*

### Added

- **`frontmatter_warnings[].severity`** (`high | medium | low | info`) com a lista **ordenada por gravidade** e tabela canonica `WARNING_SEVERITY`. A lista era plana, com o tipo concatenado dentro da string: defeito estrutural e aviso informativo chegavam com o mesmo peso. Medido: 20 avisos de tres classes, com `cohesive_set_malformed` (leitura parcial **silenciosa** de conjunto coeso) misturado a 15 avisos de teto — e o relato de campo e a prova do custo: *"o detector de banner malformado disparou em 21 arquivos, ao longo de sete ondas, e eu nunca agi, porque ele chegava misturado a 13 avisos informativos"*. **Um aviso que nao se distingue de ruido e um aviso que nao existe.**
- **Grupo (ap) de self-test** — os quatro matadores de falso positivo, **cada um com a sua contraprova** (tema de fato ausente continua acusado; arquivo removido de verdade continua contado; `type` valido nao gera aviso; irmao fora do backup nao e excluido). E o sub-teste `(e)` do hook de drift foi **reescrito**: ele exigia re-alerta sobre `stale` qualquer — **encodificava o defeito** —, e agora a mesma insercao tem de ficar silenciosa, com o re-alerta vindo so da persistencia. **Sete mutantes, sete mortos.**

### Counts

92 agentes, 121 skills, 93 schemas, 83 templates, 112 migracoes. **Schema do grafo 1.10 → 1.11** (`broken_cause` ganha `target_is_directory`).

**Affects materialized projects: SIM — migracao REGENERATIVA.** Uma acao: `/brain-map rebuild`. **Nenhum `.md` e tocado.** Esperar **queda grande de ruido**: `root_agents_md_stale` deixa de acusar temas presentes, `incremental.missing` volta a zero, e o hook de saida silencia sobre `stale` nao-persistente. **A queda nao e melhora de saude do substrato — e mudanca de instrumento**; nao comparar series atraves da virada. Esperar tambem avisos **novos** de `manual_edge_type_unknown`, que sao arestas que voce declarou e nunca existiram. `migrations/v1.94.0-to-v1.95.0.md`.

---

## [1.94.0] - 2026-08-10

**Catalogos Honestos — os registros transversais afirmavam mais do que sabiam, e negavam o que nao tinham medido.** Um dominio era `active` ou `not_applicable`, e **a aplicabilidade parcial e a regra, nao a excecao**: marcar `active` perde a informacao sobre o que **nao** se aplica; marcar `not_applicable` **nega** as sub-areas que valiam. `related_lenses[]` cumpria o minimo do schema e assim **afirmava um consumo que a propria taxonomia negava**. E `axis_id`, chave canonica desde a v1.78.0, vivia **so dentro da prosa**: `deferred_axes[]` apontava eixos e **nada podia conferir se o eixo apontado existe**.

### Added

- **`partially_applicable` + `inapplicable_areas[]`** nos catalogos applicability-gated (devops, security, data, compliance). O binario obriga uma escolha que **perde informacao dos dois lados** — e a saida que quase todo mundo toma (`active`) e a que apaga o que **nao** se aplica, fazendo a lente a jusante cobrar o que nunca fez sentido cobrar. **`revisit_when` e o que separa exclusao de decisao permanente:** uma sub-area excluida porque *"nao ha multi-tenancy hoje"* volta a valer no dia em que houver, e sem o gatilho registrado **ninguem reabre** — a exclusao vira invisivel e permanente por inercia.
- **`related_lenses[]` derivado da matriz** de consumo do proprio catalogo (+ `related_lenses_exceptions[]` para omissao **declarada**, e a **Categoria AD** no coherence-check com contraprova obrigatoria). O schema declarava um **minimo**, e o minimo virou o valor. **Cumprir o minimo afirma um consumo que a propria taxonomia nega** — o artefato diz duas lentes enquanto a matriz, no mesmo repositorio, lista sete. E a consequencia e exatamente o que o campo existia para evitar: o `briefing-ingest` le `related_lenses[]` para anunciar **quais lentes sao afetadas** por uma canonizacao, e anuncia duas onde deveria anunciar sete — **as cinco restantes nao sabem que ha substrato novo, e nenhuma sabe que perdeu alguma coisa**.
- **`foresight_measures[].state` (`open | modeled | propagated`) + `silenced_with_open_p0`.** O par `[declarado|foresight, P0/P1/P2]` dizia de ONDE a medida veio e QUANTO importa, e **nao dizia o que aconteceu com ela**: aberta, modelada e propagada eram **indistinguiveis no registro**, e a leitura natural do leitor a jusante e a mais pessimista ou a mais otimista — nunca a verdadeira. E a combinacao **proibida**: o silenciador de alerta existe para um caso legitimo (o tema e pre-canonical **por decisao**), mas silencia o aviso **inteiro** — com uma P0 em aberto, ele deixa de suprimir ruido e passa a **suprimir sinal**. A cura nao e apagar o silenciador: e resolver a P0 ou rebaixa-la com razao.
- **`_core/DECISION_AXES_INDEX.md` — a segunda saida derivada do `/derive-dag`** (`{axis_id, lens, label, source}`, **1.546 eixos**). `axis_id` e canonico desde a v1.78.0 e vivia **apenas dentro da prosa**: nao havia de onde resolve-lo. `deferred_axes[]` aponta eixos, e **um deferral para `axis_id` inexistente era indistinguivel de um legitimo** — o campo prometia fechar um laco e nao tinha com o que. **`source` torna a reescrita de rotulo legivel:** o id deriva do par (lente, rotulo), entao reescrever o rotulo **muda o id**, e com a fonte ao lado o diff mostra `id_velho -> id_novo` **na mesma fonte**, em vez de *"um eixo sumiu e outro nasceu"*.
- **`axis_id_collision`** — duas linhas cujo id colide nao sao dois eixos: sao um duplicado, ou dois que a chave nao distingue, e nos dois casos tudo que aponta por `axis_id` aponta para uma **ambiguidade**. **O indice achou uma colisao real na primeira rodada**, no proprio Portal: a lente 08 tinha **duas linhas com conteudo identico**, diferindo so por parenteses no rotulo. A duplicata existia ha versoes e nenhuma verificacao a alcancava, porque **nada comparava eixos por chave**. Removida — a contagem caiu de 1.547 para **1.546**, e a queda e a correcao.
- **O laco de `deferred_axes[]` fecha nos dois lados:** o `decision-axes-gate` passa a **apresentar** os eixos ja deferidos rio acima ao montar o `_dag.md` da onda (um eixo que tres capacidades deferiram **nao e** o mesmo eixo que ninguem encontrou, e a diferenca era invisivel no gate), e o `wave-reviewer` cobra `deferred_axis_unabsorbed`. Ambos reportam `deferred_axis_unresolvable` quando o id nao resolve no indice.
- **Grupo (ao) de self-test** — a combinacao proibida, com **tres contraprovas** (estado, prioridade e ausencia do silenciador discriminam). Quatro mutantes, quatro mortos.

### Fixed

- **O `refresh` mostra PRIMEIRO o que ele apagaria.** O diff tem duas metades com riscos **assimetricos**: o que a proposta acrescenta (pior caso, ruido) e **o que o artefato tem e a proposta nao** — a **unica** metade onde ha perda —, e era a que o formato nao destacava. Ela vem primeiro, com a pergunta certa: *"ficou de fora porque deixou de valer, ou porque a passada nova nao o encontrou?"* — casos identicos no diff, decisoes opostas. Entram tambem **blocos protegidos** `<!-- humano:inicio/fim -->` copiados verbatim (perder anotacao humana e a forma mais desmoralizante de perda, porque foi trabalho **humano** e o refresh a apaga em silencio) e **snapshot pre-refresh** em `.refresh-backup/{run-id}/` — o custo e uma copia; a alternativa e depender do git ter sido commitado **antes** de uma operacao rodada justamente porque se estava iterando.
- **Ordem de reconciliacao declarada.** As skills transversais dizem que os substratos sao **materializados independentemente** — verdade para a **materializacao**, **falso para o refresh**: refrescar na ordem errada faz o tema novo herdar o estado **antigo** do insumo, e o resultado **parece atualizado porque o carimbo e novo**. O refresh passa a verificar o carimbo dos insumos declarados.
- **Gramatica dos glifos ①–⑭.** Reservados aos 14 Integration Planes, e numa celula de habitacao **o glifo AFIRMA e nunca nega**: celula vazia e *"nao afirmado aqui"*, **nao** *"nao habita"*. Ler o branco como negacao **transforma falta de informacao em informacao**. E a **autoridade tabela-vs-prosa** passa a ser declarada no proprio artefato — o caso medido: uma recontagem **mecanica** deu **cinco unidades a menos** que a prosa, e **a tabela estava certa**; sem a declaracao, quem reconta mecanicamente conclui que **errou** e "corrige" o metodo certo para reproduzir o numero errado.

### Counts

92 agentes, 121 skills, 93 schemas, 83 templates, 111 migracoes.

**Affects materialized projects: SIM — migracao REGENERATIVA.** Uma acao: `/brain-map rebuild`. **Nenhum `.md` e tocado.** `silenced_with_open_p0` so dispara em artefato que **declare** `foresight_measures[]` — substrato legado sem o bloco conta **zero** e nao vira achado no dia do upgrade. `migrations/v1.93.0-to-v1.94.0.md`.

---

## [1.93.0] - 2026-08-10

**QA Soberano — o relatorio de QA nao sabia nomear a origem mais consequente de um teste, e o zero mais tranquilizador podia ser o mais vazio.** O enum de origem cobria cenario, invariante, SLO e item de DoD, e **nao cobria o criterio de aceitacao** — a unica fonte que a spec declara como **condicao de entrega**. E o plugin cobrava determinismo do lado **estocastico** com rigor enquanto assumia o **deterministico** como resolvido: medido na mesma arvore, sem uma linha de codigo diferente, **510/510 verdes numa execucao e 509 + 1 vermelho noutra**.

### Added

- **`acceptance_criterion` como origem de primeira classe** no `qa-report` (+ `ac-<id>` em `failures[].derived_from`, `coverage.acceptance_criteria_covered/_total`, e o `qa-orchestrator` espelhando o vocabulario). Medido: **33% dos casos de um ciclo** derivavam de um criterio de aceitacao e entravam como `scenario` ou `dod` — a origem mais proxima que o enum admitia. **O dano nao e de rotulo:** reportada como falha de cenario, a falha de um criterio de aceitacao **some do computo que decide a entrega** e aparece no de comportamento — o relatorio afirmava cobertura de comportamento e ficava **mudo sobre a condicao de entrega**.
- **`definition_of_done[]` estruturado** no slice-spec `{id, statement, source_lens, qa_verifiable, verifiable_at, owner}`, com **ancoras `#dod-{id}` que agora RESOLVEM** (e `#ac-{id}` junto). O `qa-report` contava `dod_items_covered`/`_total` desde a v1.57.0 e citava `#dod-{id}` — e **nada produzia nem os ids nem a estrutura que esses contadores pressupunham**: o contador media uma populacao que o schema nao definia, e a ancora era **promessa nao resolvivel**, a forma mais silenciosa de rastreabilidade quebrada (quem a tenta descobre que nao funciona e **desiste de escreve-la**; a aresta nunca chega ao grafo e nada acusa a ausencia). **`verifiable_at` e o campo que muda comportamento:** sem ele todo item e implicitamente cobrado na implementacao, e os decidiveis so no merge ou release ficam **impossiveis de fechar honestamente** — o desfecho previsivel e o verde vazio. Os **quatro** consumidores na mesma release (`/implement` passo 8, `spec-reviewer`, `qa-orchestrator`, `qa-report`).
- **`test_cases[]` — o historico que `previous_run_id` exigia e ninguem guardava.** O campo existe desde a v1.58.0 e era **incomputavel**: o relatorio persistia **so as falhas**. Para preenche-lo, o agente tinha de **fabricar historico**. **Um campo cuja unica forma de preenchimento e a invencao e pior que um campo ausente**, porque parece lastro.
- **`execution{order_independent, exclusive, concurrency, platform}`.** `unknown` e resposta **honesta**; o que o campo impede e o `true` sem prova. E `exclusive` nomeia uma incompatibilidade **de construcao**: enquanto uma mutacao de injecao esta aplicada, qualquer processo concorrente que leia a arvore ve o estado mutado — rodada com injecao que nao declara exclusividade produz **vermelhos que ninguem consegue reproduzir**.
- **Protocolo anti-vacuidade no `qa-executor`** — quatro guardas contra a mesma classe (**resultado que parece prova e nao e**): **(1) controle positivo** antes de todo zero/verde, porque um zero e compativel com *"procurei e nao ha"* **e** com *"nao procurei"* — zero sem controle entra como `inconclusive`, nunca `passed`; **(2) plataforma literal**, porque `grep -P` existe no GNU e **nao** no BSD e um comando que "nao encontrou nada" por incompatibilidade de userland e **indistinguivel** do que nao encontrou porque nao ha; **(3) prova de nao-cache** — *"FULL TURBO"* em **114 ms** para centenas de casos reporta o cache, e o numero e verdadeiro sobre a coisa errada; **(4) skip e terceira coluna**, nunca a segunda.
- **`test_fidelity_gap` — a 21ª categoria, e a que protege as outras vinte.** Todas elas assumem que *"o teste esta verde"* significa alguma coisa. Este cobre o teste que **passa** e **nao verifica a proposicao do proprio titulo**: (1) asserção mais **estreita** que o titulo; (2) variavel sob teste **≠** objeto da proposicao; (3) asserção sobre valor que o **proprio teste construiu** — a mais comum e a mais convincente, porque testa o **construtor do teste**, nao o sistema. **Sete instancias medidas em duas fatias, todas invisiveis sem injecao.**
- **`unfalsifiable_assertion`** — asserção verdadeira **por construcao** (`expect(true)`, `typeof` sobre literal, `toBeDefined()` sobre valor recem-atribuido). **O agravante e o que a torna dificil de ver:** ela costuma vir **sob um comentario que afirma ser a guarda** — o leitor le o comentario, ve uma asserção logo abaixo, e para.
- **`falsification_harness` em `artifact_kinds`**, exigindo **runner declarado** do `impl-devops`. O arnes era citado como autoridade — *"o canario garante que isto seria pego"* — **quatro vezes num unico ciclo** e **nao tinha runner nenhum**. Um canario que ninguem roda e um **canario morto na gaiola**, e ele e invocado precisamente quando se quer confianca.
- **Paridade de locale + `monolingual_guard_in_multilocale_scope`.** O dado esta em **oito schemas** e nada o comparava com a implementacao. A segunda verificacao e a que engana: uma guarda que **itera sobre todos os locales** aplicando dentro do laco um criterio de **uma lingua** — laco sobre **13 locales** com regex numa lingua = **12 desguardados vestidos de cobertos**, e a contagem de verificacoes executadas esta **certa**, o que impede que qualquer numero revele o problema. A cura nem sempre e traduzir a guarda: pode ser **tirar o laco**, porque o dano esta na **afirmacao de cobertura**.
- **Premissas expiradas (consultivo)** em `/status` e `/readiness`. `suggested_actions[].owner_phase` era escrito e **nunca lido de volta**. Quando a fase-dona executa depois da devolucao, o achado esta num de dois estados e **nada os distingue**: absorvido em silencio (inflando a divida) ou **atravessou** a execucao da fase que deveria resolve-lo (a devolucao falhou, sem aviso). Compoe com `finding_unabsorbed` (v1.81.0): aquele cobre o lado **estatico**, este o **temporal** — *"ja tiveram a chance"*, nao *"ainda nao absorveram"*.
- **Grupo (an) de self-test** — `#dod-*` resolve por prefixo e `#ac-*` pela chave `criterion_id` (que `\bid:` **nunca casava**, porque a fronteira de palavra falha depois do `_`), com **tres contraprovas**: ancora inexistente, prefixo trocado e **id neutro** continuam quebrando. Tres mutantes, tres mortos.

### Counts

92 agentes, 121 skills, 93 schemas, 83 templates, 110 migracoes.

**Affects materialized projects: SIM — migracao REGENERATIVA.** Uma acao: `/brain-map rebuild`. **Nenhum `.md` e tocado.** Esperar arestas `#dod-*`/`#ac-*` que estavam **quebradas** passarem a `valid` na primeira rodada — a melhora e do **indexador**, nao do substrato. `migrations/v1.92.0-to-v1.93.0.md`.

---

## [1.92.0] - 2026-08-10

**Task Com Historia — o registro guardava o estado e perdia o episodio.** Uma task tinha **um** terminal (`done`) e nenhum lugar para o que aconteceu no caminho. A entrada em `blocked` exigia razao desde a v1.58.0; **a saida nao exigia nada**. As injecoes que provam que a verificacao **olha** — 15 a 20 por ciclo — nao eram registradas em lugar nenhum. Os desvios — 17 por ciclo — nao tinham campo. E a revisao comparava **documento com documento**: lia o comando declarado, lia o resultado declarado, e nunca rodava.

### Added

- **`superseded` — o segundo terminal, com as duas metades na MESMA release.** Uma task pode terminar porque o trabalho dela **deixou de ser necessario** (fatia rescoped, irma que a absorveu, premissa que caiu). Sem terminal para isso ela ficava `blocked` indefinidamente — e `blocked` significa *"parou e precisa de acao"*, **o oposto exato** do que aconteceu. **A consequencia nao era so semantica:** a delivery inteira ficava eternamente nao-implementada por causa de uma task que ninguem deveria retomar, e `deliveries_implemented` mentia para baixo sem que nada apontasse a causa. `superseded` **nao** e `done` disfarcado — `done` afirma que o trabalho foi feito, `superseded` afirma que **nao deve** ser —, e exige `superseded_by`, sem o que o status vira lixeira: a task some da contagem **levando junto a razao de ter existido**. O enum aqui e `TERMINAL_TASK_STATUS` em `hooks/brain_rebuild.py` entram juntos; enum admitido de um lado e ignorado do outro e o defeito que a disciplina deste trem existe para impedir.
- **`unblocked_at` + `unblocked_by[]` + `history[]`.** Retomar e **o ato que mais precisa de justificativa**: alguem julgou que a causa da parada deixou de valer, e e esse julgamento que a proxima pessoa audita quando o mesmo bloqueio voltar. E `history[]` resolve um efeito colateral **nao intencionado da regra 17** (`status` = campo unico, escritor unico — que esta certa): ao sair de `blocked`, o escritor **precisa** limpar `blocked_reason`, senao o par mente — e **a limpeza apaga o episodio**, deixando tres ponteiros pendurados no nada (por que parou, quanto tempo, o que resolveu). `history[]` e append-only e **nunca e lido para decidir o estado atual**: uma fonte, um escritor, preservados. E o que torna respondivel a pergunta que nenhum registro respondia — *"quantas vezes esta fatia parou pelo mesmo motivo?"*.
- **`injections[]` com GUARDA DE ATERRISSAGEM.** Injetar defeito e o **unico** jeito de distinguir *"a verificacao passou"* de *"a verificacao nao olhou"*, e o ciclo ja fazia isso — **15 a 20 por ciclo, todas invisiveis** no artefato. Pior: **as assimetrias sao o argumento mais forte que a task tem** (*"M1 ficou vermelha e M2 ficou verde"* prova que a suite discrimina **e** prova qual parte dela nao discrimina), e era exatamente o que se perdia. **E a guarda protege todos os outros campos:** uma injecao que nao foi aplicada produz `0 failed`, **indistinguivel** de uma suite que detectaria o defeito — e o modo de falha e comum e silencioso (patch que nao aplica, arquivo errado, cache, build nao refeito). `landed: true` exige `landed_evidence`; `landed: false` torna o resultado **invalido**, nunca "detectado".
- **`deviations[]` — presente com medicao, distinto de deferral.** Medidos **17 por ciclo**, sem lugar: ou viravam `deferred_work[]` — e **sumiam do escopo corrente**, porque deferral e promessa de depois — ou viravam nada. Desvio e *"foi feito diferente do especificado, **eis o numero**"*, com `measured_at` (fato datado, nao intencao) e a mesma regua de `contract_pinned`: se um contrato modelado **exigia** o comportamento, nao e desvio legitimo — e o `*_fidelity_gap`.
- **`environment_required[]` + `verification_environment`.** Um teste que **nao encontra** o ambiente que exige **passa** — o skip por dependencia ausente e a forma mais barata de verde falso que existe, e nao deixa rastro. Lista vazia e **afirmacao** (*"nao exige nada"*), nunca default silencioso. E `both` exige evidencia **dos dois lados**: verde de laptop que o CI contradiz so e detectavel se o artefato disser onde a medicao foi feita.
- **`premise_refuted` — o quarto veredito.** Os tres existentes cobrem *"esta certo"*, *"o codigo esta errado"* e *"a spec esta desatualizada"*. Faltava o caso em que **a premissa do DoD e falsa**: o item pede algo impossivel porque o mundo que ele pressupoe nao existe. Nao e spec desatualizada (a spec descreve corretamente uma intencao que se revelou impossivel) nem codigo errado — e **sem o veredito, a saida facil e o verde vazio**, que e a saida que o incentivo empurra, porque as outras tres exigem admitir erro de alguem. Exige **a medicao que refuta** e devolve a fatia a fase competente (P3).
- **`harness_collateral_gap` — a regressao que a task revelou.** Deixar vermelho um teste de fatia anterior tem tres causas que pedem acoes **opostas**: `bug` (a task quebrou), `precondition_now_valid` (o teste antigo assumia falsa uma pre-condicao que a fatia nova tornou **verdadeira** — fato de modelagem que **sobe**, nao teste chato que se cala) e `obsolete_test`. Colapsa-las em "conserta o teste" **apaga informacao de modelagem**. Registro **sempre com a classe**.
- **`brain_staleness` no `/qa`.** Desde a v1.75.0 toda afirmacao quantitativa carrega o **instrumento** que a produziu — precisamente para poder ser re-executada —, e **nada a re-executava**: os numeros envelheciam dentro do proprio ciclo, muitas vezes por tasks da mesma fatia, e seguiam sendo lidos com autoridade de fato canonico. O `/qa` **ja tem `Bash`** e ja esta rodando comandos: o passo custa o tempo dos comandos e nada mais. Severidade `high` quando o numero sustenta um `covers.closes` ou criterio de aceitacao — ali ele nao e informativo, e **premissa de fechamento**.
- **`verification_command` + `verification_last_run` no local-ADR.** `enforced_by` (v1.80.0) cobre o que **forca** a decisao a valer; faltava o que a **derruba** quando o mundo muda. Um ADR local afirma fatos sobre o sistema, e eles apodrecem: o de maior consequencia observada apodreceu em **oito horas** e continuou governando decisoes por dias, porque nada no registro dizia como conferir. Veredito `refuted` **nao e falha da verificacao** — e o ADR cumprindo a funcao.
- **Atestacao que SELA obrigacao.** `human_ack` tinha **dois usos que pareciam um so**: o item **inerentemente** de julgamento humano (nada e devido) e o item que **seria mecanizavel** e cujo verificador ainda nao existe — este segundo e uma **promessa**, e promessas nao registradas evaporam: a task fecha `done`, a atestacao fica no artefato, e o item volta a ser atestado a mao na fatia seguinte, **indistinguivel do caso legitimo**. `seals_obligation` + `obligation{what,owner,trigger}` propaga ao roadmap pela mesma ponte do DEFER e e cobrado no `/status` §7.2 **com payload**, ate a quitacao.
- **Grupo (am) de self-test** — `superseded` fecha a delivery, com **duas contraprovas** (`blocked` e `pending` continuam nao fechando). Dois mutantes, dois mortos.

### Fixed

- **A revisao passa a comparar o DECLARADO com o MEDIDO — e quem mede nao e o revisor.** Ate aqui a revisao comparava documento com documento: um comando cujo resultado esperado e `# ZERO` e que na execucao devolve `3` atravessava a revisao inteira. **Este foi o item de melhor relacao custo/beneficio do catalogo** — o comando ja esta escrito, o resultado declarado ja esta escrito, e rodar custa segundos. **A divisao respeita a fronteira de invocacao (v1.88.0):** o `impl-reviewer` e read-only por desenho (sem `Bash`), e instrui-lo a rodar comando faria a instrucao **falhar em silencio**. O **orquestrador** (`/review` passo 4.5) mede; o revisor julga — `verification_command_unrun`, `verification_result_mismatch` (com **o numero medido dentro do finding**) e `local_adr_unverified`. Comando nao executavel sai da lista **com causa declarada**, como o `capability_probe` (v1.83.0): indisponibilidade nunca entra como verde.
- **Criterio de aceitacao nao e delta numerico.** *"A suite passa de 508 para 512 testes"* parece preciso e **e o oposto**: nao afirma propriedade nenhuma do produto — transcreve um numero de uma execucao passada, e **quatro testes que nao verificam nada o satisfazem tao bem quanto quatro que verificam tudo**. E ele **quebra por motivo certo**: uma fatia irma que acrescenta um teste o derruba sem que nada esteja errado, e o desfecho e sempre atualizar o numero — **manter o criterio vivo e o mesmo ato que o esvazia**. Agora `property_asserted` e obrigatorio e o numero, quando informativo, vira `expected_delta` (contexto **derivado**, nunca a afirmacao). `acceptance_criterion_is_transcribed_number` (`high`) no `spec-reviewer`; a cura e **reescrever, nao remover**.

### Counts

92 agentes, 121 skills, 93 schemas, 83 templates, 109 migracoes.

**Affects materialized projects: SIM — migracao REGENERATIVA.** Uma acao: `/brain-map rebuild`. **Nenhum `.md` e tocado.** Os campos novos sao **null-ate-usar** e a leitura e no-op quando ausentes; o unico efeito imediato e que uma delivery com task `superseded` passa a **contar como implementada**. `migrations/v1.91.0-to-v1.92.0.md`.

---

## [1.91.0] - 2026-08-10

**Substrato Sob Teto — o P19 declarava um teto duro e a gramatica que o remedia, e nada media a distancia ate ele.** A consequencia nao e o estouro em si: e **quando** ele acontece. A colisao chega **sempre no meio de outra operacao** — e a escrita que acrescenta o conteudo que estoura o limite —, obrigando a reestruturar substrato (escolher eixo de split, criar partes, reescrever N frontmatters e N banners) exatamente quando o trabalho que motivou a escrita esta em suspenso. Um projeto colidiu **tres vezes**; a terceira exigiu mover 12.748 bytes para arquivo **antes de comecar** a ingestao.

**E havia uma contradicao de regras que o tempo garantia:** o `## Historico de Iteracoes` e **append-only por regra** — "nunca remover entradas anteriores" — e vive dentro de um arquivo com **teto duro**. Um log que so cresce sob um teto que nao cede colide **sempre**; a unica variavel e quando.

### Added

- **`substrate_ceiling_approaching` — o aviso PREVENTIVO, em duas faixas.** **80%** para substrato comum; **70%** para o que declara `growth: append_only`, porque ali o crescimento nao e eventual, e a regra. Report-only: nao entra no filtro `malformed` e nao fecha portao nenhum — ele existe para que a reestruturacao seja **agendavel**, que e a diferenca inteira. Cobre tambem o `metadata.yaml`, que **nao e `.md`** (excecao do P15) e por isso escapava do teto, embora seja lido por **praticamente todo agente write-enabled** para resolver a track ativa: um caso medido chegou a **343 kB**, e cada leitura de `active_track` carregava a historia inteira junto.
- **`growth: append_only` + `iteration_log_path` no briefing — com leitor que os DISCRIMINA.** `iteration_log_path: null` (default) significa que o log vive dentro do proprio arquivo; preenchido, significa que o apendice foi **externalizado** para `briefing/iteration-log/NN-{faixa}.md`. O motor le os dois e **muda a cura oferecida**: externalizar quando ainda nao ha caminho, rotacionar quando ja ha. Campo sem leitor e declaracao; estes tem.
- **O apendice externalizado NAO e parte do conjunto coeso** — declarado no protocolo. **A unica remediacao que o P19 oferecia era semanticamente errada aqui:** a fragmentacao coesa existe para partes que **devem ser lidas juntas** (banner + `must_read_together_with[]` + `partial_substrate_read` para quem le parcial), e **um changelog cronologico e o oposto exato** — as entradas antigas sao frias por natureza, e ninguem precisa ler a Iteracao 3 para entender a 15. Aplicar P19 a ele produziria um conjunto coeso cujas partes **nao sao coesas**, e o banner mentiria. O mesmo eixo vale para `plugin_version_history[]`: **o indice fica, a historia vai para artefato proprio** — e mover nao e editar, entao a imutabilidade do array e preservada.
- **Verificacao de capacidade PRE-VOO no `briefing-ingest` (§7.4-bis).** O passo existente media **apos gravar** — quando o arquivo ja violou o teto e o conteudo ja esta la. A informacao necessaria estava toda disponivel antes: o agente escreveu o texto e sabe o destino; **o custo e uma soma**. E a escolha do **destino** tambem passa a ser medida antes: a folga dos candidatos entra no preview **junto** com o argumento semantico. (Medido: um destino aparentemente natural tinha 1.246 bytes de folga; o escolhido por argumento semantico tinha 28.737. Deu certo por raciocinio, nao por medicao — e nada no protocolo empurrava para la.)
- **`--fs-safe` / `--run-id` no `get_timestamp.py`.** Toda capacidade de rodada datada precisa de um run-id utilizavel como **nome de diretorio**, e **seis** delas o derivavam por cirurgia de string descrita **em prosa** dentro da propria skill (trocar `+00:00` por `Z`, depois `:` por `-`) — seis reimplementacoes da mesma regra a partir de uma descricao em linguagem natural, **sem validador de formato em lugar nenhum**. E como rodadas sao **imutaveis por invariante**, um erro de derivacao e **permanente**: nao ha refresh in-place para corrigir o nome de uma pasta que nao pode ser reescrita. Uma linha de codigo elimina as seis reimplementacoes e o modo de falha inteiro. Junto: a nota de **sessao que cruza a meia-noite UTC** — o run-id carrega a data anterior a da materializacao, e isso e **correto por desenho** (ele identifica a RODADA, nao o instante de cada gravacao); registrado porque, sem o registro, alguem "corrige" a divergencia aparente depois.
- **Grupo (al) de self-test — o teto DISCRIMINA duas faixas.** Cinco sub-testes com **duas contraprovas**: arquivo pequeno nao acusa (contra o detector pegajoso) e **70% SEM `append_only` fica calado** (contra o detector de faixa unica). Mais a prova de que `iteration_log_path` declarado **muda a cura** de externalizar para rotacionar. Tres mutantes, tres mortos.

### Fixed

- **A parte irma entra como remediacao — e como DEFAULT.** Ate a v1.90.0 a **fragmentacao recursiva era a unica opcao oferecida**, e ela e a de **maior ripple possivel**: transformar uma parte em indice do proprio sub-conjunto **muda o caminho de arquivo de todo conteudo que estava nela**, invalidando **toda** ancora que apontava para dentro. A parte irma nem era mencionada, e preserva **todos** os caminhos existentes. O numero que separa as duas e **derivavel do grafo numa consulta** (`reverse_index`) e agora e exibido. **Medido:** numa operacao real, a recursiva teria custado **62 artefatos de outro substrato apontando para as partes, em 182 arestas**; a alternativa custou **zero ancoras quebradas**.
- **O procedimento de "acrescentar uma parte" deixa de ser tacito.** Ele exige `total_parts` incrementado, entrada nova em `parts[]`, linha na tabela de navegacao e — **em cada uma das N partes existentes** — a irma nova em `must_read_together_with[]` **e** na lista em prosa do banner, porque o banner repete a lista. **Sao 2N insercoes distribuidas por N arquivos**; numa operacao real com N=14, **28 insercoes em 14 arquivos**, todas a mao. Documentado com a ordem de execucao que evita o estado intermediario ruim (criar a parte nova **por ultimo**), enquanto a mecanizacao nao existe. As asserções de `cohesive_set_malformed` (v1.85.0) sao a rede.
- **Campos obrigatorios POR `file_kind`** nos seis schemas de rodada datada. O header e um so, mas os arquivos **nao sao da mesma especie**: o `README.md` do topico e um **indice vivo** — precede a primeira rodada, sobrevive a todas, e reescrito a cada nova —, e cobrar dele os campos da rodada obriga o agente a **inventar** um `{run_id}` e a declarar `immutable_run: true` num arquivo que e reescrito por contrato: **duas afirmacoes falsas gravadas por obediencia ao schema**. O inverso e pior — sem obrigatoriedade por especie, um arquivo de rodada podia omitir o campo que o torna auditavel e passar. `n/a` passa a significar **nao declarar**, e nao "declarar vazio".
- **O CWD entra no comando de verificacao de manifesto de integridade.** Manifestos de dependencia vendorizada trazem caminhos relativos, e relativos **a que** quase nunca esta escrito. **O modo de falha caro nao e o erro barulhento:** quando existe, no diretorio errado, um homonimo com conteudo diferente, a verificacao roda ate o fim e reporta **digest divergente** — que tem uma leitura estabelecida, **adulteracao**. O operador investiga uma violacao que nunca houve. Agora o manifesto declara `verify-from` (relativo ao **repo-root**, a unica referencia estavel entre agente, operador e CI) e o comando e publicado **junto com o `cd`**; divergencia so e reportavel como adulteracao **depois** de confirmar o diretorio. Compoe com `.coreignore` (v1.90.0): **uma protege, a outra comprova**.

- **Higiene de exemplos: nome de projeto real removido da documentacao do plugin.** Sete ocorrencias — uma delas **dentro de pseudo-codigo de agente**, como literal de `path-prefix` onde o correto e o placeholder `{slug}` — mais exemplos em protocolo, schema, migracoes e changelog. Exemplo com nome concreto de projeto **vaza contexto de um cliente para todos os outros** e, no caso do pseudo-codigo, e pior que estetica: e uma instrucao literal errada num documento que o agente le como referencia. Substituidos por placeholder ou por descricao generica ("projeto materializado real"), preservando a medicao que cada exemplo carregava.

- **O plugin aplica a si mesmo o que prescreve.** `_core/PLUGIN_BRIEFING/parts/05-operacao-e-meta.md` chegou a **307 kB — mais de SEIS vezes o teto do P19** —, dos quais **213 kB eram narrativa de releases**: um segundo log append-only, com **58 entradas**, dentro de um fragmento de conjunto coeso. A divida estava **registrada desde a v1.48.0**, quando eram 126 kB, e cresceu **a cada release** desde entao — inclusive nas nove releases deste trem. Ela foi **externalizada** para `_core/PLUGIN_BRIEFING/release-narrative/`, em **6 faixas de versao** com `growth: append_only`, **fora** do conjunto coeso (`total_parts` continua **5**; `/brain-query cohesive` nao as retorna). **Nao foi fragmentada, e a distincao e o ponto da release:** a gramatica coesa afirmaria que as faixas devem ser lidas juntas, e elas nao devem. **Custo: zero ancoras quebradas** — nenhum artefato apontava para uma secao `#release-vX-Y-Z`, e foi essa medicao, feita **antes**, que autorizou a operacao. Verificacao: 58/58 secoes preservadas **byte a byte**. O bump-target **C12** passa a apontar para a faixa mais recente. **A divida residual (~95 kB) fica registrada com medicao, e nao deferida em silencio** — o peso e um TERCEIRO log append-only, embutido **como prosa sem subtitulos** dentro de `# Contrato Narrativo do Briefing` (~62 kB, ~18 paragrafos no formato *"o plugin ganha em vX.Y.Z"*). Ele nao entrou nesta release porque separa-lo exige **decidir paragrafo a paragrafo onde a doutrina termina e o anuncio comeca** — edicao de conteudo canonico, nao reestruturacao mecanica —, e misturar as duas operacoes trocaria uma mudanca conferivel por uma que exige releitura.

### Counts

92 agentes, 121 skills, 93 schemas, 83 templates, 108 migracoes.

**Affects materialized projects: SIM — migracao REGENERATIVA.** Uma acao: `/brain-map rebuild`. **Nenhum `.md` e tocado.** Esperar `substrate_ceiling_approaching` apontando divida real ja acumulada — e a cura **nao** e re-rodar o rebuild: e parte irma, externalizacao do apendice ou rotacao do historico, conforme a faixa. `migrations/v1.90.0-to-v1.91.0.md`.

---

## [1.90.0] - 2026-08-10

**Canonizacao de Mao Dupla — o plugin e generoso na ENTRADA e era omisso na MANUTENCAO.** Ele aceita tema de `core/` criado a mao, aceita arquivo acrescentado a pasta depois da canonizacao, e aceita canonizar qualquer topico. **Nao oferecia a porta de volta para nenhum dos tres.** A flexibilidade nao e o erro; o erro e ela nao vir acompanhada da obrigacao simetrica.

### Added

- **`maintained_by` no `core_index[]`** (`/skill` ou `manual`) + **`manual_reconciliation_required`** no `gap-radar`, como classe **propria**. Um tema sem capacidade escritora e **cidadao pleno** do mecanismo de drift — entra no indice, escala a cada bump do briefing — e **nenhum comando sabe reconcilia-lo**. Medido: **103 linhas, 17% do indice**, pertenciam a temas nessa condicao; a reconciliacao teve de ser feita a mao, aplicando o mesmo diff que um refresh aplicaria, **sem gate, sem verificacao e sem apoio de agente**. O indice mostrava o drift e nao mostrava que ele era **irremediavel por comando** — o numero prometia uma correcao que nao existia. O achado novo diz *"isto nao se conserta por comando"*, nao *"isto esta errado"*.
- **`partial_canonization`** — tema `canonized` com artefatos `pointed_from_briefing: false`. Tres consequencias se compoem: o arquivo **nao gera `empirical_anchor`** (o grafo nao o conhece como lastro), **nao entra no indice de drift** (nao ha versao a comparar), e **a lente nao e cobrada por consulta-lo** (a cobranca e ancorada em edges). O tema aparece como `canonized` no roster e no mapa raiz enquanto **uma fracao arbitraria dele e invisivel para a modelagem** — e o operador tem toda a razao em ler `canonized` como *"as lentes vao ler isto"*. **Acontece por default toda vez que um tema canonizado cresce**, que e o fluxo que o proprio plugin recomenda (`/{topic} enrich` e reentrante): **o anti-padrao nao e acidente raro, e o resultado do uso normal.** E o detector que existia olhava para o lado **oposto** — `unauthorized_canonization` acusa promocao manual **sem** ancora. O plugin vigiava a promocao indevida e ignorava a **nao-promocao** indevida, que e a silenciosa e portanto a mais perigosa.
- **`core/.coreignore`** (template `templates/core.coreignore`), lido por **dois** consumidores: o roster **e a guarda de escrita do hook**. **A segunda metade e a que importa.** Vendorizar dependencia dentro de `core/` e legitimo, e o hook injeta cabecalho canonico em qualquer `.md` sob `core/` que passe por Write/Edit — **corrompendo em silencio** um artefato que pode ter checksum publicado, golden test ou assinatura. Roster sujo e ruido; artefato de terceiro corrompido e dano.
- **Errata de rodada imutavel.** Tres capacidades produzem rodadas `immutable_run: true`, e a invariante esta correta — uma rodada e registro historico. **O que faltava era onde colocar uma correcao.** Sem lugar na rodada, a errata acaba indo para o bloco de apontamento **dentro do briefing** — e isso **inverte a direcao da verdade** que o protocolo inteiro estabelece: `core/` e a verdade empirica, o briefing carrega a narrativa, e em divergencia **`core/` prevalece**; com a errata no briefing, **o briefing passa a corrigir o `core/`**. Pior, ela fica num documento que a rodada **nao referencia**: quem abre a rodada diretamente — o caso natural, ja que e ela que as arestas citam — le o item errado e nao sabe que existe correcao. Agora: **`_errata.md` no nivel do topico** (mutavel) + **`superseded_items[]`** no header da rodada — a **unica** excecao admitida a imutabilidade, porque **nao altera o conteudo: aponta para fora dele** — e a regra de que **a errata prevalece**.
- **Verificacao de entidade, a montante da errata.** Toda capacidade que **elicita** pode inventar entidades. Um requisito pode passar por **todas** as regras de forma do schema — enunciado imperativo, tipo, ancora valida para um trecho que de fato fala do assunto — e nomear uma tela que nao existe: **a ancora estava certa, a entidade era inventada**. A combinacao *"enunciado normativo + validacao apenas formal + rodada imutavel + canonizavel"* e uma linha reta entre uma alucinacao de nome e uma decisao de modelagem, e o operador nao tem defesa razoavel (conferir cada substantivo de trinta requisitos contra quinze partes e o tipo de conferencia que humanos fazem mal). Entidades em **negrito** passam a ser conferidas por busca literal; a que nao existir marca `unverified_entity` e o preview a destaca. **Nao exige NLP** — e grep sobre substantivos que o registro ja obriga a marcar.
- **`/canonize --pointer-only`, default para rodada datada** + **similaridade pre-escrita**. As capacidades de rodada recomendam **aplicar as propostas antes de canonizar**; seguindo a recomendacao na ordem natural, o conteudo **ja esta no alvo** quando a canonizacao roda, e narrar de novo e duplicar — **o caminho recomendado pela documentacao levava ao caso que o fluxo nao tratava**. E a unica barreira era o preview: um humano lendo milhares de palavras e reconhecendo o que ja leu. O dano nao e o tamanho: e que **as duas copias divergem com o tempo** — a proxima edicao toca uma, a proxima ancora aponta para a outra, e o briefing passa a afirmar duas versoes ligeiramente diferentes do mesmo fato, **ambas canonicas**.
- **Categoria AC** no coherence-check — consistencia dos **tres registros** de topico canonizavel, incluindo a verificacao que estava muda: o nome do finding deriva de `{topic}_canonical_not_consulted` **exceto** em tres casos (`brand_identity`→`brand_*`, `devops_architecture`→`devops_*`, `harness_design`→`harness_*`), porque o finding foi batizado do nome da **capacidade** e o topico, do nome do **conteudo**. Qualquer codigo que construa o nome pela regra erra nesses tres — e errava **sem sinal**.
- **Grupo (ak) de self-test**, com contraprova para cada item (tema integro nao acusa; sem `.coreignore` o vendorizado ENTRA no roster; `maintained_by` discrimina) + a asserção de escopo que impede um `.coreignore` de **esvaziar** o roster. Cinco mutantes, cinco mortos.

### Fixed

- **`completeness_audit` registrado — a promessa quebrada em operacao.** A skill do topico promete a canonizacao **tres vezes** e o schema do artefato **nomeia a lente consumidora por arquivo**; o topico nao estava na tabela de canonizaveis e a lente **nao continha uma unica ocorrencia dele**. A canonizacao **funcionava** — as arestas materializavam, `broken: 0` —, e o unico efeito ausente era o que motivava o ato: **nenhuma lente instruida a ler, nenhum revisor cobrando**. Registrado, com o passo **4.10** acrescentado a Lente 02. **O dano e proporcional a confianca:** quanto mais o operador aprende que `canonizado` significa "a modelagem vai ler isto", mais caro fica o caso em que nao vai.
- **A tabela de topicos passa a ser o REGISTRO UNICO**, com os outros dois derivando dela. Topico ausente **avisa** (nao bloqueia): *"a canonizacao vai materializar as arestas, mas nenhuma lente sera cobrada"* — o mesmo tratamento que `design_system` ja recebia, com desfecho diferente. A ausencia deixa de ser silenciosa **nos dois sentidos**: nem o operador era avisado, nem a lente sabia que havia substrato novo.
- **O `refresh` das 6 capacidades transversais passa a LISTAR os nao-apontados** que nao pode promover. Quem escreve `pointed_from_anchors[]` e o `/canonize`; o refresh atualiza conteudo e carimbo e passava ao lado — medido, oito arquivos atravessaram um refresh completo nesse estado, por tres rodadas. **Sinalizar o que nao se pode corrigir e melhor que silenciar.**

### Counts

92 agentes, 121 skills, 93 schemas, 83 templates, 107 migracoes.

**Affects materialized projects: SIM — migracao REGENERATIVA.** Uma acao: `/brain-map rebuild`. **Nenhum `.md` e tocado.** Esperar `partial_canonization` apontando divida real na primeira rodada — **e a cura nao e re-rodar o rebuild**, e `/canonize {tema}`. `migrations/v1.89.0-to-v1.90.0.md`.

---

## [1.89.0] - 2026-08-09

**Drift Que Mede Conteudo — a severidade era aritmetica pura de versao, e o experimento controlado mediu o dano tres vezes.** Quantos minors o briefing andou desde o carimbo do artefato, e nada mais: nem se a secao ancorada mudou, nem se o tema sequer foi tocado. **Um unico bump MINOR levou o indice de 86 para 546 linhas, movendo 529 de `medium` para `high` num passo, sem que um byte de nenhum tema divergisse.** Um bump PATCH, com os mesmos temas e o mesmo grafo, moveu **zero**. A variavel esta isolada: o indice responde ao **numero**, e a nada mais.

**E dois mecanismos do mesmo plugin pediam coisas opostas.** A regra `OWNED` obriga a bumpar MINOR quando ha secao nova, e se justifica assim: *"se a versao nao avanca quando o corpo muda, o unico detector de drift que funciona fica cego"*. O indice respondia a cada bump honesto com uma escalada em massa. **O projeto disciplinado, que bumpa corretamente, vivia em `high` permanente; o que nunca bumpa vivia com o indice limpo enquanto divergia em silencio.** O detector recompensava exatamente o comportamento que a regra de bump existe para impedir — e o resultado e fadiga de alarme **por construcao**: o operador aprende, corretamente, que `high` significa "o briefing bumpou" e nao "ha algo errado", justamente para o dia em que houver divergencia real.

### Added

- **Piso de conteudo na severidade de drift (SCHEMA do grafo 1.8 → 1.9).** A escada de versao permanece como **teto**; entra o **piso**: severidade rebaixada a `info` quando a **secao ancorada do briefing nao mudou** desde o carimbo. **O instrumento ja existia e nao custou campo de artefato** — a aresta `empirical_anchor_reverse` aponta do artefato `core/` **para a secao ancorada**, e desde a v1.84.0 o status dela distingue `semantic_drift` (a fatia mudou) de `content_changed` (o arquivo mudou fora dela) de `valid`. E exatamente a pergunta certa: **o briefing mudou ONDE este artefato aponta?** `drift_magnitude` **nao muda** — a distancia de versao continua reportada; o que deixa de mentir e a severidade. Linhas rebaixadas carregam **`drift_floored_by_content: true`**, sem o que um `info` num tema muitos minors atras pareceria erro de calculo. **Degradacao declarada:** sem aresta reversa ou sem linha de base, a severidade de versao prevalece — o piso exige evidencia, e ausencia de evidencia nao e evidencia de ausencia.
- **`/canonize` aceita LISTA de temas acoplados** — um preview, um bump, um carimbo, **atomicamente** (ou todos, ou nenhum), mais `--stamp-at <versao>`. Os temas do grupo de Design sao canonicamente uma cadeia acoplada — a propria skill os lista juntos, e `/art-direction` tem dois deles como **pre-condicao dura** —, e mesmo assim so se canonizava um por invocacao, cada uma com bump proprio. **Medido: canonizar tres temas acoplados criava setenta linhas de drift pela propria canonizacao**, e so o ultimo ato ficava em paridade. O estado imediatamente posterior a uma canonizacao **correta e completa nunca era limpo** — e nao havia como limpa-lo sem recarimbar temas que nao mudaram, que e a definicao de mentir no carimbo.
- **Passo 2.5 — o CUSTO da magnitude exibido no preview.** Quantas linhas de indice cada escolha produz, ao lado da magnitude proposta. A escolha certa e contra-intuitiva (PATCH parece pouco para um ato tao cerimonioso quanto uma canonizacao) e **toda** canonizacao a enfrentava sem que documento nenhum a orientasse.
- **Grupo (aj) de self-test — o piso DISCRIMINA.** Tres casos na mesma fixture e com a mesma distancia de versao: secao intacta → `info`; secao **reescrita** → severidade preservada; briefing mudou **fora** da secao → `info`. O segundo e a contraprova que separa um piso de um simples "detector desligado"; o terceiro so e possivel por causa do `semantic_drift` da v1.84.0, que compara a fatia em separado do arquivo. Quatro mutantes, quatro mortos.

### Fixed

- **`apontamento canonico = PATCH`** entra na regra `OWNED`. A regra usava **nivel de titulo** (`##` vs paragrafo) como proxy de substancia, e o proxy falha exatamente aqui: o bloco de apontamento e uma secao `###` que nao acrescenta capability, eixo nem premissa — e um **ponteiro**. O criterio real: *isto muda o que o produto E, ou muda onde o leitor ENCONTRA alguma coisa?* A segunda resposta e sempre PATCH.
- **`canonization_premature` acertava 100% da populacao que deveria deixar passar.** Ele disparava quando `enrichment_status` nao era `canonized`/`stable`, mas o enum e `listed_only | fully_enriched | canonized` e **`fully_enriched` e o estado TERMINAL pre-canonizacao**: por construcao, todo tema pronto para ser canonizado carrega exatamente esse valor. Oito ocorrencias consecutivas medidas num unico projeto. **Um alerta com 100% de acerto sobre a populacao pretendida nao e controle, e liturgia** — e treina o operador a reconhecer sem ler, que e o custo real, porque na nona vez um aviso verdadeiro passaria despercebido. O sinal novo mede **estabilidade** (tema nunca revisitado **e** carimbado nas ultimas 24h) e vale uniformemente, inclusive para os topicos que a lista antiga **omitia** (`brand_identity`, `wireframes`, `art_direction` — acertados por acidente de implementacao, nao por especificacao).
- **`reconciliar AUMENTA `stale`** entra no protocolo de ancoras como **assinatura esperada do sucesso**. Medido numa rodada real: drift de **621 para 22 linhas** enquanto `stale` ia de **491 para 706**. Nao ha contradicao — os dois numeros medem coisas opostas, e uma reconciliacao **reescreve artefatos por definicao**. A leitura ingenua e desanimadora e leva a acao errada.
- **`drift_floored_by_content` cabeado de ponta a ponta** — DDL, INSERT, view e projecao. Ele foi declarado primeiro no schema e, na conferencia, o motor nao o persistia: exatamente a classe "declarado numa ponta, nao cabeado na outra" que este trem vem fechando, apanhada dentro da propria release.

### Counts

92 agentes, 121 skills, 93 schemas, 83 templates, 106 migracoes.

**Affects materialized projects: SIM — migracao REGENERATIVA.** Uma acao: `/brain-map rebuild`. **Nenhum `.md` e tocado.** Esperar a contagem de `high`/`medium` **cair muito** — a maioria vira `info` com a marca do piso, e as que **permanecem** sao as que importam. **A queda NAO e melhora de saude do substrato: e mudanca de instrumento**; nao comparar series atraves da virada. `migrations/v1.88.0-to-v1.89.0.md`.

---

## [1.88.0] - 2026-08-09

**Instrucao Para Quem Executa — um subagente executa e retorna texto, e o plugin pedia tres coisas que ele nao pode fazer.** Ele nao despacha outro subagente, nao resolve slash command, e nao suspende para receber resposta humana. Nada disso e limitacao a contornar: e a forma do harness. E as tres falhavam **em silencio** — o agente termina com sucesso, reporta sucesso, e o passo nao acontece.

**A manifestacao mais cara foi medida em campo: o mapa raiz de um projeto, que se declara "mantido automaticamente, sem o operador precisar editar", foi atualizado A MAO em SETE operacoes estruturais consecutivas**, com seis capacidades diferentes, e o `/brain-map rebuild` fechou limpo em todas elas. O sub-passo de curadoria era instruido **dentro** do agente `brain-map` — que e ele proprio um subagente. Nao havia como acontecer. E o mapa raiz e o **primeiro documento que qualquer agente le para se orientar**.

**A forma mais grave e a que nao tem caminho degradado.** Invocar outro agente ao menos falha de modo detectavel por quem procure o efeito. **Suspender para um humano nao acontece, e o agente SEGUE E GRAVA** — o artefato e materializado sem que o operador tenha visto o que seria gravado, e a gravacao bem-sucedida nao sinaliza nada. Trinta e nove documentos de agente declaravam portao bloqueante no proprio fluxo.

### Added

- **`_core/AGENT_INVOCATION_BOUNDARY.md`** — o protocolo canonico, com a regra em uma frase: *o documento do AGENTE descreve o que o agente faz; portao humano, invocacao de outra capacidade e comando de barra sao do ORQUESTRADOR, e vivem na SKILL.* Mais o **contrato de duas invocacoes**: o agente devolve o preview **sem gravar**; o orquestrador apresenta e colhe a decisao; o orquestrador **re-invoca** o agente com a aprovacao como entrada. Duas invocacoes, nenhuma suspensao — o agente permanece uma funcao. E o corolario que a v1.85.0 ja havia aplicado: **toda promessa de automacao precisa de um detector de descumprimento**, porque automacao declarada e nao executada e pior que a ausencia dela — o operador **confia**.
- **Categoria AB** no `plugin-coherence-check` + flag `--invocation-boundary-audit`: `agent_declares_human_gate` (`high` — a falha invisivel), `agent_invokes_agent` (`high`), `agent_invokes_slash` (`medium`). **Referencia descritiva continua permitida e desejavel** (*"o portao vive no passo 1 da skill"*); o proibido e o **imperativo endereçado ao agente**. A distincao e a mesma que separa documentar uma fronteira de atravessa-la.
- **`/model` passo 7.1** — o portao de combinacao anti-padrao passa a ter dono. Os trinta e dois agentes de lente traziam *"PAUSAR e apresentar ao operador"* no proprio fluxo; agora **sinalizam no output** (`decisions[]` com o veredito do axis-cross) e devolvem, e o orquestrador conduz as tres saidas (revisar o DAG, override forte com racional, cancelar).

### Fixed

- **39 documentos de agente** deixam de declarar portao no proprio fluxo — 7 transversais (`enrich`) e 32 lentes. O preview passa a ser **devolvido ao orquestrador sem gravar**.
- **`agents/transversal/brain-map.md`**: o sub-passo do curator vira **passo do orquestrador**, declarado como tal, com a medicao das sete operacoes no proprio documento — para que quem o leia entenda por que a instrucao mudou de dono.
- **5 skills** (`canonize`, `brain-map`, `completeness-audit`, `solution-design`, `component-orchestration`, `architecture-tribunal`) passam a instruir o **orquestrador**, apos o retorno do agente, em vez de pedir ao agente que resolva slash command.
- **`--track` obrigatorio nos 4 sitios de back-link** (`/qa`, `/storybook`, `impl-eval-executor`, `impl-reviewer`). **O mecanismo existia, estava documentado, e o proprio hook do plugin o usava corretamente** — eram as skills que contradiziam o hook. Sem `--track`, o comando resolve o trunk e, em branch, o caminho nao existe: **nao ha erro, nao ha aviso, nao ha saida**. Medido: **14 de 14** specs do trunk com o relatorio em `consumers[]` contra **0 de 5** na branch, com cinco relatorios ja em disco. O passo descreve-se como o que *"fecha o loop bidirecional Brain ↔ App"* — **em branch esse loop nunca fechou, em nenhum projeto, desde que branches existem.**
- **O hook de back-link passa a nomear o destinatario.** A forma da instrucao era valida; o **destinatario** e que podia estar errado — se quem edita e um subagente, ele nao invoca comando nenhum. E numa operacao de dez arquivos o operador recebia dez lembretes mais os de lote, todos da **mesma** acao, que so precisa acontecer **uma vez, no fim**. Ruido que treina o leitor a ignorar o aviso, que e o mesmo dano que a fadiga de severidade causa por outra via.
- **O pre-gate de plataforma tinha DOIS donos** — declarado no passo 1 da skill **e** como passo 4 do fluxo do agente. Numa execucao rodava duas vezes; noutra, **nenhuma**. Agora e da skill, e so dela, e a afirmacao de que "D1 bloqueia `enrich` sem resposta" **ganha mecanismo**: `platform_archetype_declared: null` e invalido em `enrich`, com finding `devops_pregate_unresolved` no `/readiness`. Antes, nada distinguia o artefato materializado **sob decisao** do materializado **sem ela**.

### Counts

92 agentes, 121 skills, 93 schemas, 83 templates, 105 migracoes.

**Affects materialized projects: SIM, minimo** — apenas `core/devops/` em `enrich` com `platform_archetype_declared: null` passa a ser artefato invalido (finding, nao bloqueio). Em branch, **esperar back-links novos aparecerem** nas proximas operacoes; o passivo acumulado se resolve com um `/brain-map rebuild`. `migrations/v1.87.0-to-v1.88.0.md`.

---

## [1.87.0] - 2026-08-09

**Design Para Todo Produto — a cadeia de marca conduzia sete estagios e entregava um PNG.** `/brand` minera, bifurca, projeta o universo conceitual, escreve um brief de logomarca **enumerando favicon, icone de aplicativo, assinatura em video e impressao como criterios de decisao**, captura preferencia num gate dedicado, concretiza. E o ativo que a marca inteira existe para produzir saia **no unico formato em que ele nao pode ser usado**. Uma marca nao e um pixel: e uma curva. O manifesto que existe exatamente para "o que a API nao entrega" **nao nomeava vetorizacao** — apesar de ela ser, disparado, o caso mais comum dessa classe para um ativo de marca.

**E tres pressupostos de forma de produto estavam embutidos como estrutura:** todo produto tem site, todo produto tem inventario de clientes capturado, todo consumidor externo prefere sete arquivos a um.

### Added

- **`vector_required` no `asset_spec`** + **`vectorization` como `treatment_kind` de primeira classe**, com o contrato de ida-e-volta que faltava: o SVG volta a mesma pasta, o agente **re-verifica com as duas pernas** que o manifesto ja exige (metadata do arquivo *mais* leitura visual) e **troca o ativo de registro** — o SVG passa a ser a verdade, o raster vira proveniencia. Ate aqui nao existia nem campo para declarar que o ativo final mudou de formato.
- **Estagio B4.5 — Producao de ativos** no `brand-method`, entre concretizar e verificar. Sete passos, validos para todo projeto cuja marca tem icone: separar **icone de assinatura** como ativos distintos (o simbolo isolado e o que vive no favicon e no selo de notificacao, onde a palavra nao cabe); **reisolar a partir da geracao escolhida** via `input_references`, nunca regerar do prompt (senao o "icone isolado" e um redesenho e a geometria diverge da marca aprovada); **recortar na caixa da tinta antes de tracar** (o vetorizador herda a moldura do raster, nao a extensao da marca — recortado, o `viewBox` **e** a marca e a composicao vira aritmetica); tracar; **compor os lockups em espaco vetorial** com proporcoes em alturas de simbolo; emitir com `fill="currentColor"` para que positivo e negativo sejam **o mesmo arquivo**; e declarar o caminho de volta do tratamento externo. O passo 2 so passou a ser possivel na v1.86.0, quando a flag de referencia entrou.
- **`marketing_surface: present | absent`** no L0, com razao obrigatoria quando ausente. Ha classe grande e legitima de produto **sem superficie de marketing** — ferramenta interna, sistema de operador unico, back-office, painel administrativo, produto vendido por contrato. Para todos eles, uma familia inteira do portal (cinco paradigmas de pagina) e **um dos dois dials do L0** ficavam sem objeto, e o agente escrevia `expression_level: null` treze vezes sem que **nada distinguisse "nulo porque nao se aplica" de "nulo porque o gate nao rodou"**. As capacidades irmas (`/devops`, `/data-vision`) tem applicability gating de primeira classe; esta nao tinha o equivalente para uma **classe de superficie inteira**.
- **Terceira forma canonica de particao de wireframe:** substrato unico com a assimetria declarada **por regiao**. A diferenca entre dois clientes costuma ser de **permissao, nao de conteudo** — a mesma tela com uma regiao a mais ou a menos —, e duplicar N paginas por cliente transforma uma pagina em duas que divergem com o tempo.
- **`ds_doc_kind: portable_sheet`** como saida **primaria** do `/design consolidate`. O proposito declarado do artefato e ser *"referencia portavel para fora do desenvolvimento deste app"*, e a forma contradizia o proposito: portabilidade quer um arquivo **auto-contido**, e sete documentos com referencias cruzadas entre si e para as fontes e o formato **menos** portavel possivel para essa finalidade. Os sete permanecem como detalhamento; muda a primazia.
- **`client_inventory_undeclared`** (`low`, nao bloqueante) no `/readiness`.

### Fixed

- **O sweep estetico do wireframe produzia 146 acertos e ZERO reais.** Ele casa por substring, e o proprio schema **manda** o slot de conteudo se chamar `corpo` e os campos de cabecalho se chamarem `core_artifact_id`/`core_kind`/`type: core_artifact` — todos contendo `cor`. **Nenhum wireframe valido podia evita-los.** Somem-se o homonimo (**em portugues, `fonte` significa origem de dados**, e qualquer produto que leia dados de terceiros tem fontes, com saude e latencia e nenhuma relacao com tipografia) e a substring em palavra comum (`corrija`, `correspondente`, `recorrencia`, `ancorada`, `corrente`, `recorte`, `acervo`, `marco`, e ate o path `core/brand/`). Agora: **escopo recortado** (frontmatter e nomes canonicos de slot saem antes), **fronteira de palavra** em vez de substring, e `fonte` exigindo qualificador. A varredura e declarada **bloqueante** — e a 146 para 0 o agente honesto queima esforco substancial e o desatento carimba: **nos dois casos ela deixava de ser controle**, e o plugin tratava como portao algo que ninguem consegue ler.
- **O documento de verificacao acertava a si mesmo.** O protocolo manda escrever `_verification.md`, cujo trabalho e **relatar** as varreduras — nomeando os termos procurados e citando as ocorrencias corrigidas —, e ele nao consegue fazer isso sem conter os proprios termos. A regra material e que o substrato nao **ofereca** alternativas; um relatorio que **registra** ter removido ofertas cumpre a regra ao quebrar a letra dela. Restavam tres saidas ruins: reportar acerto (relatorio inconsistente), excluir sem declarar (varredura silenciosamente enfraquecida), ou parafrasear (perdendo a precisao que o registro existe para ter). Agora a exclusao e declarada no §5 **e consta do proprio documento**.
- **Queda silenciosa para cliente unico.** O `render_init.py` remove o bloco `applications:` inteiro quando o operador adia a captura no `/init`, e o `wireframe-method` deriva dele a particao — **duas pecas do mesmo plugin, e a segunda apaga a entrada da primeira**. O fallback passa a ser declarado, com **aviso obrigatorio** quando o inventario descreve mais de uma superficie. Ate aqui a queda era muda, e um produto com clientes assimetricos recebia um substrato silenciosamente errado: **o pior modo de falha, porque o resultado parece completo.**

### Counts

92 agentes, 121 skills, 93 schemas, 83 templates, 104 migracoes.

**Affects materialized projects: NAO** — doutrina lida em runtime; campos aditivos e opcionais. Nada e regerado: um `core/brand/` ja materializado nao ganha ativo vetorial pela migracao — o B4.5 vale para a proxima passada. `migrations/v1.86.0-to-v1.87.0.md`.

---

## [1.86.0] - 2026-08-09

**Ferramenta da Doutrina — a unica integracao do plugin com uma API paga exigia duas disciplinas que ela propria tornava impossiveis.** A passada de harmonia de colecao e declarada obrigatoria (*"aprovar peca a peca e nunca ler o SET junto: cada imagem certa, a familia errada"*) e o `--regenerate` existe como operacao de primeira classe. As duas dependem do mesmo mecanismo — **passar imagens de referencia para a geracao** —, o modelo aceita ate dezesseis, e **o script nao tinha a flag**. Sem ela, "regenerar" era gerar outro ativo do zero, e "corrigir o outlier sem tocar nos irmaos ja aprovados" descrevia uma operacao que a ferramenta nao oferecia. **Manter uma regra que a ferramenta nao permite cumprir treina o agente a declarar conformidade falsa.**

**E o payload era montado contra a API errada.** O script mandava `size`/`quality`/`output_format`/`background` — a forma da Images API da OpenAI —, enquanto o OpenRouter declara o contrato **por modelo**, num endpoint que nenhuma peca do plugin consultava. Nao havia controle de proporcao (o modelo expoe `aspect_ratio`), e `--background transparent` era validado contra o **formato** e nunca contra o **modelo**: a recusa chegava **depois** de a geracao ser cobrada.

### Added — a ferramenta alcanca a doutrina

- **O catalogo passa a ser a fonte da verdade dos parametros.** O script le `GET /api/v1/images/models` uma vez, monta o payload **apenas** com o que aquele modelo declara, e **avisa e omite** o resto **antes de gastar**. Slug fora do catalogo falha cedo, com a lista. **Guarda, nao dependencia:** catalogo ilegivel avisa e prossegue com o payload classico — transformar a validacao em ponto unico de falha trocaria um defeito por outro. Nota que custa dinheiro: `GET /api/v1/models`, o endpoint obvio, enumera **apenas modelos de chat**, e consultar o catalogo errado leva a concluir, com confianca e erro, que o modelo de imagem nao existe.
- **`--input-references`** (data URIs na forma `{"type":"image_url","image_url":{"url":"data:..."}}` — o endpoint recusa string crua, e a forma tinha de ser descoberta por tentativa justamente porque o parametro nao era exposto), truncada no teto que o modelo declara. E o que torna executaveis a harmonia de colecao e a regeneracao dirigida.
- **`--seed`** (so quando o catalogo o declara), **`--aspect-ratio`**, e **modelo default canonico `openai/gpt-image-2`** — o catalogo continua governando os parametros; o default governa so qual modelo.
- **Bundle de CA resolvido** (`SSL_CERT_FILE` → armazenamento do sistema → `certifi`) com **exit code 7 proprio**. O codigo 6 ("rede") mandava o operador para o lugar errado: na instalacao Python mais comum do macOS o caminho de verificacao aponta para um bundle que **so existe depois** de rodar `Install Certificates.command`, e com `curl` funcionando no mesmo host no mesmo segundo a conclusao natural e que a rede esta boa e o plugin esta quebrado.
- **`--key-file` (0600)**, lido e nunca ecoado. A regra "nunca por flag" esta certa e a **suposicao de ambiente que a sustentava nao vale num harness de agente**: o estado do shell nao persiste entre chamadas de ferramenta, entao `OPENROUTER_API_KEY=<chave> python3 ...` precisa ser repetido em TODA invocacao — e numa rodada sao dezenas. O segredo acabava aparecendo dezenas de vezes na transcricao, que e exatamente a exposicao que a regra existe para evitar. A chave continua nunca sendo aceita **por flag de valor**, nunca escrita em artefato, sidecar ou log.
- **`--self-test` offline** (oito asserções, sem rede e sem custo): o script era o unico CLI relevante do plugin sem harness proprio.

### Added — imagens editoriais e de produto

O plugin sabia gerar imagem de **marca** e de **slot de pagina**. Faltava a classe que quase todo produto tem: a imagem que pertence ao **conteudo** — cabecalho editorial de artigo, arte de item de catalogo, avatar de arquetipo, ilustracao de tema — **gerada uma vez e reusada** por quantas superficies a exibirem. Ela nao cabia num slot porque nao pertence a uma secao de uma pagina.

- **`_image-demand.md`** (lazy) em `core/art-direction/` — o inventario de toda imagem que o produto precisa, com `origem` (quem pediu: wireframe, art-direction ou briefing), `tipo`, `estado` e **`fixado em`**. E o registro que faltava para "aprovada" ser um **fato** e nao uma lembranca.
- **`assets/collections/{set}/`** + `--for=collection --set=<slug>`.
- **L2-bis** na art-direction: as linhas de slot **derivam** dos `asset_spec`; as de conteudo **exigem leitura do produto** e passam por human-gate — quantas pecas e que papel cumprem e **decisao de produto**. Anti-padrao nomeado: inventar demanda por simetria; demanda sem `origem` rastreavel e demanda inventada, e cada linha inventada vira geracao paga.
- **Gate de fixacao (4.7).** QA de peca aprovada e colecao harmoniosa **nao fixam nada** — quem fixa e o operador. So entao a linha vai a `approved` com data. **Ativo `generated` nunca e entregue como final**, a mesma regra que ja valia para `treatment_pending`.
- **Reuso, nunca regeracao.** Superficie nova consumindo ativo aprovado entra no `consumed_by[]`. Regerar desfaz o gate do operador e produz **duas pecas para o mesmo papel** — dois avatares do mesmo arquetipo, dois cabecalhos do mesmo tema —, e o produto passa a exibir versoes discordantes da mesma coisa. Cabeado nos dois consumidores: `impl-frontend` (entrega so `approved`) e `impl-reviewer` (detecta a duplicata por dois sidecars com o mesmo `demand_ref`).
- **`key_kind: text | image | container`** no `_element-keys.md` — sem o discriminador, a lista dos slots de imagem so existia espalhada pelos `asset_spec` das paginas, e quem a quisesse tinha de varrer pagina a pagina.
- **`/design run` passa a incluir o passo de assets.** Ate aqui ele existia so na **prosa** do metodo, enquanto o `/design status` ja listava `assets` como estado observavel — uma sequencia que observa um passo e nao o executa deixa o operador com um estado permanentemente "em progresso" e nenhuma acao que o feche. E o `status` ganha lastro estruturado: contagem por estado do inventario, com **`approved` como unico estado que conta como pronto**.

### Fixed

- **`templates/project-root.gitattributes` passa a EXISTIR e a ser materializado pelo `/init`.** Dois documentos afirmavam desde a v1.41.0 que o `.gitattributes` do projeto marca `core/**/assets/*` como binario, e o unico template do plugin cobria o `.db` do Brain: **doutrina sem materializador**.
- **Dois espelhos ainda diziam "OpenAI"** (`AGENTS.md` e a tabela de skills do playbook) — stale desde a v1.49.0, que migrou o provider. As mencoes historicas do changelog permanecem, porque descrevem o que era verdade naquelas releases.
- **`manifests/components.json` dizia "92 schemas"** — stale desde a v1.82.0.

### Counts

92 agentes, 121 skills, 93 schemas, 83 templates, 103 migracoes.

**Affects materialized projects: SIM** — um arquivo a copiar (`.gitattributes` do repo-root) e cinco campos **opcionais** no sidecar. **Nenhum ativo e regerado; nenhum sidecar existente e invalidado.** `migrations/v1.85.0-to-v1.86.0.md`.

---

## [1.85.0] - 2026-08-09

**Motor Que Nao Destroi — o comando documentado como read-only apagava o banco do grafo.** O `check` e *dry-run read-only* no `--help` e *"mesmo pipeline, nao grava"* na skill; vinte skills o rodam como gate de frescor **antes** de escrever qualquer coisa. Quando o `.db` estava numa versao de schema anterior, a sequencia real era: le o banco real → detecta o upgrade → **apaga o banco real** → monta o temporario → descarta o temporario. E a janela em que isso acontece e exatamente aquela em que um operador mais usa o `check`: **entre atualizar o plugin e rodar a migracao**.

**O defeito nasceu de uma correcao minha.** O caminho de upgrade de schema foi criado na v1.77.0 para fechar um buraco real (a DDL usa `CREATE TABLE IF NOT EXISTS`, entao coluna e CHECK novos eram no-op silencioso em banco existente). Ele recria o `.db`, o que e seguro por doutrina — mas foi escrito **sem guard de modo**, e a remocao nunca foi necessaria no dry: o banco novo e montado num arquivo **temporario**, e a leitura do antigo ja e tolerante por construcao. Tres releases depois, o unico comando que garantia nao escrever era o que destruia.

### Fixed

- **`check` nao apaga mais o `.db`.** A remocao passa a acontecer so no caminho de escrita; nos modos dry o motor anuncia `schema_version_upgrade_pending` e **nao toca em nada**.
- **`frontmatter_zero_extraction` deixa de acusar vazio DECLARADO.** O detector comparava o valor inline **cru** contra `"[]"` — com o comentario junto, `[]  # sem upstream` nunca casava. Ha duas maneiras opostas de uma chave extrair zero: entradas em dialeto que o extrator nao le (as ancoras se perdem — defeito real) e `chave: []` (o zero **e** a verdade). O detector tratava as duas como a mesma coisa, e o custo era assimetrico: como o warning e **bloqueante**, um projeto disciplinado — que declara vazios em vez de omitir chaves — recebia **mais** alarme falso que um desleixado. Num substrato medido em campo, **89% dos disparos** eram falso positivo, todos com a razao escrita ao lado. **O detector punia a pratica que a doutrina recomenda.**
- **O extrator passa a ler mapa de fluxo** (`- { path: "x", type: spec }`) — YAML igualmente valido, que qualquer serializador produz. O extrator devolvia **zero entradas, sem sinal nenhum**: as ancoras declaradas nunca viravam aresta. Um unico fix cobre TODAS as chaves (`sources`, `consumers`, `manual_edges`, `parts`, `findings_returned`, `anchor_refs.*`, `consults_canonical`) porque o parser e compartilhado. O split por virgula e um scanner com estado de aspa — `"a, b"` e **um** valor, nao dois — e itens inline convivem com itens em bloco na mesma chave. Escopo deliberado: a lista de fluxo **top-level** (`sources: [{...}]`) continua nao lida, e continua sendo sinalizada.
- **A chave de delivery deixa de colapsar em branch.** O motor conhecia dois layouts (aninhado, onde o prefixo E a delivery; e flat, resolvido por `spec_ref` desde a v1.74.0) e o terceiro — `sdd/branches/{NNN}-{slug}/tasks/{d}/`, que **o proprio plugin materializa** — caia no segundo com um prefixo identico para todas as fatias. **O modo de falha piorava com o sucesso:** com fatias em aberto o colapso produzia `0` contra N fechadas (visivelmente absurdo, logo inofensivo); quando a ultima fatia fechava e todas as tasks ficavam `done`, o mesmo colapso passava a produzir `1` — um numero **plausivel**, que parece um projeto que acabou de fechar a primeira fatia. **O zero se denunciava; o um, nao.** Agora o segmento apos `/tasks/` e a delivery, e `spec_ref` em formato node-id resolve — inclusive com o sufixo `@{branch}` que a v1.71.0 introduziu e que fazia a forma canonica do schema nunca casar.
- **Downgrade de schema passa a BLOQUEAR a escrita** (`--allow-schema-downgrade` como escape explicito, exit 1 sem ela). De v1.3.0 a v1.70.0 o schema prometia bloquear e nada implementava; a v1.71.0 fechou pelo lado do aviso, argumentando que o grafo e derivado dos `.md`. O argumento vale para o **conteudo** e falha para o **schema**: o que se perde sao exatamente os campos que a versao mais nova materializa — e a reescrita acontecia no comando que o `/qa` **recomenda** no gate de frescor. Aviso dentro de JSON, numa operacao apresentada como idempotente e recomendada, nao e guarda. O bloqueio e so do caminho de escrita: bloquear o `check` travaria vinte skills sem ganho, ja que ele nao escreve.

### Added

- **`cohesive_set_malformed`** (bloqueante) — cinco asserções sobre conjunto coeso: `parts[]` ↔ disco **nos dois sentidos** (o arquivo que aparece no diretorio do split e some de `parts[]` era leitura parcial silenciosa), `total_parts` declarado, `must_read_together_with[]` == irmas, `parent` coerente com o indice que reivindica o fragmento, e **o banner em prosa == o frontmatter**. `broken: 0` e o sinal que o operador usa para dizer "o grafo esta sao" e nao cobria a estrutura mais fragil do substrato — justamente a que nasce por fragmentacao de emergencia, no meio de outra operacao. O banner era **o unico artefato que um humano de fato le e o unico que nenhum mecanismo conferia**.
- **`stamp_desync`** — o hook de carimbo dispara em `Edit`/`Write`/`MultiEdit` e so neles; escrita por shell (o caminho natural de uma substituicao em massa) reescreve o artefato sem carimbar, e os dois campos que o hook escreve sao a **unica** entrada do `core_drift_index`. O indice passa a medir a ferramenta, nao o mundo. Regra de **dois sinais** (carimbo atrasado **e** conteudo mudado desde a rodada anterior) porque um so teria falso positivo estrutural: em clone fresco o git seta mtime=agora em tudo, e o `core/` inteiro dispararia. Mais a doutrina "escrita por shell aqui exige recarimbo" nos dois protocolos, com a excecao declarada (substrato sem campo temporal nao tem carimbo a dessincronizar).
- **`root_agents_md_stale` / `root_agents_md_missing`** (trunk-only) — o mapa raiz do projeto afirma de si mesmo que e mantido automaticamente, "sem o operador precisar editar". O sub-passo que o manteria nunca roda: quem o invocaria e um subagente, e subagente nao aciona subagente. Esta release nao mecaniza a escrita (isso muda contrato visual e pede gate proprio); ela da a promessa de automacao o que ela nunca teve — **um finding quando nao se cumpre**. Compara so o exato (as duas linhas de versao e o conjunto de temas de `core/`), nunca a formatacao da arvore, para nao inventar staleness por estilo.
- **`source_type_discarded`** — e **so** quando o valor colide com o catalogo de EdgeTypes. `sources[].type` NAO e um EdgeType: o vocabulario canonico e `briefing | lens | gate_adr | constraint | dag`, e os proprios templates estampam `type: briefing`. Avisar sobre todo `type` descartado acusaria todo artefato conformante — ruido puro. O caso que merece aviso e o autor que escreveu ali `type: data_ref`: ele tentou declarar **semantica de aresta**, o motor reescreve para `source` em silencio, e a mensagem aponta `manual_edges[]`, onde o tipo e honrado.
- **Oito grupos novos de self-test (aa)-(ai)**, cada um com contraprova, e **22 mutantes testados, 22 mortos**. O grupo (ah) comeca pela contraprova (conjunto correto nao pode acusar nada) porque um detector pegajoso passaria em todas as mutacoes.

**O sub-teste D.3 do grupo (m) foi reescrito na mesma release:** ele asseria que o `--apply` sob downgrade **prossegue**, que era o contrato antigo. Sob a semantica nova ele certificaria o defeito.

### Counts

92 agentes, 121 skills, 93 schemas, 83 templates, 102 migracoes.

**Affects materialized projects: SIM** — quatro mudancas de comportamento observaveis, todas corretivas; **nenhum `.md` e reescrito**. Esperar no primeiro rebuild: arestas novas onde havia mapa de fluxo (sempre declaradas, nunca lidas), menos `frontmatter_zero_extraction`, `deliveries_implemented` possivelmente **maior** em projeto com branch (o numero anterior nao era conservador, era colapsado), e provavelmente `root_agents_md_stale`. `migrations/v1.84.0-to-v1.85.0.md`.

---

## [1.84.0] - 2026-08-09

**Grafo 1.8 — Semantica de Status. `stale` nascia num unico lugar, comparando MTIME.** Duas consequencias que todo relatorio de revisao carregava sem conseguir distinguir: **um `touch` virava drift** — `chmod`, checkout que reescreve o arquivo com o mesmo conteudo, salvar sem editar —, e **mudar a secao ancorada era indistinguivel de mudar qualquer outro canto do arquivo**. Os seis consumidores de transicao tratavam todo `valid -> stale` como um bloco unico `medium`: o caso em que o trecho de que alguem dependeu literalmente mudou debaixo dele recebia a mesma atencao que uma virgula no fim do arquivo.

**O `sha256` de cada arquivo ja vivia na tabela `files` desde a v1.34.0 e NUNCA alimentou o status.** E a §14.6 do protocolo de ancoras **prometia** a supressao de mudanca cosmetica desde a v0.7.0 — condicionada a um campo `cosmetic_change: true` que **nenhum agente jamais escreveu**. Uma supressao que depende de declaracao voluntaria e uma supressao que nao acontece.

### Added

- **Split `content_changed` x `semantic_drift`.** `semantic_drift` = a **fatia da secao ancorada** mudou (severidade `high` — e o unico caso em que o trecho de que alguem dependeu mudou de fato); `content_changed` = o arquivo mudou **fora** dela, ou nao ha secao, ou nao ha linha de base (`medium`). **`touch` devolve `valid`** — a promessa de v0.7.0, implementada sem depender de ninguem declarar nada.
- **`build_section_slices`** — a fatia de uma secao vai do heading ate o proximo heading de qualquer nivel, **incluindo a linha do titulo** (renomear o titulo e mudanca semantica). Usa o **mesmo regex** de `build_section_index` de proposito, **inclusive a cegueira a code-fence**: corrigir so num lado dessincronizaria a fatia do `section_not_found`, e a ancora resolveria contra uma fatia inexistente. Slug colidido → sha da **concatenacao em ordem de documento** (a ancora e ambigua, entao a fatia e o conjunto). Lazy com memoizacao — so paths que sao alvo de ancora com secao sao fatiados.
- **`edges.target_content_sha`** (`.db`-only) — a linha de base, **composta** (`fatia:arquivo`) quando ha `target_section`, capturada quando o edge computa `valid` e **CARREGADA ADIANTE** enquanto ele esta stale/broken. A alternativa obvia — comparar contra o `files.sha256` da rodada anterior — **nao funciona**: aquela tabela e reescrita a cada rebuild **independentemente do status do edge**, entao o stale se curaria sozinho na rodada seguinte sem que ninguem tivesse lido nada. (Este defeito foi encontrado pelo proprio self-test (v-bis), contra a primeira versao desta implementacao.)
- **`edges.target_class`** (`exists_unindexed` | `external` | `unverifiable`) — "fora do indice" deixa de ser sinonimo de "nao existe". `exists_unindexed`: o arquivo existe e so nao e `.md` (`metadata.yaml` e o caso canonico), resolvido por **stat** com guard anti-traversal. `external`: alvo deliberadamente fora do Brain — fecha de graca um drift doc↔motor, porque a doc prometia "broken se removido" e o motor devolvia `valid` incondicionalmente **sem sequer usar o `plugin_root` que ja recebia**. `unverifiable`: o stat nao foi possivel — `valid` com a classe, **jamais broken por nao ter conseguido olhar**.
- **`stale_reason` ganha CHECK proprio e projecao.** Existia no `.db` desde sempre com **um unico valor possivel**, sem CHECK (assimetria com `broken_cause`, que tinha) e sem projecao. E as **transicoes de stale passam a carregar `cause`** — a projecao ja emitia a chave condicional para os tres kinds desde a v1.67.0; so o motor nunca a preenchia fora de broken.
- **`wave_counter_drift`** (warning-only, **trunk-only**) — `waves_completed[]` so tem escritor que **adiciona**, e nenhum caminho de reabertura de onda a decrementa. O detector confere a lista contra o disco. Trunk-only porque a pasta de branch e **esparsa por doutrina**: comparar diretorios de branch fabricaria drift a cada onda herdada. Warning-only **no motor** para nao transformar divida pre-existente em bloqueio na primeira rodada (precedente: `leaked_*`) — com **leitor nomeado**: o agregador `outstanding_obligations` do `/status` §7.2, que ja cobra o resto da divida em aberto. Aviso sem leitor e teatro de rigor.
- **Seis grupos novos de self-test (u)-(z)**, todos com contraprova e todos mutation-tested (8 mutantes, 8 mortos): touch com e sem secao; mudanca fora x dentro da secao; a **rodada no-op que nao pode curar o stale**; degradacao sem linha de base; um `.db` **1.7 de verdade** provando que o SELECT novo nao envenena o principal (se envenenasse, `schema_version` seria engolido — **e ele e o gatilho do upgrade**); slug colidido; `exists_unindexed` com a contraprova do alvo inexistente; e `wave_counter_drift` com a contraprova da onda que tem lente no disco.

### Fixed

- **`PHASE2_ELIGIBLE_LENSES` ganha a lente 32.** A doc dizia 15 lentes, o frozenset tinha 14, e `phase2_reprocessing` **nunca disparou** para a Lente 32 desde que ela entrou na Phase 2 na v1.26.0. Aqui o defasado era o **motor**.
- **Guard anti-traversal comparando `realpath` dos DOIS lados.** Comparar o `realpath` do alvo contra o `abspath` da raiz falha em qualquer raiz sob symlink (`/var` → `/private/var` no macOS): o prefixo nunca casa, todo alvo e recusado, e o guard vira um `return None` incondicional **que se parece exatamente com "nao existe"**.
- **Grupo (f) do self-test corrigido ANTES da suite rodar.** Ele mutava apenas o mtime — sob a semantica nova isso e `touch`, e o cenario passaria a nao provar nada. Agora muda conteudo **e** mtime, e assere a `cause`.
- **Docs reconciliados:** `sqlite-schema` e `graph-snapshot-schema` diziam **1.6** com o motor em 1.7; agora declaram 1.8 com a linha 1.7 no historico. `stale_reason` passa a existir no `edge-schema` (tinha **zero** mencoes). §14.6 do protocolo de ancoras deixa de descrever a supressao como nao-implementada.

### Counts

92 agentes, 121 skills, 93 schemas, 83 templates, 101 migracoes.

**Affects materialized projects: SIM — migracao REGENERATIVA.** Uma acao: `/brain-map rebuild` (o caminho de upgrade da v1.77.0 recria o `.db`; sem recriar, coluna e CHECK novos seriam no-op silencioso). **Nenhum `.md` e tocado.** Esperar: a contagem de `stale` **CAI** (todo drift que era so mtime volta a valid), edges para `metadata.yaml` saem de broken, e `wave_counter_drift` pode apontar divida real na primeira rodada. **Nao comparar series historicas atraves da virada** — a queda e mudanca de instrumento, nao melhora de saude. `migrations/v1.83.0-to-v1.84.0.md`.

### Deferred

O backlog residual do trem (fantasmas de artefato, contratos de agente, epistemologia de evidencia, registro de decisao, segunda onda de detectores) permanece **gated em 2 ciclos reais de uso**. Detector sem uso real vira teatro de rigor: a proxima leva sai do que os projetos materializados efetivamente acusarem, nao do que parece faltar lendo o proprio codigo.

---

## [1.83.0] - 2026-08-09

**Fronteira de Ambiente 360 — o ladder provava que o artefato estava BEM FORMADO; nada provava que ele FUNCIONA.** Os quatro degraus de validacao de entrega (fmt/lint, validate, plan/dry-run, policy) sao todos verificacoes de **forma**. Um Dockerfile passa em `--check` e o container **nao sobe**; um workflow passa no schema e referencia uma acao reutilizavel que **nao existe**; um script de bootstrap e sintaticamente valido e quebra no primeiro diretorio limpo em que roda. Nos tres casos a causa aparece **deslocada** — no primeiro uso real, longe do passo que a originou — e a investigacao comeca no lugar errado.

**E havia quatro modos de morte do pipeline que nenhum lint pega**, pela mesma razao: lints validam sintaxe e estrutura, e **nenhum modela semantica de escopo ou de capacidade**. Sao regras para o DESENHO, nao para a ferramenta.

### Added

- **`devops-production-protocol` parte 03 §6 — Fronteira de execucao do pipeline.** Quatro regras, cada uma com o sintoma que a denuncia:
  - **Escopo herdado de configuracao.** Um `defaults` no topo atinge **todo** passo de execucao do arquivo, inclusive o job que nao compartilha o pressuposto — o caso canonico e um `working-directory` global e um job sem checkout que morre **antes da primeira linha util**, com um erro que nao menciona o `defaults` em lugar nenhum. Job que executa sem compartilhar o pressuposto **declara o proprio escopo**, mesmo quando o valor coincide.
  - **Artefato de supressao nao mora dentro do escopo que ele suprime.** Uma baseline que vive na arvore varrida e lida pela propria varredura e **se auto-anula** — os achados que ela suprime voltam **em dobro**, porque o arquivo contem literalmente os padroes procurados. E ela e **acoplada a versao da ferramenta**: baseline gerada por uma versao e lida por outra nao quebra e **nao avisa** — os fingerprints nao casam, as supressoes param de suprimir, e nenhuma e reportada como obsoleta.
  - **Toolchain declarada uma vez.** Duas declaracoes independentes (o workflow instala X, a maquina de quem desenvolve tem Y) **divergem por padrao**, e a divergencia so aparece na execucao: o verde local e o vermelho do CI passam a ser sobre coisas diferentes. Repetir a versao em dois lugares nao e redundancia defensiva — sao **duas verdades esperando divergir**.
  - **Smoke de instalacao exercita CAPACIDADE, nao existencia.** `ferramenta --version` responde por atalho, involucro ou instalacao parcial e **passa**. Corolario: referencia externa cuja sintaxe e valida mas cujo alvo pode nao existir e resolvida **contra a API do provedor** — sintaxe valida e afirmacao sobre a forma, existencia e afirmacao sobre o mundo, e nenhum lint faz a segunda.
- **Invariante de entrega 8** (eram 7): **capacidade provada, nunca presumida**. Um container que existe no registro nao e um container que **sobe**.
- **Degrau 10.5 `capability probe`** no ladder do `impl-devops` — container sobe e responde ao healthcheck; `uses:` resolvem contra a API do provedor; bootstrap roda em **diretorio limpo** (rodar onde ja funcionava nao e testar, e ser **assistido**). **O invariante duro e reafirmado dentro do degrau, com assercao negativa explicita**: sem `apply`, sem `deploy`, sem `create`/`update` em conta de nuvem, sem escrita em registro compartilhado, sem mutacao de estado remoto. **Um probe que precise de infra real nao e um probe — e o `apply` proibido com outro nome**; nesse caso o degrau reporta `not_evaluable(causa: instrumento)` e **para**, jamais escala privilegio para conseguir a medida.
- **`gates_passed` ganha `capability_probe`** nos tres pontos, editados em conjunto: produtor (`impl-devops` §11), enum no `task-schema`, regra 19. **A assimetria 5x4 pre-existente passou a ser declarada** — a lista tem seis itens e o ladder cinco degraus porque o 10.1 funde `fmt` e `lint`, e quem lia a lista contava degraus errados.
- **Leitor nomeado:** `impl-reviewer` §3.6 cobra o degrau 10.5 e os quatro pontos da §6. **Ausencia COM causa declarada nao e falha; ausencia SEM causa e `devops_fidelity_gap`** — nao-medido e nao-conforme se parecem no relatorio, e so a declaracao os separa.
- Domains 3 e 10 ganham uma medida cada, ligando a doutrina nova: **toolchain declarada uma vez** (build reproduzivel) e **bootstrap provado em diretorio limpo** (golden paths).

### Counts

92 agentes, 121 skills, 93 schemas, 83 templates, 100 migracoes.

**Affects materialized projects: NAO** — a doutrina vive em `skills/` e `agents/`, lida em runtime; `gates_passed` ja era lista aberta de strings. **Tasks ja fechadas nao sao reabertas**: o degrau vale para o que for materializado daqui em diante. `migrations/v1.82.0-to-v1.83.0.md`.

---

## [1.82.0] - 2026-08-09

**Arquetipos para Todos os Tamanhos — o espaco de arquetipos do plugin comecava em TIME.** Numa lente auditada, o menor arquetipo declarava `<20 devs` e `3-9 people`, e **nao havia literal de operador solo em lugar nenhum** — nem na tabela de eixos. Quem opera sozinho nao recebe um erro: recebe o arquetipo mais proximo, que pede revisor par, segregacao de deveres e cerimonia de time, e **nao tem como saber que aquele arquetipo nao foi escrito para ele**.

**O efeito mais grave estava nas REGRAS, nao nos arquetipos.** Quinze das dezoito regras invalidas daquela lente carregam cardinalidade, organograma ou papel dedicado no antecedente. Aplicadas a uma pessoa so, as quinze devolvem "sem violacao" **sem ter medido nada** — um guard com premissa de escala e **silencioso por construcao** abaixo do seu piso, e o relatorio fica indistinguivel de uma organizacao saudavel.

**E nenhum dos 32 portais declarava de quem depende.** A ausencia de uma secao de dependencias e **indistinguivel de "esta lente nao depende de ninguem"**, e as duas leituras levam a decisoes opostas de agendamento: uma manda esperar a onda anterior, a outra manda seguir.

### Added

- **`## Upstream / Downstream` obrigatoria** no template de axis-cross, com **`nenhum` como valor legitimo e EXPLICITO** — e a unica forma de distinguir "nao depende" de "nao foi declarado". O bloco Downstream e tambem o unico registro de **blast radius** quando a lente for reaberta.
- **`**Escala assumida:**`** por arquetipo (`solo | duo | small-team | scale-up | enterprise`) mais a **regra do piso**: todo conjunto DEVE incluir o arquetipo de menor cardinalidade. **Nenhum espaco de arquetipos comeca em time.** Quando a lente genuinamente nao se aplica abaixo de certo porte, isso e um sinal de **premature detection (F4)** com o porte declarado — nunca a omissao do piso.
- **`guard_scale: absolute | proportional`** por regra invalida (com o piso declarado quando `proportional`) e o veredito **`violation | no_violation | not_evaluable(causa: cardinalidade | fase | instrumento)`**. `not_evaluable` **nao e** `no_violation`: dobrar um no outro e o que transforma um guard nao-medido em atestado de saude. A causa `instrumento` e a mais perigosa — regra sem medida disponivel nao produz achado nenhum, entao **nao ha o que ler no relatorio**.
- **Escada semantica de `portal_version` (§F5)** — eram duas linhas ("semver proprio", "nao exige bump de plugin") que nao diziam **o que conta como MINOR**, e sem isso todo bump vira PATCH por inercia e o numero para de significar risco. PATCH (redacao) / MINOR (aditivo) / MAJOR (remove ou re-significa — **varredura de consumidores obrigatoria**). Criterio unico de desempate: *a mudanca poderia fazer uma modelagem ja gravada estar ERRADA agora?*
- **`schemas/quality/portal-review-schema.md` — NOVO.** Fecha o unico dos sete relatorios de qualidade sem schema: as categorias viviam so na secao 4 do agente, e a consequencia foi concreta — `portal_fallback_drift` ficou registrado como **finding orfao** pela Categoria X do coherence-check desde a v1.76.1. Modelado no gemeo `sync-report-schema` (read-only nao-bloqueante), com o path `{repo-root}/.portal-review-report.md` canonizado **fora do grafo**: o alvo auditado e o `_core/` do plugin, nao o Brain do projeto.
- **`solo_archetype_missing` e `upstream_section_missing`** no `portal-reviewer`. O primeiro traz **contraprova obrigatoria** — se **nenhum** arquetipo declara escala, o achado correto e `portal_template_residuals`, porque "nao declarado" nao e "declarado alto" — e e **suprimido** por um F4 que declare o porte minimo. O segundo separa **ausencia** (`medium`) de **forma nao-canonica** (`low`).
- **Amostra: o arquetipo do piso.** "Operador Solo / Dupla pre-time" entra com as tres substituicoes canonicas, porque nao e "o arquetipo A com menos gente" — tres praticas nao tem substrato em N=1: revisao por par vira **a maquina como segunda linha de defesa** (lint, tipo, teste e gate de CI deixam de ser higiene e passam a ser o unico revisor que existe); segregacao de deveres vira **trilha auditavel** (o controle migra do *quem* para o *registro*); cadencia de cerimonia vira **cadencia com o registro**. O risco tambem muda de natureza: nao e sobrecarga, e **bus factor 1**.

### Fixed

- **Quatro defeitos proprios de um portal**, todos encontrados na re-validacao de ancoras: titulo `(R1-R12)` sobre corpo `R1-R20`; uma regra **identica a outra byte-a-byte** no antecedente e na acao (deduplicada com o **numero preservado** — renumerar quebraria as referencias externas as regras seguintes); dois pares de `###` com o mesmo texto **colidindo no slug** (o `duplicate_section_slug` do proprio motor os flagra), mesclados **sem perder um unico bullet**; e um historico declarando "7 arquetipos, 24 anti-padroes, 12 regras" sobre um corpo de 10 arquetipos, 17 categorias e 20 regras — a contagem descrevia um estado anterior ao proprio conteudo que ela acompanhava.
- **Drift skill↔agente na `/portal-review`**: a skill descrevia "4 familias" com **sete** categorias ja emitidas, e `portal_template_residuals` **nao aparecia na lista dela**. Ambas passam a apontar o schema novo como fonte unica — a mesma correcao aplicada ao `spec-reviewer` na v1.76.1. Enquanto uma lista existir em dois lugares, ela diverge.
- **`platform-lens-axis-cross.template.md`**: o unico dos cinco templates sem o comentario `# 01..32` no `lens_number`.

### Counts

92 agentes, 121 skills, **93 schemas**, 83 templates, 99 migracoes.

**Affects materialized projects: NAO** — tudo vive em `_core/`, `agents/` e `schemas/` do plugin, lido em runtime. **Os 30 portais restantes NAO foram editados, e isso e deliberado:** entram como backlog via as duas categorias novas, consumido **bump a bump de `portal_version`**. Sessenta e quatro edicoes numa release e exatamente o que a escada F5 existe para evitar. `migrations/v1.81.0-to-v1.82.0.md`.

---

## [1.81.0] - 2026-08-09

**Fronteiras da Verdade Empirica — seis lugares onde o plugin sabia o que fazer e nao tinha como saber SE tinha feito.** A release fecha uma contradicao viva na doutrina de ancoras, dois vazios de arbitragem, e a assimetria mais antiga dos relatorios de revisao: **eles registram o que encontraram, e a maioria dos seus achados afirma que algo NAO existe**.

**O `/canonize` nunca tocava o corpo.** A canonizacao marca `pointed_from_briefing: true` no header — e esse campo e o **gatilho do dever de consumo** das lentes. O corpo continuava dizendo "hipotese a validar". O mesmo artefato passava a afirmar duas coisas incompativeis: uma lente que le o corpo conclui "isto ainda nao vale" e pula o substrato; uma que le o header consome como verdade. **So o campo estruturado governa**, entao a prosa enganava o leitor humano sem nenhum efeito sobre a maquina.

**A validacao de escrita de ancora NUNCA podia passar.** A §8 mandava conferir a secao com `Grep ^#+\s+{secao-literal}` — mas a ancora e gravada **slugificada**. Procurar o literal a partir de um slug nao casa nunca: `#bounded-context-pedidos` jamais encontra `## Bounded Context: Pedidos`. E o passo seguinte prometia "warning soft" e `broken` garantido no proximo rebuild — ou seja, **a doutrina descrevia como comportamento normal o proprio defeito**. A v1.77.0 reconciliou a §5 e a §1.1 com o motor; esta era a terceira formulacao, e ficou para tras.

**Nao havia arbitragem entre dois `core/`.** A doutrina arbitrava briefing x core e silenciava sobre dois temas transversais que se contradizem — e eles se contradizem porque sao materializados em **momentos diferentes**: um tema escrito depois absorve como **entregue** o que o anterior registrou como **exigido**. Nenhuma lente sabia qual consumir.

### Added

- **`/canonize` passo 5-bis** — varre o corpo por marcadores de estado provisorio e reconcilia **na mesma operacao**, sob o preview que o operador ja aprova. **Nao ha estado intermediario** em que header e corpo discordem. A reconciliacao **nao e automatica**: mudar o que um artefato empirico afirma e decisao de produto (P1).
- **Doutrina "o estado vive no header"** (`CORE_FOLDER_PROTOCOL` + `EMPIRICAL_PROTOCOL`): o corpo **cita** o estado, nunca o duplica. A secao de pre-canonical era **exclusivamente temporal** — media ha quanto tempo o artefato existe, nunca o que ele afirma —, e `core_kind` e o **tipo** do artefato, jamais o grau de confianca: nada distinguia hipotese de validado de refutado.
- **Arbitragem `core/` x `core/`**: relacao adversarial ⇒ prevalece o **mais recente** (a passada adversarial existe para corrigir); empate ⇒ prevalece **o que declara o PIOR estado** (o custo de agir sobre um problema inexistente e menor que o de ignorar um real); arbitragem sempre **registrada** com evidencia; e o corolario — **verbo de confirmacao nao e confirmacao**: uma medida cujo enunciado e "confirmar X" e uma medida **NAO confirmada**, e ler intencao como estado alcancado e a forma mais comum desta contradicao nascer.
- **§8.1 — regra de slug para AUTORES.** A §10.4 governa o **rename**; nada governava a **escrita inicial**, que e onde o autor decide a forma. Com os casos de borda que mais quebram: acentos, dois-pontos, numeros com ponto, parenteses, travessao com hifens **colapsados**, code-span, e heading duplicado (que torna a ancora **ambigua** — desambiguar o destino, nunca "escolher" a ocorrencia).
- **Achado de ausencia falseavel**: `pattern` + `scanned_set` + `counter_check` obrigatorios nos dois schemas de review, e **`negative_checks[]`** como campo de primeira classe. Zero acertos e **indistinguivel de padrao mal-escolhido** — um gap `high` pode nascer de um verbo que o alvo nao usa. O `counter_check` e a enumeracao **pelo lado do alvo**: o que refutaria o achado se ele fosse falso.
- **Doutrina do achado de ausencia** nos dois revisores, com quatro regras que faltavam: conjunto vazio **invalida** o achado; `not_evaluable` **nao e** `no_violation` (com a causa declarada — e `instrument` e a silenciosa: **um teste ausente e visivel, um termometro ausente nao**); a contagem **exclui os artefatos que reportam o proprio achado** (sem a exclusao, a medicao mede o proprio ato de medir e cresce monotonicamente); e **toda heuristica vem com o teste que a refuta** — falso positivo num pipeline de revisao custa mais que falso negativo, porque consome a credibilidade que faz os verdadeiros serem lidos.
- **`findings_returned[]` deixa de ser wave-only.** O motor ja materializava o bloco de **qualquer** artefato desde a v1.77.0 — faltava o contrato no `spec-review-schema`. E por ele que a `lens_divergences[]` da v1.80.0 volta a lente competente. Com a **cobranca simetrica**: `finding_unabsorbed` entra no `spec-review-schema` e o `spec-reviewer` passa a cobrar o achado devolvido **a spec** — ate aqui so o `wave-reviewer` cobrava o seu lado do canal —, e uma `lens_divergences[]` cujo `returned_via` nao resolve para devolucao nenhuma vira achado: a devolucao foi **declarada e nao aconteceu**.
- **`impl-orchestrator` 6.5 e `/model` 9.1 — o DISCO e a autoridade na FRONTEIRA.** Todos os desfechos previstos eram eventos que o subagente **relata**; nenhum cobria o que **morre, estoura o tempo ou volta truncado**. Um agente pode morrer anunciando progresso minimo com o trabalho **inteiro** no disco — e um orquestrador que confie no relatorio **refaz e sobrescreve trabalho bom**. A formulacao ja existia **dentro** do executor (v1.79.0 §4.9); faltava valer onde a declaracao vem de outro processo.

### Fixed

- **§8 do `ANCHOR_RESOLUTION_PROTOCOL`**: a validacao de escrita compara **slugs**, nao literais.

### Counts

92 agentes, 121 skills, 92 schemas, 83 templates, 98 migracoes.

**Affects materialized projects: SIM** — o comportamento do `/canonize` muda (corpos dessincronizados sao reconciliados **on-next-canonize**, nunca em massa). Nenhum artefato e reescrito pela migracao. `migrations/v1.80.0-to-v1.81.0.md`.

---

## [1.80.0] - 2026-08-09

**SDD Sem Pontas Soltas — doze afirmacoes que a spec e a task precisavam fazer e nao tinham ONDE.** A familia inteira tem a mesma forma: a doutrina existe, o consumidor existe, e falta o **campo**. O caso mais nu e a regra 18 da slice-spec, que manda "registrar warning de possivel gap de modelagem" e **nao diz onde registrar** — sem destino, o registro vira prosa inventada por quem escreve a spec, ou simplesmente nao acontece.

**E a release fecha uma meia-fiacao propria.** A v1.76.1 criou `assertion_kind`/`absence_guard` porque a regra 23 os exigia — e **nao criou o leitor**: grep em `agents/` e `skills/` devolvia zero. Campo com regra e sem consumidor e a terceira variante da classe que este trem vem fechando, e ela nasceu aqui dentro. Agora o `spec-reviewer` §5.2 o le, e `absence` sem `absence_guard` e finding `high`: a forma degenerada da assercao de ausencia — **varrer um conjunto vazio** — e verde por construcao.

### Added

- **`evaluated_at` + `observable_via` + `not_observable_via`** em `acceptance_criteria[]`. Sem o primeiro, um criterio cujo dado so existe em **runtime** pode ser escrito para rodar num gate de **build**, e o autor nao ve campo vazio porque **nao havia campo**. Sem o segundo, nada perguntava por qual caminho o criterio e observavel — logo ninguem detectava quando **nenhum caminho existia**. O terceiro nomeia a medida **proxima e errada**: a que coincide hoje e diverge em silencio amanha.
- **`assertion` × `mechanism`** nos invariantes. Viviam colados numa descricao unica, e a razao publicada viajava com a **autoridade da conclusao** — o teste acabava ancorado na razao, ficando verde sobre a barreira que nao existe. O teste ancora na `assertion`; `mechanism` e hipotese falsificavel; `enforcement` continua sendo a classe.
- **§15 `operational_limits[]`** — a doutrina mandava declarar o custo "no ponto de uso" e **nunca disse onde**, entao a mesma regra foi re-derivada do zero a cada fatia, em formas diferentes. Com `unit` obrigatorio (numero sem unidade e ambiguidade silenciosa; tabela que mistura unidades **e o achado**) e **`direction: floor | ceiling | window`**: um limite registrado como "piso" cujo validador so recusa valores baixos **aceita 10^9** — o que desliga o controle e ELEVAR. Metade das chaves com o guard invertido e pior que nenhum guard, porque **parece** um controle.
- **§16 `lens_divergences[]`** — o destino que a regra 18 nunca teve, com `returned_via` **obrigatorio** quando `kind != widening`: contradicao ou gap sem devolucao **morre na spec**, e a modelagem nunca sabe. O dono e a fase de modelagem (P3/P8), nunca a spec.
- **§17 `ci_posture`** — `executable: true` era afirmacao **sem lastro**. Agora cada comando declara `proves`, `does_not_cover`, `blocking`, `resolves_from` (**`build` mede o artefato compilado**: um teste sobre o que foi ESCRITO deve ler a FONTE, ou duas ferramentas dao vereditos opostos sobre o mesmo defeito) e **`detection_proven_at`** — todo comando nomeado prova **uma vez** que detecta o que promete. Comando nomeado e nunca falseado e prosa.
- **`writes_to[]` + `exclusive_resources[]`** na task: o **territorio** de escrita, declarado ANTES (o `files_touched[]` e pos-fato). `dependencies` modela **ordem**, nunca territorio — duas tasks independentes na ordem colidem quando uma move responsabilidade do teste para a producao, e o harness que planta fixture em arvore compartilhada e depois afirma que a arvore esta limpa e o caso canonico.
- **`failure_classification` + `baseline_measured_at`**: **exit 127 nunca e violacao de codigo**. Sem a classe, falta de setup se disfarca de impossibilidade, vira "nao pude verificar", e o retry contratado queima tentativas contra um problema que nenhuma tentativa resolve. E imputar a esta fatia um erro que **ja existia** e falso positivo caro — nada exigia medir o ANTES.
- **`stable_order`** no `sequencing`: ordenacao topologica **nao e unica**. Sem desempate declarado, duas execucoes do mesmo plano produzem ordens diferentes — e sobre substrato compartilhado o verde vira **sorteio**, com qualquer arquivo novo re-embaralhando o conjunto.
- **`enforced_by` nos dois templates de ADR**, com **`null` explicito** como resposta legitima (a decisao vale por convencao — e isso e uma escolha registrada); campo **ausente** nao e. Garantia verificavel sem `enforced_by` e prosa aspiracional: o ADR promete a propriedade e **nada a converte em checagem**.
- **`deferred_work[].owner`**: `origin` e procedencia, `owner` e quem retoma. O item aterrissava no roadmap **sem responsavel** — o mesmo defeito que a v1.70.0 fechou nas obrigacoes de compliance.

### Changed

- **Convencao de nome de ADR: o slug nomeia o ASSUNTO, nunca o veredito.** ADR e emendavel — `status` transita para `superseded` — e um nome de arquivo que carrega a decisao continua **afirmando o veredito revogado**, com toda ancora lendo o nome como afirmacao e nenhum campo do corpo o contradizendo. O veredito vive no `title`/`status`, que sao emendaveis. **ADRs ja materializados nao sao renomeados** (as ancoras apontam para eles).
- **Doze campos, doze leitores** (regra de admissao aplicada como criterio, nao como recomendacao): `spec-reviewer` §5.2 ganha sete checagens; `impl-reviewer` §3.6 le `ci_posture` e §3.18 le `enforced_by`; `impl-orchestrator` serializa por `writes_to`/`exclusive_resources`, exige `baseline_measured_at` antes de imputar culpa e `owner` na ponte impl→roadmap; `impl-executor` 2.7 classifica a falha antes de reagir.

### Fixed

- **Referencia pendurada ativa** no `spec-reviewer`: mandava verificar "o DoD (§12 da slice-spec)" — a slice-spec **nao tem** secao de DoD (o DoD e derivado e vive no task-schema), e a §12 dela e Frontend Profile.

### Counts

92 agentes, 121 skills, 92 schemas, 83 templates, 97 migracoes.

**Affects materialized projects: SIM** — doc-only, campos aditivos e opcionais. Nenhuma spec, task ou ADR existente e reescrita ou renomeada. `migrations/v1.79.0-to-v1.80.0.md`.

---

## [1.79.0] - 2026-08-09

**Estado que Nao Mente — o registro de progresso afirmava coisas que o disco contradizia, e cinco skills operavam sobre dois campos que schema nenhum declarava.** Quatro defeitos independentes, todos da mesma familia: **estado exibido com mais confianca do que merece**.

**Contrato orfao, dos dois lados.** `/dag`, `/model` e `/phase2` **escrevem** `metadata.yaml#tracks[<active>].overrides[]`; `/sync` **escreve** `pending_overrides[]`; `/status` **le**. E o `schemas/project/metadata-schema.md` **nao declarava nenhum dos dois**. Cinco skills operando sobre estrutura nao especificada — a classe que o plugin vem fechando desde a v1.64.0, aqui na variante mais dificil de ver: **cabeado nas duas pontas e declarado em nenhuma**, entao nada acusava.

**`pending` que afirma prontidao falsa.** `dependencies.upstream_tasks[]` existe desde sempre e **nenhuma regra o consultava**. Uma task `pending` cuja ancestral esta `blocked` aparece como pronta para despacho — mente exatamente no momento em que a verdade importa, que e a hora de escolher a proxima task.

**A divida diferida cresce enquanto esta diferida, e ninguem a conta.** `waves_completed[]` e **append-only**: o escritor documentado so adiciona. Uma onda reaberta continuava afirmando "concluida" **enquanto estava literalmente sendo remodelada**; uma fatia em `paralyze_and_reopen` nao decrementava `sdd_progress`; e o numero de itens diferidos anotado quando o diferimento comecou **envelhece**, porque fatias posteriores acrescentam itens ao mesmo dono e atualizar a contagem nao e tarefa de ninguem. Planejar pelo numero registrado subestima o trabalho.

**Task interrompida nao deixa rastro.** O fluxo do executor e linear e grava `validation_evidence`/`implementation_record` **so no fim**. Uma interrupcao entre escrever o codigo e registrar a evidencia deixa a task `in_progress` com **arquivos do app ja modificados e zero rastro no Brain** — e um agente que confie no registro pode **refazer por cima de trabalho bom**.

### Added

- **`tracks[].overrides[]` e `pending_overrides[]` declarados** no metadata-schema, com a distincao canonica: o primeiro cobre **gate** (a decisao de avancar sem o gate fechado), o segundo cobre **finding de review**. Os dois tem TTL, e **expirado nao e inexistente** — e um estado, e o `/status` o exibe como tal.
- **Regra 24 — status derivado por fecho transitivo, EXIBIDO e nunca gravado.** Toda superficie que exibe status computa o fecho de `upstream_tasks[]` e apresenta `blocked_upstream (derivado)`. **Gravar quebraria o escritor unico da regra 17** e criaria duas fontes para o mesmo fato — o defeito que a regra 17 existe para impedir. A distincao preservada importa: `blocked` e parada **desta** task, com razao propria; `blocked_upstream` e consequencia de outra, e confundi-las esconde onde o problema esta.
- **Regra 25 + `impl-executor` §4.9 — higiene de retomada.** Ao abrir task ja `in_progress`, **medir o disco antes de decidir**, registrar `partial_state` e re-derivar baseline. Relatorio de agente nao e fonte confiavel de progresso: apos falha, **o disco e a autoridade**.
- **`/status` passo 7.2 `outstanding_obligations`** — o agregador que cobra: `deferred_work[]` sem fecho no roadmap, overrides **expirados** (de gate e de review), `finding_unabsorbed` em aberto, gaps P0, e **dono inexistente** (item atribuido a onda/artefato que nao existe no disco — detectavel por `Glob`). Exibe os mais antigos primeiro.
- **Verde datado** no `/status`: `Implemented: N (derivado no rebuild {run_id} de {data})` + a validacao **mais antiga** entre as tasks `done`. Distingue "passou quando escrito" de "passa agora" — um relatorio de QA e uma fotografia, e o plugin aplicava o conceito de `stale` ao grafo e nao aos proprios registros.
- **`/model` passo 9.4 — parada como desfecho de PRIMEIRA CLASSE.** `summary.halted{at_gate, reason, at}` gravado **no artefato que ABRIU o trabalho**. Parada que vive so na mensagem some do registro: depois, ninguem distingue "nunca comecou" de "parou no gate".

### Changed

- **Recontagem obrigatoria nos quatro pontos de reabertura do `evolving-router`**: onda sai de `waves_completed[]`, `current_wave` volta (e **e cursor, nao maximo** — reabrir e operacao suportada, e assumir monotonicidade ordinal quebra em silencio), `sdd_progress` decrementa, e a divida diferida e **re-contada agora**, varrendo `deferred_work[]`, nunca lendo o total anotado antes.
- **Vocabulario de parada unificado.** `BLOQUEIO —` passa a ser a forma unica em skills **e** agentes; as 4 ocorrencias de `ABORT:` no `decision-axes-gate` — que e quem efetivamente grava, e usava uma forma que nenhuma skill emitia — foram convertidas. Duas gramaticas para o mesmo desfecho tornam a parada nao-greppavel.

### Deferred

Encerra o trem v1.76.1–v1.79.0. O que fica planejado, com ancoras ja validadas, em ordem de alavancagem:

1. **SDD Sem Pontas Soltas** — a familia "nao ha onde dizer": `evaluated_at`, `observable_via`, separacao assertion/mechanism, **`enforced_by`** em ADR (grep 0 no plugin inteiro — nenhum ADR declara o que FORCA a decisao a valer), `lens_divergences` (a doutrina manda "registrar warning" **sem dizer onde**), `ci_posture`, `writes_to[]`, `exclusive_resources[]`, `failure_classification` (**"exit 127 nunca e violacao de codigo"**), `baseline_measured_at`, **`owner` em `deferred_work[]`** (hoje ha `origin`, que e procedencia, nao dono — o item aterrissa no roadmap sem responsavel), ordem estavel no `sequencing`, e o **slug de ADR que carrega o veredito** (com `status: superseded`, o nome do arquivo continua afirmando a decisao revogada).
2. **Fronteiras da Verdade Empirica** — `/canonize` **nunca toca o corpo** do artefato: um texto que diz "hipotese a validar" vira fonte da verdade empirica com o corpo ainda se declarando provisorio. Mais: **regra de arbitragem `core/` x `core/`** (so existe briefing x core); a **contradicao da §8** do protocolo de ancoras (a ancora e gravada slugificada e a validacao procura o literal — o check nunca casa); `pattern` + `counter_check` em achado de **ausencia** (hoje `evidence` so tem `source` e `excerpt`, e **ambos pressupoem que algo foi ENCONTRADO**, enquanto a maioria dos findings e de ausencia); e **"apos falha de subagente, o DISCO e a autoridade"** generalizado para a fronteira orquestrador↔subagente.
3. **Arquetipos para Todos os Tamanhos** — **nenhum arquetipo de portal preve operador solo** (o piso e `<20 devs` / `Team Sizing: 3-9`), e **13 de 18 regras** de uma lente disparam incondicionalmente por porte enquanto 3 tem cardinalidade de time no antecedente — guards com premissa de escala sao **silenciosos por construcao** em N=1 e devolvem "sem violacao" sem medir nada. Inclui `guard_scale: absolute | proportional`, veredito `not_evaluable(causa)`, `## Upstream`/`## Downstream` obrigatorios (**0 de 32 axis-cross** tem qualquer forma), e o `portal-review-schema.md` que nao existe.
4. **Fronteira de Ambiente 360** — doutrina de CI ausente por completo (grep 0): escopo de `defaults` em workflow, **"artefato de supressao nao mora dentro do escopo que ele suprime"**, toolchain declarada uma vez, e smoke test que exercita **capacidade**, nao existencia. Mais o degrau que falta no ladder do `impl-devops`: os quatro degraus atuais sao **inteiramente estaticos** e nenhum prova que o artefato **funciona**.
5. **Backlog residual** (fantasmas de tecnologia, contratos de agente, epistemologia, decisoes, 2a onda de medicao/processo): reavaliar apos **2 ciclos reais** de uso dos vocabularios introduzidos, pela pergunta que guiou o trem inteiro — *isto tornou o rigor mais barato?*

### Counts

92 agentes, 121 skills, 92 schemas, 83 templates, 96 migracoes.

**Affects materialized projects: SIM** — doc-only, campos aditivos. Nenhum artefato e reescrito; `/status` degrada graciosamente sem os campos novos. `migrations/v1.78.0-to-v1.79.0.md`.

---

## [1.78.0] - 2026-08-09

**DAG de Ferro — o artefato mais consumido da modelagem era o unico cujo gerador escrevia PROSA enquanto o schema prometia YAML.** O `_dag.md` de projeto e o input estruturado de todas as lentes de uma onda e a referencia do `wave-reviewer` §5.4. O `schemas/gates/decision-axes-gate-schema.md` declara `lenses[].axes[]` com campos nomeados. O `templates/brain/decision-axes.md` materializava `#### Eixo: {Nome}` seguido de `**Decisao do usuario.** {Opcao}` — **o unico bloco YAML do template inteiro era `canonical_relation`**, e mesmo ele ancorava por `#{eixo}`, isto e, **pelo nome**.

**Tres consequencias, todas silenciosas.** (1) Todo consumidor **re-derivava o formato** por conta propria, e um extrator escrito contra a forma errada devolve **zero linhas** — e zero e exatamente o que uma onda legitimamente sem eixos devolveria: **sucesso e fracasso com a mesma assinatura**. (2) Sem identificador, o eixo so podia ser referenciado pelo **nome**, o que torna toda referencia refem da redacao. (3) O `## Sumario` declarava `total_axes` sem **nenhuma** das 14 regras do schema cruzando esse numero com coisa alguma.

**E ha um detalhe de escopo que muda o desenho.** O `_core/DAG_DERIVATION_CONTRACT.md` governa **apenas** o catalogo `_core/DECISION_AXES_BY_LENS.md` — o frontmatter dele declara `generated_artifact` e nao ha uma clausula sequer sobre o `_dag.md` **de projeto**. Sao artefatos distintos com o mesmo apelido; estender aquele contrato teria criado uma terceira fonte de verdade. O contrato do `_dag.md` de projeto e o schema do gate, e e la que as regras novas entraram.

### Added

- **Bloco YAML autoritativo por eixo** no `templates/brain/decision-axes.md`, seguido do **espelho em prosa** para leitura humana (em divergencia, o bloco prevalece). Campos: **`axis_id: "lens-{NN}.{axis-slug}"`**, `axis_name` verbatim, `options[]`, `recommendation{}`, `chosen{}`, **`choice_authority`**, `decided_by`, `pre_decided_from`.
- **`choice_authority: dag | architecture_gate | stack_gate | lens_proposal_pending_ratification`** — QUEM decidiu. A quarta opcao existe porque proposta de lente aguardando ratificacao **nao e decisao**, e ate aqui as duas coisas eram indistinguiveis no artefato.
- **Regra 15 — chave canonica `(lens_number, axis_id)`.** Prefixos curtos (`A1`, `B3`, `D1`) **colidem entre lentes da mesma onda** e ate entre ondas (`D` de Domain na Onda 2, `D` de Data na Onda 3). Uma extracao indexada por id sem prefixo guardaria so o ultimo homonimo e perderia o resto **em silencio**; uma referencia cruzada a "D1" seria ambigua sem que nada acusasse.
- **Regra 16 — cross-check aritmetico obrigatorio e NAO-REMOVIVEL.** `total_axes == blocos axis_id no arquivo` e `total_axes == decididos + default_assumed + len(blockers)`. Um agregado escrito **uma vez** e nunca re-verificado envelhece a cada mudanca de parte, enquanto o especifico e tocado sempre — e a autoridade percebida **inverte** a confiabilidade. Herdar o artefato **removendo** o cross-check e violacao da regra, nao simplificacao.
- **Passo 8.5 do `/dag` — a extracao vazia e ERRO, nunca resultado.** Apos gravar, **reler o arquivo do disco** e contar os `axis_id:` materializados. Zero sobre um total declarado maior que zero **para o gate**: nao prossegue para as lentes. Mesma disciplina que o `derive_dag.py` aplica ao catalogo desde a v1.74.0.
- **`relationship_kind: data_dependency | sequence_convention`** nos cross-links. **So a primeira e violavel:** dependencia de dado invertida produz decisao sobre dado que nao existe; convencao de sequencia e habito entre lentes que leem a mesma fonte read-only. Tratar convencao como dependencia produz bloqueio ficticio; tratar dependencia como convencao produz drift real.

### Changed

- **`wave-reviewer` §5.4 cruza por `axis_id`, nunca por nome** — cruzar por nome torna a checagem refem da redacao.
- **`canonical_relation.canonical_dag_path`** ancora por `#{axis_id}` em vez de `#{eixo}`.
- **`decision-axes-gate` §7/§8**: grava no formato novo e passa a **ecoar numeros relidos do disco**, nao os que pretendia escrever.

### Fixed

- **`legacy_dag_format`** (severidade `low`, informativo) registrado no enum **na mesma release do emissor**: `_dag.md` anterior a v1.78.0 e parseado pela prosa e **nao e tratado como drift**. Reportar legado como drift puniria o projeto por uma mudanca de contrato do plugin — o que permanece drift e a lente decidir fora do que o DAG registrou, em qualquer formato.

### Counts

92 agentes, 121 skills, 92 schemas, 83 templates, 95 migracoes.

**Affects materialized projects: SIM** — **nenhum `_dag.md` existente e reescrito**. O formato legado continua valido com warning informativo; o formato novo vale para DAGs gerados a partir daqui. `migrations/v1.77.0-to-v1.78.0.md`.

---

## [1.77.0] - 2026-08-09

**Grafo 1.7 — o canal de achado da v1.76.0 era inerte e derrubava o rebuild; e a identidade da aresta contradizia a doutrina havia oito releases.** Duas correcoes de motor que compartilham a mesma DDL, e por isso a mesma migracao e o mesmo rebuild.

**O canal de achado nao existia.** A v1.76.0 declarou o EdgeType `finding_returned_to` no catalogo em memoria e parou ai: **nenhum extrator o produzia** (o tipo era inerte) e o **`CHECK` da tabela `edges` o recusava**. Como `edges_from_manual` filtra pelo catalogo, um revisor que seguisse o contrato escrito naquela release — declarar o edge no frontmatter do relatorio — **derrubava o `/brain-map rebuild` inteiro com `IntegrityError`**. O contrato mandava fazer exatamente o que o motor nao aceitava. O caminho de crash foi reproduzido antes da correcao e e hoje um mutante do `--self-test`.

**A identidade da aresta contradizia a propria doutrina.** O `_core/ANCHOR_RESOLUTION_PROTOCOL.md` §6 declara, literalmente, que apontar `lens-01` e `lens-01#bc-pedidos` produz **dois** edges — *"sao informacoes diferentes (artefato inteiro vs secao especifica)"*. O motor produzia **um**: `target_section` ficava fora do hash e fora da chave de dedup, entao o segundo colidia com o primeiro e era **descartado em silencio**. O docstring de `compute_edge_id` admitia a divida desde o formato pre-0.11. O efeito pratico e o pior possivel para um sistema que pede precisao: **quanto mais preciso o autor da ancora, mais ele perdia** — o incentivo exatamente invertido.

**E havia um terceiro problema, que tornava os dois primeiros insoluveis.** A DDL usa `CREATE TABLE IF NOT EXISTS` e o motor tinha guard de **downgrade** de schema e **nenhum de upgrade**. Toda evolucao de DDL — coluna nova, tabela nova, valor novo num `CHECK` — era **no-op silencioso** em `.db` ja existente. Sem resolver isso, nada nesta release alcancaria projeto algum: o `CHECK` corrigido no codigo continuaria antigo no banco, e a falha so apareceria como `IntegrityError` na primeira linha que usasse o valor novo.

### Added

- **`findings_returned[]`** no frontmatter dos relatorios de revisao, com extrator proprio (`edges_from_findings_returned`) e tabela **`edge_finding_meta`** (`finding_ref`, `finding_state`, `refusal_rationale`, `emitted_by`, `emitted_at`). **`recusado` sem `refusal_rationale` e normalizado para `aberto` pelo motor** — recusa sem racional nao e recusa, e omissao com aparencia de decisao.
- **Caminho de UPGRADE de schema.** `prev_schema < SCHEMA_VERSION` ⇒ o `.db` e **recriado do zero**, com o fato registrado no run report. Seguro por doutrina: o grafo e **100% derivado** dos `.md` — nenhum dado vive so no banco.
- **Grupos (r), (s) e (t) do `--self-test`**, os tres **mutation-tested**: reverter o `target_section` da identidade faz (r) falhar por 2 edges em vez de 3; reverter o `CHECK` reproduz o `IntegrityError` original; remover o racional da fixture faz (t) falhar.

### Fixed

- **`finding_returned_to` no `CHECK` da tabela `edges`** (motor + `sqlite-schema.md`). O caminho de crash esta fechado.
- **`target_section` COMPOE a identidade da aresta** — entra no basis de `compute_edge_id` e na chave de `dedup_edges`. **Migracao one-shot:** o rebuild computa tambem o id no formato anterior e herda `created_at` **sempre** (N ids novos nascidos do mesmo id antigo sao o mesmo edge semantico, reindexado com mais precisao) e `status`/`stale_history` **apenas quando o mapeamento e 1:1** — copiar historia para um leque de ids **fabricaria** transicoes que nenhum deles viveu. Report: `edge_identity_migrated: N`.
- **`_list_of_maps` tinha vocabulario fechado** e descartava em silencio toda sub-chave fora de uma lista de 12 nomes. Os campos do canal de achado sumiam sem sinal — o extrator devolvia itens, so que sem conteudo. O vocabulario ganhou os quatro campos, com a nota de que **todo campo novo de item de lista precisa ser registrado ali na mesma release que o cria**.
- **Tres divergencias entre a doutrina e o motor no `ANCHOR_RESOLUTION_PROTOCOL` §5.** A formula do hash (a) misturava `{path}` de ORIGEM com `{to}` de DESTINO, (b) prefixava `#` na secao — o motor nunca prefixou — e (c) **nunca mencionava `source_section`**, que e justamente o campo que o motor usa. Lida ao pe da letra, a doutrina produzia um hash diferente do real. E a §1.1 descrevia o slugify **omitindo o colapso de hifens** que a §5 exige: duas formulacoes do mesmo algoritmo no mesmo protocolo.
- Comentario do `INDEX_CONTRACT_KEYS` dizia `schema 1.3` com `SCHEMA_VERSION` em `1.6` — carimbo que so envelhece. Removido, com a advertencia de que `render_init.py` **parseia a tupla por regex** e mudar a forma quebra o seed do `/init`.

### Changed

- **`SCHEMA_VERSION` 1.6 → 1.7.**
- `finding_returned_to` **nao envelhece por mtime**: o achado e devolvido justamente para que o alvo mude — marcar `stale` porque o alvo mudou inverteria o sinal, transformando a absorcao em defasagem. O ciclo de vida vive em `finding_state`, e quem o cobra e o passo 5.16.

### Deferred

- **Split `content_changed` × `semantic_drift`** (sha por fatia de secao) e **`target_class` persistido**. Ambos previstos para esta release e adiados **deliberadamente**: os dois mudam a semantica de `status` para **todo** edge, e somar isso ao re-chaveamento de identidade tornaria o diff da primeira rebuild pos-migracao ilegivel — nao haveria como distinguir o que mudou por identidade do que mudou por criterio de status. Uma mudanca de comportamento observavel por vez.

### Counts

92 agentes, 121 skills, 92 schemas, 83 templates, 94 migracoes.

**Affects materialized projects: SIM** — migracao regenerativa (`/brain-map rebuild`). O `.db` e recriado no primeiro rebuild pos-upgrade e os ids de edges com secao mudam de uma vez. `migrations/v1.76.1-to-v1.77.0.md`.

---

## [1.76.1] - 2026-08-09

**Coerencia de Fonte III (patch) — a auditoria que planejava as proximas releases achou tres findings emitidos por agente e ausentes do enum, e DOIS deles foram introduzidos pelas duas releases anteriores.** As v1.75.0 e v1.76.0 declaram fechar a classe "declarado numa ponta, nao cabeado na outra". Elas a cometeram: a Doutrina de remediacao (v1.76.0) manda os dois revisores emitirem `additive_remediation_suspect` e o identificador nao existe em schema nenhum; a regra 23 (v1.75.0) determina que "cada criterio de aceite declara `assertion_kind`" e o campo nunca foi criado — nem no bloco da task, nem no da slice-spec. **Regra sem campo e regra morta; finding sem enum e finding invisivel.** Terceiro caso, pre-existente: `transversal_layer_gap` e emitido pelo `wave-reviewer` e definido em `schemas/modeling/per-lens/lens-21-schema.md` — schema legitimo, mas **nao** o contrato que o consumidor do relatorio le.

**A pergunta que importa nao e "como consertar os tres", e "por que o guard nao os pegou".** A Categoria X (`--orphan-findings`, v1.65.0) existe exatamente para esta classe e tem o finding certo (`finding_emitted_not_defined`). Ela falhou por **dois defeitos de precisao**, e ambos sao mais interessantes que os achados:

1. **A rede era cega por sufixo.** O grep de coleta cobria 10 sufixos (`_gap`, `_drift`, `_missing`, …) e **nenhum** dos findings introduzidos depois casava: `_suspect`, `_unabsorbed`, `_as_pass`, `_failing`. Um guard que nao ve o identificador nao o cruza — e a ausencia de achado vira sinal de saude.
2. **"Definido em ALGUM schema" era teste fraco demais.** Para finding emitido por agente de relatorio, a definicao tem de estar no **enum do schema que governa aquele relatorio**. Foi por essa fresta que `transversal_layer_gap` passou anos: definido em algum lugar, invisivel onde importa.

**A correcao aplicou a doutrina da propria v1.76.0 sobre ela mesma.** O impulso era criar uma categoria nova (`orphan_quality_finding`) — o caminho aditivo. Mas a Categoria X ja cobre a classe: acrescentar uma categoria paralela seria exatamente a **remediacao puramente aditiva** que a doutrina manda evitar. Entao a Categoria X foi **afiada**, nao duplicada.

### Fixed

- **`additive_remediation_suspect`** registrado no enum `category` + `categories_explained` de `spec-review-schema.md` e `wave-review-schema.md`.
- **`assertion_kind: presence | absence | non_vacuity`** criado em `acceptance_criteria[]` **nos dois** schemas (task e slice-spec), com **`absence_guard`** — o campo que declara o que garante que HAVIA algo a procurar, porque a forma degenerada da assercao de ausencia (varrer conjunto vazio) e verde por construcao.
- **`transversal_layer_gap`** registrado no enum de `wave-review-schema.md`.
- **`agents/quality/spec-reviewer.md`** deixa de **re-listar** categorias na identidade (citava 6 de 18) e passa a apontar o enum do schema como fonte unica — a re-listagem e o que drifta.
- **`1..31` em contratos ATIVOS** de um plugin com 32 lentes: `decision-axes-gate-schema.md`, `branch-gate-mode-schema.md` e os tres templates do MODELING_PORTAL. Menções historicas (CHANGELOG, `secao-10`, tabela do PROTOCOLO) **preservadas** — markers historicos nunca bumpam.

### Changed

- **Categoria X afiada em tres frentes.** (a) A coleta passa a ter **duas direcoes com fontes diferentes**: o universo DECLARADO vem dos enums (le-se a lista, nao se adivinha) e so o universo EMITIDO precisa de heuristica. (b) A rede de sufixos da direcao (B) mais que dobrou, com a advertencia de que **ela sera insuficiente de novo** — todo finding novo com sufixo inedito acrescenta o sufixo na mesma release que o cria. (c) Sub-finding novo **`finding_defined_in_wrong_contract`**: definido em schema que nao governa o emissor.
- **Tres classes de isencao explicita.** Ampliar a rede produziu 7 candidatos novos e **5 sao ruido legitimo**: nome de campo (`fallback_reason`, casado por `_reason`), sub-finding sob categoria-pai (5.11.4/5.11.5 sob `lens_portal_compliance`) e referencia cruzada a finding de outro relatorio (`modeling_drift`, `stack_fidelity_gap`). Nomear o ruido e o que torna a rede larga utilizavel — um guard com mais falso positivo que achado e um guard que ninguem le.

### Deferred

- **`portal_fallback_drift`** continua sem enum porque **nao existe `schemas/quality/portal-review-schema.md`** — a unica ausencia entre os sete relatorios de qualidade. O guard passa a reporta-lo com nota, e a correcao e criar o schema, nao silenciar o finding. Escopo da release de portal.
- **`finding_returned_to` (v1.76.0) e nao-funcional e tem caminho de crash alcancavel.** O EdgeType entrou no catalogo em memoria e **nao** no `CHECK` da tabela `edges`; provado empiricamente que o INSERT falha com `IntegrityError`. Como `edges_from_manual` filtra pelo catalogo, **um revisor que siga o contrato escrito na v1.76.0 derruba o rebuild inteiro**. Correcao na proxima release, junto do bump de schema do grafo — este patch nao mexe em DDL.

### Counts

92 agentes, 121 skills, 92 schemas, 83 templates, 93 migracoes.

**Affects materialized projects: NAO** — patch plugin-interno. Migracao de continuidade: `migrations/v1.76.0-to-v1.76.1.md`.

---

## [1.76.0] - 2026-08-08

**Review Soberano 360 — o review mais barato do ciclo era opcional em tres skills e obrigatorio numa quarta, e o achado nao tinha para onde voltar.** Duas metades do mesmo pipeline carregavam contratos opostos: `/plan`, `/task` e `/implement` diziam "recomendado, nao obrigatorio", enquanto o `impl-executor` §0.1 ja **bloqueava** com `spec_review_missing` severidade `critical`. A metade permissiva era a que o operador lia primeiro — e o review ficava opcional exatamente na fase em que corrigir ainda custa pouco.

**E quando o review encontrava, o achado morria no relatorio.** O revisor emite para `reviews/**`; **nenhuma lente consome `reviews/**`**. O pipeline detecta os proprios defeitos com competencia — em auditoria, a maioria dos achados veio dos proprios agentes do plugin, nao de inspecao externa — e nao tinha **canal para agir sobre eles**: um achado de tempo-de-spec so voltava a modelagem por ato humano. Era o defeito que impedia o plugin de aprender com o que ele mesmo detecta.

**A terceira frente e a remediacao — a fase menos observada do ciclo.** A spec e revisada, o relatorio e revisado, e a escrita que os conserta e tratada como ato terminal. O vocabulario inteiro e aditivo ("acrescentar campo", "adicionar checagem"), e nao existe passo que pergunte se a peca deve **encolher**. Ciclos puramente aditivos plantam defeitos novos a cada rodada, e a natureza deles migra de *dentro da peca nova* para *entre pecas de remediacoes diferentes* — o custo e **composto**. A rodada que subtraiu produziu zero.

### Added

- **EdgeType `finding_returned_to`** (prosa + motor **na mesma release**, sem excecao): o canal de ENTRADA de achado. Review → artefato competente para absorve-lo, com `finding_ref` e `finding_state: aberto | absorvido | recusado`. Sem reverso natural — quem cobra e o revisor da onda seguinte.
- **`wave-reviewer` passo 5.16 `finding_unabsorbed`**: le do indice os achados devolvidos a artefatos da onda que seguem `aberto` e re-emite (`medium` na primeira revisao, **`high` a partir da segunda** — reincidencia significa que o achado voltou, foi ignorado, e voltou de novo). `recusado` **exige** racional; recusa sem racional conta como `aberto`. **Snapshot sem a chave: no-op DECLARADO no relatorio, nunca silencioso** — rodar sobre indice inexistente e ler vazio, e vazio seria indistinguivel de "nenhum achado em aberto", a classe exata que a v1.73.0 fechou nas lentes.
- **`verdict_written_by`, `second_pass_required` e `pass_history[]`** nos dois schemas de review. O veredito passa a declarar **autoria**: quem remediou um achado nao pode ser quem o aprova, e o gate a jusante confere o campo contra o autor da remediacao. Ate aqui a separacao de papeis existia so na doutrina — duas vezes, o que impediu a auto-aprovacao foi conduta de agente, e onde a cultura falhar o defeito passa.
- **Doutrina de remediacao** nos dois revisores: subtracao antes de adicao; tabela ANTES x DEPOIS obrigatoria; `additive_remediation_suspect` quando a correcao de um defeito **estrutural** so acrescenta; e a regra de retratacao — **retratar no ponto de origem, nunca anexar ao lado do erro**, porque ratificacao por anexacao deixa o texto pre-ratificacao vivo no mesmo artefato e o leitor seguinte encontra o antigo primeiro. Corolario canonico: **o estado vive em UM lugar por artefato; os demais o CITAM.**

### Fixed

- **`/plan`, `/task` e `/implement`** passam a **bloquear** na ausencia de relatorio de spec-review, alinhando-se ao contrato que o `impl-executor` ja impunha. Valvula: **override registrado** com justificativa e TTL de 14 dias, mesma gramatica dos gates — quem pula, pula por escrito.
- **`pass_history[]` resolve o veredito em dois lugares.** O padrao de re-revisao era append-log no **corpo** e o plugin nao dizia o que fazer com o **frontmatter** — que e exatamente o que os gates leem. O frontmatter passa a refletir a passada corrente; o historico vive na lista.

### Design

- **Prosa e detector na mesma versao, sem excecao.** `finding_unabsorbed` so entrou porque `finding_returned_to` entrou junto no motor. Publicar a categoria antes do emissor recriaria a classe "declarado numa ponta, nao cabeado na outra" — que este trem de releases existe para fechar, e que a propria historia do plugin mostra custar dezenas de releases para pagar.
- **Bloquear com valvula, nao sem ela.** Endurecer um gate sem saida transforma disciplina em atrito e produz contorno criativo. O override registrado com TTL preserva a velocidade e deixa rastro.
- **Reincidencia escala a severidade.** Um achado em aberto na primeira revisao e trabalho pendente; na segunda, e sinal de que o canal nao esta sendo lido.

### Deferred

O trem de releases v1.72.0–v1.76.0 fechou o Tier 0 e os defeitos de maior alavancagem de uma auditoria ampla. O que ficou mapeado e **nao** entrou, em ordem de alavancagem estimada:

1. **DAG de Ferro** — `_dag.md` sem schema de conteudo: a forma varia por onda (prosa em 0-1, tabela em 2+) e nada no artefato declara qual forma usa, entao todo consumidor re-deriva o formato e a forma errada perde eixos em silencio. Inclui `axis_id` com namespace por lente (IDs colidem dentro da mesma onda), `choice_authority` declarado, cross-check aritmetico nao-removivel, e a prova por injecao no `/dag`.
2. **Estado que Nao Mente** — status derivado por fecho transitivo de `depends_on` (hoje `pending` com upstream `blocked` afirma prontidao falsa); parada como desfecho de primeira classe; agregador de obrigacoes em aberto no `/status`; verde **datado** ("passou quando escrito" vs "passa agora"); recontagem de divida diferida na reabertura.
3. **SDD Sem Pontas Soltas** — a familia "nao ha onde dizer": `evaluated_at`, `observable_via`, separacao assertion/mechanism, `writes_to[]` (territorio de escrita, nao so ordem), `exclusive_resources[]`, `failure_classification` ("exit 127 nunca e violacao de codigo"), `baseline_measured_at`, `enforced_by` em ADR com null explicito.
4. **Fronteiras da Verdade Empirica** — `/canonize` mutando o corpo junto do frontmatter; regra de arbitragem `core/` x `core/`; "apos falha de subagente, o DISCO e a autoridade"; achado de ausencia exigindo `pattern` + `counter_check`; `negative_checks[]` como campo de primeira classe.
5. **Arquetipos para Todos os Tamanhos** — nenhum arquetipo de portal preve operador solo, e guards com cardinalidade de time no antecedente sao **silenciosos por construcao** em N=1: devolvem "sem violacao" sem medir nada, produzindo output indistinguivel de saude. Inclui `guard_scale: absolute | proportional` e o veredito `not_evaluable` com causa.
6. **Edge Identity 1.7** — `target_section` na identidade da aresta (hoje N seções do mesmo arquivo colapsam numa aresta so, e quanto mais preciso o autor, mais ele perde); split `content_changed` x `semantic_drift`; classe de alvo persistida. Exige bump do `SCHEMA_VERSION` do grafo e migracao regenerativa.
7. **Fronteira de Ambiente 360** — doutrina de CI no `devops-production-protocol`: escopo herdado de configuracao atingindo quem nao tem o pressuposto; "um artefato de supressao nao pode morar dentro do escopo que ele suprime"; `toolchain:` unica que o pipeline instala e o desenvolvedor reproduz; e smoke test que exercita **capacidade**, nao existencia.
8. **Segunda onda de medicao e processo** — refinamentos que dependem do vocabulario-base introduzido em v1.75.0 e so ancoram depois de uso real. Reavaliar apos dois ciclos, pela pergunta que guiou este trem: *isto tornou o rigor mais barato?*

### Counts

92 agentes, 121 skills, 92 schemas, 83 templates, 92 migracoes.

**Affects materialized projects: SIM** — doc-only + um `/brain-map rebuild` para materializar o EdgeType novo. Relatorios antigos sem `verdict_written_by` sao tolerados. `migrations/v1.75.0-to-v1.76.0.md`.

---

## [1.75.0] - 2026-08-08

**Medicao com Instrumento 360 — o ciclo de execucao registrava QUE validou, e nao com que instrumento, nem o que o verde significa, nem se o verde ainda vale.** Desde a v1.58.0 toda task deterministica persiste `validation_evidence`. Isso fechou a lacuna de *existir* evidencia. Ficou aberta a de **provar**: o numero que a task afirma nao carregava o comando que o produziu; o comando de verificacao era prosa que ninguem executava; um RED nunca visto falhar contava como TDD; `skipped` somava com `passed`; e uma DoD "satisfeita" nunca era confrontada com o disco.

**A raiz e sempre a mesma.** Um numero sem o instrumento que o produziu viaja com autoridade de fato canonico enquanto o comando fica para tras — e numeros **envelhecem dentro do proprio ciclo**, muitas vezes invalidados por tasks da mesma fatia. Uma DoD fechada por julgamento nao omite so o artefato: omite **a medicao que teria encontrado a omissao**. Um teste nunca visto falhar e indistinguivel de um teste que **nao pode** falhar — e o RED vacuo e mais facil de escrever, porque nao exige entender o mecanismo. E `skip` compartilha exit code com `pass` na maioria dos runners, o que permite a um tier inteiro nunca executar enquanto o agregado soma verde.

**E a contraparte positiva:** esta release sistematiza o unico mecanismo que se provou eficaz contra o impulso de prosseguir — o **pre-compromisso escrito antes da medicao**. Escrito depois, e racionalizacao do que ja se decidiu; escrito antes, nomeando o resultado desconfortavel, a saida que alguem razoavel vai propor para nao parar, e por que essa saida e o defeito, ele segura a decisao no momento em que o caminho facil esta disponivel. Custa uma duzia de linhas.

### Added

- **Quatro blocos de prova no `task-schema`** (regra 21), todos `null`-ate-executar e todos com **leitor nomeado** — campo sem leitor nao entra, aplicacao reflexiva da regra que impede contrato declarado numa ponta e nao cabeado na outra:
  - **`measured_claims[]`** — `claim` + `instrument` (o comando literal) + `value` + **`unit`** + `measured_at`, mais `expires_when` e `derived_from`. Numero sem unidade e ambiguidade silenciosa: quando uma tabela mistura colunas de unidades diferentes, **isso e o achado**.
  - **`dod_evidence[]`** — `attestation_kind` (`mechanical_existence` | `command_result` | `human_ack`) + **`predicate`**, a condicao decidivel sobre a saida. **Escrever o predicate e o teste:** se nao existe predicate que torne o comando decidivel, o comando nao serve como verificacao — e tentar escreve-lo revela isso.
  - **`red_proven`** — `failure_output` **literal** ("o visto falhar") + `red_modality`, com `pipeline_rejection` para a fatia cujo produto **e** a verificacao: ali o RED e o mecanismo reprovando, e vale a regra **nenhum criterio e satisfeito pelo mecanismo que a propria fatia constroi**.
  - **`precommitment`** — escrito antes da medicao, com os quatro campos na ordem que importa.
- **`validation_evidence` com tres colunas** (regra 22): `passed`/`failed`/`skipped` + `skipped_detail`. Tier declarado obrigatorio com 100% skip conta como `failed` para efeito de DoD.
- **`assertion_kind: presence | absence | non_vacuity`** em criterio de aceite (regra 23). `tests_required` e booleano e nao distingue asserção de presenca de asserção de **ausencia**, cuja forma degenerada — varrer um conjunto vazio — e verde por construcao. Quando `absence`, declara-se tambem **o que garante que havia algo a procurar**: o alvo da varredura tem o mesmo tamanho da frase que ela prova.
- **Cinco findings novos no `impl-review-report-schema`**: `measured_claim_without_instrument`, `skip_counted_as_pass`, `dod_attestation_missing`, `dod_item_unverifiable`, `red_never_seen_failing`.

### Changed

- **`impl-executor`** ganha o sub-passo **5.0** (pre-compromisso antes de medir), **2.5** (tres colunas; skip nunca e verde), **2.6** (prova do RED) e os passos **6** (re-executar os instrumentos dos claims no fechamento — uma vez por task, nunca copiar de run anterior; atestacao mecanica de cada item de DoD, com `test -e` para todo artefato que a task declara entregar).
- **`impl-orchestrator`**: `done` passa a exigir `dod_evidence[]` com predicates satisfeitos, alem de `validation_evidence.result: passed`. Tier obrigatorio 100% skip nao fecha.
- **`/implement`** descreve o ciclo com os dois novos momentos — o pre-compromisso antes de medir e o fechamento com instrumento.

### Design

- **Todo campo novo entrou com leitor nomeado.** Um schema que cresce sem consumidor produz teatro: campo preenchido de qualquer jeito, porque ninguem o le. A regra foi aplicada como criterio de admissao, nao como recomendacao.
- **O revisor confere DECIDIBILIDADE do predicate, nao a verdade dele.** A verdade e do instrumento; ao revisor cabe recusar o predicate que nao decide nada. E a divisao que mantem a revisao barata.
- **`dod_item_unverifiable` e `medium`, nao `high`.** Nao e defeito de execucao: e sinal de que o item de DoD foi escrito de forma nao verificavel e precisa ser decomposto. Tratar como falha do executor puniria quem revelou o problema.

### Counts

92 agentes, 121 skills, 92 schemas, 83 templates, 91 migracoes.

**Affects materialized projects: SIM** — doc-only, campos `null`-por-default. Tasks ja `done` nao sao reabertas; os findings novos valem para fechamentos posteriores a migracao. `migrations/v1.74.0-to-v1.75.0.md`.

---

## [1.74.0] - 2026-08-08

**Rebuild Truthfulness — o parser e tolerante por design, e a tolerancia produzia a pior assinatura de falha possivel: sintaxe valida, semantica perdida, zero sinal.** O extrator do `brain-map` tem vocabulario fechado: o que ele nao reconhece, ele ignora. Isso e correto — e significa que uma chave escrita num dialeto que ele nao le devolve **zero entradas**, e zero e exatamente o que uma chave legitimamente vazia devolveria. **Nada no artefato distingue "ancorado" de "parece ancorado".** As ancoras declaradas simplesmente nao viram edges, o artefato passa impecavel na leitura humana, e o grafo fica sem as arestas mais load-bearing.

A release nao muda o parser. Ela faz o extrator **recusar o vazio suspeito** — emitindo warning quando ha corpo e nao ha extracao — e instala, no mesmo gesto, o instrumento que faltava do outro lado: **o P17 cobra um limite em bytes de um ator que nao tem ferramenta de byte**. Um agente dispoe de `Read`/`Glob`/`Grep`; nenhum conta bytes. Cobrar medicao de quem nao pode medir nao produz medicao, produz estimativa — e estimativa de tamanho por leitura erra em ordem de grandeza **nos dois sentidos**, o que a torna ruido, nao vies. Nenhum prompt calibra ruido. O hook, que ja roda em toda escrita, tem `os.stat`: entao ele mede e **devolve o numero**.

### Added

- **Tres detectores de "vazio suspeito" no `brain_rebuild.py`**, todos funcoes puras de conteudo (compativeis com a asserção de idempotencia do harness):
  - **`frontmatter_zero_extraction`** — chave conhecida com corpo e 0 entradas extraidas. Cobre as chaves de topo (`sources`, `consumers`, `manual_edges`, `parts`, `must_read_together_with`) e as familias aninhadas (`anchor_refs.*`, `spec_anchors.*`). O caso que mais escapava e o **inline**: `sources: [{path: x}]` e YAML de fluxo valido, e o leitor de blocos devolve vazio para ele **por design** — era exatamente por ai que a chave sumia.
  - **`duplicate_frontmatter_key`** — chave de topo repetida. YAML mal-formado: parsers permissivos aplicam `last-wins` em silencio, parsers estritos erram. Um artefato que so funciona sob o parser mais permissivo da cadeia nao e valido — e quando os dois blocos divergem, metade dos leitores enxerga uma verdade e metade enxerga outra.
  - **`leaked_toolcall_markup` / `leaked_prompt_fragment`** — markup de invocacao de ferramenta e fragmento de prompt com path de home de outra maquina, vazados para dentro de artefato canonico. O segundo e a forma exata de prompt-injection: instrucao embutida em dado, num substrato que agentes posteriores leem como verdade.
- **Instrumento de P17 no ponto de escrita** (`brain_reverse_link_hook.py`): o hook `PostToolUse` mede o arquivo com `os.stat` e devolve o **numero medido** quando ele cruza 90% do gatilho canonico de 50 kB, com a instrucao explicita de **nao re-estimar por leitura**. Contraparte doutrinaria em `_core/COHESIVE_FRAGMENTATION_PROTOCOL.md` (secao "Instrumento de medicao"), e gate **pre-write** no passo 9.5 da skill `/model` — porque uma capacidade que mede o estouro DEPOIS de gravar entrega um monolito mais um aviso, e a fragmentacao passa a custar uma reescrita.
- **`derive_dag.py` recusa a extracao vazia.** Ate aqui, lente sem `axis-cross.md` era pulada com `continue` e parse que devolvesse zero eixos produzia lista vazia: **sucesso e fracasso tinham a mesma assinatura**. Agora `axis_source_missing`, `lens_number_missing` e `axis_extraction_zero` (arquivo COM tabela e 0 eixos extraidos — tipicamente header de 1a coluna diferente de `Eixo`, regra R1 do contrato de derivacao) sao findings que bloqueiam `check` e `rebuild`, como os de onda.
- **Grupos (n)-(q) no `--self-test` do rebuild** e **(e)-(f) no do reverse-link**, todos **mutation-tested**: converter a fixture de fluxo YAML para bloco indentado faz (n) falhar; remover o markup vazado faz (p) falhar. Cada grupo assere tambem a **contraprova** — o detector nao pode acusar a forma correta nem artefato limpo. Um detector que nunca pode acusar nada e indistinguivel de um que nunca dispara.
- **Caso sintetico no `selftest` do `derive_dag`**: o header canonico da primeira coluna e mutado em memoria e o parse tem que passar a devolver zero — prova de que a deteccao existe, em vez de disciplina de operador.

### Fixed

- **`deliveries_implemented` era estruturalmente incapaz de contar em layout flat.** A chave de delivery era sempre o prefixo antes de `/tasks/`. Correto no layout aninhado (`sdd/deliveries/{d}/tasks/`), onde o prefixo E a delivery; no layout **flat** (`sdd/tasks/*.md`) o prefixo degenera para `sdd` e **todas as tasks do projeto caem num balde unico** — o contador so pode valer 0 ou 1, e 1 apenas se cada task de cada delivery estiver `done`. Agora a chave respeita os dois layouts, derivando a delivery do `spec_ref` no caso flat; task flat sem `spec_ref` fica **fora** do computo **com aviso** (`flat_task_without_spec_ref`), nunca imputada a um balde arbitrario — imputar produziria contagem errada com aparencia de contagem certa.
- **Guard de plugin ausente no terceiro caminho de deteccao.** `_is_inside_plugin` protegia `is_core_artifact` e `is_strategic_artifact` desde a v1.43.3 e **nunca foi estendido a `is_brain_artifact`**. Consequencia: a arvore do proprio plugin tem `templates/brain/metadata.yaml` — um TEMPLATE, com `project_slug:` no corpo —, entao o ancestor walk o encontrava e tratava a pasta de templates do plugin como Brain de projeto. **Toda edicao em `templates/brain/` (isto e, toda sessao de `/self-improve`) emitia instrucao espuria de reverse-link + aviso de layout custom.** Guard assimetrico e a assinatura do defeito: a protecao existia em dois de tres caminhos, e ninguem cruzou a lista de caminhos com a lista de guards. Coberto por asserção propria.

### Changed

- `frontmatter_zero_extraction` e `duplicate_frontmatter_key` entram no gate do rebuild **independentemente do diff**, como os ciclos `depends_on`: nao sao divergencia entre rodadas, sao artefato mal-formado. Os dois detectores de vazamento ficam como **warning informativo** nesta release — introduzir detector novo nao deve converter rodada verde em vermelha por surpresa; a calibragem de ruido vem antes do bloqueio.

### Design

- **O alinhamento do numero veio antes da implementacao.** O primeiro rascunho do instrumento de P17 usava 20k tokens x 4 bytes = 80 kB. O gatilho canonico do protocolo e **50 kB de bytes brutos**, e o proprio protocolo explica por que: em portugues com diacriticos o tokenizador real produz ~1.5-1.6x o que `bytes/4` sugere, entao o gatilho em bytes ja embute a margem. Manter os 80 kB teria criado, no ato de corrigir a medicao, uma divergencia entre o instrumento e a doutrina que ele serve.
- **Contraprova em todo detector.** Cada grupo de asserção verifica que o detector pega o caso plantado **e** que nao acusa a forma correta. Sem a contraprova, um detector pegajoso passa no teste exatamente como um detector correto.
- **A rede de seguranca nao substitui o gate.** O hook continua medindo no pos-write, mas o gate de fragmentacao entra **antes** do write: quando a rede dispara, o monolito ja existe.

### Counts

92 agentes, 121 skills, 92 schemas, 83 templates, 90 migracoes.

**Affects materialized projects: SIM** — nenhum artefato e reescrito, mas o proximo `/brain-map rebuild` pode parar no gate em projetos que carregam YAML de fluxo ou chave duplicada (comportamento desejado), e `deliveries_implemented` passa do 0/1 degenerado para o valor real em layout flat, disparando `counter_drift` uma vez ate o rebuild regravar. `migrations/v1.73.0-to-v1.74.0.md`.

---

## [1.73.0] - 2026-08-08

**Lente Honesta 360 — o veredito de coerencia podia ser verde sobre uma consulta que a propria lente declarou nao ter feito, e nenhum artefato de revisao cruzava os dois campos.** O plugin construiu 32 lentes que consultam um portal doutrinario em runtime, um revisor que audita a consulta e um indice deterministico que a conta. E deixou tres frestas pelas quais um verde escapa sem lastro.

**Fresta 1 — o portal e inalcancavel por construcao.** O portal vive no **plugin-root**; o `cwd` do agente de lente e o **Brain do projeto**. Um `Glob` relativo ao `cwd` procurando `_core/MODELING_PORTAL/...` nao alcanca o plugin: volta vazio. E **vazio e indistinguivel de inexistente** — o agente conclui, de boa-fe, que o portal "nao foi materializado" e segue. Pior: os 31 agentes que carregavam o fallback transitional mandavam, nesse caso, "prosseguir usando o bloco 'Conteudo Integral da Lente' abaixo" — **bloco que foi removido na v1.11.0**. A instrucao de fallback apontava para o vazio havia 62 releases.

**Fresta 2 — o campo nao tinha schema.** `decisions[]` e `provenance.consults_canonical[]` eram escritos pelos 32 agentes e cobrados **pelo nome** pelo `wave-reviewer` (§5.11.4/5.11.5) — e **nenhum schema os definia**. Sem definicao nao ha enum; sem enum, `outcome` aceita prosa livre e o motivo escrito vira uma afirmacao sobre o estado do plugin que ninguem consegue falsear, mas que revisores humanos leem como fato verificado.

**Fresta 3 — o veredito nao declarava dependencia da checagem.** Nada impedia `axis_combination_coherence: coherent` sobre uma consulta `deferred`. Um verde emitido sobre uma checagem que nao aconteceu e, em qualquer rollup a jusante, **indistinguivel** de um verde legitimo.

**A correcao e barata e fecha a classe.** Path absoluto com root declarado; enum fechado com `not_evaluated`; `failed_absolute_path` obrigatorio no `deferred` (o campo que torna a afirmacao **falseavel**); e duas checagens no revisor — uma que **mede o disco** (`Glob` no path que a lente disse ter falhado) e outra que **cruza os dois campos**. O criterio que guiou o desenho: tornar o rigor mais **barato**, nao mais obrigatorio.

### Added

- **`schemas/modeling/lens-output-schema.md` §2.5** define `decisions[]` e `provenance.consults_canonical[]` — o que os 32 agentes ja escreviam e o revisor ja lia, agora com enum: `axis_combination_coherence: coherent | acceptable | antipattern | invalid_override | **not_evaluated**`, `outcome: modeled | deferred`, `consultation_kind`, e o campo novo **`failed_absolute_path`**.
- **Regras de validacao 14, 15 e 16.** R14: `axis_combination_coherence` so carrega veredito quando AMBAS as consultas tem `outcome: modeled` — qualquer `deferred` obriga `not_evaluated`. R15: todo `deferred` carrega o path absoluto tentado. R16: obrigatoriedade com **grandfathering** — lentes anteriores a esta release nao sao bloqueadas pela ausencia.
- **`_core/BRAIN_ROOT_RESOLUTION.md` §6.5 — resolucao de `{plugin_root}`**, o segundo root. Ate aqui o protocolo canonico so descrevia como achar o Brain do projeto; o root da doutrina do plugin nao tinha algoritmo escrito, o que e a raiz da fresta 1. Fast-path `CLAUDE_PLUGIN_ROOT`, fallback por ancestor walk ate `.claude-plugin/plugin.json` (o mesmo marcador que o guard dos hooks ja usa), e tres invariantes — sendo a INV-2 a que importa: **ausencia de resultado nunca vira conclusao de inexistencia**.
- **`wave-reviewer` 5.11.6 `deferred_with_extant_portal`** (`critical`): para cada consulta `deferred`, um `Glob` no `failed_absolute_path`; existindo o arquivo, o `deferred` e **erro reportavel, nao escolha**. `deferred` sem o path tambem e `critical` — sem ele a afirmacao nao e falseavel. E o unico sub-finding de 5.11 que **mede o mundo** em vez de ler o que a lente declarou.
- **`wave-reviewer` 5.11.7 `coherence_verdict_over_unconsulted`** (`critical`): cruza `axis_combination_coherence` com o `outcome` das duas consultas. Ambas as categorias registradas no enum e no `categories_explained` do `schemas/quality/wave-review-schema.md`.
- **`templates/brain/lens-output.md`** ganha a secao 2.5 espelhando o schema — o template nao carregava nenhum dos campos que o revisor cobrava.

### Changed

- **Varredura uniforme nos 32 agentes de lente** (aplicada por script deterministico com contagem esperada por regra — divergencia aborta sem escrever nada): (a) leitura do portal por **path absoluto** `{plugin_root}/...`; (b) a instrucao de fallback morta substituida pela regra de `deferred` + `failed_absolute_path`, com a proibicao explicita de concluir inexistencia; (c) enum de coerencia com `not_evaluated`; (d) `outcome` com `failed_absolute_path`; (e) passo de gravacao resolvendo pela **track ativa** em vez do path de trunk hardcoded — 32 de 32 agentes gravavam no trunk por hardcode, contradizendo o proprio passo 2 e o Principio 11; (f) Principio 4 ganha **"a lente NAO CRIA eixo"** — disciplina que tres lentes seguiam por bom senso e que nenhum contrato declarava; um agente menos disciplinado produziria decisao sem rastreabilidade de DAG, indistinguivel de drift na revisao seguinte.
- **`_core/MODELING_PORTAL/README.md`**: o passo 4.6 canonico passa a declarar a resolucao por path absoluto, a regra do `deferred` falseavel e a obrigatoriedade de `not_evaluated`.

### Fixed

- **Contrato que manda gravar com tool-set que proibe (`wave-reviewer` e `spec-reviewer`).** Ambos declaravam `tools: [Read, Glob, Grep]` enquanto o proprio contrato manda "GRAVE o relatorio" — o custo caia no orquestrador em 100% das execucoes. Os dois agentes e as duas skills (`/wave-review`, `/spec-review`) ganham `Write`/`Edit`, e o Principio 5 passa a declarar a fronteira real: **read-only sobre o substrato revisado, write-enabled exclusivamente sobre o proprio relatorio**.

### Design

- **Definir o que ja existe, nao inventar vocabulario novo.** O enum de `outcome` ficou `modeled | deferred` porque e o que os 32 agentes escrevem e o que o motor projeta — introduzir um terceiro vocabulario no schema recriaria, no ato de corrigir, a divergencia que a release fecha.
- **A verificacao mede o disco.** 5.11.6 e a unica checagem de portal que nao le uma declaracao: ela testa a afirmacao com um `Glob`. Uma afirmacao de inexistencia sem o path que falhou nao e falseavel — e uma afirmacao nao-falseavel atravessa o pipeline com a mesma autoridade de um fato medido.
- **Grandfathering em vez de reescrita em massa.** As regras novas valem para lentes gravadas a partir desta release. Reescrever artefatos existentes trocaria um problema real por um risco maior, e a doutrina do plugin ja resolve isso por backfill (o precedente e 5.11.1).
- **A varredura de 32 arquivos aborta em bloco.** O script declara, por regra, quantos arquivos deve tocar; divergencia nao escreve nada. Extracao de 0 sobre N declarado e **erro**, nunca resultado — a mesma classe que esta release corrige nas lentes.

### Counts

92 agentes, 121 skills, 92 schemas, 83 templates, 89 migracoes.

**Affects materialized projects: SIM** — doc-only, com grandfathering. Nenhum artefato e reescrito. `migrations/v1.72.0-to-v1.73.0.md`.

---

## [1.72.0] - 2026-08-08

**Hook Envelope Contract — o hook de Stop emitia um envelope que o host rejeitava inteiro, e a rejeicao aparecia como erro no chat do operador a cada turno.** O contrato de saida de hook do claude-code trata `hookSpecificOutput` como um **union DISCRIMINADO POR EVENTO**: `hookEventName` e o discriminante e e obrigatorio em todas as variantes. O `brain_drift_check_hook.py` montava `{"hookSpecificOutput": {"additionalContext": ...}}` — JSON **sintaticamente valido e semanticamente invalido**. Sem o discriminante o host nao consegue tipar o objeto, descarta a saida inteira (o `additionalContext` junto) e imprime `Hook JSON output validation failed` no chat. Nenhuma protecao do hook dispara, porque do lado dele nada falhou: ele sai com exit 0.

A causa-raiz de segunda ordem e mais interessante que a primeira: **a especificacao interna estava incompleta**. O docstring "Contrato dos eventos" de ambos os hooks descrevia a saida como "JSON com `hookSpecificOutput.additionalContext`" e **nao mencionava `hookEventName`**. O hook de Stop, escrito na v1.34.0, implementou o docstring literalmente; o hook irmao, mais antigo, ja emitia o campo em 7 de 7 emissoes. Ou seja: o contrato correto era conhecido dentro do repositorio e a omissao era local a um arquivo — mas a descricao errada permaneceu como fonte, e **propagou por copia para os dois adapters de provider**, que ainda por cima **destruiam** o `hookEventName` do hook canonico ao reagregar o envelope. `grep hookEventName CHANGELOG.md` retornava zero em 687 kB: o campo nunca havia sido tratado como contrato em nenhuma release.

Terceira camada, e a que explica a **frequencia**: o debounce prometido nao existia. `DEBOUNCE_TTL_SECONDS = 3600` estava declarada desde a v1.34.0 e **nunca era lida** — constante morta. O debounce real era uma fingerprint do **texto inteiro do alerta**, e o texto carrega contadores; qualquer variacao numerica furava a supressao. Como drift persistente e justamente o caso em que o alerta importa, o operador via a mensagem de erro a cada turno.

E a quarta: `brain_reverse_link_hook.py` emitia sob **`SessionEnd`**, evento que **nao consta** do enum de eventos que aceitam `hookSpecificOutput`. Falha analoga latente, e sem beneficio — no SessionEnd direto nao ha assistente vivo para ler `additionalContext`. A emissao so tem consumidor real no wire-format interno dos adapters, que invocam esse hook dentro do Stop DELES; passa a ser condicionada a um marcador explicito.

**A licao que a release institucionaliza:** um hook que viola o contrato de envelope **nao tem como saber** — ele sai com exit 0 e a falha so existe do lado do host. Por isso os quatro emissores ganham `--self-test` proprio, e o primeiro assert de cada um e o contrato de envelope. O self-test provou o valor na propria escrita: pegou um defeito no debounce novo (estado em formato legado abortava a funcao antes de regravar, o que teria mantido o alerta por turno para quem ja tinha o arquivo antigo).

### Fixed

- **`hooks/brain_drift_check_hook.py`**: o envelope passa a carregar `hookEventName`. O valor e o evento recebido no stdin, **sanitizado** contra o par que este hook serve (`Stop`/`SubagentStop`), com fallback `Stop` — eco cru reproduziria a rejeicao sob qualquer wiring futuro fora do enum.
- **`providers/codex/hooks/codex_hook_adapter.py` e `providers/antigravity/hooks/antigravity_hook_adapter.py`**: mesma omissao, herdada por copia. `_run_hook` passa a devolver `(additionalContext, hookEventName)` em vez de descartar o discriminante do filho, e a re-emissao declara o evento do proprio host. No Antigravity, os nomes dotted provisorios (`session.end`, `turn.end`, `agent.stop`) **nao sao discriminantes validos** e sao mapeados para `Stop`.
- **Debounce real no drift-check**: chaveado pelo **conjunto de CLASSES de drift ativas** (`counter_drift`, `broken`, `section_drift`, `stale`, `core_drift`), com o TTL que a constante sempre prometeu. Alerta quando o drift aparece, re-alerta quando uma classe **nova** surge, e volta a lembrar so apos o TTL. Variacao de contador dentro das mesmas classes nao re-alerta — a sugestao (`/brain-map rebuild`) e identica em qualquer magnitude. Estado no formato legado (texto plano) e tratado como ausente e migrado, **sem abortar a gravacao**.
- **`hooks/brain_reverse_link_hook.py`**: o flush de `SessionEnd` deixa de emitir `hookSpecificOutput` na invocacao direta (evento fora do union do host, e sem assistente para ler). A emissao permanece **apenas** sob o marcador `adapter_reemit`, posto pelos adapters — wire-format interno que nunca chega ao validador. Os efeitos colaterais (finalizacao do heartbeat, limpeza de estado) rodam nos dois caminhos, como antes.
- **`manifests/modules.json` e `manifests/components.json`**: contagens defasadas ha varias releases (81 agentes, 81 skills, 77/82 schemas, 38/68 migracoes) reconciliadas com o real. `hooks:canonical` passa a nomear o `brain_drift_check_hook.py`, que existia desde a v1.34.0 e nunca constou do manifesto.
- **`hooks/hooks.json`**: a descricao dizia "header canonico (10 campos)" contra os 9 campos minimos do `schemas/core/core-artifact-schema.md`.

### Added

- **`--self-test` nos quatro emissores de envelope** (`brain_drift_check_hook.py`, `brain_reverse_link_hook.py` e os dois adapters), cada um com um `_assert_envelope` que exige `hookEventName` presente, dentro do enum do host e igual ao evento esperado — com stdout vazio permanecendo saida legal (no-op). Cenarios cobrem eco de evento, fallback, supressao por classe, re-alerta por classe nova, re-alerta por TTL vencido, migracao de estado legado, no-op sem `.db`, no-op fora do Brain, ausencia de envelope no SessionEnd direto e preservacao do flush sob `adapter_reemit`. Fecha a lacuna nomeada na v1.71.0: ate aqui, **nenhum** hook de evento tinha cobertura.
- **Contrato de envelope escrito onde o proximo autor tropeca**: o docstring "Contrato dos eventos" dos dois hooks canonicos, a `description` de `hooks/hooks.json` e o docstring dos dois adapters passam a enunciar a obrigatoriedade do discriminante e a listar os eventos que aceitam `hookSpecificOutput`.

### Changed

- Permissoes normalizadas para `0755` nos seis arquivos Python com shebang que estavam `0644` (`brain_drift_check_hook.py`, `brain_rebuild.py`, `derive_dag.py`, `generate_image.py`, `render_init.py`, `antigravity_hook_adapter.py`). Nao-causal sob `python3 <path>`, mas era divergencia de higiene entre irmaos.

### Design

- **Eco sanitizado, nao eco cru.** O hook poderia devolver `hook_event_name` verbatim. Preferiu-se restringir ao par de eventos que ele serve, com fallback: um wiring futuro (ou um adapter) que o invoque sob outro nome reproduziria exatamente a falha que este campo existe para evitar. O mesmo criterio governa os adapters — nenhum caminho pode emitir valor fora do enum do host.
- **Implementar o debounce em vez de remover a constante morta.** Remover consertaria a mentira do docstring e manteria o ruido por turno. A condicao de drift e persistente por natureza; o comportamento util e alertar na mudanca de **natureza**, nao de magnitude, e lembrar periodicamente.
- **A emissao de SessionEnd nao foi apagada, foi condicionada.** Apagar quebraria o flush multi-provider, que e o unico consumidor real. O marcador `adapter_reemit` separa o wire-format interno (adapter↔hook) do contrato externo (hook↔host) — e o skew de instalacao parcial degrada para perda do lembrete de flush, com heartbeat e estado preservados.

### Counts

92 agentes, 121 skills, 92 schemas, 83 templates, 88 migracoes.

**Affects materialized projects: NAO** — os hooks vivem no plugin; nenhum artefato de projeto muda. Migracao de continuidade: `migrations/v1.71.0-to-v1.72.0.md`.

---

## [1.71.0] - 2026-07-29

**Graph Integrity 360 — a mesma classe de bug que a v1.69.0 fechou para os nodes `core:` seguia de pe em todo o resto do motor, e o maior contrato morto do plugin ganha produtor.** Auditoria adversarial do subsistema de grafo encontrou quatro bugs reais, todos silenciosos, e uma lacuna de teste que explica por que nenhum deles foi visto: **a v1.69.0 embarcou a canonizacao track-aware sem nenhuma cobertura de regressao** — a fixture era trunk-only, sem um unico diretorio `briefing/branches/`, e o `--self-test` nao asseverava nenhum dos comportamentos novos. Os bugs: (1) `track`/`branch_slug` de nodes e edges nao-`core:` eram carimbados com a track **da sessao** em vez de derivados do **caminho do artefato**, o que anulava na pratica o filtro de contadores por track da v1.58.0; (2) `node_id` colidia entre trunk e branch — a lente da branch e sua gemea de trunk resolviam para a mesma chave e o trunk **sobrescrevia** a branch, que simplesmente **nao existia** no `node_index`, com edges de node id nulo; (3) a costura da propria v1.69.0 — o hook carimbava a versao pela track **ativa** enquanto o motor comparava pelo **anchor**, fabricando drift num sentido e mascarando no outro; (4) o Stop-hook de drift era track-blind e lia o bloco errado do metadata, disparando `counter_drift` a cada turno em projeto multi-track, logo apos um rebuild limpo. Mais o contrato morto: **`canonical_divergences_index`** — declarado no schema, semeado no template, lido por cerca de trinta consumidores e **sem produtor desde a v1.34.0**.

### Added

- **`canonical_divergences_index` passa a ser EMITIDO** (`shadowed_in_branch[]` com `artifact`, `branch_artifact`, `branch_slug`, `trunk_edge_count`, `branch_edge_count`, `diff{added,removed}`), sempre presente (lista vazia em rodada com trunk ativo) e integrado a `INDEX_CONTRACT_KEYS`, de modo que o self-check do indice passa a exigi-lo para sempre. **A pre-condicao era a correcao de track**: sem tracks confiaveis nos edges, sombreamento e incomputavel — foi por isso que a chave ficou 37 releases sem produtor, e nao por esquecimento. Escopado a branch **ativa** (invariante "nunca cruzar branches").
- **Os 13 campos que o schema prometia em `node_index["core:*"]`** — incluindo `pointed_from_anchors[]` — passam a ser projetados. E o que torna o guard `branch_canonization_desync` (v1.69.0) computavel a partir do indice: `core_index` carrega uma **contagem**, nao os anchors, e seu rollup e trunk-dominante, de modo que o estado exato que o guard caca (anchors de trunk e de branch coexistindo apos um merge) era **invisivel**.
- **Fixture `hooks/fixtures/branch-track/`** (15 arquivos) e quatro grupos de asserção novos no `--self-test`: `(j)` nenhum id de fixture contem `@` (pre-flight do sufixo), `(k)` indice de sombreamento emitido, `(l)` extras de `core:` projetados, `(m)` **branch-track** em cinco variantes — track derivada do caminho nas duas sessoes, node ids colididos coexistindo, `core_index` track-aware, drift contra o branch-briefing **e** o fallback ao trunk quando ele nao e legivel, rollup trunk-dominante em anchors mistos, contadores por track, e `shadowed_in_branch` com counts e diff corretos. Cada asserção foi **mutation-tested** (16 mutantes; todos capturados).
- **Alerta de `core_drift` no Stop-hook** — a unica superficie proativa do plugin nao surfaceava nada do que a v1.69.0 construiu; tudo so aparecia se o operador rodasse `/radar` ou `/status` a mao.
- **Guard de downgrade de schema** — o schema prometia a deteccao desde sempre e nada a implementava. Emite **aviso**, nunca bloqueia: `.db` e YAMLs sao inteiramente derivados dos `.md`, entao um rebuild sob plugin antigo nao perde verdade, e bloquear o unico comando que reconstroi o grafo encalharia o projeto sem ganho de seguranca.

### Changed

- **`track`/`branch_slug` de nodes e edges passam a ser DERIVADOS DO CAMINHO** (helper `track_of_path`, puro e total). Os docs ja prometiam isso — a correcao e no motor, a favor do schema. Consequencia imediata: o filtro `WHERE track=...` dos contadores volta a filtrar, e a regra de skip de sombreamento do `brain-map` torna-se firavel pela primeira vez.
- **`node_id` de artefato de branch ganha o sufixo `@{branch_slug}`**; trunk permanece byte-identico. O sufixo venceu o prefixo por uma razao concreta: queries `LIKE 'sdd:slice-spec-%'` continuam casando, enquanto um infixo teria removido silenciosamente as tasks de branch dos contadores — trocaria um bug por outro. `detect_renames` aprendeu que a re-chaveagem e migracao, nao rename.
- **O hook carimba `briefing_version_at_last_update` pela track DO ARTEFATO** (derivada dos seus proprios `pointed_from_anchors[]`, com rollup trunk-dominante em anchors mistos), caindo na track ativa **so** quando o artefato tem zero anchors. `inject_core_header` idem. Fecha a costura da v1.69.0 nos dois sentidos.
- **Leitura de `sdd_progress` vira track-scoped em ambos os lados** — no Stop-hook e no proprio motor (`parse_metadata`), que lia file-wide (primeira ocorrencia = o bloco do trunk). A escrita ja ia para o bloco certo desde a v1.58.0; so a leitura ficara para tras. Corrigido tambem o `in_active_track` de `derive_counters`, que testava `branches/{slug}/` e nunca casava com o layout canonico `branches/{NNN}-{slug}/` — `deliveries_implemented` era **0 em toda sessao de branch**.
- **Seeds do grafo alinhados ao contrato do emissor** e, mais que isso, **verificados por derivacao**: o `render_init.py` passou a extrair `INDEX_CONTRACT_KEYS` + `SCHEMA_VERSION` do motor e a exigir que o seed os satisfaca — chave de contrato ausente vira falha de `/init`, nao um grafo fora de contrato materializado em silencio.
- **Docs do grafo alinhados nos dois sentidos, com a direcao declarada caso a caso.** O doc venceu onde sua promessa era o contrato coerente (semantica de track, indice de sombreamento, extras de `core:`); o motor venceu onde a forma emitida tem consumidores vivos (`brokenness_index` achatado, `orphan_artifacts` como strings, `previous_paths` como strings, campos de `stale_transitions`). `edges_by_type_index` ganhou o marcador historico que faltava no corpo.
- **`drift_magnitude_days` removido como campo e mantido como ausencia explicada** nos cinco consumidores que o nomeavam — num deles a prosa montava o valor concatenando **dois** campos, nenhum dos quais existe. A escada de severidade que dependia dele descrevia um `max(versao, tempo)` que o motor nunca computou.
- **`brain-trend` de-escopa honestamente a serie historica de core drift**: nao ha arquivos de historico por run desde a v1.34.0, `metrics_json` e inserido `None` fixo, e `edge_stale_history` nao cobre core drift porque os edges com drift permanecem `valid` por doutrina. O unico historico real e `git log` sobre o `index.yaml` versionado — e e isso que a skill passa a oferecer.
- **`SCHEMA_VERSION` do grafo `1.5 -> 1.6`** no emissor, nao so na documentacao.

### Fixed

- Layout legado de branch (`branches/{slug}/` sem o prefixo `NNN-`) degradava para trunk **em silencio**; agora avisa. `core_artifact_id` duplicado colapsava sem aviso. `incoming_anchors_count` era pre-dedup e podia exceder os edges materializados. `SyntaxWarning` de sequencia de escape invalida no docstring do hook, que poluia todo parse do arquivo.
- **A deteccao do `branch_canonization_desync`** (v1.69.0) apontava para um indice que nao servia o dado; passa a nomear as duas fontes que de fato servem.

### Design

- **A lacuna de teste e o achado mais importante desta release.** Os tres primeiros bugs puderam existir porque nada os observava: a v1.69.0 embarcou seu comportamento-titulo com cobertura zero. A fixture de branch nao e um extra — e a condicao de "pronto" que faltava, e por isso as asserções foram mutation-tested em vez de apenas escritas.
- **Compatibilidade retroativa como criterio de aceite, nao como esperanca.** O golden do cenario trunk-only foi diffado contra o motor antigo: `AGENTS.md` byte-identico, `edges.yaml` diferindo so no `schema_version`, `index.yaml` ganhando exatamente os tres deltas aditivos deliberados. Zero churn de edge id, de track ou de ordenacao. Foi essa exigencia que decidiu o esquema de `node_id` — o sufixo preserva o trunk; o prefixo nao preservaria.

### Counts

**92 agentes, 121 skills, 92 schemas, 83 templates, 87 migracoes.**

**Affects materialized projects: SIM** (aditivo/nao-bloqueante — uma acao: `/brain-map rebuild` uma vez, obrigatorio em projetos com branch ativa, que e onde os artefatos passam a existir no indice pela primeira vez). Migracao: `migrations/v1.70.0-to-v1.71.0.md`.

## [1.70.0] - 2026-07-29

**A ponte SDD que a v1.68.0 pulou — e o guard que impede a proxima insercao de repetir o erro.** Uma auditoria completa do plugin revelou o padrao: a v1.68.0 inseriu `/compliance` na familia transversal, atualizou corretamente o literal da cadeia (Categoria W) e cabeou briefing -> modelagem -> implementacao, mas **pulou silenciosamente a ponte SDD**. Na pratica, uma obrigacao P0 como "consentimento tecnicamente aplicado antes do processamento" nunca virava criterio de aceite: aparecia pela primeira vez no `impl-reviewer`, **depois do codigo escrito** — exatamente o defeito que o bloco `transversal_bindings` existe para eliminar. E a causa-raiz nao era descuido: **nenhuma categoria do coherence-check media se um membro da familia estava cabeado ponta a ponta**. A Categoria W audita a *frase*; ninguem auditava o *encanamento*. Esta release corrige o caso concreto, varre os debitos herdados da mesma classe nas outras transversais, e instala a **Categoria AA** — a matriz-roster auto-mantida que torna a omissao detectavel.

### Added

- **Categoria AA do `/plugin-coherence-check` — `--transversal-roster-audit`.** A **matriz-roster canonica auto-mantida** (capability x 9 superficies de fiacao: SDD binding, linha do `sdd-slice` §4.3, topico do spec-review, rota do impl-orchestrator, finding no enum do impl-review, canal claude-md, gate de `/readiness launch`, enum do branch-manifest, finding §5.12 do wave-reviewer). Findings **`transversal_wiring_gap`** (`high`; **`critical`** quando a superficie ausente e o SDD binding ou o enum de fidelidade — as duas que fazem a obrigacao chegar *antes* do codigo) e **`transversal_roster_drift`** (`high`, audita nos **dois sentidos**: capability sem linha, ou linha divergente do arquivo). Mesmo mecanismo de auto-manutencao da Categoria W: a release que insere um membro atualiza a matriz na MESMA release.
- **`transversal_bindings.compliance`** em `schemas/sdd/slice-spec-schema.md` §13 (`domains[]`, `obligations_lifted[]`, `evidence_required[]`, `anchor_to[]`) + a linha de **superficie regulada** em `agents/sdd/sdd-slice.md` §4.3 (gatilho verbatim do `impl-orchestrator`) + o wiring completo do `spec-reviewer` (context-load, §5.12 e a nova §5.12.1).
- **Dimensao de Conformidade no `/readiness launch`** (agora **9 dimensoes**, a nova em 3o lugar, ao lado da de Seguranca — as duas restricoes externas): `launch_compliance_p0_open` e `launch_compliance_obligation_unowned`, ambos `critical`, graph-gated. O plugin gateava go-live num P0 de seguranca aberto e embarcava com um P0 regulatorio nao cumprido.
- **Findings novos:** `unowned_compliance_obligation` (spec-reviewer §5.12.1 — obrigacao liftada sem dono downstream; `high`, `critical` quando P0), `wireframe_fidelity_gap` (`high` — secao do esqueleto estrutural perdida em silencio no codigo), `brand_token_fidelity_gap` (`medium` — projeto brand-only sem art-direction: tokens verificados contra o brand book), e a familia `{security,devops,data_vision,compliance}_domain_gap` (`medium`) + `foresight_gap_silenced` (`critical`), que quatro skills protocolares prometiam e ninguem emitia.
- **Categoria P.5** do coherence-check — emissao das tres regras estruturais de `core/compliance/` (`compliance_obligation_untagged`, `compliance_global_missing`, `compliance_obligation_register_missing`), definidas no schema desde a v1.68.0 e nunca emitidas; mais o self-check equivalente no passo de verificacao do `briefing-compliance`.
- **Tres rotas retro-cabeadas no `impl-orchestrator`**: conteudo escrito (v1.54.0 — o `sdd-planner` ja afirmava que ela existia e ela nao existia), contrato de API (v1.47.0) e empirica generica (v1.57.0).

### Changed

- **`transversal_bindings` deixa de ser write-only.** Os sub-blocos passam a ser o **seletor primario** de quais docs `core/` viajam ao executor (`impl-orchestrator` + `impl-executor` passo 1.5); a deteccao heuristica de superficie permanece como **fallback** para specs anteriores a v1.52.0. Ate aqui, so o `empirical[]` era lido a jusante — o resto era escrito pela SDD, cobrado pelo spec-reviewer e ignorado pela implementacao, que re-detectava tudo por heuristica.
- **Enum de categoria do `impl-review-report-schema`** ganha `compliance_fidelity_gap` e `deployment_gate_fidelity_gap` — ambos ja **emitidos** por agentes e nunca definidos (a classe `finding_emitted_not_defined` da propria Categoria X).
- **Canal claude-md do app** (`claude-md-generator` §4.6 + `_core/APP_GLOBAL_INSTRUCTIONS_TEMPLATE.md` §6.1) passa a surfacar a postura regulatoria canonizada nas duas pontas — a mesma classe de drift que a v1.58.0 fechou para `security` e a v1.68.0 reintroduziu para `compliance`.
- **`impl-devops`** ganha read-path condicional a `core/compliance/` — era o dono **declarado** da mecanica operacional das obrigacoes (residency, jobs de retencao, retencao de evidencia) sem ter como enxerga-las. **`impl-eval-executor`** passa a consumir `core/security/` (o threat model canonizado semeia goldens adversariais, complementando a Lente 16) e `core/compliance/` (decisao automatizada e revisao humana semeiam evals HITL/refusal).
- **`impl-frontend` + `impl-reviewer`:** o `structural_skeleton` da spec vira **contrato estrutural** entregue ao executor (cada secao materializa ou entra em `non_goals`), com fidelidade verificada no impl-time — antes o wireframe so era cobrado no spec-time e uma secao perdida no codigo nao era pega por nada.
- **`branch-manifest`:** `compliance` no enum de `transversal_reruns[].capability` (sem ele, uma branch que re-roda `/compliance` na Rota F nao podia ser registrada e o guard `branch_canonization_desync` nunca a veria) + o template passa a semear `transversal_reruns[]` e `core_artifacts_affected[]`, campos que o schema tem desde a v1.66.0 e o template nunca teve.
- **`component_orchestration`** ganha cláusula de exclusao deliberada em `sdd-slice` §4.3.1 e no `spec-review-schema` — chega a spec somente pela Lente 13 (consumidora primaria whole-substrate), nunca pela via generica. Antes era silencio, nao decisao.
- **Escopo da Categoria W estendido a `templates/`** — a violacao de cadeia viva encontrada na auditoria (`templates/core/architecture-vision-root.md`, cadeia de tres membros) sobreviveu tres releases por estar fora do escopo de varredura, nao por falta de regra.
- **`_core/EMPIRICAL_PROTOCOL.md`:** a tabela-resumo de topicos dedicados troca as listas literais por **ponteiro** ao `CORE_FOLDER_PROTOCOL.md` — enumeracao que vive longe da coisa enumerada drifta a cada insercao, e essa tabela ja estava cinco releases atras.
- **Doutrina VIVA do briefing-mestre** (`parts/02-fases.md`) passa a incluir conformidade nas duas enumeracoes de re-execucao transversal — a classe de finding que a v1.66.1 formalizou (as clausulas de release da parts/05 estavam certas; a doutrina viva das partes 01-04 nao).
- **GUIDE:** `/compliance` deixa de ser subsecao aninhada (§1.7.6.1) e ganha ordinal inteiro (§1.7.7), com §1.7.8-§1.7.12 renumeradas — o aninhamento e reservado as capacidades **fora** da cadeia, e um membro pleno herdava a numeracao errada.

### Fixed

- **`README.md`:** as contagens de componentes estavam defasadas por cerca de 17 releases (86/95/82/60/68/23 contra 92/121/92/83/86/28) e a linha da fase Briefing omitia Compliance com contagem errada. **`AGENTS.md`:** total de agentes 91 -> 92.
- **Inconsistencias de severidade reconciliadas:** `unowned_compliance_obligation` (`high`, `critical` quando P0) em cinco arquivos; `{topic}_domain_gap` (`medium`) e `foresight_gap_silenced` (`critical`) alinhados as declaracoes protocolares pre-existentes. Sem isso a release embarcaria a contradicao que o proprio `finding_severity_inconsistent` detecta.
- **`_core/AGENTS.md`** (o indice de `_core/`) nao tinha linha para `CODE_QUALITY_PRINCIPLES_CATALOG.md`, embora o arquivo exista, esteja na lista canonica da Categoria H e tenha tres consumidores declarados.
- Sintaxe `/readiness --scope launch` normalizada para a forma posicional canonica; aridade em `CORE_FOLDER_PROTOCOL.md`; comentario ordinal no `brain_reverse_link_hook.py`; enumeracoes append-only de "sincronia bilateral" no `/canonize`; aritmetica dos globais no `/compliance`; `briefing-devops` sem `data-vision` nos insumos.

### Design

- **Quatro achados da auditoria eram a mesma omissao em quatro altitudes** — o enum do branch-manifest, o template do branch-manifest, a doutrina viva de `parts/02-fases.md` e a tabela-resumo do `EMPIRICAL_PROTOCOL.md`. A lista de capacidades transversais nao estava sendo tratada como conjunto coeso: **toda enumeracao que vive num arquivo diferente da coisa enumerada drifta na proxima insercao.** A resposta desta release e estrutural, nao pontual: onde possivel, a enumeracao virou **ponteiro**; onde ela e necessaria, virou **matriz auto-mantida com guard**.
- **A Categoria W provava que o mecanismo funciona.** Ela audita a cadeia literal e e explicitamente auto-mantida — e a v1.68.0 a atualizou corretamente. O problema e que a W aprova uma capacidade cabeada pela metade, porque mede a frase. A AA estende o mesmo mecanismo ao encanamento, e audita nos dois sentidos para que esquecer qualquer um dos lados dispare.
- **Nenhum flag de task novo.** As tres rotas retro-cabeadas e o seletor primario usam **payloads derivados da spec como sinais de roteamento**, seguindo a doutrina que as rotas de seguranca e regulatoria ja aplicavam ("NAO ha flag de task nova"): os flags decidem estrategia de validacao (TDD/EDD/DevOps), os payloads decidem quem enriquece e o que viaja ao executor.

### Counts

**92 agentes, 121 skills, 92 schemas, 83 templates, 86 migracoes.**

**Affects materialized projects: NAO.** Release aditiva e opt-in — nenhum arquivo muda de lugar, nenhum campo obrigatorio novo. Efeito observavel: um `/spec-review` sobre spec existente de projeto com `core/compliance/` canonizado pode passar a emitir `transversal_binding_gap`/`unowned_compliance_obligation` — deteccao passando a funcionar onde era cega, nao acao exigida. Migracao: `migrations/v1.69.0-to-v1.70.0.md`.

## [1.69.0] - 2026-07-29

**Canonize 360 — a canonizacao passa a resolver pela track ativa, e a contradicao viva que o Evolving 360 deixou aberta se fecha.** A v1.66.0 tornou as capacidades transversais **re-executaveis dentro de uma branch** (Rota F), com o `core/` global reconciliado no merge e revertido no abandono. Mas parou antes do **apontamento**: o `/canonize` seguia declarando `Track ativa = trunk` como pre-condicao, enquanto o `evolving-feature` ja instruia "re-canonizar quando estabilizado". Na pratica, uma branch que rodasse um rebrand produzia substrato novo que **nenhuma lente daquela branch podia consumir como canonico**. A distincao que resolve isso e a espinha desta release: **o ARTEFATO permanece global; o APONTAMENTO passa a ser track-aware.** Em branch, o bloco "Apontamento Canonico" e gravado no `branch-briefing.md` e bumpa a versao dele — nunca a do trunk; os anchors carregam o prefixo `briefing/branches/{NNN}-{slug}/`, e e desse prefixo que o grafo **deriva** `track`/`branch_slug` (nao ha campo novo). No merge, o `evolving-router` promove o apontamento ao trunk sob human-gate por substrato — a **segunda escrita autorizada no briefing do trunk apos o congelamento**, ao lado do append ao `iteration_log`, e deliberadamente tao restrita quanto ela: cirurgica, limitada ao bloco, com preview, exclusiva do fluxo de merge. O corpo narrativo do trunk permanece imutavel.

### Added

- **`_core/ACTIVE_TRACK_RESOLUTION.md` §4.8.1 — o contrato normativo** da canonizacao track-aware: artefato global x apontamento track-aware, semantica dos anchors de branch, registro no manifesto, reconciliacao merge/abandono, a segunda escrita autorizada no trunk, o efeito no grafo, o guard e o escopo explicitamente excluido.
- **`skills/canonize/SKILL.md` Passo 1.2 — Active Track Resolution.** A skill **nao tinha** passo de resolucao de track: o trunk era uma pre-condicao documental que nada verificava. Agora resolve o alvo do apontamento e, em branch, anuncia o efeito ao operador antes de qualquer escrita.
- **`agents/evolving/evolving-router.md` §8.1bis — a promocao no merge.** Roda por entrada de `transversal_reruns[]` com `canonized_in_branch: true`, entre a consolidacao de gates (§8.1) e o git-landing (§8.2). Human-gate **por substrato** (aprovar / ajustar o texto / recusar — nunca tudo-ou-nada), com o bloco da branch e a secao do trunk (ou sua ausencia) lado a lado mais o delta linha a linha.
- **Finding `branch_canonization_desync`** (Categoria P do `/plugin-coherence-check`, severidade `high`) — irmao de `core_refresh_pending_merge_desync`: la o **artefato** ficou carimbado sem reconciliar, aqui o **apontamento** ficou.
- **`schemas/project/branch-manifest-schema.md`** — `impact.transversal_reruns[]` ganha `canonized_in_branch`, `canonical_anchors[]` e `canonization_promotion` (`null | pending | promoted | reverted`), com regra de validacao propria declarando escritores e leitores.
- **`hooks/brain_rebuild.py`** — helpers `derive_track_from_anchors()` (puro e total: sem anchors ou qualquer anchor de trunk -> `trunk`; todos de um mesmo slug -> `branch`; slugs mistos -> trunk-dominante) e `read_branch_briefing_version_local()`.
- **Documentacao:** `GUIDE.md` §7 ganha "Canonize 360 — canonizar dentro de uma branch"; `README.md` ganha a nota equivalente; `_core/PLUGIN_BRIEFING/parts/03-qualidade-e-tracks.md` ganha a secao "Canonizacao Track-Aware".

### Changed

- **Os seis trunk-locks abertos.** (1) A pre-condicao `Track ativa = trunk` do `/canonize` vira contrato track-aware. (2) `_core/ACTIVE_TRACK_RESOLUTION.md` §4.8 mantem `core/` global e ganha §4.8.1. (3) O fluxo `--from-core` do `briefing-ingest` resolve o briefing-alvo pela track, bumpa a versao do alvo e grava anchors com prefixo de branch; `skills/ingest/SKILL.md` **deixa de saltar** o passo de Active Track Resolution nesse modo — o salto era o que travava a canonizacao no trunk por omissao. (4) `project-structure-curator` e `brain-map` param de pular silenciosamente em branch: o `AGENTS.md` raiz segue trunk-only, mas o modo `from-core` passa a atualizar a tabela viva **dentro do briefing da branch** — antes, canonizar de uma branch deixava a tabela desatualizada justamente onde o `/canonize` acabara de escrever. (5) Os `core:` nodes do grafo deixam de ser carimbados `track: trunk` incondicionalmente e passam a derivar `track`/`branch_slug` dos anchors; a deteccao de drift de artefato ancorado em branch compara contra a versao do **branch-briefing**. (6) O manifesto da branch e o `evolving-router` fecham a reconciliacao.
- **A doutrina de imutabilidade do trunk passa a enumerar DUAS escritas autorizadas** pos-congelamento, ambas do fluxo de merge do `evolving-router`, ambas cirurgicas e human-gated: o append ao `iteration_log` (§8.1 passo 7) e a promocao do bloco "Apontamento Canonico" (§8.1bis). Amendado em `agents/evolving/evolving-router.md` (a regra fundamental do §8 e a clausula de exclusividade do §8.1 passo 7) e em `schemas/briefing/briefing-schema.md`.
- **Ordem canonica do fecho de branch:** `§8 (Brain) -> §8.1 (gates) -> §8.1bis (canonizacao) -> §8.2 (codigo git) -> merged: true`, atualizada em todas as suas ocorrencias, incluindo a pre-condicao do `merged: true` e a reconciliacao com `/track --mark-merged`.
- **§8.3 (abandono)** reverte os anchors de branch junto do git-restore dos refreshes pendentes; o **substrato permanece materializado e global** — o que se desfaz e o apontamento.
- **`schemas/_graph/`** — contrato derivado-dos-anchors documentado, campos de track em `core_index[]`/`core_drift_index[]`, `SCHEMA_VERSION` do grafo `1.4 -> 1.5`.
- **`schemas/core/core-artifact-schema.md`** — `pointed_from_anchors[]` admite paths de branch; anchors de trunk e de branch coexistem no mesmo artefato; a dimensao de track e derivada do path, **sem campo novo**.
- **`agents/quality/wave-reviewer.md` §5.12** — substrato canonizado na branch ativa conta como canonizado para as lentes daquela branch; para o trunk, so apos a promocao.
- **`skills/track/SKILL.md`** — mudar de track muda o briefing-alvo do `/canonize`; `--mark-merged` manual avisa quando ha promocao pendente.
- **`AGENTS.md`** — adendos aos Principios 11 (canonizacao resolve pela track; a segunda escrita autorizada) e 16 (anchors de branch; track derivada do path; drift contra o branch-briefing).
- **Escopo excluido, reafirmado:** `/empirical` (bootstrap), `/strategic-map`/`/strategic-def` e o `AGENTS.md` raiz permanecem **trunk-only** — cada um ganhou nota apontando que o que se tornou track-aware foi a **canonizacao** de substratos, nao a criacao deles.

### Fixed

- **`schemas/briefing/briefing-schema.md`** — o enum de `action:` do `iteration_log` omitia `gate_consolidation`, escrito pelo `evolving-router` desde a v1.7.0. Corrigido junto com a inclusao de `canonization_promotion`.

### Design

- **A distincao artefato-x-apontamento e o que torna a release aditiva.** Nao ha overlay de `core/` por branch, nao ha copia, nao ha migracao de arquivo. O unico estado novo e um prefixo de path que ja era representavel — e por isso a dimensao de track e **derivada**, nunca um campo a mais no header.
- **A segunda escrita autorizada no trunk foi desenhada para ser tao estreita quanto a primeira.** Cirurgica, limitada ao bloco, com preview obrigatorio, human-gated por substrato e exclusiva de um passo do fluxo de merge. Ampliar a imutabilidade do trunk seria o caminho facil e errado; a release acrescenta uma excecao nomeada, nao uma rota de contorno.
- **Backward compatibility verificada por construcao — e o que exatamente muda.** Um projeto trunk-only nao sofre **nenhuma regressao semantica**: `derive_track_from_anchors([])` e `derive_track_from_anchors([anchor de trunk])` retornam `("trunk", None)`, exatamente o valor que o motor cravava antes; o `--self-test` do `hooks/brain_rebuild.py` passa nas nove asserções, incluindo idempotencia byte-identica de `core_drift_index`/`core_index` entre rodadas. A serializacao, porem, **nao** e byte-identica a v1.68.0, por dois deltas deliberados e aditivos: as chaves `track`/`branch_slug` nas entradas de `core_drift_index[]`/`core_index[]`, e o bump de `SCHEMA_VERSION` `1.4 -> 1.5`. O bump vai no **emissor** (a constante do hook), nao so na documentacao — deixar o motor em `1.4` enquanto o schema documenta `1.5` seria embarcar drift real, e o proprio fluxo de "deteccao de bump" do schema trata a subida como esperada (transicao em `schema_version_history[]`, resolvida pelo `/brain-map rebuild`). Por isso a release declara `affects_materialized_projects: SIM`, com um unico passo: re-rodar o rebuild.

### Counts

**92 agentes, 121 skills, 92 schemas, 83 templates, 85 migracoes.**

**Affects materialized projects: SIM** (aditivo/nao-bloqueante — o proximo `/brain-map rebuild` re-projeta o snapshot com a dimensao de track; os campos novos de manifesto sao lazy). Migracao: `migrations/v1.68.0-to-v1.69.0.md`.

## [1.68.0] - 2026-07-29

**Reversao formal da doutrina de folding de compliance e o nascimento do `/compliance` — a obrigacao regulatoria como territorio proprio, entre o `/devops` e o `/security`; mais o production-protocol que faltava ao `/data-vision`.** A v1.45.0 registrou que nao deveria existir uma capacidade `/compliance`, porque uma quarta transversal "materializaria as mesmas medidas num terceiro lugar do pipeline". A premissa era falsa: um dominio de seguranca responde *como proteger*, nunca *qual regime incide sobre este produto, que dever concreto ele cria, em que prazo, com que evidencia e quem o materializa*. Dobrado dentro do `/security`, o escopo regulatorio herdava as heuristicas de aplicabilidade da seguranca e **regimes inteiros ficavam sem lar** — acessibilidade legal, protecao do consumidor, obrigacao fiscal, saude, financeiro, governanca de IA. O `/compliance` e uma **varredura**: le TODO o briefing e TODO o `core/` (product-vision, architecture-vision, harness, system-planes, data-vision, devops, brand/wireframes, engines) procurando tudo que precisa ser narrado em conformidade, para que nada passe despercebido quando as lentes da modelagem passarem. O folding sobrevive como **fronteira**: `/compliance` = a OBRIGACAO; `/security` Domain 11 (re-escopado) = a MECANICA DE PROTECAO; Lente 20 (Governance) = o LAR DE MODELAGEM, agora consumindo `core/compliance/` como primaria; familia F4 do `content-writing-protocol` = a AUTORIA do texto legal; `/strategic-map` "compliance map" preservado como camada agnostica. O `_obligation-register.md`, com **dono downstream obrigatorio** por obrigacao, e o mecanismo estrutural que impede a capacidade de virar a duplicacao que a doutrina antiga temia.

### Added

- **Capacidade transversal `/compliance` (Regulatory & Compliance Posture Designer).** `skills/compliance/SKILL.md` (modos `list` / `enrich` / `enrich --domain=<id>` / `refresh`; pre-gate leve **C1-C3** nao-bloqueante: jurisdicoes e mercados-alvo, postura de regime, ambicao de evidencia) + `agents/briefing/briefing-compliance.md` (`color: red`, postura de *senior regulatory & compliance strategist*). Posicao canonica: **apos `/devops`, antes de `/security`**.
- **`skills/compliance-domains/SKILL.md`** — skill protocolar canonica (`non_user_invocable`): **12 Compliance Domains** applicability-gated (regulatory-landscape-jurisdictions, privacy-data-protection-regimes, cross-border-transfer-residency, records-evidence-audit-trail, third-party-processors-dpa, accessibility-inclusion; condicionais consumer-protection-commerce, sector-financial-payments, sector-health, ai-governance-algorithmic-accountability, tax-fiscal-invoicing, certifications-attestations) + 3 frameworks globais + escalas P0/P1/P2 + anti-padroes transversais + foresight prompts + doutrina foresight-gap-nao-silenciado + **§1.1 com a reversao formal da doutrina de folding**.
- **`skills/compliance-production-protocol/`** — conjunto coeso P19 (`cs-compliance-production-protocol`, indice + 5 partes): consent e bases legais, DSR e RTBF, evidencia auditavel e records, residency e transferencia internacional, terceiros/DPA e vendor compliance.
- **`skills/data-vision-production-protocol/`** — conjunto coeso P19 (`cs-data-vision-production-protocol`, indice + 5 partes): contratos e evolucao de schema, pipelines e quality gates, instrumentacao e taxonomia de eventos, retencao/tiering/lineage operacional, experimentacao e activation loops.
- **`schemas/core/compliance-artifact-schema.md`** — header canonico (`canonical_topic: compliance` fixo, **sem remap**), `compliance_doc_kind`, `domain_id` (enum de 12), `regime_posture_declared` (C2), 11 regras de validacao incluindo o **dono downstream obrigatorio** e o aviso de nao-aconselhamento-juridico.
- **Cinco templates** `templates/core/compliance-{readme,domain,posture-decisions,regime-map,obligation-register}.md` (geracao moderna, com frontmatter).
- **Findings novos:** `compliance_canonical_not_consulted` (Lente 20 primaria `critical`; Lentes 28/16/3/26/29 secundarias `high`), `compliance_fidelity_gap` (`impl-reviewer`, `high`, com bloqueio para processamento sem base legal onde a obrigacao P0 exige consentimento), `compliance_posture_not_materialized` (`/readiness` + `briefing-radar`, `medium`, soft), `unowned_compliance_obligation` (`high`).
- **Novo `canonical_topic: compliance`** em `skills/canonize/SKILL.md` (tabela + secao "Canonization especifica de `core/compliance/`" + pre-check de maturidade) e em `_core/EMPIRICAL_PROTOCOL.md`.
- **`GUIDE.md` §1.7.6.1** — subsecao dedicada ao `/compliance` (inserida sem renumerar §1.7.7+).

### Changed

- **Reversao formal da doutrina de folding (v1.45.0).** `skills/security-domains/SKILL.md` §1 substitui a doutrina pela **fronteira canonica com `/compliance`**; o **Domain 11 e re-escopado** de *Privacy & Regulatory Compliance* para **Privacy & Data-Protection Mechanics** (o `domain_id` `privacy-compliance` e preservado — renomear seria drift), passando a consumir `core/compliance/_regime-map.md` + `_obligation-register.md` em vez de re-derivar regimes. O pre-gate **S1** do `briefing-security` passa a ser **minerado** de `core/compliance/_posture-decisions.md` (C1) quando a pasta existe.
- **`agents/modeling/wave-1/lens-20-governance.md` §4.7 reescrito** — `core/compliance/` vira fonte **primaria** (`critical`) e `core/security/` Domain 11 fonte **secundaria** (`high`); a lente modela obrigacao -> controle -> requisito de framework -> RACI (semeado pelo dono downstream) -> cadencia de auditoria (semeada pela evidencia exigida) -> forma de prova.
- **Consumo secundario condicional** em `lens-28-privacy`, `lens-16-risks`, `lens-03-data` (incluindo a arbitragem da colisao guardar-x-apagar), `lens-26-analytics` (consent tecnicamente aplicado ao tracking plan) e `lens-29-content` (o texto legal exigido, com a autoria deferida a familia F4).
- **`agents/quality/wave-reviewer.md` §5.12 + `schemas/quality/wave-review-schema.md`** — mapa `canonical_core_consumption` ganha a linha de `core/compliance/`.
- **Camada de implementacao** — `impl-backend`, `impl-executor` (§1.5), `impl-orchestrator` (rota empirica regulatoria, sem flag de task nova) e `impl-reviewer` (§3.8.1) passam a consumir `core/compliance/` + `compliance-production-protocol`; `skills/implement/SKILL.md` e `skills/review/SKILL.md` estendidos.
- **Cadeia canonica da familia transversal** atualizada para `/harness -> /system-planes -> /data-vision -> /devops -> /compliance -> /security` em todos os sites vivos, incluindo o literal auto-mantido da **Categoria W** do `/plugin-coherence-check` e a regra do finding `transversal_family_chain_drift`.
- **`/data-vision` deixa de ser o membro sem production-protocol proprio.** A fronteira permanece (Lente 3 = substrato fisico de persistencia; Lente 26 = tracking plan concreto + metodo estatistico), mas o **repertorio de producao no impl-time** — que nenhuma das duas carregava — passa a viver em `data-vision-production-protocol`. Prosa viva corrigida em `AGENTS.md`, `GUIDE.md` §1.7.5, `_core/EMPIRICAL_PROTOCOL.md`, `_core/CORE_FOLDER_PROTOCOL.md` e `secao-04-fases-do-plugin.md`.
- **`hooks/brain_reverse_link_hook.py`** — comentario no `CANONICAL_TOPIC_REMAP` registrando que `core/compliance/` **nao precisa de entrada** (pasta == canonico, como `security/` e `council/`).
- **`_core/`** — `CORE_FOLDER_PROTOCOL.md` (pastas canonicas de nome fixo, extensao v1.68.0+), `EMPIRICAL_PROTOCOL.md` (subsecao `canonical_topic: compliance`), `PLUGIN_BRIEFING/parts/05-operacao-e-meta.md` (clausula narrativa da release), `ARCHITECTURAL_PLAYBOOK/secoes/{02,04,05,06}`.
- **`AGENTS.md`** (Natureza, arvore de skills, contagem de agentes da fase Briefing, tabela de cores), **`README.md`** (diagrama, ordem recomendada, tabelas de agentes e skills), **`GUIDE.md`** (§1.7 e §1.7.5/§1.7.7).

### Fixed

- **`skills/security/SKILL.md`** ganha o `allowed-tools: [Read, Write, Edit, Glob, Grep, Bash]` que faltava no frontmatter — assimetria em relacao a `/devops` e `/data-vision`, que ja o declaravam.
- **`manifests/components.json`** — as contagens embutidas nas descricoes estavam defasadas (86 agentes / 95 skills); corrigidas para os valores reais.
- **`_core/ARCHITECTURAL_PLAYBOOK/secoes/secao-06-skills-mapeamento.md`** — backfill das linhas de `/devops` e `/data-vision`, ausentes desde a v1.44.0/v1.46.0, alem das quatro linhas novas desta release.

### Design

- **A obrigacao, a mecanica, a autoria e a modelagem sao quatro donos distintos.** A fronteira nao e uma nota de rodape: e o que impede o `/compliance` de virar a duplicacao que a doutrina de folding temia. O `_obligation-register.md` a materializa como estrutura de dados — toda obrigacao carrega **dono downstream obrigatorio**, e obrigacao orfa e lacuna, nao registro.
- **`/compliance` nao e aconselhamento juridico.** Produz o mapa de deveres na altitude de engenharia de produto para validacao juridica humana. O aviso e obrigatorio no `README.md` e em cada `{domain}.md` (regra de validacao 11 do schema).
- **Doutrina anti-ordinal preservada.** A insercao de um membro novo na familia nao introduziu aridade nem ordinal em prosa viva; a cadeia nomeada e ordenada e a unica forma canonica, e o literal da Categoria W foi atualizado na mesma release, como o proprio protocolo exige.

### Counts

**92 agentes, 121 skills, 92 schemas, 83 templates, 84 migracoes.**

**Affects materialized projects: NAO.** Release aditiva e opt-in — nenhum contrato existente muda de forma incompativel; findings e rotas novos so disparam com `core/compliance/` materializado e canonizado. Migracao: `migrations/v1.67.0-to-v1.68.0.md`.

## [1.67.0] - 2026-07-20

**Endurecimento contra SECTION-ANCHOR DRIFT.** Fecha a classe de defeito onde um edge referencia `arquivo.md#slug`, o **arquivo ainda existe**, mas o `#slug` deixou de resolver porque o heading foi renomeado ou a seção migrou por fragmentação coesa (P19). Um heading com edge de entrada é um **contrato publicado** (linguagem ubíqua), não texto livre — e agora ganha diagnóstico próprio, cura determinística e detecção precoce, sem proibir rename/fragmentação (robustez ao rename, não proibição). Motor + hooks + doutrina; **afeta projetos materializados** (re-derive + heal guiado via `/migrate-project`).

### Added
- **Categoria de auto-fix `broken_section_anchor_with_renamed_heading`** (`agents/transversal/brain-map.md` §2.1-bis). Para cada edge `section_not_found`, o `hooks/brain_rebuild.py` casa o slug antigo contra os headings vivos do alvo (Levenshtein bounded + contenção de tokens, limiar `>= 0.80`, vencedor único com margem) e emite `gate.section_anchor_autofix[]`; a categoria aplica a reancoragem com human-gate por correção. Cobre rename de heading (mesmo arquivo) **e** fragmentação P19 (re-aponta `parent.md#sec → parts[i].md#sec` via `cohesive_sets`). Ambíguos (empate, duplicate slug §10.5, sem candidato) são pulados, nunca adivinhados (`gate.section_anchor_ambiguous[]`).
- **Detecção write-time de rename-ripple** (`hooks/brain_reverse_link_hook.py`). No PostToolUse, quando uma edição remove/renomeia um heading que tem edge de entrada válido, o hook consulta o `brain.db` (mode=ro) e propõe o ripple via `additionalContext`.
- **Warning "SECTION-ANCHOR DRIFT: N edge(s)"** no Stop hook (`hooks/brain_drift_check_hook.py`) — o drift é pego cedo em vez de acumular silenciosamente.
- **Sub-cenário (i)** no harness de self-test de `hooks/brain_rebuild.py` (renomeia um heading-contrato e assere `cause: section_not_found` + a proposta de re-apontamento).
- **Doutrina Rename-Ripple** de 1ª classe (`_core/ANCHOR_RESOLUTION_PROTOCOL.md` §10.4): preservar o slug OU reescrever todas as referências de entrada (`target_section` / `pointed_from_anchors`); fragmentação re-aponta ao sub-fragmento dono.

### Changed
- **`broken` passa a carregar `broken_cause`** (`artifact_not_found` | `section_not_found`) — coluna nova `edges.broken_cause` no `brain.db` (com CHECK), projetada por `v_brokenness` (`COALESCE(broken_cause,'artifact_not_found')`), `brokenness_index.broken[].cause` e `broken_transitions[].cause`. Graph `SCHEMA_VERSION` 1.3 → 1.4.
- Schemas `_graph/{edge,graph-snapshot,sqlite}-schema.md` documentam a coluna, o enum e a nova linha de version-history.

### Fixed
- **Ramo morto do auto-fix §2.1.** A categoria `broken_anchor_with_renamed_target` keava em `artifact_not_found`, string que o motor **nunca emitia** (emitia o composto `artifact_or_section_not_found`); o split torna §2.1 vivo (renames de arquivo) e abre espaço para o §2.1-bis (section drift).
- **Incoerência fonte↔doutrina.** O `ANCHOR_RESOLUTION_PROTOCOL.md` (e o exemplo de `broken_transitions`) já prometia o cause `section_not_found` que o motor nunca produzia — agora produz.

### Design (julgamento técnico das 4 direções propostas)
- **Direção 2 (heal no rebuild) + Direção 4 (warning)** mantidas como núcleo — extensão natural do auto-fix + da fiação de `cause` já existentes, dentro da filosofia "rebuild determinístico + no-reverse-writes".
- **Direção 1 (rename-ripple guard) refinada:** em vez de reescrever a instrução dos 7 agentes de escrita (frágil por compliance de LLM, redundante), estendeu-se o hook PostToolUse **existente** — detecção determinística, centralizada, que pega drift de qualquer escritor (inclusive edições manuais).
- **Direção 3 (IDs de seção estáveis) DEFERIDA** (roadmap/ADR). Universal, mudaria `anchor_format` (quase-breaking) e introduziria uma **nova classe de drift** (registro `sections[]` vs heading real — o mesmo "declarado-mas-não-cabeado" que o Guard 360 combate). A tríade resolve o defeito observado a uma fração do risco.
- Contagens: **91 agentes, 117 skills, 91 schemas, 78 templates, 83 migrações**. Affects materialized projects: **SIM** (rodar `/migrate-project`; ver `migrations/v1.66.1-to-v1.67.0.md`).

## [1.66.1] - 2026-07-20

**Coerência de fonte II (patch).** Fecha os findings reais do `/plugin-coherence-check --full` rodado sobre a própria fonte — e corrige três **falsos positivos que o próprio check gerava** por regras estreitas. Tudo plugin-interno: propagação documental + refino das regras do coherence-check + padronização de schemas. Aditiva/não-bloqueante; nenhum agente/skill/schema/template novo; **não afeta projetos materializados**.

### Changed
- **Briefing-mestre vivo (Categoria documental).** `_core/PLUGIN_BRIEFING/parts/02-fases.md` passa a tecer a v1.66.0 na doutrina viva (antes só constava como release-note na part 05 congelada): **Rota F / Evolving 360** na tabela de rotas de evolução (re-execução transversal em branch, refresh carimbado, ripple bidirecional, contexto holístico via read-path persistido), o **adiamento DEFER** como disposição de primeira classe (`continue_and_defer` → `roadmap/roadmap.md`, lido pelo status), e uma subseção de **capacidades transversais opt-in** (Council em rodadas datadas, decupagem técnica de feature e da saga cross-componente, e o consumo do grupo de Design/product-defense pelas lentes após canonização).
- **Categoria K do coherence-check (premissa corrigida).** A afirmação "a cadeia de arquivos NÃO pode saltar" era **factualmente falsa** — o `migrate-project` filtra por `[current, target)` sobre `from_version`, que tolera saltos. Formalizada a exceção de **salto sancionado** (par sem arquivo é válido quando há nota formal no `migrations/README.md` e as versões puladas são `affects_materialized_projects: false`), alinhando o check ao que o README já documenta (saltos v1.29.x / v1.30.x).
- **Categoria D do coherence-check (falso `template_orphan`).** Passa a varrer `schemas/` (o consumidor canônico de templates de `core/`, via linha `**Templates:**`) e a expandir a notação de chaves `{a,b,c}` — eliminando o falso-positivo massivo que reportava como órfão todo template referenciado por brace-expansion (ex.: `architecture-tribunal-{readme,...}`, `data-vision-{readme,domain,...}`).
- **Tolerância K.3 (`migration_without_trigger`) estendida.** Reconhece o bloco YAML `materialized_impact:` (forma canônica do `migration-impact-schema`, janela ~v1.20–v1.23) como declaração de impacto válida, ao lado da prosa `**Affects materialized projects:**` (janela ~v1.7–v1.13, já coberta em v1.65.1). As 3 migrações v1.20–v1.23 já declaravam impacto pelo bloco YAML — não geram finding.
- **4 artifact-schemas de Design padronizados.** `art-direction`, `design-system`, `product-defense` e `brand` ganham a linha `**Templates:**` que as 11 famílias `core/` mais novas já têm — fechando a orfandade real dos ~9 templates dessas famílias.
- **Substrate doc-drift no `/canonize` (Categoria V).** 4 menções que nomeavam `CLAUDE.md raiz` como output gerado → `AGENTS.md raiz (CLAUDE.md é symlink)`, conforme o Princípio do Output Único. `canonize` estava fora da lista saneada em v1.31.0.

### Design (julgamento técnico dos findings)
- **Descartado (falso positivo):** `enum_value_no_writer` para ADR `superseded`/`deprecated` — os writers **existem** (`evolving-router` grava `status: superseded` na consolidação do merge do trunk; `/deprecate` grava o estado `deprecated`). O grep literal do auditor perdeu o writer escrito como `status: \`superseded\`` (backtick-wrapped). Nenhuma mudança nos gates — escrever `status` no ADR de trunk pelo gate violaria a imutabilidade.
- **Descartado (não-finding):** `argument-hint: ""` vazio em 5 protocol skills `non_user_invocable` — valor vazio não anuncia argumento (borderline; sem churn).
- Contagens: **91 agentes, 117 skills, 91 schemas, 78 templates, 82 migrações**. Nenhuma lente nova; DAG não re-derivado. Affects materialized projects: **NÃO**.

## [1.66.0] - 2026-07-20

**Evolving 360.** Fecha o contrato de contexto holístico do evolving. Quando uma capacidade transversal/da fase de briefing re-roda **dentro de uma branch de evolução** (rebrand, re-scan de segurança, re-harness, re-`architecture-vision`, `/deepen`, `/data-vision`, `/devops`, etc.), ela passa a enxergar as **duas pontas** — o upstream completo do Brain (briefing/trunk/branches consolidadas/gates/modelagem/`core/`/grafo) E a **realidade do código já implementado** — e a emitir o **ripple bidirecional**: "para encaixar esta peça, alterar X na codebase". Aditiva/não-bloqueante; nenhum agente/skill/schema/template novo.

### Added
- **Rota F (re-run transversal) no `evolving-router`.** Detecta quando o item pede/toca a superfície de um substrato transversal já materializado e re-roda a capacidade correspondente em contexto de branch, registrando em `branch-manifest.md#impact.transversal_reruns[]`, cascateando para as lentes consumidoras (Rota B) e para `required_changes` com `route_to_sdd` (Rota D). Enum `route` ganha `F`.
- **Rebrand como caso canônico da Rota F.** `/brand refresh` numa branch é a capacidade primária de um rebrand; cascata documentada: `rerun_product_defense` + `rerun_art_direction` (+ `rerun_wireframes`) + Lentes 24/6/7 + `required_changes[]` de código (tokens/tema/assets em `{slug}-app/frontend/`). Fim do dangling "skill futura" do `metadata-schema`.
- **Camada 1.6 (transversal) no ripple do `evolving-feature`.** Generaliza a Camada 1.5 (Design) para as 9 transversais restantes (security/harness/system-planes/data-vision/devops/architecture-vision/solution-design/component-orchestration/completeness-audit/deepen), com `reruns[]` + `required_changes[]` (Brain→código) + ponte na Camada 6.
- **Contrato de realidade de código (`_core/ACTIVE_TRACK_RESOLUTION.md#4.9`).** Toda capacidade transversal em `context: evolving` monta contexto das duas pontas: upstream do Brain (grafo-first) + retrato **persistido** Brain↔código (`implementation_record.files_touched[]`/`wiring_materialized[]` + `gap-radar brain_code_alignment`) — **nunca leitura crua de `{slug}-app/`**; indexar código como nó do grafo permanece anti-padrão.
- **Contrato de `core/` em branch (`#4.8`).** `core/` é global e não track-scoped; um re-run em branch é reconciliável: rodada datada append-only (`track_origin`) ou refresh in-place carimbado (`refreshed_by_branch` + `refresh_pending_merge: true`), confirmado no merge / revertido no abandono. Novos campos opcionais no header canônico de `core/{tema}/` (`refreshed_by_branch`, `refresh_pending_merge`, `track_origin`) + guard `core_refresh_pending_merge_desync` (Categoria P do coherence-check, `high`).
- **`branch-manifest.md#impact.core_artifacts_affected[]`** — substratos `core/` que a branch impacta (reruns | consumes | invalidates_assumption).
- **Contrato de contexto de re-run em evolving no `product-vision-writer`** (opcional; recebe a visão existente + demanda da branch + retrato de código do invocador, permanecendo autônomo).

### Changed
- **`branch-manifest.md#status`: `implementing` e `propagating` passam a ser ESCRITOS** (antes rótulos reservados-e-isentos da v1.65.0 — fecha `enum_value_no_writer` da Categoria Y). `impl-orchestrator` escreve `implementing` na primeira task da branch; `evolving-feature` escreve `propagating` ao propagar o ripple. Fluxo pleno: `briefing → routing → modeling → sdd → implementing → propagating → merged|abandoned`.
- Contagens: **91 agentes, 117 skills, 91 schemas, 78 templates, 81 migrações**. Nenhuma lente nova; DAG não re-derivado. Affects materialized projects: SIM (aditivo/não-bloqueante — campos aparecem só em re-run transversal de branch).

### Design (julgamento técnico do pedido)
- **Refinado:** "ler toda a codebase" → read-path persistido (grafo/tasks), não leitura crua — preserva a altitude cega-a-stack e o custo de tokens. "Considerar branches anteriores" → branches mergeadas já consolidam no trunk (§8.1); colisão com irmãs em voo resolve via `node_index` (§4.2).
- **Descartado:** indexar arquivos de código como nós do grafo — o grafo é deliberadamente Brain-only (`edge-schema.md`); a ponte canônica ao código é `task.implementation_record` + fidelity gaps + gap-radar.

## [1.65.1] - 2026-07-20

**Coerência de fonte (patch).** Fecha os findings do `/plugin-coherence-check --full` rodado sobre a própria fonte do plugin. Tudo plugin-interno: sincronização de documentação/registro + conserto do gerador de projeção multi-provider. Aditiva/não-bloqueante; nenhum agente/skill/schema/template novo; **não afeta projetos materializados**.

### Added
- **Registro dos 6 findings emitidos-mas-não-definidos (Categoria X do audit).** `cohesive_set_drift`, `fragmentation_drift`, `lens_portal_not_consulted`, `reasoning_posture_gap` entram no enum de `schemas/quality/wave-review-schema.md`; `cohesive_set_drift` + `cross_application_anchor_mismatch` no `spec-review-schema.md`; `application_scope_drift` + `branch_application_scope_drift` no exemplo de categoria do `impl-review-report-schema.md`.
- **Emissor dos 11 findings definidos-mas-nunca-emitidos.** O `/plugin-coherence-check` ganha a Categoria **Q.7** (conformidade estrutural de Strategic Mapping materializado — `strategic_mapping_frontmatter_drift`, `strategic_mapping_canonical_topic_missing`, `strategic_mapping_definitions_count_mismatch`, `strategic_definition_title_mismatch`, `strategic_definition_slug_mismatch`) e a Categoria **P.4** (estrutura de rodadas Council/Tribunal materializadas — `council_index_missing`, `council_archetype_missing`, `council_panorama_missing`, `tribunal_target_missing`, `tribunal_roster_missing`, `tribunal_verdict_missing`). Fecha `finding_defined_not_emitted` na disciplina do Guard 360.
- **`Briefing — architecture-vision` na tabela de cores** (`orange`) — estava ausente de ambas as tabelas (`secao-05` canônica e o espelho `AGENTS.md`).

### Changed
- **Gerador de projeção preserva o symlink `_core/CLAUDE.md` (Categoria V).** `scripts/project-dimmy.mjs#copyTree` passa a recriar symlinks (`readlinkSync` + `symlinkSync`) em vez de dereferenciá-los com `copyFileSync` — os 3 `_dimmy-dev/_core/CLAUDE.md` dos bundles (`.opencode`, `.codex`, `.antigravity`) deixam de ser cópias regulares sem marker e voltam a ser symlink para o `AGENTS.md` irmão (Princípio do Output Único). Escopo do guard documentado em `_core/SUBSTRATE_FILENAME_PROTOCOL.md` §3.
- **Tabela de cores canônica (`secao-05`) elevada ao superset com cores ground-truth.** +24 mapeamentos que só existiam no espelho `AGENTS.md`; `project-structure-curator` corrigido de `purple` para `blue` (conflito real, resolvido pelo `color:` do agente). Ambas as tabelas agora idênticas (64 linhas).
- **Tabela de referência cruzada `_core/` (`AGENTS.md`) completada (+12 entradas):** `CORE_FOLDER_PROTOCOL`, `SUBSTRATE_FILENAME_PROTOCOL`, `TIMESTAMP_PROTOCOL`, `BRANCH_FOLDER_NAMING`, `DAG_DERIVATION_CONTRACT`, `ABSTRACTION_FORESIGHT_PROTOCOL`, `ABSTRACTION/`, `DESIGN_PORTAL/`, `CODE_QUALITY_PRINCIPLES_CATALOG`, `PRODUCT_TAXONOMY_GLOSSARY`, `STRATEGIC_MAPPING_PROTOCOL`, `NAMESPACING_EXCEPTION_PROTOCOL`. Lista canônica da Categoria H do coherence-check sincronizada.
- **Backfill de `triggers[]` em 3 migrações** (`v1.62.0→63`, `63→64`, `64→65`) que tinham `triggers: []` vazio enquanto o índice do README já listava triggers ricos. Categoria K ganha tolerância explícita ao formato legado de prosa (`**Affects materialized projects:**`) das migrações pré-schema-YAML.
- **Briefing-mestre:** carve-out `non_binding_upstream` no Adendo do P16 (`parts/01`); 2 hard-rules do P12 (eixos de gate read-only no DAG; append-log em eixo decidido); remoção do número fixo "11 categorias" + linha do TIMESTAMP_PROTOCOL (`parts/05`).
- **Anti-ordinal na família transversal:** `/devops` ("Quarto vertice") e `/data-vision` ("Quinto vertice") passam à forma de pertencimento; roster de irmãs de `/devops` ganha `/data-vision` (fecha `transversal_family_chain_drift`).
- Contagens: **91 agentes, 117 skills, 91 schemas, 78 templates, 80 migrações**. Nenhuma lente nova; DAG não re-derivado. Affects materialized projects: NÃO.

### Deferred
- **Sweep dos ~15 findings SCH-only residuais** (validation-findings enumerados apenas em schemas de artefato/spec/task, provavelmente emitidos-por-referência pelos reviewers/impl "conforme schema" — ex.: `*_target_missing`, `frontend_*`, `completeness_*`, `harness_dimension_subitem_drift`, `code_quality_principle_drift`, `plane_dimension_matrix_drift`). Requerem confirmação caso-a-caso do emissor por schema; deferidos para não introduzir falso-positivo em massa.

## [1.65.0] - 2026-07-19

**Guard 360.** O padrão que as últimas 15 releases consertavam À MÃO — algo declarado numa ponta e não cabeado na outra ("promessa sem enforcement", "status que ninguém escrevia", "finding fantasma", "declarado e nunca populado") — ganha o **detector sistemático**. E o backlog confirmado é varrido para o guard shipar verde. Determinístico onde é engine; identificadores canônicos em inglês. Aditiva/opt-in; nenhum agente/skill/schema/template novo.

### Added
- **Detector da classe "declarado-mas-não-cabeado" no `/plugin-coherence-check` (Categorias X/Y/Z).** `--orphan-findings` (Categoria X): cruza todo identificador de finding pelos 3 papéis (emitido↔definido↔prometido) — `finding_promised_not_defined` (high, arquétipo v1.50.0), `finding_defined_not_emitted` (medium), `finding_emitted_not_defined` (medium), `finding_severity_inconsistent` (high). `--orphan-enums` (Categoria Y): cruza valores de enum de status por writer/reader — `enum_reader_value_undefined` (high, ex.: gate ADR cobrando `approved` fora do enum), `enum_value_no_writer` (medium, ex.: `abandoned`). Categoria Z: `archived_abandoned_desync` (high — o guard que `evolving-router`/`track` prometiam "detectável por coherence-check"). Incluídas em `--structural`/`--full`. Tornam a descoberta manual recorrente um guard determinístico (mesma disciplina do `--version-marker-audit` e do `dag_not_derived`).
- **`index.yaml#lens_portal_consultation_index` — projeção determinística (engine).** `hooks/brain_rebuild.py` projeta, por lente, `{taxonomy, axis_cross, outcome, complete}` das edges `consults_canonical` de `consultation_kind` lens_portal_taxonomy/axis_cross. Torna as checagens 5.11.1/2/3 do `wave-reviewer` contagem de engine (não cross-ref do LLM), como `dependency_cycles`. Chave de contrato guardada por `_run_index_self_check`; fixture + `--self-test` (assert h) provam idempotência byte-idêntica.

### Fixed (sweep — o backlog que o detector acusaria)
- **Fecho de gate: ADR cobrado por token fora do enum.** `/dag`, `/model`, `/phase2`, `/readiness` cobravam `status: approved` — valor que o enum ADR (`accepted | superseded | deprecated`) não tem e nenhum agente escreve; o fecho de gate só passava por leitura semântica do LLM. Os 7 readers passam a cobrar `status: accepted` (o valor canônico).
- **`unauthorized_canonization` — finding morto virou detector determinístico.** Declarado `critical` em 9 arquivos (7 schemas core + tribunal-protocol + canonize), emitido por ninguém; agora emitido pelo `gap-radar` §9 lendo `core_index[]` (um `state: canonized` com `pointed_from_anchors_count: 0` = promoção manual sem a âncora que o `/canonize` sempre cria).
- **`system_planes_canonical_not_consulted` — severidade role-based (classe da v1.50.0, não-migrada).** 5 lentes secundárias (12/13/17/23/28) + `/canonize` cobravam `critical` flat, contradizendo §5.12; migradas para `high` (primária Lente 22 permanece `critical`). Idem `security_canonical_not_consulted` @ lens-20 (secundária).
- **`brand_canonical_not_consulted` — finding fantasma reclassificado.** Prometido em `/canonize` + `brand-artifact-schema` (Lentes 24/6/29/5), nunca existiu no `wave-reviewer` nem no schema. Brand é upstream do grupo de Design (consumido via art-direction/wireframes + verificado no spec-time por `design_canonical_divergence`), não input direto de lente: reclassificado como `product_vision`/`design_system` (sem finding de consumo direto). Schema honesto.
- **`gate_consolidation_unsynced` — guard delegado implementado.** Declarado só na prosa do `evolving-router` (delegado ao `wave-reviewer`), agora implementado no `wave-reviewer §5.15` + registrado no `wave-review-schema`.
- **`wave-review-schema` desatualizado.** `solution_design_canonical_not_consulted` (v1.60.0) + `component_orchestration_canonical_not_consulted` (v1.62.0) — emitidos por lentes mas ausentes da enumeração do schema de registro — adicionados; version-marker corrigido.
- **`canonization_premature`** — declarado em `/canonize` sem emissor; agora emitido no Passo 1.5 (pré-check de maturidade do `enrichment_status`, warning não-bloqueante).

### Docs
`schemas/_graph/{graph-snapshot,sqlite}-schema.md` (lens_portal_consultation_index), `agents/quality/wave-reviewer.md` (5.11 lê o índice determinístico + §5.15), `agents/transversal/brain-map.md`.

### Deferred (verificados, fora do tema/em staging — não shipados)
- **`component_orchestration_fidelity_gap`** — assimetria de paridade REAL confirmada (nada no impl consome component-orchestration, ao contrário de architecture-vision). Mas é fidelidade NOVA (não um wiring declarado), v1.62.0-novo, plausivelmente em staging (architecture-vision cresceu o lado impl de v1.43 -> v1.50). Merece design deliberado; deferida.
- **Persist do `gap-radar`** — persistir o relatório exigiria dar Write ao `/radar` (contrato read-only deliberado, como `git status`). Deferido para decisão consciente, não side-effect.

### Counts
- 91 agentes, 117 skills, 91 schemas, 78 templates, 79 migrações. Nenhum agente/skill/schema/template novo; DAG não re-derivado.

## [1.64.0] - 2026-07-19

**Coerência 360.** Sequência do Graph 360: onde a v1.63.0 fechou o padrão "schema declarado à frente do produtor", esta release fecha o padrão-irmão — **contrato declarado à frente do consumidor / da fiação**. Três eixos independentes, o mesmo defeito: o destino existe, a doutrina promete, mas o fio nunca foi cravado. Determinístico-first onde é engine; completar fiação declarada onde é prosa. Mais um rider de conteúdo Nível 3 (sem emoji, sobreponível pela marca).

### Fixed
- **Eixo 1 (Grafo): visibilidade das pastas `core/` pré-canonizadas — consumidor à frente do produtor.** O `project-structure-curator` já prometia uma visão pré-canonical (idade + nudge de canonização >14/>30 dias, `silence`/`extend`) lendo só `index.yaml`, mas o engine (`discover_canonized_core`) descartava todo artefato `pointed_from_briefing: false` — a feature não tinha fonte de dados. O caminho **canonizado** (fixo e dinâmico) já era determinístico (`/canonize` marca o header, `/brain-map rebuild` materializa o nó `core:` + edges `empirical_anchor` + render vivo agrupado por tópico); o furo era só o estado anterior à canonização. `hooks/brain_rebuild.py` agora projeta `index.yaml#core_index[]` (ver Added), e o `project-structure-curator` passa a ter dado real para o pré-canonical.
- **Eixo 3 (Conteúdo): contrato de consumo de `core/product-defense/` cabeado na modelagem + evolução.** A tabela de `/canonize` e o schema DECLARAVAM as Lentes 24 (primária), 29, 5 e 16 (claims-compliance) como consumidoras da defesa do produto, e o `wave-reviewer §5.12` cobra o consumo de TODO outro substrato transversal — mas nenhuma dessas lentes lia `core/product-defense/` e o mapa de enforcement o OMITIA (raiz não cobrada enquanto os derivados wireframes/art-direction eram). As Lentes 24/29/05/16 agora leem a defesa (passo condicional/opt-in, no-op quando ausente); o `wave-reviewer` cobra com `product_defense_canonical_not_consulted` (primária `critical`, secundária `high`); a evolução ganha `rerun_product_defense` (`evolving-feature`) + consciência de bug de copy/claim (`evolving-bugfix`). As cadeias de design e de implementação (`content-writing-protocol`) já honravam a defesa; agora a modelagem e a evolução fecham o 360.

### Added
- **`index.yaml#core_index[]` — roster determinístico de todo `core/`.** Nova projeção (`build_core_index`, chave de contrato guardada por `_run_index_self_check`): uma entrada por artefato `core/**/*.md` (canonizado + **pré-canonical**) com `path`, `canonical_topic`, `core_artifact_id`, `state`, `created_at`, `pointed_from_anchors_count`, `archetype`, `silence_canonization_alert`, `canonization_alert_extended_until`. Enumeração pura dos headers (o glob já os varria; o `discover_canonized_core` os descartava). A idade em dias e o nudge de canonização são overlay de LEITURA do curator, NÃO materializados (só `created_at` stampado entra) — mesma doutrina do drift version-based; o `--self-test` prova idempotência byte-idêntica. O drift não se duplica: fica no `core_drift_index`, o consumidor faz o join por `path`. Fixture estendida (`core/pricing-experiments/` pré-canonical) + assert `(g)`.
- **DEFER first-class na implementação.** Adiar conscientemente um hook-up/edge-case/integração/wiring **não-crítico** durante o wiring vira um move nomeado e rastreado (era invisível): novo campo aditivo `task.implementation_record.deferred_work[]` (irmão de `wiring_materialized[]`; `impl-devops` ganha `wiring_deferred[]`), **sem novo `status`** (a task fica `done`/`approved` carregando o registro); o `impl-executor §1.9` nomeia o DEFER (distinto de `blocked`); o `impl-orchestrator` propaga cada item ao `roadmap.md#Decisões Pendentes` no fecho da task (espelha o `continue_and_defer` do `evolving-router`); e o `impl-reviewer §3.19` cobra o adiamento silencioso com `deferred_without_registration` (severidade `high`, `schemas/quality/impl-review-report-schema.md`). O `/status` já lê o roadmap.

### Changed
- **Convenção de Idioma Nível 3: sem emoji em conteúdo product-facing por padrão (sobreponível pela marca).** Rider irmão do travessão (`AGENTS.md`/`CLAUDE.md` + `_core/PLUGIN_BRIEFING/parts/01-fundacao.md` + `ARCHITECTURAL_PLAYBOOK` §8 + `content-writing-protocol`): conteúdo Nível 3 gerado (copy, microcopy, mensagens de sistema, e-mails transacionais, notificações, prompts expostos, i18n, CMS) não usa emoji por padrão — tell de IA e informal para a maioria dos contextos transacionais/institucionais. Diferente do travessão (proibição absoluta), é **default-off com override de marca:** quando `core/product-defense/` (voz/léxico) ou o brand sancionam emoji explicitamente, é permitido no escopo sancionado. Enforcement no `impl-reviewer §3.13` (`content_fidelity_gap / emoji_in_product_content`, não dispara sob sanção).

### Docs
- Contratos e consumidores alinhados: `schemas/_graph/graph-snapshot-schema.md` + `sqlite-schema.md` (`core_index[]`), `agents/transversal/brain-map.md` + `project-structure-curator.md` (fonte pré-canonical), `schemas/quality/wave-review-schema.md` + `impl-review-report-schema.md` (findings novos), `schemas/sdd/task-schema.md` (regra 20 do DEFER), `templates/brain/roadmap.md` + `skills/status/SKILL.md` (ponte impl->roadmap).

### Counts
- 91 agentes, 117 skills, 91 schemas, 78 templates, 78 migrações. Nenhum agente/skill/schema/template novo; DAG não re-derivado.

## [1.63.0] - 2026-07-19

**Graph 360.** Release dedicada ao conserto de engine dos três grafos do plugin (Brain graph materializado, DAG derivado, task dependency graph), determinístico-first: o que é função pura dos artefatos commitados passa a ser materializado pelo engine, não deferido a prosa de agente. Primeiro harness de fixture do plugin.

### Fixed
- **A1 (HIGH): detecção de drift core↔briefing revivida, determinística e version-based.** O subsistema `empirical_anchor`/core-drift estava declarado ponta a ponta (EdgeTypes `empirical_anchor`/`empirical_anchor_reverse`, tabelas `edge_empirical_meta`/`node_core_meta`/`node_pointed_from_anchors`, view `v_core_drift`, Princípio 16) porém nunca populado: zero `INSERT`, nenhum builder gerava `empirical_anchor`, e `emit_index_yaml` não emitia `core_drift_index`. `hooks/brain_rebuild.py` agora materializa nós `core:{core_artifact_id}` no `node_index`; gera os edges `empirical_anchor`/`empirical_anchor_reverse` a partir de `pointed_from_anchors[]` dos headers `core/`; popula as três tabelas de drift; computa o drift version-based (`briefing.version` contra `briefing_version_at_last_update`; severidade info/medium/high/critical por `_core/CORE_FOLDER_PROTOCOL.md`, override via `metadata.yaml#core_drift_thresholds`; o eixo de tempo fica como overlay de leitura do consumidor, preservando a idempotência do rebuild); e projeta `index.yaml#core_drift_index[]`. Os consumidores (`/radar`, `spec-reviewer`, `wave-reviewer`, `gap-radar`, `project-structure-curator`) que liam um índice sempre vazio passam a receber dados reais. Os inputs já eram mantidos deterministicamente pelo `brain_reverse_link_hook.py`.
- **A2 (MED): contrato de projeção do `index.yaml` reconciliado + guard.** Novo `_run_index_self_check` valida que o `index.yaml` carrega todas as chaves do contrato, fechando a lacuna que deixou A1/A2 passarem despercebidos (o `--self-check` só validava `edges.yaml`). O `index.yaml#{stale,broken,resolved}_transitions[]` (6 consumidores: spec-reviewer, wave-reviewer, impl-reviewer, impl-executor, gap-radar, brain-trend) passa a ser emitido, projetado da tabela `transitions` (antes computado só para o report JSON). `totals` documentado como campo do header de `edges.yaml`. Contratos `schemas/_graph/sqlite-schema.md` e `graph-snapshot-schema.md` alinhados à emissão real.
- **A5 (MED): DAG, cross-check do agrupamento de ondas.** `hooks/derive_dag.py` hardcodava `WAVE_ORDER`/`WAVE_HDR` enquanto o contrato afirmava derivação do `wave:` frontmatter, abrindo espaço para drift silencioso. O `check`/`rebuild` agora lê o `wave:` dos 32 axis-cross e falha (`wave_frontmatter_drift`, exit 2) na divergência; `_core/DAG_DERIVATION_CONTRACT.md` corrigido para descrever o mecanismo real (frame autoritativo, frontmatter cross-checado). Novo modo `selftest`.
- **A8 (MED): detecção determinística de ciclo em `depends_on`.** Novo `detect_dependency_cycles` (DFS stdlib) sobre o subgrafo `depends_on`, emitido em `index.yaml#dependency_cycles[]` e bloqueando o gate. Antes, só prosa em `impl-orchestrator.md` mandava o LLM pausar ao notar um ciclo.

### Added
- **Primeiro harness de fixture do plugin** (`hooks/fixtures/`, stdlib-only, sem pytest). `python3 hooks/brain_rebuild.py --self-test` e `python3 hooks/derive_dag.py selftest` rodam contra fixtures copiadas para tempdir e asseveram A1/A2/A8 + idempotência byte-idêntica de `core_drift_index`/`dependency_cycles`. O plugin não tinha `tests/`; fixes de engine passam a ser validados por golden.
- Tabela `transitions` do `.db` agora populada (antes declarada e vazia).

### Changed
- **Convenção de Idioma Nível 3: sem travessão em conteúdo product-facing.** Nova regra canônica (convenção de Idioma em `AGENTS.md`/`CLAUDE.md` + `_core/PLUGIN_BRIEFING/parts/01-fundacao.md` + `ARCHITECTURAL_PLAYBOOK` §8): nenhum conteúdo Nível 3 gerado (copy, microcopy, mensagens de sistema, e-mails transacionais, notificações, prompts expostos ao usuário, i18n, CMS) usa o travessão (em-dash, U+2014), marcador estilístico de texto de IA. Herdada por toda a saída Nível 3 independentemente da cadeia autora, incluindo a copy on-page de frontend. Enforcement universal no `impl-reviewer` (`content_fidelity_gap / em_dash_in_product_content`) + `content-writing-protocol`.
- `brain_rebuild.rebuild` chama `os.makedirs(graph_dir, exist_ok=True)` antes de abrir o `.db`, corrigindo bug latente (rebuild de um Brain novo sem `_graph/` falhava).

### Removed
- Tabela `briefing_graph_drift` do `.db` (declarada, nunca populada nem consultada, sem produtor nem consumidor). Schema honesto.

### Docs
- `agents/transversal/brain-map.md`, `schemas/_graph/sqlite-schema.md`, `schemas/_graph/graph-snapshot-schema.md`, `_core/DAG_DERIVATION_CONTRACT.md` alinhados à realidade do engine pós-Graph 360.

### Counts
- 91 agentes, 117 skills, 91 schemas, 78 templates, 77 migrações.

## [1.62.0] - 2026-07-19

Release **Council 360 (topic dedicado) + Component Orchestration + README (ordem + fases)** — três workstreams. W1: o Council vira um **topic dedicado datado** (`core/council/`) e o `/council-idea` (Good-Idea Council fixo) é descontinuado. W2: nova capacidade **Component Orchestration** — mapeia a saga de negócio cross-componente de um processo ponta-a-ponta. W3: README ganha o bloco de fases + situa `/council`/`/completeness-audit`/`/solution-design`/`/component-orchestration` na ordem recomendada.

### Added
- **W2 — Component Orchestration (capacidade nova).** `/component-orchestration` (casca) + agente `component-orchestration-writer` (`color: orange`) + skill de método `component-orchestration-method` (5 stages: O1 decomposição de componentes 1:1 aos bounded contexts → O2 grafo de orquestração + human-gate → O3 contratos de dados por edge → O4 camada de controle [guards condicionais/retry/erro/HITL] → O5 modelo de estado do processo [saga + compensações]) + schema `component-orchestration-artifact-schema` + 3 templates (readme/map/stack-signals). Mapeia a saga de negócio **cross-componente** de UM processo ponta-a-ponta (product-wide, per-processo — ex.: compra online com a entrega gated pelo pagamento aprovado), cego a stack (padrões no corpo; brokers/engines em `_stack-signals.md`), `non_binding_upstream`. Materializa `core/component-orchestration/{process}/component-orchestration-{run-id}/` (rodadas datadas imutáveis; remap `component-orchestration -> component_orchestration` no hook). Consumido pela **Lente 13 (primária, whole-substrate)** + Lentes 11/4/1/22 (secundárias) após `/canonize` (§4.10 nas 5 lentes + finding `component_orchestration_canonical_not_consulted` no `wave-reviewer §5.12`). Finding soft `component_orchestration_not_materialized` no `/readiness` + proposta no `/foresight`. Reusa `solution-design-method` (decupagem S2) + `deepen-opacity-classes` (P0/P1/P2 + deferral ao DAG) como bibliotecas. Distinto do `/solution-design` (per-feature — algoritmo DENTRO de um componente) e do `/architecture-vision` (macro estático).

### Changed
- **W1 — Council 360.** `core/council/` deixa de ser folder livre e vira **topic dedicado datado**: rodada `{assunto-slug}-{run-id}/` com índice `_council.md` (não mais `AGENTS.md` — evita o guard `substrate_filename_violation`), `heuristics/` estável (a metodologia) e uma pasta `delivery-{run-id}/` por entrega (**append-only** — a mesma metodologia pode gerar várias entregas datadas; substitui a antiga regra bidirecional entrega↔heuristics, incoerente com N entregas). Folder `council/` == `canonical_topic` (**sem remap**, como `security`). Schema `council-artifact-schema` reescrito de overlay para topic dedicado especializado (novos `file_kind`/`council_run_id`/`delivery_run_id`/`request_target`; findings renomeados; removida a regra `substrate_filename_violation`); os 3 templates repurposados; doutrina flipada (`CORE_FOLDER_PROTOCOL`, `EMPIRICAL_PROTOCOL`, `core-artifact-schema`, `canonize`, `secao-03`/`secao-06`). Council é âncora empírica **genérica** — sem consumo mandatório pelas lentes (sem finding no `wave-reviewer §5.12`). Councils freeform já materializados permanecem válidos (**não** retro-migrados).
- **W3 — README + GUIDE.** README ganha o bloco **"Estágios da pipeline (visão macro)"** (5 fases + 2 gates + 9 ondas + 32 lentes, só os termos). "Ordem recomendada" adiciona `/council` (deliberação, opt-in) e situa `/completeness-audit`/`/solution-design`/`/component-orchestration`, esclarecendo que solution-design (per-feature) e component-orchestration (per-processo) rodam **contra o briefing** após `/architecture-vision`. GUIDE §1.7 ganha as subseções 1.7.2.2 (Component Orchestration) + 1.7.2.3 (Council) + menção na intro.

### Removed
- **`/council-idea`** (Good-Idea Council — arquétipo fixo dos 5 conselheiros Contrarian/First-Principles/Expansionist/Outsider/Executor). Redundante depois que os tribunais entraram; o `/council` dinâmico já cobre "isso é uma boa ideia?" projetando um roster adversarial sob medida ao domínio da ideia.

### Docs
`_core/PLUGIN_BRIEFING/parts/05` (release + pointer superseded na nota v1.32.0), `secao-03`/`secao-06`/`secao-10` (Playbook), AGENTS, README, GUIDE, `CORE_FOLDER_PROTOCOL`, `EMPIRICAL_PROTOCOL`, `canonize`.

### Counts
91 agentes (+1), 117 skills (+2 component-orchestration público+método, −1 council-idea), 91 schemas (+1), 78 templates (+3), **76 migrações (+1)**. DAG **não** re-derivado (nenhuma lente/eixo novo). Migração `v1.61.0-to-v1.62.0.md` (`additive_opt_in`, `affects_materialized_projects: false`).

## [1.61.0] - 2026-07-19

Release **Implementação 360 (read-path + registros) + UTF-8 Canonical** — três workstreams cirúrgicos. W1: a implementação ganha rede de segurança de leitura dos ADRs do Architecture Gate + lê a prova empírica genérica bruta, e passa a **persistir** o que faz e percebe (diff, wiring de produção, drift código<->Brain) num registro por task. W2: a convenção de escrita do plugin vira **UTF-8/acentos** (era ASCII sem acentos por engano histórico), preservando a higiene de identificadores do grafo. W3: README reformatado. **Zero agente/skill/schema/template novo.**

### Added
- **W1 — Implementação 360.** (a) **Read-path:** rede de segurança de leitura direta dos ADRs de `gates/architecture/` (`impl-executor §1.8-bis`, `impl-backend`, `impl-reviewer §3.18 architecture_gate_fidelity_gap` — simétrica à de stack, que não tinha par para arquitetura) + leitura do artefato **bruto** de prova empírica genérica (`impl-executor §1.5`/`impl-backend` lêem `transversal_bindings.empirical[].anchor_to[]`, não só o constraint parafraseado no critério de aceite). (b) **Registros:** novo `task.implementation_record` (aditivo/opcional) — `files_touched[]` (DIFF, escrito pelo executor), `wiring_materialized[]` (WIRING de produção durável, escrito pelo devops), `run_context` (override auditável) — e `impl-review-report.drift_detected[]` (o drift código<->Brain da Rota 4, que antes evaporava). As 3 referências órfãs de "log auditável" nos agentes de impl foram redirecionadas para `implementation_record.run_context`. O `gap-radar` (`brain_code_alignment`) lê os registros persistidos em vez de re-derivar por Glob.
- **W2 — UTF-8 Canonical.** A convenção Nível-1 (arquivos do plugin) passa de "português sem acentos (ASCII)" para **UTF-8 com ortografia completa** — flip nas 3 declarações canônicas (AGENTS/PLUGIN_BRIEFING/Playbook, escritas COM acentos) + cláusula de reforço anti-mimetismo + reframe das restatements. **Doctrine-only** (nenhuma ferramenta impunha ASCII; Markdown/YAML/JSON já eram UTF-8). **Carve-out preservado:** slugs, âncoras, nomes de arquivo e **literais de eixo do DAG** permanecem ASCII (higiene de identificadores — alimentam os hashes de edge do grafo; `brain_rebuild.py` intocado). Prosa legada não reescrita em massa; a partir daqui todo texto novo é UTF-8/acentos.
- **W3 — README.** "Ordem recomendada" reformatada de parágrafo-monólito para fluxo escalonado + notas terse; pipeline de implementação enxuta (5->3 parágrafos), sem version-storytelling; removidos os dois marcadores `★novo` stale.

### Docs
`_core/PLUGIN_BRIEFING/parts/01` (convenção de idioma flipada) + `parts/05` (release), `secao-08` (convenção flipada), README, GUIDE, AGENTS.

### Counts
90 agentes, 116 skills, 90 schemas, 75 templates, **75 migrações (+1)**. Nenhum artefato novo (só 2 blocos de schema aditivos + 1 finding); nenhuma lente nova; DAG **não** re-derivado.

### Migration
`migrations/v1.60.0-to-v1.61.0.md` — `additive_optional_fields`, `affects_materialized_projects: false`. `implementation_record`/`drift_detected[]` são campos opcionais (null até popular; leituras no-op sem eles); `architecture_gate_fidelity_gap` só dispara com ADR de arquitetura vinculante violado; o flip UTF-8 é plugin-side (o Brain de projeto já era Nível-2 acentuado). Nenhum artefato de projeto muda de forma.

## [1.60.0] - 2026-07-18

Release **Solution Design + Lens Read-Path 360** — dois workstreams. W1: nova capability **Solution Design** (decupagem tecnica construtiva de UMA feature/algoritmo — viabilidade -> arquitetura da solucao -> algoritmo -> spec tecnica), uma altitude abaixo de architecture-vision, per-feature, `non_binding_upstream`. W2: auditoria + remediacao do **read-path das lentes** — as lentes de forma de codigo (Structural/Variability/Coupling/Evolution) estavam modeladas mas lidas por nada a jusante; agora alcancam a implementacao + tem fidelidade, e o gap-radar detecta lente-consumida-por-nada. **+1 agente, +2 skills, +1 schema, +3 templates.**

### Added
- **W1 — Solution Design (capability nova).** Agente `solution-design-writer` (`agents/briefing/`, um agente, 4 stages S1 viabilidade [veredito go/no-go = human-gate] / S2 arquitetura da solucao [decupagem em stages com `io_contract` + invariante] / S3 algoritmo [tecnica + alternativas + pseudocodigo] / S4 spec tecnica [acceptance criteria + metricas + budgets]) + skill casca `/solution-design` + skill metodo `solution-design-method` + schema `solution-design-artifact-schema` + 3 templates (readme/report/stack-signals). Materializa `core/solution-design/{capability}/solution-design-{run-id}/` (per-feature, rodadas datadas imutaveis). Cego a stack (tecnicas no corpo; produtos em `_stack-signals.md` — finding `solution_design_stack_leakage`). Consumido apos `/canonize` pelas Lentes 4/10/13 (primarias, `critical`) + 1/21/8/2 (secundarias, `high`) via passo §4.9 nos 7 agentes de lente, com finding `solution_design_canonical_not_consulted` **per-feature** no `wave-reviewer §5.12` (so dispara quando a feature toca o territorio da lente). Wiring completo: `CANONICAL_TOPIC_REMAP` (hook), `CORE_FOLDER_PROTOCOL`, `core-artifact-schema`, `EMPIRICAL_PROTOCOL` (topic dedicado), `/readiness` (finding soft `solution_design_not_materialized`, per-feature), `/canonize` (subsecao per-feature), `/foresight` + `briefing-foresight` (proposta), `sdd-slice:243` (exclusao do lift generico — chega a spec so pelas lentes). **P3 preservado:** `non_binding_upstream`, deferral ao DAG, alimenta a modelagem sem substitui-la.
- **W2 — Lens Read-Path 360 (auditoria + remediacao + deteccao).** A auditoria achou 4 lentes de forma de codigo orfas (L9 Variability, L10 Structural, L14 Coupling, L18 Evolution — modeladas mas sem read-path para SDD/impl/review) + assimetria de fidelidade (L3 Data, L11 Events sem check de primeira classe) + zero deteccao. Remediacao cirurgica (**zero anchor-family nova**): (1) **detecao** `lens_never_consumed` no `gap-radar` (advisory, com tabela de expected-consumer-class que exclui L15/L24/L27 upstream-by-design); (2) **read-path code-shape** — `impl-backend §5` + `impl-executor` nomeiam L10/L9/L14/L18 (enrichment, espelhando a leitura ja-existente da L22); (3) **fidelidade** — `impl-reviewer §3.16 code_shape_fidelity_gap` (particao/variacao/acoplamento/evolucao) + `§3.17 data_fidelity_gap` (L3 schema/migracao com hard-block para migracao destrutiva sem expand-contract + L11 evento de dominio). Seam W1<->W2: o Solution Design da input qualificado as lentes code-shape (a causa); W2 verifica a forma no impl (o sintoma).

### Docs
README (secao pipeline — Solution Design + lens read-path 360, atemporal), GUIDE (§1.7.2.1 `/solution-design`), AGENTS (Natureza + estrutura briefing 21->22 + skills + tabela de cores), PLUGIN_BRIEFING parte 05, `_core/EMPIRICAL_PROTOCOL.md` + `CORE_FOLDER_PROTOCOL.md` (topic dedicado).

### Counts
**90 agentes (+1)**, **116 skills (+2)**, **90 schemas (+1)**, **75 templates (+3)**, **74 migracoes (+1)**. Nenhuma lente nova (Solution Design e transversal, nao a 33a lente); ondas/gates inalterados; DAG **nao** re-derivado.

### Migration
`migrations/v1.59.0-to-v1.60.0.md` — `additive_opt_in`, `affects_materialized_projects: false`. `solution_design` e opt-in/graph-gated (nasce quando o operador roda `/solution-design`); os findings de W2 sao advisory/ack-only e inertes ate as lentes/tasks relevantes existirem. Nenhum artefato de projeto muda de forma; DAG nao re-derivado.

## [1.59.0] - 2026-07-18

Release **Deploy Gates + Model Selection** — tres temas cirurgicos, aditivos/opt-in. Tema A: um contrato unificado de **gates de deploy** por projeto — o plugin DESENHA os gates conforme a especificidade de cada projeto, por dimensao (deterministica + estocastica), *pontes nao portoes*, materializados como required-check que bloqueia a promocao a producao. Tema B: **benchmark de modelo** na EDD com playbook de decisao consultavel cross-task. Tema C: correcao determinista **"8 ondas" -> "9 ondas"**. **2 schemas novos**, nenhum agente/skill/template novo.

### Added
- **Tema A — Deployment Gate Policy (pontes nao portoes).** Novo `deployment-gate-policy-schema` — o contrato unico de gates de deploy do projeto: `gates[]` applicability-gated por `dimension` (deterministica: tests/coverage/static_quality/contract/sast/build; estocastica: eval_regression/eval_latency/eval_adversarial/guardrail_score; cross: dod/security_p0/canary_burn_rate/rollback), cada gate `hard|advisory` com `threshold_ref` apontando a lente dona (nunca re-decide) + `check_binding`. **Modelado pela Lente 25** (novo eixo `deployment_gate_composition` no `axis-cross.md` -> DAG re-derivado; compoe as contribuicoes das Lentes 8/32/12/16/21) e **materializado pelo `impl-devops`** (§7.5) como required-check de CI que bloqueia a **promocao** (o `apply` real segue human-gated — fronteira P1 intocada). O `/readiness launch` ganha o preview (`launch_deploy_gate_unmaterialized`); o `impl-reviewer` ganha o finding `deployment_gate_fidelity_gap`; `quality_thresholds.deploy_gate` (metadata) vira o lar canonico dos thresholds estocasticos (resolve os placeholders soltos do eval CI). Cadeia briefing (`devops-delivery-domains` dominio ci-quality-gates) -> modelagem (Lente 25) -> impl (deploy-gate) fechada.
- **Tema B — Model Selection Playbook (benchmark + decisao consultavel).** Novo `model-selection-playbook-schema` — registro vivo append-only (`{brain}/sdd/model-playbook.md`) das decisoes de benchmark de modelo da EDD: `entries[]` com `task_fingerprint` (function/capability/architectural_pattern/eval_dimensions — lookup por similaridade sem ML), `candidates[]` (do operador, P1), `scores` por dimensao, `ranking` (Bradley-Terry/Elo), `chosen`+`rationale` (human-gated), `eval_report_refs[]`. O `impl-eval-executor` §12.6 materializa o **Model benchmark sweep** (condicional — so quando `candidate_models[]` declarado): mesmo golden sobre cada candidato, ranqueia, grava um eval-report por candidato, anexa a decisao ao playbook. O `agent-evaluation-protocol` §7.3 sai de doutrina-de-2-frases para metodologia real (distincao multi-judge vs model-sweep). Consumidores consultivos por `task_fingerprint`: `sdd-stochastic`, Lente 21 (right-sizing §4.5.2), Stack Gate (ADR de LLM). `task-schema` ganha `eval_task_details.candidate_models[]` (opcional).
- **Tema C — "8 ondas" -> "9 ondas".** Correcao determinista (sao `wave-0..wave-8` = 9 ondas) em 22 arquivos LIVE (README, GUIDE, AGENTS/CLAUDE symlink, marketplace.json, PLUGIN_BRIEFING, SDD/MODELING pipelines, Playbook secoes 02/04, stack-gate, phase-2-orchestrator, sdd-substrate, templates, hero.svg) + reescrita da nota de convencao (que legitimava "oito") para afirmar 9 ondas. Frozen preservados (CHANGELOG historico, secao-10 ledger, snapshot v1.3.0 da secao-06).

### Docs
`MODELING_AND_STACK_PIPELINE.md` (Onda 7 — deploy-gate policy), `SDD_PIPELINE.md` §5 (benchmark/playbook), README (secao pipeline de implementacao, atemporal), GUIDE (`/implement` EDD — sweep+playbook), AGENTS (estrutura `sdd/model-playbook.md`), PLUGIN_BRIEFING parte 05.

### Counts
89 agentes, 114 skills, **89 schemas (+2: deployment-gate-policy, model-selection-playbook)**, 72 templates, **73 migracoes (+1)**. Nenhum agente/skill/template novo.

### Migration
`migrations/v1.58.0-to-v1.59.0.md` — `additive_opt_in`, `affects_materialized_projects: false`. O `deployment_gate_policy` e o `model-playbook` sao opt-in/graph-gated (nascem quando a Lente 25 modela / o operador declara candidatos); `quality_thresholds.deploy_gate` e `candidate_models[]` sao campos opcionais; 8->9 e doutrina do plugin; DAG re-derivado dentro do plugin. Nenhum artefato de projeto muda de forma.

## [1.58.0] - 2026-07-18

Release **Implementacao 360** — pente-fino no ecossistema de execucao (orquestracao, TDD/EDD/DevOps, review de codigo, ciclo de bugs, roadmap). Tres temas. Tema A: o ciclo de execucao ganha ciclo de vida canonico, evidencia de validacao e ordenacao graph-backed. Tema B: o impl-review vira artefato de primeira classe e o ciclo de bugs ganha enforcer e fechamento com dono. Tema C: o EDD ancora no Brain, as instrucoes de app ficam 360 e a higiene fecha (engine fix do contador, roadmap vivo, git). Aditiva/opt-in; **2 schemas novos**, nenhum agente/skill/template novo.

### Added
- **Tema A — Ciclo de execucao.** (1) **Ciclo de vida da task:** enum `+ done` (o terminal que brain-map/orchestrator/sync ja usavam mas o schema nao tinha), `blocked_reason`/`blocked_note` persistidos, escritor unico (`impl-orchestrator`); task-schema regras 17-18. (2) **Evidencia de validacao TDD:** o executor §5 **roda** o `validation_command` via Bash + retry contratado (`ai_agent_contract.max_attempts`/`degradation_policy`) e persiste `validation_evidence` no task file; o reviewer le a evidencia (findings `validation_evidence_missing`/`blocked_without_reason`). (3) **Orquestracao graph-backed:** `sdd-planner` emite edges `depends_on` de `upstream_tasks[]`; `impl-orchestrator` §2 ordena topologicamente + contrato de fases do plano; `impl-executor` le `impl-plan#risks[]` + local-ADRs por conteudo (antes write-only).
- **Tema B — Review & Bugs.** (4) **Impl-review persistido:** novo `impl-review-report-schema` + `reviews/impl/{task-id}.md` (append-log, padrao spec-review); `/review` grava e sugere por veredito; loop `requer_correcao` → `impl-orchestrator` re-despacha; `/readiness launch` (dim Reviews) e `/status` consomem. (5) **Ciclo de bugs:** gate de bug critical do subsistema no orquestrador (enforca a regra 4, antes cega); fechamento `fixed → verified` pelo ciclo de QA (`qa-orchestrator` §5) + reincidencia via `regression_of`; enums unificados (status `+fixing`/`+wont_fix`, root_cause canonico unico `+spec_divergence`) entre schema/agente/template; `regressions[]` definido no qa-report.
- **Tema C — EDD + App + Higiene.** (6) **EDD ancorado:** novo `eval-report-schema` + `reviews/evals/{run-id}.md` (o run nao vive mais so no App sem ancora); golden dataset reconciliado a UM lar canonico (App `evals/datasets/`, P15 — corrigidas 5 referencias que apontavam para `sdd/golden-datasets/`); shadow/canary/drift materializados quando a postura declara. (7) **Instrucoes de app 360:** filtro do `claude-md-generator` §6.1 + `security`/`devops_architecture`/`data_vision`/`architecture_vision` (drift template↔gerador fechado) + §6.2 fidelidade de stack; `impl-orchestrator` dispara `/claude-md` ao criar subpasta; `gap-radar` ganha `app_instructions_missing`. (8) **Higiene:** `+= 1` residual removido (`/implement` + metadata consumer-table); **engine fix** `brain_rebuild.py` — `write_sdd_progress`/`derive_counters` escopados a track ativa (nao mais clobber dos contadores de branch num metadata multi-track; validado com fixture); `/commit` sugerido ao fim da fatia (mensagem Conventional + rastreabilidade); **roadmap** deixa de ser orfao (render no `project-init`, escritor no `evolving-router`, leitor no `/status`); ownership do operational-log true-up.

### Docs
`SDD_PIPELINE.md` §10-11, README (secao pipeline, atemporal), GUIDE (`/implement`, `/qa`, `/status`), AGENTS (estrutura `reviews/impl|evals`), PLUGIN_BRIEFING parte 05.

### Counts
89 agentes, 114 skills, **87 schemas (+2: impl-review-report, eval-report)**, 72 templates, **72 migracoes (+1)**. Nenhum agente/skill/template novo.

### Migration
`migrations/v1.57.0-to-v1.58.0.md` — `additive_opt_in`, `affects_materialized_projects: false`. O enum `done` **legitima** dado existente; os 2 report-classes sao arquivos novos; o roadmap render so afeta projetos novos (passo opcional para materializar em projeto existente); o engine fix corrige valor errado de contador, nao muda forma de dado.

## [1.57.0] - 2026-07-17

Release **SDD Empirico 360 + Exatidao da Modelagem** — dois temas. Tema A: a fase de spec passa a liftar toda a verdade canonizada que ainda nao a alcancava (postura de entrega, prova empirica generica, esqueleto de wireframe), e QA/review verificam DoD e criterios de aceite como cidadaos de primeira classe. Tema B: o corpo da modelagem volta a bater com a doutrina (set de Fase 2 = 15 lentes no gerador do DAG e em toda a prosa, secundarias de architecture-vision wiradas, portal-reviewer nos paths reais + estendido a Design/Abstracao). Aditiva/opt-in; **zero artefato novo** — toda capacidade e edicao de artefato existente.

### Added
- **Tema A — SDD Empirico 360.** (1) **Entrega no tempo de spec:** o `sdd-slice` §4.3 ganha a 5a superficie (devops) — deriva `devops_outline` (§11) + `devops_required` de `core/devops/` canonizado; o `spec-reviewer` §5.12 cobra o flag omitido (`transversal_binding_gap`, categoria devops). Era o unico transversal sem passo de derivacao no gerador. (2) **Verdade empirica generica:** novo passo `sdd-slice` §4.3.1 lifta `core/{tema}/` de topico `empirical_proof`/`freeform` para `transversal_bindings.empirical[]` (slice-spec §13, regra 18), com proveniencia em duas rotas (lente primaria, briefing complementar; so-briefing = sinal de gap de modelagem, warning, nunca resolvido na spec); novo scan `spec-reviewer` §5.14 + finding `empirical_binding_gap` (schema `spec-review-schema`). Exclui por design architecture-vision/design-system/tribunais/product-vision/`_strategic/`. (3) **Wireframe na spec de UI:** `sdd-slice` §4.2 deriva `frontend_profile.structural_skeleton` de `core/wireframes/{page}.md` (slice-spec §12, regra 15) — fecha a assimetria em que o `spec-reviewer` §5.11 cobrava fidelidade que a spec nunca formalizava. (4) **QA le o DoD:** `qa-orchestrator`/`qa-executor`/`qa-report-schema` derivam o plano tambem do §12 DoD (itens `qa_verifiable`, defense in depth) — o veredito de DoD na entrega continua do `impl-reviewer`. (5) **impl-reviewer** verifica `acceptance_criteria` como passo de primeira classe (cada `test_mapping` verde ou verificacao manual anotada).
- **Tema B — Exatidao da Modelagem.** (1) **DAG Fase 2 corrigido:** o trailer no gerador `hooks/derive_dag.py` (imune a derivacao) e o `DAG_DERIVATION_CONTRACT` diziam o set errado de 14 lentes; corrigido para as 15 canonicas {3,7,8,10,11,12,13,17,21,22,23,25,26,31,32} e o DAG re-derivado (`/derive-dag` — `content_equal=True`). (2) **Contagem 14->15/31->32** propagada ao `stack-gate`, `phase-2-orchestrator`, `ANCHOR_RESOLUTION_PROTOCOL` (fechando bug latente de stale de Fase 2 para a Lente 32), skills (`spec`/`readiness`/`phase2`/`gate-stack`/`model`/`wave-review`), schemas e secoes do Playbook; sequencia de Fase 2 do `/phase2` alinhada a autoritativa do orquestrador. (3) **Secundarias de architecture-vision wiradas:** passo §4.5 de consulta secundaria non-binding em `lens-01`/`lens-10`/`lens-12`/`lens-14`/`lens-17` (o `wave-reviewer` ja as declarava, mas nenhum agente lia — falso-positivo estrutural). (4) **portal-reviewer:** paths pre-v1.13.0 corrigidos (`MODELING_PORTAL/lens-` -> `core/lens-`, em 7 arquivos) + `--portal=modeling|design|abstraction` estende a auditoria aos portais de Design e Abstracao (sem findings novos). (5) Contagens true-up (32 portais; 42 arquetipos em 6 familias) + nota de convencao "oito ondas" vs `wave-0..8`.

### Docs
README (secao da pipeline de implementacao, atemporal), GUIDE (categorias do `/spec-review` + DoD no `/qa`), AGENTS, `SDD_PIPELINE.md §18` (+ embed do sdd-slice), PLUGIN_BRIEFING parte 05.

### Counts
89 agentes, 114 skills, 85 schemas, 72 templates, **71 migracoes** (+1). **Nenhum agente/skill/schema/template novo** — todas as capacidades sao edicao de artefatos existentes.

### Migration
`migrations/v1.56.0-to-v1.57.0.md` — `chain_continuity_bump`, `affects_materialized_projects: false`. Mudancas em agentes/doutrina do plugin; DAG re-derivado dentro do plugin; findings novos opt-in/graph-gated. Nenhum artefato de projeto muda de forma.

## [1.56.0] - 2026-07-17

Release da **Critique Family v2** — evolui a familia de critica inaugurada pelo Product Tribunal em tres frentes interligadas: (1) um **strategic-intent gate** que captura a intencao estrategica do operador antes de as autoridades criticarem; (2) um **Architecture Tribunal** tecnico separado; (3) um **Completeness Audit** que acha o essencial-mas-ausente e elicita requisitos. Extrai o motor compartilhado dos tribunais. Aditiva/opt-in.

### Added

- **Motor compartilhado `tribunal-protocol`** (skill protocolar) — extrai de `product-tribunal-board` tudo que e generico: a disciplina critica (ancoragem + 3 selos + frameworks + verificacao), a gramatica da rodada datada imutavel, o card de achado, o veredito de prontidao, a ativacao cirurgica, a P19, o para-na-materializacao, os anti-padroes, **e o novo strategic-intent gate**. Os boards (`product-tribunal-board` refatorado + `architecture-tribunal-board` novo) declaram so identidade + topic + roster e consomem o motor.
- **Strategic-intent gate (Thread 1)** — o human-gate leve de convocacao vira **gate de duas partes**: Parte 1 a convocacao; Parte 2 as **bifurcacoes estrategicas** (as decisoes de dono de que o caminho critico da critica depende — as tensoes inter-autoridade trazidas para a frente), no formato do **DAG** (opcoes + recomendacao + risco + trade-off), graduadas pelas 4 classes de deteccao. O operador escolhe a **linha estrategica** (`_strategic-intent.md`); as autoridades criticam **ao longo dela**; forks abertos viram **suposicoes declaradas** (`declared_assumptions`, opcao mais defensavel) no veredito. Schema + templates + agente do Product Tribunal atualizados; novo `file_kind: tribunal_strategic_intent`; finding `tribunal_strategic_line_missing`.
- **Architecture Tribunal (`/architecture-tribunal`, Thread 2)** — o **par tecnico** do Product Tribunal, reusando o motor: a autarquia tecnica de **5 autoridades** (`harness-architecture` [9 dimensions + escada de right-sizing + COT-first + EDD], `system-integration` [14 planes + invariantes cross-plane], `reliability-failure` [T.4/T.1 + Control], `cost-unit-economics` [T.5 + tiering], `adversary-architecture` [pre-mortem tecnico + falha combinada]) que critica adversarialmente o design agentico e de sistema **implicado** por `core/architecture-vision/` (fallback `core/harness/`+`core/system-planes/`; fallback `core/product-vision/`). Agente + board + 5 skills de disciplina + schema + 5 templates. `/security` **nao** e duplicado (consome-se o vocabulario).
- **Completeness Audit (`/completeness-audit`, Thread 3)** — auditor **single-agent** (nao-tribunal) que detecta o **essencial-mas-AUSENTE** num substrato (default `core/product-vision/`; parametrizavel para o briefing): capabilities, engines, jornadas, telas, affordances (o checkbox de consentimento implicado pela compliance), NFRs nao descritos mas essenciais — e **elicita e destrincha os requisitos latentes** (enunciados "DEVE..." ancorados), adaptando o **registro por alvo**. Reusa a doutrina do Deepen (opacity classes 4/9, P0/P1/P2, card, deferral ao DAG) como **biblioteca**, sem forka-la (boundary-map do Deepen atualizado). Materializa relatorio em rodadas datadas; para na materializacao. Agente + method skill + schema + 2 templates.
- **Integracao:** 2 entradas no `CANONICAL_TOPIC_REMAP` do hook (`architecture-tribunal`, `completeness-audit`); registro dos 2 topics fixos em `_core/CORE_FOLDER_PROTOCOL.md` + `core-artifact-schema.md`; wiring dos loops opt-in no `/product-vision` + `/architecture-vision`.

### Docs
- README: as tres capacidades entram na **secao da pipeline** ("Capacidades transversais no briefing") — **retroativo** para o `product-tribunal` (que na v1.55.0 so entrou nas tabelas), atemporal. GUIDE + AGENTS + Playbook §10 + PLUGIN_BRIEFING atualizados.

### Counts
89 agentes (+2), 114 skills (+10), 85 schemas (+2), 72 templates (+8), **70 migracoes** (+1).

### Migration
`migrations/v1.55.0-to-v1.56.0.md` — aditiva/opt-in, `affects_materialized_projects: false`. Nota: a refatoracao de `product-tribunal-board` para consumir `tribunal-protocol` preserva o comportamento do v1.55.0 (o agente carrega board + motor).

## [1.55.0] - 2026-07-17

Release do **Product Tribunal (`/product-tribunal`)** — uma nova capacidade transversal **critica** (a primeira que critica em vez de produzir): um conselho canonico FIXO de 7 autoridades senioras de produto & negocio (a autarquia) que submete um substrato upstream JA materializado — por padrao `core/product-vision/`, parametrizavel para o briefing ou outro `core/` — ao escrutinio adversarial de cada lente, materializando UMA analise critica por autoridade + um veredito de prontidao. Aditiva/opt-in.

### Added

- **Comando `/product-tribunal` (casca) + agente `product-tribunal`** (`agents/briefing/`, `color: purple` — familia council/critica multi-perspectiva). O agente le o alvo inteiro (graph-first), projeta a convocacao cirurgica do board (o Adversary sempre), roda um **human-gate leve de convocacao**, passa o alvo por cada autoridade carregando a skill de disciplina dela, e materializa uma rodada datada.
- **Skill protocolar `product-tribunal-board`** — declara o roster fixo das 7 autoridades, a **disciplina critica** (todo achado ancorado numa afirmacao literal do alvo + os tres selos `severidade`/`horizonte`/`trade-off` + frameworks canonicos em negrito + revisao recomendada acionavel + verificacao mecanica), o formato do card de achado, a forma do `_verdict.md` (convergencias / risco mais afiado / maior ponto cego coletivo / ledger severidade x horizonte / veredito `advance`|`iterate`), a gramatica da rodada e os anti-padroes.
- **7 skills de disciplina (uma por autoridade)** — o "cada profissional busca numa skill diferente" literal: `product-strategy-authority` (Cagan, product strategy stack, opportunity solution tree), `business-model-authority` (Business Model Canvas, CAC/LTV/payback, margem), `market-positioning-authority` (7 Powers Helmer, Porter, April Dunford, Moore), `gtm-growth-authority` (AARRR, growth loops, cold-start), `jtbd-customer-authority` (forces of progress, switching costs), `risk-governance-authority` (risco por horizonte, dependencia, horizon scanning regulatorio) e `adversary-premortem-authority` (pre-mortem Klein, inversion Munger, reference-class forecasting — MANDATORIO).
- **Schema `product-tribunal-artifact-schema`** (`canonical_topic: product_tribunal`; `file_kind`: `tribunal_readme`/`tribunal_roster`/`tribunal_authority_analysis`/`tribunal_verdict`; `tribunal_run_id`, `critique_target`, `findings[]` com os tres selos, `readiness_verdict`) + **4 templates** (`product-tribunal-{readme,roster,authority,verdict}`).
- **Entrada no `CANONICAL_TOPIC_REMAP` do hook** (`product-tribunal -> product_tribunal`) + registro do topic fixo em `_core/CORE_FOLDER_PROTOCOL.md` e na tabela de canonical topics especializados do `core-artifact-schema.md`.
- **Wiring no `/product-vision`** — o `/product-tribunal` entra como **loop critico opt-in** na sequencia recomendada (apos `/product-vision`, antes de `/canonize`).

### Design notes

- **Rodadas datadas e IMUTAVEIS** `core/product-tribunal/product-tribunal-{run-id}/` (run-id fs-safe via `hooks/get_timestamp.py`; `+00:00 -> Z`, `: -> -`). Cada invocacao cria uma rodada nova; **nunca refresh in-place** — divergencia intencional das oito capacidades transversais irmas, para permitir comparacao no tempo. Um argumento `refresh` e redirecionado para nova rodada.
- **Para na materializacao** — `pointed_from_briefing: false`, `non_binding_upstream: true`; **nao canoniza** (sugere `/canonize` dos substratos que o operador escolher). Fragmentacao P19 verbatim se um substrato cruzar 50kB. Sem `AGENTS.md` nas pastas do Tribunal (`_roster.md` e o indice) — evita `substrate_filename_violation`.
- **Ortogonal ao Council** — o Council projeta lentes sob medida sobre uma solicitacao aberta para produzir uma entrega; o Tribunal critica um substrato ja materializado com um board fixo e produz criticas + veredito. **NAO** e posture-designer — nao entra na cadeia `/harness -> /system-planes -> /data-vision -> /devops -> /security` (Categoria W INALTERADA).

### Counts
87 agentes (+1), 104 skills (+9), 83 schemas (+1), 64 templates (+4), **69 migracoes** (+1).

### Migration
`migrations/v1.54.0-to-v1.55.0.md` — aditiva/opt-in, `affects_materialized_projects: false` (nova capacidade transversal; projetos existentes nao precisam migrar).

## [1.54.0] - 2026-07-17

Release de **Content Writing 360 + Fidelidade de Stack** — generaliza a autoria de conteudo de uma lista fechada de 6 tipos para uma **taxonomia aberta** por familias (com decupagem em 3 alturas: inventario da Lente 29 -> content_profile do SDD -> deteccao por task na impl), e fecha a malha de deteccao que garantia que **nenhuma alteracao de stack escape do fluxo formal** — nem na modelagem, nem no codigo. Aditiva/opt-in.

### Added

**Tema A — Content Writing 360.**
- **Taxonomia aberta no `content-writing-protocol`.** Ate v1.53.0 o protocolo enumerava 6 tipos fechados; conteudo escrito que o projeto demandasse fora dessa lista (schemas cujo valor esta nas descricoes, prompts de guardrail estocastico, termos de uso, macros de suporte, o que fosse especifico daquele produto) nao tinha dono. Agora o principio e aberto: **conteudo escrito e qualquer artefato cujo valor primario e o TEXTO — lido por um humano (human-facing) ou por um modelo (model-facing)**; "se o valor do artefato esta no texto, ele tem autor e tem protocolo". As 6 familias organizam o territorio conhecido sem fecha-lo: **F1** transacional/UX (e-mails, push, mensagens de erro/empty states, onboarding — os tipos v1.53.0, preservados verbatim), **F2** model-facing (system prompts transcritos + tool descriptions, **+ prompts de guardrails estocasticos/classificadores, rubricas/judge prompts, itens de golden dataset, prompts de user simulator**), **F3** schema-como-conteudo (**descricoes de campo de structured output/JSON Schema/OpenAPI + textos de codigo de erro de API** — estende a doutrina de tool descriptions), **F4** legal/institucional (**termos de uso, privacy policy, consent copy** — rascunho ancorado nas Lentes 20/28 com human-gate obrigatorio + disclaimer de nao-aconselhamento juridico), **F5** suporte/ajuda (macros da Lente 30, help center/FAQ, release notes), **F6** projeto-especifico (catch-all com regra de 3 passos: substancia -> autor da voz -> human-gate se sensivel).
- **Decupagem de conteudo em 3 alturas.** Nova secao no protocolo (como enumerar as pecas de um escopo: superficie x familia -> peca com fonte de substancia + dono + sensibilidade). Upstream: 2 eixos novos na Lente 29 (**Content surface inventory 360** — enumeracao por familia com gate do operador, espelhando o inventario de paginas do wireframe-method; **Legal & institutional content authorship** — quem autora o texto legal) + passo 4.7 no agente `lens-29-content` + bloco `content_surface_inventory` no `lens-29-schema` (regra 4). No SDD: nova secao **§14 `content_profile`** na slice-spec (derivada nao-decisoria, espelha §12/§13 — lifta do inventario aprovado ou detecta por superficie) + **regra 17** + derivacao §4.4 no `sdd-slice` + `content_task_details` no task-schema (**regra 16**) propagado pelo `sdd-planner` + finding **`content_profile_gap`** no `spec-reviewer` §5.13 (`critical` quando peca legal nao tem human-gate no DoD) + nova secao 19 do `SDD_PIPELINE.md`.
- **Autoria generalizada na implementacao.** `impl-executor` §1.7 reescrito (deteccao por familia + consumo do `content_profile`/`content_task_details` com fallback por superficie + decupagem por task para o imprevisivel); `impl-backend` §7 estendido (+ prompts de guardrail, descricoes de schema, textos de erro de API, rascunho legal); `impl-frontend` (pacote de substancia por familia); **`impl-eval-executor` WIRED ao protocolo** (§6.6 goldens, §8.1.1 rubricas, §9.3 simuladores + referencia canonica) — fecha o orfao em que o texto load-bearing dos evals era escrito sem protocolo de autoria; `impl-reviewer` §3.13 estendido com subtipos **`content_fidelity_gap / coverage`** (peca enumerada sem autoria) e **`content_fidelity_gap / legal_gate_missing`** (`critical` — P1).

**Tema B — Fidelidade de Stack.**
- **Finding `stack_fidelity_gap` (`impl-reviewer` §3.15).** Ate v1.53.0 o reviewer tinha 19 findings e **nenhum verificava a identidade da stack** — cada secao dizia explicitamente "nao verifica troca de stack", entao trocar o ORM/broker/auth congelado no gate passava limpo desde que o resto do contrato fosse honrado. Agora: tecnologia de categoria **JA decidida** divergente do ADR de `gates/stack/` = **`critical`** (viola P1 — a stack e decisao do operador; a remediacao e devolver ao gate, nunca aceitar localmente); dependencia nova de categoria **nao decidida** sem ADR-local candidato = `high` (ack); utilitarios triviais isentos.
- **Guard de dependencia + mapeamento direto (`impl-executor` §1.8).** Leitura dos ADRs de `gates/stack/` como contexto obrigatorio antes de escrever codigo (espelha `impl-devops`/`impl-eval-executor`; os `adr_refs[]` da spec seguem como rota primaria, a leitura direta e rede de seguranca). Regra de 4 passos para dependencia que materializa decisao de categoria (conferir gate -> usar a congelada / devolver ao gate -> ADR-local candidato quando a categoria nao foi decidida -> trivial isento) — **generaliza para todo o codigo** o padrao que existia so nos protocolos de motion/shader/experience-stack. Espelhado no `impl-backend`; o `sdd-slice` passa a ancorar os ADRs de stack das categorias que a fatia toca em `adr_refs[]`.
- **Categoria `stack_adr_consistency_check` (`wave-reviewer` §5.14) — roda em trunk E branch.** As tres categorias de divergencia canonica existentes (`canonical_divergences`, `dag_drift_from_canonical`, `canonical_adr_invalidation_check`) sao **branch-only** e permanecem intocadas — no trunk, uma onda re-executada apos o Stack Gate que declarasse tecnologia divergente do ADR **nao era detectada por ninguem**. A categoria nova compara as tecnologias declaradas na modelagem contra os ADRs congelados e emite `critical` quando ha divergencia sem revision/extend registrado, **roteando ao fluxo formal** (reopen na branch; reabertura explicita no trunk) — o detector nunca altera ADR nem modelagem, e o trunk permanece imutavel.
- **Fluxo de reabertura de stack no trunk formalizado** (`evolving-router`): human-gate enfatico em duas etapas + `adr-NNN-revision-*.md` gravado **por APPEND** (imutabilidade preservada por append, nunca por edicao) + cascata de re-modelagem das lentes consumidoras. Ate v1.53.0 esse caminho era mencionado en passant, sem procedimento.

### Changed
- `skills/implement`, `skills/review`, `skills/wave-review` e `secao-09-mcps-fallbacks.md` atualizados: as frases "a stack nunca e contradita" deixam de ser retorica de fecho de paragrafo e passam a apontar guard (§1.8) e finding (`stack_fidelity_gap` §3.15) acionaveis.

### Counts
86 agentes, 95 skills, 82 schemas, 60 templates, **68 migracoes** (+1). Nenhum agente/skill/schema/template novo — todas as capacidades sao edicao de artefatos existentes.

### Migration
`migrations/v1.53.0-to-v1.54.0.md` — aditiva/opt-in, `affects_materialized_projects: false`.

## [1.53.0] - 2026-07-16

Release de **Content Writing na Implementacao + i18n Keys-From-Day-One + AWS/Pricing 360** — fecha os orfaos de autoria de conteudo (nenhum agente escrevia e-mails/prompts/mensagens de erro), garante que o conteudo nasce externalizado em chaves de i18n quando ha expansao planejada de locales, e operacionaliza a etapa de precificacao com numeros reais (fase 2 leve da Lente 19) + certifica o uso dos MCPs AWS na implementacao. Aditiva/opt-in.

### Added
- **Autoria de conteudo escrito na implementacao (Tema 1).** Ate v1.52.0, a cadeia de autoria era completa SO para copy on-page (phrasebook -> wireframe -> art-direction -> impl-frontend). Os demais tipos — e-mails transacionais, push/notificacoes, texto de mensagens de erro/empty states, onboarding, o **texto real dos system prompts** dos agentes-do-produto, e as **descricoes de tools/skills** — eram orfaos: nenhum agente os escrevia. Nova skill protocolar `content-writing-protocol` (a doutrina de autoria em impl: mapa de fontes de substancia, autoria por tipo, transcricao de system prompt A PARTIR da spec do `_harness.md`, tool descriptions load-bearing, Nivel 3 + chaves de i18n). Nova rota §1.7 no `impl-executor`, secao §7 no `impl-backend` (conteudo de servidor + transcricao de prompt), pacote de substancia no `impl-frontend` para os tipos sem page doc, e finding `content_fidelity_gap` (impl-reviewer §3.13). A doutrina upstream "system prompt NAO escrito na integra" permanece intocada — a transcricao e a materializacao IMPL-time da spec.
- **i18n keys-from-day-one + localizacao nativa (Tema 2).** O mandato de externalizacao (chaves de i18n + tokens no locale primario) passa a disparar quando o produto e multi-locale hoje (`len(supported) > 1`) **OU** planeja expansao (`expansion_strategy == i18n_via_branches`), mesmo comecando monolingue — o conteudo nasce externalizado para que a futura branch `i18n-*` apenas traduza. Guard atualizado no `APP_GLOBAL_INSTRUCTIONS_TEMPLATE`, `claude-md-global`, `claude-md-generator`. Novo finding `i18n_externalization_gap` (impl-reviewer §3.14). Pre-check no `evolving-router` (branch i18n-* nao pode externalizar codigo central — rotear por branch `adjust` primeiro) + regra R4 no spec-reviewer. 2 eixos novos na Lente 29: **Native-platform localization** (iOS `.strings`/stringsdict, Android resource values/quantity strings, desktop bundles — antes so em ABSTRACTION) + **Chaves de i18n desde o dia 1**.
- **AWS/Pricing 360 (Tema 3, tudo aditivo).** **Fase 2 leve opcional da Lente 19** (`/phase2 19`, pos-Stack Gate): computa o substrato de precificacao com numeros reais (AWS Pricing MCP quando stack AWS, senao web_search) — `unit_economics_table` (custo por usuario/acao/AI-credit por cenario), COGS, margem vs o pricing model da Lente 24, **impostos declarados pelo operador (human-gate — o plugin nunca infere aliquota)**, e o hand-off `pricing_inputs`. Output em `lens-19-cost.phase-2.md` (P17), campos no `lens-19-schema`. 2 eixos novos na Lente 19 (`Tax/fiscal inputs posture`, `Pricing substrate delivery`). Novo eixo `Cost attribution instrumentation` na Lente 26 + §4.5.1 (reciproca o link de custo — cost-per-user/acao mensuravel em producao). Certificacao dos MCPs AWS: `impl-executor` ganha AWS Knowledge; `lens-23-platform` ganha bloco de MCPs (fecha o drift com o Playbook §9.3); `impl-devops` wira as tools de validacao do AWS IaC MCP (`validate_cloudformation_template`, cfn-guard, pre-deploy change-set) nos degraus do ladder + re-verificacao de custo na materializacao. 8a dimensao (condicional) no `/readiness launch`: custo/pricing (`launch_pricing_unverified`, medium, consultivo).

### Counts
- 86 agentes, 95 skills (+1: content-writing-protocol), 82 schemas (lens-19-schema EDITADO, nao adicionado), 60 templates, 67 migracoes (+1).

### Migration
- `migrations/v1.52.0-to-v1.53.0.md` — `complexity: low`, `auto_applicable: true`, `breaking_changes: false`, `affects_materialized_projects: false`. Aditiva/opt-in: os campos de schema e o enum estendido sao opcionais; findings e rotas so disparam com substratos canonizados ou superficie de conteudo. O guard de i18n keys-from-day-one so pega na proxima regeneracao do `/claude-md` — projetos materializados mantem seus AGENTS.md ate regenerar. Passos opcionais: re-rodar `/claude-md`, `/phase2 19` (fase 2 leve), `/readiness launch` (8a dimensao).

## [1.52.0] - 2026-07-16

Release de **SDD Transversal 360 + Experience Stack + Harness Graph + Design System** — fecha o maior gap de coerencia da pipeline (o SDD escrevia specs cegas a seguranca/planes/dados/harness canonizados), adiciona a curadoria cirurgica de bibliotecas de interacao UI/UX, fortalece a doutrina de harness (escada de complexidade + arquetipos de grafo + right-sizing de modelo por no), materializa o design system consolidado portavel, e completa o wiring das lentes secundarias aos substratos transversais (a work-list herdada da v1.50.0). Aditiva/opt-in — campos de schema novos sao opcionais; findings e rotas so disparam com substratos canonizados.

### Added
- **SDD consome a verdade transversal no tempo de spec (Tema 1 — o gap prioritario).** Ate v1.51.0, as medidas P0 de seguranca, os failure modes de planes, os contratos de sinal de dados e os contratos de harness so entravam na pipeline no `impl-reviewer` (fidelity gaps), depois do codigo — a spec que o humano aprovava era cega a eles. Agora o `sdd-slice` §4.3 **lifta** essas medidas ja canonizadas para dentro de `acceptance_criteria`/invariantes/DoD, via o bloco novo `transversal_bindings` (slice-spec §13, opcional derivado). Novo `## 18` no `SDD_PIPELINE.md` (embedado no sdd-slice). O `sdd-stochastic` passa a ler `core/harness/agents/{id}/_harness.md` como INPUT (nao so a Lente 21). O `sdd-substrate` cruza as interfaces do subsystem-map contra os planes (`plane_ref`). Nova categoria `transversal_binding_gap` no spec-reviewer §5.12. `core/architecture-vision/` fica de fora (non_binding_upstream). Derivado nao-decisorio: **formaliza, nao re-decide** (em divergencia o `core/` prevalece).
- **Experience Stack — curadoria cirurgica de bibliotecas de interacao UI/UX (Tema 2).** Nova skill protocolar `experience-stack-protocol` (non_user_invocable): le as entrelinhas do briefing/product-vision/wireframes/art-direction, mapeia cada recurso de interacao (arrastar-soltar, canvas de nos, grade de dados, editor rico, paleta de comandos, virtualizacao, graficos, calendario, upload, sourcing de toasts) a sua biblioteca-fonte com trade-offs, doutrina anti-bloat (built-in do component library primeiro; lib dedicada so quando a experiencia declarada justifica; so bibliotecas consolidadas e ativamente mantidas). 10 eixos novos na Lente 7 axis-cross (v1.52.0+); 10 intents de interacao ricos novos no enum de wireframe; novo *Sweep de Experience Stack* no Stack Gate que congela a Experience Stack como ADR (o `impl-frontend` le esse ADR primeiro). Uma visao de produto para UI/UX, antes de congelar a stack.
- **Harness — escada de complexidade + arquetipos de grafo + right-sizing (Tema 3).** O `harness-production-protocol` parte 02 ganha a **escada de complexidade agentica** (chamada LLM simples -> saida estruturada -> agente com tools -> agente com estado -> orquestracao multi-agente; encaixar no nivel minimo que resolve; escalada human-gated — orquestracao desnecessaria e anti-padrao) e os **arquetipos de orquestracao em grafo** como possibilidades a servico da demanda (router por intencao, supervisor, pipeline, hierarquico; estado tipado compartilhado, subgrafos, interrupt HITL, checkpointing; fronteira com o trabalho duravel). Parte 03 ganha o **right-sizing de modelo por no** (o harness fornece o raciocinio via CoT explicito, entao o modelo e escolhido por escrita/processamento/tool-calling — nao por reasoning nem conhecimento; modelo mais barato por no, tiering no grafo — a alavanca de margem do profissional de produto). 5 eixos novos na Lente 21 (Agentic complexity tier, Model tiering, Intent routing posture, Agent graph state management, Subgraph encapsulation). O `briefing-harness` §4.5 caminha a escada COM o operador. COT-first/guardrails/tool-calling/fronteira agente-vs-automacao permanecem fortes (certificados, sem mudanca).
- **Design system consolidado portavel (Tema 4).** Novo artefato DERIVADO `core/design-system/` (schema `design-system-artifact-schema`, `binding_status: derived_consolidation`, `pointed_from_briefing: false` permanente — NUNCA canonizavel): consolida as fontes de design ja canonizadas (brand `03-brand-decisions` + art-direction + wireframes) num destino portavel para fora do desenvolvimento deste app — tabelas DTCG 3 camadas como bloco JSON, inventario de element keys, motion summary, shells/paradigmas, assets, ponteiros de lexico. Novo modo `/design consolidate [--refresh]` (delega ao art-director em modo consolidacao, passo 10). `no reverse writes` — a divisao brand->art-direction->lens-07 permanece a verdade de trabalho; isto e projecao regeneravel. Entrada no hook `CANONICAL_TOPIC_REMAP`; exclusao documentada no `/canonize` (nao canonizavel).
- **Wiring das lentes secundarias aos substratos transversais (Tema 5 — work-list da v1.50.0).** 12 passos §4.5.x novos em 10 agentes de lente, seguindo o padrao canonico do lens-17 (graph-first, escopado aos dominios pertinentes, severidade `high` secundaria, edges `references`, no-op quando ausente): Lente 19 <- data-vision; Lente 21 <- data-vision + security; Lente 31 <- data-vision; Lente 9 <- data-vision; Lente 12 <- data-vision + security; Lente 14 <- security; Lente 23 <- security; Lente 13 <- devops; Lente 22 <- devops; Lente 32 <- devops. As matrizes Domain x Lente das skills protocolares ja declaravam esses consumidores — era gap de wiring, nao de doutrina. (`05b Anti-fraud` da matriz de security fica fora — nao consta na lista canonica do wave-reviewer.)

### Counts
- 86 agentes, 94 skills (+1: experience-stack-protocol), 82 schemas (+1: design-system-artifact-schema), 60 templates (+2: design-system-readme + design-system-consolidation), 66 migracoes (+1).

### Migration
- `migrations/v1.51.0-to-v1.52.0.md` — `complexity: low`, `auto_applicable: true`, `breaking_changes: false`, `affects_materialized_projects: false`. Aditiva/opt-in: `transversal_bindings` e o enum de wireframe estendido sao opcionais (specs/wireframes pre-v1.52.0 continuam validos — o enum ganha valores e nao bloqueia nada antes valido); findings e rotas so disparam com substratos canonizados. Passos opcionais: re-rodar `/wireframes` para os intents de interacao ricos, `/gate-stack` para o Sweep de Experience Stack, `/design consolidate` para materializar o design system portavel.

## [1.51.0] - 2026-07-16

Release de **Front-end Adaptativo & Coerencia Evolving/SDD** — fecha duas lacunas estruturais do pipeline de front-end (adaptacao responsiva e classificacao concept->library de graficos/animacao) e sana gaps de coerencia entre os subsistemas evolving e SDD encontrados numa auditoria 360. Aditiva/opt-in — campos de schema novos sao opcionais; findings e rotas so disparam com perfil frontend derivado ou substrato canonizado.

### Added
- **Adaptacao responsiva multi-tier na art-direction (L4 reformulada).** A camada L4, antes uma passada binaria desktop<->mobile, vira uma narrativa multi-tier (`wide`/`medium`/`compact`) por secao com gramatica adaptativa capability-level: colapsar / reordenar / substituir / escalar / ocultar-e-revelar + transformacao de navegacao (nav persistente -> hamburger/bottom-bar). Metafora do operador: o auto-layout do Figma. Novo vocabulario canonico em `DESIGN_TAXONOMY` **secao 8b** (ZERO breakpoint numerico, ZERO lib — capability-level como o motion da secao 8). O identificador `L4` e a rota `--layer=L4` sao preservados.
- **Eixos responsivos na Lente 6 (UI Macro).** 4 eixos novos no `axis-cross` (v1.51.0+): `Breakpoint strategy`, `Fluid vs adaptive layout`, `Layout reflow per tier`, `Navigation transformation`. Formalizam a postura de layout que se readequa entre tiers — a estrutura que a narrativa L4 descreve. `portal_version` 1.1.0 -> 1.2.0.
- **Eixos de graficos/motion na Lente 7 (Componentes).** 4 eixos novos: `Container-level adaptivity` (container queries), `Rendering technology` (DOM/CSS vs Canvas 2D vs WebGL raw vs cena 3D), `Smooth-scroll engine`, `Shader authoring approach`. Fecham a lacuna concept->library: a narrativa de shader/canvas/smooth-scroll do L3 agora tem eixo de decisao que o Stack Gate congela como ADR. O eixo `Animation library` (v1.13.0+, GSAP/Framer/Lottie/Rive) fica intocado — os novos cobrem a fronteira 3D/WebGL/smooth-scroll que ele nao alcancava. `portal_version` 1.1.0 -> 1.2.0.
- **Perfil frontend no SDD.** `slice-spec-schema` §12 `frontend_profile` (OPCIONAL, derivado quando a fatia ancora lens-05/06/07/31 ou ha art-direction canonizada): `motion_class`, `graphics_class`, `smooth_scroll`, `responsive_tiers[]`, `navigation_transformation`. `task-schema` `frontend_task_details` propagado pelo `sdd-planner`. O `sdd-slice` §4.2 deriva o perfil; o `impl-orchestrator` roteia os protocolos por ele.
- **Finding `responsive_fidelity_gap` no `impl-reviewer` §3.12** (`high`, ack) — verifica que o reflow/breakpoints/transformacao-de-navegacao narrados na L4 foram materializados. Fronteira clara: estrutura adaptativa aqui; estetica/motion em `art_direction_fidelity_gap` §3; a11y/vitals em `frontend_nfr_fidelity_gap` §3.9.
- **3 categorias novas no `spec-reviewer`:** `substrate_staleness` (spec sobre `sdd/substrate.md` defasado ou fora da matriz), `dod_completeness_gap` (DoD sem ativacao condicional aplicavel), `design_canonical_divergence` (spec de UI ignora/contradiz art-direction/wireframes canonizados). O conjunto de comparacao do §4.1 ganha `sdd/substrate.md`, o catalogo de DoD e a camada de design (resolvida via grafo).
- **Rota de motion/graphics no `impl-executor` §1.6.** Ate v1.50.0 os protocolos `animation-implementation-protocol`/`shader-implementation-protocol` so eram referenciados no sub-passo 2.5 (Storybook). Agora o fluxo principal os carrega quando `frontend_task_details` indica motion/graphics. Ambos os protocolos ganham um passo "Resolucao de stack (v1.51.0+)": leem o **ADR de Stack Gate congelado primeiro** (a lib de rendering-tech/motion da Fase 2 da Lente 7) e so entao resolvem literais de API via Context7; escolha ad-hoc so como fallback documentado (candidata a ADR-local).
- **Aterrissagem de codigo da branch (`evolving-router` §8.2).** O "merge" da branch orquestra agora o merge git do lado `{slug}-app/` via `git-ops` (human-gated), nao so os artefatos do Brain. `merged: true` so e escrito apos §8.1 (gates) E §8.2 (codigo) — reconciliado com `/track --mark-merged` para nunca marcar merged com gates nao-consolidados (fecha G1+G7).
- **Fluxo de abandono de branch (`evolving-router` §8.3 + `/track --mark-archived`).** Escreve atomicamente `branch-manifest#status: abandoned` + `metadata#archived: true` — o status `abandoned` do schema, que nenhum agente escrevia ate v1.50.0, agora e wired (fecha G5).
- **Deteccao de colisao branch-vs-branch (`evolving-router` §4.2).** Warning + human-ack quando duas branches vivas tocam a mesma lente — visibiliza o conflito de `modeling_semantic_shifts` que antes so emergia tarde no segundo merge (fecha G4).
- **Camada de design no ripple de feature (`evolving-feature`).** `feature_ripple_map` ganha a camada `design` (core/wireframes/, core/art-direction/, core/brand/) com sinal `rerun_art_direction`/`rerun_wireframes` — o grupo de Design deixa de ser invisivel ao ripple (fecha G2).
- **Loop bug estocastico -> golden fechado (`evolving-bugfix`).** Categoria `stochastic` no root_cause + push do caso falho ao golden dataset (`golden_dataset_pushed[]`) + flag `golden_dataset_push` no `bug-log-schema`. Ate v1.50.0 o `impl-eval-executor` so puxava de incidentes; agora o bugfix empurra — loop de regressao fechado nos dois sentidos (fecha G3).
- **Escalacao de divergencia de lente no `impl-reviewer` Route 4.** Divergencia em nivel de LENTE nao vira mais proposta de edicao de spec — sinaliza para o `evolving-router` (loop externo SDD<->Pipeline-Macro), espelhando o `evolving-bugfix` (fecha G10).
- **Pre-check de reopen-cascade no `sdd-slice` §1.** Spec que ancora lente com `remodel_status: pending` em `_mode.md#invalidation_cascade` e bloqueada no tempo de spec (antes so no merge) — evita plano/implementacao sobre lente stale (fecha G15).
- **Sinal de `/fix` no `qa-orchestrator` (G11).** Falha de QA registrada no bug-log agora emite sugestao explicita de proximo passo por severidade — o loop QA -> bug-log -> fix deixa de depender da memoria do operador.

### Fixed
- **`marketplace.json#plugins[0].version` defasado 15 releases.** Estava preso em `1.35.1` enquanto `plugin.json`/`VERSION` ja estavam em 1.50.0; `engine/semver.js#checkSync` JA comparava esse campo (compliance falhava). Bumpado para 1.51.0 e adicionado como **bump-target A6** em `_core/BUMP_PROTOCOL.md` + sub-categoria `version_drift_marketplace_json` na Categoria R do `/plugin-coherence-check` — blind spot fechado permanentemente.
- **Contagens de componente defasadas.** README/components.json: schemas 80 -> 81, templates 53 -> 58, migrations 59/62 -> 65. `MODELING_PORTAL/README.md` "31 lentes / 62 documentos" -> 32/64 (Lente 32 adicionada ao indice, que a omitia). `sdd-substrate.md` "31 lentes" -> 32 (sincronizado com `SDD_PIPELINE.md` que ja dizia 32).
- **Descricao "3 providers" -> 4.** `plugin.json`/`marketplace.json`/`PLUGIN_BRIEFING parts/01` diziam "Claude Code + OpenCode + Codex CLI"; Antigravity e 4o provider de pleno direito desde v1.36.0.

### Migration
- `migrations/v1.50.0-to-v1.51.0.md` — `complexity: low`, `auto_applicable: true`, `breaking_changes: false`, `affects_materialized_projects: false`. Aditiva/opt-in: `frontend_profile`/`frontend_task_details` sao opcionais e specs/tasks pre-v1.51.0 continuam validas; findings e rotas so disparam com perfil derivado ou substrato canonizado. Passos opcionais: re-rodar `/art-direction refresh` para ganhar a narrativa L4 multi-tier; re-rodar `/gate-stack` (fase 2 da Lente 7) para congelar o stack de motion/graphics como ADR.

### Counts
- 86 agentes, 93 skills, 81 schemas (sem alteracao de superficie — release de eixos de portal + campos opcionais de schema + wiring; correcao das contagens defasadas de templates/migrations no README/manifest).

## [1.50.0] - 2026-07-15

Release de **Transversal 360** — fecha o circuito das capacidades transversais de briefing. Auditoria verificou **leitura real no corpo dos agentes**, nao declaracao em schema/doc: o precedente da v1.49.0 (consumo documentario nas lentes da Onda 5) se repetia em escala maior. Aditiva/opt-in.

### Fixed
- **Falso-positivo estrutural no `wave-reviewer` (o gap mais extenso).** Ate v1.49.0 a secao 5.12 cobrava finding **`critical`** de ~20 lentes **secundarias** que **nunca foram instruidas a ler** o substrato. Medido: `core/data-vision/` exigia Lentes 11/19/21/28/31/9/12 — **0 hits em todas as 7**; `core/security/` exigia 17/12/14/23/21 — **0 hits nas 5**; `core/devops/` exigia 17/19/13/22/32 — **0 hits nas 5**. Padrao: **primarias leem, secundarias nao**, em todas as capacidades. Qualquer projeto que canonizasse data-vision recebia `critical` injusto contra 7 lentes. Agora a **severidade acompanha o papel**: primaria = `critical` (owna o territorio que o substrato decidiu); **secundaria = `high`** (consulta o dominio do seu escopo quando aplicavel; exige ack, nao bloqueia por si so); **lente cujo territorio o substrato nao toca nao emite finding**. O contrato de deteccao passa a casar com o contrato de producao.
- **Finding fantasma `architecture_vision_canonical_not_consulted`.** O `/canonize` (`SKILL.md:219`) prometia o finding severidade `critical` desde v1.43.0 — ele **nao existia** no `wave-reviewer` nem no schema (a secao 5.12 listava 7 topicos, sem architecture_vision). Promessa sem enforcement, agora implementada nos 3 lugares.
- **Lente 21 lia `core/harness/` mas o reviewer nao enxergava.** O consumo estava como item de lista dentro do passo `4.7 Consulta a skills protocolares` — passo cujo tema e ler SKILLs do plugin, nao substrato empirico — e **nao emitia edges `references`**, que e exatamente o que o `wave-reviewer` detecta. Falso-positivo mesmo lendo corretamente. Promovido a **secao `4.5` propria** no padrao canonico (lens-03 §4.5), com os edges. Ponteiro quebrado do `wave-reviewer` ("passo 4" -> "passo 4.5") corrigido.
- **`product-vision` sem cidadania canonica.** Unico membro da familia transversal sem entrada em `CANONICAL_TOPIC_REMAP`: o hook auto-derivava `product-vision` (hifen) enquanto o `/status` anunciava `product_vision` (underscore) — inconsistencia real de dados no grafo, quebrando a query por `node_index#canonical_topic` que o proprio `/status` prescreve. Remap + linha no `/canonize` adicionados.
- **Referencia cruzada quebrada no `/foresight`.** O agente `briefing-foresight` apontava para a secao `"Composicao com Harness, System Planes, Data Vision, DevOps e Security"` da skill — titulo que **nao existia** (o real era "...Harness, System Planes e Security"). Ambos os lados normalizados para **"Composicao com a Familia Transversal"**.

### Added
- **`/architecture-vision` 360 — a capacidade mais cara de produzir era a menos consumida.** Os unicos 2 hits de `architecture-vision` em toda a `agents/modeling/` eram do anexo `_stack-signals.md` no Stack Gate: **nenhuma lente lia o corpo** (raiz-indice + 6 partes: tese/topologia, territorios, forca de trabalho agentica, planes, fisiologia transversal, operacao/falhas). Agora: passo **`4.5`** nas 3 primarias (**Lente 22** Systems, **Lente 13** Orchestration, **Lente 21** Harness) + o **Architecture Gate le o corpo** como insumo nao-vinculante (espelhando o padrao do Stack Gate com `_stack-signals.md`) + finding `architecture_vision_canonical_not_consulted` (primarias `critical` / secundarias `high`) + **`architecture_vision_fidelity_gap`** (`high`, ack) no `impl-reviewer` §3.5 — antes o `impl-executor` mandava ler a visao e **nada verificava**.
  - **Peculiaridade canonizada:** a architecture-vision e `non_binding_upstream` — **precedencia INVERTIDA** em relacao a politica normal de `core/` (onde o `core/` prevalece). Ela e insumo qualificado, nunca decisao: a lente formaliza/refina o papel ubiquo, e **ADR de gate que diverge prevalece**. Os findings cobram a **consulta** (e, na implementacao, a **divergencia silenciosa**), nunca a obediencia cega ao upstream.
- **4 lentes secundarias de maior valor wiradas** com o passo `4.5` (escopo restrito ao dominio pertinente, severidade `high`): **Lente 28** (Privacy) <- `core/data-vision/` (classes de dado, `ai-data-provenance`, `data-retention-tiering-intent`, `lineage-provenance-scope` — DPIA/consentimento/RTBF dependem de saber que dado existe e de onde veio); **Lente 11** (Events) <- `core/data-vision/` (`product-signal-strategy`, `data-contract-posture` — o evento de dominio E o sinal de produto); **Lente 17** (Observability) <- `core/devops/` **e** `core/security/` (gates de pipeline + spans de audit — duas secoes, `4.5` e `4.5.1`, porque cada substrato tem primaria, fronteira e finding proprios); **Lente 19** (Cost) <- `core/devops/` (o custo e funcao da plataforma/ambientes decididos). As demais secundarias ficam cobertas pela severidade `high` sem passo dedicado. **Nota:** as matrizes Domain x Lente das skills protocolares (`data-vision-domains` §8, `devops-delivery-domains` §8, `security-domains` §8) **ja declaravam** esses consumidores — o gap nunca foi de doutrina, foi de **wiring do agente**; elas sao a work-list pronta para as ~16 secundarias restantes.
- **`/readiness` — soft findings `harness_not_materialized` + `system_planes_not_materialized`** (`medium`, nao-bloqueantes). Os dois primeiros elos da cadeia `/harness -> /system-planes -> /data-vision -> /devops -> /security` eram os unicos sem recomendacao — projeto com agentes IA e sem `core/harness/` passava em silencio. A nota da cadeia (que declarava os 5 mas so sugeria 3) tambem foi corrigida.
- **`/foresight` propoe `/architecture-vision`.** A skill prometia; o agente `briefing-foresight` nao implementava (tabela de gatilhos com 5 linhas, arch-vision so aparecia como *insumo* de data-vision/devops). Gatilho novo: superficie de sistema/agentica **e** `core/product-vision/` materializado -> propor `/architecture-vision` antes da cadeia.

### Migration
- `migrations/v1.49.0-to-v1.50.0.md` — `complexity: low`, `auto_applicable: true`, `breaking_changes: false`. Aditiva/opt-in; nenhum artefato de projeto muda. **Mudanca de comportamento a registrar:** o rebaixamento `critical -> high` nas secundarias **reduz** o rigor de um finding que hoje e falso-positivo — projeto que suprimia o `critical` injusto passara a ver `high` legitimo nas 4 secundarias wiradas.

### Counts
- 86 agentes, 93 skills, 81 schemas (sem alteracao — release de wiring, nao de superficie nova).

## [1.49.0] - 2026-07-15

Release de **Front-end 360** — quatro workstreams que fecham o ciclo do grupo de Design ponta a ponta: o wireframe passa a carregar esqueleto estrutural, o Storybook deixa de ser ilha, as paginas de marketing ganham dial de expressao, e a geracao de imagem ganha workflow humano de tratamento + julgamento de colecao. Todos os itens sao aditivos/opt-in.

### Added
- **Intencao estrutural nos wireframes (`/wireframes`).** Cada secao ganha dois slots OPCIONAIS: `intencao-estrutural` (enum whitelisted fechado: modal, retratil, tooltip, tabs, stepper, wizard, drawer, accordion, disclosure, lista, tabela, formulario, paginacao, busca-filtro, breadcrumb, toast-area, inline-edit) e `componentizacao` (`primitivo | composto`). Doutrina canonica: **"o wireframe declara intencao estrutural; a lente formaliza, valida ou substitui com justificativa"** — a intencao e NAO-VINCULANTE. O wireframe passa a ser cego a **estetica**, nao a **estrutura**; tokens continuam fora (cegueira estetica preservada). Vocabulario de motion (carousel/slider/marquee/scroll/hover) fica FORA do whitelist. O sweep bloqueante vira **slot-scoped** (extrai e valida os slots estruturais contra o enum, depois grepa o resto) — sem isso `accordion` dispararia falso-positivo pela substring `cor`. CREATE: 2 anti-padroes (`A intencao vinculante`, `A estetica contrabandeada via estrutura`) + invariante 7 no schema.
- **Triagem da intencao estrutural nas Lentes 6/7.** `lens-06-ui-macro` e `lens-07-components` decidem `validated | substituted` por secao e registram `structural_intent_triage: [{page_id, secao, declared, outcome, justification}]` em `decisions[]`. Substituir sem justificativa e drift (`wireframe_structural_intent_untriaged`, `high`).
- **Storybook 360 — a ilha deixou de existir.** (1) **Stack Gate** surfa a decisao quando ha **web client** (default recomendado: adotar; operador pode recusar) e registra `storybook: adopted | declined` + racional no ADR de design tooling — nunca ausencia; e este ADR que `/storybook` grepa e que roteia a co-producao. (2) **Co-producao no `/implement`**: `impl-executor` §2.5 escreve a `.stories` **junto com** cada componente (story-per-component), consumindo element keys + tokens por secao + estados L3 da `core/art-direction/` canonizada (mesma doutrina do passo 5.5 do `/storybook`). (3) **Component-first assembly**: paginas montam a partir do catalogo; re-implementar ad-hoc componente ja catalogado e violacao. (4) `impl-frontend` ganha a secao de co-producao (resolve adocao, monta o pacote, entrega o catalogo, sinaliza o que a pagina deve consumir).
- **Dial de expressao para paginas de marketing (`expression_level`).** Campo novo por pagina: `restrained | balanced | authorial`, decidido no **gate L0** junto com o paradigma (interface mantem `brand_presence`). O default deriva da posicao da marca no espectro de expressividade (DESIGN_TAXONOMY §2) mas e **proposta apresentada no gate, nunca gravada silenciosamente** — preserva a doutrina "projetado, nunca default". Governa o L3: `authorial` libera o repertorio pleno (pinned/scrubbed, webgl, preloader), `balanced` reveals + um momento-assinatura, `restrained` reveals/micro apenas. Permite home autoral e paginas legais sobrias no MESMO projeto. CREATE: DESIGN_TAXONOMY **§5d** + invariante 9 no schema de art-direction.
- **Workflow humano de tratamento de assets.** (1) **`asset_spec` por slot de imagem** na art-direction (L2): `element_key`, `format` (webp/png/mp4), `transparency_required`, `target_dimensions`, `video_intent` (`none | still_to_video`). (2) **Manifest `_asset-treatments.md`** (NOVO template + NOVO schema `asset-treatments-schema.md`): fila human-in-the-loop com uma entrada por asset — `treatment_kind` (background_removal | video_conversion | compositing | rename_only | other), `instruction`, `target_filename`, `status` (pending | done | waived). (3) **Re-verificacao pos-tratamento** pelo `brand-asset-producer`: metadata do arquivo (canal alpha no header PNG/webp — **vision nao ve alpha**) + vision (bordas limpas, sem halo), so entao `pending -> done`. (4) **Passada de harmonia de colecao**: apos o batch, o agente ve o CONJUNTO com vision e julga harmonia cross-asset (universo, textura, luz, grao); outliers voltam ao loop.
- **`--background transparent|opaque|auto` no `hooks/generate_image.py`.** Cobre o recorte que o gerador CONSEGUE fazer (exige `--format png|webp`; jpeg nao tem canal alpha). O que ele nao faz (video, compositing, borda suja) continua indo para o manifest humano.

### Changed
- **Correcao de provider: a geracao de imagem e via OpenRouter, nao OpenAI.** `hooks/generate_image.py` migrado — endpoint `https://openrouter.ai/api/v1/images`, chave `OPENROUTER_API_KEY` (era `OPENAI_API_KEY`), `--model` recebe slug do OpenRouter (`openai/gpt-image-1`, `google/gemini-2.5-flash-image`, `black-forest-labs/flux.2-pro`, `bytedance-seed/seedream-4.5`). Prosa corrigida em `image-prompt-craft`, `brand-assets`, `brand-asset-producer`, template + schema do sidecar. A doutrina permanece intacta: **o prompt e autoria do agente; o OpenRouter SO gera; o julgamento com vision e do agente** (implementadores nunca fazem vision QA).
- **Fechado o gap de consumo dos substratos de Design na modelagem.** As lentes da Onda 5 declaravam consumir `core/wireframes/` e `core/art-direction/` nos schemas, mas **nao liam de fato** — consumo documentario apenas. `lens-05-experience`, `lens-06-ui-macro`, `lens-07-components`, `lens-29-content` e `lens-31-surfaces` ganham o passo **§4.5** (graph-first via `node_index` + `pointed_from_briefing: true`, leitura como pre-decisao, edges `references`, no-op quando ausente), espelhando o padrao do `lens-03-data` §4.5. Novos findings no `wave-reviewer` §5.12 + `wave-review-schema`: **`wireframes_canonical_not_consulted`** e **`art_direction_canonical_not_consulted`** (`critical`).
- **`impl-reviewer` §3.11 (novo):** `storybook_coverage_gap` (`high`, ack — componente tocado sem story co-produzida/atualizada) e `storybook_catalog_bypass` (`high`, ack — pagina re-implementa ad-hoc componente ja catalogado). Ambos no-op quando o ADR registra `declined` ou esta ausente; `catalog_bypass` nao dispara em greenfield (a regra e "nao re-implementar o JA catalogado", nao "so usar catalogados"). O dial de expressao e o `asset_spec` **dobram no `art_direction_fidelity_gap` existente** — sem finding novo.
- **`/storybook` reposicionado como backfill/auditoria do catalogo.** A rota primaria de producao de story passa a ser a co-producao no `/implement`. O passo 4 distingue **tres** estados do ADR: `adopted` (segue), `declined` (para, respeita a decisao do operador e aponta `/feature` rota Stack), ausente (legado — mensagem atual). Idempotente: nao regera story existente e atual.
- **`impl-frontend` le o manifest antes de entregar assets** (so o STATUS, sem vision — a doutrina de que implementador nao faz vision QA e preservada): asset `pending` nao e entregue ao executor. `impl-orchestrator` principio 4, `task-schema` regra 7, `skills/implement`, `skills/review`, `DESIGN_PORTAL/README.md` (matriz de consumo + consumidores secundarios) e `DESIGN_TAXONOMY` §9 atualizados.

### Migration
- `migrations/v1.48.0-to-v1.49.0.md` — `complexity: low`, `auto_applicable: true`, `breaking_changes: false`. Aditiva/opt-in: campos novos sao opcionais e artefatos pre-v1.49.0 continuam validos; rotas e findings so disparam com ADR `adopted` / substratos canonizados. **Acao requerida apenas para quem gera imagem:** reexportar a chave como `OPENROUTER_API_KEY` (era `OPENAI_API_KEY`). Passos opcionais: re-rodar `/wireframes` e `/art-direction refresh` para ganhar os campos novos.

### Counts
- 86 agentes, 93 skills, 81 schemas (+1: asset-treatments-schema).

## [1.48.0] - 2026-07-14

Release de **fechamento 360** — uma capacidade nova de qualidade do briefing + retificacoes de arquitetura que deixam o plugin "redondo". Todos os itens sao aditivos/opt-in.

### Added
- **`/deepen` — Briefing Depth Auditor.** Terceira capacidade de QUALIDADE do briefing (irma de `/foresight` e `/radar`; NAO e posture designer transversal, NAO materializa `core/`). Audita o que JA existe no briefing (+ substratos `core/` canonizados) e encontra o que esta **opaco/sub-detalhado** — jornadas nao narradas, regras vagas, pipelines sem estagios, atores sem fronteira, edge cases silenciosos dentro de fluxos declarados, e sobretudo **decisoes de produto implicitamente abertas** ("X ou Y?") mais baratas de decidir agora (human-gate) do que descobrir abertas na modelagem. Classifica a opacidade em **10 Opacity Classes**; produz um mapa de opacidade + decision cards com **hard human-gate nos P0 de produto**; escreve o detalhamento via `briefing-ingest`; **defere eixos de modelagem ao DAG** (`deferred_axes[]`) sem pre-emptar a lente. Modos `scan` (read-only) e `resolve` (default). CREATE: `skills/deepen/SKILL.md`, `skills/deepen-opacity-classes/SKILL.md` (protocolar), `agents/briefing/briefing-deepen.md` (`color: orange`). Finding soft `briefing_depth_gaps_open` (medium) via `/readiness` + `briefing-radar` §4.7. Momento canonico: apos a familia transversal, antes de `/readiness`; passada `scan` cedo tambem legitima. **Litmus vs `/foresight`:** expansao adiciona o que NAO existe; deepening detalha o que EXISTE.
- **Categoria W no `/plugin-coherence-check` (`--transversal-family-audit`).** Enforcement da **doutrina anti-ordinal**: findings `transversal_family_ordinal` (medium — "triade"/"Nth vertice"/"N capacidades transversais" em doc vivo) + `transversal_family_chain_drift` (high — cadeia `/harness -> ... -> /security` sem `/data-vision` E `/devops`). Grava a cadeia canonica como literal unico de comparacao; auto-mantida.

### Changed
- **Doutrina anti-ordinal da familia transversal.** Toda prosa viva deixou de carregar aridade/ordinal ("triade transversal", "terceiro/quarto/quinto vertice", "quatro capacidades transversais") e passou a usar a **cadeia ordenada nomeada** `/harness -> /system-planes -> /data-vision -> /devops -> /security` (ou "membro da familia transversal, apos /X antes de /Y"). ~20 pontos corrigidos em skills, agentes e `_core` (security/devops/data-vision skills + agentes, foresight, radar, product-vision, architecture-vision + writer, council, wave-reviewer, EMPIRICAL_PROTOCOL, PLAYBOOK secao-03/04). Ordinais driftavam a cada insercao de membro (o padrao historico security->devops->data-vision) — a cadeia nomeada nao.
- **Frontmatter de 4 agentes transversais normalizado.** `empirical-bootstrap`, `project-structure-curator`, `strategic-mapper`, `strategic-definer`: `name:` -> `identifier:` (chave canonica do schema Claude-source, per `manifests/frontmatter-transforms.json`) + `color:` (tabela de cores estendida: empirical-bootstrap cyan, curator blue, dag-derive blue) + `whenToUse`. Conformidade de projecao multi-provider.
- **`architecture-gate` deduplicado (P17 + dedup).** O embed de ~80KB das 14 camadas (que duplicava o conjunto coeso `cs-strategic-architectural-choices` ja fragmentado por P19 e fazia o proprio agente violar o limite P17 de 20k tokens) foi substituido por **leitura em runtime** via `/brain-query cohesive STRATEGIC_ARCHITECTURAL_CHOICES` — mesmo padrao P16 das 32 lentes com portais. O agente caiu de 96KB para 17KB; diff embed-vs-fragmentos confirmou zero drift (conteudo identico, so deixa de ser copiado). Tabela de referencia cruzada (AGENTS/PLAYBOOK secao-13) atualizada.
- **Higiene menor:** GUIDE §1.7.x reordenado para a ordem do pipeline (`data-vision` -> `devops` -> `security`; antes `security` vinha antes); `argument-hint` em `/council` e `/council-idea` (agora 100% das skills publicas tem hint). Fronteira vertical do `/foresight` redesenhada (aprofundamento do existente -> `/deepen`).

### Migration
- `migrations/v1.47.0-to-v1.48.0.md` — `complexity: low`, `auto_applicable: true`, `breaking_changes: false`. Aditiva/opt-in; retificacoes plugin-internas sem impacto em projeto materializado.

### Counts
- 86 agentes (+1 briefing-deepen), 93 skills (+2: deepen + deepen-opacity-classes), 80 schemas.

### Future work
- `/observe` e `/next` re-apontadas como candidatas futuras. Divida conhecida registrada: chunking de `_core/PLUGIN_BRIEFING/parts/05-operacao-e-meta.md` (126KB) — release dedicada.

## [1.47.0] - 2026-07-14

Release de **auditoria 360** — quatro melhorias cirurgicas que deixam o plugin "redondo" e robusto ponta a ponta, sem alterar contratos existentes. Todos os itens sao aditivos/opt-in; os findings novos so disparam com substratos canonizados/superficies presentes.

### Added
- **Launch Readiness — `/readiness launch`.** Novo escopo consultivo de **go-live**: agrega, via grafo + metadata + artefatos existentes, as **7 dimensoes de prontidao de producao** — DoD agregado (`launch_dod_incomplete`), seguranca zero-P0 (`launch_security_p0_open`), DevOps ladder + rollback (`launch_devops_ladder_pending`), eval thresholds (`launch_eval_threshold_breach`), QA smoke (`launch_smoke_missing`), reviews sem critical (`launch_reviews_open`), bug-log limpo (`launch_bugs_open`). Findings `critical` bloqueiam por default com override registrado; dimensao nao-aplicavel e marcada `not_applicable`. Read-only — afere prontidao, nao aplica deploy. `/status` sugere `/readiness launch` quando a implementacao se aproxima do fim.
- **api-contract-protocol — `skills/api-contract-protocol/SKILL.md`** (protocolar interna `non_user_invocable`). A **ponte de implementacao** entre o contrato modelado (Lente 12) e o codigo testado/versionado: consumer-driven contract testing (CDC), mock-from-spec, sandbox parity, versionamento SemVer + deprecation com janela de coexistencia (expand-contract). Fronteira: Lente 12 MODELA o contrato; `core/devops/` `ci-quality-gates` o gateia no CI; este protocolo e o *como* de implementar/testar/versionar.

### Changed
- **Enforcement a11y + web vitals (`frontend_nfr_fidelity_gap`).** `impl-reviewer` **§3.9** verifica acessibilidade (WCAG: roles/foco/teclado/contraste AA/reduced-motion) e web vitals (LCP/CLS/INP quando budget declarado) na superficie de UI contra o eixo WCAG modelado (Lentes 5/7) + `core/art-direction/`. `impl-frontend` §5 enriquecido; `animation-implementation-protocol` ganha vocabulario Web Vitals nos budgets; `templates/core/art-direction-page.md` + `art-direction-method` ganham a **baseline de a11y** por secao (L2) como parte do resultado inegociavel. NAO abre eixo de DAG — e enforcement dos eixos WCAG existentes.
- **Fidelidade de contrato de API (`contract_fidelity_gap`).** `impl-reviewer` **§3.10** + wiring em `impl-backend` (enrichment), `impl-executor` (rota + protocolos de producao) e `skills/implement`+`skills/review`. Dispara em fronteira de API com `contract_enforcement: required` sem contract test, mock divergente do spec, ou breaking sem MAJOR bump + janela de coexistencia.
- **`/status` — familia transversal completa.** O passo 7.0.5 ganha um bloco "Familia transversal (briefing)" que exibe o estado (ausente|materializado|enriquecido|canonizado|n/a) de product-vision/architecture-vision/harness/system-planes/data-vision/devops/security, espelhando a linha do grupo de Design.
- **Higiene de docs + simetrias.** GUIDE ganha secoes §1.7.x faltantes (`/product-vision`, `/architecture-vision`, grupo de Design) — familia renumerada contigua. AGENTS Natureza: removida mencao "lente condicional LangChain/LangGraph" (overlay removido em v1.43.0); transversal `11 -> 12 agentes` (+ `dag-derive`). `security-domains` §9.1 alinhada a estrutura **FLAT** real (`core/security/{domain}.md`, nao `domains/{id}/`) + §11 `canonical_topic: security` (era `security_posture`). `argument-hint` em `/harness`, `/system-planes`, `/security` (so `/devops`+`/data-vision` tinham). Modo `refresh` idempotente em `/product-vision` e `/architecture-vision` (simetria com os 8 irmaos).

### Migration
- `migrations/v1.46.0-to-v1.47.0.md` — `complexity: low`, `auto_applicable: true`, `breaking_changes: false`. Aditiva/opt-in; findings novos so disparam com substratos canonizados/superficies presentes.

### Counts
- 85 agentes, 91 skills (+1: api-contract-protocol), 80 schemas.

### Future work
- `/observe` (telemetria de producao -> deltas de briefing/modelagem via evolving-router, human-gated) e `/next` (golden-path: proximo comando recomendado ao longo de todo o ciclo, generalizando `/design next`) registradas como candidatas futuras — NAO construidas.

## [1.46.0] - 2026-07-14

### Added
- **Data Vision — `/data-vision`, o 5o vertice da familia transversal (postura de dados & analytics na altitude do briefing).** Uma passada de **senior data & analytics architect** que sintetiza a arquitetura de dados de PRODUTO **antes** da modelagem, complementando (nunca duplicando) a Lente 3 (substrato fisico) e a Lente 26 (disciplina analitica), que modelam fundo depois.
  - Agente `agents/briefing/briefing-data-vision.md` (`color: cyan` — dados como fronteira semantica, espelha Wave 4 "boundary"). Consome `core/architecture-vision/` + `core/system-planes/` (planes ⑥/⑬) + `core/harness/` (Memory) como fronteiras. Roda **apos** system-planes, **antes** de `/devops`.
  - Skill de comando `skills/data-vision/SKILL.md` (modos list/enrich/`--domain=`/refresh; pre-gate leve **V1-V3 nao-bloqueante** — postura analitica, separacao OLTP/OLAP, ambicao data-as-product).
  - Skill protocolar `skills/data-vision-domains/SKILL.md` — os **11 Data Domains** applicability-gated (data-plane-topology, product-signal-strategy, data-product-catalog, data-contract-posture, data-quality-doctrine, lineage-provenance-scope, experimentation-readiness, analytical-activation-loop, data-retention-tiering-intent, ai-data-provenance, cross-surface-data-consistency) + frameworks globais + escalas + anti-padroes + doutrina foresight-gap-nao-silenciado + matriz Domain x Lente. **Sem production-protocol proprio** — as Lentes 3/26 ja carregam a doutrina concreta (dbt, medallion, ODCS, tracking plans); o impl-side usa fidelity-gap.
  - `schemas/core/data-vision-artifact-schema.md` (`data_vision_doc_kind` + `domain_id` dos 11 + regra do `_boundary-map.md` obrigatorio em enrich).
  - Templates `templates/core/`: `data-vision-readme.md`, `data-vision-domain.md`, `data-vision-posture-decisions.md` (V1-V3), `data-vision-boundary-map.md` (o mapa de donos — o contrato de fronteira que impede duplicacao de lens-03/26/11, harness Memory, planes ⑥⑬, devops D11, security D1/D11, lens-19/21/28).

### Changed
- **Familia transversal agora tem 5 vertices — ordem canonica `/harness -> /system-planes -> /data-vision -> /devops -> /security -> /readiness`.** `briefing-foresight` + `skills/foresight/` detectam superficie de dados (analytics/eventos/experimentacao/warehouse/IA com corpora) e propoem `/data-vision` apos system-planes. Diagramas de pipeline em `skills/devops/` + `skills/security/` estendidos.
- **Consumo canonico (modelagem):** `lens-03-data` (§4.5, dominios de substrato) e `lens-26-analytics` (§4.5, dominios analiticos) consomem `core/data-vision/` canonizado; ignorar = finding `data_vision_canonical_not_consulted`. `wave-reviewer` + `schemas/quality/wave-review-schema.md` catalogam o finding.
- **Impl-side (ciclo 360, sem flag nova):** consumo dirigido por topico canonizado (`data_vision`) + superficie de dados tocada. `impl-orchestrator` (rota empirica de dados), `impl-backend` (enrichment de superficie de dados), `impl-executor` (§1.5 rota empirica + `core/data-vision/{domain}.md` + `_boundary-map.md`), `impl-reviewer` (**§3.8 + finding `data_vision_fidelity_gap`** high; PII em evento/corpus = bloqueio via `security_fidelity_gap`). `skills/implement/` + `skills/review/` documentam a rota + fidelity.
- **Insumo opcional cruzado:** `briefing-devops` consome `core/data-vision/` (dominio `data-retention-tiering-intent` — intencao vs mecanica D11); `briefing-security` consome as classes de dado + `ai-data-provenance`/`product-signal-strategy`/`data-retention-tiering-intent` (requisito de protecao/RTBF em D1/D11).
- **Wiring:** `hooks/brain_reverse_link_hook.py` remap `"data-vision" -> "data_vision"`; `skills/canonize/` (canonizacao especifica de `core/data-vision/`); `skills/readiness/` (soft finding `data_vision_not_materialized` medium, nao-bloqueante).

### Migration
- `migrations/v1.45.0-to-v1.46.0.md` — `complexity: low`, `auto_applicable: true`, `breaking_changes: false`. Aditiva/opt-in; rotas e findings so disparam quando `core/data-vision/` canonizado. Passo opcional: `/data-vision enrich` em projetos com superficie de dados.

### Counts
- 85 agentes (+1 briefing-data-vision), 90 skills (+2: data-vision + data-vision-domains), 80 schemas (+1: data-vision-artifact-schema).

## [1.45.0] - 2026-07-13

### Added
- **Security 360 — `/security` completa o ciclo briefing -> modelagem -> implementacao.** O lado briefing ja existia (12 Security Domains, threat model, OWASP, foresight); esta release traz a capacidade a paridade com harness/system-planes/devops adicionando o lado producao + implementacao.
  - Skill protocolar de producao `skills/security-production-protocol/` (conjunto coeso P19 de 5 partes, `non_user_invocable`) — a **ponte de controles concretos**: authn/sessao, headers/CSP, rate-limit/sandbox, secrets/supply-chain, observabilidade de seguranca. Fronteira canonica com `devops-production-protocol`: security possui os REQUISITOS de hardening, devops a MECANICA.
  - `templates/core/security-posture-decisions.md` — 4o doc global opcional (registro do pre-gate leve S1-S3).

### Changed
- **`briefing-security`:** consome `core/architecture-vision/` + `core/devops/` como insumos (passada adversarial sobre o desenho de entrega); **pre-gate leve S1-S3** (jurisdicoes/regimes, authn, apetite de risco — nao-bloqueante, "captura nao pergunta"); **stack-aware** (tabela de deteccao tech->dominios + secao "Stack bindings" por dominio); consome `security-production-protocol` para densidade acionavel. Posicao no pipeline: **por ultimo** (`/harness -> /system-planes -> /devops -> /security`).
- **Impl-side (ciclo 360):** `impl-backend` (enrichment de security em superficie sensivel), `impl-executor` (§1.5 rota empirica + `core/security/`), `impl-orchestrator` (rota empirica de seguranca — dirigida por topico canonizado + superficie tocada, sem flag nova), `impl-reviewer` (**§3.7 + finding `security_fidelity_gap`** high; segredo hardcoded e cross-tenant leak = bloqueio). `skills/implement/` + `skills/review/` documentam a rota + fidelity (back-fill de `devops_fidelity_gap` no review SKILL).
- **Compliance folding (NAO existe `/compliance`):** `security-domains` §2.11 Domain 11 turbinado (regimes setoriais HIPAA/PCI-DSS/SOC2/ISO-27001, DSR flows, evidencia auditavel, data residency) + §3.4 `_posture-decisions` + §9.4 impl-side + racional do folding em §1. `lens-20-governance` ganha passo condicional 4.7 de consumo de `privacy-compliance.md` + `_posture-decisions.md` (lar de modelagem da conformidade).
- `schemas/core/security-artifact-schema.md`: `security_doc_kind` += `posture_decisions`; 5o doc global na estrutura.
- `skills/security/SKILL.md`: description/pre-condicoes (apos /devops)/pos-condicoes (4o doc)/referencias. `_core/`: PLAYBOOK secao-04 (briefing-security 360) + secao-09 (impl-backend Context7 para literais de controle). GUIDE §1.7.3 (secao 360).

### Migration
- `migrations/v1.44.0-to-v1.45.0.md` — `complexity: low`, `auto_applicable: true`, `breaking_changes: false`. Aditiva/opt-in; rotas e findings so disparam quando `core/security/` canonizado. Passo opcional: `/security refresh` em projetos existentes.

### Counts
- 84 agentes, 88 skills, 79 schemas (+1 skill vs 1.44.0; sem novo agente/schema).

### Future work
- `/data-vision` (postura de dados & analytics pre-modelagem, seguindo o padrao do 4o vertice) identificada como candidata transversal futura — NAO construida; validar o padrao com /devops + /security 360 antes de estender a familia.

## [1.44.0] - 2026-07-13

### Added
- **DevOps & Delivery Architect (`/devops`) — quarta capacidade transversal opt-in.** Postura de **senior platform & delivery engineer** que desenha a postura de entrega do projeto (infra, automacao, CI/CD, ambientes, GitOps, tooling, padronizacao, governanca) antes da modelagem, embrulhando o que architecture-vision + harness + system-planes ja destilaram. Serve qualquer arquetipo de plataforma (cloud primitives / PaaS / hibrido / container platform).
  - Skill casca `skills/devops/SKILL.md` com **pre-gate humano D1-D5 de postura de plataforma** (D1 arquetipo — OBRIGATORIA, bloqueia enrich; D2 ambientes; D3 postura de entrega; D4 IaC/GitOps; D5 operacao). Modos `list` / `enrich` / `enrich --domain=<id>` / `refresh`.
  - Skill protocolar `skills/devops-delivery-domains/SKILL.md` — **12 DevOps Delivery Domains** applicability-gated + invariantes de entrega (build-once-promote-many, zero ClickOps, OIDC, rollback-first, environment parity) + escalas P0/P1/P2 + anti-padroes + foresight prompts + doutrina foresight-gap-nao-silenciado.
  - Skill protocolar de producao `skills/devops-production-protocol/` (conjunto coeso P19 de 5 partes, `non_user_invocable`) — a **ponte de literais concretos** (shapes de GitHub Actions, Terraform/OpenTofu, OIDC, ArgoCD/Flux; sintaxe via Context7 + AWS MCPs em runtime). Referencia `system-planes-production-protocol` parte 05 para a semantica de deploy runtime, nunca duplica.
  - Agente `agents/briefing/briefing-devops.md` (`color: yellow`) — escritor de `core/devops/`.
  - `schemas/core/devops-artifact-schema.md` + `templates/core/devops-{readme,domain,platform-signals,pre-gate}.md`.
- **impl-devops (DevOps Engineer) — executor de entrega na implementacao.** Agente `agents/implementing/impl-devops.md` (`color: yellow`), **paralelo** ao `impl-executor` (TDD) e ao `impl-eval-executor` (EDD), acionado pela flag `devops_required: true`. Materializa IaC/workflows/config/runbooks em `{slug}-app/`, valida via **validation-gate ladder** (fmt/lint -> validate -> plan/dry-run -> policy) — **NUNCA aplica em infra real** (apply human-gated fora do agente). Sequencia canonica TDD -> EDD -> DevOps.

### Changed
- **Pipeline transversal agora tem 4 vertices:** `/harness -> /system-planes -> /devops -> /security`. `/security` roda por ultimo (passada adversarial sobre o desenho de entrega).
- `hooks/brain_reverse_link_hook.py`: `CANONICAL_TOPIC_REMAP` +`devops -> devops_architecture`.
- `skills/canonize/SKILL.md`: novo `canonical_topic: devops_architecture` (tabela + secao de canonizacao + finding `devops_canonical_not_consulted` critical nas Lentes 23/25; `_platform-signals.md` vira sinal do Stack Gate).
- `schemas/sdd/task-schema.md` + `slice-spec-schema.md`: flag `devops_required` + `devops_task_details`/`devops_outline`; regra 10 estendida (3a estrategia de validacao) + regras 13-14 (task_details obrigatorio; sequencia TDD->EDD->DevOps, inversao = `delivery_sequence_violation`).
- `agents/implementing/impl-orchestrator.md` (deteccao do 3o flag + sequencia + rota empirica de entrega), `impl-reviewer.md` (§3.6 + finding `devops_fidelity_gap` high; segredo literal e apply real = bloqueio), `impl-executor.md` (fronteira com a rota de entrega).
- `agents/modeling/wave-7/lens-23-platform.md` + `lens-25-release.md`: passo 4.5 de consumo de `core/devops/` canonizado. `wave-reviewer` + `wave-review-schema`: finding `devops_canonical_not_consulted` no catalogo `canonical_core_consumption`.
- `agents/modeling/gate-stack/stack-gate.md`: consome `core/devops/_platform-signals.md`; **nova semantica `signal_class`** unificada aos dois anexos transversais — `operator_selected` vira sugestao primaria/recomendacao default do gate (so diverge por contrariedade explicita do operador), `mentioned` e entrada ponderada. `templates/core/architecture-vision-stack-signals.md`: +coluna `signal_class` (aditivo).
- `skills/readiness/SKILL.md` (soft finding `devops_architecture_not_materialized` medium), `skills/foresight/SKILL.md` + `agents/briefing/briefing-foresight.md` (composicao 4-passos), `skills/security/SKILL.md`/`harness`/`system-planes` (posicao no pipeline).
- `_core/`: `CORE_FOLDER_PROTOCOL.md` (pasta fixa `core/devops/`), `EMPIRICAL_PROTOCOL.md` (topic `devops_architecture`), `PLUGIN_BRIEFING/parts/05` (release clause), `ARCHITECTURAL_PLAYBOOK/secoes/` 02/04/09/10. `templates/project-root-claude-md.md` (`/devops` no Fluxo de Trabalho). README + GUIDE (nova secao + representacao das pipelines).

### Migration
- `migrations/v1.43.3-to-v1.44.0.md` — `complexity: low`, `auto_applicable: true`, `rollback_supported: true`, `breaking_changes: false`. Capacidade opt-in pura; `devops_required` default `false` preserva tasks existentes; consumo pelas lentes condicional a canonizacao.

### Counts
- 84 agentes, 87 skills, 79 schemas (+2 agentes, +3 skills, +1 schema, +4 templates vs 1.43.3; reconcilia drift de contagem pre-existente nos docs).

## [1.43.3] - 2026-07-13

### Fixed
- **2 bugs de resolucao de path nos hooks (`hooks/brain_reverse_link_hook.py` + `hooks/brain_drift_check_hook.py`).** Ambos casavam `core/`/`-brain/` em QUALQUER posicao do path, sem distinguir "estou num projeto" de "estou dentro da arvore do proprio plugin dimmy-dev" — que pode morar sob o `core/` de um projeto (ex. `.../{repo}/core/.../dimmy-dev/`). **BUG 1 (corrupcao, bloqueante):** o hook PostToolUse injetava um header `core_artifact` espurio no topo de todo `.md` editado dentro da arvore do plugin (CHANGELOG/README/AGENTS/EVOLUTION/GUIDE/migrations). As gemeas `is_core_artifact`/`is_strategic_artifact` casavam `/core/`/`/_strategic/` por `.find()` cego, com o unico guard sendo `/_core/` (underscore). Novo helper `_is_inside_plugin` (via `.claude-plugin/plugin.json`/`marketplace.json` ancestral + `CLAUDE_PLUGIN_ROOT` fast-path) faz ambas pularem paths dentro de um plugin. **BUG 2 (ruido cross-project):** o hook Stop `brain_drift_check_hook.py` subia ate 7 niveis e, com o cwd na pasta do plugin, lia o `brain.db` do projeto-hospedeiro (via `-brain/` sibling), injetando alerta de `/brain-map rebuild` alheio a cada turno; `_find_brain_root` passa a fazer no-op ao achar o marcador de plugin subindo. **O guard so dispara com `.claude-plugin/` ANCESTRAL** — projetos dimmy reais nao tem isso acima do `core/`, entao `{projeto}/core/{tema}/` legitimo CONTINUA recebendo header (validado com fixtures: plugin nao recebe / projeto real recebe). So stdlib.

### Migration
- `migrations/v1.43.2-to-v1.43.3.md` — `chain_continuity_bump` (bump-only, `affects_materialized_projects: false`). O fix e nos hooks do plugin e nao muda schema/layout/frontmatter contract; a entrada preserva a cadeia continua do `/migrate-project` (per `_core/BUMP_PROTOCOL.md` D14).

### Counts
- 82 agentes, 84 skills, 78 schemas (inalterado vs 1.43.2).

## [1.43.2] - 2026-07-12

### Fixed
- **`hooks/brain_rebuild.py` — fix de falso-positivos de resolucao no motor deterministico do `/brain-map rebuild`.** O motor re-derivava o grafo marcando como `broken` centenas de edges cujos alvos EXISTEM, porque nao resolvia duas caracteristicas canonicas do dimmy-dev. **BUG A — `core/` sibling (~439 falso-broken):** `glob_brain_artifacts` so varria o Brain root, mas o `core/` e SIBLING do Brain (`{repo-root}/core/`), alvo dos edges `empirical_anchor` (e `source`/`data_ref` via `../core/…`). Nova `glob_core_artifacts` indexa os `core/*.md` REFERENCIADOS (referenced-only, per `CORE_FOLDER_PROTOCOL.md`) com `is_core=1`; `normalize_path_anchor` passa a colapsar `../` no prefixo. **BUG B — referencia-por-node-id (~119 falso-broken):** anchors que citam o node-id bare em vez do path (ex. `covers` via `spec_ref: "slice-spec-f0-foundation"`) agora resolvem via indice reverso `id → current_path` (namespaced + bare, drop-on-collision); complementarmente (a) o parser inline `_nested_list` deixou de engolir `"] # comentario` no ultimo elemento de listas `[…]`, e (b) `build_section_index` indexa os ids-de-bloco de spec (`bdd_scenarios`/`invariants`/`slos`) no formato `{prefix}-{id}` para que o `target_section` dos `covers` (ex. `#scenario-F4-BDD-9`) resolva. **Resultado empirico (projeto materializado real): broken 590 → 32** — os 32 restantes sao referencias mortas REAIS (arquivos/secoes que nao existem mais no grafo) que o fluxo LLM mascarava, NAO falso-positivos do motor. +103/-6 linhas em 1 arquivo; so stdlib; idempotente (2º run sem mudancas); `--self-check` verde; o fix do TAB de v1.43.1 permanece.

### Migration
- `migrations/v1.43.1-to-v1.43.2.md` — `chain_continuity_bump` (bump-only, `affects_materialized_projects: false`). O fix e interno ao motor de rebuild e nao muda schema/layout/frontmatter contract; a entrada preserva a cadeia continua do `/migrate-project` (per `_core/BUMP_PROTOCOL.md` D14). Projetos ganham o grafo deterministico corrigido no proximo `/brain-map rebuild` (opcional, sob human-gate).

### Counts
- 82 agentes, 84 skills, 78 schemas (inalterado vs 1.43.1).

## [1.43.1] - 2026-07-12

### Fixed
- **`hooks/brain_rebuild.py` — `yaml_scalar` agora quota escalares com TAB literal (fechamento do quoting do emissor determinista).** O emissor YAML hand-rolled do motor de `/brain-map rebuild` (stdlib-only, formato deterministico) e um allowlist de casos conhecidos, nao um quoter YAML completo. Um TAB literal (`\t`) no meio de um valor escapava do gate `needs_quote` e era emitido cru — o scanner YAML rejeita TAB fora de aspas, quebrando `index.yaml`/`edges.yaml`. Fix cirurgico de 2 linhas no unico choke-point de serializacao (`yaml_scalar`, ~55 call-sites, cobre `index.yaml` + `edges.yaml`): (1) `"\t" in s` adicionado ao `needs_quote`; (2) `.replace("\t", "\\t")` adicionado a cadeia de escaping (o TAB vira a sequencia de escape `\t` dentro das aspas, nunca literal). Fecha o ultimo gap residual de quoting apos os 2 bugs de v1.43.0 (`canonical_description: 'totals:'` nos nodes `reviews:*` + valores terminando em `:` nao quotados). Preventivo: o caso nao se materializava em grafos reais existentes; endurecido para nunca materializar. Zero mudanca de formato deterministico, zero dependencia nova, zero impacto observavel nos rebuilds validos. Validado: unit roundtrip `yaml.safe_load` (TAB meio/inicio/fim/multiplo/misto + regressao dos casos preexistentes) + `rebuild --apply --self-check` (exit 0) contra copia real de um Brain materializado.

### Migration
- `migrations/v1.43.0-to-v1.43.1.md` — `chain_continuity_bump` (bump-only, `affects_materialized_projects: false`). O patch e interno ao emissor YAML do motor de rebuild e nao afeta schema, layout nem frontmatter contract de projetos materializados; a entrada existe apenas para preservar a cadeia continua do `/migrate-project` (per `_core/BUMP_PROTOCOL.md` D14) — a migracao nao muta nenhum substrato.

### Counts
- 82 agentes, 84 skills, 78 schemas (inalterado vs 1.43.0).

## [1.43.0] - 2026-07-12

### Added
- **Architecture Vision — capacidade transversal opt-in pre-briefing (`/architecture-vision`).** Par arquitetural do Product Vision (v1.37.0). A partir de `core/product-vision/` materializado, o agente `architecture-vision-writer` (`color: orange`) escreve a **visao arquitetural que cobre a visao de produto** — cruza as **9 Harness Dimensions** com os **14 Integration Planes**, organiza por **bounded context** com linguagem ubiqua (glossario Blocos 4/5/6), e descreve a forca de trabalho agentica (agentes nomeados, especificacao de system prompt, tools por contrato, handoffs, loops) e o tecido de infraestrutura (agent orchestrator vs automation orchestrator, workers, event backbone, cache, tenancy) no nivel de **papel ubiquo, sem congelar stack**. Barra de qualidade: o **teste do arquiteto-implementador**.
  - Triade: skill casca `skills/architecture-vision/SKILL.md` (pre-gate humano de 5 decisoes estruturais — topologia de orquestracao, espinha de execucao, autoridade/HITL, postura de raciocinio, memoria inter-sessoes — + captura de sinais de stack) + agente `agents/briefing/architecture-vision-writer.md` + skill de metodologia `skills/architecture-vision-narrative/SKILL.md` (`non_user_invocable` — 5 fases, 6 portais, 10 leis incl. LEI DURA de neutralizacao de stack, 10 vinhetas, verificacao mecanica com grep bloqueante de stack leakage).
  - Materializa `core/architecture-vision/` (forma flat: raiz-indice + 6 partes numeradas com §§ continuas + anexo `_stack-signals.md`). `canonical_topic: architecture_vision` dedicado: schema `schemas/core/architecture-vision-artifact-schema.md`, templates `templates/core/architecture-vision-{root,part,stack-signals}.md`, hook `brain_reverse_link_hook.py` remapeia `architecture-vision/` -> `architecture_vision`.
  - **Camada nao-vinculante upstream** (`non_binding_upstream: true`): narra com conviccao mas NUNCA congela decisao — os gates (Architecture, Stack) sao os pontos de congelamento. O anexo `_stack-signals.md` (`binding_status: non_binding_signal`) alimenta o Stack Gate como sinal. Nao-rivalidade: `/harness` e `/system-planes` leem a visao como insumo upstream (novo passo graph-first) e cortam fino por cima (drift-flag no preview, nunca sobrescrita silenciosa).
- **Dois protocolos de producao (skills protocolares `non_user_invocable`, fragmentadas P19).** `skills/harness-production-protocol/` (interior do agente — loop agentico, montagem/compressao de contexto, guardrails entrada/saida, retries com backoff+jitter, fallbacks multi-provedor, idempotencia, caching, memoria, checkpointers, LLMOps, streaming, saida estruturada, least privilege, rate limiting, defesa em profundidade contra prompt injection; 5 partes) e `skills/system-planes-production-protocol/` (fronteiras — filas duraveis/workers/sagas/DLQ/backpressure/outbox, event backbone/schema registry/versionamento/CDC, cache/tenancy/secrets, edge/rate-limiting/webhooks/timeouts, deploy/observabilidade cross-plane; 5 partes). Agnosticos de framework (nomes concretos via Context7 em runtime), sem exemplos de codigo. Consumidos pelo `architecture-vision-writer` e pela camada de implementacao.

### Changed
- **Wiring da capability na pipeline:** `/canonize` (topic `architecture_vision` + secao de canonizacao dedicada + finding `architecture_vision_canonical_not_consulted` critical), `/readiness` (recomendacao soft `architecture_vision_not_materialized` medium), `/foresight` + `briefing-foresight` (propoe apos product-vision, antes da trinca harness/system-planes/security), `/product-vision` (sugere `/architecture-vision` como etapa seguinte), `gate-stack` (consulta `_stack-signals.md` como sinal nao-vinculante), `briefing-harness` + `briefing-system-planes` (leem `core/architecture-vision/` como insumo upstream com drift-flag). Docs `_core`: `CORE_FOLDER_PROTOCOL`, `EMPIRICAL_PROTOCOL` (canonical_topic dedicado), `PLUGIN_BRIEFING/parts/05`, `ARCHITECTURAL_PLAYBOOK/secoes/02` e `04`. Template `templates/project-root-claude-md.md` (## Fluxo de Trabalho).
- **Enriquecimento da camada de implementacao (contrato de fidelidade harness/planes).** Espelhando o precedente de art-direction (v1.41.0): `impl-executor` (novo passo condicional na Rota 1 — le `core/harness/`, `core/system-planes/`, `core/architecture-vision/` + protocolos de producao quando a task toca componente agentico/infra); `impl-backend` (enriquecimento inclui `core/system-planes/`); `impl-reviewer` (novos findings `harness_fidelity_gap` e `system_planes_fidelity_gap`, severidade high); `impl-eval-executor` (referencia `harness-production-protocol`); `impl-orchestrator` (wiring da deteccao). Skills `/implement` e `/review` documentam a rota empirica condicional. A stack decidida no Stack Gate nunca e contradita — os protocolos orientam o *como*.

### Removed
- **Overlay condicional LangChain/LangGraph.** Com a camada arquitetural upstream cobrindo o desenho macro e os protocolos de producao agnosticos cobrindo as praticas, o overlay ficou orfao: removidos a skill `skills/langchain-langgraph-practices/` (indice + 6 partes), o template `templates/core/harness-langchain-langgraph.md`, o refinamento de Portal `_core/MODELING_PORTAL/stack-refinements/langchain-langgraph/lens-21-harness/`, o gate `--stack-lens` do `/harness` (fase 8.1b/8.8 do `briefing-harness`, modo da skill), o `file_kind: harness_langchain_langgraph_overlay` + campos `stack_lens`/`stack_lens_status` do `harness-agent-schema`, o passo 4.6.10 da Lente 21 e o Step 2.3 do `phase-2-orchestrator`. O tree generico `stack-refinements/` + `_templates/` foi preservado (infra reutilizavel). A stack agentic concreta chega pelo Stack Gate + Context7 em runtime. Mencoes incidentais de LangGraph/LangChain como exemplo de stack binding em catalogos genericos permanecem.

### Migration
- `migrations/v1.42.0-to-v1.43.0.md` — capability aditiva (sem acao em projetos materializados); a remocao do overlay LC/LG deixa artefatos de projeto (`core/harness/_langchain-langgraph-lens.md` etc.) como verdade empirica historica (o plugin deixa de mante-los; cleanup opcional).

### Counts
- 82 agentes, 84 skills (+4 novas −1 removida), 78 schemas.

## [1.42.0] - 2026-07-11

### Minor — Interface & Dashboard Direction + texto do wireframe (linguagem primaria + autonomia do diretor)

Estende o grupo transversal de Design (Brand & Front-end, v1.41.0) para cobrir a **superficie de interface** — dashboard, app-screens, auth — alem da superficie de marketing. Um produto tem duas superficies do mesmo todo: o front-end de marketing performa (drama, persuasao) e a interface serve (calma, funcao), mas ambas carregam a MESMA marca; o que muda e o ritmo e o volume, nunca a identidade. Tambem torna o texto do wireframe texto real na linguagem primaria e da ao art-director autonomia para adaptar a forma desse texto. Extensoes opt-in; nenhum projeto materializado muda; nenhum agente/skill/schema novo (contagens 81/81/77 inalteradas).

#### Added

- **`_core/DESIGN_PORTAL/interface-archetypes/`** (6 arquetipos de shell de interface + `_index.md`): `sidebar-shell`, `top-nav-shell`, `focus-shell`, `data-dense-console`, `card-canvas`, e `login-threshold` (o limiar auth entre marketing e interface). Cada um cobre as regioes do shell (namespaces de element key `sidebar.*`/`canvas.*`/`table.*`/...), a densidade, e os ESTADOS como cidadaos de primeira classe (empty/loading/error). Mesma anatomia-lente e descriptor-index das familias existentes.
- **2 arquetipos de motion de interface** (`motion-archetypes/` vai a 11): `interface-micro-feedback` (hover/press/focus, toasts, feedback de acao — calmo, assinado sutilmente) e `panel-state-transitions` (skeleton/loading, expansao/colapso de sidebar/drawer/modal, troca de canvas sem recarga). Degradacao reduced-motion obrigatoria.

#### Changed

- **`_core/DESIGN_PORTAL/core/DESIGN_TAXONOMY.md`:** nova secao 5b (superficies de marketing vs interface — duas superficies, a mesma marca, ritmos distintos; login como limiar), nova secao 5c (espectro `brand presence`: quiet/subtle/expressive — o quanto da marca transparece na interface, projetado da substancia, subtle por padrao), secao 7 estendida (regioes de shell como namespaces de element key).
- **`skills/art-direction-method/SKILL.md`:** L0 bifurca por superficie (page-paradigms para marketing / interface-archetypes + brand presence para interface; login-threshold para auth); L2 e L3 ganham o tratamento de interface (decupagem por regiao + estados; motion funcional calmo); referencias de inspiracao estendidas a prints/HTML de dashboard (arquetipo de shell, nunca copia); **nova subsecao "O texto serve a arte"** — o diretor adapta a FORMA do texto do wireframe (encurtar, reformular) para caber na direcao, mantendo a MENSAGEM fiel ao phrasebook; o texto final vive no page doc.
- **`skills/wireframe-method/SKILL.md`:** o texto (headline/corpo/cta) passa a ser **texto real na linguagem primaria** do produto (`product_locales.primary`, Nivel 3), materializando o phrasebook — objeto de primeira classe adaptavel downstream; telas de interface decupam por regiao de shell.
- **`skills/product-defense-method/SKILL.md`:** `02-copy-foundations.md` (phrasebook = copy candidata) passa a ser escrito na linguagem primaria do produto (Nivel 3); `01-defense-core.md` (argumentacao interna) permanece Nivel 2.
- **Schemas/templates:** `art-direction-artifact-schema` (+`surface_kind`, `brand_presence`, texto final por element key, decupagem de interface), `wireframe-artifact-schema` (+invariante de texto na linguagem primaria + regioes de shell), `product-defense-artifact-schema` (idioma do phrasebook); templates `art-direction-page`/`art-direction-readme`/`wireframe-page`/`product-defense-readme` atualizados.
- **Agentes/skills/impl:** `art-director` e `wireframe-extractor` (agentes) + `/art-direction` e `/wireframes` (skills) mencionam superficies de interface + texto na linguagem primaria; `impl-frontend` passa a usar o **texto final da art-direction** (a fonte da copy final; o wireframe e origem/fallback) e a entregar regioes de shell + estados + brand presence ao executor.
- **`_core/CLAUDE.md`:** DESIGN_PORTAL agora com 6 familias.

#### Migration

- `migrations/v1.41.0-to-v1.42.0.md` (**chain_continuity_bump**): extensoes opt-in; a mudanca de idioma do wireframe/phrasebook afeta so materializacoes NOVAS. Nenhum projeto materializado muda.

## [1.41.0] - 2026-07-11

### Minor — Grupo transversal de Design (Brand & Front-end)

Um grupo de capacidades transversais opt-in, pos-briefing e pre-modelagem, que produz branding e front-end de alto nivel a partir do briefing — mesmo com modelos modestos — via mini-pipelines em estagios com human-gates + catalogos de arquetipos-lente + a barra de escrita do Product Vision. Duas doutrinas governam tudo: **conceito precede selecao** (o carater antes da fonte/hex; a selecao supre o conceito aprovado) e **arquetipo e lente, nunca estencil** (a lente da a gramatica, a substancia do briefing da o conteudo — dois projetos na mesma lente divergem, garantido por varreduras mecanicas anti-template). Capabilities opt-in; nenhum projeto materializado muda.

#### Added

- **`_core/DESIGN_PORTAL/`** — doutrina compartilhada: `README.md` + `core/DESIGN_TAXONOMY.md` (espectros de expressividade, disciplina de tokens DTCG, gramatica de element keys, vocabulario capability-level de motion) + `core/LENS_APPLICATION_PROTOCOL.md` (o metodo arquetipo-como-lente + as garantias anti-template + o protocolo de referencias de inspiracao) + **5 familias de arquetipos-lente com descriptor-index** (34 arquetipos): `brand-archetypes/` (8), `logo-archetypes/` (7), `page-paradigms/` (5), `motion-archetypes/` (9), `imagery-archetypes/` (5). Cada familia tem um `_index.md` de descritores semanticos — o agente casa <= 3 arquetipos por descricao antes de carregar o corpo (leitura seletiva).
- **5 agentes** (`agents/briefing/`): `product-defense-writer` (cyan), `brand-designer` (magenta), `wireframe-extractor` (yellow), `art-director` (magenta), `brand-asset-producer` (green).
- **6 skills publicas:** `/product-defense`, `/brand`, `/wireframes`, `/art-direction`, `/brand-assets`, `/design` (orquestrador guarda-chuva: status/next/run, roteia sem duplicar).
- **7 skills de metodo/protocolar** (`non_user_invocable`): `product-defense-method`, `brand-method` (a mini-pipeline B0-B6), `wireframe-method`, `art-direction-method` (camadas L0-L4), `image-prompt-craft` (prompt de direcao de arte + QA com vision), `animation-implementation-protocol` e `shader-implementation-protocol` (tecnicos, stack-aware, resolvem literais de API em runtime — a ponte entre a art direction narrativa e o codigo).
- **5 schemas core** (`schemas/core/`): product-defense-artifact, brand-artifact, wireframe-artifact, art-direction-artifact, brand-asset-sidecar. **Templates** correspondentes em `templates/core/`.
- **`hooks/generate_image.py`** — geracao de imagem via API da OpenAI, Python stdlib-only (urllib). Chave SO via `OPENAI_API_KEY` (nunca em disco/log/flag/sidecar; mensagem de auth sanitizada). Modelo obrigatorio (sem default que apodrece). Salva o binario + o agente escreve um sidecar `.md` de proveniencia (prompt verbatim, params, veredito de QA). Exit codes por classe de erro (auth/rate-limit/API/rede).

#### Changed (integracao com implementacao + registros)

- **`hooks/brain_reverse_link_hook.py`:** `CANONICAL_TOPIC_REMAP` += `product-defense`->`product_defense`, `brand`->`brand_identity`, `art-direction`->`art_direction` (`wireframes` == canonico).
- **`skills/canonize/SKILL.md`:** tabela de canonical_topics += 4 linhas + subsecao de canonization do grupo de Design.
- **`agents/transversal/claude-md-generator.md`:** filtro da Secao 6.1 += os 4 topics + 4 diretivas (a de `art_direction` carrega o contrato de fidelidade).
- **`agents/implementing/impl-frontend.md`:** novo Principio de fidelidade + secao "Substratos de Design Canonizados e Contrato de Fidelidade" (resolve o page doc de art-direction, entrega element keys + tokens por secao + resultado inegociavel ao executor). **`impl-orchestrator.md`:** contrato de acionamento obrigatorio do impl-frontend em tasks de frontend. **`impl-reviewer.md`:** finding `art_direction_fidelity_gap`.
- **`skills/storybook/SKILL.md`:** tie-in — stories organizadas por element keys + tokens por secao quando `art_direction` canonizada.
- **`skills/foresight/SKILL.md`:** composicao soft — briefing com superficie de front-end sugere a sequencia do grupo. **`skills/readiness/SKILL.md`:** finding `design_direction_not_materialized` severidade **info** (mais suave que a de seguranca — estetica e opt-in). **`skills/status/SKILL.md`:** linha "Design Group" na fase briefing.
- **`_core/EMPIRICAL_PROTOCOL.md`** + **`_core/CORE_FOLDER_PROTOCOL.md`:** registram os 4 canonical_topics dedicados do grupo (pastas fixas + schemas + agentes materializadores).
- **`manifests/components.json`/`modules.json`:** contagens 81 agentes / 81 skills / 77 schemas.

#### Migration

- `migrations/v1.40.0-to-v1.41.0.md` (**chain_continuity_bump**): capabilities opt-in; as mudancas de hook/canonize/claude-md-generator sao plugin-side. Nenhum projeto materializado muda — apenas projetos que rodarem as novas capabilities ganham as pastas `core/{product-defense,brand,wireframes,art-direction}/`.

## [1.40.0] - 2026-07-11

### Minor — Inicializacao deterministica de projeto (`hooks/render_init.py`)

O `/init` deixa de escrever arquivos a mao. Antes, o agente `project-init` materializava metadata.yaml (substituicao manual de placeholders), AGENTS.md raiz e do Brain, briefing.md, bug-log.md e os seeds do `_graph/` por prosa executada pelo LLM — LLMs mais fracas degradavam esses arquivos (AGENTS.md so com cabecalho, YAML seeds malformados, placeholders sobreviventes). Agora TODOS os arquivos de init saem de um render deterministico stdlib-only, byte-identico independente do modelo que opera a sessao. Replica o padrao `derive_dag.py`/`brain_rebuild.py` (script deterministico + agente orquestrador fino).

#### Added

- **`hooks/render_init.py`** (script Python stdlib-only, zero dependencia): modos `render --input <payload.json> --project-root <dir> [--apply]` (dry-run por default) e `check` (byte-compare, exit 0/3). Renderiza o manifest completo de init: arvore de dirs + .gitkeep, `metadata.yaml` (blocos `product_locales`/`applications` EMITIDOS por emissor de forma fixa quando capturados ou REMOVIDOS integralmente quando adiados — preserva o bloqueio downstream canonico), AGENTS.md raiz + do Brain (+ symlinks `CLAUDE.md` via rotina INV-3; copy-mode INV-6 com marker quando a sondagem de symlink falha, resolvendo `substrate_filename_mode` automaticamente), `briefing.md` e `bug-log.md` (a partir dos templates existentes — que o fluxo manual nunca usava), `.gitignore`/`.gitattributes` do Brain (verbatim), `.gitignore` do root, `core/README.md`, seeds `_graph/edges.yaml`/`index.yaml`/`.session-heartbeat.yaml` e `brain.db` vazio (DDL de `schemas/_graph/sqlite-schema.md`; fallback gracioso para o `/brain-map rebuild`). Auto-verificacao pos-render: sweep de placeholders sobreviventes (com whitelists documentadas), checagem de symlink/marker, asserts estruturais do metadata. Idempotente e nao-destrutivo: arquivo existente NUNCA e sobrescrito; divergencia vira finding.
- **`schemas/project/init-payload-schema.md`**: contrato do payload JSON efemero (`{repo-root}/.dimmy-init-payload.json`, gitignored, apagado pos-render) que o agente monta a partir da entrevista.
- **Templates novos:** `templates/brain/brain-agents-md.md` (mapa inicial do Brain — antes escrito a mao), `templates/project-root.gitignore` (extraido do bloco inline do agente), `templates/brain/graph-edges.yaml` + `graph-index.yaml` + `session-heartbeat.yaml` (seeds do `_graph/` — antes escritos a mao de blocos citados em prosa).

#### Changed

- **`agents/transversal/project-init.md`** (436 -> 271 linhas): a entrevista (§1) permanece integral; novo passo 1.9 monta o payload e invoca `render_init.py render --apply` + `check` (exit 0 obrigatorio); os procedimentos manuais de materializacao (§2-§7) colapsam numa secao de referencia — o manifest no script e a fonte da verdade. Novo Principio 5 (Deterministico) + regra: **NUNCA escrever a mao arquivo coberto pelo manifest do render** (anti-padrao operacional).
- **`skills/init/SKILL.md`**: passos de materializacao referenciam o render deterministico; UX do `/init` identica.
- **`templates/brain/metadata.yaml`**: ganha `substrate_filename_mode: {substrate-filename-mode}` (o agente gravava um campo que o template nao declarava), `expansion_strategy` placeholder-izado e comentario documentando o contrato de bloco estrutural.
- **`templates/project-root-claude-md.md`**: marcador de versao hardcoded `v1.20.0` vira `{plugin_version}` (lido de `VERSION` pelo render); contagem "31 lentes" removida (contagens em template apodrecem).
- **`templates/brain/briefing.md`**: header normalizado para `{project-slug}` (consistencia de dialeto).
- **`manifests/components.json`**: contagens descritivas corrigidas (76 agentes / 68 skills / 72 schemas — estavam em 73/61/69) e descricao dos hooks canonicos inclui `render_init.py` + `brain_rebuild.py` + `derive_dag.py`.

#### Migration

- `migrations/v1.39.0-to-v1.40.0.md` (**chain_continuity_bump**): nenhum projeto materializado muda — o render deterministico afeta apenas inits NOVOS. Projetos existentes apenas bumpam `plugin_version`.

## [1.39.0] - 2026-07-10

### Minor — Descoberta de capacidades no Codex (`prompts/`) e no Antigravity (skills com `name:` + agentes flat)

Resolve a nao-descoberta de capacidades em dois providers. As correcoes de skills espelham o plugin irmao `global-plugins` (v2.3.1 + v2.3.2); a correcao de agentes flat foi identificada testando o AGY CLI real (`agy plugin validate`) e aplicada PRIMEIRO na fonte canonica `global-plugins` (o gerador dos plugins multi-provider) e entao espelhada aqui. Sem estas correcoes, no dimmy-dev: as skills invocaveis nao apareciam no menu `/` do Codex; as skills ficavam escondidas no Antigravity (sem `name:`); e 69 dos 76 agentes eram silenciosamente descartados pelo AGY CLI (que so le agentes flat). Aditiva; a projecao de Claude e OpenCode e byte-identica a antes (ambos leem a arvore nested de agentes sem problema).

#### Fixed

- **Codex: skills invocaveis agora aparecem no menu `/` (`prompts/`).** O Codex varre `~/.codex/prompts/<name>.md` para o menu `/` — superficie SEPARADA de `skills/`. O dimmy-dev nao tem pasta `commands/` (toda invocacao e uma skill), entao projetava so `.codex/skills/` e nunca gerava `prompts/`. O adapter do Codex (`engine/providers/codex-home.js`) ganhou o handler `skillsAsSkillsAndPrompts`: mantem `.codex/skills/<name>/SKILL.md` (corpo model-visible via `defaultCopy`) E emite `.codex/prompts/<name>.md` para cada skill INVOCAVEL (pula as `non_user_invocable`), com frontmatter reduzido a name+description + Prompt Defense. 57 skills invocaveis passam a aparecer no `/`. O gerador `codex:agents-md` (`engine/builder.js`) reflete a mudanca no texto do indice.
- **Antigravity: skills sem `name:` deixam de ficar escondidas.** O Antigravity (AGY CLI) exige `name:` no frontmatter de cada skill; sem ele, agrupa como `<plugin>:SKILL` e esconde a maioria. 51 das 57 skills invocaveis do dimmy-dev nao carregavam `name:`. `engine/frontmatter.js` (`rewriteEntries`) passa a injetar `name: <nome-da-pasta>` quando falta (so para antigravity; idempotente); `engine/executor.js` deriva o `defaultName` via novo helper `skillNameFromSource` e o passa ao adapter so quando o target e antigravity.
- **Antigravity: os 76 agentes agora aparecem (agentes flat).** O AGY CLI descobre apenas `agents/<name>.md` no nivel raiz do bundle e descarta silenciosamente agentes nested — os agentes canonicos do dimmy-dev sao nested (`agents/<fase>/<agente>.md`, ate `agents/modeling/wave-N/<lente>.md`), entao o AGY carregava so 7 dos 76 (confirmado com `agy plugin validate`: 7 -> 76 apos a correcao). O adapter do Antigravity (`engine/providers/antigravity-home.js`) troca `agents: defaultCopy` pelo handler `agentsFlat`, que projeta cada agente como `.antigravity/agents/<basename>.md`; o gerador `antigravity:plugin-json` (`engine/builder.js`) lista os mesmos paths flat em `agents[]`. Basenames sao unicos entre os 76 agentes (colisao e barrada pelo guard de compliance). Codex (agentes viram tabelas `[agents.<name>]` no config.toml) e OpenCode (le a arvore nested nativamente) NAO sao afetados.
- **Idempotencia da reprojecao do Codex.** `scripts/project-dimmy.mjs` inclui `prompts` no pre-wipe do `.codex` (so do `.codex`), evitando prompts orfaos de skills renomeadas/removidas ou que viraram `non_user_invocable`.

#### Added

- **Guards de compliance `projection-drift` para o Antigravity** (`engine/compliance.js` `checkProjectionDrift`): (1) falha quando um `.antigravity/skills/*/SKILL.md` projetado nao carrega `name:`; (2) falha quando um agente em `.antigravity/agents/` esta nested (AGY so le flat) ou quando dois agentes colidem no mesmo basename ao achatar. Como o dimmy-dev nao tem suite de testes, estes guards sao a rede contra regressao dos bugs corrigidos acima.

#### Migration

- Nenhuma migracao de projeto materializado. Mudanca 100% plugin-side de projecao (bump-target E15). Instalacoes existentes do dimmy-dev no Codex/Antigravity devem ser reprojetadas/reinstaladas (`node scripts/project-dimmy.mjs --apply` + reinstalar) para que `.codex/prompts/`, o `name:` das skills e os agentes flat do Antigravity passem a existir. **Nota de instalacao no AGY CLI:** a instalacao correta e `agy plugin import <raiz-do-plugin>` (formato Claude) — copiar a pasta `.antigravity/` NAO registra o plugin nesta versao da CLI.

## [1.38.0] - 2026-07-10

### Minor — Núcleo determinístico do `/brain-map rebuild` (`hooks/brain_rebuild.py`)

Extrai o grunt work mecânico do `brain-map` para um **script stdlib determinístico** — replicando o padrão canônico `hooks/derive_dag.py` ↔ agente `dag-derive` (script faz o trabalho, agente só julga e faz o human-gate). Resolve o defeito de complexidade relatado: o rebuild era **executado por um agente LLM no loop** (~450 linhas de algoritmo em prosa, dezenas de tool-calls sequenciais com latência de inferência entre cada), fazendo 1 linha de mudança (`status: pending → done`) custar 10-16 min. A camada de dados já era incremental desde v1.34.0 (SHA-256 no `.db`); o que faltava era a **execução determinística** — a recomendação nº 3 do audit ("extrair o núcleo para um script"). Agora o rebuild é 1 invocação (~segundos). Aditiva; o `.db`/YAML/AGENTS.md gerados seguem o mesmo schema (1.3) — é mudança de *gerador*, não de *dados*.

#### Added

- **Script `hooks/brain_rebuild.py`** — núcleo determinístico stdlib-only (`sqlite3`+`hashlib`+`re`+`glob`+`os`+`json`, sem PyYAML — frontmatter por regex de vocabulário fechado). Faz os passos mecânicos do rebuild: varredura incremental SHA-256 (`{unchanged,changed,new,missing}`), extração de edges por discovery-kind (`sources`/`consumers`, `anchor_refs.*`, `spec_anchors.{invariants,slos,bdd_scenarios}`, `manual_edges`, `canonical_adr_invalidated`, inline-links de seção de referência, P19 `cohesive_index`/`cohesive_fragment`, `provenance.consults_canonical`), resolução de `node_id = {phase}:{id}` + rename + `previous_paths[]` FIFO(5) + **auto-migração de âncoras** (rename não gera falso `broken`), `edge.id` estável (§5 normalização), status valid/stale/broken (seção via `section_index` O(1); `phase2_reprocessing`; `consults_canonical` nunca stale-by-mtime), `bidirectional_pair`, UPSERT no `brain.db` (todas as tabelas + `snapshots` + contadores por VIEW), projeção enxuta de `edges.yaml`/`index.yaml` (emitter hand-rolled diff-stable) e `AGENTS.md` (árvore sem história), `stale_history` persistente, transições delta, contadores derivados em `metadata.yaml#sdd_progress`. **`_strategic/` sempre excluído** (v1.24.0+).
- **Modos** (espelham `derive_dag.py`): `rebuild` (dry-report + three-way diff + exit 2 no gate), `rebuild --apply` (comita `.db` temp → `brain.db` via `os.replace` atômico + YAMLs + AGENTS.md + symlink + `sdd_progress`), `check` (dry-run read-only, exit 2 se drift), **`rebuild --status-only <task-path>`** (fast-path done-flip: 1 invocação sem gate; guard recusa se qualquer outro arquivo mudou), `--self-check` (relê a projeção YAML e afirma == `.db`).
- **Contrato "no reverse writes" preservado:** o script gera `.md → .db → yaml`, nunca escreve na fonte `.md`. Back-fill de `consumers[]` e auto-correção P19 são **emitidos como worklist** no report JSON — o agente aplica os edits cirúrgicos após o human-gate.

#### Changed

- **`agents/transversal/brain-map.md`** — encolhido de 864 → ~430 linhas. A seção `rebuild` (~450 linhas de algoritmo em prosa) foi substituída por "rode o script, revise o report JSON, aplique o resíduo, invoque o curator" + o schema do report JSON. Doutrina (no-reverse-writes, graph-first, session-heartbeat), modos `check`/`reverse-link-only`/`auto-fix` e contrato do curator preservados. Tabela de modos atualizada + novo modo `rebuild --status-only`.
- **`skills/brain-map/SKILL.md`** — instruções apontam para o script; `argument-hint` ganha `--status-only`; removida a menção pré-v1.34.0 de mover snapshot para `_graph/history/`.

#### Migration

- **`migrations/v1.37.0-to-v1.38.0.md`** (`affects_materialized_projects: true`, `complexity: moderate`) — o primeiro `/brain-map rebuild` pós-upgrade re-normaliza a formatação de `edges.yaml`/`index.yaml` (emitter determinístico vs saída histórica do LLM). Os ~50 consumidores graph-first leem semanticamente (sem quebra); o diff no git é cosmético e deve ser commitado. Rollback: reverter o commit (o `.db` é sempre reconstruível dos `.md`).

## [1.37.0] - 2026-07-09

### Minor — Product Vision: capacidade transversal opt-in pré-briefing

Adiciona **Product Vision** (`/product-vision`), capacidade transversal opt-in recomendada como **primeira etapa** de um projeto — **antes** do `briefing-ingest`. A partir de um briefing bruto (texto livre, transcrição de áudio, anotações soltas, documento fraco de outra IA para superar), materializa um **documento de visão de produto ponta a ponta** — narrativo, assertivo, autocontido, escrito para um desenvolvedor técnico sem repertório de domínio, com toda decisão de produto tomada e narrada como fato. Aditiva e backward-compatible; `affects_materialized_projects: false` (`chain_continuity_bump`).

#### Added

- **Skill `/product-vision`** (`skills/product-vision/SKILL.md`) — casca fina orquestradora: captura as decisões de dono (mercado/plataforma/autonomia/risco/idioma) via **human-gate**, aciona o agente `product-vision-writer` passando explicitamente o output path `core/product-vision/`, e ao final sugere destilar no briefing via `/canonize core/product-vision/` (ou `/ingest --from-core`). `public_invocable`.
- **Agente `product-vision-writer`** (`agents/briefing/product-vision-writer.md`, `color: orange`) — arquiteto de produto sênior que carrega a metodologia, minera o briefing (camada explícita + entrelinhas + restrições reais → tese honesta), projeta a linguagem ubíqua, esqueleta pelas 20 dimensões, escreve o documento em passadas e roda a verificação mecânica + editorial (o **teste do desenvolvedor**). Conteúdo validado, íntegro.
- **Skill protocolar `product-vision-narrative`** (`skills/product-vision-narrative/SKILL.md`, `non_user_invocable`) — a metodologia (5 fases minerar→nomear→esqueletar→escrever→verificar + 8 leis de estilo + varredura de cobertura de 20 dimensões + peças obrigatórias + anti-padrões + protocolo de verificação), lida em runtime pelo agente. Conteúdo validado, íntegro.
- **Modelo freeform** (como council): materializa em `core/product-vision/` (pasta de nome fixo) como arquivo único, fragmentando por P17/P19 se ultrapassar 20k tokens; header canônico `core_artifact` injetado pelo hook (sem entrada em `CANONICAL_TOPIC_REMAP`). **Sem** schema/template dedicados nem entrada em `EMPIRICAL_PROTOCOL.md`.

#### Documentation

- **README completado** — além de `/product-vision` + `product-vision-writer`, adiciona os agentes/skills que faltavam: `briefing-council` e `dag-derive` (tabela de agentes) e `/derive-dag` (tabela de skills). Contagens atualizadas (76 agentes, 68 skills); tabela de Fases (Briefing 9, Transversal 12); nota de prosa apresentando `/product-vision` como etapa opt-in pré-briefing. Sem tags de versão.
- Registro canônico: `AGENTS.md` (tabela de cores + estrutura + contagem + Natureza), `secao-06-skills-mapeamento.md`, `secao-03-estrutura-pastas-projeto.md`, `secao-10-versionamento.md`, `_core/PLUGIN_BRIEFING/parts/05-operacao-e-meta.md`.

## [1.36.0] - 2026-07-09

### Minor — Antigravity (AGY CLI) como quarto provider + Council no README

Adiciona **Google Antigravity (Antigravity CLI / AGY CLI)** como o quarto provider de pleno direito do dimmy-dev, com paridade de capacidade a Claude Code, OpenCode e Codex. Mudanca aditiva e backward-compatible: a projecao dos tres providers existentes e byte-identica a antes; o novo `.antigravity/` e um alvo de projecao adicional, opt-in por install. `affects_materialized_projects: false` (`chain_continuity_bump`).

#### Added

- **Provider `antigravity-home`.** Novo alvo de projecao para o bundle nativo da AGY CLI (instalado em `~/.gemini/antigravity-cli/plugins/<slug>/`): `plugin.json` de bundle (obrigatorio) + `skills/<name>/SKILL.md` + `agents/<fase>/<agente>.md` (aninhados, preservados) + `hooks.json`, com toda a infra nao-padrao isolada no bundle privado `_dimmy-dev/`. Como o Antigravity namespeia plugins nativamente (cada um em seu `plugins/<slug>/`), **nao ha owner-prefix** nas capabilities (diferente de OpenCode/Codex; igual ao Claude).
  - `adapters/registry.json` — entrada `antigravity-home` (target `antigravity`, root `.antigravity`, `stability: stable`).
  - `engine/providers/antigravity-home.js` (novo) — `planOperations` estilo `codex-home.js`: `agents`/`skills` via `defaultCopy` (subpath aninhado preservado) + `opScaffold` de `plugin.json`.
  - `engine/frontmatter.js` — target `antigravity`: mantem `name`+`description`, remapeia `identifier`->`name` (sem prefix), dropa `color`/`tools`/`model`/`argument-hint`/`allowed-tools`/`non_user_invocable`/`protocol_skill_role`.
  - `engine/builder.js` — generator `antigravity:plugin-json`: `name`/`version`/`description` de `.claude-plugin/plugin.json` + `agents[]` (paths reais aninhados) + `skills[]` (invocaveis, excluindo as protocolares non_user_invocable). Deterministico (ordenado, sem timestamp) para o drift-guard.
  - `engine/compliance.js` — `.antigravity/agents` no guard de model-drop; `engine/helpers.js` — `.antigravity` em `PLATFORM_SOURCE_PATH_OWNERS`.
  - `manifests/modules.json` — `"antigravity"` no `targets[]` dos 7 modulos de conteudo (agents, skills, schemas, hooks-canonical, templates, core-doctrine, migrations).
- **Adapters de provider.** `providers/antigravity/hooks.json` (PostToolUse + Stop, command apontando para o adapter no bundle) + `providers/antigravity/hooks/antigravity_hook_adapter.py` (casca fina, clone do padrao Codex — normaliza o evento de fim-de-sessao -> `SessionEnd` e delega ao hook canonico provider-agnostico). `adapters/providers/antigravity-home.md` (doc-contrato). Hook **best-effort** com degradacao graciosa: o suporte a command-hooks em bundle da AGY CLI e a superficie menos documentada dos quatro providers, entao os nomes de evento sao provisorios e, se o adapter nao disparar, degrada para latencia de freshness (heartbeat/staleness), nunca correcao.
- **Driver.** `scripts/project-dimmy.mjs` projeta e namespeia `.antigravity/`: bundle privado `_dimmy-dev/` (doutrina + schemas + templates + migrations + hooks + knowledge), strip das skills protocolares da raiz de `skills/`, hooks.json no root do bundle + scripts no `_dimmy-dev/hooks/`, provenance stamp.
- **Instalacao.** Nova secao `### Antigravity` no README + linha na matriz de paridade de hook em `providers/README.md`.

#### Documentation

- **Council no README.** `/council` e `/council-idea` (existentes desde v1.32.0) adicionados a subsecao `#### Briefing` da tabela de skills do README, no mesmo estilo das demais. (`/council-archetypes` permanece interno — non_user_invocable — e nao e listado.)
- Badge de providers, contagem (`Providers | 4`), prosa multi-provider e linha `**Natureza:**` do `AGENTS.md` atualizadas para incluir Antigravity.

## [1.35.1] - 2026-07-06

### Patch — fix da ordem da Lente 32 na Onda 8 + sweep de coerencia pos-auditoria (v1.34.0/v1.35.0)

Auditoria de conformidade das duas releases anteriores. Corrige um drift de ordem e limpa stragglers declarativos. Sem mudanca de comportamento arquitetural. `affects_materialized_projects: false` (`chain_continuity_bump`).

#### Fixed

- **Ordem da Lente 32 (Static Code Quality) na Onda 8** — o DAG gerava a Onda 8 como `32, 8, 18, 26, 30` (L32 primeiro), contradizendo **13 fontes canonicas** que declaram `8, 18, 26, 30, 32` (L32 ultimo) — incluindo a autoridade nomeada (`_core/MODELING_AND_STACK_PIPELINE.md`), o proprio `_core/DAG_DERIVATION_CONTRACT.md`, a tabela de ondas do `AGENTS.md`/`CLAUDE.md`, o playbook, o README e o CHANGELOG v1.26.0. Raiz: um `WAVE_ORDER[8]` hardcodado em `hooks/derive_dag.py` (introduzido na v1.35.0 para bater byte-a-byte com o DAG hand-maintained antigo, que tinha a L32 no inicio por artefato de hand-editing, sem racional). Fix: `WAVE_ORDER[8]` → `[8,18,26,30,32]` + `/derive-dag rebuild` (a L32 desce para o fim; diff cirurgico, so a Onda 8 reordena; `check` exit 0). Tambem: `phase-2-orchestrator` (Etapa 11 passa a listar a L32) e `lens-08-tests` (completeness check da Onda 8 inclui `lens-32-*`).
- **Sweep "sincronia bidirecional Portal↔DAG" → derivacao (v1.35.0 straggler)** — 30 `axis-cross.md` (nota `**Atualizacao:**`) + `_core/AGENTS.md` (row MODELING_PORTAL) + `secao-13-referencia-cruzada.md` ainda descreviam o DAG como bidirecionalmente sincronizado em voz ativa. Reescritos para refletir a derivacao (o `axis-cross.md` e a fonte; o DAG e `generate(Portal)` via `/derive-dag`).
- **`hooks/derive_dag.py` — col1 verbatim** — removido `.strip()` redundante (a celula ja vem trimada pelo split anterior) para o codigo honrar literalmente o contrato "col1 verbatim, sem strip".
- **Stragglers do v1.34.0 (doc)** — `GUIDE.md` secao "Grafo materializado" atualizada para o modelo SQLite (`brain.db` = fonte derivada; YAML = projecao read-only; incremental SHA-256; contadores derivados); `skills/brain-trend/SKILL.md` notas corrigidas (janela ilimitada via tabela `snapshots`, fim do cap de 10); `agents/transversal/brain-map.md` `current_canonical_schema_version` alinhado de `1.1` para `1.3` (o valor canonico v1.34.0 do `graph-snapshot-schema.md`).

#### Migration

- **`migrations/v1.35.0-to-v1.35.1.md`** (`chain_continuity_bump`, `affects_materialized_projects: false`, `auto_applicable: true`, `complexity: trivial`): bump-only. Os fixes vivem no `_core/`/`agents/`/`skills/`/`hooks/` do plugin (doutrina + tooling lidos em runtime); nenhum substrato materializado muda.

## [1.35.0] - 2026-07-06

### Minor — Derivacao total Portal → DAG (o DAG plano vira artefato 100% derivado; fim da 5a superficie de desync)

Fecha na raiz a **ultima superficie de desync do plugin** (Portal ↔ DAG). O `_core/DECISION_AXES_BY_LENS.md` (o DAG plano — a lista consolidada eixo-a-eixo das 32 lentes, ~1500 eixos, navegada pelo `decision-axes-gate` antes de cada onda) deixa de ser **espelhado a mao** dos `axis-cross.md` do Portal e passa a ser um artefato **100% DERIVADO** deles — gerado por um passo deterministico (`DAG = generate(Portal)`). Mesmo principio "no reverse writes" que v1.34.0 aplicou ao grafo SQLite: nao ha mais duas copias para divergir. **Escopo:** plugin-interno; doutrina lida em runtime; `affects_materialized_projects: false` (`chain_continuity_bump`). Contagens: **75 agentes, 66 skills**. Verificacao: **32/32 lentes derivam byte-identicas** (drift zero).

#### Added

- **Contrato de derivacao `_core/DAG_DERIVATION_CONTRACT.md`** (analogo de `schemas/_graph/sqlite-schema.md`) — declara a fonte da verdade (32 `axis-cross.md`), o contrato de parse (regra "tabela cujo header 1a-coluna e `Eixo`" — sobrevive a todas as variacoes de header + H3 sub-tabelas + ignora tabelas de arquetipos; col1 verbatim; coluna `Nota` opcional), o contrato de emit (bullet `- **nome:** opcoes[ — nota]`), o frame template (preambulo + nomes/ordem de onda + gates + blockquotes + trailers) e a verificacao (human-gated three-way diff).
- **Agente `dag-derive`** (`agents/transversal/dag-derive.md`) + **skill `/derive-dag`** (`skills/dag-derive/SKILL.md`) — deriva o DAG do Portal. Modos `rebuild` (deriva + human-gate no `dag_corrected_from_portal` antes de escrever) e `check` (dry-run read-only — afirma `DAG == generate(Portal)`).
- **Gerador `hooks/derive_dag.py`** — Python 3 stdlib, zero dependencia externa (frontmatter por regex, sem PyYAML). Deterministico e idempotente.

#### Changed

- **`_core/DECISION_AXES_BY_LENS.md` agora e GERADO** — o header declara "artefato DERIVADO (v1.35.0+) — NAO editar a mao". Espacamento inter-lente normalizado (o hand-editing tinha inconsistencias). Zero mudanca de conteudo de eixo.
- **Absorcao de conteudo DAG-only no Portal (Rota A — Portal vira fonte 100% completa):** coluna `Nota` adicionada na Lente 32 (prosa por-eixo) e na Lente 21 (explicacao dos 10 eixos v1.21.0+); **Lente 21 reordenada** (os 10 eixos `(v1.21.0+, fecha 9 dimensoes/EDD)` promovidos para logo apos `Postura LLM`, com `Dimensao fechada`/`Pilar EDD` absorvidos no nome do eixo); **Lente 8** corrigida (drift real `Testes de IA` → `Mocks para componentes estocasticos`); **Lente 24** higienizada (bold removido de 5 opcoes — o DAG nunca usou bold em opcao).
- **`_core/PROTOCOLO_SINCRONIA_BIDIRECIONAL_PORTAL_DAG.md` reescrito in-place** para **protocolo de derivacao** (`protocol_id` + path preservados como refs estaveis). Workflow bidirecional + sufixo `[PORTAL_SYNC_PENDING]` ABOLIDOS; workflow unico Portal→DAG (`/derive-dag rebuild`). Historico 3.0.0.
- **`/plugin-coherence-check` categoria O** narrada de deteccao-de-drift multi-sub-categoria para **verificacao unica** `dag_not_derived` (`high`, bloqueia bump) — roda `hooks/derive_dag.py check`. Roadmap v1.35.0 (que estava na propria categoria O) removido — esta e a sua realizacao.
- **`self-improve`** passa a editar **so o Portal** + `/derive-dag rebuild` (antes editava ambos os lados a mao). `decision-axes-gate` reframeado ("fonte unica" → "projecao derivada do Portal"; continua leitor puro do mesmo arquivo). Propagacao de "derivado" em `MODELING_AND_STACK_PIPELINE`, `secao-02` do PLAYBOOK, `taxonomy.template`, `decision-axes-gate-schema`, `_core/AGENTS.md`. Cleanup "31 lentes"→"32" nas refs vivas.

#### Migration

- **`migrations/v1.34.0-to-v1.35.0.md`** (`affects_materialized_projects: false`, `chain_continuity_bump`, `auto_applicable: true`, `complexity: trivial`): bump-only. O DAG vive no `_core/` do plugin, consumido read-only por projetos em runtime (path inalterado) — nenhum substrato materializado muda.

## [1.34.0] - 2026-07-06

### Minor — Grafo do Brain em SQLite (indice derivado) + fim do desync de contadores + git-ops endurecido

Migra o grafo materializado do Brain de arquivos YAML mantidos a mao para um **indice SQLite derivado dos `.md`** (`{slug}-brain/_graph/brain.db`, um por projeto, versionado no repo do projeto). Elimina o drift de contadores (fonte de desync ao longo da vida do projeto), enxuga a verbosidade (token) e torna o rebuild incremental — **sem** mudar os ~50 consumidores graph-first, que continuam lendo `edges.yaml`/`index.yaml` (agora projecoes read-only do `.db`). **AFETA projetos materializados** (`affects_materialized_projects: true`; migracao `v1.33.0-to-v1.34.0`).

#### Added

- **`brain.db` (SQLite) como fonte derivada do grafo** — `schemas/_graph/sqlite-schema.md` NOVO (DDL canonico: tabelas `files`/`nodes`/`edges`/`edge_stale_history`/`edge_empirical_meta`/`edge_consults_meta`/`edge_audit`/`cohesive_sets`/`snapshots`/`transitions`/`briefing_graph_drift` + VIEWs dos indices + calculo de status SQL). Fonte da verdade continua sendo os `.md`; o `.db` e SEMPRE reconstruivel (principio "no reverse writes"). `sqlite3` CLI ou Python stdlib — zero dependencia externa.
- **Rebuild incremental (SHA-256 por arquivo)** — o `brain-map` (passo 3.1) so re-parseia frontmatter dos arquivos com hash mudado (padrao memweave), em vez de reprocessar o Brain inteiro.
- **Contadores derivados + `counter_drift`** — `sdd_progress.{deliveries_spec,planned,implemented}` deixam de ser incrementados a mao (removido `+= 1` de `sdd-slice`/`sdd-planner`/`impl-orchestrator`); o `brain-map` os deriva do grafo (`SELECT count(*)`) e emite finding `counter_drift` no `check`. Impossivel divergir de si mesmo.
- **Detector `briefing_graph_drift`** — molde do `core_drift_index`, para a relacao briefing↔grafo (tabela + projecao no `index.yaml`; consumido por `gap-radar`/`/status`).
- **Regra OWNED de bump de `briefing.version`** — `briefing-ingest` (passo 6) + `/evolve-briefing` bumpam SemVer-por-magnitude (MAJOR pivot / MINOR conteudo novo / PATCH refinamento). Fecha a "versao orfa" que cegava o `core_drift_index`. Documentado em `schemas/briefing/briefing-schema.md`.
- **Hook `Stop`** (`hooks/brain_drift_check_hook.py`) — check READ-ONLY e barato ao fim do turno que ALERTA `counter_drift` + broken/stale e sugere `/brain-map rebuild`. NUNCA executa rebuild automatico (evita "pegar o cache da sessao"). No-op se o `.db` nao existe.
- **`.gitattributes` do Brain** (`templates/brain/.gitattributes`) — marca `brain.db` como binario gerado (diffs/merges sãos; resolucao de conflito = `/brain-map rebuild`).

#### Changed

- **`brain-map` (agente) reescrito para SQLite** — materializa o `.db`, projeta `edges.yaml`/`index.yaml` enxutos, e regenera `AGENTS.md` do Brain **sem historia append-only** (o maior ganho de token: a historia — deltas por iteracao, `★`, "DONE" — vai para a tabela `snapshots` do `.db` + git; chegava a ~50% de um AGENTS.md de ~281 KB). History migra de `_graph/history/*.yaml` para a tabela `snapshots` (janela ilimitada).
- **Skills de grafo para SQL** — `/brain-query` (cada query = 1 `SELECT`; `chronic-drift` virou JOIN trivial), `/brain-trend` (serie da tabela `snapshots`, sem cap de 10), `/brain-graph-export` (filtros → `WHERE`/CTE recursivo). Todas com fallback para os YAMLs projetados.
- **Snapshot enxuto** — `edge-schema.md`/`graph-snapshot-schema.md` (schema_version `1.3`): `raw_snippet`/`notes`/`stale_history` por edge saem do YAML (vivem no `.db`); `canonical_description` do `node_index` opcional; `edges_by_type_index` rico deixa de ser materializado no YAML.
- **git-ops endurecido (regra dura)** — o guardrail anti-credito-de-IA (P10) foi ampliado para barrar, alem de `Co-Authored-By:` de IA, tambem footers `Claude-Session:`/de sessao, "Generated with [Claude Code]" e assinaturas terminais de ferramenta de IA. O committer virou **trava dura** = `metadata.yaml#git_author` com parse YAML robusto (Python stdlib) + fail-closed (o operador nao precisa mais solicitar manualmente). Sincronizado em `commit`/`pr`/`push` + doutrina P10 (PLUGIN_BRIEFING + PLAYBOOK).
- **Lazy dos diagramas Mermaid write-only** — `core/harness/_agents-graph.md` e o diagrama de `core/system-planes/_planes-map.md` so materializam sob pedido explicito (`--with-diagram`); nao geram por rotina (eram write-only, nenhum agente le de volta).
- **Portal↔DAG:** `/plugin-coherence-check` categoria O) vira **gate** (drift `high` bloqueia bump). Derivacao total do DAG a partir do Portal marcada como roadmap v1.35.0.

#### Migration

- **`migrations/v1.33.0-to-v1.34.0.md`** (`affects_materialized_projects: true`, `complexity: complex`, `auto_applicable: false`): gera o `.db` do frontmatter atual, re-projeta YAML enxuto, enxuga o `AGENTS.md`, deriva `sdd_progress`, migra `history/*.yaml` para o `.db`, adiciona `.gitattributes`. Rollback total via git commit de backup. Os ~50 consumidores graph-first nao mudam.

## [1.33.0] - 2026-07-06

### Minor — Lente condicional LangChain+LangGraph no Harness (briefing + modelagem)

Uma **lente paralela e condicional** que otimiza a modelagem de harness para o ecossistema **LangChain+LangGraph** quando essa e a stack agentic do projeto — no briefing (`/harness`) e na modelagem (Lente 21). Aditivo, sem breaking change. **Escopo:** plugin-side; nenhuma mudanca de substrato do Brain; `affects_materialized_projects: false`. Contagens recalibradas: **74 agentes, 65 skills**. **Nenhum agente novo** (reutiliza `briefing-harness` + `lens-21-harness`).

#### Added

- **Skill protocolar canonica `langchain-langgraph-practices`** (`skills/langchain-langgraph-practices/SKILL.md` + `parts/01..06.md`; `non_user_invocable`; conjunto coeso `cs-langchain-langgraph-practices`). As melhores praticas do ecossistema — tools (contrato minimo, read/write split, ACL, autorizacao em codigo duro), workflow com estado/grafo (loops, subgrafos, nos de verificacao), human-in-the-loop + persistencia/checkpoint, guardrails 3 camadas + prompt injection direto/indireto + MCP como tool registry, eval/observabilidade/golden signals + golden datasets (~50) + LLM-as-judge + lock de modelo, e um **crosswalk** das 9 Harness Dimensions + 10 Camadas Transversais + COT-first. **Nivel arquitetural amplo, AGNOSTICO de termos exatos de API** — a doutrina carrega conceitos duradouros (o maximo e o termo generico "tools"); os nomes concretos e atuais da API sao resolvidos em **runtime via Context7** (fallback web) pelos agentes consumidores, para a skill nunca desatualizar. Fonte da verdade UNICA para os dois lados (briefing + modelagem).
- **Gate de stack-lens no `/harness enrich`.** O agente `briefing-harness` (novo step 8.1b) pergunta se a stack e LangChain+LangGraph; se sim (ou `--stack-lens=langchain-langgraph`), materializa (novo step 8.8, apos consultar Context7 pelos termos atuais) um **overlay PARALELO** — `core/harness/_langchain-langgraph-lens.md` (global) + `core/harness/agents/{id}/langchain-langgraph.md` (por agente) — applicability-gated por `stack_lens_status`, que **NUNCA sobrescreve** o `_harness.md` agnostico. Novo Principio 14 + Cuidado "NAO decide stack" emendado (o gate declara uma projecao paralela opcional, nao uma decisao de stack — o Stack Gate segue autoridade).
- **Camada de refinamento por stack na modelagem** (`_core/MODELING_PORTAL/stack-refinements/langchain-langgraph/lens-21-harness/{taxonomy,axis-cross}.md` + `stack-refinements/_templates/`). Tree **irmao de `platforms/`** mas roteado por **ADR de Stack Gate** (`stack_adr.category: framework` nomeando LangChain+LangGraph), nao por `client_surfaces`; ativado tipicamente em **Fase 2**. Consultado por `lens-21-harness` (novo passo 4.6.10 condicional + Context7) e `phase-2-orchestrator` (Step 2.3) **em adicao** ao portal core — recomendacoes, nunca hardcoded.
- **Template** `templates/core/harness-langchain-langgraph.md` (overlay por agente + global).

#### Changed

- **`schemas/core/harness-agent-schema.md`** — novo `file_kind: harness_langchain_langgraph_overlay` + campos `stack_lens`/`stack_lens_status` + regra de validacao 10 (findings `harness_overlay_agnostic_override`, `stack_overlay_status_mismatch`, `stack_overlay_api_literal_hardcoded`) + edges do overlay.
- **`schemas/_graph/edge-schema.md`** — novos `consultation_kind` `lens_stack_refinement_taxonomy`/`lens_stack_refinement_axis_cross` + `protocol_skill` (explicito) + metadata `stack:` (paralelo a `platform:`).
- **`schemas/modeling/per-lens/lens-21-schema.md`** — Fase 2 ganha `phase_2_delta.stack_refinement_applied` + `stack_refinement_recommendations`.
- **`_core/MODELING_PORTAL/README.md`** — documenta o tree `stack-refinements/` (distinto de `platforms/`) + passo 4.6.x condicional por stack + edges.
- **`_core/CLAUDE.md`** — namespace `plugin_core:modeling-portal-stack-refinements-*` + entrada da skill.
- **`_core/ARCHITECTURAL_PLAYBOOK/secoes/secao-09-mcps-fallbacks.md`** — novo §9.6 formaliza a divisao **doutrina estavel (agnostica de API) vs. termos de API resolvidos em runtime via Context7** para refinamentos stack-condicionais.
- **secao-06-skills-mapeamento.md**, **secao-10-versionamento.md**, **PLUGIN_BRIEFING parte 05** — propagacao canonica da feature.

#### Invariantes

- **Agnostico-first:** o harness agnostico permanece a fonte canonica; o overlay e ADITIVO e nunca muta as 9 dimensoes agnosticas.
- **Recomendacoes, nunca hardcoded:** melhores praticas travadas como repertorio, sem rigidificar projetos.
- **Autocontido + agnostico de API-literal:** a skill nao referencia fonte externa e nao crava nomes literais de API.

Migration: `migrations/v1.32.0-to-v1.33.0.md` (`chain_continuity_bump`, `affects_materialized_projects: false`, auto_applicable).

## [1.32.0] - 2026-07-03

### Minor — Council (capacidade transversal nova) + limpeza de `model:` + enriquecimento aditivo Harness/Modelagem

Tres ajustes coesos, todos aditivos e sem breaking change. **Escopo:** plugin-side; nenhuma mudanca de substrato do Brain; Claude/OpenCode/Codex projetam identico. Contagens recalibradas: **74 agentes, 64 skills**.

#### Removed

- **`model:` removido do frontmatter de TODOS os 74 agentes.** Modelo e escolha de CLI/runtime feita pelo usuario no provider, nunca preset no agente (evita troca automatica indevida). A engine (`engine/frontmatter.js`) ja dropava `model:` em TODOS os targets (incl. Claude, defense-in-depth) e `engine/compliance.js` ja proibia `model:` em outputs projetados — mas a FONTE ainda carregava (66 `opus` + 7 `sonnet`), contrariando a doutrina que a propria engine declara. Agora a fonte esta consistente: o drop na projecao vira defense-in-depth puro. Byte-estavel (Claude sem `model:` na fonte usa o caminho no-op de `adapt()`). `manifests/frontmatter-transforms.json#source_schema_note` + entrada `model` atualizados.

#### Added

- **Council — capacidade transversal opt-in (`/council` + `/council-idea`).** Um conselho de **personas que servem de lente** para responder a uma solicitacao (principalmente em briefing). Dois pontos de partida:
  - **`/council-idea <ideia>`** — arquetipo FIXO **Good-Idea Council**: os 5 conselheiros canonicos (**The Contrarian**, **The First-Principles Thinker**, **The Expansionist**, **The Outsider**, **The Executor**) + panorama, **turbinados** com frameworks/vocabulario do dominio da ideia julgada. (Modelo "LLM Council" de Karpathy adaptado por Ole Lehmann — diversidade de METODO no mesmo agente.)
  - **`/council <solicitacao>`** — arquetipo PROJETADO dinamicamente sob medida para qualquer solicitacao (copy, naming, pricing, fluxo, abordagem), com personas cirurgicas e ortogonais (sempre ao menos um angulo adversarial), cada uma ancorada em **taxonomia canonica + frameworks** do universo.
  - **Agente `briefing-council`** (`color: purple`) roda a mini-pipeline: nomeia um `request-slug` descritivo (SEM 'council' no nome) -> cria `core/{request-slug}/` + `heuristics/` + os dois `AGENTS.md` (com regra bidirecional) -> projeta o arquetipo (`heuristics/_council-archetype.md`) -> **human-gate de decisao de produto** (bloqueante quando a projecao esbarra em decisao de produto) -> passa a solicitacao pela lente de cada persona (`heuristics/persona-NN-{nome}.md`) -> traca o `_panorama.md` -> destila **a entrega na RAIZ** do request -> `/brain-map rebuild` -> sugere `/canonize`.
  - **Anatomia canonica:** entrega na raiz, metodologia em `heuristics/` (arquetipo + personas + panorama). Folder LIVRE por solicitacao (cada `.md` e core_artifact generico) — **canonizavel via `/canonize core/{request-slug}/` sem tratamento especial de topic e sem edicao no hook**.
  - **Novos arquivos:** `agents/briefing/briefing-council.md`, `skills/council/SKILL.md`, `skills/council-idea/SKILL.md`, `skills/council-archetypes/SKILL.md` (protocolar, `non_user_invocable`), `schemas/core/council-artifact-schema.md` (overlay sobre `core-artifact-schema`), `templates/core/council-readme.md` + `council-heuristics-readme.md` + `council-persona.md`.

#### Enhanced (aditivo — nada truncado/resumido/degradado)

- **Skill `harness-9-dimensions`** — cada um dos **70 sub-itens** ganha **sinal de Maturidade** (Context passa de 8 a 9 sub-itens com a promocao de **Cross-model context**, handoff entre modelos, distinto de Cross-modal). Nova diretriz canonica **COT-first** com **hierarquia estrita de reasoning control** (o reasoning nativo do modelo e SEMPRE o ultimo recurso, nunca o caminho facil): (1) **`cot_explicit_native_off`** (DEFAULT forte — **Chain-of-Thought explicito construido no harness**, passos de raciocinio nomeados e observaveis, reasoning nativo **desligado**; cada passo vira ponto de controle) > (2) **`direct_no_cot_native_off`** (tarefa simples — sem CoT elaborado, reasoning nativo **ainda OFF**; a ausencia de CoT nao liga o thinking nativo) > (3) **`native_reasoning_on`** (EXCECAO rara — `reasoning_native_rationale` **obrigatorio**). Controle granular anti-caixa-preta, ancorado em **Identity** (system prompt) + **Observability 9.6** (chain-of-thought visibility) + **Determinism Boundary** + **Loop Engineering**. Mecanismo **AVISAR** (recomendacao forte) por default; **PAUSAR** (human-gate, regra invalida **R31**) quando `native_reasoning_on` sem rationale em produto que exige auditabilidade/determinismo/compliance. Novo anti-padrao transversal `Reasoning caixa-preta / native-thinking opaco`. Nova secao **Camadas Transversais** (§6.5) — a *fisiologia* do harness: 10 camadas (**Loop Engineering, System Planes, Security, Trust & Provenance Spine, Determinism Boundary, Failure & Resilience, Cost & Unit Economics, Evaluation & QA, Governance & Compliance, Evolution & Lifecycle**), cada uma com conceitos centrais + como consome as 9 dimensoes + **lente-lar de ancoragem** (nao duplica a profundidade das lentes dedicadas).
- **Skill `harness-integration-planes`** — framing canonico "por que tratar planes como camada a parte" (uma dimensao se manifesta diferente em cada plane; failure modes especificos do plane; binding de stack ancorado no plane) + **sinal de maturidade por plane** (contrato + failure modes + stack binding + linha na matriz Plane x Dimension) + anti-padroes novos `plane implicito`, `dimensao sem plane`, `failure-mode orfao`.
- **Agente `briefing-harness` + skill `/harness`** — orientacao de propor **COT-first** nos agentes desenhados + checklist das 10 Camadas Transversais no `_meta-analysis.md`. `schemas/core/harness-agent-schema.md` + `templates/core/harness-agent.md` refletem COT + Cross-model context + secao Camadas Transversais.
- **Blindagem da modelagem (Lente 21).** O Portal (`_core/MODELING_PORTAL/core/lens-21-harness/taxonomy.md` v1.2.0 + `axis-cross.md` v1.3.0) ganha a secao **Camadas Transversais** (tabela com lente-lar por camada) + dois eixos novos: `reasoning_control` (hierarquia estrita de 3 niveis + regra invalida **R31** — `native_reasoning_on` sem rationale em produto auditavel PAUSA) e `transversal_layers_coverage` (checklist obrigatorio — cada camada `modeled`/`anchored`/`not_applicable`). Sincronizado (Portal ↔ DAG) em `_core/DECISION_AXES_BY_LENS.md` (secao Lente 21) e `schemas/modeling/per-lens/lens-21-schema.md`.
- **Genealogia auditavel nos reviewers.** O `wave-reviewer` ganha a categoria `harness_transversal_coverage` (secao 5.13, so em Onda 6/Lente 21) com 3 findings: `transversal_layer_gap` (camada silenciada sem justificativa, `medium`), `reasoning_posture_gap` (postura de reasoning ausente, `medium`) e `unmitigated_blackbox_reasoning` (`native_reasoning_on` sem rationale — `high`, `critical` se auditavel/compliance, espelha R31).

#### Migrations

- **`migrations/v1.31.0-to-v1.32.0.md`** — entrada `chain_continuity_bump` (release plugin-interna; nao afeta projeto materializado — Council so cria pastas novas sob demanda; enriquecimentos sao aditivos ao plugin; `model:` removido so da fonte do plugin). Sem acao requerida em projetos existentes.

## [1.31.0] - 2026-06-22

### Minor — Alinhamento a convencoes recentes do global-plugins (1.1.0 / 2.0.0), aditivo e sem degradar funcionalidade

O dimmy-dev e re-semeado segundo as convencoes recentes do global-plugins **no que e seguro e aditivo**, e formaliza a **fronteira de excecao** dos seus underscores semanticos. Toda mudanca e plugin-side aditiva — **sem mudanca de substrato (MI-1 preservado), sem degradar nenhuma funcionalidade**. Escopo `provider_install` / `affects_materialized_projects: false`; **Claude Code nao afetado**. A engine 0.8.1 bundlada permanece **frozen e intocada**.

#### Added

- **Provenance stamp (convencao global-plugins 2.0.0).** `scripts/project-dimmy.mjs` ganha o **Post-step E**: emite `install-state.json` no bundle privado de cada provider (`.opencode/_dimmy-dev/install-state.json`, `.codex/_dimmy-dev/install-state.json`) com `schemaVersion` (versao deste install — chave de gating de migracao), `generatedWith` (`dimmy-dev@<versao>` — release que autorou o install), `plugin` e `provider`. Lido de `VERSION` (fallback `.claude-plugin/plugin.json#version`). Aditivo, idempotente (re-emite byte-identico). Habilita rastreabilidade e futura migracao version-gated.
- **`VERSION`** — arquivo de uma linha (`1.31.0`) espelhando `.claude-plugin/plugin.json#version`; fonte do `schemaVersion` do provenance stamp. Governanca de child global-plugins que faltava.
- **`EVOLUTION.md`** — ledger append-only de evolucoes alinhadas a convencoes do global-plugins (estreito: so namespacing/conformidade multi-provider). Primeira entrada = v1.31.0. Governanca de child global-plugins.
- **`_core/NAMESPACING_EXCEPTION_PROTOCOL.md`** — protocolo canonico que declara a fronteira entre **underscore semantico** (doutrina funcional do dimmy: `_core/` ~293 refs, `_graph/` ~123, `_strategic/` ~28, `_dag.md` ~59, `_definitions/`, `_review.md`, `_mode.md` — referenciados por path literal e materializados no Brain do usuario) e **underscore de namespacing** (so o bundle `_dimmy-dev/`). Formaliza por que o dimmy-dev e excecao a "clean bundle-member names" 2.0.0.

#### Fixed

- **Destino de projecao da doutrina nao-invocavel: `_dimmy-dev/skills/_knowledge/` -> `_dimmy-dev/knowledge/`.** O `scripts/project-dimmy.mjs` (Post-step B) projetava as 8 skills `non_user_invocable` para `_dimmy-dev/skills/_knowledge/<nome>/` — errado de **duas** formas: (1) criava um `skills/` DENTRO do bundle privado, mas `skills/` e superficie PADRAO (reserved) que o provider descobre na RAIZ do home, nunca no bundle; (2) usava `_knowledge` aninhado com underscore redundante. Agora projeta para **`_dimmy-dev/knowledge/<nome>/`** — nome LIMPO, na RAIZ do bundle, sibling de `_core/`/`schemas/`/`templates/`/`migrations/`/`hooks/` — exatamente como o global-plugins 2.0.0 projeta sua doutrina em `_<slug>/knowledge/` (verificado: `ls _<slug>/` do GP = `engine install-state.json knowledge`, sem `skills/`). Fix de **uma linha** no Post-step B (destino `join(BUNDLE, 'skills', '_knowledge')` -> `join(BUNDLE, 'knowledge')`); **nenhum agente referencia esse path** (a doutrina e lida como `skills/<nome>/SKILL.md`, do canonical, pelo Claude whole-repo), entao a correcao nao quebra nada. O wipe pre-apply do bundle inteiro elimina qualquer `skills/_knowledge/` stale de projecoes anteriores. **Origem do bug:** o `project-dimmy.mjs` (escrito a mao sobre a engine 0.8.1 frozen) herdou o padrao legado `skills/_knowledge` da engine 0.8.x; o global-plugins 2.0.0 ja corrigiu isso para `knowledge/` top-level. **NAO e um defeito do global-plugins 2.0.0** — a projecao dele e source-scan-based e nunca cria pasta ausente da fonte.

#### Excecao formalizada (nao migrado — preserva funcionalidade)

- **Underscores semanticos NAO sao renomeados nem movidos.** A convencao 2.0.0 nem os tocaria: `classifyTopLevelDir` so decide PLACEMENT (raiz vs bundle), nunca renomeia — `_core` ja esta correto em `_dimmy-dev/_core/`. Renomear quebraria 293+ referencias de agentes e o Brain de projetos materializados.
- **Destino do bundle = `knowledge/` limpo (corrigido acima); relocacao da FONTE canonical `skills/<nome>` fica DIFERIDA.** A fonte canonical das 8 skills protocolares permanece em `skills/<nome>/` ate o dimmy-dev migrar para engine global-plugins >=2.0.0 com reescritor G5 — o Claude (whole-repo) le a doutrina de `skills/` direto e os agentes referenciam `skills/<nome>/SKILL.md`, entao mover a FONTE quebraria o Claude. Isto e independente do destino no bundle (ja corrigido para `knowledge/`).
- **`_engine` -> `engine` da 2.0.0 e no-op** — o dimmy-dev nunca projeta `_engine`/`dist` (a engine vive so no repo; OpenCode carrega o plugin TS de `plugins/`).

#### Migrations

- **[migrations/v1.30.2-to-v1.31.0.md](migrations/v1.30.2-to-v1.31.0.md)** — aditiva (`breaking_changes: false`, `auto_applicable: true`, `rollback_supported: true`), `scope: provider_install`. Adiciona o `install-state.json` ao bundle de provider; nao renomeia nem move nenhum path funcional. Detection idempotente; rollback remove apenas o stamp. Registrada na tabela de `migrations/README.md` (`total_migrations` 39 -> 40). Claude Code nao afetado.

#### Doutrina — protocolo de bump + Principio do Output Unico (follow-up plugin-side, mesma v1.31.0)

Tres fechamentos doutrinarios identificados em revisao, todos plugin-side (`affects_materialized_projects: false`):

- **`_core/BUMP_PROTOCOL.md` (NOVO) — checklist canonico e exaustivo de bump-targets (A-E).** Fonte UNICA do que TODO bump de versao deve atualizar: A. fontes de versao (`plugin.json`, `VERSION`, `providers/codex/plugin.json`, `_core/ARCHITECTURAL_PLAYBOOK.md`, `AGENTS.md`), B. superficies visuais (badge do README + a **chip do hero** via `node scripts/render-hero.mjs`), C. docs narrativas (CHANGELOG, EVOLUTION, **`GUIDE.md`**, catalogo §10, PLUGIN_BRIEFING), D. cadeia de migracao, E. reprojecao. `secao-10-versionamento.md` e `AGENTS.md` §Versionamento agora so APONTAM para o protocolo (sem duplicar). **Motivacao:** a doutrina antiga listava so 4 targets, e o proprio bump v1.31.0 saiu com a hero defasada (`v1.30.1`), o codex `plugin.json` em `1.30.0` e o **`GUIDE.md` em `v1.29.1`** (drift de 2 releases — corrigido para `v1.31.0`). Categoria R do `/plugin-coherence-check --version-marker-audit` estendida para auditar os targets novos (VERSION/codex/hero).
- **Principio do Output Unico — AGENTS.md (canonizado no `_core/SUBSTRATE_FILENAME_PROTOCOL.md` §2.5).** Todo local do plugin (agente, skill, template, doc de `_core/`, schema) que nomeava `CLAUDE.md` como arquivo de output gerado passa a nomear `AGENTS.md` (real) + `CLAUDE.md` (symlink). **Fechado o write-hole ativo no `brain-map` Step 15** — que mandava "Regenerar CLAUDE.md textual / Construir `{brain}/CLAUDE.md`", escrevendo um CLAUDE.md FISICO no Brain do usuario a cada `/brain-map rebuild` (violando INV-2); agora escreve `AGENTS.md` + `ensure-symlink`. **Saneados ~55 residuos de wording** em `_core/` (CODE_QUALITY_PRINCIPLES_CATALOG, APP_GLOBAL_INSTRUCTIONS_TEMPLATE, CORE_FOLDER/EMPIRICAL/STRATEGIC_MAPPING, secao-02/04/05/06/08), skills (`claude-md`, `init`, `brain-map`, `status`, `migrate-project`), agentes (`briefing-ingest`, `lens-32`, `self-improve`, `migrate-project`) e schemas. Preservados (allowlist): arquivos do proprio plugin, nomes de template/componente (`claude-md-*.md`), guards INV-3 pre-migracao. **A funcionalidade de geracao por-subpasta permanece intacta** (os geradores ja escreviam AGENTS.md + symlink — so o wording foi corrigido).
- **Endurecimento do `SUBSTRATE_FILENAME_PROTOCOL` + 2 guards novos.** INV-2 passa a bindar **TODO agente write-enabled** (lista nao-exaustiva por construcao, nao so 4 nomeados); INV-3 vira **rotina unica referenciavel** `ensure-symlink` (fim das 5 copias re-inlinadas que causaram o furo); INV-6 ganha o **marker canonico de copy-mode**. Dois findings novos no `/plugin-coherence-check` (Categoria V, modo `--substrate-filename`): `substrate_filename_violation` (write-hole de codigo/procedimento, `critical`) + `substrate_filename_doc_drift` (residuo de prosa, `medium`), com allowlist. Propagado no `ARCHITECTURAL_PLAYBOOK` (secao-03/11) e no `PLUGIN_BRIEFING`.

#### Acao do usuario apos upgrade

- Regenerar e recopiar os dotfolders: `node scripts/project-dimmy.mjs --apply`, depois `cp -R .opencode/. ~/.config/opencode/` e `cp -R .codex/. ~/.codex/`. Sem re-trust de hook (o `command` do Codex nao mudou). Projetos materializados nao precisam de acao (`affects_materialized_projects: false`). **Projetos que rodaram `/brain-map rebuild` em <=v1.30.x e tem um `CLAUDE.md` fisico no Brain** podem rodar `/migrate-project` (a migracao do symlink `v1.28.0-to-v1.29.0` consolida) ou re-rodar `/brain-map rebuild` no v1.31.0 (que agora escreve AGENTS.md + symlink corretamente).

## [1.30.2] - 2026-06-21

### Patch — Owner-prefix nos agentes OpenCode (`@` consistente com `/`)

No OpenCode, ao digitar `@` (lista de agentes) os nomes apareciam **sem** o prefixo `dimmy-dev-`, enquanto ao digitar `/` (lista de comandos) apareciam **com** `dimmy-dev-`. Inconsistencia de nomeacao: a doutrina canonica do global-plugins (`opencode-harness.md` / `provider-matrix.md`) exige que, no OpenCode (que NAO tem namespacing nativo como o Claude `/plugin:cmd`), o **nome invocavel** de agentes/skills/commands carregue o owner-prefix — os proprios agentes do global-plugins instalados no OpenCode ja seguem isso (`global-plugins-capability-extractor`). **Sem mudanca de substrato, sem migracao de projetos** — fix plugin-side na engine bundlada. Claude e Codex nao foram afetados.

#### Fixed

- **Agentes OpenCode agora levam o owner-prefix `dimmy-dev-` no nome do arquivo E no campo `name:`.** A engine bundlada projetava agentes via `agents: defaultCopy` (bare) enquanto skills->commands ja eram prefixados via `skillsToCommands` — a origem da assimetria. Causa raiz: a engine bundlada do dimmy-dev estava **atras** do padrao canonico do upstream (nem importava `ownerPrefixedCopy`). **Fix cirurgico** (import-only-improvements; sem swap total da engine, que regrediria o modelo skills->commands / sem-dist / namespacing deliberados do dimmy): novo handler `agentsToPrefixed` em `engine/providers/opencode-home.js` que prefixa o **basename** do arquivo **preservando a subpasta** do agente (dimmy usa agentes aninhados ate 2 niveis: `agents/modeling/wave-8/dimmy-dev-lens-32-static-code-quality.md`) e carrega `nameOverride` para o executor. Idempotente.
- **Remap `identifier` -> `name` no target OpenCode.** As fontes dimmy declaram o nome do agente em `identifier:` (69 agentes) ou `name:` (4); o OpenCode descobre o agente pelo campo `name:`. `engine/frontmatter.js` agora, no target OpenCode, renomeia a chave `identifier` -> `name` e aplica o valor owner-prefixed. Claude mantem `identifier:` (forma canonica); Codex dropa do frontmatter (agentes viram tabelas `[agents.<nome>]`).
- **Auditoria pos-projecao:** 73/73 agentes OpenCode com filename `dimmy-dev-*` + `name: dimmy-dev-<agente>`; 0 com `identifier:` residual. Comandos OpenCode (`dimmy-dev-*`) e descricoes (`[dimmy-dev]`) **intactos** (sem regressao). **Codex inalterado** — tabelas `[agents.<nome>]` bare (correto: Codex identifica por tabela, prefixo de owner so na descricao + grupo `### dimmy-dev` no AGENTS.md), skills bare. Projecao idempotente (re-apply estavel em 73, sem duplicacao).

#### Acao do usuario apos upgrade

- Regenerar e recopiar o dotfolder do OpenCode: `node scripts/project-dimmy.mjs --apply`, depois `cp -R .opencode/. ~/.config/opencode/`. O Codex nao precisa de acao (nunca foi afetado).

## [1.30.1] - 2026-06-21

### Patch — Fix de carregamento OpenCode: `tools` em string crua derrubava o config inteiro

Ao instalar o dimmy-dev no OpenCode, o OpenCode **se recusava a abrir** com `Configuration is invalid at .../agents/transversal/strategic-definer.md ↳ Expected object | undefined, got "Read, Write, Edit, Glob, Grep"`. **Sem mudanca de substrato, sem migracao de projetos** — fix de fonte canonica + hardening de engine, ambos plugin-side. Claude Code e Codex nunca foram afetados (Claude le a arvore canonica direto, onde a string e YAML valido; Codex dropa `tools` do frontmatter).

#### Fixed

- **3 agentes com `tools` em string crua (sem colchetes) vazavam VERBATIM para o OpenCode.** `agents/transversal/strategic-definer.md`, `strategic-mapper.md` e `project-structure-curator.md` declaravam `tools: Read, Write, Edit, Glob, Grep` (escalar separado por virgula) em vez da forma de array `tools: [Read, ...]` usada pelos outros 70 agentes. O `engine/frontmatter.js` so transformava `tools` quando o valor era um inline array (`decodeInlineArray` exige `[...]`); a string crua escapava do guard, passava intacta para a projecao OpenCode e o schema de agente do OpenCode (que espera um **objeto** `{ read: true, ... }` ou ausencia) rejeitava o config **inteiro**, impedindo o load. **Fix:** normalizados os 3 arquivos para a forma de array canonica. Zero mudanca de capacidade — as mesmas ferramentas, agora no formato que projeta para `{ read: true, write: true, ... }`. Auditoria de paridade per-agente (73 agentes): **0 mismatches** entre tools concedidas no Claude canonico e no OpenCode projetado.
- **Engine endurecido (defense-in-depth) — `decodeBareList`.** `engine/frontmatter.js` agora aceita, no ramo `tools` do target OpenCode, **tanto** a forma inline array (`[a, b]`) **quanto** a forma crua hand-authored (`a, b, c` ou ate `a` solo), via `decodeInlineArray(raw) || decodeBareList(raw)`. `decodeBareList` retorna `null` para qualquer valor ja estruturado (comeca com `[`, `{`, aspas) ou com trap de mapping (`: `), garantindo que (a) os 69 agentes em array sao byte-estaveis (o array trunca o `||` por short-circuit), (b) re-rodar `adapt()` e idempotente, e (c) um futuro `tools:` mal-escrito nunca mais derruba o OpenCode silenciosamente. Validado por teste unitario do `adapt()` (array / bare-multi / single-bare / empty-array / idempotencia) e por `opencode agent list` real (CLI 1.17.9) carregando o config limpo com os 3 agentes presentes.

#### Acao do usuario apos upgrade

- Regenerar e recopiar o dotfolder do OpenCode: `node scripts/project-dimmy.mjs --apply`, depois `cp -R .opencode/. ~/.config/opencode/` (ou copiar so os 3 agentes corrigidos de `.opencode/agents/transversal/`). O Codex nao precisa de acao (nunca foi afetado).

## [1.30.0] - 2026-06-21

### Minor — Namespacing: infra nao-padrao vai para o bundle privado `_dimmy-dev/`

Adocao do principio de namespacing do global-plugins 1.0.0 (per-plugin private bundle). A migracao literal `1.0.0` do global-plugins so nomeia `_engine/`/`dist/` (que o dimmy-dev nunca projetou), mas o **principio** e mais amplo: *qualquer* pasta nao-padrao que o plugin inventa — e que o provider NAO descobre nativamente — deve viver dentro de `_<slug>/`, nao solta na raiz do dotfolder. Auditoria multi-agente (classificacao SHARED vs PRIVATE por provider, cada veredito verificado adversarialmente) confirmou que o dimmy-dev despejava `_core/`, `schemas/`, `templates/`, `migrations/`, scripts de `hooks/` e `_knowledge/` soltos na raiz de `.opencode/` e `.codex/` — exatamente o anti-padrao que causa colisao quando dois plugins compartilham o mesmo provider home. **Breaking para installs OpenCode/Codex existentes** (layout muda) — migracao `v1.29.4-to-v1.30.0` inclusa. Claude Code nao afetado (usa a arvore canonica direto, sem dotfolder de infra).

#### Changed

- **Toda infra PRIVATE -> bundle `_dimmy-dev/` em cada provider home.** `scripts/project-dimmy.mjs` agora coloca `_core/`, `schemas/`, `templates/`, `migrations/`, scripts de `hooks/` e skills `_knowledge/` dentro de `.opencode/_dimmy-dev/` e `.codex/_dimmy-dev/`, em vez de soltos na raiz. Classificacao canonica:
  - **STANDARD/SHARED (fica na raiz — provider le nativamente):** OpenCode `agents/` `commands/` `skills/` `plugins/` `AGENTS.md` `CLAUDE.md` `opencode.json` `package.json`; Codex `skills/` `AGENTS.md` `config.toml`.
  - **PRIVATE (vai para `_dimmy-dev/`):** `_core/` `schemas/` `templates/` `migrations/` `hooks/` (scripts) `skills/_knowledge/` + Codex `plugin.json` (metadata nao lida pelo Codex).
- **Codex `hooks.json` PERMANECE na raiz (excecao deliberada).** O Codex auto-varre `~/.codex/hooks.json` em path FIXO (confirmado contra developers.openai.com/codex/hooks) — nao ha chave para apontar subpasta; mover quebraria a descoberta de hook **silenciosamente**. O `hooks.json` na raiz aponta para `$HOME/.codex/_dimmy-dev/hooks/codex_hook_adapter.py` (so os *scripts* migram para o bundle).
- **Resolvers de hook ensinados sobre o bundle.** `providers/opencode/plugin/dimmy-dev.ts#findCanonicalHook()` agora testa `<dir>/_dimmy-dev/hooks/brain_reverse_link_hook.py` em cada nivel do tree-walk (o hook virou sibling-DOWN de `plugins/`, nao ancestral) + fallback `../_dimmy-dev/hooks/`. O `codex_hook_adapter.py` ja resolve o hook canonico como irmao direto (case 1 de `_find_canonical_hook`) — funciona inalterado no novo `_dimmy-dev/hooks/`, so a docstring foi atualizada.
- **`scripts/project-dimmy.mjs` Post-steps reescritos:** A doutrina -> bundle; B `_knowledge` -> `_dimmy-dev/skills/_knowledge/` (e remove protocolares de `.codex/skills/` raiz); C hooks/config -> bundle (exceto `opencode.json`/`plugins/` na raiz e `.codex/hooks.json` na raiz); D limpa os dirs que a engine projeta na raiz (`_core/schemas/templates/migrations/hooks`) + `.codex/plugin.json` stale + layout legado. Pre-apply wipe estendido para o bundle inteiro. **Verificado idempotente** (duas execucoes consecutivas de `--apply` -> arvore byte-identica nos dois providers) e sem leaks na raiz.

#### Migrations

- `migrations/v1.29.4-to-v1.30.0.md` — move dirs soltos (`_core/schemas/templates/migrations/hooks` + `plugin.json` no Codex) para `_dimmy-dev/` em installs OpenCode/Codex existentes; reescreve o command path de `~/.codex/hooks.json`; re-trust via `/hooks` no Codex. Com `--dry-run` e rollback.

#### Acao do usuario apos upgrade

- Regenerar e recopiar o dotfolder: `node scripts/project-dimmy.mjs --apply`, depois `cp -R .opencode/. ~/.config/opencode/` e `cp -R .codex/. ~/.codex/`. Em seguida **remover os dirs soltos legados** do install (o `cp -R` faz merge, nao remove): `rm -rf ~/.config/opencode/{_core,schemas,templates,migrations,hooks}` e `rm -rf ~/.codex/{_core,schemas,templates,migrations,hooks,plugin.json}` (sao projecao stale do dimmy-dev, seguro — a doutrina nova vive em `_dimmy-dev/`). **No Codex, re-rode `/hooks`** para confiar no novo command path (`$HOME/.codex/_dimmy-dev/hooks/codex_hook_adapter.py`). Ou rode `/dimmy-dev-migrate-project` (Codex/OpenCode) / `/migrate-project` (Claude) para aplicar a migracao com human-gate.

## [1.29.4] - 2026-06-21

### Patch — Projecao idempotente: fim da duplicacao de agentes + filtro de lixo de OS

Auditoria multi-agente (4 dimensoes, cada finding verificado adversarialmente) da projecao `.opencode/`/`.codex/` apos os fixes v1.29.2/v1.29.3. **Sem mudanca de substrato, sem migracao** — plugin-side projection.

#### Fixed

- **Duplicacao de agentes (146 = 73 × 2) -> projecao nao idempotente.** `.opencode/agents/` tinha 73 agentes DUPLICADOS: cada categoria existia tanto sem prefixo (`briefing/`) quanto com prefixo legado (`dimmy-dev-briefing/`). **Causa-raiz:** a v1.29.2 trocou o handler de agentes de `ownerPrefixedCopy` para `defaultCopy` (correto — agentes nao sao `/comandos`), mas `defaultCopy` faz **merge** (nao substitui o destino) e o `project-dimmy.mjs` so limpava `plugin/dist/skills` — nunca `agents/`. Os dirs `dimmy-dev-*` da era v1.29.1 persistiam a cada re-projecao. **Fix:** `scripts/project-dimmy.mjs` agora faz **pre-apply wipe** de `.opencode/agents`/`.codex/agents` (+ `commands/`) ANTES do `executor.applyPlan`, garantindo mirror exato do canonico. Verificado idempotente: duas execucoes consecutivas de `--apply` produzem arvore byte-identica (73 agentes, 53 comandos, 0 duplicatas).
- **Lixo de OS (`.DS_Store`/`._*`/`Thumbs.db`) vazando para a projecao** (incl. um `dimmy-dev-.DS_Store` que o owner-prefix gerou). `engine/helpers.js#listRelativeFiles()` e `scripts/project-dimmy.mjs#copyTree()` agora pulam esses arquivos no unico chokepoint de enumeracao — cobre `defaultCopy`, `ownerPrefixedCopy` e os copies de doutrina. (Nao quebrava o load — os globs do OpenCode/Codex filtram por `.md` — mas poluia o mirror.)

#### Verificado (nao-bug, confirmado pela auditoria)

- **Aninhamento de agentes/comandos e CORRETO.** O OpenCode descobre `{agent,agents}/**/*.md` e `{command,commands}/**/*.md` **recursivamente** (confirmado no source `sst/opencode`), preservando o subdir no nome. A estrutura `modeling/wave-N/lens-*.md` e valida — nao precisa ser achatada.

#### Acao do usuario apos upgrade

- `node scripts/project-dimmy.mjs --apply` + recopiar o dotfolder. Se ja instalou v1.29.1-v1.29.3, remova os dirs `dimmy-dev-*` legados do install antes de recopiar (o `cp -R` faz merge): `rm -rf ~/.config/opencode/agents/dimmy-dev-*` (sao projecao stale do dimmy-dev, seguro).

## [1.29.3] - 2026-06-21

### Patch — Fix: OpenCode rejeitava `opencode.json` por causa da chave `"//"`

**Sintoma:** apos instalar a v1.29.2 e resetar o OpenCode: `Configuration is invalid at ~/.config/opencode/opencode.json ↳ Unrecognized key: //`. **Causa-raiz** (confirmada contra opencode.ai/docs + sst/opencode#6145): o `opencode.json` e validado com **Zod `.strict()`** — qualquer chave top-level fora do schema falha o **config inteiro**. A v1.29.2 carregava uma chave `"//"` como "comentario" JSON; JSON nao tem comentarios e uma *chave* `"//"` nao e um comentario JSONC, entao o schema a rejeitava e o OpenCode parava antes de carregar instrucoes/comandos/agentes/plugin. **Sem mudanca de substrato, sem migracao** — plugin-side projection.

#### Fixed

- **Removida a chave `"//"` de `providers/opencode/opencode.json`.** Resultado: so chaves validas do schema (`$schema`, `instructions: ["AGENTS.md"]`, `permission: { edit/bash/webfetch: "allow" }`) — todas confirmadas validas contra o schema oficial. A anotacao migrou para o contrato `adapters/providers/opencode-home.md`.
- **Removida a chave `"//"` de `providers/codex/hooks.json`** por consistencia. (O Codex NAO era afetado — seu `config.schema.json` nao define `additionalProperties: false` no root/`HooksToml`, entao tolerava a chave; removida mesmo assim para nao depender da permissividade do schema.)
- `adapters/providers/opencode-home.md`: nota canonica — `opencode.json` e strict; nunca emitir chave `"//"`/`$comment`; comentario real exige `.jsonc` (nao adotado).

#### Acao do usuario apos upgrade

- Regenerar e recopiar o dotfolder: `node scripts/project-dimmy.mjs --apply` -> `cp -R .opencode/. ~/.config/opencode/`. Senao o `~/.config/opencode/opencode.json` antigo (com `"//"`) continua quebrando o load.

## [1.29.2] - 2026-06-21

### Patch — Fix de instalacao OpenCode (e Codex): projecao alinhada ao discovery real de cada provider

**Sintoma:** instalar o plugin no OpenCode seguindo o README clonava/copiava o repo mas **nao instalava nada** (sem instrucoes, sem comandos, sem hook). Causa-raiz: o dotfolder projetado `.opencode/` nao seguia o layout que o OpenCode realmente varre (verificado contra opencode.ai/docs e developers.openai.com/codex). **Sem mudanca de substrato** (MI-1 preservado) e **sem migracao de projetos materializados** — todas as mudancas sao plugin-side projection (engine/manifests/providers/scripts). **Sem alterar a doutrina canonica** em `_core/` — apenas a forma de projetar.

#### Fixed — OpenCode (5 falhas independentes, cada uma suficiente para "instalar nada")

- **`AGENTS.md` ausente no dotfolder.** `opencode.json#instructions` apontava para `AGENTS.md`, mas `.opencode/AGENTS.md` nunca era emitido. Agora a engine (`opencode-home.js` + generator `opencode:agents-md`) emite o **AGENTS.md canonico completo VERBATIM** (66KB, byte-identico ao que o Claude le — MI-1) + symlink `CLAUDE.md` -> `AGENTS.md` (INV-1/INV-3 do `SUBSTRATE_FILENAME_PROTOCOL`).
- **Plugin no dir errado: `plugin/` (singular) -> `plugins/` (plural).** O OpenCode varre `plugins/` (plural); o TS adapter agora aterrissa em `.opencode/plugins/dimmy-dev.ts`.
- **Comandos no dir errado: `skills/` -> `commands/`.** As 53 skills invocaveis agora sao re-expressas como `.opencode/commands/dimmy-dev-<nome>.md` (nome do arquivo = comando; corpo = prompt) — e isso que popula o palette `/`. As 8 skills `non_user_invocable` viram `skills/_knowledge/` (doutrina lida por agentes, nunca comando).
- **Build placeholder removido + `package.json` adicionado.** O build escrevia barris CommonJS vazios em `.opencode/dist/` que o OpenCode nem lia. O OpenCode carrega plugins TS direto de `plugins/` e roda `bun install` para deps — agora a engine emite `.opencode/package.json` declarando `@opencode-ai/plugin` (generator `opencode:package-json`); `dist/` e o `buildStep` foram removidos do `adapters/registry.json`; `engine/build-opencode.js` virou no-op deprecado.
- **`PLUGIN_ROOT` do TS adapter corrigido.** Resolvia o hook Python como `../../../hooks/...` (layout do source canonico); no dotfolder instalado o hook fica em `../hooks/`. Agora `providers/opencode/plugin/dimmy-dev.ts` sobe a arvore procurando `hooks/brain_reverse_link_hook.py` (robusto a profundidade, espelha o padrao do adapter Codex).
- **Frontmatter de comando limpo:** `allowed-tools`/`non_user_invocable`/`protocol_skill_role` (Claude/dimmy-only, sem slot no OpenCode) agora sao dropados na adaptacao (`engine/frontmatter.js`), alem de `argument-hint`/`model` ja dropados.
- **`opencode.json#instructions`** reduzido a `["AGENTS.md"]` (o placeholder `{slug}-brain/AGENTS.md` nunca resolvia no config global; o AGENTS.md do Brain do projeto e lido nativamente pelo file-walk ascendente do OpenCode).

#### Fixed — Codex

- **Hook nunca executava: path relativo -> absoluto.** `hooks.json` usava `python3 ./hooks/codex_hook_adapter.py`. O Codex roda hooks com o **cwd da sessao** (diretorio do projeto), nao o do `hooks.json` — entao `./hooks/...` resolvia contra o projeto do usuario e nunca achava o adapter. Agora `python3 "$HOME/.codex/hooks/codex_hook_adapter.py"` (absoluto). Hooks ficam no `hooks.json` standalone (sem inline `[hooks]` no `config.toml`: hooks sao default-on e duplicar na mesma layer dispara merge-warning).
- **Trust documentado:** hook user-level non-managed exige trust unico via `/hooks` (ou `--dangerously-bypass-hook-trust` em CI) — documentado no README. Codex ja estava correto em `AGENTS.md` raiz, `[agents.*]` em `config.toml` e `[prompt_defense]` (nao alterados).

#### Fixed — fluxo de instalacao (ambos)

- **`.opencode/`/`.codex/` sao gitignored (projecoes regeneraveis) — o `git clone` pode nao traze-las.** O README mandava `git clone` -> `cp -R .opencode/. ...` sem gerar o dotfolder antes: num clone sem os dotfolders versionados, o `cp` copiava nada (outra causa de "clonado mas nada instalado"). Os blocos OpenCode e Codex agora incluem `node scripts/project-dimmy.mjs --apply` antes do `cp`, materializando o dotfolder a partir do canonico. Robusto independente de o repo publicado versionar ou nao os dotfolders.

#### Docs

- **README:** blocos **OpenCode** (gera dotfolder + sem build; `plugins/`+`commands/`+`AGENTS.md`; explica o "clonado mas nao instalado") e **Codex** (gera dotfolder + trust do hook via `/hooks`; nota de versao sobre `~/.codex/skills` vs `~/.agents/skills`) reescritos. Contrato `adapters/providers/opencode-home.md` atualizado para o discovery real.

#### Self-contained (esclarecimento, nao mudanca)

- `_core/`/`schemas/`/`templates/`/`migrations/` permanecem co-projetados em ambos os dotfolders: 45+ skills leem `_core/`+`schemas/` em runtime — o dotfolder e intencionalmente auto-contido (nao e "ruido").

## [1.29.1] - 2026-06-21

### Patch — Re-baseline da projecao na engine global-plugins 0.8.1 (fixes de projecao + owner-identity)

Re-baseline da projecao OpenCode/Codex na engine `global-plugins` **v0.8.1** (a Parte 1 usou v0.5.1). Traz **apenas** o que aprimora/corrige — **nunca** o que deteriora (principio do operador). **Sem mudanca de substrato** (MI-1 preservado) e **sem migracao de projetos materializados** (todas as mudancas sao plugin-side projection).

#### Docs

- **README: secao de instalacao reescrita per-provider.** A antiga secao "Como Comecar" (instalacao monolitica em um unico bloco) foi substituida por **Instalacao** com subsecoes dedicadas por provider — **Claude Code** (`git clone` + `claude --plugin-dir`), **Codex** (`cp -R .codex/. ~/.codex/`, com nota sobre o `/.` final e merge sem aninhar) e **OpenCode** (`node engine/build-opencode.js` + `cp -R .opencode/. ~/.config/opencode/`, com nota sobre o build obrigatorio e o path `~/.config/opencode`) — mais um bloco **Re-projetar os dotfolders** (`node scripts/project-dimmy.mjs --apply`). Os "Primeiros passos" (`/init` -> `/ingest` -> `/readiness` -> `/model onda 0`) foram destacados em secao propria, com lembrete da invocacao namespaced (`/dimmy-dev-<cmd>`) no OpenCode/Codex. Apenas documentacao — sem mudanca de comportamento, comandos ou substrato.

#### Fixed (bugs de projecao corrigidos nativamente pela engine)

- **Codex `config.toml`: `[prompt_defense]` table** (era `prompt_defense_baseline = """..."""` bare root key, que vazava para `[desktop]` ao mergear no `~/.codex` do usuario). Verificado via `tomllib` (append apos `[desktop]` sintetico -> baseline no root, sem leak).
- **3 skills Codex que eram puladas** (`harness`, `security`, `system-planes`): `description:` com `: ` interno nao-quotada falhava no parse YAML -> Codex pulava silenciosamente. Agora double-quotada (strict PyYAML: 61/61 skills Codex parseiam).
- **OpenCode hex colors quotados nativamente** (`color: "#RRGGBB"`, 70 agentes) — removido o post-step redundante hand-patchado na Parte 1.
- **Engine nao copia mais dirs de infra** para os dotfolders (model dropado; engine/manifests nao vazam).

#### Added

- **Owner-identity (engine 0.8.0):** capabilities namespaced para evitar colisao (Codex issue #22626). Prefixo `[dimmy-dev]` nas descricoes (OpenCode + Codex), nomes `/dimmy-dev-<cmd>` no OpenCode (63 agentes + 53 skills), agrupamento `### dimmy-dev` no `.codex/AGENTS.md` + 73 `[agents.*]` prefixados. **Muda strings de invocacao OpenCode/Codex** (`/init` -> `/dimmy-dev-init`) — nao afeta substrato gerado.
- **Engine 0.8.1 bundlada** (`engine/` + `adapters/` + `scripts/evolve/project.mjs` + `templates/prompt-defense-baseline.md`) — plugin auto-suficiente e portavel (sem path absoluto de cache). Novo driver `scripts/project-dimmy.mjs` (engine + 3 post-steps).

#### Preserved (nao deteriorar — decisao do operador)

- **Doutrina co-localizada:** `_core/`, `schemas/`, `templates/`, `migrations/` re-colocados em `.opencode/` e `.codex/` via post-step (a engine 0.7.0 os dropa; os 73 agentes os referenciam por nome — remover quebraria o funcionamento).
- **`non_user_invocable`:** 8 skills protocolares (harness-9-dimensions, harness-integration-planes, agent-evaluation-protocol, security-domains, foresight-presentation, strategic-abstraction, strategic-abstraction-audit, strategic-mapping-folder-structure) realocadas para `skills/_knowledge/` (referencia consultavel, nao command exposto) nos dois providers.
- **Adapters de hook** (`providers/opencode/*.ts`, `providers/codex/*`) re-colocados; `codex_hook_adapter.py` agora resolve o hook canonico de forma location-agnostic.
- **Substrato byte-identico** (MI-1): conformance test re-confirmado com o adapter PROJETADO em `.codex/` (Claude == Codex, headers 10 campos). Paridade 73/73/73 agentes + 61/61/61 skills.

#### Migracao

- **NENHUMA.** Todas as mudancas sao plugin-side projection; o substrato gerado (`{slug}-brain/`+`{slug}-app/`, AGENTS.md+symlink) nao muda. Projetos materializados nao precisam migrar. (Nota: invocacao OpenCode/Codex agora e namespaced `/dimmy-dev-<cmd>`.)

## [1.29.0] - 2026-06-20

### Minor — Multi-provider (Claude Code + OpenCode + Codex CLI): substrato universal + adapters de hook

Release que torna o dimmy-dev **multi-provider**: o mesmo plugin opera nativamente em **Claude Code, OpenCode e Codex CLI**, e o **substrato gerado** (Brain/App/`core/`/`_strategic/`) passa a ser **universal** — lido nativamente por qualquer provider, em qualquer ordem de transito (um projeto iniciado no OpenCode continua no Claude Code e no Codex, e volta, lendo o mesmo substrato). Decisao do operador: os tres sao providers de pleno direito (Codex elevado a co-primario apos verificacao empirica de que sua harness — hooks Claude-shaped, skills, subagents, MCP — alcanca paridade). Substrato **NUNCA** truncado/simplificado para caber em provider algum (MI-4/MI-5).

#### Substrato universal — AGENTS.md-primary + CLAUDE.md symlink

- **Novo protocolo canonico `_core/SUBSTRATE_FILENAME_PROTOCOL.md`** (INV-1..6): `AGENTS.md` e o arquivo fisico real e canonico; `CLAUDE.md` e um symlink relativo para ele (um inode, dois nomes). OpenCode e Codex leem `AGENTS.md` nativo; Claude le `CLAUDE.md`. Conteudo identico por construcao (MI-1).
- **Geradores** (`project-init`, `brain-map`, `claude-md-generator`, `project-structure-curator`) escrevem SO `AGENTS.md` + garantem o symlink (INV-2: nunca `Write`/`Edit` num path `CLAUDE.md`). `ensure-symlink` idempotente (INV-3). Copy-mode fallback p/ FS sem symlink (INV-6, `metadata.yaml#substrate_filename_mode`).
- **Grafo materializado inalterado** pela renomeacao (filename-agnostico — nenhum `node_id`/edge codifica "CLAUDE.md"; indice do Brain e output, nao node). Glob-exclude do `brain-map` ganha `AGENTS.md`.
- **Hook** (`brain_reverse_link_hook.py`): `is_brain_artifact` pula `AGENTS.md` alem de `CLAUDE.md` no indice do Brain (smoke-tested). Correcao de label: header canonico de `core/` tem **10 campos** (estava rotulado "9" — doutrina stale corrigida).

#### Adapters de hook por provider (hook canonico provider-agnostico)

- **Codex** (`providers/codex/`): `plugin.json` + `hooks.json` (`PostToolUse` + `Stop`, schema identico ao Claude, path relativo) + `hooks/codex_hook_adapter.py` (casca fina que normaliza `Stop`->`SessionEnd` e delega ao MESMO `.py` canonico). Codex e **co-primario** — hook live completo.
- **OpenCode** (`providers/opencode/`): `opencode.json` + `plugin/dimmy-dev.ts` (faz wrap do mesmo `.py` via `tool.execute.after` + `event:session.idle` usando Bun `$`). First-class com degradacao graciosa documentada na cobertura de hook.
- **Claude Code**: `hooks/hooks.json` inalterado em mecanismo (`PostToolUse` + `SessionEnd`, `${CLAUDE_PLUGIN_ROOT}`).
- **Conformance test verificado**: arquivo `core/` disparado como Claude (`PostToolUse` direto) e como Codex (via adapter) produz **headers byte-identicos** (10 campos). MI-1 provado empiricamente. Symlink read-through OK.

#### Frontmatter por provider — "adaptar nao e copiar"

- **`manifests/frontmatter-transforms.json`**: tabela canonica por-campo x por-provider. Frontmatter de agente/skill NAO e portavel as-is (schemas divergem): `tools` array->objeto/`permission` (OpenCode) / array-de-objetos em `agents/openai.yaml` (Codex); `color` nome->`#RRGGBB` (OpenCode) / `interface.brandColor` (Codex); `model` bare->`provider/model-id`; `identifier`->`name`; injetar `mode` (required no OpenCode); `argument-hint`/`allowed-tools`/`non_user_invocable`/`protocol_skill_role` sem equivalente de provider. Regra de **projecao seletiva**: skills `non_user_invocable` -> referencia consultavel, nao command exposto. **Validacao nativa do provider obrigatoria** pos-projecao.
- **`manifests/modules.json`**: 8 modulos canonicos targeting `[claude, opencode, codex]`.

#### Governanca

- **P10 (autoria humana exclusiva)** documentado em `git-ops` como SOBREPONDO o default de IA-footer de QUALQUER provider. O guardrail anti `Co-Authored-By` de IA ja cobre os tres.
- **Migracao unificada `v1.28.0-to-v1.29.0.md`** (breaking, human-gate em duas etapas, dry-run, rollback via `git tag`): converte `CLAUDE.md` gerados -> `AGENTS.md` + symlink (3 location types) + habilita OpenCode/Codex (opt-in). `metadata.yaml` ganha `substrate_filename_mode` + `multiprovider_enabled`.
- **Plugin-self pass**: o proprio plugin adota a doutrina nos seus `CLAUDE.md` (raiz + `_core/`) -> `AGENTS.md` + symlink, para ser desenvolvido sob qualquer provider.

## [1.28.0] - 2026-06-12

### Minor — Auditoria E2E pos-`/security`: propagacao completa da trinca transversal + fix de raiz no hook

Release minor de retificacao apos auditoria E2E sistematica das 12 categorias do plugin, fechando gaps de propagacao da feature `/security` (v1.27.0) e um defeito funcional de raiz no hook que afetava harness + system-planes + security. **17 findings** (3 P0 / 5 P1 / 6 P2 / 3 P3); 1 finding (`claude-md-global`) confirmado **falso-positivo** (bloco dinamico topic-agnostico). Auditoria executada inline (workflow multi-agente bloqueado por spend limit). Aprovado pelo operador (P0+P1+P2+P3).

#### P0 — Funcionais (quebram contrato operacional)

- **Hook dual-header eliminado na raiz (`hooks/brain_reverse_link_hook.py`):** `has_core_header()` passa a reconhecer headers ESPECIALIZADOS (que declaram `canonical_topic` / `core_artifact_id` sem `type: core_artifact`) -> o hook nao injeta mais um 2o frontmatter acima do header escrito por `briefing-harness` / `briefing-system-planes` / `briefing-security` (o dual-header gotcha sofrido empiricamente). Novo `CANONICAL_TOPIC_REMAP` remapeia `harness/` -> `harness_design`, `system-planes/` -> `system_planes` (security == canonico, sem remap). Validado via `py_compile` + 4 smoke-tests.
- **`wave-reviewer` categoria `canonical_core_consumption` (secao 5.12):** producer-consumer fechado — os findings `harness_canonical_not_consulted` / `system_planes_canonical_not_consulted` / `security_canonical_not_consulted` (severidade `critical`) agora tem DETECTOR (antes eram declarados em `skills/canonize` + `lens-16-risks` sem ninguem detectar). Enum `category` + `categories_explained` adicionados a `schemas/quality/wave-review-schema.md`. Principio 2 do agente atualizado.
- **6 lentes consumidoras de `core/system-planes/` wired (passo 4.4):** Lente 22 (primaria, tratamento completo) + 12 / 13 / 17 / 23 / 28 (nota por escopo de planes) ganham consulta condicional a `core/system-planes/` quando canonizado — espelho do passo Lente 21 -> `core/harness/` e Lente 16 -> `core/security/`. Antes: zero das 6 mencionava a pasta apesar do `/canonize` declarar consumo obrigatorio.

#### P1 — Gaps de propagacao da feature `/security`

- `_core/EMPIRICAL_PROTOCOL.md`: secao `canonical_topic: security` (espelho de `harness_design`/`system_planes`); tabela de distincao A-M vs dedicados atualizada (pasta, agente, skill protocolar).
- `skills/security-domains/SKILL.md`: tabela dos 12 `domain_id` canonicos kebab (vocabulario compartilhado por skill `--domain`, schema `domain_id`, agente).
- `_core/APP_GLOBAL_INSTRUCTIONS_TEMPLATE.md`: Secao 6.1 (canonized pointers) ganha `canonical_topic: security`.
- `/foresight` (skill `skills/foresight/SKILL.md` + agente `agents/briefing/briefing-foresight.md`): documenta E **implementa** a composicao com `/security` (alem de harness/system-planes) — o AGENTE nao tinha dispatch de composicao algum (gap pre-existente surfado na auditoria), fechado com secao + tabela de gatilhos. Gatilho de `/security` e o mais amplo (superficie de risco, nao so agentico).
- `agents/briefing/briefing-radar.md`: emite finding soft `security_posture_not_materialized` (medium, nao bloqueante) que `skills/readiness/SKILL.md` ja declarava (passo 4.6 novo).

#### P2/P3 — Documental + cosmetico

- `README.md`: skills **59 -> 61** (recontagem fisica: 53 publicas + 8 protocolares; baseline 57 nao contava `/deprecate` + `/lens-evidence-audit` adicionadas em v1.25.0).
- `CLAUDE.md` raiz: 5 skills ausentes adicionadas a arvore (`abstraction-foresight`, `abstraction-protocol`, `deprecate`, `lens-evidence-audit`, `portal-review`) + dedup de `claude-md`; 3 rows novas na tabela de cores (briefing-harness `green` / system-planes `blue` / security `red`).
- `_core/ARCHITECTURAL_PLAYBOOK/secoes/secao-06-skills-mapeamento.md`: rows harness / system-planes / security / quality / deprecate / lens-evidence-audit / portal-review.
- `templates/project-root-claude-md.md`: fluxo de trabalho ganha `/harness`, `/system-planes`, `/security`.
- `schemas/core/core-artifact-schema.md`: secao "Canonical topics especializados" (tabela topic -> pasta -> schema-filho -> agente -> nota de hook).
- `_core/CORE_FOLDER_PROTOCOL.md`: nota das 3 pastas canonicas de nome fixo (harness/system-planes/security).
- `.claude-plugin/plugin.json`: keywords + `security`, `owasp`, `threat-modeling`.

#### Falso positivo registrado

- `templates/app/claude-md-global.md` usa `{BLOCO_CANONIZED_POINTERS_DYNAMIC}` (resolvido dinamicamente pelo `claude-md-generator` via `reverse_index`, **topic-agnostico**) — artefatos `security` fluem automaticamente; a enumeracao literal de topics vive so no `_core` source (atualizado neste release). Nenhum edit necessario no template materializado.

### Migration impact

```yaml
materialized_impact:
  affects_materialized_projects: true
  migration_required: true
  migration_complexity: low
  breaking_changes: []
  additive_changes:
    - "Fix do hook beneficia apenas WRITES FUTUROS em core/harness|system-planes|security — projetos com headers ja normalizados manualmente (caso ja observado em campo) nao precisam de acao."
    - "wave-reviewer categoria canonical_core_consumption: so dispara quando a pasta core/ existe E foi canonizada (pointed_from_briefing: true); projetos sem essas pastas nao veem mudanca."
    - "6 lentes ganham passo 4.4 condicional (no-op sem core/system-planes/ canonizado)."
    - "briefing-radar finding security_posture_not_materialized: soft, nunca forca readiness_score 0.0."
    - "Marcadores de versao sincronizados para v1.28.0 (plugin.json, CLAUDE.md, ARCHITECTURAL_PLAYBOOK.md, README.md, GUIDE.md)."
  rollback_guidance: trivial
  affected_projects: "projetos materializados em v1.27.0 migram incrementalmente — auto-update de marcadores de versao em CLAUDE.md raiz via project-structure-curator no proximo /brain-map rebuild."
```

Migracao: `migrations/v1.27.0-to-v1.28.0.md`.

---

## [1.27.0] - 2026-06-12

### Minor — Security Posture Designer (`/security`) — terceira capacidade transversal opt-in

Release minor introduzindo a **terceira capacidade transversal** que materializa verdade empirica em `core/` antes da modelagem, ao lado do Cognitive Harness Designer (`/harness`, v1.21.0+) e do System Integration Planes Designer (`/system-planes`, v1.21.0+). Diferente da trinca agentica, o `/security` aplica-se a **qualquer arquetipo de projeto** (nao so agentico). Concebido a partir da experiencia empirica de materializar + canonizar `core/security/` no projeto Soul Inbox (15 docs / ~330 medidas). Aprovado pelo operador.

#### Contexto

Projetos reais acumulam superficie de risco (RLS/owner-isolation, nao-exposicao de chaves server-only, abuso/rate-limit, DoS financeiro, prompt injection, sanitizacao, CORS, code-execution sandbox, compliance) que precisa ser mapeada **antes** da modelagem para alimentar a Lente 16 (Riscos) com lastro empirico denso. As capacidades `/harness` (interno-por-agente) e `/system-planes` (fronteiras-externas) nao cobrem a **postura de seguranca acionavel transversal** que atravessa ambos + a app web. O `/security` fecha esse gap como sintese senior cybersecurity foresight.

#### Bloco 1 — Feature nova (5 arquivos novos)

- **`skills/security/SKILL.md`** — comando `/security` (Security Posture Designer). Modos `list` / `enrich` / `enrich --domain=<id>` / `refresh`. Distincao canonica vs `/harness` e `/system-planes` + posicao na pipeline (apos harness/system-planes, antes de readiness).
- **`skills/security-domains/SKILL.md`** — skill protocolar canonica (`non_user_invocable: true`, `protocol_skill_role: internal_canonical_reference`). Taxonomia-ancora NAO-limitante: **12 Security Domains** applicability-gated + 3 frameworks transversais globais (`_threat-model` STRIDE, `_transversal-invariants`, `_owasp-coverage` Web/API/LLM Top 10) + escalas P0/P1/P2 + status declarado/foresight + anti-padroes transversais + foresight prompts canonicos + doutrina foresight-gap-nao-silenciado + matriz Domain x Lente consumidora.
- **`agents/briefing/briefing-security.md`** — agente escritor (model: opus, color: red). Postura explicita de **senior cybersecurity foresight analyst**. Le briefing + todo `core/` (incl. `core/harness/` Permission/Control e `core/system-planes/` Edge/Identity/Action/HITL/Cross-Cutting como insumos). Postura GDD + Schema-First Multi-Lente + foresight. Sistematizacao Preview com human-gate.
- **`schemas/core/security-artifact-schema.md`** — schema canonico dos artefatos `core/security/` (especializa `core-artifact-schema`). Header: `canonical_topic: security`, `security_doc_kind` (readme/threat_model/transversal_invariants/owasp_coverage/domain), `domain_id`, `applicability_status`, `enrichment_status`. Escalas P0/P1/P2 + regras de validacao + doutrina foresight-gap.
- **`templates/core/security-readme.md` + `templates/core/security-domain.md`** — templates de materializacao.

#### Bloco 2 — Wiring na pipeline canonica

- **`skills/canonize/SKILL.md`** — `canonical_topic: security` adicionado a tabela de topicos suportados + secao "Canonization especifica de `core/security/` (v1.27.0+)" (apontamento "Postura de Seguranca / Security Posture", edges `empirical_anchor` + `references` de lens-16 e 28/20/17/12/14/23/21, doutrina foresight-gap) + referencias.
- **`agents/modeling/wave-1/lens-16-risks.md`** — passo 4.7 novo: consulta obrigatoria a `core/security/` quando canonizado (Lente 16 e a consumidora primaria). Finding `security_canonical_not_consulted` severidade `critical` se ignorar.
- **`skills/readiness/SKILL.md`** — recomendacao soft `security_posture_not_materialized` (severidade `medium`, **nao bloqueante**) no escopo `briefing` quando projeto tem superficie de risco e `core/security/` ausente. Trinca transversal recomendada: `/harness` -> `/system-planes` -> `/security`.

#### Bloco 3 — Documentacao (PLAYBOOK + BRIEFING + GUIDE + README + CLAUDE.md)

- **`_core/PLUGIN_BRIEFING/parts/05-operacao-e-meta.md`** — paragrafo canonico novo "Security Posture Designer como terceira capacidade transversal opt-in (v1.27.0)".
- **`_core/ARCHITECTURAL_PLAYBOOK/secoes/secao-04-fases-do-plugin.md`** — `briefing-security` adicionado aos agentes da fase Briefing; **`secao-02-estrutura-pastas-plugin.md`** — arvore de agentes (6->7 briefing + `briefing-security.md`); **`_core/ARCHITECTURAL_PLAYBOOK.md`** — marcador de versao bumped.
- **`GUIDE.md`** — secao 1.7.3 "Security Posture Designer — `/security`" (EDD renumerada para 1.7.4); intro do 1.7 ajustada (quarta capacidade transversal, aplica a qualquer arquetipo).
- **`README.md`** — fase Briefing 6->7 agentes; row `/security` na tabela de comandos; skill count 57->59; `## Versao` -> v1.27.0.
- **`CLAUDE.md` raiz** — narrativa v1.27.0+ na linha de versao; arvore de skills (`security/` + `security-domains/`); contagem de agentes 72->73 + briefing 6->7.

#### Bloco 4 — Marcadores de versao sincronizados (1.26.0 -> 1.27.0)

`plugin.json`, `CLAUDE.md` raiz, `_core/ARCHITECTURAL_PLAYBOOK.md`, `README.md`, `GUIDE.md` — os 5 espelhos canonicos do `--version-marker-audit`.

### Migration impact

```yaml
materialized_impact:
  affects_materialized_projects: true
  migration_required: true
  migration_complexity: low
  breaking_changes: []
  additive_changes:
    - "Nova capacidade opt-in /security — projeto que nunca invoca o comando nao tem core/security/ materializado e nao e afetado."
    - "Lente 16 Risks ganha passo 4.7 condicional — so dispara quando core/security/ existe E foi canonizado; projetos sem core/security/ nao veem mudanca."
    - "/readiness ganha recomendacao soft security_posture_not_materialized (medium, nao bloqueante) — nunca bloqueia transicao."
    - "canonical_topic security suportado por /canonize."
    - "Marcadores de versao sincronizados em plugin.json, CLAUDE.md, _core/ARCHITECTURAL_PLAYBOOK.md, README.md, GUIDE.md para v1.27.0."
  rollback_guidance: trivial
  affected_projects: "projetos materializados em v1.26.0 migram incrementalmente — auto-update de marcadores de versao em CLAUDE.md raiz via project-structure-curator no proximo /brain-map rebuild. Para fechar brechas de seguranca no core/ antes da modelagem, recomenda-se (opt-in) rodar /security enrich apos /harness + /system-planes e antes de /readiness."
```

Migracao: `migrations/v1.26.0-to-v1.27.0.md`.

---

## [1.26.0] - 2026-06-02

### Minor — Lens 32 integrada na Phase 2 (Phase 2 cobre agora 15 lentes)

Release minor consolidando a integracao completa da Lens 32 (Static Code Quality, v1.23.0+) na pipeline canonica de modelagem pos-Stack Gate, fechando o gap de integracao identificado via auditoria sistematica dos 15 pontos de integracao da lente. Blocos 1+2+3+4+5+6 autorizados pelo operador.

#### Contexto

Lens 32 nasceu em v1.23.0 cobrindo metricas estaticas de qualidade de codigo (cyclomatic, cognitive, module/function size, nesting, maintainability, duplication, tooling) e estava operacionalmente funcional desde entao — agente, schema, Portal, DAG canonico com 13 eixos, axis-cross, taxonomy, impl-reviewer integrado com findings static_quality_threshold_violation/_warning, GUIDE.md mencionando /quality skill e /phase2 lens-32, skill /quality invocavel. Porem **a integracao narrativa ficou parcial**: `MODELING_AND_STACK_PIPELINE.md`, `PLUGIN_BRIEFING/parts/02-fases.md`, `CLAUDE.md` raiz e `phase-2-orchestrator.md` listavam Onda 8 com 4 lentes (8, 18, 26, 30) e Phase 2 com 14 lentes (3, 7, 8, 10, 11, 12, 13, 17, 21, 22, 23, 25, 26, 31), sem mencionar Lens 32. Auditoria identificou 7 gaps de integracao (3 criticos / 3 medios / 1 baixo).

#### Bloco 1 — Correcoes narrativas criticas (drift narrativo zerado)

- **G1**: `_core/MODELING_AND_STACK_PIPELINE.md` — secao "### Onda 8 — Validação, evolução e operação humana" agora declara fluxo `8 → 18 → 26 → 30 → 32` com paragrafo descritivo expandido para Static Code Quality (distincao canonica vs Lens 8: estaticas vs dinamicas). Resumo visual atualizado: `Onda 8 (Validação e continuidade): DAG → 8 → 18 → 26 → 30 → 32 → Wave Review`.
- **G2**: `_core/PLUGIN_BRIEFING/parts/02-fases.md` — tabela de ondas atualiza linha Onda 8 incluindo "Static Code Quality (v1.23.0+)" + linha Fase 2 declarando "15 lentes (v1.26.0+)" com Lens 32 explicita. Pre-condicao dos gates tambem atualizada com referencia ao novo numero.
- **G3**: `CLAUDE.md` raiz — tabela de ondas linha 167 atualizada de `| 8 | 8, 18, 26, 30 | ... |` para `| 8 | 8, 18, 26, 30, 32 | Validacao e continuidade (tests, evolution, analytics, support, static code quality v1.23.0+) |`. Linha Phase 2 atualizada para "15 lentes (v1.26.0+)" com detalhamento operacional.

#### Bloco 2 — Lens 32 entra na Phase 2 (15 lentes canonicas)

- **G4**: `agents/modeling/phase-2/phase-2-orchestrator.md` — description bumped para "15 lentes (v1.26.0+)", todas as ocorrencias de "14 lentes" substituidas por "15 lentes (v1.26.0+)". Tabela canonica das lentes Phase 2 ganha linha 15: `| 32 | Static Code Quality (v1.26.0+) | Ferramenta concreta (SonarQube/SonarCloud/Qodana/CodeClimate/CodeScene/Codacy/DeepSource/Better Code Hub/hybrid) + plugins linguagem-especificos + integracao CI/CD per provider + gates pre-merge concretos + trend dashboard + hotspot detection + Static Quality Owner |`. Sequencia recomendada de Phase 2 ganha posicao 15 (Lens 32) explicando dependencias: stack completa (linguagens via 22/23/8) + Release Engineering (provider CI/CD em 25) + Observabilidade (trend dashboard via 17).
- **G5**: `_core/ARCHITECTURAL_PLAYBOOK/secoes/secao-04-fases-do-plugin.md` — Stack Gate instrucoes estrategicas atualizadas de "14 lentes que precisam de fase 2" para "15 lentes (v1.26.0+ — anteriormente 14, Lens 32 Static Code Quality adicionada)". Secao "#### Fase 2 das 15 lentes (v1.26.0+) e Onda 8" renomeada e expandida: declara explicitamente lista (3, 7, 8, 10, 11, 12, 13, 17, 21, 22, 23, 25, 26, 31, **32**), explica racional (static_analysis_tool tem opcoes concretas pos-Stack Gate, plugins linguagem-especificos dependem do stack, gates CI/CD dependem do provider). Onda 8 declara cinco lentes (8, 18, 26, 30, **32**) com Lens 32 destacada. Note que lentes 8, 26 E 32 aparecem em ambos os fluxos (Onda 8 + Phase 2).
- **G6**: `_core/MODELING_AND_STACK_PIPELINE.md` — secao "Lentes que imprescindivelmente passam por fase 2 após Stack Gate" ganha bloco para Lens 32 com detalhamento operacional completo (ferramentas, plugins per linguagem, CI/CD per provider, gates, trend dashboard, hotspot detection, Static Quality Owner). Mensagem final "14 lentes" -> "15 lentes (v1.26.0+ — Lens 32 adicionada)". Etapas 10 e 11 + Saida tambem atualizadas (32 lentes total, 15 Phase 2).
- **G7**: `agents/modeling/wave-8/lens-32-static-code-quality.md` — Posicao na Pipeline atualizada de "Fase 2 pos-Stack Gate: Sim — Stack Gate decide ferramenta concreta (SonarQube, CodeClimate, etc.)." para declaracao expandida explicita: **"Sim — OBRIGATORIA desde v1.26.0+"** + lista de ferramentas + plugins linguagem-especificos + providers CI/CD + gates + trend dashboard + hotspot detection + Static Quality Owner + posicao 15 na sequencia do phase-2-orchestrator.
- **G8**: `schemas/modeling/per-lens/lens-32-schema.md` — frontmatter ganha campo `**Phase 2 required:** true (v1.26.0+ — Lens 32 entrou na lista canonica das 15 lentes que recebem delta Phase 2, anteriormente 14)`. Secao "Fase 2 (pos-Stack Gate)" reescrita como "Fase 2 (pos-Stack Gate) — OBRIGATORIA desde v1.26.0+" com detalhamento operacional completo: lista de ferramentas (8 plataformas), plugins linguagem-especificos (11 linguagens), integracao CI/CD per provider (5 providers), gates pre-merge concretos, trend dashboard, hotspot detection, Static Quality Owner, posicao na sequencia Phase 2.

#### Bloco 3 — Cosmeticos

- **G9**: `README.md` — diagrama ASCII do pipeline visual atualizado: linha Onda 8 agora declara `→ Static Code Quality (v1.23.0+) → Wave Review` e Phase 2 declara "**15 lentes** contextualizadas em v1.26.0+".
- **G10**: `GUIDE.md` — tabela Wave 8 ja declarava Static Code Quality corretamente (cosmetico ja resolvido em v1.23.0); linha Phase 2 atualizada de "14 lentes ganham segunda passada" para "**15 lentes (v1.26.0+)** ganham segunda passada com stack concreta — adiciona Lens 32 (ferramenta concreta de analise estatica + plugins linguagem-especificos + gates CI/CD per provider)". Secao "Phase 2" expandida de "as 14 lentes elegiveis" para "as **15 lentes (v1.26.0+)** elegiveis" + Onda 8 mencao a "static code quality v1.23.0+".

### Migration impact

```yaml
materialized_impact:
  affects_materialized_projects: true
  migration_required: true
  migration_complexity: low
  breaking_changes: []
  additive_changes:
    - "Lens 32 entra na lista canonica das lentes Phase 2 — projetos que ja modelaram Lens 32 em Fase 1 podem opcionalmente rodar /phase2 lens-32 apos Stack Gate concluido para gerar delta com ferramenta concreta."
    - "Narrativa de Onda 8 atualizada em todos os arquivos canonicos para incluir Lens 32 (Static Code Quality)."
    - "phase-2-orchestrator.md tabela bumped de 14 para 15 lentes."
    - "schema lens-32-schema.md declara explicitamente Phase 2 obrigatoria."
    - "Marcadores de versao do plugin sincronizados em plugin.json, CLAUDE.md, _core/ARCHITECTURAL_PLAYBOOK.md, README.md, GUIDE.md para v1.26.0."
  rollback_guidance: trivial
  affected_projects: projetos materializados em v1.25.0 podem migrar incrementalmente — auto-update de marcadores de versao em CLAUDE.md raiz via project-structure-curator no proximo /brain-map rebuild; se projeto ja modelou Lens 32 e ja concluiu Stack Gate, recomenda-se rodar /phase2 lens-32 (opt-in) para gerar delta pos-Stack Gate.
```

Migracao: `migrations/v1.25.0-to-v1.26.0.md`.

---

## [1.25.0] - 2026-06-02

### Minor — Auditoria E2E retificada + 4 novos modos `/plugin-coherence-check` + 2 skills novas + cross_lens_invariants

Release minor consolidando os 24 gaps identificados na auditoria E2E sistematica das 15 categorias do plugin pos-v1.24.1 + 5 capabilities de foresight cirurgico (Blocos A + B + C autorizados pelo operador).

#### Bloco A — Patches cosmeticos criticos (drift declarativo zerado)

- **A1-A3**: marcadores de versao do plugin sincronizados em todos os espelhos canonicos vivos — `plugin.json` (v1.25.0), `CLAUDE.md` raiz (linha `**Versao:** 1.25.0`), `_core/ARCHITECTURAL_PLAYBOOK.md` (linha `**Plugin atual:** 1.25.0`), `README.md` (contagens reais 72 agentes / 57 skills / 34 migrations / 32 lentes). Anteriormente PLAYBOOK e CLAUDE.md declaravam v1.23.0 enquanto plugin.json ja era v1.24.1 — drift critico entre 3 espelhos canonicos vivos (gaps C1-G1, C1-G2, C4-G6).
- **A4-A6**: PLAYBOOK §2 ganha 4 agentes ausentes na listagem estrutural — `portal-reviewer` v1.11.0+ (5° agente quality/), `briefing-harness` + `briefing-system-planes` v1.21.0+ (5° e 6° agentes briefing/), `impl-eval-executor` v1.21.0+ (6° agente implementing/), `abstraction-foresight` em modeling/. Drift entre PLAYBOOK §2 e CLAUDE.md raiz (que declarava contagens corretas) eliminado (gaps C4-G1, C4-G2, C4-G3).
- **A7**: Lente 32 (Static Code Quality, v1.23.0+) — Princípio 1 reescrito de `**Fidelidade total ao Framework de Modelagem.**` para `**Fidelidade total ao Portal canonico (v1.13.0+).**`. Texto anterior contradizia doutrina canonica corrente — MODELING_FRAMEWORK.md esta DEPRECATED desde v1.13.0 (sunset v2.0.0). Padrao Portal-first canonico agora se aplica a todas as 32 lentes (gap C2-G1).
- **A8**: Princípio 8 da Lente 32 expandido para padrao Grupo A canonico (P18 + P19 com gramatica de fragmentacao coesa por `phases/` ou `parts/` quando substrato cresce acima de 20k tokens), alinhado com Lens 8 e Lens 18 (gap C2-G2).
- **A9**: Lente 8 (Tests) ganha "Relacao irma: Lente 32" formalizada em Posicao na Pipeline com reciprocidade canonica (anteriormente apenas Lente 32 declarava — drift de reciprocidade) (gap C8-G1).
- **A10**: skill `/portal-review` ganha argumento `--scan-projects` exposto explicitamente no SKILL.md (anteriormente apenas implicito no agente) (gap C11-G1).
- **A11**: skill `/foresight` documenta composicao com `briefing-harness` + `briefing-system-planes` explicitamente (anteriormente comportamento implicito do `briefing-foresight` — operador podia nao saber que `/foresight` cobre cognitive harness por composicao) (gap C12-G1).
- **A12**: `migrations/README.md` ganha `total_migrations: 34` recontagem canonica via Glob (anteriormente `30` defasado — gap C6-G1).
- **A13**: README.md ganha recontagem canonica de skills via Glob (57 reais).
- **A14**: `schemas/sdd/stochastic-spec-schema.md` ganha secao `## Gatilho de Geracao (v1.25.0+)` declarando invariante condicional: spec stochastic e gerada SE E SOMENTE SE fatia tem componentes estocasticos (Lente 21 declara `llm_posture != none` OR `eval_strategy != none` OR `agentic_workflows != none` OR briefing menciona componentes IA/agentic). Finding `stochastic_spec_orphan` severidade medium quando gerada em fatia puramente deterministica (gap C9-G1).
- **A15**: `_core/APP_GLOBAL_INSTRUCTIONS_TEMPLATE.md` confirmado materializado (audit do gap C10-G1).
- **C3-G1**: nota canonica explicita sobre ausencia de pasta `commands/` formalizada em PLAYBOOK §2 + CLAUDE.md raiz — plugin opera 100% via `skills/<nome>/SKILL.md` (cada SKILL.md tem frontmatter `description` + `argument-hint` + `allowed-tools` consumido pelo Claude Code como definicao de comando). Esclarecimento previne developers novos de tentarem materializar capability via `commands/` por convencao implicita.

#### Bloco B — Capabilities novas (foresight)

- **B1**: `/plugin-coherence-check --version-marker-audit` (Categoria R) — finding `plugin_version_marker_drift` severidade high detecta drift entre `plugin.json#version`, `CLAUDE.md#Versao`, `_core/ARCHITECTURAL_PLAYBOOK.md#Plugin atual`, `README.md`, `GUIDE.md#Versao do plugin`. Sub-categorias: `version_drift_claude_md`, `version_drift_playbook`, `version_drift_readme`, `version_drift_guide`. Severidade escalada para `critical` quando plugin.json sozinho contra todos os outros (sinal de release nao completo). Resolve C1-G1/G2/C4-G6 mecanicamente em auditorias futuras.
- **B2**: `/plugin-coherence-check --orphan-skills` (Categoria S) — finding `orphan_skill_marker` severidade medium detecta skills publicas (`non_user_invocable: false`) sem consumidor em agentes/docs/outras skills. Sub-categorias: `skill_unreferenced_in_docs`, `skill_invokes_missing_agent`, `skill_missing_marker`. Excecoes: 7 skills protocolares (`non_user_invocable: true` + `protocol_skill_role: internal_canonical_reference`).
- **B3**: skill `/lens-evidence-audit` nova — audita evidencia canonica de lentes modeladas em projeto materializado: `evidence.graph_snapshot.run_id` presente, edges `consults_canonical` para Portal taxonomy+axis-cross, `_dag.md` lido como input, ancoragem reversa em specs/tasks downstream. 5 findings novos: `lens_evidence_missing` critical, `lens_portal_consultation_missing` high, `lens_dag_input_missing` high, `lens_no_consumers` medium, `lens_run_id_stale` low. Detecta lentes "vazias" (sem genealogia) e "ilhas" (sem rota descendente). Argumentos: `wave-N`, `lens-NN`, `--all`, `--strict`.
- **B4**: skill `/deprecate <path> [--reason] [--successor] [--severity]` nova — **lifecycle terminal canonico**. Marca artefato do Brain como deprecated com frontmatter completo (`deprecated_at`, `deprecation_reason`, `successor_ref`, `deprecated_in_briefing_version`, `deprecated_in_plugin_version`, `deprecated_severity`), atualiza grafo materializado com status terminal (`node_index[].status = "deprecated"`, edges `deprecated_in_favor_of` ou `terminal_deprecated`), preserva rastreabilidade historica integral (NUNCA destrutiva — apenas anota). Finding novo `deprecated_anchor_consumed` no wave-reviewer/spec-reviewer/gap-radar com sub-categorias: `deprecated_anchor_consumed_with_successor` medium, `deprecated_anchor_consumed_terminal` high. Human-gate em duas etapas obrigatorio. Suporta `--cascade-cohesive` para artefatos com fragmentacao P19.
- **B5**: `/plugin-coherence-check --migration-index-audit` (Categoria T) — formaliza drift bidirecional entre `migrations/README.md` indice e arquivos fisicos. Findings: `migration_file_orphan` (arquivo sem entry — severidade high), `migration_index_orphan` (entry sem arquivo — severidade critical). Estende Categoria G existente.
- **B6**: schemas `lens-08-schema.md` + `lens-21-schema.md` + `lens-32-schema.md` ganham campo `cross_lens_invariants[]` declarando relacao sister/collaborator/consumer entre lentes com `canonical_axes[]` (eixos exclusivos) + `forbidden_axes_overlap[]` (eixos pertencentes a lente irma). Wave-reviewer ganha 3 findings novos: `tdd_edd_duplication` severidade high (sobreposicao Lens 8 ↔ Lens 21 — TDD+EDD duplicado), `tdd_static_duplication` severidade medium (Lens 8 ↔ Lens 32 — dinamica vs estatica duplicada), `cross_lens_invariant_violation` severidade conforme invariante.
- **B7**: Princípio 8 da Lens 32 expandido para padrao P18 + P19 com gramatica de fragmentacao coesa (`phases/` ou `parts/`).
- **B8**: templates `system-plane.md` archetypal — deferido para v1.26.0 (capability planejada mas nao crítica para v1.25.0).
- **B9**: marcacao positiva `non_user_invocable: false` + `protocol_skill_role: public_invocable` propagada em todas as **50 skills publicas invocaveis** (anteriormente ausencia = publica por convencao implicita — agora marcador positivo permite auditoria estrutural explicita via `--orphan-skills` e finding `skill_missing_marker`). 7 skills protocolares mantem `non_user_invocable: true` + `protocol_skill_role: internal_canonical_reference` introduzido em v1.24.0+.
- **B10**: `decision-axes-gate` agent ganha passo explicito de propagacao `abstraction-decisions-wave-{N}.md` → `_dag.md` com campo novo `axis_origin: canonical | abstraction_decision | dag_branch_extension` (anteriormente apenas `axis_source` — `axis_origin` adicionado por simetria, facilita wave-reviewer e plugin-coherence-check distinguir origem).
- **B11**: `/plugin-coherence-check --materialized-claude-md` (Categoria U) — finding `materialized_claude_md_drift` audita CLAUDE.md de projeto materializado contra estado real do Brain. 4 sub-categorias: `claude_md_plugin_version_lag` high, `claude_md_briefing_version_lag` medium, `claude_md_structure_drift` medium, `claude_md_core_table_drift` medium.

#### Bloco C — Decisoes dependentes resolvidas

- **C1 — Enforcement automatico de bump:** opcao **hibrida** adotada. `self-improve` mantem human-gate em duas etapas (Principio Inviolavel 1 preservado), mas ganha **deteccao proativa** via `--version-marker-audit` (Categoria R). Quando self-improve bumpa `plugin.json`, propoe automaticamente atualizacao dos espelhos canonicos em etapa de aprovacao consolidada (`CLAUDE.md`, `_core/ARCHITECTURAL_PLAYBOOK.md`, `README.md`, `GUIDE.md`). Eliminacao mecanica do drift cosmetico no proximo bump.
- **C2 — Realocacao skills protocolares para `skills/_protocols/`:** mantida planejada para v2.0.0 (junto com sunset do MODELING_FRAMEWORK.md). Em v1.25.0 apenas reforco da marcacao canonica `non_user_invocable: true` + `protocol_skill_role: internal_canonical_reference` (mantida desde v1.24.0+). Adiamento por consistencia narrativa — operador valida em v2.0.0 conjunto completo de breaking changes.

### Migration impact

```yaml
materialized_impact:
  affects_materialized_projects: true
  migration_required: true
  migration_complexity: low
  breaking_changes: []
  additive_changes:
    - "Marcadores de versao do plugin sincronizados (cosmetico, sem ruptura operacional)."
    - "PLAYBOOK §2 ganha 4 agentes listados (sem mudanca de comportamento)."
    - "Lente 32 Principio 1 reescrito para Portal-first (sem ruptura — Portal ja era fonte canonica desde v1.13.0)."
    - "4 novos modos de /plugin-coherence-check (--version-marker-audit, --orphan-skills, --migration-index-audit, --materialized-claude-md) — opt-in puro."
    - "2 skills novas: /lens-evidence-audit + /deprecate (capabilities novas opt-in puro)."
    - "Schemas lens-08/lens-21/lens-32 ganham cross_lens_invariants[] (campo aditivo)."
    - "Wave-reviewer ganha 3 findings novos (tdd_edd_duplication, tdd_static_duplication, cross_lens_invariant_violation) — detecta automaticamente, nao bloqueia projetos existentes salvo sobreposicao real."
    - "50 skills publicas ganham non_user_invocable: false + protocol_skill_role: public_invocable (marcador positivo aditivo)."
    - "Schema stochastic-spec ganha secao Gatilho de Geracao (clarificacao operacional sem ruptura)."
    - "skill /portal-review ganha --scan-projects (argumento aditivo)."
    - "skill /foresight ganha documentacao de composicao com /harness + /system-planes (sem ruptura — comportamento ja existente)."
  rollback_guidance: trivial
  affected_projects: projetos materializados em v1.24.1 podem migrar incrementalmente — apenas auto-update de marcadores de versao em CLAUDE.md raiz via project-structure-curator no proximo /brain-map rebuild
```

Migracao: `migrations/v1.24.1-to-v1.25.0.md`.

---

## [1.24.1] - 2026-06-02

### Patch — Cosmeticos pos-closeout v1.24.0 (G10, G12, G13, G14 da auditoria E2E)

Patch puramente documental fechando 4 cosmeticos:
- G10: `briefing-resolver` documentado em CLAUDE.md como agente delegado por `briefing-ingest` (sem skill invocavel direta).
- G12: `marketplace.json` convencao confirmada (vive em `local-marketplace/.claude-plugin/`, nao no plugin).
- G13: `PROTOCOLO_SINCRONIA_BIDIRECIONAL_PORTAL_DAG.md` confirmado materializado (Glob truncado anteriormente).
- G14: `_core/MODELING_FRAMEWORK/` sunset v2.0.0 ja documentado em DEPRECATED.md.

Sem mudancas estruturais. Migracao bump-only.

### Migration impact

```yaml
materialized_impact:
  affects_materialized_projects: false
  migration_required: bump_only
  breaking_changes: []
  additive_changes: []
  rollback_guidance: trivial
```

Migracao: `migrations/v1.24.0-to-v1.24.1.md`.

---

## [1.24.0] - 2026-06-02

### Minor — Doutrina retificada do Strategic Mapping (5 invariantes da agnose ao projeto) + closeout v1.21.0 + sweep 31 lentes Portal-first

Release **MINOR** que fecha 4 frentes interligadas identificadas em auditoria E2E (operador, 2026-06-02). Estrutural mas backward-compatible para projetos materializados sem SM canonizado.

### Doutrina retificada — Strategic Mapping como camada paralela agnostica permanente

`_core/STRATEGIC_MAPPING_PROTOCOL.md` bumpa para **v2.0.0** com doutrina canonica corrigida. Versoes 1.0.0-1.2.0 declaravam Strategic Mapping (SM) como **canonizavel via `/canonize`** com edges `empirical_anchor` materializados no grafo — esquema **descontinuado** em v2.0.0 retificando para a intencao original do operador: SM e **camada paralela transversal agnostica ao projeto**. Extrai conhecimento que nasceu no contexto do projeto (taxonomias, decomposicoes analiticas, positioning landscapes, segmentation matrices, stack options) para **uso externo em outros contextos, outros projetos, outras finalidades** — completamente fora do escopo do projeto onde nasceu.

**Os 5 invariantes da agnose ao projeto (canonicos, inviolaveis):**

1. **NAO e canonizavel.** SM NUNCA sera apontado pelo briefing. `/canonize` e `/ingest --from-core` nao operam sobre `_strategic/`.
2. **NAO e mapeado no Brain.** `brain-map` v1.24.0+ exclui `_strategic/**` da varredura. `_graph/edges.yaml` + `_graph/index.yaml` nao contem nodes nem edges referenciando `_strategic/`.
3. **NAO entra na pipeline canonica.** Lentes de modelagem nao consultam `_strategic/` como input. Specs SDD nao referenciam. Tasks nao ancoram. Gates nao deliberam.
4. **NAO entra em radar de gaps.** `/radar`, `/readiness`, `/sync`, `/status`, `/plugin-coherence-check` excluem explicitamente `_strategic/` do escopo de varredura.
5. **NAO afeta versionamento ou migracao do projeto.** Mudancas em `_strategic/` nao bumpam briefing, nao demandam revisao de modelagem, nao geram bug-log.

### Lens-21 (Harness) consome skills protocolares canonicas (G1 da auditoria E2E)

Passo 4.7 NOVO no `agents/modeling/wave-6/lens-21-harness.md` — consulta obrigatoria a 3 skills protocolares canonicas introduzidas em v1.21.0:

- `skills/harness-9-dimensions/SKILL.md` — 9 Harness Dimensions + 69 sub-itens + 10 principios transversais + 11 mecanismos transversais.
- `skills/agent-evaluation-protocol/SKILL.md` — EDD com 4 dimensoes ortogonais + 3 modos de julgamento + 5 categorias de golden + Multi-Judge Majority Voting.
- `skills/harness-integration-planes/SKILL.md` — 14 Integration Planes (consulta condicional).

Principio 1 da Lente 21 reescrito de "Fidelidade total ao Framework de Modelagem" (MODELING_FRAMEWORK DEPRECATED desde v1.13.0) para "Fidelidade total ao Portal canonico + skills protocolares (v1.24.0+)". Trinca v1.21.0 (`briefing-harness` + `briefing-system-planes` + `impl-eval-executor`) finalmente fecha com Lente 21 como consumidor primario declarado.

### Sweep 31 lentes Portal-first (G3 da auditoria E2E)

Todas as 31 lentes pre-existentes (exceto lens-21 ajustada manualmente e lens-32 que ja nasceu Portal-first) tem principio 1 reescrito via script `sweep_lenses.py`: 30 atualizacoes. 13 lentes do Grupo B (P18 per-aplicacao) tem principio 8 atualizado para referenciar `_core/MODELING_PORTAL/` em vez de `_core/MODELING_FRAMEWORK.md` deprecated. Bloco "Conteudo Integral da Lente" permanece como **fallback transitional historico** para projetos materializados pre-v1.13.0, mas Portal prevalece quando materializado (todas as 32 lentes em v1.13.0+ ja tem Portal).

### Invariante canonica no edge-schema (G4 retificado da auditoria E2E)

Auditoria E2E inicial sugeriu adicionar `_strategic/` como destino valido de `empirical_anchor` — clarificacao do operador inverteu o entendimento: SM NUNCA gera empirical_anchor (Invariante 2 da agnose). `schemas/_graph/edge-schema.md` ganha invariante canonica declarando explicitamente que `_strategic/{slug-mapping}/` **NAO** e destino valido. Exclusao defense-in-depth aplicada em: `brain-map` (passo 3.5), `gap-radar` (passo 7.1), `briefing-radar` (passo 4.8), `wave-reviewer` (principio 7), `/radar` (passo 8).

### Skills protocolares com marcacao canonica (G7 da auditoria E2E)

As 7 skills protocolares internas (`harness-9-dimensions`, `harness-integration-planes`, `agent-evaluation-protocol`, `foresight-presentation`, `strategic-abstraction`, `strategic-abstraction-audit`, `strategic-mapping-folder-structure`) ganham campo canonico no frontmatter:

- `non_user_invocable: true`
- `protocol_skill_role: internal_canonical_reference`

Decisao: NAO mover para namespace `skills/_protocols/` em v1.24.0 — paths sao referenciados por 30+ agentes; mover quebraria runtime sem ganho operacional imediato. Marcacao no frontmatter + finding novo em `plugin-coherence-check` (`protocol_skill_contract_drift`) garante deteccao de drift. Migracao futura para namespace dedicado planejada para v2.0.0 com mudanca coordenada de todos os consumidores.

### Changed

- `_core/STRATEGIC_MAPPING_PROTOCOL.md` bumpa para v2.0.0 (doutrina retificada).
- `agents/transversal/strategic-mapper.md` — proposito + principio 5 + anti-padroes + output reescritos para refletir agnose; entrada de versionamento v2.0.0.
- `agents/transversal/strategic-definer.md` — proposito atualizado declarando heranca da agnose do mapping pai.
- `agents/modeling/wave-6/lens-21-harness.md` — principio 1 + 8 reescritos; passo 4.7 NOVO (consulta a skills protocolares).
- **30 agentes de lente** (todas exceto lens-21 e lens-32) — principio 1 reescrito para Portal-first.
- **13 agentes de lente** (Grupo B P18) — principio 8 atualizado para Portal canonico.
- `agents/transversal/brain-map.md` — passo 3.5 reescrito (`_strategic/` EXCLUIDO da varredura).
- `agents/quality/wave-reviewer.md` — categoria `static_quality_threshold_coverage` + principio 7 (exclusao `_strategic/`).
- `agents/quality/portal-reviewer.md` — descoberta de Lente 32 via Glob.
- `agents/briefing/briefing-radar.md` — passo 4.8 NOVO (`_strategic/` EXCLUIDO).
- `agents/transversal/gap-radar.md` — passo 7.1 NOVO (`_strategic/` EXCLUIDO).
- `skills/radar/SKILL.md` — passo 8 NOVO (`_strategic/` EXCLUIDO).
- `schemas/_graph/edge-schema.md` — invariante canonica `_strategic/` nao e destino valido de `empirical_anchor`.
- `skills/plugin-coherence-check/SKILL.md` — Categoria Q estendida com findings da agnose; 4 finding_keys novos.
- `7 skills protocolares` ganham `non_user_invocable: true` + `protocol_skill_role: internal_canonical_reference`.

### Migration impact

```yaml
materialized_impact:
  affects_materialized_projects: partially
  migration_required: case_by_case
  breaking_changes:
    - "SM canonizado pre-v1.24.0 (raro) exige decisao do operador: des-canonizar (Opcao 1) ou mover para core/ (Opcao 2)"
  additive_changes:
    - "5 invariantes da agnose ao projeto"
    - "Skill protocol skills consultation no lens-21"
    - "Sweep 31 lentes Portal-first"
    - "Exclusao _strategic/ em 5 mecanismos do plugin"
    - "4 findings novos em plugin-coherence-check"
  rollback_guidance: |
    - Caso A (projeto sem _strategic/): trivial (bump-only).
    - Caso B (SM nao-canonizado): trivial (header pode ser opcionalmente simplificado).
    - Caso C (SM canonizado): nao recomendado reverter — doutrina v2.0.0 e canonica.
```

Migracao: `migrations/v1.23.1-to-v1.24.0.md`.

---

## [1.23.1] - 2026-06-02

### Patch — Closeout v1.23.0 + indice de migracoes completo + drift narrativo "31 lentes" -> "32 lentes"

Patch puramente documental fechando 6 gaps moderados/menores identificados na auditoria E2E (operador, 2026-06-02):

- **G2:** Sweep "31 lentes" -> "32 lentes" propagado em README.md, GUIDE.md, CLAUDE.md raiz, PLUGIN_BRIEFING, ARCHITECTURAL_PLAYBOOK (secoes 02, 04, 13, 14), SDD_PIPELINE.md, TIMESTAMP_PROTOCOL.md, PRODUCT_TAXONOMY_GLOSSARY.md, DECISION_AXES_BY_LENS.md, PROTOCOLO_SINCRONIA_BIDIRECIONAL_PORTAL_DAG.md, _core/CLAUDE.md.
- **G5:** Lente 32 integrada ao `wave-reviewer` (categoria `static_quality_threshold_coverage` cross-Lens 8/22) + `portal-reviewer` (descoberta via Glob) + `PROTOCOLO_SINCRONIA` (entrada v2.1.0 com sync log Lente 32 explicito — 13 eixos espelhados).
- **G6:** Recontagem de agentes em README.md (68 -> 72 reais via Glob).
- **G8:** `migrations/README.md` reconstruido — tabela canonica com 30 entradas reais (anterior listava apenas 17 com saltos v1.9.1 → v1.20.0). `total_migrations: 30`, `last_updated: 2026-06-02`.
- **G9:** `/quality` documentado em `_core/PLUGIN_BRIEFING/parts/05-operacao-e-meta.md` como skill canonica paralela a `/qa` no fluxo de implementacao.
- **G11:** `_core/CODE_QUALITY_PRINCIPLES_CATALOG.md` (v1.22.0+) referenciado em `_core/ARCHITECTURAL_PLAYBOOK/secoes/secao-13-referencia-cruzada.md`.

Sem mudancas estruturais. Migracao bump-only.

### Migration impact

```yaml
materialized_impact:
  affects_materialized_projects: false
  migration_required: bump_only
  breaking_changes: []
  additive_changes:
    - "Categoria static_quality_threshold_coverage no wave-reviewer"
    - "Indice de migracoes completo"
    - "Paragrafos novos sobre /quality + CODE_QUALITY_PRINCIPLES_CATALOG no briefing-mestre"
  rollback_guidance: trivial
```

Migracao: `migrations/v1.23.0-to-v1.23.1.md`.

---

## [1.23.0] - 2026-06-02

### Minor — Lente 32: Static Code Quality canonica (metricas estaticas formalizadas)

Release **MINOR** que introduz a **Lente 32 — Static Code Quality** (Onda 8), formalizando metricas estaticas de qualidade de codigo como disciplina canonica do plugin, separadas das metricas dinamicas de testes (Lente 8). Adiciona skill `/quality` invocavel e finding novo `static_quality_threshold_violation` no `impl-reviewer`. Cross-pedido com CODE_QUALITY_PRINCIPLES_CATALOG (v1.22.0+) — principio `static_quality_gates` resolve parametros dinamicamente desta lente.

### Added

- **`agents/modeling/wave-8/lens-32-static-code-quality.md`** — agente da Lente 32 (cor `green`, Onda 8). Predecessora: Lente 8 (Tests — relacao irma). Fase 2 pos-Stack Gate obrigatoria.
- **`_core/MODELING_PORTAL/core/lens-32-static-code-quality/taxonomy.md`** — portal taxonomy: vocabulario canonico (McCabe 1976 cyclomatic, SonarSource 2018 cognitive, Halstead 1977, Maintainability Index Microsoft 1994, hotspot detection CodeScene), 10 heuristicas, 9 anti-padroes, Tier 1 platforms (SonarQube, SonarCloud, CodeClimate, CodeScene, Qodana, Codacy, DeepSource, Better Code Hub) + Tier 2 linters per linguagem (Python, JS/TS, Java, C#, Go, Rust, Ruby, PHP, C++, Kotlin, Swift), bibliografia.
- **`_core/MODELING_PORTAL/core/lens-32-static-code-quality/axis-cross.md`** — portal axis-cross: 8 eixos canonicos + 5 eixos estendidos, 4 arquetipos (Permissive baseline, Strict enterprise, Greenfield disciplined, Legacy with progressive tightening), 6 combinacoes anti-padrao, 8 regras invalidas R1-R8.
- **`schemas/modeling/per-lens/lens-32-schema.md`** — schema validador + cross com CODE_QUALITY_PRINCIPLES_CATALOG + Lente 8 + Lente 22.
- **Entrada DAG canonica** em `_core/DECISION_AXES_BY_LENS.md` (secao "Lente 32"): 13 eixos novos (cyclomatic_complexity_threshold, cognitive_complexity_threshold, module_size_threshold, function_size_threshold, nesting_depth_threshold, maintainability_index, code_duplication_threshold, static_analysis_tool, threshold_strategy, new_code_period_policy, hotspot_detection, static_quality_owner, trend_dashboard).
- **Skill `/quality`** (`skills/quality/SKILL.md`) — gera relatorio de qualidade estatica do projeto. Roda ferramenta configurada (SonarQube/CodeClimate/Qodana/linters), reporta findings + hotspots + tendencia, persiste snapshot em `{slug}-brain/operational/quality-reports/`. Modos: padrao, `--scope=<subsystem>`, `--baseline`, `--ci-gate`.
- **Finding `static_quality_threshold_violation`** (severidade `critical`, bloqueia DoD) + **`static_quality_threshold_warning`** (severidade `high`, ack do operador) no `impl-reviewer`. Threshold strategy resolvida via Lente 22 quando `per_layer`/`per_subsystem`. New code period respeitado.

### Changed

- **`impl-reviewer`** — principio 7 novo: validar gates da Lente 32 quando modelada.
- **Onda 8** ganha 1 lente nova (passa de 4 para 5).

### Migration impact

```yaml
materialized_impact:
  affects_materialized_projects: true
  migration_required: opt_in
  breaking_changes: []
  additive_changes:
    - "Nova lente: Lente 32 Static Code Quality (Onda 8)"
    - "Nova skill: /quality"
    - "Novo finding: static_quality_threshold_violation no impl-reviewer"
    - "13 eixos novos no DAG canonico"
  opt_in_features:
    - "Modelagem da Lente 32 — opt-in via /dag 8 + /model wave-8"
    - "/quality invocavel apenas quando Lente 32 modelada"
    - "Findings da Lente 32 ativos apenas quando static_analysis_tool != none"
  reversibility: high
```

Projetos em v1.22.0 rodam `/migrate-project` para bump; modelagem da Lente 32 e opt-in. Detalhes em `migrations/v1.22.0-to-v1.23.0.md`.

---

## [1.22.0] - 2026-06-02

### Minor — Templates CLAUDE.md de App dinamicos via DAG + CODE_QUALITY_PRINCIPLES_CATALOG

Release **MINOR** que transforma os 2 templates de CLAUDE.md de app (`claude-md-global.md` + `claude-md-specific.md`) em **artefatos dinamicos resolvidos via DAG** em vez de estaticos hardcoded. Resolve drift de longa data: principios de qualidade de codigo (Secao 5) que listavam DRY/KISS/YAGNI/SOLID/Object Calisthenics hardcoded mesmo quando o DAG do projeto detectava anti-padrao para algum deles. Introduz apontamentos canonizados condicionais (Secao 6.1 nova) para `core/*` + `_strategic/*` apos canonizacao (cross v1.20.0+ + v1.21.0+), e Secao 7 dedicada para TDD+EDD aplicaveis a esta subpasta (cross v1.21.0+).

### Added

- **`_core/CODE_QUALITY_PRINCIPLES_CATALOG.md`** — catalogo canonico de 8 principios (DRY, KISS, YAGNI, SOLID, Object Calisthenics, EDD, TDD, Static Quality Gates) com triggers de inclusao/exclusao por eixos do DAG. 3 aplicabilidades (`universal`, `conditional`, `specialized`). Materializacao dinamica de parametros via DAG. Extensivel via `metadata.yaml#code_quality_principles.custom[]` + `overrides[]`. 8 regras canonicas de resolucao.
- **`schemas/plugin/code-quality-principles-catalog-schema.md`** — schema validador do catalogo + sintaxe de triggers (simples, `valor_in`, composto `AND`) + 11 findings canonicos para `plugin-coherence-check` (code_quality_principle_drift, principle_id_conflict, directive_too_long, universal_with_inclusion_triggers, conditional_without_triggers, exclusion_without_rationale, invalid_axis_reference, dynamic_without_params, parameter_axis_not_found, invalid_version_format, principle_semantic_duplicate).
- **Secao 6.1 dos templates** (Artefatos canonizados consumidos por esta subpasta) — apontamentos 1-linha dinamicos a `core/*` + `_strategic/*` quando `pointed_from_briefing: true`. Cobre canonical_topics: `harness_design` (v1.21.0+), `system_planes` (v1.21.0+), `strategic_mapping` (v1.20.0+), `empirical_proof` / `freeform` (v1.13.0+).
- **Secao 7 dos templates** (Disciplinas de Validacao TDD + EDD) — declara TDD para deterministico, EDD para estocastico, sequencia TDD->EDD em tasks hibridas. BLOCO_EVAL_REQUIRED_DYNAMIC condicional quando subpasta tem tasks com `evaluation_required: true`.
- **Modo `--check`** no `claude-md-generator` — read-only diff entre CLAUDE.md atual e o que seria gerado. Reporta 6 categorias de drift: `template_outdated`, `catalog_outdated`, `principles_drift`, `canonized_pointers_drift`, `validation_drift`, `dag_stale_at_generation`.
- **Modo `--refresh-canonized`** — reexecuta apenas passo 4.6 (canonized pointers) apos `/canonize`.
- **Frontmatter rastreavel** no CLAUDE.md gerado: `claude_md_template_version`, `code_quality_catalog_version`, `dag_snapshot_run_id`, `resolved_principles` (included + suppressed + suppression_rationales + dag_axes_consulted + fallback_mode), `canonized_pointers`, `validation_disciplines`.
- **Skill `/claude-md` estendida** com `--check` e `--refresh-canonized`.

### Changed

- **`templates/app/claude-md-global.md`** + **`_core/APP_GLOBAL_INSTRUCTIONS_TEMPLATE.md`** — Secao 5 reformulada para dinamica (era 5 principios hardcoded); Secao 2 (Simplicity First) com linha condicional sobre abstracao via `lens-10.abstraction_strategy`; Secao 6 ganhou sub-secao 6.1 nova; Secao 7 nova (TDD+EDD); Secao 8 renomeada de "Sub-Design-Systems" (era 7); Secao 9 renomeada de "Idioma" (era 8). Total: 9 secoes (era 8).
- **`agents/transversal/claude-md-generator.md`** — passos 4.5 (resolver principios via DAG), 4.6 (resolver canonized pointers), 4.7 (resolver disciplinas TDD/EDD) adicionados. Modo `--check` e `--refresh-canonized` documentados.
- **Tamanho previsto pos-migracao:** CLAUDE.md de subpasta cresce de ~12kB para ~13-16kB (folga grande vs limite operacional 50kB).

### Deprecated

- **Listagem hardcoded de DRY/KISS/YAGNI/SOLID/Object Calisthenics na Secao 5** — substituida pelo catalogo dinamico. CLAUDE.md gerados em v1.21.0- permanecem funcionais; regeneracao via `/claude-md` opt-in.

### Migration impact

```yaml
materialized_impact:
  affects_materialized_projects: true
  migration_required: semi_automatic
  breaking_changes:
    - "Secao 5 do CLAUDE.md de app deixou de listar principios hardcoded"
    - "Numeracao de secoes shiftada: Sub-DS era 7 -> agora 8; Idioma era 8 -> agora 9; Secao 6.1 e 7 novas"
  additive_changes:
    - "_core/CODE_QUALITY_PRINCIPLES_CATALOG.md"
    - "schemas/plugin/code-quality-principles-catalog-schema.md"
    - "Modos /claude-md --check e --refresh-canonized"
    - "Frontmatter rastreavel no CLAUDE.md gerado"
    - "Finding code_quality_principle_drift no plugin-coherence-check"
  opt_in_features:
    - "Regeneracao de CLAUDE.md via /claude-md — projetos podem manter v1.21.0 indefinidamente"
    - "metadata.yaml#code_quality_principles.custom[] — extensoes por projeto"
  reversibility: high
```

Projetos em v1.21.0 rodam `/migrate-project` para bump; regeneracao de CLAUDE.md e opt-in. Detalhes em `migrations/v1.21.0-to-v1.22.0.md`.

---

## [1.21.0] - 2026-06-02

### Minor — Harness Engineering Suite + Eval-Driven Development (EDD) canonico

Release **MINOR** que introduz uma **trinca canonica opt-in** estruturando sistemas com Cognitive Harness — agentes IA, Integration Planes e Eval-Driven Development. Tres capacidades complementares introduzidas como camada paralela ao Empirical Canonical (v1.13.0+) e ao Strategic Mapping (v1.17.0+), opt-in puro (projeto que nunca invoca os comandos nunca tem as pastas materializadas).

#### Filosofia

Operador validou empiricamente em arquivos `_strategic/harness/` 3 substratos canonicos: as **9 Harness Dimensions** que estruturam o Cognitive Environment ao redor de um Foundation Model, os **14 Integration Planes** que decompoe funcionalmente o sistema onde o harness se conecta com o mundo, e a disciplina **Agent Evaluation / EDD** com 4 dimensoes ortogonais, 3 modos de julgamento, 5 categorias de golden, Multi-Judge Majority, online evaluation e enrichment loop. v1.21.0 absorve essas tres disciplinas como capacidades canonicas do plugin, preservando integralmente vocabulario taxonomico. A Lente 21 (Harness Engineering AI/Agentic) ganha **cobertura integral das 9 dimensoes** (4 eixos novos fechando Communication, Permission, Control, Observability) + **disciplina EDD formalizada** (5 eixos novos: evaluation_dimensions, judge_strategy, golden_dataset_governance, online_evaluation_posture, enrichment_loop). A Lente 8 (Tests) tem o eixo `ai_tests` removido (movido para Lente 21 — eliminando drift de 2 anos com `eval_strategy`) e ganha `mocks_strategy_for_stochastic` cobrindo o caso especifico de TDD que mocka componente estocastico.

#### Added

**Skills protocolares canonicas (3 NOVAS, internas):**

- `skills/harness-9-dimensions/SKILL.md` — Skill protocolar das 9 Harness Dimensions com taxonomia integral: 9 dimensoes, 69 sub-itens preservados, 10 principios transversais, 11 mecanismos transversais (hooks, tracing, schemas, sandbox, audit log, flags, queues, vault, caching, retry, embeddings), anti-padroes canonicos por dimensao + cross-dimensionais. Consumida internamente por `briefing-harness`, `lens-21-harness`, `impl-eval-executor`, reviewers. NAO invocavel diretamente.
- `skills/harness-integration-planes/SKILL.md` — Skill protocolar dos 14 Integration Planes com taxonomia integral: Channel, Edge & Admission, Durable Workflow, Pre-Processing, Identity & Tenancy, Context Assembly, Reasoning & Planning, Action via Protocols, Human Oversight, Observability & Feedback, Outbound & Delivery, Operations & Admin, Stateful Persistence, Cross-Cutting Concerns. Matriz Plane x Harness Dimension, failure modes por plane, decisoes cross-plane invariantes, stack bindings (Kestra, Temporal, LangChain, Postgres, Twilio, etc.), 3 padroes de composicao arquetipicos (Conversational AI assistant B2C, Agentic workflow automation B2B, Agentic developer tool), anti-padroes transversais a multiplos planes.
- `skills/agent-evaluation-protocol/SKILL.md` — Skill protocolar da disciplina Eval-Driven Development (EDD) canonica: 4 dimensoes ortogonais (Trajectory Correctness, Tool-Call Correctness, Final Output Quality, Operational Metrics), 3 modos de julgamento (Deterministic Match, Programmatic Check, LLM-as-a-Judge com G-Eval), 5 categorias canonicas de golden dataset (Happy Path, Edge Cases, Adversarial, Regression, Multi-Turn), Multi-Judge Majority Voting com 3 familias distintas como sweet spot canonico, vieses canonicos de juiz + mitigacoes (Position Bias, Verbosity Bias, Self-Preference Bias, Rubric Drift, CoT Inflation), Offline + Online Evaluation, Shadow + Canary, Drift Detection, Enrichment Loop, evaluators especializados por architectural pattern (ReAct, Plan-and-Execute, Self-Refine, Reflexion, Multi-Agent, Tool-Heavy), HITL evaluators (Approval Point Correctness, Approval Message Fidelity, Override Rate, Approval Fatigue), Adversarial + Red Teaming (direta, indirect, jailbreak, tool abuse, automated red teaming), distincao canonica TDD vs EDD, OpenTelemetry GenAI Semantic Conventions como invariante de captura, anti-padroes de duplicacao TDD+EDD.

**Skills invocaveis publicas (2 NOVAS):**

- `skills/harness/SKILL.md` — Comando `/harness` com modos `list` (apenas inventario do descrito no briefing), `enrich` (foresight cirurgico fechando lacunas das 9 dimensoes + anti-padroes possiveis), `enrich --agent=<id>` (seletivo), `refresh` (re-leitura idempotente com diff + human-gate). Aciona agente `briefing-harness`. Sugere `/canonize core/harness/` quando estabilizado.
- `skills/system-planes/SKILL.md` — Comando `/system-planes` simetrico com modos `list`, `enrich`, `enrich --plane=<id>`, `refresh`. Aciona agente `briefing-system-planes`. Stack-aware (mapeia tecnologias mencionadas no briefing para planes). Sugere `/canonize core/system-planes/` quando estabilizado.

**Agentes (3 NOVOS):**

- `agents/briefing/briefing-harness.md` — Cognitive Harness Designer (cor `green`). Detecta agentes IA do briefing, materializa `core/harness/` com estrutura tripartite obrigatoria (README + diagramas auxiliares + `agents/{agent-id}/_harness.md` por agente detectado). Le skill protocolar `harness-9-dimensions` como fonte da verdade taxonomica. Sistematizacao Preview com human-gate bloqueante antes de gravar. NAO escreve system prompts na integra — declara diretrizes ricas para destrinchamento na Lente 21. Capacidade foresight cirurgica integrada (linha declarativa em principios). Anti-padroes recombinados cirurgicamente para o contexto. Pode acionar `briefing-foresight` em paralelo para lacunas adjacentes (composicao, nao substituicao).
- `agents/briefing/briefing-system-planes.md` — System Integration Planes Designer (cor `blue`). Detecta planes ativos do briefing, materializa `core/system-planes/` com estrutura canonica (README + diagramas auxiliares + `planes/{plane-id}/` por plane ativo). Le skill protocolar `harness-integration-planes`. Stack-aware. Anti-padroes cross-plane catalogados. Notas para modelagem das lentes correspondentes (12, 22, 13, 17, 21, 28).
- `agents/implementing/impl-eval-executor.md` — Executor canonico de Eval-Driven Development (EDD) (cor `magenta`). Paralelo ao `impl-executor` (TDD). Acionado pelo `impl-orchestrator` quando task carrega `evaluation_required: true`. Le skill protocolar `agent-evaluation-protocol`. Materializa em `{slug}-app/evals/` golden datasets stack-aware (JSONL por categoria), evaluators executaveis (Python/TS conforme stack), judges (rubricas), user simulators para HITL, politicas de online evaluation. Multi-Judge default N=3 familias distintas. Captura OpenTelemetry GenAI Semantic Conventions. Cost ceiling enforcement.

**Schemas (2 NOVOS):**

- `schemas/core/harness-agent-schema.md` — Schema canonico para artefatos de `core/harness/agents/{agent-id}/`. Especializa `core-artifact-schema.md` com campos: `harness_agent_id`, `harness_agent_name`, `harness_completeness_status` (listed_only | partial_enriched | fully_enriched | canonized), `archetype_identified`, `file_kind` (harness_master | harness_dimension_detail), `dimension_covered`. canonical_topic `harness_design`.
- `schemas/core/system-plane-schema.md` — Schema canonico para artefatos de `core/system-planes/planes/{plane-id}/`. Especializa `core-artifact-schema.md` com campos: `plane_id`, `plane_number`, `plane_name`, `harness_dimensions_materialized[]`, `enrichment_status`, `archetype_identified`, `stack_bindings_declared`, `stack_bindings_declared_in_briefing[]`, `file_kind` (plane_readme | plane_diagram | plane_components | plane_decisions | plane_failure_modes | plane_stack_bindings). canonical_topic `system_planes`.

**Templates (4 NOVOS):**

- `templates/core/harness-readme.md` — Template para `core/harness/README.md`.
- `templates/core/harness-agent.md` — Template para `core/harness/agents/{agent-id}/_harness.md`.
- `templates/core/system-planes-readme.md` — Template para `core/system-planes/README.md`.
- `templates/core/system-plane.md` — Template para `core/system-planes/planes/{plane-id}/README.md`.

**Migration:**

- `migrations/v1.20.0-to-v1.21.0.md` — Migracao canonica. Aditiva, opt-in, reversivel. Etapas: bump `metadata.yaml#plugin_version`; (opcional) quality_thresholds com eval_budget defaults; cleanup de drift `ai_tests` da Lente 8; sugestao de adocao dos 9 eixos novos da Lente 21 (operador decide quando reabrir DAG); sugestao de materializacao opt-in de `core/harness/` e `core/system-planes/`. Human-gate em duas etapas via `/migrate-project`.

#### Changed

**Lente 21 — Harness Engineering AI/Agentic (Onda 6):**

- 9 eixos novos adicionados no DAG canonico (`_core/DECISION_AXES_BY_LENS.md` + `schemas/modeling/per-lens/lens-21-schema.md` + `_core/MODELING_PORTAL/core/lens-21-harness/axis-cross.md`):
  - **Fecham 9 Harness Dimensions:** `communication_posture`, `permission_model`, `control_limits`, `observability_depth`.
  - **Disciplina EDD canonica:** `evaluation_dimensions`, `judge_strategy`, `golden_dataset_governance`, `online_evaluation_posture`, `enrichment_loop`.
- Total da Lente 21: 11 eixos originais (v1.13.0) + 9 novos (v1.21.0) = 20 eixos. Maior densidade da Onda 6 — proporcional a complexidade da disciplina AI agentic.
- Portal axis-cross ganha **2 arquetipos novos** (H = Production-Grade EDD, I = Lean Startup Agentic) + **8 regras invalidas novas** (R23-R30): EDD ausente em production, single judge em high-stakes, golden sem governance, online evaluation sem enrichment loop, observability depth incompativel com judge strategy, control limits ausentes em tool use pago, permission insuficiente em multi-tenant, communication insuficiente em HITL.
- Consumo obrigatorio de `core/harness/` quando canonizado via `/canonize`. Finding `harness_canonical_not_consulted` (severidade `critical`) se ignorar.

**Lente 8 — Tests (Onda 8):**

- Eixo `ai_tests` **REMOVIDO** (movido para Lente 21 como `eval_strategy` + 5 eixos EDD).
- Eixo `mocks_strategy_for_stochastic` **ADICIONADO** com opcoes `none | record_replay | deterministic_seed | mock_models | hybrid`. Cobre TDD que precisa mockar componente estocastico (cross-lens Lente 21). Schema declara `cross_lens: "lens-21-harness"`.

**impl-orchestrator:**

- Fluxo atualizado para detectar flags `tests_required` e `evaluation_required` das tasks.
- Sequencia canonica TDD -> EDD quando ambos os flags sao true: `impl-executor` (TDD) primeiro -> `impl-eval-executor` (EDD) depois. Eval depende de codigo rodando.
- DoD da task estendido com criterios EDD: `regression_rate < 0.05`, `cost_per_eval < threshold`, `p95_latency < SLO`, `adversarial_pass_rate >= threshold_seguranca`.
- Bloqueio em estado `eval_failed` se regression critica detectada (nao avanca automaticamente).

**sdd-slice + sdd-planner:**

- Slice declara flags `tests_required` + `evaluation_required` + `evaluation_outline` + `mock_outline` derivados da deteccao de componentes deterministicos/estocasticos/hibridos.
- Planner propaga flags para tasks com `eval_task_details` (eval_dimensions, golden_categories, judge_strategy, pass_thresholds, architectural_pattern) e `mock_task_details` (strategy, components_to_mock, coverage_min).
- Schemas `slice-spec-schema.md` e `task-schema.md` ganham campos novos + regras de validacao (regras 11-13 em slice-spec, regras 10-12 em task).

**/canonize:**

- Aceita `core/harness/` e `core/system-planes/` como targets canonicos com canonical_topics dedicados (`harness_design`, `system_planes`).
- Detecta canonical_topic do header e direciona apontamento canonico para secao correspondente do briefing (cria se nao existe: "Sistemas Agenticos / Cognitive Harness" ou "Arquitetura do Sistema / Integration Planes").
- Edges materializados apos canonizacao: `empirical_anchor` forward + reverse + `references` das lentes consumidoras.
- Anti-padroes catalogados: canonizacao prematura (warning `canonization_premature`), edicao manual de `pointed_from_briefing: true` (`unauthorized_canonization` severidade critical).

**_core/ propagacao:**

- `_core/EMPIRICAL_PROTOCOL.md` — Secao nova "Canonical Topics dedicados (v1.21.0+)" introduzindo `harness_design` e `system_planes` paralelos aos arquetipos A-M. Tabela comparativa entre arquetipos e canonical_topics dedicados.
- `_core/PLUGIN_BRIEFING/parts/05-operacao-e-meta.md` — Paragrafo canonico v1.21.0 declarando Harness Engineering Suite como trinca canonica opt-in (Cognitive Harness Designer + System Integration Planes Designer + EDD), separacao TDD vs EDD, integracao com Lentes 21 + 8 + 22 + 12 + 13 + 17.
- `_core/ARCHITECTURAL_PLAYBOOK/secoes/secao-04-fases-do-plugin.md` — Fase de Briefing ganha `briefing-harness` e `briefing-system-planes` no catalogo de agentes. Fase de Implementing ganha `impl-eval-executor` e disciplina TDD + EDD canonica explicitada.

**plugin.json + CLAUDE.md + README.md + GUIDE.md:**

- Bump `1.20.0` -> `1.21.0`.
- Tabelas de agentes/skills/schemas atualizadas.

#### Migration impact

```yaml
materialized_impact:
  affects_materialized_projects: true
  migration_required: true
  breaking_changes:
    - "Eixo ai_tests removido da Lente 8 (movido para Lente 21)"
    - "Schemas slice-spec e task ganharam campos novos obrigatorios condicionais"
  additive_changes:
    - "Novos agentes: briefing-harness, briefing-system-planes, impl-eval-executor"
    - "Novas skills: /harness, /system-planes, e 3 protocolares"
    - "Novos schemas: harness-agent-schema, system-plane-schema"
    - "Lente 21 ganha 9 eixos novos no DAG"
    - "Lente 8 ganha mocks_strategy_for_stochastic"
  opt_in_features:
    - "core/harness/ — materializado apenas quando operador roda /harness"
    - "core/system-planes/ — materializado apenas quando operador roda /system-planes"
    - "EDD em tasks — ativado apenas quando slice-spec declara evaluation_required: true"
  reversibility: high
```

Projetos materializados em v1.20.0 precisam rodar `/migrate-project` para atualizar `plugin_version` e (opcionalmente) limpar drift `ai_tests` da Lente 8.

## [1.20.0] - 2026-06-02

### Minor — Strategic Mapping realocado de `core/_strategic/` para `_strategic/` sibling de `core/` no repo root

Release **MINOR** que **separa semanticamente Strategic Mapping (SM) de Empirical Canonical** movendo a pasta agregadora canonica de SM de `core/_strategic/` (subpasta dentro de `core/`, esquema v1.19.0) para `{repo-root}/_strategic/` (sibling de `core/` no repo root). A pasta agregadora permanece materializada **lazy** na primeira invocacao de `/strategic-map` ou `/strategic-def`. SM passa a ser **camada paralela transversal** no repo root, sem contrato pre-canonical -> canonical obrigatorio que `core/` carrega — SM e removivel a qualquer momento sem afetar o substrato canonico em `{slug}-brain/`.

#### Filosofia

Em v1.19.0 a divergencia foi mitigada movendo SMs para `core/_strategic/` (subpasta agregadora), mas a **semantica permaneceu compartilhada com `core/`**: o hook PostToolUse continuava injetando header empirico, o radar continuava detectando drift via `briefing_version_at_last_update`, o grafo continuava materializando edges `empirical_anchor` quando SM era canonizado. Operador identificou colisao semantica fundamental: SM nao tem contrato pre-canonical -> canonical obrigatorio (pode permanecer paralelo ao projeto indefinidamente), nao requer drift radar automatico, e o aninhamento dentro de `core/` perpetua a expectativa errada — quem chega no projeto vendo `core/_strategic/<slug>/` interpreta SM como candidato a canonizacao, apenas agrupado em subpasta. v1.20.0 corta a expectativa na raiz: `_strategic/` sibling de `core/` torna a separacao semantica visualmente clara desde o repo root.

- **Lazy materialization preservada** — `_strategic/` nao existe ate primeiro `/strategic-map`.
- **Separacao no repo root** — `core/` e `_strategic/` sao camadas paralelas, nao niveis hierarquicos dentro de `core/`.
- **Namespace `core:{id}` no grafo preservado** (decisao operador para minimizar disruption) — edges existentes nao quebram, apenas paths atualizam apos rebuild.
- **Canonizacao opcional mantida** — `/canonize` continua suportada como opt-in, mas SM pode permanecer pre-canonical indefinidamente.
- **Migracao automatizada** — cadeia continua v1.18->v1.19->v1.20 aplicavel automaticamente.

### Changed

- Strategic Mappings (SM) e Strategic Definitions (SD) agora vivem em `{repo-root}/_strategic/<slug-mapping>/` sibling de `core/` em vez de `core/_strategic/<slug-mapping>/`. Pasta agregadora `_strategic/` materializada lazy na primeira invocacao de `/strategic-map` ou `/strategic-def`.
- Empirical Canonical permanece em `core/<slug>/` — coexistencia agora em **camadas paralelas no repo root**, nao mais em niveis hierarquicos dentro de `core/`.
- `_core/STRATEGIC_MAPPING_PROTOCOL.md` (v1.1.0 -> v1.2.0): secao 1 (Proposito) reescrita declarando SM como camada paralela transversal; secao 2 (Relacao com `core/`) reescrita com novo layout canonico mostrando 4 siblings no repo root (`{slug}-brain/`, `{slug}-app/`, `core/`, `_strategic/`); secao 10 (Coexistencia) reescrita com camadas paralelas; secao 15 (Lazy Materialization) atualizada com target `{repo-root}/_strategic/`; **secao 16 NOVA** declarando relacao com hook/radar/grafo (canonizacao opcional opt-in via namespace `core:{id}` preservado).
- `_core/CLAUDE.md` — entrada do catalogo de protocolos atualizada com path canonico v1.20.0+.
- `_core/PLUGIN_BRIEFING/parts/05-operacao-e-meta.md` — paragrafo Strategic Mapping reescrito declarando trajetoria de paths (v1.17->v1.19->v1.20) e separacao semantica completa.
- `_core/ARCHITECTURAL_PLAYBOOK/secoes/secao-10-versionamento.md` — entrada nova v1.20.0 com racional e lista completa de mudancas.
- `agents/transversal/strategic-mapper.md` (v1.1.0 -> v1.2.0): paths atualizados em fluxo operacional, Passo 4.5 lazy materialization aponta para `{repo-root}/_strategic/.gitkeep`, mensagens de erro citam path canonico v1.20.0+, anti-padroes reforcam que `core/<slug>/` (pre-v1.19) e `core/_strategic/<slug>/` (v1.19) sao ambos anti-padrao.
- `agents/transversal/strategic-definer.md` (v1.1.0 -> v1.2.0): paths atualizados, validacao do mapping alvo opera em `_strategic/<slug-mapping>/`, mensagens citam path canonico, idempotencia detecta esquemas legados v1.19 e pre-v1.19.
- `agents/transversal/brain-map.md`: secao 3.5 estendida para varrer `_strategic/**/*.md` alem de `core/**/*.md`; regex aceitos para edges; nodes materializados com namespace `core:{id}` (preservado) e distincao via `canonical_topic`.
- `agents/transversal/project-structure-curator.md`: composicao da arvore inclui `_strategic/` sibling; secao 5.5 NOVA "Pasta `_strategic/` — Mappings Vivos" paralela a "Pasta `core/`"; CLAUDE.md raiz ganha 5o bloco canonico (`## Pasta \`_strategic/\` — Mappings Vivos`) materializado apenas quando `_strategic/` existe no projeto (lazy).
- `skills/strategic-map/SKILL.md` (v1.1.0 -> v1.2.0): frontmatter description, titulo H1, secao "Coexistencia" reescrita com layout sibling, secao "Pasta agregadora" atualizada com trajetoria historica completa.
- `skills/strategic-def/SKILL.md` (v1.1.0 -> v1.2.0): frontmatter description, titulo H1, validacao do mapping alvo detecta path canonico v1.20.0+ e dois esquemas legados (v1.19 e pre-v1.19).
- `skills/strategic-abstraction-audit/SKILL.md` (v1.1.0 -> v1.2.0): heuristicas + output schema atualizados de `core/_strategic/<slug>/` para `_strategic/<slug>/`. Finding `strategic_missing_definitions_folder` reformulado.
- `skills/strategic-mapping-folder-structure/SKILL.md` (v1.1.0 -> v1.2.0): 3 faixas (Trivial/Medium/High) atualizadas com novo path canonico.
- `skills/plugin-coherence-check/SKILL.md`: Categoria Q reescrita cobrindo 3 esquemas (pre-v1.19, v1.19, v1.20+); finding novo `strategic_mapping_in_core_aggregator_path` (severidade `high`) para SMs em `core/_strategic/`; finding `strategic_mapping_schema_drift_v200` reflexivo no plugin.
- `schemas/strategic-mapping/strategic-mapping-schema.md` (v1.1 -> v1.2): Camada 1 movida para `{repo-root}/_strategic/<slug-mapping>/`; regra de validacao 8 reescrita cobrindo 2 esquemas legados; finding `strategic_mapping_in_core_aggregator_path` declarado.
- `schemas/strategic-mapping/strategic-definition-schema.md` (v1.1 -> v1.2): campo `mapping_parent` aponta para `_strategic/<slug-mapping>/`; exemplo canonico atualizado.
- `schemas/strategic-mapping/strategic-abstraction-audit-schema.md` (v1.1 -> v1.2): paths em `target.path`, exemplos de findings, recommended actions atualizados; finding `strategic_mapping_in_core_aggregator_path` declarado no modo post_creation.
- `templates/strategic-mapping-readme.md`: nota de versionamento atualizada com path canonico v1.20.0+.
- `templates/strategic-definition.md`: nota final atualizada com path canonico v1.20.0+.
- `templates/project-root-claude-md.md`: arvore visual reorganizada com `_strategic/` sibling de `core/`; secao "Pasta `_strategic/` — Mappings Vivos" adicionada paralela a "Pasta `core/`"; secao "Fontes da Verdade" expandida para 3 fontes (Brain + core/ + _strategic/).
- `hooks/brain_reverse_link_hook.py`: funcao `is_strategic_artifact()` NOVA paralela a `is_core_artifact()`; pattern `STRATEGIC_FOLDER_PATTERN`; handler `handle_strategic_artifact()` que reusa `inject_core_header()` forcando `canonical_topic: strategic_mapping`; `derive_core_artifact_id()` estendida para reconhecer paths `_strategic/`.
- `hooks/hooks.json`: description atualizada declarando varredura dual `core/` + `_strategic/`.
- `CLAUDE.md` (raiz plugin): bump v1.19.0 -> v1.20.0; mencoes a paths atualizadas; arvore de estrutura do projeto refletindo `_strategic/` sibling.
- `README.md` (raiz plugin): bump versao; tabela de Skills atualizada; paragrafo Strategic Mapping reescrito com layout sibling; nova entrada em "Principios Arquiteturais" para v1.20.0.
- `GUIDE.md` (raiz plugin): secao 1.6 (Strategic Mapping) atualizada — coexistencia em camadas paralelas no repo root, lazy materialization, slug reservado, migracao para projetos pre-v1.20.0.

### Migration

- `migrations/v1.19.0-to-v1.20.0.md` NOVO — auto_applicable=true, rollback_supported=true, complexity=moderate (~1-3 minutos por SM existente). Detection Recipe: scan `core/_strategic/*/README.md` filtrando `canonical_topic: strategic_mapping`. 9 steps: materializar `_strategic/` no repo root + `git mv` SMs + atualizar `sm_theme_parent`/`mapping_parent` em frontmatters + atualizar apontamentos no briefing + atualizar CLAUDE.md raiz + remover `core/_strategic/` legado + rebuild grafo + bump `metadata.yaml#plugin_version`. Cadeia continua aplica `v1.18->v1.19->v1.20` automaticamente quando projeto em pre-v1.19.0.
- `migrations/README.md` — `total_migrations` incrementado de 16 para 17; nova linha na tabela; `last_updated` atualizado.

### Affects Materialized Projects

**SIM** quando projeto ja invocou `/strategic-map` em qualquer versao anterior (move pastas existentes para sibling de `core/`).
**NAO** quando projeto nunca invocou (lazy — pasta `_strategic/` nem existe).

---

## [1.19.0] - 2026-05-31

### Minor — Strategic Mapping consolidado em pasta agregadora canonica `core/_strategic/`

Release **MINOR** que move todos os Strategic Mappings (SM) de `core/<slug-mapping>/` para `core/_strategic/<slug-mapping>/`. A pasta agregadora `_strategic/` e materializada **lazy** na primeira invocacao de `/strategic-map` ou `/strategic-def` em um projeto — nao existe ate o primeiro SM ser criado. Empirical Canonical permanece em `core/<slug>/` (raiz). Coexistencia agora se da em **niveis hierarquicos distintos**, separando visualmente SM (em `_strategic/`) de Empirical (na raiz).

#### Filosofia

Anteriormente (v1.17.0–v1.18.0) SM e Empirical Canonical viviam lado a lado na raiz de `core/`, distinguidos apenas pelo campo `canonical_topic` no header canonico. A medida que projetos acumulam SMs (positioning landscape, segmentation matrix, stack options, compliance map, acquisition matrix, pricing logic), a raiz de `core/` ficava poluida. A pasta agregadora `_strategic/` resolve isso sem custo cognitivo:

- **Lazy materialization** — nao polui `core/` em projetos que nunca usam SM.
- **Separacao hierarquica clara** — operador identifica SM vs Empirical visualmente.
- **Slug reservado** — `_strategic` adicionado a lista de slugs bloqueados em `/strategic-map` (junto com `_definitions`).
- **Idempotencia preservada** — migracao auto-aplicavel com rollback total via git.

### Changed

- Strategic Mappings (SM) e Strategic Definitions (SD) agora vivem em `core/_strategic/<slug-mapping>/` em vez de `core/<slug-mapping>/`. Pasta agregadora `_strategic/` materializada lazy na primeira invocacao de `/strategic-map` ou `/strategic-def`.
- Empirical Canonical permanece em `core/<slug>/` (raiz) — coexistencia em niveis hierarquicos distintos.
- `_core/STRATEGIC_MAPPING_PROTOCOL.md` (v1.0 -> v1.1.0): secao 2 (Relacao com `core/`), secao 3 (Anatomia tripartite), secao 4 (Heuristica densidade), secao 7 (Schemas/templates/agentes/skills), secao 9 (Quando NAO usar), secao 12 (Versionamento) atualizadas. Adicionada secao 6.5 sobre lazy materialization de `_strategic/`.
- `_core/CORE_FOLDER_PROTOCOL.md` (v1.3.0 -> v1.4.0): paragrafo de coexistencia SM/Empirical reescrito refletindo niveis hierarquicos distintos.
- `agents/transversal/strategic-mapper.md` (v1.0.0 -> v1.1.0): fluxo operacional Passo 5 (Lazy materialization de `_strategic/`) adicionado. Paths em todos os passos atualizados.
- `agents/transversal/strategic-definer.md` (v1.0.0 -> v1.1.0): validacao do mapping alvo agora opera em `core/_strategic/<slug-mapping>/`. SM em path legado emite warning + sugere `/migrate-project`.
- `skills/strategic-map/SKILL.md` (v1.0.0 -> v1.1.0): frontmatter description, fluxo, exemplos, secao de coexistencia + idempotencia atualizados.
- `skills/strategic-def/SKILL.md` (v1.0.0 -> v1.1.0): validacao do mapping alvo, idempotencia detalhada, atualizacao do README em path canonico v1.19.0+.
- `skills/strategic-mapping-folder-structure/SKILL.md` (v1.0.0 -> v1.1.0): paths das 3 faixas (trivial, medium, high) + migracao entre faixas + fragmentacao P19 atualizados.
- `skills/strategic-abstraction-audit/SKILL.md` (v1.0.0 -> v1.1.0): heuristicas, output schema, finding `strategic_missing_definitions_folder`, integracao com `/plugin-coherence-check` atualizados.
- `schemas/strategic-mapping/strategic-mapping-schema.md` (v1.0 -> v1.1): Camada 1 (pasta raiz), Camada 4 (`sm_theme_parent`), Camada 5 (`_definitions/` preservada), exemplo canonico, validacoes proposta atualizadas. Regra de validacao 8 nova ("SM DEVE viver em `core/_strategic/<slug>/`").
- `schemas/strategic-mapping/strategic-definition-schema.md` (v1.0 -> v1.1): `mapping_parent` aponta para path canonico, exemplo atualizado.
- `schemas/strategic-mapping/strategic-abstraction-audit-schema.md` (v1.0 -> v1.1): paths em `target.path`, exemplos de findings, recommended actions, exemplo canonico atualizados.
- `templates/strategic-mapping-readme.md`: nota de versionamento atualizada com path canonico v1.19.0+.
- `templates/strategic-definition.md`: nota final atualizada com path canonico v1.19.0+.
- `_core/ARCHITECTURAL_PLAYBOOK.md` (v1.6.1 -> v1.7.0): bump consistente com plugin.
- `CLAUDE.md` (raiz plugin): bump v1.18.0 -> v1.19.0, mencoes a paths atualizadas, estrutura de pastas do projeto refletindo `_strategic/`.
- `README.md` (raiz plugin): bump versao, tabela de Skills atualizada, paragrafos Strategic Mapping + Coexistencia atualizados, nova entrada em "Principios Arquiteturais" para v1.19.0.
- `GUIDE.md` (raiz plugin): bump versao no topo, secao 1.6 (Strategic Mapping) atualizada — coexistencia + lazy materialization + slugs reservados + migracao para projetos pre-v1.19.0.

### Added

- Pasta agregadora canonica `core/_strategic/` (materializada lazy) — agrupa todos os SMs em um unico container.
- Slug `_strategic` adicionado a lista de slugs reservados (bloqueado em `/strategic-map`) — junto com `_definitions`.
- Categoria Q nova no `/plugin-coherence-check`: finding `strategic_mapping_in_legacy_path` (severidade `high`) detecta SMs em path legado `core/<slug>/` em projetos materializados em v1.18.0 ou anterior. Finding adicional `strategic_mapping_schema_drift_v190` (severidade `medium`) detecta arquivos do plugin que ainda usam path antigo.
- Regra de validacao 8 no `strategic-mapping-schema.md`: "SM DEVE viver em `core/_strategic/<slug>/`".

### Migration

- Ver `migrations/v1.18.0-to-v1.19.0.md` — auto_applicable=true, rollback_supported=true, complexity=moderate (~2-5 minutos por SM existente).
- Projetos com SMs em `core/<slug>/` precisam rodar `/migrate-project` para mover para `core/_strategic/<slug>/`.
- Migracao atualiza automaticamente: paths via `git mv`, frontmatter `sm_theme_parent` nos READMEs de subpasta tematica, frontmatter `mapping_parent` nos arquivos `_definitions/*.md`, snapshot do grafo via `/brain-map rebuild`, `metadata.yaml#plugin_version`.

### Impact

- **`affects_materialized_projects`:** true — projetos materializados em v1.17.0–v1.18.0 que tem SMs criados precisam rodar `/migrate-project`. Projetos sem SMs migram trivialmente (apenas bump de `metadata.yaml#plugin_version`).
- **Rollback:** suportado totalmente (git mv reverso + reverter frontmatters + bump metadata.yaml).

---

## [1.18.0] - 2026-05-29

### Minor — Remocao definitiva dos aliases em portugues `/empirico` e `/canonizar`

Conforme decisao explicita do operador: padronizar exclusivamente nos termos canonicos em ingles conforme **Convencao de Idioma do Plugin (Nivel 1)** declarada em `_core/PLUGIN_BRIEFING/parts/01-fundacao.md`.

**Citacao do operador:**
> "/canonizar e /empirico foram mantidos no plugin como aliases, eu quero que saiam e fiquem so os termos em ingles que e o padrao"

#### Removidos fisicamente

- **`skills/empirico/`** — diretorio + SKILL.md stub criado em v1.15.0 deletado
- **`skills/canonizar/`** — diretorio + SKILL.md stub criado em v1.15.0 deletado

#### Comandos canonicos (unicos)

```bash
/empirical {descricao narrativa}     # antes: /empirico
/canonize {tema}                      # antes: /canonizar
```

Alias historico `/ingest --from-core` continua funcional (preservado desde v1.8.0+).

#### Propagacao em arquivos do plugin

Removidas mencoes a aliases preservados em portugues em:

- `_core/CLAUDE.md` — catalogo de protocolos atualizado
- `_core/EMPIRICAL_PROTOCOL.md` — versao bumpada 1.1.0 -> 1.2.0
- `_core/CORE_FOLDER_PROTOCOL.md` — versao bumpada 1.2.0 -> 1.3.0
- `_core/STRATEGIC_MAPPING_PROTOCOL.md` — referencias atualizadas
- `_core/PLUGIN_BRIEFING/parts/01-fundacao.md` — Adendo v1.13.0+ ao P16 atualizado
- `_core/PLUGIN_BRIEFING/parts/05-operacao-e-meta.md` — paragrafo SM atualizado
- `_core/ARCHITECTURAL_PLAYBOOK/secoes/secao-03-estrutura-pastas-projeto.md` — paragrafo Empirical atualizado
- `_core/ARCHITECTURAL_PLAYBOOK/secoes/secao-06-skills-mapeamento.md` — duas linhas alias removidas da tabela de skills
- `_core/ARCHITECTURAL_PLAYBOOK/secoes/secao-10-versionamento.md` — entradas v1.13.0, v1.15.0, v1.17.0 atualizadas + nova entrada v1.18.0
- `agents/transversal/brain-map.md` — passo 5 e 6.b atualizados
- `agents/transversal/empirical-bootstrap.md` — frontmatter description + nota de renomeacao + referencias
- `agents/transversal/project-structure-curator.md` — paragrafo "Pasta core/" atualizado
- `agents/transversal/project-init.md` — paragrafo de fluxo empirico atualizado
- `agents/briefing/briefing-ingest.md` — paragrafo "Modo --from-core" atualizado
- `schemas/core/empirical-archetype-schema.md` — 3 mencoes removidas + historico bumpado para 1.2.0
- `schemas/core/core-artifact-schema.md` — comentario do campo `archetype` atualizado
- `schemas/project/metadata-schema.md` — comentario sobre `/empirical --status` atualizado
- `skills/plugin-coherence-check/SKILL.md` — Categoria P reescrita: finding `empirical_alias_stub_missing` REMOVIDO, finding novo `empirical_legacy_alias_present` adicionado (detecta reaparicao de `skills/empirico/` ou `skills/canonizar/` como bug critico severidade `high`)
- `skills/strategic-map/SKILL.md` — bloco final atualizado
- `skills/canonize/SKILL.md` — historico de renomeacao + bloco "Comandos equivalentes" reescritos
- `skills/empirical/SKILL.md` — historico de renomeacao + bloco "Comando canonico unico" reescritos
- `README.md` — tabela Componentes (Skills 53 -> 51) + tabela Skills + paragrafos Empirical/Convencao de Idioma reescritos
- `GUIDE.md` — secao 1.5 (Empirical) + secao Strategic Mapping atualizadas
- `CLAUDE.md` (raiz plugin) — bump versao + 2 linhas removidas da arvore de skills + linha EMPIRICAL_PROTOCOL atualizada

#### Impacto em projetos materializados

- **`affects_materialized_projects`:** false — projetos materializados em v1.17.0 ou anterior continuam funcionando identicamente. Migracao bumpa apenas `metadata.yaml#plugin_version`.
- **Comportamento de operadores:** invocacoes a `/empirico` ou `/canonizar` apos a migracao retornam "comando desconhecido" do shell do Claude Code. Use `/empirical` ou `/canonize`.
- **Comportamento dos comandos canonicos:** identico — apenas removidos os atalhos em portugues.

Referencia: `migrations/v1.17.0-to-v1.18.0.md` (trivial, auto_applicable=true).

---

## [1.17.0] - 2026-05-29

### Minor — Strategic Mapping introduzido como capacidade canonica opt-in

Release **MINOR** que **introduz Strategic Mapping (SM)** como capacidade canonica do plugin paralela a Empirical Canonical (v1.13.0+). Operadores agora podem estruturar **conhecimento estrategico vivo** dentro de `core/{tema}/` em formato auditavel, navegavel e reaproveitavel — diferente de Empirical Canonical (que captura prova de execucao), SM captura modelo conceitual estruturado.

#### Filosofia

Capacidade **opt-in puro** — plugin funciona identicamente sem nunca chamar `/strategic-map`. Casos de uso canonicos: positioning landscape, segmentation matrix, stack options, compliance map, acquisition matrix, pricing logic map.

Cada SM materializa estrutura tripartite obrigatoria em `core/{slug-mapping}/`:

1. **README.md raiz** — sumario executivo + estrutura + status + cross-references.
2. **Subpastas tematicas** — eixos de decomposicao natural do dominio mapeado (Heuristica de densidade canonica: <8kB = README unico; 8-20kB = README + 2-4 subpastas; >20kB = README + 4-8 subpastas com possivel fragmentacao P19).
3. **`_definitions/`** — pasta reservada (nome bloqueado como argumento de subdivisao) que cresce sob demanda via `/strategic-def`. Mini-glossario interno controlado.

Coexistencia com Empirical Canonical via campo `canonical_topic` no header canonico (`empirical_proof` vs `strategic_mapping` vs `freeform`). Ambos compartilham hook PostToolUse, lifecycle pre-canonical -> canonical via `/canonize`, edges `empirical_anchor` no grafo.

#### 4 invariantes da abstracao estrategica

Skill doutrinaria interna `skills/strategic-abstraction/` (paralela a `foresight-presentation`) declara 4 invariantes inviolaveis consumidos pelos agentes:

1. **Vocabulario canonico de mercado prevalece** — DDD, TAM, JTBD, Strangler Fig, Three Horizons, etc. (cunhagem ad-hoc apenas quando dominio do projeto inventa categoria genuinamente nova).
2. **Prosa densa, nao bullets soltos** — bullets so para enumeracoes discretas (atores, opcoes finitas).
3. **Trade-offs explicitos** — toda opcao com vantagens E desvantagens declaradas.
4. **Ancoragem em definicoes** — termos nao-triviais linkados em `_definitions/{termo}.md`.

#### Componentes introduzidos

**NOVOS — 15 arquivos:**

- **Protocolo canonico (1):** `_core/STRATEGIC_MAPPING_PROTOCOL.md` (14 secoes).
- **Agentes transversal (2):** `strategic-mapper` (cor `magenta`, 12 passos operacionais), `strategic-definer` (cor `cyan`, 13 passos).
- **Skills invocaveis (2):** `/strategic-map <slug>` (bloqueia `_definitions` como argumento), `/strategic-def <slug-mapping> <termo>` (idempotente).
- **Skills doutrinarias internas (3):** `strategic-abstraction` (4 invariantes), `strategic-mapping-folder-structure` (heuristica densidade), `strategic-abstraction-audit` (auditor agnostico com 7 findings canonicos + 2 modos pre_creation/post_creation).
- **Schemas (3):** `strategic-mapping-schema.md`, `strategic-definition-schema.md`, `strategic-abstraction-audit-schema.md`.
- **Templates (2):** `strategic-mapping-readme.md`, `strategic-definition.md`.
- **Migration (1):** `migrations/v1.16.0-to-v1.17.0.md`.

**MODIFICADOS — 10 arquivos** (edits cirurgicos):

- `.claude-plugin/plugin.json` (bump 1.16.0 -> 1.17.0).
- `CHANGELOG.md` (esta entrada).
- `migrations/README.md` (bump total 13 -> 14 + linha tabela).
- `README.md` (bump versao + tabela "Componentes" atualizada + bullet em "Principios Arquiteturais" + entradas em "Skills").
- `GUIDE.md` (secao nova "Strategic Mapping").
- `CLAUDE.md` raiz do plugin (bump + cores agentes novos + skills novas na arvore).
- `_core/CLAUDE.md` (linha em "Protocolos canonicos").
- `_core/PLUGIN_BRIEFING/parts/05-operacao-e-meta.md` (paragrafo formalizando feature).
- `_core/ARCHITECTURAL_PLAYBOOK/secoes/secao-10-versionamento.md` (entrada v1.17.0).
- `skills/plugin-coherence-check/SKILL.md` (adiciona protocolo ao catalogo).

#### Migration

- **Migration:** `migrations/v1.16.0-to-v1.17.0.md`.
- **Affects materialized projects:** **NAO** estruturalmente — capacidade opt-in puro. Projetos materializados nao tem schema, layout, frontmatter ou contrato canonico alterado. Sem mudanca em hooks, edges, namespaces ou metadata.
- **Rollback:** trivial — downgrade para v1.16.0 reverte ao estado sem `/strategic-map` e `/strategic-def`. Arquivos `core/{slug-mapping}/` ja criados permanecem como artefatos de operador (ignorados por versoes do plugin que nao reconhecem `canonical_topic: strategic_mapping`, caem em comportamento freeform).
- **Trigger:** `strategic_mapping_capability_introduction`. Auto_applicable=true.

#### Por que minor, nao patch

Mudanca adiciona capacidade canonica nova com agentes, skills, schemas, templates, protocolo. SemVer estrito exige MINOR para adicao retro-compativel de funcionalidade.

#### Por que nao major

Projetos materializados nao tem mutacao estrutural. Operadores nao tem fluxo quebrado. Capacidade e opt-in puro — plugin funciona identicamente sem nunca invocar `/strategic-map` ou `/strategic-def`.

#### Categoria futura `/plugin-coherence-check`

Schemas `strategic_mapping_*` ja declaram findings de validacao para integracao futura em v1.18.0+ com `/plugin-coherence-check --full`. Em v1.17.0 a auditoria interna acontece apenas via `strategic-abstraction-audit` consumida por `strategic-mapper` (modo pre_creation) — externalizacao como categoria do coherence-check fica como follow-up planejado.

## [1.16.0] - 2026-05-29

### Minor — Sincronia Bidirecional Total DAG ↔ Portal axis-cross (drift residual v1.13.0 fechado)

Release **MINOR** que **fecha integralmente a divida tecnica de drift residual** entre o DAG canonico (`_core/DECISION_AXES_BY_LENS.md`) e os 31 portais de modelagem por lente (`_core/MODELING_PORTAL/core/lens-NN-{slug}/axis-cross.md`). Auditoria E2E pos-v1.15.0 (operador-iniciada) detectou drift estrutural massivo declarado como divida em v1.13.0 follow-up: **~860 findings totais** entre as 31 lentes (482 nomes ausentes em um dos lados + 376 listas de opcoes divergentes + 19 marcadores `(v1.13.0+)` ausentes no Portal). Apenas L24 estava perfeitamente sincronizada; 30 lentes tinham drift, com 3 lentes em drift critico (>50 findings: L5=66, L13=51, L31=76).

#### Filosofia da resolucao

A regra canonica do plugin (Convencao de Idioma Nivel 1 declarada em `_core/PLUGIN_BRIEFING/parts/01-fundacao.md`) determina que **termos tecnicos sempre em ingles, prosa operacional em portugues sem acentos**. Aplicada aos nomes dos eixos do DAG/Portal:

- **Nome do eixo** = texto operacional descritivo → portugues sem acentos (ex.: "Estrategia go-to-market", "Persona de compra", "Profundidade DDD")
- **Termos taxonomicos dentro do nome ou nas opcoes** = ingles (DDD, Bounded Context, Aggregate Root, BDD, MoSCoW, Strangler Fig, Event Storming, Saga, Three Horizons, Pact, OpenAPI, etc.)
- **Marcador `(v1.13.0+)`** = preservado/aplicado conforme invariante #4 do Protocolo de Sincronia Bidirecional

Direcao de resolucao quando divergencia: Portal vence em texto preciso (fonte taxonomica v1.13.0+ canonica); DAG ajusta para alinhar. Quando eixo so existe em um lado: propaga para o outro (bidirecional).

#### Execucao em 4 tiers

**Tier 1 — Baixa (drift 1-5): L2, L15, L20** — drift total 9 findings. Validou metodo de sincronizacao via edicao manual.

**Tier 2 — Media (drift 6-20): L8, L9, L10, L12, L16, L18, L19, L28, L30** — drift total 117 findings. Consolidou padrao via script `auto_sync_v3.py` (portal-wins-fuzzy normalization + union de opcoes + dedup intra-portal).

**Tier 3 — Alta (drift 21-50): L1, L3, L4, L6, L7, L11, L14, L17, L21, L22, L23, L25, L26, L27, L29** — drift total 506 findings. Maior volume — execucao metodica via script.

**Tier 4 — Critica (drift >50): L5 (drift 66), L13 (drift 51), L31 (drift 76)** — drift total 193 findings. L31 tratada via script dedicado `sync_l31.py` por estrutura especial (subsecoes "Decisoes Transversais" + "Eixos novos v1.13.0+ (per surface)" dentro de unica secao `## Eixos de decisao`).

#### Resultado canonico

- **1.492 eixos sincronizados perfeitamente** nas 31 lentes (era 698 matched antes — incremento de +794).
- **Drift global zero**: portal_only=0, dag_only=0, opts_mismatch=0.
- **Todas as 31 lentes em sincronia estrutural completa** (matched == dag_count == portal_count).
- Auditoria estrutural reproduzivel via script `audit_dag_portal.py` (preservado em `/tmp` para reuso futuro).
- Volume da mudanca: 30 axis-cross modificados (L24 era a unica ja perfeita; L2/L15/L20 minimo; L31 reestruturado preservando subsecoes); 1.350 linhas alteradas em `_core/DECISION_AXES_BY_LENS.md`.

#### Algoritmo de sincronia (script-driven)

`auto_sync_v3.py` implementa:

1. **Extracao** de eixos do DAG e do axis-cross do Portal (preservando ordem, secao canonica vs v1.13.0+, subsecoes).
2. **Normalizacao multi-camada**: strict (lowercase + remove markdown/markers) + loose (+ remove parenteses, stop-words pt-br, pontuacao, simbolos +). Match strict primeiro, fallback para loose com `SequenceMatcher` (threshold 0.85).
3. **Dedup intra-portal**: portais que tinham mesmo eixo na secao canonica E na v1.13.0+ (caso comum em L9, L10, L12) sao deduplicados — v1.13.0+ vence (versao mais recente), opcoes da canonica sao mescladas via union.
4. **Merge de opcoes**: portal-wins; extras do DAG adicionados ao final se nao similares por fuzzy a alguma opcao do Portal (threshold 0.80).
5. **Geracao** de nova secao DAG (bullets) + nova secao Portal axis-cross (tabelas) preservando estrutura de subsecoes quando aplicavel.
6. **Idempotencia**: rodar duas vezes produz mesmo resultado.

#### Artefatos modificados no plugin

- **`_core/DECISION_AXES_BY_LENS.md`** — header atualizado com nota de v1.16.0 declarando divida fechada + 1.492 eixos sincronizados. Todas as 31 secoes de lente reescritas com nomes/opcoes canonicos.
- **30 `_core/MODELING_PORTAL/core/lens-NN-{slug}/axis-cross.md`** — tabelas "Eixos de decisao (cross-reference)" + "Eixos novos v1.13.0+" reescritas. Padrao A canonico (negrito no nome) consolidado em todas. L31 preservou estrutura especial.
- **`_core/PROTOCOLO_SINCRONIA_BIDIRECIONAL_PORTAL_DAG.md`** — entrada nova no Historico declarando versao 2.0.0 do protocolo (divida fechada em v1.16.0 com detalhes do algoritmo + script de auditoria reproduzivel).
- **`_core/ARCHITECTURAL_PLAYBOOK/secoes/secao-10-versionamento.md`** — entrada v1.16.0 nova.
- **`_core/PLUGIN_BRIEFING/parts/05-operacao-e-meta.md`** — paragrafo novo formalizando sincronia bidirecional total como contrato canonico do plugin v1.16.0+.
- **`README.md`** — bullet novo em "Principios Arquiteturais" + versao bumpada para v1.16.0.
- **`GUIDE.md`** — anotacao na secao do DAG documentando sincronia total v1.16.0.
- **`CLAUDE.md`** (raiz do plugin) — anotacao na secao do `decision-axes-gate` documentando sincronia total v1.16.0.
- **`migrations/v1.15.0-to-v1.16.0.md`** — migracao formal com declaracao de `materialized_impact.affects_materialized_projects: false`. Trigger: `dag_portal_sync_resolution`. Auto_applicable=true.
- **`migrations/README.md`** — entrada nova na tabela.
- **`.claude-plugin/plugin.json`** — bump 1.15.0 → 1.16.0.

#### Migration

- **Migration:** `migrations/v1.15.0-to-v1.16.0.md`.
- **Affects materialized projects:** **NAO** estruturalmente — projetos materializados leem `_core/` em runtime, herdam a sincronia transparente na proxima invocacao de `/dag` ou de qualquer agente de lente. Sem mudanca em schemas de projeto, layouts, hooks, edges ou metadata.
- **Rollback:** trivial — downgrade para v1.15.0 reverte ao estado com drift. Aliases preservados em v1.15.0 continuam funcionais.

#### Auditoria reproduzivel

O script `audit_dag_portal.py` (preservado em `/tmp/`) e o script `auto_sync_v3.py` permanecem como ferramentas auditaveis. Operadores podem rodar:

```bash
python3 /tmp/audit_dag_portal.py 2>/dev/null | python3 -c "import json,sys; data=json.load(sys.stdin); print(data['summary'])"
```

Output esperado pos-v1.16.0: `matched=1492 portal_only=0 dag_only=0 opts_mismatch=0`.

#### Por que minor, nao major

Mudanca afeta **apenas substrato canonico de modelagem do plugin** (DAG + Portal). Projetos materializados nao tem mutacao estrutural. Operadores nao tem fluxo quebrado. Categoria de mudanca: **drift correction** (resolucao de divida tecnica), nao re-arquitetura semantica.

## [1.15.0] - 2026-05-29

### Minor — Renomeacao canonica de identificadores Empirico/Canonizar para Empirical/Canonize

Release **MINOR** que **corrige drift de idioma** detectado em auditoria E2E entre v1.13.0–v1.14.0 e a Convencao de Idioma do Plugin (Nivel 1 — identificadores tecnicos em ingles, declarada em `_core/PLUGIN_BRIEFING/parts/01-fundacao.md`). Os comandos `/empirico` + `/canonizar`, agente `empirico-bootstrap`, protocolo `EMPIRICO_PROTOCOL.md`, schema `empirico-archetype-schema.md`, campo de metadata `empirico_custom_archetypes` e familia de findings `empirico_*` introduzidos em v1.13.0 estavam em portugues — incoerente com 100% dos demais identificadores tecnicos do plugin que seguem ingles desde v1.0.0. v1.15.0 renomeia tudo para forma canonica inglesa preservando **aliases permanentes nao-deprecated** para operadores acostumados ao vocabulario em portugues.

#### Changed — Renomeacoes fisicas com `git mv` (preserva blame)

- **`skills/empirico/` → `skills/empirical/`** — pasta + SKILL.md renomeados
- **`skills/canonizar/` → `skills/canonize/`** — pasta + SKILL.md renomeados
- **`agents/transversal/empirico-bootstrap.md` → `agents/transversal/empirical-bootstrap.md`** — agente renomeado
- **`_core/EMPIRICO_PROTOCOL.md` → `_core/EMPIRICAL_PROTOCOL.md`** — protocolo canonico renomeado; frontmatter `protocol_id: EMPIRICO_PROTOCOL` → `EMPIRICAL_PROTOCOL`
- **`schemas/core/empirico-archetype-schema.md` → `schemas/core/empirical-archetype-schema.md`** — schema renomeado

#### Changed — Identificadores internos

- **Agente:** `identifier: empirico-bootstrap` → `empirical-bootstrap` no frontmatter
- **Campo de metadata:** `metadata.yaml#empirico_custom_archetypes` → `empirical_custom_archetypes` (alias preservado como fallback de leitura para projetos materializados v1.13.0–v1.14.0)
- **Findings do plugin-coherence-check Categoria P:** `empirico_archetype_drift` → `empirical_archetype_drift`, `empirico_archetype_missing_code` → `empirical_archetype_missing_code`, `empirico_schema_field_missing` → `empirical_schema_field_missing`, `empirico_metadata_field_missing` → `empirical_metadata_field_missing`, `empirico_agent_orphan` → `empirical_agent_orphan`, `empirico_archetype_mismatch` → `empirical_archetype_mismatch`, `empirico_archetype_inconsistent_structure` → `empirical_archetype_inconsistent_structure`, `empirico_bootstrap_orphan` → `empirical_bootstrap_orphan`, `empirico_canonization_overdue` → `empirical_canonization_overdue`, `empirico_subtopic_collision` → `empirical_subtopic_collision`, `empirico_bootstrap_result` → `empirical_bootstrap_result`
- **Novos findings v1.15.0+:** `empirical_alias_stub_missing` (severidade `medium`) — detecta ausencia de stubs de alias `/empirico` ou `/canonizar`. `empirical_legacy_identifier_present` (severidade `medium`) — detecta identificador legado em arquivo canonico que deveria ter migrado. `empirical_legacy_metadata_field` (severidade `info`) — detecta campo legado `empirico_custom_archetypes` em projeto materializado, orientando `/migrate-project`.

#### Added — Aliases permanentes preservados (nao-deprecated)

- **`skills/empirico/SKILL.md`** — stub recriado redirecionando para `skills/empirical/SKILL.md`. Operadores que digitarem `/empirico` continuam funcionando indefinidamente. Comportamento identico.
- **`skills/canonizar/SKILL.md`** — stub recriado redirecionando para `skills/canonize/SKILL.md`. Operadores que digitarem `/canonizar` continuam funcionando indefinidamente. Comportamento identico.
- **Telemetria de adocao:** invocacao via alias registra `alias_used: /empirico` ou `/canonizar` para auditoria futura da transicao de nomenclatura.

#### Changed — Propagacao narrativa em `_core/`

- **`_core/CORE_FOLDER_PROTOCOL.md`** — versao bumpada de 1.1.0 para 1.2.0. Todas as referencias a `/empirico`, `/canonizar`, `empirico-bootstrap`, `EMPIRICO_PROTOCOL.md`, `empirico-archetype-schema.md` atualizadas para forma canonica em ingles + aliases em portugues citados como preservados.
- **`_core/EMPIRICAL_PROTOCOL.md`** — versao bumpada de 1.0.0 para 1.1.0. Header reescrito declarando renomeacao em v1.15.0. Comandos canonicos `/empirical` + `/canonize` documentados com aliases `/empirico` + `/canonizar`. Workflow tipico end-to-end atualizado.
- **`_core/PLUGIN_BRIEFING/parts/01-fundacao.md`** — adendo v1.13.0+ ao Principio 16 atualizado com nomes canonicos + aliases.
- **`_core/ARCHITECTURAL_PLAYBOOK/secoes/secao-03-estrutura-pastas-projeto.md`** — comandos canonicos do Empirical atualizados.
- **`_core/ARCHITECTURAL_PLAYBOOK/secoes/secao-06-skills-mapeamento.md`** — entradas atualizadas: `empirico → empirical` e `canonizar → canonize`. Novas linhas para os stubs de alias `empirico (alias)` e `canonizar (alias)`.
- **`_core/ARCHITECTURAL_PLAYBOOK/secoes/secao-10-versionamento.md`** — entrada v1.13.0 anotada com renomeacao em v1.15.0. Entradas novas v1.14.0 e v1.15.0 adicionadas.
- **`_core/CLAUDE.md`** — entrada do `EMPIRICAL_PROTOCOL.md` atualizada.

#### Changed — Schemas

- **`schemas/core/empirical-archetype-schema.md`** — versao bumpada de 1.0.0 para 1.1.0. Tabela de historico atualizada documentando a renomeacao.
- **`schemas/core/core-artifact-schema.md`** — comentarios atualizados referenciando `EMPIRICAL_PROTOCOL` + `/empirical` (alias `/empirico`).
- **`schemas/project/metadata-schema.md`** — campo `empirico_custom_archetypes` → `empirical_custom_archetypes`. Regra 25 atualizada com alias preservado + politica de fallback de leitura. Regra 24 atualizada.

#### Changed — Agentes

- **`agents/transversal/empirical-bootstrap.md`** — referencias canonicas atualizadas. Nota historica de renomeacao em v1.15.0 declarada no preambulo.
- **`agents/transversal/brain-map.md`** — passo 3 e passo 6 atualizados.
- **`agents/transversal/project-structure-curator.md`** — secao "Pasta `core/` — Apontamentos Vivos" atualizada com `/canonize` + aliases.
- **`agents/transversal/project-init.md`** — proximos passos sugeridos ao operador atualizados com `/empirical` + `/canonize`.
- **`agents/briefing/briefing-ingest.md`** — modo `--from-core` atualizado com `/canonize` + alias `/canonizar`.

#### Changed — Skills

- **`skills/plugin-coherence-check/SKILL.md`** — Categoria P reescrita com nomes canonicos em ingles. Findings `empirico_*` renomeados. Findings novos `empirical_alias_stub_missing` + `empirical_legacy_identifier_present` + `empirical_legacy_metadata_field` adicionados.

#### Changed — Documentacao raiz

- **`README.md`** — total de skills bumpado de 46 para 48. Tabela de Briefing atualizada com `/empirical` + `/canonize` + aliases citados. Versao bumpada para v1.15.0. Bullet novo em Principios Arquiteturais documentando a renomeacao canonica.
- **`GUIDE.md`** — secao 1.5 reescrita: titulo "Empirico" → "Empirical", exemplos atualizados, secao de aviso de renomeacao + aliases adicionada no topo.
- **`CLAUDE.md`** (raiz do plugin) — entrada estrutural do `transversal/` atualizada com `empirical-bootstrap`. 4 entradas novas para skills `empirical`, `empirico` (alias), `canonize`, `canonizar` (alias). Adendo v1.13.0+ ao P16 atualizado.

#### Changed — Hooks

- **`hooks/brain_reverse_link_hook.py`** — comentario de preservacao canonica de campos opcionais atualizado para `EMPIRICAL_PROTOCOL` (anteriormente `EMPIRICO_PROTOCOL`). Sem mudanca operacional — hook continua reagindo identicamente a Edit/Write em `core/{tema}/`.

#### Plugin tooling

- **`migrations/v1.14.0-to-v1.15.0.md`** — migracao formal com declaracao de `materialized_impact.affects_materialized_projects: true`. Trigger: `canonical_identifier_renaming_empirical_canonize`. Auto_applicable=true com fallback de leitura preservado (campo legado `empirico_custom_archetypes` continua sendo aceito como fallback).
- **`migrations/README.md`** — entrada nova na tabela.

#### Migration

- **Migration:** `migrations/v1.14.0-to-v1.15.0.md`.
- **Affects materialized projects:** **SIM**, mas tolerante. Projetos materializados v1.13.0–v1.14.0 podem ter `metadata.yaml#empirico_custom_archetypes`. `/migrate-project` renomeia automaticamente para `empirical_custom_archetypes`. Fallback de leitura preservado garante que projetos nao migrados continuam funcionando (apenas com finding `empirical_legacy_metadata_field` severidade `info` em `/plugin-coherence-check`).
- **Aliases permanentes:** operadores podem continuar usando `/empirico` e `/canonizar` indefinidamente — comandos sao stubs funcionais com comportamento identico.
- **Rollback:** trivial — downgrade para v1.14.0 desativa identidade canonica em ingles, mas o comportamento operacional permanece identico ja que os aliases em portugues sempre funcionaram.

#### Filosofia da renomeacao

A renomeacao corrige **drift de idioma** detectado pelo operador em auditoria pos-v1.14.0. A Convencao de Idioma do Plugin (Nivel 1) declarada em `_core/PLUGIN_BRIEFING/parts/01-fundacao.md` exige que identificadores tecnicos (nomes de pastas, fases, capacidades, esquemas, identificadores, taxonomia de padroes) sejam em ingles. Em v1.13.0, ao introduzir Empirico, esse padrao nao foi seguido — provavelmente por proximidade com o conceito de prova empirica em portugues. v1.15.0 corrige o drift sem quebrar fluxos: identidade canonica migra para ingles; alias em portugues permanece permanente.

A escolha de **aliases nao-deprecated** (em vez de deprecation timeline tipica) reflete um valor explicito: o vocabulario em portugues nao e legado a ser removido — e canal de expressividade para o operador que pensa em portugues. Idioma canonico do plugin e ingles; vocabulario do operador pode ser ambos.

## [1.14.0] - 2026-05-29

### Minor — Glossary-Driven Development (GDD) nomeado + Postura Schema-First Multi-Lente do Foresight

Release **MINOR** puramente doutrinaria: **nomeia e formaliza** duas posturas canonicas das capacidades de briefing (`briefing-ingest` e `briefing-foresight`) sem alterar fluxo, schemas, hooks, edges, layouts ou comportamento operacional. Postura GDD ja era praticada desde v1.7.0 (Principio 8 do ingest + Principio 7 do foresight); v1.14.0 apenas adiciona o nome canonico. Postura de apresentacao Schema-First Multi-Lente Compacta do foresight formaliza 4 invariantes (campos rotulados, baixa verbosidade tecnica, 2-4 angulos contextuais descobertos no briefing, forma emergente sob medida) com skill de referencia interna trazendo 3 cartoes arquetipicos como repertorio de forma (nao template). Estrutura YAML interna do passo 3 do foresight preservada como lastro programatico downstream.

#### Added — Postura Glossary-Driven Development (GDD)

- **`agents/briefing/briefing-ingest.md`** — linha nova na secao Identidade declarando postura canonica GDD: "este agente opera em modo Glossary-Driven Development (GDD) — toda ingestao reconhece, aplica e reusa vocabulario canonico (Glossario Taxonomico + Taxonomia de Abstracao) como ubiquitous language emergente do projeto, em negrito na prosa, consistentemente entre iteracoes. GDD nomeia a caracteristica ja praticada — sem alterar fluxo, schemas ou comportamento."
- **`agents/briefing/briefing-foresight.md`** — linha analoga na secao Identidade declarando postura canonica GDD nas sugestoes.

#### Added — Postura Schema-First Multi-Lente Compacta no Foresight

- **`agents/briefing/briefing-foresight.md`** — nova secao "Postura de Apresentacao das Sugestoes (Schema-First, Multi-Lente, Baixa Verbosidade)" entre Principios e Brain Root Resolution. Declara 4 invariantes inviolaveis:
  1. **Schema-first** — cartao denso de campos rotulados, nao paragrafos de prosa.
  2. **Baixa verbosidade tecnica** — linguagem tecnica concisa, sem expansao redundante.
  3. **Multi-lente contextual** — 2-4 angulos descobertos no briefing atual (dominio, ator, fluxo, superficie, risco, oportunidade adjacente, restricao, vocabulario emergente).
  4. **Forma emergente, nao copia** — skill `foresight-presentation` companheira traz repertorio arquetipico; copia literal e anti-padrao.

- **`skills/foresight-presentation/SKILL.md`** — skill de referencia interna nova (nao invocavel pelo operador) consumida internamente pelo `briefing-foresight`. Contem:
  - Filosofia da apresentacao + 4 invariantes detalhadas com anti-padroes.
  - 3 cartoes arquetipicos de **forma** (nao template): Arquetipo 1 (B2B SaaS com Dominio Identificado), Arquetipo 2 (Marketplace ou Plataforma com Multiplos Lados), Arquetipo 3 (Produto Agentic AI com LLM no Caminho Critico). Cada arquetipo cobre estrutura de projeto diferente para calibrar forma sob medida ao briefing alvo.
  - Tabela de mapeamento entre campos do YAML interno do passo 3 do foresight (`opportunity`, `rationale`, `advantages`, `risks`, `trade_offs`, `dependencies`, `priority`) e o cartao compacto apresentado ao operador.
  - Anti-padroes operacionais explicitos (copia literal de cartao, mais de 4 angulos, menos de 2 angulos quando aplicavel, angulo prescrito por checklist, paragrafo de prosa antes do cartao, "por que faz sentido agora" generico).

#### Changed — Propagacao narrativa em `_core/`

- **`_core/PLUGIN_BRIEFING/parts/05-operacao-e-meta.md`** — dois paragrafos novos na secao "Briefing como Documento Narrativo" formalizando postura GDD das capacidades de briefing + postura Schema-First Multi-Lente Compacta da apresentacao do foresight.
- **`_core/PLUGIN_BRIEFING/parts/02-fases.md`** — descricoes das capacidades "Captura" e "Foresight" na fase Briefing ganham anotacao de postura canonica v1.14.0+.
- **`_core/ARCHITECTURAL_PLAYBOOK/secoes/secao-06-skills-mapeamento.md`** — entradas de `/ingest` e `/foresight` na tabela de skills ganham anotacao da postura v1.14.0+. Nova linha para `foresight-presentation` (skill de referencia interna, nao invocavel).
- **`_core/CLAUDE.md`** — entrada de `PRODUCT_TAXONOMY_GLOSSARY.md` na tabela de consumers ganha cross-reference para a postura GDD v1.14.0+.

#### Changed — Documentacao raiz

- **`README.md`** — total de skills bumpado de 45 para 46. Entradas de `/ingest` e `/foresight` na tabela de Briefing ganham anotacoes da postura v1.14.0+. Dois bullets novos em "Principios Arquiteturais" formalizando GDD e Schema-First Multi-Lente. Versao bumpada para v1.14.0.
- **`GUIDE.md`** — novo bloco "Postura canonica das capacidades de briefing (v1.14.0+)" na secao de skills de briefing, declarando GDD + Schema-First Multi-Lente Compacta com referencia a skill de repertorio.
- **`CLAUDE.md`** (raiz do plugin) — entradas de `ingest` e `foresight` na estrutura de pastas ganham anotacao da postura v1.14.0+. Linha nova para `foresight-presentation`.

#### Plugin tooling

- **`migrations/v1.13.0-to-v1.14.0.md`** — migracao formal com declaracao de `materialized_impact.affects_materialized_projects: false`. Bump-only para projetos materializados. Auto_applicable = true. Trigger novo: `doctrinal_only_gdd_and_schema_first_presentation`.
- **`migrations/README.md`** — entrada nova na tabela.

#### Migration

- **Migration:** `migrations/v1.13.0-to-v1.14.0.md`.
- **Affects materialized projects:** **NAO** estruturalmente — mudanca e puramente doutrinaria + adicao de skill de referencia interna. Projetos materializados herdam transparentemente porque agentes leem `_core/` + diretivas dos `.md` dos agentes em runtime. Bump opcional via `/migrate-project` (sem mutacao alem do `plugin_version` no `metadata.yaml`).
- **Rollback:** trivial — downgrade para v1.13.0 desativa o nome canonico v1.14.0+, mas o comportamento operacional permanece identico (a caracteristica praticada nao depende do nome).

#### Decisao explicita: bidirecionalidade core <-> briefing nao foi tocada

O operador questionou se existia regra canonizada de **atualizacao bidirecional pos-canonizacao** entre artefatos `core/{tema}/` apontados pelo briefing. Auditoria E2E revelou que a **infraestrutura ja esta canonizada desde v1.8.0**: edges `empirical_anchor` forward + `empirical_anchor_reverse`, header `pointed_from_anchors[]`, deteccao de drift via `/radar` (finding `core_drift` severidade info/medium/high/critical), doutrina de divergencia (artefatos `core/` sao fonte da verdade empirica). O que **nao existe** e regra explicita declarando "edicao no briefing exige avaliacao de impacto no core e vice-versa" como propagacao proativa obrigatoria — existe a deteccao reativa + doutrina de resolucao. Operador confirmou que prefere **manter o estado atual** e **nao canonizar regra nova de propagacao proativa** nesta release. Decisao registrada para auditoria futura.

## [1.13.0] - 2026-05-28

### Major — MODELING_PORTAL canonico + Deprecation do MODELING_FRAMEWORK + Protocolo Sincronia Bidirecional + Refinamento Per-Plataforma Agentico

Release **MAJOR** que consolida quatro mudancas estruturais profundas na fonte canonica da modelagem do plugin. A doutrina narrativa do MODELING_FRAMEWORK legado e substituida por substrato canonico consultavel em ingles taxonomico (MODELING_PORTAL), com 62 arquivos ricos cobrindo 31 lentes × 2 artefatos (taxonomy + axis-cross). Eixos de decisao consolidados em DAG canonico sincronizado bidirecionalmente com o Portal via protocolo formal. Refinamentos especificos por plataforma sao gerados on-demand pelos agentes de lente no Brain dos projetos, com 2 moldes agenticos vivendo no plugin.

#### Added — MODELING_PORTAL canonico (`_core/MODELING_PORTAL/core/`)

- **62 arquivos canonicos ricos** em `_core/MODELING_PORTAL/core/lens-NN-{slug}/`:
  - **31 `taxonomy.md`** (~46-50kB cada) — termos canonicos em ingles + filosofia + heuristicas + bibliografia + ferramentas + anti-padroes + conexoes com outras lentes.
  - **31 `axis-cross.md`** (~24-25kB cada) — eixos de decisao + 7 arquetipos canonicos A-G + regras de combinacao invalida R1-RN + heuristicas de calibracao.
- Cobertura das 31 lentes: lens-01-domain (DDD, bounded contexts), lens-02-requirements (NFRs + ISO 25010 + INVEST + MoSCoW), lens-03-data (polyglot persistence + CDC + vector stores), lens-04-behavior (BDD + state machines + idempotencia), lens-05-experience (UCD + WCAG 2.2 + Dark Patterns + CWV), lens-06-ui-macro (Atomic Design + SSR/SSG/RSC), lens-07-components (CDD + Headless UI + W3C DTCG), lens-08-tests (Test Pyramid + Trophy + Chaos + AI evals), lens-09-variability (entitlements + flags), lens-10-structural (MDA + DSLs), lens-11-events (event-driven + sagas + outbox), lens-12-integrations (Contract-first + OAuth + MCP), lens-13-orchestration (Temporal + Step Functions + HITL), lens-14-coupling (blast radius + composable), lens-15-opportunities (optionality + platform plays), lens-16-risks (STRIDE + guardrails IA), lens-17-observability (OpenTelemetry + SLO Google SRE + AI Observability), lens-18-evolution (ADRs + Strangler Fig + RFC 8594 Sunset), lens-19-cost (FinOps + NRR/GRR + AI cost optimization + GreenOps), lens-20-governance (LGPD + GDPR + RACI), lens-21-harness (AI/Agentic com RAG + Tool Use + MCP + Memory + Evals), lens-22-systems (topologia + resiliencia), lens-23-platform (K8s + IaC + GitOps + Edge), lens-24-positioning (proposta de valor + moats), lens-25-release (CI/CD + Progressive Delivery + DORA + SBOM + SLSA + Sigstore), lens-26-analytics (event taxonomy + dbt + Semantic Layer + A/B + Reverse ETL), lens-27-teams (Team Topologies + Conway), lens-28-privacy (Privacy by Design + DPIA), lens-29-content (CMS + Diataxis), lens-30-support (CS platforms + HITL operacional + postmortem culture), lens-31-surfaces (multi-superficie).
- **2 templates moldes agenticos** em `_core/MODELING_PORTAL/platforms/_templates/`:
  - `platform-lens-taxonomy.template.md` — esqueleto consumido pelos agentes de lente para gerar deltas per-plataforma.
  - `platform-lens-axis-cross.template.md` — esqueleto consumido pelos agentes de lente.
- Pasta `_core/MODELING_PORTAL/platforms/{plataforma}/lens-NN/` permanece **vazia por design** — deltas sao gerados on-demand no Brain dos projetos.

#### Added — Protocolo Sincronia Bidirecional Portal <-> DAG

- **`_core/PROTOCOLO_SINCRONIA_BIDIRECIONAL_PORTAL_DAG.md`** — protocolo canonico formalizando como mudancas em `_core/DECISION_AXES_BY_LENS.md` e nos `axis-cross.md` das lentes se propagam entre si.
  - **Workflow canonico:** Portal -> DAG (default) + DAG -> Portal (hotfix com sufixo `[PORTAL_SYNC_PENDING]`).
  - **Regras invariantes:** nomes identicos entre os lados, listas de opcoes identicas, marcador `(v1.13.0+)` mandatorio em eixos novos, bump de versao sincronizado.
  - **Categorias de finding** `portal_dag_sync_drift` para futura auditoria via `plugin-coherence-check`.
  - **Sub-protocolos:** extensao com nova lente (futuro) + refinamento per-plataforma agentico.

#### Added — Refinamento per-plataforma agentico

- Agentes de lente passam a **detectar plataformas do projeto** (`metadata.yaml#applications`) e **gerar deltas per-plataforma on-demand no Brain** em `{slug}-brain/modeling/wave-N/lens-NN-{slug}/platforms/{plataforma}/{taxonomy,axis-cross}.md`.
- **Densidade-alvo dos deltas:** 15-20kB (enxutos e densos, sem duplicar core).
- **Frontmatter canonico dos deltas gerados:** `density_target_kb: "15-20"` + `density_actual_kb` + `inherits_from: "core/lens-NN-{slug}/{taxonomy,axis-cross}.md"` + `generated_by` + `generated_at` + `generation_mode: "agentic_on_demand"`.

#### Added — DAG canonico expandido

- **`_core/DECISION_AXES_BY_LENS.md`** cresce de ~330 linhas (v1.12.0) para **1446 linhas** em v1.13.0 (**+1100 linhas**).
- Eixos novos v1.13.0+ sincronizados com axis-cross de cada lente, cobrindo: LLM providers (OpenAI + Anthropic + Google Gemini + Cohere + Mistral + Llama 3 + xAI Grok + DeepSeek + Together AI + Groq + Fireworks AI + Replicate + Hugging Face Inference), LLM gateways (LiteLLM + OpenRouter + Portkey + Azure OpenAI + AWS Bedrock + GCP Vertex + Helicone + Cloudflare Workers AI), self-hosted LLM (vLLM + TGI + Ollama + LM Studio + SGLang + ExLlama + llama.cpp + MLX + TensorRT-LLM), eval frameworks (LangSmith + Langfuse + Ragas + DeepEval + Promptfoo + OpenAI Evals + Inspect AI), vector stores (Pinecone + Weaviate + Qdrant + Chroma + Milvus + Vespa + pgvector + LanceDB + Marqo + Vald), hybrid search com RRF, re-ranking (Cohere + Cross-encoder + ColBERT + Voyage), MCP (Model Context Protocol), agent frameworks (LangChain + LangGraph + LlamaIndex + AutoGen + CrewAI + OpenAI Assistants + Pydantic AI + DSPy + Haystack + Semantic Kernel), memory variants (STM + LTM + Episodic + Semantic + Working + Procedural), prompt management, guardrails (NeMo + Guardrails AI + Llama Guard + Constitutional AI + Lakera Guard), red-teaming (PyRIT + Garak + Promptfoo redteam), fine-tuning (LoRA + QLoRA + PEFT + Unsloth + Axolotl), RLHF/RLAIF (PPO + DPO + Constitutional AI + KTO), multimodal AI, Computer Use, FinOps tools (Vantage + CloudHealth + Cloudability + CloudZero + Kubecost + OpenCost + Spot.io + Cast.ai + Densify + Anodot), supply chain (SLSA Levels 1-4 + Sigstore + Cosign + Rekor + Fulcio + in-toto + Tekton Chains + GUAC), data warehouses (Snowflake + BigQuery + Databricks + Redshift + Synapse + Firebolt + ClickHouse), semantic layer (Cube + dbt Semantic Layer + MetricFlow + Lightdash + Looker LookML), experimentation platforms (Optimizely + VWO + LaunchDarkly + Statsig + GrowthBook + Eppo + Split.io), CS platforms (Gainsight + ChurnZero + Catalyst + Vitally + Planhat + Totango), e dezenas mais.

#### Added — Plugin tooling

- **`migrations/v1.12.0-to-v1.13.0.md`** — migracao formal com declaracao de `materialized_impact`, lista de artefatos novos/modificados, validacao pos-migracao, compatibilidade forward/backward.

#### Deprecated — MODELING_FRAMEWORK

- **`_core/MODELING_FRAMEWORK.md`** (root cohesive_index) — frontmatter atualizado com `substrate_status: deprecated` + `deprecated_in: "1.13.0"` + `sunset_in: "2.0.0"` + `superseded_by[]`. Bloco visivel de aviso apos frontmatter.
- **`_core/MODELING_FRAMEWORK/lentes/lens-NN-{slug}.md`** (31 arquivos) — bloco visivel com header de deprecation apontando para `_core/MODELING_PORTAL/core/lens-NN-{slug}/{taxonomy,axis-cross}.md` + `_core/DECISION_AXES_BY_LENS.md`.
- **`_core/MODELING_FRAMEWORK/preambulo/fluxo-de-dados-e-particao.md`** + **2 posfacios** — blocos de deprecation.
- **`_core/MODELING_FRAMEWORK/DEPRECATED.md`** — novo arquivo dedicado com migration guide completo (tabela "Como migrar consultas" + status de cada arquivo legado + sunset planejado).
- **Conjunto coeso `cs-modeling-framework`** preservado para referencia historica ate sunset em v2.0.0. Capacidades que ainda dependem do framework legado continuam funcionando, mas devem migrar para o Portal antes de v2.0.0.

#### Changed — Referencias canonicas atualizadas em ~85 arquivos

- **33 agentes** (31 agentes de lente + decision-axes-gate + 3 transversais + briefing-radar): blocos de consulta canonica atualizados para apontar para Portal como fonte primaria; Framework legado anotado como deprecated.
- **3 schemas** (`gates/decision-axes-gate-schema.md` + `_graph/graph-snapshot-schema.md` + `modeling/lens-output-schema.md`): campos `Fonte canonica` e `axis_name` atualizados.
- **1 skill** (`plugin-coherence-check/SKILL.md`): secao de carregamento inicial declara Framework como deprecated; tabela de cascata cross-onda atualizada; lista canonica de arquivos `_core/` esperada inclui `MODELING_PORTAL/README.md`.
- **8 arquivos `_core/`**: `DECISION_AXES_BY_LENS.md` (header reescrito), `PLUGIN_BRIEFING.md` (tabela coesivos), `PLUGIN_BRIEFING/parts/02-fases.md` (bloco novo), `COHESIVE_FRAGMENTATION_PROTOCOL.md`, `MODELING_AND_STACK_PIPELINE.md`, `ABSTRACTION/core/TAXONOMY.md`, `PRODUCT_TAXONOMY_GLOSSARY.md`, `MODELING_PORTAL/_templates/taxonomy.template.md`.
- **5 secoes do ARCHITECTURAL_PLAYBOOK**: secao-02 (estrutura de pastas — MODELING_PORTAL adicionado, Framework marcado como deprecated), secao-04 (principio fundamental atualizado + passos 1.1, 1.2, 1.3 novos para detectar plataformas + resolver deltas + compor contexto), secao-08 (tabela de decisoes estrategicas), secao-13 (referencia cruzada), secao-14 (checklist de construcao).
- **CLAUDE.md raiz do plugin**: secao DAG + propagacao `_core/` <-> briefing + tabela de referencia cruzada atualizadas.
- **`_core/CLAUDE.md`**: tabela `node_kind` com entrada nova `MODELING_PORTAL/` como `canonical_framework`; Framework como `canonical_framework_deprecated`.
- **README.md raiz do plugin**: bloco novo "MODELING_PORTAL canonico" + bloco novo "Refinamento per-plataforma agentico" nos Principios Arquiteturais; versao bumpada para `v1.13.0`.
- **GUIDE.md raiz do plugin**: secao "Decision Axes Gate (DAG) por onda" referencia DAG sincronizado com Portal.
- **`.claude-plugin/plugin.json`**: versao bumpada de `1.12.0` para `1.13.0`.

#### Migration

- **Migration:** `migrations/v1.12.0-to-v1.13.0.md`.
- **Affects materialized projects:** **SIM**, mas tolerante. Mudanca e additiva: Framework legado permanece presente e legivel ate v2.0.0 (sunset). Operadores que customizaram referencias a `MODELING_FRAMEWORK.md` em prompts proprios devem atualizar paths para `MODELING_PORTAL/core/lens-NN-{slug}/{taxonomy,axis-cross}.md` em 5-10 minutos manuais.
- **Rollback:** trivial — downgrade para v1.12.0 reabilita Framework como canonical e ignora Portal.

#### Fixed — Auditoria E2E pos-v1.13.0 fechando 11 gaps (4 HIGH + 3 MEDIUM + 4 LOW) [commit adicional]

**Lote 1 — HIGH (5 gaps):**

- **E2E-B (HIGH):** Corrigida referencia quebrada a `_core/ABSTRACTION_AXES_CATALOG.md` em `schemas/briefing/abstraction-output-schema.md:89` (arquivo renomeado em v1.12.0 para `_core/ABSTRACTION/core/AXES_CATALOG.md`).
- **E2E-C (MEDIUM-HIGH):** Removida referencia ao arquivo inexistente `_core/PLUGIN_VERSION_REGISTRY.md` em `schemas/plugin/migration-impact-schema.md:208` — substituida pela fonte canonica real `.claude-plugin/plugin.json#version`.
- **E2E-E (HIGH):** `plugin-coherence-check/SKILL.md` ganhou 2 categorias novas de auditoria:
  - **Categoria O — Sincronia bidirecional Portal ↔ DAG (v1.13.0+):** detecta finding `portal_dag_sync_drift` com 7 sub-categorias (`portal_only_axis`, `dag_only_axis`, `name_mismatch`, `options_mismatch`, `version_drift`, `missing_v113_marker`, `portal_sync_pending`). Cumpre promessa do `PROTOCOLO_SINCRONIA_BIDIRECIONAL_PORTAL_DAG.md`.
  - **Categoria P — Empirico Canonico — coerencia EMPIRICO_PROTOCOL (v1.13.0+):** detecta 5 findings (`empirico_archetype_drift`, `empirico_archetype_missing_code`, `empirico_schema_field_missing`, `empirico_metadata_field_missing`, `empirico_agent_orphan`) + valida artefatos `core/` em projetos materializados.
- **E2E-H (HIGH):** `schemas/project/metadata-schema.md` ganhou 2 campos opcionais novos declarados pelo EMPIRICO_PROTOCOL:
  - `canonization_alert_thresholds` (defaults: warning_days 14, elevated_days 30, disable_all_alerts false)
  - `empirico_custom_archetypes` (catalogo customizado pelo operador alem dos 13 canonicos A-M; precedencia: customizados detectados ANTES dos canonicos)
  - Adicionadas regras de validacao 24 e 25 documentando defaults, override por artefato, quem escreve, quem le.
- **E2E-I (HIGH):** `PROTOCOLO_SINCRONIA_BIDIRECIONAL_PORTAL_DAG.md` atualizado — categoria `portal_dag_sync_drift` agora referencia explicitamente a implementacao real em `plugin-coherence-check categoria O`. Declarado que wave-reviewer e spec-reviewer NAO duplicam essa categoria (responsabilidade do coherence-check do plugin, nao dos reviewers de projeto).

**Lote 2 — MEDIUM (3 gaps):**

- **E2E-D (MEDIUM):** 3 skills antes ausentes adicionadas ao README:
  - `/abstraction-foresight` (v1.11.0+) na secao Briefing
  - `/abstraction-protocol` (v1.10.0+) na secao Briefing
  - `/portal-review` (v1.11.0+) na secao Modeling
- **E2E-F (MEDIUM):** `agents/transversal/brain-map.md` passo 3.5 atualizado para v1.13.0+:
  - Catalogacao agora inclui os 6 campos opcionais novos do EMPIRICO_PROTOCOL (`archetype`, `silence_canonization_alert`, `silence_canonization_reason`, `canonization_alert_extended_until`, `canonization_extension_reason`, `previous_artifact_ids`).
  - Adicionado passo 6 documentando as 2 origens canonicas de artefatos `core/` (conversa livre v1.8.0+ vs comando `/empirico` v1.13.0+) — brain-map nao distingue entre as duas.
- **E2E-J (LOW-MEDIUM):** `_core/EMPIRICO_PROTOCOL.md` ganhou secao "Decisao arquitetural — modo agentico sem templates fisicos" justificando a escolha de NAO materializar 13 templates fisicos para os arquetipos. Consistente com decisao do MODELING_PORTAL/platforms (v1.13.0+). Schema declarativo + agente operacional = pattern canonico do plugin.

**Lote 3 — LOW (4 gaps):**

- **E2E-G (LOW):** `hooks/brain_reverse_link_hook.py` ganhou comentario explicito documentando preservacao automatica dos 6 campos opcionais v1.13.0+ entre updates do hook (preservacao via `re.sub()` seletivo apenas em `last_updated_at` e `briefing_version_at_last_update` — demais campos permanecem intactos).
- **E2E-K (LOW):** `agents/transversal/project-init.md` passo 9 atualizado — mensagem de "Proximos passos" pos-init agora documenta fluxo `/empirico` + `/canonizar` como alternativa ao fluxo classico de briefing. Usuario novo descobre comandos disponiveis.
- **E2E-L (LOW):** Contagem de templates no README corrigida de `16` para `18` (13 brain + 3 app + 2 raiz). Esclarecimento adicional: alem de `templates/`, ha 4 templates internos do plugin em `_core/MODELING_PORTAL/_templates/` (2 moldes do Portal) e `_core/MODELING_PORTAL/platforms/_templates/` (2 moldes agenticos per-plataforma).

#### Affects materialized projects

NAO. Mudancas sao puramente documentais/canonical:

- Schemas atualizados (`metadata-schema.md`, `migration-impact-schema.md`, `abstraction-output-schema.md`) — projetos materializados continuam validos. Novos campos sao opcionais.
- Hook (`brain_reverse_link_hook.py`) ganha apenas comentario explicativo — comportamento operacional inalterado.
- Skills/agentes ganham documentacao + novas categorias de auditoria opcionais.
- Nenhuma mutacao obrigatoria. Categoria O + P do `plugin-coherence-check` so executam quando operador roda `--structural` ou `--full`.

#### Changed — Normalizacao DAG ↔ Portal (commit adicional pos-release v1.13.0)

- **31 lentes em Padrao A canonico:** todas as 31 lentes do MODELING_PORTAL seguem agora estrutura uniforme em `axis-cross.md` com duas tabelas explicitas:
  - `## Eixos de decisao (cross-reference)` — eixos originais do framework legado
  - `## Eixos novos v1.13.0+` — eixos adicionados durante a release v1.13.0
- **Padroes antigos normalizados:**
  - Padrao B (15 lentes com tabela unica mesclada) — lens-5/6/7/27/29 convertidas via separacao automatica em duas tabelas
  - Padrao C (6 lentes com estrutura F2/F3/F4 antiga) — lens-2/15/16/20/24 normalizadas estruturalmente; lens-28 reescrita completa (47 eixos, 7 arquetipos A-G, 25 R-rules)
- **325 eixos v1.13.0+ copiados do DAG para o Portal** nas 9 lentes que tinham eixos novos vivendo apenas no DAG: lens-1/3/4/9/10/11/12/14/22
- **Marcadores normalizados:** todos `(NOVO v1.13.0+)` substituidos por `(v1.13.0+)` canonico
- **Drift residual aceito como divida tecnica:** apos normalizacao estrutural, persiste drift de redacao em ~10-15 eixos por lente (ex: DAG escreve `Estrategia de evals` enquanto Portal escreve `Estrategia evals`; DAG escreve `Engine de workflow` enquanto Portal escreve `Engine workflow`). Drift quase 100% cosmetico — nao gap funcional. Resolucao planejada para v1.13.1+ via agente automatizado `portal-dag-sync`.

#### Fixed — Gap E2E-1 (referencias canonicamente quebradas)

- **9 referencias quebradas a `_core/ABSTRACTION_TAXONOMY.md`** corrigidas para o caminho canonico v1.12.0+ `_core/ABSTRACTION/core/TAXONOMY.md`. Arquivos afetados:
  - `agents/briefing/briefing-ingest.md` (linha 169)
  - `schemas/modeling/abstraction-decisions-schema.md` (linhas 100, 181, 185)
  - `_core/MODELING_PORTAL/_templates/taxonomy.template.md` (linha 87)
  - `schemas/briefing/abstraction-output-schema.md` (linhas 94, 103)
  - `templates/brain/abstraction-decisions.md` (linha 79)
  - `_core/ABSTRACTION_FORESIGHT_PROTOCOL.md` (linhas 59, 96 — formato `ABSTRACTION_TAXONOMY + AXES_CATALOG` sem `.md`)
- Outras validacoes E2E passaram sem gaps adicionais: 31 agentes/schemas/lenses, 20 _core canonicos, JSON valido, cadeia migrations completa.

#### Added — Empirico Canonico (commit adicional pos-release v1.13.0)

- **`_core/EMPIRICO_PROTOCOL.md`** — protocolo canonico que estende `CORE_FOLDER_PROTOCOL.md` (v1.8.0+) com camada de facilitacao cognitiva para criacao e canonizacao de artefatos `core/{tema}/`. Vocabulario canonico do operador via comandos `/empirico` e `/canonizar`.
- **`schemas/core/empirico-archetype-schema.md`** — catalogo declarativo dos **13 arquetipos canonicos** (A-M): A=Raspagem/Scraping, B=Browser/Playwright, C=API/MCP, D=Processamento de dados, E=Validacao UX, F=AI/LLM, G=Infra/Cloud, H=Pagamentos/Billing, I=Mensageria/Notificacoes, J=Auth/Identidade, K=Realtime/Streaming, L=Geracao de conteudo, M=Freeform. Cada arquetipo declara gatilhos + estrutura sugerida + convencoes.
- **`agents/transversal/empirico-bootstrap.md`** — agente que interpreta pedido narrativo do operador, detecta arquetipo via score-based trigger matching, detecta engine canonical no briefing, propoe estrutura com human-gate, cria arquivos com headers canonicos automaticos.
- **`skills/empirico/SKILL.md`** — comando `/empirico {descricao narrativa}` (formas: bootstrap normal, `--status`, `--archetype=<code>`, `--dry-run`).
- **`skills/canonizar/SKILL.md`** — comando `/canonizar {tema}` (alias canonico intuitivo de `/ingest --from-core`). Inclui renomeacao on-canonization quando engine canonical declarada no briefing diverge do nome atual da pasta.

#### Changed — Schema core-artifact estendido

- **`schemas/core/core-artifact-schema.md`** ganha **6 campos opcionais novos** introduzidos pelo EMPIRICO_PROTOCOL:
  - `archetype: enum | null` — codigo do arquetipo canonico (A-M)
  - `silence_canonization_alert: bool | null` — silencia aviso de pre-canonical > 14 dias permanentemente
  - `silence_canonization_reason: string | null` — justificativa textual do silenciamento
  - `canonization_alert_extended_until: "{ISO-8601}" | null` — extensao temporal do aviso ate data especificada
  - `canonization_extension_reason: string | null` — justificativa textual da extensao
  - `previous_artifact_ids: array[string] | null` — IDs antigos preservados em renomeacao on-canonization (genealogia rastreavel)

#### Changed — Referencias canonicas atualizadas com empirico

- **`_core/CORE_FOLDER_PROTOCOL.md`** — versao bumpada de 1.0.0 para 1.1.0. Adicionada secao referenciando `_core/EMPIRICO_PROTOCOL.md` como extensao. Liberdades operacionais explicitas: comandos `/empirico` e `/canonizar` sao **opcionais** — operador continua podendo conversar livremente com chat sem o comando.
- **`_core/PLUGIN_BRIEFING/parts/01-fundacao.md`** — adendo v1.13.0+ ao Principio 16 com vocabulario canonico do empirico.
- **`_core/CLAUDE.md`** — tabela de canonicos ganha entrada `EMPIRICO_PROTOCOL.md`.
- **`CLAUDE.md`** raiz — Principio 16 estendido com adendo v1.13.0+ empirico.
- **`agents/briefing/briefing-ingest.md`** — modo `--from-core` declara alias `/canonizar` v1.13.0+.
- **`agents/transversal/project-structure-curator.md`** — secao "Pasta `core/` — Apontamentos Vivos" ganha colunas `Arquetipo` + `Estado` (canonizado / pre-canonical / silenciado / prazo estendido).
- **`_core/ARCHITECTURAL_PLAYBOOK/secoes/secao-03-estrutura-pastas-projeto.md`** — descricao de `core/` ganha campos novos do schema + comandos canonicos.
- **`_core/ARCHITECTURAL_PLAYBOOK/secoes/secao-06-skills-mapeamento.md`** — tabela de skills ganha entradas `/empirico` e `/canonizar`.
- **`_core/ARCHITECTURAL_PLAYBOOK/secoes/secao-10-versionamento.md`** — entrada v1.13.0 documentada (Portal canonico + Framework deprecated + Sincronia Bidirecional + Empirico).
- **`README.md`** raiz — tabela Transversal ganha `/empirico` e `/canonizar`; Principios Arquiteturais ganha bloco sobre Empirico Canonico.
- **`GUIDE.md`** raiz — nova secao "1.5. Empirico — prova rapida sem ruido (v1.13.0+)" com exemplos e workflow.

#### Material impact

- **Affects materialized projects:** **NAO** — capacidades novas sao opt-in. Comandos so ativam quando operador chama. Projetos que continuam usando `/ingest --from-core` funcionam exatamente como antes (alias preservado funcional).

---

## [1.12.0] - 2026-05-27

### Minor — Portal de Abstracao Multi-Plataforma

Release menor que estende o Portal de Abstracao de v1.10.0/v1.11.0 com **cobertura multi-plataforma**. Anteriormente, abstracao em produto era documentada em 2 arquivos no `_core/` com vies implicito backend SaaS. v1.12.0 reorganiza em estrutura de pastas com **core generico + 6 plataformas especializadas** preservando integralmente o conteudo dos 2 arquivos originais.

#### Added — Estrutura `_core/ABSTRACTION/`

- **`_core/ABSTRACTION/README.md`** — Protocolo do portal multi-plataforma + indice + matriz de roteamento condicional por superficie detectada.
- **`_core/ABSTRACTION/core/`** — 2 arquivos originais movidos integralmente preservados (`TAXONOMY.md` + `AXES_CATALOG.md`).
- **`_core/ABSTRACTION/backend-saas/`** — Refinamentos para backend / SaaS / API:
  - `TAXONOMY.md`: 7 padroes especificos (Outbox, Saga, CQRS, BFF, Service Mesh, Background Worker, Tenant Context Propagation) + 7 heuristicas especificas + 4 arquetipos backend (A=Early, B=Mature, C=Regulado, D=AI-Native) + granularidade total dos 20 componentes do painel + 8 anti-padroes + regras de cross-platform consistency.
  - `AXES_CATALOG.md`: 14 refinamentos sobre eixos genericos + 6 eixos especificos (Multi-Region, Database, Background Execution, Inter-Service Communication, API Surface, Compute Model).
- **`_core/ABSTRACTION/mobile/`** — Refinamentos para iOS / Android / hybrid:
  - `TAXONOMY.md`: 4 camadas novas (Lifecycle Phase, Thread Context, Persistence Local, Sync Layer) + 8 padroes (Repository, MVVM/MVI, Use Case, Lifecycle-Aware, WorkManager, Deep Link Router, Background Sync, Offline Queue) + 13 heuristicas (Offline-first, Cold Start <2s, Bateria, Memory, Network instavel, App Store review, IAP, Migration local, Background budget, Privacy Labels, Theme, Touch target, App Store metadata) + 5 arquetipos (Consumer Freemium, Consumer Premium, Enterprise/MDM, Hybrid Web-Mobile, AI-Native) + 11 anti-padroes.
  - `AXES_CATALOG.md`: 11 refinamentos + 10 eixos novos especificos (Battery, Offline/Connectivity, Background Execution, App Distribution, Platform Coverage, Permissions, Local Persistence, Sync Strategy, IAP/Subscription, Update Strategy).
- **`_core/ABSTRACTION/browser-extension/`** — Refinamentos para Chrome / Firefox / Safari / Edge:
  - `TAXONOMY.md`: 4 camadas (Execution Context — SW/Content/Popup/Options/DevTools/Offscreen, Message Passing, Permissions, Storage Quota) + 7 padroes (Bridge, Persistent Port, Event-Driven SW, Injection Strategy, Offscreen Bridge, Native Messaging, Cross-Browser Shim) + 13 heuristicas + 5 arquetipos (Productivity Standalone, DevTools Companion, Browser Augmentation, Enterprise/Corporate, Replacement UI) + 8 anti-padroes (Manifest V3 specifics).
  - `AXES_CATALOG.md`: 6 refinamentos + 9 eixos especificos (Manifest Version, Browser Coverage, Distribution Channel, Host Permissions Scope, Context Injection Strategy, Storage Strategy, Cross-Context Messaging, Native Messaging, Update Strategy).
- **`_core/ABSTRACTION/desktop-native/`** — Refinamentos para Windows / macOS / Linux:
  - `TAXONOMY.md`: 4 camadas (Main/Renderer Split, IPC, OS Integration, Native Module Bridge) + 8 padroes (Single-Instance Lock, Tray App, Auto-Updater, Code Signing+Notarization, Deep Link Handler, File Association, Drag-and-Drop) + 13 heuristicas (Code signing obrigatorio, Notarization, Delta updates, DPI scaling, Dark mode, Idle detection, Power state, Sandbox macOS, Hardened Runtime, etc.) + 5 arquetipos + 10 anti-padroes.
  - `AXES_CATALOG.md`: 8 refinamentos + 9 eixos especificos (Framework Strategy, Distribution Channel, Update Strategy, Code Signing & Notarization, OS Integration Depth, Single-Instance vs Multi-Instance, Sandbox & Entitlements, Auto-Launch, Plugin Architecture).
- **`_core/ABSTRACTION/cli-tool/`** — Refinamentos para CLI tools (POSIX-compliant):
  - `TAXONOMY.md`: 4 camadas (Command Hierarchy, I/O Contract, Config Discovery, Shell Integration) + 8 padroes (Command/Subcommand/Flag, Pipeable Output, Interactive vs Scripted, Profile/Context, Shell Completion Generation, Plugin Discovery, OAuth Device Flow, Progressive Disclosure) + 15 heuristicas (Exit codes, stderr vs stdout, JSON output, Cores se TTY, Idempotent, --dry-run, Confirmation, Errors actionable, Help, Stdin pipe detection, SIGPIPE, Progress se TTY, Atomic file writes, Auth NUNCA em flags) + 4 arquetipos (Developer Tool, Cloud Companion, System Tool, CI Tool) + 9 anti-padroes.
  - `AXES_CATALOG.md`: 6 refinamentos + 10 eixos especificos (POSIX Compliance, Output Format Negotiation, Config Discovery Strategy, Distribution Channel, Update Strategy, Plugin Architecture, Shell Completion, Auth Method, Profile/Context Multi-Tenant, Interactive vs Scripted Mode).
- **`_core/ABSTRACTION/embedded-iot/`** — Refinamentos para firmware embedded / IoT:
  - `TAXONOMY.md`: 6 camadas (HAL, RTOS, Communication Stack, Power Management, OTA Update, Secure Element/Crypto) + 9 padroes (ISR, Producer-Consumer Queue, State Machine, Watchdog+Recovery, Sensor Fusion, A/B Partition, Power Profile/Duty Cycle, Shadow/Twin, Commissioning/Onboarding) + 14 heuristicas (Watchdog obrigatorio, OTA brick = recall, Memory leak, ISR rapida, Power profile per stack, Crypto hardware, Communication retry, Time sync, Certification cycle, Field debugging, Sensor drift, EMC/EMI/ESD, Secure boot, Provisioning seguro) + 6 arquetipos (Consumer IoT, Industrial IoT, Medical Device, Automotive/Safety-Critical, Battery-Long-Life Sensor, DIY/Maker) + 9 anti-padroes.
  - `AXES_CATALOG.md`: 8 refinamentos + 11 eixos especificos (Power Profile Strategy, Communication Protocol Strategy, OTA Strategy, RTOS Strategy, Crypto Storage Strategy, Provisioning/Commissioning Strategy, Telemetry/Backhaul Strategy, Compliance/Certification Strategy, Lifetime/Lifecycle Strategy, Safety-Critical vs Best-Effort, Edge vs Cloud Processing).
- **`_core/ABSTRACTION/_templates/`** — Templates para futuras plataformas:
  - `platform-taxonomy.template.md`
  - `platform-axes-catalog.template.md`

#### Changed — Path migration (preserva conteudo)

- `_core/ABSTRACTION_TAXONOMY.md` → `_core/ABSTRACTION/core/TAXONOMY.md` (via `git mv` — historia preservada; conteudo doutrinario preservado integralmente; apenas titulo + cross-refs internos atualizados).
- `_core/ABSTRACTION_AXES_CATALOG.md` → `_core/ABSTRACTION/core/AXES_CATALOG.md` (idem).

#### Changed — Cross-refs atualizados em 15 arquivos

- `_core/ABSTRACTION_FORESIGHT_PROTOCOL.md` — protocolo do gate ondular atualizado com tabela de roteamento condicional por superficie + multi-platform consistency.
- `_core/PRODUCT_TAXONOMY_GLOSSARY.md` — Bloco 7 (referencia externa) atualizado com novos paths.
- `_core/CLAUDE.md` — secao nova "Portal de Abstracao Multi-Plataforma (v1.12.0+)".
- `schemas/_graph/edge-schema.md` — paths atualizados; campo `platform` no metadata documentado (additive).
- `schemas/modeling/abstraction-decisions-schema.md` — refs atualizadas.
- `schemas/briefing/abstraction-output-schema.md` — refs atualizadas.
- `agents/modeling/abstraction-foresight.md` — gate consulta core + plataformas detectadas via `metadata.yaml#client_surfaces`.
- `agents/briefing/briefing-ingest.md` — consulta core; condicional plataformas.
- `agents/briefing/briefing-foresight.md` — saida schema-first cruza core + plataformas detectadas.
- `agents/modeling/wave-2/lens-01-domain.md` — passo 4.5 ganha nota v1.12.0 sobre roteamento multi-plataforma.
- `agents/modeling/wave-4/lens-12-integrations.md` — idem.
- `agents/modeling/wave-3/lens-14-coupling.md` — idem.
- `agents/modeling/wave-0/lens-15-opportunities.md` — idem.
- `skills/abstraction-foresight/SKILL.md` — refs atualizadas.
- `skills/abstraction-protocol/SKILL.md` — refs atualizadas.

#### Added — Edge metadata field (additive)

- `schemas/_graph/edge-schema.md` — campo opcional `platform: core | backend-saas | mobile | browser-extension | desktop-native | cli-tool | embedded-iot` no metadata de `consults_canonical`. Default `null`. Edges v1.11.0 sem o campo continuam validos.

#### Notes

- **Sem breaking change.** Projetos materializados em v1.11.0 herdam transparentemente — capabilities additivas + reorganizacao apenas no plugin.
- **Os 2 documentos atuais preservados integralmente.** Conteudo doutrinario nao alterado — apenas movido para `core/` + cross-refs internos atualizados.
- **Cobertura ampla.** Backend SaaS, mobile, browser extension, desktop native, CLI, embedded/IoT — cobre ~95% dos produtos modernos. Templates permitem adicionar plataformas novas (AR/VR, watchOS, Edge Computing, Voice Assistants) em releases futuros.
- **Riqueza preservada.** Cada plataforma materializada com densidade canonica equivalente aos 2 arquivos originais (4-6 camadas + 7-9 padroes + 13-15 heuristicas + 4-6 arquetipos + cross-platform consistency).
- **Migration:** `migrations/v1.11.0-to-v1.12.0.md` (bump-only + capabilities additivas + path migration via git mv).

## [1.11.0] - 2026-05-27

### Minor — Modeling Portal por lente + Abstraction Foresight Gate (gate ondular) + Portal Reviewer

Release menor introduzindo **tres capacidades canonicas grandes** que tornam as lentes de modelagem agnosticas a projeto e fazem doutrina virar dado canonico vivo:

1. **Modeling Portal por lente.** As 31 lentes deixam de carregar doutrina hardcoded. Vocabulario, praticas, anti-padroes, gatilhos, heuristicas, arquetipos e axis-cross passam a viver em **2 documentos canonicos por lente** em `_core/MODELING_PORTAL/lens-{NN}-{slug}/`: `taxonomy.md` + `axis-cross.md`. Total: **62 documentos canonicos novos**. Cada lente, no passo 4.6 do fluxo de operacao, consulta seu portal e declara `consults_canonical` no grafo com sub-tipos `lens_portal_taxonomy` + `lens_portal_axis_cross`.

2. **Abstraction Foresight Gate (gate ondular).** Decisao de abstracao em produto vira **momento proprio no fluxo** — gate que roda **antes do DAG** de cada onda relevante (Ondas 0, 2, 3, 4, 6, 7 tipicamente), com output `abstraction-decisions.md` consumido como input pelo DAG. Lentes apenas materializam decisoes ja tomadas (passo 4.5 do v1.10.0 preservado como fallback quando gate ondular nao foi rodado).

3. **Portal Reviewer (governanca).** Skill `/portal-review` + agente read-only que audita os 62 portais contra agentes, notas manuais do operador (`_review-notes.md`), e declaracoes de projetos materializados. Hook explicito para manter portais vivos.

A release tambem refatora os 31 agentes de lente para substituir o bloco "Conteudo Integral da Lente" (texto longo hardcoded) por bloco curto "Doutrina canonica (referencia cruzada)" apontando para portal + framework.

#### Added — Artefatos canonicos novos no `_core/`

- **`_core/ABSTRACTION_FORESIGHT_PROTOCOL.md`** — Protocolo canonico do gate ondular de abstracao. Define quando rodar (Ondas 0, 2, 3, 4, 6, 7), modos de deteccao (explicita / quase-explicita / implicita / estrategica-recomendada), integracao com DAG (eixos derivados marcados como `axis_source: abstraction-decisions-wave-N`), integracao com lentes (passo 4.5 le artefato).
- **`_core/MODELING_PORTAL/README.md`** — Protocolo canonico do Modeling Portal + indice das 31 lentes + roadmap de materializacao.
- **`_core/MODELING_PORTAL/_templates/taxonomy.template.md`** — Template canonico do `taxonomy.md` por lente.
- **`_core/MODELING_PORTAL/_templates/axis-cross.template.md`** — Template canonico do `axis-cross.md` por lente.
- **`_core/MODELING_PORTAL/lens-{NN}-{slug}/taxonomy.md` (x31)** — Portal taxonomico por lente. Estrategia "atalho via referencia ao framework" — portal referencia `_core/MODELING_FRAMEWORK/lentes/lens-{NN}.md` para doutrina conceitual + adiciona camadas operacionais (gatilhos, conexao com irmas, limites, heuristicas universais).
- **`_core/MODELING_PORTAL/lens-{NN}-{slug}/axis-cross.md` (x31)** — Portal axis-cross por lente. Carrega **4 arquetipos universais** (A=SaaS B2B early, B=Plataforma B2B mature, C=Regulado/Mission-critical, D=AI-Native) + **3 anti-padroes cruzados universais** (maximalismo em early-stage, minimalismo em regulado, vocabulario inconsistente com Lente 1) + **3 sinais universais de premature detection** (briefing raso, predecessoras incompletas, DAG nao decidido) + **3 meta-heuristicas** + **1 regra invalida universal** (reabertura silenciosa de DAG). Conteudo especifico de cada lente materializa em releases v1.11.x via `/portal-review`.

#### Added — Schemas novos

- **`schemas/modeling/abstraction-decisions-schema.md`** — Schema canonico do output do Abstraction Foresight Gate. Define frontmatter (id, type, wave, status, sources, consumers, decision_history, manual_edges) + estrutura do corpo (contexto consumido, resumo executivo, decisoes individuais com decision_id `ad-{wave-N}-{seq}`, kind enumerado nos 18 eixos canonicos + custom, level de deteccao, outcome, lenses_touched, dag_axes_suggested, racional, trade-offs, heuristicas aplicadas).

#### Added — Agentes novos

- **`agents/modeling/abstraction-foresight.md`** — Agente do gate ondular. Detecta candidatos a abstracao em 4 niveis, apresenta saida schema-first emergente (engenheiro de documento), conduz human-gate por decisao, propoe eixos novos para o DAG da mesma onda.
- **`agents/quality/portal-reviewer.md`** — Agente read-only de auditoria dos portais. Cruza portais com agentes (drift), notas manuais (`_review-notes.md`), e projetos materializados (com `--scan-projects`). Findings: `portal_fallback_drift`, `portal_gap_from_project`, `portal_archetype_unused`, `portal_antipattern_never_triggered`, `portal_orphan`, `portal_version_lag`, `portal_template_residuals`.

#### Added — Skills novas

- **`skills/abstraction-foresight/SKILL.md`** — Nova skill `/abstraction-foresight [<wave>]`. Roda gate ondular antes do DAG de uma onda. Output `abstraction-decisions.md` na track ativa.
- **`skills/portal-review/SKILL.md`** — Nova skill `/portal-review [lens-NN | --all | --orphans | --version-lag | --scan-projects]`. Auditoria read-only dos portais.

#### Added — Template novo

- **`templates/brain/abstraction-decisions.md`** — Template canonico do `abstraction-decisions.md` por onda.

#### Changed — Edge schema (additive)

- **`schemas/_graph/edge-schema.md`** — `consults_canonical` ganha sub-tipo `consultation_kind` no metadata (6 valores: `lens_portal_taxonomy`, `lens_portal_axis_cross`, `abstraction_detection` (legado v1.10.0), `abstraction_decision_gate`, `abstraction_modeling`, `other`). Campos novos no metadata: `portal_version_at_consultation`, `archetype_identified`, `axis_combination_coherence`. Tudo additive — projetos v1.10.0 sem o campo `consultation_kind` sao tratados como `abstraction_detection` (preserva semantica historica).

#### Changed — 31 agentes de lente (refactor)

- **`agents/modeling/wave-*/lens-*.md` (todos os 31)** — Tres mudancas estruturais:
  - (1) Principio novo "Portal Canonico da Lente — consulta obrigatoria (v1.11.0+)" (numerado 9 ou 10 conforme lente ja tinha principio 9 do v1.10.0).
  - (2) Passo 4.6 novo no fluxo de operacao — "Consulta ao Portal Canonico da Lente". 9 etapas: ler taxonomy.md, ler axis-cross.md, aplicar gatilhos, cruzar DAG com axis-cross (identificar arquetipo + coerencia + praticas + trade-offs), premature detection com human-gate, anti-padrao com human-gate, registrar em `decisions[].portal_consultation`, declarar edges `consults_canonical`, modelar respeitando portal.
  - (3) Bloco "Conteudo Integral da Lente" (texto longo hardcoded — 50-100+ linhas por agente) substituido por bloco "Doutrina canonica (referencia cruzada)" curto (~25 linhas) apontando para portal + framework + eixos canonicos.

#### Changed — 4 agentes de lente do v1.10.0 (integracao com gate ondular)

- **`lens-01-domain`, `lens-12-integrations`, `lens-14-coupling`, `lens-15-opportunities`** — Passo 4.5 atualizado: agora primeiro le `abstraction-decisions-wave-{N}.md` (se existir) para materializar decisoes ja tomadas no gate ondular; fallback para deteccao reativa (comportamento v1.10.0) quando gate nao foi rodado. Edges declaram `consultation_kind: abstraction_modeling` (substitui `abstraction_detection`) quando origem foi o gate.

#### Changed — Agentes auxiliares

- **`agents/modeling/decision-axes-gate.md`** — Passo 4.quad novo: DAG le `abstraction-decisions-wave-{N}.md` como input adicional estruturado. Eixos sugeridos pelas decisoes de abstracao passam para confirmacao final do operador junto com eixos canonicos. Eixos confirmados gravados em `_dag.md` com `axis_source: abstraction-decisions-wave-{N}` (em vez de `canonical`).
- **`agents/modeling/phase-2/phase-2-orchestrator.md`** — Passo 2 instruido para re-consulta obrigatoria do portal da lente em Fase 2 (Stack Gate pode mudar arquetipo / combinacao de eixos).
- **`agents/evolving/evolving-feature.md`** — Camada 2 (Modelagem) instruida para re-consulta obrigatoria do portal quando feature toca lente. Feature pode mover produto para arquetipo diferente.
- **`agents/evolving/evolving-bugfix.md`** — Passo 6 instruido para re-consulta do portal quando bug toca lente. Bug que expoe gap no portal e sinalizado para `/portal-review`.
- **`agents/quality/wave-reviewer.md`** — Categoria nova 5.11 `lens_portal_compliance` com 5 sub-findings: `lens_portal_not_consulted` (high), `lens_portal_partial_consultation` (high), `lens_portal_not_yet_materialized` (medium — transitional), `antipattern_combination_unaddressed` (high), `premature_lens_unaddressed` (medium).

#### Changed — Indice canonico

- **`_core/CLAUDE.md`** — Secao nova "Portais de Lente (v1.11.0+)" com tabela compacta de consumers + namespace no grafo + versionamento independente. Entrada para `ABSTRACTION_FORESIGHT_PROTOCOL.md` na secao "Protocolos canonicos". Entradas para os 2 templates do portal na secao "Templates".

#### Notes

- **Sem breaking change.** Projetos materializados em v1.10.0 herdam transparentemente — capabilities sao additivas, lidas em runtime pelos agentes.
- **Sem mutacao em modelagens existentes.** Lentes ja modeladas em projetos materializados nao sao re-modeladas. Portal canonico ativa-se para futuras invocacoes de `/model`, `/dag`, `/phase2`, `/feature`, `/fix`.
- **P1 honrado integralmente.** Decisao de produto continua sendo do operador. Lentes nao modelam combinacao anti-padrao sem human-gate. Gate ondular nao decide sem operador.
- **Conteudo dos portais.** Materializado com **conteudo universal** (4 arquetipos + 3 anti-padroes + 3 sinais + 3 meta-heuristicas + 1 regra invalida). Conteudo **especifico de cada lente** materializa em releases v1.11.x via `/portal-review` detectando aprendizados em projetos reais.
- **Migration:** `migrations/v1.10.0-to-v1.11.0.md` (chain continuity + capabilities additivas).

## [1.10.0] - 2026-05-27

### Minor — Capacidade taxonomica de abstracao em briefing + portal de consulta condicionada em lentes de modelagem

Release menor introduzindo **vocabulario doutrinario detalhado sobre abstracao em plataformas**, distribuido em tres frentes complementares:

1. **Capacidade de briefing** — `briefing-ingest` e `briefing-foresight` ganham consciencia de abstracao. Ingest aplica termos canonicos em **negrito** na prosa quando detecta abstracao implicita ou explicita. Foresight ganha capacidade **schema-first sob demanda** — age como engenheiro de documento e produz saida estruturada de forma emergente cruzando taxonomia detalhada + catalogo de 18 eixos transversais + contexto do projeto.

2. **Portal de consulta condicionada nas lentes** — quatro lentes (`lens-01-domain`, `lens-12-integrations`, `lens-14-coupling`, `lens-15-opportunities`) ganham **portal de consulta + human-gate**. As lentes NAO modelam abstracao por padrao (abstracao e decisao de produto -> decisao humana, P1). Quando o briefing menciona ou implica abstracao tocando o escopo da lente, ela consulta a taxonomia canonica, apresenta padroes detectados ao operador, e aguarda decisao explicita (`modelar` | `adiar` | `descartar`). Sem aprovacao, comportamento da lente identico ao pre-v1.10.0.

3. **Rastreabilidade no grafo** — novo edge type `consults_canonical` registra genealogia de decisao de abstracao. Soft / additive — projetos materializados pre-v1.10.0 continuam validos sem este edge.

#### Added — Artefatos canonicos novos no `_core/`

- **`_core/ABSTRACTION_TAXONOMY.md`** — Taxonomia detalhada: 11 camadas (Domain -> External System), 15 padroes de composicao (Module, Service, Provider, Adapter, Gateway, ACL, Registry, Resolver, Policy, Feature Flag, Orchestrator, Broker, Middleware, Decorator, Facade) com 4 distincoes que confundem, 20 componentes do painel administrativo, 14 heuristicas finais.
- **`_core/ABSTRACTION_AXES_CATALOG.md`** — Catalogo de 18 eixos transversais de abstracao em plataformas SaaS (Provider, Environment, Tenant, Feature, Workflow, Policy, Role-Permission, Content, Template, Resource, Pricing, Identity, Schema-Data, Execution, Experience, Localization, Event, State) + visao geral de composicao e maturidade + contrato de uso pelo foresight.
- **`_core/CLAUDE.md`** — Indice canonico de artefatos `_core/` consumidos pelo grafo materializado dos projetos (novo em v1.10.0). Cataloga taxonomias, protocolos, frameworks com `node_kind` e consumers conhecidos. Usado por `brain-map` no passo 3.6 para resolver nodes `plugin_core:*`.

#### Added — Schemas novos

- **`schemas/briefing/abstraction-output-schema.md`** — Meta-schema declarando invariantes (Inv-1 a Inv-7) da saida estruturada **schema-first** que o foresight gera sob medida quando o operador pede sugestoes sobre abstracao. Forma emergente, gerada como engenheiro de documento.

#### Added — Skills novas

- **`skills/abstraction-protocol/SKILL.md`** — Protocolo canonico de consulta a taxonomia de abstracao. Declara Regras 1 (ingest narrativo), 2 (foresight schema-first sob demanda), 3 (lentes de modelagem condicionadas + human-gate bloqueante). Protocolo reutilizavel para futuros consumidores.

#### Added — Edge type novo

- **`schemas/_graph/edge-schema.md` — `consults_canonical`** — Genealogia de decisao de abstracao. Aponta de artefato do Brain (lente) para artefato canonico do plugin em `_core/`. Sem reverse (`_core/` do plugin nao guarda back-link). Status mais simples (sem stale por mtime — versionamento SemVer do plugin cuida da evolucao). Soft / additive — nao bloqueia revisores. Schema dos campos novos no metadata: `consultation_context`, `outcome` (modeled | deferred | discarded), `approved_at`, `plugin_version_at_consultation`.

#### Changed — Agentes existentes

- **`briefing-ingest`** — Principio 10 novo (deteccao de abstracao implicita ou explicita) + subsecao "Aplicacao da Taxonomia de Abstracao" (gatilhos: termos de camada/padrao/painel/eixo + padroes implicitos como trocar fornecedor / ligar feature por cliente / isolar dados por organizacao / regras configuraveis em runtime / retry-fallback / saga / event-broker) + acao do agente (consulta `ABSTRACTION_TAXONOMY.md`, aplica termos em negrito, reusa consistentemente) + comportamento quando operador pede sistematizacao explicita (saida schema-first via meta-schema) + limites (taxonomia como vocabulario interno, briefing continua agnostico de stack).
- **`briefing-foresight`** — Principio 9 novo (capacidade schema-first sob demanda em abstracao) + subsecao "Foresight de Abstracao" (gatilhos explicito/implicito, fluxo consultando ambos os documentos canonicos, escolha de forma emergente, heuristicas como guarda-corpo, eixos fora dos 18 quando projeto pedir) + categoria `abstraction` adicionada ao YAML de sugestoes como fallback.
- **`lens-01-domain`** — Principio 9 novo (deteccao de abstracao — consulta condicionada + human-gate) + subsecao "Deteccao de Abstracao" (gatilhos: Application Service vs Domain Service, ACL entre bounded contexts) + passo 4.5 do fluxo de operacao.
- **`lens-12-integrations`** — Principio 9 + subsecao "Deteccao de Abstracao" (gatilhos: Provider trocavel, Driver/SDK, Middleware/Pipeline, Gateway, fallback automatico) + passo 4.5 do fluxo.
- **`lens-14-coupling`** — Principio 9 + subsecao "Deteccao de Abstracao" (gatilhos: substituibilidade, Provider Registry/Resolver/Policy, Decorator, Facade, composable/MACH aprofundamento, ACL em todas as fronteiras) + passo 4.5 do fluxo.
- **`lens-15-opportunities`** — Principio 9 + subsecao "Deteccao de Abstracao" (gatilhos: Capability Catalog, optionality via abstracao, platform plays, PBCs/MACH como vetor de expansao) + passo 4.5 do fluxo. Cruza ambos os documentos canonicos (taxonomia + catalogo de eixos).
- **`brain-map`** — Passo 3.6 novo — varrer artefatos canonicos do plugin `_core/` referenciados por edges `consults_canonical`. Namespace `plugin_core:` no `node_index`. Sem reverse. Status mais simples (sem stale por mtime).

#### Changed — Glossario taxonomico

- **`_core/PRODUCT_TAXONOMY_GLOSSARY.md`** — Bloco 7 — Abstracao (referencia externa) — aponta para `ABSTRACTION_TAXONOMY.md` + `ABSTRACTION_AXES_CATALOG.md` sem inflar o glossario macro. Declara consumidores conhecidos e o porque de viverem separadamente.

#### Notes

- **Sem breaking change.** Projetos materializados em v1.9.1 herdam transparentemente — capabilities sao additivas, lidas em runtime pelos agentes.
- **Sem mutacao em briefings ou modelagens existentes.** Capacidade taxonomica ativa-se em novas iteracoes de `/ingest`, `/foresight`, `/model`.
- **P1 honrado integralmente.** Abstracao continua sendo decisao de produto -> decisao humana. Lentes nao modelam sem aprovacao explicita.
- **Migration:** `migrations/v1.9.1-to-v1.10.0.md` (bump-only + capabilities additivas).

## [1.9.1] - 2026-05-27

### Patch — Auditoria E2E v1.9.0 + 9 gaps fechados (chain continuity)

Patch release fechando 9 gaps detectados em auditoria E2E do plugin v1.9.0, distribuidos em 3 niveis de severidade (2 CRITICAL + 4 HIGH + 3 MEDIUM). Sem mudanca de schema canonico — apenas alinhamento de skills/agentes/hooks/schemas que nao foram tocados pelo v1.9.0 mas precisavam estar cientes de single-repo + committer canonico + curator. Projetos materializados em v1.9.0 herdam transparentemente via `chain_continuity_bump`.

#### Fixed — Gaps CRITICAL (2)

- **G1 — `/push` SKILL.md ganha Step 0 (committer canonico)** — antes apenas `/commit` e `/pr` tinham. `/push` precisa do mesmo protocolo para detectar commits feitos via `git commit` direto (fora do plugin) com committer errado e re-configurar `.git/config` local antes que futuros commits saiam incorretos.
- **G2 — `/evolve-briefing` SKILL.md invoca `/brain-map rebuild`** — antes era a unica skill que tocava Brain SEM invocar rebuild. Agora alinhada com `/model`, `/spec`, `/plan`, `/task`, `/gate-arch`, `/gate-stack`, `/phase2`, `/feature`, `/fix`. Rebuild invoca curator automaticamente (sub-passo final v1.9.0+).

#### Fixed — Gaps HIGH (4)

- **G3 — `/brain-map` SKILL.md menciona curator como sub-passo final** — antes a interface publica da skill nao declarava que `rebuild` atualiza `{repo-root}/CLAUDE.md`. Documentacao desalinhada com agent.
- **G4 — `/migrate-project` SKILL.md menciona curator em modo `migration`** — Step 6.1 novo declara invocacao automatica do curator apos cadeia concluir. Garantia canonica de que `{repo-root}/CLAUDE.md` reflete `metadata.yaml#plugin_version` final.
- **G5 — `schemas/briefing/briefing-schema.md` declara bloco "Apontamento Canonico para `core/`"** cravado retroativamente (era estrutura canonica desde v1.8.0 mas nao estava no schema do briefing). Reviewers podem agora validar conformidade do bloco.
- **G6 — `hooks/brain_reverse_link_hook.py` docstring esclarece interacao com `{repo-root}/CLAUDE.md`** (gerido pelo curator, fora do escopo do hook; operador pode editar manualmente fora das 4 secoes alvo do curator).

#### Fixed — Gaps MEDIUM (3)

- **G7 — `/plugin-coherence-check` SKILL.md ganha 7 validacoes canonicas v1.9.0+** — finding novos: `repositories_schema_drift_v190`, `curator_agent_missing_v190`, `canonical_description_schema_drift_v190`, `project_root_template_drift_v190`, `committer_canonico_drift_v190`, `skill_curator_unaware_v190`, `migration_chain_broken_v190`.
- **G8 — `/plugin-status` reporta features canonicas v1.8.0+ e v1.9.0+** — verifica presenca de pasta `core/` artifacts, agente curator, campo `canonical_description`, secao "Resolucao de Committer canonico" em `git-ops`.
- **G9 — `/status` reporta estado v1.9.0+ do projeto materializado** — passo 7.0.5 novo: valida `plugin_version` vs plugin instalado, `repositories.project` vs `git remote get-url origin`, committer canonico (`git_author` vs `git config user.*`), `{repo-root}/CLAUDE.md` sincronizado, drift `core_drift_index` ativo.

#### Migration v1.9.0 -> v1.9.1 (chain continuity bump)

Sem mutacao obrigatoria em projetos materializados. Migration registrada como `chain_continuity_bump` (`estimated_duration: 0 minutos`) — preserva cadeia para projetos em v1.9.0. Detalhes em `migrations/v1.9.0-to-v1.9.1.md`.

---

## [1.9.0] - 2026-05-27

### Minor — Single-repo canonico + Committer canonico vivo + {repo-root}/CLAUDE.md vivo via project-structure-curator

Release minor introduzindo tres mudancas canonicas consolidadas:

1. **Single-repo canonico** — abolicao de `repositories.app` + `repositories.brain` separados em favor de `repositories.project` unico. O `{repo-root}/` (raiz do projeto, contendo `{slug}-brain/`, `{slug}-app/`, `core/`) e **um unico repositorio git**.
2. **Committer canonico vivo** — `git-ops` sincroniza `git config user.name` + `user.email` do `.git/` local do projeto com `metadata.yaml#git_author` antes de cada commit. Substitui heranca de `git config global` que podia divergir do operador real do projeto (commits com nome errado).
3. **`{repo-root}/CLAUDE.md` vivo** — agente novo `project-structure-curator` mantem "Estrutura do Projeto" + "Pasta `core/` — Apontamentos Vivos" + versoes do plugin/briefing sincronizadas. Invocado como sub-passo final do `/brain-map rebuild`. Token-efficient (read-from-snapshot-only — consome ~3 reads, ~100kB; nao re-le arquivos individuais do Brain/core/).

**Esta release afeta projetos materializados em v1.8.x** — operador precisa rodar `/migrate-project` para conformar ao layout v1.9.0. Migration documentada em `migrations/v1.8.1-to-v1.9.0.md` (Step 3 com human-gate em duas etapas para consolidar `.git/` separados se houver).

#### Added — Agente novo `project-structure-curator` (`agents/transversal/project-structure-curator.md`)

Curator mantem 3 alvos sincronizados:
- `{repo-root}/CLAUDE.md` (estrutura + apontamentos core/ + versoes plugin/briefing)
- `{slug}-brain/briefing/parts/<part>.md` (tabela viva dentro do bloco "Apontamento Canonico" no modo `from-core`)
- (reflexivo) `{slug}-app/<subpasta>/CLAUDE.md` via `claude-md-generator` estendido

**Read-from-snapshot-only:** consome apenas `index.yaml` + `{slug}-brain/CLAUDE.md` + `{repo-root}/CLAUDE.md`. Sub-passo final do `/brain-map rebuild`. Modos: `default`, `from-core`, `migration`, `dry-run`.

#### Added — Campo novo `node_index[node_id].canonical_description` no graph-snapshot-schema

Populado pelo `brain-map` durante o rebuild via cascata canonica (frontmatter `description:` -> `discriminator:` -> primeiro H1 -> `core_artifact_id` traduzido -> fallback canonico por path). Consumido pelo curator sem precisar reabrir arquivos. Tamanho recomendado: ate 120 caracteres. Idempotente.

#### Changed — `metadata.yaml#repositories`: 2 campos -> 1 campo

```diff
- repositories:
-   app: <url-app-ou-null>
-   brain: <url-brain-ou-null>
+ repositories:
+   project: <url-do-repo-unico-ou-null>
```

Schema atualizado em `schemas/project/metadata-schema.md` (regra 4 reescrita). Template inicial em `templates/brain/metadata.yaml` atualizado.

#### Changed — `git-ops` agent (`agents/transversal/git-ops.md`)

- Resolucao de repositorio via `repositories.project` (sem escopo app/brain).
- **Secao nova "Resolucao de Committer canonico"** — protocolo automatico de sincronizacao de `git config user.*` local com `metadata.yaml#git_author`.
- Step 2.5 obrigatorio em todo fluxo Git.

#### Changed — `project-init` agent (`agents/transversal/project-init.md`)

- Step 3.5 novo: `git init` no `{repo-root}/` + aplica committer canonico + cria `.gitignore` + configura `remote origin`.
- Step 8.5 novo: baseline commit no `.git/` do projeto inicializado.
- `project_inputs.repositories` reduzido a campo unico `project`.

#### Changed — `brain-map` agent (`agents/transversal/brain-map.md`)

- Step 4.6 novo: popular `canonical_description` em cada entry do `node_index` via cascata canonica.
- Step 15.5 novo: invocar `project-structure-curator` como sub-passo final (apos regenerar `{brain}/CLAUDE.md`).

#### Changed — `migrate-project` agent (`agents/transversal/migrate-project.md`)

- Step 5.2 novo: invocar curator em modo `migration` apos cadeia concluir — garante que `{repo-root}/CLAUDE.md` reflete `metadata.yaml#plugin_version` final.

#### Changed — `briefing-ingest` agent (modo `--from-core`)

Apos gravar narrativa no briefing + atualizar header do `core/`, invoca `/brain-map rebuild` automaticamente (que por sua vez invoca curator no modo `from-core`). Operador nao precisa rodar comando extra.

#### Changed — `claude-md-generator` agent (`agents/transversal/claude-md-generator.md`)

Bloco novo: secao "Estrutura do Projeto" reflexiva para `{slug}-app/<subpasta>/CLAUDE.md` — versao escopada da estrutura raiz, focada na subpasta + ponteiros para Brain via `reverse_index`.

#### Changed — Skills git (commit, push, pr, repo-config)

- `/repo-config`: argumentos `--app` + `--brain` substituidos por `--project`. Caso legado (metadata pre-v1.9.0 com 2 campos): aborta e instrui `/migrate-project`.
- `/commit`: Step 0 obrigatorio sincroniza committer canonico antes de qualquer operacao. Brain + App + core/ podem ser misturados livremente no mesmo commit.
- `/push` + `/pr`: resolucao de remoto via `repositories.project` (sem escopo).

#### Changed — Templates atualizados

- `templates/project-root-claude-md.md`: nota anti-esquecimento de migration no header + tabela Repositorios com 1 linha + secao "Pasta `core/` — Apontamentos Vivos" formatada com colunas (Tema/Arquivo | Tipo | Apontado em | Drift) + diretrizes do curator.
- `templates/brain/metadata.yaml`: `repositories.project: null` no template inicial.

#### Changed — Doutrina canonica refletida em `_core/`

- `_core/PLUGIN_BRIEFING/parts/05-operacao-e-meta.md`: doutrina single-repo + committer canonico + CLAUDE.md raiz vivo.
- `_core/ARCHITECTURAL_PLAYBOOK/secoes/secao-03-estrutura-pastas-projeto.md`: sub-secoes 3.1 (CLAUDE.md raiz + core/) e 3.2 (single-repo + committer canonico).
- `_core/ARCHITECTURAL_PLAYBOOK/secoes/secao-05-agentes-transversais.md`: 5.3 (git-ops atualizado), 5.6 (project-init expandido com steps v1.9.0+), 5.7.5 (project-structure-curator novo), tabela de cores atualizada.
- `_core/ARCHITECTURAL_PLAYBOOK/secoes/secao-09-mcps-fallbacks.md`: git-ops single-repo + committer canonico.
- `_core/ARCHITECTURAL_PLAYBOOK/secoes/secao-10-versionamento.md`: catalogo de releases v1.8.0 + v1.8.1 + v1.9.0 cravado retroativamente.

#### Migration v1.8.1 -> v1.9.0

Documentada em `migrations/v1.8.1-to-v1.9.0.md`. Steps:
1. Validar repo git limpo + criar tag de backup `pre-migration-v1.9.0`
2. Migrar `metadata.yaml#repositories.{app,brain}` -> `repositories.project` (human-gate para escolher URL preservada)
3. **Consolidacao de `.git/` separados** (manual, human-gate em duas etapas) — 3 opcoes: preservar historico do Brain / do App / comecar repo unico do zero
4. Sincronizar `git config user.*` local com `metadata.yaml#git_author`
5. Atualizar `{repo-root}/CLAUDE.md` para template v1.9.0 + invocar curator
6. Bump `plugin_version` + `plugin_version_history` + `last_successful_migration`

**Caso especial Soul Inbox:** ja tem `.git/` na raiz desde a migration v1.8.0->v1.8.1. Step 3 vira no-op.

---

## [1.8.1] - 2026-05-27

### Patch — Auditoria E2E v1.8.0 + 11 gaps fechados (chain continuity)

Patch release fechando 11 gaps detectados em auditoria E2E do plugin v1.8.0, distribuidos em 3 niveis de severidade (3 CRITICAL + 3 HIGH + 5 MEDIUM). Sem mudanca de schema canonico — apenas alinhamento de documentacao e ampliacao de cobertura em agentes/skills/schemas que nao foram tocados pelo v1.8.0 mas precisavam estar cientes de `core/`. Projetos materializados em v1.8.0 herdam transparentemente via `chain_continuity_bump`.

#### Fixed — Gaps CRITICAL (3)

- **G1 — `schemas/_graph/graph-snapshot-schema.md` declara `core_drift_index[]`** + namespace `core:` no `node_index`. Antes do patch, o agente `brain-map` materializava `core_drift_index[]` no `index.yaml` (passo 11.6.5) mas o schema canonico do snapshot nao declarava o campo — inconsistencia entre agente e schema.
- **G2 — `schemas/project/metadata-schema.md` declara `core_drift_thresholds`** (regra 23 nova) como bloco opcional v1.8.0+ com defaults canonicos. Sem isso, customizacao do operador era flagada como campo desconhecido.
- **G3 — `migrations/README.md` ganha entries `1.7.0 -> 1.8.0` + `1.8.0 -> 1.8.1`**. Sem isso, `/migrate-project` nao encontrava cadeia continua para projetos materializados em v1.7.x ou v1.8.0.

#### Fixed — Gaps HIGH (3)

- **G4 — `CLAUDE.md` do plugin atualizado para v1.8.1** com bloco `core/` na "Estrutura de Projeto" + adendo v1.8.0+ no Principio 16.
- **G5 — `README.md` do plugin atualizado** com bloco `core/` na "Estrutura de Projeto" + paragrafo dedicado a pasta `core/` com convencao do header canonico e referencia ao `_core/CORE_FOLDER_PROTOCOL.md`.
- **G6 — `GUIDE.md` do plugin** ganha subsecao 2.1 ("Modo `/ingest --from-core` (v1.8.0+)") com fluxo completo: Sistematizacao Preview obrigatoria, gravacao no briefing, atualizacao do header do core, doutrina canonica de divergencia.

#### Fixed — Gaps MEDIUM (5)

- **G7 — `/brain-query` ganha 3 query types** novos: `core-artifacts` (lista nodes `core:` indexados), `core-drift` (lista entries de `core_drift_index[]` filtradas por severidade), `empirical-anchors <path>` (lista artefatos `core/` apontados por secao do briefing).
- **G8 — `/brain-trend` reporta core_drift historico** no relatorio markdown: nova secao "Core drift historico" com tabela temporal de edges `empirical_anchor` que entraram/sairam do `core_drift_index[]` ao longo dos snapshots, tendencia agregada, edges com drift cronico.
- **G9 — `/brain-graph-export` cobre namespace `core:`** + tipo `empirical_anchor`. Filtro `--phase=core` novo. Cluster `cluster_core` visualmente distinto. Cor laranja em edges com `metadata.drift_severity >= medium`.
- **G10 — `wave-reviewer` e `spec-reviewer` detectam `core_artifact_drift_referenced_by_modeling`/`_by_spec`** (passos 5.7 e 5.6 respectivamente). Findings nao bloqueantes — alertam quando lente ou spec aponta para `core/` defasado em relacao ao briefing.version corrente.
- **G11 — `hooks/hooks.json` description atualizada** para mencionar dual scope (Brain + `core/`).

#### Migration v1.8.0 -> v1.8.1 (chain continuity bump)

Sem mutacao obrigatoria em projetos materializados. Migration registrada como `chain_continuity_bump` (`estimated_duration: 0 minutos`) — preserva cadeia para projetos em v1.8.0. Detalhes em `migrations/v1.8.0-to-v1.8.1.md`.

---

## [1.8.0] - 2026-05-27

### Minor — Pasta `core/` como verdade empirica complementar ao Brain

Release minor introduzindo governanca canonica da pasta `{repo-root}/core/` que vive **fora do Brain**, no monorepo do projeto (irma de `{slug}-brain/` e `{slug}-app/`). **Esta release afeta projetos materializados v1.7.x que ja usam `core/` informalmente** (ex.: Soul Inbox com `core/partner-discovery/`) — operador precisa rodar `/migrate-project` para injetar headers canonicos retroativamente. Migration documentada em `migrations/v1.7.0-to-v1.8.0.md`.

#### Added — Protocolo canonico `_core/CORE_FOLDER_PROTOCOL.md`

Doutrina canonica completa da pasta `core/`: proposito (verdade empirica complementar), posicao no monorepo, lifecycle (criacao livre -> apontamento via `/ingest --from-core` -> monitoramento de drift), liberdades operacionais (sem agente dedicado, sem template rigido, sem schema de conteudo — apenas o header e regulado), doutrina canonica de divergencia briefing x core na fase de modelagem (artefatos do `core/` sao fonte da verdade empirica), apontamento canonico do briefing para `core/`, hooks de injecao/atualizacao automatica de header, materializacao no grafo via brain-map, thresholds de drift (info/medium/high/critical).

#### Added — Schema canonico `schemas/core/core-artifact-schema.md`

Frontmatter YAML minimo com 9 campos obrigatorios para todo arquivo `.md` sob `core/{tema}/`: `core_artifact_id` (formato `cd-{tema}-{slug}`), `type: core_artifact`, `core_kind` (enum: `mockup | empirical_report | decisions_log | data_sample | freeform`), `created_at`, `last_updated_at`, `briefing_version_at_creation`, `briefing_version_at_last_update`, `pointed_from_briefing` (bool), `pointed_from_anchors[]` (paths das secoes do briefing). Campos opcionais: `notes`, `related_lenses[]`, `canonical_decisions[]`, `empirical_rounds`, `external_references[]`.

#### Added — Tipo `empirical_anchor` no `schemas/_graph/edge-schema.md`

Novo `EdgeType` canonico para edges Brain -> core/ (forward) + reverse `empirical_anchor_reverse` (back-link materializado via `pointed_from_anchors[]` no header). Status `core_drift` novo: edge tecnicamente valid mas com drift entre `briefing.version` corrente e `core_artifact.briefing_version_at_last_update` alem do threshold. Namespace `core:` novo no `node_index` (formato `core:cd-{tema}-{slug}`). Edge ganha 4 campos novos em `metadata`: `core_artifact_briefing_version_at_last_update`, `briefing_version_current`, `drift_detected`, `drift_magnitude`, `drift_severity`.

#### Added — Hook estendido `hooks/brain_reverse_link_hook.py`

Detecta edicoes em `{repo-root}/core/**/*.md` (alem do Brain existente). Comportamento:
- **Arquivo novo sem header:** injeta header canonico via `hooks/get_timestamp.py` (v1.7.0+) + leitura de `{slug}-brain/briefing/briefing.md#version` + heuristica de `core_kind` (inferido por path + conteudo).
- **Arquivo com header existente:** atualiza apenas `last_updated_at` + `briefing_version_at_last_update` (preserva `created_at`, `briefing_version_at_creation`, `core_artifact_id`, `core_kind`, `pointed_from_*`).
- Detecta `{repo-root}` via diretorio pai do Brain irmao; le `briefing.version` do frontmatter do briefing-mestre.

#### Added — Skill `/ingest --from-core <path>` (modo novo no `briefing-ingest`)

Absorve artefato de `core/{tema}/*.md` no briefing como narrativa canonica + cria ancora bidirecional `empirical_anchor` no grafo. Fluxo:
1. Le artefato `core/` + valida header canonico
2. Sistematizacao Preview obrigatoria (v1.7.0 fluxo) com tema canonico + tipo + resumo narrativo + secao alvo proposta + bloco "Apontamento Canonico" + lentes da modelagem afetadas + conflitos canonicos
3. Operador aprova / ajusta / rejeita
4. Apos aprovacao: grava narrativa no briefing + bloco "Apontamento Canonico" + atualiza header do `core/` com `pointed_from_briefing: true` e `pointed_from_anchors[]`
5. Recomenda `/brain-map rebuild` para materializar edges

#### Added — Drift detection no `/radar`

Findings `core_drift` adicionados a `briefing-radar` e `gap-radar` (via `_graph/index.yaml#core_drift_index[]` preenchido por `brain-map` passo 11.6.5). Severidade calculada por max(dimensao_versao, dimensao_tempo): `info` (1 patch atras), `medium` (1 minor OU 7+ dias), `high` (2+ minor OU 30+ dias), `critical` (1 major atras). **Nao bloqueante** — alerta para decisao humana. Thresholds customizaveis via `{slug}-brain/metadata.yaml#core_drift_thresholds`.

#### Added — Brain-map varredura seletiva de `core/`

`brain-map rebuild` (passo 3.5 novo) varre `{repo-root}/core/**/*.md` apenas quando referenciado por path-anchor de artefato do Brain. Materializa nodes `core:{core_artifact_id}` no `node_index` + edges `empirical_anchor` (forward + reverse) + `core_drift_index[]` no `index.yaml`. Artefatos `core/` nao referenciados ficam fora do grafo.

#### Added — Templates novos

- `templates/project-root-claude-md.md` — template do `{repo-root}/CLAUDE.md` com declaracao canonica da estrutura `{slug}-app/` + `{slug}-brain/` + `core/`, secao "Fontes da Verdade — Brain + core/" + "Pasta `core/` — Conteudo Atual" (tabela extensivel)
- `templates/core-folder-readme.md` — template do `{repo-root}/core/README.md` com convencao da pasta

#### Changed — `/init` gera `CLAUDE.md` raiz + pasta `core/` vazia

`project-init.md` agent estendido com passos 4.5 (CLAUDE.md raiz a partir de template) + 4.6 (pasta `core/` com `.gitkeep` + `README.md`).

#### Changed — Principio 16 ganha adendo sobre `core/`

`_core/PLUGIN_BRIEFING/parts/01-fundacao.md` Principio 16 ganha bloco "Adendo v1.8.0+" explicando vinculo briefing x core/, materializacao no grafo, deteccao de drift e doutrina canonica de divergencia na modelagem.

#### Migration v1.7.0 -> v1.8.0

Documentada em `migrations/v1.7.0-to-v1.8.0.md`. Steps:
1. Criar `{repo-root}/core/` se ausente (idempotente)
2. Gerar/atualizar `{repo-root}/CLAUDE.md` a partir do template v1.8.0 (preserva customizacoes via diff manual com human-gate)
3. Injetar header canonico nos arquivos existentes em `core/{tema}/*.md` (apenas se ja existem subpastas) — dry-run + human-gate por arquivo
4. `/brain-map rebuild` para materializar edges `empirical_anchor` retroativos + `core_drift_index[]` inicial

---

## [1.7.0] - 2026-05-25

### Minor — Briefing taxonomico + Preview + Timestamp real + Branches numeradas + Eliminacao do consolidated

Release minor consolidando quatro mudancas alinhadas na fase de Briefing e na governanca de branches/timestamps. **Esta release afeta projetos materializados** (Soul Inbox e outros em v1.6.x) — operador precisa rodar `/migrate-project` para conformar ao layout v1.7.0. Migration documentada em `migrations/v1.6.1-to-v1.7.0.md`.

#### Added — Glossario Taxonomico Canonico (`_core/PRODUCT_TAXONOMY_GLOSSARY.md`)

Novo glossario canonico do plugin (6 blocos: **Intent**, **Commercial**, **Tenancy**, **Domain**, **Scope**, **Execution**) cobrindo termos macro do produto que o briefing deve carregar antes da modelagem detalhar. `briefing-ingest` foi instruido a aplicar o glossario: identifica termos taxonomicos implicitos na fala narrativa do operador (que tipicamente nao usa o vocabulario canonico) e aplica-os em negrito na prosa do briefing.

**Dimensao Transversal (bloco Scope):** Module/Service/Engine/Subsystem declaram pontas (UI, admin, **users**, notificacao, webhook, API externa) quando relevante para o macro. Platform declara quem se apoia nela (que systems/services consomem). System/Ecosystem nao forcam transversalidade (implicita ou irrelevante).

`briefing-foresight` ganhou capacidade de detectar **lacunas transversais** — categorias `transversal_gap` e `platform_consumers_gap` em sugestoes.

Glossario e o **eixo principal**, nao o eixo limitante — projetos podem estender com termos macro proprios; granularidade fina (componentes, endpoints, schemas) e proibida (pertence as 31 lentes da modelagem).

#### Added — Sistematizacao Preview com human-gate bloqueante (Passo 4.5 do `briefing-ingest`)

Antes de gravar qualquer ingestao, o `briefing-ingest` devolve ao operador uma **sistematizacao em prosa estruturada por bloco taxonomico aplicavel** (Intent/Commercial/Tenancy/Domain/Scope/Execution — apenas blocos efetivamente identificados na fala aparecem), com nomes ubiquos sugeridos para bounded contexts/modules/services/engines e visao transversal mapeada. Operador aprova/ajusta/rejeita. **Sem aprovacao explicita, o agente NAO grava.**

Mudanca elimina ingestao silenciosa e da controle humano sobre vocabulario ubiquo emergente do projeto.

#### Added — Timestamp Protocol (`_core/TIMESTAMP_PROTOCOL.md` + `hooks/get_timestamp.py`)

Helper Python local que imprime timestamp ISO-8601 UTC com precisao de segundos derivado do relogio local da maquina. Agentes write-enabled rodam o helper **uma vez por invocacao de skill** e reutilizam o valor para todos os arquivos da rodada (anti-padrao chamar por arquivo).

Resolve o problema observado de timestamps com hora fake `00:00:00` em documentos materializados — auditoria intra-dia agora preserva ordem real de modificacoes. Custo: <50ms por chamada, sem rede, sem API externa, sem dependencias.

#### Removed — `briefing-consolidated.md` descontinuado

O arquivo derivado `briefing/briefing-consolidated.md` foi descontinuado. Branches consultam o **trunk diretamente** via `/brain-query cohesive cs-briefing-{slug}` quando fragmentado por P19, ou leitura direta quando monolito.

**Motivacao:** o arquivo derivado tinha lifecycle complexo (regeneracao por mudanca-de-secao, marcacao `superseded_by_iteration`), ficava orfao no grafo na maioria dos projetos (confirmado em auditoria do Soul Inbox — zero consumidores externos), e duplicava informacao ja entregue pelo conjunto coeso P19. Custo de manutencao desproporcional ao uso real.

**Migracao:** `migrations/v1.6.1-to-v1.7.0.md` Step 2 deleta o arquivo (com backup em `.archive/`). Cohesive set ID `cs-briefing-consolidated-{slug}` removido do schema. Linha removida da tabela canonica em `_core/COHESIVE_FRAGMENTATION_PROTOCOL.md`. Agentes que liam o consolidated foram atualizados para ler o trunk diretamente.

#### Changed — Branches numeradas com prefixo cronologico (`_core/BRANCH_FOLDER_NAMING.md`)

Pastas de branch em todas as fases (`briefing/`, `modeling/`, `gates/`, `sdd/`, `specs/`, `reviews/`) agora usam prefixo numerico cronologico `{NNN}-{slug}` no filesystem (ex.: `001-add-pix/`, `002-refund-flow/`). O **`branch_slug` canonico** (sem prefixo) continua sendo a identidade em manifestos, anchors, grafo e identidades.

**Motivacao:** projetos com muitas branches sobrepostas tinham friccao para entender ordem cronologica de criacao — agora o filesystem expoe a ordem visualmente, sem consultar `branch-manifest.md#created_at`.

`metadata-schema.md` ganhou campo `tracks.branches[<slug>].index: integer` auto-atribuido pela skill `/track` (`max_index + 1`). Path resolution canonica: via metadata ou via glob `branches/*-{slug}/`. Migration Step 3 ordena branches existentes por `created_at` e atribui indices `001`, `002`, ... materializando rename de pasta em todas as fases que cada branch tocou.

#### Fixed — Auditoria end-to-end pos-v1.7.0 (G1-G6)

Auditoria sistematica sobre os 6 itens da v1.7.0 detectou 6 gaps de propagacao normativa fora dos arquivos editados na rodada inicial. Fechamentos aplicados na mesma release v1.7.0:

- **G1 — Timestamp protocol propagado via _core normativo:** `_core/TIMESTAMP_PROTOCOL.md` ganhou secao "Aplicacao default (v1.7.0+)" declarando que **todos os agentes write-enabled aplicam o protocolo por default** (lista canonica de 50+ agentes), independentemente de citarem explicitamente. `_core/ACTIVE_TRACK_RESOLUTION.md` ganhou referencia cruzada ao protocolo como precondicao implicita de toda operacao write-enabled. Reduz custo de propagar protocolo de 15+ edits para 2, com mesma garantia normativa.

- **G2 — `plugin-coherence-check` categoria M + N:** novas categorias `M) Artefatos descontinuados em projetos materializados` (deteta `briefing-consolidated.md` presente em projetos v1.7.0+) e `N) Timestamp drift em artefatos write-enabled` (deteta hora fake `00:00:00Z` ou drift > 24h em iteracoes pos-v1.7.0). Findings `deprecated_artifact_present`, `deprecated_consolidated_present`, `timestamp_protocol_drift`.

- **G3 — Nota canonica em 12 schemas:** clausula uniforme "todos os paths `branches/{slug}/` devem ser interpretados como `branches/{NNN}-{slug}/`" adicionada em `branch-manifest-schema`, `branch-gate-mode-schema`, `sync-report-schema`, `qa-report-schema`, `spec-review-schema`, `decision-axes-gate-schema`, `impl-plan-schema`, `graph-snapshot-schema`, `architecture-gate-schema`, `stack-gate-schema`, `wave-review-schema`, `operational-log-schema`. `operational-log-schema` adicionalmente cita timestamp protocol. Estrategia evita editar 52 ocorrencias individuais — protocolo central absorve a regra.

- **G4 — Templates `templates/brain/` numerados:** 7 templates (`adr.md`, `branch-briefing.md`, `branch-gate-mode.md`, `lens-output.md`, `local-adr.md`, `spec.md`, `task.md`) atualizados para `branches/{NNN}-{branch-slug}/` em comentarios de localizacao canonica e em frontmatter. `templates/brain/metadata.yaml` ganhou campo `index: 1` no exemplo de `tracks.branches[]`. Garante que `project-init` e outros agentes que materializam artefatos via template ja produzam paths canonicos v1.7.0.

- **G5/G6 — `agents/transversal/migrate-project` orientado para v1.7.0:** Contexto de Operacao do agente ganhou referencias canonicas a `_core/BRANCH_FOLDER_NAMING.md` e `_core/TIMESTAMP_PROTOCOL.md`. Nova secao "Migracoes com Mutacao Estrutural (v1.7.0+)" documenta tres categorias de Steps: (a) **deletion** (com human-gate enfatico + `/brain-map rebuild` post-action), (b) **rename multi-fase atomico** (auto-atribuicao de `index`, transacionalidade com rollback parcial, idempotencia, glob `branches/*-{slug}/`), (c) **inserir campo em registros existentes** (idempotencia por entry, validacao pos-write contra schema). Fecha gap operacional para Steps 2-3 da migracao v1.6.1-to-v1.7.0.

#### Migration

`migrations/v1.6.1-to-v1.7.0.md` documenta a transicao com 5 steps:
1. Backup pre-migracao em `.archive/v1.6.1-pre-v1.7.0/`.
2. Remover `briefing/briefing-consolidated.md` (+ sub-pasta se fragmentada).
3. Renumerar pastas de branches existentes em todas as fases (ordem por `created_at`).
4. `/brain-map rebuild --auto-fix` atualiza paths em `_graph/edges.yaml` e `_graph/index.yaml`.
5. Bump `metadata.yaml#plugin_version` para `"1.7.0"` + entrada em `plugin_version_history`.

Rollback testado e suportado via `.archive/`. Complexidade declarada: `medium`. Auto-applicable: `true` (com human-gate em cada step).

## [1.6.1] - 2026-05-01

### Patch — Fechamento pos-auditoria geral: CR-1 (cadeia de migracoes), H-1 (gates respeitam wave-review), M-1+M-2 (drift de README)

Patch consolidando o **fechamento operacional** identificado na auditoria geral pos-v1.6.0. Quatro gaps fechados — todos de coerencia entre contrato declarado e enforcement real, sem expansao arquitetural. Compatibilidade aditiva — projetos em v1.6.0 nao precisam migrar para operar; capacidades pre-v1.6.1 continuam validas como caminho legado.

#### Added — CR-1: Cadeia de migracoes restaurada (v1.5.0 -> v1.6.1)

A politica `chain_continuity_bump` declarada em `migrations/README.md` (v1.5.0+) e em `CHANGELOG.md` v1.5.0 I3 ("toda transicao MAJOR.MINOR.PATCH deve ter migration file") foi violada pelas tres releases subsequentes (v1.5.1, v1.5.2, v1.6.0) — cada uma declarou "sem migracao necessaria" mas nao gerou bump-only correspondente. Resultado: filtro estritamente monotonico de `/migrate-project` (`from_version >= current && from_version < target`) nao encontrava cadeia continua de v1.5.0 ate v1.6.0, deixando projetos materializados em v1.5.x orfaos.

Geradas retroativamente as migrations bump-only:
- `migrations/v1.5.0-to-v1.5.1.md` (`triggers: [chain_continuity_bump]`).
- `migrations/v1.5.1-to-v1.5.2.md` (`triggers: [chain_continuity_bump]`).
- `migrations/v1.5.2-to-v1.6.0.md` (`triggers: [chain_continuity_bump]`).
- `migrations/v1.6.0-to-v1.6.1.md` (`triggers: [chain_continuity_bump]`) — esta release.

`migrations/README.md#total_migrations` atualizado de `8` para `12`. Tabela de migracoes registradas estendida com 4 novas linhas. Cadeia agora e continua de v1.0.0 ate v1.6.1.

Auto-detectavel via `plugin-coherence-check --full` (Categoria K — `chain_continuity_break`). Operador rodando esta capacidade detectaria os gaps; antes de v1.6.1 o operador precisava rodar manualmente.

#### Added — H-1: Architecture Gate e Stack Gate respeitam wave-review da onda anterior

`agents/modeling/gate-architecture/architecture-gate.md` e `agents/modeling/gate-stack/stack-gate.md` ganharam Step 0 bloqueante que valida antes de iniciar o gate: (a) existencia de `reviews/wave-{N}/_review.md` da onda anterior (Onda 1 para Architecture Gate, Onda 7 para Stack Gate); (b) findings critical com `status: resolved` ou override ativo (TTL nao expirado); (c) frescor (`_review.md#ran_at >= lens_last_modified_at`) — warning, nao bloqueio.

Antes de v1.6.1, a verificacao era apenas narrativa em `/dag` e `/model`: rodar `/gate-arch` ou `/gate-stack` direto sem ter rodado `/wave-review` da onda anterior era possivel. Resultado: gate poderia congelar forma/materia sobre lentes com `coverage_gap` ou `internal_incoherence` critico ainda pendentes — propagando dissonancia para 14 ADRs e Fase 2.

Reaproveita logica de TTL chain enforcement (14 dias canonicos, max 3 renovacoes) ja implementada em impl-executor/impl-reviewer Step 0 (H1+H2 v1.6.0). Override expirado durante o ciclo do gate registra `precondition_override_expired_during_gate`. Consistente com Rota 7 do CLAUDE.md (Wave Reviewer revisa modelagem antes de gate seguinte).

#### Fixed — M-1: Contagem de schemas no README (56 -> 57)

`README.md` declarava `Schemas | 56` na tabela de Componentes. Disco contem 57 arquivos `.md` em `schemas/` — faltava contagem do `gates/branch-gate-mode-schema.md` adicionado em v1.5.0 C4. Corrigido para `57`.

#### Changed — M-2: README enxugado (removidos blocos versionados estilo CHANGELOG)

`README.md` secao "Principios Arquiteturais" continha 21 entradas verbatim do CHANGELOG cobrindo v0.5.0 ate v1.3.2 — drift acumulado da regra de v1.4.2 que ja havia removido esse padrao do `GUIDE.md`. README e vitrine canonica do estado atual, nao diario de versoes; texto-CHANGELOG nele envelhece e degrada confianca.

Substituido bloco poluido por sintese enxuta cobrindo apenas o estado canonico atual: 4 Principios Inviolaveis do grafo (P16-P19), grafo materializado, protocolos canonicos centralizados, EdgeType, Override TTL, gates respeitam wave-review (v1.6.1+), Single Source of Truth `_core/` ↔ CLAUDE.md, cadeia de migracoes continua. Historia detalhada permanece intacta em `CHANGELOG.md`.

### Migration

`migrations/v1.6.0-to-v1.6.1.md` documenta a transicao como `chain_continuity_bump` — sem mutacao em projetos materializados. Bump-only.

---

## [1.6.0] - 2026-05-01

### Minor — Fechamento sistemico pos-auditoria: C4, H1+H2, H3+H4, M1+M3

Release minor consolidando o **fechamento sistemico** identificado na auditoria. Cinco gaps de comportamento canonico foram fechados — todos aditivos, sem migracao necessaria (nao ha projeto materializado afetado em v1.5.x). Mudancas afetam reviewers e gates antes da implementacao; comportamento pre-v1.6.0 continua valido como caminho legado.

#### Added — C4: Alias canonico `partial_substrate_read` no spec-reviewer

`agents/quality/spec-reviewer.md` Secao 5.7.1 ganhou alias canonico `partial_substrate_read` mapeando o finding `partial_cohesive_set_anchor` ao nome do principio P19 (Gramatica de Fragmentacao Coesa). Reforca que este e o gate canonico bloqueante de `/plan`, `/task` e `/implement` quando spec ancora fragmento sem o conjunto coeso completo.

#### Added — H1+H2: TTL chain enforcement no impl-executor e impl-reviewer

`agents/implementing/impl-executor.md` ganhou Passo 0 ("Verificar frescor de spec-review e TTL de overrides") que valida antes de iniciar codigo: (a) existencia do spec-review; (b) frescor (spec.last_modified_at <= spec_review.ran_at); (c) findings critical resolvidos ou com override ativo; (d) TTL de overrides nao expirado (14 dias canonicos). `agents/implementing/impl-reviewer.md` ganhou Passo 0 espelho que audita TTL no momento da revisao da entrega — overrides expirados durante o ciclo de implementacao sao registrados como divergencia. Fecha gap entre spec-reviewer (que emite TTL) e a chain de implementacao (que opera sob TTL).

#### Added — H3: Cohesive read obrigatorio no Stack Gate

`agents/modeling/gate-stack/stack-gate.md` Passo 2 (Carregar contexto) agora exige `/brain-query cohesive {lens-base}` quando lente referenciada esta fragmentada por P19. Stack Gate toca multiplas lentes simultaneamente — leitura parcial de lente fragmentada pode esconder requisitos por aplicacao que invalidam a opcao escolhida. Bloqueia drift detectado tarde via wave-reviewer.

#### Added — H4: Enforcement P18 ao vivo no phase-2-orchestrator

`agents/modeling/phase-2/phase-2-orchestrator.md` Passo 2 ganhou enforcement bloqueante de `applications_in_scope` em modo branch. Antes do v1.6.0, `applications_in_scope` era documentado mas nao bloqueava — drift era detectado tarde pelo wave-reviewer apos toda Fase 2 ja gravada. Agora a porta fecha na entrada: tentativa de `Write` em aplicacao fora do escopo bloqueia com finding `application_scope_drift` severidade `critical`. Override exige human-gate explicito + registro em `branch-manifest.md#canonical_divergences.application_scope_overrides[]`.

#### Added — M1+M3: Single Source of Truth `_core/` ↔ CLAUDE.md como regra estrutural

`_core/ARCHITECTURAL_PLAYBOOK/secoes/secao-11-auto-melhoria.md` ganhou §11.3 declarando `CLAUDE.md` como espelho operacional e `_core/` como fonte canonica autoritativa. Regra de propagacao bidirecional: `_core/` → `CLAUDE.md` (dominante) + `CLAUDE.md` → `_core/` (subordinada — exige promocao antes do release). `skills/plugin-coherence-check/SKILL.md` ganhou categoria `L) Single Source of Truth _core/ ↔ CLAUDE.md` em modo `--full` que detecta drift substantivo (numero divergente de principios/fases, mapeamento de cores divergente, lista de MCPs divergente, paths de pastas divergentes) gerando finding `core_claude_md_drift` severidade `medium`. Fecha gap detectado em auditorias anteriores onde `CLAUDE.md` ficava a frente ou atras de `_core/`.

## [1.5.2] - 2026-05-01

### Patch — Fechamento operacional pos-auditoria: C2 (reduzido), H5, C5

Patch consolidando o **fechamento operacional** identificado na auditoria geral pos-v1.5.0. Foco em formalizar comportamentos antes implicitos: excecao pre-fundacional na cadeia de migracoes, instrucoes concretas para Step 3 da migracao v1.4.2->v1.5.0, e definicao canonica de naming/rotacao/ownership de logs operacionais. Sem mudanca de schema; sem migracao necessaria.

#### Added — C2 (reduzido): Excecao pre-fundacional formalizada

`agents/transversal/migrate-project.md` ganhou secao "Excecao Pre-Fundacional (v1.5.2+)" reconhecendo que bumps anteriores a existencia da primeira migracao publicada formam **janela pre-fundacional** legitima — sem migracao retroativa porque nao havia projeto materializado. Migrate-project pula a janela e registra `kind: pre_foundation_skip` em `plugin_version_history[]`. `plugin-coherence-check` (categoria K) atualizada para nao gerar `chain_continuity_break` na janela pre-fundacional, e para detectar skip indevido cobrindo versoes que possuem migracao publicada.

#### Changed — H5: Step 3 da migracao v1.4.2->v1.5.0 agora e concreto

`migrations/v1.4.2-to-v1.5.0.md` Step 3 (heartbeat boolean -> timestamp) reescrito com **dois caminhos claros**: (A) automatico via hook `brain_reverse_link_hook.py` na primeira escrita pos-upgrade; (B) manual via Edit cirurgico aplicado pelo proprio `migrate-project` quando o hook nao foi invocado. Detection recipe declarada explicitamente. Antes a instrucao era apenas "verificar que o arquivo nao contem mais o boolean" — agora declara o que fazer se a migracao automatica nao tiver ocorrido.

#### Added — C5: Naming, rotacao e ownership de logs operacionais

`schemas/project/operational-log-schema.md` ganhou secao canonica "Naming, Rotacao e Ownership (v1.5.2+)":
- **Naming:** dois padroes — log diario consolidado `operational-{YYYY-MM-DD}.md` (default da maioria dos agentes) e log nominado por capacidade `{capacidade}-{run_id}.md` para `migrate-project`, `track-cleanup`, `plugin-coherence-check`, `self-improve`.
- **Rotacao:** sem rotacao automatica obrigatoria. Logs append-only versionados em git. Fragmentacao por turno do dia quando cruza ~20k tokens (P19, eixo `parts`). Arquivamento manual pos-90 dias.
- **Ownership:** capacidades write-enabled escrevem; capacidades read-only nao escrevem; revisores podem ler para auditar drift mas nao escrevem; resolucao de path por `active_track` com pista paralela esparsa para branches.

## [1.5.1] - 2026-04-30

### Patch — Fechamento canonico pos-auditoria: C3, H6, H7, H8, H9

Patch consolidando o **fechamento canonico** identificado na auditoria geral do plugin pos-v1.5.0. Sao mudancas mecanicas de coerencia entre `_core/` e CLAUDE.md, declaracao de schemas em agentes, padronizacao de versionamento de schemas, atualizacao de referencia cruzada para refletir P19 e propagacao da convencao de cores como verdade arquitetural canonica. Sem migracao necessaria — nao ha projeto materializado afetado.

#### Changed — C3: Substituicao de hash por ID simbolico em referencias canonicas

(Aplicado em commit anterior ao bump de versao — registrado aqui para fechamento documental.)

#### Added — H7: Frontmatter de indice coeso nos 3 indices canonicos fragmentados

`_core/ARCHITECTURAL_PLAYBOOK.md`, `_core/MODELING_FRAMEWORK.md` e `_core/STRATEGIC_ARCHITECTURAL_CHOICES.md` receberam frontmatter contratual `substrate_status: cohesive_index`, `cohesive_set_id`, `split_axis`, `parts:` (lista exaustiva), `total_parts`, `reading_contract: cohesive_index_of_set`. Garante que `/brain-query cohesive` e auditoria estrutural detectem o indice como tal e validem coesao do conjunto. (Indice de PLUGIN_BRIEFING ja portava o frontmatter.)

#### Added — H8: Schema canonico do `_mode.md` declarado nos agentes consumidores

Agentes `architecture-gate`, `stack-gate`, `decision-axes-gate` e `evolving-router` agora referenciam explicitamente `schemas/gates/branch-gate-mode-schema.md` como contrato do `_mode.md` em modo branch. Antes a referencia era implicita; agora cada agente declara o schema canonico no proprio prompt.

#### Changed — H9: Padronizacao `version` -> `schema_version` em 13 schemas

Schemas que carregavam `version: "{semver}"` no header foram convertidos para `schema_version: "1.0"` — pattern canonico do plugin. Afetados: `lens-output-schema`, `claude-md-schema`, `briefing-schema`, `bug-log-schema`, `operational-log-schema`, `stack-gate-schema`, `delivery-cut-schema`, `slice-spec-schema`, `substrate-schema`, `task-schema`, `impl-plan-schema`, `stochastic-spec-schema`, `brain-map-schema`. Elimina duplicacao de pattern (`version` vs `schema_version`) que confundia self-improve e plugin-coherence-check.

#### Added — H6: §13 do Playbook reflete fragmentacao P19 dos 4 conjuntos coesos

`_core/ARCHITECTURAL_PLAYBOOK/secoes/secao-13-referencia-cruzada.md` foi atualizada para declarar explicitamente que `PLUGIN_BRIEFING.md`, `MODELING_FRAMEWORK.md`, `STRATEGIC_ARCHITECTURAL_CHOICES.md` e `ARCHITECTURAL_PLAYBOOK.md` sao indices coesos com `cs-*` ID canonico e contagem de partes. Antes a referencia tratava-os como arquivos monoliticos.

#### Added — C1: Convencao de cores nos agentes propagada como verdade canonica

Tabela de convencao de cores (`color:`) por fase + papel — antes presente apenas em `CLAUDE.md` do plugin — promovida a verdade canonica em `_core/ARCHITECTURAL_PLAYBOOK/secoes/secao-05-agentes-transversais.md` (nova subsecao `5.8`). Mini-narrativa correspondente adicionada a `_core/PLUGIN_BRIEFING/parts/05-operacao-e-meta.md`. CLAUDE.md mantem espelho operacional para consumo do agente de implementacao do plugin. `plugin-coherence-check` agora pode auditar drift de cor como categoria operacional severidade `medium`.

## [1.5.0] - 2026-04-30

### Minor — Auditoria e2e completa: gaps Critical (C1-C5), Important (I1-I6) e Minor cleanups

Release minor consolidando o resultado de uma auditoria end-to-end abrangente do plugin. A auditoria identificou 12 gaps materiais agrupados por severidade — Critical (5 itens, bloqueavam fluxos canonicos), Important (6 itens, fragilizavam contratos), Minor (4 cleanups operacionais). Todos foram fechados nesta versao, com migracao versionada cobrindo os efeitos detectaveis em projetos materializados.

Compatibilidade: aditiva. Migracao `migrations/v1.4.2-to-v1.5.0.md` aplica re-bind opcional de schemas e detecta artefatos legados que se beneficiam dos novos guard-rails. Projetos em v1.4.2 podem operar normalmente sem migrar — os novos comportamentos sao opt-in (skills novas) ou aplicaveis apenas a artefatos novos (validacoes). Migrar via `/migrate-project` quando convier.

#### Added — C1: Migracoes faltantes v1.3.1→v1.3.2 e v1.4.0→v1.4.1

Cadeia de migracoes em `migrations/` tinha lacunas: bumps `v1.3.1 → v1.3.2` e `v1.4.0 → v1.4.1` nao tinham arquivo correspondente, quebrando contrato de continuidade. Criados ambos como `chain_continuity_bump` (sem mutacoes, registram apenas a transicao para auditoria).

#### Added — C2: Guardrail anti Co-Authored-By em git-ops

`agents/transversal/git-ops.md` recebeu validacao explicita pre-commit que bloqueia qualquer mensagem contendo `Co-Authored-By:` apontando IA. Reforca P10 (autoria humana exclusiva) na camada onde commits sao realmente criados, nao apenas no CLAUDE.md.

#### Added — C3a: Bloqueio `/model` exige Architecture Gate fechado

`skills/model/SKILL.md` agora valida no passo 0 que ondas >= 2 so podem ser modeladas se Architecture Gate (gates/architecture/) tem ADRs gravados. Sem isso, modelagem podia avancar sem decisoes arquiteturais congeladas, gerando lentes sobre vazio.

#### Added — C3b: `sdd-planner` valida `spec_ref` em toda task

`agents/sdd/sdd-planner.md` recebeu Principio 7 — toda task gerada deve ter `spec_ref` valido apontando para slice-spec existente, e `delivery_ref` valido apontando para delivery-cut existente. Validacao via grafo (`reverse_index`) antes do write. Em quebra: bloqueia com finding `task_without_spec_id` severidade `critical`.

#### Added — C3c: `sdd-stochastic` integrado ao fluxo `/spec`

`skills/spec/SKILL.md` passo 8 detecta automaticamente fronteira estocastica (LLM, agent, embedding, RAG, classifier; ancora em Lente 21; ADR de LLM no Stack Gate). Quando detectada, dispara automaticamente `sdd-stochastic` para gerar `stochastic-spec`. Flag `--stochastic` forca disparo. `skills/plan/SKILL.md` passo 5.1 bloqueia se `slice-spec.stochastic_boundary.has_stochastic_component` nao foi explicitamente declarado.

#### Added — C4: `branch-gate-mode-schema.md`

Schema canonico para arquivos `_mode.md` em branches que tocam gates (`gates/branches/{slug}/architecture/_mode.md`, `gates/branches/{slug}/stack/_mode.md`, `modeling/branches/{slug}/wave-{N}/_dag-mode.md`). Frontmatter contratual + 8 secoes obrigatorias + 8 regras de validacao. Materializado pelo brain-map como edges `mode_declaration_for` e `merge_resolution_target`.

#### Added — C5: Protocolo de leitura coesa P19 reforcado em produtores write-enabled

Quatro produtores write-enabled receberam principios explicitos exigindo leitura coesa antes de escrever:
- `agents/sdd/sdd-substrate.md` Principio 6 — leitura coesa P19 antes de consolidar.
- `agents/sdd/sdd-planner.md` Principio 7 — leitura coesa de spec ancora.
- `agents/implementing/impl-executor.md` Principio 7 — leitura coesa nas ancoras.
- `agents/implementing/impl-reviewer.md` Principio 7 — verificar leitura coesa do executor com finding `partial_substrate_read` severidade critical, bloqueante.

#### Added — I1: `/readiness` estendido para todas as transicoes

`skills/readiness/SKILL.md` reescrita para cobrir todas as transicoes do pipeline (briefing, wave-N, gate-arch, gate-stack, phase2, sdd, next), nao apenas briefing. Score thresholds: >= 0.85 alta, 0.7-0.84 adequada, 0.5-0.69 parcial, < 0.5 nao pronto. Read-only — nao modifica metadata.

#### Added — I2: `evolving-router` e dono canonico da consolidacao de gates no merge

`agents/evolving/evolving-router.md` Secao 8.1 declara o agente como dono exclusivo de `merge_resolution[]` em `_mode.md`. Trata extend mode (consolida ADRs), reopen mode (marca superseded), DAG mode. Fecha P13 declarando responsabilidade unica pela consolidacao.

#### Added — I3: `plugin-coherence-check` estendido com secoes E/F/G + K

`skills/plugin-coherence-check/SKILL.md` recebeu novas secoes de auditoria:
- E: cobertura schemas → consumidores.
- F: declaracoes vs implementacao real.
- G: orfaos — schemas sem produtor, agentes sem skill, etc.
- K (v1.5.0+): continuidade da cadeia de migracoes — findings `chain_continuity_break`, `migration_without_trigger`, `migration_count_mismatch`.

Removida excecao de "Versoes pulaveis" — toda transicao MAJOR.MINOR.PATCH deve ter migration file.

#### Added — I4: Heartbeat re-warn periodico

`_core/SESSION_HEARTBEAT_PROTOCOL.md` Secao 4.1 reescrita: warn-once virou re-warn periodico. Novos parametros: `_heartbeat_warned_at` (ISO-8601, substitui boolean), `_heartbeat_rewarn_interval_minutes` (default 30, configuravel via `metadata.yaml#concurrency_policy.rewarn_interval_minutes`). `hooks/brain_reverse_link_hook.py` migra automaticamente `_heartbeat_warned: true` legado para timestamp form e implementa cooling-off com banner enfatico `[!] CRITICO RE-EMITIDO` na re-emissao.

#### Added — I5: `brain-map auto-fix` com diff antes/depois

Novo modo `auto-fix` em `skills/brain-map/SKILL.md` e `agents/transversal/brain-map.md`. Detecta automaticamente quatro categorias de quebras mecanicas: `broken_anchor_with_renamed_target` (heuristica git rename + Levenshtein + prefix-match), `missing_back_link`, `frontmatter_inconsistency`, `bidirectional_pair_drift`. Apresenta diff antes/depois com human-gate por correcao (5 por pagina, comandos `y/n/e/v/s` + lote `aa/nn/q`). Aplica apenas no frontmatter, nunca no body. Pre-flight obrigatorio (snapshot fresh) + log auditavel em `_graph/history/auto-fix-{run_id}.yaml`.

#### Changed — I6: Severidade default `branch_intent_drift` = critical

`schemas/quality/spec-review-schema.md` e `schemas/quality/wave-review-schema.md`: `branch_intent_drift` agora e `critical` por default em todos os subtipos. Excecoes explicitas (rebaixamento para `high`) restritas a expansao incremental aditiva que nao toca `out_of_scope[]` nem rompe `purpose`. Em duvida: assumir `critical`. Razao: `branch-manifest.md#intent` e contrato (P14); divergencia silenciosa compromete rastreabilidade canonica.

#### Added — M-cleanups

- **Convencao de cores nos agentes:** documentada em `CLAUDE.md` secao "Convencao de cores nos agentes" — mapeamento por fase + papel canonico, cores aceitas (red, green, yellow, blue, magenta, cyan, purple, orange).
- **Layout grafo + alinhamento de schema_version:** `schemas/_graph/graph-snapshot-schema.md` schema_version 1.2 alinha `edges.yaml` e `index.yaml` no mesmo valor (antes index ficava em 1.0 enquanto edges em 1.1). Brain-map aplica bump implicito 1.0 -> 1.1 -> 1.2 em snapshots pre-1.5.0 com transicao registrada em `schema_version_history[]`.
- **`/track-cleanup --purge-artifacts`:** flag opcional remove tambem artefatos esparsos da branch sob `branches/{slug}/` em todas as fases via `git rm -r`. Exige human-gate adicional textual (string literal `PURGE`). Pre-condicao: Brain versionado em git.

### Migration

`migrations/v1.4.2-to-v1.5.0.md` documenta as transicoes detectaveis (re-bind de schemas, alinhamento de schema_version do grafo via brain-map rebuild, deteccao de `_heartbeat_warned` legado). Aditiva — projetos em v1.4.2 nao precisam migrar para operar.

---

## [1.4.2] - 2026-04-30

### Patch — Fechamento de gaps de operabilidade pos-auditoria e2e (Override TTL, P17 size check, /spec inherited gate, GUIDE narrativo)

Release patch decorrente de auditoria e2e do plugin focada em gaps reais de operabilidade do pipeline (nao expansao). A auditoria identificou quatro gaps que afetam projetos materializados:

1. **Override TTL declarado nos schemas mas sem enforcement em wave-reviewer/spec-reviewer/sync** — overrides eternos viravam dividas tecnicas invisiveis (P11 bypass silencioso).
2. **Limite P17 (20k tokens) detectado apenas quando ja violado** — sem warning preventivo nas revisoes proximas do limite.
3. **Phase 2 gate em `/spec` bloqueava `inherited` indistintamente** — bloqueava branches que legitimamente herdavam Phase 2 completo do trunk.
4. **GUIDE.md poluido com 132 linhas de "Destaques v*"** estilo CHANGELOG copy-paste + duplicata de estrutura de pastas — quebrava o GUIDE como referencia narrativa diaria.

Compatibilidade: aditiva. Sem migracao obrigatoria — projetos em v1.4.1 nao precisam rodar `/migrate-project`. Capacidades passam a respeitar contratos canonicos ja existentes.

#### Added — Gap #1: Override TTL Enforcement em wave-reviewer/spec-reviewer/sync/status

`schemas/quality/wave-review-schema.md` Secao "TTL de Override" (v0.15.0+) declara override `expires_at = at + 14 dias`, renovacao via `extends_override: true` (max 3), agregacao em `metadata.yaml#pending_overrides[]`, alerta em `/status` e `/sync` <3 dias antes da expiracao. Schema declarado mas **sem consumidores**: reviewers nao re-emergiam findings, `/sync` nao agregava, `/status` nao alertava. Override eterno virou divida invisivel.

Bloco canonico **"Override TTL enforcement (v1.4.2+)"** adicionado em:
- **`agents/quality/wave-reviewer.md`** Secao 5.9 — carrega relatorios anteriores da onda, calcula `expired` via `now >= expires_at`, re-emerge finding com `status: re-emerged_post_override_expiry`, preserva severidade original, registra `evidence.previous_override`. Renovacao com limite 3.
- **`agents/quality/spec-reviewer.md`** Secao 5.8 — paridade com wave-reviewer, opera sobre `{brain}/reviews/spec-review/{spec_id}.md` ou path da branch.
- **`skills/sync/SKILL.md`** passo 7.1 — agrega overrides ativos de todos os reviews em `metadata.yaml#pending_overrides[]` (re-agregacao completa idempotente). Filtra `expired` ja re-emergido. Modo `--all-tracks` consolida overrides de todas as tracks. Calcula `expiring_soon[]` para overrides com `(expires_at - now) < 3 dias`.
- **`skills/status/SKILL.md`** passo 7.0.1 — le `metadata.yaml#pending_overrides[]`, classifica `active`/`expiring_soon`/`expired`, exibe alerta enfatico para cada override expirando em <3 dias com path do review e justificativa original. Resumo visual passa a apresentar bloco "Overrides pendentes (TTL 14 dias)".

Razao: fecha o ciclo schema → enforcement. Override sem TTL operacional viola P11 (active track gating); usuario aceitava bloqueador hoje "vou resolver depois" e esquecia.

#### Added — Gap #2: Size check P17 preventivo no wave-reviewer

`_core/ARCHITECTURAL_PLAYBOOK/secoes/secao-12-principios-invioloaveis.md` declara P17 (substrato divisivel ≤ 20k tokens). Detectado bloqueante apenas quando ja violado via `partial_substrate_read` (5.8.1). Sem warning preventivo proximo do limite — autor da lente so descobre quando ja precisa fragmentar de emergencia.

Bloco canonico **"Size check P17 (v1.4.2+)"** adicionado em:
- **`agents/quality/wave-reviewer.md`** Secao 5.10 — para cada lente da onda, calcula tamanho via `node_index[<path>].size_tokens` (fallback `size_bytes / 4`). Thresholds: `>= 18k tokens` (90%) emite `size_warning_p17` severidade `medium`; `>= 19.5k tokens` (97.5%) emite `high`. Recomenda eixo de fragmentacao P19 conforme grupo da lente (A/B/C). Nao bloqueante — informativo preventivo.

Razao: fecha o ciclo P17 declarado → detectado preventivamente. Autor da lente recebe warning antes do estouro, com sugestao concreta de eixo de fragmentacao.

#### Fixed — Gap #3: `/spec` Phase 2 gate bloqueava `inherited` legitimamente

`schemas/project/metadata-schema.md` linha 122 declara `phase_2_completed: inherited | true | false` para branches, com transicao canonica linha 325: "transita de `inherited` para `false` ao primeiro delta, e para `true` ao concluir." `inherited` e estado **legitimo** — branch herdou Phase 2 completo do trunk e nao precisa re-rodar.

`/spec` step 3 (v1.1.0+) bloqueava indistintamente `false`, `inherited` ou ausente. Branches que legitimamente herdavam Phase 2 do trunk eram bloqueadas em `/spec`, forcando override desnecessario.

**`skills/spec/SKILL.md`** passo 3 refinado em v1.4.2+:
- `phase_2_completed: true` → prosseguir.
- `phase_2_completed: inherited` → verificar `tracks.trunk.phase_2_completed`:
  - Trunk `true`: prosseguir (heranca legitima).
  - Trunk `false` ou ausente: bloquear (heranca invalida).
- `phase_2_completed: false` ou ausente em trunk → bloquear (comportamento original).

Razao: respeita semantica de `inherited` declarada no schema; elimina overrides desnecessarios em branches legitimamente herdadas.

#### Changed — Gap #4: GUIDE.md reescrito em formato narrativo

`GUIDE.md` original (v0.4.0 a v1.4.1) acumulou 132 linhas de "Destaques v*" no formato CHANGELOG copy-paste (9 secoes, v0.4.0 a v1.3.0) + duplicata de "Estrutura de Pastas do Plugin" ja presente em README e CLAUDE. O guia perdeu funcao narrativa — virou descarte de notas de release.

`GUIDE.md` reescrito do zero em formato narrativo focado em uso diario:
- Secoes "Visao Geral" e "Conceitos Fundamentais" condensadas com referencia cruzada a CLAUDE/PLUGIN_BRIEFING.
- "Guia Passo a Passo" reorganizado em 9 secoes (Inicializacao, Briefing, Modelagem, SDD, Implementacao, Git, Evolucao, Monitoramento, Manutencao) com:
  - **Frase natural de ativacao** por fase (ex.: "Quero comecar um projeto novo de [nome]" → `/init`).
  - **Caso de uso recorrente** por fase (ex.: SaaS com web+mobile na inicializacao; gestao clinica no briefing; sub-DS no Architecture Gate; Storybook na Implementacao).
- "Limites do PostToolUse Hook" e "Dicas" preservados na integra.
- Removido: 9 secoes "Destaques v*" + duplicata "Estrutura de Pastas" (~155 linhas).

Razao: GUIDE volta a ser referencia diaria utilizavel, nao registro historico (CHANGELOG ja faz isso). Frases naturais de ativacao + casos de uso reduzem barreira de adocao do plugin.

#### Notes

- **Versao:** 1.4.1 → 1.4.2 (`plugin.json`, `CLAUDE.md`, `_core/ARCHITECTURAL_PLAYBOOK.md`, `README.md`).
- **Schemas tocados:** nenhum. Toda mudanca consome contratos ja declarados em schemas v0.15.0+/v1.1.0+.
- **Migracao:** sem mutacao obrigatoria. `migrations/v1.4.1-to-v1.4.2.md` documenta capacidades novas e comportamento esperado em projetos materializados (informativo).

## [1.4.1] - 2026-04-30

### Patch — Fechamento de 3 contratos canonicos pendentes (heartbeat de status, deteccao de edicao externa, validacao de subset no sdd-planner)

Release patch decorrente de auditoria geral e2e do plugin pos-v1.4.0. A auditoria identificou tres contratos canonicos declarados em `_core/` que nao tinham consumidor codificado nas capacidades correspondentes — capacidades operavam sem o gate documentado, produzindo deteccoes silenciosas (concorrencia de sessao nao reportada em `/status`) ou retrabalho (validacao de subset de `applications_in_scope` ausente no `sdd-planner`, deixando o `impl-reviewer` como unica rede). Todos os fechamentos sao cirurgicos, aditivos, retrocompativeis. Projetos materializados nao precisam de mutacao — capacidades passam a respeitar contratos canonicos ja existentes.

Compatibilidade: aditiva. Sem migracao necessaria. Projetos em v1.4.0 nao precisam rodar `/migrate-project`.

#### Added — Gap #1: estado de heartbeat na skill `/status`

- **`skills/status/SKILL.md`**: passo 7.1 NOVO lendo `{brain}/_graph/.session-heartbeat.yaml` via regex (mesmo padrao do hook em `hooks/brain_reverse_link_hook.py` linhas 107-118), calculando idade do `last_heartbeat_at` e classificando em (a) sessao concorrente ativa quando `idade < 5min` e `session_id` distinto da sessao atual (warning critico canonico de SESSION_HEARTBEAT_PROTOCOL.md §6), (b) sessao anterior expirada quando `5min <= idade < 30min` (informativo), (c) timeout quando `idade >= 30min` (informativo). Resumo visual passa a apresentar bloco "Heartbeat de sessao" no final do relatorio. Razao: SESSION_HEARTBEAT_PROTOCOL.md §8 declara explicitamente "v1.4.0+: incluir heartbeat na consulta inicial de `/status` para mostrar estado de sessoes ao usuario." — contrato fechado por v1.4.1.

#### Added — Gap #2: deteccao de edicao externa nos consumidores canonicos de `last_external_edit_detected_at`

`_core/BRAIN_ROOT_RESOLUTION.md` §4.4 declara que `/sync`, `/wave-review`, `/spec-review`, `/plan`, `/implement`, `/status` e `/qa` DEVEM consumir `metadata.yaml#last_external_edit_detected_at` (campo escrito pelo `brain-map` ao detectar `external_edits_detected[]`) e emitir warning canonico quando `(now - timestamp) < 24h`. Apenas o `brain-map` escrevia o campo — nenhum consumidor verificava. Findings de revisao podiam ser silenciosamente stale apos edicao externa do Brain (ex: edits via terminal externo, IDE secundaria, merge upstream sem `/brain-map rebuild`).

Bloco canonico **"Deteccao de Edicao Externa (v1.4.1+)"** adicionado em:
- **`skills/status/SKILL.md`** — passo 1.1.
- **`skills/sync/SKILL.md`** — secao 1.1, antes de resolver active_track.
- **`agents/quality/wave-reviewer.md`** — antes de Active Track Resolution.
- **`agents/quality/spec-reviewer.md`** — antes de Active Track Resolution.
- **`agents/quality/qa-orchestrator.md`** — antes de Active Track Resolution.
- **`agents/quality/qa-executor.md`** — antes de Active Track Resolution.
- **`agents/sdd/sdd-planner.md`** — antes de Active Track Resolution.
- **`agents/implementing/impl-orchestrator.md`** — antes de Active Track Resolution.
- **`agents/implementing/impl-executor.md`** — antes de Active Track Resolution.

Comportamento canonico do bloco: ler campo, comparar com `now - 24h`, se < 24h emitir warning canonico de BRAIN_ROOT_RESOLUTION.md §4.4 e perguntar `Prosseguir? (s/N)`. Se prosseguir: marcar `evidence.graph_snapshot.external_edit_warned: true` em todo finding/relatorio gerado e setar `report_header.stale_run_id: true`. Se >= 24h: tratar como informativo (sem warning bloqueante). Cachear `external_edit_warned: true` por sessao para nao repetir o warning na mesma execucao. Razao: fecha contrato declarado mas nao consumido, evita findings stale silenciosamente.

#### Added — Gap #3: validacao de subset de `applications_in_scope` no `sdd-planner`

- **`agents/sdd/sdd-planner.md`**: principio 6 NOVO **"Particao P18 (v1.4.1+) — escopo de aplicacao"** com bloco **"Validacao formal de subset (v1.4.1+, executada antes do write)"** modelado fielmente no equivalente do `sdd-slice` (v1.3.2+, linhas 39-42). Plano e cada task validam:
  - cada id em `applications_in_scope.{backend|frontend|services}` existe em `metadata.yaml#applications.{subcampo}` (em quebra: `application_not_declared`, severidade `critical`).
  - `applications_in_scope` do plano e subset estrito do `applications_in_scope` da spec ancora (em quebra: `applications_in_scope_subset_violation`, severidade `critical`).
  - `applications_in_scope` de cada task e subset estrito do `applications_in_scope` do plano.
  - Em `active_track.type=branch`: subset estrito de `branch-manifest.md#intent.applications_in_scope.{subcampo}`.

Razao: `sdd-slice` validava o intent da fatia (v1.3.2+), mas plano e tasks geradas pelo `sdd-planner` podiam expandir escopo silenciosamente — validacao chegava apenas no `impl-reviewer` (`application_scope_drift`, severidade `high`), produzindo retrabalho. Validacao no write evita escrever plano fora de escopo desde o inicio. Rede de seguranca do `impl-reviewer` permanece para edicoes manuais posteriores.

#### Changed — Versao

- **`plugin.json`**, **`CLAUDE.md`**, **`README.md`**, **`_core/ARCHITECTURAL_PLAYBOOK.md`**: bump de versao para 1.4.1.

#### Migration

Sem migracao necessaria. Projetos em v1.4.0 saltam direto para v1.4.1 (release puramente plugin-interna; apenas blocos de prompt em agentes/skills e CHANGELOG).

## [1.4.0] - 2026-04-30

### Minor — Contrato narrativo do briefing + P19 estendido a briefings + topologia emergente

Release minor que **redefine a forma do briefing** como prosa narrativa de topologia emergente e estende o protocolo de fragmentacao coesa P19 a briefings de projeto. Antes desta versao, o briefing era expresso por um esqueleto fixo de secoes (visao, escopo, atores, dominio, requisitos, restricoes, oportunidades, posicionamento) com risco real de codigo embutido pelo usuario sobreviver ate a modelagem como contrato implicito. A v1.4.0 transforma o briefing em **documento narrativo emergente, agnostico de stack, sem blocos de codigo**, e habilita a fragmentacao coesa do briefing quando o arquivo cresce alem do limite operacional de leitura.

Compatibilidade: **briefings legados em formato fixo permanecem operacionais**. Migracao opcional para o novo formato e suportada via `/migrate-project` (cadeia v1.3.3 -> v1.4.0). Capacidades da fase Briefing detectam o formato (cabecalho fixo herdado vs topologia emergente) e operam sobre ambos sem regressao. Projetos que nao querem migrar continuam usando briefing tradicional sem aviso de versao defasada (a migracao e marcada como `auto_applicable: false` — exige decisao explicita do operador).

#### Changed — Bloco A: contrato narrativo do briefing (CRITICO)

- **`schemas/briefing/briefing-schema.md`**: contrato de forma totalmente reescrito. Substitui a "estrutura fixa de 10 secoes" por **"Corpo do Briefing — Contrato de Forma"** (prosa narrativa em portugues, agnostica de stack) + secao **"Decomposicao Semantica em Secoes Dinamicas"** (algoritmo de roteamento de fragmentos para titulos `##` e subtitulos `###` que emergem do conteudo). Adicionadas regras de validacao 11 (topologia emergente — proibido esqueleto pre-imposto), 12 (corpo sem codigo embutido — proibido bloco de codigo de qualquer linguagem; codigo do usuario deve ser transformado em prosa descritiva), 13 (titulos sem numeracao posicional — `## 1. Visao` proibido). Adicionados ao frontmatter `substrate_status` (monolithic | cohesive_index | cohesive_fragment) e `cohesive_set_id`.
- **`templates/brain/briefing.md`**: reduzido a frontmatter mais comentario HTML descrevendo o contrato narrativo. Unica secao fixa `## Historico de Iteracoes` (append-only em prosa). Esqueleto de 10 secoes removido. Briefings novos comecam vazios e crescem por captura.
- **`templates/brain/branch-briefing.md`**: mesma reducao para branches — frontmatter, comentario contratual, apendice de iteracoes.
- **`agents/briefing/briefing-ingest.md`**: principios reescritos com enfase em decomposicao semantica e roteamento; nova secao **"Decomposicao e Roteamento Semantico"** com algoritmo de 7 passos (identificar eixos da fala, casar com titulos existentes, criar novo titulo descritivo se eixo e novo, transformar codigo em prosa, fundir paragrafos sem quebrar continuidade, atualizar apendice de iteracoes, gravar). Subsecao **"Transformacao de codigo em narrativa"** com exemplo canonico (SQL injetado pelo usuario vira paragrafo descritivo de entidade e regra de negocio). Passos 3 a 5 do fluxo de operacao reescritos.
- **`agents/briefing/briefing-resolver.md`**: principios 5, 6 e 7 NOVOS — respeitar topologia emergente, manter forma narrativa intacta apos resolucao, leitura coesa P19 quando briefing fragmentado. Passo 4 (Aplicar resolucao) atualizado para nao reorganizar secoes.
- **`agents/briefing/briefing-foresight.md`**: principio 3 NOVO (sugestoes em prosa narrativa, sem blocos de codigo); principio 4 atualizado (sugestoes aceitas passam pelo `briefing-ingest` para roteamento semantico, nao sao escritas direto); principio 6 NOVO (leitura coesa P19). Passo 5 (incorporacao) atualizado.
- **`agents/briefing/briefing-radar.md`**: principios 5-7 NOVOS sobre topologia emergente, contrato narrativo e leitura coesa. Avaliacao de cobertura mudou de YAML estruturado para **tabela de dimensoes semanticas**. Passo 2.bis NOVO **"Detectar violacoes narrativas"** com tabela de deteccao para os findings `narrative_form_violation`, `positional_heading`, `empty_section`, `bullet_as_primary_form`. Passo 3 atualizado com dois pre-requisitos bloqueantes.

#### Added — Bloco B: P19 estendido a briefings (CRITICO)

- **`_core/COHESIVE_FRAGMENTATION_PROTOCOL.md`**: trigger 2 NOVO citando explicitamente briefing como sujeito da fragmentacao. Secao NOVA **"Aplicacao a briefings de projeto"** com padroes canonicos de identificador de conjunto coeso: `cs-briefing-{slug}` (trunk), `cs-briefing-consolidated-{slug}` (consolidado), `cs-branch-briefing-{branch-slug}` (branch). Eixo canonico `parts` para briefings (discriminadores derivados de afinidade semantica entre titulos).
- **`schemas/briefing/briefing-schema.md`**: secao NOVA **"Fragmentacao Coesa do Briefing (P19, v1.4.0+)"** definindo eixo `parts`, estrutura de pastas (`briefing/{nome-base}/parts/{discriminador}.md`), frontmatter contratual completo (`parent`, `split_axis: parts`, `discriminator`, `cohesive_set_id`, `must_read_together_with[]`, `reading_contract`), banner visivel obrigatorio em cada parte, edges materializados (`derived_from`, `sibling_of`), skill canonica `/brain-query cohesive cs-briefing-{slug}`, finding `partial_substrate_read` quando capacidade le fragmento sem ler conjunto coeso completo.
- **`agents/briefing/briefing-ingest.md`**: passo 7.5 NOVO **"Avaliacao de fragmentacao coesa"** — capacidade detecta tamanho do briefing pos-edicao via `wc -c`; se cruza ~50KB de bytes brutos, propoe plano de particao com discriminadores derivados dos titulos existentes, mostra preview ao usuario, executa apos aprovacao explicita. Idempotente.
- **`agents/briefing/briefing-radar.md`**: detecta `substrate_status: cohesive_index` e ajusta leitura para conjunto coeso completo via `/brain-query cohesive cs-briefing-{slug}`. Leitura parcial dispara finding `partial_substrate_read` bloqueante.
- **`agents/briefing/briefing-resolver.md`**: mesmo comportamento — detecta fragmentacao e le conjunto coeso completo antes de propor resolucoes.
- **`agents/briefing/briefing-foresight.md`**: mesmo comportamento — leitura coesa antes de propor expansoes.
- **`agents/transversal/brain-map.md`**: nota explicita confirmando que briefings de projeto fragmentados (v1.4.0+) seguem o mesmo protocolo P19; o brain-map nao precisa de codigo especifico por tipo de substrato — o protocolo e uniforme.
- **`agents/quality/wave-reviewer.md`**: nota explicita em §5.8 confirmando que o mecanismo de `cohesive_set_drift` cobre briefings fragmentados (`cs-briefing-{slug}`, `cs-briefing-consolidated-{slug}`, `cs-branch-briefing-{branch-slug}`); leitura parcial de briefing fragmentado dispara `partial_substrate_read` (5.8.1) bloqueante.
- **`agents/quality/spec-reviewer.md`**: nota explicita em §5.7 confirmando o mesmo para specs SDD que ancoram briefings — spec que ancora apenas uma parte do briefing sem ancorar o indice ou as demais partes obrigatorias dispara 5.7.1/5.7.2.

#### Changed — Bloco C: reflexividade _core/ + meta

- **`_core/PLUGIN_BRIEFING/parts/02-fases.md`**: secao "Fase de Briefing" reescrita para refletir o contrato narrativo emergente (sem esqueleto fixo, sem blocos de codigo, decomposicao em eixos semanticos, transformacao de codigo em prosa) e referenciar a fragmentacao coesa do briefing.
- **`_core/PLUGIN_BRIEFING/parts/05-operacao-e-meta.md`**: secao NOVA **"Contrato Narrativo do Briefing (v1.4.0+)"** com as tres formas proibidas (codigo, bullets como espinha, numeracao posicional) e o apendice unico de Historico de Iteracoes. Secao NOVA **"Fragmentacao Coesa Aplicada ao Briefing (v1.4.0+)"** com gramatica P19 aplicada, padrao de identificadores de conjunto coeso, edges materializados, skill canonica, human-gate.
- **`migrations/v1.3.3-to-v1.4.0.md`**: migracao NOVA documentando como migrar briefing legado em formato fixo para o novo formato narrativo emergente. Marcada como `auto_applicable: false` (exige decisao explicita do operador — manter formato legado e opcao valida). Inclui passos para detectar formato legado, propor topologia emergente derivada do conteudo, transformar blocos de codigo embutidos em prosa, validar contrato narrativo apos migracao, opcionalmente fragmentar se briefing migrado cruza ~50KB.
- **`plugin.json`**, **`CLAUDE.md`**, **`README.md`**, **`_core/ARCHITECTURAL_PLAYBOOK.md`**: bump de versao para 1.4.0.

## [1.3.3] - 2026-04-30

### Patch — Auditoria pos-v1.3.2: 10 fechamentos cirurgicos de gaps operacionais e schemas orfaos

Release patch decorrente de auditoria geral pos-v1.3.2 (alinhamento _core/ vs codigo, vs PLUGIN_BRIEFING.md, vs operacionalidade da pipeline e2e em projetos reais). Auditoria identificou 10 gaps que afetam operacionalidade — nenhum critico (sem bloqueio de pipeline), mas todos com efeito real: capacidades documentadas mas inertes, schemas orfaos sem consumidor, regras ambiguas, referencias quebradas. Todos os fechamentos sao cirurgicos — nenhuma expansao arquitetural; respeitando o principio de nao-vaidade ("nunca virar megazorde"), cada mudanca fecha um gap especifico identificado.

Compatibilidade: mudancas aditivas em metadata.yaml (G2, G3) com migracao explicita `v1.3.2-to-v1.3.3.md` — trivial, auto_applicable. Demais fechamentos (G1, G4-G8, G10, G11) sao puramente plugin-internos; projetos materializados nao precisam de mutacao para esses gaps. Projetos em 1.3.1 podem saltar direto para 1.3.3 via `/migrate-project` (cadeia 1.3.0 -> 1.3.1 -> 1.3.3, pulando 1.3.2 que nao afeta materializados).

#### Fixed — G1: 16 referencias a `/init --migrate` substituidas por `/migrate-project` (ALTO)

- **8 arquivos atualizados**: `schemas/project/metadata-schema.md` (7 ocorrencias), `templates/brain/metadata.yaml`, `agents/transversal/project-init.md` (4 ocorrencias), `agents/briefing/briefing-radar.md` (2 ocorrencias), `agents/modeling/decision-axes-gate.md`, `agents/transversal/claude-md-generator.md`, `schemas/briefing/briefing-schema.md`. Razao: `/init --migrate` foi suplantado pela skill canonica `/migrate-project` em v1.3.0 mas referencias residuais permaneceram. Operadores que seguiam mensagens de erro/aviso eram direcionados a um comando inexistente.

#### Added — G2: bloco canonico `plugin_version_history[]` + `last_successful_migration` em metadata.yaml (ALTO)

- **`schemas/project/metadata-schema.md` regra 22 NOVA**: define `plugin_version_history[]` como historico append-only de versoes do plugin sob as quais o projeto operou (entradas com `version`, `detected_at`, `action: init|migrated_from_X.Y.Z|rolled_back_from_X.Y.Z`). Define `last_successful_migration` como ponteiro para a ultima migracao concluida (campos `from_version`, `to_version`, `completed_at`, `migration_doc`). Auditoria forense de "quando o projeto recebeu o que" + retomada apos falha em cadeia parcial.
- **`templates/brain/metadata.yaml`**: inicializacao com primeira entrada `action: "init"` para o `plugin_version_history[]` e `last_successful_migration: null`.
- **`agents/transversal/migrate-project.md` Step 4.6**: atualiza ambos os blocos a cada migracao concluida.
- **`agents/transversal/self-improve.md` Step 4.3**: documentado como consumidor (gera entrada em rollback).

#### Added — G3: flags de ciclo de vida `merged|merged_at|archived|archived_at` em `tracks.branches[<slug>]` (ALTO)

- **`schemas/project/metadata-schema.md` regra 16.1 NOVA**: formaliza os quatro subcampos opcionais. Mutual exclusivity (`merged: true` E `archived: true` simultaneamente = erro de schema), co-obligation (`merged: true` exige `merged_at`; `archived: true` exige `archived_at`), immutability (apos seteado, nao deve ser desfeito sem human-gate explicito).
- **`templates/brain/metadata.yaml`**: campos no exemplo de entrada de branch com comentarios explicativos.

#### Added — G11+G4: skill `/track --mark-merged|--mark-archived` + escrita automatica via evolving-router pos-merge (MEDIO)

- **`skills/track/SKILL.md` Secao 3.bis NOVA**: argumentos `--mark-merged <slug>` e `--mark-archived <slug>` com validacao de exclusividade, human-gate em uma etapa, persistencia via `Edit`. Path complementar manual ao automatizado pelo `evolving-router`.
- **`agents/evolving/evolving-router.md` Secao 8 Step 7 NOVO**: apos merge concluido (criterio de fim de branch), router escreve `tracks.branches[<slug>].merged: true` + `merged_at: <ISO-8601>` em `metadata.yaml`. Idempotencia + checagem de conflito (se ja existe `archived: true`, abortar).
- Razao operacional: `/track-cleanup` (skill existente) compactava entradas de `tracks.branches` apenas onde houvesse flag de cleanup. Sem path para gravar a flag (nem manual nem automatico), `/track-cleanup` ficava inerte. Esta dupla correcao fecha o ciclo end-to-end.

#### Added — G5: wire-up de `qa-report-schema.md` em qa-orchestrator/qa-executor/skill (MEDIO)

- **`agents/quality/qa-orchestrator.md` Secao 4 atualizada**: referencia explicita ao schema canonico em saida estruturada (`failures[]`, `regressions[]`, `summary`).
- **`agents/quality/qa-executor.md` Secao 4 atualizada**: formato `test_result` (com `case_id`, `outcome`, `duration_ms`, `evidence[]`, `failure_details`, `anchor_refs[]`) referenciando schema.
- **`skills/qa/SKILL.md` Secao 6 atualizada**: estrutura de saida com referencia ao schema canonico (catalogo completo de findings, severidades, evidencias, regras).
- Razao: `qa-report-schema.md` existia em `schemas/quality/` desde 0.x mas nenhum consumidor o importava nominalmente — agentes geravam saida ad-hoc, divergindo do schema. Wire-up explicito fecha a malha.

#### Added — G7: cabecalho contratual em `templates/brain/branch-manifest.md` referenciando schema canonico (BAIXO)

- **`templates/brain/branch-manifest.md`**: cabecalho HTML comment NOVO listando schema canonico + 10 consumidores (evolving-router, evolving-feature, briefing-ingest, sdd-slice, sdd-planner, gap-radar, wave-reviewer, spec-reviewer, decision-axes-gate, architecture-gate, stack-gate). Reduz risco de divergencia entre template e schema; permite que operadores consultem schema sem buscar.

#### Changed — G6: refresh do Playbook §02 (Estrutura de pastas do plugin) (MEDIO)

- **`_core/ARCHITECTURAL_PLAYBOOK/secoes/secao-02-estrutura-pastas-plugin.md`**: bloco `_core/` atualizado com pastas P19 (PLUGIN_BRIEFING/, MODELING_FRAMEWORK/, STRATEGIC_ARCHITECTURAL_CHOICES/, ARCHITECTURAL_PLAYBOOK/) + protocolos canonicos novos (BRAIN_ROOT_RESOLUTION.md, COHESIVE_FRAGMENTATION_PROTOCOL.md, SESSION_HEARTBEAT_PROTOCOL.md). agents/transversal/ aumentado para 7 agentes (incluido migrate-project.md). agents/modeling/ inclui decision-axes-gate.md. skills/ inclui /qa, /migrate-project, /track-cleanup, /repo-config, /quality-thresholds, /plugin-coherence-check. schemas/quality/ inclui qa-report-schema.md. schemas/plugin/ inclui migration-impact-schema.md. Bloco `migrations/` adicionado completo. hooks com descricao atualizada para v1.3.0+ heartbeat extension.

#### Verified — G10: §05 do Playbook (Agentes transversais) ja contem migrate-project como Secao 5.7 (NA)

- Auditoria confirmou que `_core/ARCHITECTURAL_PLAYBOOK/secoes/secao-05-agentes-transversais.md` ja documenta `migrate-project` como Secao 5.7 (cadeia versionada, human-gate em duas etapas, suporte a `--dry-run`/rollback, log em `operational/logs/migrate-project-{run_id}.md`). Nenhuma mudanca necessaria — gap registrado como ja-fechado.

#### Added — G8: wire-up de schemas orfaos `operational-log-schema.md` e `changelog-schema.md` (MEDIO)

- **`agents/transversal/migrate-project.md` Contexto + Secao 5.1**: declara `schemas/project/operational-log-schema.md` como contrato canonico do log gravado em `{brain}/operational/logs/migrate-project-{run_id}.md` a cada execucao (run_id, started_at/completed_at, actor, from/to_version, decisoes de human-gate, rollbacks, outcome).
- **`agents/transversal/self-improve.md` Step 4.3**: declara `schemas/plugin/changelog-schema.md` como contrato canonico para atualizacoes em CHANGELOG.md (cabecalho Keep-a-Changelog, regra de versao concreta sem `[Unreleased]`, ordem cronologica reversa, referencia obrigatoria a migracao quando `materialized_impact.migration_required: true`).
- Razao: ambos schemas existiam em `schemas/` mas nao tinham consumidor nominal (apenas mencoes em CHANGELOG e §02 do Playbook). Wire-up fecha a contratacao.

#### Migration Generated

- **`migrations/v1.3.2-to-v1.3.3.md` NOVO**: trivial, auto_applicable, 5 steps idempotentes (backup git -> adicionar `plugin_version_history[]` -> adicionar `last_successful_migration` -> reconhecer flags de branch lifecycle (no-op) -> bump metadata). Razao: G2 e G3 adicionam novos blocos canonicos no metadata.yaml; projetos materializados em v1.3.2 precisam dos blocos para que `/migrate-project`, `/track-cleanup` e `evolving-router` operem sem detectarem ausencia silenciosa.
- **`migrations/README.md`**: tabela atualizada (`total_migrations: 3`); entrada `1.3.2 -> 1.3.3` na tabela de migracoes registradas; nota em "Versoes pulaveis" explicando que 1.3.1 -> 1.3.2 e pulavel (release puramente plugin-internal).

## [1.3.2] - 2026-04-30

### Patch — Foresight cirurgico pos-v1.3.1: 12 fechamentos de gaps operacionais e pontas soltas

Release patch decorrente de auditoria de foresight pos-v1.3.1. A auditoria identificou 1 gap critico (G9), 3 gaps altos (G1, G4, G7) e 8 pontas soltas/melhorias (G2, G3, G5, G6, G8, G10, G11, G12) que afetam operacionalidade da pipeline em projetos reais. Todos os 12 fechamentos sao cirurgicos — nenhuma expansao arquitetural; cada mudanca corrige um comportamento documentado mas inerte, ou clarifica regra que estava implicitamente ambigua. Sem mudanca de schema canonico de Brain — apenas ajustes operacionais e fortalecimento de validacoes.

**Compatibilidade:** mudancas aditivas e correcoes operacionais. Projetos materializados em v1.3.1 continuam operando. Projetos materializados em v1.3.0 que ainda nao migraram para 1.3.1 ganham migracao explicita (G9 — `migrations/v1.3.0-to-v1.3.1.md` retroativa) cobrindo gitignore do heartbeat. Projetos em v1.3.1 podem rodar `/migrate-project` para applicar a migracao 1.3.0->1.3.1 retroativamente caso o `.gitignore` ainda nao contenha entrada do heartbeat (idempotente).

#### Fixed — G9: migracao retroativa v1.3.0 -> v1.3.1 para gitignore do heartbeat (CRITICO)

- **`migrations/v1.3.0-to-v1.3.1.md` NOVO**: migracao trivial, auto_applicable, 4 steps idempotentes (backup git -> append `.gitignore` -> untrack heartbeat se ja comitado -> bump metadata). Razao: v1.3.1 introduziu hook escrevendo `_graph/.session-heartbeat.yaml` mas o template do projeto nao recebeu entrada equivalente no `.gitignore` em projetos materializados em v1.3.0; sem essa migracao, hook v1.3.1 comecaria a escrever heartbeat e projetos v1.3.0 comitariam o arquivo acidentalmente.
- **`migrations/README.md`**: tabela atualizada (`total_migrations: 2`); entrada `1.3.0 -> 1.3.1` na tabela de migracoes registradas; nota retroativa em "Versoes pulaveis" explicando geracao tardia da migracao apos auditoria.

#### Added — G1: checagem `materialized_impact_unfulfilled` em plugin-coherence-check (ALTO)

- **`skills/plugin-coherence-check/SKILL.md` Categoria J NOVA**: varre `CHANGELOG.md` por entradas com `materialized_impact` ou `migration_required: true` e verifica que existe arquivo `migrations/v{from}-to-v{to}.md` correspondente. Severidade `critical` em `--full`. Tambem verifica caminho inverso: cada arquivo de migracao tem entrada no `CHANGELOG.md` (severidade `high`). Fecha a malha entre etapa 2 do `/self-improve` (declara impacto) e etapa 2.5 (gera arquivo) — sem essa rede, operador podia declarar `migration_required: true` e esquecer de gerar o arquivo.
- Saida estrutural ampliada com dois novos buckets de findings (`materialized_impact_unfulfilled[]`, `migration_without_changelog_entry[]`).

#### Changed — G4: gap-radar opera com soft-fail em quality_thresholds invalida (ALTO)

- **`agents/transversal/gap-radar.md`**: comportamento em quebra de invariante de `metadata.yaml#quality_thresholds` mudou de **abort** para **soft-fail**. gap-radar e capacidade read-only diagnostica — abortar exatamente quando o operador precisa de diagnostico para corrigir e antagonista. Em quebra: emitir finding `metadata_quality_thresholds_invalid` (severidade `high`), reverter para defaults canonicos, prosseguir scan, recomendar correcao no relatorio. Apenas write-enabled agentes que mutam com base em thresholds continuam abortando. Novo evidence value: `canonical_fallback_after_invalid_override`.

#### Added — G7: subset constraint formalizada para applications_in_scope em slice-spec (ALTO)

- **`schemas/sdd/slice-spec-schema.md` regras 9 e 10 NOVAS**: validacao formal de subset estrito de `applications_in_scope[]` contra `metadata.yaml#applications` E (em modo branch) contra `branch-manifest.md#intent.applications_in_scope`. Severidade `critical`. Validacao opera no **gerador (`sdd-slice` agent)** antes de gravar — nao depende de `spec-reviewer` detectar a posteriori, eliminando retrabalho.
- **`agents/sdd/sdd-slice.md` Principio 5 expandido**: bloco "Validacao formal de subset (v1.3.2+, executada antes do write)" instruindo o agente a bloquear write quando subset violado. Findings novos: `application_not_declared`, `applications_in_scope_subset_violation`. Categoria `application_scope_drift` em `spec-reviewer` permanece como rede de seguranca para edicoes manuais.

#### Changed — G3 + G11: severidade `notice` em cohesive set autofix + auto-fix estendido (MEDIO)

- **`agents/transversal/brain-map.md`**: severidade do `cohesive_set_autofix[]` em modo rebuild elevada de `info` para `notice`. Saida do rebuild destaca explicitamente o bloco quando nao-vazio, expandindo inline apos o resumo de contagem para revisao visual do operador. Razao: mutacoes silenciosas em fragmentos canonicos P19 sao patologicas — operador precisa enxergar.
- **Auto-fix estendido (G11)**: alem de `must_read_together_with[]`, brain-map agora detecta e auto-corrige (em rebuild, severidade `notice`) divergencias deterministicas em `parent`, `total_parts`, `cohesive_set_id`. Cada autofix e registrado em `cohesive_set_autofix[]` com campo `field` para auditabilidade granular. `split_axis` divergente continua NAO autofix (erro semantico, severidade critical).

#### Changed — G5: auto-migracao de gates legados movida de evolving-router para /migrate-project (MEDIO)

- **`agents/evolving/evolving-router.md`**: secao "Migracao de layout legado" reescrita como "Detecao de layout legado (v1.3.2+ — apenas detecta, nao migra)". Router agora **bloqueia** operacao ao detectar `briefing/branches/{slug}/gate-adrs/` (pre-0.4.0) e instrui operador a rodar `/migrate-project`. Razao: auto-migracao silenciosa (movimentacao de arquivos + reescrita de manifest) sem human-gate em duas etapas violava P1 e P9.
- **`skills/migrate-project/SKILL.md` Secao 1.5 NOVA**: bloco "Casos especiais de layout legado" pre-cadeia versionada. Caso 1.5.1 = `legacy_gates_layout` com detection recipe, plano de migracao com `git mv` (preserva history), atualizacao de `branch-manifest.md`, verificacao, idempotencia, rollback documentado. Estrutura aberta para casos especiais futuros (1.5.2+).

#### Fixed — G6: numeracao duplicada de regra 12 em branch-manifest-schema (BAIXO)

- **`schemas/project/branch-manifest-schema.md`**: rules 12-17 renumeradas para 13-18. Regra 12 era usada simultaneamente para `intent.i18n_targets` e para `canonical_divergences append-only`. Cosmetico, sem mudanca de semantica.

#### Fixed — G8: clarificacao da secao 5.2 do SESSION_HEARTBEAT_PROTOCOL (MEDIO)

- **`_core/SESSION_HEARTBEAT_PROTOCOL.md` secao 5.2 reescrita**: agora distingue (A) capacidades read-only sobre Brain de projeto (gap-radar, wave-reviewer, spec-reviewer, impl-* context-enrichers, git-ops) e (B) capacidades write-enabled SOBRE O PLUGIN (self-improve, plugin-coherence-check). Razao: self-improve estava listado como "read-only" o que era impreciso — escreve, mas escreve no plugin, nao no Brain. Heartbeat protege Brain de projeto por escopo. Nenhuma mudanca de comportamento — apenas clarificacao do escopo de protecao.

#### Fixed — G10: brain-map trata schema_version ausente como 1.0 implicito quando snapshot existe (MEDIO)

- **`agents/transversal/brain-map.md` secao 11.7**: nova regra para distinguir `previous == null E snapshot ausente` (primeiro run real) de `previous == null E snapshot pre-1.3.0 existente` (campo nao foi populado em snapshot legado). Caso novo: assume `schema_version: "1.0"` implicito, aplica regra de bump 1.0 -> 1.1 com warning destacado, registra transicao em `schema_version_history[]`. Razao: sem essa regra, snapshots v1.2.0 sem `schema_version` seriam tratados como "primeiro run" e o snapshot existente seria sobrescrito sem auditoria de transicao.

#### Documented — G2: heartbeat warn-once por sessao explicitamente declarado como decisao de design (BAIXO)

- **`_core/SESSION_HEARTBEAT_PROTOCOL.md` secao 4.1 NOVA**: documenta que warning de concorrencia e emitido **uma unica vez por sessao** via flag `_heartbeat_warned`. Lista razao (evitar dessensibilizacao a warnings reais), limitacao consciente (sessao concorrente persistente nao re-emite), e mitigacoes recomendadas ao operador. Roadmap futuro: `concurrency_policy: strict` re-emitiria a cada N operacoes.

#### Documented — G12: skills /gate-arch e /gate-stack documentam dependencia do heartbeat via agente (BAIXO)

- **`skills/gate-arch/SKILL.md` + `skills/gate-stack/SKILL.md`**: secao "Sessao concorrente (heartbeat)" NOVA. Skill nao precisa de heartbeat proprio porque delega mutacao para agente write-enabled (architecture-gate, stack-gate) que honra o protocolo via hook. Nota explicita instrui que se manutencao futura passar a editar artefatos diretamente da skill (sem agente intermediario), secao `## Detecao de Sessao Concorrente` deve ser adicionada.

#### Mudanca propagada para arquivos de `_core/`

- **`_core/SESSION_HEARTBEAT_PROTOCOL.md`**: secao 4.1 NOVA (warn-once design), secao 5.2 reescrita (escopo do heartbeat).
- **`_core/ARCHITECTURAL_PLAYBOOK.md` indice**: versao bumped 1.3.1 -> 1.3.2.
- **`CLAUDE.md`**: versao bumped 1.3.1 -> 1.3.2.
- **`_core/PLUGIN_BRIEFING.md` (indice de conjunto coeso)**: sem mudanca narrativa requerida — todos os 12 fixes sao operacionais/clarificadores; nao alteram conceitos macro do plugin que justificariam atualizacao do briefing-mestre.

#### Notas operacionais

- **Auto-aplicacao da migracao 1.3.0 -> 1.3.1.** Como `auto_applicable: true` e impacto trivial, `/migrate-project` pode aplicar sem human-gate enfatico (mantem human-gate em duas etapas conforme protocolo, mas operador pode confirmar rapido).
- **Coerencia com plugin-coherence-check.** Apos esta release, rodar `/plugin-coherence-check --full` deve passar limpo na nova categoria J — se reportar `materialized_impact_unfulfilled`, e bug e merece patch imediato.
- **Mudancas em fragmentos P19.** Auto-fix estendido em `parent`/`total_parts`/`cohesive_set_id` requer atencao em manutencao do plugin: ao fragmentar substrato novo, materializar todos os campos coerentes desde o primeiro write evita correcoes ruidosas em rebuilds subsequentes.

## [1.3.1] - 2026-04-30

### Patch — Fechamento operacional do heartbeat + applications block + robustez da cadeia de migracoes

Release patch decorrente de auditoria pos-v1.3.0 que mapeou 6 gaps operacionais (G1-G6) e 3 pontas soltas (F1-F3) entre discurso (`_core/`, CLAUDE.md, PLUGIN_BRIEFING) e codigo (agentes, skills, schemas, hooks, templates). Os fixes elevam tres capacidades existentes em v1.3.0 do estado "documentadas porem inertes" para "implementadas e ativas em runtime": (1) o heartbeat de sessao concorrente passa de protocolo para hook real e clausula em agentes; (2) o bloco `applications` ganha materializacao no template + captura no `project-init` + validacao no schema; (3) a cadeia de migracoes passa a usar criterio monotonico semi-aberto e prioriza `plugin.json` como autoridade de versao. Sem mudanca de schema canonico — projetos materializados em v1.3.0 continuam validos sem rodar `/migrate-project` (nao foi gerada `migrations/v1.3.0-to-v1.3.1.md` — vide `migrations/README.md` secao "Versoes pulaveis").

**Compatibilidade:** mudancas aditivas e correcoes operacionais. Projetos em v1.3.0 continuam operando. Capacidades novas (heartbeat ativo, applications materializado em metadata) sao consumidas em runtime sem migracao automatica — projetos existentes sem `applications` em metadata sao bloqueados pelas lentes Grupo B/C com mensagem instrutiva (regra de schema 21), nao por migracao.

#### Added — Heartbeat de sessao concorrente IMPLEMENTADO no hook PostToolUse (G1, G5, G6)

- **`hooks/brain_reverse_link_hook.py`** (extensao ~200 LOC): Opcao A do `_core/SESSION_HEARTBEAT_PROTOCOL.md` agora ativa em runtime. Constantes (`HEARTBEAT_FILENAME`, `HEARTBEAT_STALENESS_WARN_SECONDS=5min`), regex parsers (`HEARTBEAT_SESSION_ID_PATTERN`, `HEARTBEAT_LAST_AT_PATTERN`, `HEARTBEAT_AGENT_PATTERN`), funcoes (`heartbeat_path`, `parse_iso8601_to_ts`, `now_iso`, `read_heartbeat`, `write_heartbeat`, `heartbeat_concurrency_warning`, `update_heartbeat_for_session`, `finalize_heartbeat_session_end`). Wired em `handle_post_tool_use` (atualizacao apos resolucao de brain_root, prepend de warnings via `_compose`) e `handle_session_end` (finalizacao com `reason: graceful`). Implementacao em regex pura — zero dependencia de PyYAML. Smoke-tested com sessoes simuladas concorrentes.
- **55 agentes write-enabled patcheados** com secao `## Detecao de Sessao Concorrente` (Opcao B como defense-in-depth). Insercao idempotente via script — strategy: antes de `## Fluxo de Operacao` (52 agentes), apos `## Principios` (3 agentes), fallback append (0). Cada agente declara: leitura inicial de heartbeat, pause-and-confirm em staleness <5min, take-lock em ≥5min, finalizacao via hook session_end.
- **`templates/brain/.gitignore`** NOVO: ignora `_graph/.session-heartbeat.yaml` (ephemero por sessao).
- **`agents/transversal/project-init.md` Step 7**: cria `_graph/.session-heartbeat.yaml` vazio (current_session=null) e `{slug}-brain/.gitignore` na inicializacao do projeto.
- **`_core/SESSION_HEARTBEAT_PROTOCOL.md` Secao 6 reescrita**: documenta Opcao A IMPLEMENTADA (lista funcoes Python adicionadas), reformula Opcao B como complemento defense-in-depth.

#### Added — Bloco `applications` materializado no template + captura interativa + validacao (G2, F3)

- **`templates/brain/metadata.yaml`**: bloco `applications` agora presente no template canonico com defaults `backend.services: [{id: monolith}]`, `frontend.clients: [{id: web, platforms: [browser]}]`, `services.workers: []`. Era exigido por P18 desde v1.2.0 mas faltava materializacao no template — projetos novos nasciam sem o bloco, bloqueando lentes Grupo B/C silenciosamente.
- **`agents/transversal/project-init.md` Step 1**: schema `project_inputs` expandido com bloco `applications` + perguntas de captura interativa (backend services, frontend clients com platforms, optional workers). Step 5 NOVO materializa o bloco com substituicao de placeholders. Step 9 (confirmacao) reporta catalogo de aplicacoes ao usuario. Cuidados expandido com entrada sobre topologia de aplicacoes.
- **`schemas/project/metadata-schema.md` regra 21**: validacao bloqueante do bloco `applications`. Cobre: presenca obrigatoria do bloco para projetos novos e legados, validacao de campos `id` (kebab-case, unico por categoria), `platforms[]` em frontend.clients, autorizacao de writers (`project-init` na criacao, `self-improve` em evolucao formal — outros agentes nao podem mutar), imutabilidade de `id` apos primeiro uso (rename quebra paths de modelagem Grupo B/C). Mensagens instrutivas para projetos legados sem `applications`: orienta declaracao manual (uma vez) ao inves de migracao automatica.

#### Changed — Robustez da cadeia de migracoes: prioridade canonica + intervalo semi-aberto (G3, G4, F2)

- **`skills/migrate-project/SKILL.md` secoes 2.1, 2.2, 2.3** e **`agents/transversal/migrate-project.md`** correspondentes:
  - **2.1 (versao atual do projeto):** projetos com `plugin_version` ausente, vazio ou pre-1.0.0 sao tratados como `current_version = "1.0.0"` (ponto de partida formal canonico). Warning emitido. Argumento `--from-version X.Y.Z` continua disponivel para override raro.
  - **2.2 (versao do plugin instalado):** **`plugin.json#version` declarado como autoridade canonica unica**. `_core/PLUGIN_BRIEFING.md` rebaixado a referencia narrativa secundaria — texto narrativo nao deve ser usado como fonte de versao. Resolve ambiguidade quando briefing estava defasado em relacao a plugin.json.
  - **2.3 (cadeia de migracoes):** filtro reescrito para invariante **estritamente monotonica** `from_version >= current_version AND from_version < target_version` (intervalo semi-aberto `[current_version, target_version)`). O filtro anterior `to_version <= target_version` admitia falsos negativos quando uma migracao `from=A to=B` tinha `B > target_version` mas `A` ainda dentro da janela — perdia migracoes intermediarias necessarias. Justificativa documentada inline.
- **`migrations/README.md`**: secoes adicionadas — "Ponto de partida formal: v1.0.0" (canonico), "1.3.0 -> 1.3.1" entrada em "Versoes pulaveis" (sem migracao necessaria), "Regra de unicidade da cadeia" (proibe pares duplicados `v{X}-to-v{Y}` — `migration_pair_collision` em `/self-improve` etapa 2.5).

#### Notas operacionais

- **Sem `migrations/v1.3.0-to-v1.3.1.md`.** Mudancas em template (`metadata.yaml`, `.gitignore`) sao consumidas apenas por `/init` (projetos novos). Projetos materializados em v1.3.0 sem `applications` declarado sao bloqueados pelas lentes Grupo B/C via regra de schema 21 — usuario declara `applications` manualmente uma vez (operacao trivial, autorrespondida pelo bloqueio instrutivo). Hook heartbeat opera idempotentemente em qualquer projeto (cria arquivo se ausente). Cadeia de migracoes em si nao requer migracao reflexiva.
- **Self-host.** Auditoria de v1.3.0 detectou que o protocolo de heartbeat estava documentado mas inerte — o proprio plugin precisava aplicar Opcao A. Implementacao usa o mesmo padrao prescrito a projetos materializados.
- **Compatibilidade reversa.** Hook continua funcional em projetos sem `_graph/.session-heartbeat.yaml` (cria-o on-demand no primeiro PostToolUse). Schema 21 em metadata-schema.md emite mensagem instrutiva (nao crash) quando `applications` esta ausente.

#### Mudanca propagada para arquivos de `_core/`

- **`_core/SESSION_HEARTBEAT_PROTOCOL.md`**: secao 6 reescrita com status "Opcao A IMPLEMENTADA em v1.3.1".
- **`_core/PLUGIN_BRIEFING/parts/05-operacao-e-meta.md`**: nota inline atualizada refletindo heartbeat ativo (P1 propagacao `_core/` ↔ PLUGIN_BRIEFING obedecida).
- **`_core/ARCHITECTURAL_PLAYBOOK.md` indice**: versao bumped 1.3.0 → 1.3.1.
- **`CLAUDE.md`**: versao bumped 1.3.0 → 1.3.1.

## [1.3.0] - 2026-04-30

### Minor — Migracao continua + fechamento de 8 gaps operacionais e 6 problemas de foresight

Release minor decorrente de auditoria e2e do plugin pos-v1.2.3. A auditoria mapeou 14 dissonancias entre discurso (`_core/`, CLAUDE.md, PLUGIN_BRIEFING) e codigo (agentes, skills, schemas, hooks) que ameacavam a operacionalidade da pipeline em projetos reais. **Mudanca central**: o plugin agora detecta quando suas proprias releases afetam projetos materializados ja existentes e gera **migracoes documentadas com human-gate em duas etapas** — projetos legados nao quebram silenciosamente em upgrades.

**Compatibilidade:** mudancas aditivas. Projetos existentes continuam operando. Para acessar capacidades novas (heartbeat de sessao, deteccao forte de external edit, cohesive_set_drift findings, schema_version 1.1 do grafo), rodar `/migrate-project` apos atualizar plugin. Migracao gerada: `migrations/v1.2.3-to-v1.3.0.md` (moderate complexity, rollback supported, ~3-7 min).

#### Added — Pasta `migrations/` e cadeia de migracoes do plugin (G1)

- **`migrations/README.md`**: indice canonico de migracoes do plugin. Cada release que afeta projetos materializados gera entrada `migrations/v{from}-to-v{to}.md`. Skills e agentes consomem este indice para identificar cadeia pendente.
- **`migrations/v1.2.3-to-v1.3.0.md`**: primeira migracao. 6 steps idempotentes: backup git, adicao de `last_successful_migration` em metadata.yaml, adicao de `plugin_version_history[]`, bump de `_graph/{edges,index}.yaml#schema_version` para 1.1 (com novo campo opcional `cohesive_set_calculated_id`), criacao de `_graph/.session-heartbeat.yaml`, atualizacao final de `plugin_version`. Rollback documentado em cada step.
- **`schemas/plugin/migration-impact-schema.md`**: schema canonico do bloco `materialized_impact` em `improvement_analysis` (consumido por `self-improve`) e da estrutura de cada migracao. Validacoes: `complex` complexity exige nao auto-aplicavel; `breaking_changes: true` exige `migration_required: true`; complexidade correlaciona com semver_bump.

#### Added — Skill `/migrate-project` e agente `migrate-project` (G1)

- **`skills/migrate-project/SKILL.md`**: skill canonica. Modos: padrao (aplica cadeia com human-gate em duas etapas para cada migracao), `--dry-run` (read-only preview), `--from-version X.Y.Z` (override do ponto de partida), `--rollback v{X}-to-v{Y}` (reverte migracao especifica). Detection Recipe + Verification em todas as migracoes. Idempotente.
- **`agents/transversal/migrate-project.md`**: agente que executa cadeia. Le `migrations/README.md`, identifica pendencias, aplica steps em ordem, atualiza `metadata.yaml#plugin_version` + `last_successful_migration` + `plugin_version_history[]`.

#### Changed — `agents/transversal/self-improve.md` ganha etapa 2.5 (G1)

- Step 2 do fluxo expandido com bloco `materialized_impact` em `improvement_analysis` (canonical checklist: `metadata_yaml_schema`, `branch_manifest_schema`, `graph_schema`, `folder_layout`, `cohesive_set_grammar`, `frontmatter_contract`, `active_track_protocol`, `anchor_format`, `brain_root_resolution`, `hook_contract`, `app_layout`, `other`).
- **Step 2.5 NOVO**: quando `materialized_impact.migration_required: true`, gera `migrations/v{from}-to-v{to}.md` antes de etapa 3. Atualiza `migrations/README.md`. Validacao bloqueante.
- Step 3 (proposta) inclui aviso explicito ao usuario quando `affects_materialized_projects: true`.
- `skills/self-improve/SKILL.md` propaga: aviso pos-aprovacao de que projetos materializados precisarao rodar `/migrate-project`.

#### Added — Warning canonico de `plugin_version` desatualizado (G1, P1 reforcado)

- `_core/BRAIN_ROOT_RESOLUTION.md` ganha section 4.5: agentes write-enabled emitem warning detectivo (uma vez por sessao) quando projeto opera em versao mais antiga que a instalada. Read-only e write-enabled em `self-improve`/`plugin-coherence-check` ficam fora.

#### Added — Auditoria estrutural em `/plugin-coherence-check` (G2)

- Modos novos: `--structural` (apenas auditoria estrutural), `--full` (documental + estrutural). 11 categorias de finding cobrindo skills→agentes, agentes→schemas, agentes→`_core/`, templates orfaos, schemas orfaos, agentes orfaos, migracoes nao indexadas, indice referenciando migracoes ausentes, `_core/` ausente vs CLAUDE.md, conjuntos coesos com frontmatter inconsistente, conjuntos coesos com sibling faltando.
- G3 (rastreabilidade de mudancas estruturais) e contemplado por G1 (`migrations/` + plugin_version_history[] em metadata).

#### Added — Detecao forte de edicao externa (G4, strengthened)

- `agents/transversal/brain-map.md` ganha step 11.6: rebuild detecta artefatos com mtime > previous_run.generated_at sem entrada em transitions, registra em `index.yaml#external_edits_detected[]` (severidade `critical` ou `additive`), atualiza `metadata.yaml#last_external_edit_detected_at`.
- `_core/BRAIN_ROOT_RESOLUTION.md` section 4.4: warning canonico para agentes que consomem snapshot quando `last_external_edit_detected_at` esta dentro de 24h. Detectivo, nao bloqueante.
- Bloco unificado quando `plugin_version` desatualizado E external edit detectado simultaneamente — apresenta ambos com ordem recomendada (`/migrate-project` primeiro, `/brain-map rebuild` depois).

#### Added — Skill `/track-cleanup` (G5)

- `skills/track-cleanup/SKILL.md`: skill dedicada para compactar entradas de `metadata.yaml#tracks.branches` marcadas como `merged: true` ou `archived: true`. Argumentos `--keep-last N` (default 5), `--dry-run`. Human-gate explicito. NAO apaga artefatos do filesystem — apenas remove registros do mapa de progresso.
- Skill prometida pelo `_core/PLUGIN_BRIEFING/parts/05-operacao-e-meta.md` que ate aqui vivia apenas como flag `/track --cleanup`.

#### Added — Detecao de concorrencia multi-sessao via heartbeat (G6)

- **`_core/SESSION_HEARTBEAT_PROTOCOL.md`** NOVO: protocolo canonico para single-session enforcement. Arquivo `{brain}/_graph/.session-heartbeat.yaml` (gitignored) registra `current_session` (session_id, started_at, last_heartbeat_at, agent_or_skill). Agentes write-enabled detectam concorrencia (staleness < 5 min) e emitem warning critico antes de mutar Brain. Detectivo, nao preventivo (sem file lock real).
- Migracao v1.2.3-to-v1.3.0 cria o arquivo inicial vazio em projetos existentes.

#### Added — Skills `/repo-config` e `/quality-thresholds` (G7, G8)

- **`skills/repo-config/SKILL.md`**: skill dedicada para configurar `metadata.yaml#repositories.{app|brain}`. Modos interativo e direto (`--app <url>`, `--brain <url>`, `--clear-app`, `--clear-brain`). Validacao de formato + best-effort `git ls-remote` para conectividade.
- **`skills/quality-thresholds/SKILL.md`**: skill dedicada para configurar `metadata.yaml#quality_thresholds` com validacao de invariante `0 < high < critical` estritamente. Modos `--show`, `--set <subcampo> high=N critical=M`, `--reset`, `--reset <subcampo>`.
- Ambas eram requisitos operacionais que ate aqui exigiam edicao manual de YAML.

#### Changed — Auto-correcao de `must_read_together_with[]` em brain-map (F2)

- `agents/transversal/brain-map.md` Caso B (cohesive_fragment): em modo `rebuild`, brain-map agora **corrige automaticamente** `must_read_together_with[]` divergente via Edit cirurgico no frontmatter da parte. Logado em `cohesive_set_autofix[]`. Modo `check` apenas reporta. Casos sem cohesive_set_id ou com conflito entre indice e glob continuam exigindo intervencao manual.

#### Changed — schema_version do grafo bumped 1.0 → 1.1 + detecao de bump/downgrade (F5)

- `schemas/_graph/graph-snapshot-schema.md` ganha tabela de versionamento, regras de detecao em rebuild (bump = registrar `schema_version_history[]`; downgrade = bloquear), regras de compatibilidade para consumidores.
- `agents/transversal/brain-map.md` step 11.7: validacao de schema_version contra `previous_snapshot`.
- Mudancas em 1.1: `cohesive_set_calculated_id`, `external_edits_detected[]`, `cohesive_set_autofix[]`, renome de `cohesive_set_inconsistency` para diagnostic. Compatibilidade reversa preservada.

#### Added — Finding `cohesive_set_drift` em revisores (F6)

- `agents/quality/wave-reviewer.md` ganha categoria 5.8 com 4 sub-tipos: `partial_substrate_read` na lente, `fragment_orphan`, `fragmentation_drift`, `unbalanced_cohesive_set`. Bloqueia em 5.8.1/5.8.2.
- `agents/quality/spec-reviewer.md` ganha categoria 5.7 com 4 sub-tipos: `partial_cohesive_set_anchor`, `fragment_anchor_without_index`, `stale_cohesive_anchor`, `cross_application_anchor_mismatch` (P18 enforcement). Bloqueia em 5.7.1/5.7.4.

#### Notas operacionais

- **Compatibilidade reversa.** Projetos em v1.2.x continuam operando. Capacidades novas exigem migracao via `/migrate-project`.
- **Rollback suportado.** Migracao v1.2.3-to-v1.3.0 e revertivel via `/migrate-project --rollback v1.2.3-to-v1.3.0`.
- **Self-host:** auto-melhoria desta release usa o proprio mecanismo introduzido — primeira migracao gerada pelo proprio `self-improve` seguindo o schema novo.
- **Sem migracao para o plugin em si.** As mudancas em `_core/` (BRAIN_ROOT_RESOLUTION section 4.4/4.5, novo SESSION_HEARTBEAT_PROTOCOL) sao consumidas em runtime — nao exigem mutacao de artefato do plugin alem de versionamento.

## [1.2.3] - 2026-04-30

### Patch — Auditoria e2e: fechamento de 3 gaps operacionais que ameacavam a pipeline de projetos reais

Release patch executando correcoes derivadas de auditoria end-to-end do plugin pos-v1.2.2. A auditoria comparou `_core/` canonico contra agentes/skills/schemas/templates/hooks e contra os arquivos de discurso (PLUGIN_BRIEFING, README, GUIDE, CLAUDE.md). Os tres gaps fechados sao operacionais — sem fix, capacidades de auto-melhoria e plugin-coherence-check ficavam progressivamente bloqueadas em projetos reais. Conteudo preservado integralmente.

#### Fixed — Gap 1: PLUGIN_BRIEFING.md monolitico violava P17 (impedia auto-melhoria)

- **Bug detectado:** `_core/PLUGIN_BRIEFING.md` (63,934 bytes / 25,648 tokens reais) ultrapassava o limite duro de 25k tokens da ferramenta de leitura. A degradacao foi evidenciada por falha real do `Read` durante auditoria: `"File content (25648 tokens) exceeds maximum allowed tokens (25000)"`. Capacidades que dependem da leitura integral do briefing (`self-improve` step 1, `plugin-coherence-check` step 2, e qualquer agente novo carregando contexto de sistema completo) ficavam silenciosamente truncadas. Em v1.2.2, a fragmentacao reflexiva fechou 3 monoliticos (`MODELING_FRAMEWORK`, `ARCHITECTURAL_PLAYBOOK`, `STRATEGIC_ARCHITECTURAL_CHOICES`) mas o `PLUGIN_BRIEFING` ficou de fora — a estimativa pre-fragmentacao usava `bytes/4` que subestima ~60% para texto PT-BR com diacriticos.
- **Fix:** fragmentacao via gramatica P19 canonica em 5 partes pelo eixo `parts` (livre — apropriado para substrato narrativo do plugin sem hierarquia natural por cliente, aplicacao ou fase de projeto):

  | Indice | Diretorio de fragmentos | Cohesive set | Total fragmentos | Eixo |
  |--------|-------------------------|--------------|------------------|------|
  | `_core/PLUGIN_BRIEFING.md` (5,534 bytes) | `_core/PLUGIN_BRIEFING/parts/` | `cs-plugin-briefing` (id `cs-ff9fd2e85655`) | 5 (01-fundacao, 02-fases, 03-qualidade-e-tracks, 04-grafo-e-formato, 05-operacao-e-meta) | `parts` |

- **Gramatica P19 aplicada:** frontmatter contratual completo (`parent`, `split_axis`, `discriminator`, `reading_contract: fragment_of_cohesive_set`, `cohesive_set_id`, `must_read_together_with[]` listando todos os irmaos), banner visivel no topo de cada parte alertando que e fragmento e instruindo leitura via `/brain-query cohesive PLUGIN_BRIEFING`, edges materializaveis pelo `brain-map` (`derived_from` parte → indice, `sibling_of` parte ↔ parte do mesmo split — 5 + 10 = 15 edges).
- **Maior fragmento individual apos split:** `05-operacao-e-meta.md` (16,877 bytes ≈ 6-7k tokens reais), folgadamente dentro do limite. Indice canonico tem 5,534 bytes (~2k tokens) e contem unicamente metadados estruturais + tabela de mapeamento, sem conteudo narrativo.
- **Backup:** `.archive/v1.2.2-pre-briefing-split/PLUGIN_BRIEFING.md` preserva o monolitico para auditoria.

#### Fixed — Gap 2: COHESIVE_FRAGMENTATION_PROTOCOL.md tinha estimativa incorreta + omitia status pos-fragmentacao

- **Bug detectado:** a tabela de status em `_core/COHESIVE_FRAGMENTATION_PROTOCOL.md` (linhas ~228-236) declarava `PLUGIN_BRIEFING.md ~16k` como "dentro do limite, nao fragmentado". Medicao errada: 16k era estimativa por `bytes/4`; medicao real e 25.6k tokens (PT-BR factor ~1.5-1.6×). Outros monoliticos do plugin tinham os mesmos problemas de estimativa em texto PT-BR (impedindo deteccao preventiva de futuras violacoes de P17).
- **Fix:** tabela de status atualizada para incluir `cs-plugin-briefing` v1.2.3. Estimativas migradas para **bytes brutos** como referencia operacional (gatilho de fragmentacao em ~50kB, margem de seguranca para o limite de 25k tokens). Medicoes de todos os arquivos `_core/` revistas em bytes — todos abaixo do gatilho. Adicionada nota explicita sobre o anti-padrao de `bytes/4` em texto PT-BR e politica de monitoramento continuo (qualquer arquivo que ultrapasse 50kB entra em fila de fragmentacao reflexiva imediata).

#### Fixed — Gap 3: Contagens desatualizadas em README.md (templates e query-types)

- **Bug detectado:**
  - README.md linha 54 declarava `Templates | 15` mas a contagem real e 16 (13 brain `.md` + 3 app `.md`).
  - README.md linha 112 declarava `/brain-query` com `15 query-types` mas a contagem real e 17 — duas query-types adicionadas em v1.2.0 (`cohesive`, `siblings`) para suportar P19 nao haviam sido refletidas no doc publico.
- **Fix:** linha 54 atualizada para `Templates | 16 | templates/ (13 brain + 3 app)`. Linha 112 atualizada para listar 17 query-types incluindo `cohesive (P19)` e `siblings (P19)`. Sem mudanca em codigo — apenas alinhamento de discurso a codigo.

#### Changed — Propagacao da mudanca de fragmentacao do briefing

- `agents/transversal/self-improve.md`: step 1 atualizado de "ler integralmente" para "ler via `/brain-query cohesive PLUGIN_BRIEFING`" + nota explicita sobre conjunto coeso `cs-plugin-briefing` e finding `partial_substrate_read` em caso de leitura parcial.
- `skills/plugin-coherence-check/SKILL.md`: step 1 reorganizado distinguindo arquivos `_core/` fragmentados (4 — incluindo PLUGIN_BRIEFING agora) dos monoliticos (8). Step 2 atualizado para usar `/brain-query cohesive PLUGIN_BRIEFING` — leitura direta do indice fragmentado retorna apenas cabecalho operacional, gerando falsos positivos massivos de "missing" em coherence-check.
- `CLAUDE.md` raiz: tabela "Referencia cruzada `_core/` ↔ Plugin" atualizada — entrada de PLUGIN_BRIEFING.md agora descreve o status fragmentado com lista de partes, capacidades consumidoras e instrucao de uso de `/brain-query cohesive`.

#### Notas operacionais

**Decisao de NAO fragmentar:** outros arquivos `_core/` densos (`ANCHOR_RESOLUTION_PROTOCOL.md` 41kB, `MODELING_AND_STACK_PIPELINE.md` 41kB, `SDD_PIPELINE.md` 37kB, `DECISION_AXES_BY_LENS.md` 35kB) ficam dentro do gatilho operacional de 50kB e abaixo do limite real da ferramenta de leitura (medicao em tokens reais < 20k). Fragmentar agora seria expansao por vaidade — o gatilho preventivo a 50kB ja garante que ultrapassagens futuras sao detectadas.

**Auto-grafo do plugin:** apos esta release, executar `/brain-map rebuild` em projetos consumidores nao e necessario (mudancas sao em `_core/` do plugin, nao em Brain de projeto). O grafo conceitual interno do plugin (P16 reflexivo) agora reconhece `cs-plugin-briefing` como quarto conjunto coeso fragmentado.

**Falso positivo descartado durante auditoria:** suspeita de "~57 agentes" em CLAUDE.md root foi verificada e descartada — a soma narrativa em `CLAUDE.md` linhas 48-59 (4 briefing + 35 modeling + 4 sdd + 5 implementing + 3 evolving + 6 transversal + 4 quality) fecha em 61, igual ao README.md e ao real medido por `find`. Sem mudanca necessaria.

## [1.2.2] - 2026-04-29

### Patch — P17 reflexivo: fragmentacao coesa dos 3 arquivos `_core/` densos

Release patch executando a aplicacao reflexiva de P17/P19 sobre o `_core/` do plugin — divida tecnica declarada em v1.2.0 e parcialmente carregada em v1.2.1. Os 3 arquivos `_core/` que estouravam o limite de 20k tokens foram fragmentados pelos eixos canonicos com gramatica P19 completa. Conteudo preservado integralmente. Backups dos monoliticos em `.archive/v1.2.1-pre-p17-reflexive/`.

#### Fixed — Gap operacional: 3 arquivos `_core/` violavam P17

- **Bug detectado:** `_core/MODELING_FRAMEWORK.md` (~38k tokens), `_core/ARCHITECTURAL_PLAYBOOK.md` (~33k tokens) e `_core/STRATEGIC_ARCHITECTURAL_CHOICES.md` (~20.5k tokens) eram monoliticos. Capacidades que precisavam ler integralmente (`self-improve`, `architecture-gate`, `plugin-coherence-check`) sofriam degradacao silenciosa — `MODELING_FRAMEWORK.md` em particular ultrapassava o limite duro de 25k tokens da ferramenta de leitura, causando truncamento. P19 declarava aplicacao reflexiva ao plugin (`COHESIVE_FRAGMENTATION_PROTOCOL.md` Secao "Aplicacao reflexiva ao plugin") e `CLAUDE.md` raiz P17 explicitava que `_core/` que estoura limite e bug, mas o conteudo nao havia sido migrado.
- **Fix:** fragmentacao executada via gramatica P19 canonica:

  | Arquivo | Indice | Diretorio de fragmentos | Cohesive set | Total fragmentos | Eixos |
  |---------|--------|-------------------------|--------------|------------------|-------|
  | `MODELING_FRAMEWORK.md` | indice 87 linhas | `MODELING_FRAMEWORK/lentes/`, `/preambulo/`, posfacios na raiz | `cs-modeling-framework` | 34 (preambulo + 31 lentes + 2 posfacios) | `lentes` + `parts` |
  | `ARCHITECTURAL_PLAYBOOK.md` | indice 73 linhas | `ARCHITECTURAL_PLAYBOOK/secoes/` | `cs-architectural-playbook` | 15 (§0-§14) | `secoes` |
  | `STRATEGIC_ARCHITECTURAL_CHOICES.md` | indice 74 linhas | `STRATEGIC_ARCHITECTURAL_CHOICES/camadas/`, sintese na raiz | `cs-strategic-architectural-choices` | 15 (14 camadas + 1 sintese) | `camadas` + `parts` |

- **Gramatica P19 aplicada em cada fragmento:** frontmatter contratual completo (`parent`, `split_axis`, `discriminator`, `reading_contract: fragment_of_cohesive_set`, `cohesive_set_id`, `must_read_together_with[]` listando todos os irmaos), banner visivel no topo de cada parte alertando que e fragmento e instruindo leitura via `/brain-query cohesive`, edges materializaveis pelo `brain-map` (`derived_from` parte → indice, `sibling_of` parte ↔ parte do mesmo split).
- **Maior fragmento individual apos split:** 353 linhas (`STRATEGIC_ARCHITECTURAL_CHOICES/sintese-horizontal-e-casos.md`), bem dentro do limite. Maior fragmento de seção do Playbook: 310 linhas (§8 Decisoes Estrategicas). Maior lente: 156 linhas (Lente 31 Superficies).
- **Propagacao em consumidores:**
  - **31 agentes de lente (`agents/modeling/wave-*/lens-*.md`):** nota P19 inserida acima do "Conteudo Integral da Lente" indicando o novo path do fragmento (`_core/MODELING_FRAMEWORK/lentes/lens-NN-{slug}.md`) e que a reproducao integral embutida permanece valida.
  - **`agents/modeling/gate-architecture/architecture-gate.md`:** nota P19 acima do "Conteudo Integral das 14 Camadas" apontando para `_core/STRATEGIC_ARCHITECTURAL_CHOICES/camadas/layer-NN-{slug}.md`.
  - **`agents/transversal/self-improve.md`:** passo 2 do contrato canonico atualizado com instrucoes explicitas para os 3 cohesive sets via `/brain-query cohesive`. Novo passo 5 enforcando atualizacao de `must_read_together_with[]` quando self-improve adiciona secao/lente/camada.
  - **`CLAUDE.md` raiz tabela "Referencia cruzada `_core/` ↔ Plugin":** entradas atualizadas para os 3 arquivos refletindo natureza fragmentada + cohesive_set_id; nova entrada para `COHESIVE_FRAGMENTATION_PROTOCOL.md`.
  - **`_core/COHESIVE_FRAGMENTATION_PROTOCOL.md`:** secao "Status — fragmentacao reflexiva executada (v1.2.2)" adicionada com tabela dos 3 cohesive sets.

#### Notes

- **Compatibilidade:** os arquivos `_core/{NOME-BASE}.md` continuam existindo como **indices** com o mesmo path canonico — agentes que ja referenciavam `_core/MODELING_FRAMEWORK.md` continuam achando o arquivo. O conteudo agora vive nos fragmentos. Capacidades de runtime que dependem do conteudo embutido (31 lens agents + architecture-gate) nao sao afetadas — embebem o texto e continuam funcionando.
- **Auto-melhoria:** `self-improve` e `plugin-coherence-check` sao as capacidades primarias que devem usar `/brain-query cohesive` para ler o conjunto coeso. Skill `/brain-query cohesive` ja existia desde v1.2.0 — agora ganha 3 conjuntos coesos novos do plugin para consultar.
- **Backups:** monoliticos preservados em `.archive/v1.2.1-pre-p17-reflexive/{ARCHITECTURAL_PLAYBOOK,MODELING_FRAMEWORK,STRATEGIC_ARCHITECTURAL_CHOICES}.md.bak.v1.2.1` para auditoria e rollback de emergencia.
- **Pendencia parcial registrada na Notes de v1.2.0** ("Fragmentacao reflexiva do plugin (P17 reflexive split) — deferido como follow-up operacional") — fechada nesta release.

## [1.2.1] - 2026-04-29

### Patch — Auditoria pos-1.2.0: alinhamento operacional discurso/codigo (G1-G6)

Release patch consolidando achados de auditoria e2e pos-1.2.0 sobre operacionabilidade da pipeline em projetos reais. Foco: snapshot freshness gate ANTES de write em fases de modelagem/gates/spec, propagacao do `evidence.graph_snapshot.run_id` aos schemas/templates SDD/Gates, citacao explicita de `BRAIN_ROOT_RESOLUTION.md` e diretiva P17 nos agentes de lente, e correcao de contagens em discurso vs codigo. Sem breaking changes. Projetos 1.2.0 herdam tudo automaticamente.

#### Fixed — G1: Snapshot freshness gate ANTES de write em 6 skills produtoras

- **Bug detectado:** P16 e Playbook §8.8 R2 mandam `/brain-map check` ANTES de qualquer write para evitar producao sobre snapshot stale. As skills `/model`, `/dag`, `/gate-arch`, `/gate-stack`, `/phase2`, `/spec` invocavam `check` apenas APOS write (gerando back-link reverso), permitindo producao sobre snapshot defasado sem aviso ao usuario.
- **Fix:** cada skill ganhou step explicito **"Snapshot freshness gate (P16, ANTES do write)"** que invoca `/brain-map check`, oferece `rebuild` ou marcar `evidence.graph_snapshot.stale_at_read: true` no output, e captura `run_id`/`consulted_at` para propagar ao agente produtor.
- **Propagacao:** `skills/model/SKILL.md`, `skills/dag/SKILL.md`, `skills/gate-arch/SKILL.md`, `skills/gate-stack/SKILL.md`, `skills/phase2/SKILL.md`, `skills/spec/SKILL.md` atualizadas com renumeracao de steps subsequentes.

#### Fixed — G2: `evidence.graph_snapshot.run_id` em schemas e templates SDD/Gates

- **Bug detectado:** P16 declara que toda lente/spec gravada deve declarar `evidence.graph_snapshot.run_id` para auditoria de leitura sobre snapshot stale. Apenas o schema de lentes (`lens-output-schema.md`) tinha o bloco. Schemas SDD (slice-spec, delivery-cut, task, impl-plan, stochastic-spec) e schemas de Gates (architecture, stack, decision-axes) faltavam o bloco — agentes produtores nao tinham contrato schema para preencher.
- **Fix:** bloco `evidence.graph_snapshot` (run_id + consulted_at + stale_at_read) adicionado a:
  - `schemas/sdd/slice-spec-schema.md`, `delivery-cut-schema.md`, `task-schema.md`, `impl-plan-schema.md`, `stochastic-spec-schema.md`
  - `schemas/gates/architecture-gate-schema.md`, `stack-gate-schema.md`, `decision-axes-gate-schema.md`
  - `templates/brain/lens-output.md`, `spec.md`, `task.md`
- **Validation rule** correspondente adicionada a cada schema: bloqueio por revisor (`graph_evidence_missing` severidade `critical`) quando ausente; finding `produced_against_stale_snapshot` (severidade `high`, nao bloqueante) quando `stale_at_read: true`.

#### Fixed — G3: ARCHITECTURAL_PLAYBOOK §6/§12/§13 desatualizados

- **Bug detectado:** Playbook nao listava skill `/qa` (introduzida em 1.1.0) e §12 ainda declarava "15 Principios Inviolaveis" sem incluir P16-P19 (introduzidos em 1.2.0). §13 nao citava `BRAIN_ROOT_RESOLUTION.md` e `COHESIVE_FRAGMENTATION_PROTOCOL.md`.
- **Fix:** §6 atualizado para "36 skills (v1.2.0)" com linha `/qa`; §12 estendido com P16-P19 na integra; §13 ganhou linhas para os dois novos arquivos canonicos de `_core/`; §11 self-improve checklist propagacao ganhou regra explicita para P16-P19.

#### Fixed — G4: README.md §Componentes counts desatualizadas

- **Bug detectado:** tabela de componentes declarava `Skills | 34`, `Schemas | 53`, `Templates | 16`, `Core | 10`. Filesystem real: 36 skills, 55 schemas, 15 templates, 12 core files.
- **Fix:** contagens corrigidas para refletir filesystem atual; nota de Core estendida para citar `BRAIN_ROOT_RESOLUTION.md` e `COHESIVE_FRAGMENTATION_PROTOCOL.md`.

#### Fixed — G5: Citacao a `BRAIN_ROOT_RESOLUTION.md` ausente em 31 lens agents

- **Bug detectado:** P11 (active track gating) e protocolo `_core/BRAIN_ROOT_RESOLUTION.md` (v0.15.0+) declaram que Brain root deve ser resolvido ANTES de active track. Os 31 agentes de lente saltavam direto para Active Track Resolution — em projetos com Brain layout customizado (sem sufixo `-brain/`), agentes operavam apenas sob fallback do hook, sem proceduralidade canonica.
- **Fix:** secao **"### 1. Brain Root Resolution (obrigatorio antes de qualquer leitura/escrita)"** inserida em todos os 31 agentes de lente antes de Active Track Resolution, citando explicitamente `_core/BRAIN_ROOT_RESOLUTION.md` (caminho rapido `<projeto>/<slug>-brain/` + ancestor walk via `metadata.yaml#project_slug` ate 6 niveis). Steps subsequentes (2-7 viraram 3-8) renumerados; referencia inline `passo 1` -> `passo 2` corrigida.
- **Propagacao:** `agents/modeling/wave-{0..8}/lens-*.md` (31 arquivos).

#### Fixed — G6: Diretiva P17/P18/P19 ausente em 16 lens agents do Grupo A

- **Bug detectado:** P18 declara classificacao A/B/C; agentes Grupo B (10 lentes) e Grupo C (5 lentes) ja tinham Principio 8 com regras de fragmentacao por aplicacao/cliente desde 1.2.0. Os 16 agentes Grupo A (cross-app: 1, 2, 4, 9, 10, 11, 14, 15, 16, 18, 20, 24, 26, 27, 28, 30) nao tinham diretiva sobre como fragmentar quando seu substrato cross-app aproxima do limite P17 de 20k tokens — risco de substrato monolitico estourando limite de leitura.
- **Fix:** Principio 8 **"Grupo A (cross-app) com fragmentacao por P17/P18/P19"** adicionado aos 16 agentes Grupo A: substrato em arquivo unico por default, fragmentacao por eixos canonicos `phases/` -> `parts/` (NUNCA por `applications/`/`clients/` que sao Grupo B/C), gramatica P19 obrigatoria com frontmatter contratual + banner + edges `derived_from`/`sibling_of`. Citacao explicita de `_core/COHESIVE_FRAGMENTATION_PROTOCOL.md`.
- **Propagacao:** 16 arquivos em `agents/modeling/wave-*/lens-*.md`.

#### Notes

- Auto-migracao para projetos 1.2.0: novos campos `evidence.graph_snapshot` em schemas/templates SDD/Gates sao opcionais ate o primeiro write; agentes write-enabled passam a preencher quando o contrato atualizado for lido. Projetos novos (1.2.1+) gravam evidence desde o primeiro artefato.
- Hook PostToolUse (`brain_reverse_link_hook.py`) continua tolerando custom Brain layouts via fallback; G5 alinha o discurso interno dos agentes ao protocolo canonico do hook.

## [1.2.0] - 2026-04-29

### Minor — 4 novos Principios Inviolaveis (P16, P17, P18, P19) + integracao Graph-first universal

Release minor consolidando 4 principios canonicos novos derivados de auditoria pos-1.1.1 sobre tres faltas estruturais detectadas em uso real: agentes ainda varriam filesystem antes de consultar o grafo materializado, substratos cresciam sem teto pratico de leitura, e modelagens em produtos multi-aplicacao misturavam decisoes de aplicacoes diferentes no mesmo arquivo. Sem breaking changes para projetos 1.1.x; auto-migracao incremental quando os novos eixos forem acionados pelo conteudo.

#### Added — P16 Graph-first universal

- **Principio Inviolavel 16.** Todos os agentes (Brain + App) entram via grafo materializado (`{brain}/_graph/edges.yaml` + `{brain}/_graph/index.yaml`) antes de qualquer varredura de filesystem. Quando snapshot esta defasado vs ultimo `last_modified` de Brain, agentes pausam e instruem o usuario a rodar `/brain-map rebuild`.
- **Rota 11 (Graph-first universal navigation)** adicionada a `CLAUDE.md`. Descreve queries canonicas pre-leitura: `reverse_index[<path>]`, `edges_by_type[<type>]`, `brokenness_index.broken[]`, `cohesive_sets` (para P19), `node_index`.
- **Aplicacao reflexiva no plugin.** `_core/`, `agents/`, `skills/`, `schemas/`, `templates/` se beneficiam do mesmo principio quando o plugin for tratado como Brain (auto-melhoria via `/self-improve`).

#### Added — P17 Substrato divisivel <= 20k tokens

- **Principio Inviolavel 17.** Hard token limit pratico em substratos: nenhum arquivo individual pode crescer alem de 20k tokens (limite operacional, com 25k de margem para Read tool). Eixos canonicos de split: `clients`, `applications`, `phases`, `parts`. Phase 2 sempre vive em arquivo separado de Phase 1.
- **`agents/modeling/phase-2/phase-2-orchestrator.md`** reescrito step 5: gravar delta como `phases/phase-2.md` (caso A — lente nao fragmentada) ou recursivamente sob aplicacoes ja fragmentadas (caso B). Phase 2 como secao do arquivo de Phase 1 declarado anti-padrao.
- **`schemas/modeling/lens-output-schema.md`** ganhou validation rules 10 (fragmentation), 11 (Phase 2 separate file), 12 (20k token limit).
- **`schemas/sdd/substrate-schema.md`** ganhou mesmos campos de fragmentacao com eixos canonicos de SDD (`clients`, `applications`, `parts`).

#### Added — P19 Gramatica de fragmentacao coesa

- **Principio Inviolavel 19.** Convencao de naming canonica: `{nome-base}.md` (indice) + `{nome-base}/{eixo}/{discriminador}.md` (parts). Frontmatter contratual em parts: `parent`, `split_axis`, `discriminator`, `must_read_together_with[]`, `reading_contract: fragment_of_cohesive_set`, `cohesive_set_id`. Banner padrao no topo de cada part.
- **`_core/COHESIVE_FRAGMENTATION_PROTOCOL.md` (novo arquivo)** — protocolo canonico completo: quando fragmentar, eixos canonicos, estrutura de arquivos, frontmatter, banner, edges, cohesive_sets em index, brain-query cohesive, finding `partial_substrate_read`. Aplicacao reflexiva no plugin documentada.
- **`schemas/_graph/edge-schema.md`** ganhou `sibling_of` no enum de tipos (edge simetrica entre parts do mesmo conjunto coeso). `derived_from` agora inclui "parte ← indice de conjunto coeso P19".
- **`schemas/_graph/graph-snapshot-schema.md`** ganhou bloco `cohesive_sets` em `index.yaml` (cs-{stable-hash}, parent, split_axis, parts[], total_parts, detected_in_run_id, last_seen_in_run_id).
- **`agents/transversal/brain-map.md`** ganhou Secao 4.5: Caso A emite edges `derived_from` do indice para parts; Caso B emite edges `sibling_of` simetricas. Validacao P19 bloqueia snapshot se frontmatter de part incompleto.
- **`skills/brain-query/SKILL.md`** ganhou query-types `cohesive` (retorna conjunto coeso completo) e `siblings` (retorna parent + must_read_together_with[]).
- **`schemas/quality/spec-review-schema.md` e `wave-review-schema.md`** ganharam finding `partial_substrate_read` (severidade `high` quando spec/lente le part isolada sem ler indice + must_read_together_with[]).

#### Added — P18 Particao por aplicacao e cliente em trunk e branches

- **Principio Inviolavel 18.** Lentes Grupo B (per-aplicacao: 3, 8, 12, 13, 17, 19, 21, 22, 23, 25) e Grupo C (per-aplicacao + per-cliente: 5, 6, 7, 29, 31) fragmentam por `applications` (e recursivamente por `clients` em Grupo C frontend) quando `metadata.yaml#applications` declara >1 aplicacao/cliente. Branches declaram `intent.applications_in_scope` e produzem parts apenas para aplicacoes em escopo.
- **`_core/MODELING_FRAMEWORK.md`** ganhou secao "Classificacao das 31 Lentes por Grupo de Particao" com tabela A/B/C, detalhamento por lente, regras de quando aplicar particao, e regras para branches.
- **`schemas/project/metadata-schema.md`** ganhou bloco `applications` (backend.services[], frontend.clients[], services.workers[]).
- **`schemas/project/branch-manifest-schema.md` e `templates/brain/branch-manifest.md`** ganharam `intent.applications_in_scope` (backend[], frontend[], services[]).
- **`schemas/sdd/delivery-cut-schema.md` e `slice-spec-schema.md`** ganharam `applications_in_scope` no frontmatter (herda estritamente de branch-manifest em modo branch).
- **14 agentes de lente Grupo B/C** (lentes 3, 5, 6, 7, 8, 12, 13, 17, 19, 21, 22, 23, 25, 29, 31) ganharam Principio 8 — particao P18 com regras especificas de fragmentacao por aplicacao (e cliente em Grupo C).
- **`agents/sdd/sdd-slice.md`, `sdd-substrate.md`, `agents/implementing/impl-executor.md`, `impl-reviewer.md`** ganharam Principio dedicado para respeitar `applications_in_scope`. Codigo que toca aplicacao fora do escopo da fatia/branch e bloqueado em escrita ou e finding `application_scope_drift` no review.
- **`agents/evolving/evolving-router.md`** ganhou step 3.1 (captura de `intent.applications_in_scope` no human-gate de criacao de branch, com validacao contra `metadata.applications`). Branches i18n recebem hint canonico (`frontend: [<clients UI>]`).
- **`schemas/quality/spec-review-schema.md` e `wave-review-schema.md`** ganharam findings `application_scope_drift` (severidade `high`) e `partition_violation` (severidade `high`).

#### Updated — _core ↔ PLUGIN_BRIEFING.md coherence

- **`_core/PLUGIN_BRIEFING.md`** atualizado de "14 principios canonicos" para "19 principios canonicos" com narrativa completa de P16, P17, P18, P19 entre P15 e secao "Estrutura de Workspace e Projeto".

#### Notes

- **Fragmentacao reflexiva do plugin (P17 reflexive split) — deferido como follow-up operacional.** Os tres arquivos `_core/` mais densos (`ARCHITECTURAL_PLAYBOOK.md`, `MODELING_FRAMEWORK.md`, `STRATEGIC_ARCHITECTURAL_CHOICES.md`) ainda estao em formato monolitico e violam P17. Migracao para conjunto coeso por eixo (`fases`, `lentes`, `camadas`) ficou registrada como follow-up — as **regras** estao todas em vigor (schemas, banner, edges, cohesive_sets, finding `partial_substrate_read`) mas a migracao do conteudo sera feita em release pontual subsequente.
- Auto-migracao para projetos 1.1.x: campos novos (`metadata.applications`, `branch-manifest.intent.applications_in_scope`, `slice-spec.applications_in_scope`) sao opcionais ate o primeiro evento que os requeira (criacao de branch, geracao de spec). Quando ausentes em metadata legado, agentes fazem auto-fill com escopo unico (uma aplicacao implicita) e avisam o usuario.

## [1.1.1] - 2026-04-29

### Patch — Auditoria pos-1.1.0: 3 fixes pontuais (H-1, M-1, M-2)

Release patch consolidando achados de auditoria e2e pos-1.1.0. Sem breaking changes. Projetos 1.1.0 herdam tudo automaticamente.

#### Fixed — H-1: Renumeracao de regras em `schemas/project/metadata-schema.md`

- **Bug detectado:** auditoria identificou rule numbering inconsistente — duas regras numeradas "19" (uma para `last_external_edit_detected_at`, outra para `product_locales`) com a regra "18" (`quality_thresholds` invariante) sandwich entre elas. Citacoes externas a "regra 19" eram ambiguas.
- **Fix:** renumeracao para ordem logica: `17. quality_thresholds opcional` → `18. quality_thresholds invariante` → `19. last_external_edit_detected_at` → `20. product_locales` (era regra 19 duplicada).
- **Propagacao:** `schemas/briefing/briefing-schema.md` (regra 10 referenciava "regra 19"), `agents/briefing/briefing-radar.md` (duas mencoes em mensagem canonica de bloqueio), `schemas/project/metadata-schema.md` (comentario do bloco `product_locales`) atualizados para apontar regra 20.
- **CHANGELOG historico:** entradas v1.0.0 e v0.15.0 referenciam "regra 19" no contexto da numeracao **vigente naquela epoca** — mantidas como esta (historico nao retroage). Para projetos novos lerem corretamente, sempre consultar `schemas/project/metadata-schema.md` direto.

#### Fixed — M-1: Contagem de skills em CHANGELOG v0.15.0

- **Bug detectado:** entrada v0.15.0 declarava "Total de skills agora: 35 (com `/plugin-coherence-check`)". Filesystem real tem 36 skills; CLAUDE.md "Estrutura de pastas" lista 36+1.
- **Fix:** entrada de v0.15.0 nao retroage (e historico). Releases futuras consultam `ls skills/ | wc -l` ao redigir nota; `/plugin-status` ja reporta contagem atualizada.

#### Fixed — M-2: Freshness-gate chicken-and-egg em `/wave-review` e `/spec-review`

- **Bug detectado:** quando `/brain-map check` reportava broken anchors introduzidas pela onda/spec, `/wave-review` e `/spec-review` **bloqueavam** review. Mas review e exatamente onde se descobre e trata broken anchors — bloqueio forca usuario a consertar a mao ou rodar `/brain-map rebuild` que pode mascarar evidencia ao re-classificar status. Em projetos com multiplas branches paralelas, fluxo travava em loop.
- **Fix:** broken anchors detectadas pelo `check` agora sao **registradas como findings `critical` no relatorio** (categoria `broken_anchors_detected_in_freshness_gate`), nao bloqueiam o review. Usuario decide override ou correcao via fluxo padrao do reviewer (Princípio P1 — humano decide).
- **Propagacao:** `skills/wave-review/SKILL.md` step 6, `skills/spec-review/SKILL.md` step equivalente, `agents/quality/wave-reviewer.md` Categoria nova, `agents/quality/spec-reviewer.md` Categoria nova, `schemas/quality/wave-review-schema.md` e `schemas/quality/spec-review-schema.md` ganharam categoria documentada em `categories_explained`.

### Notes

- Tres fixes pontuais, escopo conservador (zero expansao de superficie). Auditoria nao recomendou refactor estrutural.

## [1.1.0] - 2026-04-28

### Minor — Auditoria pos-1.0.0: 8 gaps e2e + 5 pontas soltas + remocao do GitHub MCP

Release minor consolidando achados da auditoria e2e pos-1.0.0. Foco: fechar gaps que impactam operabilidade real da pipeline (G1–G8), refinar pontas soltas (P1–P5) e padronizar operacoes Git no plugin via CLIs nativas (gh/git) com resolucao via `metadata.yaml#repositories`. Sem breaking changes; projetos 1.0.0 herdam tudo automaticamente. Excecao: hooks do plugin que dependiam do GitHub MCP precisam ser re-configurados pelo CLI (vide secao "Removed" abaixo).

#### Removed — GitHub MCP do plugin

- **GitHub MCP removido integralmente do plugin.** Toda mencao em `_core/PLUGIN_BRIEFING.md`, `_core/ARCHITECTURAL_PLAYBOOK.md`, `CLAUDE.md`, `agents/implementing/impl-executor.md`, `agents/transversal/git-ops.md` foi substituida por padrao canonico `gh CLI + git CLI`. Razao: o MCP introduzia camada de configuracao paralela ao `metadata.yaml#repositories`, criando duas fontes de verdade para qual repo opera o que. CLI nativa le `repositories.app` e `repositories.brain` diretamente, mantendo uma unica fonte canonica.
- **`agents/transversal/git-ops.md` ganhou Princípio 5 (Resolucao via metadata) + secao dedicada** documentando: bloco canonico `repositories: { app, brain }` em `metadata.yaml`, regra de escopo (operacao na pasta determina qual repo), tratamento de `null` com mensagem canonica, validacao opcional contra `git remote get-url origin`. Step 2 do agente ganhou pre-requisito explicito de validacao.

#### Added — G1: Skill `/qa` + agentes de QA estruturado

- **`skills/qa/SKILL.md`** — nova skill com 4 escopos (`feature <delivery-id>`, `regression <delivery-id-or-area>`, `smoke`, `task <task-id>`). Aciona `qa-orchestrator` (planejamento derivado da spec) e `qa-executor` (execucao com captura de evidencias). Resultado: relatorio em `reviews/qa/<run-id>.md` (trunk) ou `reviews/branches/{slug}/qa/<run-id>.md` (branch). Bugs registrados em `evolution/bug-log.md`. Override de critical exige `OVERRIDE: <justificativa>` registrada em `qa_run.override_log[]`.
- **`schemas/quality/qa-report-schema.md`** — schema canonico de saida estruturada. Frontmatter YAML com `run_id`, `active_track`, `scope`, `snapshot`, `test_plan`, `results`, `coverage`, `failures[]`, `bugs_registered[]`, `override_log[]`, `next_steps[]`, `consumers[]` (back-link reverso), `sources[]`. Path canonico: `reviews/qa/` (trunk) ou `reviews/branches/{slug}/qa/` (branch).
- **`/implement` step 10 — QA gate sugerido pos-DoD.** Ao concluir ultima task de uma fatia, sugere `/qa feature <delivery-id>` com mensagem canonica. Diferenciacao explicita entre fatia comportamental (sugerir feature) e refactor sem mudanca observavel (sugerir regression). Nao bloqueante.

#### Added — G2: Phase 2 wired ao final de Wave 8

- **`/wave-review` step 9 — next-step canonico Wave 8.** Apos revisar Wave 8 (ultima onda agnostica), sugere explicitamente `/phase2 all` com mensagem canonica. Mata o atalho `/dag 9` (que nao existe) e elimina deriva onde usuarios pulam Phase 2 e geram anchors stale.
- **`/spec` step 3 — Phase 2 gate.** Bloqueia `/spec` quando Stack Gate fechado, `tracks[<active>].phase_2_completed: false` e fatia consome qualquer das 14 lentes elegiveis (3, 7, 8, 10, 11, 12, 13, 17, 21, 22, 23, 25, 26, 31). Override possivel via `OVERRIDE-PHASE2: <justificativa>` registrado no header da spec (`override_log[]`).

#### Added — G3 (acima): GitHub MCP removido + repositories.{app,brain}

#### Added — G4: Sugestao /storybook pos-Wave 5 e pos-Phase 2 da Lente 7

- **`/wave-review` step 9 — Wave 5.** Sugere `/storybook` se Stack Gate ja inclui Storybook na stack escolhida; nao sugere se nao inclui. Storybook agnostico baseado na modelagem agnostica da Lente 7.
- **`/phase2` step 11.** Apos reprocessamento da Lente 7 com stack concreta, sugere `/storybook` para gerar/atualizar stories concretas baseadas em `phase_2_delta`. Nao bloqueante. Brain modela storybook (Lente 7 agnostica + Phase 2 concreta + Lente 6 sub-DS strategy) — arquivos `.stories.tsx` materializados em `{slug}-app/`.

#### Added — G5: `stale_by_phase2_reprocessing` no protocolo de ancora

- **`_core/ANCHOR_RESOLUTION_PROTOCOL.md` Secao 4.1.** Sub-status canonico para edges que entram em `stale` por reprocessamento de Phase 2 (delta aditivo nas 14 lentes elegiveis). Detecao por 4 condicoes: `to` esta nas 14 lentes; `to` tem `phase_2_delta`; `last_modified(phase_2_delta) > last_modified(from)`; `last_modified(phase_1_block) <= last_modified(from)`. Severidade rebaixada para `medium` (vs `high` de stale regular), categoria `modeling_drift.phase2_reprocessing_drift`. Override via `accepts_phase2_drift: true` no frontmatter da spec.
- **`/brain-map check`/`rebuild` v1.1.0+.** Lista transicoes para `stale_by_phase2_reprocessing` separadamente em `index.yaml#stale_by_phase2_reprocessing_transitions[]`. Mensagem canonica orienta `/spec-review` opcional. Materializacao em edges com `stale_reason: phase2_reprocessing`.

#### Added — G6: `/sync` trigger pre-commit/pre-pr (nao-bloqueante)

- **`/commit` step 2 e `/pr` step 4.** Sugerem `/sync` antes de commit/PR quando ha indicio de divergencia Brain ↔ App pendente (snapshot defasado, anchors stale ou broken, ou sync ausente apos mudancas de modelagem/spec). Nao bloqueante — usuario decide. Mensagens canonicas explicam consequencia (commit-Brain inconsistente com commit-App, ou PR com Brain dessincronizado).

#### Added — G7: `branch_intent_drift` no wave-reviewer (paridade com spec-reviewer)

- **`agents/quality/wave-reviewer.md` + `schemas/quality/wave-review-schema.md`.** Categoria `branch_intent_drift` ja documentada (linhas 44, 126-133, 194-200 do agente; linhas 73, 114, 136-141 do schema). Audit confirmou paridade: out_of_scope violado → `critical`; scope_statement contradito → `high`; purpose contradito → `critical`. Wave-reviewer detecta na camada de modelagem (anterior ao spec-reviewer) — fechando o ciclo de coerencia branch-intent ↔ branch-modeling ↔ branch-specs.

#### Added — G8: Hook PostToolUse injeta `--track` na instrucao downstream

- **`hooks/brain_reverse_link_hook.py` v1.1.0+.** Hook agora resolve `metadata.yaml#active_track` do Brain detectado e injeta `--track <trunk|branch:<slug>>` em todas as mensagens de instrucao para `/brain-map reverse-link-only` e `/brain-map rebuild`. Resolucao via duas funcoes novas: `derive_brain_root_from_path()` (caminho rapido para padrao canonico) e `resolve_active_track()` (le `active_track.type` + `branch_slug` do `metadata.yaml`). Cache na sessao (`_track`) com atualizacao automatica em `/track` switch detectado.

#### Added — P1: Sintaxe `--target` e `--track` documentada em `/brain-map`

- **`skills/brain-map/SKILL.md` secao "Sintaxe de flags suplementares".** Documenta `--target <path-ancora>` (escopo de back-fill/diff a artefato especifico, repetivel) e `--track <trunk|branch:<slug>>` (sobrescrita explicita de `active_track` para a execucao). Exemplos canonicos para `reverse-link-only` e `check`.

#### Added — P2: Heranca de sub-DS pattern em Lentes 6/7

- **`agents/modeling/wave-5/lens-06-ui-macro.md` step 2.1.** Lente 6 le ADRs do Architecture Gate para herdar Layer 11 (`single_ds`, `dual_ds_public_routes_and_interface`, `hybrid_ds`) e modela UI Macro de cada cliente respeitando o pattern. Output declara `sub_design_system.per_client[]`.
- **`agents/modeling/wave-5/lens-07-components.md` step 2.1.** Lente 7 herda de Lente 6 e modela tokens/componentes em camadas (base, alias, component) por sub-DS. Quando `dual_ds`/`hybrid_ds`: dois conjuntos coexistentes com fronteiras explicitas. Output declara `components.per_client[].sub_design_system_pattern` e `token_layers[]`.

#### Added — P3: Strings canonicas para auto-migracao de active_track

- **`_core/ACTIVE_TRACK_RESOLUTION.md` Secao 6.4.** Tres mensagens canonicas (6.4.a `active_track` ausente; 6.4.b `tracks` ausente; 6.4.c layout legado de gates) com placeholders `<agent_id>` e `<ISO-8601>`. **Nao parafrasear** — coerencia entre agentes write-enabled e auditabilidade via grep.

#### Added — P4: Contrato canonico de eixos com fonte dupla

- **`agents/modeling/decision-axes-gate.md` Secao 4.ter.** Tabela canonica de quatro padroes para eixos com fonte dupla: pre-decided por metadata (i18n via `product_locales`), pre-decided por ADR canonico (sub-DS via Layer 11), decidido no DAG (default), hibrido (subconjunto pre-decided + estrategia humana). Toda eixo no `_dag.md` deve declarar fonte (`decided_by` ou `pre_decided_from`). Eixos sem fonte → `dag_drift`. Eixos com fonte conflitante → `internal_incoherence`.

#### Added — P5: Templates branch-briefing e local-adr canonizados em uso

- **`agents/sdd/sdd-planner.md` Contexto de Operacao.** Adiciona referencia explicita a `templates/brain/local-adr.md` como template canonico para todo local-ADR materializado pelo agente. Local-ADR fora do template e rejeitado pelo `gap-radar`. Path de gravacao canonizado: `sdd/plans/local-adrs/{adr-id}-{slug}.md` (trunk) ou `sdd/branches/{slug}/plans/local-adrs/{adr-id}-{slug}.md` (branch). `impl-plan.md` carrega `local_adrs[].storage_path` apontando para arquivos.
- **`agents/briefing/briefing-ingest.md` Contexto de Operacao.** Ja referenciava `templates/brain/branch-briefing.md` como template canonico para briefings escopados de branch. Validado em audit.

#### Migration

Projetos 1.0.0:
1. **Sem acao automatica necessaria.** Tudo herda. Skills novas (`/qa`) ficam disponiveis imediatamente.
2. **Hook PostToolUse**: usuarios com cache de hook em sessao ativa devem rodar `/sync` ou esperar proxima sessao para o hook resolver `--track` automaticamente.
3. **GitHub MCP**: configuracoes locais que dependiam do MCP (`.mcp.json` local) devem ser removidas. `gh CLI` deve estar instalado e autenticado (`gh auth login`). `metadata.yaml#repositories.{app,brain}` deve estar populado para projetos novos; projetos existentes ja capturam isso.
4. **Phase 2 gate em `/spec`**: projetos com Stack Gate fechado e `phase_2_completed: false` precisam rodar `/phase2 all` antes de gerar specs que tocam as 14 lentes elegiveis. Override por fatia: `OVERRIDE-PHASE2: <justificativa>`.

## [1.0.0] - 2026-04-28

### Major — Configuracao tripartite de idioma + Princípio Inviolavel 15

Marco 1.0.0 do plugin: estabilizacao do contrato canonico de idioma do produto entregue ao usuario final como configuracao de primeira classe e formalizacao do Princípio Inviolavel 15 (substratos do Brain sao Markdown). Mudanca de major version porque codigo gerado por versoes anteriores precisa migrar `metadata.yaml` para incluir bloco `product_locales` antes de prosseguir para Onda 0 da modelagem.

#### Added — Idioma do produto entregue ao usuario final como configuracao de primeira classe

- **`metadata.yaml#product_locales`** — bloco canonico introduzido com tres campos: `primary` (codigo BCP-47 do idioma principal), `supported[]` (locales suportados na rodada inicial — sempre inclui `primary`) e `expansion_strategy` (`i18n_via_branches` recomendado vs `i18n_in_trunk`). Schema canonico em `schemas/project/metadata-schema.md` regra 19. Template em `templates/brain/metadata.yaml`.

- **Captura no `/init`.** `agents/transversal/project-init.md` ganhou secao 1 com tres perguntas humanas para captura. Adiamento permitido com bloqueio downstream avisado explicitamente. Validacao BCP-47 e enum estrito.

- **Bloqueio bloqueante no `briefing-radar`.** Avanco para Onda 0 nao acontece enquanto `metadata.product_locales` estiver ausente ou invalido. Score forcado a 0.0. Mensagem canonica orientando `/init --migrate`.

- **Pre-decided na Onda 5 (DAG).** Lente 5 (Experience) e Lente 29 (Content) herdam locales como pre-decided no `decision-axes-gate`. Usuario apenas confirma — nao reabre escolha exceto via override explicito. Nota canonica em `_core/DECISION_AXES_BY_LENS.md`.

- **Branches `i18n-*` como pista oficial de expansao.** `evolving-router` reconhece pattern `^i18n-.*` e captura `intent.i18n_targets[]` (array BCP-47, obrigatorio). Validacoes: locales nao podem repetir `primary`, nao podem repetir `supported[]`. Cascata cross-onda Onda 5 nao se aplica para branches i18n (registrado automaticamente em `cross_wave_cascade_overrides[]`). Multiplos locales por branch suportados (ex.: branch que adiciona es-ES + fr-FR + de-DE de uma vez). Ao merge, `supported[]` recebe append.

- **`spec-reviewer` com sub-tipo `i18n_intent_drift`.** Nova categoria em `branch_intent_drift` com tres regras: (R1) branch i18n toca dominio/gates/contratos centrais → `high`; (R2) spec adiciona locale fora de `intent.i18n_targets[]` → `high`; (R3) spec retoca locale ja em `supported[]` sem mudar conteudo → `medium`. Schema atualizado em `schemas/quality/spec-review-schema.md`. Branch i18n sem `i18n_targets[]` preenchido bloqueia revisao com `critical`.

- **`branch-manifest.md#intent.i18n_targets[]`.** Schema e template estendidos. Regra 12 do `schemas/project/branch-manifest-schema.md` codifica a obrigatoriedade quando slug casa pattern i18n.

- **`claude-md-generator`.** Novo bloco "Idioma do Produto e Conteudo Entregue ao Usuario Final" derivado de `metadata.product_locales`, materializado em CLAUDE.md de cada client/service do `{slug}-app`. Quando `product_locales` ausente, secao e omitida e usuario instruido. Template em `_core/APP_GLOBAL_INSTRUCTIONS_TEMPLATE.md` (Secao 8) e `templates/app/claude-md-global.md`.

#### Added — Princípio Inviolavel 15: Substratos do Brain sao Markdown

- **Princípio formalizado em `CLAUDE.md`, `_core/PLUGIN_BRIEFING.md` e `_core/ARCHITECTURAL_PLAYBOOK.md`.** Toda modelagem, esquema, ADR, spec, plano, task, log e mapa do Brain do projeto vive em arquivo `.md`. Esquemas naturalmente estruturados (OpenAPI, JSON Schema, payloads) entram como bloco de codigo dentro do `.md` modelador, nunca como arquivo separado. Excecoes restritas: `metadata.yaml`, `mcp.json`, `hooks.json`, `plugin.json`, `settings.json` e arquivos de configuracao da aplicacao.

- **Convencoes de idioma reescritas como tripartite explicito.** Arquivos do plugin (sem acento — status atual nao mexido); artefatos do Brain do projeto (portugues com acentos preservados); conteudo entregue ao usuario final (idioma e ortografia corretos do locale-alvo com diacriticos completos).

#### Migration

Projetos pre-1.0.0:
1. Editar `metadata.yaml` adicionando bloco `product_locales` conforme regra 19 de `schemas/project/metadata-schema.md`.
2. Validar via `/readiness` — briefing-radar bloqueara avanco se ausente ou invalido.
3. Branches existentes continuam funcionando; ao merge, `supported[]` recebe locales declarados em `intent.i18n_targets[]` (se houver).
4. Regenerar CLAUDE.md de cada client/service via `/claude-md` para incluir Secao 8 (idioma do produto).

## [0.15.0] - 2026-04-28

### Added — Critical (e2e operability)

- **C1 — Sub-design-systems no Architecture Gate.** Auditoria e2e v0.14.0 detectou que o eixo `sub_design_systems_per_client` (introduzido na Lente 6 do DAG da Onda 5 em v0.14.0) ficava invisivel ao Architecture Gate, que decide a Layer 11 (organizacao de codigo) sem conhecer a decisao de sub-DS — ADRs do gate podiam contradizer pattern de sub-DS escolhido downstream. Em v0.15.0+, o Architecture Gate da Layer 11 ganhou input direto de Lente 6 e propoe estrutura compativel com `chosen_pattern` por client (single/dual/hybrid), evitando contradicao. Resolve gap apontado em `agents/modeling/gate-architecture/architecture-gate.md` Secao 5 (Layer 11).

- **C2 — Brain root resolution via ancestor walk em todos os agentes write-enabled.** Antes, agentes que escreviam no Brain assumiam regex `<slug>-brain/` para resolver a raiz; projetos com layout custom (Brain renomeado, monorepo) falhavam silenciosamente. v0.12.5 ja resolveu isso no hook PostToolUse mas a heuristica nao se propagou aos agentes. Em v0.15.0+, novo `_core/BRAIN_ROOT_RESOLUTION.md` documenta o protocolo canonico: caminhar ate 6 ancestrais procurando `metadata.yaml` com `project_slug:`, fallback para regex se nao encontrar. Agentes write-enabled (`briefing-ingest`, `decision-axes-gate`, `architecture-gate`, `stack-gate`, `phase-2-orchestrator`, `30-agentes-de-lente`, `wave-reviewer`, `spec-reviewer`, `sdd-substrate`, `sdd-slice`, `sdd-planner`, `sdd-stochastic`, `evolving-feature`, `evolving-bugfix`, `claude-md-generator`, `project-init`) consomem o protocolo no passo 0.

- **C3 — `malformed_intent` no `wave-reviewer` (paridade com `spec-reviewer`).** v0.12.5 introduziu validacao de coerencia interna do `branch-manifest.md#intent` no `spec-reviewer` (cinco gatilhos). Auditoria de v0.14.0 detectou que o `wave-reviewer` carecia da mesma validacao — branch com intent malformado entrava na onda sem trava, e a categoria `branch_intent_drift` produzia findings inconsistentes. Em v0.15.0+, `wave-reviewer` executa a mesma bateria de cinco validacoes (replace com out_of_scope vazio; correct_propagated sem adr_invalidations; scope_statement < 30 chars; out_of_scope repete scope_statement; adjust com adr_invalidations populado) como pre-requisito; `malformed_intent` interrompe scan semantico e bloqueia avanco da onda ate corrigir manifesto.

- **C4 — Invariante `quality_thresholds` validado na inicializacao.** v0.13.0 introduziu `metadata.yaml#quality_thresholds` configuravel mas o invariante `0 < high < critical` (estrita monotonicidade) era validado tarde, gerando comportamento erratico quando override era invalido. Em v0.15.0+, `schemas/project/metadata-schema.md` regra 18 codifica o invariante como **erro de inicializacao** com mensagem canonica abortando consumidores (`gap-radar`, `wave-reviewer`, `spec-reviewer`); regra adicional warning para valores >50 (suspeita de typo). Mensagens template em `_core/ANCHOR_RESOLUTION_PROTOCOL.md` Secao 14.7. `templates/brain/metadata.yaml` ganhou bloco de comentario documentando INVARIANTE OBRIGATORIA.

### Added — High (operational quality)

- **H1 — `dag_branch_pioneers_wave` no `wave-reviewer`.** Branch que cria `_dag.md` para onda que trunk ainda nao alcancou produzia falso-positivo de `dag_drift_from_canonical` (nao ha canonico para divergir). Em v0.15.0+, `wave-reviewer` distingue ausencia de canonico de drift e emite finding informativo `dag_branch_pioneers_wave` (severidade `medium`, nao-bloqueante) registrando que quando trunk chegar a essa onda devera decidir se canoniza decisao da branch ou diverge. `schemas/quality/wave-review-schema.md` ganhou categoria + explicacao em `categories_explained`.

- **H2 — Coerencia cross-onda no `evolving-router`.** Mudanca em lente que alimenta multiplas ondas downstream (Lente 31 em Onda 5 alimenta Onda 5; Lente 1 alimenta Ondas 2 e 3; Lente 12 alimenta Ondas 4 e 6; Lente 11 alimenta Onda 6; Lente 19 alimenta Onda 8; Lente 28 alimenta Ondas 1 e 8; Lente 24 alimenta Ondas 0 e 5) gerava cascatas tardias de `coverage_gaps` no `wave-reviewer`. Em v0.15.0+, `evolving-router` Secao 4.1 codifica tabela de cascata e emite mensagem bloqueante quando `affected_artifacts.lenses[]` viola a cascata. Override registrado em `branch-manifest.md#cross_wave_cascade_overrides[]` (novo campo em `schemas/project/branch-manifest-schema.md`).

- **H3 — Limites do PostToolUse hook documentados.** Hook PostToolUse (v0.12.4) tem limitacoes operacionais nao-explicitas (edicoes externas a Claude Code escapam; escopo single-session; debounce 30s pode mascarar burst; kill abrupto perde flush; TTL `/tmp`; filtro de extensao). Em v0.15.0+, `_core/ANCHOR_RESOLUTION_PROTOCOL.md` Secao 16 enumera 7 limites + recomendacao operacional (rodar `/sync` ou `/brain-map rebuild` apos edicao externa). `GUIDE.md` ganhou secao "Limites do PostToolUse Hook" antes de "Dicas".

- **H4 — Algoritmo de `manifest_justification_present` especificado.** `schemas/quality/sync-report-schema.md` tinha o campo como booleano sem algoritmo — implementacoes divergiam silenciosamente. Em v0.15.0+, schema codifica algoritmo com ramos por `origin` (reopen → match em `adr_invalidations[]`; extend → match em `gates.<gate>.adr_refs[]`; dag_axis_reopened → match em `dag_axis_reopened[]`; modeling_semantic_shift → match em `modeling_semantic_shifts[]`) + 6 regras complementares (justificativa vazia, two-step requirement para reopen, `accepted_drift` ortogonal, manifesto ausente). `skills/sync/SKILL.md` aponta para o algoritmo canonico.

- **H5 — Stack-driven reopen necessity em Phase 2.** `phase-2-orchestrator` reprocessa lentes pos-Stack Gate herdando o DAG da Fase 1, mas certas combinacoes stack vs Architecture criam contradicao que **exige** reopen do DAG (nao apenas ajuste de modelagem). Em v0.15.0+, Secao 1.1 do orquestrador codifica tabela de seis cenarios canonicos (serverless vs monolito Layer 1; event-sourcing vs request-response Layer 4; SaaS multi-tenant vs single-tenant Layer 5; edge-runtime vs regional Layer 7; AI dependency vs Layer 9 none; static-site-generator vs sub-DS Layer 11) + algoritmo + mensagem bloqueante + path de override.

### Added — Medium (foresight residual)

- **M1 — Sub-DS no `APP_GLOBAL_INSTRUCTIONS_TEMPLATE`.** `claude-md-generator` produzia CLAUDE.md global do projeto sem secao explicita sobre sub-design-systems. Em v0.15.0+, `_core/APP_GLOBAL_INSTRUCTIONS_TEMPLATE.md` ganhou Secao 7 "Sub-Design-Systems por Client" com tres patterns + guia de cinco passos para tasks frontend + regra dura sobre nao cruzar sub-DS em `dual_ds`. `templates/app/claude-md-global.md` propagado.

- **M2 — Lifecycle de `briefing-consolidated.md`.** Briefing consolidado era criado em `/init` (v0.12.4) mas regeneracao em iteracoes posteriores nao tinha protocolo claro — secoes obsoletas conviviam com novas. Em v0.15.0+, `briefing-ingest` Secao 8 codifica regras de regeneracao com `superseded_by_iteration` marker e frontmatter `iteration_log[]` (iteration, timestamp, action, affected_sections, summary, branch_ref, superseded_by_iteration).

- **M3 — `brain-trend` rename detection cross pre/post node_id.** v0.11.0 introduziu `node_id` semantico (Tier 3) mas artefatos pre-v0.11.0 sem `id:` no frontmatter ficavam invisiveis a rename detection — substituicao path-based perdia historico apos rename. Em v0.15.0+, `skills/brain-trend/SKILL.md` Secao 6.7.1 documenta limite + mitigacao via `suspected_renames_by_path_similarity` (Levenshtein heuristic threshold ≤0.3 * max(len)).

- **M4 — Mensagem canonica de erro `quality_thresholds`.** Complementa C4. Template em `_core/ANCHOR_RESOLUTION_PROTOCOL.md` Secao 14.7 com slot por subcampo + valor invalido + valor canonico esperado.

- **M5 — `/storybook` aviso de modo legado.** Projetos pre-v0.14.0 sem `sub_design_systems_by_client[]` ficavam em `single_ds` implicito sem alerta — `/storybook` operava em modo legado silencioso. Em v0.15.0+, `skills/storybook/SKILL.md` emite warning template uma vez por execucao com passos de migracao + grava `evidence.legacy_mode: pre-v0.14.0_implicit_single_ds`.

- **M6 — Validacao de completude na Lente 31.** `schemas/modeling/per-lens/lens-31-schema.md` ganhou oito regras (4-11): `surfaces_catalog[]` nao-vazio; cobertura vs Architecture Gate Layer 1; `routes_to_sub_ds[]` mandatorio em multi-route; validade de `sub_ds_id` ref; `route_pattern` nao-conflitante (glob overlap); `rationale` ≥20 chars; coerencia com Lente 6 `chosen_pattern` (single/dual/hybrid counts); auth strategy materializada.

### Added — Foresight (proatividade qualitativa)

- **F1 — `edges_by_type_index` no graph snapshot.** Acelera diff entre snapshots por tipo de edge. `schemas/_graph/graph-snapshot-schema.md` ganhou bloco com `count`, `by_status`, `by_track`, `by_phase`, `last_changed_run_id`, `diff_hint` (added/removed/status_changed edge_ids) por EdgeType. `agents/transversal/brain-map.md` computa.

- **F2 — Branch staleness warning no `/sync`.** `schemas/quality/sync-report-schema.md` ganhou `branch_staleness_warning[]` com thresholds (medium 14d sem atividade, high 30d, critical 60d; `runs_drift_from_trunk` high 20, critical 50). Override via `metadata.yaml#quality_thresholds.branch_staleness`.

- **F3 — Indice secundario `(client, sub_ds_id)` na Lente 7.** Acelera lookup do `impl-frontend` ao resolver task. `schemas/modeling/per-lens/lens-07-schema.md` ganhou `component_catalog_index` chaveado por `{client}::{sub_ds_id}` com primitives, composites, templates, pages, storybook_strategy, paths de tokens, rationale. Inconsistencia indice vs `component_catalog_by_sub_ds[]` = `internal_incoherences` high.

- **F4 — `last_external_edit_detected_at` em metadata.** Hook PostToolUse so detecta edicoes via Claude Code; edicoes externas (vim, IDE fora do Claude) ficam invisiveis. Em v0.15.0+, `metadata.yaml` ganhou `last_external_edit_detected_at` + `last_external_edit_artifacts[]` populado por skills consumidoras quando detectam mtime maior que ultimo run do brain-map. `/sync`, `/wave-review`, `/spec-review`, `/plan`, `/implement` checam na inicializacao e emitem warning se janela <24h. Limpa apos rebuild do brain-map. `schemas/project/metadata-schema.md` regra 19.

- **F5 — Override TTL com expiracao de 14 dias.** Overrides eternos viravam dividas tecnicas invisiveis. Em v0.15.0+, toda entrada `user_override` em `wave-review-schema` e `spec-review-schema` recebe `expires_at = at + 14 dias` por default + `status: active | expired`. Apos expiracao, finding re-emergente como ativo. Renovacao via `extends_override: true` (max 3 consecutivas). Lista agregada em `metadata.yaml#pending_overrides[]` com finding_id, review_path, category, severity, overridden_at, expires_at, renewals_count, rationale_summary. `/status` e `/sync` alertam em <3 dias antes da expiracao.

- **F6 — Skill `/plugin-coherence-check`.** Detecta dissonancia entre `_core/` e `_core/PLUGIN_BRIEFING.md`. Read-only, classifica achados em `missing`, `divergent`, `outdated_version_marker`, `orphan_in_briefing`. Modos `--strict`, `--summary`, `--section`. Recomendado antes de release e apos qualquer mudanca em `_core/` que afete contratos canonicos.

### Notes

- Sem breaking changes. Projetos existentes se beneficiam imediatamente — todas as expansoes sao aditivas.
- Auditoria e2e fechou 4 criticals + 5 highs + 6 mediums + 6 foresights (21 items). Plugin opera em projetos reais multi-track sem ressalvas operacionais conhecidas.
- Total de skills agora: 35 (com `/plugin-coherence-check`).
- Propagacao para `_core/PLUGIN_BRIEFING.md`: avaliar via `/plugin-coherence-check` se a narrativa-mestre precisa ser iterada — para v0.15.0 a maioria das mudancas e tecnica granular (peso zero para briefing); F5/F6 sao narrativos e podem demandar atualizacao.

## [0.14.0] - 2026-04-28

### Added

- **F4 — Sub-design-systems por client.** Cada client (web, mobile, extension, desktop) ganha decisao de sub-design-systems no DAG da Onda 5 (eixo novo `sub_design_systems_per_client` em `_core/DECISION_AXES_BY_LENS.md` Lente 6) com tres patterns: `single_ds` (um DS por client), `dual_ds_public_routes_and_interface` (dois sub-DS por client com naturezas distintas — `public-routes-ds` para rotas publicas/landing/marketing/auth e `interface-ds` para dashboard/app autenticado), `hybrid_ds` (sub-DS unico quando linguagem visual e integral entre rotas publicas e interface). Pattern e decidido por client — web pode usar `dual` enquanto mobile usa `hybrid`. Materializacao em `lens-06-schema.md#sub_design_systems_by_client[]` com `chosen_pattern`, `sub_design_systems[]` (cada um com `id`, `nature`, `scope_statement`, `rationale`, `shared_tokens_path`, `specific_tokens_path`, `components_hierarchy`, `storybook_strategy`). Hierarquia de componentes: primitivos compartilhados na raiz do client; compostos/templates/paginas por sub-DS. `lens-07-schema.md` ganhou `component_catalog_by_sub_ds[]` referenciando `(client, sub_ds_id)`. `lens-31-schema.md` ganhou `surfaces_catalog[].routes_to_sub_ds[]` mapeando rotas concretas ao sub-DS aplicavel — fechando triangulacao Lente 31 (mapa de superficies) -> Lente 6 (sub-DS) -> Lente 7 (componentes). `agents/implementing/impl-frontend.md` ganhou secao detalhada de "Sub-Design-Systems por Client" com algoritmo de resolucao (5 passos: identificar client, ler Lente 6, identificar rota alvo na Lente 31, resolver `sub_ds_id`, carregar tokens compartilhados + especificos). `skills/storybook/SKILL.md` ganhou passo 6.1 ("Resolver sub-design-system") e passo 7 reescrito com duas estrategias de Storybook: default `shared_with_toolbar` (1 Storybook por client com toolbar globals para alternar entre sub-DS, organizando stories por title `Shared/{Primitive}` ou `{sub_ds_id}/{Layer}/{Component}`) e alternativa `isolated_per_sub_ds` (1 Storybook por sub-DS quando branding e integralmente distinto). Header da story declara `Sub-DS:` e `Sub-DS nature:` alem do `brain_anchor`. `templates/app/claude-md-specific.md` ganhou secao expandida "Pattern de Sub-Design-Systems" + "Catalogo de Sub-DS" + "Hierarquia de Componentes" + "Mapeamento Rota -> Sub-DS". Compatibilidade retroativa: projetos pre-v0.14.0 sem `sub_design_systems_by_client` sao tratados como `single_ds` implicito.

### Notes

- Decisao de nomenclatura: usuario explicitamente preferiu `public-routes-ds` e `interface-ds` (em vez de `public-routes` e `interface`) para tornar a natureza explicita no proprio nome do sub-DS — evita ambiguidade com rotas/regioes do app que nao sao DS.
- Storybook default v0.14.0+: 1 Storybook por client com toolbar globals (decisao explicita do usuario). Alternativa isolated requer justificativa registrada na Lente 6 (`storybook_strategy: isolated_per_sub_ds` com `rationale` no sub-DS).
- Sem breaking changes para projetos existentes: ausencia de `sub_design_systems_by_client` mantem comportamento anterior. Projetos novos modelados a partir de v0.14.0 nascem com decisao explicita no DAG da Onda 5.
- Triangulacao das tres lentes (6, 7, 31) e fechada: Lente 31 declara clients e rotas; Lente 6 decide pattern de sub-DS por client; Lente 7 cataloga componentes por (client, sub-DS). `impl-frontend` resolve sub-DS aplicavel a uma task lendo as tres lentes sequencialmente.

## [0.13.0] - 2026-04-28

### Added

- **M1 — Schema canonico de relatorio do `/sync` (`schemas/quality/sync-report-schema.md`).** Em v0.12.4, `/sync` foi reescrito de placeholder para implementacao substancial e ja persistia relatorio em `operational/reports/sync-{run_id}.md`, mas o formato nao tinha schema canonico — diferentes invocacoes podiam produzir estruturas levemente divergentes e consumidores futuros (CI, dashboards, agentes de IA) nao tinham contrato estavel. Em v0.13.0+, schema dedicado define: YAML frontmatter (`schema_version`, `run_id`, `generated_at`, `mode: single_track | all_tracks`, `track`, `branch_slug`, `graph_snapshot_run_id`, `findings_count_by_severity`); cinco categorias de finding (`brain_app_drift`, `stale_anchor`, `broken_anchor`, `canonical_divergence_active`, `pre_merge_readiness`); regras de severidade por categoria; bloco `Cross-Track Summary` (modo `all_tracks`) com `tracks_audited[]`, `canonical_divergences_active[]`, `aggregated_drift_by_category`, `pre_merge_readiness_by_branch[]`; override semantica `accepted_drift` (documenta drift sem desbloquear); tabela comparativa com `wave-review-schema.md` e `spec-review-schema.md` para evidenciar onde cada relatorio opera. `skills/sync/SKILL.md` ganhou linha `Schema:` no header citando o schema; secao `--all-tracks` ganhou referencia explicita ao `Cross-Track Summary`. Read-only sobre Brain canonico — relatorio fica em `operational/` (fora do grafo), nao gera edges, nao e ancorado por outros artefatos.

- **L4 — `quality_thresholds` configuraveis em `metadata.yaml`.** Os thresholds canonicos do Anchor Resolution Protocol (Secao 14.7) — `consecutive_stale_runs.{high:3,critical:6}`, `total_stale_episodes.high:5`, `consecutive_broken_runs.critical:2` — eram fixos no codigo dos consumidores. Projetos com cadencia diferente do default (Brain ativo em sprint quinzenal vs daily) sofriam: se thresholds eram baixos, geravam criticals espurios em projetos de evolucao lenta; se altos, mascaravam drift real em projetos de iteracao rapida. Em v0.13.0+, novo bloco opcional `metadata.yaml#quality_thresholds` permite override por subcampo. `templates/brain/metadata.yaml` ganhou bloco com defaults documentados. `schemas/project/metadata-schema.md` ganhou consumidores listados (`gap-radar`, `wave-reviewer`, `spec-reviewer`, `brain-trend`) e regra #17 com validacao (`high < critical` por subcampo, override granular suportado). Agentes consumidores (`gap-radar`, `wave-reviewer`, `spec-reviewer`) ganharam nota explicita: quando bloco presente, sobrescrevem canonicos; cada finding cita `evidence.thresholds_source: canonical | metadata_override` para auditoria. Sem breaking change — bloco ausente preserva comportamento anterior (canonicos).

### Notes

- L1 (frontmatter `id:` em templates faltantes) foi falso-positivo apos verificacao detalhada: todos os templates em `templates/brain/` ja tinham `id:` no frontmatter — correcao foi feita em waves anteriores. Marcado como completo sem alteracoes.
- Sem breaking changes. Projetos existentes se beneficiam imediatamente: `/sync` produz relatorio com schema estavel; thresholds podem ser tunados sem fork do plugin.
- Foresight residual da auditoria de v0.12.5 (sub-design-systems por client) escopo de v0.14.0.

## [0.12.5] - 2026-04-28

### Fixed

- **M3 — hook `brain_reverse_link_hook.py` tolera layout custom de Brain.** Antes, o hook so detectava artefatos sob diretorios casando `<slug>-brain/`. Projetos com Brain renomeado (ex.: monorepo onde a pasta segue convencao propria) ficavam silenciosamente sem reverse-link. Em v0.12.5+, quando o regex canonico falha, o hook procura `metadata.yaml` em ate 6 niveis de ancestrais e valida que contenha `project_slug:` — confirmando ser um Brain do plugin. Se confirmado, processa o path normalmente e emite, **uma unica vez por sessao**, um warning via `additionalContext` recomendando renomear a pasta para o padrao canonico (compatibilidade com skills que ainda usam o regex para autodescobrir o Brain). Estado persistido em `/tmp/dimmy-dev-hook-{session_id}.json#_warned_custom_layout`. Nao bloqueia: prossegue com debounce/flush normal. Resolve a ponta-solta apontada na auditoria de v0.12.4.

- **L2 — `spec-reviewer` valida coerencia interna do `branch-manifest.md#intent` antes de scan semantico.** Antes, branch com `intent` formalmente preenchido mas semanticamente vazio passava o gate de "intent declarado" e o reviewer prosseguia com scan onde `branch_intent_drift` nao podia ser avaliado de forma significativa. Em v0.12.5+, o passo 3 (pre-requisitos) executa cinco validacoes de coerencia e emite finding `branch_intent_drift / malformed_intent` (severidade `critical`) quando: (1) `purpose: replace` com `out_of_scope: []` vazio; (2) `purpose: correct_propagated` sem invalidacao em `canonical_divergences.adr_invalidations[]`; (3) `scope_statement` ausente, vazio ou < 30 caracteres; (4) item de `out_of_scope[]` aparece textualmente em `scope_statement`; (5) `purpose: adjust` com `adr_invalidations[]` populado. Findings de `malformed_intent` interrompem o restante do scan (5.1-5.6 sao pulados); apresentar relatorio so com esses findings + acao corretiva ("corrija `branch-manifest.md#intent` e re-execute `/spec-review`"). Override segue protocolo `OVERRIDE: <justificativa>` — se aceito, scan completo prossegue. Resolve gap apontado na auditoria de v0.12.4 sobre intent malformado. `schemas/quality/spec-review-schema.md` ganhou sub-secao `malformed_intent` documentando os cinco gatilhos.

### Notes

- M2 da auditoria foi falso-positivo apos verificacao detalhada: `evolving-router` ja populava `tracks.branches[<slug>]` integral (passo 7 da secao 1.5, linhas 133-151) e a skill `/track` ja inicializa registro on-demand (passo 4.1.1) para branches pre-existentes. Nada a corrigir.
- Sem breaking changes. Patch de pontas operacionais cirurgicas — projetos existentes se beneficiam imediatamente.

## [0.12.4] - 2026-04-28

### Fixed

- **G1 — `_core/ARCHITECTURAL_PLAYBOOK.md` reconstruido cobrindo v0.9.0–v0.12.3.** Header bumpado para 0.12.4. Adicionada §0 com contrato Playbook ↔ Briefing (Playbook = verdade tecnica granular, peso integral em self-improve; Briefing = narrativa-mestre agnostica, peso zero em self-improve mas sempre atualizada quando narrativa muda). Tabela de skills (§6) atualizada para 34 com `/spec-review`, `/brain-query`, `/brain-graph-export`, `/brain-trend`. §5.1 (`brain-map`) expandida com identidade semantica via `node_id` (Tier 3 v0.11.0 R8), edges de invariante e SLO (Tier 2 v0.10.0), `stale_history` e thresholds canonicos (v0.9.0 R4), skills produtoras graph-first (v0.9.0 R2), hook PostToolUse refinado v0.12.4 (debounce + flush). Novas §5.1.1 (`brain-query`), §5.1.2 (`brain-graph-export`), §5.1.3 (`brain-trend`). Nova §8.8 com contrato graph-first explicito (R1–R10 distribuidos por Tier 1/2/3). §4.1 enriquecida com 7 categorias de Wave Review (incluindo `dag_drift_from_canonical` e `canonical_adr_invalidation_check`) e bloco `Progresso da pipeline por track` reforcado para v0.12.4 (popular integral via template no `/init` + warning detectivo em `/track switch`). §5.6 (`project-init`) expandida com passos v0.12.4 (`tracks.trunk` integral via template, `branches/.gitkeep` esparsos, `_graph/history/.gitkeep`, snapshot inicial idempotente). Tree §2 atualizada com hooks v0.12.4 e schemas `_graph` Tier 2/3.

- **G2 — `_core/PLUGIN_BRIEFING.md` reescrito como narrativa-mestre agnostica (~480 linhas).** Zero nomes de skills/agentes/rotas tecnicas. Absorve os 14 Princípios Inviolaveis em paragrafos narrativos. Camada de qualidade descrita em narrativa (revisao pos-onda, revisao pos-spec, validacao funcional). Tipologia de capacidades (write-enabled, read-only revisores, mutador canonico, inicializador canonico) em tabela narrativa. Per-track progress, pista paralela esparsa, grafo materializado e seus tres uso read-only (consulta estruturada, exportacao visual, analise temporal) descritos como narrativa do funcionamento, nao como documentacao tecnica. Nota contratual no topo explicita: briefing tem peso zero em self-improve mas sempre atualiza com mudanca narrativa macro do plugin. Limitacoes Operacionais Conhecidas adicionadas (single-session, leitura fria, cleanup). Resolve foresight #2 (briefing como narrativa-mestre, nao mapa tecnico).

- **G3 — `/init` e `project-init` populam `tracks.trunk` integral + criam `branches/.gitkeep` esparsos.** `agents/transversal/project-init.md` atualizado para criar `briefing/branches/.gitkeep`, `modeling/branches/.gitkeep`, `gates/branches/.gitkeep`, `reviews/branches/.gitkeep`, `sdd/branches/.gitkeep`, `specs/branches/.gitkeep` desde a inicializacao. `metadata.yaml` populado integralmente via `templates/brain/metadata.yaml` com `active_track={type:trunk,...}` + `tracks.trunk={current_phase:briefing, current_wave:null, waves_completed:[], dag_completed:[], gates_completed:{architecture:null, stack:null}, phase_2_completed:false, sdd_progress:{deliveries_spec:0, deliveries_planned:0, deliveries_implemented:0}, last_activity_at:<agora>}` + `tracks.branches:{}`. `skills/init/SKILL.md` reescrita explicitando os passos. Antes, projetos recem-criados disparavam auto-migracao falso-positiva no primeiro `/status` ou `/track`; e pastas de branch so nasciam quando `evolving-router` criasse a primeira branch — quebrando a promessa do Princípio 11 (pista paralela esparsa pre-existente).

- **G4 — `/sync` reescrito de placeholder de 32 linhas para implementacao substancial.** `skills/sync/SKILL.md` ganhou allowed-tools `Edit/Write/Bash` e 9 passos: (1) resolver contexto do projeto via `metadata.yaml`; (2) resolver `active_track` (read-only — nao auto-migra); (3) interpretar argumento (`full` | area | `--all-tracks`); (4) snapshot freshness gate via `/brain-map check` (oferece rebuild|warning|cancel); (5) carregar grafo uma unica vez (`_graph/edges.yaml` + `_graph/index.yaml`) com filtro de track; (6) acionar `gap-radar` com snapshot pre-carregado e contexto de track (corrige drift conhecido onde `/sync` em projeto multi-track produzia relatorio cruzando trunk e branch — gap-radar lia ambos sem filtro); (7) apresentar relatorio agrupado por severidade; (8) gravar relatorio em `{brain}/operational/reports/sync-{run_id}.md` (pasta operacional — fora do grafo); (9) nao corrigir automaticamente. Modo `--all-tracks` itera trunk + cada branch ativa em sub-relatorios consolidados. Read-only sobre Brain canonico, write-enabled apenas sobre relatorio operacional. Resolve foresight #3 (drift Brain↔App passava silencioso ate PR-review).

- **G5 — `templates/brain/branch-gate-mode.md` ganhou `id:` no frontmatter.** Formato: `id: "gate-{architecture|stack}-mode-{branch-slug}"`. ADRs `_mode.md` em `gates/branches/{slug}/{architecture|stack}/_mode.md` agora resolvem `node_id` (Tier 3), restaurando rename detection, queries semanticas (`/brain-query consumers-of`) e edges com `from_node_id`/`to_node_id` para esses ADRs especificos.

- **G6 — Hook `brain_reverse_link_hook.py` com debounce + flush em SessionEnd.** Reescrito com janela de debounce de 30 segundos por path, agrupamento por sessao, e batch threshold de 8 paths (early-flush quando atingido). `SessionEnd` registra hook adicional que faz flush consolidado final cobrindo todos os paths agregados. Estado da sessao persistido em `/tmp/dimmy-dev-hook-{session_id}.json` (cada invocacao do hook e processo Python novo — sem estado em memoria). `hooks/hooks.json` atualizado com handler `SessionEnd`. Antes, uma onda de modelagem (5 lentes × N edits) injetava N×instrucoes identicas pedindo `/brain-map reverse-link-only`; agora basta uma instrucao consolidada por sessao. Resolve foresight #4 (hook ruidoso podia levar usuario a desabilitar).

- **G7 — `/track switch` emite warning detectivo nao-bloqueante.** Antes do switch, `skills/track/SKILL.md` agora escaneia `tasks/` em busca de `status: in_progress` e procura wave-reviews/spec-reviews pendentes. Se houver, apresenta lista detalhada com risco (ancoras stale silenciosamente, perda de contexto) e pede confirmacao. Se usuario confirma, registra `pending_at_switch_out` em `tracks[<atual>]` antes de mudar a track. Briefing ja indicava limitacao single-session — agora ha o warning detectivo correspondente.

- **G8 — `/storybook` com snapshot freshness gate + back-link automatico.** `skills/storybook/SKILL.md` reescrita com 9 passos: resolver contexto, resolver `active_track`, freshness gate via `/brain-map check`, verificar pre-requisito de stack (Storybook na Lente 7), interpretar argumento, ler modelagem da Lente 7 graph-first, gerar story file com header `brain_anchor` apontando para `modeling/wave-5/lens-07-components.md#<componente>`, invocar `/brain-map reverse-link-only --target <story-path>` apos gerar (back-link como consumer), confirmar ao usuario. Antes, stories nasciam orfas no grafo e podiam ser geradas sobre modelagem com stale edges. Fecha a promessa "bidirecionalidade Brain ↔ Storybook ↔ Codigo".

### Notes

- Auditoria estrutural pos-v0.12.3 fechou 8 gaps mapeados (G1-G8) + 4 foresight risks. Nada exigiu expansao arquitetural — apenas fechamento de pontas operacionais e republicacao da verdade canonica.
- Decisao do usuario sobre G2: briefing-mestre absorve narrativa do plugin de forma agnostica, sem nomes tecnicos. Decisao sobre G1: Playbook reconstruido em release de patch (0.12.4) por ser auditoria estrutural sem expansao de superficie.
- Sem breaking changes. Projetos existentes se beneficiam imediatamente: hook deixa de poluir `additionalContext`, `/sync` passa a detectar drift real, `/init` para de disparar auto-migracao falso-positiva, `/storybook` deixa de produzir stories orfas no grafo.
- Contagem de skills consolidada: 34 (era 29 no Playbook desatualizado, ja era 34 em README/GUIDE — sintoma G1 fechado).

## [0.12.3] - 2026-04-28

### Fixed

- **#1 — Agentes de lente (31) agora atualizam `tracks[]` diretamente (gap critico B.1):** todos os 31 agentes de lente (`lens-01` a `lens-31`, ondas 0-8) ganharam novo **passo 7 — Atualizar progresso da track ativa em `metadata.yaml#tracks`** logo apos o passo de gravacao. Cada agente atualiza `current_phase: modeling`, `current_wave: N` e — quando e a ultima lente da onda, verificando via Glob se as demais existem — adiciona `N` em `waves_completed[]`, alem de `last_activity_at`. Inclui auto-migracao de metadata legado (regra 7 do schema). Antes, se o usuario acionasse um agente de lente diretamente (via prompt natural ou `whenToUse`), `tracks` nunca era atualizado — apenas a skill `/model` o atualizava. Isso causava `/status` com progresso zerado, bloqueios falso-positivos em `/gate-arch`, `/gate-stack`, `/dag` e `/wave-review` (todos leem `tracks[]` para verificar pre-requisitos), e potencial loop de re-modelagem. Agentes de Fase 2 (`phase-2-orchestrator`) e lentes de Fase 2 nao sao afetados pois ja tinham o padrao correto via `/phase2` skill.

- **#2 — Skills `/feature` e `/fix` avisam sobre mutacao automatica de `active_track`:** ao acionar `evolving-router`, se uma branch for criada, `metadata.yaml#active_track` muda automaticamente sem que o usuario invoque `/track`. Ambas as skills agora explicitam esse comportamento antes do human-gate de criacao de branch, preparando o usuario para a mudanca de contexto.

- **#3 — `briefing-ingest` verifica congelamento do trunk em projetos legados:** a verificacao de trunk congelado agora inclui criterios de fallback para projetos pre-0.12.0: presenca de ADRs em `gates/architecture/` ou `gates/stack/`, e presenca de arquivos de modelagem em `modeling/wave-0/`. Antes, a verificacao dependia exclusivamente de `tracks.trunk.current_phase`, que pode nao estar presente em projetos legados durante a auto-migracao, criando janela onde briefing-ingest podia ingestar em trunk congelado.

### Notes

- Sem breaking changes. Agentes de lente existentes continuam funcionando — o novo passo 7 e aditivo. Projetos em andamento se beneficiam imediatamente na proxima invocacao de qualquer lente.
- A correcao do gap #1 torna redundante (mas nao errada) a atualizacao de `tracks` pela skill `/model` — agora tanto o agente quanto a skill atualizam, mas a operacao e idempotente (sem duplicar valores em `waves_completed[]`).

## [0.12.2] - 2026-04-28

### Fixed

- **#1 — Exemplo concreto de `canonical_adr_invalidated:` no template de ADR:** `templates/brain/adr.md` ganha comentario com exemplo preenchido (`canonical_adr_invalidated: "gates/architecture/adr-001-monolito-modular.md"`) e nota explicando que o brain-map usa esse campo para emitir edge `invalidates` automaticamente, com fallback documentado via `manual_edges[]`. Antes, agentes criando revision-ADR em branch (modo `reopen`) nao tinham referencia visual do formato esperado.
- **#2 — Override de `critical` em `/spec-review` e `/wave-review` requer resposta explicita:** ambas as skills ganham secao "Override de Critical" com protocolo textual: usuario deve digitar `OVERRIDE: <justificativa>` explicitamente; resposta vaga mantem o bloqueio; justificativa gravada em `override_log[]` no relatorio. Antes, o override era mencionado nas Notas mas sem friction suficiente — usuario podia ignorar `critical` sem registrar justificativa.
- **#3 — Validacao pre-escrita de cross-branch em `sdd-slice`:** agente `sdd-slice` ganha verificacao obrigatoria antes de gravar qualquer `anchor_refs[].path` ou `sources[]` quando a track ativa e branch: valida que nenhuma ancora aponta para `branches/{outro-slug}`. Se detectar cross-branch, para com erro descritivo antes de gravar — previne snapshot invalido no brain-map que antes so era detectado pos-hoc.

### Notes

- Sem breaking changes. Corriges de ponta solta operacional identificadas em auditoria e2e de 2026-04-28.

## [0.12.1] - 2026-04-28

### Fixed

- **#1 — Per-track progress propagado para 6 skills/agentes faltantes:** `/spec`, `/plan`, `/task`, `/implement`, `/phase2` e agentes `sdd-slice`, `sdd-planner`, `impl-orchestrator`, `phase-2-orchestrator` agora escrevem em `tracks[<active>].sdd_progress.*` / `tracks[<active>].phase_2_completed` conforme o padrão estabelecido em v0.12.0 para `/model`, `/gate-arch`, `/gate-stack`, `/dag`. Antes, essas 6 skills/agentes nao atualizavam `tracks`, deixando `/status` com progresso falso (SDD e Fase 2 sempre zerados mesmo apos trabalho real). Skills de SDD tambem transitam `current_phase` para `sdd` ou `implementing` conforme a fase que avancam.
- **#2 — `_graph/index.yaml` inicial criado com todos os campos canonicos:** `project-init` agora inclui `node_index: {}`, `forward_index: {}`, `auto_migrated_anchors: []` e `node_renames: []` no `_graph/index.yaml` gerado na inicializacao. Antes, esses 4 campos obrigatorios do schema v0.11.0 (`graph-snapshot-schema.md` regras R8) estavam ausentes, causando falha em `/brain-query node <id>` e em `impl-executor` ao ler `forward_index` em projetos zerados.
- **#3 — `phase_2_completed` em branch transita de `inherited` para `false`/`true`:** `phase-2-orchestrator` e `/phase2` agora escritam corretamente `tracks.branches[<slug>].phase_2_completed: false` ao iniciar o primeiro delta de Fase 2 em branch, e `true` ao concluir as 14 lentes. Antes, o valor permanecia `inherited` indefinidamente em branches, bloqueando a pre-condicao de `/dag 8` mesmo apos Fase 2 concluida.
- **#4 — `project-init` invoca `/brain-map rebuild` inicial e garante `run_id` concreto:** novo passo 8 do `project-init` aciona `/brain-map rebuild` apos criar todos os artefatos, substituindo o `run_id` literal `"init-{ISO-8601}"` por valor ULID/UUID concreto. Adiciona aviso em passo 7 alertando que agentes devem substituir o placeholder `{ISO-8601}` antes de gravar — nunca persistir o literal. Elimina falha em `impl-executor` ao comparar `run_id` com `previous_run_id`.
- **#5 — Contagem de templates corrigida de 15 para 16** em `README.md` e `GUIDE.md`. `templates/` contem 15 arquivos `.md` + 1 arquivo `.yaml` (`metadata.yaml`) = 16 templates. GUIDE.md inclui `metadata.yaml` na descricao.
- **#6 — Mensagem de abort de `briefing-ingest` em modo branch melhorada:** quando `tracks.branches[<branch-slug>]` esta ausente, a mensagem agora explica a causa provavel (branch criada manualmente ou `evolving-router` falhou silenciosamente), a acao corretiva exata (`/track <branch-slug>`), e a razao tecnica (regra 9 do schema). Antes, a instrucao era generica demais para diagnosticar casos de migracao.

### Added

- **plugin.json enriquecido (finding #8):** adicionados campos `keywords`, `repository`, `license`, `homepage` ao manifesto `.claude-plugin/plugin.json`. Melhora descoberta e identificacao do plugin em marketplaces.
- **Politica de cleanup de branches em `/track` (Foresight #1):** nova secao "Politica de Cleanup de Branches" em `skills/track/SKILL.md` documenta: criterio para marcar branch como `merged: true` ou `archived: true`, aviso quando mais de 10 entradas merged acumulam, e argumento especial `/track --cleanup` (lista entradas mergeadas/arquivadas, confirma com human-gate, remove do mapa sem apagar filesystem).
- **Limitacao de leitura de ancora fria documentada (Foresight #2):** nova Secao 15 em `_core/ANCHOR_RESOLUTION_PROTOCOL.md` documenta o caso nao coberto pelo hook PostToolUse (agente que le ancora sem editar consumidor), a mitigacao disponivel (invocar `/brain-map check` ao iniciar sessao), e quando skills ja fazem isso automaticamente (gate de snapshot freshness em `/plan`, `/task`, `/implement`).
- **Limitacao de concorrencia multi-sessao documentada (Foresight #3):** `schemas/project/metadata-schema.md` ganha secao "Limitacoes Operacionais Conhecidas" e `_core/PLUGIN_BRIEFING.md` ganha secao "Limitacoes Operacionais Conhecidas (v0.12.1+)" documentando explicitamente que o plugin assume single-session por projeto (sem lock de arquivo em `metadata.yaml`), como recuperar se corrupao ocorrer, e a recomendacao de trabalhar branches de forma sequencial. Tambem documentadas as limitacoes de ancora fria e cleanup de branches no PLUGIN_BRIEFING.

### Notes

- Sem breaking changes. Todas as correcoes sao propagacoes do padrao ja estabelecido em v0.12.0. Projetos existentes nao precisam de migracao — na proxima invocacao de `/spec`, `/plan`, `/task` ou `/implement`, o agente auto-migra `tracks` se ausente (regra 7 do schema) e escreve o progresso corretamente.
- `phase_2_completed: inherited` em branches pre-existentes sem Fase 2 iniciada permanece `inherited` — a transicao para `false` so ocorre quando o usuario efetivamente executa `/phase2` na branch. Branches que ja executaram Fase 2 antes desta versao ficam com `inherited` ate a proxima execucao de `/phase2`, que entao registra `true` corretamente.
- `/track --cleanup` e argumento novo de skill existente. Nao quebra uso existente de `/track` sem argumento ou `/track <slug>`.
- Propagacao para `_core/PLUGIN_BRIEFING.md` e `_core/ANCHOR_RESOLUTION_PROTOCOL.md` aplicada conforme regra R0.

## [0.12.0] - 2026-04-28

### Added

- **G1 — Per-track progress em `metadata.yaml#tracks`:** novo bloco canonico carrega progresso da pipeline por track (trunk + cada branch), eliminando a quebra ao operar branches em paralelo. Schema (`schemas/project/metadata-schema.md`) agora declara `tracks.trunk.{current_phase, current_wave, waves_completed[], dag_completed[], gates_completed.{architecture, stack}, phase_2_completed, sdd_progress.{deliveries_spec, deliveries_planned, deliveries_implemented}, last_activity_at}` e `tracks.branches[<slug>].{...}` analogo, com 16 regras de validacao. Gates em branches ganham estados enriquecidos: `inherited` (nao tocou — herda canonico) | `extend` (decidiu slot novo) | `reopen` (invalidou ADR canonico) | `null`; gates no trunk continuam com `passed` | `null`. `phase_2_completed` em branches aceita `inherited` | `true` | `false`. `base_track`/`base_at_run` capturam de onde a branch nasceu. Auto-migracao de metadata legado (pre-0.12.0) move qualquer `pipeline_status.*` / `current_phase` / `current_wave` / `gates_completed` / `phase_2_completed` no root para `tracks.trunk.<campo>`.
- **G3 — PostToolUse hook para reverse-link automatico:** novo `hooks/hooks.json` registra hook em `Edit|Write|MultiEdit` apontando para `hooks/brain_reverse_link_hook.py`. O script Python detecta artefatos sob `{slug}-brain/` (regex `(^|/)([a-z0-9][a-z0-9-]*)-brain(/|$)`), exclui `_graph/`, `operational/logs/` e `CLAUDE.md` raiz do brain, e aceita apenas `.md`/`.yaml`/`.yml`. Quando o predicado dispara, emite `hookSpecificOutput.additionalContext` instruindo o assistente a invocar `/brain-map reverse-link-only --target <path>` ao final do passo. Salvaguarda contra esquecimento operacional em edicoes diretas fora das skills write-enabled (que ja invocam `reverse-link-only` por contrato). Idempotente; preserva o protocolo de active_track e human-gates (apenas instrui — nao executa).
- **`/status --all-tracks`:** novo argumento da skill `/status` enumera o progresso de todas as tracks registradas em `metadata.tracks` (trunk + cada branch) num bloco unico, com phase, wave, gates e SDD por track. Sem argumento, `/status` continua reportando apenas a track ativa (`tracks[<active>]`).

### Changed

- **`schemas/project/metadata-schema.md`:** rewrite completo com bloco `tracks` per-track (regras 7, 9, 14 entre outras), exemplo end-to-end com `feat-pix` e `feat-mobile`, e lista atualizada de consumidores (`/status`, `/track`, `/model`, `/dag`, `/gate-arch`, `/gate-stack`, `/phase2`, `/spec`, `/plan`, `/task`, `/implement`, `briefing-ingest`, `evolving-router`).
- **`templates/brain/metadata.yaml`:** removeu `plugin_version: "0.8.0"` hardcoded em favor de placeholder `{plugin-version}`. Adicionou bloco `tracks` alinhado ao schema. Comentario explica populacao esparsa de `tracks.branches` via `/track` ou `evolving-router`.
- **`agents/transversal/project-init.md` (G6 + P1-P3):** Step 1 coleta campos schema-aligned (`project_slug`, `git_author`, `repositories.app/brain`) em vez dos legados (`name`, `slug`, `author`, `repository.remote`); Step 3 agora le `templates/brain/metadata.yaml` e substitui placeholders em vez de gerar YAML inline (elimina divergencia template vs codigo); Step 5 cria `briefing-consolidated.md` eagerly como copia do trunk vazio (resolve G6: agentes que liam o consolidado quebravam se branch nascesse antes do congelamento do trunk); Step 8 atualiza mensagem de confirmacao.
- **`skills/status/SKILL.md` (G1):** auto-migra `active_track` e `tracks` de metadata legado (pre-0.4.0 e pre-0.12.0); le progresso de `tracks[<active>]` em vez de campos globais; adiciona modo `--all-tracks`.
- **`skills/track/SKILL.md` (G1):** auto-migracao de `tracks`; passo 4.1.1 valida e inicializa `tracks.branches[<slug>]` a partir de inspecao do filesystem (`specs/branches/`, `sdd/branches/`, `gates/branches/`, `modeling/branches/`) para branches pre-0.12.0; modo exibicao mostra progresso da track ativa por extenso (phase, wave, gates, SDD, last_activity_at).
- **`skills/gate-arch/SKILL.md` + `skills/gate-stack/SKILL.md` (G1):** Step 10 grava em `tracks.trunk.gates_completed.{architecture|stack}: passed` ou `tracks.branches[<slug>].gates_completed.{architecture|stack}: extend|reopen` em vez de campo global.
- **`skills/model/SKILL.md` (G1):** Step 10 escreve `current_phase`, `current_wave`, `waves_completed[]` em `tracks[<active>]` em vez de campos globais.
- **`agents/briefing/briefing-ingest.md` (G1):** Step 2 corrigido para escrever `tracks.trunk.current_phase` em vez de `pipeline_status.current_phase` (campo removido em v0.12.0); Step 6 adiciona update em `tracks.trunk.last_activity_at`; aborta com mensagem clara se `tracks.branches[<slug>]` ausente em modo branch (instrui usuario a rodar `/track <slug>` para inicializar).
- **`agents/evolving/evolving-router.md` (G1):** novo Step 7 insere registro completo em `tracks.branches[<slug>]` ao criar branch (`current_phase: briefing`, `gates_completed: {architecture: inherited, stack: inherited}`, `phase_2_completed: inherited`, `base_track: trunk`, `created_at: <agora>`).
- **`_core/ACTIVE_TRACK_RESOLUTION.md` (G1):** Secao 2 documenta estrutura completa de `tracks` (trunk + branches sparsamente populado); Secao 6 dividida em 6.1 (auto-migracao de `active_track`) e 6.2 (auto-migracao de `tracks` com tabela de mapeamento de campos); Secao 12 (sumario executivo) atualizada com per-track progress.
- **`_core/PLUGIN_BRIEFING.md` (regra de propagacao R0):** novos paragrafos em "Principios Invioláveis" para active_track gating e progresso por track; nova entrada em "Gates de freshness e back-link automatico" documentando o hook PostToolUse.
- **`_core/ARCHITECTURAL_PLAYBOOK.md` (regra de propagacao R0):** estrutura de `hooks/` agora declara `hooks.json` + `brain_reverse_link_hook.py`; secao 4.1 (active_track) ganha paragrafo sobre per-track progress; secao 5.1 (brain-map) ganha paragrafo sobre o hook PostToolUse; descricao do briefing consolidado atualizada com criacao eager em `/init`.
- **`README.md` + `GUIDE.md` + `CLAUDE.md`:** contagem de skills atualizada (33 -> 34 no README; 31 -> 34 no GUIDE), pasta `hooks/` agora documentada na arvore (era "reservado") com `hooks.json` + `brain_reverse_link_hook.py`.

### Notes

- Sem breaking changes para projetos novos. Auto-migracao em projetos legados (pre-0.4.0 quanto a `active_track`, pre-0.12.0 quanto a `tracks`) ocorre transparentemente na primeira invocacao de `/status` ou `/track`.
- Branches criadas em versoes pre-0.12.0 sem registro em `tracks.branches[<slug>]` sao inicializadas a partir do filesystem por `/track` (passo 4.1.1) ou pela proxima invocacao de skill que tente escrever em `tracks.branches[<slug>]`.
- O hook PostToolUse e nao-bloqueante: payload invalido ou erro de IO no script causam saida silenciosa (return 0). Nunca quebra o fluxo do agente.
- Propagacao para `_core/PLUGIN_BRIEFING.md` e `_core/ARCHITECTURAL_PLAYBOOK.md` aplicada conforme regra de v0.8.0 (R0).

## [0.11.1] - 2026-04-28

### Fixed

- **Auditoria pos-release v0.11.0 (consistencia discurso<->codigo):** corrigida contagem de query-types de `/brain-query` em `CLAUDE.md`, `README.md`, `CHANGELOG.md` (entrada da v0.11.0) e `_core/PLUGIN_BRIEFING.md`. A skill expoe 15 query-types canonicos (13 da v0.10.0 + `node` + `renames` adicionados na v0.11.0); o discurso citava "14". Patch sem mudanca de comportamento.

## [0.11.0] - 2026-04-27

### Added

- **R8 — `node_id` semantico nos artefatos:** todo artefato com `id:` no frontmatter ganha identidade estavel `{phase}:{frontmatter.id}` (ex.: `modeling:lens-04-domain`, `sdd:slice-checkout`, `gates-architecture:adr-007`). `brain-map` resolve `node_id` para o artefato em cada run e persiste em `index.yaml#node_index[<node-id>] = { current_path, previous_paths[], track, branch_slug, last_seen_run_id }`. Renomeacoes/movimentos sao detectados automaticamente: mesmo `node_id` em path diferente registra `node_renames[]` no run, anexa o path antigo a `previous_paths[]`, e ancoras em outros artefatos apontando para `previous_paths[]` sao auto-migradas (registro em `auto_migrated_anchors[]`). Hash do edge passa a usar `node_id` quando ambas as pontas (`from`/`to`) sao resolviveis — edge sobrevive a renomeacoes; fallback path-based mantido para artefatos sem `id:`. Schema do edge ganha campos `from_node_id`/`to_node_id` (opcionais, nullable). `_core/ANCHOR_RESOLUTION_PROTOCOL.md` ganha Secao 1.0 (canonica) explicando formato, motivacao e quando usar. `/brain-query` ganha query-types `node <node-id>` e `renames`.
- **R9 — skill `/brain-graph-export` (Graphviz DOT + Mermaid):** nova skill em `skills/brain-graph-export/SKILL.md` projeta o snapshot de `_graph/edges.yaml` para formato visualizavel. Dois formatos suportados: `dot` (`.dot`, renderizar com `dot -Tsvg`) e `mermaid` (`.mmd`, renderizar com `mmdc` ou colar em editor markdown). Filtros combinaveis (AND): `--phase=<phase>`, `--edge-type=<t1,t2>`, `--track=<trunk|branch>`, `--branch=<slug>`, `--root=<node-id> --depth=<N>` (BFS centrada em node-raiz), `--status=<s1,s2>`, `--include-orphans`, `--output=<path>`. Saida agrupada por fase em subgrafos (`subgraph cluster_<phase>` em DOT, `subgraph <phase>` em Mermaid). Cor por status: verde valid, amarelo stale, vermelho broken. Estilo de linha por `discovery_kind`: solido para frontmatter/anchor_refs, tracejado para manual/inline_link, ponto-traco para revision_adr. Read-only sobre o Brain — escreve apenas em `{slug}-brain/_graph/exports/`. Header de cada export carrega `run_id` consultado e filtros aplicados para auditoria.
- **R10 — skill `/brain-trend` (analise temporal de tendencia):** nova skill em `skills/brain-trend/SKILL.md` produz relatorio longitudinal do grafo combinando dois sinais: (1) contadores cumulativos persistentes de `metadata.stale_history` por edge (introduzidos em v0.8.2 — `total_stale_episodes`, `consecutive_stale_runs`, `consecutive_broken_runs`, `last_resolved_at`, etc.), (2) snapshots historicos em `_graph/history/edges-{run_id}.yaml` (ate 10 ultimos). Computa: tendencia agregada (serie de `edges_total`/`broken`/`stale` por run, velocidade de drift media, aceleracao = ultimo delta vs media, velocidade de resolucao); top edges cronicos por `total_stale_episodes`/`consecutive_stale_runs`/`consecutive_broken_runs` com severidade derivada dos thresholds canonicos de `_core/ANCHOR_RESOLUTION_PROTOCOL.md` Secao 14.7; hot-spots por fase (densidade de drift = drifted/total na fase); hot-spots por `node_id` (top nodes mais problematicos via `node_index` da R8); drift novos no run mais recente; drift resolvidos (opcional via `--include-resolved`); tendencia de discovery `revision_adr` (R3/v0.9.0); renomeacoes do periodo (R8). Filtros: `--last=<N>` (clamp [1,10]), `--phase`, `--top`, `--severity`, `--output`, `--include-resolved`. Read-only — relatorio vai para stdout e/ou `{slug}-brain/operational/reports/trend-{run_id}.md`. Cita `run_ids` consultados para auditoria.

### Changed

- `schemas/_graph/edge-schema.md`: campos `from_node_id` e `to_node_id` adicionados ao schema do edge (opcionais, nullable). Regra 4 (id deterministico) atualizada para priorizar hash baseado em `node_id` quando ambas as pontas sao resolviveis (`{from_node_id}|{to_node_id}|{type}|{source_section}`); fallback ao hash path-based quando uma das pontas nao tem `node_id`.
- `schemas/_graph/graph-snapshot-schema.md`: `node_index` adicionado como bloco proprio antes de `forward_index`. `node_renames[]` adicionado para rastrear renomeacoes detectadas no run; `auto_migrated_anchors[]` para rastrear ancoras de outros artefatos que apontavam para `previous_paths[]` e foram resolvidas via `node_index`.
- `agents/transversal/brain-map.md`: Secao 4.5 nova ("Resolver `node_id` semantico") detalha 5 sub-passos (identificar fase, ler frontmatter id, compor `phase:id`, detectar rename comparando com snapshot anterior, persistir `node_index`). Secao 5 atualizada para computar id de edge com prioridade semantica. Step 11 (derivar `index.yaml`) inclui `node_index`, `auto_migrated_anchors[]`, `node_renames[]`. Step 16 (relatorio do run) inclui totais de "Nodes semanticos (v0.11.0+)".
- `_core/ANCHOR_RESOLUTION_PROTOCOL.md`: nova Secao 1.0 ("Node-id semantico (v0.11.0+)") antes de 1.1. Define formato canonico, motivacao (resiliencia a renomeacoes), quando usar `node_id` vs path-anchor. Demais secoes inalteradas.
- `skills/brain-query/SKILL.md`: dois query-types novos — `node <node-id>` (resolve para `current_path` + `previous_paths[]` + track + last_seen_run_id) e `renames` (lista de `node_renames[]` do run mais recente). Total de 15 query-types canonicos (os 13 originais da v0.10.0 + `node` + `renames`).

### Notes

- v0.11.0 fecha **Tier 3** (e ultima frente) da auditoria de eficiencia da navegacao do grafo. Tiers 1 (v0.9.0) e 2 (v0.10.0) ja em producao.
- Sem breaking changes em schemas publicos. `node_id` e identidade adicional, nao substitui path-anchor — todas as `manual_edges[]` e `anchor_refs[]` existentes continuam validas. Quando ambas as pontas tem `id:`, o edge automaticamente ganha `from_node_id`/`to_node_id` no proximo rebuild.
- Comportamento downstream: `/brain-map rebuild` apos esta release re-indexa o grafo com `node_index` populado; ancoras existentes nao precisam ser alteradas. Renomeacoes futuras sao detectadas automaticamente — basta mudar o path do arquivo (manter o `id:` no frontmatter) e o proximo rebuild registra `node_renames[]` + auto-migra ancoras consumidoras.
- Skills `/brain-graph-export` e `/brain-trend` sao read-only; podem ser invocadas a qualquer momento sem afetar estado do Brain. Pasta `{slug}-brain/_graph/exports/` (gerada pelo export) e `{slug}-brain/operational/reports/` (opcionalmente usada pelo trend) podem ser limpas com seguranca.
- Propagacao para `_core/PLUGIN_BRIEFING.md` aplicada conforme regra de v0.8.0 (R0).

## [0.10.0] - 2026-04-27

### Added

- **R5 — edges para invariants e SLOs (fecha C2):** `slice-spec-schema.md` e `delivery-cut-schema.md` ganham as familias `invariant_refs[]` e `slo_refs[]` no bloco `anchor_refs`, mapeadas para os novos `EdgeType` `invariant_ref` e `slo_ref` do catalogo canonico (`schemas/_graph/edge-schema.md`). `brain-map` ganha Secao 4.2.1: cada `task.spec_anchors.invariants[]`/`slos[]`/`bdd_scenarios[]` (ids) e materializado automaticamente como edge `covers` (task -> `slice-spec#invariant|slo|scenario-{id}`) com reverso `tested_by` (slice-spec -> task). Permite consultar via grafo "qual task cobre invariante INV-12?" — antes era busca textual em todas as tasks. Catalogo de discovery em `ANCHOR_RESOLUTION_PROTOCOL.md` Secao 1.3 atualizado com as duas novas familias e a derivacao automatica de `covers`/`tested_by` a partir de `task.spec_anchors`.
- **R6 — frontmatter de grafo em substrate, bug-log e CLAUDE.md de subpasta (fecha F1, F2, F3):** `substrate-schema.md` torna `sources[]` espelhamento 1:1 obrigatorio de `prerequisites[]` (regra 1 reforcada — sem espelhamento, edges `derived_from` lente/gate -> substrate ficam orfaos). `bug-log-schema.md` torna `manual_edges[]` obrigatorio para toda entrada com `brain_impact.brain_update_needed: true` (regra de validacao 7 nova) — sem isso o impacto do bug fica orfão no grafo; `evolving-bugfix.md` passo 7 atualizado para emitir `manual_edges` sincronizado. `claude-md-schema.md` torna `manual_edges[]` espelhamento de `brain_pointers[]` (regra de validacao 6 nova); `claude-md-generator.md` passo 6 emite frontmatter de grafo com `manual_edges` 1:1 com cada apontamento. Tres pontos cegos do grafo viram nos integrados.
- **R7 — skill `/brain-query` (fecha G1):** nova skill em `skills/brain-query/SKILL.md` traduz consultas estruturadas em leituras O(grep) sobre `_graph/index.yaml`. 12 query-types canonicos: `consumers`, `sources`, `broken`, `stale [min-runs]`, `orphans`, `invalidates <adr>`, `invalidations`, `tested-by <path>`, `covers <task-id>`, `shadowed`, `by-type <edge-type>`, `chronic-drift [min-episodes]`, `derived-from`. Read-only — nunca muta o Brain. Cita `generator_run_id` em todo relatorio. Emite warning `snapshot_potentially_stale` se algum artefato e mais novo que o snapshot, sugerindo `/brain-map check`. Fecha o ciclo: produtores graph-first (R2 v0.9.0) escrevem o grafo, consumidores graph-first (revisores) leem o grafo, e agora usuarios consultam o grafo diretamente sem reabrir artefatos.

### Notes

- v0.10.0 fecha Tier 2 da auditoria de eficiencia da navegacao do grafo. Tier 3 (R8 node_id semantico, R9 export Graphviz/Mermaid, R10 analise temporal de tendencia) fica no roadmap.
- Sem breaking changes em schemas publicos. Adicoes sao aditivas: novos `EdgeType` (`invariant_ref`, `slo_ref`) extendem o catalogo; novas familias `*_refs[]` extendem `anchor_refs` em slice/delivery; `manual_edges[]` ja existia em todos os schemas tocados, regras de validacao apenas tornam obrigatorios casos antes opcionais. `/brain-query` e nova skill, nao substitui nada.
- Comportamento downstream: relatorios de brain-map ficam mais densos (mais edges materializados via `covers`/`tested_by`); revisores podem detectar tasks orfaos (specs com invariantes/SLOs sem `tested_by`) imediatamente; `chronic-drift` query expoe drift cronico globalmente para qualquer agente/usuario.
- Propagacao para `_core/PLUGIN_BRIEFING.md` aplicada conforme regra de v0.8.0 (R0).

## [0.9.0] - 2026-04-27

### Added

- **R1 — auto-invocacao de `/brain-map reverse-link-only` em skills produtoras:** as skills `gate-arch`, `gate-stack`, `phase2` e `init` agora disparam o modo `reverse-link-only` do `brain-map` automaticamente apos producao de novos artefatos (ADRs do gate, deltas de Fase 2, scaffold inicial). Garante que `consumers[]` reverso fica atualizado sem o usuario precisar invocar `/brain-map` manualmente — o grafo e o consumer reverso ficam consistentes em tempo proximo de real.
- **R2 — produtores graph-first (passo 0 de toda lente, gate, orquestrador):** os 30 agentes de lente (Ondas 0-8), `phase-2-orchestrator`, `decision-axes-gate`, `claude-md-generator`, `evolving-feature`, `evolving-bugfix` e `sdd-substrate` agora consomem `_graph/edges.yaml` + `_graph/index.yaml` UMA UNICA VEZ no passo 0 do fluxo (antes de briefing/predecessoras/DAG). Queries primarias canonicas: `reverse_index[lens-NN]` para descobrir consumers downstream (guarda-corpo de nomenclatura), `brokenness_index.broken[]` apontando para a lente (sinaliza ancoras orfas), `canonical_divergences_index.shadowed_in_branch[]` em modo branch (campos sombreados pelo trunk). Cada agente declara `evidence.graph_snapshot.run_id` no output. Elimina navegacao artefato-por-artefato em runtime e introduz reverse-link awareness desde o ato de modelar.
- **R3 — EdgeType `invalidates` parseavel automaticamente de revision-ADR:** novo `discovery_kind: revision_adr` no `brain-map`. Quando ADR de branch tem `branch_mode: reopen` e `canonical_adr_invalidated: <path>`, o brain-map emite edge tipado `invalidates` (`from=revision-ADR`, `to=ADR canonico`) sem precisar de `manual_edges[]` redundante. Edge fica disponivel em `index.yaml#edges_by_type.invalidates` para consumo direto pelo `wave-reviewer` (categoria `canonical_adr_invalidation_check`) e `spec-reviewer` (categoria `canonical_divergences`) via `reverse_index[ADR-invalidado]` — substitui varredura artefato-por-artefato pela leitura tipada do snapshot. Schema `edge-schema.md` e protocolo `ANCHOR_RESOLUTION_PROTOCOL.md` Secao 1.3 documentam o novo discovery_kind.
- **R4 — escalada de severidade derivada de `stale_history`:** `gap-radar`, `wave-reviewer` e `spec-reviewer` agora aplicam thresholds canonicos sobre `metadata.stale_history` (campo persistente por edge introduzido em v0.8.2): `consecutive_stale_runs >= 3` escala finding `medium` -> `high`; `>= 6` para `critical`; `total_stale_episodes >= 5` para `high`; ambos = `critical`; `consecutive_broken_runs >= 2` para `critical`. Permite distinguir drift recente (1 run) de drift cronico (varios runs sem ser tocado) e escalar prioridade automaticamente. Thresholds canonicos vivem em `_core/ANCHOR_RESOLUTION_PROTOCOL.md` Secao 14.7 — alteracao requer atualizacao sincronizada nos tres revisores. Findings que aplicam escalada declaram `evidence.stale_history` com contadores e threshold disparado.

### Notes

- v0.9.0 e a primeira release **MINOR** apos a serie 0.8.x — fecha Tier 1 da auditoria de eficiencia da navegacao do grafo. Tiers 2 e 3 ficam no roadmap.
- Comportamento downstream: revisores ficam mais sensiveis a drift cronico (severidade pode subir mesmo sem novas transicoes); producers consultam o grafo antes de modelar (custo extra de I/O por agente, mas elimina navegacao redundante e detecta colisao de nomenclatura na origem).
- Sem breaking changes em schemas publicos. Schema do edge ja tinha `metadata.stale_history` em v0.8.2; v0.9.0 apenas adiciona consumidores. Schema do edge ganhou novo `discovery_kind: revision_adr` (extensao aditiva ao catalogo).
- Propagacao para `_core/PLUGIN_BRIEFING.md` aplicada conforme regra de v0.8.0 (R0).

## [0.8.2] - 2026-04-27

### Fixed

- **F1 — `project-init` cria `reviews/` e `specs/` no scaffold:** `agents/transversal/project-init.md` agora materializa `reviews/wave-N/`, `reviews/spec-review/` e `specs/` na inicializacao do Brain, alinhando ao Principio 11 (active track gating) que ja declarava ambas as pastas como pistas paralelas esparsas de primeira classe. Antes, projetos novos nao tinham essas pastas ate o primeiro wave-review/spec-review.
- **F2 — `templates/brain/decision-axes.md` ganha bloco `canonical_relation`:** template do DAG agora exige `canonical_relation: { type, canonical_choice, canonical_dag_path, rationale_for_relation }` para conformidade com `decision-axes-schema` em modo branch (Principio 12). Cobre `inherited`, `reopened`, `independent`.
- **F3 — `lens-output-schema` exige `_dag.md` em `sources[]`:** Regra 9 adicionada — ondas 1-8 e Phase 2 devem listar o DAG da onda como fonte. Lente sem DAG bloqueada como `dag_drift` critico pelo `wave-reviewer`. Garante que a Rota 5 esta validada formalmente.
- **F4 — `edge-schema` ganha `metadata.stale_history` persistente:** trilha de auditoria de transicoes stale/broken por edge sobrevive entre snapshots. 9 campos (first/last detection, consecutive runs, total episodes para stale e broken, last_resolved_at). `brain-map.md` Secao 11.6 documenta atualizacao deterministica nas 4 transicoes (`*->stale`, `*->broken`, `*->valid`, `valid->valid`). Complementa `index.yaml#*_transitions[]` (delta) com historico cumulativo.
- **F5 — `active_track` em `bug-log-schema` e `operational-log-schema`:** ambos os logs ganham `active_track: { type, branch_slug }` no header e por entrada, alinhando ao Principio 11. `templates/brain/bug-log.md` atualizado. Permite filtrar bugs/operacoes por branch e auditar quando uma operacao ocorreu na pista correta.
- **F6 — `decision-axes-gate` valida pre-requisitos do modo branch explicitamente:** 4 checks ABORT-on-failure adicionados ao agente: (1) `branch-manifest.md#intent` populado, (2) `branch-manifest.md#waves_with_dag[]` declara a onda corrente, (3) modo (`extend` ou `reopen`) determinavel, (4) DAG do trunk existe quando branch declara `canonical_relation: inherited|reopened`. Pre-condicoes implicitas viraram contratos validados.
- **F7 — CLAUDE.md lista `branch-gate-mode.md`, `decision-axes.md` e `local-adr.md` em `templates/brain/`:** enumeracao da estrutura de pastas alinhada aos arquivos reais do diretorio.

### Notes

- Patch sem mudanca de comportamento publico — fecha 8 lacunas detectadas em auditoria e2e (alinhamento discurso<->codigo entre `_core/`, agentes, schemas e templates).
- Findings F1-F6 envolvem mudancas estruturais em scaffold, schemas e templates; F7-F8 sao apenas documentacao (CLAUDE.md/README/GUIDE.md ja cobrem `/brain-map check` e `local-adr.md`, verificado em re-leitura).

## [0.8.1] - 2026-04-27

### Fixed

- **`project-init` cria `_graph/` na inicializacao (C1):** projetos novos agora nascem com `_graph/edges.yaml`, `_graph/index.yaml` e `_graph/history/` vazios e prontos para o `brain-map`. Antes, `_graph/` so existia apos primeiro rebuild manual, bloqueando agentes graph-first (`gap-radar`, `wave-reviewer`, `spec-reviewer`, `impl-executor`, `impl-reviewer`) em projetos recem-criados.
- **`gap-radar` consome `*_transitions[]` do snapshot (C2+M1):** `gap-radar.md` agora carrega `_graph/edges.yaml` + `_graph/index.yaml` UMA UNICA VEZ no passo 0 (pre-requisito de todo scan), declara `recent_drift_transitions` como tipo de lacuna proprio (severidade derivada do tipo de transicao: `valid->stale=medium`, `*->broken=critical`), e reporta `graph_snapshot.run_id` em cada gap derivado do snapshot. Re-resolucao manual artefato-por-artefato vira fallback, nao caminho primario.
- **4 propriedades obrigatorias canon nos schemas SDD (C3+H3):** `slice-spec-schema.md` e `delivery-cut-schema.md` agora declaram `mandatory_properties: { executable, complete, decoupled, stable }` espelhando `_core/SDD_PIPELINE.md` §3 com nomenclatura canonica. Validacao 1 atualizada em ambos para exigir os 4 nomes canonicos.
- **`active_track` em todos os schemas SDD (H2):** `slice-spec-schema.md`, `delivery-cut-schema.md`, `stochastic-spec-schema.md`, `impl-plan-schema.md` e `task-schema.md` ganharam o bloco `active_track: { type, branch_slug }` herdado da fase anterior, com `branch_ref` legado marcado como deprecated. Garante coerencia com Principio 11 (Active Track Gating) em toda a cadeia SDD.
- **`wave-reviewer` enforça `branch_intent_drift` na camada de modelagem (H1):** `wave-reviewer.md` e `wave-review-schema.md` ganharam categoria `branch_intent_drift` (severidade `critical` para `out_of_scope` e `purpose` violados; `high` para `scope_statement` contradito). Branch sem intent preenchido bloqueia operacao do reviewer. Categoria complementar a `branch_intent_drift` do `spec-reviewer`: wave-reviewer detecta na camada de modelagem (antes das specs); spec-reviewer detecta na camada de spec.

### Added

- **`templates/brain/local-adr.md` (M5):** template para local-ADRs vivendo em `sdd/plans/local-adrs/{adr-id}-{slug}.md` (trunk) ou `sdd/branches/{slug}/plans/local-adrs/{adr-id}-{slug}.md` (branch). `impl-plan-schema.md` ganhou `storage_path` em `local_adrs[]` apontando para o arquivo materializado. Permite que `brain-map` materialize edges `depends_on` para `global_adr_ref` e que `gap-radar` valide referencias.
- **`flow_policy_coordination` em `stochastic-spec-schema.md` (M4):** quando alteracao de componente estocastico (output_contract, modelo, provider) toca contrato cross-subsistema, spec declara politica de fluxo coordenada (`contract_first_sequential`, `contract_first_parallel_mock`, `expand_contract_coordinated`) espelhando `flow_policy_declaration` do `impl-plan` para a fatia.
- **`self-improve` cita protocolos canonicos (M3):** `self-improve.md` agora lista `_core/ACTIVE_TRACK_RESOLUTION.md` e `_core/ANCHOR_RESOLUTION_PROTOCOL.md` em "Contexto de Operacao" e instrui propagacao obrigatoria a `_core/PLUGIN_BRIEFING.md` quando `_core/` evolui. Toda mudanca em protocolo canonico (Brain I/O, branches, ancoras, EdgeType) passa a ser explicitamente avaliada como impacto de auditoria.

### Notes

- Patch sem mudanca de comportamento publico — corrige lacunas de implementacao e alinha discurso (docs/`_core/`) com codigo (agentes/skills/schemas/templates) identificadas em auditoria e2e.
- Rotas 1-4 de "Rotas de Navegacao no Brain" em `CLAUDE.md` ja estavam presentes (auditoria reportou falsa lacuna; verificado em re-leitura).

## [0.8.0] - 2026-04-27

### Added

- **Regra de propagacao `_core/` <-> `PLUGIN_BRIEFING.md` (R0):** toda alteracao em qualquer arquivo de `_core/` (incluindo `ARCHITECTURAL_PLAYBOOK.md`, `MODELING_FRAMEWORK.md`, `DECISION_AXES_BY_LENS.md`, `MODELING_AND_STACK_PIPELINE.md`, `SDD_PIPELINE.md`, `STRATEGIC_ARCHITECTURAL_CHOICES.md`, `APP_GLOBAL_INSTRUCTIONS_TEMPLATE.md`, `ACTIVE_TRACK_RESOLUTION.md`, `ANCHOR_RESOLUTION_PROTOCOL.md`) que mude conceito, fluxo, principio ou contrato canonico **deve ser iterada tambem em `_core/PLUGIN_BRIEFING.md`** na mesma versao. Alterar `_core/` sem atualizar o briefing-mestre produz dissonancia entre discurso e codigo e e tratado como mudanca incompleta. Regra codificada em `CLAUDE.md` (secao "Documentacao do plugin") e em `_core/PLUGIN_BRIEFING.md` (paragrafo proprio).
- **4 anchor_refs tipados faltantes em `templates/brain/spec.md` (C4):** `event_refs`, `nfr_refs`, `privacy_refs`, `threat_refs` agora estao no template. Antes, o template so listava 6 das 10 familias canonicas de `*_refs[]` definidas em `schemas/_graph/edge-schema.md`, criando descontinuidade entre vocabulario de edges e template de spec.
- **Branch-mode contract nos 3 schemas de gates (C12):** `architecture-gate-schema.md`, `stack-gate-schema.md` e `decision-axes-gate-schema.md` ganharam secao "Modo de Operacao em Branch" com modos `extend` (1 etapa human-gate) e `reopen` (2 etapas human-gate). DAG schema ganhou `canonical_relation` por eixo (`inherited`/`reopened`/`independent`) com validacoes adicionais.
- **`axes_consumed_from_dag` nos 31 per-lens schemas (C14):** substitui o bloco `axes:` de valores decididos por catalogo de eixos consumidos do DAG da onda. Cada per-lens schema agora declara explicitamente que **nao decide eixos** localmente — apenas consome decisoes do `_dag.md` da onda (Principio 12). Validacao 2 atualizada para exigir `chosen_option` espelhando escolha do DAG; reabertura local rejeitada como `dag_drift`.

### Changed

- **Renomeacao de `_core/` para ingles (padronizacao tecnica):** identificadores tecnicos do plugin sao em ingles. Arquivos renomeados:
  - `BRIEFING_PLUGIN.md` -> `PLUGIN_BRIEFING.md`
  - `PLAYBOOK_ARQUITETURAL.md` -> `ARCHITECTURAL_PLAYBOOK.md`
  - `FRAMEWORK_DE_MODELAGEM.md` -> `MODELING_FRAMEWORK.md`
  - `EIXOS_DE_DECISAO_POR_LENTE.md` -> `DECISION_AXES_BY_LENS.md`
  - `PIPELINE_DE_MODELAGENS_E_STACK.md` -> `MODELING_AND_STACK_PIPELINE.md`
  - `PIPELINE_SDD.md` -> `SDD_PIPELINE.md`
  - `ESCOLHAS_ARQUITETURAIS_ESTRATEGICAS.md` -> `STRATEGIC_ARCHITECTURAL_CHOICES.md`
  - `CLAUDE-MD(INSTRUCOES_GLOBAIS_APP_PRECISA_ADAPTAR).md` -> `APP_GLOBAL_INSTRUCTIONS_TEMPLATE.md`
  Renomeacoes propagadas em **>=120 arquivos** do plugin (agentes, skills, schemas, templates, CLAUDE.md, README.md, GUIDE.md, ARCHITECTURAL_PLAYBOOK.md). Conteudo descritivo (briefings, ADRs, mensagens ao usuario) permanece em portugues conforme convencao de idiomas.
- **Discurso vs codigo alinhado em `templates/app/claude-md-global.md` (C3):** template de instrucoes globais do app reescrito para refletir o sistema realmente em vigor (Brain como fonte da verdade documental, propagacao bidirecional, Brain-app sync, anchor-driven implementation, schemas/specs como contratos), eliminando descricoes obsoletas que descreviam comportamento que ja nao corresponde ao plugin.
- **Anchor format em `templates/brain/lens-output.md` (C2):** paths em `sources[]`, `consumers[]` e `manual_edges[]` agora documentados explicitamente como **relativos ao Brain root** (sem prefixo `{slug}-brain/`), conforme `_core/ANCHOR_RESOLUTION_PROTOCOL.md`. Antes, templates ainda usavam o prefixo legado, o que rompia o contrato de hash determinista no grafo materializado.
- **`metadata.yaml` template bumpado para v0.7.0 (C5)**: campo `plugin_version` saiu de `0.3.0` (legado) para versao corrente, eliminando warning do `/init` de "metadata desatualizado".
- **Paths legados corrigidos em `skills/model/SKILL.md` (C6):** referencias a paths antigos de branch (`briefing/branches/{slug}/modeling/...`) substituidas por paths v0.4.0 (`modeling/branches/{slug}/...`). Mesmo padrao corrigido em `decision-axes-gate-schema.md` (linha 111: bug de path).
- **`impl-frontend` e `impl-backend` reclassificados como read-only (C7):** ambos agora declaram explicitamente "tipo deste agente: **read-only** — nao escreve no Brain". Toda escrita e responsabilidade do `impl-executor`. Auto-migracao removida desses dois agentes (apenas write-enabled e canonical-mutator auto-migram quando `active_track` ausente).
- **Graph-first + Anchor Resolution Protocol bloco adicionado em 4 agentes (C8, C9):** `impl-orchestrator`, `sdd-planner`, `qa-orchestrator`, `qa-executor` ganharam secao "Graph-First + Anchor Resolution (obrigatorio)" antes de Active Track Resolution. Forca consulta a `{brain}/_graph/edges.yaml` + `index.yaml` UMA UNICA VEZ no inicio do fluxo (Principio canonico de `_core/ANCHOR_RESOLUTION_PROTOCOL.md`).
- **Active Track Resolution (read-only para Brain) em `git-ops` e `claude-md-generator` (C10):** ambos agora declaram explicitamente que nao alteram `active_track` no Brain (mesmo quando manipulam Git branch). `git-ops` distingue Git branch (operacao do repositorio) de Brain `active_track` (campo do `metadata.yaml`).
- **Contradicao removida em `sdd-substrate` (C11):** parentese contraditorio "substrato sempre opera no trunk como canonical" removido — substrato agora respeita `active_track` como qualquer outro artefato write-enabled (esparso em branch, fallback ao trunk).
- **EdgeType drift corrigido em `lens-output-schema.md` (C15):** removidos campos inventados (`metadata.relationship_kind`, `metadata.tension_resolution`); substituidos por edge types canonicos (`source`, `depends_on`, `derived_from`, `covers`, `tested_by`, etc.) com tensoes registradas em `metadata.notes`.
- **Contagem de agentes corrigida em CLAUDE.md (C1)**: comentario antigo "60 agentes" atualizado para 61 (inclui `decision-axes-gate.md` adicionado em 0.4.0).

### Notes

- Mudanca de natureza minor — adiciona contratos e padroniza nomenclatura sem quebrar comportamento existente. Auditoria identificou **17 findings criticos** (todos implementados como C1-C15 + R0 + rename) e **48 findings altos** distribuidos entre agentes/skills/schemas/templates (todos varridos por subagentes em paralelo). 124 arquivos modificados.
- Releases anteriores (0.5/0.6/0.7) entregaram a infraestrutura do grafo (materializacao, EdgeType vocabulario, freshness gates, auto-stale). Esta release (0.8.0) **fecha o gap entre infraestrutura e contratos**: agentes e schemas agora declaram explicitamente os papeis (write-enabled vs read-only), consultam o grafo first, e respeitam vocabulario tipado. Plugin agora opera como sistema coerente onde discurso (briefing-mestre + CLAUDE.md) e codigo (agentes + skills + schemas + templates) compartilham um unico vocabulario canonico.
- Auditoria documentou que **CHANGELOG retem nomes legados** intencionalmente (rastreabilidade historica). Toda nova mencao em codigo e documentacao usa nomes em ingles.

## [0.7.0] - 2026-04-27

### Added

- **Reviewers e executor graph-first (E1):** `wave-reviewer`, `spec-reviewer`, `gap-radar`, `impl-executor` e `impl-reviewer` ganharam secao canonica "Consulta ao Grafo Materializado (graph-first)". Toda query estrutural sobre o Brain (status de ancora, quem consome X, ancoras quebradas/stale, divergencias canonicas, transicoes recentes) e respondida lendo `{brain}/_graph/edges.yaml` + `{brain}/_graph/index.yaml` UMA UNICA VEZ no inicio do fluxo. Re-resolucao artefato-por-artefato e fallback. Cada finding/aviso declara `evidence.graph_snapshot.run_id` para auditoria. Resultado: latencia menor, consistencia entre agentes, surface area mais clara para evoluir o grafo.
- **Auto-stale detection e propagacao (F1) — Secao 14 do `_core/ANCHOR_RESOLUTION_PROTOCOL.md`:** consolida o contrato de transicoes de status entre runs do brain-map. Cada `/brain-map rebuild` compara snapshot novo com anterior e classifica transicoes (`valid -> stale`, `valid -> broken`, `stale -> broken`, `stale -> valid`, `broken -> valid`, `broken -> stale`).
- **Materializacao de transicoes em `_graph/index.yaml`:** novos arrays `stale_transitions[]`, `broken_transitions[]`, `resolved_transitions[]` (delta — limpos a cada novo rebuild que muda algum status). Cada entrada carrega `edge_id`, `from`, `to`, `transition`, `detected_at_run_id`, `previous_status`, `previous_run_id` e timestamps relevantes. Schema atualizado em `schemas/_graph/graph-snapshot-schema.md`.
- **Brain-map agent extendido com passo 11.5 "Computar transicoes de status (auto-stale propagation):**" computa diffs de status, materializa transicoes, reporta no output (rebuild e check).
- **Propagacao para downstream:**
  - `wave-reviewer` filtra `stale_transitions[]`/`broken_transitions[]` por artefatos da onda sob revisao e eleva para finding `modeling_drift` (medium para stale, critical para broken).
  - `spec-reviewer` aplica filtragem similar pela spec sob revisao.
  - `impl-executor` escala human-gate quando ancora na cadeia da task transitou para stale recentemente; aborta task em transicao para broken recente.
  - `impl-reviewer` prioriza Rota 4 (proposta de atualizacao do Brain) por entradas em `stale_transitions[]`.
- **Skill `/brain-map` reporta transicoes** no output de `rebuild` e `check` (lista delta sem materializar em `check`).

### Changed

- **CLAUDE.md, README.md, GUIDE.md, ARCHITECTURAL_PLAYBOOK.md, plugin.json** versao bumpada para 0.7.0; documentacao reflete novos contratos (graph-first reviewers, auto-stale propagation).
- **Agentes `wave-reviewer`, `spec-reviewer`, `gap-radar`, `impl-executor`, `impl-reviewer`** ganharam secao "Consulta ao Grafo Materializado" e steps "(graph-first)" no fluxo de carregamento de contexto.
- **Agente `brain-map`** ganhou passo 11.5 (computar transicoes) e bloco de transicoes no output template; modo `check` tambem lista transicoes sem grava-las.
- **Schema `graph-snapshot-schema.md`** ganhou estrutura de `stale_transitions[]`, `broken_transitions[]`, `resolved_transitions[]`.

### Notes

- Mudanca de natureza minor — adiciona contratos sem quebrar comportamento existente. Snapshots antigos sem transicoes continuam validos; brain-map gera transicoes apenas quando ha snapshot anterior para comparar (primeiro run apos upgrade nao tem transicoes — esperado).
- Onda 3 do roadmap de aperfeicoamento ponta-a-ponta entregue. Roadmap completo (Onda 1 + Onda 2 + Onda 3) consolida o grafo materializado como espinha dorsal do plugin: artefatos ancorados, edges tipados, status propagado, transicoes detectadas, reviewers e executor consomem snapshot uma vez por run.

## [0.6.0] - 2026-04-27

### Added

- **Vocabulario unico de EdgeType (D1):** `schemas/_graph/edge-schema.md` Secao "Catalogo de Tipos" passa a ser fonte unica de verdade para todos os valores aceitos em `manual_edges[].type`. Inventar tipo fora do catalogo e rejeitado pelo brain-map (`unknown_edge_type`). Aplicado em **13 schemas** com canonical pointer header: `lens-output`, `slice-spec`, `delivery-cut`, `impl-plan`, `task`, `architecture-gate`, `stack-gate`, `substrate`, `stochastic-spec`, `briefing`, `bug-log`, `branch-manifest`, `decision-axes-gate`, `wave-review`, `spec-review`. Tipos invalidos (`constrains`, `feeds`) removidos de `lens-output-schema.md`, `architecture-gate-schema.md`, `stack-gate-schema.md`. Tensao explicitada como `depends_on` com `metadata.relationship_kind: "tension"`.
- **Back-link Reverso Automatico (A3) — Secao 13 do `_core/ANCHOR_RESOLUTION_PROTOCOL.md`:** consolida em fonte unica os tres caminhos de back-fill de `consumers[]` (inline pelo agente que escreve, delegado a `/brain-map reverse-link-only`, lazy via `/brain-map rebuild`), forma do item back-fillado, regras de cardinalidade, casos onde nao back-fillar, e failsafe de auditoria via brain-map (`missing_back_link` warning).
- **Triggers automaticos de back-link em 5 skills write-enabled:** `/spec`, `/model`, `/dag`, `/fix`, `/feature` agora invocam `/brain-map reverse-link-only` apos gravar artefato com novos `sources[]`/`manual_edges[]`. Operacao idempotente, sem human-gate.
- **Snapshot freshness gate + Anchor status gate (C1) em 5 skills consumidoras do grafo:** `/wave-review`, `/spec-review`, `/plan`, `/task`, `/implement` invocam `/brain-map check` antes de operar. Diff vazio prossegue; diff nao-vazio oferece rebuild ou warning. Ancoras `broken` bloqueiam operacao; `stale` avisa `modeling_drift`. Garante que revisao e implementacao operam contra grafo atualizado e sem ancoras quebradas.

### Changed

- **Skills `/spec`, `/model`, `/dag`, `/fix`, `/feature`, `/wave-review`, `/spec-review`, `/plan`, `/task`, `/implement`** agora declaram `Bash` em `allowed-tools` para invocar `/brain-map` programaticamente.
- **Skills consumidoras** atualizadas para que o agente invocado leia `_graph/edges.yaml` para queries estruturais (status de ancoras, edges com `stale`, divergencias canonicas), em vez de re-resolver ancoras varrendo arquivos.
- **CLAUDE.md, README.md, GUIDE.md, ARCHITECTURAL_PLAYBOOK.md** versao bumpada para 0.6.0; documentacao reflete vocabulario unico de EdgeType, back-link automatico e snapshot freshness gate como contratos do plugin.

### Notes

- Mudanca de natureza minor — adiciona contratos sem quebrar comportamento existente. Schemas antigos sem canonical pointer continuam validos; tipos invalidos detectados sao reportados pelo brain-map sem bloquear o snapshot. Skills antigas sem snapshot freshness gate continuam funcionando — usuario pode invocar `/brain-map check` manualmente antes de revisar/planejar.
- Onda 2 do roadmap de aperfeicoamento ponta-a-ponta entregue. Onda 3 (composicao avancada de queries do grafo + experiencia visual de navegacao) fica para release subsequente.

## [0.5.0] - 2026-04-27

### Added

- **Grafo materializado do Brain (`_graph/`):** o Brain ganha indice queryavel derivado dos frontmatters e `anchor_refs[]` de todos os artefatos.
  - **`{slug}-brain/_graph/edges.yaml`** — snapshot principal com uma entrada por edge (id determinista por hash, `from`, `to`, `type`, `source_section`, `target_section`, `bidirectional_pair`, `created_at`, `last_verified_at`, `status`, `evidence`, `metadata.track`).
  - **`{slug}-brain/_graph/index.yaml`** — indices auxiliares: `forward_index`, `reverse_index`, `brokenness_index` (broken/stale), `edges_by_type`, `orphan_artifacts`, `canonical_divergences_index` (sombreamento branch x trunk).
  - **`{slug}-brain/_graph/history/`** — snapshots historicos por `run_id` (10 ultimos por default) para auditoria e diff entre runs.
  - **EdgeType canonico:** `source`, `consumer`, `domain_ref`, `behavior_ref`, `data_ref`, `contract_ref`, `adr_ref`, `component_ref`, `event_ref`, `nfr_ref`, `privacy_ref`, `threat_ref`, `depends_on`, `invalidates`, `supersedes`, `covers`, `tested_by`, `derived_from`. Vocabulario unico para todas as fases.
  - **Schemas:** `schemas/_graph/edge-schema.md` (unidade atomica) e `schemas/_graph/graph-snapshot-schema.md` (snapshot global + indices).
- **Skill `/brain-map [rebuild|check|reverse-link-only]`:** invocavel pelo usuario.
  - `rebuild` (default): varre Brain inteiro, regenera CLAUDE.md e snapshot do grafo.
  - `check`: dry-run — reporta diff vs ultimo snapshot sem gravar (ideal antes de wave/spec-review).
  - `reverse-link-only`: apenas back-fill de `consumers[]` no frontmatter dos artefatos-alvo de edges descobertos desde o ultimo run.
- **Agente `brain-map` reescrito** para gestao dual: mapa textual (CLAUDE.md) + grafo materializado (`_graph/`). Tres modos de operacao alinhados com a skill. Idempotente (mesmo estado -> mesmos arquivos byte-identicos modulo timestamp/run_id). Track-aware (edges carregam `metadata.track`).
- **Frontmatter Padrao do Grafo** em todos os templates de artefato do Brain: `sources[]`, `consumers[]` (back-filled pelo brain-map, nunca preenchido manualmente) e `manual_edges[]` (declaracoes explicitas de `invalidates`, `supersedes`, `depends_on`, etc.). Aplicado a `lens-output.md`, `spec.md`, `task.md`, `adr.md` e schemas equivalentes.
- **Protocolo canonico de Active Track Resolution (`_core/ACTIVE_TRACK_RESOLUTION.md`):** a logica de resolucao de pista ativa (trunk vs branch, fallback esparso, auto-migracao por tipo de agente — write-enabled, read-only, canonical mutator, canonical setter) deixa de viver duplicada em prosa de cada agente e passa a ser referenciada por linha unica `> Conforme _core/ACTIVE_TRACK_RESOLUTION.md`. Aplicado em **58 agentes** (31 lentes + 12 quality/implementing/evolving + briefing/SDD/transversal/decision-axes-gate/stack-gate/architecture-gate/phase-2-orchestrator).
- **Protocolo canonico de Anchor Resolution (`_core/ANCHOR_RESOLUTION_PROTOCOL.md`):** consolida em fonte unica a forma da ancora (path-ancora canonico relativo ao Brain root + `#secao` opcional em kebab-case), a resolucao de path com fallback de pista paralela esparsa, modos de leitura (artefato inteiro vs secao especifica), classificacao de status (`valid`/`stale`/`broken`) e suas implicacoes para revisores e implementadores, normalizacao para hash determinista de `edge.id`, regras de cardinalidade, manual edges, validacao em escrita, casos de borda (cross-branch, rename de heading, section duplicada, ancora apontando branch desde trunk).
  - Referenciado pelos consumidores principais: `spec-reviewer`, `wave-reviewer`, `gap-radar`, `impl-executor`, `impl-reviewer`, `brain-map`, `sdd-slice` e pelos schemas `slice-spec-schema.md`, `delivery-cut-schema.md`, `_graph/edge-schema.md`.

### Changed

- **CLAUDE.md, README.md, GUIDE.md, ARCHITECTURAL_PLAYBOOK.md** atualizados para refletir a nova superficie do grafo (skill `/brain-map`, dois protocolos canonicos em `_core/`, frontmatter padrao do grafo, novos schemas). Versao bumpada para 0.5.0.
- **Lista de skills** em CLAUDE.md ganha entrada `/brain-map` com tres modos.

### Notes

- Mudanca de natureza minor — adiciona superficie sem quebrar comportamento existente. Frontmatters antigos sem `sources[]`/`consumers[]`/`manual_edges[]` continuam validos; brain-map os ignora silenciosamente. Apos upgrade, rodar `/brain-map` (modo `rebuild`) para gerar primeiro snapshot do grafo. Brain-map normaliza ancoras com prefixo legado `{slug}-brain/` no proximo run sem quebrar nada.
- Onda 1 do roadmap de aperfeicoamento ponta-a-ponta entregue. Ondas 2 e 3 (composicao avancada de queries do grafo + integracoes com hooks + experiencia visual de navegacao) ficam para releases subsequentes.

## [0.4.1] - 2026-04-27

### Fixed

- **31 lentes liam `_dag.md` de path legado em modo branch:** `briefing/branches/{slug}/modeling/wave-{N}/_dag.md` (path 0.3.0) → `modeling/branches/{slug}/wave-{N}/_dag.md` (canonico 0.4.0+). A migracao multi-fase declarada na 0.4.0 ficou parcial: o `decision-axes-gate` gravava no path novo, mas as lentes liam no path antigo. Em modo branch, nenhuma lente conseguia abrir o `_dag.md` da onda. Corrigido em todos os 31 arquivos `agents/modeling/wave-*/lens-*.md`.
- **Skill `/track` documentava resolucao obsoleta:** L17 trazia `type=branch: opera sobre {brain}/briefing/branches/{branch_slug}/<relative-path>` (regra 0.3.0). Atualizada para refletir resolucao multi-fase v0.4.0+ em todas as pastas (briefing, modeling, gates, reviews, sdd, specs).
- **7 agentes (5 `impl-*` + 2 `qa-*`) sem Active Track Resolution:** `impl-orchestrator`, `impl-frontend`, `impl-backend`, `impl-executor`, `impl-reviewer`, `qa-orchestrator`, `qa-executor` escreviam no Brain sem resolver `active_track` antes. Risco silencioso de sobrescrita em branches. Adicionada secao "Active Track Resolution (obrigatorio antes de gravar)" nos 7 agentes.
- **`README.md` declarava 34 agentes em Modeling:** A pasta tem 35 (31 lentes + 2 gates + phase-2-orchestrator + decision-axes-gate). Tabela corrigida.
- **`skills/spec-review/SKILL.md` referenciava skill inexistente `/evolution-router`:** Substituida por `evolving-router` (acionado por `/feature` ou `/evolve-briefing`).
- **`agents/quality/wave-reviewer.md` Principio 2 listava 5 categorias:** Faltavam `dag_drift_from_canonical` e `canonical_adr_invalidation_check` (ambas declaradas no proprio fluxo do agente e na convencao de CLAUDE.md). Atualizado para 7.
- **`CLAUDE.md` Principio 11 nao distinguia auto-migracao read-only:** Refinado — agentes que **escrevem** auto-migram para trunk; agentes **read-only** (gap-radar, wave-reviewer, spec-reviewer) apontam ausencia como pre-requisito faltante e instruem `/track` ou `/init`.
- **`GUIDE.md` L40 (Stack Gate):** Padronizado vocabulario para "entre Onda 7 e Onda 8 (com Fase 2 reprocessando lentes antes da Onda 8)", alinhado com `_core/MODELING_AND_STACK_PIPELINE.md` e `CLAUDE.md`.
- **Agente `sdd-stochastic` sem rota de invocacao explicita:** Adicionada secao "Detectar fronteira estocastica e delegar" no `sdd-slice.md` — quando a fatia toca componentes com saida nao-deterministica, o agente delega ao `sdd-stochastic` para anexar o stochastic-spec.

### Notes

- Patch de auditoria. Sem mudancas de comportamento publico — apenas corrige propagacao incompleta de paths e secoes que ficaram pendentes na 0.4.0.

## [0.4.0] - 2026-04-27

### Added

- **Branches em todas as fases (pista paralela esparsa):** Branches deixam de viver apenas em `briefing/branches/{slug}/` e ganham pista paralela em todas as fases do Brain — `modeling/branches/{slug}/`, `gates/branches/{slug}/`, `reviews/branches/{slug}/`, `sdd/branches/{slug}/`, `specs/branches/{slug}/`. Cada pasta de branch e **esparsa**: contem apenas o que a branch tocou. Leitura de artefato nao tocado faz fallback para o trunk canonico.
  - Resolve risco de comandos sobrescreverem trunk canonico ao trabalhar em branches paralelas.
  - **Active Track Resolution** atualizada: `type=branch` resolve para `{brain}/<phase>/branches/{slug}/<relative-path>` em todas as fases.
  - 31 lentes + 17 agentes que escrevem no Brain receberam atualizacao de path resolution para multi-fase.
- **Spec Reviewer (`spec-reviewer`):** Novo agente de revisao semantica de spec SDD (delivery-cut e/ou slice-spec), analogo ao `wave-reviewer` mas para a fase SDD.
  - **Agente:** `agents/quality/spec-reviewer.md` — read-only (Read/Glob/Grep). Seis categorias: `coverage_gaps`, `internal_incoherences`, `canonical_divergences`, `modeling_drift`, `branch_intent_drift` (categoria propria, ver abaixo), `ubiquitous_language_drift`.
  - **Skill:** `/spec-review [<spec-id>]` — invoca o agente. Sem argumento detecta spec mais recente e confirma.
  - **Schema:** `schemas/quality/spec-review-schema.md` — saida estruturada com findings.
  - **Output:** `reviews/spec-review/{spec_id}.md` (trunk) ou `reviews/branches/{slug}/spec-review/{spec_id}.md` (branch).
  - **Bloqueio:** severidade `critical` bloqueia `/plan`, `/task` e `/implement` da fatia revisada. Override registrado com justificativa.
- **Branch Intent declarado:** `branch-manifest.md#intent` exige `purpose` (extend | adjust | replace | correct_propagated), `scope_statement` e `out_of_scope[]`. Esse contrato e consumido pelo `spec-reviewer` (categoria `branch_intent_drift`) para detectar specs que tocam fora do escopo declarado, contradizem o purpose, ou rompem nao-objetivos. Sem intent preenchido, `spec-reviewer` bloqueia.
- **Gates em branches com modos extend/reopen:** Architecture Gate, Stack Gate e Decision Axes Gate suportam branches via `gates/branches/{slug}/{gate}/`.
  - **Modo `extend` (preferencial):** branch decide sobre slot novo (camada nova, lacuna nao decidida). Sem invalidacao de ADR canonico. Human-gate normal. ADR criado como `adr-NNN-extend-*.md`.
  - **Modo `reopen` (excecional):** branch invalida ADR canonico do trunk. Cria `adr-NNN-revision-*.md`. Human-gate enfatico em **duas etapas** (etapa 1: alternativas consideradas; etapa 2: confirmacao com texto livre). Severidade `critical` em `branch-manifest.md#canonical_divergences.adr_invalidations[]`.
  - **`_mode.md`:** novo arquivo em cada gate da branch declara mode + branch_ref + razao + slots tocados + ADRs invalidados (se reopen) + cascata de invalidacao.
  - **DAG da branch:** detecta eixos reabertos via comparacao com `_dag.md` do trunk. Classifica em `inherited` (mesma escolha), `reopened` (escolha diferente) ou `independent` (eixo so existe na branch). Reabertura silenciosa (sem registro em `dag_axis_reopened[]`) e detectada como `dag_drift_from_canonical` pelo `wave-reviewer`.
- **Categorias novas no Wave Reviewer:** `dag_drift_from_canonical` (eixo do trunk reaberto silenciosamente na branch — drift critico) e `canonical_adr_invalidation_check` (branch invalidou ADR mas nao remodelou lentes que dependem dele).
- **Template `branch-gate-mode.md`:** template para os arquivos `_mode.md` em `gates/branches/{slug}/{gate}/`.
- **Principio 13 (Gates em branches operam em modo extend ou reopen):** Inscrito em `CLAUDE.md` — formaliza extend como padrao e reopen como excecao com human-gate em duas etapas.
- **Principio 14 (Intent declarado da branch como contrato):** Inscrito em `CLAUDE.md` — formaliza branch-manifest.intent como contrato consumido pelos revisores.

### Changed

- **`branch-manifest-schema.md`:** Reescrito para v0.4.0. Adicionados blocos `intent` (purpose/scope_statement/out_of_scope), `waves_with_dag[]`, `canonical_divergences` (adr_invalidations + dag_axis_reopened + modeling_semantic_shifts), `branch_specs[]`, `reviews{}` (wave_reviews + spec_reviews). Adicionada lista de consumidores: wave-reviewer, spec-reviewer, decision-axes-gate, architecture-gate, stack-gate. 17 regras de validacao (era 8).
- **`branch-manifest.md` (template):** Refletida nova estrutura do schema.
- **`evolving-router.md`:** Captura `intent` no momento da criacao da branch. Atualiza `active_track` com `prior_track`. Auto-migra layouts legados (`briefing/branches/{slug}/gate-adrs/` → `gates/branches/{slug}/{gate}/`). Avalia mode (extend vs reopen) para gates afetados antes de routing.
- **`architecture-gate.md` e `stack-gate.md`:** Adicionada secao "Modo branch — extend e reopen" com fluxo completo: auto-detect mode, validacao por slot, human-gate em duas etapas para reopen, cascata de invalidacao, consolidacao no merge.
- **`decision-axes-gate.md`:** Path da branch corrigido para `modeling/branches/{slug}/wave-N/_dag.md`. Adicionada secao "Modo branch" com logica de eixos inherited/reopened/independent + severidade default `high` / `critical` se eixo reaberto e dependencia.
- **`wave-reviewer.md`:** Adicionadas secoes 5.4.1 (`dag_drift_from_canonical`) e 5.6 (`canonical_adr_invalidation_check`). Path corrigido para `reviews/wave-N/_review.md` (trunk) ou `reviews/branches/{slug}/wave-N/_review.md` (branch).
- **`wave-review-schema.md`:** Categorias `dag_drift_from_canonical` e `canonical_adr_invalidation_check` adicionadas ao enum.
- **`/plan`, `/task`, `/implement`:** Verificam blocking gate do `spec-reviewer` antes de operar. `critical` sem override bloqueia.
- **31 lentes + 17 agentes:** Active Track Resolution atualizada para `{brain}/<phase>/branches/{slug}/...` (multi-fase) — antes resolvia tudo para `briefing/branches/{slug}/...`.
- **Mencoes a "Framework"** qualificadas: 31 lentes + decision-axes-gate.md + DECISION_AXES_BY_LENS.md atualizados para "Framework de Modelagem" (ou referencia explicita a `MODELING_FRAMEWORK.md`) sempre que era ambiguo. Mencoes a frameworks de UI (React Native, Flutter, etc.) preservadas.
- **`CLAUDE.md`:** Versao 0.3.0 → 0.4.0. Estrutura de pastas reflete branches em todas as fases. Principios 13 e 14 inscritos. Rotas 9 (Spec Reviewer) e 10 (Gate em branch) adicionadas.

### Migration notes

- **Layout legado `briefing/branches/{slug}/gate-adrs/`** e migrado automaticamente pelo `evolving-router` para `gates/branches/{slug}/{architecture|stack}/` na proxima operacao da branch. Aviso explicito ao usuario.
- **Branches existentes sem `intent` declarado:** `spec-reviewer` bloqueia. Usuario deve preencher `branch-manifest.md#intent` (purpose, scope_statement, out_of_scope) ou aceitar override caso a caso.

## [0.3.0] - 2026-04-27

### Added

- **Decision Axes Gate (DAG) por onda:** Novo gate antes de cada onda de modelagem (Ondas 0 a 8). Trava as decisoes dos eixos de cada lente daquela onda como input estruturado, antes da modelagem comecar. Lentes leem `_dag.md` da onda corrente e modelam dentro do escopo decidido — nao reabrem eixos. Eixos transversais (Architecture Gate / Stack Gate) ficam read-only no DAG. Phase 2 herda DAG da Fase 1.
  - **Agente:** `agents/modeling/decision-axes-gate.md` — apresenta lente por lente, eixo por eixo, com recomendacao + risco + trade-offs ancorados em briefing/ondas anteriores/gates. Captura escolha humana e grava `_dag.md`.
  - **Skill:** `/dag [<wave-number>]` — invoca o agente. Sem argumento detecta proxima onda pendente. Idempotente (oferece append-log para mudancas em eixos ja decididos).
  - **Schema:** `schemas/gates/decision-axes-gate-schema.md` — saida estruturada do DAG.
  - **Template:** `templates/brain/decision-axes.md` — template do `_dag.md`.
  - **Catalogo de eixos:** `_core/DECISION_AXES_BY_LENS.md` — derivado de `MODELING_FRAMEWORK.md`. Tabela limpa por lente, ordenada por onda.
- **Wave Review pos-onda:** Novo agente consultivo de revisao semantica de onda completa, complementar (nao substituto) ao `gap-radar` (estrutural). Compara conteudo da onda com briefing, ondas anteriores, DAG, gates fechados e — quando track e branch — com o trunk canonico.
  - **Agente:** `agents/quality/wave-reviewer.md` — read-only (Read/Glob/Grep). Cinco categorias de achados: `coverage_gaps`, `internal_incoherences`, `canonical_divergences`, `dag_drift`, `ubiquitous_language_drift`. Severidades critical/high/medium/low/info. `critical` bloqueia avanco com opcao de override registrado.
  - **Skill:** `/wave-review [<wave-number>]` — invoca o agente. Sem argumento detecta ultima onda completa.
  - **Schema:** `schemas/quality/wave-review-schema.md` — saida estruturada com findings classificados.
  - **Output:** `_review.md` na onda corrente da track ativa. Re-revisoes sao append-log.
- **Active Track (lastro ativo de pista):** Bloco `active_track` em `metadata.yaml` indica explicitamente em qual track o usuario esta trabalhando (trunk ou evolution branch). Resolve risco de comandos sobrescreverem branch errada quando ha branches paralelas. Single source of truth para resolucao de paths em todos os agentes que escrevem no Brain.
  - **Skill:** `/track [<branch-slug> | trunk]` — sem argumento exibe track ativa; com argumento muda track (com human-gate). Move estado anterior para `prior_track`.
  - **Schema:** `schemas/project/metadata-schema.md` atualizado com bloco `active_track` + 4 regras de validacao novas (6 a 9).
  - **Template:** `templates/brain/metadata.yaml` com bloco `active_track`.
  - **Auto-migracao:** agentes legados que nao encontram `active_track` migram silenciosamente para trunk e avisam (excecao: agentes read-only como gap-radar e wave-reviewer apontam como pre-requisito faltante, nao mascaram).
- **Principio 11 (Active Track Gating):** Inscrito em `CLAUDE.md` — toda leitura/escrita no Brain resolve `active_track` antes; nunca sobrescrever pista errada.
- **Principio 12 (DAG por onda):** Inscrito em `CLAUDE.md` — eixos de decisao das lentes sao decididos no DAG da onda, nao dentro da modelagem.

### Changed

- **31 agentes de lente (`agents/modeling/wave-*/lens-*.md`):** Refatoracao atomica das 31 lentes:
  - Principio 4 alterado de "Decisoes explicitas..." para "Decisoes ja tomadas no DAG. Modelar dentro do escopo do `_dag.md`. NAO reabrir eixos."
  - Adicionado principio 7 (Active Track Gating).
  - Fluxo de operacao reestruturado: novo passo 1 (Active Track Resolution), novo passo 2 (ler `_dag.md`), depois carregar contexto, modelar dentro do escopo, produzir output, gravar.
  - Bloco `**Eixos de Decisao.**` permanece como referencia conceitual no texto integral, mas com nota explicita: "As decisoes desses eixos NAO sao tomadas nesta lente — sao tomadas no DAG da onda."
- **Active Track Resolution aplicada a 17 agentes que escrevem no Brain:** `architecture-gate`, `stack-gate`, `phase-2-orchestrator`, `briefing-ingest/resolver/foresight/radar`, `brain-map`, `gap-radar`, `project-init`, `sdd-substrate/slice/planner/stochastic`, `evolving-router` (caso especial: muta active_track ao criar branch), `evolving-feature/bugfix`. Read-only agents (gap-radar, briefing-radar) nao auto-migram — apontam inconsistencia.
- **`skills/model/SKILL.md`:** Verifica `_dag.md` da onda antes de invocar lente. Sugere `/dag N` se ausente. Sugere `/wave-review N` apos onda completa. Path resolution via active_track.
- **`skills/status/SKILL.md`:** Exibe bloco "Track ativa" no topo (tipo, slug se branch, set_at, prior_track). Lista branches disponiveis. Sugere `/track` para mudar.
- **`_core/MODELING_AND_STACK_PIPELINE.md`:** Nova secao "Decision Axes Gate (DAG) por onda" + nova secao "Wave Review por onda". Visual atualizado para `DAG → modelagem → Wave Review` em cada onda.
- **`CLAUDE.md`:** Versao 0.2.2 → 0.3.0. Estrutura de pastas atualizada com novos componentes. Principios 11 e 12 inscritos.

### Removed

- **Bloco `**Eixos de Decisao.**` como decisor dentro do prompt das 31 lentes:** o bloco continua como referencia conceitual no texto integral, mas as **decisoes** migraram para o DAG. A lente nao decide mais o eixo — recebe a decisao como input.

## [0.2.2] - 2026-04-27

### Fixed

- **Paths de agentes consumidores:** Corrigidos paths flat para wave-based em 5 agentes que leem modelagens do Brain — `architecture-gate.md` (Onda 0 e Onda 1), `impl-backend.md` (Lentes 1, 3, 4, 11, 12), `impl-frontend.md` (Lentes 6, 7, 31), `sdd-stochastic.md` (Lentes 16, 21). O fix 0.2.1 corrigiu os agentes produtores (31 lentes) mas nao os consumidores.
- **sdd-stochastic:** Adicionada referencia ao `schemas/sdd/stochastic-spec-schema.md` no Contexto de Operacao (schema existia desde 0.2.1 mas nao estava referenciado pelo agente).
- **Identifiers:** Alinhados identifiers ao filename em `lens-21-harness.md` (`lens-21-harness-ai` → `lens-21-harness`) e `lens-25-release.md` (`lens-25-release-engineering` → `lens-25-release`).
- **GUIDE.md:** Corrigidas contagens de schemas (47 → 48) e templates (12 → 13), alinhando com README.md e contagem real.

## [0.2.1] - 2026-04-26

### Fixed

- **Save paths dos 31 agentes de lente:** Corrigido `{slug}-brain/modeling/lens-NN-*.md` (flat) para `{slug}-brain/modeling/wave-N/lens-NN-*.md` (com subdiretorios por onda), alinhando com o PLAYBOOK secao 3.
- **Identifiers dos 31 agentes de lente:** Uniformizados de portugues para ingles conforme convencao do CLAUDE.md (ex: `lens-24-posicionamento` → `lens-24-positioning`).
- **project-init:** Estrutura de pastas agora cria subdiretorios `wave-0/` a `wave-8/` + `phase-2/` dentro de `modeling/`. Adicionadas pastas `roadmap/` e `operational/logs/`.
- **project-init:** Corrigido `bugs.md` → `bug-log.md` no diagrama de estrutura (step 6 ja estava correto, faltava o diagrama).
- **README:** Corrigido `evolution/bugs.md` → `evolution/bug-log.md` na secao "Estrutura de Projeto Gerada".
- **README:** Corrigida contagem de templates de 12 para 13.
- **README:** Alinhada estrutura de projeto com PLAYBOOK — adicionadas pastas `roadmap/`, `operational/logs/`, e indicacao `wave-N/` + `phase-2/` em `modeling/`.
- **`/foresight` skill:** Removidos Write/Edit dos allowed-tools (agente e read-only por natureza).

### Added

- **Schema:** `schemas/sdd/stochastic-spec-schema.md` — schema da fronteira estocastico/deterministico (secao 5 do PIPELINE_SDD). Define estrutura para contratos de saida, golden datasets, evals, guardrails e planos de degradacao.
- **Template:** Secoes condicionais em `templates/brain/task.md` — `ai_agent_contract`, `design_system`, `stochastic_boundary` conforme task-schema.md.
- **Agente qa-executor:** Secao "Contexto de Operacao" com paths explicitos para planos de teste, specs, codigo e bug-log.
- **Agente qa-orchestrator:** Schema YAML `test_plan` para output estruturado do plano de teste.
- **Agente impl-backend:** 2 exemplos adicionais no whenToUse (integracao com servico externo + fronteira estocastica).

### Changed

- **README:** Schemas 47 → 48 (novo stochastic-spec-schema).

## [0.2.0] - 2026-04-26

### Added

- **Evolution Branches:** Sistema completo de branching documental para a fase Evolving. O briefing global e o trunk (imutavel apos congelamento); demandas que exigem modelagem sao construidas em evolution branches isoladas com briefing escopado e manifesto de tracking.
- **Briefing Consolidado (`briefing-consolidated.md`):** Terceiro arquivo — visao acumulada que funde trunk + todas as branches merged. Criado ao congelar o trunk. Branches leem o consolidado como contexto macro. Propagacao sempre ao consolidado, nunca ao trunk.
- **Trunk Imutavel:** Apos pipeline avancar para Modeling, trunk congela. Apenas correcoes factuais com human-gate sao permitidas. Toda evolucao posterior via branches.
- **Gates Imutaveis no Trunk:** ADRs originais dos gates (Architecture + Stack) sao imutaveis apos pipeline horizontal. Branches produzem ADRs proprios em `briefing/branches/{branch-slug}/gate-adrs/`.
- **Gate modo `extend`:** Branches podem adicionar novas decisoes de gate sem invalidar existentes (ADR complementar na branch). Modo preferido sobre `reopen`.
- **Gate modo `reopen` com regras estritas:** Reabertura de ADRs existentes e excepcional (severidade `critical`). 3 cenarios validos (bug intratavel, mudanca regulatoria, pivo estrategico), 5 anti-patterns, human-gate em duas etapas (analise de impacto + confirmacao com justificativa formal).
- **Schema:** `schemas/project/branch-manifest-schema.md` — schema do manifesto de evolution branch com ciclo de vida (briefing → routing → modeling → sdd → implementing → propagating → merged), impacto per-section com estrategia de propagacao (append/extend/replace), gates afetados com modo extend/reopen, rastreabilidade per-lens e SDD (fatias paralisadas, deliveries novas, substrate update).
- **Templates:** `templates/brain/branch-briefing.md` e `templates/brain/branch-manifest.md` — templates para briefing escopado de branch e manifesto de tracking.
- **MCP orchestration per-agent:** Agentes de implementacao (impl-executor, impl-frontend, impl-backend) e modelagem (lens-19-cost) com secoes de uso de MCPs contextuais — Context7 scoped, AWS MCPs condicionais, shadcn MCP condicional, Playwright para QA visual.
- **Regra operacional de documentacao obrigatoria:** Toda alteracao no plugin que muda comportamento, componentes, estrutura ou fluxos DEVE atualizar: `CHANGELOG.md`, `README.md`, `GUIDE.md`, `CLAUDE.md` e `_core/`. Formalizada no PLAYBOOK (secao 11), CLAUDE.md, PLUGIN_BRIEFING.md e self-improve.md.

### Changed

- **evolving-router.md:** Adicionado passo 1.5 (avaliacao de necessidade de branch com human-gate), passo 7 (populacao de manifesto), passo 8 (propagacao ao consolidado — nunca ao trunk — com human-gate por secao). Rota C expandida com modos extend/reopen e ADRs branch-scoped. Secao completa "Regras de Reopen" com cenarios validos, anti-patterns e human-gate em duas etapas. Secao "Branches ↔ Loops" com 3 cenarios de interacao. Campos `branch_ref`, `briefing_propagation`, `architecture_gate_mode`, `stack_gate_mode` nos outputs.
- **evolving-feature.md:** Modo branch-aware — consulta manifesto, contextualizacao obrigatoria a partir do consolidado (nao trunk), identifica relacao expand/extend/replace. Gates com modo extend vs reopen e ADRs branch-scoped. Camada SDD com fatias paralisadas. Campo `pending_propagation` no ripple report.
- **briefing-ingest.md:** Modo dual (trunk/branch) — passo 1 determina modo de operacao, nunca altera trunk em modo branch, leitura do **consolidado** como referencia read-only (nao trunk). Detecta trunk congelado e recusa ingestao em trunk congelado.
- **briefing-schema.md:** Imutabilidade do trunk formalizada, secao do briefing consolidado com frontmatter `consolidated_from`, campos `active_branches[]`, `branch_ref` no iteration_log, action `branch_propagation`, secao "Uso com Evolution Branches".
- **branch-manifest-schema.md:** Campo `gates_to_reopen` renomeado para `gates_affected` com modo `reopen | extend`.
- **delivery-cut-schema.md:** Campo `branch_ref` no frontmatter linkando delivery a branch de origem.
- **slice-spec-schema.md:** Campo `branch_ref` no frontmatter herdado do delivery-cut.
- **project-init.md:** Pasta `briefing/branches/` e `briefing-consolidated.md` na estrutura de inicializacao.
- **Skills:** `/feature` e `/evolve-briefing` atualizados com fluxo de criacao de branch, briefing iterativo em modo branch, e propagacao ao consolidado.
- **impl-executor.md, impl-frontend.md, impl-backend.md:** Secao "Uso de MCPs" com Context7 scoped, AWS MCPs condicionais, GitHub MCP, shadcn MCP, Playwright.
- **lens-19-cost.md:** Secao "Uso de MCPs" com AWS Pricing condicional.
- **ARCHITECTURAL_PLAYBOOK.md:** Secao 4.2 com imutabilidade e consolidado, secao 4.3 com contextualizacao a partir do consolidado, secao 4.6.1 (Evolution Branches) completa com propagacao ao consolidado/gates imutaveis/regras de reopen, secao 9 (MCPs) expandida com orquestracao per-agent/per-phase.
- **self-improve.md:** Principio 6 (documentacao do plugin obrigatoria), CLAUDE.md no contexto de operacao, passo 6 no fluxo de execucao, validacao de coerencia inclui os 4 arquivos + _core.
- **PLUGIN_BRIEFING.md:** Secao "Fase de Evolucao" reescrita com trunk imutavel, briefing consolidado, gates imutaveis, modos extend/reopen com regras estritas, human-gate em duas etapas. Secao de versionamento atualizada com regra de documentacao obrigatoria.
- **CLAUDE.md:** Estrutura de pastas atualizada com artefatos de branches e consolidado, estrategia MCP expandida com ativacao condicional e regras de eficiencia. Secao "Documentacao do plugin (regra operacional)" com 5 alvos obrigatorios.
- **ARCHITECTURAL_PLAYBOOK.md (secao 11):** Checklist de completude explicita com 5 alvos: _core, CHANGELOG, README, GUIDE, CLAUDE.md.

## [0.1.0] - 2026-04-26

### Added

- **Core:** 7 arquivos fundamentais em `_core/` (PLAYBOOK, FRAMEWORK, PIPELINE, ESCOLHAS, PIPELINE_SDD, BRIEFING_PLUGIN, CLAUDE-MD template).
- **Briefing agents (4):** briefing-ingest, briefing-foresight, briefing-radar, briefing-resolver.
- **Modeling agents (34):** 31 lens agents (1 por lente, organizados em 8 ondas), architecture-gate, stack-gate, phase-2-orchestrator. Cada lens agent carrega o conteudo integral da lente do MODELING_FRAMEWORK.md.
- **SDD agents (4):** sdd-substrate, sdd-slice, sdd-planner, sdd-stochastic. Conteudo do SDD_PIPELINE.md distribuido integralmente entre os 4 agentes por escopo funcional.
- **Implementing agents (5):** impl-orchestrator, impl-frontend, impl-backend, impl-executor, impl-reviewer.
- **QA agents (2):** qa-orchestrator, qa-executor.
- **Evolving agents (3):** evolving-router (com loops aninhados), evolving-feature (feature ripple), evolving-bugfix (fix com propagacao ao Brain).
- **Transversal agents (6):** brain-map, claude-md-generator, git-ops, gap-radar, self-improve, project-init.
- **Skills (26):** /ingest, /foresight, /radar, /readiness, /model, /gate-arch, /gate-stack, /phase2, /spec, /plan, /task, /implement, /review, /storybook, /feature, /fix, /evolve-briefing, /init, /status, /sync, /commit, /push, /pr, /claude-md, /self-improve, /plugin-status.
- **Schemas (46):** briefing-schema, lens-output-schema, 31 per-lens schemas, gate schemas, SDD schemas, task/plan schemas, metadata schema, bug-log schema.
- **Templates (10):** briefing, lens-output, ADR, stack-decision, slice-spec, implementation-plan, task, bug-entry, brain-claude-md, metadata templates.
- **Plugin manifest:** `.claude-plugin/plugin.json` com metadata do plugin.
- **CLAUDE.md do plugin:** Instrucoes globais para o Claude Code.
- **README.md:** Documentacao completa do plugin.
- **GUIDE.md:** Guia de uso detalhado.
