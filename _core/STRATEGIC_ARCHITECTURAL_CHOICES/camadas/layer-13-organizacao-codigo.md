---
parent: _core/STRATEGIC_ARCHITECTURAL_CHOICES.md
split_axis: camadas
discriminator: layer-13-organizacao-codigo
reading_contract: fragment_of_cohesive_set
cohesive_set_id: cs-strategic-architectural-choices
must_read_together_with:
  - _core/STRATEGIC_ARCHITECTURAL_CHOICES/camadas/layer-01-estilo-macro.md
  - _core/STRATEGIC_ARCHITECTURAL_CHOICES/camadas/layer-02-composicao-produto.md
  - _core/STRATEGIC_ARCHITECTURAL_CHOICES/camadas/layer-03-organizacao-dominio.md
  - _core/STRATEGIC_ARCHITECTURAL_CHOICES/camadas/layer-04-backend-aplicacao.md
  - _core/STRATEGIC_ARCHITECTURAL_CHOICES/camadas/layer-05-frontend-experiencia.md
  - _core/STRATEGIC_ARCHITECTURAL_CHOICES/camadas/layer-06-dados-persistencia.md
  - _core/STRATEGIC_ARCHITECTURAL_CHOICES/camadas/layer-07-eventos-mensagens.md
  - _core/STRATEGIC_ARCHITECTURAL_CHOICES/camadas/layer-08-infra-deploy.md
  - _core/STRATEGIC_ARCHITECTURAL_CHOICES/camadas/layer-09-multi-tenant.md
  - _core/STRATEGIC_ARCHITECTURAL_CHOICES/camadas/layer-10-seguranca-governanca.md
  - _core/STRATEGIC_ARCHITECTURAL_CHOICES/camadas/layer-11-superficies-cliente.md
  - _core/STRATEGIC_ARCHITECTURAL_CHOICES/camadas/layer-12-ai-agentic.md
  - _core/STRATEGIC_ARCHITECTURAL_CHOICES/camadas/layer-13-organizacao-codigo.md
  - _core/STRATEGIC_ARCHITECTURAL_CHOICES/camadas/layer-14-decisoes-transversais.md
  - _core/STRATEGIC_ARCHITECTURAL_CHOICES/sintese-horizontal-e-casos.md
---

> ⚠️  **FRAGMENTO DE CONJUNTO COESO (P19)** — Este arquivo é uma parte do substrato fragmentado `_core/STRATEGIC_ARCHITECTURAL_CHOICES.md` (eixo `camadas`, discriminador `layer-13-organizacao-codigo`). Ele NÃO é autossuficiente. As 14 camadas são lidas em conjunto pelo `architecture-gate` para congelar a forma do sistema. Para entender a verdade arquitetural completa, leia o conjunto coeso via `/brain-query cohesive STRATEGIC_ARCHITECTURAL_CHOICES` ou abra o índice em `_core/STRATEGIC_ARCHITECTURAL_CHOICES.md`.
>
> **Conjunto coeso:** índice + 14 camadas + 1 síntese horizontal/casos canônicos = 16 arquivos.


---

## 13. Organização de Código
> **Diagnóstico:** como o código do produto é organizado em repositórios, pastas e pacotes?

Esta camada cobre decisões de organização de código que afetam coordenação de times, ciclo de release, e reuso entre superfícies. Produto multi-superfície torna essa decisão estratégica e visível.

### Eixos de decisão estruturais

**Eixo 1 — Granularidade de repositório.** Em quantos repos o código vive? Opções estruturais: monorepo único (todo código em um repo, mesmo backend e múltiplas superfícies); polyrepo (cada serviço/superfície em repo próprio); monorepo por domínio (vários monorepos, cada um com vertical de domínio); monorepo por tipo (um repo para frontend, um para backend, um para infra).

**Eixo 2 — Tooling de monorepo.** Se monorepo, qual o tooling? Opções estruturais: Nx; Turborepo; Lerna (legado); pnpm workspaces puro; Yarn workspaces; Bazel (raro fora de big tech); cargo workspaces (Rust); Gradle multi-project (JVM).

**Eixo 3 — Estrutura de pastas dentro do monorepo.** Como o monorepo é dividido internamente? Opções estruturais: por tipo (apps/ + packages/ + services/); por domínio (cada pasta de primeiro nível é um domínio com tudo dentro); por superfície (apps/web/, apps/mobile/, apps/extension/, services/api/); híbrido (apps/ por superfície + packages/ compartilhados + services/ por domínio).

**Eixo 4 — Política de pacotes compartilhados.** O que vai em pacote compartilhado e o que fica local? Opções estruturais: nada compartilhado (cada superfície tem cópia); só types/contratos compartilhados; types + validação compartilhados; types + validação + lógica de domínio compartilhada; tudo compartilhado exceto UI.

**Eixo 5 — Política de import e fronteiras.** Quais regras governam imports entre módulos/pacotes? Opções estruturais: sem regras (qualquer um importa qualquer um); ESLint rules informais; Nx project boundaries enforced em CI; Bazel BUILD targets; arquitetura imposta por estrutura de filesystem com check em CI.

**Eixo 6 — Política de versionamento de pacotes internos.** Como pacotes compartilhados são versionados? Opções estruturais: sempre na main, sem versão (todo o monorepo se move junto); SemVer com changesets; tags por pacote; lock-step (todos os pacotes têm a mesma versão).

**Eixo 7 — Política de CI por mudança.** Como CI decide o que rodar quando algo muda? Opções estruturais: tudo sempre (lento mas simples); affected projects (Nx, Turbo — só roda o que foi afetado); paths filters (GitHub Actions com filtros de path); pipelines independentes por subprojeto.

### Cartões de decisão

| Escolha                          | Recomendação de quando usar                                   | Atenção                                |
| -------------------------------- | ------------------------------------------------------------- | -------------------------------------- |
| **Monorepo único**               | Time pequeno-médio, alto reuso entre superfícies, coordenação importante | Pode crescer e ficar lento sem tooling |
| **Polyrepo**                     | Times muito independentes com ciclos de release distintos, baixo reuso | Coordenação de mudanças cross-repo é dolorosa |
| **Monorepo por domínio**         | Empresa com múltiplos produtos com ferramentas próprias       | Complexidade média; bom para Parajo se tiver múltiplos produtos |
| **Nx**                           | Stack TS/JS pesado, múltiplas apps e libs                     | Curva de aprendizado; adiciona estrutura |
| **Turborepo**                    | Mais leve que Nx, bom para projetos médios                    | Menos features que Nx                  |
| **pnpm workspaces puro**         | Time confortável com ferramentas baixo nível                  | Faz menos por você; precisa montar tooling |
| **Apps/ + packages/ + services/**| Estrutura padrão monorepo TS                                  | Boa default                            |
| **Project boundaries em CI**     | Times que querem garantir arquitetura sem disciplina manual   | Adiciona configuração; vale a pena    |
| **Affected projects em CI**      | Monorepo grande onde rodar tudo é caro                        | Precisa de lockfile preciso e cache  |

### Decisão no Architecture Gate

Esta camada inteira é decidida no Architecture Decision Gate. Influencia diretamente Lei de Conway (camada 1, com modelagem na Onda 3): topologia de times deve ser coerente com topologia de repositórios. **A separação de backend por domínio também é decisão estratégica**: se o Estilo Macro (camada 1) for monolito modular, o backend é um único deployable mas pode ser organizado internamente por domínio (apps/api/src/billing/, apps/api/src/clinical/, apps/api/src/notifications/); se for microservices, backend é múltiplos deployables com repos próprios ou pastas em monorepo. A decisão de pasta de backend por domínio só faz sentido depois que o Gate decidiu o Estilo Macro — o briefing original mencionou "back-end de notificação separado por domínio" como possibilidade, e essa possibilidade só é realizável dentro de certas escolhas de Estilo Macro.

---
