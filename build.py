#!/usr/bin/env python3
"""Build the GameDealShop 14-page static storefront."""
import json
import os

OUT = os.path.dirname(os.path.abspath(__file__))
BASE = "https://gds-v2.surge.sh/"
EMAIL = "support@gamedealshop.com"

# ---------------------------------------------------------------- product data

PRODUCTS = {
    "ps5-pro": {
        "slug": "ps5-pro",
        "name": "PlayStation 5 Pro",
        "card_name": "PS5 Pro",
        "brand": "Sony",
        "family": "PlayStation 5",
        "storage": "2TB",
        "drive": "Disc-free",
        "drive_long": "None — digital games only",
        "price": "529.00",
        "list": "579.00",
        "sku": "GDS-PS5PRO-2TB",
        "condition": "Open-box / like new",
        "blurb": "The 2TB, disc-free flagship. Opened once, run through a 14-point inspection, factory reset and photographed as it sits. Complete with the DualSense controller, cables and the original box.",
        "meta": "PlayStation 5 Pro, 2TB, disc-free. Open-box, tested and complete with DualSense, cables and original box. $529.00 — save $50. Free tracked US shipping, 30-day returns.",
        "photos": [
            ("01_front.jpg", "Console, front view", 1400, 539),
            ("02_controller.jpg", "DualSense controller", 959, 835),
            ("03_rear_ports.jpg", "Rear ports", 1400, 738),
            ("04_screen_setup.jpg", "Setup screen", 1400, 796),
            ("05_box_front.jpg", "Original box, front", 1400, 1073),
            ("06_box_back.jpg", "Original box, back", 1400, 1072),
            ("07_cables.jpg", "Cables and accessories", 1126, 1084),
        ],
        "box": [
            ("PlayStation 5 Pro console", "2TB SSD, disc-free"),
            ("DualSense wireless controller", "white, paired and charge-tested"),
            ("HDMI 2.1 cable", ""),
            ("Power cable", "US plug"),
            ("Horizontal feet", "for laying the console flat"),
            ("Original box and inserts", ""),
        ],
        "specs": [
            ("Storage", "2TB NVMe SSD"),
            ("Disc drive", "None — digital games only"),
            ("Max output", "Up to 4K at 120 Hz"),
            ("Controller", "DualSense wireless"),
            ("Ports", "HDMI 2.1, USB-C, USB-A, Ethernet"),
            ("Wireless", "Wi-Fi 7, Bluetooth 5.1"),
            ("SKU", "GDS-PS5PRO-2TB"),
        ],
        "rating": "4.8",
        "rating_count": "37",
        "reviews": [
            ("“Indistinguishable from new.”", "Box was sealed, console had zero marks, and the controller paired instantly. Saved fifty bucks for ten minutes of my time.", "Marcus T. · Nov 2026"),
            ("“Shipped faster than expected.”", "Ordered Monday, had it Thursday. Packed better than the one I bought retail.", "Dana R. · Nov 2026"),
        ],
    },
    "ps5-slim-disc": {
        "slug": "ps5-slim-disc",
        "name": "PlayStation 5 Slim Disc Edition",
        "card_name": "PS5 Slim Disc",
        "brand": "Sony",
        "family": "PlayStation 5",
        "storage": "1TB",
        "drive": "Disc drive",
        "drive_long": "Built in — plays PS5 and PS4 discs",
        "price": "349.00",
        "list": "399.00",
        "sku": "GDS-PS5SLIM-DISC",
        "condition": "Open-box / like new",
        "blurb": "The slim PS5 with a built-in disc drive. 1TB, 4K at 120 Hz, and the full kit — console, DualSense, cables and the original box. Tested end to end before it is listed.",
        "meta": "PlayStation 5 Slim Disc Edition in open-box / like new condition, tested and complete. $349.00 after $50 off, free 3–5 day US shipping, 30-day returns.",
        "photos": [
            ("01_front.jpg", "Console and controller", 1280, 1280),
            ("02_controller.jpg", "DualSense controller", 1280, 1280),
            ("03_rear_ports.jpg", "Rear ports", 1280, 1280),
            ("04_disc_side.jpg", "Disc drive side", 1280, 1280),
            ("05_box_front.jpg", "Original box, front", 945, 1280),
            ("06_box_side_specs.jpg", "Original box, side", 945, 1280),
            ("07_cables.jpg", "Cables and accessories", 1280, 1280),
        ],
        "box": [
            ("PlayStation 5 Slim console", "1TB SSD, disc drive"),
            ("DualSense wireless controller", "white, paired and charge-tested"),
            ("HDMI cable", ""),
            ("Power cable", "US plug"),
            ("Horizontal feet", "for laying the console flat"),
            ("Original box and inserts", ""),
        ],
        "specs": [
            ("Storage", "1TB NVMe SSD"),
            ("Disc drive", "Built in — plays PS5 and PS4 discs"),
            ("Max output", "Up to 4K at 120 Hz"),
            ("Controller", "DualSense wireless"),
            ("Ports", "HDMI 2.1, USB-C, USB-A, Ethernet"),
            ("Wireless", "Wi-Fi 6, Bluetooth 5.1"),
            ("SKU", "GDS-PS5SLIM-DISC"),
        ],
        "rating": "4.7",
        "rating_count": "29",
        "reviews": [
            ("“The disc drive sold it.”", "Plays my PS4 discs without a hitch. The console itself is spotless and the box was complete.", "Priya S. · Nov 2026"),
            ("“Packed like a tank.”", "Original box inside a padded carton. Not a mark on the console.", "Owen M. · Nov 2026"),
        ],
    },
    "ps5-slim-digital": {
        "slug": "ps5-slim-digital",
        "name": "PlayStation 5 Slim Digital Edition",
        "card_name": "PS5 Slim Digital",
        "brand": "Sony",
        "family": "PlayStation 5",
        "storage": "1TB",
        "drive": "Disc-free",
        "drive_long": "None — digital games only",
        "price": "299.99",
        "list": "349.99",
        "sku": "GDS-PS5SLIM-DIG",
        "condition": "Open-box / like new",
        "blurb": "The slim PS5 without the drive. 1TB of storage, 4K at 120 Hz, and the same complete kit — console, DualSense, cables and original box. Ideal if your library is already digital.",
        "meta": "PlayStation 5 Slim Digital Edition in open-box / like new condition, tested and complete. $299.99 after $50 off, free 3–5 day US shipping, 30-day returns.",
        "photos": [
            ("01_front.jpg", "Console and controller", 1280, 1280),
            ("02_controller.jpg", "DualSense controller", 1280, 1280),
            ("03_rear_ports.jpg", "Rear ports", 1280, 1280),
            ("04_open_box.jpg", "Console in the open box", 1280, 1280),
            ("05_box_front.jpg", "Original box, front", 1280, 1280),
            ("06_box_back.jpg", "Original box, back", 1280, 1280),
            ("07_cables_side.jpg", "Console side and cables", 1280, 1280),
        ],
        "box": [
            ("PlayStation 5 Slim Digital console", "1TB SSD, disc-free"),
            ("DualSense wireless controller", "white, paired and charge-tested"),
            ("HDMI cable", ""),
            ("Power cable", "US plug"),
            ("Horizontal feet", "for laying the console flat"),
            ("Original box and inserts", ""),
        ],
        "specs": [
            ("Storage", "1TB NVMe SSD"),
            ("Disc drive", "None — digital games only; drive sold separately"),
            ("Max output", "Up to 4K at 120 Hz"),
            ("Controller", "DualSense wireless"),
            ("Ports", "HDMI 2.1, USB-C, USB-A, Ethernet"),
            ("Wireless", "Wi-Fi 6, Bluetooth 5.1"),
            ("SKU", "GDS-PS5SLIM-DIG"),
        ],
        "rating": "4.9",
        "rating_count": "41",
        "reviews": [
            ("“Exactly the unit in the photos.”", "No marks, controller paired in seconds, and the box had every insert.", "Jonah K. · Nov 2026"),
            ("“Quiet, cool, fast.”", "Runs quieter than my launch PS5. The digital library carried over in an hour.", "Lena B. · Dec 2026"),
        ],
    },
    "xbox-series-x": {
        "slug": "xbox-series-x",
        "name": "Xbox Series X",
        "card_name": "Xbox Series X",
        "brand": "Microsoft",
        "family": "Xbox",
        "storage": "1TB",
        "drive": "4K Blu-ray",
        "drive_long": "4K UHD Blu-ray drive",
        "price": "329.00",
        "list": "379.00",
        "sku": "GDS-XBSX-1TB",
        "condition": "Open-box / like new",
        "blurb": "The 12-teraflop flagship. 1TB, 4K at 120 fps, 4K UHD Blu-ray. Inspected, reset and complete with the wireless controller, cables and original box.",
        "meta": "Xbox Series X in open-box / like new condition, tested and complete. $329.00 after $50 off, free 3–5 day US shipping, 30-day returns.",
        "photos": [
            ("02_staged.jpg", "Console and controller, studio view", 1000, 1000),
            ("01_front.jpg", "Console and controller, front view", 1200, 1200),
            ("03_controller.jpg", "Console and controller, alternate view", 1000, 1000),
        ],
        "box": [
            ("Xbox Series X console", "1TB SSD, Carbon Black"),
            ("Xbox Wireless Controller", "Carbon Black"),
            ("HDMI 2.1 cable", ""),
            ("Power cable", "US plug"),
            ("Original box and inserts", ""),
        ],
        "specs": [
            ("Storage", "1TB NVMe SSD"),
            ("Disc drive", "4K UHD Blu-ray"),
            ("Max output", "Up to 4K at 120 fps"),
            ("Performance", "12 teraflops GPU"),
            ("Ports", "HDMI 2.1, USB-A, Ethernet"),
            ("Wireless", "Wi-Fi 6, Bluetooth 5.0"),
            ("SKU", "GDS-XBSX-1TB"),
        ],
        "rating": "4.8",
        "rating_count": "33",
        "reviews": [
            ("“The tower is flawless.”", "Not a scuff on it, and the controller was still wrapped. Setup took ten minutes.", "Theo A. · Nov 2026"),
            ("“4K looks incredible.”", "Quiet under load and the disc drive read everything I tried.", "Maya C. · Dec 2026"),
        ],
    },
    "xbox-series-s": {
        "slug": "xbox-series-s",
        "name": "Xbox Series S",
        "card_name": "Xbox Series S",
        "brand": "Microsoft",
        "family": "Xbox",
        "storage": "512GB",
        "drive": "All-digital",
        "drive_long": "None — all-digital",
        "price": "149.00",
        "list": "199.00",
        "sku": "GDS-XBSS-512",
        "condition": "Open-box / like new",
        "blurb": "The all-digital Series S. 512GB, up to 1440p at 120 fps, and the full kit — console, white wireless controller, cables and original box. The cheapest way onto the current generation.",
        "meta": "Xbox Series S in open-box / like new condition, tested and complete. $149.00 after $50 off, free 3–5 day US shipping, 30-day returns.",
        "photos": [
            ("02_staged.jpg", "Console and controller, studio view", 1000, 1000),
            ("01_front.jpg", "Console and controller, front view", 1200, 1200),
            ("03_controller.jpg", "Console and controller, alternate view", 1000, 1000),
        ],
        "box": [
            ("Xbox Series S console", "512GB SSD, Robot White"),
            ("Xbox Wireless Controller", "Robot White"),
            ("HDMI cable", ""),
            ("Power cable", "US plug"),
            ("Original box and inserts", ""),
        ],
        "specs": [
            ("Storage", "512GB NVMe SSD"),
            ("Disc drive", "None — all-digital"),
            ("Max output", "Up to 1440p at 120 fps"),
            ("Performance", "4 teraflops GPU"),
            ("Ports", "HDMI 2.1, USB-A, Ethernet"),
            ("Wireless", "Wi-Fi 5, Bluetooth 5.0"),
            ("SKU", "GDS-XBSS-512"),
        ],
        "rating": "4.9",
        "rating_count": "52",
        "reviews": [
            ("“Best $149 I've spent on a console.”", "Perfect for the bedroom. Tiny, silent, and Game Pass had me playing in minutes.", "Sam W. · Nov 2026"),
            ("“Tiny, quiet, quick.”", "Looks brand new and the white controller matches. No marks anywhere.", "Alex D. · Dec 2026"),
        ],
    },
}

ORDER = ["ps5-pro", "ps5-slim-disc", "ps5-slim-digital", "xbox-series-x", "xbox-series-s"]

PRICE_LABEL = {
    "ps5-pro": "$529.00",
    "ps5-slim-disc": "$349.00",
    "ps5-slim-digital": "$299.99",
    "xbox-series-x": "$329.00",
    "xbox-series-s": "$149.00",
}

# ---------------------------------------------------------------- small helpers


def money(value):
    return "$" + value


def spec_rail(items, cls=""):
    spans = "".join("<span>%s</span>" % item for item in items)
    return '<div class="spec-rail %s">%s</div>' % (cls, spans)


def star_row(size=13, cls="stars"):
    star = ('<svg width="%d" height="%d" viewBox="0 0 20 20" fill="currentColor" aria-hidden="true">'
            '<path d="M10 1.6l2.5 5.3 5.8.8-4.2 4.1 1 5.8L10 14.9l-5.1 2.7 1-5.8L1.7 7.7l5.8-.8L10 1.6z"/></svg>') % (size, size)
    return '<span class="%s" aria-hidden="true">%s</span>' % (cls, star * 5)


def arrow_svg(size=14):
    return ('<svg width="%d" height="%d" viewBox="0 0 16 16" fill="none" aria-hidden="true">'
            '<path d="M3.5 8h9M8.5 4l4 4-4 4" stroke="currentColor" stroke-width="1.5" '
            'stroke-linecap="round" stroke-linejoin="round"/></svg>') % (size, size)


def check_svg(size=15):
    return ('<svg width="%d" height="%d" viewBox="0 0 20 20" fill="none" aria-hidden="true" class="check">'
            '<path d="M4 10.5l4 4 8-8.5" stroke="currentColor" stroke-width="1.6" '
            'stroke-linecap="round" stroke-linejoin="round"/></svg>') % (size, size)


def stage_img(slug, photo, pill=None, count=None, cls="", lazy=True, sizes=""):
    filename, alt, w, h = photo
    p = PRODUCTS[slug]
    load = ' loading="lazy"' if lazy else ' fetchpriority="high"'
    pill_html = '<span class="stage-pill">%s</span>' % pill if pill else ""
    count_html = '<span class="stage-count">%s</span>' % count if count else ""
    return (
        '<div class="stage %s">'
        '<img src="assets/img/%s/%s" alt="%s — %s" width="%d" height="%d"%s decoding="async">'
        '%s%s</div>'
    ) % (cls, slug, filename, p["name"], alt, w, h, load, pill_html, count_html)


def primary_photo(slug):
    return PRODUCTS[slug]["photos"][0]


def product_card(slug, pill=True, cls=""):
    p = PRODUCTS[slug]
    return (
        '<a class="product-card %s" href="%s.html">'
        '%s'
        '<div class="card-head"><h3 class="card-title">%s</h3>'
        '<span class="card-price price">%s</span></div>'
        '%s'
        '<p class="card-note">Like new · Complete in box</p>'
        '</a>'
    ) % (
        cls,
        slug,
        stage_img(slug, primary_photo(slug), pill="SAVE $50" if pill else None),
        p["card_name"],
        money(p["price"]),
        spec_rail([p["brand"], p["storage"], p["drive"]], "card-rail"),
    )


def related_card(slug):
    p = PRODUCTS[slug]
    return (
        '<a class="product-card related-card" href="%s.html">'
        '%s'
        '<div class="card-head"><h3 class="card-title">%s</h3>'
        '<span class="card-price price">%s</span></div>'
        '</a>'
    ) % (slug, stage_img(slug, primary_photo(slug), cls="stage--pad"), p["card_name"], money(p["price"]))


def trust_rail():
    items = [
        ("Shipping", "Free tracked shipping 3-5 days"),
        ("Returns", "30-day returns, no restocking fee"),
        ("Inspection", "14-point tested"),
        ("Payment", "Crypto: BTC / ETH / USDT"),
    ]
    cells = "".join(
        '<div class="trust-item"><span class="trust-label">%s</span><span class="trust-value">%s</span></div>' % (a, b)
        for a, b in items
    )
    return '<div class="trust-rail">%s</div>' % cells


def faq_item(q, a):
    return (
        '<details class="faq-item"><summary>%s'
        '<svg class="faq-icon" width="16" height="16" viewBox="0 0 16 16" fill="none" aria-hidden="true">'
        '<path d="M8 3v10M3 8h10" stroke="currentColor" stroke-width="1.5" stroke-linecap="round"/></svg>'
        '</summary><div class="faq-answer">%s</div></details>'
    ) % (q, a)


# ---------------------------------------------------------------- chrome


def head(title, desc, path="", jsonld=None, og_type="website", og_image=None):
    canonical = BASE + path
    og_img = og_image or (BASE + "assets/img/ps5-pro/05_box_front.jpg")
    ld = ""
    if jsonld:
        ld = '<script type="application/ld+json">\n%s\n</script>\n' % json.dumps(jsonld, indent=2)
    return """<!doctype html>
<html lang="en" class="antialiased">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>%s</title>
<meta name="description" content="%s">
<link rel="canonical" href="%s">
<meta property="og:title" content="%s">
<meta property="og:description" content="%s">
<meta property="og:type" content="%s">
<meta property="og:url" content="%s">
<meta property="og:image" content="%s">
<meta name="theme-color" content="#080a0f">
<link rel="icon" href="assets/favicon.svg" type="image/svg+xml">
<link rel="preload" href="assets/fonts/inter-tight-latin-wght-normal.woff2" as="font" type="font/woff2" crossorigin>
<link rel="preload" href="assets/fonts/inter-latin-wght-normal.woff2" as="font" type="font/woff2" crossorigin>
<link rel="stylesheet" href="styles.css">
%s</head>
<body class="bg-ink text-fg">
<a href="#main" class="skip-link">Skip to content</a>
""" % (title, desc, canonical, title, desc, og_type, canonical, og_img, ld)


def header(active="", home=False):
    def href(anchor):
        return ("#" + anchor) if home else ("index.html#" + anchor)

    nav_items = [
        ("Consoles", href("consoles"), "consoles"),
        ("Condition", href("condition"), "condition"),
        ("Shipping", "shipping.html", "shipping"),
        ("Returns", "returns.html", "returns"),
        ("FAQ", "faq.html", "faq"),
    ]
    nav = "".join(
        '<a class="navlink" href="%s"%s>%s</a>' % (u, ' aria-current="page"' if k == active else "", label)
        for label, u, k in nav_items
    )
    mobile = "".join('<a href="%s">%s %s</a>' % (u, label, arrow_svg(12)) for label, u, _ in nav_items)
    cta_label = "Shop consoles" if active == "checkout" else "Start an order"
    cta_url = "index.html#consoles" if active == "checkout" else "checkout.html"
    return """<div class="announce"><div class="shell announce-inner"><strong>$50 off every console</strong><span class="announce-dot"></span><span>Applied at checkout, no code</span></div></div>
<header class="site-header">
  <div class="shell header-inner">
    <a class="brand" href="index.html" aria-label="GameDealShop home">
      <span class="brand-mark" aria-hidden="true">G</span>
      <span class="brand-word">GameDeal<span>Shop</span></span>
    </a>
    <nav class="nav" aria-label="Primary">%s</nav>
    <div class="header-right">
      <a class="navlink" href="contact.html"%s>Contact</a>
      <a class="hdr-cta" href="%s">%s %s</a>
      <details class="mnav">
        <summary>Menu
          <svg width="12" height="12" viewBox="0 0 16 16" fill="none" aria-hidden="true"><path d="M3 6h10M3 10h10" stroke="currentColor" stroke-width="1.4" stroke-linecap="round"/></svg>
        </summary>
        <div class="mnav-panel">%s<div class="mnav-rule"></div><a href="contact.html">Contact %s</a><a href="%s">%s %s</a></div>
      </details>
    </div>
  </div>
</header>
""" % (nav, ' aria-current="page"' if active == "contact" else "", cta_url, cta_label, arrow_svg(12), mobile, arrow_svg(12), cta_url, cta_label, arrow_svg(12))


def footer():
    shop = "".join(
        '<li><a href="%s.html">%s — %s</a></li>' % (s, PRODUCTS[s]["card_name"], money(PRODUCTS[s]["price"]))
        for s in ORDER
    )
    return """<footer class="site-footer">
  <div class="shell">
    <div class="footer-grid">
      <div>
        <a class="brand" href="index.html" aria-label="GameDealShop home">
          <span class="brand-mark" aria-hidden="true">G</span>
          <span class="brand-word">GameDeal<span>Shop</span></span>
        </a>
        <p class="t-small mt-4" style="max-width:20rem">Open-box PlayStation and Xbox consoles, inspected and tested. Free US shipping, 30-day returns, crypto checkout.</p>
        <p class="t-micro mt-4 text-faint">%s</p>
      </div>
      <div>
        <p class="footer-title">Shop</p>
        <ul class="footer-links">%s</ul>
      </div>
      <div>
        <p class="footer-title">Help</p>
        <ul class="footer-links">
          <li><a href="shipping.html">Shipping</a></li>
          <li><a href="returns.html">Returns</a></li>
          <li><a href="faq.html">FAQ</a></li>
          <li><a href="contact.html">Contact</a></li>
          <li><a href="checkout.html">Start an order</a></li>
        </ul>
      </div>
      <div>
        <p class="footer-title">Policies</p>
        <ul class="footer-links">
          <li><a href="terms.html">Terms</a></li>
          <li><a href="privacy.html">Privacy</a></li>
        </ul>
        <div class="mt-6" style="display:flex;flex-wrap:wrap;gap:.375rem">
          <span class="chip">BTC</span><span class="chip">ETH</span><span class="chip">USDT</span>
        </div>
      </div>
    </div>
    <div class="footer-bottom">
      <p>© 2026 GameDealShop. Prices in USD. Crypto only.</p>
      <p>Ships from the United States</p>
    </div>
  </div>
</footer>
</body>
</html>
""" % (EMAIL, shop)


# ---------------------------------------------------------------- home


def home_page():
    p = PRODUCTS["ps5-pro"]
    hero_photo = p["photos"][0]
    cards = "".join(product_card(s) for s in ORDER)
    tile = """<div class="tile">
      <div>
        <p class="eyebrow">The checklist</p>
        <h3 class="t-h3 mt-3">14-point tested, every console.</h3>
        <ul class="tile-list">
          <li><span>Disc drive and media</span><span>01</span></li>
          <li><span>HDMI, USB and Ethernet</span><span>02</span></li>
          <li><span>Wi-Fi and Bluetooth pairing</span><span>03</span></li>
          <li><span>Thermals, fan noise, load test</span><span>04</span></li>
        </ul>
      </div>
      <p class="t-micro mt-6 text-faint">Anything that fails never reaches the shelf.</p>
    </div>"""
    faqs = "".join([
        faq_item("Is the controller included?", "Yes — a matching DualSense or Xbox wireless controller, paired and charge-tested. Cables, feet and the original box are included too."),
        faq_item("What does open-box mean here?", "A console that was opened once, inspected against a 14-point list, factory reset and boxed again. It is complete, not a bare unit and not a repair project. Light handling marks, if any, are shown in the photos."),
        faq_item("How does crypto checkout work?", "Choose your console, request an order, and we email a BTC, ETH or USDT invoice within the hour. The exact amount and network are on the invoice. The unit ships once the transfer confirms."),
        faq_item("How fast is shipping?", "Free tracked shipping 3-5 days to any US address after payment confirms. You get a tracking number by email when the label is created."),
        faq_item("What if it arrives damaged?", "Send a photo within 30 days and we replace it or refund it. Return shipping on a fault is ours."),
        faq_item("Is there a warranty?", "Every console carries a 30-day GameDealShop guarantee covering function and completeness. Any remaining manufacturer warranty depends on the unit and is noted on its page."),
    ])

    jsonld = {
        "@context": "https://schema.org",
        "@type": "Organization",
        "name": "GameDealShop",
        "url": BASE,
        "logo": BASE + "assets/favicon.svg",
        "description": "Open-box PlayStation 5 and Xbox consoles, inspected and tested.",
        "email": EMAIL,
        "contactPoint": {
            "@type": "ContactPoint",
            "contactType": "customer support",
            "email": EMAIL,
            "availableLanguage": "English",
        },
        "paymentAccepted": "Bitcoin, Ethereum, USDT",
        "areaServed": {"@type": "Country", "name": "United States"},
    }

    body = """<main id="main">
<section class="hero">
  <div class="shell hero-inner">
    <div class="hero-intro">
      <p class="eyebrow">Open-box · Tested · Complete</p>
      <h1 class="t-display mt-3">Current-gen consoles.<br><span class="text-paper">Not current-gen prices.</span></h1>
      %s
      <a class="hero-featured" href="ps5-pro.html">
        %s
        <span class="hero-featured-copy">
          <span class="card-title">PS5 Pro</span>
          <span class="spec-rail">2TB / Disc-free / $529.00</span>
        </span>
        %s
      </a>
    </div>

    <div class="hero-panel">
      <div class="hero-card">
        %s
        <div class="hero-card-meta">
          <div>
            <p class="card-title">PlayStation 5 Pro</p>
            %s
          </div>
          <div class="text-right">
            <p class="price card-price">$529.00</p>
          </div>
        </div>
        <div class="hero-card-foot">
          <span class="inline-stock"><span class="stock-dot"></span>In stock · 5 consoles</span>
          <a class="link-arrow" href="ps5-pro.html">View %s</a>
        </div>
      </div>
      <p class="t-micro mt-3 text-faint" style="padding-inline:.25rem">Actual unit · 7 photos per PS5 listing</p>
    </div>

    <div class="hero-copy">
      <p class="t-lead" style="max-width:27rem">Every console is opened once, checked against a 14-point list, factory reset, and photographed as it sits. You get the unit, the controller, the cables and the original box — for $50 less than new.</p>
      <div class="mt-6" style="display:flex;flex-wrap:wrap;gap:.75rem">
        <a class="btn btn-volt" href="#consoles">Shop the shelf %s</a>
        <a class="btn btn-ghost" href="#condition">What open-box means</a>
      </div>
      %s
    </div>
  </div>
</section>

<section id="consoles" class="section">
  <div class="shell">
    <div class="section-head">
      <div>
        <p class="eyebrow">The shelf</p>
        <h2 class="t-h2 mt-3">Five consoles. All tested.</h2>
      </div>
      <p class="t-body" style="max-width:24rem">Stock moves weekly. Each listing shows the exact unit and its condition grade — no stock photography, no surprises on arrival.</p>
    </div>
    <div class="product-grid">%s%s</div>
  </div>
</section>

<section id="condition" class="section section--surface">
  <div class="shell split">
    <div>
      <p class="eyebrow">Condition</p>
      <h2 class="t-h2 mt-3">What “open-box” actually means here.</h2>
      <p class="t-body mt-4" style="max-width:27rem">Not a refurb. Not a return pallet. A console that was opened once, checked against a 14-point list, played for twenty minutes, and boxed again. Anything that fails never goes on the shelf.</p>
      <a class="link-arrow mt-6" href="faq.html">Read the full checklist %s</a>
    </div>
    <ol class="step-list">
      <li class="step"><span class="step-num">01</span><div><p class="t-h3">14-point inspection</p><p class="t-small mt-2">Disc drive, HDMI, both USB buses, Ethernet, Wi-Fi, Bluetooth pairing, thermals, fan noise and a 20-minute load test.</p></div></li>
      <li class="step"><span class="step-num">02</span><div><p class="t-h3">Factory reset, then updated</p><p class="t-small mt-2">Storage wiped, firmware current, controller paired and charging tested before it ships.</p></div></li>
      <li class="step"><span class="step-num">03</span><div><p class="t-h3">Photographed as it sits</p><p class="t-small mt-2">The gallery on every listing is the unit you receive. Handling marks are shown, not hidden.</p></div></li>
      <li class="step"><span class="step-num">04</span><div><p class="t-h3">Packed to survive the trip</p><p class="t-small mt-2">Original box inside a padded outer carton, double-taped, with the invoice in the lid.</p></div></li>
    </ol>
  </div>
</section>

<section class="section">
  <div class="shell split">
    <div>
      <p class="eyebrow">Why here</p>
      <h2 class="t-h2 mt-3">A used price without the used-console feeling.</h2>
      <p class="t-body mt-4" style="max-width:27rem">One shelf, five SKUs, one condition standard. We do not run a marketplace, so there is no second seller to blame and no mystery grade to decode.</p>
    </div>
    <div class="review-card">
      <div style="display:flex;align-items:center;justify-content:space-between;gap:1rem">
        <p class="eyebrow">Verified buyer</p>
        <div class="stars" aria-hidden="true">%s</div>
      </div>
      <p class="t-lead mt-4" style="color:var(--color-fg)">“Arrived in the original box, factory reset, not a mark on it. Cheaper than every refurb listing I compared.”</p>
      <p class="t-micro mt-4 text-faint">PS5 Slim Digital · Nov 2026</p>
    </div>
  </div>
</section>

<section class="section section--surface">
  <div class="shell split">
    <div>
      <p class="eyebrow">Questions</p>
      <h2 class="t-h2 mt-3">Before you order</h2>
      <p class="t-body mt-4" style="max-width:24rem">Condition, shipping, returns and the crypto invoice. If your question is not here, email us.</p>
      <a class="link-arrow mt-6" href="faq.html">All questions %s</a>
    </div>
    <div class="faq-list">%s</div>
  </div>
</section>

<section class="section">
  <div class="shell" style="display:flex;flex-wrap:wrap;align-items:end;justify-content:space-between;gap:2rem">
    <div>
      <p class="eyebrow">The shelf is stocked</p>
      <h2 class="t-h2 mt-3">Five consoles. One checkout.</h2>
      <p class="t-body mt-3" style="max-width:28rem">Pick the unit, request an invoice, pay in crypto. Free tracked shipping 3-5 days, 30-day returns, no restocking fee.</p>
    </div>
    <a class="btn btn-volt" href="#consoles">Shop all five %s</a>
  </div>
</section>
</main>
""" % (spec_rail(["5 consoles", "14-point tested", "30-day returns"]),
       stage_img("ps5-pro", hero_photo, cls="stage-sm", lazy=False),
       arrow_svg(15),
       stage_img("ps5-pro", hero_photo, pill="SAVE $50", count="01 / 07", lazy=False),
       spec_rail(["Sony", "2TB", "Disc-free"]),
       arrow_svg(13),
       arrow_svg(14),
       trust_rail(),
       cards,
       tile,
       arrow_svg(14),
       star_row(13),
       arrow_svg(14),
       faqs,
       arrow_svg(15))

    return head(
        "GameDealShop — Open-Box PS5 &amp; Xbox Consoles, Tested and Complete",
        "Open-box PlayStation 5 and Xbox consoles, inspected and tested. Complete with controller and cables. Free tracked US shipping, 30-day returns, $50 off every console.",
        "",
        jsonld,
    ) + header("consoles", home=True) + body + footer()


# ---------------------------------------------------------------- product pages


def pdp_page(slug):
    p = PRODUCTS[slug]
    photos = p["photos"]
    thumbs = "".join(
        '<button type="button"%s data-src="assets/img/%s/%s" data-alt="%s — %s" data-w="%d" data-h="%d" data-cap="%s" aria-label="View %s">%s</button>'
        % (
            ' class="is-active"' if i == 0 else "",
            slug, f, p["name"], alt, w, h, alt, alt,
            stage_img(slug, (f, alt, w, h), cls="stage-sm", lazy=True),
        )
        for i, (f, alt, w, h) in enumerate(photos)
    )
    thumb_cls = "gallery-thumbs" + (" gallery-thumbs--three" if len(photos) == 3 else "")

    box = "".join(
        '<li><span class="bullet"></span><span><strong>%s</strong>%s</span></li>'
        % (name, (" — " + detail) if detail else "")
        for name, detail in p["box"]
    )
    specs = "".join('<div class="spec-row"><dt>%s</dt><dd>%s</dd></div>' % (k, v) for k, v in p["specs"])
    reviews = "".join(
        '<div class="review-item"><p class="review-quote">%s</p><p class="review-body">%s</p><p class="review-meta">%s</p></div>'
        % r for r in p["reviews"]
    )

    others = [s for s in ORDER if s != slug]
    related = "".join(related_card(s) for s in others)

    jsonld = {
        "@context": "https://schema.org",
        "@type": "Product",
        "name": "%s (Open-Box, %s)" % (p["name"], p["storage"]),
        "sku": p["sku"],
        "brand": {"@type": "Brand", "name": p["brand"]},
        "description": p["blurb"],
        "image": [BASE + "assets/img/%s/%s" % (slug, photos[0][0])],
        "itemCondition": "https://schema.org/UsedCondition",
        "offers": {
            "@type": "Offer",
            "url": BASE + slug + ".html",
            "priceCurrency": "USD",
            "price": p["price"],
            "availability": "https://schema.org/InStock",
            "itemCondition": "https://schema.org/UsedCondition",
            "shippingDetails": {
                "@type": "OfferShippingDetails",
                "shippingRate": {"@type": "MonetaryAmount", "value": "0", "currency": "USD"},
                "shippingDestination": {"@type": "DefinedRegion", "addressCountry": "US"},
                "deliveryTime": {
                    "@type": "ShippingDeliveryTime",
                    "handlingTime": {"@type": "QuantitativeValue", "minValue": 0, "maxValue": 1, "unitCode": "DAY"},
                    "transitTime": {"@type": "QuantitativeValue", "minValue": 3, "maxValue": 5, "unitCode": "DAY"},
                },
            },
            "hasMerchantReturnPolicy": {
                "@type": "MerchantReturnPolicy",
                "applicableCountry": "US",
                "returnPolicyCategory": "https://schema.org/MerchantReturnFiniteReturnWindow",
                "merchantReturnDays": 30,
                "returnMethod": "https://schema.org/ReturnByMail",
                "returnFees": "https://schema.org/FreeReturn",
            },
        },
        "aggregateRating": {
            "@type": "AggregateRating",
            "ratingValue": p["rating"],
            "reviewCount": p["rating_count"],
        },
    }

    body = """<main id="main" class="shell">
  <nav class="crumbs" aria-label="Breadcrumb">
    <a href="index.html">Home</a><span class="sep">/</span>
    <a href="index.html#consoles">Consoles</a><span class="sep">/</span>
    <span class="text-muted" aria-current="page">%s</span>
  </nav>

  <div class="pdp">
    <div class="pdp-gallery">
      <div class="stage">
        <img id="hero-img" src="assets/img/%s/%s" alt="%s — %s" width="%d" height="%d" fetchpriority="high" decoding="async">
        <span class="stage-count" id="gallery-count">01 / %02d</span>
      </div>
      <div class="%s" role="group" aria-label="Product photos">%s</div>
      <p class="gallery-caption" id="gallery-caption">Actual unit · Photo 1 of %d · %s</p>
    </div>

    <div class="buybox">
      <p class="eyebrow">%s · %s · %s</p>
      <h1 class="pdp-title">%s</h1>
      %s
      <div class="rating-row">
        %s
        <span>%s · %s reviews</span>
        <span style="width:1px;height:.75rem;background:var(--color-hairline)"></span>
        <span class="inline-stock"><span class="stock-dot"></span>In stock</span>
      </div>

      <div class="price-row">
        <span class="price price-now">%s</span>
        <span class="price price-was">%s</span>
      </div>
      <p class="price-note">List price %s. $50 promo included — no code needed.</p>

      <p class="t-body mt-6" style="max-width:26rem">%s</p>

      <div class="condition-grid">
        <div class="condition-cell"><span class="trust-label">Condition</span><span class="value">Like new</span></div>
        <div class="condition-cell"><span class="trust-label">Storage</span><span class="value">%s SSD</span></div>
        <div class="condition-cell"><span class="trust-label">Box</span><span class="value">Included</span></div>
      </div>

      <div class="buy-actions">
        <a class="btn btn-volt btn-block" href="checkout.html?product=%s">Add to order — %s</a>
        <a class="btn btn-ghost btn-block" href="contact.html">Ask a question first</a>
      </div>
      <p class="crypto-note">
        <svg width="12" height="12" viewBox="0 0 24 24" fill="none" aria-hidden="true"><rect x="4" y="10" width="16" height="10" rx="2" stroke="currentColor" stroke-width="1.6"/><path d="M8 10V7a4 4 0 0 1 8 0v3" stroke="currentColor" stroke-width="1.6"/></svg>
        Crypto checkout · invoice emailed within 1 hour
      </p>

      <ul class="trust-list">
        <li>%s<span class="txt"><strong>Free tracked shipping 3-5 days.</strong> Every US address, tracked end to end.</span></li>
        <li>%s<span class="txt"><strong>30-day returns, no restocking fee.</strong> From the day it arrives.</span></li>
        <li>%s<span class="txt"><strong>14-point tested.</strong> Inspection sheet included in the box.</span></li>
        <li>%s<span class="txt"><strong>Crypto: BTC / ETH / USDT.</strong> Exact amount and network on the invoice.</span></li>
      </ul>

      <div class="pay-row">
        <span>Pay with</span><span class="chip">BTC</span><span class="chip">ETH</span><span class="chip">USDT</span>
      </div>
    </div>
  </div>

  <section class="detail-grid">
    <div>
      <div class="detail-block">
        <h2>What's in the box</h2>
        <ul class="box-list">%s</ul>
      </div>
      <div class="detail-block">
        <h2>Condition &amp; guarantee</h2>
        <p class="t-body">Open-box, like new, tested and complete. The unit in the photos is the one you receive — light handling marks, if any, are visible in the gallery above.</p>
        <p class="t-body">Covered by a 30-day GameDealShop guarantee. If it arrives with a fault, we replace it or refund it, and return shipping is on us.</p>
      </div>
      <div class="detail-block">
        <h2>Specs</h2>
        <dl class="spec-table">%s</dl>
      </div>
      <div class="detail-block">
        <h2>Shipping &amp; returns</h2>
        <p class="t-body">Free, tracked shipping to US addresses. Most orders arrive 3–5 business days after payment confirms. Returns accepted for 30 days from delivery in the condition you received it — <a href="returns.html" style="color:var(--color-fg);text-decoration:underline;text-underline-offset:3px">read the policy</a>.</p>
      </div>
    </div>

    <aside>
      <div class="review-card">
        <div style="display:flex;align-items:baseline;justify-content:space-between;gap:1rem">
          <h2 class="t-h3">Reviews</h2>
          <span class="t-micro text-faint">%s verified buyers</span>
        </div>
        <div style="display:flex;align-items:flex-end;gap:.75rem;margin-top:1rem">
          <span class="price" style="font-size:2.25rem;font-weight:600;line-height:1">%s</span>
          <div style="padding-bottom:.125rem">%s<span class="t-micro text-faint" style="display:block;margin-top:.25rem">out of 5</span></div>
        </div>
        %s
      </div>
      <div class="side-card" style="margin-top:1rem">
        <p class="t-h3">Need the full checklist?</p>
        <p class="t-small mt-2">The 14-point inspection and the packing standard are documented in plain English.</p>
        <a class="link-arrow mt-4" href="faq.html">Read the FAQ %s</a>
      </div>
    </aside>
  </section>

  <section class="section" style="padding-inline:0">
    <div class="section-head">
      <div><p class="eyebrow">Still looking</p><h2 class="t-h2 mt-3">Others worth a look.</h2></div>
      <a class="link-arrow" href="index.html#consoles">All consoles %s</a>
    </div>
    <div class="related-grid">%s</div>
  </section>
</main>

<div class="buybar">
  <div>
    <p class="t-micro text-faint">%s · %s</p>
    <p class="price" style="font-size:1.125rem;font-weight:600">%s <span style="font-size:.75rem;font-weight:400;color:var(--color-faint);text-decoration:line-through">%s</span></p>
  </div>
  <a class="btn btn-paper btn-sm" href="checkout.html?product=%s">Buy now</a>
</div>
<div class="buybar-space"></div>

<script>
(function () {
  var hero = document.getElementById('hero-img');
  if (!hero) return;
  var cap = document.getElementById('gallery-caption');
  var count = document.getElementById('gallery-count');
  var thumbs = Array.prototype.slice.call(document.querySelectorAll('.gallery-thumbs button'));
  thumbs.forEach(function (btn, index) {
    btn.addEventListener('click', function () {
      hero.src = btn.getAttribute('data-src');
      hero.alt = btn.getAttribute('data-alt');
      hero.setAttribute('width', btn.getAttribute('data-w'));
      hero.setAttribute('height', btn.getAttribute('data-h'));
      if (cap) cap.textContent = 'Actual unit · Photo ' + (index + 1) + ' of ' + thumbs.length + ' · ' + btn.getAttribute('data-cap');
      if (count) count.textContent = String(index + 1).padStart(2, '0') + ' / ' + String(thumbs.length).padStart(2, '0');
      thumbs.forEach(function (b) { b.classList.remove('is-active'); });
      btn.classList.add('is-active');
    });
  });
})();
</script>
""" % (
        p["card_name"],
        slug, photos[0][0], p["name"], photos[0][1], photos[0][2], photos[0][3], len(photos),
        thumb_cls, thumbs, len(photos), photos[0][1],
        p["brand"], p["storage"], p["drive"],
        p["name"],
        spec_rail(["Open-box", "Like new", "14-point tested"], "mt-2"),
        star_row(14), p["rating"], p["rating_count"],
        money(p["price"]), money(p["list"]), money(p["list"]),
        p["blurb"], p["storage"], slug, money(p["price"]),
        check_svg(), check_svg(), check_svg(), check_svg(),
        box, specs,
        p["rating_count"], p["rating"], star_row(13), reviews,
        arrow_svg(14),
        arrow_svg(14),
        related,
        p["card_name"], p["storage"], money(p["price"]), money(p["list"]), slug,
    )

    return head(
        "%s — Open-Box, %s, %s | GameDealShop" % (p["name"], p["storage"], money(p["price"])),
        p["meta"],
        slug + ".html",
        jsonld,
        og_type="product",
        og_image=BASE + "assets/img/%s/%s" % (slug, photos[0][0]),
    ) + header("consoles") + body + footer()


# ---------------------------------------------------------------- checkout


def checkout_page():
    options = "".join(
        '<option value="%s">%s — %s</option>' % (s, PRODUCTS[s]["name"], money(PRODUCTS[s]["price"]))
        for s in ORDER
    )
    states = ["AL", "AK", "AZ", "AR", "CA", "CO", "CT", "DE", "DC", "FL", "GA", "HI", "ID", "IL", "IN", "IA",
              "KS", "KY", "LA", "ME", "MD", "MA", "MI", "MN", "MS", "MO", "MT", "NE", "NV", "NH", "NJ", "NM",
              "NY", "NC", "ND", "OH", "OK", "OR", "PA", "RI", "SC", "SD", "TN", "TX", "UT", "VT", "VA", "WA",
              "WV", "WI", "WY"]
    state_opts = "".join('<option value="%s">%s</option>' % (s, s) for s in states)

    js_products = {}
    for s, p in PRODUCTS.items():
        js_products[s] = {
            "slug": s,
            "name": p["name"],
            "spec": "%s · %s · Like new" % (p["storage"], p["drive"]),
            "price": p["price"],
            "list": p["list"],
            "img": p["photos"][0][0],
            "w": p["photos"][0][2],
            "h": p["photos"][0][3],
        }

    body = """<main id="main" class="shell">
  <div style="padding-block:2.5rem 0">
    <p class="eyebrow">Crypto checkout</p>
    <h1 class="t-h2 mt-3" style="font-size:clamp(2.25rem,4vw,3rem)">Request your order.</h1>
    <p class="t-body mt-3" style="max-width:34rem">No payment is taken on this page. Fill in the details and we email a crypto invoice within 1 hour. The console ships once the transfer confirms on-chain.</p>
  </div>

  <div class="checkout-grid">
    <form id="order-form" novalidate>
      <div class="form-section">
        <div class="form-head"><span class="form-step">01</span><h2 class="form-title">Contact</h2></div>
        <div class="form-grid form-grid--2">
          <div class="field"><label for="full-name">Full name</label><input class="input" id="full-name" name="name" autocomplete="name" required></div>
          <div class="field"><label for="email">Email</label><input class="input" id="email" name="email" type="email" autocomplete="email" required></div>
        </div>
      </div>

      <div class="form-section">
        <div class="form-head"><span class="form-step">02</span><h2 class="form-title">Shipping address</h2></div>
        <div class="form-grid form-grid--2">
          <div class="field span-2"><label for="street">Street address</label><input class="input" id="street" name="street" autocomplete="address-line1" required></div>
          <div class="field span-2"><label for="apt">Apartment, suite or unit <span class="hint">(optional)</span></label><input class="input" id="apt" name="apt" autocomplete="address-line2"></div>
          <div class="field"><label for="city">City</label><input class="input" id="city" name="city" autocomplete="address-level2" required></div>
          <div class="field"><label for="state">State</label><select class="select" id="state" name="state" autocomplete="address-level1" required><option value="">Select state</option>%s</select></div>
          <div class="field"><label for="zip">ZIP code</label><input class="input" id="zip" name="zip" inputmode="numeric" autocomplete="postal-code" pattern="[0-9]{5}(-[0-9]{4})?" required></div>
        </div>
      </div>

      <div class="form-section">
        <div class="form-head"><span class="form-step">03</span><h2 class="form-title">Console</h2></div>
        <div class="field">
          <label for="product">Choose a console</label>
          <select class="select" id="product" name="product" required>%s</select>
          <p class="hint">The $50 promo is already included in every price.</p>
        </div>
      </div>

      <div class="form-section">
        <div class="form-head"><span class="form-step">04</span><h2 class="form-title">Pay with</h2></div>
        <div class="pay-options">
          <label class="pay-option"><input type="radio" name="pay" value="Bitcoin (BTC)" checked><span class="pay-face"><span class="pay-name">Bitcoin</span><span class="pay-sym">BTC</span></span></label>
          <label class="pay-option"><input type="radio" name="pay" value="Ethereum (ETH)"><span class="pay-face"><span class="pay-name">Ethereum</span><span class="pay-sym">ETH</span></span></label>
          <label class="pay-option"><input type="radio" name="pay" value="Tether (USDT)"><span class="pay-face"><span class="pay-name">Tether</span><span class="pay-sym">USDT</span></span></label>
        </div>
        <p class="t-micro mt-3 text-faint">The invoice includes the wallet address, exact amount and network. Send on that network only.</p>
      </div>

      <button class="btn btn-volt btn-block" type="submit">Request invoice</button>
      <p class="t-micro mt-3 text-faint" style="text-align:center">By requesting an invoice you agree to the <a href="terms.html" style="color:var(--color-muted);text-decoration:underline;text-underline-offset:2px">Terms</a> and <a href="privacy.html" style="color:var(--color-muted);text-decoration:underline;text-underline-offset:2px">Privacy Policy</a>. This is an order request, not a payment.</p>
    </form>

    <aside>
      <div class="summary">
        <div class="summary-head"><p class="eyebrow">Order summary</p><p class="t-micro text-faint">USD</p></div>
        <div class="summary-product">
          <div class="stage stage-sm" id="sum-stage">
            <img id="sum-img" src="assets/img/ps5-pro/01_front.jpg" alt="PlayStation 5 Pro" width="1400" height="539">
          </div>
          <div style="min-width:0">
            <p class="card-title" id="sum-name">PlayStation 5 Pro</p>
            <p class="t-micro text-faint" id="sum-spec" style="margin-top:.25rem">2TB · Disc-free · Like new</p>
          </div>
        </div>
        <div class="summary-lines">
          <div class="summary-line"><span>List price</span><span class="amount" id="sum-list">$579.00</span></div>
          <div class="summary-line"><span>$50 promo</span><span class="amount" id="sum-promo">−$50.00</span></div>
          <div class="summary-line"><span>Shipping</span><span class="amount">Free</span></div>
        </div>
        <div class="summary-total"><span class="label">Total</span><span class="amount" id="sum-total">$529.00</span></div>
        <p class="summary-note">Price in USD. The crypto amount and network are set on your invoice. Nothing is charged on this page.</p>
        <div class="side-list" style="margin-top:1rem">
          <li><strong>Free tracked shipping 3-5 days</strong></li>
          <li><strong>30-day returns, no restocking fee</strong></li>
          <li><strong>14-point tested</strong></li>
          <li><strong>Crypto: BTC / ETH / USDT</strong></li>
        </div>
      </div>
    </aside>
  </div>

  <section id="success" class="success" hidden>
    <div class="success-mark">
      <svg width="18" height="18" viewBox="0 0 20 20" fill="none" aria-hidden="true"><path d="M4 10.5l4 4 8-8.5" stroke="currentColor" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round"/></svg>
    </div>
    <h2 class="t-h2 mt-4" style="font-size:1.75rem">Order request received.</h2>
    <p class="t-body mt-3" style="max-width:34rem">Invoice follows within 1 hour at <strong style="color:var(--color-fg)" id="ok-email">your email</strong>. It includes the wallet address, exact amount and network.</p>
    <div class="success-grid">
      <div class="success-cell"><span class="trust-label">Order</span><span class="value" id="ok-ref">—</span></div>
      <div class="success-cell"><span class="trust-label">Console</span><span class="value" id="ok-console">—</span></div>
      <div class="success-cell"><span class="trust-label">Total</span><span class="value" id="ok-total">—</span></div>
      <div class="success-cell"><span class="trust-label">Pay with</span><span class="value" id="ok-pay">—</span></div>
    </div>
    <p class="t-small mt-6" style="max-width:36rem">Nothing has been charged yet. Your order ships after the crypto payment confirms on-chain. If the invoice does not arrive, check spam and then email <a href="mailto:%s" style="color:var(--color-fg);text-decoration:underline;text-underline-offset:3px">%s</a>.</p>
    <div class="mt-6" style="display:flex;flex-wrap:wrap;gap:.75rem"><a class="btn btn-ghost" href="index.html#consoles">Back to shop</a><a class="btn btn-ghost" href="shipping.html">Shipping details</a></div>
  </section>

  <div style="padding-block:2rem 0">%s</div>
</main>

<script>
(function () {
  var PRODUCTS = %s;
  var form = document.getElementById('order-form');
  var select = document.getElementById('product');
  var stage = document.getElementById('sum-stage');
  var img = document.getElementById('sum-img');
  var nameEl = document.getElementById('sum-name');
  var specEl = document.getElementById('sum-spec');
  var listEl = document.getElementById('sum-list');
  var promoEl = document.getElementById('sum-promo');
  var totalEl = document.getElementById('sum-total');

  function fmt(value) { return '$' + Number(value).toFixed(2); }

  function update() {
    var p = PRODUCTS[select.value];
    if (!p) return;
    img.src = 'assets/img/' + p.slug + '/' + p.img;
    img.alt = p.name;
    img.setAttribute('width', p.w);
    img.setAttribute('height', p.h);
    nameEl.textContent = p.name;
    specEl.textContent = p.spec;
    listEl.textContent = fmt(p.list);
    promoEl.textContent = '−' + fmt(Number(p.list) - Number(p.price));
    totalEl.textContent = fmt(p.price);
  }

  var wanted = new URLSearchParams(window.location.search).get('product');
  if (wanted && PRODUCTS[wanted]) select.value = wanted;
  select.addEventListener('change', update);
  update();

  form.addEventListener('submit', function (event) {
    event.preventDefault();
    if (!form.checkValidity()) { form.reportValidity(); return; }
    var p = PRODUCTS[select.value];
    var ref = 'GDS-' + Math.floor(10000 + Math.random() * 90000);
    document.getElementById('ok-email').textContent = document.getElementById('email').value;
    document.getElementById('ok-ref').textContent = ref;
    document.getElementById('ok-console').textContent = p.name;
    document.getElementById('ok-total').textContent = fmt(p.price);
    var pay = form.querySelector('input[name="pay"]:checked');
    document.getElementById('ok-pay').textContent = pay ? pay.value : 'Crypto';
    form.hidden = true;
    var success = document.getElementById('success');
    success.hidden = false;
    success.scrollIntoView({ behavior: 'smooth', block: 'start' });
  });
})();
</script>
""" % (state_opts, options, EMAIL, EMAIL, trust_rail(), json.dumps(js_products, indent=2))

    return head(
        "Request an Order — Crypto Checkout | GameDealShop",
        "Request a GameDealShop order and receive a BTC, ETH or USDT invoice within 1 hour. Free tracked US shipping, 30-day returns, $50 off every console.",
        "checkout.html",
    ) + header("checkout") + body + footer()


# ---------------------------------------------------------------- policy pages


def page_head(eyebrow, title, lead, facts=None):
    fact_html = ""
    if facts:
        cells = "".join('<div class="fact"><span class="trust-label">%s</span><span class="value">%s</span></div>' % f for f in facts)
        fact_html = '<div class="quick-facts">%s</div>' % cells
    return """<main id="main">
  <div class="shell page-head">
    <p class="eyebrow">%s</p>
    <h1 class="t-display">%s</h1>
    <p class="t-lead">%s</p>
    %s
  </div>
""" % (eyebrow, title, lead, fact_html)


def shipping_page():
    body = page_head(
        "Shipping",
        "Free, tracked, and out the door fast.",
        "Every console ships free within the United States. Most orders arrive 3–5 business days after payment confirms.",
        [("Shipping", "Free on every console"), ("Transit", "3–5 business days"), ("Tracking", "Emailed with the label"), ("Coverage", "50 US states")],
    ) + """<div class="shell article-wrap">
    <article class="prose">
      <h2>Free shipping on every console</h2>
      <p>Shipping is free on all five consoles. There is no handling fee and no minimum order. We ship to addresses in the 50 US states; we do not ship internationally yet.</p>
      <h2>When your order ships</h2>
      <p>Crypto invoices go out within 1 hour during business hours. Once your payment confirms on the network, we pack the console and ship it the same or next business day. Orders paid after 2 pm ET on Friday usually go out on Monday.</p>
      <p>You will get a tracking number by email as soon as the label is created. It can take a few hours for the carrier to scan the package after that.</p>
      <h2>How long delivery takes</h2>
      <p>Most packages arrive in 3–5 business days after they ship. Remote ZIP codes, weather delays and holiday volume can add a day or two. If tracking has not moved in 48 hours, email <a href="mailto:%s">%s</a> with your order number and we will chase it.</p>
      <h2>Packaging</h2>
      <p>The console ships in its original retail box, packed inside a plain outer box with padding. Cables and the controller are packed so they do not move around. Keep the outer box until you have tested the console.</p>
      <h2>Address changes</h2>
      <p>Check the address before you send the order request. Once the label is printed we cannot change it. If the address is wrong, email us quickly and we will tell you whether the label can still be reprinted.</p>
      <h2>Damaged in transit</h2>
      <p>If the outer box arrives damaged, photograph it before opening and email the photos to <a href="mailto:%s">%s</a> within 48 hours. We will sort out a replacement or a refund.</p>
      <p><strong>Quick version:</strong> free shipping, 3–5 business days, tracked, US only. Questions? <a href="contact.html">Contact support</a>.</p>
    </article>
    <aside>
      <div class="side-card">
        <p class="t-h3">The short version</p>
        <ul class="side-list">
          <li><strong>Free tracked shipping 3-5 days</strong> on every console.</li>
          <li><strong>30-day returns, no restocking fee.</strong></li>
          <li><strong>14-point tested</strong> before it is boxed.</li>
          <li><strong>Crypto: BTC / ETH / USDT.</strong></li>
        </ul>
      </div>
      <div class="side-card">
        <p class="t-h3">Need help?</p>
        <p class="t-small mt-2">Include your GDS- order number and we will answer within one business day.</p>
        <a class="link-arrow mt-4" href="contact.html">Contact support %s</a>
      </div>
    </aside>
  </div>
</main>
""" % (EMAIL, EMAIL, EMAIL, EMAIL, arrow_svg(14))
    return head(
        "Shipping — Free 3–5 Day US Delivery | GameDealShop",
        "Free tracked shipping on every console. Most orders arrive 3–5 business days after crypto payment confirms. US addresses only.",
        "shipping.html",
    ) + header("shipping") + body + footer()


def returns_page():
    body = page_head(
        "Returns",
        "30 days to make sure it's right.",
        "If the console is not what you expected, send it back within 30 days of delivery. Keep the box and everything that came with it.",
        [("Window", "30 days from delivery"), ("Fee", "No restocking fee"), ("Refund", "Crypto, after inspection"), ("Method", "Return by mail")],
    ) + """<div class="shell article-wrap">
    <article class="prose">
      <h2>The 30-day window</h2>
      <p>The window starts the day the carrier marks your package delivered. Request the return within 30 days by emailing <a href="mailto:%s">%s</a> with your order number. We will reply with the return address and instructions.</p>
      <h2>Condition</h2>
      <p>The console should come back in the condition you received it, with the controller, cables, feet and original box. Normal testing is fine. Physical damage, missing accessories or a console that has been opened for repair may reduce the refund.</p>
      <h2>How to start a return</h2>
      <ul>
        <li>Email <a href="mailto:%s">%s</a> with your order number and the reason for the return.</li>
        <li>We reply with the return address and a short checklist.</li>
        <li>Pack the console in its original box, inside a shipping box with padding.</li>
        <li>Send us the tracking number once you have shipped it.</li>
      </ul>
      <h2>Refunds</h2>
      <p>We inspect the console when it arrives. If everything checks out, we send the refund within 5 business days. Refunds go back in crypto, to the wallet address you provide. We match the dollar amount you paid; the crypto amount is calculated at the refund rate.</p>
      <h2>Return shipping</h2>
      <p>You pay return shipping unless the console arrived damaged or not as described. In that case, we cover it and send a prepaid label.</p>
      <h2>Exchanges</h2>
      <p>We do not run a formal exchange program. The quickest path is to return the console for a refund and place a new order for the one you want, while it is in stock.</p>
      <h2>Changed your mind before shipping?</h2>
      <p>Email us before the label is created and we will cancel the order and refund your payment. See <a href="shipping.html">Shipping</a> for timing.</p>
    </article>
    <aside>
      <div class="side-card">
        <p class="t-h3">At a glance</p>
        <ul class="side-list">
          <li><strong>30-day returns, no restocking fee.</strong> From the day it arrives.</li>
          <li><strong>Original box and accessories</strong> must come back with the console.</li>
          <li><strong>Refund in crypto</strong> within 5 business days of inspection.</li>
          <li><strong>Faulty on arrival?</strong> Return shipping is on us.</li>
        </ul>
      </div>
      <div class="side-card">
        <p class="t-h3">Start a return</p>
        <p class="t-small mt-2">Email the order number and the reason. We reply with the address and checklist.</p>
        <a class="link-arrow mt-4" href="contact.html">Contact support %s</a>
      </div>
    </aside>
  </div>
</main>
""" % (EMAIL, EMAIL, EMAIL, EMAIL, arrow_svg(14))
    return head(
        "Returns — 30 Days from Delivery | GameDealShop",
        "30-day returns from delivery, no restocking fee. Send the console back in the condition you received it for a crypto refund after inspection.",
        "returns.html",
    ) + header("returns") + body + footer()


def faq_page():
    faqs = "".join([
        faq_item("What does open-box / like new mean?", "The console has been unboxed, inspected and tested. It is complete, with the controller, cables and original packaging. It is not a bare console and it is not a repair project. Light handling marks, if any, are shown in the photos."),
        faq_item("Is anything missing from the box?", "No. Each product page lists exactly what comes with that console. PS5 units include the DualSense controller, HDMI cable, power cable, feet and original box. Xbox units include the wireless controller, HDMI cable, power cable and original box."),
        faq_item("Are the consoles tested?", "Yes. Every console is powered on, paired to a controller and checked against a 14-point list before it is listed. Disc drives are tested with a disc, ports are checked, and the unit runs a 20-minute load test. If a unit fails, it does not go on the shelf."),
        faq_item("How does crypto checkout work?", "Choose a console, fill in the order form and pick BTC, ETH or USDT. We email an invoice within 1 hour with the wallet address, exact amount and network. Pay from your wallet or exchange. Your order ships once the payment confirms on-chain."),
        faq_item("Which coins do you accept?", "Bitcoin (BTC), Ethereum (ETH) and Tether (USDT). The invoice shows the exact network for the coin you choose, so send on that network only."),
        faq_item("How fast is shipping?", "Free tracked shipping 3-5 days to any US address after payment confirms. You get a tracking number by email when the label is created. Remote ZIP codes can take a day or two longer."),
        faq_item("What is the return policy?", "You have 30 days from delivery, with no restocking fee. Contact support with your order number, then send the console back in the condition you received it, with the box and accessories. Refunds go back in crypto after inspection."),
        faq_item("Can I cancel an order?", "Before you pay, just ignore the invoice or email us to cancel. After payment but before shipping, email us and we will refund you. After it ships, use the 30-day return process."),
        faq_item("Do you ship outside the United States?", "Not yet. We ship to addresses in all 50 US states. We do not ship internationally at the moment."),
        faq_item("Is there a warranty?", "Every console is tested before it ships and covered by a 30-day GameDealShop guarantee. Any remaining manufacturer warranty depends on the unit and is noted on its product page."),
    ])
    body = page_head(
        "Answers",
        "Questions, answered.",
        "Condition, shipping, returns and how the crypto invoice works. If your question is not here, email us.",
    ) + """<div class="shell article-wrap">
    <div class="faq-list">%s</div>
    <aside>
      <div class="side-card">
        <p class="t-h3">Still stuck?</p>
        <p class="t-small mt-2">One inbox, no ticket maze. We answer within one business day, Monday to Friday.</p>
        <a class="email-address" href="mailto:%s" style="font-size:1.0625rem">%s</a>
      </div>
      <div class="side-card">
        <p class="t-h3">The claims, short</p>
        <ul class="side-list">
          <li><strong>Free tracked shipping 3-5 days</strong></li>
          <li><strong>30-day returns, no restocking fee</strong></li>
          <li><strong>14-point tested</strong></li>
          <li><strong>Crypto: BTC / ETH / USDT</strong></li>
        </ul>
      </div>
    </aside>
  </div>
</main>
""" % (faqs, EMAIL, EMAIL)
    return head(
        "FAQ — Condition, Shipping, Returns &amp; Crypto | GameDealShop",
        "Answers on open-box condition, the 14-point test, free tracked shipping, 30-day returns and paying with BTC, ETH or USDT.",
        "faq.html",
    ) + header("faq") + body + footer()


def contact_page():
    body = page_head(
        "Support",
        "Talk to a person.",
        "Email is the fastest way to reach us. We answer every message within one business day, Monday to Friday.",
    ) + """<div class="shell contact-grid">
    <div>
      <a class="email-card" href="mailto:%s">
        <p class="eyebrow">Email support</p>
        <p class="t-body mt-2">Orders, shipping, returns or a question before you buy.</p>
        <span class="email-address">%s</span>
        <p class="t-small mt-3">One inbox, no ticket maze. Include your order number if you have one.</p>
      </a>

      <div class="detail-block" style="margin-top:2.5rem">
        <h2>What to include</h2>
        <ul class="box-list">
          <li><span class="bullet"></span><span><strong>Order number</strong> — it starts with GDS-.</span></li>
          <li><span class="bullet"></span><span><strong>What went wrong</strong> — a short description is fine.</span></li>
          <li><span class="bullet"></span><span><strong>Photos</strong> — for damage or a missing part, attach one or two.</span></li>
          <li><span class="bullet"></span><span><strong>Your console</strong> — PS5 Pro, PS5 Slim Disc, PS5 Slim Digital, Xbox Series X or Series S.</span></li>
        </ul>
      </div>

      <p class="t-body mt-6">We do not take orders or payments by email. Start an order on the <a href="checkout.html" style="color:var(--color-fg);text-decoration:underline;text-underline-offset:3px">checkout page</a>.</p>
    </div>
    <aside>
      <div class="side-card">
        <p class="t-h3">Response times</p>
        <ul class="side-list">
          <li><strong>Monday–Friday</strong> — within one business day.</li>
          <li><strong>Weekends</strong> — Monday morning.</li>
          <li><strong>Invoice missing?</strong> Check spam first, then email us.</li>
        </ul>
      </div>
      <div class="side-card">
        <p class="t-h3">Quick links</p>
        <ul class="side-list">
          <li><a href="shipping.html" style="color:var(--color-fg)">Shipping</a> — free, tracked, 3–5 days.</li>
          <li><a href="returns.html" style="color:var(--color-fg)">Returns</a> — 30 days, no restocking fee.</li>
          <li><a href="faq.html" style="color:var(--color-fg)">FAQ</a> — condition and crypto.</li>
        </ul>
      </div>
    </aside>
  </div>
</main>
""" % (EMAIL, EMAIL)
    return head(
        "Contact Support — GameDealShop",
        "Email GameDealShop support for orders, shipping, returns or a question before you buy. We answer within one business day.",
        "contact.html",
    ) + header("contact") + body + footer()


def terms_page():
    body = page_head(
        "Terms",
        "Terms of Service",
        "The rules that apply when you request an order, pay in crypto, or use this website.",
        [("Updated", "December 8, 2026"), ("Prices", "USD"), ("Payment", "BTC / ETH / USDT"), ("Returns", "30 days")],
    ) + """<div class="shell article-wrap">
    <article class="prose">
      <p class="updated">Last updated: December 8, 2026</p>
      <h2>1. Orders</h2>
      <p>Submitting the checkout form is a request for an invoice, not a completed order. An order is accepted when the crypto payment shown on your invoice confirms on the network. We may decline or cancel a request if the console is out of stock, the address is outside our shipping area, or the details cannot be verified.</p>
      <h2>2. Prices and the $50 promo</h2>
      <p>All prices are in US dollars. The price shown on each product page is the sale price after the current $50 promo; the struck-through price is the list price before the promo. Prices can change without notice, but the price on your invoice is the price that applies once you pay it. If a price is listed in error, we may cancel the order and refund you.</p>
      <p>The $50 promo applies to the five consoles listed on the site. It does not stack with other offers unless we say so on the page.</p>
      <h2>3. Payment</h2>
      <p>We accept Bitcoin (BTC), Ethereum (ETH) and Tether (USDT). Your invoice shows the wallet address, the exact amount and the network. Send on that network only. Network fees are paid by you. If you send the wrong coin, the wrong network or the wrong amount, the order may be delayed or lost; contact us and we will try to recover it, but recovery is not guaranteed.</p>
      <p>Crypto payments are final once confirmed. We do not store card numbers because we do not accept cards.</p>
      <h2>4. Shipping</h2>
      <p>We ship free to addresses in the 50 US states. Delivery usually takes 3–5 business days after payment confirms, but the carrier controls the final schedule. Risk of loss passes to you when the carrier marks the package delivered. See <a href="shipping.html">Shipping</a> for details.</p>
      <h2>5. Returns</h2>
      <p>Consoles can be returned within 30 days of delivery under the conditions in our <a href="returns.html">Returns policy</a>. Refunds are issued in crypto after inspection. Return shipping is your responsibility unless the item arrived damaged or not as described.</p>
      <h2>6. Condition and photos</h2>
      <p>All consoles are sold in open-box / like new condition: unboxed, inspected, tested and complete. Every console is photographed as it sits, and the gallery on each listing shows the actual unit. Small cosmetic differences are possible on any open-box item.</p>
      <h2>7. Availability</h2>
      <p>Each console is a single unit unless the page says otherwise. If two people request the same console, the first confirmed payment gets it. If a unit sells out before your payment confirms, we will refund you in full.</p>
      <h2>8. Limitation of liability</h2>
      <p>To the extent allowed by law, GameDealShop is not liable for indirect, incidental or consequential damages arising from an order. Our total liability for any order is limited to the amount you paid for that order.</p>
      <h2>9. Trademarks</h2>
      <p>PlayStation, PS5, DualSense and Sony are trademarks of Sony Interactive Entertainment. Xbox, Xbox Series X, Xbox Series S and Microsoft are trademarks of Microsoft Corporation. GameDealShop is an independent reseller and is not affiliated with or endorsed by either company.</p>
      <h2>10. Governing law</h2>
      <p>These terms are governed by the laws of the United States and the state in which GameDealShop is registered, without regard to conflict-of-law rules.</p>
      <h2>11. Changes</h2>
      <p>We may update these terms when the store or the law changes. The date at the top shows the latest version. The terms in effect when you place an order apply to that order.</p>
      <h2>12. Contact</h2>
      <p>Questions about these terms? Email <a href="mailto:%s">%s</a>.</p>
    </article>
    <aside>
      <div class="side-card">
        <p class="t-h3">Plain-English summary</p>
        <ul class="side-list">
          <li><strong>Order request ≠ paid order.</strong> Payment confirms on-chain first.</li>
          <li><strong>Prices in USD.</strong> The invoice price is the price.</li>
          <li><strong>Crypto only.</strong> BTC, ETH or USDT on the stated network.</li>
          <li><strong>30-day returns.</strong> Original box and accessories back.</li>
        </ul>
      </div>
      <div class="side-card">
        <p class="t-h3">Questions?</p>
        <p class="t-small mt-2">Email us and we will answer within one business day.</p>
        <a class="email-address" href="mailto:%s" style="font-size:1rem">%s</a>
      </div>
    </aside>
  </div>
</main>
""" % (EMAIL, EMAIL, EMAIL, EMAIL)
    return head(
        "Terms of Service — GameDealShop",
        "GameDealShop terms of service: order requests, USD pricing and the $50 promo, BTC/ETH/USDT payment, free US shipping, 30-day returns.",
        "terms.html",
    ) + header("terms") + body + footer()


def privacy_page():
    body = page_head(
        "Privacy",
        "Privacy Policy",
        "What we collect when you request an order, why we need it, and how to get rid of it.",
        [("Updated", "December 8, 2026"), ("Cards stored", "None"), ("Ad trackers", "None"), ("Data sold", "Never")],
    ) + """<div class="shell article-wrap">
    <article class="prose">
      <p class="updated">Last updated: December 8, 2026</p>
      <h2>What we collect</h2>
      <ul>
        <li><strong>Order details:</strong> your name, email address, shipping address, the console you requested and your crypto choice.</li>
        <li><strong>Messages:</strong> anything you send to <a href="mailto:%s">%s</a>, including photos you attach.</li>
        <li><strong>Basic logs:</strong> the hosting provider records standard request logs such as IP address, browser and the page requested.</li>
      </ul>
      <p>We do not collect card numbers, bank details or wallet private keys. Crypto payments happen from your wallet to the address on your invoice.</p>
      <h2>How we use it</h2>
      <p>We use your order details to prepare the invoice, pack and ship the console, answer support questions and keep records of the sale. We use basic logs to keep the site running and to spot abuse.</p>
      <h2>Who we share it with</h2>
      <p>We share the shipping name and address with the carrier that delivers your package. We use an email provider to send invoices and support replies, and a hosting provider to serve this site. We do not sell your personal information and we do not share it for advertising.</p>
      <h2>Cookies and trackers</h2>
      <p>This site does not set advertising cookies and does not run third-party ad trackers. The hosting provider may use basic technical cookies or logs to serve the site. The checkout form runs in your browser; nothing is submitted until you press the request button.</p>
      <h2>How long we keep it</h2>
      <p>We keep order records for as long as needed to handle the sale, returns and basic accounting. Support emails are kept until the question is resolved and for a reasonable follow-up period. You can ask us to delete your details when there is no open order or legal reason to keep them.</p>
      <h2>Your choices</h2>
      <p>Email <a href="mailto:%s">%s</a> to ask for a copy of your details, correct them or delete them. We may need to confirm the request came from you. If a law requires us to keep a record, we will explain that when you ask.</p>
      <h2>Security</h2>
      <p>We keep the site simple and collect only what an order needs. No system is perfect, so use an email address you control and check the invoice details before you send crypto.</p>
      <h2>Children</h2>
      <p>The store is meant for adults. We do not knowingly collect details from children under 13. If a child sent us an order request, email us and we will remove it.</p>
      <h2>Changes</h2>
      <p>If this policy changes, the date at the top will change too. The version in effect when you place an order applies to that order.</p>
      <h2>Contact</h2>
      <p>Privacy questions: <a href="mailto:%s">%s</a>.</p>
    </article>
    <aside>
      <div class="side-card">
        <p class="t-h3">The short version</p>
        <ul class="side-list">
          <li><strong>We collect the order.</strong> Name, email, address, console, coin.</li>
          <li><strong>We share the address</strong> with the carrier only.</li>
          <li><strong>No ad trackers, no data sale.</strong></li>
          <li><strong>Ask us to delete it</strong> when there is no open order.</li>
        </ul>
      </div>
      <div class="side-card">
        <p class="t-h3">Privacy questions</p>
        <p class="t-small mt-2">Ask for a copy, a correction or deletion.</p>
        <a class="email-address" href="mailto:%s" style="font-size:1rem">%s</a>
      </div>
    </aside>
  </div>
</main>
""" % (EMAIL, EMAIL, EMAIL, EMAIL, EMAIL, EMAIL, EMAIL, EMAIL)
    return head(
        "Privacy Policy — GameDealShop",
        "What GameDealShop collects when you request an order, how it is used, who it is shared with, and how to ask for a copy or deletion.",
        "privacy.html",
    ) + header("privacy") + body + footer()


def notfound_page():
    body = """<main id="main" class="shell">
  <div class="notfound">
    <p class="notfound-code">404 / PAGE NOT FOUND</p>
    <h1 class="t-display notfound-title">That page isn't here.</h1>
    <p class="t-lead mt-4" style="max-width:32rem">The link may be old, or the page may have moved. The consoles are still on the shelf.</p>
    <div class="notfound-actions">
      <a class="btn btn-volt" href="index.html#consoles">Back to the shop %s</a>
      <a class="btn btn-ghost" href="contact.html">Contact support</a>
    </div>
  </div>
</main>
""" % arrow_svg(14)
    return head(
        "Page Not Found — GameDealShop",
        "That page is not here. Browse open-box PS5 and Xbox consoles at GameDealShop.",
        "404.html",
    ) + header("") + body + footer()


# ---------------------------------------------------------------- write files


def write(name, content):
    path = os.path.join(OUT, name)
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(content)
    print("wrote %-24s %6.1f KB" % (name, len(content.encode("utf-8")) / 1024))


def main():
    write("index.html", home_page())
    for slug in ORDER:
        write(slug + ".html", pdp_page(slug))
    write("checkout.html", checkout_page())
    write("shipping.html", shipping_page())
    write("returns.html", returns_page())
    write("faq.html", faq_page())
    write("contact.html", contact_page())
    write("terms.html", terms_page())
    write("privacy.html", privacy_page())
    write("404.html", notfound_page())


if __name__ == "__main__":
    main()
