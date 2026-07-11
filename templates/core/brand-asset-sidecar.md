---
core_artifact_id: "asset-{slug}-{nanoid}"
canonical_topic: "{brand_identity | art_direction}"
asset_sidecar: true
asset_file: "{slug}.webp"
model: "{modelo informado pelo operador}"
size: "{ex: 1536x1024}"
quality: "{ex: high}"
format: "{webp | png | jpeg}"
n_iterations: 1
qa_verdict: "{approved | best_effort_accepted | skipped}"
prompt: |
  {o prompt de direcao de arte VERBATIM da tentativa aprovada — multi-paragrafo,
   nivel de direcao de arte, composicao/luz/textura/mood/mundo de cor da marca}
prompt_history: []
brand_anchor_refs:
  - "core/brand/01-brand-universe.md#{secao}"
consumed_by: []
generated_at: "{timestamp}"
generated_by: "brand-asset-producer"
created_at: "{timestamp}"
last_updated_at: "{timestamp}"
briefing_version_at_creation: "{briefing_version}"
briefing_version_at_last_update: "{briefing_version}"
pointed_from_briefing: false
pointed_from_anchors: []
canonical_description: "{1 linha: o que a imagem mostra e o papel no universo da marca}"
---

# Asset — {slug}

> Sidecar de proveniencia do ativo `{slug}.{webp|png}` (mesma pasta). O pixel nao e
> reproduzivel; este arquivo torna reproduzivel o PROMPT. A chave OpenAI nunca aparece aqui.

## Intencao

{1-2 paragrafos: o papel deste ativo no universo da marca — que sentimento carrega, onde
 entra, por que este enquadramento/luz/textura. Ancorado no brand-universe.}

## QA (vision)

{Veredito da avaliacao com vision apos a geracao: a textura saiu como pedida? composicao
 correta? sentimento presente? Se n_iterations > 1, o que mudou entre tentativas e por que.}
