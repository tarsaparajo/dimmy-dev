---
core_artifact_id: "wireframe-{page_id}-{nanoid}"
canonical_topic: "wireframes"
wireframe_doc_kind: "page"
page_id: "{page_id}"
page_kind: "{landing | pricing | about | features | contact | app-screen | dashboard | auth | legal | other}"
client: "{client_id}"
enrichment_status: "{status}"
created_at: "{timestamp}"
last_updated_at: "{timestamp}"
briefing_version_at_creation: "{briefing_version}"
briefing_version_at_last_update: "{briefing_version}"
pointed_from_briefing: false
pointed_from_anchors: []
silence_canonization_alert: false
canonization_alert_extended_until: null
related_lenses: ["lens-06-ui-macro", "lens-31-surfaces", "lens-05-experience"]
consumed_by: ["art-direction"]
canonical_description: "{1-2 linhas: o que esta pagina entrega ao usuario}"
---

# Wireframe — {Nome da pagina} ({page_id})

> **Tipo:** {page_kind}. **Cliente:** {client}. **ZERO estetica** — so conteudo e estrutura.

## {Nome da secao}

<!-- O nome desta secao (marketing) OU regiao de shell (interface) semeia o namespace de element key `{secao}` para a art-direction. -->

- **headline:** {TEXTO REAL da headline, na linguagem primaria do projeto — materializa o phrasebook de core/product-defense/02-copy-foundations.md}
- **corpo:** {TEXTO REAL do corpo, na linguagem primaria — o que a secao diz}
- **midia:** {slot de imagem/video — O QUE mostra, nunca COMO}
- **itens/cards:** {o que se repete e quantos}
- **cta:** {ROTULO REAL da acao (texto), na linguagem primaria + destino}

<!-- Texto na linguagem primaria (Nivel 3): headline/corpo/cta sao texto concreto na
     product_locales.primary, com ortografia completa. Sao objeto de primeira classe, adaptaveis
     pelo art-director downstream (origem, nao contrato de forma). Em telas de interface, o `##`
     e a REGIAO do shell (sidebar/topbar/canvas/table/card/modal/empty-state...). -->

## {proxima secao}

{...repetir por secao...}

## Navegacao

{Links de entrada e saida desta pagina — como ela se conecta ao resto do produto.}
