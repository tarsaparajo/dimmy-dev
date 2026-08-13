# Template: Roadmap
# Localização: decidida na modelagem — Brain, App ou ambos
# A decisao de localizacao e registrada em ADR

---
id: roadmap
version: "0.1.0"
project_slug: "{project-slug}"
last_updated: "{ISO-8601}"

# Fontes (Lente 15 oportunidades, deliveries existentes, decisoes pendentes)
sources: []

# Consumidores (deliveries futuras que materializam itens do roadmap)
consumers: []

manual_edges: []
---

## Horizonte Curto (proximas 1-2 entregas)

<!-- Entregas planejadas com delivery_ref -->

## Horizonte Medio (proximo trimestre)

<!-- Direcoes e oportunidades em avaliacao -->

## Horizonte Longo (6+ meses)

<!-- Visao estrategica e opcoes preservadas -->

## Oportunidades em Avaliacao

<!-- Ref: Lente 15 (Opportunities) -->

> **Criacao a partir deste template e a acao correta quando o arquivo nao existe (v1.104.0+).** O template sempre existiu; o que faltava era **a instrucao de usa-lo**. Medido: o passo de propagacao manda escrever em `roadmap.md`, o arquivo ainda nao tinha sido materializado no projeto, e **tres agentes improvisaram o MESMO destino errado** — um arquivo de credenciais de 107 kB. Que os tres convergissem nao e coincidencia: diante de um destino ausente, o comportamento razoavel e procurar o arquivo mais parecido, e **semelhanca por nome nao tem relacao com semelhanca por proposito**. *Um destino que nao existe nao produz erro: produz um destino inventado, e ele e plausivel.* O `impl-orchestrator` cria daqui e prossegue; nunca escreve num arquivo "parecido".

## Decisoes Pendentes

<!-- Decisoes que precisam ser tomadas antes de avancar. -->
<!-- v1.64.0+: esta secao (e o Horizonte Curto) recebe TAMBEM deferrals de implementacao — itens de wiring/edge-case/integracao conscientemente adiados durante a execucao (task.implementation_record.deferred_work[], incl. wiring_deferred do impl-devops), escritos pelo impl-orchestrator no fecho da task com ref a task/slice de origem. Nao mais so roteamento de evolucao (evolving-router continue_and_defer). Exibidos pelo /status. -->

