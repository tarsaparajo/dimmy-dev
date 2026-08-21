# Invariante do Produtor — o campo com leitor nasce com escritor (v1.121.0+)

**Tipo:** Invariante canônico do plugin.
**Consumidores:** todo schema que declara campo estruturado; todo detector, dimensão de gate e revisor que lê um; `self-improve` (etapa de impacto materializado); `/plugin-coherence-check` (Categoria AG, `--orphan-fields`).
**Introduzido em:** v1.121.0.

---

## O enunciado

> **Um campo declarado no schema, lido por um detector e escrito por ninguém não é um contrato — é um zero permanente.**
>
> E **um zero de detector é indistinguível de um zero de saúde.** O detector roda, encontra o conjunto vazio, e reporta verde. Ele reportará verde em qualquer projeto, para sempre, e o relatório é formalmente correto sobre o conjunto vazio — que é exatamente o problema.

## Por que a classe recorre

O plugin já a nomeou. Ela reapareceu em cinco campos distintos depois disso, e a razão é estrutural, não de disciplina: **o consumidor é a parte interessante de escrever.** Quem projeta um detector está pensando na pergunta que ele responde; o produtor parece uma consequência óbvia que "alguém já deve fazer". Ninguém faz.

Cinco instâncias medidas, todas com a mesma assinatura:

| Campo | Leitores | Escritores | Ocorrências no corpus |
|---|---|---|---|
| `residual_risks[].verification_state` | 1 dimensão de gate + 1 detector | **0** | **0 de 173** decisões congeladas |
| `absence_checked_against` | `absence_claim_contradicted` (`high`) | **0** | — |
| `suggested_actions[].owner_phase` | 3 skills, 2 schemas | **0** no motor | **0** num projeto 21 versões depois |
| `supersedes` / `invalidates` | catálogo de EdgeTypes | **0** capacidades | só via `manual_edges[]` à mão |
| `reviews/impl/{task-id}.md` | dimensão 7 do `/readiness launch` | contrato existe, **ausência nunca penalizada** | 0 relatórios / 255 tasks |

## As três exigências

### 1. Papéis cruzados, auditados

Todo campo estruturado tem quatro papéis rastreáveis: **declarado** (schema), **lido** (detector/gate/revisor), **escrito** (agente/skill/motor), **backfilled** (migração, quando o corpus anterior precisa dele). A Categoria AG do `/plugin-coherence-check` cruza os quatro:

| Finding | Severidade | O que pega |
|---|---|---|
| `field_read_not_written` | `high` | o caso canônico — leitor sem escritor |
| `field_written_not_read` | `medium` | o inverso: o produtor gasta trabalho que ninguém consome |
| `field_declared_no_role` | `medium` | declarado no schema e sem nenhum dos dois |

É a mesma mecânica de `--orphan-findings` (Categoria X, identificadores de finding) e `--orphan-enums` (Categoria Y, valores de enum), estendida ao terceiro papel que faltava: o **campo**.

### 2. O universo elegível, declarado

Um detector condicionado a um campo declara **quantos artefatos são elegíveis a tê-lo**. Quando `elegíveis > 0` e `populados == 0`, ele emite **`detector_operates_on_empty_set`** em vez de verde.

É o `EMPTY_EXTRACTION_INVARIANT` apontado para dentro: o detector é ele próprio uma extração cujo resultado vazio é semanticamente válido, e portanto precisa do segundo número.

> **O agravante da remediação retroativa.** Risco residual escrito *depois* do desfecho tende a ser aquele que já se sabe que não se materializou. O campo fica populado com itens por construção inofensivos, e o gate passa a reportar verde sobre um conjunto que **parece examinado e foi encenado** — pior que o vazio, que ao menos se lê como vazio. Por isso a exigência do campo é **date-gated** e a migração backfilla apenas o que é **mecanicamente derivável**, nunca o que exigiria julgamento.

### 3. O irmão de ausência

Toda dimensão de gate condicionada à existência de um artefato ganha um **finding-irmão de ausência**, com severidade menor que o finding de conteúdo ruim.

Sem ele, a consequência é sempre a mesma e sempre contra-intuitiva:

> **A postura mais fraca possível é a única que atravessa em silêncio.**
>
> Quem modela uma política e não a materializa leva `critical`. Quem **não modela política nenhuma** passa verde. Quem declara um risco residual não verificado é sinalizado; quem **nunca declarou risco** não é.

O incentivo que isso cria não é neutro: **ele premia não declarar.** E o caso extremo é literal — um agente diligente que note a lacuna pode gerar os 255 arquivos ausentes; eles ficam sintaticamente válidos, o gate fica verde, e a única informação que o artefato transmite (que houve revisão) é falsa. Um gate que olha só para veredito não distingue 255 revisões reais de 255 arquivos gerados.

## A regra de corpus legado

**Date-gate + backfill mecânico.** O campo novo só é *cobrado* em artefato criado a partir de vN — a data de criação já vive no frontmatter, e ela distingue **dívida legada** de **omissão nova**. A mesma release traz a varredura que preenche o que é derivável sem julgamento.

Endurecer um gate sem migrar o corpus troca uma falha **aberta** por uma **fechada**, e a fechada é pior de diagnosticar: nada explica ao operador que a causa é metadado ausente e não uma decisão de conteúdo.

## Superfícies

- `schemas/gates/{architecture,stack}-gate-schema.md` + `schemas/sdd/impl-plan-schema.md` — `residual_risks[]` ganha produtor.
- `agents/modeling/gate-architecture/`, `gate-stack/`, `agents/sdd/sdd-planner.md` — exigem o bloco no fecho.
- `skills/readiness/SKILL.md` — irmãos de ausência nas dimensões condicionadas.
- `schemas/sdd/task-schema.md` — `impl_review_ref`, espelhando `spec_review_ref`.
- `skills/plugin-coherence-check/SKILL.md` — Categoria AG.

## Referências

- `_core/EMPTY_EXTRACTION_INVARIANT.md` — o zero precisa de um segundo número.
- `_core/SELF_VERIFICATION_INVARIANT.md` — a regra 2 (gate que bloqueia por ausência) é o caso reflexivo desta.
- `_core/VERIFICATION_CONTRACT.md` §5 — `universe_source`/`universe_size`.
- `_core/DETECTOR_COMPARISON_INVARIANT.md` — um detector compara duas coisas estruturadas.

---

## O irmao de RUNTIME — o adapter que ninguem injeta (v1.143.0+)

Este invariante cobre **campos**: declarado / lido / escrito / backfilled. O mesmo raciocinio se aplica, **sem nenhuma adaptacao**, a **adapters** — e ali ele nao estava.

### O que foi medido

Tres ocorrencias independentes, encontradas por tres varreduras que nao se falaram:

| caso | o que existe | onde a cadeia para |
|---|---|---|
| adapter de MFA | implementacao completa, 17 testes, migracao com tabelas + triggers + RLS | o modulo do bounded context tem **18 linhas e zero imports de adapter**; os unicos chamadores estao em `.test.ts` |
| ACL de analytics | seis portoes de admissao, gate de CI proprio | o adapter **e** registrado no modulo, e o metodo do port tem **zero chamadores de producao** |
| gate de exclusao de dado pessoal | o gate existe e esta correto | verde **por vacuidade**, porque o caminho que ele protege nunca e percorrido |

```
adapter existe -> registrado no modulo -> metodo invocado -> o caso de uso roda
   caso 1 para AQUI ^                     caso 2 para AQUI ^
```

### A assimetria que torna isso invisivel

Um port **sem** adapter falha alto — e o padrao fail-loud que o plugin ensina bem, e ele funciona.

Um port **com** adapter que ninguem injeta **nao falha em lugar nenhum**: ele nunca e chamado, e a suite fica verde porque **a suite exercita o adapter diretamente**.

E o DoD nao pergunta. `launch_dod_incomplete` conta tasks `done`; **nao conta composicao**. Nos tres casos medidos o proprio codigo **declarava a lacuna num comentario honesto** — e em nenhum o comentario virou sinal.

> *Um zero de detector e indistinguivel de um zero de saude* — o enunciado deste invariante, aplicado a um adapter em vez de a um campo.

### Por que a cura nao e trivial, e por isso vale especificar

Uma cura que olhasse so **composicao** pegaria o caso 1 e deixaria o 2 passar; uma que contasse so **chamadores** faria o inverso.

**O sinal correto e ALCANCABILIDADE a partir de uma raiz de execucao:** o adapter e atingivel partindo de um entrypoint real — controller, cron, consumidor de fila, handler?

### Os campos

Toda task que materializa **adapter atras de port** declara, no DoD:

```yaml
    injected_at: string | null      # onde o adapter e composto (modulo, container, factory)
    reachable_from: [string]        # os entrypoints REAIS de onde ele e atingivel
    reachability_command: string    # o comando que produziu a lista — re-executavel
```

**Findings:**

| Finding | Severidade | Quando |
|---|---|---|
| `adapter_not_composed` | `high` | o adapter existe e `injected_at` e `null` — a cadeia para no primeiro elo |
| `port_method_never_invoked` | `high` | composto, e `reachable_from[]` vazio sem razao — a cadeia para no segundo |
| `reachability_unmeasured` | `medium` | os campos existem e `reachability_command` nao — *uma lista de alcancabilidade sem o comando que a produziu e uma afirmacao sobre o mundo que ninguem pode re-executar* (`ABSENCE_CLAIM_PROTOCOL`) |

**Contraprova:** adapter composto e alcancavel de pelo menos um entrypoint sai **calado**. E `reachable_from: []` **com razao escrita** (um adapter deliberadamente atras de flag desligada, por exemplo) tambem sai calado — *a diferenca entre "ainda nao ligado" e "esquecido" e a razao, e ela precisa estar escrita*.
