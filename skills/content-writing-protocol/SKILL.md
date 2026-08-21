---
name: content-writing-protocol
description: Protocolo canonico de AUTORIA de conteudo escrito na implementacao — a ponte entre a substancia ja materializada (phrasebook do product-defense, lexico multilingue, hierarquia de mensagem, voz de marca, lentes de governance/privacy/support, spec do _harness.md) e o TEXTO REAL que o produto exige. Taxonomia ABERTA (v1.54.0+) — conteudo escrito e qualquer artefato cujo valor primario e o texto lido por um humano ou por um modelo — organizada em 6 familias: F1 transacional/UX (e-mails, push, mensagens de erro, onboarding), F2 model-facing (system prompts, tool descriptions, prompts de guardrail estocastico, rubricas de judge, itens de golden, prompts de simulador), F3 schema-como-conteudo (descricoes de campo de structured output/JSON Schema/OpenAPI, textos de erro de API), F4 legal/institucional (termos, privacidade, consent — human-gate obrigatorio), F5 suporte/ajuda (macros, help center, release notes), F6 projeto-especifico (catch-all). Inclui a DECUPAGEM (como enumerar as pecas de conteudo de um escopo). Diferente da cadeia on-page (que ja tem dono: phrasebook -> wireframe -> art-direction -> impl-frontend), este protocolo cobre tudo que ela nao alcanca. Consumido por impl-executor/impl-backend/impl-frontend/impl-eval-executor (autoria), lens-29-content (inventario), sdd-slice (content_profile) e impl-reviewer (fidelidade). Nivel 3 de ortografia + chaves de i18n quando aplicavel.
non_user_invocable: true
protocol_skill_role: internal_canonical_reference
---

# Content Writing Protocol — Autoria de Conteudo na Implementacao

## Proposito e fronteira

Ate v1.52.0, a cadeia de autoria de conteudo era completa SO para copy on-page: `core/product-defense/02-copy-foundations.md` (phrasebook) -> wireframes (texto real) -> art-direction ("texto final" por element key) -> `impl-frontend` entrega -> executor usa verbatim, guardada por `art_direction_fidelity_gap`. **Essa cadeia fica INTOCADA.** Este protocolo cobre o que ela NAO alcanca — todo o resto do conteudo escrito que o produto exige, incluindo o que nenhum agente autorava.

Consumido por `impl-executor` (rota de conteudo escrito, §1.7), `impl-backend` (conteudo produzido no servidor), `impl-frontend` (pacote de substancia), `impl-eval-executor` (o texto de goldens/rubricas/simuladores) para AUTORAR; por `lens-29-content` (inventario 360) e `sdd-slice` (content_profile) para ENUMERAR; e por `impl-reviewer` (`content_fidelity_gap`) para verificar. A substancia NUNCA e inventada — vem sempre das fontes canonizadas.

## Taxonomia aberta (v1.54.0+)

**Conteudo escrito e QUALQUER artefato cujo valor primario e o TEXTO** — lido por um humano (**human-facing**) ou lido por um modelo (**model-facing**). As duas audiencias tem exigencias diferentes: o texto human-facing responde a voz, tom e espaco negativo da marca; o texto model-facing responde a precisao semantica, cobertura e ausencia de ambiguidade (a "voz" importa so quando o modelo esta produzindo conteudo para o usuario). Ambos sao conteudo; ambos tem autor.

As familias F1-F6 abaixo organizam o territorio conhecido, mas **NAO sao lista fechada**. Um produto pode demandar conteudo escrito que nenhuma familia previa antecipa — um schema de dominio cujo valor esta nas descricoes, uma taxonomia editorial, um corpus de exemplos, um texto normativo especifico do setor. Esse conteudo entra pela **F6 (projeto-especifico)** e recebe o mesmo tratamento: identificar a substancia, atribuir o autor da voz, human-gate quando o dominio e sensivel.

> **Regra canonica:** se o valor do artefato esta no texto, ele tem autor e tem protocolo. Nao existe conteudo escrito orfao — existe conteudo escrito ainda nao decupado.

## Mapa de fontes de substancia (o que ler, graph-first)

Toda autoria ancora na substancia ja materializada. Resolver via grafo (`node_index` + `pointed_from_briefing: true`), nunca varrendo `core/`:

- **`core/product-defense/02-copy-foundations.md`** — o phrasebook = **copy candidata** (Nivel 3, locale primario): one-liners, value props por persona, vocabulario de CTA, palavras/claims PROIBIDOS. E a fonte primaria da copy do produto.
- **`core/product-defense/01-defense-core.md`** — a **hierarquia de mensagem** (one-liner + elevator + narrativas por audiencia), as **restricoes de tom**, e o **espaco negativo** (o que o produto NUNCA afirma). Todo conteudo respeita o espaco negativo — claim fora dele e proibido.
- **`core/product-defense/lexicon/{locale}.md`** — o lexico canonico multilingue em 3 classes: `brandable_never_translate`, `translate_canonical`, `adapt_per_locale`. Todo termo de marca segue sua classe.
- **`core/brand/01-brand-universe.md`** — a voz e a personalidade da marca (quando canonizada).
- **`core/art-direction/`** — a personalidade de escrita por pagina (quando canonizada) — a mesma voz que a art-direction vestiu na copy on-page governa o tom dos demais conteudos.
- **`core/harness/agents/{id}/_harness.md`** — a spec das diretrizes do agente-do-produto (fonte da transcricao do system prompt, F2).
- **`modeling/wave-1/lens-20-governance.md` + `modeling/wave-1/lens-28-privacy.md`** — as politicas, bases legais, consentimento e retencao modelados (fonte do rascunho legal, F4).
- **`modeling/wave-8/lens-30-support.md`** — as macros de resposta versionadas e a base de conhecimento modeladas (fonte de F5).
- **`modeling/wave-4/lens-12-integrations.md` + `sdd/contracts/`** — os contratos que definem campos e codigos de erro (fonte da redacao F3).

Sem `core/product-defense/` canonizado: escrever a partir do briefing + brand com **ack do operador** (degradacao documentada, nao bloqueio) — nunca inventar mensagem nova.

## Autoria por familia (v1.54.0+)

### F1 — Transacional / UX (`transactional_ux`, human-facing)

**E-mails transacionais.** Estrutura: subject (curto, orientado a acao), preview text, corpo (ancorado a jornada que o disparou — confirmacao, recuperacao de senha, recibo, convite), CTA (rotulo real). Voz do phrasebook; claims dentro do espaco negativo; Nivel 3 no locale. O que o e-mail AFIRMA vem do product-defense; a forma se adapta ao canal.

**Push / notificacoes.** Texto curto, uma acao clara, voz consistente. Respeita a hierarquia de mensagem (nao promete o que o espaco negativo proibe).

**Mensagens de erro + empty states.** A art-direction dirige o ESTADO (skeleton/loading/error como regiao visual); **este protocolo autora o TEXTO**: util, orientado a proxima acao, voz-consistente, NUNCA erro tecnico cru ("500 Internal Server Error" nao e mensagem de usuario). O empty state diz o que fazer, nao so que esta vazio.

**Onboarding.** Quando ha page doc de art-direction, a copy segue a cadeia on-page. Quando NAO ha (fluxo de onboarding nao modelado como pagina), autorar aqui a partir do phrasebook + jornada de primeira sessao.

### F2 — Model-facing do harness (`model_facing`)

> **Fronteira de ownership (inegociavel):** F2 NAO muda o dono de nada. A **estrutura e a execucao** de golden datasets, rubricas, judges e user simulators continuam do `impl-eval-executor` e da taxonomia EDD (`agent-evaluation-protocol`); a decisao de TER um guardrail e das Lentes 16/21. Este protocolo governa **a qualidade e a fidelidade do TEXTO** dessas pecas — porque o texto delas e load-bearing: uma rubrica com ancoras de nota ambiguas produz avaliacao ruidosa, e um prompt de classificador mal escrito julga a coisa errada.

**Transcricao de system prompt (agentes-do-produto).** O `core/harness/agents/{id}/_harness.md` contem, por doutrina de briefing/modelagem, apenas **diretrizes ricas do que o system prompt deve cobrir — NAO o texto na integra**. Esta e a fronteira canonica upstream e ela permanece intocada. **Na implementacao**, o texto real do prompt e a **materializacao DA spec** — nao uma mudanca da doutrina. Ao transcrever:

- cobrir TODAS as diretrizes do `_harness.md` (identidade, contexto, skills/tools, protocolos, comunicacao, permissao, controle, observabilidade) — nenhuma diretriz fica de fora;
- respeitar a postura de raciocinio declarada (`reasoning_control`): quando `cot_explicit_native_off` (default forte), **construir os passos de Chain-of-Thought explicito NO proprio prompt** — passos de raciocinio nomeados e observaveis — em vez de delegar ao reasoning nativo do modelo (caixa-preta);
- materializar os guardrails declarados como instrucoes explicitas no prompt (o que fazer, o que recusar, quando escalar);
- versionar o prompt conforme o eixo `System prompt artefato` da Lente 21 (arquivo versionado / + testes contra evals / + revisao+rollout+ownership) — os evals do `impl-eval-executor` rodam CONTRA este texto, entao ele precisa existir e ser versionado.

**Descricoes de tools/skills (do produto).** A descricao de uma tool e **load-bearing para a precisao do tool-calling** (doutrina do `harness-production-protocol` parte 02) — um agente escolhe a ferramenta certa pela qualidade da descricao. Escrever: verbo-primeiro, sem ambiguidade, com docs de cada parametro (tipo, obrigatoriedade, formato) e uma linha de **quando usar / quando NAO usar**. A descricao e para o modelo consumir, nao para humano — precisa, nao literaria.

**Prompts de guardrails estocasticos / classificadores.** O `harness-production-protocol` parte 04 distingue guardrail **deterministico** (regex, codigo — testado como codigo) do **nao-deterministico** (LLM classificador ou modelo treinado que julga pela **semantica**). O guardrail nao-deterministico tem um TEXTO — o prompt do classificador — e esse texto define o que ele julga. Escrever: a categoria a detectar em termos operacionais (o que conta como violacao, o que explicitamente NAO conta), exemplos de fronteira nos dois lados, a saida esperada (rotulo + confianca, formato estrito), e a postura sob duvida (default seguro declarado). A decisao de TER o guardrail e o nivel (P0/P1/P2) vem das Lentes 16/21 — este passo materializa o texto, nao a decisao.

**Rubricas / judge prompts.** As **ancoras de nota** sao o coracao da rubrica: cada nivel (o que conta como 1, 5, 10) precisa ser semanticamente preciso e **mutuamente exclusivo** — dois niveis que descrevem a mesma coisa produzem juiz incoerente. Quando o judge avalia conteudo voltado ao usuario, os criterios refletem a voz e o espaco negativo do product-defense canonizado (o juiz nao pode premiar o que a marca proibe). O `chain_of_thought_template` e texto instrucional: passos nomeados, nao prosa vaga.

**Itens de golden dataset.** O texto dos itens (input realista, expected_output, casos adversariais) usa o **vocabulario ubiquo do dominio** — golden escrito em vocabulario generico nao testa o produto. Quando o item simula conteudo voltado ao usuario, a voz e o espaco negativo se aplicam. Os casos adversariais sao escritos para falhar de verdade (prompt injection, jailbreak, entrada maliciosa realista), nao como decoracao.

**Prompts de user simulator.** O `system_prompt_for_simulator` descreve uma **persona com vocabulario do dominio**: como ela fala, o que ela sabe e nao sabe, o que ela tenta fazer. Simulador que fala como manual tecnico nao simula usuario.

### F3 — Schema-como-conteudo (`schema_as_content`)

Projetos schema-first (e todo projeto agentico) carregam texto load-bearing dentro dos proprios schemas: as **descricoes de campos** de structured output, JSON Schema, OpenAPI ou equivalente. **A descricao de um campo e para o modelo (ou para o consumidor do contrato) o que a tool description e para o tool-calling** — estende a mesma doutrina: verbo-primeiro onde couber, sem ambiguidade, formato e obrigatoriedade explicitos, unidade/dominio declarados quando aplicavel, exemplo quando o formato e nao-obvio. Campo com descricao vaga produz preenchimento errado — no modelo e no humano.

O mesmo vale para os **textos de codigos de erro de API**: a mensagem que acompanha um erro de contrato e conteudo (o consumidor a le), e segue a mesma regra das mensagens de erro F1 quando chega ao usuario final.

> **Fronteira com o `api-contract-protocol`:** a **mecanica** do contrato (consumer-driven contract testing, mock-from-spec, sandbox parity, versionamento e expand-contract) e de la — `contract_fidelity_gap`. A **redacao** das descricoes e dos textos de erro e daqui — `content_fidelity_gap`. Um contrato pode estar mecanicamente perfeito e textualmente inutil.

### F4 — Legal / institucional (`legal_institutional`, human-facing sensivel)

Termos de uso, politica de privacidade, consent copy, avisos regulatorios. O **rascunho** ancora nas Lentes 20 (governance — politicas regulatorias, retencao, direitos do titular) e 28 (privacy — bases legais, consentimento granular, DPIA, RTBF/DSAR) **ja modeladas** — nunca em invencao. O texto reflete o que o produto de fato faz, conforme modelado.

> **Human-gate obrigatorio (P1).** TODO texto legal exige **aprovacao humana explicita** antes de entrar no produto, acompanhada de **disclaimer explicito de que o rascunho NAO e aconselhamento juridico e exige revisao juridica humana**. O plugin **rascunha, nunca publica**. Mesma postura da doutrina de `tax_inputs` (v1.53.0): territorio onde a autoridade e do operador, e o plugin fornece substrato, nunca a decisao.

A pagina legal existe no inventario de wireframes (`page_kind: legal`) — o wireframe declara que a pagina existe e nao inventa copy; o **TEXTO** dela nasce aqui, sob este gate. Quando o eixo `Legal & institutional content authorship` da Lente 29 decidir "operador fornece texto pronto", este protocolo nao autora — apenas integra o texto fornecido (respeitando chaves de i18n e Nivel 3).

### F5 — Suporte / ajuda (`support_help`, human-facing)

Macros de resposta versionadas, artigos de help center/FAQ, release notes voltadas ao usuario. Applicability-gated: so existe quando o produto demanda (a Lente 30 modela a operacao de suporte; a Lente 25 modela a cadencia de release). A substancia vem da modelagem correspondente + phrasebook; a voz e a mesma do produto — uma macro de suporte que soa como outra empresa quebra a experiencia. Release note diz o que mudou para o usuario, nao o que mudou no codigo.

### F6 — Projeto-especifico (`project_specific`, catch-all)

Conteudo escrito que o produto demanda e nao cabe em F1-F5. E o caso normal, nao a excecao: cada produto tem o seu. Regra de 3 passos:

1. **Identificar a substancia** — de onde este texto tira o que afirma? Resolver graph-first (briefing, lente que modela o territorio, `core/{tema}/` canonizado, contrato). Sem fonte identificavel, parar e devolver a lacuna a fase competente (P3) — nao inventar.
2. **Atribuir o autor da voz** — human-facing herda a voz da marca/product-defense; model-facing herda a doutrina de precisao de F2/F3.
3. **Human-gate se o dominio e sensivel** — legal, financeiro, medico, regulatorio, ou qualquer texto cuja afirmacao errada gera dano: aprovacao humana explicita + disclaimer, no molde de F4.

## Rota-0 — quando `core/content/` cobre a peca (v1.149.0+)

**Uma rota nova A FRENTE das que ja existem, nunca uma substituicao.** Tudo abaixo permanece valido; o que muda e a ordem de consulta.

Quando `core/content/` esta canonizado e o inventario (`00-inventory.md`) cobre a peca que a task materializa, a implementacao **MATERIALIZA** em vez de **AUTORAR**:

1. **Ler a peca** em `core/content/{grupo}/{peca}.md` — o texto real, na voz, em Nivel 3.
2. **Adaptar a plataforma**, nao a mensagem: comprimento que o canal impoe, chave de i18n, interpolacao de variavel, marcacao do meio (assunto de e-mail, corpo de notificacao, atributo de metadados).
3. **Externalizar** em chave de i18n quando o produto e multi-locale ou planeja se-lo (o `i18n_key_prefix` do corpus ja o antecipa).
4. **Divergiu?** Quando um requisito que so apareceu no impl-time obriga a mudar **o que o texto AFIRMA** — nao a forma —, a mudanca **volta ao `core/`** pela rota de evolucao. O `core_drift_index` ja detecta a divergencia entre o artefato canonizado e o materializado.

> **A regra que impede o corpus de apodrecer:** o `core/` e a **fonte**; o codigo e a **materializacao**. Quando divergem, quem se ajusta e o `core/` — e o ajuste e feito, nao adiado. *Um corpus que diverge do produto por tres releases deixa de ser consultado, e um corpus nao consultado e pior que nenhum, porque parece cobertura.*

**A fronteira que a rota-0 NAO cruza: F2 e F3.** Prompt de sistema, descricao de tool, prompt de guardrail, rubrica de judge, item de golden e descricao de campo de schema **continuam sendo autorados aqui**, na implementacao. Eles sao **model-facing** — nao carregam voz de marca, e dependem de decisoes que so existem no impl-time (as tools, os guardrails, a postura de raciocinio, o contrato). Escreve-los no corpus seria escrever contra um contrato que ainda nao existe.

**Sem `core/content/` canonizado:** nada muda — a autoria segue as rotas abaixo, exatamente como antes.

## Decupagem de conteudo (v1.54.0+)

Antes de escrever qualquer coisa, **enumerar**. Dado um escopo (uma fatia ou uma task):

1. **Varrer as superficies tocadas cruzando com as familias F1-F6.** Para cada superficie que o escopo materializa, perguntar: ha texto aqui cujo valor e o proprio texto? Uma tela tem erros e empty states; um endpoint tem codigos de erro e descricoes de campo; um agente tem prompt, tools e guardrails; um fluxo tem e-mails; uma pagina legal tem termos.
2. **Para cada peca, nomear:** superficie, familia, **fonte de substancia** (graph-first) e **dono de autoria** (`impl-executor` | `impl-backend` | `impl-frontend` | `impl-eval-executor`).
3. **Marcar sensibilidade** — `legal_requires_human_gate` para F4 e para qualquer F6 de dominio sensivel; `normal` para o resto.
4. **O output e lista verificavel.** Peca enumerada sem autoria materializada = `content_fidelity_gap / coverage` (impl-reviewer §3.13).

**(v1.149.0+) Quando `core/content/00-inventory.md` esta canonizado, ELE e a decupagem de primeira ordem** — consumir, nao refazer. Ele passou por human-gate e ja nomeia superficie, familia, fonte de substancia, dono e sensibilidade por peca. O `content_profile` da fatia continua sendo o recorte **daquela fatia** sobre esse universo.

**Quando a fatia carrega `content_profile` (slice-spec §14), ele E a decupagem** — consumir, nao refazer. Quando a task carrega `content_task_details`, ele delimita o escopo da task. Sem profile (specs anteriores a v1.54.0 ou fatia que o `sdd-slice` nao cobriu), decupar aqui por deteccao de superficie. Upstream, quando o eixo `Content surface inventory 360` da Lente 29 decidir inventariar, o `content_surface_inventory` aprovado ja enumerou o universo — o profile lifta dele.

## Nivel 3 de ortografia + chaves de i18n

- **Nivel 3.** Todo conteudo voltado ao usuario final e escrito na **ortografia completa do locale-alvo** (acentos, diacriticos, convencoes) — a regra de Idioma Nivel 3 do plugin. "Preocupacao" sem acento em pt-BR e bug; escrever "Preocupação".
- **Sem travessão.** Nenhum conteúdo Nível 3 gerado usa o em-dash (o caractere U+2014); ver a convenção de Idioma Nível 3 do plugin. No lugar dele, usar vírgula, parênteses, dois-pontos, ou reescrever a frase. O hífen `-` de compostos e a meia-risca de intervalos permanecem válidos.
- **Sem emoji por padrão (v1.64.0+).** Conteúdo Nível 3 gerado não usa emoji por padrão (tell de IA + informal para transacional/institucional); ver a convenção de Idioma Nível 3 do plugin. **Override de marca:** quando `core/product-defense/` (voz/léxico) ou o brand book sancionam emoji como escolha deliberada de voz, é permitido no escopo sancionado. Diferente do travessão (absoluto), emoji é default-off com override.
- **Chaves de i18n (cross Lente 29 / Tema i18n).** Quando o produto e multi-locale hoje (`len(supported) > 1`) OU planeja locales futuros (`expansion_strategy == i18n_via_branches`), o conteudo **nasce ja externalizado** — em chave de i18n + token no arquivo do locale primario, nunca concatenado no codigo. Assim a futura branch `i18n-*` apenas traduz. O finding `i18n_externalization_gap` (impl-reviewer) cobra a violacao. Para plataformas nativas, a chave vive no resource system nativo (`.strings`/stringsdict, resource values/quantity strings, resource bundles — eixo Native-platform localization da Lente 29).
- **Excecao model-facing.** Prompts, rubricas e descricoes de schema/tool consumidos pelo modelo nao sao conteudo de locale — seguem o idioma operacional do sistema, nao entram no catalogo de traducao (salvo quando o produto expoe esse texto ao usuario).

## Fidelidade (o que o impl-reviewer cobra)

- **(v1.149.0+) Rota-0 respeitada** — peca coberta por `core/content/` canonizado e **materializada**, nao reescrita do zero. Texto de produto que diverge do corpus **sem ripple de volta** e `content_fidelity_gap / corpus_divergence`.
- **Substancia nunca inventada** — vem do phrasebook/defense (ou da lente/contrato que modela o territorio, em F3-F6); conteudo que afirma algo fora do espaco negativo e quebra.
- **Classes do lexico respeitadas** — termo `brandable` nunca traduzido; `translate_canonical` na forma canonica; `adapt_per_locale` adaptado.
- **Restricoes de tom respeitadas** — a voz do product-defense/brand governa o conteudo human-facing.
- **Ortografia Nivel 3** no locale.
- **Prompt cobre todas as diretrizes** do `_harness.md` + respeita a postura de raciocinio.
- **Tool descriptions e descricoes de campo** seguem a doutrina (verbo-primeiro, parametros/formato, quando-usar) — F2/F3.
- **Cobertura da decupagem** — peca enumerada no `content_profile`/inventario sem autoria materializada = `content_fidelity_gap / coverage`.
- **Legal sob gate** — conteudo `legal_institutional` sem human-gate registrado ou sem disclaimer juridico = `content_fidelity_gap / legal_gate_missing` (severidade `critical` — P1).
- **Sem travessão** em conteúdo Nível 3: o em-dash (U+2014) no texto product-facing gera `content_fidelity_gap / em_dash_in_product_content`.
- **Sem emoji por padrão** em conteúdo Nível 3: emoji no texto product-facing gera `content_fidelity_gap / emoji_in_product_content`, **salvo** quando `core/product-defense/` (voz/léxico) ou o brand sancionam emoji explicitamente — nesse escopo o finding não dispara.

Consumidores: **`agents/briefing/content-writer.md` (v1.149.0+ — o corpus, e a rota-0 que ele cria)**, `agents/implementing/impl-executor.md` (rota de conteudo escrito §1.7 + decupagem por task), `agents/implementing/impl-backend.md` (conteudo de servidor: prompts, guardrails, descricoes de schema, erros de API, legal), `agents/implementing/impl-frontend.md` (pacote de substancia para tipos sem page doc), `agents/implementing/impl-eval-executor.md` (o TEXTO de goldens/rubricas/simuladores — F2), `agents/modeling/wave-5/lens-29-content.md` (inventario 360, passo 4.7), `agents/sdd/sdd-slice.md` (derivacao do `content_profile`, §4.4), `agents/implementing/impl-reviewer.md` (`content_fidelity_gap` §3.13).
