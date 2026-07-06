---
parent: skills/langchain-langgraph-practices/SKILL.md
split_axis: parts
discriminator: 03-human-in-the-loop-e-persistencia
cohesive_set_id: cs-langchain-langgraph-practices
must_read_together_with:
  - skills/langchain-langgraph-practices/SKILL.md
  - skills/langchain-langgraph-practices/parts/01-tools-e-orquestracao.md
  - skills/langchain-langgraph-practices/parts/02-workflow-estado-e-grafo.md
  - skills/langchain-langgraph-practices/parts/03-human-in-the-loop-e-persistencia.md
  - skills/langchain-langgraph-practices/parts/04-confiabilidade-e-guardrails.md
  - skills/langchain-langgraph-practices/parts/05-eval-observabilidade-e-lock.md
  - skills/langchain-langgraph-practices/parts/06-crosswalk-9-dimensoes.md
reading_contract: fragment_of_cohesive_set
---

> **AVISO — Este arquivo e fragmento.** Fragmento `03-human-in-the-loop-e-persistencia` do conjunto coeso `cs-langchain-langgraph-practices`. Lido isolado, e doutrina parcial. Indice em `skills/langchain-langgraph-practices/SKILL.md`. **Lembrete de nivel:** agnostico de termos exatos de API — nomes concretos resolvidos em runtime via Context7.

# Parte 03 — Human-in-the-Loop e Persistencia

> Instancia as dimensoes **Communication** (falar com humanos), **Permission** (gates HITL), **Memory** (estado persistente) e **Observability** (replay) do harness canonico + a Camada Transversal **T.0 Human Oversight** (System Planes).

## 1. Human-in-the-loop — o humano como tool

Um dos motivos de peso para escolher o ecossistema de grafo com estado: o **human-in-the-loop (HITL)** ja e uma capacidade embutida, feita com workflow com estado. Modelo mental canonico: **o humano e uma tool**. Uma tool normal sai para *buscar* informacao no mundo; a tool de HITL "vem ate o humano" buscar uma decisao — "essa acao e para mim mesmo confirmar?".

Exemplo conceitual: num grafo de onboarding, se alguem preenche o formulario com um email que nao bate com o email da compra, o grafo pausa e pergunta a um humano "autoriza esse cadastro?". Isso e o humano no loop.

## 2. As modalidades canonicas de HITL

Quando o fluxo pausa e consulta um humano, ha quatro modalidades:

| Modalidade | O que faz | Quando usar |
|------------|-----------|-------------|
| **Aprovar** | Executa a acao como proposta pelo agente. | Acao proposta esta correta. |
| **Editar-e-aprovar** | O humano corrige os parametros antes de executar (ex.: o agente gerou um relatorio; o humano ajusta uma inconsistencia e aprova o envio). | Acao quase certa, precisa de ajuste fino. |
| **Rejeitar** | Bloqueia a acao e registra o motivo. Sem efeito colateral. | Acao indevida. |
| **Responder** | O humano fornece uma informacao que faltava, e o fluxo continua. | Lacuna de contexto. |

**Recomendacao canonica de onde usar HITL:** acoes financeiras, irreversiveis, externas, legais ou com impacto direto no cliente. A regra transversal: **quanto mais autonomia, estado e acao o sistema tem, maior a necessidade de trace, controle e aprovacao.** Nem toda acao deve ser automatica.

**Direcao de mercado:** o desenho se move cada vez mais para decisoes **reversiveis** — quando a acao e recuperavel, o custo do erro cai e a autonomia pode crescer; quando e irreversivel, o humano entra no loop.

## 3. Pausa e retomada — capacidade embutida

Pergunta canonica do checklist de arquitetura confiavel: "consigo **pausar acoes sensiveis**?". No ecossistema de grafo com estado, isso e **naturalmente embutido** — o fluxo pausa num ponto de decisao, espera a resposta humana (ou uma condicao), e **retoma exatamente de onde parou**, sem reprocessar o que ja fez. Fora desse ecossistema, pausa/retomada e um conceito que voce teria de construir a mao.

**Recomendacao:** desenhe os pontos de pausa como nos explicitos do grafo (ganham observabilidade e viram pontos de controle). O melhor encaixe e em **workflows longos / agendados** que pausam e perguntam "voce aprova o que eu fiz?".

> **Nota de runtime (Context7):** o mecanismo concreto de pausar o grafo num ponto e de retomar a execucao com a decisao do humano tem nomes especificos de API que evoluem — resolvidos via Context7 na materializacao/modelagem.

## 4. Persistencia / checkpoint — a base de pausa, retomada e memoria

Para pausar-e-retomar, o estado do fluxo precisa ser **persistido** — este e o conceito de **checkpoint/persistencia**. O estado de cada execucao e salvo, escopado por um identificador de conversa/execucao (o conceito de "thread"), permitindo:

- **Retomada** apos pausa (HITL) sem reprocessar.
- **Memoria** entre passos e entre sessoes (o estado persistido e a memoria do fluxo — cross Parte 02 §5.2).
- **Replay / time-travel** — reconstruir a execucao, voltar a um ponto anterior, depurar (cross Parte 05 — observabilidade).

**Recomendacao de maturidade (dev vs producao):** em desenvolvimento, uma persistencia em memoria basta. Em **producao**, use uma persistencia duravel (backing store real — o conceito de armazenamento persistente por tras do checkpoint). A troca de dev para producao e uma decisao de arquitetura, nao um detalhe.

> **Nota de runtime (Context7):** os nomes concretos dos mecanismos de persistencia (checkpointer em memoria vs. backing stores duraveis, o objeto de configuracao por thread) evoluem e ha varias opcoes de backing store — o agente consumidor resolve os termos e as opcoes atuais via Context7, e a modelagem escolhe o concreto conforme a plataforma decidida no Stack Gate.

## 5. Cross com as camadas do harness

- **Communication (dim. 6):** as modalidades de HITL sao a forma canonica de escalonamento a humano (sub-item "human escalation") e de confirmacao/ack.
- **Permission (dim. 7):** o gate HITL e a expressao concreta do sub-item "HITL gates" — a barreira antes de uma acao sensivel.
- **Memory (dim. 3):** o checkpoint/persistencia instancia "state persistence" e "cross-session memory".
- **Observability (dim. 9):** replay/time-travel instancia "replay/debug".
- **T.0 Human Oversight (System Planes):** o ponto de pausa e o plane de supervisao humana do sistema.

## 6. Anti-padroes

- Acao com efeito colateral irreversivel executada sem gate HITL.
- HITL declarado, mas sem persistencia/checkpoint por tras (nao ha como pausar e retomar de fato — cross com a regra invalida da camada de modelagem).
- Pausa que reprocessa tudo ao retomar (indica ausencia de estado persistido).
- Persistencia em memoria em producao (perde estado em restart).
- Aprovacao humana embutida no prompt em vez de ser no explicito do grafo (sem observabilidade, sem ponto de controle).

> **Para detalhamento na modelagem (Lente 21, camada stack-refinement):** os nomes atuais das primitivas de pausa/retomada e de persistencia, e a escolha concreta do backing store de checkpoint (conforme plataforma do Stack Gate), entram na modelagem via Context7. Esta parte fixa os **conceitos** de HITL e persistencia; a modelagem fixa a **forma concreta**.
