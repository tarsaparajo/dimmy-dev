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
