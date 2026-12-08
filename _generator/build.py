#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Generator for The Keeler Property demo (RGWebD). python3 build.py -> ./site"""
import os, shutil, json, re, html, datetime
from b5 import *
import cairosvg
from PIL import Image
if os.path.isdir(OUT): shutil.rmtree(OUT)
os.makedirs(OUT+"/img")
for f in os.listdir(f"{HERE}/site_img"):
    if f!="dims.json": shutil.copy(f"{HERE}/site_img/{f}",f"{OUT}/img/{f}")
shutil.copy(f"{HERE}/src/styles.css",OUT); shutil.copy(f"{HERE}/src/script.js",OUT)
# favicon
fav=MONO.replace('stroke="currentColor"','stroke="#FBF3E6"').replace('fill="currentColor"','fill="#FBF3E6"').replace('<svg viewBox="0 0 64 64" aria-hidden="true"','<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 64 64"',1)
fav=fav.replace('<path d="M5 27','<rect width="64" height="64" rx="12" fill="#8C2D25" stroke="none"/><path d="M5 27',1)
open(f"{OUT}/img/favicon.svg","w").write(fav)
for s,n in [(32,"favicon-32.png"),(180,"apple-touch-icon.png"),(512,"icon-512.png")]:
    cairosvg.svg2png(bytestring=fav.encode(),write_to=f"{OUT}/img/{n}",output_width=s,output_height=s)
Image.open(f"{OUT}/img/icon-512.png").save(f"{OUT}/favicon.ico",sizes=[(16,16),(32,32),(48,48)])
for fn,h in PAGES_OUT.items(): open(f"{OUT}/{fn}","w").write(h)
# 404 with absolute paths
nf_main=f'''<section class="nf"><div><svg viewBox="0 0 360 160" fill="none" stroke="currentColor" stroke-width="2" aria-hidden="true"><path d="M10 150h340"/><path d="M60 150V70l120-50 120 50v80"/><path d="M100 150V86l80-32 80 32v64" stroke-dasharray="5 6"/><path d="M40 78 180 18l140 60"/><circle cx="92" cy="104" r="4" fill="#F2C46A" stroke="none"/><circle cx="268" cy="104" r="4" fill="#F2C46A" stroke="none"/></svg>
<p class="eyebrow" style="justify-content:center;display:flex;width:max-content;margin:0 auto 14px">404 · Wrong turn</p><h1>This path doesn’t lead <span class="script">to the bridge</span></h1><p class="lede" style="margin:0 auto 28px">The page you were looking for has wandered off into the pines. Let’s get you back to the property.</p>
<div class="ctas" style="justify-content:center"><a class="btn" href="index.html">Back to the bridge</a><a class="btn btn--ghost" href="visit.html#inquire">Book a Tour</a></div></div></section>'''
nf=head("404.html","Page not found | The Keeler Property","This page doesn’t lead to the bridge.")+nav("404.html")+f'<main id="main">{nf_main}</main>'+footer()+'<script src="script.js" defer></script></body></html>'
nf=nf.replace('<link rel="canonical" href="https://rgwebd.github.io/keelerproperty-demo/404.html">','<meta name="robots" content="noindex">')
R="/keelerproperty-demo/"
nf=re.sub(r'(href|src)="(?!https?:|mailto:|tel:|#|/)([^"]+)"',lambda m:f'{m.group(1)}="{R}{m.group(2)}"',nf)
open(f"{OUT}/404.html","w").write(nf)
today=datetime.date.today().isoformat()
open(f"{OUT}/sitemap.xml","w").write('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'+"".join(f"<url><loc>{BASE}{'' if f=='index.html' else f}</loc><lastmod>{today}</lastmod></url>\n" for f,_ in PAGES)+"</urlset>\n")
open(f"{OUT}/robots.txt","w").write(f"User-agent: *\nAllow: /\nSitemap: {BASE}sitemap.xml\n")
faqtxt="\n".join(f"- {html.unescape(q)} {html.unescape(a)}" for g,qs in FAQ for q,a in qs)
open(f"{OUT}/llms.txt","w").write(f"""# The Keeler Property

> A 40-acre private country estate and wedding/event venue in Jacksonville, Florida, with a covered bridge for ceremonies, a 9,500 sq ft lakeside red barn for receptions of up to 300 guests, a lake with a dock and a bridal suite.

- Address: {ADDR}
- Phone: {PHONE}
- Email: {EMAIL}
- Tours: by appointment
- Google rating: {RATING} ({RCOUNT} reviews)
- Location: about 30 minutes from downtown Jacksonville; easy access from I-10 and I-295; hotels within 15 minutes.

## Pricing (subject to change; confirm with the venue)
- Venue rental: $3,500–$5,000 per event (varies by day of week and guest count). Includes the covered bridge for the ceremony, the red barn for the reception, the bridal suite, a parking attendant and a one-hour rehearsal.
- Furniture package: $1,000–$3,000 per event (varies by guest count). Wooden ceremony benches, wooden tables and chairs.
- Day-of coordination: $650 (optional).
- Payment: one-third to reserve; balance due 30 days before the event.

## Events hosted
{", ".join(EVENTS)}.

## Pages
""" + "".join(f"- [{t}]({BASE}{'' if f=='index.html' else f})\n" for f,t in PAGES) + f"\n## FAQ\n{faqtxt}\n\n## Profiles\n- Google: {GMAPS}\n- Facebook: {FB}\n- WeddingWire: {WW}\n- The Knot: {KNOT}\n- Here Comes The Guide: {HCTG}\n")
open(f"{OUT}/.nojekyll","w").write("")
# static checks
bad=[]
for fn in os.listdir(OUT):
    if not fn.endswith(".html"): continue
    t=open(f"{OUT}/{fn}").read()
    body=re.sub(r'<script type="application/ld\+json">.*?</script>','',t,flags=re.S)
    vis=re.sub(r'<[^>]+>',' ',body)
    for pat in [r'per their',r'from their site',r'their website',r'according to',r'please confirm current pricing',r'thekeelerproperty\.com',r'\{[A-Z_]+\}',r'only covered bridge',r'574-4040',r'expert']+([l.strip() for l in open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'bans.local')) if l.strip()] if os.path.exists(os.path.join(os.path.dirname(os.path.abspath(__file__)),'bans.local')) else []):
        if re.search(pat,vis,re.I): bad.append((fn,pat))
    ids=re.findall(r'\sid="([^"]+)"',t); d=[i for i in set(ids) if ids.count(i)>1]
    if d: bad.append((fn,"dup ids "+",".join(d)))
    for m in re.findall(r'(?:href|src)="([^"#?]+)',t):
        if m.startswith(("http","mailto","tel","data:","/")): continue
        if not os.path.exists(f"{OUT}/{m}"): bad.append((fn,"missing "+m))
print("pages:",sorted(f for f in os.listdir(OUT) if f.endswith('.html')))
print("STATIC ISSUES:",bad or "none")
