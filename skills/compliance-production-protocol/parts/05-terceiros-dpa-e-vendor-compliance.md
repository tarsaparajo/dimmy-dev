---
parent: skills/compliance-production-protocol/SKILL.md
split_axis: parts
discriminator: 05-terceiros-dpa-e-vendor-compliance
must_read_together_with:
  - skills/compliance-production-protocol/SKILL.md
  - skills/compliance-production-protocol/parts/01-consent-e-bases-legais.md
  - skills/compliance-production-protocol/parts/02-dsr-e-rtbf.md
  - skills/compliance-production-protocol/parts/03-evidencia-auditavel-e-records.md
  - skills/compliance-production-protocol/parts/04-residency-e-transferencia-internacional.md
reading_contract: fragment_of_cohesive_set
---

> **FRAGMENTO do conjunto coeso `cs-compliance-production-protocol`.** Parte 05 de 5. Ler o índice + as 5 partes. Leitura parcial = `partial_substrate_read`.

# Parte 05 — Terceiros, DPA e Vendor Compliance

Instancia os domínios **(5) third-party-processors-dpa** e **(12) certifications-attestations** `[CONDICIONAL]`.

## 1. DPAs e cláusulas contratuais com processadores

- **Terceiro que trata dado pessoal por conta do produto é processador, e a relação exige contrato** — o DPA (data processing agreement). Sem ele, o tratamento pelo fornecedor não tem cobertura, independentemente da qualidade técnica do fornecedor.
- **O conteúdo mínimo que um DPA precisa cobrir**, no nível de requisito: objeto, duração, natureza e finalidade do tratamento; categorias de dado e de titular; instrução documentada (o processador só trata conforme instrução); confidencialidade do pessoal; medidas de segurança; **regime de sub-processamento** (autorização e notificação); **assistência no atendimento a DSR** (Parte 02) e nas avaliações de impacto; **notificação de incidente com prazo contratual** (§5); desfecho do dado na terminação (§6); e direito de auditoria/evidência.
- **A distinção controlador x processador determina as obrigações** e é decidida por quem define finalidade e meios — não pelo que o contrato chama. Fornecedor que usa o dado para finalidade própria (melhorar seu modelo, enriquecer sua base) é controlador nessa parte, e o relacionamento muda de natureza.
- **A redação e a negociação do contrato são jurídicas e humanas.** A autoria do texto pertence à família **F4 (legal/institucional)** de `content-writing-protocol`, com human-gate obrigatório. Este protocolo trata do que precisa existir, de como o contrato vira obrigação operável, e de como o produto prova que a cumpre.
- **Cláusula que ninguém instrumenta é cláusula morta.** Um prazo contratual de notificação de incidente sem alarme, ou uma obrigação de assistência a DSR sem canal definido, existe só no PDF.

## 2. Inventário vivo de sub-processadores

- **O inventário é o artefato operacional central desta parte.** Por fornecedor: finalidade, classes de dado tratadas, região de processamento, instrumento de transferência (Parte 04), status do DPA e sua versão, certificações vigentes com data de expiração, criticidade, e o responsável interno.
- **Vivo significa derivado e reconciliado, não digitado uma vez.** O inventário cruza com o que o sistema realmente chama — dependência nova que envia dado e não aparece no inventário é drift detectável, exatamente como uma finalidade sem entrada no ROPA (Parte 03 §2).
- **A segunda camada conta.** Os sub-processadores do seu processador tratam o mesmo dado; um fornecedor cuja lista de sub-processadores é opaca é um trecho não mapeado do seu próprio mapa de residency.
- **A obrigação de notificar mudança é bilateral e tem mecânica.** O fornecedor notifica com antecedência a inclusão/substituição de sub-processador (e o produto tem janela de objeção); o produto, por sua vez, publica sua própria lista e notifica seus clientes. Assinar a página de mudanças do fornecedor e ter um responsável que a lê é a implementação mais barata dessa obrigação — e a mais frequentemente ausente.
- **Mudança de sub-processador é reavaliação, não notificação protocolar:** pode alterar região, instrumento de transferência e perfil de risco de uma vez.

## 3. Vendor assessment proporcional ao dado tratado

- **A profundidade da avaliação é proporcional ao dado e ao risco, não ao tamanho do contrato.** Uma ferramenta gratuita que recebe dado de saúde merece mais escrutínio do que um contrato caro que só recebe dado agregado.
- **Eixos que definem o nível:** classe de dado (pessoal comum, sensível, de criança, financeiro, de saúde), volume, se há acesso a produção, se o fornecedor é caminho crítico, região e instrumento de transferência, e se o dado é usado pelo fornecedor para finalidade própria.
- **Níveis proporcionais**, do mais leve ao mais pesado: verificação documental (DPA + política + certificação vigente); questionário estruturado; revisão de evidência (relatório de auditoria, resultado de teste); avaliação aprofundada com direito de auditoria. Aplicar o nível pesado a todos os fornecedores garante que nenhum seja avaliado de verdade.
- **Reavaliação é periódica e disparada por evento** — renovação, incidente no fornecedor, mudança de escopo do dado, expiração de certificação, mudança de sub-processador. Avaliação feita uma vez na contratação envelhece com o fornecedor.
- **O resultado da avaliação é evidência** (Parte 03) e alimenta o mapa da Parte 04.

## 4. Certificações de terceiros como evidência herdada — e seus limites

- **Certificação do fornecedor é evidência útil**: reduz o custo da avaliação e substitui parte do questionário. Um relatório de auditoria independente diz mais que uma resposta de formulário preenchida pelo próprio fornecedor.
- **Os limites, que são a parte densa e a mais ignorada:**
  - **Escopo.** A certificação cobre determinados serviços, regiões e sistemas — não a empresa inteira. O serviço que você usa pode estar fora do escopo certificado.
  - **Período.** Um relatório cobre uma janela passada; entre o fim do período e hoje há uma lacuna que ninguém auditou.
  - **Tipo.** Há atestação de desenho de controle e há atestação de efetividade operacional ao longo do tempo — não são a mesma garantia.
  - **Exceções.** O relatório lista desvios encontrados; ler só a capa e arquivar é o padrão de consumo mais comum e o menos útil.
  - **Responsabilidade compartilhada.** Todo relatório declara controles que ficam com o cliente. Herdar a certificação sem implementar a parte do cliente é herdar a aparência, não o controle.
- **Certificação não transfere responsabilidade.** O controlador continua respondendo pelo tratamento; a certificação do processador é prova de diligência, não escudo.
- **Quando o produto é ele próprio o certificado** (domínio (12) aplicável), o escopo declarado precisa bater com o que os clientes assumem que está coberto — desalinhamento aqui é dívida contratual e reputacional.

## 5. Cadeia de notificação de breach

- **A pergunta que organiza tudo: quando o relógio começa?** O prazo legal tipicamente conta a partir do **conhecimento** do incidente pelo controlador, não da sua causa nem da conclusão da investigação. O valor corrente por regime é resolvido via Context7 e registrado com a data de consulta.
- **O relógio do fornecedor precisa ser menor que o seu.** Se o produto tem um prazo curto para notificar o regulador a partir do conhecimento, o DPA precisa obrigar o processador a notificar **sem demora indevida e com prazo contratual explícito** — caso contrário, o produto descobre tarde e estoura por dependência.
- **A cadeia é explícita: quem notifica quem, em que ordem, em quanto tempo.** Sub-processador -> processador -> controlador -> regulador e, quando o risco ao titular é alto, **-> titulares**. Cada elo tem responsável nomeado e canal, e a cadeia é ensaiada.
- **Notificação incompleta é caminho previsto, não falha.** Vários regimes admitem notificar em fases quando os fatos ainda estão sendo apurados — esperar a investigação terminar para notificar é o erro mais caro.
- **O critério de notificar o titular é o risco a ele**, não a gravidade técnica: um vazamento pequeno de dado sensível pode exigir notificação que um incidente grande de dado já público não exige.
- **O incidente e cada elo da notificação são evidência** (Parte 03), com timestamp confiável — a linha do tempo do incidente é a primeira coisa que o regulador pede. A **mecânica de detecção, contenção e forense é do `security-production-protocol` parte 05**; a **obrigação de notificar, o prazo e a cadeia são daqui**.

## 6. Saída e portabilidade na terminação do contrato

- **Terminação é evento de conformidade, não só comercial.** O DPA precisa declarar o desfecho do dado: devolução, apagamento, ou período de retenção limitado — com **prova do desfecho**, não apenas a promessa.
- **Portabilidade de saída é requisito de contratação, não de rescisão.** Formato exportável, cobertura (dado bruto, derivados, configuração, histórico), janela de disponibilidade e custo precisam estar acordados antes de existir atrito — negociar isso no momento da saída é negociar sem poder.
- **A cadeia de apagamento inclui os sub-processadores** e os backups do fornecedor — a mesma lógica da Parte 02 §3, agora do outro lado da fronteira, e sem controle direto sobre a execução. Daí a exigência de atestação de apagamento.
- **Concentração e dependência são risco de conformidade**, não só de arquitetura: fornecedor único e insubstituível para uma classe crítica de dado significa que uma falha de conformidade dele (certificação perdida, região alterada, incidente) vira uma falha do produto sem saída viável.
- **Terminação disparada por conformidade** — o fornecedor perde adequação, muda sub-processador de forma inaceitável ou sofre incidente grave — precisa ter caminho de execução conhecido, e não ser descoberta como impossível no dia em que for necessária.

**Foresight (por domínio):** qual fornecedor recebe hoje dado deste produto sem DPA assinado, ou com um DPA cuja versão ninguém sabe dizer? Se um sub-processador do seu fornecedor mudar de região amanhã, por qual caminho essa informação chega até alguém que possa agir — e em quanto tempo? Descoberto um incidente no fornecedor, o prazo contratual dele cabe dentro do seu prazo legal, e quem exatamente aperta o botão de notificar o regulador?

> Para detalhamento na modelagem (Lente 20 — Governance + Lente 28 — Privacy): o inventário de sub-processadores e a cadeia de notificação viram controles com RACI, cadência de reavaliação e prova auditável; a Lente 28 modela o risco ao titular como critério de notificação; a mecânica de detecção e resposta ao incidente é resolvida com o `security-production-protocol` parte 05.
