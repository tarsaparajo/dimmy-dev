---
description: "Revisao semantica de uma spec SDD — compara delivery-cut/slice-spec com briefing, modelagens ancoradas, gates, trunk canonico e branch-manifest.intent. Reporta gaps, incoerencias, drift de modelagem, intent drift e divergencias."
argument-hint: "[<spec-id>]"
non_user_invocable: false
protocol_skill_role: public_invocable
allowed-tools: [Read, Glob, Grep, Bash, Write, Edit]
---

# /spec-review — Revisao Semantica de Spec SDD

## Contexto

O usuario quer revisar semanticamente uma spec SDD ja gerada (recorte de entrega ou spec de comportamento de fatia). Diferente do `/wave-review` (fase Modeling) e do `/radar` (cobertura de briefing), aqui o foco e coerencia da spec contra modelagens ancoradas, divergencia em relacao ao trunk canonico (quando track e branch) e — sobretudo — drift de intent quando a spec esta numa branch.

## Argumentos

- Sem argumento: detectar a spec mais recente na track ativa e confirmar com o usuario antes de revisar.
- `<spec-id>` (ex: `delivery-checkout-001` ou `slice-spec-delivery-checkout-001`): forcar spec especifica.

## Instrucoes

1. Resolver contexto do projeto lendo `metadata.yaml`.
2. **Active track resolution:** ler `metadata.yaml#active_track`. Se ausente, alertar e parar — revisao read-only nao deve auto-migrar (apontar inconsistencia explicitamente).
3. Reportar a track ativa para o usuario antes de prosseguir.
4. Determinar spec alvo:
   - Sem argumento: listar specs SDD na track ativa, ordenadas por data de criacao decrescente, e pedir confirmacao da spec mais recente.
   - Com argumento: localizar spec pelo id (procurar em `sdd/deliveries/` no trunk ou `sdd/branches/{slug}/deliveries/` na branch). Se nao existir, parar.
5. Verificar pre-requisitos:
   - Spec localizada com frontmatter valido.
   - Quando track e branch: `branch-manifest.md#intent` preenchido (purpose, scope_statement, out_of_scope). Sem intent, `branch_intent_drift` nao pode ser avaliado — bloquear e pedir preenchimento via `evolving-router` (acionado por `/feature` ou `/evolve-briefing`, que captura o intent na criacao da branch) ou edicao manual de `branch-manifest.md#intent`.
   - Se algum falta: bloquear e listar lacunas.
6. **Snapshot freshness gate** (consumir grafo materializado): invocar `/brain-map check` para garantir que `{slug}-brain/_graph/edges.yaml` esta fresh antes da revisao. Se o `check` reportar diff: avisar usuario que ha mudancas no Brain nao refletidas no snapshot e oferecer rebuild antes de prosseguir (ou prosseguir com warning registrado no relatorio). Se o `check` reportar ancoras `broken` na spec alvo em qualquer `anchor_refs[].path` (v1.1.1+): **nao bloqueia** o review. Cada ancora quebrada e registrada como finding `critical` na categoria `broken_anchors_detected_in_freshness_gate` do relatorio com path da ancora, anchor_ref consumidor, EdgeType e ultima verificacao. Usuario decide via override com justificativa registrada ou correcao do anchor. Razao: review e o lugar onde broken anchors sao descobertas — bloquear cria chicken-and-egg em projetos com multiplas branches paralelas. Princípio P1: humano decide.
7. Acionar agente `spec-reviewer` passando `spec_id`.
8. O agente:
   - Carrega spec + briefing + modelagens ancoradas + ADRs + branch-manifest (se branch) + trunk canonico (se branch).
   - Le `_graph/edges.yaml` para queries estruturais: status de cada anchor_ref da spec, edges com status `stale` (modeling_drift), divergencias canonicas branch x trunk.
   - Executa scans por categoria (coverage_gaps, internal_incoherences, canonical_divergences, modeling_drift, branch_intent_drift, ubiquitous_language_drift).
   - Apresenta relatorio com severidades.
   - Para `critical`: oferece override com justificativa.
   - Grava relatorio no path resolvido pela active_track.
9. Apos relatorio: sugerir proximo passo:
   - Se passou: liberar `/plan` ou `/task` da fatia.
   - Se passou com ressalvas: sugerir endereçar `high` antes de `/implement`.
   - Se bloqueada: sugerir corrigir spec, corrigir intent (em branch), ou aceitar override.

## Pre-requisitos

- Spec alvo gerada na track ativa (delivery-cut e/ou slice-spec).
- Frontmatter da spec valido.
- Quando track e branch: `branch-manifest.md#intent` preenchido.

## Override de Critical

Quando o relatorio contem achado com severidade `critical`, o agente bloqueia avanco e apresenta:

```
BLOQUEIO — achado critical: <categoria> / <titulo>
Para prosseguir com override, responda:
  OVERRIDE: <justificativa explicita de por que o risco e aceitavel aqui>
O override sera registrado no relatorio (nao apaga o achado).
```

O usuario deve digitar `OVERRIDE: <justificativa>` explicitamente. Resposta vaga ou ausente mantem o bloqueio. Justificativa e gravada em `override_log[]` no relatorio.

## Notas

- Bloqueia avanco para `/plan`, `/task`, `/implement` da fatia se ha `critical` sem override.
- Override requer resposta explicita `OVERRIDE: <justificativa>` — registrado no relatorio, nao apaga o achado.
- Re-revisoes sao append-log no mesmo arquivo de relatorio.
- Complementar (nao substituto) ao `gap-radar` (estrutural).
- Quando track e branch e o relatorio e gravado, sugerir atualizar `branch-manifest.md#branch_specs[].spec_review_ref` com o path do relatorio.
