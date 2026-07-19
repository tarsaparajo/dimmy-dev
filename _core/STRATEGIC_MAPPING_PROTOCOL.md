# STRATEGIC_MAPPING_PROTOCOL — Protocolo Canonico de Strategic Mapping

**Versao:** 2.0.0
**Introduzido em:** v1.17.0 (2026-05-29)
**Atualizado em:** v1.24.0 (2026-06-02) — **doutrina retificada**: SM e camada paralela transversal agnostica ao projeto, NUNCA canonizada, NUNCA mapeada no Brain, NUNCA traqueada no grafo, NUNCA entra na pipeline canonica
**Tipo:** Protocolo canonico opt-in agnostico ao projeto
**Consumido por:** `strategic-mapper`, `strategic-definer`, skills `/strategic-map` + `/strategic-def`, skills doutrinarias internas (`strategic-abstraction`, `strategic-mapping-folder-structure`, `strategic-abstraction-audit`)

---

## 1. Proposito — Princípio da Agnose ao Projeto

Strategic Mapping (SM) e capacidade canonica do plugin para **extrair conhecimento estrategico de um projeto especifico para uso agnostico em outros contextos**. O proposito explicito e dar ao operador uma camada estruturada onde conceitos importantes, taxonomias consolidadas, decomposicoes analiticas e insights que **nasceram no contexto de um projeto** possam ser destilados em formato **navegavel, auditavel e reutilizavel** em **outros cases, outros projetos, outras finalidades — completamente fora do escopo do projeto onde nasceram**.

SM e **camada paralela transversal agnostica ao projeto**. Reside em `{repo-root}/_strategic/` (sibling de `core/`) apenas por conveniencia operacional — o operador trabalha dentro do contexto do projeto, captura insights, e usa o plugin para estrutura-los. Mas o conteudo em `_strategic/` **nao tem relacao de mao-dupla com o projeto**: ele extrai do projeto, nunca volta para o projeto.

**Os 5 invariantes da agnose ao projeto (canonicos, inviolaveis):**

1. **NAO e canonizavel.** SM **NUNCA** sera apontado pelo briefing como verdade empirica. `/canonize` **nao opera** sobre `_strategic/`. `/ingest --from-core` **nao opera** sobre `_strategic/`. Nao existe transicao `pre-canonical -> canonical` em SM — SM existe apenas em estado **paralelo permanente**.

2. **NAO e mapeado no Brain.** O agente `brain-map` **nao varre** `_strategic/`. O snapshot `_graph/edges.yaml` + `_graph/index.yaml` **nao contem** nodes nem edges referenciando `_strategic/`. Nao existe edge type para SM. SM nao aparece em `/brain-query`, `/brain-trend`, `/brain-graph-export`.

3. **NAO entra na pipeline canonica.** Lentes de modelagem **nao consultam** `_strategic/` como input. Specs SDD **nao referenciam** `_strategic/`. Tasks de implementacao **nao ancoram** em `_strategic/`. Gates (Architecture, Stack) **nao deliberam** sobre `_strategic/`.

4. **NAO entra em radar de gaps.** `/radar`, `/readiness`, `/sync`, `/status`, `/plugin-coherence-check` **excluem explicitamente** `_strategic/` do escopo de varredura. SM em estado nao-canonizavel **nao gera finding** de drift, lacuna, divergencia ou ausencia de cobertura — porque por design **nao existe contrato de cobertura entre SM e o projeto**.

5. **NAO afeta versionamento ou migracao do projeto.** Mudancas no conteudo de `_strategic/` **nao bumpam** briefing version, nao demandam revisao de modelagem, nao geram entrada em `bug-log.md`. Operador pode editar, mover, ou deletar `_strategic/{slug}/` a qualquer momento sem consequencia para o substrato canonico do projeto.

**Casos de uso canonicos** (todos extracoes para uso externo agnostico):
- Destilar taxonomia de concorrentes observada em um projeto SaaS para reutilizar em pitch de novo projeto.
- Extrair framework de decomposicao de stack tecnologica para reaplicar em diferentes contextos.
- Capturar mapa de regulacoes compliance estudadas em um vertical para reutilizar em vertical adjacente.
- Estruturar narrativa de pricing por arquetipo descoberta em um produto para reaplicar em portfolio.
- Codificar padrao de personas + JTBD validado em um mercado para referencia em outro mercado.

**O que NAO e:**
- NAO e prova empirica do projeto (isso e `/empirical` → `core/`).
- NAO e briefing narrativo do projeto (isso e `/ingest` → `briefing.md`).
- NAO e ADR do projeto (isso e modelagem + gates).
- NAO e spec executavel de fatia (isso e SDD).
- NAO e documento de referencia interno do projeto (isso e Brain).

---

## 2. Camada paralela transversal — relacao com `core/` e Brain

Strategic Mapping vive em `{repo-root}/_strategic/{slug-mapping}/` **sibling de `core/` no repo root**. Embora compartilhe a localizacao geografica do repo, **nao compartilha lifecycle, contrato canonico nem semantica de pipeline** com nada do projeto.

| Aspecto | `{slug}-brain/` | `core/` | `_strategic/` |
|---|---|---|---|
| **Camada** | Substrato canonico | Verdade empirica candidata | Camada paralela transversal |
| **Pipeline** | Centro da pipeline | Entra via `/canonize` | **NUNCA entra** |
| **Brain map** | Mapeado | Mapeado (`empirical_anchor`) | **NAO mapeado** |
| **Versionamento** | Bumpa briefing/projeto | Apontamento bumpa briefing | **Nao afeta** versionamento |
| **Auditoria** | Sujeito a `/radar` | Sujeito a `/radar` | **Excluido** de `/radar` |
| **Destinatario** | Modelagem + SDD + Impl | Modelagem (lentes consultam) | **Uso externo agnostico** |
| **Removivel** | Nao (substrato) | Apenas se nao canonizado | **Sim, a qualquer momento** |

**Layout canonico do repo:**

```
{repo-root}/
├── AGENTS.md (real) + CLAUDE.md (symlink)  ← Mapa raiz do projeto
├── {slug}-brain/                   ← Substrato canonico do projeto
├── {slug}-app/                     ← Codigo executavel do projeto
├── core/                           ← Verdade empirica do projeto (candidata a canonizacao)
│   ├── partner-discovery/
│   └── chart-acquisition/
└── _strategic/                     ← Camada paralela transversal agnostica (NAO faz parte do projeto)
    ├── competitive-landscape/      ← Strategic Mapping para uso externo
    ├── segmentation-matrix/        ← Strategic Mapping para uso externo
    └── stack-options/              ← Strategic Mapping para uso externo
```

**Lazy materialization:** `{repo-root}/_strategic/` so existe apos primeiro `/strategic-map`. Projeto que nunca invoca o comando nunca tem a pasta materializada — zero ruido para quem nao usa SM.

**Slug reservado:** `_strategic` e `_definitions` sao slugs reservados — `/strategic-map _strategic` e `/strategic-map _definitions` sao bloqueados.

---

## 3. Anatomia canonica de um Strategic Mapping

Todo SM tem **estrutura tripartite obrigatoria**:

### 3.1 README.md (indice + sumario executivo)

`_strategic/{slug-mapping}/README.md` carrega:

1. **Header canonico simplificado** (campos: `name`, `description`, `created_at`, `canonical_topic: strategic_mapping`, `pointed_from_briefing: false` — **fixo `false`, nao mutavel**). Sem campos de drift, sem `briefing_version_at_last_update`, sem `consumers[]`. Header e auto-descritivo, nao serve para coordenar com pipeline.
2. **Sumario executivo** (1-3 paragrafos densos sem prosa floreada): o que e o mapping, qual conhecimento estrategico estrutura, **para que tipo de uso externo se destina**.
3. **Estrutura do mapping** (tabela): subdivisoes do mapping + responsabilidade de cada.
4. **Definicoes ancoradas** (referencias para `_definitions/`).
5. **Status do mapping** (apenas: data ultima revisao + completude percebida). Sem flag de drift contra briefing — drift nao existe nesta camada.

### 3.2 Subpastas tematicas (eixos da decomposicao)

Cada eixo de decomposicao do mapping vira **subpasta tematica** dentro de `_strategic/{slug-mapping}/`. Heuristica de subdivisao em `skills/strategic-mapping-folder-structure/SKILL.md`.

Exemplos:
- **Positioning landscape:** `competitors-direct/`, `competitors-adjacent/`, `substitutes/`, `non-consumption/`.
- **Segmentation matrix:** `personas/`, `jobs-to-be-done/`, `segments-cross/`.
- **Stack options:** `frontend/`, `backend/`, `data-layer/`, `infra/`.

Cada subpasta carrega arquivos `.md` ricos com analise estruturada (NAO bullets soltos — vocabulario canonico de mercado em prosa densa).

### 3.3 `_definitions/` (vocabulario controlado — RESERVADO)

Pasta especial `_definitions/` carrega arquivos `.md` com **definicoes canonicas dos termos** usados no mapping inteiro. Funciona como mini-glossario interno ao mapping.

**Invariantes do `_definitions/`:**

1. **Nome reservado** — `_definitions/` NAO pode ser passada como argumento de subdivisao tematica em `/strategic-map`.
2. **Arquivos atomicos** — cada `.md` em `_definitions/` define UM termo.
3. **Frontmatter contratual** — cada arquivo carrega `term`, `aliases[]`, `domain`, `source` (referencia bibliografica quando aplicavel).
4. **Crescimento sob demanda** — `/strategic-def {slug-mapping} {termo}` cria/edita arquivos em `_definitions/`.

---

## 4. Heuristica de subdivisao tematica (densidade canonica)

Conforme `skills/strategic-mapping-folder-structure/SKILL.md`:

| Densidade alvo | Subdivisao |
|---|---|
| **< 8kB total** | Mapping inteiro em README.md (sem subpastas tematicas). |
| **8-20kB total** | README.md + 2-4 subpastas tematicas com 1-2 arquivos cada. |
| **> 20kB total** | README.md + 4-8 subpastas tematicas com arquivos atomicos por eixo. |

**Princípio:** subdivisao reflete decomposicao **estrategica natural** do dominio, NAO contagem de arquivos.

---

## 5. Os 4 invariantes da abstracao estrategica

Conforme `skills/strategic-abstraction/SKILL.md` — toda capacidade que materializa SM (mapper + definer) consulta antes de operar:

### Invariante 1 — Vocabulario canonico de mercado

Termos taxonomicos consolidados em ingles (DDD, Bounded Context, TAM/SAM/SOM, Three Horizons, MoSCoW, RICE, Strangler Fig, Headless Compound, etc.). Prosa operacional em portugues com acentuacao completa (UTF-8, v1.61.0+). **Nunca reinventar nomenclatura**.

### Invariante 2 — Prosa densa, nao bullets soltos

SM nao e checklist. Cada secao e **paragrafo denso analitico** — bullets so quando enumeram entidades discretas.

### Invariante 3 — Trade-offs explicitos, nao recomendacao implicita

Toda opcao analisada expoe trade-offs com **vantagens E desvantagens** explicitas.

### Invariante 4 — Ancoragem em definicoes

Termos nao-triviais ancoram em `_definitions/{termo}.md` via link relativo.

---

## 6. Fluxo canonico operacional

### 6.1 Criacao via `/strategic-map`

```bash
/strategic-map <slug-do-mapping>
/strategic-map <slug> --topic "<descricao curta do mapping>"
/strategic-map <slug> --themes "tema1,tema2,tema3"
/strategic-map <slug> --dry-run
```

**Comportamento:**

1. Validar `<slug>` (kebab-case, max 50 chars, sem caractere reservado, NAO igual a `_definitions` nem `_strategic`).
2. Validar que `_strategic/{slug}/` nao existe (idempotencia: se existir, oferecer modo extend).
3. Verificar lazy materialization da pasta agregadora — se `_strategic/` nao existe, criar via `Write` em `_strategic/.gitkeep` antes de prosseguir.
4. Invocar agente `strategic-mapper` que:
   - Consulta `skills/strategic-abstraction/` (4 invariantes).
   - Consulta `skills/strategic-mapping-folder-structure/` (heuristica densidade).
   - Le briefing do projeto (contexto inspirador — NAO contrato).
   - Propoe estrutura: README.md + N subpastas tematicas + `_definitions/` (vazia, criada para reservar nome).
   - Human-gate: apresenta proposta, aguarda confirmacao.
   - Apos confirmacao, cria arquivos via `Write` em `_strategic/{slug}/...` com header canonico simplificado (`canonical_topic: strategic_mapping`, `pointed_from_briefing: false`).

**Importante:** apos criacao, **nenhuma acao no projeto e disparada**. Nao roda `/brain-map rebuild`. Nao atualiza briefing. Nao notifica modelagem. SM nasce isolado.

### 6.2 Definicoes via `/strategic-def`

```bash
/strategic-def <slug-mapping> <termo>
/strategic-def <slug-mapping> <termo> --source "<referencia>"
/strategic-def <slug-mapping> <termo> --aliases "<alias1>,<alias2>"
```

**Comportamento:**

1. Validar que `_strategic/<slug-mapping>/` existe.
2. Verificar se `_strategic/<slug-mapping>/_definitions/<termo-slug>.md` ja existe (idempotencia).
3. Invocar agente `strategic-definer` que:
   - Consulta `_core/PRODUCT_TAXONOMY_GLOSSARY.md` se termo for canonico do plugin.
   - Consulta briefing + outras definicoes ja capturadas no mapping (contexto inspirador).
   - Propoe definicao densa (1-3 paragrafos) com referencia bibliografica quando aplicavel.
   - Human-gate: apresenta proposta, aguarda confirmacao.
   - Apos confirmacao, cria/edita arquivo via `Write` em `_strategic/<slug-mapping>/_definitions/<termo-slug>.md`.

### 6.3 Auditoria via `strategic-abstraction-audit`

Skill doutrinaria interna — **nao invocavel diretamente pelo operador**. Consumida internamente por `strategic-mapper` antes de finalizar criacao de mapping.

**Importante:** o auditor **nao audita relacao com o projeto** (drift, divergencia, cobertura). Audita **apenas** SM contra os 4 invariantes da abstracao estrategica:

1. **Vocabulario nao-canonico:** termos cunhados ad-hoc quando mercado tem nome consolidado.
2. **Bullets como espinha:** seccao com mais de 50% do conteudo em bullets soltos.
3. **Vantagens sem desvantagens:** opcoes analisadas com lista enviesada.
4. **Termos sem definicao:** termos nao-triviais usados sem ancoragem em `_definitions/`.

Output: findings com severidade (high / medium / low) + sugestoes acionaveis para qualidade do SM em si.

---

## 7. Schemas associados

| Schema | Proposito |
|---|---|
| `schemas/strategic-mapping/strategic-mapping-schema.md` | Schema estrutural do mapping (README + subpastas + `_definitions/`) |
| `schemas/strategic-mapping/strategic-definition-schema.md` | Schema do arquivo de definicao em `_definitions/{termo}.md` |
| `schemas/strategic-mapping/strategic-abstraction-audit-schema.md` | Schema de saida da skill auditoria |

---

## 8. Templates associados

| Template | Proposito |
|---|---|
| `templates/strategic-mapping-readme.md` | Molde do README.md raiz do mapping |
| `templates/strategic-definition.md` | Molde de arquivo de definicao |

---

## 9. Mecanismos do plugin que EXCLUEM `_strategic/` (canonico v1.24.0+)

A exclusao do escopo de `_strategic/` em mecanismos do plugin e **invariante canonica** — qualquer agente, skill, hook ou auditor que opere sobre o substrato do projeto **DEVE explicitamente excluir** `_strategic/` do seu escopo de varredura.

| Mecanismo | Excluir `_strategic/`? | Como aplica |
|---|---|---|
| `brain-map` (rebuild/check/auto-fix) | **SIM** | Glob exclude `_strategic/**` em todos os passos de descoberta |
| `_graph/edges.yaml` + `_graph/index.yaml` | **SIM** | Nenhum node nem edge faz referencia a `_strategic/` |
| `/canonize` | **SIM** | Bloqueio canonico — argumento `_strategic/...` rejeitado com mensagem |
| `/ingest --from-core` | **SIM** | Idem `/canonize` |
| `/radar` (cobertura briefing vs ondas + drift core) | **SIM** | Glob exclude `_strategic/**`; `_strategic/` nao gera lacuna |
| `/readiness` (prontidao para transicao) | **SIM** | `_strategic/` nao avaliado em dimensoes criticas |
| `/sync` (Brain ↔ App + gap-radar) | **SIM** | `_strategic/` nao avaliado em sync Brain/Code |
| `/status` (status do projeto) | **SIM** | `_strategic/` nao reportado como pendencia |
| `/plugin-coherence-check` (diff `_core/` vs PLUGIN_BRIEFING + auditoria estrutural) | **SIM** | Nao trata SMs como agentes/skills/schemas/templates de projeto |
| `gap-radar` | **SIM** | `_strategic/` nao gera gap |
| `wave-reviewer` / `spec-reviewer` / `portal-reviewer` | **SIM** | Revisao de modelagem nao consulta `_strategic/` |
| `/quality` (Lente 32 — static code quality) | **SIM** | `_strategic/` nao avaliado |
| `/qa` (planos de teste) | **SIM** | `_strategic/` nao avaliado |
| Hook PostToolUse `brain_reverse_link_hook.py` | **NAO (excecao operacional)** | Apenas injeta header canonico simplificado quando arquivo e criado em `_strategic/` — **sem efeitos colaterais no projeto, sem rebuild de grafo, sem atualizacao de briefing** |

**Razao da excecao operacional do hook:** o hook injeta `canonical_topic: strategic_mapping` e `pointed_from_briefing: false` no header — sao apenas marcadores **passivos** para distincao visual quando o operador navega `_strategic/`. Hook nao cria edges, nao varre Brain, nao bumpa nada. E ergonomia, nao integracao canonica.

---

## 10. Os 5 invariantes da agnose ao projeto — restatement canonico

Estes 5 invariantes sao **inviolaveis** e devem ser aplicados por qualquer agente/skill/hook do plugin que opere sobre projeto:

1. **NAO canonizavel** — sem transicao para briefing.
2. **NAO mapeado** — sem nodes/edges no grafo.
3. **NAO em pipeline** — sem consulta de modelagem/SDD/impl.
4. **NAO em radar** — sem geracao de gap/drift/divergencia.
5. **NAO afeta versionamento** — sem bump de briefing/projeto.

**Implicacao operacional:** o operador pode usar SM intensamente em um projeto, gerar 20 mappings com 200 arquivos, e isso **nao altera em nada** o estado canonico do projeto. SM e literalmente camada **separada** que ocupa apenas geografia no repo, nao funcionalidade no pipeline.

---

## 11. Princípios operacionais

1. **Opt-in puro agnostico.** SM nao e obrigatorio. Plugin funciona identicamente sem nunca chamar `/strategic-map`. Capacidade ativa apenas quando operador invoca.
2. **Camada paralela permanente.** SM nasce paralelo e morre paralelo. Nao existe trajetoria `paralelo -> canonical`.
3. **Subdivisao reflete estrategia, nao formato.** Subpastas tematicas emergem da decomposicao natural do dominio mapeado.
4. **`_definitions/` cresce sob demanda.** Operador nunca pre-declara dicionario completo.
5. **Vocabulario canonico de mercado prevalece.** Quando mercado ja nomeou, SM usa.
6. **Auditoria interna agnostica.** `strategic-abstraction-audit` audita SM contra 4 invariantes sem prescrever conteudo — aponta gaps de qualidade do mapping em si, nunca gaps de relacao com o projeto.

---

## 12. Quando NAO usar Strategic Mapping

- Para capturar prova de execucao validada → usar `/empirical` (vai para `core/`, candidato a canonizacao).
- Para descrever produto narrativamente → usar `/ingest` (vai para briefing).
- Para tomar decisao arquitetural do projeto → modelagem + gates (ADRs).
- Para spec executavel de fatia → SDD (`/spec`).
- Para dicionario global de termos do projeto → glossario emergente do briefing.

Se nenhum dos acima cobre o caso de uso e operador precisa **destilar conhecimento que nasceu no projeto para uso externo agnostico** — entao SM e a capacidade canonica.

---

## 13. Versionamento

| Versao | Data | Mudancas |
|---|---|---|
| 1.0.0 | 2026-05-29 | Protocolo introduzido em v1.17.0 do plugin. Strategic Mapping como capacidade canonica opt-in em `core/{tema}/`. Anatomia tripartite (README + subpastas + `_definitions/`). 4 invariantes da abstracao. Heuristica de densidade <8/8-20/>20kB. Coexistencia com Empirical Canonical via `canonical_topic`. |
| 1.1.0 | 2026-05-31 | Pasta agregadora canonica `core/_strategic/` introduzida em v1.19.0. Slug `_strategic` reservado. Lazy materialization. |
| 1.2.0 | 2026-06-02 | Pasta agregadora realocada em v1.20.0 de `core/_strategic/` para `_strategic/` sibling de `core/` no repo root. Separacao semantica em sibling, mas SM ainda declarado como canonizavel via `/canonize` (esquema retificado em 2.0.0). |
| **2.0.0** | **2026-06-02** | **DOUTRINA RETIFICADA (v1.24.0)** — SM e camada paralela transversal **agnostica ao projeto**. NAO canonizavel, NAO mapeada no Brain, NAO entra em pipeline, NAO em radar, NAO afeta versionamento. **5 invariantes da agnose ao projeto** declarados canonicos. Secao 1 reescrita declarando proposito agnostico (extracao do projeto para uso externo). Secao 2 reescrita comparando 3 camadas (`{slug}-brain/`, `core/`, `_strategic/`). Secao 9 NOVA — tabela canonica de mecanismos do plugin que excluem `_strategic/`. Secao 10 NOVA — restatement dos 5 invariantes. Hook PostToolUse mantido como excecao operacional puramente ergonomica (injeta header marcador, sem efeitos colaterais). Schemas, templates, agentes (`strategic-mapper`, `strategic-definer`) atualizados para refletir agnose. Versoes 1.0.0-1.2.0 declaravam SM como canonizavel via `/canonize` — esquema **descontinuado**, doutrina retificada para refletir intencao original do operador. |

---

## 14. Referencias

- `_core/CORE_FOLDER_PROTOCOL.md` — protocolo de `core/` (camada canonizavel — distinta de SM).
- `_core/EMPIRICAL_PROTOCOL.md` — protocolo de prova empirica (vai para `core/`, candidato a canonizacao).
- `_core/PRODUCT_TAXONOMY_GLOSSARY.md` — vocabulario canonico do plugin (consultado por `strategic-definer`).
- `schemas/strategic-mapping/strategic-mapping-schema.md` — schema estrutural do mapping.
- `agents/transversal/strategic-mapper.md` — agente que materializa criacao.
- `agents/transversal/strategic-definer.md` — agente que materializa definicoes.
- `skills/strategic-map/SKILL.md` — skill invocavel `/strategic-map`.
- `skills/strategic-def/SKILL.md` — skill invocavel `/strategic-def`.
- `skills/strategic-abstraction/SKILL.md` — doutrina dos 4 invariantes.
- `skills/strategic-mapping-folder-structure/SKILL.md` — heuristica de densidade.
- `skills/strategic-abstraction-audit/SKILL.md` — auditor agnostico interno.

---

## 15. Lazy Materialization da Pasta Agregadora `_strategic/`

A pasta agregadora **`_strategic/` sibling de `core/` no repo root** e materializada lazy — so existe apos primeiro `/strategic-map`. Projeto que nunca invoca o comando nunca tem a pasta materializada.

### 15.1 Contrato de materializacao

Antes de criar qualquer mapping em `_strategic/{slug-mapping}/`, o agente `strategic-mapper` (Passo 4.5 do seu fluxo) executa:

```yaml
lazy_materialization_check:
  step: 4.5
  trigger: antes da apresentacao da proposta tripartite (Passo 7)
  actions:
    1. Verificar existencia de `{repo-root}/_strategic/` via Glob ou Bash:
       - Existe? Prosseguir para Passo 5 (leitura do briefing).
       - Nao existe? Criar via `Write` em `{repo-root}/_strategic/.gitkeep` (arquivo vazio).
    2. Registrar telemetria `_strategic_folder_created: true | false`.
```

O agente `strategic-definer` aplica a mesma salvaguarda — defense-in-depth.

### 15.2 Idempotencia

Materializacao e idempotente — invocar `/strategic-map` multiplas vezes nao recria `.gitkeep`.

### 15.3 Razao do `.gitkeep`

`.gitkeep` garante que git versiona a pasta vazia. Mantendo `.gitkeep`, o agregador aparece materializado mesmo quando esta vazio.

### 15.4 Slug `_strategic` reservado

Operador nao pode invocar `/strategic-map _strategic` — bloqueio canonico com mensagem:

> "Slug `_strategic` e reservado para a pasta agregadora canonica de Strategic Mappings em `_strategic/` (sibling de `core/` no repo root). Escolha outro slug (ex.: `competitive-landscape`, `segmentation-matrix`, `stack-options`)."

### 15.5 Migracao de projetos materializados em versoes anteriores

Projetos que ja possuem SMs em path legado migram via `/migrate-project`:

**Esquema pre-v1.19.0 — SMs em `core/{tema}/` direto:**
1. Aplicar `migrations/v1.18.0-to-v1.19.0.md` (move para `core/_strategic/{tema}/`).
2. Aplicar `migrations/v1.19.0-to-v1.20.0.md` (move para `_strategic/{tema}/`).
3. Aplicar `migrations/v1.23.1-to-v1.24.0.md` (limpa referencias canonicas residuais — agora SM e agnostico).

**Esquema v1.19.0 — SMs em `core/_strategic/{tema}/`:**
1. Aplicar `migrations/v1.19.0-to-v1.20.0.md` + `v1.23.1-to-v1.24.0.md`.

**Esquema v1.20.0-v1.23.1 — SMs em `_strategic/{tema}/` mas com edges residuais:**
1. Aplicar `migrations/v1.23.1-to-v1.24.0.md` (remove edges `empirical_anchor` apontando para `_strategic/` caso existam).

Detalhes em `migrations/v1.23.1-to-v1.24.0.md`.

---

## 16. Header canonico simplificado para `_strategic/` (v2.0.0+)

Diferentemente de `core/{tema}/` (header canonico com 9 campos incluindo `pointed_from_briefing`, `briefing_version_at_last_update`, `consumers[]`), o header de `_strategic/{slug-mapping}/**/*.md` e **simplificado e nao-mutavel** porque SM nao participa de coordenacao com briefing.

**Header canonico de SM:**

```yaml
---
name: <slug-do-arquivo>
description: <descricao curta do conteudo>
canonical_topic: strategic_mapping
created_at: <data-iso>
mapping_slug: <slug-do-mapping-pai>
---
```

Campos que **NAO existem** em header SM (vs Empirical Canonical):
- `pointed_from_briefing` — ausente (SM nunca e apontado).
- `briefing_version_at_last_update` — ausente (sem coordenacao com briefing).
- `consumers[]` — ausente (sem cadeia de consumo no grafo).
- `core_artifact_id` — ausente (sem identidade canonica no grafo).

Hook PostToolUse v1.24.0+ detecta path sob `_strategic/` e injeta automaticamente esses 5 campos minimos quando o arquivo e criado/editado.

---

## 17. Como saber se `_strategic/` esta sendo respeitado corretamente

Auditoria simples (executavel a qualquer momento):

```bash
# 1. Nenhuma edge no grafo deve apontar para _strategic/
grep -r "_strategic/" {slug}-brain/_graph/  # esperado: zero matches

# 2. Nenhum apontamento de briefing deve referenciar _strategic/
grep -r "_strategic/" {slug}-brain/briefing/  # esperado: zero matches (a menos que seja narrativa explicativa do operador)

# 3. Nenhum agente de modelagem deve consultar _strategic/ como fonte
grep -rn "_strategic" {slug}-brain/modeling/  # esperado: zero matches

# 4. /radar nao deve listar pastas _strategic/ como pendencia
/radar  # output nao menciona _strategic/
```

Se qualquer um destes checks gerar match nao-trivial, ha violacao dos 5 invariantes da agnose — corrigir antes de seguir.
