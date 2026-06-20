---
description: "Nova feature na pipeline. Aciona evolving-router para determinar onde a feature entra, e evolving-feature para propagar pelas camadas afetadas."
argument-hint: "[descricao da feature]"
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

# /feature — Nova Feature na Pipeline

## Contexto

O usuario quer adicionar uma nova feature ao produto ja em andamento (fase Evolving).

## Instrucoes

1. Resolver o contexto do projeto lendo `metadata.yaml`.
2. Receber a descricao da feature do usuario.
3. Acionar `evolving-router` para determinar onde a feature entra:
   - **Passo 1.5 do router:** Avaliar se a feature exige evolution branch.
     - Se sim: apresentar slug, titulo e tipo sugeridos. Human-gate para confirmar criacao da branch. **Aviso importante:** ao confirmar a criacao da branch, o `evolving-router` atualiza `metadata.yaml#active_track` automaticamente — a track ativa mudara para a nova branch sem que o usuario invoque `/track` explicitamente. Informar o usuario antes de prosseguir.
     - Se nao: seguir sem branch (fix isolado ou ajuste em SDD).
   - Rota A (Briefing): Feature ampla que altera visao do produto.
   - Rota B (Modelagem): Feature que cabe sob ADRs existentes.
   - Rota C (Gate): Feature que exige nova decisao estrategica.
   - Rota D (SDD): Feature contida em specs existentes.
4. **Se evolution branch foi criada:**
   - O usuario constroi o briefing da branch iterativamente (acionar `briefing-ingest` em modo branch).
   - Cada iteracao (conversa) adiciona conteudo ao `branch-briefing.md`.
   - Quando o usuario indicar que o briefing esta pronto, retornar ao router para classificacao e roteamento.
5. Apresentar rota proposta ao usuario (incluindo `branch_ref` e estrategia de propagacao). Human-gate.
6. Apos confirmacao, acionar `evolving-feature` para propagar a feature pelas camadas afetadas.
   - Se branch existe: o feature-ripple opera sobre a branch e rastreia progresso no manifesto.
   - Se nao ha branch: feature-ripple opera diretamente no trunk.
7. O feature-ripple coordena atualizacao de cada camada, com human-gate por camada.
8. Quando todas as camadas estiverem atualizadas e a branch estiver pronta:
   - `evolving-router` (passo 8) gerencia a propagacao ao consolidado com human-gate por secao.
   - Apos propagacao completa, branch recebe status `merged`.
9. **Back-link reverso automatico** (conforme `_core/ANCHOR_RESOLUTION_PROTOCOL.md` Secao 13): apos cada camada atualizada gravar artefatos com novos `sources[]`/`anchor_refs[]`/`manual_edges[]`, invocar `/brain-map reverse-link-only` para back-fillar `consumers[]` nos artefatos-alvo. Em features amplas (multi-camada), invocar uma vez ao final para amortizar custo. Operacao idempotente, sem human-gate.
