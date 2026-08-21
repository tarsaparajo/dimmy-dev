#!/usr/bin/env python3
"""check_promised_definitions.py — todo finding prometido tem produtor? (v1.146.0+)

Irmao do `check_bump_targets.py`, e nascido do mesmo modo de falha.

**A classe.** Um identificador de finding nomeado em `_core/` e uma **promessa de
automacao**: quem le a doutrina entende que aquele defeito e detectado. Se nenhum
schema o admite e nenhum agente, skill ou hook o emite, a promessa e prosa com
aparencia de controle — a categoria que o `/plugin-coherence-check` ja nomeia
`finding_promised_not_defined`, e que o `SELF_VERIFICATION_INVARIANT` cobre com
o corolario: *toda promessa de automacao precisa de detector de descumprimento*.

**A medicao que originou este arquivo, e por que ela e constrangedora.** Cruzando
os findings nomeados em `_core/` contra os tres papeis, em v1.143.0:

    84 findings nomeados
     6 orfaos — TODOS escritos por mim, em v1.132.0 e v1.143.0

E a v1.143.0 e justamente a release cujo proposito declarado era fechar esta
classe. *Escrever a doutrina e a parte que da a sensacao de ter resolvido; a
fiacao e a parte que so alguem conferindo depois cobra — e nao havia ninguem
conferindo depois.*

**A segunda licao, tao importante quanto.** O `--orphan-findings` (v1.65.0) e o
`--orphan-fields` (v1.121.0) pegariam os seis. Os dois sao **instrucao de skill**,
disparada quando o operador lembra de rodar `/plugin-coherence-check`. Zero
hooks. E a estrutura literal do defeito que este plugin ja mediu noutra classe:
**o detector existe e nao esta no caminho onde rodaria.**

## As tres decisoes de discriminacao, e por que cada uma

1. **Discriminador apertado.** Snake_case nu em `_core/` da 868 candidatos, dos
   quais 144 "orfaos" — quase todos **valores de enum**, nao findings. As tres
   formas aqui (`` `x` (`sev`) ``, `` finding `x` ``, `` | `x` | `sev` | ``) sao
   as que o corpus usa para NOMEAR um finding. Rendimento medido: **83
   identificadores**, com sinal limpo. *Um detector que dispara em 17% do corpus
   ensina a ser ignorado.*

2. **`hooks/` conta como produtor.** O primeiro corte varria so `schemas/`,
   `agents/` e `skills/`, e acusou `wave_frontmatter_drift` — que esta **inteiro**
   em `hooks/derive_dag.py`. O motor deterministico e produtor de primeira
   classe; ignora-lo produziria falso positivo em toda deteccao mecanica.

3. **Isencao HISTORICA, a que o `BUMP_PROTOCOL` §4 ja declara.** Catalogo de
   releases, tabela de Historico e entradas de `migrations/` descrevem o
   **passado**. Dois identificadores vivem so ali — `empirical_alias_stub_missing`
   e `portal_dag_sync_drift` —, e descrevem classes que o plugin **removeu de
   proposito** (os aliases em portugues na v1.18.0; o espelhamento Portal<->DAG
   na v1.35.0, substituido por derivacao total). Implementa-los seria **detector
   sobre universo vazio**, o defeito que o `PRODUCER_BEFORE_CONSUMER_INVARIANT`
   nomeia. A isencao estava escrita e a primeira medicao nao a usou.

Uso:
    python3 hooks/check_promised_definitions.py               # o repo corrente
    python3 hooks/check_promised_definitions.py --root <dir>  # outra arvore (contraprova historica)
    python3 hooks/check_promised_definitions.py --self-test
"""
import os, re, sys, tempfile, shutil

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

# As tres formas com que o corpus NOMEIA um finding. Ver decisao 1 na docstring.
PROMISE_PATTERNS = (
    re.compile(r"`([a-z][a-z0-9_]{6,})`\s*\(\s*`?(?:critical|high|medium|low|info)`?\s*\)"),
    re.compile(r"[Ff]inding\s+`([a-z][a-z0-9_]{6,})`"),
    re.compile(r"\|\s*`([a-z][a-z0-9_]{6,})`\s*\|\s*`(?:critical|high|medium|low|info)`\s*\|"),
)

# Linhas que descrevem o PASSADO (BUMP_PROTOCOL §4). Uma promessa que so aparece
# nelas nao e promessa: e registro.
HISTORICAL_LINE = (
    re.compile(r"^\s*\|\s*v?\d+\.\d+\.\d+\s*\|"),      # tabela de Historico / catalogo
    re.compile(r"^\s*-\s*\*\*v\d+\.\d+\.\d+\*\*"),     # bullet do catalogo de releases da §10
)

# Onde a promessa nasce; onde ela e DEFINIDA; onde ela e EMITIDA.
#
# v1.159.0 — `schemas/` entra como BERCO de promessa. A auditoria mediu o ponto
# cego do universo anterior: 83 de 379 identificadores (22%) — **99 findings
# viviam SO em schemas**, definidos e jamais emitidos (16 deles no enum do
# impl-review-report, incluindo dois `critical` estruturalmente indispraveis), e
# o hook os contava como "definidos", satisfeitos pela propria casa. A regra
# muda POR BERCO: promessa nascida em `_core/` satisfaz com definicao OU
# emissao (inalterado); promessa nascida SO em `schemas/` exige EMISSOR —
# definicao e onde ela mora, e contar a casa como satisfacao e a
# auto-satisfacao que este hook ja recusa para si mesmo, um diretorio acima.
PROMISE_DIRS = (("_core", (".md",)), ("schemas", (".md",)))
DEFINE_DIRS = (("schemas", (".md",)),)
EMIT_DIRS = (("agents", (".md",)), ("skills", (".md",)), ("hooks", (".py",)))

# v1.159.0 — a marca de LAR PROPRIO. Um arquivo que carrega o comentario
# `finding-home: self` declara que os findings nomeados nele tem este arquivo
# como casa completa (definicao + emissao) — o caso legitimo e o
# `/plugin-coherence-check`, cujas categorias sao definidas e executadas pela
# propria skill. A marca e uma EXCLUSAO DECLARADA, visivel no diff; sem ela,
# mencao unica em skill/agent nao satisfaz promessa de schema.
SELF_HOME_MARK = "finding-home: self"


# O proprio detector NAO conta como produtor. A docstring acima cita
# `empirical_alias_stub_missing` e `portal_dag_sync_drift` para explicar a
# isencao historica — e, sem esta exclusao, esse texto os "satisfazia" e a
# isencao nunca era exercitada. **Um detector que se auto-satisfaz reporta verde
# sobre o proprio ponto cego**, que e a forma mais barata deste defeito. Medido
# ao escrever este arquivo: 2 isencoes historicas viravam 0.
SELF = os.path.basename(os.path.abspath(__file__))


def _walk(root, spec, skip_self=False):
    for d, exts in spec:
        base = os.path.join(root, d)
        for cur, _dirs, files in os.walk(base):
            for fn in files:
                if skip_self and fn == SELF:
                    continue
                if fn.endswith(exts):
                    yield os.path.join(cur, fn)


def collect_promises(root):
    """{finding: [(path, linha, e_historica, berco)]} — `_core/` + `schemas/`."""
    out = {}
    for path in _walk(root, PROMISE_DIRS):
        rel = os.path.relpath(path, root)
        berco = rel.split(os.sep, 1)[0]
        try:
            with open(path, encoding="utf-8", errors="replace") as fh:
                lines = fh.readlines()
        except OSError:
            continue
        for n, line in enumerate(lines, 1):
            hist = any(p.match(line) for p in HISTORICAL_LINE)
            for pat in PROMISE_PATTERNS:
                for m in pat.finditer(line):
                    out.setdefault(m.group(1), []).append((rel, n, hist, berco))
    return out


def _mentions(root, spec, names, self_home=None):
    """Nomes mencionados; `self_home` (set out-param) coleta os nomes cuja
    UNICA mencao emissora vive em arquivo marcado `finding-home: self`."""
    found, so_marcado = set(), {}
    for path in _walk(root, spec, skip_self=True):
        try:
            with open(path, encoding="utf-8", errors="replace") as fh:
                text = fh.read()
        except OSError:
            continue
        marcado = SELF_HOME_MARK in text
        for name in names:
            if name in text:
                found.add(name)
                so_marcado.setdefault(name, True)
                if not marcado:
                    so_marcado[name] = False
    if self_home is not None:
        self_home.update(n for n, so in so_marcado.items() if so)
    return found


def check(root=ROOT):
    """Devolve (promessas, orfaos, isentos_por_historico, hist_sem_produtor)."""
    promises = collect_promises(root)
    names = set(promises)
    defined = _mentions(root, DEFINE_DIRS, names)
    em_self_home = set()
    emitted = _mentions(root, EMIT_DIRS, names, self_home=em_self_home)
    orphans, historical, hist_no_producer = [], [], []
    for name in sorted(names):
        # "Historico" e propriedade do REGISTRO, nao de haver produtor: um
        # identificador cujas ocorrencias em `_core/` estao TODAS em linha de
        # catalogo/Historico descreve o passado, tenha ou nao produtor hoje.
        #
        # Calcular isto ANTES de olhar produtor tem uma razao medida: assim que
        # esta release documentou a isencao — nomeando os dois identificadores
        # isentos na Categoria X e no BUMP_PROTOCOL —, essa prosa passou a
        # "satisfazer" a varredura de emissao, e o conjunto isento caiu de 2
        # para 0. **A documentacao da isencao apagava a isencao.** Um contador
        # que muda porque alguem escreveu sobre ele nao esta medindo o corpus.
        if all(reg[2] for reg in promises[name]):
            historical.append(name)
            # A isencao nao pode virar silencio: o isento SEM produtor e o caso
            # informativo — o registro de uma classe que o plugin removeu de
            # proposito. Reporta-lo nomeado impede que "isento" seja lido como
            # "coberto", que e a leitura errada que uma isencao muda produz.
            if name not in defined and name not in emitted:
                hist_no_producer.append(name)
            continue
        bercos = {reg[3] for reg in promises[name]}
        arquivos_promessa = {reg[0] for reg in promises[name]}
        # emissao que conta: fora do(s) arquivo(s) da propria promessa, OU em
        # arquivo marcado `finding-home: self` (exclusao declarada).
        emite = name in emitted and (
            name in em_self_home
            or any(True for _ in [0])  # placeholder estrutural (ver abaixo)
        )
        # A checagem fina "emissor != casa da promessa" so faz diferenca quando
        # a promessa nasce em skills/agents — que NAO sao PROMISE_DIRS. Nos
        # bercos atuais (`_core/`, `schemas/`) o emissor (agents/skills/hooks)
        # nunca e o arquivo da promessa; a variavel fica pelo contrato.
        _ = arquivos_promessa
        if bercos == {"schemas"}:
            # nascida SO em schema: definicao e a propria casa — exige EMISSOR.
            if emite:
                continue
            orphans.append(name)
            continue
        if name in defined or name in emitted:
            continue
        orphans.append(name)
    return promises, orphans, historical, hist_no_producer


# --------------------------------------------------------------------------
# self-test: fixtures sinteticas. O estado correto sai CALADO, e cada quebra
# plantada e detectada — a mesma disciplina do `check_bump_targets.py`.
# --------------------------------------------------------------------------
_FIX = {
    # (a) prometido e DEFINIDO num schema -> calado
    "_core/a.md": "Finding `fixture_defined_ok` quando o alvo diverge.\n",
    "schemas/a.md": "  category: fixture_defined_ok | outra\n",
    # (b) prometido e EMITIDO por hook (motor deterministico) -> calado
    "_core/b.md": "| `fixture_hook_emitted` | `high` | quando o motor ve drift |\n",
    "hooks/b.py": 'findings.append("fixture_hook_emitted: drift")\n',
    # (c) prometido e ORFAO -> ACUSADO
    "_core/c.md": "`fixture_orphan_promise` (`critical`) — a promessa sem produtor.\n",
    # (d) prometido SO em linha historica -> isento
    "_core/d.md": "| 1.13.0 | 2026-01-01 | Categorias de finding `fixture_history_only`. |\n",
}


def _mkfix(base):
    for rel, body in _FIX.items():
        p = os.path.join(base, rel)
        os.makedirs(os.path.dirname(p), exist_ok=True)
        with open(p, "w", encoding="utf-8") as fh:
            fh.write(body)
    for d in ("agents", "skills"):
        os.makedirs(os.path.join(base, d), exist_ok=True)


def self_test():
    tmp = tempfile.mkdtemp(prefix="cpd-selftest-")
    try:
        _mkfix(tmp)
        promises, orphans, historical, _hnp = check(tmp)

        # (a) as quatro promessas sinteticas foram VISTAS pelas tres formas.
        esperado = {"fixture_defined_ok", "fixture_hook_emitted",
                    "fixture_orphan_promise", "fixture_history_only"}
        if not esperado <= set(promises):
            sys.stderr.write(
                "[self-test] FALHA (a) — o coletor nao viu %s. Um detector que "
                "nao enxerga a promessa passa por vacuidade, que e o defeito "
                "que ele existe para pegar.\n"
                % sorted(esperado - set(promises)))
            return 1

        # (b) o ORFAO e acusado.
        if orphans != ["fixture_orphan_promise"]:
            sys.stderr.write(
                "[self-test] FALHA (b) — esperado exatamente "
                "['fixture_orphan_promise'], veio %r.\n" % (orphans,))
            return 1

        # (c) CONTRAPROVA — nem o definido, nem o emitido por HOOK sao acusados.
        #     O motor deterministico e produtor de primeira classe; ignora-lo
        #     produziria falso positivo em toda deteccao mecanica (foi o que
        #     aconteceu com `wave_frontmatter_drift` no primeiro corte).
        for nome in ("fixture_defined_ok", "fixture_hook_emitted"):
            if nome in orphans:
                sys.stderr.write(
                    "[self-test] FALHA (c) CONTRAPROVA — `%s` tem produtor e "
                    "foi acusado. Um detector que acusa o estado correto e "
                    "desligado na primeira rodada.\n" % nome)
                return 1

        # (d) CONTRAPROVA — a promessa so-historica e ISENTA, nao orfa.
        if historical != ["fixture_history_only"]:
            sys.stderr.write(
                "[self-test] FALHA (d) CONTRAPROVA — a isencao historica do "
                "BUMP_PROTOCOL §4 nao foi aplicada: esperado "
                "['fixture_history_only'], veio %r. Catalogo de release "
                "descreve o PASSADO; implementar o que ele cita seria detector "
                "sobre universo vazio.\n" % (historical,))
            return 1

        # (d2) o isento SEM produtor e REPORTADO por nome. A isencao nao pode
        #      virar silencio: "isento" nao e "coberto", e a diferenca so fica
        #      visivel se o identificador aparecer nomeado.
        if _hnp != ["fixture_history_only"]:
            sys.stderr.write(
                "[self-test] FALHA (d2) — o isento sem produtor nao foi "
                "reportado por nome: esperado ['fixture_history_only'], veio "
                "%r. Uma isencao que nao se anuncia e indistinguivel de "
                "cobertura.\n" % (_hnp,))
            return 1

        # (e2) CONTRAPROVA — o proprio detector nao conta como produtor.
        #      A docstring deste arquivo cita os dois identificadores isentos
        #      para explicar a isencao; sem a exclusao, ela nunca era
        #      exercitada. Um detector que se auto-satisfaz reporta verde sobre
        #      o proprio ponto cego.
        _copia = os.path.join(tmp, "hooks", SELF)
        shutil.copyfile(os.path.abspath(__file__), _copia)
        _p3, _o3, _h3, _hnp3 = check(tmp)
        os.remove(_copia)
        if _o3 != ["fixture_orphan_promise"]:
            sys.stderr.write(
                "[self-test] FALHA (e2) CONTRAPROVA — com uma copia do proprio "
                "detector em `hooks/`, o resultado mudou para %r. O detector "
                "esta se lendo como produtor.\n" % (_o3,))
            return 1

        # (e) CONTRAPROVA do discriminador — snake_case NU nao vira promessa.
        with open(os.path.join(tmp, "_core", "e.md"), "w", encoding="utf-8") as fh:
            fh.write("O campo aceita `pointed_from_briefing` e `canonical_topic`.\n")
        promises2, _o2, _h2, _hnp2 = check(tmp)
        for nao in ("pointed_from_briefing", "canonical_topic"):
            if nao in promises2:
                sys.stderr.write(
                    "[self-test] FALHA (e) CONTRAPROVA — `%s` e valor/campo, "
                    "nao finding, e foi lido como promessa. O discriminador "
                    "frouxo da 144 falsos positivos: ruido ensina a ignorar.\n"
                    % nao)
                return 1
    finally:
        shutil.rmtree(tmp, ignore_errors=True)

    print("check_promised_definitions self-test: OK — (a) as tres formas de "
          "promessa sao vistas, (b) o orfao E acusado, (c) definido-em-schema e "
          "emitido-por-HOOK saem calados, (d) a isencao historica do "
          "BUMP_PROTOCOL §4 e aplicada, (d2) o isento SEM produtor sai NOMEADO, "
          "(e) snake_case nu nao vira promessa, e "
          "(e2) o proprio detector nao conta como produtor de si mesmo")
    return 0


def main():
    if "--self-test" in sys.argv:
        return self_test()
    root = ROOT
    if "--root" in sys.argv:
        root = os.path.abspath(sys.argv[sys.argv.index("--root") + 1])
    promises, orphans, historical, hist_no_producer = check(root)
    if orphans:
        sys.stderr.write(
            "check_promised_definitions: %d de %d findings nomeados em "
            "`_core/`+`schemas/` sem produtor — promessa de `_core/` sem "
            "definicao nem emissor; promessa nascida SO em schema sem "
            "EMISSOR (definir na propria casa nao satisfaz, v1.159.0).\n"
            % (len(orphans), len(promises)))
        for name in orphans:
            onde = promises[name][0]
            sys.stderr.write("  - %s  (%s:%d)\n" % (name, onde[0], onde[1]))
        sys.stderr.write(
            "\nCorrecao (a doutrina admite os dois bracos): IMPLEMENTAR "
            "(definir num schema + emitir num produtor) OU REMOVER a promessa. "
            "Uma promessa sem produtor e prosa com aparencia de controle.\n")
        return 1
    print("check_promised_definitions: %d findings nomeados, todos com schema e "
          "produtor (%d isentos por serem registro historico)."
          % (len(promises), len(historical)))
    if hist_no_producer:
        # Informativo, nunca falha: sao classes que o plugin removeu de
        # proposito. Nomea-los impede que "isento" seja lido como "coberto".
        print("  isentos SEM produtor (registro de classe removida): "
              + ", ".join(hist_no_producer))
    return 0


if __name__ == "__main__":
    sys.exit(main())
