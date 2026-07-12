---
parent: skills/system-planes-production-protocol/SKILL.md
split_axis: parts
discriminator: 05-operacao-deploy-e-observabilidade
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

> **AVISO — Este arquivo e fragmento.** Fragmento `05-operacao-deploy-e-observabilidade` do conjunto coeso `cs-system-planes-production-protocol`. Lido isolado, e doutrina parcial. O conjunto cobre: trabalho duravel (`01`), eventos e contratos (`02`), estado/cache/tenancy (`03`), borda e entrega (`04`), operacao/deploy/observabilidade (este arquivo). Indice em `skills/system-planes-production-protocol/SKILL.md`. **Lembrete de nivel:** agnostico de framework — nomes concretos de plataforma resolvidos em runtime via Context7.

# Parte 05 — Operacao, Deploy e Observabilidade

> Instancia os planes **⑩ Observability & Feedback** (a visao sobre o sistema inteiro), **⑫ Operations & Admin** (o operador humano) e **⑭ Cross-Cutting** (config e flags como infraestrutura compartilhada). Cruza a dimensao **Observability** do harness e as Camadas Transversais **T.6 Evaluation & QA** e **T.8 Evolution & Lifecycle**. Fecha com o crosswalk que amarra o protocolo aos 14 planes.

## 1. Deploy sem derrubar o sistema

Trocar a versao de um sistema em producao sem interromper o servico e disciplina de operacao, nao acidente. Estrategias canonicas:

- **Blue-green.** Duas frotas identicas; a nova versao sobe na frota ociosa, e o trafego e chaveado de uma vez quando a nova esta saudavel. Rollback e re-chavear para a frota antiga, que continua de pe.
- **Canary.** A nova versao recebe uma fatia crescente do trafego (5% -> 10% -> 25% -> 50% -> 100%), monitorada a cada passo. Um problema aparece com exposicao limitada, e o rollback afeta poucos usuarios. E a mesma disciplina do canary de prompt/modelo do harness-production-protocol, agora no nivel de infraestrutura.
- **Rollback como operacao de primeira classe.** Voltar a versao anterior e um botao, nao uma reconstrucao. Pode ser automatico, disparado por queda de golden signal (secao 3). Um deploy sem rollback ensaiado nao esta pronto.

**Migracoes de schema de banco no deploy.** Mudancas de schema seguem a mesma disciplina de compatibilidade dos contratos de evento (Parte 02): migracoes **expand-then-contract** (primeiro adiciona o novo sem remover o antigo, migra os dados/consumidores, so entao remove o antigo) permitem que versoes velha e nova coexistam durante o canary. Migracao destrutiva no lugar quebra a versao antiga no primeiro passo do canary.

## 2. Config e feature flags (plane ⑭)

Comportamento que muda sem redeploy vive em **config** e **feature flags**, infraestrutura Cross-Cutting:

- **Config versionada e auditada.** Parametros operacionais (limiares, TTLs, tetos, timeouts) sao config versionada — mudanca e registrada, e ha rollback. Nao vivem hardcoded no codigo nem escondidos no prompt.
- **Feature flags para desacoplar deploy de release.** Uma funcionalidade pode ser deployada desligada e ligada gradualmente (por tenant, por percentual) — o mesmo canary, agora no nivel de funcionalidade. Flags tambem sao o kill-switch: desligar rapido um comportamento problematico sem redeploy.
- **Higiene de flags.** Flag e divida tecnica temporaria; flags mortas (100% ligadas ou 100% desligadas ha muito tempo) sao removidas. Um sistema afogado em flags obsoletas e ininteligivel.

## 3. Observabilidade — os golden signals cross-plane

O plane de observabilidade da visao sobre o sistema inteiro. Os **golden signals** operacionais (latencia, trafego, erros, saturacao) sao medidos **por plane**, para que um problema seja localizavel:

- **Latencia por plane e por caminho.** Onde o tempo e gasto — a fila entupiu? o LLM demorou? o banco travou? A latencia decomposta por plane responde "onde travou".
- **Trafego e saturacao.** Quanto entra por canal, quanto cada worker consome, quao cheia esta cada fila (profundidade de fila e o indicador precoce de backpressure iminente).
- **Erros por tipo e por plane.** Distinguir erro transitorio (retry) de erro deterministico (bug), e localizar em qual plane a taxa de erro subiu.

## 4. Tracing cross-plane — a costura do diagnostico

O maior desafio de observabilidade num sistema distribuido e reconstruir "esta requisicao passou por onde e demorou onde". A disciplina:

- **Trace id propagado por TODOS os planes** — sincronos (chamadas diretas) e assincronos (dentro do envelope de trabalho da Parte 01 e do evento da Parte 02). Sem propagacao pela fronteira assincrona, o trace quebra e o event backbone vira buraco negro.
- **Spans por operacao, hierarquia por causalidade.** Cada operacao (admissao, enfileiramento, consumo, chamada de LLM, escrita no banco, entrega) e um span; a arvore de spans reconstroi o caminho completo — o mesmo trace do harness-production-protocol, agora atravessando os planes de infraestrutura.
- **Correlacao com o tenant.** Todo trace carrega o tenant, para diagnosticar "os problemas sao de um tenant especifico?" — cruza com Parte 03.

## 5. Operacao humana (plane ⑫)

O operador humano precisa de superficie para ver e intervir:

- **Console de operacao.** Painel que mostra o estado do sistema (filas, DLQs, saude dos planes, golden signals) e permite intervencao (reprocessar uma DLQ, desligar uma flag, drenar uma fila).
- **Runbooks narrados.** Para cada failure mode catalogado (fila entupida, DLQ crescendo, provedor de modelo fora, tenant vazando), um runbook diz como diagnosticar e como responder — para que a resposta a incidente nao dependa de memoria heroica.
- **Alarmes acionaveis.** Alarme dispara em sinal que exige acao humana (DLQ acima do limiar, golden signal degradado, circuit breaker aberto por muito tempo) — nunca ruido que se aprende a ignorar. Alarme que nao pede acao e alarme que treina o operador a ignorar alarmes.

## 6. Capacity e custo

- **Dimensionamento pela dependencia mais fraca.** Pool de conexoes, concorrencia de workers, rate limits — todos dimensionados considerando **todos** os consumidores do recurso compartilhado, com margem de seguranca (regra pratica: ocupar no maximo ~70% da capacidade, deixando folga).
- **Custo unitario observavel.** O custo por unidade de trabalho (por requisicao, por tenant, por execucao de agente) e uma metrica de span (cruza com T.5 Cost do harness) — para que a economia unitaria seja gerenciada, nao descoberta na fatura.

## 7. Crosswalk — o protocolo x os 14 planes

Tabela de sustentacao: onde cada topico deste protocolo instancia o vocabulario canonico de `harness-integration-planes`. Referencia, nunca redefinicao.

| Topico do protocolo | Parte | Plane(s) primario(s) | Failure mode que previne |
|---------------------|-------|----------------------|--------------------------|
| Fila duravel + worker + ACK | 01 | ③ Durable Workflow | Trabalho perdido na queda |
| Idempotencia de infra + DLQ + backpressure | 01 | ③, ⑪ | Efeito duplicado; poison message; fila entupida |
| Saga + compensacao | 01 | ③ | Estado meio-feito corrompido |
| Outbox + entrega confiavel | 01, 04 | ⑪ | Efeito persistido sem evento (ou vice-versa) |
| Evento vs comando + as tres patologias | 02 | ③ (event-driven) | Duplicacao, reordenacao, perda |
| Schema registry + versionamento | 02 | ⑭ Cross-Cutting | Contrato quebrado entre planes |
| CDC | 02 | ③, ⑬ | Projecao divergente da fonte |
| System of record + audit log | 03 | ⑬ Persistence | Dois canonicos; auditoria mutavel |
| Cache em camadas + invalidacao + stampede | 03 | ⑬ | Dado obsoleto; thundering herd de cache |
| Tenancy silo/pool/bridge + tenant context | 03 | ⑤ Identity & Tenancy | Cross-tenant leakage |
| Secrets vault + credential handle | 03 | ⑭ Cross-Cutting | Secret vazado; exfiltracao por injecao |
| Channel abstraction + provider adapter | 04 | ① Channel | Dialeto de provedor vazando no nucleo |
| Edge admission + assinatura de webhook | 04 | ② Edge & Admission | Webhook forjado; payload malformado consumindo recurso |
| Rate limiting + quotas + degradacao | 04 | ② | Um ator drena a cota compartilhada |
| Timeouts em cascata + circuit breaker | 04 | ② | Dependencia lenta travando a cadeia |
| Blue-green / canary / rollback | 05 | ⑫ Operations | Deploy que derruba o servico |
| Config + feature flags + kill-switch | 05 | ⑭ Cross-Cutting | Comportamento problematico sem freio rapido |
| Golden signals + tracing cross-plane | 05 | ⑩ Observability | Problema em um plane invisivel dos outros |
| Console + runbooks + alarmes acionaveis | 05 | ⑫ Operations | Resposta a incidente por memoria heroica |
| Capacity + custo unitario | 05 | ⑩, ⑭ | Saturacao surpresa; economia descoberta na fatura |

**Sintese.** A robustez de um sistema agentico em producao mora nas fronteiras. O agente decide; os planes sustentam a decisao no mundo real — enfileirando o trabalho que nao cabe num request, propagando fatos sem acoplar, cacheando o caro sem servir obsoleto, isolando o tenant sem vazar, admitindo o mundo sem deixar o abuso entrar, trocando de versao sem cair, e observando tudo de modo que qualquer problema seja localizavel. Um agente perfeito atras de planes frageis e um sistema fragil.
