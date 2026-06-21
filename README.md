<div align="center">

# Dimmy Dev

![Dimmy Dev](assets/hero.png)

**Briefing em linguagem natural → projeto modelado, especificado, implementado e evoluível.**
Sistema operacional de documentação, evolução arquitetural e implementação de código — agente *schema-driven* e *spec-driven*, multi-provider.

[![Versão](https://img.shields.io/badge/versão-1.30.0-green.svg)](.claude-plugin/plugin.json)
[![Providers](https://img.shields.io/badge/providers-Claude%20Code%20·%20OpenCode%20·%20Codex-blue.svg)](#instalação)
[![Licença](https://img.shields.io/badge/licença-Proprietary-lightgrey.svg)](LICENSE)

</div>

---

## O que é

Dimmy Dev conduz um produto do briefing à evolução incremental, mantendo uma **fonte da verdade documental (Brain)** pareada com o código executável. Opera como harness completo — *feedforward*, *feedback*, separação de papéis e autorregulação — com aprovação humana como autoridade final.

**Multi-provider:** roda nativamente em **Claude Code, OpenCode e Codex CLI**. O substrato gerado é universal — o mesmo projeto é lido por qualquer provider, em qualquer ordem, sem reconversão.

## Pipeline

```
Briefing → Modeling (8 ondas + 2 gates) → SDD → Implementing → Evolving
                                                                    ↕
                                                            (loops aninhados)
```

### Fases

| Fase | O que faz |
|------|-----------|
| **Briefing** | Captura a visão do produto em linguagem natural. |
| **Modeling** | 32 lentes em 8 ondas + 2 decision gates. |
| **SDD** | Spec-Driven Development: specs, planos, tasks. |
| **Implementing** | Execução test-first (TDD) + Eval-Driven Development. |
| **Quality** | Revisão de ondas e specs + ciclo de QA estruturado. |
| **Evolving** | Features, fixes e ajustes com propagação controlada. |
| **Transversal** | Brain, Git, grafo, init, migração e auto-melhoria. |

### Pipeline de modelagem

Cada onda é cercada por um **Decision Axes Gate (DAG)** antes (trava os eixos de decisão das lentes) e um **Wave Review** depois (revisão semântica consultiva):

```
Onda 0 — Enquadramento:        Posicionamento · Requisitos · Oportunidades
Onda 1 — Risco:                Governança · Privacy · Riscos
  ═══ ARCHITECTURE DECISION GATE ═══
Onda 2 — Núcleo Semântico:     Domínio · Comportamento · Eventos
Onda 3 — Forma Macro:          Sistemas · Acoplamento · Dados · Times
Onda 4 — Limites e Conexões:   Estrutural · Integrações · Variabilidade
Onda 5 — Superfícies:          Experiência · Superfícies · UI Macro · Componentes · Conteúdo
Onda 6 — Motor de Execução:    Orquestração · Harness AI · Observabilidade
Onda 7 — Infraestrutura:       Plataforma · Release · Custo
  ═══ STACK DECISION GATE ═══
Onda 8 + Fase 2:               Testes · Evolução · Dados · Suporte · Static Code Quality
```

## Componentes

| Tipo | Quantidade |
|------|-----------|
| Agentes | **73** |
| Skills | **61** |
| Schemas | **69** |
| Templates | 20 |
| Migrations | **40** |

### Agentes

| Fase | Agentes |
|------|---------|
| **Briefing** | `ingest` · `foresight` · `radar` · `resolver` · `harness` · `system-planes` · `security` |
| **Modeling** | 32 agentes de lente · `decision-axes-gate` · `abstraction-foresight` · `gate-architecture` · `gate-stack` · `phase-2-orchestrator` |
| **SDD** | `substrate` · `slice` · `planner` · `stochastic` |
| **Implementing** | `orchestrator` · `frontend` · `backend` · `executor` · `reviewer` · `eval-executor` |
| **Quality** | `qa-orchestrator` · `qa-executor` · `wave-reviewer` · `spec-reviewer` · `portal-reviewer` |
| **Evolving** | `router` · `feature` · `bugfix` |
| **Transversal** | `brain-map` · `claude-md-generator` · `git-ops` · `gap-radar` · `self-improve` · `project-init` · `migrate-project` · `project-structure-curator` · `empirical-bootstrap` · `strategic-mapper` · `strategic-definer` |

### Skills (slash commands)

#### Briefing
| Comando | O que faz |
|---------|-----------|
| `/ingest` | Ingere conteúdo no briefing estruturado (modo `--from-core` absorve a pasta `core/`). |
| `/foresight` | Sugestões cirúrgicas de expansão do briefing. |
| `/radar` | Cobertura do briefing vs. ondas de modelagem. |
| `/readiness` | Avalia prontidão para a próxima transição de fase. |
| `/abstraction-foresight` | Decide quais abstrações estratégicas materializar antes do DAG da onda. |
| `/abstraction-protocol` | Consulta a taxonomia canônica de abstração. |

#### Modeling
| Comando | O que faz |
|---------|-----------|
| `/dag` | Decision Axes Gate da onda — trava os eixos de decisão das lentes. |
| `/model` | Avança a modelagem de uma lente ou onda inteira. |
| `/wave-review` | Revisão semântica de uma onda completa. |
| `/portal-review` | Auditoria read-only dos portais de lente. |
| `/gate-arch` | Architecture Decision Gate (entre Onda 1 e 2). |
| `/gate-stack` | Stack Decision Gate (entre Onda 7 e 8). |
| `/phase2` | Reprocessamento das lentes pós-Stack Gate. |

#### SDD
| Comando | O que faz |
|---------|-----------|
| `/spec` | Gera a spec de uma fatia. |
| `/spec-review` | Revisão semântica de uma spec SDD. |
| `/plan` | Gera o plano de implementação da fatia. |
| `/task` | Decompõe a fatia em tasks. |

#### Implementing
| Comando | O que faz |
|---------|-----------|
| `/implement` | Executa uma task no ciclo testes → código → verificação. |
| `/review` | Revisa a implementação contra a spec. |
| `/storybook` | Gera o storybook dos componentes. |
| `/qa` | Ciclo de QA estruturado (feature, regression, smoke, task). |

#### Evolving
| Comando | O que faz |
|---------|-----------|
| `/feature` | Nova feature na pipeline (com evolution branch se exigir modelagem). |
| `/fix` | Fix com propagação ao Brain. |
| `/evolve-briefing` | Nova iteração de briefing num projeto em andamento. |

#### Empirical & Strategic
| Comando | O que faz |
|---------|-----------|
| `/empirical` | Bootstrap de prova empírica em `core/{tema}/` (detecta arquétipo). |
| `/canonize` | Canoniza artefato de `core/` no briefing. |
| `/strategic-map` | Cria um Strategic Mapping em `_strategic/{slug}/`. |
| `/strategic-def` | Cria/atualiza definições no mapping. |

#### Harness & Security
| Comando | O que faz |
|---------|-----------|
| `/harness` | Cognitive Harness Designer — materializa as 9 Harness Dimensions em `core/harness/`. |
| `/system-planes` | System Integration Planes Designer — 14 Integration Planes em `core/system-planes/`. |
| `/security` | Security Posture Designer — 12 Security Domains + threat model em `core/security/`. |

#### Brain & grafo
| Comando | O que faz |
|---------|-----------|
| `/brain-map` | Regenera o mapa do Brain + o grafo materializado. |
| `/brain-query` | Consulta estruturada ao grafo (read-only). |
| `/brain-graph-export` | Exporta o grafo para Graphviz DOT ou Mermaid. |
| `/brain-trend` | Análise temporal de tendência do grafo. |
| `/sync` | Sincroniza Brain ↔ App e detecta drift. |

#### Git
| Comando | O que faz |
|---------|-----------|
| `/commit` | Commit com human-gate. |
| `/push` | Push com human-gate. |
| `/pr` | Cria Pull Request com human-gate. |
| `/repo-config` | Configura o remoto git do projeto. |

#### Projeto
| Comando | O que faz |
|---------|-----------|
| `/init` | Inicializa o projeto (estrutura, metadata, grafo). |
| `/status` | Status do projeto na pipeline. |
| `/track` | Exibe ou muda a track ativa (trunk ou branch). |
| `/track-cleanup` | Compacta entradas obsoletas de branches. |
| `/quality` | Static Code Quality Report (Lente 32). |
| `/quality-thresholds` | Configura os thresholds de escalada de findings. |
| `/claude-md` | Regenera o CLAUDE.md de uma subpasta do app. |
| `/migrate-project` | Aplica a cadeia de migrações entre versões. |
| `/deprecate` | Aposenta um artefato do Brain (lifecycle terminal). |
| `/lens-evidence-audit` | Audita a evidência canônica das lentes modeladas. |

#### Plugin
| Comando | O que faz |
|---------|-----------|
| `/self-improve` | Auto-melhoria do plugin com versionamento SemVer. |
| `/plugin-coherence-check` | Verifica a coerência documental e estrutural do plugin. |
| `/plugin-status` | Versão e estado do plugin. |

## Instalação

Cada provider tem seu **dotfolder projetado** — gerado a partir da fonte canônica, nunca editado à mão. O substrato gerado é idêntico nos três: um projeto iniciado em qualquer um continua nos outros.

> No **OpenCode** e no **Codex**, os comandos são prefixados (`/dimmy-dev-init`, `/dimmy-dev-model`, …). No **Claude Code**, a invocação permanece sem prefixo (`/init`, `/model`, …).

### Claude Code

```bash
git clone https://github.com/tarsaparajo/dimmy-dev
claude --plugin-dir dimmy-dev
```

### Codex

```bash
git clone https://github.com/tarsaparajo/dimmy-dev
cd dimmy-dev
node scripts/project-dimmy.mjs --apply   # gera .codex/ a partir do canônico
mkdir -p ~/.codex && cp -R .codex/. ~/.codex/
```

> O hook do Codex precisa ser confiado uma vez via `/hooks` dentro do Codex.

### OpenCode

```bash
git clone https://github.com/tarsaparajo/dimmy-dev
cd dimmy-dev
node scripts/project-dimmy.mjs --apply   # gera .opencode/ a partir do canônico
mkdir -p ~/.config/opencode && cp -R .opencode/. ~/.config/opencode/
```

### Re-projetar os dotfolders

Os dotfolders `.codex/` e `.opencode/` são gerados a partir da fonte canônica (`agents/`, `skills/`, `schemas/`, `_core/`, `manifests/`). Para regenerá-los após qualquer mudança:

```bash
node scripts/project-dimmy.mjs --apply
```

## Primeiros passos

```
/init                            # inicializa o projeto
/ingest [descrição do produto]   # ingere o briefing
/readiness                       # verifica prontidão para modelagem
/model onda 0                    # começa a modelar
```

## Estrutura do projeto gerado

```
{projeto}/
├── CLAUDE.md            # mapa raiz do projeto
├── {slug}-app/          # código fonte
├── {slug}-brain/        # fonte da verdade documental (Brain)
│   ├── briefing/        # briefing estruturado (+ branches/)
│   ├── modeling/        # modelagens das 32 lentes (wave-0 a wave-8 + phase-2)
│   ├── gates/           # ADRs dos decision gates
│   ├── reviews/         # relatórios de wave-review e spec-review
│   ├── sdd/             # specs, planos e tasks
│   ├── evolution/       # ADR revisions + bug log
│   └── _graph/          # grafo materializado (edges.yaml + index.yaml)
├── core/                # verdade empírica complementar (Empirical Canonical)
└── _strategic/          # Strategic Mappings (camada paralela, opt-in)
```

## Princípios arquiteturais

- **Aprovação humana como autoridade final** — o plugin propõe; o usuário decide.
- **Brain como fonte da verdade** — código é projeção da verdade modelada.
- **Schema-driven** — todo output segue um schema estruturado.
- **Spec-driven** — implementação obedece specs ancoradas em modelagens.
- **Test-first** — testes antes do código (TDD); EDD para componentes estocásticos.
- **Feedforward + Feedback** — cada fase alimenta a seguinte e pode devolver à anterior.
- **Não preencher lacunas na execução** — lacunas voltam à fase competente.
- **Isolamento por projeto** — a pasta corrente define o escopo; nunca cruza projetos.
- **Graph-first** — todo agente entra pelo grafo materializado antes de varrer o filesystem.
- **Active Track Gating** — uma única track ativa (trunk ou branch) resolve todo path no Brain.
- **Gates imutáveis** — ADRs congelam após a pipeline; branches estendem ou reabrem com human-gate.
- **Operações Git com human-gate** — commit, push, PR e merge exigem aprovação explícita.
- **Autoria humana exclusiva** — sem `Co-Authored-By` de IA nos commits.
- **Substrato em Markdown** — schemas estruturados entram como bloco de código dentro do `.md`.
- **Documentação obrigatória** — toda mudança atualiza CHANGELOG, README, GUIDE, CLAUDE.md e `_core/`.

## Documentação

- [`CHANGELOG.md`](CHANGELOG.md) — histórico de versões (SemVer).
- [`GUIDE.md`](GUIDE.md) — guia de uso, conceitos e fluxos.
- [`CLAUDE.md`](CLAUDE.md) — instruções operacionais e arquitetura do plugin.

## Licença

**Proprietary — Todos os direitos reservados.** Obra de autoria exclusiva de **Tarsa Parajo** (tarsaparajo@gmail.com).

Uso pessoal não-comercial permitido para aprendizado, experimentação e projetos próprios, sem redistribuição a terceiros e sem monetização. Reprodução, distribuição, comercialização e sublicenciamento exigem autorização prévia e por escrito do autor. Texto integral em [`LICENSE`](LICENSE).

Copyright © 2026 Tarsa Parajo.
