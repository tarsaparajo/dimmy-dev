---
type: lens_portal_axis_cross
substrate_status: monolith
lens_number: 24
lens_slug: "positioning"
lens_name: "Modelagem de Posicionamento e Narrativa de Produto"
wave: 0
portal_version: "1.1.0"
last_updated_at: "2026-05-28"
plugin_introduced_at: "1.13.0"
plugin_compatible_since: "1.13.0"
---

# Portal Axis-Cross — Lente 24: Modelagem de Posicionamento e Narrativa de Produto

**Tipo:** Documento canonico — impacto da combinacao dos eixos do DAG.
**Consumidor primario:** agente da lente (passo 4.6 — etapas 4 e 5 do passo).
**Consumidor secundario:** `decision-axes-gate` (pre-validacao opcional), `wave-reviewer` (categoria `lens_portal_compliance`).
**Companheiro:** `_core/MODELING_PORTAL/core/lens-24-positioning/taxonomy.md`.

---

## Filosofia

Eixos do DAG da Lente 24 nao existem isoladamente — eles se compoem em combinacoes que sao **coerentes**, **aceitaveis**, **anti-padrao cruzado** OR **invalidas formais**. Este documento mapeia o espaco de combinacao em:

- Arquetipos canonicos (combinacoes recomendadas por contexto).
- Combinacoes de alto risco (anti-padroes cruzados especificos de Positioning).
- Conexoes intra-onda com Requirements (lens-02) e Opportunities (lens-15).
- Sinais de premature detection.
- Regras de combinacao formalmente invalida.

**Fonte canonica das opcoes:** `_core/DECISION_AXES_BY_LENS.md` secao Lente 24.

---

## Eixos de decisao (cross-reference)

| Eixo | Opcoes principais |
|------|-------------------|
| **Estrategia go-to-market** | sales-led / product-led / community-led / hibrido por segmento |
| **Categoria competitiva** | compete em categoria existente / cria categoria nova (category design) / reframing |
| **Moats principais** | efeito de rede / custo de mudanca / dados proprietarios / marca / economia de escala / integracao / IP / mistura / **counter-positioning (Helmer)** (v1.13.0+) / **process power (Helmer)** (v1.13.0+) / **cornered resource (Helmer)** (v1.13.0+) |
| **Modelo de pricing** | flat / por seat / por usage / por tier com bundling / freemium / mistura crescente / **land-and-expand** (v1.13.0+) |
| **Canais predominantes** | auto-servico web / app stores / marketplaces / parceiros / direct sales / mistura |
| **Persona de compra** | mesma da persona de uso / distinta (buyer vs user) / multiplas por segmento / **ICP formal com firmographics + technographics + behaviors** (v1.13.0+) |
| **Estrategia SEO/organica** | paid-only / SEO basico / content-led com cadencia / programmatic SEO em escala |
| **Identidade verbal** | informal / brand voice document / + vocabulario preferido e proibido / + glossario cruzado com linguagem ubiqua (liga com Lente 1) |

## Eixos novos v1.13.0+

| Eixo | Opcoes |
|------|--------|
| **Framework de positioning predominante (v1.13.0+)** | sem framework formal / Trout & Ries (classico) / Obviously Awesome (April Dunford) / Crossing the Chasm (Geoffrey Moore) / Value Disciplines (Treacy & Wiersema) / Play Bigger (Category Design) / mistura per dominio |
| **Framework de pricing predominante (v1.13.0+)** | sem framework formal / value-based pricing (Hermann Simon) / cost-plus / penetration pricing / skimming pricing / anchoring + decoy (Behavioral Economics) |
| **Framework de storytelling predominante (v1.13.0+)** | sem framework formal / StoryBrand (Donald Miller) / Hero's Journey / Strategic Narrative (Andy Raskin) / mistura |
| **Brand archetype dominante (v1.13.0+)** | Hero / Outlaw / Magician / Innocent / Explorer / Sage / Jester / Lover / Caregiver / Ruler / Creator / Everyman / hibrido |

---

## Arquetipos canonicos

### Arquetipo A — Category Definer (Novo mercado)

**Contexto tipico:** produto fundamentalmente novo que cria categoria. Sem competitive alternatives diretos. Mercado educava-se com produto.

**Combinacao base:**
- **GTM:** community-led + content-led OR sales-led enterprise visionary.
- **Categoria:** cria categoria nova (category design — Play Bigger).
- **Moats:** counter-positioning (incumbentes em categoria antiga nao podem copiar) + branding (forte) + emergente network effect.
- **Pricing:** premium value-based (criando categoria justifica premium) + early-stage skimming.
- **Canais:** content-led + thought leadership + PR + community.
- **Persona:** ICP formal + visionary buyer (early adopters Geoffrey Moore).
- **SEO:** content-led com cadencia + thought leadership pieces.
- **Identidade verbal:** brand voice document forte + POV (point of view) explicito.
- **Framework positioning:** Play Bigger + Obviously Awesome.
- **Framework pricing:** value-based + skimming.
- **Framework storytelling:** Strategic Narrative (Andy Raskin) — name the shift + show stakes + promised land + magic + proof.
- **Brand archetype:** Magician OR Sage (lider intelectual da nova categoria).

**Racional:** category creation exige investimento alto em market education. Storytelling poderoso + thought leadership + PR alimentam categoria. Counter-positioning protege quando incumbentes finalmente reagem.

**Trade-offs:**
- Category creation custa anos (5-7 tipico). Sem capital + paciencia, fracassa.
- Risco de "category zero" — categoria nao decola e produto fica sem mercado.

**Praticas recomendadas:**
- "Category Design quando produto e fundamentalmente novo."
- "Counter-positioning quando entrante vs incumbente."
- "Continuous Discovery semanal (Teresa Torres)" — refinar positioning conforme categoria emerge.

**Quando desviar:** se categoria nao decola em 24 meses, reavaliar como Reframer (mover para categoria existente).

---

### Arquetipo B — Reframer (Categoria existente, posicao distinta)

**Contexto tipico:** produto entra em categoria existente mas com posicionamento fundamentalmente diferente. Compete contra incumbentes via differentiation clara.

**Combinacao base:**
- **GTM:** PLG OR sales-led + PLG bottom-up.
- **Categoria:** reframing — recontextualizar produto em categoria existente.
- **Moats:** switching cost emergente + branding + integracao + (talvez) network effect.
- **Pricing:** value-based tiered + anchoring + decoy.
- **Canais:** mistura — content-led + paid + sales selective.
- **Persona:** ICP formal + buyer != user (em B2B).
- **SEO:** content-led com cadencia + competitive keyword targeting.
- **Identidade verbal:** brand voice document + vocabulario preferred + forbidden.
- **Framework positioning:** Obviously Awesome (April Dunford) — 5-component recipe.
- **Framework pricing:** value-based + tiered + anchoring.
- **Framework storytelling:** StoryBrand (Donald Miller).
- **Brand archetype:** Hero OR Outlaw (challenger).

**Racional:** reframing usa categoria existente (familiaridade) mas com angle distinto. Differentiation clara contra incumbentes. Custo menor que category design.

**Trade-offs:**
- Compete contra incumbentes com mindshare.
- Differentiation precisa ser mensuravel + sustentavel.

**Praticas recomendadas:**
- "Obviously Awesome 5-component checklist" obrigatorio.
- "Positioning Statement formal antes de copy."
- "Reframing quando categoria existente prejudica produto."

**Quando desviar:** se reframing nao gera traction, considerar pivot OR niche defender.

---

### Arquetipo C — Niche Defender (Vertical specialization)

**Contexto tipico:** produto que domina nicho vertical especifico (vertical SaaS, ferramentas para industria especifica). Beachhead profundo antes de generalizar.

**Combinacao base:**
- **GTM:** sales-led em ACVs $20k+/year OR PLG + sales hybrid em SMB vertical.
- **Categoria:** compete em categoria existente (vertical especifica).
- **Moats:** switching cost (customizado para industria) + branding (autoridade no nicho) + dados proprietarios da industria + cornered resource (expertise vertical).
- **Pricing:** value-based per seat OR per usage especifico da industria.
- **Canais:** sales direct + industry events + content vertical-specific + partner referrals.
- **Persona:** ICP super especifico (industry + size + role + tech stack vertical).
- **SEO:** programmatic SEO se data scale + content vertical especifico.
- **Identidade verbal:** brand voice + vocabulario industria-especifico (jargao apropriado).
- **Framework positioning:** Crossing the Chasm (beachhead vertical) + Treacy/Wiersema (Customer Intimacy).
- **Framework pricing:** value-based per ROI vertical.
- **Framework storytelling:** customer-as-hero in vertical context.
- **Brand archetype:** Sage (autoridade do nicho) OR Caregiver (servir necessidades especificas).

**Racional:** beachhead vertical permite dominar antes de generalizar. Switching cost + expertise especifica + dados proprietarios criam moat duravel no nicho.

**Trade-offs:**
- TAM limitado per vertical.
- Generalizacao posterior dificil (produto otimizado para vertical).

**Praticas recomendadas:**
- "Beachhead vertical antes de generalizar."
- "Customer Intimacy" como value discipline.
- "Brand archetype Sage" — autoridade do nicho.

**Quando desviar:** ao saturar nicho, expansao para verticais adjacentes (cross-reference lens-15).

---

### Arquetipo D — Mass Market Challenger (Disruption do incumbente)

**Contexto tipico:** produto que ataca incumbente estabelecido em mercado grande. Tipicamente low-end disruption ou nova tecnologia.

**Combinacao base:**
- **GTM:** PLG agressivo + community-led + viral loops.
- **Categoria:** compete em categoria existente (ataque ao incumbente) OR reframing.
- **Moats:** counter-positioning (incumbente nao pode copiar sem destruir core) + scale economies emergentes + network effects + branding (challenger underdog).
- **Pricing:** freemium aggressive + penetration pricing + land-and-expand.
- **Canais:** auto-servico web + viral loops + social + content + paid acquisition.
- **Persona:** ICP amplo (mass market) + buyer = user tipicamente.
- **SEO:** content-led + programmatic SEO em escala + paid SEM aggressivo.
- **Identidade verbal:** brand voice irreverent / disruptive / underdog.
- **Framework positioning:** Trout & Ries (positioning vs incumbente) + counter-positioning.
- **Framework pricing:** penetration + freemium.
- **Framework storytelling:** StoryBrand com villain explicito (incumbente).
- **Brand archetype:** Outlaw (rebel against status quo) OR Jester.

**Racional:** mass market exige scale rapida. Freemium + viral loops + PLG escalam economicamente. Counter-positioning protege quando incumbente reage.

**Trade-offs:**
- Burn alto para scale.
- Incumbente pode replicar / acquirir.
- Margem fina em low-end disruption.

**Praticas recomendadas:**
- "Counter-positioning quando entrante vs incumbente."
- "PLG em produto com tempo-ate-valor baixo."
- "Bullseye experimentation para descobrir channel."

**Quando desviar:** apos atingir scale, mover para sustaining (B) OR up-market expansion.

---

### Arquetipo E — Enterprise Sales-Led Solution

**Contexto tipico:** produto B2B enterprise com ACV $50k-$5M+. Sales cycle longo, multi-stakeholder, customizacoes contratuais.

**Combinacao base:**
- **GTM:** sales-led (Predictable Revenue + MEDDIC) + Account-Based Marketing.
- **Categoria:** compete em categoria existente (Gartner Magic Quadrant relevante).
- **Moats:** switching cost (integration profunda) + branding (trust enterprise) + cornered resource (compliance certifications) + integracao com enterprise stack.
- **Pricing:** value-based custom (per contract negotiation) + tiered + land-and-expand.
- **Canais:** sales direct + partner channel + RFP responses + executive briefings.
- **Persona:** ICP enterprise (Fortune 500 / mid-market upper) + buyer DISTINTO de user (CIO/CISO compra; analyst usa) + multi-stakeholder (champion + economic buyer + technical buyer + influencers).
- **SEO:** content-led thought leadership + presence em analyst reports (Gartner/Forrester).
- **Identidade verbal:** brand voice professional / authoritative + vocabulario enterprise.
- **Framework positioning:** Obviously Awesome B2B + Treacy/Wiersema (Operational Excellence + Customer Intimacy).
- **Framework pricing:** value-based negotiated.
- **Framework storytelling:** Strategic Narrative (Andy Raskin) — visao de futuro enterprise.
- **Brand archetype:** Ruler (autoridade enterprise) OR Sage.

**Racional:** enterprise sales exige trust + customizacao + multi-touch. ACV alto justifica sales investment. Switching cost cria moat duravel.

**Trade-offs:**
- Sales cycle 6-18 meses tipico.
- Custo de aquisicao alto.
- Customer success investment significativo.

**Praticas recomendadas:**
- "Sales-Led em ACV $50k+."
- "Buyer Persona != User Persona em B2B."
- "Land-and-expand em ACV B2B."

**Quando desviar:** se mercado se commodifica, considerar PLG bottom-up para complementar sales-led.

---

### Arquetipo F — Bootstrap / Indie Hacker

**Contexto tipico:** produto rentavel mantido por individual / time pequeno. Foco em lucratividade + sustentabilidade. Capital limitado.

**Combinacao base:**
- **GTM:** PLG self-serve + community-led organico.
- **Categoria:** compete em categoria existente (geralmente nicho).
- **Moats:** branding personal (founder-led) + switching cost emergente + cornered resource (founder expertise).
- **Pricing:** simple tiered (3 tiers max) + value-based.
- **Canais:** content marketing + Twitter / X + Hacker News + Indie Hackers + Product Hunt.
- **Persona:** ICP especifico (early adopters tech-savvy tipicamente).
- **SEO:** content-led com cadencia (founder writes).
- **Identidade verbal:** founder-personality-driven + transparent + tecnico.
- **Framework positioning:** Obviously Awesome adaptado para indie.
- **Framework pricing:** value-based simples.
- **Framework storytelling:** founder journey + product story.
- **Brand archetype:** Creator OR Explorer.

**Racional:** capital limitado forca PLG + community. Founder-led brand reduz custo de aquisicao via authenticity.

**Trade-offs:**
- Escala limitada por bandwidth do founder.
- Risco de bus factor (founder unico).

**Quando desviar:** ao atingir traction significativa, considerar funding + scale (mover para B/D).

---

### Hibrido

Operador pode declarar **hibrido entre arquetipos**. Ex.: "Category Definer enterprise" = A + E (categoria nova com sales-led motion). "Reframer com beachhead vertical" = B + C. Agente apresenta combinacao base do dominante + delta + pergunta opcoes conflitantes.

Registrar em `decisions[].portal_consultation.archetype_identified` com formato `"A+E"`.

---

## Anti-padroes cruzados

### Anti-padrao cruzado A — Category Design sem capital + paciencia

**Combinacao:**
- Categoria: cria categoria nova
- Capital insuficiente para 5-7 anos de market education
- Pressao por traction em <12 meses

**Por que e armadilha:** category creation exige investimento alto e sustained em market education. Sem capital, categoria fica "category zero" — declarada mas nao adotada.

**Sintoma:** produto chamando-se "primeiro X" sem mercado entender o que e X.

**Correcao:** mover para Reframer (B) — usar categoria existente com angle distinto.

---

### Anti-padrao cruzado B — Sales-led em produto $0-50/mes

**Combinacao:**
- GTM: sales-led
- ACV: < $1k/year per customer

**Por que e armadilha:** custo de sales (CAC) supera LTV. Economics nao fecha.

**Sintoma:** sales team grande + burn alto + churn alto + LTV/CAC < 1.

**Correcao:** mover para PLG (D) OR niche enterprise upsell.

---

### Anti-padrao cruzado C — PLG em produto $50k+ ACV enterprise

**Combinacao:**
- GTM: product-led
- ACV: $50k+/year
- Multi-stakeholder decision

**Por que e armadilha:** self-serve nao fecha deals enterprise. CIO/CISO nao compra via credit card.

**Sintoma:** signups individuais que nao convertem em contract enterprise; deals stuck em "procurement".

**Correcao:** sales-led (E) OR hybrid (PLG bottom-up + sales expand).

---

### Anti-padrao cruzado D — Moat de "first mover" sem outro power

**Combinacao:**
- Moat declarado: "first mover advantage"
- Sem outro power de Helmer's 7 (counter-positioning, switching cost, network economy, scale economy, branding, cornered resource, process power)

**Por que e armadilha:** first mover nao e moat — segundo mover frequentemente vence (Google vs Yahoo, Facebook vs Friendster, Salesforce vs Siebel).

**Correcao:** identificar power real via 7 Powers diagnostic.

---

### Anti-padrao cruzado E — Network effect imaginado em SaaS B2B

**Combinacao:**
- Moats declarados: network effect
- Produto SaaS B2B single-tenant
- Sem mecanismo concreto de utility cross-tenant

**Por que e armadilha:** "mais clientes = melhor produto" via data scale NAO e network effect classico. Network effect exige utility especifica que aumenta com adocao (telephone, marketplace, social network).

**Correcao:** identificar se ha data network effect real OR reframe moat como branding/switching cost.

---

### Anti-padrao cruzado F — Buyer = User em B2B enterprise

**Combinacao:**
- Persona de compra: mesma da persona de uso
- ACV: enterprise ($50k+)
- Multi-stakeholder decision (CIO + CISO + procurement + champion + user)

**Por que e armadilha:** marketing para User; CIO decide; descompasso = no deals.

**Correcao:** separar Buyer Persona + endereçar ambos.

---

### Anti-padrao cruzado G — StoryBrand com produto como hero

**Combinacao:**
- Framework storytelling: StoryBrand
- Copy/messaging posiciona produto como hero ("We are the leading...")

**Por que e armadilha:** StoryBrand fundamental e que CLIENTE e hero, produto e guide. Inverter quebra conexao.

**Correcao:** reescrever copy com customer hero + product guide.

---

### Anti-padrao cruzado H — Pricing sem packaging em B2B SaaS

**Combinacao:**
- Modelo pricing: flat OR per seat single tier
- Sem tiers (Good/Better/Best)
- B2B SaaS mature

**Por que e armadilha:** single tier nao otimiza per segment. SMB e Enterprise pagam mesmo preco; perde-se margem.

**Correcao:** introduzir tiered packaging com anchoring + decoy.

---

### Anti-padrao cruzado I — Verbal identity contradiz linguagem ubiqua

**Combinacao:**
- Identidade verbal: brand voice document + vocabulario preferred
- Vocabulario preferred usa "user" enquanto produto (lens-01) usa "member"

**Por que e armadilha:** inconsistencia cross-channel + percepcao de produto desalinhado.

**Correcao:** glossario cruzado com linguagem ubiqua do dominio (lens-01) — convergencia.

---

### Anti-padrao cruzado J — Brand archetype contradiz GTM

**Combinacao:**
- Brand archetype: Outlaw (rebel against status quo)
- GTM: sales-led enterprise corporate

**Por que e armadilha:** archetype Outlaw atrai early adopters; enterprise compra de archetypes Ruler/Sage/Hero (trust + autoridade). Mismatch.

**Correcao:** alinhar archetype com GTM motion.

---

## Combinacoes intra-onda

### Conexao com lens-02-requirements

**Eixo desta lente:** Estrategia GTM.
**Eixo da lente irma (lens-02):** Origem dos requisitos.

| Esta lente (GTM) | lens-02 (Origem) | Coerencia | Racional |
|--------------------|-------------------|-----------|----------|
| sales-led | feedback de cliente | recomendada | sales-led traz cliente como source primario |
| sales-led | OKR / strategic alignment | recomendada | sales-led tipicamente alinhado a OKR enterprise |
| product-led | discovery continuo | recomendada | PLG alimenta-se de discovery iterativo via analytics + interviews |
| product-led | Outcome-Driven Innovation | recomendada | PLG mede outcomes operacionalmente |
| community-led | discovery continuo | recomendada | community alimenta discovery |
| community-led | feedback de cliente | recomendada | community e source primaria |
| hibrido | mistura | recomendada | hibrido GTM alinha-se com mix de origens |

---

### Conexao com lens-15-opportunities

**Eixo desta lente:** Categoria competitiva.
**Eixo da lente irma (lens-15):** Tipos de oportunidade catalogados.

| Esta lente (Categoria) | lens-15 (Tipos) | Coerencia | Racional |
|-------------------------|-------------------|-----------|----------|
| cria categoria nova (category design) | + ecosystem plays | recomendada | category creation justifica ecosystem para defender categoria |
| cria categoria nova | + platform plays | recomendada | categoria nova + plataforma reforcam moat |
| reframing | feature plays + adjacent possibles | recomendada | reframing usa categoria existente + expande para adjacencies |
| compete em categoria existente | feature plays | recomendada | feature plays competem em categoria existente |

---

## Premature detection

### Sinal A — Briefing sem ICP nem segments definidos

**Contexto detectavel:** briefing fala "para empresas" / "para usuarios" sem firmographics / segments.

**Por que e prematuro:** positioning sem audiencia definida vira generico. ICP precede positioning.

**Sugestao:**
- `deferred`: workshop de ICP/segments primeiro.
- `model_minimum`: declarar ICP placeholder marcado para refinement.

---

### Sinal B — Briefing sem competitive alternatives nominadas

**Contexto detectavel:** briefing fala "somos unicos" / "nao tem concorrente" sem listar alternatives.

**Por que e prematuro:** sem competitive alternatives, differentiation nao tem ancora. "Sem concorrente" tipicamente significa "ainda nao identificamos concorrentes".

**Sugestao:**
- `forced_with_override`: forcar listagem de competitive alternatives (incluindo nao-consumo, status quo, in-house solution).

---

### Sinal C — Briefing menciona "category creation" sem evidencia

**Contexto detectavel:** briefing declara "criamos nova categoria" sem POV claro + sem capital + sem paciencia + sem lightning strike planejada.

**Por que e prematuro:** category design exige investment serio. Sem fundamentos, fica category zero.

**Sugestao:**
- `forced_with_override`: validar se realmente e category creation (Play Bigger criteria) OR reframer.

---

### Sinal D — Eixos do DAG da Onda 0 nao decididos

**Contexto detectavel:** `_dag.md` da Onda 0 ausente OR eixos desta lente com `decided_at: null`.

**Sugestao:** `deferred` (bloqueante — rodar `/dag 0` primeiro).

---

## Heuristicas de calibracao

- **Arquetipo manda em opcoes individuais.** Em duvida, perguntar "qual arquetipo este produto e?".

- **Combinacoes raras merecem suspeita.** Combinacao fora de arquetipos canonicos = `requires_human_validation`.

- **GTM motion segue ACV + customer profile.** Algoritmo: ACV $0-50/mes → PLG. $50-500/mes → PLG+sales support. $5k+/mes → sales-led+PLG bottom-up. $50k+ → sales-led.

- **Categoria atual vs alvo divergem.** Quando produto compete em categoria atual A mas declara alvo categoria B, exige category design OR reframing explicit.

- **Brand archetype influencia tudo.** Voice + visual + storytelling + GTM coerentes com archetype escolhido.

---

## Regras de combinacao invalida

### Regra invalida 1 — Sales-led em ACV freemium

**Combinacao:**
- GTM: sales-led
- Modelo pricing: freemium
- ACV: <$50/mes per customer

**Por que e invalida:** unit economics nao fecha. CAC>LTV.

**Acao:**
1. PAUSAR.
2. Opcoes: PLG (recomendado) OR mover ACV up-market (enterprise tier).

---

### Regra invalida 2 — Category design sem capital nem paciencia

**Combinacao:**
- Categoria: cria categoria nova
- Capital declarado insuficiente para 5-7 anos
- Pressao por revenue em <12 meses

**Por que e invalida:** category creation falha sem investment sustained.

**Acao:**
1. PAUSAR.
2. Opcoes: mover para Reframer (B) — recomendado OR confirmar capital + paciencia.

---

### Regra invalida 3 — Moat declarado sem 7 Powers correspondente

**Combinacao:**
- Moat declarado (ex.: "network effect", "first mover", "team excellence")
- Sem mapeamento para 1+ dos 7 Powers de Helmer

**Por que e invalida:** moat sem power real e wishful thinking. Decisoes estrategicas baseadas em moat imaginado quebram.

**Acao:**
1. PAUSAR.
2. Apresentar 7 Powers diagnostic.
3. Opcoes: identificar power real OR declarar honestamente "sem moat ainda" (early-stage acceptable).

---

### Regra universal — Reabertura silenciosa de DAG

Output da lente declarar opcao de eixo diferente da decidida no `_dag.md` SEM `append_log[]` correspondente = invalido.

---

## Referencias cruzadas

- **Taxonomy desta lente:** `_core/MODELING_PORTAL/core/lens-24-positioning/taxonomy.md`
- **Eixos canonicos:** `_core/DECISION_AXES_BY_LENS.md` (secao Lente 24)
- **DAG agent:** `agents/modeling/decision-axes-gate.md`
- **Agente da lente:** `agents/modeling/wave-0/lens-24-positioning.md`
- **Wave-reviewer:** `agents/quality/wave-reviewer.md`
- **Refinamentos por plataforma (v1.14+):** `_core/MODELING_PORTAL/platforms/{plataforma}/lens-24/axis-cross.md`
- **Framework historico (deprecated v1.13.0):** `_core/MODELING_FRAMEWORK/lentes/lens-24-positioning.md`

## Historico de versoes do portal

| Versao | Data | Mudancas |
|--------|------|----------|
| 1.0.0 | 2026-05-28 | Versao inicial em v1.13.0. 6 arquetipos (A=Category Definer, B=Reframer, C=Niche Defender, D=Mass Market Challenger, E=Enterprise Sales-Led, F=Bootstrap/Indie) + 10 anti-padroes cruzados + 2 conexoes intra-onda + 4 sinais premature detection + 5 heuristicas de combinacao + 3 regras invalidas. Tabela de eixos: 8 originais expandidos + 4 eixos novos (Framework de positioning, Framework de pricing, Framework de storytelling, Brand archetype). |
