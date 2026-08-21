#!/usr/bin/env python3
"""
derive_lens_territory.py — deriva _core/LENS_TERRITORY_MAP.md dos blocos
`governs:` dos 32 schemas de lente. (v1.152.0+)

Terceira projecao read-only do plugin, pela mesma doutrina das duas anteriores
(`DAG_DERIVATION_CONTRACT` para o DAG, `derive_lens_matrix.py` para a matriz de
relacao): *no reverse writes*. A fonte da verdade sao os blocos YAML em
schemas/modeling/per-lens/lens-NN-schema.md; o mapa e projecao e NUNCA e
editado a mao.

POR QUE ELE EXISTE
------------------
Medido num corpus de 26 fatias e 165 pares (fatia, lente) distintos: sete
lentes foram ancoradas por UMA fatia cada (3%) — custo, plataforma, release,
conteudo, estrutural, times e experiencia —, e a onda 7 inteira esta nesse
patamar. Nao ha padrao de quem lembrou: uma fatia olhou custo porque mexia em
dinheiro, outra olhou plataforma porque mexia em chave. **Nenhuma olhou porque
o processo mandou.**

Uma lente viaja quando tem ESTRADA — ou o artefato nao compila sem ela
(dominio, comportamento, eventos), ou o §4.3 do `sdd-slice` a lifta de `core/`.
As sete de 3% nao tinham nenhuma das duas. E o canal `core/` **nao substitui a
lente: ele a contorna** — fatias que liftaram `core/devops` seguem sem ancorar
lens-23 nem lens-25. O substrato empirico chegou; a modelagem que o governa,
nao.

Este mapa e a metade universal da cura: *que CLASSE de artefato cada lente
governa*. A metade por projeto (que caminho realiza cada classe) vive em
`sdd/substrate.md#territory_map`, sob human-gate, porque um Next+Drizzle e um
Django+Postgres realizam `persistence_schema` com globs diferentes.

Stdlib-only, sem dependencia externa (mesma restricao de derive_dag.py).

Modos:
  (sem args)  regenera o mapa e o grava
  --check     falha (exit 1) se o mapa em disco != generate(schemas)
  --self-test roda as sondas internas
"""
import re, glob, os, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SCHEMA_GLOB = os.path.join(ROOT, "schemas", "modeling", "per-lens",
                           "lens-*-schema.md")
MAP = os.path.join(ROOT, "_core", "LENS_TERRITORY_MAP.md")

# O ENUM CANONICO. Ele e fechado por desenho: uma classe que qualquer lente
# pudesse inventar nao e vocabulario compartilhado, e o mapa deixaria de casar
# com o `territory_map` do projeto, que traduz DESTE enum para globs.
CLASSES = (
    "analytics_surface", "delivery_pipeline", "domain_model",
    "entitlement_surface", "event_contract", "external_contract",
    "human_operation", "model_invocation", "observability_surface",
    "package_boundary", "persistence_schema", "security_surface",
    "systems_topology", "test_harness", "user_surface",
)
ROLES = ("primary", "secondary")

WAVE_OF = {24:0,2:0,15:0, 20:1,28:1,16:1, 1:2,4:2,11:2, 22:3,14:3,3:3,27:3,
           10:4,12:4,9:4, 5:5,31:5,6:5,7:5,29:5, 13:6,21:6,17:6,
           23:7,25:7,19:7, 8:8,18:8,26:8,30:8,32:8}

SLUG = {1:"domain",2:"requirements",3:"data",4:"behavior",5:"experience",
        6:"ui-macro",7:"components",8:"tests",9:"variability",10:"structural",
        11:"events",12:"integrations",13:"orchestration",14:"coupling",
        15:"opportunities",16:"risks",17:"observability",18:"evolution",
        19:"cost",20:"governance",21:"harness",22:"systems",23:"platform",
        24:"positioning",25:"release",26:"analytics",27:"teams",28:"privacy",
        29:"content",30:"support",31:"surfaces",32:"static-code-quality"}

# ---------------------------------------------------------------- parse

def _block(text):
    """O bloco ```yaml ... ``` que comeca com `governs:`."""
    m = re.search(r"```yaml\n(governs:\n.*?)```", text, re.S)
    return m.group(1) if m else None


def _scalar(block, key):
    m = re.search(r"^  %s:\s*(.+?)\s*$" % key, block, re.M)
    return m.group(1) if m else None


def _classes(block):
    """A lista `classes:`. Formato fixo: '    - class: X' + role + rationale."""
    m = re.search(r"^  classes:\s*(\[\])?\s*\n((?:    - .*\n(?:      .*\n|        .*\n)*)*)",
                  block, re.M)
    if not m or not (m.group(2) or "").strip():
        return []
    out, cur, campo = [], None, None
    for line in m.group(2).split("\n"):
        if line.startswith("    - "):
            if cur:
                out.append(cur)
            cur, campo = {}, None
            mm = re.match(r"    - (\w+):\s*(.*)$", line)
            if mm:
                cur[mm.group(1)] = mm.group(2).strip()
            continue
        if cur is None:
            continue
        mm = re.match(r"^      (\w+):\s*(.*)$", line)
        if mm:
            campo = mm.group(1)
            val = mm.group(2).strip()
            cur[campo] = "" if val in (">-", "|", "|-", ">") else val
            continue
        # continuacao de bloco escalar (`>-`), indentada a 8
        if campo and line.startswith("        "):
            cur[campo] = (cur[campo] + " " + line.strip()).strip()
    if cur:
        out.append(cur)
    return out


def parse():
    lentes = {}
    achados = set()
    for f in sorted(glob.glob(SCHEMA_GLOB)):
        n = int(re.search(r"lens-(\d+)-schema", f).group(1))
        achados.add(n)
        b = _block(open(f, encoding="utf-8").read())
        if b is None:
            # FALHA DURA, e ela e o mecanismo. Um derivador que pulasse a lente
            # sem bloco produziria um mapa menor e igualmente bem-formado — e
            # a lente sumiria do DENOMINADOR sem que nada avisasse, que e
            # exatamente o modo de falha que este mapa existe para fechar.
            raise SystemExit(
                "FALHA: lens-%02d-schema.md sem bloco `governs:`.\n"
                "  Toda lente declara o territorio que governa OU se declara\n"
                "  `strategic: true` com razao. Nao declarar nao e uma\n"
                "  terceira opcao: e sumir do denominador em silencio." % n)
        estr = (_scalar(b, "strategic") or "false").lower() == "true"
        lentes[n] = {
            "strategic": estr,
            "rationale": _scalar(b, "strategic_rationale") or "",
            "classes": _classes(b),
        }
        if estr and lentes[n]["rationale"] in (">-", "|", ""):
            # o corpo do escalar de bloco vive nas linhas seguintes
            mm = re.search(r"^  strategic_rationale:\s*>-\s*\n((?:    .*\n)+)",
                           b, re.M)
            lentes[n]["rationale"] = " ".join(
                x.strip() for x in mm.group(1).split("\n") if x.strip()) if mm else ""
    faltando = sorted(set(SLUG) - achados)
    if faltando:
        raise SystemExit("FALHA: schema de lente ausente no disco: %s" % faltando)
    return lentes

# ---------------------------------------------------------------- invariantes

def invariantes(lentes):
    """As tres que BLOQUEIAM. Cada uma fecha um jeito de o mapa mentir."""
    erros = []
    # (1) denominador fechado, auditado NOS DOIS SENTIDOS.
    for n in sorted(lentes):
        d = lentes[n]
        prim = [c for c in d["classes"] if c.get("role") == "primary"]
        if d["strategic"]:
            if d["classes"]:
                erros.append(("lens_territory_strategic_with_class",
                              "lens-%02d declara `strategic: true` E governa classe" % n))
            if len(d["rationale"]) < 40:
                erros.append(("lens_territory_strategic_unjustified",
                              "lens-%02d se declara estrategica sem razao substantiva "
                              "(uma exclusao sem razao e indistinguivel de um esquecimento)" % n))
        elif not prim:
            erros.append(("lens_territory_undeclared",
                          "lens-%02d nao governa nenhuma classe como `primary` e nao "
                          "se declara `strategic`" % n))
    # (2) toda classe do enum tem ao menos uma lente `primary`.
    #     Classe sem dono e uma linha do gate que nunca pode disparar.
    donos = {}
    for n, d in lentes.items():
        for c in d["classes"]:
            if c.get("role") == "primary":
                donos.setdefault(c["class"], []).append(n)
    for c in CLASSES:
        if c not in donos:
            erros.append(("lens_territory_class_ownerless",
                          "classe `%s` no enum e sem lente `primary`" % c))
    # (3) nada fora do vocabulario fechado.
    for n, d in lentes.items():
        for c in d["classes"]:
            if c.get("class") not in CLASSES:
                erros.append(("lens_territory_class_unknown",
                              "lens-%02d governa `%s`, fora do enum" % (n, c.get("class"))))
            if c.get("role") not in ROLES:
                erros.append(("lens_territory_role_unknown",
                              "lens-%02d declara role `%s`" % (n, c.get("role"))))
            if not c.get("rationale"):
                erros.append(("lens_territory_rationale_missing",
                              "lens-%02d governa `%s` sem razao" % (n, c.get("class"))))
    return erros

# ---------------------------------------------------------------- render

def _lens(n):
    return "lens-%02d-%s" % (n, SLUG[n])


def render(lentes):
    donos, consultores = {}, {}
    for n in sorted(lentes):
        for c in lentes[n]["classes"]:
            (donos if c.get("role") == "primary" else consultores) \
                .setdefault(c["class"], []).append((n, c.get("rationale", "")))
    estrategicas = sorted(n for n, d in lentes.items() if d["strategic"])
    n_gov = len([n for n, d in lentes.items() if not d["strategic"]])

    L = []
    L.append("# Mapa de Território das Lentes — artefato DERIVADO (v1.152.0+)")
    L.append("")
    L.append("> **NÃO EDITE ESTE ARQUIVO.** Ele é gerado por")
    L.append("> `python3 hooks/derive_lens_territory.py` a partir dos blocos `governs:`")
    L.append("> dos 32 schemas de lente (`schemas/modeling/per-lens/lens-NN-schema.md`),")
    L.append("> que são a **fonte da verdade**. Mesma doutrina do DAG")
    L.append("> (`_core/DAG_DERIVATION_CONTRACT.md`) e da matriz de relação: *no reverse")
    L.append("> writes*. Edição manual é detectada por `--check` como")
    L.append("> `lens_territory_not_derived`.")
    L.append("")
    L.append("**Para que serve.** Responde a pergunta que inverte o gatilho do")
    L.append("`sdd-slice` §4.3: em vez de *\"a fatia toca uma superfície transversal com")
    L.append("substrato canonizado?\"* — que depende de alguém ter canonizado —, a")
    L.append("pergunta passa a ser **\"a fatia toca um ARTEFATO que alguma lente")
    L.append("governa?\"**, que é derivável do que a fatia escreve.")
    L.append("")
    L.append("**A classe é universal; o glob é do projeto.** Este mapa declara *que classe")
    L.append("de artefato* cada lente governa. A tradução classe → caminho vive em")
    L.append("`sdd/substrate.md#territory_map`, sob human-gate, porque um Next+Drizzle e um")
    L.append("Django+Postgres realizam a mesma classe com caminhos diferentes.")
    L.append("")
    L.append("**Denominador:** %d classes, %d lentes governantes, %d estratégicas "
             "declaradas — %d de 32."
             % (len(CLASSES), n_gov, len(estrategicas), n_gov + len(estrategicas)))
    L.append("")
    L.append("---")
    L.append("")
    L.append("## 1. Classe → lentes governantes (a projeção reversa)")
    L.append("")
    L.append("**O gate conta `primary`.** As `secondary` são conselho: dizem quem mais")
    L.append("deveria ser consultado, e nunca satisfazem sozinhas a cobrança — uma fatia")
    L.append("que toca `user_surface` e ancora só a lente de privacidade não olhou para a")
    L.append("superfície.")
    L.append("")
    for c in CLASSES:
        L.append("### `%s`" % c)
        L.append("")
        L.append("| lente | onda | papel | por quê |")
        L.append("|---|---|---|---|")
        for n, rat in sorted(donos.get(c, [])):
            L.append("| `%s` | %d | **primary** | %s |" % (_lens(n), WAVE_OF[n], rat))
        for n, rat in sorted(consultores.get(c, [])):
            L.append("| `%s` | %d | secondary | %s |" % (_lens(n), WAVE_OF[n], rat))
        L.append("")
    L.append("---")
    L.append("")
    L.append("## 2. Lente → classes (a leitura direta)")
    L.append("")
    L.append("| lente | onda | governa (primary) | consulta (secondary) |")
    L.append("|---|---|---|---|")
    for n in sorted(lentes):
        d = lentes[n]
        if d["strategic"]:
            L.append("| `%s` | %d | — *(estratégica)* | — |" % (_lens(n), WAVE_OF[n]))
            continue
        p = ", ".join("`%s`" % c["class"] for c in d["classes"]
                      if c.get("role") == "primary")
        s = ", ".join("`%s`" % c["class"] for c in d["classes"]
                      if c.get("role") == "secondary") or "—"
        L.append("| `%s` | %d | %s | %s |" % (_lens(n), WAVE_OF[n], p, s))
    L.append("")
    L.append("---")
    L.append("")
    L.append("## 3. As lentes estratégicas — exclusão DECLARADA, com razão")
    L.append("")
    L.append("Estas %d não governam classe nenhuma, e isso é uma **decisão escrita**, não"
             % len(estrategicas))
    L.append("uma omissão. *Uma lente ausente do denominador sem razão é indistinguível de")
    L.append("uma lente esquecida* — e as duas têm curas opostas.")
    L.append("")
    for n in estrategicas:
        L.append("- **`%s`** (onda %d) — %s" % (_lens(n), WAVE_OF[n], lentes[n]["rationale"]))
    L.append("")
    return "\n".join(L) + "\n"

# ---------------------------------------------------------------- self-test

def self_test():
    ok = True
    amostra = ("governs:\n"
               "  lens: 25\n"
               "  strategic: false\n"
               "  classes:\n"
               "    - class: delivery_pipeline\n"
               "      role: primary\n"
               "      rationale: >-\n"
               "        o workflow de CI/CD, o canary e o rollback\n"
               "        sao o artefato\n"
               "    - class: systems_topology\n"
               "      role: secondary\n"
               "      rationale: a plataforma materializa a topologia\n")
    cs = _classes(amostra)
    if len(cs) != 2:
        print("(a) FALHA: parse de classes devolveu", cs); ok = False
    elif cs[0]["class"] != "delivery_pipeline" or cs[0]["role"] != "primary":
        print("(a) FALHA: primeira classe", cs[0]); ok = False
    elif "canary" not in cs[0]["rationale"] or "artefato" not in cs[0]["rationale"]:
        # o escalar de bloco `>-` junta DUAS linhas; ler so a primeira
        # truncaria a razao sem que nada avisasse
        print("(a) FALHA: escalar de bloco truncado:", repr(cs[0]["rationale"])); ok = False
    elif cs[1]["role"] != "secondary":
        print("(a) FALHA: role secundario", cs[1]); ok = False
    # lista vazia (estrategica) nao pode virar entrada fantasma
    if _classes("governs:\n  lens: 2\n  strategic: true\n  classes: []\n") != []:
        print("(b) FALHA: `classes: []` produziu entrada"); ok = False
    # CONTRA-TESTE DO DISCRIMINADOR — cada invariante precisa ACHAR o seu caso.
    #   Um invariante que nunca acusa e indistinguivel de um que nao roda.
    def cods(l): return {c for c, _ in invariantes(l)}
    base = {n: {"strategic": True, "rationale": "x" * 50, "classes": []}
            for n in SLUG}
    base[25] = {"strategic": False, "rationale": "", "classes":
                [{"class": c, "role": "primary", "rationale": "r"} for c in CLASSES]}
    if cods(base):
        print("(c) FALHA: mapa sintetico integro foi acusado:", cods(base)); ok = False
    m1 = {k: dict(v) for k, v in base.items()}
    m1[3] = {"strategic": False, "rationale": "", "classes": []}
    if "lens_territory_undeclared" not in cods(m1):
        print("(d) FALHA: lente sem classe e sem `strategic` nao foi acusada"); ok = False
    m2 = {k: dict(v) for k, v in base.items()}
    m2[25] = {"strategic": False, "rationale": "", "classes":
              [{"class": c, "role": "primary", "rationale": "r"}
               for c in CLASSES if c != "user_surface"]}
    if "lens_territory_class_ownerless" not in cods(m2):
        print("(e) FALHA: classe sem dono nao foi acusada"); ok = False
    m3 = {k: dict(v) for k, v in base.items()}
    m3[3] = {"strategic": False, "rationale": "", "classes":
             [{"class": "inventada_no_vacuo", "role": "primary", "rationale": "r"}]}
    if "lens_territory_class_unknown" not in cods(m3):
        print("(f) FALHA: classe fora do enum nao foi acusada"); ok = False
    m4 = {k: dict(v) for k, v in base.items()}
    m4[2] = {"strategic": True, "rationale": "porque sim", "classes": []}
    if "lens_territory_strategic_unjustified" not in cods(m4):
        print("(g) FALHA: exclusao estrategica sem razao substantiva passou"); ok = False
    m5 = {k: dict(v) for k, v in base.items()}
    m5[2] = {"strategic": True, "rationale": "x" * 50, "classes":
             [{"class": "domain_model", "role": "primary", "rationale": "r"}]}
    if "lens_territory_strategic_with_class" not in cods(m5):
        print("(h) FALHA: lente estrategica governando classe passou"); ok = False
    # o CORPUS REAL precisa passar os tres invariantes — sem isto, o self-test
    # provaria que o detector funciona sobre fixtures e nada sobre o plugin.
    try:
        reais = parse()
    except SystemExit as e:
        print("(i) FALHA: o corpus real nao parseia:", e); return 1
    erros = invariantes(reais)
    if erros:
        print("(i) FALHA: o corpus real viola invariante:", erros); ok = False
    n_estr = len([1 for d in reais.values() if d["strategic"]])
    if len(reais) != 32:
        print("(j) FALHA: %d lentes lidas, esperado 32" % len(reais)); ok = False
    if n_estr == 0 or n_estr == 32:
        # denominador degenerado nos dois extremos: tudo estrategico nao cobra
        # nada, e nada estrategico esconde a exclusao que o relatorio defende
        print("(j) FALHA: %d estrategicas — denominador degenerado" % n_estr); ok = False
    print("derive_lens_territory self-test: %s — (a) parse de classes com escalar "
          "de bloco de DUAS linhas, (b) `classes: []` nao vira fantasma, "
          "(c) corpus sintetico integro sai calado, (d)(e)(f)(g)(h) cada "
          "invariante ACHA o seu caso plantado (lente sem territorio, classe sem "
          "dono, classe fora do enum, exclusao sem razao, estrategica governando), "
          "(i) o CORPUS REAL parseia e passa os tres, (j) 32 lentes com "
          "denominador nao-degenerado (%d estrategicas)"
          % ("OK" if ok else "FALHOU", n_estr))
    return 0 if ok else 1

# ---------------------------------------------------------------- main

def main():
    if "--self-test" in sys.argv:
        return self_test()
    lentes = parse()
    novo = render(lentes)
    erros = invariantes(lentes)
    if "--check" in sys.argv:
        rc = 0
        if not os.path.exists(MAP):
            print("lens_territory_not_derived: %s nao existe" % MAP)
            return 1
        if open(MAP, encoding="utf-8").read() != novo:
            print("lens_territory_not_derived: o mapa em disco diverge de "
                  "generate(schemas).")
            print("  cura: python3 hooks/derive_lens_territory.py")
            rc = 1
        if erros:
            print("%d violacao(oes) de invariante:" % len(erros))
            for cod, msg in erros:
                print("  %s: %s" % (cod, msg))
            rc = 1
        if rc == 0:
            print("derive_lens_territory --check: ok — mapa == generate(schemas), "
                  "3 invariantes fechados")
        return rc
    if erros:
        print("FALHA: %d violacao(oes) de invariante — o mapa NAO foi gravado."
              % len(erros))
        for cod, msg in erros:
            print("  %s: %s" % (cod, msg))
        return 1
    open(MAP, "w", encoding="utf-8").write(novo)
    n_estr = len([1 for d in lentes.values() if d["strategic"]])
    print("mapa derivado: %d classes, %d lentes governantes, %d estrategicas"
          % (len(CLASSES), len(lentes) - n_estr, n_estr))
    return 0


if __name__ == "__main__":
    sys.exit(main())
