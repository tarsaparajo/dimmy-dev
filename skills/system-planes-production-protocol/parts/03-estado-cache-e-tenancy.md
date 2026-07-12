---
parent: skills/system-planes-production-protocol/SKILL.md
split_axis: parts
discriminator: 03-estado-cache-e-tenancy
cohesive_set_id: cs-system-planes-production-protocol
must_read_together_with:
  - skills/system-planes-production-protocol/SKILL.md
  - skills/system-planes-production-protocol/parts/01-trabalho-duravel.md
  - skills/system-planes-production-protocol/parts/02-eventos-e-contratos.md
  - skills/system-planes-production-protocol/parts/03-estado-cache-e-tenancy.md
  - skills/system-planes-production-protocol/parts/04-borda-e-entrega.md
  - skills/system-planes-production-protocol/parts/05-operacao-deploy-e-observabilidade.md
reading_contract: fragment_of_cohesive_set
---

> **AVISO — Este arquivo e fragmento.** Fragmento `03-estado-cache-e-tenancy` do conjunto coeso `cs-system-planes-production-protocol`. Lido isolado, e doutrina parcial. O conjunto cobre: trabalho duravel (`01`), eventos e contratos (`02`), estado/cache/tenancy (este arquivo), borda e entrega (`04`), operacao/deploy/observabilidade (`05`). Indice em `skills/system-planes-production-protocol/SKILL.md`. **Lembrete de nivel:** agnostico de framework — nomes concretos de banco/cache resolvidos em runtime via Context7.

# Parte 03 — Estado, Cache e Tenancy

> Instancia os planes **⑬ Stateful Persistence** (a fonte de verdade e o cache), **⑤ Identity & Tenancy** (o isolamento entre organizacoes) e **⑭ Cross-Cutting** (secrets e credential broker). Cruza as dimensoes **Memory**, **Identity** e **Permission** do harness.

## 1. Sistema de registro (system of record)

Todo sistema tem uma **fonte de verdade** — o banco relacional (ou equivalente) onde o estado canonico vive. O plane de persistencia guarda a disciplina dessa fonte:

- **Uma unica fonte de verdade por fato.** Quando o mesmo fato vive em dois lugares (banco + cache, banco + indice de busca), um deles e derivado e o outro e canonico — nunca dois canonicos. Divergencia entre eles e resolvida sempre a favor do canonico, e a derivacao e reconstruivel (via CDC, Parte 02, ou reprojecao).
- **Transacoes onde a atomicidade importa.** Efeitos que precisam acontecer juntos-ou-nenhum (debitar e creditar, criar registro e sua auditoria) vivem numa transacao. A idempotency key (Parte 01) e persistida na mesma transacao do efeito.
- **Audit log / event sourcing.** Acoes com efeito no mundo geram entradas de auditoria imutaveis (quem, quando, o que, resultado) — a coluna de proveniencia do sistema, que cruza com T.2 Trust do harness. Auditoria e append-only; nunca se edita ou apaga uma entrada.

## 2. Cache em camadas

Cache troca frescor por velocidade e custo. O plane de persistencia gerencia varias camadas:

| Camada | O que cacheia | Cuidado principal |
|--------|---------------|-------------------|
| **Prompt cache** | Prefixo estavel do contexto do LLM | Gerido pelo `harness-production-protocol` (Parte 03 daquele protocolo) — mencionado aqui so para completude. |
| **Cache de dados (tool/query cache)** | Resultado de consultas caras que nao variam por usuario nem rapidamente | TTL coerente com a volatilidade; invalidacao por conteudo quando a fonte muda. |
| **Cache semantico** | Respostas a perguntas semanticamente recorrentes | Threshold de similaridade calibrado (risco de falso-positivo semantico — ver harness-production-protocol). |

Praticas transversais de cache:

- **Cache-aside e o default:** tenta o cache; se ausente/invalido, busca na fonte e grava no cache; proxima leitura vem do cache. Simples e robusto.
- **Invalidacao por conteudo, nao so por tempo.** TTL sozinho serve dado obsoleto ate expirar. Quando a fonte muda (via evento CDC, Parte 02, ou escrita direta), **invalide ativamente** a entrada de cache correspondente.
- **Cache stampede (thundering herd de cache).** Quando uma entrada popular expira, todas as requisicoes simultaneas erram o cache e batem na fonte ao mesmo tempo, derrubando-a. Mitiga-se com: bloqueio/single-flight (so uma requisicao recomputa, as demais esperam), expiracao com jitter (entradas nao expiram todas juntas) e revalidacao em background antes de expirar.

## 3. Tenancy — o isolamento que nao pode vazar

Em sistemas multi-tenant, o pior failure mode e **um tenant ver os dados de outro**. O plane de identidade e tenancy carrega a disciplina de isolamento. Tres estrategias canonicas, com trade-offs:

| Estrategia | O que e | Trade-off |
|------------|---------|-----------|
| **Silo** | Cada tenant tem sua propria instancia/banco isolado. | Isolamento maximo; custo e complexidade operacional altos; ideal para poucos tenants grandes/regulados. |
| **Pool** | Todos os tenants compartilham a mesma infraestrutura, isolados por uma coluna de tenant + politica de acesso (ex.: row-level security). | Custo baixo, densidade alta; o isolamento depende de a politica nunca falhar — exige rigor. |
| **Bridge** | Hibrido: compartilha o que e barato, isola o que e sensivel/regulado. | Complexidade de decidir o que vai onde; flexibilidade. |

**Invariante inegociavel:** o **tenant context** (o identificador do tenant em runtime) e injetado na borda (na admissao, Parte 04) e **atravessa todos os planes** — carregado no envelope de trabalho (Parte 01), no evento (Parte 02), na chave de cache, na query ao banco. Um plane que "esquece" o tenant_id e um vazamento esperando para acontecer — e o anti-padrao cross-plane "tenant_id perdido em algum plane". Toda chave de cache e prefixada por tenant; toda query filtra por tenant; toda linha de auditoria carrega tenant.

## 4. Particionamento de dados

Em pool, o **particionamento** (por tenant, por regiao, por data) mantem o sistema escalavel e o blast radius contido: uma query de um tenant nao varre os dados de todos, e um incidente numa particao nao contamina as outras. A chave de particao e tipicamente a mesma chave de ordering de eventos (Parte 02) e a mesma dimensao de isolamento de tenant — coerencia que simplifica o raciocinio sobre o sistema inteiro.

## 5. Secrets e credential broker (plane ⑭)

Credenciais (chaves de API de provedores de modelo, tokens de sistemas externos, senhas de banco) nunca vivem em codigo, em prompt ou em variavel de ambiente commitada. O plane Cross-Cutting carrega um **secrets vault** e um **credential broker**:

- **Vault central.** Segredos vivem cifrados num cofre; a aplicacao os busca em runtime com a identidade minima necessaria. Rotacao de segredo e uma operacao no vault, nao um redeploy.
- **Credential handle, nao a credencial crua.** Quando um agente precisa agir com a credencial de um usuario/tenant (ex.: chamar um sistema externo em nome dele), o desenho canonico entrega ao agente um **handle** (uma referencia opaca) que o broker resolve para a credencial real **no momento da execucao da tool**, no harness — o agente nunca ve a credencial crua. Isso cruza diretamente com least privilege e defesa contra prompt injection do harness (uma injecao nao consegue exfiltrar o que o modelo nunca ve).
- **Escopo minimo e expiracao.** Cada credencial tem o escopo minimo necessario e prazo de validade; credencial eterna de administrador reutilizada em tudo e o anti-padrao.

> **Contrato de fronteira do plane (in/out):** entram *leituras/escritas de estado* (com tenant context obrigatorio, idempotency key nas escritas) e *pedidos de credencial* (por handle); saem *dados canonicos ou cacheados* (filtrados por tenant) e *credenciais resolvidas com escopo minimo*. Failure modes canonicos: cross-tenant leakage (tenant context ausente), dado obsoleto (invalidacao por conteudo), cache stampede (single-flight + jitter), memory/state inconsistente (fonte unica de verdade + reconstrucao), secret vazado (vault + handle + escopo minimo).
