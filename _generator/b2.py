# -*- coding: utf-8 -*-
from b1 import *
DOORS=f'''<div class="doors" id="doors" hidden aria-hidden="true"><div class="doors__track"></div>
<div class="door door--l"><svg viewBox="0 0 100 100" preserveAspectRatio="none"><line x1="0" y1="0" x2="100" y2="100"/><line x1="100" y1="0" x2="0" y2="100"/></svg></div>
<div class="door door--r"><svg viewBox="0 0 100 100" preserveAspectRatio="none"><line x1="0" y1="0" x2="100" y2="100"/><line x1="100" y1="0" x2="0" y2="100"/></svg></div>
<div class="doors__plate">{MONO}<b>The Keeler Property</b><i>welcome home</i></div><span class="doors__skip">Click to open the doors</span></div>'''
SLIDES=[("bridge-ceremony","The covered bridge, set for a ceremony"),("processional","Walking the aisle beneath the timbers"),("lake-couple","Golden hour by the lake"),("barn-first-dance","First dance in the red barn"),("barn-draped","The barn, dressed for a reception"),("sparklers","A sparkler send-off to end the night")]
def portal():
    ims="".join(img(n,cap,sizes="(max-width:800px) 70vw, 520px",lazy=i>0,cls="on" if i==0 else "").replace("<img ",f'<img data-cap="{cap}" ',1) for i,(n,cap) in enumerate(SLIDES))
    return f'''<div class="portal" role="region" aria-roledescription="carousel" aria-label="Photos framed by the covered bridge">
<div class="portal__frame"><div class="portal__open">{ims}</div>
<svg class="portal__roof" viewBox="0 0 118 100" preserveAspectRatio="none" aria-hidden="true"><path d="M0 30 59 0l59 30" fill="none" stroke="#3E332B" stroke-width="7" vector-effect="non-scaling-stroke"/><path d="M17.7 100V41L59 30l41.3 11v59" fill="none" stroke="#3E332B" stroke-width="3" vector-effect="non-scaling-stroke"/></svg>
<span class="portal__lamp l"></span><span class="portal__lamp r"></span></div>
<div class="portal__plank"><small class="portal__no">No. 1 of {len(SLIDES)}</small><span class="portal__cap" aria-live="polite">{SLIDES[0][1]}</span></div>
<div class="portal__ctl"><button class="pbtn pv" type="button" aria-label="Previous photo">←</button><button class="pbtn nx" type="button" aria-label="Next photo">→</button></div></div>'''
def odo(v,label): return f'<div class="sign__it"><span class="sr">{v} {label}</span><span class="odo" data-v="{v}">{v}</span><span class="sign__lb" aria-hidden="true">{label}</span></div>'
mq=" ".join(f"<span>{e}</span>" for e in EVENTS)
STRIP=["lake-golden","pines-couple","table-rose","window-bride","barn-kiss","misty-pines","cake-deer","fence-couple"]
home=f'''<section class="hero"><div class="hero__bg">{img("bridge-aisle",sizes="100vw",lazy=False,high=True,pos="50% 60%")}</div>
<div class="hero__in"><div><p class="eyebrow">A private country estate · Jacksonville, Florida</p>
<h1><span class="sr">The Keeler Property: a covered bridge and red barn wedding venue in Jacksonville, Florida.</span><span aria-hidden="true" class="split">Say “I do”<span class="script">on the covered bridge</span></span></h1>
<p class="lede" data-r>Forty acres of pines, a still lake, a weathered covered bridge for your ceremony and a 9,500 square-foot red barn for the celebration, just 30 minutes from downtown Jacksonville.</p>
<div class="ctas" data-r><a class="btn" href="visit.html#inquire">Book a Tour</a><a class="btn btn--ghost btn--onDark" href="property.html">Explore the property</a></div></div>
<div class="hero__side" data-r><a class="tag" href="reviews.html"><b>{RATING}</b><span>{stars(RATING)}<br>{RCOUNT} Google reviews</span></a></div></div><span class="scrollcue" aria-hidden="true"></span></section>
<div class="marq" aria-label="Events we host: {", ".join(EVENTS)}"><div class="marq__t" aria-hidden="true">{mq} {mq}</div></div>
<section class="sec grain"><div class="wrap story"><div>{sh("Welcome to The Keeler Property",'Time stands still <span class="script">out here</span>')}
<p data-r>Weddings are meant to be remembered. Your wedding may seem to go by in a flash, but at The Keeler Property, time stands still.</p>
<p data-r>We’re a private country estate in a charming rural corner of Jacksonville, offering an exclusive setting for weddings, parties and events in our covered bridge and lakeside red barn. Both are minimally decorated, leaving plenty of room for your own creativity.</p>
<p data-r>The Keeler Property began with a bride searching for her own one-of-a-kind place to marry. She fell in love with this setting, said “I do” here, and opened the estate so other couples could share it.</p>
<div class="ctas" data-r><a class="btn btn--ghost" href="property.html">Walk the property</a></div></div>
<div class="collage" data-r><figure class="c1">{img("dress-door",sizes="(max-width:1000px) 46vw, 340px")}</figure><figure class="c2">{img("bridge-reflect",sizes="(max-width:1000px) 46vw, 260px")}</figure><figure class="c3">{img("barn-lights",sizes="(max-width:1000px) 46vw, 300px")}<figcaption>Under the string lights</figcaption></figure></div></div></section>
<section class="sec sec--linen"><div class="wrap bridge-sec"><div>{sh("Cross the bridge",'Step through <span class="script">the timbers</span>',"Our covered bridge frames every moment, from the first walk down the aisle to the last dance in the barn. Look through it to see a day at Keeler.")}
<div class="ctas" data-r><a class="btn" href="weddings.html">Plan your wedding</a></div></div>{portal()}</div></section>
<section class="sec"><div class="wrap">{sh("The property",'Four places <span class="script">to fall in love</span>',None,True,fl=True)}
<div class="cards">
<a class="card" href="property.html#bridge" data-r><div class="card__ph">{img("bridge-facade",sizes="(max-width:520px) 92vw, (max-width:1000px) 46vw, 290px")}</div><span class="card__no">No. 01</span><h3>The Covered Bridge</h3><p>Weathered timbers, wooden benches and chandeliers for your ceremony.</p><span class="card__more">See the bridge</span></a>
<a class="card" href="property.html#barn" data-r><div class="card__ph">{img("red-barn-door",sizes="(max-width:520px) 92vw, (max-width:1000px) 46vw, 290px",pos="30% 50%")}</div><span class="card__no">No. 02</span><h3>The Red Barn</h3><p>9,500 square feet of reception space for up to 300 guests.</p><span class="card__more">See the barn</span></a>
<a class="card" href="property.html#lake" data-r><div class="card__ph">{img("dock",sizes="(max-width:520px) 92vw, (max-width:1000px) 46vw, 290px")}</div><span class="card__no">No. 03</span><h3>The Lake</h3><p>A white-railed dock and still water that mirrors the pines.</p><span class="card__more">See the lake</span></a>
<a class="card" href="property.html#suite" data-r><div class="card__ph">{img("vanity",sizes="(max-width:520px) 92vw, (max-width:1000px) 46vw, 290px")}</div><span class="card__no">No. 04</span><h3>The Bridal Suite</h3><p>A lit vanity wall and room for the whole wedding party to get ready.</p><span class="card__more">See the suite</span></a>
</div></div></section>
<section class="sec sec--ivory" style="padding-top:150px"><div class="wrap"><div class="sign" data-r><div class="sign__grid">{odo("40","acres of country estate")}{odo("9,500","sq ft red barn")}{odo("300","guests, seated")}{odo("4.8","stars on Google")}</div></div>
<p class="center" style="margin-top:28px" data-r>Just 30 minutes from downtown Jacksonville · easy access from I-10 and I-295</p></div></section>
<section class="sec sec--red grain"><div class="wrap pband"><div>{sh("Packages &amp; pricing",'Your day, <span class="script">beautifully simple</span>')}
<p class="from" data-r><small>Venue rental from</small>{money(RENTAL[0])}</p>
<ul class="ticks" data-r>{"".join(f"<li>{x}</li>" for x in RENTAL_INCL)}</ul>
<div class="ctas" data-r><a class="btn btn--light" href="pricing.html">See packages &amp; pricing</a></div>
<p class="fine" data-r style="margin-top:22px">Pricing is subject to change. Please confirm current rates with the venue.</p></div>
<figure class="pband__fig" data-r>{img("reception-table",sizes="(max-width:900px) 80vw, 500px")}</figure></div></section>
<section class="sec pq"><div class="wrap">{FLOUR}<blockquote class="split">“{html.escape(REVIEWS[0][2])}”</blockquote><cite>{REVIEWS[0][0]} · Google review</cite>
<div class="ctas" style="justify-content:center;margin-top:30px"><a class="btn btn--ghost" href="reviews.html">Read the guest book</a></div></div></section>
<section class="sec sec--linen" style="padding-bottom:90px"><div class="wrap">{sh("The album",'Moments made <span class="script">at Keeler</span>',None,True)}</div>
<div class="strip" data-lbscope>{"".join(f'<figure><button type="button" data-full="img/{n}.webp" data-alt="{html.escape(alt(n),quote=True)}" aria-label="Enlarge: {html.escape(alt(n),quote=True)}">{img(n,sizes="440px")}</button></figure>' for n in STRIP)}</div>
<div class="center" style="margin-top:36px"><a class="btn btn--ghost" href="gallery.html">View the full gallery</a></div></section>
{cta("lake-panorama","Save the date","Meet us at the bridge","Tours are by appointment. Tell us your date and guest count, and come see the bridge, the barn and the lake in person.")}
<div class="tlb" hidden role="dialog" aria-modal="true" aria-label="Photo viewer"><figure><img alt=""><figcaption></figcaption></figure><button class="x" type="button" aria-label="Close">×</button><button class="pv" type="button" aria-label="Previous">←</button><button class="nx" type="button" aria-label="Next">→</button></div>'''
LB='<div class="tlb" hidden role="dialog" aria-modal="true" aria-label="Photo viewer"><figure><img alt=""><figcaption></figcaption></figure><button class="x" type="button" aria-label="Close">×</button><button class="pv" type="button" aria-label="Previous">←</button><button class="nx" type="button" aria-label="Next">→</button></div>'
page("index.html","The Keeler Property | Covered Bridge &amp; Red Barn Wedding Venue, Jacksonville FL",
 "A 40-acre private country estate in Jacksonville, FL with a covered bridge for ceremonies and a 9,500 sq ft lakeside red barn for up to 300 guests. Venue rental from $3,500.",
 home,lds=[venue_ld()],preload="bridge-aisle",intro=DOORS)
