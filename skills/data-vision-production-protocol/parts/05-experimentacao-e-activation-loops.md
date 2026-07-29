---
parent: skills/data-vision-production-protocol/SKILL.md
split_axis: parts
discriminator: 05-experimentacao-e-activation-loops
must_read_together_with:
  - skills/data-vision-production-protocol/SKILL.md
  - skills/data-vision-production-protocol/parts/01-contratos-e-evolucao-de-schema.md
  - skills/data-vision-production-protocol/parts/02-pipelines-e-quality-gates.md
  - skills/data-vision-production-protocol/parts/03-instrumentacao-e-taxonomia-de-eventos.md
  - skills/data-vision-production-protocol/parts/04-retencao-tiering-e-lineage-operacional.md
reading_contract: fragment_of_cohesive_set
---

> **FRAGMENTO do conjunto coeso `cs-data-vision-production-protocol`.** Parte 05 de 5. Ler o índice + as 5 partes. Leitura parcial = `partial_substrate_read`.

# Parte 05 — Experimentação e Activation Loops

Instancia os domínios **(7) `experimentation-readiness`** e **(8) `analytical-activation-loop`**.

## 1. Assignment e atribuição — o wiring

- **A atribuição é um evento de primeira classe**, emitido no momento em que o sujeito é exposto à variante: id do experimento, variante, unidade de aleatorização (usuário, conta, dispositivo, sessão), timestamp e superfície. Sem evento de exposição não há análise — há suposição sobre quem viu o quê.
- **Aleatorização determinística por hash** da unidade + id do experimento: a mesma unidade recebe sempre a mesma variante, sem consulta de estado, e o resultado é reproduzível em qualquer superfície.
- **Unidade consistente com a métrica.** Aleatorizar por sessão e medir retenção por usuário quebra a inferência; a unidade é declarada junto do experimento e verificada.
- **Fronteira com feature flags (Lente 9):** a plataforma de flags entrega a **variação**; o experimento acrescenta a **aleatorização registrada e a análise**. Flag sem evento de exposição é um lançamento faseado, não um experimento — confundir os dois é o anti-padrão mais comum aqui. A *modelagem* de flags/entitlements é da **Lente 9**; aqui é o wiring da exposição.
- Exposição também é evento da taxonomia da Parte 03: mesmo envelope, mesmo contrato de identidade.

## 2. Guardrails em produção

- **SRM (sample-ratio mismatch) é monitor contínuo, não checagem final.** A proporção observada entre variantes é comparada à esperada durante toda a execução; divergência significativa **invalida o experimento** e dispara alerta — a causa quase sempre é o wiring (bot, cache, falha de emissão numa superfície), não o acaso.
- **Guardrail metrics** declaradas antes de começar: latência, taxa de erro, receita, churn, volume de suporte. Elas não medem o sucesso da hipótese; elas dizem quando parar mesmo que a métrica-alvo esteja ganhando.
- **Kill do experimento é caminho testado**: desligar a variante restaura o comportamento de controle sem deploy, e o kill é registrado com motivo e timestamp. Experimento sem botão de desligar é mudança em produção com nome bonito.
- **Fronteira:** *quais* guardrails e *qual* limiar são decisão de produto/método (Lente 26 + postura); aqui é o mecanismo que os observa e age.

## 3. A disciplina de não espiar

- **O método estatístico é da Lente 26** (teste sequencial, correção, poder, CUPED, inferência causal). Aqui é o **mecanismo operacional** que impede o erro clássico de parar ao ver significância:
  - Duração e tamanho mínimo de amostra **declarados na criação** do experimento, junto da hipótese e da métrica primária.
  - O resultado da métrica primária **não é exibido antes do critério de parada** — o painel durante a execução mostra saúde (SRM, volume, guardrails), não o placar.
  - Parada antecipada é **operação declarada com motivo registrado**, e só é estatisticamente válida sob o método sequencial que a Lente 26 tenha escolhido.
- **Registro imutável do experimento**: hipótese, métrica primária, guardrails, unidade, duração planejada e data de decisão ficam gravados antes do início. É isso que distingue análise de narrativa construída depois.

## 4. Reverse-ETL e ativação com contrato

- A sincronização do plano analítico de volta ao operacional (CRM, marketing, in-app, atendimento) é **fluxo contratado como qualquer outro**: contrato do dado sincronizado (Parte 01), teste de qualidade antes de sair (Parte 02), lineage emitido (Parte 04).
- **A sincronização é idempotente e incremental** por chave estável, com dead-letter para o registro que o destino rejeita — e com o volume de rejeição monitorado, porque destino de terceiro falha em silêncio.
- **A regra da fonte-fantasma da verdade:** o dado que volta ao plano operacional é **derivado e marcado como tal** (origem, timestamp de cálculo, versão do modelo/segmento). Um score computado no warehouse e escrito de volta numa coluna indistinguível do dado transacional vira, em poucos meses, uma segunda verdade que ninguém sabe explicar. O plano operacional continua dono do fato; o analítico empresta o cálculo.
- **Escrita de volta nunca altera dado de origem** — coluna/tabela derivada separada, com o caminho de recomputação conhecido.

## 5. Latência e frescor do loop

- Cada loop de ativação declara o **frescor exigido**: um segmento de campanha tolera horas; uma decisão in-app tolera minutos; um limite de risco não tolera lote noturno.
- **Frescor é medido do fato à ação** (evento -> plano analítico -> cálculo -> destino -> efeito), não só da última execução do job — e o alerta dispara sobre a idade do dado no destino, com o dono da Parte 02.
- **Quando o frescor exigido é menor que o ciclo possível, o mecanismo está errado**: o caminho é o plano operacional decidir com o dado que ele já tem, não o loop analítico fingir tempo real. Essa escolha é declarada, não descoberta em incidente.

**Foresight (por domínio):** algum experimento em produção hoje tem exposição registrada, ou se está inferindo quem viu a variante? Qual insight morre num dashboard sem nenhum caminho automático de volta ao produto? Existe alguma coluna operacional escrita por um job analítico que já virou fonte-fantasma da verdade?

> Para detalhamento na modelagem (Lente 26 — Analytics + Lente 9 — Variability + Lente 12 — Integrations): o método estatístico, a plataforma de experimentação e o metric tree são da Lente 26; feature flags e entitlements são da Lente 9; os destinos concretos de ativação e seus contratos de integração são da Lente 12.
