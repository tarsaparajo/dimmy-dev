---
parent: skills/devops-production-protocol/SKILL.md
split_axis: parts
discriminator: 02-iac-e-provisionamento
must_read_together_with:
  - skills/devops-production-protocol/SKILL.md
  - skills/devops-production-protocol/parts/01-plataforma-e-ambientes.md
  - skills/devops-production-protocol/parts/03-pipelines-ci.md
  - skills/devops-production-protocol/parts/04-cd-gitops-e-release.md
  - skills/devops-production-protocol/parts/05-operacao-continua-dx-e-custo.md
reading_contract: fragment_of_cohesive_set
---

> **FRAGMENTO do conjunto coeso `cs-devops-production-protocol`.** Este e o Parte 02 de 5. Ler o indice + as 5 partes. Leitura parcial = `partial_substrate_read`.

# Parte 02 — IaC e Provisionamento

Instancia o dominio **(6) IaC, Provisioning & Drift**.

## 1. IaC como fonte da verdade unica (zero ClickOps)

O invariante de entrega #2 (`_delivery-invariants`): **toda infraestrutura nasce de codigo versionado**. Nenhum recurso de prod existe por um clique no console. A consequencia pratica: ambientes sao reproduziveis (parte 01 §2 environment parity), promotion e confiavel, e disaster recovery e reconstruivel a partir do codigo.

- **Padrao (nivel de ferramenta permitido):** Terraform / OpenTofu / Pulumi / CDK / CloudFormation. A escolha e do Stack Gate; o `impl-devops` resolve a sintaxe via Context7 (+ AWS IaC MCP quando AWS).
- **Anti-padrao — ClickOps:** recurso clicado no console e irreproduzivel e invisivel ao drift detection. Mitigacao: importar para IaC ou recriar via codigo.

## 2. Layout de modulos

- **Modulos reusaveis + composicao por ambiente.** Infra descrita como modulos (rede, compute, banco, fila); cada ambiente e uma composicao dos mesmos modulos com parametros diferentes (escala/dados). Isso materializa environment parity no codigo.
- **Camadas.** Separar infra de longa vida (rede, contas, DNS) da infra de aplicacao (compute, servicos) — blast-radius diferente, cadencia de mudanca diferente.
- **DRY sem over-abstracao.** Modulo compartilhado quando o padrao se repete 3+ vezes; duplicacao tolerada abaixo disso (evita abstracao prematura que trava evolucao).

## 3. State management

- **State remoto, versionado, com lock.** O estado do IaC (quando a ferramenta usa state — Terraform/OpenTofu) vive em backend remoto (nunca local), com locking (dois applies concorrentes nunca corrompem) e backup/versionamento.
- **Isolamento de state por ambiente.** State separado por ambiente/camada — blast-radius de um apply contido.
- **Anti-padrao — state sem lock:** applies concorrentes corrompem o estado. Mitigacao: backend com lock nativo.
- Ferramentas sem state (CDK/Pulumi com backend proprio, CloudFormation) seguem a mesma disciplina de isolamento e versionamento pelo mecanismo equivalente.

## 4. IaC em PaaS (config-as-code)

Mesmo em PaaS gerenciado (parte 01 §1.2), o invariante zero-ClickOps se aplica em forma reduzida: **a config da plataforma vive como config-as-code versionada** (arquivo de config do PaaS no repo), nunca clicada no dashboard. O que muda e o escopo — o PaaS opera a infra fisica, mas a config declarativa da plataforma e codigo versionado e revisavel.

## 5. Plan/apply gates

- **Plan revisado antes de apply.** Toda mudanca de infra gera um `plan` (diff do que vai mudar) revisado no PR antes de qualquer `apply`. O plan e o gate.
- **Apply em prod e human-gated (INVARIANTE 6 do protocolo).** O `impl-devops` NUNCA aplica em infra real — para no `plan`/`validate`. O apply e acao humana explicita, fora do agente.
- **Ordem canonica de validacao (o ladder do impl-devops):** `fmt`/`lint` -> `validate` (sintaxe/schema) -> `plan`/`dry-run` (diff) -> `policy check` (policy-as-code). Falha em qualquer degrau bloqueia.

## 6. Drift detection

- **Drift = divergencia entre declarado e real.** Deteccao periodica (scheduled) compara o estado real da infra com o IaC. Drift e **alerta rastreavel**, nunca surpresa descoberta num incidente.
- **Resposta ao drift:** reconciliar (re-apply do IaC) ou incorporar (se a mudanca manual foi legitima, traze-la para o codigo). Nunca ignorar.

## 7. Policy-as-code

- **Conformidade checada no plan.** Regras (tags obrigatorias para atribuicao de custo, sem bucket/recurso publico acidental, encryption obrigatoria, sem porta aberta ampla) rodam como policy-as-code no `plan`, bloqueando mudanca nao-conforme antes do apply.
- **Fronteira com Security e Custo:** os **requisitos** de policy de seguranca (o que deve ser proibido) vem de `security-domains`/`security-production-protocol` (dominio infrastructure-network-resilience); os de custo (tagging obrigatorio) do dominio 12. Esta parte possui a **mecanica** de rodar a policy no pipeline; os requisitos vem dos protocolos daqueles dominios.

> **Fronteira:** como o pipeline dispara o plan/apply e federa credenciais para a nuvem esta na Parte 03. Esta parte cobre o QUE o IaC descreve e COMO o state/drift/policy sao geridos.
