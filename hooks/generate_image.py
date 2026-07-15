#!/usr/bin/env python3
"""generate_image.py — geracao de ativo de imagem via API de imagem do OpenRouter (v1.41.0+).

Sub-capacidade do grupo transversal de Design (Brand & Front-end). O agente
`brand-asset-producer` (skill /brand-assets) escreve o PROMPT a mao (nivel de direcao
de arte, via `skills/image-prompt-craft`), invoca este script para gerar a imagem, e
avalia o resultado com sua capacidade de vision. Este script SO gera a imagem —
prompt-craft e QA acontecem no agente.

Runtime: Python 3 stdlib apenas (urllib.request; zero dependencia externa; sem libs de
imagem — o output vem em base64 e e gravado byte-a-byte).

## Chave da API (NUNCA persistida)

A chave e lida EXCLUSIVAMENTE da variavel de ambiente OPENROUTER_API_KEY (o operador a
fornece em conversa; e uma chave rotacionavel). A chave:
- NUNCA e aceita por flag de linha de comando (flags vazam em listagens de processo).
- NUNCA e lida de arquivo, escrita em disco, gravada em sidecar/log, nem ecoada.
- So viaja no header Authorization da requisicao HTTPS.

## Uso

    OPENROUTER_API_KEY=<chave> python3 hooks/generate_image.py \\
      --model <obrigatorio> \\
      (--prompt-file <path> | --prompt "<texto>") \\
      --out <dir> [--basename <slug>] [--size 1536x1024] [--quality high] \\
      [--n 1] [--format webp|png|jpeg] [--background transparent|opaque|auto] [--retry 2]

- `--model` e OBRIGATORIO (o operador informa qual slug de modelo do OpenRouter usar —
  ex: `openai/gpt-image-1`, `google/gemini-2.5-flash-image`, `black-forest-labs/flux.2-pro`).
  Sem default hardcoded — defaults de modelo apodrecem conforme o catalogo evolui.
- `--prompt-file` (recomendado — o prompt e multi-paragrafo) ou `--prompt` inline.
- `--background transparent` exige `--format png|webp` (jpeg nao tem canal alpha) e depende
  de suporte do modelo escolhido. Cobre o recorte que o gerador CONSEGUE fazer; o que ele
  nao consegue (video, compositing, borda suja) vira entrada de tratamento humano no
  manifest `_asset-treatments.md` (ver schemas/core/asset-treatments-schema.md).
- Salva `{basename}-{nn}.{ext}` em `--out` e imprime os paths absolutos salvos, um por linha.

## Exit codes

0 ok | 2 uso/argumento invalido | 3 auth (401/403) | 4 rate-limit (429) |
5 erro de API (4xx/5xx com corpo) | 6 erro de rede/transporte.
"""
import argparse
import base64
import json
import os
import sys
import time
import urllib.error
import urllib.request

API_URL = "https://openrouter.ai/api/v1/images"
EXT_BY_FORMAT = {"webp": "webp", "png": "png", "jpeg": "jpg"}
ALPHA_FORMATS = ("png", "webp")  # jpeg nao tem canal alpha — --background transparent nao se aplica


def die(msg, code):
    print(f"[generate_image] ERRO: {msg}", file=sys.stderr)
    sys.exit(code)


def parse_args(argv):
    p = argparse.ArgumentParser(add_help=True, prog="generate_image.py")
    p.add_argument("--model", required=True, help="slug de modelo de imagem do OpenRouter (obrigatorio; ex: openai/gpt-image-1)")
    g = p.add_mutually_exclusive_group(required=True)
    g.add_argument("--prompt-file", help="arquivo com o prompt (recomendado — prompt e multi-paragrafo)")
    g.add_argument("--prompt", help="prompt inline")
    p.add_argument("--out", required=True, help="pasta de saida (ex: core/brand/assets)")
    p.add_argument("--basename", default="asset", help="prefixo do nome do arquivo (default: asset)")
    p.add_argument("--size", default="1536x1024", help="ex: 1024x1024, 1536x1024, 1024x1536")
    p.add_argument("--quality", default="high", help="ex: high, medium, low (conforme o modelo)")
    p.add_argument("--n", type=int, default=1, help="quantas imagens gerar (default: 1)")
    p.add_argument("--format", default="webp", choices=list(EXT_BY_FORMAT), help="formato de saida")
    p.add_argument("--background", choices=["transparent", "opaque", "auto"], default=None,
                   help="fundo do ativo (transparent exige --format png|webp; depende de suporte do modelo)")
    p.add_argument("--retry", type=int, default=2, help="tentativas em rate-limit (default: 2)")
    args = p.parse_args(argv)
    if args.background == "transparent" and args.format not in ALPHA_FORMATS:
        die(f"--background transparent exige --format png|webp (recebido: {args.format}; jpeg nao tem canal alpha)", 2)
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
        # aviso, nao erro: prompt curto contraria a doutrina de image-prompt-craft (nivel direcao de arte)
        print("[generate_image] AVISO: prompt curto (<40 chars) — a doutrina pede prompt detalhado de direcao de arte", file=sys.stderr)
    return text


def get_key():
    key = os.environ.get("OPENROUTER_API_KEY", "").strip()
    if not key:
        die("OPENROUTER_API_KEY nao definida no ambiente. Forneca a chave rotacionavel via variavel "
            "de ambiente (nunca via arquivo ou flag). Ex: OPENROUTER_API_KEY=sk-or-... python3 hooks/generate_image.py ...", 3)
    return key


def call_api(key, payload, retry):
    body = json.dumps(payload).encode("utf-8")
    attempt = 0
    while True:
        req = urllib.request.Request(API_URL, data=body, method="POST")
        req.add_header("Authorization", f"Bearer {key}")
        req.add_header("Content-Type", "application/json")
        try:
            with urllib.request.urlopen(req, timeout=180) as resp:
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
            die(f"erro de rede: {e.reason}", 6)
        except (TimeoutError, OSError) as e:
            die(f"erro de transporte: {e}", 6)


def main(argv):
    args = parse_args(argv)
    prompt = read_prompt(args)
    key = get_key()
    os.makedirs(args.out, exist_ok=True)

    payload = {
        "model": args.model,
        "prompt": prompt,
        "n": args.n,
        "size": args.size,
        "quality": args.quality,
        "output_format": args.format,
    }
    if args.background:
        payload["background"] = args.background
    result = call_api(key, payload, args.retry)

    data = result.get("data") or []
    if not data:
        die("resposta da API sem imagens (campo `data` vazio)", 5)
    ext = EXT_BY_FORMAT[args.format]
    saved = []
    for i, item in enumerate(data, start=1):
        b64 = item.get("b64_json")
        if not b64:
            print(f"[generate_image] AVISO: item {i} sem b64_json — pulado", file=sys.stderr)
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


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
