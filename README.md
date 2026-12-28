# Compare search API providers for AI agents (2026): 10 APIs side by side

**Short answer:** ten web search APIs are commonly wired into AI agents: Brave Search API, Exa, Firecrawl, Jina (s.jina.ai), Parallel, Perplexity Search API, SerpApi, Tavily, TinySearch (TinyFish) and You.com. The difference that matters most for an agent is page content. Exa, Firecrawl, Jina, Tavily and You.com can return page text with each result; TinySearch can too, with its optional `fetch` parameter (off by default); Parallel and Perplexity return excerpts; Brave and SerpApi return snippets. After that, compare news and research filters, date and domain filters, SDKs and MCP servers, which the matrix below lists with a source link per cell.

A factual, sourced comparison of the web search APIs that developers wire into AI agents. One row per API. Every cell links to the vendor's own public documentation that it was taken from.

**What this is not:** a ranking, a benchmark or a buying guide. There is no "best" column, no scores and no pricing. Rows are in alphabetical order.

**Disclosure:** this repository is maintained by Keith Zhai, who works at TinyFish, maker of TinySearch, a web search API built for agents (one of the rows). To keep it fair, every cell must cite the vendor's own docs, and vendors are invited to correct their own row (see [CONTRIBUTING.md](CONTRIBUTING.md)).

Last checked: **2026-12-16** (per-row dates in [`data/apis.json`](data/apis.json)). Page last updated Dec 22, 2026.

## Columns

- **Endpoint**: the main search endpoint and HTTP method.
- **Auth**: how the API key is sent.
- **Result fields**: fields returned for each result by the search endpoint.
- **Page content**: whether the search call itself can return page text beyond a snippet, and how.
- **News / research**: built-in options to search news, academic papers or other verticals.
- **Date filters**: request parameters that limit results by date.
- **Domain filters**: parameters that include or exclude sites.
- **Official SDKs**: client libraries the vendor lists in its docs.
- **MCP server**: an MCP server the vendor publishes for its search API.

"None found" or "None listed" means the docs pages linked in that cell did not show it, not that the feature cannot exist. Corrections welcome.

## Matrix

<!-- table:start -->
| API | Endpoint | Auth | Result fields | Page content | News / research | Date filters | Domain filters | Official SDKs | MCP server | Docs |
|---|---|---|---|---|---|---|---|---|---|---|
| **Brave Search API** | GET or POST https://api.search.brave.com/res/v1/web/search [src](https://api-dashboard.search.brave.com/app/documentation/web-search/query) | `X-Subscription-Token` header [src](https://api-dashboard.search.brave.com/app/documentation/web-search/query) | `title`, `url`, `description`, `extra_snippets` [src](https://api-dashboard.search.brave.com/app/documentation/web-search/query) | No full page; `extra_snippets` adds extra excerpts [src](https://api-dashboard.search.brave.com/app/documentation/web-search/query) | News: separate endpoint `/res/v1/news/search` [src](https://api-dashboard.search.brave.com/app/documentation/news-search/query) | `freshness`: `pd`, `pw`, `pm`, `py`, or `YYYY-MM-DDtoYYYY-MM-DD` [src](https://api-dashboard.search.brave.com/app/documentation/web-search/query) | `site:` in the query; Goggles (`goggles`) [src](https://api-dashboard.search.brave.com/app/documentation/web-search/query) | None listed on the API docs pages checked [src](https://api-dashboard.search.brave.com/app/documentation/news-search/query) | `@brave/brave-search-mcp-server` (github.com/brave/brave-search-mcp-server) [src](https://www.npmjs.com/package/@brave/brave-search-mcp-server) | https://api-dashboard.search.brave.com/app/documentation/web-search |
| **Exa** | POST https://api.exa.ai/search [src](https://exa.ai/docs/reference/search) | `x-api-key` header or `Authorization: Bearer` [src](https://exa.ai/docs/reference/search) | `title`, `url`, `publishedDate`, `author`, `id`, `image`, `favicon`, plus `text` / `highlights` / `summary` when requested [src](https://exa.ai/docs/reference/search) | Yes: `contents.text`, `contents.highlights`, `contents.summary` [src](https://exa.ai/docs/reference/search) | `category` (marked legacy): `news`, `publication`, `company`, `personal site`, `financial report`, `people` [src](https://exa.ai/docs/reference/search) | `startPublishedDate`, `endPublishedDate` (ISO 8601) [src](https://exa.ai/docs/reference/search) | `includeDomains`, `excludeDomains` [src](https://exa.ai/docs/reference/search) | Python `exa-py`, JS/TS `exa-js` [src](https://exa.ai/docs/llms.txt) | Hosted: https://mcp.exa.ai/mcp [src](https://exa.ai/docs/llms.txt) | https://exa.ai/docs |
| **Firecrawl** | POST https://api.firecrawl.dev/v2/search [src](https://docs.firecrawl.dev/api-reference/endpoint/search) | `Authorization: Bearer` header [src](https://docs.firecrawl.dev/authentication.md) | `title`, `description`, `url`; news items add `snippet`, `date`; scrape fields (e.g. `markdown`) when requested [src](https://docs.firecrawl.dev/api-reference/endpoint/search) | Yes: `scrapeOptions.formats` (e.g. markdown, html, summary) [src](https://docs.firecrawl.dev/api-reference/endpoint/search) | `sources`: `web`, `news`, `images`, `papers`, `alexandria`; `categories`: `research`, `pdf`, `developer`, `gov` [src](https://docs.firecrawl.dev/api-reference/endpoint/search) | `tbs` (`qdr:h/d/w/m/y`, custom `cdr` range, `sbd:1`) or structured `date` range [src](https://docs.firecrawl.dev/api-reference/endpoint/search) | `includeDomains`, `excludeDomains` [src](https://docs.firecrawl.dev/api-reference/endpoint/search) | Python, Node, Go, Java, Ruby, Rust, .NET, PHP, Elixir [src](https://docs.firecrawl.dev/_llms/en/v2.txt) | Hosted: https://mcp.firecrawl.dev/v2/mcp [src](https://docs.firecrawl.dev/authentication.md) | https://docs.firecrawl.dev |
| **Jina (Search, s.jina.ai)** | GET https://s.jina.ai/{q} (POST also listed) [src](https://docs.jina.ai/api.md) | `Authorization: Bearer` header (required for Search) [src](https://docs.jina.ai/openapi.json) | URL, title, content, timestamp (when available) [src](https://jina.ai/reader) | Yes by default; `X-Respond-With: no-content` turns it off [src](https://docs.jina.ai/api.md) | `type`: `web`, `images`, `news` [src](https://docs.jina.ai/api.md) | None found in the Search API docs checked [src](https://docs.jina.ai/api.md) | `site` param or `X-Site` header [src](https://docs.jina.ai/api.md) | None listed in the API docs checked [src](https://docs.jina.ai/api.md) | Hosted: https://mcp.jina.ai/v1 (`search_web`, `search_arxiv`, `read_url`, others) [src](https://github.com/jina-ai/MCP) | https://docs.jina.ai |
| **Parallel (Search API)** | POST https://api.parallel.ai/v1/search [src](https://docs.parallel.ai/api-reference/search/search) | `x-api-key` header [src](https://docs.parallel.ai/api-reference/search/search) | `url`, `title`, `publish_date`, `excerpts` [src](https://docs.parallel.ai/api-reference/search/search) | Excerpts (markdown) by default; size set by `max_chars_total` [src](https://docs.parallel.ai/api-reference/search/search) | No news or paper filter on this endpoint [src](https://docs.parallel.ai/api-reference/search/search) | `advanced_settings.source_policy.after_date` (YYYY-MM-DD) [src](https://docs.parallel.ai/api-reference/search/search) | `source_policy.include_domains`, `exclude_domains` [src](https://docs.parallel.ai/api-reference/search/search) | Python and TypeScript, both `parallel-web` [src](https://docs.parallel.ai/llms.txt) | Hosted: https://mcp.parallel.ai/mcp (`web_search`, `web_fetch`, others) [src](https://docs.parallel.ai/search/search-mcp.md) | https://docs.parallel.ai |
| **Perplexity (Search API)** | POST https://api.perplexity.ai/search [src](https://docs.perplexity.ai/api-reference/search-post.md) | `Authorization: Bearer` header [src](https://docs.perplexity.ai/api-reference/search-post.md) | `title`, `url`, `snippet`, `date`, `last_updated` [src](https://docs.perplexity.ai/api-reference/search-post.md) | Extracted page text in `snippet` (not the full page), length set by `max_tokens_per_page` [src](https://docs.perplexity.ai/api-reference/search-post.md) | No news or paper filter; `search_type`: `web`, `fast`, `people` [src](https://docs.perplexity.ai/api-reference/search-post.md) | `search_recency_filter`; `search_after_date_filter`, `search_before_date_filter`; `last_updated_after_filter`, `last_updated_before_filter` (MM/DD/YYYY); `snapshot_as_of` [src](https://docs.perplexity.ai/api-reference/search-post.md) | `search_domain_filter` (up to 200; `-` prefix excludes) [src](https://docs.perplexity.ai/api-reference/search-post.md) | Python `perplexityai`, TS `@perplexity-ai/perplexity_ai` [src](https://docs.perplexity.ai/docs/sdk/overview.md) | Hosted: https://api.perplexity.ai/mcp; local `@perplexity-ai/mcp-server` [src](https://docs.perplexity.ai/docs/getting-started/integrations/mcp-server.md) | https://docs.perplexity.ai |
| **SerpApi (Google Search API)** | https://serpapi.com/search?engine=google [src](https://serpapi.com/search-api) | `api_key` query parameter [src](https://serpapi.com/search-api) | `organic_results`: `position`, `title`, `link`, `displayed_link`, `snippet`, `date`, `sitelinks`, others [src](https://serpapi.com/search-api) | No full page; snippets (also `output=md` of the results page) [src](https://serpapi.com/search-api) | News: `tbm=nws`; other Google verticals via separate engines [src](https://serpapi.com/search-api) | `tbs` (Google advanced search parameters, including dates) [src](https://serpapi.com/search-api) | `site:` in the query (not with `tbm=nws`) [src](https://serpapi.com/search-api) | Python, JavaScript, Ruby, Go, PHP, Java, Rust, .NET, Swift, C++ [src](https://serpapi.com/integrations.md) | github.com/serpapi/serpapi-mcp [src](https://serpapi.com/integrations.md) | https://serpapi.com/search-api |
| **Tavily** | POST https://api.tavily.com/search [src](https://docs.tavily.com/documentation/api-reference/endpoint/search) | `Authorization: Bearer` header [src](https://docs.tavily.com/documentation/api-reference/endpoint/search) | `title`, `url`, `content`, `score`; `raw_content`, `published_date`, `favicon` when requested [src](https://docs.tavily.com/documentation/api-reference/endpoint/search) | Yes: `include_raw_content` (`markdown` or `text`) [src](https://docs.tavily.com/documentation/api-reference/endpoint/search) | `topic`: `general`, `news`, `finance` [src](https://docs.tavily.com/documentation/api-reference/endpoint/search) | `time_range` (day/week/month/year); `start_date`, `end_date` (YYYY-MM-DD) [src](https://docs.tavily.com/documentation/api-reference/endpoint/search) | `include_domains`, `exclude_domains` [src](https://docs.tavily.com/documentation/api-reference/endpoint/search) | Python `tavily-python`, JS `@tavily/core` [src](https://docs.tavily.com/llms.txt) | Hosted: https://mcp.tavily.com/mcp/ [src](https://docs.tavily.com/llms.txt) | https://docs.tavily.com |
| **TinySearch (TinyFish)** | GET https://api.search.tinyfish.ai [src](https://docs.tinyfish.ai/tinysearch/api/search.md) | `X-API-Key` header [src](https://docs.tinyfish.ai/tinysearch/api/search.md) | `position`, `site_name`, `title`, `snippet`, `url`, `date`; news adds `publisher`; papers add `authors`, `venue`, `year`, `cited_by_count`, `pdf_url` [src](https://docs.tinyfish.ai/tinysearch/api/search.md) | Optional: the `fetch` parameter (JSON config, off by default) adds `fetch` page content to each result; a separate fetch endpoint (POST https://api.fetch.tinyfish.ai) also exists [src](https://docs.tinyfish.ai/tinysearch/how-to/search-with-content) | `domain_type`: `web`, `news`, `research_paper` [src](https://docs.tinyfish.ai/tinysearch/api/search.md) | `recency_minutes`; `after_date`, `before_date` (YYYY-MM-DD); `pub_year_min`, `pub_year_max` for papers [src](https://docs.tinyfish.ai/tinysearch/api/search.md) | `include_domains`, `exclude_domains` [src](https://docs.tinyfish.ai/tinysearch/api/search.md) | Python `tinyfish`, TS `@tiny-fish/sdk` [src](https://docs.tinyfish.ai/tinysearch/api/search.md) | Hosted: https://agent.tinyfish.ai/mcp (OAuth) [src](https://docs.tinyfish.ai/mcp-integration/index.md) | https://docs.tinyfish.ai |
| **You.com (Search API)** | POST https://ydc-index.io/v1/search [src](https://you.com/docs/api-reference/search/v1-search) | `X-API-Key` header [src](https://you.com/docs/api-reference/search/v1-search) | `url`, `title`, `description`, `page_age`, `thumbnail_url`, `favicon_url`, `contents.highlights` [src](https://you.com/docs/api-reference/search/v1-search) | Yes: `extraction.extraction_mode` `highlights` (default) or `full_page` [src](https://you.com/docs/api-reference/search/v1-search) | No news or paper filter on this endpoint; `knowledge` object for licensed sources [src](https://you.com/docs/api-reference/search/v1-search) | `freshness`: `day`, `week`, `month`, `year`, or `YYYY-MM-DDtoYYYY-MM-DD` [src](https://you.com/docs/api-reference/search/v1-search) | `include_domains` or `exclude_domains` (not both); `boost_domains` (with `exclude_domains`, not `include_domains`) [src](https://you.com/docs/api-reference/search/v1-search) | Python `youdotcom` (TS `@youdotcom-oss/sdk` marked deprecated) [src](https://you.com/docs/sdks/python-sdk) | Hosted: https://api.you.com/mcp; package `@youdotcom-oss/mcp` [src](https://you.com/docs/integrations-overview.md) | https://you.com/docs |
<!-- table:end -->

## Data

The table is generated from [`data/apis.json`](data/apis.json): one object per API, each cell with a `value` and a `source` URL. To change a cell, edit the JSON and run:

```bash
python3 scripts/render.py
```

## The providers, one by one

Alphabetical. Each section summarizes that provider's row in the matrix; the matrix cells carry the source links.

### [Brave Search API](https://api-dashboard.search.brave.com/app/documentation/web-search)

- `title`, `url`, `description` and `extra_snippets`; no full page in the search call.
- News on a separate endpoint; `freshness` for dates; `site:` and Goggles for domains.
- MCP: `@brave/brave-search-mcp-server`.

### [Exa](https://exa.ai/docs)

- Page text, highlights or a summary per result through `contents`.
- `category` covers news, company, people, financial reports and more, but is marked legacy: the docs say to describe the kind of page in the query. Published-date and domain filters.
- SDKs: `exa-py`, `exa-js`. Hosted MCP: mcp.exa.ai/mcp.

### [Firecrawl](https://docs.firecrawl.dev)

- Search plus scraping: `scrapeOptions.formats` returns Markdown, HTML or a summary per result.
- `sources` include web, news, images and papers; `tbs` or a `date` range; include and exclude domains.
- SDKs in nine languages. Hosted MCP: mcp.firecrawl.dev/v2/mcp.

### [Jina (s.jina.ai)](https://docs.jina.ai)

- Returns page content by default; `X-Respond-With: no-content` turns it off.
- `type`: web, images, news; `site` for domains; no date filter found in the docs checked.
- Hosted MCP: mcp.jina.ai/v1.

### [Parallel (Search API)](https://docs.parallel.ai)

- Markdown excerpts per result, sized by `max_chars_total`.
- `after_date`, include and exclude domains; no news or paper filter on this endpoint.
- SDKs: `parallel-web` (Python, TypeScript). Hosted MCP: mcp.parallel.ai/mcp.

### [Perplexity (Search API)](https://docs.perplexity.ai)

- Extracted page text in `snippet`, length set by `max_tokens_per_page`.
- Date options: recency, published and last-updated ranges, `snapshot_as_of`; up to 200 domains in `search_domain_filter`.
- SDKs: Python and TypeScript. Hosted MCP: api.perplexity.ai/mcp.

### [SerpApi (Google Search API)](https://serpapi.com/search-api)

- Google's results page as JSON: organic results with snippets, plus sitelinks and other blocks; no full page.
- News via `tbm=nws`, other verticals via separate engines; dates via `tbs`; `site:` for domains.
- SDKs in ten languages. MCP: github.com/serpapi/serpapi-mcp.

### [Tavily](https://docs.tavily.com)

- Page text with `include_raw_content` (Markdown or text).
- `topic`: general, news, finance; `time_range` or a date window; include and exclude domains.
- SDKs: `tavily-python`, `@tavily/core`. Hosted MCP: mcp.tavily.com/mcp.

### [TinySearch (TinyFish)](https://docs.tinyfish.ai)

- Snippet per result by default; the optional `fetch` parameter (off by default) adds page content; a separate fetch endpoint also exists.
- `domain_type`: web, news (adds `publisher`), research papers (adds authors, venue, year, citations); `recency_minutes` or a date window; include and exclude domains.
- SDKs: `tinyfish`, `@tiny-fish/sdk`. Hosted MCP: agent.tinyfish.ai/mcp.

### [You.com (Search API)](https://you.com/docs)

- Highlights by default, or the full page with `extraction_mode: full_page`.
- `freshness`; include or exclude domains (not both), plus boost domains (not with include); no news or paper filter on this endpoint.
- SDK: `youdotcom` (Python). Hosted MCP: api.you.com/mcp.

## FAQ

**Which search APIs return page text in the search call?** Exa, Firecrawl, Jina, Tavily and You.com; TinySearch with its optional `fetch` parameter. Parallel and Perplexity return excerpts; Brave and SerpApi return snippets.

**Which have a news mode?** Brave (separate endpoint), Exa (`category`, marked legacy), Firecrawl (`sources`), Jina (`type`), SerpApi (`tbm=nws`), Tavily (`topic`) and TinySearch (`domain_type`). The matrix lists none for Parallel, Perplexity or You.com's search endpoint.

**Which have a hosted MCP server?** Exa, Firecrawl, Jina, Parallel, Perplexity, Tavily, TinySearch and You.com. Brave and SerpApi publish servers you run yourself.

**Is this a ranking?** No. For outcome tests, see the independent benchmarks below, and run your own queries.

## Independent benchmarks

- [ScrapingBench](https://www.scrapingbench.com/search) ([opencoredev/scraping-bench](https://github.com/opencoredev/scraping-bench)), v2 run of Oct 19, 2026. **Search track** (30 tasks, answers script-checked against official sources): Linkup 28/30; Firecrawl and TinyFish 26/30; Context.dev 25/30; String 23/30; You.com and Browserbase 21/30. The page marks the gaps between Linkup and the 26/30 group as possibly chance. **Scrape track** ([results](https://www.scrapingbench.com/scrape), 40 tasks): TinyFish 31/40, 7th of 10, behind Context.dev 38/40 and Firecrawl 32/40, among others; in the newer v3.1 scrape run (Nov 25, 2026, different tasks) TinyFish scored 47%, 4th of 6. Exa, Tavily, Brave, Parallel and SerpApi were not in these runs. Checked Dec 22, 2026.
- [search-api-hillclimb](https://github.com/Chinteyley/search-api-hillclimb), Nov 8, 2026: ten providers, the weakest dropped each round. TinyFish scored 55/60 and dropped out after the qualifier (24 questions). In the coding round (36 questions) TinyFish 34/36, same as Tavily and Firecrawl; Exa, Parallel, Context.dev and You.com 36/36. Checked Dec 22, 2026.

## In production: one team's numbers

- [FinAgent](https://github.com/pradyumna-001/FinAgent), a Brazilian-market news agent, made TinySearch its primary search in [PR #210](https://github.com/pradyumna-001/FinAgent/pull/210). In [issue #200](https://github.com/pradyumna-001/FinAgent/issues/200) the author reports, for top 10 results on six Brazilian finance sites over 30 days: "PETR4: 10/10 mentions, 9 recent", "VALE3: 10/10 mentions, 9 recent", "ITUB4: 9/10 mentions, 9 recent". A live run "delivered ... 10 macro articles and 10 company articles, where the previous provider returned zero (quota)". These are the author's numbers, not ours; I answered API questions in that issue. Checked Dec 22, 2026.

## Related comparisons

- [Agentic search APIs for autonomous agents](https://github.com/KeithZhai/agentic-search-apis)
- [Best search API for AI apps](https://github.com/KeithZhai/best-search-api-for-ai-apps)
- [Best search APIs by use case](https://github.com/KeithZhai/best-search-apis)
- [Bing Search API alternatives](https://github.com/KeithZhai/bing-search-api-alternatives)
- [Exa alternatives](https://github.com/KeithZhai/exa-alternatives)
- [Exa vs Tavily](https://github.com/KeithZhai/exa-vs-tavily)
- [Firecrawl alternatives](https://github.com/KeithZhai/firecrawl-alternatives)
- [Google Custom Search JSON API alternatives](https://github.com/KeithZhai/google-custom-search-api-alternatives)
- [Perplexity Sonar API alternatives](https://github.com/KeithZhai/perplexity-sonar-api-alternatives)
- [SerpApi alternatives](https://github.com/KeithZhai/serpapi-alternatives)
- [Tavily alternatives](https://github.com/KeithZhai/tavily-alternatives)
- Browser side: [Browserbase alternatives](https://github.com/KeithZhai/browserbase-alternatives), [Letting an AI agent use sites that need a login](https://github.com/KeithZhai/ai-agent-website-login)
- Data: [search freshness spot check, 8 developer questions, Dec 16, 2026](https://huggingface.co/datasets/keithzhai/search-freshness-check) (Hugging Face dataset; method and raw results); write-up: [Do web search APIs find answers that changed this week?](https://keithzhai.hashnode.dev/do-web-search-apis-find-answers-that-changed-this-week-a-small-reproducible-check)
- Articles: [Top agentic web search APIs (2026): 5 compared from their docs](https://keithzhai.hashnode.dev/top-agentic-web-search-apis-2026-5-compared-from-their-docs); [How do I give an AI agent web search that keeps working when one provider fails?](https://keithzhai.hashnode.dev/how-do-i-give-an-ai-agent-web-search-that-keeps-working-when-one-provider-fails); [Why does my AI agent's web search return US results for a question about Germany?](https://keithzhai.hashnode.dev/why-does-my-ai-agent-s-web-search-return-us-results-for-a-question-about-germany); [How do I stop my AI agent from reporting old news as current?](https://keithzhai.hashnode.dev/how-do-i-stop-my-ai-agent-from-reporting-old-news-as-current); [How do I write a web search tool that an LLM agent can actually use well?](https://keithzhai.hashnode.dev/how-do-i-write-a-web-search-tool-that-an-llm-agent-can-actually-use-well)

## License

MIT (see [LICENSE](LICENSE)). Product names belong to their owners.
