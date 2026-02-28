# RECOMMENDATIONS BY SECTOR
## (From Master Architecture Document)

---

## 1. REGULAR SEO RECOMMENDATIONS

### Content Structure
- **Pillar page + topic cluster model** (generates 30% more organic traffic, maintains rankings 2.5x longer)
- **Topic Cluster Content** around each pillar:
  - Cost/pricing pages: "How Much Does [Service] Cost in [City]?"
  - Comparison pages: "[Service A] vs [Service B]: Which Do You Need?"
  - Problem/solution pages: "Signs You Need [Service]"
  - Process pages: "What to Expect During [Service]"
  - FAQ pages for voice search
  - Area pages: "[Service] in [Nearby City]"
- Link clusters back to pillar; cluster pages interlink laterally
- Use "Best X for Y" roundup format (highest-performing content type for niche sites)
- Long-tail keyword targeting for achievable rankings

### Technical SEO Checklist

1. **Crawlability**: XML sitemap, robots.txt properly configured, no orphan pages
2. **Indexability**: Canonical tags on all pages, no accidental noindex
3. **Page Speed**: LCP < 2.5s, INP < 200ms, CLS < 0.1
4. **Mobile-First**: Responsive design, tap targets 48px minimum
5. **Schema Markup**: LocalBusiness, Service, FAQPage, Review on every relevant page
6. **Internal Linking**: Every page reachable within 3 clicks, contextual anchor text
7. **URL Structure**: `/services/[service-slug]/`, `/areas/[city-slug]/`, `/[service]-in-[city]/`
8. **HTTPS**: SSL required; mixed content blocks indexing
9. **Hreflang**: Not needed for single-language local sites
10. **Core Web Vitals**: Pass all three metrics at 75th percentile

### Backlink Strategy
- Chamber of Commerce membership (authoritative .org backlink)
- HARO, Qwoted, ResponseSource for journalist quote requests
- Local sponsorships (sports teams, school events, community)
- Guest posts on local blogs
- Competitor backlink audit (find their referring domains, pursue same)
- Broken link building on local authority sites
- Testimonial link building (provide testimonials for backlinks)
- Statistics content (create local market data that attracts citations)

### Citation Building
1. Audit current citations with BrightLocal (identify NAP inconsistencies)
2. Correct all inconsistencies before building new citations
3. Submit to major data aggregators (Acxiom, Neustar/Localeze)
4. Submit to tier-1 directories (Yelp, BBB, Yellow Pages, industry-specific)
5. Submit to tier-2 local directories (city government, Chamber, neighborhood sites)
6. Monitor monthly for drift and new opportunities

---

## 2. AI VISIBILITY / GENERATIVE ENGINE OPTIMIZATION (GEO)

### Digital Twin Concept
- **Digital Twin**: Synchronized representation of your business across the web
- LLMs assess entity authority by checking: consistency, completeness, freshness, sentiment across all digital touchpoints
- AI systems retrieve data through: Query Decomposition → Contextual Layering → Entity Verification → Response Synthesis

### GEO Content Optimization Methods (Proven Impact)

| Method | Visibility Boost | Implementation |
|--------|-----------------|-----------------|
| Cite Sources | +30–40% | Include inline citations to authoritative data |
| Expert Quotation Addition | +41% | Add relevant expert quotes to content |
| Statistics Addition | +30–40% | Embed specific numbers and data points |
| Fluency Optimization | +10–20% | Clear, well-written prose |
| Easy-to-Understand Language | +10–20% | Accessible, non-technical writing |
| Keyword Stuffing | -10% | DO NOT USE - reduces visibility |

**Critical Finding**: Sites ranked 5th in SERP saw 115.1% visibility increase from Cite Sources method. This demonstrates GEO can democratize visibility for newer/lower-ranked sites.

### Entity Optimization Framework (4 Steps)

**1. NAP Consistency**
- Name, Address, Phone identical across: website header/footer, GBP, Yelp, BBB, industry directories, social media
- Use exact same formatting everywhere

**2. Google Business Profile (Full Optimization)**
- Fill every field: attributes, services, Q&A, posts, geotagged photos, holiday hours
- Regular updates increase AI visibility

**3. Schema.org Markup (JSON-LD)**
- Deploy LocalBusiness (or specific subtypes like `HomeAndConstructionBusiness`)
- Include: full NAP, services, areaServed, aggregateRating, openingHours
- Use `@id` identifiers for cross-referencing between pages

**4. Content Extractability**
- Write self-contained paragraphs (make sense when pulled out of context)
- Front-load key information
- Use clear descriptive headings
- Structure content for AI parsing

**5. Multi-Platform Presence**
- Active profiles: YouTube, LinkedIn, Reddit, industry-specific review platforms
- Keyword-rich profiles
- Regular engagement and content updates

### llms.txt Implementation
- Place at domain root: `yourdomain.com/llms.txt`
- Structure: H1 title → blockquote summary → organized link lists to key content
- Create Markdown versions of critical pages (services, FAQs, about)
- Cross-verify that pages in llms.txt are not disallowed in robots.txt
- robots.txt = gatekeeper; llms.txt = tour guide for AI crawlers

### Schema Architecture

**Homepage**: LocalBusiness schema with full NAP, areaServed (array of cities), hasOfferCatalog

**Service Pages**: Service schema with provider reference, areaServed, description, offers

**City/Area Pages**: LocalBusiness schema with specific areaServed for that city, hasOfferCatalog

**FAQ Pages**: FAQPage schema with Question/Answer pairs mirroring conversational queries

**Review Display**: Review schema nested within LocalBusiness

---

## 3. WEBSITE BUILDING RECOMMENDATIONS

### Above-the-Fold Architecture
Users form opinions within 0.05 seconds. Must contain:

1. **Headline**: Outcome-focused, location-specific
   - Example: "Licensed Electrician in Fort Lauderdale — Same-Day Estimates"

2. **Subheadline**: Reinforces value proposition and addresses pain point

3. **Phone Number**:
   - Click-to-call in top-right header
   - Sticky on scroll
   - A 61% increase in mobile calls was documented by adding click-to-call header button

4. **Primary CTA**: High-contrast button
   - "Get Your Free Estimate" or "Call Now"

5. **Trust Bar**: 2–4 signals
   - Google rating with review count
   - Licensing badge
   - Guarantee badge
   - Years in business

6. **Hero Image/Video**: Relevant service imagery or short video testimonial

### CTA Placement Strategy

| Location | Purpose |
|----------|---------|
| Above the fold | Primary CTA (highest priority) |
| After problem statement | Contextual CTA reinforcing urgency |
| After testimonials | CTA leveraging social proof momentum |
| After service details | CTA for users needing info first |
| Sticky mobile footer | Persistent call button on mobile |
| Exit intent | Form popup with lead magnet offer |

### Phone vs. Form Strategy

**Phone Calls = Primary Conversion Action** (for local services)
- 70% of mobile searchers use click-to-call directly from search results
- Phone must appear in: header (every page), above-fold hero, footer, contact page, beside every CTA
- Phone calls have higher conversion rates than forms

**Forms = Secondary Capture**
- For after-hours and users who prefer async communication
- **Optimal: 3 fields maximum** (Name, Phone, Brief Description)
- Reducing from 5 to 3 fields increases conversion by 48%

### Trust Signal Positioning

| Signal | Impact | Placement |
|--------|--------|-----------|
| Money-back guarantee badge | +32% sales | Near primary CTA |
| Trust badges near CTAs | +12.6% conversion lift | Inline with form/CTA |
| Video testimonials | 80% higher conversion vs. text | Below fold, before secondary CTA |
| 100+ Google reviews | +37% revenue from GBP | Above fold trust bar |
| Industry certifications (NATE, GAF, state license) | Establishes legitimacy | Header trust bar + service pages |
| BBB accreditation | Third-party validation | Footer + about page |

**Fact**: 18% of form abandonment stems from trust concerns. Visible security and guarantee badges address this.

### Value Equation Framework (Hormozi)
**Value = (Dream Outcome × Perceived Likelihood) ÷ (Time Delay × Effort & Sacrifice)**

**Maximize Dream Outcome (Hero Section)**
- Headline paints end result, not process (e.g., "A Beautiful, Leak-Free Roof That Lasts 25 Years")
- Before/after images showcase transformations
- Specific outcome metrics ("Over 2,400 projects completed since 2009")

**Maximize Perceived Likelihood (Social Proof Section)**
- Star ratings with review count prominently displayed
- Named testimonials with photos and specific results
- Case studies with measurable outcomes
- License numbers, certifications, insurance visible

**Minimize Time Delay (Urgency Section)**
- "Same-day estimates" / "Response within 30 minutes"
- Real-time availability indicators
- "Next available appointment: Today"

**Minimize Effort & Sacrifice (CTA/Process Section)**
- 3-field form, not 10
- Click-to-call button (one tap to connect)
- "We handle everything — permits, cleanup, insurance paperwork"
- Clear 3-step process: "1. Call → 2. We Inspect → 3. Problem Solved"

### Offer Stacking and Risk Reversal

**Primary Offer**: Free estimate / Free inspection

**Value Stack**: "Includes: On-site inspection + Written estimate + Insurance consultation + Financing options"

**Guarantee**: "100% satisfaction guaranteed or we redo the work at no cost"

**Risk Reversal**: "No obligation. No pressure. Cancel anytime."

**Urgency Lever**: Seasonal promotions, limited availability messaging

---

## 4. FUNNEL / LEAD GENERATION & CONVERSION

### Lead Capture Workflow

**1. Phone as Primary Channel**
- Click-to-call button prominently displayed
- Dynamic number insertion (different numbers per traffic source for tracking)
- All calls recorded for quality scoring and training

**2. Form as Secondary Channel**
- Keep it SHORT: 3 fields (Name, Phone, Brief Description)
- Email/async communication for after-hours leads
- Exit-intent popup with lead magnet

**3. Lead Attribution**
- Deploy unique tracking numbers per marketing channel:
  - Organic search
  - GBP
  - Paid ads
  - Direct
- Use CallRail or CallSource for keyword-level attribution
- Link call data to subsequent conversions and revenue in CRM

### Review Acquisition Automation

**Workflow**:
1. **Trigger**: Service completion marked in CRM/scheduling system
2. **Delay**: 2–24 hours post-service (optimized for positive sentiment)
3. **Channel**: SMS preferred (higher open rates) + email backup
4. **Message**: Personalized ("Hi [Name], thanks for choosing us for your [service]. Would you share your experience?")
5. **Sentiment Routing**:
   - 4–5 stars → Direct to Google review page
   - 1–3 stars → Route to internal feedback form for resolution
6. **Follow-up**: One reminder 48 hours later if no response
7. **Tools**: GoHighLevel, Thrive Local, GBPPromote

### KPI Dashboard (What to Track)

| Metric | Tool | Frequency |
|--------|------|-----------|
| Organic phone calls by landing page | CallRail + GA4 | Weekly |
| Form submissions by source | GA4 Events | Weekly |
| GBP actions (calls, directions, clicks) | GBP Insights | Weekly |
| Keyword rankings | SEMrush/BrightLocal | Weekly |
| Citation consistency score | BrightLocal | Monthly |
| Review count and average rating | GBP + BrightLocal | Weekly |
| AI visibility mentions | Semrush AI Toolkit or Otterly.AI | Monthly |
| Revenue per lead source | CRM + CallRail | Monthly |
| Cost per qualified lead | GA4 + CRM | Monthly |

### Conversion Rate Optimization Checklist

- [ ] Click-to-call `tel:` links on all phone numbers
- [ ] GA4 configured with conversion events (calls, forms, contact page visits)
- [ ] CallRail/CallSource DNI (Dynamic Number Insertion) implemented
- [ ] 3-field form implemented (Name, Phone, Description only)
- [ ] Trust signals visible above-the-fold
- [ ] Page speed optimized (LCP < 2.5s)
- [ ] Mobile responsive and tap-friendly
- [ ] Testimonials/reviews section prominent
- [ ] Offer stack clearly communicated
- [ ] Guarantee/risk reversal messaging visible

---

## PRIORITY ORDER FOR YOUR 5 PAGES

1. **Technical First**: Schema markup, page speed, mobile optimization
2. **Trust Signals Second**: Reviews, testimonials, badges, trust bar
3. **Conversion Third**: CTA placement, phone buttons, forms, value equation
4. **Content Fourth**: Pillar page structure, cluster plan, FAQ section
5. **AI Visibility Fifth**: Schema optimization, llms.txt, entity consistency

---

## QUICK REFERENCE: What to Include on Each Service Page

✅ Above-the-fold: Headline, subheadline, phone, primary CTA, trust bar, hero image
✅ Trust section: Reviews, testimonials (named, with photos), certifications
✅ Value equation: Dream outcome, likelihood, time, effort sections
✅ Service details: What you do, how it works, why you're different
✅ FAQ section: 5-10 FAQs with schema markup
✅ Social proof: Case studies, before/after, results metrics
✅ Secondary CTAs: At least 2-3 additional CTAs throughout page
✅ Footer: Phone, address, hours, social links, trust badges
✅ Schema markup: LocalBusiness, Service, FAQPage, Review JSON-LD
✅ Exit intent: Popup offer for email capture if needed
