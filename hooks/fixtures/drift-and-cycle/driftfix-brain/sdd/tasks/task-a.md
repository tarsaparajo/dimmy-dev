---
id: task-a
status: pending
manual_edges:
  - to: sdd/tasks/task-b.md
    type: depends_on
    rationale: "fixture — ciclo depends_on A->B"
---

# Task A (fixture)

Depende de Task B. Junto com o depends_on reverso de Task B, forma um ciclo
`depends_on` que o detector A8 deve reportar em `dependency_cycles[]`.
