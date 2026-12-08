# -*- coding: utf-8 -*-
import os, sys, json, shutil, re, html
from urllib.parse import quote
from kdata import *
HERE=os.path.dirname(os.path.abspath(__file__))
OUT=os.path.join(HERE,"site"); BASE="https://rgwebd.github.io/keelerproperty-demo/"
D=json.load(open(f"{HERE}/site_img/dims.json"))
def alt(n): return D[n]["alt"]
def img(n,a=None,sizes="(max-width:800px) 92vw, 50vw",lazy=True,cls="",pos=None,high=False):
    d=D[n]; a=alt(n) if a is None else a
    ss=f' srcset="img/{n}-sm.webp 800w, img/{n}.webp {d["w"]}w" sizes="{sizes}"' if d["sm"] else ""
    st=f' style="object-position:{pos}"' if pos else ""
    ld=' loading="lazy" decoding="async"' if lazy else (' fetchpriority="high"' if high else "")
    c=f' class="{cls}"' if cls else ""
    return f'<img src="img/{n}.webp"{ss} width="{d["w"]}" height="{d["h"]}" alt="{html.escape(a,quote=True)}"{ld}{st}{c}>'
def stars(r,cls="stars"): return f'<span class="{cls}" role="img" aria-label="{r} out of 5 stars"><i style="width:{r/5*100:.0f}%"></i></span>'
MONO='''<svg viewBox="0 0 64 64" aria-hidden="true" fill="none" stroke="currentColor" stroke-linecap="round" stroke-linejoin="round"><path d="M5 27 32 7l27 20" stroke-width="2.4"/><path d="M10 24v33M54 24v33M7 57h50" stroke-width="1.6"/><path d="M19 57V36l13-9 13 9v21" stroke-width="1.3"/><path d="M14 30v27M50 30v27" stroke-width=".8" opacity=".6"/><path transform="translate(19.50 54.87) scale(0.0096 -0.0096)" d="M199 -2Q105 -2 52.5 37.5Q0 77 0 132Q0 178 31.0 196.5Q62 215 93 215Q109 215 126.0 205.0Q143 195 143 170Q143 151 126.0 136.0Q109 121 86 121Q73 121 61.0 122.5Q49 124 39 130V124Q39 81 82.0 52.5Q125 24 198 24Q274 24 371.0 73.0Q468 122 590.5 239.0Q713 356 863 560Q946 673 1090.0 816.0Q1234 959 1403 1115Q1309 1052 1226.0 1017.5Q1143 983 1063 983Q1019 983 991.0 1003.5Q963 1024 963 1064Q963 1160 1112 1267Q1159 1300 1159 1321Q1159 1354 1129.5 1368.5Q1100 1383 1050 1383Q956 1383 874.5 1344.0Q793 1305 729.5 1243.5Q666 1182 625.5 1114.0Q585 1046 572 988Q564 962 558 962Q547 962 547 980Q547 990 549 996Q560 1039 596.5 1108.0Q633 1177 695.0 1246.5Q757 1316 847.5 1363.5Q938 1411 1057 1411Q1126 1411 1171.0 1382.5Q1216 1354 1216 1311Q1216 1260 1182.0 1204.5Q1148 1149 1068 1099Q1040 1081 1024.0 1070.5Q1008 1060 1008 1043Q1008 1030 1023.5 1020.5Q1039 1011 1063 1011Q1173 1011 1294.0 1075.5Q1415 1140 1551 1255Q1648 1333 1709.0 1374.0Q1770 1415 1804.0 1430.5Q1838 1446 1853 1446Q1867 1446 1867 1438Q1867 1429 1857 1426Q1825 1417 1769.0 1382.0Q1713 1347 1625.0 1264.5Q1537 1182 1409.5 1034.0Q1282 886 1107 651Q848 307 611.0 152.5Q374 -2 199 -2ZM1217 -14Q1081 -14 1081 90Q1081 132 1103.5 190.5Q1126 249 1190.0 334.0Q1254 419 1377 540Q1415 577 1431.0 619.5Q1447 662 1447 685Q1447 695 1444 704Q1384 685 1331 684Q1282 682 1251.5 699.0Q1221 716 1221 735Q1221 752 1247.0 766.5Q1273 781 1323 782Q1364 783 1399.0 773.5Q1434 764 1457 741Q1517 771 1582.5 831.0Q1648 891 1730 983Q1866 1132 2000.5 1226.5Q2135 1321 2249.5 1366.5Q2364 1412 2438 1412Q2535 1412 2576.0 1374.5Q2617 1337 2607 1281Q2599 1235 2569.5 1208.0Q2540 1181 2509 1181Q2479 1181 2467.0 1199.5Q2455 1218 2459 1239Q2462 1259 2482.0 1275.5Q2502 1292 2527 1292Q2555 1292 2571 1277L2575 1295Q2581 1321 2552.0 1355.0Q2523 1389 2438 1389Q2394 1389 2341.5 1364.5Q2289 1340 2211.0 1278.0Q2133 1216 2011 1102Q1867 960 1733.0 859.5Q1599 759 1477 715Q1495 681 1495 638Q1495 582 1475.5 518.0Q1456 454 1398.5 374.5Q1341 295 1227 193Q1169 141 1151.5 113.0Q1134 85 1134 67Q1134 41 1154.5 27.5Q1175 14 1230 14Q1277 14 1342.0 47.5Q1407 81 1474.0 143.5Q1541 206 1596.0 294.0Q1651 382 1678 490Q1686 521 1692 521Q1704 521 1704 483Q1704 426 1673.0 359.0Q1642 292 1589.5 226.0Q1537 160 1473.0 106.0Q1409 52 1342.5 19.0Q1276 -14 1217 -14ZM1345 712Q1389 714 1428 729Q1410 746 1381.5 754.0Q1353 762 1325 760Q1303 759 1286.5 750.5Q1270 742 1270 736Q1270 727 1287.5 719.0Q1305 711 1345 712Z" fill="currentColor" stroke="none"/></svg>'''
def brand(): return f'<a class="brand" href="index.html" aria-label="The Keeler Property, home">{MONO}<span class="brand__t"><span class="brand__n">The Keeler Property</span><span class="brand__s">Covered bridge · Red barn</span></span></a>'
PAGES=[("index.html","Home"),("property.html","The Property"),("weddings.html","Weddings"),("pricing.html","Pricing"),("events.html","Events"),("gallery.html","Gallery"),("reviews.html","Reviews"),("faq.html","FAQ"),("visit.html","Plan a Visit")]
NAVP=[p for p in PAGES if p[0] not in ("index.html","visit.html")]
FLOUR='<svg class="flourish" viewBox="0 0 150 22" aria-hidden="true" fill="none" stroke="currentColor" stroke-width="1"><path d="M2 11h52M96 11h52"/><path d="M60 15 75 4l15 11" stroke-width="1.4"/><path d="M64 15v4h22v-4" /><circle cx="75" cy="12" r="1.6" fill="currentColor"/></svg>'
def nav(cur):
    lis="".join(f'<li><a href="{f}"{" aria-current=\"page\"" if f==cur else ""}>{t}</a></li>' for f,t in NAVP)
    ml="".join(f'<a class="ml" href="{f}"{" aria-current=\"page\"" if f==cur else ""}>{t}</a>' for f,t in PAGES)
    inner="" if cur=="index.html" else " is-inner"
    return f'''<div class="lights" aria-hidden="true"><svg viewBox="0 0 1440 26" preserveAspectRatio="none"></svg></div>
<header class="nav{inner}"><div class="nav__in">{brand()}
<nav aria-label="Main"><ul class="nav__links">{lis}</ul></nav>
<div class="nav__cta"><a class="nav__tel" href="{TEL}">{PHONE}</a><a class="btn btn--sm" href="visit.html#inquire">Book a Tour</a>
<button class="burger" aria-expanded="false" aria-controls="mmenu" aria-label="Menu"><span></span><span></span><span></span></button></div></div></header>
<div class="mmenu" id="mmenu" hidden>{ml}<div class="ctas"><a class="btn" href="visit.html#inquire">Book a Tour</a><a class="btn btn--ghost" href="{TEL}">Call {PHONE}</a></div></div>'''
def footer():
    ex="".join(f'<li><a href="{f}">{t}</a></li>' for f,t in PAGES)
    return f'''<footer class="foot"><div class="wrap"><div class="foot__g">
<div>{brand()}<p>A 40-acre private country estate with a covered bridge, a lakeside red barn and room for up to 300 guests, in a charming rural corner of Jacksonville, Florida.</p>
<ul><li><a href="{FB}" rel="noopener" target="_blank">Facebook</a></li><li><a href="{GMAPS}" rel="noopener" target="_blank">Google</a></li><li><a href="{WW}" rel="noopener" target="_blank">WeddingWire</a></li><li><a href="{KNOT}" rel="noopener" target="_blank">The Knot</a></li></ul></div>
<div><h3>Explore</h3><ul>{ex}</ul></div>
<div><h3>Visit</h3><p>{ADDR1}<br>{CITY}, {ST} {ZIP}</p><p>Tours by appointment</p><p><a href="{DIRS}" rel="noopener" target="_blank">Get directions</a></p></div>
<div><h3>Say hello</h3><p><a href="{TEL}">{PHONE}</a><br><a href="mailto:{EMAIL}">{EMAIL}</a></p><a class="btn btn--light btn--sm" href="visit.html#inquire">Book a Tour</a></div>
</div><div class="foot__b"><span>© 2026 The Keeler Property · {ADDR}</span><span class="foot__egg">Psst… type <kbd>I</kbd><kbd>D</kbd><kbd>O</kbd> anywhere.</span></div></div></footer>
<div class="mbar" aria-label="Quick actions"><a class="btn btn--ghost" href="{TEL}">Call</a><a class="btn" href="visit.html#inquire">Book a Tour</a></div>
<aside class="demo" role="note"><span>Design preview by <a href="https://www.rgwebd.com/" rel="noopener" target="_blank">RGWebD</a></span><button type="button" aria-label="Dismiss design preview note">×</button></aside>'''
def venue_ld(extra=None):
    d={"@context":"https://schema.org","@type":"EventVenue","@id":BASE+"#venue","name":NAME,"url":BASE,
       "description":"A 40-acre private country estate in Jacksonville, Florida, with a covered bridge for ceremonies and a 9,500 sq ft lakeside red barn for receptions of up to 300 guests.",
       "image":[BASE+"img/bridge-aisle.webp",BASE+"img/lake-redbarn.webp",BASE+"img/barn-draped.webp"],"telephone":"+1-904-535-7127","email":EMAIL,
       "address":{"@type":"PostalAddress","streetAddress":ADDR1,"addressLocality":CITY,"addressRegion":ST,"postalCode":ZIP,"addressCountry":"US"},
       "geo":{"@type":"GeoCoordinates","latitude":LAT,"longitude":LNG},"hasMap":GMAPS,"maximumAttendeeCapacity":300,"priceRange":"$$",
       "founder":{"@type":"Person","name":"Jennifer Keeler","jobTitle":"Owner"},
       "amenityFeature":[{"@type":"LocationFeatureSpecification","name":n,"value":True} for n in ["Covered bridge ceremony site","9,500 sq ft barn","Lake","Bridal suite","Parking","Wheelchair accessible","Restrooms"]],
       "aggregateRating":{"@type":"AggregateRating","ratingValue":RATING,"reviewCount":RCOUNT,"bestRating":5},
       "sameAs":[FB,GMAPS,WW,KNOT,HCTG]}
    if extra: d.update(extra)
    return d
def crumbs_ld(fn,title):
    it=[{"@type":"ListItem","position":1,"name":"Home","item":BASE}]
    if fn!="index.html": it.append({"@type":"ListItem","position":2,"name":title,"item":BASE+fn})
    return {"@context":"https://schema.org","@type":"BreadcrumbList","itemListElement":it}
FONTS="https://fonts.googleapis.com/css2?family=Cormorant+Garamond:ital,wght@0,400;0,500;0,600;1,400;1,500&amp;family=Jost:wght@300;400;500&amp;family=Pinyon+Script&amp;display=swap"
def head(fn,title,desc,og="og.jpg",lds=(),preload=None):
    url=BASE+("" if fn=="index.html" else fn)
    ldtxt="".join(f'<script type="application/ld+json">{json.dumps(x,ensure_ascii=False)}</script>\n' for x in lds)
    pl=f'<link rel="preload" as="image" href="img/{preload}.webp" imagesrcset="img/{preload}-sm.webp 800w, img/{preload}.webp {D[preload]["w"]}w" imagesizes="100vw">' if preload and D[preload]["sm"] else ""
    return f'''<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<meta name="robots" content="noindex, nofollow"><title>{title}</title><meta name="description" content="{desc}"><link rel="canonical" href="{url}">
<meta property="og:type" content="website"><meta property="og:site_name" content="{NAME}"><meta property="og:title" content="{title}"><meta property="og:description" content="{desc}"><meta property="og:url" content="{url}"><meta property="og:image" content="{BASE}img/{og}">
<meta name="twitter:card" content="summary_large_image"><meta name="twitter:title" content="{title}"><meta name="twitter:description" content="{desc}"><meta name="twitter:image" content="{BASE}img/{og}">
<meta name="theme-color" content="#8C2D25"><link rel="icon" href="img/favicon.svg" type="image/svg+xml"><link rel="icon" href="img/favicon-32.png" sizes="32x32"><link rel="apple-touch-icon" href="img/apple-touch-icon.png">
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin><link href="{FONTS}" rel="stylesheet">
<link rel="stylesheet" href="styles.css">{pl}
{ldtxt}</head><body><a class="skip" href="#main">Skip to content</a>'''
PAGES_OUT={}
def page(fn,title,desc,main,lds=(),og="og.jpg",preload=None,intro=""):
    t=dict(PAGES).get(fn,"")
    PAGES_OUT[fn]=head(fn,title,desc,og,list(lds)+[crumbs_ld(fn,t)],preload)+intro+nav(fn)+f'<main id="main">{main}</main>'+footer()+'<script src="script.js" defer></script></body></html>'
def sh(eyebrow,title,lede=None,center=False,h="h2",fl=False):
    c=' center' if center else ''
    return f'<div class="sh{c}" data-r>{FLOUR if fl else ""}<p class="eyebrow">{eyebrow}</p><{h} class="split">{title}</{h}>{f"<p class=lede>{lede}</p>" if lede else ""}</div>'
ROOF='<svg class="phero__roof" viewBox="0 0 100 115" preserveAspectRatio="none" aria-hidden="true"><path d="M0 23 50 0l50 23" fill="none" stroke="#5B4636" stroke-width="2.4" vector-effect="non-scaling-stroke"/></svg>'
def phero(fn,eyebrow,h1,script,lede,photo,pos=None,ctas=True):
    t=dict(PAGES)[fn]
    cta=f'<div class="ctas"><a class="btn" href="visit.html#inquire">Book a Tour</a><a class="btn btn--ghost" href="{TEL}">Call {PHONE}</a></div>' if ctas else ""
    return f'''<section class="phero grain"><div class="wrap phero__g"><div>
<ol class="crumb" aria-label="Breadcrumb"><li><a href="index.html">Home</a></li><li aria-current="page">{t}</li></ol>
<p class="eyebrow">{eyebrow}</p><h1 class="split">{h1}<span class="script">{script}</span></h1><p class="lede" data-r>{lede}</p>{cta}</div>
<div class="phero__wrap" data-r><figure class="phero__fig">{img(photo,lazy=False,high=True,sizes="(max-width:900px) 92vw, 46vw",pos=pos)}</figure>{ROOF}</div></div></section>'''
def cta(photo,script,title,text,pos=None,btn2=None):
    b2=btn2 or (f"{TEL}",f"Call {PHONE}")
    return f'''<section class="cta"><div class="cta__bg">{img(photo,"",sizes="100vw",pos=pos)}</div><canvas aria-hidden="true"></canvas>
<div class="std" data-r><span class="script">{script}</span><h2>{title}</h2><p>{text}</p><div class="ctas"><a class="btn btn--light" href="visit.html#inquire">Book a Tour</a><a class="btn btn--ghost btn--onDark" href="{b2[0]}">{b2[1]}</a></div></div></section>'''
RWALL=["rw-navy-walk","rw-bw-dance","rw-sparkler-walk","window-bride","rw-bride-mom","rw-puppy","rw-bridesmaids","rw-party-barn","rw-altar","rw-aisle-dad","rw-family-steps","rw-suite","rw-ceremony-wide","rw-party-wide"]
def realweddings(names,head=("Real weddings",'Celebrated <span class="script">at Keeler</span>',"Happy couples, bridal parties and big moments from past celebrations here."),cls="",more=True):
    def oc(n):
        d=D[n]; r=d["w"]/d["h"]
        return "t" if r<0.85 else ("w" if r>1.25 else "s")
    items="".join(f'<figure class="rw__i {oc(n)}"><button type="button" data-full="img/{n}.webp" data-alt="{html.escape(alt(n),quote=True)}" aria-label="Enlarge: {html.escape(alt(n),quote=True)}">{img(n,sizes="(max-width:700px) 46vw, 340px")}</button></figure>' for n in names)
    mb='<div class="center" style="margin-top:36px"><a class="btn btn--ghost" href="gallery.html#real-weddings">See more real weddings</a></div>' if more else ""
    return f'''<section class="sec sec--linen rw {cls}" id="real-weddings" data-lbscope><div class="wrap">{sh(head[0],head[1],head[2],True)}<div class="rw__grid">{items}</div>{mb}</div></section>'''
def gbook(rs,cls="gb"):
    out=[]
    for a,src,t,ti in rs:
        out.append(f'<figure class="gb__e" data-r>{f"<h3>{ti}</h3>" if ti else ""}<blockquote><p>{html.escape(t)}</p></blockquote><figcaption><span class="gb__sig">{html.escape(a)}</span><span class="gb__src">{src}</span></figcaption></figure>')
    return f'<div class="{cls}">{"".join(out)}</div>'
def money(n): return f"${n:,}"
