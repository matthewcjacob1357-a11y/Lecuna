# Putting Lacuna on the web for free

**Recommended host: GitHub Pages** (free for public repositories, and Hayden's GitHub account is already connected to Claude, so updates are one push).
Planned address: **https://matthewcjacob1357-a11y.github.io/Lecuna/**

The ready-to-upload website is the `site/` folder (also zipped as `lacuna-site.zip`).

## What's in the standalone build

- The latest Lacuna page, with nothing paid and no API keys.
- AI scans: on claude.ai, Lacuna uses Claude for live scans. On the public website there is no Claude, so the page automatically uses its built-in niche data, built-in branch growth and search links (YouTube, Google, Reddit and so on). Each niche page links to the Claude version for anyone who wants a live AI scan. The status badge reads "Built-in data".
- Search basics: a descriptive title and meta description, canonical URL, Open Graph and Twitter preview image (`og.png`), structured data (WebApplication, free), favicon, `robots.txt`, `sitemap.xml`, a 404 page and readable text for visitors without JavaScript.

## Steps that need Hayden

1. **Make the GitHub repository** (about 1 minute): go to https://github.com/new, name it `Lecuna` (done), choose **Public**, and click Create. Then tell Claude "done". Claude pushes the site and turns on GitHub Pages. (Claude can't make a public repository for you; only private ones, and Pages on a private repo needs a paid plan.)
2. **Google Search Console** (about 3 minutes, after the site is live):
   1. Open https://search.google.com/search-console and sign in with your Google account.
   2. Add property, choose **URL prefix**, and enter `https://matthewcjacob1357-a11y.github.io/Lecuna/`.
   3. Choose the **HTML tag** method and copy only the `content="..."` value. Send it to Claude, who rebuilds and pushes the site with it.
   4. Click **Verify**, then open **Sitemaps** and submit `sitemap.xml`.
   5. Optional: in **URL inspection**, paste the address and click **Request indexing** to speed things up.
3. Optional: also add the site in **Bing Webmaster Tools** (https://www.bing.com/webmasters), which can import straight from Search Console. Bing also feeds DuckDuckGo and Yahoo.

Google usually takes a few days to a couple of weeks to show a new site. Searching for "Lacuna market gap finder" is the most likely first match; ranking for broad terms like "niche finder" takes links from other sites (Reddit, Product Hunt, Indie Hackers posts help).

## Updating the site later

Run `python3 build.py` (add `--gsc TOKEN` once you have one) to rebuild `site/` from `lacuna/index.html`, then push `site/` to the repository.

## Free alternatives

- **Cloudflare Pages** (free, nicer address like `lacuna-xyz.pages.dev`): needs a free Cloudflare account; drag `lacuna-site.zip` into Workers & Pages, Create, Pages, Upload assets. Rebuild with `--url` set to that address first.
- **Netlify Drop** (https://app.netlify.com/drop): drag the `site` folder in; free account needed to keep it.
