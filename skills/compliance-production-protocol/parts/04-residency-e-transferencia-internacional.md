---
parent: skills/compliance-production-protocol/SKILL.md
split_axis: parts
discriminator: 04-residency-e-transferencia-internacional
must_read_together_with:
  - skills/compliance-production-protocol/SKILL.md
  - skills/compliance-production-protocol/parts/01-consent-e-bases-legais.md
  - skills/compliance-production-protocol/parts/02-dsr-e-rtbf.md
  - skills/compliance-production-protocol/parts/03-evidencia-auditavel-e-records.md
  - skills/compliance-production-protocol/parts/05-terceiros-dpa-e-vendor-compliance.md
reading_contract: fragment_of_cohesive_set
---

> **FRAGMENTO do conjunto coeso `cs-compliance-production-protocol`.** Parte 04 de 5. Ler o índice + as 5 partes. Leitura parcial = `partial_substrate_read`.

# Parte 04 — Residency e Transferência Internacional

Instancia os domínios **(3) cross-border-transfer-residency** e parte de **(5) third-party-processors-dpa**.

## 1. Residency como requisito derivado do regime

- **Residency não é uma preferência de arquitetura; é um requisito derivado** de um regime concreto, de uma cláusula contratual com um cliente, ou de uma exigência setorial. A pergunta canônica antes de qualquer decisão de infraestrutura é: *qual norma exige que este dado repouse aqui, e sobre qual classe de dado ela incide?*
- **A obrigação incide sobre classes de dado, não sobre "o sistema".** Raramente tudo precisa ficar numa região; tipicamente uma classe (dado de saúde, dado de pagamento, dado de cidadão de determinada jurisdição) é que está sujeita. Tratar o requisito como global encarece e complica sem cumprir melhor.
- **Repousar e processar são obrigações distintas.** Alguns regimes exigem armazenamento local; outros restringem o processamento; outros ainda apenas condicionam a transferência a salvaguardas. Confundi-los produz arquitetura errada nos dois sentidos (excesso ou lacuna).
- **A MECÂNICA de região de infraestrutura é do `devops-production-protocol`** (escolha de região, topologia multi-região, roteamento, replicação, localização do backup). Este protocolo declara o **requisito**: qual classe, qual jurisdição, qual base, e o que constitui violação.
- **O enforcement no dado — particionamento por região, chave de tenancy com dimensão de jurisdição, bloqueio de leitura cruzada — é mecânica do `security-production-protocol`.** O requisito de que exista enforcement, e não apenas convenção, é daqui.
- **Residency declarada e não verificada é o pior dos mundos:** promete-se ao cliente, escreve-se no contrato, e ninguém testa se um caminho de leitura cruzada existe.

## 2. Salvaguardas de transferência internacional

- Quando o dado precisa cruzar fronteira, a transferência exige **base própria**, no nível de requisito: **decisão de adequação** da jurisdição de destino, **cláusulas contratuais padrão (SCCs)**, **regras corporativas vinculantes (BCRs)**, ou derrogação específica e excepcional. O instrumento vigente e sua redação corrente são resolvidos via Context7 — este protocolo cita o instrumento pelo nome estável.
- **A salvaguarda é por par origem-destino e por finalidade**, não uma declaração genérica de "usamos SCCs". Um mesmo produto pode ter vários instrumentos simultâneos, e cada um cobre um fluxo específico.
- **Avaliação de impacto da transferência**: além do instrumento, vários regimes exigem examinar o contexto do destino (acesso de autoridades locais, recursos jurídicos disponíveis) e adotar medidas suplementares. O julgamento é jurídico e humano; o requisito de que exista e esteja registrado é de engenharia de conformidade.
- **Instrumento tem ciclo de vida.** Adequações são revogadas, cláusulas são substituídas, versões expiram. Instrumento sem data de revisão vira invalidade silenciosa — o relacionamento entre instrumento e sub-processador vive no inventário da Parte 05.
- **A transferência executada é evento regulado** (Parte 03 §1): registra-se o quê, para onde, sob qual instrumento e quando.

## 3. O mapa de onde o dado REALMENTE repousa e transita

- O artefato central desta parte é um **mapa de fato, não de intenção** — cada classe de dado cruzada com todos os lugares onde ela repousa e por onde ela passa. O inventário mínimo de destinos frequentemente esquecidos:
  - **CDN e edge** — cache de resposta com conteúdo pessoal em PoPs no mundo inteiro; edge functions executando em região arbitrária.
  - **Backups, snapshots e réplicas de DR** — frequentemente em região diferente da primária, por desenho de resiliência.
  - **Observabilidade e telemetria** — logs, traces e session replay costumam sair para um SaaS cuja região ninguém escolheu.
  - **Provedores de modelo / LLM e serviços de IA** (§5 abaixo).
  - **E-mail transacional, notificação push, SMS, suporte, CRM, analytics, feature flags, error tracking.**
  - **Sub-processadores dos sub-processadores** — a segunda camada, quase nunca mapeada (Parte 05).
  - **Acesso de suporte e engenharia** — visualizar dado de outra região a partir de um console é transferência, mesmo sem cópia persistida.
- **O mapa é derivado e verificável**, não uma lista mantida a mão: cruza com o inventário de sub-processadores (Parte 05) e alimenta o ROPA (Parte 03 §2).
- **Uma linha nova no mapa é uma decisão de conformidade**, não uma escolha de infraestrutura silenciosa — adicionar um SaaS ao produto é adicionar um destino de dado.

## 4. O anti-padrão canônico — a transferência invisível via terceiro

- **A transferência invisível** é aquela que ninguém decidiu e ninguém registrou: a biblioteca de front-end que chama um endpoint próprio, o SDK de analytics que envia payload bruto, o error tracker que captura o corpo da requisição com PII, o widget de suporte que carrega de outro domínio, o webhook que entrega dado a um endpoint fora da região.
- **É invisível porque a decisão foi tomada em outra linguagem** — "adicionar uma dependência", "instalar um script", "integrar uma ferramenta" — e nunca passou pelo vocabulário de destinatário de dado.
- **O antídoto é fazer a fronteira aparecer**: toda saída de dado do sistema é um destino declarado, com região e base de transferência. O que não está no mapa não deveria conseguir sair — e o mecanismo que impede a saída não declarada é mecânica do `security-production-protocol` (egress, CSP, allowlist de destino).
- **Mudança de sub-processador do fornecedor também é transferência nova.** O fornecedor troca de provedor de nuvem ou adiciona uma região, e o mapa do produto muda sem que ninguém tenha alterado uma linha de código — daí a obrigação contratual de notificação prévia (Parte 05).
- **Payload cru é o multiplicador.** Enviar o objeto inteiro para uma ferramenta que precisava de dois campos transforma uma integração trivial numa transferência internacional de dado sensível. Minimização na fronteira é o controle mais barato desta parte.

## 5. Localização de processamento por LLM e provedor de IA — o caso denso e moderno

- **Chamar um modelo é enviar dado para um terceiro, em uma região, sob um contrato.** É o caso onde a transferência invisível é mais fácil de acontecer e mais difícil de reverter, porque o dado vai no prompt — sem schema, sem filtro, misturado com contexto recuperado.
- **As perguntas que definem a conformidade da chamada:** em qual região o provedor processa a inferência; se o provedor usa o input para treinamento (e se o opt-out está contratado, não só disponível); qual a retenção do prompt e da resposta no lado do provedor; se há sub-processadores por trás do endpoint; e se existe variante regional ou implantação dedicada que satisfaça o requisito.
- **O contexto montado é a superfície real.** Um sistema RAG envia ao provedor tudo o que o recuperador trouxe — inclusive dado de outros titulares que estava no mesmo corpus. A minimização acontece na montagem do contexto, antes da chamada, e é onde a obrigação encontra o `harness`.
- **Roteamento por jurisdição como padrão de arquitetura:** quando classes de dado têm requisitos diferentes, o produto roteia para provedor/região/implantação distintos — ou degrada para um caminho sem modelo. Fallback silencioso para um provedor de outra região quando o primário falha é violação disfarçada de resiliência.
- **Retenção no lado do provedor é retenção do produto.** Prompt guardado trinta dias no fornecedor é dado pessoal existindo fora da fronteira por trinta dias, e precisa aparecer no mapa, no ROPA e no plano de RTBF (Parte 02) — inclusive nos artefatos derivados como embeddings hospedados.
- **Decisões automatizadas com efeito relevante** acionam o domínio (10) `[CONDICIONAL]` (`ai-governance-algorithmic-accountability`) e trazem obrigações próprias — transparência, revisão humana, registro da decisão como evidência (Parte 03).

**Foresight (por domínio):** listando todos os destinos por onde o dado deste produto passa (CDN, telemetria, e-mail, suporte, provedor de modelo, backup de DR), qual deles ninguém escolheu conscientemente — e em que região ele está? Qual classe de dado tem requisito de residency, e existe hoje um caminho de leitura que atravessa a fronteira sem que nada o impeça? O que exatamente o provedor de modelo faz com o prompt: em que região processa, por quanto tempo retém, e o opt-out de treinamento está contratado ou apenas disponível?

> Para detalhamento na modelagem (Lente 20 — Governance + Lente 28 — Privacy): o mapa de transferências vira controle mapeado a requisito com revisão periódica dos instrumentos e RACI de aprovação de novo destino; a Lente 28 modela a avaliação de impacto da transferência; a região concreta e a topologia multi-região são resolvidas com `core/devops/` pós-Stack Gate.
