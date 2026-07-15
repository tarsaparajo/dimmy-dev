---
core_artifact_id: "asset-treatments-{topic}-{nanoid}"
canonical_topic: "{art_direction | brand_identity}"
asset_treatments_manifest: true
created_at: "{timestamp}"
last_updated_at: "{timestamp}"
briefing_version_at_creation: "{briefing_version}"
briefing_version_at_last_update: "{briefing_version}"
pointed_from_briefing: false
pointed_from_anchors: []
canonical_description: "{1 linha: o manifesto de tratamento humano dos ativos desta pasta}"
---

# Asset Treatments — {art-direction | brand}

> Manifesto de **tratamento humano** (human-in-the-loop) dos ativos desta pasta (v1.49.0+).
> O gerador entrega a melhor still possivel; o que a API nao entrega — video, compositing,
> transparencia recusada — vira uma entrada `pending` aqui, com a instrucao exata para o
> operador. O `brand-asset-producer` re-verifica (metadata do arquivo + vision) e so entao
> flipa `pending -> done`. Quem consome asset le o STATUS deste manifesto, nunca o pixel:
> ativo `pending` NAO e entregue como final.

## Entradas

### {asset_name}

- **generated_file:** `{slug}.webp`
- **element_key:** `{secao}.{slot}`   <!-- ou brand_anchor: core/brand/01-brand-universe.md#{secao} -->
- **treatment_kind:** `{background_removal | video_conversion | compositing | rename_only | other}`
- **instruction:** {a instrucao literal ao operador — ex.: "remova o fundo, exporte PNG
  transparente, renomeie para hero-cube.png"}
- **target_filename:** `{hero-cube.png}`
- **status:** `{pending | done | waived}`
- **requested_at:** `{timestamp}`
- **verified_at:** `{timestamp | null}`
- **verification_note:** {o que a re-verificacao constatou — o canal alpha presente no header
  do arquivo, o formato e as dimensoes conferidos, e o veredito de vision (bordas limpas, sem
  halo, enquadramento). Vazio enquanto `pending`.}

---

{...repetir por asset...}
