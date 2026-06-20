# Session Heartbeat Protocol

**Tipo:** Protocolo canonico transversal (verdade fundamental)
**Localizacao canonica:** `_core/SESSION_HEARTBEAT_PROTOCOL.md`
**Consumidores:** todos os agentes write-enabled que mutam o Brain
**Introduzido em:** v1.3.0
**Principio do plugin que materializa:** complemento operacional do Principio 11 (Active Track Gating) — protege contra corrupcao por escrita concorrente em sessoes paralelas.

---

## 1. Por que existe este protocolo

O plugin assume operacao **single-session**: um terminal Claude Code por projeto por vez. Em sessoes paralelas (dois terminais, sessao desktop + web simultaneas, ou IDE Claude Code + terminal CLI), escritas concorrentes em `metadata.yaml`, `_graph/edges.yaml`, ou frontmatters podem produzir:

- YAML corrompido por escrita simultanea em mesmo arquivo.
- `active_track` divergente entre sessoes (uma escreve em trunk, outra em branch, ambas pensando que sao a unica).
- `tracks.branches[<slug>].current_phase` desincronizado.
- `_graph/edges.yaml` com runs entrelacados.

Antes da v1.3.0, o plugin nao tinha mecanismo de detecao. Esta protocolo introduz **heartbeat detectivo** (nao bloqueante por design — sem locking real, mas com aviso explicito quando concorrencia e detectada).

---

## 2. Estado canonico

Arquivo: `{brain}/_graph/.session-heartbeat.yaml`. Gitignored (estado efemero, nao commit).

```yaml
---
schema_version: "1.0"
current_session:
  session_id: "{uuid-v4}"            # gerado uma vez por sessao Claude Code
  started_at: "{ISO-8601}"
  last_heartbeat_at: "{ISO-8601}"
  last_action: "edit | write | rebuild | gate | sdd | impl | other"
  agent_or_skill: "{nome do agente/skill que bateu o heartbeat}"
  pid: integer | null                # pid do processo Claude Code (best-effort)
last_session_end:
  session_id: "{uuid-v4}"
  ended_at: "{ISO-8601}"
  reason: "graceful | timeout | crash"
warning: "Heartbeat para detectar concorrencia multi-sessao. Editar manualmente quebra deteccao."
```

`current_session` = sessao ativa. `null` quando nenhuma sessao esta operando.
`last_session_end` = ultima sessao que terminou cleanly.

---

## 3. Algoritmo

### 3.1 Inicio de sessao (primeiro write-enabled tool call)

1. Ler `_graph/.session-heartbeat.yaml`.
2. Se `current_session` e `null` OU `current_session.session_id == self.session_id`: prosseguir, atualizar `last_heartbeat_at = agora`.
3. Se `current_session` existe E `current_session.session_id != self.session_id`:
   - Calcular `staleness = agora - current_session.last_heartbeat_at`.
   - **Se `staleness < 5 minutos`**: provavelmente sessao concorrente ATIVA. Emitir warning critico (ver section 4).
   - **Se `staleness >= 5 minutos`**: sessao anterior provavelmente travou ou foi encerrada sem flush. Tomar lock — sobrescrever `current_session` com nova sessao. Avisar usuario que estado anterior pode ter sido perdido.
4. Em todo caso, atualizar arquivo com novo `current_session`.

### 3.2 Heartbeat continuo

A cada write-enabled tool call (Edit, Write, MultiEdit) em arquivo do Brain:
1. Atualizar `current_session.last_heartbeat_at = agora`.
2. Atualizar `current_session.last_action` e `current_session.agent_or_skill`.
3. Edit cirurgico no arquivo de heartbeat — preservar outros campos.

Isso pode ser feito pelo hook PostToolUse (extensao de `brain_reverse_link_hook.py`) para nao depender de cada agente lembrar.

### 3.3 Fim de sessao

No hook SessionEnd:
1. Mover `current_session` para `last_session_end` com `ended_at = agora` e `reason = "graceful"`.
2. Definir `current_session: null`.
3. Atualizar arquivo.

### 3.4 Sessao orfaa

Se proxima sessao detecta `current_session != null` E `staleness > 30 minutos`: tratar como crash, mover `current_session` para `last_session_end` com `reason = "timeout"`, prosseguir.

---

## 4. Warning canonico (concorrencia detectada)

```
[!] CRITICO: outra sessao Claude Code parece estar ativa neste projeto.

Sessao concorrente detectada:
  session_id: {outra.session_id}
  iniciada em: {outra.started_at}
  ultimo heartbeat: {outra.last_heartbeat_at}  ({staleness} atras)
  ultimo agente/skill: {outra.agent_or_skill}

O plugin Dimmy Dev opera single-session. Duas sessoes mutando o mesmo
metadata.yaml ou _graph/edges.yaml podem produzir corrupcao YAML ou
estado inconsistente entre tracks.

Recomendacao:
  - Encerrar uma das sessoes antes de prosseguir.
  - Se voce TEM CERTEZA que a outra sessao foi encerrada incorretamente
    (crash, fechou terminal, etc.), pode forcar tomada de lock com:
      `/track --force-acquire-lock`
    Use com cuidado — qualquer trabalho nao salvo da outra sessao sera
    silenciosamente sobrescrito.

Prosseguir sob risco? (s/N)
```

Resposta `N` ou vazio = abortar a operacao do agente. `s` = registrar override em `metadata.yaml#operational_overrides[]` para auditoria, prosseguir.

### 4.1 Warning canonico — emissao com cooling-off + re-warn periodico (v1.5.0+)

A v1.5.0 substitui a politica warn-once (v1.3.2) por uma politica de **re-warn periodico** controlada por dois parametros gravados no estado do hook em `/tmp/dimmy-dev-hook-{session_id}.json`:

- `_heartbeat_warned_at: <ISO-8601>` — timestamp do ultimo warning emitido nesta sessao.
- `_heartbeat_rewarn_interval_minutes: integer` — intervalo de re-warn (default: 30 minutos; configuravel via `metadata.yaml#concurrency_policy.rewarn_interval_minutes`).

**Algoritmo:**

1. Em cada write-enabled tool call, apos verificar concorrencia (Secao 3.1):
   - Se concorrencia detectada (sessao distinta ativa) E `_heartbeat_warned_at` ausente: emitir warning, gravar `_heartbeat_warned_at = agora`.
   - Se concorrencia detectada E `(agora - _heartbeat_warned_at) >= rewarn_interval_minutes`: re-emitir warning com banner adicional indicando "RE-EMISSAO — outra sessao continua ativa apos {N} minutos do ultimo aviso", atualizar `_heartbeat_warned_at = agora`.
   - Se concorrencia detectada E `(agora - _heartbeat_warned_at) < rewarn_interval_minutes`: silenciar (cooling-off).
   - Se concorrencia desapareceu (outra sessao terminou): limpar `_heartbeat_warned_at` (se a outra retornar depois, ciclo recomeca).

**Banner de re-emissao (canonico):**

```
[!] CRITICO RE-EMITIDO: outra sessao Claude Code continua ativa apos {N} minutos.

Detectada inicialmente em: {primeira_emissao_at}
Esta e a {Nth} re-emissao.

Sessao concorrente:
  session_id: {outra.session_id}
  ultimo heartbeat: {outra.last_heartbeat_at}  ({staleness} atras)

Recomendacao reforcada: encerrar uma das sessoes.
Continuar prosseguindo sem encerrar a concorrente AUMENTA risco de corrupcao silenciosa
proporcionalmente ao tempo de coexistencia.

Prosseguir sob risco renovado? (s/N)
```

**Configuracao:**

- Default: 30 minutos. Razao: balanceia cooling-off (nao sobrecarga atencao) e visibilidade (operador nao esquece concorrencia).
- Override por projeto: `metadata.yaml#concurrency_policy.rewarn_interval_minutes: <integer>` — admite valores 5..120. Valores < 5 sao desencorajados (perto de 5min = staleness threshold da Secao 3.1, gera ruido). Valores > 120 efetivamente desabilitam re-warn em sessoes de meio-dia.
- Para desabilitar completamente re-warn: `concurrency_policy.rewarn_interval_minutes: 0` (mantem warn-once legado).

**Razao da mudanca v1.3.2 -> v1.5.0:**

A politica warn-once tinha limitacao consciente documentada (Secao 4.1 v1.3.2): operador que prosseguiu prematuramente pensando que a concorrente terminaria logo nao recebia novo aviso por horas. Audit pos-v1.4.x confirmou que esse cenario ocorre em sessoes longas multi-hora, com risco real de corrupcao silenciosa. Re-warn periodico com cooling-off resolve sem retornar ao ruido excessivo de warning-por-operacao.

**Migracao do estado de hook:** projetos materializados em v1.3.2-v1.4.x ja usam `/tmp/dimmy-dev-hook-{session_id}.json` com `_heartbeat_warned: true`. A v1.5.0 reinterpreta o boolean ausente como `_heartbeat_warned_at: null` (nunca avisou) e o boolean `true` legado como `_heartbeat_warned_at: <inicio-sessao>` (avisou no inicio — re-warn dispara apos `rewarn_interval_minutes`). Sem migration formal — campo derivado pelo proprio hook em primeira execucao apos upgrade.

---

## 5. Quando aplicar

### 5.1 Agentes que DEVEM emitir heartbeat

Agentes write-enabled que mutam o Brain:
- briefing-ingest, briefing-foresight, briefing-resolver, briefing-radar (escreve briefing).
- Todos os agentes de modeling/wave-N (escrevem lentes).
- decision-axes-gate, architecture-gate, stack-gate, phase-2-orchestrator (escrevem ADRs e DAGs).
- Todos os agentes de SDD (substrate, slice, planner, stochastic).
- impl-orchestrator, impl-executor (escrevem tasks/specs).
- evolving-router, evolving-feature, evolving-bugfix (mutam estado).
- transversal: brain-map, claude-md-generator, project-init, migrate-project.
- qa-orchestrator, qa-executor.

### 5.2 Agentes que NAO precisam emitir heartbeat

Heartbeat protege contra concorrencia em escrita no **Brain do projeto** (`{slug}-brain/`). Agentes que NAO mutam o Brain do projeto nao precisam emitir heartbeat:

**A) Read-only sobre o Brain do projeto:**
- gap-radar, wave-reviewer, spec-reviewer (somente leem para diagnostico).
- impl-backend, impl-frontend, impl-reviewer (context-enrichers e revisores — nao escrevem no Brain; impl-executor escreve apenas em `{slug}-app/`, nao no Brain — por isso impl-executor tambem dispensa heartbeat sobre o Brain).
- git-ops (opera fora do canal de mutacao do Brain — orquestra git/gh CLI sobre `{slug}-app/` e `{slug}-brain/` mas via VCS, nao via Edit/Write nos artefatos).

Read-only podem **ler** o heartbeat para emitir warning informativo se detectarem concorrencia, mas nao precisam atualizar.

**B) Write-enabled SOBRE O PLUGIN (nao sobre o Brain do projeto):**
- self-improve — muta `agents/`, `schemas/`, `templates/`, `migrations/`, `_core/` do plugin instalado. **NAO** muta `{slug}-brain/` de projetos materializados (essas mutacoes sao responsabilidade do `/migrate-project` rodando contra cada projeto, separadamente). Como o heartbeat e por-projeto, nao se aplica a self-improve.
- plugin-coherence-check — read-only sobre plugin.

Esses agentes podem ter sua propria deteccao de concorrencia em camada de plugin no futuro (roadmap section 8), mas hoje nao integram o heartbeat de projeto. **Razao da clarificacao em v1.3.2:** auditoria identificou que self-improve era listado como "read-only" em versao anterior do protocolo, o que era impreciso — self-improve escreve, mas escreve no plugin, nao no Brain. Agora o protocolo deixa explicito o **escopo do heartbeat (Brain do projeto)** e em que camada cada capacidade opera.

### 5.3 Skills

Skills delegam para agentes. Heartbeat e atualizado pelo agente invocado, nao pela skill diretamente. Excecoes:
- `/track`: muta `active_track` no metadata. Atualiza heartbeat.
- `/track-cleanup`: idem.
- `/repo-config`, `/quality-thresholds`: idem.

---

## 6. Implementacao

### Opcao A: hook compartilhado (IMPLEMENTADA em v1.3.1)

`hooks/brain_reverse_link_hook.py` foi estendido para tambem atualizar `_graph/.session-heartbeat.yaml` em todo PostToolUse (Edit/Write/MultiEdit) que toca arquivo do Brain. Vantagens realizadas:
- Centralizado, agentes nao precisam lembrar.
- Nao polui codigo dos agentes com responsabilidade transversal.
- Roda em PostToolUse (heartbeat continuo) + SessionEnd (move para `last_session_end`, `reason: graceful`).
- Sem dep de PyYAML — parse via regex e write via template literal compativel com este schema.

Funcoes adicionadas ao hook:
- `read_heartbeat(brain_root)` — le YAML via regex, devolve dict (`session_id`, `last_heartbeat_at`, `agent_or_skill`).
- `write_heartbeat(...)` — escreve YAML literal preservando contrato canonico.
- `update_heartbeat_for_session(brain_root, session_id, last_action, agent_or_skill, state)` — chamada em PostToolUse. Detecta concorrencia (session diferente + staleness < 5min) e devolve string de warning para anexar ao `additionalContext` do hook.
- `finalize_heartbeat_session_end(brain_root, session_id, state)` — chamada em SessionEnd, preenche `last_session_end` com `reason: graceful` e zera `current_session`.

Warning de concorrencia e emitido **uma unica vez por sessao** (flag `_heartbeat_warned` no estado por sessao do hook em `/tmp/dimmy-dev-hook-{session_id}.json`) para evitar spam quando o operador conscientemente prossegue.

### Opcao B: secao por agente (complementar — section 5.4)

Cada agente write-enabled tambem declara conformance com este protocolo via secao curta `## Detecao de Sessao Concorrente`. Razao: deteccao defensiva caso o hook esteja desativado por configuracao do operador (`hooks.json` removido, ou `--no-hooks`). A secao do agente nao re-implementa heartbeat; apenas referencia este protocolo e instrui o agente a tratar warning de concorrencia recebido via `additionalContext`.

---

## 7. Limitacoes conhecidas

- **Sem lock real.** Heartbeat e detectivo, nao preventivo. Duas sessoes podem escrever simultaneamente entre o check e a escrita (race condition de janela milliseconds). Aceitar como custo de design — alternativa seria file lock, complexo em Claude Code.
- **Hook nao dispara em edicao externa.** Se usuario edita Brain em Cursor enquanto sessao Claude Code esta ativa, heartbeat nao detecta. Section 4.4 de BRAIN_ROOT_RESOLUTION cobre detecao via `last_external_edit_detected_at` (ortogonal).
- **Crash silencioso.** Se sessao crasha sem disparar SessionEnd, `current_session` fica preenchido. Proxima sessao detecta como concorrencia ativa por ate 5 min, depois trata como timeout.
- **PID best-effort.** Em alguns ambientes Claude Code (web, certain plugins) o pid nao e disponivel. Aceitar `null`.
- **Single project per session.** Se usuario abre dois projetos diferentes na mesma sessao Claude Code, cada projeto tem seu proprio heartbeat — nao ha conflito cross-project.

---

## 8. Roadmap futuro

- v1.4.0+: incluir heartbeat na consulta inicial de `/status` para mostrar estado de sessoes ao usuario.
- v1.5.0+: opcional `metadata.yaml#concurrency_policy: strict | tolerant` para escolher entre warn-only e bloquear.
- v2.0.0+: file lock real via `fcntl.flock` no hook (Linux/macOS) para protecao preventiva.

---

## 9. Referencias

- `_core/BRAIN_ROOT_RESOLUTION.md` (section 4.4 — external edit detection, complementar)
- `_core/ACTIVE_TRACK_RESOLUTION.md` (Principio 11 — protecao via single active_track)
- `hooks/hooks.json` + `hooks/brain_reverse_link_hook.py` (extensao recomendada)
- `migrations/v1.2.3-to-v1.3.0.md` (Step 5 cria arquivo)
- `schemas/_graph/graph-snapshot-schema.md` (schema do snapshot — heartbeat e separado)
