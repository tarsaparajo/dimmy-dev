#!/usr/bin/env python3
"""derive_dag.py — deriva _core/DECISION_AXES_BY_LENS.md dos 32 axis-cross.md do Portal.

Fonte da verdade: _core/MODELING_PORTAL/core/lens-NN-*/axis-cross.md.
Contrato canonico: _core/DAG_DERIVATION_CONTRACT.md (regra 1a-col=Eixo, verbatim, coluna Nota, frame).
Runtime: Python 3 stdlib apenas (zero dependencia externa; sem PyYAML — frontmatter por regex).
Invocado por: agents/transversal/dag-derive.md (skill /derive-dag).
Modos: `rebuild` (deriva + human-gate no three-way diff; --apply para escrever apos revisao),
        `check` (dry-run; exit 0 se DAG == generate(Portal), exit 2 se divergente).
Principio "no reverse writes": o DAG e projecao read-only; editar eixo = editar o axis-cross + rebuild."""
import re, glob, os

ROOT = os.environ.get("DIMMY_ROOT") or os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
PORTAL = os.path.join(ROOT, "_core/MODELING_PORTAL/core")

# ---- frame: canonical short lens header names (with DAG suffixes) ----
LENS_HDR = {
 24:"Posicionamento e Narrativa de Produto",2:"Modelagem de Requisitos",15:"Oportunidades",
 20:"Governanca e Compliance",28:"Privacy Engineering",16:"Riscos e Guardrails",
 1:"Modelagem de Dominio",4:"Modelagem de Comportamento",11:"Eventos e Causalidade",
 22:"Sistemas (Arquitetura de Referencia)",14:"Acoplamento",3:"Modelagem de Dados",
 27:"Times e Topologia Organizacional",10:"Estrutural e Semantica (MDA)",12:"Integracoes",
 9:"Variabilidade e Configuracao",5:"Modelagem de Experiencia",
 31:"Superficies de Cliente, Distribuicao e Ciclo de Vida",6:"UI Macro",7:"Componentes",
 29:"Knowledge Management e Conteudo",13:"Orquestracao",21:"Harness Engineering (AI/Agentic)",
 17:"Observabilidade",23:"Plataforma e Infraestrutura de Execucao",
 25:"Release Engineering e Entrega Continua",19:"Custo e Unit Economics",
 32:"Static Code Quality (v1.23.0+, lente NOVA)",8:"Testes e Validacao",18:"Evolucao",
 26:"Dados de Produto e Experimentacao",30:"Suporte, Operacao Humana e Success",
}
WAVE_HDR = {0:"Enquadramento",1:"Restricoes Externas",2:"Nucleo Semantico do Produto",
 3:"Estrutura",4:"Abstracoes e Fronteiras",5:"Experiencia",6:"Execucao",
 7:"Plataforma e Economia",8:"Validacao e Continuidade"}
WAVE_ORDER = {0:[24,2,15],1:[20,28,16],2:[1,4,11],3:[22,14,3,27],4:[10,12,9],
 5:[5,31,6,7,29],6:[13,21,17],7:[23,25,19],8:[8,18,26,30,32]}
# per-lens opening blockquote (frame)
LENS_BLOCKQUOTE = {
 32:"> Cobre metricas ESTATICAS de qualidade de codigo (medidas no source sem rodar). Distinta da Lente 8 (Tests) que cobre metricas DINAMICAS (coverage, mutation testing — exigem execucao). Mutation testing e coverage permanecem na Lente 8.",
}
# per-wave opening blockquote (frame)
WAVE_BLOCKQUOTE = {
 5:'> **Nota canonica sobre i18n (v1.0.0+).** O eixo "Estrategia de internacionalizacao" da Lente 5 e o eixo "Internacionalizacao" da Lente 29 sao **pre-decididos** pelo bloco `metadata.yaml#product_locales` (capturado no `project-init`). O `decision-axes-gate` da Onda 5 apresenta a decisao herdada do metadata como input pre-fechado, derivando a opcao do framework a partir de `len(supported)`: 1 locale -> `single-locale`; 2+ locales -> `multi-locale com fallback`; quando o briefing/onda 0 captura `adaptacao cultural por mercado` -> `+ adaptacao cultural`. O usuario pode **refinar dentro do escopo herdado** (ex.: declarar bounded context que demanda adaptacao cultural enquanto outros operam em multi-locale uniforme), mas **nao reabre** a decisao de quantidade/identidade de locales sem editar `metadata.product_locales` primeiro. Reabertura silenciosa do eixo na branch e detectada como `dag_drift_from_canonical` pelo `wave-reviewer`.',
}

PREAMBLE = """# Eixos de Decisao por Lente

**Tipo:** Catalogo canonico (DAG canonico do plugin) — **artefato DERIVADO (v1.35.0+)**.
**Fonte da verdade:** `_core/MODELING_PORTAL/core/lens-NN-{slug}/axis-cross.md` (32 arquivos). Este arquivo e GERADO por `/derive-dag` a partir deles + o frame de `_core/DAG_DERIVATION_CONTRACT.md`. **NAO editar a mao** — editar o `axis-cross.md` da lente e rodar `/derive-dag rebuild`.
**Gerado por:** `agents/transversal/dag-derive.md` (modo `rebuild`).
**Consumidores:** `decision-axes-gate.md`, skill `/dag`, 32 agentes de lente (input estruturado).
**Contrato de derivacao:** `_core/DAG_DERIVATION_CONTRACT.md`. Protocolo: `_core/PROTOCOLO_SINCRONIA_BIDIRECIONAL_PORTAL_DAG.md`.

---

## Como ler

Cada lente lista seus **eixos de decisao**. Cada eixo tem:
- **Nome** — sintese do eixo.
- **Opcoes** — posicoes possiveis extraidas literalmente do Portal.
- **Nota** (quando aplicavel) — prosa explicativa do eixo, absorvida do `axis-cross.md`.

O agente `decision-axes-gate` apresenta cada eixo ao usuario com:
- Recomendacao + risco + trade-offs ancorados no briefing/ondas anteriores.
- Captura de escolha humana (human-gate).
- Saida estruturada em `_dag.md` da onda corrente.

A lente correspondente recebe `_dag.md` como input e modela **dentro** das opcoes escolhidas."""

ARCH_GATE = """## Architecture Decision Gate (entre Onda 1 e Onda 2)

> O Gate decide **eixos transversais arquiteturais** (estilo arquitetural, topologia, mapa de superficies, AI posture, organizacao de codigo). Esses eixos NAO sao decididos no DAG das ondas — sao decididos no Architecture Gate. Ver `agents/modeling/gate-architecture/architecture-gate.md` e `_core/STRATEGIC_ARCHITECTURAL_CHOICES.md`."""

STACK_GATE = """## Stack Decision Gate (entre Onda 7 e Onda 8)

> O Gate decide **escolhas de tecnologia concreta** (provedor de cloud, framework por superficie, banco especifico, broker, ferramentas de CI/CD, observabilidade, vector store, provedor de LLM). NAO sao decididos no DAG das ondas. Ver `agents/modeling/gate-stack/stack-gate.md`."""

TRAILER = """## Phase 2 (pos-Stack Gate) — Lentes que reabrem com stack concreta

> O DAG da Phase 2 **herda** o `_dag.md` da Fase 1 da mesma lente. As mesmas escolhas valem; o que muda e a **materializacao concreta** com a stack travada no Stack Gate. Eixos exclusivos de tecnologia concreta sao decididos no Stack Gate, nao no DAG.

Lentes com Phase 2: 3, 7, 8, 10, 11, 12, 13, 17, 21, 22, 23, 25, 26, 31, 32 (15 lentes — ver `_core/MODELING_AND_STACK_PIPELINE.md`).

---

## Princípio de uso

Nem todo eixo precisa ser respondido com profundidade em todo projeto. O agente `decision-axes-gate` apresenta **recomendacao + risco + trade-offs** baseados no contexto, mas o usuario pode marcar eixo como "default" sem aprofundar — desde que registre a postura. Eixos marcados como "default" assumem a primeira opcao listada (ou a recomendacao do gate) como decisao implicita."""

def read(p):
    with open(p, encoding="utf-8") as f: return f.read()

def parse_axes(txt):
    lines=txt.splitlines(); axes=[]; i=0
    while i<len(lines):
        line=lines[i].strip()
        if line.startswith("|"):
            cells=[c.strip() for c in line.strip("|").split("|")]
            if cells and cells[0].lower()=="eixo":
                note_col = len(cells)>=3 and cells[2].lower()=="nota"
                i+=1
                if i<len(lines) and re.match(r"^\s*\|[\s:\-|]+$", lines[i]): i+=1
                while i<len(lines) and lines[i].strip().startswith("|"):
                    d=[c.strip() for c in lines[i].strip().strip("|").split("|")]
                    if len(d)>=2 and not re.match(r"^[\s:\-]+$", d[0]):
                        name=re.sub(r"^\*\*(.*)\*\*$",r"\1",d[0]).strip()
                        opts=d[1]   # col1 verbatim (contrato R2/R4 — a celula ja vem trimada pela linha 103; sem strip adicional)
                        nt=d[2].strip() if (note_col and len(d)>=3 and d[2].strip()) else None
                        axes.append((name,opts,nt))
                    i+=1
                continue
        i+=1
    return axes

def bullet(name,opts,nt):
    return f"- **{name}:** {opts} — {nt}" if nt else f"- **{name}:** {opts}."

def lens_bullets():
    out={}
    for d in sorted(glob.glob(os.path.join(PORTAL,"lens-*"))):
        ax=os.path.join(d,"axis-cross.md")
        if not os.path.exists(ax): continue
        txt=read(ax)
        n=int(re.search(r"^lens_number:\s*(\d+)",txt,re.M).group(1))
        out[n]=[bullet(*a) for a in parse_axes(txt)]
    return out

def generate():
    lb=lens_bullets()
    parts=[PREAMBLE, "", "---", ""]
    for w in range(9):
        parts.append(f"## Onda {w} — {WAVE_HDR[w]}")
        parts.append("")
        if w in WAVE_BLOCKQUOTE:
            parts.append(WAVE_BLOCKQUOTE[w]); parts.append("")
        order=WAVE_ORDER[w]
        for li,n in enumerate(order):
            parts.append(f"### Lente {n} — {LENS_HDR[n]}")
            if n in LENS_BLOCKQUOTE:
                parts.append("")
                parts.append(LENS_BLOCKQUOTE[n])
                parts.append("")
            parts.extend(lb[n])
            if li < len(order)-1:
                parts.append("")   # blank line between lenses
        parts.append("---")
        parts.append("")
        if w==1: parts.append(ARCH_GATE); parts.append(""); parts.append("---"); parts.append("")
        if w==7: parts.append(STACK_GATE); parts.append(""); parts.append("---"); parts.append("")
    parts.append(TRAILER)
    return "\n".join(parts)+"\n"

def three_way(generated, current):
    """Return (added, removed, changed) axis bullets between current and generated,
    ignoring blank-line-only differences. Used to surface dag_corrected_from_portal."""
    def bullets(txt):
        out={}; cur=None
        for line in txt.splitlines():
            m=re.match(r"^### Lente (\d+)",line)
            if m: cur=int(m.group(1)); out.setdefault(cur,[]); continue
            if line.startswith("## "): cur=None
            if cur is not None and line.startswith("- **"): out[cur].append(line.rstrip())
        return out
    g=bullets(generated); c=bullets(current); changes=[]
    def nm(b): return re.sub(r":\*\*.*","",re.sub(r"^- \*\*","",b)).strip()
    for n in sorted(set(list(g)+list(c))):
        gm={nm(x):x for x in g.get(n,[])}; cm={nm(x):x for x in c.get(n,[])}
        for k in gm:
            if k not in cm: changes.append((n,"ADDED",k,None,gm[k]))
            elif gm[k]!=cm[k]: changes.append((n,"CHANGED",k,cm[k],gm[k]))
        for k in cm:
            if k not in gm: changes.append((n,"REMOVED",k,cm[k],None))
    return changes

if __name__=="__main__":
    import sys
    mode = sys.argv[1] if len(sys.argv)>1 else "rebuild"
    out_path = os.path.join(ROOT,"_core/DECISION_AXES_BY_LENS.md")
    generated = generate()
    current = read(out_path) if os.path.exists(out_path) else ""
    changes = three_way(generated, current)
    def norm(t): return "\n".join(l for l in t.splitlines() if l.strip())
    content_equal = norm(generated)==norm(current)
    if mode=="check":
        print(f"[derive-dag check] content_equal={content_equal} changes={len(changes)}")
        for n,kind,axis,before,after in changes:
            print(f"  L{n} {kind}: {axis}")
            if before: print(f"     - {before[:160]}")
            if after:  print(f"     + {after[:160]}")
        sys.exit(0 if content_equal else 2)
    elif mode=="rebuild":
        if changes:
            print(f"[derive-dag rebuild] {len(changes)} dag_corrected_from_portal — HUMAN-GATE required before write:")
            for n,kind,axis,before,after in changes:
                print(f"  L{n} {kind}: {axis}")
            print("\nRe-run with `rebuild --apply` to write after review.")
            if "--apply" not in sys.argv: sys.exit(2)
        with open(out_path,"w",encoding="utf-8") as f: f.write(generated)
        print(f"[derive-dag rebuild] wrote {out_path} ({len(generated.splitlines())} lines)")
    else:
        sys.stderr.write("usage: derive_dag.py [rebuild|check] [--apply]\n"); sys.exit(1)
