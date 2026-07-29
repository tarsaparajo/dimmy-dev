---
parent: skills/compliance-production-protocol/SKILL.md
split_axis: parts
discriminator: 03-evidencia-auditavel-e-records
must_read_together_with:
  - skills/compliance-production-protocol/SKILL.md
  - skills/compliance-production-protocol/parts/01-consent-e-bases-legais.md
  - skills/compliance-production-protocol/parts/02-dsr-e-rtbf.md
  - skills/compliance-production-protocol/parts/04-residency-e-transferencia-internacional.md
  - skills/compliance-production-protocol/parts/05-terceiros-dpa-e-vendor-compliance.md
reading_contract: fragment_of_cohesive_set
---

> **FRAGMENTO do conjunto coeso `cs-compliance-production-protocol`.** Parte 03 de 5. Ler o índice + as 5 partes. Leitura parcial = `partial_substrate_read`.

# Parte 03 — Evidência Auditável e Records

Instancia os domínios **(4) records-evidence-audit-trail** e **(12) certifications-attestations** `[CONDICIONAL]`.

## 1. Evento regulado como evidência, distinta de log operacional

- **A distinção é de propósito, não de formato.** Log operacional existe para diagnosticar o sistema: alto volume, retenção curta, amostrável, descartável, formato livre. **Evidência** existe para provar a um terceiro que uma obrigação foi cumprida: baixo volume, retenção definida pela lei, **não amostrável**, **não descartável**, schema estável e versionado.
- O conjunto mínimo de **eventos regulados** a emitir: **consentimento dado / alterado / revogado**, **DSR recebido e atendido** (por tipo e desfecho), **acesso a dado sensível** (quem, o quê, quando, sob qual justificativa), **decisão automatizada tomada** (entrada, versão do modelo/regra, saída, se houve revisão humana), **exportação/compartilhamento com terceiro**, **alteração de política e de base legal**, **transferência internacional executada**.
- **Escrever evidência é parte da transação de negócio, não um efeito colateral opcional.** Se o evento pode se perder quando o coletor de telemetria cai, ele não é evidência — é log. O padrão é emissão transacional (outbox ou equivalente), com entrega garantida ao repositório de evidência.
- **Evidência não carrega o dado que ela protege.** Registra-se quem, o quê (por referência/identificador), quando e sob qual base — nunca o conteúdo sensível em claro. A redação/sanitização é mecânica do `security-production-protocol` parte 05.
- **Consequência de custo:** por ser não amostrável e de retenção longa, evidência tem economia própria e não pode ser tratada com a política de custo da telemetria (que amostra e expira agressivamente).

## 2. ROPA vivo — o registro de operações de tratamento derivado do sistema

- O **ROPA** (registro das operações de tratamento) descreve, por operação: finalidade, base legal, categorias de titular e de dado, destinatários, transferências internacionais, prazo de retenção e medidas de segurança. É o documento que o regulador pede primeiro.
- **Mantido vivo a partir do sistema, não a mão.** A planilha preenchida na véspera da auditoria descola do produto na primeira sprint. O padrão canônico é **derivar o ROPA do que já é declarado no código e na infraestrutura** — finalidade e base legal como metadado de primeira classe (Parte 01 §3), inventário de destinatários vindo do registro de sub-processadores (Parte 05), transferências vindas do mapa de residency (Parte 04), retenção vinda do schedule (§3 abaixo).
- **Drift detectável:** uma finalidade nova em produção sem entrada correspondente no ROPA é um achado automatizável — a mesma lógica de "registro que descolou do sistema" que o plugin já aplica ao Brain.
- **Prosa humana permanece necessária** (contexto, avaliação de necessidade, descrição de salvaguardas) — a derivação preenche o esqueleto factual, o humano assina o julgamento. A autoria do texto institucional é da família **F4** de `content-writing-protocol`.
- **A modelagem do mapeamento controle -> requisito (para ISO-27001, SOC 2, ou o framework aplicável), a RACI e a cadência de auditoria são da Lente 20 (Governance)** — este protocolo garante que o sistema **produza os fatos** que essa modelagem consome.

## 3. Records retention schedule — o que a lei manda GUARDAR

- O espelho invertido do RTBF: vários regimes **obrigam a reter** por prazo mínimo — registros fiscais e de emissão (domínio (11) `[CONDICIONAL]`), registros de transação financeira e KYC/AML (domínio (8) `[CONDICIONAL]`), prontuários e registros clínicos (domínio (9) `[CONDICIONAL]`), logs de acesso e contratos de consumo (domínio (7) `[CONDICIONAL]`), evidência de conformidade (este domínio).
- **O schedule é uma tabela viva, por classe de registro:** classe -> base legal da retenção -> prazo mínimo -> prazo máximo (quando existe) -> gatilho de início da contagem (emissão, encerramento do contrato, último acesso) -> desfecho no vencimento (expurgo, anonimização, arquivamento frio).
- **Guardar além do prazo também é violação.** Retenção indefinida "por segurança" é o anti-padrão simétrico ao apagamento incompleto: expõe o titular e amplia a superfície de vazamento sem base legal.
- **O requisito é daqui; o job que executa é do `devops-production-protocol`.** Este protocolo declara que cada classe tem prazo, gatilho e desfecho, e que o vencimento é executado e auditável; a mecânica do job de retenção, do arquivamento frio e da expiração do backup é da parte de operação daquele protocolo.
- **Retenção sem execução observável não conta.** Se ninguém sabe dizer quantos registros venceram e foram expurgados no último trimestre, o schedule é uma intenção.

## 4. A tensão entre reter e apagar — o ponto denso

- **O caso concreto:** um titular pede apagamento de uma conta que tem notas fiscais emitidas, transações financeiras liquidadas ou registro clínico. A obrigação de reter **prevalece sobre o apagamento** para a classe de registro coberta — mas **apenas para ela**, e pelo prazo exato.
- **A resposta correta é o apagamento parcial com escopo declarado**, não a recusa integral. Perfil, preferências, telemetria, comunicações de marketing e derivados analíticos são apagados; o registro fiscal/clínico/transacional permanece, segregado, com acesso restrito ao propósito que justifica sua retenção.
- **Segregação é técnica, não retórica:** o dado retido por obrigação legal sai dos caminhos de uso ordinário (produto, analytics, marketing, treinamento de modelo) e passa a viver sob acesso justificado e logado. Manter tudo no mesmo lugar e prometer não olhar não é segregação.
- **A recusa parcial é comunicada ao titular com a base legal exata** e registrada como evidência do atendimento (Parte 02 §6) — a transparência sobre o que **não** foi apagado é parte do cumprimento.
- **Vencido o prazo de retenção, o apagamento diferido dispara.** O caso de DSR fica pendente com data futura, não fechado como recusado e esquecido; sem isso, a obrigação de reter vira retenção eterna por inércia.

## 5. Tamper-evidence como REQUISITO

- **Evidência precisa ser resistente a adulteração** — inclusive por quem administra o sistema. Um registro de consentimento que um operador com acesso ao banco pode reescrever não prova nada em disputa.
- **O REQUISITO é daqui; a MECÂNICA de hash-chain, append-only e verificação de integridade está no `security-production-protocol` parte 05.** Este protocolo declara *quais* eventos exigem integridade e *por quanto tempo*; aquele implementa *como* a cadeia é construída e verificada.
- **Verificação periódica e observável:** uma cadeia que nunca é verificada é uma cadeia que ninguém sabe se está quebrada. O ciclo de verificação e seu resultado são, eles mesmos, evidência.
- **Timestamp confiável** — a hora vem de fonte auditável, não do relógio local de um processo. O plugin já trata timestamp como precondição de escrita; aqui a exigência é legal, não só operacional.
- **Segregação de funções:** quem opera o sistema não deveria poder apagar o rastro do que operou. É controle de governança modelado pela Lente 20 e implementado com os controles de autorização do `security-production-protocol`.

## 6. Prontidão para auditoria — o auditor pede prova, não promessa

- **Prontidão é conseguir responder, com artefato, a perguntas concretas em horas, não em semanas:** mostre-me o consentimento do titular X na data Y, com a versão do texto que ele viu; mostre-me todos os DSARs do último trimestre com prazo de atendimento; mostre-me quem acessou dado sensível no dia do incidente; mostre-me a lista de sub-processadores vigente em março.
- **Se responder exige um engenheiro escrevendo query ad-hoc, não há prontidão** — há capacidade de improvisar. O padrão é a consulta de evidência existir como caminho suportado e testado.
- **Ensaio de auditoria (audit fire drill)** com cadência declarada: escolher uma pergunta do catálogo e cronometrar a resposta. É o equivalente de conformidade ao teste de restauração de backup, e falha pelas mesmas razões (ninguém testou).
- **Certificações e atestações** (domínio (12), `[CONDICIONAL]` — SOC 2, ISO-27001 e afins) transformam essa prontidão em ciclo formal com escopo, período de observação e amostragem do auditor. O produto sustenta a certificação **produzindo evidência continuamente**; certificação preparada em regime de mutirão sobrevive ao relatório e morre no período seguinte.
- **Evidência entregue a auditor é ela própria um tratamento** — sai da fronteira, cruza a Parte 04 (para onde vai) e a Parte 05 (sob qual contrato).

**Foresight (por domínio):** qual evento regulado deste produto hoje só existe como log operacional amostrável — e portanto sumiria justamente quando fosse preciso provar? O ROPA é derivado do sistema ou digitado a mão, e quando foi a última vez que bateu com a realidade? Se um titular pedir apagamento de uma conta com registro sob retenção obrigatória, o sistema sabe apagar a parte certa, segregar o resto e agendar o apagamento diferido?

> Para detalhamento na modelagem (Lente 20 — Governance + Lente 28 — Privacy): o catálogo de evidência vira mapeamento controle -> requisito com RACI, cadência de auditoria e prova auditável por controle; a Lente 28 modela o schedule de retenção como decisão de Privacy by Design; a mecânica de integridade é resolvida com o `security-production-protocol` e os jobs de vencimento com o `devops-production-protocol`.
