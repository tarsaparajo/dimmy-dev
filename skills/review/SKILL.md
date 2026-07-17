---
description: "Revisa implementacao contra spec. Aciona impl-reviewer para verificar aderencia ao contrato, detectar divergencias, e acionar reverse propagation se necessario."
argument-hint: "[id da task ou area do codigo para revisar]"
non_user_invocable: false
protocol_skill_role: public_invocable
allowed-tools: [Read, Glob, Grep]
---

# /review — Revisao de Implementacao

## Contexto

O usuario quer revisar uma implementacao contra a spec correspondente.

## Instrucoes

1. Resolver o contexto do projeto lendo `metadata.yaml`.
2. Ler `metadata.yaml#active_track`. Resolver path de leitura/gravacao via track ativa (trunk: `{brain}/<phase>/...`; branch: `{brain}/<phase>/branches/{slug}/...` com fallback para trunk). Se ausente: auto-migrar para `{ type: trunk }` e avisar.
3. Ler `_graph/index.yaml` e `_graph/edges.yaml` para resolver ancoras pelo grafo materializado (graph-first; nao varrer arquivos). Se snapshot ausente ou defasado, sugerir `/brain-map check` ou `/brain-map rebuild` antes de prosseguir.
4. Interpretar o argumento:
   - **ID da task:** Revisar a implementacao desta task contra sua spec.
   - **Area do codigo:** Revisar o codigo desta area contra specs relevantes.
   - **Sem argumento:** Revisar a ultima task implementada.
5. Acionar `impl-reviewer`.
6. O reviewer verifica:
   - Aderencia ao contrato da spec (cenarios BDD cobertos, invariantes respeitados).
   - Aderencia as decisoes locais.
   - Qualidade de codigo (DRY, KISS, YAGNI, SOLID).
   - Cobertura de testes.
   - **Fidelidade a contratos empiricos canonizados (v1.41.0+/v1.43.0+/v1.44.0+/v1.45.0+/v1.47.0+):** front-end contra `core/art-direction/` (finding `art_direction_fidelity_gap`); componente agentico contra `core/harness/` (finding `harness_fidelity_gap` — guardrails, recursion limit, idempotencia, HITL, observabilidade); componente de infra contra `core/system-planes/` (finding `system_planes_fidelity_gap` — contratos de fronteira, failure modes com resposta); desenho macro contra `core/architecture-vision/` (v1.50.0+, finding `architecture_vision_fidelity_gap` — mandato de agente, handoffs, fluxo por bounded context; cobra **divergencia silenciosa**, nunca obediencia cega: a vision e `non_binding_upstream` e ADR de gate prevalece); artefato de entrega contra `core/devops/` (finding `devops_fidelity_gap` — build-once, OIDC, ambientes, rollback, gates, zero ClickOps; segredo literal e apply real = bloqueio); superficie sensivel contra `core/security/` (finding `security_fidelity_gap` — medidas P0/P1: headers/CSP, rate-limit, secrets por referencia, tenant/owner-isolation, input validado, audit; segredo hardcoded e cross-tenant leak = bloqueio); superficie de dados contra `core/data-vision/` (finding `data_vision_fidelity_gap` — evento conforme product-signal-strategy, fronteira analitica com contrato, retention/lineage/qualidade conforme postura; PII em evento/corpus = bloqueio via `security_fidelity_gap`); superficie de UI contra o eixo WCAG modelado + `core/art-direction/` (finding `frontend_nfr_fidelity_gap` — acessibilidade: roles/foco/teclado/contraste AA/reduced-motion; web vitals LCP/CLS/INP quando budget declarado); fronteira de API contra o contrato modelado da Lente 12 + `api-contract-protocol` (finding `contract_fidelity_gap` — contract test onde exigido, mock-from-spec, breaking change com MAJOR bump + janela de coexistencia); catalogo de componentes quando o ADR de stack adota Storybook (v1.49.0+ — findings `storybook_coverage_gap`: componente tocado sem story co-produzida/atualizada; `storybook_catalog_bypass`: pagina re-implementa ad-hoc componente ja catalogado); **conteudo escrito voltado ao usuario contra o phrasebook/lexico/espaco negativo/voz (v1.53.0+ — finding `content_fidelity_gap` §3.13: e-mails/notificacoes/mensagens de erro/onboarding/system prompts/tool descriptions; substancia nunca inventada, prompt cobre todas as diretrizes do `_harness.md`); externalizacao de strings de UI em chaves de i18n quando o produto e multi-locale hoje ou planejado (finding `i18n_externalization_gap` §3.14: string hardcoded em vez de chave)**. Severidade `high`, exige ack do operador; a stack decidida no Stack Gate e respeitada.
7. Se divergencia detectada:
   - Classificar: divergencia de spec, over-engineering, under-implementation, regressao.
   - Se divergencia revela falha na spec: acionar Rota 4 (Reverse Propagation) para atualizar Brain.
8. Apresentar relatorio de revisao ao usuario.
