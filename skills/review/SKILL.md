---
description: "Revisa implementacao contra spec. Aciona impl-reviewer para verificar aderencia ao contrato, detectar divergencias, e acionar reverse propagation se necessario."
argument-hint: "[id da task ou area do codigo para revisar]"
non_user_invocable: false
protocol_skill_role: public_invocable
allowed-tools: [Read, Glob, Grep, Bash]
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
4.5. **RE-EXECUTAR os comandos de verificacao declarados, ANTES de acionar o revisor (v1.92.0+).** Ate aqui a revisao comparava **documento com documento**: ela lia `validation_evidence`, lia os comandos declarados e lia o resultado declarado. Um comando cujo resultado esperado e `# ZERO` e que na execucao devolve `3` atravessava a revisao inteira sem nada toca-lo.

   **Este passo e do ORQUESTRADOR, e nao do agente.** O `impl-reviewer` e read-only por desenho (sem `Bash`); instrui-lo a rodar comando e a classe de defeito que a v1.88.0 fechou — a instrucao **falha em silencio**, o agente termina com sucesso e o passo nao acontece (`_core/AGENT_INVOCATION_BOUNDARY.md`). A divisao e: **o orquestrador mede, o revisor julga.**

   Rodar, e passar os resultados **medidos** como entrada da invocacao:
   - `task.validation_evidence.command` e os `verification_commands` declarados pela slice-spec;
   - `dod_evidence[].instrument` dos itens com `attestation_kind: command_result`;
   - `verification_command` dos **ADRs locais** em escopo (v1.92.0+ — o ADR que se auto-falsifica; a afirmacao local de maior consequencia observada apodreceu em **oito horas**).

   Para cada um, registrar **comando, exit code e as ultimas linhas da saida** — evidencia, nao resumo. Comando **nao executavel** neste ambiente sai da lista **com causa declarada** (mesma regra do `capability_probe`, v1.83.0): indisponibilidade nunca entra como verde. O revisor compara declarado vs medido e emite `verification_command_unrun`, `verification_result_mismatch` (com **o numero medido dentro do finding**) ou `local_adr_unverified`.

5. Acionar `impl-reviewer`, passando os resultados medidos no passo 4.5.
6. O reviewer verifica:
   - Aderencia ao contrato da spec (cenarios BDD cobertos, invariantes respeitados).
   - Aderencia as decisoes locais.
   - Qualidade de codigo (DRY, KISS, YAGNI, SOLID).
   - Cobertura de testes.
   - **Fidelidade a contratos empiricos canonizados (v1.41.0+/v1.43.0+/v1.44.0+/v1.45.0+/v1.47.0+/v1.68.0+):** front-end contra `core/art-direction/` (finding `art_direction_fidelity_gap`); componente agentico contra `core/harness/` (finding `harness_fidelity_gap` — guardrails, recursion limit, idempotencia, HITL, observabilidade); componente de infra contra `core/system-planes/` (finding `system_planes_fidelity_gap` — contratos de fronteira, failure modes com resposta); desenho macro contra `core/architecture-vision/` (v1.50.0+, finding `architecture_vision_fidelity_gap` — mandato de agente, handoffs, fluxo por bounded context; cobra **divergencia silenciosa**, nunca obediencia cega: a vision e `non_binding_upstream` e ADR de gate prevalece); artefato de entrega contra `core/devops/` (finding `devops_fidelity_gap` — build-once, OIDC, ambientes, rollback, gates, zero ClickOps; segredo literal e apply real = bloqueio); superficie sensivel contra `core/security/` (finding `security_fidelity_gap` — medidas P0/P1: headers/CSP, rate-limit, secrets por referencia, tenant/owner-isolation, input validado, audit; segredo hardcoded e cross-tenant leak = bloqueio); superficie de dados contra `core/data-vision/` + `data-vision-production-protocol` (v1.68.0+ — o repertorio de producao que serve de referencia: contrato de dados e evolucao de schema, quality gate de pipeline, instrumentacao e taxonomia de evento, retencao/tiering e lineage, wiring de experimento; finding `data_vision_fidelity_gap` — evento conforme product-signal-strategy, fronteira analitica com contrato, retention/lineage/qualidade conforme postura; PII em evento/corpus = bloqueio via `security_fidelity_gap`); **superficie regulada contra `core/compliance/` + `compliance-production-protocol` (v1.68.0+ — finding `compliance_fidelity_gap` §3.8.1: obrigacoes P0/P1 do `{domain}.md` aplicavel + `_obligation-register.md` — consent tecnicamente aplicado onde a obrigacao exige e nao so registrado, DSR/RTBF com a propagacao exigida, retencao legal com a colisao guardar-x-apagar arbitrada, residency respeitada onde o regime a impoe, decisao automatizada com caminho de revisao humana; processamento de dado pessoal sem base legal onde a obrigacao P0 exige consentimento = bloqueio, mesma severidade do segredo hardcoded no security; fronteira: compliance owna a OBRIGACAO, security a mecanica de protecao, devops a mecanica operacional, e a familia F4 do `content-writing-protocol` a autoria do texto legal — o gate do texto legal e cross-referenciado como `content_fidelity_gap` subtipo `legal_gate_missing`, nunca duplicado)**; superficie de UI contra o eixo WCAG modelado + `core/art-direction/` (finding `frontend_nfr_fidelity_gap` — acessibilidade: roles/foco/teclado/contraste AA/reduced-motion; web vitals LCP/CLS/INP quando budget declarado); fronteira de API contra o contrato modelado da Lente 12 + `api-contract-protocol` (finding `contract_fidelity_gap` — contract test onde exigido, mock-from-spec, breaking change com MAJOR bump + janela de coexistencia); catalogo de componentes quando o ADR de stack adota Storybook (v1.49.0+ — findings `storybook_coverage_gap`: componente tocado sem story co-produzida/atualizada; `storybook_catalog_bypass`: pagina re-implementa ad-hoc componente ja catalogado); **conteudo escrito contra o phrasebook/lexico/espaco negativo/voz e contra a lente que modela o territorio (v1.53.0+, generalizado v1.54.0+ — finding `content_fidelity_gap` §3.13 nas familias F1-F6 do `content-writing-protocol`: e-mails/notificacoes/mensagens de erro/onboarding; system prompts/tool descriptions/prompts de guardrail estocastico/rubricas/goldens/simuladores; descricoes de campo de schema e textos de erro de API; termos/privacidade/consent; macros e help center; conteudo especifico do projeto — substancia nunca inventada, prompt cobre todas as diretrizes do `_harness.md`, ancoras de nota mutuamente exclusivas; subtipo `coverage`: peca do `content_profile`/inventario sem autoria materializada; subtipo `legal_gate_missing`: texto legal sem human-gate ou sem disclaimer juridico = `critical`); externalizacao de strings de UI em chaves de i18n quando o produto e multi-locale hoje ou planejado (finding `i18n_externalization_gap` §3.14: string hardcoded em vez de chave); **identidade da stack contra os ADRs congelados de `gates/stack/` (v1.54.0+ — finding `stack_fidelity_gap` §3.15: tecnologia de categoria JA decidida divergente do ADR = `critical`, remediacao e devolver ao gate e nunca aceitar localmente; dependencia nova de categoria nao decidida sem ADR-local candidato = `high`; utilitario trivial isento — os demais fidelity gaps verificam o *como* DENTRO da stack, este verifica a identidade dela)**. Severidade `high` por default, exige ack do operador; a stack decidida no Stack Gate e respeitada.
7. Se divergencia detectada:
   - Classificar: divergencia de spec, over-engineering, under-implementation, regressao.
   - Se divergencia revela falha na spec: acionar Rota 4 (Reverse Propagation) para atualizar Brain.
8. **Gravar o relatorio (v1.58.0+):** o `impl-reviewer` persiste o veredito no path resolvido pela `active_track` — `reviews/impl/{task-id}.md` (trunk) ou `reviews/branches/{slug}/impl/{task-id}.md` (branch) —, estrutura `schemas/quality/impl-review-report-schema.md`, **append-log** se ja existir relatorio da mesma task (preserva o historico do ciclo de correcao). Reverse-link via `/brain-map reverse-link-only`. Ate v1.57.0 o veredito era so conversacional (o unico reviewer sem artefato).
9. **Apresentar + proximo passo por veredito:**
   - `aprovado` → sugerir `/qa feature <delivery-id>` e `/commit` (a task vira `done` no `impl-orchestrator`).
   - `requer_correcao` → o `impl-orchestrator` devolve a task a `in_progress` com os `correction_items[]` como checklist; re-rodar `/implement`.
   - `requer_atualizacao_spec` → divergencia de spec: seguir a Rota 4 (proposta com human-gate); divergencia de LENTE escala ao `evolving-router`.
   - `premise_refuted` (v1.92.0+) → **a premissa do item de DoD e falsa**: ele pede algo que nao pode ser satisfeito porque o mundo que pressupoe nao existe. Nao e spec desatualizada (a spec descreve corretamente uma intencao que se revelou impossivel) nem codigo errado. Sem este veredito, **a saida facil e o verde vazio** — marcar o item como atendido de um jeito que tecnicamente passa e nao significa nada —, e e a saida que o incentivo empurra, porque as outras tres exigem admitir erro de alguem. Exige **a medicao que refuta** (comando, saida, qual afirmacao do DoD ela contradiz) e devolve a fatia a fase competente (P3), em vez de fabricar conformidade.
