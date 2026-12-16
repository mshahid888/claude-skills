---
name: aeo-seo
description: Get a brand mentioned and cited in AI answers (ChatGPT, Perplexity, Google AI Overviews and AI Mode) using the 4-video method: entity fix, keyword and prompt research, citation-ready content, multi-platform publishing, and a 30-day plan.
---

# AEO and AI SEO

- Use this skill when the task is getting a brand mentioned or cited in AI answers, ranking in ChatGPT, Perplexity, Google AI Overviews or AI Mode, fixing brand identity for AI search, or running a 30 day AI SEO plan.

- Read the matching reference file before doing the work. The four source videos are listed in `references/sources.md` and their full transcripts are in `references/transcripts/`.

## How AI search works

- Treat SEO as the foundation of AEO. AI assistants retrieve from the same web index that traditional search uses, so a page invisible to Google or Bing is usually invisible to AI answers too.

- Compete for mentions, not positions. An AI answer synthesizes sources and decides who to mention or cite, so there is no fixed rank to win.

- Measure visibility, not rankings. Citations are probabilistic, so the same prompt can cite different sources on different runs. Track mention rate across a fixed prompt panel instead of chasing one position.

- Treat each platform separately. Only 7 of the top 50 most cited domains appear on Google AI Overviews, ChatGPT and Perplexity together. ChatGPT leans on high authority publishers, Perplexity overlaps most with Google top 10 results, and AI Mode cites very different sources from AI Overviews.

- Remember that AI search expands one prompt into many subqueries. This is query fan-out, and it rewards full topic coverage over one page aimed at one exact phrase. Fan-out queries are synthetic and mostly have zero search volume, so use them as a window into what the AI considers important, not as a keyword list.

- Know the two ways a brand enters AI answers. Wide consistent mentions can enter training data, and crawlable pages can be retrieved live. Both matter, and the second is ordinary SEO.

## Start with identity

- Fix identity before chasing links or content volume. If machines cannot tell who the brand is, what it offers and how it relates to known things, they hedge and skip the citation.

- Ship the minimal viable entity for each brand, author and flagship product. The full checklist is in `references/03-entity-seo-mve.md`.

- Use one canonical name everywhere, one stable Organization @id reused across all schema, and 5 to 10 high signal SameAs links only. Keep names, URLs and NAP identical across the site, LinkedIn, YouTube and one review platform.

- Build one topic hub per core intent and link brand, authors and products together with precise anchors. A page with no hub context is an orphan that models cannot place.

## Find what to target

- Pick keywords with the sweet spot test: demand, business fit, intent and difficulty. A keyword with no conversion path is wasted traffic even if it ranks.

- Read intent from the live results page. The top 10 results show what Google thinks the searcher wants, so match that format before writing anything.

- For new or weak pages, target keywords with difficulty 10 or less. Julian Goldie ranks new pages this way and reached 66 to 134 clicks a day in 30 days from near zero.

- Start from Google Search Console. It shows the exact queries that already find the site, which is the best seed list for both keywords and prompts.

- Map prompts as well as keywords. Ask what buyers ask before they buy, which comparisons they run, and what follow-ups come next. Keep the prompt panel fixed so results stay comparable over time.

## Make citation-ready content

- Answer the core question early, keep each section focused, name entities precisely, support claims with evidence, and make every important section understandable on its own.

- Write the keyword into the title and the first line, write in the first person, mention the brand naturally, and add calls to action that teach the AI what the page offers. This is the Goldie page pattern in `references/04-chatgpt-rank-blueprint.md`.

- Go deeper than the AI summary. AI Overviews now cover commercial and transactional queries too, so surface level content earns no click. Add original data, opinions, case studies and specific examples.

- Publish the same answer in more than one place. A page plus a matching YouTube video plus posts on Reddit, LinkedIn and X gives the AI several retrievable sources that all point at the same brand. YouTube is the most cited domain in AI Overviews, so video is not optional.

- Run a 15 to 20 minute quality check on every article before publishing. Check intent match, keyword placement, facts, readability and AI slop. The checklist is in `references/04-chatgpt-rank-blueprint.md`.

## Earn mentions and links

- Earn mentions in three tiers: editorial sources, communities, and owned surfaces. Aim for accurate topic relevant evidence, not volume.

- Build 3 to 5 natural relevant authoritative links per page. Never buy cheap bulk links. One hundred cheap links can harm the site and cost more to clean up than they ever return.

- Reverse engineer competitors. Find who links to them, verify the contact, and run outreach with follow-ups. Most links come from the follow-up, and 5 to 10 links per 100 emails is a normal return.

- Use journalist queries for free mentions. Fifteen minutes a day on query platforms is the starter tactic before any paid outreach.

## Measure and decide

- Track mentions, citations, share of voice, accuracy, sentiment, identifiable referral traffic, self reported influence and qualified outcomes separately. No single number proves value.

- Expect low click through from AI answers. One field study found about 1 percent of AI Overview visits click a cited link, so measure presence and mentions, not just traffic.

- Re-run the same fixed prompt panel monthly and log citations, misattributions and zero citation cases. Keep the date, the prompt set and the competitors in the record so changes stay comparable.

- Note the Ahrefs case study honestly. AI search was 0.5 percent of Ahrefs traffic but 12.1 percent of signups in June 2025. That is their result, not a universal benchmark.

## Run the 30 day plan

- Follow the combined 30 day plan in `references/30-day-plan.md`. It merges the Surfer plan and the Ahrefs plan into one sequence: baseline, access and entity fix, one money page, one topical cluster, promotion and measurement.

- Do not promise a ranking position or a guaranteed result. Label every projection as an estimate and every creator claim with its source.

## Available connectors

- This skill needs no external connector. It uses web search and page fetch for research and verification.

- If a task needs a service this skill does not cover, look for a maintained API or MCP server for it.

## Websites

- [Ahrefs AEO Course](https://ahrefs.com/academy/aeo-course) for the free 12 lesson AEO course by Sam Oh. Carry the course page into the work and verify lesson titles against the chapter list in `references/01-ahrefs-aeo-playbook.md`.

- [Surfer Academy video](https://www.youtube.com/embed/7DRO4rEIHDk) for the complete SEO and AI SEO beginner course with the 30 day plan. Verify the plan steps against `references/02-surfer-seo-foundations-30day.md`.

- [Entity SEO for AI Search](https://youtu.be/eaVpWC3rxbQ) for the Charles Floate and James Dooley conversation. Verify the entity checklist against `references/03-entity-seo-mve.md`.

- [How to Rank in ChatGPT](https://juliangoldie.com/rank-in-chatgpt-and-ai-seo/) for Julian Goldie's case study and step by step guide. Verify the steps against `references/04-chatgpt-rank-blueprint.md`.
