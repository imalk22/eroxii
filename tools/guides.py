"""Builds the Guides section (SEO articles): guides.html (hub) + guides/<slug>.html.

Edit GUIDES below, then run:  python tools/guides.py && python tools/seo.py
Article bodies are plain HTML so search engines can read every word (no JS needed).
"""
import html, pathlib

ROOT = pathlib.Path(__file__).resolve().parent.parent
AUTHOR = "Imesh Samintha"

GUIDES = [
 {"slug": "website-cost-sri-lanka", "date": "2026-12-08", "read": 7, "tag": "Websites", "c": "--green", "i": "browser",
  "title": "How Much Does a Website Cost in Sri Lanka? (2027 Guide)",
  "h1": "How much does a website cost in Sri Lanka?",
  "desc": "What really affects the cost of a website in Sri Lanka: features, design, content and integrations, plus the yearly costs to plan for and how to compare quotes.",
  "lede": "Website quotes in Sri Lanka vary widely, and two quotes for \"a website\" can describe very different things. Here's what actually drives the cost, what you get at each level, and the yearly costs most people forget.",
  "body": """
<h2 id="short-answer">The short answer</h2>
<p>The cost depends far more on <strong>what the website needs to do</strong> than on how many pages it has. Here are the four common levels, what each includes and how long they usually take:</p>
<div class="tbl-wrap"><table>
<thead><tr><th>Type of website</th><th>What you get</th><th>Typical timeline</th></tr></thead>
<tbody>
<tr><td><b>Landing page</b> (1–3 pages)</td><td>One clear offer, WhatsApp/call buttons, contact form, mobile-first design</td><td>1–2 weeks</td></tr>
<tr><td><b>Business website</b> (5–10 pages)</td><td>Services, about, gallery, blog, booking or enquiry forms, basic SEO, you can edit it yourself</td><td>2–4 weeks</td></tr>
<tr><td><b>Online shop</b></td><td>Products, cart, online payments or cash on delivery, stock, order emails</td><td>4–8 weeks</td></tr>
<tr><td><b>Custom web app / portal</b></td><td>Logins, dashboards, integrations (inventory, HR, payments)</td><td>6+ weeks</td></tr>
</tbody></table></div>
<p class="note">Every project is quoted to its scope. Two sites with the same number of pages can differ a lot because of features, content and integrations, which is why a fixed price list rarely tells you the real cost.</p>

<h2 id="what-drives-price">What actually drives the price</h2>
<ul>
<li><b>Features, not pages.</b> Online booking, payments, product filters, multi-language (English, Sinhala, Tamil) and member logins all add work.</li>
<li><b>Design: template or custom.</b> A well-chosen template is cheaper; a custom design that matches your brand takes longer but stands out.</li>
<li><b>Content.</b> If you supply the text and photos, it's faster. If you need copywriting, product photos or AI product images, budget for it.</li>
<li><b>Integrations.</b> Connecting to WhatsApp, Google Maps, an inventory system or a POS is often where the real value is, and where the extra cost comes from.</li>
<li><b>Speed and SEO.</b> A fast, well-structured site that Google can read properly takes more care than one that just "looks fine".</li>
</ul>

<h2 id="yearly-costs">The yearly costs people forget</h2>
<ul>
<li><b>Domain name</b> (.com or .lk), renewed every year. A .lk domain is registered through the LK Domain Registry; .com domains through any registrar.</li>
<li><b>Hosting</b>, from very low-cost shared hosting to managed cloud hosting. Simple sites can run on low-cost or free static hosting; shops and apps need more.</li>
<li><b>Business email</b> (e.g. you@yourbusiness.lk), usually a small monthly fee per inbox.</li>
<li><b>Maintenance:</b> updates, backups and security fixes, especially for WordPress and online shops.</li>
</ul>
<p>Ask every developer to list these separately so you can compare quotes fairly.</p>

<h2 id="cheap-vs-right">Cheap vs. right: how to compare quotes</h2>
<p>A very low quote isn't always a bargain. Before you choose, ask:</p>
<ol>
<li>Will the site be <b>in my name</b>, and will I get the domain and hosting logins?</li>
<li>Is it <b>mobile-first</b>? Most of your visitors are on phones.</li>
<li>Can I <b>edit text and photos myself</b>, or do I pay for every change?</li>
<li>What's included after launch: <b>support, fixes and backups</b>, and for how long?</li>
<li>Can I see <b>live sites</b> they've built, not just screenshots?</li>
</ol>

<h2 id="which-one">Which one do you need?</h2>
<ul>
<li><b>Just starting, or running ads?</b> A landing page with a strong WhatsApp button is often enough.</li>
<li><b>Service business</b> (clinic, salon, gym, consultancy)? A business website with booking or enquiry forms.</li>
<li><b>Selling products?</b> An online shop, or start with a catalogue plus WhatsApp ordering and upgrade later.</li>
<li><b>Running internal processes</b> (staff, stock, billing)? Look at a custom system or ready modules like POS or HR.</li>
</ul>
""",
  "faq": [["How long does it take to build a website?", "A landing page usually takes 1–2 weeks, a business website 2–4 weeks, and an online shop 4–8 weeks, depending on features and how quickly content is ready."],
          ["Is a .lk domain better than .com?", "A .lk domain signals a Sri Lankan business and can help with local trust. A .com works well if you also serve customers abroad. Many businesses register both."],
          ["Can I update the website myself?", "Yes, if it's built with an editable system (a CMS). Ask for this before you start, so you don't pay for every small text change."]],
  "cta": ["Get a clear website quote", "Tell us what your business needs and get a fixed quote with timeline, free.", "/contact?service=Websites%20%26%20Web%20Apps"]},

 {"slug": "staff-attendance-system", "date": "2026-12-08", "read": 6, "tag": "HR", "c": "--indigo", "i": "user",
  "title": "Staff Attendance System for Small Businesses: Paper vs Fingerprint vs Mobile App",
  "h1": "Staff attendance system for small businesses: paper, fingerprint or mobile app?",
  "desc": "Compare paper registers, fingerprint machines and mobile attendance apps for small businesses. Costs, pros, cons and how to choose, with a free live demo.",
  "lede": "Tracking who came in, who was late and who was on leave shouldn't take hours every month. Here's an honest comparison of the three common ways small businesses track attendance, and how to pick the right one.",
  "body": """
<h2 id="three-options">The three common options</h2>
<div class="tbl-wrap"><table>
<thead><tr><th></th><th>Paper register</th><th>Fingerprint machine</th><th>Mobile attendance app</th></tr></thead>
<tbody>
<tr><td><b>Setup cost</b></td><td>Almost none</td><td>Device + installation</td><td>Monthly per employee, or one-time build</td></tr>
<tr><td><b>Accuracy</b></td><td>Easy to fill in later or for someone else</td><td>High, but one device per location</td><td>High, with location or QR checks</td></tr>
<tr><td><b>Remote / field staff</b></td><td>No</td><td>No</td><td>Yes</td></tr>
<tr><td><b>Leave & approvals</b></td><td>Separate forms</td><td>Usually separate</td><td>Built in</td></tr>
<tr><td><b>Monthly payroll work</b></td><td>Manual counting</td><td>Export, then manual work</td><td>Ready-made reports</td></tr>
</tbody></table></div>

<h2 id="paper">Paper registers</h2>
<p>Cheap and familiar, but they create work at month end: counting days, spotting late arrivals and matching leave forms by hand. Entries can be written in later, and records are easy to lose.</p>

<h2 id="fingerprint">Fingerprint (biometric) machines</h2>
<p>Good at confirming that the right person clocked in, which is why many factories and shops use them. The limits: one device per entrance, no use for staff who work outside the office, and leave, tasks and reviews still live somewhere else. Biometric data is also personal data, so it needs careful handling under Sri Lanka's Personal Data Protection Act.</p>

<h2 id="mobile">Mobile attendance apps</h2>
<p>Staff clock in from their own phones. To stop "clocking in from home", good apps limit clock-in to your office area (location), require scanning a QR code at reception, or allow remote work with a note the manager can see. Because everything is in one system, leave requests, tasks, reminders and monthly reports come along with it.</p>

<h2 id="how-to-choose">How to choose</h2>
<ul>
<li><b>Under 10 staff in one place?</b> A simple app or even a well-kept spreadsheet can work. Add an app when month-end counting starts taking hours.</li>
<li><b>10–200 staff, some outside the office?</b> A mobile app with location or QR rules is usually the best fit.</li>
<li><b>Large site with shifts at one gate?</b> A fingerprint machine plus an HR system for leave and reports.</li>
</ul>

<h2 id="must-haves">Must-have features checklist</h2>
<ul>
<li>Clock-in rules (location, QR or approved remote work)</li>
<li>Late marks and overtime, based on <em>your</em> shift times</li>
<li>Leave requests with one-tap manager approval and live balances</li>
<li>Monthly reports you can hand straight to payroll</li>
<li>Roles (staff, manager, admin), two-factor login and backups</li>
<li>Works in a phone browser, with no app store install required</li>
</ul>

<div class="demo-cta"><b>See it working.</b> Try our HR Suite demo: clock in, approve leave, add tasks with reminders and download a report. No sign-up. <a href="/hr-suite#demo">Open the free demo →</a></div>
""",
  "faq": [["Can a mobile attendance app stop fake clock-ins?", "Yes. Clock-in can be limited to your office location, require a QR code at reception, or allow remote work only with a note. Every entry shows the method used, so managers can review it."],
          ["Do staff need smartphones?", "Most do today. For staff without one, a shared tablet at reception with QR or PIN clock-in works well."],
          ["Is employee data safe?", "It should be stored only in your account, with role-based access, two-factor login and backups, and handled in line with the Personal Data Protection Act, No. 9 of 2022."]],
  "cta": ["Try the HR Suite demo", "Clock in, approve leave and add tasks with reminders. Free, no sign-up.", "/hr-suite#demo"]},

 {"slug": "facebook-ads-small-business", "date": "2026-12-08", "read": 8, "tag": "Facebook Ads", "c": "--blue", "i": "target",
  "title": "Facebook Ads for Small Businesses: A Simple Starter Plan (2027)",
  "h1": "Facebook ads for small businesses: a simple starter plan",
  "desc": "Run your first Facebook and Instagram ads without wasting money: the right objective, a small starting budget, targeting, ad text and what results to expect.",
  "lede": "Boosting posts is the most common way small businesses waste money on Facebook. Here's a simple plan to run your first real campaign, even with a small budget.",
  "body": """
<h2 id="boost-vs-ads">Boost button vs. Ads Manager</h2>
<p>The "Boost" button is quick, but it gives you few choices and usually optimises for likes and reach. <b>Ads Manager</b> lets you choose what you actually want (messages, leads or sales), test different texts, and see what each rupee did.</p>

<h2 id="objective">Step 1: Pick one goal</h2>
<ul>
<li><b>Messages (WhatsApp or Messenger):</b> best for most small businesses. People tap and start a chat with you.</li>
<li><b>Leads:</b> people fill in a short form inside Facebook. Good for services with a sales call.</li>
<li><b>Sales:</b> for online shops with the Meta Pixel installed and enough orders to learn from.</li>
</ul>

<h2 id="budget">Step 2: Start small and give it time</h2>
<p>A focused campaign can start at a modest daily budget. What matters more is running it for <b>at least 5–7 days</b> without changing it, so Facebook can learn who responds. Changing everything on day two resets that learning.</p>

<h2 id="audience">Step 3: Target the right people</h2>
<ul>
<li><b>Location:</b> where your customers are. A city or district for local businesses.</li>
<li><b>Age:</b> your real buyers, not "everyone".</li>
<li><b>Interests:</b> a few relevant ones. Today's targeting tools work best when you don't over-narrow.</li>
<li><b>Retarget later:</b> people who visited your website or messaged your page are your warmest audience.</li>
</ul>

<h2 id="creative">Step 4: An ad that stops the scroll</h2>
<ul>
<li>One clear message and one button. Don't list ten services.</li>
<li>A bold image or short video in the right size: 4:5 for feeds, 9:16 for Stories and Reels.</li>
<li>Write 2–3 text versions and let Facebook show the best one.</li>
<li>Lead with the customer's problem, then your solution, then a simple next step.</li>
</ul>

<h2 id="reply">Step 5: Reply fast (this is where sales happen)</h2>
<p>Ads bring conversations. Sales come from <b>how quickly and clearly you reply</b>. Set up WhatsApp Business quick replies, ask 2–3 simple questions, and send a clear quote the same day.</p>

<h2 id="numbers">Step 6: Read the numbers</h2>
<div class="tbl-wrap"><table>
<thead><tr><th>Metric</th><th>What it tells you</th></tr></thead>
<tbody>
<tr><td><b>CTR</b> (click-through rate)</td><td>Is the ad interesting? Low CTR means change the image or first line.</td></tr>
<tr><td><b>Cost per conversation / lead</b></td><td>Your real cost. Compare it to what a customer is worth to you.</td></tr>
<tr><td><b>Frequency</b></td><td>How often the same person sees it. Above about 3, refresh the creative.</td></tr>
</tbody></table></div>

<h2 id="mistakes">Common mistakes to avoid</h2>
<ul>
<li>Boosting random posts with no goal</li>
<li>Targeting the whole country with a tiny budget</li>
<li>Sending ads to a slow website that isn't built for phones</li>
<li>Not replying for hours, or not replying at all</li>
</ul>
""",
  "faq": [["How much should a small business spend on Facebook ads?", "Start with an amount you can run for at least 5–7 days without changing the ad. Judge it by cost per message or lead, not by likes, then increase what works."],
          ["Should I boost posts or use Ads Manager?", "Use Ads Manager for anything you want results from. It lets you choose messages, leads or sales as the goal and test different texts."],
          ["Do I need a website to run Facebook ads?", "Not always. Message ads can send people straight to WhatsApp. A fast website helps a lot for trust, retargeting and online sales."]],
  "cta": ["Let us run your ads", "We plan, launch and optimise Facebook & Instagram campaigns around your goal.", "/contact?service=Facebook%20%26%20Instagram%20Ads"]},

 {"slug": "website-vs-facebook-page", "date": "2026-12-08", "read": 5, "tag": "Websites", "c": "--pink", "i": "chat",
  "title": "Do You Need a Website If You Have a Facebook Page?",
  "h1": "Do you need a website if you already have a Facebook page?",
  "desc": "Facebook page or website? The honest pros and cons for small businesses, what each is best at, and why most growing businesses end up using both.",
  "lede": "Many small businesses run entirely on a Facebook page, and that can work. But there are limits you only notice when you try to grow. Here's an honest look at both.",
  "body": """
<h2 id="facebook-strengths">What a Facebook page is great at</h2>
<ul>
<li>Free and quick to set up</li>
<li>Reaching people where they already spend time</li>
<li>Conversations through Messenger and WhatsApp</li>
<li>Running ads and building a community</li>
</ul>

<h2 id="facebook-limits">Where a Facebook page falls short</h2>
<ul>
<li><b>You don't own it.</b> Rules, reach and features change, and accounts can be restricted or hacked.</li>
<li><b>Weak on Google.</b> When someone searches "web designer Colombo" or "cake shop near me", websites and Google Business Profiles usually show up first.</li>
<li><b>Hard to browse.</b> Prices, menus, products and policies get buried in old posts.</li>
<li><b>Less trust for bigger buyers.</b> Companies, overseas clients and B2B buyers often check for a proper website before contacting you.</li>
</ul>

<h2 id="website-strengths">What a website adds</h2>
<ul>
<li>A permanent home you control, on your own domain</li>
<li>Found on Google for what you sell</li>
<li>Clear services, prices, menus or products in one place</li>
<li>Booking, ordering and payments built in</li>
<li>Better results from ads, because you can retarget site visitors</li>
</ul>

<h2 id="best-setup">The setup that works best</h2>
<p>For most growing businesses, the answer is <b>both, working together</b>:</p>
<ol>
<li><b>Facebook & Instagram</b> to reach people and start conversations</li>
<li><b>A fast website</b> to build trust, show everything clearly and get found on Google</li>
<li><b>A Google Business Profile</b> so you appear on Maps and local searches</li>
<li><b>WhatsApp</b> to close the sale</li>
</ol>

<h2 id="start-small">Start small</h2>
<p>You don't need a big website on day one. A one-page site with your services, photos, location and a WhatsApp button is often enough to start, and it can grow with you.</p>
""",
  "faq": [["Is a Facebook page enough for a small business?", "It can be enough to start, especially for local businesses that sell through messages. As you grow, a website helps you get found on Google, look more credible and own your online presence."],
          ["What's the cheapest way to get a website?", "A one-page landing site with your services, photos, location and a WhatsApp button. It's quick to build and can be expanded later."],
          ["Will a website help me on Google?", "Yes. A well-built website plus a Google Business Profile is how most businesses appear in local Google and Maps results."]],
  "cta": ["Start with a one-page website", "A fast landing page with your services and a WhatsApp button, ready in about a week.", "/contact?service=Websites%20%26%20Web%20Apps&package=Launch"]},
]

e = lambda s: html.escape(s, quote=True)
ICON = lambda n: f'<svg class="i"><use href="#i-{n}"/></svg>'

HEAD = """<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<title>{title}</title>
<meta name="description" content="{desc}">
<meta name="theme-color" content="#f5f5f7" media="(prefers-color-scheme: light)">
<meta name="theme-color" content="#000000" media="(prefers-color-scheme: dark)">
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700&display=swap" rel="stylesheet">
<link rel="stylesheet" href="/assets/site.css">
<script src="/assets/data.js"></script>
</head>
<body data-page="{page}">
<script src="/assets/shell.js"></script>
"""


def card(g, h="h3"):
    return f"""<a class="gcard g r" href="/guides/{g['slug']}" style="--c:var({g['c']})">
  <span class="ic">{ICON(g['i'])}</span><span class="gtag">{e(g['tag'])} · {g['read']} min read</span>
  <{h}>{e(g["h1"])}</{h}><p>{e(g['desc'])}</p><span class="gmore">Read the guide {ICON('arrow')}</span></a>"""


def article(g):
    import re
    toc = re.findall(r'<h2 id="([^"]+)">([^<]+)</h2>', g["body"])
    others = [o for o in GUIDES if o is not g][:3]
    faq = "".join(f"<details><summary>{e(q)}{ICON('plus')}</summary><div class='ans'><div><p>{e(a)}</p></div></div></details>" for q, a in g["faq"])
    return HEAD.format(title=e(g["title"]), desc=e(g["desc"]), page="guides") + f"""<main>
  <article>
  <section class="page-hero" style="padding-bottom:28px">
    <div class="wrap">
      <div class="crumbs r"><a href="/">Home</a><span>/</span><a href="/guides">Guides</a><span>/</span><span>{e(g['tag'])}</span></div>
      <p class="eyebrow r" style="--d:1">{e(g['tag'])} guide</p>
      <h1 class="h2 r" style="--d:1;max-width:22ch">{e(g['h1'])}</h1>
      <p class="sub r" style="--d:2">{e(g['lede'])}</p>
      <div class="byline r" style="--d:3"><img src="/images/founder.jpg" alt="Imesh Samintha, founder of Eroxii" width="40" height="40"><div><b>{AUTHOR}</b><span>Founder, Eroxii · <time datetime="{g['date']}">Updated {g['date']}</time> · {g['read']} min read</span></div></div>
    </div>
  </section>
  <section style="padding-top:0">
    <div class="wrap art-grid">
      <aside class="toc g r"><b>On this page</b>{''.join(f'<a href="#{i}">{e(t)}</a>' for i, t in toc)}<a href="#faq">FAQ</a></aside>
      <div class="prose art r">{g['body']}
        <h2 id="faq">Frequently asked questions</h2>
        <div class="faq g">{faq}</div>
        <div class="cta-band g" style="margin-top:40px"><div><p class="eyebrow">Next step</p><h2 class="h2" style="font-size:clamp(26px,3.4vw,36px)">{e(g['cta'][0])}</h2><p class="sub" style="font-size:17px">{e(g['cta'][1])}</p></div>
          <div class="ctas" style="margin:0"><a class="btn btn-primary" href="{g['cta'][2]}">Get started</a><a class="btn btn-ghost" href="https://wa.me/94779730549" target="_blank" rel="noopener">WhatsApp us</a></div></div>
      </div>
    </div>
  </section>
  </article>
  <section style="padding-top:0">
    <div class="wrap">
      <div class="head"><p class="eyebrow r">Keep reading</p><h2 class="h2 r" style="--d:1">More guides</h2></div>
      <div class="guides">{''.join(card(o) for o in others)}</div>
    </div>
  </section>
</main>
</body>
</html>
"""


def hub():
    return HEAD.format(title="Guides", desc="", page="guides").replace('<meta name="description" content="">\n', "") + f"""<main>
  <section class="page-hero">
    <div class="wrap">
      <div class="crumbs r"><a href="/">Home</a><span>/</span><span>Guides</span></div>
      <h1 class="h2 r" style="--d:1">Guides. <span class="soft">Straight answers for business owners.</span></h1>
      <p class="sub r" style="--d:2">Website costs, staff attendance, Facebook ads and more. Practical guides from the Eroxii team, free to read.</p>
    </div>
  </section>
  <section style="padding-top:0">
    <div class="wrap"><div class="guides">{''.join(card(g, "h2") for g in GUIDES)}</div></div>
  </section>
  <section style="padding-top:0">
    <div class="wrap"><div class="cta-band g r">
      <div><p class="eyebrow">Have a question we haven't answered?</p><h2 class="h2">Ask us directly.</h2><p class="sub">Free consultation. We reply within 24 hours.</p></div>
      <div class="ctas" style="margin:0"><a class="btn btn-primary" href="/contact">Contact us</a><a class="btn btn-ghost" href="https://wa.me/94779730549" target="_blank" rel="noopener">WhatsApp</a></div>
    </div></div>
  </section>
</main>
</body>
</html>
"""


def main():
    (ROOT / "guides").mkdir(exist_ok=True)
    for g in GUIDES:
        (ROOT / "guides" / f"{g['slug']}.html").write_text(article(g), encoding="utf-8")
    (ROOT / "guides.html").write_text(hub(), encoding="utf-8")
    print(f"{len(GUIDES)} guides + hub written")


if __name__ == "__main__":
    main()
