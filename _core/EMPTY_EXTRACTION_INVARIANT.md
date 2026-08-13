# Invariante da Extracao Vazia — o zero precisa de um segundo numero (v1.98.0+)

**Tipo:** Invariante canonico do plugin.
**Consumidores:** todo detector, filtro, varredura e contagem — do motor, dos agentes e das skills.
**Introduzido em:** v1.98.0, promovendo a instrucao local do passo 8.5 do `/dag` (v1.78.0) a regra do plugin.

---

## O enunciado

> **Toda extracao cujo resultado vazio e semanticamente valido DEVE ter um total declarado INDEPENDENTEMENTE contra o qual conferir.**
>
> Sem o segundo numero, o detector nao distingue *"nada a reportar"* de *"eu quebrei"* — e num sistema que muda, **a segunda hipotese e sempre a mais provavel**.

## Por que a assinatura e sempre a mesma

Um filtro que devolve zero produz **exatamente o mesmo relatorio** num projeto saudavel e num projeto cujo mecanismo de leitura quebrou. E o relatorio vazio nao e neutro: ele **parece** o desfecho bom. Quem o le conclui que esta tudo certo, e a conclusao e formalmente correta sobre o conjunto vazio — que e o problema.

Tres instancias medidas, todas com a mesma forma:

| Caso | O que o filtro devolveu | O que era verdade |
|---|---|---|
| `axis_extraction_zero` (v1.78.0) | 0 eixos extraidos | o header da tabela tinha outro rotulo |
| `finding_unabsorbed` (v1.97.0) | 0 achados abertos | 47 achados abertos, com o campo fora da projecao |
| Varredura por suspeita vs completa | 67% de taxa | 29% na varredura completa |

**No segundo caso o cross-check estava a uma linha de distancia**, e ele e o exemplo canonico de como escrever a conferencia: *"o indice tem 21 arestas; as revisoes declaram 47 achados devolvidos; e o filtro casou 0 — tres numeros que nao fecham."*

## Como cumprir

O total independente nao precisa ser exato: precisa vir de **outra fonte** que a do filtro.

- **Contar a populacao antes de filtrar** e reportar os dois numeros (`21 arestas, 0 casaram`).
- **Contar na fonte de origem** e comparar com o destino (`47 declarados no frontmatter, 21 arestas materializadas`).
- **Declarar o cardinal no proprio artefato** e conferir contra o disco — a regra "todo artefato que carrega lista declara seu cardinal".

**Zero com o total ao lado e um resultado. Zero sozinho e uma pergunta sem resposta.**

## Superficies com esta assinatura

Levantadas por varredura, e nenhuma delas tinha o segundo numero antes da v1.98.0:

- filtros de `core_drift_index` por severidade;
- contagem de `orphan_artifacts`;
- `lens_portal_consultation_index`;
- **todo** detector de `/readiness launch` cuja forma e *"buscar X aberto; nenhum -> passou"*;
- os filtros do canal de achados (`finding_unabsorbed`, `finding_route_undeclared`).

## Referencias

- `skills/dag/SKILL.md` passo 8.5 — a instrucao local que originou a regra.
- `hooks/derive_dag.py` — `axis_extraction_zero`, a primeira implementacao.
- `schemas/_graph/edge-schema.md` — a metadata declarada por tipo, cuja ausencia produzia o zero falso.
