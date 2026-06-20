---
type: lens_portal_taxonomy
substrate_status: monolith
lens_number: 24
lens_slug: "positioning"
lens_name: "Modelagem de Posicionamento e Narrativa de Produto"
wave: 0
portal_version: "1.0.0"
last_updated_at: "2026-05-28"
plugin_introduced_at: "1.13.0"
plugin_compatible_since: "1.13.0"
---

# Portal Taxonomico — Lente 24: Modelagem de Posicionamento e Narrativa de Produto

**Tipo:** Documento canonico de lente — vocabulario, praticas, anti-padroes, heuristicas, gatilhos, conexao inter-lente.
**Consumidor primario:** agente `lens-24-positioning` (passo 4.6).
**Consumidores secundarios:** `phase-2-orchestrator`, `evolving-feature`, `evolving-bugfix`, `wave-reviewer` (categoria `lens_portal_compliance`), `spec-reviewer`, `portal-reviewer`.
**Companheiro:** `_core/MODELING_PORTAL/core/lens-24-positioning/axis-cross.md`.

---

## Filosofia

Esta lente modela **como o produto se apresenta ao mundo e se defende no mercado**. Posicionamento e a interface entre **o que o produto e** (modelado em todas as outras lentes) e **o que o mercado percebe** (que decide compra, retencao, advocacy). Sem posicionamento explicito, produto compete em terreno definido por concorrentes; com posicionamento errado, produto e ignorado mesmo quando tecnicamente superior.

**Distincao fundamental vs Lente 5 (Experience):** Lente 24 trata do **lado de fora** (mercado, narrativa, marca, GTM); Lente 5 trata do **lado de dentro** (interacao com quem ja entrou no produto). Mensagem externa (lens-24) atrai; experiencia interna (lens-5) retem.

**Posicao na Pipeline:**
- **Onda:** 0 (Enquadramento estrategico do produto)
- **Predecessoras:** Lente 1 (Domain — vocabulario ubiquo), Lente 15 (Opportunities — onde expandir muda positioning)
- **Sucessoras:** Lente 2 (Requirements — persona/value prop derivam aqui), Lente 19 (Cost — pricing strategy), Lente 26 (Analytics — metrics de positioning), Lente 5 (Experience — tom de voz interno alinhado com externo)
- **Fase 2 pos-Stack Gate:** Nao — esta lente permanece agnostica de stack

---

## Metodos e frameworks aplicaveis

### Frameworks fundacionais de positioning

- **Positioning (Trout & Ries, 1981).** Classico fundacional — "positioning is not what you do to a product, it's what you do to the mind of the prospect." Estabelece principios de differentiation, perception management, category occupation.
- **Obviously Awesome (April Dunford, 2019).** Framework moderno B2B de positioning em 5 componentes: competitive alternatives + unique attributes + value (what those attributes enable) + who cares + market category. Aplica como recipe operacional moderno.
- **Crossing the Chasm (Geoffrey Moore).** Segmentacao Innovators / Early Adopters / Pragmatists (early majority) / Conservatives (late majority) / Skeptics + estrategia **beachhead vertical** (dominar nicho antes de generalizar). Aplica em produtos B2B tech enfrentando chasm.
- **The Discipline of Market Leaders (Treacy & Wiersema).** Tres value disciplines mutuamente exclusivas: Operational Excellence (preco e conveniencia), Product Leadership (best in class), Customer Intimacy (solucao customizada). Produto escolhe uma como dominante.

### Frameworks de proposta de valor

- **Value Proposition Canvas (Strategyzer / Osterwalder).** Mapa de pains + gains + jobs do customer x products & services + pain relievers + gain creators. Aplica como discovery sistematica de fit produto-cliente.
- **Lean Canvas (Ash Maurya).** Adaptacao do Business Model Canvas para early-stage — problem + solution + unique value prop + unfair advantage + customer segments + channels + cost + revenue + metrics. Aplica como articulacao one-pager de positioning + business model.
- **JTBD (Christensen / Ulwick).** Captura progresso que persona quer alcancar. Aplica como angle alternativo a value prop classica — produto "contratado" para fazer um job.

### Frameworks de categoria

- **Category Design (Play Bigger — Lochhead/Ramadan/Peterson).** Categoria nova vs competir em categoria existente. Conceitos: **category** vs **product** competition, lightning strike (evento de criacao de categoria), POV (point of view).
- **Reframing.** Reposicionar produto em categoria diferente (mais favoravel). Classico: Apple iPad reframed laptop como tablet-replacement, nao tablet como laptop-replacement.

### Frameworks de moats e defesa

- **7 Powers (Hamilton Helmer, 2016).** Taxonomia rigorosa de 7 power sources: **Counter-positioning** (entrante adota modelo que incumbentes nao podem copiar sem destruir core), **Scale Economies** (custo unitario cai com volume), **Switching Costs** (custo do cliente migrar), **Network Economies** (valor aumenta com adocao — same-side ou cross-side), **Branding** (premium pricing por percepcao), **Cornered Resource** (acesso exclusivo a recurso critico), **Process Power** (capability operacional dificil de replicar). Aplica como diagnostico rigoroso de moat real vs imaginado.
- **Five Forces (Porter).** Forcas competitivas — entrantes, substitutos, poder de barganha de fornecedores/compradores, rivalidade. Aplica como mapa de pressao competitiva no nicho.
- **Blue Ocean Strategy (Kim & Mauborgne).** Criar mercado novo nao-contestado (blue ocean) vs competir em mercado existente (red ocean). Cross-reference com lens-15-opportunities.

### Frameworks de discovery de proposta

- **The Mom Test (Rob Fitzpatrick).** Discovery de value prop sem viés — perguntas que extraem comportamento passado em vez de opinião futura. Aplica em early-stage para validar pain real vs imaginado.
- **Continuous Discovery Habits (Teresa Torres).** Discovery continua semanal com Opportunity Solution Tree (cross-reference lens-15). Aplica como cadencia operacional de positioning iterativo.

### Frameworks de storytelling

- **StoryBrand 7-element framework (Donald Miller).** Cliente como hero / problema / produto como guia (nao hero) / plano / call-to-action / evitar fracasso / alcancar sucesso. Aplica como recipe operacional para narrativa de produto.
- **Hero's Journey (Joseph Campbell, aplicado a marketing).** Estrutura narrativa universal aplicada a storytelling de produto. Aplica em conteudo de marca / case studies.
- **Strategic Narrative (Andy Raskin).** Narrativa em 5 atos: name a big shift in the world + show stakes + tease promised land + introduce magic + show proof. Aplica em pitch decks + brand positioning enterprise.

### Frameworks de pricing

- **Value-Based Pricing (Hermann Simon — "Confessions of the Pricing Man").** Preco baseado em valor entregue, nao custo. Aplica em B2B / SaaS / produtos com value capture defensavel.
- **Cost-Plus Pricing.** Preco = custo + margem. Aplica em commodities / hardware / contratos governamentais.
- **Penetration Pricing.** Preco baixo inicial para ganhar market share rapido. Aplica em platform plays / land grabs.
- **Skimming Pricing.** Preco alto inicial para early adopters, baixar conforme adocao expande. Aplica em produtos tech premium.
- **Anchoring + Decoy Effect (Behavioral Economics).** Tier "decoy" inflado para tornar tier real parecer barato. Aplica em SaaS multi-tier.
- **Tiered Pricing + Packaging.** Versoes (good / better / best) + bundling. Aplica em SaaS B2B mature.

### Frameworks de GTM (Go-to-Market)

- **PLG (Product-Led Growth — OpenView / Wes Bush).** Produto vende a si mesmo via self-serve trial / freemium / viral loops. Aplica em produtos com tempo-ate-valor baixo + dor concreta.
- **Sales-Led Enterprise Motion (Predictable Revenue — Aaron Ross + MEDDIC + BANT).** Outbound + qualification + multi-stakeholder closing. Aplica em ACVs $50k+ / longa janela de decisao / multi-buyer.
- **Community-Led Growth.** Comunidade alimenta adocao via word-of-mouth + advocacy + content. Aplica em developer tools / open source / consumer.
- **Bullseye Framework (Weinberg & Mares — "Traction").** 19 canais possiveis (SEO, SEM, social, content, viral, business dev, sales, affiliate, etc.). Descoberta sistematica do channel certo via experiment.
- **AARRR / Pirate Metrics (Dave McClure).** Funnel canonico: Acquisition / Activation / Retention / Referral / Revenue. Aplica como medicao de eficacia de GTM. Cross-reference lens-26-analytics.

### Frameworks de identidade e marca

- **Brand Archetype (Carl Jung / Margaret Mark).** 12 arquetipos universais (Hero, Outlaw, Magician, Innocent, Explorer, Sage, Jester, Lover, Caregiver, Ruler, Creator, Everyman). Aplica como linguagem comum para discutir brand personality.
- **Brand Voice Document.** Document canonico declarando voice attributes (witty / serious / warm / authoritative) + vocabulary preferred + forbidden + tone variations per channel. Aplica como artefato operacional.
- **Brand Pillars / Key Messages.** 3-5 mensagens chave que produto repete consistentemente cross-channel. Aplica como ancora de comunicacao.

### Frameworks de SEO e organico

- **Content-Led SEO (Animalz / Foundation / Grow & Convert).** Conteudo aprofundado servindo intent especifica de busca. Cadencia regular. Aplica em produtos B2B com sales cycle longo.
- **Programmatic SEO.** Geracao automatizada de paginas para long-tail keywords via templates + data. Aplica em produtos com data structurada que escala (Airbnb, Zillow, indeed).
- **PLG SEO.** Conteudo orientado por jobs-to-be-done que leva usuario do problema ao produto. Aplica em PLG.

---

## Vocabulario canonico (ubiquitous language da lente)

### Value proposition e diferenciacao

- **Value Proposition** (canonico) — promessa de valor entregue a persona em troca de algo. Sinonimo aceito: "proposta de valor".
- **Unique Selling Proposition (USP)** — atributo unico que diferencia produto de alternatives. Vocabulario classico de marketing.
- **Unique Value Proposition (UVP)** — versao mais moderna de USP em B2B SaaS. Articulado em 1-3 sentencas.
- **Differentiation** — eixos onde produto e mensuravelmente diferente de competitive alternatives. Eixos podem ser feature, experience, price, brand, channel, business model.
- **Positioning Statement** — frase canonica que articula positioning. Template classico Geoffrey Moore: "For [target customer] who [statement of need], the [product name] is a [product category] that [statement of key benefit]. Unlike [primary competitive alternative], our product [statement of differentiation]."
- **Job-to-be-Done (JTBD)** — progresso que persona quer alcancar. Cross-reference lens-02 + lens-15.

### Categoria e mercado

- **Category** — grupo de produtos que clientes mentalmente agrupam (CRM, observability, project management). Distinto de "feature set".
- **Category Design** — criar categoria nova vs competir em existente. Vocabulario Play Bigger.
- **Reframing** — reposicionar produto em categoria diferente (mais favoravel).
- **Lightning Strike** — evento marcante de criacao de categoria (Play Bigger). Ex.: AppDynamics inventou APM, HubSpot inventou inbound marketing.
- **POV (Point of View)** — posicao distintiva do produto sobre como o mundo funciona / deveria funcionar. Vocabulario Play Bigger.

### Persona e segmentos

- **Buyer Persona** — quem **compra** o produto. Distinto de **User Persona** (quem usa). Em B2B enterprise tipicamente sao pessoas diferentes (CFO compra, analyst usa).
- **User Persona** — quem **usa** o produto. Cross-reference lens-05-experience.
- **ICP (Ideal Customer Profile)** — perfil ideal de cliente — firmographics (industry, size, revenue, geography) + technographics + behaviors. Aplica em B2B.
- **Segment** — recorte de mercado com necessidades / comportamento similar. Distinto de persona (persona e dentro do segment).
- **Beachhead Vertical** — vertical especifica onde dominar antes de generalizar. Vocabulario Crossing the Chasm.
- **TAM / SAM / SOM** — Total Addressable Market (mercado total) / Serviceable Addressable Market (mercado realista) / Serviceable Obtainable Market (mercado atingivel em curto prazo). Tres concentric circles.

### Moats e poder competitivo

- **Moat** — vantagem competitiva duravel. Sinonimo informal canonico no vocabulario startup (Warren Buffett origin). Sinonimo rejeitado: "barreira" (vago).
- **Counter-positioning (Helmer)** — entrante adota modelo de negocio que incumbente nao pode copiar sem destruir core business. Ex.: Netflix streaming vs Blockbuster rental — Blockbuster nao podia oferecer streaming sem canibalizar lojas.
- **Scale Economies (Helmer)** — custo unitario cai com volume. Ex.: Amazon AWS, Costco.
- **Switching Cost (Helmer)** — custo do cliente migrar para alternative. Ex.: SAP ERP, Salesforce com customizacoes.
- **Network Economy (Helmer)** — valor aumenta com adocao. Direct (same-side, ex.: telephone) ou indirect (cross-side, ex.: marketplaces). Cross-reference lens-15.
- **Branding (Helmer)** — premium pricing por percepcao. Ex.: Apple, Hermes, Tiffany.
- **Cornered Resource (Helmer)** — acesso exclusivo a recurso critico (talento raro, IP, contrato). Ex.: Pixar com seu team de animacao em early days.
- **Process Power (Helmer)** — capability operacional dificil de replicar. Ex.: Toyota Production System.

### Marca e identidade

- **Brand** — somatorio de percepcoes do mercado sobre produto + empresa. Distinto de "logo" (logo e elemento visual; brand e percepcao agregada).
- **Branding** — atividade deliberada de construir percepcoes de brand.
- **Brand Voice** — personalidade verbal da marca (witty, serious, warm, authoritative, irreverent). Aplica em todos os canais externos.
- **Brand Personality** — personalidade total da marca (extends voice + visual + behavior). Vocabulario Jung archetypes.
- **Verbal Identity** — vocabulario preferred + forbidden + nomenclatura de features + como nomear produto. Vocabulario canonico que aparece em strings de UI (cross-reference lens-29-content + lens-05-experience).
- **Visual Identity** — logo + tipografia + cores + iconografia + foto/ilustracao style. Distinto de UI design system (lens-06-ui-macro).
- **Vocabulary (Preferred / Forbidden)** — lista de palavras canonicas vs proibidas. Ex.: "user" vs "customer" vs "member" — escolha consciente.
- **Narrative Arc** — historia que produto conta ao longo do tempo. StoryBrand 7-element ou Strategic Narrative 5-act.
- **Hero / Villain / Guide** — vocabulario StoryBrand — customer e hero, problema e villain, produto e guide (nao hero).

### Pricing

- **Pricing Strategy** — abordagem macro (value-based / cost-plus / penetration / skimming / freemium).
- **Pricing Model** — estrutura de cobranca (flat / per seat / per usage / tier / hybrid). Cross-reference lens-19-cost.
- **Packaging** — agrupamento de features em bundles / tiers. Cross-reference modelo Good/Better/Best.
- **Anchoring** — tier inflado como ancora para fazer tier-alvo parecer razoavel. Vocabulario Behavioral Economics.
- **Decoy Effect** — tier inferior intencionalmente menos atrativo para empurrar para tier desejado.
- **Land-and-Expand** — entrar com pequeno deal + expandir conforme adocao cresce. Vocabulario SaaS B2B.

### GTM

- **Go-to-Market (GTM)** — estrategia de levar produto ao mercado.
- **GTM Motion** — modo dominante (sales-led / product-led / community-led / hybrid).
- **Sales-Led** — sales team gera demanda + qualifica + fecha. Outbound + multi-touch + multi-stakeholder. Tipico em ACV $50k+.
- **Product-Led Growth (PLG)** — produto vende a si mesmo via self-serve / freemium / viral. Tipico em ACV $0-50/mes prosumer / SMB.
- **Community-Led** — comunidade alimenta adocao via advocacy + content + word-of-mouth. Tipico em developer tools / open source.
- **Hybrid GTM** — combinacao (PLG bottom-up + sales-led enterprise expansion).
- **AARRR / Pirate Metrics** — funnel canonico Acquisition / Activation / Retention / Referral / Revenue.
- **Top-of-Funnel (TOFU) / Middle (MOFU) / Bottom (BOFU)** — estagios do funnel. TOFU = awareness; MOFU = consideration; BOFU = decision.
- **Channel** — meio de aquisicao (SEO, paid ads, sales outbound, partner, content, community, etc.).
- **Bullseye** — descoberta sistematica de channel via experimentation (Weinberg & Mares).

### Prova social e reputacao

- **Social Proof** — evidencia externa que valida produto (case studies, testimonials, logos, numbers, certifications). Aplica como reducer de friction em decisao.
- **Case Study** — historia detalhada de cliente especifico com resultado mensuravel.
- **Testimonial** — quote curto de cliente, tipicamente com photo + role + company.
- **Logo Wall** — display de logos de clientes (especialmente enterprise) como social proof.
- **Press / PR (Public Relations)** — gestao de imagem publica via media coverage.
- **Reputation Management** — gestao continua de percepcao publica (reviews, social mentions, crisis response).

### SEO e organico

- **SEO (Search Engine Optimization)** — pratica de aparecer organicamente em search engines.
- **Content-Led SEO** — conteudo aprofundado servindo intent. Cadencia regular.
- **Programmatic SEO** — geracao automatizada de paginas para long-tail keywords.
- **Search Intent** — o que usuario quer atingir ao buscar. Informational / Navigational / Commercial / Transactional.

---

## Praticas recomendadas

### Discovery e validacao

- **The Mom Test antes de validar value prop.** Entrevistas com perguntas que extraem comportamento passado, nao opiniao futura. "Voce ja teve esse problema?" em vez de "Voce gostaria de uma solucao para X?".
- **Value Proposition Canvas + JTBD para discovery sistematica.** Mapear pains/gains + jobs do customer; mapear pain relievers + gain creators do produto. Fit emerge da intersecao.
- **Continuous Discovery semanal (Teresa Torres).** Discovery nao e fase, e cadencia. 1-3 interviews/semana com customers para refinar positioning continuo.

### Articulacao

- **Positioning Statement formal antes de copy.** Template Geoffrey Moore. Time inteiro acorda em uma frase canonica. Copy de marketing deriva dessa frase.
- **Obviously Awesome 5-component checklist.** Competitive alternatives + unique attributes + value + who cares + market category. Cada componente articulado explicitamente.
- **Brand Voice Document como artefato versionado.** Document com voice attributes + vocabulary preferred + forbidden + tone variations per channel. Versionado em git ou Notion.

### Categoria

- **Category Design quando produto e fundamentalmente novo.** Criar categoria nova quando produto resolve problema antes nao-resolvido OR resolve problema existente de forma fundamentalmente diferente.
- **Reframing quando categoria existente prejudica produto.** Reposicionar em categoria mais favoravel se categoria atual carrega baggage negativo.
- **Beachhead vertical antes de generalizar.** Crossing the Chasm — dominar vertical especifica antes de tentar horizontalizar.

### Moats e defesa

- **7 Powers diagnostic para moat real vs imaginado.** Helmer's framework rigoroso — listar quais 7 powers o produto tem mensuravelmente. Sem nenhuma, produto e commodity.
- **Counter-positioning quando entrante vs incumbente.** Adotar modelo que incumbente nao pode copiar sem destruir core business.
- **Network effects exigem cold-start strategy.** Chicken-and-egg requer subsidiar lado / single-player utility / piggyback em rede existente.

### Pricing

- **Value-based pricing em B2B SaaS / produtos com value capture.** Preco ancorado em valor entregue, nao custo de producao.
- **Anchoring + Decoy em multi-tier SaaS.** Tier "Enterprise" anchored alto faz "Pro" parecer razoavel; tier "Free" empurra para "Pro".
- **Land-and-expand em ACV B2B.** Entrar pequeno + expandir conforme prova valor.

### GTM

- **Choose ONE motion dominant.** Tentar fazer sales-led + PLG + community-led simultaneamente diluje. Escolher um dominante, complementar com outros.
- **Bullseye experimentation para descobrir channel.** Testar 3-5 channels em paralelo com small bets; double-down no que funciona.
- **AARRR como medicao operacional.** Cada estagio com metric + target. Cross-reference lens-26-analytics.

### Storytelling

- **StoryBrand 7-element como recipe.** Customer hero / villain / guide / plan / CTA / failure / success.
- **Cliente como hero, produto como guide.** Anti-padrao classico: produto se posiciona como hero. Hero e cliente; produto e Yoda.

---

## Anti-padroes

### Articulacao

- **Positioning ausente OR mais-do-mesmo.** "We are the leading platform for X" sem differentiation. Resultado: produto invisivel em sea-of-sameness. Correcao: April Dunford 5-component + Geoffrey Moore template.
- **Feature dump como value prop.** Lista de features como argumento de venda. Customer nao compra features — compra job-done. Correcao: JTBD + Value Prop Canvas.
- **"We do everything" como positioning.** Produto que serve todos serve ninguem bem. Correcao: ICP + beachhead vertical.

### Categoria

- **Forcar Category Design em produto sustaining.** Time declara "criamos nova categoria" quando produto e incremental em categoria existente. Custo de category creation > beneficio. Correcao: triagem honesta — produto realmente cria categoria OR e melhor competitor em existente?
- **Competir em categoria desfavoravel sem reframing.** Produto fica em categoria que carrega baggage negativo. Correcao: reframing explicit.

### Moats

- **Network effect imaginado.** Declarar network effect em produto que tem apenas data network effect via scale (quality melhora com mais data) OR utility individual sem effect cross-user. Correcao: 7 Powers diagnostic — qual exato e o moat?
- **Moat de "first mover".** First mover nao e moat em si — incumbentes podem ser ultrapassados quando entrante tem better positioning + execution. Correcao: identificar power real (Counter-positioning, Scale Economy, Switching Cost, etc.).
- **Moat de "team / culture".** Time excelente nao e moat — team pode ser hired by competitors. Correcao: codificar capability em Process Power (institutional learning).

### Pricing

- **Cost-plus em produto com value capture defensavel.** Cobrar pelo custo perdedor — captura fracao do valor que poderia. Correcao: value-based pricing.
- **Pricing sem packaging.** Single price single tier — limita expansao + nao otimiza per segment. Correcao: tiered + bundling.
- **Discount como default.** Sales discount sistematico erode percepcao de valor + margem. Correcao: list price defensavel + discount excepcional com criteria.

### Persona e segments

- **Confusao Buyer vs User Persona em B2B.** Marketing comunica para User; Buyer decide; descompasso = no deals. Correcao: separar Buyer Persona e endereçar ambos.
- **ICP vazio.** "Empresas de tecnologia" nao e ICP — firmographics ausentes. Correcao: ICP com industry + size + revenue + tech stack + behavior.

### Storytelling

- **Produto como hero.** Self-aggrandizing copy "Nos somos lideres revolucionarios em..." . Reader nao se conecta. Correcao: cliente hero, produto guide (StoryBrand).
- **Storytelling sem villain.** Sem antagonista, narrativa fica plana. Villain pode ser status quo, dor especifica, competitor approach. Correcao: villain explicito.

### GTM

- **GTM motion multiplas simultaneas mal executadas.** Tentar PLG + sales-led + community ao mesmo tempo dilui. Correcao: escolher dominant motion.
- **Sales-led em produto $0-50/mes.** Custo de aquisicao supera LTV. Correcao: PLG.
- **PLG em produto $50k+ ACV enterprise multi-stakeholder.** Self-serve nao fecha deals enterprise. Correcao: sales-led ou hybrid PLG-bottom-up + sales expand.

### SEO

- **SEO como afterthought.** Conteudo escrito sem SEO research = traffic zero. Correcao: keyword research + intent mapping antes de produzir.
- **Programmatic SEO em produto sem data scale.** PSEO precisa de data estruturada substancial para escalar. Sem isso, vira spam.

### Identidade

- **Brand voice inconsistente cross-channel.** Site formal + Twitter casual + email transactional = brand fragmentada. Correcao: Brand Voice Document + governance.
- **Verbal identity contradiz linguagem ubiqua do produto.** Marketing chama de "user", produto chama de "member", suporte chama de "customer". Confusao + percepcao de cheap product. Correcao: vocabulary preferred unificado (cross-reference lens-01).

---

## Gatilhos de deteccao

### Modalidade explicita (palavras-chave no briefing)

- **Termos de positioning:** "positioning", "posicionamento", "value proposition", "proposta de valor", "USP", "UVP", "differentiation", "diferenciacao", "positioning statement".
- **Termos de categoria:** "category", "categoria", "category design", "reframing", "Play Bigger", "POV".
- **Termos de persona/segment:** "ICP", "ideal customer profile", "buyer persona", "user persona", "TAM", "SAM", "SOM", "beachhead", "segment".
- **Termos de moat:** "moat", "vantagem competitiva", "competitive advantage", "network effect", "switching cost", "counter-positioning", "7 Powers", "Helmer".
- **Termos de pricing:** "pricing strategy", "value-based pricing", "freemium", "tier", "packaging", "anchoring", "decoy effect", "land and expand".
- **Termos de GTM:** "GTM", "go-to-market", "sales-led", "product-led", "PLG", "community-led", "AARRR", "pirate metrics", "bullseye", "channel".
- **Termos de storytelling:** "StoryBrand", "narrative arc", "hero/villain/guide", "strategic narrative", "brand story".
- **Termos de marca:** "brand voice", "brand personality", "brand archetype", "verbal identity", "visual identity", "vocabulary".

### Modalidade implicita (padroes semanticos)

- **Briefing menciona "concorrentes" / "alternativas":** mapear competitive alternatives + differentiation explicit.
- **Briefing menciona "nova categoria" / "primeiro a fazer":** validar category design vs reframing — Play Bigger framework.
- **Briefing menciona "vamos cobrar":** definir pricing strategy + model + packaging.
- **Briefing menciona "quero vender para":** detalhar ICP + buyer persona + segments + beachhead vertical.
- **Briefing menciona "queremos ser referencia":** brand positioning + Strategic Narrative framework.
- **Briefing menciona "freemium" / "trial" / "self-serve":** validar PLG fit.
- **Briefing menciona "enterprise" / "deal grande":** validar sales-led motion.
- **Briefing menciona "comunidade" / "open source":** validar community-led motion.

---

## Heuristicas finais

### Articulacao

- **Positioning ausente e positioning ruim em construcao.** Sem articulacao explicita, mercado define posicionamento do produto — tipicamente em desfavor.
- **Differentiation precisa ser mensuravel + valuable.** "Faster, easier, better" nao serve. Numero, eixo claro, importance pro customer.
- **Positioning statement deve caber em 1 frase.** Se nao cabe, nao esta claro. Refinement continuo ate caber.

### Categoria

- **Category creation e investment de anos, nao meses.** Play Bigger reporta 5-7 anos para estabelecer nova categoria. Sem patience + capital, ficar em categoria existente e estrategia correta.
- **Reframing barato; category creation caro.** Reframing pode acontecer em meses; categoria nova exige market education sustained.

### Moats

- **Moat sem 7 Powers diagnostic e wishful.** Helmer rigorous — produto tem qual exato power? Sem resposta clara, moat e teorico.
- **Network effects exigem cold-start strategy.** Sem mecanismo de bootstrap (subsidiar lado, single-player utility, piggyback), network effect nao se materializa.
- **Counter-positioning e o power mais subestimado para entrantes.** Incumbente nao pode copiar sem destruir core. Procurar este power especificamente em entrante.

### Pricing

- **Value-based pricing vence cost-plus quando valor e defensavel.** B2B SaaS / produtos com ROI mensuravel — cobrar fracao do ROI.
- **Anchoring + Decoy aumentam conversion sem mudar produto.** Behavioral economics aplicavel sem moral hazard se executado com transparencia.
- **Land-and-expand reduz friction de entrada.** Pequeno commitment inicial + expansao com prova de valor.

### Persona

- **Buyer Persona != User Persona em B2B enterprise.** Marketing para Buyer; produto para User. Confusao = no deals.
- **ICP vazio = sales spray-and-pray.** Sem ICP, sales gasta tempo em prospects mal-fit. Conversion baixa.

### Storytelling

- **Cliente hero, produto guide.** StoryBrand fundamental. Produto que se posiciona como hero perde conexao.
- **Sem villain, narrativa fica plana.** Status quo, dor, competitor approach — villain claro engaja.

### GTM

- **Choose one motion dominant.** Multiple motions parallel diluem.
- **GTM motion deriva do ACV + customer profile.** $0-50/mes prosumer → PLG. $50-500/mes SMB → PLG + sales support. $5k+/mes mid-market → sales-led + PLG bottom-up. $50k+ enterprise → sales-led.

### Marca

- **Brand voice consistency cross-channel = trust.** Inconsistency = confusao percepcao.
- **Verbal identity unifica com linguagem ubiqua do produto.** Anti-padrao "user" em site, "member" em produto, "customer" em suporte.

---

## Conexao com lentes irmas (F1)

### Lentes que alimentam esta (upstream)

- **Lente 1 — Domain.** Linguagem ubiqua do dominio influencia verbal identity. Vocabulary preferred deve ser coerente com ubiquitous language interna. **Termos compartilhados:** Vocabulary, Ubiquitous Language.
- **Lente 15 — Opportunities.** Onde expandir muda positioning. Categoria muda se entra em adjacent possible. **Termos compartilhados:** Where-to-Play, Strategic Theme, Category.

### Lentes que esta alimenta (downstream)

- **Lente 2 — Requirements.** Persona, value prop, ICP derivam aqui. Requirements canonizados aqui. **Termos compartilhados:** Persona, Goal, Value Proposition.
- **Lente 19 — Cost.** Pricing strategy + model + packaging materializam aqui; unit economics em lens-19. **Termos compartilhados:** Pricing Model, ARPU, LTV.
- **Lente 26 — Analytics.** AARRR funnel + NSM + activation/retention metrics derivam de positioning. **Termos compartilhados:** AARRR, North Star Metric, Funnel.
- **Lente 5 — Experience.** Tom de voz interno alinha com Brand Voice externo. User Persona consume aqui. **Termos compartilhados:** Persona (User), Brand Voice, Tone.
- **Lente 29 — Content.** Verbal identity vira microcopy + content guidelines. **Termos compartilhados:** Verbal Identity, Vocabulary, Brand Voice.

### Lentes irmas intra-onda (Onda 0)

- **Lente 2 — Requirements** (`lens-02-requirements`)
- **Lente 15 — Opportunities** (`lens-15-opportunities`)

### Vocabulario compartilhado

- **Persona** — aparece em lens-24 (Buyer + User), lens-02 (formato de user story), lens-05 (UX persona operacional). Convencao: Persona declarada aqui (Buyer + User explicitamente separadas em B2B); User Persona reutilizada em lens-02 e lens-05. Cross-reference lens-15 (Job Atlas para adjacent possibles).
- **Value Proposition** — aparece em lens-24 (articulada formalmente), lens-02 (requirements derivam dela), lens-26 (metricas que medem entrega de valor). Convencao: declarada aqui; metricas operacionalizam em lens-26.
- **Goal / Strategic Theme** — aparece em lens-24 (where-to-play e strategic themes), lens-02 (OKRs como origem), lens-15 (oportunidades alinhadas a strategic themes). Convencao: declarado aqui; OKRs operacionalizam em lens-02.
- **Category** — aparece em lens-24 (category design / reframing), lens-15 (adjacent possible em categoria nova). Convencao: categoria atual + alvo declarada aqui; mudancas via lens-15.
- **Vocabulary / Verbal Identity** — aparece em lens-24 (canonicamente), lens-01 (ubiquitous language do dominio), lens-29 (microcopy aplicada), lens-05 (tom de voz). Convencao: declarado aqui; consistency cross-channel.
- **Brand Voice / Tone** — aparece em lens-24 (external brand), lens-5 (internal tom de uso). Convencao: external aqui; alignment interno em lens-5.
- **Pricing Model** — aparece em lens-24 (strategy + packaging), lens-19 (unit economics + ARPU). Convencao: declarado aqui; unit economics em lens-19.
- **AARRR / Funnel** — aparece em lens-24 (canonicamente), lens-26 (instrumentado). Convencao: declarado aqui; instrumentacao em lens-26.

### Anti-padroes de fronteira

- **Modelar metricas operacionais aqui.** Pertence a lens-26-analytics. Aqui declaramos AARRR funnel + NSM conceitualmente; instrumentacao em lens-26.
- **Modelar unit economics aqui.** Pertence a lens-19-cost. Aqui declaramos pricing strategy + model + packaging; calculo de margem em lens-19.
- **Modelar UX interno aqui.** Pertence a lens-5-experience. Aqui declaramos brand voice external; tone interno em lens-5.
- **Modelar microcopy aqui.** Pertence a lens-29-content. Aqui declaramos verbal identity + vocabulary preferred; aplicacao em microcopy em lens-29.
- **Modelar requirements aqui.** Pertence a lens-02-requirements. Aqui declaramos personas + value props; requirements derivam em lens-02.

---

## Limites

- **Definir requirements** — pertence a lens-02.
- **Modelar oportunidades** — pertence a lens-15.
- **Modelar unit economics + margem por tenant** — pertence a lens-19.
- **Modelar funnel instrumentado** — pertence a lens-26.
- **Modelar UX interno + jornadas** — pertence a lens-5.
- **Modelar microcopy aplicada** — pertence a lens-29.
- **Modelar visual design system** — pertence a lens-06-ui-macro.
- **Definir tecnologias concretas** — pertence a Stack Gate.

---

## Referencias cruzadas

- **Axis-cross desta lente:** `_core/MODELING_PORTAL/core/lens-24-positioning/axis-cross.md`
- **Eixos canonicos:** `_core/DECISION_AXES_BY_LENS.md` (secao Lente 24)
- **Refinamentos por plataforma (v1.14+):** `_core/MODELING_PORTAL/platforms/{plataforma}/lens-24/`
- **Agente da lente:** `agents/modeling/wave-0/lens-24-positioning.md`
- **Schema de output:** `schemas/modeling/per-lens/lens-24-schema.md`
- **Protocolo do portal:** `_core/MODELING_PORTAL/README.md`
- **Framework historico (deprecated v1.13.0):** `_core/MODELING_FRAMEWORK/lentes/lens-24-positioning.md`

## Historico de versoes do portal

| Versao | Data | Mudancas |
|--------|------|----------|
| 1.0.0 | 2026-05-28 | Versao inicial em v1.13.0. Doutrina migrada de framework e enriquecida com vocabulario canonico (~50 termos) + 25 metodos/frameworks (Positioning Trout&Ries, Obviously Awesome April Dunford, Crossing the Chasm, Value Disciplines, Value Prop Canvas, Lean Canvas, JTBD, Category Design, Reframing, 7 Powers Helmer, Five Forces, Blue Ocean, Mom Test, Continuous Discovery, StoryBrand, Hero's Journey, Strategic Narrative, Value-Based/Cost-Plus/Penetration/Skimming Pricing, Anchoring+Decoy, Tiered Pricing, PLG, Sales-Led Enterprise+MEDDIC, Community-Led, Bullseye Framework, AARRR, Brand Archetype Jung, Brand Voice, Content-Led SEO, Programmatic SEO) + 17 praticas + 18 anti-padroes + 15 heuristicas + gatilhos explicitos + implicitos + conexao com 5 lentes upstream/downstream + 8 termos compartilhados + 5 anti-padroes de fronteira. |
