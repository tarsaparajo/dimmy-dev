# Schema: Asset Treatments Manifest — Tratamento Humano de Ativo Gerado

**Tipo:** Schema canonico do manifesto `_asset-treatments.md` que registra o tratamento humano pendente/concluido dos ativos de imagem de uma pasta `assets/`.
**Introduzido em:** v1.49.0
**Consumidor primario:** `brand-asset-producer` (escritor + re-verificador); `impl-frontend` (le o STATUS antes de entregar asset ao executor); `impl-reviewer` (verifica `done` nos assets consumidos); `art-director` (declara o `asset_spec` que origina a entrada); `wave-reviewer`.
**Template:** `templates/core/asset-treatments.md`.
**Skill protocolar:** `skills/image-prompt-craft/SKILL.md` (a re-verificacao pos-tratamento) + `skills/art-direction-method/SKILL.md` (o `asset_spec` do slot).

---

## Por que manifesto

O gerador de imagem entrega uma still. O `asset_spec` do slot pode pedir o que uma API de imagem **nao entrega**: um MP4, um compositing de varias pecas, uma transparencia que o modelo recusou mesmo com `--background transparent`. Sem manifesto, esse delta vira conhecimento de conversa — perde-se na proxima sessao, e o implementador acaba consumindo um arquivo que ninguem tratou.

O manifesto torna o delta **um artefato duravel e auditavel**: a instrucao exata ao operador humano, o nome de arquivo alvo, e um status que quem consome le. E o contrato que separa "a melhor still que a API deu" de "o ativo final que o produto usa".

## Path canonico

```
core/art-direction/assets/_asset-treatments.md    # tratamentos dos ativos da art-direction
core/brand/assets/_asset-treatments.md            # tratamentos dos ativos do brand book (quando aplicavel)
```

Um manifesto por pasta de `assets/`. O prefixo `_` mantem o manifesto no topo da listagem e o distingue dos sidecars por ativo (`{slug}.md`). Materializado **lazy** — so existe quando ha ao menos um tratamento a pedir.

## Header canonico (frontmatter obrigatorio)

```yaml
---
core_artifact_id: "asset-treatments-{topic}"
canonical_topic: "{art_direction | brand_identity}"  # herdado da pasta pai (assets/ sob core/art-direction ou core/brand)
asset_treatments_manifest: true                      # discriminador fixo
created_at: "ISO-8601"
last_updated_at: "ISO-8601"
briefing_version_at_creation: "X.Y.Z"
briefing_version_at_last_update: "X.Y.Z"
pointed_from_briefing: false
pointed_from_anchors: []
canonical_description: "{1 linha: o manifesto de tratamento humano dos ativos desta pasta}"
---
```

> **NOTE:** especializa `schemas/core/core-artifact-schema.md`. `canonical_topic` herda da pasta pai — nunca e declarado por conta propria. Irmao do `schemas/core/brand-asset-sidecar-schema.md`: o sidecar descreve UM ativo (proveniencia); o manifesto descreve o DELTA entre o que foi gerado e o que o `asset_spec` pediu.

## Estrutura de uma entrada (uma por asset)

```markdown
### {asset_name}

- **generated_file:** `{slug}.webp`              # a still que o gerador produziu (mesma pasta)
- **element_key:** `{secao}.{slot}`              # o slot da art-direction que originou o pedido
                                                 #   (ou **brand_anchor:** para ativo do brand book)
- **treatment_kind:** `background_removal | video_conversion | compositing | vectorization | web_encoding | typography_composition | rename_only | other`  <!-- vectorization: v1.87.0+; web_encoding e typography_composition: v1.148.0+/v1.147.0+ -->
- **instruction:** {a instrucao literal ao operador — sem ambiguidade, executavel}
- **target_filename:** `{hero-cube.png}`         # o nome que o ativo tratado DEVE ter (o que o codigo consome)
- **status:** `pending | done | waived`
- **requested_at:** ISO-8601
- **verified_at:** ISO-8601 | null               # so preenchido no flip para done
- **verification_note:** {o que a re-verificacao constatou — metadata + vision}
```

### A escada de formato web (v1.148.0+)

Todo ativo que vai para o produto passa por uma escada de tres degraus, e ela **degrada declarando**, nunca silenciosamente:

| Degrau | Quando | Resultado |
|---|---|---|
| **1. Nativo** | o gerador ja entrega o formato web (imagens saem no formato web moderno por default) | nada a fazer |
| **2. Codificacao local** | ha ferramenta de codificacao disponivel na maquina | o agente converte e registra a conversao no sidecar |
| **3. Tratamento humano** | nao ha ferramenta | entrada `pending` com `treatment_kind: web_encoding`, `instruction` literal e `target_filename` |

**Por que uma escada e nao uma exigencia.** Exigir a ferramenta transformaria uma otimizacao em bloqueio de pipeline; ignora-la entregaria video pesado ao produto sem ninguem saber. A escada resolve os dois: o caminho mecanizado e o default, e a ausencia dele vira **pendencia visivel** em vez de silencio.

**A regra do poster permanece intocada.** Convertido o video, a **still aprovada continua sendo o poster** que o front-end entrega sob movimento reduzido, conexao lenta e primeiro quadro (doutrina v1.96.0).

### Catalogo de `treatment_kind` (vocabulario fixo)

| Valor | Semantica | Origem tipica no `asset_spec` |
|-------|-----------|-------------------------------|
| `background_removal` | O fundo precisa sair; o ativo final carrega canal alpha | `transparency_required: true` que o modelo recusou |
| `video_conversion` | A still aprovada vira MP4 | `video_intent: still_to_video` |
| `compositing` | Varias pecas geradas se combinam numa unica imagem final | slot que a API nao compoe numa passada |
| `vectorization` | O ativo precisa de **curva**, nao de pixel: o raster aprovado e tracado para SVG (v1.87.0+) | `vector_required: true` |
| `web_encoding` | O ativo aprovado precisa do **formato web** e a ferramenta de codificacao nao esta disponivel na maquina (v1.148.0+) — video para WebM, imagem para o formato web moderno | escada de formato web (ver nota abaixo) |
| `typography_composition` | A lamina exige **tipografia exata** e o gerador nao a entregou em 3 tentativas (v1.147.0+) | `/brandbook render` |
| `rename_only` | O pixel esta certo; so o nome de arquivo diverge do contrato | `target_filename` != nome gerado |
| `other` | Qualquer tratamento fora dos cinco (fallback, com `instruction` densa) | — |

> **`video_conversion` ganhou caminho MECANIZADO (v1.96.0+), e o tratamento humano continua valendo.**
>
> Ate a v1.95.0 este `treatment_kind` era **so** tratamento externo: o agente gerava a melhor still, gravava `pending` no manifesto, e o operador convertia fora do plugin. O caminho existia porque a ferramenta nao existia — e agora existe (`hooks/generate_video.py`, image-to-video a partir da still aprovada).
>
> **O default passa a ser o mecanizado**, e o humano permanece como **fallback declarado**, nao como resto: modelo indisponivel no catalogo, resultado recusado duas vezes pelo operador, ou spec que o catalogo nao entrega (uma duracao, uma proporcao, um tipo de movimento). Nada e truncado — o fluxo antigo continua valido e continua sendo a saida quando a maquina nao alcanca.
>
> **A troca de ativo de registro segue o precedente da vetorizacao (v1.87.0):** aprovado o video, o **`.mp4` vira o ativo de registro** do slot e a **still vira proveniencia** — e tambem o **poster** que o front-end entrega em `prefers-reduced-motion`, em conexao lenta e como primeiro quadro. A still nao e descartada: ela muda de papel.

> **Por que `vectorization` e classe de primeira, e nao `other` (v1.87.0+).** A cadeia inteira de Design produz e versiona **raster**, e o sidecar declara que *"o pixel aprovado e verdade de produto"* — o que esta certo para uma imagem de campanha. **Para uma logomarca, nao.** Uma marca nao e um pixel: e uma curva. Favicon, icone de aplicativo, assinatura em video, impressao e o proprio front-end consomem vetor, e o `02-logo-brief.md` que a propria cadeia manda escrever enumera esses contextos como criterios de decisao. O resultado ate a v1.86.0 era que `/brand` conduzia sete estagios, capturava preferencia do operador num gate dedicado, escrevia um brief de logomarca com contextos de uso e escala minima — **e entregava um PNG**: o ativo que a marca inteira existe para produzir saia no unico formato em que ele nao pode ser usado. Era tambem, disparado, o caso mais comum da classe "o que a API nao entrega", e o manifesto que existe exatamente para essa classe **nao o nomeava**.

> **Contrato de ida-e-volta do tratamento externo (v1.87.0+).** Quando o operador vetoriza por fora, o SVG volta **na mesma pasta de ativos**, o agente **re-verifica** com as duas pernas que o manifesto ja exige (metadata do arquivo *mais* leitura visual) e **troca o ativo de registro**: o SVG passa a ser a verdade e o PNG vira proveniencia (`asset_file` aponta o `.svg`; o raster permanece versionado como origem do traco). Sem esse contrato declarado, nao havia nem campo para dizer que o ativo final mudou de formato.

### Catalogo de `status` (vocabulario fixo)

| Valor | Semantica | Quem escreve |
|-------|-----------|--------------|
| `pending` | O tratamento foi pedido; o ativo final NAO existe ainda | `brand-asset-producer` no momento da geracao |
| `done` | O operador tratou e o `brand-asset-producer` RE-VERIFICOU | `brand-asset-producer` apos re-verificacao |
| `waived` | O operador dispensou o tratamento; a still crua e aceita como final | `brand-asset-producer` sob decisao explicita do operador |

## Regras canonicas

1. **`status: done` SO apos re-verificacao do `brand-asset-producer`.** O operador tratar o arquivo nao flipa o status — quem flipa e o agente, depois de conferir. Manifesto marcado `done` por conveniencia (sem `verified_at` e sem `verification_note`) e quebra de contrato.
2. **A re-verificacao tem duas pernas obrigatorias.** (a) **Metadata do arquivo**: canal alpha no header PNG/webp, formato, dimensoes — porque **vision NAO ve canal alpha** (um fundo transparente renderiza como branco ou xadrez na leitura, e o agente aprovaria um fundo que nao existe, ou reprovaria um que existe). (b) **Vision**: bordas limpas, sem halo residual do recorte, enquadramento preservado. Uma perna so nao fecha o flip.
3. **`impl-frontend` le o STATUS, sem vision.** O implementador nao avalia pixel — consulta o manifesto e o `asset_spec`. Entrada `pending` para um asset que a task consome => o implementador NAO entrega o arquivo nao tratado ao executor (entrega a spec de placeholder fiel, ou pausa). Isto preserva a decisao canonica de que vision QA e do `brand-asset-producer`, nunca do implementador.
4. **`waived` e decisao do operador, nunca do agente.** O agente pode propor; a dispensa e humana e fica registrada na `verification_note`.
5. **O sidecar aponta de volta.** Todo ativo com entrada no manifesto carrega `treatment_ref: "_asset-treatments.md#{asset_name}"` no seu sidecar. Manifesto e sidecar sao um par — orfandade de qualquer lado e drift.
6. **`target_filename` e contrato de renomeacao.** E o nome que o codigo consome. Divergencia entre o arquivo em disco e o `target_filename` de uma entrada `done` e finding do `impl-reviewer`.

## Invariantes verificadas

1. **Toda entrada tem `instruction` executavel** — sem ambiguidade, no imperativo, com o formato e o nome alvo explicitos.
2. **Toda entrada `done` tem `verified_at` + `verification_note`** cobrindo as duas pernas (metadata + vision).
3. **Todo `element_key` referenciado existe** no `_element-keys.md` da art-direction (ou o `brand_anchor` resolve em `core/brand/`).
4. **Nenhum ativo `pending` e declarado final** — nem no sidecar (`qa_verdict`), nem no relatorio ao operador, nem na entrega ao executor.
5. **`treatment_kind` e `status` dentro do enum.**

## Referencias

- `templates/core/asset-treatments.md` — template do manifesto.
- `schemas/core/brand-asset-sidecar-schema.md` — o sidecar por ativo (campo `treatment_ref`).
- `schemas/core/art-direction-artifact-schema.md` — o `asset_spec` por slot que origina a entrada.
- `skills/image-prompt-craft/SKILL.md` — Fase 3: re-verificacao pos-tratamento humano.
- `agents/briefing/brand-asset-producer.md` — passo 4.5 (tratamento humano).
