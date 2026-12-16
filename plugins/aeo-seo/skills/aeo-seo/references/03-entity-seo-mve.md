# Video 3 — Entity SEO for AI Search (Charles Floate with James Dooley)

Source: "Entity SEO for AI Search w/ James Dooley", Charles Floate's YouTube channel, video ID eaVpWC3rxbQ. Full transcript: `transcripts/03-charles-floate-entity-seo.txt`.

## Honest note on this source

The video is mostly a long interview about James Dooley's business story: growing a sports-pitch company from £0.5m to £8m a year on SEO, lead generation, testing culture, team building and embracing AI. The entity method itself is taught in the companion article by Yerain Abreu (yerainabreu.com/blog/entity-seo-ai-search), which summarises the conversation into a checklist. Use the checklist below as the method and the video for the mindset behind it.

## What entity SEO is

Entity SEO is making machines certain about three things: who you are, what you offer, and how that relates to known things. It is alignment across three planes: on site (canonical naming, unique IDs, stable URLs, tight internal links), off site (corroborated profiles, consistent NAP, supplier or author connections), and markup (Organization, Person, Product and Article schemas reusing the same names and SameAs links). If those disagree, models hedge, and hedging means no citation. Disambiguation beats volume: one correct SameAs to a high quality profile does more than 50 weak mentions.

## The minimal viable entity (MVE) checklist

Do this once per brand, then repeat for top authors and flagship products.

- Decide one canonical name and shortname and use it site wide (title, H1, logo alt, legal footer).
- Organization schema with @id yoursite.com/#identity, legalName, and 5 to 10 high signal SameAs (LinkedIn, YouTube, Crunchbase, G2 or BBB, Wikidata if eligible). No junk directories.
- Person schema per author with a stable @id and SameAs to LinkedIn, personal site, and one notable directory if applicable.
- Product or Service pages with a unique @id, GTIN or SKU for real products, or a clear serviceType for services. Connect to the Organization via brand or manufacturer.
- Article schema referencing the author's @id and the Organization publisher @id.
- About and Contact pages that explicitly name execs or authors and reference the same IDs.
- Internal link hubs: one topic hub per core intent. The hub links to supporting articles and supporting articles link back with the exact head term where natural.
- Rule: if you cannot point to the single URL that is the canonical bio, brand identity or product spec, you do not have an entity, just mentions.

## Schema ranked by impact

Organization first (root identity, publisher, ties all child nodes via @id and SameAs), then Person (author identity and attribution), Product or Service (offerings mapped to the knowledge graph), Article (content tied to authors and org), Breadcrumb and ListItem (hierarchy and relationships). Two rules: one Organization @id to rule them all, reused across every schema so nodes merge; SameAs only to editorially controlled or authoritative pages.

## Off-site corroboration that matters

Keep it short and high signal so it can be maintained: Wikidata item if notable, otherwise Crunchbase or vetted industry registries with editorial review; company LinkedIn, YouTube and one reviewer platform that fits the model (G2, Capterra, BBB, Trustpilot); manufacturer, supplier or partner pages that list the brand correctly and link to the canonical page; author bios on third party publications that match on-site names and link to the canonical bio. For local: clean NAP on the primary listings actually controlled. Do not obsess over 300 aggregator sites that will not be maintained.

## Internal linking as entity training data

- One hub per intent or topic. Each hub defines the concept, answers the core FAQs and links to supporting content.
- Use precise anchors, never "click here". If the node is "industrial dehumidifier specs", say that.
- Triangulate: brand, product and author. Link them where it helps the reader so models learn who said what about which thing.
- Follow Google's link best practices: links crawlable, descriptive and consistent.

## Measurement

- Run branded, author and product queries and check AI Overviews. Are you cited and linked? If not, ask why a machine would choose a stronger, clearer node.
- Ask leading LLMs neutral questions ("Who offers X in Y?"). Log whether the brand is mentioned and which URL is cited.
- Track a fixed prompt set monthly. Log AI Overview citations, misattributions and zero citation cases. Expect low referral clicks from AI Overviews (one field study found about 1% of AI Overview visits click a cited link), so measure presence and brand mentions, not just traffic.
- Audit schema coverage and SameAs consistency monthly.

## Common pitfalls

Spray and pray SameAs lists to low quality directories; multiple author names for the same person (initials, nicknames, company aliases); orphan product or service pages with no hub context; schema that fights the page (JSON-LD says one thing, H1 or body say another); chasing links before fixing identity (a roof before the frame); treating AI Overviews like blue links (without concise quotable passages and off-site corroboration, the brand gets summarized without being cited).

## What to do this week

Ship or fix Organization schema with a stable @id and a tight SameAs list. Publish a canonical brand About page and canonical bios for two authors, and reference their @id in Article schema. Stand up one topic hub and connect five existing posts to it with crisp anchors. Update LinkedIn, YouTube and one industry profile to match names and URLs exactly, and add links back to the canonical pages. Document the entity map (org, people, products, key hubs) in the SEO playbook and schedule a quarterly review.

## Mindset from the interview

- Do everything well and holistically. The guests' rule: content and links together, images, video, social following, treat the site like a real business, long-term gains over shortcuts. "There is no knowledge bomb. Just do everything right."
- E-E-A-T matters most in finance and other sensitive niches: author transparency, who wrote the article, who is behind the website, phone number, email address.
- Content should be as short as possible but as long as necessary. Cover the topic in its entirety, including how many articles the topic needs.
- Test everything and keep a testing team. Many claims in SEO do not survive a test. Every day is a school day.
- On AI: embrace it or fall behind ("if you don't innovate you're going to evaporate"). AI lets small teams scale what took 10 years into months if done correctly. Use AI to make each person's job easier and bigger, not only to replace them.
- On niches: go broad first, find where the money actually is, then micro-niche down and double down. For every one site that works, two or three fail to monetise even when they rank, so ranking alone is not the goal.
