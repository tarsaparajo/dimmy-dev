# ABSTRACTION — Portal Canonico de Abstracao em Produto (v1.12.0+)

**Tipo:** Indice canonico da pasta `_core/ABSTRACTION/`.
**Consumidores primarios:** `abstraction-foresight` (gate ondular), `briefing-ingest`, `briefing-foresight`, lentes `lens-01-domain`, `lens-12-integrations`, `lens-14-coupling`, `lens-15-opportunities` (passo 4.5).
**Consumidor secundario:** `portal-reviewer` (auditoria opcional).

---

## Filosofia

Abstracao em produto **nao e a mesma coisa em backend SaaS e em mobile e em browser extension e em CLI desktop**. As camadas conceituais (Domain → Capability → Module → Application Service → Domain Service → Port → Provider → Adapter → ACL → Driver → External System) sao genericas, mas:

- O **painel administrativo** que materializa abstracao em runtime varia drasticamente: backend SaaS tem Provider Registry + Resolver + Feature Flag Admin; mobile tem Remote Config + In-App Update; extension tem Storage API quotas + Permissions API.
- Os **anti-padroes especificos** mudam: backend "fallback automatico sem idempotencia" vs mobile "service-worker singleton sem lifecycle awareness" vs extension "content script polluting page global scope".
- As **heuristicas** mudam: backend "Custo e dimensao de SLA" vs mobile "Offline-first sem retry queue e decorativo" vs extension "Permissions sem least-privilege e decorativo".
- Os **arquetipos** mudam: backend tem "SaaS B2B early", "Plataforma B2B mature"; mobile tem "Consumer freemium", "Enterprise MDM-managed".

Por isso, esta pasta organiza abstracao em **dois niveis**:

1. **`core/`** — vocabulario, camadas e padroes verdadeiramente genericos. Aplicaveis a qualquer produto.
2. **`{plataforma}/`** — refinamentos e adicoes especificos por plataforma de superficie. Consumidos **em adicao ao core** quando o briefing detecta aquela superficie.

---

## Estrutura

```
_core/ABSTRACTION/
├── README.md                           # este arquivo — protocolo + indice
├── core/
│   ├── TAXONOMY.md                     # camadas, padroes, painel base, heuristicas universais
│   └── AXES_CATALOG.md                 # 18 eixos transversais genericos
├── backend-saas/
│   ├── TAXONOMY.md                     # painel SaaS especifico, heuristicas SaaS, arquetipos backend
│   └── AXES_CATALOG.md                 # refinamentos dos 18 eixos sob lente backend SaaS
├── mobile/
│   ├── TAXONOMY.md                     # camadas mobile especificas, vocabulario iOS/Android, anti-padroes mobile
│   └── AXES_CATALOG.md                 # eixos mobile (Battery, Offline, Background Task, App Store gatekeeping, etc.)
├── browser-extension/
│   ├── TAXONOMY.md                     # camadas extension (Content Script, Background SW, Popup, Options, etc.)
│   └── AXES_CATALOG.md                 # eixos extension (Manifest V3, Permissions, Storage quotas, Cross-origin)
├── desktop-native/
│   ├── TAXONOMY.md                     # camadas desktop (Electron, Tauri, native shells, OS integration)
│   └── AXES_CATALOG.md                 # eixos desktop (Auto-update, Code signing, IPC, Single-instance)
├── cli-tool/
│   ├── TAXONOMY.md                     # camadas CLI (commands, subcommands, POSIX compliance, exit codes)
│   └── AXES_CATALOG.md                 # eixos CLI (stdin/stdout contracts, env vars, config discovery, completion)
├── embedded-iot/
│   ├── TAXONOMY.md                     # camadas embedded (firmware, RTOS, sensor abstraction, OTA)
│   └── AXES_CATALOG.md                 # eixos embedded (Memory budget, Real-time, Power, Comms protocols)
└── _templates/
    ├── platform-taxonomy.template.md   # esqueleto para novas plataformas futuras
    └── platform-axes-catalog.template.md
```

---

## Como consumir (roteamento condicional por superficie detectada)

Detecao de superficies via:
- `metadata.yaml#client_surfaces[]` (canonico do plugin — lista os clients ativos).
- `metadata.yaml#applications.backend.services[]` (se ha backend services).
- Briefing menciona explicitamente "mobile app", "browser extension", "desktop client", "CLI tool", "embedded device".

### Regra de consulta

**Sempre consultar:**
- `_core/ABSTRACTION/core/TAXONOMY.md`
- `_core/ABSTRACTION/core/AXES_CATALOG.md`

**Condicionalmente, adicionar consulta a cada plataforma detectada:**

| Sinal detectado no briefing | Adicionar consulta |
|------------------------------|---------------------|
| `client_surfaces` contem `web` OU `applications.backend.services` nao vazio OU produto e SaaS | `backend-saas/` |
| `client_surfaces` contem `mobile` OU `ios` OU `android` OU briefing menciona "app mobile" | `mobile/` |
| `client_surfaces` contem `extension` OU briefing menciona "browser extension" / "Chrome extension" | `browser-extension/` |
| `client_surfaces` contem `desktop` OU briefing menciona "app desktop" / "Electron" / "Tauri" | `desktop-native/` |
| `client_surfaces` contem `cli` OU briefing menciona "ferramenta de linha de comando" / "CLI" | `cli-tool/` |
| `client_surfaces` contem `embedded` OU `iot` OU `firmware` OU briefing menciona "dispositivo" / "IoT" | `embedded-iot/` |

### Multi-superficie

Produto com **mais de uma superficie** consulta **multiplos arquivos por plataforma simultaneamente** + core. Agente cruza os 3-4 documentos para identificar **conflitos de combinacao inter-plataforma** (ex.: backend declara "Provider Abstraction com Resolver dinamico" mas mobile nao planeja sincronizacao via Remote Config — conflito explicito).

Cross-platform consistency e responsabilidade do consumidor (`abstraction-foresight`, `briefing-foresight`).

---

## Princípios canonicos da pasta

1. **`core/` e generico de verdade.** Nao contem padroes / heuristicas / arquetipos que so funcionam em uma superficie. Quando algo do `core/` se aplica apenas a backend SaaS, e bug — mover para `backend-saas/`.

2. **Plataformas adicionam, nao duplicam.** Cada documento per-plataforma referencia o core ("herdamos as 11 camadas, refinamos X, adicionamos Y, sobrescrevemos Z para esta superficie"). Nao duplicar texto do core.

3. **Heuristicas per-plataforma.** Cada plataforma tem heuristicas proprias com a mesma forma do core (14 heuristicas universais + N especificas).

4. **Arquetipos per-plataforma.** Backend SaaS tem arquetipos (A=Early, B=Mature, C=Regulado, D=AI-Native). Mobile tem arquetipos proprios (Consumer Freemium, Consumer Premium, Enterprise MDM, Hybrid Web-Mobile, etc.). Browser extension idem (DevTools Companion, Productivity Standalone, Replacement UI, etc.). Cada plataforma declara seus arquetipos.

5. **Versionamento por documento.** Cada `TAXONOMY.md` e `AXES_CATALOG.md` carrega `portal_version` proprio (semver). Plataformas evoluem independente do plugin (mobile evolui rapido — Compose Multiplatform, SwiftUI updates, Kotlin Multiplatform).

6. **Read-only externo.** Projetos materializados NUNCA editam estes arquivos. Para modificar, usar `/self-improve` no plugin com bump apropriado.

---

## Como o `abstraction-foresight` opera com este portal (v1.12.0+)

Gate ondular antes do DAG de uma onda:

1. Ler `metadata.yaml` para identificar superficies.
2. Carregar `core/TAXONOMY.md` + `core/AXES_CATALOG.md` (sempre).
3. Para cada superficie detectada, carregar `{plataforma}/TAXONOMY.md` + `{plataforma}/AXES_CATALOG.md`.
4. Cruzar tudo com briefing.
5. Apresentar candidatos a abstracao ao operador em saida schema-first emergente (engenheiro de documento) **declarando explicitamente para cada candidato qual plataforma afeta**.
6. Operador decide. Output `abstraction-decisions.md` registra `affected_platforms[]` por decisao.
7. DAG da onda le `abstraction-decisions.md` como input — eixos derivados de decisoes podem ter `target_platform` para roteamento downstream.

Detalhes em `_core/ABSTRACTION_FORESIGHT_PROTOCOL.md` (atualizado em v1.12.0+).

---

## Como as lentes `lens-01/12/14/15` operam com este portal (v1.12.0+)

Passo 4.5 (preservado de v1.10.0, atualizado em v1.11.0 e v1.12.0):

1. Ler `abstraction-decisions-wave-{N}.md` da onda (se existir) — decisoes ja tomadas no gate ondular.
2. Para cada decisao com `outcome: modeled` que toca esta lente, identificar `affected_platforms[]`.
3. Consultar `core/TAXONOMY.md` + `core/AXES_CATALOG.md` (sempre).
4. Para cada plataforma em `affected_platforms`, consultar `{plataforma}/*` adicional.
5. Materializar respeitando vocabulario e heuristicas das plataformas relevantes.
6. Declarar edges `consults_canonical` apontando para todos os documentos consultados (core + plataformas), com `consultation_kind: abstraction_modeling` e `platform: {nome}` nos edges per-plataforma.

---

## Edges no grafo (extensao do schema v1.11.0)

Edges `consults_canonical` apontando para documentos desta pasta usam:

- `to_node_id`:
  - `plugin_core:abstraction-core-taxonomy`
  - `plugin_core:abstraction-core-axes-catalog`
  - `plugin_core:abstraction-{plataforma}-taxonomy` (ex: `plugin_core:abstraction-mobile-taxonomy`)
  - `plugin_core:abstraction-{plataforma}-axes-catalog`
- `consultation_kind`: continua `lens_portal_*` / `abstraction_*` conforme v1.11.0.
- **Novo metadata field (v1.12.0+):** `platform: core | backend-saas | mobile | browser-extension | desktop-native | cli-tool | embedded-iot`. Default `null` para edges que apontam para outros documentos canonicos.

Brain-map (passo 3.6) materializa automaticamente — sem mudanca de schema necessaria, apenas convencao de naming dos nodes.

---

## Adicionar nova plataforma no futuro

Quando produto-tipo novo emerge (ex.: AR/VR headset, watchOS, server-side edge rendering, voice assistant skill):

1. Criar pasta `_core/ABSTRACTION/{nova-plataforma}/` com `TAXONOMY.md` + `AXES_CATALOG.md` baseados em `_templates/`.
2. Atualizar esta README adicionando regra de deteccao na tabela "Como consumir".
3. Atualizar `_core/ABSTRACTION_FORESIGHT_PROTOCOL.md` se houver onda especifica que materializa essa plataforma.
4. Bump `portal_version` do plugin (tipicamente MINOR — capability nova).
5. Documentar em CHANGELOG e migration.

Templates em `_templates/` permitem materializar nova plataforma com mesma riqueza estrutural.

---

## Referencias cruzadas

- Protocolo do gate ondular: `_core/ABSTRACTION_FORESIGHT_PROTOCOL.md`
- Skill: `skills/abstraction-foresight/SKILL.md`
- Agente: `agents/modeling/abstraction-foresight.md`
- Schema do artefato: `schemas/modeling/abstraction-decisions-schema.md`
- Edge type: `schemas/_graph/edge-schema.md#consults_canonical`
- Indice canonico do plugin: `_core/CLAUDE.md` (secao "Portal de Abstracao")
- Skill de auditoria dos portais (lentes): `skills/portal-review/SKILL.md`
