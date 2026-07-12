# {project_name} — Sinais de Stack (Anexo Nao-Vinculante)

> **Anexo nao-vinculante da Visao Arquitetural.** Este arquivo NAO faz parte da narrativa numerada e NAO congela stack. Registra os sinais de tecnologia capturados verbatim do product-vision e das respostas do operador ao pre-gate, cada um ligado ao **papel ubiquo** que instancia no corpo da visao. O corpo (partes 01-06) permanece agnostico de stack por desenho (lei 5 da metodologia); os sinais vivem so aqui. Alimenta o **Stack Gate** (entre Onda 7 e Onda 8) como sinal — nunca como decisao. `binding_status: non_binding_signal`.

## Como ler este anexo

Cada linha liga um **sinal** (uma citacao verbatim de tecnologia) ao **papel ubiquo** que ele instanciaria no corpo, ao(s) **plane(s)** onde se ligaria, e a uma **nota de trade-off** do escritor. O Stack Gate consome estes sinais como entrada; a decisao de stack e tomada la, com o rigor dos ADRs, nao aqui.

## Sinais capturados

| Sinal (verbatim) | Origem | Papel ubiquo que instancia | Plane(s) | Nota de trade-off |
|------------------|--------|----------------------------|----------|-------------------|
| {"citacao literal do operador ou do product-vision"} | operador \| product-vision | {agent-orchestration worker \| event backbone \| cache backbone \| ...} | {③ \| ⑦ \| ⑬ \| ...} | {uma linha: o que ganha, o que custa, o que o Stack Gate deve pesar} |

## Papeis ubiquos sem sinal declarado

{Papeis ubiquos usados no corpo para os quais o operador NAO citou stack — o Stack Gate decide livremente. Listar para que o gate saiba onde ha grau de liberdade.}

- {papel ubiquo} ({plane}) — sem sinal; decisao aberta ao Stack Gate.

## Nota canonica

O Stack Gate le este anexo quando `core/architecture-vision/` esta canonizado (`/canonize`). A ausencia de sinal para um papel nao e lacuna — e grau de liberdade. A presenca de sinal e recomendacao do operador, nao compromisso: o gate pode diverge-la com ADR justificado.
