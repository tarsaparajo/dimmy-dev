---
parent: skills/compliance-production-protocol/SKILL.md
split_axis: parts
discriminator: 01-consent-e-bases-legais
must_read_together_with:
  - skills/compliance-production-protocol/SKILL.md
  - skills/compliance-production-protocol/parts/02-dsr-e-rtbf.md
  - skills/compliance-production-protocol/parts/03-evidencia-auditavel-e-records.md
  - skills/compliance-production-protocol/parts/04-residency-e-transferencia-internacional.md
  - skills/compliance-production-protocol/parts/05-terceiros-dpa-e-vendor-compliance.md
reading_contract: fragment_of_cohesive_set
---

> **FRAGMENTO do conjunto coeso `cs-compliance-production-protocol`.** Parte 01 de 5. Ler o índice + as 5 partes. Leitura parcial = `partial_substrate_read`.

# Parte 01 — Consent e Bases Legais

Instancia os domínios **(2) privacy-data-protection-regimes** e parte de **(1) regulatory-landscape-jurisdictions**.

## 1. O anti-padrão canônico — consentimento cosmético

- **Consentimento cosmético** é o consent **registrado mas não aplicado**: existe um banner, existe uma linha na tabela `consents`, e o pipeline processa exatamente igual com ou sem ela. É o anti-padrão que organiza toda esta parte — todo o resto aqui existe para que o consent tenha efeito técnico.
- O teste de mesa é simples e brutal: **desligar o consent de uma finalidade e verificar se algo no sistema muda de comportamento**. Se nada muda, o consent é decorativo e a obrigação não está cumprida, por mais bonita que seja a UI.
- Corolário: consent nunca é um checkbox que só alimenta um relatório. É um **estado consultado no caminho de execução** de cada finalidade que depende dele.

## 2. Consent granular, registrado e revogável

- **Granularidade por finalidade, não por produto.** Um consent monolítico "aceito tudo" não sustenta a demonstração de que cada tratamento tem base própria. A unidade canônica é a finalidade (analytics de produto, personalização, marketing, compartilhamento com terceiro, treinamento de modelo).
- **Registro completo do ato:** quem consentiu (sujeito), o que (finalidade e escopo), quando (timestamp confiável), como (superfície e versão do texto apresentado), e sob qual **versão da política** — sem a versão do texto, não há como provar o que a pessoa efetivamente leu.
- **Revogação tão fácil quanto a concessão** — assimetria (aceitar em um clique, revogar em cinco telas) é achado de conformidade, não detalhe de UX.
- **Imutabilidade do histórico:** o registro de consent é append-only (novo estado, novo evento), nunca um campo mutado in-place que apaga o passado. A mecânica de tamper-evidence está no `security-production-protocol` parte 05; o **requisito de evidência** está na Parte 03 deste conjunto.
- A **autoria do texto** apresentado no momento do consent (copy do banner, descrição de cada finalidade) pertence à família **F4 (legal/institucional)** de `content-writing-protocol`, com human-gate obrigatório. Este protocolo trata do mecanismo, não da redação.

## 3. Base legal por finalidade como campo de primeira classe

- Nem todo tratamento se apoia em consent. As bases correntes são **consentimento**, **execução de contrato**, **interesse legítimo**, **obrigação legal** (e, conforme o regime, proteção da vida, exercício regular de direito, política pública). Cada finalidade tem **exatamente uma** base declarada.
- **Campo de primeira classe no dado, não comentário em documento.** A finalidade e sua base legal acompanham o registro/coluna/evento como metadado consultável — é o que permite responder "com que base você guarda isto?" por query, não por arqueologia.
- **Consequência de engenharia:** trocar de base legal não é uma edição de texto. Se uma finalidade migra de interesse legítimo para consentimento, todo o corpus tratado sob a base antiga precisa de decisão explícita (re-coleta, expurgo ou segregação) — é uma migração de dados, com plano.
- **Interesse legítimo exige o teste registrado** (necessidade, balanceamento, expectativa do titular) e o **direito de oposição operável** — se não há caminho técnico para o titular se opor, a base não se sustenta. O fluxo de oposição vive na Parte 02.
- **Marketing nunca herda base de contrato.** Opt-in de marketing é consent próprio, separado do consent funcional; empacotá-los é o caso mais comum de base legal inválida.

## 4. CMP, consent strings e o padrão do ecossistema

- Quando há **adtech / publicidade programática** na superfície, o consent trafega em formato de ecossistema — tipicamente **IAB TCF**, com consent string transportada e interpretada por vendors. O protocolo cita o padrão pelo nome; o schema e a versão correntes são resolvidos via Context7.
- **A CMP é um adaptador, não a fonte da verdade.** O estado canônico de consent é do produto; a CMP o publica para o ecossistema. Sistema onde a única memória do consent está no cookie/vendor da CMP não consegue atender um DSAR nem demonstrar a base legal.
- **Vendor list é inventário regulado** — cada terceiro habilitado pela string é um destinatário de dado e cruza a Parte 05 (inventário vivo de sub-processadores) e a Parte 04 (para onde o dado vai).
- **Sem consent, sem tag.** Scripts de terceiro que carregam antes da decisão do titular (ou independentemente dela) são consent cosmético na forma mais literal.

## 5. Propagação do consent ao pipeline

- **O processamento consulta o estado de consent — não um flag copiado.** Cópia de flag para dentro de um job, um cache ou um payload de evento é uma fotografia que envelhece: o titular revoga, a cópia continua permitindo. A leitura é do estado corrente (ou de um evento de mudança consumido pelo pipeline), com a fonte única declarada.
- **Ponto de enforcement o mais perto possível do tratamento**: na fronteira que decide processar, não só na UI que decide exibir. Um filtro no front-end sem par no backend não é enforcement.
- **Propagação a jusante:** exportações para warehouse, feeds de analytics, audiências de marketing, corpora de treinamento e índices derivados carregam a finalidade — e são reavaliados quando o consent muda. A mecânica de propagação pelo tecido de dados está no `data-vision-production-protocol` parte 04.
- **Degradação prevista:** quando o consent falta, o comportamento correto é o caminho degradado explícito (não processar, processar em modo agregado/anônimo, ou bloquear a funcionalidade com mensagem), nunca o fallback silencioso para "processa mesmo assim".

## 6. Consent de menor de idade e verificação de idade

- A idade a partir da qual o consent é válido **varia por jurisdição** — o produto que opera em vários locales tem vários limiares simultâneos, derivados do domínio (1). O valor corrente por regime é resolvido via Context7.
- **Consentimento parental verificável** quando o titular está abaixo do limiar: o mecanismo precisa ser proporcional ao risco do tratamento e **registrável como evidência**, não uma caixa de "declaro ter mais de 18".
- **Verificação de idade é ela própria um tratamento** — coletar documento para provar idade cria dado sensível novo. Preferir sinais mínimos e descarte imediato do artefato de verificação sobre armazenar a prova.
- **Tratamento reforçado para dado de criança e adolescente** em todos os caminhos (perfilamento, marketing, recomendação), inclusive nos derivados — não só na coleta.

## 7. Revogação com efeito real

- Revogar **propaga a jusante**: interrompe o processamento corrente, remove das audiências/segmentos publicados, invalida caches de decisão, marca os derivados e — quando a finalidade era treinamento — dispara a avaliação de expurgo do corpus e dos artefatos derivados dele.
- **Efeito prospectivo x retroativo é decisão declarada, não omissão.** Revogação normalmente não invalida o tratamento já realizado sob consent válido, mas isso precisa estar escrito e implementado com clareza — a diferença entre "paramos de usar" e "apagamos" é a fronteira com a Parte 02 (apagamento).
- **Latência de revogação como SLO de conformidade:** o intervalo entre a revogação e a interrupção efetiva a jusante é mensurável, tem alvo declarado e é observável. Revogação que leva um ciclo de ETL para valer é dívida regulatória visível.
- **Cada revogação emite evento regulado** (Parte 03) — é a prova de que o direito foi exercido e honrado.

**Foresight (por domínio):** se o consent de uma finalidade for desligado agora, qual linha de código muda de comportamento — e onde ela está? Qual finalidade de tratamento hoje não tem base legal declarada como campo consultável no dado? Depois de uma revogação, em quais destinos a jusante (audiências, warehouse, corpus de treinamento, cache de decisão) o dado continua sendo usado, e por quanto tempo?

> Para detalhamento na modelagem (Lente 20 — Governance + Lente 28 — Privacy): as obrigações viram controles mapeados a requisitos com RACI e cadência de auditoria, e o consent entra na DPIA como ponto de decisão de Privacy by Design; a CMP concreta e o formato de evento de consent são resolvidos pós-Stack Gate.
