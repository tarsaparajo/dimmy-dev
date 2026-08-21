---
name: image-prompt-craft
description: Metodologia canonica de redacao de prompts de imagem em nivel de direcao de arte, mais o loop de QA com vision. O agente escreve o prompt a mao (multi-paragrafo, composicao/luz/textura/mood carregando o universo da marca); o script hooks/generate_image.py so gera; o agente avalia a imagem com vision e itera. Consumida internamente pelo agente brand-asset-producer. Preserva a proibicao do prompt-frase e a disciplina de proveniencia.
non_user_invocable: true
protocol_skill_role: internal_canonical_reference
---

# Image Prompt Craft — Prompts de Direcao de Arte e QA com Vision

## O que esta skill produz

Ativos de imagem intencionais para o brand book e para o site, materializados em `core/brand/assets/` ou `core/art-direction/assets/`, cada um com um sidecar de proveniencia. A skill governa tres coisas: como o agente ESCREVE o prompt (a mao, nivel de direcao de arte), como o script GERA a imagem (so gera), e como o agente AVALIA o resultado (vision + iteracao).

A divisao de trabalho e o coracao. **O prompt e autoria do agente** que opera na CLI/IDE — nao ha custo de token do OpenRouter na redacao do prompt, so na geracao da imagem. **O script `hooks/generate_image.py` so gera** — recebe o prompt pronto, chama o OpenRouter e devolve o pixel. **A avaliacao e do agente**, com sua capacidade de vision. Esta divisao permite prompts ricos e um controle de qualidade real sem terceirizar o julgamento.

Redacao neutra multi-provider: nunca cite o provider da IDE/CLI por nome — o agente que opera pode ser qualquer cliente MCP.

---

## Contrato de invocacao

O agente `brand-asset-producer` chega com: `core/brand/01-brand-universe.md` (o conceito imagetico e o tratamento fotografico — a substancia dos prompts); `core/brand/03-brand-decisions.md` (o mundo de cor da marca); quando vem da art-direction, a descricao do slot de imagem daquela secao **mais o seu `asset_spec`** (v1.49.0+ — formato, transparencia, dimensoes, intencao de video); e a chave do OpenRouter + o slug do modelo, fornecidos pelo operador EM CONVERSA (nunca persistidos). O `imagery-archetypes/_index.md` do portal fornece a lente imagetica casada (incluindo arquetipos destilados de uma referencia de inspiracao, quando houver).

**Pre-condicao:** `core/brand/01-brand-universe.md` (o tratamento fotografico e o mundo de cor alimentam o prompt). Sem universo, nao ha do que projetar o prompt.

**Substancia operacional preferencial (v1.147.0+): `core/brand/image-direction.md`.** Quando ela existe, ela e a fonte primaria dos nove eixos abaixo — porque ela **foi escrita nestes mesmos nove eixos**, deliberadamente, para que a distancia entre a decisao de marca e o texto do prompt seja zero. O universo conceitual continua sendo lido (ele e o lastro), mas os eixos vem da direcao de imagem. Sem ela, cada geracao **reconstroi** a direcao a partir do conceito — e reconstrucoes divergem. O resultado medido dessa divergencia e a colecao em que cada peca esta certa e o conjunto errado; a passada de harmonia a detecta **depois** de gerar e de pagar. Quando `image-direction.md` esta ausente e ha mais de duas geracoes previstas, avisar o operador e recomendar `/image-direction`.

---

## Fase 1 — Escrever o prompt (a mao, nivel de direcao de arte)

O agente escreve cada prompt como um diretor de arte briefando um fotografo ou ilustrador — multi-paragrafo, minucioso, intencional. O prompt-frase (uma linha generica) e proibido. Um prompt bem construido carrega:

- **Composicao e enquadramento** — o angulo, o corte, a regra de composicao, o que ocupa o quadro e o que fica de fora, a profundidade de campo.
- **Luz** — a qualidade (dura/suave), a direcao, a temperatura, as sombras. A luz e o instrumento principal de mood.
- **Textura e materia** — a superficie, o grao, o carater (digital limpo vs analogico granulado — quando a marca pede caracter nao-digital, o prompt o especifica).
- **Geografia da imagem** — o espaco, a escala, a relacao entre os elementos, o ambiente.
- **Mood e atmosfera** — o sentimento que a imagem carrega, projetado do universo da marca.
- **Mundo de cor** — importado de `03-brand-decisions.md`. A imagem habita a paleta da marca, nao uma cor generica.
- **Tratamento** — o grading conceitual, o acabamento, coerente com o conceito imagetico do B2.
- **Diretivas negativas** — o que NAO deve aparecer.
- **Clausulas de consistencia de serie** — para que multiplas imagens do mesmo universo se reconhecam como parentes.

Consulte a lente imagetica casada (`imagery-archetypes/`) para a gramatica de luz/composicao/textura — mas projete o prompt da marca especifica, nunca carimbe o arquetipo.

**(v1.147.0+) O espaco negativo planejado.** Quando o ativo vai receber tipografia por cima — todo ativo institucional destinado a story, cartaz ou lamina —, o prompt declara **onde a imagem deixa area de baixa complexidade**, conforme o eixo 1 da `image-direction.md`. Sem essa clausula, a peca resolve legibilidade com uma caixa opaca por cima, e a caixa opaca le como remendo em toda peca da marca.

---

## Fase 2 — Gerar (o script)

Escreva o prompt num arquivo e invoque o script:

```
OPENROUTER_API_KEY=<chave-do-operador> python3 hooks/generate_image.py \
  --model <slug-do-modelo-no-openrouter> --prompt-file <path> \
  --out core/{brand|art-direction}/assets --basename <slug> --format webp
```

A chave vem SO da variavel de ambiente `OPENROUTER_API_KEY`, fornecida em conversa pelo operador (rotacionavel) — nunca escrita em disco, nunca ecoada, nunca no sidecar. O modelo e um slug do OpenRouter informado pelo operador, sem default (ex.: `openai/gpt-image-1`, `google/gemini-2.5-flash-image`, `black-forest-labs/flux.2-pro`, `bytedance-seed/seedream-4.5`). O script salva a imagem e imprime o path.

**Os flags saem do `asset_spec` do slot (v1.49.0+), nunca do habito.** O `--format` e o `--size` seguem o `format` e o `target_dimensions` do spec. Quando o spec pede `transparency_required: true`, a geracao passa `--background transparent` — que exige `--format png|webp` (jpeg nao tem canal alpha) e **depende de suporte do modelo**: um modelo que ignora o pedido devolve fundo opaco, e isso e um caso de tratamento humano (Fase 3), nao um motivo para afrouxar o spec.

---

## Fase 3 — Avaliar com vision (o loop de QA, obrigatorio)

Apos cada geracao, o agente LE a imagem gerada com sua capacidade de vision e a avalia contra a intencao do prompt e as ancoras da marca:

- A textura saiu como pedida (granulada, limpa, o caracter certo)?
- A composicao e o enquadramento estao corretos?
- A geografia da imagem bate com o descrito?
- O sentimento e o mundo de cor da marca estao presentes?

Se insatisfatorio, o agente REFINA o prompt (registrando o porque do ajuste) e REGERA. Maximo de 3 tentativas por ativo. Persistindo a insatisfacao, human-gate: o operador decide entre aceitar a melhor tentativa, ajustar a direcao, ou pular o ativo.

O mesmo loop vale para as laminas do brand book (B6) — avaliar com vision se cada lamina esta como a marca quer.

**Nota canonica (decisao do operador):** o loop de QA com vision e do `brand-asset-producer`, NAO dos agentes de implementacao. Um implementador nao bate print de pagina para auto-avaliar — se o operador quiser essa verificacao no implement, ele a aciona manualmente. Evita-se sobrecarregar o implementador com um recurso redundante.

### QA de colecao (harmonia, v1.49.0+)

O loop acima julga **a peca**. Uma serie pode ter todas as pecas aprovadas isoladamente e mesmo assim nao se reconhecer como familia — cada imagem certa, o conjunto errado. Por isso, apos um batch, o agente LE O CONJUNTO de ativos com vision e julga a **harmonia cross-asset**: o mesmo universo, a mesma textura e grao, a mesma qualidade e direcao de luz, o mesmo tratamento de cor, a mesma escala de detalhe. A pergunta e uma so — estas imagens sao parentes?

Esta passada **complementa** as clausulas de consistencia de serie da Fase 1: a Fase 1 escreve a intencao de parentesco no prompt; esta passada verifica se ela chegou no pixel. Os outliers voltam ao loop da Fase 3 (refinar o prompt do outlier — nunca dos irmaos ja aprovados — e regerar; max 3 tentativas, depois human-gate). O veredito vai para o `collection_qa_verdict` dos sidecars do batch (`harmonious | outlier_regenerated | pending | n/a`).

Este julgamento e do AGENTE, com vision. O OpenRouter so gera — nao ha como terceirizar a leitura do conjunto.

### Re-verificacao pos-tratamento humano (v1.49.0+)

Quando o `asset_spec` pede o que a API nao entrega e o tratamento vira entrada `pending` no `_asset-treatments.md` (ver `schemas/core/asset-treatments-schema.md`), o operador trata o arquivo e devolve. O agente entao re-verifica em **duas pernas obrigatorias**:

- **(a) Metadata do arquivo.** Inspecionar o header do arquivo: canal alpha presente (PNG/webp), formato real, dimensoes. Esta perna e indispensavel porque **vision NAO ve canal alpha** — um fundo transparente renderiza como branco ou xadrez na leitura, entao o agente aprovaria um fundo que nao existe (ou reprovaria um que existe). Alpha e fato de arquivo, nao de pixel visto.
- **(b) Vision.** Bordas limpas, sem halo residual do recorte, enquadramento e composicao preservados apos o tratamento.

So com as duas pernas fechadas o agente flipa `pending -> done`, gravando `verified_at` + `verification_note` (o que a metadata confirmou e o que a vision constatou). O operador tratar o arquivo NAO flipa o status — quem flipa e o agente, depois de conferir. Fechado o flip, o sidecar do ativo e atualizado (`treatment_ref` apontando a entrada).

---

## Fase 4 — Sidecar de proveniencia

Para cada `foo.webp` gerado e aprovado, escreva `foo.md` ao lado, conforme `schemas/core/brand-asset-sidecar-schema.md`: o prompt VERBATIM da tentativa aprovada, o modelo (o slug do OpenRouter), os parametros (size/quality/format e o `background` usado), o numero de iteracoes, o veredito de QA, os `brand_anchor_refs` (que secoes da marca/art-direction o ativo serve), e a data. Registre tambem os campos de v1.49.0+: `collection_qa_verdict` (o veredito da passada de harmonia), `asset_spec_ref` (o slot da art-direction que originou o ativo) e `treatment_ref` (a entrada no manifesto de tratamento humano, quando existe). A chave NUNCA aparece no sidecar. O sidecar torna o PROMPT reproduzivel — o pixel nao e reproduzivel, e por isso o binario e versionado no git.

---

## Anti-padroes

- **O prompt-frase:** uma linha generica em vez de um brief multi-paragrafo de direcao de arte.
- **A cor generica:** gerar imagem fora do mundo de cor da marca.
- **O pulo do QA:** aceitar a primeira geracao sem avaliar com vision.
- **A serie incoerente:** multiplas imagens que nao se reconhecem como do mesmo universo.
- **A colecao sem passada de harmonia:** aprovar peca a peca e nunca ler o SET junto — cada imagem certa, a familia errada.
- **O asset pendente entregue como final:** declarar aprovado um ativo cuja entrada no `_asset-treatments.md` ainda esta `pending`, ou flipar o status para `done` sem a re-verificacao de duas pernas (metadata + vision).
- **A chave em disco:** escrever a chave em arquivo, log, flag ou sidecar.
- **O QA no implementador:** embutir o vision-check de print nos agentes de implementacao (e recurso sob demanda do operador).
- **A cena redescrita na lamina (v1.147.0+):** passar o ativo como `--input-references` **e** descrever a cena no prompt. O modelo reconcilia as duas e devolve uma terceira imagem — que nao e a aprovada.
- **O prompt sem direcao de imagem (v1.147.0+):** gerar uma colecao inteira reconstruindo a direcao a partir do conceito, com `core/brand/image-direction.md` disponivel e nao lida.

---

## Motion prompt — os eixos do MOVIMENTO (v1.96.0+)

Quando o slot declara `video_intent: still_to_video`, a still aprovada ganha um segundo prompt. Ele tem **outra gramatica**: os nove eixos de imagem descrevem **a cena**, e a cena ja esta resolvida no pixel aprovado. O motion prompt descreve **o que acontece com ela**.

**O erro mais caro e o mais comum: re-descrever a cena.** O modelo recebe a still como primeiro frame **e** uma descricao da cena, tenta reconciliar as duas, e devolve uma terceira imagem em movimento — que nao e a que foi aprovada. Se voce esta escrevendo substantivos do que aparece, esta escrevendo o prompt errado.

Seis eixos:

1. **Camera.** Estatica, deriva lenta, orbita, push-in, pull-back, handheld sutil. Amplitude declarada — "deriva de poucos graus", nao "movimento de camera".
2. **Ritmo.** A velocidade do que se move e se ela e constante. Video de hero costuma pedir **lento e continuo**; corte e aceleracao pertencem a outra classe de peca.
3. **Fisica da materia.** O que na cena se move **por natureza**: liquido, tecido, fumaca, luz atravessando, particula suspensa. E aqui que o video ganha do CSS — e o teste de se ele era necessario.
4. **Atmosfera.** Variacao de luz, profundidade, gradiente que respira. Sutil por default: atmosfera que chama atencao para si compete com o conteudo que o hero existe para apresentar.
5. **Loop.** Fecha em si (o ultimo frame reencontra o primeiro) ou termina? Loop mal fechado produz um salto visivel a cada repeticao, e ninguem revisa isso depois.
6. **Degradacao.** O que o front-end entrega quando o video nao roda: a **still aprovada como poster**, sob `prefers-reduced-motion`, conexao lenta e primeiro quadro. Declarar aqui e o que impede a implementacao de inventar.

**O que NAO entra:** composicao, enquadramento, paleta, tratamento fotografico, sujeito. Tudo isso ja foi decidido, aprovado e esta no arquivo que voce esta passando como primeiro frame.

## Prompt de composicao de LAMINA (v1.147.0+)

Quando o alvo e uma **lamina de brand book** (`--for=brandbook-plate`), a gramatica do prompt e outra. Os nove eixos descrevem **uma cena**; a lamina nao e uma cena — e uma **peca diagramada** cuja imagem ja foi aprovada e cujo texto ja foi escrito no plano.

**O erro que custa mais caro e o mesmo do motion prompt, por simetria: re-descrever a cena.** O modelo recebe o ativo aprovado como referencia **e** uma descricao da cena, tenta reconciliar as duas, e devolve uma terceira imagem — que nao e a que o operador aprovou.

O prompt de lamina compoe **cinco fontes**, nesta ordem:

1. **O conteudo da lamina** — o texto que aparece, **verbatim** do `00-plan.md`. Nao parafrasear: o texto foi escrito na voz da marca e passou pelo gate.
2. **O caso de composicao** — grid, margens, area segura, escala tipografica **daquele formato**, colocacao da assinatura, a gramatica casada (de `composition/cases/{case}.md`).
3. **A direcao institucional** — os principios de diagramacao e as relacoes tipograficas que governam a peca.
4. **A tipografia e a paleta travadas** — a familia nomeada e os papeis de cor com hex.
5. **O ativo aprovado** — passado como `--input-references`, **nunca redescrito**.

**O que NAO entra:** composicao da cena, enquadramento fotografico, sujeito, tratamento de imagem. Tudo isso ja esta resolvido no arquivo que voce esta passando como referencia.

**Limite honesto declarado.** Modelos de imagem renderizam texto com fidelidade variavel. Quando a lamina exige tipografia exata e o gerador nao a entrega em 3 tentativas, a saida canonica e o **tratamento humano** — entrada `pending` no `_asset-treatments.md` com `treatment_kind: typography_composition`, a instrucao literal e o `target_filename`. Mesmo precedente da vetorizacao (v1.87.0) e da conversao de video (v1.96.0): *o mecanizado e o default, o humano e a saida quando a maquina nao alcanca.* Insistir alem de 3 tentativas gasta dinheiro sem mudar o fato.

**QA da lamina.** Avaliar contra o `non_negotiable` declarado no plano, contra o caso de composicao (grid respeitado? assinatura na posicao? area segura preservada?) e contra a marca (tipografia certa? paleta certa?). "Esta bonita?" nao e criterio — o `non_negotiable` e.

## Entrega

Os ativos + sidecars ficam em `core/brand/assets/` ou `core/art-direction/assets/`, versionados no git (o `.gitattributes` do projeto marca `core/**/assets/*.{png,webp,jpg,jpeg}` como binario). Os sidecars `.md` ganham header canonico do hook (topic herdado da pasta pai). Ao fim, o agente atualiza o `README.md` do tema pai e roda `/brain-map rebuild`.
