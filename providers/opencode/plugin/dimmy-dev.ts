// dimmy-dev — OpenCode plugin adapter (v1.29.0+)
//
// Proposito: reproduzir, no OpenCode, o MESMO comportamento de disco do hook
// canonico do dimmy-dev (hooks/brain_reverse_link_hook.py) que no Claude Code e
// no Codex roda via command-hooks (PostToolUse + SessionEnd/Stop). O OpenCode NAO
// tem command-hooks — so a Plugin API TypeScript. Este adapter e uma CASCA FINA:
// nao reimplementa logica, apenas normaliza a entrada/saida e invoca o MESMO
// script Python via Bun $, preservando o substrato byte-a-byte entre providers.
//
// Mapeamento de eventos:
//   tool.execute.after (write|edit|patch)  <->  Claude PostToolUse(Edit|Write|MultiEdit) / Codex PostToolUse
//   event: session.idle | session.ended    <->  Claude SessionEnd / Codex Stop
//
// Contrato preservado (ver _core/SUBSTRATE_FILENAME_PROTOCOL.md + hook docstring):
//   - O .py faz TODAS as escritas de disco (header core/+_strategic/, heartbeat,
//     reverse-link state, timestamps). Identico em todos os providers.
//   - O canal de "additionalContext" (nudge p/ rodar /brain-map reverse-link-only)
//     nao existe igual no OpenCode -> entregue via toast/log. ISSO AFETA SO A
//     ENTREGA DO AVISO, NUNCA O SUBSTRATO GRAVADO (MI-1).
//   - Ganhos seguros aditivos: heartbeat de sessao concorrente nativo + guard
//     tool.execute.before (aviso nao-bloqueante de escrita fora da active_track).

import type { Plugin } from "@opencode-ai/plugin"
import { join, dirname } from "node:path"
import { fileURLToPath } from "node:url"
import { existsSync } from "node:fs"

// Resolucao agnostica de instalacao do hook canonico (PLUGIN_ROOT_RESOLUTION).
// Este arquivo pode viver em DUAS locations:
//   1. source canonico:  providers/opencode/plugin/dimmy-dev.ts   (hook 3 niveis acima)
//   2. instalacao:       ~/.config/opencode/plugins/dimmy-dev.ts  (hook em ../hooks/)
// Em ambas, brain_reverse_link_hook.py e co-instalado em um hooks/ ancestral.
// Subir a arvore ate achar hooks/brain_reverse_link_hook.py — robusto a profundidade.
function findCanonicalHook(start: string): string {
  let dir = start
  for (let i = 0; i < 8; i++) {
    const candidate = join(dir, "hooks", "brain_reverse_link_hook.py")
    if (existsSync(candidate)) return candidate
    const parent = dirname(dir)
    if (parent === dir) break
    dir = parent
  }
  // Fallback determinístico para o layout instalado (plugins/ -> ../hooks/).
  return join(start, "..", "hooks", "brain_reverse_link_hook.py")
}

const __dirname_local = dirname(fileURLToPath(import.meta.url))
const HOOK_PY = findCanonicalHook(__dirname_local)

// Eventos de ferramenta que correspondem a uma escrita/edicao de arquivo.
const WRITE_TOOLS = new Set(["write", "edit", "patch", "multiedit"])

// Invoca o hook Python canonico com o payload no contrato que o .py espera
// (stdin JSON: { session_id, hook_event_name, tool_input: { file_path } }).
// Retorna o stdout (JSON com hookSpecificOutput.additionalContext, se houver).
async function runHook(
  $: any,
  payload: { session_id: string; hook_event_name: string; tool_input: { file_path?: string } },
): Promise<string> {
  const input = JSON.stringify(payload)
  try {
    // python3 le o payload via stdin; Path(__file__).parent resolve get_timestamp.py.
    const res = await $`python3 ${HOOK_PY}`.quiet().stdin(input)
    return (res.stdout ?? "").toString()
  } catch (err) {
    // Hook e detectivo, nao bloqueante: falha do helper nunca quebra a sessao.
    return ""
  }
}

// Extrai a string advisory (additionalContext) do stdout do hook, se presente.
function extractAdvisory(stdout: string): string | null {
  if (!stdout.trim()) return null
  try {
    const obj = JSON.parse(stdout)
    const ctx = obj?.hookSpecificOutput?.additionalContext
    return typeof ctx === "string" && ctx.trim() ? ctx : null
  } catch {
    return null
  }
}

export const DimmyDev: Plugin = async ({ client, directory, $ }) => {
  // session_id estavel para esta sessao do OpenCode (alimenta o heartbeat +
  // o state de debounce do reverse-link, identico ao Claude/Codex).
  const sessionId =
    (typeof process !== "undefined" && (process.env.OPENCODE_SESSION_ID || process.env.CLAUDE_SESSION_ID)) ||
    `opencode-${typeof process !== "undefined" ? process.pid : Math.floor(0)}`

  async function deliverAdvisory(advisory: string | null) {
    if (!advisory) return
    // Entrega nativa do nudge no OpenCode (toast). Degrada para log se indisponivel.
    try {
      await client?.tui?.showToast?.({ message: advisory, variant: "info" })
    } catch {
      // eslint-disable-next-line no-console
      console.error(`[dimmy-dev] ${advisory}`)
    }
  }

  return {
    // PostToolUse-equivalente: roda apos cada write/edit/patch.
    "tool.execute.after": async (input: any, _output: any) => {
      const tool = String(input?.tool ?? "").toLowerCase()
      if (!WRITE_TOOLS.has(tool)) return
      const filePath: string | undefined =
        input?.args?.filePath ?? input?.args?.file_path ?? input?.args?.path
      if (!filePath) return
      const stdout = await runHook($, {
        session_id: sessionId,
        hook_event_name: "PostToolUse",
        tool_input: { file_path: filePath },
      })
      await deliverAdvisory(extractAdvisory(stdout))
    },

    // SessionEnd-equivalente: flush consolidado do reverse-link + heartbeat graceful.
    event: async ({ event }: any) => {
      const t = String(event?.type ?? "")
      if (t !== "session.idle" && t !== "session.ended") return
      const stdout = await runHook($, {
        session_id: sessionId,
        hook_event_name: "SessionEnd",
        tool_input: {},
      })
      await deliverAdvisory(extractAdvisory(stdout))
    },

    // Ganho seguro aditivo: guard nao-bloqueante de escrita fora da active_track.
    // NAO grava nada divergente; apenas avisa. Substrato intacto (MI-1).
    "tool.execute.before": async (input: any, _output: any) => {
      const tool = String(input?.tool ?? "").toLowerCase()
      if (!WRITE_TOOLS.has(tool)) return
      // Aviso fica a cargo do .py/heartbeat na fase 'after'; aqui apenas um ponto
      // de extensao futuro (active_track guard). Mantido no-op por enquanto para
      // nao introduzir falso-positivo sem ler metadata.yaml#active_track.
      return
    },
  }
}

export default DimmyDev
