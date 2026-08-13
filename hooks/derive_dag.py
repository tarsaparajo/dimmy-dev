#!/usr/bin/env python3
"""derive_dag.py — deriva _core/DECISION_AXES_BY_LENS.md dos 32 axis-cross.md do Portal.

Fonte da verdade: _core/MODELING_PORTAL/core/lens-NN-*/axis-cross.md.
Contrato canonico: _core/DAG_DERIVATION_CONTRACT.md (regra 1a-col=Eixo, verbatim, coluna Nota, frame).
Runtime: Python 3 stdlib apenas (zero dependencia externa; sem PyYAML — frontmatter por regex).
Invocado por: agents/transversal/dag-derive.md (skill /derive-dag).
Modos: `rebuild` (deriva + human-gate no three-way diff; --apply para escrever apos revisao),
        `check` (dry-run; exit 0 se DAG == generate(Portal) E frame == `wave:` frontmatter, exit 2 se divergente),
        `selftest` (auto-teste stdlib-only da logica de cross-check de ondas; exit 0/1).
Frame de ondas (WAVE_ORDER/WAVE_HDR) e AUTORIDADE; `check`/`rebuild` cross-checam o `wave:` frontmatter
dos 32 axis-cross contra o frame e FALHAM (finding wave_frontmatter_drift) na divergencia — frame e
frontmatter nunca driftam em silencio.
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

AXIS_INDEX = []   # v1.94.0 — {axis_id, lens, label, source}, preenchido por lens_bullets()


def slug_axis(rotulo):
    """Slug ASCII kebab-case do rotulo do eixo (identificador, nao prosa).

    Higiene de identificador do plugin: slugs sao ASCII sem acento porque
    alimentam chaves de indice; a PROSA segue UTF-8 (v1.61.0+).
    """
    import unicodedata
    s = unicodedata.normalize("NFKD", rotulo or "")
    s = "".join(c for c in s if not unicodedata.combining(c))
    s = re.sub(r"[^A-Za-z0-9]+", "-", s).strip("-").lower()
    return s or "sem-rotulo"


def axis_id_of(lens_number, rotulo):
    """`lens-{NN}.{axis-slug}` — a chave canonica da regra 15 (v1.78.0+).

    O id e derivado do PAR (lente, rotulo). Ele muda se o rotulo for
    reescrito — e por isso o indice carrega tambem `source`, o caminho do
    axis-cross que o originou: quando um rotulo e reescrito, o diff do indice
    mostra o par (id_velho -> id_novo) na MESMA fonte, e a reescrita deixa de
    ser indistinguivel de um eixo que sumiu e outro que nasceu.
    """
    return f"lens-{int(lens_number):02d}.{slug_axis(rotulo)}"


def lens_bullets():
    """Devolve (bullets_por_lente, findings).

    v1.74.0 — o extrator RECUSA o vazio suspeito. Ate aqui, uma lente sem
    axis-cross era pulada em silencio (`continue`) e uma lente cujo parse
    devolvesse zero eixos produzia lista vazia: **sucesso e fracasso tinham a
    mesma assinatura**. Um extrator escrito contra a forma A, aplicado a forma B,
    devolve zero — e zero e exatamente o que uma lente legitimamente sem eixos
    devolveria. Agora: arquivo ausente, `lens_number` ausente e extracao-zero
    sobre um arquivo que CONTEM tabela sao findings, nao resultados.
    """
    out, findings = {}, []
    # `lens_bullets()` e chamada mais de uma vez por execucao (generate() e a
    # coleta de findings). O indice e DERIVADO da mesma passada, entao ele
    # zera aqui — acumular entre chamadas produziria cada eixo N vezes, e um
    # indice com duplicatas nao serve para responder "este axis_id existe?".
    del AXIS_INDEX[:]
    expected = sorted({n for w in WAVE_ORDER.values() for n in w})
    seen = set()
    for d in sorted(glob.glob(os.path.join(PORTAL,"lens-*"))):
        ax=os.path.join(d,"axis-cross.md")
        if not os.path.exists(ax):
            findings.append(f"axis_source_missing: {os.path.basename(d)} sem "
                            f"axis-cross.md (a fonte da derivacao nao existe)")
            continue
        txt=read(ax)
        m=re.search(r"^lens_number:\s*(\d+)",txt,re.M)
        if not m:
            findings.append(f"lens_number_missing: {os.path.basename(d)}/"
                            f"axis-cross.md sem `lens_number` no frontmatter")
            continue
        n=int(m.group(1))
        seen.add(n)
        axes=parse_axes(txt)
        if not axes and re.search(r"(?m)^\s*\|", txt):
            findings.append(
                f"axis_extraction_zero: lente {n} — o axis-cross contem tabela "
                f"mas 0 eixos foram extraidos. Header de 1a coluna diferente de "
                f"`Eixo`? (regra R1 do DAG_DERIVATION_CONTRACT). Extracao de 0 "
                f"sobre um arquivo com tabela e ERRO, nunca resultado.")
        out[n]=[bullet(*a) for a in axes]
        # v1.94.0 — o INDICE de eixos, emitido ao lado dos bullets.
        # `axis_id` e canonico desde a v1.78.0, e ele so existia DENTRO da
        # prosa do `_dag.md` e do `axis-cross.md`: nao havia lugar de onde
        # resolve-lo mecanicamente. Consequencia direta — `deferred_axes[]`
        # (completeness-audit, solution-design, component-orchestration)
        # aponta para eixos, e **nada podia conferir se o eixo apontado
        # existe**: um deferral para um eixo inexistente e indistinguivel de
        # um deferral legitimo, e o campo prometia um laco que nunca fechava.
        for _rot, *_resto in axes:
            AXIS_INDEX.append({
                "axis_id": axis_id_of(n, _rot),
                "lens": n,
                "label": _rot,
                "source": os.path.relpath(ax, os.path.dirname(PORTAL)),
            })
    for n in expected:
        if n not in seen:
            findings.append(f"axis_source_missing: lente {n} esta no frame de "
                            f"ondas e nao produziu bullets (portal ausente ou "
                            f"ilegivel)")
    # v1.94.0 — `axis_id` e a CHAVE CANONICA (regra 15 do decision-axes-gate).
    # Duas linhas cujo id colide nao sao dois eixos: sao um eixo duplicado, ou
    # dois eixos que a chave nao consegue distinguir — e nos dois casos tudo
    # que aponta por `axis_id` (`deferred_axes[]`, cross-check aritmetico do
    # `_dag.md`) passa a apontar para uma ambiguidade. Achado, nunca silencio.
    vistos = {}
    for e in AXIS_INDEX:
        vistos.setdefault(e["axis_id"], []).append(e)
    for aid, itens in sorted(vistos.items()):
        if len(itens) > 1:
            rotulos = " | ".join(sorted({i["label"] for i in itens}))
            findings.append(
                f"axis_id_collision: `{aid}` e produzido por {len(itens)} "
                f"linhas da lente {itens[0]['lens']} ({rotulos}). A chave "
                f"canonica deixou de identificar — o que aponta por `axis_id` "
                f"passa a apontar para uma ambiguidade.")
    return out, findings

_LINT_SUFIXOS = ("strategy", "posture", "adoption", "usage", "detailed",
                 "primaria", "explicita", "canonical", "policy")
# Pares POSTURA/FERRAMENTA sao legitimamente distintos: o primeiro e agnostico
# (Fase 1), o segundo e selecao de produto (Stack Gate). A whitelist existe
# para nao transformar uma distincao correta em achado.
_LINT_WHITELIST = {"iac", "ci", "cd", "observability", "orm", "cache"}


def _lint_norm(rotulo):
    """Forma normalizada de um rotulo de eixo, para deteccao de quase-duplicata."""
    import unicodedata
    s = unicodedata.normalize("NFKD", rotulo or "")
    s = "".join(c for c in s if not unicodedata.combining(c)).lower()
    s = re.sub(r"\(v\d+\.\d+\.\d+\+?\)", " ", s)      # sufixo de versao
    s = re.sub(r"[^a-z0-9]+", " ", s).strip()
    palavras = [w for w in s.split() if w not in _LINT_SUFIXOS]
    return " ".join(sorted(palavras))


def lint_duplicated_axes():
    """Eixos quase-duplicados dentro da mesma lente (v1.99.0).

    O roster e 100% derivado e o contrato proibe edita-lo a mao — e **a
    derivacao e deterministica e nao detecta duplicata semantica**.

    Medido DUAS vezes, em rodadas independentes, com o mesmo numero: **21 eixos
    redundantes em 13 das 32 lentes**. O padrao dominante e `X` + `X (v1.13.0+)`
    — uma expansao de catalogo que anexou eixos **sem conferir contra o roster
    existente**. E **tres pares sao a mesma decisao em portugues e em ingles**:
    duas passadas de autoria, uma em cada idioma, nunca reconciliadas.

    O custo tem tres partes: **infla `total_axes`** (uma onda de 156 declarou 5
    repetidos, e a cobertura parece 3% maior); **cria risco de decisao
    contraditoria** (nada impede que `Postura lock-in` e `Lock-in posture`
    recebam decisoes DIFERENTES na mesma onda, e **nenhum detector compara
    eixos entre si**); e **consome atencao humana tres vezes** para produzir uma
    decisao.

    NAO funde automaticamente: reporta para quem escreveu o `axis-cross.md`
    decidir. Fusao automatica destruiria a distincao legitima postura/ferramenta.
    """
    achados = []
    por_lente = {}
    for e in AXIS_INDEX:
        por_lente.setdefault(e["lens"], []).append(e)
    for lens, itens in sorted(por_lente.items()):
        grupos = {}
        for e in itens:
            grupos.setdefault(_lint_norm(e["label"]), []).append(e)
        for norm, g in sorted(grupos.items()):
            if len(g) < 2:
                continue
            if norm in _LINT_WHITELIST:
                continue
            rot = " | ".join(sorted({x["label"] for x in g}))
            achados.append(
                f"axis_near_duplicate: lente {lens} tem {len(g)} eixos que "
                f"normalizam para `{norm}` ({rot}). Eles inflam `total_axes`, "
                f"podem receber decisoes CONTRADITORIAS na mesma onda (nenhum "
                f"detector compara eixos entre si) e consomem a atencao do "
                f"operador N vezes para produzir uma decisao. Decida no "
                f"`axis-cross.md` e rode `/derive-dag rebuild`.")
    return achados


def render_axis_index():
    """O indice plano de eixos — DERIVADO, como o proprio DAG.

    Existe para uma pergunta que nada respondia: **este `axis_id` existe?**
    `deferred_axes[]` aponta eixos desde que o campo foi criado, e sem um
    registro consultavel um deferral para eixo inexistente e **indistinguivel**
    de um deferral legitimo — o campo prometia fechar um laco e nao tinha com
    o que fecha-lo.
    """
    linhas = [
        "# DECISION_AXES_INDEX — indice plano de eixos (DERIVADO)",
        "",
        "> **Artefato 100% derivado.** Gerado por `/derive-dag` a partir dos",
        "> `axis-cross.md` do MODELING_PORTAL, junto com o proprio",
        "> `DECISION_AXES_BY_LENS.md`. **Nunca editado a mao** (principio",
        "> \"no reverse writes\" — `_core/DAG_DERIVATION_CONTRACT.md`).",
        "",
        "**Para que serve.** `axis_id` e canonico desde a v1.78.0 e vivia",
        "**apenas dentro da prosa** do DAG e dos axis-cross: nao havia lugar de",
        "onde resolve-lo mecanicamente. `deferred_axes[]` aponta eixos, e nada",
        "podia conferir se o eixo apontado **existe** — um deferral para eixo",
        "inexistente era indistinguivel de um deferral legitimo.",
        "",
        "**`source` e o que torna a reescrita de rotulo legivel.** O `axis_id`",
        "deriva do par (lente, rotulo); reescrever o rotulo muda o id. Com a",
        "fonte ao lado, o diff deste indice mostra o par `id_velho -> id_novo`",
        "**na mesma fonte** — e a reescrita deixa de parecer um eixo que sumiu",
        "somado a outro que nasceu.",
        "",
        f"**Total de eixos:** {len(AXIS_INDEX)}",
        "",
        "| axis_id | Lente | Rotulo | Fonte |",
        "|---|---:|---|---|",
    ]
    for e in sorted(AXIS_INDEX, key=lambda x: (x["lens"], x["axis_id"])):
        rot = (e["label"] or "").replace("|", "\\|")
        linhas.append(f"| `{e['axis_id']}` | {e['lens']} | {rot} | `{e['source']}` |")
    linhas.append("")
    return "\n".join(linhas)


def generate():
    lb, _findings = lens_bullets()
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
            parts.extend(lb.get(n, []))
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

def wave_membership_from_portal():
    """Le o campo `wave:` do frontmatter dos 32 axis-cross.md do Portal.
    Retorna (membership, missing_wave):
      membership: dict[int, set[int]]  -- wave_int -> set(lens_ints) declarada no frontmatter
      missing_wave: list[int]          -- lentes cujo axis-cross NAO tem campo `wave:`
    Espelha o parse de lens_bullets() (glob lens-*, read, lens_number por regex);
    stdlib-only, sem PyYAML (frontmatter por regex — mesma disciplina do resto do arquivo)."""
    membership={}; missing=[]
    for d in sorted(glob.glob(os.path.join(PORTAL,"lens-*"))):
        ax=os.path.join(d,"axis-cross.md")
        if not os.path.exists(ax): continue
        txt=read(ax)
        m=re.search(r"^lens_number:\s*(\d+)",txt,re.M)
        if not m: continue
        n=int(m.group(1))
        wm=re.search(r"^wave:\s*(\d+)",txt,re.M)
        if not wm:
            missing.append(n); continue
        membership.setdefault(int(wm.group(1)),set()).add(n)
    return membership, missing

def diff_membership(frame, membership, missing):
    """Comparacao pura (nao le disco) do `wave:` frontmatter do Portal contra o frame.
    frame:      dict[int, set[int]]  -- wave -> lentes (autoridade, de WAVE_ORDER)
    membership: dict[int, set[int]]  -- wave -> lentes (do frontmatter dos axis-cross)
    missing:    list[int]            -- lentes sem campo `wave:` no axis-cross
    Retorna lista de findings (strings ASCII). Prefixos:
      wave_frontmatter_missing: -- campo `wave:` ausente no axis-cross da lente
      wave_frontmatter_drift:   -- lente em onda diferente / ausente / fora do frame
    Fatorada para poder ser testada isolada (modo selftest)."""
    findings=[]
    frame_lens={}   # lens -> wave esperada pelo frame
    for w,lenses in frame.items():
        for n in lenses: frame_lens[n]=w
    portal_lens={}  # lens -> wave declarada no frontmatter
    for w,lenses in membership.items():
        for n in lenses: portal_lens[n]=w
    # 1. campo `wave:` ausente no axis-cross
    for n in sorted(missing):
        exp=frame_lens.get(n,"?")
        findings.append(f"wave_frontmatter_missing: lens {n} axis-cross has no `wave:` field (frame expects wave {exp})")
    # 2. lente do frame totalmente ausente do frontmatter (axis-cross faltando por completo)
    for n in sorted(frame_lens):
        if n not in portal_lens and n not in missing:
            findings.append(f"wave_frontmatter_drift: lens {n} expected in wave {frame_lens[n]} by frame but absent from Portal frontmatter")
    # 3. lente em onda diferente da do frame
    for n in sorted(portal_lens):
        if n in frame_lens and portal_lens[n]!=frame_lens[n]:
            findings.append(f"wave_frontmatter_drift: lens {n} in wave {portal_lens[n]} per frontmatter but frame assigns it to wave {frame_lens[n]}")
    # 4. lente no frontmatter mas nao no frame WAVE_ORDER
    for n in sorted(portal_lens):
        if n not in frame_lens:
            findings.append(f"wave_frontmatter_drift: lens {n} present in frontmatter (wave {portal_lens[n]}) but not in frame WAVE_ORDER")
    return findings

def check_wave_frontmatter():
    """Cross-check do `check`/`rebuild`: WAVE_ORDER/WAVE_HDR sao a AUTORIDADE (frame);
    esta funcao le o `wave:` frontmatter dos 32 axis-cross e FALHA na divergencia.
    Retorna lista de findings ASCII (vazia = frame e frontmatter batem byte a byte hoje).
    Impede drift silencioso: sem este cross-check, editar `wave:` de uma lente passaria
    despercebido (o gerador so le lens_number, nunca wave)."""
    frame={w:set(WAVE_ORDER[w]) for w in WAVE_ORDER}
    membership, missing = wave_membership_from_portal()
    return diff_membership(frame, membership, missing)

if __name__=="__main__":
    import sys
    mode = sys.argv[1] if len(sys.argv)>1 else "rebuild"
    out_path = os.path.join(ROOT,"_core/DECISION_AXES_BY_LENS.md")
    generated = generate()
    current = read(out_path) if os.path.exists(out_path) else ""
    changes = three_way(generated, current)
    def norm(t): return "\n".join(l for l in t.splitlines() if l.strip())
    content_equal = norm(generated)==norm(current)
    wave_findings = check_wave_frontmatter()   # frame (WAVE_ORDER) x `wave:` frontmatter cross-check
    # v1.74.0 — findings de EXTRACAO (fonte ausente / lens_number ausente /
    # extracao-zero sobre arquivo com tabela). Bloqueiam como os de wave:
    # um DAG derivado de uma extracao vazia e verde, vazio e formalmente
    # correto sobre o conjunto vazio — a pior assinatura de falha possivel.
    _lb, extraction_findings = lens_bullets()
    wave_findings = list(wave_findings) + list(extraction_findings)
    if mode=="check":
        print(f"[derive-dag check] content_equal={content_equal} changes={len(changes)}")
        for n,kind,axis,before,after in changes:
            print(f"  L{n} {kind}: {axis}")
            if before: print(f"     - {before[:160]}")
            if after:  print(f"     + {after[:160]}")
        if wave_findings:
            print(f"[derive-dag check] {len(wave_findings)} wave_frontmatter finding(s) — frame x Portal divergence:")
            for wf in wave_findings: print(f"  {wf}")
        sys.exit(0 if (content_equal and not wave_findings) else 2)
    elif mode=="rebuild":
        if wave_findings:
            print(f"[derive-dag rebuild] {len(wave_findings)} wave_frontmatter finding(s) — frame x Portal divergence (blocks write like dag_corrected_from_portal):")
            for wf in wave_findings: print(f"  {wf}")
        if changes:
            print(f"[derive-dag rebuild] {len(changes)} dag_corrected_from_portal — HUMAN-GATE required before write:")
            for n,kind,axis,before,after in changes:
                print(f"  L{n} {kind}: {axis}")
        if changes or wave_findings:
            print("\nRe-run with `rebuild --apply` to write after review.")
            if "--apply" not in sys.argv: sys.exit(2)
        with open(out_path,"w",encoding="utf-8") as f: f.write(generated)
        print(f"[derive-dag rebuild] wrote {out_path} ({len(generated.splitlines())} lines)")
        idx_path = os.path.join(os.path.dirname(out_path), "DECISION_AXES_INDEX.md")
        with open(idx_path, "w", encoding="utf-8") as f:
            f.write(render_axis_index())
        print(f"[derive-dag rebuild] wrote {idx_path} ({len(AXIS_INDEX)} eixos)")
    elif mode=="lint":
        # v1.99.0 — o lint de quase-duplicata. Roda sobre o INDICE derivado, que
        # ja foi montado pela chamada a `lens_bullets()` acima.
        achados = lint_duplicated_axes()
        for a_ in achados:
            print("  " + a_)
        print(f"[derive-dag lint] {len(achados)} achado(s) de quase-duplicata "
              f"sobre {len(AXIS_INDEX)} eixos")
        sys.exit(0 if not achados else 2)
    elif mode=="selftest":
        frame={w:set(WAVE_ORDER[w]) for w in WAVE_ORDER}
        # (a) membership REAL do Portal deve bater com o frame hoje
        real_membership, real_missing = wave_membership_from_portal()
        real_findings = diff_membership(frame, real_membership, real_missing)
        ok_real = not real_findings
        # (b) membership sintetica divergente (lente 2: onda 0 -> onda 1) deve ser detectada
        synth={w:set(WAVE_ORDER[w]) for w in WAVE_ORDER}
        synth[0].discard(2); synth[1].add(2)
        synth_findings = diff_membership(frame, synth, [])
        ok_synth = bool(synth_findings)
        # (c) v1.74.0 — extracao-zero deve ser DETECTADA, nao devolvida como
        #     resultado. Mutacao em memoria: o header canonico da 1a coluna
        #     (`Eixo`, regra R1) vira `Axis` e o parse passa a devolver zero.
        sample = sorted(glob.glob(os.path.join(PORTAL, "lens-*")))[0]
        sample_txt = read(os.path.join(sample, "axis-cross.md"))
        ok_zero = bool(parse_axes(sample_txt)) and not parse_axes(
            re.sub(r"(?m)^\|\s*Eixo\s*\|", "| Axis |", sample_txt))
        if ok_real and ok_synth and ok_zero:
            print(f"[derive-dag selftest] PASS — real Portal membership == frame ({len(real_membership)} waves, {sum(len(s) for s in real_membership.values())} lenses); synthetic drift detected ({len(synth_findings)} finding(s)); axis_extraction_zero detectado sob mutacao do header R1")
            sys.exit(0)
        sys.stderr.write("[derive-dag selftest] FAIL:\n")
        if not ok_real:
            sys.stderr.write(f"  real Portal membership diverges from frame ({len(real_findings)} finding(s)):\n")
            for wf in real_findings: sys.stderr.write(f"    {wf}\n")
        if not ok_synth:
            sys.stderr.write("  synthetic drift (lens 2 wave 0->1) NOT detected by diff_membership\n")
        if not ok_zero:
            sys.stderr.write("  axis_extraction_zero NOT detected: parse_axes devolveu o mesmo resultado com o header R1 mutado — extracao vazia seria indistinguivel de sucesso\n")
        sys.exit(1)
    else:
        sys.stderr.write("usage: derive_dag.py [rebuild|check|lint|selftest] [--apply]\n"); sys.exit(1)
