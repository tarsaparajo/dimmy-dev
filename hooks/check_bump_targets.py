#!/usr/bin/env python3
"""check_bump_targets.py — todo alvo do BUMP_PROTOCOL recebeu a release? (v1.143.0+)

O `_core/BUMP_PROTOCOL.md` declara **16 alvos** (A1-A6, B6-B7, C8-C13, D14, E15).
O `/plugin-coherence-check --version-marker-audit` audita **apenas os que carregam
string de versao** — porque uma string se compara mecanicamente. Os que carregam
**conteudo** (uma entrada de changelog, uma clausula narrativa, uma migracao) nao
tinham detector nenhum.

**A medicao que originou este arquivo foi feita sobre o proprio repositorio, e o
autor era o modo de falha.** Em v1.139.0:

    C8  CHANGELOG ............ em dia
    C11 playbook §10 ......... em dia
    C9  EVOLUTION ............ parado em v1.121.0  -> 18 releases
    C12 release-narrative .... parado em v1.131.0  ->  8 releases

*Mantiveram-se em dia os que o autor lembrava de conferir, e os outros nao — que
e a definicao do problema.* O `SELF_VERIFICATION_INVARIANT` ja enuncia o
corolario: **toda promessa de automacao precisa de detector de descumprimento**.

E o ponto e que "recebeu conteudo?" **e mecanicamente verificavel**: todo alvo de
conteudo carrega o marcador da versao corrente em alguma forma. O que faltava nao
era possibilidade — era o detector.

Uso:
    python3 hooks/check_bump_targets.py            # confere a versao de VERSION
    python3 hooks/check_bump_targets.py 1.140.0    # confere uma versao especifica
    python3 hooks/check_bump_targets.py --self-test
"""
import os, re, sys, glob

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))


def _read(rel):
    try:
        with open(os.path.join(ROOT, rel), encoding="utf-8") as fh:
            return fh.read()
    except OSError:
        return None


def _narrative_has(v):
    """A clausula narrativa vive na faixa MAIS RECENTE, que rotaciona."""
    faixas = sorted(glob.glob(os.path.join(
        ROOT, "_core/PLUGIN_BRIEFING/release-narrative/*.md")))
    for f in faixas:
        try:
            with open(f, encoding="utf-8") as fh:
                if re.search(r"^##\s+v%s\b" % re.escape(v), fh.read(), re.M):
                    return True
        except OSError:
            continue
    return False


def _migration_has(v):
    """D14 — a migracao PARA esta versao existe e esta no indice."""
    alvos = glob.glob(os.path.join(ROOT, "migrations", "v*-to-v%s.md" % v))
    if not alvos:
        return False
    idx = _read("migrations/README.md") or ""
    # a linha da tabela cita o par `| <de> | <para> |`
    return re.search(r"\|\s*[0-9.]+\s*\|\s*%s\s*\|" % re.escape(v), idx) is not None


# alvo -> (rotulo, predicado). So os de CONTEUDO: os de string de versao ja tem
# o `--version-marker-audit`, e duplicar detector e criar duas verdades.
CONTENT_TARGETS = (
    ("C8", "CHANGELOG.md — entrada `## [X.Y.Z]`",
     lambda v: re.search(r"^##\s+\[%s\]" % re.escape(v), _read("CHANGELOG.md") or "", re.M)),
    ("C9", "EVOLUTION.md — entrada no ledger append-only",
     lambda v: re.search(r"^##\s+\[%s\]" % re.escape(v), _read("EVOLUTION.md") or "", re.M)),
    ("C11", "playbook §10 — entrada no catalogo de versoes",
     lambda v: ("v%s" % v) in (_read(
         "_core/ARCHITECTURAL_PLAYBOOK/secoes/secao-10-versionamento.md") or "")),
    ("C12", "release-narrative — clausula da release", _narrative_has),
    ("D14", "migracao + linha no indice", _migration_has),
)


# v1.159.0 — o MAPA DE COBERTURA BIDIRECIONAL. O self-test (c) so conferia
# subconjunto (cobertos <= declarados): um alvo NOVO no protocolo sem
# classificacao aqui passava calado — a metade que faltava. Todo alvo do
# BUMP_PROTOCOL tem classificacao: `hook` (este arquivo verifica), `marker`
# (o --version-marker-audit da skill verifica), `script` (executavel proprio
# no §6), `probe` (sonda condicional deste arquivo) ou `excluded` (nao
# mecanizavel, com a razao no §6). Alvo declarado sem classificacao FALHA.
TARGET_COVERAGE = {
    "A1": "marker", "A2": "marker", "A3": "marker", "A4": "marker",
    "A5": "marker", "A6": "marker",
    "B6": "marker",
    "B7": "script",     # render-hero.mjs --check (§6)
    "C8": "hook", "C9": "hook", "C10": "marker", "C11": "hook",
    "C12": "hook",
    "C13": "excluded",  # julgamento editorial — exclusao DECLARADA no §6
    "D14": "hook",
    "E15": "probe",     # sonda condicional abaixo (dotfolders gitignored)
}


def probe_e15(v):
    """E15 — o provenance da reprojecao bate com o VERSION? (v1.159.0)

    O E15 era o unico alvo cujo produto e gitignored — a UNICA prova de que a
    reprojecao rodou seria o proprio detector, e nao havia nenhum. Sonda
    CONDICIONAL: dotfolders ausentes (checkout limpo) -> pula DECLARANDO;
    presentes com stamp divergente -> falha. Nunca verde por presuncao.
    Devolve (status, detalhe): "ok" | "skip" | "fail".
    """
    achados = []
    for rel in (".opencode", ".codex"):
        base = os.path.join(ROOT, rel)
        if not os.path.isdir(base):
            continue
        for cur, _d, files in os.walk(base):
            for fn in files:
                if fn.endswith(".json") and "provenance" in fn.lower() or \
                        fn == "plugin.json":
                    try:
                        with open(os.path.join(cur, fn), encoding="utf-8") as fh:
                            txt = fh.read()
                    except OSError:
                        continue
                    for m in re.finditer(
                            r'"(?:schemaVersion|version)"\s*:\s*"([0-9.]+)"',
                            txt):
                        achados.append((os.path.relpath(
                            os.path.join(cur, fn), ROOT), m.group(1)))
    if not achados:
        return ("skip", "dotfolders ausentes (gitignored) — sonda pulada "
                        "DECLARANDO, nunca verde por presuncao")
    fora = [(f, ver) for f, ver in achados if ver != v]
    if fora:
        return ("fail", "stamp defasado: " + "; ".join(
            f"{f}={ver}" for f, ver in fora[:4]))
    return ("ok", f"{len(achados)} stamp(s) em v{v}")


def check(v):
    faltando = []
    for tag, rotulo, pred in CONTENT_TARGETS:
        try:
            ok = bool(pred(v))
        except Exception:
            ok = False
        if not ok:
            faltando.append((tag, rotulo))
    return faltando


def self_test():
    ok = True
    # (a) o detector precisa ACHAR a falta quando ela existe — uma versao que
    #     nunca foi lancada nao tem nenhum alvo de conteudo preenchido.
    inexistente = check("0.0.1-inexistente")
    if len(inexistente) != len(CONTENT_TARGETS):
        print("(a) FALHA: versao inexistente devia faltar em TODOS os %d alvos, "
              "faltou em %d" % (len(CONTENT_TARGETS), len(inexistente)))
        ok = False
    # (b) contraprova — a versao corrente do repo sai CALADA. Um detector que
    #     acusa o estado correto e desligado na primeira rodada.
    atual = (_read("VERSION") or "").strip()
    if atual:
        resto = check(atual)
        if resto:
            print("(b) FALHA CONTRAPROVA: a versao corrente (%s) devia sair "
                  "calada e acusou: %s" % (atual, [t for t, _ in resto]))
            ok = False
    # (c) o roster nao pode divergir do BUMP_PROTOCOL sem que alguem note —
    #     agora nos DOIS sentidos (v1.159.0): cobertos <= declarados E todo
    #     declarado com classificacao no TARGET_COVERAGE. Um alvo novo no
    #     protocolo sem classificacao passava CALADO ate aqui.
    proto = _read("_core/BUMP_PROTOCOL.md") or ""
    declarados = set(re.findall(r"^\|\s*([A-E]\d+)\s*\|", proto, re.M))
    cobertos = {t for t, _, _ in CONTENT_TARGETS}
    if not cobertos <= declarados:
        print("(c) FALHA: alvos cobertos que o BUMP_PROTOCOL nao declara: %s"
              % sorted(cobertos - declarados))
        ok = False
    if len(declarados) < 10:
        print("(c) FALHA anti-vacuidade: o parse do protocolo viu so %d alvos "
              "— verde sobre parse cego e cegueira" % len(declarados))
        ok = False
    sem_classe = sorted(declarados - set(TARGET_COVERAGE))
    if sem_classe:
        print("(c2) FALHA (v1.159.0): alvo(s) do BUMP_PROTOCOL SEM "
              "classificacao no TARGET_COVERAGE: %s — a metade que o (c) "
              "unidirecional deixava passar calada" % sem_classe)
        ok = False
    orfa_classe = sorted(set(TARGET_COVERAGE) - declarados)
    if orfa_classe:
        print("(c2) FALHA: classificacao para alvo que o protocolo nao "
              "declara mais: %s (classificacao stale)" % orfa_classe)
        ok = False
    # (c3) a sonda E15 discrimina: stamp divergente falha; ausencia PULA.
    st, _det = probe_e15("0.0.1-inexistente")
    if st == "ok":
        print("(c3) FALHA: a sonda E15 deu verde para versao inexistente — "
              "ou os stamps estao errados, ou a sonda nao compara")
        ok = False
    print("check_bump_targets self-test: %s — (a) a falta E detectada em todos "
          "os alvos, (b) a versao corrente sai CALADA, (c) o roster e subconjunto "
          "do BUMP_PROTOCOL" % ("OK" if ok else "FALHOU"))
    return 0 if ok else 1


def main():
    if "--self-test" in sys.argv:
        return self_test()
    args = [a for a in sys.argv[1:] if not a.startswith("-")]
    v = args[0] if args else (_read("VERSION") or "").strip()
    if not v:
        print("bump_target_content_skipped: VERSION ilegivel"); return 2
    faltando = check(v)
    st_e15, det_e15 = probe_e15(v)
    if st_e15 == "fail":
        print("bump_target_content_skipped: v%s — sonda E15: %s" % (v, det_e15))
        return 1
    if not faltando:
        print("check_bump_targets: v%s — os %d alvos de CONTEUDO estao "
              "preenchidos; sonda E15: %s (%s); cobertura BIDIRECIONAL dos %d "
              "alvos do protocolo classificada"
              % (v, len(CONTENT_TARGETS), st_e15, det_e15,
                 len(TARGET_COVERAGE)))
        return 0
    print("bump_target_content_skipped: v%s — %d de %d alvos de conteudo sem a "
          "release:" % (v, len(faltando), len(CONTENT_TARGETS)))
    for tag, rotulo in faltando:
        print("  %-4s %s" % (tag, rotulo))
    print("  Os alvos que carregam STRING DE VERSAO tem o "
          "`--version-marker-audit`; estes carregam CONTEUDO e ate a v1.142.0 "
          "nao tinham detector — foi assim que C9 ficou 18 releases atras e C12, "
          "oito.")
    return 1


if __name__ == "__main__":
    sys.exit(main())
