# Invariante da Auto-Verificação — o plugin verifica o projeto e não verifica a si mesmo (v1.120.0+)

**Tipo:** Invariante canônico do plugin.
**Consumidores:** `hooks/*.py` (o motor), `self-improve`, `/plugin-coherence-check`, `/migrate-project`, `/brain-map`, e toda capacidade que escreve um artefato do próprio plugin (índice, projeção, tabela de severidade, catálogo).
**Introduzido em:** v1.120.0.

---

## O enunciado

> **O `_core/VERIFICATION_CONTRACT.md` governa o que os agentes medem sobre o PROJETO. Nada de equivalente governava o que o plugin afirma sobre SI MESMO — o índice das próprias migrações, os campos das próprias projeções, a severidade dos próprios detectores, a integridade do lastro que todos os outros leem.**
>
> Um plugin que exige denominador independente de todo agente e não o exige de si produz, na própria casa, exatamente a classe de erro que ensina os outros a evitar.

## Por que a assimetria é invisível

Ela não produz falha: produz um **verde que o autor confia mais do que qualquer outro**, porque é o verde da ferramenta que ele acabou de escrever. As quatro formas medidas, todas na mesma auditoria:

| Forma | O que era verdade | Como aparecia |
|---|---|---|
| **Índice derivável mantido à mão** | 136 arquivos de migração, 126 linhas de índice | a cadeia de dez versões saía **vazia**, com o texto de *nada a migrar* |
| **Gate endurecido sem migrar o corpus** | 10 migrações sem `rollback_supported` em nenhuma grafia | a v1.109.0 curou uma falha ABERTA e criou uma FECHADA |
| **Projeção que corta campo de decisão** | `target_content_sha` e `finding_state` só no `.db` | um consumidor contou **109** onde a verdade era **42** |
| **Lastro com N escritores e nenhum leitor** | `metadata.yaml`: 8 escritores, 0 verificadores | 92% do arquivo removido atravessou um rebuild completo com `exit=0` |

## As cinco regras

**1. Índice derivável não se mantém à mão.** Todo índice que possa ser derivado de arquivos (`migrations/README.md`, roster de skills, catálogo de findings) tem o **arquivo como fonte** e o índice como **contra-cheque**. O consumidor resolve pela fonte e **reporta a divergência**; nunca resolve pelo índice.

**2. Gate que bloqueia por ausência nasce com a varredura que elimina a ausência.** Endurecer um gate sem migrar o corpus troca uma falha aberta por uma fechada, e a fechada é pior de diagnosticar: nada explica ao operador que a causa é metadado ausente e não uma decisão de segurança. Aplica-se com a regra de **date-gate**: o campo só é cobrado em artefato criado a partir de vN — a data já vive no frontmatter, e ela distingue dívida legada de omissão nova.

**3. Projeção enxuta declara o que omite.** Um campo cortado de uma projeção **não produz erro no consumidor, produz um número plausível** — e o número erra sempre para o mesmo lado, para mais, porque ausência de campo é indistinguível de valor nulo. Três linhas de metadado (`omitted_fields[]` com `field`, `reason`, `read_from`) transformam uma medição falsa numa exceção.

**4. Gerador valida o próprio produto.** Depois de escrever, o gerador **re-parseia com o parser estrito** — aquele que o consumidor externo usa. Um gerador mais tolerante que o formato que afirma emitir exporta a falha para o consumidor mais distante, e é ele próprio quem decide se há problema.

**5. Lastro mutado por N escritores tem pelo menos um leitor de integridade.** Comparação do conjunto de chaves de topo contra a rodada anterior + presença das chaves *load-bearing*. Chave que desaparece sem estar declarada na migração que a removeu = aviso alto. O dano de não ter isso é silencioso por construção: quem consome o bloco perdido falha **depois, longe**, com sintoma que não aponta para a causa.

## O corolário que atravessa as cinco

> **Toda promessa de automação precisa de um detector de descumprimento.**

Um passo declarado *"automatizado — o operador não precisa rodar nada extra"* que só o fluxo orquestrado executa é uma promessa que o caminho mais comum não cumpre. A regra não é remover a automação: é **declarar a fronteira** (quem executa, em que caminho) e **emitir finding quando ela não é cumprida**. É a mesma doutrina do `_core/AGENT_INVOCATION_BOUNDARY.md`, aplicada ao que o plugin promete sobre si.

### O segundo corolário: o detector precisa estar no caminho (v1.146.0+)

> **Um detector que existe e não está no caminho onde rodaria é uma promessa de automação, não uma automação.**

O corolário acima diz que toda promessa precisa de detector. Este diz o passo seguinte, e ele foi aprendido **três vezes na mesma cadeia de releases**:

| # | O detector | Onde ele estava | O que aconteceu |
|---|---|---|---|
| 1 | `--orphan-findings` (v1.65.0) e `--orphan-fields` (v1.121.0) | **instrução de skill** — rodam quando o operador invoca `/plugin-coherence-check` | pegariam as 6 promessas sem produtor da v1.143.0; ninguém rodou |
| 2 | `check_bump_targets.py` (v1.143.0) | criado **para** a dívida do autor, e nomeado só no `CHANGELOG`, no `EVOLUTION` e na migração | ficou fora do `BUMP_PROTOCOL` §6, a seção que lista o que se audita ao fechar release |
| 3 | as 6 promessas em si | escritas em `_core/` sem schema nem produtor | a release que as criou era a que existia para fechar essa classe |

**A regularidade é de ordem de trabalho, não de atenção.** Escrever a doutrina é a parte que dá a sensação de ter resolvido; a fiação é a parte que só alguém conferindo depois cobra. Quando não há ninguém conferindo depois, a doutrina fica e a fiação não.

**A regra operacional:** a release que cria um detector **nomeia, na mesma release, o caminho em que ele roda** — `_core/BUMP_PROTOCOL.md` §6 para detector de release, `hooks/hooks.json` para detector de sessão de projeto, o `SKILL.md` do consumidor para detector semântico. *Um detector cuja localização é "existe no repositório" não tem caminho.*

E **a forma executável não substitui a semântica**: o hook é a rota que não esquece; a skill é a rota que julga contexto. As duas coexistem, e a que é declarada obrigatória no fecho é a mecânica.

## Superfícies auditadas

- `hooks/brain_rebuild.py` — `WARNING_SEVERITY` (taxonomia bidirecional, grupo `bc` do `--self-test`), `check_metadata_integrity`, `reparse_projection`, `_PROJECTION_OMITTED`.
- `hooks/brain_drift_check_hook.py` — a classe `artifact_integrity`: o motor detectava e não tinha canal para entregar.
- `migrations/README.md` — o índice como contra-cheque; `/migrate-project §2.3` resolve por `glob`.
- `/plugin-coherence-check` — Categoria T (`--migration-index-audit`) passa a rodar no gate de release, não só sob demanda.
- **(v1.146.0+)** `hooks/check_bump_targets.py` e `hooks/check_promised_definitions.py` — os dois detectores **executáveis** do caminho de release, nomeados em `_core/BUMP_PROTOCOL.md` §6 e no princípio 4 do `self-improve`. O segundo cruza os **83 findings nomeados** em `_core/` contra schemas e produtores; contraprova histórica: **7** na v1.143.0, **2** na v1.142.0, **calado** na versão corrente.

## Referências

- `_core/VERIFICATION_CONTRACT.md` — o contrato equivalente, do lado do projeto.
- `_core/EMPTY_EXTRACTION_INVARIANT.md` — o zero precisa de um segundo número; aqui aplicado à própria cadeia de migração.
- `_core/DETECTOR_COMPARISON_INVARIANT.md` — um detector compara duas coisas estruturadas.
- `_core/SCHEMA_FIXTURE_INVARIANT.md` — o fixture deriva do schema, não do código.
- `_core/AGENT_INVOCATION_BOUNDARY.md` — o portão humano vive na skill; toda promessa de automação precisa de detector.
