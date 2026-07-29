---
parent: _core/PLUGIN_BRIEFING.md
split_axis: parts
discriminator: 03-qualidade-e-tracks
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

> **AVISO — Este arquivo e fragmento.** Este e o fragmento `03-qualidade-e-tracks` do conjunto coeso `cs-plugin-briefing`. Lido isolado, ele e narrativa parcial. O conjunto coeso completo cobre: identidade e visao geral (`01-fundacao.md`), fases da pipeline (`02-fases.md`), qualidade e tracks (este arquivo), grafo de documentacao e formato (`04-grafo-e-formato.md`), operacao e meta (`05-operacao-e-meta.md`). Para auto-melhoria, plugin-coherence-check ou contexto de sistema, ler o conjunto coeso completo via `/brain-query cohesive PLUGIN_BRIEFING`. Indice em `_core/PLUGIN_BRIEFING.md`.

# Camada de Qualidade — Revisao Pos-Onda e Pos-Especificacao

Alem das capacidades de captura, modelagem, decisao, especificacao e implementacao, o plugin opera uma **camada dedicada de qualidade** com tres papeis principais:

**Revisao pos-onda.** Apos cada onda de modelagem, uma capacidade revisora compara a modelagem da onda contra: briefing da track, briefing consolidado, ondas anteriores na track, ondas correspondentes do trunk (canonico), gates fechados e o gate de eixos daquela onda. Identifica lacunas de cobertura, incoerencias internas, divergencias canonicas (quando a track e branch), drift de eixos de decisao em relacao ao gate da onda, drift de eixos em relacao ao trunk canonico (eixo reaberto silenciosamente), drift de linguagem ubiqua e — quando aplicavel — invalidacao indevida de decisoes canonicas. Severidade `critica` bloqueia avanco por padrao; o usuario pode sobrescrever com justificativa registrada.

**Pre-condicao de gate respeitando revisao pos-onda.** Os dois gates arquiteturais — congelamento de forma (apos Onda 1) e congelamento de stack (apos Onda 7) — so iniciam se o relatorio de revisao da onda imediatamente anterior existe e seus achados criticos estao resolvidos ou cobertos por sobrescrita ativa dentro do prazo de validade. A pre-condicao bloqueia gate sobre lentes com lacunas de cobertura, incoerencias internas ou drift de eixos pendentes em criticidade — propagacao indevida contaminaria todas as decisoes arquiteturais (no caso do gate de forma) ou toda a fase de reprocessamento pos-stack (no caso do gate de stack). A verificacao reusa o mesmo contrato canonico de prazo de validade descrito acima e garante que congelamentos arquiteturais sempre repousam sobre modelagem revisada.

**Revisao pos-especificacao.** Apos uma especificacao executavel ser produzida (recorte de entrega ou especificacao de fatia), antes de planejar implementacao ou decompor em tarefas, uma capacidade revisora compara a especificacao contra: briefing da track, briefing consolidado, modelagens ancoradas pelas referencias da especificacao, decisoes arquiteturais aplicaveis, trunk canonico (quando branch) e — sobretudo — a intencao declarada da branch (quando branch). Identifica lacunas de cobertura, incoerencias internas, divergencias canonicas, drift de modelagem, drift de intencao da branch (categoria propria — detecta especificacao da branch que toca itens fora-de-escopo, contradiz proposito ou desvia de escopo declarado) e drift de linguagem ubiqua. Severidade `critica` bloqueia planejamento, decomposicao em tarefas e implementacao da fatia revisada; o usuario pode sobrescrever com justificativa registrada.

**Sobrescritas com prazo de validade.** Cada sobrescrita registrada tem prazo de validade — duas semanas por padrao, renovavel ate tres vezes consecutivas para a mesma justificativa. Apos o prazo, o achado original re-emerge automaticamente na proxima revisao da onda ou especificacao, com a justificativa anterior e o tempo decorrido visiveis no relatorio. Sobrescritas pendentes sao agregadas no metadado do projeto e a capacidade de status alerta o usuario antes da expiracao. A racional e direta: sobrescritas eternas viram dividas tecnicas invisiveis — o operador aceita um bloqueador hoje "para resolver depois" e esquece. O prazo forca revisita explicita: ou o gap e resolvido, ou a justificativa e renovada conscientemente.

**Deteccao preventiva de substratos proximos do limite operacional.** A revisao pos-onda tambem mede o tamanho de cada lente da onda contra o limite duro de fragmentacao (vinte mil tokens, conforme principio invioloavel 17). Substratos a partir de noventa por cento do limite recebem aviso preventivo medio; a partir de noventa e sete e meio por cento, aviso alto. A recomendacao concreta de eixo de fragmentacao depende do grupo da lente (cross-aplicacao usa eixo livre; per-aplicacao usa eixo de aplicacao; per-aplicacao + per-cliente usa eixo recursivo aplicacao-cliente). O proposito e antecipar a necessidade de fragmentacao antes do estouro — o autor da lente recebe sinal cedo, com sugestao concreta de como dividir, em vez de descobrir o problema apenas quando a lente ja excedeu o limite.

**Validacao funcional automatizada.** Uma capacidade dedicada coordena execucao de testes funcionais e *end-to-end*, validando comportamento implementado contra os cenarios e invariantes declarados na especificacao. Quando a stack contempla automacao, a validacao roda em pipeline; quando nao, e descrita textualmente para execucao manual pelo usuario.

A camada de qualidade e **read-only sobre o Brain canonico** — nao muta artefatos modelados ou especificados, apenas produz relatorios estruturados.

## Tipologia de Capacidades — Como Cada Agente Lida com a Track Ativa

Capacidades do plugin que tocam o Brain caem em quatro tipos, cada um com regra propria de comportamento em relacao a track ativa:

| Tipo | Comportamento |
|------|---------------|
| **Que escreve no Brain** | Le a track ativa antes de gravar. Resolve caminho via track. Auto-migra metadado legado para `trunk` se ausente, e avisa o usuario. |
| **Que apenas le no Brain (revisores e radares)** | Le a track ativa apenas para resolver pista corrente. **Nao auto-migra** se metadado ausente — para com mensagem orientando o usuario a registrar a track ativa antes de revisar. Auto-migracao em capacidade read-only violaria o principio 11 (so quem escreve auto-migra). |
| **Que muta a track ativa (mutador canonico)** | Existe apenas para a operacao explicita de mudanca de track pelo usuario. Captura estado anterior em campo de auditoria, escreve novo estado, confirma ao usuario. |
| **Que define a track ativa pela primeira vez (inicializador canonico)** | Existe apenas na inicializacao do projeto. Cria o metadado completo com `track ativa: trunk` e progresso inicial. |

Alem disso, a capacidade de roteamento de evolucao tambem altera a track ativa como **efeito documentado** da criacao de branch — operacao indireta, sempre comunicada ao usuario com aviso explicito antes do gate humano de criacao.

Essa tipologia evita auto-migracao indevida em revisores (que rodam sob track desconhecida sem permissao para inferir) e garante que a track ativa so muda por caminhos previsiveis e auditaveis.

## Progresso por Track

Cada track (trunk + cada branch) carrega seu proprio bloco de progresso no arquivo de metadados — fase corrente, onda corrente, ondas concluidas, gates de eixos concluidos, estado dos gates arquiteturais e de stack, conclusao da fase 2 e progresso da especificacao. As capacidades que avancam a pipeline escrevem progresso na track ativa, nao em campos globais.

Branches tem estados de gate enriquecidos: **herdado** (a branch nao tocou e herda canonico do trunk), **estendido** (a branch decidiu sobre slot novo) ou **reaberto** (a branch invalidou canonico). Quando o usuario muda de track, o progresso exibido alterna automaticamente para a track destino — multiplas branches paralelas mantem contagens independentes.

O plugin tambem reporta **progresso de todas as tracks** sob demanda, em sumario consolidado, util antes de planejar merge ou ao auditar projeto inteiro.

## Canonizacao Track-Aware (v1.69.0+)

A verdade empirica de `core/` e **global**: uma copia por tema, comum ao trunk e a todas as branches. O que a v1.69.0 tornou track-aware nao foi o artefato, e o **apontamento** — o bloco "Apontamento Canonico" que o briefing grava para dizer as lentes da modelagem que aquele substrato e fonte da verdade. Ate entao a canonizacao era trunk-only por pre-condicao, o que contradizia o proprio ciclo de evolucao: uma branch que re-roda uma capacidade transversal (um rebrand, um re-scan de seguranca) produzia substrato novo que nenhuma lente daquela branch podia consumir como canonico.

O apontamento agora resolve pela track ativa. Numa branch, ele e gravado no `branch-briefing.md`, bumpa a versao do proprio branch-briefing e registra-se no manifesto da branch; as lentes daquela branch passam a consumir o substrato como canonizado imediatamente. Para o trunk, ele so vale **apos a promocao**: no merge, o roteador de evolucao apresenta o apontamento da branch ao lado da secao correspondente do trunk e, sob aprovacao explicita, o transcreve cirurgicamente. Essa promocao e a **segunda escrita autorizada no briefing do trunk depois do congelamento** — ao lado do append ao log de iteracao — e e deliberadamente tao restrita quanto ela: limitada ao bloco, com preview, exclusiva do fluxo de merge. O corpo narrativo do trunk permanece imutavel. No abandono da branch, os apontamentos dela sao revertidos junto com os refreshes pendentes.

O `AGENTS.md` raiz do repositorio segue refletindo apenas o trunk canonico — branches nao geram mapa raiz proprio —, e o bootstrap de artefato empirico e o Strategic Mapping continuam operacoes de trunk. A dimensao de track do grafo e **derivada do path do anchor**, nao um campo novo: um substrato ancorado em `briefing/branches/...` e um substrato de branch enquanto aquele anchor existir.

## Pista Paralela Esparsa

Toda fase com possibilidade de evolucao via branch suporta **pista paralela esparsa** — briefing, modelagem, gates, revisoes, especificacao e specs. Quando uma branch toca um artefato, o artefato vive em pasta paralela dentro daquela fase, pertencente exclusivamente a branch. Quando a branch nao toca um artefato, leitura comparativa faz fallback ao trunk canonico. As pastas paralelas nascem vazias na inicializacao do projeto e sao preenchidas dinamicamente conforme a evolucao acontece — o contrato de pista paralela existe desde o tempo zero, mesmo sem branch criada.
