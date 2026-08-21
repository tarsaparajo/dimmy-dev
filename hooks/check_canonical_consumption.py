#!/usr/bin/env python3
"""check_canonical_consumption — o censo da matriz de consumo canonico (v1.158.0).

A tabela de topicos do `/canonize` e a FONTE declarada (v1.90.0+) e a auditoria
v1.158.0 mediu o que a prosa sozinha nao segurou: 4 listas divergentes dentro
do proprio wave-reviewer (12/7/4/17), 2 findings prometidos sem emissor, 6
topicos com lente cobrada sem passo de leitura (zero mencoes — o falso-positivo
estrutural que o §5.12:325 proibe), e 2 celulas da propria tabela contradizendo
as exclusoes declaradas da Categoria AA. As Categorias AC e AA do
/plugin-coherence-check ja PROMETIAM este censo (v1.90.0/v1.70.0) — como prosa
de skill, sem forma executavel; este hook e a forma executavel, no caminho do
fecho de release (BUMP_PROTOCOL §6).

QUATRO PLANOS, todos estrutura x estrutura (DETECTOR_COMPARISON_INVARIANT):
  P1  bloco `canonical_consumption:` <-> tabela "Canonical topics suportados"
      (mesmo arquivo; drift entre os dois e impossivel de nao ver);
  P2  finding declarado <-> EMISSOR: nome presente na secao 5.12 do
      wave-reviewer E no enum do wave-review-schema (emitter: wave_reviewer);
      nos DOIS agentes de gate (emitter: gates);
  P3  toda lente listada em consumers[] <-> passo de leitura no agente da
      lente (a string `core/{folder}` no arquivo — string x arquivo);
  P4  linha sem finding <-> `exclusion_reason` nao-vazia (exclusao DECLARADA,
      nunca por omissao).

Anti-vacuidade: >=20 topicos no bloco, >=30 pares (topico, lente), e um piso
NOMINAL de topicos que nao se satisfaz por acidente. Exit 0 = verde; 2 =
divergencia; 3 = universo ilegivel (vacuidade — nunca verde).
"""
from __future__ import annotations

import glob
import os
import re
import sys

RAIZ = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
CANONIZE = os.path.join(RAIZ, "skills", "canonize", "SKILL.md")
WAVE_REVIEWER = os.path.join(RAIZ, "agents", "quality", "wave-reviewer.md")
WAVE_SCHEMA = os.path.join(RAIZ, "schemas", "quality", "wave-review-schema.md")
GATES = (
    os.path.join(RAIZ, "agents", "modeling", "gate-architecture",
                 "architecture-gate.md"),
    os.path.join(RAIZ, "agents", "modeling", "gate-stack", "stack-gate.md"),
)

MUST_HAVE = frozenset({
    "security", "devops_architecture", "data_vision", "compliance",
    "harness_design", "system_planes", "wireframes", "ontology",
})


def _ler(path):
    try:
        with open(path, encoding="utf-8", errors="replace") as fh:
            return fh.read()
    except OSError:
        return ""


def tabela_topicos(texto):
    """Os topicos da tabela humana — o MESMO parse do motor
    (`brain_rebuild.declared_canonical_topics`, v1.147.0); duplicado aqui de
    proposito: este hook e standalone e o (bo) do motor ja prova que o parse
    enxerga a tabela."""
    marca = "## Canonical topics suportados"
    if marca not in texto:
        return set()
    bloco = texto[texto.index(marca):]
    corte = bloco.find("\n## ", 10)
    if corte > 0:
        bloco = bloco[:corte]
    out = set()
    for linha in bloco.splitlines():
        if not linha.startswith("|"):
            continue
        celulas = linha.split("|")
        if len(celulas) < 2:
            continue
        for m in re.finditer(r"`([a-z][a-z0-9_]{3,})`", celulas[1]):
            out.add(m.group(1))
    return out


def bloco_maquina(texto):
    """As entradas de `canonical_consumption:` -> lista de dicts."""
    m = re.search(r"^canonical_consumption:\s*$", texto, re.M)
    if not m:
        return []
    corpo = texto[m.end():]
    fim = corpo.find("```")
    if fim > 0:
        corpo = corpo[:fim]
    entradas, atual = [], None
    for linha in corpo.splitlines():
        mt = re.match(r"^  - topic:\s*(\S+)", linha)
        if mt:
            atual = {"topic": mt.group(1), "folder": None, "consumers": [],
                     "finding": None, "exclusion_reason": None}
            entradas.append(atual)
            continue
        if atual is None:
            continue
        mf = re.match(r"^    folder:\s*(\S+)", linha)
        if mf:
            atual["folder"] = None if mf.group(1) == "null" else mf.group(1)
            continue
        mc = re.match(r"^    consumers:\s*\[(.*)\]\s*$", linha)
        if mc:
            for item in re.finditer(
                    r"\{lens:\s*(\d+),\s*role:\s*(\w+),\s*gated:\s*(\w+)\}",
                    mc.group(1)):
                atual["consumers"].append({
                    "lens": int(item.group(1)), "role": item.group(2),
                    "gated": item.group(3) == "true"})
            continue
        mg = re.match(r"^    finding:\s*\{name:\s*(\w+),\s*severity:\s*(\w+),"
                      r"\s*emitter:\s*(\w+)\}", linha)
        if mg:
            atual["finding"] = {"name": mg.group(1), "severity": mg.group(2),
                                "emitter": mg.group(3)}
            continue
        mx = re.match(r'^    exclusion_reason:\s*"(.+)"\s*$', linha)
        if mx:
            atual["exclusion_reason"] = mx.group(1)
    return entradas


def secao_512(texto):
    """O corpo do §5.12 do wave-reviewer (o Mapeamento canonico)."""
    m = re.search(r"^#### 5\.12 canonical_core_consumption", texto, re.M)
    if not m:
        return ""
    corpo = texto[m.start():]
    m2 = re.search(r"^#### 5\.1[013-9]", corpo[10:], re.M)
    return corpo[:m2.start() + 10] if m2 else corpo


def lens_agent_file(n):
    fs = glob.glob(os.path.join(
        RAIZ, "agents", "modeling", "wave-*", f"lens-{n:02d}-*.md"))
    return fs[0] if len(fs) == 1 else None


def censo(entradas, topicos_tabela, texto_512, texto_schema, textos_gates,
          lens_reader=None):
    """Os quatro planos, puros — recebem estruturas, devolvem divergencias.
    `lens_reader(n)` -> conteudo do agente da lente (injetavel p/ contraprova).
    """
    div = []
    no_bloco = {e["topic"] for e in entradas}
    for t in sorted(topicos_tabela - no_bloco):
        div.append(f"P1: topico `{t}` na TABELA e fora do bloco-maquina")
    for t in sorted(no_bloco - topicos_tabela):
        div.append(f"P1: topico `{t}` no bloco-maquina e fora da TABELA")
    for e in entradas:
        f = e.get("finding")
        if f:
            nome = f["name"]
            if f["emitter"] == "wave_reviewer":
                if nome not in texto_512:
                    div.append(f"P2: `{nome}` ({e['topic']}) ausente do "
                               "mapeamento §5.12 do wave-reviewer")
                if nome not in texto_schema:
                    div.append(f"P2: `{nome}` ({e['topic']}) ausente do "
                               "enum do wave-review-schema")
            elif f["emitter"] == "gates":
                for i, tg in enumerate(textos_gates):
                    if nome not in tg:
                        div.append(f"P2: `{nome}` ({e['topic']}) ausente do "
                                   f"gate #{i + 1}")
            else:
                div.append(f"P2: emitter desconhecido `{f['emitter']}` "
                           f"({e['topic']})")
        else:
            if not (e.get("exclusion_reason") or "").strip():
                div.append(f"P4: `{e['topic']}` sem finding E sem "
                           "exclusion_reason — exclusao por omissao")
        pasta = e.get("folder")
        if pasta and f:
            for c in e["consumers"]:
                conteudo = (lens_reader or (lambda n: _ler(
                    lens_agent_file(n) or "")))(c["lens"])
                if not conteudo:
                    div.append(f"P3: agente da lente {c['lens']:02d} "
                               f"({e['topic']}) nao resolvido")
                elif f"core/{pasta}" not in conteudo:
                    div.append(
                        f"P3: lente {c['lens']:02d} cobrada por "
                        f"`{e['topic']}` sem passo de leitura (`core/{pasta}` "
                        "ausente do agente) — o falso-positivo estrutural "
                        "que o §5.12:325 proibe")
    return div


def main(argv):
    if "--self-test" in argv:
        return self_test()
    canonize = _ler(CANONIZE)
    entradas = bloco_maquina(canonize)
    topicos = tabela_topicos(canonize)
    pares = sum(len(e["consumers"]) for e in entradas)
    if len(entradas) < 20 or len(topicos) < 20 or pares < 30 \
            or not MUST_HAVE <= {e["topic"] for e in entradas}:
        sys.stderr.write(
            "check_canonical_consumption: UNIVERSO ILEGIVEL — bloco="
            f"{len(entradas)} tabela={len(topicos)} pares={pares} "
            f"must_have_faltando={sorted(MUST_HAVE - {e['topic'] for e in entradas})}. "
            "Vacuidade nunca e verde.\n")
        return 3
    div = censo(entradas, topicos, secao_512(_ler(WAVE_REVIEWER)),
                _ler(WAVE_SCHEMA), tuple(_ler(g) for g in GATES))
    if div:
        sys.stderr.write("check_canonical_consumption: "
                         f"{len(div)} divergencia(s):\n")
        for d in div:
            sys.stderr.write(f"  - {d}\n")
        return 2
    print(f"check_canonical_consumption: ok — {len(entradas)} topicos, "
          f"{pares} pares (topico, lente), 4 planos fechados "
          f"(bloco==tabela; findings com emissor no §5.12+enum/gates; "
          f"toda lente cobrada tem passo; exclusoes com razao).")
    return 0


def self_test():
    """Contraprovas do discriminador (INSTRUMENT_CONTRACT §6-bis)."""
    ent = [{"topic": "security", "folder": "security",
            "consumers": [{"lens": 16, "role": "primary", "gated": False}],
            "finding": {"name": "security_canonical_not_consulted",
                        "severity": "critical", "emitter": "wave_reviewer"},
            "exclusion_reason": None}]
    tab = {"security"}
    s512 = "bla security_canonical_not_consulted bla"
    schema = "security_canonical_not_consulted"
    ler_ok = lambda n: "passo com core/security aqui"
    base = censo(ent, tab, s512, schema, (), lens_reader=ler_ok)
    if base:
        print(f"[self-test] FALHA — estado integro acusado: {base}",
              file=sys.stderr)
        return 1
    # (a) P1 nos dois sentidos
    d = censo(ent, tab | {"fantasma_x"}, s512, schema, (), lens_reader=ler_ok)
    if not any("P1" in x and "fantasma_x" in x for x in d):
        print("[self-test] FALHA (a) — topico fantasma na tabela nao acusado",
              file=sys.stderr)
        return 1
    d = censo(ent + [{"topic": "orfao_y", "folder": None, "consumers": [],
                      "finding": None, "exclusion_reason": "r"}],
              tab, s512, schema, (), lens_reader=ler_ok)
    if not any("P1" in x and "orfao_y" in x for x in d):
        print("[self-test] FALHA (a) — topico so no bloco nao acusado",
              file=sys.stderr)
        return 1
    # (b) P2: finding sem emissor no §5.12 / no enum
    d = censo(ent, tab, "sem nada", schema, (), lens_reader=ler_ok)
    if not any("P2" in x and "5.12" in x for x in d):
        print("[self-test] FALHA (b) — finding fora do §5.12 nao acusado",
              file=sys.stderr)
        return 1
    d = censo(ent, tab, s512, "outro enum", (), lens_reader=ler_ok)
    if not any("P2" in x and "enum" in x for x in d):
        print("[self-test] FALHA (b) — finding fora do enum nao acusado",
              file=sys.stderr)
        return 1
    # (c) P3: lente cobrada sem passo
    d = censo(ent, tab, s512, schema, (),
              lens_reader=lambda n: "agente sem o passo")
    if not any("P3" in x for x in d):
        print("[self-test] FALHA (c) — lente sem passo de leitura nao "
              "acusada (o proprio defeito medido: lens-24 com 7 mencoes a um "
              "tema e ZERO a outro no mesmo arquivo)", file=sys.stderr)
        return 1
    # (d) P4: exclusao por omissao
    d = censo([{"topic": "t", "folder": None, "consumers": [],
                "finding": None, "exclusion_reason": "  "}],
              {"t"}, "", "", (), lens_reader=ler_ok)
    if not any("P4" in x for x in d):
        print("[self-test] FALHA (d) — exclusao vazia nao acusada",
              file=sys.stderr)
        return 1
    # (e) o parser enxerga o bloco REAL (anti-vacuidade do proprio teste)
    reais = bloco_maquina(_ler(CANONIZE))
    if len(reais) < 20:
        print(f"[self-test] FALHA (e) — parser leu {len(reais)} entradas do "
              "bloco real (piso 20); um censo verde sobre parser cego e o "
              "detector medindo o proprio ponto cego", file=sys.stderr)
        return 1
    print("[self-test] OK — (a) P1 bidirecional; (b) P2 §5.12 e enum; "
          "(c) P3 lente sem passo (o defeito medido); (d) P4 exclusao vazia; "
          f"(e) parser enxerga o bloco real ({len(reais)} entradas).")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
