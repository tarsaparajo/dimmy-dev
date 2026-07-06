---
description: "Nova iteracao de briefing na fase Evolving. Reusa agentes de briefing para incorporar novas informacoes ao briefing de um projeto ja em andamento."
argument-hint: "[novo conteudo ou contexto para o briefing]"
non_user_invocable: false
protocol_skill_role: public_invocable
allowed-tools: [Read, Write, Edit, Glob, Grep]
---

# /evolve-briefing — Nova Iteracao de Briefing (Evolving)

## Contexto

O usuario quer adicionar novas informacoes ao briefing de um projeto que ja passou da fase de briefing inicial (esta em modelagem, SDD, implementacao, ou evolving).

## Instrucoes

1. Resolver o contexto do projeto lendo `metadata.yaml`.
2. Verificar que o projeto esta em fase alem do briefing inicial.
3. Verificar se existe uma **evolution branch ativa** para esta demanda:
   - Ler `active_branches[]` no frontmatter do briefing global.
   - Se o usuario referencia uma branch existente: operar em modo branch sobre ela.
   - Se nao: acionar `evolving-router` para avaliar se a mudanca exige nova branch (passo 1.5).
4. Acionar `evolving-router` para classificar a mudanca:
   - Se a mudanca altera visao global, dominios, atores: Rota A (briefing + cascata).
   - Se a mudanca complementa sem contradizer: ingestao direta.
5. Reusar agentes de briefing:
   - `briefing-ingest` para processar o novo conteudo.
     - **Se branch existe:** `briefing-ingest` opera em modo branch (alvo = `branch-briefing.md`).
     - **Se nao:** `briefing-ingest` opera em modo trunk (alvo = `briefing.md`).
     - **Bump de `briefing.version` (REGRA OWNED, v1.34.0):** o `briefing-ingest` faz o bump SemVer-por-magnitude no passo 6 do seu Fluxo (MAJOR = pivot/escopo; MINOR = conteudo/secao nova; PATCH = refinamento). `/evolve-briefing` garante que o bump aconteceu — se a versao NAO avancou apos ingestao de conteudo substantivo, e bug (a versao orfa cega o `core_drift_index`). Ver `schemas/briefing/briefing-schema.md`.
   - `briefing-resolver` se houver contradicao com conteudo existente.
   - `briefing-foresight` se o novo conteudo abre oportunidades de expansao.
6. Apos ingestao, o `evolving-router` avalia se a mudanca cascateia para modelagem ou SDD.
7. Se cascateia, acionar `evolving-feature` para propagar (com `branch_ref` se branch existe).
8. **Se em modo branch:** Quando o usuario indicar que o briefing da branch esta completo, o fluxo retorna ao `evolving-router` para classificacao, roteamento, e eventual propagacao ao consolidado.
9. **Invocar `/brain-map rebuild` (v1.9.1+).** Apos a ingestao gravar no briefing-alvo (trunk ou branch), invocar rebuild que:
   - Re-materializa edges no grafo refletindo o novo conteudo do briefing
   - Atualiza `node_index[].canonical_description` se houver renames ou novos nodes
   - **Invoca `project-structure-curator`** no passo final (sub-passo 15.5 do brain-map v1.9.0+) que atualiza `{repo-root}/CLAUDE.md`:
     - Linha `**Briefing atual:** vX.Y.Z` sincronizada com nova versao do briefing
     - Secao "Estrutura do Projeto" refletindo parts/sub-fragments novos se P19 fragmentou
     - Secao "Pasta `core/` — Apontamentos Vivos" se `--from-core` foi usado
   - Padrao identico ao das demais skills que tocam Brain (`/model`, `/spec`, `/plan`, `/task`, etc.) — `/evolve-briefing` previa-v1.9.1 era exececao incoerente do fluxo canonico.
