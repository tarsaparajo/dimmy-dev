#!/usr/bin/env python3
"""
get_timestamp.py — Helper canonico de timestamp do plugin Dimmy Dev (v1.7.0+).

Imprime UMA linha contendo timestamp ISO-8601 UTC com precisao de segundos,
derivado do relogio local da maquina onde o plugin esta sendo executado.

Uso (chamado pelos agentes write-enabled UMA VEZ por invocacao da skill):

    $ python3 hooks/get_timestamp.py
    2026-05-25T04:18:55+00:00

Protocolo canonico: _core/TIMESTAMP_PROTOCOL.md.

Regras de uso:
- Capacidades write-enabled rodam este script no inicio da invocacao da skill
  e REUTILIZAM o valor para todos os arquivos gravados naquela rodada.
- NAO chamar a cada arquivo (anti-padrao operacional documentado).
- Sem dependencias externas. Sem rede. Custo: < 50ms.
"""

from datetime import datetime, timezone


def main() -> None:
    print(datetime.now(timezone.utc).isoformat(timespec="seconds"))


if __name__ == "__main__":
    main()
