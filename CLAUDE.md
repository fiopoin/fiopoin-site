# fiopoin.com: FIOPO Intelligence

Static site on GitHub Pages (repo fiopoin/fiopoin-site, branch main, custom domain fiopoin.com via GoDaddy DNS).

## How the site is built
- One JSON file per edition in `content/YYYY-MM-DD.json`. The newest file becomes the homepage.
- `python3 tools/build.py` renders `templates/page.html.j2` into `index.html`, writes `archive/<date>.html`, `archive/index.html`, `feed.xml`, and the social graphics `social/<date>.png` (1080x1350 feed post), `social/<date>-story.png` (1080x1920 story or reel cover), `social/latest.png` and the caption `social/<date>.txt`. It also writes the search and AI discovery files: `sitemap.xml`, `robots.txt` (welcomes all search engines and AI crawlers) and `llms.txt`, plus per-page canonical URLs, descriptions and schema.org JSON-LD (NewsMediaOrganization and NewsArticle). Never hand edit these; never block crawlers.
- Never hand edit `index.html`, `archive/`, `feed.xml`, `sitemap.xml`, `robots.txt` or `llms.txt`. Edit content JSON or the template, then rebuild.
- Requires `jinja2` and `Pillow` (`pip install --break-system-packages jinja2 pillow` if missing). Fonts are bundled in `tools/fonts`.

## Content JSON schema (copy the latest file and replace every field)
date, date_long, edition, hero{headline, dek, chain[5]{label,value,text}, caption}, tape[6]{label,value,note,dir: up|down|flat}, stories[4]{id, topic, headline, stake{level: hi|md|lo, text}, happened, happening, could{odds[]{label,pct}, text, note}, you[], watch, sources[]{name,url}}, culture[2]{topic, headline, happened, happening, could, you[], sources[]}, calc{gas_now, gas_year_ago, gas_note}, social{kicker, headline, points[3], caption}, social_slots{midday{kicker, headline, points[3], watch, caption}, evening{kicker, headline, points[3], watch, caption}}.
New sections (added November 17, 2026; every field required, nothing left empty or as a placeholder):
yesterday{label, items[5 to 6]{label,text}, sources[]}, regions[6]{region, covers, headline, text, you, sources[]} in this order: China and East Asia; India and South Asia; Europe; Middle East; Africa; South America (North America is covered by the main stories), sports[3]{topic, headline, text, you, sources[]} (at least one non-US sport such as cricket or football), entertainment[2]{same} (at least one non-US film, music or streaming story), trending{label "Trending online", items[2 to 3]{where, text}, sources[]} (only what is actually trending on YouTube, TikTok or X with news, money or entertainment relevance; omit the whole field if nothing fits, never force it), innovation[3]{topic, headline, text, you, sources[]} (at least one outside AI), travel[3]{tag, headline, text, you, image?{src, alt, credit, license, license_url, source_url}, sources[]} (tags: "Hidden treasure", "Famous, done smarter", "Travel money"), picks[2]{kind: Read|Watch, title, by, where, text, sources[]}, events{global[]{when, what, where, url}, industry_title, industry[]{when, what, where, url}, industry_note, sources[]} (every event gets its date, venue or city when published, and a link to the official event page or website; say "venue not yet listed" rather than guessing), highlights{week{label, items[3]{date, text, source, url}}, month{same}, year{same}} (extraordinary accomplishments and milestones: space, science, sport, medicine, engineering; refresh "week" every Monday, "month" at least weekly, "year" when something bigger happens).
The old `culture` field is only for editions before November 17, 2026. The scorecard in "Yesterday in 60 seconds" is computed by build.py from past FIOPO-labeled odds; record outcomes in `content/scorecard.json` as {"YYYY-MM-DD|odds label": "hit"|"miss"} once a call's 30 day window closes. Only the highest-probability option in each odds set is a scored call (hit if it happened, miss if not); a call repeated unchanged while still open counts once, under the date it was first made, so its key uses that first date. Check which calls are due by running build.py's score_for logic rather than counting by hand.
Travel and picks may carry over from the previous edition for up to 7 days if still accurate; refresh travel on Saturdays and picks on Fridays. Events: drop past dates every day and keep the Produced Water Society 2027 track current from producedwatersociety.com/annual-events/.
Finding stories: prefer what is getting the most traction (most-read and trending lists, YouTube and TikTok trending, Google Trends) when choosing among equally solid stories, but every item still needs a dated, linked, reliable source.

## Images and video (copyright and safety)
- Only public domain or openly licensed images: US federal government works (NPS, NASA, NOAA, CDC) or Wikimedia Commons files with a verified license (CC0, CC BY, CC BY-SA). Verify the license on the file page before use. Always fill credit, license and source_url; the template prints the attribution.
- Never use book covers, movie posters, news agency photos, stock photos, or any photo of a public figure.
- Images load from upload.wikimedia.org only (the content security policy allows only that outside host). Build the Commons thumbnail URL as https://upload.wikimedia.org/wikipedia/commons/thumb/{md5[0]}/{md5[0:2]}/{File_name}/{960 or 1280}px-{File_name} where md5 is of the underscored file name; never request a width larger than the original. A broken image hides itself.
- Videos are linked, never embedded.

Three social posts a day (Raj, November 22, 2026). Each one leads with an important news story: the headline and the three points are the news (what happened, with sourced facts). The money angle (prices, rates, what it means for markets or your wallet) goes only at the bottom, in `watch`, which prints as the "What to watch" box. Keep them high level and global, never a personal-finance tip feed. Each slot has its own colors and layout:
- morning = `social` (sunrise blue gradient). Kicker "Morning: the big story". The day's most important news story worldwide. The watch box also shows the first 3 `tape` items as a market strip.
- midday = `social_slots.midday` (light paper, amber). Kicker "Midday: business and deals". The biggest company, earnings, M&A, IPO, funding or trade story worldwide. Optional `stats` [{label, value, note}] prints one big number.
- evening = `social_slots.evening` (dark ink, globe). Kicker "Evening: the world and the economy". Central banks, geopolitics, macro data or trade; `watch` = what to watch tomorrow or this week (Asia and Europe opens, data, decisions).
Every slot needs `watch`. A slot may set `story_id` to pick which story page its caption links to; set it to "" when the slot's story is not one of the four stories (the caption then keeps "More at fiopoin.com"), because the automatic match can link the wrong story (Dec 25, 2026: the Nigeria LNG midday post linked the farm bill page). Visuals: give a slot a `chart` {title, items[2 to 6]{label, value (number), display}, source} whenever the story has comparable sourced numbers (index moves, prices over time, deal sizes, country figures); bars are colored by sign. Without a chart, the build draws a flat illustration picked by `icon` (oil, ship, chip, bank, bolt, drop, plane, factory, briefcase, coins, market, globe) or by keywords. Photos cannot be fetched at build time, so graphics use charts and drawn illustrations only; never trace or imitate logos, characters or real people.
Variety rules: the three posts cover three different stories; no slot repeats the topic it covered the day before; US pump gas prices may lead a post only if AAA's average moved more than 5% in a week, and at most once a week; sports and entertainment never lead a slot. Every number, including chart values, must appear in the sourced stories. The build writes `social/<date>.png`, `-midday.png`, `-evening.png`, tall 1080x1920 versions (`-story.png`, `-midday-story.png`, `-evening-story.png`), .txt captions and `social/today.json`, the posting manifest the scheduled social tasks read. Look at all six PNGs before pushing; the build prints "WARNING social overflow" if a card runs into the footer, so shorten the copy and rebuild.
Story ids "money" and "world" must exist (the nav links to them).

## Social formats and reach (Raj, Dec 7, 2026: "they look copy paste each day; try new ways and be creative")
What the numbers said on Dec 7 (FIOPO Intelligence, the oldest of the brand pages): LinkedIn averaged about 40 impressions a post and zero comments ever; Instagram has 14 followers and under one like a post. Posts led by a named company or a deal (Tesla and SpaceX, Sanofi and Insmed, Nvidia's CEO at the Senate) drew 3 to 4 times the impressions of the rest. Tanker attack posts drew almost none on LinkedIn. Every card used the same skeleton (kicker, headline, three bullets, watch), so the feed looked like one post repeated.
- Formats (tools/formats.py): the card's shape now changes with the story. Set "format" on social and on each social_slots entry, and fill that format's data from facts already sourced in the edition:
  - "number": one figure fills the card. Uses stat{value,label}; label is one plain sentence saying what the number is.
  - "versus": two values head to head with bars. "versus": {"title", "a": {"label","value","n"}, "b": {"label","value","n"}, "note"}; value is the text shown, n the plain number for the bar; note is one or two sentences of context.
  - "timeline": three or four dated steps. "timeline": [{"when","what"}], when short ("Dec 9", "Q1 2027", "2029"), what under 60 characters.
  - "question": a real question to the reader with two answers, built to get comments. "question": {"ask" (under 80 characters), "a", "b" (each under 45 characters, both fair, neither a strawman), "fact" (one sourced line)}. Never on deaths, injuries or attacks; politically neutral; no investment calls.
  - "quote": one short attributed line. "quote": {"text" (under 120 characters, exact words from the cited source), "who", "role"}. At most one per day.
  - "classic": the older layouts. Use it only when nothing else fits.
- The three slots of a day must use three different formats, and a slot should not repeat yesterday's format. If "format" is missing, the builder rotates among the formats whose data exists.
- Lead the social slots with companies, deals, prices and decisions people can act on. Use conflict news as the reason something moved, not as the hook.
- Captions, first line: the first 125 characters carry the number or the stake and who it hits; attribution goes in the second sentence. Example shape: "Brent hit $93.05 Monday after Iran said two tankers struck mines near Hormuz." not "Iran's Revolutionary Guards said...".
- When the slot's format is "question", the caption ends with the same question and "A or B?" so the comment prompt matches the card.
- Check the card with Read after every build: nothing clipped, numbers right, the format looks like itself.

## Card design system (Raj approved Dec 7, 2026)
Each site has its own look for the number, versus, timeline and question formats, in tools/cards/<brand>.py (shared helpers in tools/cards/common.py): FIOPO "The Board" (split flap departures board; amber morning, blue midday, green evening), Utica Midstream "The Drawing" (engineering drawing sheet, sheet 1, 2 or 3 of 3), Carbon Energy Nexus "The Element" (periodic table tile on a hexagon lattice), Water Capital Wire "The Waterline" (water fills the card). The three daily posts of a site share its system and change color by slot; never borrow another site's system. build.py tries the brand card first and falls back to tools/formats.py, then the classic layouts, only when the text does not fit. Keep question asks under 80 characters and answers under 45 so the brand card fits. On fiopoin, tools/formats.py and tools/cards/ were ported from uticamidstream-site on December 8, 2026; build.py applies formats to editions dated 2026-12-08 and later, so older cards do not change.

## Respect and neutrality (Raj, November 22, 2026; applies to every post, page and graphic)
- Purely informative. Report facts, figures and named sources; no opinion pieces, mockery, jokes at anyone's expense, insults or sensational framing.
- Never publish anything offensive or disrespectful toward any race, color, ethnicity, nationality or country, religion, gender, sexual orientation, age, disability, caste or culture. No stereotypes, slurs, caricatures of people or groups, or images of flags, religious symbols or national emblems used in a mocking way.
- Describe countries, governments, leaders and groups by name and by what they did or said, attributed to a source; never generalize about their people. Conflicts: report casualties and claims neutrally and attribute contested claims.
- Illustrations show objects, places and data (ships, chips, buildings, charts), never caricatures of people.
- If a story cannot be told respectfully and factually, leave it out.

## Site settings, analytics and privacy
- `site.json` holds `ga_id` (Google Analytics 4 measurement ID), `google_site_verification` and `bing_site_verification`. When `ga_id` is set, the build adds the GA tag (via `assets/ga.js`, since the content security policy blocks inline scripts), widens the CSP for Google Analytics only, and switches `privacy.html` to its analytics wording. Never add other third-party scripts.
- `privacy.html` is generated by build.py and linked from every footer.

## Search and AI discovery
- The page description, social previews and `llms.txt` use the first paragraph of `social.caption`, so make that paragraph a factual, specific summary of the edition (under 300 characters works best).
- Keep the hero headline under 110 characters (the NewsArticle limit).

## Editorial rules
- Every fact is sourced, dated and linked. Never invent numbers. If a figure cannot be confirmed, leave it out.
- Odds and outlooks are FIOPO judgment and must be labeled in `could.note` ("FIOPO read. Judgment, not fact."). Market odds are labeled as market odds.
- No em dashes or en dashes used as punctuation. Plain, direct, human prose. No hype.
- Stay politically neutral: report positions and facts, no endorsements.
- Every story ends with concrete "what it means for you" actions. General information only, never personalized investment advice.
- Social headline under 60 characters; points under 40 characters each; caption under 600 characters with 4 to 6 hashtags. The same limits apply to each social_slots entry.

## Publishing
Commit as user "fiopoin" and push to main. GitHub Pages deploys within about a minute.

## Verify the live site after every update (mandatory)
In the cloud sandbox the shell and Playwright cannot reach fiopoin.com (proxy 403), WebFetch refuses URLs with a cache-busting query, and WebFetch cannot read PNGs. So verify this way:
1. Deploy: about 90 seconds after pushing, call the GitHub MCP `actions_list` (method `list_workflow_runs`, owner fiopoin, repo fiopoin-site). The newest "pages build and deployment" run must match the pushed SHA with conclusion "success". Retry every 60 seconds if still running.
2. Page: WebFetch exactly `https://fiopoin.com` (no query string) and confirm today's hero headline and date line, the FIOPO Intelligence header and the footer ("FIOPO Intelligence. Intelligence for prosperity."). If it still shows yesterday, wait 60 seconds and retry.
3. Images: WebFetch `https://fiopoin.com/social/today.json` and confirm today's date and the morning, midday and evening slots. The PNGs themselves are covered by the successful deploy of the commit that contains them.
4. Layout: check desktop and mobile renders of the local `index.html` with Playwright before pushing (the chain animates in on scroll, so a faded last step in a screenshot is expected).
Backup for 2 and 3 (Dec 23, 2026: WebFetch refused fiopoin.com with PROVENANCE_REQUIRED in an unattended run): use the Firecrawl firecrawl_scrape tool with maxAge 0 on the same URLs (rawHtml format for today.json) and check the same strings.
5. Only report the update as done after 1 to 3 pass. If one fails, fix it, republish and check again.

## Brand
- Primary identity at the top of every page and social graphic: FIOPO Intelligence only (no tagline at the top). Header lockup = `brand/fiopo-white.svg` + "Intelligence" (Inter SemiBold, ripple underline). The tagline "Intelligence for prosperity" appears only in the page title and footer.
- "fiopoin" means FIOPO Intelligence (FIOPO + IN). The fiopoin wordmark (`brand/fiopoin-logo-white.svg`, `brand/fiopoin-logo-navy.svg`) is the secondary mark: footer, signup section, bottom corner of social graphics, favicon (`brand/fiopoin-icon.svg`). Always keep the full name FIOPO Intelligence in titles and metadata.
- Brand colors: navy #1B2A4A, amber #E9A23B (happened), blue #0091D2 (happening), green #8CC63F (next / what it means for you).

## Search engines (Raj, Nov 19, 2026)
- After every published edition is verified live, notify search engines with IndexNow: WebFetch https://api.indexnow.org/indexnow?url=https://fiopoin.com/&key=3babc945b5366a7ff2e53db9c4674569 and then the same with url=https://fiopoin.com/archive/<date>.html. The key file `3babc945b5366a7ff2e53db9c4674569.txt` at the site root must stay in place (do not delete or rename it; its value is site.json indexnow_key). A 200 or 202 reply means accepted; a failure here never blocks publishing.
- Google Search Console and Bing Webmaster Tools verification codes go in site.json (google_site_verification, bing_site_verification); the template prints them.
- The homepage title leads with the brand name; archive pages lead with the headline. Footers link the sister sites (FIOPO Intelligence, Carbon Energy Nexus, Utica Midstream, Water Capital Wire at watercapitalwire.com).


- `about.html` is generated by build.py: the brand name explanation, the sister publication and a not-affiliated note. Page titles always include "fiopoin" so brand searches match. Organization schema carries alternateName. Never name the owner or FIOPO LLC anywhere on the site.

## Story permalinks and news sitemap (Raj, Nov 29, 2026)
- build.py calls tools/permalinks.py, which writes one page per story at news/<date>/<slug>.html (the lead and every brief; on fiopoin the four stories), with NewsArticle and BreadcrumbList schema, a news desk byline, sources, links to the rest of the edition and contextual links to the sister publications. Headlines on the edition pages link to these pages. Never hand edit news/; never rename a published slug (slugs come from the date and headline, so do not edit a headline after the edition is published).
- The build also writes news-sitemap.xml (Google News format, last two days) and adds every story URL to sitemap.xml; robots.txt lists both sitemaps.
- IndexNow after each verified publish: besides the homepage and archive URL, WebFetch https://api.indexnow.org/indexnow?url=<story URL>&key=3babc945b5366a7ff2e53db9c4674569 for each of today's news/<date>/*.html pages on https://fiopoin.com/.

## IndexNow and visit counting (Raj, Dec 7, 2026)
- IndexNow now runs from GitHub Actions (.github/workflows/indexnow.yml): after every push to main it waits for the Pages deploy, then POSTs every new or changed .html page to api.indexnow.org with this site's key (site.json indexnow_key). WebFetch calls to api.indexnow.org fail from the agent (client error), so they never reached the engines; do not rely on them. Check the run under the repo's Actions tab if needed. A manual run (workflow_dispatch) submits the whole sitemap.
- Google ignores IndexNow. Google learns pages from sitemap.xml, news-sitemap.xml and links, and indexing requests in Search Console (about 10 a day per account), which the daily traffic report task makes.

## Deep story pages (Raj, Dec 7, 2026)
Google leaves short pages that summarize other outlets unindexed. So the story pages carry original analysis that exists nowhere else, printed only on news/<date>/<slug>.html, never on the front page.
- Which stories: all four stories (stories[]), 250 to 400 words each. Add it to the story object in the content JSON as "deep": {"sections": [{"title", "paras": []}], "sources": [{"name", "url"}]}. Other stories may have one when there is material.
- Length and shape: 300 to 500 words (fiopoin stories 250 to 400) across three or four sections with these titles in this order, skipping one only when there is nothing solid to say: "How we got here" (the decisions, prices or events that led here, with dates), "The numbers in context" (today's figure against last year, the prior period, peers or the market size, each comparison sourced), "Who is exposed" (named companies, regions, buyers, ratepayers or investors and how), "What comes next" (dated catalysts: votes, filings, earnings, start ups, deadlines).
- It is analysis written by the desk, not a longer paraphrase of the main article: bring in at least two sources beyond the story's own (filings, agency data, company releases, earlier reporting) and list them in deep.sources. Every number and claim is sourced and dated; never invent, estimate or round up a figure; if a comparison cannot be sourced, leave it out. Paraphrase; at most one short quote per source. No em or en dashes. Plain, declarative, human prose; no filler, no "in conclusion", no hype. Politically neutral; general information, not investment advice.
- Check one story page with Read or Playwright after the build: the sections print under the story, the sources list merges both sets, nothing is cut off.


## Search engines and AI crawlers (Raj, Dec 8, 2026)
- robots.txt (built by build.py) names and welcomes Google (and Google-Extended for Gemini), Bing (which also feeds DuckDuckGo, Yahoo and Copilot), DuckDuckGo, Apple, Yandex, Seznam, Naver, Petal, OpenAI (GPTBot, OAI-SearchBot, ChatGPT-User), Anthropic (ClaudeBot, Claude-SearchBot, Claude-User), Perplexity, Meta, Amazon, Mistral, You.com, Common Crawl, Cohere and ByteDance, plus a catch-all for any other crawler (xAI names no crawler for Grok, so the catch-all covers it). Never block or remove any of them. llms.txt is the guide for AI assistants.
- fiopoin-site runs .github/workflows/crawler-access.yml every morning (13:17 UTC): it fetches all five sites as each of these crawlers and fails if any is blocked or gets an error. The daily indexing monitor reads its result.

## Raj's personal LinkedIn: one post a day (Raj, Dec 9, 2026)
On Dec 9 two sessions each published a post to Raj's personal LinkedIn 4 minutes apart because both had a 7:25 AM scheduled publish. Any session that schedules or publishes a post on Raj's personal LinkedIn (or his Ghimire Wall daily Note) must follow social/linkedin/PUBLISHING.md: check the account's scheduled tasks for another publish on that date before scheduling one, and run `python3 tools/linkedin_guard.py claim DATE SESSION "first line"` (must print OK) right before publishing and `done DATE URN` right after. Never publish when the guard exits 3. Every post tags @Produced Water Society and leaves room for 7 to 10 person tags of the key people involved (see the content rules in social/linkedin/PUBLISHING.md).

## Every scheduled task: plan ahead and have a backup (Raj, Dec 9, 2026)
Raj: "think forward what else could happen and plan ahead. have the task ready if it hits a wall and have a backup plan to complete the task. make that part of every task, each time." For any scheduled or recurring task working in this repo: check prerequisites before the work is due (browsers reachable and signed in to the right accounts, connectors working, files deployed, no other task doing the same job), report anything Raj must fix while there is still time, and when a step hits a wall use the backup (other browser or route, scheduled retries, then hand Raj exactly what he needs to finish it himself). Never let the same failure repeat silently the next day. The LinkedIn series has its own list in social/linkedin/RUNBOOK.md.

## LinkedIn tags on brand pages (Raj, Dec 11, 2026)
Raj: "tag them by default. and related industry or companies, key people with lots of followers". Applies to every LinkedIn post on the FIOPO Intelligence page, including Reads and Watches (picks) posts.
- Tag by default, up to 8 in all: the companies and institutions in the story; for picks, the publisher or studio, the streaming service, the festival or prize body that honored the work, and the organization each author, director or featured person leads or works for; related industry bodies or companies only when the caption names them or they are directly part of the story.
- People: tag the key people named in the post (authors, directors, CEOs or leaders of the companies in the story), favoring those with large followings. Never tag people or influencers who are not in the story; untargeted tags read as spam, notify strangers and cut reach.
- The LinkedIn API cannot look up a person by name. Use person URNs from social/linkedin/people.json (format @[Name](urn:li:person:ID)); for named people not in it, list them in the run report so Raj can tag them in the editor, and after he does, add their URNs from the post commentary to people.json.
- Check current titles before writing who someone works for (Dec 11, 2026: a picks post called Ryan Roslansky LinkedIn's CEO; he left that role in April 2026). Verify each organization page with the vanityName lookup; never guess an id. Skip a tag that would read as pointed, such as a company in a story about deaths.
- Edit an existing post through the browser editor when possible. Dec 11, 2026: an API commentary update kept person mentions in the returned text; confirm on the live post when you can.

## Golden Rule of FIOPOIN (Raj, Dec 9, 2026)
Every task or session working in this repo follows GOLDEN-RULE.md at the repo root: read the Lessons log first, preflight every dependency, never stop at a wall (backups, retries, then hand Raj the finished output), and log each wall with its root cause and a permanent fix.

## Spacing in every social post (Raj, Dec 10, 2026)
Raj: "while posting on social media, let's make sure there is spacing between paragraph, after questions, etc." and, of his own edit, "so it looks natural". Applies to every caption, post, article note and comment on every platform.
- Put a blank line between every paragraph, after every question, before and after any list, after a line that introduces a list or question, and before the link line and the hashtags.
- Keep paragraphs to one or two sentences. Never run two different thoughts together in one block.
- List items and answer choices (1. 2. 3. or A: and B:) each get their own line, on consecutive lines. "A or B?" is its own paragraph.
- Posting tasks keep these blank lines exactly as written in social/today.json; after posting, read the post back and confirm they survived.
- build.py prints "WARNING spacing" when a caption breaks this. Fix the caption and rebuild before pushing.
