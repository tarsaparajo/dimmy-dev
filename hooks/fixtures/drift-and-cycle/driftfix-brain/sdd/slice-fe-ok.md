---
id: slice-spec-fe-ok
status: draft
tests_required: true
frontend_required: true
frontend_profile:
  motion_class: none
  graphics_class: dom_css
  responsive_tiers:
    - tier: wide
      adaptive_grammar: [colapsar]
anchor_refs:
  component_refs:
    - path: modeling/wave-5/lens-06-ui-macro.md#postura-responsiva-macro
      what: "fixture — a fatia de tela que ABRIU a lente de superficie"
---

# Fatia de tela COM lente de superficie (contraprova do surface_coverage_index)

Esta fatia declara `frontend_required: true` **e** ancora `lens-06-ui-macro`.
Ela precisa sair **calada** de `slices_surface_unanchored`.

Um detector que acusa o estado correto e desligado na primeira rodada — e e por
isso que a contraprova vem junto com a medicao, e nao depois dela.
