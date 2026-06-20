---
description: "Aposentadoria canonica de artefato do Brain (v1.25.0+) — lifecycle terminal. Marca artefato como deprecated com frontmatter (`deprecated_at`, `deprecation_reason`, `successor_ref`), atualiza grafo materializado com status terminal, mantem rastreabilidade. Operador continua podendo ler historicamente o artefato; consumidores downstream sao avisados via finding `deprecated_anchor_consumed`. Foresight 4 da auditoria E2E v1.24.1."
argument-hint: "<path-do-artefato> [--reason \"justificativa\"] [--successor <path-novo>] [--severity warning|info]"
non_user_invocable: false
protocol_skill_role: public_invocable
allowed-tools:
  - Read
  - Write
  - Edit
  - Glob
  - Grep
  - Bash
---

# /deprecate — Lifecycle Terminal Canonico

## Contexto

Brain acumula artefatos legados naturalmente — lentes refatoradas, specs obsoletas, ADRs superseded, branches mergeadas com artefatos esparsos. Sem um canal canonico de aposentadoria, esses artefatos permanecem como "ruido" no grafo: consumidores downstream podem consumir conteudo desatualizado sem aviso, gap-radar e wave-reviewer perdem clareza sobre o que e ativo vs historico.

Esta skill formaliza **lifecycle terminal**: artefato pode ser explicitamente aposentado, com sucessor declarado quando aplicavel, mantendo rastreabilidade temporal (jamais deletado — auditoria historica preservada).

## Argumentos

- **`<path-do-artefato>`** (obrigatorio): path absoluto ou relativo ao Brain root do artefato a aposentar. Ex: `modeling/wave-2/lens-01-domain.md` (lente refatorada para outra abordagem).
- **`--reason "<texto>"`** (recomendado): justificativa textual da aposentadoria. Sera gravada no frontmatter como `deprecation_reason`.
- **`--successor <path-novo>`** (opcional): path do artefato sucessor (quando ha um). Materializa edge `successor_of` no grafo.
- **`--severity warning|info`** (default `warning`): severidade do finding `deprecated_anchor_consumed` que sera emitido pelo wave-reviewer/spec-reviewer/gap-radar quando algum consumer ainda referencia o artefato apos aposentadoria.

## Quando usar

- **Refatoracao de lente:** lente foi remodelada com outra abordagem (ex: domain antes monolitico, agora fragmentado em bounded contexts canonicos). Aposenta o monolitico, declara sucessor o fragmentado.
- **ADR superseded:** ADR antigo invalidado por ADR novo. Aposenta o antigo com sucessor.
- **Spec obsoleta:** spec de fatia que foi reescrita.
- **Branch mergeada com artefato esparso:** apos merge, alguns artefatos da branch que nao foram absorvidos no trunk podem ser aposentados (raros — verificar com operador).
- **NUNCA usar para:** deletar artefatos por engano (operacao destrutiva — operador deve usar git revert), apagar conteudo controversial (questao etica, nao operacional).

## Instrucoes

1. **Validar pre-requisitos:**
   - Path existe (`Read` retorna conteudo).
   - Path esta dentro do Brain do projeto materializado corrente (`{slug}-brain/`).
   - Path nao esta em `_core/` (artefatos do plugin nao usam esta skill — usar `self-improve` + migration).
   - Path nao esta em pasta `_archive/` (artefato ja aposentado).

2. **Resolver contexto:**
   - `metadata.yaml`: project_slug, active_track.
   - `briefing/briefing.md#frontmatter.version`: para gravar `deprecated_in_briefing_version`.
   - Timestamp atual via `hooks/get_timestamp.py` (TIMESTAMP_PROTOCOL canonico).

3. **Apresentar plano ao operador (human-gate em duas etapas):**

   ```
   📋 PLANO DE APOSENTADORIA

   Artefato: {path}
   Tipo: {detectado_via_frontmatter: lens|spec|adr|task|other}

   Operacoes:
   1. Adicionar frontmatter:
      - deprecated_at: {timestamp}
      - deprecation_reason: "{reason}"
      - successor_ref: {successor ou null}
      - deprecated_in_briefing_version: {briefing_version}
      - deprecated_in_plugin_version: {plugin_version}
   2. Inserir banner visivel no topo:
      > ⚠️ ARTEFATO APOSENTADO em {ISO-date}. Razao: {reason}.
      > [Se ha successor:] Sucessor: {path-do-successor}.
      > Este artefato e preservado para auditoria historica. NAO consumir como fonte ativa.
   3. Atualizar `_graph/edges.yaml` adicionando edge:
      - from: {path}
      - to: {successor ou null}
      - type: deprecated_in_favor_of | terminal_deprecated
      - deprecated_at: {timestamp}
   4. Atualizar `_graph/index.yaml`:
      - node_index[{path}].status = "deprecated"
      - node_index[{path}].deprecated_at = {timestamp}

   Severidade do finding (wave-reviewer/spec-reviewer/gap-radar consumindo edge): {severity}

   Confirmar? [s/N]
   ```

4. Apos confirmacao do operador, executar operacoes acima.

5. **Etapa 2 (apos gravacao):**

   ```
   📋 ARTEFATO APOSENTADO

   ✅ Frontmatter atualizado.
   ✅ Banner inserido.
   ✅ Grafo atualizado.

   {N} consumers downstream detectados:
   - {path-1}
   - {path-2}
   ...

   Recomendacao: revisar consumers — pode ser necessario migra-los para o sucessor.
   Para detectar consumers no proximo /radar ou /wave-review: o finding `deprecated_anchor_consumed` sera emitido para cada consumer ainda ancorando o artefato deprecated.

   Continuar? [s/N]
   ```

6. **Sub-passo automatizado:** sugerir ao operador rodar `/brain-map rebuild` para atualizar reverse-link e brokenness_index com o novo status.

## Finding canonico (consumido por wave-reviewer/spec-reviewer/gap-radar)

**`deprecated_anchor_consumed`** — consumer ancora artefato deprecated.

Sub-categorias:
- `deprecated_anchor_consumed_with_successor`: consumer ancora artefato deprecated que tem `successor_ref`. Severidade `medium` (recomenda migrar para sucessor).
- `deprecated_anchor_consumed_terminal`: consumer ancora artefato deprecated sem sucessor (terminal). Severidade `high` (rastreabilidade quebrada — refatorar consumer).

## Schema do frontmatter de aposentadoria (v1.25.0+)

```yaml
# Anexado ao frontmatter existente do artefato
deprecated_at: "{ISO-8601}"                    # OBRIGATORIO
deprecation_reason: "{texto}"                  # OBRIGATORIO
successor_ref: "{path}" | null                 # OPCIONAL (preferencial quando ha sucessor)
deprecated_in_briefing_version: "{semver}"     # OBRIGATORIO
deprecated_in_plugin_version: "{semver}"       # OBRIGATORIO (do plugin que aposentou)
deprecated_severity: "warning" | "info"        # OPCIONAL (default warning)
```

## Cuidados

- **NAO destrutivo.** Operacao preserva conteudo integral — apenas anota o status terminal.
- **Reversivel via git revert.** Operador pode reverter aposentadoria se foi erro.
- **Nao deleta.** NUNCA executar `rm` ou `git rm` no path. Artefato permanece como historico auditavel.
- **Edges preservados.** Edges existentes nao sao removidos — apenas um edge novo de tipo terminal e adicionado.
- **Compatibilidade com fragmentos (P19):** se artefato e indice de conjunto coeso, sub-passo opcional adiciona deprecation_at no frontmatter de cada parte com `inherited_deprecation: true` flag. Operador escolhe via `--cascade-cohesive`.

## Casos de borda

- **Sucessor circular:** se `--successor` aponta para artefato que ja e deprecated, bloquear com mensagem clara.
- **Lente do Grupo B/C com fragmentos:** aposentar o indice + cascata aos fragmentos via `--cascade-cohesive`.
- **Spec ja implementada:** aposentar spec nao deleta codigo — apenas remove a spec do ciclo ativo. Codigo permanece e pode ser objeto de nova spec.

## Referencias cruzadas

- Schema de edge: `schemas/_graph/edge-schema.md` — tipos `deprecated_in_favor_of` + `terminal_deprecated` (NOVO em v1.25.0+).
- Schema de graph snapshot: `schemas/_graph/graph-snapshot-schema.md` — `node_index[].status` ganha valor `deprecated` em v1.25.0+.
- Lifecycle de artefatos: nenhum protocolo canonico anterior — esta skill formaliza pela primeira vez (gap C14-G1 da auditoria E2E v1.24.1).
- Finding canonico: `_core/PLUGIN_BRIEFING.md` — adicionar mencao em proxima iteracao.
