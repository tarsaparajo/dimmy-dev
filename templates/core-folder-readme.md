# core/ — Verdade Empirica Complementar

> Pasta canonica do plugin **dimmy-dev v1.8.0+**. Vive **fora do Brain** (`{slug}-brain/`), no `{repo-root}` do monorepo do projeto, irma de `{slug}-app/`.

## Proposito

A pasta `core/` materializa **verdade empirica complementar** ao Brain. Aqui ficam mockups de codigo, relatorios tecnicos de validacao empirica, decision logs, JSONs de saida reais — produzidos pelo operador em **conversa livre com o chat** antes de virarem narrativa canonica no briefing.

- **Brain** carrega a **narrativa canonica** (briefing, modelagem, gates, SDD, specs, reviews)
- **`core/`** carrega o **lastro operacional validado** (codigo nao executavel, schemas reais, decisoes acumuladas)

Quando uma capability tem detalhamento implementacional alem do narrativo, ela vive em `core/{tema}/` e e **apontada pelo briefing** via `/ingest --from-core` para que as lentes da modelagem (Ondas 0-8) consultem como fonte da verdade empirica.

## Criacao livre por tema

Estrutura **deliberadamente livre** — operador conversa com chat e pede para criar arquivos em `core/{tema}/` conforme demanda. Sem agente dedicado, sem template rigido, sem schema de conteudo.

```
core/
├── README.md                              # este arquivo
├── {tema-1}/                              # subpasta por tema (livre)
│   ├── README.md                          # opcional — qual lentes consultam
│   ├── _decisions-log.md                  # opcional — log canonico de decisoes
│   ├── {topico-a}/                        # sub-sub-pasta livre
│   │   └── *.md
│   ├── shared/                            # opcional — artefatos compartilhados
│   └── *.json                             # data samples se aplicavel
└── {tema-2}/
```

Convencoes recomendadas (sem ser regra):
- `_decisions-log.md` para log canonico de decisoes acumuladas (D1, D2, ...)
- `_engine-adjustment-proposal.md` para proposta de absorcao no briefing
- `shared/` para artefatos compartilhados entre sub-topicos
- `0{1-N}-{nome}/` para sub-topicos numerados com ordem cronologica

## Header canonico (v1.8.0+)

Cada arquivo `.md` sob `core/{tema}/` ganha **automaticamente** o header canonico ao ser criado/editado (via hook `brain_reverse_link_hook.py`):

```yaml
---
core_artifact_id: cd-{tema}-{slug}
type: core_artifact
core_kind: mockup | empirical_report | decisions_log | data_sample | freeform
created_at: "{timestamp ISO-8601}"
last_updated_at: "{timestamp ISO-8601}"
briefing_version_at_creation: "{briefing.version no momento}"
briefing_version_at_last_update: "{briefing.version atual}"
pointed_from_briefing: false                   # true apos /ingest --from-core
pointed_from_anchors: []                        # paths das secoes do briefing que apontam
canonical_topic: {tema}                         # auto-derivado da pasta
---
```

Operador **nao precisa escrever o header manualmente** — o hook injeta na primeira edicao + atualiza `last_updated_at` + `briefing_version_at_last_update` nas edicoes subsequentes.

Schema completo: `dimmy-dev/schemas/core/core-artifact-schema.md`.

## Lifecycle canonico

```
1. Criacao livre
   Operador -> chat -> arquivo em core/{tema}/*.md
                    -> hook injeta header canonico
                    -> arquivo vive em core/ com pointed_from_briefing: false

2. Iteracao
   Operador edita -> hook atualiza last_updated_at + briefing_version_at_last_update

3. Apontamento (entrada no Brain)
   Operador -> /ingest --from-core core/{tema}/{artefato}.md
            -> briefing-ingest sistematiza preview + human-gate
            -> aprovacao -> narrativa no briefing + bloco "Apontamento Canonico"
            -> hook atualiza header: pointed_from_briefing: true + pointed_from_anchors: [...]
            -> /brain-map rebuild materializa edge empirical_anchor bidirecional

4. Monitoramento de drift
   Briefing evolui -> briefing_version_at_last_update do core fica para tras
                  -> /radar detecta finding core_drift
                  -> severidade baseada em magnitude (info/medium/high/critical)
                  -> operador decide: atualizar core OU atualizar briefing OU ignorar
```

## Doutrina canonica (modelagem)

> **Divergencias entre briefing e `core/` sao resolvidas pelos artefatos do `core/` como fonte da verdade empirica.** O briefing carrega a narrativa canonica, mas o `core/` carrega o lastro operacional validado. Quando uma lente precisa de detalhamento implementacional, ela vai ate o `core/`.

## Referencias

- `dimmy-dev/_core/CORE_FOLDER_PROTOCOL.md` — doutrina canonica completa
- `dimmy-dev/schemas/core/core-artifact-schema.md` — schema do header canonico
- `dimmy-dev/schemas/_graph/edge-schema.md` — tipo `empirical_anchor` + namespace `core:`
- Skill `/ingest --from-core` — absorve artefato `core/` no briefing
- Skill `/radar` — detecta drift Brain x core/ via finding `core_drift`
