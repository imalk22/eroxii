"""Writes the SEO head tags for every page, the /work/<project> case-study pages, sitemap.xml and robots.txt.

Edit PAGES below, then run:  python tools/seo.py   (safe to re-run: it replaces its own block)
Titles: keep under ~60 characters. Descriptions: 120-160 characters.
"""
import datetime, html, json, pathlib, re, sys
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from guides import GUIDES  # noqa: E402

ROOT = pathlib.Path(__file__).resolve().parent.parent
SITE = "https://www.eroxii.space"
OG_IMAGE = f"{SITE}/images/og-image.jpg"
START, END = "<!-- seo:start -->", "<!-- seo:end -->"

# file: (title, description, index in search?, sitemap priority)
PAGES = {
    "index.html": ("Eroxii | Web Design & Digital Marketing Agency, Worldwide",
                   "Eroxii is a web design and digital marketing agency for businesses worldwide: websites, Facebook ads, social media, HR systems, POS and apps. Free quote.", True, "1.0"),
    "services.html": ("Web Design, Facebook Ads & Social Media Services | Eroxii",
                      "Facebook & Instagram ads, social media, graphic design, websites, HR systems, POS and mobile apps for businesses in any country. Get a free quote.", True, "0.9"),
    "hr-suite.html": ("HR & Attendance System for Small Businesses | Eroxii",
                      "Mobile clock-in, leave approvals, staff tasks, onboarding, reviews and payroll-ready reports in one HR system. Try the free live demo, no sign-up.", True, "0.9"),
    "work.html": ("Portfolio: Websites, Ads & Branding | Eroxii",
                  "Websites, web tools, POS systems, Facebook ad campaigns, branding and AI creatives built by Eroxii for clients in Sri Lanka and around the world.", True, "0.8"),
    "about.html": ("About Eroxii | Global Digital Studio, Based in Sri Lanka",
                   "Meet the Eroxii team: designers, developers and marketers based in Colombo, Sri Lanka, working remotely with businesses worldwide since 2021.", True, "0.7"),
    "how-we-work.html": ("How We Work Remotely With Clients Worldwide | Eroxii",
                         "How Eroxii runs projects in any time zone: clear scope, weekly updates on WhatsApp, Zoom or email, a launch checklist and support after launch.", True, "0.6"),
    "contact.html": ("Contact Eroxii | Free Quote for Websites & Ads, Worldwide",
                     "Get a free quote for web design, Facebook ads, social media or a POS system, wherever you are. WhatsApp +94 77 973 0549 or email eroxiilk@gmail.com.", True, "0.8"),
    "terms.html": ("Terms of Service | Eroxii", "The terms for using the Eroxii website and working with the Eroxii studio: quotes, payment, revisions, ownership and liability.", True, "0.2"),
    "privacy.html": ("Privacy Policy | Eroxii", "How Eroxii collects, uses and protects your information, including your rights under Sri Lanka's Personal Data Protection Act, No. 9 of 2022.", True, "0.2"),
    "guides.html": ("Guides for Business Owners: Websites, HR & Ads | Eroxii",
                    "Free, practical guides on website costs in Sri Lanka, staff attendance systems, Facebook ads for small businesses and more.", True, "0.8"),
    "project.html": ("Case study | Eroxii", "Project case study by Eroxii.", False, None),  # template for /work/<slug>
    "quote.html": ("Quotation | Eroxii", "Create an Eroxii quotation or invoice.", False, None),
    "404.html": ("Page not found | Eroxii", "This page could not be found.", False, None),
}

# Shorter search titles where the on-page H1 is long
GUIDE_TITLES = {
    "website-cost-sri-lanka": "Website Cost in Sri Lanka (2027 Guide) | Eroxii",
    "staff-attendance-system": "Staff Attendance Systems for Small Businesses | Eroxii",
    "facebook-ads-small-business": "Facebook Ads for Small Businesses: Starter Plan | Eroxii",
}
for _g in GUIDES:
    PAGES[f"guides/{_g['slug']}.html"] = (GUIDE_TITLES.get(_g["slug"], f"{_g['title']} | Eroxii"), _g["desc"], True, "0.7")
GUIDE_BY_FILE = {f"guides/{g['slug']}.html": g for g in GUIDES}

slug = lambda t: re.sub(r"^-|-$", "", re.sub(r"[^a-z0-9]+", "-", t.lower().replace("&", "and")))  # same as slug() in data.js


def projects():
    src = (ROOT / "assets/data.js").read_text(encoding="utf-8").split("const PROJECTS=[", 1)[1].split("];", 1)[0]
    return [{"t": t, "k": k, "d": d, "slug": slug(t)} for t, k, d in
            re.findall(r'\{t:"([^"]+)",k:"([^"]+)".*?\bd:"([^"]+)"', src, flags=re.S)]


PROJECT_BY_FILE = {}
for _p in projects():
    f = f"work/{_p['slug']}.html"
    PROJECT_BY_FILE[f] = _p
    _desc = _p["d"]
    for _extra in (f" A {_p['k'].lower()} case study by Eroxii, with the tools and tech behind it.", f" A {_p['k'].lower()} case study by Eroxii.", " An Eroxii case study."):
        if len(_desc) < 110 and len(_desc + _extra) <= 160:
            _desc += _extra
    _title = f"{_p['t']}: {_p['k']} | Eroxii"
    PAGES[f] = (_title if len(_title) <= 60 else f"{_p['t']} Case Study | Eroxii", _desc, True, "0.6")

CRUMB_NAMES = {"services.html": "Services", "hr-suite.html": "HR Suite", "work.html": "Work", "about.html": "About us",
               "how-we-work.html": "How we work", "contact.html": "Contact", "terms.html": "Terms", "privacy.html": "Privacy",
               "guides.html": "Guides"}

BUSINESS = {
    "@context": "https://schema.org",
    "@type": "ProfessionalService",
    "@id": f"{SITE}/#business",
    "name": "Eroxii",
    "alternateName": "Eroxii Digital Studio",
    "description": "Web design, digital marketing and app development agency based in Colombo, Sri Lanka, serving clients worldwide.",
    "url": f"{SITE}/",
    "logo": f"{SITE}/images/icon-512.png",
    "image": OG_IMAGE,
    "telephone": "+94779730549",
    "email": "eroxiilk@gmail.com",
    "foundingDate": "2021",
    "founder": {"@id": f"{SITE}/#founder"},
    "address": {"@type": "PostalAddress", "addressLocality": "Colombo", "addressCountry": "LK"},
    "areaServed": [{"@type": "Place", "name": "Worldwide"}, {"@type": "Country", "name": "Sri Lanka"}, {"@type": "Country", "name": "United Kingdom"}, {"@type": "Country", "name": "United States"}, {"@type": "Country", "name": "Australia"}, {"@type": "Country", "name": "Canada"}, {"@type": "Country", "name": "United Arab Emirates"}, {"@type": "Country", "name": "Qatar"}, {"@type": "Country", "name": "Saudi Arabia"}, {"@type": "Country", "name": "Maldives"}, {"@type": "Country", "name": "India"}, {"@type": "Country", "name": "Singapore"}],
    "knowsLanguage": ["en", "si", "ta"],
    "sameAs": ["https://www.linkedin.com/in/imesh-samintha/", "https://github.com/imalk22"],
    "contactPoint": {"@type": "ContactPoint", "telephone": "+94779730549", "contactType": "sales",
                     "areaServed": "Worldwide", "availableLanguage": ["English", "Sinhala", "Tamil"]},
}
FOUNDER = {"@context": "https://schema.org", "@type": "Person", "@id": f"{SITE}/#founder", "name": "Imesh Samintha",
           "jobTitle": "Founder", "worksFor": {"@id": f"{SITE}/#business"}, "url": f"{SITE}/about",
           "image": f"{SITE}/images/founder.jpg", "sameAs": ["https://www.linkedin.com/in/imesh-samintha/", "https://github.com/imalk22"]}


def page_url(name):
    """Clean URL (vercel.json cleanUrls): contact.html -> /contact, index.html -> /"""
    return f"{SITE}/" if name == "index.html" else f"{SITE}/{name[:-5]}"


def services_catalog():
    src = (ROOT / "assets/data.js").read_text(encoding="utf-8")
    names = re.findall(r'\{t:"([^"]+)",c:"[^"]+",i:"[^"]+",d:"([^"]+)"', src.split("const SERVICES=[", 1)[1].split("];", 1)[0])
    return {"@type": "OfferCatalog", "name": "Digital services",
            "itemListElement": [{"@type": "Offer", "itemOffered": {"@type": "Service", "name": n, "description": d, "areaServed": "Worldwide",
                                 "provider": {"@id": f"{SITE}/#business"}}} for n, d in names]}


def faq():
    src = (ROOT / "assets/data.js").read_text(encoding="utf-8").split("const FAQ=[", 1)[1].split("];", 1)[0]
    pairs = re.findall(r'\["([^"]+)","([^"]+)"\]', src)
    return {"@context": "https://schema.org", "@type": "FAQPage",
            "mainEntity": [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in pairs]}


def crumbs(*items):
    return {"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": [
        {"@type": "ListItem", "position": i + 1, "name": n, "item": u} for i, (n, u) in enumerate(items)]}


def ld(obj):
    return f'<script type="application/ld+json">{json.dumps(obj, ensure_ascii=False)}</script>'


def block(name, title, desc, indexed):
    url = page_url(name)
    e = lambda s: html.escape(s, quote=True)
    home = ("Home", f"{SITE}/")
    tags = []
    if indexed:
        tags += [f'<link rel="canonical" href="{url}">', f'<link rel="alternate" hreflang="en" href="{url}">',
                 f'<link rel="alternate" hreflang="x-default" href="{url}">']
    tags += ['<meta property="og:type" content="website">', '<meta property="og:site_name" content="Eroxii">',
             '<meta property="og:locale" content="en_US">', f'<meta property="og:url" content="{url}">',
             f'<meta property="og:title" content="{e(title)}">', f'<meta property="og:description" content="{e(desc)}">',
             f'<meta property="og:image" content="{OG_IMAGE}">', '<meta property="og:image:width" content="1200">',
             '<meta property="og:image:height" content="630">', '<meta property="og:image:alt" content="Eroxii: websites, ads, HR systems and apps">',
             '<meta name="twitter:card" content="summary_large_image">', f'<meta name="twitter:title" content="{e(title)}">',
             f'<meta name="twitter:description" content="{e(desc)}">', f'<meta name="twitter:image" content="{OG_IMAGE}">',
             '<link rel="icon" href="/images/favicon.svg" type="image/svg+xml">', '<link rel="icon" href="/images/icon-192.png" sizes="192x192">',
             '<link rel="apple-touch-icon" href="/images/apple-touch-icon.png">']
    if not indexed:
        tags.append('<meta name="robots" content="noindex">')
        return START + "\n" + "\n".join(tags) + "\n" + END
    g, p = GUIDE_BY_FILE.get(name), PROJECT_BY_FILE.get(name)
    if g:
        tags[3] = '<meta property="og:type" content="article">'
        tags.append(ld({"@context": "https://schema.org", "@type": "Article", "headline": g["h1"], "description": g["desc"],
                        "datePublished": g["date"], "dateModified": g["date"], "image": OG_IMAGE, "mainEntityOfPage": url,
                        "author": {"@id": f"{SITE}/#founder", "@type": "Person", "name": "Imesh Samintha", "url": f"{SITE}/about"},
                        "publisher": {"@id": f"{SITE}/#business", "@type": "Organization", "name": "Eroxii",
                                      "logo": {"@type": "ImageObject", "url": f"{SITE}/images/icon-512.png"}}}))
        tags.append(ld(crumbs(home, ("Guides", f"{SITE}/guides"), (g["h1"], url))))
        tags.append(ld({"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": [
            {"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in g["faq"]]}))
    elif p:
        tags.append(ld({"@context": "https://schema.org", "@type": "CreativeWork", "name": p["t"], "description": p["d"],
                        "genre": p["k"], "url": url, "creator": {"@id": f"{SITE}/#business", "@type": "Organization", "name": "Eroxii"}}))
        tags.append(ld(crumbs(home, ("Work", f"{SITE}/work"), (p["t"], url))))
    elif name == "index.html":
        tags.append('<meta name="msvalidate.01" content="750A2CE731771C964A707BC500D1311F">')  # Bing Webmaster Tools
        tags.append(ld(dict(BUSINESS, hasOfferCatalog=services_catalog())))
        tags.append(ld(faq()))
        tags.append(ld({"@context": "https://schema.org", "@type": "WebSite", "@id": f"{SITE}/#website", "name": "Eroxii",
                        "url": f"{SITE}/", "publisher": {"@id": f"{SITE}/#business"}}))
    else:
        tags.append(ld(crumbs(home, (CRUMB_NAMES.get(name, title.split(" | ")[0]), url))))
        if name == "services.html":
            tags.append(ld({"@context": "https://schema.org", "@type": "Service", "name": "Web design and digital marketing",
                            "provider": {"@id": f"{SITE}/#business", "@type": "ProfessionalService", "name": "Eroxii"},
                            "areaServed": "Worldwide", "hasOfferCatalog": services_catalog()}))
        elif name == "hr-suite.html":
            tags.append(ld({"@context": "https://schema.org", "@type": "SoftwareApplication", "name": "Eroxii HR Suite",
                            "applicationCategory": "BusinessApplication", "operatingSystem": "Web, Android, iOS",
                            "description": desc, "url": url, "publisher": {"@id": f"{SITE}/#business", "@type": "Organization", "name": "Eroxii"},
                            "featureList": ["Mobile clock-in with location or QR checks", "Leave requests and approvals",
                                            "Staff tasks and reminders", "Onboarding with e-signatures", "Employee records and documents",
                                            "Performance reviews", "Payroll-ready reports"]}))
        elif name == "about.html":
            tags.append(ld({"@context": "https://schema.org", "@type": "AboutPage", "url": url, "about": {"@id": f"{SITE}/#business"}}))
            tags.append(ld(FOUNDER))
        elif name == "contact.html":
            tags.append(ld({"@context": "https://schema.org", "@type": "ContactPage", "url": url, "about": {"@id": f"{SITE}/#business"}}))
        elif name == "guides.html":
            tags.append(ld({"@context": "https://schema.org", "@type": "CollectionPage", "url": url, "name": "Guides for business owners",
                            "hasPart": [{"@type": "Article", "headline": g["h1"], "url": page_url(f"guides/{g['slug']}.html")} for g in GUIDES]}))
        elif name == "work.html":
            tags.append(ld({"@context": "https://schema.org", "@type": "CollectionPage", "url": url, "name": "Eroxii portfolio",
                            "hasPart": [{"@type": "CreativeWork", "name": p["t"], "url": page_url(f)} for f, p in PROJECT_BY_FILE.items()]}))
    return START + "\n" + "\n".join(tags) + "\n" + END


def main():
    # /work/<slug> case-study pages are copies of project.html (its script reads the slug from the URL)
    tpl = (ROOT / "project.html").read_text(encoding="utf-8")
    (ROOT / "work").mkdir(exist_ok=True)
    for old in (ROOT / "work").glob("*.html"):
        if f"work/{old.name}" not in PROJECT_BY_FILE:
            old.unlink()
    for f in PROJECT_BY_FILE:
        (ROOT / f).write_text(tpl, encoding="utf-8")

    for name, (title, desc, indexed, _) in PAGES.items():
        p = ROOT / name; s = p.read_text(encoding="utf-8")
        s = re.sub(re.escape(START) + r".*?" + re.escape(END) + r"\n?", "", s, flags=re.S)
        s = re.sub(r'<meta name="robots" content="noindex">\n?', "", s)
        s = re.sub(r"<title>.*?</title>", f"<title>{html.escape(title, quote=False)}</title>", s, count=1)
        if '<meta name="description"' in s:
            s = re.sub(r'<meta name="description" content="[^"]*">', f'<meta name="description" content="{html.escape(desc, quote=True)}">', s, count=1)
        else:
            s = s.replace("</title>", f'</title>\n<meta name="description" content="{html.escape(desc, quote=True)}">', 1)
        s = s.replace("</head>", block(name, title, desc, indexed) + "\n</head>", 1)
        p.write_text(s, encoding="utf-8")

    today = datetime.date.today().isoformat()
    urls = [(page_url(n), pr) for n, (_, _, ix, pr) in PAGES.items() if ix and pr]
    (ROOT / "sitemap.xml").write_text('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'
        + "".join(f"  <url><loc>{html.escape(u)}</loc><lastmod>{today}</lastmod><priority>{pr}</priority></url>\n" for u, pr in urls)
        + "</urlset>\n", encoding="utf-8")
    (ROOT / "robots.txt").write_text(
        "User-agent: *\nAllow: /\nDisallow: /tools/\nDisallow: /brand-assets/\n\n"
        f"Sitemap: {SITE}/sitemap.xml\n", encoding="utf-8")
    long = [(n, len(t), len(d)) for n, (t, d, ix, _) in PAGES.items() if ix and (len(t) > 60 or not 110 <= len(d) <= 160)]
    print(f"{len(PAGES)} pages tagged, {len(urls)} URLs in sitemap.xml", "| check lengths:" if long else "", long or "")


if __name__ == "__main__":
    main()
