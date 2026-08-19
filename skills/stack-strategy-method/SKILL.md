---
name: stack-strategy-method
description: "Skill protocolar canonica (v1.130.0+) da metodologia do Stack & Infrastructure Strategy — a pipeline de tres fases (R0 slots de decisao, execucao por slot com pesquisa web, sintese com veredito + postura de migracao + seams), o catalogo de 12 dimensoes de investigacao, o litmus do slot, a matriz de trade-off, a REGRA DA PREMISSA NOMEADA (uma recomendacao sem a premissa que a sustenta e um palpite com formatacao melhor), a disciplina de fonte e os anti-padroes. Consumida internamente por stack-strategy-writer. NAO invocavel diretamente. Reusa o RECONNAISSANCE_PROTOCOL (registro), o ABSENCE_CLAIM_PROTOCOL (proveniencia), o benchmark-method (disciplina de fonte) e o STRATEGIC_ARCHITECTURAL_CHOICES (as 14 camadas) como BIBLIOTECA."
non_user_invocable: true
protocol_skill_role: internal_canonical_reference
---

# Skill Protocolar — Stack Strategy Method

**Tipo:** Skill protocolar interna, nao invocavel diretamente.
**Consumidor primario:** `stack-strategy-writer`.
**Biblioteca reusada (nao forkada):** `_core/RECONNAISSANCE_PROTOCOL.md`, `_core/ABSENCE_CLAIM_PROTOCOL.md`, `_core/STRATEGIC_ARCHITECTURAL_CHOICES.md` (as 14 camadas), `skills/benchmark-method/SKILL.md` §4 (a disciplina de fonte), `skills/deepen-opacity-classes/SKILL.md` (o card).
**Consumidores do produto:** `architecture-gate` e `stack-gate` (entrada primaria apos `/canonize`), Lentes 23/25/19/22/3/12/21.

---

## 1. Filosofia canonica

O dossie de stack **nao escolhe**. Ele **instrui a escolha**.

**Pesquisar e decidir sao atos diferentes**, e misturá-los e o que faz uma escolha de stack parecer inevitavel: quando a evidencia chega junto com o veredito, ninguem consegue distinguir *"investigamos e esta e a melhor"* de *"foi a primeira que apareceu e nada a contradisse"*. O Stack Gate hoje faz as duas coisas na mesma passada — sobre quinze lentes de materia e um `core/` inteiro —, e o resultado e a mesma degradacao que o `RECONNAISSANCE_PROTOCOL` nomeia, **no ponto de nao retorno**.

**A fronteira:**

| Eixo | `/devops` | **`/stack-strategy`** | Architecture Gate | Stack Gate |
|---|---|---|---|---|
| Verbo | descreve a **postura de entrega** | monta o **dossie de evidencia** | **congela a FORMA** | **congela a MATERIA** |
| Saida | posturas + invariantes de entrega | slots + candidatos + trade-offs + premissas | ADRs de forma | ADRs de materia |
| Vincula? | nao | **nao** | **sim** | **sim** |

---

## 2. O litmus do slot de decisao

Entra o ponto onde **uma escolha de materia precisa ser feita e ha mais de um caminho defensavel**.

> *Se so existe um caminho, nao e slot — e consequencia.* E se a escolha nao muda nem custo, nem operacao, nem o que da para fazer depois, tambem nao e slot: e preferencia, e preferencia nao merece rodada.

O slot e **ancorado**: cada um nasce de uma exigencia declarada no substrato (`source_anchor`), nunca de um checklist generico de infraestrutura. *Um slot sem exigencia que o justifique e uma tecnologia procurando um problema.*

---

## 3. As tres fases

### R0 — os slots (`recon`)

Varre o briefing **e todo o `core/`**: `harness`, `system-planes`, `data-vision`, `devops`, `compliance`, `security`, `architecture-vision`, `solution-design`, `component-orchestration`, `benchmark`. Enumera os slots; por slot, escreve as linhas que **aquele** slot pede, do catalogo — **semente, nao gaiola**:

`architecture_pattern_survey`, `dependency_inventory`, `library_candidates`, `maturity_check`, `cost_model`, `scale_posture`, `migration_path`, `lock_in_probe`, `operational_burden`, `compliance_constraint`, `team_fit`, `web_research`.

**Os `_stack-signals.md` e `_platform-signals.md` das capacidades irmas entram como insumo DECLARADO**, com a origem preservada (`signal_origin`). Absorve-los em silencio apagaria a diferenca entre *"o operador escolheu"* e *"foi mencionado de passagem"* — que e exatamente a distincao que o `signal_class` do `/devops` existe para carregar.

### Execucao — um slot por rodada (`run`)

Pesquisa web real. Produz, por slot, a **matriz de trade-off**: candidatos nas linhas, as dimensoes investigadas nas colunas, cada celula com evidencia datada.

**Nunca um vencedor no dossie do slot.** O dossie mostra o campo; a recomendacao so aparece na sintese, e vem com a premissa. *Coroar um candidato dentro do dossie e decidir com passos extras.*

### Sintese — o veredito (`synthesize`)

Por slot: a **recomendacao com PREMISSA NOMEADA** e a **postura de migracao**.

---

## 4. A regra da premissa nomeada

Toda recomendacao carrega:

```yaml
recommendation:
  slot_id: string
  candidate: string
  premise: string              # a frase que, se cair, derruba a recomendacao junto
  premise_falsifier: string    # o que faria a premissa cair, e como se perceberia
  runner_up: string            # o segundo, e sob que premissa ELE ganharia
  reversal_cost: low | medium | high | irreversible
```

> **Uma recomendacao sem a premissa que a sustenta e um palpite com formatacao melhor.** *"Postgres"* nao e uma recomendacao; *"Postgres, porque a premissa e que o volume fica abaixo de X e que a equipe nao tem operador dedicado — se qualquer uma cair, o runner-up passa a frente"* e.

E o que torna o dossie **reabrivel**: quando a premissa cai (`_core/REOPENING_VOCABULARY_PROTOCOL.md`, `reason_for_revision: premise_ceased`), o gate sabe **exatamente** o que reabrir, em vez de reabrir tudo ou nada.

---

## 5. A postura de migracao e os seams

O caso comum e legitimo: *comecar num PaaS gerenciado e migrar para infra propria quando o custo virar.* Isso nao e indecisao — **e uma decisao com data**.

```yaml
migration_posture:
  slot_id: string
  start_with: string
  move_to: string
  trigger: string              # a CONDICAO, nao a data — "quando o custo mensal passar de X"
  seams_required: [string]     # o que a FASE 1 precisa ter para a migracao nao ser reescrita
  cost_if_seam_absent: string
```

**`seams_required` e o campo load-bearing.** Uma postura de migracao sem os seams declarados nao e um plano: e uma intencao, e intencao nao sobrevive ao primeiro prazo. *O custo de migrar depois e decidido hoje, quando ainda nao parece caro decidir errado.*

Os seams aqui sao **de matéria** (adapter de fornecedor, fronteira de driver, contrato de storage); os seams **de capacidade** sao do `/launch-strategy`. As duas capacidades se referenciam por `seam_id`.

---

## 6. Disciplina de fonte

Identica a do `benchmark-method` §4, e pela mesma razao. Toda afirmacao sobre biblioteca, servico ou preco carrega `source_url` + `observed_at` + `confidence`; toda afirmacao de ausencia (*"nao existe driver para X"*) carrega comando, data, denominador e contra-teste.

> **Preco e maturidade envelhecem.** Um dossie de stack desatualizado nao erra com duvida: ele **decide errado com conviccao**, porque um numero escrito parece medido mesmo quando e lembrado.

---

## 7. Materializacao

- `core/stack-strategy/` + `README.md` + `_recon.md` (estaveis).
- Por slot: `core/stack-strategy/{slot-id}/stack-strategy-{run-id}/_dossier.md` (rodada datada imutavel).
- `core/stack-strategy/_synthesis-{run-id}/_synthesis.md`.
- Run-id fs-safe; P19 a 50 kB (`fragment_axis: "## {dimensao}"`).
- **Para na materializacao**; sugere `/canonize`.

---

## 8. Verificacao + anti-padroes

**Verificacao (antes de fechar a sintese):**
- Toda recomendacao tem `premise` **e** `premise_falsifier`.
- Toda `migration_posture` tem `seams_required` nao-vazio (ou a declaracao de que nao ha migracao prevista).
- Toda afirmacao sobre produto de terceiro tem `source_url` + `observed_at`.
- Todo slot tem `source_anchor` no substrato.
- As duas contagens: *"N slots enumerados, M com dossie"*.

**Anti-padroes:**

- **Pesquisar dentro da decisao.** O defeito de origem. Mitigacao: esta capacidade inteira.
- **Slot sem exigencia.** Tecnologia procurando problema. Mitigacao: `source_anchor` obrigatorio.
- **Recomendacao sem premissa.** Palpite com formatacao melhor — e, pior, **irreabrivel**: quando o mundo muda, ninguem sabe o que revisitar.
- **Coroar candidato no dossie do slot.** E decidir com passos extras. A recomendacao mora na sintese.
- **Postura de migracao sem seams.** Intencao, nao plano. *O custo de migrar depois e decidido hoje.*
- **Absorver sinal sem origem.** Apaga a diferenca entre escolha do operador e mencao de passagem.
- **Numero de custo sem fonte.** Um numero escrito parece medido mesmo quando e lembrado.
- **Decidir.** Os gates congelam. Este dossie e o que eles leem.

---

## 9. Referencias cruzadas canonicas

- `_core/RECONNAISSANCE_PROTOCOL.md`, `_core/ABSENCE_CLAIM_PROTOCOL.md`, `_core/REOPENING_VOCABULARY_PROTOCOL.md` (`premise_ceased`).
- `_core/STRATEGIC_ARCHITECTURAL_CHOICES.md` — as 14 camadas de forma.
- `skills/benchmark-method/SKILL.md` §4 — a disciplina de fonte.
- `skills/launch-strategy-method/SKILL.md` — os seams de **capacidade** (aqui sao de **materia**).
- `skills/devops-delivery-domains/SKILL.md` — a postura de entrega que este dossie serve.
