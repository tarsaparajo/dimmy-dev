# Código como Substrato — o rigor do outro lado da fronteira (v1.125.0+)

**Tipo:** Protocolo canônico do plugin.
**Consumidores:** `/implement`, `/review`, `/qa`, `impl-orchestrator`, `impl-executor`, `impl-reviewer`, `qa-executor`, `sdd-planner`, `evolving-bugfix`, `/devops`.
**Introduzido em:** v1.125.0.

---

## O enunciado

> **O plugin trata o substrato como contrato e o código como resultado.**
>
> Para o substrato ele exige tipo, âncora tipada, frescor, invariante declarada, revisão semântica. Para o código, ele pede que os testes passem.
>
> **Mas o código também é um substrato** — com invariantes, com contratos entre pacotes, com fixtures que são afirmações. Os defeitos migram para o lado sem contrato, e chegam lá **silenciosos**, porque a suíte verde é um sinal que se emite com ou sem qualidade.

O plugin é rigoroso até a fronteira do código e permissivo depois dela: exige `anchor_refs` tipadas, valida frescor de snapshot, bloqueia `/plan` em âncora quebrada, obriga `stochastic_boundary` declarado — e então entrega a task ao executor **sem nenhum contrato equivalente sobre o artefato executável**.

---

## 1. Baseline — sem estado anterior, toda falha posterior é ambígua

O `/implement` tinha gate de spec-review, gate de âncora e gate de fronteira estocástica. **Não tinha gate de estado-anterior.**

O efeito é assimétrico e por isso passa despercebido: **quando a suíte fica verde, ninguém sente falta do baseline.** Ele só é necessário no momento em que algo falha — que é exatamente o momento em que não dá mais para colhê-lo.

Medido em 13 tasks de implementação: o baseline foi usado **quatro vezes**, e em **duas** foi o que impediu uma conclusão errada — duas falhas de eval classificadas corretamente como instáveis (e não como regressão) porque havia um estado verde anterior para comparar; e cinco erros de lint atribuídos corretamente ao autor porque a comparação regra a regra contra o commit-base mostrou 14 warnings e 0 errors. *Sem a comparação, o candidato natural teria sido "isso já estava aqui" — e teria sido falso.*

**A regra:**

1. `/implement` **captura e persiste a baseline antes da primeira mutação**: contagem por categoria (`passed`/`failed`/`skipped`), typecheck, lint por regra.
2. O DoD passa a exigir **comparação**, não estado absoluto: `failed == baseline.failed` **e** `skipped <= baseline.skipped`.
3. **A cláusula `skipped` é a que importa** — uma suíte pode ficar verde marcando testes como skip, e um DoD que só olha `failed` aceita isso silenciosamente.

**Reuso:** `validation_evidence.{passed,failed,skipped}` existe desde a v1.75.0 (*"três colunas, nunca duas — um teste que não rodou não é um teste que passou"*) e `baseline_measured_at` desde a v1.80.0, ambos **só para atribuição de culpa**. O que muda é o momento (antes da primeira mutação) e o uso (cláusula de DoD).

## 2. O teste que RATIFICA em vez de verificar

**Test-first não impede ratificação** — impede apenas que o teste seja escrito depois do código. Um teste escrito antes, mas cuja asserção é **ajustada até passar**, é indistinguível de um escrito depois.

Medido, e foi o defeito de maior consequência real do lote: uma superfície mostrava a um terceiro quanto ele tinha a receber. O valor vinha em unidade menor e era interpolado **cru** no rótulo — quem tinha 8,70 a receber lia **"870"**. Um erro de exibição de **100×**, em dinheiro devido a outra pessoa. Havia **dois** testes cobrindo o rótulo; os dois asseriam o literal observado; os dois passavam.

**Eles foram escritos a partir da saída observada, não da regra.** *Uma fixture copiada do que o código imprime não testa o código: ela o ratifica.* E a ironia mede o custo — o próprio documento daquele view declarava que o desenho era *"o oposto de um dark-pattern que infla o número"*, e a renderização inflava por cem.

**Finding `assertion_ratifies_output`** (`high`): asserção sobre valor **derivado** (formatação, cálculo, agregação) cujo esperado é **literal** e não derivado da regra. A cura é uma das três: **recomputar pela regra**, **citar a constante**, ou **declarar explicitamente** que o literal é o contrato.

> **Sinal barato e forte:** quando um teste falha após uma mudança e o conserto é **trocar o número esperado**, isso é evidência de que ele media o output. É o único momento em que a ratificação fica visível — e o plugin deve pedir a justificativa ali.

## 3. Corrigido não é o mesmo que afrouxado

Uma mudança de regra quebrou 8 testes. Havia três consertos possíveis, e **o plugin aceitava os três igualmente**, porque o DoD é *"os testes passam"*:

| conserto | resultado | qualidade |
|---|---|---|
| trocar o literal esperado pelo novo | verde | **ruim** — quebra de novo na próxima mudança, sem que regra nenhuma mude |
| trocar o literal pela **constante** | verde | **certo** — o teste passa a asserir "é o valor do catálogo" |
| marcar `skip` | verde | **péssimo** — e **indistinguível dos outros pelo contador** |

O caso mais claro: uma asserção comparava a constante com o seu próprio literal. Ela provava apenas que **o mesmo número tinha sido digitado duas vezes**, e quebrava numa mudança que não alterava a regra.

**Finding `test_weakened`** (`high`): asserção específica → genérica, `skip`/`todo` novo, igualdade estrita → predicado frouxo. Complementa a cláusula `skipped` do baseline (§1) — **sem ela, `skip` é uma saída válida**.

E quando um teste é reescrito por mudança de decisão, **a razão vai no próprio teste**, não no commit: *o commit é lido uma vez; o teste é lido toda vez que falha.*

## 4. O teste que forja o construtor é um diagnóstico de graça

Um value object tinha um tipo de união de **um único membro** e um único construtor. O guard de operação entre valores incompatíveis existia, estava correto, e era **intestável por meios legítimos** — não havia como construir o segundo caso.

O teste resolvia forjando o objeto por reflexão, **com o comentário explicando o motivo**. Isso não é desleixo: é **evidência documentada** de que o construtor era estreito demais para o invariante que o próprio código declara defender.

Quando o tipo foi alargado, o teste virou ordinário — **e ganhou três casos que a forja não alcançava**: o guard nos seis pares ordenados (a forja produzia um só), o round-trip das três variantes, e a recusa do caso não suportado.

**Finding `test_bypasses_constructor`** (`medium`). E a mensagem **não** é *"conserte o teste"*:

> *Um teste que contorna o construtor sugere que o construtor não expressa o espaço que o invariante precisa cobrir. Verifique se o tipo é estreito demais antes de aceitar a forja.*

## 5. O compilador que não enumerou o trabalho

Um campo **obrigatório** foi acrescentado a um tipo persistido, com o raciocínio explícito de que *"tornar obrigatório faz o compilador listar todos os sítios que precisam mudar"*. O typecheck retornou **zero erros**. Havia **seis sítios, em cinco arquivos**.

A configuração excluía os testes do typecheck. As fixtures montavam o objeto **sem o campo novo**, a suíte continuava verde, e o banco **rejeitaria** aquela forma. Ou seja: **prod protegido, teste inválido, suíte verde.**

E o contraste dentro do mesmo repositório é a prova de que não é questão de rigor da equipe: um app vizinho typechecava seus testes, e lá o mesmo erro apareceu **imediatamente**. *A diferença entre invisível e instantâneo era uma linha de configuração.*

**Findings:** `test_typecheck_excluded` (`high`, emitido **uma vez por fatia**, não por task) e `fixture_shape_drift` (`high`). E a regra: quando um tipo **persistido ou compartilhado** ganha campo obrigatório, o executor **enumera as fixtures por varredura** em vez de confiar no compilador, e **declara qual das duas vias usou**.

## 6. A constante duplicada entre pacotes que não se falam

Um limiar de decisão vivia numa constante de domínio. Um app cliente — que **não pode importar o domínio** — declarava uma **segunda cópia** com o valor literal e o comentário *"espelha o ADR"*.

Quando o valor mudou no domínio, a cópia ficou para trás. **Nada falhou.** O app passou a explicar decisões com um limiar que já não decidia nenhuma delas.

**Por que o plugin não vê:** o lint de fronteira verifica **direção de dependência**, não **duplicação de valor**; o `impl-reviewer` compara implementação com **spec**. Nenhum dos dois pergunta se a mesma constante existe em dois pacotes que não se falam.

**Finding `cross_package_constant_duplication`** (`high`). **Heurística barata e forte:** um comentário contendo *"espelha"*, *"mirrors"*, *"deve bater com"* junto de um literal — **a palavra "espelha" é a admissão de que não há mecanismo, só disciplina.**

**E a cura arquitetural, que o plugin deve prescrever:** quando um cliente precisa de um valor de domínio para **renderizar**, o valor viaja **no view model**, não numa cópia. *Uma view renderiza o que o servidor decidiu; ela não re-decide.*

## 7. A prosa que afirma e o código que não cumpre

O plugin promove — com razão — que o código carregue o **porquê** em prosa densa. A prática funciona: preserva decisões que sobreviveriam mal em nomes de função.

**Mas a prosa afirma, e nada confere.** Três defeitos medidos numa investigação de serviço parado, e **os três eram comentários verdadeiros sobre código que não os implementava**:

| O comentário dizia | O código fazia |
|---|---|
| *"a sessão caiu: o fluxo é rebaixado e **a próxima volta reidrata**"* | encerrava o iterador — **não havia próxima volta** |
| *"quando o corpo termina, **o contexto cancela** e o laço devolve nil"* | o contexto **não cancelava**; a espera era eterna |
| *"a saúde do fluxo é **publicada continuamente**"* | publicada **dentro do processo**; nada saía |

Os três eram, tecnicamente, **afirmações sobre comportamento** — o tipo de frase que um teste pode verificar. Nenhum tinha teste. O terceiro é o mais instrutivo: **veio de um cenário BDD da spec, passou pelo QA**, e o critério que o verificava conferia o estado *na memória do processo*. **A frase era verdadeira e inútil.**

**Campo `behavioral_claims[]`** no `task-schema`, com `verified_by: string | null` — **nulo é permitido e visível**. E no `impl-review`, um passo: extrair da AST os comentários que afirmam comportamento (heurística barata: verbo de ação no presente/futuro com sujeito técnico — *reidrata*, *cancela*, *publica*, *nunca*, *sempre*) e listar os que não têm `verified_by`.

**Não precisa bloquear. Precisa ser visível** — hoje a única forma de descobrir é a produção.

## 8. A política de reinício prova que o processo existe, não que ele avança

Medido: um serviço com política de reinício ficou **dezenove horas de pé**, dezessete delas sem fazer nada, com a goroutine principal bloqueada há 1120 minutos. **A política nunca disparou, porque o processo não morreu.**

E a assimetria vale registrar: **sem o deadlock, o mesmo defeito de base teria produzido uma saída limpa** — o serviço encerraria, o orquestrador o reiniciaria, e o sintoma seria *"reinicia de vez em quando"* em vez de *"parou há dezessete horas"*.

> *Um deadlock é pior que um crash exatamente por isso: o crash é visível e tem cura automática; o deadlock não tem nenhum dos dois.*

**Campo no domínio de runtime do `/devops`:**

```yaml
liveness_beyond_process:
  kind: heartbeat | healthcheck | progress_counter | none
  what_it_proves: string      # "o processo avança", não "o processo existe"
  silence_threshold: string
```

**`none` é resposta válida e visível.** O que não pode acontecer é a ausência ser **silenciosa** — porque a política de reinício *parece* cobrir liveness, e cobre só metade dela.

## 9. Medir antes de teorizar

O pipeline é rico em leitura: substrato canônico, ADRs, invariantes, âncoras. Um agente com esse material produz hipóteses **muito boas** — e o custo delas é baixo, o que as torna a primeira coisa a fazer.

Medido, duas vezes na mesma sessão:

| Caminho | Custo | Resultado |
|---|---|---|
| ler substrato e formar hipótese | ~4 leituras de arquivo | **errada** |
| imprimir o que a fronteira externa entrega | **1 teste de 30 s** | causa exata, em 3 linhas |

**A medição não era mais cara. Ela simplesmente não estava no roteiro.**

E o agravante que torna a hipótese perigosa: **uma hipótese boa é mais convincente que uma ruim, e portanto mais capaz de encerrar a investigação antes da medição.** No caso medido, a hipótese estava ancorada no ADR certo e foi derrubada por trinta segundos de instrumentação.

**Regra, no `/qa` e no fluxo de bugfix:**

> Antes de formar hipótese sobre comportamento observável, **produza a observação**. Se o sistema tem fronteira externa — praça, API, provedor —, imprimir o que ela de fato entrega custa minutos e decide o que horas de leitura não decidem.
>
> Registre a observação em `known_facts[]` **antes** de escrever qualquer `hypothesis`.

```yaml
known_facts:                  # o que foi MEDIDO
  - fact: string
    measured_by: string
hypotheses:                   # separado, e com estado
  - hypothesis: string
    grounded_in: string
    status: untested | confirmed | REFUTED
    refuted_by: string | null
```

**`REFUTED` é o valor que importa**, e não existe em formato nenhum hoje. *Uma hipótese refutada apagada some com a lição; mantida sem estado, mente.*

**E o corolário:** *uma hipótese bem fundamentada e uma medição de trinta segundos não são substitutos uma da outra — e quando discordam, é a medição que decide.*

**Promoção do instrumento descartável.** O instrumento que resolveu o bug medido nasceu descartável — um teste para imprimir faixas — e foi **promovido a portão** depois, com asserções. *Um instrumento que encontrou um defeito desta classe uma vez vai encontrá-lo de novo quando a fronteira externa mudar.* Nada no fluxo sugeria essa promoção; ela foi decisão de quem estava lá.

## 10. O plano é prosa; a fronteira é mecânica

O `impl-plan` declara `internal_slices[].scope` com o caminho de destino de cada fatia interna. **Nada compara esse caminho com as regras de fronteira do projeto.**

Medido: o plano declarou uma fatia interna com destino numa camada que a configuração do linter de arquitetura proíbe — com trinta linhas de comentário explicando por quê. **A fronteira venceu, corretamente**, e o custo foi descobri-lo na primeira compilação, depois de o plano ter passado por revisão.

> **Quando os dois discordam, quem está errado é sempre o plano** — e é barato dizer isso na hora de escrevê-lo.

`scope_verified_against` + `scope_conflict` no `impl-plan-schema`, e um passo no `/plan`: quando o projeto declara arquivo de fronteira de arquitetura, cada caminho declarado em `writes_to[]` é cruzado com ele. Conflito é registrado no plano e **recusado pelo `/task`**, não descoberto como erro de compilação três dias depois.

> **Nota de correção (v1.151.0) — esta seção descreveu por 26 releases um mecanismo que não existia.** Medido: o passo prometido tinha **zero ocorrências** em `skills/plan/SKILL.md` e em `agents/sdd/sdd-planner.md`; os dois campos estavam **indentados fora do item de lista** no schema, o que os tornava chaves do mapa `internal_slices` e não da fatia interna — *nenhum plano real poderia tê-los preenchido na posição certa, porque a posição certa não estava escrita*; o comentário do schema descrevia um campo `scope` inexistente (o declarado era `subsystem_scope`, que carrega subsistema, não caminho); e o finding era prometido ao `spec-review`, que **não lê `impl-plan`** e roda **antes** do `/plan`.
>
> A v1.151.0 liga as quatro peças: o campo de caminho passa a existir com o nome que o plugin já usa para isso (`writes_to[]`, o mesmo do `task-schema`), os dois campos entram no item de lista, o passo nasce no `sdd-planner` §2.6 e na `/plan` §7.1, e o leitor é o `/task` — quem consome o plano. *Uma doutrina sem produtor descreve uma intenção; o que ela promete ao leitor é um mecanismo.*

## Referências

- `_core/INSTRUMENT_CONTRACT.md` — o instrumento; este protocolo é sobre o **artefato executável**.
- `_core/VERIFICATION_CONTRACT.md` §8 e §11 — AST e superfície da varredura.
- `_core/EMPTY_EXTRACTION_INVARIANT.md` — `0 specs` nunca é `passou`.
