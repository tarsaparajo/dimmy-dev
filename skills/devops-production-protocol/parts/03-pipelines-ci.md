---
parent: skills/devops-production-protocol/SKILL.md
split_axis: parts
discriminator: 03-pipelines-ci
must_read_together_with:
  - skills/devops-production-protocol/SKILL.md
  - skills/devops-production-protocol/parts/01-plataforma-e-ambientes.md
  - skills/devops-production-protocol/parts/02-iac-e-provisionamento.md
  - skills/devops-production-protocol/parts/04-cd-gitops-e-release.md
  - skills/devops-production-protocol/parts/05-operacao-continua-dx-e-custo.md
reading_contract: fragment_of_cohesive_set
---

> **FRAGMENTO do conjunto coeso `cs-devops-production-protocol`.** Este e o Parte 03 de 5. Ler o indice + as 5 partes. Leitura parcial = `partial_substrate_read`.

# Parte 03 — Pipelines de CI

Instancia os dominios **(2) Source Control & Delivery Workflow**, **(3) Build, Artifacts & Registry**, **(4) CI & Quality Gates** e a mecanica de **(8) Config, Secrets & Supply Chain**.

## 1. Source control workflow (dominio 2)

- **Trunk-based como default para CD.** Branches curtas + integracao continua em main; feature flags (parte 04 §5) desacoplam deploy de release. Compativel com postura D3 continuous deployment/delivery.
- **Branch protection.** Main protegida: required status checks (os gates §3), revisao obrigatoria, sem push direto.
- **CODEOWNERS** roteia revisao por area em repos multi-time.
- **Conventional commits** quando o release automatizado deriva versao/changelog do historico.
- **Merge queue** serializa merges em repos de alto trafego, mantendo main sempre verde.
- **Anti-padrao — branches longevas em CD trunk-based:** integracao adiada, merge hell. Mitigacao: feature flags + branches curtas.

## 2. Build reproduzivel e build-once (dominio 3)

- **Build-once-promote-many (invariante #1).** O artefato e construido UMA vez no CI e o MESMO digest e promovido por todos os ambientes. Nunca rebuild por ambiente (anti-padrao: divergencia entre staging e prod).
- **Reproducibilidade.** Lockfiles commitados, versoes pinadas, build hermetico quando possivel — mesma entrada, mesmo artefato.
- **Imagens por digest, nao tag mutavel.** Container referenciado por digest imutavel; `latest` e anti-padrao (rollback impossivel, deploy nao-deterministico).
- **Registry versionado** com retencao e imutabilidade; o artefato da versao anterior existe para rollback (parte 04 §2).
- **Rastreio ao commit.** Versao do artefato derivada do commit — dado o que esta em prod, aponta-se o commit exato.
- **SBOM/proveniencia** gerados no build (cruza dominio 8 e security supply-chain).

## 3. Gates de qualidade (dominio 4)

O CI e a fronteira de admissao do codigo. Integra os artefatos de verificacao de outras disciplinas num unico gate de merge:

- **Disparo:** PR + push em main. Nenhuma mudanca sem verificacao.
- **Gates canonicos:** teste (unit/integration/e2e do `impl-executor`), lint/format, type-check, analise estatica (Lente 32 — thresholds de complexity/duplication), gate de seguranca (secret/dependency/SAST scanning — mecanica aqui, requisitos em security).
- **Gate de eval — integracao com `impl-eval-executor`.** Quando ha componente estocastico, o CI **integra** `{slug}-app/ci/eval_workflow.yaml` (materializado pelo `impl-eval-executor`) **sem reescreve-lo** — o `impl-devops` referencia/orquestra esse workflow no pipeline de CI, respeitando os thresholds ja definidos la (regression_rate, cost_per_eval, p95, adversarial_pass_rate). A fronteira e clara: eval workflow e do `impl-eval-executor`; o pipeline de CI que o invoca e do `impl-devops`.
- **Required checks bloqueantes.** Gate que reprova bloqueia merge — nunca advisory. Anti-padrao: check falha mas merge acontece.
- **Caching** de dependencias/build/layers — CI rapido; dev nao pula o CI por lentidao.
- **Flakiness management:** deteccao + quarentena de testes instaveis; nunca mascaramento com retry infinito.
- **Matrix builds** para multi-versao/multi-plataforma quando aplicavel.

## 4. Shape de pipeline (GitHub Actions como referencia concreta)

O protocolo PERMITE citar shapes (Invariante 2). GitHub Actions e a referencia canonica (a escolha concreta e do Stack Gate; sintaxe via Context7):

- **Estrutura:** workflow por gatilho (PR / push main / release); jobs paralelos por dimensao (test, lint, build, security-scan); dependencia entre jobs (`needs`); matrix quando aplicavel.
- **Reusable workflows / composite actions** para DRY entre repos/pipelines.
- **Caching** nativo de deps e build.
- **Concurrency control** para cancelar runs obsoletos do mesmo PR.
- Equivalentes em outros providers (GitLab CI, CircleCI, Buildkite) seguem o mesmo shape logico — o `impl-devops` resolve a sintaxe do provider decidido via Context7.

## 5. OIDC federation e secrets no pipeline (mecanica do dominio 8)

- **OIDC federation > long-lived keys (invariante #3).** O pipeline autentica na nuvem via OIDC (token efemero por run), NUNCA com access keys estaticas armazenadas como secret do CI. Chave estatica vazada = acesso permanente; token OIDC expira. Em AWS, o `impl-devops` consulta o AWS IAM MCP para o trust policy do OIDC provider.
- **Secrets como referencia, nunca valor.** Segredos vivem em secret manager / secret store do CI; o workflow referencia, nunca contem o valor literal. Anti-padrao catastrofico: secret em repo ou log de CI.
- **Secret scanning gate** roda no CI (mecanica); o **requisito** (o que e considerado secret, severidade) vem de security.
- **Config por ambiente injetada em runtime** — o artefato build-once nao carrega config de ambiente; a config e injetada no deploy (parte 04) a partir de config-as-code (parte 02 §4).
- **Least-privilege da role de deploy** — mecanica: a role assumida via OIDC tem escopo minimo. O requisito de least-privilege vem de `security-domains` (authorization-privilege / secrets-key-management).

## 6. Fronteira de execucao do pipeline (v1.83.0+)

Os cinco blocos acima descrevem o que o pipeline **verifica**. Esta secao trata do que faz o pipeline **nao chegar a verificar** — a classe de defeito em que o desenho esta certo, cada passo isolado esta certo, e a execucao morre por um pressuposto que ninguem declarou. Nenhum dos quatro e detectavel por lint de workflow: lints validam sintaxe e estrutura, e **nenhum modela semantica de escopo ou de capacidade**. Estas sao regras para o DESENHO, nao para a ferramenta.

### 6.1 Escopo herdado de configuracao

Um bloco de configuracao padrao de workflow (`defaults`, `env` global, `working-directory` no topo) atinge **todo** passo de execucao do arquivo — inclusive os que nao compartilham o pressuposto que o originou. O caso canonico: um `working-directory` definido no topo porque a maioria dos jobs opera num subdiretorio, e um job posterior sem checkout — ou que opera na raiz — morre **antes da primeira linha util**, com um erro de diretorio inexistente que nao menciona o `defaults` em lugar nenhum.

**Regra:** todo job que declara execucao **sem compartilhar o pressuposto do escopo herdado declara o proprio escopo**, explicitamente, mesmo quando o valor coincide com o herdado. Escopo herdado por proximidade textual e a forma mais barata de acoplar dois jobs que nada tem a ver um com o outro.

**Sintoma observavel:** o job falha no primeiro passo, sempre, e o erro aponta para um caminho que ninguem escreveu naquele job.

### 6.2 Artefato de supressao nao mora dentro do escopo que ele suprime

Uma baseline de scanner (ou allowlist, ou arquivo de exclusoes) que vive **dentro da arvore varrida** e lida pela propria varredura — e se **auto-anula**: os achados que ela suprime reaparecem, agora em dobro, porque o arquivo de supressao contem literalmente os padroes que o scanner procura.

**Regra:**
- Artefato de supressao vive **fora do escopo varrido**, ou entra numa exclusao explicita da propria varredura. Nunca depende de que o scanner "entenda" o proprio arquivo de configuracao.
- **A baseline e acoplada a versao da ferramenta.** Baseline gerada por uma versao e lida por outra "funciona" — nao quebra, nao avisa — com **fingerprints que nao casam**: as supressoes antigas param de suprimir e nenhuma delas e reportada como obsoleta. Toda baseline declara a versao que a gerou, e mudanca de versao da ferramenta exige regeneracao ou verificacao explicita de que os fingerprints ainda casam.

**Sintoma observavel:** o numero de achados **cresce** logo depois de um commit que existia para reduzi-lo; ou uma atualizacao de ferramenta faz achados ja triados voltarem em massa.

### 6.3 Toolchain declarada uma vez

Runtime, versao de linguagem e ferramentas do pipeline vem de um **bloco unico** que o CI instala e o ambiente de desenvolvimento reproduz — arquivo de versao, manifesto de toolchain, lockfile de ferramentas. Duas declaracoes independentes (o workflow instala X, a maquina de quem desenvolve tem Y) **divergem por padrao**, e a divergencia so aparece na execucao: o verde local e o vermelho do CI passam a ser sobre coisas diferentes, e o tempo gasto e todo em reconciliar ambiente em vez de corrigir o defeito.

**Regra:** uma unica fonte de verdade de toolchain por repositorio; o workflow **le** essa fonte em vez de repetir a versao literal. Repetir a versao em dois lugares nao e redundancia defensiva — e duas verdades esperando para divergir.

### 6.4 Smoke de instalacao exercita CAPACIDADE, nao existencia

`ferramenta --version` responde por um atalho, um involucro, um binario parcialmente instalado ou uma versao que nao tem o subcomando que o passo seguinte usa — e **passa**. O comando real falha um passo depois, com a causa **deslocada** do ponto onde ela nasceu: o erro reportado e do passo que usou a ferramenta, nao do passo que a instalou, e a investigacao comeca no lugar errado.

**Regra:** todo passo de instalacao em CI prova a **capacidade que o passo seguinte usa** — nao a existencia do binario. Instalou para compilar, compila algo minimo; instalou para validar, valida um arquivo conhecido; instalou para publicar, faz uma operacao de leitura autenticada contra o destino real.

**Corolario — referencia resolvida contra o provedor.** Quando a sintaxe de uma referencia externa e valida mas o alvo pode nao existir (uma acao reutilizavel, uma imagem, uma tag), a referencia e resolvida contra a **API do provedor** no momento em que o workflow e escrito. Sintaxe valida e afirmacao sobre a forma; existencia e afirmacao sobre o mundo, e nenhum lint faz a segunda.

> **Fronteira com a Parte 01:** a paridade entre ambientes (invariante 5) e da Parte 01. Esta secao trata do ambiente **do proprio pipeline**, que nao e um dos ambientes do produto e por isso escapava das duas.

> **Fronteira com Security (v1.45.0+):** esta parte possui a MECANICA (como o OIDC federa, como o scan roda, onde a config e injetada). Os REQUISITOS de hardening (o que o scan deve exigir, o escopo minimo da role, postura SLSA) vivem em `security-production-protocol` parte 04. Cross-referenciados; nenhum duplica o outro.

> **Fronteira com Parte 04:** o que acontece DEPOIS do gate verde (promotion, CD, rollback) esta na Parte 04. Esta parte cobre o que gateia a mudanca ANTES do merge/deploy.
