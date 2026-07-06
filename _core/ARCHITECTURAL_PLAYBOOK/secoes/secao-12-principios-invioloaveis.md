---
parent: _core/ARCHITECTURAL_PLAYBOOK.md
split_axis: secoes
discriminator: secao-12-principios-invioloaveis
reading_contract: fragment_of_cohesive_set
cohesive_set_id: cs-architectural-playbook
must_read_together_with:
  - _core/ARCHITECTURAL_PLAYBOOK/secoes/secao-00-contrato-de-verdade.md
  - _core/ARCHITECTURAL_PLAYBOOK/secoes/secao-01-identidade.md
  - _core/ARCHITECTURAL_PLAYBOOK/secoes/secao-02-estrutura-pastas-plugin.md
  - _core/ARCHITECTURAL_PLAYBOOK/secoes/secao-03-estrutura-pastas-projeto.md
  - _core/ARCHITECTURAL_PLAYBOOK/secoes/secao-04-fases-do-plugin.md
  - _core/ARCHITECTURAL_PLAYBOOK/secoes/secao-05-agentes-transversais.md
  - _core/ARCHITECTURAL_PLAYBOOK/secoes/secao-06-skills-mapeamento.md
  - _core/ARCHITECTURAL_PLAYBOOK/secoes/secao-07-grafo-orquestracao.md
  - _core/ARCHITECTURAL_PLAYBOOK/secoes/secao-08-decisoes-estrategicas.md
  - _core/ARCHITECTURAL_PLAYBOOK/secoes/secao-09-mcps-fallbacks.md
  - _core/ARCHITECTURAL_PLAYBOOK/secoes/secao-10-versionamento.md
  - _core/ARCHITECTURAL_PLAYBOOK/secoes/secao-11-auto-melhoria.md
  - _core/ARCHITECTURAL_PLAYBOOK/secoes/secao-12-principios-invioloaveis.md
  - _core/ARCHITECTURAL_PLAYBOOK/secoes/secao-13-referencia-cruzada.md
  - _core/ARCHITECTURAL_PLAYBOOK/secoes/secao-14-checklist-construcao.md
---

> ⚠️  **FRAGMENTO DE CONJUNTO COESO (P19)** — Este arquivo é uma parte do substrato fragmentado `_core/ARCHITECTURAL_PLAYBOOK.md` (eixo `secoes`, discriminador `secao-12-principios-invioloaveis`). Ele NÃO é autossuficiente. Para entender o Playbook como verdade arquitetural completa, leia o conjunto coeso via `/brain-query cohesive ARCHITECTURAL_PLAYBOOK` ou abra o índice em `_core/ARCHITECTURAL_PLAYBOOK.md` e siga os `must_read_together_with[]` listados no frontmatter.
>
> **Conjunto coeso:** índice + 15 seções (§0–§14) = 16 arquivos.


---

## 12. Princípios Invioláveis

1. **Aprovação humana como autoridade final.** Toda decisão de produto exige aprovação humana explícita. O plugin propõe, analisa, detecta lacunas e sugere alternativas com trade-offs, mas a palavra final é do usuário.

2. **Fonte da verdade documental antes do código.** O Brain é a autoridade conceitual. Código é projeção da verdade modelada. Divergência tratada por propagação bidirecional explícita.

3. **Não preencher lacunas de modelagem na execução.** Lacunas são devolvidas à fase competente, nunca resolvidas localmente.

4. **Não reinventar nomenclatura.** Toda taxonomia segue convenções consolidadas do mercado.

5. **Schema-driving.** Toda saída segue schema próprio com saída estruturada.

6. **Spec-driving.** Implementação obedece specs ancoradas em modelagens.

7. **Isolamento por projeto.** Pasta corrente determina escopo. Nunca cruza projetos.

8. **Fluxo bidirecional.** Cada fase pode devolver à anterior. Nunca preenche lacuna alheia.

9. **Operações Git sensíveis com human-gate.** Aprovação explícita e didaticamente explicada.

10. **Autoria humana exclusiva em commits (regra dura).** Committer = `metadata.yaml#git_author` (trava dura v1.34.0). Sem credito de IA no historico Git: nem Co-Authored-By, nem footer de sessao (Claude-Session:), nem "Generated with ...". Override do operador nao aplica.

11. **Active Track Gating.** Toda leitura/escrita no Brain resolve `metadata.yaml#active_track` antes de operar. Single source of truth para resolução de paths. Mudança de track somente via `/track` (humano-iniciado) ou `evolving-router` (ao criar branch nova). Agentes que encontram metadata legado sem `active_track` auto-migram para trunk e avisam — exceto agentes read-only (gap-radar, wave-reviewer, briefing-radar) que apontam como pré-requisito faltante. Nunca sobrescrever pista errada.

12. **DAG por onda.** Eixos de decisão das lentes não são decididos dentro da modelagem da lente. São decididos no Decision Axes Gate (DAG) antes de cada onda. Lentes leem `_dag.md` da onda corrente como input estruturado e modelam **dentro** do escopo decidido. Eixos transversais (Architecture Gate / Stack Gate) ficam read-only no DAG. Phase 2 herda DAG da Fase 1. Mudanças em eixos já decididos viram append-log com timestamp e justificativa, nunca reescrita silenciosa.

13. **Gates em branches operam em modo extend ou reopen.** Architecture Gate, Stack Gate e Decision Axes Gate suportam branches via `gates/branches/{NNN}-{slug}/{gate}/` (v1.7.0+ — pasta numerada cronologicamente, ver `_core/BRANCH_FOLDER_NAMING.md`). Modo `extend` (preferencial) decide sobre slot novo sem invalidar ADR canonico — human-gate normal. Modo `reopen` (excecional) invalida ADR canonico do trunk e cria revision-ADR — human-gate enfatico em **duas etapas** com justificativa registrada e severidade `critical` em `branch-manifest.md#canonical_divergences`. DAG da branch detecta eixos reabertos vs trunk; reabertura silenciosa = drift critico detectado pelo `wave-reviewer`. Mudanca de macro decisao do trunk dentro de uma branch sempre exige declaracao explicita.

14. **Intent declarado da branch como contrato.** Toda branch declara em `branch-manifest.md#intent` seu `purpose` (extend | adjust | replace | correct_propagated), `scope_statement` e `out_of_scope`. Esse contrato e consumido pelo `spec-reviewer` (categoria `branch_intent_drift`) e pelo `wave-reviewer` para detectar artefatos da branch que tocam fora do escopo declarado, contradizem o purpose, ou rompem nao-objetivos. Branch sem intent preenchido bloqueia operacao do `spec-reviewer`.

15. **Substratos do Brain sao Markdown.** Toda modelagem, schema, ADR, spec, plano, task, log e mapa do Brain do projeto vive em arquivo `.md`. Esquemas naturalmente estruturados (OpenAPI, JSON Schema, payloads, esquemas de banco, configuracoes de pipeline) entram como bloco de codigo dentro do `.md` modelador (` ```yaml `, ` ```json `, ` ```sql ` etc.), nunca como arquivo separado. Excecoes explicitas e restritas: `metadata.yaml`, `mcp.json`, `hooks.json`, `plugin.json`, `settings.json` (configuracao operacional) e arquivos de configuracao da aplicacao (gerenciadores de pacote, build, deploy) na pasta `{slug}-app`. Capacidades que produzem artefato em formato divergente sao corrigidas como anti-padrao operacional. Detalhe e exemplo canonico: Secao 8.4.

16. **Graph-first universal (v1.2.0+).** Todo agente — Brain (briefing, modelagem, gates, SDD, quality, evolving, transversal) e App (impl-orchestrator, impl-frontend, impl-backend, impl-executor, impl-reviewer) — entra pelo **grafo materializado** (`{slug}-brain/_graph/edges.yaml` + `{slug}-brain/_graph/index.yaml`) antes de qualquer varredura de filesystem. O grafo entrega: lentes consumidoras de uma fonte (`reverse_index`), ancoras quebradas (`brokenness_index`), edges por tipo (`edges_by_type`), nodes existentes (`node_index`), conjuntos coesos por fragmentacao (P19). Varrer pastas para descobrir o que ler e anti-padrao operacional — gera leitura de arquivos irrelevantes, queima tokens, perde edges semanticos. Snapshot defasado = pausar + `/brain-map rebuild`. Cada artefato gravado declara `evidence.graph_snapshot.run_id` para auditoria. Pontos de entrada do plugin (P16 reflexivo): `_core/PLUGIN_BRIEFING.md` + `_core/ARCHITECTURAL_PLAYBOOK.md` + indice de agentes/skills/schemas funcionam como grafo conceitual do proprio plugin. Detalhe operacional: Secao 8.8 (R2: skills produtoras invocam `/brain-map check` antes do write).

17. **Substrato divisivel ≤ 20k tokens (v1.2.0+).** Nenhum substrato do Brain pode estourar o limite de 25k tokens da ferramenta de leitura — limite duro operacional de **20k tokens** (margem de seguranca). Quando aproxima, o substrato e **dividido pelos eixos canonicos** declarados no schema correspondente: `clients/` (eixo cliente), `applications/` (eixo aplicacao — P18), `phases/` (eixo Fase 1 / Fase 2), `parts/` (eixo livre quando os anteriores nao se aplicam). Phase 2 das lentes vive em arquivo separado `lens-NN-{nome}.phase-2.md`, NAO em secao do mesmo arquivo. Aplicacao reflexiva: arquivos de `_core/` que estouram o limite sao divididos seguindo o mesmo principio. Substrato monolitico que estoura limite e bug — bloqueia revisores via finding `partial_substrate_read` (P19).

18. **Particao cirurgica por aplicacao e cliente, em trunk e branches (v1.2.0+).** Lentes do **Grupo B** (per-aplicacao: 22, 12, 13, 17, 23, 25, 19, 8, 21, 3) e **Grupo C** (per-aplicacao + per-cliente: 5, 6, 7, 29, 31) seguem eixo hierarquico fixo `applications/{backend|frontend|services}/{services|clients}/{discriminador}.md`, em trunk e em branches. Lentes do **Grupo A** (cross-app: 1, 4, 11, 14, 24, 2, 15, 20, 28, 16, 27, 10, 9, 18, 26, 30) permanecem em arquivo unico. Branches escrevem APENAS nas aplicacoes declaradas em `branch-manifest.md#intent.applications_in_scope`; toque fora = `application_scope_drift` (subtipo de `branch_intent_drift`). Branch e UNA — `branches/{NNN}-{slug}/` (v1.7.0+ — pasta numerada cronologicamente) cobre toda a evolucao, particionada internamente por aplicacao na modelagem e SDD, amarrada por um unico `branch-briefing.md` + `branch-manifest.md` + uma unica branch git em `{slug}-app/`. O `branch_slug` canonico (sem prefixo `NNN`) e a identidade — ver `_core/BRANCH_FOLDER_NAMING.md`. Mistura de eixos = `partition_violation` severidade `critical`. Razao: preserva narrativa unica de demanda sem perder cirurgia de execucao; permite branch cobrir evolucao mista (backend+frontend+i18n) com rastreabilidade total.

19. **Gramatica de fragmentacao coesa (v1.2.0+).** Todo substrato dividido (P17 ou P18) obedece gramatica estrita: arquivo-indice `{nome-base}.md` + partes em `{nome-base}/{eixo}/{discriminador}.md`. Cada parte tem cabecalho frontmatter contratual: `parent` (path do indice), `split_axis`, `discriminator`, `must_read_together_with[]` (lista de paths do conjunto coeso obrigatorio), `reading_contract: fragment_of_cohesive_set`. Cada parte abre com banner visivel em texto livre alertando que e fragmento e listando o conjunto coeso. Edges materializados pelo brain-map: `derived_from` (parte → indice), `sibling_of` (parte ↔ parte do mesmo split). Skill canonica `/brain-query cohesive {nome-base}` retorna conjunto coeso completo. Finding `partial_substrate_read` (severidade `critical`, bloqueante) em revisores quando agente le fragmento sem ler conjunto coeso. Protocolo canonico: `_core/COHESIVE_FRAGMENTATION_PROTOCOL.md`.

---
