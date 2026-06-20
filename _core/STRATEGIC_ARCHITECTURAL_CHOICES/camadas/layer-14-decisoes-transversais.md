---
parent: _core/STRATEGIC_ARCHITECTURAL_CHOICES.md
split_axis: camadas
discriminator: layer-14-decisoes-transversais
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

> ⚠️  **FRAGMENTO DE CONJUNTO COESO (P19)** — Este arquivo é uma parte do substrato fragmentado `_core/STRATEGIC_ARCHITECTURAL_CHOICES.md` (eixo `camadas`, discriminador `layer-14-decisoes-transversais`). Ele NÃO é autossuficiente. As 14 camadas são lidas em conjunto pelo `architecture-gate` para congelar a forma do sistema. Para entender a verdade arquitetural completa, leia o conjunto coeso via `/brain-query cohesive STRATEGIC_ARCHITECTURAL_CHOICES` ou abra o índice em `_core/STRATEGIC_ARCHITECTURAL_CHOICES.md`.
>
> **Conjunto coeso:** índice + 14 camadas + 1 síntese horizontal/casos canônicos = 16 arquivos.


---

## 14. Decisões Transversais entre Superfícies
> **Diagnóstico:** quais decisões só fazem sentido quando o produto tem múltiplas superfícies, e como articulá-las?

Esta camada é meta — ela não é uma camada de escolha em si, mas uma camada que articula como decisões de outras camadas se relacionam quando há múltiplas superfícies. A presença de múltiplas superfícies (web, mobile, extensão, desktop, plugin, webhook) cria coordenações que não existem em produto single-surface.

### O conjunto de decisões transversais

As sete decisões transversais já listadas na camada 11 (Eixos de decisão estruturais transversais) são re-articuladas aqui em termos de **como elas são tomadas no Architecture Gate**:

**Autenticação unificada.** Decisão de Gate. Output: documento de "Identity Architecture" especificando provedor de identidade, tipo de token por superfície, refresh strategy, revogação centralizada.

**Versionamento de API multi-superfície.** Decisão de Gate. Output: política de versionamento (path, header, ou content negotiation), janela de deprecation por superfície (mais longa para mobile/plugin, mais curta para web), modelo de breaking change.

**Estratégia de fragmentação aceita.** Decisão de Gate. Output: matriz de "versões em produção simultaneamente" por superfície, com tempo máximo aceito.

**Estratégia de reuso de código.** Decisão de Gate. Output: lista de pacotes compartilhados planejados (types-only, validation, domain-logic), com fronteiras claras do que é compartilhado e o que é específico por superfície.

**Estratégia de offline e sync.** Decisão de Gate por superfície (cada superfície pode ter postura diferente). Output: matriz "superfície × postura offline" e tecnologia de sync se aplicável (CRDT, replay queue, server-authoritative).

**Estratégia de telemetria e observabilidade por superfície.** Decisão de Gate (categoria) + Stack Gate (ferramenta). Output: taxonomia de eventos compartilhada (eventos de produto têm o mesmo nome em todas as superfícies), modelo de correlação cross-superfície (correlation IDs propagados).

**Estratégia de release coordenado.** Decisão de Gate. Output: política de release (backend primeiro com retrocompatibilidade; feature flags coordenadas; modo de duas fases), gates específicos por superfície (TestFlight, Chrome Web Store review, notarização Apple, WordPress.org review).

### Por que isso merece camada própria

Sem a camada 14 explícita, as decisões transversais ficam dispersas e tendem a ser tomadas localmente por cada superfície, gerando inconsistência. Por exemplo: cada superfície escolhe um SDK de analytics diferente; nomes de eventos divergem; correlation entre superfícies se torna impossível. A camada 14 obriga a decisão a ser tomada uma vez no Gate, com autoridade sobre todas as superfícies.

A camada 14 é também o que materializa o "produto como um todo coerente" em vez de "conjunto de aplicativos com mesmo logo". Em Bizzidia, por exemplo, isso significa que o Master Agent vê o usuário como uma única entidade independente de qual superfície ele usou para começar a interação, e que um workflow iniciado em mobile pode ser continuado em web com estado preservado.

---
