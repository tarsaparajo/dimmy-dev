# Schema: core/interaction-inventory/ — Interaction Inventory Artifact

**Tipo:** Schema canonico para artefatos materializados pelo agente `interaction-designer` em `core/interaction-inventory/`.
**Introduzido em:** v1.148.0
**Consumidor primario:** `lens-05-experience` (primaria — os seis estados); `lens-29-content` e `lens-06-ui-macro` (secundarias); `art-director` (L2 — o estado como regiao visual); `content-writing-protocol` (F1 — o texto final); `sdd-slice` (o inventario informa os criterios de aceite da fatia); `wave-reviewer`.
**Skill protocolar:** `skills/interaction-inventory-method/SKILL.md` + `_core/DESIGN_PORTAL/core/INTERFACE_CRAFT_CANON.md` §5 (a doutrina de estados).
**Templates:** `templates/core/interaction-inventory-{readme,recon,class}.md`.

---

## Natureza — o DENOMINADOR, e ele declara sem decidir

Este artefato existe para fechar um vao **medido**. Numa varredura de 26 fatias entregues, **16 de 19 fatias que construiram tela nao ancoraram lente de superficie nenhuma**, e **80% dos arquivos de tela de producao** vieram delas. O sintoma chegou a producao como a tela de login que responde *"confira sua caixa de entrada"* mesmo quando o navegador nao conseguiu resolver o endereco do servidor — engolindo erro de rede, servidor inalcancavel e limite de requisicoes, e custando horas de diagnostico em hipoteses erradas.

A **v1.144.0** fechou o **gate** (`surface_lens_unanchored`: a fatia que constroi tela ancora a lente que modela tela). Este artefato fecha o outro lado: **o denominador**. Sem lista declarada, a modelagem valida contra o que lembra e a implementacao descobre no caminho — e o que ninguem lembrou, ninguem escreveu.

> **A fronteira, e ela e o que impede o artefato de invadir a modelagem: ele DECLARA e RASCUNHA; nunca DECIDE.** A Lente 5 modela os seis estados; a Lente 29 modela o inventario de conteudo; a fatia especifica o comportamento; a implementacao materializa. Este e a **entrada** deles.

---

## Header canonico (frontmatter obrigatorio)

```yaml
---
core_artifact_id: "interaction-inventory-{doc-slug}"
canonical_topic: "interaction_inventory"          # fixo (v1.148.0+); remap `interaction-inventory` -> `interaction_inventory`
inventory_doc_kind: "readme | recon | class_inventory"
interaction_class: "toast | error | tooltip | state | confirm"   # null no readme/recon
enrichment_status: "listed_only | fully_enriched | canonized"
voice_ref: "core/brand/04-brand-voice.md"         # a voz em que o texto foi rascunhado
degraded_without_voice: false                     # true quando rascunhou so do phrasebook
gate_approved_at: "ISO-8601 | null"               # o human-gate do inventario
created_at: "ISO-8601"
last_updated_at: "ISO-8601"
briefing_version_at_creation: "X.Y.Z"
briefing_version_at_last_update: "X.Y.Z"
pointed_from_briefing: false
pointed_from_anchors: []
silence_canonization_alert: false
canonization_alert_extended_until: null
related_lenses: ["lens-05-experience", "lens-29-content", "lens-06-ui-macro"]
canonical_description: "{1-2 linhas: que classe de interacao este doc inventaria}"
---
```

## Estrutura canonica da pasta

```
core/interaction-inventory/
├── README.md        # inventario + estado (inventory_doc_kind: readme)
├── _recon.md        # o UNIVERSO declarado: universe_size por classe + universe_source + o gate
├── toast.md         # avisos temporarios
├── error.md         # tratamentos de erro — enumerados POR CAUSA, nunca por tela
├── tooltip.md       # dicas contextuais (a classe mais facil de exagerar)
├── state.md         # os seis estados por regiao com dado
└── confirm.md       # confirmacoes e guardas destrutivas
```

## Os oito campos de toda entrada

```yaml
entries:
  - surface: string                  # pagina, tela ou regiao (do inventario de wireframes)
    trigger: string                  # o que a dispara, em termos OBSERVAVEIS
    class: "toast | error | tooltip | state | confirm"
    draft_text: |                    # o texto RASCUNHADO na voz da marca, Nivel 3 no locale primario,
      {texto}                        #   sem travessao e sem emoji (salvo sancao de marca)
    severity: "info | low | medium | high | critical"
    recoverable: true | false
    next_step: string | null         # OBRIGATORIO quando class: error — o erro SEMPRE oferece o proximo
                                     #   passo, mesmo que seja "tente de novo em alguns minutos"
    downstream_owner: "lens-05 | lens-29 | slice | implementation"
    source: string                   # OBRIGATORIO — o trecho do briefing ou do wireframe que a originou.
                                     #   Entrada sem fonte e entrada INVENTADA, e entrada inventada vira
                                     #   componente construido que ninguem pediu.
```

## Invariantes verificadas (pelo `interaction-inventory-method`)

1. **Entrada com fonte:** todo `source` rastreavel. Sem fonte, sem linha.
2. **Erro POR CAUSA, nunca por tela.** E **rede indisponivel e servidor inalcancavel sao entradas DISTINTAS** — a fusao das duas foi exatamente o defeito medido em producao.
3. **Erro com proximo passo:** `next_step` nao-nulo em toda entrada de classe `error`.
4. **Erro sem mensagem tecnica crua e sem culpa no usuario.**
5. **Seis estados por regiao com dado**, ou a razao de inaplicabilidade **por estado** — inaplicavel e fato registrado, nao omissao.
6. **Dica passou pela pergunta do rotulo:** *se o controle precisa de dica para ser entendido, o mapeamento esta fraco* — a dica esconde o defeito. Entrada de `tooltip` declara por que o rotulo nao resolve.
7. **Confirmacao nomeia o alvo:** `"tem certeza?"` nao e guarda; `"excluir 47 registros"` e.
8. **Texto na voz:** `draft_text` em Nivel 3 no locale primario, respeitando `04-brand-voice.md` (com a modulacao do canal) e o **espaco negativo** do product-defense. Sem a voz: `degraded_without_voice: true` e a degradacao no corpo.
9. **Gate registrado:** `gate_approved_at` preenchido — a lista, sobretudo a de dicas, e **decisao de produto**.
10. **`downstream_owner` preenchido** em toda entrada — sem dono, a entrada nao chega a lugar nenhum.

## Finding de consumo

`interaction_inventory_canonical_not_consulted` (`high`, gated por canonizacao) — emitido pelo `wave-reviewer` quando `core/interaction-inventory/` esta canonizado e a **Lente 5 (Experience)** modela a jornada sem consultar o inventario, ou modela **menos estados** do que ele declara.

**`high` e nao `critical`:** o inventario declara, nao decide — a Lente 5 pode legitimamente reduzir o conjunto com racional. O que ela nao pode e reduzi-lo **em silencio**, que e como o E5 se perdeu no corpus medido.

**Secundarias gated:** Lente 29 (o texto rascunhado vira peca de conteudo) e Lente 6 (as regioes e seus estados).
