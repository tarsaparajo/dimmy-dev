---
name: launch-strategy
description: Launch & Evolution Strategy (v1.131.0+) — capacidade transversal opt-in que recorta um briefing maduro em INCREMENTOS de lancamento sem que o que ficou para depois vire retrabalho. Varre o briefing e o core/ e enumera as capacidades candidatas a recorte; investiga cada uma numa rodada propria (acoplamento, dependencia de dados, candidato a seam, valor para o usuario, pre-condicao regulatoria, implicacao de stack, custo de adiar, risco de sequencia); e materializa o _launch-map.md com increments[] (LAUNCH + EVOLUTION-1..n), seams[] (adapter | extension_point | schema_slot | event_contract | flag | boundary) e deferred_capabilities[] com pre-condicoes. O seam e o coracao: uma capacidade adiada SEM o seam que a receba nao foi adiada — foi cortada, e alguem vai descobrir isso reescrevendo. non_binding_upstream com CONTRATO DE CONSUMO FORTE: o mapa nao escreve escopo no metadata.yaml nem no grafo (quem congela sao o Architecture Gate e o Stack Gate), mas quando canonizado e entrada obrigatoria das lentes e dos dois gates, e nasce o finding deferred_capability_without_seam (high). Pipeline de tres fases em turnos separados (recon -> run -> synthesize, a sintese com 2-3 propostas de recorte e human-gate).
argument-hint: "[recon | run | run <capability-id> | synthesize | status]"
non_user_invocable: false
protocol_skill_role: public_invocable
allowed-tools: [Read, Write, Edit, Glob, Grep, Bash]
---

# /launch-strategy — Launch & Evolution Strategy

## Contexto

O caso é concreto e comum: **um briefing maduro descreve uma plataforma robusta, e o operador quer lançar alguns módulos agora** — sem retrabalho, e com a stack certa desde o início. Materialização em `core/launch-strategy/`.

**O que o plugin não tinha.** A pipeline sabe modelar o produto **inteiro** e sabe cortar **fatias de entrega** (SDD, muito depois dos gates). Entre os dois não havia nada: nenhum lugar onde se decide **o que entra no primeiro lançamento e o que fica para depois** — e, sobretudo, **o que o primeiro lançamento precisa construir para o depois entrar limpo**.

> **Uma capacidade adiada sem o seam que a receba não foi adiada: foi cortada.** E ninguém descobre isso no momento do corte — descobre-se meses depois, reescrevendo, quando o custo já é irreversível e a decisão original já foi esquecida.

## O seam

O termo é de Michael Feathers: **o ponto onde se pode alterar o comportamento do sistema sem editar naquele ponto**. Aqui ele é o compromisso concreto que o incremento 0 assume em nome dos incrementos futuros.

| `kind` | O que é |
|---|---|
| `adapter` | a fronteira atrás da qual o fornecedor/implementação pode trocar |
| `extension_point` | o ponto declarado onde comportamento novo se pluga |
| `schema_slot` | o campo, tabela ou namespace reservado desde já |
| `event_contract` | o evento emitido hoje que o consumidor de amanhã vai ouvir |
| `flag` | a chave que liga a capacidade quando ela chegar |
| `boundary` | a fronteira de módulo que impede o acoplamento que hoje seria mais rápido |

Cada seam declara `required_by_increment` (**qual** incremento futuro depende dele — *um seam sem beneficiário nomeado é over-engineering com vocabulário melhor*), `stack_implication` (o que ele exige do Stack Gate) e `cost_if_absent`.

## As três fases (cada uma em turno separado)

### R0 — `recon`: enumerar as capacidades candidatas a recorte

Varre o briefing e o `core/`. Por capacidade, as linhas de investigação:

| `kind` | A pergunta |
|---|---|
| `coupling_probe` | do que isto depende, e o que depende disto |
| `data_dependency` | que dado isto precisa existir antes, e que dado ele origina |
| `seam_candidate` | **se ficar para depois, onde ele entra?** |
| `user_value_probe` | o produto serve alguém sem isto? |
| `regulatory_precondition` | há obrigação que impede lançar sem isto |
| `stack_implication` | o que isto exige da matéria, agora ou depois |
| `deferral_cost` | o que custa adiar — e o que custa **não** adiar |
| `sequence_risk` | que ordem torna a outra ordem cara |

### Execução — `run`: uma capacidade por rodada

Responde as linhas e propõe os seams que aquela capacidade exigiria se fosse adiada.

### Síntese — `synthesize`: as propostas de recorte

**2-3 opções de recorte**, cada uma com os trade-offs explícitos — nunca uma. *Apresentar um recorte único transforma uma decisão de produto em fato consumado.* Human-gate; o operador escolhe, e só então o `_launch-map.md` final é materializado.

## O contrato de consumo (não-vinculante, com dentes)

O mapa **não** escreve escopo no `metadata.yaml` nem no grafo. Quem congela continua sendo o **Architecture Gate** e o **Stack Gate**.

Mas quando **canonizado**, ele é entrada obrigatória: as lentes e os dois gates o consomem, e nasce o **`deferred_capability_without_seam` (`high`)** — uma lente que modela capacidade de incremento diferido **sem declarar o seam** que a sustenta. *É assim que o mapa governa sem quebrar o invariante:* ele não decide o escopo, ele **cobra a coerência** de quem decide.

## Regras

- **Não congela escopo.** `non_binding_upstream`. O recorte é decisão do operador no human-gate da síntese.
- **Não é roadmap nem cronograma.** Não há data, não há estimativa. `increments[]` é **ordem com dependência**, não calendário.
- **Todo seam tem beneficiário nomeado.** Sem `required_by_increment`, é over-engineering com vocabulário melhor.
- **Toda capacidade diferida tem seam ou razão declarada** de por que não precisa. O silêncio aqui é o defeito.
- **Escrita ubíqua.** Capacidades nomeadas com termos de `core/ontology/`.
- **Seams de matéria são do `/stack-strategy`** — referenciar por `seam_id`, nunca duplicar.

## Comandos de exemplo

```
/launch-strategy recon        # enumera as capacidades candidatas a recorte
/launch-strategy run          # uma capacidade por rodada
/launch-strategy synthesize   # 2-3 propostas de recorte + human-gate + o _launch-map.md
/canonize core/launch-strategy/
```

## Pré-condições

- Briefing populado. Recomendado **antes** do Architecture Gate.
- `core/stack-strategy/` quando existir — os seams de matéria vêm de lá.

## Referências

- `skills/launch-strategy-method/SKILL.md` — o método.
- `_core/RECONNAISSANCE_PROTOCOL.md` — o registro.
- `skills/stack-strategy-method/SKILL.md` §5 — os seams de matéria.
