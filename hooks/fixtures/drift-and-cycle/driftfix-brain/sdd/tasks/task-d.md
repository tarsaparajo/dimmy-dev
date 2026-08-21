---
id: task-d
status: done
spec_ref: slice-spec-tb
# v1.157.0 — fixture do REALIZADO contra o DECLARADO. A regra 26 do task-schema
# declara a oposicao desde v1.80.0 e nada comparava os dois lados. Esta task
# declara territorio e o manifesto registra: um arquivo DENTRO (session.go),
# um FORA (rogue.tsx) e um territorio declarado sem escrita (docs/).
writes_to:
  - path: driftfix-app/backend/auth
    kind: production
  - path: driftfix-app/docs
    kind: doc
implementation_record:
  files_touched:
    - path: backend/auth/session.go
      change: modified
      kind: code
    - path: frontend/web/rogue.tsx
      change: created
      kind: code
---

# Task D (fixture do pos-fato)

`writes_to[]` e a intencao; `implementation_record.files_touched[]` e o
manifesto. O motor compara: `rogue.tsx` esta fora de todo territorio declarado
(`files_touched_outside_writes_to`), `docs/` foi declarado e nada o tocou
(`writes_to_untouched`), e `session.go` casa por prefixo com normalizacao de
prefixo de App — a contraprova de que o comparador nao acusa o caso correto.
