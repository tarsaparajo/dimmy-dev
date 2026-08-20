# Protocolo do Reconhecimento — o universo declarado antes do trabalho (v1.128.0+)

**Tipo:** Protocolo canônico do plugin.
**Consumidores:** toda capacidade **generativa** cujo alvo é um substrato grande — `/solution-design`, `/component-orchestration`, as capacidades de estratégia (`/benchmark`, `/stack-strategy`, `/launch-strategy`), `/wave-distill` (v1.133.0+), `/readiness` (v1.134.0+) e `/completeness-audit` (v1.135.0+); os revisores.
**Introduzido em:** v1.128.0.

---

## O enunciado

> **Toda capacidade generativa cujo alvo é um substrato grande DECLARA O UNIVERSO antes de produzir.**
>
> Ela enumera os alvos, e por alvo declara as linhas de investigação. A produção então percorre o registro — **um alvo por rodada, em turnos separados** — e a cobertura é **medida contra o registro**, nunca afirmada.

## O defeito, e por que ele é invisível

Uma capacidade recebe um briefing maduro ou uma visão de produto de vinte e cinco mil palavras e produz **numa passada só**. Quando o substrato cresce, a passada **resume, pula ou aprofunda desigualmente** — e **nada mede a diferença**, porque não existe denominador: *o que a capacidade deveria ter coberto nunca foi declarado.*

E o modo de falha é o pior possível: **a saída parece completa.** Um relatório que cobriu três de onze features não tem aparência diferente de um que cobriu as onze — a menos que alguém saiba que eram onze.

> É exatamente a classe que o `_core/EMPTY_EXTRACTION_INVARIANT.md` e o `_core/VERIFICATION_CONTRACT.md` §5 já resolvem para **detectores**: *"contar as specs de um diretório e declarar cobertura sobre elas é contar o próprio conjunto — o denominador tem de vir de outro lugar, senão a cobertura é sempre 100% e nunca informa nada."*
>
> **O plugin exigia universo declarado de quem MEDE, e não exigia de quem PRODUZ.**

## O precedente que já funciona

Não é invenção nova. O `/art-direction` materializa **`_image-demand.md`** — um registro de demanda com estado por item (`pending / generated / treatment_pending / approved / waived`) — e o `/brand-assets` o percorre **em invocações separadas**, item a item. O `/design status` lê a contagem por estado em vez de inferir por presença de arquivo, e **`approved` é o único que conta como pronto**: um ativo `generated` existe em disco e não passou pelo gate.

Este protocolo **generaliza a forma já provada**.

---

## O artefato: `_recon.md`

Um `.md` com bloco YAML dentro. **Nunca um `.yaml` solto** — o Princípio Inviolável 15 é claro: Markdown é o substrato único do Brain e do `core/`, e esquema estruturado entra **como bloco de código dentro do `.md` que o modela**.

```yaml
recon:
  universe_source: string          # o substrato varrido (briefing | core/product-vision/ | ambos)
  universe_size: integer           # alvos enumerados — o DENOMINADOR
  survey_run_id: string            # fs-safe (hooks/get_timestamp.py --fs-safe)
  survey_pass: integer             # 1 = varredura inicial; 2+ = passada de expansão
  targets:
    - target_id: string            # slug estável — é o ENDEREÇO do alvo
      title: string
      source_anchor: string        # path#seção onde ele foi lido
      rationale: string            # por que ele merece uma rodada
      priority: P0 | P1 | P2
      state: pending | in_progress | delivered | waived | extinct
      delivered_by: string | null  # a rodada datada que o cobriu
      waive_reason: string | null  # obrigatório quando `waived`
      extinct_reason: string | null
      inquiries:
        - inquiry_id: string
          question: string         # o que precisa ser respondido
          kind: string             # do catálogo da capacidade — SEMENTE, não gaiola
          sources: [string]        # onde procurar
          expands_into: boolean    # esta linha PRODUZ mais linhas numa 2ª passada
          state: open | answered | not_applicable
          answer_anchor: string | null
```

---

## As três propriedades que fazem o registro valer

### 1. A checklist é livre por alvo

O agente lê a **natureza de cada alvo** e escreve as linhas que *aquele* alvo pede. O catálogo de `kind` de cada capacidade é **semente, não gaiola** — um alvo algorítmico pede levantamento de técnica e restrição dura; um alvo de integração pede contrato e modo de falha; um alvo comercial pede modelo de cobrança.

**Um formulário idêntico para todos os alvos produz a mesma passada rasa que o registro existe para evitar**, só que agora com aparência de método.

### 2. `expands_into` — a linha cujo produto são mais linhas

Uma investigação como *"identificar quais concorrentes servem esta capacidade"* **não é uma resposta: é um gerador de perguntas.** Tentar identificar e investigar na mesma passada é precisamente o que trunca — a lista é longa, o orçamento de atenção é finito, e o que sobra é uma amostra apresentada como varredura.

Ela é declarada `expands_into: true` e resolvida numa **segunda passada de recon** (`survey_pass: 2`), que **acrescenta linhas ao registro**. Só depois disso a execução começa.

### 3. `waived` e `extinct` existem

Reusa o vocabulário de reabertura da v1.123.0. Nem todo alvo enumerado deve ser produzido: alguns são fora de escopo, outros perderam objeto quando uma premissa caiu.

- **`waived`** — decidiu-se não produzir. **`waive_reason` obrigatório**: *um alvo descartado sem razão registrada é indistinguível de um alvo esquecido.*
- **`extinct`** — a pergunta deixou de existir. **Não soma aos entregues** nos contadores.

---

## Cobertura: duas contagens, nunca uma

Doutrina v1.98.0, aplicada ao registro:

> *"N alvos enumerados, M entregues, K dispensados com razão, J extintos."*

**Finding `recon_target_uncovered`** (`medium`): um alvo `P0` continua `pending` num substrato que já avançou de fase (o briefing congelou, a modelagem começou). Não bloqueia — pode haver razão —, mas **exige que a razão exista**.

**Finding `recon_universe_undeclared`** (`medium`): a capacidade produziu rodadas sem registro. É o estado anterior do plugin, agora nomeado.

**Finding `recon_inquiry_unanswered`** (`low`, consultivo): a rodada de um alvo fechou com linhas `open`. Consultivo porque nem toda linha precisa ser respondida para a rodada valer — mas o silêncio sobre quais ficaram abertas é o que não pode.

---

## O contrato de execução: um alvo por rodada, em turnos separados

**A separação em turnos não é cerimônia — é o mecanismo.** O que degrada a qualidade não é a falta de instrução: é o orçamento de atenção de uma passada dividido por onze alvos. Uma rodada por alvo devolve a cada um o orçamento inteiro.

O registro é o que torna a separação **retomável**: `state` diz onde parou, `delivered_by` diz o que já foi feito, e a próxima invocação não precisa reconstruir contexto nem confiar em memória.

**A entrada continua tendo caminho rápido.** Alvo nomeado explicitamente pelo operador (`/solution-design <capability>`) executa direto — e **entra no registro como coberto**, porque um alvo produzido fora do registro é um alvo que a cobertura não enxerga.

---

## Fronteira — o que este protocolo NÃO exige

- **Não exige recon de substrato pequeno.** Um briefing de duas páginas com uma feature não precisa de denominador declarado. A regra vale onde a passada única falha, e a capacidade decide isso pela contagem de alvos que a varredura encontra — não por decreto.
- **Não decide nada sobre o produto.** O registro é **inventário e plano**, nunca decisão. Um alvo cujo "como" é eixo de DAG continua sendo **deferido** (`deferred_axes[]`), não resolvido no recon.
- **Não substitui o human-gate.** O registro é proposta; o operador confirma o recorte, ajusta prioridades e dispensa alvos. `waived` é decisão dele.
- **Não é backlog nem cronograma.** Não há estimativa, não há ordem obrigatória, não há prazo. `priority` orienta a sequência; ela não a impõe.

## Referências

- `_core/EMPTY_EXTRACTION_INVARIANT.md` — o zero precisa de um segundo número; aqui, o *trabalho* precisa.
- `_core/VERIFICATION_CONTRACT.md` §5 — `universe_source` / `universe_size`, a origem direta desta regra.
- `_core/REOPENING_VOCABULARY_PROTOCOL.md` — `waived` / `extinct`.
- `_core/ONTOLOGY_PROTOCOL.md` — os alvos são **nomeados**, e nomeiam-se com termos do registro.
- `core/art-direction/_image-demand.md` + `skills/brand-assets/SKILL.md` — o precedente provado.
