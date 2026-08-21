---
lens_number: 1
wave: 2
provenance:
  consults_canonical:
    - path: _core/MODELING_PORTAL/core/lens-01-domain/taxonomy.md
      consultation_kind: lens_portal_taxonomy
      outcome: modeled
      portal_version_at_consultation: "1.0.0"
    - path: _core/MODELING_PORTAL/core/lens-01-domain/axis-cross.md
      consultation_kind: lens_portal_axis_cross
      outcome: modeled
      portal_version_at_consultation: "1.0.0"
transversal_decisions:
  - axis_id: "lens-01.fixture-decisao-transversal"
    statement: "Fixture — decisao transversal CITADA pela fatia."
    obligation: "A fatia lifta esta obrigacao."
    verifiable_as: acceptance_criterion
    source_anchor: "modeling/wave-2/lens-01-domain.md#decisao-transversal"
  - axis_id: "lens-01.fixture-decisao-nao-citada"
    statement: "Fixture — decisao transversal que NENHUMA fatia cita."
    obligation: "A fatia deveria liftar, e nenhuma lifta."
    verifiable_as: invariant
    source_anchor: "modeling/wave-2/lens-01-domain.md#decisao-transversal"
---

# Lente 01 — Domain (fixture)

Lente fixture que consulta o portal canonico (taxonomy + axis-cross) via
`provenance.consults_canonical`. Prova o `lens_portal_consultation_index`
deterministico: `complete: true` (ambos os edges de portal presentes,
consultation_kind lens_portal_taxonomy + lens_portal_axis_cross).

## Decisao transversal

Fixture da v1.140.0 — a secao que a `decision_refs` ancora. Uma decisao que vale
para TODO artefato de um tipo, e nao apenas para o que esta lente modela.

## Obrigacao liftada por fatia

Fixture da v1.140.0 — o alvo do `transversal_bindings.lens_decisions.anchor_to`,
DISTINTO do alvo da familia `decision_refs`. Sem alvos distintos, uma assercao
sobre o lift seria satisfeita pela rota da familia, e passaria pelo motivo
errado — o contra-teste do discriminador.

```yaml
# ============================================================
#   type: empirical
#   description: >-
# ============================================================
#   type: empirical
#   description: >-
# ============================================================
```

## Comentario YAML nao e secao

Fixture da v1.142.0. O bloco acima tem `# ====` (slug vazio), `#   type:
empirical` e `#   description: >-` **repetidos** — que ate a v1.141.0 viravam
tres `duplicate_section_slug` em severidade `high`, sem que nenhum deles fosse
um heading de prosa.

A cura prescrita pelo hook de drift era *"desambiguar o heading no destino"* — e
**nao havia heading para desambiguar**. Seguir a instrucao significaria editar
documentacao para satisfazer um detector que a leu errado.
