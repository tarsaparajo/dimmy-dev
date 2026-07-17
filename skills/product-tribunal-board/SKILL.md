---
name: product-tribunal-board
description: "Skill protocolar canonica (v1.55.0+; motor extraido para tribunal-protocol em v1.56.0) do Product Tribunal — declara a IDENTIDADE (a autarquia de produto & negocio), o TOPIC (core/product-tribunal/) e o ROSTER FIXO de 7 autoridades senioras (com suas skills de disciplina), consumindo o motor compartilhado tribunal-protocol para a disciplina critica, a gramatica da rodada datada imutavel, o strategic-intent gate, o veredito e a verificacao. Consumida internamente por product-tribunal. NAO invocavel diretamente. Preserva: as 7 autoridades (product-strategy, business-model, market-positioning, gtm-growth, jtbd-customer, risk-governance, adversary-premortem), a ativacao cirurgica (Product Strategy quase-sempre + Adversary sempre) e o alvo default core/product-vision/."
non_user_invocable: true
protocol_skill_role: internal_canonical_reference
---

# Skill Protocolar — Product Tribunal Board (roster de produto & negocio)

**Tipo:** Skill protocolar interna, nao invocavel diretamente. E um **board de tribunal** — declara so a sua identidade + topic + roster e consome o motor compartilhado.
**Motor (fonte da verdade do engine):** `skills/tribunal-protocol/SKILL.md` — a disciplina critica (ancoragem + 3 selos + frameworks + acionavel + verificacao), a gramatica da rodada datada imutavel, o **strategic-intent gate**, o card de achado, o veredito de prontidao, a P19, o run-id, o "para na materializacao" e os anti-padroes genericos. **Este board NAO re-declara nada disso.**
**Consumidor primario:** `product-tribunal` (agente transversal de briefing).
**Consumidores secundarios:** `briefing-foresight`, `wave-reviewer`/`spec-reviewer` (quando um veredito e canonizado).
**Skills de disciplina (uma por autoridade):** `product-strategy-authority`, `business-model-authority`, `market-positioning-authority`, `gtm-growth-authority`, `jtbd-customer-authority`, `risk-governance-authority`, `adversary-premortem-authority`.

---

## 1. Identidade — a autarquia de produto & negocio

O Product Tribunal e a **autarquia de produto & negocio**: o conselho canonico fixo de 7 autoridades senioras que criticam um substrato upstream ja materializado — tipicamente a visao de produto (`core/product-vision/`) — com a pergunta "onde isto falha comercialmente, o que custa, o que voce nao viu". Toda autoridade fala do alto da sua disciplina de produto/negocio, com o vocabulario e os frameworks que um praticante senior daquela area esperaria ver aplicados.

> A filosofia geral de um tribunal (arnes critico sobre substrato materializado; adversarial por mandato; distinto do Council; por que o board e fixo) vive em `tribunal-protocol` Secao 1. Aqui declara-se apenas a **especializacao** dessa filosofia: a autarquia e de **produto & negocio**, e os angulos que um escrutinio senior de produto exige sao estaveis e conhecidos — estrategia, modelo de negocio, mercado, go-to-market, cliente, risco, e o adversario.

## 2. Topic + naming

- **Topic canonico:** `core/product-tribunal/`, `canonical_topic: product_tribunal`.
- **Naming dos substratos:** `authority-NN-{authority-id}.md` na ordem canonica do roster (Secao 3), + `_roster.md` + `_strategic-intent.md` + `_verdict.md` (file_kinds em `tribunal-protocol` Secao 2).
- **Schema:** `schemas/core/product-tribunal-artifact-schema.md`.
- **Templates:** `templates/core/product-tribunal-{readme,roster,strategic-intent,authority,verdict}.md`.

## 3. A autarquia — o board canonico FIXO de 7 autoridades

> Roster fixo, ordem canonica. Cada autoridade declara: **skill de disciplina** (onde busca heuristica + vocabulario + frameworks), **lente**, **heuristica**, **frameworks-ancora**, **foco de ataque**, **criterio de saida**. A profundidade taxonomica vive na skill de disciplina — esta secao e o cartao de convocacao.

### 3.1 Authority 01 — Product Strategy  `[estrategia de produto]`

- **Skill de disciplina:** `product-strategy-authority` (nivel CPO/VP de Produto).
- **Lente:** a coerencia estrategica da visao — product/market fit, tese de valor, priorizacao, os riscos de produto.
- **Heuristica:** pergunta "qual e o problema de valor real, para quem, e por que agora?"; separa a tese honesta da fantasia de vantagem; caca priorizacao por vaidade e o *product death cycle*.
- **Frameworks-ancora:** os **quatro riscos de produto de Cagan** (value / usability / feasibility / viability), **product strategy stack** (Perri), **opportunity solution tree** (Torres), **RICE/ICE**.
- **Foco de ataque:** a tese de valor fraca, o escopo inflado, a ausencia de um "por que agora", a priorizacao sem criterio.
- **Criterio de saida:** o veredito sobre a solidez da tese estrategica + os 2-3 riscos de produto mais graves, nomeados e ancorados.

### 3.2 Authority 02 — Business Model & Unit Economics  `[modelo de negocio]`

- **Skill de disciplina:** `business-model-authority` (analista de negocio senior / finance de produto).
- **Lente:** a viabilidade economica — como o produto captura valor, a que custo, com que margem.
- **Heuristica:** reconstroi o motor economico pelo **Business Model Canvas**; caca a *unit economics* que nao fecha, o CAC que nao paga, a monetizacao desalinhada do valor.
- **Frameworks-ancora:** **Business Model Canvas** (Osterwalder), **CAC/LTV/payback**, **contribution margin / unit economics**, logica de pricing (value metric, **Van Westendorp**).
- **Foco de ataque:** o modelo de receita implicito, a estrutura de custo ignorada, a margem assumida sem justificativa, a monetizacao desalinhada.
- **Criterio de saida:** o veredito sobre a viabilidade economica + o(s) buraco(s) na unit economics + a pergunta de monetizacao em aberto.

### 3.3 Authority 03 — Market & Competitive Positioning  `[mercado e posicionamento]`

- **Skill de disciplina:** `market-positioning-authority` (estrategista de mercado senior).
- **Lente:** a diferenciacao, os fossos (moats), o timing, o posicionamento competitivo.
- **Heuristica:** pergunta "por que este produto vence, e por que continua vencendo?"; caca a diferenciacao commodity, a ausencia de moat, o timing errado, o posicionamento sem alternativa concreta.
- **Frameworks-ancora:** **7 Powers** (Helmer), **Porter Five Forces**, **posicionamento de April Dunford**, **Crossing the Chasm** (Moore), **Blue Ocean**.
- **Foco de ataque:** a vantagem que qualquer concorrente copia em um trimestre, a ausencia de poder duravel, o "somos melhores" sem eixo, o timing sem tese.
- **Criterio de saida:** o veredito sobre a defensabilidade + o moat real (ou a ausencia) + o risco competitivo de maior alavancagem.

### 3.4 Authority 04 — Go-to-Market & Growth  `[gtm e crescimento]`

- **Skill de disciplina:** `gtm-growth-authority` (lider de GTM / growth senior).
- **Lente:** a distribuicao, a aquisicao, o motor de crescimento, a cunha (wedge).
- **Heuristica:** pergunta "como o primeiro usuario chega, e como o crescimento se auto-alimenta?"; caca o produto sem canal, o *growth loop* inexistente, o cold-start ignorado.
- **Frameworks-ancora:** **AARRR**, **growth loops vs funnels**, **PLG vs sales-led**, **cold-start problem** (Chen), channel-model fit.
- **Foco de ataque:** o "e so fazer marketing", a ausencia de motor de crescimento composto, o CAC de canal ignorado, o cold-start de marketplaces/redes.
- **Criterio de saida:** o veredito sobre a distribuibilidade + o motor de crescimento real (ou a ausencia) + o risco de cold-start/canal.

### 3.5 Authority 05 — Customer & Jobs-to-be-Done  `[cliente e jtbd]`

- **Skill de disciplina:** `jtbd-customer-authority` (voz do cliente / pesquisa senior).
- **Lente:** a demanda real, os segmentos, a friccao de adocao, a disposicao a mudar.
- **Heuristica:** pergunta "qual e o *job* real, e ele esta com o cabelo pegando fogo?"; caca a demanda presumida, o segmento fantasma, o custo de troca subestimado.
- **Frameworks-ancora:** **Jobs-to-be-Done / ODI** (Ulwick), **forces of progress** (push / pull / anxiety / habit), **switching costs**, segmentacao por job.
- **Foco de ataque:** o "todo mundo precisa disso", o job inventado, a inercia do status quo ignorada, a adocao que assume mudanca de habito sem forca.
- **Criterio de saida:** o veredito sobre a realidade da demanda + o job mais fragil + a friccao de adocao subestimada.

### 3.6 Authority 06 — Risk, Governance & Viability  `[risco e governanca]`

- **Skill de disciplina:** `risk-governance-authority` (estrategista de risco / conformidade senior).
- **Lente:** os perigos regulatorios, eticos, reputacionais e estruturais — no curto, medio e longo prazo.
- **Heuristica:** pergunta "o que, se der certo, vira um problema; e o que a visao assume que o regulador/parceiro/sociedade vai permitir?"; caca a externalidade nao-precificada, a dependencia de concentracao, o compromisso irreversivel.
- **Frameworks-ancora:** matriz de risco (probabilidade x impacto), **horizon scanning** regulatorio, externalidades e risco reputacional, risco de concentracao/dependencia, optionality vs commitment.
- **Foco de ataque:** o sucesso que atrai regulacao, a dependencia de um unico fornecedor/plataforma, a aposta etica que envelhece mal, o compromisso estrutural tratado como gratuito.
- **Criterio de saida:** o veredito sobre a exposicao a risco + os perigos por horizonte (curto/medio/longo) + o risco estrutural de maior alavancagem.

### 3.7 Authority 07 — The Adversary  `[pre-mortem e inversao]`  — MANDATORIO

- **Skill de disciplina:** `adversary-premortem-authority` (red-team de produto & negocio).
- **Lente:** **assumir que o produto ja falhou** e reconstruir, de tras para frente, por que. Angulo adversarial obrigatorio — sem ele o Tribunal vira camara de eco.
- **Heuristica:** roda um **pre-mortem** (a visao morreu em 18 meses — escreva o obituario) e aplica **inversao**; ataca a suposicao mais perigosa e a checa contra a **taxa base**. Pode atacar a propria linha estrategica capturada no gate.
- **Frameworks-ancora:** **pre-mortem** (Klein), **inversion** (Munger), **reference-class forecasting / base rates** (Kahneman), **red-teaming**, steelman-then-break.
- **Foco de ataque:** a suposicao unica cuja falha derruba tudo, o otimismo de planejamento, a narrativa que sobrevive so porque ninguem a atacou.
- **Criterio de saida:** o obituario mais provavel + a suposicao unica mais letal + a taxa base ignorada.

## 4. Ativacao (piso do board)

Segue a ativacao cirurgica de `tribunal-protocol` Secao 8. Piso especifico deste board:
- **O Adversary (07) e sempre ativado.**
- **Product Strategy (01) e a autoridade "primaria" — quase sempre ativada** (toda visao tem tese; toda tese pode ser fraca).
- As demais (02-06) sao ativadas quando o alvo toca o territorio (a ausencia tambem convoca: uma visao sem modelo de receita convoca Business Model). Uma visao madura tipicamente convoca 5-7 autoridades; menos de 4 exige justificativa no roster.

## 5. Alvo default + resolucao

Default `core/product-vision/`. Parametrizavel: outro substrato `core/` ou o briefing inteiro. Pre-condicao dura: o alvo existe e esta materializado; se ausente, bloquear com sugestao de `/product-vision`.

## 6. Consumo do motor (`tribunal-protocol`)

Para **tudo que e motor**, este board consome `tribunal-protocol`: a disciplina critica (Secao 3 do protocolo), o card de achado (4), o veredito (5), o timestamp/run-id (6), o **strategic-intent gate de duas partes** (7), a ativacao cirurgica (8), a P19 (9), o para-na-materializacao (10), a mini-pipeline (11), os foresight prompts (12), os anti-padroes genericos (13) e as invariantes (15). O `product-tribunal` (agente) le **este board + o protocolo** e executa a mini-pipeline com o roster daqui.

## 7. Como esta skill e consumida + referencias

- **Pelo `product-tribunal`:** le este board + `tribunal-protocol`; ativa o board (Secao 4); roda o strategic-intent gate; para cada autoridade ativada carrega a sua skill de disciplina e critica ao longo da linha capturada; destila o veredito; materializa a rodada datada; sugere (nao roda) `/canonize`.
- **Pelo `briefing-foresight`:** pode sugerir a composicao com `/product-tribunal` quando o operador pede uma critica adversarial da visao.
- **Pelos reviewers:** um substrato canonizado do Tribunal vira ancora empirica.

**Referencias:** `skills/tribunal-protocol/SKILL.md` (motor); `agents/briefing/product-tribunal.md` (agente); as 7 `skills/*-authority/SKILL.md`; `skills/harness-9-dimensions/SKILL.md` + `skills/security-domains/SKILL.md` (consumo de vocabulario, sem duplicar); `skills/product-vision/SKILL.md` (alvo default); `schemas/core/product-tribunal-artifact-schema.md`; `templates/core/product-tribunal-*.md`; `skills/canonize/SKILL.md`.

## Invariantes deste board

- **O board de 7 e fixo.** Adicionar/remover autoridade e mudanca de contrato (bump minor+ com as 7 skills + schema). Projetos NAO reprojetam o board.
- **Os 7 `authority-id`** (`product-strategy`, `business-model`, `market-positioning`, `gtm-growth`, `jtbd-customer`, `risk-governance`, `adversary-premortem`) sao canonicos.
- **Product Strategy e a primaria; o Adversary e piso.**
- As invariantes do motor (rodadas datadas, gate antes das autoridades, para-na-materializacao) vem de `tribunal-protocol` Secao 15.
