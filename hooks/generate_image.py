#!/usr/bin/env python3
"""generate_image.py — geracao de ativo de imagem via API de imagem do OpenRouter (v1.41.0+).

Sub-capacidade do grupo transversal de Design (Brand & Front-end). O agente
`brand-asset-producer` (skills /brand-assets e /editorial-assets) escreve o PROMPT a mao
(nivel de direcao de arte, via `skills/image-prompt-craft`), invoca este script para gerar
a imagem, e avalia o resultado com sua capacidade de vision. Este script SO gera a imagem —
prompt-craft e QA acontecem no agente.

Runtime: Python 3 stdlib apenas (urllib.request; zero dependencia externa; sem libs de
imagem — o output vem em base64 e e gravado byte-a-byte).

## O CATALOGO e a fonte da verdade dos parametros (v1.86.0+)

O OpenRouter declara o contrato **por modelo**, num endpoint proprio
(`GET /api/v1/images/models`). Ate a v1.85.0 este script montava o corpo da requisicao
com `size`/`quality`/`output_format`/`background` — a forma da Images API da OpenAI, nao
a do OpenRouter — e nada consultava o catalogo. Tres consequencias, todas pagas em
dinheiro: nao havia controle de proporcao (o modelo expoe `aspect_ratio`; o script mandava
`size`); `--background transparent` era validado contra o FORMATO e nunca contra o modelo,
entao a recusa so aparecia **depois** de a geracao ser cobrada; e `output_format` viajava
sem constar do contrato.

Agora o script le o catalogo UMA vez, monta o payload **apenas** com os parametros que o
modelo declara, avisa e OMITE o resto **antes de gastar**, e falha cedo com a lista de
modelos quando o slug nao existe. O catalogo e guarda, nao dependencia: se ele nao puder
ser lido (rede, formato inesperado), o script AVISA e prossegue com o payload classico —
transformar o catalogo em ponto unico de falha trocaria um defeito por outro.

## Chave da API (NUNCA persistida em artefato)

A chave e rotacionavel e vem do operador **em conversa**. Ela NUNCA e escrita em artefato,
sidecar, log, nem ecoada; so viaja no header Authorization da requisicao HTTPS. Dois
transportes sao aceitos:

- `OPENROUTER_API_KEY` no ambiente (preferido quando ha shell persistente);
- `--key-file <path>` com permissao **0600** (v1.86.0+), lido e nunca ecoado.

O `--key-file` existe por uma razao operacional concreta: num harness de agente o estado
do shell **nao persiste entre chamadas de ferramenta**, entao o padrao `OPENROUTER_API_KEY=
<chave> python3 ...` precisa ser repetido em TODA invocacao — e numa rodada de marca sao
dezenas. O segredo acaba aparecendo dezenas de vezes na linha de comando e, por
consequencia, na transcricao da sessao: exatamente a classe de exposicao que a regra
"nunca por flag" existe para evitar. A chave continua nunca sendo aceita **por flag de
valor**; o que entra e um caminho para um arquivo de permissao restrita, que o operador
apaga ao fim.

## Uso

    OPENROUTER_API_KEY=<chave> python3 hooks/generate_image.py \\
      [--model openai/gpt-image-2] \\
      (--prompt-file <path> | --prompt "<texto>") \\
      --out <dir> [--basename <slug>] [--aspect-ratio 16:9] [--size 1536x1024] \\
      [--quality high] [--n 1] [--format webp|png|jpeg] \\
      [--background transparent|opaque|auto] [--input-references a.png b.png] \\
      [--seed 42] [--retry 2] [--no-catalog]

- `--model` tem default canonico **`openai/gpt-image-2`** (v1.86.0+). O catalogo continua
  governando os PARAMETROS; o default governa so qual modelo. Override sempre possivel.
- `--prompt-file` (recomendado — o prompt e multi-paragrafo) ou `--prompt` inline.
- `--input-references` (v1.86.0+): caminhos de imagem que viram data URIs no payload. E o
  que torna executaveis duas disciplinas que a doutrina **exige** e a ferramenta nao
  oferecia: a passada de harmonia de colecao e o `--regenerate` de um ativo (sem
  referencia, "regenerar" e gerar outro do zero, e "corrigir o outlier sem tocar nos
  irmaos" nao existe). Truncado no teto que o modelo declara.
- `--seed` (v1.86.0+): enviado **so** quando o catalogo o declara. Sem ele, regerar do
  mesmo sidecar produz outra imagem — o sidecar torna reproduzivel o PROMPT, nunca o pixel.
- `--background transparent` exige `--format png|webp` (jpeg nao tem canal alpha) **e** e
  conferido contra o enum do modelo antes de gastar.
- Salva `{basename}[-nn].{ext}` em `--out` e imprime os paths absolutos, um por linha.

## Exit codes

0 ok | 2 uso/argumento invalido | 3 auth (401/403) | 4 rate-limit (429) |
5 erro de API (4xx/5xx com corpo) | 6 erro de rede/transporte |
7 armazenamento de certificados do interpretador (v1.86.0+).

O codigo 7 existe porque o 6 mandava o operador para o lugar errado: numa instalacao
Python de python.org em macOS, o caminho de verificacao aponta para um bundle que so
existe **depois** de rodar `Install Certificates.command`. Com `curl` funcionando no mesmo
host no mesmo segundo (ele usa o armazenamento do sistema), a conclusao natural e que a
rede esta boa e o plugin esta quebrado.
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

API_URL = "https://openrouter.ai/api/v1/images"
CATALOG_URL = "https://openrouter.ai/api/v1/images/models"
DEFAULT_MODEL = "openai/gpt-image-2"
EXT_BY_FORMAT = {"webp": "webp", "png": "png", "jpeg": "jpg"}
ALPHA_FORMATS = ("png", "webp")  # jpeg nao tem canal alpha
MIME_BY_EXT = {".png": "image/png", ".webp": "image/webp",
               ".jpg": "image/jpeg", ".jpeg": "image/jpeg"}
# Parametros que este script sabe montar. O catalogo decide QUAIS deles viajam.
KNOWN_PARAMS = ("aspect_ratio", "size", "quality", "n", "output_format",
                "background", "input_references", "seed", "output_compression")


def die(msg, code):
    print(f"[generate_image] ERRO: {msg}", file=sys.stderr)
    sys.exit(code)


def warn(msg):
    print(f"[generate_image] AVISO: {msg}", file=sys.stderr)


# ===========================================================================
# TLS — bundle de CA resolvido explicitamente
# ===========================================================================
def build_ssl_context():
    """Contexto TLS com bundle resolvido: SSL_CERT_FILE -> sistema -> certifi.

    `ssl.create_default_context()` sozinho usa os caminhos compilados no
    interpretador. Na instalacao Python mais comum do macOS (python.org), esse
    caminho aponta para um bundle que **so existe depois** de o operador rodar
    `Install Certificates.command` — e numa maquina limpa ele nao esta la.
    """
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
# Catalogo de modelos de imagem
# ===========================================================================
def _extract_param_spec(entry):
    """{param: {"enum": [...] | None, "max": int | None}} a partir da entrada
    de catalogo de um modelo, tolerante a variacoes de forma.

    O catalogo e de terceiro: qualquer forma que ele use hoje pode mudar. O
    extrator aceita lista de nomes, dict nome->spec, e as chaves usuais de
    enum/limite; o que nao reconhecer vira `{}` — e `{}` significa "nao sei",
    que o caller trata como "nao valide", nunca como "nao suportado".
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
            die("autenticacao rejeitada ao ler o catalogo de modelos "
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


def build_payload(args, prompt, param_spec, refs_payload):
    """Payload montado SO com o que o modelo declara. Devolve (payload, avisos).

    `param_spec` vazio = catalogo indisponivel: monta o payload classico e o
    caller avisa que nada foi validado.
    """
    avisos = []
    wanted = {"model": args.model, "prompt": prompt}
    cand = {
        "n": args.n,
        "quality": args.quality,
        "output_format": args.format,
        "size": args.size,
        "aspect_ratio": args.aspect_ratio,
        "background": args.background,
        "seed": args.seed,
        "input_references": refs_payload or None,
    }
    # `size` e `aspect_ratio` sao duas gramaticas para a mesma coisa. Quando o
    # modelo declara `aspect_ratio` e o operador nao pediu proporcao, `size` so
    # viaja se o proprio modelo o declarar.
    for name, value in cand.items():
        if value is None:
            continue
        if not param_spec:
            if name in ("aspect_ratio", "seed") and value is None:
                continue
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
# Argumentos, prompt, chave, referencias
# ===========================================================================
def parse_args(argv):
    p = argparse.ArgumentParser(add_help=True, prog="generate_image.py")
    p.add_argument("--model", default=DEFAULT_MODEL,
                   help=f"slug de modelo de imagem do OpenRouter (default: {DEFAULT_MODEL})")
    g = p.add_mutually_exclusive_group(required=True)
    g.add_argument("--prompt-file", help="arquivo com o prompt (recomendado — prompt e multi-paragrafo)")
    g.add_argument("--prompt", help="prompt inline")
    p.add_argument("--out", required=True, help="pasta de saida (ex: core/brand/assets)")
    p.add_argument("--basename", default="asset", help="prefixo do nome do arquivo (default: asset)")
    p.add_argument("--size", default=None, help="ex: 1024x1024, 1536x1024 (so quando o modelo declara `size`)")
    p.add_argument("--aspect-ratio", default=None, help="ex: 1:1, 16:9, 3:2 (a gramatica que os modelos do OpenRouter declaram)")
    p.add_argument("--quality", default="high", help="ex: high, medium, low, auto (conforme o modelo)")
    p.add_argument("--n", type=int, default=1, help="quantas imagens gerar (default: 1)")
    p.add_argument("--format", default="webp", choices=list(EXT_BY_FORMAT), help="formato de saida")
    p.add_argument("--background", choices=["transparent", "opaque", "auto"], default=None,
                   help="fundo do ativo (transparent exige --format png|webp; conferido contra o enum do modelo)")
    p.add_argument("--input-references", nargs="*", default=None, metavar="IMG",
                   help="imagens de referencia (viram data URIs; truncadas no teto declarado pelo modelo)")
    p.add_argument("--seed", type=int, default=None, help="semente (enviada so quando o catalogo a declara)")
    p.add_argument("--key-file", default=None, help="arquivo com a chave (permissao 0600; lido e nunca ecoado)")
    p.add_argument("--no-catalog", action="store_true", help="pula a leitura do catalogo (payload classico, sem validacao)")
    p.add_argument("--retry", type=int, default=2, help="tentativas em rate-limit (default: 2)")
    p.add_argument("--self-test", action="store_true", help="harness offline (sem rede)")
    args = p.parse_args(argv)
    if args.background == "transparent" and args.format not in ALPHA_FORMATS:
        die(f"--background transparent exige --format png|webp (recebido: {args.format}; jpeg nao tem canal alpha)", 2)
    if args.size and args.aspect_ratio:
        die("--size e --aspect-ratio sao duas gramaticas para a mesma coisa; "
            "informe uma. O catalogo do modelo diz qual ele aceita.", 2)
    return args


def read_prompt(args):
    if args.prompt_file:
        if not os.path.isfile(args.prompt_file):
            die(f"--prompt-file nao encontrado: {args.prompt_file}", 2)
        text = open(args.prompt_file, encoding="utf-8").read().strip()
    else:
        text = (args.prompt or "").strip()
    if not text:
        die("prompt vazio", 2)
    if len(text) < 40:
        warn("prompt curto (<40 chars) — a doutrina pede prompt detalhado de direcao de arte")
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


def build_input_references(paths, ceiling):
    """[{"type":"image_url","image_url":{"url":"data:<mime>;base64,..."}}].

    A forma foi descoberta por tentativa quando o parametro nao era exposto: o
    endpoint recusa string crua (`expected object, received string`). Documentar
    a forma e metade do valor de expor a flag.
    """
    if not paths:
        return []
    out = []
    for path in paths:
        if not os.path.isfile(path):
            die(f"--input-references: arquivo nao encontrado: {path}", 2)
        ext = os.path.splitext(path)[1].lower()
        mime = MIME_BY_EXT.get(ext)
        if not mime:
            die(f"--input-references: extensao nao suportada em {path} "
                f"(aceitas: {', '.join(sorted(MIME_BY_EXT))})", 2)
        with open(path, "rb") as f:
            b64 = base64.b64encode(f.read()).decode("ascii")
        out.append({"type": "image_url",
                    "image_url": {"url": f"data:{mime};base64,{b64}"}})
    if ceiling and len(out) > ceiling:
        warn(f"{len(out)} referencias informadas e o modelo aceita ate "
             f"{ceiling} — as excedentes foram descartadas (as primeiras "
             "prevalecem).")
        out = out[:ceiling]
    return out


def call_api(key, payload, retry):
    body = json.dumps(payload).encode("utf-8")
    ctx = build_ssl_context()
    attempt = 0
    while True:
        req = urllib.request.Request(API_URL, data=body, method="POST")
        req.add_header("Authorization", f"Bearer {key}")
        req.add_header("Content-Type", "application/json")
        try:
            with urllib.request.urlopen(req, timeout=180, context=ctx) as resp:
                return json.loads(resp.read().decode("utf-8"))
        except urllib.error.HTTPError as e:
            try:
                detail = json.loads(e.read().decode("utf-8"))
                api_msg = detail.get("error", {}).get("message", "")
            except Exception:
                api_msg = ""
            if e.code in (401, 403):
                # NAO repassar api_msg em erro de auth: a mensagem da API pode conter a chave
                # (mascarada ou nao). Mensagem generica e segura por construcao.
                die(f"autenticacao rejeitada (HTTP {e.code}): chave invalida, expirada ou sem credito. "
                    "Gere uma nova chave rotacionavel e reexporte OPENROUTER_API_KEY.", 3)
            if e.code == 429:
                if attempt < retry:
                    wait = int(e.headers.get("Retry-After", 5) or 5)
                    print(f"[generate_image] rate-limit (429); aguardando {wait}s (tentativa {attempt + 1}/{retry})", file=sys.stderr)
                    time.sleep(wait)
                    attempt += 1
                    continue
                die(f"rate-limit persistente (HTTP 429): {api_msg or 'tente novamente mais tarde'}", 4)
            die(f"erro de API (HTTP {e.code}): {api_msg or e.reason}", 5)
        except urllib.error.URLError as e:
            if _is_cert_error(e):
                _die_cert(e)
            die(f"erro de rede: {e.reason}", 6)
        except ssl.SSLCertVerificationError as e:
            _die_cert(e)
        except (TimeoutError, OSError) as e:
            die(f"erro de transporte: {e}", 6)


def main(argv):
    if "--self-test" in argv:
        return _self_test()
    args = parse_args(argv)
    prompt = read_prompt(args)
    key = get_key(args)
    os.makedirs(args.out, exist_ok=True)

    param_spec = {}
    if not args.no_catalog:
        catalog, err = fetch_catalog(key)
        if err:
            warn(f"{err} — o payload segue sem validacao de contrato. Os "
                 "parametros nao conferidos podem ser cobrados e ignorados.")
        elif args.model not in catalog:
            disponiveis = ", ".join(sorted(catalog)[:12])
            die(f"modelo `{args.model}` nao consta do catalogo de imagem do "
                f"OpenRouter. Disponiveis (primeiros): {disponiveis}"
                + (" ..." if len(catalog) > 12 else "")
                + ". NOTA: `GET /api/v1/models` — o endpoint obvio — enumera "
                  "apenas modelos de CHAT; consultar o catalogo errado leva a "
                  "concluir, com confianca e erro, que o modelo nao existe.", 2)
        else:
            param_spec = catalog[args.model]
            if param_spec:
                print("[generate_image] capabilities de "
                      f"{args.model}: {', '.join(sorted(param_spec))}",
                      file=sys.stderr)

    ceiling = None
    if param_spec.get("input_references"):
        ceiling = param_spec["input_references"].get("max")
    refs = build_input_references(args.input_references, ceiling)
    if refs and param_spec and "input_references" not in param_spec:
        die(f"`{args.model}` nao declara `input_references` — as referencias "
            "nao seriam usadas e a geracao seria cobrada assim mesmo. Escolha "
            "um modelo que as aceite, ou rode sem elas.", 2)

    payload, avisos = build_payload(args, prompt, param_spec, refs)
    for a in avisos:
        warn(a)
    result = call_api(key, payload, args.retry)

    data = result.get("data") or []
    if not data:
        die("resposta da API sem imagens (campo `data` vazio)", 5)
    ext = EXT_BY_FORMAT[args.format]
    saved = []
    for i, item in enumerate(data, start=1):
        b64 = item.get("b64_json")
        if not b64:
            warn(f"item {i} sem b64_json — pulado")
            continue
        suffix = f"-{i:02d}" if args.n > 1 else ""
        path = os.path.abspath(os.path.join(args.out, f"{args.basename}{suffix}.{ext}"))
        with open(path, "wb") as f:
            f.write(base64.b64decode(b64))
        saved.append(path)
    if not saved:
        die("nenhuma imagem decodificada da resposta", 5)
    for p in saved:
        print(p)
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
        """Silencia o stderr dos casos negativos INTENCIONAIS — a mensagem de
        erro deles e o comportamento sob teste, nao ruido do harness."""
        buf = io.StringIO()
        with contextlib.redirect_stderr(buf):
            yield buf

    def fail(msg):
        print("[self-test] FALHA — " + msg, file=sys.stderr)
        return 1

    catalogo = {"data": [
        {"id": DEFAULT_MODEL, "supported_parameters": [
            {"name": "aspect_ratio", "enum": ["1:1", "3:2", "16:9", "auto"]},
            {"name": "quality", "enum": ["auto", "low", "medium", "high"]},
            {"name": "background", "enum": ["auto", "opaque"]},
            {"name": "n", "max": 10},
            {"name": "input_references", "max": 16},
            {"name": "output_compression", "max": 100},
        ]},
        {"id": "outro/modelo", "supported_parameters": ["size", "quality"]},
    ]}
    models = {}
    for e in catalogo["data"]:
        models[e["id"]] = _extract_param_spec(e)
    spec = models[DEFAULT_MODEL]

    # (a) o catalogo e lido na forma que o endpoint usa
    if "aspect_ratio" not in spec or spec["background"]["enum"] != ["auto", "opaque"]:
        return fail("(a) extrator de catalogo nao leu o contrato do modelo")

    # (b) parametro FORA do contrato e omitido, nao enviado
    args = parse_args(["--model", DEFAULT_MODEL, "--prompt", "x" * 50,
                       "--out", "/tmp", "--format", "png"])
    payload, avisos = build_payload(args, "p", spec, [])
    if "output_format" in payload:
        return fail("(b) `output_format` viajou sem constar do contrato do "
                    "modelo — seria cobrado e ignorado")
    if not any("output_format" in a for a in avisos):
        return fail("(b) a omissao de `output_format` nao foi anunciada")

    # (c) valor fora do ENUM e omitido ANTES de gastar (o caso `transparent`,
    #     que o modelo nao oferece e o script antigo aceitava)
    args_t = parse_args(["--model", DEFAULT_MODEL, "--prompt", "x" * 50,
                         "--out", "/tmp", "--format", "png",
                         "--background", "transparent"])
    payload_t, avisos_t = build_payload(args_t, "p", spec, [])
    if payload_t.get("background") == "transparent":
        return fail("(c) `background=transparent` viajou para um modelo cujo "
                    "enum e auto|opaque — a recusa viria DEPOIS de pagar")
    if not any("background" in a for a in avisos_t):
        return fail("(c) a omissao de `background` nao foi anunciada")
    # CONTRAPROVA: valor DENTRO do enum tem de viajar
    args_o = parse_args(["--model", DEFAULT_MODEL, "--prompt", "x" * 50,
                         "--out", "/tmp", "--background", "opaque"])
    payload_o, _ = build_payload(args_o, "p", spec, [])
    if payload_o.get("background") != "opaque":
        return fail("(c) CONTRAPROVA falhou: valor DENTRO do enum foi omitido "
                    "— o filtro nao discrimina, so bloqueia")

    # (d) catalogo indisponivel NAO bloqueia (guarda, nao dependencia)
    payload_nc, avisos_nc = build_payload(args, "p", {}, [])
    if "output_format" not in payload_nc or avisos_nc:
        return fail("(d) sem catalogo o script deveria montar o payload "
                    "classico e seguir — virou ponto unico de falha")

    # (e) input_references vira data URI na forma que o endpoint aceita
    with tempfile.TemporaryDirectory() as td:
        img = os.path.join(td, "ref.png")
        with open(img, "wb") as f:
            f.write(b"\x89PNG\r\n\x1a\n" + b"0" * 32)
        refs = build_input_references([img], 16)
        if (not refs or not isinstance(refs[0], dict)
                or refs[0].get("type") != "image_url"
                or not str(refs[0].get("image_url", {}).get("url", "")
                           ).startswith("data:image/png;base64,")):
            return fail("(e) referencia de imagem fora da forma que o endpoint "
                        "aceita (ele recusa string crua)")
        # teto do modelo trunca
        muitos = build_input_references([img] * 5, 2)
        if len(muitos) != 2:
            return fail("(e) o teto declarado pelo modelo nao truncou as "
                        "referencias")

        # (f) chave por arquivo exige 0600 e nunca e ecoada
        kf = os.path.join(td, "key.txt")
        with open(kf, "w", encoding="utf-8") as f:
            f.write("sk-or-fixture\n")
        os.chmod(kf, 0o644)
        env_bak = os.environ.pop("OPENROUTER_API_KEY", None)
        try:
            args_k = parse_args(["--prompt", "x" * 50, "--out", td,
                                 "--key-file", kf])
            try:
                with quiet():
                    get_key(args_k)
                return fail("(f) --key-file com permissao 0644 foi aceito — o "
                            "arquivo carrega um segredo")
            except SystemExit as e:
                if e.code != 2:
                    return fail(f"(f) exit code errado para permissao frouxa: {e.code}")
            os.chmod(kf, 0o600)
            if get_key(args_k) != "sk-or-fixture":
                return fail("(f) --key-file 0600 nao foi lido")
            # CONTRAPROVA: sem chave nenhuma, exit 3
            args_n = parse_args(["--prompt", "x" * 50, "--out", td])
            try:
                with quiet():
                    get_key(args_n)
                return fail("(f) CONTRAPROVA falhou: sem chave o script seguiu")
            except SystemExit as e:
                if e.code != 3:
                    return fail(f"(f) exit code errado para chave ausente: {e.code}")
        finally:
            if env_bak is not None:
                os.environ["OPENROUTER_API_KEY"] = env_bak

    # (g) --size e --aspect-ratio sao mutuamente exclusivos
    try:
        with quiet():
            parse_args(["--prompt", "x" * 50, "--out", "/tmp",
                        "--size", "1024x1024", "--aspect-ratio", "1:1"])
        return fail("(g) --size e --aspect-ratio juntos foram aceitos")
    except SystemExit as e:
        if e.code != 2:
            return fail(f"(g) exit code errado: {e.code}")

    # (h) o modelo default e o canonico
    args_d = parse_args(["--prompt", "x" * 50, "--out", "/tmp"])
    if args_d.model != DEFAULT_MODEL:
        return fail(f"(h) default de modelo nao e o canonico: {args_d.model}")

    print("[self-test] OK — (a) catalogo lido na forma do endpoint; "
          "(b) parametro fora do contrato e OMITIDO com aviso; "
          "(c) valor fora do enum nao viaja (e o de dentro viaja); "
          "(d) catalogo indisponivel avisa e segue — guarda, nao dependencia; "
          "(e) input_references vira data URI na forma aceita, truncada no "
          "teto do modelo; (f) --key-file exige 0600 e a ausencia de chave sai "
          "3; (g) --size x --aspect-ratio mutuamente exclusivos; "
          "(h) default canonico openai/gpt-image-2.")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
