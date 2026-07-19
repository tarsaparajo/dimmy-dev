---
parent: _core/ARCHITECTURAL_PLAYBOOK.md
split_axis: secoes
discriminator: secao-08-decisoes-estrategicas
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

> ⚠️  **FRAGMENTO DE CONJUNTO COESO (P19)** — Este arquivo é uma parte do substrato fragmentado `_core/ARCHITECTURAL_PLAYBOOK.md` (eixo `secoes`, discriminador `secao-08-decisoes-estrategicas`). Ele NÃO é autossuficiente. Para entender o Playbook como verdade arquitetural completa, leia o conjunto coeso via `/brain-query cohesive ARCHITECTURAL_PLAYBOOK` ou abra o índice em `_core/ARCHITECTURAL_PLAYBOOK.md` e siga os `must_read_together_with[]` listados no frontmatter.
>
> **Conjunto coeso:** índice + 15 seções (§0–§14) = 16 arquivos.


---

## 8. Decisões Estratégicas de Construção

### 8.1. Conteúdo na íntegra — o que vai para dentro de cada agente

| Fonte (_core/) | Destino (agente/skill) | Tratamento |
|---|---|---|
| `MODELING_PORTAL/core/lens-NN-{slug}/{taxonomy,axis-cross}.md` (v1.13.0+ — fonte canonica) + `DECISION_AXES_BY_LENS.md` (eixos consolidados) | Agente da lente correspondente (`agents/modeling/wave-N/lens-NN-*.md`) | **CONSULTA CANONICA.** Cada agente consulta `taxonomy.md` (termos + filosofia + heuristicas + bibliografia + ferramentas + anti-padroes) e `axis-cross.md` (eixos + 7 arquetipos canonicos A-G + regras invalidas R1-RN + heuristicas calibracao). O DAG da onda (`_dag.md`) e input estruturado das decisoes. **Substrato legado `MODELING_FRAMEWORK.md` foi DEPRECATED em v1.13.0** (preservado para referencia historica, sunset em v2.0.0). |
| `STRATEGIC_ARCHITECTURAL_CHOICES.md` — todas as 14 camadas | Agente `architecture-gate.md` | **NA ÍNTEGRA.** Todas as camadas, todos os eixos, todas as tabelas, todas as combinações comuns. O agente precisa de tudo para identificar lacunas e apresentar trade-offs. |
| `MODELING_AND_STACK_PIPELINE.md` — seção Stack Gate e fase 2 | Agente `stack-gate.md` | **NA ÍNTEGRA.** Toda a descrição do Stack Gate, lista das 15 lentes com fase 2 e o que cada uma ganha na fase 2. |
| `SDD_PIPELINE.md` — todo o documento | Agentes de SDD (`sdd-substrate.md`, `sdd-slice.md`, `sdd-planner.md`, `sdd-stochastic.md`) | **NA ÍNTEGRA.** Todo o Pipeline SDD distribuído entre os agentes conforme escopo. Cada agente leva as seções pertinentes sem truncar. |
| `APP_GLOBAL_INSTRUCTIONS_TEMPLATE.md` | Agente `claude-md-generator.md` + template `templates/app/claude-md-global.md` | **NA ÍNTEGRA.** Todo o conteúdo das instruções globais, adaptado para a realidade do plugin. Incluir princípios de qualidade (DRY, KISS, YAGNI, SOLID, Object Calisthenics). Apontar tasks para specs no Brain. |

### 8.2. Schemas de saída — estratégia de expansão

Cada schema de saída por lente (`schemas/modeling/per-lens/lens-NN-schema.md`) deve:

1. Cobrir **toda a abrangência** da lente como descrita no framework.
2. Ter campos obrigatórios (o que todo projeto endereça) e opcionais (o que só alguns projetos precisam).
3. Cada eixo de decisão da lente vira campo com as opções como enum + justificativa.
4. Seção de referências cruzadas: fontes (docs que alimentaram) e projeções (docs que consome).
5. Seção de lacunas detectadas para devolução.
6. Header com: lente, onda, projeto, versão, bounded contexts tocados.
7. Footer com: hash de integridade conceitual (referências existem e são estáveis).

### 8.3. Grafo de documentação

Cada documento no Brain contém:
- **Cabeçalho:** identificação, versão, escopo, lente de origem, referências às fontes.
- **Corpo:** estruturado conforme schema do artefato.
- **Rodapé:** referências às projeções (docs que alimenta) e fontes externas consultadas.

Apontamentos cruzados como links navegáveis em Markdown. O plugin atravessa o grafo durante leitura, modelagem, decisão e implementação.

### 8.4. Formato de arquivos (Princípio Inviolável 15)

**Princípio canônico — substratos do Brain são Markdown.** Toda modelagem, schema, ADR, spec, plano, task, log e mapa do Brain do projeto vive em arquivo `.md`. O Markdown é o **substrato único** do plugin — escolha deliberada para garantir que nenhuma capacidade gere artefato em formato divergente por descuido, e para que o grafo de referências cruzadas opere sobre uma única camada de parsing.

**Esquemas estruturados como bloco de código dentro do Markdown modelador.** OpenAPI, JSON Schema, payloads de evento, esquemas de banco, configurações de pipeline e demais conteúdos naturalmente estruturados entram como ` ```yaml `, ` ```json `, ` ```sql ` etc. **dentro do `.md` da lente ou ADR que os modela**. Nunca arquivo separado dentro do Brain do projeto.

**Exceções explícitas e restritas:**
- `metadata.yaml` (lastro do projeto).
- `mcp.json`, `hooks.json`, `plugin.json`, `settings.json` (configuração operacional).
- Arquivos de configuração da aplicação na pasta `{slug}-app` (gerenciadores de pacote, build, deploy) — fora do Brain.

**Exemplo canônico — esquema OpenAPI dentro da lente de Integrações:**

`````markdown
# Lente 12 — Integração com Serviço de Pagamento (Stripe)

## Contrato OpenAPI

```yaml
openapi: 3.0.3
paths:
  /charges:
    post:
      requestBody:
        content:
          application/json:
            schema:
              type: object
              required: [amount, currency, customer_id]
```

## Eventos Emitidos

```json
{ "event": "charge.created", "version": "1.0" }
```
`````

A lente vive em `lens-12-integrations.md`. O OpenAPI e o evento são conteúdo do `.md`, não arquivos separados.

### 8.5. Convenções de idioma — três níveis

A convenção opera em **três níveis distintos**, cada um com regra própria:

**Nível 1 — Arquivos do plugin (operacional, técnico).** `_core/`, `agents/`, `skills/`, `schemas/`, `templates/`, `hooks/`, `CLAUDE.md`, `README.md`, `GUIDE.md`, `CHANGELOG.md`. Prosa operacional em **português brasileiro com ortografia completa — acentos e diacríticos preservados** (UTF-8 é a convenção canônica do plugin desde v1.61.0); termos técnicos em inglês. Estável — não muda por idioma do projeto.

**Nível 2 — Artefatos do Brain do projeto.** Briefing, modelagens das lentes, ADRs, specs, planos, tarefas, logs. Prosa operacional em **português brasileiro (ou o idioma do operador) com acentuação completa**, como no Nível 1; termos técnicos em inglês permanecem. Os agentes de modelagem produzem com acentuação e diacríticos corretos.

**Nível 3 — Conteúdo destinado ao produto final.** Copy de páginas, microcopy, mensagens de sistema do produto, prompts de agentes-do-produto, traduções i18n, conteúdo CMS, glossários voltados ao usuário final. Texto produzido **no idioma e ortografia corretos do locale-alvo**, com acentos, diacríticos e convenções ortográficas completas do locale.

**Sem travessão em conteúdo product-facing (v1.63.0+).** O travessão (em-dash, caractere `—`, U+2014) não é usado em nenhum conteúdo Nível 3 gerado: copy, microcopy, mensagens de sistema, e-mails transacionais, notificações, mensagens de erro, prompts expostos ao usuário, i18n e CMS. É um marcador estilístico associado a texto gerado por IA; no lugar dele, usar vírgula, parênteses, dois-pontos, ponto final, ou reescrever a frase. Não confundir com o hífen (`-`) de palavras compostas nem com a meia-risca de intervalos, que permanecem válidos. A regra vale para a saída Nível 3 independentemente da cadeia autora (content-writing-protocol OU a cadeia on-page phrasebook -> wireframe -> art-direction -> impl-frontend).

**Sem emoji em conteúdo product-facing por padrão (v1.64.0+).** Conteúdo Nível 3 gerado não usa emoji por padrão: copy, microcopy, mensagens de sistema, e-mails transacionais, notificações, mensagens de erro, prompts expostos ao usuário, i18n e CMS. Como o travessão, emoji é um marcador frequente de texto gerado por IA e informal demais para a maioria dos contextos transacionais e institucionais. **Exceção sobreponível pela marca:** quando `core/product-defense/` (voz e léxico) ou o brand book sancionam explicitamente emoji como escolha deliberada de voz, o uso é permitido dentro do escopo sancionado — a autoridade da voz é do product-defense, não uma regra cega. Diferente do travessão (proibição absoluta, com substituto de pontuação), o emoji é **default-off com override de marca**.

**Reforço (v1.61.0+).** A prosa legada sem acentos que ainda exista nos arquivos do plugin é resíduo histórico (a antiga "compatibilidade ASCII") e não governa a saída dos agentes: todo texto novo é UTF-8 com a ortografia correta do idioma/locale-alvo. A única exceção ASCII é a higiene de identificadores — slugs, âncoras, nomes de arquivo e literais de eixo do DAG (alimentam os hashes de edge do grafo). Ver `AGENTS.md` §Convenções.

**Configuração canônica.** Idioma principal e locales suportados ficam em `metadata.yaml#product_locales` — capturados no `project-init`, propagados como pre-decided para os eixos de DAG das Lentes 5 (Experience) e 29 (Content), refletidos nos AGENTS.md (com CLAUDE.md symlink) de cada cliente/serviço pelo `claude-md-generator`. Expansão de locales acontece via branches `i18n-*` reconhecidas pelo `evolving-router`, com manifesto declarando `intent.i18n_targets[]` (lista BCP-47 de locales adicionados na expansão).

### 8.6. Identificadores dinâmicos

Variáveis em templates usam `{delimitadores-por-chaves}`: `{project-slug}`, `{client}`, `{service}`, `{bounded-context}`, etc.

### 8.7. Rotas de navegação no Brain — como os agentes encontram a verdade

O Brain é a fonte da verdade. Mas "fonte da verdade" só funciona se os agentes sabem **exatamente como chegar** nos artefatos certos. Esta seção define as rotas concretas de navegação.

#### Formato de âncora (anchor format)

Toda referência entre artefatos do Brain usa o formato de **path relativo ao root do Brain + seção opcional**:

```
{slug}-brain/modeling/wave-2/lens-01-domain.md#bounded-context-pedidos
{slug}-brain/gates/architecture/adr-003.md
{slug}-brain/sdd/contracts/pedidos-pagamentos-v2.md
{slug}-brain/modeling/wave-5/lens-07-components.md#primitivos-interface
```

O `#` aponta para heading Markdown (âncora de seção). Quando o artefato é atômico (um ADR, um contrato), o path basta. Quando o artefato tem sub-recortes (uma lente com múltiplos bounded contexts), a âncora de seção é obrigatória.

Cada artefato do Brain tem um **ID estável** no cabeçalho YAML frontmatter:
```yaml
---
id: lens-01-domain
wave: 2
version: 1.2.0
bounded_contexts: [pedidos, pagamentos, notificacoes]
sources: [briefing.md, lens-24-positioning.md, lens-02-requirements.md]
consumers: [lens-04-behavior.md, lens-11-events.md, adr-003.md]
---
```

#### Rota 1: Task → Spec → Schemas → Modelagens (rota do impl-executor)

O agente `impl-executor` segue esta cadeia para obter todo o contexto necessário:

```
1. Recebe: task-{id}.md
   └── Lê campo: spec_ref → aponta para slice-spec.md da delivery

2. Abre: slice-spec.md
   └── Lê campo: anchor_refs[] → array de referências âncora:
       ├── domain_refs[]     → modeling/wave-2/lens-01-domain.md#seção
       ├── behavior_refs[]   → modeling/wave-2/lens-04-behavior.md#cenario
       ├── data_refs[]       → modeling/wave-3/lens-03-data.md#entidade
       ├── contract_refs[]   → sdd/contracts/{id}.md
       ├── adr_refs[]        → gates/architecture/adr-{id}.md
       └── component_refs[]  → modeling/wave-5/lens-07-components.md#componente

3. Abre cada referência e extrai o detalhamento necessário.
   O agente NÃO resume mentalmente — lê a fonte.

4. Quando a task toca biblioteca externa:
   └── Consulta Context7 com escopo restrito à funcionalidade.
```

#### Rota 2: Task frontend → Design System → Tokens → Componentes (rota do impl-frontend + impl-executor)

```
1. impl-frontend recebe task com tag: frontend
   └── Identifica sub-design-system ativo: marketing | interface | mobile

2. Navega para o design system no Brain:
   └── modeling/wave-5/lens-07-components.md#sub-system-{nome}
       ├── Tokens compartilhados (identidade base)
       ├── Tokens específicos (tom do sub-system)
       ├── Hierarquia: primitivos → compostos → templates
       └── Referências cruzadas com lens-06-ui-macro.md (layouts, grids, breakpoints)

3. Navega para UI Macro:
   └── modeling/wave-5/lens-06-ui-macro.md
       ├── Layouts por superfície
       ├── Padrões de navegação
       └── Responsive/adaptive strategy

4. Navega para superfícies:
   └── modeling/wave-5/lens-31-surfaces.md
       ├── Quais superfícies existem
       └── Estratégia por superfície (web, mobile, extension, etc.)

5. Entrega contexto enriquecido ao impl-executor.
   impl-executor implementa seguindo a hierarquia: primitivos → compostos → templates → páginas.
```

#### Rota 3: Reviewer → Spec + Contratos + ADRs (rota do impl-reviewer)

```
1. impl-reviewer recebe implementação concluída
   └── Identifica a task → abre task-{id}.md → lê spec_ref

2. Abre slice-spec.md
   └── Extrai: cenários BDD esperados, invariantes, SLOs

3. Abre contratos referenciados:
   └── sdd/contracts/{id}.md → valida que a implementação honra o contrato

4. Abre ADRs relevantes:
   ├── gates/architecture/adr-{id}.md → decisões arquiteturais respeitadas?
   └── sdd/deliveries/{id}/impl-plan.md → decisões locais ADR respeitadas?

5. Verifica:
   ├── Código implementa o que a spec diz (nem mais, nem menos)
   ├── Contratos respeitados na interface
   ├── ADRs não contraditos
   ├── Testes rastreiam para elementos da spec
   └── Se toca design system: componentes seguem hierarquia e tokens corretos
```

#### Rota 4: Propagação reversa Code → Brain (rota bidirecional)

Quando a implementação descobre divergência ou melhoria que impacta a modelagem:

```
1. impl-reviewer detecta: implementação aprovada diverge de modelagem do Brain
   OU evolving-bugfix detecta: fix altera comportamento modelado

2. Agente cria proposta de atualização:
   └── Identifica artefato do Brain afetado (via anchor_refs da spec/task)
   └── Descreve: o que mudou, por que, impacto em outros consumers

3. Proposta segue para human-gate:
   └── Usuário aprova ou rejeita a propagação reversa

4. Se aprovado:
   ├── Artefato do Brain é atualizado
   ├── brain-map atualiza o mapa de arquitetura
   ├── Consumers do artefato são notificados (campo consumers: no frontmatter)
   └── gap-radar verifica se a mudança criou lacunas em cascata
```

#### Rota 5: Agente de lente → Briefing + Ondas anteriores + Gates (rota de modelagem)

```
1. Agente da lente N (ex: lens-03-data, Onda 3) precisa de contexto:

2. Lê briefing:
   └── {slug}-brain/briefing/briefing.md

3. Lê modelagens das ondas anteriores (grafo de dependência):
   ├── Onda 0: modeling/wave-0/lens-24-*.md, lens-02-*.md, lens-15-*.md
   ├── Onda 1: modeling/wave-1/lens-20-*.md, lens-28-*.md, lens-16-*.md
   ├── Architecture Gate: gates/architecture/adr-*.md
   └── Onda 2: modeling/wave-2/lens-01-*.md, lens-04-*.md, lens-11-*.md

4. Lê decisões de gate aplicáveis:
   └── gates/architecture/adr-{id}.md (para decisões que restringem a lente)

5. Produz saída estruturada seguindo schema:
   └── schemas/modeling/per-lens/lens-03-schema.md

6. Grava em:
   └── {slug}-brain/modeling/wave-3/lens-03-data.md
   Com frontmatter: id, wave, version, sources[], consumers[]
```

#### Princípio: toda navegação é resolvível por path

Nenhum agente precisa "adivinhar" onde está um artefato. O caminho é sempre:
1. **Task/Spec tem campo com referência explícita** (path relativo ao Brain root).
2. **Artefato referenciado tem frontmatter** com `sources[]` e `consumers[]` para navegação em profundidade.
3. **Brain AGENTS.md** (indice, atualizado pelo `brain-map`; CLAUDE.md symlink) serve como índice geral quando o agente precisa descobrir artefatos que não foram referenciados diretamente.

Referência que aponta para artefato inexistente é **bug detectável**: o agente valida existência antes de navegar, e reporta âncora quebrada ao `gap-radar`.

### 8.8. Contrato graph-first (v0.9.0+, Tier 2 v0.10.0, Tier 3 v0.11.0)

A partir de v0.9.0, o grafo materializado deixa de ser projeção secundária e passa a ser **camada de leitura primária** das skills consumidoras (revisão, sincronização, gap-radar, query, export, trend). Toda skill que precisa de visão estrutural do Brain consulta o snapshot em vez de re-derivar via varredura artefato-por-artefato. Brain-map permanece como **único emissor**; os demais agentes consomem.

**R1 — Stale_history append-log.** Cada edge stale acumula `stale_history[]` com `{run_id, timestamp}`. Permite distinguir stale episódico (uma onda em andamento) de stale crônico (modelagem abandonada). Thresholds canônicos para escalada de severidade documentados em §5.1.

**R2 — Skills produtoras graph-first.** Toda skill que produz/altera artefato no Brain executa snapshot freshness gate antes de operar e dispara `reverse-link-only` após gravar. Skill consumidora (revisão, sync, query) que detecta `snapshot_stale: true` apresenta opção de rodar `rebuild` antes de prosseguir; aceitar snapshot desatualizado é decisão explícita registrada no relatório.

**R3 — Brokenness_index com bandas.** `index.yaml` carrega `brokenness_index.{valid,stale,broken}` enumerando edges em cada banda. Skills consumidoras filtram por banda antes de cruzar com criticidade.

**R4 — Stale thresholds.** Já documentado em §5.1.

**Tier 2 (v0.10.0):**

**R5 — Frontmatter coverage de invariantes e SLOs.** Artefatos de domínio (Lente 1) declaram `invariants[]` no frontmatter; artefatos de comportamento e observabilidade (Lentes 4, 17) declaram `slos[]`. Specs SDD declaram `invariant_refs[]` e `slo_refs[]` apontando para esses artefatos.

**R6 — Edges_by_type no índice.** `index.yaml.edges_by_type` agrupa edges por tipo (`source`, `consumer`, `anchor_domain`, `anchor_behavior`, `anchor_data`, `anchor_contract`, `anchor_adr`, `anchor_component`, `invariant`, `slo`, `manual`). Permite consultas dedicadas sem cross-type scan.

**R7 — Orphan_artifacts no índice.** `index.yaml.orphan_artifacts[]` enumera artefatos do Brain sem `consumers[]` nem `sources[]` (exceto raízes canônicas: briefing, gates do trunk). Consumido por `/brain-query orphans` e `/sync` para sinalizar trabalho perdido ou produzido fora do contrato.

**Tier 3 (v0.11.0):**

**R8 — Identidade semântica via node_id.** Documentado em §5.1. node_id habilita rename detection, rastreabilidade resiliente a refactor de paths, e queries semânticas (`/brain-query consumers-of <node_id>`) que sobrevivem a movimentação de pastas.

**R9 — Exportação visual.** Documentado em §5.1.2.

**R10 — Análise temporal.** Documentado em §5.1.3. Consumida diretamente do `_graph/history/` mantido pelo brain-map.

---
