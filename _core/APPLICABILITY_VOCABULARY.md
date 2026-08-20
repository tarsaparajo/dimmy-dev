# Vocabulario de Aplicabilidade — definicao unica (v1.100.0+)

**Tipo:** Protocolo canonico.
**Consumidores:** os **seis** catalogos applicability-gated — `security`, `devops`, `data-vision`, `compliance`, `system-planes`, `harness` — mais o DAG (`decision-axes-gate-schema`, v1.99.0) e toda capacidade futura que decida "isto se aplica?".
**Introduzido em:** v1.100.0, extraindo a doutrina que a v1.94.0 escreveu e **replicou por copia literal**.

---

## Por que a definicao mora aqui

A v1.94.0 concluiu, corretamente, que *"a correcao e do vocabulario, nao de cada catalogo"* — e entao implementou a conclusao por **copia literal do mesmo bloco de ~25 linhas em quatro arquivos separados**. Precisamente o metodo que faz dois ficarem para tras: `system-planes` e `harness` ficaram.

O efeito nos dois de fora e exatamente o que a doutrina descreve: `system-plane-schema.md` **nao tem vocabulario de aplicabilidade nenhum**, e `harness-agent-schema.md` tem so `not_applicable com justificativa` — o binario que a propria doutrina acabara de declarar lossy nos dois lados.

> **Um vocabulario compartilhado replicado em N arquivos nao e um vocabulario compartilhado: e N vocabularios que hoje coincidem.**

## Os tres estados

```yaml
applicability_status: "active | partially_applicable | not_applicable"
inapplicable_areas:                 # obrigatorio quando partially_applicable
  - area: string                    # a sub-area do dominio que NAO se aplica
    reason: string                  # POR QUE — a razao e o conteudo
    revisit_when: string | null     # o que faria a sub-area passar a valer
```

**A aplicabilidade parcial e a REGRA, nao a excecao.** O binario obriga uma escolha que **perde informacao nos dois lados**:

- marcar **`active`** e o que quase todo mundo faz — e ai **a informacao sobre o que NAO se aplica se perde**, e a lente a jusante cobra o que nunca fez sentido cobrar;
- marcar **`not_applicable`** descarta o dominio **por inteiro**, inclusive as sub-areas que de fato valiam — e o registro passa a **negar** algo verdadeiro.

## `revisit_when` separa exclusao de decisao permanente

*"Nao se aplica"* e uma afirmacao sobre o produto **hoje**. Sem gatilho, ela vira uma afirmacao sobre o produto **para sempre** — e a exclusao fica invisivel e permanente **por inercia**, porque ninguem reabre uma decisao que nao declarou quando deve ser reaberta.

No DAG isso e ainda mais consequente (v1.99.0): a decisao **vincula todas as lentes** que consomem o eixo, atravessa os dois gates e chega a implementacao. Medido: **50 eixos de um projeto dependiam de QUATRO fatos de arquetipo**; mudar um deles erraria as 50 respostas **em silencio**.

## `not_applicable` tambem precisa deixar rastro

A estrutura canonica manda **um arquivo por dominio aplicavel**, e os `not_applicable` viram *"linha justificada no README"* — prosa, sem entrada no indice, sem campo, sem detector.

**Um dominio deliberadamente avaliado e excluido fica indistinguivel de um dominio que o agente nunca considerou.** Medido: 4 de 12 dominios nessa condicao numa rodada, com a unica prova de avaliacao sendo uma tabela em prosa que so existia porque a asserção foi escrita a mao.

Por isso: `applicability_status` e a contagem de `inapplicable_areas` **entram no `core_index`**, e o catalogo declara seu cardinal (`catalog_domains_unaccounted` — *o catalogo tem 12, o tema materializou 8; onde estao os outros 4?*).

## A regra que fecha a classe

> **Quando um campo entra num schema, a mudanca nao esta completa ate entrar no AGENTE que o escreve.**

O schema nao e o que o agente executa — o agente executa a propria lista de passos. Um campo que existe no schema e nao existe nos passos **e um campo que nunca e preenchido**, e a divergencia e silenciosa nos dois sentidos: o agente produz artefato binario sem violar nada que o rebuild verifique, e o schema segue prometendo tres estados.

Medido na v1.94.0: o campo chegou ao schema de **4** catalogos e ao agente de **3**.

## Referencias

- `schemas/core/{security,devops,data-vision,compliance}-artifact-schema.md` — os quatro primeiros.
- `schemas/core/{system-plane,harness-agent}-schema.md` — os dois que a copia literal deixou para tras.
- `schemas/gates/decision-axes-gate-schema.md` — o DAG, onde o roster e maior e a decisao e vinculante.

---

## `catalog_domains_unaccounted` — o detector (v1.136.0+)

Ate a v1.135.0 este finding existia **numa unica linha em prosa deste documento**, sem schema, sem agente e sem detector. Medido: **1 ocorrencia no repositorio inteiro.**

> E o proprio caso que o `_core/SELF_VERIFICATION_INVARIANT.md` nomeia: *toda promessa de automacao precisa de detector de descumprimento.* Um finding prometido e nao definido e a forma mais barata de parecer que se cobriu alguma coisa — e o `/plugin-coherence-check` ja tem uma categoria para isso (`finding_promised_not_defined`), que este documento vinha driblando por ser a fonte da promessa.

**Definicao.** Todo catalogo applicability-gated declara seu **cardinal** (`catalog_size`) no header do tema. O detector confronta:

```
catalog_size  ==  itens materializados
                + itens declarados `not_applicable` com razao
                + areas declaradas em `inapplicable_areas[]`
```

**Emite** quando a soma nao fecha: *"o catalogo tem 12, o tema materializou 8, e 4 nao estao em lugar nenhum."*

| Campo | Onde |
|---|---|
| `catalog_size` | header do `README.md` do tema, `derived:from=` o catalogo canonico |
| `accounted_items` | derivado — materializados + `not_applicable` com razao |
| `catalog_domains_unaccounted` | `medium` — o resto |

**Severidade `medium`, e nao `high`.** O item nao-contabilizado pode ser uma omissao ou uma decisao nao registrada, e **as duas se curam do mesmo jeito**: escrevendo a razao. *O finding cobra o registro, nunca a materializacao* — um catalogo com 4 itens legitimamente inaplicaveis e saudavel desde que os 4 estejam declarados.

**Contraprova:** tema que materializou 8, declarou 4 `not_applicable` com razao, e cujo `catalog_size` e 12, sai **calado**.

**Consumidores:** os seis catalogos applicability-gated (`harness` 9 dimensoes, `system-planes` 14 planes, `data-vision` 11 dominios, `devops` 12, `compliance` 12, `security` 12) + `/plugin-coherence-check`.
