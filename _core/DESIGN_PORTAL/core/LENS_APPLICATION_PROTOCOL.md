---
portal_version: "1.0.0"
role: application_method
consumed_by: [brand-method, art-direction-method, image-prompt-craft, wireframe-method]
---

# LENS_APPLICATION_PROTOCOL — Arquetipo como Lente, Nunca Estencil

O contrato canonico de COMO um arquetipo do DESIGN_PORTAL e aplicado. Consumido por toda skill de metodo do grupo de Design antes de projetar qualquer decisao a partir de um arquetipo. Este arquivo garante que a mesma lente, aplicada a dois projetos, produza dois resultados originais — e da as varreduras mecanicas que provam isso.

---

## 1. A tese

Um arquetipo e uma **gramatica expressiva** — um jeito de organizar forma, ritmo, cor, movimento — nao um resultado pronto. A entrada da projecao e a SUBSTANCIA do projeto (o que o briefing, o brand-brief e as decisoes ja aprovadas dizem sobre esta marca especifica). A lente e a operacao. A saida e a identidade unica deste projeto expressa NAQUELA gramatica.

```
substancia-do-projeto  ──[ lente = arquetipo ]──>  identidade-original-deste-projeto
```

Se voce troca a substancia (outro briefing) e mantem a lente, o resultado DEVE mudar. Se nao muda, a lente virou estencil — anti-padrao bloqueante.

## 2. Anatomia fixa de um arquivo de arquetipo

Todo arquivo de arquetipo (em qualquer familia) segue esta anatomia. Escrever um arquetipo fora dela e drift de portal.

```markdown
---
portal_version: "1.0.0"
family: brand | logo | page-paradigm | motion | imagery
archetype: <slug-do-arquivo>
---

# <Nome do Arquetipo>

## Identidade narrativa
Um a dois paragrafos que descrevem o CARATER da gramatica — o que ela faz sentir,
que tensao ela resolve. Prosa, presente do indicativo, assertiva.

## Sinais de adequacao
Quando esta lente serve (e quando NAO serve). Os mesmos sinais que resumem
o descritor de 1 linha no _index.md, aqui expandidos com o porque.

## Gramatica
O como. Para brand/logo/imagery: composicao, relacao de cor, carater tipografico,
tratamento. Para page-paradigm/motion: fisica, timeline, easing personality,
comportamento de scroll. Concreto o suficiente para dirigir, abstrato o suficiente
para nao carimbar (SEM hex, SEM nome de fonte, SEM nome de lib).

## Calibracao no espectro
Onde esta lente cai nas dimensoes do espectro de expressividade
(DESIGN_TAXONOMY §2) — e quais dimensoes ela deixa em aberto para a
substancia do projeto preencher.

## Modos de falha
Como esta gramatica degrada quando mal aplicada (o kitsch especifico dela).
Serve de alerta ao agente e de checklist a verificacao editorial.

## Ancoras de projecao (o contrato anti-template)
As 3-5 dimensoes em que a projecao DESTE arquetipo DEVE divergir de projeto para
projeto — e a ancora do briefing/brand que decide cada uma. Ex.: "a densidade
tipografica projeta a POSTURA competitiva do briefing"; "a temperatura de cor
projeta o TEMPERAMENTO da big idea". Sao estas ancoras que a tabela de
rastreabilidade (§4) preenche.
```

## 3. O metodo de projecao (5 passos)

1. **Casar a lente.** Ler o `_index.md` da familia, casar descritores contra a substancia, selecionar <= 3 candidatos. Carregar so os casados.
2. **Ler as ancoras de projecao** do(s) arquetipo(s) casado(s). Estas sao as dimensoes que voce e OBRIGADO a projetar da substancia — nao herdar do arquetipo.
3. **Projetar cada ancora** a partir de um trecho literal da substancia do projeto (briefing, brand-brief, product-defense). Nunca da lente. A lente diz a GRAMATICA; a substancia diz o CONTEUDO.
4. **Escrever a decisao** na gramatica da lente, com a substancia projetada. Presente do indicativo, decisao narrada (nunca "poderia ser").
5. **Registrar a rastreabilidade:** cada decisao maior aponta para a ancora literal da substancia que a gerou (§4). Decisao sem ancora de substancia = decisao herdada da lente = finding.

## 4. Tabela de rastreabilidade (obrigatoria em toda saida)

Todo substrato que aplica arquetipos fecha com uma tabela de rastreabilidade:

| Decisao | Ancora de projecao | Trecho literal da substancia |
|---|---|---|
| `<a decisao tomada>` | `<qual ancora do arquetipo>` | `<citacao do briefing/brand-brief/product-defense>` |

Regra bloqueante: se a coluna "Trecho literal da substancia" cita a LENTE (o arquivo de arquetipo) em vez da substancia do projeto, e finding `decision_anchored_in_lens` — a decisao foi herdada do estencil, nao projetada. Toda decisao maior precisa de uma linha; linha sem trecho de substancia nao passa.

## 5. Varreduras mecanicas anti-template (as garantias)

Cada skill de metodo roda estas varreduras antes de sugerir `/canonize`. Todas devem ZERAR.

1. **Vazamento de slug de arquetipo.** Grep dos slugs e rotulos de arquetipo do DESIGN_PORTAL (nomes de arquivo, titulos) no substrato materializado do projeto = zero. O usuario nunca ve "swiss-restrained" ou "pinned-scrubbed-scenes" — ve a decisao projetada, nao a mecanica da lente.
2. **Vazamento de meta-discurso.** Grep de termos de recomendacao/tentativa (`recomendo`, `sugiro`, `poderia`, `talvez`, `uma opcao`, `depende de`) = zero. Decisao narrada, nao oferecida.
3. **Vazamento de stack/lib** (para art-direction/motion). Grep de marcas de biblioteca e propriedades de plataforma = zero (o substrato e cego a stack).
4. **Markers de escrita orfaos.** Grep do marcador de continuacao (`<!-- ===CONTINUA=== -->`) = zero no documento final.

> **O documento de verificacao esta FORA do escopo das varreduras que ele reporta (v1.87.0+).** O `_verification.md` existe para **relatar** estas varreduras — nomeando os termos procurados e citando as ocorrencias corrigidas. Ele nao consegue fazer isso sem conter os proprios termos: um relatorio que registra ter removido `recomendo` precisa escrever `recomendo`. A regra material e que o substrato nao **ofereca** alternativas; um relatorio que **registra** ter removido ofertas cumpre a regra ao quebrar a letra dela.
>
> Sem esta exclusao declarada, restavam tres saidas e as tres eram ruins: rodar e reportar acerto (relatorio internamente inconsistente), rodar excluindo sem declarar (varredura silenciosamente enfraquecida), ou parafrasear os termos e perder a precisao do registro — que e justamente o que o documento existe para ter.
>
> **A exclusao deve constar do proprio `_verification.md`**, numa linha, para que quem o leia saiba que ela e deliberada e nao um esquecimento. Ela vale **apenas** para o documento de verificacao, e **apenas** para os termos que ele esta relatando.
5. **Costura do inventario.** Todo nome nomeado (element key, nome de cor conceitual, enum) aparece byte-identico em todas as suas ocorrencias. Divergencia de grafia = finding de costura.
6. **Ancoragem de decisao.** Toda linha da tabela de rastreabilidade (§4) tem trecho de substancia real; nenhuma ancora na lente. Quebra = finding **`decision_anchored_in_lens`** (`high`, bloqueante) — declarado no enum de `schemas/quality/portal-review-schema.md` e emitido pelo `portal-reviewer` §4 **(v1.145.0+)**. *Ate a v1.144.0 esta regra era descrita como bloqueante e o identificador nao existia em enum nenhum — uma regra bloqueante cujo finding nenhum schema admite nao bloqueia: e prosa com aparencia de controle.*

> Falsos positivos existem (ex.: "continuamente" contem "continua"): investigar cada acerto antes de corrigir — mecanica primeiro, edicao depois, como no product-vision-narrative.

## 6. O teste dos dois projetos (verificacao de conceito)

A prova final de que a lente nao virou estencil: **dois projetos que escolhem o mesmo arquetipo produzem tabelas de rastreabilidade que ancoram em substancias diferentes e resultados visivelmente distintos.** Se as duas saidas sao intercambiaveis, a projecao falhou — o agente aplicou o arquetipo como template, ignorando a substancia. Este teste e o criterio de aceitacao de qualquer evolucao dos catalogos.

## 7. Referencias de inspiracao externa (print/link do operador)

Quando o operador fornece uma referencia visual (protocolo detalhado em `art-direction-method`), ela entra por este mesmo funil, com uma salvaguarda extra:

- A referencia e destilada em NIVEL DE ARQUETIPO (qual paradigma de pagina, quais arquetipos de motion, qual arquetipo imagetico ela exemplifica) — nunca copiada.
- O destilado vira ENTRADA do passo 1 (casamento de lente), nao saida.
- Cores, paleta e conteudo do resultado ancoram SEMPRE na marca do projeto (`03-brand-decisions.md`), nunca na referencia. Uma decisao que ancora na referencia (cor, layout literal) sem ordem explicita do operador e finding `decision_anchored_in_reference`.
- Copia literal so sob ordem explicita do operador, registrada como decisao rastreavel.

O papel da referencia e calibrar a lente (dizer "gostei desta gramatica"), como um diretor de arte que entende o sentimento do cliente e cria o original — nunca substituir a criacao.
