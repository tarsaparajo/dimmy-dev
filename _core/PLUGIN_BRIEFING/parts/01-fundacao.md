---
parent: _core/PLUGIN_BRIEFING.md
split_axis: parts
discriminator: 01-fundacao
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

> **AVISO — Este arquivo e fragmento.** Este e o fragmento `01-fundacao` do conjunto coeso `cs-plugin-briefing`. Lido isolado, ele e narrativa parcial. O conjunto coeso completo cobre: identidade e visao geral (este arquivo), fases da pipeline (`02-fases.md`), qualidade e tracks (`03-qualidade-e-tracks.md`), grafo de documentacao e formato (`04-grafo-e-formato.md`), operacao e meta (`05-operacao-e-meta.md`). Para auto-melhoria, plugin-coherence-check ou contexto de sistema, ler o conjunto coeso completo via `/brain-query cohesive PLUGIN_BRIEFING`. Indice em `_core/PLUGIN_BRIEFING.md`.

# Fundacao — Plugin Dimmy Dev

## Briefing-Mestre Narrativo

Este briefing-mestre e a fonte narrativa do plugin Dimmy Dev. Ele descreve, em linguagem natural e estruturada, **como o plugin opera, quais sao seus principios, como se relaciona com cada projeto, e como conduz a documentacao, modelagem, decisoes arquiteturais, especificacao e implementacao do produto**.

E intencionalmente agnostico de infraestrutura: nao prescreve nomes de skills, agentes, paths ou rotas tecnicas. Esses pertencem ao playbook arquitetural companheiro. Aqui se descreve o **funcionamento conceitual** que o playbook destrincha.

## Visao Geral

O plugin e um **sistema operacional de documentacao, evolucao arquitetural e implementacao de codigo** multi-provider (v1.29.0+; Antigravity como 4o provider em v1.36.0+) — opera nativamente em **Claude Code, OpenCode, Codex CLI e Antigravity** (quatro providers de pleno direito; Codex elevado a co-primario). Conduz um produto de software desde a captura inicial em linguagem natural ate a implementacao executavel, mantendo coerencia entre estrategia, forma, materia e codigo.

## Modelo Multi-Provider e Substrato Universal (v1.29.0+)

A partir de v1.29.0 o plugin e **multi-provider**: a mesma maquinaria opera nativamente em **Claude Code, OpenCode e Codex CLI**, e o **substrato gerado** (Brain, App, `core/`, `_strategic/`) e **universal** — lido nativamente por qualquer provider, em qualquer ordem de transito. Um projeto iniciado no OpenCode continua no Claude Code e no Codex (e volta) lendo o **mesmo substrato**. O substrato no disco **nunca** muda por provider, nunca e truncado nem simplificado para caber em provider algum — o provider muda apenas **como** le e dispara, nunca **o que** o plugin grava.

**Substrato universal — `AGENTS.md`-primary + `CLAUDE.md` symlink.** O arquivo de instrucao gerado pelo plugin (mapa de arquitetura do Brain, mapas de subpasta da aplicacao, mapa raiz do projeto) e materializado como **`AGENTS.md`** — arquivo fisico real e canonico — acompanhado de **`CLAUDE.md`** como **symlink relativo** para ele no mesmo diretorio: um inode, dois nomes. OpenCode e Codex leem `AGENTS.md` nativo; Claude Code le `CLAUDE.md`; o conteudo e **byte-identico por construcao** (invariante MI-1). Os geradores escrevem **apenas** `AGENTS.md` e garantem o symlink — nunca gravam diretamente em path `CLAUDE.md` no substrato gerado (escrita dupla faria divergir; proibir escrita no nome-symlink torna a divergencia irrepresentavel). Filesystems sem suporte a symlink caem em copy-mode (`CLAUDE.md` real re-sincronizado a cada run). O protocolo canonico completo — seis invariantes (INV-1..6) + resolucao agnostica de raiz do plugin (PLUGIN_ROOT_RESOLUTION) — vive em `_core/SUBSTRATE_FILENAME_PROTOCOL.md`. **Distincao importante:** isto governa o arquivo de instrucao GERADO em projetos materializados; os arquivos `CLAUDE.md` de documentacao do proprio plugin sao tratados pela mesma doutrina como "plugin-self pass".

**Hook canonico provider-agnostico + adapters finos.** O hook de back-link reverso e um unico script canonico provider-agnostico; cada provider o aciona pelo seu proprio mecanismo via **adapter fino** que apenas normaliza o evento e delega ao mesmo script: Claude Code via `PostToolUse` + `SessionEnd`; Codex via `hooks.json` (`PostToolUse` + `Stop`) com adapter que normaliza `Stop`->`SessionEnd`; OpenCode via plugin TypeScript que envolve o mesmo script via `tool.execute.after` + `event:session.idle`. O substrato resultante e identico entre providers (MI-1) — verificado empiricamente: o mesmo artefato de `core/` disparado como Claude ou como Codex produz headers byte-identicos. O grafo materializado permanece **filename-agnostico** (nenhum `node_id`/aresta codifica o nome "CLAUDE.md"); apenas o frontmatter de agentes/skills e transformado por provider, pois seus schemas divergem ("adaptar nao e copiar").

Opera como **agente schema-driven e spec-driven**: toda saida segue esquema proprio (formato estruturado consumivel pela proxima fase) e toda implementacao obedece a especificacoes ancoradas em modelagens.

A relacao plugin-projeto e clara: o plugin e a **maquinaria operacional**; o projeto e o **conteudo modelado**. Cada projeto tem seu proprio Brain (fonte da verdade documental) e sua aplicacao (codigo executavel) — pastas irmas, repositorios distintos, governanca propria.

## Principios Inviolaveis

O plugin opera sob 19 principios inviolaveis. Sao restricoes duras — violacoes sao tratadas como anti-padroes operacionais.

**1. Aprovacao humana como autoridade final.** Toda decisao de produto exige aprovacao humana explicita. O plugin propoe, analisa, detecta lacunas e sugere alternativas com trade-offs, mas a palavra final e do usuario. O plugin nunca decide pelo usuario sob ambiguidade — pede confirmacao.

**2. Fonte da verdade documental antes do codigo.** O Brain e a autoridade conceitual. Codigo e projecao da verdade modelada. Quando codigo e Brain divergem, a divergencia e tratada explicitamente por propagacao bidirecional — nunca silenciosamente.

**3. Nao preencher lacunas de modelagem na execucao.** Se a implementacao detecta lacuna no Brain, devolve a fase competente (modelagem ou especificacao). Nunca preenche lacuna alheia localmente.

**4. Nao reinventar nomenclatura.** Toda taxonomia (padroes arquiteturais, eventos, fases, lentes, principios) segue convencoes consolidadas do mercado. Inventar nomenclatura nova quando ja existe termo padrao e anti-padrao.

**5. Schema-driving.** Toda saida do plugin segue esquema proprio do tipo de artefato. Saidas estruturadas por contrato, nao por estilo livre.

**6. Spec-driving.** Implementacao obedece especificacoes ancoradas em modelagens. Codigo sem spec rastreavel e anti-padrao.

**7. Isolamento por projeto.** A pasta corrente determina escopo. O plugin nunca cruza projetos: cada projeto opera em seu proprio par `{slug}-app + {slug}-brain`.

**8. Fluxo bidirecional.** Cada fase pode devolver a anterior ao detectar lacuna. Modelagem devolve a briefing. Especificacao devolve a modelagem. Implementacao devolve a especificacao. Nunca preenche lacuna alheia.

**9. Operacoes Git sensiveis com aprovacao humana.** Push, merge, abertura de PR, branches sensiveis — todas exigem aprovacao explicita com explicacao didatica do efeito.

**10. Autoria humana exclusiva em commits (regra dura).** O committer e sempre o `metadata.yaml#git_author` (unico committer oficial, trava dura v1.34.0). O plugin nao adiciona nenhum credito de IA ao historico Git — nem Co-Authored-By apontando para LLM/AI, nem footer de sessao (Claude-Session:), nem "Generated with ...". Autoria de commits e do humano; override do operador nao aplica.

**11. Active track gating.** Em qualquer instante existe uma e apenas uma track ativa (trunk ou branch), declarada em metadado canonico. Toda escrita resolve seu caminho via track ativa antes de tocar disco. Toda leitura comparativa usa track ativa como pista corrente e trunk como canonico. Branches sao **pistas paralelas em todas as fases** — briefing, modelagem, gates, revisoes, especificacao, specs. Cada pasta de branch e **esparsa**: so contem o que a branch tocou; leitura de artefato nao tocado faz fallback ao trunk canonico. Mudanca de track e operacao explicita do usuario; nenhum outro agente altera track ativa. Quando metadado legado nao tem track declarada, agentes que escrevem auto-migram para `trunk` e avisam; agentes read-only nao auto-migram — apontam pre-requisito faltante.

**12. Eixos de decisao por onda como gate proprio.** Antes de modelar qualquer onda, uma capacidade dedicada apresenta os eixos de decisao das lentes daquela onda agrupados por lente, propoe recomendacao com racional baseado em briefing + ondas anteriores + gates fechados, e captura escolha humana. Lentes recebem o gate de eixos da onda como input — nao reabrem eixos. Os eixos transversais (decididos no Architecture Gate e no Stack Gate) permanecem **read-only** no DAG de qualquer onda — a capacidade de eixos nunca os reabre. Mudança em eixo já decidido é **append-log** com timestamp e justificativa, nunca reescrita silenciosa; a reabertura silenciosa do gate de eixos (sem registro em divergência canônica) é detectada como drift.

**13. Gates em branches operam em modo extensao ou reabertura.** Decisoes arquiteturais e de stack (e o gate de eixos) suportam branches via dois modos. **Extensao** (preferencial): branch decide sobre slot novo sem invalidar decisao canonica — sem aprovacao enfatica. **Reabertura** (excepcional): branch invalida decisao canonica e cria revisao — exige aprovacao em **duas etapas** com justificativa registrada e severidade critica em divergencia canonica do manifesto da branch. Reabertura silenciosa do gate de eixos (sem registro em divergencia canonica) e detectada como drift.

**14. Intencao declarada da branch como contrato.** Toda branch declara seu manifesto: proposito (extensao | ajuste | substituicao | correcao propagada), escopo declarado e itens fora-de-escopo. Esse contrato e consumido pelos revisores para detectar especificacoes que tocam fora do escopo, contradizem o proposito ou rompem nao-objetivos. Branch sem manifesto bloqueia operacao do revisor de especificacao.

**15. Substratos do Brain sao Markdown.** Toda modelagem, esquema, decisao arquitetural, especificacao, plano, tarefa, log e mapa do Brain do projeto vive em arquivo `.md`. Esquemas naturalmente estruturados (OpenAPI, JSON Schema, payloads, esquemas de banco, configuracoes de pipeline) entram como **bloco de codigo dentro do Markdown modelador**, nunca como arquivo separado. Excecoes explicitas e restritas: configuracao operacional (metadado, MCPs, hooks, manifesto, settings) e arquivos de configuracao da aplicacao (gerenciadores de pacote, build, deploy). Capacidades que produzem artefato em formato divergente sao corrigidas como anti-padrao operacional.

**16. Graph-first universal.** Todo agente — Brain (briefing, modelagem, gates, especificacao, qualidade, evolucao, transversal) e App (orquestrador de implementacao, frontend, backend, executor, revisor) — entra pelo **grafo materializado** (snapshot de arestas + indice) antes de qualquer varredura de filesystem. O grafo entrega: lentes consumidoras de uma fonte (indice reverso), ancoras quebradas (indice de brokenness), arestas por tipo, nos existentes (indice de nos), conjuntos coesos por fragmentacao (Principio 19). Varrer pastas para descobrir o que ler e anti-padrao operacional — gera leitura de arquivos irrelevantes, queima tokens, perde arestas semanticas. Snapshot defasado = pausar e reconstruir. Cada artefato gravado declara identificador da execucao do snapshot consultado para auditoria. Pontos de entrada do plugin (Principio 16 reflexivo): este briefing-mestre + playbook + indice de capacidades funcionam como grafo conceitual do proprio plugin.

**Adendo v1.8.0+ ao Principio 16 — pasta `core/` como verdade empirica complementar.** O Brain (`{slug}-brain/`) e a **verdade documental canonica** (narrativa); a pasta `{repo-root}/core/` (fora do Brain, irma de `{slug}-brain/` e `{slug}-app/`) e a **verdade empirica complementar** — mockups de codigo, relatorios tecnicos de validacao empirica, decision logs, JSONs de saida reais. Criacao em `core/{tema}/*.md` e deliberadamente livre (sem agente dedicado obrigatorio; operador conversa com chat e pede arquivos sob demanda). Artefatos `core/` carregam **header canonico** (`schemas/core/core-artifact-schema.md`) injetado automaticamente pelo hook `brain_reverse_link_hook.py` na primeira edicao, com timestamps + versao do briefing alinhada. Quando o briefing aponta para `core/` via `/canonize` (v1.13.0+, renomeado em v1.15.0; alias canonico de `/ingest --from-core`), materializa-se edge `empirical_anchor` no grafo (namespace `core:` no node_index — `schemas/_graph/edge-schema.md#namespace-de-node_id-core-v180`); back-link bidirecional vive em `pointed_from_anchors[]` no header do artefato `core/`. Radar (`/radar`) detecta drift entre `briefing.version` corrente e `core_artifact.briefing_version_at_last_update` via `_graph/index.yaml#core_drift_index[]` — finding `core_drift` com severidade `info/medium/high/critical`, alertando disparidade sem bloquear avanco. **Doutrina canonica de divergencia:** durante a modelagem, divergencias entre briefing e `core/` sao resolvidas pelos artefatos do `core/` como **fonte da verdade empirica** — briefing carrega narrativa, `core/` carrega lastro operacional validado. **Carve-out `non_binding_upstream`:** os substratos marcados `non_binding_upstream: true` em `_core/CORE_FOLDER_PROTOCOL.md` (architecture-vision, solution-design, component-orchestration e as rodadas de tribunal/completeness-audit) invertem essa precedência — eles ALIMENTAM a modelagem como insumo pré-gate, mas o ADR/gate/lente a jusante prevalece sobre o `core/` quando divergem (são decupagem e visão que a modelagem MODELA, não verdade que ela obedece). Os gates (Architecture, Stack) permanecem os pontos de congelamento; esses substratos não os vinculam. Detalhes em `_core/CORE_FOLDER_PROTOCOL.md`.

**Adendo v1.13.0+ ao Principio 16 — vocabulario canonico do Empirical (renomeado de Empirico em v1.15.0).** A criacao livre de artefatos `core/` continua valendo, mas o plugin agora oferece **comandos canonicos** que sistematizam o pedido do operador sem forcar template rigido: `/empirical {descricao narrativa}` interpreta a descricao, detecta arquetipo entre 13 canonicos (A-M cobrindo Raspagem, Browser/Playwright, API/MCP, Processamento, UX, AI/LLM, Infra/Cloud, Pagamentos, Mensageria, Auth, Realtime, Geracao de conteudo, Freeform), detecta nome canonico de engine no briefing se ja existir, propoe estrutura recomendada com human-gate explicito antes de criar arquivos. Estado inicial: **pre-canonical** (`pointed_from_briefing: false`). Operador itera livremente — quando validar, roda `/canonize {tema}` para apontar no briefing (alias intuitivo de `/ingest --from-core`). Inclui **renomeacao on-canonization** quando engine canonical declarada no briefing diverge do nome atual da pasta (`git mv` com preservacao de historia + atualizacao de headers + atualizacao do grafo). Aviso de tempo opcional (> 14 dias em pre-canonical), silenciavel via `silence_canonization_alert: true` ou extensivel via `canonization_alert_extended_until` no header. Comandos canonicos exclusivos em ingles conforme Convencao de Idioma do Plugin (Nivel 1) — aliases em portugues `/empirico` e `/canonizar` foram introduzidos em v1.15.0 como stubs de transicao e **removidos em v1.18.0**. Detalhes em `_core/EMPIRICAL_PROTOCOL.md` + `schemas/core/empirical-archetype-schema.md`.

**17. Substrato divisivel ate limite operacional.** Nenhum substrato do Brain pode estourar o limite duro da ferramenta de leitura. Quando aproxima, o substrato e **dividido pelos eixos canonicos** declarados no esquema correspondente: por cliente, por aplicacao, por fase, ou por partes livres quando os anteriores nao se aplicam. Aplicacao reflexiva: arquivos do plugin que estouram o limite sao divididos seguindo o mesmo principio. Substrato monolitico que estoura limite e bug — bloqueia revisores via achado especifico.

**18. Particao cirurgica por aplicacao e cliente, em trunk e branches.** Lentes per-aplicacao e per-cliente seguem eixo hierarquico fixo `aplicacoes/{backend|frontend|services}/{services|clients}/{discriminador}.md` em trunk e em branches. Lentes cross-aplicacao permanecem em arquivo unico. Branches escrevem APENAS nas aplicacoes declaradas em escopo do manifesto; toque fora caracteriza drift de escopo de aplicacao. Branch e una — pasta da branch cobre toda a evolucao, particionada internamente por aplicacao na modelagem e especificacao, amarrada por um unico briefing de branch + manifesto + uma unica branch git na pasta da aplicacao. Mistura de eixos caracteriza violacao de particao com severidade critica.

**19. Gramatica de fragmentacao coesa.** Todo substrato dividido (Principio 17 ou 18) obedece gramatica estrita: arquivo-indice + partes em pasta dedicada. Cada parte tem cabecalho contratual: parent, eixo de divisao, discriminador, lista de irmaos do conjunto coeso obrigatorio, contrato de leitura. Cada parte abre com banner visivel em texto livre alertando que e fragmento e listando o conjunto coeso. Arestas materializadas: `derivado de` (parte → indice), `irmao de` (parte ↔ parte do mesmo split). Consulta canonica retorna conjunto coeso completo. Achado `leitura parcial de substrato` (severidade critica, bloqueante) em revisores quando agente le fragmento sem ler conjunto coeso.

## Estrutura de Workspace e Projeto

Cada projeto opera em duas pastas irmas dentro do workspace do usuario: `{slug}-app/` (codigo executavel, particionado em frontend e backend) e `{slug}-brain/` (fonte da verdade documental — briefing, modelagens, gates, especificacao, evolucao, mapas, logs).

A pasta da aplicacao tem dois ramos canonicos:
- **`frontend/`** com clientes do produto (web, mobile, extensao, desktop), cada um podendo carregar Storybook proprio quando a stack contempla.
- **`backend/`** com servicos do produto.

A pasta do Brain centraliza briefing, modelagens (organizadas em ondas), gates, revisoes, especificacao, evolucao, roadmap, logs operacionais e mapa de arquitetura.

Um arquivo de **metadados** na raiz do Brain mantem o lastro do projeto: identificadores, repositorios remotos das pastas irmas, autoria humana de commits, **track ativa corrente** (trunk ou branch), progresso por track, locales de produto. Esse metadado e consultado por todas as capacidades antes de operar.

## Convencoes de Idioma

A convencao de idioma opera em **tres niveis distintos**. Cada nivel tem regra propria — confundir niveis e anti-padrao.

**Nível 1 — Arquivos do plugin (operacional, técnico).** Conteúdo do plugin (capacidades, esquemas, templates, mapas, briefings, guias, changelog, manifesto). Prosa operacional em **português brasileiro com ortografia completa — acentos e diacríticos preservados** (UTF-8 é a convenção canônica do plugin desde v1.61.0); termos técnicos em inglês (nomes de pastas, fases, capacidades, esquemas, identificadores, taxonomia de padrões). Camada estável — não muda por idioma do projeto.

**Nível 2 — Artefatos do Brain do projeto.** Briefing, modelagens das lentes, decisões arquiteturais, especificações, planos, tarefas, logs, mapas. Prosa operacional em **português brasileiro (ou o idioma do operador) com acentuação completa**, como no Nível 1; termos técnicos em inglês permanecem. Quando o operador opera em outro idioma, o conteúdo do Brain segue o idioma e a ortografia corretos dele.

**Nível 3 — Conteúdo destinado ao produto final.** Copy de páginas, microcopy, mensagens de sistema do produto, prompts de agentes-do-produto (quando o projeto é um produto agêntico), traduções i18n, conteúdo CMS, glossários voltados ao usuário final. Texto produzido **no idioma e ortografia corretos do locale-alvo**, com acentos, diacríticos, caracteres especiais e convenções ortográficas completas. Pseudo-código "sem acento" é proibido aqui — a precisão ortográfica é contrato com o usuário final do produto.

**Sem travessão em conteúdo product-facing (v1.63.0+).** O travessão (em-dash, caractere `—`, U+2014) não é usado em nenhum conteúdo Nível 3 gerado: copy, microcopy, mensagens de sistema, e-mails transacionais, notificações, mensagens de erro, prompts expostos ao usuário, i18n e CMS. É um marcador estilístico associado a texto gerado por IA; no lugar dele, usar vírgula, parênteses, dois-pontos, ponto final, ou reescrever a frase. Não confundir com o hífen (`-`) de palavras compostas nem com a meia-risca de intervalos, que permanecem válidos. A regra vale para a saída Nível 3 independentemente da cadeia autora (content-writing-protocol OU a cadeia on-page phrasebook -> wireframe -> art-direction -> impl-frontend).

**Sem emoji em conteúdo product-facing por padrão (v1.64.0+).** Conteúdo Nível 3 gerado não usa emoji por padrão: copy, microcopy, mensagens de sistema, e-mails transacionais, notificações, mensagens de erro, prompts expostos ao usuário, i18n e CMS. Como o travessão, emoji é um marcador frequente de texto gerado por IA e informal demais para a maioria dos contextos transacionais e institucionais. **Exceção sobreponível pela marca:** quando `core/product-defense/` (voz e léxico) ou o brand book sancionam explicitamente emoji como escolha deliberada de voz, o uso é permitido dentro do escopo sancionado — a autoridade da voz é do product-defense, não uma regra cega. Diferente do travessão (proibição absoluta, com substituto de pontuação), o emoji é **default-off com override de marca**.

**Reforço (v1.61.0+).** A prosa legada sem acentos que ainda exista nos arquivos do plugin é resíduo histórico (a antiga "compatibilidade ASCII") e não governa a saída dos agentes: todo texto novo é UTF-8 com a ortografia correta do idioma/locale-alvo. A única exceção ASCII é a higiene de identificadores — slugs, âncoras, nomes de arquivo e literais de eixo do DAG, que alimentam os hashes de edge do grafo.

**Configuracao canonica.** Idioma principal e locales suportados ficam em campo dedicado do metadado do projeto — capturados na inicializacao, propagados como pre-decididos para os eixos de decisao das lentes de Experiencia e Conteudo, e consumidos pelos geradores de mapa de cada cliente/servico (que incluem instrucao explicita de idioma na pasta correspondente).
