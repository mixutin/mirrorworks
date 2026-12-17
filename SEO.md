# How people find Mirrorworks

How the site is set up for search engines and AI answer engines (ChatGPT,
Perplexity, Claude, Google AI Overviews, Copilot), and what still has to be
done by hand. Researched December 2026.

## What the research says

1. **AI answers are built on search.** ChatGPT search uses OpenAI's own index
   plus Bing; Google's AI Overviews and AI Mode use Google's index; Perplexity
   searches live on almost every question. Google states that nothing beyond
   normal SEO is needed to appear in its AI features: the page has to be
   indexed and eligible for a snippet. Being findable in Google **and Bing** is
   the foundation.
2. **AI crawlers don't run JavaScript.** GPTBot, OAI-SearchBot, ClaudeBot and
   PerplexityBot read the raw HTML. Content added by JavaScript is invisible to
   them. That's why `scripts/build.py` writes the app list into the HTML.
3. **AI engines mostly cite other sites, not yours.** Reddit, YouTube, GitHub,
   review and "best X" or "alternative to X" pages are cited far more often
   than product sites. Mentions on those sites matter more than anything on
   this page.
4. **Clear, quotable text gets quoted.** A one-sentence definition near the
   top, question-shaped headings with short direct answers, a visible date and
   consistent wording everywhere help a model lift a clean answer.
5. **Myths.** `llms.txt` is not used by Google and no major AI provider has
   confirmed using it as a ranking or citation signal (it's included because it
   costs nothing). FAQ rich results were removed from Google in May 2026, so
   there is no FAQ schema. Keyword stuffing and word counts don't help.

## Done on the site

- Unique `<title>` and meta description containing what Mirrorworks is.
- One `h1`, logical heading order, descriptive link text, `lang="en"`.
- Self-referencing canonical URL, `robots` meta allowing indexing and large
  image previews, no `nosnippet` (which would block AI features).
- Open Graph / Twitter card tags with a 1200×630 share image.
- JSON-LD: `Organization` + `WebSite`, plus an `ItemList` of
  `SoftwareApplication` entries generated from `apps.json` once apps exist.
  All of it matches what is visible on the page.
- Static HTML for all content (works for crawlers with no JavaScript).
- The same one-line description everywhere (site, README, `llms.txt`,
  structured data): *"Mirrorworks is an independent Nordic studio building
  native macOS apps from scratch."* Keep using exactly this wording on every
  profile and listing so engines see one consistent entity.
- Question headings with short answers (the Questions section).
- `sitemap.xml`, `llms.txt` and `apps.json` regenerated on every change.
- Fast: one HTML file, system fonts, no external requests, no cookies.
- Custom 404 page with `noindex`.

## To do by hand (in order)

1. **Turn on GitHub Pages:** repo Settings, Pages, Source "Deploy from a
   branch", branch `main`, folder `/ (root)`.
2. **Repo description and topics** (repo home page, the gear next to
   "About"): paste the one-line description, set the website to
   https://mixutin.github.io/mirrorworks/, add topics such as `macos`,
   `mac-app`, `swift`, `swiftui`, `open-source`, `native-app`. Give every app
   repo a description, a link back to the site and the same topics.
3. **Google Search Console:** add the URL-prefix property
   `https://mixutin.github.io/mirrorworks/` (verify with the HTML tag
   method), submit `sitemap.xml`, request indexing of the home page.
4. **Bing Webmaster Tools:** import from Search Console and submit the
   sitemap. This also feeds ChatGPT search, Copilot and DuckDuckGo.
5. **A custom domain** (e.g. `mirrorworks.app` if it's free) is worth it
   before launch: the site can then have its own `robots.txt`, and the brand
   owns its address. On `mixutin.github.io/mirrorworks/` the robots file
   belongs to the `mixutin.github.io` repository, which is fine as long as
   that repo doesn't block crawlers.
6. **When the first app ships, get listed where AI looks:**
   - **AlternativeTo:** list each app as an alternative to the app it mirrors.
     These "alternative to X" pages are exactly what people and AI engines
     look at.
   - **GitHub:** a good README with screenshots, releases with notes, and
     submissions to curated lists such as *awesome-macOS* and
     *open-source-mac-os-apps*.
   - **Reddit** (r/macapps, r/MacOS, r/opensource): post as the developer,
     honestly, once per release. No fake accounts or bought upvotes: it gets
     detected and removed, and it hurts trust.
   - **Product Hunt** and **Hacker News "Show HN"** on launch day.
   - A short **YouTube** demo per app with the app name in the title.
7. **Measure monthly:** ask ChatGPT, Perplexity, Gemini and Claude in a fresh
   chat questions such as "open source alternative to [app] for Mac" and "what
   is Mirrorworks". Write down whether Mirrorworks appears and which sources
   are cited. Those sources show where to get mentioned next. Expect weeks
   of lag.

## Sources

- Google Search Central, AI features and your website: https://developers.google.com/search/docs/appearance/ai-features
- Vercel, The rise of the AI crawler (JavaScript rendering): https://vercel.com/blog/the-rise-of-the-ai-crawler
- Search Engine Journal, AI crawler user agents list: https://www.searchenginejournal.com/ai-crawler-user-agents-list/
- Search Engine Land, FAQ rich results removed: https://searchengineland.com/google-to-no-longer-support-faq-rich-results-476957
- Overview guides (vendor blogs, figures unverified): https://www.layer3labs.io/guides/ai-search-optimization and https://www.tooljunction.io/guides/get-cited-by-chatgpt-perplexity
