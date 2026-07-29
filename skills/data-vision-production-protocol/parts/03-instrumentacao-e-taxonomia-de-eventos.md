---
parent: skills/data-vision-production-protocol/SKILL.md
split_axis: parts
discriminator: 03-instrumentacao-e-taxonomia-de-eventos
must_read_together_with:
  - skills/data-vision-production-protocol/SKILL.md
  - skills/data-vision-production-protocol/parts/01-contratos-e-evolucao-de-schema.md
  - skills/data-vision-production-protocol/parts/02-pipelines-e-quality-gates.md
  - skills/data-vision-production-protocol/parts/04-retencao-tiering-e-lineage-operacional.md
  - skills/data-vision-production-protocol/parts/05-experimentacao-e-activation-loops.md
reading_contract: fragment_of_cohesive_set
---

> **FRAGMENTO do conjunto coeso `cs-data-vision-production-protocol`.** Parte 03 de 5. Ler o índice + as 5 partes. Leitura parcial = `partial_substrate_read`.

# Parte 03 — Instrumentação e Taxonomia de Eventos

Instancia os domínios **(2) `product-signal-strategy`** e **(11) `cross-surface-data-consistency`**.

## 1. Tracking plan como código

- A taxonomia vive **versionada no repositório** e é a fonte a partir da qual se **geram os tipos** consumidos pelo código de instrumentação. O caminho é sempre taxonomia -> tipos -> chamada; nunca a chamada primeiro e o documento depois.
- **Evento não declarado não compila** (linguagem tipada) ou **não passa no lint** (linguagem dinâmica): a função de emissão aceita apenas nomes e propriedades do plano gerado. É o mesmo princípio do gate da Parte 01, aplicado à borda de emissão.
- **O plano é revisado como código**, com owner por evento e PR obrigatório para adicionar/alterar. Mudança de significado de um evento existente é breaking change — trata-se como a Parte 01 trata schema.
- **Fronteira:** o *dicionário concreto* (quais eventos este produto tem, qual North Star, qual metric tree) é da **Lente 26**. Aqui é o mecanismo que impede o plano de divergir do código.

## 2. Convenção Object-Action

- Nomenclatura canônica `objeto_ação` no passado (`checkout_completed`, `document_shared`, `subscription_cancelled`) — o objeto primeiro agrupa naturalmente a análise, o verbo no passado marca fato consumado.
- **Regras que o lint aplica:** snake_case, sem verbo genérico (`clicked`, `viewed` isolados), sem nome de tela/componente no nome do evento (a tela é propriedade, não identidade), sem espaço/acento no identificador.
- **Nome de evento é identificador ASCII** — a prosa do plano é acentuada, o identificador não.

## 3. Propriedades obrigatórias e o contrato de identidade

- Toda emissão carrega um **envelope comum obrigatório**: id do evento (para dedup), timestamp da ocorrência (e o de recebimento, separado), versão do schema, superfície de origem, versão do app/build, sessão, e o par de identidade.
- **O contrato de identidade é o mecanismo mais frágil e o mais caro de consertar depois:** `anonymous_id` estável no dispositivo desde o primeiro evento; `user_id` atribuído na autenticação; e um **evento de merge explícito** que declara "este anônimo é este usuário" no momento do login/signup.
- **Regras do merge:** o `anonymous_id` continua sendo emitido junto do `user_id` após a identificação (permite religar histórico); a reconciliação retroativa é operação declarada com janela; logout não reaproveita o anônimo de outro usuário no mesmo dispositivo — anti-padrão que funde duas pessoas numa só.
- Identidade ausente ou inconsistente é **erro de teste de completude** na Parte 02, não uma curiosidade do analista.

## 4. PII-free por design no ingest

- O mecanismo é **não coletar**: a taxonomia declara por propriedade se ela pode conter dado pessoal; a camada de emissão **bloqueia propriedade livre não declarada** (nada de `metadata: { ...tudo }`), e campos de texto livre do usuário nunca entram como propriedade de evento.
- Identificadores diretos (e-mail, telefone, documento, nome) não são propriedade de evento: usa-se a referência opaca (`user_id`) e faz-se a junção no plano analítico, sob o controle de acesso de lá.
- **Um teste do plano roda no CI** procurando propriedade nova com formato suspeito (padrão de e-mail, telefone, documento) declarada como não-sensível.
- **Fronteira explícita:** o **requisito de proteção** (o que é dado pessoal, como é protegido, redaction, controle de acesso) é do `security-production-protocol`; a **obrigação regulatória** (base legal para coletar, consentimento, DSR) é de `/compliance` + `compliance-production-protocol`. Aqui é apenas o **mecanismo de não coletar** na borda de instrumentação.

## 5. Consistência cross-surface

- **O mesmo ato do produto emite o mesmo evento, com o mesmo nome e o mesmo schema, em web, mobile e backend.** A taxonomia é única e compartilhada entre as superfícies — cada superfície consome o mesmo plano gerado, não uma cópia local.
- **Decisão declarada de onde emitir:** ato que muda estado do domínio é emitido **no backend** (fonte confiável, imune a bloqueador e a falha de rede do cliente); ato puramente de interface é emitido no cliente. Emitir o mesmo ato dos dois lados sem dedup por id do evento produz contagem dupla.
- **Paridade verificada, não presumida:** um teste de contrato por superfície (o mobile emite `checkout_completed` com o mesmo envelope que o web) e um monitor de divergência de volume entre superfícies para o mesmo evento.
- **Entidade canônica:** a mesma entidade de domínio referida pelo mesmo identificador em toda superfície — a divergência aqui é o que torna o usuário irreconciliável mais tarde.

**Foresight (por domínio):** qual comportamento mudaria uma decisão de produto e hoje não é emitido por nenhuma superfície? Se um usuário navega anônimo e depois assina, o histórico anterior fica ligado a ele — e o mecanismo que faz isso está implementado ou presumido? Qual propriedade de evento hoje aceita texto livre vindo do usuário?

> Para detalhamento na modelagem (Lente 26 — Analytics + Lente 31 — Surfaces + Lente 3 — Data): o tracking plan concreto, o North Star e a plataforma de product analytics são da Lente 26; o recorte por superfície é da Lente 31; a identity resolution física e o armazenamento do evento são da Lente 3.
