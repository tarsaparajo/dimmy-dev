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

## O carimbo `decidido_por` — o rastro que a fronteira torna possivel (v1.101.0+)

A fronteira separa **quem propoe** de **quem decide**. Isso resolve o defeito estrutural (o agente nao para) e abre uma pergunta que antes nao tinha como ser respondida: *desta decisao gravada, quem escolheu?*

O `_dag.md` ja carregava `decided_by`. Ele era escrito **pelo mesmo ator nos dois casos** — quando o operador escolheu no portao e quando o eixo caiu no default da regra 2 —, e os dois arquivos resultantes eram **byte-identicos**. Um campo que nao distingue os dois casos nao registra nada; ele apenas parece registrar.

**`decidido_por` e a coordenada que faltava, com exatamente dois valores:**

| Valor | Quando | O que significa para quem le depois |
|---|---|---|
| `operador` | a escolha atravessou o portao humano (o orquestrador colheu e re-invocou com ela) | a decisao foi **tomada** |
| `agente_default` | o agente aplicou recomendacao, primeira opcao ou heuristica **sem** o portao | a decisao foi **assumida** |

**Onde ele vale:** todo artefato produzido por agente sob portao — eixos do `_dag.md`, ADRs dos dois gates, decisoes do `abstraction-foresight`.

**O que ele destrava.** Contadores agregados (`axes_default_assumed`) dizem **quantos**; `decidido_por` diz **quais** — que e o que o operador precisa quando volta a revisar. E ele fecha um caso que os agregados nao alcancam: um eixo `agente_default` que atravessa dois gates e chega a implementacao e **uma decisao de produto que ninguem tomou**, e ate aqui nada a distinguia de uma decidida.

> **Um campo cujo valor nao depende de quem o escreve nao carrega informacao.** Foi o que aconteceu com `decided_by`, e a fronteira e o que permite corrigi-lo: **quem escreve na re-invocacao sabe se a decisao veio de fora**, porque ela chegou como entrada.

## Lint: parada humana declarada sem o contrato (v1.101.0+)

A Categoria AB do `plugin-coherence-check` (v1.88.0) pega o **imperativo**: *"Apresentar ao operador"*, *"Aguardar decisao"*. Ela nao pega o caso simetrico, que e o que sobrou depois da limpeza: **o agente que menciona um portao humano — corretamente, no descritivo — e nao diz de quem ele e.**

Isso importa porque a mencao descritiva e **permitida e desejavel** (a v1.88.0 diz isso explicitamente). O risco e que ela seja lida como instrucao por quem executa: *"human-gate obrigatorio"* numa lista de principios, sem uma frase dizendo **onde** o portao vive, e indistinguivel de uma ordem.

**`agent_human_stop_without_contract`** (`medium`): o documento do agente menciona portao humano (`human-gate`, `aprovacao do operador`, `decisao do usuario`) e **nao** declara a fronteira de invocacao (bloco `> **Fronteira de invocacao...**` ou referencia explicita a este protocolo). Cura: uma frase. Nao e o mesmo defeito que `agent_declares_human_gate` (`high`, imperativo) — e a lacuna de **quem e o dono**, e ela mede a distancia entre a doutrina e a sua cobertura.

**A medida que motivou o lint:** a v1.88.0 alcancou **48 de 88** agentes, e os 40 restantes nao eram um resto aleatorio — entre eles estavam **os quatro portoes, o git-ops, o migrate-project e o self-improve**, isto e, exatamente os agentes que **existem para decidir**. Uma correcao aplicada onde ela e barata e omitida onde ela e cara nao e cobertura parcial: e a parte que menos importa.

## Referencias

- `_core/PLUGIN_BRIEFING/release-narrative/` (apendice append-only por faixa de versao, **fora** do conjunto coeso desde a v1.91.0) — a narrativa da release que fechou a classe (faixa `05-v1.80.0-a-v1.86.0.md`).
- `agents/transversal/project-structure-curator.md` — o caso que motivou o protocolo.
- `hooks/brain_rebuild.py` — `root_agents_md_stale`, o detector da promessa nao cumprida.

## Escrita concorrente na mesma arvore (v1.126.0+)

O desenho e explicito e correto: o agente escreve, o orquestrador conduz o gate, e esta fronteira estabelece a separacao. **Nada, porem, declara que a arvore esta SOB ESCRITA.**

Medido: um agente de refresh gravava **17 arquivos em background**. Durante a escrita, o operador commitou **outro** trabalho na mesma arvore com `git add -A`. O commit **capturou sete arquivos do agente em voo**, sob uma mensagem que fala de tema diferente — e **um dos arquivos ficou partido entre dois commits**: o cabecalho num, o corpo da secao nova no outro.

**Nada se perdeu, e e isso que torna o defeito insidioso:** nenhuma verificacao falha. O sintoma aparece **meses depois**, quando alguem procura no historico **quando uma decisao foi tomada** e a encontra sob uma mensagem sobre outra coisa. E o remedio obvio e pior que o problema: um rollback seletivo do commit contaminado **levaria junto metade do trabalho legitimo**.

**Protocolo — barato, e e de contrato, nao de codigo:**

> Um agente que grava em background **declara os caminhos que vai tocar antes de comecar**, e o orquestrador **exclui esses caminhos de qualquer `git add`** ate receber a conclusao. Quando a exclusao nao for possivel, o commit **declara no corpo** que houve escrita concorrente e quais caminhos podem ter sido capturados.

**E a regra simples, que resolve a maioria dos casos:**

> **`git add -A` e proibido enquanto houver agente em background com escrita declarada.** O `git add <paths>` explicito e o default correto, e o custo dele e **uma linha mais longa**.

*O dano aqui e a RASTREABILIDADE — que e precisamente o que o resto deste plugin existe para proteger.*
