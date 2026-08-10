---
description: "Backfill e auditoria do catalogo de Storybook (v1.49.0+). Cria stories para componentes da design system que ainda nao a tem, seguindo a modelagem de UI (Lentes 6, 7, 31) + a art direction canonizada. A rota primaria de producao de story e a co-producao no /implement (impl-executor); esta skill cobre backfill de catalogo legado, auditoria de cobertura e regeneracao pos-remodelagem. Invoca freshness gate antes e back-link reverso depois (v0.12.4+)."
argument-hint: "[nome do componente ou 'all' para todos os pendentes]"
non_user_invocable: false
protocol_skill_role: public_invocable
allowed-tools: [Read, Write, Edit, Glob, Grep, Bash]
---

# /storybook — Geracao de Storybook

## Contexto

O usuario quer gerar stories de Storybook para componentes da design system. Como skill **write-enabled** que produz artefato no `{slug}-app/` e ancora-se em modelagens da Lente 7 (e adjacentes 6 e 31), participa do contrato graph-first: le contra grafo atualizado e back-fill automatico apos gravar.

**Posicao no ciclo (v1.49.0+) — backfill e auditoria, nao a rota primaria.** Quando o ADR de stack adota Storybook, a story nasce **co-produzida com o componente** dentro do `/implement` (`impl-executor` §2.5), e o `impl-reviewer` §3.11 policia a cobertura (`storybook_coverage_gap`) e o consumo do catalogo (`storybook_catalog_bypass`). Esta skill cobre o que a co-producao nao alcanca: **backfill** de catalogo legado (componentes anteriores a v1.49.0 ou a adocao do Storybook), **auditoria** de cobertura sob demanda, e **regeneracao** apos remodelagem da Lente 7 / re-canonizacao da art-direction. E idempotente: nao regera story existente e atual.

## Instrucoes

### 1. Resolver o contexto do projeto

Localizar `metadata.yaml` na pasta corrente do projeto (Brain). Se nao existir, informar que nao ha projeto Dimmy ativo e parar.

### 2. Resolver active_track

Ler `metadata.yaml#active_track`. Se ausente: auto-migrar para `{ type: trunk, set_at: <agora>, set_by: storybook-skill, prior_track: null }` e avisar.

Resolver leitura de modelagens via track ativa:
- `type=trunk`: `{brain}/modeling/wave-N/...`.
- `type=branch`: `{brain}/modeling/branches/<slug>/wave-N/...` com fallback para trunk em artefato nao tocado.

### 3. Snapshot freshness gate (v0.12.4+)

Antes de ler qualquer modelagem, invocar `/brain-map check` (dry-run) para validar que `_graph/edges.yaml` reflete o estado corrente do Brain:

- **Diff vazio (snapshot fresh):** prossegue.
- **Diff nao-vazio (snapshot stale):** apresentar opcoes:
  ```
  Snapshot do grafo desatualizado: {N} arquivo(s) modificados desde o ultimo run_id.
    Ultimo run: {run_id} em {generated_at}
    Modificados: {lista resumida}

  Opcoes:
    [r] Rebuild snapshot agora ( /brain-map rebuild ) — recomendado.
    [w] Prosseguir com warning ( ancoras podem estar stale ).
    [n] Cancelar.
  ```
  Aguardar resposta. `r` invoca rebuild antes de seguir; `w` registra warning no header da story gerada (`<!-- generated_against_stale_snapshot: true; run_id: <id>; risk: ancora-pode-divergir -->`); `n` aborta.
- **Ancoras `broken` apontando para Lente 7 ou Componentes a gerar:** bloquear com mensagem listando paths broken e pedir correcao via `/spec-review` ou re-modelagem antes de prosseguir.

### 4. Verificar pre-requisito de stack

Stack deve incluir Storybook. Verificar via grep em ADRs do Stack Gate (`gates/stack/` na track ativa, com fallback para trunk se branch nao tocou): procurar a decisao de Storybook no ADR de design tooling. **(v1.49.0+)** O Stack Gate registra a decisao explicita (`storybook: adopted | declined` + racional) sempre que ha web client — logo, distinguir **tres** estados:

- **`adopted`** — prosseguir.
- **`declined`** (v1.49.0+) — o operador **recusou** o Storybook no Stack Gate, com racional registrado. Parar citando o ADR e o racional; nao tratar como lacuna. Se o operador mudou de ideia, orientar a reabrir a decisao via `/feature` (rota Stack) — a decisao e do gate, nao desta skill.
- **Ausente** (projeto legado, ou stack decidida antes de v1.49.0) — parar com mensagem orientando a modelar via `/feature` (rota Stack reopen) ou descartar.

### 5. Interpretar argumento

- **Nome do componente:** gerar story para esse componente.
- **`all`:** gerar stories para todos os componentes que tem modelagem (Lente 7) e nao tem story em `{slug}-app/.../stories/`. **(v1.49.0+)** O conjunto pendente exclui as stories **co-produzidas** pelo `impl-executor` (§2.5) — a varredura e por story ausente no app, nao por rota de origem, entao a co-producao ja sai naturalmente de fora. Nao regerar story existente e atual (idempotencia); regerar apenas quando a modelagem/art-direction mudou e a story ficou defasada.
- **Sem argumento:** listar componentes sem story e perguntar.

### 5.5. Consumir art direction canonizada quando presente (v1.41.0+)

Quando `core/art-direction/` foi canonizado, as stories ganham fidelidade a direcao de arte:
- **Organizar por element keys.** As stories seguem os element keys nomeados em `core/art-direction/_element-keys.md` (linguagem ubiqua), agrupadas pela secao/pagina de origem.
- **Consumir os blocos de token por secao** de `core/art-direction/pages/{page}.md` (referenciando `core/brand/03-brand-decisions.md`) para os controles/variantes das stories.
- **Estados de motion viram stories.** As micro-interacoes e reveals narrados na camada L3 ganham stories de estado (default / hover / reveal / reduced-motion), seguindo `skills/animation-implementation-protocol` para a execucao.

Quando `core/art-direction/` nao existe, a skill opera so a partir da modelagem (Lente 7 + adjacentes), como antes.

### 6. Ler modelagem (graph-first)

Para cada componente alvo:

1. Resolver path do artefato da Lente 7 (Components) na track ativa via active_track + fallback esparso.
2. Ler `sources[]`/`anchor_refs[]`/`manual_edges[]` do frontmatter para descobrir:
   - Lente 6 (UI Macro) — contexto de uso e variantes apresentadas.
   - Lente 31 (Surfaces) — em qual surface/tela esse componente vive.
   - Tokens compartilhados e especificos — via design system definido na Lente 5/29.
3. Ler corpo das modelagens com escopo restrito as variantes, estados e props do componente em questao.

### 6.1 Resolver sub-design-system (v0.14.0+)

Antes de decidir o layout do Storybook gerado, resolver para cada componente:

1. Ler `lens-06.md#sub_design_systems_by_client[]` — descobrir, para o `client` daquele componente, o `chosen_pattern` (`single_ds | dual_ds_public_routes_and_interface | hybrid_ds`) e o catalogo de `sub_design_systems[]`.
2. Ler `lens-07.md#component_catalog_by_sub_ds[]` — identificar em qual `(client, sub_ds_id)` o componente foi catalogado.
3. Resolver:
   - **Sub-DS aplicavel:** se primitivo compartilhado, registrar `sub_ds_id: shared` (raiz do client). Caso contrario, usar `sub_ds_id` do catalogo.
   - **Tokens aplicaveis:** `shared_tokens_path` (sempre) + `specific_tokens_path` do sub-DS (quando nao-shared).
   - **Storybook strategy do sub-DS:** ler `sub_design_systems[].storybook_strategy` (`shared_with_toolbar` default v0.14.0 | `isolated_per_sub_ds`).

Em projetos pre-v0.14.0 sem `sub_design_systems_by_client`, tratar como `single_ds` implicito (compatibilidade retroativa) — uma estrutura unica por client.

**Aviso explicito de modo legado (v0.15.0+):** quando este modo de compatibilidade for ativado, emitir warning **uma vez por execucao** ao usuario:

```
WARNING: projeto opera em modo legado pre-v0.14.0 — Lente 6 nao declara sub_design_systems_by_client[].
   Storybook sera gerado assumindo single_ds implicito (1 DS por client).
   Para migrar para v0.14.0+ (sub-design-systems explicitos):
     1. Rodar `/dag` para Onda 5 — eixo "sub-design-system pattern" sera apresentado.
     2. Decidir pattern por client (single_ds | dual_ds_public_routes_and_interface | hybrid_ds).
     3. Re-modelar Lentes 6, 7, 31 com campos novos.
     4. Re-rodar `/storybook` com sub-DS resolvidos.
   Sem migracao, este projeto nao se beneficia de sub-DS por rota — mas continua funcional.
```

Warning nao bloqueia execucao. Registrar em `evidence.legacy_mode: pre-v0.14.0_implicit_single_ds` no metadata da story gerada para auditoria.

### 7. Gerar story file

Cada story file deve cobrir:

- **Default story** — estado padrao com props minimas viaveis.
- **Variantes** — uma story por variante declarada na Lente 7 (`primary`, `secondary`, `destructive`, etc.).
- **Estados interativos** — `hover`, `focus`, `disabled`, `loading`, `error`, conforme a modelagem.
- **Composicoes** — componente em contexto (dentro do template/pagina onde mais aparece, conforme Lente 6).

Header do arquivo gerado declara `brain_anchor` apontando para o artefato da Lente 7 que originou a story, alem do sub-DS resolvido:

```ts
/**
 * Brain anchor: modeling/wave-5/lens-07-components.md#<componente-slug>
 * Generated by /storybook v0.14.0+
 * Track: {trunk | branches/<slug>}
 * Snapshot run_id: {run_id consultado em /brain-map check}
 * Client: {web | mobile | extension | desktop}
 * Sub-DS: {sub_ds_id ou "shared"}  // v0.14.0+
 * Sub-DS nature: {public-routes-ds | interface-ds | hybrid-ds | single | shared}
 */
```

Gravar story em `{slug}-app/` na localizacao convencional do Storybook, hierarquizada por sub-DS (v0.14.0+):

- **Estrategia default `shared_with_toolbar` (1 Storybook por client):**
  - Configuracao `.storybook/` unica na raiz do client.
  - Toolbar globals em `.storybook/preview.{ts,tsx}` permite alternar entre sub-DS (carrega `specific_tokens_path` do sub-DS selecionado, sobrescrevendo `shared_tokens_path`).
  - Stories organizadas por path/title: `Shared/{Primitive}` para primitivos compartilhados; `{sub_ds_id}/{Composite|Template|Page}/{Component}` para sub-DS especificos.
  - Exemplo: `web/src/.../Button.stories.tsx` -> title `Shared/Primitives/Button`; `web/src/.../public-routes/HeroBanner.stories.tsx` -> title `web-public-routes-ds/Composites/HeroBanner`.

- **Estrategia alternativa `isolated_per_sub_ds` (1 Storybook por sub-DS):**
  - `.storybook/` separada por sub-DS na pasta `{client}/{sub_ds_id}/.storybook/`.
  - Build separado, deploy separado.
  - Usar quando branding/tipografia/grid sao integralmente distintos entre `public-routes-ds` e `interface-ds`.

Resolver estrategia a partir de `sub_design_systems[].storybook_strategy` da Lente 6 do client em questao.

### 8. Back-link reverso automatico (v0.12.4+)

Apos gravar todas as stories desta invocacao, invocar:

```
/brain-map reverse-link-only --target modeling/wave-5/lens-07-components.md --track <resolvido do metadata.yaml#active_track>
```

**`--track` e OBRIGATORIO (v1.88.0+).** Sem ele o comando resolve o **trunk**, e numa sessao de branch o caminho nao existe — alvo inexistente nao tem aresta a percorrer, entao **nao ha erro, nao ha aviso, nao ha saida**: o passo "roda" e nao faz nada. Medido: **14 de 14** specs do trunk com o relatorio em `consumers[]` contra **0 de 5** na branch, com cinco relatorios ja em disco. O passo descreve-se como o que "fecha o loop bidirecional Brain <-> App" — **em branch esse loop nunca fechou, em nenhum projeto, desde que branches existem**. O hook do proprio plugin ja emitia a forma correta; eram as skills que o contradiziam.

(repetir para cada artefato da Lente 7 referenciado, e tambem para artefatos das Lentes 6 e 31 cujos componentes geraram story).

Operacao idempotente, sem human-gate. Back-fill insere o storybook-anchor em `consumers[]` do artefato-alvo, fechando o ciclo:

- **Antes:** Lente 7 -> componente modelado (sem rastro de quem consome).
- **Depois:** Lente 7 -> componente modelado -> `consumers: [{ kind: storybook, path: {slug}-app/.../{Component}.stories.tsx, run_id: <id> }]`.

A bidirecionalidade Brain <-> Storybook <-> Codigo (descrita em `_core/PLUGIN_BRIEFING.md`) passa a ser auditavel via `/brain-query consumers modeling/wave-5/lens-07-components.md`.

### 9. Confirmar ao usuario

```
Stories geradas: {N}
Componentes cobertos: {lista}
Track: {ativa}
Snapshot run_id: {run_id}
Back-link reverso: aplicado em {M} artefato(s) da Lente 7 (e adjacentes).

Proximo passo sugerido: rodar Storybook localmente ( npm run storybook ) e revisar.
Quando alteracoes no Storybook impactarem a geometria modelada, propagar de volta ao
Brain via `/feature` (rota Modelagem) — bidirecionalidade Brain <-> Storybook <-> Codigo.
```

## Cuidados

- **Nao tocar no Brain.** Stories vivem em `{slug}-app/`. O unico efeito no Brain e o back-link reverso em `consumers[]` (idempotente, via `/brain-map reverse-link-only`).
- **Nao gerar story para componente sem modelagem.** Se a Lente 7 nao tem entrada para o componente solicitado, parar com mensagem orientando a modelar primeiro via `/feature`.
- **Branch e trunk:** quando active_track e branch, ler modelagem da branch primeiro; se a branch nao tocou aquele componente, fallback ao trunk. Nunca cruzar branches.
- **Snapshot stale com warning (`w`):** registrar `generated_against_stale_snapshot: true` no header da story facilita auditoria posterior; nao e bloqueio mas e cicatriz.
