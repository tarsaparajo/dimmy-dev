---
name: stack-strategy
description: Stack & Infrastructure Strategy (v1.130.0+) — capacidade transversal opt-in que monta o DOSSIE DE EVIDENCIA que os gates decidem SOBRE, antes de qualquer decisao de stack. Varre o briefing e TODO o core/ (harness, system-planes, data-vision, devops, compliance, security, architecture-vision, solution-design, component-orchestration, benchmark) e enumera SLOTS DE DECISAO — os pontos onde uma escolha de materia precisa ser feita. Por slot, com pesquisa web real: padroes de arquitetura candidatos, inventario de dependencias, bibliotecas candidatas com maturidade, modelo de custo, postura de escala, caminho de migracao, prova de lock-in, carga operacional, restricao de compliance, aderencia de time. Pipeline de tres fases em turnos separados (recon -> run por slot -> synthesize). A sintese entrega o veredito por slot COM A PREMISSA NOMEADA, mais a postura de migracao — e os seams que a fase 1 precisa ter para a migracao nao ser reescrita. Hoje o Stack Gate faz a propria pesquisa INLINE, no meio da decisao: o mesmo defeito de passada unica sobre substrato grande, agora no ponto de nao retorno. Declara WebSearch/WebFetch. non_binding_upstream — os gates continuam sendo os unicos pontos de congelamento; este dossie e o que eles LEEM (findings stack_strategy_canonical_not_consulted no Architecture Gate e no Stack Gate).
argument-hint: "[recon | run | run <slot-id> | synthesize | status]"
non_user_invocable: false
protocol_skill_role: public_invocable
allowed-tools: [Read, Write, Edit, Glob, Grep, Bash, WebSearch, WebFetch]
---

# /stack-strategy — Stack & Infrastructure Strategy

## Contexto

O operador quer que a decisão de stack seja tomada **com o dossiê na mão**. Materialização em `core/stack-strategy/`. `non_binding_upstream`: os gates continuam sendo os únicos pontos de congelamento — este dossiê é o que eles **leem**.

**O defeito que ela fecha.** Hoje o Stack Gate faz a própria pesquisa **inline**, no meio da decisão: quinze lentes de matéria, um substrato grande, uma passada só — o mesmo modo de falha que o `_core/RECONNAISSANCE_PROTOCOL.md` nomeia, agora **no ponto de não retorno**. Um gate que pesquisa enquanto decide aprofunda o slot que apareceu primeiro e ratifica o resto.

> **Pesquisar e decidir são atos diferentes, e misturá-los é o que faz uma escolha de stack parecer inevitável.** Quando a evidência chega junto com o veredito, ninguém consegue distinguir *"investigamos e esta é a melhor"* de *"foi a primeira que apareceu e nada a contradisse"*.

## A fronteira (o que evita duplicar três capacidades vizinhas)

| Capacidade | Verbo |
|---|---|
| `/devops` | descreve a **postura de entrega** — como sobe, como opera |
| **`/stack-strategy`** | monta o **dossiê de evidência** que o gate decide *sobre* |
| **Architecture Gate** | **congela a FORMA** |
| **Stack Gate** | **congela a MATÉRIA** |

O `/devops` diz *"queremos GitOps com promoção por ambiente"*; este diz *"para essa postura, estes três caminhos, com este custo, esta maturidade e este lock-in"*; o Stack Gate escolhe **um**, e o ADR é dele.

## As três fases (cada uma em turno separado)

### R0 — `recon`: enumerar os slots de decisão

Varre o briefing **e todo o `core/`** e enumera os **slots de decisão** — os pontos onde uma escolha de matéria precisa ser feita, cada um ancorado no substrato que o exige. Por slot, as linhas de investigação:

| `kind` | O que a linha pergunta |
|---|---|
| `architecture_pattern_survey` | que padrões resolvem isto, e sob que premissa cada um |
| `dependency_inventory` | do que isto depende, e o que depende disto |
| `library_candidates` | as bibliotecas/serviços candidatos concretos |
| `maturity_check` | idade, cadência de release, tamanho da comunidade, sinal de abandono |
| `cost_model` | o que custa, em que unidade, e como escala com o uso |
| `scale_posture` | até onde vai sem reescrita, e **o que quebra primeiro** |
| `migration_path` | como se sai daqui depois, e o que precisa existir **hoje** para poder sair |
| `lock_in_probe` | o que fica preso, e quanto custa soltar |
| `operational_burden` | quem opera isso às três da manhã, e com que ferramenta |
| `compliance_constraint` | que obrigação regulatória restringe a escolha |
| `team_fit` | o que a equipe já sabe, e o custo de aprender o resto |
| `web_research` | a pergunta que só a web responde |

**Termina no human-gate**: `universe_size`, a lista com prioridade, e o operador confirma, reprioriza e dispensa.

### Execução — `run`: um slot por rodada

Pesquisa web real por slot. Produz o dossiê com os candidatos, a evidência datada e a **matriz de trade-off** — nunca um vencedor. *Escolher é do gate.*

### Síntese — `synthesize`: o veredito por slot e a postura de migração

`_synthesis.md` com, por slot, a **recomendação com a premissa nomeada** (a frase que, se cair, derruba a recomendação junto) e a **postura de migração**: começar aqui, sair para ali quando tal condição — e **os seams que a fase 1 precisa ter** para a migração não ser reescrita.

## Regras

- **Não decide.** `non_binding_upstream`. A recomendação vem **com a premissa nomeada**; o ADR é do gate. *Uma recomendação sem a premissa que a sustenta é um palpite com formatação melhor.*
- **Disciplina de fonte.** Toda afirmação sobre biblioteca, serviço ou preço carrega `source_url` + `observed_at` + `confidence` — a mesma regra do `/benchmark`, pela mesma razão: **preço e maturidade envelhecem**, e um dossiê de stack desatualizado decide errado com convicção.
- **Sinal, não escolha.** Os `_stack-signals.md` e `_platform-signals.md` das capacidades irmãs são **insumo declarado** deste dossiê, com a origem preservada — nunca absorvidos em silêncio.
- **Escrita ubíqua.** Slots são nomeados com termos de `core/ontology/`.
- **Para na materialização.** Sugere `/canonize core/stack-strategy/`.

## Comandos de exemplo

```
/stack-strategy recon        # enumera os slots de decisao
/stack-strategy run          # um slot por rodada, com pesquisa web
/stack-strategy synthesize   # veredito por slot + postura de migracao + seams
/stack-strategy status       # as duas contagens
```

## Pré-condições

- Briefing populado. Recomendado **antes** do Architecture Gate e canonizado **antes** do Stack Gate.
- Acesso à web para `run`.

## Referências

- `skills/stack-strategy-method/SKILL.md` — o método.
- `_core/RECONNAISSANCE_PROTOCOL.md` — o registro e as duas contagens.
- `_core/STRATEGIC_ARCHITECTURAL_CHOICES.md` — as 14 camadas que o Architecture Gate decide.
- `_core/ABSENCE_CLAIM_PROTOCOL.md` — a proveniência.
