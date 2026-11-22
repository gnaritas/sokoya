#!/usr/bin/env python3
"""SOKOYA — template v2 page generator (websites lane, 2026-11-21, t_5eef3a57).
All copy comes from the verified-facts card body + sources re-checked 2026-11-21;
unknowns omitted, never guessed (Thu/Fri regular hours hidden behind holiday
overrides in GBP -> 'call to confirm'; no prices online per Patch coverage).
Output: public/*.html + sitemap.xml + robots.txt. Canonical/OG pinned to -demo host.
"""
import json, os

ORIGIN = "https://sokoya-demo.up.railway.app"
SITE = "SOKOYA"
OT = "https://www.opentable.com/r/sokoya-reservations-pittsburgh"
FB = "https://www.facebook.com/sokoyapgh"
IG = "https://www.instagram.com/sokoyapgh/"
MAIL = "sokoyapittsburgh@outlook.com"
TEL_DISPLAY = "(412) 404-2020"
TEL_HREF = "+14124042020"
GEO_LAT, GEO_LON = 40.4601252, -79.9248739  # GBP place-card marker coords (place URL !8m2!3d!4d, 2026-11-21)
MAPQ = "135+S+Highland+Ave,+Pittsburgh,+PA+15206"
BUILT = "<!-- BUILT-2026-11-21 -->"

MAP_EMBED = f'<iframe src="https://www.google.com/maps?q={MAPQ}&output=embed" title="Map: {SITE}, 135 S Highland Ave, Pittsburgh, PA 15206"></iframe>'
MAP_LINK = f"https://maps.google.com/maps?q={MAPQ}"

STAR = ('<svg class="stars" viewBox="0 0 130 24" role="img" aria-label="Rated 4.7 out of 5 on Google">'
        '<defs><linearGradient id="starcut"><stop offset="70%" stop-color="currentColor"/><stop offset="70%" stop-color="transparent"/></linearGradient></defs>'
        '<g fill="currentColor">'
        '<path d="M12 1.5l3.1 6.9 7.4.7-5.6 5 1.6 7.3L12 17.9l-6.5 3.5 1.6-7.3-5.6-5 7.4-.7Z"/>'
        '<path d="M38 1.5l3.1 6.9 7.4.7-5.6 5 1.6 7.3L38 17.9l-6.5 3.5 1.6-7.3-5.6-5 7.4-.7Z"/>'
        '<path d="M64 1.5l3.1 6.9 7.4.7-5.6 5 1.6 7.3L64 17.9l-6.5 3.5 1.6-7.3-5.6-5 7.4-.7Z"/>'
        '<path d="M90 1.5l3.1 6.9 7.4.7-5.6 5 1.6 7.3L90 17.9l-6.5 3.5 1.6-7.3-5.6-5 7.4-.7Z"/>'
        '<path d="M116 1.5l3.1 6.9 7.4.7-5.6 5 1.6 7.3L116 17.9l-6.5 3.5 1.6-7.3-5.6-5 7.4-.7Z" fill="url(#starcut)"/></g></svg>')

def head(path, title, desc, og=True):
    canonical = ORIGIN + ("" if path == "/" else path)
    extra = ""
    if og:
        extra = (f'<meta property="og:title" content="{title}">\n'
                 f'<meta property="og:description" content="{desc}">\n'
                 f'<meta property="og:url" content="{canonical}">\n'
                 f'<meta property="og:image" content="{ORIGIN}/og.png">\n'
                 f'<meta property="og:type" content="website">\n'
                 f'<meta name="twitter:card" content="summary_large_image">\n')
    return f'''<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title}</title>
<meta name="description" content="{desc}">
<meta name="robots" content="noindex, nofollow">
<link rel="canonical" href="{canonical}">
<link rel="icon" href="/favicon.svg" type="image/svg+xml">
{extra}<link rel="stylesheet" href="/style.css">
</head>
<body>
<a class="skip" href="#main">Skip to content</a>
<div class="band" aria-hidden="true"></div>
'''

HEADER = f'''<header class="top"><div class="wrap"><a class="brand" href="/"><svg class="mark" viewBox="0 0 100 100" role="img" aria-label="{SITE} emblem: a paper lantern between two skewers"><path d="M50 14v8M50 78v8" stroke="#c99a3f" stroke-width="4" stroke-linecap="round"/><path d="M50 22c-14 0-22 9-22 21 0 14 9 23 22 23s22-9 22-23c0-12-8-21-22-21Z" fill="#c8402f"/><path d="M50 22v44M36 24.5v39.5M64 24.5v39.5M29 33c-2 8-2 22 0 29M71 33c2 8 2 22 0 29" stroke="#7c2417" stroke-width="2" opacity=".55"/><path d="M32 21h36M32 70h36" stroke="#c99a3f" stroke-width="5" stroke-linecap="round"/><g stroke="#e0b968" stroke-width="4" stroke-linecap="round"><path d="M14 12l14 10M86 12l-14 10"/></g><g fill="#e0b968"><circle cx="14" cy="11" r="3.4"/><circle cx="86" cy="11" r="3.4"/></g><path d="M46 62c0-4 2-6 4-6s4 2 4 6-2 10-4 10-4-6-4-10Z" fill="#f5efe4" opacity=".85"/></svg><span class="word">{SITE}<small>Izakaya · sushi bar · East Liberty Pittsburgh</small></span></a><nav class="main" aria-label="Main"><ul><li><a href="/menu">Menu</a></li><li><a href="/story">Story</a></li><li><a href="/visit">Visit</a></li><li><a class="btn" href="{OT}" rel="noopener">Book a table</a></li></ul></nav></div></header>
<svg class="dust" viewBox="0 0 1200 84" preserveAspectRatio="none" aria-hidden="true"><g fill="#c8402f"><path d="M0 0h150v26l-22 18-22-18-22 18-22-18-22 18-22-18H0Z"/><path d="M182 0h150v26l-22 18-22-18-22 18-22-18-22 18-22-18H182Z"/><path d="M364 0h150v26l-22 18-22-18-22 18-22-18-22 18-22-18H364Z" opacity=".85"/><path d="M546 0h150v26l-22 18-22-18-22 18-22-18-22 18-22-18H546Z" opacity=".9"/><path d="M728 0h150v26l-22 18-22-18-22 18-22-18-22 18-22-18H728Z" opacity=".8"/><path d="M910 0h150v26l-22 18-22-18-22 18-22-18-22 18-22-18H910Z" opacity=".9"/><path d="M1092 0h108v26l-18 18-18-18-18 18-18-18-18 18Z" opacity=".85"/></g><g fill="#c99a3f"><circle cx="75" cy="70" r="3"/><circle cx="257" cy="74" r="2.4"/><circle cx="439" cy="68" r="3"/><circle cx="621" cy="76" r="2.4"/><circle cx="803" cy="66" r="3"/><circle cx="985" cy="72" r="2.6"/></g></svg>
<main id="main">
'''

FOOTER = f'''</main>

<footer class="site"><div class="wrap"><div class="nap"><p class="fbrand">{SITE}</p><address>135 S Highland Ave<br>Pittsburgh, Pennsylvania 15206<br>East Liberty · modern Japanese izakaya<br>{TEL_DISPLAY} · <a href="mailto:{MAIL}">{MAIL}</a></address></div><nav aria-label="Footer"><ul><li><a href="/menu">Menu</a></li><li><a href="/sushi-sashimi">Sushi &amp; Sashimi</a></li><li><a href="/yakitori-small-plates">Yakitori &amp; Small Plates</a></li><li><a href="/sake-bar">Sake Bar</a></li><li><a href="/story">Story</a></li><li><a href="/visit">Visit</a></li><li><a href="/contact">Contact</a></li><li><a href="/privacy">Privacy</a></li></ul></nav><p class="socials"><a href="{IG}" rel="noopener">Instagram</a> · <a href="{FB}" rel="noopener">Facebook</a> · <a href="{OT}" rel="noopener">Book on OpenTable</a></p><p class="footline">© 2026 {SITE} · modern Japanese izakaya · 135 S Highland Ave, Pittsburgh, PA 15206</p></div></footer>
{BUILT}
'''

def ld(blocks):
    return '<script type="application/ld+json">\n' + json.dumps({"@graph": blocks}, indent=1, ensure_ascii=False) + '\n</script>\n</body>\n</html>'

def web_page(path, name, desc):
    return {
        "@type": "WebPage", "@id": ORIGIN + path, "name": name, "description": desc,
        "url": ORIGIN + path, "isPartOf": {"@id": ORIGIN + "/#sokoya"},
    }

def breadcrumb(path, crumbs):
    return {"@type": "BreadcrumbList", "itemListElement": [
        {"@type": "ListItem", "position": i + 1, "name": n, "item": ORIGIN + p}
        for i, (n, p) in enumerate(crumbs)]}

def service(sid, name, desc, path):
    return {
        "@type": "Service", "@id": ORIGIN + path + "#" + sid, "name": name,
        "description": desc, "url": ORIGIN + path,
        "provider": {"@id": ORIGIN + "/#sokoya"},
        "areaServed": {"@type": "City", "name": "Pittsburgh", "addressRegion": "PA"},
    }

# ---------------- pages ----------------
pages = {}

pages["/"] = dict(
    title="SOKOYA — Modern Japanese Izakaya &amp; Sushi Bar in Pittsburgh PA",
    desc="SOKOYA is a modern Japanese izakaya in East Liberty, Pittsburgh — sushi and sashimi, charcoal-grilled yakitori, shareable small plates, sake, Japanese beers and cocktails at 135 S. Highland Ave. Rated 4.7 on Google. Book on OpenTable.",
    og=True,
    body=f'''<section class="hero"><div class="wrap"><div class="herotext"><span class="label">Modern Japanese izakaya · East Liberty, Pittsburgh</span><div class="stubs"><span class="stub">4.7 on Google · 25 reviews</span><span class="stub alt">Soft-opened Nov 16, 2026</span><span class="stub alt">Sushi · yakitori · sake</span></div><h1>SOKOYA <em>izakaya &amp; sushi bar</em></h1><p class="sub">A modern Japanese izakaya in the old Patron space on South Highland Avenue — charcoal grill, a proper sushi bar, shareable plates, sake and handcrafted cocktails, a few blocks from the East Liberty crossing.</p><hr class="rule"><div class="ctas"><a class="btn" href="{OT}" rel="noopener">Book on OpenTable</a><a class="btn ghost" href="tel:{TEL_HREF}">Call {TEL_DISPLAY}</a><a class="btn ghost" href="/menu">The menu story</a></div><p class="heronote">Izakaya description per the restaurant&rsquo;s OpenTable profile; rating from its Google listing; opening date and space per Pittsburgh press coverage, November 2026.</p></div><div class="heroartcell"><svg class="heroart" viewBox="0 0 560 430" role="img" aria-label="Illustration of a glowing red paper lantern hanging from a dark eave above stylized waves, with rising steam curls and scattered sparks"><defs><radialGradient id="glow"><stop offset="0%" stop-color="#e0b968" stop-opacity=".55"/><stop offset="100%" stop-color="#e0b968" stop-opacity="0"/></radialGradient></defs><rect x="0" y="0" width="560" height="56" rx="10" fill="#12100e"/><path d="M30 56h500" stroke="#c8402f" stroke-width="10"/><path d="M60 56v46M140 56v30M420 56v30M500 56v46" stroke="#c8402f" stroke-width="8" stroke-linecap="round"/><g fill="#c8402f"><path d="M28 56h96v34l-16 14-16-14-16 14-16-14-16 14Z"/><path d="M436 56h96v34l-16 14-16-14-16 14-16-14-16 14Z" opacity=".85"/></g><circle cx="280" cy="235" r="150" fill="url(#glow)"/><path d="M280 70v22" stroke="#c99a3f" stroke-width="6" stroke-linecap="round"/><path d="M280 92c-46 0-74 30-74 68 0 46 31 78 74 78s74-32 74-78c0-38-28-68-74-68Z" fill="#c8402f"/><path d="M280 92v146M242 96v138M318 96v138M216 118c-7 26-7 74 0 100M344 118c7 26 7 74 0 100" stroke="#7c2417" stroke-width="3.5" opacity=".5"/><path d="M206 88h148M206 242h148" stroke="#c99a3f" stroke-width="10" stroke-linecap="round"/><path d="M280 242v30" stroke="#c99a3f" stroke-width="5" stroke-linecap="round"/><path d="M268 152c0-11 5-17 12-17s12 6 12 17-5 29-12 29-12-18-12-29Z" fill="#f5efe4" opacity=".85"/><g fill="none" stroke="#e0b968" stroke-width="4" stroke-linecap="round" opacity=".8"><path d="M232 66c-10-8-8-20 2-26 8-6 8-14 2-20"/><path d="M328 66c-10-8-8-20 2-26 8-6 8-14 2-20"/></g><g fill="none" stroke="#403833" stroke-width="5" stroke-linecap="round"><path d="M40 392c22-26 58-26 80 0 22-26 58-26 80 0 22-26 58-26 80 0 22-26 58-26 80 0 22-26 58-26 80 0 22-26 58-26 80 0"/><path d="M40 424c22-26 58-26 80 0 22-26 58-26 80 0 22-26 58-26 80 0 22-26 58-26 80 0 22-26 58-26 80 0 22-26 58-26 80 0" opacity=".55"/></g><g fill="#e0b968"><circle cx="120" cy="150" r="3.4"/><circle cx="164" cy="212" r="2.6"/><circle cx="430" cy="140" r="3"/><circle cx="466" cy="204" r="2.4"/><circle cx="404" cy="268" r="2.8"/><circle cx="148" cy="288" r="2.8"/><circle cx="96" cy="240" r="2.4"/><circle cx="480" cy="96" r="2.8"/></g></svg></div></div></section>

<section class="block"><div class="wrap"><span class="label">Izakaya style, done properly</span><h2>Shareable plates, charcoal fire, a real sushi bar</h2><p class="lede">An izakaya is a casual Japanese table built for sharing — many small plates, a busy grill, drinks flowing. SOKOYA brings that format to East Liberty: sushi and sashimi, charcoal-grilled yakitori, and fusion plates that wander happily beyond the classics.</p><div class="strip"><div class="chip verm"><h3>Sushi &amp; sashimi</h3><p>A built-in sushi bar — fresh sashimi, beautiful presentation and crispy hand rolls are what first guests keep praising.</p><p><a href="/sushi-sashimi">Inside sushi &amp; sashimi →</a></p></div><div class="chip gold"><h3>Charcoal grill &amp; small plates</h3><p>Charcoal-grilled yakitori is the anchor, with small plates like takoyaki and fusion dishes such as squid ink pasta and tartare.</p><p><a href="/yakitori-small-plates">Inside the grill →</a></p></div><div class="chip"><h3>Sake &amp; the izakaya bar</h3><p>A curated sake selection, Japanese beers and handcrafted cocktails — the Tokyo Mule already has fans.</p><p><a href="/sake-bar">Inside the bar →</a></p></div></div><div class="ratingband"><div class="ratingline">{STAR}<strong>4.7 out of 5</strong><span>· 25 Google reviews from its first weeks open</span></div><a class="btn ghost" href="{OT}" rel="noopener">Book on OpenTable</a></div><p class="qsrc">menu styles per triblive&rsquo;s opening coverage and the restaurant&rsquo;s OpenTable profile; takoyaki from a local food creator&rsquo;s visit post; rating from its Google listing, November 21, 2026</p></div></section>

<section class="quotband"><div class="wrap"><blockquote>&ldquo;A modern Japanese izakaya&hellip; traditional Japanese flavors and contemporary culinary creativity.&rdquo;<span class="qsrc">— from the restaurant&rsquo;s OpenTable profile listing, November 2026</span></blockquote></div></section>

<section class="block"><div class="wrap"><span class="label">The old Patron space, rebuilt</span><h2>A room built for the long evening</h2><p class="lede">SOKOYA takes over the South Highland space where Patron Mexican Grill served until November 2025 — renovated with a sushi bar, wooden tables and new lighting: natural wood, ambient light, a room first guests keep calling stunning.</p><div class="openstrip"><div><h3>Soft-opened Monday, November 16</h3><p>Reservations opened on OpenTable on November 12 and the doors followed a few days later. The press covered the build-out from February on — the room is real and it&rsquo;s open now.</p></div><a class="btn ghost" href="/story">Read the story</a></div><p class="qsrc">space, renovation and dates per triblive and pennsylvasia coverage, November 2026; room praise from Google guest reviews, November 2026</p></div></section>

<section class="quotband"><div class="wrap"><blockquote>&ldquo;The interior is stunning and beautifully designed&hellip; a great spot for a date night or dinner with friends.&rdquo;<span class="qsrc">— a Google guest review, November 2026</span></blockquote></div></section>

<section class="block"><div class="wrap"><span class="label">Find it</span><h2>135 S Highland Ave, East Liberty</h2><div class="mapgrid"><div><p class="lede">Pittsburgh, PA 15206 — on South Highland Avenue in East Liberty, in the former Patron building. The address and phone are the ones published on the restaurant&rsquo;s Google listing.</p><div class="ctas" style="margin-top:22px"><a class="btn" href="{MAP_LINK}" rel="noopener">Get directions</a><a class="btn ghost" href="/visit">Hours &amp; details</a></div></div><div><div class="mapcell">{MAP_EMBED}</div><p class="mapnote"><a href="{MAP_LINK}" rel="noopener">Open in Google Maps</a> · 4.7 on Google from 25 reviews.</p></div></div></div></section>

<section class="callband"><div class="wrap"><div><h2>Nights like this deserve a table.</h2><p>Reservations are open on OpenTable, the phone rings, and the form reaches the restaurant&rsquo;s inbox. Questions about groups, a specific night or what&rsquo;s grilling? Ask.</p></div><div class="ctas" style="margin:0"><a class="btn" href="{OT}" rel="noopener">Book on OpenTable</a><a class="btn ghost" href="/contact">Send a note</a></div></div></section>
''',
    ld=[
        dict({"@type": "Restaurant", "@id": ORIGIN + "/#sokoya", "name": SITE,
              "description": "A modern Japanese izakaya at 135 S Highland Ave in East Liberty, Pittsburgh — sushi and sashimi, charcoal-grilled yakitori, shareable small plates and fusion dishes, sake, Japanese beers and cocktails.",
              "url": ORIGIN + "/", "image": ORIGIN + "/og.png",
              "telephone": "tel:" + TEL_HREF,
              "servesCuisine": ["Japanese"],
              "priceRange": "$$",
              "address": {"@type": "PostalAddress", "streetAddress": "135 S Highland Ave",
                          "addressLocality": "Pittsburgh", "addressRegion": "PA", "postalCode": "15206", "addressCountry": "US"},
              "geo": {"@type": "GeoCoordinates", "latitude": GEO_LAT, "longitude": GEO_LON},
              "hasMap": MAP_LINK,
              "hasMenu": {"@type": "Menu", "name": "SOKOYA menu style", "url": ORIGIN + "/menu"},
              "openingHoursSpecification": [
                  {"@type": "OpeningHoursSpecification", "dayOfWeek": ["Monday", "Tuesday", "Wednesday"],
                   "opens": "16:00", "closes": "22:00"},
                  {"@type": "OpeningHoursSpecification", "dayOfWeek": "Saturday",
                   "opens": "11:00", "closes": "22:30"},
                  {"@type": "OpeningHoursSpecification", "dayOfWeek": "Sunday",
                   "opens": "11:00", "closes": "21:00"}],
              "aggregateRating": {"@type": "AggregateRating", "ratingValue": "4.7", "reviewCount": "25",
                                  "bestRating": "5", "worstRating": "1"},
              "acceptingReservation": {"@type": "AcceptingReservation", "url": OT},
              "sameAs": [FB, IG]},
             ),
        web_page("/", "SOKOYA — Modern Japanese Izakaya &amp; Sushi Bar in Pittsburgh PA",
                 "A modern Japanese izakaya in East Liberty, Pittsburgh — sushi, sashimi, charcoal yakitori, small plates, sake and cocktails. 4.7 on Google."),
        breadcrumb("/", [("Home", "/"), ("Visit", "/visit"), ("Contact", "/contact")]),
    ],
)

pages["/menu"] = dict(
    title="Menu &amp; Kitchen — SOKOYA, Pittsburgh PA",
    desc="What SOKOYA's kitchen is known for: sushi and sashimi from its sushi bar, charcoal-grilled yakitori, takoyaki, small plates and fusion dishes like squid ink pasta and tartare, plus sake, Japanese beers and cocktails. Pittsburgh izakaya.",
    og=True,
    body=f'''<section class="minihero"><div class="wrap"><div><span class="label">At the table · East Liberty</span><h1>Small plates, <em>big night</em></h1><p class="sub">Izakaya means a casual Japanese table built for sharing — many plates, a busy grill, drinks flowing. This is what SOKOYA&rsquo;s kitchen is known for.</p></div></div></section>
<section class="block"><div class="wrap"><span class="label">The kitchen, in three moves</span><h2>Sushi · grill · bar</h2><div class="strip"><div class="chip verm"><h3>The sushi bar</h3><p>Sushi and sashimi from a built-in sushi bar — first guests call the sashimi fresh and the presentation beautiful, and the crispy hand rolls keep coming up.</p><p><a href="/sushi-sashimi">Sushi &amp; sashimi →</a></p></div><div class="chip gold"><h3>The charcoal grill</h3><p>Charcoal-grilled yakitori is the specialty per the restaurant&rsquo;s own profile. Small plates and fusion sit beside it: takoyaki, squid ink pasta, tartare.</p><p><a href="/yakitori-small-plates">Grill &amp; small plates →</a></p></div><div class="chip"><h3>The bar</h3><p>A curated selection of premium sake, Japanese beers and handcrafted cocktails poured all evening — cocktails are already among what guests talk about.</p><p><a href="/sake-bar">Sake &amp; cocktails →</a></p></div></div><div class="openstrip"><div><h3>Prices and the full menu</h3><p>The full menu hadn&rsquo;t been posted online during the first weeks — the printed menu and today&rsquo;s plates are the counter&rsquo;s ground truth. Call ahead and the team will tell you what&rsquo;s grilling.</p></div><a class="btn ghost" href="tel:{TEL_HREF}">Call {TEL_DISPLAY}</a></div><p class="qsrc">specialties per the restaurant&rsquo;s OpenTable profile; dishes per triblive&rsquo;s opening coverage; takoyaki from a local food creator&rsquo;s visit post; drinks per triblive and Patch coverage; no prices shown because none are published online</p></div></section>
<section class="block"><div class="wrap"><span class="label">Asked about the food</span><h2>What first guests order</h2><div class="faqs"><details open><summary>What does the restaurant specialize in?</summary><p>Charcoal-grilled yakitori, creative Japanese small plates and thoughtfully crafted sushi — that&rsquo;s the description the restaurant publishes on its own OpenTable profile.</p></details><details><summary>Any dishes guests name?</summary><p>Sashimi, crispy hand rolls, yakitori, takoyaki, udon and omakase show up in early Google reviews and visit posts; triblive&rsquo;s coverage singles out squid ink pasta and tartare among the fusion plates.</p></details><details><summary>Is there a drink list?</summary><p>Sake, Japanese beers and handcrafted cocktails — the Tokyo Mule has already drawn a rave review.</p></details></div><div class="ratingband"><div class="ratingline">{STAR}<strong>4.7 out of 5</strong><span>· 25 Google reviews and counting</span></div><a class="btn ghost" href="{OT}" rel="noopener">Book on OpenTable</a></div></div></section>
<section class="callband"><div class="wrap"><div><h2>Come hungry. Stay for the second round.</h2><p>Bring a table that likes sharing — that&rsquo;s the whole point of an izakaya.</p></div><div class="ctas" style="margin:0"><a class="btn" href="{OT}" rel="noopener">Book on OpenTable</a><a class="btn ghost" href="/visit">Hours &amp; directions</a></div></div></section>
''',
    ld=[
        service("menu", "The menu style at SOKOYA",
                "Sushi and sashimi, charcoal-grilled yakitori, takoyaki and fusion small plates such as squid ink pasta and tartare, served with sake, Japanese beers and handcrafted cocktails at 135 S Highland Ave, Pittsburgh PA.",
                "/menu"),
        web_page("/menu", "Menu &amp; Kitchen — SOKOYA, Pittsburgh PA",
                 "What SOKOYA's kitchen is known for: sushi bar, charcoal yakitori, small plates and fusion dishes, sake and cocktails."),
        breadcrumb("/menu", [("Home", "/"), ("Menu", "/menu")]),
    ],
)

pages["/sushi-sashimi"] = dict(
    title="Sushi &amp; Sashimi — SOKOYA, Pittsburgh PA",
    desc="Sushi and sashimi at SOKOYA in East Liberty, Pittsburgh — a built-in sushi bar with fresh sashimi, beautiful presentation and crispy hand rolls; early guests also call out omakase. Book on OpenTable.",
    og=True,
    body=f'''<section class="minihero"><div class="wrap"><div><span class="label">At the counter · East Liberty</span><h1>The <em>sushi bar</em></h1><p class="sub">SOKOYA&rsquo;s renovation added a proper sushi bar to the old Patron space — the anchor of the whole room, and the part of the menu early guests praise most.</p></div></div></section>
<section class="block"><div class="wrap"><span class="label">What guests name</span><h2>Sashimi, hand rolls, omakase</h2><div class="strip"><div class="chip verm"><h3>Sashimi</h3><p>&ldquo;The sashimi was fresh and delicious, and everything was presented so nicely&rdquo; — the consistent note in first-week Google reviews.</p></div><div class="chip gold"><h3>Hand rolls</h3><p>&ldquo;We also loved the crispy hand rolls&rdquo; — a name guests repeat when they tell friends where to eat.</p></div><div class="chip"><h3>Omakase</h3><p>Early reviewers mention omakase — the chef&rsquo;s-choice course — alongside the à la carte sushi and sashimi.</p></div></div><div class="openstrip"><div><h3>Is it worth the sushi trip?</h3><p>Pittsburgh has no shortage of sushi spots — within a few hundred feet on Highland alone, locals count three. SOKOYA&rsquo;s angle is the izakaya around it: the sushi bar as one move in a bigger, shareable night.</p></div><a class="btn ghost" href="/menu">See the whole kitchen</a></div><p class="qsrc">sushi bar added in the renovation per triblive; paperwork referenced a sushi bar as early as February per pennsylvasia; quotes from Google guest reviews, November 2026; omakase per the same reviews&rsquo; mentioned topics; sushi-spot density from r/pittsburgh discussion</p></div></section>
<section class="quotband"><div class="wrap"><blockquote>&ldquo;The sushi was incredibly fresh and beautifully presented.&rdquo;<span class="qsrc">— a Google guest review, November 2026</span></blockquote></div></section>
<section class="callband"><div class="wrap"><div><h2>A seat at the bar is the seat.</h2><p>Watch the knives work. Reserve ahead — the counter fills.</p></div><div class="ctas" style="margin:0"><a class="btn" href="{OT}" rel="noopener">Book on OpenTable</a><a class="btn ghost" href="tel:{TEL_HREF}">Call {TEL_DISPLAY}</a></div></div></section>
''',
    ld=[
        service("sushi", "Sushi &amp; sashimi at SOKOYA",
                "Fresh sashimi, crispy hand rolls and omakase from a built-in sushi bar at SOKOYA, a modern Japanese izakaya at 135 S Highland Ave, Pittsburgh PA.",
                "/sushi-sashimi"),
        web_page("/sushi-sashimi", "Sushi &amp; Sashimi — SOKOYA, Pittsburgh PA",
                 "Sushi and sashimi at SOKOYA, Pittsburgh — built-in sushi bar; guests call out sashimi, crispy hand rolls and omakase."),
        breadcrumb("/sushi-sashimi", [("Home", "/"), ("Menu", "/menu"), ("Sushi & Sashimi", "/sushi-sashimi")]),
    ],
)

pages["/yakitori-small-plates"] = dict(
    title="Charcoal Yakitori &amp; Small Plates — SOKOYA, Pittsburgh PA",
    desc="Charcoal-grilled yakitori, takoyaki, udon and fusion small plates like squid ink pasta and tartare at SOKOYA, the izakaya at 135 S Highland Ave, East Liberty Pittsburgh. Book on OpenTable.",
    og=True,
    body=f'''<section class="minihero"><div class="wrap"><div><span class="label">Over charcoal · East Liberty</span><h1>The grill and <em>the plates</em></h1><p class="sub">Yakitori — skewers over charcoal — is the specialty SOKOYA publishes on its own profile. Around it sits the izakaya&rsquo;s engine: small plates made for a table that orders everything.</p></div></div></section>
<section class="block"><div class="wrap"><span class="label">Named on the menu</span><h2>Yakitori, takoyaki, and plates that wander</h2><div class="strip"><div class="chip gold"><h3>Charcoal yakitori</h3><p>Skewers off the charcoal grill anchor the kitchen — the one thing the restaurant&rsquo;s own listing says it specializes in, and a top-mentioned topic in first-week Google reviews.</p></div><div class="chip verm"><h3>Takoyaki &amp; udon</h3><p>Takoyaki gets singled out in a local food creator&rsquo;s pre-opening visit, and udon shows up among guests&rsquo; mentioned topics.</p></div><div class="chip"><h3>Fusion plates</h3><p>Where the menu wanders happily beyond classics: squid ink pasta and tartare, called out in triblive&rsquo;s opening coverage.</p></div></div><div class="openstrip"><div><h3>Order like an izakaya regular</h3><p>Two or three plates per person, one round of everything, and see what the grill sends. The full menu and prices are at the table — it hasn&rsquo;t been posted online.</p></div><a class="btn ghost" href="tel:{TEL_HREF}">Call {TEL_DISPLAY}</a></div><p class="qsrc">yakitori specialty per the restaurant&rsquo;s OpenTable profile; squid ink pasta and tartare per triblive&rsquo;s opening coverage, November 2026; takoyaki per a local food creator&rsquo;s visit post; udon per Google review topics; menu-not-posted per Patch coverage</p></div></section>
<section class="quotband"><div class="wrap"><blockquote>&ldquo;The yakitori was delicious&hellip; so refreshing&rdquo; — the takoyaki and charcoal plates keep early guests talking.<span class="qsrc">— Google guest reviews, November 2026</span></blockquote></div></section>
<section class="callband"><div class="wrap"><div><h2>Fire, plates, second round.</h2><p>The grill is the show. Come early enough to watch it work.</p></div><div class="ctas" style="margin:0"><a class="btn" href="{OT}" rel="noopener">Book on OpenTable</a><a class="btn ghost" href="/sake-bar">Then the sake bar</a></div></div></section>
''',
    ld=[
        service("yakitori", "Charcoal yakitori &amp; small plates at SOKOYA",
                "Charcoal-grilled yakitori, takoyaki, udon and fusion small plates such as squid ink pasta and tartare at SOKOYA, 135 S Highland Ave, Pittsburgh PA.",
                "/yakitori-small-plates"),
        web_page("/yakitori-small-plates", "Charcoal Yakitori &amp; Small Plates — SOKOYA, Pittsburgh PA",
                 "Yakitori over charcoal plus takoyaki, udon and fusion plates at SOKOYA, Pittsburgh izakaya."),
        breadcrumb("/yakitori-small-plates", [("Home", "/"), ("Menu", "/menu"), ("Yakitori & Small Plates", "/yakitori-small-plates")]),
    ],
)

pages["/sake-bar"] = dict(
    title="Sake Bar &amp; Japanese Drinks — SOKOYA, Pittsburgh PA",
    desc="Premium sake, Japanese beers and handcrafted cocktails at SOKOYA's izakaya bar in East Liberty, Pittsburgh — the Tokyo Mule already has fans among first guests. Book on OpenTable.",
    og=True,
    body=f'''<section class="minihero"><div class="wrap"><div><span class="label">After the first plate · East Liberty</span><h1>Sake, beer, <em>cocktails</em></h1><p class="sub">An izakaya lives or dies on its bar. SOKOYA&rsquo;s pours a curated sake selection, Japanese beers and handcrafted cocktails all evening.</p></div></div></section>
<section class="block"><div class="wrap"><span class="label">On the bar</span><h2>Three ways to drink the night</h2><div class="strip"><div class="chip verm"><h3>Premium sake</h3><p>A curated selection of premium sake is part of what the restaurant says it offers — poured the izakaya way, alongside each round of plates.</p></div><div class="chip gold"><h3>Japanese beers</h3><p>Japanese beers, called out in both opening stories — the cold, reliable partner for charcoal and fried plates.</p></div><div class="chip"><h3>Handcrafted cocktails</h3><p>Cocktails are among the first things guests mention; the Tokyo Mule already has a five-star fan club.</p></div></div><p class="qsrc">sake, beers and cocktails per triblive and Patch coverage plus the restaurant&rsquo;s OpenTable profile; cocktails among mentioned topics in Google reviews, November 2026</p></div></section>
<section class="quotband"><div class="wrap"><blockquote>&ldquo;The Tokyo Mule cocktail was amazing — so refreshing!&rdquo;<span class="qsrc">— a Google guest review, November 2026</span></blockquote></div></section>
<section class="callband"><div class="wrap"><div><h2>Stay for one more round.</h2><p>That&rsquo;s the izakaya contract: plates keep coming, the bar keeps up.</p></div><div class="ctas" style="margin:0"><a class="btn" href="{OT}" rel="noopener">Book on OpenTable</a><a class="btn ghost" href="/contact">Ask about the bar</a></div></div></section>
''',
    ld=[
        service("bar", "Sake &amp; Japanese drinks at SOKOYA",
                "A curated premium sake selection, Japanese beers and handcrafted cocktails — including the Tokyo Mule — at the izakaya bar of SOKOYA, 135 S Highland Ave, Pittsburgh PA.",
                "/sake-bar"),
        web_page("/sake-bar", "Sake Bar &amp; Japanese Drinks — SOKOYA, Pittsburgh PA",
                 "Sake, Japanese beers and handcrafted cocktails at SOKOYA, the East Liberty Pittsburgh izakaya."),
        breadcrumb("/sake-bar", [("Home", "/"), ("Menu", "/menu"), ("Sake Bar", "/sake-bar")]),
    ],
)

pages["/story"] = dict(
    title="The Room &amp; the Story — SOKOYA, East Liberty Pittsburgh PA",
    desc="SOKOYA's story: the former Patron Mexican Grill space at 135 S Highland Ave, East Liberty, renovated with a sushi bar, wooden tables and new lighting; reservations opened Nov 12, 2026 and it soft-opened Nov 16, 2026.",
    og=True,
    body=f'''<section class="minihero"><div class="wrap"><div><span class="label">135 S Highland Ave · since November 2026</span><h1>The old Patron space, <em>rebuilt</em></h1><p class="sub">Patron Mexican Grill held this corner until November 2025. A year later the room is a Japanese izakaya — same bones, entirely new night.</p></div></div></section>
<section class="block"><div class="wrap"><span class="label">How it came to be</span><h2>From paperwork to open door</h2><p class="lede">Pittsburgh&rsquo;s food press tracked SOKOYA from the start: coverage in February noted the space&rsquo;s paperwork referenced a sushi bar; autumn stories watched the build-out; on November 12 reservations opened on OpenTable, and the izakaya soft-opened Monday, November 16, 2026.</p><div class="strip"><div class="chip verm"><h3>The renovation</h3><p>Triblive&rsquo;s opening story describes what the rebuild added: a sushi bar, wooden tables and new lighting where Patron&rsquo;s dining room used to be.</p></div><div class="chip gold"><h3>The atmosphere</h3><p>Natural wood and ambient lighting, per Patch — first guests call the room stunning, cozy and date-night ready in their Google reviews.</p></div><div class="chip"><h3>The concept</h3><p>A modern Japanese izakaya: casual, shareable, charcoal-fired — traditional Japanese flavors with contemporary culinary creativity, per the restaurant&rsquo;s own profile.</p></div></div><div class="openstrip"><div><h3>Brand new — and already reviewed</h3><p>Days after opening, the Google listing stands at 4.7 stars from 25 reviews. It&rsquo;s the rare new opening where the hype and the plate seem to agree so far.</p></div><a class="btn ghost" href="{OT}" rel="noopener">Book before it fills</a></div><p class="qsrc">February paperwork, build-out and Nov 16 soft opening per pennsylvasia; renovation details and Nov 12 reservations per triblive; atmosphere per Patch; reviews from the Google listing, November 21, 2026</p></div></section>
<section class="block"><div class="wrap"><span class="label">Find it</span><h2>In the heart of East Liberty</h2><div class="mapgrid"><div><p class="lede">135 S Highland Ave, Pittsburgh, PA 15206 — South Highland Avenue in East Liberty, the building everyone in the neighborhood knew as Patron. Directions, hours and the reservation link live on the <a href="/visit">visit page</a>.</p><div class="ctas" style="margin-top:22px"><a class="btn" href="/visit">Hours &amp; directions</a><a class="btn ghost" href="/contact">Send a note</a></div></div><div><div class="mapcell">{MAP_EMBED}</div><p class="mapnote"><a href="{MAP_LINK}" rel="noopener">Open in Google Maps</a> · {TEL_DISPLAY}.</p></div></div></div></section>
''',
    ld=[
        web_page("/story", "The Room &amp; the Story — SOKOYA, East Liberty Pittsburgh PA",
                 "How SOKOYA rebuilt the former Patron space in East Liberty — sushi bar, wooden tables, new lighting — and soft-opened November 16, 2026."),
        breadcrumb("/story", [("Home", "/"), ("Story", "/story")]),
    ],
)

pages["/visit"] = dict(
    title="Visit — Hours &amp; Directions, SOKOYA, Pittsburgh PA",
    desc="SOKOYA hours: Mon–Wed 4–10 pm, Sat 11 am–10:30 pm, Sun 11 am–9 pm; call to confirm Thu–Fri. 135 S Highland Ave, Pittsburgh PA 15206, East Liberty. Book on OpenTable or call (412) 404-2020.",
    og=True,
    body=f'''<section class="minihero"><div class="wrap"><div><span class="label">Hours · address · answers</span><h1>Open for dinner, <em>late on weekends</em></h1><p class="sub">Evenings most of the week in the early days, brunch-to-late Saturdays and Sundays — and closed for Thanksgiving.</p></div></div></section>
<section class="block"><div class="wrap"><span class="label">Hours</span><h2>When the lantern is lit</h2><div class="hourgrid"><div class="hourscard"><h3>Per the Google listing</h3><table><tbody><tr><th scope="row">Monday</th><td>4:00 pm – 10:00 pm</td></tr><tr><th scope="row">Tuesday</th><td>4:00 pm – 10:00 pm</td></tr><tr><th scope="row">Wednesday</th><td>4:00 pm – 10:00 pm</td></tr><tr><th scope="row">Thursday</th><td><a href="tel:{TEL_HREF}">Call to confirm</a></td></tr><tr><th scope="row">Friday</th><td><a href="tel:{TEL_HREF}">Call to confirm</a></td></tr><tr><th scope="row">Saturday</th><td>11:00 am – 10:30 pm</td></tr><tr><th scope="row">Sunday</th><td>11:00 am – 9:00 pm</td></tr></tbody></table></div><div class="infocard"><h3>Holiday note (week of Nov 23)</h3><p>The listing shows Thanksgiving (Nov 26) closed, and Black Friday 4:00–10:30 pm. Thursday and Friday regular hours sit behind those holiday entries this week — a quick call is the sure answer.</p><p><a href="tel:{TEL_HREF}">Call {TEL_DISPLAY} →</a></p></div></div><p class="qsrc">hours read from the restaurant&rsquo;s Google Business listing on November 21, 2026; holiday entries from the same listing; hours can change as the opening weeks settle — the listing carries the latest</p></div></section>
<section class="block"><div class="wrap"><span class="label">Getting here</span><h2>135 S Highland Ave</h2><div class="mapgrid"><div><p class="lede">Pittsburgh, PA 15206 — South Highland Avenue in East Liberty, the former Patron building. Phone: <a href="tel:{TEL_HREF}">{TEL_DISPLAY}</a>. The restaurant lists $$ on its Facebook page.</p><div class="ctas" style="margin-top:22px"><a class="btn" href="{MAP_LINK}" rel="noopener">Get directions</a><a class="btn ghost" href="{OT}" rel="noopener">Book on OpenTable</a></div></div><div><div class="mapcell">{MAP_EMBED}</div><p class="mapnote"><a href="{MAP_LINK}" rel="noopener">Open in Google Maps</a> · 4.7 on Google from 25 reviews.</p></div></div></div></section>
<section class="block"><div class="wrap"><span class="label">Asked and answered</span><h2>Before you come</h2><div class="faqs"><details open><summary>What are the hours?</summary><p>Monday–Wednesday 4:00–10:00 pm, Saturday 11:00 am–10:30 pm, Sunday 11:00 am–9:00 pm. For Thursday and Friday, call — the listing currently shows holiday entries for those days.</p></details><details><summary>How do I get a table?</summary><p>OpenTable — reservations have been open since November 12. You can also call (412) 404-2020.</p></details><details><summary>Is it really open?</summary><p>Yes — it soft-opened Monday, November 16, 2026, and first-week Google reviews (4.7 stars from 25) say yes with enthusiasm.</p></details><details><summary>Where exactly is it?</summary><p>135 S Highland Ave, Pittsburgh, PA 15206 — East Liberty, in the former Patron Mexican Grill building.</p></details><details><summary>Can I email?</summary><p>Yes: {MAIL}, the inbox published on the restaurant&rsquo;s Facebook page — or use the <a href="/contact">contact form</a>.</p></details></div></div></section>
''',
    ld=[
        web_page("/visit", "Visit — Hours &amp; Directions, SOKOYA, Pittsburgh PA",
                 "Hours, address 135 S Highland Ave Pittsburgh PA 15206, map, phone and FAQ for SOKOYA, the East Liberty izakaya."),
        {"@type": "FAQPage", "mainEntity": [
            {"@type": "Question", "name": "What are the hours?",
             "acceptedAnswer": {"@type": "Answer", "text": "Monday–Wednesday 4:00–10:00 pm, Saturday 11:00 am–10:30 pm, Sunday 11:00 am–9:00 pm, per the Google listing. For Thursday and Friday, call (412) 404-2020 — the listing currently shows holiday entries for those days."}},
            {"@type": "Question", "name": "How do I get a table?",
             "acceptedAnswer": {"@type": "Answer", "text": "OpenTable — reservations have been open since November 12, 2026. You can also call (412) 404-2020."}},
            {"@type": "Question", "name": "Is it really open?",
             "acceptedAnswer": {"@type": "Answer", "text": "Yes — SOKOYA soft-opened Monday, November 16, 2026; its Google listing stands at 4.7 stars from 25 first-week reviews."}},
            {"@type": "Question", "name": "Where exactly is it?",
             "acceptedAnswer": {"@type": "Answer", "text": "135 S Highland Ave, Pittsburgh, PA 15206 — East Liberty, in the former Patron Mexican Grill building."}},
            {"@type": "Question", "name": "Can I email?",
             "acceptedAnswer": {"@type": "Answer", "text": "Yes: " + MAIL + " — the inbox published on the restaurant's Facebook page, or use the contact form."}}]},
        breadcrumb("/visit", [("Home", "/"), ("Visit", "/visit")]),
    ],
)

pages["/contact"] = dict(
    title="Contact — SOKOYA, Pittsburgh PA",
    desc="Contact SOKOYA in East Liberty, Pittsburgh — book on OpenTable, call (412) 404-2020, email sokoyapittsburgh@outlook.com, or send a note through the form. 135 S Highland Ave, Pittsburgh PA 15206.",
    og=True,
    body=f'''<section class="minihero"><div class="wrap"><div><span class="label">OpenTable, phone, email, or the form</span><h1>Reach the <em>restaurant</em></h1><p class="sub">Reservations, group questions, or just hello — every note lands in the restaurant&rsquo;s inbox.</p></div></div></section>
<section class="block"><div class="wrap"><div class="mapgrid"><div><form class="cform" method="post" action="/contact" accept-charset="utf-8"><h2>Leave a note</h2><div class="fields"><div class="field"><label for="f-name">Name</label><input id="f-name" name="name" required autocomplete="name"></div><div class="field"><label for="f-phone">Phone <span style="font-weight:400;text-transform:none;letter-spacing:0">(optional)</span></label><input id="f-phone" name="phone" type="tel" autocomplete="tel"></div><div class="field full"><label for="f-email">Email <span style="font-weight:400;text-transform:none;letter-spacing:0">(optional — so we can answer)</span></label><input id="f-email" name="email" type="email" autocomplete="email"></div><div class="field full"><label for="f-msg">Your message</label><textarea id="f-msg" name="message" required></textarea></div><button class="btn" type="submit">Send note</button></div><p class="fineprint">Every note is read and answered from the restaurant&rsquo;s inbox. No newsletter, no list — just a reply.</p></form></div><div><div class="infocards" style="margin-top:0"><div class="infocard"><h3>Book a table</h3><p>Reservations run on <a href="{OT}" rel="noopener">the restaurant&rsquo;s OpenTable page</a> — open since November 12, 2026.</p></div><div class="infocard"><h3>Call</h3><p><a href="tel:{TEL_HREF}">{TEL_DISPLAY}</a> — the phone published on the restaurant&rsquo;s Google listing.</p></div><div class="infocard"><h3>Email</h3><p><a href="mailto:{MAIL}">{MAIL}</a> — the inbox published on the restaurant&rsquo;s Facebook page.</p></div><div class="infocard"><h3>The restaurant</h3><p>135 S Highland Ave, Pittsburgh, PA 15206 — East Liberty. <a href="{MAP_LINK}" rel="noopener">Open in Google Maps →</a></p></div></div></div></div></div></section>
''',
    ld=[
        web_page("/contact", "Contact — SOKOYA, Pittsburgh PA",
                 "Contact SOKOYA Pittsburgh — OpenTable reservations, phone (412) 404-2020, published email sokoyapittsburgh@outlook.com and a contact form."),
        breadcrumb("/contact", [("Home", "/"), ("Contact", "/contact")]),
    ],
)

pages["/privacy"] = dict(
    title="Privacy — SOKOYA, Pittsburgh PA",
    desc="SOKOYA's site sets no cookies and loads no trackers. Only what you send through the contact form is collected, used for one purpose: answering you.",
    og=True,
    body=f'''<section class="minihero"><div class="wrap"><div><span class="label">Plain terms</span><h1>Privacy</h1><p class="sub">This site sets no cookies and loads no advertising or tracking scripts. Nothing is counted with analytics.</p></div></div></section>
<section class="block"><div class="wrap"><p class="lede">The only information collected is what you choose to send through the contact form: your name, an optional phone number, an optional email address, and your message. It is used for one purpose — answering you — and kept only as long as needed to reply and to remember what you asked.</p><p>When you click through to OpenTable, Facebook, Instagram or Google Maps, those pages run under their own privacy policies.</p><p class="fineprint">effective November 21, 2026</p><p>Questions about privacy? Use the <a href="/contact">contact form</a>, or email <a href="mailto:{MAIL}">{MAIL}</a>.</p></div></section>
''',
    ld=[
        web_page("/privacy", "Privacy — SOKOYA, Pittsburgh PA",
                 "No cookies, no trackers. SOKOYA's site collects only what you send through its contact form, used to answer you."),
        breadcrumb("/privacy", [("Home", "/"), ("Privacy", "/privacy")]),
    ],
)

pages["/404"] = dict(
    title="Page not found — SOKOYA, Pittsburgh PA",
    desc="That page isn't here. Back to SOKOYA home, hours and directions, the menu story, or book a table on OpenTable — izakaya in East Liberty, Pittsburgh.",
    og=False,
    body=f'''<section class="block util"><div class="wrap"><span class="label">A small vanish</span><h1>That page went <em>off the menu</em></h1><p class="lede">The page you were after isn&rsquo;t here — but the hours, the reservation link and the contact form are all still one tap away.</p><div class="ctas" style="margin-top:24px"><a class="btn" href="/">Back to home</a><a class="btn ghost" href="/visit">Hours &amp; map</a><a class="btn ghost" href="/contact">Contact</a></div></div></section>
''',
    ld=[],
)

pages["/thanks"] = dict(
    title="Thanks — SOKOYA, Pittsburgh PA",
    desc="Your note reached SOKOYA. The team reads every message — reservations run on OpenTable and updates land on Instagram and Facebook.",
    og=False,
    body=f'''<section class="block util"><div class="wrap"><span class="label">Received</span><h1>Your note is <em>on its way to the kitchen</em></h1><p class="lede">It lands in the restaurant&rsquo;s inbox and gets read — no autoresponder maze. Need a table right now? Reservations are open on OpenTable.</p><div class="ctas" style="margin-top:24px"><a class="btn" href="{OT}" rel="noopener">Book on OpenTable</a><a class="btn ghost" href="/contact">Send another note</a><a class="btn ghost" href="tel:{TEL_HREF}">Call {TEL_DISPLAY}</a></div></div></section>
''',
    ld=[],
)

# ---------------- write ----------------
os.makedirs("public", exist_ok=True)
for path, pg in pages.items():
    fname = "index.html" if path == "/" else path[1:] + ".html"
    doc = head(path, pg["title"], pg["desc"], pg["og"]) + HEADER + pg["body"] + FOOTER
    doc += ld(pg["ld"]) if pg["ld"] else "</body>\n</html>\n"
    open(os.path.join("public", fname), "w", encoding="utf-8").write(doc)
    print("wrote", fname, len(doc), "bytes")

core = [p for p in pages if p not in ("/404", "/thanks")]
sm = '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'
for p in core:
    sm += f'<url><loc>{ORIGIN}{p if p != "/" else "/"}</loc><lastmod>2026-11-21</lastmod></url>\n'
sm += "</urlset>\n"
open("public/sitemap.xml", "w").write(sm)
open("public/robots.txt", "w").write(f"User-agent: *\nDisallow: /thanks\nDisallow: /404\n\nSitemap: {ORIGIN}/sitemap.xml\n")
print("sitemap pages:", len(core))
