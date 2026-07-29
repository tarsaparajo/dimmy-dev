---
name: product-vision
description: Product Vision Writer — transforma um briefing bruto (texto livre, transcrição, anotações, documento fraco de outra IA) num documento de visão de produto ponta a ponta, narrativo e autocontido, escrito para um desenvolvedor técnico sem repertório de domínio. Aciona o agente product-vision-writer (que carrega a metodologia product-vision-narrative), materializa em core/product-vision/ e sugere destilar no briefing via /canonize (ou /ingest --from-core). Capacidade transversal opt-in recomendada como primeira etapa, antes do briefing-ingest.
argument-hint: "<briefing bruto inline OU caminho de arquivo com o briefing | refresh para re-leitura idempotente>"
non_user_invocable: false
protocol_skill_role: public_invocable
allowed-tools: [Read, Write, Edit, Glob, Grep, Bash]
---

# /product-vision — Product Vision Writer

## Contexto

O operador tem um **briefing bruto** (texto livre, transcrição de áudio, anotações soltas, ou um documento fraco de outra IA para superar) e quer um **documento de visão de produto ponta a ponta**: a descrição completa e definitiva do software, narrativa e assertiva, com toda decisão de produto tomada e narrada como fato — do porquê ao como, do caminho feliz à falha, da anatomia interna à tela que o usuário toca. A barra de qualidade é **o teste do desenvolvedor**: um dev competente e sem repertório de domínio termina a leitura sabendo construir o sistema sem fazer nenhuma pergunta de produto.

Esta é uma **capacidade transversal opt-in**, recomendada como **primeira etapa** de um projeto — **antes** do `briefing-ingest`. O documento gerado é uma visão detalhada e bem desenhada que o operador pode ler, refinar por conta própria, e então **destilar no briefing** via `/canonize core/product-vision/` (ou `/ingest --from-core core/product-vision/{doc}.md`). Em projeto já iniciado, propaga a partir do briefing e re-destila via canonização.

## Instruções

1. **Capturar as decisões de dono (human-gate).** Antes de acionar o agente, resolver com o operador as decisões de dono que a visão exige — mercado/escopo, plataforma, grau de autonomia, apetite de risco/custo, idioma. Formular no máximo duas a quatro perguntas objetivas (2-3 opções + recomendação). O agente roda autônomo e não dialoga; o que o operador não decidir, o agente decide pela opção mais defensável e **destaca no relatório de entrega**.
2. **Acionar o agente `product-vision-writer`** passando **explicitamente**: (a) o briefing bruto (inline ou caminho de arquivo); (b) as decisões de dono resolvidas no passo 1; (c) o **caminho de saída `core/product-vision/`** (repo root do projeto) — é o path que o agente obedece; sem ele o agente cairia no default "pasta do briefing".
3. O agente:
   - Lê a skill de metodologia `product-vision-narrative` (fonte da verdade do estilo) integralmente.
   - Minera o briefing (camada explícita + entrelinhas + restrições reais → tese honesta), projeta a linguagem ubíqua, esqueleta pelas 20 dimensões, escreve o documento em passadas e roda a verificação mecânica + editorial.
   - **Materializa o documento em `core/product-vision/{doc}.md`** (repo root). O documento é um **arquivo único**; se ultrapassar o limite de 20k tokens (P17), aplicar fragmentação coesa (P19 — índice + partes). O header canônico do artefato `core/` é injetado automaticamente pelo hook (o agente só grava).
   - Retorna o relatório de entrega: caminho + tamanho, decisões de dono tomadas em nome dele, enriquecimentos além do briefing, resultado da verificação.
4. **Sugerir a destilação.** Ao final, **NÃO** canoniza automaticamente. Sugere `/canonize core/product-vision/` (ou `/ingest --from-core core/product-vision/{doc}.md`) para que o `briefing-ingest` destile a visão no briefing estruturado. O operador pode antes ler e refinar o documento e só então pedir a destilação.
5. **Sugerir a camada arquitetural (opcional, v1.43.0+).** Para projetos com superfície de sistema ou componente agêntico, sugerir como etapa seguinte `/architecture-vision` — a visão arquitetural que **cobre** esta visão de produto, cruzando as 9 Harness Dimensions com os 14 Integration Planes por bounded context. Os dois substratos (product-vision + architecture-vision) são então destilados juntos no briefing, deixando o produto muito bem delimitado antes da modelagem. Não é obrigatória; produtos simples sem topologia relevante podem seguir direto para `/canonize`.
6. **Sugerir o escrutínio crítico (opcional, v1.55.0+).** Quando a visão estiver avançada e o operador quiser contestá-la antes de congelar, sugerir `/product-tribunal` — o conselho canônico fixo de 7 autoridades sênior de produto & negócio (a autarquia) que critica rigorosamente a visão, aponta trade-offs e riscos de curto/médio/longo prazo, e emite um veredito de prontidão. É um **loop crítico opt-in** (rodar → revisar a visão → repetir) antes de `/canonize`; materializa em rodadas datadas em `core/product-tribunal/` e não canoniza nada — o operador decide o que fazer com a crítica. Na mesma altura, o **`/completeness-audit`** acha o **essencial-mas-ausente** na visão (jornadas, telas, capabilities e affordances essenciais que passaram batido — ex.: a tela de login sem o checkbox de consentimento que a própria seção de compliance exige) e **elicita os requisitos latentes** — outro loop opt-in, em rodadas datadas, que para na materialização.

## Reentrada / refresh (v1.47.0+)

Quando o argumento é **`refresh`** (e `core/product-vision/` já existe), a capacidade opera em modo **idempotente**, simetrico aos oito irmãos transversais (harness/system-planes/data-vision/devops/security e os writers de design): o agente **re-lê os insumos** (briefing atual + o próprio documento de visão existente) e apresenta um **diff em duas etapas** ao operador — primeiro o que o briefing mudou desde a última escrita, depois a proposta de atualização do documento. A escrita é **aditiva e reconciliatória**: **nunca destrói customização humana** feita no documento; conflitos entre o briefing evoluído e a redação humana são apresentados como escolha, não sobrescritos silenciosamente. Sem `core/product-vision/` prévio, `refresh` degrada para uma escrita nova (avisando o operador). Isto dá ao product-vision a mesma reentrada idempotente que as demais capacidades transversais já tinham.

## Comandos de exemplo

```
/product-vision Um sistema que roda quase sozinho e me avisa só quando algo importante acontece, lendo dados de várias fontes...
/product-vision docs/briefing-bruto.md
/product-vision Transforma essa transcrição de áudio numa visão de produto ponta a ponta
```

## Pre-condicoes

- `metadata.yaml#active_track` resolvivel (projeto inicializado). Em projeto recém-inicializado (antes de qualquer `/ingest`), a capacidade opera sobre o briefing bruto fornecido no argumento.
- O briefing bruto fornecido inline ou como caminho de arquivo legivel.

## Pos-condicoes

- Pasta `{repo-root}/core/product-vision/` materializada com o documento de visão (arquivo único, ou índice + partes se fragmentado por P17/P19). Header canônico de `core_artifact` injetado pelo hook.
- Relatorio de entrega apresentado ao operador (decisões de dono, enriquecimentos, verificação).
- Sugestão de `/canonize core/product-vision/` para destilar no briefing (nao executada automaticamente).

## Posicao no pipeline

Capacidade **transversal opt-in**, recomendada como **primeira etapa** — **antes** do `briefing-ingest`. Nao bloqueia nem gate nenhuma transicao. Alimenta o briefing: a entrega e destilada no briefing estruturado via `/canonize` (ou `/ingest --from-core`), que é o modo canonico de absorver artefato empirico de `core/`. Invocavel tambem em projeto ja iniciado (propaga a partir do briefing e re-destila via canonizacao).

**Sequencia recomendada (v1.43.0+, estendida em v1.56.0+):** `/product-vision` -> `/architecture-vision` (opcional, para projetos com topologia de sistema/agentica — a camada arquitetural que cobre a visao de produto) -> loops de critica/completude opcionais (`/product-tribunal` = autarquia de produto & negocio; `/architecture-tribunal` = autarquia tecnica sobre a arquitetura; `/completeness-audit` = essencial-mas-ausente + elicitacao de requisitos), iterando a visao antes de congelar -> `/canonize` (ambos) -> briefing destilado -> `/harness` -> `/system-planes` -> `/data-vision` -> `/devops` -> `/compliance` -> `/security` -> `/deepen` -> `/readiness`.

## Referencias

- Agente acionado: `agents/briefing/product-vision-writer.md`.
- Skill de metodologia canonica (fonte da verdade do estilo): `skills/product-vision-narrative/SKILL.md`.
- Skill de destilacao: `skills/canonize/SKILL.md` (alias de `/ingest --from-core`) · `skills/ingest/SKILL.md`.
- Escrutinio critico opt-in (v1.55.0+): `skills/product-tribunal/SKILL.md` — o Product Tribunal critica a visao (loop critico) antes de `/canonize`.
- Completude opt-in (v1.56.0+): `skills/completeness-audit/SKILL.md` — acha o essencial-mas-ausente na visao + elicita requisitos, antes de `/canonize`.
- Protocolos: `_core/CORE_FOLDER_PROTOCOL.md`, `_core/EMPIRICAL_PROTOCOL.md`, `_core/SUBSTRATE_FILENAME_PROTOCOL.md`.

ARGUMENTS: $ARGUMENTS
