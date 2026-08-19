---
name: compliance-domains
description: "Skill protocolar canonica (v1.68.0+) dos 12 Compliance Domains + 3 frameworks transversais que estruturam a postura regulatoria de um projeto na altitude do briefing. Consumida por briefing-compliance, lens-20-governance (lar de modelagem da conformidade), lens-28-privacy, lens-16-risks, lens-03-data, lens-26-analytics, lens-29-content, wave/spec-reviewers. NAO invocavel diretamente. Preserva: 12 dominios applicability-gated, escalas P0/P1/P2 + status declarado/foresight, doutrina obrigacao-x-mecanica-x-autoria, anti-padroes, foresight prompts, doutrina foresight-gap-nao-silenciado. Carrega a reversao formal da doutrina de folding de compliance (v1.45.0)."
non_user_invocable: true
protocol_skill_role: internal_canonical_reference
---

# Skill Protocolar — 12 Compliance Domains

**Tipo:** Skill protocolar interna, nao invocavel diretamente.
**Consumidores primarios:** `briefing-compliance` (agente de briefing da capacidade `/compliance`), `lens-20-governance` (lente de modelagem — Onda 1, o **lar de modelagem** da conformidade).
**Consumidores secundarios:** `lens-28-privacy`, `lens-16-risks`, `lens-03-data`, `lens-26-analytics`, `lens-29-content`, `wave-reviewer`, `spec-reviewer`, `briefing-foresight` (quando o foresight toca superficie regulatoria), `briefing-security` (o pre-gate S1 minera C1 daqui quando `core/compliance/` existe).
**Companheiras:** `skills/security-domains/SKILL.md` (Domain 11 — a mecanica de protecao que instancia parte destas obrigacoes), `skills/compliance-production-protocol/SKILL.md` (o *como de cumprir* em producao), `skills/data-vision-domains/SKILL.md` (as classes de dado sobre as quais a obrigacao incide), `skills/content-writing-protocol/SKILL.md` (familia F4 — a autoria do texto legal).

---

## 1. Filosofia canonica

A **postura regulatoria** de um projeto e a resposta a uma pergunta que nenhuma outra capacidade do pipeline responde inteira: *quais regimes incidem sobre este produto, que deveres concretos cada um cria, em que prazo, com que evidencia, e quem materializa cada dever.* E uma varredura — nao um checklist — sobre tudo que ja foi destilado antes: a visao de produto, a arquitetura, o harness, os planes, as classes de dado, a postura de entrega, a marca e as telas. A capacidade `/compliance` roda **apos `/devops` e antes de `/security`** na cadeia `/harness -> /system-planes -> /data-vision -> /devops -> /compliance -> /security`, exatamente porque precisa do sistema ja desenhado para dizer o que a lei exige dele — e porque a passada adversarial de seguranca que vem depois herda as jurisdicoes e regimes ja capturados aqui.

A postura canonica do agente que consome esta skill e a de um **senior regulatory & compliance strategist**: nao um advogado (esta skill **nao produz aconselhamento juridico** — produz o mapa de deveres que um juridico valida), nem um auditor que carimba conformidade, mas um estrategista que sabe onde a regulacao **morde o produto** e traduz cada mordida num requisito rastreavel com dono.

Por isso esta skill e, por construcao, uma **LENTE NAO-LIMITANTE**, com duas metades inseparaveis:

- **Catalogo-ancora** (Secoes 2-5): 12 Compliance Domains + 3 frameworks transversais + escalas + anti-padroes. Vocabulario canonico, exaustivo no que cobre — e explicitamente incompleto por design (o cenario regulatorio muda mais rapido que qualquer catalogo).
- **Foresight prompts** (Secao 7 + por-dominio): perguntas que **forcam o agente a sair do catalogo** e achar a obrigacao que e propria daquele produto, daquele setor, daquela combinacao de jurisdicoes e superficies.

Um catalogo sem foresight prompts vira compliance-teatro (carimbar LGPD e seguir a vida). Foresight sem catalogo vira paranoia regulatoria desfocada. A conformidade real vive nessa tensao: o que toda empresa sabe que precisa cumprir, e o que **so este produto** dispara por operar naquele setor, naquele locale, com aquele modelo de decisao automatizada.

### 1.1 Reversao formal da doutrina de folding de compliance (v1.45.0 -> v1.68.0)

A v1.45.0 registrou uma doutrina explicita de **folding**: nao existiria capacidade `/compliance`, porque compliance ja seria endereçado em tres camadas — a Lente 20 (lar de modelagem), o Domain 11 do `security-domains` (`privacy-compliance`, a sintese acionavel) e o `/strategic-map` "compliance map" (camada agnostica). O argumento era que uma quarta camada "materializaria as mesmas medidas num terceiro lugar do pipeline — pura superficie de drift, sem informacao nova".

**A v1.68.0 reverte formalmente essa doutrina.** A premissa que a sustentava — *sao as mesmas medidas* — estava errada, e o erro tinha tres consequencias concretas:

1. **A obrigacao e um territorio distinto da mecanica.** Um dominio de seguranca responde *como proteger PII*. Ele nunca responde *qual regime incide, que dever ele cria, qual o prazo legal, que evidencia o auditor vai pedir*. Sao objetos diferentes: um e controle tecnico, o outro e requisito externo imposto ao produto.
2. **A varredura ficava capada pelas heuristicas de seguranca.** Dobrado num dominio de `/security`, o escopo regulatorio herdava a aplicabilidade de seguranca — e regimes inteiros ficavam sem lar: acessibilidade legal, protecao do consumidor, obrigacao fiscal/nota fiscal, regimes setoriais de saude e financeiro, governanca de IA e decisao automatizada. Nenhum deles e uma medida de seguranca; todos sao deveres que o produto tem de cumprir.
3. **A modelagem recebia sintese, nao registro.** A Lente 20 recebia um documento de medidas de protecao, e precisava reconstruir por conta propria o mapa de regimes e o registro de obrigacoes que ela deveria estar *modelando contra frameworks*.

O folding **sobrevive como fronteira, nao como negacao**. A arquitetura pos-reversao e:

| Camada | Dono | Objeto |
|---|---|---|
| **`/compliance`** (esta skill) | `briefing-compliance` -> `core/compliance/` | **A OBRIGACAO** — o QUE cada regime exige deste produto, narrado, destrinchado e registrado com dono e evidencia exigida. Altitude do briefing. |
| **`/security` Domain 11 (re-escopado em v1.68.0)** | `briefing-security` -> `core/security/privacy-compliance.md` | **A MECANICA DE PROTECAO** — o COMO de proteger o dado pessoal: sanitizacao, isolamento, enforcement tecnico de consent, propagacao de apagamento, tamper-evidence. Quando `core/compliance/` existe, o Domain 11 **consome** `_regime-map.md` em vez de re-derivar regimes. |
| **`compliance-production-protocol`** | `impl-backend` / `impl-executor` | **O COMO DE CUMPRIR** em producao — o repertorio de engenharia que faz a obrigacao virar comportamento real do sistema. |
| **Lente 20 (Governance, Onda 1)** | modelagem | **O LAR DE MODELAGEM da conformidade** — mapeia controle -> requisito de framework, define RACI, cadencia de auditoria e como *provar* conformidade auditavelmente. Consome `core/compliance/` como fonte **primaria** e `core/security/` Domain 11 como **secundaria**. |
| **Lente 28 (Privacy, Onda 1)** | modelagem | Privacy by Design, DPIA, base legal modelada. Consome os dominios (2)(3) desta skill. |
| **`content-writing-protocol` familia F4** | implementacao | **A AUTORIA do texto legal** (termos, politica de privacidade, copy de consentimento) — human-gate obrigatorio. Esta skill declara que o texto e exigido; nunca o escreve. |
| **`/strategic-map` "compliance map"** | camada estrategica | Mapa de regulacoes por jurisdicao **reusavel entre verticais**, agnostico ao projeto. Preservado da doutrina original. |

**Regra de nao-duplicacao, valida em toda esta skill:** um dominio de compliance **declara o dever e nomeia o dono downstream**; ele nao materializa o controle, nao escreve o texto e nao modela o framework. Onde a fronteira for ambigua, o dominio referencia o dono explicitamente. O doc global `_obligation-register.md` fixa esse contrato — toda obrigacao carrega um **dono downstream** obrigatorio.

---

## 2. Os 12 Compliance Domains canonicos (applicability-gated)

Cada dominio carrega: **Funcao**, **Por que e dominio separado**, **Categorias de obrigacoes canonicas** (deveres fundamentais, denso e exaustivo), **Applicability heuristic** (quando aplica, por setor/jurisdicao/superficie detectada), **Anti-padroes canonicos**, **Foresight prompts** (perguntas que forcam descoberta de deveres proprios).

Convencao de aplicabilidade: dominios `(1)`-`(6)` sao **quase universais** (raramente `not_applicable` num produto digital que trata dado de pessoa); dominios `(7)`-`(12)` sao explicitamente **CONDICIONAIS** — so aplicam quando o setor, o modelo de negocio ou o compromisso de mercado os invoca.

**IDs canonicos dos 12 dominios** (vocabulario compartilhado por `/compliance enrich --domain=<id>`, pelo campo `domain_id` do `schemas/core/compliance-artifact-schema.md`, e como nome de arquivo `core/compliance/{id}.md`):

| # | Dominio | `domain_id` canonico |
|---|---------|----------------------|
| 1 | Regulatory Landscape & Jurisdictions | `regulatory-landscape-jurisdictions` |
| 2 | Privacy & Data Protection Regimes | `privacy-data-protection-regimes` |
| 3 | Cross-Border Transfer & Residency | `cross-border-transfer-residency` |
| 4 | Records, Evidence & Audit Trail | `records-evidence-audit-trail` |
| 5 | Third-Party Processors & DPA | `third-party-processors-dpa` |
| 6 | Accessibility & Inclusion | `accessibility-inclusion` |
| 7 | Consumer Protection & Commerce [CONDICIONAL] | `consumer-protection-commerce` |
| 8 | Sector: Financial & Payments [CONDICIONAL] | `sector-financial-payments` |
| 9 | Sector: Health [CONDICIONAL] | `sector-health` |
| 10 | AI Governance & Algorithmic Accountability [CONDICIONAL] | `ai-governance-algorithmic-accountability` |
| 11 | Tax, Fiscal & Invoicing [CONDICIONAL] | `tax-fiscal-invoicing` |
| 12 | Certifications & Attestations [CONDICIONAL] | `certifications-attestations` |

> Estes IDs sao **canonicos e nao-renomeaveis localmente** — renomear e drift. Projetos PODEM adicionar dominios proprios (catalogo non-limiting) com IDs novos quando um regime setorial nao previsto incide, mas os 12 acima sao preservados.

---

### 2.1 Domain (1) — Regulatory Landscape & Jurisdictions

**Funcao:** Estabelecer **onde** o produto opera juridicamente e **quais corpos normativos incidem** sobre ele — o mapa que torna todos os outros dominios respondiveis.

**Por que e dominio separado:** Todo dever regulatorio e condicional a uma jurisdicao e a um enquadramento. Sem esse mapa explicito, os demais dominios viram lista generica de boas praticas. E tambem o dominio que decide o **papel** do produto no regime (controlador vs operador/processador, fornecedor vs intermediario, plataforma vs vendedor) — papel errado inverte deveres inteiros.

**Categorias de obrigacoes canonicas:**
- **Jurisdicoes incidentes** — derivadas de `metadata.yaml#product_locales`, do publico-alvo real, da sede da operacao e de onde os dados repousam. Operar em locale nao e o mesmo que estar sujeito a lei do locale, e as duas coisas precisam ser distinguidas explicitamente.
- **Enquadramento de papel** — controlador / operador / co-controlador; fornecedor / intermediario / marketplace; prestador / plataforma. Cada papel carrega um conjunto proprio de deveres.
- **Regimes gerais aplicaveis** — leis gerais de dados (LGPD, GDPR, CCPA/CPRA, PIPL, APPI, PDPL...), marco civil / leis de internet, regras de comunicacao comercial.
- **Regimes setoriais disparados** — o que o setor de atuacao invoca (saude, financeiro, educacao, criancas, telecom, seguros) e o gatilho concreto que os dispara.
- **Horizonte regulatorio** — normas ja publicadas com vigencia futura, ou provaveis quando o produto crescer (mudanca de porte, entrada em novo mercado, adicao de modalidade de negocio).
- **Fonte da verdade e revalidacao** — cada regime declarado carrega a razao pela qual incide, para poder ser reavaliado quando o produto muda.

**Applicability heuristic:** aplica a **todo** projeto. E o dominio-raiz — os demais sao condicionais a ele. `not_applicable` nunca e resposta valida aqui.

**Anti-padroes canonicos:**
- **Jurisdicao presumida pelo idioma** — o produto fala portugues, logo "so LGPD". Mitigacao: derivar de publico real + locales + onde o dado repousa, nao do idioma da interface.
- **Papel nao declarado** — o produto nunca decide se e controlador ou operador, e herda deveres errados. Mitigacao: enquadramento explicito por fluxo de tratamento.
- **Regime setorial descoberto tarde** — a feature de saude/pagamento entra na modelagem e so no lancamento alguem percebe o regime. Mitigacao: gatilhos setoriais avaliados na altitude do briefing e reavaliados em cada evolucao.

**Foresight prompts:**
- Se este produto conquistar o mercado que ele mesmo declara querer, qual jurisdicao nova passa a incidir — e que dever ela traz que hoje nao existe?
- Em qual fluxo este produto e **operador** de dado de outra empresa (e nao controlador) — e os deveres desse papel estao mapeados?
- Que caracteristica do produto (publico, tipo de dado, modalidade de receita) dispararia um regime setorial que ninguem citou no briefing?

---

### 2.2 Domain (2) — Privacy & Data Protection Regimes

**Funcao:** Declarar os deveres que as leis gerais de protecao de dados impoem sobre cada tratamento de dado pessoal deste produto — base legal, transparencia, direitos do titular, minimizacao, prazos.

**Por que e dominio separado:** E o corpo de obrigacoes mais denso e mais universal, e o unico que estrutura o tratamento **por finalidade**: a mesma tabela de usuarios pode ser tratada sob bases legais diferentes conforme a finalidade, com deveres diferentes. Essa granularidade nao cabe dentro de nenhum outro dominio.

**Fronteira (v1.68.0):** este dominio declara **o dever** (qual base legal, que direito, em que prazo). A **mecanica de protecao** (sanitizacao, isolamento, enforcement tecnico) e do `security-domains` Domain 11 + Domain 1. A **modelagem** (Privacy by Design, DPIA) e da Lente 28. A **autoria** do aviso de privacidade e da familia F4 do `content-writing-protocol`.

**Categorias de obrigacoes canonicas:**
- **Base legal por finalidade** — cada finalidade de tratamento tem uma base declarada (consentimento, execucao de contrato, obrigacao legal, legitimo interesse, protecao ao credito, tutela da saude). Legitimo interesse exige teste de balanceamento registrado.
- **Consentimento quando exigido** — granular por finalidade, informado, livre, **revogavel com efeito real**, e demonstravel (o onus da prova e de quem trata). O dever e daqui; o enforcement tecnico e do security D11.
- **Transparencia** — aviso de privacidade acessivel, linguagem clara, momento certo (na coleta, nao depois); comunicacao de mudanca material.
- **Direitos do titular** — acesso, confirmacao, correcao, portabilidade em formato interoperavel, eliminacao, anonimizacao, oposicao, informacao sobre compartilhamento, revisao de decisao automatizada. Cada um com **prazo legal** por regime.
- **Minimizacao e finalidade** — coletar o necessario para a finalidade declarada; nao reaproveitar dado para finalidade incompativel sem nova base.
- **Categorias especiais / dado sensivel** — saude, biometria, genetico, origem racial, conviccao, orientacao, filiacao sindical: base legal mais restrita e tratamento reforcado.
- **Dado de criancas e adolescentes** — melhor interesse, consentimento de responsavel quando exigido, verificacao de idade proporcional.
- **Encarregado / DPO** — designacao e canal de contato publicado quando o regime exige.
- **Comunicacao de incidente ao titular e a autoridade** — o dever e o prazo; a mecanica de deteccao e do security D12.

**Applicability heuristic:** aplica a **qualquer** projeto que colete, receba ou infira dado de pessoa natural — o que inclui telemetria com identificador persistente. `not_applicable` apenas em ferramenta local sem qualquer dado de terceiro.

**Anti-padroes canonicos:**
- **Consentimento como base universal** — tudo declarado como consentimento, inclusive o que e execucao de contrato; a revogacao entao quebra o produto. Mitigacao: base legal por finalidade, consentimento so onde cabe.
- **Consentimento cosmetico** — registrado, nunca aplicado. Mitigacao: o dever de enforcement e declarado aqui e materializado pelo security D11 + `compliance-production-protocol` parte 01.
- **Direito do titular sem prazo nem dono** — o produto promete atender DSR mas ninguem sabe em quantos dias nem quem executa. Mitigacao: prazo por regime + dono downstream no registro de obrigacoes.
- **Finalidade elastica** — dado coletado para uma coisa vira treino de modelo, marketing ou venda a terceiro sem nova base. Mitigacao: matriz finalidade x base x dado, revisada em cada evolucao.

**Foresight prompts:**
- Qual finalidade de tratamento deste produto **nao tem base legal declarada** hoje — e qual seria ela?
- Se um titular revogar o consentimento agora, o que exatamente para de funcionar — e o produto sobrevive a isso, ou a base legal esta errada?
- Que dado este produto **infere** (perfil, score, preferencia, condicao) que a lei trata como pessoal ou sensivel, mesmo o usuario nunca tendo digitado?

---

### 2.3 Domain (3) — Cross-Border Transfer & Residency

**Funcao:** Declarar onde o dado pode legalmente repousar e transitar, e sob que salvaguarda uma transferencia internacional e licita.

**Por que e dominio separado:** Residency e transferencia sao deveres **geograficos** com salvaguardas contratuais proprias (clausulas-padrao, decisao de adequacao, normas corporativas globais) que nao se reduzem a controle de acesso. Em produto multi-locale, e o dominio que colide diretamente com decisoes de arquitetura e de plataforma ja tomadas.

**Categorias de obrigacoes canonicas:**
- **Requisito de residencia por jurisdicao** — onde o dado precisa repousar; quando o requisito e legal e quando e contratual (cliente B2B exigindo regiao).
- **Salvaguarda de transferencia** — clausulas contratuais padrao, decisao de adequacao, normas corporativas vinculantes, consentimento especifico; e a avaliacao de impacto da transferencia quando exigida.
- **Mapa real de repouso e transito** — o dado que "fica no Brasil" mas atravessa CDN, backup, ferramenta de suporte, provedor de e-mail, provedor de modelo. **Transferencia invisivel via terceiro e o vetor mais comum de nao-conformidade aqui.**
- **Processamento por provedor de IA** — enviar prompt/documento a um provedor de modelo e transferencia de dado; a jurisdicao do provedor, a retencao dele e o uso para treino sao deveres a declarar.
- **Localizacao de sub-processadores** — a cadeia inteira, nao so o fornecedor de primeiro nivel (cruza Domain 5).

**Applicability heuristic:** aplica sempre que houver mais de uma jurisdicao incidente (Domain 1), provedor de nuvem/SaaS/modelo fora do pais do titular, ou cliente que contrate regiao. Praticamente universal em produto digital moderno; `not_applicable` so quando toda a cadeia repousa numa unica jurisdicao — o que exige prova, nao presuncao.

**Anti-padroes canonicos:**
- **Residency declarada na regiao do banco apenas** — o banco esta na regiao certa, mas log, backup, fila, cache, indice de busca e ferramenta de suporte nao estao. Mitigacao: mapa de repouso cobrindo toda copia.
- **Transferencia invisivel via terceiro** — o SaaS de atendimento, o provedor de modelo ou o analytics exporta o dado para fora sem que nada no projeto declare isso. Mitigacao: inventario de fluxo de saida por fornecedor (cruza Domain 5).
- **Salvaguarda assumida** — presume-se que o contrato do fornecedor cobre a transferencia sem ninguem ter lido. Mitigacao: salvaguarda nomeada por fornecedor no registro.

**Foresight prompts:**
- Liste toda copia fisica de um dado pessoal deste produto (banco, replica, backup, cache, CDN, indice, warehouse, embedding, log, ferramenta de suporte) — **em que pais cada uma repousa**?
- Qual fornecedor recebe dado pessoal e o processa fora da jurisdicao do titular — e sob qual salvaguarda?
- O que exatamente e enviado ao provedor de modelo, e o contrato dele permite retencao ou treino sobre isso?

---

### 2.4 Domain (4) — Records, Evidence & Audit Trail

**Funcao:** Declarar o que o produto precisa **guardar como prova** de que cumpre suas obrigacoes, por quanto tempo, e em que forma um auditor ou uma autoridade aceitaria.

**Por que e dominio separado:** Cumprir e provar que cumpriu sao deveres distintos. A maioria dos regimes impoe **accountability**: o onus de demonstrar conformidade e de quem trata. Alem disso, este dominio carrega a tensao mais mal resolvida da area — o dever de **guardar** (retencao fiscal, contabil, trabalhista, de log) contra o dever de **apagar** (eliminacao, RTBF). Nenhum outro dominio arbitra essa colisao.

**Categorias de obrigacoes canonicas:**
- **Eventos regulados que exigem registro** — consentimento dado e revogado, direito do titular atendido, acesso a dado sensivel, decisao automatizada tomada, incidente detectado e comunicado, alteracao de politica.
- **Registro das operacoes de tratamento (ROPA)** — inventario vivo de quais dados, para que finalidade, por quanto tempo, com quem compartilhados, sob que base legal. Mantido a partir do sistema, nao a mao.
- **Retention schedule legal** — o que a lei **manda guardar** e por quanto (documento fiscal, registro de acesso, contrato, comunicacao) — e como isso convive com o dever de apagar.
- **Qualidade da evidencia** — integra, atribuivel, tempestiva, resistente a adulteracao. O REQUISITO e daqui; a mecanica de hash-chain/tamper-evidence e do `security-domains` Domain 12 + `security-production-protocol`.
- **Prontidao para auditoria** — o tempo e o esforco para produzir a prova quando ela for pedida; evidencia que so existe em teoria nao e evidencia.

**Applicability heuristic:** aplica a **qualquer** projeto sujeito a um regime com dever de accountability — na pratica, todo produto que trata dado pessoal ou emite documento fiscal. `not_applicable` e raro e exige justificativa forte.

**Anti-padroes canonicos:**
- **Evidencia = log operacional** — a trilha existe, mas e rotativa, mutavel e sem semantica regulatoria; nao prova nada. Mitigacao: eventos regulados como registro proprio, com retencao propria.
- **Colisao guardar-x-apagar nao arbitrada** — o RTBF apaga o que a lei fiscal manda guardar, ou a retencao fiscal preserva o que deveria ter sido eliminado. Mitigacao: matriz explicita de dado x dever de guarda x dever de eliminacao, com a regra de precedencia declarada.
- **ROPA morto** — inventario feito uma vez em planilha e nunca mais atualizado. Mitigacao: derivar do sistema; tratar divergencia como drift.
- **Evidencia sem prontidao** — a prova existe mas levaria semanas para ser extraida. Mitigacao: prazo-alvo de producao da evidencia declarado.

**Foresight prompts:**
- Se uma autoridade pedir amanha a prova de que um usuario especifico consentiu com uma finalidade especifica, o produto consegue produzi-la — e em quanto tempo?
- Que dado este produto tem **dever legal de guardar** que colide com o direito de eliminacao — e qual regra de precedencia foi decidida?
- Qual evento regulado acontece hoje sem deixar nenhum registro proprio (so log operacional rotativo)?

---

### 2.5 Domain (5) — Third-Party Processors & DPA

**Funcao:** Declarar os deveres que surgem quando um terceiro trata dado em nome do produto — contrato, inventario, avaliacao, notificacao e saida.

**Por que e dominio separado:** A responsabilidade regulatoria **nao terceiriza**: o produto responde pelo que seu fornecedor faz com o dado. E um dominio contratual e de cadeia (sub-processadores em varios niveis) que nenhum controle tecnico substitui.

**Categorias de obrigacoes canonicas:**
- **Acordo de tratamento de dados (DPA)** com cada operador — objeto, finalidade, duracao, instrucoes, obrigacoes de seguranca, subcontratacao, devolucao/eliminacao ao fim.
- **Inventario vivo de processadores e sub-processadores** — quem trata o que, em que papel, em que jurisdicao (cruza Domain 3). Inclui os invisiveis: analytics, e-mail transacional, suporte, observabilidade, provedor de modelo, CDN.
- **Avaliacao de fornecedor proporcional ao dado** — o rigor cresce com a sensibilidade e o volume tratado.
- **Dever de notificar mudanca de sub-processador** — quando o regime ou o contrato B2B exige aviso previo e direito de objecao.
- **Cadeia de notificacao de incidente** — quem avisa quem, em que prazo, a partir de quando o relogio corre. O prazo e daqui; a deteccao e do security D12.
- **Saida e portabilidade na terminacao** — devolucao ou eliminacao comprovada do dado ao fim do contrato; anti-lock-in como clausula.
- **Certificacao de terceiro como evidencia herdada** — o relatorio do fornecedor cobre o escopo dele, nao o do produto; o limite precisa ser explicito (cruza Domain 12).

**Applicability heuristic:** aplica a qualquer projeto que use **qualquer** servico externo que toque dado pessoal — nuvem, SaaS, provedor de modelo, e-mail, analytics, suporte. `not_applicable` apenas em sistema totalmente self-hosted sem nenhuma integracao.

**Anti-padroes canonicos:**
- **Fornecedor invisivel** — a ferramenta que o time adotou sozinho (analytics, chat, monitoramento) trata PII e nao esta em nenhum inventario. Mitigacao: inventario derivado das integracoes reais do sistema, nao da memoria do time.
- **DPA presumido** — assume-se que aceitar os termos padrao ja resolve. Mitigacao: DPA nomeado por fornecedor no registro, com data.
- **Cadeia de um nivel** — mapeia-se o fornecedor, nunca o sub-processador dele. Mitigacao: exigir e acompanhar a lista de sub-processadores.
- **Relogio de notificacao mal definido** — ninguem sabe se o prazo comeca na deteccao, na confirmacao ou no comunicado do fornecedor. Mitigacao: gatilho do prazo declarado explicitamente.

**Foresight prompts:**
- Liste **todo** servico externo que ve dado pessoal deste produto, inclusive os que o time adotou sem processo — qual deles nao tem contrato de tratamento?
- Se o fornecedor X sofrer um incidente, em quantas horas este produto precisa comunicar quem — e a partir de que momento o relogio corre?
- Ao encerrar o contrato com o fornecedor mais critico, como o produto comprova que o dado foi devolvido ou eliminado?

---

### 2.6 Domain (6) — Accessibility & Inclusion

**Funcao:** Declarar a acessibilidade como **obrigacao legal e contratual**, nao como boa pratica de design — com nivel de conformidade alvo, superficies cobertas e evidencia exigida.

**Por que e dominio separado:** Acessibilidade e o unico corpo de obrigacoes que incide diretamente sobre a **interface**, e por isso e sistematicamente tratado como preferencia estetica ate virar processo, exigencia de licitacao ou barreira de venda. Como dever regulatorio, tem nivel-alvo, escopo e prova.

**Categorias de obrigacoes canonicas:**
- **Nivel de conformidade alvo** — o padrao tecnico adotado e o nivel (por exemplo WCAG num nivel declarado), amarrado ao regime que o exige na jurisdicao incidente.
- **Escopo coberto** — quais superficies e fluxos criticos precisam conformar (cadastro, compra, cancelamento, comunicacao) e quais estao explicitamente fora, com justificativa.
- **Deveres estruturais recorrentes** — alternativa textual, contraste, navegacao por teclado, foco visivel, rotulo de formulario, mensagem de erro perceptivel, hierarquia semantica, legenda e transcricao de midia, respeito a preferencia de movimento reduzido.
- **Documento de conformidade** — declaracao de acessibilidade publicada, canal de reporte de barreira, plano de remediacao com prazo.
- **Evidencia** — auditoria periodica, teste com tecnologia assistiva, gate automatizado no pipeline (a mecanica de gate e do devops; o dever de existir gate e daqui).
- **Inclusao alem da a11y tecnica** — linguagem simples quando exigida, alternativas de canal, nao-discriminacao algoritmica (cruza Domain 10).

**Applicability heuristic:** aplica a **qualquer** produto com interface humana. Sobe de prioridade quando ha contrato publico, setor regulado, publico amplo ou obrigacao local especifica. `not_applicable` apenas em API sem superficie humana.

**Anti-padroes canonicos:**
- **A11y como fase final** — acessibilidade tratada como polimento pos-implementacao; o custo de retrofit inviabiliza. Mitigacao: nivel-alvo declarado na altitude do briefing, consumido pelas Lentes 5/6/7 e pela direcao de arte.
- **Conformidade por ferramenta automatica** — o scanner passa, o fluxo real e inutilizavel com leitor de tela. Mitigacao: evidencia com tecnologia assistiva em fluxos criticos.
- **Declaracao sem canal** — publica-se a declaracao, ninguem responde ao reporte de barreira. Mitigacao: canal com dono e prazo.

**Foresight prompts:**
- Qual fluxo critico deste produto (cadastro, compra, cancelamento, suporte) seria **impossivel** de completar apenas com teclado e leitor de tela?
- Que exigencia de acessibilidade um cliente corporativo ou uma licitacao imporia a este produto — e ele passaria hoje?
- Que conteudo do produto (video, audio, grafico, mapa, documento) nao tem alternativa acessivel prevista?

---

### 2.7 Domain (7) — Consumer Protection & Commerce [CONDICIONAL]

**Funcao:** Declarar os deveres que a relacao de consumo impoe — informacao, arrependimento, cancelamento, cobranca, comunicacao comercial e resolucao de conflito.

**Por que e dominio separado:** E um corpo normativo proprio, com deveres que incidem sobre **fluxos de produto** (o botao de cancelar, a tela de preco, o e-mail de marketing) e nao sobre dado ou seguranca. Confundi-lo com privacidade e erro classico.

**Por que CONDICIONAL:** so aplica quando ha relacao de consumo — venda, assinatura, marketplace, servico pago a pessoa natural. `not_applicable` (com justificativa) em ferramenta interna ou B2B puro sem consumidor final.

**Categorias de obrigacoes canonicas:**
- **Informacao clara e previa** — preco total, tributos, frete, condicoes, restricoes, identificacao do fornecedor; nada essencial escondido em letra miuda.
- **Direito de arrependimento** — prazo, forma de exercicio e efeito (estorno, cancelamento imediato), quando a compra e a distancia.
- **Cancelamento simetrico** — cancelar deve ser tao facil quanto contratar; o cancelamento por onde se contratou.
- **Renovacao automatica e cobranca recorrente** — aviso previo, transparencia da renovacao, consentimento para reajuste.
- **Comunicacao comercial** — opt-in/opt-out, identificacao do remetente, descadastramento funcional, regras de mensagem nao solicitada.
- **Publicidade e claims** — afirmacao veiculada precisa ser sustentavel (cruza `core/product-defense/`), incluindo depoimento e comparativo; publicidade infantil quando aplicavel.
- **Precificacao e ofertas** — vinculacao da oferta anunciada, preco dinamico transparente, ausencia de padroes enganosos de interface (dark patterns).
- **Canal de atendimento e resolucao** — canal obrigatorio, prazos de resposta, integracao com plataforma publica de resolucao quando exigida.

**Applicability heuristic:** ON quando ha checkout, assinatura, marketplace, freemium com upgrade pago, ou qualquer contratacao por pessoa natural. OFF em produto exclusivamente interno ou B2B sem consumidor.

**Anti-padroes canonicos:**
- **Cancelamento assimetrico** — assina em dois cliques, cancela por telefone. Mitigacao: paridade de canal e esforco declarada como requisito de fluxo.
- **Dark pattern de renovacao** — a renovacao acontece sem aviso util e o desligamento e escondido. Mitigacao: aviso previo + affordance explicita (cruza Lentes 5/6/7).
- **Claim insustentavel** — a copy promete o que o produto nao prova. Mitigacao: cruzar com os pilares de prova do `core/product-defense/`.
- **Descadastramento decorativo** — o link existe e nao funciona. Mitigacao: opt-out com efeito real e testado.

**Foresight prompts:**
- Cancelar a assinatura deste produto e tao facil quanto assina-la — pelo mesmo canal, no mesmo numero de passos?
- Qual afirmacao da copy ou da tela de preco seria dificil de sustentar diante de um orgao de defesa do consumidor?
- Que padrao de interface deste produto (urgencia falsa, opcao pre-marcada, saida escondida) poderia ser lido como enganoso?

---

### 2.8 Domain (8) — Sector: Financial & Payments [CONDICIONAL]

**Funcao:** Declarar os deveres regulatorios que incidem quando o produto movimenta dinheiro, credito ou instrumento de pagamento.

**Por que e dominio separado:** O regime financeiro impoe deveres **de habilitacao, prevencao e reporte** que nao existem em nenhum outro setor — identificacao de cliente, prevencao a lavagem, comunicacao de operacao suspeita, requisitos de arranjo de pagamento. Distingue-se nitidamente do Domain (7) do `security-domains` (integridade tecnica da transacao): la e o COMO tecnico, aqui e o DEVER regulatorio.

**Por que CONDICIONAL:** so aplica quando ha pagamento, credito, custodia, cambio, marketplace com repasse, ou dado de cartao. `not_applicable` (com justificativa) em produto sem fluxo financeiro.

**Categorias de obrigacoes canonicas:**
- **Enquadramento no arranjo de pagamento** — se o produto e apenas cliente de um provedor, subadquirente, facilitador ou instituicao; o enquadramento define quase todo o resto.
- **KYC / identificacao e qualificacao do cliente** — proporcional ao risco e ao volume; verificacao de beneficiario final quando aplicavel.
- **Prevencao a lavagem e financiamento ao terrorismo** — monitoramento, listas restritivas, comunicacao de operacao atipica, politica e treinamento.
- **PCI-DSS como obrigacao contratual** — quando dado de cartao transita; o escopo depende do modelo de integracao (tokenizacao reduz drasticamente). Aqui o DEVER e o escopo; a mecanica e do `security-domains` Domain 7.
- **Regras de repasse e split** — prazos, retencao, informacao ao recebedor, quando ha marketplace.
- **Transparencia de custo financeiro** — juros, tarifas, custo efetivo quando ha credito ou parcelamento.
- **Reporte regulatorio periodico** — quando o enquadramento exige envio de informacao a autoridade.
- **Conservacao de registro financeiro** — prazos proprios, que colidem com eliminacao (cruza Domain 4).

**Applicability heuristic:** ON quando ha checkout, assinatura paga, payout, carteira, credito, cambio, marketplace com intermediacao de valores, ou qualquer contato com dado de cartao. OFF caso contrario.

**Anti-padroes canonicos:**
- **Enquadramento presumido** — "o provedor cuida disso" sem verificar o que sobra para o produto. Mitigacao: enquadramento declarado por fluxo financeiro.
- **Escopo PCI subestimado** — um campo de cartao renderizado no proprio front amplia o escopo silenciosamente. Mitigacao: modelo de integracao declarado e sua consequencia de escopo.
- **KYC so no cadastro** — nenhuma reavaliacao quando o comportamento muda de patamar. Mitigacao: gatilhos de reavaliacao por risco.

**Foresight prompts:**
- Em qual fluxo o dinheiro **passa** por este produto (e nao apenas pelo provedor) — e o que esse transito exige em habilitacao e reporte?
- O dado de cartao toca alguma superficie propria do produto, mesmo que de passagem — e qual escopo isso cria?
- Que comportamento de usuario neste produto seria considerado operacao atipica — e existe algum monitoramento que o veria?

---

### 2.9 Domain (9) — Sector: Health [CONDICIONAL]

**Funcao:** Declarar os deveres que incidem quando o produto trata dado de saude, apoia decisao clinica ou se aproxima do ato de cuidado.

**Por que e dominio separado:** Dado de saude e categoria especial com base legal restrita, e o setor adiciona deveres de **exercicio profissional, prontuario, sigilo e produto medico** que nenhum regime geral cobre. E o dominio onde a fronteira "somos so bem-estar" e mais perigosa: ela e regulatoria, nao de marketing.

**Por que CONDICIONAL:** so aplica quando ha dado de saude, sintoma, medicamento, apoio a decisao clinica, telemedicina, dispositivo ou wellness com inferencia clinica. `not_applicable` (com justificativa) fora disso.

**Categorias de obrigacoes canonicas:**
- **Enquadramento wellness x saude x produto medico** — o gatilho e a **finalidade declarada e a inferencia feita**, nao o nome do produto. Software que sugere diagnostico, dosagem ou conduta muda de regime.
- **Base legal reforcada para dado de saude** — tutela da saude, consentimento especifico, ou hipotese legal propria; nunca legitimo interesse simples.
- **Prontuario e conservacao** — prazos de guarda proprios, integridade e sigilo do registro clinico.
- **Sigilo profissional** — dever do profissional que usa o sistema, refletido em controle de acesso e trilha (o dever e daqui; a mecanica no security D1/D3).
- **Telessaude** — identificacao do profissional, registro do atendimento, consentimento do paciente, limites de escopo.
- **Pesquisa e uso secundario** — comite de etica, anonimizacao verificavel, base propria para uso de dado clinico em treino de modelo (cruza Domain 10 e `ai-data-provenance`).
- **Publicidade em saude** — restricoes proprias a promessa de resultado e a comunicacao de servico.

**Applicability heuristic:** ON quando o briefing menciona saude, sintoma, medicamento, exame, profissional de saude, paciente, bem-estar com inferencia, dispositivo vestivel com metrica clinica. OFF caso contrario — com justificativa que enfrente a fronteira wellness/saude explicitamente.

**Anti-padroes canonicos:**
- **Fronteira wellness declarada por conveniencia** — o produto infere condicao clinica mas se declara bem-estar. Mitigacao: enquadramento pela inferencia real, revisado a cada feature.
- **Dado de saude sob base geral** — tratado como dado comum. Mitigacao: base legal reforcada por finalidade.
- **Uso secundario silencioso** — dado clinico alimenta modelo sem base nem anonimizacao verificavel. Mitigacao: base propria + registro em `ai-data-provenance`.

**Foresight prompts:**
- Que inferencia este produto faz que um regulador leria como afirmacao sobre a saude de uma pessoa?
- Se um profissional de saude usar este sistema no cuidado real, que dever de registro, sigilo e identificacao passa a incidir?
- Dado clinico deste produto alimenta algum modelo, eval ou corpus — sob qual base e com que anonimizacao?

---

### 2.10 Domain (10) — AI Governance & Algorithmic Accountability [CONDICIONAL]

**Funcao:** Declarar os deveres que incidem sobre sistemas que decidem, recomendam, classificam ou geram — transparencia, revisao humana, avaliacao de risco, documentacao e proveniencia.

**Por que e dominio separado:** E o corpo normativo mais novo e mais mal endereçado: os deveres de IA **nao sao controles de seguranca de LLM** (esses vivem no `security-domains` Domain 8) nem sao qualidade de modelo (essa vive no `agent-evaluation-protocol`). Sao deveres de **prestacao de contas** sobre o efeito de uma decisao automatizada sobre uma pessoa.

**Por que CONDICIONAL:** so aplica quando ha decisao automatizada com efeito sobre pessoa, recomendacao que influencia escolha relevante, classificacao/perfilamento, conteudo gerado, ou uso de dado pessoal em treino/eval/RAG. `not_applicable` em sistema puramente deterministico sem decisao sobre pessoa.

**Categorias de obrigacoes canonicas:**
- **Classificacao de risco do uso de IA** — o mesmo modelo tem deveres diferentes conforme a finalidade (triagem de credito, selecao de candidato, moderacao, sugestao de conteudo, apoio clinico). Usos proibidos ou de alto risco por regime.
- **Transparencia de interacao** — a pessoa sabe que interage com sistema automatizado e que conteudo foi gerado; rotulagem quando exigida.
- **Direito a explicacao e a revisao humana** — decisao automatizada com efeito relevante exige informacao sobre criterios e caminho de revisao por pessoa. O dever e daqui; o HITL como mecanismo e do harness.
- **Nao-discriminacao e avaliacao de vies** — dever de avaliar e mitigar efeito discriminatorio; documentar a avaliacao.
- **Documentacao do sistema** — finalidade, dados de treino em alto nivel, limites conhecidos, metricas, monitoramento — o dossie que o regime exige (encontra o `agent-evaluation-protocol` como fonte de metrica).
- **Proveniencia e base para dado em corpora** — que dado de produto entrou em treino, eval ou RAG e sob que base legal (consome `core/data-vision/` dominio `ai-data-provenance`).
- **Direito de propriedade intelectual sobre entrada e saida** — uso de obra de terceiro em treino/prompt e titularidade do gerado, quando o modelo de negocio depende disso.
- **Registro de decisao** — a decisao automatizada com efeito e um evento regulado (cruza Domain 4).

**Applicability heuristic:** ON quando o briefing menciona agente, LLM, recomendacao, score, ranking, moderacao automatica, geracao de conteudo, personalizacao que afeta oferta/preco/acesso. Cruza diretamente `skills/harness-9-dimensions/SKILL.md` e `security-domains` Domain 8.

**Anti-padroes canonicos:**
- **Decisao automatizada sem porta de revisao** — o sistema decide e nao ha caminho humano. Mitigacao: revisao humana declarada como dever, materializada como HITL no harness.
- **Transparencia so no rodape** — o aviso existe onde ninguem le, e nao no momento da interacao. Mitigacao: transparencia no ponto de efeito.
- **Vies nunca avaliado** — assume-se neutralidade porque ninguem mediu. Mitigacao: avaliacao documentada com metrica e periodicidade.
- **Corpus sem proveniencia** — ninguem sabe que dado pessoal entrou no treino/RAG. Mitigacao: proveniencia declarada por corpus.

**Foresight prompts:**
- Qual decisao deste sistema, tomada automaticamente, muda concretamente a vida de alguem (acesso, preco, oferta, reputacao, aprovacao) — e existe caminho de revisao humana?
- A pessoa que interage com este produto sabe, no momento certo, que esta diante de um sistema automatizado ou de conteudo gerado?
- Que dado pessoal ja entrou (ou entrara) em treino, eval ou RAG — sob qual base, e como isso seria explicado a um regulador?

---

### 2.11 Domain (11) — Tax, Fiscal & Invoicing [CONDICIONAL]

**Funcao:** Declarar as obrigacoes fiscais e documentais que o modelo de receita cria — emissao, retencao, conservacao e reporte.

**Por que e dominio separado:** Obrigacao fiscal e um dever **do modelo de negocio**, com prazos, documentos e retencoes proprios, e e sistematicamente esquecido na altitude do briefing porque parece assunto de backoffice — ate que a primeira venda acontece sem documento fiscal, ou o marketplace descobre que precisa reter na fonte.

**Por que CONDICIONAL:** so aplica quando ha receita, cobranca, repasse a terceiro ou operacao tributavel. `not_applicable` (com justificativa) em produto sem monetizacao.

**Categorias de obrigacoes canonicas:**
- **Documento fiscal por modalidade de receita** — servico, produto digital, assinatura, marketplace; o que emitir, quando e para quem.
- **Enquadramento tributario e local de incidencia** — onde o tributo incide, especialmente em servico digital transfronteirico e em consumo por pessoa em outra jurisdicao.
- **Retencao na fonte e responsabilidade solidaria** — quando a plataforma retem ou responde pelo tributo do vendedor/prestador.
- **Repasse e conciliacao** — informacao ao recebedor, comprovante, conciliacao entre o que foi cobrado, documentado e repassado.
- **Conservacao de documento fiscal** — prazos proprios (cruza Domain 4 e a colisao com eliminacao).
- **Obrigacao acessoria e reporte** — declaracoes periodicas, informacao de operacao a autoridade quando exigida.
- **Nota de credito, estorno e cancelamento** — o documento fiscal do desfazimento, nao so o do fato gerador.

**Applicability heuristic:** ON quando ha qualquer receita cobrada de terceiro, repasse a vendedor/parceiro, ou operacao tributavel. OFF em produto interno, gratuito sem monetizacao ou pre-receita — com nota de que o dominio ativa no momento da primeira cobranca.

**Anti-padroes canonicos:**
- **Emissao como afterthought** — a cobranca e implementada e o documento fiscal vira ticket futuro. Mitigacao: emissao como parte do fluxo de receita desde a modelagem.
- **Estorno sem documento** — o desfazimento acontece so no gateway. Mitigacao: documento fiscal do estorno previsto.
- **Marketplace sem retencao mapeada** — plataforma repassa sem saber se responde pelo tributo. Mitigacao: responsabilidade declarada por modalidade de repasse.

**Foresight prompts:**
- Na primeira venda deste produto, que documento fiscal precisa existir — e quem o emite?
- Quando alguem cancela ou e estornado, que documento de desfazimento a operacao exige?
- Se o produto vender para outra jurisdicao, onde o tributo incide — e o sistema sabe distinguir isso?

---

### 2.12 Domain (12) — Certifications & Attestations [CONDICIONAL]

**Funcao:** Declarar os compromissos de conformidade **voluntarios ou impostos pelo mercado** que o produto assume — certificacoes, atestacoes e as promessas contratuais que delas derivam.

**Por que e dominio separado:** Diferente dos demais, a fonte da obrigacao aqui nao e a lei, e o **contrato ou a venda**: um cliente corporativo exige um relatorio de atestacao, um edital exige certificacao, uma promessa publica de conformidade vira dever exigivel. O custo e o prazo desses compromissos sao decisao de produto, nao de compliance.

**Por que CONDICIONAL:** so aplica quando ha venda B2B/enterprise, licitacao, setor que exige certificacao, ou promessa publica de conformidade. `not_applicable` (com justificativa) em produto consumer sem exigencia contratual.

**Categorias de obrigacoes canonicas:**
- **Compromissos assumidos e seu gatilho** — que certificacao/atestacao (SOC 2, ISO 27001, PCI-DSS quando contratual, HIPAA attestation, certificacoes setoriais) e o que a disparou (cliente, edital, promessa).
- **Escopo e periodo** — o que exatamente e coberto e por quanto tempo; escopo mal desenhado e a fonte classica de retrabalho.
- **Controles derivados** — o que a certificacao exige que o produto materialize (a mecanica e do security + devops; aqui e o dever e o prazo).
- **Evidencia continua x pontual** — atestacao de periodo exige evidencia continua, nao um esforco na vespera (cruza Domain 4).
- **Promessa publica como dever** — o que a pagina de seguranca/trust afirma vira exigivel; claims precisam ser sustentaveis (cruza `core/product-defense/` e Domain 7).
- **Reuso de certificacao de terceiro** — o relatorio do fornecedor cobre o escopo dele; a lacuna que sobra e do produto (cruza Domain 5).
- **Cadencia de renovacao** — a data em que o compromisso expira e o esforco de manutencao.

**Applicability heuristic:** ON quando ha cliente corporativo, licitacao, setor regulado exigindo certificacao, ou compromisso publico de conformidade. OFF em produto consumer sem exigencia — com nota de que ativa quando a primeira venda enterprise aparecer.

**Anti-padroes canonicos:**
- **Certificacao como projeto de vespera** — evidencia produzida as pressas no periodo de auditoria. Mitigacao: evidencia continua desde a modelagem (Domain 4).
- **Escopo inflacionado** — certifica-se o produto inteiro quando o cliente exigia um subconjunto. Mitigacao: escopo declarado e negociado.
- **Promessa publica sem lastro** — a pagina afirma conformidade que ninguem sustenta. Mitigacao: claim cruzado com prova real.

**Foresight prompts:**
- Qual cliente ou canal de venda que este produto quer conquistar exigiria uma certificacao — e qual, com que prazo?
- O que a comunicacao publica deste produto ja afirma sobre seguranca ou conformidade que hoje nao teria como ser provado?
- Que controle a certificacao-alvo exige que o produto ainda nao tem — e qual dono downstream o materializa?

---

## 3. Frameworks transversais globais (sempre)

Tres frameworks que **sempre** estruturam a postura regulatoria, independentemente de quais dominios estao ativos. Materializados como artefatos `_`-prefixados em `core/compliance/`.

### 3.1 `_posture-decisions` — o pre-gate leve C1-C3

Registro do **pre-gate leve C1-C3** (nao-bloqueante), capturado pelo `briefing-compliance` antes do enrich (template `templates/core/compliance-posture-decisions.md`):

- **C1 — Jurisdicoes e mercados-alvo:** jurisdicoes incidentes (minerado de `metadata.yaml#product_locales` + publico-alvo + sede + onde o dado repousa) e setor de atuacao. Alimenta o Domain (1) e o `_regime-map`.
- **C2 — Postura de regime:** (a) **minimo legal** (cumprir o exigivel, sem antecipar); (b) **padrao de mercado** (o que pares do setor praticam); (c) **industria regulada** (postura evidencia-first, conformidade demonstravel por construcao). Calibra a intensidade de todos os dominios.
- **C3 — Ambicao de evidencia/auditabilidade:** (a) **registro basico**; (b) **trilha auditavel** dos eventos regulados; (c) **certification-ready**. Calibra o Domain (4) e ativa o Domain (12).

"Captura, nao pergunta" — defaults + recomendacao minerada do briefing/`core/`; o que o operador nao decidir, o agente decide pela opcao mais defensavel e destaca. **Nao bloqueia o enrich** (mesma postura do S1-S3 do `/security`, diferente do D1 bloqueante do `/devops`).

**Reciprocidade com o `/security` (v1.68.0):** quando `core/security/_posture-decisions.md` ja existe, o S1 (jurisdicoes e regimes) e minerado como default de C1 — nao se pergunta duas vezes. Quando `core/compliance/` existe, o caminho se inverte: o pre-gate S1 do `briefing-security` passa a minerar C1 + `_regime-map.md` como **fonte primaria** de jurisdicoes e regimes.

### 3.2 `_regime-map`

A matriz canonica do que incide sobre este produto:
- **Regime x jurisdicao x aplicabilidade x dominios afetados x gatilho** — cada linha declara *por que* aquele regime incide (a caracteristica concreta do produto que o dispara), nao apenas *que* incide.
- **Regimes avaliados e NAO incidentes** — com justificativa. Nunca omitidos: a ausencia justificada e informacao; a ausencia silenciosa e lacuna.
- **Horizonte regulatorio** — regimes com vigencia futura, ou que passam a incidir quando o produto cruzar um limiar (novo mercado, novo porte, nova modalidade).

E o artefato que a Lente 20 usa como ponto de partida para modelar controle -> requisito de framework.

### 3.3 `_obligation-register`

O registro cross-domain de obrigacoes — a espinha operacional desta capacidade. Cada obrigacao carrega:
- **Enunciado da obrigacao** (o dever, em uma frase acionavel);
- **Regime + dispositivo** que a cria;
- **Dominio** a que pertence;
- **Prioridade** `P0/P1/P2` e **status** `declarado/foresight`;
- **Dono downstream OBRIGATORIO** — quem materializa: `security` (dominio N), `devops`, `data-vision`, Lente N, `content-writing-protocol` F4, ou processo humano;
- **Evidencia exigida** — o que provaria o cumprimento.

**Invariante:** obrigacao sem dono downstream e lacuna, nao registro. O campo e obrigatorio porque e ele que impede esta capacidade de virar uma quarta camada de medidas duplicadas — cada dever aponta para quem ja o materializa.

---

## 4. Escalas canonicas

Toda obrigacao carrega **prioridade** e **status**.

### 4.1 Prioridade

- **P0 — critico.** Dever cujo descumprimento gera exposicao imediata: tratamento sem base legal, direito do titular inatendivel, dado em jurisdicao proibida, operacao regulada sem habilitacao, documento fiscal inexistente na receita, decisao automatizada de alto risco sem revisao. Bloqueante: nao avanca para lancamento com P0 aberto.
- **P1 — alto.** Dever exigivel cujo descumprimento e serio mas nao imediato (evidencia fraca, DPA pendente com fornecedor secundario, acessibilidade parcial em fluxo nao-critico). Resolver antes de escala.
- **P2 — medio / maturidade.** Robustez da conformidade (ROPA automatizado, cadencia de revisao, preparo de certificacao futura, documentacao de vies).

### 4.2 Status

- **declarado** — a obrigacao ja esta cravada no briefing ou no `core/` canonizado. Conhecida e endereçada.
- **foresight** — dever que **nao** esta declarado; descoberto pelo estrategista via foresight prompts. Um P0 com status `foresight` e o achado mais valioso desta skill — tipicamente um regime setorial inteiro que ninguem tinha visto incidir.

---

## 5. Anti-padroes transversais canonicos

Anti-padroes que cruzam multiplos dominios — os mais perigosos porque a deteccao exige correlacao:

1. **Compliance-teatro** — documento de conformidade existe, nenhum comportamento do sistema mudou. Mitigacao: toda obrigacao com dono downstream + evidencia exigida.
2. **Obrigacao sem dono** — o dever e listado e ninguem o materializa; some entre briefing e implementacao. Mitigacao: campo `dono downstream` obrigatorio no `_obligation-register`.
3. **Regime setorial descoberto tarde** — a feature entra, o regime inteiro aparece no lancamento. Mitigacao: gatilhos setoriais reavaliados a cada evolucao (Rota F do evolving).
4. **Colisao guardar-x-apagar nao arbitrada** — retencao legal e direito de eliminacao se contradizem sem regra de precedencia. Mitigacao: matriz explicita no Domain (4).
5. **Consentimento cosmetico** — registrado, nunca aplicado tecnicamente. Mitigacao: o dever de enforcement declarado aqui, materializado pelo security D11.
6. **Transferencia invisivel** — o dado sai da jurisdicao via um terceiro que ninguem inventariou. Mitigacao: inventario de fluxo de saida por fornecedor.
7. **Evidencia inexistente na hora da auditoria** — tudo era verdade, nada era demonstravel. Mitigacao: evidencia continua desde a modelagem.
8. **Acessibilidade como polimento** — tratada como estetica ate virar barreira legal ou comercial. Mitigacao: nivel-alvo declarado na altitude do briefing.
9. **Decisao automatizada opaca** — o sistema decide sobre pessoas sem transparencia nem revisao. Mitigacao: dever de explicacao + HITL declarados.
10. **Claim de conformidade insustentavel** — a comunicacao publica promete o que o produto nao prova. Mitigacao: cruzar com `core/product-defense/` e com a evidencia real.
11. **Conformidade congelada** — o mapa de regimes foi feito uma vez e o produto mudou de forma tres vezes desde entao. Mitigacao: `refresh` na reentrada de evolucao.

---

## 6. Doutrina foresight-gap-nao-silenciado

Esta e a doutrina central que diferencia esta skill de um checklist de conformidade — herdada, na integra, de `security-domains` §6.

Quando o estrategista descobre, via foresight prompts, uma obrigacao **P0 com status `foresight`** — um dever que NAO esta cravado no briefing — esse gap **NAO pode ser marcado como resolvido** por uma simples `/canonize core/compliance/`. Canonizar o artefato empirico **nao fecha** a lacuna: o briefing continua sem a obrigacao narrada.

O ciclo canonico de fechamento de um foresight-gap P0 e:

```
descoberta (foresight prompt) ->
  modelagem (Lente 20 Governance / Lente 28 Privacy / Lente 16 Risks) ->
    propagacao ao briefing (o dever vira narrativa canonica) ->
      SO ENTAO re-stamp do core/compliance/ (briefing_version_at_last_update atualizado)
```

Enquanto o gap nao esta coberto pela modelagem + propagado ao briefing, o artefato `core/compliance/` mantem:

```yaml
silence_canonization_alert: false   # ate o gap ser coberto pela modelagem
```

Isso impede o anti-padrao de "carimbar conformidade" — re-stampar a versao e fingir que o dever foi cumprido quando ele apenas foi *documentado*.

---

## 7. Foresight prompts canonicos (a parte NAO-limitante)

Alem dos foresight prompts por-dominio (Secao 2), o estrategista aplica este conjunto de **perguntas universais** a TODO projeto, para achar o dever que e proprio daquele produto e que nenhum dominio do catalogo nomeia diretamente:

1. **Regime nao-visto:** que caracteristica deste produto (publico, tipo de dado, modalidade de receita, setor do cliente) dispara um regime que **ninguem citou** no briefing?
2. **Base legal ausente:** qual finalidade de tratamento roda hoje sem base legal declarada?
3. **Copia fora do mapa:** onde existe uma copia de dado pessoal (backup, cache, indice, warehouse, embedding, ferramenta de suporte, provedor de modelo) que o mapa de residencia nao cobre?
4. **Prova impossivel:** qual obrigacao este produto cumpre de fato mas **nao conseguiria demonstrar** se fosse cobrado amanha?
5. **Dever sem dono:** qual obrigacao ja declarada nao tem ninguem downstream que a materialize?
6. **Colisao de deveres:** onde o dever de guardar colide com o dever de apagar — e qual precede?
7. **Terceiro invisivel:** que fornecedor ve dado pessoal deste produto sem estar em nenhum inventario nem contrato?
8. **Decisao com efeito:** qual decisao automatizada muda concretamente a vida de alguem — e a pessoa sabe, e pode pedir revisao?
9. **Promessa exigivel:** que afirmacao publica (site, contrato, tela) ja criou um dever que o produto ainda nao cumpre?
10. **Gatilho de crescimento:** qual limiar de sucesso deste produto (novo mercado, novo porte, primeira venda enterprise, primeira cobranca) ativa um bloco inteiro de obrigacoes que hoje esta dormente?

Estas perguntas sao o coracao NAO-limitante: o catalogo diz *o que normalmente incide*; os foresight prompts forcam o agente a descobrir *o que incide so aqui*.

---

## 8. Matriz Domain x Lente consumidora
### `related_lenses[]` e DERIVADO da matriz — nunca preenchido com o minimo (v1.94.0+)

O schema de cada catalogo declara um **minimo** de `related_lenses[]` (as consumidoras primarias), e o minimo virou, na pratica, **o valor**: preenche-se as duas lentes exigidas e pronto.

**O problema e que o proprio catalogo ja diz outra coisa.** A secao *"Matriz Domain x Lente consumidora"* deste documento lista, por dominio, **todas** as lentes que o consomem — e frequentemente sao cinco, seis, sete. Cumprir o minimo, portanto, **afirma um consumo que a propria taxonomia nega**: o artefato declara que duas lentes o consomem enquanto a matriz, no mesmo repositorio, lista sete.

A consequencia e a que o campo existia para evitar: `briefing-ingest` le `related_lenses[]` para dizer **quais lentes sao afetadas** por uma canonizacao, e passa a listar duas onde deveria listar sete. **As cinco restantes nao sao avisadas de que ha substrato novo** — e nenhuma delas sabe que perdeu alguma coisa.

**A regra:** `related_lenses[]` de um doc de dominio e a **linha daquele dominio na matriz** — todas as lentes com marca de consumo (`●` primaria ou `◐` parcial). O minimo do schema continua sendo minimo: **piso, nunca alvo**.

### O executor: derivar no ATO da materializacao (v1.100.0+)

A regra da v1.94.0 e normativa e o verificador existe — **e nada no caminho automatico o executa**. A Categoria AD vive no `plugin-coherence-check`, que e **skill**, nao hook: ela roda quando um humano a invoca, e **nenhuma capacidade transversal a invoca ao encerrar**.

Medido: **12 artefatos escritos sob a v1.94.0 sairam TODOS com o minimo do schema** (3 lentes), enquanto as linhas corretas da matriz vao de **4 a 8** — um dominio manda 8, outro 7, outro 5, outro 4. **Nada avisou**: rebuild limpo, `broken: 0`, gate de frontmatter mudo, agente escritor sem passo que conferisse. **Teriam sido canonizados assim.**

**Duas metades, e as duas usam dado que ja esta no repositorio:**

1. **No agente escritor** — passo de materializacao que deriva `related_lenses[]` da **linha da matriz**, que esta **no mesmo documento que o agente ja le integralmente**.
2. **No motor** — para artefato com `domain_id`, comparar com a linha da matriz e emitir **`related_lenses_below_matrix`** quando divergir sem `related_lenses_exceptions`.


**Excecao declarada, nunca silenciosa.** Quando o autor conscientemente omite uma lente que a matriz marca, a omissao entra no proprio artefato:

```yaml
related_lenses_exceptions:
  - lens: "lens-NN-{slug}"
    reason: string        # POR QUE esta lente nao e avisada, apesar da matriz
```

Sem a excecao explicita, a divergencia entre `related_lenses[]` e a matriz e **erro**, e nao escolha — e e assim que o `plugin-coherence-check` a trata.


**Lente 20 (Governance)** e a consumidora **PRIMARIA** — consome **todos os 12 dominios** + os 3 frameworks, porque e o lar de modelagem da conformidade. As demais consomem subconjuntos.

| Domain | 20 Gov | 28 Priv | 16 Risks | 3 Data | 26 Analytics | 29 Content | 5/7 UX+Comp | 12 Integ | 23 Platform | 17 Obs |
|---|:---:|:---:|:---:|:---:|:---:|:---:|:---:|:---:|:---:|:---:|
| (1) Regulatory Landscape & Jurisdictions | ● | ◐ | ◐ | | | ◐ | | | ◐ | |
| (2) Privacy & Data Protection Regimes | ● | ● | ◐ | ● | ● | ◐ | ◐ | | | |
| (3) Cross-Border Transfer & Residency | ● | ● | ◐ | ● | | | | ◐ | ● | |
| (4) Records, Evidence & Audit Trail | ● | ◐ | ◐ | ● | | | | | | ● |
| (5) Third-Party Processors & DPA | ● | ◐ | ● | | | | | ● | ◐ | |
| (6) Accessibility & Inclusion | ● | | | | | ● | ● | | | |
| (7) Consumer Protection & Commerce | ● | | ◐ | | ◐ | ● | ● | | | |
| (8) Sector: Financial & Payments | ● | | ● | ◐ | | | | ◐ | | ◐ |
| (9) Sector: Health | ● | ● | ● | ● | | ◐ | | | | |
| (10) AI Governance & Algorithmic Accountability | ● | ● | ● | ◐ | ◐ | ◐ | | | | ◐ |
| (11) Tax, Fiscal & Invoicing | ● | | ◐ | ◐ | | | | ◐ | | |
| (12) Certifications & Attestations | ● | | ◐ | | | ◐ | | | ◐ | ◐ |

Notacao: `●` consumidor forte, `◐` consumidor parcial/contextual.

**Leitura:** a Lente 20 e a unica que toca todos os 12 dominios (e o destino canonico desta skill na modelagem). A Lente 28 especializa-se em (2)(3)(9)(10). A Lente 16 converte obrigacoes P0 em riscos regulatorios. A Lente 3 recebe retencao/records/residency como restricao de dado. A Lente 26 recebe consent aplicado ao tracking. A Lente 29 recebe o texto legal exigido e sua adaptacao por locale. As Lentes 5/7 recebem o nivel-alvo de acessibilidade e as affordances exigidas pelo consumidor.

**Severidade por papel (contrato do `wave-reviewer`):** Lente 20 (primaria) ignorando `core/compliance/` canonizado = `compliance_canonical_not_consulted` severidade `critical`. Lentes 28/16/3/26/29 (secundarias), quando aplicavel = `high`. Lente cujo territorio o substrato nao toca nao emite finding.

---

## 9. Como esta skill e consumida

### 9.1 Pelo `briefing-compliance` (capacidade `/compliance`)

1. Le esta skill **integralmente** (e, no enrich, tambem `skills/compliance-production-protocol/SKILL.md` como conjunto coeso).
2. Le **TODO** o briefing + **TODO** `core/` — a varredura e o ponto: `core/product-vision/`, `core/architecture-vision/`, `core/harness/`, `core/system-planes/`, `core/data-vision/`, `core/devops/`, `core/brand/` + `core/wireframes/` (superficies de consentimento, claims, texto legal) e engines empiricas. Nada que ja foi projetado antes pode passar despercebido.
3. Captura o pre-gate leve **C1-C3** e materializa `_posture-decisions.md`.
4. Detecta o **arquetipo regulatorio** e aplica as `applicability heuristics` por dominio, registrando **evidencia textual** por dominio aplicavel e **justificativa** por dominio nao-aplicavel.
5. Materializa a estrutura **FLAT** de `core/compliance/`: `README.md` + `_posture-decisions.md` + `_regime-map.md` + `_obligation-register.md` + `{domain}.md` por dominio aplicavel.
6. Aplica os foresight prompts universais (Secao 7); cada achado com prioridade e status vive no dominio a que pertence e no `_obligation-register.md`, respeitando a doutrina da Secao 6 para gaps P0-foresight.
7. Apresenta Sistematizacao Preview (human-gate) antes de gravar. Sugere `/canonize core/compliance/` quando estabilizado.

### 9.2 Pela `lens-20-governance` (Governance — Onda 1)

1. E o **lar de modelagem** da conformidade e a consumidora **primaria** desta skill.
2. Quando `core/compliance/` esta canonizado, le **integralmente** como input empirico prioritario — politica canonica de `core/`: em divergencia, o `core/` prevalece.
3. Modela cada obrigacao contra os frameworks: mapeia **controle -> requisito**, define **RACI**, **cadencia de auditoria** e **como provar** conformidade auditavelmente.
4. Le `core/security/privacy-compliance.md` + `_posture-decisions.md` (S1) como fonte **secundaria** — a mecanica de protecao que instancia parte dos deveres.
5. **Finding `compliance_canonical_not_consulted` severidade `critical`** quando `core/compliance/` esta canonizado e a Lente 20 nao o consultou.

### 9.3 Pelas lentes secundarias e reviewers

- `lens-28-privacy` consome (2)(3)(9)(10); `lens-16-risks` converte obrigacoes P0 em riscos regulatorios; `lens-03-data` consome (2)(3)(4)(9)(11) como restricao de retencao/residencia; `lens-26-analytics` consome (2)(7)(10) para consent aplicado ao tracking plan; `lens-29-content` consome (2)(6)(7)(12) para o texto legal exigido e sua adaptacao por locale.
- **`wave-reviewer`** (§5.12, v1.70.0+): dominio aplicavel-mas-ausente sem justificativa na tabela de applicability do `README.md` = finding **`compliance_domain_gap`** severidade `medium` (familia — os irmaos `security_domain_gap`/`devops_domain_gap`/`data_vision_domain_gap` foram cabeados na mesma release); gap P0-foresight que desapareceu sem fecho na modelagem nem `silence_canonization_alert` registrado = **`foresight_gap_silenced`** severidade `critical`.
- **`spec-reviewer`** (§5.12, v1.70.0+): obrigacao liftada pela spec — ou que cobre o territorio dela no `_obligation-register.md` — sem **dono downstream** nomeado = **`unowned_compliance_obligation`** severidade `high` (`critical` quando a obrigacao e P0). O `/canonize` emite o mesmo finding no momento da canonizacao; o `/readiness launch` o converte em bloqueio de go-live (`launch_compliance_obligation_unowned`).
- **`/plugin-coherence-check`** (Categoria P.5, v1.70.0+): conformidade estrutural da pasta materializada — `compliance_obligation_untagged`, `compliance_global_missing`, `compliance_obligation_register_missing`.

### 9.4 Pelo `briefing-security` (reciprocidade, v1.68.0+)

O `/security` roda **depois** de `/compliance`. Quando `core/compliance/` existe, o pre-gate **S1** do `briefing-security` minera as jurisdicoes e regimes de `_posture-decisions.md` (C1) + `_regime-map.md` em vez de re-perguntar, e o **Domain 11 (`privacy-compliance`)** do `security-domains` consome o `_obligation-register.md` para saber **quais deveres** deve instanciar em mecanica de protecao. A fronteira e estrita: compliance declara a obrigacao, security materializa a protecao.

### 9.5 Pela camada de implementacao

- `impl-backend` (enricher): quando a task toca superficie regulada (consent, DSR/RTBF, retencao legal, transferencia, texto legal, decisao automatizada, documento fiscal, acessibilidade de fluxo critico) com `core/compliance/` canonizado, inclui os `{domain}.md` aplicaveis + `_obligation-register.md` no contexto e referencia `compliance-production-protocol` para o repertorio.
- `impl-executor`: materializa o cumprimento na superficie, resolvendo literais via Context7.
- `impl-reviewer`: verifica fidelidade as obrigacoes P0/P1 canonizadas — divergencia sem ADR local = finding `compliance_fidelity_gap` (severidade `high`); processamento sem base legal onde a obrigacao P0 exige consentimento = **bloqueio**.
- `impl-orchestrator`: roteia a rota empirica regulatoria por topico canonizado + superficie tocada (sem flag de task nova — conformidade e transversal).

---

## 10. Invariantes desta skill (versionamento)

- **12 dominios + 3 frameworks preservados na integra.** Vocabulario canonico do plugin — nao renomeaveis localmente. Renomeacao exige bump major + migracao.
- **Dominios sao EXTENSIVEIS por projeto (NON-LIMITING).** Um projeto PODE adicionar dominios proprios quando um regime setorial nao previsto incide. O catalogo e ancora, nao teto — propriedade especialmente importante aqui, onde o cenario normativo muda continuamente.
- **Dominios podem ser `not_applicable` com justificativa — nunca removidos.** Especialmente os CONDICIONAIS (7)-(12): a justificativa e informacao regulatoria, e frequentemente e ela que revela o gatilho futuro.
- **Fronteira obrigacao x mecanica x autoria x modelagem e INVARIANTE DEFINIDORA.** Esta skill declara deveres e nomeia donos; nao materializa controle, nao escreve texto legal, nao modela framework.
- **Dono downstream obrigatorio em toda obrigacao do `_obligation-register`.** E o mecanismo estrutural anti-duplicacao.

**`owner_class` — dono NOMEADO nao e dono ACIONAVEL (v1.126.0+).** Ao lado do `Dono downstream` em prosa, toda obrigacao declara a **classe** do dono:

```yaml
owner_class: modeling | slice | operator | external
```

**Por que o campo em prosa nao basta, e por que isto nao e o mesmo que "obrigacao sem dono".** O plugin ja tem `launch_compliance_obligation_unowned` (`critical`) — *"obrigacao P0 sem dono e obrigacao que ninguem cumpre"* —, e ele **nao cobre este caso, porque aqui TODAS tem dono**.

Medido num registro que cumpria com rigor o proprio invariante — **0 de 104 obrigacoes sem dono**, verificado independentemente —, triando as **40 obrigacoes P0** pela NATUREZA do dono:

| pilha | n | quem pode fechar |
|---|---:|---|
| **A** | **21** | lente de modelagem e/ou fatia SDD — **o pipeline fecha** |
| **B** | **19** | `humano`, `operador`, `humano (contador)` — assinar um DPA, designar representante legal, nomear DPO, enquadrar payout, definir regime tributario |

**Quase metade das obrigacoes P0 tinha dono que nenhuma lente e nenhuma fatia pode executar** — e o `/readiness launch` contava **as duas pilhas juntas**, emitindo `launch_compliance_p0_open` (`critical`) sobre a soma.

O campo era **prosa livre** (`"**humano** + Lente 20 + F4-CWP"`): nao e enum, nao resolve para uma fase, e **nao distingue "a Lente 20 fecha isto" de "alguem precisa assinar um contrato"**.

> Um gate que bloqueia go-live por 19 obrigacoes cujo cumprimento e um **ato juridico** ensina o operador a usar override **por habito** — e o override por habito desativa o gate para as 21 que o pipeline realmente deveria fechar. O plugin escreveu esta exata cadeia causal na doutrina das duas contagens (v1.98.0), sobre achados. **Nao a aplicara a obrigacoes.**

**Regra:** o `/readiness` reporta as duas pilhas **separadas** e **so bloqueia pela que o pipeline pode fechar**. As demais entram como **pre-condicao de negocio declarada**, que e o que sao. `operator` e `external` sao os mesmos valores que entraram no enum de `owner_phase` na v1.121.0 — *nao sao fases da pipeline*.

- **Escalas P0/P1/P2 + status declarado/foresight sao fixos.** Reclassificacao exige bump.
- **Doutrina foresight-gap-nao-silenciado e invariante.** `/canonize` jamais silencia um gap P0-foresight.
- **NAO e aconselhamento juridico.** Esta skill e das obrigacoes na altitude de engenharia de produto; a validacao juridica e humana e externa. Todo artefato materializado carrega esse aviso.

---

## 11. Referencias cruzadas canonicas

- **Skill irma (a mecanica de protecao):** `skills/security-domains/SKILL.md` — Domain 11 (`privacy-compliance`) re-escopado em v1.68.0 para o COMO de proteger; Domain 1 (Data Protection), Domain 7 (Payments), Domain 12 (Audit) instanciam parte destes deveres.
- **Skill companheira (o como de cumprir em producao):** `skills/compliance-production-protocol/SKILL.md`.
- **Skill irma (as classes de dado sobre as quais o dever incide):** `skills/data-vision-domains/SKILL.md` — `ai-data-provenance`, `data-retention-tiering-intent`, `product-signal-strategy`.
- **Skill irma (a mecanica de plataforma):** `skills/devops-delivery-domains/SKILL.md` + `skills/devops-production-protocol/SKILL.md` — regiao, backup/DR, retencao operacional.
- **Skill irma (a autoria do texto legal):** `skills/content-writing-protocol/SKILL.md` — familia **F4 legal/institucional**, human-gate obrigatorio.
- **Skill irma (postura schema-first multi-lente):** `skills/foresight-presentation/SKILL.md`.
- **Lente consumidora primaria:** Lente 20 (Governance) — Onda 1 — o lar de modelagem da conformidade.
- **Lentes consumidoras secundarias:** Lente 28 (Privacy), Lente 16 (Risks), Lente 3 (Data), Lente 26 (Analytics), Lente 29 (Content).
- **Camada estrategica agnostica:** `/strategic-map` "compliance map" — mapa de regulacoes por jurisdicao reusavel entre verticais, preservado da doutrina v1.45.0.
- **Empirical Canonical:** `core/compliance/` — apontado pelo briefing via `/canonize` quando aprovado; header dos artefatos declara `canonical_topic: compliance` (fixo — a pasta `compliance/` mapeia para o canonico `compliance` sem remap, como `security`, conforme `schemas/core/compliance-artifact-schema.md` + `hooks/brain_reverse_link_hook.py`).
