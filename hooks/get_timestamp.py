#!/usr/bin/env python3
"""
get_timestamp.py — Helper canonico de timestamp do plugin Dimmy Dev (v1.7.0+).

Imprime UMA linha contendo timestamp ISO-8601 UTC com precisao de segundos,
derivado do relogio local da maquina onde o plugin esta sendo executado.

Uso (chamado pelos agentes write-enabled UMA VEZ por invocacao da skill):

    $ python3 hooks/get_timestamp.py
    2026-05-25T04:18:55+00:00

    $ python3 hooks/get_timestamp.py --fs-safe        # v1.91.0+
    2026-05-25T04-18-55Z

Protocolo canonico: _core/TIMESTAMP_PROTOCOL.md.

## `--fs-safe` — a forma que seis capacidades derivavam a mao (v1.91.0+)

Toda capacidade de rodada datada (`/completeness-audit`, `/solution-design`,
`/component-orchestration`, `/product-tribunal`, `/architecture-tribunal`,
`/council`) precisa de um **run-id utilizavel como nome de diretorio**, e cada
uma o derivava por cirurgia de string descrita em PROSA dentro da propria skill:
trocar `+00:00` por `Z`, depois `:` por `-`.

Seis reimplementacoes da mesma regra a partir de uma descricao em linguagem
natural, sem validador de formato em lugar nenhum. Um erro de derivacao — um
`:` que sobrou, um `+00:00` mantido — cria uma pasta de rodada com nome fora do
canonico. E como **rodadas sao imutaveis por invariante**, o erro e permanente:
nao ha refresh in-place para corrigir o nome de uma pasta que nao pode ser
reescrita.

Uma linha de codigo aqui elimina as seis reimplementacoes e o modo de falha
inteiro.

## Sessao que cruza a meia-noite UTC

O protocolo manda capturar o timestamp **uma vez** no inicio da capacidade e
reutiliza-lo. Numa sessao longa que atravesse a meia-noite UTC, o run-id carrega
a data **anterior** a da materializacao — e isso e **correto por desenho**: o
run-id identifica a RODADA, nao o instante de cada gravacao. Registrado aqui
porque, sem o registro, alguem "corrige" a divergencia aparente depois.

Regras de uso:
- Capacidades write-enabled rodam este script no inicio da invocacao da skill
  e REUTILIZAM o valor para todos os arquivos gravados naquela rodada.
- NAO chamar a cada arquivo (anti-padrao operacional documentado).
- Sem dependencias externas. Sem rede. Custo: < 50ms.
"""

import sys
from datetime import datetime, timezone

# Forma canonica de run-id fs-safe: ISO-8601 UTC com `Z` e sem dois-pontos.
FS_SAFE_RE = r"^\d{4}-\d{2}-\d{2}T\d{2}-\d{2}-\d{2}Z$"


def to_fs_safe(iso: str) -> str:
    """`2026-05-25T04:18:55+00:00` -> `2026-05-25T04-18-55Z`.

    A regra e uma so, e viver num lugar so e o ponto: `+00:00` (ou o `Z` ja
    presente) vira `Z`, e os `:` restantes viram `-`.
    """
    s = iso.strip()
    if s.endswith("+00:00"):
        s = s[:-len("+00:00")] + "Z"
    elif not s.endswith("Z"):
        # offset diferente de UTC nao deveria ocorrer (o helper emite UTC),
        # mas normalizar e mais seguro que propagar um nome de pasta invalido.
        for sep in ("+", "-"):
            idx = s.rfind(sep)
            if idx > 10:            # depois da parte da data
                s = s[:idx] + "Z"
                break
    date_part, _, time_part = s.partition("T")
    return date_part + "T" + time_part.replace(":", "-")


def _self_test() -> int:
    import re

    casos = [
        ("2026-05-25T04:18:55+00:00", "2026-05-25T04-18-55Z"),
        ("2026-05-25T04:18:55Z", "2026-05-25T04-18-55Z"),
        ("2026-12-31T23:59:59+00:00", "2026-12-31T23-59-59Z"),
    ]
    for entrada, esperado in casos:
        got = to_fs_safe(entrada)
        if got != esperado:
            print(f"[self-test] FALHA — {entrada} -> {got} (esperado {esperado})",
                  file=sys.stderr)
            return 1
        if not re.match(FS_SAFE_RE, got):
            print(f"[self-test] FALHA — {got} fora do formato canonico",
                  file=sys.stderr)
            return 1
    # CONTRAPROVA: a forma ISO crua NAO passa no formato fs-safe — sem isto o
    # teste passaria com um `to_fs_safe` que devolvesse a entrada intocada.
    if re.match(FS_SAFE_RE, casos[0][0]):
        print("[self-test] FALHA — CONTRAPROVA: a forma ISO crua casou o "
              "formato fs-safe; o regex nao discrimina", file=sys.stderr)
        return 1
    # o valor emitido de verdade tambem tem de casar
    agora = datetime.now(timezone.utc).isoformat(timespec="seconds")
    if not re.match(FS_SAFE_RE, to_fs_safe(agora)):
        print("[self-test] FALHA — o timestamp corrente nao derivou uma forma "
              "fs-safe valida", file=sys.stderr)
        return 1
    print("[self-test] OK — to_fs_safe normaliza `+00:00`/`Z` e remove os "
          "dois-pontos; a forma ISO crua NAO casa o formato canonico "
          "(contraprova); o timestamp corrente deriva um run-id valido.")
    return 0


def main() -> int:
    argv = sys.argv[1:]
    if "--self-test" in argv:
        return _self_test()
    now = datetime.now(timezone.utc).isoformat(timespec="seconds")
    if "--fs-safe" in argv or "--run-id" in argv:
        print(to_fs_safe(now))
    else:
        print(now)
    return 0


if __name__ == "__main__":
    sys.exit(main())
