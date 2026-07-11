---
name: image-prompt-craft
description: Metodologia canonica de redacao de prompts de imagem em nivel de direcao de arte, mais o loop de QA com vision. O agente escreve o prompt a mao (multi-paragrafo, composicao/luz/textura/mood carregando o universo da marca); o script hooks/generate_image.py so gera; o agente avalia a imagem com vision e itera. Consumida internamente pelo agente brand-asset-producer. Preserva a proibicao do prompt-frase e a disciplina de proveniencia.
non_user_invocable: true
protocol_skill_role: internal_canonical_reference
---

# Image Prompt Craft — Prompts de Direcao de Arte e QA com Vision

## O que esta skill produz

Ativos de imagem intencionais para o brand book e para o site, materializados em `core/brand/assets/` ou `core/art-direction/assets/`, cada um com um sidecar de proveniencia. A skill governa tres coisas: como o agente ESCREVE o prompt (a mao, nivel de direcao de arte), como o script GERA a imagem (so gera), e como o agente AVALIA o resultado (vision + iteracao).

A divisao de trabalho e o coracao. **O prompt e autoria do agente** que opera na CLI/IDE — nao ha custo de token da OpenAI na redacao do prompt, so na geracao da imagem. **O script `hooks/generate_image.py` so gera** — recebe o prompt pronto e devolve o pixel. **A avaliacao e do agente**, com sua capacidade de vision. Esta divisao permite prompts ricos e um controle de qualidade real sem terceirizar o julgamento.

Redacao neutra multi-provider: nunca cite o provider da IDE/CLI por nome — o agente que opera pode ser qualquer cliente MCP.

---

## Contrato de invocacao

O agente `brand-asset-producer` chega com: `core/brand/01-brand-universe.md` (o conceito imagetico e o tratamento fotografico — a substancia dos prompts); `core/brand/03-brand-decisions.md` (o mundo de cor da marca); quando vem da art-direction, a descricao do slot de imagem daquela secao; e a chave OpenAI + o modelo, fornecidos pelo operador EM CONVERSA (nunca persistidos). O `imagery-archetypes/_index.md` do portal fornece a lente imagetica casada (incluindo arquetipos destilados de uma referencia de inspiracao, quando houver).

**Pre-condicao:** `core/brand/01-brand-universe.md` (o tratamento fotografico e o mundo de cor alimentam o prompt). Sem universo, nao ha do que projetar o prompt.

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

---

## Fase 2 — Gerar (o script)

Escreva o prompt num arquivo e invoque o script:

```
OPENAI_API_KEY=<chave-do-operador> python3 hooks/generate_image.py \
  --model <modelo-informado-pelo-operador> --prompt-file <path> \
  --out core/{brand|art-direction}/assets --basename <slug> --format webp
```

A chave vem SO da variavel de ambiente, fornecida em conversa pelo operador — nunca escrita em disco, nunca ecoada, nunca no sidecar. O modelo e informado pelo operador (sem default). O script salva a imagem e imprime o path.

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

---

## Fase 4 — Sidecar de proveniencia

Para cada `foo.webp` gerado e aprovado, escreva `foo.md` ao lado, conforme `schemas/core/brand-asset-sidecar-schema.md`: o prompt VERBATIM da tentativa aprovada, o modelo, os parametros (size/quality/format), o numero de iteracoes, o veredito de QA, os `brand_anchor_refs` (que secoes da marca/art-direction o ativo serve), e a data. A chave NUNCA aparece no sidecar. O sidecar torna o PROMPT reproduzivel — o pixel nao e reproduzivel, e por isso o binario e versionado no git.

---

## Anti-padroes

- **O prompt-frase:** uma linha generica em vez de um brief multi-paragrafo de direcao de arte.
- **A cor generica:** gerar imagem fora do mundo de cor da marca.
- **O pulo do QA:** aceitar a primeira geracao sem avaliar com vision.
- **A serie incoerente:** multiplas imagens que nao se reconhecem como do mesmo universo.
- **A chave em disco:** escrever a chave em arquivo, log, flag ou sidecar.
- **O QA no implementador:** embutir o vision-check de print nos agentes de implementacao (e recurso sob demanda do operador).

---

## Entrega

Os ativos + sidecars ficam em `core/brand/assets/` ou `core/art-direction/assets/`, versionados no git (o `.gitattributes` do projeto marca `core/**/assets/*.{png,webp,jpg,jpeg}` como binario). Os sidecars `.md` ganham header canonico do hook (topic herdado da pasta pai). Ao fim, o agente atualiza o `README.md` do tema pai e roda `/brain-map rebuild`.
