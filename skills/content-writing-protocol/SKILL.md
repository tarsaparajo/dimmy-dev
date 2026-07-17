---
name: content-writing-protocol
description: Protocolo canonico de AUTORIA de conteudo escrito na implementacao — a ponte entre a substancia ja materializada (phrasebook do product-defense, lexico multilingue, hierarquia de mensagem, voz de marca) e o TEXTO REAL que o produto exige: e-mails transacionais, push/notificacoes, mensagens de erro e empty states, onboarding, o texto real dos system prompts dos agentes-do-produto (transcrito da spec do _harness.md), e as descricoes de tools/skills do produto. Diferente da cadeia on-page (que ja tem dono: phrasebook -> wireframe -> art-direction -> impl-frontend), este protocolo cobre os tipos de conteudo que nenhum agente autorava. Consumido por impl-executor/impl-backend (autoria) e impl-reviewer (fidelidade). Nivel 3 de ortografia + chaves de i18n quando aplicavel.
non_user_invocable: true
protocol_skill_role: internal_canonical_reference
---

# Content Writing Protocol — Autoria de Conteudo na Implementacao

## Proposito e fronteira

Ate v1.52.0, a cadeia de autoria de conteudo era completa SO para copy on-page: `core/product-defense/02-copy-foundations.md` (phrasebook) -> wireframes (texto real) -> art-direction ("texto final" por element key) -> `impl-frontend` entrega -> executor usa verbatim, guardada por `art_direction_fidelity_gap`. **Essa cadeia fica INTOCADA.** Este protocolo cobre o que ela NAO alcanca — os tipos de conteudo escrito que nenhum agente autorava:

- e-mails transacionais (corpo);
- push / notificacoes;
- texto de mensagens de erro e empty states (a art-direction dirige o ESTADO visual; o TEXTO da mensagem nasce aqui);
- onboarding sem page doc de art-direction;
- o **texto real do system prompt** dos agentes-do-produto (transcrito da spec do `core/harness/agents/{id}/_harness.md`);
- as **descricoes de tools/skills** do produto (load-bearing para a precisao do tool-calling).

Consumido por `impl-executor` (rota de conteudo escrito) e `impl-backend` (conteudo produzido no servidor) para AUTORAR, e por `impl-reviewer` (`content_fidelity_gap`) para verificar. A substancia NUNCA e inventada — vem sempre das fontes canonizadas.

## Mapa de fontes de substancia (o que ler, graph-first)

Toda autoria ancora na substancia ja materializada. Resolver via grafo (`node_index` + `pointed_from_briefing: true`), nunca varrendo `core/`:

- **`core/product-defense/02-copy-foundations.md`** — o phrasebook = **copy candidata** (Nivel 3, locale primario): one-liners, value props por persona, vocabulario de CTA, palavras/claims PROIBIDOS. E a fonte primaria da copy do produto.
- **`core/product-defense/01-defense-core.md`** — a **hierarquia de mensagem** (one-liner + elevator + narrativas por audiencia), as **restricoes de tom**, e o **espaco negativo** (o que o produto NUNCA afirma). Todo conteudo respeita o espaco negativo — claim fora dele e proibido.
- **`core/product-defense/lexicon/{locale}.md`** — o lexico canonico multilingue em 3 classes: `brandable_never_translate`, `translate_canonical`, `adapt_per_locale`. Todo termo de marca segue sua classe.
- **`core/brand/01-brand-universe.md`** — a voz e a personalidade da marca (quando canonizada).
- **`core/art-direction/`** — a personalidade de escrita por pagina (quando canonizada) — a mesma voz que a art-direction vestiu na copy on-page governa o tom dos demais conteudos.

Sem `core/product-defense/` canonizado: escrever a partir do briefing + brand com **ack do operador** (degradacao documentada, nao bloqueio) — nunca inventar mensagem nova.

## Autoria por tipo de conteudo

**E-mails transacionais.** Estrutura: subject (curto, orientado a acao), preview text, corpo (ancorado a jornada que o disparou — confirmacao, recuperacao de senha, recibo, convite), CTA (rotulo real). Voz do phrasebook; claims dentro do espaco negativo; Nivel 3 no locale. O que o e-mail AFIRMA vem do product-defense; a forma se adapta ao canal.

**Push / notificacoes.** Texto curto, uma acao clara, voz consistente. Respeita a hierarquia de mensagem (nao promete o que o espaco negativo proibe).

**Mensagens de erro + empty states.** A art-direction dirige o ESTADO (skeleton/loading/error como regiao visual); **este protocolo autora o TEXTO**: util, orientado a proxima acao, voz-consistente, NUNCA erro tecnico cru ("500 Internal Server Error" nao e mensagem de usuario). O empty state diz o que fazer, nao so que esta vazio.

**Onboarding.** Quando ha page doc de art-direction, a copy segue a cadeia on-page. Quando NAO ha (fluxo de onboarding nao modelado como pagina), autorar aqui a partir do phrasebook + jornada de primeira sessao.

**Transcricao de system prompt (agentes-do-produto).** O `core/harness/agents/{id}/_harness.md` contem, por doutrina de briefing/modelagem, apenas **diretrizes ricas do que o system prompt deve cobrir — NAO o texto na integra**. Esta e a fronteira canonica upstream e ela permanece intocada. **Na implementacao**, o texto real do prompt e a **materializacao DA spec** — nao uma mudanca da doutrina. Ao transcrever:

- cobrir TODAS as diretrizes do `_harness.md` (identidade, contexto, skills/tools, protocolos, comunicacao, permissao, controle, observabilidade) — nenhuma diretriz fica de fora;
- respeitar a postura de raciocinio declarada (`reasoning_control`): quando `cot_explicit_native_off` (default forte), **construir os passos de Chain-of-Thought explicito NO proprio prompt** — passos de raciocinio nomeados e observaveis — em vez de delegar ao reasoning nativo do modelo (caixa-preta);
- materializar os guardrails declarados como instrucoes explicitas no prompt (o que fazer, o que recusar, quando escalar);
- versionar o prompt conforme o eixo `System prompt artefato` da Lente 21 (arquivo versionado / + testes contra evals / + revisao+rollout+ownership) — os evals do `impl-eval-executor` rodam CONTRA este texto, entao ele precisa existir e ser versionado.

**Descricoes de tools/skills (do produto).** A descricao de uma tool e **load-bearing para a precisao do tool-calling** (doutrina do `harness-production-protocol` parte 02) — um agente escolhe a ferramenta certa pela qualidade da descricao. Escrever: verbo-primeiro, sem ambiguidade, com docs de cada parametro (tipo, obrigatoriedade, formato) e uma linha de **quando usar / quando NAO usar**. A descricao e para o modelo consumir, nao para humano — precisa, nao literaria.

## Nivel 3 de ortografia + chaves de i18n

- **Nivel 3.** Todo conteudo voltado ao usuario final e escrito na **ortografia completa do locale-alvo** (acentos, diacriticos, convencoes) — a regra de Idioma Nivel 3 do plugin. "Preocupacao" sem acento em pt-BR e bug; escrever "Preocupação".
- **Chaves de i18n (cross Lente 29 / Tema i18n).** Quando o produto e multi-locale hoje (`len(supported) > 1`) OU planeja locales futuros (`expansion_strategy == i18n_via_branches`), o conteudo **nasce ja externalizado** — em chave de i18n + token no arquivo do locale primario, nunca concatenado no codigo. Assim a futura branch `i18n-*` apenas traduz. O finding `i18n_externalization_gap` (impl-reviewer) cobra a violacao. Para plataformas nativas, a chave vive no resource system nativo (`.strings`/stringsdict, resource values/quantity strings, resource bundles — eixo Native-platform localization da Lente 29).

## Fidelidade (o que o impl-reviewer cobra)

- **Substancia nunca inventada** — vem do phrasebook/defense; conteudo que afirma algo fora do espaco negativo e quebra.
- **Classes do lexico respeitadas** — termo `brandable` nunca traduzido; `translate_canonical` na forma canonica; `adapt_per_locale` adaptado.
- **Restricoes de tom respeitadas** — a voz do product-defense/brand governa.
- **Ortografia Nivel 3** no locale.
- **Prompt cobre todas as diretrizes** do `_harness.md` + respeita a postura de raciocinio.
- **Tool descriptions** seguem a doutrina (verbo-primeiro, parametros, quando-usar).

Consumidores: `agents/implementing/impl-executor.md` (rota de conteudo escrito), `agents/implementing/impl-backend.md` (conteudo de servidor + transcricao de prompt), `agents/implementing/impl-reviewer.md` (`content_fidelity_gap`).
