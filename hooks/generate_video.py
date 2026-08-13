#!/usr/bin/env python3
"""generate_video.py — geracao de ativo de VIDEO via API de video do OpenRouter (v1.96.0+).

Irmao de `hooks/generate_image.py`, e deliberadamente o mesmo desenho: catalogo como
fonte da verdade dos parametros, chave que nunca e persistida, bundle de CA resolvido
explicitamente, exit codes nomeados, e um `--self-test` offline. O que muda e a natureza
da API — **geracao de video e assincrona** — e a natureza do insumo: **o video deriva da
still APROVADA, nunca do prompt sozinho**.

## O fluxo canonico: still primeiro, movimento depois

O grupo de Design ja produz e aprova a still (prompt de 9 eixos -> QA com vision ->
tratamento -> aprovacao). O video **nao recomeca** desse trabalho: ele o **anima**. A
still aprovada entra como primeiro frame (`frame_images`), e o prompt descreve o
MOVIMENTO — camera, ritmo, fisica da cena, atmosfera, loop —, nunca a cena, que ja esta
no pixel aprovado.

Isso preserva a doutrina que vale desde a v1.41.0: *o pixel aprovado e verdade de
produto*. Gerar o video do prompt sozinho jogaria fora a aprovacao humana da still e
produziria outra cena — parecida, e outra. O `--no-image` existe como escape declarado
(text-to-video), com aviso de que sai do fluxo canonico.

## Assincrono por natureza — e o job id e um recurso do operador

`POST /api/v1/videos` devolve um **job**, nao um arquivo. O script submete, faz poll em
`GET /api/v1/videos/{id}` ate `completed`, baixa de `unsigned_urls[0]` e grava o `.mp4`.

Quando o teto de espera estoura, o exit code e **proprio** (8) e o **job id e impresso**:
o trabalho continua no servidor e ja foi cobrado. Confundir isso com erro de rede (6)
mandaria o operador reexecutar — e pagar duas vezes pelo mesmo video.

## Chave da API (NUNCA persistida em artefato)

Identica ao irmao: `OPENROUTER_API_KEY` no ambiente, ou `--key-file <path>` com permissao
**0600**, lido e nunca ecoado. Rotacionavel, vinda do operador em conversa, jamais escrita
em artefato, sidecar ou log — so no header `Authorization`.

## Uso

    OPENROUTER_API_KEY=<chave> python3 hooks/generate_video.py \\
      [--model kwaivgi/kling-v3.0-pro] \\
      --image <still-aprovada.png> \\
      (--prompt-file <motion.md> | --prompt "<movimento>") \\
      --out <dir> [--basename <slug>] [--duration 5] [--aspect-ratio 16:9] \\
      [--resolution 1080p] [--generate-audio] [--seed 42] \\
      [--poll-interval 10] [--timeout 900] [--retry 2] [--no-catalog] [--no-image]

- `--model` tem default canonico **`kwaivgi/kling-v3.0-pro`**. O catalogo continua
  governando os PARAMETROS; o default governa so qual modelo.
- `--image` e o fluxo canonico (image-to-video). O arquivo vira data URI em
  `frame_images[0]` — a mesma forma de `--input-references` do irmao.
- Salva `{basename}.mp4` em `--out` e imprime o path absoluto.

## Exit codes

0 ok | 2 uso/argumento invalido | 3 auth (401/403) | 4 rate-limit (429) |
5 erro de API (4xx/5xx com corpo) | 6 erro de rede/transporte |
7 armazenamento de certificados do interpretador | **8 timeout de job (v1.96.0+)**.

O 8 existe pela mesma razao que o 7: o codigo generico mandava o operador para o lugar
errado. Um job que estourou o teto de espera **nao falhou** — ele continua rodando e ja
foi cobrado; a acao certa e consultar o id impresso, nunca reexecutar.
"""
import argparse
import base64
import json
import os
import ssl
import sys
import time
import urllib.error
import urllib.request

API_URL = "https://openrouter.ai/api/v1/videos"
CATALOG_URL = "https://openrouter.ai/api/v1/videos/models"
DEFAULT_MODEL = "kwaivgi/kling-v3.0-pro"
MIME_BY_EXT = {".png": "image/png", ".webp": "image/webp",
               ".jpg": "image/jpeg", ".jpeg": "image/jpeg"}
# Parametros que este script sabe montar. O catalogo decide QUAIS deles viajam.
KNOWN_PARAMS = ("duration", "aspect_ratio", "resolution", "size",
                "generate_audio", "seed", "frame_images", "input_references")
TERMINAL_OK = ("completed", "succeeded", "success")
TERMINAL_FAIL = ("failed", "error", "canceled", "cancelled")


def die(msg, code):
    print(f"[generate_video] ERRO: {msg}", file=sys.stderr)
    sys.exit(code)


def warn(msg):
    print(f"[generate_video] AVISO: {msg}", file=sys.stderr)


# ===========================================================================
# TLS — bundle de CA resolvido explicitamente (identico ao irmao)
# ===========================================================================
def build_ssl_context():
    """Contexto TLS com bundle resolvido: SSL_CERT_FILE -> sistema -> certifi."""
    env_file = os.environ.get("SSL_CERT_FILE")
    if env_file and os.path.isfile(env_file):
        return ssl.create_default_context(cafile=env_file)
    ctx = ssl.create_default_context()
    paths = ctx.cert_store_stats()
    if paths.get("x509") or paths.get("x509_ca"):
        return ctx
    for cand in ("/etc/ssl/cert.pem", "/etc/ssl/certs/ca-certificates.crt",
                 "/private/etc/ssl/cert.pem"):
        if os.path.isfile(cand):
            return ssl.create_default_context(cafile=cand)
    try:
        import certifi  # opcional; nunca exigido
        return ssl.create_default_context(cafile=certifi.where())
    except Exception:
        return ctx


def _is_cert_error(exc):
    reason = getattr(exc, "reason", exc)
    return isinstance(reason, ssl.SSLCertVerificationError) or (
        "CERTIFICATE_VERIFY_FAILED" in str(reason))


def _die_cert(exc):
    die("verificacao de certificado TLS falhou — o problema e o armazenamento "
        "de certificados DESTE interpretador Python, nao a conexao (um `curl` "
        "no mesmo host funciona, porque usa o armazenamento do sistema). "
        "Saidas: rodar `Install Certificates.command` da sua instalacao Python "
        "(macOS/python.org), ou exportar `SSL_CERT_FILE=<caminho-do-bundle>`, "
        f"ou instalar `certifi`. Detalhe: {exc}", 7)


# ===========================================================================
# Catalogo de modelos de video
# ===========================================================================
def _extract_param_spec(entry):
    """{param: {"enum": [...] | None, "max": int | None}} — tolerante a forma.

    O catalogo e de terceiro: o que nao for reconhecido vira `{}`, e `{}`
    significa "nao sei", que o caller trata como "nao valide" — nunca como
    "nao suportado".
    """
    raw = None
    for key in ("supported_parameters", "parameters", "supported_params"):
        if isinstance(entry.get(key), (list, dict)):
            raw = entry[key]
            break
    if raw is None:
        return {}
    out = {}
    if isinstance(raw, list):
        for item in raw:
            if isinstance(item, str):
                out[item] = {"enum": None, "max": None}
            elif isinstance(item, dict) and item.get("name"):
                out[item["name"]] = {
                    "enum": item.get("enum") or item.get("values"),
                    "max": item.get("max") or item.get("maximum"),
                }
        return out
    for name, spec in raw.items():
        if isinstance(spec, dict):
            out[name] = {"enum": spec.get("enum") or spec.get("values"),
                         "max": spec.get("max") or spec.get("maximum")}
        elif isinstance(spec, list):
            out[name] = {"enum": spec, "max": None}
        else:
            out[name] = {"enum": None, "max": None}
    return out


def fetch_catalog(key, timeout=30):
    """(models_by_id, erro_ou_None). Nunca levanta: o catalogo e guarda."""
    req = urllib.request.Request(CATALOG_URL, method="GET")
    req.add_header("Authorization", f"Bearer {key}")
    try:
        with urllib.request.urlopen(req, timeout=timeout,
                                    context=build_ssl_context()) as resp:
            payload = json.loads(resp.read().decode("utf-8"))
    except urllib.error.HTTPError as e:
        if e.code in (401, 403):
            die("autenticacao rejeitada ao ler o catalogo de modelos de video "
                f"(HTTP {e.code}): chave invalida, expirada ou sem credito.", 3)
        return {}, f"HTTP {e.code} ao ler o catalogo"
    except urllib.error.URLError as e:
        if _is_cert_error(e):
            _die_cert(e)
        return {}, f"rede indisponivel ao ler o catalogo ({e.reason})"
    except (TimeoutError, OSError, ValueError) as e:
        return {}, f"catalogo ilegivel ({e})"
    items = payload.get("data") if isinstance(payload, dict) else payload
    if not isinstance(items, list):
        return {}, "catalogo em formato inesperado"
    out = {}
    for entry in items:
        if not isinstance(entry, dict):
            continue
        mid = entry.get("id") or entry.get("slug") or entry.get("name")
        if mid:
            out[str(mid)] = _extract_param_spec(entry)
    return out, None


def build_payload(args, prompt, param_spec, frames):
    """Payload montado SO com o que o modelo declara. (payload, avisos)."""
    avisos = []
    wanted = {"model": args.model, "prompt": prompt}
    cand = {
        "duration": args.duration,
        "aspect_ratio": args.aspect_ratio,
        "resolution": args.resolution,
        "generate_audio": args.generate_audio or None,
        "seed": args.seed,
        "frame_images": frames or None,
    }
    for name, value in cand.items():
        if value is None:
            continue
        if not param_spec:
            wanted[name] = value
            continue
        spec = param_spec.get(name)
        if not isinstance(spec, dict):
            avisos.append(f"`{name}` nao consta do contrato de `{args.model}` "
                          "— OMITIDO (o parametro seria cobrado e ignorado)")
            continue
        enum = spec.get("enum")
        if enum and str(value) not in [str(x) for x in enum]:
            avisos.append(f"`{name}={value}` fora do enum aceito por "
                          f"`{args.model}` ({', '.join(str(x) for x in enum)})"
                          " — OMITIDO")
            continue
        wanted[name] = value
    return wanted, avisos


# ===========================================================================
# Argumentos, prompt, chave, primeiro frame
# ===========================================================================
def parse_args(argv):
    p = argparse.ArgumentParser(add_help=True, prog="generate_video.py")
    p.add_argument("--model", default=DEFAULT_MODEL,
                   help=f"slug de modelo de video do OpenRouter (default: {DEFAULT_MODEL})")
    g = p.add_mutually_exclusive_group(required=True)
    g.add_argument("--prompt-file", help="arquivo com o MOTION prompt (recomendado)")
    g.add_argument("--prompt", help="motion prompt inline")
    p.add_argument("--image", default=None,
                   help="a still APROVADA — vira frame_images[0] (fluxo canonico)")
    p.add_argument("--no-image", action="store_true",
                   help="escape declarado: text-to-video, FORA do fluxo canonico")
    p.add_argument("--out", required=True, help="pasta de saida")
    p.add_argument("--basename", default="asset", help="prefixo do arquivo (default: asset)")
    p.add_argument("--duration", type=int, default=None, help="segundos (conforme o modelo)")
    p.add_argument("--aspect-ratio", default=None, help="ex: 16:9, 9:16, 1:1")
    p.add_argument("--resolution", default=None, help="ex: 720p, 1080p (conforme o modelo)")
    p.add_argument("--generate-audio", action="store_true",
                   help="pede audio quando o modelo o declara")
    p.add_argument("--seed", type=int, default=None, help="semente (so quando declarada)")
    p.add_argument("--poll-interval", type=int, default=10, help="segundos entre polls")
    p.add_argument("--timeout", type=int, default=900, help="teto de espera do job (s)")
    p.add_argument("--key-file", default=None, help="arquivo com a chave (permissao 0600)")
    p.add_argument("--no-catalog", action="store_true", help="pula a leitura do catalogo")
    p.add_argument("--retry", type=int, default=2, help="tentativas em rate-limit")
    p.add_argument("--self-test", action="store_true", help="harness offline (sem rede)")
    args = p.parse_args(argv)
    if not args.image and not args.no_image:
        die("o fluxo canonico e image-to-video: informe `--image <still-aprovada>`. "
            "O video ANIMA a still que ja passou por QA e aprovacao humana — gerar do "
            "prompt sozinho descarta essa aprovacao e produz outra cena. Para "
            "text-to-video deliberado, use `--no-image`.", 2)
    if args.image and args.no_image:
        die("--image e --no-image sao contraditorios.", 2)
    return args


def read_prompt(args):
    if args.prompt_file:
        if not os.path.isfile(args.prompt_file):
            die(f"--prompt-file nao encontrado: {args.prompt_file}", 2)
        text = open(args.prompt_file, encoding="utf-8").read().strip()
    else:
        text = (args.prompt or "").strip()
    if not text:
        die("motion prompt vazio", 2)
    if len(text) < 40:
        warn("motion prompt curto (<40 chars) — a doutrina pede descricao de "
             "MOVIMENTO (camera, ritmo, fisica, atmosfera, loop), nao um rotulo")
    return text


def get_key(args=None):
    key = os.environ.get("OPENROUTER_API_KEY", "").strip()
    if key:
        return key
    kf = getattr(args, "key_file", None) if args else None
    if kf:
        if not os.path.isfile(kf):
            die(f"--key-file nao encontrado: {kf}", 2)
        mode = os.stat(kf).st_mode & 0o777
        if mode & 0o077:
            die(f"--key-file com permissao {oct(mode)} — exigido 0600 (o "
                "arquivo carrega um segredo). Corrija com `chmod 600` e apague "
                "o arquivo ao fim da rodada.", 2)
        key = open(kf, encoding="utf-8").read().strip()
        if key:
            return key
        die("--key-file vazio", 2)
    die("chave do OpenRouter ausente. Forneca-a por `OPENROUTER_API_KEY` no "
        "ambiente, ou por `--key-file <path>` com permissao 0600. Ela e "
        "rotacionavel, vem do operador em conversa, e NUNCA e escrita em "
        "artefato, sidecar ou log.", 3)


def build_frame_images(path):
    """[{"type":"image_url","image_url":{"url":"data:<mime>;base64,..."}}].

    Mesma forma de `--input-references` do irmao — o endpoint recusa string
    crua. Documentar a forma e metade do valor de expor a flag.
    """
    if not path:
        return []
    if not os.path.isfile(path):
        die(f"--image: arquivo nao encontrado: {path}", 2)
    ext = os.path.splitext(path)[1].lower()
    mime = MIME_BY_EXT.get(ext)
    if not mime:
        die(f"--image: extensao nao suportada em {path} "
            f"(aceitas: {', '.join(sorted(MIME_BY_EXT))})", 2)
    with open(path, "rb") as f:
        b64 = base64.b64encode(f.read()).decode("ascii")
    return [{"type": "image_url",
             "image_url": {"url": f"data:{mime};base64,{b64}"}}]


# ===========================================================================
# Transporte — submissao + poll
# ===========================================================================
def _request(url, key, data=None, method="GET", timeout=180, retry=0):
    ctx = build_ssl_context()
    attempt = 0
    body = json.dumps(data).encode("utf-8") if data is not None else None
    while True:
        req = urllib.request.Request(url, data=body, method=method)
        req.add_header("Authorization", f"Bearer {key}")
        if body is not None:
            req.add_header("Content-Type", "application/json")
        try:
            with urllib.request.urlopen(req, timeout=timeout, context=ctx) as resp:
                return json.loads(resp.read().decode("utf-8"))
        except urllib.error.HTTPError as e:
            try:
                detail = json.loads(e.read().decode("utf-8"))
                api_msg = detail.get("error", {}).get("message", "")
            except Exception:
                api_msg = ""
            if e.code in (401, 403):
                # NAO repassar api_msg em erro de auth: a mensagem da API pode
                # conter a chave. Mensagem generica e segura por construcao.
                die(f"autenticacao rejeitada (HTTP {e.code}): chave invalida, "
                    "expirada ou sem credito. Gere uma nova chave rotacionavel.", 3)
            if e.code == 429:
                if attempt < retry:
                    wait = int(e.headers.get("Retry-After", 5) or 5)
                    print(f"[generate_video] rate-limit (429); aguardando {wait}s "
                          f"(tentativa {attempt + 1}/{retry})", file=sys.stderr)
                    time.sleep(wait)
                    attempt += 1
                    continue
                die(f"rate-limit persistente (HTTP 429): {api_msg or 'tente mais tarde'}", 4)
            die(f"erro de API (HTTP {e.code}): {api_msg or e.reason}", 5)
        except urllib.error.URLError as e:
            if _is_cert_error(e):
                _die_cert(e)
            die(f"erro de rede: {e.reason}", 6)
        except ssl.SSLCertVerificationError as e:
            _die_cert(e)
        except (TimeoutError, OSError) as e:
            die(f"erro de transporte: {e}", 6)


def extract_job_id(payload):
    """O id do job, tolerante ao nome do campo."""
    if not isinstance(payload, dict):
        return None
    for key in ("id", "job_id", "jobId", "request_id"):
        if payload.get(key):
            return str(payload[key])
    data = payload.get("data")
    if isinstance(data, dict):
        return extract_job_id(data)
    return None


def job_state(payload):
    """(status_normalizado, urls[]) — tolerante ao formato da resposta."""
    if not isinstance(payload, dict):
        return None, []
    node = payload
    if isinstance(payload.get("data"), dict):
        node = payload["data"]
    status = str(node.get("status") or node.get("state") or "").strip().lower()
    urls = node.get("unsigned_urls") or node.get("urls") or []
    if isinstance(urls, str):
        urls = [urls]
    if not urls and isinstance(node.get("output"), dict):
        u = node["output"].get("url")
        if u:
            urls = [u]
    return status, [u for u in urls if isinstance(u, str)]


def poll_job(key, job_id, interval, timeout):
    """Aguarda o job ate `completed`. Devolve as URLs de download.

    O teto de espera tem exit code PROPRIO (8) porque um job que estourou o
    teto **nao falhou**: ele continua no servidor e ja foi cobrado. Tratar isso
    como erro de rede mandaria o operador reexecutar — e pagar duas vezes.
    """
    deadline = time.time() + max(1, timeout)
    ultimo = None
    while True:
        payload = _request(f"{API_URL}/{job_id}", key, method="GET", timeout=60)
        status, urls = job_state(payload)
        if status != ultimo:
            print(f"[generate_video] job {job_id}: {status or 'sem status'}",
                  file=sys.stderr)
            ultimo = status
        if status in TERMINAL_OK:
            if not urls:
                die(f"job {job_id} concluiu sem URL de download — resposta sem "
                    "`unsigned_urls`.", 5)
            return urls
        if status in TERMINAL_FAIL:
            die(f"job {job_id} terminou em `{status}`. A geracao falhou no "
                "provedor; o motion prompt e os parametros valem revisao antes "
                "de reexecutar.", 5)
        if time.time() >= deadline:
            die(f"teto de espera de {timeout}s atingido e o job {job_id} segue "
                f"em `{status or 'sem status'}`. O job NAO falhou: ele continua "
                "no servidor e ja foi cobrado. Consulte-o com `GET "
                f"{API_URL}/{job_id}` em vez de reexecutar — reexecutar paga "
                "duas vezes pelo mesmo video.", 8)
        time.sleep(max(1, interval))


def download(url, dest):
    ctx = build_ssl_context()
    req = urllib.request.Request(url, method="GET")
    try:
        with urllib.request.urlopen(req, timeout=300, context=ctx) as resp:
            data = resp.read()
    except urllib.error.URLError as e:
        if _is_cert_error(e):
            _die_cert(e)
        die(f"erro de rede ao baixar o video: {e.reason}", 6)
    except (TimeoutError, OSError) as e:
        die(f"erro de transporte ao baixar o video: {e}", 6)
    if not data:
        die("download vazio", 5)
    with open(dest, "wb") as f:
        f.write(data)
    return dest


def main(argv):
    if "--self-test" in argv:
        return _self_test()
    args = parse_args(argv)
    prompt = read_prompt(args)
    key = get_key(args)
    os.makedirs(args.out, exist_ok=True)
    if args.no_image:
        warn("`--no-image`: text-to-video. Isto sai do fluxo canonico — o video "
             "deixa de derivar da still aprovada, e a aprovacao humana daquele "
             "pixel nao vale para a cena que sair daqui.")

    param_spec = {}
    if not args.no_catalog:
        catalog, err = fetch_catalog(key)
        if err:
            warn(f"{err} — o payload segue sem validacao de contrato. Os "
                 "parametros nao conferidos podem ser cobrados e ignorados.")
        elif args.model not in catalog:
            disponiveis = ", ".join(sorted(catalog)[:12])
            die(f"modelo `{args.model}` nao consta do catalogo de VIDEO do "
                f"OpenRouter. Disponiveis (primeiros): {disponiveis}"
                + (" ..." if len(catalog) > 12 else "")
                + ". NOTA: os catalogos sao separados — `/api/v1/images/models` "
                  "enumera imagem e `/api/v1/models` enumera CHAT; consultar o "
                  "errado leva a concluir, com confianca e erro, que o modelo "
                  "nao existe.", 2)
        else:
            param_spec = catalog[args.model]
            if param_spec:
                print("[generate_video] capabilities de "
                      f"{args.model}: {', '.join(sorted(param_spec))}",
                      file=sys.stderr)

    frames = build_frame_images(args.image)
    if frames and param_spec and "frame_images" not in param_spec:
        die(f"`{args.model}` nao declara `frame_images` — a still nao seria "
            "usada e a geracao seria cobrada assim mesmo. Escolha um modelo "
            "que aceite image-to-video, ou declare `--no-image` sabendo que o "
            "video deixa de derivar da still aprovada.", 2)

    payload, avisos = build_payload(args, prompt, param_spec, frames)
    for a in avisos:
        warn(a)

    submitted = _request(API_URL, key, data=payload, method="POST",
                         timeout=180, retry=args.retry)
    job_id = extract_job_id(submitted)
    if not job_id:
        die("a submissao nao devolveu id de job — sem id nao ha como fazer "
            "poll nem retomar. Resposta: " + json.dumps(submitted)[:400], 5)
    print(f"[generate_video] job submetido: {job_id}", file=sys.stderr)

    urls = poll_job(key, job_id, args.poll_interval, args.timeout)
    dest = os.path.abspath(os.path.join(args.out, f"{args.basename}.mp4"))
    download(urls[0], dest)
    print(dest)
    return 0


# ===========================================================================
# --self-test — harness OFFLINE (nao toca a rede, nao gasta credito)
# ===========================================================================
def _self_test():
    import contextlib
    import io
    import tempfile

    @contextlib.contextmanager
    def quiet():
        buf = io.StringIO()
        with contextlib.redirect_stderr(buf):
            yield buf

    def fail(msg):
        print(f"[self-test] FALHA — {msg}", file=sys.stderr)
        return 1

    tmp = tempfile.mkdtemp(prefix="generate-video-selftest-")
    still = os.path.join(tmp, "still.png")
    with open(still, "wb") as f:
        f.write(b"\x89PNG\r\n\x1a\n" + b"0" * 64)

    # 1. a still vira frame_images no formato de data URI que o endpoint aceita
    frames = build_frame_images(still)
    if not (frames and frames[0].get("type") == "image_url"
            and frames[0]["image_url"]["url"].startswith("data:image/png;base64,")):
        return fail("`--image` nao virou `frame_images` no formato data URI — "
                    "o endpoint recusa string crua.")

    # 2. CONTRAPROVA: sem `--image` e sem `--no-image`, o script RECUSA.
    #    O fluxo canonico e image-to-video; deixar passar produziria outra cena
    #    e descartaria a aprovacao humana da still.
    try:
        with quiet():
            parse_args(["--prompt", "x" * 50, "--out", tmp])
        return fail("CONTRAPROVA: rodou sem `--image` e sem `--no-image` — o "
                    "fluxo canonico deixou de ser exigido.")
    except SystemExit as e:
        if e.code != 2:
            return fail(f"recusa sem imagem saiu com exit {e.code}, esperado 2")

    # 3. `--no-image` e escape VALIDO e declarado
    args = parse_args(["--prompt", "x" * 50, "--out", tmp, "--no-image"])
    if not args.no_image:
        return fail("`--no-image` nao foi aceito como escape declarado")

    # 4. o catalogo GOVERNA o payload: parametro fora do contrato e OMITIDO
    args = parse_args(["--image", still, "--prompt", "y" * 50, "--out", tmp,
                       "--duration", "5", "--resolution", "4K"])
    spec = {"duration": {"enum": None, "max": None},
            "aspect_ratio": {"enum": ["16:9", "9:16"], "max": None},
            "frame_images": {"enum": None, "max": 1},
            "resolution": {"enum": ["720p", "1080p"], "max": None}}
    payload, avisos = build_payload(args, "y" * 50, spec, frames)
    if "duration" not in payload:
        return fail("`duration`, declarado pelo modelo, nao entrou no payload")
    if "resolution" in payload:
        return fail("`resolution=4K` fora do enum do modelo entrou no payload — "
                    "seria cobrado e ignorado")
    if not any("resolution" in a for a in avisos):
        return fail("a omissao de `resolution` nao foi avisada — omitir em "
                    "silencio e o defeito que o catalogo existe para evitar")

    # 5. CONTRAPROVA do catalogo: sem contrato, o payload NAO e podado
    payload2, avisos2 = build_payload(args, "y" * 50, {}, frames)
    if "resolution" not in payload2 or avisos2:
        return fail("CONTRAPROVA: com catalogo indisponivel o payload foi "
                    "podado — o catalogo virou ponto unico de falha, trocando "
                    "um defeito por outro")

    # 6. a maquina de estados do job discrimina os tres desfechos
    if job_state({"status": "completed", "unsigned_urls": ["u"]}) != ("completed", ["u"]):
        return fail("estado `completed` com URL nao foi reconhecido")
    st, _ = job_state({"data": {"state": "FAILED"}})
    if st not in TERMINAL_FAIL:
        return fail("estado terminal de falha nao foi normalizado")
    st2, _ = job_state({"data": {"status": "processing"}})
    if st2 in TERMINAL_OK or st2 in TERMINAL_FAIL:
        return fail("estado intermediario foi tratado como terminal — o poll "
                    "pararia antes de o video existir")

    # 6-bis. O POLL em si: ele so para quando o estado e terminal.
    #
    # Testar `job_state` isolado nao cobre o laco — e o laco e onde mora a
    # decisao de parar. Um poll que aceita qualquer estado como concluido
    # devolve URL vazia (ou nenhuma) e o operador recebe um `.mp4` que nao
    # existe, ou um erro em outro lugar, longe da causa.
    chamadas = {"n": 0}
    respostas = [
        {"status": "queued"},
        {"status": "processing"},
        {"status": "completed", "unsigned_urls": ["https://exemplo/v.mp4"]},
    ]

    def _fake_request(url, key, data=None, method="GET", timeout=180, retry=0):
        i = min(chamadas["n"], len(respostas) - 1)
        chamadas["n"] += 1
        # Teto de seguranca do HARNESS (nao do produto): um poll que perdeu a
        # condicao de parada roda para sempre, e um teste que nao termina nao e
        # um teste que falha — e um teste que ninguem consegue ler.
        if chamadas["n"] > 50:
            raise AssertionError("poll_sem_parada")
        return respostas[i]

    real_request = globals()["_request"]
    globals()["_request"] = _fake_request
    try:
        try:
            with quiet():
                urls = poll_job("k", "job-1", interval=0, timeout=30)
        except AssertionError:
            chamadas["estourou"] = True
            urls = None
        if chamadas.get("estourou"):
            return fail("o poll rodou 50 vezes sem parar — perdeu a condicao "
                        "de parada (terminal ou teto de espera)")
        if urls != ["https://exemplo/v.mp4"]:
            return fail(f"poll devolveu {urls!r} em vez da URL do job concluido")
        if chamadas["n"] < 3:
            return fail("o poll parou ANTES do estado terminal — ele aceitou "
                        "`queued`/`processing` como conclusao, e o download "
                        "aconteceria sobre um job que ainda nao produziu nada "
                        f"(chamadas: {chamadas['n']}, esperado 3)")
        # CONTRAPROVA: estado terminal de FALHA nao vira sucesso silencioso
        chamadas["n"] = 0
        respostas[:] = [{"status": "failed"}]
        try:
            with quiet():
                poll_job("k", "job-2", interval=0, timeout=5)
            return fail("CONTRAPROVA: job em `failed` nao interrompeu o poll")
        except SystemExit as e:
            if e.code != 5:
                return fail(f"job falho saiu com exit {e.code}, esperado 5")
        # CONTRAPROVA: teto de espera tem exit PROPRIO (8), nao erro de rede
        chamadas["n"] = 0
        respostas[:] = [{"status": "processing"}]
        try:
            with quiet():
                poll_job("k", "job-3", interval=0, timeout=1)
            return fail("CONTRAPROVA: teto de espera nao interrompeu o poll")
        except SystemExit as e:
            if e.code != 8:
                return fail(f"timeout de job saiu com exit {e.code}, esperado 8 "
                            "— confundi-lo com erro de rede manda o operador "
                            "reexecutar e pagar duas vezes pelo mesmo video")
    finally:
        globals()["_request"] = real_request

    # 7. o id do job e extraido em qualquer das formas usuais
    if extract_job_id({"id": "j1"}) != "j1" or extract_job_id({"data": {"job_id": "j2"}}) != "j2":
        return fail("id do job nao extraido — sem id nao ha poll nem retomada")

    # 8. chave NUNCA por flag de valor; `--key-file` exige 0600
    kf = os.path.join(tmp, "k.txt")
    with open(kf, "w", encoding="utf-8") as f:
        f.write("sk-teste")
    os.chmod(kf, 0o644)
    os.environ.pop("OPENROUTER_API_KEY", None)
    try:
        with quiet():
            get_key(parse_args(["--image", still, "--prompt", "z" * 50,
                                "--out", tmp, "--key-file", kf]))
        return fail("`--key-file` com permissao 0644 foi aceito — o arquivo "
                    "carrega um segredo")
    except SystemExit as e:
        if e.code != 2:
            return fail(f"key-file frouxo saiu com exit {e.code}, esperado 2")
    os.chmod(kf, 0o600)
    if get_key(parse_args(["--image", still, "--prompt", "z" * 50,
                           "--out", tmp, "--key-file", kf])) != "sk-teste":
        return fail("`--key-file` 0600 nao foi lido")

    print("[self-test] OK — a still vira `frame_images` em data URI e o fluxo "
          "canonico e EXIGIDO (`--no-image` e escape declarado); o catalogo "
          "poda o payload e avisa, e sem catalogo NAO poda (contraprova); a "
          "maquina de estados separa concluido, falho e em-andamento e o POLL "
          "so para no terminal (com exit 8 PROPRIO no teto de espera); o id do "
          "job e extraido em qualquer forma; e a chave so entra por env ou por "
          "arquivo 0600.")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
