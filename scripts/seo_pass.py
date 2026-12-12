"""Advanced SEO, AEO and GEO pass for topedgemediaworks.in.

Run by build_site.py after the blog and local pages are built. Safe to rerun:
every block it writes sits between build markers and is replaced each time.

What it does:
- Service + city landing pages (website development, SEO, social media,
  advertising) for searches like "web design company in Aurangabad".
- Visible, answer-first FAQ sections on the home and services pages, with
  matching FAQPage schema (the old schema had no visible FAQ behind it).
- A fuller services section on the services page, with Service schema.
- One consistent business entity (ProfessionalService) with founder, founding
  year, address, contact point and profiles, plus AboutPage, ContactPage and
  Person schema; removes invalid schema types.
- Clean URLs everywhere (/about instead of /about.html), matching canonicals.
- Image speed: WebP copies of the heavy images the pages use, lazy loading,
  async decoding, videos load metadata only.
- Accessibility and trust fixes: real logo alt text, a working phone link,
  a working map link and real social profile links.
- sitemap.xml with lastmod, robots.txt with search and AI crawlers, llms.txt.
"""
import datetime
import json
import re
from pathlib import Path

from PIL import Image

import build_site as B

ROOT = B.ROOT
SITE = B.SITE
BRAND_NAME = "Top Edge Mediaworks"
EMAIL = "help@topedgemediaworks.in"
WHATSAPP = "https://wa.me/" + B.PHONE.lstrip("+")
MAPS = "https://www.google.com/maps/search/?api=1&query=Top+Edge+Mediaworks+Samarth+Nagar+Chhatrapati+Sambhajinagar"
TODAY = datetime.date.today().isoformat()
BIZ = {"@id": SITE + "/#business"}

MAIN_PAGES = ["index", "about", "service", "packages", "cases", "cases-details-1", "cases-details-2",
              "cases-details-3", "cases-details-4", "gallery", "contact", "blog"]

# ---------------------------------------------------------------- city pages

CITY_PAGES = [
    {
        "slug": "performance-marketing-agency-chhatrapati-sambhajinagar",
        "h1": "Performance marketing agency in Chhatrapati Sambhajinagar (Aurangabad)",
        "title": "Performance Marketing Agency in Chh. Sambhajinagar, Aurangabad | Top Edge Mediaworks",
        "desc": "Performance marketing agency in Chh. Sambhajinagar (Aurangabad): Google Ads, Meta Ads and YouTube campaigns built around leads, sales and cost per lead.",
        "service": "Performance marketing (Google Ads and Meta Ads)",
        "answer": "Top Edge Mediaworks is a performance marketing agency in Chhatrapati Sambhajinagar (Aurangabad). We plan and run Google Ads, Meta Ads (Facebook and Instagram) and YouTube campaigns that are measured on enquiries, sales and cost per lead, not on likes or impressions.",
        "intro": "Performance marketing means every rupee of ad spend is tied to a result you can count: a call, a WhatsApp message, a form or a sale. We set up the tracking first, so you can see exactly what each campaign brings in, then improve the campaigns every week.",
        "included": [
            ("Google Ads", "Search, Performance Max, Display and YouTube campaigns that reach people in Chhatrapati Sambhajinagar who are already looking for what you sell."),
            ("Meta Ads", "Facebook and Instagram campaigns for leads, sales, store visits and WhatsApp messages, with audiences built around your best customers."),
            ("Conversion tracking", "Google Analytics, Google Ads conversions and Meta Pixel set up properly, so every enquiry is counted and the ad platforms learn who converts."),
            ("Landing pages", "Fast pages built for one goal, so the clicks you pay for turn into enquiries."),
            ("Creative and AI ad content", "Ad images, videos, reels and AI-generated creative, tested every week to find what brings the cheapest leads."),
            ("Reporting", "Clear reports on spend, leads, cost per lead and sales, with what we changed and why."),
        ],
        "faq": [
            ("What is performance marketing?",
             "Performance marketing is advertising that is planned, paid for and judged by measurable results such as leads, calls and sales. Google Ads and Meta Ads are the most common channels."),
            ("How much should a business in Chhatrapati Sambhajinagar spend on ads?",
             "It depends on your industry, your competition and how many leads you need. We recommend a starting budget after a free consultation, then scale what works."),
            ("How soon will performance marketing bring leads?",
             "Campaigns usually start bringing enquiries within the first one to two weeks after they go live. Results improve over the following weeks as we test ads and audiences."),
            ("Google Ads or Meta Ads: which is better?",
             "Google Ads reaches people already searching for your service, while Meta Ads helps people discover you on Facebook and Instagram. Most businesses get the best results from both. Read our guide on Google Ads vs Meta Ads for more."),
        ],
        "related": ["ai-marketing-agency-chhatrapati-sambhajinagar", "website-development-company-aurangabad"],
    },
    {
        "slug": "ai-marketing-agency-chhatrapati-sambhajinagar",
        "h1": "AI marketing and AI content agency in Chhatrapati Sambhajinagar (Aurangabad)",
        "title": "AI Marketing Agency in Chh. Sambhajinagar: AI Ads, Video & CGI | Top Edge Mediaworks",
        "desc": "AI marketing agency in Chh. Sambhajinagar (Aurangabad): AI ad creatives, AI product photos, AI video, CGI ads and 3D visuals for brands across India.",
        "service": "AI marketing and AI content creation",
        "answer": "Top Edge Mediaworks is an AI marketing agency in Chhatrapati Sambhajinagar (Aurangabad). We use AI to create ad creatives, product photos, videos, CGI ads and 3D visuals faster and at lower cost than traditional shoots, and we run them in performance marketing campaigns.",
        "intro": "AI lets a local brand produce the kind of creative that used to need a studio and a large budget. We combine AI tools with our own design and editing team, so the result looks like your brand and is ready for Instagram, Facebook, YouTube and Google Ads.",
        "included": [
            ("AI ad creatives", "Many versions of an ad in different styles and formats, so campaigns can test more ideas and find winners faster."),
            ("AI product photography", "Product photos in new settings, seasons and styles without a new photo shoot."),
            ("AI video and reels", "Short videos, reels and explainers made with AI and finished by our editors."),
            ("CGI ads", "Eye-catching CGI and 3D-style ads that stop people scrolling."),
            ("AI 3D modeling", "3D product views for e-commerce and catalogues."),
            ("AI in performance marketing", "AI creative tested inside Google Ads and Meta Ads campaigns, measured on leads and sales."),
        ],
        "faq": [
            ("What is AI marketing?",
             "AI marketing uses artificial intelligence tools to create content, test ads and improve campaigns. For most businesses it means more ad creative, made faster and for less, and quicker learning about what works."),
            ("Will AI content look fake?",
             "Not when it is done carefully. Our designers and editors review and finish every piece so it matches your brand and looks natural."),
            ("Can you make AI videos and CGI ads for my brand?",
             "Yes. We create AI videos, reels and CGI ads for brands in Chhatrapati Sambhajinagar and across India."),
            ("Is AI content cheaper than a photo or video shoot?",
             "Usually yes, especially when you need many versions for ads or social media. For some work a real shoot is still better, and we will tell you which suits your goal."),
        ],
        "related": ["performance-marketing-agency-chhatrapati-sambhajinagar", "social-media-marketing-agency-aurangabad"],
    },
    {
        "slug": "website-development-company-aurangabad",
        "h1": "Website development company in Chhatrapati Sambhajinagar (Aurangabad)",
        "title": "Website Development Company in Chh. Sambhajinagar, Aurangabad | Top Edge Mediaworks",
        "desc": "Website development company in Chh. Sambhajinagar (Aurangabad): fast, mobile-first business websites, landing pages and custom software built to bring enquiries.",
        "service": "Website design and development",
        "answer": "Top Edge Mediaworks designs and builds business websites and landing pages in Aurangabad (Chhatrapati Sambhajinagar). Every site is mobile-first, fast, set up for Google and built to turn visitors into calls, WhatsApp messages and enquiries.",
        "intro": "Your website is where every ad, post and Google search ends up. If it is slow, hard to use on a phone or unclear about what you offer, people leave and call someone else. We build websites that load quickly, explain your business in seconds and make it easy to get in touch.",
        "included": [
            ("Business websites", "Clear pages for your services, work, team and contact details, written so customers and Google understand what you do."),
            ("Landing pages for ads", "Focused pages for Google Ads and Meta Ads campaigns, with one goal: an enquiry."),
            ("SEO built in", "Page titles, descriptions, headings, schema markup, a sitemap and fast loading are part of the build, not an extra."),
            ("Enquiry tracking", "Forms, WhatsApp and call buttons connected to Google Analytics and Meta Pixel, so you know where leads come from."),
            ("Updates and support", "Changes, new pages and content updates after launch, as part of our Premium plan or on request."),
        ],
        "faq": [
            ("How much does a website cost in Aurangabad?",
             "It depends on the number of pages, the features you need and whether you need content and photography. We give a fixed quote after a free consultation, so you know the cost before work starts."),
            ("Will my website work on mobile phones?",
             "Yes. Every site we build is designed for mobile first, because most of your visitors will find you on a phone."),
            ("Do you also bring traffic to the website?",
             "Yes. We can run SEO, Google Ads, Meta Ads and social media for the same website, so the site and the marketing work together."),
            ("Can you redesign my existing website?",
             "Yes. We review what works today, keep what ranks on Google and rebuild the rest so you do not lose existing visitors."),
        ],
        "related": ["seo-company-aurangabad", "digital-marketing-agency-aurangabad"],
    },
    {
        "slug": "seo-company-aurangabad",
        "h1": "SEO company in Chhatrapati Sambhajinagar (Aurangabad)",
        "title": "SEO Company in Chh. Sambhajinagar, Aurangabad: Local SEO | Top Edge Mediaworks",
        "desc": "SEO services in Aurangabad (Chhatrapati Sambhajinagar): local SEO, Google Business Profile, website SEO and content that brings customers from Google.",
        "service": "Search engine optimisation (SEO)",
        "answer": "Top Edge Mediaworks is an SEO company in Aurangabad (Chhatrapati Sambhajinagar). We help local businesses show up on Google Search and Google Maps through website SEO, Google Business Profile optimisation, reviews, local listings and helpful content.",
        "intro": "When someone in Chhatrapati Sambhajinagar searches for your service, the first places they see are the map results and the top few websites. SEO is how you earn those places without paying for every click.",
        "included": [
            ("Local SEO and Google Business Profile", "Setup and optimisation of your Google Business Profile: categories, services, photos, posts and a steady flow of genuine reviews."),
            ("Technical SEO", "Site speed, mobile usability, indexing, sitemaps, canonical URLs and schema markup, so Google can read every page."),
            ("On-page SEO", "Titles, descriptions, headings and content for each service and location you want to be found for."),
            ("Content and blog", "Answer-first articles that cover the questions your customers ask, which also helps you show up in AI answers."),
            ("Local listings and citations", "Consistent name, address and phone number on directories like JustDial and industry listings."),
            ("Monthly reporting", "Rankings, Google Search Console clicks, Google Business Profile calls and enquiries, every month."),
        ],
        "faq": [
            ("How long does SEO take to show results?",
             "Google Business Profile and quick technical fixes can show results within weeks. Ranking for competitive searches usually takes three to six months of steady work."),
            ("What is the difference between SEO and Google Ads?",
             "Google Ads brings visitors as soon as you pay, and stops when you stop. SEO takes longer but keeps bringing visitors without a cost per click. Most businesses do best with both. Read our guide on SEO vs PPC for more."),
            ("Do you optimise Google Business Profile?",
             "Yes. For local businesses it is often the biggest source of calls, because it decides whether you appear in the map results."),
            ("Do you guarantee the first position on Google?",
             "No honest agency can guarantee a position, because Google decides rankings. We focus on the work that moves rankings and report on the results every month."),
        ],
        "related": ["digital-marketing-agency-aurangabad", "website-development-company-aurangabad"],
    },
    {
        "slug": "social-media-marketing-agency-aurangabad",
        "h1": "Social media marketing agency in Chhatrapati Sambhajinagar (Aurangabad)",
        "title": "Social Media Marketing Agency in Chh. Sambhajinagar, Aurangabad | Top Edge Mediaworks",
        "desc": "Social media marketing in Aurangabad (Chhatrapati Sambhajinagar): content calendars, reels, posts and Meta ads for Instagram, Facebook and LinkedIn.",
        "service": "Social media marketing and management",
        "answer": "Top Edge Mediaworks is a social media marketing agency in Aurangabad (Chhatrapati Sambhajinagar). We plan, create and post content for Instagram, Facebook and LinkedIn, manage your community and run Meta ads that turn followers into enquiries.",
        "intro": "Your customers check your Instagram before they call. A page that posts regularly, looks professional and answers messages quickly builds trust before the first conversation.",
        "included": [
            ("Content calendar", "A monthly plan of posts, reels and stories built around your offers, seasons and local events."),
            ("Content creation", "Design, copywriting, photography, video production and AI visuals in your brand style."),
            ("Reels and video", "Short videos and reels, from planning and shooting to editing, made for each platform."),
            ("Community management", "Replies to comments and messages, so no enquiry is left waiting."),
            ("Meta ads", "Facebook and Instagram ad campaigns that reach people in Chhatrapati Sambhajinagar and bring leads, not just likes."),
            ("Influencer marketing", "Partnerships with local creators that suit your brand and audience."),
        ],
        "faq": [
            ("Which social media platforms should my business use?",
             "Most local businesses do best on Instagram and Facebook, with LinkedIn for business-to-business services. We recommend platforms based on where your customers spend time."),
            ("How often should we post?",
             "Consistency matters more than volume. A steady rhythm of a few quality posts and reels each week usually beats daily posting that drops off."),
            ("Do you also run Facebook and Instagram ads?",
             "Yes. Organic content builds trust, and Meta ads bring that content to new people who are likely to become customers."),
            ("What results have you delivered?",
             "Our case studies include Jaju's Professional Academy, where social media management on Instagram and Facebook increased engagement by 75%."),
        ],
        "related": ["digital-marketing-agency-aurangabad", "advertising-agency-aurangabad"],
    },
    {
        "slug": "advertising-agency-aurangabad",
        "h1": "Advertising agency in Chhatrapati Sambhajinagar (Aurangabad)",
        "title": "Advertising Agency in Chh. Sambhajinagar, Aurangabad: Digital, Print & Outdoor",
        "desc": "Advertising agency in Aurangabad (Chhatrapati Sambhajinagar) for Google Ads, Meta Ads, newspaper, hoardings, standees, rickshaw, radio and TV advertising.",
        "service": "Digital, print and outdoor advertising",
        "answer": "Top Edge Mediaworks is an advertising agency in Aurangabad (Chhatrapati Sambhajinagar) that plans and runs both digital and traditional advertising: Google Ads and Meta Ads, plus newspaper ads, inserts, standees, banners, hoardings, rickshaw ads, radio and TV.",
        "intro": "The right mix of channels depends on who you want to reach. A new clinic, a coaching institute and a builder launching a project all need different media. We plan the mix, create the ads and track what each channel brings in.",
        "included": [
            ("Google Ads", "Search, display and YouTube campaigns that reach people actively looking for your service."),
            ("Meta Ads", "Facebook and Instagram campaigns targeted by location, interests and behaviour."),
            ("Print advertising", "Newspaper advertisements and inserts designed to stand out and drive calls."),
            ("Outdoor advertising", "Hoardings, banners, standees and rickshaw advertising across the city."),
            ("Radio and TV", "Scripts, production and placement for radio and TV advertisements."),
            ("Creative and campaign design", "One campaign idea carried across every channel, so your brand looks and sounds the same everywhere."),
        ],
        "faq": [
            ("Is digital or print advertising better for my business?",
             "It depends on your audience. Digital ads are easier to target and measure, while print and outdoor ads build local visibility quickly. Many local businesses get the best results from a mix of both."),
            ("Can you manage our Google Ads and Meta Ads?",
             "Yes. We set up tracking, write and design the ads, manage budgets and report on leads and cost per lead."),
            ("Do you design the ads as well?",
             "Yes. Our team creates the design, copy, photos and video for every channel."),
            ("How do you measure advertising results?",
             "For digital ads we track enquiries, calls and cost per lead. For print and outdoor we use dedicated phone numbers, WhatsApp links or offer codes so you can see which channel brought each customer."),
        ],
        "related": ["social-media-marketing-agency-aurangabad", "digital-marketing-agency-aurangabad"],
    },
]

CITY_LINK_NAMES = {
    "performance-marketing-agency-chhatrapati-sambhajinagar": "Performance marketing agency in Chh. Sambhajinagar",
    "ai-marketing-agency-chhatrapati-sambhajinagar": "AI marketing agency in Chh. Sambhajinagar",
    "website-development-company-aurangabad": "Website development company in Chh. Sambhajinagar",
    "digital-marketing-agency-aurangabad": "Digital marketing agency in Chh. Sambhajinagar (Aurangabad)",
    "seo-company-aurangabad": "SEO company in Chh. Sambhajinagar",
    "social-media-marketing-agency-aurangabad": "Social media marketing agency in Chh. Sambhajinagar",
    "advertising-agency-aurangabad": "Advertising agency in Chh. Sambhajinagar",
}


def faq_schema(items):
    return {"@context": "https://schema.org", "@type": "FAQPage",
            "mainEntity": [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}}
                           for q, a in items]}


def service_schema(name, desc, url):
    return {"@context": "https://schema.org", "@type": "Service", "name": name, "description": desc,
            "serviceType": name, "url": SITE + url, "provider": BIZ,
            "areaServed": [{"@type": "City", "name": "Chhatrapati Sambhajinagar"},
                           {"@type": "City", "name": "Aurangabad"}, {"@type": "Country", "name": "India"}]}


def build_city_page(spec, before, after):
    url = "/" + spec["slug"]
    crumbs = B.breadcrumb([("Home", "/"), ("Services", "/service"), (spec["h1"], url)])
    extra = (B.ld(B.business_schema()) + B.ld(service_schema(spec["service"], spec["desc"], url))
             + B.ld(faq_schema(spec["faq"])) + B.ld(crumbs) + B.ARTICLE_CSS)
    head = B.clean_head(before, spec["title"], spec["desc"], url, extra=extra)
    inc = "\n".join(f"          <h3>{B.esc(t)}</h3>\n          <p>{B.esc(d)}</p>" for t, d in spec["included"])
    faq = "\n".join(f"          <h3>{B.esc(q)}</h3>\n          <p>{B.esc(a)}</p>" for q, a in spec["faq"])
    related = " &middot; ".join(f'<a href="/{s}">{CITY_LINK_NAMES[s]}</a>' for s in spec["related"])
    main = f"""<main class="main-wrapper">
  <div class="padding-global">
    <div class="container-large">
      <div class="padding-section-large">
        <article class="blog-article">
          <p class="blog-meta"><a href="/">Home</a> &middot; <a href="/service">Services</a> &middot; Aurangabad</p>
          <h1>{B.esc(spec["h1"])}</h1>
          <p class="blog-meta">{BRAND_NAME} &middot; Samarth Nagar, Chhatrapati Sambhajinagar</p>
          <p><strong>{B.esc(spec["answer"])}</strong></p>
          <p>{B.esc(spec["intro"])}</p>
          <h2>What is included</h2>
{inc}
          <h2>Who we work with</h2>
          <p>We work with local and growing businesses across Chhatrapati Sambhajinagar and India, including coaching institutes, clinics, builders and real estate, restaurants, bakeries and retail. See our <a href="/cases">case studies</a> for Jaju's Professional Academy, a hair transplant and cosmetic clinic, Karwa Constructions and Baker's Lounge.</p>
          <h2>How we work</h2>
          <ol>
            <li><strong>Free consultation:</strong> we learn about your business, your customers and your competitors.</li>
            <li><strong>Plan and quote:</strong> a clear plan with deliverables, timelines and a fixed monthly or project price.</li>
            <li><strong>Build and launch:</strong> we create, set up tracking and go live.</li>
            <li><strong>Report and improve:</strong> regular reports on enquiries and results, and improvements every month.</li>
          </ol>
          <h2>Questions</h2>
{faq}
          <h2>Related services</h2>
          <p>{related} &middot; <a href="/packages">Plans and packages</a></p>
          <div class="blog-cta">
            <p><strong>Talk to us about your business</strong></p>
            <p><a href="/contact">Book a free consultation &rarr;</a> &nbsp;or&nbsp; <a href="{WHATSAPP}">message us on WhatsApp</a> &nbsp;or call <a href="tel:{B.PHONE}">+91 89833 34443</a></p>
          </div>
        </article>
      </div>
    </div>
  </div>
</main>"""
    (ROOT / f"{spec['slug']}.html").write_text(head + main + after, encoding="utf-8")


# ---------------------------------------------------------------- home + services content

HOME_FAQ = [
    ("What does Top Edge Mediaworks do?",
     "Top Edge Mediaworks is a brand management and digital marketing agency. We run SEO, Google Ads and Meta Ads, social media management, content and video production, branding, websites, AI content, and print and outdoor advertising."),
    ("Where is Top Edge Mediaworks located?",
     "We are based in Samarth Nagar, Aurangabad (Chhatrapati Sambhajinagar), Maharashtra, and work with businesses across India. The agency was founded by Suyog Rathi in 2018."),
    ("Which businesses do you work with?",
     "Local and growing businesses, including coaching institutes, clinics, builders and real estate, restaurants, bakeries and retail. Our case studies include Jaju's Professional Academy, Karwa Constructions and Baker's Lounge."),
    ("Do you offer AI marketing, performance marketing and website development in Chhatrapati Sambhajinagar?",
     "Yes. These are our three core services in Chh. Sambhajinagar (Aurangabad): AI ad creatives and content, performance marketing on Google Ads and Meta Ads, and website development."),
    ("How much does digital marketing cost?",
     "It depends on the services and your ad budget. We offer Starter, Growth and Premium plans and give a clear quote after a free consultation."),
    ("How quickly will I see results?",
     "Paid ads on Google and Meta can bring enquiries within the first weeks. SEO builds more slowly and usually shows strong results in three to six months."),
    ("How do I get started?",
     "Book a free consultation on our contact page, call +91 89833 34443 or message us on WhatsApp."),
]

SERVICES = [
    ("Performance marketing", "Google Ads and Facebook and Instagram ads built around enquiries and sales. We set up conversion tracking, test new ads every week and report on leads and cost per lead.", "performance-marketing-agency-chhatrapati-sambhajinagar"),
    ("SEO and local search", "Website SEO, Google Business Profile optimisation, reviews and local listings, so customers find you on Google Search and Google Maps.", "seo-company-aurangabad"),
    ("Social media management", "Content calendars, posts, reels, stories and community management for Instagram, Facebook and LinkedIn.", "social-media-marketing-agency-aurangabad"),
    ("Content and video production", "Blog writing, copywriting, photography, video and reels that inform and persuade your audience.", None),
    ("Brand strategy and design", "Logo design, brand identity, brand messaging and market positioning, so your business looks and sounds like one brand everywhere.", None),
    ("Website and software development", "Fast, mobile-first websites, landing pages and custom software built to turn visitors into customers.", "website-development-company-aurangabad"),
    ("AI content creation", "AI product photos, AI video and 3D visuals that cut production time and cost for campaigns and e-commerce.", "ai-marketing-agency-chhatrapati-sambhajinagar"),
    ("Print and outdoor advertising", "Newspaper ads and inserts, standees, banners, hoardings, rickshaw advertising, radio and TV.", "advertising-agency-aurangabad"),
    ("Influencer marketing", "Partnerships with creators who suit your brand, planned and measured like any other campaign.", None),
]

SERVICE_FAQ = [
    ("What is the difference between SEO and paid ads?",
     "Paid ads on Google and Meta bring visitors as soon as they go live and stop when the budget stops. SEO takes longer but keeps bringing visitors without paying per click. Most businesses use both."),
    ("Do you manage Google Business Profile?",
     "Yes. We set up and optimise your Google Business Profile, add services and photos, post updates and help you collect genuine reviews."),
    ("Do you handle print and outdoor advertising?",
     "Yes. Besides digital marketing we plan and design newspaper ads, inserts, standees, banners, hoardings, rickshaw ads, radio and TV advertising."),
    ("Can you build our website too?",
     "Yes. We design and develop websites and landing pages, with SEO and enquiry tracking built in."),
    ("Which plan is right for my business?",
     "Starter suits small businesses building an online presence, Growth adds video and performance marketing, and Premium adds Google and YouTube profile management, website updates and advanced SEO. We recommend a plan after a free consultation."),
]

SECTION_STYLE = "font-size: clamp(1.6rem, 4vw, 2.4rem); line-height: 1.2; text-transform: none;"
P_STYLE = "font-size: 1.05rem; line-height: 1.7;"
LINK_STYLE = "color: #e56f40; text-decoration: underline;"


def faq_html(items, heading):
    rows = "\n".join(
        f"""                  <details class="te-faq-item">
                    <summary>{B.esc(q)}</summary>
                    <p style="{P_STYLE}">{B.esc(a)}</p>
                  </details>""" for q, a in items)
    return f"""        <section class="section-faq">
          <div class="padding-global">
            <div class="container-large">
              <div class="padding-section-medium" style="max-width: 52rem;">
                <h2 style="{SECTION_STYLE}">{heading}</h2>
{rows}
              </div>
            </div>
          </div>
        </section>
"""


FAQ_CSS = """
  <style>
    .te-faq-item { border-bottom: 1px solid rgba(255,255,255,0.15); padding: 1.1rem 0; }
    .te-faq-item summary { cursor: pointer; font-size: 1.15rem; font-weight: 500; list-style: none; position: relative; padding-right: 2rem; }
    .te-faq-item summary::-webkit-details-marker { display: none; }
    .te-faq-item summary::after { content: "+"; position: absolute; right: 0; top: 0; color: #e56f40; font-size: 1.4rem; line-height: 1; }
    .te-faq-item[open] summary::after { content: "\\2212"; }
    .te-faq-item p { margin: 0.75rem 0 0; opacity: 0.85; }
    .te-service-grid { display: grid; grid-template-columns: repeat(auto-fit, minmax(16rem, 1fr)); gap: 1.5rem 2.5rem; margin-top: 2rem; }
    .te-service-grid h3 { font-size: 1.25rem; text-transform: none; margin-bottom: 0.5rem; }
    .te-service-grid p { font-size: 1rem; line-height: 1.65; opacity: 0.85; margin: 0; }
    .te-service-grid a { color: #e56f40; text-decoration: underline; font-size: 0.95rem; }
    .te-city-links a { color: #e56f40; text-decoration: underline; }
  </style>"""


def services_section():
    cards = []
    for name, desc, slug in SERVICES:
        link = f'\n                    <p style="margin-top: 0.5rem;"><a href="/{slug}">{CITY_LINK_NAMES[slug]} &rarr;</a></p>' if slug else ""
        cards.append(f"""                  <div>
                    <h3>{B.esc(name)}</h3>
                    <p>{B.esc(desc)}</p>{link}
                  </div>""")
    cards = "\n".join(cards)
    return f"""        <section class="section-services-detail">
          <div class="padding-global">
            <div class="container-large">
              <div class="padding-section-medium">
                <h2 style="{SECTION_STYLE}">Everything we do, in one place</h2>
                <p style="{P_STYLE} max-width: 52rem;">{BRAND_NAME} is a full-service brand management and digital marketing agency in Aurangabad (Chhatrapati Sambhajinagar). One team plans and runs your ads, SEO, social media, content, website and offline advertising, so every channel works towards the same goal: more customers.</p>
                <div class="te-service-grid">
{cards}
                </div>
                <p style="{P_STYLE} margin-top: 2rem;">Compare our <a href="/packages" style="{LINK_STYLE}">Starter, Growth and Premium plans</a> or <a href="/contact" style="{LINK_STYLE}">book a free consultation</a>.</p>
              </div>
            </div>
          </div>
        </section>
"""


def service_list_schema():
    items = []
    for i, (name, desc, slug) in enumerate(SERVICES, 1):
        svc = {"@type": "Service", "name": name, "description": desc, "provider": BIZ,
               "areaServed": {"@type": "Country", "name": "India"}}
        if slug:
            svc["url"] = f"{SITE}/{slug}"
        items.append({"@type": "ListItem", "position": i, "item": svc})
    return {"@context": "https://schema.org", "@type": "ItemList", "name": "Services by Top Edge Mediaworks",
            "itemListElement": items}


def city_links_section():
    links = "\n".join(f'                  <li><a href="/{s}">{n}</a></li>' for s, n in CITY_LINK_NAMES.items())
    return f"""        <section class="section-city-links">
          <div class="padding-global">
            <div class="container-large">
              <div class="padding-section-small te-city-links" style="max-width: 52rem;">
                <h2 style="{SECTION_STYLE}">Our services in Chhatrapati Sambhajinagar (Aurangabad)</h2>
                <ul style="{P_STYLE}">
{links}
                </ul>
              </div>
            </div>
          </div>
        </section>
"""


# ---------------------------------------------------------------- helpers

def put_block(s, name, content, before_tag="</main>"):
    """Insert content between <!-- build:name --> markers, replacing any earlier copy."""
    s = re.sub(rf"\s*<!-- build:{name} -->.*?<!-- /build:{name} -->\n?", "\n", s, flags=re.S)
    i = s.find(before_tag)
    if i == -1:
        raise SystemExit(f"{before_tag} not found for block {name}")
    return s[:i] + f"        <!-- build:{name} -->\n" + content + f"        <!-- /build:{name} -->\n    " + s[i:]


def put_head_block(s, name, content):
    s = re.sub(rf"\s*<!-- build:{name} -->.*?<!-- /build:{name} -->", "", s, flags=re.S)
    i = s.find("</head>")
    return s[:i] + f"  <!-- build:{name} -->{content}\n  <!-- /build:{name} -->\n" + s[i:]


def drop_schema(s, types):
    def repl(m):
        try:
            d = json.loads(m.group(1))
        except ValueError:
            return m.group(0)
        return "" if isinstance(d, dict) and d.get("@type") in types else m.group(0)
    return re.sub(r'\s*<script type="application/ld\+json">(.*?)</script>', repl, s, flags=re.S)


def page_schema(kind, name, url, extra=None):
    d = {"@context": "https://schema.org", "@type": kind, "name": name, "url": SITE + url,
         "isPartOf": {"@id": SITE + "/#website"}, "about": BIZ, "inLanguage": "en-IN"}
    if extra:
        d.update(extra)
    return d


# ---------------------------------------------------------------- per-page work

def update_home(s):
    s = drop_schema(s, {"FAQPage", "Service"})
    s = put_block(s, "faq", faq_html(HOME_FAQ, "Questions people ask us") + city_links_section())
    schema = B.ld(faq_schema(HOME_FAQ)) + FAQ_CSS
    return put_head_block(s, "schema", schema)


def update_services(s):
    s = drop_schema(s, {"FAQPage", "Service", "ComparisonChart"})
    s = put_block(s, "services", services_section() + faq_html(SERVICE_FAQ, "Questions about our services"))
    schema = B.ld(service_list_schema()) + B.ld(faq_schema(SERVICE_FAQ)) + FAQ_CSS
    return put_head_block(s, "schema", schema)


def update_about(s):
    person = {"@context": "https://schema.org", "@type": "Person", "@id": SITE + "/about#suyog-rathi",
              "name": "Suyog Rathi", "jobTitle": "Founder", "image": SITE + "/suyog.jpg",
              "worksFor": BIZ}
    schema = (B.ld(page_schema("AboutPage", "About Top Edge Mediaworks", "/about"))
              + B.ld(B.business_schema()) + B.ld(person))
    return put_head_block(s, "schema", schema)


def update_contact(s):
    schema = B.ld(page_schema("ContactPage", "Contact Top Edge Mediaworks", "/contact")) + B.ld(B.business_schema())
    return put_head_block(s, "schema", schema)


POST_SERVICE = {
    "google-ads-vs-meta-ads": "performance-marketing-agency-chhatrapati-sambhajinagar",
    "how-to-start-google-ads": "performance-marketing-agency-chhatrapati-sambhajinagar",
    "meta-ads-tutorial": "performance-marketing-agency-chhatrapati-sambhajinagar",
    "performance-marketing-roi": "performance-marketing-agency-chhatrapati-sambhajinagar",
    "lead-generation-funnel": "performance-marketing-agency-chhatrapati-sambhajinagar",
    "seo-vs-ppc": "seo-company-aurangabad",
    "seo-checklist-2026": "seo-company-aurangabad",
    "ai-image-generation": "ai-marketing-agency-chhatrapati-sambhajinagar",
    "ai-video-generation": "ai-marketing-agency-chhatrapati-sambhajinagar",
    "ai-3d-modeling-ecommerce": "ai-marketing-agency-chhatrapati-sambhajinagar",
    "video-content-without-budget": "ai-marketing-agency-chhatrapati-sambhajinagar",
    "website-vs-mobile-app": "website-development-company-aurangabad",
    "social-media-strategy-2026": "social-media-marketing-agency-aurangabad",
    "influencer-marketing-roi": "social-media-marketing-agency-aurangabad",
    "best-agency-aurangabad": "digital-marketing-agency-aurangabad",
}


def add_service_link(s, slug):
    target = POST_SERVICE.get(slug)
    s = re.sub(r"\s*<!-- build:svc -->.*?<!-- /build:svc -->", "", s, flags=re.S)
    if not target:
        return s
    block = (f'\n          <!-- build:svc --><p>Want this done for your business? See our '
             f'<a href="/{target}">{CITY_LINK_NAMES[target]}</a> page.</p><!-- /build:svc -->')
    i = s.find('<div class="blog-cta">')
    return s if i == -1 else s[:i] + block.lstrip("\n") + "\n          " + s[i:]


def update_blog_posts(s):
    # Make the posts' publisher point at the one business entity.
    return s.replace('"publisher": {"@type": "Organization", "name": "Top Edge MediaWorks"',
                     '"publisher": {"@type": "Organization", "@id": "' + SITE + '/#business", "name": "Top Edge MediaWorks"')


# ---------------------------------------------------------------- site-wide fixes

ALT_FIXES = {
    "Alternate Logo – Markething Webflow Template": "Top Edge Mediaworks logo",
    "Logo Icon – Markething Webflow Template": "",
    "Close Icon – Markething Webflow Template": "Close",
    "Icon – Markething Webflow Template": "",
    "Image – Markething Webflow Template": "Top Edge Mediaworks marketing work",
}


def clean_links(s):
    pages = "|".join(sorted(MAIN_PAGES, key=len, reverse=True))

    def repl(m):
        page, frag = m.group(2), m.group(3) or ""
        return f'href="{"/" if page == "index" else "/" + page}{frag}"'
    s = re.sub(rf'href="(\./|/)?({pages})\.html(#[^"]*)?"', repl, s)
    # Blog posts linked by file name
    s = re.sub(r'href="(?:\./|/)?blog-([a-z0-9-]+)\.html"',
               lambda m: f'href="/blog/{m.group(1)}"' if m.group(1) in B.SLUGS else m.group(0), s)
    return s


def fix_contact_links(s):
    # Phone numbers shown in a link that goes nowhere
    s = re.sub(r'<a href="#"((?:(?!</a>).)*?8983334443)', r'<a href="tel:+918983334443"\1', s, flags=re.S)
    s = s.replace('href="https://www.google.com/maps"', f'href="{MAPS}" target="_blank" rel="noopener"')
    s = re.sub(r'href="https://(?:www\.)?instagram\.com/"', f'href="{B.SAME_AS[0]}" target="_blank" rel="noopener"', s)
    return s


def speed_attrs(s):
    def img(m):
        tag = m.group(0)
        if "decoding=" not in tag:
            tag = tag.replace("<img ", '<img decoding="async" ', 1)
        return tag
    s = re.sub(r"<img\b[^>]*>", img, s)
    s = re.sub(r"<video(?![^>]*preload)", '<video preload="metadata"', s)
    return s


def webp_for(src):
    """Return the WebP path for a local image, creating it when worth it."""
    path = ROOT / src
    if not path.exists() or path.suffix.lower() not in (".png", ".jpg", ".jpeg"):
        return None
    if path.stat().st_size < 40_000:
        return None
    out = path.with_suffix(".webp")
    if not out.exists() or out.stat().st_mtime < path.stat().st_mtime:
        im = Image.open(path)
        im = im.convert("RGBA") if im.mode in ("P", "LA", "RGBA") else im.convert("RGB")
        max_w = 800 if path.name == "logo.png" else 1600
        if im.width > max_w:
            im = im.resize((max_w, round(im.height * max_w / im.width)), Image.LANCZOS)
        im.save(out, "WEBP", quality=80, method=6)
    if out.stat().st_size >= path.stat().st_size:
        return None
    return str(out.relative_to(ROOT))


def use_webp(s):
    def repl(m):
        attr, src = m.group(1), m.group(2)
        if src.startswith(("http", "data:")):
            return m.group(0)
        clean = src.lstrip("./").lstrip("/")
        w = webp_for(clean)
        if not w:
            return m.group(0)
        prefix = "/" if src.startswith("/") else ("./" if src.startswith("./") else "")
        return f'{attr}="{prefix}{w}"'
    return re.sub(r'(?<![\w-])(src)="([^"]+\.(?:png|jpe?g))"', repl, s, flags=re.I)


def sitewide(path):
    s = path.read_text(encoding="utf-8")
    for old, new in ALT_FIXES.items():
        s = s.replace(f'alt="{old}"', f'alt="{new}"')
    s = clean_links(s)
    s = fix_contact_links(s)
    s = speed_attrs(s)
    s = use_webp(s)
    s = s.replace('content="' + SITE + '/dd.jpeg"', 'content="' + SITE + '/dd.jpeg"')  # og image stays jpeg
    path.write_text(s, encoding="utf-8")


def noindex(name):
    p = ROOT / name
    s = p.read_text(encoding="utf-8")
    if 'name="robots"' not in s:
        s = re.sub(r"<head>", '<head>\n  <meta name="robots" content="noindex">', s, count=1)
        p.write_text(s, encoding="utf-8")


# ---------------------------------------------------------------- files

def write_sitemap(index):
    urls = [("/", "1.0"), ("/service", "0.9"), ("/" + B.LOCAL_SLUG, "0.9")]
    urls += [("/" + c["slug"], "0.9") for c in CITY_PAGES]
    urls += [("/about", "0.8"), ("/packages", "0.8"), ("/contact", "0.8"), ("/cases", "0.7")]
    urls += [(f"/cases-details-{i}", "0.6") for i in range(1, 5)]
    urls += [("/gallery", "0.5"), ("/blog", "0.7")]
    urls += [(f"/blog/{slug}", "0.6") for slug, *_ in index]
    body = "\n".join(f"  <url>\n    <loc>{SITE}{u}</loc>\n    <lastmod>{TODAY}</lastmod>\n    <priority>{p}</priority>\n  </url>"
                     for u, p in urls)
    (ROOT / "sitemap.xml").write_text(
        '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'
        + body + "\n</urlset>\n", encoding="utf-8")
    return urls


ROBOTS = f"""# Search engines and AI assistants are welcome to read and cite this site.
User-agent: *
Allow: /
Disallow: /zohoverify/
Disallow: /blog-details

# AI search and answer engines
User-agent: OAI-SearchBot
Allow: /

User-agent: ChatGPT-User
Allow: /

User-agent: GPTBot
Allow: /

User-agent: ClaudeBot
Allow: /

User-agent: Claude-User
Allow: /

User-agent: Claude-SearchBot
Allow: /

User-agent: PerplexityBot
Allow: /

User-agent: Perplexity-User
Allow: /

User-agent: Google-Extended
Allow: /

User-agent: Applebot-Extended
Allow: /

User-agent: Bingbot
Allow: /

Sitemap: {SITE}/sitemap.xml
"""


def write_llms(index):
    posts = "\n".join(f"- [{t}]({SITE}/blog/{slug}): {B.DESCRIPTIONS.get(slug, '')}" for slug, t, *_ in index)
    cities = "\n".join(f"- [{n}]({SITE}/{s})" for s, n in CITY_LINK_NAMES.items())
    services = "\n".join(f"- **{n}:** {d}" for n, d, _ in SERVICES)
    text = f"""# Top Edge Mediaworks

> Top Edge Mediaworks (Top Edge MediaWorks) is a brand management and digital marketing agency in Aurangabad (Chhatrapati Sambhajinagar), Maharashtra, India. Founded by Suyog Rathi in 2018, it runs performance marketing, SEO, social media, content, branding, websites, AI content and print and outdoor advertising for businesses across India.

## Key facts
- Name: Top Edge Mediaworks (also written Top Edge MediaWorks); Google site name: Top Edge Mediaworks - Digital Marketing Agency
- Type: Digital marketing, advertising and brand management agency
- Founded: 2018, by Suyog Rathi (founder)
- Location: Samarth Nagar, Aurangabad (Chhatrapati Sambhajinagar), Maharashtra, India
- Serves: Businesses in Chhatrapati Sambhajinagar and across India
- Phone and WhatsApp: +91 89833 34443
- Email: {EMAIL}
- Website: {SITE}/
- Instagram: {B.SAME_AS[0]}

## Services
{services}

## Plans
Starter, Growth and Premium plans: {SITE}/packages

## Case studies
- [Jaju's Professional Academy]({SITE}/cases-details-1): social media management on Instagram and Facebook; 75% increase in engagement
- [Hair transplant and cosmetic clinic]({SITE}/cases-details-2)
- [Karwa Constructions]({SITE}/cases-details-3)
- [Baker's Lounge]({SITE}/cases-details-4)

## Pages
- [Home]({SITE}/)
- [Services]({SITE}/service)
- [About]({SITE}/about)
- [Contact]({SITE}/contact)
{cities}

## Guides
{posts}
"""
    (ROOT / "llms.txt").write_text(text, encoding="utf-8")


# ---------------------------------------------------------------- run

def run(index, before, after):
    for spec in CITY_PAGES:
        build_city_page(spec, before, after)

    edits = {"index.html": update_home, "service.html": update_services,
             "about.html": update_about, "contact.html": update_contact}
    for name, fn in edits.items():
        p = ROOT / name
        p.write_text(fn(p.read_text(encoding="utf-8")), encoding="utf-8")

    for slug, *_ in index:
        p = ROOT / f"blog-{slug}.html"
        p.write_text(add_service_link(update_blog_posts(p.read_text(encoding="utf-8")), slug), encoding="utf-8")

    # Website entity on the home page gets an @id the other pages can point to.
    p = ROOT / "index.html"
    s = p.read_text(encoding="utf-8")
    s = s.replace('"@type": "WebSite", "name"', '"@type": "WebSite", "@id": "' + SITE + '/#website", "name"', 1) \
        if '"@id": "' + SITE + '/#website"' not in s else s
    p.write_text(s, encoding="utf-8")

    noindex("carousel.html")

    skip = {"google23408d2f663cd3a8.html"}
    for path in sorted(ROOT.glob("*.html")):
        if path.name not in skip:
            sitewide(path)

    write_sitemap(index)
    (ROOT / "robots.txt").write_text(ROBOTS, encoding="utf-8")
    write_llms(index)
