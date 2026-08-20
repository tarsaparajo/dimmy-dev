---
name: wave-distill
description: Wave Distillation (v1.133.0+) — os tres estagios que rodam ANTES do DAG de cada onda de modelagem, para que a onda saiba o que deveria cobrir antes de comecar a cobrir. W0 `distill` inventaria os alvos do briefing que caem na esfera tematica daquela onda, com DUAS passadas de eixos diferentes (contra-cheque obrigatorio, porque briefing em prosa nao e mecanicamente enumeravel) e classificacao fechada por alvo. G `gate` e o recorte com suspensao real — alvo dispensado nao e relido por lente nenhuma. W1 `substrate` consolida um substrato NAO-DECISORIO por alvo (o molde e o sdd-substrate) e resolve as relacoes intra-onda contra a LENS_RELATION_MATRIX, declarando a ordem das lentes e o contrato de chaves entre elas. W2 `verdict` fecha com revisao adversarial de CONTEXTO FRESCO. O inventario vira o universe_source do _dag.md, dos 32 agentes de lente e do coverage_gaps do wave-reviewer — que ate a v1.132.0 construia o universo no ato de varrer. Instancia o DISTILLATION_PROTOCOL; doutrina por onda em MODELING_PORTAL/waves/wave-N/intake-profile.md.
argument-hint: "[<N> | distill <N> | gate <N> | substrate <N> [<target-id>] | verdict <N> | status <N>]"
non_user_invocable: false
protocol_skill_role: public_invocable
allowed-tools: [Read, Write, Edit, Glob, Grep, Bash]
---

# /wave-distill — Wave Distillation

## Contexto

A onda de modelagem precisa saber **o que deveria cobrir** antes de começar a cobrir. Materialização em `{brain}/modeling/wave-N/_distillation/`, resolvida pela track ativa.

**O que existia no lugar disto.** O passo 4 dos 32 agentes de lente é literalmente *"Ler o briefing completo"* — sem `universe_source`, sem lista, sem checklist; o `VERIFICATION_CONTRACT` não é citado em nenhum dos 32. O `_dag.md` menciona o briefing **uma vez, como um path**, e seu cross-check aritmético fecha contra o catálogo de eixos, jamais contra o briefing. E o `coverage_gaps` do `wave-reviewer` enuncia o universo como *"cada conceito relevante na esfera temática desta onda"* — construindo-o no ato de varrer.

> **O revisor cuja função é dizer o que ficou de fora construía o universo no ato de varrer.** Isso não produz um erro: produz um **verde permanente**.

## Os três estágios (turnos separados)

### W0 — `distill <N>`: o inventário

Varre o briefing e enumera os alvos que a **esfera temática** daquela onda reivindica (declarada em `_core/MODELING_PORTAL/waves/wave-N/intake-profile.md`).

**Duas passadas, eixos diferentes.** Briefing em prosa não é mecanicamente enumerável — então o método é `model_proposed`, e o contra-cheque é obrigatório: passada 1 percorre **por seção**, passada 2 percorre **por gatilho do perfil**. A divergência é **registrada**, nunca reconciliada em silêncio.

Por alvo: classificação fechada (`nature` do enum da onda, `coupling`, `disposition`), `depends_on[]` + `precedence_rule`, `read_in_full`, e `also_in_waves[]` quando o alvo aparece em mais de uma onda.

**Termina no human-gate**, com `universe_size` e as duas contagens.

### G — `gate <N>`: o recorte

Suspensão real com retomada por comando. Vocabulário: `aprovar | manter-e-traduzir | discutir`. **Alvo dispensado aqui não é relido** por lente nenhuma da onda — é a economia concreta que o gate compra, e a razão de ele vir antes.

*A forma sai, o conceito fica:* alvo cujo valor precisa sobreviver vira `disposition: concept` com destino nomeado, nunca `discard`.

### W1 — `substrate <N> [<target-id>]`: um substrato por alvo

**Não-decisório**, no molde do `sdd-substrate`. Consolida o que já foi dito sobre o alvo e resolve as **relações intra-onda** contra `_core/LENS_RELATION_MATRIX.md`: quais lentes o tocam, em que ordem, e que **contrato de chaves** cada uma entrega para a seguinte.

Lacuna não é preenchida: vira `open_question`, e quando é eixo de modelagem **defere ao DAG**. *Preencher aqui seria a destilação modelando.*

### W2 — `verdict <N>`: o veredito

Revisão adversarial com **contexto fresco** — subagente novo, sem histórico de autoria. Compara inventário × substratos, alvo a alvo. **Reprovação em qualquer alvo devolve o conjunto**, não o alvo.

## Onde ele entra na pipeline da onda

```
/wave-distill N  →  [gate de recorte]  →  substratos  →  veredito
   →  [/abstraction-foresight N]  →  /dag N  →  /model N  →  /wave-review N
```

O inventário passa a ser o **`universe_source`** do `_dag.md`, dos 32 agentes de lente e do `coverage_gaps`.

## Regras

- **Não decide nada sobre o produto.** Inventário e consolidação. Eixo de modelagem é **deferido**, nunca resolvido.
- **Não substitui o DAG.** O DAG decide **eixos**; a destilação declara **alvos**. São denominadores diferentes e ambos passam a existir.
- **Não substitui o wave-review.** Aquele revisa a **modelagem produzida**; este revisa a **cobertura planejada**, antes.
- **Degrada graciosamente.** Onda sem destilação opera como sempre operou — `/dag` avisa e segue; `coverage_gaps` volta ao comportamento anterior e **declara que voltou**.
- **Resolve pela track ativa.** Branch tem destilação própria; ausência faz fallback ao trunk.
- **Escrita ubíqua.** Alvos nomeados com termos de `core/ontology/`.

## Comandos de exemplo

```
/wave-distill 2            # W0 — inventaria e para no gate
/wave-distill gate 2       # o recorte, com suspensao real
/wave-distill substrate 2  # um substrato por alvo, nao-decisorio
/wave-distill verdict 2    # revisao adversarial de contexto fresco
/wave-distill status 2     # as duas contagens
```

## Pré-condições

- Briefing populado; `metadata.yaml#active_track` resolvível.
- Ondas predecessoras modeladas (a esfera de uma onda pressupõe o que a anterior fixou).
- `_core/LENS_RELATION_MATRIX.md` derivada (`/derive-dag matrix`).

## Referências

- `skills/wave-distill-method/SKILL.md` — o método.
- `_core/DISTILLATION_PROTOCOL.md` — D1-D6, o teste do gate, os critérios de aceite.
- `_core/LENS_RELATION_MATRIX.md` — as arestas intra-onda.
- `_core/MODELING_PORTAL/waves/wave-N/intake-profile.md` — a doutrina daquela onda.
