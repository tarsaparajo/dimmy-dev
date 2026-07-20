---
parent: _core/PLUGIN_BRIEFING.md
split_axis: parts
discriminator: 04-grafo-e-formato
cohesive_set_id: cs-plugin-briefing
must_read_together_with:
  - _core/PLUGIN_BRIEFING.md
  - _core/PLUGIN_BRIEFING/parts/01-fundacao.md
  - _core/PLUGIN_BRIEFING/parts/02-fases.md
  - _core/PLUGIN_BRIEFING/parts/03-qualidade-e-tracks.md
  - _core/PLUGIN_BRIEFING/parts/04-grafo-e-formato.md
  - _core/PLUGIN_BRIEFING/parts/05-operacao-e-meta.md
reading_contract: fragment_of_cohesive_set
---

> **AVISO — Este arquivo e fragmento.** Este e o fragmento `04-grafo-e-formato` do conjunto coeso `cs-plugin-briefing`. Lido isolado, ele e narrativa parcial. O conjunto coeso completo cobre: identidade e visao geral (`01-fundacao.md`), fases da pipeline (`02-fases.md`), qualidade e tracks (`03-qualidade-e-tracks.md`), grafo de documentacao e formato (este arquivo), operacao e meta (`05-operacao-e-meta.md`). Para auto-melhoria, plugin-coherence-check ou contexto de sistema, ler o conjunto coeso completo via `/brain-query cohesive PLUGIN_BRIEFING`. Indice em `_core/PLUGIN_BRIEFING.md`.

# Grafo de Documentacao

A arquitetura documental do Brain e **um grafo, nao uma arvore**. Cada documento contem:

- **Cabecalho** com identificacao, versao, escopo, lente de origem e referencias as fontes (documentos que o alimentaram).
- **Corpo** estruturado conforme o esquema do tipo de artefato.
- **Rodape** com referencias as projecoes (documentos que ele alimenta) e as fontes externas consultadas.

Esses apontamentos cruzados sao **explicitos como links navegaveis** dentro dos arquivos Markdown, permitindo que o plugin atravesse o grafo durante leitura, modelagem, decisao e implementacao.

Todo artefato do Brain declara em seu cabecalho tres blocos canonicos: **fontes** (referencias as fontes que alimentaram este artefato — declarado pelo autor), **consumidores** (referencias aos artefatos que consomem este — preenchido automaticamente pela capacidade de mapeamento do Brain, **nunca preenchido manualmente**) e **arestas manuais** (declaracoes explicitas de relacao entre artefatos, como invalidacao, substituicao ou dependencia).

Tipos de aresta seguem um catalogo canonico — fonte unica de verdade. Inventar tipo fora do catalogo e rejeitado pela capacidade de mapeamento do Brain como tipo desconhecido.

## Grafo materializado

O grafo deixa de existir apenas implicitamente nos cabecalhos e e **materializado** em arquivos consultaveis dentro de uma pasta dedicada do Brain — um snapshot principal por aresta (com identificador deterministico, origem, destino, tipo, secoes, par bidirecional, datas, status, evidencia, track), indices auxiliares (forward, reverso, brokenness, por tipo, orfaos, divergencias canonicas, transicoes de status entre runs), e snapshots historicos por execucao para auditoria e diff.

O grafo e gerado e mantido por uma capacidade dedicada de mapeamento, que opera em tres modos: reconstrucao integral, verificacao (dry-run) e back-link reverso (idempotente). E **derivado, idempotente e ciente de track**. Editar manualmente e proibido — toda mudanca vem do mapeamento.

## Status de aresta e propagacao de drift

Cada aresta tem status:

- **`valid`** — destino existe e foi modificado antes do origem.
- **`stale`** — destino existe mas foi modificado depois do origem (drift potencial).
- **`broken`** — destino sumiu: o arquivo `to` nao existe (`artifact_not_found`) OU o arquivo existe mas a `#secao` nao resolve (`section_not_found` — heading renomeado ou secao migrada por fragmentacao; SECTION-ANCHOR DRIFT). A segunda classe ganha cura deterministica (v1.67.0+): o rebuild casa o slug antigo contra os headings vivos e propoe o re-apontamento (por rename ou fragmentacao), aplicado pelo `/brain-map auto-fix` com human-gate; o hook write-time e o Stop hook a superficiam cedo (doutrina Rename-Ripple — um heading com edge de entrada e contrato publicado).

A capacidade de mapeamento compara cada execucao com o snapshot anterior e classifica **transicoes** entre status. As transicoes viram sinais consumidos pelos revisores (que elevam para drift de modelagem) e pelo executor (que escala aprovacao humana quando ancora da tarefa transitou recentemente).

## Consumo do grafo (graph-first)

Revisoes, gap radar e o executor de implementacao consomem o snapshot **uma unica vez no inicio do fluxo**, em vez de re-resolver artefato-por-artefato. Re-resolucao manual e fallback. Cada relatorio cita o identificador de execucao do snapshot consultado.

Os produtores tambem sao graph-first: as capacidades de modelagem por lente, gates de eixos, mapeamento de Brain e capacidades de evolucao consomem o snapshot no comeco do fluxo (antes de briefing/predecessoras/gate de eixos). Consultas primarias canonicas: indice reverso para descobrir consumidores downstream (guarda-corpo de nomenclatura — termo ubiquo da lente nao deve colidir com termos ja consumidos), indice de brokenness apontando para a lente (sinaliza ancoras orfas a corrigir), indice de divergencias canonicas em modo branch.

A capacidade de mapeamento parsea automaticamente o campo de invalidacao canonica em revisoes-de-decisao de branches em modo reabertura e emite aresta tipada de invalidacao — sem precisar de aresta manual redundante. Essa aresta alimenta indice por tipo, consumido pelos revisores via indice reverso.

## Identidade estavel dos nos

Todo artefato com identificador no cabecalho ganha identidade canonica derivada da fase + identificador. A capacidade de mapeamento resolve essa identidade em cada execucao e persiste em indice de nos — caminho corrente, caminhos anteriores, track, ultima execucao em que foi visto. Renomeacoes/movimentos sao detectados automaticamente: mesmo identificador em caminho diferente registra renomeacao no run, anexa o caminho antigo ao historico, e ancoras em outros artefatos que apontavam para o caminho antigo sao auto-migradas.

Resultado: a identidade do no sobrevive a refactors no Brain — renomear lente, mover decisao ou trocar slug nao quebra mais consumidores.

## Escalada de severidade derivada de historico de drift

O plugin persiste por aresta um historico de status (quantos runs consecutivos em stale ou broken, total acumulado de episodios). Drift cronico passa a escalar prioridade automaticamente sem precisar de transicao recente — runs consecutivos em stale escalam medio para alto e depois critico; runs consecutivos em broken escalam diretamente para critico; total acumulado de episodios tambem escala. Drift cronico passa a falar mais alto que drift recente isolado.

## Edges para invariantes e SLOs

Invariantes e SLOs sao cidadaos de primeira classe no grafo. Especificacoes declaram suas familias de invariantes e SLOs em listas estruturadas; tarefas declaram quais invariantes/SLOs cobrem; a capacidade de mapeamento materializa automaticamente arestas de cobertura e teste reverso a partir desses identificadores. Resultado: "qual tarefa cobre invariante X?" resolve em consulta direta sobre o indice reverso, sem reabrir tarefas.

## Frontmatter de grafo em pontos cegos

Substrate consolidado, bugs propagados ao Brain e mapas de arquitetura de subpastas viram nos integrados ao grafo. Cada um desses tipos de artefato declara fontes ou arestas manuais espelhando seus apontamentos — sem isso, ficam orfaos do grafo apesar de canonicamente referenciados.

## Consultas estruturadas, exportacao visual e analise temporal

O plugin oferece tres capacidades de consulta read-only sobre o grafo materializado, sem mutar o Brain:

- **Consulta estruturada.** Traduz consultas estruturadas em leituras eficientes sobre o indice. Tipos de consulta canonicos cobrem: consumidores e fontes de um artefato, ancoras quebradas, ancoras stale (com filtro por minimo de runs), artefatos orfaos, decisoes invalidadas por uma decisao especifica, decisoes que invalidaram outras, tarefas que cobrem uma fatia ou invariante, divergencias sombreadas em branch, arestas por tipo, drift cronico, no por identidade canonica, renomeacoes detectadas, conjuntos coesos por fragmentacao (Principio 19), irmaos de uma parte. Cita identificador do snapshot em todo relatorio. Emite alerta se algum artefato e mais novo que o snapshot, sugerindo reconstrucao.

- **Exportacao visual.** Projeta o snapshot para formatos visualizaveis (DOT do Graphviz e Mermaid). Filtros combinaveis: por fase, tipo de aresta, track/branch, no-raiz com profundidade BFS, status, inclusao de orfaos. Saida agrupada por fase em subgrafos. Cor por status: verde valid, amarelo stale, vermelho broken. Estilo de linha por origem da descoberta: solido para frontmatter, tracejado para ancoras manuais, ponto-traco para revisoes-de-decisao. Auditoria visual do grafo, antes acessivel so via leitura programatica, vira operacao de primeira classe — util em PRs, wikis e investigacao de drift cronico.

- **Analise temporal de tendencia.** Combina contadores cumulativos persistentes por aresta com snapshots historicos para produzir relatorio longitudinal: tendencia agregada (serie de totais e drift por run, velocidade de drift media, aceleracao, velocidade de resolucao), top edges cronicas com severidade derivada dos thresholds canonicos, hot-spots por fase (densidade de drift), hot-spots por identidade de no, drift novos no run mais recente, drift resolvidos, tendencia de descoberta via revisoes-de-decisao, renomeacoes do periodo. Fecha o ultimo angulo cego: alem de "qual o estado atual do grafo?", o plugin agora responde "como o grafo esta evoluindo?" — drift acelerando, fase dolorosa, edges cronicamente quebrados, velocidade de resolucao do projeto.

## Gates de freshness e back-link automatico

Para garantir que revisores e executor sempre operam contra grafo atualizado, capacidades consumidoras (revisao pos-onda, revisao pos-especificacao, planejamento, decomposicao em tarefas, implementacao) invocam **verificacao de freshness do snapshot** antes de operar. Diff vazio prossegue; diff nao-vazio oferece reconstrucao ou warning. Ancoras `broken` bloqueiam operacao; `stale` avisa drift de modelagem.

Capacidades que escrevem no Brain (especificacao, modelagem, gate de eixos, fix, feature) invocam **back-link reverso automatico** apos gravar artefato com novas fontes ou arestas manuais — consumidores dos artefatos-alvo sao preenchidos automaticamente sem aprovacao humana, em operacao idempotente.

Para cobrir o caso de edicao direta fora das capacidades write-enabled (edicao manual no editor, refactor por instrucao livre), o plugin registra um **hook automatico pos-ferramenta** que detecta edicoes em artefatos do Brain e injeta instrucao orientando o assistente a invocar back-link reverso. O hook usa **debounce por caminho** (janela curta) e **agrupamento por sessao** com flush consolidado no encerramento — em vez de gerar uma instrucao por edicao (ruidoso em ondas inteiras de modelagem), o plugin emite uma unica instrucao final cobrindo todos os caminhos editados na sessao. Idempotente; preserva o protocolo de track ativa e aprovacoes humanas (apenas instrui — nao executa o mapeamento sozinho).

# Format de Arquivos

**Principio canonico (Principio Inviolavel 15): substratos do Brain sao Markdown.** Toda modelagem, esquema, decisao arquitetural, especificacao, plano, tarefa, log, ADR e mapa de arquitetura no Brain do projeto vive em arquivo `.md`. O Markdown e o **substrato unico** do plugin — escolha deliberada para garantir que nenhuma capacidade gere artefato em formato divergente por descuido, e para que o grafo de referencias cruzadas opere sobre uma unica camada de parsing.

**Esquemas estruturados entram como bloco de codigo dentro do Markdown modelador.** Quando uma modelagem precisa expressar um esquema naturalmente estruturado — contrato OpenAPI, JSON Schema, payload de webhook, esquema de banco de dados, definicao de evento, configuracao de pipeline — o conteudo estruturado vive como **bloco de codigo (` ```yaml `, ` ```json `, ` ```sql `)** dentro do `.md` da lente ou ADR que o modela. **Nao se cria arquivo `.json`, `.yaml` ou `.sql` separado** para conter esse esquema dentro do Brain do projeto.

**Excecoes explicitas e restritas.** Ficam fora do principio apenas arquivos puramente de **configuracao operacional do plugin ou do projeto** — nao substratos modelados:
- `metadata.yaml` (lastro do projeto: slug, repositorios, autoria, track ativa, progresso por track, e — v1.29.0+ — `substrate_filename_mode` + `multiprovider_enabled`).
- `mcp.json`, `hooks.json`, `plugin.json`, `settings.json` (configuracoes do plugin).
- Arquivos de configuracao da aplicacao (gerenciadores de pacote, build, deploy) que vivem na pasta da aplicacao, nao no Brain.

**Nome do substrato de instrucao — universal multi-provider (v1.29.0+).** O arquivo de instrucao gerado em cada subpasta da aplicacao, na raiz do Brain e na raiz do projeto e materializado como **`AGENTS.md`** (arquivo fisico real e canonico) com **`CLAUDE.md`** como symlink relativo para ele — um inode, dois nomes, byte-identico entre Claude Code, OpenCode e Codex CLI. Os geradores escrevem apenas `AGENTS.md`; nunca gravam diretamente em path `CLAUDE.md` no substrato gerado. A renomeacao **nao altera o grafo materializado** (filename-agnostico — nenhum `node_id` ou aresta codifica "CLAUDE.md"; o indice do Brain e output da capacidade de mapeamento, nao node indexado, e o glob de exclusao do mapeamento cobre tambem `AGENTS.md`). Protocolo canonico completo (INV-1..6 + copy-mode fallback) em `_core/SUBSTRATE_FILENAME_PROTOCOL.md`. Ver tambem "Modelo Multi-Provider e Substrato Universal" na parte 1.

**Exemplo canonico — esquema OpenAPI modelado dentro da lente de Integracoes.**

`````markdown
# Lente 12 — Integracao com Servico de Pagamento (Stripe)

## Contrato OpenAPI

```yaml
openapi: 3.0.3
info:
  title: Payments API (interno)
  version: 1.0.0
paths:
  /charges:
    post:
      summary: Cria cobranca
      requestBody:
        required: true
        content:
          application/json:
            schema:
              type: object
              required: [amount, currency, customer_id]
              properties:
                amount: { type: integer, description: "valor em centavos" }
                currency: { type: string, enum: [BRL, USD] }
                customer_id: { type: string }
      responses:
        '201':
          description: Cobranca criada
          content:
            application/json:
              schema: { $ref: '#/components/schemas/Charge' }
```

## Eventos Emitidos

```json
{
  "event": "charge.created",
  "version": "1.0",
  "payload": {
    "charge_id": "string",
    "amount": "integer",
    "status": "pending"
  }
}
```
`````

A lente acima vive em `lens-12-integrations.md` (ou em uma subpasta dedicada da lente quando o projeto modela varias integracoes). O OpenAPI e o esquema de evento sao **conteudo do `.md`**, nao arquivos separados. A capacidade de mapeamento do Brain consome o `.md` e identifica os blocos estruturados; o grafo aponta para a lente, nao para um eventual arquivo de contrato externo.

A arquitetura documental e **Markdown-first**, com YAML restrito a metadados de configuracao e blocos de codigo dentro do Markdown.

# Identificadores em Esquemas

Variaveis dinamicas dentro de esquemas e templates usam **delimitadores explicitos por chaves** — convencao unica no plugin, treinada nas capacidades, garante que nenhuma capacidade interprete o placeholder literal como conteudo a ser produzido.
