# Schema: Brand Asset Sidecar — Proveniencia de Ativo de Imagem Gerado

**Tipo:** Schema canonico do arquivo `.md` sidecar que acompanha cada ativo de imagem gerado (`.webp`/`.png`) em `core/brand/assets/` e `core/art-direction/assets/`.
**Introduzido em:** v1.41.0
**Consumidor primario:** `brand-asset-producer` (escritor); `impl-frontend` (resolve paths de asset + intencao para o executor); `art-director` / `brand-designer` (referenciam assets nos seus docs); `wave-reviewer`.
**Script gerador:** `hooks/generate_image.py` (gera a imagem); o sidecar e escrito pelo agente `brand-asset-producer`.
**Skill protocolar:** `skills/image-prompt-craft/SKILL.md` (o prompt-craft + o loop de QA com vision).

---

## Por que sidecar

O ativo binario (o pixel) **nao e reproduzivel** — o modelo de geracao e nao-deterministico, entao regenerar produz outra imagem. Por isso o ativo e **versionado no git** (verdade canonica aprovada). O sidecar torna reproduzivel o que E reproduzivel: o **prompt** e os parametros. Assim a decisao (o prompt de direcao de arte) sobrevive e pode ser reexecutada/ajustada, mesmo que o pixel exato nao volte.

## Header canonico (frontmatter obrigatorio)

Todo `{slug}.md` ao lado de `{slug}.{webp|png}` declara:

```yaml
---
core_artifact_id: "asset-{slug}"
canonical_topic: "{brand_identity | art_direction}"  # herdado da pasta pai (assets/ sob core/brand ou core/art-direction)
asset_sidecar: true
asset_file: "{slug}.webp"                       # o binario que este sidecar descreve (mesma pasta)
model: "{slug de modelo do OpenRouter usado}"   # ex: openai/gpt-image-2 (default canonico v1.86.0+).
                                                #   o operador informa na conversa; registrado para reproducao
size: "{ex: 1536x1024}"
quality: "{ex: high}"
format: "{webp | png | jpeg}"
background: "transparent | opaque | null"       # v1.49.0+ — a flag --background usada na geracao (null quando nao passada).
                                                #   transparent exige format png|webp e depende de suporte do modelo
n_iterations: 1                                 # quantas tentativas ate a aprovacao no loop de QA com vision
qa_verdict: "{approved | best_effort_accepted | skipped}"  # veredito do loop de QA per-asset (image-prompt-craft Fase 3)
collection_qa_verdict: "harmonious | outlier_regenerated | pending | n/a"  # v1.49.0+ — veredito da passada de
                                                #   harmonia de colecao (o SET julgado junto); n/a quando ativo avulso
asset_role: "page_slot | editorial | product | brand"   # v1.86.0+ — o PAPEL do ativo, que governa o reuso.
                                                #   `page_slot` serve UMA superficie; `editorial`/`product` sao gerados
                                                #   uma vez e REUSADOS por N superficies; `brand` e transversal.
                                                #   Casa com a coluna `tipo` do `_image-demand.md`.
collection_set: "{slug-do-conjunto} | null"     # v1.86.0+ — obrigatorio quando asset_role e editorial|product
                                                #   (o ativo vive em `assets/collections/{set}/`); null nos demais
demand_ref: "_image-demand.md#{id} | null"      # v1.86.0+ — a entrada de demanda que originou este ativo.
                                                #   E por ela que o estado (`approved`/`fixado em`) e rastreado
seed: "{inteiro} | null"                        # v1.86.0+ — enviado so quando o catalogo do modelo o declara.
                                                #   Sem seed, regerar do mesmo sidecar produz OUTRA imagem
input_references: []                            # v1.86.0+ — paths das imagens de referencia passadas na geracao
                                                #   (harmonia de colecao, reisolamento, regeneracao dirigida)
asset_spec_ref: "{page doc}#{element_key} | null"  # v1.49.0+ — o asset_spec do slot da art-direction que originou o ativo
                                                #   (null quando asset_role e editorial|product — eles nao vem de slot)
treatment_ref: "_asset-treatments.md#{asset_name} | null"  # v1.49.0+ — a entrada no manifesto de tratamento humano,
                                                #   quando o gerador nao cumpriu o asset_spec integralmente

# --- Ativo de VIDEO (v1.96.0+) ---------------------------------------------
# Preenchidos SO quando o ativo de registro e um `.mp4`. O video e sempre
# DERIVADO de uma still aprovada: a cadeia de Design produz e aprova o pixel, e
# o video o ANIMA. Gerar do prompt sozinho descartaria a aprovacao humana
# daquele pixel e produziria outra cena — parecida, e outra.
media: "image | video"                          # default `image`; `video` quando o ativo e .mp4
source_still: "{path da still aprovada} | null" # OBRIGATORIO quando media: video.
                                                #   Ela nao e descartada: vira PROVENIENCIA e vira o
                                                #   POSTER que o front-end entrega em reduced-motion,
                                                #   conexao lenta e como primeiro quadro. Mesmo
                                                #   precedente da vetorizacao (v1.87.0): o ativo de
                                                #   registro troca, o anterior muda de PAPEL.
motion_prompt: |                                # o prompt de MOVIMENTO verbatim (camera, ritmo, fisica
  {descricao de MOVIMENTO — nunca da cena, que ja esta no pixel aprovado}
motion_prompt_history: []                       # tentativas anteriores de motion (quando houve iteracao)
video_model: "{slug} | null"                    # default canonico `kwaivgi/kling-v3.0-pro`
video_params:                                   # o que o CATALOGO do modelo aceitou de fato
  duration: "{segundos} | null"
  resolution: "{720p|1080p|...} | null"
  aspect_ratio: "{16:9|9:16|1:1|...} | null"
  generate_audio: true | false | null
job_id: "{id do job} | null"                    # a geracao de video e ASSINCRONA. O id e o unico jeito
                                                #   de consultar um job que estourou o teto de espera —
                                                #   ele NAO falhou, continua no servidor, e ja foi cobrado.
video_qa_verdict: "approved | rejected | pending | n/a"
                                                # v1.96.0+ — o veredito e HUMANO (P1). Vision nao avalia
                                                #   video; o agente pode extrair 2-3 frames para
                                                #   spot-check de coerencia com a still, e isso e
                                                #   verificacao mecanica de continuidade, nunca juizo
                                                #   estetico. Quem aprova o movimento e o operador.
prompt: |
  {o prompt de direcao de arte VERBATIM usado na tentativa aprovada — multi-paragrafo,
   nivel de direcao de arte, nunca prompt-frase}

> **Reprodutibilidade honesta, tambem no video (v1.96.0+).** O sidecar torna reproduzivel o **prompt** e a **proveniencia** — nunca o pixel, e nunca o frame. Com `seed` declarado pelo modelo, a reproducao se aproxima; sem ele, regerar produz outro resultado. O que o sidecar garante e a **cadeia**: qual still foi aprovada, que movimento foi pedido, que parametros o catalogo aceitou, e qual job produziu o arquivo.
prompt_history: []                              # prompts das tentativas anteriores (quando n_iterations > 1)
brand_anchor_refs:                              # quais docs de marca/art-direction este ativo serve
  - "core/brand/01-brand-universe.md#{secao}"
consumed_by: []                                 # onde o ativo e usado (pages da art-direction, brand-book).
                                                #   v1.86.0+ — num ativo `editorial`/`product` esta lista ACUMULA: o
                                                #   mesmo ativo aprovado serve N superficies e NUNCA e regerado por
                                                #   superficie nova (regerar o aprovado desfaz o gate do operador e
                                                #   quebra a coerencia da colecao)
generated_at: "ISO-8601"
generated_by: "brand-asset-producer"
created_at: "ISO-8601"
last_updated_at: "ISO-8601"
briefing_version_at_creation: "X.Y.Z"
briefing_version_at_last_update: "X.Y.Z"
pointed_from_briefing: false
pointed_from_anchors: []
canonical_description: "{1 linha: o que a imagem mostra e o papel dela no universo da marca}"
---

# Asset — {slug}

## Intencao
{1-2 paragrafos: o papel deste ativo no universo da marca — que sentimento carrega,
 onde entra, por que este enquadramento/luz/textura.}

## QA (vision)
{Veredito da avaliacao com vision: a textura saiu como pedida? composicao correta?
 sentimento presente? Se houve iteracao, o que mudou entre tentativas.}

## QA de colecao
{v1.49.0+ — veredito da passada de harmonia: lido o SET do batch junto com vision, este
 ativo se reconhece como parente dos irmaos (mesmo universo, textura, luz, grao)? Se saiu
 outlier, o que destoava e o que mudou na regeracao.}
```

## Governanca de asset (versionamento e budget)

- **Binarios versionados no git** (decisao canonica v1.41.0): pixel aprovado e verdade de produto; regenerar nao reproduz. `.gitattributes` do projeto marca `core/**/assets/*.{png,webp,jpg,jpeg}` como binario.
- **Orientacao de formato:** preferir `webp`; budget de referencia ~<1MB por ativo (nao e limite duro — assets hero podem exceder com justificativa na intencao).
- **Consumo em implementacao:** `impl-frontend` resolve o path do asset + o sidecar (intencao) para o executor; o build do `{slug}-app/` e dono da otimizacao/import — os assets do `core/` sao a fonte aprovada, nao o artefato final servido.

## Chave do OpenRouter (NUNCA persistida)

O `hooks/generate_image.py` recebe a chave APENAS via variavel de ambiente `OPENROUTER_API_KEY` (fornecida em conversa pelo operador, rotacionavel). A chave NUNCA e escrita em disco, em sidecar, em log, nem ecoada. O sidecar registra `model`/`size`/`quality`/`background`/`prompt` — jamais a credencial.

## Tratamento humano e QA de colecao (v1.49.0+)

O gerador entrega uma still. Quando o `asset_spec` do slot pede o que o OpenRouter nao entrega numa passada — um MP4 (`video_intent: still_to_video`), um compositing, uma transparencia recusada mesmo com `--background transparent` — o ativo ganha uma entrada `pending` em `_asset-treatments.md` e o sidecar aponta para ela via `treatment_ref`. O par sidecar-manifesto e obrigatorio: orfandade de qualquer lado e drift. **Ativo com `treatment_ref` apontando entrada `pending` NAO e final** — o `impl-frontend` le o STATUS do manifesto (sem vision) e nao entrega arquivo nao tratado ao executor.

O `collection_qa_verdict` registra a passada de harmonia: apos um batch, o `brand-asset-producer` le o SET junto com vision e julga a coerencia cross-asset (mesmo universo, textura, luz, grao). O QA per-asset (`qa_verdict`) aprova a peca; o de colecao aprova a familia — uma serie pode ter todas as pecas aprovadas isoladamente e ainda assim nao se reconhecer como parente.
