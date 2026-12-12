#!/usr/bin/env python3
"""Rebuilds the TopEdge blog from blogs/*.md and cleans up page <head> tags.

Run from the repo root:  python3 scripts/build_site.py
Needs: pip install markdown

What it does
- blog-<slug>.html: one page per markdown post, using the site's header and
  footer, with its own title, description, canonical, Open Graph tags and
  BlogPosting + BreadcrumbList schema. All asset and menu paths are root-relative
  so they work under /blog/<slug>.
- blog.html: lists every post with a cover image and a working link.
- blog-covers/<slug>.svg: simple branded cover per post.
- Every other page: one clean <title>, one description, one set of Open Graph /
  Twitter tags with absolute image URLs, no hidden duplicate <h1>, no empty
  ':root {' style block.
- sitemap.xml: adds the blog page and every post.
"""
import html
import json
import re
from pathlib import Path

import markdown

ROOT = Path(__file__).resolve().parent.parent
SITE = "https://www.topedgemediaworks.in"
OG_IMAGE = f"{SITE}/dd.jpeg"
BRAND = "Top Edge MediaWorks"
SITE_NAME = "Top Edge Mediaworks - Digital Marketing Agency"  # the name the client wants shown in Google
PHONE = "+918983334443"
LOCAL_SLUG = "digital-marketing-agency-aurangabad"
# Public profiles of the business (Instagram and Facebook found on the web; confirm with the client).
SAME_AS = ["https://www.instagram.com/topedgemediaworks/", "https://www.facebook.com/61566788466674"]
ICON_LINKS = """
  <link rel="icon" href="/favicon.ico" sizes="48x48">
  <link rel="icon" type="image/png" sizes="96x96" href="/icons/favicon-96.png">
  <link rel="icon" type="image/png" sizes="48x48" href="/icons/favicon-48.png">
  <link rel="apple-touch-icon" sizes="180x180" href="/icons/apple-touch-icon.png">
  <link rel="manifest" href="/site.webmanifest">"""

# markdown file -> (url slug, category)
POSTS = [
    ("01-google-ads-vs-meta-ads.md", "google-ads-vs-meta-ads", "Google Ads", "2026-07-10"),
    ("02-google-ads-guide-beginners.md", "how-to-start-google-ads", "Google Ads", "2026-07-11"),
    ("03-ai-image-generation.md", "ai-image-generation", "AI Tools", "2026-07-12"),
    ("04-best-agency-aurangabad.md", "best-agency-aurangabad", "Agency Tips", "2026-07-13"),
    ("05-seo-vs-ppc.md", "seo-vs-ppc", "SEO", "2026-07-14"),
    ("06-ai-video-generation.md", "ai-video-generation", "AI Tools", "2026-07-15"),
    ("07-meta-ads-tutorial.md", "meta-ads-tutorial", "Meta Ads", "2026-07-16"),
    ("08-performance-marketing-roi.md", "performance-marketing-roi", "Performance Marketing", "2026-07-17"),
    ("09-seo-checklist-2026.md", "seo-checklist-2026", "SEO", "2026-07-18"),
    ("10-influencer-marketing-roi.md", "influencer-marketing-roi", "Influencer Marketing", "2026-07-19"),
    ("11-ai-3d-modeling-ecommerce.md", "ai-3d-modeling-ecommerce", "AI Tools", "2026-07-20"),
    ("12-social-media-strategy-2026.md", "social-media-strategy-2026", "Social Media", "2026-07-21"),
    ("13-lead-generation-funnel.md", "lead-generation-funnel", "Lead Generation", "2026-07-22"),
    ("14-website-vs-mobile-app.md", "website-vs-mobile-app", "Web & Apps", "2026-07-23"),
    ("15-video-content-without-budget.md", "video-content-without-budget", "Video Marketing", "2026-07-24"),
]
SLUGS = {p[1] for p in POSTS}

# Search and social descriptions for each post (about 150 characters).
DESCRIPTIONS = {
    'google-ads-vs-meta-ads': 'Google Ads or Meta Ads? Compare intent, cost per lead and ROI, and see when to use each platform, or both, to drive more sales in 2026.',
    'how-to-start-google-ads': "A beginner's step-by-step guide to launching your first Google Ads campaign in 2026: account setup, keywords, ad copy, budgets and tracking.", 'ai-image-generation': 'How AI image generation cuts product photography costs by up to 70%, with tools, workflows and tips for e-commerce brands.',
    'best-agency-aurangabad': 'What to look for when choosing a digital marketing agency in Aurangabad: red flags, questions to ask and a checklist to compare agencies.',
    'seo-vs-ppc': 'SEO or PPC? Compare timelines, cost per lead and long-term ROI, and see which strategy, or which mix, will bring your business more leads.',
    'ai-video-generation': 'Create professional marketing videos in minutes with AI: tools, costs, use cases and a simple workflow for businesses.',
    'meta-ads-tutorial': 'A step-by-step Facebook and Instagram ads tutorial for reaching local customers in Aurangabad: targeting, budgets, creatives and tracking.',
    'performance-marketing-roi': 'What performance marketing is, how pay-for-results campaigns work, and how to measure and improve ROI on Google and Meta ads.',
    'seo-checklist-2026': 'The essential SEO checklist for 2026: 30 technical, on-page and off-page checks to help your website rank higher on Google.',
    'influencer-marketing-roi': 'Does influencer marketing pay off for small businesses? Why micro-influencers often win, what it costs and how to measure ROI.',
    'ai-3d-modeling-ecommerce': 'How e-commerce brands use AI 3D modeling to show products from every angle at a fraction of traditional 3D costs.',
    'social-media-strategy-2026': 'A step-by-step social media marketing plan for 2026: goals, platforms, content calendar, posting rhythm and measuring results.',
    'lead-generation-funnel': 'How top agencies build a lead generation funnel, from awareness to decision, and qualify leads so sales time goes to the right prospects.',
    'website-vs-mobile-app': 'Should your business build a website or a mobile app first? Compare cost, reach and upkeep, and learn when an app is worth it.',
    'video-content-without-budget': 'How to create marketing videos without expensive production: phone shooting, free tools, AI helpers and content ideas that work.',
}

# Old or mistyped blog links used inside the posts -> the real slug.
LINK_FIXES = {
    "google-ads-guide": "how-to-start-google-ads",
    "seo-checklist": "seo-checklist-2026",
    "performance-marketing": "performance-marketing-roi",
    "ai-3d-modeling": "ai-3d-modeling-ecommerce",
    "social-media-strategy": "social-media-strategy-2026",
}

# Clean titles and descriptions for the main pages.
PAGES = {
    "index.html": ("Top Edge Mediaworks - Digital Marketing Agency in Chh. Sambhajinagar (Aurangabad)",
                   "Digital marketing agency in Chh. Sambhajinagar (Aurangabad) for AI marketing, performance marketing on Google and Meta ads, website development, SEO and social media.",
                   "/"),
    "about.html": ("About Top Edge MediaWorks | Digital Marketing Agency in Aurangabad", None, "/about"),
    "service.html": ("Services: AI Marketing, Performance Marketing, Website Development | Top Edge MediaWorks", "AI marketing, performance marketing, website development, SEO, social media, branding and print advertising from Top Edge Mediaworks in Chh. Sambhajinagar (Aurangabad).", "/service"),
    "packages.html": ("Digital Marketing Packages: SEO, Ads, Content, Social Media | Top Edge MediaWorks", None, "/packages"),
    "cases.html": ("Case Studies: Digital Marketing Results | Top Edge MediaWorks", None, "/cases"),
    "cases-details-1.html": ("Jaju's Professional Academy Case Study | Top Edge MediaWorks",
                             "How Top Edge MediaWorks helped Jaju's Professional Academy in Aurangabad boost enrollments with digital marketing.",
                             "/cases-details-1"),
    "cases-details-2.html": ("Hair Transplant & Cosmetic Clinic Case Study | Top Edge MediaWorks",
                             "How Top Edge MediaWorks helped a hair transplant and cosmetic clinic reach more patients through digital marketing.",
                             "/cases-details-2"),
    "cases-details-3.html": ("Karwa Constructions Case Study | Top Edge MediaWorks",
                             "How Top Edge MediaWorks grew Karwa Constructions' online presence and enquiries with digital marketing.",
                             "/cases-details-3"),
    "cases-details-4.html": ("Bakers Lounge Case Study | Top Edge MediaWorks",
                             "How Top Edge MediaWorks helped Bakers Lounge, a food business, grow through social media and digital marketing.",
                             "/cases-details-4"),
    "gallery.html": ("Creative Work Gallery | Top Edge MediaWorks", None, "/gallery"),
    "contact.html": ("Contact Top Edge MediaWorks | Free Digital Marketing Consultation", None, "/contact"),
    "blog.html": ("Digital Marketing Blog: SEO, Ads & Growth Tips | Top Edge MediaWorks",
                  "Practical guides on SEO, Google Ads, Meta Ads, social media and AI content for businesses in Aurangabad and across India.",
                  "/blog"),
}

TEMPLATE_POST = ROOT / "blog-google-ads-vs-meta-ads.html"
RELATIVE_ATTR = re.compile(r'(\b(?:href|src)=")(?:\./)?(?!https?:|/|#|mailto:|tel:|data:|javascript:)([^"]+)"')


def esc(s):
    return html.escape(s, quote=True)


def root_relative(s):
    """Turn ./x and x paths into /x so pages work under /blog/<slug>."""
    return RELATIVE_ATTR.sub(lambda m: f'{m.group(1)}/{m.group(2)}"', s)


def head_end(s):
    return s.find("</head>")


def clean_head(s, title, description, canonical, og_type="website", extra=""):
    end = head_end(s)
    head, rest = s[:end], s[end:]
    head = re.sub(r"\s*<!-- build:head -->.*?<!-- /build:head -->", "", head, flags=re.S)

    # One <title>: drop everything from the first <title> to the last </title>.
    first, last = head.find("<title"), head.rfind("</title>")
    if first != -1 and last != -1:
        head = head[:first] + head[last + len("</title>"):]

    def keep_meta(m):
        tag = m.group(0)
        if re.search(r'\b(charset|http-equiv)\b', tag):
            return tag
        if re.search(r'name="(viewport|generator)"', tag):
            return tag
        return ""  # og:, twitter:, description, broken tags, bad verification tag

    head = re.sub(r"<meta\b[^>]*>", keep_meta, head, flags=re.S)
    head = re.sub(r'<link rel="canonical"[^>]*>', "", head)
    head = re.sub(r'<link\b[^>]*\brel="(?:shortcut icon|icon|apple-touch-icon|manifest)"[^>]*>', "", head, flags=re.S)
    head = re.sub(r"<style>\s*:root \{\s*</style>", "", head)

    url = SITE + canonical
    block = f"""
  <!-- build:head -->
  <title>{esc(title)}</title>
  <meta name="description" content="{esc(description)}">
  <link rel="canonical" href="{url}">
  <meta property="og:site_name" content="{SITE_NAME}">
  <meta property="og:type" content="{og_type}">
  <meta property="og:title" content="{esc(title)}">
  <meta property="og:description" content="{esc(description)}">
  <meta property="og:url" content="{url}">
  <meta property="og:image" content="{OG_IMAGE}">
  <meta name="twitter:card" content="summary_large_image">
  <meta name="twitter:title" content="{esc(title)}">
  <meta name="twitter:description" content="{esc(description)}">
  <meta name="twitter:image" content="{OG_IMAGE}">{ICON_LINKS}{extra}
  <!-- /build:head -->
"""
    # Put the block right after <meta charset> (or at the top of <head>).
    m = re.search(r"<meta charset[^>]*>", head)
    if m:
        head = head[: m.end()] + block + head[m.end():]
    else:
        i = head.find("<head>") + len("<head>")
        head = head[:i] + block + head[i:]
    head = re.sub(r"\n[ \t]*\n(\s*\n)+", "\n\n", head)
    return head + rest


def remove_hidden_h1(s):
    return re.sub(r'\s*<h1 style="display:\s*none;?">.*?</h1>', "", s, flags=re.S)


def existing_description(s):
    m = re.search(r'<meta name="description" content="([^"]*)"', s[: head_end(s)])
    return html.unescape(m.group(1)) if m else ""


def breadcrumb(items):
    return {
        "@context": "https://schema.org",
        "@type": "BreadcrumbList",
        "itemListElement": [
            {"@type": "ListItem", "position": i + 1, "name": n, "item": SITE + u}
            for i, (n, u) in enumerate(items)
        ],
    }


def ld(obj):
    return f'\n  <script type="application/ld+json">{json.dumps(obj, ensure_ascii=False)}</script>'


# ---------- posts ----------

def parse_post(path):
    text = path.read_text(encoding="utf-8")
    lines = text.splitlines()
    title = lines[0].lstrip("# ").strip()
    body = "\n".join(lines[1:])
    reading = ""
    m = re.search(r"\*\*Reading Time:\*\*\s*([^|\n]+)", body)
    if m:
        reading = m.group(1).strip()
    body = re.sub(r"^\*\*Published:\*\*.*$", "", body, count=1, flags=re.M)

    # Fix internal blog links and drop links to posts that don't exist.
    def fix_link(m):
        slug = LINK_FIXES.get(m.group(1), m.group(1))
        return f"(/blog/{slug})"
    body = re.sub(r"\(https://www\.topedgemediaworks\.in/blog/([a-z0-9-]+)\)", fix_link, body)
    body = re.sub(r"^- \[[^\]]+\]\(/blog/([a-z0-9-]+)\)\s*$",
                  lambda m: m.group(0) if m.group(1) in SLUGS else "", body, flags=re.M)
    body = body.replace("https://www.topedgemediaworks.in/", "/")
    # The site has no comments section.
    body = body.replace("Drop them in the comments or [contact us directly]", "[Contact us directly]")

    # Markdown needs a blank line before a list that follows a paragraph.
    body = re.sub(r"(?m)^((?![-*] |\d+\. |\s*$|\|).+)\n(?=(?:[-*] |\d+\. ))", r"\1\n\n", body)

    # First real paragraph = description.
    desc = ""
    for para in re.split(r"\n\s*\n", body):
        p = para.strip()
        if p and not p.startswith(("#", "---", "|", "-", "*", "1.")):
            desc = re.sub(r"\[([^\]]+)\]\([^)]+\)", r"\1", p)
            desc = re.sub(r"[*_`]", "", desc)
            desc = re.sub(r"\s+", " ", desc)
            break
    if len(desc) > 158:
        desc = desc[:155].rsplit(" ", 1)[0].rstrip(",.;:") + "..."
    html_body = markdown.markdown(body, extensions=["tables", "sane_lists"])
    return title, desc, reading, html_body


# Short cover label and colour per post, so covers vary and don't repeat the title.
COVERS = {
    "google-ads-vs-meta-ads": ("GOOGLE", "vs META", "#e56f40"),
    "how-to-start-google-ads": ("GOOGLE ADS", "101", "#f2a33a"),
    "ai-image-generation": ("AI", "IMAGES", "#9b6bff"),
    "best-agency-aurangabad": ("PICK AN", "AGENCY", "#3fb6a8"),
    "seo-vs-ppc": ("SEO", "vs PPC", "#4c8dff"),
    "ai-video-generation": ("AI", "VIDEO", "#d65cff"),
    "meta-ads-tutorial": ("META", "ADS", "#3b82f6"),
    "performance-marketing-roi": ("ROI", "", "#22c55e"),
    "seo-checklist-2026": ("SEO", "CHECKLIST", "#06b6d4"),
    "influencer-marketing-roi": ("CREATORS", "", "#ec4899"),
    "ai-3d-modeling-ecommerce": ("AI", "3D", "#8b5cf6"),
    "social-media-strategy-2026": ("SOCIAL", "PLAN", "#f43f5e"),
    "lead-generation-funnel": ("LEAD", "FUNNEL", "#eab308"),
    "website-vs-mobile-app": ("WEB", "vs APP", "#14b8a6"),
    "video-content-without-budget": ("LOW-COST", "VIDEO", "#fb923c"),
}


def cover_svg(slug, index, path):
    """Abstract branded cover: a big label in the centre, a different colour and shape per post."""
    big, small, color = COVERS[slug]
    shapes = [
        f'<circle cx="560" cy="70" r="150" fill="{color}" opacity=".22"/><circle cx="90" cy="360" r="110" fill="{color}" opacity=".12"/>',
        f'<circle cx="332" cy="200" r="170" fill="none" stroke="{color}" stroke-width="2" opacity=".35"/><circle cx="332" cy="200" r="120" fill="none" stroke="{color}" stroke-width="2" opacity=".25"/>',
        f'<rect x="440" y="-60" width="300" height="300" rx="40" transform="rotate(20 590 90)" fill="{color}" opacity=".18"/><rect x="-80" y="250" width="240" height="240" rx="40" transform="rotate(-15 40 370)" fill="{color}" opacity=".12"/>',
        "".join(f'<line x1="{x}" y1="0" x2="{x - 200}" y2="400" stroke="{color}" stroke-width="2" opacity=".15"/>' for x in range(40, 900, 60)),
    ]
    size = 84 if len(big) <= 6 else 64 if len(big) <= 9 else 54
    has_small = bool(small)
    y_big = 205 if not has_small else 190
    small_svg = (f'<text x="332" y="{y_big + 58}" font-size="34" font-weight="700" fill="{color}" text-anchor="middle" letter-spacing="2">{esc(small)}</text>'
                 if has_small else "")
    svg = f"""<svg xmlns="http://www.w3.org/2000/svg" width="664" height="400" viewBox="0 0 664 400" font-family="Arial, Helvetica, sans-serif">
<defs><linearGradient id="g" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#121212"/><stop offset="1" stop-color="#1d1d1d"/></linearGradient></defs>
<rect width="664" height="400" fill="url(#g)"/>
{shapes[index % len(shapes)]}
<text x="332" y="{y_big}" font-size="{size}" font-weight="800" fill="#ffffff" text-anchor="middle" letter-spacing="1">{esc(big)}</text>
{small_svg}
</svg>
"""
    path.write_text(svg, encoding="utf-8")


INDEX_CSS = """
  <style>
    .blog-component-grid .w-dyn-item > a { display: block; height: 100%; }
    .blog-component-grid .blog-post-image-wrapper { height: auto; aspect-ratio: 664 / 400; }
    .blog-component-grid .blog-post-image { display: block; width: 100%; height: 100%; object-fit: cover; }
    .blog-component-grid .blog-post-title { text-transform: none; letter-spacing: 0; font-size: 1.35rem; line-height: 1.3; font-weight: 500; margin: 0; }
    .blog-component-grid .blog-description-block p { font-size: 15px; line-height: 1.5; opacity: .75; margin: 8px 0 0; }
    @media (max-width: 767px) { .blog-component-grid .blog-post-title { font-size: 1.15rem; } }
  </style>"""

ARTICLE_CSS = """
  <style>
    .blog-article { max-width: 46rem; margin: 0 auto; }
    .blog-article .blog-meta { opacity: .7; margin: 1rem 0 2.5rem; font-size: 1rem; }
    .blog-article h1, .blog-article h2, .blog-article h3 { text-transform: none; letter-spacing: 0; }
    .blog-article h1 { font-size: 2.75rem; line-height: 1.15; margin-bottom: 0; }
    .blog-article h2 { font-size: 1.75rem; line-height: 1.25; margin: 2.5rem 0 1rem; }
    .blog-article h3 { font-size: 1.3rem; line-height: 1.3; margin: 2rem 0 .75rem; }
    .blog-article p, .blog-article li { font-size: 1.1rem; line-height: 1.7; }
    .blog-article p { margin: 0 0 1rem; }
    .blog-article ul, .blog-article ol { margin: 0 0 1.25rem; padding-left: 1.5rem; }
    .blog-article li { margin-bottom: .35rem; }
    .blog-article a { color: #e56f40; text-decoration: underline; }
    .blog-article hr { border: 0; border-top: 1px solid rgba(127,127,127,.3); margin: 2.5rem 0; }
    .blog-article table { width: 100%; border-collapse: collapse; margin: 1rem 0 1.5rem; font-size: 1rem; display: block; overflow-x: auto; }
    .blog-article th, .blog-article td { border: 1px solid rgba(127,127,127,.35); padding: .6rem .8rem; text-align: left; vertical-align: top; }
    .blog-article th { background: rgba(229,111,64,.12); }
    .blog-article blockquote { border-left: 3px solid #e56f40; margin: 1.5rem 0; padding: .25rem 0 .25rem 1rem; opacity: .9; }
    .blog-cta { background: #e56f40; color: #fff; padding: 2.5rem; border-radius: 8px; text-align: center; margin-top: 3rem; }
    .blog-cta a { color: #fff; font-weight: 700; text-decoration: none; }
    @media (max-width: 991px) { .blog-article { padding-top: 5rem; } }
    @media (max-width: 767px) {
      .blog-article h1 { font-size: 1.9rem; }
      .blog-article h2 { font-size: 1.4rem; }
      .blog-article h3 { font-size: 1.15rem; }
      .blog-article p, .blog-article li { font-size: 1rem; }
    }
  </style>"""


def build_posts():
    tpl = TEMPLATE_POST.read_text(encoding="utf-8")
    main_start = tpl.find("<main")
    main_end = tpl.find("</main>") + len("</main>")
    before, after = tpl[:main_start], tpl[main_end:]
    # Drop the old per-post BlogPosting schema at the bottom of the template.
    after = re.sub(r'<script type="application/ld\+json">\s*\{"@context":"https://schema.org","@type":"BlogPosting".*?</script>\s*',
                   "", after, flags=re.S)
    # Drop the About-page breadcrumb schema from the template head.
    before = re.sub(r'\s*<script type="application/ld\+json">\s*\{\s*"@context": "https://schema.org",\s*"@type": "BreadcrumbList".*?</script>',
                    "", before, count=1, flags=re.S)
    before = remove_hidden_h1(before)
    before = root_relative(before)
    after = root_relative(after)

    covers = ROOT / "blog-covers"
    covers.mkdir(exist_ok=True)
    index = []
    for md_name, slug, category, date in POSTS:
        title, desc, reading, body_html = parse_post(ROOT / "blogs" / md_name)
        desc = DESCRIPTIONS.get(slug, desc)
        url = f"/blog/{slug}"
        schema = {
            "@context": "https://schema.org",
            "@type": "BlogPosting",
            "headline": title,
            "description": desc,
            "image": f"{SITE}/blog-covers/{slug}.svg",
            "datePublished": date,
            "dateModified": "2026-12-12",
            "author": {"@type": "Organization", "name": BRAND, "url": SITE + "/"},
            "publisher": {"@type": "Organization", "name": BRAND,
                          "logo": {"@type": "ImageObject", "url": OG_IMAGE}},
            "mainEntityOfPage": SITE + url,
        }
        crumbs = breadcrumb([("Home", "/"), ("Blog", "/blog"), (title, url)])
        page_head = clean_head(before, f"{title} | {BRAND}", desc, url, og_type="article",
                               extra=ld(schema) + ld(crumbs) + ARTICLE_CSS)
        meta_line = f"Published July 2026 &middot; {esc(reading)} read &middot; {BRAND}" if reading else f"{BRAND}"
        main = f"""<main class="main-wrapper">
  <div class="padding-global">
    <div class="container-large">
      <div class="padding-section-large">
        <article class="blog-article">
          <p class="blog-meta"><a href="/blog">&larr; All articles</a> &middot; {esc(category)}</p>
          <h1>{esc(title)}</h1>
          <p class="blog-meta">{meta_line}</p>
{body_html}
          <div class="blog-cta">
            <p><strong>Want help putting this into practice?</strong></p>
            <p><a href="/contact">Book a free consultation &rarr;</a></p>
          </div>
        </article>
      </div>
    </div>
  </div>
</main>"""
        (ROOT / f"blog-{slug}.html").write_text(page_head + main + after, encoding="utf-8")
        cover_svg(slug, len(index), covers / f"{slug}.svg")
        index.append((slug, title, desc, category))
    return index, before, after


def build_blog_index(index, after):
    s = (ROOT / "blog.html").read_text(encoding="utf-8")
    start = s.find('<div role="list" class="blog-component-grid w-dyn-items">')
    cards = []
    for slug, title, desc, category in index:
        cards.append(f"""                  <div role="listitem" class="w-dyn-item">
                    <a href="/blog/{slug}" style="text-decoration: none; color: inherit;">
                      <div class="blog-post-image-wrapper">
                        <img src="/blog-covers/{slug}.svg" loading="lazy" width="664" height="400" alt="{esc(title)}" class="blog-post-image">
                        <div class="blog-category-tag">{esc(category)}</div>
                      </div>
                      <div class="blog-description-block">
                        <h2 class="blog-post-title">{esc(title)}</h2>
                        <p>{esc(desc)}</p>
                      </div>
                    </a>
                  </div>""")
    grid = ('<div role="list" class="blog-component-grid w-dyn-items">\n'
            + "\n".join(cards)
            + "\n                </div>\n              </div>\n            </div>\n          </div>\n        </div>\n      </section>\n    </main>")
    s = s[:start] + grid + after  # the old file was cut off here; reuse the site footer and scripts
    title, desc, canonical = PAGES["blog.html"]
    s = re.sub(r'\s*<script type="application/ld\+json">\s*\{\s*"@context": "https://schema.org",\s*"@type": "BreadcrumbList".*?</script>',
               "", s, count=1, flags=re.S)
    blog_schema = {
        "@context": "https://schema.org", "@type": "Blog", "name": f"{BRAND} Blog",
        "url": SITE + "/blog",
        "blogPost": [{"@type": "BlogPosting", "headline": t, "url": f"{SITE}/blog/{sl}"} for sl, t, _, _ in index],
    }
    s = clean_head(s, title, desc, canonical,
                   extra=ld(blog_schema) + ld(breadcrumb([("Home", "/"), ("Blog", "/blog")])) + INDEX_CSS)
    s = remove_hidden_h1(s)
    s = root_relative(s)
    (ROOT / "blog.html").write_text(s, encoding="utf-8")


def clean_pages():
    for name, (title, desc, canonical) in PAGES.items():
        if name == "blog.html":
            continue
        p = ROOT / name
        s = p.read_text(encoding="utf-8")
        s = clean_head(s, title, desc or existing_description(s), canonical)
        s = remove_hidden_h1(s)
        p.write_text(s, encoding="utf-8")
    # Leftover template page: keep it out of search results.
    p = ROOT / "blog-details.html"
    s = p.read_text(encoding="utf-8")
    if 'name="robots"' not in s:
        s = s.replace("<head>", '<head>\n  <meta name="robots" content="noindex">', 1)
        p.write_text(s, encoding="utf-8")


def build_sitemap(index):
    urls = [("/", "1.0"), ("/about", "0.9"), ("/service", "0.9"), ("/packages", "0.9"),
            ("/cases", "0.8")] + [(f"/cases-details-{i}", "0.8") for i in range(1, 5)] + [
            ("/contact", "0.8"), ("/gallery", "0.7"), ("/" + LOCAL_SLUG, "0.9"), ("/blog", "0.8")]
    urls += [(f"/blog/{slug}", "0.7") for slug, *_ in index]
    body = "\n".join(f"  <url>\n    <loc>{SITE}{u}</loc>\n    <priority>{pr}</priority>\n  </url>" for u, pr in urls)
    (ROOT / "sitemap.xml").write_text(
        f'<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n{body}\n</urlset>\n',
        encoding="utf-8")


# ---------- local SEO: site name, business schema, Aurangabad page ----------

LOCAL_TITLE = "Digital Marketing Agency in Aurangabad (Chhatrapati Sambhajinagar)"
LOCAL_DESC = ("Top Edge Mediaworks is a digital marketing agency in Aurangabad (Chhatrapati Sambhajinagar) "
              "for SEO, performance marketing on Google and Meta, social media and branding.")

LOCAL_FAQ = [
    ("Where is Top Edge Mediaworks based?",
     "We are a digital marketing and brand management agency in Aurangabad (Chhatrapati Sambhajinagar), Maharashtra, and we work with businesses across India."),
    ("Do you run Google Ads and Meta Ads for businesses in Aurangabad?",
     "Yes. Performance marketing is one of our core services: we plan, run and optimise Google Ads and Facebook and Instagram ads, and report on leads and cost per lead."),
    ("Can you help my business show up on Google in Aurangabad?",
     "Yes. Local SEO covers your website, your Google Business Profile, reviews and local listings, so people searching in Chhatrapati Sambhajinagar can find you."),
    ("How do I get started?",
     "Book a free consultation through our contact page or message us on WhatsApp. We look at where you are today and suggest a plan and budget."),
]


def business_schema():
    return {
        "@context": "https://schema.org",
        "@type": "ProfessionalService",
        "@id": SITE + "/#business",
        "name": BRAND,
        "alternateName": SITE_NAME,
        "description": "Brand management and digital marketing agency in Aurangabad (Chhatrapati Sambhajinagar): SEO, performance marketing on Google and Meta, social media, branding, websites and AI content.",
        "url": SITE + "/",
        "logo": f"{SITE}/icons/icon-512.png",
        "image": OG_IMAGE,
        "telephone": PHONE,
        "email": "help@topedgemediaworks.in",
        "address": {"@type": "PostalAddress", "streetAddress": "Samarth Nagar",
                    "addressLocality": "Chhatrapati Sambhajinagar (Aurangabad)",
                    "addressRegion": "Maharashtra", "addressCountry": "IN"},
        "foundingDate": "2018",
        "founder": {"@type": "Person", "@id": SITE + "/about#suyog-rathi", "name": "Suyog Rathi",
                    "jobTitle": "Founder", "image": SITE + "/suyog.jpg"},
        "sameAs": SAME_AS,
        "contactPoint": {"@type": "ContactPoint", "telephone": PHONE, "email": "help@topedgemediaworks.in",
                         "contactType": "sales", "areaServed": "IN", "availableLanguage": ["en", "hi", "mr"]},
        "areaServed": [{"@type": "City", "name": "Chhatrapati Sambhajinagar"}, {"@type": "City", "name": "Aurangabad"},
                       {"@type": "Country", "name": "India"}],
        "knowsAbout": ["Digital marketing", "Performance marketing", "Search engine optimisation",
                       "Google Ads", "Meta Ads", "Social media marketing", "Brand management",
                       "Website development", "Print and outdoor advertising", "AI content creation"],
    }


def website_schema():
    return {"@context": "https://schema.org", "@type": "WebSite", "name": SITE_NAME,
            "alternateName": [BRAND, "topedgemediaworks.in"], "url": SITE + "/"}


def replace_local_business(s):
    """Swap the old LocalBusiness JSON-LD block for the current business schema."""
    return re.sub(r'<script type="application/ld\+json">\s*\{\s*"@context": "https://schema.org",\s*"@type": "LocalBusiness".*?</script>',
                  '<script type="application/ld+json">' + json.dumps(business_schema(), ensure_ascii=False) + "</script>",
                  s, count=1, flags=re.S)


HOME_SECTION = f"""        <!-- build:local -->
        <section class="section-local-seo">
          <div class="padding-global">
            <div class="container-large">
              <div class="padding-section-medium" style="max-width: 52rem;">
                <h2 style="font-size: clamp(1.6rem, 4vw, 2.6rem); line-height: 1.2; text-transform: none;">Digital marketing agency in Aurangabad (Chhatrapati Sambhajinagar)</h2>
                <p style="font-size: 1.1rem; line-height: 1.7; margin-top: 1rem;">Top Edge Mediaworks is a brand management and digital marketing agency based in Aurangabad. We help local businesses get found and get enquiries: SEO and Google Business Profile, performance marketing on Google Ads and Meta Ads, social media management, branding, websites and AI content.</p>
                <p style="font-size: 1.1rem; line-height: 1.7;"><a href="/{LOCAL_SLUG}" style="color: #e56f40; text-decoration: underline;">See how we work with businesses in Chhatrapati Sambhajinagar &rarr;</a></p>
              </div>
            </div>
          </div>
        </section>
        <!-- /build:local -->
"""


def add_home_section(s):
    s = re.sub(r"\s*<!-- build:local -->.*?<!-- /build:local -->\n?", "\n", s, flags=re.S)
    i = s.find("</main>")
    return s[:i] + HOME_SECTION + "    " + s[i:]


def build_local_page(before, after):
    url = "/" + LOCAL_SLUG
    faq = {"@context": "https://schema.org", "@type": "FAQPage",
           "mainEntity": [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}}
                          for q, a in LOCAL_FAQ]}
    crumbs = breadcrumb([("Home", "/"), ("Digital marketing agency in Aurangabad", url)])
    head = clean_head(before, f"{LOCAL_TITLE} | {BRAND}", LOCAL_DESC, url,
                      extra=ld(business_schema()) + ld(faq) + ld(crumbs) + ARTICLE_CSS)
    services = [
        ("Performance marketing in Aurangabad", "Google Ads and Facebook and Instagram ads built around enquiries and sales, not just clicks. We set up tracking, test ads every week and report on leads and cost per lead."),
        ("SEO and local search", "Website SEO, Google Business Profile setup and reviews, so people searching for your service in Chhatrapati Sambhajinagar find you first."),
        ("Social media management", "Content calendars, posts, reels and community management for Instagram, Facebook and LinkedIn."),
        ("Brand management and design", "Brand identity, creatives and print, so every touchpoint looks and sounds like one brand."),
        ("Websites and landing pages", "Fast websites and landing pages built to turn visitors into enquiries."),
        ("AI content", "AI product photos, videos and 3D visuals that cut production time and cost."),
    ]
    svc_html = "\n".join(f"<h3>{esc(t)}</h3>\n<p>{esc(d)}</p>" for t, d in services)
    faq_html = "\n".join(f"<h3>{esc(q)}</h3>\n<p>{esc(a)}</p>" for q, a in LOCAL_FAQ)
    main = f"""<main class="main-wrapper">
  <div class="padding-global">
    <div class="container-large">
      <div class="padding-section-large">
        <article class="blog-article">
          <p class="blog-meta"><a href="/">&larr; Home</a> &middot; Aurangabad</p>
          <h1>{esc(LOCAL_TITLE)}</h1>
          <p class="blog-meta">Top Edge Mediaworks &middot; Brand management and digital marketing</p>
          <p>Looking for a digital marketing agency in Aurangabad? Top Edge Mediaworks works with businesses across Chhatrapati Sambhajinagar, from clinics and coaching institutes to builders, bakeries and retailers, to bring in more enquiries online.</p>
          <p>We combine performance marketing, SEO and strong creative, so your ads, your website and your social media all work towards the same goal: more customers.</p>
          <h2>What we do</h2>
{svc_html}
          <h2>How we work</h2>
          <ol>
            <li><strong>Free consultation:</strong> we look at your business, your competitors in Aurangabad and where your customers search.</li>
            <li><strong>Plan and budget:</strong> a clear plan for ads, SEO and content, with a monthly budget that fits.</li>
            <li><strong>Launch and track:</strong> campaigns go live with proper tracking, so every enquiry is counted.</li>
            <li><strong>Report and improve:</strong> regular reports on leads and cost, and changes every week based on results.</li>
          </ol>
          <h2>Our work</h2>
          <p>See results for local businesses in our <a href="/cases">case studies</a>, and practical guides on our <a href="/blog">blog</a>, such as <a href="/blog/google-ads-vs-meta-ads">Google Ads vs Meta Ads</a> and <a href="/blog/seo-vs-ppc">SEO vs PPC</a>.</p>
          <h2>Questions</h2>
{faq_html}
          <div class="blog-cta">
            <p><strong>Grow your business in Chhatrapati Sambhajinagar</strong></p>
            <p><a href="/contact">Book a free consultation &rarr;</a> &nbsp;or&nbsp; <a href="https://wa.me/{PHONE.lstrip('+')}">message us on WhatsApp</a></p>
          </div>
        </article>
      </div>
    </div>
  </div>
</main>"""
    (ROOT / f"{LOCAL_SLUG}.html").write_text(head + main + after, encoding="utf-8")


def local_seo(before, after):
    build_local_page(before, after)
    for name in ("index.html", "service.html"):
        p = ROOT / name
        s = replace_local_business(p.read_text(encoding="utf-8"))
        if name == "index.html":
            s = add_home_section(s)
            title, desc, canonical = PAGES[name]
            s = clean_head(s, title, desc, canonical, extra=ld(website_schema()))
        p.write_text(s, encoding="utf-8")


if __name__ == "__main__":
    index, before, after = build_posts()
    build_blog_index(index, after)
    clean_pages()
    local_seo(before, after)
    build_sitemap(index)
    import seo_pass
    seo_pass.run(index, before, after)
    print(f"Built {len(index)} posts, blog index, sitemap; cleaned {len(PAGES) - 1} pages.")
