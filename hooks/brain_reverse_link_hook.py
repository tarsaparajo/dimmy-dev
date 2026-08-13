#!/usr/bin/env python3
"""Dimmy Dev — PostToolUse + SessionEnd hook: reverse-link + session heartbeat.

Este hook roda em dois eventos:

- **PostToolUse** (Edit/Write/MultiEdit): detecta paths sob `{slug}-brain/` e
  agrega-os em estado por sessao. Em vez de emitir uma instrucao ao assistente
  a CADA edicao (ruidoso em ondas inteiras de modelagem com 5+ lentes x N edits),
  o hook usa **debounce por path** dentro de uma janela curta e **agrupamento por
  sessao** com flush diferido.
- **SessionEnd**: emite uma unica instrucao final consolidada para o assistente
  invocar `/brain-map reverse-link-only` cobrindo todos os paths agregados na
  sessao. Idempotente — invocacao multipla e segura.

Estrategia de debounce/agregacao (v0.12.4+, fechando G6):

1. **Estado por sessao** persistido em `/tmp/dimmy-dev-hook-{session_id}.json`.
   Cada entrada: `{ path: ISO-8601_first_seen }`. session_id vem do payload
   do harness (campo `session_id` em PostToolUse/SessionEnd; fallback para PID
   do processo pai).
2. **Janela de debounce por path:** dentro de uma janela de DEBOUNCE_WINDOW_SECONDS
   (default 30s), o mesmo path so emite instrucao uma vez no PostToolUse. Edicoes
   subsequentes do mesmo path dentro da janela apenas atualizam `last_seen`.
3. **Tamanho do batch:** quando o estado acumula mais de BATCH_THRESHOLD paths
   distintos, emitir instrucao consolidada cobrindo TODOS no PostToolUse corrente
   (early-flush) — evita perder back-link em sessoes muito longas que nunca
   acionam SessionEnd (ex.: kill do processo).
4. **Flush em SessionEnd:** emite instrucao final cobrindo todos os paths
   agregados que ainda nao foram emitidos (campo `emitted: bool` por entrada).
5. **TTL implicito:** estado e arquivo /tmp; SO limpa periodicamente. Sem GC
   manual.

Este desenho preserva o protocolo canonico: hook NUNCA executa `/brain-map`
sozinho. Apenas instrui o assistente via `additionalContext` (evento agregado
ou consolidado).

Contrato dos eventos (claude-code):
- Input via stdin: JSON com `tool_input`, `tool_response`, `session_id`,
  `hook_event_name` (em SessionEnd vem null para tool_input).
- Output via stdout (opcional): JSON no formato
  `{"hookSpecificOutput": {"hookEventName": "<evento>",
    "additionalContext": "..."}}`.
  **`hookEventName` e OBRIGATORIO.** O host trata `hookSpecificOutput` como um
  union DISCRIMINADO POR EVENTO; sem o discriminante — ou com um valor fora do
  enum — a saida INTEIRA e rejeitada na validacao e o erro e impresso no chat.
  Eventos que aceitam `hookSpecificOutput`: PreToolUse, UserPromptSubmit,
  PostToolUse, PostToolBatch, Stop, SubagentStop. **SessionEnd NAO aceita** —
  ver `handle_session_end` para o unico caso em que este hook ainda emite sob
  esse nome (wire-format interno adapter<->hook, que nunca chega ao validador).

Heartbeat de sessao concorrente (v1.3.1+, fechando G1/G5/G6 do protocolo):

- Sempre que o hook detecta um artefato do Brain, atualiza
  `{brain}/_graph/.session-heartbeat.yaml` com `current_session.session_id`,
  `started_at`, `last_heartbeat_at`, `last_action`, `agent_or_skill`, `pid`.
- Antes de gravar, le o heartbeat anterior. Se `session_id` for diferente E
  `now - last_heartbeat_at` < 5min, emite warning critico de sessao concorrente
  (apenas uma vez por sessao via flag `_heartbeat_warned`).
- Em SessionEnd, o hook move `current_session` para `last_session_end` com
  `reason: graceful`.
- Heartbeat e detectivo, nao bloqueante. Editar o arquivo manualmente quebra a
  deteccao — o `warning:` no proprio YAML alerta o operador.
- Implementado sem dep de PyYAML: parse via regex (chaves canonicas) e write via
  template literal compativel com o schema documentado em
  `_core/SESSION_HEARTBEAT_PROTOCOL.md`.

Politica de filtragem (v0.12.5+):
- Detecta Brain via duas estrategias, em ordem:
  1. **Padrao canonico:** path contem `<slug>-brain/` (kebab-case + sufixo `-brain`).
  2. **Fallback custom-layout (v0.12.5+):** path contem `metadata.yaml` adjacente em ancestral.
     Stat barata: subir ate encontrar `metadata.yaml` com `project_slug:` no conteudo.
     Limite: 6 niveis acima para nao varrer arvore inteira. Cache de detection
     positiva no estado por sessao para evitar re-walk a cada PostToolUse.
     Se detectado, registrar `_warned_custom_layout: true` no estado da sessao
     (apenas um aviso por sessao, no proximo PostToolUse, instruindo o assistente
     a recomendar renomeacao para padrao canonico).
- Ignora `_graph/`, `operational/logs/`, `AGENTS.md`/`CLAUDE.md` raiz do Brain (v1.29.0+: AGENTS.md e o real, CLAUDE.md symlink).
- Apenas `.md`/`.yaml`/`.yml`.

Interacao com `{repo-root}/CLAUDE.md` (v1.9.0+, esclarecimento canonico v1.9.1+):

- O `{repo-root}/CLAUDE.md` (mapa raiz do projeto, acima do Brain — fora do escopo de varredura deste hook)
  e **gerido pelo agente `project-structure-curator`** (sub-passo final do `/brain-map rebuild`).
- Hook **NAO injeta back-link** em edicoes do `{repo-root}/CLAUDE.md` — esse arquivo nao tem
  `consumers[]` reverso (nao e artefato do Brain). Hook simplesmente ignora — `is_brain_artifact()`
  retorna False para paths fora de `{slug}-brain/`.
- Operador pode editar manualmente o `{repo-root}/CLAUDE.md` (customizacoes pessoais fora das secoes
  alvo do curator). Curator preserva essas customizacoes via Edit cirurgico — sobrescreve **apenas**
  4 elementos canonicos: (1) linha `**Plugin:** ...`, (2) linha `**Briefing atual:** ...`,
  (3) secao `## Estrutura do Projeto`, (4) secao `## Pasta core/ — Apontamentos Vivos`.

v1.8.0+ — Edicoes em `{repo-root}/core/{tema}/*.md` (pasta core/, irma do Brain):
- Hook detecta edicoes via `is_core_artifact()` (sem `_warned_custom_layout`).
- Quando arquivo novo sob `core/{tema}/`: injeta header canonico (9 campos minimos).
- Quando arquivo existente sob `core/{tema}/`: atualiza `last_updated_at` + `briefing_version_at_last_update`.
- Detalhes em `_core/CORE_FOLDER_PROTOCOL.md` + `schemas/core/core-artifact-schema.md`.

v1.20.0+ — Edicoes em `{repo-root}/_strategic/{slug-mapping}/*.md` (pasta `_strategic/`, sibling de `core/`):
- Hook detecta edicoes via `is_strategic_artifact()` (paralela a `is_core_artifact()`).
- Strategic Mapping (SM) e camada paralela transversal — separada semanticamente de Empirical Canonical (`core/`).
- Quando arquivo novo sob `_strategic/{slug}/`: injeta header canonico com `canonical_topic: strategic_mapping` automatico.
- Quando arquivo existente: atualiza timestamps + briefing_version.
- Namespace no grafo permanece `core:{id}` para minimizar disruption (decisao operador v1.20.0).
- Detalhes em `_core/STRATEGIC_MAPPING_PROTOCOL.md` v1.2.0+.
"""

from __future__ import annotations

import json
import os
import re
import sys
import time
import tempfile
from pathlib import Path, PurePosixPath


BRAIN_DIR_PATTERN = re.compile(r"(^|/)([a-z0-9][a-z0-9-]*)-brain(/|$)")
SKIP_SUBPATHS = ("/_graph/", "/operational/logs/")
ALLOWED_SUFFIXES = (".md", ".yaml", ".yml")
CUSTOM_LAYOUT_MAX_DEPTH = 6
METADATA_PROJECT_SLUG_PATTERN = re.compile(r"^project_slug\s*:", re.MULTILINE)

ACTIVE_TRACK_TYPE_PATTERN = re.compile(
    r"^active_track\s*:\s*\n(?:[ \t]+.*\n)*?[ \t]+type\s*:\s*([a-zA-Z]+)",
    re.MULTILINE,
)
ACTIVE_TRACK_SLUG_PATTERN = re.compile(
    r"^active_track\s*:\s*\n(?:[ \t]+.*\n)*?[ \t]+branch_slug\s*:\s*([^\s\n#]+)",
    re.MULTILINE,
)

DEBOUNCE_WINDOW_SECONDS = 30
BATCH_THRESHOLD = 8

# v1.104.0 — o aviso tinha destinatario certo (v1.88.0) e NENHUMA via de saida.
#
# Medido: **6 de 6 agentes** terminaram a sessao com o item pendente, cada um
# explicando por escrito por que nao o executou — e todos tinham razao (a maioria
# era subagente, e subagente nao resolve slash command). O aviso reaparecia a
# cada edicao seguinte, correto e inutil, ate o fim da sessao.
#
# Um aviso que so pode ser IGNORADO treina o leitor a ignorar avisos — e o dano
# nao fica contido nele: a proxima mensagem do mesmo canal, que pode ser
# critica, herda o descredito. E o mesmo mecanismo da fadiga de severidade, por
# outra via.
#
# Duas saidas, e as duas sao baratas:
#   * ACK — "vou fazer no fecho": silencia ate o proximo MARCO (nao ate a
#     proxima edicao), porque a acao correta acontece uma vez, no fim;
#   * DEFER com destinatario — "quem edita aqui e subagente": silencia para
#     ESTE destinatario e mantem o aviso para o orquestrador, que e quem pode
#     executa-lo.
#
# O estado do ack vive no mesmo arquivo de sessao do debounce — nao ha
# persistencia nova, e o ack morre com a sessao, que e o escopo certo.
ACK_MARKER = "reverse_link_ack"
ACK_SILENCE_UNTIL_MARK = "next_milestone"

STATE_PREFIX = "dimmy-dev-hook-"

HEARTBEAT_FILENAME = ".session-heartbeat.yaml"
HEARTBEAT_STALENESS_WARN_SECONDS = 5 * 60  # < 5min => sessao concorrente ativa
HEARTBEAT_STALENESS_TIMEOUT_SECONDS = 30 * 60  # >= 30min => orfao/crash
HEARTBEAT_REWARN_INTERVAL_DEFAULT_SECONDS = 30 * 60  # v1.5.0+ default: re-warn a cada 30min se concorrente persiste

HEARTBEAT_SESSION_ID_PATTERN = re.compile(
    r"^current_session\s*:\s*\n(?:[ \t]+.*\n)*?[ \t]+session_id\s*:\s*([^\s\n#]+)",
    re.MULTILINE,
)
HEARTBEAT_LAST_AT_PATTERN = re.compile(
    r"^current_session\s*:\s*\n(?:[ \t]+.*\n)*?[ \t]+last_heartbeat_at\s*:\s*([^\s\n#]+)",
    re.MULTILINE,
)
HEARTBEAT_AGENT_PATTERN = re.compile(
    r"^current_session\s*:\s*\n(?:[ \t]+.*\n)*?[ \t]+agent_or_skill\s*:\s*([^\n#]+)",
    re.MULTILINE,
)


def resolve_active_track(brain_root: str) -> str | None:
    """Le metadata.yaml do brain_root e devolve string identificadora da track ativa.

    Retorna:
      - "trunk" se active_track.type == trunk
      - "branch:<slug>" se active_track.type == branch e branch_slug presente
      - None se ausente, ilegivel ou type desconhecido (caller injeta sem --track).
    """
    try:
        meta_path = Path(brain_root) / "metadata.yaml"
        if not meta_path.is_file():
            return None
        content = meta_path.read_text(encoding="utf-8", errors="replace")
    except OSError:
        return None

    type_match = ACTIVE_TRACK_TYPE_PATTERN.search(content)
    if type_match is None:
        return None
    track_type = type_match.group(1).strip().lower()
    if track_type == "trunk":
        return "trunk"
    if track_type == "branch":
        slug_match = ACTIVE_TRACK_SLUG_PATTERN.search(content)
        if slug_match is None:
            return None
        slug = slug_match.group(1).strip().strip('"').strip("'")
        if not slug or slug.lower() in ("null", "~"):
            return None
        return f"branch:{slug}"
    return None


def derive_brain_root_from_path(file_path: str) -> str | None:
    """Para padrao canonico `<slug>-brain/`, devolve o root absoluto do brain."""
    try:
        resolved = str(Path(file_path).resolve()).replace("\\", "/")
    except (OSError, ValueError):
        return None
    match = BRAIN_DIR_PATTERN.search(resolved)
    if match is None:
        return None
    end_idx = resolved.find(f"{match.group(2)}-brain")
    if end_idx < 0:
        return None
    return resolved[: end_idx + len(match.group(2)) + len("-brain")]


def find_brain_root_via_metadata(file_path: str) -> str | None:
    """Fallback v0.12.5+: detecta Brain renomeado procurando metadata.yaml em ancestrais.

    Retorna path absoluto do diretorio do Brain (onde metadata.yaml mora) ou None.
    Limite de profundidade evita varrer arvore inteira em sistema de arquivos grande.
    """
    try:
        current = Path(file_path).resolve().parent
    except (OSError, ValueError):
        return None

    for _ in range(CUSTOM_LAYOUT_MAX_DEPTH):
        candidate = current / "metadata.yaml"
        if candidate.is_file():
            try:
                content = candidate.read_text(encoding="utf-8", errors="replace")
                if METADATA_PROJECT_SLUG_PATTERN.search(content):
                    return str(current).replace("\\", "/")
            except OSError:
                pass
        if current.parent == current:
            break
        current = current.parent
    return None


# --- P17: o instrumento de medicao vive no hook (v1.74.0+) ------------------
#
# Gatilho canonico do P17: **50 kB de bytes brutos**, conforme
# `_core/COHESIVE_FRAGMENTATION_PROTOCOL.md` ("Quando uma fragmentacao e
# exigida", item 1). O numero e em BYTES por escolha do protocolo: em portugues
# com diacriticos e termos compostos o tokenizador real produz ~1.5-1.6x o que
# `bytes/4` sugere, entao o gatilho em bytes ja embute a margem ate o limite
# duro de leitura. Aviso comeca a 90% — cedo o bastante para a fragmentacao
# (P19) ser DECIDIDA antes do estouro, e nao constatada depois dele.
P17_TRIGGER_BYTES = 50000
P17_WARN_BYTES = int(P17_TRIGGER_BYTES * 0.9)               # 45.000


def build_p17_size_warning(file_path: str) -> str | None:
    """Mede o arquivo escrito e devolve o numero quando ele se aproxima do P17.

    Devolve None abaixo do limiar de aviso — o silencio e o caso comum.

    Existe porque o P17 cobra um limite de um ator sem instrumento: o agente
    dispoe de Read/Glob/Grep e nenhum deles conta bytes. Cobrar medicao de quem
    nao pode medir nao produz medicao, produz estimativa — e estimativa de
    tamanho por leitura erra em ordem de grandeza nos DOIS sentidos, o que a
    torna ruido, nao vies (nao ha constante que a calibre). O hook ja roda em
    toda escrita e tem `os.stat`: entao ele mede e devolve o numero.
    """
    try:
        size = os.stat(file_path).st_size
    except OSError:
        return None
    if size < P17_WARN_BYTES:
        return None
    if size >= P17_TRIGGER_BYTES:
        estado = (f"**ACIMA do gatilho P17** ({P17_TRIGGER_BYTES} bytes): este "
                  f"substrato exige fragmentacao coesa")
        acao = ("Fragmente pelo eixo canonico declarado no schema "
                "correspondente (P19: indice + partes com frontmatter "
                "contratual) ANTES de considerar o artefato entregue")
    else:
        pct = int(size * 100 / P17_TRIGGER_BYTES)
        estado = f"a {pct}% do gatilho P17 ({P17_TRIGGER_BYTES} bytes)"
        acao = ("Avalie fragmentar por P19 agora — depois do estouro a "
                "fragmentacao custa mais e a leitura ja saiu parcial")
    return (f"[dimmy-dev hook | p17-size] `{os.path.basename(file_path)}`: "
            f"**{size} bytes** — {estado}. {acao}. Este numero foi MEDIDO "
            f"(`os.stat`), nao estimado: **nao re-estime o tamanho por "
            f"leitura** — use este valor. Auto-estimativa registrada como "
            f"medicao e o defeito que este aviso existe para eliminar "
            f"(`_core/COHESIVE_FRAGMENTATION_PROTOCOL.md`).")


def is_brain_artifact(file_path: str) -> tuple[bool, str | None]:
    """Determina se o path e um artefato do Brain elegivel para reverse-link.

    Retorna (eligible, custom_brain_root). custom_brain_root != None indica
    layout custom (Brain renomeado) — emite warning unico por sessao.
    """
    if not file_path:
        return False, None

    norm = file_path.replace("\\", "/")
    custom_root: str | None = None

    if BRAIN_DIR_PATTERN.search(norm):
        # Padrao canonico — caminho rapido.
        pass
    else:
        # Fallback custom-layout: procura metadata.yaml em ancestrais.
        #
        # v1.74.0 — GUARD DE PLUGIN, antes do fallback. O mesmo guard ja
        # protegia `is_core_artifact` e `is_strategic_artifact` desde a v1.43.3,
        # e nunca foi estendido a este terceiro caminho de deteccao. A
        # consequencia: a arvore do PROPRIO plugin tem
        # `templates/brain/metadata.yaml` — um TEMPLATE, com `project_slug:` no
        # corpo —, entao o ancestor walk o encontrava e tratava a pasta de
        # templates do plugin como se fosse o Brain de um projeto. Toda edicao
        # em `templates/brain/` (isto e, toda sessao de `/self-improve`) emitia
        # instrucao espuria de reverse-link + aviso de layout custom.
        #
        # Guard assimetrico e a assinatura do defeito: a protecao existia em dois
        # de tres caminhos, e o terceiro nunca foi coberto porque ninguem cruzou
        # a lista de caminhos com a lista de guards.
        try:
            resolved_for_guard = str(Path(file_path).resolve()).replace("\\", "/")
        except (OSError, ValueError):
            resolved_for_guard = norm
        if _is_inside_plugin(resolved_for_guard):
            return False, None
        custom_root = find_brain_root_via_metadata(file_path)
        if custom_root is None:
            return False, None
        # Verificar que o file_path esta de fato sob custom_root.
        try:
            resolved = str(Path(file_path).resolve()).replace("\\", "/")
            if not resolved.startswith(custom_root + "/"):
                return False, None
        except (OSError, ValueError):
            return False, None

    for skip in SKIP_SUBPATHS:
        if skip in norm:
            return False, custom_root

    pure = PurePosixPath(norm)
    if pure.suffix.lower() not in ALLOWED_SUFFIXES:
        return False, custom_root

    # v1.29.0+: AGENTS.md e o arquivo real do indice do Brain; CLAUDE.md e symlink
    # para ele. Ambos os nomes devem ser pulados (skip) no indice raiz do Brain.
    # Com INV-1/INV-2 do SUBSTRATE_FILENAME_PROTOCOL, edicoes caem em AGENTS.md;
    # manter CLAUDE.md por defesa (editor que escreva via symlink expoe qualquer nome).
    if pure.name in ("AGENTS.md", "CLAUDE.md"):
        parent_str = str(pure.parent).replace("\\", "/")
        match = BRAIN_DIR_PATTERN.search(parent_str)
        if match:
            after = parent_str.split(match.group(2) + "-brain", 1)[-1]
            if after in ("", "/"):
                return False, custom_root
        elif custom_root is not None:
            # AGENTS.md/CLAUDE.md raiz no layout custom: parent e o proprio brain root.
            if str(pure.parent).replace("\\", "/").rstrip("/") == custom_root.rstrip("/"):
                return False, custom_root

    return True, custom_root


def state_file_for(session_id: str) -> Path:
    safe = re.sub(r"[^a-zA-Z0-9_.-]", "_", session_id or "default")
    return Path(tempfile.gettempdir()) / f"{STATE_PREFIX}{safe}.json"


def load_state(session_id: str) -> dict:
    path = state_file_for(session_id)
    if not path.exists():
        return {"paths": {}}
    try:
        with path.open("r", encoding="utf-8") as f:
            data = json.load(f)
            if not isinstance(data, dict) or "paths" not in data:
                return {"paths": {}}
            return data
    except (json.JSONDecodeError, OSError):
        return {"paths": {}}


def save_state(session_id: str, state: dict) -> None:
    path = state_file_for(session_id)
    try:
        with path.open("w", encoding="utf-8") as f:
            json.dump(state, f)
    except OSError:
        pass


def clear_state(session_id: str) -> None:
    path = state_file_for(session_id)
    try:
        if path.exists():
            path.unlink()
    except OSError:
        pass


def now_ts() -> float:
    return time.time()


def build_consolidated_instruction(paths: list[str], reason: str, track: str | None = None) -> str:
    track_flag = f" --track {track}" if track else ""
    track_note = (
        f" (track ativa resolvida do `metadata.yaml#active_track`: `{track}`)"
        if track
        else " (track ativa nao resolvida — assistente deve resolver via `metadata.yaml#active_track` antes de invocar)"
    )
    # v1.88.0 — o DESTINATARIO importa tanto quanto a forma. Se quem edita e um
    # subagente, ele nao invoca slash command nenhum: a instrucao chega a quem
    # nao pode executa-la (`_core/AGENT_INVOCATION_BOUNDARY.md`). E numa operacao
    # de dez arquivos o operador recebia dez lembretes mais os de lote, todos da
    # MESMA acao — que so precisa acontecer UMA vez, no fim. Ruido que treina o
    # leitor a ignorar o aviso, que e o mesmo dano que a fadiga de severidade
    # causa por outra via. A instrucao passa a dizer QUEM executa e QUANDO.
    if len(paths) == 1:
        return (
            f"[dimmy-dev hook | {reason}] O arquivo `{paths[0]}` foi editado nesta sessao. "
            f"Para manter `consumers[]` reverso consistente com `sources[]`/`anchor_refs[]`, "
            f"o ORQUESTRADOR (o laco principal — nao um subagente, que nao resolve "
            f"slash command) invoca `/brain-map reverse-link-only --target {paths[0]}{track_flag}` "
            f"UMA VEZ, ao final do passo corrente — nao a cada arquivo."
            f"{track_note} Operacao idempotente, sem human-gate. "
            f"**Para silenciar ate o proximo marco** (quando a acao correta e "
            f"faze-la no fecho, nao agora), registre `{ACK_MARKER}` no estado "
            f"da sessao — um aviso que so pode ser IGNORADO treina o leitor a "
            f"ignorar avisos, e o descredito nao fica contido nele."
        )
    listed = "\n".join(f"  - {p}" for p in paths)
    return (
        f"[dimmy-dev hook | {reason}] {len(paths)} artefato(s) do Brain editados nesta sessao:\n"
        f"{listed}\n"
        f"Para manter `consumers[]` reverso consistente com `sources[]`/`anchor_refs[]`, invoque "
        f"`/brain-map reverse-link-only{track_flag}` UMA UNICA VEZ cobrindo os paths acima ao final do passo "
        f"corrente (ou agora, se ja agrupou trabalho suficiente) — quem invoca e o ORQUESTRADOR, nao um "
        f"subagente.{track_note} Operacao idempotente, sem human-gate. "
        f"Se preferir, invoque `/brain-map rebuild{track_flag}` para snapshot completo — back-link e subset do rebuild."
    )


def emit(payload_dict: dict) -> None:
    sys.stdout.write(json.dumps(payload_dict))


def build_custom_layout_warning(custom_root: str) -> str:
    return (
        f"[dimmy-dev hook | custom-layout] Detectei artefato do Brain em layout customizado "
        f"(Brain em `{custom_root}` sem sufixo `-brain/`). O hook tolerou via fallback "
        f"(metadata.yaml ancestral), mas o padrao canonico do plugin e `<slug>-brain/`. "
        f"Recomendo renomear a pasta para o padrao para garantir compatibilidade total com "
        f"futuras versoes (algumas skills usam o padrao canonico para autodescobrir o Brain). "
        f"Aviso unico por sessao."
    )


def heartbeat_path(brain_root: str) -> Path:
    return Path(brain_root) / "_graph" / HEARTBEAT_FILENAME


def parse_iso8601_to_ts(value: str) -> float | None:
    if not value:
        return None
    try:
        from datetime import datetime
        v = value.strip().strip('"').strip("'")
        if v.endswith("Z"):
            v = v[:-1] + "+00:00"
        return datetime.fromisoformat(v).timestamp()
    except (ValueError, ImportError):
        return None


def now_iso() -> str:
    from datetime import datetime, timezone
    return datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")


def read_heartbeat(brain_root: str) -> dict | None:
    """Le heartbeat YAML via regex (sem dep de PyYAML).

    Retorna dict com chaves opcionais: session_id, last_heartbeat_at, agent_or_skill.
    Retorna None se arquivo ausente ou ilegivel.
    """
    path = heartbeat_path(brain_root)
    try:
        if not path.is_file():
            return None
        content = path.read_text(encoding="utf-8", errors="replace")
    except OSError:
        return None

    out: dict = {}
    sid = HEARTBEAT_SESSION_ID_PATTERN.search(content)
    if sid:
        v = sid.group(1).strip().strip('"').strip("'")
        if v and v.lower() not in ("null", "~"):
            out["session_id"] = v
    last = HEARTBEAT_LAST_AT_PATTERN.search(content)
    if last:
        v = last.group(1).strip().strip('"').strip("'")
        if v and v.lower() not in ("null", "~"):
            out["last_heartbeat_at"] = v
    agent = HEARTBEAT_AGENT_PATTERN.search(content)
    if agent:
        v = agent.group(1).strip().strip('"').strip("'")
        if v and v.lower() not in ("null", "~"):
            out["agent_or_skill"] = v
    return out


def write_heartbeat(
    brain_root: str,
    session_id: str,
    started_at: str,
    last_heartbeat_at: str,
    last_action: str,
    agent_or_skill: str,
    pid: int | None,
    last_session_end: dict | None = None,
) -> None:
    """Escreve heartbeat YAML preservando formato canonico do protocolo.

    Sem dep de PyYAML — emite YAML literal compatible com o schema documentado
    em `_core/SESSION_HEARTBEAT_PROTOCOL.md`.
    """
    path = heartbeat_path(brain_root)
    try:
        path.parent.mkdir(parents=True, exist_ok=True)
    except OSError:
        return

    lines = [
        "---",
        'schema_version: "1.0"',
        "current_session:",
        f'  session_id: "{session_id}"',
        f'  started_at: "{started_at}"',
        f'  last_heartbeat_at: "{last_heartbeat_at}"',
        f'  last_action: "{last_action}"',
        f'  agent_or_skill: "{agent_or_skill}"',
    ]
    if pid is not None:
        lines.append(f"  pid: {pid}")
    else:
        lines.append("  pid: null")

    if last_session_end:
        lines.append("last_session_end:")
        for key in ("session_id", "ended_at", "reason"):
            v = last_session_end.get(key)
            if v is None:
                lines.append(f"  {key}: null")
            else:
                lines.append(f'  {key}: "{v}"')
    else:
        lines.append("last_session_end: null")

    lines.append(
        'warning: "Heartbeat para deteccao de sessao concorrente. Editar manualmente quebra deteccao."'
    )

    body = "\n".join(lines) + "\n"
    try:
        path.write_text(body, encoding="utf-8")
    except OSError:
        pass


def heartbeat_concurrency_warning(prev: dict, age_seconds: float) -> str | None:
    """Gera warning se heartbeat anterior pertence a sessao distinta e esta < 5min.

    Retorna string de warning ou None se nao ha conflito.
    """
    if not prev:
        return None
    prev_session = prev.get("session_id")
    if not prev_session:
        return None
    if age_seconds >= HEARTBEAT_STALENESS_WARN_SECONDS:
        return None
    agent = prev.get("agent_or_skill") or "desconhecido"
    last_at = prev.get("last_heartbeat_at") or "desconhecido"
    return (
        f"[dimmy-dev hook | session-heartbeat | WARNING CRITICO] Detectei outra sessao do plugin "
        f"ATIVA agora neste Brain (session_id `{prev_session}`, ultimo agente `{agent}`, "
        f"ultimo heartbeat `{last_at}`, idade {int(age_seconds)}s < 5min). Continuar a escrever "
        f"em paralelo pode gerar conflitos de merge no Brain, divergencias canonicas e quebra de "
        f"`evidence.graph_snapshot.run_id`. RECOMENDACAO: verificar com o operador se ha de fato "
        f"outra sessao em curso e, se sim, pausar uma das duas. Detectivo, nao bloqueante."
    )


def _resolve_rewarn_interval_seconds(brain_root: str) -> int:
    """Resolve rewarn_interval_minutes do metadata.yaml#concurrency_policy ou default.

    v1.5.0+ — fechamento de I4. Retorna interval em SEGUNDOS. 0 = warn-once legado.
    Falha silenciosa para default (best-effort, hook nao deve quebrar por config malformada).
    """
    try:
        metadata_path = os.path.join(os.path.dirname(brain_root), "metadata.yaml")
        if not os.path.isfile(metadata_path):
            metadata_path = os.path.join(brain_root, "metadata.yaml")
        if not os.path.isfile(metadata_path):
            return HEARTBEAT_REWARN_INTERVAL_DEFAULT_SECONDS
        with open(metadata_path, "r", encoding="utf-8") as fh:
            text = fh.read()
        match = re.search(
            r"^concurrency_policy\s*:\s*\n(?:[ \t]+.*\n)*?[ \t]+rewarn_interval_minutes\s*:\s*(\d+)",
            text,
            re.MULTILINE,
        )
        if not match:
            return HEARTBEAT_REWARN_INTERVAL_DEFAULT_SECONDS
        minutes = int(match.group(1))
        if minutes < 0:
            return HEARTBEAT_REWARN_INTERVAL_DEFAULT_SECONDS
        return minutes * 60
    except Exception:
        return HEARTBEAT_REWARN_INTERVAL_DEFAULT_SECONDS


def update_heartbeat_for_session(
    brain_root: str,
    session_id: str,
    last_action: str,
    agent_or_skill: str,
    state: dict,
) -> str | None:
    """Atualiza heartbeat e retorna warning de concorrencia se aplicavel.

    Side effect: grava o arquivo. Mantem estado por sessao (`_heartbeat_started_at`,
    `_heartbeat_warned_at`) — v1.5.0+ usa timestamp ISO-8601 em vez de boolean,
    permitindo re-warn periodico apos rewarn_interval_minutes (default 30min;
    configuravel via metadata.yaml#concurrency_policy.rewarn_interval_minutes;
    valor 0 = warn-once legado).

    Migracao automatica do estado legado: se state contem `_heartbeat_warned: true`
    (boolean), sera reinterpretado como `_heartbeat_warned_at: started_at` (warned no
    inicio da sessao — re-warn dispara apos rewarn_interval).
    """
    now = now_iso()
    now_ts = time.time()
    pid = os.getppid() or None
    started = state.get("_heartbeat_started_at") or now

    # Migracao do estado legado boolean -> timestamp.
    if state.get("_heartbeat_warned") is True and not state.get("_heartbeat_warned_at"):
        state["_heartbeat_warned_at"] = started
    if "_heartbeat_warned" in state:
        # Limpar boolean legado para evitar logica duplicada.
        state.pop("_heartbeat_warned", None)

    prev = read_heartbeat(brain_root)
    warning: str | None = None

    if prev:
        prev_session = prev.get("session_id")
        same_session = prev_session == session_id

        if not same_session:
            prev_ts = parse_iso8601_to_ts(prev.get("last_heartbeat_at") or "")
            if prev_ts is not None:
                age = max(0.0, now_ts - prev_ts)
                if age < HEARTBEAT_STALENESS_WARN_SECONDS:
                    # Concorrencia ATIVA detectada. Decidir entre primeira emissao,
                    # re-emissao apos cooling-off, ou silencio.
                    warned_at_ts = parse_iso8601_to_ts(
                        state.get("_heartbeat_warned_at") or ""
                    )
                    rewarn_interval = _resolve_rewarn_interval_seconds(brain_root)

                    if warned_at_ts is None:
                        # Primeira emissao nesta sessao.
                        warning = heartbeat_concurrency_warning(prev, age)
                        state["_heartbeat_warned_at"] = now
                    elif rewarn_interval > 0 and (now_ts - warned_at_ts) >= rewarn_interval:
                        # Re-emissao apos cooling-off.
                        elapsed_minutes = int((now_ts - warned_at_ts) / 60)
                        base = heartbeat_concurrency_warning(prev, age)
                        warning = (
                            f"[!] CRITICO RE-EMITIDO: outra sessao continua ativa apos "
                            f"{elapsed_minutes} minutos do ultimo aviso.\n\n" + base
                        )
                        state["_heartbeat_warned_at"] = now
                    # else: cooling-off — silenciar
        else:
            # Mesma sessao prosseguindo: limpar warned_at (concorrencia anterior deixou de existir).
            state.pop("_heartbeat_warned_at", None)

    state["_heartbeat_started_at"] = started

    write_heartbeat(
        brain_root=brain_root,
        session_id=session_id,
        started_at=started,
        last_heartbeat_at=now,
        last_action=last_action,
        agent_or_skill=agent_or_skill,
        pid=pid,
        last_session_end=None,
    )
    return warning


def finalize_heartbeat_session_end(brain_root: str, session_id: str, state: dict) -> None:
    """Move current_session para last_session_end com reason=graceful."""
    started = state.get("_heartbeat_started_at") or now_iso()
    ended = now_iso()
    last_end = {
        "session_id": session_id,
        "ended_at": ended,
        "reason": "graceful",
    }
    write_heartbeat(
        brain_root=brain_root,
        session_id="",
        started_at=started,
        last_heartbeat_at=ended,
        last_action="session-end",
        agent_or_skill="hook:brain_reverse_link",
        pid=None,
        last_session_end=last_end,
    )


# =============================================================================
# v1.8.0+ — core/ folder governance
# =============================================================================

CORE_FOLDER_PATTERN = re.compile(r"(^|/)core/")

# v1.20.0+: pasta agregadora Strategic Mapping sibling de core/ no repo root
STRATEGIC_FOLDER_PATTERN = re.compile(r"(^|/)_strategic/")

# Regex para extrair version do briefing-mestre
BRIEFING_VERSION_PATTERN = re.compile(r'^version\s*:\s*"?([0-9]+\.[0-9]+\.[0-9]+)"?', re.MULTILINE)

# v1.69.0+ (Canonize 360) — anchor de BRANCH em pointed_from_anchors[].
# Prefixo `briefing/branches/{NNN}-{slug}/`; o `branch_slug` canonico e o grupo 2
# (SEM o prefixo numerico — `_core/BRANCH_FOLDER_NAMING.md`).
# IRMA CANONICA: `hooks/brain_rebuild.py#BRANCH_ANCHOR_PATTERN`. Os dois arquivos
# NAO se importam (o hook roda em processo novo por edit; importar o motor de
# 139 KB o reparsearia a cada escrita — mesma convencao de read_briefing_version).
# Divergencia entre as duas copias e drift: manter em sincronia.
BRANCH_ANCHOR_PATTERN = re.compile(
    r"^(?:[^/]*-brain/)?briefing/branches/(\d+)-([^/]+)/")


# v1.28.0+: pastas canonicas transversais cujo nome de diretorio difere do canonical_topic
# canonico esperado pelos schemas especializados. core/security/ mapeia para "security"
# (pasta == canonico) e portanto NAO precisa de entrada aqui.
CANONICAL_TOPIC_REMAP = {
    "harness": "harness_design",
    "system-planes": "system_planes",
    # v1.41.0+ grupo de Design: pastas cujo nome difere do canonical_topic canonico.
    # (wireframes/ -> "wireframes": pasta == canonico, sem entrada.)
    "product-defense": "product_defense",
    "brand": "brand_identity",
    "art-direction": "art_direction",
    # v1.50.0+ fecha o par de capacidades transversais pre-briefing: o product-vision
    # nunca teve entrada propria e caia no auto-derive do nome da pasta ("product-vision",
    # com hifen), divergindo do topic "product_vision" que `/status` prescreve na query
    # por node_index#canonical_topic. Entrada explicita alinha o par ao mesmo padrao.
    "product-vision": "product_vision",
    # v1.43.0+ capacidade transversal pre-briefing (par arquitetural do product-vision).
    "architecture-vision": "architecture_vision",
    # v1.44.0+ membro da familia transversal (DevOps & Delivery Architect).
    "devops": "devops_architecture",
    # v1.46.0+ Data & Analytics Vision Designer.
    "data-vision": "data_vision",
    # v1.68.0+ Regulatory & Compliance Posture Designer (core/compliance/ -> "compliance":
    # pasta == canonico, sem entrada aqui — como security/ e council/).
    # v1.52.0+ consolidacao DERIVADA do design system (core/design-system/). Nunca canonizavel
    # (pointed_from_briefing sempre false) — projecao portavel das fontes de design ja canonizadas.
    "design-system": "design_system",
    # v1.55.0+ Product Tribunal - capacidade transversal critica; rodadas datadas imutaveis em core/product-tribunal/{run-id}/.
    "product-tribunal": "product_tribunal",
    # v1.56.0+ Architecture Tribunal - par tecnico do Product Tribunal (critica adversarial do design agentico/sistema); rodadas datadas imutaveis em core/architecture-tribunal/{run-id}/.
    "architecture-tribunal": "architecture_tribunal",
    # v1.56.0+ Completeness Audit - auditor single-agent de completude (essencial-mas-ausente + elicitacao de requisitos); rodadas datadas em core/completeness-audit/{run-id}/.
    "completeness-audit": "completeness_audit",
    # v1.60.0+ Solution Design - decupador tecnico construtivo de UMA feature/algoritmo (viabilidade -> arquitetura -> algoritmo -> spec); rodadas datadas per-feature em core/solution-design/{capability}/{run-id}/.
    "solution-design": "solution_design",
    # v1.62.0+ Component Orchestration - mapeador da saga de negocio cross-componente de UM processo ponta-a-ponta (componentes 1:1 aos bounded contexts + ordem/DAG + contratos por edge + guards/retry + maquina de estado); rodadas datadas per-processo em core/component-orchestration/{process}/component-orchestration-{run-id}/.
    "component-orchestration": "component_orchestration",
    # v1.62.0+ Council elevado a topic dedicado datado (core/council/{assunto-slug}-{run-id}/). NAO precisa de remap: pasta 'council' == canonical_topic (como 'security'); registrado aqui apenas como nota — NAO adicionar entrada (auto-derive resolve).
}


def _coreignore_blocks(repo_root: str, rest: str) -> bool:
    """True se `core/{rest}` casa `{repo_root}/core/.coreignore` (v1.90.0+).

    **Esta e a metade que importa do `.coreignore`.** Manter o roster do grafo
    limpo e cosmetico; NAO ESCREVER dentro do que foi excluido e integridade: o
    hook injeta cabecalho canonico em qualquer `.md` sob `core/` que passe por
    Write/Edit, e um `.md` vendorizado de terceiro pode ter checksum publicado,
    golden test ou assinatura. Corromper esse arquivo e silencioso — o plugin
    nao tem como saber que ele e imutavel.

    Espelha `coreignore_matches` de `hooks/brain_rebuild.py`. Falha ABERTA (nao
    bloqueia) quando o arquivo nao existe ou nao pode ser lido: a exclusao e
    opt-in, e a ausencia dela e o caso normal.
    """
    import fnmatch
    path = os.path.join(repo_root, "core", ".coreignore")
    try:
        with open(path, encoding="utf-8", errors="replace") as f:
            pats = [ln.strip() for ln in f
                    if ln.strip() and not ln.strip().startswith("#")]
    except OSError:
        return False
    # v1.95.0 — DUAS correcoes no matcher, ambas verificadas por leitura.
    #
    # (a) SNAPSHOT DE REFRESH. A v1.94.0 mandou toda a familia transversal
    #     copiar o estado atual para `core/{tema}/.refresh-backup/{run-id}/`
    #     antes de reescrever. O snapshot existe para ser restaurado VERBATIM —
    #     e o hook injeta cabecalho canonico em qualquer `.md` sob `core/` que
    #     passe por Write/Edit. Escrever nele CORROMPE a copia de seguranca,
    #     que e o unico artefato cuja integridade byte a byte e o proposito.
    #     A exclusao vive aqui, e nao no `.coreignore` do projeto, porque o
    #     diretorio e criado por instrucao do PLUGIN — nao e escolha do projeto,
    #     e o `.coreignore` e opt-in.
    #
    # (b) PADRAO COM BARRA em nivel profundo. Um padrao terminado em `/` era
    #     comparado APENAS contra `parts[0]` — o primeiro nivel sob `core/`.
    #     Quem escrevesse `vendor/` esperando excluir `core/{tema}/vendor/` nao
    #     excluia nada, e nada avisava: o `.coreignore` nao valida padroes
    #     contra o que existe, entao a tentativa de conserto pela intuicao nao
    #     conserta e nao e denunciada. Agora o padrao com barra casa o segmento
    #     em QUALQUER nivel (o `*/vendor/` continua valendo e fica redundante).
    parts = rest.split("/")
    if ".refresh-backup" in parts:
        return True
    for pat in pats:
        p = pat.rstrip("/")
        if pat.endswith("/"):
            if any(seg == p or fnmatch.fnmatch(seg, p) for seg in parts):
                return True
            continue
        if "/" in p:
            if fnmatch.fnmatch(rest, p) or fnmatch.fnmatch(rest, p + "/*"):
                return True
        elif any(fnmatch.fnmatch(seg, p) for seg in parts):
            return True
    return False


def is_core_artifact(file_path: str) -> tuple[bool, str | None, str | None]:
    """Determina se o path e um artefato `core/{tema}/*.md` (v1.8.0+).

    Retorna (eligible, repo_root, canonical_topic).
    - eligible: True se o path esta sob `{repo-root}/core/{tema}/...md`
    - repo_root: path absoluto do diretorio raiz do monorepo (acima de core/ e do Brain)
    - canonical_topic: nome da subpasta `{tema}` (primeiro segmento sob core/)

    v1.13.0+ — Exclui paths sob `_core/` (doutrina interna do plugin) que tipicamente
    contem segmentos `core/` aninhados (ex.: `_core/ABSTRACTION/core/`, `_core/MODELING_PORTAL/core/`).
    Esses NAO sao artefatos `core/` do projeto materializado e nao devem receber
    header canonico injetado pelo hook.
    """
    if not file_path:
        return False, None, None

    norm = file_path.replace("\\", "/")

    # Aceitar apenas .md por enquanto (v1.8.0)
    if not norm.lower().endswith(".md"):
        return False, None, None

    # v1.13.0+: excluir explicitamente paths sob `_core/` (doutrina interna do plugin).
    # `_core/` e diretorio do plugin Dimmy Dev contendo protocolos canonicos, frameworks,
    # taxonomias. Quando esses substratos sao fragmentados por P19, podem ter subpastas
    # chamadas `core/` (ex.: `_core/ABSTRACTION/core/TAXONOMY.md`, `_core/MODELING_PORTAL/core/lens-NN/`).
    # Esses paths NAO sao artefatos do `core/` do projeto e devem ser ignorados.
    if "/_core/" in norm:
        return False, None, None

    # Localizar segmento "/core/" no path
    match = CORE_FOLDER_PATTERN.search(norm)
    if match is None:
        return False, None, None

    try:
        resolved = str(Path(file_path).resolve()).replace("\\", "/")
    except (OSError, ValueError):
        return False, None, None

    # Re-checagem apos resolve (paths simbolicos podem normalizar de forma diferente)
    if "/_core/" in resolved:
        return False, None, None

    # v1.43.3+: pular quando o arquivo esta DENTRO de um plugin dimmy-dev. A arvore
    # do plugin pode ter um `core/` ANCESTRAL (ex.: .../Remotra/core/.../dimmy-dev/),
    # que casaria CORE_FOLDER_PATTERN e injetaria header espurio. Guard por
    # `.claude-plugin/plugin.json` ancestral (+ CLAUDE_PLUGIN_ROOT fast-path).
    if _is_inside_plugin(resolved):
        return False, None, None

    core_idx = resolved.find("/core/")
    if core_idx < 0:
        return False, None, None

    repo_root = resolved[:core_idx]
    rest = resolved[core_idx + len("/core/"):]
    if not rest:
        return False, repo_root, None

    # canonical_topic = primeiro segmento apos core/
    parts = rest.split("/")
    canonical_topic = parts[0] if parts and parts[0] else None

    # v1.28.0+: remapear pastas transversais cujo nome de diretorio difere do canonical_topic
    # canonico (harness/ -> harness_design, system-planes/ -> system_planes). core/security/ ->
    # "security" (pasta == canonico). Defesa contra header injetado com topic divergente do
    # esperado pelos schemas especializados (harness-agent-schema, system-plane-schema).
    if canonical_topic in CANONICAL_TOPIC_REMAP:
        canonical_topic = CANONICAL_TOPIC_REMAP[canonical_topic]

    # Excluir README.md raiz do core/ (sem tema) e arquivos diretamente em core/ sem subpasta
    if not canonical_topic or len(parts) < 2:
        return False, repo_root, canonical_topic

    # v1.90.0+ — `.coreignore`: o hook NUNCA escreve dentro do que foi excluido.
    if _coreignore_blocks(repo_root, rest):
        return False, repo_root, canonical_topic

    return True, repo_root, canonical_topic


def is_strategic_artifact(file_path: str) -> tuple[bool, str | None, str | None]:
    """Determina se o path e um artefato `_strategic/{slug-mapping}/*.md` (v1.20.0+).

    Retorna (eligible, repo_root, sm_slug).
    - eligible: True se o path esta sob `{repo-root}/_strategic/{slug-mapping}/...md`
    - repo_root: path absoluto do diretorio raiz do monorepo (sibling de `_strategic/` e `core/`)
    - sm_slug: nome da subpasta `{slug-mapping}` (primeiro segmento sob `_strategic/`)

    Paralela a `is_core_artifact()` mas dispara em paths sob `_strategic/`. Quando eligible,
    o handler injeta header canonico com `canonical_topic: strategic_mapping` (em vez de
    inferir como artefato empirico).

    v1.20.0+ — Pasta agregadora canonica de Strategic Mappings realocada de `core/_strategic/`
    para `_strategic/` sibling de `core/` no repo root. Separacao semantica de Empirical Canonical.
    """
    if not file_path:
        return False, None, None

    norm = file_path.replace("\\", "/")

    if not norm.lower().endswith(".md"):
        return False, None, None

    # Excluir paths sob `_core/` (doutrina interna do plugin).
    if "/_core/" in norm:
        return False, None, None

    match = STRATEGIC_FOLDER_PATTERN.search(norm)
    if match is None:
        return False, None, None

    try:
        resolved = str(Path(file_path).resolve()).replace("\\", "/")
    except (OSError, ValueError):
        return False, None, None

    if "/_core/" in resolved:
        return False, None, None

    # v1.43.3+: pular quando o arquivo esta DENTRO de um plugin dimmy-dev (mesma
    # razao de is_core_artifact — a arvore do plugin pode ter `_strategic/` interno).
    if _is_inside_plugin(resolved):
        return False, None, None

    strat_idx = resolved.find("/_strategic/")
    if strat_idx < 0:
        return False, None, None

    repo_root = resolved[:strat_idx]
    rest = resolved[strat_idx + len("/_strategic/"):]
    if not rest:
        return False, repo_root, None

    parts = rest.split("/")
    sm_slug = parts[0] if parts and parts[0] else None

    # Excluir .gitkeep da pasta agregadora raiz e arquivos diretamente em _strategic/ sem subpasta
    if not sm_slug or len(parts) < 2:
        return False, repo_root, sm_slug

    return True, repo_root, sm_slug


def _is_inside_plugin(resolved_path: str) -> bool:
    """True se o path resolvido estiver DENTRO de um plugin dimmy-dev.

    Sinal canonico: existe `.claude-plugin/plugin.json` (ou `marketplace.json`)
    em QUALQUER ancestral entre o arquivo e a raiz do filesystem. Distingue
    "estou dentro de um plugin" de "estou num core/ de projeto real" — projetos
    dimmy reais NAO tem `.claude-plugin/` ancestral, so o plugin tem. Sem isso,
    a arvore do plugin (que pode morar sob o `core/` de um projeto, ex.
    `.../Remotra/core/.../dimmy-dev/`) casaria CORE_FOLDER_PATTERN e receberia
    header espurio.

    Fast-path: honra `CLAUDE_PLUGIN_ROOT` (o hooks.json o expande). O walk e o
    fallback robusto (nao depende do env estar setado)."""
    if not resolved_path:
        return False
    # Fast-path: CLAUDE_PLUGIN_ROOT (env expandido pelo harness no hooks.json).
    env_root = os.environ.get("CLAUDE_PLUGIN_ROOT")
    if env_root:
        try:
            root_resolved = str(Path(env_root).resolve()).replace("\\", "/")
            rp = resolved_path.rstrip("/")
            if rp == root_resolved or rp.startswith(root_resolved + "/"):
                return True
        except (OSError, ValueError):
            pass
    # Fallback robusto: subir do arquivo ate a raiz procurando o marcador de plugin.
    try:
        current = Path(resolved_path)
        if current.is_file() or current.suffix:
            current = current.parent
        while True:
            marker = current / ".claude-plugin"
            if (marker / "plugin.json").is_file() or (marker / "marketplace.json").is_file():
                return True
            parent = current.parent
            if parent == current:
                break
            current = parent
    except (OSError, ValueError):
        return False
    return False


def find_brain_root_from_repo_root(repo_root: str) -> str | None:
    """Localiza `{slug}-brain/` adjacente ao repo_root. Retorna path absoluto ou None.

    Usado pelo core/ hook para ler briefing.version do Brain irmao.
    """
    if not repo_root:
        return None
    try:
        repo_path = Path(repo_root)
        if not repo_path.is_dir():
            return None
        for child in repo_path.iterdir():
            if child.is_dir() and child.name.endswith("-brain"):
                return str(child).replace("\\", "/")
    except OSError:
        return None
    return None


def read_briefing_version(brain_root: str) -> str | None:
    """Le briefing.version do {brain_root}/briefing/briefing.md. Retorna string ou None."""
    if not brain_root:
        return None
    try:
        briefing_path = Path(brain_root) / "briefing" / "briefing.md"
        if not briefing_path.is_file():
            return None
        content = briefing_path.read_text(encoding="utf-8", errors="replace")
        # Frontmatter so ate o segundo `---`
        match = re.search(r"^---\n(.*?)\n---", content, re.DOTALL)
        if match:
            frontmatter = match.group(1)
            version_match = BRIEFING_VERSION_PATTERN.search(frontmatter)
            if version_match:
                return version_match.group(1)
    except OSError:
        return None
    return None


def read_branch_briefing_version(brain_root: str, branch_slug: str) -> str | None:
    """v1.69.0 (Canonize 360) — irma de read_briefing_version para a track de BRANCH.

    Le `version` do frontmatter de
    {brain_root}/briefing/branches/{NNN}-{branch_slug}/branch-briefing.md.
    A pasta carrega o indice cronologico zero-padded, mas o branch_slug canonico
    NAO tem o prefixo numerico (`_core/BRANCH_FOLDER_NAMING.md`) — dai o glob
    `*-{slug}`. Retorna string ou None quando ausente/ilegivel (o caller cai no
    fallback da versao do trunk; nunca excecao).
    """
    if not brain_root or not branch_slug:
        return None
    try:
        branches_dir = Path(brain_root) / "briefing" / "branches"
        if not branches_dir.is_dir():
            return None
        for candidate in sorted(branches_dir.glob(f"*-{branch_slug}")):
            briefing_path = candidate / "branch-briefing.md"
            if not briefing_path.is_file():
                continue
            content = briefing_path.read_text(encoding="utf-8", errors="replace")
            match = re.search(r"^---\n(.*?)\n---", content, re.DOTALL)
            if not match:
                continue
            version_match = BRIEFING_VERSION_PATTERN.search(match.group(1))
            if version_match:
                return version_match.group(1)
    except (OSError, ValueError):
        return None
    return None


def resolve_briefing_version_for_active_track(brain_root: str | None) -> str | None:
    """v1.69.0 — QUAL versao de briefing carimbar num artefato `core/`.

    O artefato `core/` permanece GLOBAL; o APONTAMENTO e que e track-aware
    (`_core/ACTIVE_TRACK_RESOLUTION.md` §4.8.1). Consequencia no carimbo: com
    `metadata.yaml#active_track.type == branch`, `briefing_version_at_last_update`
    referencia a versao do PROPRIO `branch-briefing.md` (canonizar em branch
    bumpa a versao da branch, nunca a do trunk); caso contrario, a do trunk.
    Reusa `resolve_active_track()` — nao reimplementa a leitura de metadata.
    Fallback para a versao do trunk quando o branch-briefing nao e legivel
    (degradacao graciosa — nunca drift falso).
    """
    if not brain_root:
        return None
    trunk_version = read_briefing_version(brain_root)
    track = resolve_active_track(brain_root)
    if track and track.startswith("branch:"):
        branch_version = read_branch_briefing_version(
            brain_root, track.split(":", 1)[1])
        if branch_version:
            return branch_version
    return trunk_version


# -----------------------------------------------------------------------------
# v1.71.0 (Graph Integrity 360) — track do PROPRIO artefato, derivada dos seus
# `pointed_from_anchors[]`. IMPLEMENTACAO IRMA (mesmas regras, duplicadas de
# proposito): `hooks/brain_rebuild.py#derive_track_from_anchors` /
# `#branch_slug_from_anchor` / `#_top_list_of_scalars`. Os dois arquivos nao se
# importam (ver nota em BRANCH_ANCHOR_PATTERN) — qualquer mudanca de regra aqui
# tem que ser espelhada la, e vice-versa.
#
# Motivo (B-3): ate v1.70.0 o carimbo de `briefing_version_at_last_update` resolvia
# pela track ATIVA, enquanto o motor do grafo computa drift POR-ANCHOR (a track do
# proprio artefato). Divergiam sempre que a track ativa != track do artefato, com
# consequencia silenciosa nas duas direcoes: drift FABRICADO (artefato de trunk
# editado em branch) e drift MASCARADO (artefato de branch editado no trunk).
# -----------------------------------------------------------------------------

def branch_slug_from_anchor(anchor: str) -> str | None:
    """branch_slug canonico de UM anchor de `pointed_from_anchors[]`, ou None
    quando o anchor e de trunk (ou malformado). Pura e total — nunca levanta."""
    if not anchor:
        return None
    s = str(anchor).strip().strip('"').strip("'").replace("\\", "/")
    s = s.split("#", 1)[0]
    if s.startswith("./"):
        s = s[2:]
    while s.startswith("../"):
        s = s[3:]
    m = BRANCH_ANCHOR_PATTERN.match(s.lstrip("/"))
    return m.group(2) if m else None


def derive_track_from_anchors(anchors: list) -> tuple[str, str | None]:
    """Deriva `(track, branch_slug)` de um `pointed_from_anchors[]`
    (`_core/ACTIVE_TRACK_RESOLUTION.md` §4.8.1).

    Regras (identicas as do motor): sem anchors -> `("trunk", None)`; QUALQUER
    anchor sem o prefixo `briefing/branches/{NNN}-{slug}/` -> `("trunk", None)`;
    TODOS os anchors de branch do MESMO slug -> `("branch", slug)`; slugs MISTOS
    -> `("trunk", None)` (trunk-dominante, porque o artefato e compartilhado).
    Pura e total — nunca levanta excecao com input malformado.
    """
    slugs, seen = set(), False
    for anchor in anchors or []:
        seen = True
        slug = branch_slug_from_anchor(anchor)
        if not slug:
            return ("trunk", None)
        slugs.add(slug)
    if not seen or len(slugs) != 1:
        return ("trunk", None)
    return ("branch", slugs.pop())


def read_pointed_from_anchors(frontmatter: str) -> list:
    """Le `pointed_from_anchors[]` do frontmatter de um artefato `core/`.

    Aceita as tres formas que o campo assume na pratica: inline (`[a, b]`),
    vazia (`[]`) e bloco multi-linha (`- a`). Espelha
    `hooks/brain_rebuild.py#_top_list_of_scalars`. Retorna sempre lista.
    """
    if not frontmatter:
        return []
    inline = re.search(
        r"(?m)^pointed_from_anchors\s*:\s*\[(.*?)\]", frontmatter)
    if inline:
        return [x.strip().strip('"').strip("'")
                for x in inline.group(1).split(",") if x.strip()]
    block = re.search(
        r"(?ms)^pointed_from_anchors\s*:\s*$(.*?)(?=^\S|\Z)", frontmatter)
    if not block:
        return []
    out = []
    for line in block.group(1).splitlines():
        item = re.match(r"^\s+-\s+(.*\S)\s*$", line)
        if item:
            out.append(item.group(1).strip().strip('"').strip("'"))
    return out


def resolve_briefing_version_for_artifact(
        brain_root: str | None, frontmatter: str) -> str | None:
    """v1.71.0 — QUAL versao de briefing carimbar num artefato `core/` que JA tem
    header (B-3). Fecha o seam stamp/read da v1.69.0: quem manda e a track do
    PROPRIO artefato (derivada dos seus `pointed_from_anchors[]`, exatamente como
    o motor faz em `derive_track_from_anchors`), NAO a track ativa da sessao —
    e a track do artefato que o rebuild usa do outro lado, ao comparar drift.

    Artefato sem anchor nenhum (pre-canonical) cai em
    `resolve_briefing_version_for_active_track()`: sem apontamento, a track ativa
    E a semantica correta. Degradacao graciosa: branch-briefing ilegivel volta
    para a versao do trunk (nunca drift falso).
    """
    if not brain_root:
        return None
    anchors = read_pointed_from_anchors(frontmatter)
    if not anchors:
        return resolve_briefing_version_for_active_track(brain_root)
    track, branch_slug = derive_track_from_anchors(anchors)
    if track == "branch" and branch_slug:
        branch_version = read_branch_briefing_version(brain_root, branch_slug)
        if branch_version:
            return branch_version
    return read_briefing_version(brain_root)


def has_core_header(content: str) -> bool:
    """Detecta se o conteudo ja tem frontmatter canonico de artefato core/.

    v1.8.0: reconhecia apenas `type: core_artifact`.
    v1.28.0+: reconhece tambem headers ESPECIALIZADOS (harness/system-planes/security)
    que usam `canonical_topic:` / `core_artifact_id:` sem necessariamente declarar
    `type: core_artifact` — evita o dual-header (injecao de um 2o frontmatter ACIMA do
    header especializado escrito pelos agentes briefing-harness/system-planes/security).
    """
    if not content.startswith("---\n"):
        return False
    match = re.search(r"^---\n(.*?)\n---", content, re.DOTALL)
    if not match:
        return False
    frontmatter = match.group(1)
    if "type: core_artifact" in frontmatter or "type:core_artifact" in frontmatter:
        return True
    return "canonical_topic:" in frontmatter or "core_artifact_id:" in frontmatter


def derive_core_artifact_id(file_path: str, canonical_topic: str) -> str:
    """Deriva core_artifact_id canonico: cd-{tema}-{slug} a partir do path.

    v1.20.0+: tambem reconhece paths sob `_strategic/{sm-slug}/...` quando canonical_topic
    e `strategic_mapping`. Para esses, parts[0] e o sm-slug (analogo ao tema em core/).
    """
    norm = file_path.replace("\\", "/")
    # v1.20.0+: detectar primeiro `_strategic/` (Strategic Mapping sibling de core/)
    strat_idx = norm.find("/_strategic/")
    if strat_idx >= 0:
        rest = norm[strat_idx + len("/_strategic/"):]
    else:
        core_idx = norm.find("/core/")
        rest = norm[core_idx + len("/core/"):] if core_idx >= 0 else norm
    # Remover extensao
    if rest.endswith(".md"):
        rest = rest[:-3]
    # Substituir / por - e normalizar
    parts = rest.split("/")
    # parts[0] e o tema (em core/) ou o sm-slug (em _strategic/)
    slug_parts = parts[1:]
    slug = "-".join(slug_parts).replace("_", "-").lower()
    # Remover prefixo - se houver (ex: _engine-decisions-log -> engine-decisions-log)
    slug = re.sub(r"^-+", "", slug)
    # Para SM, prefixo do id mantem cd- mas namespace logico distingue via canonical_topic
    if canonical_topic == "strategic_mapping":
        # parts[0] e o sm-slug; usar como segmento do id
        return f"cd-strategic-{parts[0]}-{slug}" if slug else f"cd-strategic-{parts[0]}"
    return f"cd-{canonical_topic}-{slug}"


def infer_core_kind(file_path: str, content: str) -> str:
    """Heuristica simples para inferir core_kind. Default: freeform."""
    norm = file_path.replace("\\", "/").lower()
    if "decision" in norm or "decisions-log" in norm or "_decisions" in norm:
        return "decisions_log"
    if norm.endswith(".json"):
        return "data_sample"
    if "report" in norm or "relatorio" in norm or "empirical" in norm:
        return "empirical_report"
    if "pipeline" in norm or "mockup" in norm or "snippet" in norm:
        return "mockup"
    # Heuristica de conteudo: muitos blocos de codigo Python = mockup
    if content.count("```python") >= 3 or content.count("```yaml") >= 5:
        return "mockup"
    return "freeform"


def get_canonical_timestamp() -> str:
    """Wrapper para hooks/get_timestamp.py (v1.7.0+). Fallback para datetime se helper ausente."""
    try:
        helper = Path(__file__).parent / "get_timestamp.py"
        if helper.is_file():
            import subprocess
            result = subprocess.run(
                ["python3", str(helper)],
                capture_output=True, text=True, timeout=2,
            )
            if result.returncode == 0:
                return result.stdout.strip()
    except Exception:
        pass
    # Fallback
    from datetime import datetime, timezone
    return datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%S+00:00")


def inject_core_header(file_path: str, canonical_topic: str, brain_root: str | None) -> str | None:
    """Injeta header canonico em arquivo `core/` que nao tem header. Retorna nota para o assistente ou None se falhou."""
    try:
        path = Path(file_path)
        if not path.is_file():
            return None
        content = path.read_text(encoding="utf-8", errors="replace")
    except OSError:
        return None

    if has_core_header(content):
        return None  # ja tem header — outro caminho atualiza timestamp

    now_iso_ts = get_canonical_timestamp()
    # v1.71.0 (B-3b): artefato NOVO nao tem `pointed_from_anchors[]` — logo nao tem
    # track propria a derivar, e a track ATIVA e a semantica correta (mesma regra do
    # fallback de `resolve_briefing_version_for_artifact`). Ate v1.70.0 esta funcao
    # carimbava a versao do TRUNK enquanto a irma uma funcao adiante ja resolvia pela
    # track ativa: criar um `core/` em branch gravava `at_creation`/`at_last_update`
    # com a versao do trunk e o primeiro edit reescrevia so `at_last_update` com a da
    # branch — duas linhas adjacentes do mesmo header com semanticas de track
    # diferentes na mesma sessao. NOTA: `/empirical` e documentado trunk-only
    # (§4.8.1 item 9), mas o hook dispara em QUALQUER Write sob `core/`.
    briefing_version = (resolve_briefing_version_for_active_track(brain_root)
                        if brain_root else None)
    bv = briefing_version or "unknown"
    artifact_id = derive_core_artifact_id(file_path, canonical_topic)
    core_kind = infer_core_kind(file_path, content)

    header = (
        "---\n"
        f"core_artifact_id: {artifact_id}\n"
        "type: core_artifact\n"
        f"core_kind: {core_kind}\n"
        f"created_at: \"{now_iso_ts}\"\n"
        f"last_updated_at: \"{now_iso_ts}\"\n"
        f"briefing_version_at_creation: \"{bv}\"\n"
        f"briefing_version_at_last_update: \"{bv}\"\n"
        "pointed_from_briefing: false\n"
        "pointed_from_anchors: []\n"
        f"canonical_topic: {canonical_topic}\n"
        "---\n\n"
    )

    try:
        path.write_text(header + content, encoding="utf-8")
        return (
            f"[dimmy-dev hook | core-header-injected] Header canonico v1.8.0 injetado em "
            f"`{file_path}` (core_artifact_id: `{artifact_id}`, core_kind: `{core_kind}`, "
            f"briefing_version: `{bv}`). Ver `_core/CORE_FOLDER_PROTOCOL.md`."
        )
    except OSError:
        return None


def update_core_header_timestamp(file_path: str, brain_root: str | None) -> str | None:
    """Atualiza last_updated_at + briefing_version_at_last_update em arquivo core/ com header existente.

    v1.69.0 (Canonize 360): a versao carimbada deixou de ser sempre a do trunk.
    v1.71.0 (Graph Integrity 360): e a versao da track do PROPRIO artefato,
    derivada dos seus `pointed_from_anchors[]`
    (`resolve_briefing_version_for_artifact`) — nao da track ativa da sessao.
    Carimbar pela track ativa fabricava drift (artefato de trunk editado enquanto
    a sessao estava numa branch) e mascarava drift (o inverso), porque o motor do
    grafo sempre computou a comparacao POR-ANCHOR. O header em si nao ganha campo
    novo: a dimensao de track continua derivada dos `pointed_from_anchors[]`.
    """
    try:
        path = Path(file_path)
        if not path.is_file():
            return None
        content = path.read_text(encoding="utf-8", errors="replace")
    except OSError:
        return None

    if not has_core_header(content):
        return None  # outro caminho injeta

    match = re.search(r"^---\n(.*?)\n---", content, re.DOTALL)
    if not match:
        return None

    frontmatter = match.group(1)
    body = content[match.end():]
    now_iso_ts = get_canonical_timestamp()
    briefing_version = resolve_briefing_version_for_artifact(
        brain_root, frontmatter)

    # Preservacao canonica de campos opcionais (v1.13.0+ EMPIRICAL_PROTOCOL, anteriormente EMPIRICO_PROTOCOL):
    # archetype, silence_canonization_alert, silence_canonization_reason,
    # canonization_alert_extended_until, canonization_extension_reason,
    # previous_artifact_ids sao PRESERVADOS automaticamente porque usamos
    # re.sub() apenas nos campos last_updated_at e briefing_version_at_last_update.
    # Demais campos do frontmatter permanecem intactos entre updates do hook.

    # Update last_updated_at
    new_frontmatter = re.sub(
        r'^last_updated_at\s*:\s*"[^"]*"',
        f'last_updated_at: "{now_iso_ts}"',
        frontmatter,
        flags=re.MULTILINE,
    )

    # Update briefing_version_at_last_update (se conseguimos ler briefing.version)
    if briefing_version:
        new_frontmatter = re.sub(
            r'^briefing_version_at_last_update\s*:\s*"[^"]*"',
            f'briefing_version_at_last_update: "{briefing_version}"',
            new_frontmatter,
            flags=re.MULTILINE,
        )

    if new_frontmatter == frontmatter:
        return None  # nada mudou

    new_content = "---\n" + new_frontmatter + "\n---" + body
    try:
        path.write_text(new_content, encoding="utf-8")
        return None  # update silencioso (sem ruido por edit)
    except OSError:
        return None


def handle_strategic_artifact(file_path: str) -> str | None:
    """Detecta arquivo sob `_strategic/{slug}/`, decide entre inject ou update (v1.20.0+).

    Paralela a `handle_core_artifact()` mas:
    - Dispara em paths sob `{repo-root}/_strategic/` (sibling de `core/`).
    - Forca `canonical_topic: strategic_mapping` no header injetado.
    - Namespace logico no grafo permanece `core:{id}` (decisao operador v1.20.0).
    """
    eligible, repo_root, sm_slug = is_strategic_artifact(file_path)
    if not eligible or not sm_slug:
        return None

    brain_root = find_brain_root_from_repo_root(repo_root) if repo_root else None

    try:
        content = Path(file_path).read_text(encoding="utf-8", errors="replace")
    except OSError:
        return None

    if has_core_header(content):
        update_core_header_timestamp(file_path, brain_root)
        return None
    else:
        # Forcar canonical_topic: strategic_mapping
        return inject_core_header(file_path, "strategic_mapping", brain_root)


def handle_core_artifact(file_path: str) -> str | None:
    """Detecta arquivo `core/`, decide entre inject ou update. Retorna nota opcional."""
    eligible, repo_root, canonical_topic = is_core_artifact(file_path)
    if not eligible or not canonical_topic:
        return None

    brain_root = find_brain_root_from_repo_root(repo_root) if repo_root else None

    try:
        content = Path(file_path).read_text(encoding="utf-8", errors="replace")
    except OSError:
        return None

    if has_core_header(content):
        # Atualizar timestamp (silencioso)
        update_core_header_timestamp(file_path, brain_root)
        return None
    else:
        # Injetar header (notifica assistente)
        return inject_core_header(file_path, canonical_topic, brain_root)


# =============================================================================
# Brain handler (preexistente)
# =============================================================================


# ---------------------------------------------------------------------------
# SECTION-ANCHOR DRIFT — deteccao write-time (v1.67.0)
# Detecta, no PostToolUse de um artefato do Brain, quando um heading que era
# CONTRATO PUBLICADO (tinha edge de entrada) deixou de resolver apos a edicao,
# e PROPOE o ripple via additionalContext ("no reverse writes"). Self-contained:
# hooks rodam em processo novo por edit — importar o motor de 139 KB
# reparsearia a cada edicao (mesma convencao de read_briefing_version).
# ---------------------------------------------------------------------------
_RIPPLE_ACCENT_MAP = str.maketrans(
    "áàâãäéèêëíìîïóòôõöúùûüçñ" "ÁÀÂÃÄÉÈÊËÍÌÎÏÓÒÔÕÖÚÙÛÜÇÑ",
    "aaaaaeeeeiiiiooooouuuucn" "aaaaaeeeeiiiiooooouuuucn",
)


def _ripple_slugify(heading: str) -> str:
    """Replica byte-a-byte de brain_rebuild.slugify_section (autoridade do slug
    que alimenta o hash de edge)."""
    if heading is None:
        return ""
    s = heading.strip().lstrip("#").strip()
    s = s.translate(_RIPPLE_ACCENT_MAP).lower()
    s = re.sub(r"[^a-z0-9\s-]", "", s)
    s = re.sub(r"\s+", "-", s)
    s = re.sub(r"-{2,}", "-", s)
    return s.strip("-")


def _ripple_heading_slugs(content: str) -> set:
    """Slugs dos headings do corpo (frontmatter descartado — paridade com
    build_section_index, que roda sobre o body)."""
    m = re.match(r"^---\s*\n.*?\n---\s*\n?", content, re.DOTALL)
    body = content[m.end():] if m else content
    slugs = set()
    for line in body.splitlines():
        mm = re.match(r"^#+\s+(.+?)\s*$", line)
        if mm:
            slugs.add(_ripple_slugify(mm.group(1)))
    slugs.discard("")
    return slugs


def _ripple_levenshtein(a: str, b: str, max_dist: int) -> int:
    la, lb = len(a), len(b)
    if abs(la - lb) > max_dist:
        return max_dist + 1
    prev = list(range(lb + 1))
    for i in range(1, la + 1):
        cur = [i] + [0] * lb
        row_min = i
        ai = a[i - 1]
        for j in range(1, lb + 1):
            cost = 0 if ai == b[j - 1] else 1
            cur[j] = min(prev[j] + 1, cur[j - 1] + 1, prev[j - 1] + cost)
            if cur[j] < row_min:
                row_min = cur[j]
        if row_min > max_dist:
            return max_dist + 1
        prev = cur
    return prev[lb]


def _ripple_similarity(a: str, b: str) -> float:
    """Mesma metrica do motor (section_anchor_autofix_proposals)."""
    if a == b:
        return 1.0
    at = [t for t in a.split("-") if t]
    bt = [t for t in b.split("-") if t]
    if not at or not bt:
        return 0.0
    sa, sb = set(at), set(bt)
    containment = len(sa & sb) / min(len(sa), len(sb))
    maxlen = max(len(a), len(b)) or 1
    dist = _ripple_levenshtein(a, b, maxlen)
    edit_sim = 1.0 - dist / maxlen
    return max(edit_sim, 0.4 * edit_sim + 0.6 * containment)


def detect_section_ripple(brain_root: str, file_path: str) -> "str | None":
    """Se a edicao removeu/renomeou um heading que tinha edge de entrada valido,
    devolve uma instrucao de ripple; senao None. Barato (SELECT indexado por
    to_path + 1 leitura). Qualquer falha vira None (nunca quebra o hook)."""
    import os
    import sqlite3
    try:
        db_path = os.path.join(brain_root, "_graph", "brain.db")
        if not os.path.exists(db_path):
            return None
        rel = os.path.relpath(os.path.abspath(file_path),
                              os.path.abspath(brain_root)).replace("\\", "/")
    except Exception:
        return None
    expected: dict = {}   # slug -> set(from_path)
    try:
        con = sqlite3.connect(f"file:{db_path}?mode=ro", uri=True, timeout=2.0)
    except Exception:
        return None
    try:
        cur = con.cursor()
        cur.execute(
            "SELECT DISTINCT target_section, from_path FROM edges "
            "WHERE to_path=? AND target_section IS NOT NULL AND status='valid'",
            (rel,))
        for ts, frm in cur.fetchall():
            slug = (ts or "").lstrip("#")
            if slug:
                expected.setdefault(slug, set()).add(frm)
    except Exception:
        return None
    finally:
        con.close()
    if not expected:
        return None
    try:
        with open(file_path, encoding="utf-8", errors="replace") as f:
            current = _ripple_heading_slugs(f.read())
    except OSError:
        return None
    drifted = sorted(s for s in expected if s not in current)
    if not drifted:
        return None
    lines = []
    for slug in drifted:
        n = len(expected[slug])
        best = None
        for cand in current:
            sim = _ripple_similarity(slug, cand)
            if sim >= 0.80 and (best is None or sim > best[1]):
                best = (cand, sim)
        if best:
            lines.append(f"  - #{slug} (esperado por {n} edge(s) de entrada) "
                         f"-> candidato: #{best[0]}")
        else:
            lines.append(f"  - #{slug} (esperado por {n} edge(s) de entrada) "
                         f"-> sem heading similar; preserve o slug ou re-aponte")
    return (
        "[dimmy-dev | rename-ripple] Esta edição alterou heading(s) que são "
        "CONTRATO PUBLICADO (têm edge de entrada) e cujo #slug deixou de "
        "resolver — SECTION-ANCHOR DRIFT:\n" + "\n".join(lines)
        + "\n\nRipple: preserve o slug OU reescreva os `target_section` / "
        "`pointed_from_anchors` / `anchor_refs` de entrada para o novo slug; "
        "depois `/brain-map rebuild` + `/brain-map auto-fix` reconciliam."
    )


def handle_post_tool_use(payload: dict, session_id: str) -> int:
    tool_input = payload.get("tool_input") or {}
    file_path = tool_input.get("file_path")

    # v1.20.0+: _strategic/ handling (precede core/ check; paths sao disjuntos — sibling de core/)
    strategic_note = handle_strategic_artifact(file_path)
    if strategic_note:
        emit({
            "hookSpecificOutput": {
                "hookEventName": "PostToolUse",
                "additionalContext": strategic_note,
            }
        })
        return 0

    # v1.8.0+: core/ handling (precede Brain check, paths sao disjuntos)
    core_note = handle_core_artifact(file_path)
    if core_note:
        emit({
            "hookSpecificOutput": {
                "hookEventName": "PostToolUse",
                "additionalContext": core_note,
            }
        })
        return 0

    eligible, custom_root = is_brain_artifact(file_path)
    if not eligible:
        return 0

    brain_root = custom_root or derive_brain_root_from_path(file_path)
    track = resolve_active_track(brain_root) if brain_root else None

    state = load_state(session_id)
    paths = state.setdefault("paths", {})
    if track and not state.get("_track"):
        state["_track"] = track
    elif track and state.get("_track") and state["_track"] != track:
        # Track mudou no meio da sessao (ex.: /track switch). Atualiza para a corrente.
        state["_track"] = track
    now = now_ts()

    custom_layout_warning: str | None = None
    if custom_root is not None and not state.get("_warned_custom_layout"):
        state["_warned_custom_layout"] = True
        custom_layout_warning = build_custom_layout_warning(custom_root)

    heartbeat_warning: str | None = None
    if brain_root:
        heartbeat_warning = update_heartbeat_for_session(
            brain_root=brain_root,
            session_id=session_id,
            last_action="edit",
            agent_or_skill="hook:brain_reverse_link",
            state=state,
        )

    # v1.67.0: rename-ripple write-time — heading-contrato que deixou de resolver.
    section_ripple_warning: str | None = None
    if brain_root:
        try:
            section_ripple_warning = detect_section_ripple(brain_root, file_path)
        except Exception:
            section_ripple_warning = None

    # v1.74.0 — INSTRUMENTO de P17 no ponto de escrita.
    #
    # O P17 cobra um limite em TOKENS de um ator que nao tem ferramenta de
    # contagem: um agente dispoe de Read/Glob/Grep, e nenhum deles conta bytes.
    # Cobrar uma medicao de quem nao tem instrumento nao produz medicao — produz
    # estimativa, e estimativa de tamanho de texto por leitura erra em ordem de
    # grandeza, nos DOIS sentidos (ruido, nao vies: nao ha constante que a
    # calibre). O hook, que ja roda em toda escrita, tem `os.stat`. Entao ele
    # mede e DEVOLVE o numero, em vez de pedir que o agente o adivinhe.
    size_warning: str | None = None
    try:
        size_warning = build_p17_size_warning(file_path)
    except Exception:
        size_warning = None

    entry = paths.get(file_path)

    def _compose(instruction: str) -> str:
        prefix_parts: list[str] = []
        if heartbeat_warning:
            prefix_parts.append(heartbeat_warning)
        if custom_layout_warning:
            prefix_parts.append(custom_layout_warning)
        if section_ripple_warning:
            prefix_parts.append(section_ripple_warning)
        if size_warning:
            prefix_parts.append(size_warning)
        if prefix_parts:
            return "\n\n".join(prefix_parts) + "\n\n" + instruction
        return instruction

    if entry is None:
        # Path novo — registrar e emitir instrucao isolada.
        paths[file_path] = {
            "first_seen": now,
            "last_seen": now,
            "emitted": True,
        }
        save_state(session_id, state)

        instruction = build_consolidated_instruction([file_path], reason="post-edit", track=track)
        emit({
            "hookSpecificOutput": {
                "hookEventName": "PostToolUse",
                "additionalContext": _compose(instruction),
            }
        })
        return 0

    # Path conhecido. Atualizar last_seen.
    entry["last_seen"] = now

    # Dentro da janela de debounce e ja emitido — silenciar (mas emitir warnings de heartbeat/custom-layout se for o caso).
    if entry.get("emitted") and (now - entry.get("first_seen", now)) <= DEBOUNCE_WINDOW_SECONDS:
        save_state(session_id, state)
        warnings: list[str] = []
        if heartbeat_warning:
            warnings.append(heartbeat_warning)
        if custom_layout_warning:
            warnings.append(custom_layout_warning)
        if section_ripple_warning:
            warnings.append(section_ripple_warning)
        if size_warning:
            warnings.append(size_warning)
        if warnings:
            emit({
                "hookSpecificOutput": {
                    "hookEventName": "PostToolUse",
                    "additionalContext": "\n\n".join(warnings),
                }
            })
        return 0

    # Fora da janela: re-emite cobrindo apenas este path (lembra ao assistente).
    entry["first_seen"] = now
    entry["emitted"] = True

    # Early-flush: se o batch agregou muitos paths, consolidar tudo agora.
    distinct_paths = list(paths.keys())
    if len(distinct_paths) >= BATCH_THRESHOLD:
        for p in distinct_paths:
            paths[p]["emitted"] = True
            paths[p]["first_seen"] = now
        save_state(session_id, state)
        instruction = build_consolidated_instruction(distinct_paths, reason="batch-threshold", track=track)
        emit({
            "hookSpecificOutput": {
                "hookEventName": "PostToolUse",
                "additionalContext": _compose(instruction),
            }
        })
        return 0

    save_state(session_id, state)
    instruction = build_consolidated_instruction([file_path], reason="re-edit-after-debounce", track=track)
    emit({
        "hookSpecificOutput": {
            "hookEventName": "PostToolUse",
            "additionalContext": _compose(instruction),
        }
    })
    return 0


def handle_session_end(session_id: str, adapter_reemit: bool = False) -> int:
    """Flush consolidado do reverse-link no encerramento.

    Dois consumidores, com contratos de saida DIFERENTES:

    1. **Claude Code direto** (`hooks.json` registra este hook em SessionEnd):
       o evento NAO aceita `hookSpecificOutput` e, ainda que aceitasse, nao ha
       assistente vivo para ler o `additionalContext` — a instrucao ja era
       perdida. Emitir o envelope so produzia rejeicao de schema no chat. Desde
       a v1.72.0 nao emitimos nada aqui: o gap continua coberto pela instrucao
       IMEDIATA de cada path novo no PostToolUse e pelo alerta de drift do Stop.
    2. **Adapters Codex/Antigravity** (`adapter_reemit=True`): eles invocam
       este hook com `hook_event_name='SessionEnd'` dentro do Stop DELES (fim
       de TURNO, com assistente vivo), colhem o `additionalContext` do stdout e
       re-envelopam sob o evento do proprio host. Esse stdout e wire-format
       interno adapter<->hook e nunca chega ao validador — por isso a emissao
       permanece, condicionada ao marcador.

    Os efeitos colaterais (finalizacao do heartbeat e limpeza de estado) rodam
    nos DOIS casos: eles nao dependem da emissao.
    """
    state = load_state(session_id)
    paths_map = state.get("paths") or {}

    distinct_paths = sorted(paths_map.keys()) if paths_map else []
    track = state.get("_track")
    resolved_brain_root: str | None = None
    if distinct_paths:
        if not track:
            # Tentar resolver pela primeira vez no flush (pode ter sido editado sem brain_root resolvido em PostToolUse).
            for p in distinct_paths:
                brain_root = derive_brain_root_from_path(p) or find_brain_root_via_metadata(p)
                if brain_root:
                    resolved_brain_root = resolved_brain_root or brain_root
                    track = resolve_active_track(brain_root)
                    if track:
                        break
        else:
            for p in distinct_paths:
                resolved_brain_root = derive_brain_root_from_path(p) or find_brain_root_via_metadata(p)
                if resolved_brain_root:
                    break

    if resolved_brain_root:
        try:
            finalize_heartbeat_session_end(resolved_brain_root, session_id, state)
        except Exception:
            pass

    if not paths_map:
        clear_state(session_id)
        return 0

    instruction = build_consolidated_instruction(distinct_paths, reason="session-end-flush", track=track)
    if adapter_reemit:
        # Wire-format INTERNO adapter<->hook: o adapter le este stdout e
        # re-envelopa sob um evento legal do host dele. Nao passa pelo
        # validador do Claude Code.
        emit({
            "hookSpecificOutput": {
                "hookEventName": "SessionEnd",
                "additionalContext": instruction,
            }
        })
    # Invocacao DIRETA (Claude Code SessionEnd): nenhum `hookSpecificOutput` —
    # o evento esta fora do union do host e nao ha assistente para ler.
    clear_state(session_id)
    return 0


def main() -> int:
    raw = sys.stdin.read()
    if not raw.strip():
        return 0

    try:
        payload = json.loads(raw)
    except json.JSONDecodeError:
        return 0

    session_id = payload.get("session_id") or os.environ.get("CLAUDE_SESSION_ID") or f"pid-{os.getppid()}"
    event_name = payload.get("hook_event_name") or ""

    if event_name == "SessionEnd":
        # `adapter_reemit` e posto pelos adapters Codex/Antigravity, que
        # re-envelopam a saida sob o evento do proprio host (ver docstring de
        # handle_session_end). Ausente = invocacao direta do Claude Code.
        return handle_session_end(
            session_id, adapter_reemit=bool(payload.get("adapter_reemit")))

    # Default: PostToolUse (compatibilidade com chamada sem hook_event_name).
    return handle_post_tool_use(payload, session_id)


# ---------------------------------------------------------------------------
# Self-test (--self-test) — contrato de ENVELOPE dos emitidos.
#
# Existe porque a violacao do contrato e SILENCIOSA do lado do hook (ele sai com
# exit 0 mesmo emitindo um envelope que o host rejeita inteiro); a falha so
# aparece no validador do host, ja no chat do operador.
# ---------------------------------------------------------------------------

# Eventos que aceitam `hookSpecificOutput` (union discriminado por evento).
# Espelho do enum do host — SessionEnd/SessionStart NAO constam.
HOOKSPECIFIC_EVENTS = frozenset({
    "PreToolUse", "UserPromptSubmit", "PostToolUse", "PostToolBatch",
    "Stop", "SubagentStop",
})


def _assert_envelope(raw_stdout: str, expected_event: str, ctx: str) -> None:
    """stdout vazio e legal (no-op); havendo envelope, o discriminante e exigido."""
    if not (raw_stdout or "").strip():
        return
    obj = json.loads(raw_stdout)
    hso = obj.get("hookSpecificOutput")
    assert isinstance(hso, dict), f"{ctx}: hookSpecificOutput ausente/invalido"
    evt = hso.get("hookEventName")
    assert evt, (f"{ctx}: hookEventName AUSENTE — o host rejeita a saida "
                 f"INTEIRA e descarta o additionalContext")
    assert evt in HOOKSPECIFIC_EVENTS, \
        f"{ctx}: hookEventName={evt!r} fora do enum de eventos do host"
    assert evt == expected_event, \
        f"{ctx}: hookEventName={evt!r}, esperado {expected_event!r}"


def _self_test() -> int:
    import shutil
    import subprocess

    root = tempfile.mkdtemp(prefix="dimmy-revlink-selftest-")
    sessions: list[str] = []
    failures: list[str] = []

    def run(payload: dict) -> str:
        if payload.get("session_id"):
            sessions.append(payload["session_id"])
        p = subprocess.run(
            [sys.executable, os.path.abspath(__file__)],
            input=json.dumps(payload), capture_output=True, text=True)
        return p.stdout

    def check(name: str, fn) -> None:
        try:
            fn()
            print(f"  ok   {name}")
        except AssertionError as e:
            failures.append(f"{name}: {e}")
            print(f"  FAIL {name}: {e}")

    try:
        brain = os.path.join(root, "proj", "x-brain")
        os.makedirs(os.path.join(brain, "modeling", "wave-2"))
        with open(os.path.join(brain, "metadata.yaml"), "w",
                  encoding="utf-8") as f:
            f.write("project_slug: x\n"
                    "active_track:\n  type: trunk\n  branch_slug: null\n")
        artifact = os.path.join(brain, "modeling", "wave-2", "lens-01-domain.md")
        with open(artifact, "w", encoding="utf-8") as f:
            f.write("---\nid: lens-01-domain\n---\n\n# Lente 01\n")

        sid = f"selftest-{os.path.basename(root)}"

        def seed(session: str) -> str:
            return run({"session_id": session,
                        "hook_event_name": "PostToolUse",
                        "tool_input": {"file_path": artifact}})

        # (a) PostToolUse sobre artefato do Brain -> envelope com discriminante
        def a():
            out = seed(sid + "-a")
            assert out.strip(), "(a) esperava instrucao de reverse-link"
            _assert_envelope(out, "PostToolUse", "(a)")
        check("(a) PostToolUse emite envelope com hookEventName", a)

        # (b) SessionEnd DIRETO -> nenhum hookSpecificOutput (evento fora do
        #     union do host) + estado limpo mesmo assim
        def b():
            seed(sid + "-b")
            out = run({"session_id": sid + "-b",
                       "hook_event_name": "SessionEnd"})
            assert "hookSpecificOutput" not in (out or ""), (
                "(b) SessionEnd direto NAO pode emitir hookSpecificOutput — "
                "o evento esta fora do union do host")
            assert not state_file_for(sid + "-b").exists(), \
                "(b) estado da sessao deveria ter sido limpo"
        check("(b) SessionEnd direto nao emite envelope", b)

        # (c) SessionEnd com adapter_reemit -> wire-format interno preservado
        def c():
            seed(sid + "-c")
            out = run({"session_id": sid + "-c",
                       "hook_event_name": "SessionEnd",
                       "adapter_reemit": True})
            assert out.strip(), \
                "(c) adapters dependem deste flush — nao pode ser vazio"
            obj = json.loads(out)
            hso = obj.get("hookSpecificOutput") or {}
            assert hso.get("additionalContext"), \
                "(c) additionalContext ausente no flush do adapter"
            assert hso.get("hookEventName") == "SessionEnd", \
                "(c) wire-format interno deve carregar o evento de origem"
        check("(c) SessionEnd com adapter_reemit preserva o flush", c)

        # (d) path fora do Brain -> no-op
        def d():
            outside = os.path.join(root, "fora.md")
            with open(outside, "w", encoding="utf-8") as f:
                f.write("# fora do Brain\n")
            out = run({"session_id": sid + "-d",
                       "hook_event_name": "PostToolUse",
                       "tool_input": {"file_path": outside}})
            assert not out.strip(), "(d) path fora do Brain deveria ser no-op"
        check("(d) path fora do Brain e no-op", d)

        # (e) v1.74.0 — GUARD DE PLUGIN no fallback custom-layout. Uma arvore
        #     com `.claude-plugin/plugin.json` ancestral E um `metadata.yaml`
        #     com project_slug (que e exatamente o layout de
        #     `templates/brain/` do proprio plugin) NAO e Brain de projeto.
        def e():
            plug = os.path.join(root, "fake-plugin")
            os.makedirs(os.path.join(plug, ".claude-plugin"))
            os.makedirs(os.path.join(plug, "templates", "brain"))
            with open(os.path.join(plug, ".claude-plugin", "plugin.json"), "w",
                      encoding="utf-8") as f:
                f.write('{"name": "fake", "version": "0.0.0"}')
            tmpl_meta = os.path.join(plug, "templates", "brain", "metadata.yaml")
            with open(tmpl_meta, "w", encoding="utf-8") as f:
                f.write("project_slug: {project-slug}\n")
            tmpl = os.path.join(plug, "templates", "brain", "lens-output.md")
            with open(tmpl, "w", encoding="utf-8") as f:
                f.write("---\nid: template\n---\n\n# Template\n")
            out = run({"session_id": sid + "-e",
                       "hook_event_name": "PostToolUse",
                       "tool_input": {"file_path": tmpl}})
            assert not out.strip(), (
                "(e) template DENTRO da arvore de um plugin foi tratado como "
                "Brain de projeto — guard de plugin ausente no fallback")
        check("(e) guard de plugin cobre o fallback custom-layout", e)

        # (f) v1.74.0 — INSTRUMENTO P17: o hook mede o arquivo e devolve o
        #     numero quando ele cruza o limiar. Contraprova: arquivo pequeno
        #     nao carrega o aviso (o silencio e o caso comum).
        def f_():
            big = os.path.join(brain, "modeling", "wave-2", "lens-99-big.md")
            with open(big, "w", encoding="utf-8") as fh:
                fh.write("---\nid: lens-99-big\n---\n\n")
                fh.write("linha de substrato para exceder o limiar P17.\n"
                         * 3000)
            assert os.stat(big).st_size >= P17_WARN_BYTES, "fixture pequena demais"
            out = run({"session_id": sid + "-f",
                       "hook_event_name": "PostToolUse",
                       "tool_input": {"file_path": big}})
            assert "p17-size" in out, "(f) aviso de tamanho nao emitido"
            assert str(os.stat(big).st_size) in out, \
                "(f) o aviso precisa carregar o numero MEDIDO"
            out2 = run({"session_id": sid + "-f2",
                        "hook_event_name": "PostToolUse",
                        "tool_input": {"file_path": artifact}})
            assert "p17-size" not in out2, \
                "(f) arquivo pequeno nao pode disparar aviso de tamanho"
        check("(f) instrumento P17 mede e devolve o numero", f_)

    finally:
        shutil.rmtree(root, ignore_errors=True)
        for s in set(sessions):
            try:
                state_file_for(s).unlink()
            except OSError:
                pass

    if failures:
        print(f"\nself-test: {len(failures)} FALHA(S)")
        return 1
    print("\nself-test: OK")
    return 0


if __name__ == "__main__":
    if "--self-test" in sys.argv:
        sys.exit(_self_test())
    sys.exit(main())
