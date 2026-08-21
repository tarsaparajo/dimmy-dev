---
id: slice-spec-fe-none
status: draft
tests_required: true
frontend_required: false
---

# Fatia SEM superficie de tela (segunda contraprova)

`frontend_required: false` **explicito** — a mesma exigencia que a v1.57.0 faz
ao `devops_required`. Ela nao constroi tela, nao precisa de lente de superficie,
e nao pode aparecer nem em `slices_surface_unanchored` nem em
`slices_frontend_undeclared`.

A diferenca entre este arquivo e um que simplesmente omitisse o campo e a
diferenca entre uma afirmacao e um silencio: so a afirmacao pode ser
contraditada.
