# Fronteira de Invocacao — o que um SUBAGENTE nao pode fazer (v1.88.0+)

**Tipo:** Protocolo canonico.
**Consumidores:** toda skill que aciona agente; todo agente com fluxo declarado; `self-improve`; `plugin-coherence-check`.
**Introduzido em:** v1.88.0.

---

## O problema, na forma em que ele aparece

Um subagente executa e **retorna texto**. E so isso. Ele nao despacha outro subagente, nao resolve slash command, e nao suspende para receber resposta humana. Nada disso e limitacao de implementacao a ser contornada: e a forma do harness.

Ainda assim, o plugin acumulou instrucoes que pedem exatamente essas tres coisas — e todas falham **em silencio**, porque o agente termina com sucesso, reporta sucesso, e o passo simplesmente nao acontece. Nao ha erro, nao ha aviso, nao ha diferenca observavel no relatorio de entrega.

**A manifestacao mais cara foi medida em campo: o mapa raiz de um projeto, que se declara "mantido automaticamente", foi atualizado a mao em SETE operacoes estruturais consecutivas**, com seis capacidades diferentes, e o `/brain-map rebuild` fechou limpo em todas elas. O sub-passo de curadoria e instruido **dentro** do agente `brain-map` — que e ele proprio um subagente. Nao havia como acontecer.

---

## As tres formas, em ordem de gravidade

| Forma | O que se pede | Como falha |
|---|---|---|
| **Suspender para humano** | portao bloqueante declarado no fluxo do agente | **Invisivel.** O agente nao para; ele **segue e grava**. O artefato e materializado sem que o operador tenha visto o que seria gravado, e a gravacao bem-sucedida nao sinaliza nada |
| **Invocar outro subagente** | "apos X, invocar o agente Y" | Silenciosa. O passo nao ocorre; o efeito prometido nunca aparece |
| **Resolver slash command** | "aciona `/brain-map rebuild`" | Silenciosa. Slash command e despacho voltado ao operador, resolvido no laco principal |

A primeira e a pior porque **nao tem caminho degradado**. Invocar outro agente ao menos falha de forma detectavel por quem procure o efeito; suspender para um humano nao acontece, e o agente **continua**.

---

## A regra

> **O documento do AGENTE descreve o que o agente faz. Portao humano, invocacao de outra capacidade e comando de barra sao do ORQUESTRADOR — e vivem na SKILL, que e o documento que o orquestrador le.**

O agente e um trabalhador com um contrato de entrada e um contrato de saida. Quem sequencia e quem conversa com o operador e o laco principal.

### O contrato de duas invocacoes (para portao humano)

Quando o preview precisa vir do agente — e precisa, porque e ele que tem o conteudo —, a forma correta **nao** e suspender. E:

1. o agente **retorna o preview como resultado** e **nao grava**;
2. o orquestrador apresenta, colhe a decisao do operador;
3. o orquestrador **invoca o agente uma segunda vez**, com a aprovacao como entrada.

Duas invocacoes, nenhuma suspensao. O agente permanece uma funcao: entra contexto, sai texto.

### Onde cada instrucao vive

| Instrucao | Documento |
|---|---|
| "apresentar o preview e capturar a decisao" | **SKILL** (passo do orquestrador) |
| "produzir o preview e devolve-lo sem gravar" | **AGENTE** (contrato de saida) |
| "apos o agente retornar, rodar `/brain-map rebuild`" | **SKILL** |
| "apos o agente retornar, invocar o agente Z" | **SKILL** |
| "materializar em {path} conforme {schema}" | **AGENTE** |

### Quando a promessa nao pode ser mecanizada, ela precisa de detector

Uma automacao declarada e nao executada e pior que ausencia de automacao, porque o operador **confia** nela. Enquanto a mecanizacao nao existir, a promessa carrega um finding que dispara quando ela nao se cumpre — foi o caminho adotado para o mapa raiz (`root_agents_md_stale`, v1.85.0). **Toda promessa de automacao precisa de um detector de descumprimento.**

---

## Anti-padroes nomeados

- **O portao no lugar errado.** Um `human-gate bloqueante` declarado no corpo do agente. Quando "funciona", funciona por interpretacao — o orquestrador leu a skill e entendeu que a instrucao do agente era, na verdade, endereçada a ele. Quando nao funciona, o artefato e gravado sem preview.
- **O pre-gate com dois donos.** O mesmo portao declarado na skill (passo 1) **e** no agente (passo 4). Numa execucao ele roda duas vezes; noutra, nenhuma — e a declaracao de que ele "bloqueia" e prosa sem mecanismo.
- **A instrucao endereçada a quem nao pode executa-la.** O hook emite, a cada arquivo editado, "invoque `/brain-map reverse-link-only`". A forma e valida; o **destinatario** e que pode estar errado — se quem edita e um subagente, ele nao invoca comando nenhum, e o operador recebe dez lembretes da mesma acao que so precisa acontecer uma vez, no fim. Ruido que treina o leitor a ignorar o aviso.

---

## Verificacao

`plugin-coherence-check` audita: nenhum documento de `agents/` contem `human-gate bloqueante`, "invocar o agente", ou invocacao de slash command como **passo do proprio fluxo**. Referencia descritiva ("a skill apresenta o preview ao operador") e permitida e desejavel — o proibido e o **imperativo endereçado ao agente**.

---

## Referencias

- `_core/PLUGIN_BRIEFING/release-narrative/` (apendice append-only por faixa de versao, **fora** do conjunto coeso desde a v1.91.0) — a narrativa da release que fechou a classe (faixa `05-v1.80.0-a-v1.86.0.md`).
- `agents/transversal/project-structure-curator.md` — o caso que motivou o protocolo.
- `hooks/brain_rebuild.py` — `root_agents_md_stale`, o detector da promessa nao cumprida.
