# MODELING_PORTAL — Protocolo dos Portais por Lente (v1.11.0+, reposicionado em v1.13.0+)

**Tipo:** Protocolo canonico + indice dos portais de lente.
**Consumidores primarios:** 32 agentes de lente (passo 4.6 do fluxo de operacao).
**Consumidores secundarios:** `phase-2-orchestrator`, `evolving-feature`, `evolving-bugfix`, `decision-axes-gate` (pre-validacao axis-cross), `wave-reviewer` (categoria `lens_portal_compliance`), `spec-reviewer` (drift de praticas opcional), `portal-reviewer` (auditoria de portais).

---

## Filosofia

Antes de v1.11.0, cada agente de lente carregava **doutrina hardcoded** no proprio arquivo do agente — texto longo descrevendo metodos canonicos, vocabulario, praticas, anti-padroes. Isso tinha tres problemas:

1. **Doutrina misturada com codigo de agente.** Atualizar pratica exigia mexer no agente.
2. **Doutrina aplicada arbitrariamente.** Cada projeto recebia toda a doutrina, mesmo quando irrelevante.
3. **Sem rastreabilidade de quais praticas foram aplicadas.** Grafo nao tinha como auditar.

O **Portal por Lente** resolve os tres: doutrina vira **dado canonico vivo** em `_core/MODELING_PORTAL/core/lens-{NN}-{slug}/`, lentes consultam o portal em runtime e **declaram** quais praticas foram aplicadas, e o grafo registra `consults_canonical` por consulta.

A partir de **v1.13.0**, a estrutura ganha simetria com `_core/ABSTRACTION/`:
- **`core/`** — doutrina agnostica de plataforma por lente (32 lentes desde v1.23.0, riqueza canonica determinista).
- **`platforms/`** — refinamentos especificos por **superficie** (`client_surfaces`) + lente, roteados no Architecture Gate, materializados incrementalmente conforme necessidade real.
- **`stack-refinements/`** (NOVO em **v1.33.0**) — refinamentos especificos por **STACK decidida no Stack Gate** + lente, roteados por **ADR de Stack Gate** (`stack_adr.category` + `stack_adr.decision`), tipicamente ativados em **Fase 2** pos-Stack-Gate. Distinto de `platforms/`: aquele roteia por superficie no Architecture Gate; este roteia por stack no Stack Gate. Tree generico reutilizavel (`_templates/` + `{stack-slug}/lens-{NN}-{slug}/{taxonomy,axis-cross}.md`); nenhum refinamento de stack materializado atualmente. Refina, nao substitui; recomendacoes, nunca hardcoded. Os termos concretos de API sao resolvidos em runtime via Context7 (a doutrina fica agnostica de API-literal).

A doutrina do `_core/MODELING_FRAMEWORK/` foi **migrada para `core/`** em v1.13.0 (paragrafo doutrinario + bloco "Eixos de Decisao" + enriquecimento canonico). O framework permanece como **redirect historico** ate v2.0.0.

---

## Estrutura canonica (v1.13.0+)

```
_core/MODELING_PORTAL/
├── README.md                          # este arquivo — protocolo + indice + matriz
├── core/                              # NOVO em v1.13.0 — doutrina agnostica de plataforma
│   ├── lens-01-domain/
│   │   ├── taxonomy.md                # vocabulario, praticas, anti-padroes, heuristicas, gatilhos, conexao com irmas
│   │   └── axis-cross.md              # eixos consumidos, arquetipos canonicos, combinacoes de risco, premature detection
│   ├── lens-02-requirements/
│   │   ├── taxonomy.md
│   │   └── axis-cross.md
│   └── ... (32 lentes)
├── platforms/                         # NOVO em v1.13.0 — refinamentos per-plataforma per-lente (incremental)
│   ├── _templates/
│   │   ├── platform-lens-taxonomy.template.md
│   │   └── platform-lens-axis-cross.template.md
│   ├── backend-saas/                  # (vazio em v1.13.0; materializa em v1.13.x quando necessario)
│   │   └── lens-NN/                   # estrutura: lens-NN/{taxonomy.md, axis-cross.md}
│   ├── mobile/
│   ├── browser-extension/
│   ├── desktop-native/
│   ├── cli-tool/
│   └── embedded-iot/
├── stack-refinements/                 # NOVO em v1.33.0 — refinamentos per-STACK per-lente (roteado por ADR de Stack Gate)
│   └── _templates/                    # infra reutilizavel; nenhum refinamento de stack materializado atualmente
│       ├── stack-refinement-lens-taxonomy.template.md
│       └── stack-refinement-lens-axis-cross.template.md
│   # estrutura de um refinamento: {stack-slug}/lens-{NN}-{slug}/{taxonomy.md, axis-cross.md}
└── _templates/                        # Templates do core (usados em v1.11.0; mantidos)
    ├── taxonomy.template.md
    └── axis-cross.template.md
```

**Total v1.13.0:** 62 documentos canonicos ricos em `core/` (31 lentes × 2 documentos) + 2 templates de platforms. **Atual (v1.23.0+):** 64 documentos (32 lentes × 2 documentos) — Lente 32 Static Code Quality adicionada.

**Total projetado v1.14+:** ate 384 documentos em `platforms/` se materializadas 6 plataformas × 32 lentes × 2 docs. Materializacao incremental conforme demanda — nunca todas de uma vez.

---

## Como cada lente consulta o portal (passo 4.6 canonico)

Adicionado ao fluxo de operacao de cada uma das 32 lentes:

```markdown
### 4.6. Consulta ao portal canonico da lente (obrigatorio, v1.11.0+)

- **Ler `{plugin_root}/_core/MODELING_PORTAL/core/lens-{NN}-{slug}/taxonomy.md` integralmente.**
- **Ler `{plugin_root}/_core/MODELING_PORTAL/core/lens-{NN}-{slug}/axis-cross.md` integralmente.**

> **RESOLUCAO DE PATH (v1.73.0+, inviolavel).** O portal vive no **plugin-root**; o `cwd` do
> agente de lente e o **Brain do projeto**. Um `Glob`/`Read` relativo ao `cwd` **nao alcanca o
> plugin** e volta vazio — e **vazio e indistinguivel de inexistente**. Toda leitura de portal
> resolve por **path ABSOLUTO** a partir do plugin-root; artefatos do projeto resolvem por path
> absoluto a partir do repo-root. **A resolucao dos dois roots e canonica em
> `_core/BRAIN_ROOT_RESOLUTION.md` §6.5** (`CLAUDE_PLUGIN_ROOT`, com fallback por ancestor
> walk ate o diretorio que contem `.claude-plugin/plugin.json`).
>
> **Nao encontrado no path absoluto** ⇒ registrar `outcome: deferred` **com
> `failed_absolute_path` preenchido** e prosseguir. A lente **NUNCA conclui que o portal nao
> existe**: existencia e veredito do revisor, que a testa com um `Glob` no
> `failed_absolute_path` e emite `deferred_with_extant_portal` (`critical`) se o arquivo
> estiver la. Uma afirmacao de inexistencia sem o path que falhou nao e falseavel — e uma
> afirmacao nao-falseavel sobre o estado do plugin atravessa o pipeline inteiro como se fosse
> fato verificado.
- **Detectar superficies do projeto** via `metadata.yaml#client_surfaces[]` + `applications`. Para cada superficie tocada por esta lente:
  - **Se existe `_core/MODELING_PORTAL/platforms/{platform}/lens-{NN}/taxonomy.md`**, ler integralmente.
  - **Se existe `_core/MODELING_PORTAL/platforms/{platform}/lens-{NN}/axis-cross.md`**, ler integralmente.
  - Aplicar **em adicao** ao core (nao substituir — refina).
- **Detectar refinamentos por STACK (v1.33.0+, condicional)** lendo os ADRs do Stack Gate em `{slug}-brain/gates/stack/`. Para cada stack decidida (`stack_adr.category` + `stack_adr.decision`) que tenha refinamento materializado:
  - **Se existe `_core/MODELING_PORTAL/stack-refinements/{stack-slug}/lens-{NN}-{slug}/taxonomy.md`**, ler integralmente + ler a skill protocolar referenciada integralmente.
  - **Se existe `_core/MODELING_PORTAL/stack-refinements/{stack-slug}/lens-{NN}-{slug}/axis-cross.md`**, ler integralmente.
  - **Consultar Context7** (fallback `web_fetch`+`web_search`, conforme §9 do Playbook) para os termos concretos e atuais da API do ecossistema — e conferir se surgiu termo/capacidade novo. Os refinamentos sao agnosticos de API-literal por design; os nomes concretos entram aqui, em runtime.
  - Aplicar **em adicao** ao core (nao substituir — refina). Recomendacoes, nunca hardcoded. Tipicamente em Fase 2 (em Fase 1 nao ha ADR de stack ainda).
- **Aplicar gatilhos de deteccao** do taxonomy.md sobre briefing + DAG + modelagens anteriores.
- **Cruzar escolhas do DAG com axis-cross:**
  - Identificar arquetipo canonico que melhor descreve o projeto (operador confirma via human-gate se ambiguo).
  - Validar coerencia da combinacao: `recomendada | aceitavel | anti-padrao | invalida`.
  - Identificar praticas recomendadas para a combinacao.
  - Identificar trade-offs declarados.
- **Premature detection:**
  - Se axis-cross.md tem sinais de "lente prematura" detectaveis no briefing + ondas anteriores: PAUSAR e apresentar ao operador via human-gate.
- **Combinacao anti-padrao ou invalida:** PAUSAR e apresentar ao operador via human-gate bloqueante.
- **Registrar em `decisions[]` da lente como `portal_consultation`:**
  - `taxonomy_practices_applied: [lista de praticas aplicadas]`
  - `axis_combination_coherence: coherent | acceptable | antipattern | invalid_override | not_evaluated`
    - **`not_evaluated` e obrigatorio** quando qualquer das duas consultas de portal ficou
      `deferred` (v1.73.0+). Sem o `axis-cross.md` em maos nao ha com o que cruzar os eixos;
      emitir veredito ali produz um verde **indistinguivel** de um verde legitimo em todo
      rollup a jusante. Regra 14 do `schemas/modeling/lens-output-schema.md`.
  - `archetype_identified: {nome do arquetipo}`
  - `platforms_consulted: [core, ou core + lista de platforms]`
  - `stack_refinements_consulted: [lista de stacks refinadas, ou []]` (v1.33.0+)
- **Declarar edges `consults_canonical`** no output (`provenance.consults_canonical[]`):
  - Edges para core (taxonomy + axis-cross) com `consultation_kind: lens_portal_taxonomy / lens_portal_axis_cross`.
  - Edges adicionais para platforms consultados, com `platform: {nome}` no metadata.
  - Edges adicionais para stack-refinements consultados (v1.33.0+), com `consultation_kind: lens_stack_refinement_taxonomy / lens_stack_refinement_axis_cross` e `stack: {stack-slug}` no metadata; + edge `protocol_skill` para a skill protocolar da stack (ex.: `skills/{stack-slug}-practices/SKILL.md`, quando existir).
```

---

## Edges no grafo

Edges `consults_canonical` apontando para portais usam:

```yaml
- from: modeling/wave-N/lens-NN-{slug}.md
  to: _core/MODELING_PORTAL/core/lens-NN-{slug}/taxonomy.md
  to_node_id: plugin_core:modeling-portal-core-lens-NN-{slug}-taxonomy
  type: consults_canonical
  metadata:
    consultation_kind: lens_portal_taxonomy
    platform: core
    portal_version_at_consultation: "1.0.0"

- from: modeling/wave-N/lens-NN-{slug}.md
  to: _core/MODELING_PORTAL/platforms/{plat}/lens-NN/taxonomy.md   # quando aplicavel
  to_node_id: plugin_core:modeling-portal-platforms-{plat}-lens-NN-taxonomy
  type: consults_canonical
  metadata:
    consultation_kind: lens_portal_taxonomy
    platform: {plat}
    portal_version_at_consultation: "1.0.0"
```

Brain-map (passo 3.6) materializa via convencao de naming — sem mudanca de schema.

---

## Indice das 32 lentes (Onda x Lente — paths v1.13.0+; Lente 32 v1.23.0+)

| Onda | Lente | Path do portal core |
|------|-------|----------------|
| 0 | 2 — Requirements | `_core/MODELING_PORTAL/core/lens-02-requirements/` |
| 0 | 15 — Opportunities | `_core/MODELING_PORTAL/core/lens-15-opportunities/` |
| 0 | 24 — Positioning | `_core/MODELING_PORTAL/core/lens-24-positioning/` |
| 1 | 16 — Risks | `_core/MODELING_PORTAL/core/lens-16-risks/` |
| 1 | 20 — Governance | `_core/MODELING_PORTAL/core/lens-20-governance/` |
| 1 | 28 — Privacy | `_core/MODELING_PORTAL/core/lens-28-privacy/` |
| 2 | 1 — Domain | `_core/MODELING_PORTAL/core/lens-01-domain/` |
| 2 | 4 — Behavior | `_core/MODELING_PORTAL/core/lens-04-behavior/` |
| 2 | 11 — Events | `_core/MODELING_PORTAL/core/lens-11-events/` |
| 3 | 3 — Data | `_core/MODELING_PORTAL/core/lens-03-data/` |
| 3 | 14 — Coupling | `_core/MODELING_PORTAL/core/lens-14-coupling/` |
| 3 | 22 — Systems | `_core/MODELING_PORTAL/core/lens-22-systems/` |
| 3 | 27 — Teams | `_core/MODELING_PORTAL/core/lens-27-teams/` |
| 4 | 9 — Variability | `_core/MODELING_PORTAL/core/lens-09-variability/` |
| 4 | 10 — Structural | `_core/MODELING_PORTAL/core/lens-10-structural/` |
| 4 | 12 — Integrations | `_core/MODELING_PORTAL/core/lens-12-integrations/` |
| 5 | 5 — Experience | `_core/MODELING_PORTAL/core/lens-05-experience/` |
| 5 | 6 — UI Macro | `_core/MODELING_PORTAL/core/lens-06-ui-macro/` |
| 5 | 7 — Components | `_core/MODELING_PORTAL/core/lens-07-components/` |
| 5 | 29 — Content | `_core/MODELING_PORTAL/core/lens-29-content/` |
| 5 | 31 — Surfaces | `_core/MODELING_PORTAL/core/lens-31-surfaces/` |
| 6 | 13 — Orchestration | `_core/MODELING_PORTAL/core/lens-13-orchestration/` |
| 6 | 17 — Observability | `_core/MODELING_PORTAL/core/lens-17-observability/` |
| 6 | 21 — Harness | `_core/MODELING_PORTAL/core/lens-21-harness/` |
| 7 | 19 — Cost | `_core/MODELING_PORTAL/core/lens-19-cost/` |
| 7 | 23 — Platform | `_core/MODELING_PORTAL/core/lens-23-platform/` |
| 7 | 25 — Release | `_core/MODELING_PORTAL/core/lens-25-release/` |
| 8 | 8 — Tests | `_core/MODELING_PORTAL/core/lens-08-tests/` |
| 8 | 18 — Evolution | `_core/MODELING_PORTAL/core/lens-18-evolution/` |
| 8 | 26 — Analytics | `_core/MODELING_PORTAL/core/lens-26-analytics/` |
| 8 | 30 — Support | `_core/MODELING_PORTAL/core/lens-30-support/` |
| 8 | 32 — Static Code Quality | `_core/MODELING_PORTAL/core/lens-32-static-code-quality/` |

---

## Migracao da v1.12.0 -> v1.13.0

- **62 documentos atuais** em `_core/MODELING_PORTAL/lens-{NN}-{slug}/` (templates vazios) **substituidos** por 62 documentos ricos em `_core/MODELING_PORTAL/core/lens-{NN}-{slug}/`.
- **Doutrina migrada** de `_core/MODELING_FRAMEWORK/lentes/lens-{NN}.md` para os respectivos `core/lens-{NN}-{slug}/taxonomy.md`, enriquecida com vocabulario canonico, praticas, anti-padroes, gatilhos, heuristicas, arquetipos, conexao com lentes irmas.
- **`_core/MODELING_FRAMEWORK/`** mantido como **redirect historico** ate v2.0.0 (aviso no topo de cada arquivo).
- **Referencias em 31 agentes de lente + 4 transversais** atualizadas para apontar `MODELING_PORTAL/core/`.

Detalhes em `migrations/v1.12.0-to-v1.13.0.md`.

---

## Compatibilidade com fragmentacao P19 (Cohesive Fragmentation Protocol)

Portais podem crescer com expansoes canonicas (mais metodos, mais vocabulario, mais arquetipos). O **Princípio Inviolavel 19** do plugin (`_core/COHESIVE_FRAGMENTATION_PROTOCOL.md`) estabelece o **gatilho operacional de 50kB de bytes brutos** (margem para o limite duro de 25k tokens do `Read` tool). Quando um portal atinge ou ultrapassa esse limite, deve ser **fragmentado em conjunto coeso** seguindo gramatica canonica.

### Quando fragmentar

- **Manter monolito** se `taxonomy.md` OR `axis-cross.md` estao abaixo de **40kB** (margem segura de 10kB).
- **Fragmentar preventivamente** quando estimativa de novo conteudo passa **40kB** OR quando lente e notoriamente complexa (DDD pleno em lens-01-domain, MDA em lens-10-structural, Systems Thinking em lens-22-systems, multi-superficie em lens-31-surfaces, etc.).
- **Fragmentar obrigatoriamente** quando arquivo atinge ou passa **50kB** — caso contrario, `Read` pode truncar.

### Gramatica canonica de fragmentacao

Quando fragmentar `taxonomy.md` (mesmo padrao para `axis-cross.md`):

```
_core/MODELING_PORTAL/core/lens-NN-{slug}/
├── taxonomy.md                          # arquivo-indice (cohesive_index)
└── taxonomy/
    └── parts/
        ├── 01-metodos-e-frameworks.md
        ├── 02-vocabulario-canonico.md
        ├── 03-praticas-e-anti-padroes.md
        ├── 04-heuristicas-e-gatilhos.md
        └── 05-conexao-inter-lente-e-limites.md
```

**Eixo canonico:** `parts` (eixo livre — taxonomy/axis-cross nao se encaixa em `clients`/`applications`/`phases`).

**Frontmatter contratual** em cada parte (conforme `_core/COHESIVE_FRAGMENTATION_PROTOCOL.md`):

```yaml
---
parent: _core/MODELING_PORTAL/core/lens-NN-{slug}/taxonomy.md
split_axis: parts
discriminator: 01-metodos-e-frameworks
reading_contract: fragment_of_cohesive_set
cohesive_set_id: cs-modeling-portal-lens-NN-{slug}-taxonomy
must_read_together_with:
  - _core/MODELING_PORTAL/core/lens-NN-{slug}/taxonomy/parts/02-vocabulario-canonico.md
  - _core/MODELING_PORTAL/core/lens-NN-{slug}/taxonomy/parts/03-praticas-e-anti-padroes.md
  - _core/MODELING_PORTAL/core/lens-NN-{slug}/taxonomy/parts/04-heuristicas-e-gatilhos.md
  - _core/MODELING_PORTAL/core/lens-NN-{slug}/taxonomy/parts/05-conexao-inter-lente-e-limites.md
---

> ⚠️ **FRAGMENTO DE CONJUNTO COESO (P19)** — Este arquivo e parte do substrato fragmentado
> `_core/MODELING_PORTAL/core/lens-NN-{slug}/taxonomy.md` (eixo `parts`, discriminador
> `01-metodos-e-frameworks`). Ele NAO e autossuficiente. Para entender o substrato
> corretamente, leia o conjunto coeso completo seguindo o frontmatter do indice
> + `must_read_together_with[]` listados acima.
```

**Frontmatter do indice** (`taxonomy.md` apos fragmentacao):

```yaml
---
type: lens_portal_taxonomy
lens_number: NN
lens_slug: "{slug}"
substrate_status: cohesive_index               # CHAVE: agente da lente detecta este campo
split_axis: parts
cohesive_set_id: cs-modeling-portal-lens-NN-{slug}-taxonomy
parts:
  - _core/MODELING_PORTAL/core/lens-NN-{slug}/taxonomy/parts/01-metodos-e-frameworks.md
  - _core/MODELING_PORTAL/core/lens-NN-{slug}/taxonomy/parts/02-vocabulario-canonico.md
  - _core/MODELING_PORTAL/core/lens-NN-{slug}/taxonomy/parts/03-praticas-e-anti-padroes.md
  - _core/MODELING_PORTAL/core/lens-NN-{slug}/taxonomy/parts/04-heuristicas-e-gatilhos.md
  - _core/MODELING_PORTAL/core/lens-NN-{slug}/taxonomy/parts/05-conexao-inter-lente-e-limites.md
total_parts: 5
reading_contract: cohesive_index_of_set
portal_version: "X.Y.Z"
last_updated_at: "{ISO-8601}"
---

# Portal Taxonomico — Lente NN: {Nome}

> ⚠️ **CONJUNTO COESO FRAGMENTADO (P19)** — Este e o indice. Conteudo doutrinario
> vive em `taxonomy/parts/*`. Para uso correto, ler todas as partes via
> `parts[]` declarado no frontmatter acima.

[mapa breve do conjunto + cross-references gerais]
```

### Como o agente da lente deve ler portal fragmentado

Passo 4.6 (consulta ao portal) declara comportamento canonico bidirecional:

```markdown
1. Ler `_core/MODELING_PORTAL/core/lens-NN-{slug}/taxonomy.md`.
2. Verificar frontmatter:
   - Se `substrate_status: monolith` (OR campo ausente, default): ler o
     arquivo inteiro. Processar.
   - Se `substrate_status: cohesive_index`:
     a. Ler o indice (mapa breve + cross-references).
     b. Para cada path em `parts[]` declarado no frontmatter, ler integralmente.
     c. Tratar conjunto coeso (indice + todas as partes) como UM substrato
        atomico. Ler so o indice ou subset de partes e leitura parcial
        bloqueante (`partial_substrate_read` no wave-reviewer).
3. Repetir logica para `axis-cross.md`.
4. Edges `consults_canonical` no grafo apontam SEMPRE para o INDICE
   (`taxonomy.md` / `axis-cross.md`), nunca para parts especificas.
   Conjunto coeso e atomico no grafo materializado.
```

### Brain-map ja entende cohesive_set

`brain-map` no passo 4.5 do seu fluxo de operacao **automaticamente**:
- Materializa edges `derived_from` (cada parte → indice).
- Materializa edges `sibling_of` (simetricos entre partes do mesmo conjunto).
- Registra o conjunto em `_graph/index.yaml#cohesive_sets`.
- Detecta divergencias em `must_read_together_with[]` e aplica autofix em modo `rebuild`.

Nada precisa ser implementado no brain-map para suportar fragmentacao de portais — capacidade ja existe v1.2.0+.

### Versionamento

Quando portal e fragmentado:
- `portal_version` bumpa MINOR (ex.: 1.0.0 → 1.1.0). Fragmentacao e operacao additive — conteudo doutrinario preservado integralmente.
- `cohesive_set_id` e determinista (sha-based em `_core/COHESIVE_FRAGMENTATION_PROTOCOL.md`) — mesmo conjunto produz mesmo id em rebuilds.
- Histórico de versoes do portal (rodape) registra "fragmentado em N partes por P19".

---

## Versionamento dos portais (F5)

Cada portal carrega `portal_version` proprio (semver), independente do `plugin_version`. Bumps de portal **nao exigem bump de plugin** (doutrina e dado vivo).

### A escada semantica de `portal_version` (v1.82.0+)

Duas linhas nao bastavam: "semver proprio" nao diz **o que conta como MINOR**, e sem isso todo bump vira PATCH por inercia — o numero para de significar risco e a unica pergunta que ele existe para responder ("preciso reler isto?") deixa de ter resposta.

| Degrau | O que muda | Consumidor |
|--------|------------|------------|
| **PATCH** (`1.1.0 → 1.1.1`) | Redacao, exemplo, typo, referencia cruzada corrigida. **Nenhuma** proposicao nova, removida ou re-significada. | Nada a fazer. |
| **MINOR** (`1.1.0 → 1.2.0`) | **Aditivo**: arquetipo novo, regra invalida nova, anti-padrao novo, secao nova, eixo novo espelhado do DAG, fragmentacao por P19. O que existia continua valendo com o mesmo sentido. | Reler so o que foi acrescentado. Modelagens ja feitas permanecem validas. |
| **MAJOR** (`1.2.0 → 2.0.0`) | **Remove ou re-significa**: arquetipo retirado, regra invalidada, veredito de uma regra alterado, eixo renomeado, piso de `guard_scale` deslocado. | **Varredura de consumidores obrigatoria** — modelagens que declararam o arquetipo removido ou passaram pela regra alterada precisam ser reavaliadas. Registrar a varredura no historico do portal. |

**Criterio unico de desempate:** a mudanca poderia fazer uma modelagem ja gravada estar **errada** agora? Se sim, e MAJOR — mesmo que o diff seja de uma linha. Se apenas incompleta, e MINOR. Se nem isso, e PATCH.

**Caso da escada:** a fragmentacao por P19 (secao anterior) e **MINOR** — o conteudo doutrinario e preservado integralmente e apenas muda de arquivo. E aditiva na forma, nao na substancia; nenhuma modelagem existente passa a estar errada por causa dela.

**Bump de portal nao arrasta bump de plugin, e o inverso tambem vale:** uma release do plugin que corrige um portal bumpa **os dois numeros independentemente**, cada um pelo seu proprio criterio. Confundi-los faz o `portal_version` virar espelho da versao do plugin e perder toda a informacao que ele carrega.

---

## Escala: `guard_scale` promovido a propriedade do Portal (v1.100.0+)

O plugin **inventou o conceito, nomeou, versionou — e o aplicou em UMA lente**. A Lente 14 declara `guard_scale`: uma regra `proportional` avaliada **abaixo do piso de cardinalidade** devolve `not_evaluable(causa: cardinalidade)`, **nunca `no_violation`**. O diagnostico esta escrito pelo proprio plugin: *"um guard cujo antecedente pressupoe frota de servicos, aplicado a um operador solo com um servico, nao mede nada e mesmo assim sai verde."*

Medido: `guard_scale` aparece em **1 de 32** lentes como veredito aplicado; campo "Escala assumida" em arquetipo, **1 de 32**; arquetipo de cardinalidade pequena, **1 de 32**. **Tres mecanismos que resolvem o mesmo problema, em duas lentes, sem se conhecerem.** E em 12 de 12 lentes conferidas, o primeiro arquetipo e sempre *"Early Stage / Startup / CRUD Simples"* — que mede **maturidade**, nao **cardinalidade**.

**Tres aplicacoes, uma propriedade:**

1. **Em ARQUETIPO** — o campo `Escala assumida`, generalizado. Um arquetipo que pressupoe frota, time ou multi-tenant declara isso.
2. **Em EIXO** — `axis_scale: absolute | proportional(piso)`. Eixo `proportional` **abaixo do piso devolve `not_evaluable`** em vez de forcar escolha.
3. **No VEREDITO da lente** — terceiro estado, e `archetype_identified: null` deixa de ser a unica pista de que o catalogo nao alcancou o produto.

> **Urgencia:** a regra 2 do schema do DAG manda preencher eixo nao aprofundado com *"a primeira opcao listada"* — e aplicada a um eixo **cujo antecedente nao existe**, ela **materializa uma decisao falsa**. `axis_scale` e o que impede isso na origem, do mesmo modo que `choice_authority: not_applicable` (v1.99.0) impede no destino.

## Inaplicabilidade SOMADA — telemetria de cobertura do catalogo (v1.100.0+)

Cada lente grava `pertinent: false` eixo a eixo, e **nenhum consumidor soma**: o `wave-reviewer` nao conta por onda, o `/status` nao reporta o acumulado, e nao ha finding em limiar nenhum. *O operador que quiser saber quanto da modelagem foi obrigacao em vez de decisao precisa escrever um script.*

Medido: **1.000 eixos em 6 ondas, 435 `not_applicable` (44%)** — e a distribuicao e **bimodal e limpa**:

| Natureza da lente | Faixa | Exemplos |
|---|---|---|
| mede **o que o sistema faz** | 0-18% | Requisitos 0%, Riscos 0%, Governanca 0%, Comportamento 10%, Dominio 14%, Eventos 18% |
| mede **contexto/escala/mercado** | 34-85% | Sistemas 34%, Dados 39%, Acoplamento 46%, Times 74%, Posicionamento 83%, Privacy 85% |

Por onda: w0 37%, w1 54%, **w2 14%** (a unica puramente "o que o sistema faz"), w3 46%, w4 60%, w5 48%.

**Agregar `not_applicable_count / total_axes`** por lente, por onda (no wave-review) e acumulado (`/status`, `/readiness`), com `lens_applicability_low` (**`info`**, acima de ~60% por lente) e `roster_applicability_gap` (**`info`**, acima de ~30% por projeto).

**Ambos `info` de proposito: o valor esta no numero, nao na severidade.** Isto e **telemetria de cobertura do catalogo** — o insumo que a auto-melhoria do plugin precisa —, e nao um defeito do projeto que o recebe.

## `requires_surface` — eixo de INSTANCIA nao entra na conta (v1.100.0+)

As outras lentes com muito `not_applicable` medem **contexto**; a Lente 31 **enumera INSTANCIAS** — ha eixos de mobile, de extensao, de plugin de CMS, de webhook — e um projeto responde os 84 **independentemente de quantas superficies tem**.

Medido: **57 de 84 nao se aplicam (68%)**, a maior concentracao da pipeline: mobile de loja 14, webhook publicado 11, plugin de CMS 8, extensao 7, APIs de dispositivo 6, sync offline/CRDT 5, compra dentro do app 4, assinatura desktop 2. Contraste interno: Lente 4 (Comportamento) **10%** e Lente 1 (Dominio) **14%** — ambas enumeram **decisoes**.

`requires_surface: {mobile|extension|desktop|...}` declara o **antecedente**. Projeto sem a superficie **nao ve o eixo**: ele nao e respondido, **nao e `not_applicable`, e nao entra na contagem**. O template de "como adicionar uma nova superficie" da camada 11 **ja pressupoe essa estrutura** (pede *"eixos de decisao internos"* por superficie); faltava declarar a dependencia no sentido inverso.

## `decision_phase` — o eixo que pertence ao Stack Gate (v1.100.0+)

O plugin declara: *"o Architecture Gate decide a categoria estrutural; o Stack Gate decide o produto especifico"* — e **o roster mistura as duas naturezas**. Quando uma lente da Fase 1, **explicitamente agnostica a stack**, encontra `Charting library` ou `Storybook version`, a unica resposta honesta e deferir ao Stack Gate. **E o Stack Gate nao os le.**

Medido: **62 eixos com `source: stack_gate`** nos DAGs (wave-2: 8, wave-3: 8, wave-4: 4, **wave-5: 42** — a lens-07 sozinha com 23 de 56), e o `stack-gate` com **zero mencoes** a `_dag` ou `DECISION_AXES`.

Causa raiz, medida sobre o roster inteiro: **186 de 1.546 eixos (12%) sao selecao de produto** (o rotulo contem library/tool/product/platform/version/alternative/provider/vendor/stack), concentrados em L26 (33%), L7 (32%), L8 (31%), L23 (25%) — **contradizendo a doutrina que o proprio plugin escreve na camada 11**: *"catalogo por eixos, nao por produtos"*.

1. **`decision_phase: architecture | modeling | stack`** por eixo no `axis-cross.md`. Eixo `stack` **nao e apresentado no DAG da Fase 1** e entra no inventario do Stack Gate.
2. **Canal de entrada no Stack Gate**, espelhando o que a v1.94.0 fez para o DAG: ler os `_dag.md` das ondas e apresentar os eixos com `source: stack_gate` **junto das decisoes de stack**, com a lente que os levantou e a razao do deferimento.

## Referencias cruzadas

- Edge type: `schemas/_graph/edge-schema.md#consults_canonical`
- Brain-map (passo 3.6): `agents/transversal/brain-map.md`
- Indice canonico: `_core/CLAUDE.md`
- Skill de auditoria: `skills/portal-review/SKILL.md`
- Wave-reviewer (categoria `lens_portal_compliance`): `agents/quality/wave-reviewer.md`
- DAG (pre-validacao opcional via axis-cross): `agents/modeling/decision-axes-gate.md`
- Portal de abstracao (simetrico): `_core/ABSTRACTION/`
