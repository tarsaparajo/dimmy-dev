# Contrato de Instrumento — um verde que não pode virar vermelho não é evidência (v1.124.0+)

**Tipo:** Protocolo canônico do plugin. Estende `_core/VERIFICATION_CONTRACT.md`.
**Consumidores:** `/task`, `/implement`, `/qa`, `/review`, `impl-executor`, `impl-reviewer`, `qa-executor`, `sdd-planner`, `/readiness`.
**Introduzido em:** v1.124.0.

---

## O enunciado

> **Um instrumento é uma medição com janela, universo, superfície e capacidade de errar.**
>
> O schema modelava o instrumento como se ele fosse **atemporal, universal e infalível**. Nenhuma das três é verdade, e cada uma produziu medição em campo.

## 1. Janela — o instrumento só decidível dentro da própria execução

```
git diff --unified=0 | rg -i '<padrão-proibido>'
```

Durante a task, isso varre as mudanças não commitadas: exatamente o alvo. **Depois do commit, o working tree está limpo e o comando varre o conjunto vazio** — devolvendo o mesmo resultado do sucesso, por uma razão completamente diferente.

Medido: dois instrumentos de uma fatia fechada, re-executados hoje, devolvem vazio; re-executados contra a **janela real**, um deles devolve um acerto — o falso-positivo que a task havia registrado à época.

**Campos:** `reproducible` marca o instrumento **de momento**, para que a auditoria futura saiba que aquela atestação **não tem como ser reconferida**, em vez de tentar e concluir errado. `range_from` é obrigatório quando o `instrument` contém `git diff` sem range. *Um instrumento cuja resposta depende do relógio precisa declarar o relógio.*

## 2. O comando que de fato rodou

Nada **ligava** o campo `instrument` ao resultado registrado. Quando o executor descobre, durante a task, que o comando precisa de um ajuste, o padrão observado é: ajustar na execução, registrar o resultado, **deixar o `instrument` original intacto**.

O artefato fica com `instrument` dizendo o comando A e o resultado sendo do comando B, e **nada declara que são diferentes** — de modo que **o campo que qualquer ferramenta automatizada leria é o que não foi executado**.

**A divergência é legítima; o silêncio não.** `instrument_as_run`.

## 3. Três estados, nunca dois

Ferramentas de busca modernas distinguem **`0` = achou · `1` = não achou · `≥2` = erro**. O plugin tratava a saída como binária, e nenhum exemplo distinguia `1` de `2`.

**Demonstrado, não hipotético:** um instrumento usava *look-ahead* numa ferramenta cujo motor de regex não o suporta. **O padrão nunca compilou — a busca nunca rodou.** Combinado com um fallback que emite a palavra de aprovação, o erro virou aprovação e o item fechou verde.

**E o resultado estava certo por acidente.** A varredura corrigida devolve o mesmo veredito; nada downstream ficou errado — e ele **passou por QA justamente porque o número batia**.

> **O defeito não é o resultado. É o instrumento não ter tido capacidade de errar. Um verde que não pode virar vermelho não é evidência; é um literal.**

**Campo:** `exit_code_semantics` — como o `predicate` lê cada um dos três estados. E a proibição sintática do `<cmd> || echo '<literal-do-predicate>'` sai de aviso e vira **recusa no ato da escrita**, com o mesmo peso do `red_proven`.

**Por que a proibição sintática e não a varredura de migração.** A cura anterior era um passo de migração (*"rode a receita antes de tudo"*) — **retroativa por desenho**, alcança só o que já foi escrito, e o padrão continua aceito no momento em que é criado. Medido: 7 instrumentos reais em campo, **6 numa única fatia**, e **6 de 6 ecoando exatamente a palavra que o próprio `predicate` procurava**. Não é um instrumento defeituoso — **é a forma como uma fatia inteira escreveu os seus negativos**, com o bug-log registrando **um**.

## 4. Universo e superfície

`scope_declared` × `scope_measured`: **um detector que declara "o pacote" e mede "1 arquivo" mente sobre a própria cobertura**, e a divergência é mecânica de detectar.

Medido, três ocorrências na mesma sessão:

| Detector | Escopo inicial | Escopo correto | Razão |
|---|---:|---:|---|
| varredura de literal proibido | 1 arquivo, 9 funções | **5 arquivos, 47 funções** | um literal noutro arquivo do pacote passaria |
| conferência de itens de decupagem | (por leitura) | **20 itens pela AST** | pegou **4 ausentes na estreia** |
| varredura de vocabulário | texto cru | AST | achava a marca **dentro de comentário** |

**O primeiro é o mais instrutivo:** o detector foi escrito olhando o arquivo onde o problema poderia estar — que é o arquivo onde o autor **acabou de tomar cuidado**. *Um detector que olha onde o defeito já está só pega o defeito que já foi corrigido.*

O segundo é a prova de que a disciplina vale: o detector mecânico **achou quatro itens ausentes na primeira execução**, sobre uma implementação que o autor considerava completa. Uma tabela conferida a olho teria passado.

**Campos:** `scan_surface`, `unit_of_measure`, `excludes_self`, `empty_extraction_guard`.

## 5. O contra-teste do discriminador

O contrato de verificação exige `universe_source` e `universe_size` — e **não exige nada sobre a especificidade do discriminador**. É aí que o erro nasce.

Medido: uma varredura verificava se cada artefato com vocabulário obsoleto de um eixo tinha declaração de revisão. O regex de declaração incluía marcadores genéricos (uma data, um nome de campo), e artefatos com declaração de **outro** eixo casavam. Cobertura reportada **100%**; real, **88%**. Repetido no eixo seguinte: **43 falsos positivos**.

> **Quando o discriminador de uma varredura é mais amplo que a propriedade que ela mede, a varredura confirma a si mesma** — e falha para o lado do verde, que é o lado em que ninguém audita.

**Campo:** `discriminator_counter_test` — um item que **sabidamente não tem** a propriedade e que a varredura precisa **recusar**. É a mesma disciplina de injeção de defeito que o plugin já exige para testes (*"injetar defeito é o único jeito de distinguir 'a verificação passou' de 'a verificação não olhou'"*), estendida às **varreduras de substrato**.

## 6. A população pode mudar de endereço

Instrumentos referenciam caminhos literais. O plugin tem operações que **movem** artefatos em massa — merge de branch para trunk, fragmentação P19, renomeação on-canonization — e **nenhuma reconcilia os caminhos dentro dos campos `instrument`**.

Medido: um instrumento varria um diretório de branch com **3 arquivos**; após o merge, o corpus real da mesma fatia tinha **16**. **O instrumento cobria 19% do que afirmava cobrir**, e não havia sinal disso — o caminho antigo ainda existia, com os 3 arquivos antigos, então **nem erro de path aparecia**.

O rebuild já sabe quando um artefato muda de path (`node_previous_paths`). Estender a reconciliação aos caminhos literais dentro de `instrument` fecha a classe; enquanto isso, `scope_declared`/`scope_measured` a torna visível.

## 7. `executions[]` sob qualquer `attestation_kind`

Quando uma regra do plugin muda e torna legado um instrumento de fatia **fechada**, havia exatamente duas saídas ruins:

- **reescrever o instrumento** — apaga o registro do que de fato foi executado, que é o valor de uma task fechada;
- **não fazer nada** — deixa o defeito no lugar.

O slot certo existia e vivia **atrás de uma porta que a situação proibia abrir**: `executions[]` só valia sob `attestation_kind: differential`, e mudar o `attestation_kind` de um item fechado **é tocar o item**.

**O que os projetos fazem no lugar: inventam.** Foram observadas, num único conjunto de artefatos, **quatro estruturas append-only distintas para o mesmo propósito**, três delas declaradas como campos inventados — cada uma com nome e formato próprios, todas fora do schema, **nenhuma legível por ferramenta**.

> *Uma re-execução é uma re-execução, independentemente de como o item fechou originalmente.*

## 8. O CI também é instrumento

`continue-on-error` **não esconde falha** — é escolha legítima para job pesado. O defeito é que ele **colapsa dois estados distintos no mesmo relatório de sucesso**:

- *"rodou e falhou, e nós aceitamos"* — informativo, útil;
- *"rodou, falhou, e ninguém olhou nunca"* — o caso medido, **por meses**.

Medido: um job de acessibilidade com `continue-on-error: true` **desde a criação**, executado pela primeira vez numa auditoria: `2 failed / 9 passed`, duas violações de contraste com impacto `serious`, numa regra de nível AA. O projeto tinha, em documento de decisão, o rebaixamento da alegação de AAA para *"AA sistêmico verificado em CI como gate bloqueante"*, com a pré-condição escrita: *"medir primeiro, flipar depois"*. **A medição mostrou que a alegação já rebaixada também não se sustentava.**

O plugin tem doutrina forte contra o gate **que não detecta**. Não tinha nenhuma contra o gate **que detecta e cujo resultado ninguém lê**.

**Regra:** job `continue-on-error` declara `last_known_result` e a data, e o `/readiness` reporta *"N jobs não-bloqueantes cujo último resultado conhecido é anterior a X"* — ou, mais forte, *"N jobs não-bloqueantes que **nunca** tiveram resultado lido"*. É a doutrina das duas contagens, aplicada ao CI.

**E o irmão mais barato:** um runner **sem specs** sai verde. Medido: um app declarava `test:smoke` no `package.json` e tinha **zero** arquivos de spec — `0 specs` nunca é `passou`. É a mesma família de `sweep_zero_without_crosscheck`, aplicada a runner de teste em vez de varredura de texto: **o contrato existe e o escopo dele não alcançava o CI.**

## Referências

- `_core/VERIFICATION_CONTRACT.md` — §3 (a proibição sintática), §5 (universo), §8 (AST), §10-§11 (unidade e superfície).
- `_core/EMPTY_EXTRACTION_INVARIANT.md` — o zero precisa de um segundo número.
- `_core/DETECTOR_COMPARISON_INVARIANT.md` — os dois lados da comparação são estruturados.
- `_core/ABSENCE_CLAIM_PROTOCOL.md` — o contra-teste do discriminador vale igual para a afirmação de ausência.

---

## §6-bis — o `continue-on-error` DENTRO do `needs:` de um gate (v1.143.0+)

O §6 trata o job **isoladamente**: um job com `continue-on-error` colapsa *"aceitamos a falha"* e *"ninguem olhou nunca"* no mesmo relatorio de sucesso, e por isso precisa declarar `last_known_result` + data.

**Ha um modo de falha mais forte, e o contrato nao o alcancava.** Medido em campo:

```yaml
needs: [type-errors, lint-errors, vitest, secret-scan, boundary-lint, python-fleet]
#                                                                    ^ continue-on-error: true
```

O agregador e o gate que **bloqueia merge** — o *required context*. Um de seus insumos **nunca pode reportar `failure`**.

> **O gate obrigatorio passa a afirmar mais do que mediu.** E isso e mais forte que *"ninguem olhou nunca"*: aqui **alguem olha, o relatorio e verde, e o verde e um required context que autoriza o merge**. No caso medido, o job em questao executava o teste de um controle de seguranca P0.

E o proprio workflow do projeto advertia sobre isso **num comentario** — o que confirma que o operador percebeu e que **o plugin nao tinha onde registrar a percepcao**.

### Um agravante estrutural adjacente, tambem generico

Um workflow inteiro **sem job agregador** nao pode avermelhar nada, mesmo com todos os `continue-on-error` removidos. *A ausencia de agregador e indistinguivel, no relatorio, de um agregador verde.*

### As duas asserções, verificaveis por leitura estatica

1. **Nenhum job `continue-on-error: true` pode aparecer no `needs:` de um job declarado como gate.** Se aparecer -> **`gate_needs_soft_job` (`critical`)** — *o gate afirma o que nao mediu*.
2. **Todo workflow cujos jobs produzem evidencia declara um agregador**, ou declara-se explicitamente informativo -> **`workflow_without_aggregator` (`medium`)**. Sem isso, *"informativo" e "quebrado" tem o mesmo relatorio*.

**Contraprova:** workflow com agregador cujos `needs` sao todos jobs duros sai **calado**; workflow declarado informativo tambem.
