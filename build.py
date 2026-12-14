#!/usr/bin/env python3
"""Gera o site da Cash Me (9 páginas estáticas) a partir do conteúdo abaixo.

Uso:  python3 build.py
Saída: index.html e <página>/index.html, com caminhos relativos (funciona em
       qualquer pasta, inclusive GitHub Pages). CSS e JS ficam em assets/.
"""
import os, html

HERE = os.path.dirname(os.path.abspath(__file__))
APP = "https://app.cashmepay.com/"

# ───────────────────────── ícones (traço fino, estilo Lucide) ─────────────────────────
I = {
 "ne": '<path d="M7 17 17 7M7 7h10v10"/>', "r": '<path d="M5 12h14M12 5l7 7-7 7"/>', "d": '<path d="M12 5v14M19 12l-7 7-7-7"/>',
 "check": '<path d="M20 6 9 17l-5-5"/>', "plus": '<path d="M5 12h14M12 5v14"/>',
 "globe": '<circle cx="12" cy="12" r="10"/><path d="M12 2a14.5 14.5 0 0 0 0 20 14.5 14.5 0 0 0 0-20M2 12h20"/>',
 "shield": '<path d="M20 13c0 5-3.5 7.5-7.66 8.95a1 1 0 0 1-.67-.01C7.5 20.5 4 18 4 13V6a1 1 0 0 1 1-1c2 0 4.5-1.2 6.24-2.72a1.17 1.17 0 0 1 1.52 0C14.51 3.81 17 5 19 5a1 1 0 0 1 1 1z"/><path d="m9 12 2 2 4-4"/>',
 "lock": '<rect x="3" y="11" width="18" height="11" rx="2"/><path d="M7 11V7a5 5 0 0 1 10 0v4"/>',
 "user": '<path d="M19 21v-2a4 4 0 0 0-4-4H9a4 4 0 0 0-4 4v2"/><circle cx="12" cy="7" r="4"/>',
 "id": '<path d="M16 21v-2a4 4 0 0 0-4-4H6a4 4 0 0 0-4 4v2"/><circle cx="9" cy="7" r="4"/><path d="m16 11 2 2 4-4"/>',
 "building": '<rect width="16" height="20" x="4" y="2" rx="2"/><path d="M9 22v-4h6v4M8 6h.01M16 6h.01M12 6h.01M12 10h.01M12 14h.01M16 10h.01M16 14h.01M8 10h.01M8 14h.01"/>',
 "send": '<path d="M14.536 21.686a.5.5 0 0 0 .937-.024l6.5-19a.496.496 0 0 0-.635-.635l-19 6.5a.5.5 0 0 0-.024.937l7.93 3.18a2 2 0 0 1 1.112 1.11z"/><path d="m21.854 2.147-10.94 10.939"/>',
 "swap": '<path d="M8 3 4 7l4 4M4 7h16M16 21l4-4-4-4M20 17H4"/>',
 "recv": '<path d="M17 7 7 17M17 17H7V7"/>',
 "card": '<rect width="20" height="14" x="2" y="5" rx="2"/><path d="M2 10h20"/>',
 "search": '<circle cx="11" cy="11" r="8"/><path d="m21 21-4.3-4.3"/>',
 "users": '<path d="M16 21v-2a4 4 0 0 0-4-4H6a4 4 0 0 0-4 4v2"/><circle cx="9" cy="7" r="4"/><path d="M22 21v-2a4 4 0 0 0-3-3.87M16 3.13a4 4 0 0 1 0 7.75"/>',
 "coins": '<circle cx="8" cy="8" r="6"/><path d="M18.09 10.37A6 6 0 1 1 10.34 18M7 6h1v4M16.71 13.88l.7.71-2.82 2.82"/>',
 "link": '<path d="M9 17H7A5 5 0 0 1 7 7h2M15 7h2a5 5 0 1 1 0 10h-2M8 12h8"/>',
 "nfc": '<path d="M8.5 16.5a6.5 6.5 0 0 0 0-9M12 19a10 10 0 0 0 0-14M15.5 21.5a13.5 13.5 0 0 0 0-19M5 14a3 3 0 0 0 0-4"/>',
 "key": '<path d="m15.5 7.5 2.3 2.3a1 1 0 0 0 1.4 0l2.1-2.1a1 1 0 0 0 0-1.4L19 4M21 2l-9.6 9.6"/><circle cx="7.5" cy="15.5" r="5.5"/>',
 "file": '<path d="M15 2H6a2 2 0 0 0-2 2v16a2 2 0 0 0 2 2h12a2 2 0 0 0 2-2V7Z"/><path d="M14 2v4a2 2 0 0 0 2 2h4M9 15l2 2 4-4"/>',
}
def ic(n, extra=""):
    return f'<svg class="ic" viewBox="0 0 24 24" aria-hidden="true"{extra}>{I[n]}</svg>'

# ───────────────────────── logo oficial (vetor do site) ─────────────────────────
LOGO = [
 ("M11.1892 0.275074C25.8498 -0.302842 44.2529 0.211678 59.2835 0.196968L82.193 0.166844C86.298 0.162991 91.7534 0.0162368 95.7397 0.325159C97.4784 0.453001 99.1723 0.936698 100.717 1.74613C103.054 2.99688 106.007 6.69344 106.182 8.82367C107.135 20.4793 106.722 36.7149 106.726 48.2606L106.729 74.5158C106.728 79.7293 106.81 84.9089 106.548 90.1195C106.245 96.1404 102.47 99.7963 96.8599 101.377C90.7411 101.69 83.7493 101.534 77.5461 101.533L45.2351 101.519L23.8043 101.555C15.625 101.582 2.45415 103.507 0.335956 91.6883C-0.235809 88.4982 0.0959998 83.3737 0.0934444 79.9654L0.0825583 57.9622L0.0860588 27.4644C0.0887191 22.4838 0.0964549 17.5155 0.173605 12.537C0.28499 5.34917 4.15685 1.38502 11.1892 0.275074Z", 0),
 ("M563.482 24.5517C570.431 14.1118 578.436 11.0989 590.621 10.955C619.794 10.6107 617.172 38.1327 617.172 58.7671L617.12 91.8663L591.776 91.8288L591.794 57.1798C591.794 46.5332 594.787 28.2875 579.626 28.8605C564.525 29.4314 566.79 45.0919 566.794 55.5385L566.797 81.944L566.773 91.8596L541.643 91.8466L541.66 58.4995C541.66 51.7747 541.94 44.9868 541.132 38.3096C540.362 31.9389 536.606 28.8651 530.196 28.8423C526.605 28.7954 523.15 30.1999 520.609 32.7378C515.263 38.117 516.625 51.8391 516.632 59.2456L516.635 91.8351L491.285 91.8512L491.292 12.3328C498.888 12.1395 507.503 12.2236 515.106 12.3472C515.137 16.0329 515.116 19.7186 515.039 23.4032C515.582 22.598 516.138 21.8057 516.716 21.0271C521.624 14.4568 527.476 12.2642 535.237 11.135C548.756 9.569 556.429 13.3503 563.482 24.5517Z", 0),
 ("M657.613 11.162C660.795 10.8626 664.131 11.0207 667.316 11.1181C696.188 11.999 703 32.3681 701.642 57.9599L647.801 57.9872C648.648 65.8405 649.719 75.3137 659.422 76.455C663.861 76.9772 669.584 76.8936 673.347 74.1132C675.668 72.398 676.232 70.8137 676.614 68.0478L697.851 68.0468C699.034 68.0727 699.269 67.8854 700.151 68.4794C700.203 68.7153 700.241 68.9551 700.262 69.1962C700.584 73.1821 697.71 79.1486 695.141 82.0907C682.774 96.2679 647.431 96.8131 633.81 84.9921C619.091 72.2167 619.15 36.5134 631.345 21.9482C638.133 13.8459 647.672 11.9287 657.613 11.162ZM661.929 27.6317C650.924 28.334 649.223 34.7105 647.878 44.5624L662.934 44.5995L676.502 44.5985C674.895 34.5304 674.041 27.8027 661.929 27.6317Z", 0),
 ("M296.512 11.1614C305.312 9.89106 319.564 11.5623 326.212 18.3743C334.724 27.0966 332.657 42.642 332.656 54.1663L332.655 91.8304L320.409 91.8421C320.407 88.1172 320.379 84.3912 320.328 80.6663C316.901 85.9103 310.9 90.4642 304.804 91.8011C288.222 95.4373 272.409 93.0757 267.347 75.3558C265.24 62.8718 268.396 51.4982 281.231 46.72C288.817 43.896 295.795 44.2711 303.738 44.2669L319.856 44.2796C319.874 39.0427 320.356 31.0102 317.078 26.6468C311.478 19.1925 294.793 19.3738 287.622 24.4866C283.641 27.3247 282.791 31.2484 282.138 35.7562L270.266 35.7972C270.719 18.614 280.505 12.842 296.512 11.1614ZM302.863 53.3528C301.351 53.3511 295.664 53.2945 294.373 53.5071C286.19 54.7061 280.152 58.2487 279.691 67.4075C278.927 82.5668 292.779 85.1422 304.495 81.7454C318.907 76.8002 319.867 66.6943 319.902 53.3978L302.863 53.3528Z", 0),
 ("M126.991 0.277864C138.804 0.0929312 154.035 -2.47634 153.627 13.9632C153.571 16.2245 153.66 18.671 153.662 20.9504L153.673 41.1712L153.675 72.7222C153.674 78.599 153.745 84.4328 153.492 90.3066C153.248 95.9512 149.054 100.217 143.642 101.393C133.361 101.554 116.734 104.389 116.097 89.7952C115.932 86.0286 116.001 82.1636 115.996 78.3885L115.98 54.3763L115.982 26.394C115.988 16.0458 113.309 2.13245 126.991 0.277864Z", 1),
 ("M366.165 11.1609C366.252 11.1479 366.34 11.135 366.424 11.122C377.594 10.5739 391.48 10.8278 397.984 21.6058C400.872 26.393 400.97 30.5424 401.334 35.675C397.274 35.834 392.835 35.7892 388.743 35.8151C388.75 35.0768 388.743 34.3381 388.722 33.6001C388.256 18.2083 366.235 17.5726 356.952 25.4011C352.797 28.9022 353.497 39.4865 359.759 42.3438C371.363 47.6389 386.699 44.1024 397.004 53.1025C401.145 56.7171 403.168 62.2917 403.382 67.6744C404.096 85.9228 391.393 92.296 375.112 93.0708L374.881 93.0914C363.662 94.0683 348.561 91.9776 342.197 81.627C339.558 77.3357 339.125 74.0517 338.698 69.1573L351.502 69.1475C352.212 73.1796 353.5 76.4485 356.714 79.2057C363.452 84.9863 381.728 84.8349 387.392 77.8754C389.692 75.0986 390.777 71.5089 390.399 67.9209C388.886 54.8254 372.032 56.2733 361.25 54.4982C343.338 51.5488 335.825 34.7836 345.764 19.5148C349.492 13.785 359.385 11.881 366.165 11.1609Z", 0),
 ("M409.402 0.222889C413.694 0.198371 417.982 0.203275 422.274 0.237599C422.326 11.6061 422.316 22.9749 422.235 34.3437C423.051 33.467 423.877 32.6019 424.713 31.7487C431.539 24.8736 440.367 22.6008 449.798 22.5669C478.358 22.4642 475.883 45.6705 475.88 66.707L475.869 91.8018C471.539 91.8382 467.205 91.8421 462.875 91.8137L462.872 56.7258C462.914 43.9508 462.816 32.9767 446.206 32.5585C436.713 32.3196 426.411 37.4571 423.534 47.0319C421.671 53.2275 422.26 62.4903 422.27 69.0316V91.8326L409.413 91.8309L409.402 0.222889Z", 0),
 ("M223.659 11.1633C231.834 10.1213 245.039 11.6705 251.565 17.139C258.272 22.7588 259.455 27.484 260.519 35.6845C256.344 35.8512 252.041 35.7874 247.854 35.7794C247.296 33.1304 246.584 31.1063 245.284 28.6941C240.465 19.7522 221.768 19.9641 214.329 24.8393C201.035 33.5507 201.571 61.6658 209.013 73.9901C214.964 83.8451 232.984 84.9085 241.954 79.1255C245.77 76.0387 246.477 73.7383 247.74 69.1861L260.385 69.1524C258.825 85.1523 248.753 91.9261 233.206 93.0249C222.956 93.9131 210.472 92.5167 202.344 85.3876C187.378 72.263 187.724 36.2007 199.655 21.253C205.288 14.1958 215.091 11.8141 223.659 11.1633Z", 0),
]
SPRITE = ('<svg width="0" height="0" style="position:absolute" aria-hidden="true"><symbol id="lg" viewBox="0 0 702 102">'
          + "".join(f'<path d="{p}" fill="{"var(--la,#189be4)" if a else "currentColor"}"/>' for p, a in LOGO) + "</symbol></svg>")
def logo(cls="logo", label=True):
    return f'<svg class="{cls}" viewBox="0 0 702 102" role="img" aria-label="Cash Me"><use href="#lg"/></svg>' if label else f'<svg class="{cls}" viewBox="0 0 702 102" aria-hidden="true"><use href="#lg"/></svg>'

# ───────────────────────── peças ─────────────────────────
NAV = [("Home", ""), ("Personal", "personal/"), ("Business", "business/"), ("Pricing", "pricing/"), ("Crypto", "crypto/"), ("Company", "company/"), ("Support", "help-support/")]
META = {
 "home": ("Cash Me — Your money. Beyond borders.", "Send, spend and manage money across borders. Your currencies, your cards and your next move. All in Cash Me."),
 "personal": ("Personal | Cash Me", "One multi-currency account for the places you call home and everywhere you are headed."),
 "business": ("Business | Cash Me", "Receive international payments, manage currencies and give your team room to grow with Cash Me."),
 "pricing": ("Pricing | Cash Me", "Compare Cash Me personal and business plans, account fees, cards and international payments."),
 "crypto": ("Crypto | Cash Me", "Explore partner-led crypto on/off-ramp and stablecoin workflows for eligible businesses."),
 "company": ("Company | Cash Me", "Meet Cash Me, the fintech platform connecting people and businesses to global finance."),
 "help-support": ("Help & support | Cash Me", "Find answers about Cash Me accounts, payments, cards and security."),
 "open-account": ("Open account | Cash Me", "Choose a personal or business account and continue to Cash Me secure onboarding."),
 "log-in": ("Log in | Cash Me", "Access your account through the official Cash Me application."),
}

def btn(label, href, kind="", ext=False):
    t = ' target="_blank" rel="noopener"' if ext else ""
    return f'<a class="btn {kind}" href="{href}"{t}><span>{label}</span><i>{ic("ne")}</i></a>'
def link(label, href, icon="ne"):
    return f'<a class="link" href="{href}">{label}{ic(icon)}</a>'
def lines(*ls):
    return "".join(f'<span class="ln" style="--i:{i}">{l}</span>' for i, l in enumerate(ls))
def h2(*ls, cls=""):
    return f'<h2 class="h2 lines {cls}">{lines(*ls)}</h2>'
def phone(screen, P, cls="", alt="", eager=False):
    return f'<div class="phone {cls}"><div class="phone__s"><img src="{P}assets/img/app/{screen}.png" alt="{alt}" width="1080" height="2160" {"" if eager else "loading=lazy "}decoding="async"></div></div>'
def marquee(items):
    row = "".join(f"<span>{i}</span>" for i in items)
    return f'<div class="mq" aria-hidden="true"><div class="mq__t">{row}{row}{row}{row}</div></div>'
def checks(items):
    return '<ul class="checks">' + "".join(f"<li>{ic('check')}{i}</li>" for i in items) + "</ul>"
def faq(items, cats=None):
    out = []
    for n, (q, a) in enumerate(items):
        cat = f' data-cat="{cats[n]}"' if cats else ""
        out.append(f'<details{cat}><summary><small>{n+1:02d}</small>{q}<i>{ic("plus")}</i></summary><div>{a}</div></details>')
    return '<div class="faq">' + "".join(out) + "</div>"
def fcard(icon, title, text, idx="", d=0):
    n = f'<span class="fc__n">{idx}</span>' if idx else ""
    return f'<article class="fc" data-rv style="--d:{d}s"><div class="fc__top"><span class="fc__ic">{ic(icon)}</span>{n}</div><h3>{title}</h3><p>{text}</p></article>'
def steps(items):
    cards = "".join(f'<article class="step" data-rv style="--d:{i*.1}s"><span>{i+1:02d} /</span><h3>{t}</h3><p>{c}</p></article>' for i, (t, c) in enumerate(items))
    return f'<div class="steps" data-scroll><div class="steps__line"></div>{cards}</div>'
def ccards():
    def one(extra=""):
        return f'<div class="ccard {extra}"><svg class="ccard__nfc ic" viewBox="0 0 24 24" aria-hidden="true">{I["nfc"]}</svg><span class="ccard__chip"></span>{logo(label=False)}<span class="ccard__plus">PLUS</span></div>'
    return f'<div class="ccard-wrap" data-scroll role="img" aria-label="Cash Me Plus cards">{one("ccard--b")}{one()}</div>'
def final(P, title_lines, desc="", eyebrow="YOUR CASH ME ACCOUNT", business=False, label="Open your account"):
    href = P + "open-account/" + ("?type=business" if business else "")
    d = f'<p class="lead" style="margin-inline:auto">{desc}</p>' if desc else ""
    return f'''<section class="final panel--blue" data-scroll>
  <div class="tiles"></div><div class="orb" style="width:900px;height:900px"></div><div class="orb orb--d" style="width:1400px;height:1400px"></div><div class="orb" style="width:2000px;height:2000px"></div><div class="hz"></div>
  <div class="wrap stack"><p class="eb" data-rv>{eyebrow}</p>{h2(*title_lines)}{d}<div data-rv>{btn(label, href, "btn--light")}</div>
  <div class="seals" data-rv><span class="seal">{ic("shield")}Licensed financial partners</span><span class="seal">{ic("globe")}Personal and business accounts</span></div></div>
  <div class="grain"></div></section>'''

STEPS_HOME = [("Make it yours", "Choose a personal or business account. Start your application online."), ("Verify securely", "Complete digital identity or business verification."), ("Go global", "Once approved, access your account and start moving money internationally.")]
STEPS_P = [("Choose your account", "Choose the personal account that fits your life."), ("Verify your details", "Complete identity verification through secure digital onboarding."), ("Make your first move", "Once approved, explore your currencies, payments and cards.")]
STEPS_B = [("Choose your account", "Select a business account that fits your company."), ("Verify your details", "Complete company and ownership checks through secure digital onboarding."), ("Make your first move", "Once approved, explore your currencies, payments and cards.")]

def head(page, P):
    title, desc = META[page]
    return f'''<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>{html.escape(title)}</title>
<meta name="description" content="{html.escape(desc)}">
<meta property="og:title" content="{html.escape(title)}">
<meta property="og:description" content="{html.escape(desc)}">
<meta property="og:type" content="website">
<meta name="theme-color" content="#ffffff">
<!--I18N-HEAD-->
<link rel="icon" type="image/png" href="{P}assets/img/favicon.png">
<link rel="preload" href="{P}assets/fonts/manrope-latin.woff2" as="font" type="font/woff2" crossorigin>
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Instrument+Serif:ital@1&display=swap" rel="stylesheet">
<link rel="stylesheet" href="{P}assets/css/site.css">
</head>
<body>
{SPRITE}
<a class="skip" href="#content">Skip to content</a>
<div class="prog" aria-hidden="true"></div>'''

def header(page, P):
    cur = {"home": ""}.get(page, page + "/")
    nav = "".join(f'<a href="{P + h or "./"}"{" aria-current=page" if h == cur else ""}>{n}</a>' for n, h in NAV)
    mob = NAV + [("Open account", "open-account/"), ("Log in", "log-in/")]
    menu = "".join(f'<a href="{P + h or "./"}"{" aria-current=page" if h == cur else ""}>{n}{ic("ne")}</a>' for n, h in mob)
    return f'''<header class="hd"><div class="hd__in">
  <a href="{P or "./"}" aria-label="Cash Me home">{logo()}</a>
  <nav class="nav" aria-label="Main navigation"><span class="nav__pill"></span>{nav}</nav>
  <div class="hd__r"><!--LANG-SW--><a class="hd__login" href="{P}log-in/">Log in</a>{btn("Open your account", P + "open-account/", "btn--sm")}
  <button class="burger" aria-label="Open navigation" aria-expanded="false"><span></span></button></div>
</div></header>
<nav class="menu" aria-label="Mobile navigation">{menu}<!--LANG-SW--></nav>
<main id="content">'''

def footer(P):
    ex = "".join(f'<a href="{P}{h}">{n}</a>' for n, h in [("Personal", "personal/"), ("Business", "business/"), ("Pricing", "pricing/"), ("Crypto", "crypto/")])
    cm = "".join(f'<a href="{P}{h}">{n}</a>' for n, h in [("Company", "company/"), ("Help & support", "help-support/"), ("Open account", "open-account/"), ("Log in", "log-in/")])
    return f'''</main>
<footer class="ft" data-scroll><div class="tiles"></div>
  <div class="wrap">
    <div class="ft__g">
      <div><a href="{P or "./"}" aria-label="Cash Me home">{logo()}</a><p class="ft__tag">From Latin America.<br>For a world without borders.</p></div>
      <nav aria-label="Explore"><h4>EXPLORE</h4>{ex}</nav>
      <nav aria-label="Cash Me"><h4>CASH ME</h4>{cm}</nav>
      <div><h4>FIND US</h4><address>CASHME LTD<br>Company number: 17452107<br>Registered in England and Wales, United Kingdom<br>71-75 Shelton Street, Covent Garden<br>London, WC2H 9JQ, United Kingdom</address></div>
    </div>
    <p class="ft__legal">Cash Me is a fintech platform, not a bank. Regulated financial services are provided through licensed partners where applicable. Availability, fees and eligibility depend on your jurisdiction and provider. Crypto services are available in approved jurisdictions only.</p>
    <div class="ft__b"><span>© <span data-year>2026</span> CASHME LTD</span>
      <div><a href="https://www.cashmepay.com/terms-conditions">Terms &amp; conditions</a><a href="https://www.cashmepay.com/privacy-policy">Privacy policy</a><a href="https://www.cashmepay.com/cookies">Cookies</a><a class="credit" href="https://instagram.com/zeph.rafa" target="_blank" rel="noopener">Feito por @zeph.rafa</a></div></div>
    <svg class="ft__wm" viewBox="0 0 702 102" aria-hidden="true"><use href="#lg"/></svg>
  </div>
</footer>
<script src="https://cdn.jsdelivr.net/npm/lenis@1.1.20/dist/lenis.min.js" defer></script>
<script src="{P}assets/js/site.js" defer></script>
</body>
</html>
'''

def page_hero(P, eyebrow, title, lead, ctas, visual, extra="", cls=""):
    return f'''<section class="hero hero--page {cls}" data-scroll="out">
  <div class="hero__bg"><img src="{P}assets/img/wave.webp" alt="" width="1440" height="810"></div><div class="tiles"></div>
  <div class="hero__in">
    <div class="hero__c"><p class="eb" data-rv>{eyebrow}</p><h1 class="h1" data-rv style="--d:.08s">{title}</h1>
      <p class="lead" data-rv style="--d:.16s">{lead}</p><div class="cta-row" data-rv style="--d:.24s">{ctas}</div>{extra}</div>
    {visual}
  </div><div class="grain"></div></section>'''

# ───────────────────────── HOME ─────────────────────────
TOUR = [
 ("overview", "Accounts", "Your everyday, in one place.", "A clear view of your money. Keep your balances together and move between currencies from your Cash Me account.", ["Multi-currency balances", "Send, receive and convert", "Your account overview, at a glance"], "Cash Me app: account overview and currency balances"),
 ("cards", "Cards", "Your card. Your control.", "Manage your Cash Me card directly in the app. Keep your card settings and spending controls close at hand.", ["Freeze your card", "Manage spending limits", "View card transactions"], "Cash Me app: card management, freeze, limits and controls"),
 ("exchange", "Exchange", "Make your next move.", "Choose your currencies and request a quote before converting. See the details before you confirm.", ["Choose the currency you hold", "Select your destination currency", "Review your conversion quote"], "Cash Me app: currency conversion and quote"),
 ("crypto", "Crypto", "Connect your currencies.", "Explore supported digital assets and partner-led on/off-ramp services, subject to account eligibility and jurisdiction.", ["Supported digital assets", "Partner-led services", "Availability and compliance checks apply"], "Cash Me app: digital asset portfolio"),
 ("security", "Security", "Stay in control of your account.", "Keep your profile, verification and security settings together. Manage your account protection from the app.", ["Security and PIN settings", "Two-factor authentication", "Identity verification"], "Cash Me app: profile, verification and security settings"),
]
GALLERY = [
 ("overview", "Your overview", "Everything starts with a clear view."), ("cards", "Your card", "Everyday spending. In your hands."),
 ("crypto", "Digital assets", "Your supported assets, together."), ("security", "Your profile", "Your details. Your security settings."),
 ("exchange", "Currency exchange", "Choose your currencies. Review your quote."), ("receive", "Receive money", "Share your QR code from the app."),
 ("usd", "Add US dollars", "Find your USD payment instructions."), ("crypto-receive", "Receive crypto", "Check the asset and network. Testnet shown."),
 ("eur", "Add euros", "Your EUR payment instructions, in one place."),
]
FAQ_HOME = [
 ("Do I need a European address?", "Eligibility depends on your country of residence, account type and the provider’s onboarding requirements. Check the available countries in the official application."),
 ("What do I need to open an account?", "Have a valid photo ID and your personal information ready. Businesses also need company registration and beneficial ownership details. Digital verification and provider approval apply."),
 ("How does a European IBAN work?", "Your IBAN identifies your eligible account for receiving supported payments. Check payment instructions, currencies and supported routes in your account."),
 ("Is Cash Me a bank?", "Cash Me is a fintech platform. Regulated financial services are provided through licensed partners where applicable."),
 ("Where can I check fees?", "Explore the Pricing page for account information, then review the final fees in the official application before confirming a service or transaction."),
]

def home():
    P = ""
    tour_items = "".join(f'''<article class="tour__item{" is-on" if i == 0 else ""}"><button class="tour__bt" type="button"><span>{i+1:02d}</span>{label}<i>{ic("r")}</i></button>
      <div class="tour__body"><div><h3 class="h3 tour__h">{title}</h3><p>{copy}</p><ul>{"".join(f"<li>{x}</li>" for x in det)}</ul>{phone(scr, P, alt=alt)}</div></div></article>''' for i, (scr, label, title, copy, det, alt) in enumerate(TOUR))
    tour_imgs = "".join(f'<img src="assets/img/app/{scr}.png" alt="{alt}" width="1080" height="2160"{" class=is-on" if i == 0 else " loading=lazy"} decoding="async">' for i, (scr, _, _, _, _, alt) in enumerate(TOUR))
    gal = "".join(f'<article class="hs__card">{phone(s, P, alt="Cash Me app: " + t.lower())}<div><small>{i+1:02d} / {len(GALLERY):02d}</small><h3>{t}</h3><p>{c}</p></div></article>' for i, (s, t, c) in enumerate(GALLERY))
    curr = "".join(f'<a href="personal/" data-rv style="--d:{i*.08}s"><span class="sym">{s}</span><div class="row"><div><strong>{c}</strong><small>{n}</small></div>{ic("ne")}</div></a>' for i, (s, c, n) in enumerate([("€", "EUR", "Euro"), ("$", "USD", "US Dollar"), ("£", "GBP", "Pound Sterling"), ("R$", "BRL", "Brazilian Real")]))
    biz = "".join(f"<div><span>{n}</span><div><h3>{t}</h3><p>{c}</p></div></div>" for n, t, c in [("01", "Get paid globally", "European IBAN access for eligible businesses."), ("02", "Pay across borders", "SEPA and SWIFT for international payments."), ("03", "Manage team spending", "Corporate cards and individual spending controls.")])
    return head("home", P) + header("home", P) + f'''
<section class="hero" data-scroll="out">
  <div class="hero__bg"><img src="assets/img/wave.webp" alt="" width="1440" height="810"></div><div class="tiles"></div>
  <div class="hero__col">
    <div class="hero__in">
      <div class="hero__c">
        <p class="eb" data-rv>THE GLOBAL ACCOUNT FOR YOUR EVERYDAY</p>
        <h1 class="h1" data-rv style="--d:.08s">Your money.<br><em>More possibilities.</em></h1>
        <p class="lead" data-rv style="--d:.16s">Send, spend and manage money across borders. Your currencies, your cards and your next move. All in Cash Me.</p>
        <div class="cta-row" data-rv style="--d:.24s">{btn("Open your account", "open-account/", "btn--light")}{link("Discover the app", "#the-app", "d")}</div>
        <div class="seals" data-rv style="--d:.32s"><span class="seal">{ic("shield")}Personal and business accounts</span><span class="seal">{ic("globe")}Built for life worldwide</span></div>
      </div>
      <div class="hero__vis" data-rv style="--d:.2s">
        {phone("cards", P, "hero__ph2", "Cash Me app: card management, freeze, limits and controls", True)}
        {phone("overview", P, "hero__ph1", "Cash Me app: account overview and currency balances", True)}
        <span class="chip" style="left:-2%;top:22%"><b>{ic("send")}</b>Send</span>
        <span class="chip" style="right:-3%;top:6%;animation-delay:-2s"><b>{ic("swap")}</b>Convert</span>
        <span class="chip" style="left:4%;bottom:14%;animation-delay:-4s"><b>{ic("recv")}</b>Receive</span>
      </div>
    </div>
    <div class="hero__stats" data-rv style="--d:.3s">
      <div><strong>25+</strong><span>Currencies. One account.</span></div>
      <div><strong>IBAN</strong><span>Your European account details.</span></div>
      <div><strong>SEPA / SWIFT</strong><span>Connected across borders.</span></div>
    </div>
  </div>
  <span class="hero__scroll" aria-hidden="true">Scroll</span><div class="grain"></div>
</section>
{marquee(["25+ currencies", "European IBAN", "Mastercard", "SEPA &amp; SWIFT", "Send", "Receive", "Convert", "Multi-currency balances"])}

<section class="sec"><div class="wrap stack" style="gap:34px">
  <p class="eb" data-rv>LIFE DOESN’T STAND STILL.</p>
  <p class="fill" data-fill>Neither should you. A new city. Your favourite people. <em>Bring your money along for the ride.</em></p>
  <div data-rv>{link("Meet your global account", "personal/")}</div>
</div></section>

<section class="panel tour" id="the-app" data-pin data-tour style="--n:5"><div class="tiles"></div>
  <div class="tour__stage">
    <div class="tour__l">
      <p class="eb">MEET THE CASH ME APP</p>
      <h2 class="h2">One app.<br><em>Every part of your money.</em></h2>
      <div class="tour__list">{tour_items}</div>
      <p class="note">Screens shown from the Cash Me app. Availability and features depend on your account and location.</p>
    </div>
    <div class="tour__r" aria-hidden="true">
      <div class="tour__glow"></div><div class="tour__ring" style="width:min(520px,60vh);height:min(520px,60vh)"></div><div class="tour__ring tour__ring--d" style="width:min(780px,92vh);height:min(780px,92vh)"></div>
      <div class="tour__bar"></div>
      <div class="phone tour__phone"><div class="phone__s">{tour_imgs}</div></div>
      <div class="tour__num"><b>01</b>/ 05</div>
    </div>
  </div>
</section>

<section class="hs" data-pin data-hs>
  <div class="hs__stage">
    <div class="hs__hd"><div class="stack"><p class="eb">ONE APP. YOUR WHOLE WORLD.</p><h2 class="h2">Made for your<br><em>everyday moves.</em></h2></div>
      <p class="hs__count"><b>01</b> / 09 — EXPLORE THE APP</p></div>
    <div class="hs__row">{gal}</div>
    <div class="hs__line"></div>
    <p class="note wrap">App previews. Use your own account details in the Cash Me app for any payment.</p>
  </div>
</section>

<section class="sec cardsec"><div class="wrap split">
  <div class="stack"><p class="eb" data-rv>YOUR EVERYDAY. UPGRADED.</p>{h2("Go places.", "<em>Take Cash Me.</em>")}
    <p class="lead" data-rv>One card for the everyday and the extraordinary. Spend from your global account, online or on the other side of the world.</p>
    <div data-rv>{btn("Explore your card", "personal/")}</div><p class="note" data-rv>Cash Me Plus · Manage it in your app</p></div>
  {ccards()}
</div></section>

<section class="expand" data-pin>
  <div class="expand__st">
    <div class="expand__img"><img src="assets/img/people/lifestyle.jpg" alt="Friends enjoying time together in the city" width="2400" height="1600" loading="lazy"></div>
    <div class="expand__c"><p class="eb">LIFE DOESN’T STAY IN ONE CURRENCY</p><h2 class="h2">Neither should<br><em>your money.</em></h2>
      <p class="lead">Hold multiple currencies. Convert when you need to. Keep your plans moving across borders.</p></div>
  </div>
</section>
<div class="wrap"><div class="curr">{curr}</div><p class="note" style="margin-top:20px" data-rv>25+ supported currencies. Availability depends on your location and account.</p></div>

<section class="sec"><div class="wrap split">
  <div class="frame" data-scroll data-rv><img src="assets/img/people/business.jpg" alt="Professionals collaborating in a shared office" width="1800" height="2700" loading="lazy"><span class="frame__tag">FROM LATAM TO YOUR NEXT MARKET</span></div>
  <div class="stack"><p class="eb" data-rv>CASH ME BUSINESS</p>{h2("Your next market.", "<em>Closer than you think.</em>")}
    <p class="lead" data-rv>Receive international payments, pay suppliers and manage multi-currency balances. Financial tools for a business that thinks beyond borders.</p>
    <div class="rows" data-rv>{biz}</div><div data-rv>{btn("Explore business accounts", "business/")}</div></div>
</div></section>

<section class="panel sec"><div class="tiles"></div><div class="wrap split">
  <div class="stack"><p class="eb" data-rv>CONFIDENCE COMES STANDARD</p>{h2("Your money.", "<em>Your peace of mind.</em>")}
    <p class="lead" data-rv>Secure verification, transaction monitoring and added authentication help protect your account. Cash Me works with licensed financial partners to provide regulated services where applicable.</p>
    <div class="pills" data-rv><span>{ic("id")}Digital identity verification</span><span>{ic("lock")}Account security settings</span><span>{ic("shield")}3D Secure authentication</span></div>
    <div data-rv>{link("Get to know Cash Me", "company/")}</div></div>
  <div class="secu__vis" data-scroll><div class="tour__glow"></div><div class="tour__ring" style="width:460px;height:460px"></div><div class="tour__ring tour__ring--d" style="width:680px;height:680px"></div>{phone("security", P, alt="Cash Me app: profile, verification and security settings")}</div>
</div><div class="grain"></div></section>
<section class="sec"><div class="wrap">
  <div class="sec__hd"><p class="eb" data-rv>GET STARTED</p>{h2("Make your", "<em>first move.</em>")}</div>
  {steps(STEPS_HOME)}
</div></section>

<section class="sec sec--tight" style="padding-top:0"><div class="wrap faqsec">
  <div class="faqsec__l"><p class="eb" data-rv>THE DETAILS MATTER</p>{h2("Good to", "<em>know.</em>")}<div data-rv>{link("Visit our help centre", "help-support/")}</div></div>
  <div data-rv>{faq(FAQ_HOME)}</div>
</div></section>

{final(P, ["A world of possibilities.", "<em>One Cash Me account.</em>"], eyebrow="FROM LATAM. TO EVERYWHERE.")}
''' + footer(P)

# ───────────────────────── PERSONAL ─────────────────────────
def personal():
    P = "../"
    tiles = "".join(f'<div class="c" data-rv style="--d:{i*.08}s"><small>{r}</small><span class="sym">{s}</span><div class="row"><strong>{c}</strong>{ic("ne")}</div></div>' for i, (s, c, r) in enumerate([("€", "EUR", "Europe"), ("$", "USD", "United States"), ("£", "GBP", "United Kingdom"), ("R$", "BRL", "Brazil")]))
    vis = f'<div class="hero__vis" data-rv style="--d:.2s">{phone("overview", P, alt="Cash Me app: account overview and currency balances", eager=True)}<span class="chip" style="left:2%;top:18%"><b>{ic("globe")}</b>25+ currencies</span><span class="chip" style="right:0;bottom:16%;animation-delay:-3s"><b>{ic("card")}</b>Mastercard</span></div>'
    return head("personal", P) + header("personal", P) + page_hero(P, "PERSONAL / A WORLD OF YOUR OWN", "Your life.<br><em>Your global account.</em>",
        "Earn in one currency. Live in another. Send a little love home. Bring every part of your life together in one global account.",
        btn("Open your account", P + "open-account/", "btn--light") + link("Explore personal plans", P + "pricing/"), vis) + marquee(["25+ currencies", "European IBAN", "Mastercard", "SEPA &amp; SWIFT"]) + f'''
<section class="sec"><div class="wrap">
  <div class="sec__hd"><p class="eb" data-rv>01 / FEEL AT HOME, GLOBALLY</p>{h2("Your money speaks", "<em>more than one language.</em>")}
    <p class="lead" data-rv>Hold different currencies in one place, with European IBAN access and international payment routes through our licensed partners.</p></div>
  <div class="curr" style="margin-top:0">{tiles}</div>
  <p class="note" style="margin-top:20px" data-rv>Currency and account availability depend on your location and eligibility.</p>
</div></section>
<section class="sec cardsec" style="padding-top:0"><div class="wrap split">
  {ccards()}
  <div class="stack"><p class="eb" data-rv>02 / CLOSE, EVEN FROM FAR AWAY</p>{h2("For the everyday.", "<em>And the miles away.</em>")}
    <p class="lead" data-rv>Shop online with a virtual card, carry Cash Me on your travels and send international payments from your account.</p>
    <div data-rv style="width:100%">{checks(["Virtual and physical card options", "Currency conversion when you need it", "Transfer tracking in your account"])}</div>
    <div data-rv>{btn("See fees &amp; plans", P + "pricing/")}</div></div>
</div></section>
<section class="sec" style="padding-top:0"><div class="wrap">
  <div class="sec__hd"><p class="eb" data-rv>03 / LESS BETWEEN YOU AND THE WORLD</p>{h2("A fresh start.", "<em>A few simple steps.</em>")}</div>
  {steps(STEPS_P)}
</div></section>
{final(P, ["Where to", "<em>next?</em>"], "A new city. A familiar face. A global account that goes with you.")}
''' + footer(P)

# ───────────────────────── BUSINESS ─────────────────────────
def business():
    P = "../"
    vis = f'<div class="hero__photo" data-rv style="--d:.2s"><img src="{P}assets/img/people/business.jpg" alt="Professionals collaborating in a shared office" width="1800" height="2700"><span class="frame__tag">YOUR NEXT CHAPTER. TOGETHER.</span></div>'
    return head("business", P) + header("business", P) + page_hero(P, "BUSINESS / AMBITION TRAVELS", "Business.<br><em>Without borders.</em>",
        "Your next client could be a continent away. Receive international payments, pay suppliers and manage your team’s spending from one business account.",
        btn("Open a business account", P + "open-account/?type=business", "btn--light") + link("Business plans", P + "pricing/?type=business"), vis,
        f'<div class="seals" data-rv style="--d:.32s"><span class="seal">{ic("globe")}From LATAM to your next market</span></div>') + marquee(["Business IBAN", "International payments", "Corporate cards", "Multi-currency balances"]) + f'''
<section class="sec"><div class="wrap">
  <div class="sec__hd"><p class="eb" data-rv>01 / ONE PLACE TO MOVE FORWARD</p>{h2("More markets.", "<em>Less getting in the way.</em>")}</div>
  <div class="grid3">{fcard("recv", "Get paid globally", "Receive eligible international payments with a business IBAN through our licensed partners.", "01")}{fcard("send", "Keep business moving", "Pay suppliers and contractors using SEPA and SWIFT payment routes.", "02", .1)}{fcard("users", "Give your team room", "Issue corporate cards and manage individual spending limits.", "03", .2)}</div>
</div></section>
<section class="panel sec"><div class="tiles"></div><div class="wrap split">
  <div class="stack"><p class="eb" data-rv>02 / FROM OPPORTUNITY TO OPERATION</p>{h2("Your business.", "<em>In every currency.</em>")}
    <p class="lead" data-rv>Keep multi-currency balances together and convert when you need to pay. From a European client to a supplier in Asia, build a workflow that fits your business.</p>
    <div data-rv>{link("Compare business fees", P + "pricing/?type=business")}</div></div>
  <div class="secu__vis" data-scroll><div class="tour__glow"></div><div class="tour__ring" style="width:460px;height:460px"></div><div class="tour__ring tour__ring--d" style="width:680px;height:680px"></div>{phone("eur", P, alt="Cash Me app: EUR deposit instructions")}</div>
</div><div class="grain"></div></section>
<section class="sec"><div class="wrap">
  <div class="sec__hd"><p class="eb" data-rv>03 / START WITH THE RIGHT FOUNDATION</p>{h2("Built for your business.", "<em>Verified for your world.</em>")}</div>
  {steps(STEPS_B)}
  <p class="note" style="margin-top:22px;max-width:640px" data-rv>Business accounts require KYB verification and provider approval. Have company registration and beneficial owner information ready.</p>
</div></section>
{final(P, ["Make your", "<em>next market.</em>"], "Bring your global ambitions into one business account.", business=True)}
''' + footer(P)

# ───────────────────────── PRICING ─────────────────────────
PLANS = {
 "personal": [("Basic", "€0", "Your first step into global finance.", ["25+ currencies", "One virtual Mastercard", "SEPA payment access", "Web and mobile access"], "€10–€25 one-time account opening. Optional IBAN: €5 setup + €1/month."),
              ("Premium", "€9.90–14.90", "For a life that crosses borders often.", ["Everything in Basic", "Physical Mastercard included", "Higher transfer limits", "Priority multilingual support"], "€10–€25 one-time account opening. Non-EEA IBAN available at additional cost.")],
 "business": [("Business", "€49", "The essentials for international business.", ["Business multi-currency account", "SEPA &amp; SWIFT payments", "Business EEA IBAN available", "Corporate card options"], "€100–€250 one-time account opening. IBAN and card fees apply."),
              ("Business Pro", "€99–199", "More control for your next stage of growth.", ["Everything in Business", "Team management", "Non-EEA IBAN available", "Eligible crypto on/off-ramp"], "€100–€250 one-time account opening. Crypto and add-ons subject to approval.")],
}
FEES = {
 "personal": [("Account opening", "€10–€25", "One-time"), ("EEA IBAN", "€5 setup + €1/month", "Personal accounts"), ("Physical Mastercard", "€9.90–€14.90", "Depending on card and plan"), ("SEPA incoming / outgoing", "0.30% · minimum €1", "Per transfer"), ("SWIFT incoming", "0.40% · minimum €20", "Per transfer"), ("SWIFT outgoing", "0.50% · minimum €40", "Per transfer"), ("Currency conversion", "0.8–2.5% spread", "Currency pair and volume apply")],
 "business": [("Account opening", "€100–€250", "One-time · KYB required"), ("EEA IBAN", "€30 setup + €10/month", "Business accounts"), ("Non-EEA IBAN", "€70 setup + €25/month", "Business Pro"), ("Virtual corporate card", "€2–€5", "Per card"), ("Physical corporate card", "€14.90", "Per card"), ("Crypto on/off-ramp", "0.75%", "Business Pro · eligible jurisdictions"), ("Currency conversion", "0.8–2.5% spread", "Currency pair and volume apply")],
}
FAQ_PRICING = [
 ("Does Basic have a monthly fee?", "Basic has no monthly plan fee. A one-time opening fee and service-specific charges can still apply. See the fee table above and the final quote during onboarding."),
 ("Are all services included in the monthly price?", "No. IBAN setup and maintenance, cards, transfers and currency conversion can carry separate fees. Check the full fee schedule for your account and service."),
 ("Where can I see my final transaction fee?", "Review the applicable rate and charges in your Cash Me account before you confirm a payment or conversion."),
 ("Which accounts have access to crypto?", "The published pricing schedule lists crypto on/off-ramp for Business Pro, through licensed partners in approved jurisdictions. Eligibility and compliance checks apply."),
]
def pricing():
    P = "../"
    def plans(kind):
        out = []
        for n, (name, price, copy, items, note) in enumerate(PLANS[kind]):
            hl = n == 1
            out.append(f'''<article class="plan{" plan--hl" if hl else ""}" data-rv style="--d:{n*.1}s"><div class="plan__hd"><h2>{name}&#8288;</h2><span>{"MORE POSSIBILITIES" if hl else "YOUR FOUNDATION"}</span></div>
  <p>{copy}</p><div class="plan__price">{price}<small>/ month</small></div>{btn("Choose " + name, f"{P}open-account/?type={kind}", "btn--light" if hl else "")}{checks(items)}<p class="note">{note}</p></article>''')
        return f'<div class="plans" data-plan="{kind}"{"" if kind == "personal" else " hidden"}>{"".join(out)}</div>'
    def table(kind):
        rows = "".join(f'<tr><th scope="row">{a}</th><td>{b}</td><td>{c}</td></tr>' for a, b, c in FEES[kind])
        return f'<div class="tbl-wrap" data-plan="{kind}"{"" if kind == "personal" else " hidden"} data-rv><table class="tbl"><caption>{kind.capitalize()} account fees</caption><thead><tr><th>Service</th><th>Fee</th><th>Details</th></tr></thead><tbody>{rows}</tbody></table></div>'
    hero = f'''<section class="hero hero--page hero--c" data-scroll="out">
  <div class="hero__bg"><img src="{P}assets/img/wave.webp" alt="" width="1440" height="810"></div><div class="tiles"></div>
  <div class="hero__in" style="padding-bottom:190px"><div class="hero__c">
    <p class="eb" data-rv>PRICING / KNOW YOUR CASH ME ACCOUNT</p><h1 class="h1" data-rv style="--d:.08s">More possibility.<br><em>Clearer pricing.</em></h1>
    <p class="lead" data-rv style="--d:.16s">Choose the account that fits your world. See the details before you make your move.</p>
    <div class="toggle" data-toggle role="group" aria-label="Account type" data-rv style="--d:.24s"><i></i><button type="button" data-v="personal" aria-pressed="true">{ic("user")}Personal</button><button type="button" data-v="business" aria-pressed="false">{ic("building")}Business</button></div>
  </div></div><div class="grain"></div></section>'''
    return head("pricing", P) + header("pricing", P) + hero + f'''
<div class="wrap">{plans("personal")}{plans("business")}</div>
<section class="sec"><div class="wrap">
  <div class="sec__hd"><p class="eb" data-rv>THE DETAILS / FEES &amp; SERVICES</p>{h2("All the little details.", "<em>Out in the open.</em>")}</div>
  {table("personal")}{table("business")}
  <p class="note" style="margin-top:22px;max-width:760px" data-rv>Published prices may vary by provider, country, plan and service. Confirm your quote during onboarding or before a transaction. <a class="t" style="color:var(--blue-2);font-weight:600" href="https://www.cashmepay.com/pricing" target="_blank" rel="noopener">Full Cash Me fee schedule ↗</a></p>
</div></section>
<section class="sec sec--tight" style="padding-top:0"><div class="wrap faqsec">
  <div class="faqsec__l"><p class="eb" data-rv>GOOD QUESTIONS</p>{h2("Good to know.", "<em>Before you go.</em>")}</div>
  <div data-rv>{faq(FAQ_PRICING)}</div>
</div></section>
{final(P, ["Choose your", "<em>next chapter.</em>"], "Explore Cash Me personal and business accounts.")}
''' + footer(P)

# ───────────────────────── CRYPTO ─────────────────────────
FAQ_CRYPTO = [
 ("Is crypto available in every country?", "No. Crypto services are offered only in approved jurisdictions and depend on partner availability, business eligibility and compliance review."),
 ("Can I use my personal account?", "The published Cash Me fee schedule lists crypto on/off-ramp under Business Pro. Review the current requirements with Cash Me before applying."),
 ("What should I check before a conversion?", "Confirm the asset, network, destination, exchange rate and all fees. Digital asset prices can change, transfers may be irreversible, and stablecoins can lose their peg."),
 ("Where can I check fees?", "Visit the Pricing page for the published on/off-ramp fee, then review the final transaction quote in the official application."),
]
def crypto():
    P = "../"
    vis = f'<div class="hero__vis" data-rv style="--d:.2s">{phone("crypto", P, alt="Cash Me app: digital asset portfolio", eager=True)}<span class="chip" style="left:0;top:20%"><b>{ic("coins")}</b>Fiat to crypto</span><span class="chip" style="right:0;bottom:18%;animation-delay:-3s"><b>{ic("swap")}</b>Crypto to fiat</span></div>'
    facts = "".join(f'<div data-rv style="--d:{i*.08}s"><span>{a}</span><strong>{b}</strong></div>' for i, (a, b) in enumerate([("ACCOUNT", "Business Pro"), ("ACCESS", "Subject to approval"), ("PROVIDED BY", "Licensed partners"), ("AVAILABILITY", "Approved jurisdictions")]))
    return head("crypto", P) + header("crypto", P) + page_hero(P, "CRYPTO / CONNECTED POSSIBILITIES", "Two worlds.<br><em>One connection.</em>",
        "Connect traditional money with supported digital assets. Explore on/off-ramp and stablecoin workflows for your business, through licensed partners.",
        btn("Explore Business Pro", P + "open-account/?type=business", "btn--light") + link("How it works", "#how-it-works", "d"), vis,
        '<p class="note" data-rv style="--d:.32s">For eligible businesses in approved jurisdictions.</p>') + marquee(["Fiat to crypto", "Crypto to fiat", "Stablecoin workflows", "Licensed partners"]) + f'''
<section class="sec" id="how-it-works"><div class="wrap">
  <div class="sec__hd"><p class="eb" data-rv>01 / A BRIDGE TO NEW POSSIBILITIES</p>{h2("Move between worlds.", "<em>Keep your direction.</em>")}</div>
  <div class="grid3">{fcard("coins", "Bring funds on-ramp", "Use eligible fiat balances to access supported assets through the partner’s available services.", "01")}{fcard("link", "Connect your workflows", "Explore stablecoin settlement for eligible international business activity.", "02", .1)}{fcard("recv", "Return to everyday money", "Convert supported assets back to fiat through the approved off-ramp workflow.", "03", .2)}</div>
</div></section>
<section class="sec" style="padding-top:0"><div class="wrap split">
  <div class="stack"><p class="eb" data-rv>02 / KNOW WHAT’S BEHIND THE CONNECTION</p>{h2("Built around", "<em>clear boundaries.</em>")}
    <p class="lead" data-rv>Cash Me connects you to licensed providers. It is not a crypto exchange and does not hold your crypto. Available assets, networks and services depend on the partner and your jurisdiction.</p>
    <div data-rv>{link("Meet the platform", P + "company/")}</div></div>
  <div class="facts">{facts}</div>
</div></section>
<section class="sec sec--tight" style="padding-top:0"><div class="wrap faqsec">
  <div class="faqsec__l"><p class="eb" data-rv>BEFORE YOU START</p>{h2("Clarity comes", "<em>first.</em>")}</div>
  <div data-rv>{faq(FAQ_CRYPTO)}</div>
</div></section>
{final(P, ["Connect your", "<em>business.</em>"], "Explore the possibilities with an eligible Business Pro account.", business=True)}
''' + footer(P)

# ───────────────────────── COMPANY ─────────────────────────
def company():
    P = "../"
    vis = f'<div class="hero__photo" data-rv style="--d:.2s"><img src="{P}assets/img/people/lifestyle.jpg" alt="Friends enjoying time together in the city" width="2400" height="1600" style="object-position:72% 30%"><span class="frame__tag">FROM LATIN AMERICA. FOR THE WORLD.</span></div>'
    return head("company", P) + header("company", P) + page_hero(P, "COMPANY / OUR ROOTS, YOUR HORIZON", "Global finance.<br><em>With people at its heart.</em>",
        "Cash Me was created for the people building a life between places. The family back home. The independent professional. The business ready for its next market.",
        btn("Open your account", P + "open-account/", "btn--light") + link("How we work", "#how-we-work", "d"), vis) + f'''
<section class="sec mission"><div class="wrap stack" style="align-items:center;gap:34px">
  <p class="eb" data-rv>OUR MISSION</p>
  <p class="fill" data-fill>Make global finance <em>feel closer.</em></p>
</div></section>
<section class="sec" style="padding-top:0"><div class="wrap split split--top">
  <div class="stack"><p class="eb" data-rv>01 / A BETTER STARTING POINT</p>{h2("Global access.", "<em>Human purpose.</em>")}</div>
  <div class="stack"><p class="h3" data-rv style="font-weight:400;line-height:1.3">Opportunity shouldn’t stop at a border. Neither should the tools you need to reach it.</p>
    <p class="lead" data-rv style="max-width:none">We bring multi-currency accounts, international payments, cards and partner-led financial services together in one digital experience. With roots in Latin America and CASHME LTD registered in England and Wales, United Kingdom, our focus is on people whose lives and ambitions connect countries.</p></div>
</div>
<div class="wrap" style="margin-top:clamp(50px,6vw,90px)">
  <div class="statrow"><div class="stat" data-rv><strong><span data-count="25">25</span>+</strong><span>Currencies supported</span></div><div class="stat" data-rv style="--d:.1s"><strong><span data-count="3">3</span></strong><span>Continents in our focus</span></div><div class="stat" data-rv style="--d:.2s"><strong><span data-count="1">1</span></strong><span>Connected platform</span></div></div>
  <div class="grid3">{fcard("globe", "For lives in motion", "Emigrants, expats and independent professionals who need to earn, spend and send across borders.")}{fcard("building", "For businesses going further", "LATAM companies, exporters and digital businesses working with clients and suppliers abroad.", d=.1)}{fcard("shield", "With the right foundations", "Digital onboarding and regulated financial services provided through licensed partners where applicable.", d=.2)}</div>
</div></section>
<section class="panel sec" id="how-we-work"><div class="tiles"></div><div class="wrap split">
  <div class="stack"><p class="eb" data-rv>02 / HOW WE WORK</p>{h2("One experience.", "<em>Shared expertise.</em>")}
    <p class="lead" data-rv>Cash Me brings together the product, onboarding experience and customer relationship. Licensed partners provide regulated services including accounts, payments and cards where applicable.</p>
    <p class="note" data-rv>Cash Me is a fintech platform, not a bank, EMI or crypto exchange.</p></div>
  <div class="duo" data-rv><div>{logo("logo", False)}<p>Technology · experience · support</p></div><span>+</span><div>{ic("shield")}<h3>Licensed partners</h3><p>Regulated financial infrastructure</p></div></div>
</div><div class="grain"></div></section>
<div style="height:clamp(70px,8vw,120px)"></div>
{final(P, ["A world to", "<em>belong to.</em>"], "Discover what Cash Me can make possible for you.")}
''' + footer(P)

# ───────────────────────── HELP ─────────────────────────
HELP = [
 ("Accounts", "Do I need a European address?", "Cash Me is designed for international users, including people outside Europe. Eligibility depends on your residence, account type and the provider’s onboarding requirements. Check the available countries in the official application."),
 ("Accounts", "What do I need to open an account?", "Have a valid government-issued photo ID and your personal information ready. Digital identity verification and additional documents may be requested. Businesses also need company and beneficial ownership information."),
 ("Accounts", "Where do I sign in to my account?", "Use the Log in page to continue to app.cashmepay.com, the official Cash Me application. Account credentials and verification are handled there."),
 ("Payments", "How can I track a transfer?", "Open your transfer history in the official application and select the payment to review its status. If you need help, keep the transfer reference ready when contacting support."),
 ("Payments", "How does a European IBAN work?", "Your IBAN identifies your eligible account for receiving supported payments. Check your account’s payment instructions, beneficiary details, currencies and supported routes before sharing them with a sender."),
 ("Payments", "What are the international transfer fees?", "Fees depend on the payment route and currency. The Pricing page lists the published SEPA, SWIFT and FX charges. Always check the quote in your account before confirming."),
 ("Cards", "Can I get a virtual and a physical card?", "Cash Me offers virtual and physical Mastercard options. Availability and issuance costs depend on your plan and location. Compare the options on the Pricing page."),
 ("Cards", "What if my card is lost or stolen?", "Open the official application and use the available card controls to block or freeze the card. Contact Cash Me support promptly and review recent transactions."),
 ("Security", "Is Cash Me a bank?", "Cash Me is a fintech platform. Regulated account, payment and card services are provided through licensed partners where applicable."),
 ("Security", "What if I notice an unfamiliar transaction?", "Review the transaction in your official account and contact support promptly. Never share a password, one-time code or full card details with anyone who contacts you."),
 ("Crypto", "Who can access crypto on/off-ramp?", "The published pricing schedule lists the service for eligible Business Pro customers through licensed partners, in approved jurisdictions. Provider and compliance checks apply."),
 ("Crypto", "Where can I find supported assets and networks?", "Check the available services in the official application or with Cash Me before moving funds. Asset and network support can vary by provider and jurisdiction."),
]
def help_support():
    P = "../"
    tops = "".join(f'<button type="button" data-cat="{c}" aria-pressed="{"true" if i == 0 else "false"}"><span>{"All topics" if c == "All" else c}</span><span>{i:02d}</span></button>' for i, c in enumerate(["All", "Accounts", "Payments", "Cards", "Security", "Crypto"]))
    hero = f'''<section class="hero hero--page hero--c" data-scroll="out" style="min-height:min(680px,calc(100svh - 24px))">
  <div class="hero__bg"><img src="{P}assets/img/wave.webp" alt="" width="1440" height="810"></div><div class="tiles"></div>
  <div class="hero__in"><div class="hero__c">
    <p class="eb" data-rv>HELP &amp; SUPPORT / WE’RE WITH YOU</p><h1 class="h1" data-rv style="--d:.08s">A little clarity.<br><em>A long way forward.</em></h1>
    <div class="search" data-rv style="--d:.16s">{ic("search")}<label class="sr" for="help-search">Search help articles</label><input id="help-search" type="search" placeholder="Search accounts, cards, transfers…" autocomplete="off"></div>
  </div></div><div class="grain"></div></section>'''
    return head("help-support", P) + header("help-support", P) + hero + f'''
<section class="sec sec--tight" data-help><div class="wrap help">
  <aside class="help__side"><p class="eb">BROWSE TOPICS</p><div class="topics" role="group" aria-label="Help topics">{tops}</div>
    <a class="help__login" href="{P}log-in/">{ic("lock")}<span>Need help with your account?<small>Sign in to Cash Me</small></span>{ic("ne")}</a></aside>
  <div><p class="help__status" role="status">12 answers</p>{faq([(q, a) for _, q, a in HELP], [c for c, _, _ in HELP])}
    <div class="empty" hidden>{ic("search")}<h2 class="h3">No matching answers.</h2><p class="note">Try another word or explore all topics.</p><button type="button" class="link">Reset search{ic("r")}</button></div></div>
</div></section>
{final(P, ["Still need", "<em>a hand?</em>"], "For questions specific to your account, use the official Cash Me support channels.", eyebrow="LET’S WORK IT OUT").replace(f'href="{P}open-account/"', 'href="https://www.cashmepay.com/help-support" target="_blank" rel="noopener"').replace("<span>Open your account</span>", "<span>Contact Cash Me</span>")}
''' + footer(P)

# ───────────────────────── OPEN ACCOUNT / LOG IN ─────────────────────────
def gate(page, P, left, box):
    return head(page, P) + header(page, P) + f'''
<section class="gate" data-scroll="out">
  <div class="hero__bg"><img src="{P}assets/img/wave.webp" alt="" width="1440" height="810"></div><div class="tiles"></div>
  <div class="gate__in"><div class="gate__l">{left}</div><div class="box" data-rv style="--d:.2s">{box}</div></div>
  <div class="grain"></div></section>
''' + footer(P)

def open_account():
    P = "../"
    left = f'''<p class="eb" data-rv>OPEN ACCOUNT / YOUR NEXT CHAPTER</p><h1 class="h1" data-rv style="--d:.08s;font-size:clamp(44px,6vw,88px)">A whole world.<br><em>With your name on it.</em></h1>
<p class="lead" data-rv style="--d:.16s">Choose how you want to go global. We’ll take you to Cash Me to get started.</p>
<div data-rv style="--d:.24s"><div class="ccard"><svg class="ccard__nfc ic" viewBox="0 0 24 24" aria-hidden="true">{I["nfc"]}</svg><span class="ccard__chip"></span>{logo(label=False)}<span class="ccard__plus">PLUS</span></div></div>'''
    def ready(kind, items):
        return f'<ul data-type="{kind}"{"" if kind == "personal" else " hidden"}>' + "".join(f"<li>{ic('check')}{i}</li>" for i in items) + "</ul>"
    box = f'''<div class="box__t"><span>01 / CHOOSE YOUR ACCOUNT</span>{ic("lock")}</div><h2 class="h2" style="font-size:clamp(30px,3vw,42px)">Make it yours.</h2>
<fieldset class="opts" data-opts><legend class="sr">Account type</legend>
  <label><input type="radio" name="account-type" value="personal" checked>{ic("user")}<span><strong>Personal</strong><small>For your life across borders.</small></span><i></i></label>
  <label><input type="radio" name="account-type" value="business">{ic("building")}<span><strong>Business</strong><small>For your next market.</small></span><i></i></label></fieldset>
<div class="ready" aria-live="polite"><h3>Have these ready</h3>{ready("personal", ["A valid government-issued photo ID", "Your personal and contact details", "A device for digital identity verification"])}{ready("business", ["Company registration information", "Director and beneficial owner details", "Valid identification documents"])}</div>
{btn("Continue to Cash Me", APP)}
<p>You’ll continue at <strong>app.cashmepay.com</strong> to select and complete your <span data-type-text>personal</span> application. Account opening is subject to eligibility and approval.</p>
<p>Already part of Cash Me? <a class="t" href="{P}log-in/">Log in ↗</a></p>
<a class="t" href="{P}pricing/?type=personal" data-type-href="{P}pricing/?type={{t}}">Review <span data-type-text>personal</span> plans &amp; fees</a>'''
    return gate("open-account", P, left, box)

def log_in():
    P = "../"
    left = f'''<p class="eb" data-rv>LOG IN / GOOD TO HAVE YOU BACK</p><h1 class="h1" data-rv style="--d:.08s;font-size:clamp(44px,6vw,88px)">Your world.<br><em>Right where you left it.</em></h1>
<p class="lead" data-rv style="--d:.16s">Your balances. Your cards. Your next move. Continue to your Cash Me account.</p>
<div class="gate__mark" data-rv style="--d:.24s">{ic("globe")}<span>ONE ACCOUNT.<br>ALL YOUR POSSIBILITIES.</span></div>'''
    box = f'''<div class="box__t"><span>ACCOUNT ACCESS</span>{ic("lock")}</div>
<span class="fc__ic" style="width:64px;height:64px;border-radius:18px">{ic("shield")}</span><h2 class="h2" style="font-size:clamp(30px,3vw,42px)">Welcome back.</h2>
<p>Your account lives in the official Cash Me application. Sign in there to access your money and manage your account.</p>
{btn("Log in to Cash Me", APP)}
<span class="dest">{ic("lock")}app.cashmepay.com{ic("ne")}</span>
<div class="ready"><h3>Having trouble signing in?</h3><p style="margin:8px 0 12px">Use the recovery options in the Cash Me application or visit our help centre.</p><a class="t" href="{P}help-support/">Get help →</a></div>
<p>New here? <a class="t" href="{P}open-account/">Open an account ↗</a></p>'''
    return gate("log-in", P, left, box)

PAGES = {"": home, "personal": personal, "business": business, "pricing": pricing, "crypto": crypto, "company": company, "help-support": help_support, "open-account": open_account, "log-in": log_in}

# ───────────────────────── idiomas ─────────────────────────
# Inglês na raiz, português em /pt/ e espanhol em /es/. As páginas traduzidas são geradas a partir
# da versão em inglês (i18n_tools.translate + dicionários em i18n_pt.py / i18n_es.py).
import re, i18n_tools
from i18n_data import TABLES, KEEP, CTX
LANGS = ["en", "pt", "es"]
HTML_LANG = {"en": "en", "pt": "pt-BR", "es": "es"}
LANG_NAME = {"en": "English", "pt": "Português", "es": "Español"}
SW_LABEL = {"en": "Language", "pt": "Idioma", "es": "Idioma"}
# fusos de países de língua portuguesa e espanhola: a localização decide o idioma na primeira visita
TZ_PT = r"^(America\/(Sao_Paulo|Bahia|Belem|Fortaleza|Recife|Maceio|Araguaina|Santarem|Manaus|Cuiaba|Campo_Grande|Porto_Velho|Boa_Vista|Rio_Branco|Eirunepe|Noronha)|Brazil\/.*|Europe\/Lisbon|Atlantic\/(Madeira|Azores|Cape_Verde)|Africa\/(Luanda|Maputo|Bissau|Sao_Tome))$"
TZ_ES = r"^(Europe\/Madrid|Atlantic\/Canary|Africa\/(Ceuta|Malabo)|Pacific\/(Galapagos|Easter)|America\/(Mexico_City|Cancun|Merida|Monterrey|Matamoros|Chihuahua|Ciudad_Juarez|Ojinaga|Mazatlan|Bahia_Banderas|Hermosillo|Tijuana|Bogota|Lima|Santiago|Punta_Arenas|Caracas|La_Paz|Asuncion|Montevideo|Guayaquil|Panama|Costa_Rica|El_Salvador|Guatemala|Tegucigalpa|Managua|Havana|Santo_Domingo|Puerto_Rico|Buenos_Aires|Cordoba|Mendoza|Argentina\/.*))$"
HEAD_JS = """<script>/* idioma pela localização: fuso horário do visitante; depois o idioma do navegador; a escolha manual fica salva */
(function(){var d=document,h=d.documentElement,cur=h.lang.slice(0,2),s=null;try{s=localStorage.getItem('cm-lang')}catch(e){}
function geo(){var tz='';try{tz=Intl.DateTimeFormat().resolvedOptions().timeZone||''}catch(e){}
if(/%s/.test(tz))return'pt';if(/%s/.test(tz))return'es';
var n=navigator.languages&&navigator.languages.length?navigator.languages:[navigator.language||''];
for(var i=0;i<n.length;i++){var c=String(n[i]||'').slice(0,2).toLowerCase();if(c==='pt'||c==='es'||c==='en')return c}return'en'}
var q=/[?&]lang=(en|pt|es)\\b/.exec(location.search),want=q?q[1]:s;
if(q){try{localStorage.setItem('cm-lang',q[1])}catch(e){}}
if(!want&&cur==='en')want=geo();
if(want&&want!==cur){var a=d.querySelector('link[rel="alternate"][hreflang="'+want+'"]');
if(a){h.style.visibility='hidden';var qs=location.search.replace(/([?&])lang=[a-z]+&?/,'$1').replace(/[?&]$/,'');location.replace(a.getAttribute('href')+qs+location.hash)}}
})();</script>""" % (TZ_PT, TZ_ES)

def rel(frm, to, folder):
    """Caminho relativo da página `folder` no idioma `frm` até a mesma página no idioma `to`."""
    up = "../" * ((frm != "en") + (1 if folder else 0))
    target = ("" if to == "en" else to + "/") + (folder + "/" if folder else "")
    return (up + target) or "./"

def localize(doc, lang, folder, missing):
    if lang != "en":
        table = dict(TABLES[lang]); table.update({k: v for (ctx, k), v in CTX[lang].items() if ctx == (folder or "home")})
        doc = i18n_tools.translate(doc, table, KEEP, missing)
        doc = doc.replace('="assets/', '="../assets/') if not folder else doc.replace('="../assets/', '="../../assets/')
        doc = doc.replace('<html lang="en">', f'<html lang="{HTML_LANG[lang]}">', 1)
    alts = "".join(f'<link rel="alternate" hreflang="{l}" href="{rel(lang, l, folder)}">\n' for l in LANGS)
    alts += f'<link rel="alternate" hreflang="x-default" href="{rel(lang, "en", folder)}">\n'
    sw = f'<div class="lang" role="group" aria-label="{SW_LABEL[lang]}">' + "".join(
        f'<a href="{rel(lang, l, folder)}" data-setlang="{l}" hreflang="{l}" title="{LANG_NAME[l]}"{" aria-current=true" if l == lang else ""}>{l.upper()}</a>' for l in LANGS) + "</div>"
    return doc.replace("<!--I18N-HEAD-->", alts + HEAD_JS, 1).replace("<!--LANG-SW-->", sw)

if __name__ == "__main__":
    missing = {l: set() for l in LANGS}
    for folder, fn in PAGES.items():
        src = fn()
        for lang in LANGS:
            out_dir = os.path.join(HERE, "" if lang == "en" else lang, folder)
            os.makedirs(out_dir, exist_ok=True)
            doc = localize(src, lang, folder, missing[lang])
            with open(os.path.join(out_dir, "index.html"), "w", encoding="utf-8") as f:
                f.write(doc)
        print(f"{(folder or 'home') + '/index.html':28s} {len(src)//1024:4d} KB  × {len(LANGS)} idiomas")
    for lang in LANGS[1:]:
        if missing[lang]:
            print(f"\n[{lang}] {len(missing[lang])} textos sem tradução:")
            for s in sorted(missing[lang]): print("   ", s)
