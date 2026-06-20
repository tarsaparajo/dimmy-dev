---
description: "Postura canonica de apresentacao das sugestoes do briefing-foresight (v1.14.0+) — declara as 4 invariantes (schema-first, baixa verbosidade, multi-lente contextual, forma emergente) e oferece 3 cartoes arquetipicos de forma como repertorio interno do agente. Skill de referencia, nao invocavel diretamente pelo operador."
argument-hint: ""
allowed-tools:
  - Read
non_user_invocable: true
protocol_skill_role: internal_canonical_reference
---

# /foresight-presentation — Postura Canonica de Apresentacao das Sugestoes do Foresight

## Contexto

Esta skill declara como o agente `briefing-foresight` apresenta sugestoes ao operador. Foi introduzida em **v1.14.0** para nomear e estabilizar a forma de apresentacao **schema-first, multi-lente e de baixa verbosidade** — sem prescrever template rigido.

Nao e skill **invocavel diretamente pelo operador**. E **protocolo de referencia** consumido pelo `briefing-foresight` antes de apresentar sugestoes. O operador interage com foresight via `/foresight`.

## Filosofia

Sugestao do foresight nao e prosa explicativa nem checklist preenchido. E **cartao denso de campos rotulados** que entrega ao operador o **arquetipo da forma** + **angulos contextuais do projeto** — para que o operador compreenda a proposta por multiplas perspectivas em poucos segundos de leitura, sem paragrafo macante.

Forma serve ao projeto, nao ao agente. Cada projeto pede angulos proprios — o repertorio aqui e calibracao, nao gabarito.

## As 4 invariantes

### 1. Schema-first

Cada sugestao abre com um cartao denso de **campos rotulados**, nao paragrafos de prosa. Campos rotulados sao a **forma**; o conteudo emerge do contexto do briefing.

Anti-padroes:
- Paragrafos de explicacao seguidos de uma sugestao no fim.
- Lista de bullets sem rotulo semantico (operador nao sabe qual angulo cada bullet cobre).
- Prosa com adjetivos vagos ("interessante", "promissor", "estrategico") sem ancoragem.

### 2. Baixa verbosidade tecnica

Linguagem tecnica concisa, em portugues quando o operador opera em portugues. Sem paragrafos macantes, sem expansao explicativa redundante. Quando uma frase basta, e uma frase. Quando uma palavra basta, e uma palavra.

Anti-padroes:
- Repetir o que o briefing ja diz (ancoragem deve **citar**, nao **reapresentar**).
- Justificar a sugestao em dois paragrafos quando uma frase ancorada basta.
- Listar trade-offs genericos que valem para qualquer projeto.

### 3. Multi-lente contextual

Cada sugestao expoe **angulos** do projeto — perspectivas distintas pelas quais o operador compreende a proposta. Angulos comuns:

| Angulo | O que entrega |
|---|---|
| **Dominio** | qual bounded context e tocado, como muda |
| **Ator** | quem usa, quem ganha, quem perde |
| **Fluxo** | onde se encaixa em jornada existente |
| **Superficie** | UI, admin, users, notificacao, webhook, API externa — qual ponta atravessa |
| **Risco** | armadilha conhecida ou trade-off explicito |
| **Oportunidade adjacente** | o que essa sugestao abre depois (composability, optionality) |
| **Restricao implicada** | NFR, compliance, custo, complexidade operacional |
| **Vocabulario emergente** | nome ubiquo novo proposto (GDD — bold) |

Regras de selecao:
- **Dois a quatro angulos por sugestao.** Nunca exaustao, nunca menos de dois quando aplicavel.
- **Angulos sao descobertos no briefing atual**, nao prescritos por checklist. Se o briefing nao toca **Superficie** ainda, nao force o angulo.
- **Mistura proposital de angulos.** Uma sugestao que so mostra Dominio + Risco e diferente de uma que mostra Ator + Fluxo + Oportunidade adjacente — escolha que perspectivas servem melhor a **compreensao da sugestao especifica**.

### 4. Forma emergente, nao copia

Os 3 cartoes arquetipicos abaixo sao **repertorio de forma** — o agente os le, internaliza o arquetipo de estruturacao, e **gera saida sob medida ao briefing atual**.

Copia literal de exemplo arquetipico e anti-padrao. Marcadores `{...}` nos exemplos sinalizam onde o conteudo **emerge do briefing**, nunca onde o conteudo deve ser inventado.

## Cartoes arquetipicos (repertorio de forma — nao template)

Os tres arquetipos cobrem **estruturas de produto diferentes** propositalmente, para que o agente calibre forma quando o briefing alvo cai em qualquer um dos contextos.

### Arquetipo 1 — Projeto B2B SaaS com Dominio Identificado

Briefing tipico: produto SaaS com bounded contexts claros, atores definidos, jornada explicita.

```
### Sugestao S1 — Provider Discovery via Marketplace [horizontal | high]

Recorte: catalogo curado de **Provider**s integraveis sem onboarding manual.
Ancoragem: secao "Integracoes Externas" cita "operador adiciona providers caso a caso".
Angulos:
  · Dominio: novo bounded context **Integration Marketplace** — separa catalogo de runtime.
  · Ator: muda perfil do **Tenant Admin** — passa a curar, nao apenas configurar.
  · Risco: abstracao prematura — heuristica "nao abstraia antes do segundo provider real".
  · Vocabulario emergente: **Integration Marketplace**, **Provider Card** (em negrito).
Dependencias: **Provider Abstraction** (Port + Adapter) ja modelada.
Por que faz sentido agora: o briefing menciona 4 providers ja em uso + ambicao "expandir
catalogo continuamente" — segundo provider real existe, abstracao deixa de ser prematura.
```

### Arquetipo 2 — Marketplace ou Plataforma com Multiplos Lados

Briefing tipico: dois ou mais lados de mercado, jornadas paralelas, GTM duplo.

```
### Sugestao S2 — Trust Layer entre Buyer e Seller [transversal | medium]

Recorte: camada de confianca explicita (reputacao + escrow + dispute resolution).
Ancoragem: secao "Atores" descreve **Buyer** e **Seller** mas nao toca confianca entre eles.
Angulos:
  · Ator: introduz papel transversal de **Trust Operator** (humano ou automatizado).
  · Fluxo: insere checkpoint entre "match" e "transacao" nas jornadas existentes.
  · Oportunidade adjacente: viabiliza tier premium "Verified Seller" no **Pricing Model**.
Dependencias: nenhuma — pode coexistir com fluxo atual em modo opt-in.
Por que faz sentido agora: marketplaces sem trust explicit tendem a inflar dispute volume
no segundo ano — sinal no briefing: "queremos escalar para 1k+ sellers".
```

### Arquetipo 3 — Produto Agentic AI com LLM no Caminho Critico

Briefing tipico: produto onde agente LLM toma decisoes ou executa fluxo, fronteira estocastico/deterministico relevante.

```
### Sugestao S3 — Eval Loop com Golden Dataset Versionado [vertical | high]

Recorte: ciclo de avaliacao continuo do **Agent** com dataset evolutivo versionado.
Ancoragem: secao "Agente de Triagem" descreve comportamento mas nao toca calibracao.
Angulos:
  · Fluxo: insere **Eval Gate** entre **Agent** em desenvolvimento e producao.
  · Risco: drift silencioso do **Agent** quando provider de LLM muda modelo subjacente.
  · Restricao implicada: requer infra de versionamento de dataset (DVC, LakeFS, ou similar).
  · Vocabulario emergente: **Eval Gate**, **Golden Dataset**, **Drift Detector** (em negrito).
Dependencias: **Provider Abstraction** do LLM ja modelada (sugerida em S1).
Por que faz sentido agora: o briefing menciona "queremos trocar de modelo conforme custo
benefico" — sem Eval Gate, troca silenciosa quebra comportamento esperado.
```

## Como o agente consulta esta skill

O `briefing-foresight` consulta esta skill **internamente** antes de apresentar sugestoes — especialmente quando:

1. **Primeira invocacao em um projeto** (calibra forma com o arquetipo mais proximo do briefing).
2. **Pedido ambiguo** ("me mostre oportunidades") — agente usa repertorio para garantir multi-lente.
3. **Sugestao tocando area sensivel** (abstracao, multi-side, agentic) — agente busca arquetipo correspondente.

Em rodadas subsequentes do mesmo projeto, o agente reusa calibracao ja feita — nao consulta repetidamente. Skill e referencia, nao gancho de cada turno.

## Anti-padroes operacionais

- **Copia literal de cartao arquetipico.** Forma e referencia; conteudo emerge.
- **Mais de 4 angulos por sugestao.** Sinal de exaustao — operador perde foco.
- **Menos de 2 angulos quando 2+ aplicam.** Sinal de superficialidade.
- **Angulo prescrito por checklist.** Se o briefing nao toca o angulo ainda, nao force.
- **Paragrafo de prosa antes do cartao.** Cartao abre a sugestao; prosa contextual e proibida.
- **"Por que faz sentido agora" generico.** Deve citar sinal especifico do briefing atual.

## Relacao com a estrutura YAML interna do passo 3

O `briefing-foresight` passo 3 (estrutura `foresight_suggestions` em YAML) e **lastro estruturado interno** — preservado para programatica downstream (integracoes futuras, telemetria, schema-first em abstracao). A **apresentacao ao operador** segue esta postura de cartao schema-first compacto.

Os campos do YAML interno (`opportunity`, `rationale`, `advantages`, `risks`, `trade_offs`, `dependencies`, `priority`) mapeiam para a forma compacta da seguinte maneira:

| Campo YAML interno | Onde aparece no cartao |
|---|---|
| `opportunity` | linha "Recorte" |
| `rationale` | linha "Por que faz sentido agora" |
| `advantages` | absorvido nos angulos relevantes (Dominio, Oportunidade adjacente) |
| `risks` | angulo **Risco** |
| `trade_offs` | absorvido em angulo **Risco** ou **Restricao implicada** |
| `dependencies` | linha "Dependencias" |
| `priority` | tag inline no titulo (`[horizontal | high]`) |

YAML interno e devolvido em saida estruturada quando consumidor downstream pede; apresentacao humana usa o cartao.

## Referencias

- `agents/briefing/briefing-foresight.md` (secao "Postura de Apresentacao das Sugestoes")
- `_core/PRODUCT_TAXONOMY_GLOSSARY.md` (vocabulario canonico do GDD)
- `_core/ABSTRACTION/core/TAXONOMY.md` + `_core/ABSTRACTION/core/AXES_CATALOG.md` (quando sugestao toca abstracao)
- `schemas/briefing/abstraction-output-schema.md` (invariantes da saida schema-first em abstracao)

## Versionamento

| Versao | Data | Mudancas |
|--------|------|----------|
| 1.0.0 | 2026-05-29 | Skill introduzida em v1.14.0 do plugin. 4 invariantes + 3 cartoes arquetipicos como repertorio de forma. Referencia consumida internamente pelo `briefing-foresight`. |
