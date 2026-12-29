# -*- coding: utf-8 -*-
"""Static site generator for Right Choice Roofing & Chimneys.
Run:  python3 rightchoice/_build/build.py   (writes HTML into rightchoice/)
"""
import json, os, html, datetime
from content import *

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
D = BIZ["domain"]
TODAY = datetime.date.today().isoformat()
import hashlib
def _ver(*fs):
    h = hashlib.md5()
    for f in fs: h.update(open(os.path.join(ROOT, f), "rb").read())
    return h.hexdigest()[:8]
VER = _ver("css/style.css", "js/main.js")
PAGES = []  # (path, priority)
e = html.escape

# ------------------------------------------------------------------ icons
I = {
 "phone": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M22 16.9v3a2 2 0 0 1-2.2 2 19.8 19.8 0 0 1-8.6-3.1 19.5 19.5 0 0 1-6-6A19.8 19.8 0 0 1 2.1 4.2 2 2 0 0 1 4.1 2h3a2 2 0 0 1 2 1.7c.1 1 .4 1.9.7 2.8a2 2 0 0 1-.5 2.1L8 9.9a16 16 0 0 0 6 6l1.3-1.3a2 2 0 0 1 2.1-.4c.9.3 1.8.6 2.8.7a2 2 0 0 1 1.7 2z"/></svg>',
 "wa": '<svg viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><path d="M17.5 14.4c-.3-.1-1.8-.9-2-1-.3-.1-.5-.1-.7.1-.2.3-.8 1-.9 1.2-.2.2-.3.2-.6.1-.3-.1-1.3-.5-2.4-1.5-.9-.8-1.5-1.8-1.7-2.1-.2-.3 0-.5.1-.6l.4-.5c.2-.2.2-.3.3-.5.1-.2 0-.4 0-.5l-.9-2.2c-.2-.6-.5-.5-.7-.5h-.6c-.2 0-.5.1-.8.4-.3.3-1 1-1 2.5s1.1 2.9 1.2 3.1c.1.2 2.1 3.2 5.1 4.5.7.3 1.3.5 1.7.6.7.2 1.4.2 1.9.1.6-.1 1.8-.7 2-1.4.2-.7.2-1.3.2-1.4-.1-.1-.3-.2-.6-.3zM12 21.8a9.9 9.9 0 0 1-5-1.4l-.4-.2-3.7 1 1-3.6-.2-.4A9.8 9.8 0 1 1 12 21.8zm8.4-18.2A11.8 11.8 0 0 0 1.7 17.9L0 24l6.3-1.7A11.8 11.8 0 0 0 24 12a11.7 11.7 0 0 0-3.6-8.4z"/></svg>',
 "check": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.5" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><circle cx="12" cy="12" r="10" stroke-width="2"/><path d="M8 12l3 3 5-6"/></svg>',
 "shield": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M12 22s8-4 8-10V5l-8-3-8 3v7c0 6 8 10 8 10z"/><path d="M9 12l2 2 4-4"/></svg>',
 "doc": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M14 2H6a2 2 0 0 0-2 2v16a2 2 0 0 0 2 2h12a2 2 0 0 0 2-2V8z"/><path d="M14 2v6h6M9 13h6M9 17h6"/></svg>',
 "van": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M1 6h13v10H1zM14 9h4l4 4v3h-8z"/><circle cx="5.5" cy="18" r="2"/><circle cx="17.5" cy="18" r="2"/></svg>',
 "star": '<svg viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><path d="M12 2l3.1 6.3 6.9 1-5 4.9 1.2 6.8L12 17.8 5.8 21l1.2-6.8-5-4.9 6.9-1z"/></svg>',
 "clock": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" aria-hidden="true"><circle cx="12" cy="12" r="10"/><path d="M12 7v5l3 2"/></svg>',
 "pin": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M12 21s7-6 7-11a7 7 0 0 0-14 0c0 5 7 11 7 11z"/><circle cx="12" cy="10" r="2.5"/></svg>',
 "mail": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><rect x="2" y="4" width="20" height="16" rx="2"/><path d="M22 6l-10 7L2 6"/></svg>',
 "bolt": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M13 2L3 14h9l-1 8 10-12h-9z"/></svg>',
 "quote": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M21 15a2 2 0 0 1-2 2H7l-4 4V5a2 2 0 0 1 2-2h14a2 2 0 0 1 2 2z"/></svg>',
 "fb": '<svg viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><path d="M13.5 22v-8.2h2.8l.4-3.2h-3.2V8.5c0-.9.3-1.6 1.6-1.6h1.7V4.1c-.3 0-1.3-.1-2.5-.1-2.5 0-4.2 1.5-4.2 4.3v2.4H7.3v3.2h2.8V22z"/></svg>',
 "g": '<svg viewBox="0 0 48 48" aria-hidden="true"><path fill="#FFC107" d="M43.6 20.5H42V20H24v8h11.3C33.7 32.7 29.2 36 24 36c-6.6 0-12-5.4-12-12s5.4-12 12-12c3.1 0 5.8 1.2 7.9 3.1l5.7-5.7C34 6.1 29.3 4 24 4 13 4 4 13 4 24s9 20 20 20 20-9 20-20c0-1.3-.1-2.4-.4-3.5z"/><path fill="#FF3D00" d="M6.3 14.7l6.6 4.8C14.7 15.1 19 12 24 12c3.1 0 5.8 1.2 7.9 3.1l5.7-5.7C34 6.1 29.3 4 24 4 16.3 4 9.7 8.3 6.3 14.7z"/><path fill="#4CAF50" d="M24 44c5.2 0 9.9-2 13.4-5.2l-6.2-5.2C29.2 35.1 26.7 36 24 36c-5.2 0-9.6-3.3-11.3-7.9l-6.5 5C9.5 39.6 16.2 44 24 44z"/><path fill="#1976D2" d="M43.6 20.5H42V20H24v8h11.3c-.8 2.2-2.2 4.2-4.1 5.6l6.2 5.2C37 39.2 44 34 44 24c0-1.3-.1-2.4-.4-3.5z"/></svg>',
}
STARS = "★★★★★"

# ------------------------------------------------------------------ helpers
def url(slug):
    return f"{D}/{slug}/" if slug else f"{D}/"

def L(R, slug):
    return f"{R}{slug}/" if slug else (R or "./")

def img(R, key, cls="", eager=False, sizes=None):
    f, alt, w, h = IMG[key]
    c = f' class="{cls}"' if cls else ""
    ld = 'fetchpriority="high"' if eager else 'loading="lazy" decoding="async"'
    return f'<img src="{R}img/{f}" alt="{e(alt)}" width="{w}" height="{h}" {ld}{c}>'

def town_label(t):
    return f'{t["name"]}, Co. {CTY[t["county"]]["name"]}'

def biz_schema():
    return {
        "@context": "https://schema.org", "@type": "RoofingContractor", "@id": D + "/#business",
        "name": BIZ["name"], "url": D + "/", "telephone": BIZ["phone_intl"], "email": BIZ["email"],
        "logo": D + "/img/logo.png", "image": [D + "/img/og.jpg", D + "/img/" + IMG["progress"][0]],
        "priceRange": "€€", "description": "Roofing and chimney specialists serving Dublin, Meath, Louth, Wicklow, Kildare, Wexford, Westmeath, Cavan and Laois. Roof repairs, new roofs, chimney repairs and rebuilds, flat roofs, leadwork, fascia, soffit and guttering. Fully insured, free quotes.",
        "areaServed": [{"@type": "AdministrativeArea", "name": f"County {c['name']}"} for c in COUNTIES],
        "address": {k: v for k, v in {"@type": "PostalAddress", "addressLocality": BIZ["base_town"], "addressRegion": f"Co. {BIZ['base_county']}" if BIZ["base_county"] else "", "addressCountry": "IE"}.items() if v},
        "knowsAbout": [s["name"] for s in SERVICES],
        "contactPoint": {"@type": "ContactPoint", "telephone": BIZ["phone_intl"], "contactType": "customer service", "areaServed": "IE", "availableLanguage": "English"},
        "hasOfferCatalog": {"@type": "OfferCatalog", "name": "Roofing & chimney services", "itemListElement": [
            {"@type": "Offer", "itemOffered": {"@type": "Service", "name": s["name"], "url": url(s["slug"])}} for s in SERVICES]},
        "sameAs": [BIZ["google"], BIZ["facebook"]],
    }

def crumbs_schema(items):
    return {"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": [
        {"@type": "ListItem", "position": i + 1, "name": n, "item": url(s)} for i, (n, s) in enumerate(items)]}

def faq_schema(faqs):
    return {"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": [
        {"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in faqs]}

def service_schema(name, slug, area_names, desc):
    return {"@context": "https://schema.org", "@type": "Service", "name": name, "serviceType": name,
            "url": url(slug), "description": desc, "provider": {"@id": D + "/#business"},
            "areaServed": [{"@type": "Place", "name": a} for a in area_names]}

# ------------------------------------------------------------------ chrome
def tracking_head():
    """Google tag with Consent Mode: everything denied until the visitor accepts the cookie banner."""
    ids = [x for x in (GA4_ID, ADS_ID) if x]
    cfg = "".join(f"gtag('config','{x}');" for x in ids)
    conf = json.dumps({"ga4": GA4_ID, "ads": ADS_ID, "leadLabel": ADS_LEAD_LABEL, "callLabel": ADS_CALL_LABEL})
    loader = f'<script async src="https://www.googletagmanager.com/gtag/js?id={ids[0]}"></script>' if ids else ""
    return f"""<script>window.RC_TRACK={conf};window.dataLayer=window.dataLayer||[];function gtag(){{dataLayer.push(arguments)}}
gtag('consent','default',{{analytics_storage:'denied',ad_storage:'denied',ad_user_data:'denied',ad_personalization:'denied',wait_for_update:500}});
try{{if(localStorage.getItem('rc_consent')==='granted')gtag('consent','update',{{analytics_storage:'granted',ad_storage:'granted',ad_user_data:'granted'}})}}catch(e){{}}
gtag('js',new Date());{cfg}</script>
{loader}"""

TMAX, DMAX = 60, 155
def fit_title(t):
    if "Right Choice" in t and len(t) <= TMAX: return t
    t = t.replace(" | Right Choice Roofing & Chimneys", "").replace(" | Right Choice Roofing", "")
    segs = t.split(" | ")
    while True:
        base = " | ".join(segs)
        if len(base + " | Right Choice Roofing") <= TMAX: return base + " | Right Choice Roofing"
        if len(base) <= TMAX: return base
        if len(segs) == 1: return base[:TMAX - 1].rsplit(" ", 1)[0] + "…"
        segs = segs[:-1]
def fit_desc(d):
    if len(d) <= DMAX: return d
    import re as _re
    ss = _re.split(r"(?<=[.!?])\s+", d)
    while len(" ".join(ss)) > DMAX and len(ss) > 2: del ss[-2]
    d = " ".join(ss)
    return d if len(d) <= DMAX else d[:DMAX - 1].rsplit(" ", 1)[0].rstrip(",;:—-") + "…"
SHORT_SVC = {"roof-repairs": ("Roof Repairs", "leaks, slipped slates, tiles & ridges fixed properly"), "chimney-repairs": ("Chimney Repairs", "repointing, rebuilds, flashing, caps & cowls"),
  "flat-roofs": ("Flat Roofs", "GRP fibreglass & torch-on felt flat roofs"), "new-roofs": ("New Roofs", "full re-roofs in slate & tile, plus new builds"),
  "fascia-soffit-guttering": ("Fascia, Soffits & Gutters", "uPVC fascia, soffit, gutters & downpipes")}
def head(R, title, desc, slug, schemas, og_img="img/og.jpg", noindex=False):
    full = fit_title(title)
    desc = fit_desc(desc)
    sj = "\n".join(f'<script type="application/ld+json">{json.dumps(s, ensure_ascii=False)}</script>' for s in schemas)
    return f"""<!doctype html>
<html lang="en-IE">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{e(full)}</title>
<meta name="description" content="{e(desc)}">
<link rel="canonical" href="{url(slug)}">
<meta name="robots" content="{"noindex,follow" if noindex else "index,follow,max-image-preview:large"}">
{tracking_head()}
<meta name="geo.region" content="IE">
<meta property="og:type" content="website">
<meta property="og:locale" content="en_IE">
<meta property="og:site_name" content="{e(BIZ['name'])}">
<meta property="og:title" content="{e(full)}">
<meta property="og:description" content="{e(desc)}">
<meta property="og:url" content="{url(slug)}">
<meta property="og:image" content="{D}/{og_img}">
<meta name="twitter:card" content="summary_large_image">
<meta name="theme-color" content="#081a36">
<link rel="icon" href="{R}img/icon-32.png" sizes="32x32">
<link rel="apple-touch-icon" href="{R}img/icon-180.png">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Archivo:wght@600;700;800;900&family=Inter:wght@400;500;600;700&display=swap" rel="stylesheet">
<link rel="stylesheet" href="{R}css/style.css?v={VER}">
{sj}
</head>
<body>
"""

def header(R, active=""):
    svc_links = "".join(f'<a href="{L(R, s["slug"])}">{e(s["name"])}</a>' for s in SERVICES)
    area_cols = ""
    for c in COUNTIES:
        area_cols += f'<div><strong>{c["name"]}</strong><a href="{L(R, "roofers-" + c["slug"])}">All of {c["name"]}</a>' + \
            "".join(f'<a href="{L(R, "roofers-" + t)}">{e(TWN[t]["name"])}</a>' for t in c["towns"][:4]) + "</div>"
    area_cols += f'<div><strong>More</strong><a href="{L(R, "areas")}">All areas we cover</a></div>'
    m_svc = "".join(f'<a href="{L(R, s["slug"])}">{e(s["name"])}</a>' for s in SERVICES)
    m_area = "".join(f'<a href="{L(R, "roofers-" + c["slug"])}">Roofers {c["name"]}</a>' for c in COUNTIES)
    return f"""<a class="sr" href="#main">Skip to content</a>
<div class="topbar"><div class="wrap">
 <div class="tb-l"><span><span class="stars">{STARS}</span> 5.0 from {BIZ['reviews']} Google reviews</span><span class="hide-m">{f"Serving all of Co. {LOCAL['name']}" if LOCAL else "Serving 9 counties"} · Fully insured · Free quotes</span></div>
 <div class="tb-r"><a href="mailto:{BIZ['email']}">{BIZ['email']}</a><a href="https://wa.me/{BIZ['wa_intl']}">WhatsApp {BIZ['wa']}</a></div>
</div></div>
<header class="site"><div class="wrap">
 <a class="logo" href="{L(R, '')}" aria-label="{e(BIZ['name'])} home"><img src="{R}img/logo-header.webp" alt="{e(BIZ['name'])}" width="440" height="212"></a>
 <nav class="main" aria-label="Main"><ul>
  <li class="has-dd"><a href="{L(R, 'services')}">Services</a><div class="dd">{svc_links}</div></li>
  <li class="has-dd"><a href="{L(R, 'areas')}">Areas</a><div class="dd cols">{area_cols}</div></li>
  <li><a href="{L(R, 'our-work')}">Our Work</a></li>
  <li><a href="{L(R, 'about')}">About</a></li>
  <li><a href="{L(R, '')}#reviews">Reviews</a></li>
  <li><a href="{L(R, 'contact')}">Contact</a></li>
 </ul></nav>
 <div class="h-cta">
  <a class="h-phone" href="tel:{BIZ['phone_intl']}"><span class="ic">{I['phone']}</span><span><small>Call or text</small><b>{BIZ['phone']}</b></span></a>
  <a class="btn btn-amber" href="#quote">Free Quote</a>
  <button class="burger" aria-label="Menu" aria-expanded="false"><span></span><span></span><span></span></button>
 </div>
</div></header>
<div class="mnav">
 <a href="{L(R, '')}">Home</a>
 <details><summary>Services</summary>{m_svc}</details>
 <details><summary>Areas we cover</summary>{m_area}<a href="{L(R, 'areas')}">All areas</a></details>
 <a href="{L(R, 'our-work')}">Our Work</a>
 <a href="{L(R, 'about')}">About us</a>
 <a href="{L(R, 'contact')}">Contact</a>
 <div class="btns"><a class="btn btn-blue" href="tel:{BIZ['phone_intl']}">{I['phone']} Call</a><a class="btn btn-wa" href="https://wa.me/{BIZ['wa_intl']}">{I['wa']} WhatsApp</a></div>
</div>
<main id="main">
"""

def footer(R):
    svc = "".join(f'<li><a href="{L(R, s["slug"])}">{e(s["name"])}</a></li>' for s in SERVICES)
    cty = "".join(f'<li><a href="{L(R, "roofers-" + c["slug"])}">Roofers {c["name"]}</a></li>' for c in COUNTIES)
    towns = ""
    for c in COUNTIES:
        towns += f'<div><b>{c["name"]}:</b>' + "".join(f'<a href="{L(R, "roofers-" + t)}">Roofer {e(TWN[t]["name"])}</a>' for t in c["towns"]) + "</div>"
    return f"""</main>
<section class="cta"><div class="wrap">
 <div><h2>Need a roofer you can trust?</h2><p>{f"Free, no-obligation quotes anywhere in Co. {LOCAL['name']}." if LOCAL else "Free, no-obligation quotes across Dublin, Meath, Louth, Wicklow, Kildare, Wexford, Westmeath, Cavan &amp; Laois."}</p></div>
 <div class="btns"><a class="btn btn-amber btn-lg" href="tel:{BIZ['phone_intl']}">{I['phone']} Call {BIZ['phone']}</a><a class="btn btn-ghost btn-lg" href="#quote">Get a Free Quote</a></div>
</div></section>
<footer class="site"><div class="wrap">
 <div class="cols">
  <div><a class="flogo" href="{L(R, '')}"><img src="{R}img/logo-header.webp" alt="{e(BIZ['name'])}" width="440" height="212" loading="lazy"></a>
   <p>Roofing &amp; chimney specialists. Honest advice, fair prices and work done properly — fully insured, with free written quotes.</p>
   <p><span style="color:var(--amber)">{STARS}</span> 5.0 · {BIZ['reviews']} Google reviews</p></div>
  <div><h4>Services</h4><ul>{svc}</ul></div>
  <div><h4>Areas</h4><ul>{cty}<li><a href="{L(R, 'areas')}">All areas</a></li></ul></div>
  <div><h4>Contact</h4><ul>
   <li><a href="tel:{BIZ['phone_intl']}">Call / text: {BIZ['phone']}</a></li>
   <li><a href="https://wa.me/{BIZ['wa_intl']}">WhatsApp: {BIZ['wa']}</a></li>
   <li><a href="mailto:{BIZ['email']}">{BIZ['email']}</a></li>
   <li><a href="{BIZ['google']}" rel="noopener" target="_blank">Find us on Google</a></li>
   <li><a href="{BIZ['facebook']}" rel="noopener" target="_blank">Follow us on Facebook</a></li>
   <li><a href="{L(R, 'our-work')}">Our work</a></li>
   <li><a href="{L(R, 'about')}">About us</a></li></ul></div>
 </div>
 <div class="towns">{towns}</div>
 {nap()}
 <div class="base"><span>© <span id="yr">{datetime.date.today().year}</span> {e(BIZ['name'])}. All rights reserved. · <a href="{L(R, 'privacy-policy')}">Privacy policy</a> · <button type="button" class="linkish" data-cookie-settings>Cookie settings</button></span><a class="made-by" href="https://almlabmarketing.com" target="_blank" rel="noopener">Website made by <img src="https://almlabmarketing.com/almlab-credit.png" alt="AlmLab" width="106" height="40" loading="lazy"></a></div>
</div></footer>
<nav class="mbar" aria-label="Quick contact">
 <a href="tel:{BIZ['phone_intl']}">{I['phone']}Call</a>
 <a class="w" href="https://wa.me/{BIZ['wa_intl']}">{I['wa']}WhatsApp</a>
 <a class="q" href="#quote">{I['quote']}Free Quote</a>
</nav>
<div class="lightbox" aria-hidden="true"><button aria-label="Close">×</button><img alt=""></div>
{cookie_banner(R)}
<script src="{R}js/main.js?v={VER}" defer></script>
</body>
</html>
"""

def base_place():
    if BIZ["base_town"] and BIZ["base_county"]: return f'{BIZ["base_town"]}, Co. {BIZ["base_county"]}'
    return BIZ["base_town"] or (f'Co. {BIZ["base_county"]}' if BIZ["base_county"] else "")

def nap():
    """Company name, base town/county, phone and email: shown in the footer of every page."""
    place = f'<span>{I["pin"]} Based in {e(base_place())}</span>' if base_place() else ""
    return f"""<div class="nap"><b>{e(BIZ['name'])}</b>{place}<a href="tel:{BIZ['phone_intl']}">{I['phone']} {BIZ['phone']}</a><a href="mailto:{BIZ['email']}">{I['mail']} {BIZ['email']}</a></div>"""

def cookie_banner(R):
    return f"""<div class="cookie" role="dialog" aria-live="polite" aria-label="Cookie consent" hidden>
 <p>We'd like to use Google Analytics and Google Ads cookies to see how the site is used and measure our ads. They're only set if you accept. <a href="{L(R, 'privacy-policy')}">Privacy policy</a></p>
 <div class="ck-btns"><button type="button" class="btn btn-outline" data-consent="denied">Decline</button><button type="button" class="btn btn-blue" data-consent="granted">Accept</button></div>
</div>"""

WEB3FORMS_KEY = "fe6648ac-7127-4393-83a3-d2ba4a68011d"

def quote_card(heading="Get your free quote", sub="Tell us about the job and we'll get straight back to you.", area="", service="", hlevel="h2"):
    opts = "".join(f'<option{" selected" if o == service else ""}>{e(o)}</option>' for o in QUOTE_OPTIONS)
    return f"""<div class="quote-card" id="quote">
 <div class="qc-head"><span class="qc-tag">Free quote · No call-out charge</span><{hlevel}>{e(heading)}</{hlevel}><p>{e(sub)}</p></div>
 <form class="form" action="https://api.web3forms.com/submit" method="POST" novalidate>
  <input type="hidden" name="access_key" value="{WEB3FORMS_KEY}">
  <input type="hidden" name="subject" value="New quote request — Right Choice Roofing website">
  <input type="hidden" name="from_name" value="Right Choice Roofing website">
  <input type="checkbox" name="botcheck" class="hp" tabindex="-1" autocomplete="off" aria-hidden="true">
  <div class="row row-tel"><div><label for="q-name">Name</label><input id="q-name" name="name" autocomplete="name" placeholder="Your name" required></div>
  <div><label for="q-phone">Phone</label><div class="tel"><span class="cc" aria-hidden="true">+353</span><input id="q-phone" name="phone" type="tel" inputmode="numeric" autocomplete="tel-national" maxlength="16" placeholder="85 123 4567" aria-label="Phone number, after +353" required></div></div></div>
  <div><label for="q-email">Email (optional)</label><input id="q-email" name="email" type="email" autocomplete="email" inputmode="email" maxlength="120" placeholder="you@example.com"></div>
  <div class="row"><div><label for="q-area">Town / area</label><input id="q-area" name="area" value="{e(area)}" placeholder="e.g. {e(TWN[LOCAL["towns"][0]]["name"]) if LOCAL else "Swords"}" autocomplete="address-level2"></div>
  <div><label for="q-svc">What do you need?</label><select id="q-svc" name="service"><option value="">Choose…</option>{opts}</select></div></div>
  <div><label for="q-det">Details (optional)</label><textarea id="q-det" name="details" rows="2" placeholder="e.g. leak above the back bedroom after the storm"></textarea></div>
  <p class="err" role="alert">Please add your name and phone number.</p>
  <button type="submit" class="btn btn-amber btn-submit">{I['quote']} <span>Send my free quote request</span></button>
  <button type="button" class="wa-alt" data-send="wa">{I['wa']} or send it on WhatsApp instead</button>
  <p class="note">{I['shield']} Fully insured · <span class="stars">{STARS}</span> {BIZ['reviews']} Google reviews · or call <a href="tel:{BIZ['phone_intl']}">{BIZ['phone']}</a></p>
 </form>
</div>"""

def trust_strip():
    items = [("shield", "Fully insured", "Public liability on every job"), ("doc", "Free written quotes", "No call-out charge"),
             ("star", f"5.0 ★ · {BIZ['reviews']} reviews", "Every Google review is 5 stars"), ("bolt", "Storm &amp; emergency", "Fast response on leaks")]
    marq = "".join(f"<span>{e(s['name'].split(' (')[0])}</span>" for s in SERVICES) + "<span>Free Quotes</span><span>Fully Insured</span>"
    return '<section class="trust"><div class="wrap"><div class="trust-card">' + "".join(
        f'<div class="it"><span class="ic">{I[i]}</span><div><b>{t}</b><span>{s}</span></div></div>' for i, t, s in items) + \
        f'</div></div></section><div class="marquee" aria-hidden="true"><div class="track">{marq}{marq}{marq}</div></div>'

def svc_cards(R, link_fn=None, title_fn=None, only=None):
    out = []
    for s in SERVICES:
        if only and s["slug"] not in only: continue
        href = link_fn(s) if link_fn else L(R, s["slug"])
        t = title_fn(s) if title_fn else s["name"]
        lis = "".join(f"<li>{e(b)}</li>" for b in s["bullets"][:4])
        out.append(f'<a class="svc" href="{href}"><div class="ph">{img(R, s["img"])}</div><div class="bd"><h3>{e(t)}</h3><p>{e(s["short"])}</p><ul>{lis}</ul><span class="more">Learn more</span></div></a>')
    return "".join(out)

def why_split(R, place="your area", imgkey="onsite"):
    feats = [("shield", "Fully insured", "Public-liability cover on every job, for complete peace of mind."),
             ("doc", "Free, honest quotes", "Clear written prices. No call-out charge, no pressure, no surprises."),
             ("van", "3–4 vans on the road daily", f"Crews out working across {place} every day — we come to you."),
             ("check", "Reliable &amp; tidy", "We turn up when we say, do the job right and leave the site clean.")]
    f = "".join(f'<div class="f"><span class="ic">{I[i]}</span><div><b>{t}</b><span>{d}</span></div></div>' for i, t, d in feats)
    second = "slate" if imgkey != "slate" else "chimney"
    return f"""<section class="why"><div class="wrap split">
 <div class="media">{img(R, imgkey, "m1")}{img(R, second, "m2")}</div>
 <div><span class="eyebrow">Why Right Choice</span><h2>Roofing done properly, first time</h2>
 <p class="lead">We're a hands-on roofing and chimney team. The people who quote your job are the people who do it — and we stand over every roof we touch.</p>
 <div class="feat">{f}</div>
 <div class="btns" style="margin-top:30px"><a class="btn btn-blue" href="#quote">Get a free quote</a><a class="btn btn-outline" href="tel:{BIZ['phone_intl']}">{I['phone']} {BIZ['phone']}</a></div></div>
</div></section>"""

def reviews_block(R):
    return f"""<section class="reviews" id="reviews"><div class="wrap">
 <div><span class="eyebrow light">Google reviews</span><h2>{BIZ['reviews']} reviews. Every single one five stars.</h2>
 <div class="big-rating"><span class="n">5.0</span><div><div class="stars">{STARS}</div><span>Rated by {BIZ['reviews']} customers on Google</span></div></div>
 <p>When did you last see a roofer with a flawless record? Read them for yourself — and if we've done work for you, we'd love you to add yours.</p>
 <div class="btns" style="margin-top:22px"><a class="btn btn-amber" href="{BIZ['google']}" target="_blank" rel="noopener">{I['g']} Read our Google reviews</a><a class="btn btn-ghost" href="{BIZ['google']}" target="_blank" rel="noopener">Leave a review</a></div></div>
 <div class="stats"><div class="s"><b>{BIZ['reviews']}</b><span>Google reviews</span></div><div class="s"><b>5.0</b><span>Average rating</span></div><div class="s"><b>100%</b><span>Five-star</span></div></div>
</div></section>"""

def gallery(R, keys=None):
    items = GALLERY if keys is None else [g for g in GALLERY if g[0] in keys]
    return '<div class="gallery">' + "".join(
        f'<figure class="{c}">{img(R, k)}<figcaption><small>{e(cat)}</small>{e(cap)}</figcaption></figure>' for k, cat, cap, c in items) + "</div>"

def steps_block(place=""):
    st = [("Call, text or WhatsApp", "Tell us what's wrong — a photo helps. We'll arrange a time to call out."),
          ("Free survey & quote", "We inspect the roof, explain what we find and give you a clear written price."),
          ("Work done properly", "We turn up when agreed, keep your home protected and do the job right."),
          ("Clean-up & sign-off", "Site left clean, before-and-after photos, and we stand over our work.")]
    s = "".join(f'<div class="step"><h3>{t}</h3><p>{d}</p></div>' for t, d in st)
    return f'<section class="bg-2"><div class="wrap"><div class="center" style="margin-bottom:44px"><span class="eyebrow">How it works</span><h2>Simple from first call to finished roof</h2></div><div class="steps">{s}</div></div></section>'

def faq_block(faqs, title="Common questions", bg="bg-2"):
    d = "".join(f"<details><summary>{e(q)}</summary><div><p>{e(a)}</p></div></details>" for q, a in faqs)
    return f'<section class="{bg}" id="faq"><div class="wrap"><div class="center" style="margin-bottom:40px"><span class="eyebrow">FAQ</span><h2>{e(title)}</h2></div><div class="faq">{d}</div></div></section>'

def crumbs_html(R, items):
    parts = []
    for i, (n, s) in enumerate(items):
        parts.append(e(n) if i == len(items) - 1 else f'<a href="{L(R, s)}">{e(n)}</a>')
    return '<nav class="crumbs" aria-label="Breadcrumb">' + "<span>/</span>".join(parts) + "</nav>"

MONTAGE = ["onsite", "progress", "slate", "repairs", "chimney", "grp", "natslate", "felt"]

LOCAL = None  # county dict while building that county's own pages: keeps the page 100% local
def local_towns(c):
    names = [TWN[t]["name"] for t in c["towns"]]
    extra = [x for x in TWN[c["towns"][0]].get("near", []) if x not in names][:3]
    return names + extra
def phero(R, crumbs, h1, sub, imgkey, form=None, ctas=True, home=False):
    """Hero used on every page: photo montage background, headline left, quote form in the hero."""
    keys = ([imgkey] if imgkey in MONTAGE else []) + [k for k in MONTAGE if k != imgkey]
    tiles = "".join(f'<img src="{R}img/{IMG[k][0]}" alt="" width="{IMG[k][2]}" height="{IMG[k][3]}" {"fetchpriority=high" if i == 0 else "decoding=async"}>' for i, k in enumerate(keys[:8]))
    rating = f'<a class="rating-pill" href="{BIZ["google"]}" target="_blank" rel="noopener"><span class="g">{I["g"]}</span><span class="stars">{STARS}</span> <b>5.0</b> · {BIZ["reviews"]} Google reviews</a>'
    btns = f'<div class="btns"><a class="btn btn-amber btn-lg" href="tel:{BIZ["phone_intl"]}">{I["phone"]} Call {BIZ["phone"]}</a><a class="btn btn-ghost btn-lg" href="https://wa.me/{BIZ["wa_intl"]}">{I["wa"]} WhatsApp us</a></div>'
    ticks = f'<ul class="ticks"><li>{I["check"]} Fully insured</li><li>{I["check"]} Free written quotes</li><li>{I["check"]} Storm &amp; emergency repairs</li><li>{I["check"]} 3–4 vans on the road daily</li></ul>'
    cr = crumbs_html(R, crumbs) if crumbs else ""
    return f"""<section class="hero{' home' if home else ''}">
 <div class="montage" aria-hidden="true">{tiles}</div>
 <div class="wrap">
  <div class="h-head">{cr}{rating}<h1>{h1}</h1><div class="h-areas">{I["pin"]}<span>{(f'<b>Covering all of Co. {LOCAL["name"]}:</b> ' + " · ".join(e(x) for x in local_towns(LOCAL))) if LOCAL else ('<b>Areas we cover:</b> ' + " · ".join(f'<a href="{L(R, "roofers-" + c["slug"])}">{c["name"]}</a>' for c in COUNTIES))}</span></div></div>
  {form or quote_card()}
  <div class="h-rest"><p class="sub">{sub}</p>{btns}{ticks}</div>
 </div>
</section>
""" + trust_strip()

def sidebar(R, title, links, current=""):
    lis = "".join(f'<li><a class="{"on" if h == current else ""}" href="{h}">{e(t)}</a></li>' for t, h in links)
    return f"""<aside class="side">
 <div class="box dark"><h3>Talk to a roofer today</h3><p>Free quotes, no call-out charge.</p><a class="big" href="tel:{BIZ['phone_intl']}">{BIZ['phone']}</a>
  <a class="btn btn-amber" href="tel:{BIZ['phone_intl']}">{I['phone']} Call now</a><a class="btn btn-wa" href="https://wa.me/{BIZ['wa_intl']}">{I['wa']} WhatsApp</a></div>
 <div class="box"><h3>{e(title)}</h3><ul>{lis}</ul></div>
 <div class="box"><div class="mini-rating">{I['g'].replace('<svg', '<svg width="26" height="26"')}<div><span class="stars">{STARS}</span> <b>5.0</b><br>{BIZ['reviews']} Google reviews</div></div></div>
</aside>"""

def render_body(blocks, R):
    out = []
    for kind, val in blocks:
        if kind == "h2": out.append(f"<h2>{e(val)}</h2>")
        elif kind == "h3": out.append(f"<h3>{e(val)}</h3>")
        elif kind == "p": out.append(f"<p>{val}</p>")
        elif kind == "check": out.append('<ul class="check">' + "".join(f"<li>{e(x)}</li>" for x in val) + "</ul>")
        elif kind == "callout": out.append(f'<div class="callout">{val}</div>')
        elif kind == "img": out.append(img(R, val, "pic"))
        elif kind == "html": out.append(val)
    return "".join(out)

def write(slug, content, priority="0.7"):
    path = os.path.join(ROOT, slug, "index.html") if slug else os.path.join(ROOT, "index.html")
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8") as fh: fh.write(content)
    if slug != "404": PAGES.append((slug, priority))

def areas_grid(R):
    out = ""
    for c in COUNTIES:
        out += f'<a class="area" href="{L(R, "roofers-" + c["slug"])}"><span class="pin">{I["pin"]}</span><h3>{c["name"]}</h3><p>{e(c["blurb"])}</p><span class="more">Roofers {c["name"]}</span></a>'
    return out

# ================================================================== PAGES
def build_home():
    R = "/"
    schemas = [biz_schema(), {"@context": "https://schema.org", "@type": "WebSite", "@id": D + "/#website", "url": D + "/", "name": BIZ["name"], "publisher": {"@id": D + "/#business"}}, faq_schema(HOME_FAQS)]
    h = head(R, "Roofers Dublin, Meath & Louth | Right Choice Roofing",
             "Roofers in Dublin, Meath, Louth & 6 more counties: roof repairs, re-roofs, chimneys, flat roofs & gutters. 5★ from 96 Google reviews. Free quotes.", "", schemas)
    town_chips = "".join(f'<a href="{L(R, "roofers-" + t["slug"])}">{e(t["name"])}</a>' for t in TOWNS)
    body = f"""
{phero(R, None, "Roofing &amp; Chimney Specialists in <em>Dublin, Meath, Louth &amp; Wicklow</em>", "Roof repairs, full re-roofs, chimney rebuilds, flat roofs and leadwork — honest, reliable work from a trusted team serving Dublin, Meath, Louth and beyond.", "onsite", quote_card("Get your free quote", "Tell us about your roof or chimney and we'll get straight back to you.", hlevel="h2"), home=True)}
<section id="services"><div class="wrap">
 <div class="head"><div><span class="eyebrow">What we do</span><h2>Complete roofing &amp; chimney services</h2></div><p class="lead" style="max-width:480px;margin:0">One trusted team for everything roof and chimney — repairs, replacements and restoration.</p></div>
 <div class="grid g3">{svc_cards(R, only=[s["slug"] for s in SERVICES[:6]])}</div>
 <p class="also center">Roof leaking after a storm? See <a href="{L(R, 'storm-emergency-repairs')}">storm &amp; emergency roof repairs</a>.</p>
</div></section>
{why_split(R, "Dublin, Meath, Louth and the surrounding counties")}
<section class="bg-2" id="work"><div class="wrap">
 <div class="head"><div><span class="eyebrow">Our work</span><h2>Recent jobs</h2></div><a class="btn btn-outline" href="{L(R, 'our-work')}">View all projects</a></div>
 {gallery(R, ["progress", "slate", "chimney", "repairs", "grp", "felt", "flat", "onsite"])}
</div></section>
{reviews_block(R)}
<section id="areas"><div class="wrap">
 <div class="center" style="margin-bottom:44px"><span class="eyebrow">Areas we cover</span><h2>Roofers serving 9 counties</h2><p class="lead">With 3–4 vans on the road daily, we cover Dublin, Meath, Louth, Wicklow, Kildare, Wexford, Westmeath, Cavan &amp; Laois.</p></div>
 <div class="areas">{areas_grid(R)}</div>
 <div class="chips" style="justify-content:center;margin-top:34px">{town_chips}</div>
 <div class="loc-links"><h3>Find a roofer in your county</h3>{"".join(f'<p><a class="cty" href="{L(R, "roofers-" + c["slug"])}">Roofers {c["name"]}</a>' + "".join(f'<a href="{L(R, sv + "-" + c["slug"])}">{e(SHORT_SVC[sv][0])} {c["name"]}</a>' for sv in COMBO_SERVICES) + "</p>" for c in COUNTIES)}</div>
</div></section>
{steps_block()}
{faq_block(HOME_FAQS, bg="")}
"""
    write("", h + header(R) + body + footer(R), "1.0")

def build_services_index():
    R = "/"
    crumbs = [("Home", ""), ("Services", "services")]
    h = head(R, "Roofing & Chimney Services | Repairs, Re-Roofs, Flat Roofs",
             "All our roofing & chimney services: roof repairs, re-roofs, chimney repairs, GRP flat roofs, leadwork, fascia, soffit & guttering. Free quotes.", "services",
             [biz_schema(), crumbs_schema(crumbs)])
    body = phero(R, crumbs, "Roofing &amp; Chimney Services", "From a single slipped slate to a complete new roof — everything your roof and chimney needs, done properly by one trusted team.", "felt") + \
        f'<section><div class="wrap"><div class="grid g3">{svc_cards(R)}</div></div></section>' + steps_block()
    write("services", h + header(R) + body + footer(R), "0.8")

def build_service(s):
    R = "/"
    slug = s["slug"]
    crumbs = [("Home", ""), ("Services", "services"), (s["name"], slug)]
    nm = s['name'].split(' (')[0]
    desc = next(d for d in [f"{nm}: {s['short']} Serving Dublin, Meath, Louth & beyond. Free quotes: {BIZ['phone']}.", f"{nm}: {s['short']} Free quotes: {BIZ['phone']}.", f"{s['short']} Free quotes: {BIZ['phone']}."] if len(d) <= DMAX)
    schemas = [biz_schema(), crumbs_schema(crumbs), service_schema(s["name"], slug, [f"County {c['name']}" for c in COUNTIES], s["short"]), faq_schema(s["faqs"])]
    h = head(R, s["title"], desc, slug, schemas)
    area_links = []
    if slug in COMBO_SERVICES:
        area_links = "".join(f'<a href="{L(R, slug + "-" + c["slug"])}">{e(s["name"].split(" (")[0])} {c["name"]}</a>' for c in COUNTIES)
    else:
        area_links = "".join(f'<a href="{L(R, "roofers-" + c["slug"])}">Roofers {c["name"]}</a>' for c in COUNTIES)
    blocks = list(s["body"])
    blocks.insert(3, ("img", s["img2"]))
    blocks.append(("h2", f"{s['name']} near you"))
    blocks.append(("p", f"We carry out {s['kw']} right across Dublin, Meath, Louth, Wicklow, Kildare, Wexford, Westmeath, Cavan and Laois."))
    blocks.append(("html", f'<div class="chips">{area_links}</div>'))
    side_links = [(x["name"], L(R, x["slug"])) for x in SERVICES]
    body = phero(R, crumbs, e(s["h1"]), e(s["sub"]), s["img"], quote_card("Free quote for " + s["name"].lower().split(" (")[0], "No call-out charge. We'll get straight back to you.", service="")) + \
        f'<section><div class="wrap content"><div class="prose">{render_body(blocks, R)}</div>{sidebar(R, "Our services", side_links, L(R, slug))}</div></section>' + \
        f'<section class="bg-2"><div class="wrap"><div class="head"><div><span class="eyebrow">Our work</span><h2>Recent jobs</h2></div><a class="btn btn-outline" href="{L(R, "our-work")}">See more</a></div>{gallery(R, [s["img"], s["img2"], "progress", "felt"] if s["img"] != "progress" else ["progress", "felt", "slate", "repairs"])}</div></section>' + \
        faq_block(s["faqs"], f"{s['name']} — FAQs")
    write(slug, h + header(R) + body + footer(R), "0.9")

def build_areas_index():
    R = "/"
    crumbs = [("Home", ""), ("Areas", "areas")]
    h = head(R, "Areas We Cover | Roofers in 9 Counties",
             "Roofers covering Dublin, Meath, Louth, Wicklow, Kildare, Wexford, Westmeath, Cavan and Laois. Find your local roofer.", "areas", [biz_schema(), crumbs_schema(crumbs)])
    sections = ""
    for c in COUNTIES:
        chips = "".join(f'<a href="{L(R, "roofers-" + t)}">{e(TWN[t]["name"])}</a>' for t in c["towns"])
        combos = "".join(f'<a href="{L(R, x + "-" + c["slug"])}">{e(SVC[x]["name"].split(" (")[0])} {c["name"]}</a>' for x in COMBO_SERVICES)
        sections += f'<div style="padding:34px 0;border-bottom:1px solid var(--line)"><h2 style="font-size:1.7rem"><a href="{L(R, "roofers-" + c["slug"])}" style="color:inherit;text-decoration:none">Roofers in {c["name"]}</a></h2><p>{e(c["blurb"])}</p><div class="chips" style="margin-bottom:12px">{chips}</div><div class="chips">{combos}</div></div>'
    body = phero(R, crumbs, "Areas We Cover", "Local roofing and chimney specialists for Dublin, Meath, Louth, Wicklow, Kildare, Wexford, Westmeath, Cavan and Laois.", "onsite") + \
        f'<section><div class="wrap"><div class="areas">{areas_grid(R)}</div>{sections}<p class="also">Not sure if we cover your area? <a href="tel:{BIZ["phone_intl"]}">Call {BIZ["phone"]}</a> and we\'ll tell you straight away.</p></div></section>'
    write("areas", h + header(R) + body + footer(R), "0.8")

def build_county(c):
    R = "/"
    slug = "roofers-" + c["slug"]
    n = c["name"]
    crumbs = [("Home", ""), ("Areas", "areas"), (f"Roofers {n}", slug)]
    faqs = c["faqs"] + [
        (f"Do you give free quotes in {n}?", f"Yes. Quotes are free anywhere in County {n}, with no call-out charge. We'll inspect the job and give you a clear written price."),
        ("Are you insured?", "Yes — we carry public-liability insurance on every job and are happy to confirm cover before we start."),
        (f"Do you do emergency roof repairs in {n}?", f"Yes. For storm damage, leaks and slipped slates in {n} we respond as quickly as possible to make the roof safe and watertight."),
    ]
    desc = f"Trusted roofers in {n}: roof repairs, new roofs, chimney repairs, flat roofs, leadwork & guttering. 5★ from {BIZ['reviews']} Google reviews. Fully insured, free quotes. Call {BIZ['phone']}."
    schemas = [biz_schema(), crumbs_schema(crumbs), service_schema(f"Roofing contractor in County {n}", slug, [f"County {n}"] + [TWN[t]["name"] for t in c["towns"]], desc), faq_schema(faqs)]
    h = head(R, f"Roofers {n} | Roof & Chimney Repairs | Right Choice", desc, slug, schemas)
    intro = "".join(f"<p>{e(p)}</p>" for p in c["intro"])
    combos = "".join(f'<li><a href="{L(R, x + "-" + c["slug"])}">{e(SVC[x]["name"].split(" (")[0])} {n}</a></li>' for x in COMBO_SERVICES)
    svc_grid = svc_cards(R, link_fn=lambda s: L(R, s["slug"] + "-" + c["slug"]) if s["slug"] in COMBO_SERVICES else L(R, s["slug"]),
                         title_fn=lambda s: (s["name"].split(" (")[0] + " " + n) if s["slug"] in COMBO_SERVICES else s["name"], only=[s["slug"] for s in SERVICES[:6]])
    towns = "".join(f'<a class="area" href="{L(R, "roofers-" + t)}"><span class="pin">{I["pin"]}</span><h3>{e(TWN[t]["name"])}</h3><p>{e(", ".join(TWN[t]["near"][:3]))} &amp; nearby</p><span class="more">Roofer {e(TWN[t]["name"])}</span></a>' for t in c["towns"])
    body = phero(R, crumbs, f"Roofers in {n} — Roofing &amp; Chimney Specialists", f"Roof repairs, new roofs, chimney repairs, flat roofs, leadwork, fascia and gutters across County {n}. Fully insured, honest prices and free written quotes.", c["img"],
                 quote_card(f"Free roofing quote in {n}", "No call-out charge. We'll get straight back to you.", area=f"Co. {n}")) + \
        f'<section><div class="wrap content"><div class="prose"><span class="eyebrow">Local roofers in Co. {n}</span><h2>Your local roofing team in {n}</h2>{intro}' + \
        f'<h2>Roofing services in {n}</h2><ul class="check">' + "".join(f"<li>{e(s['name'])}</li>" for s in SERVICES) + "</ul>" + \
        f'<div class="callout"><b>Storm damage in {n}?</b> Leaks and storm repairs are prioritised — call or WhatsApp a photo and we\'ll get to you as fast as we can.</div></div>' + \
        sidebar(R, f"Popular in {n}", [(f"{SVC[x]['name'].split(' (')[0]} {n}", L(R, x + "-" + c["slug"])) for x in COMBO_SERVICES] + [(s["name"], L(R, s["slug"])) for s in SERVICES if s["slug"] not in COMBO_SERVICES]) + "</div></section>" + \
        f'<section class="bg-2"><div class="wrap"><div class="center" style="margin-bottom:40px"><span class="eyebrow">Services</span><h2>What we do in {n}</h2></div><div class="grid g3">{svc_grid}</div></div></section>' + \
        f'<section><div class="wrap"><div class="center" style="margin-bottom:40px"><span class="eyebrow">Towns we cover</span><h2>Roofers across County {n}</h2><p class="lead">We work all over the county — these are just some of the towns we\'re in regularly.</p></div><div class="areas">{towns}</div></div></section>' + \
        why_split(R, f"County {n}") + reviews_block(R) + \
        f'<section><div class="wrap"><div class="head"><div><span class="eyebrow">Our work</span><h2>Recent roofing jobs</h2></div><a class="btn btn-outline" href="{L(R, "our-work")}">View all</a></div>{gallery(R, ["progress", "chimney", "grp", "felt", "slate", "repairs"])}</div></section>' + \
        faq_block(faqs, f"Roofing in {n} — FAQs")
    write(slug, h + header(R) + body + footer(R), "0.9")

def build_combo(sv, c):
    R = "/"
    s = SVC[sv]
    n = c["name"]
    sname = s["name"].split(" (")[0]
    slug = f"{sv}-{c['slug']}"
    crumbs = [("Home", ""), (f"Roofers {n}", "roofers-" + c["slug"]), (f"{sname} {n}", slug)]
    town_names = [TWN[t]["name"] for t in c["towns"]]
    faqs = s["faqs"][:3] + [c["faqs"][0], (f"Do you give free quotes for {s['kw']} in {n}?", f"Yes — free written quotes anywhere in County {n}, with no call-out charge.")]
    st, sb = SHORT_SVC.get(sv, (sname, s['short']))
    desc = f"{st} in {n}: {sb}. Covering {town_names[0]}, {town_names[1]} & all of Co. {n}. Free quotes: {BIZ['phone']}."
    if len(desc) > DMAX: desc = f"{st} in {n}: {sb}. Covering all of Co. {n}. Free quotes: {BIZ['phone']}."
    schemas = [biz_schema(), crumbs_schema(crumbs), service_schema(f"{sname} in County {n}", slug, [f"County {n}"] + town_names, s["short"]), faq_schema(faqs)]
    h = head(R, f"{st} {n} | Free Quotes | Right Choice Roofing" if len(f"{st} {n} | Free Quotes | Right Choice Roofing") <= TMAX else f"{st} {n} | Right Choice Roofing", desc, slug, schemas)
    checklist = next(v for k, v in s["body"] if k == "check")
    towns = "".join(f'<a href="{L(R, "roofers-" + t)}">{e(TWN[t]["name"])}</a>' for t in c["towns"])
    others = [(f"{SVC[x]['name'].split(' (')[0]} {n}", L(R, x + "-" + c["slug"])) for x in COMBO_SERVICES] + [(f"All roofing in {n}", L(R, "roofers-" + c["slug"]))]
    second_p = next(v for k, v in s["body"] if k == "p")
    prose = f"""<span class="eyebrow">{e(sname)} · Co. {n}</span>
<h2>{e(sname)} across County {n}</h2>
<p>{e(c['notes'][sv])}</p>
<p>{e(second_p)}</p>
{img(R, s['img2'], 'pic')}
<h2>What we offer in {n}</h2>
<ul class="check">{''.join(f'<li>{e(x)}</li>' for x in checklist)}</ul>
<h2>Covering all of Co. {n}</h2>
<p>We carry out {e(s['kw'])} in {e(', '.join(town_names[:-1]))} and {e(town_names[-1])}, and everywhere in between. Click your town for local information:</p>
<div class="chips">{towns}</div>
<div class="callout"><b>Free quote, no call-out charge.</b> Call or text {BIZ['phone']}, or WhatsApp a photo to {BIZ['wa']} — we'll get back to you quickly with honest advice.</div>
<p>Read more about our <a href="{L(R, sv)}">{e(s['name'].lower())}</a> service, or see everything we do as <a href="{L(R, 'roofers-' + c['slug'])}">roofers in {n}</a>.</p>"""
    body = phero(R, crumbs, f"{e(sname)} in {n}", f"{e(s['short'])} Serving {e(', '.join(town_names[:4]))} and all of County {n}.", s["img"],
                 quote_card(f"Free {sname.lower()} quote — {n}", "No call-out charge. We'll get straight back to you.", area=f"Co. {n}")) + \
        f'<section><div class="wrap content"><div class="prose">{prose}</div>{sidebar(R, f"Roofing services in {n}", others, L(R, slug))}</div></section>' + \
        reviews_block(R) + steps_block() + faq_block(faqs, f"{sname} in {n} — FAQs")
    write(slug, h + header(R) + body + footer(R), "0.8")

def build_town(t):
    R = "/"
    c = CTY[t["county"]]
    n, cn = t["name"], c["name"]
    slug = "roofers-" + t["slug"]
    crumbs = [("Home", ""), (f"Roofers {cn}", "roofers-" + c["slug"]), (f"Roofer {n}", slug)]
    near = t["near"]
    faqs = [
        (f"Do you cover {n} and nearby areas?", f"Yes — we work in {n} and the surrounding areas including {', '.join(near[:-1])} and {near[-1]}, as well as the rest of County {cn}."),
        (f"How much does a roof repair cost in {n}?", "Every roof is different, so we inspect first and then give you a free, fixed written quote — no call-out charge and no hidden extras."),
        (f"Can you come out quickly in {n}?", f"Yes. Leaks and storm damage are prioritised. Call {BIZ['phone']} or WhatsApp {BIZ['wa']} with a photo and we'll get to you as fast as possible."),
        ("Are you insured?", "Yes — fully insured with public-liability cover on every job."),
    ] + t.get("faqs", [])
    desc = f"Local roofer in {n}, Co. {cn}: roof repairs, chimney repairs, new roofs, flat roofs, fascia & gutters. 5★ from {BIZ['reviews']} Google reviews. Free quotes — call {BIZ['phone']}."
    schemas = [biz_schema(), crumbs_schema(crumbs), service_schema(f"Roofing services in {n}", slug, [f"{n}, County {cn}"] + near, desc), faq_schema(faqs)]
    h = head(R, f"Roofer {n} | Roof & Chimney Repairs | Right Choice" if len(f"Roofer {n} | Roof & Chimney Repairs | Right Choice") <= TMAX else f"Roofer {n}, Co. {cn} | Right Choice Roofing", desc, slug, schemas)
    svc_list = "".join(
        f'<li><a href="{L(R, (s["slug"] + "-" + c["slug"]) if s["slug"] in COMBO_SERVICES else s["slug"])}">{e(s["name"])}</a> — {e(s["short"])}</li>'
        for s in SERVICES)
    sibs = [x for x in c["towns"] if x != t["slug"]]
    prose = f"""<span class="eyebrow">Roofer in {e(n)}</span>
<h2>Roofing &amp; chimney specialists in {e(n)}</h2>
<p>{e(t['about'])}</p>
{"".join(f"<p>{e(x)}</p>" for x in t.get("more", []))}
<p>Whether it's a single slipped slate, a damp chimney breast, a leaking flat roof or a complete new roof, you'll get honest advice, a clear written price and work done properly by a fully insured team with a perfect 5-star record on Google.</p>
<h2>Our services in {e(n)}</h2>
<ul style="padding-left:20px">{svc_list}</ul>
{img(R, t['img'], 'pic')}
<h2>Areas near {e(n)}</h2>
<p>As well as {e(n)} itself, we regularly work in:</p>
<div class="chips">{''.join(f'<span>{e(x)}</span>' for x in near)}</div>
<p style="margin-top:1.2em">Elsewhere in Co. {cn}: {', '.join(f'<a href="{L(R, "roofers-" + x)}">{e(TWN[x]["name"])}</a>' for x in sibs)} — or see all <a href="{L(R, 'roofers-' + c['slug'])}">roofers in {cn}</a>.</p>
<div class="callout"><b>Free quotes in {e(n)}.</b> Call or text {BIZ['phone']}, or WhatsApp a photo of the problem to {BIZ['wa']}.</div>"""
    side_links = [(f"{SVC[x]['name'].split(' (')[0]} {cn}", L(R, x + "-" + c["slug"])) for x in COMBO_SERVICES] + [(f"Roofers {cn}", L(R, "roofers-" + c["slug"]))]
    body = phero(R, crumbs, f"Roofer in {e(n)}", f"Roof repairs, chimney repairs, new roofs, flat roofs and guttering in {e(n)} and across Co. {cn}. Fully insured, free written quotes.", t["img"],
                 quote_card(f"Free roofing quote in {n}", "No call-out charge. We'll get straight back to you.", area=n)) + \
        f'<section><div class="wrap content"><div class="prose">{prose}</div>{sidebar(R, f"Popular in Co. {cn}", side_links)}</div></section>' + \
        reviews_block(R) + \
        f'<section><div class="wrap"><div class="head"><div><span class="eyebrow">Our work</span><h2>Recent jobs</h2></div><a class="btn btn-outline" href="{L(R, "our-work")}">View all</a></div>{gallery(R, ["progress", "chimney", "grp", "repairs"])}</div></section>' + \
        faq_block(faqs, f"Roofer in {n} — FAQs")
    write(slug, h + header(R) + body + footer(R), "0.7")

def build_work():
    R = "/"
    crumbs = [("Home", ""), ("Our Work", "our-work")]
    h = head(R, "Our Work | Recent Roofing & Chimney Projects",
             "Photos of recent re-roofs, natural slate roofs, chimney repairs, GRP flat roofs and fascia work by Right Choice Roofing & Chimneys.", "our-work", [biz_schema(), crumbs_schema(crumbs)])
    body = phero(R, crumbs, "Our Work", "Real roofs, chimneys and flat roofs completed by the Right Choice team — slating, tiling, leadwork, rebuilds and more.", "slate") + \
        f'<section><div class="wrap">{gallery(R)}</div></section>' + reviews_block(R)
    write("our-work", h + header(R) + body + footer(R), "0.6")

def build_about():
    R = "/"
    crumbs = [("Home", ""), ("About us", "about")]
    h = head(R, "About Us | Over 20 Years' Roofing Experience",
             f"Right Choice Roofing & Chimneys is run by John, a roofer with over 20 years' experience. Fully insured, 5★ from {BIZ['reviews']} Google reviews. Free quotes.",
             "about", [biz_schema(), crumbs_schema(crumbs), {"@context": "https://schema.org", "@type": "AboutPage", "name": "About Right Choice Roofing & Chimneys", "url": url("about")}])
    svc = "".join(f'<li><a href="{L(R, s["slug"])}">{e(s["name"])}</a></li>' for s in SERVICES)
    areas = ", ".join(ALL_AREAS[:-1]) + " and " + ALL_AREAS[-1]
    prose = f"""<span class="eyebrow">Our story</span><h2>Over 20 years on Irish roofs</h2>
<p>Right Choice Roofing &amp; Chimneys is run by John, a roofer with over 20 years of hands-on experience. In that time he has repaired, rebuilt and re-roofed homes of every kind, from period houses with natural slate and tall chimneys to modern estate houses, bungalows and farmhouses.</p>
<p>That experience is what you get on every job. John and the team will tell you honestly what your roof or chimney needs, and what it doesn't, and give you a clear written price before any work starts. No call-out charge, no pressure and no surprises. The people who quote your job are the people who do it, and we stand over every roof we touch.</p>
<h2>Where we work</h2>
<p>Today we have 3–4 vans on the road every day, covering {e(areas)}. Whether it's a slipped slate after a storm or a complete new roof, we come to you.</p>
<h2>What we do</h2>
<ul class="check">{svc}</ul>
<h2>Why people choose us</h2>
<p>We're fully insured, we turn up when we say we will, and we leave the site clean. Every one of our {BIZ['reviews']} Google reviews is five stars, and if you've had work done by us we'd love you to add yours.</p>"""
    side = [(s["name"], L(R, s["slug"])) for s in SERVICES]
    body = phero(R, crumbs, "About Right Choice Roofing &amp; Chimneys", "Run by John, with over 20 years' experience on roofs and chimneys. Honest advice, fair prices and work done properly.", "onsite",
                 quote_card("Get your free quote", "Tell us about the job and we'll get straight back to you.")) + \
        f'<section><div class="wrap content"><div class="prose">{prose}</div>{sidebar(R, "Our services", side)}</div></section>' + \
        why_split(R, "Dublin, Meath, Louth and the surrounding counties") + reviews_block(R) + steps_block()
    write("about", h + header(R) + body + footer(R), "0.6")

def build_contact():
    R = "/"
    crumbs = [("Home", ""), ("Contact", "contact")]
    h = head(R, "Contact Us | Free Roofing Quotes | Call 085 862 5446",
             f"Contact Right Choice Roofing & Chimneys for a free quote. Call or text {BIZ['phone']}, WhatsApp {BIZ['wa']} or email {BIZ['email']}.", "contact", [biz_schema(), crumbs_schema(crumbs)])
    cards = f"""<div class="cards">
 <a class="ccard" href="tel:{BIZ['phone_intl']}"><span class="ic">{I['phone']}</span><div><small>Call or text</small><b>{BIZ['phone']}</b></div></a>
 <a class="ccard" href="https://wa.me/{BIZ['wa_intl']}"><span class="ic wa">{I['wa']}</span><div><small>WhatsApp (send us photos)</small><b>{BIZ['wa']}</b></div></a>
 <a class="ccard" href="mailto:{BIZ['email']}"><span class="ic">{I['mail']}</span><div><small>Email</small><b>{BIZ['email']}</b></div></a>
 <a class="ccard" href="{BIZ['google']}" target="_blank" rel="noopener"><span class="ic">{I['g']}</span><div><small>5.0 ★ · {BIZ['reviews']} reviews</small><b>Find us on Google</b></div></a>
 <a class="ccard" href="{BIZ['facebook']}" target="_blank" rel="noopener" style="grid-column:1/-1"><span class="ic">{I['fb']}</span><div><small>Facebook</small><b>Follow us on Facebook</b></div></a>
 <div class="ccard"><span class="ic">{I['pin']}</span><div><small>Areas we cover</small><b>{' · '.join(ALL_AREAS)}</b></div></div>
</div>"""
    body = phero(R, crumbs, "Get a Free Quote", "Call, text, WhatsApp or send the form — we'll get back to you as soon as we can.", "onsite", quote_card("Request a free quote", "Fill this in and we'll get straight back to you.")) + \
        f'<section><div class="wrap"><div class="center" style="margin-bottom:40px"><span class="eyebrow">Get in touch</span><h2>Talk to Right Choice</h2><p class="lead">The quickest way to reach us is a call or text. For leaks and damage, a WhatsApp photo helps us bring the right materials.</p></div>{cards}</div></section>' + \
        faq_block(HOME_FAQS)
    write("contact", h + header(R) + body + footer(R), "0.7")

def simple_hero(R, crumbs, h1, sub=""):
    """Plain dark hero without the quote form, for policy-type pages."""
    return f"""<section class="hero-simple"><div class="wrap">{crumbs_html(R, crumbs)}<h1>{h1}</h1>{f'<p>{sub}</p>' if sub else ''}</div></section>"""

def build_privacy():
    R = "/"
    crumbs = [("Home", ""), ("Privacy policy", "privacy-policy")]
    h = head(R, "Privacy Policy", f"How {BIZ['name']} uses the details you send through our quote form, and how we use cookies.", "privacy-policy", [crumbs_schema(crumbs)])
    who = f"{e(BIZ['name'])}" + (f", based in {e(base_place())}" if base_place() else "")
    prose = f"""<p><em>Last updated: {datetime.date.today().strftime('%-d %B %Y')}</em></p>
<p>This policy explains what personal information {who} (“we”, “us”) collects through this website, why we collect it, how long we keep it, and the choices you have. If you have any questions, email <a href="mailto:{BIZ['email']}">{BIZ['email']}</a> or call <a href="tel:{BIZ['phone_intl']}">{BIZ['phone']}</a>.</p>

<h2>What our quote form collects</h2>
<p>When you send a quote request we receive:</p>
<ul class="plain"><li>your name</li><li>your phone number</li><li>your email address (optional)</li><li>your town or area (optional)</li><li>the type of job you need (optional)</li><li>any details you type in (optional)</li><li>the page of our website you sent the form from</li></ul>
<p>The form is delivered to our email inbox by a form-handling service (Web3Forms), and our email is hosted by Google (Gmail). Both process the information only to deliver it to us.</p>
<p>If you choose to contact us by WhatsApp, phone or email instead, we receive whatever you send us that way. WhatsApp is run by Meta and its own privacy policy applies.</p>

<h2>Why we use it</h2>
<p>We use your details only to respond to your enquiry: to call or message you back, arrange a visit, and give you a quote. If you go ahead with the work, we use them to carry out the job and handle invoicing. The legal basis is taking steps at your request before entering into a contract with you, and our legitimate interest in replying to enquiries.</p>
<p>We never sell your details or use them for unrelated marketing, and we don't add you to a mailing list.</p>

<h2>How long we keep it</h2>
<p>If no work goes ahead, we delete your enquiry within 12 months of your last contact with us. If we do work for you, we keep your details for as long as needed for the job and any guarantee, and for as long as Irish tax law requires us to keep business records (normally 6 years).</p>

<h2>Cookies, Google Analytics and Google Ads</h2>
<p>When you first visit, we ask whether you accept cookies.</p>
<ul class="plain"><li><b>If you accept</b>, we use Google Analytics to see how visitors use the site (for example which pages are visited and whether a quote request was sent), and Google Ads cookies to measure whether our adverts lead to enquiries or calls. These set cookies such as <code>_ga</code>, <code>_ga_*</code> and <code>_gcl_au</code>.</li>
<li><b>If you decline</b>, no Google Analytics or Google Ads cookies are set.</li></ul>
<p>We store your choice in your browser so we don't have to ask on every page. You can change your mind at any time using the <button type="button" class="linkish" data-cookie-settings>Cookie settings</button> link at the bottom of every page.</p>
<p>The site also loads its fonts from Google Fonts, which means your browser connects to Google's servers to download them. This does not set cookies.</p>

<h2>Your rights</h2>
<p>You can ask us for a copy of the information we hold about you, ask us to correct it, or ask us to delete it. Just email <a href="mailto:{BIZ['email']}">{BIZ['email']}</a>. If you're unhappy with how we've handled your information, you can complain to the Data Protection Commission at <a href="https://www.dataprotection.ie" target="_blank" rel="noopener">dataprotection.ie</a>.</p>"""
    body = simple_hero(R, crumbs, "Privacy Policy", "What we collect, why, and the cookie choices you have.") + \
        f'<section><div class="wrap narrow"><div class="prose">{prose}</div></div></section>'
    write("privacy-policy", h + header(R) + body + footer(R), "0.3")

def build_thank_you():
    """Shown after a quote request sends. No menu links; not in the sitemap; noindex."""
    R = "/"
    h = head(R, "Thank You", "Thanks for your quote request.", "thank-you", [], noindex=True)
    body = f"""<header class="site ty-head"><div class="wrap"><a class="logo" href="/" aria-label="{e(BIZ['name'])} home"><img src="{R}img/logo-header.webp" alt="{e(BIZ['name'])}" width="440" height="212"></a></div></header>
<main id="main" class="ty">
 <div class="ty-card">
  <span class="ty-ic">{I['check']}</span>
  <h1>Thanks, we've got your request.</h1>
  <p>We'll call you back shortly.</p>
  <p class="ty-urgent">Urgent? Call <a href="tel:{BIZ['phone_intl']}">{BIZ['phone']}</a>.</p>
  <div class="ty-btns"><a class="btn btn-amber btn-lg" href="tel:{BIZ['phone_intl']}">{I['phone']} Call {BIZ['phone']}</a><a class="btn btn-outline btn-lg" href="/">Back to homepage</a></div>
 </div>
</main>
<footer class="site ty-foot"><div class="wrap">{nap()}<div class="base"><span>© <span id="yr">{datetime.date.today().year}</span> {e(BIZ['name'])}. · <a href="{L(R, 'privacy-policy')}">Privacy policy</a> · <button type="button" class="linkish" data-cookie-settings>Cookie settings</button></span></div></div></footer>
{cookie_banner(R)}
<script src="{R}js/main.js?v={VER}" defer></script>
</body>
</html>
"""
    path = os.path.join(ROOT, "thank-you", "index.html")
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8") as fh: fh.write(h + body)

def build_404():
    R = "/"
    h = head(R, "Page not found", "This page could not be found.", "404", [])
    h = h.replace('<meta name="robots" content="index,follow,max-image-preview:large">', '<meta name="robots" content="noindex">')
    body = phero(R, None, "Sorry, that page has slipped off the roof.", f'The page you were looking for does not exist. Head back to the <a href="/" style="color:#fff">homepage</a> or call us on {BIZ["phone"]}.', "onsite")
    with open(os.path.join(ROOT, "404.html"), "w", encoding="utf-8") as fh:
        fh.write(h + header(R) + body + footer(R))

def build_meta():
    sm = ['<?xml version="1.0" encoding="UTF-8"?>', '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">']
    for slug, p in PAGES:
        sm.append(f"  <url><loc>{url(slug)}</loc><lastmod>{TODAY}</lastmod><priority>{p}</priority></url>")
    sm.append("</urlset>")
    open(os.path.join(ROOT, "sitemap.xml"), "w").write("\n".join(sm) + "\n")
    open(os.path.join(ROOT, "robots.txt"), "w").write(f"User-agent: *\nAllow: /\n\nSitemap: {D}/sitemap.xml\n")
    manifest = {"name": BIZ["name"], "short_name": "Right Choice", "start_url": "/", "display": "standalone", "background_color": "#ffffff", "theme_color": "#081a36",
                "icons": [{"src": "/img/icon-192.png", "sizes": "192x192", "type": "image/png"}]}
    open(os.path.join(ROOT, "site.webmanifest"), "w").write(json.dumps(manifest, indent=1))

if __name__ == "__main__":
    build_home(); build_services_index()
    for s in SERVICES: build_service(s)
    build_areas_index()
    for c in COUNTIES:
        LOCAL = c; build_county(c)
        for sv in COMBO_SERVICES: build_combo(sv, c)
    for t in TOWNS:
        LOCAL = CTY[t["county"]]; build_town(t)
    LOCAL = None
    build_work(); build_about(); build_contact(); build_privacy(); build_thank_you(); build_404(); build_meta()
    print(f"Built {len(PAGES)} pages + 404, sitemap, robots")
