# Brain Root Resolution Protocol

**Tipo:** Protocolo canonico transversal (verdade fundamental)
**Localizacao canonica:** `_core/BRAIN_ROOT_RESOLUTION.md`
**Consumidores:** todos os agentes e skills que leem ou gravam no Brain (write-enabled, read-only, canonical mutator, canonical setter)
**Introduzido em:** v0.15.0 (extracao do que ja existia parcial em `hooks/brain_reverse_link_hook.py`)
**Principio do plugin que materializa:** complemento operacional do Principio 7 (Isolamento por projeto) — robustez quando o time renomeia a pasta-Brain.

---

## 1. Por que existe este protocolo

O plugin convenciona o nome `{slug}-brain/` como diretorio canonico do Brain de cada projeto. Em projetos reais, times frequentemente renomeiam essa pasta — para `docs-brain/`, `architecture/`, `knowledge/`, ou seguir convencao corporativa. Antes da v0.15.0, somente o hook PostToolUse (`hooks/brain_reverse_link_hook.py:79`) tolerava layouts custom; os 60+ agentes assumiam o padrao `{slug}-brain/` e quebravam silenciosamente quando a pasta tinha outro nome.

Este protocolo torna a tolerancia **sistemica**: todo agente que lê ou escreve no Brain resolve o root primeiro, com fallback explicito para custom layouts e mensagem clara quando nao encontra.

---

## 2. Algoritmo canonico

### 2.1 Caminho rapido (padrao convencional)

Procurar pasta com sufixo `-brain` na arvore (a partir da pasta corrente do projeto), seguindo o padrao `{project-slug}-brain/`. Limite: 1 nivel abaixo da pasta corrente. Se encontrada **e** contem `metadata.yaml` valido (com campo `project_slug`), e o brain root.

### 2.2 Fallback custom-layout (ancestor walk)

Quando o caminho rapido falha (Brain renomeado), aplicar **ancestor walk**:

1. Partindo do path corrente do agente (ou do path do artefato sendo lido/escrito), subir ate **6 niveis** de ancestral.
2. Em cada nivel, verificar se existe `metadata.yaml` com campo `project_slug:` (regex: `^project_slug\s*:` em modo MULTILINE).
3. Primeiro hit valido: o diretorio que contem o `metadata.yaml` e o brain root.
4. Limite de profundidade evita varrer arvore inteira em filesystems grandes.
5. Se nao encontrado em ate 6 niveis: emitir erro estruturado (ver Section 4) e abortar.

**Pseudocodigo de referencia:**

```python
CUSTOM_LAYOUT_MAX_DEPTH = 6
METADATA_PROJECT_SLUG_PATTERN = r"^project_slug\s*:"  # MULTILINE

def find_brain_root_via_metadata(start_path: str) -> str | None:
    current = Path(start_path).resolve().parent
    for _ in range(CUSTOM_LAYOUT_MAX_DEPTH):
        candidate = current / "metadata.yaml"
        if candidate.is_file():
            content = candidate.read_text(encoding="utf-8", errors="replace")
            if re.search(METADATA_PROJECT_SLUG_PATTERN, content, re.MULTILINE):
                return str(current)
        if current.parent == current:
            break
        current = current.parent
    return None
```

A implementacao de referencia em Python esta em `hooks/brain_reverse_link_hook.py:79` (funcao `find_brain_root_via_metadata`). Agentes em prompt natural seguem o algoritmo descrito acima usando `Glob` + `Read` sobre `metadata.yaml` em ancestrais.

### 2.3 Cache por sessao

Apos primeira resolucao bem-sucedida, agentes podem cachear o brain_root para a sessao. Re-resolucao so quando o agente troca de projeto (raro em sessao Claude Code).

---

## 3. Quando aplicar

### Antes de:
- Ler qualquer artefato do Brain (`briefing/`, `modeling/`, `gates/`, `reviews/`, `sdd/`, `specs/`, `_graph/`, `metadata.yaml` etc.).
- Escrever qualquer artefato do Brain (resolucao precede o **Active Track Resolution** descrito em `_core/ACTIVE_TRACK_RESOLUTION.md`).
- Resolver paths derivados (anchors, sources, anchor_refs, manual_edges).

### Combinacao com Active Track Resolution

A ordem canonica de resolucao em qualquer agente que toca o Brain:

1. **Brain Root Resolution** (este protocolo) — descobrir onde o Brain mora.
2. **Active Track Resolution** (`_core/ACTIVE_TRACK_RESOLUTION.md`) — descobrir trunk vs branch.
3. **Anchor Resolution** (`_core/ANCHOR_RESOLUTION_PROTOCOL.md`) — quando aplicavel, resolver path-ancoras com fallback esparso branch->trunk.

Cada protocolo opera no resultado do anterior.

---

## 4. Casos de erro e mensagens canonicas

### 4.1 Brain root nao encontrado

```
Brain root nao localizado.

Procurei em ate 6 niveis de ancestral por metadata.yaml com campo project_slug, e
no padrao convencional {slug}-brain/ na pasta corrente. Nada encontrado.

Causas comuns:
  1. Voce nao esta dentro de um projeto Dimmy Dev. Rode /init para inicializar.
  2. metadata.yaml foi removido ou esta corrompido. Restaure via git ou rode /init.
  3. Voce esta a mais de 6 niveis abaixo do brain root. Mova-se para mais perto da raiz.

Pasta de busca: {pasta_inicial}
Profundidade testada: 6
```

### 4.2 Layout custom detectado (warning informativo, nao bloqueio)

Quando o caminho rapido falha mas o ancestor walk encontra (Brain renomeado):

```
Layout custom detectado: brain root em '{path}' (nao segue convencao {slug}-brain/).
Operacao prossegue normalmente. Para silenciar este aviso, renomeie a pasta para
{project_slug}-brain/ ou aceite o layout custom como padrao do projeto.
```

Emitir uma vez por sessao apenas (cachear `custom_layout_warned: true`).

### 4.3 Multiple metadata.yaml em ancestrais (conflito)

Quando ancestor walk encontra dois `metadata.yaml` validos em niveis diferentes (raro — mono-repo de mono-repos):

```
Conflito: encontrei multiplos brain roots candidatos:
  - {path_mais_proximo} (nivel {N})
  - {path_mais_distante} (nivel {M})

Usando o mais proximo ({path_mais_proximo}). Se isso esta errado, mova-se para
mais perto do brain root correto ou renomeie um dos metadata.yaml.
```

### 4.4 Edicao externa detectada (warning detectivo, v0.15.0+ / strengthened v1.3.0+)

Apos resolver brain root, agentes que **consomem o snapshot do grafo** (`/sync`, `/wave-review`, `/spec-review`, `/plan`, `/implement`, `/status`, `/qa`, qualquer agente que le `_graph/edges.yaml` ou `_graph/index.yaml`) DEVEM ler `metadata.yaml#last_external_edit_detected_at` no init.

Se o campo existe E esta dentro das ultimas **24 horas** E o agente vai consumir snapshot:

```
[!] Edicao externa detectada no Brain em {timestamp}.

O grafo materializado pode estar defasado. Artefatos suspeitos (cap 10):
  - {path1}
  - {path2}
  ...

Causas comuns:
  - Edicao via Cursor, VSCode, Vim ou outro editor que nao Claude Code.
  - git pull / git merge trazendo mudancas externas.
  - Edicao manual em arquivo do Brain entre sessoes.

Recomendacao: rodar `/brain-map rebuild` antes de prosseguir para reconciliar
o snapshot com o estado atual dos artefatos. Operacao prossegue mesmo assim,
mas findings podem ser baseados em grafo defasado.

Prosseguir? (s/N)
```

**Detectivo, nao bloqueante.** Usuario pode optar por prosseguir (cenario: edicao externa foi consciente, sabe que rebuild esta proximo). Resposta `N` ou vazio aborta.

**Quando emitir:**
- Apenas em agentes que leem snapshot do grafo. Agentes que nao consultam grafo (`init`, `track`, `migrate-project`, `repo-config`, `plugin-status`, `claude-md-generator`) nao precisam emitir.
- Apenas uma vez por sessao (cachear `external_edit_warned: true`).
- Apenas se `last_external_edit_detected_at` esta dentro das ultimas 24h. Mais antigo = provavelmente reconciliado em rebuild posterior.
- O proprio `/brain-map rebuild` e a solucao — ele NAO emite o warning, ele **limpa** o estado quando o rebuild detecta que nao ha mais external_edits.
- `/brain-map check` (dry-run) emite como warning informativo apenas, sem bloquear.

**Conexao com section 4.5:**
Se ambos `plugin_version` e `last_external_edit_detected_at` triggam warnings na mesma sessao, agrupar em bloco unico:

```
[!] Atencao: dois sinais detectados.

1) Plugin desatualizado: projeto v{X}, instalado v{Y}.
   Acao: /migrate-project

2) Edicao externa em {timestamp} ({N} artefatos).
   Acao: /brain-map rebuild

Ordem recomendada: rodar /migrate-project primeiro (pode mudar schemas),
depois /brain-map rebuild (reconcilia com estado novo).

Prosseguir mesmo assim? (s/N)
```

### 4.5 plugin_version desatualizado (warning detectivo, v1.3.0+)

Apos resolver brain root, agentes **write-enabled** (que mutam o Brain) DEVEM ler `metadata.yaml#plugin_version` e comparar com a versao do plugin instalado (lida de `_core/PLUGIN_BRIEFING.md` ou `plugin.json`). Se desatualizado:

```
[!] Plugin desatualizado em projeto materializado.

Versao do projeto:  {metadata.yaml#plugin_version}
Versao instalada:   {plugin_version_atual}

O projeto pode estar usando schemas/layouts antigos. Operacoes prosseguirao,
mas alguns artefatos podem ter formato divergente do esperado pelos agentes
desta versao do plugin.

Recomendacao: rode `/migrate-project` para aplicar a cadeia de migracoes
pendentes. Use `--dry-run` primeiro para preview.

Prosseguir mesmo assim? (s/N)
```

**Detectivo, nao bloqueante.** Usuario pode confirmar `s` para prosseguir sem migrar (cenario: leitura urgente, fix pequeno, confirmar antes de migrar). Resposta `N` ou vazio aborta a operacao do agente.

**Quando emitir:**
- Apenas em agentes write-enabled (nao em read-only — wave-reviewer, spec-reviewer, gap-radar, etc).
- Apenas uma vez por sessao (cachear `plugin_version_warned: true`).
- Apenas se `metadata.yaml#plugin_version` e diferente da versao instalada (nao se ausente — campo ausente cai em outro fluxo via `/migrate-project`).
- Ignorar para agentes que **proprios** operam sobre o plugin (`self-improve`, `plugin-coherence-check`) — esses nao tocam Brain de projeto.
- Ignorar dentro da propria skill `/migrate-project` — ela e a solucao para o warning.

**Configuracao opcional (futuro):** `metadata.yaml#suppress_plugin_version_warnings: true` desliga o warning para projetos que deliberadamente nao querem migrar (legacy ou reasons especificas).

---

## 5. Conformidade por agente

Todo agente que toca o Brain DEVE declarar conformidade com este protocolo em sua secao `## Brain Root Resolution` (analoga a `## Active Track Resolution`). Recomendacao de boilerplate:

```markdown
## Brain Root Resolution (precondicao de toda leitura/escrita)

> Conforme `_core/BRAIN_ROOT_RESOLUTION.md` (protocolo canonico). Este agente aplica
> o caminho rapido `{slug}-brain/` primeiro; se ausente, ancestor walk via metadata.yaml
> com profundidade <= 6. Ordem de resolucao: brain root -> active track -> anchors.
```

Skills que invocam agentes herdam por delegacao (skill nao precisa duplicar resolucao se invoca agente que ja resolve).

---

## 6. Limitacoes conhecidas

- **Edicoes externas que nao tocam ferramentas Claude Code** (Cursor, IDE direto, edicao manual em Vim) nao disparam o hook PostToolUse, mas **as queries dos agentes** continuam encontrando o brain via ancestor walk, entao a resolucao funciona.
- **Profundidade > 6 niveis** nao e suportada por design. Projetos com hierarquias profundas devem rodar `/init` em pasta mais proxima.
- **Symlinks** sao seguidos via `Path.resolve()` no Python. Em prompt natural, agentes nao resolvem symlinks e podem retornar path nao canonico — aceitar o resultado se metadata.yaml e valido.

---

## 6.5 Resolucao de `{plugin_root}` — o segundo root (v1.73.0+)

Todo agente opera sob **dois** roots, e confundi-los produz uma falha silenciosa e
particularmente cara:

| Root | O que vive la | Como resolve |
|---|---|---|
| `{brain-root}` / `{repo-root}` | Substrato do **projeto** (Brain, `core/`, `_strategic/`, `{slug}-app/`) | Secoes 1-4 deste protocolo |
| `{plugin_root}` | Doutrina do **plugin** (`_core/`, incluindo o MODELING_PORTAL, o ABSTRACTION e o DESIGN_PORTAL) | Esta secao |

**Por que a distincao e load-bearing.** O `cwd` de um agente de modelagem e o Brain do
projeto. Um `Glob`/`Read` relativo ao `cwd` procurando `_core/MODELING_PORTAL/...`
**nao alcanca o plugin** — o plugin nao esta debaixo do projeto. O glob volta vazio, e
**vazio e indistinguivel de "o artefato nao existe"**. O agente entao registra, de boa-fe,
uma afirmacao falsa sobre o estado do plugin ("portal nao materializado"), que revisores
humanos leem como fato verificado e que nenhuma checagem falseia.

### Algoritmo

1. **Caminho rapido:** a variavel de ambiente `CLAUDE_PLUGIN_ROOT`, quando disponivel no
   contexto de execucao (e o mesmo valor que `hooks/hooks.json` usa para invocar os hooks).
2. **Fallback (ancestor walk):** a partir do path de qualquer artefato conhecido do plugin,
   subir ate encontrar o diretorio que contem `.claude-plugin/plugin.json` **ou**
   `.claude-plugin/marketplace.json`. Esse diretorio **e** o plugin root — o mesmo marcador
   que o guard de plugin dos hooks ja usa para se reconhecer dentro de uma arvore de plugin.
3. **Resolucao falha:** nao inferir e nao concluir inexistencia. Registrar a tentativa com o
   **path absoluto** que falhou (ex.: `provenance.consults_canonical[].failed_absolute_path`)
   e prosseguir em modo degradado declarado.

### Invariantes

- **INV-1.** Leitura de doutrina do plugin resolve por path **ABSOLUTO** a partir de
  `{plugin_root}`. Glob relativo ao `cwd` para alcancar `_core/` e anti-padrao operacional.
- **INV-2.** Ausencia de resultado **nunca** vira conclusao de inexistencia. O agente
  registra `deferred` com o path tentado; a verificacao de existencia e responsabilidade do
  revisor, que a executa com um `Glob` sobre o path registrado.
- **INV-3.** Todo campo que registra uma consulta diferida por "nao encontrado" carrega o
  path absoluto tentado — sem ele a afirmacao nao e falseavel, e uma afirmacao nao-falseavel
  atravessa o pipeline com a mesma autoridade de um fato medido.

**Consumidores:** os 32 agentes de lente (passo 4.6, via `_core/MODELING_PORTAL/README.md`),
`abstraction-foresight` e as lentes 01/12/14/15 (passo 4.5, portal de abstracao), os agentes
do grupo de Design (DESIGN_PORTAL), `wave-reviewer` (findings `deferred_with_extant_portal` e
`coherence_verdict_over_unconsulted`).

---

## 7. Roadmap futuro

- v0.16.0+: cache global de brain_root entre sessoes em `~/.claude/projects/<project>/cache.yaml`.
- v0.16.0+: `metadata.yaml#brain_root_layout: convencional | custom` declarativo para silenciar warnings em projetos que usam custom como padrao.
