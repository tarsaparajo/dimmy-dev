---
description: "Ingere conteudo do usuario no briefing estruturado. Aciona o agente briefing-ingest para processar texto em linguagem natural e incorporar ao {slug}-brain/briefing/briefing.md de forma incremental e estruturada. Suporta modo --from-core para absorcao de artefato empirico da pasta core/ (v1.8.0+)."
argument-hint: "[texto do briefing OU --from-core <path-relativo-ao-repo-root>]"
non_user_invocable: false
protocol_skill_role: public_invocable
allowed-tools:
  - Read
  - Write
  - Edit
  - Glob
  - Grep
---

# /ingest — Ingestao de Briefing

## Contexto

O usuario quer adicionar conteudo ao briefing do projeto. O conteudo pode ser:
- **Texto livre** descrevendo o produto, dominios, atores, jornadas, integracoes, restricoes, ou qualquer aspecto do projeto.
- **(v1.8.0+) Flag `--from-core <path>`** para absorver artefato da pasta `core/` (verdade empirica) no briefing como narrativa canonica + criar ancora bidirecional `empirical_anchor` no grafo.

## Instrucoes

1. Resolver o contexto do projeto lendo `metadata.yaml` na pasta corrente ou ancestrais.
2. Se nenhum projeto inicializado, sugerir `/init` primeiro.
3. **Detectar modo:**
   - **Modo padrao:** argumento e texto livre. Fluxo trunk/branch normal (passos 4-7 abaixo).
   - **Modo `--from-core` (v1.8.0+):** argumento comeca com `--from-core <path>`. Ativar fluxo dedicado descrito em `agents/briefing/briefing-ingest.md` (secao "Modo `--from-core` (v1.8.0+) — Fluxo especifico"). Saltar passos 4-7 e seguir fluxo especifico.
4. Ler `metadata.yaml#active_track`. Resolver path de gravacao via track ativa (trunk: `{brain}/briefing/briefing.md`; branch: `{brain}/briefing/branches/{slug}/branch-briefing.md`). Se ausente: auto-migrar para `{ type: trunk }` e avisar.
5. Acionar o agente `briefing-ingest` com o conteudo fornecido pelo usuario.
6. O agente processa o conteudo, estrutura conforme o schema do briefing, e incorpora ao briefing existente de forma incremental.
7. Se contradicao detectada, o `briefing-resolver` e acionado automaticamente.
8. Apresentar ao usuario o que foi incorporado, em qual secao, e o estado atualizado do briefing.
9. **(v1.8.0+ — modo `--from-core` apenas) Apos gravar:** o agente atualiza o header canonico do artefato `core/` (`pointed_from_briefing: true` + `pointed_from_anchors[]`). Recomendar `/brain-map rebuild` para materializar edges `empirical_anchor`.

## Fluxo (v1.7.0+) — operacao em dois turnos

```
Turno 1 — Sistematizacao Preview (human-gate bloqueante):
  Usuario fornece texto
    → briefing-ingest:
        - le briefing existente
        - decompoe a fala em fragmentos por eixo semantico
        - aplica Glossario Taxonomico Canonico (_core/PRODUCT_TAXONOMY_GLOSSARY.md)
        - identifica bounded contexts + termos ubiquos emergentes
        - declara dimensao transversal para Module/Service/Engine/Subsystem
          (UI, admin, users, notificacao, webhook, API externa quando aplicavel)
        - apresenta sistematizacao em prosa estruturada por bloco taxonomico
    → operador aprova / ajusta / rejeita

Turno 2 — Gravacao (somente apos aprovacao explicita):
  Operador aprova
    → briefing-ingest grava no briefing-alvo (trunk ou branch)
    → briefing.md atualizado (com timestamp real via hooks/get_timestamp.py)
                                    ↓ (se contradicao)
                            briefing-resolver → usuario decide
```

## Notas

- **Sistematizacao preview e obrigatoria desde v1.7.0** — sem aprovacao explicita, o agente NAO grava.
- O conteudo e incremental — nao substitui o que ja existe, adiciona.
- O agente aplica o Glossario Taxonomico Canonico ao reconhecer Module/Service/Engine/Subsystem/Platform/System/Ecosystem, Layer/Pipeline/Workflow/Agent/Orchestrator/Event/Policy, Tenant/Organization/Workspace/Project + Tenancy Model na fala narrativa do operador — sem exigir que o operador conheca os termos canonicos.
- Cada ingestao incrementa o `iteration_count` do briefing.
- Apos ingestoes significativas, considerar acionar `/foresight` proativamente.
- **`briefing-consolidated.md` foi descontinuado em v1.7.0** — branches leem o trunk diretamente (via `/brain-query cohesive` se fragmentado).
