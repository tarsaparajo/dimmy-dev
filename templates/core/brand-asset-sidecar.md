---
core_artifact_id: "asset-{slug}-{nanoid}"
canonical_topic: "{brand_identity | art_direction}"
asset_sidecar: true
asset_file: "{slug}.webp"
model: "{slug de modelo do OpenRouter default canonico openai/gpt-image-2; override possivel}"
size: "{ex: 1536x1024}"
quality: "{ex: high}"
format: "{webp | png | jpeg}"
background: "{transparent | opaque | null}"
n_iterations: 1
qa_verdict: "{approved | best_effort_accepted | skipped}"
collection_qa_verdict: "{harmonious | outlier_regenerated | pending | n/a}"
asset_role: "{page_slot | editorial | product | brand}"
collection_set: "{slug-do-conjunto}" | null
demand_ref: "_image-demand.md#{id}" | null
seed: null
input_references: []
asset_spec_ref: "{page doc}#{element_key} | null"
treatment_ref: "_asset-treatments.md#{asset_name} | null"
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
> reproduzivel; este arquivo torna reproduzivel o PROMPT. A chave do OpenRouter nunca aparece aqui.

## Intencao

{1-2 paragrafos: o papel deste ativo no universo da marca — que sentimento carrega, onde
 entra, por que este enquadramento/luz/textura. Ancorado no brand-universe.}

## QA (vision)

{Veredito da avaliacao com vision apos a geracao: a textura saiu como pedida? composicao
 correta? sentimento presente? Se n_iterations > 1, o que mudou entre tentativas e por que.}

## QA de colecao

{Veredito da passada de harmonia (v1.49.0+): lido o SET de ativos do batch junto com vision,
 este ativo se reconhece como parente dos irmaos — mesmo universo, textura, luz, grao? Se saiu
 outlier, o que destoava e o que mudou na regeracao. `n/a` quando o ativo foi gerado sozinho.}
