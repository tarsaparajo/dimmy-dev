#!/usr/bin/env python3
"""render_init.py — render deterministico dos arquivos de inicializacao de projeto (v1.40.0+).

Fonte da verdade: templates/ do plugin (brain/, project-root-claude-md.md, core-folder-readme.md,
project-root.gitignore) + DDL de schemas/_graph/sqlite-schema.md (brain.db vazio).
Runtime: Python 3 stdlib apenas (zero dependencia externa; sem PyYAML — blocos YAML por emissor
de forma fixa; sem render engine — substituicao literal de placeholders `{chave}` por template).
Invocado por: agents/transversal/project-init.md (skill /init), passo 1.9.
Modos:
  render --input <payload.json|-> --project-root <dir> [--apply]   # dry-run por default (manifest)
  check  --input <payload.json|-> --project-root <dir>             # byte-compare; exit 0 ok / 2 divergente

Contrato:
- IDEMPOTENTE E NAO-DESTRUTIVO: arquivo existente NUNCA e sobrescrito. `render --apply`
  complementa apenas o que falta; arquivo existente divergente vira FINDING (operador decide).
- Dois dialetos de placeholder coexistem por razoes historicas dos templates:
  kebab (`{project-slug}`, `{git-author-name}`, `{ISO-8601}`) na familia templates/brain/;
  snake (`{author_name}`, `{created_at_date}`) em templates/project-root-claude-md.md.
  Cada template tem sua tabela de substituicao explicita — o sweep pos-render guarda omissoes.
- Blocos estruturais do metadata (`product_locales`, `applications`): substituidos por emissor
  de forma fixa quando capturados; REMOVIDOS integralmente quando adiados (null no payload) —
  preserva o comportamento canonico de bloqueio downstream (briefing-radar / lentes Grupo B/C).
- Substrato universal AGENTS.md + CLAUDE.md: INV-1..6 de _core/SUBSTRATE_FILENAME_PROTOCOL.md.
  `substrate_filename_mode: auto` sonda suporte a symlink no project-root e resolve
  symlink|copy; copy-mode grava CLAUDE.md real com a linha-marcador canonica (INV-6).
- brain.db vazio: DDL extraida dos blocos ```sql de schemas/_graph/sqlite-schema.md via sqlite3
  stdlib. Falha de criacao e WARN nao-fatal (o /brain-map rebuild cria do zero — invariante:
  o .db existe APOS a init, seja por este script, seja pelo rebuild).
- Auto-verificacao pos-render: sweep de placeholders sobreviventes (ignorando comentarios),
  checagem de symlink/marker, asserts estruturais do metadata. Exit != 0 em falha.

Payload JSON (schema: schemas/project/init-payload-schema.md):
{
  "project_slug": "meu-saas",                # obrigatorio, kebab-case
  "project_name": "Meu SaaS",                # obrigatorio
  "description": "descricao curta",          # obrigatorio (vai para o AGENTS.md raiz)
  "git_author": {"name": "...", "email": "..."},   # obrigatorio
  "repositories": {"project": "https://..."},      # project pode ser null
  "product_locales": {                        # null = adiado (bloco removido do metadata)
    "primary": "pt-BR", "supported": ["pt-BR"], "expansion_strategy": "i18n_via_branches"
  },
  "applications": {                           # null = adiado (bloco removido do metadata)
    "backend":  {"services": [{"id": "monolith", "name": "Backend", "responsibilities": ["..."]}]},
    "frontend": {"clients":  [{"id": "web", "name": "Web Client", "platforms": ["browser"], "responsibilities": ["..."]}]},
    "services": {"workers": []}
  },
  "timestamp": "2026-07-11T00:00:00+00:00",  # opcional — default: agora (UTC, segundos)
  "plugin_version": "1.40.0",                # opcional — default: arquivo VERSION do plugin
  "substrate_filename_mode": "auto"          # auto | symlink | copy
}

Exit codes: 0 ok | 2 uso/payload invalido | 3 divergencia no check | 4 falha de verificacao pos-render.
"""
import json
import os
import re
import sqlite3
import sys
from datetime import datetime, timezone

ROOT = os.environ.get("DIMMY_ROOT") or os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
TPL = os.path.join(ROOT, "templates")

# Locales RTL conhecidos (subtag primaria BCP-47) — para a linha "RTL locales" do AGENTS.md raiz.
RTL_PRIMARY = {"ar", "he", "fa", "ur", "ps", "sd", "yi", "dv", "ckb", "ug"}

SLUG_RE = re.compile(r"^[a-z][a-z0-9-]*$")
BCP47_RE = re.compile(r"^[a-z]{2,3}(-[A-Z]{2})?$")
PLACEHOLDER_RE = re.compile(r"\{[A-Za-z0-9_-]+\}")
COPY_MARKER = ("<!-- GENERATED-COPY-OF: AGENTS.md — substrate_filename_mode=copy. "
               "NAO editar; edite AGENTS.md (_core/SUBSTRATE_FILENAME_PROTOCOL.md INV-6). -->")

def sweep_whitelist_for(path):
    """Tokens de placeholder tolerados pos-render (documentacao interna do arquivo).
    Retorno None = pular o arquivo inteiro; set = tokens tolerados; sufixo mais longo vence."""
    if path.endswith("core/README.md"):
        return None  # arquivo inteiro e documentacao de convencao ({tema} etc.)
    if path.endswith("AGENTS.md"):
        return {"tema"}  # prosa de convencao no mapa raiz (`core/{tema}/`)
    return set()


def die(msg, code=2):
    print(f"[render_init] ERRO: {msg}", file=sys.stderr)
    sys.exit(code)


def now_iso():
    return datetime.now(timezone.utc).isoformat(timespec="seconds")


def read_plugin_version():
    p = os.path.join(ROOT, "VERSION")
    if os.path.isfile(p):
        v = open(p, encoding="utf-8").read().strip()
        if v:
            return v
    pj = os.path.join(ROOT, ".claude-plugin", "plugin.json")
    if os.path.isfile(pj):
        try:
            return json.load(open(pj, encoding="utf-8")).get("version", "0.0.0")
        except Exception:
            pass
    return "0.0.0"


def load_payload(spec):
    raw = sys.stdin.read() if spec == "-" else None
    if raw is None:
        if not os.path.isfile(spec):
            die(f"payload nao encontrado: {spec}")
        raw = open(spec, encoding="utf-8").read()
    try:
        p = json.loads(raw)
    except json.JSONDecodeError as e:
        die(f"payload JSON invalido: {e}")
    # -- validacao minima (espelha as regras de captura do project-init) --
    for k in ("project_slug", "project_name", "description", "git_author"):
        if not p.get(k):
            die(f"payload sem campo obrigatorio: {k}")
    if not SLUG_RE.match(p["project_slug"]):
        die(f"project_slug nao e kebab-case: {p['project_slug']}")
    ga = p["git_author"]
    if not ga.get("name") or not ga.get("email"):
        die("git_author.name e git_author.email sao obrigatorios")
    pl = p.get("product_locales")
    if pl is not None:
        if not pl.get("primary") or not BCP47_RE.match(pl["primary"]):
            die(f"product_locales.primary invalido (BCP-47): {pl.get('primary')}")
        supported = list(pl.get("supported") or [])
        if pl["primary"] not in supported:
            supported.insert(0, pl["primary"])
        pl["supported"] = supported
        if pl.get("expansion_strategy") not in ("i18n_via_branches", "i18n_in_trunk"):
            pl["expansion_strategy"] = "i18n_via_branches"
    ap = p.get("applications")
    if ap is not None:
        services = (ap.get("backend") or {}).get("services") or []
        if not services:
            die("applications.backend.services nao pode ser vazio (use [{id: monolith}])")
        for layer, key in (("backend", "services"), ("frontend", "clients")):
            for item in (ap.get(layer) or {}).get(key) or []:
                if not SLUG_RE.match(item.get("id", "")):
                    die(f"applications.{layer}.{key}[].id nao e kebab-case: {item.get('id')}")
    p.setdefault("repositories", {"project": None})
    p["timestamp"] = p.get("timestamp") or now_iso()
    p["plugin_version"] = p.get("plugin_version") or read_plugin_version()
    p.setdefault("substrate_filename_mode", "auto")
    return p


def read_template(rel):
    path = os.path.join(TPL, rel)
    if not os.path.isfile(path):
        die(f"template ausente no plugin: templates/{rel}")
    return open(path, encoding="utf-8").read()


def substitute(text, mapping, template_name):
    for key, val in mapping.items():
        text = text.replace("{" + key + "}", str(val))
    return text


# ---------------------------------------------------------------- YAML emitters (forma fixa)

def emit_product_locales(pl):
    lines = ["product_locales:", f'  primary: "{pl["primary"]}"', "  supported:"]
    lines += [f'    - "{loc}"' for loc in pl["supported"]]
    lines.append(f"  expansion_strategy: {pl['expansion_strategy']}  # i18n_via_branches | i18n_in_trunk")
    return "\n".join(lines)


def _emit_items(items, fields, indent="      "):
    out = []
    for it in items:
        out.append(f'{indent}- id: "{it["id"]}"')
        if "name" in fields:
            out.append(f'{indent}  name: "{it.get("name", it["id"])}"')
        if "platforms" in fields:
            plats = ", ".join(f'"{x}"' for x in (it.get("platforms") or []))
            out.append(f"{indent}  platforms: [{plats}]")
        out.append(f"{indent}  responsibilities:")
        for r in (it.get("responsibilities") or ["{a definir}"]):
            out.append(f'{indent}    - "{r}"')
    return out


def emit_applications(ap):
    lines = ["applications:", "  backend:", "    services:"]
    lines += _emit_items(ap["backend"]["services"], ("name",))
    clients = (ap.get("frontend") or {}).get("clients") or []
    lines.append("  frontend:")
    if clients:
        lines.append("    clients:")
        lines += _emit_items(clients, ("name", "platforms"))
    else:
        lines.append("    clients: []")
    workers = (ap.get("services") or {}).get("workers") or []
    lines.append("  services:")
    if workers:
        lines.append("    workers:")
        lines += _emit_items(workers, ("name",))
    else:
        lines.append("    workers: []")
    return "\n".join(lines)


def replace_yaml_block(text, block_key, replacement):
    """Substitui (ou remove, se replacement=None) o bloco top-level `block_key:` do YAML.

    Bloco = da linha `^{block_key}:` ate a proxima linha nao-vazia em coluna 0.
    Quando replacement=None, remove tambem o banner de comentarios contiguo imediatamente acima
    (a documentacao do bloco nao deve sobrar orfa num metadata sem o bloco).
    """
    lines = text.split("\n")
    start = end = None
    for i, ln in enumerate(lines):
        if ln.startswith(block_key + ":"):
            start = i
            end = len(lines)
            for j in range(i + 1, len(lines)):
                if lines[j] and not lines[j][0] in (" ", "\t"):
                    end = j
                    break
            break
    if start is None:
        die(f"bloco `{block_key}:` nao encontrado no template metadata.yaml")
    if replacement is None:
        # recua sobre o banner de comentarios contiguo
        while start > 0 and lines[start - 1].startswith("#"):
            start -= 1
        # consome no maximo uma linha em branco acima do banner
        if start > 0 and lines[start - 1] == "":
            start -= 1
        return "\n".join(lines[:start] + lines[end:])
    return "\n".join(lines[:start] + replacement.split("\n") + lines[end:])


# ---------------------------------------------------------------- manifest de render

BRANCH_PHASES = ("briefing", "modeling", "gates", "reviews", "sdd", "specs")


def build_dirs(slug):
    b = f"{slug}-brain"
    dirs = [f"{slug}-app", b, f"{b}/briefing", f"{b}/modeling", f"{b}/gates/architecture",
            f"{b}/gates/stack", f"{b}/sdd/deliveries", f"{b}/sdd/plans", f"{b}/sdd/tasks",
            f"{b}/specs", f"{b}/reviews/spec-review", f"{b}/reviews/impl", f"{b}/reviews/evals", f"{b}/reviews/qa", f"{b}/evolution", f"{b}/roadmap",
            f"{b}/operational/logs", f"{b}/_graph/history", "core"]
    dirs += [f"{b}/modeling/wave-{n}" for n in range(9)]
    dirs.append(f"{b}/modeling/phase-2")
    dirs += [f"{b}/{ph}/branches" for ph in BRANCH_PHASES]
    return dirs


def build_gitkeeps(slug):
    b = f"{slug}-brain"
    keeps = [f"{slug}-app/.gitkeep", "core/.gitkeep", f"{b}/_graph/history/.gitkeep"]
    keeps += [f"{b}/{ph}/branches/.gitkeep" for ph in BRANCH_PHASES]
    return keeps


def resolve_substrate_mode(mode, project_root):
    if mode in ("symlink", "copy"):
        return mode
    probe_real = os.path.join(project_root, ".dimmy-symlink-probe-target")
    probe_link = os.path.join(project_root, ".dimmy-symlink-probe-link")
    try:
        os.makedirs(project_root, exist_ok=True)
        open(probe_real, "w").close()
        os.symlink(".dimmy-symlink-probe-target", probe_link)
        ok = os.readlink(probe_link) == ".dimmy-symlink-probe-target"
        return "symlink" if ok else "copy"
    except OSError:
        return "copy"
    finally:
        for pth in (probe_link, probe_real):
            try:
                os.remove(pth)
            except OSError:
                pass


def sqlite_ddl():
    schema_md = os.path.join(ROOT, "schemas", "_graph", "sqlite-schema.md")
    if not os.path.isfile(schema_md):
        return None
    text = open(schema_md, encoding="utf-8").read()
    blocks = re.findall(r"```sql\n(.*?)```", text, re.DOTALL)
    return "\n".join(blocks) if blocks else None


def build_manifest(p, mode):
    """Retorna lista de (path-relativo, conteudo-texto). Symlinks/db tratados a parte."""
    slug = p["project_slug"]
    b = f"{slug}-brain"
    ts = p["timestamp"]
    pv = p["plugin_version"]
    pl = p.get("product_locales")
    repo = p["repositories"].get("project")

    kebab = {
        "project-slug": slug,
        "git-author-name": p["git_author"]["name"],
        "git-author-email": p["git_author"]["email"],
        "plugin-version": pv,
        "ISO-8601": ts,
        "substrate-filename-mode": mode,
    }
    if pl:
        kebab["primary-bcp47"] = pl["primary"]
        kebab["expansion-strategy"] = pl["expansion_strategy"]

    # -- metadata.yaml: substituicao kebab + blocos estruturais --
    meta = read_template("brain/metadata.yaml")
    meta = replace_yaml_block(meta, "product_locales", emit_product_locales(pl) if pl else None)
    ap = p.get("applications")
    meta = replace_yaml_block(meta, "applications", emit_applications(ap) if ap else None)
    meta = substitute(meta, kebab, "brain/metadata.yaml")
    if repo:
        meta = meta.replace("project: null", f'project: "{repo}"', 1)

    # -- AGENTS.md raiz: dialeto snake --
    supported = pl["supported"] if pl else []
    rtl = [loc for loc in supported if loc.split("-")[0].lower() in RTL_PRIMARY]
    snake = {
        "project_name": p["project_name"],
        "slug": slug,
        "plugin_version": pv,
        "author_name": p["git_author"]["name"],
        "author_email": p["git_author"]["email"],
        "created_at_date": ts.split("T")[0],
        "briefing_version": "v0.1.0",
        "project_description": p["description"],
        "repo_root": os.path.basename(os.path.abspath(p["_project_root"])),
        "repo_url_project": repo or "(nao configurado — rode /repo-config --project <url>)",
        "primary_locale": pl["primary"] if pl else "(adiado — preencher product_locales)",
        "supported_locales": ", ".join(supported) if supported else "(adiado)",
        "rtl_locales": ", ".join(rtl) if rtl else "(nenhum)",
        "expansion_strategy": pl["expansion_strategy"] if pl else "(adiado)",
    }
    root_agents = substitute(read_template("project-root-claude-md.md"), snake, "project-root-claude-md.md")

    # -- Brain AGENTS.md (template novo, dialeto kebab) --
    brain_agents = substitute(read_template("brain/brain-agents-md.md"), kebab, "brain/brain-agents-md.md")
    if not pl:
        brain_agents = brain_agents.replace("{primary-bcp47}", "(adiado)")

    # -- briefing + bug-log (templates existentes, dialeto kebab) --
    briefing = substitute(read_template("brain/briefing.md"), kebab, "brain/briefing.md")
    buglog = substitute(read_template("brain/bug-log.md"), kebab, "brain/bug-log.md")
    roadmap = substitute(read_template("brain/roadmap.md"), kebab, "brain/roadmap.md")

    # -- seeds do _graph (templates novos) --
    # v1.71.0: os dois seeds espelham o emissor canonico do grafo
    # (`hooks/brain_rebuild.py#_emit_header_lines` + `#INDEX_CONTRACT_KEYS`) — ver o
    # bloco de contrato no topo de cada template. `verify_graph_seeds()` reafirma o
    # espelhamento a cada render lendo o contrato do proprio motor.
    graph_map = dict(kebab)
    graph_map["run-id"] = f"init-{ts}"
    edges = substitute(read_template("brain/graph-edges.yaml"), graph_map, "brain/graph-edges.yaml")
    index = substitute(read_template("brain/graph-index.yaml"), graph_map, "brain/graph-index.yaml")
    heartbeat = read_template("brain/session-heartbeat.yaml")

    files = [
        (f"{b}/metadata.yaml", meta),
        ("AGENTS.md", root_agents),
        (f"{b}/AGENTS.md", brain_agents),
        (f"{b}/briefing/briefing.md", briefing),
        (f"{b}/evolution/bug-log.md", buglog),
        (f"{b}/roadmap/roadmap.md", roadmap),
        (f"{b}/.gitignore", read_template("brain/.gitignore")),
        (f"{b}/.gitattributes", read_template("brain/.gitattributes")),
        (".gitignore", read_template("project-root.gitignore")),
        # v1.86.0 — os ativos de imagem aprovados sao versionados; a marcacao de
        # binario era afirmada em dois documentos e nao tinha materializador.
        (".gitattributes", read_template("project-root.gitattributes")),
        ("core/README.md", read_template("core-folder-readme.md")),
        (f"{b}/_graph/edges.yaml", edges),
        (f"{b}/_graph/index.yaml", index),
        (f"{b}/_graph/.session-heartbeat.yaml", heartbeat),
    ]
    files += [(k, "") for k in build_gitkeeps(slug)]
    return files


# ---------------------------------------------------------------- verificacao pos-render

def strip_comments(path, text):
    if path.endswith((".yaml", ".yml", ".gitignore", ".gitattributes")):
        lines = []
        for ln in text.split("\n"):
            if ln.lstrip().startswith("#"):
                continue
            # comentario inline YAML: corta a partir de ` #` (suficiente para o sweep)
            lines.append(re.sub(r"\s#.*$", "", ln))
        return "\n".join(lines)
    if path.endswith(".md"):
        return re.sub(r"<!--.*?-->", "", text, flags=re.DOTALL)
    return text


def sweep_placeholders(files):
    findings = []
    for path, content in files:
        wl = sweep_whitelist_for(path)
        if wl is None:
            continue
        hits = PLACEHOLDER_RE.findall(strip_comments(path, content))
        hits = [h for h in hits if h.strip("{}") not in wl]
        if hits:
            findings.append(f"{path}: placeholders sobreviventes {sorted(set(hits))}")
    return findings


INDEX_CONTRACT_RE = re.compile(r"INDEX_CONTRACT_KEYS\s*=\s*\((.*?)\)", re.DOTALL)
SCHEMA_VERSION_RE = re.compile(r'(?m)^SCHEMA_VERSION\s*=\s*"([^"]+)"')
SEED_SCHEMA_VERSION_RE = re.compile(r'(?m)^schema_version\s*:\s*"([^"]+)"')


def engine_index_contract():
    """(chaves_do_contrato, schema_version) lidos de `hooks/brain_rebuild.py` — o
    EMISSOR canonico dos snapshots do grafo (v1.71.0+).

    Leitura por REGEX, nao por `import`: os seeds continuam sendo TEMPLATES
    literais (o `check` permanece um byte-compare deterministico e o /init nao passa
    a depender do motor de 139 KB para renderizar). O que se deriva do contrato e a
    VERIFICACAO, nao o conteudo — assim a divergencia vira falha mecanica em vez de
    comentario que ninguem le. Degrada para `(None, None)` quando o motor esta
    ausente/ilegivel: guarda-corpo nunca vira bloqueio espurio.
    """
    try:
        with open(os.path.join(ROOT, "hooks", "brain_rebuild.py"),
                  encoding="utf-8", errors="replace") as f:
            src = f.read()
    except OSError:
        return (None, None)
    m = INDEX_CONTRACT_RE.search(src)
    keys = None
    if m:
        keys = [k for k in re.findall(r'"([a-z_]+)"', m.group(1))]
        keys = keys or None
    sv = SCHEMA_VERSION_RE.search(src)
    return (keys, sv.group(1) if sv else None)


def verify_graph_seeds(index_text, edges_text):
    """Afirma que os seeds do `_graph/` nascem conformes ao contrato do emissor.

    Retorna `(findings, warnings)`. FINDING (bloqueia o render, exit 4):
      - chave de `INDEX_CONTRACT_KEYS` ausente no corpo do seed do index;
      - `schema_version` ausente em qualquer um dos dois seeds;
      - `schema_version` divergente ENTRE os dois seeds (e o proprio
        `schema_version_mismatch` critical do schema, nascendo no /init).
    WARNING (nao bloqueia): `schema_version` do seed != `SCHEMA_VERSION` do motor —
    estado transitorio legitimo durante um bump de release, mas visivel.

    Contraparte dos comentarios de referencia cruzada em
    `templates/brain/graph-index.yaml` e `templates/brain/graph-edges.yaml`.
    """
    findings, warnings = [], []
    idx_sv = SEED_SCHEMA_VERSION_RE.search(index_text)
    edg_sv = SEED_SCHEMA_VERSION_RE.search(edges_text)
    if not idx_sv:
        findings.append("templates/brain/graph-index.yaml sem `schema_version` "
                        "(obrigatorio em schemas/_graph/graph-snapshot-schema.md)")
    if not edg_sv:
        findings.append("templates/brain/graph-edges.yaml sem `schema_version` "
                        "(obrigatorio em schemas/_graph/graph-snapshot-schema.md)")
    if idx_sv and edg_sv and idx_sv.group(1) != edg_sv.group(1):
        findings.append(
            f"seeds do _graph com schema_version divergente (index={idx_sv.group(1)} "
            f"vs edges={edg_sv.group(1)}) — schema_version_mismatch por construcao")

    keys, engine_sv = engine_index_contract()
    if keys:
        body = index_text.split("\n---\n")[-1]
        present = set(re.findall(r"(?m)^([a-z_]+)\s*:", body))
        missing = [k for k in keys if k not in present]
        if missing:
            findings.append(
                "templates/brain/graph-index.yaml sem chave(s) do contrato "
                f"{missing} — o emissor `hooks/brain_rebuild.py#INDEX_CONTRACT_KEYS` "
                "as declara; seed e projecao tem que espelhar")
    if engine_sv and idx_sv and engine_sv != idx_sv.group(1):
        warnings.append(
            f"seeds do _graph em schema_version {idx_sv.group(1)} enquanto "
            f"hooks/brain_rebuild.py#SCHEMA_VERSION esta em {engine_sv} — "
            "alinhar antes de fechar a release")
    return findings, warnings


def verify_metadata(meta_text, p):
    findings = []
    for needle in ("active_track:", "type: trunk", "tracks:", "current_phase: briefing",
                   f'plugin_version: "{p["plugin_version"]}"'):
        if needle not in meta_text:
            findings.append(f"metadata.yaml sem `{needle}`")
    has_pl = re.search(r"^product_locales:", meta_text, re.M) is not None
    has_ap = re.search(r"^applications:", meta_text, re.M) is not None
    if p.get("product_locales") and not has_pl:
        findings.append("metadata.yaml deveria conter product_locales (capturado no payload)")
    if not p.get("product_locales") and has_pl:
        findings.append("metadata.yaml contem product_locales apesar de adiado")
    if p.get("applications") and not has_ap:
        findings.append("metadata.yaml deveria conter applications (capturado no payload)")
    if not p.get("applications") and has_ap:
        findings.append("metadata.yaml contem applications apesar de adiado")
    return findings


def ensure_symlink(dirpath, mode, agents_content):
    """INV-3 de _core/SUBSTRATE_FILENAME_PROTOCOL.md (implementacao canonica em script)."""
    link = os.path.join(dirpath, "CLAUDE.md")
    if mode == "copy":
        desired = COPY_MARKER + "\n" + agents_content
        if os.path.isfile(link) and not os.path.islink(link):
            current = open(link, encoding="utf-8").read()
            if not current.startswith(COPY_MARKER):
                return f"{link}: CLAUDE.md real pre-existente sem marker — rode /migrate-project"
        open(link, "w", encoding="utf-8").write(desired)
        return None
    if os.path.islink(link):
        if os.readlink(link) != "AGENTS.md":
            os.remove(link)
            os.symlink("AGENTS.md", link)
        return None
    if os.path.exists(link):
        return f"{link}: CLAUDE.md e arquivo real (projeto pre-migracao) — rode /migrate-project"
    os.symlink("AGENTS.md", link)
    return None


# ---------------------------------------------------------------- modos

def run_render(p, project_root, apply):
    mode = resolve_substrate_mode(p["substrate_filename_mode"], project_root)
    p["_project_root"] = project_root
    files = build_manifest(p, mode)
    slug = p["project_slug"]

    findings = sweep_placeholders(files)
    fmap = dict(files)
    findings += verify_metadata(fmap[f"{slug}-brain/metadata.yaml"], p)
    seed_findings, seed_warnings = verify_graph_seeds(
        fmap[f"{slug}-brain/_graph/index.yaml"],
        fmap[f"{slug}-brain/_graph/edges.yaml"])
    findings += seed_findings
    for w in seed_warnings:
        print(f"[render_init] AVISO: {w}", file=sys.stderr)
    if findings:
        for f in findings:
            print(f"[render_init] FALHA-VERIFICACAO: {f}", file=sys.stderr)
        sys.exit(4)

    created, skipped, divergent = [], [], []
    for rel, content in files:
        target = os.path.join(project_root, rel)
        if os.path.exists(target):
            existing = open(target, encoding="utf-8").read() if os.path.isfile(target) else None
            (skipped if existing == content else divergent).append(rel)
            continue
        created.append(rel)
        if apply:
            os.makedirs(os.path.dirname(target) or project_root, exist_ok=True)
            open(target, "w", encoding="utf-8").write(content)

    if apply:
        for d in build_dirs(slug):
            os.makedirs(os.path.join(project_root, d), exist_ok=True)
        agents_map = {project_root: dict(files)["AGENTS.md"],
                      os.path.join(project_root, f"{slug}-brain"): dict(files)[f"{slug}-brain/AGENTS.md"]}
        for dirpath, content in agents_map.items():
            warn = ensure_symlink(dirpath, mode, content)
            if warn:
                print(f"[render_init] AVISO: {warn}", file=sys.stderr)
        db_path = os.path.join(project_root, f"{slug}-brain", "_graph", "brain.db")
        if not os.path.exists(db_path):
            ddl = sqlite_ddl()
            if ddl:
                try:
                    conn = sqlite3.connect(db_path)
                    conn.executescript(ddl)
                    conn.close()
                except sqlite3.Error as e:
                    print(f"[render_init] AVISO: brain.db nao criado ({e}) — /brain-map rebuild o criara", file=sys.stderr)
            else:
                print("[render_init] AVISO: DDL nao encontrada — /brain-map rebuild criara o brain.db", file=sys.stderr)

    label = "APLICADO" if apply else "DRY-RUN (use --apply para gravar)"
    print(f"[render_init] modo={label} substrate_filename_mode={mode}")
    print(f"[render_init] criados: {len(created)} | pre-existentes identicos: {len(skipped)} | pre-existentes divergentes: {len(divergent)}")
    for rel in created:
        print(f"  + {rel}")
    for rel in divergent:
        print(f"  ! DIVERGENTE (nao tocado): {rel}")
    if divergent and not apply:
        print("[render_init] arquivos divergentes exigem decisao do operador (nao serao sobrescritos)")
    return 0


def run_check(p, project_root):
    mode_declared = p["substrate_filename_mode"]
    if mode_declared == "auto":
        # em check, inferir o modo do que esta em disco (link ausente/symlink = symlink; real = copy)
        link = os.path.join(project_root, "CLAUDE.md")
        mode = "copy" if (os.path.isfile(link) and not os.path.islink(link)) else "symlink"
    else:
        mode = mode_declared
    p["_project_root"] = project_root
    files = build_manifest(p, mode)
    slug = p["project_slug"]
    diverged, missing = [], []
    for rel, content in files:
        target = os.path.join(project_root, rel)
        if not os.path.exists(target):
            missing.append(rel)
        elif open(target, encoding="utf-8").read() != content:
            diverged.append(rel)
    for dirpath in (project_root, os.path.join(project_root, f"{slug}-brain")):
        link = os.path.join(dirpath, "CLAUDE.md")
        rel = os.path.relpath(link, project_root)
        if not os.path.lexists(link):
            missing.append(rel)
        elif mode == "symlink":
            if not (os.path.islink(link) and os.readlink(link) == "AGENTS.md"):
                diverged.append(rel + " (symlink AGENTS.md esperado)")
        elif not (os.path.isfile(link) and open(link, encoding="utf-8").read().startswith(COPY_MARKER)):
            diverged.append(rel + " (copy-mode marker esperado)")
    db = os.path.join(project_root, f"{slug}-brain", "_graph", "brain.db")
    if not os.path.exists(db):
        missing.append(f"{slug}-brain/_graph/brain.db")
    if diverged or missing:
        for rel in missing:
            print(f"[render_init][check] AUSENTE: {rel}")
        for rel in diverged:
            print(f"[render_init][check] DIVERGENTE: {rel}")
        sys.exit(3)
    print(f"[render_init][check] OK — {len(files)} arquivos byte-identicos ao render, symlinks/db conformes")
    return 0


def main(argv):
    if len(argv) < 2 or argv[1] not in ("render", "check"):
        die("uso: render_init.py {render|check} --input <payload.json|-> --project-root <dir> [--apply]")
    mode = argv[1]
    args = argv[2:]
    opts = {"apply": False, "input": None, "project_root": None}
    i = 0
    while i < len(args):
        a = args[i]
        if a == "--apply":
            opts["apply"] = True
        elif a == "--input":
            i += 1
            opts["input"] = args[i]
        elif a == "--project-root":
            i += 1
            opts["project_root"] = args[i]
        elif a == "--substrate-mode":
            i += 1
            opts["substrate_mode"] = args[i]
        else:
            die(f"argumento desconhecido: {a}")
        i += 1
    if not opts["input"] or not opts["project_root"]:
        die("--input e --project-root sao obrigatorios")
    payload = load_payload(opts["input"])
    if opts.get("substrate_mode"):
        payload["substrate_filename_mode"] = opts["substrate_mode"]
    project_root = os.path.abspath(opts["project_root"])
    if mode == "render":
        return run_render(payload, project_root, opts["apply"])
    return run_check(payload, project_root)


if __name__ == "__main__":
    sys.exit(main(sys.argv))
