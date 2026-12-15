#!/usr/bin/env python3
"""Build the standalone, search-friendly Lacuna website from the artifact page.

Usage:
  python3 build.py [--src ../lacuna/index.html] [--out site] \
                   [--url https://matthewcjacob1357-a11y.github.io/lacuna/] \
                   [--gsc GOOGLE_VERIFICATION_TOKEN]

Re-run it whenever lacuna/index.html changes, then upload the "site" folder.
"""
import argparse, datetime, json, pathlib, re, sys

HERE = pathlib.Path(__file__).resolve().parent
ARTIFACT_URL = "https://claude.ai/artifact/Q4W9KXiJgmwnX4qp89PSHb"

TITLE = "Lacuna: free market gap finder for founders"
DESC = ("Lacuna is a free niche finder for founders. Answer a few questions about your skills, "
        "budget and the secret you believe, and it maps small, open markets one company could own. "
        "Competition is for losers.")

p = argparse.ArgumentParser()
p.add_argument("--src", default=str(HERE.parent / "lacuna" / "index.html"))
p.add_argument("--out", default=str(HERE / "site"))
p.add_argument("--url", default="https://matthewcjacob1357-a11y.github.io/lacuna/")
p.add_argument("--gsc", default="", help="Google Search Console HTML-tag verification token")
a = p.parse_args()
base = a.url.rstrip("/") + "/"
out = pathlib.Path(a.out); out.mkdir(parents=True, exist_ok=True)
html = pathlib.Path(a.src).read_text(encoding="utf-8")
warn = []

def sub(old, new, label):
    global html
    if old in html:
        html = html.replace(old, new, 1)
    else:
        warn.append(label)

# 1. Search-friendly head
ld = {
    "@context": "https://schema.org", "@type": "WebApplication", "name": "Lacuna",
    "url": base, "description": DESC, "applicationCategory": "BusinessApplication",
    "operatingSystem": "Any (web browser)", "offers": {"@type": "Offer", "price": "0", "priceCurrency": "USD"},
}
head = f"""<title>{TITLE}</title>
<meta name="description" content="{DESC}">
<meta name="robots" content="index,follow">
<link rel="canonical" href="{base}">
<meta name="theme-color" content="#000000">
<link rel="icon" href="favicon.svg" type="image/svg+xml">
<link rel="apple-touch-icon" href="icon-180.png">
<meta property="og:type" content="website">
<meta property="og:site_name" content="Lacuna">
<meta property="og:title" content="{TITLE}">
<meta property="og:description" content="{DESC}">
<meta property="og:url" content="{base}">
<meta property="og:image" content="{base}og.png">
<meta property="og:image:width" content="1200"><meta property="og:image:height" content="630">
<meta name="twitter:card" content="summary_large_image">
<meta name="twitter:title" content="{TITLE}">
<meta name="twitter:description" content="{DESC}">
<meta name="twitter:image" content="{base}og.png">
<script type="application/ld+json">{json.dumps(ld)}</script>"""
if a.gsc:
    head += f'\n<meta name="google-site-verification" content="{a.gsc}">'
html, n = re.subn(r"<title>[^<]*</title>", lambda m: head, html, count=1)
if not n: warn.append("title")

# 2. Free fallback wording: no Claude runtime outside claude.ai, so the page uses built-in data + search links
sub('<span id="statustxt">AI idle</span>', '<span id="statustxt">Built-in data</span>', "status text")
sub("The live niche scan works when this page is opened on claude.ai.",
    f'For a live AI scan of this niche, open <a href="{ARTIFACT_URL}" target="_blank" rel="noopener">Lacuna on Claude</a>.',
    "niche scan note")
sub("$('statustxt').textContent=sample?'Deep scan ready':'No AI running now';",
    "$('statustxt').textContent=sample?'Deep scan ready':'Built-in data';", "status reset")

# 3. Readable text for crawlers and no-JS visitors
noscript = f"""<noscript><div style="padding:24px;max-width:760px"><h2>Lacuna</h2><p>{DESC}</p>
<p>Lacuna needs JavaScript to draw the market map. Turn it on to answer the questionnaire and see your candidate niches.</p></div></noscript>"""
html, n = re.subn(r"(<body[^>]*>)", lambda m: m.group(1) + "\n" + noscript, html, count=1)
if not n: warn.append("body tag")

(out / "index.html").write_text(html, encoding="utf-8")

today = datetime.date.today().isoformat()
(out / "robots.txt").write_text(f"User-agent: *\nAllow: /\n\nSitemap: {base}sitemap.xml\n")
(out / "sitemap.xml").write_text(
    '<?xml version="1.0" encoding="UTF-8"?>\n'
    '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'
    f"  <url><loc>{base}</loc><lastmod>{today}</lastmod><changefreq>weekly</changefreq><priority>1.0</priority></url>\n"
    "</urlset>\n")
(out / "404.html").write_text(
    f'<!DOCTYPE html><html lang="en"><head><meta charset="utf-8"><title>Not found | Lacuna</title>'
    f'<meta name="robots" content="noindex"><meta http-equiv="refresh" content="0; url={base}"></head>'
    f'<body style="background:#000;color:#fff;font-family:monospace"><p>Page not found. <a style="color:#fff" href="{base}">Go to Lacuna</a></p></body></html>\n')
(out / ".nojekyll").write_text("")
(out / "favicon.svg").write_text(
    '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 64 64"><rect width="64" height="64" fill="#000"/>'
    '<path d="M16 10h10v34h22v10H16z" fill="#fff"/><rect x="40" y="14" width="10" height="10" fill="#ff2d00"/></svg>\n')

print("Built", out, "for", base)
for w in warn:
    print("WARNING: could not apply", w, "(the source page changed; check it)", file=sys.stderr)
