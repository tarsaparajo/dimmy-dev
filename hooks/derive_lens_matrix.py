#!/usr/bin/env python3
"""
derive_lens_matrix.py — deriva _core/LENS_RELATION_MATRIX.md dos blocos
`lens_relations:` dos 32 schemas de lente. (v1.132.0+)

O DAG e derivado do Portal (DAG_DERIVATION_CONTRACT); a matriz de relacao entre
lentes e derivada dos schemas pela MESMA doutrina: no reverse writes. A fonte da
verdade sao os blocos YAML em schemas/modeling/per-lens/lens-NN-schema.md; a
matriz e projecao read-only e NUNCA e editada a mao.

Stdlib-only, sem dependencia externa (mesma restricao de derive_dag.py).

Modos:
  (sem args)  regenera a matriz e a grava
  --check     falha (exit 1) se a matriz em disco != generate(schemas)
  --self-test roda as sondas internas
"""
import re, glob, os, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SCHEMA_GLOB = os.path.join(ROOT, "schemas", "modeling", "per-lens", "lens-*-schema.md")
MATRIX = os.path.join(ROOT, "_core", "LENS_RELATION_MATRIX.md")

WAVE_OF = {24:0,2:0,15:0, 20:1,28:1,16:1, 1:2,4:2,11:2, 22:3,14:3,3:3,27:3,
           10:4,12:4,9:4, 5:5,31:5,6:5,7:5,29:5, 13:6,21:6,17:6,
           23:7,25:7,19:7, 8:8,18:8,26:8,30:8,32:8}

# ---------------------------------------------------------------- parse

def _block(text):
    """Extrai o bloco ```yaml ... ``` que comeca com `lens_relations:`."""
    m = re.search(r"```yaml\n(lens_relations:\n.*?)```", text, re.S)
    return m.group(1) if m else None

def _entries(block, key):
    """Le a lista `key:` de um bloco. Formato fixo: '  - endpoint: X' + campos."""
    m = re.search(r"^  %s:\n((?:    - .*\n(?:      .*\n)*)*)" % key, block, re.M)
    if not m or not m.group(1).strip():
        return []
    out = []
    cur = None
    for line in m.group(1).split("\n"):
        if line.startswith("    - "):
            if cur: out.append(cur)
            cur = {}
            line = line[6:]
        elif line.startswith("      "):
            line = line[6:]
        else:
            continue
        mm = re.match(r'(\w+):\s*"?(.*?)"?\s*$', line)
        if mm and cur is not None:
            cur[mm.group(1)] = mm.group(2)
    if cur: out.append(cur)
    return out

def parse():
    lenses = {}
    for f in sorted(glob.glob(SCHEMA_GLOB)):
        n = int(re.search(r"lens-(\d+)-schema", f).group(1))
        text = open(f, encoding="utf-8").read()
        b = _block(text)
        if b is None:
            raise SystemExit("FALHA: lens-%02d-schema.md sem bloco `lens_relations:`" % n)
        lenses[n] = {"feeds": _entries(b, "feeds"), "fed_by": _entries(b, "fed_by")}
    return lenses

# ---------------------------------------------------------------- checks

def reciprocity(lenses):
    """Arestas lente->lente declaradas por um lado e nao pelo outro."""
    feeds = {n: {e["endpoint"] for e in d["feeds"] if e["endpoint"].startswith("lens-")}
             for n, d in lenses.items()}
    fed = {n: {e["endpoint"] for e in d["fed_by"] if e["endpoint"].startswith("lens-")}
           for n, d in lenses.items()}
    def num(s): return int(s.split("-")[1])
    broken = []
    for n, ds in feeds.items():
        for d in ds:
            if num(d) in fed and ("lens-%02d" % n) not in fed[num(d)]:
                broken.append(("lens-%02d" % n, d, "downstream_only"))
    for n, us in fed.items():
        for u in us:
            if num(u) in feeds and ("lens-%02d" % n) not in feeds[num(u)]:
                broken.append((u, "lens-%02d" % n, "upstream_only"))
    return sorted(set(broken))

# ---------------------------------------------------------------- render

def render(lenses):
    edges = []
    for n in sorted(lenses):
        for e in lenses[n]["feeds"]:
            edges.append(("lens-%02d" % n, e["endpoint"], e.get("note", ""), e.get("provenance", "")))
    lens_edges = [e for e in edges if e[1].startswith("lens-")]
    ext_edges = [e for e in edges if not e[1].startswith("lens-")]
    brk = reciprocity(lenses)

    L = []
    L.append("# Matriz de Relação entre Lentes — artefato DERIVADO (v1.132.0+)")
    L.append("")
    L.append("> **NÃO EDITE ESTE ARQUIVO.** Ele é gerado por `python3 hooks/derive_lens_matrix.py`")
    L.append("> a partir dos blocos `lens_relations:` dos 32 schemas de lente")
    L.append("> (`schemas/modeling/per-lens/lens-NN-schema.md`), que são a **fonte da verdade**.")
    L.append("> Mesma doutrina do DAG (`_core/DAG_DERIVATION_CONTRACT.md`): *no reverse writes*.")
    L.append("> Edição manual é detectada por `--check` como `lens_matrix_not_derived`.")
    L.append("")
    L.append("**Para que serve.** Uma lente precisa saber **de quem herda** e **quem herda dela**")
    L.append("antes de modelar — e a onda precisa saber a ordem interna que essas arestas impõem.")
    L.append("Até a v1.131.0 essa relação existia só em prosa, declarada nos dois lados")
    L.append("independentemente, e **57% das arestas divergiam entre eles**.")
    L.append("")
    L.append("---")
    L.append("")
    L.append("## Sumário")
    L.append("")
    L.append("| Métrica | Valor |")
    L.append("|---|---|")
    L.append("| Lentes | %d |" % len(lenses))
    L.append("| Arestas lente → lente | %d |" % len(lens_edges))
    L.append("| Arestas para fora do conjunto de lentes | %d |" % len(ext_edges))
    L.append("| Arestas sem reciprocidade | **%d** |" % len(brk))
    L.append("")
    L.append("## Arestas por lente de origem")
    L.append("")
    L.append("| Origem | Onda | Destino | Onda | Proveniência | Nota |")
    L.append("|---|---|---|---|---|---|")
    for src, dst, note, prov in sorted(edges):
        sw = WAVE_OF.get(int(src.split("-")[1]), "—")
        dw = WAVE_OF.get(int(dst.split("-")[1]), "—") if dst.startswith("lens-") else "—"
        L.append("| `%s` | %s | `%s` | %s | %s | %s |" % (src, sw, dst, dw, prov or "—", note or "—"))
    L.append("")
    L.append("## Arestas intra-onda (a ordem interna que cada onda herda)")
    L.append("")
    L.append("| Onda | Origem | Destino |")
    L.append("|---|---|---|")
    intra = []
    for src, dst, _n, _p in sorted(edges):
        if not dst.startswith("lens-"): continue
        a, b = int(src.split("-")[1]), int(dst.split("-")[1])
        if WAVE_OF.get(a) is not None and WAVE_OF.get(a) == WAVE_OF.get(b):
            intra.append((WAVE_OF[a], src, dst))
    if intra:
        for w, s, d in sorted(intra):
            L.append("| %d | `%s` | `%s` |" % (w, s, d))
    else:
        L.append("| — | — | *nenhuma aresta intra-onda declarada* |")
    L.append("")
    L.append("> Aresta intra-onda é a que **ordena as lentes dentro de uma mesma rodada**.")
    L.append("> Onda sem aresta intra-onda tem lentes mutuamente independentes — o que é")
    L.append("> informação, não ausência.")
    L.append("")
    L.append("## Arestas sem reciprocidade")
    L.append("")
    if brk:
        L.append("Declaradas por um lado e não pelo outro. `downstream_only` = a origem declara")
        L.append("`feeds` e o destino não declara `fed_by`; `upstream_only` = o inverso.")
        L.append("")
        L.append("| Origem | Destino | Lado que declara |")
        L.append("|---|---|---|")
        for a, b, k in brk:
            L.append("| `%s` | `%s` | %s |" % (a, b, k))
    else:
        L.append("Nenhuma. Toda aresta lente → lente é declarada pelos dois lados.")
    L.append("")
    return "\n".join(L) + "\n"

# ---------------------------------------------------------------- self-test

def self_test():
    ok = True
    sample = ('lens_relations:\n'
              '  lens: 1\n'
              '  feeds:\n'
              '    - endpoint: "lens-04"\n'
              '      note: "eventos viram cenarios"\n'
              '      provenance: "both_sides"\n'
              '  fed_by:\n'
              '    - endpoint: "briefing"\n'
              '      provenance: "both_sides"\n')
    f = _entries(sample, "feeds")
    if not (len(f) == 1 and f[0]["endpoint"] == "lens-04" and f[0]["note"] == "eventos viram cenarios"):
        print("(a) FALHA: parse de feeds", f); ok = False
    b = _entries(sample, "fed_by")
    if not (len(b) == 1 and b[0]["endpoint"] == "briefing"):
        print("(b) FALHA: parse de fed_by", b); ok = False
    # lista vazia nao pode virar entrada fantasma
    if _entries('lens_relations:\n  lens: 9\n  feeds:\n  fed_by:\n', "feeds") != []:
        print("(c) FALHA: lista vazia produziu entrada"); ok = False
    # reciprocidade: o detector precisa ACHAR o caso quando ele existe
    #   (contra-teste do discriminador, INSTRUMENT_CONTRACT §5) — um detector de
    #   assimetria que nunca acusa e indistinguivel de um que nao roda.
    quebrado = {1: {"feeds": [{"endpoint": "lens-04"}], "fed_by": []},
                4: {"feeds": [], "fed_by": []}}
    if len(reciprocity(quebrado)) != 1:
        print("(d) FALHA: assimetria plantada nao foi detectada"); ok = False
    inteiro = {1: {"feeds": [{"endpoint": "lens-04"}], "fed_by": []},
               4: {"feeds": [], "fed_by": [{"endpoint": "lens-01"}]}}
    if reciprocity(inteiro) != []:
        print("(e) FALHA: par reciproco acusado indevidamente"); ok = False
    print("derive_lens_matrix self-test: %s — (a)(b) parse de feeds/fed_by, "
          "(c) lista vazia nao vira fantasma, (d) assimetria plantada E detectada, "
          "(e) par reciproco sai calado" % ("OK" if ok else "FALHOU"))
    return 0 if ok else 1

# ---------------------------------------------------------------- main

def main():
    if "--self-test" in sys.argv:
        return self_test()
    lenses = parse()
    novo = render(lenses)
    if "--check" in sys.argv:
        rc = 0
        if not os.path.exists(MATRIX):
            print("lens_matrix_not_derived: %s nao existe" % MATRIX); return 1
        atual = open(MATRIX, encoding="utf-8").read()
        if atual != novo:
            print("lens_matrix_not_derived: a matriz em disco diverge de generate(schemas).")
            print("  cura: python3 hooks/derive_lens_matrix.py")
            rc = 1
        # Reciprocidade e TAUTOLOGIA da relacao: se A alimenta B, B E alimentada
        # por A. Assimetria e sempre omissao de um dos lados, nunca um estado
        # legitimo — por isso bloqueia, e nao apenas informa.
        brk = reciprocity(lenses)
        if brk:
            print("lens_relation_unresolvable: %d aresta(s) declarada(s) por um lado so." % len(brk))
            for a, b, k in brk:
                print("  %s -> %s (%s)" % (a, b, k))
            print("  cura: declarar a contraparte no schema do outro lado.")
            rc = 1
        if rc == 0:
            print("derive_lens_matrix --check: ok — matriz == generate(schemas), reciprocidade fechada")
        return rc
    open(MATRIX, "w", encoding="utf-8").write(novo)
    brk = reciprocity(lenses)
    print("matriz derivada: %d lentes, %d arestas sem reciprocidade" % (len(lenses), len(brk)))
    return 0

if __name__ == "__main__":
    sys.exit(main())
