---
type: canonical_protocol
substrate_status: monolith
protocol_id: DAG_DERIVATION_CONTRACT
introduced_in: "1.35.0"
last_updated_at: "2026-07-06"
generated_artifact: "_core/DECISION_AXES_BY_LENS.md"
source_of_truth: "_core/MODELING_PORTAL/core/lens-NN-{slug}/axis-cross.md (32 arquivos)"
generator: "agents/transversal/dag-derive.md (skill /derive-dag)"
consumers:
  - agents/transversal/dag-derive.md
  - skills/dag-derive/SKILL.md
  - skills/plugin-coherence-check/SKILL.md
  - agents/transversal/self-improve.md
  - agents/modeling/decision-axes-gate.md
---

# Contrato Canonico de Derivacao Portal → DAG

**Tipo:** Contrato do artefato derivado (doutrina de modelagem do plugin)
**Introduzido em:** v1.35.0
**Artefato gerado:** `_core/DECISION_AXES_BY_LENS.md` (o DAG plano)
**Fonte da verdade:** os 32 `_core/MODELING_PORTAL/core/lens-NN-{slug}/axis-cross.md`
**Gerado por:** `/derive-dag` (agente `dag-derive`, modo `rebuild`)
**Referencias canonicas:** `_core/MODELING_AND_STACK_PIPELINE.md` (ordem/nomes de onda), `_core/PROTOCOLO_SINCRONIA_BIDIRECIONAL_PORTAL_DAG.md` (protocolo de derivacao), `schemas/_graph/sqlite-schema.md` (o precedente "no reverse writes" do grafo)

---

## Proposito e doutrina

A partir de v1.35.0 o `_core/DECISION_AXES_BY_LENS.md` (o DAG plano — a lista consolidada eixo-a-eixo das 32 lentes, navegada pelo `decision-axes-gate` antes de cada onda) e um **artefato 100% DERIVADO** dos `axis-cross.md` do MODELING_PORTAL. Ele substitui o espelhamento manual bidirecional que vigorou de v1.13.0 a v1.34.0 — mecanismo que, por depender de disciplina humana, garantia drift ao longo das versoes (admitido no proprio `_core/PROTOCOLO_SINCRONIA_BIDIRECIONAL_PORTAL_DAG.md`).

**Contrato canonico (inviolavel):**

1. **Fonte da verdade = os 32 `axis-cross.md` do Portal.** O DAG e **sempre reconstruivel** a partir deles + o frame template deste contrato; **nunca e editado a mao**. (Principio "no reverse writes" — o artefato derivado nunca escreve na fonte. Mesmo principio que v1.34.0 aplicou ao `brain.db` — ver `schemas/_graph/sqlite-schema.md:15-25`.)
2. **DAG = projecao read-only.** Editar um eixo, uma opcao ou a nota de um eixo acontece SO no `axis-cross.md` da lente; depois roda-se `/derive-dag rebuild`. Nao ha segunda copia para divergir.
3. **Consumo em runtime inalterado.** `decision-axes-gate` e as 32 lentes continuam lendo o mesmo `_core/DECISION_AXES_BY_LENS.md` por bloco de onda. So mudou QUEM escreve o arquivo (agora o gerador, nao a mao).
4. **Determinismo + idempotencia.** `generate(Portal)` e byte-deterministico; rodar duas vezes sobre o Portal inalterado produz o mesmo DAG byte-a-byte.
5. **Verificacao = igualdade.** `plugin-coherence-check` categoria O afirma `DECISION_AXES_BY_LENS.md == generate(Portal)` (finding `dag_not_derived`, `high`, bloqueia bump). Nao ha mais sub-categorias de drift bidirecional — nao existem duas copias mantidas a mao.

**Runtime:** `python3` stdlib (preferido — parsing + emit no mesmo script) OU `sqlite3` CLI para introspeccao. Zero dependencia externa. O gerador NAO usa PyYAML — o frontmatter dos `axis-cross.md` e parseado por regex (mesma disciplina do `hooks/brain_drift_check_hook.py`).

---

## Contrato de PARSE (axis-cross.md → eixos)

O parser varre cada `axis-cross.md` e extrai eixos com esta gramatica estrita:

### R1 — Discriminador de tabela de eixos: **1a coluna do header == `Eixo`**

Uma tabela markdown e uma **tabela de eixos** se, e somente se, a primeira celula da sua linha de header (case-insensitive, trim) e `Eixo`. Este e o unico invariante que sobrevive a TODAS as variacoes de header de secao:

- `## Eixos de decisao (cross-reference)` — 32 lentes.
- `## Eixos novos v1.13.0+` — 29 lentes.
- `## Eixos estendidos (v1.23.0+ — extras frequentemente uteis)` — lens-32.
- `## Eixos v1.21.0+ — Fecham 9 Harness Dimensions + EDD` (+ H3 sub-tabelas) — lens-21.
- H3 sub-tabelas sob o 1o H2 — lens-31 (`### Decisoes Transversais`, `### Eixos novos v1.13.0+ (per surface)`).

Tabelas cuja 1a coluna NAO e `Eixo` sao **ignoradas** (nao sao eixos): arquetipos/recomendacoes (`| Combinacao | ... | recomendada | rationale |`), matrizes cross-lens (`| Lente 8 | Lente 32 | Status |`), etc. O discriminador dispensa qualquer heuristica por nome de secao.

### R2 — Colunas

- **col0 = nome do eixo.** Remover os `**` de bold que envolvem a celula inteira; trim.
- **col1 = opcoes.** Copiadas **verbatim** (nao re-split/re-join, **nenhum strip** — preserva opcoes com `/` interno como `Core/Supporting/Generic`, `CI/CD`, `24/7`, e preserva notas bold sentence-final como `. **Pre-decidido por metadata.yaml#product_locales...**`).
- **col2 = `Nota`** (opcional): quando o header da 3a coluna e `Nota` (case-insensitive), a celula alimenta o sufixo de prosa do bullet (R5). Qualquer OUTRA 3a coluna (`Dimensao fechada`, `Pilar EDD`, ...) e **Portal-only** e NAO alimenta o DAG por si — o conteudo que o DAG precisa dela ja deve estar absorvido em col0 (ver Nota de migracao lens-21 abaixo). col3+ sempre descartadas.

### R3 — Ordem intra-arquivo

Todas as tabelas de eixos de um `axis-cross.md` (H2 cross-reference + qualquer 2o/3o H2 de "Eixos ..." + H3 sub-tabelas) achatam em UMA lista de bullets por-lente, na ordem de documento.

### R4 — Higiene de fonte: sem bold em opcao individual (fonte, nao gerador)

O DAG NAO usa bold em opcoes — so no nome do eixo. O gerador emite col1 **verbatim, sem strip** (R2). Portanto a **fonte** (`axis-cross.md`) NAO pode conter bold envolvendo uma opcao individual (entre delimitadores ` / `). Ate v1.34.0 havia 5 casos (todos na lens-24: `**counter-positioning (Helmer)**`, `**process power (Helmer)**`, `**cornered resource (Helmer)**`, `**land-and-expand**`, `**ICP formal ...**`) — removidos do Portal em v1.35.0 para alinhar fonte e output. Bold sentence-final (notas como `. **Pre-decidido...**` em L5/L29) e PRESERVADO — e nota, nao opcao.

### R5 — Delimitador de opcoes (so para auditoria)

Para o *check* de fidelidade (nao para reserializar), opcoes sao delimitadas por ` / ` (espaco-barra-espaco) — nunca por `/` sem espacos. Como col1 e emitida verbatim, o split nunca e necessario na geracao.

---

## Contrato de EMIT (eixos → bullets do DAG)

### Formato do bullet

```
- **{col0}:** {col1_bold_stripped}.
```

Quando ha coluna `Nota` preenchida, o bullet ganha o sufixo de prosa (o DAG NAO fecha esses com ponto — a prosa e livre):

```
- **{col0}:** {col1_bold_stripped} — {nota}
```

Transform da celula: `| **Name** | opts |` → `- **Name:** opts.` — inserir `- `, mover o `:` para dentro do bold (`**Name:**`), dropar os pipes, append `.` (ou ` — nota` quando ha Nota). Marcadores de versao inline (`(v1.13.0+)`, `(v1.21.0+)`, `(v1.23.0+)`) ficam DENTRO do bold do nome, verbatim de col0.

### Agrupamento e ordem

- **O agrupamento de ondas, a ordem intra-onda e os nomes de onda sao FRAME** (autoritativos), codificados em `WAVE_ORDER`/`WAVE_HDR` do gerador (`hooks/derive_dag.py`) e espelhados na secao **frame-template** deste contrato (tabela de nomes + bloco "Ordem intra-onda"). As lentes agrupam sob os headers `## Onda N — {Nome}` na ordem `WAVE_ORDER[N]`; o gerador NAO le o campo `wave:` do frontmatter para montar o agrupamento (le apenas `lens_number:` de cada `axis-cross.md`).
- O campo `wave:` do frontmatter dos 32 `axis-cross.md` NAO e a fonte do agrupamento — e um **cross-check**. O modo `check` do gerador LE o `wave:` dos 32 axis-cross e compara a membership declarada contra a membership do frame (`WAVE_ORDER`); qualquer divergencia (lente em onda diferente, lente sem campo `wave:`, lente no frontmatter fora do frame) FALHA com exit 2 e finding `wave_frontmatter_drift` (ou `wave_frontmatter_missing` para campo ausente). O modo `rebuild` trata a mesma divergencia como um `dag_corrected_from_portal`: bloqueia a escrita sem `--apply`. Assim frame e frontmatter **nunca driftam em silencio** — editar o `wave:` de uma lente sem alinhar o frame e detectado, em vez de ignorado.
- **Ordem intra-onda** espelha `_core/MODELING_AND_STACK_PIPELINE.md` (bloco "Resumo visual da pipeline", `Onda N (...): DAG → NN → NN → ... → Wave Review`), congelada literalmente em `WAVE_ORDER` (ver secao frame-template).

---

## Frame template (o "chrome" do documento — literal neste contrato)

Tudo que nao e eixo/opcao/nota e **frame estavel** — doutrina do documento, nao conteudo de eixo. O gerador embrulha o corpo derivado com este frame. Componentes:

### Preambulo (linhas 1-27 do DAG gerado)

```markdown
# Eixos de Decisao por Lente

**Tipo:** Catalogo canonico (DAG canonico do plugin) — **artefato DERIVADO (v1.35.0+)**.
**Fonte da verdade:** `_core/MODELING_PORTAL/core/lens-NN-{slug}/axis-cross.md` (32 arquivos). Este arquivo e GERADO por `/derive-dag` a partir deles + o frame de `_core/DAG_DERIVATION_CONTRACT.md`. **NAO editar a mao** — editar o `axis-cross.md` da lente e rodar `/derive-dag rebuild`.
**Gerado por:** `agents/transversal/dag-derive.md` (modo `rebuild`).
**Consumidores:** `decision-axes-gate.md`, skill `/dag`, 32 agentes de lente (input estruturado).
**Contrato de derivacao:** `_core/DAG_DERIVATION_CONTRACT.md`. Protocolo: `_core/PROTOCOLO_SINCRONIA_BIDIRECIONAL_PORTAL_DAG.md`.

---

## Como ler

Cada lente lista seus **eixos de decisao**. Cada eixo tem:
- **Nome** — sintese do eixo.
- **Opcoes** — posicoes possiveis extraidas literalmente do Portal.
- **Nota** (quando aplicavel) — prosa explicativa do eixo, absorvida do `axis-cross.md`.

O agente `decision-axes-gate` apresenta cada eixo ao usuario com:
- Recomendacao + risco + trade-offs ancorados no briefing/ondas anteriores.
- Captura de escolha humana (human-gate).
- Saida estruturada em `_dag.md` da onda corrente.

A lente correspondente recebe `_dag.md` como input e modela **dentro** das opcoes escolhidas.

---
```

### Nomes das 9 ondas (headers `## Onda N — {Nome}`)

| Onda | Header canonico do DAG |
|------|------------------------|
| 0 | `## Onda 0 — Enquadramento` |
| 1 | `## Onda 1 — Restricoes Externas` |
| 2 | `## Onda 2 — Nucleo Semantico do Produto` |
| 3 | `## Onda 3 — Estrutura` |
| 4 | `## Onda 4 — Abstracoes e Fronteiras` |
| 5 | `## Onda 5 — Experiencia` |
| 6 | `## Onda 6 — Execucao` |
| 7 | `## Onda 7 — Plataforma e Economia` |
| 8 | `## Onda 8 — Validacao e Continuidade` |

(Os nomes do DAG sao ASCII sem acento, distintos dos rotulos do pipeline `_core/MODELING_AND_STACK_PIPELINE.md` que carregam acento — por isso vivem literais aqui.)

### Ordem intra-onda (de `_core/MODELING_AND_STACK_PIPELINE.md`)

```
Onda 0: 24 → 2 → 15
Onda 1: 20 → 28 → 16
Onda 2: 1 → 4 → 11
Onda 3: 22 → 14 → 3 → 27
Onda 4: 10 → 12 → 9
Onda 5: 5 → 31 → 6 → 7 → 29
Onda 6: 13 → 21 → 17
Onda 7: 23 → 25 → 19
Onda 8: 8 → 18 → 26 → 30 → 32
```

### Sufixos de header de lente (nao derivaveis de `lens_name:`)

| Lente | Header do DAG |
|-------|---------------|
| 10 | `### Lente 10 — Estrutural e Semantica (MDA)` |
| 21 | `### Lente 21 — Harness Engineering (AI/Agentic)` |
| 22 | `### Lente 22 — Sistemas (Arquitetura de Referencia)` |
| 32 | `### Lente 32 — Static Code Quality (v1.23.0+, lente NOVA)` |

Demais lentes: `### Lente {n} — {nome curto canonico}` (tabela de nomes curtos no proprio contrato/gerador; os nomes curtos do DAG sao mais enxutos que `lens_name:` do frontmatter).

### Blockquotes de onda/lente

- **Onda 5** abre com o blockquote canonico `> Nota canonica sobre i18n (v1.0.0+)...` (pre-decisao de `metadata.yaml#product_locales`).
- **Lente 32** abre com `> Cobre metricas ESTATICAS...`.
- **Gates** (nao sao ondas de eixo): `## Architecture Decision Gate (entre Onda 1 e Onda 2)` + blockquote; `## Stack Decision Gate (entre Onda 7 e Onda 8)` + blockquote. Inseridos entre Onda 1→2 e Onda 7→8.

### Trailers globais (apos a ultima lente)

- `## Phase 2 (pos-Stack Gate) — Lentes que reabrem com stack concreta` + blockquote + lista `Lentes com Phase 2: 3, 7, 8, 10, 11, 12, 13, 17, 21, 22, 23, 25, 26, 31, 32 (15 lentes ...)`.
- `## Princípio de uso` + paragrafo.

> **Notas canonicas por-eixo/onda** (ex.: a nota de i18n nos eixos das lentes 5 e 29, `**Pre-decidido por metadata.yaml#product_locales...**`) sao absorvidas como parte da **col1 verbatim** ou da coluna **Nota** do eixo no Portal — nao sao frame. Ver Nota de migracao abaixo.

---

## Migracao de conteudo DAG-only para o Portal (v1.35.0 — Rota A)

Para o DAG ser 100% derivado, o conteudo que hoje vive so no DAG foi absorvido no Portal:

1. **Prosa por-eixo** (` — texto`) — coluna opcional `Nota` adicionada aos 10 `axis-cross.md` com prosa (lens 32, 21, 12, 16, 15, 8, 6, 5, 29, 27).
2. **lens-21 — coluna `Dimensao fechada`:** o sufixo que o DAG fabricava (`(v1.21.0+, fecha 9 dimensoes — {dim})`) foi **absorvido no proprio nome do eixo (col0)** no `axis-cross.md`, e a coluna `Dimensao fechada` mantida apenas como metadata Portal-only (descartada pelo gerador via R2). Assim o gerador permanece um transform mecanico sem caso especial por-lente.
3. **lens-8 — drift real corrigido:** o Portal ainda listava `Testes de IA`; o DAG ja o renomeara para `Mocks para componentes estocasticos (v1.21.0+, ex-Testes de IA — movido para Lente 21)`. Como o Portal e a fonte, a renomeacao foi propagada PARA o `axis-cross.md` da lens-8 (o Portal ganha a versao canonica atual).

Apos a absorcao, `generate(Portal)` reproduz o DAG committed byte-a-byte (modulo os drifts reais corrigidos, apresentados no human-gate como `dag_corrected_from_portal`).

---

## Verificacao + human-gate

- **`check` (dry-run):** re-deriva em memoria, diffa contra o DAG committed. Diff vazio = limpo.
- **`rebuild` (escreve) com three-way diff:** NUNCA sobrescreve silenciosamente.
  - `derived == current` → escreve.
  - Diferenca em regiao derivada (Portal difere do bullet do DAG) → finding `dag_corrected_from_portal` com before/after → **human-gate** antes de escrever (mesma postura de `brain-map` auto-fix). O Portal ganha (e a fonte); o operador confirma.
- **Idempotencia:** `rebuild` 2x sobre Portal inalterado = DAG byte-identico.
- **Duplicatas legitimas** (ex.: opcoes repetidas em lens-21/31 que existem em ambos os lados) round-trip identicas — nao sao flag; se o operador dedupar o Portal, o proximo `rebuild` corrige o DAG como win.

---

## Segunda saida da derivacao — `DECISION_AXES_INDEX.md` (v1.94.0+)

`/derive-dag rebuild --apply` escreve **dois** artefatos derivados, nao um:

| Saida | O que e |
|---|---|
| `_core/DECISION_AXES_BY_LENS.md` | o DAG plano, para leitura humana e para o gate |
| `_core/DECISION_AXES_INDEX.md` | o **indice** `{axis_id, lens, label, source}`, para resolucao mecanica |

**Por que o indice existe.** `axis_id` e a chave canonica desde a v1.78.0 e vivia **apenas dentro da prosa** do DAG e dos `axis-cross.md`: nao havia lugar de onde resolve-lo. `deferred_axes[]` aponta eixos, e **nada podia conferir se o eixo apontado existe** — um deferral para `axis_id` inexistente era **indistinguivel** de um deferral legitimo.

**`source` torna a reescrita de rotulo legivel.** O id deriva do par (lente, rotulo); reescrever o rotulo **muda o id**. Com a fonte ao lado, o diff mostra `id_velho -> id_novo` **na mesma fonte**, e a reescrita para de parecer *"um eixo sumiu e outro nasceu"*.

**`axis_id_collision` — a chave que deixou de identificar.** Duas linhas cujo id colide nao sao dois eixos: sao um eixo duplicado, ou dois que a chave nao distingue. Nos dois casos, tudo que aponta por `axis_id` passa a apontar para uma **ambiguidade**. Reportado por `check` e `rebuild`, nunca silenciado.

> **Achado da primeira rodada, registrado porque e a prova do mecanismo:** o indice encontrou **uma colisao real** no proprio Portal — a lente 08 tinha **duas linhas com conteudo identico**, diferindo so por parenteses no rotulo (`Test smells review (Meszaros 2007)` e `Test smells review Meszaros 2007`). A duplicata existia ha versoes e nenhuma verificacao a alcancava, porque nada comparava eixos **por chave**. Removida na v1.94.0; a contagem de eixos caiu de 1.547 para **1.546**, e a queda e a correcao.

**O indice e 100% derivado**, como o DAG: nunca editado a mao (principio "no reverse writes").

## Compatibilidade e migracao

- `affects_materialized_projects: false` — o DAG vive no `_core/` do plugin, consumido read-only por projetos via `consults_canonical`. Nada em `{slug}-brain` muda. Migracao `v1.34.0-to-v1.35.0` e `chain_continuity_bump`.
- Refs estaveis preservadas: `protocol_id` de `_core/PROTOCOLO_SINCRONIA_BIDIRECIONAL_PORTAL_DAG.md` (reescrito in-place para "protocolo de derivacao") e o path `_core/DECISION_AXES_BY_LENS.md` (inalterado — so muda quem o escreve).
