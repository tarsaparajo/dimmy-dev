---
description: "Auditoria read-only dos portais de lente (v1.11.0+) — compara cada portal com (a) doutrina hardcoded ainda presente como fallback nos agentes, (b) entries manuais que o operador alimenta sobre estado da arte do metodo, (c) declaracoes de praticas aplicadas pelos projetos materializados. Produz relatorio de gaps + recomendacoes. v1.25.0+: argumento `--scan-projects` exposto explicitamente. v1.57.0+: `--portal=modeling|design|abstraction` estende a mesma auditoria read-only ao DESIGN_PORTAL e ao Portal de Abstracao (sem findings novos)."
argument-hint: "[lens-NN | --all | --orphans | --version-lag | --scan-projects | --portal=modeling|design|abstraction]"
non_user_invocable: false
protocol_skill_role: public_invocable
allowed-tools: [Read, Glob, Grep]
---

# /portal-review — Auditoria dos Portais de Lente

## Contexto

Portais de lente (`_core/MODELING_PORTAL/core/lens-{NN}-{slug}/`) sao **doutrina viva** — devem refletir estado da arte do metodo de cada lente. Esta skill audita cada portal contra tres fontes:

1. **Doutrina hardcoded ainda presente como fallback** no proprio agente da lente — detecta drift entre portal e fallback (portal evoluiu, fallback ficou para tras; ou vice-versa).
2. **Manual updates do operador** — operador alimenta opcionalmente notas sobre tecnicas que surgiram (ex.: "RICE substituiu MoSCoW em produtos cedo?") em `_core/MODELING_PORTAL/core/lens-{NN}-{slug}/_review-notes.md` (arquivo livre, opcional). Skill consolida.
3. **Declaracoes de praticas aplicadas pelos projetos materializados** — se algum projeto declarou `taxonomy_practices_applied` que o portal nem cataloga, sinal de que o portal esta incompleto. Skill cruza com grafo se rodada com `--scan-projects`.

**Read-only.** Nao muta portais. Apenas relata e recomenda.

## Argumentos

- **`lens-NN`** (ex.: `/portal-review lens-02`): audita apenas o portal de uma lente especifica.
- **`--all`** (default): audita todos os 32 portais (v1.23.0+ — Lente 32 inclusa).
- **`--orphans`**: audita apenas portais nao consultados por nenhuma lente em projetos materializados (orfaos no grafo).
- **`--version-lag`**: audita apenas portais com `portal_version` defasado em relacao a versao corrente de doutrina (detectado por marcadores nos `_review-notes.md`).
- **`--scan-projects`** (v1.25.0+): cruzamento com `taxonomy_practices_applied` declarados em projetos materializados. Exige projeto materializado disponivel no contexto. Detecta `portal_gap_from_project` — projeto declarou pratica que o portal nao cataloga.
- **`--portal=modeling|design|abstraction`** (v1.57.0+): escolhe qual portal canonico auditar. `modeling` (default) = os 32 portais de lente; `design` = o `_core/DESIGN_PORTAL/` (DESIGN_TAXONOMY + LENS_APPLICATION_PROTOCOL + 6 familias de arquetipos); `abstraction` = o `_core/ABSTRACTION/` (TAXONOMY + AXES_CATALOG + refinamentos por plataforma). Composavel com os demais argumentos; reusa os mesmos findings (sem tipo novo).

## Quando usar

- **Antes de uma release de Fase B..J** (v1.11.1..v1.11.9): operador audita portal proposto da onda antes de materializar.
- **Apos modelagem real em projeto materializado**: cruzar `taxonomy_practices_applied` declarados vs catalogo do portal — detectar gaps.
- **Periodicamente** (trimestral / por release major): garantir que portais nao envelheceram.
- **Antes de bump de portal** (`portal_version` v1.x.0 -> v1.x+1.0): auditar coerencia interna do delta proposto.

## Instrucoes

1. Resolver contexto. Se rodando em projeto materializado: ler `metadata.yaml`.
2. **Acionar o agente `portal-reviewer`** passando:
   - `target_lens`: NN | "all"
   - `mode`: `orphans` | `version_lag` | `default`
   - `scan_materialized_projects`: bool (se `metadata.yaml` presente)
   - `portal_scope`: `modeling` (default) | `design` | `abstraction` (v1.57.0+)
3. Apos conclusao, validar o relatorio:
   - Findings categorizados conforme **`schemas/quality/portal-review-schema.md`** (fonte unica das categorias, v1.82.0+).
   - Recomendacoes especificas por portal, com `suggested_portal_bump` na escada F5 (`patch`/`minor`/`major`).
   - `negative_checks[]` e `skips[]` preenchidos — verificacao que nao achou nada, e portal nao auditado com a causa, sao **informacao**, nao vazio.
4. Apresentar ao operador. Sem mutar nada.

## Findings tipicos

> **Enum canonico:** `schemas/quality/portal-review-schema.md`. A lista abaixo e leitura de apoio — **nao e fonte**. Ate a v1.81.0 ela vivia so aqui e no agente, em duas versoes que ja divergiam: a taxonomia "4 familias" (drift / gap / orfao / version_lag) nao cobria as sete categorias emitidas, e `portal_template_residuals` **nao aparecia nesta lista**. Enquanto uma lista existir em dois lugares, ela diverge.

- **`portal_fallback_drift`** — doutrina hardcoded fallback diverge do portal (portal evoluiu, fallback ficou parado, OU vice-versa).
- **`portal_gap_from_project`** — projeto materializado declarou `taxonomy_practices_applied[]` que o portal nao cataloga. Recomenda adicionar ao portal.
- **`portal_archetype_unused`** — arquetipo declarado no `axis-cross.md` nunca foi identificado em projeto real. Pode ser arquetipo abstrato demais — candidato a revisao.
- **`portal_antipattern_never_triggered`** — anti-padrao catalogado nunca foi detectado em projeto real. Pode estar mal definido OU ser raro (ambos validos).
- **`portal_orphan`** — portal de lente nunca consultado em nenhum projeto materializado conhecido. Possivelmente lente prematura no Framework.
- **`portal_version_lag`** — `portal_version` defasado em relacao a notas de revisao acumuladas (`_review-notes.md`).
- **`portal_template_residuals`** — sentinelas de template (`[A materializar conforme...]`) em secoes nao preenchidas com conteudo especifico da lente.
- **`solo_archetype_missing`** (v1.82.0+) — o **menor** arquetipo do portal ja pressupoe time. O operador solo nao recebe erro: recebe o arquetipo mais proximo, que pede papeis que ele nao tem.
- **`upstream_section_missing`** (v1.82.0+) — portal sem `## Upstream / Downstream` na forma canonica. Ausencia e indistinguivel de "nao depende de ninguem"; forma nao-canonica produz **ancora diferente por portal**.

## Output

Relatorio markdown apresentado ao operador, sem gravar em arquivo (a menos que operador peca explicitamente para gravar em `{repo-root}/.portal-review-report.md` — path canonizado no schema, **fora do grafo**: o alvo auditado e o `_core/` do plugin, nao o Brain do projeto).

**Read-only e nao-bloqueante.** Nenhuma severidade deste relatorio impede `/model`, `/dag` ou `/spec` — o dono do achado e a evolucao do plugin (`self-improve`), nao a modelagem corrente. O output de `solo_archetype_missing`/`upstream_section_missing` e o **backlog dos portais restantes**, consumido bump a bump de `portal_version` (escada F5), nunca numa varredura unica.

## Cuidados

- **Read-only.** Nao muta portais nem agentes nem nada.
- **Nao automatiza correcao.** Apresenta recomendacoes; operador decide se aplica.
- **Cruzamento com grafo opcional.** `--scan-projects` exige projeto materializado disponivel.

## Referencias cruzadas

- Protocolo do portal: `_core/MODELING_PORTAL/README.md`
- Templates: `_core/MODELING_PORTAL/_templates/`
- Agente: `agents/quality/portal-reviewer.md`
- Edge metadata: `schemas/_graph/edge-schema.md#consultation_kind` (filtrar por `lens_portal_taxonomy` + `lens_portal_axis_cross`)
- Indice: `_core/CLAUDE.md` (secao "Portais de Lente")
